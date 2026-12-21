# STORY-1248 — Le catalogue des capacités, les trois niveaux, le pack cabinet, les lignes « bientôt » (Copilot)

**Groupe B, lot 9, n° 5** du plan `coordination/PLAN-LOT-9-2026-12-08.md` §4.2 — EPIC-248 et EPIC-261, 8 points.
Spine de l'IA commune : AD-7 (catalogue), AD-8 (trois niveaux), AD-11 (garde de l'état publié, droits), AD-28 (pack),
AD-47 (identité) ; moteur AD-24 (état publié). Fiche écrite le 2026-12-16, après relecture du code (`origin/dev` de
`prospera-ia-service` `90b6f5b`, `prospera-plateforme` `4bd87ba`, `contrats-ia-v4`).

**Dépôts :** `prospera-plateforme` (`contrats/ia/`, `contrats-ia-v5`), `prospera-ia-service`. Aucun manifeste ne change
(le manifeste `ia` déclare déjà `IA_NOT_ENTITLED`, `ia:capacite:consulter` et `/ia/capacites`) : rien à recopier au
catalogue de la plateforme.

## Ce qui existait déjà

- La fiche de capacité (`capacites/fiche.ts`), le chargeur des garde-fous (1247), le port unique (1246) qui refuse
  `CAPACITE_NON_DECLAREE` quand le service n'a pas la fiche. Les capacités servies sont celles d'`index.ts` : les deux
  capacités d'essai, seulement si `IA_CAPACITE_ESSAI=ACTIVE`. Celles de D (`comptabilite/imputation@1`,
  `comptabilite/lettrage@1`, PR ia-service #4 et #7) y entrent sous la même condition : « déclarées mais fermées ».
- La table des codes a déjà `IA_NOT_ENTITLED`, `ASSISTANT_NOT_ENTITLED`, `AUTOMATISATIONS_NOT_ENTITLED`, `NON_INSTALLE`
  et `CAPACITE_BIENTOT`. **Aucune garde ne lit l'état publié** (D-1245-1, D-1246-4 : renvoyée ici).
- La file « à valider » filtre par **droit** (`droitRequis` ∈ `perms`), **pas par dossier** : FE-181 AC-6 n'est pas tenu.
- Les manifestes déclarent leurs capacités (clause C11, `ia.capacites`) : `comptabilite` déclare les deux de D.

## Critères d'acceptation

- **AC-1 — Garde de l'état publié (bloquant, arbitrage du PO du 16/12, point 1).** Toute route métier des modules `ia`,
  `assistant` et `automatisations` passe une garde GLOBALE qui lit l'état publié du module pour l'organisation du jeton
  (projection locale de `etat-publie.changed.<espace>@1`, garde partagée `garde-etat-publie-v1` copiée à l'octet),
  sans appel réseau. Organisation sans état reçu, état fermé ou matrice inconnue ⇒ `403 IA_NOT_ENTITLED` (resp.
  `ASSISTANT_…`, `AUTOMATISATIONS_…`) ; abonnement expiré ⇒ lecture ouverte, demande refusée `403 ABONNEMENT_EXPIRE`.
  La garde passe AVANT tout contrôleur : aucune capacité ne se calcule pour une organisation sans droit à l'IA. La
  route `sante` (route d'instance, appelée par le moteur) n'est pas gardée (D-1245-1). Une route qui ne dit pas son
  module est une faute de programmation (refusée, et un test parcourt tous les contrôleurs).
- **AC-2 — Le catalogue de l'organisation** : `GET /api/v1/ia/{organisationId}/capacites` (droit
  `ia:capacite:consulter`) rend les lignes de l'organisation : capacités **déclarées par une fiche** du service ∩
  **lignes d'un pack chargé** ∩ **module consommateur en service** pour elle (AD-7 : un module absent retire ses
  capacités). Chaque ligne : identité `secteur/code@majeure`, libellé, statut (`EN_SERVICE`), module, pack, version,
  **niveau servi** (`N0` ; `N1`, `N2` jamais servis avant leur évaluation), origine, niveau, catégorie d'effet, appel,
  date de mise en service. Les lignes `BIENTOT`, `PLUS_TARD`, `EXCLU` du pack figurent avec leur seul libellé et statut
  dès que le pack s'applique à l'organisation (un de ses modules en service).
- **AC-3 — Le port lit le catalogue.** Une capacité `BIENTOT`, `PLUS_TARD` ou `EXCLU` rend `200 { etat:
  'CAPACITE_BIENTOT' }`, jamais un appel réel (EPIC-261). Une capacité dont le module consommateur n'est pas en service
  rend `200 { etat: 'NON_INSTALLE' }`. Une demande dont le `module` ne déclare pas la capacité (ligne du pack) est
  refusée `CAPACITE_NON_DECLAREE` (croisement C11, D-1246-3). Les capacités d'essai restent hors pack (D-1248-5).
- **AC-4 — Le pack cabinet** : `contrats/ia/packs/cabinet.pack.json`, version `2026.1`, `ACTIF`, schéma fermé
  `contrats/ia/pack.schema.json` (aucune chaîne interprétée) : vocabulaire rattaché au noyau neutre, modules du
  logiciel, lignes de capacités. En service : `comptabilite/imputation@1`, `comptabilite/lettrage@1` (D). Bientôt :
  `assistant/copilot@1` (Copilot, hors 1.0, plan §4.3). Le service vérifie ses packs au démarrage (un pack hors schéma
  fait échouer le démarrage) ; un test croise chaque ligne en service avec la clause C11 du manifeste de son module.
- **AC-5 — « Rien à proposer » (demande de D, 1279).** Une règle N0 peut rendre `rienAProposer(motif)` : le port rend
  `200 { etat: 'RIEN_A_PROPOSER', motif }` (catégorie ETAT, `codes-ia.json` v5) ; rien n'est stocké, publié ni mis en
  file ; aucun modèle n'est appelé. Ce n'est pas une erreur : le consommateur passe à la source suivante.
- **AC-6 — Filtre de la file « à valider » (arbitrage du PO, point 4 ; FE-181 AC-6).** La demande peut porter
  `dossierId` ; la proposition le garde. Un `TENANT_ADMIN` voit toute la file de son organisation ; tout autre porteur
  ne voit une proposition liée à un dossier que s'il en est le **responsable** ou un **contributeur**, jamais « Mon
  cabinet » (règle de `dossier-service`, STORY-353 et 683) ; hors portée, la lecture d'une proposition rend `404`.
  L'affectation vient d'une projection locale de `dossier.created` et `dossier.updated` (seuls les champs
  d'affectation sont gardés) : aucun appel à `dossier-service` sur le chemin de lecture. Affectation inconnue ⇒ fermé.
- **AC-7** — La route `sante` liste les capacités en service pour l'organisation (`OK`).
- **AC-8** — Les deux profils rendent les mêmes réponses (suite de contrat, en processus et par HTTP).

## Décisions retenues par défaut (contestables)

- **D-1248-1** — La garde de l'état publié est **globale** (3e maillon : `Jwt → Organisation → Module`) et chaque
  contrôleur dit son module (`@ModuleDeLaRoute('ia')`) ou qu'il est une route d'instance (`@RouteDInstance()`) ; rien à
  oublier (patron de D-958-3). Une seule projection pour les trois modules et pour les modules consommateurs
  (collection `etats_publies`, clé `(organisationId, module)`, `(epoque, numero)` décide : patron de STORY-937).
- **D-1248-2** — `ABONNEMENT_EXPIRE` (403, REFUS) entre dans `codes-ia.json` v5 : la garde partagée peut le rendre
  (`LECTURE_SEULE`) et la table d'AD-51 doit tout dire. La demande d'une proposition est une écriture (`POST`).
- **D-1248-3** — Le catalogue est **dérivé à la lecture** (fiches ∩ packs ∩ état publié), sans collection : pas de
  second écrivain. La collection `selection` d'AD-9 (niveau servi par organisation, compare-and-set) vient avec le
  premier niveau au-dessus de N0 (1274) : d'ici là, le niveau servi est la maturité de la fiche, `N0` partout.
- **D-1248-4** — Le pack 1.0 porte vocabulaire, modules, lignes de capacités et statuts ; les **règles N0 restent dans
  les fiches** (stratégies typées du service, données dans le code) : leur passage en données de pack (AD-8) est
  nommé pour plus tard. Un pack ne retire aucun garde-fou : il n'a aucun champ pour le faire.
  Arbitrage du PO (17/12) : CONFIRME pour la 1.0, PROVISOIRE : aucune valeur réglementaire ni seuil modifiable dans une fiche (ils viennent du module consommateur) ; passage en données de pack = story de B à nommer au lot 11.
- **D-1248-5** — Les capacités d'essai (`essai/*`, seulement sous `IA_CAPACITE_ESSAI=ACTIVE`) restent hors pack et hors
  croisement C11 : elles servent toute organisation qui passe la garde, et figurent au catalogue sans pack ni module.
  Arbitrage du PO (17/12) : CONFIRME, avec refus de montage hors développement et recette (fiche 1269) ; un client ne voit jamais une ligne essai/*.
- **D-1248-6** — La forme « rien à proposer » est un **état** (`RIEN_A_PROPOSER`, 200), pas une proposition vide
  (elle encombrerait la file et le registre) ni `INDISPONIBLE` (qui dit une panne). La règle rend
  `{ rienAProposer: motif }` (`fiche.ts`, type élargi, compatible). Rien n'est inscrit au registre : aucune proposition
  n'est née ; la règle est pure, un rejeu redonne le même état.
  Arbitrage du PO (17/12) : CONFIRME pour une règle N0 ; fiche 1274 : dès qu'un modèle sert la capacité, cet état fait une ligne INVOCATION.
- **D-1248-7** — Une proposition **sans** `dossierId` (objet d'organisation, ou consommateur qui ne le passe pas) est
  visible par droit seulement, comme avant. Le filtre ne vaut donc que si le consommateur passe `dossierId` : **→ D**
  (1279, 1280) le passe ; « → A » : FE-181 lit la file filtrée.
  Arbitrage du PO (17/12) : CHANGE : la fiche de capacité déclare sa portée, DOSSIER ou ORGANISATION ; portée DOSSIER sans dossierId : 422 ; portée ORGANISATION visible seulement par qui voit tout le portefeuille (CAB_ASSOCIE) ; correctif de 1248 (contrats ia et ia-service), avant la gate e2e de FE-181.
- **D-1248-8** — Le pack s'applique à une organisation quand un de ses modules y est en service ; les lignes
  « bientôt » s'affichent alors (le bouton « bientôt » de A), sans appel réel.
  Arbitrage du PO (17/12) : CONFIRME, libellé PROVISOIRE « Bientôt » seul, sans date ni promesse (A le vérifie sur le bouton).
- **D-1248-10** (correctif, 21/12) — « Qui voit tout le portefeuille » = `TENANT_ADMIN`, le rôle de l'associé (`auth-service` : `TENANT_ADMIN` ↔
  `CAB_ASSOCIE`), déjà la règle de portée totale de `dossier-service`. En portée ORGANISATION, la demande elle-même est refusée aux autres
  (`404`) : un rejeu rendrait sinon la proposition stockée. Un `dossierId` y est refusé (`422 ENTREE_NON_DECLAREE`).
- **D-1248-9** — Identité du Copilot : `assistant/copilot@1` (le module porteur est le secteur, comme
  `comptabilite/imputation@1`).

## Ouvrir une capacité de D une fois la garde en place

La garde ferme désormais toute organisation sans droit à l'IA, et le catalogue ferme toute capacité qui n'a pas de
ligne de pack ou dont le module n'est pas en service. Une capacité métier n'a donc plus besoin de l'essai pour rester
fermée : `capacites/index.ts` sépare `CAPACITES_METIER` (toujours servies) et `CAPACITES_ESSAI` (sous
`IA_CAPACITE_ESSAI=ACTIVE` seulement).

- **`comptabilite/imputation@1`** (ia-service #8, fusionnée avant 1248, `dev` `d2d2021`) : ouverte ici, dans
  `CAPACITES_METIER`, à la demande de la session mère.
- **`comptabilite/lettrage@1`** (ia-service #12 de D, fusionnée avant 1248, `dev` `893c464`) : ouverte ici aussi, dans
  `CAPACITES_METIER`, au rebase de #14.

Le pack cabinet déclare déjà les deux capacités `EN_SERVICE` (module `comptabilite`). Pour qu'une organisation soit
servie, il faut encore trois choses : `ia` et `comptabilite` en service dans son état publié, le droit de la fiche dans
le jeton, et `module: 'comptabilite'` dans la demande. Le consommateur passe `dossierId` (D-1248-7) et lit l'état
`RIEN_A_PROPOSER` comme « source suivante ». Pour une règle qui n'a rien à proposer, D peut remplacer le « contenu vide,
confiance 0 » de D-1279-10 par `rienAProposer(motif)`.

## Nommé pour plus tard

- Les règles N0 en données de pack (AD-8) ; la signature des packs (AD-28, famille `ci`) et leur linter ; les packs
  distributeur, microfinance et assurance ; la collection `selection` (AD-9) et `ia.capacite.changed@1`.
- Les fiches de l'horizon d'EPIC-261 (Risque, Pulse, …) et le contrôle FR-129 à la publication du catalogue.
- Les lignes en service des capacités de B (1249 → 1254) : chaque story ajoute la sienne au pack cabinet.
- `ia:capacite:consulter` dans le jeton des rôles du cabinet (demande de D, auth-service) : voir le journal.

## Livraison (2026-12-17)

- **PR** : plateforme #63 (dev `19eb8b1`, étiquette `contrats-ia-v5`) ; ia-service #14 (dev `458feda`) ; fiche et annonce :
  stories #1538.
- **Preuves** (sans CI GitHub) : plateforme 990/990 ; ia-service lint, typecheck et build 0, jest 381/381 (74 sautés) ;
  mutation 18/19 (survivant équivalent : version égale d'une affectation) ; passe Docker exclusive : `verification` 367/367, contrat par HTTP 29/29, `test/mongo` + `test/pile`
  72/72.
- **Capacités de D servies** : imputation (1279) et lettrage (1280), ouvertes par la garde et le pack cabinet.
- **Harnais de test** : `kid` de test = empreinte de la clé (piège du JWKS en cache contre la pile).

## Correctif de portée (2026-12-21, arbitrage du PO du 17/12, point 12)

- **PR** : plateforme #65 (dev `ebf5f8f`, `contrats-ia-v7`) ; ia-service #26 (dev `c994433`) ; annonce : stories #1682.
- Chaque fiche déclare `portee` ; `DOSSIER_REQUIS` (422, `codes-ia.json` v6) sans `dossierId` ; une proposition sans dossier n'est plus visible
  par droit seul ; `portee` servie au catalogue. `imputation@1` et `lettrage@1` : `DOSSIER` (`comptabilite-service` envoie déjà `dossierId`).
- **Preuves** : mutation 9/9 ; passe commune (sommet `3f30cd8`) : étage `verification` vert (779 réussis, 76 sautés), contrat HTTP 30/30 contre les deux profils, MongoDB et décision Kafka de bout en bout 74 réussis (0 échec) ; ia-service #35 (dev `204646f`) passe aussi `PILE_KAFKA` à l'étape du contrat dans `ci.yml`.
