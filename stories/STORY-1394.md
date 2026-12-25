# STORY-1394 : la carte brune et les recours par compagnie au T2 ; la provision à la clôture et à la réouverture

Status: code (poste 2) — fiche écrite le 2026-12-25 **avant le code** ; code rendu le 2026-12-25, corrigé le même jour (réponse du PO à Q-PO-1394-1) : assurance PR **#34** (`MNV-1394`, tête `e033509`, base `MNV-1367`), non fusionnée.

**Complexité :** moyenne (deux faits sans ordre entre eux, idempotence par fait).

**Épic :** EPIC-216 — **Dépôt :** `prospera-assurance-service` (module `assurance`).
**Dépend de :** 994, 1339, 1340, 1367, 1380 (assurance), 1392 (faits, sinistres #64, plateforme #88). Base `MNV-1367`.
**Ancrage :** FR-266, FR-104 et FR-105 (PRD §5.9 : la clôture ramène la provision à zéro), AD-3, AD-11, AD-16, AD-23.
**Hors story :** `paiement`, `prospera-sinistres-service`, `prospera-plateforme`, tout écran, tout fichier Docker.

## Pourquoi

Depuis 1392, `sinistres` émet `dossier.cloture` et `.rouvert` et porte `carteBrune` et `compagnieAdverse` dans `dossier.changed`. Le T2 (1367) les dit « non disponibles », et aucune provision n'est ramenée à zéro à la clôture : `assurance` ne consommait que les propositions (994) et la fraude confirmée (1380).

## Critères d'acceptation

| # | Critère | Preuve |
|:--:|---|---|
| AC-1 | `sinistres.dossier.cloture@1` ramène la provision en vigueur à zéro : un seul mouvement, motif `CLOTURE`, origine `SYSTEME`, `propositionId` = l'`eventId` du fait ; la cession suit | tests, mutations |
| AC-2 | Rien à écrire (aucune provision, déjà à zéro) : le fait est gardé, aucun mouvement ; un fait rejoué n'écrit rien ; refus et sans suite (aucun `cloture`) : sans effet | tests, mutations |
| AC-3 | `sinistres.dossier.rouvert@1` rétablit le montant d'avant un zéro de clôture, quel que soit le statut quitté (D-1394-9) : motif `REOUVERTURE` ; provision reposée depuis, ou soldée pour un autre motif : aucun mouvement | tests, mutations |
| AC-4 | Les deux faits arrivent dans n'importe quel ordre : seule la dernière étape du cycle (plus haute `versionEtat`) agit | tests, mutations |
| AC-5 | Une proposition faite avant la dernière clôture et reçue après elle est gardée, rejetée (`ANTERIEURE_A_LA_CLOTURE`) ; de même un zéro de clôture proposé avant la réouverture (`ANTERIEURE_A_LA_REOUVERTURE`) ; le responsable ne peut pas accepter une révision périmée | tests, mutations |
| AC-6 | La remise à zéro et le rétablissement ne comptent pas dans l'écart cumulé du seuil de validation | tests, mutations |
| AC-7 | L'export comptable (1340) porte la reprise (clôture) et la dotation (réouverture), avec leur motif | tests |
| AC-8 | Un corporel soldé par sa clôture n'est pas signalé « à vérifier » dans l'état des provisions (1339, AC-8) | tests, mutations |
| AC-9 | T2, carte brune : comptes par pays et bureau, stock et flux, dès qu'un dossier du trimestre porte la marque ; les autres sont comptés à part (« sans information, dont les dossiers antérieurs à la transmission ») ; aucun dossier marqué : `NON_DISPONIBLE` avec la raison | tests, e2e, mutations |
| AC-10 | T2, recours entre compagnies : les dossiers de volet `RECOURS` ventilés par compagnie adverse ; les « non renseignée » à part ; aucun renseigné alors qu'il y en a : `NON_DISPONIBLE` avec la raison ; montants `NON_DISPONIBLE` | tests, e2e, mutations |
| AC-11 | Une provision rouverte est « provisoire, à confirmer depuis le … » : `statut` et `aConfirmerDepuis` à la lecture ; absents sans réouverture | tests, e2e, mutations |
| AC-12 | Le même montant proposé après la réouverture confirme (mouvement tracé, sans responsable) ; une autre somme révise (seuil habituel) ; antérieur à la réouverture ou motif `CLOTURE` : ne confirme pas | tests, mutations |
| AC-13 | `GET …/provisions/a-confirmer` : par organisation, la plus ancienne d'abord, ancienneté en jours entiers, `enAlerte` au-delà de 15 jours (paramètre) ; lecteurs de la provision seuls | tests, e2e, mutations |
| AC-14 | Export de 1340 : colonne « À confirmer depuis » (JJ/MM/AAAA) ajoutée en fin, sur la seule dotation de la dernière réouverture encore à confirmer à la production | tests, e2e, mutations |
| AC-15 | Le solde de clôture proposé par une personne ne compte pas dans l'écart cumulé (défaut trouvé : toute petite révision après réouverture partait au responsable) | tests, mutations |

## Décisions retenues (contestables)

- **D-1394-1** : deux faits, un groupe neuf `assurance.sinistres-cycle`, depuis le début ; les étapes sont gardées dans `assurance_provisions_cycles` (une par `eventId`), dans la transaction du mouvement.
- **D-1394-2** : le corporel est soldé comme les autres à la clôture (elle suit le règlement, transition 22) ; la règle « le système ne touche pas un corporel » ne vise que la fraude (1380).
- **D-1394-3** : un mouvement du système n'est écrit qu'une fois par fait ; la provision posée par une personne après l'étape n'est pas écrasée.
- **D-1394-4** : sur le fil (`assurance.provision.changed@1`), le mouvement `REOUVERTURE` part avec le motif `REGULARISATION` : le contrat publié et `sinistres` (liste fermée de motifs lus) ne connaissent pas encore `REOUVERTURE` ; l'envoyer ferait écarter le fait et laisser la provision à zéro chez `sinistres`. Le mouvement, l'export et les écrans d'`assurance` portent `REOUVERTURE`. Demande à `plateforme` puis `sinistres`.
- **D-1394-5** : le T1 ne change pas. `.ouvert` part au passage au statut `OUVERT`, pas à l'inscription (Q-PO-1367-1) : il ne dit rien de « ouvert » au sens du T1 ; `.cloture` ignore le refus et le sans suite, que le T1 compte comme clos. `dossier.changed` reste la seule source.
- **D-1394-6** : la compagnie adverse est un texte libre : regroupée sans tenir compte de la casse ni des espaces doublés.
- **D-1394-7** (répond à Q-PO-1394-1, réponse du PO du 25/12) : à la réouverture, `assurance` remet la dernière provision avant clôture au statut « provisoire, à confirmer » ; le gestionnaire confirme ou révise avec un motif. **PRD §5.9 respecté : le gestionnaire repose ; prudence : jamais à zéro entre-temps.** Le marqueur n'est pas stocké : il se déduit de la dernière étape et des mouvements. Délai d'alerte en données (`confirmation-2026.1.json`, 15 jours ; les règles 2026.1 publiées ne se modifient pas).
- **D-1394-8** : la confirmation passe par la proposition ordinaire de `sinistres` au même montant (refusée jusque-là `MONTANT_INCHANGE`) : aucune route d'écriture neuve, aucun changement chez `sinistres` (AD-11).
- **D-1394-9** : un zéro de clôture se défait aussi après un refus ou un sans suite (sinon le dossier rouvert reste à zéro).
- **D-1394-10** : un mouvement `CLOTURE` à zéro, système ou proposé, n'entre pas dans l'écart cumulé.
- **D-1394-11** : la colonne d'export reflète l'état à la production ; un export déjà produit ne change pas. L'état PSAP (1339) ne porte pas le marqueur (non demandé).

## Questions au PO (défaut appliqué)

- **Q-PO-1394-1 — À la réouverture, la provision d'avant la clôture revient-elle seule ?** **Répondue** : D-1394-7.
- **Q-PO-1394-3 — Un dossier rouvert dont la provision avant clôture était déjà nulle (soldée pour un autre motif) ?** Défaut : rien à rétablir, mais il figure à confirmer, à 0.
- **Q-PO-1394-2 — Un dossier de recours sans compagnie renseignée est-il un recours entre compagnies ?** Défaut : non, compté à part.

## Contrat

Route neuve : `GET /api/v1/assurance/provisions/a-confirmer` → `{provisions: [{reference, dossierId, provision, devise, statut, aConfirmerDepuis, ancienneteJours, enAlerte}], delaiAlerteJours, parametres, tronque}` (403 `DROIT_INSUFFISANT_PROVISION`). `GET …/:reference` : `statut?`, `aConfirmerDepuis?`. Export : colonne « À confirmer depuis », champ de ligne `aConfirmerDepuis?`. Aucun fait ni contrat de fait changé. Consommés : `sinistres.dossier.cloture@1`, `.rouvert@1` (neufs), `dossier.changed@1` (`compagnieAdverse?`, `carteBrune?`). Collection neuve `assurance_provisions_cycles` (unique `{organisationId, eventId}` ; `{organisationId, reference, versionEtat}`). T2 : `recoursEntreCompagnies` = `{etat: 'DISPONIBLE', lignes: [{compagnie, …comptes}], total, sansCompagnie, montants: NON_DISPONIBLE}` ou `NON_DISPONIBLE` ; `carteBrune` = `{etat: 'DISPONIBLE', lignes: [{pays, bureau, …comptes}], total, dossiersSansInformation, mention}` ou `NON_DISPONIBLE`.

---

## Livraison (poste 2)

**Base :** `origin/MNV-1367` (tête `bffad3e`). Référence avant le code : 139 suites, 2 700 tests (client Kafka doublé hors dépôt).

**Prouvé (sans Docker) :** `tsc` 0, lint 0, `nest build` ; unitaires 141 suites, 2 753 tests ; e2e 19 suites, 434 tests (dont `assurance-cycle`) ; 34 mutations sur 34 rouges ; `DepotProvisionsMongo.ecrireLEtape` et `DepotEtatsMongo` sur un mongod 7.0.14 local en jeu de répliques (rejeu, dernière étape par version, séquence prise sans rien écrire, carte brune relue), essai jetable hors dépôt, mongod arrêté.

**Correction du 25/12 (D-1394-7 à 11), tête `e033509`.** `tsc` 0, lint 0, `nest build` ; unitaires 142 suites, 2 771 tests ; e2e 19 suites, 434 tests (parcours `assurance-cycle` étendu) ; 23 mutations des règles neuves, 22 rouges et une équivalente (filtre d'organisation des étapes du dépôt en mémoire, couvert par celui des mouvements) ; `reouverts` et le marqueur des lignes d'export rejoués sur un mongod 7.0.14 local, arrêté.

**Écarts**

- `assurance` ne faisait **rien** à la clôture : `dossier.changed` n'alimentait que la cession et les états, et la remise à zéro de 1380 ne vise que la fraude. Le seul autre chemin est la proposition `CLOTURE` de `sinistres`, saisie à la main : si elle est passée, rien n'est écrit une seconde fois.
- `REOUVERTURE` part sur le fil en `REGULARISATION` (D-1394-4).
- Un groupe neuf lit depuis le début : sur une base existante, les dossiers déjà clôturés sont soldés à la date de la relecture.
- Sur un bus rejoué à neuf, une proposition lue après la clôture de son dossier est rejetée sans mouvement (même choix que la fraude, D-1380-3).
- Les messages `dossier.changed` d'avant 1392 ne portent ni carte brune ni compagnie : l'état le dit, sans pouvoir distinguer « sans carte brune » de « non transmis ».
- Des `index.ts` sont apparus seuls dans le worktree à la création de fichiers : supprimés, jamais commités.

**Demandes**

- `plateforme` puis `sinistres` : ajouter `REOUVERTURE` au motif d'`assurance.provision.changed@1` et aux motifs lus ; `assurance` retirera alors la traduction (`motifPublie`).
- `sinistres` : refuser une proposition de provision hors `CLOTURE` sur un dossier clôturé (PRD §5.9 : un dossier clos est à zéro).
- Manifeste `assurance` : ajouter `sinistres.dossier.rouvert@1` aux faits consommés (`cloture` y est ; `dossier.changed`, consommé depuis 1337, n'y est pas non plus).

**Reste au poste 1 :** plateforme #84 puis #88 ; rebase de la pile assurance jusqu'à #33 puis #34 ; recopier les schémas à l'étiquette fusionnée ; sujets `sinistres.dossier.cloture|rouvert-value` ; `docker compose up`, suites Kafka et de câblage sans doublure, relecture depuis le début par le groupe neuf, e2e sur la pile.
