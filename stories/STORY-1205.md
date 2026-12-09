# STORY-1205 : les actions en masse dans le brouillard

Status: done — livré le 2026-12-08 (prospera-comptabilite-service #59, `dev` `6eb2eb3`) ; fiche et contrat
annoncés avant le code (prospera-stories #1363) — lot 8 de D, n° 22

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 22. « Fini quand » : sur une sélection choisie par un
humain : valider, réimputer, supprimer ; chaque écriture passe les contrôles de la validation unitaire ; refus nommé par
écriture, jamais une sélection à moitié appliquée sans le dire ; une seule ligne de piste par écriture, l'action en
masse citée. **D-L8-11** : rien n'est validé sans le geste d'un humain du cabinet.
**Épic :** EPIC-281 (CH-P3) · **Points :** 8 · **Dépend de :** 1204 ✅ (comptabilité #56, `dev` `7112f0a`).
**Maquette :** FE-171 (validée le 30/11, bloc FE-166 → 172) : points 2 à 6, AC-2 et AC-3 ; écarts 1, 3, 4, 5 et 7 ;
questions Q1 à Q5 retenues avec leurs choix par défaut. Journal de A, « → D (30/11, bloc FE-166 → FE-172) », point (5) :
le contrat des actions en masse et une ligne de piste par écriture citant l'action.
**Dépôt :** `prospera-comptabilite-service` (B titulaire ; dossier de D `src/automatisation`, D-L8-1 ; worktree
`_wt-d-compta`, branche `MNV-1205` depuis `origin/dev` `7112f0a`). Aucun droit neuf : pas de PR auth.

**Rituel (08/12)** : aucune PR ouverte sur la comptabilité ; aucune demande neuve à D chez A, B, C sur ce dépôt ; aucune
migration. Le brouillard et sa validation (`src/ecritures`) restent à B : ils sont appelés par leur service ; les deux
retouches qu'il faut sont demandées à B (« Demandes »).

## Ce qui existait déjà

- B, par écriture : `ValidationService.valider` (exercice ouvert au journal, écriture complète, paie au livre, tiers sur
  les collectifs, comptes et journal au plan, trésorerie jamais créditrice, mois ouvert ; numéro définitif dans la
  transaction ; rejeu sans rien écrire), `BrouillardService.imputer` (le compte d'une ligne, STORY-1143 ; ligne de tiers
  refusée ; collectif refusé), `BrouillardService.abandonner` (le brouillard est supprimé ; pièces retirées, facture
  désinscrite). Chacun écrit **une** ligne de piste : `ECRITURE_VALIDEE`, `IMPUTATION_CHOISIE`, `ECRITURE_ABANDONNEE`.
- 1147 (B) : `422 PERIODE_CLOSE` (`details.periode`, `date`, `closJusquAu`, `premierJourOuvert`) ; le report d'un
  brouillard au mois ouvert se fait par la correction unitaire avec `dateDOrigine`.
- Les écritures calculées par Prospera : flux (`fait`), régularisation et sa contrepassation, dépréciation, provision,
  impôt, à-nouveaux de clôture.
- Aucune action en masse sur `origin/dev` (`7112f0a`).

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Trois gestes sur une sélection** : valider, réimputer (un compte pour toute la sélection), supprimer ; 1 à
  200 écritures d'un exercice, choisies par l'humain (identifiants), sans doublon.
- **AC-2 — Les contrôles de la validation unitaire** : chaque écriture passe par le service unitaire de B, avec ses
  contrôles et ses refus ; rien n'est contourné.
- **AC-3 — Un refus nommé par écriture** : chaque écriture rend son issue (`APPLIQUEE`, `SANS_EFFET`, `REFUSEE`,
  `NON_TRAITEE`, `INTERROMPUE`) et, refusée, le refus du geste unitaire (code, message, détails) ; un mois clos rend
  `PERIODE_CLOSE` avec `premierJourOuvert` (le report reste un geste explicite).
- **AC-4 — Jamais à moitié sans le dire** : le bilan compte les appliquées, sans effet, refusées, non traitées, et dit
  `complete` ; une panne en chemin arrête l'action, nomme l'écriture en cours et celles qui n'ont pas été traitées.
- **AC-5 — Avant tout** : un compte de réimputation hors du plan du dossier, ou collectif, est refusé avant toute
  écriture (« Rien n'a été changé »).
- **AC-6 — Une ligne de piste par écriture, l'action citée** : la ligne du geste unitaire porte `actionEnMasse` (→ B) ;
  une écriture refusée ou sans effet n'en écrit aucune.
- **AC-7 — Ce qui ne s'y prête pas** : une écriture calculée par Prospera ne se supprime pas d'ici ; seule une écriture
  de flux se réimpute parmi elles ; la ligne réimputée est désignée sans ambiguïté ou l'écriture est refusée.
- **AC-8 — Cloisonnement** : un autre cabinet, un dossier hors portée : 404 ; une écriture d'un autre exercice ou d'un
  autre dossier : refusée `ECRITURE_INTROUVABLE`, jamais touchée.

## Décisions retenues par défaut (contestables)

- **D-1205-1 — Où** : `src/automatisation/actions-en-masse.ts` (pur : l'ordre, la nature d'une écriture, la ligne à
  réimputer, le bilan), `actions-en-masse.service.ts` (`ActionsEnMasseService`), `actions-en-masse.controller.ts`,
  `actions-en-masse.dto.ts` ; `AutomatisationModule` importe `EcrituresModule` (B l'exporte, → B).
- **D-1205-2 — Trois routes, un droit chacune** : `POST /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/actions-en-masse/validation`
  (`comptabilite:ecriture:valider`), `…/reimputation` et `…/suppression` (`comptabilite:ecriture:saisir`) — les droits des
  routes unitaires. Pas sous `…/ecritures/actions-en-masse/…` : `POST …/ecritures/{ecritureId}/validation` de B
  capterait le chemin. Une route par geste garde un droit par route (garde des droits).
- **D-1205-3 — Le corps** : `{ ecritureIds: string[] }` (1 à 200, identifiants, sans doublon) ; réimputation : plus
  `compte`. 400 sinon, avant tout.
- **D-1205-4 — L'ordre** : la date de l'écriture, puis le journal, le rang provisoire et l'identifiant — les numéros
  définitifs suivent les dates ; l'ordre de la sélection n'entre pas en jeu. Une écriture absente de l'exercice est
  refusée `ECRITURE_INTROUVABLE` sans appel.
- **D-1205-5 — Une écriture à la fois**, chacune dans la transaction de son geste unitaire : une sélection n'est pas
  une transaction (une écriture refusée n'empêche pas les autres, FE-171 point 2). La sélection relue au début ; ce qui
  change entre-temps est jugé par le service unitaire (validée par un autre : `SANS_EFFET` ; supprimée :
  `ECRITURE_INTROUVABLE`).
- **D-1205-6 — Les issues** : `APPLIQUEE` ; `SANS_EFFET` (déjà validée ; déjà à ce compte) ; `REFUSEE` (`refus { code,
  message, details? }` du geste unitaire ou de D) ; `INTERROMPUE` (panne pendant son geste : 5xx ou erreur imprévue —
  appliquée ou non, à relire) ; `NON_TRAITEE` (après une interruption). Toute erreur de 400 à 499 est un refus nommé ; le
  reste arrête l'action (`interrompue { code, message }`).
- **D-1205-7 — La ligne réimputée** (FE-171 écart 5) : l'unique ligne à compléter (`aChoisir`), sinon l'unique ligne
  sans tiers d'un compte de charges (6) ou de produits (7) ; aucune : `LIGNE_A_REIMPUTER_INTROUVABLE` ; plusieurs :
  `LIGNE_A_REIMPUTER_AMBIGUE` (`details.lignes`). Déjà à ce compte : `SANS_EFFET`, rien d'écrit.
- **D-1205-8 — Les écritures calculées** (FE-171 Q3, écarts 3 et 7) : `ECRITURE_CALCULEE` (422, `details.nature` :
  `FLUX`, `REGULARISATION`, `CONTREPASSATION`, `DEPRECIATION`, `PROVISION`, `IMPOT`, `A_NOUVEAUX`) pour toute suppression
  et pour la réimputation, sauf une écriture de flux, que l'imputation de 1143 sert déjà. On corrige la source.
- **D-1205-9 — Une validée** : la suppression et la réimputation la refusent comme le service unitaire
  (`ECRITURE_VALIDEE_INALTERABLE`, `details.numero`) ; la validation la rend `SANS_EFFET` (rejeu, rien d'écrit).
- **D-1205-10 — La piste** : l'action reçoit un identifiant (UUID) ; la ligne du geste unitaire de chaque écriture le
  porte (`donnees.actionEnMasse`, → B). Aucune collection neuve : la piste fait la trace, le bilan rendu fait le compte
  rendu (pas de lecture d'une action passée au lot 8).
- **D-1205-11 — Le report au mois ouvert reste unitaire** : `PERIODE_CLOSE` porte `premierJourOuvert` ; « Reporter les N
  d'un mois clos » (FE-171 point 3) passe par la correction de 1147, écriture par écriture. Un report en masse demanderait
  un report du brouillard qui garde lignes et provenance (la correction les réécrit) : nommé pour plus tard.
- **D-1205-12 — Aucun droit neuf, aucun fait, manifeste inchangé (0.23.0)** ; refus de D déclarés dans le dossier de D
  (patron de `refus-des-regles.ts`).

## Contrat (annoncé avant le code)

- **Neuf** : `POST /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/actions-en-masse/validation | reimputation |
  suppression` → **200** `BilanDActionEnMasse` :
  `{ actionEnMasse, geste: VALIDER | REIMPUTER | SUPPRIMER, compte?, demandees, appliquees, sansEffet, refusees,
  nonTraitees, complete, interrompue?: { code, message }, resultats: [{ ecritureId, numeroProvisoire?, dateEcriture?,
  issue, numero?, ligne?, ancien?, refus?: { code, message, details? } }] }`.
- Refus avant tout : 400 (corps), 403 `DROIT_INSUFFISANT` et refus communs, 404 `DOSSIER_INTROUVABLE`,
  `EXERCICE_INTROUVABLE`, `EXERCICE_NON_OUVERT` ; réimputation : 422 `COMPTE_INCONNU`, `COMPTE_SANS_RACINE`,
  `TIERS_REQUIS`, 409 `COMPTE_DESACTIVE`, `COMPTE_MASQUE` (refus du plan du dossier de B). Codes neufs de D, par
  écriture : `ECRITURE_CALCULEE`, `LIGNE_A_REIMPUTER_INTROUVABLE`, `LIGNE_A_REIMPUTER_AMBIGUE`.
- **Piste** : `donnees.actionEnMasse` sur `ECRITURE_VALIDEE`, `IMPUTATION_CHOISIE`, `ECRITURE_ABANDONNEE` (additif, → B).
- Aucun fait ; aucun droit ; manifeste inchangé.

## Fichiers communs (D-L8-1)

`prospera-comptabilite-service` : `openapi.json` (cliché régénéré, additif). Ni `app.module.ts`, ni manifeste, ni plan
d'effacement (aucune collection), ni migration, dépendance ou Dockerfile. Les deux retouches de `src/ecritures` sont
faites par B (« Demandes »).

## Demandes

- **→ B (demande « ag ») — SERVIE** par B (comptabilité #57, `dev` `82fbbb2` ; un identifiant qui n'est pas un
  UUID est une erreur de l'appelant, D-ag-1) : (1) `ecritures.module.ts` exporte `ValidationService` ; (2) un
  dernier paramètre facultatif `contexte?: { actionEnMasse: string }` à `ValidationService.valider`,
  `BrouillardService.imputer` et `BrouillardService.abandonner` : présent, la ligne de piste du geste porte
  `donnees.actionEnMasse` ; absent, rien ne change (routes unitaires intactes).
- **→ A** (FE-171, information) : les trois routes, le bilan, les issues et les codes ; « Reporter » reste la correction
  unitaire (D-1205-11).

## Nommé pour plus tard

Le report en masse au mois ouvert (D-1205-11) ; la lecture d'une action passée ; la liste commune du brouillard avec
sa provenance côté serveur (`GET …/ecritures` filtré par origine, B, FE-171 écart 2) ; la suppression d'une écriture
importée qui laisse le même fichier se réimporter (FE-171 écart 6).

## Livré (2026-12-08)

- **prospera-comptabilite-service #59** (`dev` `6eb2eb3`) : dossier de D `src/automatisation` — `actions-en-masse.ts`
  (pur : `ordonner`, `natureCalculee`, `natureQuiRefuse`, `ligneAReimputer`, `bilan`, `lireLErreur`, refus de D),
  `ActionsEnMasseService.agir`, `ActionsEnMasseController` (trois routes), DTO ; `AutomatisationModule` importe
  `EcrituresModule`. Socle `test/socle/actions-en-masse.socle-spec.ts`. Commun : `openapi.json` seul (additif, annoncé
  #1363). Aucun fichier de B : les deux retouches de `src/ecritures` sont celles de B (#57, `82fbbb2`).
- **Contrat** : conforme à l'annonce.

## Preuves

- **Node 25** : `src/automatisation/actions-en-masse*` 2 suites, 62 tests (39 purs, 23 du service) ; `src/automatisation` et
  `src/import-ecritures` 12 suites, 210 tests ; `tsc` 0 après le rebase sur `82fbbb2` ; lint des fichiers touchés 0 ;
  cliché `openapi.json` régénéré (garde verte ; `RefusNommeDto` déjà pris, renommé `RefusDUneEcritureDto`).
- **Mutations** (49) : 47 rouges sur assertion au premier passage (`ts-jest` en transpilation seule à partir de P4 :
  aucun mutant ne peut rougir par la seule compilation) ; 2 survivants tués par des tests ajoutés (P28 : des détails
  qui ne sont pas un objet ; S4 : un doublon d'une écriture absente) ; aucun équivalent.
- **Node 24** (Docker, image de vérification de B, MongoDB 8 en jeu de répliques, Kafka KRaft ; arbre `73167a1` =
  `dev` `6eb2eb3`, même arbre vérifié) : unitaires 134/134 suites (2 117 tests, 3 ignorés) ; socle `actions-en-masse`
  **13/13** : validation de 5 écritures (3 validées dans l'ordre des dates AC-000001 → 3, une refusée
  `TRESORERIE_CREDITRICE`, une d'un autre exercice `ECRITURE_INTROUVABLE` jamais touchée), une ligne de piste
  `ECRITURE_VALIDEE` par écriture qui cite l'action et aucune pour la refusée, rejeu sans effet ni ligne neuve, 403 sans
  le droit de valider ; réimputation (ligne de charges changée, `IMPUTATION_CHOISIE` citée, sans effet si déjà à ce
  compte, 422 `COMPTE_SANS_RACINE` et `TIERS_REQUIS` avant tout, validée et ligne ambiguë refusées) ; suppression (deux
  abandons cités, validée refusée) ; piste de l'exercice intacte ; 400 sur le corps ; autre cabinet 404 ; autre dossier
  `ECRITURE_INTROUVABLE`. Premier passage (arbre `f54bf42`) : socle `validation` 28/28, `ecritures` 19/19,
  `regles-d-affectation` 10/10 ; secrets 0.
- **§1.5** : `docker compose -p grp-d --profile comptabilite up --build` sain (4 services) ; `/health` 200, les trois
  routes 401 sans jeton.
- **CI GitHub** : la dernière exécution n'a pas démarré (facturation du compte GitHub, réservée à l'utilisateur) ; la
  précédente ne rougissait que sur la donnée de test 3999, corrigée (801100).
- **Verrou Docker** : deux passages par script autonome (00:36 → 00:43, 01:08 → 01:24), chacun sous 30 min, rendus par
  le `trap` à zéro conteneur `grp-d`, après 2 h d'attente du verrou (A, B, C).

## Pièges

- **Une demande à B qui change la signature d'un service de B** : coder contre une copie locale non committée de la
  signature demandée (`git diff src/ecritures` gardé à part), commit des seuls fichiers de D, puis retirer la copie et
  rebaser sur le SHA de B avant tout `tsc`, mutation finale ou preuve Docker.
- **Un nom de DTO déjà pris** (`RefusNommeDto` existe dans `exercices/tenue.dto.ts`) : la garde OpenAPI des homonymes
  le dit ; renommé `RefusDUneEcritureDto`.

## Suivante

STORY-1206 (les écritures récurrentes du dossier, `_wt-d-compta`, docs `_wt-d-stories`).
