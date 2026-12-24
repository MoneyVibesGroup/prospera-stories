# STORY-1274 : la boucle locale, les écarts, « qui avait raison » et la calibration de nuit

Status: in-progress (2026-12-24) — lot 10, groupe B. Conception de B, code écrit par A en relais. Contrat annoncé avant le code
(journal de B, « ⚠ Contrats »).

**Points :** 13 · **Dépôts :** `prospera-ia-service` (`MNV-1274-calibration`, empilée sur `MNV-modele-pret`),
`prospera-plateforme` (`MNV-1274-realite`, étiquette `contrats-ia` à poser par B), `prospera-auth-service`
(`MNV-1274-droits-ia`), `agent-instance` (`MNV-1274-fenetre`, empilée sur `MNV-1255`)
**Source :** EPIC-256 ; spine de l'IA commune AD-9, AD-13, AD-14, AD-15, AD-17, AD-43, AD-50 ; PRD FR-56 à FR-60, FR-74, FR-75.
**Arbitrages :** PO, points 21 à 23 (`coordination/arbitrages-po-groupe-B-2026-12-23.md`).
**Dépend de :** STORY-1248 (catalogue), STORY-1317 (`MNV-modele-pret`), STORY-1255 (agent). **Débloque :** STORY-1275 (export consenti).

## Pourquoi

Une proposition porte une confiance fixe, écrite dans la règle : 0,6 pour une imputation, que le cabinet la corrige une fois sur
dix ou une fois sur deux. Au-dessus de 0,80, `balance` coche d'avance. Un chiffre faux fait donc valider sans lire, ou relire pour rien.

Le cabinet sait déjà quand l'IA s'est trompée : il corrige. Cette story range ces corrections, dit qui avait raison quand la
réalité est connue, et ajuste chaque nuit la confiance affichée. Tout reste sur l'instance.

**Ce que la story ne change pas :** le contenu d'une proposition. Seul le nombre affiché à côté bouge.

## Ce qui doit être vrai à la fin

1. **AC-1** — Chaque décision, et chaque expiration, donne un écart et un seul. Rejouer la nuit n'en ajoute aucun. Aucun écart ne porte la
   valeur proposée, la valeur retenue ni un texte libre.
2. **AC-2** — Dans « qui avait raison », une correction compte dès qu'elle a lieu. Une décision que rien ne contredit ne vaut confirmation
   qu'avec une réalité définitive déjà reçue (publiée à la clôture) et une fois l'horizon passé. D'ici là, l'écart est « en attente ». Un
   module qui n'a rien publié ne confirme rien, même des années plus tard.
3. **AC-3** — Une réalité tardive ajoute une nouvelle version du classement. L'ancienne reste lisible.
4. **AC-4** — « Qui avait raison » rend, par capacité, version et sens (modification, rejet), l'effectif, les indécidables, les cas en
   attente, le taux et son intervalle. Les deux sens ne sont jamais additionnés. Un moteur N0 est nommé « règle », jamais « IA ».
5. **AC-5** — La calibration n'apprend d'un cas, corrigé ou non, qu'une fois l'horizon passé et une réalité définitive reçue. Sous 200 de
   ces cas pour une capacité et une version, aucune calibration : la confiance brute est servie, et la lecture dit combien il y en a
   sur 200. Des corrections d'avant la clôture, même par milliers, ne la font jamais baisser. Si des réalités tardives ramènent sous 200,
   la calibration qui attendait est écartée.
6. **AC-6** — Une calibration n'est retenue que si elle est meilleure que l'active sur les cas les plus récents, gardés à part. Elle
   bouge de 5 points au plus par nuit et de 30 au plus en tout.
7. **AC-7** — Une hausse au-dessus de ce que l'associé a déjà validé attend sa validation. Une baisse s'active seule, dans la fenêtre du
   cabinet, une fois par semaine au plus. Sans fenêtre, elle reste préparée.
8. **AC-8** — Chaque proposition calibrée porte l'empreinte de sa calibration ; la confiance d'origine reste lisible à côté d'elle et au
   registre. Une calibration illisible n'arrête rien : confiance brute, niveau N0.
9. **AC-9** — Une calibration n'est jamais modifiée. Revenir à la précédente se fait en un geste ; le même geste rejoué ne retire rien de plus.
10. **AC-10** — Une capacité qui touche une personne n'est jamais calibrée.
11. **AC-11** — Une nuit coupée reprend où elle en était ; deux répliques ne calculent pas la même organisation en même temps.
12. **AC-12** — Seul qui a le droit et voit tout le portefeuille lit ou agit. Droits illisibles : `503`, jamais ouvert par défaut.
13. **AC-13** — Une capacité servie par un modèle et qui n'a rien à proposer laisse une ligne au registre (PO du 17/12, point 11).
14. **AC-14** — Rien de tout cela ne sort de l'instance.

## Contrat annoncé avant le code

Ajouts seuls ; aucun champ existant ne change de sens.

### Le fait `<module>.realite.constatee@1`

⚠ **Personne ne le publie encore** (24/12). `comptabilite` (B) reste à faire. `balance` n'appelle pas encore `ia` et ne publie ni
`ia.proposition.decidee` ni réalité ; deux stories de C viendront après l'étiquette `contrats-ia-v20`. D'ici là, « pas encore de réalité » :
aucun cas jugé, aucune calibration. Cette story ne crée aucun sujet Kafka : l'émetteur crée le sien, et `ia` s'y abonne quand il paraît.

Publié par le module qui sait ce qui s'est passé. Le module du topic est celui de la capacité, sinon le fait est ignoré.

```json
{
  "eventId": "7d2f7f0a-6d0f-4c58-9d53-0f8f1d1f2a10",
  "schemaVersion": 1,
  "organisationId": "6650a1b2c3d4e5f6a7b8c9d0",
  "module": "comptabilite",
  "capacite": { "secteur": "comptabilite", "code": "imputation", "majeure": 1 },
  "propositionId": "6650a1b2c3d4e5f6a7b8c9d1",
  "issue": "AUTRE_VALEUR",
  "definitive": false,
  "echeance": "2027-01-31",
  "constateLe": "2027-01-12T09:30:00.000Z",
  "evenementSource": "ecriture.corrigee"
}
```

| `issue` | Quand le module la publie |
| --- | --- |
| `PROPOSITION_CONFIRMEE` | ce qui est dans les comptes est ce que la proposition disait |
| `DECISION_CONFIRMEE` | ce que la personne avait retenu, différent de la proposition, est resté ; pour un rejet, c'est ce qu'elle a saisi à la place |
| `AUTRE_VALEUR` | ni l'un ni l'autre : corrigé en une troisième valeur |
| `NON_OBSERVABLE` | on ne pourra jamais savoir (pièce supprimée, dossier parti) |

- **À une correction** : publier aussitôt, `definitive: false`. Elle compte dès sa réception dans « qui avait raison », pas encore dans la calibration.
- **À la clôture** de la période qui porte l'objet (mois clos, sinon exercice clos ; sans clôture, six mois après la fin de l'exercice) :
  publier `definitive: true` pour chaque proposition décidée de la période, **y compris celles déjà corrigées**, avec leur issue d'alors.
  Ne publier que les corrections, ou que les confirmations, fausserait la calibration.
- `echeance` et `evenementSource` : pour la trace, jamais pour le calcul. **Aucune valeur, aucun nom, aucun montant.**

### Le pack

Une ligne de pack gagne `apprentissage`, facultatif : `{ horizonJours, attendLaCloture, regle }`. Sans lui, la capacité n'apprend pas.
Pack cabinet **2026.12** :

| Capacité | Horizon | Attend la clôture | Règle |
| --- | --- | --- | --- |
| `comptabilite/imputation@1` | 90 jours | oui | `qui-avait-raison@1` |
| `comptabilite/lettrage@1` | 90 jours | oui | `qui-avait-raison@1` |
| `balance/rattachement@1` | 365 jours | oui | `qui-avait-raison@1` |

### La règle `qui-avait-raison@1`

Fichier de données `contrats/ia/qui-avait-raison.json`, avec ses cas d'essai, rejoué des deux côtés (AD-43).

| Décision | `PROPOSITION_CONFIRMEE` | `DECISION_CONFIRMEE` | `AUTRE_VALEUR` | `NON_OBSERVABLE` |
| --- | --- | --- | --- | --- |
| acceptée | juste ⏳ | juste ⏳ | faux ⚡ | rien ⏳ |
| modifiée, rejetée | **l'IA avait raison**, juste ⚡ | **l'humain avait raison**, faux ⏳ | **indécidable**, faux ⚡ | **indécidable** ⏳ |
| expirée | juste ⏳ | rien ⏳ | faux ⚡ | rien ⏳ |

⚡ : une correction, jugée tout de suite. ⏳ : un silence, jugé une fois l'horizon passé et une réalité définitive reçue (pas forcément la
plus récente). Sans aucune réalité, le cas attend, sans limite de temps.
Le gras nourrit le taux de désaccord. « Juste » et « faux » nourrissent la calibration, mais seulement quand le cas est
`calibrable` : horizon passé et, si la capacité attend la clôture, une réalité définitive déjà reçue (pas forcément la plus récente).
Chaque cas d'essai du fichier dit s'il l'est. Une proposition modifiée sans qu'aucun
champ comparé ait changé se juge comme acceptée.

### La proposition

`provenance.empreinteCalibration` (64 caractères hexadécimaux), facultatif, présent seulement si une calibration a servi. Dans ce cas
`maturite` vaut `N2`. Le contenu et `confiance` gardent leur sens.

### Les routes d'`ia` (module `ia`, `/api/v1/ia/{organisationId}`)

| Route | Droit | Rend |
| --- | --- | --- |
| `GET /apprentissage/qui-avait-raison` | `ia:desaccord:lire` | par capacité, version et sens, sur 12 mois glissants |
| `GET /apprentissage/calibrations` | `ia:rapport:lire` | par capacité : cas calibrables sur 200 (`juges`), ce qui attend la clôture ou l'horizon (`enAttenteDeJugement`), calibration active, calibration en attente et de quoi décider |
| `POST /apprentissage/calibrations/{empreinte}/activer` | `ia:version:promouvoir` | la même ligne, à jour |
| `POST /apprentissage/calibrations/revenir` `{ "capacite": "comptabilite/imputation@1", "empreinte": "<active.empreinte, telle que lue>" }` | `ia:version:retirer` | la même ligne, à jour |

Refus : `404 INTROUVABLE` (droit absent, portefeuille partiel, autre organisation, calibration inconnue), `409 PROMOTION_REFUSEE` (la
calibration n'est plus celle qui attend ; pour `revenir`, l'`empreinte` envoyée n'est plus celle qui sert), `503 DROITS_INDISPONIBLES` (`auth-service` muet : réessayer).

**De quoi décider**, sur une calibration `A_VALIDER` : `effectif`, `scoreAvant` et `scoreApres` (score de Brier sur la part de
validation, plus bas est meilleur), et `cocheesEnPlus` : combien de propositions de cette part passeraient en plus au-dessus de 0,80.

Phrases proposées à l'écran : « Pas encore de réalité » (`juges` à 0 : ni « confirmé », ni « 0 % ») ; « 64 propositions jugées sur 200 : pas encore de calibration » (toutes, pas
seulement les corrigées) ; « En attente de votre validation : la
confiance affichée monterait » ; « Baisse prête, elle s'activera dans votre fenêtre » ; « Règle » et non « IA » pour un moteur N0.

### Les quatre droits (`auth-service`)

`ia:version:promouvoir`, `ia:version:retirer`, `ia:desaccord:lire`, `ia:rapport:lire` vont à `CAB_ASSOCIE`. Ils restent hors du jeton et
se lisent par `GET /moi/droits`, à l'instant du geste, sans cache.

### Les réglages

| Variable | Défaut | Bornes | Rôle |
| --- | --- | --- | --- |
| `IA_CALIBRATION_HEURE` | `02:00` | `HH:MM` | l'heure de la nuit, à Lomé |
| `IA_CALIBRATION_FENETRE` | vide | `dim 02:00-05:00` (jour `lun` à `dim`), 30 minutes au moins | quand une baisse s'active seule ; vide : jamais |
| `IA_ROLE` | `TOUT` | `TOUT`, `API`, `TRAVAILLEUR` | `API` : aucun travail de fond, mais les consommateurs de Kafka tournent aussi ; `TRAVAILLEUR` : travaux, Kafka et santé, `404` sur toute autre route, `/api/docs` compris (AD-50). Il faut les deux, ou `TOUT` |
| `AUTH_SERVICE_URL` | vide | adresse http(s) | lecture des droits ; vide : les quatre routes rendent `503`. L'agent la pose dans une instance |
| `AUTH_SERVICE_DELAI_MS` | `3000` | millisecondes | attente de la lecture des droits, puis `503` |
| `IA_CORRECTIONS_URL`, `IA_JETONS_URL`, `IA_JETON_SERVICE` | vides | les trois ou aucune | corrections des lectures de `document-service` (STORY-1288). ⛔ **À laisser vides** jusqu'à ce que les deux côtés de l'effacement soient fusionnés (`document-service` avec 1288, `ia` ici) |
| `AGENT_IA_CALIBRATION_FENETRE` (agent) | vide | même forme | l'agent la pose sur `ia` ; mal écrite, l'agent ne démarre pas |

## Le calcul, en clair

1. Les cas **calibrables** d'une capacité et d'une version, par date de décision : justes ou faux, horizon passé, clôture reçue. Les 30 % les plus récents (30 au moins) sont mis de côté pour
   la validation.
2. Sur le reste, dix tranches de confiance brute. Une tranche de moins de 20 cas ne bouge pas. Sinon, taux de justes lissé
   vers la confiance moyenne de la tranche (poids 20), et décalage visé = taux lissé − confiance moyenne, en points entiers.
3. Le décalage servi avance vers ce but de 5 points au plus par nuit, dans ±30.
4. Score de Brier avant et après sur la part de validation. Gain de moins de 0,001 : rien n'est retenu.
5. Le calcul est refait si un cas calibrable s'ajoute, si une étiquette change, ou si la calibration qui sert a changé par une
   **activation** (D-1274-13). Après un retour en arrière, il faut un cas neuf.
6. Sous 200 cas, la calibration qui attendait est écartée.

Le service regarde tous les quarts d'heure si la nuit est à faire. Une nuit manquée ou coupée se reprend dans les cinq heures qui
suivent `IA_CALIBRATION_HEURE` ; au-delà, elle attend le lendemain.

## Décisions

- **D-1274-1 — La réalité désigne la proposition, pas l'objet.** AD-14 demandait `objetRef` ; `propositionId` évite de publier la référence
  d'une écriture et dit sans ambiguïté quelle proposition est jugée. Écart d'architecture, à inscrire dans AD-14.
- **D-1274-2 — `ia` ne devine jamais une clôture.** Elle attend la réalité définitive du module. Tant que personne ne la
  publie, tout silence reste « en attente » et seules les corrections comptent.
- **D-1274-3 — Les écarts se lisent dans le registre, par rang.** Une décision et sa ligne de registre sont dans la même transaction et le
  rang n'a pas de trou : aucune décision n'est sautée, même écrite pendant la nuit.
- **D-1274-4 — AD-17 ne dit rien des hausses.** La règle prudente (une hausse attend l'associé) vient du PO, point 21. Le plafond est tenu
  par tranche ; il part de zéro et redescend quand l'associé revient en arrière. Après un retour en arrière, plus rien ne s'active
  seul, même une baisse, jusqu'à ce que l'associé valide une calibration.
- **D-1274-5 — Une version nouvelle de la capacité repart de la confiance brute**, avec ses propres 200 cas.
- **D-1274-6 — Les corrections des lectures (STORY-1288) sont rangées, pas calibrées.** La confiance d'un champ lu est affichée par
  `document-service`, pas par `ia` : une calibration ici ne serait appliquée par personne. Elles serviront à STORY-1275 et à la mesure.
  `ACCEPTEE` : juste ; `MODIFIEE` : faux ; le reste n'est pas gardé. Les valeurs reçues sont jetées à la lecture.
- **D-1274-7 — Le désaccord se compte sur 12 mois glissants, la calibration sur toute la vie de la version** (PO, point 23).
- **D-1274-8 — Un taux de moins de 100 cas est rendu avec `significatif: false`** et son intervalle de Wilson à 95 %.
- **D-1274-9 — Pas de vue par agent** (AD-15, J-IA-03) : le décideur reste dans l'écart, aucune route ne le rend.
- **D-1274-10 — Une règle calibrée reste une « Règle ».** Une calibration sert la maturité `N2`, mais le moteur affiché est `REGLE` dès que
  l'origine de la proposition est une règle, ou que la maturité est `N0` ; `IA` sinon.
- **D-1274-11 — Une calibration active illisible se dit** : la confiance brute est servie et la lecture porte `activeIllisible: true`.
- **D-1274-12 — La calibration n'apprend d'un cas que si son entrée ne dépend pas de son issue** (relecture de B, 24/12). Avant la
  première clôture, les seuls cas jugés sont des corrections. Avec 5 000 imputations acceptées et 200 corrigées, elle aurait vu
  200 cas, tous faux, et baissé de 5 points par nuit une confiance méritée à 96 %. Une correction attend donc l'horizon et la
  clôture comme un silence. Conséquence (PO, point 22) : pour un dossier annuel, la première calibration attend la première
  clôture. « Qui avait raison » ne change pas.

- **D-1274-13 — Un pas activé prépare le suivant, sur les mêmes cas** (relecture de B, 24/12). Sinon, une confiance trop haute de 30 points
  attendait six fois un cas neuf pour redescendre. Les limites ne changent pas : 5 points par nuit, 30 en tout, une baisse par semaine,
  une hausse validée par l'associé. **Pas de dépassement ni d'oscillation** : le but est calculé sur la confiance de la règle, jamais sur
  la confiance calibrée. Il est donc fixe pour des cas donnés, et chaque pas s'en approche. Le dernier pas peut manquer, de 3 points au
  plus, quand il ne ferait plus gagner 0,001 au score. Prouvé sur toutes les confiances et tous les taux, à la borne de 30, et avec une
  hausse qui attend plusieurs nuits : elle ne grossit pas.
- **D-1274-14 — `revenir` nomme la calibration à retirer** (relecture de B, 24/12). Sans cela, un double clic ou un rejeu après une coupure
  retirait aussi la précédente.
- **D-1274-15 — Les corrections d'une lecture s'effacent avec sa pièce** (Q-D-66 ; contrat de D, D-1288-12). Dans une page : ajouter les
  corrections, puis supprimer toutes les lignes des `effacements` dans l'organisation du jeton, puis poser le curseur. Une page rejouée, ou
  reprise après une coupure, finit au même état. `effacements` absent ou mal formé, même sur une ligne : réponse hors contrat, rien n'est
  écrit et le curseur reste ; le journal du service le dit chaque nuit. C'est le seul effacement permis dans une collection en ajout seul :
  le balayage de la CI l'accepte au mot près, dans un seul fichier. `ia` ne garde pas la liste des lectures effacées : une correction
  plus ancienne servie **après** l'effacement reviendrait. D-1288-12 l'exclut (un seul curseur, correction refusée après l'effacement).
- **D-1274-16 — `RIEN_A_PROPOSER` fait une ligne au registre par appel, rejeux compris**, comme `PROPOSITION_NON_SOURCEE` : rien n'est stocké
  sous la clé, chaque appel relance donc la règle. Accepté par B.

## Limite connue : `ia` dans une instance client

L'agent pose `AUTH_SERVICE_URL` et la fenêtre sur `ia`. Il ne pose encore, sur aucun service métier, ni `MONGODB_URI`, ni Kafka, ni l'adresse
des clés de `auth-service`, ni les secrets, ni le réseau de l'espace. `ia` ne démarrerait donc pas dans une instance livrée aujourd'hui.
Ce manque dépasse cette story : à porter par l'installation (STORY-1135, STORY-1190).

## Hors de la story

Échantillon relu à l'aveugle, équité, rapport mensuel, export (STORY-1275), faits `ia.ecart.enregistre@1` et `ia.desaccord.tranche@1`
(aucun consommateur). La vue par agent.

## Demandes

- **→ comptabilité (B) et balance (C)** : publier `<module>.realite.constatee@1`, à la correction et à la clôture, et créer votre sujet. **Sans
  elles, aucune capacité n'atteint 200 cas jugés.** `balance` : après deux stories de C, elles-mêmes après `contrats-ia-v20`.
- **→ D (STORY-1288)** : contrat reçu (D-1288-12), côté `ia` écrit. Un point à tenir : le rang du curseur suit l'ordre des **validations** en
  base, pas celui des écritures. Sinon une page peut passer un effacement encore en cours, et `ia` ne le verrait jamais.
- **→ B (auth, STORY-948)** : une identité de service pour `ia` (aujourd'hui `MOTEUR`, `REPRISE`, `CONNECTEURS`).
- **→ A** : l'écran des calibrations et de « qui avait raison », réservé à l'associé.

## À jouer pendant la passe Docker

1. Vrai Kafka : une réalité publiée sur `comptabilite.realite.constatee` se retrouve classée après la nuit.
2. Vrai MongoDB : la suite `test/mongo` de l'apprentissage (transactions, comparer-et-échanger, bail).
3. Deux conteneurs, `IA_ROLE=API` et `IA_ROLE=TRAVAILLEUR` : la nuit tourne une fois, `GET /health` répond pendant la nuit.
4. `auth-service` coupé : les quatre routes rendent `503`, le port de proposition continue.
5. `ia` démarrée alors que `comptabilite.realite.constatee` et `balance.realite.constatee` n'existent pas : `GET /health` reste sain et `ia`
   ne les crée pas. Créer l'un, y publier une réalité : elle est reçue en une minute environ, la première comprise. Créer l'autre : pareil.
6. Vrai MongoDB : la calibration ne lit que les cas `calibrable`, et l'effacement d'une lecture ne touche que son organisation (le dépôt en
   mémoire est seul joué sans Docker).
7. `IA_ROLE=TRAVAILLEUR` : `GET /api/docs` et `/api/docs-json` rendent `404`.
