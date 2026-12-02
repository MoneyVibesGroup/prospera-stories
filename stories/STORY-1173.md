# STORY-1173 : l'import d'écritures depuis un fichier d'échange

Status: done — livré le 2026-12-02 (prospera-comptabilite-service #40, `dev` `f3db4eb` ; prospera-auth-service #60, `dev` `f47e33d`) ; fiche et contrat annoncés avant le code (prospera-stories #1225, `main` `5a525fa`) — lot 8 de D, n° 14

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 14. « Fini quand » : le fichier des écritures de 1158
et un CSV documenté ; tout arrive au **brouillard**, jamais validé seul ; contrôle d'équilibre par pièce, comptes résolus
sur le plan du dossier (refus nommé, jamais de compte de repli) ; un fichier importé deux fois ne crée rien de plus.
**Épic :** EPIC-277 · **Points :** 8 · **Dépend de :** STORY-1158 de B ✅ (comptabilité #36, `dev` `4052d8c`).
**Maquette :** FE-169 (validée le 30/11, bloc FE-166 → 172) : onglet « Importer des écritures » ; aperçu en une phrase,
problèmes ligne par ligne, « Créer ce compte » / « Choisir un compte proche », « Reporter au 1er du mois ouvert »,
provenance « import », fichier déjà importé ou exporté par Prospera reconnu. Ses écarts 1, 3, 4, 6, 7, 9 sont à D.
**Dépôts :** `prospera-comptabilite-service` (dossier de D `src/import-ecritures`, worktree `_wt-d-compta`, branche
`story/1173-import-ecritures` depuis `origin/dev` `4c97605`) ; `auth-service` prêté par B (`_wt-d-auth`, `origin/dev`
`8cb216a`) pour le droit d'import.

**Rituel (02/12)** : aucune demande neuve à D chez A, B, C sur ces dépôts. B a 1150 en cours (branche `MNV-1150` :
manifeste, `app.module.ts`, `ecriture.schema.ts`, plan d'effacement) : D rebase après sa fusion et prend la mineure
suivante du manifeste. Aucune migration en vol chez B (le service n'en a pas : index Mongoose).

## Ce qui existait déjà (B, lecture seule)

- `src/fichier-des-ecritures/format.ts` : le format `prospera-fichier-des-ecritures` 1.0.0 (17 colonnes, `;`, BOM, CRLF,
  RFC 4180) et son lecteur `lireLeFichierDesEcritures` → `{ lignes, erreurs }` (FICHIER_VIDE, EN_TETE_INATTENDU,
  GUILLEMET_NON_FERME, NOMBRE_DE_CHAMPS, VALEUR_ILLISIBLE) ; `FichiersDesEcrituresService.parEmpreinte` (SHA-256 d'un
  export de ce dossier, CSV ou XLSX).
- `BrouillardService.saisir` : exercice ouvert au journal, journal admis, date dans l'exercice, mois ouvert
  (`PERIODE_CLOSE` et report par `dateDOrigine`, D-1147-9), pièce équilibrée, comptes admis, lignes de tiers, pièce
  justificative chez `document-service`, numéro provisoire, piste `ECRITURE_SAISIE` ; `abandonner`.
- `PlanDuDossierService.exigerLesComptes` / `exigerLeJournal`, `PisteAuditService.periodesCloses`, `premierJourOuvert`,
  `RegistreDesTiers.preparerLignes`, la porte `SourceDesPiecesHttp` (déjà fournie localement par `LiaisonsModule`).
- L'énumération `origine` de l'écriture réserve `IMPORT` aux modules de D (STORY-1143, D-1143-14).

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Deux formats** : le fichier des écritures de 1158 (relu par le lecteur de B) et un CSV documenté
  (`prospera-ecritures-a-importer` 1.0.0), servi avec son modèle à télécharger. Le format se reconnaît à l'en-tête.
- **AC-2 — Tout arrive au brouillard** : chaque écriture importée est un brouillard d'origine `IMPORT`, saisi par le
  service du brouillard ; rien n'est validé ; la validation reste le geste de B, une écriture à la fois ou en masse.
- **AC-3 — Équilibre par pièce** : une écriture du fichier (ses lignes de même `journal` et même `numero`) est
  équilibrée, chaque ligne a un sens ; sinon refus nommé avec la ligne du fichier, et rien n'est ajouté pour équilibrer.
- **AC-4 — Comptes résolus sur le plan du dossier** : chaque compte est admis par le plan du dossier ; un compte absent
  est refusé nommément (ligne, colonne `compte`), jamais remplacé par un compte de repli ; seule une décision explicite
  du comptable (« Choisir un compte proche ») le remplace, elle-même vérifiée au plan.
- **AC-5 — Un fichier importé deux fois ne crée rien de plus** : par l'empreinte SHA-256 du fichier, par dossier, sous
  un index unique ; le second import rend le premier.
- **AC-6 — Refus nommés, ligne et colonne** : format illisible, compte inconnu, pièce déséquilibrée, période close,
  journal inconnu, tiers inconnu, pièce justificative inconnue, date inexistante ; chacun avec son enregistrement (1 =
  l'en-tête) et sa colonne.
- **AC-7 — Cloisonnement** : un autre dossier, un autre cabinet ou un membre hors portée ne lit ni n'importe rien (404
  au corps de l'inexistant) ; les imports d'un dossier ne se voient pas d'un autre.

## Décisions retenues par défaut (contestables)

- **D-1173-1 — Module `src/import-ecritures`** (dossier de D), collection `imports_d_ecritures`, index unique
  `{ organisationId, dossierId, empreinte }` (`un_import_par_fichier_et_par_dossier`). Un import garde : nom, taille,
  empreinte, format, exercice, statut (`EN_COURS`, `IMPORTE`), décisions, auteur, date, totaux, et chaque écriture créée
  (identifiant, numéro provisoire, journal, numéro et pièce du fichier, premier enregistrement).
- **D-1173-2 — Deux formats, reconnus à l'en-tête.** (a) `prospera-fichier-des-ecritures` 1.0.0, lu par
  `lireLeFichierDesEcritures` de B, sans copie ; ses colonnes `ligne`, `lettrage`, `validee_le`, `validee_par`,
  `origine` ne sont pas reprises (une écriture importée est un brouillard neuf). (b) Le CSV documenté
  `prospera-ecritures-a-importer` 1.0.0 : onze colonnes `journal;numero;date;piece;compte;auxiliaire;libelle;
  libelle_ecriture;debit;credit;devise`, dans n'importe quel ordre mais toutes et seules ; `;`, UTF-8 (BOM facultatif),
  CRLF ou LF, guillemets RFC 4180 ; date `AAAA-MM-JJ` ou `JJ/MM/AAAA` ; montants entiers en francs, 0 du côté vide.
  Servis par `GET …/imports/ecritures/format` et `…/modele`.
- **D-1173-3 — Une écriture du fichier** = ses lignes de même `journal` et même `numero` ; elles s'accordent sur
  `date`, `piece`, `devise`, `libelle_ecriture` (sinon `ECRITURE_INCOHERENTE`, la colonne nommée). Libellé : celui de
  l'écriture, à défaut celui de sa première ligne.
- **D-1173-4 — Tout ou rien.** L'import est un seul geste : s'il reste un problème, rien n'est écrit ni gardé, et le même
  fichier se redépose une fois le problème réglé. L'aperçu (`…/apercu`, rien d'écrit) dit tout ce qui bloque ; les
  **décisions** du comptable règlent sans retoucher le fichier ce qui se règle à l'écran (compte proche, report des mois
  clos). Écart à la question 1 de FE-169 (« les prêtes partent ») que la maquette remettait à D (écart 4) : un import
  partiel exigerait de reconnaître chaque pièce d'un fichier à l'autre (nommé pour plus tard) ; → A, l'écran dit « N à
  régler avant d'importer » au lieu de « N prêtes partent ».
- **D-1173-5 — Idempotence par l'empreinte**, par dossier (tous exercices) : le second import, quelles que soient ses
  décisions, rend le premier (200, `dejaImporte: true`), sans rien créer. Deux imports simultanés du même fichier : un
  seul gagne l'index, l'autre relit le gagnant (`IMPORTE` → 200 ; `EN_COURS` → 409 `IMPORT_EN_COURS`).
- **D-1173-6 — `parEmpreinte` de B** : un fichier exporté par **ce** dossier (CSV ou XLSX de 1158) est refusé, 409
  `FICHIER_EXPORTE_PAR_CE_DOSSIER` (`details.fichierId`, `exporteLe`) : ses écritures sont déjà dans ces livres. Exporté
  par un autre dossier, il s'importe comme tout fichier.
- **D-1173-7 — Comptes** : `PlanDuDossierService.exigerLesComptes` (B), compte par compte, dont chaque refus
  (`COMPTE_INCONNU`, `COMPTE_SANS_RACINE`, `COMPTE_DESACTIVE`, `COMPTE_MASQUE`) est rapporté à toutes les lignes qui le
  citent ; l'aperçu les regroupe (`comptesAbsents`). Décision `remplacer [{ de, vers }]` : seule substitution admise.
  « Créer ce compte » passe par les routes du plan du dossier (B), avant l'import.
- **D-1173-8 — Justificatif** (D-962-4 : aucune écriture sans pièce) : la `piece` d'une écriture est une pièce de ce
  dossier chez `document-service` (porte de B) ; à défaut, le champ `pieceId` de la requête (le fichier d'échange déposé
  à la GED, ou le grand livre de l'ancien logiciel) justifie les écritures dont la `piece` est vide. Une `piece` non vide
  et inconnue est refusée (`PIECE_JUSTIFICATIVE_INCONNUE`), jamais remplacée.
- **D-1173-9 — Tiers** : `auxiliaire` est le code d'un tiers du registre du dossier ; inconnu ⇒ `TIERS_INCONNU` ; aucun
  tiers n'est créé (FE-169, écart 7). Les règles des collectifs de B s'appliquent (`preparerLignes`).
- **D-1173-10 — Mois clos** : `PERIODE_CLOSE` par écriture, avec les `details` de B (`periode`, `date`, `closJusquAu`,
  `premierJourOuvert`). Décision `reporter: true` : chaque écriture d'un mois clos est saisie au premier jour ouvert, sa
  date en `dateDOrigine` (report de 1147), d'un geste, jamais en silence.
- **D-1173-11 — Écrire par le service de B** (révisée le 02/12). Contrôle complet d'abord (format, écritures, journaux,
  comptes, tiers, pièces, mois), puis `BrouillardService.saisir` écriture par écriture, avec `origine: 'IMPORT'` :
  STORY-1151 de B (#39, `dev` `e366476`) a servi la demande, la saisie l'écrit dans sa transaction et à la piste
  (`ECRITURE_SAISIE`). Le contournement annoncé (mise à jour du brouillard après la saisie) n'a jamais été fusionné. Un échec en cours d'écriture (réseau, mois clos
  entre-temps) abandonne les brouillards déjà créés par `BrouillardService.abandonner` (la piste garde la saisie et
  l'abandon), efface l'import et rend le refus : tout ou rien tient aussi là.
- **D-1173-12 — Droit `comptabilite:ecritures:importer`** (le douzième du manifeste, symétrique de l'export de 1158),
  hors du jeton, à l'associé et au collaborateur (FE-169, question 4) ; `auth-service` (prêt de B) ; un cabinet le
  restreint par surcharge. L'aperçu, la liste, un import, le format et le modèle : `comptabilite:dossier:consulter`.
- **D-1173-13 — Bornes** : 2 Mo, 5 000 lignes, 500 écritures par fichier (`FICHIER_TROP_GRAND`) ; un Excel, un PDF ou un
  fichier binaire ⇒ `FORMAT_NON_TEXTE` (« exportez en CSV ») ; un texte qui n'est pas de l'UTF-8 ⇒ `ENCODAGE_NON_UTF8`
  (« enregistrez en UTF-8 », FE-169 écart 9).
- **D-1173-14 — Refus du module** : même corps que ceux du service (`statusCode`, `error`, `code`, `message`,
  `details`), plus `problemes[]` pour `IMPORT_REFUSE` ; codes déclarés dans le module, sans toucher `common/refus.ts`
  (fichier de B, changé à chaque story). Au plus 200 problèmes rendus (`details.total` : le nombre réel).

- **D-1173-15 — Le corps validé n'a pas de propriété `fichier`** : avec `forbidNonWhitelisted` et des champs de classe
  ES2023, une propriété sans décorateur de validation existe sur l'instance et rend 400 ; le multipart garde sa partie
  `fichier` à l'OpenAPI par un DTO de documentation (`DepotDImportDocumenteDto`), vu au socle (piège).
- **D-1173-16 — Manifeste `comptabilite` 0.18.0** (la 0.17.0 est celle de 1151 de B) : le droit d'importer (le douzième),
  quatre lectures ; la source `manifestes/comptabilite.manifest.ts` est recopiée à l'octet.

## Contrat (annoncé avant le code)

Sous `/api/v1/dossiers/{dossierId}` :
- `GET /imports/ecritures/format` — les deux formats (colonnes, formes, descriptions) ; `GET /imports/ecritures/modele`
  — le modèle CSV documenté (`text/csv`, BOM, deux écritures d'exemple). Droit : consulter.
- `POST /exercices/{e}/imports/ecritures/apercu` — multipart `fichier`, `pieceId?`, `decisions?` (JSON
  `{ remplacer?: [{ de, vers }], reporter?: boolean }`) → 200 `{ nom, taille, empreinte, format { nom, version },
  ecritures, lignes, du, au, totalDebit, totalCredit, devises, pret, deja (l'import précédent ou null),
  exporteParCeDossier (ou null), comptesAbsents [{ numero, code, lignes, ecritures }], problemes [{ enregistrement,
  colonne?, code, message, ecriture?, details? }] }`. Rien n'est écrit. Droit : consulter.
- `POST /exercices/{e}/imports/ecritures` — même corps → **201** l'import (`statut: IMPORTE`, `ecrituresCreees[]`),
  **200** `dejaImporte: true` (le premier), **422 `IMPORT_REFUSE`** (`problemes[]`, rien d'écrit), 409
  `FICHIER_EXPORTE_PAR_CE_DOSSIER`, `IMPORT_EN_COURS`, 400 `FICHIER_ABSENT`, `DECISIONS_ILLISIBLES`, 422
  `FICHIER_TROP_GRAND`, `FORMAT_NON_TEXTE`, `ENCODAGE_NON_UTF8` ; et les refus du brouillard (exercice, référentiel,
  portée, droits, 503). Droit : `comptabilite:ecritures:importer`.
- `GET /exercices/{e}/imports/ecritures` (les imports de l'exercice, du plus récent) et `GET
  /exercices/{e}/imports/ecritures/{importId}` (404 `IMPORT_INTROUVABLE`). Droit : consulter.
- Écritures créées : brouillards ordinaires de B (`GET …/ecritures?origine=IMPORT` les liste) ; aucun fait publié.
- **Manifeste `comptabilite`** : droit `comptabilite:ecritures:importer`, quatre routes de lecture (format, modèle,
  liste, un import) ; **0.18.0** (après 0.17.0 de 1151 de B).

## Fichiers communs (D-L8-1)

`prospera-comptabilite-service` : `src/app.module.ts` (un module, `ImportEcrituresModule`), `src/module.manifest.ts` et
`src/module.manifest.spec.ts` (droit, routes, version), `src/instance/effacement/plan-d-effacement.ts` (la collection
`imports_d_ecritures` effacée avec l'organisation). Aucune migration, aucune dépendance, aucun Dockerfile ; OpenAPI par
les décorateurs du module. `auth-service` (prêté) : `droits-hors-jeton.ts`, `table-d-acces-cabinet.ts` et leurs gardes.

## Demandes

- **→ B** : (1) `origine` facultative dans `DemandeDeSaisie` — **servie** par STORY-1151 (#39, `dev` `e366476`) ;
  (2) recopie du manifeste `comptabilite` **0.18.0** au catalogue — **ouverte** (B la regroupe avec `financement` 0.11.0
  de C).
- **→ A** (FE-169, information) : routes ci-dessus ; tout ou rien (D-1173-4) ; « Créer ce compte » par le plan du
  dossier puis réimport du même fichier ; les écritures portent `origine: IMPORT` (filtre de FE-159 et FE-171).

## Nommé pour plus tard

Reconnaître une pièce d'un fichier à l'autre (journal, pièce, date, montant : FE-169 écart 3) et l'import partiel qu'il
permettrait ; « Retirer du brouillard » un import entier (aujourd'hui : abandon des brouillards un à un, route de B) ;
le fait `comptabilite.import-ecritures.termine@1` (aucun lecteur) ; la reprise d'un import interrompu par un arrêt du
service (il reste `EN_COURS`, ses écritures listées) ; un import asynchrone au-delà de 500 écritures ; les formats Sage,
Ciel, Odoo ; le nom du fichier et son empreinte portés par l'écriture elle-même (→ B).

## Livré (2026-12-02)

- **Comptabilité** #40 (`dev` `f3db4eb`, rebasée sur `e366476`) : module `src/import-ecritures` (lecture, contrôle pur des
  écritures, service, contrôleur, schéma `imports_d_ecritures`), communs annoncés (`app.module.ts`, manifeste 0.18.0 et sa
  garde, plan d'effacement). **Auth** #60 (`dev` `f47e33d`) : `comptabilite:ecritures:importer`, hors du jeton, associé
  et collaborateur ; catalogue 171 codes.

## Preuves

- **Node 25** (sans Docker) : module 5 suites, **63/63** (format, lecture, écritures, service, contrôleur multipart) ;
  garde du manifeste 39/39 avec la source recopiée (`PROSPERA_STORIES`) ; plan d'effacement ; lint des fichiers touchés,
  `tsc`. Auth : rbac, droits, rôles 24 suites **422/422**.
- **Mutations** : comptabilité **38/38** tuées sur la logique finale (trois campagnes `python -u`, `--maxWorkers=2` ;
  M17 « empreinte non relue » survivait, un cas ajouté ; douze mutants `if (false)` qui ne compilaient pas réécrits en
  conditions fausses à l'exécution) ; auth **2/2**.
- **Pile `grp-d`** (verrou 04:42 → 04:51, 05:04 → 05:19, puis passe courte) : comptabilité, Mongo rs0, Kafka, Karapace
  **healthy** (§1.5) ; HTTP au service levé : `/health` 200, les cinq routes de l'import 401 sans jeton, OpenAPI avec les
  cinq chemins. **Node 24** (étage `verification`, `git archive`) : unitaires **112/112 suites, 1 720 tests** (3 ignorés) ;
  socle, une base par suite : `fichier-des-ecritures` 12/12, `ecritures` 19/19, `periodes` 15/15, `instance` 12/12,
  **`import-ecritures` 13/13** (double import, deux imports simultanés, CSV BOM CRLF et LF, colonnes dans un autre ordre,
  tout ou rien, mois clos refusé puis reporté, fichier de 1158 exporté puis réimporté — 409 dans ce dossier, 201 dans un
  autre —, droit, lecture croisée d'un autre cabinet, lectures). **0 secret** dans les journaux.

## Pièges

- `forbidNonWhitelisted` + champs de classe ES2023 : une propriété de DTO sans décorateur rend 400 même absente du corps
  (D-1173-15) ; seul le socle l'a vu, d'où la spec du contrôleur en multipart.
- Suites du socle dans une même base : la suite de 1158 compte `fichiers_des_ecritures` à zéro ; une base par suite.
- Mutants `if (false)` : refusés par `tsc` (code inaccessible, membre privé inutilisé) ; écrire une condition fausse à
  l'exécution.
- Outil Bash du poste : un heredoc vers `python` y perd les barres obliques inverses doublées (un « backslash n » devient
  une fin de ligne) ; écrire les scripts par l'outil d'écriture.
