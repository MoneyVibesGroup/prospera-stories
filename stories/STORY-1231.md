# STORY-1231 : Le type d'entité `EBNL` et sa famille, les formes juridiques, la résolution de référentiel, le tag de balance `SYCEBNL`

Status: done — 🏁 **2026-12-09** : dossier-service #74 (`dev` `08cac23`) et balance-service #204 (`dev` `02599af`) ; fiche écrite le 2026-12-09 **avant le code** (docs #1375, `main` `5f87dfa`).

**Épic :** EPIC-283 (`epics-sycebnl-2026-12-09.md`). **Points :** 5. **Lot :** 9 (plan §5.3, n° 6).
**Dépôts :** `dossier-service` (**passation limitée de B à C pour cette seule story, rendue à sa fusion**, plan §5.1) ;
`balance-service` (branche **empilée** sur celle de STORY-1230, `c/1230-sycebnl`, tant que 1230 n'est pas fusionnée).
**Dépend de :** STORY-1230 (le paquet `sycebnl@1.0`, recopié dans `balance-service`).
**Débloque :** STORY-1232 (états des associations), 1234 (projets : la famille `PROJET`), 1235 (registre des donateurs),
qui trouvent un dossier EBNL, sa famille publiée, et une balance tagguée `SYCEBNL`.

**Sources :** cadrage `cadrage-ong-sycebnl-2026-11-23.md` (§3 les deux familles de l'art. 4 ; §4 la ligne « Type
d'entité », « Forme juridique », « Pont des tags » ; §6 Q2) ; plan du lot 9 §5.2, §5.5 (D-L9-2) ; fiche STORY-1230
(D-1230-1 : le type et le tag sont ici).

## Pourquoi

Un cabinet ne peut pas ouvrir aujourd'hui le dossier d'une association : `TypeEntite` ne connaît que `ENTREPRISE`,
`MICROFINANCE` et `ASSURANCE`, et `FormeJuridique` que les sociétés. Une église passée en `ENTREPRISE` / `AUTRE` est
résolue en SYSCOHADA : sa balance est validée contre le plan des entreprises, où rien ne refuse et tout est faux
(« Capital » au lieu des dotations, aucun fonds affecté). Le paquet `sycebnl@1.0` existe (1230) ; il manque le chemin
qui y mène un dossier.

## Décisions retenues par défaut (contestables)

- **D-1231-1 — Un type `EBNL`, une famille en attribut (D-L9-2, Q2).** `TypeEntite` gagne `EBNL`. Le dossier gagne
  `familleEbnl` : `ASSOCIATION` (associations et ordres professionnels : associations, fondations, organisations
  religieuses, ordres professionnels) ou `PROJET` (projets de développement financés par des bailleurs), art. 4.
  **Obligatoire si et seulement si** `typeEntite = EBNL` : absente pour un EBNL → `400 FAMILLE_EBNL_REQUISE` ; présente
  pour un autre type → `400 FAMILLE_EBNL_HORS_EBNL`. Le refus vit dans le service (comme `DEVISE_REQUISE`), avec un code
  métier. **Figée à la création** comme `typeEntite` (`CHAMPS_IDENTITE_FIGES`) : elle choisit les états (1232 / 1234) ;
  la changer rejouerait une liasse sur d'autres états. Absente de `PATCH /api/v1/dossiers/{id}`.
- **D-1231-2 — Cinq formes juridiques** (cadrage §4) : `ASSOCIATION`, `FONDATION`, `ORGANISATION_RELIGIEUSE`,
  `ORDRE_PROFESSIONNEL`, `PROJET`. **Cohérence forme ↔ type**, à la création, à la modification de l'identité (la forme
  y est modifiable) et à la création d'un dossier de démonstration : une de ces cinq formes exige `EBNL` ; un `EBNL`
  accepte ces cinq formes et `AUTRE` (partis, syndicats, mutuelles d'entraide…), jamais `SA`, `SARL`, `SAS`, `SUARL`,
  `EI`. Sinon `400 FORME_JURIDIQUE_INCOMPATIBLE` (détails : `typeEntite`, `formeJuridique`, formes admises). Aucune
  cohérence imposée entre la forme et la famille (une association peut porter un projet). Le dirigeant requis reste
  celui des sociétés (`SA`, `SAS`, `SARL`, `SUARL`) : rien de neuf pour les EBNL. **Q-PO-1231-2** (défaut : ces
  cinq formes et `AUTRE`).
- **D-1231-3 — Résolution (D7) : `EBNL` → `SYCEBNL`, pour les deux familles.** `ReferentielComptable` gagne `SYCEBNL` ;
  `resolution-referentiel.util.ts` reste un `Record` exhaustif. Le plan est commun aux deux familles (Q2) ; les états
  diffèrent et se choisissent par `familleEbnl` (1232, 1234). Exposé, comme avant, sur `referentielComptable` du
  dossier et du portefeuille.
- **D-1231-4 — Le miroir des paquets** (`paquets-packages.miroir.ts`) liste `sycebnl@1.0` (zone `OHADA`, les 17 États,
  packagé dans `balance-service` et `bilan-service`), tel que le `meta` de l'artefact le déclare. Effet : une entrée de
  plus dans `referentielsDisponibles` des pays de l'OHADA ; aucun statut de pays ne change. La confrontation aux voisins
  (`registre-pays.coherence.spec.ts`) n'est verte qu'une fois 1230 fusionnée dans les deux voisins : **ordre des
  fusions** (1230 d'abord).
- **D-1231-5 — `familleEbnl` publiée sur `dossier.created` / `dossier.updated`**, additive et facultative (absente hors
  EBNL, jamais `null`), `schemaVersion` inchangé, lue nommément (`etatPublie`). Consommateur nommé : `bilan-service`
  (1232 / 1234 choisissent les états par famille). Publiée dès maintenant parce que `dossier-service` revient à B à la
  fusion de cette story.
- **D-1231-6 — `balance-service` : le tag `SYCEBNL`.** `REFERENTIELS_BALANCE` gagne `SYCEBNL` ; le pont (`PONT_TAG`)
  `SYCEBNL` → `sycebnl` `['1.0']` ; `referentielDuTypeEntite('EBNL')` = `SYCEBNL`. Les tables exhaustives par tag
  reçoivent leur entrée (D-1231-8).
- **D-1231-7 — Pour un EBNL, le type décide la famille et l'axe la variante.** La décision datée d'axes parle `SN` /
  `SMT` « à l'intérieur de la famille » (description de `DeciderAxesDto`). Donc : sans décision, ou décision `SN` →
  `SYCEBNL` ; décision `SMT` → **refus explicite** (`SYSTEME_COMPTABLE_INDETERMINE`, valeur `SYCEBNL-SMT` nommée) : le
  SMT des EBNL n'a pas de paquet avant STORY-1233, et le plan SYSCOHADA serait un calcul faux. Le profil du cabinet
  n'est jamais lu pour un EBNL. Le type passe devant une décision `SN`, contrairement à `MICROFINANCE` (D-507-N) : aucun
  dossier EBNL n'existe avant cette story, aucune balance déposée ne change donc de plan. **Q-PO-1231-1** (défaut : refus nommé pour `SMT`).
- **D-1231-8 — Refus nommés dans les tables par tag** (jamais une table SYSCOHADA par analogie) :
  `COMPTES_REPRISE.SYCEBNL` = `nonSource` (une EBNL ne distribue pas d'excédent et son `46` est le compte des
  bailleurs : la reprise d'ouverture n'est pas paramétrée) ; `VARIATIONS_STOCKS.SYCEBNL` = `nonApplicable` (classe 3
  propre : `31` biens liés à l'activité, `34` et `38` dons en nature). `FAMILLES_REFERENTIEL_COMPTABLE` (diagnostic)
  gagne `SYCEBNL`.
- **D-1231-9 — `bilan-service` n'est pas touché.** Ses copies de D7 et du tag (`famille-referentiel.ts`) reçoivent
  `EBNL` et `SYCEBNL` à STORY-1232, qui produit les états et lit la famille. D'ici là, `bilan-service` refuse un dossier
  EBNL en le nommant (`REFERENTIEL_DU_DOSSIER_NON_HABILITE`, famille inconnue) : un refus, pas une liasse au plan
  des entreprises.
- **D-1231-10 — Habilitation.** `balance-service` ne sert `sycebnl@1.0` qu'à une organisation qui le détient (couple
  exact, STORY-533) ; sinon `409 REFERENTIEL_NON_HABILITE` qui réclame `sycebnl@1.0`. **→ B (demande « b »)** :
  catalogue, `sycebnl@1.0` au cliché des référentiels packagés. **Geste de l'utilisateur** : dépôt de la version au
  catalogue et octroi aux cabinets qui tiennent des EBNL.

## Critères d'acceptation

1. **Création** : `POST /api/v1/dossiers` avec `typeEntite: EBNL`, `familleEbnl: ASSOCIATION`, `formeJuridique:
   ASSOCIATION` → `201`, `referentielComptable: SYCEBNL`, `familleEbnl: ASSOCIATION` ; idem `PROJET` / `PROJET`.
   `dossier.created` porte `familleEbnl`.
2. **Refus** (400, code métier) : EBNL sans famille (`FAMILLE_EBNL_REQUISE`) ; `ENTREPRISE` avec famille
   (`FAMILLE_EBNL_HORS_EBNL`) ; `ENTREPRISE` + `FONDATION`, `EBNL` + `SARL` (`FORME_JURIDIQUE_INCOMPATIBLE`), à la
   création et à `PATCH /api/v1/dossiers/{id}` (passer un EBNL en `SA` est refusé ; en `AUTRE`, accepté) ; un dossier de
   démonstration en `ASSOCIATION` est refusé. Famille hors énumération → 400.
3. **Figée** : une mise à jour qui touche `familleEbnl` lève la garde du schéma, comme `typeEntite`.
4. **Inchangé** : `ENTREPRISE` → `SYSCOHADA`, `MICROFINANCE` → `SFD-BCEAO`, `ASSURANCE` → `CIMA` ; un dossier sans
   EBNL ne porte pas `familleEbnl` (ni dans la réponse, ni dans l'événement).
5. **Miroir** : `sycebnl@1.0` listé ; la confrontation aux voisins (1230 dans `bilan-service` et `balance-service`) est
   verte ; `GET /api/v1/pays/TG` liste `sycebnl@1.0` parmi les référentiels disponibles.
6. **`balance-service`** : `depuisTag('SYCEBNL')` = `sycebnl@1.0` ; `versTag(sycebnl@1.0)` = `SYCEBNL` ;
   `resolve` charge l'artefact (empreinte) ; un dossier `EBNL` sans décision ou `SN` résout `sycebnl@1.0` pour une
   organisation habilitée, `409 REFERENTIEL_NON_HABILITE` (réclamant `sycebnl@1.0`) sinon ; `SMT` → refus nommé ; une
   balance soumise `referentiel: SYCEBNL` est validée contre le plan SYCEBNL (un `4621` passe, un compte absent du
   plan est refusé) ; reprise et inventaire refusent en nommant.

## Contrat (annoncé avant le code, journal de C « ⚠ Contrats »)

- **`dossier-service` (OpenAPI)** : `TypeEntite` gagne `EBNL` ; `FormeJuridique` gagne `ASSOCIATION`, `FONDATION`,
  `ORGANISATION_RELIGIEUSE`, `ORDRE_PROFESSIONNEL`, `PROJET` ; `ReferentielComptable` gagne `SYCEBNL` ;
  `CreerDossierDto.familleEbnl` (facultatif, requis pour `EBNL`) ; `DossierResponseDto.familleEbnl` (facultatif) ;
  trois codes `400`. **Événements** : `familleEbnl` additif sur `dossier.created` / `dossier.updated`. **→ A** : le front
  consomme `TypeEntite`, `FormeJuridique` et `ReferentielComptable` (types générés depuis `openapi.json`) : des valeurs
  de plus dans des énumérations, un `switch` exhaustif côté front ne compilera plus sans elles.
- **`balance-service` (OpenAPI)** : l'énumération des tags (`referentiel` des balances, rejets, inventaire,
  agrégation, diagnostic) gagne `SYCEBNL` ; `FamilleReferentielComptable` gagne `SYCEBNL`. Aucune route, aucun topic.
- **→ B** : demande « b » (D-1231-10) ; `dossier-service` rendu à la fusion (SHA donné).

## Preuves attendues

`dossier-service` : unitaires (résolution, cohérence forme ↔ type ↔ famille, schéma figé, état publié, miroir),
e2e (création, refus, identité, démonstration ; modèles simulés, sans Docker), confrontation aux voisins sur les
branches de 1230, `openapi.json` régénéré, lint, build. `balance-service` : suites du référentiel (registre, pont,
type d'entité, résolveur), validateur de balance, reprise et inventaire, `tsc`, lint, `openapi.json`. Sans pile
Docker : aucun module, dépendance ni Dockerfile ne change (§1.5).

## Livraison (2026-12-09)

**Code :** dossier-service #74 (`dev` `08cac23`) et balance-service #204 (`dev` `02599af`), fusionnées en Rebase and merge, **sans CI GitHub** (décision de l'utilisateur du 09/12) ; preuves locales commentées dans chaque PR. `dossier-service` (prêté par B) est rendu à B à `dev` `08cac23`. #204 était empilée sur 1230 (#203, `dev` `bd52413`) : base passée à `dev`, rebasée (SHA testé `7f59c061`), poussée `--force-with-lease`.

### Preuves

- `dossier-service` (SHA `8b2bf08c`, sur `dev` `020a8c8`) : unitaires 125 suites / 2 058 tests ; e2e 12 suites / 432 tests ; `nest build` 0 ; eslint 0 ; `openapi.json` régénéré ; `registre-pays.coherence` contre les voisins à jour sur `dev` (bilan `f0b21da`, balance `02599af`, fiscal `7195615`, `VOISINS_REQUIS=1`) : 15/15.
- `balance-service` (SHA `7f59c061`) : unitaires 6 625 verts, 5 suites en délai dépassé sous charge rejouées seules 5/5 (167 tests) ; `nest build` 0 ; avant rebase (même code) : eslint 0, openapi 8/8, e2e 42 suites / 2 575 tests (5 suites rejouées seules 5/5, 175 tests).
- Défauts appliqués : Q-PO-1231-1 (EBNL + SMT : refus nommé `SYCEBNL-SMT` jusqu'à 1233) ; Q-PO-1231-2 (cinq formes + `AUTRE`).
- Sans pile Docker (§1.5).

### Geste attendu de l'utilisateur

Déposer la version `sycebnl@1.0` au catalogue (après la demande « b » à B) et l'**octroyer** aux cabinets qui tiennent des EBNL ; faute de quoi la balance d'un dossier EBNL est refusée en `409 REFERENTIEL_NON_HABILITE`.
