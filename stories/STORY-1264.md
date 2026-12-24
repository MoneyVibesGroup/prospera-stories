# STORY-1264 : SYCEBNL, les contributions volontaires en nature (classe 9, note 1), le bénévolat valorisé au SMIG

Status: done — 2026-12-20 (fiche écrite le 2026-12-19 **avant le code**, docs #1606 ; codée par le poste 2,
`REGLES-DES-GROUPES.md` §1.11 ; intégrée par le poste 1 : bilan-service #236 → `dev` `986bc70`). Un défaut corrigé à
l'intégration : le SMIG se lit au paquet de l'**année de clôture** de l'exercice (Q-PO-1264-6, voir « Livraison (poste 1) »).

**Épic :** EPIC-285 (`epics-sycebnl-2026-12-09.md`). **Points :** 3. **Lot :** 10 (plan §5.3, n° 37). **Dépôt :**
`bilan-service` seul, module `ebnl` (D-L9-4). **Dépend de :** STORY-1232 (états des associations, note 1 en trame ;
bilan-service #221), STORY-1235 (patron du module `ebnl`, registre des donateurs ; #222), STORY-1262 (le budget et la règle
« liasse figée = lecture seule » ; bilan #231, non fusionnée : **cette story s'empile dessus**).
**Débloque :** FE-189 (onglet « Contributions en nature », qui lira ce contrat : **pas d'écran ici**), STORY-1238 (recette).
**Hors 1264 :** les écrans (FE-189) ; le gel et l'export de la liasse (1237, DONE) ; le suivi par bailleur (1263) ; un
rapprochement avec les soldes de classe 9 d'une balance importée (voir Q-PO-1264-4).

**Sources** (`prospera-stories/referentiels/`) : `sycebnl-amorce.json` (`mecanismes.contributionsVolontairesEnNature` :
« classe 9 : emplois 900 secours en nature, 901 mises à disposition gratuites de biens, 902 prestations en nature, 904
personnel bénévole ; contreparties 910 dons en nature, 911 prestations en nature, 914 bénévolat. Comptabilisées si leur
poids est significatif et si elles sont valorisables ; une pièce par contribution (date, nature, personne, mode
d'évaluation) ; ni trésorerie ni résultat ; information en note 1 » ; cas `APP20_CONTRIBUTIONS_VOLONTAIRES_EN_NATURE`,
guide d'application p. 33, application 20 : 901 / 910 pour 450 000 de fournitures, 904 / 914 pour 450 bénévoles × 18,5 h
= 8 325 heures au SMIG horaire ; le guide note que « le taux de 346 n'est pas celui du Togo » et que son total de 2 864 880
est faux (8 325 × 346 = 2 880 450)) ; `plan-comptable-sycebnl.json` (classe 9 : 90 « emplois des contributions
volontaires en nature » → 900, 901, 902, 904 ; 91 « contributions volontaires en nature » → 910, 911, 914) ;
`etats-sycebnl-associations.json` (note 1, p. 350, trame) ; `paquet-fiscal-togo-2026.json` (`cnss.assiette.smig` : 52 500
F par mois, 302,89 F l'heure, arrêté n° 3790/MFPTDS/DGT du 31/12/2022, « horaire = mensuel / 173,33 h ») ; `FE-189.md`
(contrat attendu, Q-PO-189-6, 189-7 et 189-8, tranchées par Fable le 16/12) ; fiche STORY-1262 (patron, figement).

## Pourquoi

La classe 9 du SYCEBNL enregistre ce que l'association reçoit sans argent : du bénévolat, un local prêté, une prestation
offerte, un don en nature. Elle ne touche **ni la trésorerie ni le résultat** et se lit en **note 1**. Aujourd'hui, le
paquet d'états sert la note 1 en trame vide et rien ne saisit ces contributions. La story pose la saisie (une pièce par
contribution, une méthode de valorisation), le SMIG horaire du paquet fiscal, modifiable pour le dossier, et la note 1
calculée.

## Ce qui existe (relu le 2026-12-19)

- `bilan-service` (`dev`) : le plan SYCEBNL contient 900, 901, 902, 904, 910, 911, 914 (pas de 903, 912, 913) ; **aucune
  racine de la table de passage ne commence par 9** (donc la classe 9 ne passe dans aucun poste d'état : elle ne peut
  pas toucher le résultat) ; le module `ebnl` porte le registre des donateurs (1235) et, sur `MNV-1262`, le budget.
- Le SMIG vit au **paquet fiscal** (`fiscal-service`, `GET /paquets-fiscaux/{type}/{pays}/{annee}`, rubrique
  `cnss.assiette.smig`) ; `bilan-service` ne le lit pas encore. Il lit déjà `balance-service` par un adaptateur HTTP qui
  relaie le jeton du membre (STORY-1163) : même patron.
- Les comptes 86 et 87 du plan ne portent **pas** ces contributions (HAO) ; le compte 842 « Contributions volontaires en
  nature » (classe 8) n'a pas d'usage sourcé : non utilisé, à faire relire.

## Décisions retenues par défaut (contestables)

- **D-1264-1 — Branche : empilée sur `MNV-1262`** (PR de base `MNV-1262`, « à rebaser sur `dev` après #231 »). Raisons :
  `ebnl.module.ts`, `openapi.json` et les plans C13 (`plan-d-effacement`, `plan-d-export`) sont déjà modifiés par 1262 ;
  la règle « liasse figée = lecture seule » (`BudgetService.estFige`) se réutilise. Fichiers communs touchés au plus
  petit : `ebnl.module.ts`, `config/configuration.ts` (+ spec) et `config/env.validation.ts` (adresse du fiscal-service),
  `openapi.json`, plans C13 + leurs gardes. **Aucun** des fichiers que `a-ecarts-lot9-v2` modifie (`bilan/referentiel`,
  `etats`, `jeu-etats`, `dto`) sauf `openapi.json` (régénéré).
- **D-1264-2 — Deux collections dans `ebnl`.** `ebnl_contributions_nature` (une contribution par document, modifiable
  tant que la liasse n'est pas figée) et `ebnl_parametres` (le SMIG horaire du dossier, **append-only** : une saisie
  ajoute une version, les précédentes restent, avec leur auteur et leur instant). Routes sous
  `/api/v1/dossiers/:dossierId/ebnl/…`, gardées comme le budget (jeton, `TENANT_ADMIN` ou `TENANT_USER`, accès bilan,
  portée du dossier). Un dossier qui n'est pas `EBNL` → `409 CONTRIBUTIONS_HORS_EBNL`. Les deux collections entrent aux
  plans C13 d'effacement et d'export. **Aucun droit neuf.**
- **D-1264-3 — La contribution.** `{ id, exercice, date, categorie: DON_EN_NATURE | MISE_A_DISPOSITION | PRESTATION |
  BENEVOLAT | SECOURS, contributeur, objet, methode | null, precisionMethode | null, quantite | null, unite | null,
  valeurUnitaire | null, montant | null, compteEmploi, compteRessource, piece, numeroRegistre | null, smig | null,
  statut: VALORISEE | NON_VALORISEE }` plus `creePar`, `creeLe`, `modifiePar`, `modifieLe`. Montants entiers en unités
  mineures × 100 (l'échelle des états) ; `quantite` décimale > 0 à deux décimales au plus (8 325 h).
  `GET|POST …/contributions-nature`, `PATCH|DELETE …/contributions-nature/{id}`.
  - **Comptes proposés, modifiables** (Q-PO-189-6, tranchée) : `DON_EN_NATURE` et `MISE_A_DISPOSITION` → 901 / 910 ;
    `PRESTATION` → 902 / 911 ; `BENEVOLAT` → 904 / 914 ; `SECOURS` → emploi 900, **contrepartie non proposée** (non
    sourcée : le cabinet la choisit). Le compte d'emploi doit être un compte à trois chiffres du plan commençant par `90`,
    la contrepartie un compte à trois chiffres commençant par `91` (lus du plan, jamais recopiés). Un compte hors plan ou
    de l'autre côté → `422 CONTRIBUTION_INVALIDE` (champ nommé). Une spec compare les couples par défaut au plan.
  - **Valorisée ou non.** Une contribution est `VALORISEE` si elle a une `methode`, une `piece` et un `montant` ; sinon
    `NON_VALORISEE` : elle est gardée, **hors classe 9 et hors note 1**, comptée à part (« à compléter »).
  - **Méthodes** (`methode`) : `SMIG_HORAIRE` (le bénévolat sans compétence particulière, guide p. 33), `VALEUR_DE_MARCHE`,
    `AUTRE` (alors `precisionMethode` obligatoire). Le texte officiel ne demande que « le mode d'évaluation » : la liste
    est **à valider par un expert-comptable** (Q-PO-1264-2).
  - **Montant.** Avec `quantite` et `valeurUnitaire`, `montant` = `quantite × valeurUnitaire` arrondi **au franc** (au
    multiple de 100) ; absent, il est calculé ; présent et différent → `422 CONTRIBUTION_INVALIDE` (champ `montant`).
    Sans quantité ni valeur unitaire, le montant se saisit tel quel (entier > 0).
  - **`numeroRegistre`** (don en nature seulement) : le numéro de l'écriture du registre des donateurs (« même pièce que
    le registre ») ; il doit exister dans le registre du dossier, sinon `422 CONTRIBUTION_INVALIDE`.
- **D-1264-4 — Le bénévolat au SMIG du paquet.** Avec `methode: SMIG_HORAIRE`, la valeur unitaire **est** le SMIG
  horaire en vigueur pour le dossier (surcharge du dossier, sinon paquet fiscal) ; une `valeurUnitaire` saisie avec cette
  méthode est refusée (`422`, « le SMIG se règle dans les paramètres du dossier »). La contribution **garde** la valeur
  prise, son origine (`PAQUET` ou `DOSSIER`), la version et la somme de contrôle du paquet (`smig: { valeur, origine,
  paquetVersion | null, paquetChecksum | null }`) : **rien de ce qui est enregistré n'est recalculé** quand le SMIG ou la
  surcharge change (Q-PO-189-7). À la modification, la valeur n'est reprise que si la méthode devient `SMIG_HORAIRE` dans
  ce `PATCH`.
- **D-1264-5 — La lecture du SMIG au paquet.** Un adaptateur HTTP lit `GET {fiscal}/paquets-fiscaux/entreprise/TG/{année
  de l'exercice}` **avec le jeton du membre** (patron de STORY-1163), vérifie la forme de `contenu.cnss.assiette.smig`
  (`mensuel` et `horaire` numériques, `devise: XOF`) et prend `horaire × 100` arrondi (302,89 → 30 289). Il ne recopie
  aucune valeur. Pas de paquet pour l'année, pas d'accès fiscal, service injoignable, réponse hors contrat → le SMIG du
  paquet est **indisponible** : `503 SMIG_INDISPONIBLE` seulement si une contribution `SMIG_HORAIRE` sans surcharge le
  demande ; la lecture des paramètres rend alors `valeur: null` et `texte` « à saisir pour le dossier ». Adresse :
  `FISCAL_SERVICE_URL` (`-` : aucune source), délai `FISCAL_SERVICE_DELAI_MS` (5 000).
- **D-1264-6 — La valorisation modifiable par dossier, avec auteur et date.** `GET …/ebnl/parametres?exercice=` →
  `smigHoraire: { valeur | null, mensuel | null, texte, version | null, origine: PAQUET | DOSSIER | INDISPONIBLE,
  surchargeDossier: { valeur, motif | null, version, modifiePar, modifieLe } | null }` ; `PUT …/ebnl/parametres/smig-horaire`
  `{ valeur: entier > 0 | null, motif? }` ajoute une version de surcharge (`valeur: null` revient au paquet). Le texte dit
  « SMIG horaire 302,89 F (52 500 F par mois ÷ 173,33 h, arrêté n° 3790/MFPTDS/DGT du 31/12/2022) ; base horaire à
  confirmer » (Q-PO-189-7, garder « à confirmer »). `422 SMIG_INVALIDE` (non entier, ≤ 0 ou au-delà du maximum technique
  des montants). La surcharge ne touche
  qu'**aux contributions futures** : elle n'est donc pas bloquée par une liasse figée. L'auteur (`modifiePar`, le `sub` du
  jeton) est gardé ; l'écran résout « par Prénom Nom ».
- **D-1264-7 — La note 1.** `GET …/contributions-nature?exercice=` rend `{ exercice, fige, contributions, note1 }` où
  `note1 = { statut: SERVIE | A_COMPLETER | AUCUNE_CONTRIBUTION, rendu: TABLEAU | INFORMATIONS_COMPLEMENTAIRES,
  emplois: { total, comptes: [{ compte, libelle, montant }] }, ressources: { … }, equilibre: { ok, ecart }, nonValorisees:
  n }`. Seules les contributions `VALORISEE` comptent : emplois par compte 90x, ressources par compte 91x, **totaux
  égaux** (chaque contribution est une écriture double). `SERVIE` : au moins une valorisée et aucune à compléter ;
  `A_COMPLETER` : une contribution non valorisée ; `AUCUNE_CONTRIBUTION` : aucune. `rendu` : association → `TABLEAU` ;
  projet → `INFORMATIONS_COMPLEMENTAIRES` (note 1, zone D, texte et totaux, sans tableau dédié : Q-PO-189-8, tranchée).
  La note 1 ne bloque **jamais** le gel (la classe 9 est une information).
- **D-1264-8 — Ni trésorerie ni résultat.** Le module n'écrit **aucune** écriture, ne lit **aucun** solde et ne change
  aucun état : les contributions vivent dans leur collection, la note est calculée à la lecture. La table de passage n'a
  aucune racine `9…` (garde par spec : une racine `9…` ajoutée un jour fait rougir la spec). La liasse figée n'est pas
  modifiée (`LiasseDto` ne change pas : même cycle `BilanModule` ↔ `EbnlModule` que 1262, Q-PO-1262-1) ; elle se relit à
  l'identique parce que les contributions de l'exercice sont **en lecture seule** tant qu'un jeu d'états de l'exercice
  est `VALIDE` ou `DEPOSE` (`409 CONTRIBUTIONS_FIGEES` à `POST`, `PATCH`, `DELETE`).
- **D-1264-9 — Contrat annoncé au journal de C avant la PR de code.** Six routes neuves (ci-dessus) ; deux collections ;
  refus nommés `409 CONTRIBUTIONS_HORS_EBNL`, `409 CONTRIBUTIONS_FIGEES`, `422 CONTRIBUTION_INVALIDE` (`details: [{ champ,
  code, raison }]`), `404 CONTRIBUTION_INTROUVABLE`, `422 SMIG_INVALIDE`, `503 SMIG_INDISPONIBLE`. OpenAPI typée.
- **D-1264-10 — Isolation.** Chaque filtre porte l'organisation **et** le dossier (`DossierScopedRepository`).

## Questions au PO (défauts appliqués, on avance)

- **Q-PO-1264-1 — Où lire le SMIG ?** *Défaut* : le paquet fiscal `entreprise/TG/{année de l'exercice}` du
  `fiscal-service`, avec le jeton du membre (accès fiscal requis) ; pas de paquet à cette année ⇒ indisponible, jamais
  l'année la plus récente (un SMIG d'une autre année fausserait la valorisation). Le cabinet peut toujours fixer le SMIG
  du dossier. Alternative : un artefact SMIG publié par la console (STORY-1267) lu sans droit fiscal.
- **Q-PO-1264-2 — Les méthodes de valorisation.** *Défaut* : `SMIG_HORAIRE`, `VALEUR_DE_MARCHE`, `AUTRE` + précision.
  Ni l'Acte ni le guide n'en dressent la liste : **à valider par un expert-comptable**.
- **Q-PO-1264-3 — Contrepartie d'un secours en nature.** *Défaut* (Fable, 16/12) : emploi 900, contrepartie laissée au
  cabinet, non proposée.
- **Q-PO-1264-4 — Rapprochement avec la balance.** *Défaut* : aucun. Les soldes de classe 9 d'une balance importée ne sont
  ni lus ni comparés à la saisie ; une comparaison informative pourra venir après 1263 (suffixe de bailleur).
- **Q-PO-1264-5 — Compte 842.** « Contributions volontaires en nature » (classe 8) : usage non sourcé, non utilisé ; à
  faire relire par l'expert qui valide le paquet.

## Critères d'acceptation

- **AC-1** : une contribution se saisit, se lit, se modifie, se supprime, par dossier et par organisation (un autre
  dossier ou une autre organisation ne la voit pas).
- **AC-2** : le bénévolat `SMIG_HORAIRE` prend le SMIG du paquet (302,89 F → 30 289) ; une surcharge du dossier le
  remplace pour les contributions suivantes, avec auteur et date ; rien d'enregistré n'est recalculé.
- **AC-3** : montant = quantité × valeur unitaire arrondi au franc ; refus nommés ; comptes lus du plan.
- **AC-4** : la note 1 ne compte que les contributions valorisées, emplois 90x = ressources 91x ; « à compléter » et
  « aucune contribution » dits ; projet → informations complémentaires.
- **AC-5** : la classe 9 ne passe dans aucun poste d'état (garde du référentiel) ; aucune écriture, aucun solde.
- **AC-6** : liasse figée → contributions en lecture seule (`CONTRIBUTIONS_FIGEES`), surcharge toujours possible.
- **AC-7** : SMIG du paquet indisponible → `SMIG_INDISPONIBLE` seulement pour la saisie qui en dépend.

## Preuves attendues (poste 2, sans Docker)

Lint, `tsc`, build, tests unitaires (règles pures, service, contrôleur, adaptateur SMIG), mutations rouges sur chaque
assertion ci-dessus. **À prouver sur le poste 1** : tests avec vrai MongoDB (index, isolation), lecture réelle du paquet
du `fiscal-service` sur la pile, régénération d'`openapi.json` après rebase sur `dev`.

## Livraison (poste 2)

PR de code : **bilan-service #236** (`MNV-1264`, tête `b99d5f96`, base `MNV-1262` : à rebaser sur `dev` après #231),
non fusionnée.

- **Écarts à la fiche** : `env.validation.ts` n'a pas été touché (aucune variable à valider : `FISCAL_SERVICE_URL` et
  `FISCAL_SERVICE_DELAI_MS` sont lues par `configuration.ts`) ; un refus de plus, `409 SMIG_CONCURRENT` (course perdue sur
  la version du SMIG, trois essais). Fichiers communs touchés : `ebnl.module.ts`, `config/configuration.ts`, plans C13
  (`plan-d-effacement`, `plan-d-export` et leurs gardes), `openapi.json`, compteurs des gardes de portée (45 contrôleurs
  dont 39 niches ; e2e 39 et 27).
- **Prouvé sans Docker** : eslint (prettier `endOfLine auto`), `tsc --noEmit`, `nest build`, `openapi.json` régénéré
  (`src/openapi.spec.ts` 10/10) ; 5 suites neuves, 42 tests verts (règles, service, adaptateur SMIG, contrôleur) + le spec de
  configuration ; ebnl + instance-c13 + gardes + config : 38 suites, 427 tests verts sur 428 (le rouge,
  `dossier-scope.invariant` « ApiParam », lit un décorateur en CRLF sur ce poste Windows : fichier non touché).
  Mutations rouges : SMIG ×10, surcharge ignorée, note 1 comptant les non valorisées, ressources faussées, figement ignoré,
  valeur saisie avec `SMIG_HORAIRE`, auteur de la surcharge, recalcul au changement de SMIG, organisation de l'appelant.
- **Reste au poste 1** : tests sur vrai MongoDB (index uniques de `ebnl_parametres`, isolation organisation et dossier),
  lecture réelle du paquet `entreprise/TG/{année}` du `fiscal-service` avec un jeton de membre, `docker compose up` (câblage
  de `ContributionsController`, `SourceSmig`, `APPEL_HTTP_FISCAL` dans `EbnlModule`), e2e `instance-c13` (13 objets) et de
  portée du collaborateur, `dossier-scope.invariant` rejoué en LF, `openapi.json` à régénérer après rebase.
- **Pour STORY-1263** : le suffixe de bailleur ne change rien ici ; `ContributionsService` ne lit aucun solde (Q-PO-1264-4),
  une comparaison avec les comptes 90/91 d'une balance reste à écrire après 1263.

## Livraison (poste 1, intégration du 20/12/2026)

**bilan-service #236 fusionnée** (rebase) → `dev` `986bc70` (arbre identique au SHA testé `68f5424`) ; titre sans `[poste 2]` ;
commentaire « Preuves locales (sans CI GitHub) » sur la PR. Rebase `git -c core.autocrlf=false rebase --onto origin/dev 741c189`
(`741c189` = tête de l'ancienne `MNV-1262`, vérifiée : même message, mêmes fichiers hors `openapi.json`) sur `dev` `dcbf0e5`.

- **Conflits résolus à la source** : compteurs des gardes de portée après 1239 et 1262 : `ContributionsController` est le
  **46ᵉ contrôleur, 40ᵉ niché** (`dossier-scope.invariant`) et **40 contrôleurs, 28 hors consolidation**
  (`bilan-dossier-portee-collaborateur`) ; plans C13 et `ebnl.module.ts` fusionnés sans conflit (les deux côtés) ;
  `openapi.json` pris de `dev` puis régénéré (+989 lignes, additif).
- **Lecture réelle du paquet fiscal vérifiée** : `fiscal-service` sert la version **octroyée** à l'organisation pour l'année
  (`selectionnerReference` : `fiscal-tg-entreprise@{année}.x`, unique) ; le catalogue octroie `fiscal-tg-entreprise@2026.2`
  (platform-catalog `75d10d7`, `b52244da…78dff3` = sha256 du fichier publié de balance-service `dev` `2ec517f`). 1264 ne porte
  ni version ni valeur : elle rend `version` et `checksum` de la réponse et lit `contenu.cnss.assiette.smig`.
- **Défaut corrigé à la source (même PR, `28c426e`)** : un exercice à cheval (`2025-2026`) lisait le paquet de son année
  d'**ouverture** ; `fiscal-service` rattache à un exercice le paquet de l'année de sa **clôture** (`anneeDuPaquet`,
  STORY-298). `anneeDeLExercice` prend la dernière année à quatre chiffres du libellé ; tests utilitaire et service ; mutation
  (`annees[0]`) : 2 rouges. Annoncé au « ⚠ Contrats » du journal de C avant la fusion (docs #1664). **Q-PO-1264-6** ci-dessous.
- **Preuves (SHA `68f5424`)**, Node 24, binaire Kafka natif chargé : lint 0, `tsc` 0, build 0 ; **unitaires 453/453 suites,
  16 001 verts, 6 sautés** (dont `dossier-scope.invariant` rejoué en LF : vert) ; **e2e 54/54 suites, 4 165/4 165** (dont
  `instance-c13`, treize objets, et la portée du collaborateur) ; **MongoDB réel** (`mongo:7`, sous verrou) : 8 suites, 40/40, dont
  `test/mongo/contributions-ebnl.mongo-spec.ts` 5/5 (neuf : index unique `ebnl_parametres_par_version`, course de cinq saisies du
  SMIG → versions continues, perdantes en `409 SMIG_CONCURRENT`, E11000 en base, isolation organisation et dossier, rien de
  rangé recalculé) ; **pile `grp-c-1264`** (`scripts/recette/1264/`, images de production) : vrai bilan-service + **vrai
  fiscal-service `dev` `64ee7ae`** (MongoDB authentifié, MinIO, Redis), Kafka ; le semeur dépose les paquets publiés
  `@2025.1` et `@2026.2` et range l'octroi ; **`gate-1264` 31/31** : jeton du membre relayé, 2026 → `@2026.2` à 30 289 (la valeur
  lue au fichier publié, rien d'écrit dans le scénario), 2025 → `@2025.1`, `2025-2026` → `@2026.2`, 2027 → `INDISPONIBLE`
  (jamais le plus récent), organisation sans octroi → `422 FISCAL_NOT_ENTITLED` chez fiscal → `503 SMIG_INDISPONIBLE`,
  bénévolat 800 h = 24 231 200 gardé avec version et empreinte, surcharge (auteur, append-only, rien recalculé), note 1
  équilibrée, hors EBNL, isolation, PATCH et DELETE ; `docker compose up` : Nest démarré (bilan et fiscal), 0 erreur de dépendance.
- **Défauts trouvés** : l'année du paquet (corrigée ci-dessus) ; les compteurs de la PR périmés après 1239 (corrigés) ; aucun autre.
- **Q-PO-1264-6 — Année du paquet d'un exercice à cheval.** *Défaut appliqué* : l'année de clôture, comme `fiscal-service`.
  Alternative : l'année de chaque contribution (sa date) ; à revoir si un SMIG change en cours d'exercice.
- **Reste** : STORY-1263 (bilan #237, base `dev` depuis le 20/12, ouverte) était empilée sur l'ancienne `MNV-1264` : à rebaser par
  `git rebase --onto origin/dev b99d5f9` ; compteurs attendus après 1239, 1262 et 1264 : 47/41 et 41/29. FE-189 lit la note 1
  et `smigHoraire.version` à ces routes.

## Amendement du 24/12/2026 : texte du SMIG et phrases de refus

Écrit par A pour C, à la demande de C, en écrivant l'écran FE-189. bilan-service #251 (`c-ebnl-suivi-corrections`,
**brouillon** : lot de tests déposé, résultat non connu ; vrai MongoDB et recette réelle à jouer par C). C remet la PR sur
`dev` après #250 et régénère `openapi.json`. L'écran (front #162) se fusionne après elle.

- **Texte du SMIG** : milliers et « F » séparés par une espace insécable (U+00A0), deux décimales dès qu'il y a des centimes
  (« 302,10 F », et non « 302,1 F »).
- **Refus** : les phrases disent « un montant positif, en francs », et non plus « unités mineures ». Les descriptions
  d'OpenAPI gardent le terme.
- La surcharge du SMIG par dossier ne change pas : pas de version attendue (une seule valeur, visible, avec auteur et historique).
