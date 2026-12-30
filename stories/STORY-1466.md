# STORY-1466 : ce que la centrale doit savoir faire avant la page « Chez les clients »

Status: ready-for-dev. Fiche écrite le 2026-12-30 par A. **Avant les écrans d'AP-64**, et avant la première installation chez un client.

**Points :** 5 · **Dépôts :** `prospera-plateforme` (le contrat, `contrats-agent-v1.28`), puis `centrale-service`
**Au-dessus de :** STORY-1374 (centrale #26 à e4bf70a, plateforme #107 à 2afdef0)
**Origine :** AP-64, arbitrée le 2026-12-30 (M-1, M-2, M-4). **Livre une partie de STORY-1434**, pas toute.

---

## Pourquoi

- **M-1.** La centrale sait publier une version, pas les lister : la personne taperait un numéro de mémoire.
- **M-2.** Le nom du client et l'adresse de son responsable informatique ne se lisent qu'au démarrage, dans un fichier. Une adresse fausse perd tous les courriers d'arrêt.
- **M-4.** Enregistrer le contrat d'un client exige `dgEnregistre`, l'identifiant de compte du dirigeant. Personne ne le connaît avant la mise en service : le contrat ne s'enregistre pas, donc la mise en service ne se prépare jamais.

## Critères d'acceptation

| # | Critère |
|:--:|---|
| AC-1 | `GET /api/centrale/v1/versions` (`centrale:parc:consulter`) rend les versions publiées, la plus haute d'abord : version, niveau de correctif, nature, critique ou non, date de publication, fin de maintenance, retour possible sans perte ou non. ⛔ Jamais le manifeste |
| AC-2 | `GET …/instances/{instanceId}/coordonnees` (`centrale:parc:consulter`) rend le nom du client, l'adresse de son responsable informatique, une `revision`, et les derniers changements avec l'issue de leurs courriers |
| AC-3 | `PUT` du même chemin (`centrale:contrat:tenir`) change le nom, l'adresse, ou les deux, sans redémarrage. Rien d'autre du contrat ne bouge. Le fichier de démarrage ne réécrit jamais ce qui a été changé |
| AC-4 | Le corps dit qui a demandé (`demandePar`) et que le client a été rappelé au numéro du contrat signé (`rappelFait: true`). Sans les deux : refus, rien n'est écrit |
| AC-5 | Nom vide, trop long, avec un retour à la ligne ou un lien ; adresse mal formée : refus, **une phrase par champ** |
| AC-6 | Deux changements en même temps : le second porte une `revision` dépassée, `409 COORDONNEES_CHANGEES`, rien n'est écrit |
| AC-7 | Chaque changement laisse une trace qui ne s'efface pas : qui (le compte du jeton), quand, qui l'a demandé, avant et après. ⛔ Au journal : le compte, l'installation, les champs changés ; ni nom, ni adresse |
| AC-8 | L'adresse change : un courrier à la nouvelle, un à l'ancienne **sans lui donner la nouvelle**, un au dirigeant, qui la reçoit. Aucun lien. Adresse du dirigeant égale à la nouvelle : un seul courrier. Le nom seul change : aucun courrier |
| AC-9 | Un courrier en panne repart au tour suivant, sans doublon. Un courrier qui n'est plus vrai (l'adresse a encore changé) ne part plus |
| AC-10 | Un courrier d'alerte ou de correctif pas encore parti part à la **nouvelle** adresse, et l'envoi garde celle qui a servi |
| AC-11 | `PUT …/contrat-client` accepte un corps **sans `dgEnregistre`** (voir plus bas) |
| AC-12 | Le courrier interne d'un arrêt (STORY-1433) dit « parti le {date} », « n'est pas parti : {raison} » ou « on ne sait pas », jamais « a reçu » |
| AC-13 | Les deux routes neuves sont dans la liste fermée `operateurs.json` et dans l'OpenAPI ; aucun droit nouveau : auth ne change pas |

## M-4 : ce qui change, et pourquoi le contrôle n'est pas affaibli

`dgEnregistre` sert à **une** chose : l'agent laisse le dirigeant donner ou retirer un consentement sans le droit correspondant (`contratDuSite`, STORY-1199). **Absent, il ne donne ce passage à personne** : le contrôle se ferme, il ne s'ouvre pas.

- Il devient facultatif dans `ContratClientDemande`. L'état voulu le portait déjà comme facultatif.
- **La bonne source existe** : l'ordre de naissance approuvé par une seconde personne l'écrit quand le premier administrateur est le dirigeant (STORY-1379).
- Un corps sans lui **garde celui qui est enregistré**, si l'organisation est la même : corriger une clause ne retire pas le dirigeant.
- **L'organisation change** : l'ancien dirigeant est retiré. Sinon il garderait son passage dans l'organisation d'un autre.
- Un corps qui le porte fait comme avant.
- ⛔ On n'accepte pas une valeur « inconnue » : une fausse valeur serait signée et envoyée au client.

## Décisions

- **D-NNNN-a : l'adresse du dirigeant ne se change pas ici.** L'arbitrage 1434 demande une seconde personne : cela reste à STORY-1434. Le corps est fermé, un champ `dirigeant` y est refusé.
- **D-NNNN-b : l'adresse ne se vide pas ici** ; elle se remplace. Vider suppose que les alertes aillent à l'autre contact, ce qui n'existe pas encore (STORY-1434, AC-8).
- **D-NNNN-c : `demandePar` et le rappel sont exigés dans tous les cas**, même pour le nom seul.

## Ce qui reste à STORY-1434

L'adresse du dirigeant et sa seconde personne ; vider une adresse ; relire l'adresse du dirigeant à l'envoi (`maintenance.ts`) ; un correctif ou un silence annoncé quand il n'y avait **aucune** adresse, à renvoyer une fois l'adresse donnée ; « parti le » par adresse ; la console.

## À d'autres

- **À D (`prospera-notification-service`)** : trois modèles, ouverts à la centrale. Tant qu'ils manquent, les courriers attendent (`HORS_PERIMETRE`) et repartent à chaque tour. Textes : `arbitrage-1434.md`.
  - `coordonnees-nouvelle-adresse` : `client`, `date`, `role`
  - `coordonnees-ancienne-adresse` : `client`, `date`, `role`
  - `coordonnees-autre-contact` : `client`, `date`, `role`, `nouvelleAdresse`
- **Au juriste** : la clause qui dit qui peut demander un changement (déjà notée dans 1434), et combien de temps garder une ancienne adresse dans la trace.

## Ordre de mise en service

Plateforme, puis centrale. L'agent et auth n'ont rien à changer.
