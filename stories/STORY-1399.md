# STORY-1399 : sur site, répondre à un retour en arrière proposé

Status: proposed. Fiche écrite le 2026-12-25 par A en relais, relue par B le même jour : d'accord pour coder, après 1398 et 1379. Aucun code.

**Complexité :** forte (quatre dépôts, un écran)

**Épic :** EPIC-151. **Dépôts :** `agent-instance`, `prospera-plateforme` (contrats), `platform-catalog-service`, le front de l'Administration.
**Dépend de :** 1391, 1398, 1379. **Avant :** STORY-1402, et le premier client installé sur site (`arbitrage-1391.md`). La limite technique est la première **mise à jour** livrée ; si la story glissait après la première installation, repasser par Fable.
**Ancrage :** AD-11, AD-22, AD-37, FR-17, FR-18, FR-35.

---

## Pourquoi

Quand la version visée est plus ancienne que celle en service, l'agent dit `RETOUR_PROPOSE` et attend. **Personne ne peut répondre** : ni route, ni commande, ni écran. Les retours automatiques, après une mise à jour ratée, marchent déjà, mais personne n'en est averti.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | **La voie principale est l'écran** (AD-37) : `POST /api/instance/v1/commandes` de la partie A, droit `instance:mise-a-jour:revenir` (rôle « Administrateur de l'installation », voir « Qui peut répondre »), commande idempotente qui porte le jeton. L'agent revérifie ce jeton (signature, durée, droit), comme pour le support (1198) | essais : jeton faux, expiré, sans droit, administrateur nommé ; commande rejouée |
| AC-2 | **Le secours est sur la machine** : `agent-montage revenir --version <version>+<niveau>`, sur le modèle de `agent-montage reprendre` (demande marquée par la clé des sauvegardes, une seule fois). Il montre le même avertissement et exige la même confirmation. Il sert quand l'écran ne répond plus | essais |
| AC-3 | **La réponse vaut pour un couple exact** : version en service, version visée. Si l'une change, elle tombe et l'agent repropose | essai |
| AC-4 | **« Rester sur cette version »** se garde au journal, se dit à la centrale, et ne se redemande pas pour le même couple | essai |
| AC-5 | ⛔ **Rien n'est contourné** : `RESTAURER_D_ABORD`, l'état de confiance et le verrou de composition passent d'abord. Une sauvegarde est forcée avant le retour ; si elle échoue, le retour attend | un essai par cas |
| AC-6 | ⛔ **Un « oui » ne suffit pas**, trois refus, qui renvoient à la restauration : `RETOUR_AVEC_PERTE` quand la version qu'on **quitte** est `AVEC_PERTE` (c'est elle qui a transformé les données, pas la version visée) ; `RETOUR_TROP_TARD` après `retourArriereJusquau` ; `RETOUR_D_UN_SEUL_PAS` si la version visée n'est pas `versionPrecedente` | un essai par refus, dont une version quittée `SANS_PERTE` et une visée `AVEC_PERTE` : admis |
| AC-7 | **L'avertissement compare les deux manifestes signés** : ce que la version en service sait servir et que la version visée ne sait pas, limité aux codes du droit de l'espace. ⛔ Pas les versions octroyées : un exercice commencé en 2.7 garde 2.7 quand le droit passe à 2.8, et serait oublié. Code et version nommés, jamais un nombre deviné | essai : droit en 2.8, version visée jusqu'à 2.6, l'avertissement nomme 2.7 et 2.8 |
| AC-8 | ⛔ Liste absente d'un manifeste : l'écran dit qu'on ne sait pas. Jamais « rien ne ferme » | essai |
| AC-9 | **Essai d'abord, réel ensuite**, par le même plan qu'une mise à jour. À `PROMUE`, 1391 ramène les droits toute seule. Un échec dans l'essai laisse le réel intact | essai du plan |
| AC-10 | **L'avis à l'administrateur part après tout retour**, demandé ou automatique, une fois par retour, même si le catalogue redémarre. ⛔ **Le retour automatique surtout** : personne ne l'a demandé, et STORY-1391 ne fait que l'écrire au journal (`RETOUR_FAIT`, `automatique`, `alerte`). Le même avis (« Après », plus bas) est ENVOYÉ ici | essais : une mise à jour ratée dans le réel, un avis envoyé, un seul ; ratée dans l'essai seulement, aucun avis de fermeture du réel ; catalogue relancé, quatrième avis du jour |
| AC-11 | L'écran marche au clavier et à 360 pixels ; le bouton du retour n'a jamais le focus à l'ouverture | captures à 1280 et 360 |
| AC-12 | **La route des commandes sert plusieurs types.** `POST /api/instance/v1/commandes` prend une liste FERMÉE de types, chacun avec **son** droit : la réponse à un retour (`instance:mise-a-jour:revenir`), l'assistance de Money Vibes (`commande-support@1`, `instance:support:ouvrir`, écran en STORY-1402). ⛔ Le droit de l'un n'ouvre pas l'autre ; un type inconnu est refusé avant tout dépôt | essais : chaque type avec son droit, avec le droit de l'autre, sans droit ; un type inconnu |
| AC-13 | **L'agent peut vérifier un jeton.** Le gabarit d'installation renseigne `AGENT_AUTH_JWKS`, l'adresse des clés de l'`auth-service` du réel. Il est vide par défaut aujourd'hui (`gabarits/instance/agent.compose.json`) : l'agent refuserait toutes les commandes, `DROIT_INVERIFIABLE`. ⛔ Une installation sans cette adresse ne démarre pas en silence | essai du gabarit ; essai de l'agent, sur l'adresse composée, avec un jeton du réel admis et un jeton de l'essai refusé |

## Les textes

Arbitré par Fable le 2026-12-25, par délégation de l'utilisateur. Ils remplacent les phrases correspondantes de l'arbitrage de 1391.

« S'il y en a » reste dans chaque texte : l'agent connaît les versions, pas les exercices.

| Cas | Avant le retour | Après |
|---|---|---|
| Des versions se ferment | « Cette version de Prospera ne sait pas lire le plan comptable 2027.1. Les exercices commencés avec lui, s'il y en a, seront fermés jusqu'à la prochaine mise à jour : ni saisie, ni calcul, ni dépôt. Les données sont gardées. Prévenez les personnes qui s'en servent avant de continuer, surtout si un dépôt est proche. » | « Retour fait. Fermés jusqu'à la mise à jour : les exercices commencés avec le plan comptable 2027.1, s'il y en a. » |
| L'ancienne version ne connaît que des règles retirées | « Cette version de Prospera ne connaît que des règles fiscales retirées depuis. Les déclarations de cette année, s'il y en a, seront fermées jusqu'à la prochaine mise à jour. » | comme ci-dessus, la version nommée |
| On ne sait pas | « Prospera ne sait pas si cette version sait lire toutes les règles et tous les plans comptables utilisés ici. Des exercices pourraient être fermés jusqu'à la prochaine mise à jour : ni saisie, ni calcul, ni dépôt. Les données sont gardées. Prévenez les personnes qui s'en servent avant de continuer, surtout si un dépôt est proche. » | « Retour fait. Prospera ne sait pas si des exercices sont fermés : ouvrez ceux en cours pour le vérifier. » |
| Rien ne se ferme | « Cette version de Prospera sait lire toutes les règles et tous les plans comptables ouverts ici. Aucun exercice ne sera fermé. » | « Retour fait. Aucun exercice n'est fermé. » |

⛔ « Aucun exercice » ne s'affiche que sur preuve : les deux manifestes portent leur liste, et la différence d'AC-7 est vide. Une liste absente : on ne sait pas.

**Boutons :** « Revenir à la version d'avant » / « Rester sur cette version ».

**Refus (AC-6)**, avec un seul bouton, « Voir la restauration », jamais « Revenir quand même » :

- `RETOUR_AVEC_PERTE` : « La version en service a transformé vos données : la version d'avant ne saurait plus les lire. Prospera ne revient donc pas en arrière d'ici. Pour revenir quand même, il faut restaurer une sauvegarde faite avant cette mise à jour : tout ce qui a été saisi depuis sera perdu. »
- `RETOUR_TROP_TARD` : « Le délai pour revenir à cette version est passé depuis le 12 janvier 2027. Prospera ne le fait plus d'ici. Pour revenir quand même, il faut restaurer une sauvegarde : tout ce qui a été saisi après elle sera perdu. »
- `RETOUR_D_UN_SEUL_PAS`, avec le nom de la seule version possible : « Prospera ne revient que d'une version à la fois, vers celle juste avant (2027.3). Pour revenir à une version plus ancienne, il faut restaurer une sauvegarde : tout ce qui a été saisi après elle sera perdu. »

**Sans le droit :** « Seul un administrateur de l'installation peut revenir à la version d'avant. »

## Qui peut répondre

Arbitré par Fable le 2026-12-25, par délégation de l'utilisateur : **les administrateurs de l'instance seuls**, le premier (1379) et ceux qu'il nomme. Jamais un comptable, un collaborateur, ni un associé par son seul rôle de cabinet. Money Vibes ne répond pas à leur place par l'écran ; le secours sur la machine (AC-2) reste pour une intervention.

Ils portent le rôle système **« Administrateur de l'installation »**, posé par STORY-1379 à la naissance de l'instance, sur site seulement, avec ses gardes et ses textes. Aujourd'hui aucun rôle ne porte `instance:mise-a-jour:revenir` (vérifié sur auth d163ab4) : sans 1379, l'écran serait fermé à tous.

## L'avis à l'administrateur

| Question | Proposition |
|---|---|
| Qui l'envoie | Le catalogue de l'espace **réel**. L'agent ne peut écrire à personne ; le catalogue connaît les versions octroyées et celles qui sont dépréciées |
| Par où | `notification-service`, par la route directe qui sert déjà aux avis d'essai (`EnvoiDAvis`), avec un modèle système neuf, `retour-de-version` |
| À qui | Les porteurs du rôle « Administrateur de l'installation », lus chez auth au moment de l'envoi |
| Ce qui le déclenche | L'agent dit à chaque espace qu'un retour a eu lieu, et lequel. Un retour automatique dans le réel se fait **avant** l'annonce de la version ratée : l'annonce de 1391 ne change pas, le catalogue ne le verrait donc pas. Un champ de plus, facultatif (accepté par B), dans `instance.version.en-service@1` : `dernierRetour { id, de, vers, automatique, le }` |
| Le message n'est pas signé | Seul l'espace réel envoie l'avis. Il ne reprend du message que `de` et `vers`, contrôlés par motif |
| Une seule fois | Clé d'idempotence : l'identifiant du retour. Gardé en base avec l'issue. Trois avis au plus par jour ; au-delà, l'écran et la supervision seulement |
| L'envoi échoue | Le retour n'est jamais bloqué ni défait. L'envoi se rejoue ; après 24 heures, l'issue est `NON_ENVOYE`, l'écran de l'Administration montre l'avis à la prochaine connexion, et la supervision le dit à la centrale. Jamais d'adresse dans un journal |
| Courrier non configuré | Même chose, tout de suite : l'écran et la supervision |

## Où en est le code

Déjà écrit pour 1391, dans une PR à part : la comparaison des deux manifestes, les versions nommées dans `RETOUR_PROPOSE`, et l'avis au journal de l'agent et dans `GET /promotion`. Cette story les emploie, et ajoute la réponse, l'écran et l'envoi.

⚠ La comparaison écrite pour 1391 n'est pas limitée aux codes du droit : l'agent ne les connaît pas. Elle peut nommer un code que ce client n'a pas ; l'écran, servi par le catalogue, applique la limite d'AC-7.

## Reste ouvert

1. **À l'utilisateur, le jour où un client sur site existe** : qui, chez Money Vibes, est prévenu d'un retour ; sous quel délai la mise à jour suivante est due ; qui intervient sur la machine du client quand l'écran ne répond plus (AC-2), et à quel prix ; la procédure écrite pour remplacer un administrateur quand plus personne ne peut le nommer (qui la reçoit, délai, prix).
2. **À un juriste** : l'engagement envers le client si un retour ferme des exercices et qu'un dépôt est manqué (ces textes ne promettent rien) ; la preuve à exiger d'un nouveau représentant légal avant d'émettre un ordre qui donne tout pouvoir sur l'installation, et la forme de l'avenant.
