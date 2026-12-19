# STORY-1300 : le dossier de recouvrement par tiers, ouvert depuis les créances échues

Status: code (poste 2) — fiche écrite le 2026-12-19 **avant le code** (docs #1640) ; code rendu le 2026-12-19 :
prospera-recouvrement-service #3 (`MNV-1300`, tête `12c5d27`, base `dev`), non fusionnée, à intégrer par le poste 1.

**Épic :** EPIC-235 (`epics-distributeur-2026-11-13.md`). **Dépôt :** `prospera-recouvrement-service` (module `recouvrement`, sous-dossier
`dossiers/`). **Dépend de :** STORY-1042/1043 (socle), STORY-1053 (accès : droits, portée), STORY-965 (`paiement.creance.changed@1`, dev de
`paiement`). **Débloque :** STORY-1301 (échelle et file du jour), 1302 (relance), 1303 (promesses), 1304 (blocage du crédit), 1305 (paiement
depuis le dossier) : elles **s'empilent sur `MNV-1300`** et n'ajoutent que des types d'événement, des réglages et des routes. **Hors 1300 :**
les écrans (D) ; la publication de `recouvrement.dossier.changed@1` (pas d'outbox dans le service, voir D-1300-9) ; la balance âgée (lue dans
`paiement`) ; les huit chiffres qui dépendent des stories suivantes (voir D-1300-8).

**Sources :** PRD distributeur FR-113 (dossier), FR-114 (échelle : seul le seuil d'ouverture est pris ici), UJ-4 ; spine distributeur AD-7
(reste dû), AD-9 (faits), AD-16 (portée), AD-21 (piste d'audit), AD-23, AD-27 ; manifeste `recouvrement` (C1, C3, C5, C6, C7) ; code existant
(`socle/acces`, `socle/audit`, `ConsommateurDeFaits`, motif de projection de `ventes-service/commande/credit`).

**Numérotation des FR.** La liste de l'utilisateur (« FR-113, 114 ») et le tracker disent que 1300 réalise FR-113 et FR-114. Dans le PRD, FR-113
est le dossier et FR-114 l'échelle. 1300 réalise **FR-113 en entier** et, de FR-114, **le seul seuil d'ouverture** (« une Créance dépasse le
premier palier ») ; l'échelle elle-même, ses paliers et son ordre sont à 1301 (D-1300-3).

## Pourquoi

Aujourd'hui `recouvrement-service` ne sait rien de l'argent dû : il ne fait que dire s'il est en service. Un responsable du recouvrement ne peut
pas voir quels tiers lui doivent, depuis combien de temps, ni garder la trace de ce qu'il a fait. Cette story pose **le dossier** : il s'ouvre
tout seul quand une Créance échue dépasse le seuil, rassemble les Créances du tiers, garde un journal qu'on ne réécrit pas, et se clôture
quand tout est payé, ou sur décision motivée du DAF. C'est le socle des cinq stories qui suivent.

## Décisions retenues par défaut (contestables)

- **D-1300-1 — Un dossier a un SUJET, pas un tiers : `{ genre, id }`, le genre est une donnée.** Chez le distributeur le genre est `TIERS` et
  l'id est le `tiersId` de la Créance ; chez l'IMF ce sera `PRET`. Aucune branche de code par verticale : une table de données
  `SUJET_PAR_SOURCE` (`FACTURE → TIERS` aujourd'hui) dit quelle source de Créance ouvre quel genre de sujet. Une Créance d'une source absente de
  la table (`ECHEANCE_DE_PRET`, `PRIME`, `HONORAIRE`, `RELEVE_VENTE_COMPTE`) est **écartée avec son motif** (`SOURCE_NON_SERVIE`), jamais à
  moitié projetée ; l'IMF ajoutera sa ligne et son résolveur de prêt avec son épic. Le vocabulaire affiché (« tiers », « prêt ») est donné par
  `genre` (`LIBELLE_DU_GENRE`), servi dans la réponse.
- **D-1300-2 — Les Créances sont LUES, jamais recalculées (AD-7, manifeste « aucune copie »).** `recouvrement` projette
  `paiement.creance.changed@1` dans `recouvrement_creances` (un état absolu par `creanceId`, **la plus haute `revision` l'emporte**, quel que
  soit l'ordre d'arrivée ; deux faits de même révision sont identiques) : c'est un **modèle de lecture**, la Créance reste tenue par `paiement`.
  Le **reste dû** est `restantCertainMineur` (l'argent constaté seul, les avoirs déduits : le même chiffre que l'encours de `commande` et la
  balance âgée) ; un déclaré non validé ne réduit pas ce qu'on relance (AD-7, §1.4 de l'amendement). Une Créance `CLOTUREE` ou de reste nul ne
  pèse rien. Le **retard** est `jour de référence − echeanceLe`, en jours UTC, calculé à la lecture (jamais stocké : il change chaque jour), par
  l'horloge injectée. Un fait d'un périmètre autre que `SOCIETE`, de version inconnue, sans organisation ou sans champ requis est écarté
  avec son motif. **Une devise différente** de celle du dossier ouvert du sujet n'est pas rattachée (un dossier est mono-devise ; XOF partout au
  distributeur) : écartée avec `DEVISE_DIFFERENTE`, comptée dans les journaux.
- **D-1300-3 — Le seuil d'ouverture est un réglage derrière un port (`ReglagesDeRecouvrement`).** Défaut : **J+1** (le premier palier de FR-114,
  « rappel de retard », FR-13). Aujourd'hui le port rend les défauts ; **1301** le branchera sur le premier palier de l'échelle paramétrable de
  l'organisation. Rien n'est écrit en dur dans la règle (`retard >= seuil`). Aucune route de réglage ici (FR-114 : réservé à DIST_ADMIN et au DG,
  tracé : c'est l'échelle de 1301).
- **D-1300-4 — Un dossier s'ouvre de trois façons, une seule règle de rattachement.** (a) Un fait de Créance **échue au seuil**, de reste > 0,
  d'une source servie : le dossier OUVERT du sujet est créé s'il n'existe pas, la Créance lui est rattachée ; (b) **le balayage** : une Créance
  qui devient échue sans qu'aucun fait ne la touche (le temps passe) est rattrapée par un balayage périodique (`BALAYAGE_INTERVALLE_MS`, 1 h par
  défaut, `0` = coupé) et par la route `POST /dossiers/balayage` (droit `recouvrement:regle:definir`) ; (c) **à la main** : `POST /dossiers`
  `{ sujetId, motif }` par `recouvrement:dossier:traiter`, qui rattache **toutes les Créances ouvertes de reste > 0** du sujet (le responsable
  décide d'ouvrir avant l'échéance) ; refus `422 SUJET_SANS_CREANCE` sans aucune. **Un sujet a au plus UN dossier ouvert** : garanti par un index
  unique partiel (`organisationId, sujet.genre, sujet.id` où le statut n'est pas clos), pas par un test applicatif seul ; une création
  concurrente relit le gagnant ; l'ouverture à la main d'un sujet déjà ouvert → `409 DOSSIER_DEJA_OUVERT` avec l'id existant. Les Créances
  **suivantes** en retard du même sujet s'ajoutent au dossier ouvert (événement `CREANCE_RATTACHEE`). Toute l'ouverture est **idempotente et
  convergente** : un rejeu du même fait, ou du balayage, ne crée ni dossier ni événement de plus (clé d'idempotence de l'événement
  `RATTACHEE:<creanceId>`).
- **D-1300-5 — Le statut est DÉRIVÉ du journal, par un registre de types d'événement en donnée.** `TYPES_D_EVENEMENT` dit, pour chaque type,
  son effet sur le statut et s'il est annulable. 1300 le peuple de : `OUVERTURE`, `CREANCE_RATTACHEE`, `CREANCE_SOLDEE`, `NOTE`, `CLOTURE`,
  `ANNULATION`. Il **déclare déjà** les effets des types que les stories suivantes enregistreront : `RELANCE_ENVOYEE → EN_RELANCE` (1302),
  `PROMESSE_ENREGISTREE → PROMESSE_EN_COURS` (1303), `VISITE_PLANIFIEE → VISITE_PLANIFIEE` (1305), `CONTENTIEUX_DECIDE → CONTENTIEUX`. Le statut
  est la fonction pure `deriverLeStatut(journal)` : le dernier événement à effet **non annulé** l'emporte ; un événement annulé n'a plus
  d'effet ; sans effet : `OUVERT`. Le statut est aussi **stocké** sur le dossier (la colonne du kanban, filtrable) et **recalculé** après chaque
  événement, jamais écrit ailleurs. `RESOLU` (tout est soldé) et `ABANDONNE` (clôture par le DAF) sont posés par la clôture (D-1300-7). Test
  exigé : **chaque action du registre change la colonne** ; un type sans entrée au registre est refusé à l'écriture (le journal ne reçoit que des
  types connus).
- **D-1300-6 — Le journal est en ajout seul, par dossier, et chaque ligne dit qui et quand.** `recouvrement_dossier_evenements` : `rang` (1, 2, 3…
  par dossier, index unique `dossierId + rang`, une course se rejoue), `type`, `auteur { userId, roles }` (`SYSTEME` pour la projection et le
  balayage), `le`, `charge`, `cle` d'idempotence (index unique `dossierId + cle`, rejeu = même événement), `annule` (rang visé par une annulation).
  Aucune route ne modifie ni ne supprime une ligne. L'**annulation** (`POST /dossiers/{id}/annulations { rang, motif }`) est un événement
  `ANNULATION` qui renvoie à l'événement visé : elle n'est admise que pour **le dernier événement annulable non annulé** (« annuler la dernière
  action »), `409 ANNULATION_REFUSEE` sinon (déjà annulé, pas le dernier, type non annulable) ; on désigne le rang pour qu'un **rejeu ne puisse
  pas annuler l'action d'avant**. Les actes qui engagent (ouverture à la main, clôture, annulation, abandon) vont **aussi** dans la piste d'audit
  chaînée du module (`recouvrement_audit`, AD-21) avec acteur, rôle, avant, après et motif.
- **D-1300-7 — La clôture : reste nul, ou décision motivée ; l'abandon est au DAF seul.** `POST /dossiers/{id}/cloture { motif }`.
  *Reste dû nul* (toutes les Créances rattachées soldées ou clôturées) : le dossier se clôt **tout seul** (`CLOTURE`, auteur `SYSTEME`, statut
  `RESOLU`) dès qu'un fait solde la dernière, et un responsable (`recouvrement:dossier:traiter`) peut le constater à la main. *Reste dû non nul* :
  c'est un **abandon de créance** (FR-113, FR-13) : il exige un droit **neuf** `recouvrement:creance:abandonner`, attribué au **DAF seul** (le
  commercial n'a même pas `dossier:traiter` pour clore), un motif de 10 caractères au moins, statut `ABANDONNE`, le reste abandonné écrit dans
  l'événement et la piste. Sans le droit : `403 DROIT_INSUFFISANT`. **Aucune écriture comptable ici** : l'abandon validé et la provision sont
  FR-129 / FR-117 (suite). Un dossier clos ne se rouvre pas : une nouvelle Créance échue du sujet ouvre un **nouveau** dossier.
  Une Créance rattachée à un dossier clos qui redevient due (contre-passation) est rattachée de nouveau par la règle D-1300-4.
- **D-1300-8 — Lectures : la portée est appliquée par le serveur ; les chiffres calculables le sont, les autres sont nommés.**
  `GET /dossiers` (filtres `statut`, `sujetId`, page de 50, tri par montant en jeu décroissant), `GET /dossiers/{id}` (dossier, Créances avec
  reste dû et retard, journal), `GET /dossiers/chiffres`. La **portée** (`reseau.portee.changed@1`) s'applique sur `noeudId` : une portée
  restreinte ne voit que les nœuds listés, **aucune portée = rien** (échec fermé, `conditionDePortee`), `TOTALE` = tout dans l'organisation ;
  un dossier hors portée répond **`404 DOSSIER_INTROUVABLE`** (anti-énumération). Les écritures exigent la portée d'**écriture**.
  **D'où vient le nœud d'un dossier ?** Les faits de Créance ne le portent pas : le dossier naît avec `noeudId: null` (visible des seuls
  membres à portée totale, échec fermé) ; l'ouverture à la main peut le fixer (`noeudId`, dans la portée d'écriture de l'appelant) ; la
  **demande à D (`pdv`/`reseau`)** : un fait donnant la zone du tiers, pour que « Mes dossiers » d'un agent à portée restreinte se remplisse
  (Q-PO-1300-3). Des **huit chiffres** de FR-113, 1300 en sert quatre : dossiers en cours, montant en jeu, dossiers résolus, dossiers en
  contentieux. Les quatre autres appartiennent à des stories qui ne sont pas là : *recouvré du mois* (encaissements sur dossiers, 1305), *taux de
  réponse* et *relances automatiques du jour* (1302), *visites planifiées à venir* (1305/terrain) ; la route ne les invente pas, la réponse
  porte `chiffresNonServis: [...]` qui les nomme.
- **D-1300-9 — Rien n'est publié par 1300.** `recouvrement.dossier.changed@1` (manifeste C5) exige une outbox transactionnelle que le service
  n'a pas (aucun producteur Kafka dans le socle) ; la bâtir ici élargirait la story de moitié et la dupliquerait avec 1304, dont le fait
  `recouvrement.credit.bloque@1` en a besoin le premier. Elle arrive **avec 1304**. Pour ne rien fermer : le dossier porte une **`revision`**
  strictement croissante à chaque changement (état absolu publiable plus tard, la plus haute l'emporte) et le journal porte tout ce qu'un fait
  d'état résumera. La lecture du dossier par l'agent de terrain (« sa dernière relance, sa promesse », sans probabilité ni provision) passe par
  ce fait et par `terrain` (1306 et suivantes) : pas de route ici (Q-PO-1300-4).
- **D-1300-10 — Le consommateur et ses garde-fous.** Groupe `recouvrement-service.creances` (`KAFKA_CREANCES_GROUP_ID`), **depuis le début**
  (`ConsommateurDeFaits` du socle : topics créés avant l'abonnement, `metadataMaxAge` de 10 s, inscrit à la santé), topic
  `paiement.creance.changed` ; un message illisible est écarté avec son motif ; une panne de base lève et Kafka rejoue. L'organisation vient du
  **fait**, jamais d'un en-tête ; elle est vérifiée comme un ObjectId. Aucune lecture ne franchit l'organisation : tout accès aux dossiers,
  Créances et événements est filtré par l'organisation **du jeton** (`tenantId`), jamais par un paramètre de la requête.
- **D-1300-11 — Le module reste séparable (C4, AD-3).** Tout vit sous `src/modules/recouvrement/dossiers/` ; les collections sont préfixées
  `recouvrement_` ; le module n'importe aucun autre module du service ; l'adaptateur MongoDB est derrière un port (`DepotDesDossiers`) que les
  tests remplacent par une copie en mémoire (aucun MongoDB sur ce poste), et une suite d'intégration (`test/integration`, vrai MongoDB, à jouer
  sur le poste 1) prouve l'adaptateur réel : index uniques, course d'ouverture, révision.

## ⚠ Contrats (annoncés avant le code)

**`prospera-recouvrement-service`** (préfixe `/api/v1/recouvrement`, garde `RECOUVREMENT_NOT_ENTITLED`, droits du membre lus à `/moi/droits`) :

- `GET /dossiers?statut=&sujetId=&page=` → `{ dossiers: [{ id, sujet: { genre, id, libelle }, statut, devise, montantEnJeuMineur,
  nbCreances, plusAncienneEcheanceLe, joursDeRetardMax, ouvertLe, ouvertPar, noeudId, revision }], page, total }`. Droits : `dossier:traiter`
  | `relance:envoyer` | `promesse:enregistrer`. Portée de lecture.
- `GET /dossiers/{id}` → le dossier + `creances: [{ creanceId, source, sourceId, restantCertainMineur, echeanceLe, joursDeRetard, echue,
  statut }]` + `journal: [{ rang, type, auteur, le, charge, annule }]`. `404 DOSSIER_INTROUVABLE` (autre organisation et hors portée compris).
- `GET /dossiers/chiffres` → `{ dossiersEnCours, montantEnJeuMineur, dossiersResolus, dossiersEnContentieux, chiffresNonServis: [...] }`. Droits :
  `dossier:traiter` | `balance:consulter`.
- `POST /dossiers` `{ sujetId, motif, noeudId? }` → `201` le dossier ; `409 DOSSIER_DEJA_OUVERT` (`details.dossierId`) ; `422 SUJET_SANS_CREANCE`.
  `dossier:traiter`, portée d'écriture.
- `POST /dossiers/{id}/notes` `{ texte }` (1 à 1 000 caractères, en-tête facultatif `Idempotency-Key`) → `201` ; `POST /dossiers/{id}/annulations`
  `{ rang, motif }` → `201` ; `POST /dossiers/{id}/cloture` `{ motif, abandon? }` → `200`. `409 DOSSIER_CLOS`, `409 ANNULATION_REFUSEE`
  (`details.raison`), `409 RESTE_DU_NON_NUL` (il reste un dû et `abandon` n'est pas demandé), `403 DROIT_INSUFFISANT` (abandon sans
  `creance:abandonner`), `400 MOTIF_TROP_COURT`.
- `POST /dossiers/balayage` → `{ examinees, ouvertes, rattachees }` (`regle:definir`, organisation du jeton seulement).
- **Droit neuf** `recouvrement:creance:abandonner` (manifeste C7, **DAF seul** par défaut) → **demande à B (auth-service, catalogue des droits et
  rôles par défaut)** ; tant qu'il n'est pas au catalogue, personne ne peut abandonner (échec fermé).
- **Consomme** `paiement.creance.changed@1` (déjà au manifeste, C5). **Ne publie rien** (D-1300-9). Configuration : `KAFKA_CREANCES_GROUP_ID`,
  `BALAYAGE_INTERVALLE_MS`. Collections neuves : `recouvrement_creances`, `recouvrement_dossiers`, `recouvrement_dossier_evenements`.
- **→ D (écrans)** : « Mes dossiers » lit `GET /dossiers`, le dossier lit `GET /dossiers/{id}`. **→ D (reseau/pdv)** : un fait donnant le nœud
  (zone) du tiers (Q-PO-1300-3).

## Questions au PO (réponse en bloc, défauts appliqués)

- **Q-PO-1300-1** — le reste dû que le dossier somme est `restantCertainMineur` (les avoirs déduits, le déclaré non validé non déduit),
  comme l'encours de `commande`. Défaut : cela.
- **Q-PO-1300-2** — l'abandon de créance : droit neuf `recouvrement:creance:abandonner`, DAF seul, motif de 10 caractères au moins ; aucune
  écriture comptable ici. Défaut : cela.
- **Q-PO-1300-3** — le nœud (zone) du tiers : le dossier naît sans nœud (visible des seuls membres à portée totale) tant que `reseau` ou
  `pdv` ne publie pas la zone du tiers. Défaut : cela, demande à D ; l'ouverture à la main peut fixer le nœud.
- **Q-PO-1300-4** — lecture du dossier par l'agent de terrain : par le fait `recouvrement.dossier.changed@1` (avec 1304), pas par une route
  de 1300. Défaut : cela.
- **Q-PO-1300-5** — un dossier est mono-devise ; une Créance d'une autre devise du même sujet n'est pas rattachée (XOF partout). Défaut :
  cela.
- **Q-PO-1300-6** — balayage : intervalle d'une heure dans le processus (idempotent, sûr à plusieurs instances) ; un ordonnanceur
  distribué viendra avec les paliers AUTO de 1301 si le poste 1 l'exige. Défaut : cela.

## Critères d'acceptation

- **AC-1 (projection)** : un fait de Créance écrit l'état ; un fait de révision plus basse ou égale ne le change pas ; l'ordre d'arrivée ne
  change pas l'état final ; un fait illisible, d'un autre périmètre, d'une source non servie ou d'une devise différente est écarté avec son motif.
- **AC-2 (ouverture automatique)** : une Créance échue au seuil, de reste > 0, ouvre le dossier du sujet et s'y rattache ; une Créance non échue
  ou soldée n'ouvre rien ; un rejeu ne crée ni dossier ni événement ; deux ouvertures concurrentes du même sujet donnent **un** dossier.
- **AC-3 (un dossier ouvert par sujet)** : la seconde Créance en retard du sujet rejoint le dossier ouvert ; le montant en jeu est la somme des
  restes dus ; après clôture, une nouvelle Créance échue ouvre un autre dossier.
- **AC-4 (ouverture à la main)** : rattache les Créances ouvertes du sujet ; `SUJET_SANS_CREANCE`, `DOSSIER_DEJA_OUVERT` ; écrit la piste.
- **AC-5 (statut dérivé)** : chaque type du registre fait changer le statut comme déclaré ; une annulation rend la colonne d'avant ; un type
  inconnu est refusé ; la fonction est pure.
- **AC-6 (journal)** : ajout seul, rangs sans trou, auteur et heure sur chaque ligne ; annulation = événement qui renvoie à l'annulé, admise
  pour le seul dernier événement annulable non annulé ; rejouée, elle est refusée.
- **AC-7 (clôture)** : reste nul → `RESOLU` automatiquement et par `SYSTEME` ; reste non nul → refus sans le droit d'abandon, `ABANDONNE` avec ;
  motif obligatoire ; un dossier clos refuse tout acte.
- **AC-8 (portée et organisation)** : un membre sans portée ne voit rien ; une portée restreinte ne voit que ses nœuds ; un dossier d'une autre
  organisation ou hors portée répond 404 ; l'organisation vient du jeton.
- **AC-9 (droits)** : chaque route déclare un droit ; sans lui `403 DROIT_INSUFFISANT` ; le commercial (sans `dossier:traiter`) ne clôt pas.
- **AC-10 (retard)** : `joursDeRetard` = jour de référence − échéance, jamais négatif dans l'affichage d'« échue », calculé par l'horloge.

## Preuves attendues (poste 2, sans Docker)

Lint, `tsc`, build, tests unitaires (règles pures, projection, ouverture, statut, journal, clôture, contrôleur par appel direct et par HTTP avec
dépôt en mémoire), **mutations rouges** sur les règles neuves. **À prouver sur le poste 1** : `docker compose up` (câblage Nest, consommateur Kafka,
topic `paiement.creance.changed`), suite d'intégration sur vrai MongoDB (index uniques partiels, course d'ouverture, rang du journal, révision),
e2e avec `paiement` réel, droit `recouvrement:creance:abandonner` au catalogue d'auth.

## Livraison (poste 2)

PR de code : **prospera-recouvrement-service #3** (`MNV-1300`, tête `12c5d27`, base `dev`), non fusionnée. PR de docs : #1640 (fiche et
contrat), #1643 (manifeste : droit `recouvrement:creance:abandonner`, source copiée à l'octet, commit `55744a4`).

- **Écarts à la fiche** : la clôture prend `abandon` (booléen) en plus du motif, pour qu'on n'abandonne jamais sans l'avoir demandé
  (`409 RESTE_DU_NON_NUL` sinon) ; un recalcul qui constate « tout est soldé » clôt le dossier (`RESOLU`, `SYSTEME`) et la demande de clôture
  à la main rend alors ce dossier clos sans erreur ; la Créance soldée n'écrit qu'**un** événement `CREANCE_SOLDEE` par dossier (clé
  `SOLDEE:<creanceId>`) ; l'ouverture à la main d'un membre à portée restreinte exige `noeudId` (sinon il ne verrait pas son dossier) ;
  le garde-fou de la portée d'écriture vide répond `403 PORTEE_INSUFFISANTE`.
- **Fichiers communs touchés** : `config/configuration.ts` et `env.validation.ts` (`KAFKA_CREANCES_GROUP_ID`, `BALAYAGE_INTERVALLE_MS`),
  `recouvrement.module.ts` (collections, contrôleur, service, consommateur, balayage), `module.manifest.ts` et
  `socle/manifestes/sources-des-manifestes.ts` (nouvelle empreinte). Aucun fichier du socle d'accès modifié.
- **Prouvé sans Docker** : `eslint --max-warnings 0` sur le dépôt, `tsc --noEmit`, `nest build` : verts. Jest : **38 suites vertes sur 40, 434
  tests verts** ; les 2 suites rouges (`app.module.invariant`, `app-cablage.invariant`, 5 tests) chargent le binding Kafka et sont rouges
  aussi sur `origin/dev` (« à rejouer sur le poste 1 »), comme `test/socle.e2e-spec.ts`. Suites neuves (7, **127 tests**) : règles pures,
  lecture du fait, service (projection, ouverture, balayage, ouverture à la main, journal, annulation, clôture, portée, lectures),
  consommateur, balayage, contrôleur par HTTP avec **les vraies gardes** (modules, droits) et le vrai `ValidationPipe`, et le **contrat du
  dépôt** joué sur la copie en mémoire (12 cas : plus haute révision, un dossier ouvert par sujet en course, rangs et clés du journal en
  course, candidates du balayage, portée, chiffres). **Mutations : 30 sur 30 tuées** (seuil `>=`, signe du retard, reste nul compté, non
  échue admise, annulation ignorée, déjà annulé, pas le dernier, source `PRIME`, abandon posé en `RESOLU`, somme des Créances non dues,
  effet de la relance, droit du DAF, abandon implicite, motif d'abandon, portée, clôture automatique, dossier abandonné rouvert, seuil
  ignoré, sujet sans Créance, annulation concurrente, dossier déjà ouvert, auteur de la note, motif, piste, devise, périmètre, organisation
  du fait, échéance illisible, droit de la route de clôture, clé du journal) ; trois ont d'abord survécu (résumé, motif d'ouverture,
  route de clôture) : tests renforcés, puis tuées.
- **Reste au poste 1** : `docker compose up` (câblage de `DossiersController`, `ConsommateurDesCreances`, `BalayageDesDossiers`, topic
  `paiement.creance.changed`) ; `npm run test:int` sur vrai MongoDB (`test/integration/dossiers.int-spec.ts`, fourni, **non joué** : le
  contrat du dépôt sur l'adaptateur réel, index unique partiel `ouvert: true`, courses d'ouverture et de rang) ; e2e avec la chaîne
  complète (JWT RS256) et un `paiement` réel (un fait publié, un dossier ouvert) ; les 2 suites Kafka ; le droit
  `recouvrement:creance:abandonner` au catalogue d'auth et au rôle DAF (→ B).
- **Pour 1301 → 1305** : branche de base **`MNV-1300`** (PR #3). Points d'extension : `DossiersService.enregistrerUneAction(org, dossierId,
  type, auteur, charge, cle)` (un événement au journal, statut recalculé, idempotent par `cle`) ; le registre `TYPES_D_EVENEMENT`
  (`regles.ts`) porte déjà les effets de `RELANCE_ENVOYEE`, `PROMESSE_ENREGISTREE`, `VISITE_PLANIFIEE`, `CONTENTIEUX_DECIDE` ; le port
  `ReglagesDeRecouvrement` (seuil d'ouverture) à brancher sur le premier palier de l'échelle (1301) ; `SUJET_PAR_SOURCE` (`types.ts`) et
  `LIBELLE_DU_GENRE` pour le prêt de l'IMF ; `Dossier.revision` pour le fait `recouvrement.dossier.changed@1` (outbox à bâtir avec 1304) ;
  `DepotDesDossiers` (port) + `testing/depot-en-memoire.ts` + `testing/contrat-du-depot.ts` pour tout nouvel accès aux données.
