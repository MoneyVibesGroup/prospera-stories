# STORY-1149 : Les régularisations de fin de période, et leur contrepassation

Status: done — **livrée le 2026-12-02** : comptabilité **#37** (`dev` `4c97605`), catalogue **#115** (`dev` `b70534f`),
source du manifeste stories **#1214** (`main` `bfc4f4d`) ; fiche et contrat annoncés avant le code (stories **#1213**). Lot 8 de B, n° 12,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 12 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-272 · **Points :** 8 · **Dépôt :** `prospera-comptabilite-service` (dossier neuf `src/regularisations`,
servi par le module des écritures ; `src/ecritures` pour la validation). **Dépend de :** STORY-1147 (périodes,
`PERIODE_CLOSE`), 1142 (plan 2.4), 964 (validation, contre-passation), 1143 (origine, fait source, filtre `origine`),
1146 (journal de nature `OPERATIONS_DIVERSES`), 1148 (un brouillard du mois bloque la clôture). **Sources :**
`epics-comptabilite-complements-2026-11-26.md` (STORY-1149, AC-1 → AC-6 ; §3 règles communes) ;
`referentiels/ecritures-cloture-syscohada-revise.json` (règles `REGUL-*`, `CONTREPASSATION-OUVERTURE`, 13 cas,
`specificitesNonTogolaises`, `erreursDuLivre`) ; `frontend-stories/FE-160.md` (attendu 4, AC-3, routes « à confirmer »,
« Écarts » 1, questions 2, 3) ; code relu sur `origin/dev` de la comptabilité **`4052d8c`**.

---

## Pourquoi

Le comptable rattache chaque charge et chaque produit à sa période. Aujourd'hui il saisit la régularisation à la main,
calcule le prorata sur un coin de table, et doit penser à la contrepasser le premier jour du mois suivant. Rien ne
garde le calcul, rien ne lie la contrepassation à l'écriture d'origine.

## Ce qui existait (relu avant d'écrire)

- Écritures (962, 964) : brouillard numéroté provisoirement, validation dans une transaction (numéro définitif, piste),
  contre-passation **née validée**, liée par `contrePasse { ecritureId, numero }`, index unique
  `une_contre_passation_par_ecriture` ; une contre-passation ne se contre-passe pas.
- 1143 : `origine` (`SAISIE`, `FLUX`, `IMPORT`, `REGLE`, `RECURRENTE`, `MODELE`), filtre `origine` de
  `GET …/ecritures` ; écritures proposées par la machine (`provenance: PROPOSE_PAR_LA_MACHINE`, piste
  `ECRITURE_PROPOSEE` avec sa proposition) ; pièce interne pour une écriture née d'un flux.
- 1144 : « contre-passation proposée » d'un encaissement annulé = un brouillard `FLUX` lié par son fait.
- 1146 : journal de nature `OPERATIONS_DIVERSES` cherché au plan arrêté de l'exercice.
- 1147 : périodes = mois civils ramenés à l'exercice ; `consigner` refuse une date d'un mois clos (`PERIODE_CLOSE`).
- 1148 : un brouillard du mois est un bloquant de la clôture ; 970 : les à-nouveaux s'écrivent dans la piste de
  l'exercice suivant, dans la transaction de la clôture.
- Plan 2.4 (SN et SMT) : 4081 « Fournisseurs » sous 408 FACTURES NON PARVENUES, 4455 TVA récupérable sur factures
  non parvenues, 4181 Clients, factures à établir, 4435 TVA sur factures à établir, 476, 477. Comptes collectifs
  (`comptes-collectifs@1`) : 401, 409, 411, 416, 419, 421, 422 — **ni 408 ni 418** ; le lettrage (969) ne lettre que des
  lignes d'un même collectif et d'un même tiers.
- Rien n'existe des régularisations : ni table, ni calcul, ni route.

## Contrat annoncé avant le code (2026-12-02)

Routes neuves sous `/api/v1/dossiers/{d}/exercices/{e}` (comptabilité, OpenAPI vivant) :

| Route | Droit | Réponse |
|---|---|---|
| `POST …/regularisations` | `comptabilite:ecriture:saisir` | 201 la vue de l'écriture (brouillard) |
| `GET …/regularisations` (`?periode=AAAA-MM`) | `comptabilite:dossier:consulter` | `{ regularisations: [{ ecriture, contrepassation, rapprochement? }] }` |
| `POST …/regularisations/{ecritureId}/rapprochement` `{ ecritureId? }` | `comptabilite:lettrage:realiser` | 201 le rapprochement |

**Demande** : `{ nature, periode, compte, libelle, montantHt, montantTva?, service?: { du, au }, tiersId?, pieceId? }`,
`nature` ∈ `FACTURE_NON_PARVENUE` | `FACTURE_A_ETABLIR` | `CHARGE_CONSTATEE_D_AVANCE` | `PRODUIT_CONSTATE_D_AVANCE`.

**L'écriture** : au brouillard du journal de nature `OPERATIONS_DIVERSES`, datée du dernier jour de `periode`,
`origine: REGULARISATION` (valeur **ajoutée** à l'énumération `OrigineDEcriture` et au filtre `origine`), et un bloc
**`regularisation`** sur la vue de l'écriture : `{ nature, periode, compte, montantHt, montantTva?, service?,
calcul?: { joursDeService, joursReportes, premierJourReporte, montant }, contrepassation: { date, exerciceId },
tiersId? }`.

| Nature | Lignes |
|---|---|
| Facture non parvenue | D `compte` (HT) ; D 4455 (TVA) ; C 4081 (TTC) |
| Facture à établir | D 4181 (TTC) ; C `compte` (HT) ; C 4435 (TVA) |
| Charge constatée d'avance | D 476 ; C `compte` — du montant au prorata |
| Produit constaté d'avance | D `compte` ; C 477 — du montant au prorata |

**La validation** (`POST …/ecritures/{id}/validation`, inchangée pour toute autre écriture) d'une régularisation crée,
dans sa transaction, **la contrepassation au brouillard** du premier jour de la période suivante : lignes inverses,
même journal de nature OD, `origine: REGULARISATION`, `contrePasse { ecritureId, numero }`, proposée par la machine
(piste `CONTREPASSATION_PROPOSEE`). Au dernier mois de l'exercice, elle va au premier jour de l'**exercice suivant**
(ouvert et tenu au journal, contigu, même référentiel ; sinon la validation refuse : 422 `EXERCICE_SUIVANT_NON_OUVERT`,
`EXERCICE_SUIVANT_TENU_AUX_CAHIERS`, `EXERCICES_NON_CONTIGUS`, `REFERENTIELS_DIFFERENTS`, codes de 970 repris).

**`contrepassation`** de la liste : `{ date, exerciceId, statut: PREVUE | PROPOSEE | VALIDEE | ABANDONNEE,
ecritureId?, numeroProvisoire?, numero? }`. **`rapprochement`** : `{ id, factureEcritureId, factureNumero, tiersId,
montant, rapprochePar, rapprocheLe }`.

Refus neufs (422 sauf mention) : `COMPTE_ATTENTE_INTERDIT` (AC-5), `COMPTE_HORS_NATURE`, `PERIODE_DE_SERVICE_REQUISE`,
`PERIODE_DE_SERVICE_INVALIDE`, `PERIODE_DE_SERVICE_SANS_OBJET`, `TVA_SANS_OBJET`, `REGULARISATION_SANS_OBJET`
(montant nul, rien à reporter), `REFERENTIEL_SANS_REGULARISATIONS`, `JOURNAL_DES_OPERATIONS_DIVERSES_ABSENT`,
`TIERS_D_UNE_AUTRE_CATEGORIE` ; 409 `REGULARISATION_NON_CORRIGEABLE` (`PUT …/ecritures/{id}` d'une régularisation ou
de sa contrepassation proposée). Rapprochement : 404 `REGULARISATION_INTROUVABLE` ; 422 `RAPPROCHEMENT_SANS_OBJET`
(autre nature), `FOURNISSEUR_REQUIS`, `FACTURE_RECUE_INTROUVABLE`, `FACTURE_RECUE_DISCORDANTE` ; 409
`REGULARISATION_NON_VALIDEE`, `CONTREPASSATION_NON_VALIDEE`, `FACTURES_RECUES_MULTIPLES` (`details.candidates`),
`REGULARISATION_DEJA_RAPPROCHEE`, `FACTURE_DEJA_RAPPROCHEE`. Existants repris : `PERIODE_MALFORMEE`, `PERIODE_INCONNUE`,
`PERIODE_CLOSE`, `COMPTE_INCONNU` et les refus du plan du dossier, `PIECE_JUSTIFICATIVE_INCONNUE`, `TIERS_INTROUVABLE`.

**Données** : `regularisations@1` (SN et SMT version 1, `a-valider-par-expert`) ; collection
`rapprochements_de_regularisation` (ajout seul, au plan d'effacement). Actes de piste : `ECRITURE_SAISIE` (données
de la régularisation en plus), `CONTREPASSATION_PROPOSEE`, `REGULARISATION_RAPPROCHEE`. **Aucun droit neuf, aucun
fait.** Manifeste **0.15.0** (la route de lecture en `routesLectureSeule`) : recopie au catalogue et aux sources.

## Ce qui doit être vrai à la fin

| AC | Critère | Où c'est prouvé |
|---|---|---|
| AC-1 | Quatre natures ; comptes lus de `regularisations@1`, confirmés au plan 2.4 | `regularisation.spec.ts`, `table.spec.ts`, socle |
| AC-2 | Prorata des jours, calcul et dates sur l'écriture ; FE-160 (1 144 110) ; cas du livre recalculé | `regularisation.spec.ts`, socle |
| AC-3 | À la validation, la contrepassation est créée au brouillard du premier jour suivant, liée | `validation.service.spec.ts`, socle (même exercice et exercice suivant) |
| AC-4 | Facture non parvenue rapprochée de la facture reçue (même fournisseur, montant) | `rapprochement.spec.ts`, socle |
| AC-5 | 471 refusé, `COMPTE_ATTENTE_INTERDIT` | `regularisation.spec.ts`, socle |
| AC-6 | Les 13 cas : joués ou écartés avec leur motif | `cas-du-livre.spec.ts` |

## Décisions retenues par défaut (contestables)

- **D-1149-1 — La régularisation est une écriture**, pas une collection à part : brouillard au journal OD,
  `origine: REGULARISATION`, qui porte son calcul (`regularisation`). Le calcul « reste sur l'écriture » (AC-2) et
  devient inaltérable avec elle.
- **D-1149-2 — La table `regularisations@1`** (SN, SMT ; CIMA et SFD : aucune, `REFERENTIEL_SANS_REGULARISATIONS`) :
  facture non parvenue 4081 et 4455 ; facture à établir 4181 et 4435 ; charge constatée d'avance 476 ; produit
  constaté d'avance 477 ; journal de nature `OPERATIONS_DIVERSES` ; comptes d'attente interdits : 471. Le livre écrit
  408, 445, 443 ; le plan 2.4 a les subdivisions propres (408 → 4081, `erreursDuLivre` ERR-08 ; 445 → 4455 ; 443 → 4435).
- **D-1149-3 — Le compte de charge ou de produit est choisi par le comptable** : classe 6 pour la facture non parvenue
  et la charge constatée d'avance, 7 pour les deux autres (`COMPTE_HORS_NATURE`). Le 471 est jugé **d'abord**
  (`COMPTE_ATTENTE_INTERDIT`, AC-5), puis la classe, puis le plan du dossier.
- **D-1149-4 — Les dates** : la régularisation est datée du dernier jour de sa période (ramené à l'exercice), la
  contrepassation du lendemain. Une période close refuse (`PERIODE_CLOSE`, 1147).
- **D-1149-5 — Le prorata des jours** (AC-2) : jours de service du `du` au `au` inclus ; jours reportés : ceux après la
  fin de la période ; montant = HT × reportés / service, **arrondi au franc le plus proche, la demie vers le haut**, en
  entiers exacts. FE-160 : 1 200 000 du 15/08/2026 au 14/08/2027, fin août : 348/365 ⇒ **1 144 110** (consommé 55 890).
  Le livre calcule en mois (RDC-04, non togolais) : « 1 200 000 sur douze mois, 900 000 d'avance » devient **897 534**
  en jours (273/365, du 01/10 au 30/09, fin décembre) ; le chiffre en mois est écarté avec ce motif.
- **D-1149-6 — La TVA** : la facture non parvenue et la facture à établir portent une TVA saisie en montant (le taux
  est au paquet fiscal du dossier, que la comptabilité ne lit pas) ; les constatées d'avance sont hors taxes (le livre) :
  une TVA y est refusée (`TVA_SANS_OBJET`).
- **D-1149-7 — La contrepassation naît au brouillard** (AC-3), dans la transaction de la validation, proposée par la
  machine (Q3, `saisiePar: regularisations:contrepassation`), liée par `contrePasse`. C'est la seule contre-passation
  au brouillard : celle de 964 naît validée. L'index `une_contre_passation_par_ecriture` la garde unique.
- **D-1149-8 — Au dernier mois de l'exercice, l'exercice suivant doit être ouvert au journal**, sinon la validation
  refuse nommément (codes de 970) : jamais de contrepassation « en attente » silencieuse. Elle s'écrit dans la piste
  de l'exercice suivant, dans la même transaction (comme les à-nouveaux de 970).
- **D-1149-9 — Ni la régularisation ni sa contrepassation proposée ne se corrigent** (409
  `REGULARISATION_NON_CORRIGEABLE`) : on abandonne et on ressaisit ; le calcul et l'inverse exact restent vrais.
  L'abandon reste ouvert (la contrepassation abandonnée se lit `ABANDONNEE`).
- **D-1149-10 — AC-4, le rapprochement** : la facture non parvenue validée et sa contrepassation validée ; une écriture
  validée datée après la régularisation, avec une ligne au **crédit d'un collectif FOURNISSEUR du même tiers** pour le
  TTC. Sans écriture citée, la seule candidate est prise (aucune : `FACTURE_RECUE_INTROUVABLE` ; plusieurs :
  `FACTURES_RECUES_MULTIPLES`, avec la liste). Le lettrage de 969 ne lettre que des lignes d'un même collectif ; 408
  n'en est pas un. « Se lettrent » s'écrit donc en **rapprochement** (collection, une régularisation et une facture au
  plus une fois chacune, piste `REGULARISATION_RAPPROCHEE`) ; le 4081 est soldé par construction (régularisation +
  contrepassation). Faire de 408 un collectif (contrat partagé, toutes les lignes 408 existantes) : nommé pour plus tard.
- **D-1149-11 — Aucun droit neuf** : saisir (`ecriture:saisir`), valider (`ecriture:valider`), rapprocher
  (`lettrage:realiser`, un acte de lettrage), lire (`dossier:consulter`).
- **D-1149-12 — La pièce** : `pieceId` facultatif, vérifié chez document-service comme à la saisie ; sans lui, une
  pièce interne `REGULARISATION-<id>` (type `NOTE_DE_REGULARISATION` : la note de calcul), comme les flux.
- **D-1149-13 — Le tiers** est porté par la régularisation, pas par la ligne (4081 et 4181 ne sont pas des
  collectifs) : fournisseur pour la facture non parvenue (requis pour rapprocher), client pour la facture à établir.
- **D-1149-14 — AC-6** : le test parcourt les 13 cas : trois joués tels quels (CDT-REGUL-01, 03, 05), deux rejoués en
  jours avec l'écart au livre nommé (02, 04 : RDC-04), huit écartés avec leur motif (devises CDF/USD hors tenue XOF/XAF,
  RDC-06 ; dépréciations, 1150 et 1151 ; amortissements, 1146 et RDC-04). Les montants du livre sont en CDF, TVA 16 %
  (RDC-05) : la TVA y est une donnée saisie, pas un taux appliqué.
- **D-1149-15 — FE-160, « Prospera prépare d'après les factures »** (attendu 4) : aucun AC ne le demande ; nommé pour
  plus tard (une proposition lue des factures d'achat, quand la comptabilité les reçoit en fait).
- **D-1149-16 — La clôture du mois** : une régularisation ou une contrepassation au brouillard bloque déjà la clôture
  (1148, brouillard du mois) ; rien de neuf (FE-160, question 3).

## Réponse aux « Écarts » de FE-160

- Écart 1 (1149 non commencée ; comptes 616, 6052, 4452 à confirmer) : servi ; les comptes de la régularisation sont
  à la table (4081, 4455, 4181, 4435, 476, 477), le compte de charge est choisi (616 et 6052 existent au plan 2.4).
- Route « `GET/POST …/regularisations?periode=` puis la validation existante » : servie telle quelle (contrat ci-dessus).
- Question 3 (une régularisation proposée bloque la clôture, jamais passée seule) : vrai par 1148 et D-1149-7.

## Livraison (2026-12-02)

- **comptabilité #37** : `dev` **`4c97605`** (avec `74ce7e6`), `headRefOid` `e01932b`, arbres identiques ; `dev` n'avait
  pas bougé depuis `4052d8c`. **catalogue #115** : `dev` `b70534f` (`comptabilite` 0.15.0 seul ; `financement` 0.10.0
  de C non recopié). **stories #1214** : source du manifeste 0.15.0 (`main` `bfc4f4d`).
- Dossier `src/regularisations`, servi par le module des écritures (`app.module.ts` inchangé) : la table
  `regularisations@1`, le calcul pur (`regularisation.ts`), la contrepassation (`contrepassations.service.ts`, appelée
  par `ValidationService.valider`), le rapprochement (`rapprochement.ts`, collection), la route et la liste.

### Preuves

- Node 24 (image `verification`, depuis `origin/MNV-1149` `e01932b`) : **103/103 suites, 1 579 tests** (3 ignorés).
- `docker compose up` sain ; socle sur pile `grp-b` neuve : **`regularisations` 7/7** (neuve, au premier passage),
  `validation` 28/28, `ecritures` 19/19, `periodes` 15/15, `instance` 12/12 (plan d'effacement).
- Mutation : **39/39** sur la logique neuve (calcul, prorata, refus, rapprochement, contrepassation, validation, statut) :
  30/31 au premier passage (un survivant : un service d'un seul jour, tué par un cas ajouté), huit mutants réécrits pour
  compiler, puis 9/9.
- AC-6 : `cas-du-livre.spec.ts` sur la copie à l'octet du référentiel (`test/fixtures/referentiels`, sha256
  `47a10a4e…`) : 3 cas joués, 2 rejoués en jours (1 121 918 et 371 901 au lieu de 1 125 000 et 375 000, RDC-04), 8
  écartés avec leur motif.
- Catalogue : `manifeste` 95/95 ; garde contre `origin/main` : rouge sur `financement` seul (attendu). Lint, `tsc` 0.
- **Verrou Docker** 01:54 → 02:01 (une fenêtre), rendu, aucun conteneur `grp-b` ; C et D prévenus.

### Écarts à l'annonce

- `EXERCICE_SUIVANT_NON_OUVERT`, `EXERCICE_SUIVANT_TENU_AUX_CAHIERS`, `EXERCICES_NON_CONTIGUS`,
  `REFERENTIELS_DIFFERENTS` gardent leur statut de 970 : **409**, pas 422 (codes repris tels quels).
- La demande prend aussi **`devise?`** (XOF | XAF) ; absente : celle des écritures validées de l'exercice, sinon XOF
  (comme D-1154-1).
- `FACTURES_RECUES_MULTIPLES` porte `details { nombre, ecritures, numeros }` (listes séparées par des virgules : les
  détails d'un refus sont plats), pas `candidates`.
- Un montant non entier dans le calcul pur rend `MONTANT_HORS_BORNE` (existant) ; la route le refuse avant (400).
- `regularisation.contrepassation.exerciceId` est **nul** quand la contrepassation tombe dans l'exercice suivant
  (connu à la validation) ; la liste le donne alors depuis l'écriture créée.
- **D-1149-17 — l'exercice suivant se cherche après le jour de début** : `exercice.debut` est un instant ISO chez
  dossier-service ; la recherche se fait sur `bornesDe(exercice).debut` (défaut trouvé par le test unitaire, voir les
  pièges du journal).

## Hors périmètre

La proposition automatique d'après les factures (D-1149-15) ; 408 en collectif (D-1149-10) ; RRR, intérêts courus
(règles `REGUL-RRR-*`, `REGUL-INTERETS-*` : hors des quatre natures de l'AC-1) ; l'écran (FE-160, A).
