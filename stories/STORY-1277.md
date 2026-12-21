# STORY-1277 : L'optimisation fiscale légale — scénarios avec leur base légale, chiffrés par le moteur de calcul

Status: done (2026-12-21, ia-service #29, dev `800efcc`) — **poste 2** (règle §1.11) ; lot 10 de B, n° 22, prise en avance
(`coordination/PLAN-LOT-9-2026-12-08.md` §4.2, ligne 22 ; identifiant réservé par le plan). Sera marquée `code` (PR non
fusionnée, empilée sur la PR #10 de 1276, elle-même empilée sur la PR #5 de 1249) et intégrée par le poste 1 **après 1248**.

**Épic :** EPIC-251 (« prévoir, rédiger, expliquer » : règles N0 des capacités du cabinet) · FR-107 (l'IA ne calcule aucun
chiffre officiel), FR-112, FR-120 (« toute proposition s'explique, et la règle fait foi ») · fonction 11 de la note
(optimisation légale) · spines AD-14, AD-15 de l'assistant, AD-26 de l'IA commune.
**Dépôt :** `prospera-ia-service` (module propre `src/modules/ia/optimisation-fiscale/`, copie épinglée dans
`src/vendor/optimisation-fiscale/`).
**Points :** 8 · **Rempart :** R2 (l'IA ne cite que ce qui existe) · **Dépend de :** STORY-1246, 1247 (fusionnée), 1249 (PR #5),
1276 (PR #10, la base de cette PR). **Attendue par :** FE-052 (A, maquette validée le 16/12, paquet 2).
**Sources :** plan du lot 9 §2.1, §4.1 (fonctions 10 et 11), §4.2 ligne 22 ; `frontend-stories/FE-052.md` (ce que l'écran
attend : leviers, comparatif « sans levier / scénario », plancher, dossier de justification, ce qui ne sera jamais proposé) ;
STORY-096 et 097 (`balance-service`, moteur de scénarios et comparatif : seuls à calculer) ; STORY-1284 (« Livraison » : l'art. 101
rend l'imputation des déficits obligatoire) ; fiches 1246, 1247, 1249, 1276 (« Ce que 1277 doit savoir ») ; arbitrages du PO du
16/12 (point 1). Code relu avant la fiche : `prospera-ia-service` `MNV-1276` (`controle-fiscal/`, `capacites/fiche.ts`, `ancrage/`).

---

## Pourquoi

Un cabinet conseille : « si vous provisionnez cette créance, votre impôt baisse ». L'IA prépare les **scénarios** que la loi
permet : pour un dossier, les options que le Code général des impôts offre (provision, méthode d'amortissement, réduction pour
investissement admis, régime dérogatoire, régime mère-fille, dispense d'acomptes), chacune avec **son article, résolu dans le
corpus** (1249), ses conditions, ses risques, ses justificatifs, et l'**effet chiffré par le moteur de calcul**, jamais par
elle. Règles N0, aucun modèle de langage. Elle **propose** ; le cabinet décide ; rien n'est appliqué, rien n'est déposé. Elle dit
aussi ce qu'elle ne proposera jamais (minorer une recette, une charge fictive) et ce qui n'est pas un choix (l'imputation d'un
déficit antérieur, qui est de plein droit).

## Ce qui existait déjà (relu avant la fiche)

- 1249 : `AncrageLegal.resoudre(ref, { versionCorpus })` → `RESOLUE` (extrait) ou `NON_RESOLUE` (motif fermé). 1247 : une
  proposition de niveau `ANALYSE` sans source devient `NON_SOURCEE` (le port le fait). 1276 : le patron **règle pure + service qui
  détient l'ancrage + fiche fabriquée** ; `referentiels.ts` (chargeur épinglé, `ReferentielAltere`) et `calendrier.ts`.
- La règle d'une fiche est **pure et synchrone** (`regle(donnees)` : ni horloge, ni réseau) ; « un nombre qu'elle rend se retrouve
  dans ses entrées » (AD-26). Un appel sortant vers un service de calcul n'a donc pas sa place dans la règle : le calcul est fait
  **avant**, par l'appelant, et mis dans la demande, comme 1276 (« les montants viennent de l'appelant »).
- **Le moteur de calcul existe, avec état** : `balance-service` (096, 097) porte `ScenarioFiscal` (leviers `PROVISION`,
  `AMORTISSEMENT`, `REPORT_DEFICIT`, `REDUCTION_IMPOT`, `RETRAITEMENT`, jamais de minoration de produit : impossibilité
  structurelle) et `POST …/fiscal/scenarios/{id}/simuler` (impôt simulé, `max(MFP ; IS)`, `economieReelle` plafonnée par le minimum
  forfaitaire, `baseRetenue` `IS` | `MFP`, avertissement « optimisation inutile »). **`prospera-fiscal-service` n'a aucune route de
  simulation** : ses routes sont `paquets-fiscaux`, `echeances`, `obligations`, `depots`, etc. ; le paquet par loi de finances
  (1284) n'est qu'un service interne, sans route.
- Le corpus (`corpus-legal-tg@2025.1`, `A_VALIDER`) porte CGI art. 94, 100, 101, 102, 107, 116, 120, 143, 148, 149, 153, LPF art. 115,
  120, 130 ; il ne porte pas la loi de la zone franche.

## Contrat annoncé avant le code (« ⚠ Contrats » du journal de B, 17/12)

**Aucun contrat de plateforme, aucune route, aucun fait Kafka, aucun manifeste, aucun code neuf** (`codes-ia.json` reste v4).
La capacité est `fiscal/optimisation-fiscale@1` (famille `simulation`, origine `REGLE`, niveau `ANALYSE`, maturité `N0`,
`NON_ENGAGEANT`, `effets: []`, droit `ia:capacite:consulter`). Elle passe par le **port unique** quand 1248 l'inscrira ; rien n'est
servi avant (`capacitesServies` non touché).

- **Entrée** (`donnees`, champs déclarés : `regime`, `exercice`, `situations`, `parametresPublies`, `chiffrages`, `versionCorpus`) :
  - `regime` : `REEL_NORMAL` | `REEL_SIMPLIFIE` | `SYNTHETIQUE` ; `exercice` (année, facultatif).
  - `situations[]` (≤ 30) : `{ code, libelle?, pieces?[] }`, `code` parmi `perte_ou_charge_probable`, `immobilisations_amortissables`,
    `immobilisations_neuves`, `programme_investissement_admis`, `agrement_code_investissements`, `entreprise_franche`,
    `participations_filiales`, `acomptes_superieurs_impot`, `deficits_reportables` (lus du référentiel, pas du code) ; `pieces[]` : types
    de pièces que le dossier a déjà (pour dire celles qui manquent).
  - `parametresPublies[]` : ce que le paquet fiscal du dossier publie (`coefficients-degressifs`).
  - `chiffrages[]` (≤ 30) : **calculs fournis par l'appelant, issus du moteur** : `{ options[]` (codes d'options du scénario chiffré),
    `impotSansLevier`, `impotAvecScenario`, `economieReelle`, `baseRetenue` (`IS` | `MFP`), `origine` (code kebab du calculateur :
    `balance-service`), `avertissements?[]` `}`. Aucun nombre n'est négatif ni calculé ici.
  - `versionCorpus` (facultatif ; absent ⇒ la version courante sert et le résultat le dit, comme 1276).
- **Sortie** (`contenu`) : `versionCorpus`, `statutCorpus`, `avertissement?` ; `regime`, `exercice?` ; `scenarios[]` `{ code, libelle,
  famille, statut: "PROPOSE", choix: true, declencheur, articles[]` (`{ ref, statut: RESOLUE | NON_RESOLUE, motif?, extrait? }`), `conditions[]`,
  `risques[]`, `justificatifs[]`, `justificatifsManquants[]`, `chiffrage` `}` avec `chiffrage` = `{ statut: "CALCULE", origine, impotSansLevier,
  impotAvecScenario, economieReelle, baseRetenue, plancherAtteint?, avertissements[] }` | `{ statut: "A_VENIR", mention: "chiffrage à venir" }` |
  `{ statut: "SANS_EFFET_SUR_IMPOT", mention }` (dispense d'acomptes) ; `combinaisons[]` (un chiffrage de plusieurs options : `{ options[],
  libelle, chiffrage }`) ; `comparatif?` `{ impotSansLevier, lignes[]` (`{ scenario, impotAvecScenario, economieReelle, baseRetenue }`, classées
  par économie réelle décroissante, tri sans calcul)`, plancher? }` ; `obligations[]` `{ code, libelle, phrase, articles[] }` (jamais proposées
  comme choix) ; `interdits[]` `{ code, libelle, phrase, articles[] }` (le garde-fou : ce qui ne sera jamais proposé) ; `indisponibles[]`
  `{ code, option?, raison }` ; `sourcage`. `explication.regleAppliquee` = « Règle » + code `optimisation-fiscale`, `article` = les
  références résolues ; `sources[]` = `{ type: "corpus-legal", ref, extrait }` (articles résolus seulement) et
  `{ type: "donnee-dossier", ref: "chiffrage:<origine>" }` pour un chiffre fourni.
- **Pour A (FE-052)** : `scenarios[]` donne les leviers à montrer, chacun avec sa base légale résolue ; `chiffrage` est celui du moteur
  tel que reçu (rien à calculer à l'écran) ; `plancherAtteint` dit « au-delà, une déduction de plus ne fait rien gagner » ; `interdits[]`
  porte le garde-fou ; `A_VENIR` s'affiche « chiffrage à venir » ; le levier « amortissement dégressif » n'est pas servi tant que les
  coefficients ne sont pas publiés (`indisponibles` : `PARAMETRE_NON_PUBLIE`). Types générés depuis l'OpenAPI du **port**.

## Ce qui doit être vrai à la fin

1. **Citation résolue ou rien** : un scénario n'est produit que si au moins un de ses articles se résout dans la version figée du
   corpus ; les articles qui ne se résolvent pas sont rendus `NON_RESOLUE`, jamais comme une source ; une option sans aucun article
   résolu, ou sans article au référentiel (zone franche), n'est pas produite (`indisponibles` : `ARTICLE_NON_RESOLU`,
   `OPTION_SANS_ARTICLE`), jamais remplacée par un article voisin.
2. **Aucun chiffre calculé ici** : tout nombre de `chiffrage` et du `comparatif` se retrouve tel quel dans la demande ; sans chiffrage
   fourni, le scénario sort avec « chiffrage à venir », sans nombre. Un chiffrage invalide (négatif, non numérique, `baseRetenue` inconnue)
   est refusé (`CHIFFRAGE_INVALIDE`), jamais corrigé.
3. **Une obligation n'est pas un choix** : l'imputation des déficits (art. 101, « déduit ») et le minimum forfaitaire (art. 120) sont
   rappelés dans `obligations[]` ; un chiffrage reçu pour un code d'obligation est ignoré (`OPTION_OBLIGATOIRE`).
4. **Le plancher se dit** : quand le moteur annonce `baseRetenue: MFP`, le scénario porte `plancherAtteint` et sa phrase ; l'IA ne
   décide pas elle-même du plancher.
5. **Le garde-fou s'affiche** : minoration de recettes et charge fictive (LPF art. 120, 130) sont rappelées dans `interdits[]` quand leurs
   articles se résolvent ; aucun scénario n'en porte la nature (le référentiel n'en a pas ; un test le vérifie).
6. **Régime** : `SYNTHETIQUE` ⇒ aucun scénario (`REGIME_SANS_LEVIER`, la taxe se calcule sur le chiffre d'affaires) ; régime absent ⇒
   aucun scénario (`REGIME_A_PRECISER`) ; inconnu n'est pas faux.
7. **Rien n'est appliqué** : `effets: []`, aucun client HTTP, Kafka ni dépôt dans le module ; la sortie est une proposition que le cabinet
   accepte, modifie ou rejette (décideur `HUMAIN`) ; si le cabinet retient une option, il saisit le retraitement réel (STORY-091), geste
   tracé hors de ce service.
8. **`NON_SOURCEE` tenu par le port** : sans aucun article résolu, la proposition n'a pas de source et le port la refuse (1247).
   Aucun article, aucune option ni aucune phrase d'obligation n'est écrit en dur : tout vient du référentiel épinglé.

## Décisions retenues par défaut (contestables)

- **D-1277-1** — **Module propre, fiche fabriquée** : `src/modules/ia/optimisation-fiscale/` (règles pures, service, fiche, module) ;
  `ficheOptimisationFiscale(service)` rend la fiche que 1248 inscrira. `capacites/**`, `capacitesServies` et le module `controle-fiscal`
  ne sont pas touchés ; `ia.module.ts` ne reçoit que l'import de `ModuleOptimisationFiscale`. Les utilitaires de lecture sont refaits
  petits dans le module (copier le patron, pas le code).
- **D-1277-2** — **Le catalogue d'options est un fichier daté** : `referentiels/options-optimisation-fiscale-togo.json` (de
  `prospera-stories`, amorce « à valider par un fiscaliste »), copié à l'octet dans `src/vendor/optimisation-fiscale/` avec `ORIGINE.json`
  (sha256 des octets et empreinte du contenu, vérifiées au démarrage : `REFERENTIEL_ALTERE`, échec fermé). Ni option, ni article, ni
  condition n'est écrit dans le code.
- **D-1277-3** — **Famille `simulation`** (énumération du contrat, annexe A.1) : le scénario est un « et si » ; `recommandation` aurait
  suggéré que l'IA choisit, ce qu'elle ne fait pas.
- **D-1277-4** — **Le calcul est fait avant, par le moteur, et fourni** : la règle de fiche est pure et synchrone (AD-26), le calcul
  vit dans `balance-service` (096 : `simuler`). L'appelant (la passerelle de l'écran) simule d'abord, puis met `economieReelle`,
  `impotSansLevier`, `impotAvecScenario`, `baseRetenue` dans la demande. L'IA ne recalcule pas, ne corrige pas, ne déduit pas
  `economieReelle` d'une soustraction. Sans chiffrage : « chiffrage à venir ». **Route manquante** : aucune route de simulation sans état
  (leviers dans la requête, rien de stocké) n'existe chez `fiscal` ni chez `balance` ; demande → C (journal de B).
- **D-1277-5** — **Un scénario n'est produit que sourcé** : les articles de l'option sont résolus à chaque appel ; au moins un résolu ⇒
  le scénario sort, avec ses articles non résolus marqués `NON_RESOLUE` ; aucun résolu ⇒ pas de scénario, une ligne `indisponibles`.
- **D-1277-6** — **Obligatoire ≠ option** (STORY-1284, art. 101 : « déduit ») : `obligations[]`, et les chiffrages qui les visent sont
  écartés ; FE-117 (« garder le déficit ») n'a pas de base dans le texte : jamais proposé.
- **D-1277-7** — **Régime** : seuls `REEL_NORMAL` et `REEL_SIMPLIFIE` ouvrent des scénarios (096, FE-052 : « au réel seulement ») ;
  `SYNTHETIQUE` ⇒ `REGIME_SANS_LEVIER` ; absent ⇒ `REGIME_A_PRECISER`.
- **D-1277-8** — **Plancher** : `plancherAtteint` reprend `baseRetenue === 'MFP'` du moteur ; la phrase est « au-delà, une déduction de
  plus ne fait rien gagner » sans chiffre propre ; le minimum forfaitaire (art. 120) est rappelé en `obligations[]` avec son article.
- **D-1277-9** — **Paramètre non publié** : une option qui exige un paramètre du paquet (`coefficients-degressifs`) et que
  `parametresPublies` ne porte pas n'est pas proposée (`PARAMETRE_NON_PUBLIE`), et l'écran le dit (D-052-1). Le premier chiffre n'est
  jamais inventé.
- **D-1277-10** — **Rien n'est appliqué** : `statut: "PROPOSE"`, `effets: []`, aucune route d'application ; l'effet d'une option sans
  effet sur l'impôt (dispense d'acomptes : trésorerie) est dit `SANS_EFFET_SUR_IMPOT`.
- **D-1277-11** — **Comparatif** : construit seulement de chiffrages qui s'accordent sur `impotSansLevier` ; sinon aucun comparatif et
  `CHIFFRAGES_DISCORDANTS` ; les lignes sont triées par économie réelle décroissante (un tri n'est pas un calcul).
- **D-1277-12** — **Confiance** : 1 si rien n'est `indisponible`, 0,7 sinon ; « chiffrage à venir » n'est pas une indisponibilité
  (c'est l'état normal tant que l'appelant ne chiffre pas) ; la règle est déterministe.
- **D-1277-13** — **Combinaisons** : un chiffrage de plusieurs options (« provision et étagères ») sort en `combinaisons[]` seulement si
  chacune de ses options est un scénario produit ; sinon `COMBINAISON_NON_SOURCEE` (jamais un chiffre sur un levier sans article).
- **D-1277-14** — **Pas de route** : l'écran passe par le port, comme toute capacité (D-1249-9).

## Questions au PO (avec leur défaut)

- **Q-PO-1277-1** — Qui valide le catalogue d'options (amorce) avant qu'un cabinet le présente à un client ? **Défaut** : un fiscaliste
  (repères « à valider », D-193-3) ; le référentiel reste une amorce (Q-PO-1249-1).
- **Q-PO-1277-2** — La zone franche (loi propre, hors corpus) : proposée quand le corpus la portera ? **Défaut** : oui, par ajout de
  ses articles au référentiel ; d'ici là elle sort en `OPTION_SANS_ARTICLE` (comme `ABSENT_DU_CORPUS` de 1284).
- **Q-PO-1277-3** — L'imputation des déficits est-elle bien de plein droit (art. 101) et jamais un choix ? **Défaut** : oui
  (STORY-1284) ; rappelée en `obligations[]`.
- **Q-PO-1277-4** — L'amortissement dégressif attend-il les coefficients du paquet (D-052-1) ? **Défaut** : oui, non proposé tant que
  `parametresPublies` ne porte pas `coefficients-degressifs`.
- **Q-PO-1277-5** — Qui expose la simulation sans état dont l'IA a besoin ? **Défaut** : l'appelant utilise `simuler` de
  `balance-service` (096) sur un scénario brouillon ; une route sans état serait un plus (→ C, journal de B).

## Demandes

- **→ C** : aucune route de simulation sans état chez `fiscal` (ni chez `balance`) : `POST …/simulation` (leviers `{ type, montant,
  codeRetraitement }` → impôt sans levier, impôt simulé, économie réelle, `baseRetenue`, sans rien stocker) permettrait à l'appelant de
  chiffrer sans créer de scénario brouillon. **Défaut** : l'appelant crée un brouillon 096 et lit `simuler` ; sinon « chiffrage à venir ».
- **→ B (1248)** : inscrire `ficheOptimisationFiscale(service)` au catalogue du pack cabinet (secteur `fiscal`, code `optimisation-fiscale`,
  majeure 1, droit `ia:capacite:consulter`, **état publié** requis par la garde `IA_NOT_ENTITLED`) ; le service s'obtient par injection
  (`ServiceOptimisationFiscale`, `ModuleOptimisationFiscale`) ; la fiche se construit au montage.
- **→ B (1247, contrat)** : rien. `sources[]` porte `type: "corpus-legal"` et `type: "donnee-dossier"` (codes kebab, déjà admis).
- **→ A (FE-052)** : voir « Pour A » ci-dessus.

## Rempart : R2

Aucune option, aucun article, aucune condition sans entrée datée au référentiel épinglé et article existant dans une version nommée du
corpus ; aucun chiffre qui ne vienne du moteur ; le refus est porté par le domaine, pas par l'écran.

## Hors périmètre

L'écran (FE-052, A) ; l'export CSV et le dossier de justification PDF (097, `balance-service`) ; le calcul de l'impôt et de l'économie
(moteur 091/092/096) ; la création des scénarios brouillons ; l'application d'un scénario (volontairement absente : le retraitement réel se
saisit via 091) ; la lecture d'une pièce justificative ; les optimisations internationales (prix de transfert, art. 104-106) ; la route et le
catalogue (1248).

## Fusion après 1248, #5 et #10

La PR de code est **empilée sur la PR #10** (base `MNV-1276`), en `code`, **non fusionnée** : à rebaser sur `dev` après #5 et #10,
elles-mêmes après 1248 (garde `IA_NOT_ENTITLED`, arbitrage du PO du 16/12 point 1). Le module est inerte tant que le catalogue ne
l'inscrit pas.

## Livraison (poste 2, 17/12)

- **PR** : prospera-ia-service **#11** (`MNV-1277`, tête `a829693`, base **`MNV-1276`**, empilée sur #10 puis #5, **non fusionnée**).
  Fiche, catalogue et annonce : stories #1527.
- **Prouvé sans Docker** : tsc 0, eslint 0, build (référentiel dans `dist/`), jest complet 426 verts / 69 sautés (dont 44 de 1277) ;
  **mutations 14/14 tuées** (scénario sans article résolu, économie recalculée hors moteur, obligation chiffrée comme option, scénario
  « appliqué », plancher décidé localement, source non résolue, régime synthétique, dégressif sans coefficients, option sans article,
  classement, garde-fou omis, rappels sans scénario, chiffrages divergents, montant négatif) ; un 15e mutant (garde redondante des
  sources) était équivalent : la garde a été retirée ; la capacité passe par le port (proposition conforme au contrat, `NON_SOURCEE`
  sans scénario sourcé).
- **Reste à prouver sur le poste 1** : `docker compose up` (câblage de `ModuleOptimisationFiscale`), `test/mongo`, `test/pile`, suites
  Kafka (Node 24), inscription au catalogue de 1248 (`ficheOptimisationFiscale(service)`), rebase sur `dev` après #5 et #10.
- **Demande → C** : route de simulation sans état (leviers → impôt, économie réelle, `baseRetenue`) absente de `fiscal` et de `balance` ;
  d'ici là l'appelant simule un brouillon 096 et recopie le résultat dans `chiffrages[]`.
- **→ A (FE-052)** : lire `scenarios[]` (base légale résolue, conditions, risques, justificatifs manquants, `chiffrage`), `comparatif`,
  `combinaisons[]`, `obligations[]`, `interdits[]`, `indisponibles[]` (`PARAMETRE_NON_PUBLIE` pour le dégressif, `OPTION_SANS_ARTICLE`
  pour la zone franche) ; la phrase du plancher est servie (`phrasePlancher`) ; « chiffrage à venir » tant que l'appelant ne chiffre pas.

## Intégration par le poste 1 (2026-12-21)

- **PR** : ia-service #29 (dev `800efcc`), qui remplace la PR #11 du poste 2 (rebasée, commit d'origine gardé).
- **Inscription** : `fiscal/optimisation-fiscale@1` au montage et au pack cabinet, module `declarations`, **`BIENTOT` jusqu'à la clause C11** de ce module ; portée `DOSSIER` (contrats-ia-v7).
- **Preuves** (sans CI GitHub ; une seule passe pour toute la pile, sommet `3f30cd8`) : étage `verification` vert (779 réussis, 76 sautés), contrat HTTP 30/30 contre les deux profils, MongoDB et décision Kafka de bout en bout 74 réussis (0 échec) ; ia-service #35 (dev `204646f`) passe aussi `PILE_KAFKA` à l'étape du contrat dans `ci.yml`.
