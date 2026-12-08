# STORY-1203 : les règles d'affectation du cabinet

Status: done — livré le 2026-12-08 (prospera-comptabilite-service #55, `dev` `1750ad6` ; auth-service #69, `dev`
`3dd7995`) ; fiche et contrat annoncés avant le code (prospera-stories #1343) — lot 8 de D, n° 20

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 20. « Fini quand » : un tiers, un motif de libellé ou
un montant donne un compte, une TVA, un axe analytique ; portée cabinet ou dossier, priorité explicite, règles
versionnées ; déterministes, jamais de code libre ; un compte absent du plan du dossier est refusé à l'enregistrement
de la règle. **D-L8-11** : les règles du cabinet sont dans `prospera-comptabilite-service`, pas dans les automatisations
de l'IA ; aucune règle n'est en mode automatique, tout arrive au brouillard.
**Épic :** EPIC-281 (CH-P3, « automatisation de la saisie », `PLAN-FEVRIER-2027-TOUT-CHARGE-2026-11-14.md` §8 : « la
surface règles du cabinet dans `comptabilite-service` ») · **Points :** 8 · **Dépend de :** 1173 ✅ (comptabilité #40,
`dev` `f3db4eb`).
**Maquette :** FE-170 (validée le 30/11, bloc FE-166 → 172) : « une règle est une phrase » ; portée « Ce dossier » ou
« Cabinet » ; la règle du dossier passe avant celle du cabinet, puis la priorité la plus basse ; ▲ ▼, « avant toutes
les autres » ; chaque modification est une nouvelle version, les anciennes restent lisibles ; compte absent du plan
refusé à l'enregistrement, règle du cabinet « pas appliquée dans ce dossier » quand son compte y manque ; « Enregistrer
sans l'activer » (« À essayer ») ; l'associé gère les règles du cabinet, le collaborateur celles d'un dossier. Choix
par défaut de FE-170 retenus (Q1 → Q5). Demande de A « → D (30/11, bloc FE-166 → FE-172) », point (4) : la priorité
égale est tranchée ici (D-1203-5) ; le volume et la durée de l'essai reviennent à 1204.
**Dépôts :** `prospera-comptabilite-service` (B titulaire ; dossier de D `src/automatisation`, D-L8-1 ; worktree
`_wt-d-compta`, branche `MNV-1203` depuis `origin/dev` `8d0e769`) ; `auth-service` (prêté par B, worktree `_wt-d-auth`) :
deux droits de tenant hors du jeton, en PR à part.

**Rituel (08/12)** : aucune demande neuve à D chez A, B, C sur ces dépôts (la demande de A du 30/11 est lue : points 4,
5, 7 pour 1203 → 1206). Aucune PR ouverte sur la comptabilité ; aucune migration (le service n'en a pas : index
Mongoose). Le brouillard, la mémoire (`src/memoire`) et le plan du dossier restent à B et ne changent pas.

## Ce qui existait déjà (B, lecture seule)

- `PlanDuDossierService.exigerLesComptes(dossier, referentiel, numeros)` : refus `COMPTE_INCONNU`, `COMPTE_SANS_RACINE`,
  `COMPTE_DESACTIVE`, `COMPTE_MASQUE` (422) ; `ModeleDuCabinetService.lireLesComptes` (les comptes propres du cabinet,
  leurs racines par référentiel) ; `rattacher` et `sansRacine` (le plan publié d'un référentiel).
- `ResolveurDePortee.resoudreAvecDossier` (portée du dossier, 404 hors portée) et la source de l'exercice ouvert
  (`SOURCE_DE_L_EXERCICE_OUVERT`) ; `referentielEffectif(famille, systemeComptable)` (409 `REFERENTIEL_NON_DECIDE`).
- La mémoire des choix (STORY-1098) : clés NIF / nom normalisés (`nifNormalise`, `nomNormalise`), traitement de TVA
  `RECUPERABLE` / `NON_RECUPERABLE` / `FACTUREE`. La règle est un cran au-dessus d'elle (FE-170) ; 1204 les ordonne.

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Une règle est une donnée, jamais du code** : des conditions (`si`) et un résultat (`alors`) typés ; aucune
  expression, aucun motif régulier, aucun script n'est accepté ni interprété. Conditions : le sens (achat ou vente), un
  ou plusieurs tiers, un ou plusieurs mots ou suites de mots du libellé, une fourchette de montant hors taxes ; au moins
  une condition parmi tiers, libellé, montant. Résultat : un compte, et s'il le faut un traitement de TVA, un compte de
  TVA et un axe analytique.
- **AC-2 — Déterministe** : une ligne et une liste de règles donnent toujours la même règle, ou aucune ; l'ordre est
  total (D-1203-5) ; le moteur pur est livré ici et prouvé, 1204 le branche sur les écritures proposées.
- **AC-3 — Portée cabinet ou dossier** : une règle du cabinet vaut pour un référentiel, dans tous les dossiers du
  cabinet qui le tiennent ; une règle du dossier ne vaut que pour lui. La règle du dossier passe avant celle du cabinet.
- **AC-4 — Priorité explicite** : dans une portée, chaque règle a un rang (1, 2, 3…), sans trou ni doublon ; on la place
  à la création ou on la déplace ; les autres se décalent.
- **AC-5 — Versionnée** : chaque geste (création, modification, activation, désactivation, déplacement) ajoute une
  version, en ajout seul ; les anciennes se lisent (auteur, date, contenu, état, rang).
- **AC-6 — Compte au plan, à l'enregistrement** : règle du dossier : le compte (et le compte de TVA) sont exigés par le
  plan du dossier, refus nommés de B ; règle du cabinet : contrôlés contre le plan publié du référentiel et le modèle du
  cabinet ; recontrôlés à chaque modification et à chaque activation. Une règle du cabinet dont le compte manque dans un
  dossier y est montrée « pas appliquée dans ce dossier » (lecture du dossier), avec le refus nommé.
- **AC-7 — Droits et cloisonnement** : l'associé gère les règles du cabinet, l'associé et le collaborateur celles d'un
  dossier ; sans le droit, tout se lit, rien ne change ; un autre cabinet ou un membre hors portée ne lit rien (404).

## Décisions retenues par défaut (contestables)

- **D-1203-1 — Module `src/automatisation`** (dossier de D), trois collections : `regles_d_affectation` (l'état courant
  d'une règle), `versions_des_regles_d_affectation` (en ajout seul), `ordres_des_regles_d_affectation` (les compteurs :
  numéro de règle par cabinet, version de l'ordre par portée). Index uniques `{ organisationId, numero }` et
  `{ regleId, version }`.
- **D-1203-2 — Numéro de règle** : « Règle n° 5 » — un numéro par cabinet, croissant, jamais réutilisé, commun aux
  règles du cabinet et des dossiers (FE-170). Les routes désignent une règle par ce numéro.
- **D-1203-3 — Conditions** (`si`) : `sens` `ACHAT` (défaut) ou `VENTE` ; `tiers[]` (1 → 20 valeurs) : une valeur répond
  si elle égale, une fois normalisée, le NIF ou le nom du tiers de la ligne (normalisations de la mémoire) ; `libelle[]`
  (1 → 20 motifs, 2 → 60 caractères) : un motif répond s'il est une suite de mots entiers du libellé (accents, casse et
  ponctuation ignorés) ; `montantMin`, `montantMax` (entiers ≥ 0, unités de la devise, bornes comprises, sur le montant
  hors taxes). Plusieurs valeurs d'une même condition : l'une suffit ; plusieurs conditions : toutes à la fois. Une
  ligne sans tiers (ou sans libellé, sans montant) ne répond pas à la condition qui le demande.
- **D-1203-4 — Résultat** (`alors`) : `compte` ; `tva` facultatif (`RECUPERABLE`, `NON_RECUPERABLE` à l'achat,
  `FACTUREE` à la vente, `SANS_TVA`) — absent, la règle ne décide pas la TVA ; `compteDeTva` facultatif (refusé avec
  `SANS_TVA`) ; `axe` facultatif, un libellé (1 → 60 caractères) : la comptabilité n'a pas encore de registre d'axes
  analytiques (FE-170 écart 5), il n'est donc pas contrôlé (nommé pour plus tard).
- **D-1203-5 — L'ordre, total** : règles du dossier d'abord, puis celles du cabinet ; dans chaque portée, le rang le
  plus bas d'abord. Le rang est unique dans une portée (pas d'égalité : la question 4 de A est tranchée), contigu (1 → n),
  et le numéro départage en défense. Créer sans rang place la règle en dernier ; avec un rang, elle s'insère et les
  suivantes descendent ; `POST …/{numero}/priorite { priorite }` la déplace. Chaque geste qui touche à l'ordre d'une
  portée avance la version de cet ordre dans la même transaction : deux gestes concurrents ne laissent ni trou ni
  doublon (l'un des deux est rejoué).
- **D-1203-6 — États** : `A_ESSAYER` à la création (« Enregistrer sans l'activer »), `ACTIVE`, `DESACTIVEE`. Seule une
  règle `ACTIVE` répond au moteur. **Une modification remet la règle à `A_ESSAYER`** : une règle changée se réessaie
  avant de servir (FE-170 point 7). Activer ou désactiver deux fois ne crée pas de version (200, rien ne change). Ici,
  activer n'exige pas encore l'essai sur l'historique : **1204** l'ajoute (`ESSAI_REQUIS`), avec la simulation.
- **D-1203-7 — Le référentiel d'une règle** : celui du dossier, lu sur son exercice ouvert (famille du dossier et
  système comptable décidé, `referentielEffectif`) pour une règle du dossier ; donné dans la requête pour une règle du
  cabinet (comme la mémoire du cabinet). Sans système décidé : 409 `REFERENTIEL_NON_DECIDE` (B), rien n'est écrit.
- **D-1203-8 — Comptes d'une règle du cabinet** : un compte propre du cabinet portant une racine du référentiel (actif,
  sinon `COMPTE_DESACTIVE`), ou un compte du plan publié et ses subdivisions (`COMPTE_SANS_RACINE`, `COMPTE_INCONNU`
  sinon ; la classe 9 admise comme chez B). Les comptes propres d'un dossier n'y comptent pas.
- **D-1203-9 — Droits** (auth, prêt de B ; hors du jeton) : `comptabilite:regle:gerer` (les règles d'un dossier) à
  l'associé et au collaborateur ; `comptabilite:regle-cabinet:gerer` (les règles du cabinet) à l'associé seul. Lire :
  `comptabilite:dossier:consulter` (les règles du cabinet comprises : elles citent des tiers, un membre client ne les lit
  pas). Le collaborateur lit les règles du cabinet (FE-170 point 8).
- **D-1203-10 — Bornes** : 500 règles par portée (`REGLES_TROP_NOMBREUSES`) ; 200 versions rendues à la lecture d'une
  règle, les plus récentes.
- **D-1203-11 — Aucun fait publié** (`comptabilite.regle.changee@1` supposé par FE-170 : aucun lecteur) ; aucune ligne
  à la piste d'audit des écritures (les versions sont la trace) ; nommés pour plus tard.
- **D-1203-12 — Refus du module** : même corps que ceux du service (`statusCode`, `error`, `code`, `message`,
  `details`), déclarés dans le module (patron de 1173, D-1173-14), sans toucher `common/refus.ts`.
- **D-1203-13 — Manifeste `comptabilite` 0.23.0** (après 0.22.0 de 1145 de B) : deux droits (le treizième et le
  quatorzième), quatre routes de lecture ; la source `manifestes/comptabilite.manifest.ts` est recopiée à l'octet ;
  recopie au catalogue → B.

## Contrat (annoncé avant le code)

**Une règle** (`VueDeRegle`) : `{ regleId, numero, portee: CABINET|DOSSIER, dossierId?, referentiel, priorite, etat:
A_ESSAYER|ACTIVE|DESACTIVEE, version, si: { sens, tiers[], libelle[], montantMin?, montantMax? }, alors: { compte,
tva?, compteDeTva?, axe? }, creeeLe, creeePar, modifieeLe, modifieePar }` ; une version (`VueDeVersion`) : `{ version,
acte: CREEE|MODIFIEE|ACTIVEE|DESACTIVEE|DEPLACEE, si, alors, priorite, etat, auteurId, le }`.

Sous `/api/v1/cabinet/regles-d-affectation` (organisation du jeton, jamais du chemin) :
- `GET ?referentiel=&etat=` — les règles du cabinet, par référentiel puis par rang. Droit : consulter.
- `GET /{numero}` — la règle et ses versions (`versions[]`, la plus récente d'abord). Droit : consulter.
- `POST` `{ referentiel, si, alors, priorite? }` → **201** la règle (`A_ESSAYER`, version 1). Droit :
  `comptabilite:regle-cabinet:gerer`.
- `PUT /{numero}` `{ si, alors }` → 200, version suivante, `A_ESSAYER`.
- `POST /{numero}/activer`, `POST /{numero}/desactiver` → 200 (compte recontrôlé à l'activation).
- `POST /{numero}/priorite` `{ priorite }` → 200, la règle à son nouveau rang.

Sous `/api/v1/dossiers/{dossierId}/regles-d-affectation` (portée du dossier, 404 hors portée) : les mêmes gestes, droit
`comptabilite:regle:gerer` ; le corps du `POST` n'a pas de `referentiel` (D-1203-7). `GET` rend
`{ dossierId, referentiel, regles: VueDeRegle[], reglesDuCabinet: (VueDeRegle & { auPlanDuDossier, refus? })[] }` :
les règles du dossier, puis celles du cabinet de son référentiel avec, pour chacune, si son compte est au plan de ce
dossier (sinon le refus nommé : elle n'y sera pas appliquée). Référentiel non décidé : `referentiel: null`, aucune règle
du cabinet.

Refus : 404 `REGLE_INTROUVABLE` (une règle d'une autre portée, d'un autre dossier ou d'un autre cabinet compris),
`DOSSIER_INTROUVABLE` ; 422 `REGLE_SANS_CONDITION`, `FOURCHETTE_INVERSEE`, `TVA_INCOHERENTE`, `MOTIF_VIDE` (une valeur
sans lettre ni chiffre une fois normalisée), `PRIORITE_HORS_BORNES` (`details.min`, `details.max`),
`REGLES_TROP_NOMBREUSES`, et ceux du plan (`COMPTE_INCONNU`, `COMPTE_SANS_RACINE`, `COMPTE_DESACTIVE`, `COMPTE_MASQUE`,
`details.champ` : `compte` ou `compteDeTva`) ; 409 `REFERENTIEL_NON_DECIDE` ; 400 (corps) ; 403 `DROIT_INSUFFISANT`.
Aucun fait. **Manifeste `comptabilite` 0.23.0** : droits `comptabilite:regle:gerer`, `comptabilite:regle-cabinet:gerer` ;
lectures `GET /api/v1/cabinet/regles-d-affectation`, `GET /api/v1/cabinet/regles-d-affectation/{numero}`,
`GET /api/v1/dossiers/{dossierId}/regles-d-affectation`, `GET /api/v1/dossiers/{dossierId}/regles-d-affectation/{numero}`.

**Pour 1204** (même dossier de D) : `moteur.ts` exporte `ordonnerLesRegles` et `regleQuiRepond(regles, ligne)` (pur) ;
`ReglesDAffectationService.reglesApplicables(portee, referentiel)` les rendra au brouillard proposé.

## Fichiers communs (D-L8-1)

`prospera-comptabilite-service` : `src/app.module.ts` (un module, `AutomatisationModule`), `src/module.manifest.ts` et
`src/module.manifest.spec.ts` (deux droits, quatre lectures, 0.23.0), `src/instance/effacement/plan-d-effacement.ts`
(les trois collections effacées avec l'organisation), `openapi.json` (cliché régénéré). Aucune migration, aucune
dépendance, aucun Dockerfile. `auth-service` (prêté) : `droits-hors-jeton.ts`, `table-d-acces-cabinet.ts` et leurs
gardes.

## Demandes

- **→ B** : recopie du manifeste `comptabilite` **0.23.0** au catalogue (deux droits, quatre lectures) — **demandée**
  le 08/12 à la fusion, SHA `dev` `1750ad6` (ouverte).
- **→ A** (FE-170, information) : routes ci-dessus ; rang unique par portée (pas d'égalité) ; une modification remet la
  règle « À essayer » ; activer sans essai jusqu'à 1204.

## Nommé pour plus tard

Le registre des axes analytiques (et le contrôle de l'axe d'une règle) ; le fait `comptabilite.regle.changee@1` ; une
alerte quand un compte d'une règle disparaît du plan après coup (FE-170 écart 3) ; « Prospera a remarqué 2 choix
répétés » (propositions depuis la mémoire) et « Faire une règle de ce choix » côté serveur (1204 ou après) ; une règle
qui propose une écriture entière ; l'export des règles d'un cabinet vers un autre.

## Livré (2026-12-08)

- **prospera-comptabilite-service #55** (`dev` `1750ad6`, rebasée sur `c912e69`) : dossier de D `src/automatisation` —
  `regle.ts` (la règle, une donnée : conditions et résultat typés, bornes, `regleBienFormee`, `placer`), `moteur.ts`
  (pur et déterministe : ordre total dossier → cabinet, rang, numéro ; seule une règle `ACTIVE` répond ; branché par
  1204), trois collections (`regles_d_affectation`, `versions_des_regles_d_affectation` en ajout seul,
  `ordres_des_regles_d_affectation`), `ReglesDAffectationService` (créer, modifier, activer, désactiver, déplacer,
  lire ; un compteur par portée exclut les gestes concurrents ; compte au plan à l'enregistrement, à la modification et à
  l'activation : plan du dossier de B, ou plan publié et modèle du cabinet), deux contrôleurs (cabinet, dossier).
  Communs (annoncés #1343) : `app.module.ts`, manifeste **0.23.0** et sa garde, plan d'effacement (trois collections),
  `openapi.json` (additif : 10 chemins, 14 schémas). Aucune migration, aucune dépendance, aucun Dockerfile.
- **auth-service #69** (`dev` `3dd7995`) : `comptabilite:regle:gerer` (associé et collaborateur),
  `comptabilite:regle-cabinet:gerer` (associé seul), hors du jeton.
- **Rouge transitoire** : `src/module.manifest.spec.ts` de la comptabilité compare au catalogue ; il reste rouge tant que
  B n'a pas recopié le manifeste 0.23.0 (annoncé sur `main` avant le code). Demande → B envoyée avec `dev` `1750ad6`.

## Preuves

- **Node 25** : 3 suites de `src/automatisation`, 61 tests ; garde du manifeste 46/46 ; `tsc` et lint 0.
- **Mutations** (37) : toutes rouges sur assertion. Premier passage 36 : 27 rouges, 2 survivants (R2 tiers vide, M3 nom
  vide : tests ajoutés), 6 rouges par la compilation seule (M4, M8, S2, S3, S5, S7) et 1 introuvable (S9) ; réécrits pour
  compiler (M4 « NIF jamais », M4b « NIF vide », M8 « montant absent = 0 », S2 « panne avalée », S3b « champ inversé »,
  S5 « classe 9 jamais », S7 « le compte principal pour chacun », S9 « modèle sans les comptes désactivés ») : rouges.
- **Node 24** (Docker, image de vérification de B, MongoDB 8 en jeu de répliques, Kafka KRaft) : unitaires 128/128
  suites (1986 tests, avant le rebase sur `c912e69`, recopie de contrats seule) ; socle `regles-d-affectation` **8/8**
  sur l'arbre fusionné (`f37bc92` = `7f8556a`, le dernier commit n'ajoute que 11 lignes de spec), `instance` 12/12,
  `plan-propre` 29/29, `memoire` 13/13 ; secrets 0.
- **§1.5** : `docker compose -p grp-d --profile comptabilite up --build` sain (4 services) ; `/health` 200, routes des
  règles 401 sans jeton.
- **Verrou Docker** : deux passages par script autonome (13:23 → 13:49, 14:12 → 14:14), sous 30 min ; rendus par le
  `trap` à zéro conteneur `grp-d`.

## Pièges

- **`DOCUMENT_SERVICE_URL`** est exigée par la configuration au démarrage du socle : sans elle, les 8 tests tombent
  avant toute assertion.
- **Une mutation qui rougit par la compilation** (`noUnusedLocals`, `unknown` d'un `catch`) ne prouve rien : la réécrire
  pour qu'elle compile (condition fausse à l'exécution plutôt que code retiré).
- **Python en mode texte écrit des CRLF** dans la copie de travail : écrire avec `newline=''`, comparer avec
  `--ignore-cr-at-eol`, `prettier` avant le commit.

## Suivante

STORY-1204 (l'application des règles aux écritures proposées, `_wt-d-compta`).
