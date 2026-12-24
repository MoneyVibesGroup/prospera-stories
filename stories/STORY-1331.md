# STORY-1331 : la conquête : l'entonnoir et son goulot, les garde-fous de la première commande et du carnet

Status: in-progress (poste 2) — fiche écrite le 2026-12-24 **avant le code**.

**Épic :** EPIC-238. **Exigences :** FR-78 (entonnoir et goulot), FR-79 (garde-fous). **Dépôt :** `prospera-terrain-service`, module `conquete-objectifs`.
**Dépend de :** STORY-1330 (PR terrain #10, branche `MNV-1330`, **non fusionnée**, sur #9, #8, #7, #6, #5). **Backend seul, sans Docker, sans rien changer dans `paiement`**
(consigne de l'utilisateur du 24/12).

**Sources :** PRD distributeur FR-76 à FR-79, annexe B.2 ; fiche 1330 ; spine distributeur AD-12 (un garde-fou est un paramètre versionné ; « un seul propriétaire par
paramètre : le seuil de 1,5 M : `conquete-objectifs` »), AD-20.

## Pourquoi

La démo affichait des chiffres sur un registre fixe et ne bloquait rien. Cette story fait lire au responsable des ventes un entonnoir calculé sur le carnet réel, et
fait **refuser par le serveur** l'action risquée que ce module porte, avec la valeur du paramètre et la valeur constatée.

## Décisions retenues par défaut (contestables)

- **D-1331-1 — L'entonnoir se calcule à la lecture**, sur les prospects que l'appelant voit (les siens et sa portée de lecture), non retirés, `noeudId` facultatif. Aucun
  registre tenu à part, aucune limite de 1 000. Droits : `prospect:gerer` ou `objectif:consulter`.
- **D-1331-2 — Étapes et goulot.** Pour chacune des cinq étapes `RECENSE → … → PREMIERE_COMMANDE` : `atteints` (prospects non perdus à cette étape ou plus loin),
  `pourcentDesRecenses` (`atteints / atteints de RECENSE`, `null` si aucun), `bloques` (à cette étape **maintenant** et depuis plus de `bloqueApresJours`). Le goulot est
  l'étape qui a le plus de bloqués ; à égalité, **la plus en amont** ; sans bloqué (ou sans prospect) : `null` (« aucun goulot »).
- **D-1331-3 — La perte se classe au moment où on la déclare.** `POST …/perdu` exige `categorie` : `CONCURRENT_EXCLUSIF`, `EXCLUSIVITE` (**non évitables**), `PRIX`,
  `CONDITIONS_DE_PAIEMENT`, `LIVRAISON`, `SANS_SUITE`, `AUTRE` (**évitables**). Une perte enregistrée sans catégorie (avant cette story) est `NON_CLASSE`, ni l'un ni
  l'autre. Le motif libre reste obligatoire. L'entonnoir rend les pertes par catégorie et les totaux.
- **D-1331-4 — Les neuf chiffres de l'en-tête** : chacun `{ valeur, statut }`. Calculés : `zonesEnConquete` (statut `CONQUETE`), `recensementPourcent`
  (Σ recensés / Σ estimés des zones **non abandonnées qui ont une estimation** ; sans estimation : `null`), `prospectsActifs` (ni perdus, ni retirés, ni à la première
  commande), `dossiersBloques`. `reachatM1`, `survieM3`, `ouverturesOrphelines`, `valeurNette` (1332, 1333) et `alertesCritiques` (ses deux sources arrivent avec 1332
  et 1333) : `{ valeur: null, statut: 'NON_DISPONIBLE' }`, **jamais 0**.
- **D-1331-5 — Les garde-fous sont des paramètres versionnés** du module, ajoutés au même objet : `plafondPremiereCommandeMineur` (1 500 000, XOF),
  `acomptePourcent` (50), `facteurCaEstime` (2), `distanceMaxKm` (35), `dormantApresJours` (21), `scoreFortPotentiel` (60). Une version écrite avant cette story est
  complétée par les valeurs par défaut à la lecture. La passation à 45 jours est ajoutée par 1333 avec ce qui l'emploie.
- **D-1331-6 — Changer un paramètre exige un droit neuf `conquete-objectifs:parametres:modifier`** (DG et DIST_ADMIN par défaut). *Correction de 1330* : elle le
  donnait à `objectif:definir`, que RESP_VENTES porte aussi, alors que FR-79 réserve le paramétrage à l'administrateur. Même précédent que
  `terrain:parametres:modifier`. Tant que le catalogue d'`auth` ne le porte pas (demande à B), `PUT /parametres` répond 403 à tous.
- **D-1331-7 — La distance au dépôt est une saisie de la zone** (`POST zones/{noeudId}/desserte` `{ distanceDepotKm, motif }`), droit `objectif:definir` (responsable
  des ventes) et portée d'écriture, avec auteur, date, historique, clé d'idempotence. Le chargé de prospection ne la saisit pas : il ne pose pas lui-même la valeur qui
  le bloque. Aucun fait lu ne donne la position d'un dépôt.
- **D-1331-8 — La distance bloque `ENVOYER_OFFRE`, à échec fermé.** Au-delà : `409 DISTANCE_AU_DELA_DU_RENTABLE` ; distance non saisie : `409 DISTANCE_INCONNUE`.
  `details = { gardeFou, parametre: { distanceMaxKm }, constate: { distanceDepotKm } }`. Un rejeu d'une offre déjà passée n'est pas rejugé.
- **D-1331-9 — La seule levée est la validation du responsable des ventes** : `POST prospects/{id}/derogations` `{ motif }`, droit `objectif:definir` et portée
  d'écriture ; auteur, date, motif, distance constatée et limite gardés (historique et piste d'audit). Elle couvre la distance constatée : une distance ensuite saisie
  plus grande la périme. Sans rien à lever : `409 DEROGATION_SANS_OBJET`.
- **D-1331-10 — Capacité de paiement et CA estimé** : `POST prospects/{id}/evaluation` `{ capacitePaiement?, caEstimeMensuelMineur? }`
  (`COMPTANT | CREDIT_7J | CREDIT_30J | INCONNUE`), droit `prospect:gerer`. L'acompte est `EXIGE` quand `CREDIT_30J` et `CA > facteurCaEstime × plafond`
  (strictement), `NON_EXIGE` sinon, `INDETERMINE` si l'une des deux informations manque (**jamais** « non exigé » par défaut).
- **D-1331-11 — La première commande se refuse chez `commande`, pas ici.** Ce module possède le seuil ; il le **porte dans son fait**
  (`plafondPremiereCommandeMineur`, `devise`) pour que `pdv` donne ce plafond au point de vente `PROSPECT` (FR-76). Le refus `PLAFOND_PREMIERE_COMMANDE`, l'acompte de
  50 % et la validation du DAF sont des demandes au groupe D (`ventes`). Aucun fait neuf ; `PREMIERE_COMMANDE` n'est posée ni à la main ni ici (1332).
- **D-1331-12 — Dormant : 21 jours sans contact dans la même étape.** Un contact est un changement d'étape ou une **relance** (`POST prospects/{id}/relances`
  `{ note }`). Une relance remet le compte du dormant à zéro, **pas** celui du « bloqué » (âge de l'étape). La clôture avec motif est `…/perdu`.
- **D-1331-13 — Alertes** : `GET alertes` (droit `prospect:gerer`, mêmes prospects visibles), triées `CRITIQUE`, `HAUTE`, `MOYENNE` puis les plus anciennes :
  `DISTANCE_AU_DELA_DU_RENTABLE` (`MOYENNE`, dérogation signalée) ; `DOSSIER_DORMANT` (`HAUTE` si score ≥ 60, sinon `MOYENNE`, avec l'action à mener). Le score reste
  « non défini » (FR-77) : la règle « fort potentiel » est écrite et éprouvée, aucune alerte ne l'atteint aujourd'hui. Les alertes de première commande (1332) et
  d'ouverture orpheline (1333) sont nommées dans `nonDisponibles`, jamais comptées à 0.

## Questions au PO (réponse en bloc, défauts appliqués)

- **Q-PO-1331-1** — À égalité de bloqués, le goulot est l'étape la plus en amont. Défaut : cela.
- **Q-PO-1331-2** — La liste des catégories de perte de D-1331-3 ; seules l'exclusivité et le concurrent exclusif sont non évitables. Défaut : cela.
- **Q-PO-1331-3** — Une distance non saisie bloque l'offre comme une distance trop grande. Défaut : cela.
- **Q-PO-1331-4** — Le responsable des ventes peut lever la distance d'un de ses propres prospects. Défaut : oui (la levée est tracée à son nom).
- **Q-PO-1331-5** — Un dossier dormant à fort potentiel propose « relancer », les autres « clôturer : le dossier ne rembourse pas son coût d'acquisition ». Défaut : cela.
- **Q-PO-1331-6** — Le paramétrage de la conquête est réservé à DG et DIST_ADMIN (droit neuf). Défaut : cela.

## Critères d'acceptation

- **AC-1 (entonnoir)** : comptes cumulés sur les seuls prospects visibles, perdus et retirés exclus ; pourcentage des recensés ; sans prospect : 0 partout et goulot `null`.
- **AC-2 (goulot)** : bloqués par étape (> `bloqueApresJours`) ; goulot = le plus de bloqués, égalité = l'amont, aucun bloqué = `null`.
- **AC-3 (pertes et en-tête)** : catégorie obligatoire ; évitables, non évitables et non classés ; les neuf chiffres, les non calculables à `null` et `NON_DISPONIBLE`.
- **AC-4 (distance)** : offre refusée au-delà et sans distance, permise à 35 km pile ; la saisie exige `objectif:definir` et la portée ; la levée aussi ; levée tracée,
  périmée par une distance plus grande ; rien ne change en cas de refus.
- **AC-5 (première commande)** : acompte exigé, non exigé, indéterminé ; le fait porte le plafond courant.
- **AC-6 (dormant et alertes)** : relance, dormance, gravités, tri, portée.
- **AC-7 (paramètres)** : six paramètres neufs validés fermés ; versions anciennes complétées ; écriture par le droit neuf seul.
- **AC-8 (preuves)** : `tsc`, lint, build, unitaires, e2e sans pile, intégration sur `mongod` local, mutations.

## Preuves attendues (poste 2, sans Docker)

Comme 1330. **À prouver sur le poste 1** : `docker compose up`, vrai broker Kafka, relais de l'outbox, le droit neuf au catalogue d'`auth`.
