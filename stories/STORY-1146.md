# STORY-1146 : Les dotations et les cessions d'immobilisations proposent leurs écritures d'inventaire

Status: done — **livrée le 2026-12-01** : balance-service **#182** (`dev` `5a91c89`), prospera-comptabilite-service **#29**
(`dev` `429136f`), platform-catalog-service **#107** (`dev` `299e4ba`) ; fiche et contrat annoncés avant le code (stories
**#1157**), sources des manifestes **#1163** (`main` `2561d16`) ; voir « Livraison ». Lot 8 de B, n° 6,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 6 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-271 · **Points :** 5 · **Dépend de :** 1142 (plan officiel), réutilise 1143 et 1144 (flux), respecte
1147 (`PERIODE_CLOSE`) et 1148 (contrôles de clôture). **Dépôts :** `balance-service` (le registre publie un fait
neuf) ; `prospera-comptabilite-service` (le fait consommé, les écritures proposées, le contrôle du registre) ;
`platform-catalog-service` (recopie des manifestes `balance` 1.3.0 et `comptabilite` 0.11.0) ; `prospera-stories`
(sources des manifestes). **Aucun droit neuf, aucune route neuve ; un fait publié neuf, consommé.**
**Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1146, AC-1 → AC-5) ; `frontend-stories/FE-159.md`.

*En tant que comptable d'un dossier tenu au journal, je retrouve les dotations de l'exercice et les cessions
calculées par le registre, sans les recalculer.*

## Ce qui existait (relu avant d'écrire)

- **Le registre** (`balance-service`, `modules/immobilisations`, STORY-528) : mouvements append-only (acquisition,
  mise en service, cession avec `prixCession`, mise au rebut, réévaluation, annulation), plan recalculé à chaque
  lecture (`calculerPlan`, la dotation de l'exercice de sortie déjà arrêtée à la date de sortie), publication
  `POST /dossiers/{d}/immobilisations/dotations/publier` : balance dotée (681x/28x par contreparties déclarées) et
  `immobilisations.tableau.publie` (note 3, lu par bilan). **Aucune catégorie** autre que le compte, **aucun plan
  fiscal** (pas de dérogatoire), **ni TVA ni client** sur la cession, **aucune écriture** de sortie ni de prix.
- **La comptabilité** (1143, 1144) : faits gardés une fois (`faits_de_flux`), cadre commun (dossier, exercice de la
  tenue locale, table `imputation-des-flux@1`, mois clos ⇒ en attente, reprise `reporter`), écriture `FLUX` au
  brouillard, piste `ECRITURE_PROPOSEE`, ligne `IMPUTATION_A_CHOISIR`. Le contrôle `IMMOBILISATIONS_ECART_REGISTRE`
  (1148) existe en coquille : « non évalué, le registre n'est pas encore tenu ».

## Contrat annoncé avant la fusion du code (2026-12-01)

### Le fait publié : `immobilisations.inventaire.publie@1` (balance-service)

Émis à chaque publication des dotations (`dryRun=false`), dans la transaction du tableau ; clé `dossierId` ; schéma
`docs/schemas/immobilisations.inventaire.publie.v1.schema.json` (modèle fermé), copié à l'octet dans
`contrat/consommes/` de la comptabilité. État absolu de l'exercice :

```
{ schemaVersion: 1, eventId, occurredAt, orgId, dossierId, exerciceId, exercice: { debut, fin }, devise, exposant,
  empreinte, publieParUserId,
  dotations: [{ compte, compteAmortissement, compteDotation, immobilisations, dotation, brutCloture,
                amortissementsCloture, plan: { immobilisationIds: [], empreinte } }],
  cessions:  [{ immobilisationId, designation, compte, compteAmortissement, compteDotation,
                type: CESSION | MISE_AU_REBUT, date: AAAA-MM-JJ, valeurOrigine, dotationComplementaire,
                cumulAmortissements, valeurNetteComptable, prixCession }] }
```

Manifeste `balance` 1.3.0 : `publie` += `immobilisations.inventaire.publie`.

### La comptabilité (prospera-comptabilite-service)

- Consommé par le groupe `comptabilite-flux-d-immobilisations` (`KAFKA_FLUX_D_IMMOBILISATIONS_GROUP_ID`). Un fait se
  décompose en **faits gardés** (`faits_de_flux`, chacun sa garde, son attente, sa reprise) : `DOTATIONS_D_INVENTAIRE`
  (un par publication) ; pour chaque sortie, `CESSION_DOTATION`, `CESSION_SORTIE`, `CESSION_PRIX` (cession seule).
- **Dotations** (AC-2) : une écriture au journal de nature `OPERATIONS_DIVERSES`, datée de la fin de l'exercice :
  débit de chaque compte de dotation (681x), crédit de chaque compte d'amortissement (28x), **pour l'écart** avec ce
  que portent déjà les écritures `DOTATIONS_D_INVENTAIRE` de l'exercice (AC-5) ; écart nul ⇒ `IGNORE`
  `DOTATION_DEJA_PROPOSEE` ; écart négatif ⇒ sens inverse.
- **Cession** (AC-3), à la date de sortie, journal OD : (1) dotation complémentaire 681x / 28x ; (2) sortie : débit
  28x (cumul) et 81x (valeur nette), crédit du compte d'immobilisation (valeur d'origine) ; (3) prix : débit 485,
  crédit 82x (prix HT). 81x et 82x par la classe du bien (21 ⇒ 811/821 ; 22 à 24 ⇒ 812/822 ; 26, 27 ⇒ 816/826), lus
  dans la table `imputation-des-flux@1` (SN, version 3, section `immobilisations`).
- Filtres `fait` de `GET …/ecritures` += `DOTATIONS_D_INVENTAIRE`, `CESSION_DOTATION`, `CESSION_SORTIE`,
  `CESSION_PRIX` ; `GET /dossiers/{d}/flux` les liste ; reprise inchangée.
- **Contrôle** (AC-4) : `IMMOBILISATIONS_ECART_REGISTRE` (à expliquer) est jugé au mois qui contient la fin de
  l'exercice, contre le dernier inventaire publié : par compte d'immobilisation, solde débiteur validé = valeur brute
  au registre ; par compte d'amortissement, solde créditeur validé = amortissements au registre. Autre mois, ou aucun
  inventaire publié : non évalué (dit).
- Manifeste `comptabilite` 0.11.0 : `consomme` += `immobilisations.inventaire.publie@1`.

## Ce qui doit être vrai à la fin

- AC-1 : la publication émet le fait, par catégorie, avec le plan qui justifie (biens et empreinte).
- AC-2 : dotations au brouillard du journal OD, à la clôture, 681x/28x.
- AC-3 : les trois écritures d'une cession, cas du livre recalculé à la main (15 000 000, sortie au 181e jour).
- AC-4 : le contrôle compare registre et grand livre, catégorie par catégorie.
- AC-5 : une dotation recalculée propose l'écart, jamais une seconde dotation entière.

## Décisions retenues par défaut (contestables)

- **D-1146-1 — La catégorie est le compte d'immobilisation et ses deux contreparties** : le registre n'en connaît pas
  d'autre ; une table de catégories serait une story du registre.
- **D-1146-2 — Un fait neuf, pas le tableau élargi** : `immobilisations.tableau.publie` est lu par bilan (note 3) et
  ne porte ni contreparties ni sorties ; le fait neuf est publié dans la même transaction, jamais l'un sans l'autre.
- **D-1146-3 — La dotation d'une catégorie exclut les biens sortis dans l'exercice** : la leur, arrêtée à la date de
  sortie, est la dotation complémentaire de la cession ; jamais deux fois.
- **D-1146-4 — Pas de dérogatoire** : le registre ne tient aucun plan fiscal ; 851/151 (et 861) viendront avec lui
  (nommé pour plus tard). Le fait n'a pas de champ vide pour cela : un schemaVersion neuf l'ajoutera.
- **D-1146-5 — Le prix de cession est hors taxe, sans TVA** : le registre ne connaît ni la TVA ni le client de la
  cession ; la TVA collectée, quand la cession y est soumise, s'ajoute à l'écriture proposée par le comptable
  (nommé pour plus tard : la cession au registre portera sa TVA).
- **D-1146-6 — Un fait reçu, plusieurs faits gardés** : une cession se garde par `immobilisationId:date` (republier
  ne la repropose pas) ; la dotation par publication (`eventId`) : chaque publication recalcule l'écart.
- **D-1146-7 — L'écart se mesure aux écritures en place** (brouillard ou validées, `DOTATIONS_D_INVENTAIRE` de
  l'exercice), compte par compte : une écriture abandonnée ne compte plus, la suivante repropose ce qui manque.
- **D-1146-8 — Journal de nature `OPERATIONS_DIVERSES`** ; absent ⇒ en attente `JOURNAL_DES_OPERATIONS_DIVERSES_ABSENT`.
  Mois clos ⇒ en attente `PERIODE_CLOSE`, reprise `reporter` (1147). Les propositions sont des brouillards : la
  clôture du mois les bloque (1148).
- **D-1146-9 — 81x et 82x par la classe du bien**, au plus long préfixe de la table (SN seul ; SMT, CIMA, SFD :
  `REFERENTIEL_SANS_TABLE`, comme 1143).
- **D-1146-10 — Montants** : `montant / 10^exposant` ; un résultat non entier ⇒ `IGNORE` `FAIT_INCOHERENT`.
- **D-1146-11 — Le contrôle se juge au mois de clôture de l'exercice**, sur les écritures validées : le registre est
  un état de clôture ; les mois d'avant ne le comparent pas.

## Hors périmètre (nommé)

- Le dérogatoire (D-1146-4) ; la TVA et le client de la cession (D-1146-5) ; l'annulation d'une sortie déjà proposée
  (une contre-passation à la main) ; une catégorie autre que le compte (D-1146-1).

## Livraison (2026-12-01)

- **balance-service #182** : `inventaire.regles.ts` (pur), le fait et son schéma, `inventairePublie` sous la session du
  tableau (création comme NOP ou rien à écrire) ; un aperçu ne publie rien.
- **comptabilité #29** : `faits-d-immobilisations.ts` (lecteur, décomposition), `ecritures-d-inventaire.ts` (pur),
  `flux-d-immobilisations.consumer.ts`, cadre commun étendu (`recevoirLInventaire`, `proposerLInventaire`,
  `dotationsDejaPortees`), table SN v3, contrôle jugé, manifeste 0.11.0, socle `flux-immobilisations`.
- **catalogue #107** : `balance` 1.3.0, `comptabilite` 0.11.0 (garde verte, 48).

### Preuves

- Node 24 (images `verification`) : comptabilité 1 384 tests (89/89 suites), balance 6 012 (303/303) ; `compose up`
  sain (santé 200).
- Socle sur pile `grp-b` neuve, chaque suite seule : `flux-immobilisations` 4/4 (AC-2, AC-3 au cas du livre, AC-5,
  mois clos et reprise, AC-4), `flux` 13, `flux-paiement` 8, `controles` 9, `periodes` 15, `ecritures` 19.
- Cas du livre recalculé à la main : 15 000 000 sur 5 ans, sortie au 181e jour (30/06) ⇒ dotation complémentaire
  1 500 000 (moteur du registre, puis écritures), valeur nette, prix 9 000 000 ⇒ 812/822/485.
- Mutation sur la logique neuve : 17/17 mutants valides tués (balance 5, comptabilité 12 ; trois par l'équilibre de la
  pièce levé dans le test) ; un mutant ne compilait pas (écarté).
- Verrou Docker 11:50 → 12:13, rendu ; C et D prévenus.

### Décisions prises au code (contestables)

- **D-1146-12** : ce qui est déjà porté se compte en débit − crédit pour tout compte ; un compte porté que l'inventaire
  ne vise plus revient à zéro ; des écritures en place déséquilibrées ⇒ `IGNORE` `FAIT_INCOHERENT`.
- **D-1146-13** : le contrôle ne compare que les comptes nommés par l'inventaire, à l'égalité stricte (sans préfixe) ;
  les catégories d'un même compte sont sommées ; un compte absent du grand livre vaut 0.
- **D-1146-14** : `controles-de-cloture@1` inchangé (1.0.0) ; le résultat porte un détail `registre[]` (compte, nature,
  registre, grand livre, écart) ; un dernier inventaire incohérent rend le contrôle non évalué, et le dit.
- **D-1146-15** : un montant non entier à l'exposant est gardé avec son incohérence puis `IGNORE` `FAIT_INCOHERENT` ;
  identifiants ObjectId mis en minuscules ; dossier absent ⇒ `DOSSIER_NON_RATTACHE`.
- **D-1146-16** : une classe sans 81x/82x à la table ⇒ ligne `IMPUTATION_A_CHOISIR` (`CLASSE_SANS_COMPTE`) ; la copie
  du schéma suit le nom du topic (`contrat/consommes/immobilisations.inventaire.publie.json`) ; la spec du manifeste lit
  `PROSPERA_STORIES` (défaut inchangé).

### Réponse aux « Écarts » de FE-159

- Écart 1 (table d'imputation) : servi pour les immobilisations (SN v3) ; 6813/2844 viennent des contreparties
  déclarées au registre. La paie (1145) reste à venir.
