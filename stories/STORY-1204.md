# STORY-1204 : les règles s'appliquent aux écritures proposées

Status: in-progress — fiche et contrat annoncés avant le code (2026-12-08) — lot 8 de D, n° 21

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 21. « Fini quand » : appliquées aux écritures
proposées par le lot de factures (1097, 1100), l'import (1173) et les relevés ; ordre : règle du dossier, règle du
cabinet, mémoire des choix (1098), suggestion ; la ligne porte la provenance « règle » et la règle citée ; une règle se
simule sur l'historique avant d'être activée ; tout reste au **brouillard**. **D-L8-11** : aucune règle n'est en mode
automatique ; une règle propose, un humain valide.
**Épic :** EPIC-281 (CH-P3) · **Points :** 5 · **Dépend de :** 1203 ✅ (comptabilité #55, `dev` `1750ad6`).
**Maquette :** FE-170 (validée le 30/11, bloc FE-166 → 172), points 2, 6 (« Essayer sur l'historique ») et 7 (« Activer,
c'est après l'essai ») ; AC-3 ; écart 4 (volume et durée de l'essai à fixer par D) ; questions Q4 (« Activer » exige
l'essai : oui) et Q5 (la règle passe avant le choix mémorisé, qui n'est pas effacé) retenues. FE-169 : « Une règle
connaît cette ligne » sous un compte absent d'un fichier importé (affichage seulement).
**Dépôt :** `prospera-comptabilite-service` (B titulaire ; dossiers de D `src/automatisation` et `src/import-ecritures`,
D-L8-1 ; worktree `_wt-d-compta`, branche `MNV-1204` depuis `origin/dev` `1750ad6`). Aucun droit neuf : pas de PR auth.

**Rituel (08/12)** : aucune demande neuve à D chez A, B, C sur ce dépôt ; aucune PR ouverte sur la comptabilité ; aucune
migration (index Mongoose). Le brouillard, la mémoire (`src/memoire`), le lot de factures (`src/factures`) et le plan du
dossier restent à B et ne changent pas dans cette story.

## Ce qui existait déjà

- 1203 (D) : `moteur.ts` (`ordonnerLesRegles`, `conditionsRepondent`, `regleQuiRepond`, purs) ;
  `ReglesDAffectationService.reglesApplicables(organisationId, dossierId, referentiel)` ; le contrôle d'un compte au
  plan du dossier (refus nommés de B) ; les états `A_ESSAYER`, `ACTIVE`, `DESACTIVEE`, une version par geste.
- B : le lot de factures (`FacturesService.evaluer`, `proposer` de `regles-des-factures.ts`) pose la mémoire des choix
  (`MEMOIRE_DOSSIER`, `MEMOIRE_CABINET`) puis le compte par défaut du tiers ; une correction (`CORRECTION`) l'emporte
  toujours. Les écritures (`ecritures`) : lignes `compte`, `libelle`, `debit`, `credit`, `tiersId` ; devises XOF, XAF
  (aucune décimale) ; statuts `BROUILLARD`, `VALIDEE`.
- 1173 (D) : l'aperçu et l'import d'un fichier d'écritures rendent `comptesAbsents[]` (compte refusé par le plan du
  dossier) ; aucun compte n'est remplacé sans la décision `remplacer` (D-1173-7).
- Les relevés bancaires : **aucun module** dans la comptabilité au 08/12 (FE-170 point 2 : « Bientôt »).

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Une proposition par les règles** : pour une ligne (sens, tiers, libellé, montant HT) d'un dossier, le service
  `AffectationParLesReglesService.proposer` rend la proposition de la première règle `ACTIVE`, dans l'ordre total de
  1203 (dossier puis cabinet, rang), dont les conditions répondent **et** dont les comptes sont au plan de ce dossier
  au moment de l'appliquer ; sinon rien (la mémoire, puis la suggestion, prennent la suite chez l'appelant).
- **AC-2 — La provenance « règle » et la règle citée** : la proposition porte `source.origine` `REGLE_DOSSIER` ou
  `REGLE_CABINET`, le numéro et la version de la règle (« Règle n° 5 · SODIGAZ → 6053 (règle du dossier) »).
- **AC-3 — L'import (1173)** : sous chaque compte absent du plan, les règles qui connaissent ses lignes (numéro,
  version, portée, compte proposé, nombre de lignes) ; rien n'est remplacé sans la décision du comptable.
- **AC-4 — L'essai sur l'historique** : une règle se simule sur les écritures du dossier (six mois) : lignes
  concernées, gagnées, dont le compte changerait, dépassées par une règle plus forte, non appliquées (compte hors du
  plan du dossier), avec des exemples (compte avant → après).
- **AC-5 — Activer, c'est après l'essai** : activer exige un essai de la version courante (409 `ESSAI_REQUIS`) ; une
  nouvelle version (modification, déplacement, désactivation) demande un nouvel essai.
- **AC-6 — Tout reste au brouillard** : aucune écriture n'est écrite, validée ni changée par une règle ; l'essai ne
  touche à aucune écriture.
- **AC-7 — Cloisonnement** : un autre cabinet, un dossier hors portée ou une règle d'une autre portée : 404.

## Décisions retenues par défaut (contestables)

- **D-1204-1 — Où** : `src/automatisation/application.ts` (pur : la proposition d'une règle, le sens d'une ligne,
  l'essai), `src/automatisation/affectation-par-les-regles.service.ts` (`AffectationParLesReglesService`, exporté par
  `AutomatisationModule`), la route de l'essai dans le contrôleur des règles du dossier ; `src/import-ecritures` (1173).
- **D-1204-2 — L'ordre appliqué** : celui du moteur de 1203, parmi les règles `ACTIVE` ; chaque règle qui répond est
  recontrôlée au plan du dossier (règle du dossier comprise : un compte désactivé après coup) ; une règle hors du plan
  est **sautée** et la suivante peut répondre (« pas appliquée dans ce dossier », FE-170 écart 3). Le contrôle n'est
  fait que pour les règles qui répondent, une fois par appel.
- **D-1204-3 — La proposition** : `{ compte, tva?, compteDeTva?, axe?, regle: { regleId, numero, version, portee },
  source: { origine: REGLE_DOSSIER | REGLE_CABINET, regle: "<numéro>", version: "<version>", regleId } }` — la `source`
  a la forme de celle des propositions du lot de factures (précisions en chaînes).
- **D-1204-4 — Le lot de factures (1097, 1100) est le code de B (§1.2)** : il appelle
  `AffectationParLesReglesService.proposer` avant la mémoire ; la règle prend la place du choix mémorisé pour le compte
  et la TVA (le choix n'est pas effacé : il reprend la main quand la règle est désactivée, FE-170 Q5) ; une correction
  l'emporte toujours (FE-170 point 7). **→ B** (demande, non bloquante pour la fusion de D) : texte exact dans
  « Demandes » ci-dessous.
- **D-1204-5 — La ligne d'une facture** (pour B) : `sens` du lot ; `tiers` : nom et NIF du tiers retenu, sinon ceux
  lus (`fournisseur`, `nifEmetteur`) ; `libelle` : le libellé de la pièce (corrigé, sinon proposé) ; `montantHt` : le HT
  lu (corrigé, sinon lu).
- **D-1204-6 — La ligne d'un fichier importé** : `sens` par la classe du compte du fichier (6 au débit : `ACHAT` ; 7 au
  crédit : `VENTE` ; autre : aucune règle) ; `tiers` : le tiers de l'écriture (son code `auxiliaire` au registre du
  dossier : nom, NIF) ; `libelle` : celui de la ligne, sinon celui de l'écriture ; `montantHt` : le débit ou le crédit.
  Sous chaque compte absent : `regles[]` `{ numero, version, portee, compte, lignes }`, par nombre de lignes puis numéro.
- **D-1204-7 — L'essai** : `POST /api/v1/dossiers/{dossierId}/regles-d-affectation/{numero}/essai` — une règle du
  dossier, ou une règle du cabinet du référentiel du dossier (l'essai d'une règle du cabinet se fait dans un dossier :
  la lecture de tous les dossiers est nommée pour plus tard). Droit : `comptabilite:dossier:consulter` (FE-170 point 8 :
  sans le droit de gérer, on essaie). Historique : les écritures du dossier (brouillard et validées) datées des **six
  derniers mois** (du même jour six mois avant à aujourd'hui), au plus les **2 000 plus récentes** (`tronque`). Lignes
  candidates : classe 6 au débit (`ACHAT`), classe 7 au crédit (`VENTE`) ; tiers : celui de la première ligne qui en
  porte un ; libellé de la ligne ; montant = débit ou crédit. La règle essayée compte comme `ACTIVE`, parmi les règles
  actives du dossier et du cabinet.
- **D-1204-8 — Le résultat de l'essai** : `{ regle: { numero, version, portee }, dossierId, du, au, ecrituresLues,
  lignesLues, tronque, auPlanDuDossier, refus?, concernees, gagnees, changees, depassees, nonAppliquees, exemples[] }` ;
  `exemples` (au plus 50) : `{ ecritureId, numero, date, libelle, tiers?, montantHt, compteActuel, issue: GAGNEE |
  DEPASSEE | NON_APPLIQUEE, compteDeLaRegle?, par? }` — les lignes dont le compte changerait d'abord, puis gagnées,
  dépassées, non appliquées ; dans chaque groupe, la plus récente d'abord.
- **D-1204-9 — La trace de l'essai** : la règle garde son dernier essai `dernierEssai { version, dossierId, le, par,
  concernees, gagnees, changees, depassees, nonAppliquees }` (rendu par les lectures de la règle) ; ce n'est pas une
  version (la règle ne change pas) ; il n'est noté que si la règle est restée à la même version pendant l'essai.
- **D-1204-10 — `ESSAI_REQUIS`** (409, `details.version`, `details.versionEssayee` ou `null`) : activer une règle dont
  le dernier essai n'est pas celui de sa version courante. Le compte au plan est contrôlé d'abord (422 avant 409).
  Déjà active : 200, rien ne change (inchangé).
- **D-1204-11 — Aucun droit neuf, aucun fait, manifeste inchangé (0.23.0)** : l'essai écrit sa trace, il n'est donc
  pas une route de lecture seule.

## Contrat (annoncé avant le code)

- **Neuf** : `POST /api/v1/dossiers/{dossierId}/regles-d-affectation/{numero}/essai` (sans corps) → **200**
  `ResultatDEssai` (D-1204-8). Refus : 404 `REGLE_INTROUVABLE`, `DOSSIER_INTROUVABLE` ; 409 `REFERENTIEL_NON_DECIDE` ;
  403 `DROIT_INSUFFISANT`.
- **Changé** : `POST …/{numero}/activer` (cabinet et dossier) → 409 `ESSAI_REQUIS` sans essai de la version courante.
  `VueDeRegle` gagne `dernierEssai?` (additif).
- **Additif (1173)** : `comptesAbsents[].regles[]` `{ numero, version, portee, compte, lignes }` dans l'aperçu
  (`POST …/imports/ecritures/apercu`) et dans le refus d'un import.
- **Service exporté** (pour B) : `AffectationParLesReglesService.proposer({ organisationId, dossierId }, referentiel,
  lignes: Map<cle, LigneAAffecter>)` → `Map<cle, PropositionDeRegle>` (D-1204-3) ; `LigneAAffecter` de `moteur.ts`.
- Aucun fait ; aucun droit ; manifeste inchangé.

## Fichiers communs (D-L8-1)

`prospera-comptabilite-service` : `openapi.json` (cliché régénéré, additif). Aucun autre : ni `app.module.ts`, ni
manifeste, ni plan d'effacement (aucune collection neuve), ni migration, ni dépendance, ni Dockerfile.

## Demandes

- **→ B** (lot de factures, D-1204-4 et 5) : dans `FacturesModule`, importer `AutomatisationModule` ; dans
  `FacturesService.evaluer`, avant `ajouterLaMemoire`, appeler `AffectationParLesReglesService.proposer({
  organisationId, dossierId }, ctx.referentiel.referentiel, lignes)` pour les pièces non inscrites ; quand une règle
  répond, elle tient la place du choix mémorisé pour `compte` et `tva` (`RECUPERABLE`, `NON_RECUPERABLE` à l'achat) avec
  sa `source` (`REGLE_DOSSIER` / `REGLE_CABINET`, `regle`, `version`), la mémoire gardant `journal` et `tiersId` ; une
  `CORRECTION` l'emporte toujours ; `SourceDto` nomme les deux origines. Non bloquant pour D.
- **→ A** (FE-170, FE-169, information) : la route de l'essai, `ESSAI_REQUIS`, `dernierEssai`, `comptesAbsents[].regles`.

## Nommé pour plus tard

Les relevés bancaires (aucun module : le service `proposer` les servira) ; l'essai d'une règle du cabinet sur tous les
dossiers ; « Prospera a remarqué 2 choix répétés » et « Faire une règle de ce choix » côté serveur ; une alerte quand
un compte d'une règle sort du plan après coup ; l'axe analytique porté sur la ligne du brouillard (pas de registre des
axes) ; les écritures des flux (1143 → 1146) qui ont leur propre table d'imputation.
