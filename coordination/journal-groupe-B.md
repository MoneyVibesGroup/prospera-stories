# Journal du groupe B

> Écrit par le groupe B seulement. Lot 1 : `PLAN-4-SESSIONS-2026-11-14.md` §4 (le moteur). **Lot 2 :
> `PLAN-4-SESSIONS-LOT-2-2026-11-16.md` §3** (le socle partout, le kit des cibles, l'installation, l'essai).

## État

- 🖥 **poste 2** (02/01) : STORY-1478, première partie, **codée** (balance #247). À relire par B : D-1478-7 (droit), D-1478-8 (paiement semblable), D-1478-9 (`ARTICULATION_TVA`).
- 🖥 **poste 2** (02/01) : STORY-1478, première partie, en cours dans `balance-service`, selon votre relecture du 31/12.
- 🖥 **poste 2** (01/01) : STORY-1437, G1 à G5 sont corrigés (comptabilité #104). À relire par B : D-1437-20, la tenue d'un exercice supprimé est marquée, pas effacée. Au déploiement : topic
  `dossier.exercice.supprime`, et `migrate:exercice-des-declarations` une fois dans `fiscal`.
- 🖥 **poste 2** (01/01) : STORY-1437, fait neuf `dossier.exercice.supprime` v1 (dossier #94) : topic à créer. G1 à G5 de la comptabilité sont lus, à corriger par le poste 2.
- 🖥 **poste 2** (01/01) : STORY-1437 codée. À relire par B : une écriture validée ne bouge jamais (D-1437-12) et la tenue mise à jour sur place (D-1437-13). Au déploiement :
  `dossier-service:<jeton>` dans `JETONS_DE_SERVICE` des cinq services, groupes `document-exercice` et `comptabilite-dates-des-exercices` (détail dans la fiche).
- 🖥 **poste 2** (31/12) : STORY-1437, fait neuf `dossier.exercice.dates-corrigees` v1 (PR dossier #93). Topic à créer ; `SERVICES_DES_EXERCICES` et
  `JETON_DES_EXERCICES` à prévoir au déploiement ; jamais `AUCUN` là où d'autres services gardent des exercices.
- 🖥 **poste 2** (30/12, accord de l'utilisateur) : STORY-1418 — **code** : PR plateforme #111, à intégrer par le poste 1, puis
  étiquette `index-absents-v1`. La pose dans les services reste à chaque groupe.
  **STORY-1470 codée le 31/12** (comptabilité #99, balance #242) : à relire par B.
  **STORY-1469 codée le 31/12** (comptabilité #100, balance #243) : à relire par B, dont les réponses sont codées ; D-1469-5 (`nonPassee` reste sur l'écriture validée) à lire d'abord.
  D-1470-1 est adaptée dans #242 et #99.
  **STORY-1440 codée le 31/12** (bilan #277) : à B, appeler `npm run preteurs:verifier` à la fabrication d'une version (AC-14 ; variables dans la fiche). La CI n'a pas été touchée.
- ✅ STORY-1272 — **done** (23/12) : intégrée par le poste 1, ia **#44** (remplace #25, dev `7aa2e7b`), après « at » (ia **#37**) ; détail dans « Lot 10 ».
  → A : FE-190 lit `contenu.phrases[]` (type, texte, `sources[]`), `redaction.texte` et `mentions[]` (« Ce que l'écran lit » de la fiche). → C : `missions` reçoit la reformulation comme proposition, jamais appliquée seule.
- ✅ STORY-1271 — **done** (21/12) : intégrée par le poste 1, ia #36 (dev `98d666e`, remplace #24, fermée), plateforme #67 (dev `0927753`, `contrats-ia-v9`, pack cabinet 2026.4, ligne `piece/lecture@1` BIENTOT, module `comptabilite`) ; détail : `stories/STORY-1271.md`.
  → D : STORY-1207 et FE-172 « assistant » lisent `contenu.champs[]` et `RIEN_A_PROPOSER` + motif (« Ce que 1207 doit savoir ») ; `dossierId` obligatoire (portée `DOSSIER`) ; `CAPACITE_BIENTOT` jusqu'à la clause C11 de `comptabilite`.
- ✅ STORY-1253 — **done** (21/12) : intégrée par le poste 1, ia #34 (dev `e7d2dbc`) ; détail : `stories/STORY-1253.md`.
  → A : FE-182 (onglet « Impact d'une mesure ») lit `contenu.mesure`, `synthese`, `dossiers[]`, `courrier.phrases[]` (forme dans « ⚠ Contrats » du 19/12) ; sans mesure, « Aucune mesure publiée ». → 1272 : la forme du courrier (`phrases[]` avec `sources[]`, `redaction`, `A_RELIRE`) est celle d'un brouillon sourcé.
- ✅ STORY-1252 — **done** (21/12) : intégrée par le poste 1, ia #33 (dev `36699a3`) ; détail : `stories/STORY-1252.md`.
  → A : FE-182 (onglets Trésorerie et Dossiers fragiles) lit `contenu.dossiers[]` (`prevision.semaines[]`, `plusBas`, `sousZero`, `verdict`, `raisons[]` avec leur règle, `motif.phrase` pour « sans prévision » / « hors champ ») et `contenu.fragiles[]` (forme dans « ⚠ Contrats » du 19/12). → 1273 : variable `treso` = `verdict`, absente pour `NON_EVALUE`. → 1253 : `ServiceTresorerie.prevoirDossier` avant / après une mesure.
- ✅ STORY-1250 — **done** (21/12) : intégrée par le poste 1, ia #32 (dev `0e61638`) ; détail : `stories/STORY-1250.md`.
  → A : FE-181 et FE-046 lisent `contenu.cible`, `provenance.phrase`, `ecart.phrase` (forme dans « ⚠ Contrats » du 19/12).
  Réservée par le poste 2 (règle §1.11, décision de l'utilisateur du 19/12) : **aucune session du poste 1 ne la
  prend**. Elle reviendra marquée `code` (PR non fusionnée). Suivi : `coordination/journal-poste-2.md`.
- ✅ STORY-1251 — **done** (21/12) : intégrée par le poste 1, ia #31 (dev `16730b5`) ; détail : `stories/STORY-1251.md`.
  → A : FE-181 lit `contenu.constats[]` (gravité, pourquoi, constat, action, source) et l'état `RIEN_A_PROPOSER` + motif `AUCUN_ECART` (forme dans « ⚠ Contrats » du 19/12).
- ✅ STORY-1273 — **done** (24/12) : intégrée par le poste 1, ia **#45** (remplace #38 et #19, dev `8b12b24`) ; détail dans « Lot 10 ».
  → A : FE-182 (onglet « Score de santé ») lit `contenu.note`, `contenu.variables[]` (points, raison, source, `NON_EVALUEE` + motif) et l'état `RIEN_A_PROPOSER` + `motif` pour un dossier sans score (forme dans « ⚠ Contrats » du 18/12).
- ✅ STORY-1254 — **done** (21/12) : intégrée par le poste 1, ia #30 (dev `f47296f`) ; détail : `stories/STORY-1254.md`.
  → A : FE-182 peut lire `contenu.phrases[]` (texte, `sources[]`) et `contenu.redaction.mention` (forme dans « ⚠ Contrats » du 17/12) une fois la PR intégrée ; `LIASSE_NON_VALIDEE` ⇒ variante « liasse non validée ».
  Réservée par le poste 2 (règle §1.11 de `REGLES-DES-GROUPES.md`) : **aucune session du poste 1 ne la prend**. Elle
  reviendra marquée `code` (PR non fusionnée) pour intégration ici. Suivi : `coordination/journal-poste-2.md`.
- ↪ **Reprises par le poste 2 (décision de l'utilisateur du 19/12)** : STORY-1250, 1251, 1252 et 1253 (B n'a pas commencé,
  le lot 9 finit le 19/12) ; avec 1271 et 1272 (lot 10). Voir les lignes 🖥 ci-dessus.
- ⏩ **Consigne de l'utilisateur (17/12, `REGLES-DES-GROUPES.md` §1.11 point 7)** : à la fin de **chaque** story,
  intégrer **une** PR `code` du poste 2 (la première prête de la file du groupe dans « File d'intégration » de
  `coordination/journal-poste-2.md`), puis la cocher dans cette file.
- ✅ STORY-1276 — **done** (21/12) : intégrée par le poste 1, ia #28 (dev `eac061e`) ; détail : `stories/STORY-1276.md`.
  → A : FE-193 peut lire `contenu.controle.delaiReponseJours`, `echeances[]`, `points[]`, `constats[]` (forme dans « ⚠ Contrats » du 17/12) une fois la PR intégrée ; maquette « avis » : 16/06 → 22/06 fait 6 jours, la règle dit « non respecté ».
- ✅ STORY-1277 — **done** (21/12) : intégrée par le poste 1, ia #29 (dev `800efcc`) ; détail : `stories/STORY-1277.md`.
  → A : FE-052 peut lire `contenu.scenarios[]`, `comparatif`, `combinaisons[]`, `obligations[]`, `interdits[]`, `indisponibles[]` (forme dans « ⚠ Contrats » du 17/12) une fois la PR intégrée.
  → C : route de simulation sans état absente (`fiscal`, `balance`) ; défaut : l'appelant passe par `simuler` (096), sinon « chiffrage à venir ».
- ✅ STORY-1249 — **done** (21/12) : intégrée par le poste 1, ia #27 (dev `a1b5cce`) ; détail : `stories/STORY-1249.md`.
- ✅ STORY-1278 — **done** (21/12) : intégrée par le poste 1, auth **#80** (remplace #77, dev `0f0d90a`) ; détail dans « Lot 10 ».
  Prise par le poste 2 (règle §1.11 de `REGLES-DES-GROUPES.md`), PR non fusionnée. Suivi : `coordination/journal-poste-2.md`.
  → A (22/12) : FE-115 débloquée par `PATCH /users/{id}` qui rend `roleMetier` (auth dev `0f0d90a`) ; types à régénérer depuis le cliché `openapi.json` d'auth.
### Lot 9 (ouvert le 2026-12-15)

- **Avancement** (une ligne par story livrée : « n — STORY-<n> (date) — faite » : PR, SHA, preuves, verrou, décisions, demandes) :
  - **1 — STORY-1245 (15/12) — faite** :
    - PR : plateforme **#59** (dev `efb2a3f`, `contrats-ia-v1`) ; ia-service **#1** (dev `0b6ca30`) ; fiche et annonce :
      stories #1445.
    - Preuves locales en Node 24 :
      - lint, typecheck et build OK ;
      - 119/119 et 971/971 ;
      - mutation 15/15 et 4/4.
    - Verrou : pris de 20:11 à 20:47 et rendu. Le job `profils` (Docker) n'a **pas été joué** : `kafka-ia` est resté
      unhealthy sur un poste saturé (voir « Pièges »). **À rejouer avec 1246.**
    - Décisions : D-1245-1 → 8.
    - Demande reçue, non servie pendant la story : C (1267) demande à B le droit `referentiel-social:publier` dans
      auth et le relais du BFF admin-panel.
  - **2 — STORY-1246 (16/12) — faite** :
    - PR : plateforme **#60** (dev `287ff86`, `contrats-ia-v2`) ; ia-service **#2** (dev `def6b1d`) ; annonce et fiche :
      stories #1454 ; clôture : stories #1462.
    - Preuves locales en Node 24 : plateforme 977/977 ; ia-service jest 178/178 hors Docker (35 sautés), contrat 23/23, tsc, lint et build 0 ;
      mutation 19/19.
    - Docker (verrou 23:35 → 00:06, 02:09 → 02:35, 02:52 → 03:21 ; rendu) : pile saine, kafka-ia sain (délais KRaft relevés),
      **reprise de 1245 prouvée** (`/health` des deux profils, contrat par HTTP 15/15, `ia-local` sans port publié) ;
      **non prouvés** : `test/mongo` (DepotMongo) et `test/pile` (décision par Kafka), image `verification` non construite puis poste à court de mémoire (voir « Pièges ») ; à rejouer en tête de 1268.
    - Décisions : D-1246-1 → 15.
    - Demandes : → D (capacité et `decidee`), → A (file « à valider » servie). La demande de C (1267) est déjà servie
      (auth #75, admin-panel #55).
  - **3 — STORY-1268 (16/12) — faite** :
    - PR : plateforme **#61** (dev `057c4b8`, `contrats-ia-v3`) ; ia-service **#3** (dev `a7bad9f`) ; fiche et annonce :
      stories #1466 ; clôture : branche `docs-1268-fin`.
    - Preuves locales en Node 24 : 980/980, typecheck 0 ; jest 216/216 hors Docker (51 sautés), passerelle 36/36, tsc,
      lint et build 0 ; mutation 18/19 (le survivant, une condition redondante du repli, simplifié) et 5/5 sur le schéma.
    - Verrou : pris de 14:02 à 14:22, rendu. **Non prouvés**, à rejouer à une heure creuse : `test/mongo` et `test/pile`
      (reprise de 1246, et la passerelle sur MongoDB réel), contrat par HTTP, Ollama `qwen2.5:3b` (image `verification`
      non construite en 900 s, 0 Go libre ; voir « Pièges »).
    - Décisions : D-1268-1 → 11.
    - Demandes : → A (afficher `contenu.redaction.mention`). Reçues et non servies ici : C (1235 `registre-donateurs:signer`,
      1236 `jours-feries:publier`), D (1279 → 1281, dossier `capacites/`).
  - **4 — STORY-1247 (16/12) — faite** :
    - PR : plateforme **#62** (dev `4bd87ba`, `contrats-ia-v4`) ; ia-service **#6** (dev `90b6f5b`) ; fiche et annonce :
      stories #1496 ; clôture : branche `docs-1247-fin`.
    - Preuves : plateforme 985/985, typecheck 0 ; ia-service, étage `verification` 298/298, jest ciblé sur l'hôte
      228/228, tsc et lint 0 ; mutation 16/16.
    - **Passe Docker exclusive** (consigne de l'utilisateur ; A, C et D hors Docker ; verrou de 21:58 à 22:18, puis de
      22:21 à 22:22) : image `verification` construite en 126 s ; pile saine, `ia-local` sans port publié ; contrat par
      HTTP 23/23 ; `test/mongo` 65/65 ; `test/pile` Kafka 1/1 ; Ollama `qwen2.5:3b` 3/3.
      **Dette Docker de 1245, 1246 et 1268 payée.**
    - Décisions : D-1247-1 → 9. Au PO : D-1247-3, 4, 6, 7.
    - Demandes : → A (types, état `NON_SOURCEE`) ; → D (rebase, `objets-interdits.json` pour 1281).
      Le poste 2 a une PR ouverte dans `prospera-ia-service` (#5, `MNV-1249`) : à rebaser sur `90b6f5b`.
  - **5 — STORY-1248 (17/12) — faite** :
    - PR : plateforme **#63** (dev `19eb8b1`, `contrats-ia-v5`) ; ia-service **#14** (dev `458feda`, rebasée sur `893c464`
      après les #8 et #12 de D) ; fiche et annonce : stories #1538 ; clôture : branche `docs-1248-fin`.
    - Preuves : plateforme 990/990, typecheck 0 ; ia-service en Node 24 : lint, typecheck et build 0, jest 381/381
      (74 sautés hors pile) ; mutation 18/19 (survivant équivalent : version égale d'une affectation).
    - **Passe Docker exclusive** (feu vert de la session mère ; A, C et D hors Docker ; verrou de 02:51 à 02:56, puis de
      02:57 à 02:59, rendu ; `down -v`) : image `verification` 367/367 ; pile saine ; contrat par HTTP 29/29 ;
      `test/mongo` + `test/pile` 71/72 puis 72/72 sur une pile neuve (401 du JWKS en cache, voir « Pièges », corrigé à
      la source dans #14).
    - Décisions : D-1248-1 → 9. Au PO : D-1248-3, 4, 5, 6, 7, 8.
    - AC du PO tenus : garde `IA_NOT_ENTITLED` (point 1) ; file « à valider » limitée aux dossiers du collaborateur
      (point 4) ; forme « rien à proposer » de D (`RIEN_A_PROPOSER`, D-1248-6).
    - Capacités de D : `comptabilite/imputation@1` et `comptabilite/lettrage@1` dans `CAPACITES_METIER`, ouvertes par la
      garde et le pack cabinet (plus par l'essai).
    - Demandes : → D, → A (voir « Demandes »). Poste 2 : ia-service #5, #10 et #11 ouvertes, non touchées.
    - **Pause du groupe après cinq stories (D-L9B-2).**
  - **6 à 11 — STORY-1249, 1250, 1251, 1252, 1253, 1254 (21/12) — faites, avec 1276 et 1277 (lot 10) : le lot 9 de B est fini.**
    - Correctif de 1248 (portée d'une capacité) d'abord : plateforme **#65** (`contrats-ia-v7`), ia-service **#26** (dev `c994433`) ; D-1248-10.
    - Pack cabinet 2026.3 : plateforme **#66** (dev `c83f7c5`, `contrats-ia-v8`).
    - PR ia-service, dans l'ordre de fusion : 1249 : #27, `a1b5cce` ; 1276 : #28, `eac061e` ; 1277 : #29, `800efcc` ; 1254 : #30, `f47296f` ; 1251 : #31, `16730b5` ; 1250 : #32, `0e61638` ; 1252 : #33, `36699a3` ; 1253 : #34, `e7d2dbc`.
    - Preuves (une passe Docker exclusive pour toute la pile, sommet `3f30cd8`) : étage `verification` vert (779 réussis, 76 sautés), contrat HTTP 30/30 contre les deux profils, MongoDB et décision Kafka de bout en bout 74 réussis (0 échec) ; ia-service #35 (dev `204646f`) passe aussi `PILE_KAFKA` à l'étape du contrat dans `ci.yml`.
    - Les capacités neuves sont servies par le port mais annoncées `BIENTOT` : elles s'allument avec la clause C11 de leur module.
    - Demandes : → C : clause C11 et appel de la capacité pour `declarations` (1276, 1277), `bilan` (1254), `balance` (1250, 1251). → A :
      FE-181, FE-182, FE-052, FE-193 lisent `CAPACITE_BIENTOT` d'ici là ; Trésorerie et Impact d'une mesure sont réservés à l'associé.
    - Restent du poste 2, au lot 10 : auth #77 (1278), ia #19 (1273), #24 (1271), #25 (1272) ; chez D : ia #16 (1281), #18 (1282).
- **Arbitrages du PO du 16/12 (Fable, consigne de l'utilisateur)** : 26 points rendus, texte dans
  `coordination/arbitrages-po-groupe-B-2026-12-16.md` (16 points techniques écartés : D-1245-2, 3, 5, 6, 7, 8 ; D-1246-1,
  2, 3, 10, 11, 12 ; D-1113-2 ; D-955-2 ; ADR 938).
  - 1 — D-1245-1 et D-1246-4 : CONFIRME, sous condition (garde `IA_NOT_ENTITLED` en AC bloquant de 1248).
  - 2 — D-1245-4 : CONFIRME.
  - 3 — D-1246-5 : CONFIRME, ajout à 1269 (refuser `ACTIVE` hors développement et recette).
  - 4 — D-1246-6 : CONFIRME, deux ajouts (`ia:registre:lire` ; file limitée aux dossiers du collaborateur).
  - 5 — D-1246-7 : CONFIRME, sous condition (chiffrement par champ en AC bloquant dès la première donnée personnelle).
  - 6 — D-1246-8 et 9 : CONFIRME, valeurs PROVISOIRES ; CHANGE des noms (canoniques de `prd.md`, le reste en alias).
  - 7 — D-1246-13 : CONFIRME. 8 — D-1246-14 : CONFIRME, sous condition (aucune `ANALYSE` avant 1247). 9 — D-1246-15 : CONFIRME.
  - 10 — Q-B-L8-6 : CONFIRME, close. 11 — Q-B-L8-5 : CONFIRME, PROVISOIRE (validation juridique). 12 — Q-B-L8-4 : CHANGE
    (story au lot 10, défaut d'ici là, PROVISOIRE). 13 — Q-B-L8-3 : PROVISOIRE maintenu. 14 — Q-B-L8-2 : PROVISOIRE, geste de
    l'utilisateur. 15 — Q-B-L8-1 : close. 16 — D-1131-5 : CONFIRME, close. 17 — D-1137-3 : CONFIRME la voie (a).
  - 18 — D-1128-11 : geste de l'utilisateur, PROVISOIRE. 19 — D-1103-1 : CONFIRME, close. 20 — D-960-10 : CONFIRME.
    21 — D-960-12 : CONFIRME. 22 — D-973-2, 5, 6 : CONFIRME. 23 — D-974-8 : CONFIRME jusqu'au rejeu du dossier d'installation.
  - 24 — passation d'auth « sans rôle métier » : CHANGE, c'est STORY-1278 (lot 10, n° 12). 25 — réglages GitHub : geste de
    l'utilisateur, PROVISOIRE. 26 — D-1142-8 : CHANGE, ligne « → C » (16/12) dans « Demandes » ; **annulé le 17/12**, le texte (p. 1049, p. 265) contredit le changement : 2393 reste en `AL`, 687 hors du plan.
  - **Arbitrages du PO du 17/12 (Fable, second lot)** : 15 points, texte dans `coordination/arbitrages-po-groupe-B-2026-12-17.md`
    (écartés comme techniques : D-1248-3 ; D-ak-2 sur le fond).
    - 1 — D-1247-3 : CONFIRME ; pour une affirmation légale, mention « réponse non sourcée », jamais le texte (aussi 1249 et 1272).
    - 2 — D-1247-4 : CONFIRME, PROVISOIRE (champ du pack du pays et revue juridique, lot 11).
    - 3 — D-1247-6 : CHANGE ; santé implicite ⇒ repli sur le gabarit (SANTE_IMPLICITE, REFUS_PASSERELLE, mention « Rédigé sans modèle de langage »), 422 gardé pour un champ classé santé.
    - 4 — D-1247-7 : CONFIRME avec gabarit ; sans gabarit (Copilot) 422 CHIFFRE_NON_SOURCE. Annexe B : à l'utilisateur.
    - 5 — D-1268-1 : CONFIRME ; AD-24 à amender par l'utilisateur. 6 — D-1268-2 : CONFIRME ; modèle par capacité en AC de 1271.
    - 7 — D-1268-4 : CONFIRME pour le lot 9 ; TEXTE_LIBRE hors instance seulement sur déclaration explicite (AC de 1270, images en 1271).
    - 8 — D-1268-7 : CONFIRME. 9 — D-1248-4 : CONFIRME, PROVISOIRE (règles N0 en données de pack, lot 11).
    - 10 — D-1248-5 : CONFIRME, refus de montage hors développement et recette (1269). 11 — D-1248-6 : CONFIRME ; ligne INVOCATION dès qu'un modèle sert la capacité (1274).
    - 12 — D-1248-7 : CHANGE ; portée DOSSIER (422 sans dossierId) ou ORGANISATION (CAB_ASSOCIE seul) ; correctif de 1248.
    - 13 — D-1248-8 : CONFIRME, libellé « Bientôt » seul, PROVISOIRE. 14 — D-ak-2 : CONFIRME pour le lot 9 ; story de B au lot 10.
    - 15 — D-am-k : CONFIRME (`CAB_ASSOCIE` et `CAB_COLLABORATEUR` ; archiviste, `DIST_DG`, `DIST_ADMIN` rien pour l'instant).
  - **À reprendre par les stories à venir** (lecture obligatoire des sous-sessions) :
    - **1248** : garde `IA_NOT_ENTITLED` en AC bloquant, aucune capacité métier ne fusionne avant elle (point 1) ; filtre de la
      file « à valider » aux dossiers du collaborateur (FE-181 AC-6), si le code ne le fait pas, à livrer avant la gate e2e de
      FE-181 (point 4).
    - **1247** : aucune capacité de famille `ANALYSE` n'est servie avant elle (point 8).
    - **1269** : refuser `IA_CAPACITE_ESSAI=ACTIVE` hors développement et recette (point 3) ; protection du registre par rôle
      MongoDB (point 5).
    - **Première capacité qui porte une donnée personnelle** : chiffrement par champ et clé par organisation en AC bloquant
      (point 5).
    - **`ia:registre:lire`** : associé du cabinet et DG du distributeur, pas `DIST_ADMIN` (point 4). Constat du 16/12 : le droit
      est déclaré dans `manifestes/ia.manifest.ts` (commentaire « AUD, RM ») et exigé par `prospera-ia-service` (origin/dev,
      `lecture.service.ts`) ; `auth-service` (origin/dev) et `prospera-plateforme` ne le donnent encore à aucun rôle, `DIST_ADMIN`
      compris. Il reste à l'attribuer à l'associé et au DG.
      ✅ **FAIT le 16/12 (demande « ak »)** : auth #76 (dev `58094a9`), `ia:registre:lire` à `CAB_ASSOCIE` et `DIST_DG`, pas
      `DIST_ADMIN`, dans `perms[]`.
    - **Lot 10** : une story « période payée d'un module désinstallé » au catalogue (point 12, Q-B-L8-4), à nommer au placement,
      sans identifiant réservé ici. Le point 24 est déjà STORY-1278.
    - **Arbitrages du 17/12 :**
      - ✅ **FAIT le 21/12** (ia #26) — **Correctif de 1248, en tête de la reprise** : portée DOSSIER ou ORGANISATION dans la fiche de capacité, 422 sans
        dossierId, portée ORGANISATION réservée à CAB_ASSOCIE (point 12) ; avant la gate e2e de FE-181.
      - **1272** : santé implicite ⇒ repli sur le gabarit (point 3), 422 CHIFFRE_NON_SOURCE pour une capacité sans gabarit
        (point 4), mention « réponse non sourcée » (point 1). **1249** : la même mention « réponse non sourcée » (point 1).
      - **1270** : TEXTE_LIBRE hors instance seulement sur déclaration explicite (point 7).
      - **1271** : modèle par capacité et images de pièces (points 6 et 7).
      - **1274** : RIEN_A_PROPOSER fait une ligne INVOCATION quand un modèle sert la capacité (point 11).
      - **1269** : refus de montage de l'essai hors développement et recette (point 10).
      - **Lot 10** : story « borne du jeton : regrouper par famille ou lire /moi/droits » (point 14).
      - **Lot 11** : règles N0 en données de pack (point 9).
      - **A** : libellé « Bientôt » seul (point 13).
- **D-L9B-1 — lancement et ordre** : lancé par l'utilisateur le 15/12 ; session de groupe `moneyvibes-apps-ef`. Ordre = plan
  `PLAN-LOT-9-2026-12-08.md` §4.2 n° 1 → 11 : **1245, 1246, 1268, 1247, 1248, 1249, 1250, 1251, 1252, 1253, 1254** (≈ 100 pts).
  La demande « a » de C (SYCEBNL dans la comptabilité) est déjà servie (comptabilité #61, 10/12). Lot 10 : n° 12 → 22.
  Pas d'entrée de tracker à créer : les plages 1245 → 1256 et 1262 → 1283 sont déjà réservées.
- **D-L9B-2 — pauses (consigne de l'utilisateur, 15/12)** : la session de groupe s'arrête après chaque série de **cinq stories
  livrées** et attend son feu vert ; première pause après 1248.
- **D-L9B-3 — `prospera-ia-service`** : `MoneyVibesGroup/prospera-ia-service` n'existe pas sur GitHub au 15/12 ; création demandée à
  l'utilisateur (geste réservé). 1245 commence en dépôt local (`C:/Users/USER/Documents/MoneyVibes_Apps/prospera-ia-service`,
  `main` puis `dev`) et pousse dès que le dépôt existe.
- **D-L9B-4 — dépôts tenus au lot 9** : voir « Dépôts tenus » (paragraphe « Lot 9 »).
- **D-L9B-5 — `balance-service` et `bilan-service` passent en entier à C** (plan §5.1, « B → C au 09/12 ») ; passation écrite le
  15/12 dans « Passations » ; les demandes de A du 11/12 et du 28/11 sur balance sont relayées à C (« Demandes », ligne « → C (15/12, relais de A) »).
- **Lot 8** : fini le 10/12 (36/36), détail dans les archives (`journal-groupe-B-archives.md`, sections « Lot 8 »).

### Lot 10 (ouvert le 2026-12-21)

- 12 — STORY-1278 (21/12) — faite : intégration de auth #77 du poste 2 → auth **#80** (dev `0f0d90a`, deux commits : le code d'origine `a663c17` et les correctifs de tests `0f0d90a`), #77 fermée.
  - Preuves : lint, tsc, build 0 ; users+rbac+admin+openapi 545/545 ; passe Docker exclusive (verrou 23:33 → 23:57) : étage `verification` jest 1730/1731 (timeout bcrypt sous charge, vert seul) et `test:e2e` 290/292 ; compose racine : auth sain sur vrai MongoDB, `GET /users` rend `roleMetier`. Non joué : `PATCH` sur base réelle (l'invitation attend notification-service).
  - Décisions : D-1278-7 deux tests périmés sur dev corrigés dans la PR (`perms[]` du cabinet après les demandes ak/IA ; mock de `TenantRolesService` dans `users-self-service`). Pas de recopie de `permission.enum` ni de borne (inchangés).
  - Demandes : → A : FE-115, types à régénérer depuis le cliché d'auth (pas de copie dans le front). Piège : `npm ci --ignore-scripts` laisse bcrypt sans binaire ; `npm rebuild bcrypt` suffit pour les tests locaux ; worktree Windows : `core.autocrlf=false` en config de worktree avant le lint.
- 15 — STORY-1271 (21/12) — faite : intégration de ia #24 du poste 2 → ia **#36** (dev `98d666e`, commit d'origine gardé `b2239a6`), plateforme **#67** (dev `0927753`, étiquette `contrats-ia-v9`, pack cabinet 2026.4), annonce docs #1690.
  - Preuves (passe Docker exclusive, verrou 23:12 → 23:23 puis 23:27 → 23:30) : étage `verification` 830 réussis / 76 sautés / 0 échec ; deux profils sains ; contrat HTTP 33/33 ; `test/mongo` + `test/pile` 74 / 0 échec ; plateforme 990/990.
  - Décisions : D-1271-13 portée `DOSSIER` ; D-1271-14 vrai modèle de vision tenté (`moondream`, Ollama 0.5.7, CPU) : HTTP 500 après 105 s ⇒ `MODELE_INDISPONIBLE` nommé, la lecture réelle reste une preuve à faire ; D-1271-15 le délai du port (10 s) est trop court pour un modèle de vision sur processeur.
  - Demandes : → D (1207, délai), → C (clause C11 de `comptabilite`).
- 16 — STORY-1272 (23/12) — faite, avec la demande « at » de C dans la même passe : ia **#37** (« at », dev `b2c2379`) puis ia **#44** (remplace #25, dev `7aa2e7b`, commit d'origine du poste 2 gardé), #25 fermée ; plateforme **#69** (`contrats-ia-v11`) et **#70** (dev `5f99e06`, `contrats-ia-v12`, pack 2026.7) ; catalogue **#156** (dev `9a78748`, `missions` 0.11.0).
  - Preuves : passe Docker groupée « at » + 1272 du 23/12, verrou pris à 14:36, pile descendue à 15:25, sur `9c2e1e3` (arbre identique à dev `7aa2e7b`) : étage `verification` (Node 24, Kafka natif) lint, tsc et build 0, jest 900 réussis / 80 sautés / 0 échec ; deux profils sains, aucun port publié en local ; contrat HTTP 33/33 ; `test/mongo` + `test/pile` 76 réussis / 0 échec. Mutations 16/16 tuées. Vrai modèle (`qwen2.5:3b`, mécanique seulement) : 5/5 en 294 s (Ollama 0.5.7, processeur) ; le courrier est écrit par le modèle (`LANGAGE`), la reformulation de clause revient au gabarit (`REPONSE_INVALIDE`).
  - Décisions : D-1272-13 portée `DOSSIER` ; D-1272-14 crochet `verifier` ⇒ `REPONSE_INVALIDE` ; D-1272-15 santé implicite ⇒ gabarit `SANTE_IMPLICITE`, pour toute capacité de langage ; D-1272-16 vrai corpus légal ; D-1272-17 module `missions` ; D-1272-18 modèle plus petit mais réel.
  - Demandes : → A (FE-190) : `motifRepli` peut valoir `SANTE_IMPLICITE`, afficher `mention` ; `module: "missions"`, `dossierId` obligatoire.
- 17 — STORY-1273 (24/12) — faite : ia **#45** (remplace #38 et #19, dev `8b12b24`) ; plateforme **#71** (`contrats-ia-v13`) et **#72** (`contrats-ia-v14`, pack 2026.9, `dossier/sante@1` EN_SERVICE) ; catalogue **#157** (`comptabilite` 0.29.0).
  - Preuves (SHA `e5a3a0e`) : image `verification` 993 réussis, 0 échec ; pile en ligne et locale saine, `/health` lu en entier (Mongo et Kafka « up »), aucun port publié en local ; contrat HTTP 35/35 sur les deux profils ; vrai Mongo et vrai Kafka 76 réussis, 0 échec, 5 sautés (suites du modèle de langage, sans objet ici).
  - Décisions : D-1273-4 confirmée (module `comptabilite`), D-1273-12 (portée `DOSSIER`), D-1273-13 (finalité `sante-dossier`).
  - Demandes : clause C11 servie par C (stories #1707). **Pas de livraison à un cabinet avant ia #42** (contrôle `dossier.id` = `dossierId`, arbitrage 17).
- 18 — STORY-1255 (22/12) — **code prouvé sans Docker, passe Docker en file** : plateforme **#75** (dev `6f3124e`, `contrats-agent-v1.15`), centrale **#20** (dev `04ad63d`) et apprentissage **#3** (dev `a49f581`) fusionnées ; en brouillon, agent **#19** (`c952bf5`, sur #18), dossier **#79** (`a62f827`), recette **#46** (`db4be83`).
  - Preuves : plateforme 1023/1023, centrale 224/224 (mutants 10/10), apprentissage 17/17, agent 401/401 (mutants 48/48), recette 228/228 aux aides ; dossier : 438/438 en e2e, lint et `tsc` 0, 11 mutants sur 12 tués par un test (le 12e est équivalent). jest 2069/2070 : 6 suites sur 126 rouges, parce que le binaire natif Kafka est bloqué sur le poste ; elles passent avec une doublure.
  - **Jamais exécuté** : la recette `ia-cabinet` et sa surcouche, les images de l'agent et du dossier, Karapace, la mesure p95, un agrégat sur de vraies valeurs. Aucun produit ne dépose encore un accord : tout dossier se lit `NON_DONNE`.
  - Décisions : D-1255-1 → 9 (fiche). Au PO : -2 (dirigeant de l'entreprise seul), -4 (détail gardé sur l'instance), -5 (texte `PROVISOIRE` = rien ne sort), -7 (seuils), -8 (rien ne sort sur site).
  - Demandes : → A (FE-183), réponse à la demande du 22/12 : 1, forme annoncée servie par la PR du dossier, types à régénérer à sa fusion, D-1255-2 inchangée ; 2, demander l'accord : **à placer**, aucune route ; 3, `completude` et `codeNaema` : **ouverte**, hors de 1255. → C : route interne des valeurs, non pressante (« ⚠ Contrats »).

- Hors numéro — reports des arbitrages du PO du 22/12 (`coordination/arbitrages-po-groupe-B-2026-12-22.md`, 40 points, aucun CHANGE) : plateforme **#76** (dev `15d95f3`, `contrats-ia-v17`, pack 2026.10, fusionnée) ; ia **#42** (`8e6ca41`, brouillon empilé sur #40, **passe Docker en file**). #37 porte le pack 2026.5, où `piece/lecture@1` est `EN_SERVICE` : la pile ne se livre pas sans #42.
  - Faits : points 1 (ligne `BIENTOT`), 2 (→ D), 12, 17 (contrôle au port, pour toute capacité de portée `DOSSIER` ; `balance/controle-explique@1` avait la même faille par `rapport.dossierId`), 33 (phrase au contrat), 37. Le paragraphe D-1272-18 (point 11) attend la reprise de 1272.
  - Preuves sans Docker (Node 24) : plateforme 1023/1023 ; ia `751bb44` : lint, tsc et build 0, jest 1043 réussis, 84 sautés, 0 échec ; mutations 20/20 tuées. Portée à la demande, `8e6ca41` : lint, tsc et build 0, jest 1056 réussis, 97 sautés, 0 échec ; mutations 20/20 tuées. **Jamais exécuté** : contrat HTTP, MongoDB et pile de l'ia sur ces commits.
  - Restent : le test et le manifeste de D-au-6 (comptabilité #74, point 33) ; à la passe Docker, les points 30 et 34.
  - Vu à la relecture, **fait dans #42, plus au lot 11** : `demander` applique la règle de la lecture (`porteeDeLecture`) à toute capacité de portée `DOSSIER` ; un rejeu sous un autre `dossierId` est refusé ; `remplace` ne vise qu'une proposition du même dossier, d'un droit que l'appelant porte (il liait et révélait celles d'un autre dossier).
  - Appelants que la règle refuse, **non exemptés, à trancher** : STORY-1282 (D, ia #18, non fusionnée) demande avec l'identité `systeme`, sans rôle ni affectation ; les essais `ia-reelle*.socle-spec.ts` de comptabilité demandent en collaborateur sans publier `dossier.created`.

- Hors numéro — reports des arbitrages du PO du 23/12 (`coordination/arbitrages-po-groupe-B-2026-12-23.md`, 15 points : 1255, FE-166, 1282 et 1310 ; 11 confirmés, 4 changés).
  - Point 10 (CHANGE) : codé dans auth **#83** avant sa fusion (contrat du 23/12). Point 7 : `coordination/procedure-support-second-facteur-2026-12-23.md` (pièce du dossier KYC : PROVISOIRE, au juriste). Point 2 : écart écrit dans AD-13 de la spine du moteur ; la sauvegarde du registre de l'instance se vérifie à la passe Docker de 1255.
  - Point 8, ajout **avancé du lot 11 à #83** : un e-mail aux autres `PLATFORM_ADMIN` à chaque `MEMBER_SECOND_FACTOR_RESET` (auth, et un modèle demandé à D). La validation par un second opérateur se rouvre dès trois opérateurs.
  - Réservé à l'utilisateur : publier le texte `VALIDE` de l'accord (point 3, après l'avis écrit du juriste) ; contribution des cabinets sur site (point 5, recommandation : non en 1.0).

- **STORY-1317** (5 pts, demande de D) — 🔄 **contrat écrit, code en cours** (23/12) : le modèle d'IA prêt avant le premier appel ; ia, branche `MNV-modele-pret` empilée sur `MNV-ia-v18` ; `contrats-ia-v19`.
- **STORY-1316** (3 pts, née de STORY-1310) — 🔄 **contrat écrit, code en cours** (23/12) : le support de la plateforme change le dirigeant d'un cabinet ; auth, branche `MNV-1316-dirigeant-b` empilée sur #85. À livrer avant l'ouverture de l'écran de l'autorité. La procédure (`procedure-support-second-facteur-2026-12-23.md`) porte une proposition de preuves, à trancher.
- **STORY-1310** (3 pts, née de D-ak-2 et de la demande de D pour 1281) — 🔄 **code prêt, en file Docker de B** (23/12) : auth **#85** (brouillon, `MNV-1281-droits-b` `d88979f`, empilée sur #83). Onze droits `automatisations:*`, le droit du dirigeant, la borne à 62 et sa mesure au démarrage, les liens des e-mails de compte (D-d168-3). Preuves et reste à faire : `stories/STORY-1310.md`.
  - Points au PO : (1) un cabinet sans dirigeant enregistré ni fondateur connu n'a personne pour fixer l'autorité, même avec un associé unique ; (2) un dirigeant ramené à collaborateur perd ce droit.
  - Après la fusion d'ia #41 (B) : l'exception LECTURE_SEULE de `garde-du-module.ts`.

- Hors du plan — STORY-1312 (23/12), prioritaire : la limite de débit compte par utilisateur. Référence **faite** : dossier **#81** (dev `bb1f282`). Portage en cours dans kyc, catalogue, paiement et le BFF ; auth en dernier, après STORY-1310.
  - Preuves : étage `verification` jest 2091/2091, e2e 437/437, lint et build 0 ; mutations 16/16 ; pile Docker (Mongo, Kafka, dossier) : deux utilisateurs, 400 appels en 6,6 s depuis une seule IP sans 429 ; 601 sur une route : un 429 avec `Retry-After`, l'autre utilisateur passe ; sans jeton ou jeton d'une autre clé : 100 par IP.
  - **Jamais exécuté** : de vrais appels venant de comptabilité (les appels partaient d'un conteneur de test) ; plusieurs instances du service.
  - À ouvrir, hors de 1312 : dix jetons à clé inconnue par minute épuisent le quota de lecture des clés de l'IdP (`jwksRequestsPerMinute: 10`) ; quand le cache de 10 min expire, le service ne peut plus vérifier personne. Défaut antérieur, dans la `JwtStrategy` de tous les services ; lu dans le code, pas reproduit.

### Lots 1 à 7

Archivés le 2026-12-01 dans `coordination/journal-groupe-B-archives.md` (§ « État — lots 1 à 7 »), pour alléger
ce journal. Le lot 7 de B est fini le 27/11 (n° 1 → 18 et demandes « a » → « l »).

**Le lot 8 de B est fini le 10/12 (36/36)** : n° 1 → 36 livrées (« Avancement » ci-dessus) ; restent hors du lot,
à placer par l'utilisateur : « a » de C (plan SYCEBNL, 1230) et les deux demandes PRA-09 (servies le 10/12 : catalogue #144 ; `depuisLe` sans objet).

**Hors lot — suite du catalogue au vert (10/12, demande de l'utilisateur)** : catalogue **#145** (`dev` `02285da`).
Avant, sur `dev` `122485a` : 5 suites e2e rouges (171 tests sur 261) et 3 suites Kafka rouges sur le poste.
**Causes** : (1) les modules de test des e2e `health`, `catalog`, `packs`, `projects` et `entitlements` avaient
été laissés en arrière du câblage (Redis de 933, `listTopics` de 930, `PublicationDesManifestes` de 935, PUT/DELETE
de l'octroi servis par le moteur depuis 945/1192, source `moteur:<plan>`). Correction : le câblage en vigueur, avec
le contrôleur et `PassageParLeMoteur` réels, et les doublures du moteur dans `test/doublures/moteur-de-la-console.ts`.
Le code n'avait aucun défaut. (2) L'étage `verification` du Dockerfile ne copiait ni `openapi.json` ni
`test/openapi/construire-document.ts` (exclu par `.dockerignore`) : `openapi.spec` y était rouge ; les deux y entrent. (3) Les 3 suites Kafka sont rouges sous Node 24 Windows, parce que la stratégie
Application Control du poste bloque le binaire natif de Confluent (environnement, voir les pièges).
**Après** (Node 24) : en local, e2e 14/14 et 261/261 ; dans l'image `verification`, unitaires 114/114 (1 958 verts,
1 sauté, antérieur), lint, `tsc` et build verts, e2e 261/261, `test:socle` 21/21 et `test:schemas` 9/9 sur une pile privée
(mongo, redis, kafka, karapace). Aucun test retiré, aucun skip. Fusion sur preuves locales (sans CI GitHub).

## Dépôts tenus

**Lot 9** (brief commun du lot 9) : **`prospera-ia-service`** (neuf, B titulaire ; **pas** `src/modules/automatisations`, à D pour
1281/1282), `prospera-plateforme` (`contrats/ia/`, part « moteur »), `platform-catalog-service`, `prospera-comptabilite-service`
(**sauf** `import-ecritures`, `automatisation`, et la passation limitée à D pour 1279/1280), `admin-panel` = le BFF (pas
`src/espace-client/`, à D), `prospera-recette` (dossiers par groupe), `prospera-paiement-service` (pas `parrainage`, à C),
`kyc-service`, `centrale-service`, `agent-instance`, `prospera-apprentissage-service`, `auth-service` (rendu par D le 10/12),
`dossier-service` (**passation limitée à C pour 1231**, rendue à sa fusion). **Plus à B** : `balance-service` et `bilan-service`
(à C depuis le 09/12), `document-service` (à D). Jamais : `_wt-a-*`, `_wt-c-*`, `_wt-d-*`, ni les dépôts de C et D.

**Lot 8** (plan du lot 8 §1.1) : **`prospera-comptabilite-service`** et **`balance-service`** (reçus de C),
`bilan-service` par dossier, le BFF, la recette, le catalogue, la plateforme (part « moteur »), paiement, kyc,
`agent-instance`, `centrale-service`, auth et dossier (prêtés à D) ; **`document-service` passe à D**.

`prospera-platform-catalog-service`, `prospera-paiement-service`, `prospera-plateforme` (à créer, STORY-931),
`prospera-notification-service` et `prospera-auth-service` (reçus de A, voir Passations).

**Lot 3** : **`prospera-comptabilite-service`** (neuf, créé par l'utilisateur ; `main` et `dev` amorcées par STORY-958,
checkout du poste en `core.autocrlf=false`, pile propre au dépôt : `docker compose -p grp-b --profile comptabilite`).
**`prospera-notification-service` n'est plus à B** depuis la fusion de STORY-957 (17/11), il est à D
(D-L3-3). B n'y écrit plus ; une demande passe par le journal de D. Pendant ce lot, la même
session tient aussi `prospera-recette` (dépôt de A, lot de A terminé).

**Lot 2** : en plus, les dépôts neufs **`centrale-service`** et **`agent-instance`** (créés par l'utilisateur, `main` et
`dev` posées par STORY-955).

**Lot 6** (plan §2, amendé le 24/11, D-L6-5) : le BFF, `prospera-recette`, le catalogue, auth, `kyc-service`, la
plateforme (hors dossiers de C et D), et `prospera-dossier-service` par défaut (aucun plan ne l'attribue ailleurs).
**`prospera-bilan-service` n'est plus à B** depuis le 24/11 au soir : il est à D (passation ci-dessous) ; balance et
comptabilité sont à C (D-L6-1). `prospera-dossier-service` et `prospera-paiement-service`, prêtés à D pour
STORY-1073 le 24/11, **sont rendus à B le 25/11** (passation ci-dessous).

## Passations

- **Prêté à D le 2026-12-16, jusqu'à la fusion de 1280 : `prospera-ia-service`, dossier `src/modules/ia/capacites/`**
  (demande de D, 1279 → 1281). D y écrit ses fichiers neufs et une seule ligne dans `index.ts`, annoncée dans
  « ⚠ Communs » ; `fiche.ts` reste intact. Les capacités restent fermées jusqu'à 1248. B relit avant chaque fusion. Le
  reste du dépôt reste à B. Le prêt prend fin à la fusion de 1280.
- **Prêté à D le 2026-12-16, jusqu'à la fusion de 1280 : `prospera-comptabilite-service`, passation limitée**, pour
  l'imputation et le lettrage de 1279 et 1280, dans le worktree de D `_wt-d-compta`. B n'y écrit pas pendant le prêt.
  Hors de ce périmètre, une demande passe par le journal de B.
- **Passé le 2026-12-09 à C, au lot 9 (écrit le 15/12) : `balance-service` et `bilan-service`, en entier** (plan du lot 9 §5.1,
  « B → C au 09/12 » ; la passation n'avait pas été écrite). `origin/dev` au 15/12 : **`balance-service` = `3bf0750`**
  (`3bf075931012445444f8c5bfccc7f4eda8173f84`), **`bilan-service` = `a313ab3`** (`a313ab3c3d2349d50ef08b07d7f5f830539fb952`).
  B n'y écrit plus ; une demande passe par le journal de C. Les trois demandes de A sur balance (28/11 lignée des versions,
  11/12 `createdBy` / `derniereSaisie`, 11/12 date limite `FORME_JURIDIQUE`) sont relayées à C (« Demandes »). Les pièges de B
  sur ces deux services restent dans « Pièges rencontrés ».

- **Passé le 2026-12-01 à D, au lot 8 : `document-service`** (`prospera-ocr-service`, module `ged` ; plan du lot 8 §1.1 :
  D tient 1175, 1176, 1178, 1207). La dernière suite du lot 7 de B (« j ») est fusionnée : `origin/dev` = **`f6c00d6`**
  (MNV-1124, #43) ; **aucune PR ouverte** ; checkout du poste propre. À lire par D : les pièges de B sur ce service
  (« Pièges rencontrés » : client de Confluent jamais attendu à l'amorçage, MinIO Chainguard `user: '0'`,
  `GED_CLE_CABINET`, groupe `ged.fiscal` et sa pause 1 → 30 s, D-1124-34), les fiches STORY-1119 → 1126 et 1124 (suites)
  pour leurs « nommé pour plus tard », et les demandes de A transmises (« Demandes », 01/12). B n'y écrit plus.
- **Reçus le 2026-12-01 de C, au lot 8 : `balance-service` et `prospera-comptabilite-service`** (plan §1.1 ; C n'y a
  aucune story au lot 8). Constaté : balance `origin/dev` = **`1bc539d`** (MNV-566), comptabilité `origin/dev` =
  **`69ea8ab`** (MNV-FE158) ; **aucune PR ouverte** dans l'un ni l'autre ; checkouts du poste propres. Le paquet fiscal
  reste à C (D-L7-3) : un changement du paquet est une demande à C. Dans la comptabilité, `import-ecritures` et
  `automatisation` sont à D (D-L8-1 : D appelle le brouillard et sa validation par leur service).
- **`bilan-service` par dossier, au lot 8** (plan §1.2) : B y tient la copie du plan de comptes (1142) et la part
  « résultat fiscal » du jeu d'états (1163) ; C tient le reste. `origin/dev` = **`7f96163`** (MNV-1140, de D) au 01/12.
- **Prêts à D au lot 8 : `auth-service` (1171, 1172, 1174) et `dossier-service` (1174)** (plan §1.3) : le prêt commence
  quand D ouvre 1171 ; pendant ce temps, D sert les droits que B demande (`comptabilite:periode:cloturer` de 1147…). B
  n'a aucune story dans ces dépôts avant 1199 ; la recopie « a » du paquet fiscal dans `dossier-service` se fait
  **avant** le début du prêt, ou par une demande à D s'il a commencé.
  - `auth-service` prêté à D le 01/12 à `origin/dev` `c6b8e2b`, dès 1171, sans attendre la recopie dans
    `dossier-service` (accord de B par message ; journal de D #1093).
  - `dossier-service` libre pour le prêt le 01/12 : la recopie « a » est fusionnée (#63, `origin/dev` **`45e5d6f`**),
    aucune PR ouverte, checkout du poste propre en HEAD détachée sur `origin/dev` ; D prévenu par message.

- **Rendu le 2026-11-26 par D, fin de STORY-1141 : `prospera-paiement-service`** (journal de D, « ← B : passation de
  `prospera-paiement-service` (1141) — rendu à B », prospera-stories #973, `main` `9a37c3e`). Constaté le 26/11 (ordre
  « g ») : `origin/dev` = **`64b5838`** (MNV-1141, #126 : `f6a4800`, `64b5838`), le SHA nommé par D ; **aucune PR de D
  ouverte** (`gh pr list --state open` : vide) ; checkout du poste sur `dev`, à jour, propre. B le tient de nouveau ; le
  prêt ci-dessous est clos.
  - **Ce qui a changé** (D, information) : `numeroImprimable` facultatif à la déclaration d'un compte d'encaissement ;
    deux routes `PUT …/comptes-encaissement/{compteId}/numero-imprimable` (celle de l'organisation et celle de la
    surface déléguée) ; un acte neuf `COMPTE_ENCAISSEMENT_NUMERO_IMPRIMABLE_DECLARE` (avec sa phrase de signalement) ;
    `paiement.compte.changed@1` gagne `numeroImprimable` (facultatif, Karapace BACKWARD) ; manifeste 1.2.0 (recopié au
    catalogue : « g », #83).
  - **Deux suites e2e déjà rouges sur `e2be149`, à reprendre par STORY-1136** (n° 18, le consommateur de
    `facturation.avoir.emis@1`, la prochaine story de B dans ce dépôt) : `health` — `admin.listTopics` manque au double
    de Kafka (**MNV-957**) ; `notifications-webhook` — `EtatsDeCreance` manque au module de test (**MNV-965** ; la suite
    compile de nouveau depuis `publier` à deux arguments). À joindre au prompt de STORY-1136.

- **Prêté le 2026-11-26 à D, pour STORY-1141 seule : `prospera-paiement-service`** — **rendu le 26/11, clos** (entrée
  ci-dessus) — (demande de D, journal de D,
  « → B : passation de `prospera-paiement-service` limitée à STORY-1141 » ; lot 7 de D, plan §4 bis, #934 ; Q-D-15,
  le numéro de compte imprimable). Le prêt **commence quand D ouvre STORY-1141** (sa quatrième story, après 1138 →
  1140) et finit par une ligne de D dans son journal (« rendu »). Pendant ce temps, B n'écrit pas dans ce dépôt : la
  seule story de B qui y touche au lot 7 est STORY-1136 (n° 18, le consommateur de `facturation.avoir.emis@1`), en fin
  de lot ; si elle arrivait avant le retour, elle attendrait.
  - **Dernier commit sur `dev`** (constaté le 26/11 à 00:50) : **`e2be149`** (MNV-1073, #125, de D) — rien n'a bougé
    depuis le retour du 25/11. **Aucune PR ouverte**, **rien en cours** chez B. Checkout du poste sur `dev`, à jour,
    propre.
  - **Périmètre de 1141** (D) : le DAF déclare, avec le compte, un numéro non secret et tracé « à imprimer » ; paiement
    le publie avec le compte (`paiement.compte.changed@1` : **ajout facultatif seulement**, Karapace BACKWARD, §1.8) ;
    aucun déchiffrement du coffre (NFR-1, AD-14). Une nouvelle version de manifeste ou de schéma ⇒ recopie au
    catalogue : à demander à B dans le journal de D.
  - **Pièges** : ceux de la passation du 24/11 ci-dessous (« Pièges de paiement ») valent tels quels — client de
    Confluent testé sous Node 24 seulement (étage `verification`), `npm ci --ignore-scripts` sous Node 25,
    `.dockerignore` garde `test/`, `/health` 503 sans `PI_SPI_*` (`scripts/recette/976/`), invariants (codes d'acte
    réservés, inventaire fermé `ECRITURES_DARGENT`, aucune minuterie, garde sans configuration, aucun identifiant avec
    « change », seul le service des demandes écrit `$set: { etat }`), routes `@SurfacePlateforme()` en 404 avant la
    garde. Plus, depuis 1073 : **`EcritureDArgent.executer` passe l'entrée consignée à `publier(resultat, entree)`**,
    et la révision publiée est le rang de l'acte au journal chaîné du compte (D-1073-10 : un compte déclaré avant
    le 25/11 n'est republié qu'à sa prochaine vérification).
  - **Annoncé par D, à venir** : depuis STORY-1140 (export CSV du bilan, Q-D-19), une demande à B pour le contrat dans
    `prospera-plateforme/contrats/instance/` (D l'écrira dans son journal à ce moment ; part « moteur » de B).

- **Rendus le 2026-11-25 par D, fin de STORY-1073 : `prospera-dossier-service` et `prospera-paiement-service`**
  (journal de D, « → B (2026-11-25, fin de STORY-1073) », prospera-stories #850). Constaté par la session de groupe le
  25/11 : `origin/dev` de dossier = **`4352ac3`** (MNV-1073, #58), de paiement = **`e2be149`** (MNV-1073, #125), les SHA
  nommés par D ; checkouts dans l'état laissé par B (`dossier-service` sur `MNV-1082`, `prospera-paiement-service` sur
  `dev` à jour), propres. B les tient de nouveau.
  - **Ce qui a changé** (D, information) : `DossierEtatV1` porte neuf champs facultatifs de la fiche légale, publiés
    pour le seul dossier propre (rejeu : `npm run republier:dossiers` ; régime fiscal hors du message, D-1073-3) ;
    paiement publie `paiement.compte.changed@1` (schéma fermé, BACKWARD, aucun secret du coffre) dans la transaction de
    la déclaration et de chaque vérification ; **`EcritureDArgent.executer` passe l'entrée consignée à
    `publier(resultat, entree)`** (un double de test à un seul argument ne compile plus) ; les comptes déclarés avant
    le 25/11 ne sont republiés qu'à leur prochaine vérification (D-1073-10) ; Q-D-15 au PO (RIB complet imprimé ?).

- **Prêtés le 2026-11-24 (soir) à D, pour STORY-1073 seule : `prospera-dossier-service` et
  `prospera-paiement-service`** (consigne de l'utilisateur, relayée par D : « Gère tout cela dans la story 1073 sans
  attendre la livraison de B »). D fait dans 1073 les deux demandes de #812 (voir « Demandes », ← D du 24/11). B n'écrit
  plus dans ces deux dépôts **jusqu'à ce que D écrive dans son journal qu'il les rend** (fin de 1073). Les deux
  stories que B y avait placées après le lot 6 sont retirées ; seul le consommateur de `facturation.avoir.emis@1`
  reste à B, après le retour de `paiement`.
  - **Dernier commit de B sur `dev`** : dossier **`2bf9dbd`** (MNV-1082, le dossier de démonstration créé par le
    moteur) ; paiement **`4684d22`** (MNV-976, le consommateur de `facturation.facture.emise@1`). **Aucune PR ouverte**
    (`gh pr list --state open`, 24/11, deux dépôts).
  - **Checkouts du poste** : `dossier-service` sur `MNV-1082`, propre (fusionnée en rebase : pointe `640991c`, rejoué
    en `2bf9dbd`) — B le laisse tel quel, D part d'`origin/dev` ; `prospera-paiement-service` sur `dev`, à jour, propre.
  - **Pièges de dossier-service** (détail dans « Pièges ») : checkout en CRLF (`core.autocrlf=true` ; compter les fins
    de ligne par Python) ; sous Node 25, **7 suites rouges connues** sur `origin/dev` (6 binding de Confluent,
    `registre-pays.coherence`), **9** si le paquet fiscal embarqué sort en CRLF (`git -c core.autocrlf=false checkout
    -- src/modules/portefeuille/echeance/assets/`) ; l'invariant de STORY-363 lit le **texte** des contrôleurs (ne
    pas citer `@RequiresDossierAccess()` en commentaire) ; le double Mongo de `dossiers.e2e-spec.ts` porte l'index du
    NIF (création et `findOneAndUpdate`) ; le portefeuille range ses lignes dans `lignes` ; un seul exercice OUVERT
    par dossier ; `KYC_NOT_APPROVED` sans KYC approuvé de l'organisation ; identité de service du moteur
    (`IDENTITE_DE_SERVICE_REFUSEE` sur les routes métier, D-1082) ; dette **D-1082-10** (le dossier de démonstration
    n'est pas effacé en fin d'essai). `DossierEtatV1` : ajouts facultatifs seulement (Karapace BACKWARD, §1.8).
  - **Pièges de paiement** : client de Confluent testé sous **Node 24** seulement (étage `verification`) ;
    `npm ci --ignore-scripts` sous Node 25 ; `.dockerignore` garde `test/` ; `/health` rend 503 sans
    `PI_SPI_API_BASE_URL` et `PI_SPI_TOKEN_URL` (`scripts/recette/976/` pose le simulateur) ; invariants qui mordent
    à juste titre : codes d'acte réservés (`ENCAISSEMENT_*`), compte de dépendances d'`AffecterLEncaissement`,
    inventaire fermé `ECRITURES_DARGENT` (`piste-opposable.invariant.spec.ts`), aucune minuterie (AD-12), la garde ne
    lit aucune configuration, aucun identifiant ne contient « change », seul le service des demandes écrit
    `$set: { etat }` ; `@SurfacePlateforme()` rend 404 avant la garde ; clef de Créance insensible à la casse ; un
    rejeu par `EcritureDArgent` consigne une trace (sentinelle `RejeuSansEffet`) ; une mutation interrompue laisse le
    fichier muté. Patron d'un consommateur : celui de 976 (`SupervisionConsommateur`, groupe propre, depuis le début,
    même cas d'usage que la route, idempotent).
  - **Ce que B ne fait pas pendant le prêt** : le ticket « premier membre » (suite de 1112) et STORY-1116 ne touchent
    ni l'un ni l'autre ; un défaut trouvé chez eux devient un ticket pour D.

- **Donnée le 2026-11-24 (soir, D-L6-5, stories #815) : `prospera-bilan-service` à D** (STORY-1074 → 1078 de D). B n'y
  écrit plus ; une demande passe par le journal de D. **← D (24/11) : passation de bilan-service écrite.**
  - **Dernier commit de B sur `dev` : `7b53ff5`** (MNV-065, la liasse rouverte relue avec sa dernière version figée,
    correctif de STORY-065) ; avant : `d98b7c4` (MNV-483, remboursements plafonnés à l'encours, modèle de projection
    **1.14.0**), `2364abc` (MNV-1084, un nom de schéma OpenAPI = une classe), `0f17ec4` (MNV-1080, les trois
    vérifications d'installation de bilan). **Aucune PR ouverte** (`gh pr list --state open`, 24/11).
  - **Ce que D trouve** : le **garde des noms de schéma** `src/openapi-schemas-uniques.invariant.spec.ts` (D-1084-17 :
    une classe par nom de schéma, sur le document de tout `AppModule` ; nommer un DTO par son module) ; le modèle de
    projection 1.14.0 (`avertissements`, `REMBOURSEMENT_PLAFONNE`, D-483-8 → 10) ; la `version` de la liasse rouverte
    (D-065-1 → 3) ; les trois vérifications `verification-installation@1` (copie à l'octet du catalogue) que la recette
    `cabinet-moteur` et `essai-mise-en-service` jouent.
  - **Pièges propres à bilan** (détail dans « Pièges ») : le checkout du poste garde **deux brouillons non suivis du
    15/11, `cr-map.txt` et `cr-postes.txt`** — à laisser, jamais à committer ; sous Node 25, **15 suites unitaires
    rouges connues** (13 binding de Confluent, `dossier-scope.invariant` qui cherche `\n` dans un décorateur sorti en
    CRLF, `analyse.agnosticisme` qui compare des chemins `dto\…`) ; `export.service` et `homogeneisation.regles`
    rougissent sous la charge (les relancer seules) ; **CRLF et empreintes du paquet** : un worktree sort ses 75 JSON de
    référentiels en CRLF (`ReferentielIntegrityError`, 64 tests rouges) — `git -c core.autocrlf=false checkout --` ; les
    DTO du checkout sont en CRLF, les fichiers neufs en LF (un script de remplacement suit la fin de ligne du fichier) ;
    le fixture non typé de `test/bilan-export.e2e-spec.ts` (tout champ neuf lu par l'export s'y ajoute) ; l'invariant du
    plan d'effacement C13 (toute collection neuve à champ d'organisation va dans `plan-d-effacement.ts`) ; mutations
    longues (≈ 1,5 min chacune, en tâche de fond).
  - **Ce qui reste ouvert sur bilan** : rien de demandé à B ; les écrans de l'Atelier et des états sont chez A (D-L6-5) ;
    les stories 1074 → 1078 sont celles de D.

- **Reçues le 2026-11-18 (D-L4-1) : `prospera-admin-panel-service` (BFF de la console) et `prospera-dossier-service`**,
  de A, pour le lot 4. **Constatées par STORY-1081** :
  - BFF : `origin/dev` = **`18a9893`** (STORY-923), le commit nommé par A ; **rien n'a bougé depuis**. Le checkout du
    poste (`admin-panel`) était sur `dev` à `b10fedd`, 4 commits derrière (STORY-911 : Node 24, `package.json` et
    `Dockerfile` changés ; 917 ; 923) : branche partie d'`origin/dev`, `npm ci --ignore-scripts` (Node 25).
  - dossier : `origin/dev` = **`768a4aa`** (STORY-924), le commit nommé par A ; **rien n'a bougé depuis**. Le checkout
    (`dossier-service`) était sur `dev`, 8 commits derrière (`package.json` changé : client Kafka de Confluent) :
    avance rapide de `dev` (propre), branche partie d'`origin/dev`, `npm ci --ignore-scripts`.
  - balance : **constatée par STORY-1082** : `origin/dev` = **`98078b0`** (STORY-928), le commit nommé par A ; **rien
    n'a bougé depuis**. Le checkout (`balance-service`) était sur `dev`, 19 commits derrière, `node_modules` du 15/11 :
    branche partie d'`origin/dev`, `npm ci --ignore-scripts`.
  - recette : **constatée par STORY-1093** : `origin/dev` = **`f7944dc`** (STORY-929), le commit nommé par A ; **rien
    n'a bougé depuis**. Le checkout (`prospera-recette`) était sur `dev` à `2daea0e`, 8 commits derrière, propre :
    avance rapide, branche `MNV-1093` partie d'`origin/dev`. **Les cinq dépôts venus de A sont constatés.**

- **Reçue le 2026-11-18 (D-L4-1) : `prospera-bilan-service`**, de A, pour le lot 4. **Constatée par STORY-1083** :
  `origin/dev` = **`1651d33`** (STORY-928), le commit nommé par A ; **rien n'a bougé depuis**. Le checkout du poste
  (`bilan-service`) était sur `dev` à `3f8e235`, 13 commits derrière, avec des `node_modules` du 15/11 (`ajv` 6,
  `kafkajs`) : branche partie d'`origin/dev`, `npm ci --ignore-scripts` (Node 25 ; le client de Confluent n'a pas son
  binding, voir « Pièges »). Deux brouillons non suivis du 15/11 (`cr-map.txt`, `cr-postes.txt`) restent hors de tout
  commit. Balance (`98078b0`), dossier (`768a4aa`), BFF (`18a9893`) et recette (`f7944dc`) : à constater par la
  première story de B qui les touche (1081 pour le BFF et dossier).

- **→ D (2026-11-17) : `prospera-notification-service` est à D** (lot 3, D-L3-3), à la fusion de STORY-957.
  **Dernier commit de B sur `dev` : `5e6c553`** (notification #89, rejoué en rebase ; arbre identique à celui éprouvé).
  **D-1051 est débloquée.** Dès ce commit, B ne touche plus ce dépôt.
  - **État** : Node 24 (`docker build --target verification`, puis `npm test` dans un conteneur nommé) :
    276 suites, 3 846 passés, 1 sauté. Client Kafka de Confluent 1.11, sept consommateurs de read-models sous
    `SupervisionConsommateur` : relance sur un consommateur neuf, recul de 1 s à 30 s, blocage compté par
    partition. `/health` agrège MongoDB, la base de preuves (même jeu de répliques), Kafka (borné à 5 s, un seul
    client admin, état des consommateurs), Redis, le référentiel et les canaux. Sur la pile de 957, `/health`
    répond 200 avec `CANAUX_DEGRADES` : sms, whatsapp et push ne sont pas configurés, email et in-app le sont (le
    statut reste `up`). La garde est en double lecture sur l'état publié (STORY-950). Deux modèles système
    viennent de l'essai prospect (STORY-952).
  - **Pièges** :
    - les tests du client de Confluent se jouent sous Node 24 seulement. Sur le poste en Node 25,
      `npm ci --ignore-scripts` suffit pour `tsc`, le lint et les specs qui n'importent que des types ;
    - **une minuterie neuve fait rougir `src/adapters/bullmq/aucune-minuterie.spec.ts`** (AC-5) : l'inventorier avec
      son motif, ou passer par une file BullMQ ;
    - `liste-fermee-ad2.spec.ts` est à l'inventaire AD-12 (STORY-950) ;
    - la sonde du compose vise `/api/v1/health` ; `/api/v1/health/live` n'interroge rien ;
    - un message illisible est ignoré et l'offset avance ; une erreur de projection est propagée et le message
      rejoué ;
    - l'avis J-7 de l'essai demande `platform-catalog-service:<jeton>` dans `JETONS_DE_SERVICE`.
  - **Ce qui reste ouvert** :
    - l'appel à `POST /sorties-essai/{organisationId}/verifier` du catalogue avant chaque envoi dans l'espace
      d'essai (STORY-951, « ⚠ Contrats ») n'est pas branché ;
    - la bascule de la garde de la double lecture vers l'état publié seul (comme A l'a faite en 918) n'est pas faite ;
    - les canaux sms, whatsapp et push n'ont pas d'adaptateur configuré sur la pile ;
    - le résidu de 957 : juste après un redémarrage sans Kafka, la rafale de relances a porté un contrôle de
      `/health` à 7,5 s.
- **Reçue le 2026-11-14 : `prospera-notification-service`**, de A, dernier commit sur `dev` : `8916ee4`.
- **Reçue le 2026-11-15 : `prospera-auth-service`**, de A, dernier commit sur `dev` : `456035f` (STORY-902). À
  reprendre : STORY-938 (droits à tiret dans les trois segments) ; la console affiche « sans rôle métier » pour un
  membre qui reçoit le rôle par défaut (l'API d'administration rend le `tenantRole` stocké, pas le rôle effectif).

## Demandes aux autres groupes

- **→ C, et à faire par B (2026-12-24, STORY-1274) : publier la réalité, sans quoi l'IA n'apprend rien.** — ouverte.
  - `balance.realite.constatee@1` (**C** : `balance/rattachement@1`) et `comptabilite.realite.constatee@1` (**B** : `comptabilite/imputation@1`, `comptabilite/lettrage@1`), un fait par proposition décidée. Schéma : `prospera-plateforme/contrats/ia/faits/realite.constatee.v1.schema.json` ; règles : fiche 1274, « Contrat ».
  - **À une correction**, aussitôt, `definitive: false`. **À la clôture** du mois, sinon de l'exercice (sans clôture, fin d'exercice + 6 mois), `definitive: true` pour chaque proposition de la période, corrigée ou non : la calibration n'apprend que de celles-là (D-1274-12). Aucune valeur, aucun nom, aucun montant.
  - Ajouter le fait à `publie` de vos manifestes le jour où il part, et créer votre sujet Kafka : `ia` ne le crée pas, elle s'y abonne quand il paraît.
  - **`balance` (vérifié par C, 24/12)** : n'appelle pas encore `ia`, ne publie ni `ia.proposition.decidee` ni réalité ; deux stories après `contrats-ia-v20`. D'ici là, ses cas restent « pas encore de réalité », jamais « confirmés ».
- **→ D (2026-12-24, STORY-1274 pour 1288) : l'enveloppe de `GET /api/v1/lectures/corrections`.** — contrat reçu (D-1288-12), côté `ia` écrit. Lecture codée pour `{ corrections: [{ lectureId, champ, typeDocument, moteur, versionMoteur, confiance, statut, le }], effacements: [{ lectureId, effaceeLe }], suivant: "<curseur>" | null }` ; `effacements` absent ou mal formé : page refusée, curseur gardé. À tenir : le rang du curseur suit l'ordre des validations en base, sinon un effacement en cours peut être sauté. `IA_CORRECTIONS_URL`, `IA_JETONS_URL` et `IA_JETON_SERVICE` restent vides jusqu'à la fusion des deux côtés. Et il faudra une identité de service pour `ia` dans auth (B, 948).
- **→ A (2026-12-24, STORY-1274) : l'écran « L'IA a-t-elle raison ? »**, pour l'associé seul (droits par `GET /moi/droits`). — ouverte ; quatre routes et phrases proposées dans la fiche 1274.

- **→ D (2026-12-24, STORY-1321) : un modèle d'e-mail et un champ de la console.** — ouverte ; le modèle avant le code d'auth, le champ à votre prochaine passe de console.
  - **Notification** : modèle `alerte-changement-email-echec`, e-mail, fr et en, sans surcharge, `auth-service` seul appelant ; variables `nom`, `membre`, `motif` ; aucune adresse, aucun lien. `motif` est une phrase courte écrite par auth, dans la langue de l'envoi (fiche, § 3.3) : le modèle la recopie. Proposition : objet « Une alerte de sécurité n'a pas pu être envoyée » ; texte « {{membre}} a changé d'adresse e-mail. L'alerte envoyée à son ancienne adresse n'est pas partie après 72 heures. Motif : {{motif}}. Joignez cette personne autrement : son ancienne adresse est sur sa fiche, dans la console. »
  - **Console** : `derniereAlerte` sur la fiche du compte. `EN_COURS` : « Alerte en cours d'envoi » ; `ACCEPTEE` : « Alerte remise au service d'envoi », jamais « reçue » ; `ECHOUEE` : « Alerte non envoyée », le motif et l'ancienne adresse. Et la vérification d'une ancienne adresse (route ci-dessus) : tracée et limitée à 5 essais par heure, par opérateur et par compte ; au-delà, `429 TROP_DE_VERIFICATIONS`, `Retry-After`, `debloqueLe` ; `503 VERIFICATION_INDISPONIBLE` sans trace possible. Le BFF doit relayer ces codes (fiche, § 3.2 et § 6).

- **→ C (2026-12-24, STORY-1318, arbitrages 33 et 34) : aligner la maquette du reporting mensuel.** — ouverte.
  - Sous la prévision : « Prévision faite avec ce que vos clients doivent et ce que vous devez à vos fournisseurs. Elle ne compte ni les salaires, ni les cotisations, ni les impôts, ni les remboursements d'emprunt. » ; retirer « et aux organismes ».
  - Les deux libellés des charges : « Intérêts et frais bancaires » (au lieu de « Intérêts de l'emprunt ») et la ligne « Les matières et fournitures ».
  - Le premier titre : « À retenir ce mois-ci » au lieu de « Les trois choses à retenir ».
- **Lot suivant (B) : story « prévision complète » du reporting** (salaires, cotisations, impôts, emprunts, sur des montants sûrs) — à écrire et à numéroter au plan du lot (arbitrage 33).

- **→ auth-service (2026-12-24, STORY-1318) : combien de comptes clients et de dirigeants actifs sur un dossier.** — ouverte ; B peut la coder avec 1318.
  - `GET /api/v1/organizations/me/acces-client/actifs?dossierId=` → `200 {"actifs": 3, "dirigeantsActifs": 1}` ; tout membre du cabinet (jeton client refusé) ; même fonction que `interne/acces-client/destinataires` (accès `INVITE`, compte `ACTIVE`, dirigeant = `CLIENT_DIRIGEANT`), son plafond de 50 n'écartant jamais le dirigeant ; ni nom ni adresse ; dossier inconnu → zéros.
- **→ D (2026-12-24, STORY-1318) : le PDF figé du reporting, pour la pièce jointe, et la remise.** — ouverte.
  - `GET /api/v1/interne/reporting/envois/{envoiId}/pdf?organisationId=&dossierId=` chez comptabilité, secret `REPORTING_JETON_NOTIFICATION` (32 caractères au moins), 5 Mo au plus, `X-Empreinte-Sha256` (§ 16) ; la variable est à poser au compose de la racine pour les deux services.
  - Comptabilité consomme `notification.reporting.remise@1`, état `DOCUMENT_ILLISIBLE` compris (§ 15). `comptabilite.reporting.envoye@1` porte déjà `envoiId` et `document {sha256, octets}` : inchangé.
- **→ A (2026-12-24, STORY-1318) : le refus sans compte s'appelle `REPORTING_SANS_DIRIGEANT`** (il porte sur le dirigeant actif) ; chaque envoi porte `remise` ou `null` = « Remise inconnue », jamais « envoyé » (§ 15). — information.
- **Lot suivant (B et A) : le dirigeant ouvre le PDF du reporting dans son espace client** (route chez B, page chez A) — à numéroter au plan du lot.

- **→ D (2026-12-23, STORY-1317, document-service) : la lecture d'une pièce pendant que le modèle se charge.** — ouverte ; à prendre avec la copie de `contrats-ia-v19`.
  - `PHRASE_PAR_MOTIF` : ajouter `MODELE_EN_CHARGEMENT` (proposition : « L'assistant se prépare : la pièce reste à saisir, vous pouvez réessayer dans quelques minutes. »). Sans elle, l'écran montre `PHRASE_PAR_DEFAUT` : rien ne casse, mais personne ne sait qu'il suffit d'attendre.
  - Le motif arrive tout de suite et rien n'est parti au modèle : la même demande peut être refaite telle quelle, la pièce non lue n'est pas gardée.
  - **Arrêter une lecture** (PO, point 27) : `PHRASE_PAR_MOTIF` gagne aussi `ABANDONNEE_PAR_L_APPELANT` (« La lecture a été arrêtée : la pièce reste à saisir. »). La lecture part hors de la requête, sous `AbortSignal.timeout` seul (`ia-propositions.ts`) : « Continuer sans l'assistant » n'arrête donc rien aujourd'hui, et le modèle calcule pour personne. Il faut un geste qui arrête la lecture en cours et coupe cet appel. La saisie et la confirmation de la pièce ne l'attendent jamais.
  - **`IA_DELAI_MS`** : le défaut, 45 000, passe sous celui du modèle, qui vaut maintenant 90 000 (`LLM_DELAI_MS`, ou `delaiMs` de la capacité). Il doit dépasser ce délai de 2 s de marge et de 10 s de contrôle de portée : 110 000 par défaut. Le commentaire de `.env.example` est à refaire : le délai du modèle n'a plus à rester sous `IA_REPONSE_DELAI_MAX_MS`.
- **→ D (2026-12-23, STORY-1317, gate de FE-191 et pile Docker Model Runner) : ne plus chauffer à la main.** — ouverte jusqu'à la passe commune d'ia #42, v18 et 1317.
  - `ia` chauffe son modèle seule au démarrage. Le gate attend `modele-langage.etat = PRET` dans `GET /api/v1/health`, au lieu d'appeler le serveur de modèles.
  - `docker model configure --keep-alive -1 <modèle>` garde le modèle chargé ; à revérifier après tout autre `configure`, qui peut l'effacer (docker/model-runner #726).
  - Le délai de 8 s que tu contournais est corrigé : retirer `LLM_DELAI_MS` et `IA_REPONSE_DELAI_MAX_MS` de tes surcouches si elles ne servaient qu'à cela. `comptabilite-service` : `IA_DELAI_MS` (3 s) ne change que si elle appelle une capacité qui rédige.
  - **Transmettre la coupure** : `port-ia.ts` de `comptabilite-service` n'a que `AbortSignal.timeout` ; le navigateur qui coupe n'arrête pas l'appel à `ia`. Sans effet sur ses capacités d'aujourd'hui, qui n'appellent aucun modèle ; à faire (`AbortSignal.any` avec un signal armé par le `close` de la réponse) avant d'appeler une capacité qui rédige.
- **→ A, → C (2026-12-23, STORY-1317, écrans du cabinet) et → D (console) : dire que l'assistant se prépare, et laisser continuer sans lui.** — ouverte ; rien à faire avant l'écran de rédaction (`cabinet/redaction-sourcee@1`) ou de santé de l'IA concerné.
  - Motif neuf `MODELE_EN_CHARGEMENT` : le texte affiché est le gabarit. Dire « L'assistant se prépare », pas une panne, et proposer de redemander.
  - **Redemander** : `cleIdempotence` neuve et `remplace` = la proposition reçue. La même clé rend le même gabarit.
  - **Arbitrage du PO du 23/12, point 27.** Une demande peut durer jusqu'à `LLM_DELAI_MS` (90 s par défaut sans carte graphique). **Dès 3 secondes**, l'écran dit : « L'assistant rédige. Sur cette installation, cela peut prendre jusqu'à une minute et demie. » et montre le bouton **« Continuer sans l'assistant »**.
  - **Ce bouton** coupe la requête (`AbortController`), puis refait la même demande avec la même `cleIdempotence` : elle rend le gabarit aussitôt. `ia` arrête le modèle.
  - **Aucun geste de validation n'attend l'IA** : l'enregistrement et le reste de l'écran restent utilisables pendant l'attente. Pas de délai plus court côté navigateur.
  - Santé : `modele` facultatif (`PRET`, `EN_CHARGEMENT`, `ABSENT`) dans `moteurs[]` et `capacites[]`. Types à régénérer à la fusion d'ia.
- **→ D (2026-12-23, STORY-1312) : porter la limite de débit par utilisateur dans vos services.** — ouverte. Le défaut que tu as trouvé (FE-191) est corrigé dans `dossier-service` : deux utilisateurs derrière la même IP ne partagent plus leur compteur. `document-service`, `prospera-notification-service`, `prospera-assurance-service`, `prospera-sinistres-service`, `prospera-liaison-assureur-service`, `prospera-assureur-fictif`, `prospera-ventes-service`, `prospera-terrain-service`, `prospera-recouvrement-service`, `prospera-pilotage-service`, `prospera-croissance-service`, `reseau-service` portent encore l'ancienne garde (blob `a3256f8`, identique partout).
  - **À reprendre** de `dossier-service`, `dev` `bb1f282` (#81), à l'octet : `src/common/guards/ip-throttler.guard.ts` et sa spec. Puis, sur le même modèle : `limiteUtilisateur` dans `configuration.ts` (`THROTTLE_LIMIT_UTILISATEUR`, défaut 600), la variable dans `env.validation.ts` et `.env.example`, le commentaire d'`app.module.ts`, et `test/debit.e2e-spec.ts` (seul le chemin de la `JwtStrategy` change). `THROTTLE_LIMIT` (100) garde son nom : c'est la limite par IP.
  - **Ce qui casse au portage** : tout test qui monte `IpThrottlerGuard` seul (`throttler-proxy.e2e-spec.ts`, `cors.e2e-spec.ts`) doit fournir `ConfigService`, sinon Nest ne démarre pas. Un service sans `limiteUtilisateur` refuse de démarrer : c'est voulu.
  - Décision : `architecture-debit-par-utilisateur-2026-12-23.md`. Preuve à refaire chez vous : la spec, l'e2e du service, et ses limites `@Throttle` inchangées.
  - `prospera-notification-service` : le limiteur `jeton` du désabonnement a son propre traceur, la garde n'y touche pas ; sa spec couvre ce cas.
  - Ta pile n'a plus besoin de `THROTTLE_LIMIT=600` une fois l'image de `dossier-service` reconstruite depuis `bb1f282`.
- **→ C (2026-12-23, STORY-1312) : porter la limite de débit par utilisateur dans vos services.** — ouverte. `balance-service`, `bilan-service`, `prospera-fiscal-service`, `prospera-cabinet-service`, `prospera-paie-service` comptent encore par IP : tous les cabinets y partagent 100 demandes par minute et par route dès qu'un autre service les appelle.
  - **À reprendre** de `dossier-service`, `dev` `bb1f282` (#81), à l'octet : `src/common/guards/ip-throttler.guard.ts` et sa spec. Puis, sur le même modèle : `limiteUtilisateur` dans `configuration.ts` (`THROTTLE_LIMIT_UTILISATEUR`, défaut 600), la variable dans `env.validation.ts` et `.env.example`, le commentaire d'`app.module.ts`, et `test/debit.e2e-spec.ts` (seul le chemin de la `JwtStrategy` change). `THROTTLE_LIMIT` (100) garde son nom : c'est la limite par IP.
  - **Ce qui casse au portage** : tout test qui monte `IpThrottlerGuard` seul (`throttler-proxy.e2e-spec.ts`, `cors.e2e-spec.ts`) doit fournir `ConfigService`, sinon Nest ne démarre pas. Un service sans `limiteUtilisateur` refuse de démarrer : c'est voulu.
  - Décision : `architecture-debit-par-utilisateur-2026-12-23.md`. Preuve à refaire chez vous : la spec, l'e2e du service, et ses limites `@Throttle` inchangées.
- **→ A (2026-12-23, STORY-1312) : la limite de débit de `dossier-service` est corrigée ; à porter dans `expert-comptable`.** — ouverte. Pour FE-160 : reconstruire l'image de `dossier-service` depuis `dev` `bb1f282`, aucune variable à poser. `expert-comptable` porte encore l'ancienne garde ; aucun « Dépôts tenus » ne le nomme, et A y a écrit en dernier (07/12) : dis-le s'il n'est pas à toi. `prospera-microfinance-service` est dans le même cas, sans titulaire écrit.
  - **À reprendre** de `dossier-service`, `dev` `bb1f282` (#81), à l'octet : `src/common/guards/ip-throttler.guard.ts` et sa spec. Puis, sur le même modèle : `limiteUtilisateur` dans `configuration.ts` (`THROTTLE_LIMIT_UTILISATEUR`, défaut 600), la variable dans `env.validation.ts` et `.env.example`, le commentaire d'`app.module.ts`, et `test/debit.e2e-spec.ts` (seul le chemin de la `JwtStrategy` change). `THROTTLE_LIMIT` (100) garde son nom : c'est la limite par IP.
  - **Ce qui casse au portage** : tout test qui monte `IpThrottlerGuard` seul (`throttler-proxy.e2e-spec.ts`, `cors.e2e-spec.ts`) doit fournir `ConfigService`, sinon Nest ne démarre pas. Un service sans `limiteUtilisateur` refuse de démarrer : c'est voulu.
  - Décision : `architecture-debit-par-utilisateur-2026-12-23.md`. Preuve à refaire chez vous : la spec, l'e2e du service, et ses limites `@Throttle` inchangées.
- **→ C (2026-12-23, santé Kafka ; consigne de l'utilisateur : corriger à la source) : un service démarré sans Kafka ne publie plus rien jusqu'au redémarrage.** — ouverte. Le client de Confluent 1.11 refuse un second `connect()` sur le même producteur (« Connect has already been called elsewhere ») : après une connexion ratée, il en faut un neuf. Aucun essai sur un vrai broker à ce jour, le constat vient du code (`_producer.js:657` et `:689`).
  - `balance-service`, `bilan-service`, `prospera-fiscal-service`, `src/kafka/kafka-producer.service.ts` et `.spec.ts` : reprendre `prospera-paiement-service` `b2af89d` (#142, brouillon) : `.catch` de `ensureConnected()` qui recrée `this.producer`, drapeau `arrete`, et les deux tests « une connexion ratée fait un producteur neuf » et « après l'arrêt, un envoi est refusé ». Le démarrage n'y attend déjà plus la connexion.
  - `prospera-cabinet-service`, `prospera-paie-service`, `src/kafka/outbox/producteur-kafka.service.ts` (même défaut, fichier identique dans ces dépôts, sans spec) : reprendre `connecter()`, `enVol` et `arrete` de `prospera-comptabilite-service` `90b45dc`, même chemin.
  - À la passe Docker : démarrer le service sans Kafka, laisser échouer la connexion, démarrer Kafka ; l'événement de l'outbox part sans redémarrage.
- **→ D (2026-12-23, santé Kafka ; consigne de l'utilisateur : corriger à la source) : un service démarré sans Kafka ne publie plus rien jusqu'au redémarrage.** — ouverte. Le client de Confluent 1.11 refuse un second `connect()` sur le même producteur (« Connect has already been called elsewhere ») : après une connexion ratée, il en faut un neuf. Aucun essai sur un vrai broker à ce jour, le constat vient du code (`_producer.js:657` et `:689`).
  - `document-service`, `prospera-assurance-service`, `prospera-notification-service`, `src/kafka/kafka-producer.service.ts` et `.spec.ts` : reprendre `prospera-paiement-service` `b2af89d` (#142, brouillon) : `.catch` de `ensureConnected()` qui recrée `this.producer`, drapeau `arrete`, et les deux tests « une connexion ratée fait un producteur neuf » et « après l'arrêt, un envoi est refusé ». **Document et assurance attendent aussi la connexion dans `onModuleInit`** : sans Kafka, elle retient tout le démarrage ; reprendre `onModuleInit` de paiement et son test « STORY-950 ».
  - `prospera-sinistres-service`, `prospera-liaison-assureur-service`, `prospera-ventes-service`, `reseau-service`, `src/kafka/outbox/producteur-kafka.service.ts` (même défaut, fichier identique dans ces dépôts, sans spec) : reprendre `connecter()`, `enVol` et `arrete` de `prospera-comptabilite-service` `90b45dc`, même chemin.
  - `prospera-notification-service` porte aussi le client admin gardé de `/health` : reprendre `src/health/indicators/client-admin-kafka.ts` et sa spec à l'octet (comptabilité `90b45dc`), puis le diff de `kafka.health.ts`.
  - À la passe Docker : démarrer le service sans Kafka, laisser échouer la connexion, démarrer Kafka ; l'événement de l'outbox part sans redémarrage.
- **→ A (2026-12-23, STORY-1310 ; ta demande du 22/12 dans FE-163, « la session n'expose aucun droit ») : lire `GET /api/v1/moi/droits?organisationId=<org du jeton>` à l'ouverture de la session.** — ouverte. La route existe déjà dans auth et dans les types du front (`src/types/api/auth.ts`) : il n'y a pas de backend à attendre pour la comptabilité.
  - Les droits de l'utilisateur sont **`droits` ∪ `droitsHorsJeton`** : `comptabilite:ecriture:valider` et `comptabilite:ecritures:exporter` sont dans le second. Ne pas les chercher dans `perms[]` du jeton, qui ne porte pas les droits de la comptabilité.
  - Relire quand le `dv` du jeton dépasse celui de la réponse, et après un 403. Une seule lecture par session, pas par écran : auth limite chaque adresse IP à 100 requêtes par minute.
  - Ces droits valent pour l'organisation, pas par dossier : l'affectation à un dossier reste jugée par chaque service. Si la lecture échoue, ne rien griser et laisser le service répondre 403.
- **→ D (2026-12-23, STORY-1310, pour ia #41, STORY-1282 et FE-192) : les onze droits `automatisations:*`.** — ouverte jusqu'à la fusion d'auth. #41 garde ses codes et lit `perms[]`, **sauf pour un geste** :
  - ⚡ **La garde de `automatisations:autorite:fixer`** (arbitrage du PO, point 16) lit `GET /moi/droits` à chaque geste, avec le jeton de l'appelant, sans cache ; refus si le droit n'est pas dans `droits` ou si auth ne répond pas. Avec son test : un ancien dirigeant, jeton encore valide et droit dans `perms[]`, est refusé.
  - Le dirigeant, en deux phrases : `automatisations:autorite:fixer` est au dirigeant enregistré de l'organisation, sinon à son fondateur, tant qu'il est associé ou administrateur du cabinet. Il ne vient d'aucun rôle, et sans dirigeant connu personne ne l'a.
  - FE-192 : `GET /moi/droits` dit qui fixe l'autorité, ou pourquoi personne ne le peut (`dirigeant { etat, nom? }`) ; les cinq états et leurs phrases sont dans `stories/STORY-1310.md`. Ne pas proposer de donner le droit à un associé.
  - Le manifeste `automatisations` n'en déclarait que quatre : STORY-1314 ajoute les sept autres et la copie au catalogue.
  - STORY-1282 : `arbitrage:decider` n'est vérifié par aucune garde dans `MNV-1282` (`ef6239f`). À poser, avec la portée du collaborateur (ses propres dossiers), avant d'ouvrir l'écran.
- **→ D (2026-12-23, STORY-1310, console `frontend-admin-panel`) : la page `/accept-invitation?token=…` de l'opérateur invité.** — ouverte. Elle n'existe sur aucune branche. Jusqu'ici l'e-mail menait à une route `POST` de l'API : 404. Le lien mène maintenant à la console. La page demande le mot de passe et appelle `POST /auth/accept-invitation` (jeton refusé : 400 générique ; `enrolementRequis` : la seconde étape). Même forme que la page du cabinet.
- **→ D (2026-12-23, STORY-1316, notification-service) : trois modèles système, à fusionner AVANT la PR d'auth.** — ouverte. E-mails, fr et en, appelant `auth-service` seul ; ni lien, ni code, ni mots de l'opérateur ; variables toutes en texte ; signature commune.
  - **`dirigeant-change-nouveau`**, sous l'identité de l'organisation, variables `nom`, `organisationNom`.
    - fr, libellé « Nouveau dirigeant enregistré » ; objet « Vous êtes le dirigeant enregistré de {{organisationNom}} » ; corps « Bonjour {{nom}},⏎⏎Le support de Prospera vous a enregistré comme dirigeant de {{organisationNom}}.⏎Vous seul pouvez maintenant fixer ce que l'automatisation peut faire et donner le droit de consentir.⏎⏎Si vous n'avez rien demandé, appelez le support sans attendre. »
    - en, libellé « New registered manager » ; objet « You are the registered manager of {{organisationNom}} » ; corps « Hello {{nom}},⏎⏎Prospera support has registered you as the manager of {{organisationNom}}.⏎Only you can now set what automation may do and grant the right to consent.⏎⏎If you did not ask for this, call support without delay. »
  - **`dirigeant-change-ancien`**, sous l'identité de l'organisation, variables `nom`, `organisationNom`. Il ne nomme pas le nouveau : la personne peut avoir quitté le cabinet.
    - fr, libellé « Dirigeant remplacé » ; objet « Vous n'êtes plus le dirigeant enregistré de {{organisationNom}} » ; corps « Bonjour {{nom}},⏎⏎Le support de Prospera a enregistré un autre dirigeant pour {{organisationNom}}.⏎Vous ne pouvez plus fixer ce que l'automatisation peut faire, ni donner le droit de consentir.⏎⏎Si vous n'êtes pas d'accord, ou si cela vous surprend, appelez le support sans attendre. »
    - en, libellé « Manager replaced » ; objet « You are no longer the registered manager of {{organisationNom}} » ; corps « Hello {{nom}},⏎⏎Prospera support has registered another manager for {{organisationNom}}.⏎You can no longer set what automation may do, nor grant the right to consent.⏎⏎If you disagree, or if this surprises you, call support without delay. »
  - **`dirigeant-change-operateur`**, sous l'identité de la **plateforme** (aucune organisation), variables `nom`, `operateur`, `organisationNom`, `ancien` (`-` quand il n'y en avait pas), `nouveau`, `motif` (libellé).
    - fr, libellé « Dirigeant changé par un opérateur » ; objet « Le support a changé le dirigeant de {{organisationNom}} » ; corps « Bonjour {{nom}},⏎⏎{{operateur}}, opérateur de la plateforme, a changé le dirigeant de {{organisationNom}}.⏎Ancien : {{ancien}}⏎Nouveau : {{nouveau}}⏎Motif : {{motif}}⏎⏎Les preuves écrites sont au journal d'administration de l'organisation.⏎⏎Si ce geste vous surprend, appelez {{operateur}} sans attendre. »
    - en, libellé « Manager changed by an operator » ; objet « Support changed the manager of {{organisationNom}} » ; corps « Hello {{nom}},⏎⏎{{operateur}}, a platform operator, changed the manager of {{organisationNom}}.⏎Previous: {{ancien}}⏎New: {{nouveau}}⏎Reason: {{motif}}⏎⏎The written evidence is in the organisation's administration log.⏎⏎If this surprises you, call {{operateur}} without delay. »
- **→ D (2026-12-23, STORY-1316, console) : « Changer le dirigeant » dans la fiche d'un cabinet.** — ouverte. Lire `GET /admin/organizations/{id}/dirigeant`, choisir dans `designables`, puis `PUT` (contrat du 23/12). Si un « prévenu » vaut `false`, le dire : l'opérateur appelle la personne. À livrer avant l'écran de l'autorité (FE-192).
  **Texte de l'écran, après l'arbitrage 19** : avant le formulaire, « L'ancien dirigeant est-il d'accord ? ». Accord écrit, ou acte de décès : sans délai. Il refuse : 72 heures après l'e-mail d'annonce. Il ne répond pas : 7 jours et deux appels à deux jours différents. « Parti ou suspendu ne dispense pas du délai. » Sous « précision » : « Écrivez les preuves vues, la nature et la date de l'acte, l'accord ou non de l'ancien dirigeant. Jamais un numéro de pièce. » Lien vers la procédure du support.
- **→ A (2026-12-23, STORY-1316) : un acte de plus dans la piste de « Sécurité du cabinet ».** — ouverte. `DIRIGEANT_CHANGE` : « Le support de Prospera a enregistré {nom} comme dirigeant du cabinet », avec le motif (`motifDirigeant`) et la précision. Un acte inconnu ne doit pas casser la liste.
- **→ D (2026-12-23, STORY-1310, console) : la page `/confirmer-adresse?token=…` de l'opérateur qui change son adresse.** — ouverte. `POST /auth/confirm-email-change`, corps `{ token }` (200 ; 400 lien refusé ; 409 adresse prise), sur un clic, jamais au chargement. Après 200, toutes ses sessions sont fermées : renvoyer à la connexion. B change le lien quand tu donnes le SHA.
- **→ A (2026-12-23, STORY-1310, liens des e-mails de compte) : quatre points.** — ouverte.
  - `/espace/invitation` n'est que sur `fe-168` : le lien du client l'ouvre dès sa fusion. `/verify-email` et `/accept-invitation` sont déjà sur `dev` : rien à faire.
  - ⚡ Corrigé le 23/12, à ta demande : deux pages, `/confirmer-adresse?token=…` (application) et `/espace/confirmer-adresse?token=…` (client d'un cabinet, sans marque Prospera). Elles appellent `POST /auth/confirm-email-change`, corps `{ token }` (200 ; 400 lien refusé ; 409 adresse prise). **Le `POST` part sur un clic, jamais au chargement** : une messagerie peut aussi exécuter la page.
  - `/verify-email`, déjà en service, passe à `POST /auth/verify-email` (même corps ; 200, 400), sur un clic elle aussi : aujourd'hui elle appelle au chargement (`use-verify-email.ts`). Donne le SHA de ces trois pages : B retire alors les deux `GET` et change le lien.
  - `prospera-recette/docker-compose.recette.yml`, service `auth-essai`, lignes 348 et 349 : `/reset-password` n'existe dans aucun front, mettre `/reinitialiser-mot-de-passe`. Les bases des fronts en découlent, rien d'autre à poser.
- **→ D (2026-12-22, STORY-1207 ; arbitrages du PO du 22/12, points 1 et 2) : deux lignes à la fiche 1207, à vérifier à l'intégration de document-service #58.** — ouverte.
  - `DELAI_DEPASSE` se rejoue plus tard, avec la même clé (D-1207-4) ; il n'arrête pas le lot : les autres pièces continuent. Le délai du port reste à 10 s par défaut (D-1271-15).
  - La ligne `piece/lecture@1` repasse `BIENTOT` (pack 2026.10) : 1207 lira `CAPACITE_BIENTOT` jusqu'à la preuve sur un vrai modèle de vision (lot 11). L'état est déjà dans la fiche : rien à coder.
- **→ D (2026-12-23, FE-166, notification-service) : un troisième modèle système, `second-facteur-reinitialise-support-operateur`, à fusionner AVANT la PR d'auth, avec les deux autres** — ouverte. E-mail, fr et en, appelant `auth-service` seul, **sous l'identité de la plateforme** (aucune organisation), ni lien, ni code, ni mots de l'opérateur. Il part à chaque autre `PLATFORM_ADMIN` actif. Variables, toutes en texte : `nom` (qui reçoit), `operateur` (qui a fait le geste), `membre`, `organisationNom`, `motif` (libellé), `associesEmpeches` (un nombre, `0` hors dérogation).
  - **fr**, libellé « Double authentification réinitialisée par un opérateur » ; objet : « Le support a réinitialisé la double authentification de {{membre}} » ; corps : « Bonjour {{nom}},⏎⏎{{operateur}}, opérateur de la plateforme, a réinitialisé la double authentification de {{membre}} ({{organisationNom}}).⏎Motif : {{motif}}⏎Autres associés déclarés empêchés : {{associesEmpeches}}⏎⏎Les preuves écrites par l'opérateur sont au journal d'administration de l'organisation.⏎⏎Si ce geste vous surprend, appelez {{operateur}} sans attendre. Si cette personne n'en est pas l'auteur, faites suspendre les deux comptes. » puis la signature commune.
  - **en**, libellé « Two-factor authentication reset by an operator » ; objet : « Support reset the two-factor authentication of {{membre}} » ; corps : « Hello {{nom}},⏎⏎{{operateur}}, a platform operator, reset the two-factor authentication of {{membre}} ({{organisationNom}}).⏎Reason: {{motif}}⏎Other partners reported as locked out: {{associesEmpeches}}⏎⏎The evidence written by the operator is in the organisation's administration log.⏎⏎If this surprises you, call {{operateur}} without delay. If they did not do it, have both accounts suspended. » puis la signature commune.
  - Console : lire `operateursPrevenus` comme `associesPrevenus` (point 4 de la demande ci-dessous).
- **→ D (2026-12-23, FE-166, notification-service) : un second modèle système, `second-facteur-reinitialise-support-associe`, à fusionner AVANT la PR d'auth, avec le premier** — ouverte. E-mail, fr et en, variables `nom` (l'associé qui reçoit) et `membre` (la personne réinitialisée), appelant `auth-service` seul, sous l'identité de l'organisation ; ni lien, ni code, ni motif, ni mots de l'opérateur. Il part aux autres associés du cabinet, cités ou ignorés par le support. Il doit dire : « Le support de la plateforme a réinitialisé la double authentification de {{membre}}. Si vous n'êtes pas bloqué, ou si cette demande vous surprend, appelez-nous sans attendre. » Sans ce modèle, l'e-mail serait refusé et la fraude passerait sans témoin.
- **→ D (2026-12-23, FE-166, console `frontend-admin-panel`) : le geste du support quand le cabinet a d'autres associés** — ouverte, complète le (3) de la demande du 22/12. (1) Sur `409 UN_ASSOCIE_PEUT_AGIR`, afficher les noms de `associes[]` et leur dernière activité, et la phrase « Ce cabinet a un associé qui peut le faire. Le support n'agit que si chacun d'eux vous a dit lui-même qu'il est bloqué. » (2) Puis une zone de texte **par associé cité** (20 à 200 caractères, vide au départ), pas de case à cocher ni de texte recopié d'un associé à l'autre ; renvoyer le même appel avec `associesEmpeches[] { userId, preuve }` et un **code neuf** de l'opérateur. (3) Dire les refus `422 ASSOCIES_EMPECHES_INCOMPLETS` (la liste a pu changer : reprendre `associes[]` de la réponse) et `409 DEROGATION_DEJA_UTILISEE`. (4) Après le geste, afficher `associesIgnores[]`, et prévenir si `membrePrevenu` ou `associesPrevenus` vaut `false`. (5) Phrase d'aide sous « précision » : « Dites les preuves vues, par exemple : rappel au numéro du dossier, CNI vue en visio. Jamais un numéro de pièce : le cabinet lit ces mots. » Procédure : `coordination/procedure-support-second-facteur-2026-12-23.md`.
- **→ D (2026-12-22, FE-166, notification-service) : un modèle système `second-facteur-reinitialise-support`, à fusionner AVANT la PR d'auth** — ouverte. E-mail, fr et en, variables `nom` et `motif`, appelant `auth-service` seul, sous l'identité de l'organisation ; ni lien, ni code. Le modèle `second-facteur-reinitialise` ne convient pas : il dit « {{auteur}}, associé de votre cabinet », ce qui serait faux, et renvoie au cabinet un associé qui y est seul. Il doit dire : le support de la plateforme a réinitialisé la double authentification ; le motif ; les sessions sont fermées ; la prochaine connexion demandera le mot de passe puis une nouvelle activation ; si le membre n'a rien demandé, changer son mot de passe et écrire au support sans attendre. Sans ce modèle, l'e-mail serait refusé et le membre ne serait pas prévenu.
- **→ D (2026-12-22, FE-166, console `frontend-admin-panel`) : la seconde étape de la connexion, puis le geste du support** — ouverte. (1) La console ne lit pas `secondFacteurRequis` sur `POST /auth/login` : un opérateur qui active sa double authentification ne pourrait plus y entrer. À faire **avant** qu'un opérateur l'active. (2) Un écran d'activation pour l'opérateur (`/users/me/second-facteur`). (3) Sur la fiche d'une organisation, « Réinitialiser la double authentification » d'un membre : motif, précision, code de l'opérateur. Le relais du BFF (à B) sera écrit quand l'écran est placé.
- **→ C (2026-12-22, FE-162, non bloquant) : `importId` sur `LigneReleveResponseDto`** (`GET /dossiers/{d}/tresorerie/{compteId}/releves`, balance-service, STORY-1156), pour que la pièce d'une écriture née d'une ligne de relevé nomme le lot importé. La comptabilité le lit déjà s'il est servi ; à défaut elle nomme le compte de trésorerie. Pour ton rapprochement du relevé avec le journal 5520xx : l'écriture porte l'identifiant exact de la ligne (`fait.type` `LIGNE_DE_RELEVE`, `fait.id`). — ouverte.
- **→ C (2026-12-22, STORY-1273) : clause C11 du manifeste `comptabilite` pour `dossier/sante@1`** (finalité proposée `sante-dossier`, D-1273-13 : pas `sante` seul, pour ne pas se confondre avec la santé des personnes de 1247), ligne de commentaire « STORY-1273 : le score de santé du dossier client (FE-182, cabinet seulement), portée `DOSSIER` » ; l'appelant est l'écran FE-182 (A) via le BFF, qui agrège les cinq variables. B passe alors la ligne du pack à `EN_SERVICE` et recopie le manifeste (catalogue, ia-service). Rien à coder chez C. — servie le 22/12 (PR #1707).
- **→ D (2026-12-21, STORY-1271 fusionnée, ia #36, dev `98d666e`) : ce que 1207 lit ne change pas, sauf deux points.** — ouverte.
  - Portée `DOSSIER` : `dossierId` obligatoire dans la demande (sinon `422 DOSSIER_REQUIS`). La ligne du pack est `BIENTOT` : le port rend `200 CAPACITE_BIENTOT` jusqu'à la clause C11 de `comptabilite`.
  - Délai (D-1271-15) : sur processeur, un modèle de vision met plus de 100 s ; le port borne à `IA_REPONSE_DELAI_MAX_MS` (10 s par défaut). Prévoir l'appel hors du chemin de l'utilisateur (le lot de pièces) et lire `MODELE_INDISPONIBLE` / `DELAI_DEPASSE` comme « la pièce reste à saisir ».
- **→ C (2026-12-22, STORY-1272) : clause C11 du manifeste `missions` pour `cabinet/redaction-sourcee@1`** (finalité `redaction-sourcee`, convention finalité = code, accord de B du 22/12), quand `missions` (FE-190, lettre de mission, honoraires, courriers) appelle la capacité ; B passe alors la ligne du pack à `EN_SERVICE` et recopie le manifeste (catalogue, ia-service). Rien à coder chez C pour la clause. La reformulation d'une clause est une **proposition** que `missions` rejoue contre sa règle commune (`verifierModeleDuCabinet`, segment verrouillé, `LETTRE_VARIABLE_MANQUANTE`), jamais appliquée seule. — servie le 22/12 (PR #1701).
- **→ C (2026-12-21, STORY-1271) : clause C11 du manifeste `comptabilite` pour `piece/lecture@1`** (finalité `lecture-pieces`), quand `document-service` (D, 1207) l'appelle ; B passe alors la ligne du pack à `EN_SERVICE`. Rien à coder chez C. — servie le 21/12 (PR #1696).
- **→ B / poste 1 (2026-12-19, STORY-1271) : ajouts à la passerelle de 1268 et au port de 1246, annoncés AVANT la PR.** — servie le 21/12 (ia #36, dev `98d666e`) : ajouts relus au rebase, ligne au pack 2026.4 (`contrats-ia-v9`), `LLM_MODELES_CAPACITES` passé aux deux profils de la pile.
  - Fichiers de B touchés, tous en ajout : `passerelle/client.ts`, `passerelle/configuration.ts`, `passerelle/passerelle.service.ts`, `capacites/fiche.ts` (champ `vision` facultatif), `propositions/port.service.ts` (un appel avant la règle, seulement si la fiche a `vision`), `main.ts` (limite du corps JSON). À relire au rebase ; les mêmes lignes de `ia.module.ts` que #13, #19, #20, #21 et 1252.
  - À faire à l'inscription (1248) : ligne `piece/lecture@1` au pack cabinet et `LLM_MODELES_CAPACITES` à poser par l'exploitant pour allumer la lecture.
- **→ B / poste 1 (2026-12-19, STORY-1272) : trois choses à l'inscription, aucun fichier de B touché.** — servie (ia #44, D-1272-14, -16, -17).
  - Après 1248 : ligne `cabinet/redaction-sourcee@1` (module `missions`, à confirmer) au pack cabinet et `ficheRedactionSourcee(service)` au catalogue.
  - Après 1249 : lier `ANCRAGE_REDACTION` à `AncrageLegal` (`{ provide: ANCRAGE_REDACTION, useExisting: AncrageLegal }`, `ModuleAncrage` importé) ; tant que ce n'est pas fait, la note à l'OTR ne cite aucun article (`ANCRAGE_INDISPONIBLE`).
  - Après 1271 : un crochet `verifier(texte, donnees)` facultatif sur `GabaritDeRedaction` (contrôle du texte d'un modèle contre les phrases sourcées, D-1272-7).
- **→ C (2026-12-17) : clause C11 du manifeste `declarations` pour deux capacités d'IA (STORY-1276, 1277)** — servie le 21/12 (PR #1696).
  - Ajouter à `manifestes/declarations.manifest.ts` : `ia: { capacites: ['fiscal/controle-fiscal@1', 'fiscal/optimisation-fiscale@1'], finalites:
    ['controle-fiscal', 'optimisation-fiscale'] }` (forme de `comptabilite.manifest.ts`, STORY-1279), version mineure.
  - Ensuite B passe les deux lignes du pack cabinet de `BIENTOT` à `EN_SERVICE` et recopie le manifeste (catalogue, ia-service). Rien à coder chez C.
- **→ D (2026-12-17) : 1248 fusionnée (`prospera-ia-service` #14, dev `458feda`, `contrats-ia-v5`)** — ouverte.
  - Vos deux capacités sont servies sans l'essai : `CAPACITES_METIER` = imputation, lettrage. Une organisation est
    servie si `ia` et `comptabilite` sont en service dans son état publié, si le jeton porte le droit de la fiche, et
    si la demande porte `module: 'comptabilite'`.
  - Copier `contrats-ia-v5` côté comptabilité (`dossierId` accepté) ; lire `200 { etat: 'RIEN_A_PROPOSER', motif }`
    comme « source suivante » ; une règle sans proposition peut rendre `rienAProposer(motif)` (`capacites/fiche.ts`).
  - Une nouvelle capacité de D entre dans `CAPACITES_METIER` (une ligne) et dans `packs/cabinet.pack.json` (plateforme).
  - Débloquée par : ia-service #14.
- **→ A (2026-12-17) : catalogue et file filtrée (`prospera-ia-service` #14, dev `458feda`)** — ouverte.
  - Route `GET /api/v1/ia/{organisationId}/capacites` (`catalogue.schema.json`) : lignes `EN_SERVICE`, `BIENTOT`
    (bouton « bientôt », Copilot), `PLUS_TARD`.
  - États neufs du port : `RIEN_A_PROPOSER`, `CAPACITE_BIENTOT` ; refus `IA_NOT_ENTITLED`, `ABONNEMENT_EXPIRE`.
  - La file « à valider » est limitée aux dossiers du collaborateur (FE-181 AC-6) ; `TENANT_ADMIN` voit tout.
  - Types à régénérer depuis `openapi.json`. Débloquée par : ia-service #14.

- **→ A (2026-12-16) : garde-fous servis par `prospera-ia-service` #6 (`90b6f5b`), `contrats-ia-v4`** — ouverte.
  - La réponse du port peut être `200 { etat: 'NON_SOURCEE', motif }` : une proposition sans provenance n'est ni rendue
    ni dans la file (FE-181 AC-3 tenu par le serveur). L'écran la traite comme les autres états : rien à afficher.
  - Une capacité de langage peut rendre `422 SANTE_HORS_INSTANCE`.
  - Le motif de repli `CHIFFRE_NON_SOURCE` s'affiche avec la mention, comme les autres motifs.
  - Types à régénérer depuis `openapi.json`. Fiche : `stories/STORY-1247.md`.
- **→ D (2026-12-16) : 1247 fusionnée (`prospera-ia-service` dev `90b6f5b`)** — ouverte.
  - Rebaser `MNV-1279-capacite` et `MNV-1280-capacite`.
  - `capacites/fiche.ts` porte trois champs facultatifs : `effets`, `touchePersonne`, `revueJuridique`. Une fiche sans
    `effets` est servie `JURIDIQUE_OU_FINANCIER`.
  - Pour 1281 : copier `contrats/ia/objets-interdits.json` (plateforme, étiquette `contrats-ia-v4`) dans le chargeur
    des types d'action.
  - Une proposition `ANALYSE` ou `LANGAGE` sans `sources`, ou une `REGLE` sans `regleAppliquee`, rend `NON_SOURCEE`.

- **→ A (2026-12-16) : mention du repli de la passerelle (`prospera-ia-service` #3, `a7bad9f`)** — **ouverte**. Une
  proposition d'une capacité de langage porte `contenu.redaction` (`redaction.schema.json` @1) ; quand
  `mode: GABARIT`, afficher `contenu.redaction.mention` (« Rédigé sans modèle de langage : version simplifiée ») près du
  texte (1254, 1272) ; `origine: LANGAGE` et `versionLangage` disent qu'un modèle a rédigé. Fiche : `stories/STORY-1268.md`.
- **→ A (2026-12-16) : file « à valider » débloquée par `prospera-ia-service` #2 (`def6b1d`)** — FE-181 et FE-182 :
  `GET /api/v1/ia/{organisationId}/propositions/a-valider?limite=&apres=` (`PROPOSEE` non échues que l'utilisateur a
  le droit de voir, la plus pressée d'abord, `total` et curseur `suivant`) et `GET …/propositions/{propositionId}` ;
  types à générer de `openapi.json`. Le geste accepter / modifier / rejeter passe par la route du **module
  consommateur** (`vocabulaire`, `capacite`, `objetRef` disent lequel), qui publie `ia.proposition.decidee@1` : `ia`
  n'a pas de route de décision (AD-41). Pour s'essayer : `IA_CAPACITE_ESSAI=ACTIVE` sert `essai/parite@1`.
- **→ D (2026-12-16) : contrat de proposition servi par `prospera-ia-service` #2 (`def6b1d`), `contrats-ia-v2`** —
  1279 → 1281 : déclarer la capacité au manifeste (clause C11, croisée par 1248) ; demander par
  `POST /api/v1/ia/{organisationId}/propositions` avec le jeton de l'utilisateur ; garder la décision humaine et
  publier `ia.proposition.decidee@1` (`MODIFIEE` exige `valeurRetenue`, `MANDAT` exige `mandatId`) ; lire
  `ia.proposition.statut.change@1`. La capacité elle-même (fiche et règle N0) s'ajoute dans
  `src/modules/ia/capacites/` : à demander à B, ou par passation limitée à ce dossier.
- **→ A (2026-12-15) : AP-53 débloquée par `auth-service` #75 (`155e95f`) et `admin-panel` #55 (`4dc40f3`)** — le BFF sert les six
  routes `GET|PUT|DELETE|POST /api/v1/admin/referentiels/social-tg[…]` (corps opaques, refus `SOCIAL_*`, `CONFLIT_CONCURRENT`,
  `DROIT_INSUFFISANT` relayés tels quels ; 503 si l'amont tombe) ; le droit `referentiel-social:publier` entre dans `perms[]` du
  jeton de `PLATFORM_ADMIN` (écritures) ; sans lui la console lit (`catalog:read`) et ne publie rien. Les types viennent du contrat
  de `prospera-paie-service` (STORY-1267), le BFF n'a pas de cliché pour ces corps.

- **→ C (15/12, relais de A) : `balance-service` — trois demandes de A, désormais à C** (`balance-service` est à C depuis le 09/12, voir
  « Passations ») — **ouvertes, non bloquantes**. Texte d'origine dans le journal de A : (1) « → B (28/11, FE-084) » : la lignée des
  versions d'une balance (« nouvelle version, d'origine Inventaire ») n'a ni route de lecture ni écran, à ranger avec FE-125 ;
  (2) « → B (11/12, FE-084, `prospera-balance-service`) » : aucune route ne rend l'auteur d'une version de balance (`createdBy`),
  ni `derniereSaisie` ; (3) « → B (11/12, FE-116, `prospera-balance-service`) » : la date limite de dépôt d'une société au réel
  n'est jamais servie (`DATE_LIMITE_INDETERMINABLE`), l'échéance `FORME_JURIDIQUE` du paquet n'étant pas constatable dans le
  read-model de balance-service alors que fiscal-service l'applique (STORY-316). B n'écrit pas dans le journal de A ni dans celui de C.

- **→ D (09/12, STORY-1198) : `auth-service` — la garde des comptes Money Vibes d'une instance sur site** — **non
  bloquante pour le code, à placer par D** (spine du moteur AD-20 ; PRD FR-23, décision du PO du 10/11 : les comptes Money
  Vibes de la console qui tourne sur l'instance sont **fermés par défaut**, le client les ouvre pour une durée bornée).
  L'agent tient cette ouverture (STORY-1198 : `GET /support` de l'exécuteur, `comptesMoneyVibes` : `{ etat: OUVERT | FERME,
  jusqua }`, commandes `COMPTES_MONEY_VIBES_*` revérifiées par `instance:support:ouvrir`). Demandé : sur une instance **sur
  site**, `auth-service` refuse la connexion et le rafraîchissement d'un compte de plateforme (rôles `PLATFORM_*`) quand
  l'ouverture est `FERME` ou échue ; code de refus au choix de D. Le chemin réseau de `auth-service` vers l'exécuteur
  n'existe pas encore (il viendra avec les commandes d'AD-37) : D peut prévoir la lecture derrière un port, fermé par défaut.
- **→ D (09/12, STORY-1195) : `notification-service` — le modèle `fin-de-maintenance` au périmètre de `centrale-service`**
  — **non bloquante pour le code, à placer par D**. La centrale prévient le DG d'une instance figée (et Money Vibes) 90 jours
  avant la fin de maintenance de sa majeure (spine du moteur AD-30 ; EPIC-152 ; plan §6, l. 434). Demandé : (1)
  `'centrale-service': ['instance-silence', 'correctif-securite', 'fin-de-maintenance']` dans `PERIMETRE_DES_APPELANTS` ;
  (2) le modèle système `fin-de-maintenance` (e-mail, `fr` et `en`), variables (chaînes) `instanceId`, `version` (x.y.z
  en service), `majeure`, `finMaintenance` (AAAA-MM-JJ), `joursRestants` (entier ≥ 0), `miseAJour` (AAAA-MM-JJ : la fin de
  la couverture des mises à jour de la licence) ; ni lien, ni secret, ni `organisationId`. Appel inchangé (route directe
  `POST /api/v1/service/envois`, jeton de service de la centrale, `canal: 'email'`), clé d'idempotence
  `fin-de-maintenance-<instanceId>-<finMaintenance>-<DG|MONEY_VIBES>`. D'ici là, l'envoi reste `HORS_PERIMETRE`, rejoué à
  chaque tour (D-1195-7, patron de D-1194-11) : l'alerte est au ticket de Money Vibes, l'e-mail part au premier tour qui
  suit la fusion de D. Peut se servir avec `correctif-securite` (1193), dans la même PR.
  — **SERVIE par D (09/12)** : notification-service #107, `dev` `f25bee2` (périmètre `centrale-service` = `instance-silence`, `correctif-securite`, `fin-de-maintenance`) ; docs de D #1401 (`main` `2b102a0`). **Concordance vérifiée par B le 09/12** (lecture, centrale `dev` `cbdcd3c` face à notification `f25bee2`) : nom du modèle, route `POST /api/v1/service/envois`, corps (`cleIdempotence`, `cle`, `canal: email`, `langue`, `destinataire`, `variables[{nom, valeur}]`), les 6 variables (`instanceId`, `version`, `majeure`, `finMaintenance`, `joursRestants`, `miseAJour`) identiques des deux côtés, destinataires DG et Money Vibes, réponse (200 = ENVOYE ; 4xx = REFUSE final, `APPELANT_HORS_PERIMETRE` rejoué ; 5xx/réseau = panne rejouée) : aucun écart, aucun changement côté centrale. Tests de la centrale rejoués (maintenance, D-1195-7 : 31 tests verts sur les trois fichiers, sans Docker).
- **→ D (09/12, STORY-1193) : `notification-service` — le modèle `correctif-securite` au périmètre de `centrale-service`**
  — **non bloquante pour le code, à placer par D**. Money Vibes prévient le DSI d'une instance (et elle-même, qui l'appelle)
  qu'un correctif de sécurité lui est annoncé (spine du moteur AD-31 ; FR-19 ; plan §6, l. 434). Demandé : (1)
  `'centrale-service': ['instance-silence', 'correctif-securite']` dans `PERIMETRE_DES_APPELANTS` ; (2) le modèle système
  `correctif-securite` (e-mail, `fr` et `en`), variables (chaînes) `instanceId`, `version` (x.y.z), `niveauCorrectif`,
  `avis`, `critique` (`OUI` | `NON`), `cvss` (ex. `9.8`), `exploitee` (`OUI` | `NON`), `annonceLe` (ISO 8601 UTC) ; ni
  lien, ni secret, ni `organisationId`. Appel inchangé (route directe `POST /api/v1/service/envois`, jeton de service de la
  centrale, `canal: 'email'`), clé d'idempotence `correctif-securite-<instanceId>-<version>-<niveauCorrectif>-<DSI|MONEY_VIBES>`.
  D'ici là, l'envoi reste `REFUSE` (vu à `GET /api/centrale/v1/correctifs`) et `prevenuLe` vide : l'horloge de 72 heures
  de 1194 ne part pas. Demandée à D par message (`moneyvibes-apps-d3`). — **prise par D le 09/12** (sous-session de D,
  sur le modèle de 1191 ; SHA de fusion à relayer). Centrale livrée (#9, `dev` `a7c01ef`) : l'envoi part dès le modèle servi.
  — **SERVIE par D (09/12)** : notification-service #107, `dev` `a24249e` (périmètre `centrale-service` = `instance-silence`, `correctif-securite`, `fin-de-maintenance`) ; docs de D #1401 (`main` `2b102a0`). **Concordance vérifiée par B le 09/12** (lecture, centrale `dev` `cbdcd3c` face à notification `f25bee2`) : nom du modèle, route `POST /api/v1/service/envois`, corps (`cleIdempotence`, `cle`, `canal: email`, `langue`, `destinataire`, `variables[{nom, valeur}]`), les 8 variables (`instanceId`, `version`, `niveauCorrectif`, `avis`, `critique`, `cvss`, `exploitee`, `annonceLe`) identiques des deux côtés, destinataires DSI et Money Vibes, réponse (200 = ENVOYE ; 4xx = REFUSE final, `APPELANT_HORS_PERIMETRE` rejoué ; 5xx/réseau = panne rejouée) : aucun écart, aucun changement côté centrale. Horloge de 72 h prouvée sans Docker : `test/horloge-correctifs.test.ts` AC-7 (double de notification 403 puis ENVOYE) — `prevenuLe` reste vide en `HORS_PERIMETRE`, se remplit au premier envoi accepté du DSI, échéance +72 h ; 31 tests verts sur correctifs, horloge-correctifs et maintenance.
- **→ D (08/12, STORY-1191) : `notification-service` — `centrale-service` appelant de la route directe, et le modèle
  `instance-silence`** — **non bloquante, à placer par D**. La centrale prévient le DSI d'une instance et Money Vibes quand
  elle n'a rien reçu d'une instance depuis 7 jours (spine du moteur AD-9, AD-40 ; la seule flèche de la centrale vers la
  plateforme est la demande d'envoi). Demandé : (1) `'centrale-service': ['instance-silence']` dans
  `PERIMETRE_DES_APPELANTS` (et la clé dans les messages de service) ; (2) le modèle système `instance-silence` (e-mail, `fr`),
  variables `instanceId`, `dernierContactLe` (ISO 8601), `joursDeSilence` ; ni lien ni secret, pas d'`organisationId`
  (organisation de plateforme) ; (3) un jeton de service pour la centrale (`CENTRALE_NOTIFICATION_JETON` chez elle). Appel :
  `POST /api/v1/service/envois`, `canal: 'email'`, clé d'idempotence `instance-silence-<instanceId>-<alerte>-<DSI|MONEY_VIBES>`.
  D'ici là, l'envoi reste `NON_CONFIGURE` ou `REFUSE` au parc ; l'alerte (le ticket de Money Vibes) ne dépend pas de D. — **servie le 08/12 par D** :
  notification-service **#106** (`dev` `087ac2a`, docs #1334) : modèle `instance-silence` (fr, en), appelant
  `centrale-service`, jeton par une entrée `centrale-service:<jeton ≥ 32 caractères>` dans `JETONS_DE_SERVICE`. La centrale
  est alignée (compose de simulation, README : centrale #8, `ebe6538`).
- **→ D (07/12, STORY-1164) : `notification-service` — consommer `comptabilite.reporting.envoye@1` et prévenir le
  dirigeant** (les comptes client du dossier, comme 1177 ; e-mail, cloche) — **non bloquante, à placer par D** : depuis
  comptabilité #47 (`dev` `6891c62`), l'envoi du reporting d'un mois clos publie ce fait (schéma
  `contrat/schemas/comptabilite.reporting.envoye.v1.json` : dossier, mois, version, envoi, `document { sha256, octets }`,
  trois `messages`, auteur ; ni nom ni adresse). Le PDF est rangé à la GED du dossier (`cible=REPORTING_MENSUEL`,
  `cibleId` = l'envoi). D'ici là, l'envoi reste `DEMANDE`. — **ouverte**.
- **→ C (02/12, STORY-1163) : `fiscal-service` — remplir les feuilles fiscales du dépôt depuis la liasse figée** —
  **non bloquante, à placer par C**. Depuis bilan #212 (`dev` `cb4f08a`), `GET …/versions/{v}/contenu` porte
  `etats.RESULTAT_FISCAL` (cases 10 → 170) et `etats.LIQUIDATION_IS` (A → L) en `montantN` (`null` = non produit),
  les contrôles `RESULTAT_FISCAL_ARTICULE` (E18 du classeur) et `RESULTAT_FISCAL_LIQUIDE` (E21), et un bloc
  `etatsFiscaux` (`statut`, `motif`, synthèse avec acomptes, crédits, solde). Les feuilles « Résultat fiscal » et
  « Liquidation IS_IR_MP » du gabarit `tg-dsf-1.0` peuvent quitter `NON_MODELISEE`. — **servie** par C (STORY-1225,
  fiscal #107, `dev` `786e0d4` ; docs #1322).
- **→ A (02/12, STORY-1163) : information** — `liasse.etatsFiscaux` (`EtatsFiscauxLiasseDto`) sur `GET …/bilan/etats/{id}`
  et `POST …/valider` d'une liasse figée ; `valider` peut rendre `422 ETATS_FISCAUX_INCOHERENTS` (message : contrôle et
  écart) et `503 ETATS_FISCAUX_INDISPONIBLES` (réessayer). Types à régénérer ; aucun écran n'est exigé.

- **→ D (02/12, STORY-1162) : `document-service` — une nature « lettre de recommandations » au plan de classement**
  (dossier annuel, travaux du cabinet) — **non bloquante, à placer par D** : d'ici là, balance range la lettre sous
  `NOTE_DE_SYNTHESE` par `POST /api/v1/ged/cabinet/pieces` au jeton de l'associé (aucun accès neuf).

- **→ D (02/12, ordre « t », STORY-1185) : la recette `scripts/recette/1185` (`prospera-recette`) passe
  `zone-franche-togo@1.1` à `OUVRIR` de `facturation` (D-1185-12)** : depuis le catalogue #126 (`dev` `5379cb9`),
  `facturation` n'a plus de famille et un référentiel nommé part en `422 REFERENTIEL_NOT_APPLICABLE` ; retirer le
  référentiel (et le dépôt de `zone-franche-togo` au registre, devenu inutile) avant de la rejouer. — ✅ **servie par D le 02/12** (prospera-ventes-service **#20**, `dev`
  `7261d5e` ; recette 1185 rejouée sans zone-franche, 6/6 ; stories #1283).
- **→ D (01/12, STORY-1158), pour STORY-1173 : la forme du fichier des écritures** — information. Format
  `prospera-fichier-des-ecritures` 1.0.0 (fiche STORY-1158, « Contrat ») ; le module
  `src/fichier-des-ecritures/format.ts` de la comptabilité porte les colonnes et le lecteur
  (`lireLeFichierDesEcritures`), et `FichiersDesEcrituresService.parEmpreinte` retrouve un fichier exporté par son
  SHA-256 (FE-169, point 5). Une forme neuve changerait la version, jamais le sens de la 1.0.0.
- **→ D (01/12, STORY-1143) : `prospera-ventes-service` — ce que vos faits de vente doivent porter pour devenir des
  écritures (votre STORY-1189)** — **ouverte, non bloquante** (1143 est livrée sans ; fiche STORY-1143, « Comment une
  facture trouve son dossier »). Ajouts **facultatifs** (BACKWARD), sur `facturation.facture.emise@1` et
  `facturation.avoir.emis@1` (et sur le fait d'encaissement que 1144 lira) : (1) **`dossierId`** (24 hexadécimaux), posé
  seulement pour une organisation rattachée par le cabinet de ce dossier — sans lui, la comptabilité garde le fait
  `EN_ATTENTE` `DOSSIER_NON_RATTACHE` et le propose quand vous le republiez avec son dossier ; (2) `client { nom, nif }`
  (`nif` tel qu'imprimé ou `null`) ; (3) sur la **facture** : `lignes[]` de la forme de l'avoir (`ligne`, `articleId`,
  `quantite`, `prixUnitaireHtMineur`, `tauxTvaPourDixMille`, `montantHtMineur`) et `tva[]` par taux
  (`tauxTvaPourDixMille`, `baseHtMineur`, `montantMineur`), comme `Facture.lignes` / `Facture.tva` ; (4) sur chaque ligne
  des deux faits : `nature` ∈ `MARCHANDISES`, `PRODUITS_FINIS`, `PRODUITS_INTERMEDIAIRES`, `PRODUITS_RESIDUELS`,
  `TRAVAUX`, `SERVICES`, `PRODUITS_ACCESSOIRES`, ou `null` (la nature de vente de l'article). Sans (3) et (4), l'écriture
  est proposée incomplète (`IMPUTATION_A_CHOISIR`). Publiez le schéma amendé ; B recopie la copie à l'octet de la
  comptabilité (`contrat/consommes/`) à votre fusion. La preuve de bout en bout de 1189 : un fait avec `dossierId` d'un
  dossier tenu au journal ⇒ `GET …/ecritures?origine=FLUX` le montre au brouillard.

- **→ C (16/12, réponse du PO à D-1142-8, accusé de réception de C le 16/12)** : le texte de l'Acte uniforme prime. Le
  `syscohada-revise@2.5` étant déjà publié (STORY-1227, `e6a01d5`, 08/12), le changement ira dans une **@2.6** portée par C dans
  `bilan-service`, après la fusion de 1233 et 1234 : 2393 passe en `AK` avec 233 ; 2394 et 2395 restent en `AL` si le tableau
  de correspondance du texte le confirme (Fable les cite de mémoire : C vérifie sur la page de l'Acte avant de publier) ; 687
  reste « hors texte » et en `RN` ; la liasse déjà produite (`@2.4`, `@2.5`) ne bouge pas. Voir
  `coordination/arbitrages-po-groupe-B-2026-12-16.md`, point 26. (Remplace la ligne « décision attendue » du 01/12.)
  — ✅ **CLOSE le 17/12, sans publication** (réponse de C, acceptée par B). Le texte qu'invoque l'arbitrage le contredit, et
  l'arbitrage citait les comptes de mémoire :
  - le tableau de correspondance du SYSCOHADA révisé range 2392 et 2393 en `AL`, avec 234, 235 et 238 (p. 1049, D-1227-1) ;
  - la classe 68 ne porte que 681, et `RN` = 697 seul (p. 265) : 687 est sorti du plan depuis la 2.5 (D-1227-4, accepté par
    B en D-1227-7).

  Le texte primant, 2393 reste en `AL` et 687 hors du plan : aucune @2.6 ni @2.7 pour ce point. Un 687 importé bloque la
  liasse au contrôle `COMPTES_NON_AFFECTES`, et le cabinet le reclasse (697, à faire valider par l'expert). Le point 26 de
  l'arbitrage du 16/12 est donc annulé.
- **→ C (2026-11-27, STORY-1131) : information** — D-979-47 est réglé côté catalogue (`fiscalite:*` effectif quand
  `declarations` ou `fiscalite` est ouvert) ; votre alignement du manifeste `declarations` reste à votre prochaine version,
  puis B le recopie. La partie A appelle vos routes d'export C13 sous le jeton du moteur (forme inchangée). Message envoyé.
- **→ D (2026-11-27, STORY-1131) : information** — même relais pour vos exports C13 (bilan, STORY-1140 ; Q-D-18 : le moteur
  seul, conservé). Message envoyé.

- **→ C (2026-11-27, ordre « k », septième suite de STORY-979) : le manifeste `declarations` à aligner dans sa prochaine
  version** — **information, votre choix par défaut** (point 3 de votre demande de 342). Ses huit codes
  (`declarations:obligation:consulter` … `declarations:reglement:preparer` …) ne sont pas ceux que le fiscal vérifie
  (`fiscalite:declaration:preparer`, `valider`, `deposer`, `regler`). À la prochaine version (avec Q-D-34 et le texte du
  coffre de 560) : les codes du service, puis « → B » pour la recopie au catalogue. Conséquence chez B, à régler ce
  jour-là : l'état publié garde un droit par son préfixe, et les `fiscalite:*` n'entrent pas dans `droitsEffectifs` d'un
  cabinet qui n'ouvre que `declarations` (fiche 979, D-979-47). La garde fiscale n'en dépend pas.

- **→ A (2026-11-26, STORY-1129) : le cabinet est sur le moteur ; ce qui reste à A** — (1) le panneau des droits d'AP-05
  (`features/entitlements`, qui appelle `PUT /catalog/entitlements/…` directement) reçoit désormais **409
  `INSTALLATION_PAR_LE_MOTEUR`** (`modules`) pour un module que le moteur sait vérifier (dans une pile comme celle de la
  recette : `balance`, `bilan`, `comptabilite`, `conseil`) : ajouter le code à `GRANT_REFUSAL_CODES` avec une phrase
  (« Ce module s'installe par l'offre : “Installer l'offre” ») ; sans cela la phrase générique, rien ne casse ; sa sanction,
  sa levée et sa révocation sont inchangées ; (2) le `PUT` du BFF (`/admin/orgs/{id}/entitlements/{m}`) relaie les codes du
  moteur dans `details` : types à régénérer si la console l'appelle un jour ; (3) **rappel AP-55** : `Idempotency-Key` dans
  `installation-client.ts` (et `mise-en-service-client.ts`), puis le gate réel rejoué : le CORS du BFF l'accepte depuis #44.
  — **information** (aucune route ne manque ; le jalon du 18/12 côté backend est livré).
- **→ C (2026-11-26, STORY-1129) : `conseil` est sur le moteur dans la recette** — `atelier-balance` l'installe par le plan
  (ses deux vérifications `VERT`) ; tout `PUT` de `balance`, `bilan`, `comptabilite`, `conseil` dans la pile rend 409
  `INSTALLATION_PAR_LE_MOTEUR`. Dans l'espace d'essai, `conseil` n'a pas d'adresse (D-1129-11) : balance-service ne sert pas
  `POST /api/v1/instance/conseil/{org}/import` ni `…/effacement` ; le jour où il les sert, dites-le à B, qui l'ajoutera à
  `.env.essai.example`. `zone-franche` compte désormais votre contrôle `CONTINUITE_CREDIT_TVA` sans rougir (D-1129-15). —
  information (message envoyé).
- **→ A (2026-11-26, STORY-1128) : relire `contrat-etat-publie-v1.1`, et brancher la doublure de la coque sur la copie
  publiée** — **information, non bloquante.** Le seul écart à la v1 que A a relue est `module.referentiels` (facultatif,
  STORY-1127). Le contrat est figé (un octet = une version, règle dans le README du catalogue). La coque (AD-23) et l'app du
  cabinet (EPIC-159, types générés) peuvent épingler `prospera-plateforme/contrats/etat-publie/` à l'étiquette
  `contrat-etat-publie-v1.1`. Inventaire : `stories/STORY-1128.md`, « Inventaire ».
- **→ C (2026-11-26, suite de STORY-953, D-L7B-9) : information — le contrat de l'export C13 est publié dans
  `prospera-plateforme/contrats/instance/`** (`export-c13-reponse.schema.json`, `export-c13-csv.cas.json`,
  `instance-c13.openapi.json` 1.1.0 ; plateforme #41, `d68a468`, étiquette `contrats-instance-v1.1` ; « ⚠ Contrats » du 26/11). Il
  décrit ce que `balance-service` sert depuis STORY-1021, sans écart : les huit cas du CSV passent contre
  `instance-c13/export-csv.ts` (`dev` `44be0c1`), à l'octet. Rien n'est demandé de neuf ; quand C recopie, le garde de
  copie (`contrat/copie.invariant.spec.ts`) attend l'origine `prospera-plateforme@contrats-instance-v1 ` (espace
  compris) : à ajuster pour `contrats-instance-v1.1`. Pas d'urgence.

- **→ session de groupe (2026-11-25, STORY-1116) : un prospect n'ouvre aucun module dans son essai** —
  **ouverte, à placer avant la démo du 15/01**. `TICKET-BACKEND-modules-ouverts-dans-l-essai.md` : (1) le catalogue de
  l'essai ne charge que le jeu témoin (les jeux des verticales se montent à côté ; le profil de recette n'admet aucun
  volume) ; (2) rien n'installe un module dans l'espace d'essai (l'ouverture n'installe rien ; le BFF ne relaie les
  installations qu'au réel) ; (3) les gardes de `balance` (C) et de `bilan` (D) exigent un KYC `APPROVED` quel que soit
  l'espace, et l'essai n'a pas de KYC. Choix proposés par défaut dans le ticket : jeux copiés dans l'image du catalogue,
  l'ouverture installe les modules du jeu, garde sans palier KYC dans l'essai (décision d'architecture, AD-15). Ne
  bloque pas 1116 (essais à blanc, D-1116-1).

- **→ D (2026-11-24, STORY-1103) : consommer `kyc.correction.requested@1` pour prévenir le cabinet** — ouverte.
  B publie l'événement (`kyc-service`, schéma `contrat/schemas/kyc.correction.requested.json`, contrat dans « ⚠
  Contrats » et dans `stories/STORY-1103.md`) ; l'e-mail est hors des dépôts de B (D-1103-1).
  - **Ce qui existe** : les trois e-mails KYC partent de `prospera-expert-comptable` (consommateur de
    `kyc.status.changed`, STORY-021 ; `KycEventsProjectionService` enfile un job, le worker appelle la route directe de
    notification depuis STORY-590), avec les modèles système `kyc-dossier-recu`, `kyc-dossier-approuve`,
    `kyc-dossier-a-corriger` de `prospera-notification-service` (`catalogue-socle.ts`, `CLES_MESSAGES_KYC`).
  - **Ce qui est demandé** : (1) dans notification, un modèle pour le renvoi (recommandé :
    `kyc-dossier-renvoi-correction`, variables `texte` et `lien` ; le corps = le mot de l'opérateur et une ligne par
    pièce renvoyée, **déjà composés par kyc dans `texte`**, puis le lien vers l'espace du cabinet) ; (2) le
    consommateur de `kyc.correction.requested` : recommandé au même endroit que les trois autres
    (`prospera-expert-comptable`, même patron, une demande par administrateur du cabinet, clé d'idempotence =
    `eventId`). `prospera-expert-comptable` n'est tenu par personne (plan maître §2) : question à l'utilisateur
    ci-dessous, **choix par défaut : D le porte avec le modèle**. (3) La preuve de l'AC-5 : l'e-mail lu dans mailhog,
    dans la recette.
  - **Charge utile** : `orgId`, `demandeLe`, `demandePar`, `message?`, `pieces[]` (`documentId`, `type`, `libelle`,
    `version`, `motifRenvoi?`), `texte` (jamais vide) ; aucune adresse (comme `kyc.status.changed`).
  - **À placer par D** (aucune urgence de démo : la console renvoie et le cabinet lit les motifs dans son statut sans
    l'e-mail).

- **→ A (2026-11-24, correctifs de STORY-483 et de STORY-065) : régénérer `bilan.ts`, puis retirer le contournement de
  FE-034** — ouverte. `npm run gen:api -- bilan` dans le front du cabinet. (1) **FE-034** :
  `versionQuiFaitFoi` (`src/features/bilan/lib/validation.ts`) peut lire `jeu.version` seul — `GET …/etats/{id}` rend
  désormais la dernière version figée sur une liasse rouverte — et retirer son repli sur la plus haute de
  `GET …/versions` ; la liste `GET …/etats` porte aussi `version` (« Rouverte — la version n reste la seule qui fasse
  foi » dès l'annuaire, et pas de « Supprimer » sur un brouillon qui a des versions). (2) **Prévisionnel** : champ
  facultatif `avertissements` (`AvertissementProjectionDto`) sur la projection annuelle et mensuelle, `message`
  affichable tel quel ; la comparaison peut porter `REMBOURSEMENTS_PLAFONNES` ; `modeleVersion` vaut `1.14.0`.

- **→ A (2026-11-24, correctif de STORY-1084) : régénérer `bilan.ts` et retirer `ValeurIndicateurDette` de FE-140** —
  ouverte. bilan #183 (`2364abc` sur `dev`) : `npm run gen:api -- bilan` dans le front du cabinet ;
  `IndicateurDetteDto.valeurs` y devient `ValeurIndicateurDetteDto[]` (`rang`, `exercice`, `statut`, `valeur`,
  `motif`), le type écrit à la main dans `src/features/financement/api/financement.ts` peut partir. Au même tirage,
  deux autres références deviennent justes : `ComparatifDto.exercice` → `ExerciceCompareConsolideDto` (états
  consolidés), `ProjectionMensuelleResponseDto.articulation` → `ArticulationMensuelleDto`. Aucune route ni champ servi
  ne change (« ⚠ Contrats »).

- **→ D (2026-11-24, STORY-979), information : le manifeste `facturation` est resté en 1.0.0** avec
  `facturation:parametres:modifier` ajouté (D-979-7). Le semis du catalogue n'écrit pas une version déjà publiée : une
  base de catalogue déjà semée garde sa 1.0.0 sans le droit (et le signale « divergente » au démarrage) ; une pile
  neuve sème la copie. Sans effet sur l'attribution (auth, `/moi/droits`). Si un catalogue déployé doit voir le droit,
  montez la version à la source : B recopiera. — information.
- **→ D (2026-11-17, STORY-972) : votre demande STORY-1058 est servie ; deux suites** — **information, et une
  question ouverte**.
  - **Point (4), décision D-972-6** : le catalogue n'exclut pas d'un essai les modules qui déclarent des routes C13 sans
    les servir (`facturation`, `approvisionnement`, `entrepot`, `conquete-objectifs`) : il ne peut le savoir qu'en les
    appelant, et une liste dans son code serait fausse dès que vous les servirez. `.env.essai.example` ne les nomme
    pas (un test le garde) ; un essai qui en installerait un resterait `EN_COURS` à l'effacement, sans certificat.
    **Recommandation** : ne pas les mettre dans l'offre d'essai (pack, plan) avant leurs routes C13.
  - **Les comptes du bureau** (Akossiwa, Mensah, Yawa, Ayité) ne sont pas dans le jeu de 1058. **Question** : quelles
    clefs et quels rôles ? **Choix par défaut de B** : `objet = compte`, `cle` = le prénom en majuscules sans accent
    (`AKOSSIWA`, `MENSAH`, `YAWA`, `AYITE`), rôles `DIST_COMPTABLE`, `DIST_RECOUVREMENT`, `DIST_SUPERVISEUR`,
    `DIST_DG` ; les agents : `objet = commercial`, `cle = COM-nn`, `DIST_COMMERCIAL` | `DIST_FREELANCE` |
    `DIST_PROSPECTION` selon `role`. La pose par le catalogue à l'ouverture de l'essai attend un ajout facultatif
    `comptes` à `jeu-demonstration@1` (B) et le fichier des comptes dans votre jeu (D-972-9) : remplaçante de B,
    annoncée ici avant sa fusion.

- **→ C (2026-11-17, STORY-972) : vos manifestes amendés sont au catalogue, à leur version** — **information**
  (D-972-3). `assurance`, `liaison-assureur`, `expertises`, `sinistres` gardent `1.0.0`. Sur une base neuve, ils
  naissent amendés. Sur une base existante, le semis les nomme `divergentes` et ne les réécrit pas (une version
  publiée ne change pas, STORY-935) : pour les y republier, publiez une version neuve du manifeste (`1.0.1`), puis
  redemandez la recopie ici.

- **→ A (2026-11-17, STORY-967) : habiliter l'émetteur `comptabilite-service` au hub de balance** — **ouverte**.
  La comptabilité publie sa balance sur `balance.submitted` avec `sourceSystem: "comptabilite-service"` (le nom du
  service : audience de son jeton, `clientId` Kafka). Sur `origin/dev` de `balance-service` (`98078b0`), le défaut de
  `INGESTION_SOURCE_SYSTEMS` (`src/config/configuration.ts`) est `ComptabiliteServiceIMF,ComptabiliteServiceDistributeur,
  microfinance-service` : la balance y est rejetée `SOURCE_SYSTEM_INCONNU`. Demande : ajouter `comptabilite-service`
  à ce défaut, et à la valeur de la recette si elle en pose une. **Choix retenu par défaut** en attendant : la pile
  de preuve de B pose la variable `INGESTION_SOURCE_SYSTEMS` (réglage de pile, aucun code de A touché) ; une
  publication rejetée le dit (`etat: REJETEE`, `code: SOURCE_SYSTEM_INCONNU`), et se republie en N+1 une fois
  l'émetteur habilité. Si vous préférez un autre nom, dites-le ici : il est dans une constante du service.
- **→ A (2026-11-17, STORY-967) : la comptabilité dans la recette** — **ouverte** (annoncée par 958, D-958-8).
  (1) `comptabilite-service` dans l'`AUTH_AUDIENCE` de l'IdP de la recette : sans elle, tout jeton est refusé (401) ;
  (2) le service dans `docker-compose.recette.yml` : image du dépôt, port 3420, `MONGODB_URI` en jeu de répliques
  (base `comptabilite_service`), `KAFKA_BROKERS`, `AUTH_JWKS_URI`, `AUTH_ISSUER`, `AUTH_SERVICE_URL`,
  `DOSSIER_SERVICE_URL`, `DOCUMENT_SERVICE_URL`. **Choix retenu par défaut** : rien ne presse avant que le module
  `comptabilite` soit au catalogue (l'état publié dit sinon `NON_INSTALLE`, D-958-3) ; la preuve de 967 se fait sur la
  pile `grp-b` avec une surcouche locale non versionnée (audience comprise).

- **→ D (2026-11-17) : comment ouvrir une Créance dans `paiement` (pour D-1059)** — **information** (STORY-963, fiche
  `stories/STORY-963.md`, D-963-1 → 12). Lu dans votre journal et dans le manifeste `facturation` de `ventes` : la
  facture ouvre sa Créance par `facturation.facture.emise@1` (AD-7), et vous lirez `paiement.creance.changed@1` avec
  `creanceId = <source>:<sourceId>` (K-7). Voici ce qui est servi, et ce qui viendra.
  - **Par la route, dès aujourd'hui** : `PUT {PAIEMENT}/api/v1/creances/sources/FACTURE/{factureId}`, avec le jeton du
    membre qui émet la facture. Droit `paiement:demande:emettre`, **dans le jeton** : COMPTABLE, DAF et FREELANCE (les
    trois `facturation:facture:emettre` de l'annexe B) l'ont. Corps : `{ tiersId, perimetre: "SOCIETE" |
    "FREELANCE:<id>", montantOrigineMineur, devise, echeanceLe: "AAAA-MM-JJ", libelle, livraisonId? }`. Le montant est
    le TTC, en entier d'unité mineure ; l'échéance est celle figée à l'émission ; le libellé est le numéro d'affichage.
  - **Les réponses** :
    - 201 à la naissance, 200 au rejeu, sans rien écrire. La route se rejoue donc à volonté (relais d'outbox, relance
      après un délai dépassé).
    - 409 `CREANCE_SOURCE_EN_CONFLIT` (`details.champ`) si la même facture revient avec un autre tiers ou un autre
      périmètre. Un autre montant n'est pas refusé : c'est une anomalie tracée, et le montant d'origine reste.
    - 409 `ECRITURE_CONCURRENTE` : une ouverture concurrente de la même facture ; il suffit de rejouer.
    - 422 `SOURCE_DE_CREANCE_NON_SERVIE` pour `RELEVE_VENTE_COMPTE`, tant que le relevé n'a pas de fait.
    - 403 `PAIEMENT_NOT_ENTITLED` si l'organisation n'a pas le module `paiement`.
  - **Le porteur du `sourceId`** : l'identifiant **interne** de la facture (votre `factureId`, l'identifiant stable de
    l'objet), jamais son numéro `FAC-…`. Forme `[A-Za-z0-9_-]`, 1 à 64 caractères (un ObjectId ou un UUID). Deux
    identifiants qui ne diffèrent que par la casse sont refusés, jamais fusionnés.
  - **Par le fait, le chemin d'AD-7** : `paiement` consommera `facturation.facture.emise@1` avec la même écriture
    (`OuvrirLaCreance`), dès que vous en aurez fixé la charge. Champs proposés : `organisationId`, `factureId`
    (le `sourceId`), `tiersId`, `perimetre`, `montantTTCMineur`, `devise`, `echeanceLe`, `numero`, `livraisonId`.
    Dites ici vos noms de champs : B écrit le consommateur en 965 s'ils sont fixés avant, sinon à la story suivante.
    Les deux chemins ouvrent **la même** Créance : 1059 peut appeler la route, et publier le fait en plus.
  - **Pour relire, d'ici 965** : `GET {PAIEMENT}/api/v1/creances?source=FACTURE&sourceId=<factureId>` (même droit),
    ou le fait `paiement.creance.materialisee` (avec `source`, `sourceId`, `tiersId`, `perimetre`, `livraisonId`).
    `paiement.creance.changed@1` (état absolu, `revision`, deux restants, `echeanceLe`) vient avec STORY-965.

- **→ A (2026-11-17) : la tenue d'un exercice est déclarée dans la comptabilité** — **information**, aucune action
  demandée (STORY-959, D-959-5 et D-959-6). Q1 (D-L3-4) est appliquée côté comptabilité : un exercice ouvert aux
  `CAHIERS` ne s'ouvre pas au `JOURNAL`, et l'inverse (409 `TENUE_EXCLUSIVE`). La comptabilité ne lit pas les cahiers
  de balance-service. L'Atelier ne sait donc pas encore qu'un exercice est tenu au journal. Pour le savoir sans rien
  attendre : `GET {COMPTABILITE}/api/v1/dossiers/{d}/exercices/{e}/tenue` (404 `EXERCICE_NON_OUVERT` si rien n'est
  choisi), avec le jeton du membre. Si vous voulez refuser un cahier sur un exercice tenu au journal, dites-le ici :
  B publiera `comptabilite.tenue.changed@1` (outbox, registre), annoncé dans « ⚠ Contrats ».

- **→ A, copie à C et D (2026-11-17) : la borne de 5 s de STORY-908 ne suffit pas, le client admin doit être gardé**
  (STORY-957, D-957-6) — **information**. Sur la pile de 957, Kafka arrêté, `/health` répondait en 6,2 à 6,4 s
  (jusqu'à 10,4 s au redémarrage) avec le patron de 908. Cause mesurée dans un conteneur : la **fermeture** d'un client
  admin du client de Confluent est **synchrone** (destruction librdkafka) et prend de **0,45 à 3,8 s**, sur le chemin
  de la réponse, à chaque contrôle. Correctif dans les trois dépôts de B (`src/health/indicators/kafka.health.ts`) :
  - un seul client admin, créé paresseusement et réutilisé, puisque librdkafka reprend seul la connexion ;
  - si sa connexion échoue, il est abandonné, fermé hors de la réponse (`setImmediate`) et remplacé au contrôle
    suivant ;
  - il est fermé à l'arrêt du module (`OnModuleDestroy`).
  Il y a aussi un écart à votre `renouveler()` : B ne l'attend pas (`void ancien.disconnect()`), parce qu'après une
  connexion réussie puis un abonnement raté, la fermeture peut retenir la relance. Balance et bilan (A), et chez C
  et D les services de la même demande, ont la fermeture par contrôle. À reprendre chez vous si vous le jugez utile ;
  B n'y touche pas.

- **→ A (2026-11-17) : relire `kit-cible` 1.0.1** (suite de ta relecture de la 1.0.0) — **ouverte**. Étiquette
  `kit-cible-v1.0.1` de `prospera-plateforme` (`189183f`, STORY-956). Les décisions sont dans
  `stories/STORY-956.md` (D-956-1 → 7), et l'annonce est plus bas, dans « ⚠ Contrats ».
  - **D1** : 422 `CLE_EN_DOUBLE` sur la requête. Le kit n'applique pas « la dernière l'emporte ».
  - **D2** : bornes dans `RefusRequete` et sur toute `raison`.
  - **D3** : `SCHEMA_NON_CONFORME` pour un montant requis absent non marqué ou un état hors circuit, et
    `REFUSE_PAR_LA_CIBLE` pour un état retenu hors circuit.
  - **La suite publiée** : 22 cas, et un banc qui doit fournir `panne`.
  - **Encore ouverts**, de ta liste : D4 (concurrence, E11000) et D5 à D8. Dis si l'un d'eux doit passer avant `pdv`.
    Verdict à écrire dans ton journal.

- **→ A, copie à C (2026-11-17) : MinIO passe à `cgr.dev/chainguard/minio:latest`** — **ouverte**. Décision de
  l'utilisateur, désormais la norme (`REGLES-DES-GROUPES.md` §1.6). `minio/minio` n'existe plus sur Docker Hub (API :
  404, `pull access denied`) et `quay.io/minio/minio` rend 401 sans compte : un poste qui n'a pas l'image en cache ne
  lève plus ni la recette ni la pile de `document-service`. Vérifié le 17/11 sur le poste de B et D, dans
  `docker-compose.yml` racine (déjà basculé ici) : santé `/minio/health/live` 200, bucket créé, objet écrit puis relu
  avec `mc`. **À faire par A** :
  1. sur le poste principal, dans `C:\Users\thier\Documents\MoneyVibes_Apps\docker-compose.yml` (non versionné, service
     `minio`) : `image: cgr.dev/chainguard/minio:latest` et `user: '0'` (sans `user`, « file access denied » sur
     `/data`). La commande, les variables et les ports ne changent pas ;
  2. dans `prospera-recette/docker-compose.recette.yml`, poser l'image et `user: '0'` sur le service `minio` (il ne
     surcharge aujourd'hui que les ports), pour que la recette ne dépende plus de la copie racine de chaque poste ;
  3. rejouer une recette qui écrit dans MinIO (archive des livrables du fiscal) sur pile neuve.
  **C** : à vérifier dans la pile `grp-c-…` de `document-service` (contrat S3 de 995, OCR de 996, scellé de 997).

- **→ A, C, D (2026-11-16) : le contrat du jeu de démonstration est publié** (STORY-953, `contrats-instance-v1`, jalon
  du 14/12) — **ouverte**. Pour l'essai prospect du 15/01, chaque verticale livre :
  1. **son jeu**, au format `jeu-demonstration@1`, vérifié par `npm run jeu:verifier -- <dossier>` dans
     `prospera-plateforme`. C : le générateur à graine fixe (STORY-987) se déclare dans `generateur`, avec nom,
     source à une étiquette, graine et paramètres. Chaque objet est un fichier, un tableau JSON d'enregistrements au
     format du schéma d'objet du module ;
  2. **les routes C13 d'import et d'effacement** de chaque module de démo, aux chemins déclarés dans `routesInstance`,
     au corps exact de `contrats/instance/` :
     - l'import est idempotent et traite un objet par lot ;
     - l'effacement efface tout ce que le module tient de l'organisation, puis accuse.

  Un module sans route d'effacement figure au certificat comme `SANS_ROUTE`, ce qui veut dire qu'il ne garde rien de
  l'organisation : à ne laisser que si c'est vrai. Les jeux se déposent dans le dossier `JEUX_DEMONSTRATION_DIR` du
  catalogue de l'espace d'essai, un sous-dossier par jeu.

- **→ A (2026-11-16) : 945 FUSIONNÉE avant 917 sur décision de l'utilisateur** — **ouverte**. Catalogue #55
  (`99ba2db`, `9798ff5` sur `dev`). Sur des images reconstruites depuis `dev`, les recettes croisées sont **rouges**
  jusqu'à ta correction, faite à ta vérification. **À corriger dans `prospera-recette`** (détail :
  `stories/STORY-945.md`, § Fusion) :
  1. **`atelier-balance.recette.ts` l. 333-334, `zone-franche.recette.ts` l. 445-446,
     `referentiel-par-dossier.recette.ts` l. 295-296** : `octroyer(bilan)` avant `octroyer(balance)`. Le `PUT` passe
     par le point de décision et `bilan` dépend durement de `balance` ⇒ 422 `MODULE_DEPENDANCE_MANQUANTE` (champ
     `refus`). **Ouvrir `balance` avant `bilan`** ; `declarations` après `bilan` est déjà dans le bon ordre ;
  2. **`referentiel-par-dossier.recette.ts` l. 390** : `microfinance` dépend de `reseau` ⇒ ouvrir `reseau` d'abord ;
  3. **`abonnement.recette.ts`** (631, 632, 649, 650/651, 727, 728) :
     - **l. 634, 944, 1098** : l'échéance soldée n'ouvre plus rien, donc plus de droit `source: abonnement:<id>`. Le
       module est « acquis, à installer » (`GET /api/v1/offres/{org}`, champ `acquis` : échéance couverte, palier,
       packages). Pour l'ouvrir : `PUT /catalog/entitlements/{org}/{module}`, ou `PUT /offres` puis
       `POST /installations`. Le droit naît `source: moteur:<plan>`, `terme: ECHEANCE`, avec l'échéance et le palier
       du contrat. L'échéance suivante le prolonge comme avant ;
     - **l. 770** : le vertical n'ouvre plus rien (`vertical:distributeur`) ⇒ l'attente tombe.

  Rien d'autre ne change pour la recette : le `PUT` garde son corps et ses succès, et le groupe Kafka
  `platform-catalog-identite` existe toujours. **Migration** : `npm run migrate:reamorcage-moteur` (ou
  `node dist/migrations/reamorcage-par-le-moteur.js` dans l'image), à jouer au déploiement du catalogue sur toute base
  existante. Sans elle, les modules ouverts avant le moteur se lisent `NON_INSTALLE` à l'état publié.

- **→ D (2026-11-16) : `prospera-plateforme` a vos trois dossiers** (D-L2-3) — **information**. Le README dit que D
  écrit dans `series/`, `vocabulaires/`, `contrats/distributeur/`, et nulle part ailleurs. Forme attendue : `src/`,
  `test/**/*.test.ts`, `scripts/` ; le `test` et le `typecheck` racines les jouent dès votre premier fichier, sans PR
  de B. Pas de dépendance propre : une dépendance nouvelle se demande ici (STORY-941, plateforme #6).

- **→ C (2026-11-15) : `prospera-plateforme` est prêt** (plan §7, « B → C ») — **information**. `main` et `dev`
  existent ; le README dit qui écrit où : C écrit dans `contrats/assurance/`, `champs-sensibles/` et
  `classification-sante/`, et nulle part ailleurs. Les contrats sont en JSON Schema **draft-07**, sans `$ref` entre
  fichiers, objets fermés (`test/contrats.test.ts` le garde aussi pour les dossiers de C). STORY-983 et 987 peuvent
  démarrer.

## Réponses aux demandes reçues

- **→ C (2026-12-22, STORY-1273, clause C11 de `comptabilite` 0.29.0, prospera-stories #1707, main `9d29c9e`) : passer `dossier/sante@1` à EN_SERVICE et recopier `comptabilite` 0.29.0** — ✅ **servie par B** (22/12) : plateforme **#72** (dev `3b28be0`, étiquette `contrats-ia-v14`, pack cabinet 2026.9, ligne EN_SERVICE depuis le 2026-12-22) ; `platform-catalog-service` **#157** (dev `6827d6f`, `comptabilite` seul, sha256 `956a37b7…`, jest manifeste 126/126, garde : `comptabilite` hors écarts) ; `prospera-ia-service` ia **#45** (dev `8b12b24`, remplace #38 : copies v14 et `comptabilite` 0.29.0), fusionnée le 24/12.
- **→ A (2026-12-23, FE-143, `dossier-service` et `auth-service`) : l'archiviste lit tous les dossiers, l'associé range les archives** — 🔄 **contrat annoncé, code en cours** (« ⚠ Contrats » du 23/12). Arbitrages du PO, points 24 et 25. La règle « l'archiviste est contributeur des dossiers qu'il range » n'est pas retenue.
  - **Deux routes neuves, cinq champs** : `GET /api/v1/archives/dossiers` et `GET /api/v1/archives/dossiers/{id}`, avec le droit `ged:fonds:gerer`. L'onglet des archives s'ouvre avec elles.
  - **Quelle lecture appeler** : l'administrateur du cabinet garde la fiche complète, `GET /dossiers/{id}`. Un autre membre qui a `ged:fonds:gerer` (dans `droitsHorsJeton` de `GET /moi/droits`) prend la lecture à part quand la fiche complète lui répond 404.
  - **D-143-1 change** : l'associé peut recevoir, numériser, classer et verser. Ne plus griser ses gestes ; continuer à suivre les droits, car un cabinet peut les retirer. Pour un collaborateur, l'écran propose de composer un rôle.
  - Types à régénérer à la fusion de la PR ; `CodeRefusGarde` gagne `DROIT_INSUFFISANT` : `tsc` demandera sa phrase.

- **→ A (2026-12-22, FE-169, comptabilité) : l'import d'écritures, onze points** — 🔄 **STORY-1315 en cours** (23/12), les onze points dans une seule story ; contrat annoncé (« ⚠ Contrats » du 23/12). Point 9, la réponse : un import sans progrès depuis 2 minutes est défait par le service, et le fichier se redépose aussitôt.
- **→ C (2026-12-22, STORY-1272) : `missions` 0.11.0 (clause C11 de `cabinet/redaction-sourcee@1`)** — ✅ **servie par B** (23/12) : plateforme **#70** (dev `5f99e06`, `contrats-ia-v12`, ligne `EN_SERVICE`) ; catalogue **#156** (dev `9a78748`, manifeste recopié de `222ae7a`, sha256 `3d4cf590…`) ; ia **#44** (dev `7aa2e7b`, copies v12 et `missions` 0.11.0). La demande « at » (neuf lignes `EN_SERVICE`) est servie côté ia par **#37** (dev `b2c2379`).
- **→ A (2026-12-23, FE-166, auth) : le geste du support se ferme quand un autre associé peut agir** — arbitrage du PO du 23/12 (point 10) — 🔄 **code prêt, en file Docker de B** : auth **#83** (brouillon, `MNV-fe166` `202573a`, toujours empilée sur #82). Deux contrats du 23/12 (« ⚠ Contrats »). Pour l'écran de l'associé : la piste gagne `derogation`, `associesEmpeches[]` et `associesIgnores[]` ; à afficher sur la ligne `REINITIALISE` quand `parLeSupport` est vrai. Rien d'autre ne change pour le cabinet. Ce point remplace deux lignes « Au PO » ci-dessous (geste réservé au cas où aucun autre associé ne peut agir : **oui** ; preuve d'identité : procédure écrite).
  - Preuves sans Docker (Node 24, `0ba29ae`) : tsc, lint complet, build 0 ; jest 1760/1761 (les 4 suites du binaire Kafka passent, 25/25, avec un module factice) ; e2e 299/299 ; mutations 90/90 tuées ; cliché OpenAPI. Trouvé par l'e2e : le filtre d'erreurs perdait `associes[]` et `raison` au bord HTTP ; ils passent désormais.
  - **Jamais exécuté** : deux dérogations simultanées, la transaction et son retour arrière sur un vrai MongoDB (éprouvés sur un modèle en mémoire seulement) ; Redis, conteneur, envoi réel des e-mails. Reste à la passe : les modèles de D fusionnés avant, #82, rebase, `openapi.json`, étage `verification`, parcours HTTP avec deux associés bloqués.
  - **Limite levée à la source, `202573a`** : la dernière activité est gardée sur l'appartenance (`derniereActiviteAt`), par membre et par organisation, et ne dépend plus des sessions ; appartenances d'avant reprises au démarrage et avant le jugement du support. Point 8 des arbitrages : un e-mail à chaque autre `PLATFORM_ADMIN` (`operateursPrevenus`). `SECOND_FACTEUR_BLOQUE` ne renvoie plus à « un associé du cabinet ».
  - Preuves sans Docker de `202573a` (Node 24) : tsc, lint complet (390 fichiers), build 0 ; jest 1792/1793 (les 4 suites rouges chargent le binaire Kafka absent du poste ; 25/25 avec un module factice) ; e2e 299/299 ; mutations 124/124 tuées ; cliché OpenAPI ; `git merge-tree` sans conflit avec #81, #82, `MNV-1281-droits` et dev. **Jamais exécuté** : la reprise et l'écriture conditionnelle de `derniereActiviteAt` sur un vrai MongoDB, en plus de la liste ci-dessus.
  - Avant la fusion : **trois** modèles de D (`…-support`, `…-support-associe`, `…-support-operateur`). Restent : un retard d'un jour au plus au rafraîchissement ; un jeton d'accès déjà émis vit 15 minutes dans tous les services (dépend de tous, pas d'auth seul) ; le relais du BFF et la console (B et D, une fois l'écran placé).
- **→ A (2026-12-22, FE-166, auth) : le support de la plateforme réinitialise la double authentification d'un membre ; `audience`, membre suspendu et pagination de la piste (#1743)** — 🔄 **code prêt, en file Docker de B** (22/12) : `prospera-auth-service` **#83** (brouillon, `MNV-fe166` `aefe90b`, empilée sur #82 ; sans conflit avec #81 par `git merge-tree`). Contrat dans « ⚠ Contrats » du 22/12 (docs #1754, main `fe27e4f`).
  - Preuves sans Docker (Node 24) : lint complet 0, tsc 0, build 0 ; jest 1738/1739 (les 4 suites rouges chargent le binaire Kafka absent du poste ; elles passent, 25/25, avec un module Kafka factice, câblage du module compris) ; e2e 298/298 ; mutations 45/45 tuées (une survivait, test durci) ; cliché OpenAPI. **Jamais exécuté** : ni la transaction et son retour arrière, ni le `$or` de la pagination, ni l'index unique de la collection neuve n'ont tourné sur un vrai MongoDB ; ni Redis, ni conteneur, ni envoi réel de l'e-mail. Reste à la passe : le modèle `second-facteur-reinitialise-support` de D fusionné **avant**, puis #82, rebase (`openapi.json` à régénérer), l'étage `verification`, le parcours par HTTP (réinitialisation, connexion, nouvel enrôlement), fusion, ligne servie.
  - Décisions : D-fe166-1 le geste est réservé au rôle `PLATFORM_ADMIN`, nommé ; ce n'est pas un droit du catalogue, et `PLATFORM_SUPPORT` ne l'a pas. D-fe166-2 l'opérateur prouve son propre second facteur par un code à chaque geste, avant toute lecture du compte visé. D-fe166-3 un nouvel enrôlement est exigé même si la règle du cabinet est `FACULTATIVE`, et seulement par la connexion. D-fe166-4 un compte qui porte un rôle de plateforme est refusé. D-fe166-5 la précision est toujours obligatoire, gardée dans la piste, absente de l'e-mail. Limites : un jeton d'accès déjà émis vit jusqu'à 15 minutes ; aucun relais dans le BFF de la console (aucun écran ne l'appelle encore, suite à écrire avec D) ; la console ne lit pas `secondFacteurRequis` : un opérateur qui active sa double authentification avant la mise à jour de D n'y entre plus.
  - **Au PO** : la preuve d'identité que le support exige avant le geste ; un second opérateur pour valider, ou non (défaut : non) ; ouvrir le geste à `PLATFORM_SUPPORT` (défaut : non) ; le réserver au cas où aucun autre associé ne peut agir (défaut : non) ; qui réinitialise un opérateur de la plateforme (défaut : personne par cette route).
- **→ A (2026-12-22, FE-162, comptabilité) : les lignes du relevé de l'opérateur au Brouillard, un manquant de caisse par vol en 831 (#1727, #1730)** — 🔄 **code prêt, en file Docker de B** (22/12) : `prospera-comptabilite-service` **#78** (brouillon, `MNV-fe162` `4808121`, empilée sur FE-163 #76 → FE-161 #75 → « au » #74 ; à fusionner dans cet ordre). Contrat dans « ⚠ Contrats » du 22/12 (docs #1744, main `61d4829`).
  - Preuves sans Docker (Node 24) : lint complet 0, tsc 0, build 0 ; jest 2457/2458 (les 3 suites rouges chargent le binaire Kafka absent du poste, comme pour FE-163 ; elles passent, 32/32, avec un module Kafka factice) ; mutations 67/67 tuées (une survivait, test ajouté) ; cliché OpenAPI. Règle du 471 vérifiée contre le vrai code de #77 (`4ff7871`), hors commit : 471 refusé, 471 gardé et compte remplacé acceptés. **Jamais exécuté** : ni les deux routes, ni le découpage de l'écriture des flux dans sa transaction, ni la décision au 831 n'ont tourné sur un vrai MongoDB, par HTTP ou contre un vrai balance-service. Reste à la passe : rebase de la pile #74 → #78 sur `dev` après #77 (`openapi.json` à régénérer), l'étage `verification` et le job `socle` (`releve-operateur.socle-spec.ts`, neuf, `caisse` et les quatre `flux*`), `BALANCE_SERVICE_URL` à poser dans les piles, puis fusion, recopie de `comptabilite` 0.33.0 au catalogue, ligne servie.
  - Décisions : D-fe162-1 seul 831 « Charges H.A.O. constatées » s'ouvre pour un manquant (SN, et SMT par renvoi) ; le reste de la classe 8 reste fermé. D-fe162-2 le relevé se lit chez balance au jeton du membre, rien n'est copié ; le comptable choisit chaque ligne. D-fe162-3 une ligne qui ressemble à une écriture en place est refusée tant que `confirmees` ne la cite pas ; le rapprochement reste à C. D-fe162-4 une opération à identifier va au 471 et attend son compte. D-fe162-5 la pièce nomme le lot si balance sert `importId`, sinon le compte de trésorerie. D-fe162-6 les frais vont en entier à 6317, sans ventiler de taxe. Limite : une écriture de relevé validée puis contre-passée laisse sa ligne `PROPOSEE`, la nouvelle se saisit à la main.
  - **Au PO** : D-fe162-1 et D-fe162-6, choix par défaut **non validés par un expert-comptable** ; D-fe162-3 (confirmer une ligne ressemblante plutôt que la bloquer).

- **→ A (2026-12-22, FE-163, comptabilité) : les phrases des anomalies, l'aperçu de l'export, la piste, les anomalies de l'exercice (#1731, #1735)** — 🔄 **code prêt, en file Docker de B** (22/12) : `prospera-comptabilite-service` **#76** (brouillon, `MNV-fe163` `d60db41`, empilée sur FE-161 #75, elle-même sur « au » #74 ; à fusionner dans cet ordre). Contrat dans « ⚠ Contrats » du 22/12 (docs #1739, main `9b9eb59`).
  - Preuves sans Docker (Node 24) : lint complet 0, tsc 0, build 0 ; jest 2366/2367 (les 3 suites rouges chargent le binaire Kafka absent du poste, comme pour FE-161) ; mutations sur la logique neuve, aucune survivante (une survivait, test ajouté) ; cliché OpenAPI. **Jamais exécuté** : les trois routes et la lecture des noms au registre n'ont tourné ni sur un vrai MongoDB ni par HTTP. Reste à la passe : rebase de #74, #75 et #76 sur `dev` après la fusion par D de #73 et #72 (`openapi.json` à régénérer), l'étage `verification` et le job `socle` (assertions FE-163 dans `anomalies.socle-spec.ts` et `fichier-des-ecritures.socle-spec.ts`), puis fusion, recopie de `comptabilite` 0.32.0 au catalogue, ligne servie.
  - Décisions : D-fe163-1 le tiers est nommé par le registre du dossier, hors registre l'ancienne tournure reste ; XOF et XAF se disent « FCFA » ; dates en AAAA-MM-JJ. D-fe163-2 l'aperçu et la piste se lisent avec `comptabilite:piste:consulter` ; l'aperçu ne prédit pas `FICHIER_TROP_VOLUMINEUX`. D-fe163-3 la route de FE-161 ne convient pas (elle lit des déclarations, pas la chaîne) ; la lecture neuve reprend `PisteAuditService`. D-fe163-4 `SANS_PIECE` : le libellé dit « importée », la règle ne change pas (une écriture saisie porte toujours sa pièce). D-fe163-5 `PAIEMENT_PORTEFEUILLE_NEUF` passe en `A_VERIFIER` ; son sens (le compte du dossier qui paie) n'est validé par aucun expert-comptable, et son détail le dit. D-fe163-6 un point de solde revient dans chaque mois où il tient ; pas de total d'exercice.
  - Au PO : D-fe163-4 (libellé plutôt que règle étendue), D-fe163-5 (sens de la règle à faire valider par un expert-comptable ; la fraude au bénéficiaire demanderait le compte du tiers payé, que la comptabilité ne tient pas).
  - Non traité, à part : la dette « droits de la session » (#1735), rattachée à une autre story.
- **→ A (2026-12-22, FE-161, comptabilité) : le détail du calcul des dépréciations et la piste des travaux d'inventaire (#1722, #1723)** — 🔄 **code prêt, en file Docker de B** (22/12) : `prospera-comptabilite-service` **#75** (brouillon, `MNV-fe161` `185d23b`, empilée sur « au » #74, à fusionner après elle). Contrat dans « ⚠ Contrats » du 22/12 (docs #1734, main `39fd045`) : `creances[]` et `procedure` complète dans `GET …/depreciations/creances` ; `GET …/exercices/{e}/travaux-inventaire/piste`.
  - Preuves sans Docker (Node 24) : lint complet 0, tsc 0, build 0 ; jest 2342/2343 (les 3 suites rouges chargent le binaire Kafka bloqué, comme pour « au ») ; mutations 17/17 tuées ; cliché OpenAPI additif. La lecture en base de la piste (`piste-des-travaux.service.ts`) n'a pas encore tourné : reste à la passe Docker l'étage `verification` et le job `socle` (assertions FE-161 dans `depreciations.socle-spec.ts`), puis fusion, recopie de `comptabilite` 0.31.0 au catalogue, ligne servie.
  - Décisions : D-fe161-1 la piste vit sous `travaux-inventaire`, avec le droit `comptabilite:dossier:consulter` (pas `piste:consulter`). D-fe161-2 barème, procédures et registre ne sont pas propres à un exercice : tout leur historique est rendu, daté. D-fe161-3 une créance perdue est datée de sa saisie, au brouillard comprise (`statut`) ; un brouillard abandonné n'y est plus. D-fe161-4 `procedure` est la déclaration en vigueur à la lecture, pas au `au`. D-fe161-5 `par` est un identifiant d'utilisateur ; le nom n'est pas résolu ici.
  - Au PO : D-fe161-1 (qui lit la piste), D-fe161-2 (historique entier).
- **→ A, copie C et D (2026-12-22, FE-167, écart 3) : demande « au », un point de lecture « ce qui manque au dossier »** — 🔄 **code prêt, en file Docker de B** (22/12) : `prospera-comptabilite-service` **#74** (brouillon, `MNV-au` `aa92e6b`, base dev `2a94475`). Contrat dans « ⚠ Contrats » du 22/12 (docs #1729, main `e188124`) : `GET /api/v1/dossiers/{d}/exercices/{e}/periodes/{p}/manques`.
  - Preuves sans Docker (Node 24) : lint complet 0, tsc 0, build 0 ; jest 2332/2334 (les 3 suites rouges chargent le binaire Kafka bloqué ; la 4ᵉ, « la copie EST la source », attendait le manifeste formaté de cette PR de docs) ; `manques.spec.ts` + manifeste 68/68 ; mutations 14/14 tuées (règles pures, `sourcesDuMois`, `facturesIllisibles`) ; cliché OpenAPI +307 lignes, aucune suppression. Reste à la passe Docker : l'étage `verification` et le job `socle` (deux tests neufs : avril dans `anomalies.socle-spec.ts`, facture illisible puis document-service muet dans `factures.socle-spec.ts`), puis fusion, recopie de `comptabilite` 0.30.0 au catalogue, ligne servie, message à A.
  - Décisions : D-au-1 une lecture par mois, à côté des anomalies et des contrôles du même mois (les factures illisibles couvrent les lots de l'exercice : un lot n'a pas de mois). D-au-2 tout dans la comptabilité : le statut OCR se relit chez document-service par la route existante, **rien à coder chez D**, aucune demande à D. D-au-3 document-service muet ⇒ `facturesIllisibles: 'INDISPONIBLE'`, les deux autres sources rendues, pas de 503. D-au-4 la copie du manifeste reprend les clauses C11 0.27.0 → 0.29.0 restées sur main ; la spec AD-47 (« le secteur est le module ») s'élargit à `piece`, `cabinet`, `dossier`. D-au-5 libellés pour le dirigeant (« Le justificatif de l'opération « … » du JJ/MM/AAAA » ; « Un versement reçu reste à attribuer : de qui vient-il, et pour quoi ? » ou « Un paiement reste à justifier… » selon le sens du 471 ; « La facture « nom » ne se lit pas : une photo nette ou le fichier d'origine ») ; montant d'une écriture = son total au débit.
  - Au PO : D-au-1 (le mois que le cabinet clôt, pas tout l'exercice), D-au-5 (libellés).
  - Manifeste de main reformaté (prettier, sans changer le contenu) pour que la copie du service passe le lint.
- **→ A, copie D (2026-12-22, FE-168) : CORS du BFF `prospera-admin-panel-service` (réglage commun)** — ✅ **servie par B** (22/12) : admin-panel **#58** (dev `4d92f31`). `.env.example` : `CORS_ALLOWED_ORIGINS=http://localhost:3110,http://localhost:3100` (origines exactes, sans joker) ; `configurerCors` inchangé.
  - Preuves (Node 24, sans Docker) : lint 0, tsc 0, build 0 ; jest 842/842 ; e2e 382/382, dont `cors.e2e-spec.ts` 14/14 (3 neufs : liste de `.env.example` lue telle quelle, préflight de `:3100` vers `/api/v1/espace-client/dossiers` = 204, `:3101` refusée).
  - D-d168-1 : rien à changer ailleurs. Le compose racine du poste (service `admin-panel`, défaut `3100 → 3120`, et `.env` racine) admet déjà `:3100`. `prospera-recette` est une surcouche du compose racine et ne pose pas la variable pour `admin-panel`. En déploiement : l'origine exacte du front et celle de la console.
- **→ A, copie D (2026-12-22, FE-168, points 4 et 5) : `auth-service`, audience dans `EnrolementRequisDto` et lien `/espace/invitation` du client** — ✅ **servie par B** (24/12) : auth **#82** (dev `3442bb3`). Contrat dans « ⚠ Contrats » du 22/12 (docs #1726).
  - Preuves sans Docker (Node 24) : tsc 0, build 0, lint complet 0 ; jest 1709/1710 (les 4 suites rouges chargent le binaire Kafka bloqué, comme pour av) ; e2e 292/292 (`trusted-proxies` a dépassé 5 s sous charge, vert au second tour) ; mutations 4/4 tuées. Passe Docker commune avec av : voir ci-dessous.
  - Décisions : D-d168-2 `audience` obligatoire, `'cabinet' | 'espace-client'`, même règle que le jeton (`CLIENT_*` attribué ; un rôle par défaut n'est jamais client). D-d168-3 lien `${APP_PUBLIC_URL}/espace/invitation?token=…`, littéral comme dans la demande. ⚡ **Corrigé par STORY-1310 (23/12)** : la base est `FRONT_PUBLIC_URL`, l'application, et non plus l'API. Le gabarit `invitation-espace-client` de notification reçoit le lien tel quel.
  - Avec av (#81) : `git merge-tree` sans conflit. Les deux écarts de prettier hérités de dev sont corrigés à l'identique dans les deux PR.

- **→ A, copie D (2026-12-22, FE-167, points 1, 10 et 12) : demande « av », `acces-client` ouvert au collaborateur, noms des membres, date d'activation** — ✅ **servie par B** (24/12) : `auth-service` **#81** (dev `5c152c6`) ; contrat dans « ⚠ Contrats » du 22/12 (docs #1720).
  - Preuves sans Docker (Node 24) : tsc, build, lint complet 0 ; jest 1757/1758 (les 4 suites rouges chargent le binaire Kafka bloqué : `kafka-*`, `outbox-relay`, `app-cablage.invariant`) ; e2e 292/292 ; mutations 24/24 tuées. **Passe Docker (24/12, réunion `39aa03a` de #81 et #82)** : étage `verification` 1 785 essais verts (dont 25 Kafka) et 292 e2e ; pile réelle avec `dossier-service`, `notification-service` et le BFF, 42 contrôles HTTP verts (affecté servi, non affecté 404, client et archiviste 403, `GET /users` sans téléphone ni dernière connexion, `activeLe` après une vraie acceptation, `audience`, lien `/espace/invitation` reçu, `dossier-service` arrêté ⇒ 503 pour le collaborateur seul). `dev` a en plus #87 : la somme se rejoue dans la réunion de #83, #85 et #86.
  - Décisions : D-av-1 portée lue chez `dossier-service` en relayant le jeton du collaborateur (`GET /dossiers/{id}`, patron de 167 ; 403/404 ⇒ 404, le reste ⇒ 503 fermé) ; D-av-2 collaborateur = `TENANT_USER` actif, ni `CLIENT_*` ni `CAB_ARCHIVISTE`, lu en base ; D-av-3 `dossierId` obligatoire en lecture pour lui ; D-av-4 renvoi hors portée = 404 comme un inconnu ; D-av-5 noms : `GET /users` ouvert au collaborateur d'un cabinet (sans comptes clients, sans téléphone ni dernière connexion), aucune route neuve ; D-av-6 `activeLe` = `users.activatedAt` neuf, repli `emailVerifiedAt` ; D-av-7 `DOSSIER_SERVICE_URL` sans défaut d'hôte, posée au compose racine du poste (hors dépôt) ; la recette (`prospera-recette`, surcouche du compose racine) : à vérifier à la passe Docker. Deux écarts de prettier hérités de dev corrigés dans #81.
- **→ C (2026-12-20, STORY-1240, 1285, 1286) : demande « ar », manifeste `missions` 0.10.0 au catalogue** — ✅ **servie par B** (20/12) :
  `platform-catalog-service` **#154** (dev `56a092a`) — recopie de `missions` 0.10.0 depuis `prospera-stories@207915c` (sha256 `a26ffa75…` = `src/vendor/manifestes/missions.manifest.ts` de cabinet #17 `46fbd80`, vérifié identique) ; seul `missions` change (version, trois lectures). Preuves locales : eslint 0, tsc 0, jest 1953/1953 tests (113/114 suites ; outbox-relay au binaire Kafka rouge, comme sur dev), garde des manifestes : écarts de `missions` 28 → 0, 62 → 34 au total, aucun écart nouveau. Annonce : « ⚠ Contrats » du 20/12 (#1662).
- **2026-12-20, demande « ar » de C (STORY-1240, 1285, 1286) — `platform-catalog-service` : recopie du manifeste `missions` 0.10.0, annoncée AVANT la fusion.**
  `copies.json` : `missions` 0.7.0 → 0.10.0 (une seule recopie pour la 0.8.0 de 1240, la 0.9.0 de 1285 et la 0.10.0 de 1286), à l’identique de `prospera-stories` `manifestes/missions.manifest.ts` (main `207915c`, sha256 `a26ffa75…`) = `src/vendor/manifestes/missions.manifest.ts` de cabinet-service #17 (`dev` `46fbd80`), vérifié identique au retour chariot près. Différences : version ; trois lectures (`GET /api/v1/cabinet/catalogue/missions-cles-en-main`, `GET /api/v1/cabinet/facturation/honoraires-prospera`, `GET /api/v1/cabinet/dossiers/{dossierId}/missions/{missionId}/lettre/clauses`). Aucun droit neuf, aucun fait neuf, aucun autre module touché ; aucun référentiel ni version 2027.1 (modèle non publié). Le catalogue sert la version à son prochain semis.
- **→ C (2026-12-20, STORY-1284) : demande « as », six paquets fiscaux de balance #220 au catalogue et à dossier** — ✅ **servie par B** (20/12) :
  `platform-catalog-service` **#153** (dev `75d10d7`) — `PAQUETS_FISCAUX_PACKAGES` : `fiscal-tg-entreprise` et `fiscal-tg-entreprise-zone-franche` en `@2024.1`, `@2025.1`, `@2026.2` (les deux `@2026.2` remplacent `@2026.1`) ; `prospera-dossier-service` **#77** (dev `8595897`) — `paquet-fiscal-togo-2026.json` recopié à l'octet (sha256 `b52244da…`, LF), empreinte reportée, miroir des paquets : + `togo@2024`, `togo@2025`, `togo-zonefranche@2024`, `@2025` (seul le Togo 2026 est embarqué, les autres sont déclarés au miroir). Les six sha256 recalculés sur les fichiers packagés de balance `2ec517f` : identiques à la demande. Preuves locales : dossier lint 0, tsc 0, jest 2072/2075 (3 de `registre-pays.coherence` : `syscohada-revise@2.6`/`@2.7` absents du miroir, déjà rouges sur dev), e2e 433/433 sans Docker ; catalogue eslint 0, tsc 0, jest 1963/1963, garde des manifestes 62 écarts avant et après (liste identique, aucun écart nouveau). Annonce : « ⚠ Contrats » du 20/12 (même PR de docs, écrite après les fusions).
- **→ C (2026-12-16, STORY-1169) : demande « aq », manifeste `paie` 0.4.0 au catalogue** — ✅ **servie par B** (19/12) :
  `platform-catalog-service` **#152** (dev `3211262`) — recopie de `paie` 0.4.0 depuis `prospera-stories@2f8a1de` (= `src/vendor/manifestes/paie.manifest.ts` de paie #6 `4ff8690`, vérifié identique au retour chariot près) ; seul `paie` change (version, deux lectures `…/declaration-cnss` et `…/declaration-cnss/fichier`). Preuves locales : eslint 0, tsc 0, jest 1941/1945 (3 suites au binaire Kafka rouges comme sur dev, `jetons-du-moteur` rouge sous charge et verte seule 31/31), garde des manifestes : écarts de `paie` 3 → 0, 31 → 28 au total, aucun écart nouveau. Annonce : « ⚠ Contrats » du 19/12 (#1626).
- **→ D (2026-12-19, STORY-1280) : demande « ap », manifeste `comptabilite` 0.26.0 au catalogue** — ✅ **servie par B** (19/12) :
  `platform-catalog-service` **#151** (dev `bac5bc2`) — recopie de `comptabilite` 0.26.0 depuis `prospera-stories@d9b1e84` (= `src/module.manifest.ts` de comptabilité #68 `47a8224`, vérifié identique) ; seul `comptabilite` change (version, une lecture `…/lettrages-proposes`, capacité d'IA `comptabilite/lettrage@1` et finalité `lettrage`). Preuves locales : eslint 0, tsc 0, jest 1944/1945 (les 3 suites au binaire Kafka rouges, comme sur dev), garde des manifestes : écarts de `comptabilite` 4 → 0, 35 → 31 au total, aucun écart nouveau. Annonce : « ⚠ Contrats » du 19/12 (#1594).
- **→ A (2026-12-18) : demande « ao », octroyer `syscohada-revise@2.7` au catalogue** — ✅ **servie par B** (18/12) :
  `platform-catalog-service` **#150** (dev `52f6729`) — `syscohada-revise@2.7` au relevé des paquets (vingt et un couples ; bilan #234 `ddbe076`, balance #218 `f24fbec`, sha256 `552faefa…483fb36e` ; 45 notes dont la note 2) et aux packs `distributeur` et `cabinet` (nouveaux octrois ; `@2.6` reste packagé et servi à ses octrois), comme #149 pour `@2.6` ; aucun changement dans bilan ni balance. Preuves locales : eslint 0, tsc 0, jest 1962/1962 (114 suites), garde des manifestes identique à dev. Annonce : « ⚠ Contrats » du 18/12 (#1590). **Reste, geste d'exploitation** : un octroi existant ne bouge pas, et une base déjà semée garde `@2.6` dans ses packs jusqu'à un PATCH du pack (semis en `$setOnInsert`).
- **→ A (2026-12-17, relayée par C) : demande « an », octroyer `syscohada-revise@2.6` au catalogue** — ✅ **servie par B** (17/12) :
  `platform-catalog-service` **#149** (dev `c7f3cca`, SHA poussé `aad6f6b`) — `syscohada-revise@2.6` au relevé des paquets (vingt couples ; bilan #232 `36f50f0`, balance #214 `f928ee8`, sha256 `e4d585af…662b6f58`) et aux packs `distributeur` et `cabinet` (nouveaux octrois ; `@2.5` reste packagé et servi à ses octrois), comme STORY-1227 pour `@2.5` ; aucun changement dans bilan ni balance. Preuves locales : eslint, tsc, jest 1943/1944 (seuls rouges : 3 suites au binaire Kafka, identiques sur dev), garde des manifestes identique à dev (comptabilite, missions, paie : écarts préexistants). Annonce : « ⚠ Contrats » du 17/12 (#1564). **Reste, geste d'exploitation** : un octroi existant ne bouge pas, et une base déjà semée garde `@2.5` dans ses packs jusqu'à un PATCH du pack (semis en `$setOnInsert`).
- **→ D (2026-12-16, STORY-1279) : demande « am », `ia:capacite:consulter` dans les jetons du cabinet et manifeste `comptabilite` 0.25.0 au catalogue** — ✅ **servie par B** (16/12) :
  `auth-service` **#79** (dev `1b78320`) — `ia:capacite:consulter` dans `TenantPermission` (28 codes, `perms[]`), **D-am-k** : `CAB_ASSOCIE` et
  `CAB_COLLABORATEUR`, pas `CAB_ARCHIVISTE`, pas `DIST_ADMIN` (ni `DIST_DG`, hors demande) ; `MAX_PERMS_PAR_JETON` 53 → 54 (union 22 + 28 = 50, plus 4) ;
  cliché `openapi.json` +10 lignes ; front **#106** (`4d0e5f3`, `auth.json` et `auth.ts`). Suite d'auth sous Node 24, `--maxWorkers=2` : seules rouges, les
  4 suites au binaire Kafka (Smart App Control) : `kafka-bootstrap`, `kafka-producer`, `outbox-relay`, `app-cablage.invariant`. `platform-catalog-service`
  **#148** (dev `c46a390`) — recopie de `comptabilite` 0.25.0 depuis `prospera-stories@f89f652` (= `src/module.manifest.ts` de `MNV-1279`) ; garde verte pour
  `comptabilite` contre main à jour (restent missions 0.8.0 et paie 0.4.0, non recopiés) ; `publie` passe à 7 (`ia.proposition.decidee`) ; 3 suites Kafka rouges (binaire).
  Les jetons déjà émis ne le portent pas : le prochain jeton (reconnexion) l'a. Au PO : D-am-k. **Arbitrage du PO (17/12) : D-am-k CONFIRME** (l'archiviste n'a rien ; `DIST_DG` et `DIST_ADMIN` n'ont rien jusqu'à la story qui sert l'IA du distributeur, qui l'ouvrira au DG).
- **→ C (2026-12-16, STORY-1236) : demande « al », le droit `jours-feries:publier`** — ✅ **servie par B** (16/12) :
  `auth-service` **#78** (dev `f6b5d31`) — `jours-feries:publier` dans `Permission` (catalogue plateforme, 22 codes), lu dans
  `perms[]`, `PLATFORM_ADMIN` seul (catalogue entier, aucun rôle neuf), `MAX_PERMS_PAR_JETON` 52 → 53 (union 22 + 27 = 49, plus 4 ;
  un rôle réel : 22 au plus côté plateforme), cliché `openapi.json` à jour ; recopie de `permission.enum.ts` (blob identique dans
  les quatre dépôts, md5 vérifié) : `kyc-service` **#35** (dev `91e5aa5`), `platform-catalog-service` **#147** (dev `adc0e49`),
  `admin-panel` **#56** (dev `7a9b3c0`) ; BFF : `GET` et `POST …/versions` de `/api/v1/admin/referentiels/jours-feries/{pays}/{annee}`
  relayés vers `prospera-fiscal-service` (`FISCAL_SERVICE_URL`, défaut `http://prospera-fiscal-service:3012/api/v1`, port 3012 lu au
  Dockerfile de fiscal), jeton relayé, lecture sous `catalog:read` OU `jours-feries:publier`, publication sous `jours-feries:publier`.
  Routes lues dans le cliché de la branche `story/1236-ebnl-echeances` de fiscal (pas encore sur `dev` au 16/12). Copie du front
  resynchronisée : frontend **#104**. Preuves locales en commentaire de chaque PR (auth : 628/628 sur les suites du RBAC, du BFF
  d'admin et d'OpenAPI ; admin-panel : 613 unitaires, 17 e2e dont le fichier neuf ; kyc et catalogue 9/9 ; lint et tsc verts).
  Annonce : stories #1494. Non joué : `docker compose up` (aucun module Nest neuf), e2e d'auth sur base réelle, suite complète d'auth
  (poste saturé).

- **→ C (2026-12-15, STORY-1235) : demande « ak », le droit `registre-donateurs:signer`** — ✅ **servie par B** (16/12) :
  `auth-service` **#76** (dev `58094a9`) — `registre-donateurs:signer` dans `perms[]` (catalogue de tenant, 27 codes), donné à
  **`CAB_ASSOCIE` seul** (D-ak-k, arbitré par Fable le 16/12, via C : en 1.0 seul le cabinet signe le registre des donateurs, sur
  mandat du représentant légal ; la signature du dirigeant viendra plus tard avec l'espace client, sous un rôle « représentant
  légal » distinct). `TENANT_ADMIN` peut l'attribuer à un autre collaborateur du dossier : l'attribution d'un droit à un rôle
  d'organisation accepte tout code du catalogue de tenant (`isTenantPermission`, `organization-roles.service.ts`), aucun mécanisme
  neuf. Avec lui, l'arbitrage du PO du 16/12 point 4 : `ia:registre:lire` à `CAB_ASSOCIE` et `DIST_DG`, pas `DIST_ADMIN`.
  **D-ak-1** : les deux codes entrent dans `TenantPermission`, pas dans `permission.enum.ts` (catalogue plateforme : un rôle de
  tenant ne peut pas y porter de droit et `PLATFORM_ADMIN` l'aurait reçu) ; `permission.enum.ts` est donc INCHANGÉ, **aucune
  recopie** vers kyc, catalogue, admin-panel, aucun relais BFF. La forme d'un code de tenant admet deux segments
  (`<module>:<acte>`, code imposé par bilan-service #222), un seul segment reste refusé. **Borne du jeton** : 46 → 52 (D-ak-2), voir
  « Pièges ». Cliché `openapi.json` d'auth à jour ; copie du front resynchronisée (demande de A) : frontend **#103**
  (`src/types/api/openapi/auth.json`, `auth.ts`). Preuves locales en commentaire (auth : 1701/1702 jest, les 4 suites rouges
  chargent le binaire Kafka bloqué par Smart App Control ; lint et tsc verts ; clichés vérifiés par `gen:api --verifier-services`).
  Annonce : stories #1476. **→ C (transmis par la session mère)** : l'audience `espace-client` sur la route de signature de `bilan-service` n'est plus nécessaire en 1.0 (le signataire est un membre du cabinet, audience ordinaire) ; elle le redeviendra avec le rôle « représentant légal » de l'espace client. **Au PO : D-ak-k (arbitré), D-ak-2.** **Arbitrage du PO (17/12) : D-ak-2 CONFIRME pour le lot 9** (borne = union des catalogues + 4, aujourd'hui 54 ; le vrai rempart est `MAX_JETON_OCTETS` 3584 ; story de B au lot 10 : regrouper par famille ou lire `/moi/droits`).

- **→ C (2026-12-15, STORY-1267) : demande « aj », le référentiel social publié par la console (AP-53)** — ✅ **servie par B**
  (15/12) : `auth-service` **#75** (dev `155e95f`) — `referentiel-social:publier` dans `perms[]`, `PLATFORM_ADMIN` seul, 21 codes,
  borne du jeton 45 → 46 (aucune place ne reste), cliché `openapi.json` à jour ; recopie de `permission.enum.ts` (blob identique
  dans les quatre dépôts) : `kyc-service` **#34** (dev `6c5cf5c`), `platform-catalog-service` **#146** (dev `76ee565`),
  `admin-panel` **#55** (dev `4dc40f3`) ; BFF : les six routes de `/api/v1/admin/referentiels/social-tg` relayées vers
  `prospera-paie-service` (`PAIE_SERVICE_URL`, défaut `http://prospera-paie-service:3422/api/v1`), jeton de l'opérateur relayé,
  lectures sous `catalog:read`, écritures sous `referentiel-social:publier`, pas de route de relecture. Preuves locales en
  commentaire de chaque PR (admin-panel : 841/841 unitaires, 372/372 e2e dont 6 cas neufs de la console ; auth : 449/449 +
  roles-client 12/12 + cliché OpenAPI 6/6). Annonce : stories #1453. Non joué : e2e d'auth sur base réelle (étage `verification`,
  changements de comptage 20 → 21 seulement), `docker compose up` (aucun module Nest neuf ; l'invariant de câblage du BFF est vert).

> Entrées d'avant le lot 8 : archivées le 2026-12-01 dans `coordination/journal-groupe-B-archives.md`
> (§ « Réponses aux demandes reçues »).


## ⚠ Contrats

- **2026-12-31, STORY-1418 (poste 2), `prospera-plateforme` :** paquet neuf `@prospera/index-absents` (`indexAbsents(connexion, journal)`, ligne
  `INDEX_ABSENT`). Rien ne change pour l'existant. `mongoose` entre dans les dépendances de développement de la racine.
  Recette de pose, pour chaque groupe : `paquets/index-absents/README.md`.

- **2026-12-24 : STORY-1274, la boucle locale de l'IA — `prospera-plateforme`, `prospera-ia-service`, `prospera-auth-service`, `prospera-agent-instance`, annoncé avant le code.** Contrat complet : `stories/STORY-1274.md`. Ajouts seuls ; étiquette `contrats-ia` à poser par B.
  - **Fait neuf `<module>.realite.constatee@1`** : `propositionId`, `issue` (`PROPOSITION_CONFIRMEE`, `DECISION_CONFIRMEE`, `AUTRE_VALEUR`, `NON_OBSERVABLE`), `definitive`. `propositionId` remplace l'`objetRef` d'AD-14.
  - **Pack cabinet 2026.12** : ligne `apprentissage` `{ horizonJours, attendLaCloture, regle }` sur l'imputation (90 j), le lettrage (90 j) et le rattachement (365 j). Règle publiée avec ses cas d'essai : `qui-avait-raison.json` ; chaque cas dit s'il est `calibrable` (horizon passé et clôture reçue, corrigé ou non ; relecture de B du 24/12, avant l'étiquette).
  - **Proposition** : `provenance.empreinteCalibration` facultatif ; présent, `maturite` vaut `N2`. Le contenu ne change jamais, seule `confiance` bouge.
  - **Routes neuves d'`ia`** : `GET …/apprentissage/qui-avait-raison`, `GET …/apprentissage/calibrations`, `POST …/calibrations/{empreinte}/activer`, `POST …/calibrations/revenir` `{ capacite, empreinte }` (l'`empreinte` active telle que lue ; `409` si elle ne sert plus). Refus : `404 INTROUVABLE`, `409 PROMOTION_REFUSEE`, `503 DROITS_INDISPONIBLES`.
  - **Quatre droits à `CAB_ASSOCIE`, hors du jeton** : `ia:version:promouvoir`, `ia:version:retirer`, `ia:desaccord:lire`, `ia:rapport:lire`. À lire par `GET /moi/droits`.
  - **Réglages** : `IA_CALIBRATION_HEURE`, `IA_CALIBRATION_FENETRE` (30 minutes au moins), `IA_ROLE`, `AUTH_SERVICE_URL` sur `ia` ; `AGENT_IA_CALIBRATION_FENETRE` sur l'agent.

- **2026-12-24 : STORY-1321, `auth-service`, l'alerte à l'ancienne adresse quand un compte change d'e-mail — annoncé avant le code** (après la branche des invitations). Contrat complet et exemple JSON : `stories/STORY-1321.md`, § 3. Ajouts seuls.
  - **Champ neuf `derniereAlerte: { type, etat, motif, le, changementLe, ancienneAdresse } | null`** sur `members[]` de `GET /admin/organizations/{id}` et sur `GET /admin/users`, pour `PLATFORM_ADMIN` et `PLATFORM_SUPPORT` ; clé absente pour tout autre rôle et sur son propre compte. `ancienneAdresse` : `null` sauf si l'alerte a échoué.
  - **Route neuve** : `POST /admin/users/{id}/ancienne-adresse/verification` `{ adresse }` → `{ resultat: "CONFIRMEE" | "DIFFERENTE" | "INCONNUE" }`, mêmes rôles.
  - **L'auteur du changement n'apprend jamais un échec.** Rien ne change dans ses réponses ni dans `GET /users`.
  - **Effet neuf** : changer d'adresse annule le lien « mot de passe oublié » en cours ; changer son mot de passe annule la demande de changement d'adresse en cours.

- **2026-12-24 (suite) : `auth-service`, l'invitation d'un membre ou d'un opérateur qui ne part pas se voit aussi — annoncé avant le code.** Même défaut, même mécanisme et mêmes mots que l'entrée du même jour sur les clients (`CANAL_PAS_PRET`, `derniereRemise`). Ici, tout part par e-mail.
  - **Refus neuf, avant toute écriture** : `422 CANAL_PAS_PRET` (`canal: "EMAIL"`, `motif`) sur `POST /users`, `POST /users/{id}/resend-invitation`, `POST /admin/users`, `POST /admin/organizations/{id}/resend-invitation`. Aucun compte créé ; au renvoi, le lien en cours reste valable et le quota de 3 renvois par heure n'est pas entamé. Pour un opérateur, l'état lu est celui de la plateforme. Notification muette, en panne ou ancienne : on laisse passer.
  - **Renvoi en lot** (`POST /admin/organizations/bulk/resend-invitation`) : la ligne rend `error` avec la raison neuve `CHANNEL_NOT_READY`, les autres lignes continuent.
  - **Champ neuf `derniereRemise: { etat, motif, le } | null`** (mêmes valeurs que pour un client) dans `GET /users` (associé seulement : un collaborateur ne le reçoit pas), `GET /admin/users`, `members[]` de `GET /admin/organizations/{id}`, et la réponse des deux invitations. **`null` dès que le compte n'est plus `INVITED`**, et pour une invitation d'avant ce champ. Pour un client du cabinet, il vaut `null` ici et se lit dans ses accès. Un renvoi le remplace ; l'échec tardif d'un envoi remplacé ne l'écrase pas.
  - **Route neuve : `POST /admin/users/{id}/resend-invitation`**, permission `user:invite`, réponse 200 `{ message }`. Il n'existait aucun renvoi pour un opérateur, et le réinviter rend 409 : son échec se serait vu sans pouvoir se réparer. `404` si ce n'est pas un opérateur, `409` s'il n'attend plus d'activation, `422 CANAL_PAS_PRET`.
  - **Mise en service (moteur, `PUT /interne/organisations/{id}/invitations`)** : aucun refus neuf, une mise en service ne s'arrête pas pour un e-mail ; l'échec se lit dans `derniereRemise`.
  - **« Mot de passe oublié » d'un compte encore invité** : inchangé et muet, il ne touche pas `derniereRemise`.
  - **Précision, second facteur réinitialisé par le support** : `membrePrevenu`, `associesPrevenus` et `operateursPrevenus` à `true` veulent dire « e-mail **mis en file** », jamais « parti » ni « reçu » ; un échec survenu ensuite ne se lit nulle part. `false` : un e-mail au moins n'est pas entré en file. Le code ne change pas. La même règle vaudra pour les « prévenu » du changement de dirigeant (STORY-1316).
  - → A (membres du cabinet) : afficher `ECHOUEE` et le bouton « Renvoyer » ; phrase proposée pour `CANAL_PAS_PRET` : « Votre organisation ne peut pas envoyer d'e-mail pour l'instant. Vérifiez sa passerelle d'envoi. » → D (console) : lire `derniereRemise` des opérateurs et des membres, brancher le renvoi d'un opérateur, traduire `CHANNEL_NOT_READY` ; dire « L'e-mail est en cours d'envoi » plutôt que « prévenu ». La notification (`1c41956`) se fusionne avant auth.

- **2026-12-24 (demande de D) : `auth-service`, l'invitation d'un client qui ne part pas se voit — annoncé avant le code.** Aujourd'hui, un cabinet sans passerelle SMS invite par SMS, rien ne part, et l'accès reste « invité ». Ajouts seuls à `/organizations/me/acces-client` (STORY-1174, FE-167).
  - **Refus neuf, avant toute écriture** : `422 CANAL_PAS_PRET`, avec `canal` (`EMAIL` ou `SMS`) et `motif`, à l'invitation (`POST`) et au renvoi (`POST …/{id}/renvoi`). Aucun compte, aucun accès, aucun renvoi compté ; le lien en cours reste valable. `motif` : `CANAL_NON_CONFIGURE`, `PASSERELLE_NON_CONFIGUREE`, `PASSERELLE_DESACTIVEE`, `DOMAINE_NON_VERIFIE`. Le contrôle vaut pour l'e-mail et le SMS.
  - **Champ neuf sur chaque accès rendu** : `derniereRemise: { etat, motif, le } | null`. `etat` : `EN_COURS` (en file), `ACCEPTEE` (prise en charge par le service de notification ; **ce n'est pas un accusé de réception**), `ECHOUEE`. `motif` : `null` sauf pour `ECHOUEE`, où il vaut l'un des quatre ci-dessus, `NOTIFICATION_INDISPONIBLE` (service injoignable après cinq essais, un peu plus d'une minute) ou `ENVOI_REFUSE` (tout autre refus). `le` : date ISO de cet état. `null` : invitation d'avant ce champ. Jamais de numéro ni d'adresse.
  - **Un renvoi remplace `derniereRemise`** (`EN_COURS`, puis `ACCEPTEE` ou `ECHOUEE`). L'échec tardif d'un envoi remplacé ne l'écrase pas.
  - **`renvois` ne compte plus un envoi échoué** : après un échec, renvoyer reprend sa place, même à trois. **L'écran ne ferme donc pas le bouton sur `renvois >= 3` quand `derniereRemise.etat` vaut `ECHOUEE`.** `409 RENVOIS_EPUISES` reste pour trois renvois vraiment partis.
  - **Renvoyer par e-mail une invitation SMS** : `POST …/{id}/renvoi` accepte un corps facultatif `{ "canal": "EMAIL" }` ; `canal` de l'accès devient `EMAIL`. Sans lui, un cabinet sans passerelle resterait bloqué : retirer puis réinviter la même adresse rend 409. Toute autre valeur : 400. Sans corps, rien ne change.
  - **Service de notification muet, ou version sans `GET /service/canaux/{canal}/etat`** : l'invitation passe (jamais de 500), et l'échec se lit ensuite dans `derniereRemise`. Tant que la notification de D (`1c41956`) n'est pas déployée, un SMS sans passerelle est accepté par elle et se lit encore `ACCEPTEE`.
  - → A (FE-167) : phrases proposées. `CANAL_PAS_PRET` en SMS : « Votre cabinet ne peut pas envoyer de SMS pour l'instant. Invitez par e-mail. » ; au renvoi, un bouton « Renvoyer par e-mail ». `ECHOUEE` : « L'invitation n'est pas partie. Renvoyez-la. » → D : fusionner la notification avant auth.

- **2026-12-24 (demandes de A, FE-165) : STORY-1318, le reporting mensuel corrigé — `prospera-comptabilite-service`, annoncé avant le code.** Contrat complet et exemple JSON : `stories/STORY-1318.md`. Ajouts seuls au JSON de `GET …/reporting/mois/{periode}` : `entete`, `arrete`, `charges`, `chiffres.*.charges`, `serieChiffreAffaires`, `echeancier`, `tresorerie.repartition`, `tresorerie.a30JoursSansRetards`, `obligations.{fiscal,social,complet,sansDate}` (états `DISPONIBLE`, `NON_ETABLI`, `INCONNU`, `INDISPONIBLE`). Route neuve `…/mois/{periode}/apercu`. Refus neufs à l'envoi : 422 `REPORTING_SANS_DIRIGEANT`, 503 `DESTINATAIRES_INDISPONIBLES`, 503 `REPORTING_NOM_INDISPONIBLE`. Complété le 24/12 : `envois[].remise` (consommation de `notification.reporting.remise@1`, § 15) et la route interne du PDF figé pour notification (§ 16).
  → A : l'envoi recalcule tout et fige les chiffres du moment de l'envoi, pas ceux de la clôture (§ 6) ; pas de « chiffres du mois précédent » (relire le mois d'avant). → C : notre sortie ne changera pas quand ta lecture unique remplacera le calendrier (§ 4).

- **2026-12-23 (demande de A, FE-143 ; arbitrage du PO, point 25) : `prospera-dossier-service`, la lecture des dossiers par l'archiviste — annoncé avant le code.** Ajouts seuls : `GET /dossiers` et `GET /dossiers/{id}` ne changent pas, et la fiche complète répond toujours 404 à un archiviste non contributeur.
  - **`GET /api/v1/archives/dossiers`** `?page=` (1 par défaut, 10 000 au plus) `&size=` (25 par défaut, ramené à 100 sans erreur) `&q=` (120 caractères au plus) → `200 { lignes[], total, page, size }`. **Tous** les dossiers du cabinet du jeton, archivés compris, triés par raison sociale puis par identifiant.
  - **`GET /api/v1/archives/dossiers/{id}`** → `200`, la même ligne seule.
  - **Une ligne, cinq champs exactement, toujours présents** : `id`, `raisonSociale`, `statut` (`ACTIF` ou `ARCHIVE`), `archiveLe` (date ISO, `null` si le dossier est actif), `estLeCabinet`.
  - **`q` ne cherche que dans la raison sociale**, sans tenir compte des accents ni de la casse. Pas de recherche par NIF, RCCM ou sigle, contrairement à `GET /dossiers` : une recherche qui répond dirait un numéro que la réponse tait.
  - **Droit** : `ged:fonds:gerer`, lu par `GET /moi/droits` d'`auth-service` (il n'est pas dans le jeton), gardé 60 s au plus. Aucun passe-droit : un administrateur à qui le cabinet l'a retiré est refusé ici.
  - **« Mon cabinet »** : rendu au seul `TENANT_ADMIN`, comme partout dans le service. Pour les autres, il est absent de la liste et de `total`, et sa fiche répond 404.
  - **Refus** : `401` ; `403` `EMAIL_NOT_VERIFIED`, `KYC_NOT_APPROVED`, `ESPACE_CLIENT_HORS_PORTEE` (un client du cabinet), **`DROIT_INSUFFISANT`** (neuf, `details.droit`) ; `404 DOSSIER_INTROUVABLE` (inconnu, mal formé, d'un autre cabinet, ou « Mon cabinet ») ; `400 ORGANISATION_REQUISE`, ou sans code pour un paramètre invalide ; **`503 DROITS_INDISPONIBLES`** (neuf) si `auth-service` ne répond pas ou répond hors contrat : à réessayer, ce n'est pas un refus de droit.
  - **Configuration neuve** : `AUTH_SERVICE_URL` (`http://auth-service:3001/api/v1`). **Obligatoire en production** (amendé le 23/12) : l'image pose `NODE_ENV=production`, donc le conteneur refuse de démarrer sans elle, en la nommant. Ailleurs elle est facultative : absente, ces deux routes seules répondent `503 DROITS_INDISPONIBLES`. Mal formée, le service ne démarre jamais. `AUTH_SERVICE_DELAI_MS` (3 000 par défaut) est facultative.
  - **→ A, C, D : au compose de la racine, avant de reconstruire l'image de dossier.** Service `dossier-service`, sous `environment:` : `AUTH_SERVICE_URL: ${DOSSIER_AUTH_SERVICE_URL:-http://auth-service:3001/api/v1}`. B la pose à la passe Docker de ces deux PR. Au profil de recette : les deux blocs, `dossier-service` et `dossier-essai` (chez `auth-essai`), branche `MNV-archives-recette`.
- **2026-12-23 (demande de A, FE-143 ; arbitrage du PO, point 24) : `prospera-auth-service`, l'associé range aussi les archives — annoncé avant le code.** `ged:lot:numeriser`, `ged:piece:indexer`, `ged:versement:verser`, `ged:physique:gerer` vont aussi à `CAB_ASSOCIE` par défaut. Aucun schéma ne change ; le jeton non plus : les quatre sortent dans `droitsHorsJeton` de `GET /moi/droits`. Les cabinets déjà créés les ont au démarrage de la nouvelle version, sauf si leur surcharge les retire. Détail : `stories/STORY-979.md`, onzième suite. → D : rien à changer dans `document-service`, qui lit ces droits.

- **2026-12-23 (STORY-1312), fusionné, `dossier-service` `dev` `bb1f282` :** un appelant au jeton vérifié est limité à 600 demandes par minute et par route (`THROTTLE_LIMIT_UTILISATEUR`), plus à 100 par IP. Aucune route ni aucun schéma ne change ; `X-RateLimit-Limit` annonce 600 à un utilisateur. Sans jeton vérifié, 100 par IP comme avant.

> Entrées d'avant le lot 8 : archivées le 2026-12-01 dans `coordination/journal-groupe-B-archives.md`
> (§ « ⚠ Contrats »).

- **2026-12-23, STORY-1315 (demande de A, FE-169, onze points) : `prospera-comptabilite-service`, l'import d'écritures retiré, repris et reconnu pièce par pièce — annoncé avant le code.** Fiche : `stories/STORY-1315.md` (tableaux des champs, ce que l'écran retire).
  - **Neuf : `DELETE …/imports/ecritures/{importId}`**, droit `comptabilite:ecriture:saisir`, `200` : `retirees`, `dejaRetirees`, `restantes[]` (les validées, nommées), `fichierLibere`. Le fichier se redépose quand plus aucune écriture ne reste.
  - **Décisions** : `reporterLes[]` et `nouvelles[]`, des noms « AC A-0001 » comme dans `problemes[].ecriture`. `reporter: true` vaut toujours pour tout le fichier.
  - **Aperçu** : `aCreer`, `dejaPresentes[]`, `referencesDePiece[]`, `reportees[]`, `deviseDuDossier`. **Vue d'un import** : `etat`, `ecrituresCreees[].statut` / `numero` / `montant`, `dejaPresentes[]`, `repriseLe`, `interrompu` ; statut neuf `EN_RETRAIT`. Liste : `?limite=` et `?apres=`, toujours un tableau.
  - **Complété le 23/12 (arbitrages du PO, points 17 et 18)** : `contrePassee { ecritureId, statut }`, dans `dejaPresentes[]` et dans les détails d'`ECRITURE_DEJA_IMPORTEE_AUTREMENT` ; `contrePassees`, un compte à part à l'aperçu. → A : deux consignes d'écran dans la fiche.
  - **Problèmes neufs** : `DEVISE_DIFFERENTE_DU_DOSSIER`, `ECRITURE_DEJA_IMPORTEE_AUTREMENT`. **Refus neufs, `409`** : `ECRITURES_DEJA_IMPORTEES`, `RETRAIT_EN_COURS`, `IMPORT_INTERROMPU`. `IMPORT_EN_COURS` vaut désormais pour tout fichier du dossier, et dit `repriseLe`.
  - **`piece`** : un texte qui n'est pas une pièce du dossier devient `referenceDePiece` de l'écriture ; la pièce de l'import la justifie. `PIECE_JUSTIFICATIVE_INCONNUE` ne vise plus que la pièce de l'import.
  - **Un import coupé** est défait par le service, 2 minutes après son dernier progrès, une minute de plus au pire.
  - **Fichier des écritures 1.1.0** : 18e colonne `reference_piece`, à la fin ; l'import lit aussi la 1.0.0. → A (FE-163) : la colonne s'ajoute au format servi, rien à changer.
  - → A (FE-169) : neuf contournements à retirer, listés dans la fiche. Types à régénérer à la fusion de la PR, empilée sur #79.

- **2026-12-23, STORY-1317 (demande de D, mesures de FE-191) : `contrats-ia-v19`, le modèle d'IA prêt — annoncé avant le code.** Fiche : `stories/STORY-1317.md`. N'entre pas dans `contrats-ia-v18`, que D attend.
  - **Motif neuf `MODELE_EN_CHARGEMENT`**, distinct de `MODELE_INDISPONIBLE` (panne) et de `DELAI_DEPASSE` (modèle chargé, trop lent) : dans `redaction@1` (`motifRepli`) et parmi les motifs de non-lecture d'une pièce. Rien n'est envoyé au modèle, la réponse vient tout de suite. Aucun code HTTP neuf : `codes-ia.json` ne change pas.
  - **Santé** : `GET /instance/ia/{organisationId}/sante` gagne `modele`, facultatif, sur la ligne `langage` et sur une capacité qui a son propre modèle : `PRET`, `EN_CHARGEMENT` ou `ABSENT`. `etat` reste `OK` ou `DEGRADE`. `/health` dit le même état sans jamais passer à 503 pour lui.
  - **Délai** : `LLM_DELAI_MS` vaut 90 s par défaut (au lieu de 8 s) et peut dépasser `IA_REPONSE_DELAI_MAX_MS` : le port attend le modèle, pour ses seules capacités de langage. Un appelant d'une capacité de langage doit attendre plus longtemps que lui.
  - **Abandonner une demande** (ajout du 23/12, arbitrage du PO, point 27 ; même `contrats-ia-v19`) : l'appelant **coupe la connexion HTTP** de sa demande. `ia` arrête l'appel jusqu'au serveur du modèle et l'inscrit au registre sous `ABANDONNEE_PAR_L_APPELANT`, ni panne ni délai dépassé ; le motif entre dans `redaction@1` et dans les motifs de non-lecture.
  - **Avoir le gabarit aussitôt** : refaire la même demande avec la **même** `cleIdempotence` ; elle rend le gabarit de la demande abandonnée, sans appeler le modèle. Pour redemander au modèle : clé neuve et `remplace`. Une pièce non lue n'est pas gardée : la même demande la relit.
  - **Par un service métier, la coupure ne se transmet pas seule** : un service qui appelle `ia` pour un écran doit couper son propre appel quand son client coupe.
- **2026-12-23, STORY-1314 (demandes de D pour STORY-1282) : `contrats-ia-v18`, la file d'arbitrage du service d'IA — ✅ étiquette posée le 24/12 (plateforme #77, dev `66f0651`) ; ia #47 en brouillon, passe Docker à venir.** Fiche : `stories/STORY-1314.md` (tableau des champs).
  - **`cabinet/arbitrage@1`**, pack cabinet 2026.11, `EN_SERVICE`, module `automatisations`, portée `DOSSIER`, droit `automatisations:mandat:consulter`. `donnees` : `origine`, `typeAction`, `montantPlafond`, `motif`, `expireLe`, et selon le cas `echeance`, `source`. Exactement la forme de D-1282-22. Dix motifs : les neuf de D-1282-7 et `NON_PRECISE`.
  - **Réservée au service** : `404 INTROUVABLE` par la route du port, pour tout jeton. Elle se demande par `DemandesInternes` (`ia/public.ts`), qui gagne un 4e argument facultatif `{ expireLe }` : futur, 30 jours au plus, sinon `400 DEMANDE_INVALIDE`.
  - **Fait neuf `ia.proposition.decision.refusee@1`** (topic `ia.proposition.decision.refusee`) : `eventId`, `schemaVersion`, `organisationId`, `propositionId`, `module`, `cleIdempotence`, `statutDemande`, `code`, `refuseLe`. Il peut arriver deux fois, avec le même `eventId`.
  - **Un refus est définitif pour sa `cleIdempotence`** : décider à nouveau exige une clé neuve. → D : `decision-{élément}` ne suffit donc plus après un refus.
  - **Codes, version 7** : `LOT_HORS_BORNES` (`422`), levé par la route de décision de D. Aucun code retiré.
  - **Ajout du même jour, même version 7 (demande de D, STORY-1281)** : `DROITS_INDISPONIBLES` (`503`, `ERREUR`, public, AD-11) : `auth-service` n'a pas pu confirmer le droit au moment du geste (panne, délai, réponse hors contrat) ; rien n'est écrit, à réessayer. Même nom, même statut et même sens que dans `comptabilite-service` et `document-service`.
  - → D (1281) : en copiant `contrats-ia-v18`, vider `CODES_EN_ATTENTE` (`src/contrats/codes.ts`). Tant que la ligne y reste, le test « un code en attente du contrat n'est pas encore dans la copie » (`src/contrats/codes.spec.ts`) échoue : c'est son rôle.
  - **Second ajout du même jour, pour STORY-1281, toujours version 7** : `PERSONNE_NON_ASSOCIEE` (`422`, `REFUS`, public, AD-29) : la personne dont on fixe l'autorité n'est pas un associé actif du cabinet. La réponse ne dit pas pourquoi.
  - **Fait neuf `automatisations.mandat.suspendu@1`** (topic `automatisations.mandat.suspendu`, clé `organisationId`) : `eventId`, `schemaVersion`, `organisationId`, `destinataire`, `cause`, `mandatIds[]`, `occurredAt`, tous obligatoires, et `par` ou `delivreur` selon la cause (ligne suivante). Un fait par geste ou par départ constaté ; ni nom, ni montant, ni dossier. Il peut arriver deux fois, avec le même `eventId`. D l'écrit (`automatisations`) et le lit (`notification-service`).
  - **Amendé le même jour, avant l'étiquette : deux causes.** `AUTORITE_ABAISSEE` : `par` obligatoire (le dirigeant qui a abaissé le plafond), `delivreur` interdit, `destinataire` = l'associé qui a délivré les mandats. `DELIVREUR_PARTI` : `delivreur` obligatoire (la personne qui a délivré les mandats n'est plus un associé actif du cabinet : départ, suspension, changement de rôle), `par` interdit, `destinataire` = le dirigeant en place. La notification prévient `destinataire`, sauf s'il est aussi `par`.
  - **Manifeste `automatisations` 1.2.0** : publie ce fait. La seconde cause ne le change pas.
  - **Manifestes** : `automatisations` 1.1.0 (publie `ia.proposition.decidee@1`, consomme le refus, capacité, et sept droits de STORY-1310 qui manquaient) ; `ia` 1.1.0 (publie le refus). Copie au catalogue par B.
  - → C : `comptabilite` émet `ia.proposition.decidee` ; elle peut lire le refus de ses propres décisions, rien ne l'y oblige.

- **2026-12-23, STORY-1313 (demande de A, FE-118 et FE-102) : `prospera-dossier-service`, la zone d'implantation d'un dossier en zone franche — annoncé avant le code.** Fiche : `stories/STORY-1313.md`.
  - **`POST /api/v1/dossiers/{id}/axes`, champ facultatif `zoneImplantation`** : un code publié par le paquet du pays (`I` à `V` au Togo), comparé tel quel, sans changer la casse. Même date d'effet que le reste de la décision. Changer la zone seule est un changement : motif exigé, décision écrite.
  - **`null` retire la zone** (« non renseignée »), avec un motif. Taire le champ ne la retire jamais.
  - **Refus** : `422 ZONE_IMPLANTATION_SANS_REGIME`, une zone est envoyée alors que le régime est `AUCUN` ou absent. `422 ZONE_IMPLANTATION_INCONNUE`, le paquet du pays ne publie pas ce code pour ce régime ; détails `pays`, `regimeDerogatoire`, `zoneImplantation`, `zonesImplantation[]` (codes admis, vide si le régime n'a pas de zones). `400 ZONE_IMPLANTATION_REQUISE`, le corps tait une zone en vigueur ; détail `zoneImplantation`, la zone à renvoyer.
  - **Retour à `AUCUN`** : la zone tombe avec l'agrément, sans avoir à envoyer `null` ; le journal du dossier garde l'ancienne.
  - **Lecture** : `zoneImplantation` dans la réponse du `POST`, dans `effectifs.decision` et dans `historique[]` du `GET …/axes`. Absent avec un régime : zone **non renseignée**, jamais « zone I ». `"I"` : zone I déclarée.
  - **`GET /api/v1/pays` et `/pays/{code}`** : `regimesDerogatoires[]` gagne `zonesImplantation[] { code, region }`, les choix de l'écran. Ce sont les zones que le `POST` accepte.
  - **`dossier.axes.decides`** : `zoneImplantation` facultatif, absent si le régime est `AUCUN` ou la zone non renseignée. `schemaVersion` reste 1, comme pour l'agrément (STORY-496). Même ajout dans l'état publié au moteur.
  - Les décisions déjà prises ne changent pas : elles se lisent sans zone.
  - → C : balance-service ignore aujourd'hui ce champ. **Le lire avant que A n'ouvre la saisie**, sinon une zone saisie entre-temps reste inconnue du calcul. → A : renvoyer la zone en vigueur à chaque décision ; n'ouvrir la saisie qu'après C.

- **2026-12-23, STORY-1316 : `prospera-auth-service`, le support change le dirigeant d'un cabinet — annoncé avant le code.** Fiche : `stories/STORY-1316.md`. Branche empilée sur #85.
  - **`PUT /api/v1/admin/organizations/{id}/dirigeant`**, rôle **`PLATFORM_ADMIN`** seul, 5 par minute. Corps `{ utilisateurId, motif, precision, code }`, tout est obligatoire :
    - `motif` : `PREMIER_ENREGISTREMENT` | `DECISION_DU_CABINET` | `DEPART_DU_DIRIGEANT` | `ERREUR_D_ENREGISTREMENT` | `AUTRE` ;
    - `precision` : les preuves vues, 20 à 200 caractères ; le cabinet les lit, aucun numéro de pièce ;
    - `code` : le code à six chiffres de l'application de **l'opérateur**, vérifié avant toute lecture du cabinet.
  - Réponse 200 : `{ organisationId, dirigeantId, change, ancien: { userId, nom } | null, ancienPrevenu, nouveauPrevenu, operateursPrevenus }`. `ancien` : le dirigeant d'avant, enregistré ou fondateur ; `null` si personne, ou si c'est la même personne. Les trois « prévenu » : `false`, un e-mail au moins n'est pas parti en file ; `null`, il n'y avait rien à envoyer. **Rejeu** (déjà le dirigeant enregistré) : `change: false`, rien d'écrit, aucun e-mail.
  - Refus : 400 (corps) ; 403 (rôle) ; 422 `DESIGNATION_DE_SOI` ; 409 `SECOND_FACTEUR_DE_L_OPERATEUR_REQUIS` ; 422 `CODE_INVALIDE`, `CODE_EXPIRE`, `CODE_DEJA_UTILISE` (détail `essaisRestants`) ; 429 `SECOND_FACTEUR_BLOQUE` ou débit ; 503 `SECOND_FACTEUR_NON_CONFIGURE` ; puis 404 `ORGANISATION_INCONNUE` ; 422 `ORGANISATION_HORS_CABINET` ; 422 `DIRIGEANT_HORS_ORGANISATION` (pas membre actif, ou compte jamais activé, suspendu ou supprimé) ; 422 `DIRIGEANT_EST_UN_CLIENT` ; 422 `DIRIGEANT_DE_LA_PLATEFORME` (le compte porte un rôle de plateforme) ; 422 `DIRIGEANT_NON_ASSOCIE`.
  - **`GET /api/v1/admin/organizations/{id}/dirigeant`**, même rôle : `{ organisationId, etat, dirigeant: { userId, nom } | null, designables[]: { userId, nom, derniereActiviteAt | null } }`. `etat` : les cinq états de STORY-1310. `dirigeant` nomme aussi une personne partie, tant que son compte existe. `designables` : les membres que le `PUT` accepterait, dirigeant enregistré exclu. 404 `ORGANISATION_INCONNUE`, 422 `ORGANISATION_HORS_CABINET`.
  - **Trace**, dans la même transaction que le changement et l'avance de `dv` :
    - la piste du cabinet (`GET /organizations/me/second-facteur/piste`) gagne l'acte **`DIRIGEANT_CHANGE`** : `userId` = le nouveau, `auteurId` = l'opérateur, `parLeSupport: true`, `precision`, et deux champs neufs, `ancienDirigeantId` et `motifDirigeant`, `null` pour les autres actes ;
    - le journal d'administration (`GET /admin/organizations/{id}/audit`) gagne **`ORG_DIRIGEANT_CHANGED`** : `targetUserId`, `reason`, et `previousDirigeantId`, absent ailleurs.
  - **E-mails** : trois modèles demandés à D (`dirigeant-change-nouveau`, `dirigeant-change-ancien`, `dirigeant-change-operateur`).
  - `PUT /interne/organisations/{id}/dirigeant` (moteur) : même forme ; un refus de plus, `422 DIRIGEANT_EST_UN_CLIENT`.
  - Aucun droit neuf, aucun schéma Kafka : `identity.droits.changed@1`, cause `ROLE_METIER`, comme pour la route interne.
  - **Arbitrages du PO du 23/12, points 19 et 20** : routes et refus inchangés. Les preuves et les délais sont tranchés (procédure du support, « Changer le dirigeant d'un cabinet ») ; message d'`ORGANISATION_HORS_CABINET` : « Ce geste ne vaut que pour un cabinet. Cette organisation n'en est pas un. »
  - → D : les modèles et l'écran de la console (demandes du 23/12). → A : l'acte `DIRIGEANT_CHANGE` dans la piste de « Sécurité du cabinet » (demande du 23/12). → C : rien à faire.
  - **Ajout du 23/12 (demande de D pour STORY-1281), annoncé avant le code : `GET /api/v1/organizations/me/associes/{userId}`**, lecture seule. Même branche que 1316.
    - Jeton du membre, organisation du jeton. Réservée à qui a `automatisations:autorite:fixer`, relu en base à chaque appel : `perms[]` du jeton n'est pas lu. `Cache-Control: no-store`.
    - **200** `{ organisationId, userId, etat }`, ces trois clés et rien d'autre ; `userId` en minuscules. `etat` : `ASSOCIE` (appartenance et compte actifs, administrateur ou `CAB_ASSOCIE`) ; `SANS_LE_ROLE` (membre actif, mais collaborateur, autre rôle ou compte client) ; `HORS_DU_CABINET` (inconnu, d'une autre organisation, invité, suspendu ou supprimé : une seule réponse).
    - Refus : 400 `IDENTIFIANT_MALFORME` (`userId` n'a pas 24 caractères hexadécimaux) ; 403 `APPARTENANCE_INACTIVE` (l'appelant n'est plus membre actif, ou son jeton n'a pas d'organisation) ; 403 **`DROIT_DU_DIRIGEANT`** (il n'est pas le dirigeant du cabinet ; vaut aussi hors d'un cabinet) ; 401 et 403 des gardes communes (jeton, e-mail non vérifié). **Jamais 404** : un 404 veut dire que la route n'est pas déployée.
    - → D (1281) : `ASSOCIE`, on écrit ; les deux autres, `PERSONNE_NON_ASSOCIEE` ; toute autre réponse, `DROITS_INDISPONIBLES`, sauf les deux 403, qui se rendent comme ton refus de `autorite:fixer`. → A et C : rien à faire.
  - **Ajout du 24/12 (demande de D pour STORY-1281), annoncé avant le code : `POST /api/v1/interne/associes/etats`**, lecture seule, pour ia, sans jeton d'utilisateur. Même branche.
    - En-tête `Authorization: Bearer <secret>`, où le secret est `ASSOCIES_JETON_IA` : propre à ia, 32 caractères au moins, valable pour cette seule route. Absent ou trop court dans auth : la route refuse tout. Un jeton d'utilisateur, un jeton de service ou le secret du moteur sont refusés.
    - Corps `{ organisationId, userIds }`, rien d'autre : 1 à 100 identifiants, uniques (majuscules et minuscules confondues).
    - **200** `{ organisationId, cabinet, dirigeant, etats: [{ userId, etat }] }` : une ligne par identifiant demandé, dans l'ordre demandé, identifiants en minuscules. `etat` : les trois états de la route ci-dessus, **même règle**. Une personne inconnue n'est jamais une erreur : `HORS_DU_CABINET`. `Cache-Control: no-store`.
    - `dirigeant` : l'identifiant de la personne qui a `automatisations:autorite:fixer` à cet instant (états `ENREGISTRE` et `FONDATEUR` de STORY-1310), sinon **`null`**, jamais absent. Il ne dépend pas de `userIds`.
    - `cabinet` (booléen, toujours présent ; ajouté le 24/12) : l'organisation est un cabinet. **`true`, `dirigeant: null` et tous `HORS_DU_CABINET`** : un vrai cabinet que ses associés ont quitté. **`false`** : une organisation d'un autre type ; `dirigeant` vaut alors `null` et tous sont `HORS_DU_CABINET`, sans que cela dise rien sur eux.
    - Refus : 401 `JETON_DE_SERVICE_INVALIDE` ; **404 `ORGANISATION_INCONNUE`** (corrigé le 24/12 : le premier texte annonçait un 200) ; 400 `IDENTIFIANT_MALFORME` (un identifiant n'a pas 24 caractères hexadécimaux) ; 400 sans code (liste absente, vide, de plus de 100, avec un doublon, ou champ en trop) ; 429 au-delà de `THROTTLE_LIMIT` appels par minute et par adresse (100 par défaut), comptés pour cette route seule, comme les autres routes internes.
    - **`GET /moi/droits`, même jour** : un compte invité ou suspendu n'est plus un membre actif (D-1316-11). Son dirigeant est alors `HORS_DU_CABINET` ; forme et codes inchangés.
    - → D (1281) : ne suspendre que sur un **200 avec `cabinet: true`**. `cabinet: false` ou 404 `ORGANISATION_INCONNUE` : ne rien suspendre, et le signaler. Un 404 sans ce code veut dire que la route n'est pas déployée ; un 401, un 429 ou une panne ne prouvent rien non plus. Le même secret est à poser dans auth et dans ia. → A et C : rien à faire.

- **2026-12-23, STORY-1310, complément : `prospera-auth-service` (#85), qui fixe l'autorité, et la confirmation d'une adresse par un clic — annoncé avant le code.** Fiche : `stories/STORY-1310.md` ; arbitrages du PO du 23/12, points 14 à 16.
  - **`GET /moi/droits` gagne `dirigeant { etat, nom? }`** (contrat `moi-droits` 1.2.0, champ facultatif). `etat` : `ENREGISTRE`, `FONDATEUR`, `INCONNU`, `HORS_DU_CABINET` (le dirigeant n'est plus membre actif), `SANS_LE_ROLE` (membre, mais plus ni associé ni administrateur). Un tableau de la fiche donne, pour chaque état, son sens et la phrase d'écran.
  - `nom` : seulement avec `ENREGISTRE`, `FONDATEUR` et `SANS_LE_ROLE`. **Champ absent** pour une organisation qui n'est pas un cabinet et pour un compte `CLIENT_*`.
  - Le droit et l'état viennent de la même règle : quelqu'un a `automatisations:autorite:fixer` si, et seulement si, `etat` vaut `ENREGISTRE` ou `FONDATEUR` ; c'est la personne nommée.
  - ⚡ **La garde de « fixer l'autorité » ne lit pas `perms[]`** : le jeton d'un ancien dirigeant porte encore le droit jusqu'à 15 minutes. Elle lit `GET /moi/droits?organisationId=…` à chaque geste, avec le jeton de l'appelant et sans cache, et refuse si le droit n'est pas dans `droits` ou si auth ne répond pas. La réponse d'auth est calculée à chaque lecture, sans mémoire (`Cache-Control: no-store`). Les autres droits ne changent pas.
  - **`POST /auth/verify-email` et `POST /auth/confirm-email-change`**, publiques, corps `{ "token": "<jeton du lien>" }` et rien d'autre. Réponse 200 `{ "message": "…" }`, mêmes effets que les `GET`.
    - Refus, sans `code` nommé, à lire sur le statut HTTP : `400` jeton inconnu, expiré ou déjà utilisé (même message pour tous), ou corps mal formé ; `409` pour le changement d'adresse seul, adresse prise entre-temps, demande annulée ; `429` débit, la limite commune d'auth.
    - Les deux `GET` sont `deprecated` ; ils disparaissent dans la PR suivante, avec les liens neufs, dès que les pages appellent les `POST`.
  - → D : la garde de #41, et la page de la console (demandes du 23/12). → A : les pages (demande du 23/12). → C : rien à faire.

- **2026-12-23, STORY-1310 (demande de D pour STORY-1281 ; D-ak-2) : `prospera-auth-service`, onze droits `automatisations:*` et la borne du jeton — annoncé avant le code, complété le 23/12 pour STORY-1282.** Fiche : `stories/STORY-1310.md`.
  - **Dix droits de rôle, dans `perms[]`** : `automatisations:mandat:consulter`, `:mandat:delivrer`, `:mandat:revoquer`, `:interrupteur:basculer`, `:execution:demander`, `:execution:annuler`, `:portee:portefeuille` (codes d'ia #41, `e7435a9`) ; et, pour STORY-1282, `:regle:ecrire`, `:regle:activer`, `:arbitrage:decider`. `CAB_ASSOCIE` les a tous ; `CAB_COLLABORATEUR` a `mandat:consulter` et `arbitrage:decider`.
  - `automatisations:regle:activer` était hors du jeton, à `DIST_DG` : ce rôle le garde, mais `GET /moi/droits` le rend dans `droits` et non plus dans `droitsHorsJeton`.
  - **`automatisations:autorite:fixer`, dans `perms[]` du dirigeant du cabinet seul** : c'est le dirigeant enregistré de l'organisation, sinon son fondateur, tant qu'il est associé ou administrateur. Aucun rôle ne le porte ; le mettre dans un rôle ou une surcharge rend **`422 DROIT_DU_DIRIGEANT`**.
  - Après un changement de dirigeant, `dv` avance (`identity.droits.changed@1`, cause `ROLE_METIER`, schéma inchangé) ; l'ancien dirigeant garde le droit **dans son jeton** jusqu'à sa fin, 15 min par défaut. ⚡ Corrigé le 23/12 : la garde de ce geste ne lit pas le jeton (contrat ci-dessus).
  - **Borne du jeton : 54 → 62 droits**, toujours 3 584 octets. Pire cas mesuré : 61 droits, 3 439 octets ; la dernière place reste libre.
  - ⚡ **Au prochain droit (tous les groupes) : pas dans le jeton.** Il va dans `droits-hors-jeton.ts` d'auth, et votre service lit `GET /moi/droits` (`droits` ∪ `droitsHorsJeton`). Pour rouvrir de la place : sortir d'abord les treize droits que lit `prospera-ia-service` (environ 570 octets), à faire par B avec D. Un test d'auth rougit au 62e droit, une place avant la borne.
  - ⚡ **Une audience de plus dans `AUTH_AUDIENCE` pèse sur tous les jetons** (environ 27 octets). Auth mesure au démarrage, avec les vraies audiences : il refuse de démarrer si le membre le plus chargé ne tient plus dans 3 584 octets. Avec les 25 audiences de la plateforme, il reste à environ 3 130.
  - Communs : cliché `openapi.json` (l'énumération des droits de tenant gagne neuf codes). `GET /moi/droits` gagne `dirigeant` (contrat ci-dessus) ; aucun schéma Kafka touché.
  - → D : #41 change sa seule garde de « fixer l'autorité » (contrat du 23/12 ci-dessus). → A : voir la demande du 23/12. → C : rien à faire.
  - **Liens des e-mails de compte (défaut D-d168-3), même PR, commit à part.** L'invitation d'un membre et la vérification d'adresse ouvrent l'application (`FRONT_PUBLIC_URL` : `/accept-invitation`, `/verify-email`), comme l'invitation d'un client (`/espace/invitation`) ; l'invitation d'un opérateur ouvre la console (`CONSOLE_PUBLIC_URL` : `/accept-invitation`) ; le changement d'adresse reste sur l'API (`APP_PUBLIC_URL`). Les deux variables neuves sont facultatives : absentes, elles prennent l'origine de `PASSWORD_RESET_URL_TENANT` et de `PASSWORD_RESET_URL_PLATFORM`. `APP_PUBLIC_URL` devient obligatoire en `staging` et `production`. Aucune route, aucun gabarit de notification ne change.

- **2026-12-22, arbitrages du PO du 22/12 (points 1 et 17) : `contrats-ia-v17`, pack cabinet 2026.10 — annoncé avant la fusion.** Texte : `coordination/arbitrages-po-groupe-B-2026-12-22.md`.
  - **`piece/lecture@1` repasse de `EN_SERVICE` à `BIENTOT`** : aucune vraie lecture n'a tourné sur un vrai modèle de vision. Le port rend `200 CAPACITE_BIENTOT`, sans rien appeler. La clause C11 de `comptabilite` ne change pas : la garde demande une clause pour chaque ligne `EN_SERVICE`, pas l'inverse. La ligne repassera `EN_SERVICE` avec la preuve (lot 11).
  - **Portée `DOSSIER`** : les `donnees` (`dossier.id`, ou un `dossierId` à toute profondeur) et un `objetRef` de type `dossier` ne nomment aucun autre dossier que `dossierId`, sinon `400 DEMANDE_INVALIDE`. Aucune forme ne change (description de `dossierId` seulement). Servi avec l'ia, après sa passe Docker.
  - **Qui demande suit la règle de qui lit** (ia #42, contrat partagé inchangé) : `POST /ia/{organisationId}/propositions` pour un dossier hors de la portée de l'appelant (ni `TENANT_ADMIN`, ni responsable, ni contributeur) rend `404 INTROUVABLE`, que le dossier existe ou non ; la même `cleIdempotence` pour le même objet sous un autre `dossierId` rend `400 DEMANDE_INVALIDE`. L'affectation arrive par `dossier.created` et `dossier.updated` : un collaborateur dont le fait n'est pas encore reçu est refusé, comme à la lecture.
  - → A (FE-182, FE-190) : pour un `objetRef` de type `dossier`, envoyer l'identifiant du dossier, le même que `dossierId`. → C, D : rien à coder.

- **2026-12-23, FE-166, la dernière activité est gardée sur l'appartenance, et les autres opérateurs sont prévenus : `prospera-auth-service` (#83) — annoncé avant le code.** Corrige à la source une limite du contrat ci-dessous : lue dans les sessions, la preuve d'activité disparaissait avec elles, 7 jours après leur dernier usage.
  - **`derniereActiviteAt`** (associés cités, ignorés, empêchés ; mêmes places, même forme) est désormais un champ de l'**appartenance** : la dernière activité du membre **dans cette organisation**. Un associé de deux cabinets, actif dans l'un seulement, ne compte pas comme présent dans l'autre.
  - Posé quand une session s'ouvre (connexion complète, invitation acceptée) et au rafraîchissement, une fois par jour au plus et par appartenance : la valeur peut retarder d'un jour au plus. Il ne recule jamais. Un rafraîchissement refusé, rejoué ou d'un compte suspendu ne compte pas, ni une connexion « en tant que » d'un compte du jeu de l'essai. `lastLoginAt` garde son sens.
  - **Appartenances d'avant** : reprise au démarrage du service, à partir de la plus récente trace du compte (`lastLoginAt`, sessions encore présentes) ; sans trace, « jamais vu ». Le geste du support reprend d'abord ce qui ne l'est pas encore, et échoue s'il ne peut pas.
  - Le champ ne sort d'aucune autre réponse (membres, organisation, profil, jeton, faits Kafka).
  - **E-mail à chaque autre `PLATFORM_ADMIN` actif**, à chaque geste du support (point 8 des arbitrages, avancé du lot 11) : modèle `second-facteur-reinitialise-support-operateur`, demandé à D. **Réponse 200, ajout** : `operateursPrevenus` (`false` : un e-mail au moins n'est pas parti en file ; `true` aussi quand il n'y a pas d'autre opérateur).
  - `429 SECOND_FACTEUR_BLOQUE` : la phrase ne dit plus « Un associé du cabinet peut vous aider », fausse pour un opérateur, un client ou un associé seul. Le `code` et `debloqueLe` ne changent pas.
  - Ajouts seuls, aucun droit, aucun fait Kafka. → A : rien de plus à faire. → D : une demande du 23/12 (modèle), et `operateursPrevenus` à lire comme `associesPrevenus` dans la console.

- **2026-12-23, FE-166, complète le contrat du 22/12 : `prospera-auth-service`, le support ne réinitialise pas quand un autre associé peut le faire (arbitrage du PO, point 10) — annoncé avant le code.** Même route, `POST /api/v1/admin/organizations/{id}/members/{userId}/second-facteur/reinitialisation`. Ces contrôles viennent après la preuve de l'opérateur et après `MEMBRE_INTROUVABLE`, `COMPTE_DE_LA_PLATEFORME` et `SECOND_FACTEUR_INACTIF`.
  - **« Peut agir »** : un autre `TENANT_ADMIN` de l'organisation, appartenance et compte actifs, non supprimé, dont la dernière activité a **moins de 30 jours**. `derniereActiviteAt` : sa dernière activité dans cette organisation, gardée sur l'appartenance (contrat ci-dessus). Un associé actif jamais vu, ou absent depuis 30 jours, ne compte pas : il est **ignoré**, et nommé.
  - **`409 UN_ASSOCIE_PEUT_AGIR`**, détail `associes[] { userId, nom, derniereActiviteAt }` : il en reste au moins un.
  - **Issue** : le même appel avec `associesEmpeches[] { userId, preuve }` (facultatif ; `preuve` : 20 à 200 caractères), une entrée par associé cité, ni plus ni moins. Sinon **`422 ASSOCIES_EMPECHES_INCOMPLETS`**, détail `raison` (`LISTE` | `PREUVES_IDENTIQUES`) et `associes[]` à jour. Une liste vide vaut une liste absente. Chaque appel demande un **code neuf** de l'opérateur.
  - **`409 DEROGATION_DEJA_UTILISEE`** : une dérogation par organisation et par 30 jours, tenue par la base (collection neuve `derogations_second_facteur`). Un geste refusé ou annulé ne la consomme pas.
  - **Réponse 200**, ajouts : `derogation`, `associesIgnores[] { userId, nom, derniereActiviteAt | null }`, `associesPrevenus` (`false` : un e-mail au moins n'est pas parti en file).
  - **Trace** : la piste (`GET /organizations/me/second-facteur/piste`, `entrees[]`) et le journal d'administration (`GET /admin/organizations/{id}/audit`) gagnent `derogation`, `associesEmpeches[] { userId, preuve, derniereActiviteAt }` et `associesIgnores[] { userId, derniereActiviteAt | null }`. Dans la piste : `false` et listes vides ailleurs ; au journal d'administration : absents ailleurs.
  - **E-mail** à chaque associé cité ou ignoré : modèle `second-facteur-reinitialise-support-associe` (`nom`, `membre`), demandé à D.
  - Ajouts seuls, aucun droit, aucun fait Kafka, aucun manifeste. → A : types à régénérer après la fusion. → D : deux demandes du 23/12.

- **2026-12-22, demande FE-166 de A (#1743) : `prospera-auth-service`, le support de la plateforme réinitialise la double authentification d'un membre ; `audience` et pagination côté associé — annoncé avant le code.**
  - **Route neuve : `POST /api/v1/admin/organizations/{id}/members/{userId}/second-facteur/reinitialisation`**, rôle **`PLATFORM_ADMIN`** seul (ni un rôle de cabinet, ni un autre rôle de la plateforme). Corps `{ motif, precision, code }` : `motif` de la liste de STORY-1172 ; `precision` **toujours obligatoire** (1 à 200 caractères) ; `code` : le code à six chiffres de l'application de **l'opérateur**, vérifié avant toute lecture du compte visé. Réponse 200 `{ etat: 'INACTIF', sessionsFermees, aActiverALaProchaineConnexion, membrePrevenu }` ; `membrePrevenu: false` : l'e-mail n'est pas parti en file, prévenir le membre autrement.
  - **Elle ne donne aucun accès** : graine et codes de secours effacés, défis annulés, sessions fermées ; la connexion suivante exige le mot de passe **puis** un nouvel enrôlement, **même si la règle du cabinet est `FACULTATIVE`**. D'ici là, `POST /users/me/second-facteur/enrolement` et sa confirmation rendent `401 SECOND_FACTEUR_A_ACTIVER` : un jeton encore vivant (15 min) n'enrôle pas un téléphone à la place du membre.
  - Refus : 403 (rôle) ; 409 `SECOND_FACTEUR_DE_L_OPERATEUR_REQUIS` (l'opérateur n'a pas activé la sienne) ; 422 `CODE_INVALIDE`, `CODE_EXPIRE`, `CODE_DEJA_UTILISE` (détail `essaisRestants`) ; 429 `SECOND_FACTEUR_BLOQUE` (cinq codes faux, quinze minutes) ou débit (5 par minute et par adresse) ; 422 `REINITIALISATION_DE_SOI` ; 404 `MEMBRE_INTROUVABLE` (organisation ou membre inconnu, supprimé, ou d'une autre organisation : même réponse) ; 422 `COMPTE_DE_LA_PLATEFORME` (la cible porte un rôle de plateforme) ; 409 `SECOND_FACTEUR_INACTIF` ; 503 `SECOND_FACTEUR_NON_CONFIGURE`.
  - **Trace** : `REINITIALISE` dans la piste du cabinet (auteur, motif, précision, date) avec **`parLeSupport: true`** ; et une ligne `MEMBER_SECOND_FACTOR_RESET` (valeur neuve) au journal d'administration (`GET /admin/organizations/{id}/audit`). Écrites dans la même transaction que l'effacement.
  - **`GET /organizations/me/second-facteur`**, `membres[]` : `audience` (`cabinet` | `espace-client`), comme `EnrolementRequisDto` (#82) ; `aActiver` vaut `false` pour un membre `SUSPENDU`, et `true` pour un membre réinitialisé par le support tant qu'il ne s'est pas enrôlé.
  - **`GET /organizations/me/second-facteur/piste`** : `entrees[]` gagne `audience` (celle du membre concerné ; `null` s'il n'a plus d'appartenance) et `parLeSupport` ; la réponse gagne `suivant` (`null` à la fin), à repasser dans **`?avant=`** ; `400 CURSEUR_INVALIDE` pour un curseur inconnu ou d'une autre organisation. `limite` ne change pas (50 par défaut, 200 au plus).
  - Communs (D-L8-1) : cliché `openapi.json` ; collection neuve `reenrolements_second_facteur`. Aucun droit, aucun fait Kafka, aucun manifeste. `POST /users/{id}/second-facteur/reinitialisation` (associé) ne change pas.
  - → A : ajouts seuls ; types à régénérer après la fusion ; l'écran peut dire « réinitialisée par le support » sur `parLeSupport`. → D : deux demandes (« Demandes aux autres groupes » du 22/12) : le modèle d'e-mail, **à fusionner avant auth**, et la console.

- **2026-12-22, STORY-1255 (lot 10, n° 18) : l'accord de l'entreprise aux repères de secteur, `contrats-agent-v1.15` et une lecture dans `prospera-dossier-service` — annoncé avant le code.** Fiche : `stories/STORY-1255.md` (forme complète, états, refus). Texte de l'accord et de la clause : **PROVISOIRE**, à valider par un juriste ; tant qu'il l'est, **aucune valeur ne sort**.
  - **→ A (FE-183, écart 2) — la lecture de l'état de l'accord par dossier** : `prospera-dossier-service`, **`GET /api/v1/dossiers/{dossierId}/accord-reperes`**, droit de lire le dossier (aucun droit neuf), fermée au jeton du client. Rend `accord { etat, donneLe, donnePar, retireLe, retirePar, versionTexte }`, `cabinet { etat: ACCEPTEE | ABSENTE, le, par, referenceContrat }`, `texte { version, statut, corps }`, `contribue`, `motifs[]`. `accord.etat` : `NON_DONNE` (le registre ne sait pas si une demande est partie), `DONNE`, `A_RENOUVELER` (texte changé depuis), `RETIRE` (avec qui et quand). `donnePar` et `retirePar` sont des identifiants, pas des noms. `404 DOSSIER_INTROUVABLE` ; **`503 REGISTRE_DES_CONSENTEMENTS_INDISPONIBLE`** quand le registre ne répond pas : ce n'est jamais un état. Aucune route pour demander, donner ou retirer l'accord dans cette story : pas de bouton actif.
  - **Contrats de l'agent** (ajouts seuls) : vocabulaire des finalités en version `2` (`reperes-sectoriels`, portée `DOSSIER` ; les trois autres inchangées) ; commandes `ACCORD_DONNER` et `ACCORD_RETIRER`, au jeton du dirigeant de l'entreprise (`CLIENT_DIRIGEANT`) seul ; `accords { enVigueur, empreinte }` à la copie du registre (aucun identifiant de dossier ne part) ; `agregats-reperes@1` au contact (10 entreprises, 3 cabinets, 30 % ; plancher k = 5) ; `valeurs-reperes@1` ; exécuteur et contact 1.13.0. Déploiement : `centrale-service` et `prospera-apprentissage-service` d'abord, l'agent ensuite.
  - **→ C (`bilan-service`), non pressant** : la sortie des valeurs demandera une route interne, `POST /api/v1/interne/reperes-sectoriels/valeurs` (forme dans la fiche), appelée par l'agent avec les seuls dossiers dont l'accord est en vigueur. À placer après la relecture juridique. Q-PO-1239-3 confirmé : au retrait, la ligne reste gardée, rien ne sort. → D : rien à faire.

- **2026-12-22, demandes FE-162 de A (#1727 et #1730) : `prospera-comptabilite-service`, les lignes du relevé de l'opérateur proposées au Brouillard, et un manquant de caisse par vol passé en HAO — annoncé avant le code.**
  - **Routes neuves**, sous `/api/v1/dossiers/{dossierId}/exercices/{exerciceId}/portefeuilles/{portefeuilleId}` :
    - **`GET …/releve`** (`?du=`, `?au=`, AAAA-MM-JJ), droit `comptabilite:dossier:consulter`, rien d'écrit : `{ portefeuilleId, compte, journal, compteDeTresorerieId, lignes[], compteurs }`. Une ligne : `{ ligneId, date, libelle, reference?, nature: OPERATION | FRAIS | COMMISSION, sens: CREDIT | DEBIT, montant, devise, compteEnFace, etat, ecritureId?, ecrituresProches[]?, motif? }` ; `montant` en francs entiers (balance le donne en centièmes), `null` si la ligne ne se convertit pas. `etat` : `A_PROPOSER`, `PROPOSEE` (son écriture existe, `ecritureId`), `PEUT_ETRE_DEJA_PASSEE` (une écriture du portefeuille lui ressemble, `ecrituresProches[]`), `NON_PROPOSABLE` (`motif` : `DEVISE_NON_TENUE`, `MONTANT_NON_ENTIER`, `DATE_HORS_EXERCICE`).
    - **`POST …/releve/ecritures`** `{ lignes: string[] (1 à 200), confirmees?: string[] }`, droit `comptabilite:ecriture:saisir` : une écriture par ligne choisie, dans le journal MMxx du portefeuille, à la date de la ligne. Réponse 200 `{ resultats: [{ ligneId, issue: PROPOSEE | DEJA_PROPOSEE | REFUSEE, ecritureId?, refus? { code, message, details? } }], proposees, dejaProposees, refusees }`. Une ligne `PEUT_ETRE_DEJA_PASSEE` est refusée (`ECRITURE_PROCHE_EXISTANTE`) tant que `confirmees` ne la cite pas. Un rejeu ne double rien.
  - **L'écriture** : le portefeuille (5520xx) en face de 6317 pour des frais, 7072 pour une commission (la table servie par `PortefeuilleDto.imputation`), **471** pour une opération à identifier. `origine: FLUX`, `fait.type: LIGNE_DE_RELEVE` (valeur neuve de l'énumération, aussi dans le filtre `?fait=` des écritures), `fait.id` = l'identifiant de la ligne chez balance, `fait.releve { nature, portefeuilleId, compteTresorerieId, importId? }`, pièce de type `RELEVE_OPERATEUR`. Le 471 attend son compte : après la fusion de la PR #77 de D (elle remplace #72), une écriture `origine: FLUX` ne se valide pas tant qu'une de ses lignes est au 471 (422 `COMPTE_EN_ATTENTE`), sauf si le comptable l'y garde par « Changer le compte » (`attenteAssumee`). Aucun frais n'est calculé : seuls les montants du relevé sont repris.
  - **Lecture de balance** : au jeton du membre (`GET …/tresorerie/comptes`, `GET …/tresorerie/{compteId}/releves`) ; variable neuve et facultative `BALANCE_SERVICE_URL`. Refus : 503 `RELEVE_INDISPONIBLE` (`details.raison`) ; 409 `COMPTE_DU_RELEVE_ABSENT` (aucun compte de trésorerie `MOBILE_MONEY` ne porte le compte 5520xx), `COMPTE_DU_RELEVE_AMBIGU` ; 409 `PORTEFEUILLE_FERME` à l'écriture.
  - **Décision d'un écart de caisse** (`POST …/arretes/{id}/decision`) : un **manquant** admet aussi **831** « Charges H.A.O. constatées » et ses subdivisions (SN, et SMT qui y renvoie), en plus des classes 4 et 6. Tout autre compte de classe 8 reste refusé (`CONTREPARTIE_INTERDITE`) ; l'excédent ne change pas. `arretes-de-caisse@1` passe en 1.1.0. Choix par défaut, **non validé par un expert-comptable**.
  - Communs (D-L8-1) : manifeste `comptabilite` **0.33.0** (une lecture ; empilé sur 0.32.0, #76 → #75 → #74), cliché `openapi.json`, `app.module.ts` (module `releve-operateur`). Aucun droit neuf, aucun fait Kafka neuf, aucune collection neuve. Recopie au catalogue par B, après la fusion du code.
  - → A : FE-162 lit `GET …/releve` et propose par `POST …/releve/ecritures` ; types à régénérer après la fusion. → C : le rapprochement du relevé avec le journal 5520xx (#1727) reste à C ; l'écriture proposée porte l'identifiant exact de la ligne (`fait.id`) et sa référence sur la ligne du portefeuille, de quoi l'apparier. Souhait, non bloquant : `importId` sur `LigneReleveResponseDto`, pour que la pièce nomme le lot importé (à défaut, elle nomme le compte de trésorerie). → D : rien à faire.

- **2026-12-22, demande FE-163 de A (#1731, complétée par #1735) : `prospera-comptabilite-service`, les phrases des anomalies nomment le tiers et la devise, l'aperçu du fichier des écritures, la lecture de la piste, les anomalies de l'exercice — annoncé avant le code.**
  - **`phrase` d'une anomalie** (`GET …/periodes/{periode}/anomalies`, STORY-1157) : elle nomme le tiers (son nom au registre des tiers du dossier) et la devise (« FCFA » pour XOF et XAF). Exemples : « La facture SG-5521 de SODIGAZ est inscrite 2 fois (94 400 FCFA la dernière fois, le 2026-04-15). » ; « Le compte 401100 de SODIGAZ est débiteur de 50 000 FCFA au 2026-04-30. ». Une ligne de collectif sans tiers (`tiersId` nul) : « Le compte 401100 est débiteur de… », sans « de ce tiers ». Un tiers absent du registre garde l'ancienne tournure (« du même fournisseur », « de ce tiers »). Les dates restent en AAAA-MM-JJ.
  - **Additif, à côté de la phrase** : `tiersNom` (présent quand `tiersId` l'est ; `null` sans tiers ou hors du registre) et `devise` (`XOF`, `XAF` ; absente si les écritures lues sont en plusieurs devises). L'identité et l'empreinte d'une anomalie ne changent pas : les levées posées restent valables.
  - **Catalogue `anomalies-du-journal@1`, version 1.0.0 → 1.1.0** (`GET …/anomalies/regles`) : `SANS_PIECE` prend le libellé « Une écriture importée n'a que la pièce de son import » (la règle ne change pas) ; `PAIEMENT_PORTEFEUILLE_NEUF` passe de `EN_PREMIER` à **`A_VERIFIER`** et son `detail` dit qu'elle regarde le compte du dossier qui paie, pas celui du fournisseur payé, et que ce sens n'est pas validé par un expert-comptable. Codes, comptes, seuils et évaluateurs inchangés ; `aValiderParExpert` reste vrai partout. Effet : ce point compte dans `compteurs.aVerifier`, plus dans `enPremier`.
  - **Routes neuves, lecture seule, rien d'écrit** :
    - **`GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/anomalies`** (`?gravite=`, `?etat=`), droit `comptabilite:dossier:consulter` : les mois commencés de l'exercice en un appel. Réponse `{ dossierId, exerciceId, du, au, contrat, version, referentiel, mois[], anomalies[] }` ; `mois[]` : `{ periode, du, au, statutDeLaPeriode, dateDeReference, regles[], compteurs }` ; `anomalies[]` : l'anomalie du mois, plus `periode`. Un point de solde (tiers à l'envers, compte d'attente) revient, avec le même `id`, dans chaque mois où il tient : lever se fait toujours par mois.
    - **`GET …/exercices/{exerciceId}/fichiers-des-ecritures/apercu`** (`?periode=AAAA-MM`), droit `comptabilite:piste:consulter` : `{ perimetre, periode?, du, au, exerciceClos, ecritures, lignes, totalDebit, totalCredit, devises[] }`, avec les règles de l'export (409 `AUCUNE_PERIODE_CLOSE`, `PERIODE_NON_CLOSE` ; 404 `PERIODE_INCONNUE`), sans fichier ni entrée de piste. Il ne prédit pas 422 `FICHIER_TROP_VOLUMINEUX`.
    - **`GET …/exercices/{exerciceId}/piste`** (`?limite=`, 20 par défaut, 1 à 100), droit `comptabilite:piste:consulter` : `{ dossierId, exerciceId, entrees: [{ rang, acte, objet: { type, id }, auteurId, le }], total }`, la plus récente d'abord, sans les données de l'acte. La piste des travaux d'inventaire (FE-161) lit des déclarations, pas la chaîne : elle ne convient pas ici.
  - Communs (D-L8-1) : manifeste `comptabilite` **0.32.0** (trois lectures ; empilé sur la 0.31.0 de FE-161, #75, elle-même sur #74), cliché `openapi.json`. Aucun droit neuf, aucun fait neuf. Recopie au catalogue par B, après la fusion du code.
  - → A : FE-163 peut retirer son remplacement de « de ce tiers » et ses douze appels ; types à régénérer après la fusion. → C, D : rien à faire. La dette « droits de la session » (#1735) est rattachée à une autre story.

- **2026-12-22, demande FE-161 de A (#1722, complétée par #1723 ; non prioritaire) : `prospera-comptabilite-service`, le détail du calcul des dépréciations et une lecture de la piste des travaux d'inventaire — annoncé avant le code.**
  - **Additif** à `GET /api/v1/dossiers/{d}/exercices/{e}/depreciations/creances` (`CalculDesDepreciationsDto`, STORY-1150), rien ne change ni ne disparaît :
    - chaque client (`DepreciationDuClientDto`) reçoit **`creances[]`** (obligatoire, vide pour un client sans créance ouverte) : ses lignes ouvertes au `au` du calcul, après imputation des règlements non lettrés, de l'échéance la plus ancienne à la plus récente. Une ligne : `cle` (`<ecritureId>:<rang>`, la clé du lettrage), `ecritureId`, `numero` (de l'écriture, absent s'il n'y en a pas), `reference` (celle de la ligne, sinon le numéro de pièce ; `null` sinon), `compte`, `dateEcriture`, `echeance`, `retard` (jours depuis l'échéance au `au` ; négatif ou nul : non échue), `ttc` et `ht` restants, `tranche` (le `code` de sa tranche dans `tranches[]`). La somme des `ttc` (et des `ht`) d'un client est son `ttc` (et son `ht`).
    - `procedure` (client en procédure) garde `tauxPointsDeBase` et reçoit `version`, `motif`, `pieceId` (s'il y en a une), `declarePar` (identifiant de l'utilisateur), `declareLe` (date-heure) : ceux de la déclaration en vigueur (`PUT /dossiers/{d}/depreciations/procedures/{tiersId}`).
  - **Route neuve, lecture seule** : **`GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/travaux-inventaire/piste`**, droit `comptabilite:dossier:consulter` (celui des travaux d'inventaire), rien d'écrit. Réponse `{ dossierId, exerciceId, evenements[] }`, par date-heure croissante. Un événement : `nature`, `le` (date-heure), `par` (identifiant de l'utilisateur), `motif?`, `pieceId?`, et le bloc de sa nature :
    - `TRAVAIL_DECLARE` → `travail { etape, version, statut, aucuneOperation, ecritures[] }` (les déclarations des étapes de l'exercice, STORY-1152) ;
    - `BAREME_VALIDE` → `bareme { version, tranches[] }` (les versions du barème du cabinet, écrites par l'associé, STORY-1150) ;
    - `PROCEDURE_DECLAREE` → `procedure { tiers { id, code, nom }, version, tauxPointsDeBase }` (`null` : procédure levée) ;
    - `CREANCE_PERDUE` → `creancePerdue { ecritureId, statut, numero?, dateEcriture, tiers { id, code, nom }, ttc, tvaRegularisee, valideePar?, valideeLe? }` (les écritures `IRRECOUVRABLE` de l'exercice ; `motif` déclaré, `pieceId` de la pièce justificative, `par`/`le` = la saisie) ;
    - `RISQUE_ECRIT` → `risque { risqueId, version, nature, classement, description, montantEstime, probabilite, date, fin? }` (les versions du registre des risques et charges du dossier, STORY-1151) ;
    - `PROVISIONS_REVUES` → `revue { version, au, decisions[] { risqueId, version, decision, besoin, existant }, ecritures[] }` (les revues de l'exercice, STORY-1151).
    - Le barème (cabinet), les procédures et le registre (dossier) ne sont pas propres à un exercice : leur historique entier est rendu, daté ; l'écran filtre.
  - Refus : ceux de `GET …/travaux-inventaire` (400 `IDENTIFIANT_MALFORME` ; 403 ; 404 dossier ou exercice ; 503), sans les 422 du calcul.
  - Communs (D-L8-1) : `EcrituresModule` (un service de lecture de plus), manifeste `comptabilite` **0.31.0** (une lecture ; empilé sur la 0.30.0 de « au », #74), cliché `openapi.json`. Recopie de la 0.31.0 au catalogue par B, après la fusion du code.
  - → A : FE-161 lit `creances[]` sous chaque client, la procédure complète, et sa piste par la route neuve ; types à régénérer depuis le cliché après la fusion. → C, D : rien à faire.

- **2026-12-22, demande « au » de A (FE-167, écart 3 ; copie C et D) : `prospera-comptabilite-service`, une lecture « ce qui manque au dossier » — annoncée avant le code.**
  - Route neuve, lecture seule : **`GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/periodes/{periode}/manques`** (`periode` = `AAAA-MM`, comme les anomalies et les contrôles du mois), droit `comptabilite:dossier:consulter`, rien d'écrit. Réponse : `{ dossierId, exerciceId, periode, du, au, statutDeLaPeriode, manques[], compteurs, sources }`.
  - Un manque : `id` stable, `nature` (`ECRITURE_SANS_PIECE` | `VERSEMENT_NON_ATTRIBUE` | `FACTURE_ILLISIBLE`), `libelle` lisible par le dirigeant, `montant` (entier exact, ou `null`), `devise`, `date` (`AAAA-MM-JJ` ou `null`), `origine` : `{ type: 'ECRITURE', ecritureId, numero, journal }` | `{ type: 'COMPTE_D_ATTENTE', compte, ecritures[] }` | `{ type: 'PIECE_DE_LOT', lotId, pieceId, documentId }`. Ordre : écritures, puis versements, puis factures ; par date dans chaque nature.
  - Trois sources, **toutes lues dans la comptabilité** : (1) l'anomalie `SANS_PIECE` ouverte du mois (STORY-1157), une ligne par écriture citée (50 au plus, comme l'anomalie) ; (2) le contrôle `COMPTE_D_ATTENTE_NON_SOLDE` à expliquer au dernier jour du mois (STORY-1148), une ligne par compte d'attente en défaut ; (3) les factures des lots de l'exercice (STORY-1097) que l'OCR ne lit pas (`ILLISIBLE`, ni inscrites ni en échec de dépôt), statut relu chez `document-service` par la route qui existe déjà (`GET /dossiers/{d}/pieces`). Une anomalie levée ou un point expliqué ne manque plus. **Rien à coder chez D.**
  - `sources` : `{ ecrituresSansPiece, versementsNonAttribues, facturesIllisibles }`, chacune `LUE` | `NON_EVALUEE` | `INDISPONIBLE`. Si `document-service` ne répond pas, la route rend les deux autres et `facturesIllisibles: 'INDISPONIBLE'` (pas de 503). `compteurs` : le nombre de manques par nature.
  - Refus : ceux des anomalies du mois (400 `IDENTIFIANT_MALFORME`, `PERIODE_MALFORMEE` ; 403 ; 404 ; 409 tenue ; 422 `MONTANT_HORS_BORNE` ; 503 `DOSSIER_SERVICE_INDISPONIBLE`).
  - Communs (D-L8-1) : module neuf `manques` dans `app.module.ts` ; `FacturesModule` exporte `FacturesService` ; manifeste `comptabilite` **0.30.0** (une lecture ; la copie du service, restée à 0.26.0, reprend en même temps les clauses C11 des 0.27.0 → 0.29.0 de `main`) ; cliché `openapi.json`. Recopie de la 0.30.0 au catalogue par B, après la fusion du code.
  - **Un 471 gardé compte encore (D-au-6, arbitrage du PO du 22/12, point 33)** : une ligne que le comptable garde volontairement au 471 (`attenteAssumee`, #77 de D) et qui n'est pas soldée reste dans `manques[]`. Elle en sort quand le compte est soldé ou quand le point `COMPTE_D_ATTENTE_NON_SOLDE` est expliqué. → A : FE-167 la montre cochée, modifiable, comme les autres.
  - → A : FE-167 lit la route pour le mois que le cabinet clôt et pré-remplit la liste (cochée, modifiable) ; types à régénérer depuis le cliché après la fusion. → D : rien à faire. → C : pour information.

- **2026-12-22, dettes FE-168 (demandes de A du 22/12, points 4 et 5 ; copie D, auteur de STORY-1174) : `auth-service`, audience dans `EnrolementRequisDto` et lien d'invitation du dirigeant — annoncé avant le code.**
  - `EnrolementRequisDto` (réponse `enrolementRequis` de `POST /auth/login` et de `POST /auth/accept-invitation`, STORY-1172) : champ additif **obligatoire `audience`**, `'cabinet' | 'espace-client'`. `espace-client` = le compte porte un rôle client (`CLIENT_*`, la même règle que l'audience du jeton, D-1174-3) ; `cabinet` = tout autre membre. Rien d'autre ne change (défi, durée, routes `…/enrolement`). Cliché `openapi.json` d'auth régénéré.
  - Lien de l'invitation d'un **client** (`acces-client`, création et renvoi) : `${APP_PUBLIC_URL}/espace/invitation?token=…` au lieu de `${APP_PUBLIC_URL}/auth/accept-invitation?token=…`. Même jeton, même `POST /auth/accept-invitation`. Les invitations des membres du cabinet ne changent pas. Le gabarit `invitation-espace-client` de notification-service reçoit le lien tel quel (variable `lien`) : rien à changer chez lui. ⚡ Base corrigée le 23/12 (STORY-1310) : `${FRONT_PUBLIC_URL}`.
  - → A : FE-168 envoie vers `/espace/activation` seulement si `audience = 'espace-client'` ; types à régénérer depuis le cliché d'auth après la fusion. → D : aucun changement de route ni de jeton.
  - BFF `prospera-admin-panel-service` : `.env.example` liste l'origine du front cabinet (`http://localhost:3100`) en plus de la console (`:3110`). Réglage seul, aucun code.

- **2026-12-22, demande « av » de A (FE-167, points 1, 10 et 12 ; copie D, auteur de STORY-1174) : `auth-service`, routes `acces-client` ouvertes au collaborateur, noms des membres, date d'activation — annoncé avant le code.** Amende D-1174-7 (« associé seul ») pour l'invitation, la lecture et le renvoi.
  - `GET /organizations/me/acces-client` : ouvert au **collaborateur** (`TENANT_USER` actif du cabinet, ni `CLIENT_*` ni `CAB_ARCHIVISTE`, sinon `403 ACCES_CLIENT_RESERVE_AU_CABINET`), `dossierId` **obligatoire** pour lui (`400 DOSSIER_ID_REQUIS`), dossier de **sa portée** seulement. La portée est celle de `dossier-service` (responsable ou contributeur) : `auth-service` relaie le jeton de l'appelant sur `GET /dossiers/{id}` (patron de STORY-167) ; hors portée ou d'un autre cabinet ⇒ `404 DOSSIER_INTROUVABLE` (anti-énumération, comme `dossier-service`) ; `dossier-service` injoignable, lent, autre réponse ou `DOSSIER_SERVICE_URL` absente ⇒ `503 PORTEE_INDISPONIBLE` (fermé par défaut). L'associé : inchangé (tout le cabinet, sans appel).
  - `POST /organizations/me/acces-client` et `POST …/{id}/renvoi` : ouverts au collaborateur, même garde et même portée (le `dossierId` du corps ; celui de l'accès pour le renvoi, hors portée ⇒ `404 ACCES_CLIENT_INTROUVABLE` comme un inconnu). `DELETE …/{id}` : **associé seul**, inchangé.
  - `AccesClientVueDto` : champ additif **`activeLe`** (ISO 8601 ou `null`) : la date d'activation du compte client (acceptation de l'invitation, champ neuf `users.activatedAt` posé à toute activation ; repli `emailVerifiedAt` pour un compte activé avant av ; `null` si jamais activé).
  - Noms des membres : **`GET /users`** (même route, même forme `PaginatedUsersDto`) ouvert au collaborateur, sans les comptes clients (`CLIENT_*`, filtrés en base, `total` compris) et sans `phone` ni `lastLoginAt` ; l'associé : inchangé. Les clients d'un dossier se nomment par `GET …/acces-client?dossierId=`.
  - Configuration : variable neuve **`DOSSIER_SERVICE_URL`** d'`auth-service` (préfixe compris, `…/api/v1`, sans défaut d'hôte) ; compose racine `${AUTH_DOSSIER_SERVICE_URL:-http://dossier-service:3009/api/v1}`, recette idem. Cliché `openapi.json` d'auth régénéré.
  - → A : FE-167 retire la carte « réservé à l'associé » quand la PR est fusionnée ; types à régénérer depuis le cliché d'auth ; `useMembresCabinet` marche tel quel pour le collaborateur. → D : D-1174-7 amendé (lecture, invitation, renvoi au collaborateur sur sa portée ; retrait à l'associé).
- **2026-12-22, STORY-1270 (lot 10, n° 14) : `contrats-ia-v16` — annoncé avant le code.** Fiche : `stories/STORY-1270.md`.
  - `contrats/ia/modeles-heberges.json` (+ schéma, `ia.modele.licence_verifiee`, part « hébergé », v1) : la fiche de licence des modèles ouverts hébergés chez Money Vibes (rétention 0, aucun entraînement), lue le 22/12 sur les fiches Hugging Face : `glm-5` (MIT, `PAR_DEFAUT`), `qwen2.5-72b-instruct` (Qwen License, commerciale sous conditions), `mistral-large-3` (Apache-2.0), `qwen2.5-vl-32b-instruct` (Apache-2.0, vision), `mistral-large-instruct-2411` (MRL, `ECARTE`). Fiche à part : `modeles-langage.json` (instance, agent) ne change pas.
  - `redaction.schema.json` (`redaction@1`) : `motifRepli` admet **`TRANSFERT_NON_DECLARE`** (GABARIT seulement). AC bloquant (arbitrage du PO du 17/12, point 7) : vers un modèle hors de l'instance, un champ `TEXTE_LIBRE` ne part que déclaré par le gabarit ou par l'exploitant (`LLM_TEXTE_LIBRE_HORS_INSTANCE`) ; sinon le gabarit, une ligne `REFUS_PASSERELLE`, rien d'envoyé.
  - Côté `prospera-ia-service` : garde au démarrage en production en ligne (modèle à la fiche, `LLM_API_KEY` exigée vers un hôte externe) ; gabarit de déploiement `deploiement/modele-heberge/` (vLLM). Aucune route, aucun fait, aucun code d'erreur neuf.
  - → A : `redaction.motifRepli` peut valoir `TRANSFERT_NON_DECLARE` ; l'écran affiche `mention` comme pour les autres motifs ; types à régénérer après la fusion. → D : une capacité de langage de D qui envoie un texte libre vers un modèle hébergé doit le déclarer (gabarit ou `LLM_TEXTE_LIBRE_HORS_INSTANCE`).
- **2026-12-22, STORY-1273 : `contrats-ia-v14`, pack cabinet 2026.9 — `dossier/sante@1` passe `EN_SERVICE`** (clause C11 de `comptabilite` 0.29.0, finalité `sante-dossier`, prospera-stories #1707, main `9d29c9e`, demande de B servie par C). Plateforme #72 (dev `3b28be0`, étiquette `contrats-ia-v14` posée à 04:43) ; aucun schéma ni code changé ; seule `assistant/copilot@1` reste `BIENTOT`. Recopies : `comptabilite` 0.29.0 au catalogue et, avec la v14, dans `prospera-ia-service` (ia #38, brouillon). → A (FE-182) : la capacité est servie dès la fusion d'ia-service, `module: "comptabilite"`, `dossierId` obligatoire.
  - ⚠ **Collision de numéro** : l'annonce de STORY-1269 (04:39, juste en dessous) réservait aussi `contrats-ia-v14` ; l'étiquette est déjà posée et recopiée pour 1273. **1269 prend `contrats-ia-v15`** (et le pack suivant, 2026.10, s'il touche le pack) ; ses contenus annoncés ne changent pas.
- **2026-12-22, STORY-1269 (lot 10, n° 13) : `contrats-ia-v14` et `contrats-agent-v1.14` — annoncés avant le code.** Fiche : `stories/STORY-1269.md`.
  - `contrats/ia/paliers-materiel.json` (+ schéma, `ia.materiel.palier` v1, daté, PROVISOIRE) : P0, P1, P2, leurs seuils (processeurs, mémoire, mémoire graphique, disque), modèle par défaut, budget de latence ; `contrats/ia/modeles-langage.json` (+ schéma, `ia.modele.licence_verifiee`) : la fiche de licence modèle par modèle (P1 `qwen2.5-7b-instruct-q4_k_m`, P2 `qwen2.5-32b-instruct-q4_k_m`, Apache-2.0 ; `qwen2.5-3b-instruct` licence Qwen Research, non vérifiée pour une instance) ; `redaction@1` : `motifRepli` admet **`PALIER_INSUFFISANT`** (GABARIT seulement).
  - `contrats/agent/contact-requete.schema.json` : `supervision.materiel` facultatif (palier mesuré, palier du contrat, écarts `PALIER_INSUFFISANT`, langage `ACTIF`/`DESACTIVE` et motif, modèle, date) ; `agent-executeur.openapi.json` : `GET /supervision` le rend. La centrale recopie v1.14 **avant** qu'un agent le porte (corps fermé).
  - Côté `prospera-ia-service` : variables `IA_PALIER`, `IA_PALIER_CONTRAT` (local seulement), `IA_ENVIRONNEMENT` (`IA_CAPACITE_ESSAI=ACTIVE` refusée hors `DEVELOPPEMENT`/`RECETTE`, arbitrage du 16/12 point 3) ; point d'entrée `migrer` (rôle MongoDB du registre, point 5). Aucune route, aucun fait, aucun code d'erreur neuf.
  - → A : `redaction.motifRepli` peut valoir `PALIER_INSUFFISANT` (instance sous son palier) ; l'écran affiche `mention` comme pour les autres motifs ; types à régénérer après la fusion. → D : une pile de recette qui pose `IA_CAPACITE_ESSAI=ACTIVE` doit poser `IA_ENVIRONNEMENT=RECETTE`.

- **2026-12-22, intégration de STORY-1273 par le poste 1 (lot 10) : `contrats-ia-v13` (après `contrats-ia-v12`), pack cabinet 2026.8 — une ligne `BIENTOT`, aucun schéma ni code changé.** Annoncé avant la fusion de la PR plateforme :
  - module `comptabilite` (D-1273-4 confirmé : trois des cinq sources, déjà au pack) : `dossier/sante@1` (le score de santé du dossier client : note sur cent expliquée, cinq variables fermées, une information jamais bloquante, montrée au cabinet seulement), portée `DOSSIER` (D-1273-12 : `dossierId` obligatoire, sinon `422 DOSSIER_REQUIS` ; seuls les affectés du dossier la demandent et la lisent).
  - Côté `prospera-ia-service` (PR `MNV-1273-integ`, qui remplacera ia #19) : `ficheSanteDuDossier(service)` inscrite au montage (`capacites-fabriquees.ts`), copies épinglées `contrats-ia-v13` ; aucune route, aucun fait, aucun code d'erreur neuf.
  - → C : clause C11 du manifeste `comptabilite` (« Demandes ») ; B passe alors la ligne à `EN_SERVICE`. → A (FE-182, onglet « Score de santé ») : d'ici là, le port rend `200 CAPACITE_BIENTOT` ; contrat d'appel inchangé (« ⚠ Contrats » du 18/12, fiche), `dossierId` obligatoire ; types à régénérer après la fusion d'ia-service.
- **2026-12-22, STORY-1272 : `contrats-ia-v12`, pack cabinet 2026.7 — `cabinet/redaction-sourcee@1` passe `EN_SERVICE`** (clause C11 de `missions` 0.11.0, finalité `redaction-sourcee`, prospera-stories #1701, main `222ae7a`, demande de C). Aucun schéma ni code changé ; seule `assistant/copilot@1` reste `BIENTOT`. Recopies : manifeste `missions` 0.11.0 au catalogue et, avec la v12, dans `prospera-ia-service` (PR qui remplace ia #25). → A (FE-190) : la capacité est servie dès la fusion d'ia-service, `module: "missions"`, `dossierId` obligatoire.
- **2026-12-22, intégration de STORY-1272 par le poste 1 (lot 10) : `contrats-ia-v11` (après `contrats-ia-v10` de la demande « at »), pack cabinet 2026.6, motif de repli `SANTE_IMPLICITE`.** Annoncé avant la fusion de la PR plateforme :
  - pack cabinet : une ligne `BIENTOT`, module `missions` : `cabinet/redaction-sourcee@1` (la rédaction sourcée : lettre de mission, courrier au client, note à l'OTR, relance d'honoraires), portée `DOSSIER` (`dossierId` obligatoire, sinon `422 DOSSIER_REQUIS`) ; D-1272-10 confirmé (un seul module, `missions`).
  - `contrats/ia/redaction.schema.json` (`redaction@1`) : `motifRepli` admet **`SANTE_IMPLICITE`** (ajout à une liste fermée, en `GABARIT` seulement). Arbitrage du PO du 17/12, point 3, AC bloquant de 1272 : **vers un modèle hors de l'instance, une demande dont un texte libre est médical (lexique fermé) n'est plus refusée en `422` ; elle rend le gabarit**, mention « Rédigé sans modèle de langage : version simplifiée », motif `SANTE_IMPLICITE`, une ligne `REFUS_PASSERELLE` au registre, aucun octet envoyé. Un champ **classé** santé reste `422 SANTE_HORS_INSTANCE` (AD-27). Vaut pour **toute** capacité de langage du service (1253, 1254, 1272, l'essai).
  - Côté `prospera-ia-service` (PR qui remplace ia #25) : crochet facultatif `verifier(texte, donnees)` du gabarit de langage (D-1272-7) : un texte de modèle qu'il refuse est jeté, motif `REPONSE_INVALIDE` (aucun motif neuf) ; jeton `ANCRAGE_REDACTION` lié à `AncrageLegal` (corpus `corpus-legal-tg@2025.1`). Aucune route, aucun fait, aucun code d'erreur neuf.
  - → A (FE-190, et tout écran qui montre une rédaction) : `redaction.motifRepli` peut valoir `SANTE_IMPLICITE` ; l'écran affiche `mention` comme pour les autres motifs ; types à régénérer après la fusion. → C : clause C11 du manifeste `missions` (« Demandes »). → D : une capacité de langage de D (1281, 1282) suit la même règle de santé implicite.
- **2026-12-21, intégration de STORY-1271 par le poste 1 (lot 10) : `contrats-ia-v9`, pack cabinet 2026.4.** Une ligne `BIENTOT`, aucun schéma ni code changé :
  - module `comptabilite` : `piece/lecture@1` (la lecture d'une pièce que l'OCR ne lit pas), portée `DOSSIER` (`dossierId` obligatoire, sinon `422 DOSSIER_REQUIS`).
  - Côté `prospera-ia-service` (PR qui remplace ia #24) : ajouts à la passerelle (`LLM_MODELES_CAPACITES`, `lire`), champ `vision` des fiches, corps JSON porté à 2,5 Mo (`413` au-delà) ; aucune route, aucun fait, aucun code d'erreur neuf.
  - → C : clause C11 du manifeste `comptabilite` quand `document-service` appelle la capacité ; B passe alors la ligne à `EN_SERVICE`. → D (STORY-1207, FE-172) : d'ici là, le port rend `CAPACITE_BIENTOT` ; contrat d'appel inchangé (fiche, « Ce que 1207 doit savoir »), `dossierId` obligatoire.
- **2026-12-21, reprise de STORY-1250 à 1254 par le poste 1 : `contrats-ia-v8`, pack cabinet 2026.3.** Six lignes `BIENTOT`, aucun schéma ni code changé :
  - module `bilan` : `bilan/langage-clair@1` ; module `balance` : `balance/controle-explique@1`, `balance/rattachement@1`, `balance/rattachement-recalcule@1` ; toutes de portée `DOSSIER` ;
  - module `comptabilite` : `cabinet/tresorerie-13-semaines@1` et `cabinet/impact-mesure@1`, de portée `ORGANISATION` (l'entrée est une liste de dossiers) : l'associé seul (`TENANT_ADMIN`) les demande et les lit.
  - → C : clause C11 des manifestes `bilan` et `balance` quand leur module appelle la capacité ; B passe alors la ligne à `EN_SERVICE`. → A (FE-181, FE-182, FE-046) : d'ici là, le port rend `CAPACITE_BIENTOT` ; les onglets Trésorerie, Dossiers fragiles et Impact d'une mesure ne concernent que l'associé.
- **2026-12-21, correctif de STORY-1248 : `contrats-ia-v7`, la portée d'une capacité (prospera-plateforme #65, arbitrage du PO du 17/12, point 12).**
  - Chaque fiche de capacité déclare sa portée. **`DOSSIER`** : `dossierId` obligatoire dans la demande, sinon `422 DOSSIER_REQUIS` (code neuf, `codes-ia.json` v6). **`ORGANISATION`** : la capacité ne se demande et ne se lit que par qui voit tout le portefeuille (`TENANT_ADMIN`, soit `CAB_ASSOCIE`), sinon `404` ; un `dossierId` y est refusé (`422 ENTREE_NON_DECLAREE`).
  - Une proposition stockée sans `dossierId` n'est plus visible par droit seul : elle est de portée organisation, `TENANT_ADMIN` seulement.
  - Le catalogue (`GET /ia/{organisationId}/capacites`) sert `portee` sur chaque ligne en service (ajout facultatif au schéma).
  - → D : `comptabilite/imputation@1` et `comptabilite/lettrage@1` sont de portée `DOSSIER` ; `comptabilite-service` passe déjà `dossierId`, rien à changer. → A (FE-181, FE-182) : types à régénérer après la fusion d'ia-service ; un collaborateur ne voit plus aucune proposition de tout le portefeuille. → Poste 2 (ia #5 → #25) : B ajoute `portee` à chaque fiche à l'intégration, rien à refaire.
- **2026-12-19, STORY-1272 (poste 2) : la rédaction sourcée (lettre de mission, courrier au client, note à l'OTR, relance d'honoraires), AUCUN contrat de plateforme, aucune route, aucun fait, aucun manifeste, aucun code ; AUCUN fichier partagé de B touché.**
  `prospera-ia-service`, module propre `src/modules/ia/redaction/` (`ServiceRedaction`, `ModuleRedaction`, fiche fabriquée `ficheRedactionSourcee()`), base `dev` (**aucune dépendance** à 1249 ni à 1253 : leurs formes sont recopiées) ;
  fichier daté `referentiels/redaction-sourcee-togo.json` (prospera-stories, `redaction-sourcee@0`, amorce « à relire par un expert-comptable »), copié à l'octet dans `src/vendor/redaction/` (`ORIGINE.json`, empreinte vérifiée au démarrage). `codes-ia.json` reste v4/v5/v6 (`contrats-ia-v6`).
  Capacité **`cabinet/redaction-sourcee@1`** (famille `redaction`, `REGLE` — `LANGAGE` seulement si le modèle a écrit —, `ANALYSE`, `N0`, `NON_ENGAGEANT`, `effets: []`, droit `ia:capacite:consulter`, `langage` déclaré), via le port unique quand 1248 l'inscrira.
  - **Entrée** (`donnees`) : `type` (`LETTRE_DE_MISSION | COURRIER_CLIENT | NOTE_OTR | RELANCE_HONORAIRES`) et `objet` (liste fermée par type, fichier daté) ; `destinataire`, `expediteur` ; `date` (relance) ; `faits[]` `{ id, texte, source? { type, ref, extrait? } }` (type de source dans une liste fermée ; **un fait sans source donne une phrase `NON_SOURCEE`**) ; `factures[]` (relance : `{ id, numero?, dateFacture, echeance, montant }`, entier FCFA, la facture est sa propre source) ; `articles[]` (note à l'OTR, résolus par l'ancrage légal) ; `clause { code, segments[] { id, texte, verrou? } }`, `segmentId`, `segmentTexte` (reformulation d'**un** passage libre d'une clause). Toute clé hors de la liste du document ⇒ `ENTREE_HORS_LISTE`.
  - **Sortie** (`contenu`) : `portee: "BROUILLON"`, `etat: "A_RELIRE"`, `phrases[]` `{ code, type: FORMULE | FAIT | NON_SOURCEE, texte, sources[] }` (**un `FAIT` a au moins une source**), `sourcage` (`SOURCEE` | `PARTIELLE`), `texte`, `mentions[]`, `articles[]` cités (version du corpus, empreinte), `articlesRefuses[]` (écartés, dits), `reformulation?`, `synthese?` (relance : factures échues, non échues, total) ; le **port** y ajoute `redaction { texte, mode: LANGAGE | GABARIT, mention, motifRepli }`. Les phrases font foi ; `redaction.texte` est le texte proposé (D-1272-7).
  - **Sans proposition** (`RIEN_A_PROPOSER` + motif) : `ENTREE_HORS_LISTE`, `ENTREE_ILLISIBLE`, `TYPE_HORS_LISTE`, `OBJET_HORS_LISTE`, `SEGMENT_VERROUILLE`, `AUCUN_FAIT_SOURCE`, `AUCUNE_FACTURE_ECHUE`.
  - **Garanties** : un article n'est cité que s'il est dans le corpus (sans ancrage lié : aucun article, `ANCRAGE_INDISPONIBLE`) ; aucun verdict fiscal, aucune pénalité ; **le texte d'un segment verrouillé ne part jamais** (`clause` hors du gabarit de langage) et la lettre de mission n'est jamais réécrite ; jamais envoyé, aucun effet, aucune route.
  - → B (1248) : ligne `cabinet/redaction-sourcee@1` (module `missions`, à confirmer) au pack cabinet et `ficheRedactionSourcee(service)` au catalogue, après la fusion ; clause C11 du manifeste `missions` (C). → B (après 1249) : lier le jeton `ANCRAGE_REDACTION` à `AncrageLegal` (`useExisting`). → B (après 1271) : un crochet `verifier` facultatif sur `GabaritDeRedaction` (D-1272-7). → A (FE-190) : « Ce que l'écran lit » de la fiche. → C (`missions`) : la reformulation est une **proposition**, jamais appliquée seule, rejouée contre la règle commune. ⚠ Commun : `ia.module.ts` reçoit `imports: [ModuleRedaction]` (même ligne que #13, #19 → #23). Détail : `stories/STORY-1272.md`.
- **2026-12-19, STORY-1253 (poste 2) : l'impact d'une mesure sur le portefeuille, courrier prêt, AUCUN contrat de plateforme, aucune route, aucun fait, aucun manifeste, aucun code.**
  `prospera-ia-service`, module propre `src/modules/ia/mesure/` (`ServiceMesure`, `ModuleMesure`, fiche fabriquée `ficheImpactMesure()`), **empilé sur 1252** (`ModuleMesure` importe `ModuleTresorerie` ; PR de code en base `MNV-1252`) ;
  fichier daté `referentiels/mesures-portefeuille-togo.json` (prospera-stories, `impact-mesure@0`, amorce), copié à l'octet dans `src/vendor/mesure/` (`ORIGINE.json`, empreinte vérifiée au démarrage). `codes-ia.json` reste v4/v5/v6 (`contrats-ia-v6`).
  Capacité **`cabinet/impact-mesure@1`** (famille `simulation`, `REGLE`, `ANALYSE`, `N0`, `NON_ENGAGEANT`, `effets: []`, droit `ia:capacite:consulter`), via le port unique quand 1248 l'inscrira.
  - **Entrée** (`donnees`, deux champs : `mesureId`, `dossiers` 1 à 100 **de la forme de 1252**) : la mesure se **choisit** dans la liste fermée du fichier daté, elle ne se décrit pas (toute autre clé ⇒ `ENTREE_HORS_LISTE`, identifiant hors liste ⇒ `MESURE_HORS_LISTE`). **La liste des mesures part vide** (aucune mesure publiée, aucune inventée) : toute demande rend `RIEN_A_PROPOSER` / `MESURE_HORS_LISTE` jusqu'à la première mesure (Q-PO-1253-1).
  - **Sortie** (`contenu`) : `regle` (`impact-mesure@0`), `versionRegle`, `statutRegle`, `avertissement`, `portee: "INFORMATION"`, `simulation: true`, `mesure` (titre, `source.statut` OFFICIELLE | A_VALIDER, `effet` REPORT_ECHEANCE : nature, `de`, `a`), `synthese` (concernes, nonConcernes, nonEvalues, montantTotal, sousZeroLeves, sousZeroSubsistants, sousZeroApparus, impactsNonEvalues), `dossiers[]` (concernés d'abord, par montant décroissant) `{ dossierId, nature, etat (CONCERNE | NON_CONCERNE | NON_EVALUE), motif?, echeances[] (avant, apres, montant, source), montant, impact?, courrier? }` ; `impact` = `{ etat: EVALUE, avant, apres { plusBas, sousZero, verdict }, ecartPlusBas, sousZero { evolution, phrase } }` **tiré de `prevoirDossier` appelé avant et après**, ou `{ etat: NON_EVALUE, motif }` (jamais « aucun impact ») ; `courrier` = `{ etat: A_RELIRE, phrases[] { type FORMULE | FAIT, texte, sources[] }, texte, redaction { mode GABARIT, mention }, avertissement? }` : **toute phrase FAIT a une source**, aucun verdict ni nombre de trésorerie dans le courrier. `sources[]` de la proposition : la mesure puis un `{ type: "impact-mesure", ref: <dossier.id> }` par dossier concerné ou non évalué ; `confiance` 1 ou 0,7.
  - → B (1248) : ligne `cabinet/impact-mesure@1` (module `comptabilite`) au pack cabinet et `ficheImpactMesure(service)` au catalogue, après la fusion de #22 puis de cette PR ; poser `simulation: true` pour la famille `simulation` si B le veut ; clause C11 du manifeste `comptabilite` (C). → A (FE-182, onglet « Impact d'une mesure ») : lire `mesure`, `synthese`, `dossiers[]`, `courrier.phrases[]` ; « Marquer relu » est la décision de la proposition (A), `NON_EVALUE` ne se montre jamais « sans impact » ; sans mesure, « Aucune mesure publiée ». → C : une mesure entre par une nouvelle version du fichier daté (texte officiel, effet), jamais par une route. ⚠ Commun : `ia.module.ts` reçoit `imports: [ModuleMesure]` (même ligne que #13, #19, #20, #21, #22). Détail : `stories/STORY-1253.md`.
- **2026-12-19, STORY-1271 (poste 2) : la lecture d'une pièce que l'OCR ne lit pas (modèle de vision), AUCUN contrat de plateforme, aucune route, aucun fait, aucun manifeste, aucun code ; DES AJOUTS à la passerelle, annoncés avant la PR.**
  `prospera-ia-service`, module propre `src/modules/ia/lecture-piece/` (`ServiceLecturePiece`, `ModuleLecturePiece`, fiche fabriquée `ficheLectureDePiece()`) ;
  fichier daté `referentiels/lecture-piece-togo.json` (prospera-stories, `lecture-piece@0`, amorce « à relire par un expert-comptable »), copié à l'octet dans
  `src/vendor/lecture-piece/` (`ORIGINE.json`, empreinte vérifiée au démarrage). `codes-ia.json` reste v4/v5/v6 (`contrats-ia-v6`). Capacité **`piece/lecture@1`** (famille
  `lecture-pieces`, `LANGAGE`, `EXTRACTION`, `N0`, `NON_ENGAGEANT`, `effets: []`, droit `ia:capacite:consulter`), via le port unique quand 1248 l'inscrira.
  - **Entrée** (`donnees`, trois champs facultatifs, au moins `texte` ou `images`) : `typePiece` (`FACTURE` | `CAPTURE_TRANSACTION`, sinon l'assistant classe), `texte` (celui de l'OCR, ≤ 20 000 caractères), `images[]` (≤ 3 pages `{ mime, base64 }`, chacune ≤ 500 000 octets décodés), **fournis par `document-service`** (le service d'IA ne lit pas un PDF et ne va chercher aucun fichier). Clé de plus ⇒ `422 ENTREE_NON_DECLAREE`.
  - **Sortie** (`contenu`) : `portee: "PRE_REMPLISSAGE"`, `aConfirmer: true`, `typePiece`, `champs[]` (un par champ de la liste FERMÉE du type : `code`, `libelle`, `statut` SUR | A_RELIRE | NON_LU, `valeur` normalisée au format de `piece-extraction` ou `null`, `confiance` 0..1, `citation`, `motif`, `phrase`), `synthese`, `controles[]` (`HT_TVA_TTC` : signale, plafonne, ne corrige rien), `ecartes`. `sources[]` = une par champ lu ; `provenance.versionLangage` = le modèle. **Sans lecture** : `200 RIEN_A_PROPOSER` + motif (`PASSERELLE_INACTIVE`, `MODELE_DE_VISION_ABSENT`, `TRANSFERT_NON_DECLARE`, `SANTE_IMPLICITE`, `MODELE_INDISPONIBLE`, `DELAI_DEPASSE`, `REPONSE_INVALIDE`, `JOURNAL_INDISPONIBLE`, `PIECE_SANS_CONTENU`, `ENTREE_INVALIDE`, `TYPE_INCONNU`, `PIECE_ILLISIBLE`) : la pièce reste à saisir, aucune erreur.
  - **AJOUTS à la passerelle (à signaler à B, demande ci-dessous)** : `client.ts` (contenu en parties texte/image, `pourLeModele`), `passerelle/lecture.ts` (les formes), `configuration.ts` (`parCapacite`, variable **`LLM_MODELES_CAPACITES`** : le modèle par capacité, AC du point 6 du PO), `passerelle.service.ts` (`PasserelleDeLangage.lire`, ne lève jamais, déclaration de transfert `horsInstanceDeclare`, santé implicite sur le texte, journal avant l'envoi), `capacites/fiche.ts` (champ facultatif `vision`), `propositions/port.service.ts` (appelle `vision.lire` avant la règle ; une fiche sans `vision` passe comme avant), `main.ts` (corps JSON à 2,5 Mo). Rien n'est retiré ni renommé.
  - → B (1248) : ligne `piece/lecture@1` (module `comptabilite`, à confirmer) au pack cabinet et `ficheLectureDePiece(service)` au catalogue, après la fusion ; clause C11 du manifeste `comptabilite` (C). → D (STORY-1207, FE-172 « assistant ») : contrat d'appel et forme de la réponse dans la fiche, section « Ce que 1207 doit savoir ». ⚠ Commun : `ia.module.ts` reçoit `imports: [ModuleLecturePiece]` (même ligne que #13, #19, #20, #21 et 1252). Détail : `stories/STORY-1271.md`.
- **2026-12-19, STORY-1252 (poste 2) : la trésorerie à 13 semaines et les dossiers fragiles, AUCUN contrat de plateforme, aucune route, aucun fait, aucun manifeste, aucun code.**
  `prospera-ia-service`, module propre `src/modules/ia/tresorerie/` (`ServiceTresorerie`, `ModuleTresorerie`, fiche fabriquée `ficheTresorerie13Semaines()`) ;
  fichier daté `referentiels/tresorerie-13-semaines-togo.json` (prospera-stories, `tresorerie-13-semaines@0`, amorce « à relire par un expert-comptable »), copié à l'octet dans
  `src/vendor/tresorerie/` (`ORIGINE.json`, empreinte vérifiée au démarrage). `codes-ia.json` reste v4/v5/v6 (`contrats-ia-v6`). Capacité **`cabinet/tresorerie-13-semaines@1`** (famille
  `prevision`, `REGLE`, `ANALYSE`, `N0`, `NON_ENGAGEANT`, `effets: []`, droit `ia:capacite:consulter`), via le port unique quand 1248 l'inscrira.
  - **Entrée** (`donnees`, un champ : `dossiers`, 1 à 100) : `{ id, nature (ENTREPRISE | ASSOCIATION | SFD), tresorerie? { debut (lundi), soldeDeDepart { montant, source } | null, historique[] { lundi, encaissements, decaissements, source }, echeances[] { id, date, nature (FACTURE_CLIENT | FACTURE_FOURNISSEUR | PAIE | CNSS | TVA | IMPOT | LOYER | EMPRUNT), montant, source } }, chargesFixesMensuelles?, creancesClients? { total, plusDe90Jours, source }, ventes? { mois, montant, montantAnneePrecedente, source } }` ; francs entiers ; l'appelant fournit tout (aucune lecture de service). Clé de plus (un critère, un seuil, un verdict…) ⇒ `RIEN_A_PROPOSER` / `ENTREE_HORS_LISTE` ; valeur hors règle ⇒ `ENTREE_ILLISIBLE`.
  - **Sortie** (`contenu`) : `regle`, `versionRegle`, `statutRegle`, `avertissement`, `portee: "INFORMATION"`, `synthese`, `dossiers[]` (fragiles d'abord) `{ dossierId, nature, etat (PREVU | SANS_PREVISION | HORS_CHAMP), motif?, verdict (FRAGILE | A_SURVEILLER | SAIN | NON_EVALUE), verdictLibelle, prevision? { regle T-01, debut, soldeDeDepart, habituel, semaines[13] { rang, lundi, encaissements, decaissements, solde, flux[] }, plusBas, sousZero, horsFenetre[] }, raisons[] { code T-02 | T-03 | C-05 | S-01, niveau, phrase, regle, valeurs, sources[] }, nonEvalues[], pistes[] }`, `fragiles[]` (fragiles et à surveiller, les sains ne sont pas listés) ; `RIEN_A_PROPOSER` + motif (`AUCUN_DOSSIER`, `AUCUN_DOSSIER_EVALUABLE`, `ENTREE_HORS_LISTE`, `ENTREE_ILLISIBLE`). Jamais bloquant, donnée manquante = « non évaluée » (jamais zéro), critères en liste fermée du fichier daté.
  - → B (1248) : ligne `cabinet/tresorerie-13-semaines@1` (module `comptabilite`) au pack cabinet et `ficheTresorerie13Semaines(service)` au catalogue, après la fusion ; clause C11 du manifeste `comptabilite` (C). → A (FE-182, onglets Trésorerie et Dossiers fragiles) : lire `dossiers[]`, `fragiles[]`. → 1273 : variable `treso` = `verdict` (absente pour `NON_EVALUE`). → 1253 : `ServiceTresorerie.prevoirDossier` avant/après une mesure. ⚠ Commun : `ia.module.ts` reçoit `imports: [ModuleTresorerie]` (même ligne que #13, #19, #20, #21). Détail : `stories/STORY-1252.md`.
- **2026-12-19, STORY-1250 (poste 2) : le rattachement d'un compte inconnu, écart annoncé / recalculé, AUCUN contrat de plateforme, aucune route, aucun fait, aucun manifeste, aucun code.**
  `prospera-ia-service`, module propre `src/modules/ia/rattachement/` (`ServiceRattachement`, `ModuleRattachement`, fiches fabriquées `ficheRattachement()` et `ficheRattachementRecalcule()`) ;
  fichier daté `referentiels/rattachement-compte-togo.json` (prospera-stories, `rattachement-compte@0`, amorce « à relire par un expert-comptable »), plus les plans `plan-comptable-syscohada.json`, `plan-comptable-sycebnl.json` et la `table-de-passage-syscohada.json`, copiés à l'octet dans `src/vendor/rattachement/` (`ORIGINE.json`, empreintes vérifiées au démarrage). `codes-ia.json` reste v4/v5/v6 (`contrats-ia-v6`). **Deux capacités**, via le port unique quand 1248 les inscrira :
  - **`balance/rattachement@1`** (famille `recommandation`, `REGLE`, `RECOMMANDATION`, `N0`, `JURIDIQUE_OU_FINANCIER` donc jamais `AUTO`, effets `rattachement`, droit `ia:capacite:consulter`) : une proposition par compte inconnu. **Entrée** (`donnees`) : `referentiel` (`SYSCOHADA` | `SYCEBNL`), `compte { numero, libelle?, soldeDebit, soldeCredit }` ; clé de plus ⇒ `ENTREE_HORS_LISTE`. **Sortie** (`contenu`) : `cible { numero, libelle, classe }`, `provenance { type: PREFIXE | LIBELLE, prefixe?, mots?, phrase }`, `ecart { solde, avant.horsEtats, apres.horsEtats, poste?, phrase }`, `valeurRetenue { cible }` (ce que la décision `ia.proposition.decidee@1` portera en `valeurRetenue`), `confiance` ; `RIEN_A_PROPOSER` + motif (`COMPTE_DEJA_CONNU`, `AUCUN_RAPPROCHEMENT`, `RAPPROCHEMENT_AMBIGU`, `CONFIANCE_INSUFFISANTE`, `COMPTE_ILLISIBLE`, `REFERENTIEL_INCONNU`, `ENTREE_HORS_LISTE`). Décision : `ACCEPTEE`, `MODIFIEE` (`VALEUR_CORRIGEE`, `valeurRetenue.cible`), `REJETEE` (`INCORRECTE`).
  - **`balance/rattachement-recalcule@1`** (famille `controle-coherence`, `REGLE`, `ANALYSE`, `N0`, `NON_ENGAGEANT`, `effets: []`) : l'écart de la balance après des décisions. **Entrée** : `referentiel`, `comptes[]`, `decisions[] { propositionId, numero, statut, cible? }` (l'appelant donne les décisions ; aucune relecture du registre, D-1250-5). **Sortie** : `comptes[]` (`RATTACHE` | `RATTACHE_SANS_POSTE` | `EN_ATTENTE` | `REFUSE` | `SOLDE_NUL`), `postes[]`, `ecart.avant` / `ecart.apres`, `synthese` ; sans décision `RIEN_A_PROPOSER` / `AUCUNE_DECISION`, décision incohérente ⇒ `DECISION_INCOHERENTE` (aucun résultat partiel).
  - → B (1248) : deux lignes au pack cabinet (module `balance`) et `ficheRattachement(service)` / `ficheRattachementRecalcule(service)` au catalogue après la fusion ; clause C11 du manifeste `balance` (C). → A (FE-181, FE-046) : lire `contenu.cible`, `provenance.phrase`, `ecart.phrase`. ⚠ Commun : `ia.module.ts` reçoit `imports: [ModuleRattachement]` (même ligne que #13, #19, #20). Détail : `stories/STORY-1250.md`.
- **2026-12-19, STORY-1251 (poste 2) : le contrôle de balance qui explique, AUCUN contrat de plateforme, aucune route, aucun fait, aucun manifeste, aucun code.**
  `prospera-ia-service`, module propre `src/modules/ia/controle-balance/` (`ServiceControleBalance`, `ModuleControleBalance`, fiche fabriquée `ficheControleDeBalance()`) ;
  fichier daté `referentiels/explications-controle-balance-togo.json` (prospera-stories, `explications-controle-balance@0`, amorce « à relire par un expert-comptable »), copié à l'octet dans
  `src/vendor/controle-balance/` (`ORIGINE.json`, empreinte vérifiée au démarrage). `codes-ia.json` reste v4/v5/v6 (`contrats-ia-v6`). Capacité **`balance/controle-explique@1`** (famille
  `controle-coherence`, `REGLE`, `ANALYSE`, `N0`, `NON_ENGAGEANT`, `effets: []`, droit `ia:capacite:consulter`), via le port unique quand 1248 l'inscrira.
  - **Entrée** (`donnees`, un champ : `rapport`) : le rapport de `balance-service` tel que servi (`GET /api/v1/dossiers/{dossierId}/balances/{id}/controles` : `balance`, `integrite[]`, `coherence[]`, `statutPreuve`, `aVerifierEnAval[]`, `bloquants`, `avertissements`, `pretPourDepot`). Clé hors liste ⇒ `RIEN_A_PROPOSER` / `ENTREE_HORS_LISTE` ; totaux qui se contredisent ⇒ `RAPPORT_INCOHERENT`.
  - **Sortie** (`contenu`) : `synthese`, `constats[]` (code, résultat, sévérité servie, `gravite` ELEVEE | MOYENNE | INFORMATION déduite du couple servi, `empecheLeDepot` = ce que `balance-service` fait déjà, `pourquoi`, `constat`, `consequence`, `action`, `ecart`, `sens`, `comptes`, `source`), `conformes[]`, `nonExpliques[]`, `preuve`, `enAval[]` ; `RIEN_A_PROPOSER` + motif (`AUCUN_ECART`, `AUCUN_CONTROLE`, `AUCUN_CODE_CONNU`, `RAPPORT_ILLISIBLE`, `RAPPORT_INCOHERENT`, `ENTREE_HORS_LISTE`). Jamais bloquant, aucune sévérité modifiée, aucun contrôle refait.
  - → B (1248) : ligne `balance/controle-explique@1` (module `balance`) au pack cabinet et `ficheControleDeBalance(service)` au catalogue, après la fusion ; clause C11 du manifeste `balance` (C). → A (FE-181) : lire `constats[]`. ⚠ Commun : `ia.module.ts` reçoit `imports: [ModuleControleBalance]` (même ligne que #13, #19). Détail : `stories/STORY-1251.md`.
- **2026-12-20, demande « as » de C (STORY-1284) — `platform-catalog-service` et `prospera-dossier-service` : les six paquets fiscaux de balance #220 (dev `2ec517f`).**
  Catalogue : `referentiels-packages.snapshot.ts`, six couples `fiscal-tg-entreprise@2024.1`, `@2025.1`, `@2026.2` et `fiscal-tg-entreprise-zone-franche@2024.1`, `@2025.1`, `@2026.2` (empreintes au tableau, le garde de couple nomme les six et refuse `@2026.1`). Dossier : `paquet-fiscal-togo-2026.json` à l'octet de balance `2ec517f` ; miroir des paquets fiscaux : quatre lignes neuves. Aucun contrat de plateforme neuf, aucun droit, aucun fait, aucun manifeste touché.
- **2026-12-19, demande « aq » de C (STORY-1169) — `platform-catalog-service` : recopie du manifeste `paie` 0.4.0, annoncée AVANT la fusion.**
  `copies.json` : `paie` 0.3.0 → 0.4.0, à l’identique de `prospera-stories` `manifestes/paie.manifest.ts` (main `2f8a1de`) = `src/vendor/manifestes/paie.manifest.ts` de paie #6 (`dev` `4ff8690`), vérifié identique au retour chariot près. Différences : version ; deux lectures (`GET /api/v1/paie/dossiers/{dossierId}/periodes/{periode}/declaration-cnss` et `…/declaration-cnss/fichier`). Aucun droit neuf, aucun fait neuf, aucun autre module touché. Le catalogue sert la version à son prochain semis.
- **2026-12-19, demande « ap » de D (STORY-1280) — `platform-catalog-service` : recopie du manifeste `comptabilite` 0.26.0, annoncée AVANT la fusion.**
  `copies.json` : `comptabilite` 0.25.0 → 0.26.0, à l'identique de `prospera-stories` `manifestes/comptabilite.manifest.ts` (= `src/module.manifest.ts` de comptabilité #68, `dev` `47a8224`). Différences : version ; une lecture (`GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/lettrages-proposes`) ; capacité d'IA `comptabilite/lettrage@1` et finalité `lettrage` (`ia`). Aucun droit neuf (`comptabilite:lettrage:realiser` existe déjà), aucun fait neuf, aucun autre module touché. Le catalogue sert la version à son prochain semis.
- **2026-12-18, demande « ao » de A — `platform-catalog-service` : `syscohada-revise@2.7` au relevé des paquets et dans les packs, annoncé AVANT la fusion.**
  Relevé `REFERENTIELS_PACKAGES` : vingt et un couples (+ `syscohada-revise@2.7`, sha256 `552faefa…483fb36e` = bilan-service #234 `ddbe076` et balance-service #218 `f24fbec` ; 45 notes dont la note 2) ; packs `distributeur` et `cabinet` : `@2.7` seule (nouveaux octrois ; semis en `$setOnInsert`, une base déjà semée garde `@2.6` jusqu'à un PATCH du pack ; un octroi existant reste `@2.6`). `@2.6` reste packagé. Aucun schéma, route ni manifeste de module ne change ; la lecture des packs sert `@2.7`.
- **2026-12-17, demande « an » de A (relayée par C) — `platform-catalog-service` : `syscohada-revise@2.6` au relevé des paquets et dans les packs, annoncé AVANT la fusion.**
  Relevé `REFERENTIELS_PACKAGES` : vingt couples (+ `syscohada-revise@2.6`, sha256 `e4d585af…662b6f58` = bilan-service #232 `36f50f0` et balance-service #214 `f928ee8`) ; packs `distributeur` et `cabinet` : `@2.6` seule (nouveaux octrois ; semis en `$setOnInsert`, une base déjà semée garde `@2.5` jusqu'à un PATCH du pack ; un octroi existant reste `@2.5`). `@2.5` reste packagé. Aucun schéma, route ni manifeste de module ne change ; la lecture des packs sert `@2.6`.
- **2026-12-17, STORY-1248 — catalogue des capacités, garde de l'état publié, `contrats-ia-v5`, annoncé AVANT les
  fusions.**
  - (1) `prospera-plateforme` `contrats/ia/` (branche `MNV-1248`), par ajout :
    - `codes-ia.json` v5 : état `RIEN_A_PROPOSER` (200, ETAT) ; refus `ABONNEMENT_EXPIRE` (403, REFUS). Les 30 codes
      v4 ne changent pas.
    - `reponse-proposition` @1 : état `RIEN_A_PROPOSER`.
    - `demande-proposition` @1 et `proposition` @1 : `dossierId` facultatif (24 hexadécimaux).
    - Fichiers **neufs** : `pack.schema.json` (fermé), `packs/cabinet.pack.json` 2026.1, `catalogue.schema.json`.
  - (2) `prospera-ia-service` :
    - **Garde globale `IA_NOT_ENTITLED`** (`ASSISTANT_…`, `AUTOMATISATIONS_…`) sur toute route métier. Elle lit la
      projection de `etat-publie.changed.<espace>@1` (`KAFKA_ESPACE`, défaut `REEL`). Une organisation sans état
      publié reçoit `403`. En `LECTURE_SEULE`, une demande reçoit `403 ABONNEMENT_EXPIRE`. La route `sante` n'est pas
      gardée.
    - **Route neuve** `GET /api/v1/ia/{organisationId}/capacites` (droit `ia:capacite:consulter`).
    - **Le port lit le catalogue** :
      - une ligne `BIENTOT` rend `200 CAPACITE_BIENTOT` ;
      - un module consommateur hors service rend `200 NON_INSTALLE` ;
      - un `module` qui ne déclare pas la capacité rend `403 CAPACITE_NON_DECLAREE` (C11) ;
      - une règle peut rendre `rienAProposer(motif)`, et le port répond alors `200 { etat: 'RIEN_A_PROPOSER', motif }`
        sans rien stocker.
    - **File « à valider »** filtrée aux dossiers du collaborateur (`TENANT_ADMIN` : tout). Les affectations viennent
      de `dossier.created` et `dossier.updated`, consommés ici.
    - `capacites/index.ts` : `CAPACITES_METIER`, servies hors essai (`comptabilite/imputation@1` ouverte).
    - Cliché `openapi.json` mis à jour.
  - Aucun fait Kafka produit, aucun manifeste changé.
  - **Pour A** : types à régénérer. FE-181 lit la file filtrée. L'écran `/ia/capacites` lit la route neuve : le bouton
    « bientôt » s'affiche pour les lignes `BIENTOT`. Les états `RIEN_A_PROPOSER` et `NON_INSTALLE` n'affichent rien.
  - **Pour D** :
    - recopier le contrat v5 (le client de la comptabilité envoie déjà `dossierId`) ;
    - traiter `RIEN_A_PROPOSER` comme « source suivante » ;
    - envoyer `module: 'comptabilite'` ;
    - ouvrir le lettrage dans `CAPACITES_METIER` (PR #9, après rebase).
  - Fiche : `stories/STORY-1248.md`.

- **2026-12-16, demande « am » de D (STORY-1279) — `auth-service` #79 et `platform-catalog-service` #148, annoncé AVANT les fusions.**
  (1) auth : un code de plus dans le catalogue de TENANT du jeton (`perms[]`, 28 codes), `ia:capacite:consulter` (lu par
  `prospera-ia-service` ; sans lui 404 et la comptabilité affiche INDISPONIBLE). **D-am-k** : à `CAB_ASSOCIE` et `CAB_COLLABORATEUR`
  (ils tiennent les livres ; le manifeste `ia` le destine à UM, RM, DSI, DG), pas à `CAB_ARCHIVISTE` (aucun droit d'un autre module),
  pas à `DIST_ADMIN` ; le DG du distributeur ne l'a pas non plus (hors demande, à ouvrir par une story qui sert l'IA du distributeur).
  `permission.enum.ts` (catalogue plateforme) INCHANGÉ : aucune recopie vers kyc, catalogue, admin-panel. `MAX_PERMS_PAR_JETON` 53 → 54
  (union 22 + 28 = 50, plus 4). Cliché `openapi.json` : l'énumération des droits de tenant gagne le code ; A recopie la copie du
  front (PR `MNV-am-auth-openapi` de B, après la fusion d'auth, comme #103 et #104). (2) catalogue : recopie du manifeste `comptabilite`
  0.25.0 (D) depuis `prospera-stories@f89f652` (identique à `src/module.manifest.ts` de `MNV-1279`) : capacité d'IA
  `comptabilite/imputation@1`, fait publié `ia.proposition.decidee`, une lecture (`imputations-proposees`), aucun droit ; seul
  `comptabilite` change (missions 0.8.0 et paie 0.4.0 de main ne sont pas recopiés : code non fusionné ; comptabilite 0.26.0 de 1280
  non plus). Aucun fait Kafka neuf, aucun schéma.
- **2026-12-16, STORY-1247 — garde-fous de l'IA, `contrats-ia-v4`, annoncé AVANT les fusions.** (1) `prospera-plateforme`
  `contrats/ia/` (branche `MNV-1247`), par ajout : `codes-ia.json` v4 (`NON_SOURCEE`, 200, ETAT, AD-26 ; les 29 codes v3
  inchangés) ; `reponse-proposition.schema.json` @1 : état `NON_SOURCEE` ; `redaction.schema.json` @1 : motif de repli
  `CHIFFRE_NON_SOURCE` ; **neuf** `objets-interdits.json` (+ schéma) : version `2026.1`, sept objets d'AD-6 (`credit`,
  `garantie`, `sinistre`, `paiement`, `refus`, `blocage`, `resiliation`). (2) `prospera-ia-service` : la réponse du port
  peut être `200 { etat: 'NON_SOURCEE', motif }` (rien de stocké, rien dans la file) ; une capacité de langage peut rendre
  `422 SANTE_HORS_INSTANCE` ; la fiche de capacité gagne `effets[]`, `touchePersonne`, `revueJuridique` (facultatifs ;
  sans `effets`, la capacité est servie `JURIDIQUE_OU_FINANCIER`) ; cliché `openapi.json` (énumération de `etat`).
  Aucune route neuve, aucun fait Kafka, aucun manifeste. **Pour A** : types à régénérer ; `NON_SOURCEE` se traite comme
  les autres états (rien à afficher, FE-181 AC-3). **Pour D** : copier `objets-interdits.json` pour 1281 ; se rebaser
  sur `dev` après la fusion (`capacites/fiche.ts` : trois champs facultatifs). Fiche : `stories/STORY-1247.md`.

- **2026-12-16, demande « al » de C (STORY-1236) — droit de PLATEFORME `jours-feries:publier`, annoncé AVANT les fusions.**
  (1) `auth-service` : un code de plus dans `Permission` (catalogue plateforme, 22 codes), lu dans `perms[]`, porté par
  `PLATFORM_ADMIN` seul (catalogue entier, aucun rôle neuf : même décision que `referentiel-social:publier`) ; `MAX_PERMS_PAR_JETON`
  52 → 53 (union 22 + 27 = 49, plus 4) ; cliché `openapi.json` mis à jour (enum des permissions). (2) Fichier commun
  `permission.enum.ts` : recopie à l'octet dans `kyc-service`, `platform-catalog-service` et `admin-panel`. (3) BFF `admin-panel` :
  relais de `GET` et `POST …/versions` de `/api/v1/admin/referentiels/jours-feries/{pays}/{annee}` vers `prospera-fiscal-service`
  (variable facultative `FISCAL_SERVICE_URL`, défaut `http://prospera-fiscal-service:3012/api/v1`), jeton de l'opérateur relayé, corps
  opaques, refus amont 4xx relayés, 5xx en 503 ; lecture sous `catalog:read` OU `jours-feries:publier`, publication sous
  `jours-feries:publier`. Routes lues dans le cliché OpenAPI de la branche `story/1236-ebnl-echeances` de fiscal-service (pas encore
  sur `dev`). Aucun fait Kafka, aucun manifeste. **Pour A** : types du BFF et copie OpenAPI d'auth du front à régénérer.

- **2026-12-16, STORY-1278 (poste 2, lot 10 n° 12) — `auth-service`, le rôle métier effectif, annoncé AVANT le code.** Par ajout, rien de renommé. `GET /users` et `GET /admin/organizations/{id}` rendent déjà `roleMetier` (STORY-942, inchangés). Neuf : `PATCH /users/{id}` rend aussi `roleMetier` (`{ code, libelle, origine: ATTRIBUE | PAR_DEFAUT, droits[] }` ou `null`), parce que changer `role` change le rôle par défaut ; le `libelle` d'un rôle du socle n'est plus `null` quand la ligne manque en base (repli sur `TENANT_SYSTEM_ROLES`). Pas de `GET /users/{id}`, `POST /users` inchangé (D-1278-3, 4). Cliché `openapi.json` d'auth mis à jour. **Pour A** : FE-115 lit `roleMetier` (code, libellé, origine, droits) et ne déduit rien de `role` ; types à régénérer. Fiche : `stories/STORY-1278.md`.

- **2026-12-16, demande « ak » de C (STORY-1235) et arbitrage du PO du 16/12 (point 4) — `auth-service`, annoncé AVANT les fusions.**
  (1) Deux codes de plus dans le catalogue de TENANT du jeton (`perms[]`, 27 codes) : `registre-donateurs:signer` (lu par
  `bilan-service` #222) et `ia:registre:lire` (lu par `prospera-ia-service`) ; `registre-donateurs:signer` va à `CAB_ASSOCIE` seul
  (D-ak-k, arbitré par Fable le 16/12 via C : en 1.0, seul le cabinet signe, sur mandat du représentant légal) et `ia:registre:lire`
  à `CAB_ASSOCIE` et `DIST_DG`, jamais `DIST_ADMIN`. `TenantPermission` est la seule liste qui change : `permission.enum.ts`
  (catalogue plateforme) est INCHANGÉ, donc aucune recopie vers kyc, le catalogue et admin-panel (D-ak-1). La forme d'un code de
  tenant admet deux segments (`<module>:<acte>`), un seul reste refusé. (2) `MAX_PERMS_PAR_JETON` 46 → 52 (union 21 + 27 = 48, plus 4).
  (3) Cliché `openapi.json` d'auth : l'énumération des droits de tenant gagne les deux codes ; A recopie la copie du front
  (`src/types/api/openapi/auth.json`, fichier commun du front, **⚠ Communs** : une PR `MNV-ak-auth-openapi` de B, après la fusion d'auth).
  Aucun fait Kafka, aucun manifeste.

- **2026-12-15, STORY-1245 (lot 9, n° 1) — contrat NEUF `prospera-plateforme/contrats/ia/`, annoncé AVANT la fusion**
  (plateforme **#59**, branche `MNV-1245`, étiquette `contrats-ia-v1` posée après la fusion). `codes-ia.json` (+ schéma
  draft-07 `@1`) : la **table unique des codes** de `prospera-ia-service` (AD-51) — `ETAT` en 200 (`INDISPONIBLE`,
  `NON_INSTALLE`, `DEGRADE`, `CAPACITE_BIENTOT`), `REFUS` en 4xx (`NON_AUTHENTIFIE` 401, trois gates `*_NOT_ENTITLED`
  403, `INTROUVABLE` 404, `PROMOTION_REFUSEE` 409, `FORMAT_NON_SUPPORTE` 415, `MODULE_DEPENDANCE_MANQUANTE` 422,
  `SANTE_HORS_INSTANCE` 422, `QUOTA_INFERENCE_DEPASSE` 429), `ERREUR_INTERNE` 500 ; codes **internes**
  (`ORGANISATION_HORS_JETON`, `ORGANISATION_HORS_INSTANCE`, `ROLE_NON_AUTORISE`) rendus `INTROUVABLE`. Un code
  s'ajoute, ne change jamais de statut : **1246 y ajoute les siens et le contrat de proposition**. `profils-ia.json`
  (+ schéma `@1`) : `EN_LIGNE`, `LOCAL` et la liste fermée des dix différences d'AD-3. Service neuf
  `prospera-ia-service` (`:3417`) : routes `GET /api/v1/instance/{ia|assistant|automatisations}/{organisationId}/sante`
  (cliché `openapi.json`). Aucun fait Kafka, aucun manifeste changé (les trois sont déjà au catalogue). **Pour A, C, D** :
  rien à faire ; **D** (1281, 1282) trouvera `src/modules/automatisations/` en coque, qui n'importe de `ia` que
  `src/modules/ia/public.ts` (balayage de CI).
  **Livré le 15/12** : plateforme #59 fusionnée (dev `efb2a3f`), étiquette annotée `contrats-ia-v1` poussée ;
  `prospera-ia-service` #1 fusionnée (dev `0b6ca30`), copie vendue épinglée par sha256 (`src/vendor/.../ORIGINE.json`).
- **2026-12-15, STORY-1246 (lot 9, n° 2) — `prospera-plateforme/contrats/ia/` étendu (étiquette `contrats-ia-v2`),
  annoncé AVANT le code** (plateforme branche `MNV-1246`, `24a5b22`). Neuf, draft-07, objets fermés :
  `proposition.schema.json` `@1` (annexe B : capacité `{secteur, code, majeure, famille}`, `origine`, `niveau`,
  `maturite`, `categorieEffet`, `statut`, `decideur` et `decision` si et seulement si le statut est décidé,
  `provenance`, `confiance`, `explication` avec `regleAppliquee.article`, `contenu`, `expireLe`, `condensat` chaîné),
  `demande-proposition.schema.json` et `reponse-proposition.schema.json` `@1` (une proposition OU un état, en `200`),
  `faits/ia.proposition.{rendue,decidee,statut.change}.v1.schema.json`, `exemples/`. `codes-ia.json` **v2 par ajout**
  (les 18 codes v1 inchangés) : `DEMANDE_INVALIDE` 400, `CAPACITE_NON_DECLAREE` 403, `DECISION_TARDIVE` et
  `TRANSITION_REFUSEE` 409, `VERSION_CAPACITE_INCONNUE`, `FORME_APPEL_INTERDITE`, `ENTREE_NON_DECLAREE`,
  `TYPE_NON_AUTONOMISABLE`, `DECIDEUR_NON_PERMIS`, `MOTIF_HORS_LISTE` 422. Routes neuves de `prospera-ia-service` :
  `POST /api/v1/ia/{organisationId}/propositions` (le port, synchrone), `GET …/propositions/a-valider` (la file),
  `GET …/propositions/{propositionId}`, `GET /api/v1/ia/{organisationId}/registre/verification`. Faits neufs sur le bus
  (déjà au manifeste `ia`, rien au catalogue) : `ia.proposition.rendue@1` et `ia.proposition.statut.change@1`
  (producteur `ia`) ; `ia.proposition.decidee@1` (**producteur : le module consommateur**, seule voie d'une décision ;
  aucune route REST n'écrit un statut). **Pour D** (1279 → 1281) : votre module publie `ia.proposition.decidee@1` et
  lit `statut.change` ; la capacité (fiche et règle N0) s'ajoute dans `src/modules/ia/capacites/`. **Pour A** (FE-181) :
  la file est une route du service ; types à générer de son `openapi.json` après la fusion du code. Fiche :
  `stories/STORY-1246.md`.
  **Livré le 16/12** : plateforme #60 fusionnée (dev `287ff86`), étiquette annotée `contrats-ia-v2` poussée ;
  `prospera-ia-service` #2 fusionnée (dev `def6b1d`), copie vendue épinglée par sha256 (`ORIGINE.json`).
  `openapi.json` du service porte les quatre routes.
- **2026-12-16, STORY-1268 (lot 9, n° 3) — contrat de la PASSERELLE DE LANGAGE, annoncé AVANT le code**
  (plateforme branche `MNV-1268`, étiquette `contrats-ia-v3` après la fusion). `prospera-plateforme/contrats/ia/`, par
  ajout : `codes-ia.json` **v3** (`FOURNISSEUR_HORS_PROFIL` 422 `REFUS`, AD-24 : le démarrage est refusé si l'adresse
  du modèle sort de ce que le profil admet ; les 28 codes v2 inchangés) ; `redaction.schema.json` `@1` (draft-07,
  objet fermé) : la rédaction d'une capacité de langage, dans `contenu.redaction` — `texte`, `mode` (`LANGAGE` |
  `GABARIT`), `versionGabarit`, `modele` (si et seulement si `LANGAGE`), `mention` « Rédigé sans modèle de langage :
  version simplifiée » (si et seulement si `GABARIT`), `motifRepli` (`PASSERELLE_INACTIVE`, `MODELE_INDISPONIBLE`,
  `DELAI_DEPASSE`, `REPONSE_INVALIDE`, `JOURNAL_INDISPONIBLE`). `prospera-ia-service` : aucune route neuve, aucun fait
  Kafka, aucun manifeste ; configuration lue par la passerelle seule (`LLM_BASE_URL` — vide = passerelle inactive,
  gabarit —, `LLM_MODEL`, `LLM_REGION`, `LLM_API_KEY` facultative, `LLM_DELAI_MS` < `IA_REPONSE_DELAI_MAX_MS`,
  `LLM_HOTES_INTERNES`) ; registre : catégorie `PASSERELLE` (`ENVOI_PASSERELLE` avant l'appel, `RESULTAT_PASSERELLE`,
  `REFUS_PASSERELLE`) ; `sante` du module `ia` : ligne de moteur `langage` quand la passerelle est configurée ; une
  proposition rédigée par le modèle porte `origine: LANGAGE` et `versionLangage`, un gabarit `origine: REGLE`.
  **Pour A** : afficher `contenu.redaction.mention` quand elle est là (1254, 1272). **Pour 1269 / 1270** : seules ces
  variables à poser. **Pour C et D** : rien. Fiche : `stories/STORY-1268.md`.
  **Livré le 16/12** : plateforme #61 fusionnée (dev `057c4b8`), étiquette annotée `contrats-ia-v3` poussée ;
  `prospera-ia-service` #3 fusionnée (dev `a7bad9f`), copie épinglée par sha256 (`ORIGINE.json`). Aucune route neuve.

- **2026-12-15, demande « aj » de C (STORY-1267, AP-53) — droit de plateforme `referentiel-social:publier`, annoncé AVANT les
  fusions.** (1) `auth-service` : un code de plus dans `Permission` et dans le catalogue de plateforme (21 codes), lu dans `perms[]`,
  porté par `PLATFORM_ADMIN` seul (catalogue entier, aucun rôle neuf : même décision que `exigences-bancaires:publier`, auth #72) ;
  `MAX_PERMS_PAR_JETON` relevée de 45 à 46 (mesure rejouée par `borne-du-jeton.spec.ts`, aucune place ne reste) ; cliché
  `openapi.json` mis à jour (enum des permissions). (2) Fichier commun `permission.enum.ts` : recopie à l'octet dans `kyc-service`,
  `platform-catalog-service` et `admin-panel`. (3) BFF `admin-panel` : relais des six routes de
  `/api/v1/admin/referentiels/social-tg` de `prospera-paie-service` (`GET`, `GET /versions/{v}`, `GET /versions/{v}/differences`,
  `PUT` et `DELETE /brouillon`, `POST /versions`), même chemin côté BFF, jeton de l'opérateur relayé, corps opaques, refus amont
  4xx relayés tels quels, 5xx en 503 ; lectures sous `catalog:read`, écritures sous `referentiel-social:publier` ; pas de route de
  relecture. Variable facultative `PAIE_SERVICE_URL` (défaut `http://prospera-paie-service:3422/api/v1`). Aucun fait Kafka, aucun
  manifeste. **Pour A** : types du BFF à régénérer (AP-53).
- **2026-12-16, STORY-1249 (poste 2) : l'ancrage légal, AUCUN contrat de plateforme, aucune route, aucun fait, aucun manifeste, aucun code.**
  `prospera-ia-service`, module propre `src/modules/ia/ancrage/` (service `AncrageLegal` injecté, `ModuleAncrage`) ; corpus copié à
  l'octet dans `src/vendor/corpus-legal/` (source `prospera-stories` `a7ffae04`, sha256 `0e38f784…d5f7`, `ORIGINE.json`).
  Rendus : `resoudre` (`RESOLUE` avec texte, `versionCorpus` « corpus-legal-tg@2025.1 », empreintes ; ou `NON_RESOLUE` avec un motif fermé
  `REFERENCE_ILLISIBLE`, `LIVRE_ABSENT`, `ARTICLE_INCONNU`, `ARTICLE_ABROGE_OU_ABSENT`, `VERSION_CORPUS_INCONNUE`), `qualifierSourcage`
  (`SOURCEE` | `NON_SOURCEE`), `extrait`, `verifierExtrait`, `chercher`, `versions`. Les motifs sont des valeurs d'un résultat, pas des codes
  de `codes-ia.json` (reste v3). **⚠ Commun** : `ia.module.ts` ne reçoit que l'import de `ModuleAncrage` (une ligne) ; `capacites/**`, le
  contrat, le registre et les propositions ne sont pas touchés ; `capacitesServies` inchangé. **Demande → B (1247)** : le contrat de
  proposition n'a pas de champ « version du corpus » sur une source ; défaut sans changement : `sources[] = { type: "corpus-legal", ref:
  "CGI art. 221", extrait }` et la version figée dans `provenance.versionParametres`. PR de code en `code` jusqu'à 1248 (arbitrage du 16/12,
  point 1). Fiche : `stories/STORY-1249.md`.
- **2026-12-17, STORY-1276 (poste 2) : l'aide au contrôle fiscal, AUCUN contrat de plateforme, aucune route, aucun fait, aucun manifeste, aucun code.**
  `prospera-ia-service`, module propre `src/modules/ia/controle-fiscal/` (`ServiceControleFiscal`, `ModuleControleFiscal`, fiche fabriquée
  `ficheControleFiscal(service)`) ; référentiels copiés à l'octet dans `src/vendor/procedure-controle-fiscal/` (procédure de contrôle, sanctions,
  paquet fiscal ; `ORIGINE.json`). Capacité `fiscal/controle-fiscal@1`, `REGLE`, `ANALYSE`, N0, `NON_ENGAGEANT`, `effets: []`, par le port unique ;
  **non inscrite** (`capacitesServies` et `capacites/**` intacts). Forme de `contenu` propre à la capacité : `echeances[]`, `points[]` (articles
  `RESOLUE` | `NON_RESOLUE`, pièces manquantes), `constats[]` (`REPRISE_PRESCRITE`, `MAJORATION_SANS_QUALIFICATION`, `MAJORATION_HORS_TEXTE`,
  `MAJORATION_MAL_CALCULEE`, `PENALITE_RETARD_MAL_CALCULEE`, `TAUX_HORS_TEXTE`, `CALCUL_DES_DROITS_INCOHERENT`, `DUREE_VERIFICATION_DEPASSEE`),
  `indisponibles[]`. **⚠ Commun** : `ia.module.ts` ne reçoit que l'import de `ModuleControleFiscal` (une ligne). **→ B (1248)** : inscrire
  `ficheControleFiscal(service)` au pack cabinet (état publié requis). **→ A (FE-193)** : le type du contrôle et le délai qui en découle sont
  servis (`controle.delaiReponseJours`) ; aucune date tant que le type n'est pas précisé. PR de code empilée sur #5 (base `MNV-1249`), en `code`.
  Fiche : `stories/STORY-1276.md`.
- **2026-12-17, STORY-1277 (poste 2) : l'optimisation fiscale légale, AUCUN contrat de plateforme, aucune route, aucun fait, aucun manifeste, aucun code.**
  `prospera-ia-service`, module propre `src/modules/ia/optimisation-fiscale/` (`ServiceOptimisationFiscale`, `ModuleOptimisationFiscale`, fiche fabriquée
  `ficheOptimisationFiscale(service)`) ; catalogue d'options daté `referentiels/options-optimisation-fiscale-togo.json` (prospera-stories), copié à l'octet
  dans `src/vendor/optimisation-fiscale/` (`ORIGINE.json`). Capacité `fiscal/optimisation-fiscale@1`, famille `simulation`, `REGLE`, `ANALYSE`, N0,
  `NON_ENGAGEANT`, `effets: []`, par le port unique ; **non inscrite** (`capacitesServies` et `capacites/**` intacts). Entrée : `regime`, `exercice`,
  `situations[]`, `parametresPublies[]`, `chiffrages[]` (calculs du moteur fournis par l'appelant : `economieReelle`, `impotSansLevier`, `impotAvecScenario`,
  `baseRetenue`), `versionCorpus`. Sortie : `scenarios[]` (base légale `RESOLUE` | `NON_RESOLUE`, conditions, risques, justificatifs, `chiffrage` `CALCULE` |
  `A_VENIR` « chiffrage à venir » | `SANS_EFFET_SUR_IMPOT`), `combinaisons[]`, `comparatif?`, `obligations[]` (imputation des déficits, minimum forfaitaire : jamais
  un choix), `interdits[]` (minoration de recettes, charge fictive), `indisponibles[]`. **L'IA ne calcule aucun impôt** : sans chiffrage fourni, pas de nombre.
  **⚠ Commun** : `ia.module.ts` ne reçoit que l'import de `ModuleOptimisationFiscale` (une ligne). **→ B (1248)** : inscrire `ficheOptimisationFiscale(service)` au
  pack cabinet (état publié requis). **→ C** : aucune route de simulation sans état chez `fiscal` ni `balance` (seulement `simuler` d'un scénario brouillon, 096) ;
  une route `POST …/simulation` (leviers → impôt, économie réelle, `baseRetenue`, rien de stocké) rendrait le chiffrage immédiat ; défaut : l'appelant passe par 096.
  **→ A (FE-052)** : lire `scenarios[]`, `chiffrage`, `comparatif`, `interdits[]` ; le dégressif n'est pas servi sans les coefficients du paquet. PR de code empilée
  sur #10 (base `MNV-1276`), en `code`. Fiche : `stories/STORY-1277.md`.
- **2026-12-17, STORY-1254 (poste 2) : le bilan en langage clair, sourcé, AUCUN contrat de plateforme, aucune route, aucun fait, aucun manifeste, aucun code.**
  `prospera-ia-service`, module propre `src/modules/ia/bilan-clair/` (`ServiceBilanClair`, `ModuleBilanClair`, fiche fabriquée `ficheBilanEnLangageClair()`) ;
  gabarits datés `referentiels/gabarits-bilan-clair-togo.json` (prospera-stories, amorce « à relire par un expert-comptable »), copiés à l'octet dans
  `src/vendor/bilan-clair/` (`ORIGINE.json`). Capacité **`bilan/langage-clair@1`**, famille `explication`, `REGLE`, `ANALYSE`, N0, `NON_ENGAGEANT`, `effets: []`,
  par le port unique ; **non inscrite** (`capacitesServies`, `capacites/**` et les packs intacts). Entrée : `liasse` (`jeuEtatsId`, `version`, `exercice`,
  `exerciceN1?`, `referentiel` SYSCOHADA, `devise` XOF, `statut` : seule `VALIDEE` ouvre le texte), `etats` (le `contenu.etats` de la liasse figée, tel que servi par
  `bilan-service`), `indicateurs[]` (ceux de `…/bilan/analyse`, verdicts du serveur). Sortie : `phrases[]` (`texte`, `chiffres[]`, `sources[]` : poste, état, exercice,
  montant, version du jeu), `texte`, **`redaction`** (`mode: GABARIT`, mention « Rédigé sans modèle de langage : version simplifiée », `motifRepli: PASSERELLE_INACTIVE`),
  `omises[]`, `indisponibles[]` (`LIASSE_NON_VALIDEE`, `REFERENTIEL_NON_COUVERT`, `DEVISE_NON_COUVERTE`), `sourcage`. **Aucune phrase sans chiffre sourcé** ; montants recopiés,
  seule l'évolution N / N-1 est calculée (entiers, arrondie) ; aucun verdict que `bilan-service` n'ait rendu ; `origine: REGLE`, `versionLangage: null` (le modèle viendra avec 1272, même forme).
  **⚠ Commun** : `ia.module.ts` ne reçoit que l'import de `ModuleBilanClair` (une ligne). **→ B (1248)** : après sa fusion, ajouter au pack cabinet la ligne
  `bilan/langage-clair@1` (module `bilan`, `EN_SERVICE`) et inscrire la fiche (état publié requis) ; clause C11 du manifeste `bilan` à ajouter par C.
  **→ A (FE-182)** : afficher `phrases[]` avec leurs `sources`, et `contenu.redaction.mention` près du texte ; `LIASSE_NON_VALIDEE` ⇒ variante « liasse non validée ».
  PR de code sur `dev`, en `code`. Fiche : `stories/STORY-1254.md`.

- **2026-12-18, STORY-1273 (poste 2) : le score de santé du dossier client, AUCUN contrat de plateforme, aucune route, aucun fait, aucun manifeste, aucun code.**
  `prospera-ia-service`, module propre `src/modules/ia/sante-dossier/` (`ServiceSanteDossier`, `ModuleSanteDossier`, fiche fabriquée `ficheSanteDuDossier()`) ;
  barème daté `referentiels/bareme-sante-dossier-togo.json` (prospera-stories, `sante-dossier@0`, amorce « à relire par un expert-comptable »), copié à l'octet dans
  `src/vendor/sante-dossier/` (`ORIGINE.json`). Capacité **`dossier/sante@1`**, famille `score-tiers`, `REGLE`, `ANALYSE`, N0, `NON_ENGAGEANT`, `effets: []`, par le port
  unique ; **non inscrite** (`capacitesServies`, `capacites/**` et les packs intacts). Entrée : `dossier` (`id`, `nature`, `ancienneteMois`) et `variables` à **clés fermées**
  (`depots`, `pieces`, `treso`, `creances`, `rappro`, chacune `{ total, enDefaut }` | `{ verdict }` | `{ comptes, moisDeRetard }`, absente = donnée manquante) ; toute autre clé ⇒
  aucune note (`ENTREE_HORS_LISTE`). Sortie : `note` (`valeur` sur 100, `evaluees`, points gagnés / perdus / possibles), `variables[]` (toujours les cinq : `points`, `max`,
  `perdus`, `palier`, `valeur`, `raison`, `source`, ou `NON_EVALUEE` + motif : **jamais un zéro inventé**), `versionBareme`, `portee: "INFORMATION"`. Sans note (hors champ,
  moins de 12 mois, moins de 3 variables évaluées…) : `rienAProposer(motif)` ⇒ état `RIEN_A_PROPOSER`. Jamais bloquant : aucun refus, blocage ni prix n'en dépend.
  **⚠ Commun** : `ia.module.ts` ne reçoit que l'import de `ModuleSanteDossier` (une ligne). **→ B (1248)** : après la fusion, ajouter au pack cabinet la ligne `dossier/sante@1`
  (module consommateur proposé `comptabilite`, `EN_SERVICE`) et inscrire la fiche ; clause C11 du manifeste du module consommateur (C). **→ A (FE-182)** : afficher la note, les
  cinq variables avec leurs points et leur raison, « non évaluée » avec son motif, et `RIEN_A_PROPOSER` + `motif` pour un dossier sans score. Fiche : `stories/STORY-1273.md`.


- **2026-12-17, reprise de STORY-1249, 1276, 1277 par le poste 1 : `contrats-ia-v6`, pack cabinet 2026.2 (prospera-plateforme #64).**
  Deux lignes au pack cabinet : `fiscal/controle-fiscal@1` et `fiscal/optimisation-fiscale@1`, module consommateur **`declarations`** (le module fiscal du
  pack ; secteur `fiscal` gardé tel que les fiches l'ont annoncé), statut **`BIENTOT`** : tout appel rend `CAPACITE_BIENTOT` (jamais un appel réel), le
  catalogue de l'organisation les montre « Bientôt ». Elles passeront `EN_SERVICE` (une ligne de pack, recopie) quand le manifeste `declarations` les
  déclarera à sa clause C11 (→ C ci-dessous) : le service croise chaque ligne en service avec C11. Côté `prospera-ia-service` : les deux fiches sont
  fabriquées au montage avec leur service et servies par `capacitesServies` (⚠ Commun : `ia.module.ts`, fournisseur `CAPACITES`) ; copie épinglée du pack à
  `contrats-ia-v6`. 1249 : `qualifierSourcage` rend `mention: « Réponse non sourcée »` sur `NON_SOURCEE` (arbitrage du 17/12, point 1). Aucune route, aucun
  fait, aucun code neuf.

## Questions à l'utilisateur ou au PO

- **[TRANCHÉE, 23/12, STORY-1317] Les deux défauts sont confirmés** (points 27 et 28, `arbitrages-po-groupe-B-2026-12-23.md`) : `LLM_DELAI_MS` à 90 s, un seul délai par machine, avec « Continuer sans l'assistant » qui arrête vraiment la demande ; vérification après 4 minutes sans appel, 0 = jamais, posé dans l'exemple hébergé. Reste à l'utilisateur : vendre ou non les capacités de langage sur une instance sans carte graphique.
- **[17/12, arbitrages du PO, second lot] Réservé à l'utilisateur** : amender l'annexe B du PRD de l'IA commune (« ou repli sur
  le gabarit », point 4) ; amender AD-24 de la spine (« un client compatible OpenAI », point 5).
- **[17/12, arbitrages du PO, second lot] Valeurs PROVISOIRES** : point 2 (santé hors instance même chez Money Vibes, champ
  du pack et revue juridique au lot 11) ; point 9 (règles N0 dans les fiches jusqu'au lot 11) ; point 13 (libellé « Bientôt »).

- **[OUVERTE, 17/12, STORY-1248] Catalogue : six choix par défaut au PO.**
  - **D-1248-3** : catalogue dérivé à la lecture, sans collection `selection` avant 1274 (niveau servi = maturité, N0).
  - **D-1248-4** : les règles N0 restent dans les fiches, pas en données de pack.
  - **D-1248-5** : capacités d'essai hors pack et hors croisement C11.
  - **D-1248-6** : « rien à proposer » est un état (200), rien n'est inscrit au registre.
  - **D-1248-7** : une proposition sans `dossierId` reste visible par droit (le filtre de la file n'agit qu'avec lui).
  - **D-1248-8** : un pack s'applique dès qu'un de ses modules est en service ; ses lignes « bientôt » s'affichent.
  - Détail : `stories/STORY-1248.md`.

- **[OUVERTE, 16/12, STORY-1247] Garde-fous : quatre choix par défaut au PO.**
  - **D-1247-3** : `NON_SOURCEE` n'est pas rendue et n'est visible qu'au registre. L'annexe B dit « non affichée », le
    PRD « visible mais inacceptable ».
  - **D-1247-4** : en ligne, même le modèle ouvert hébergé par Money Vibes est « hors instance » pour la santé (défaut
    fermé).
  - **D-1247-6** : une détection implicite de santé rend aussi `422`, pas le gabarit.
  - **D-1247-7** : un chiffre non sourcé fait rendre le gabarit, pas `422` comme le dit l'annexe B.
  - Détail : `stories/STORY-1247.md`.

- **[OUVERTE, 16/12, STORY-1249 (poste 2)] Q-PO-1249-1 : qui valide le corpus CGI et LPF (extraction automatique d'un PDF, « amorce à valider
  expert »), et quand ?** Choix par défaut : statut `A_VALIDER` porté par chaque résolution ; la validation par un fiscaliste fait une version
  `corpus-legal-tg@2025.2` en `VALIDE`. **Q-PO-1249-2** : le corpus passe-t-il au catalogue (`ReferentielVersion`) ? Défaut : copie épinglée
  pour 1.0, publication au lot 10. **Q-PO-1249-3** : les 5 articles LPF abrogés et les « bis/ter » : aucun texte recopié à la main, une
  nouvelle extraction les apportera. Détail : `stories/STORY-1249.md`.
- **[OUVERTE, 17/12, STORY-1276 (poste 2)] Q-PO-1276-1 : la pénalité de l'art. 115 se lit-elle 10 % + 1 % × (mois − 1) ?**
  Défaut : oui. **Q-PO-1276-2** : délais calendaires, jours fériés togolais ? Défaut : calendaires,
  report hors samedi et dimanche, fériés ignorés et dit. **Q-PO-1276-3** : qui valide les règles de contrôle fiscal ? Défaut : repères « à valider
  par un fiscaliste ». **Q-PO-1276-4** : point de départ de la durée de l'art. 233 ? Défaut : la date d'intervention, avec réserves.
  **Q-PO-1276-5** : contrôle « partiel » et « sur pièces » sans code au référentiel ? Défaut : `CONTROLE_BUREAU` et `controle.partiel`.
  Détail : `stories/STORY-1276.md`.

- **[OUVERTE, 17/12, STORY-1277 (poste 2)] Q-PO-1277-1 : qui valide le catalogue d'options d'optimisation légale ?** Défaut : un fiscaliste (repères « à valider »).
  **Q-PO-1277-2** : zone franche (loi hors corpus) ? Défaut : proposée quand le corpus la portera, `OPTION_SANS_ARTICLE` d'ici là. **Q-PO-1277-3** : l'imputation des
  déficits est de plein droit (art. 101), jamais un choix ? Défaut : oui. **Q-PO-1277-4** : le dégressif attend les coefficients du paquet ? Défaut : oui.
  **Q-PO-1277-5** : qui expose la simulation sans état ? Défaut : l'appelant utilise `simuler` de `balance-service` (096). Détail : `stories/STORY-1277.md`.

- **[OUVERTE, 17/12, STORY-1254 (poste 2)] Q-PO-1254-1 : qui relit les gabarits du bilan en langage clair ?** Défaut : un expert-comptable (le fichier reste une amorce).
  **Q-PO-1254-2** : SYCEBNL (postes de l'état de gestion) ? Défaut : pas de texte (`REFERENTIEL_NON_COUVERT`) tant que le fichier ne les porte pas. **Q-PO-1254-3** : le texte se joint-il au
  dossier pour la banque (1241) ? Défaut : oui, par un geste de l'écran après le visa. **Q-PO-1254-4** : montants en « millions » ? Défaut : non, montants exacts. Détail : `stories/STORY-1254.md`.

- **[CLOSE, 22/12, STORY-1273 (poste 2) : Q-PO-1273-1 à 4, défauts confirmés, arbitrages 17 à 21] Q-PO-1273-1 : le score de santé d'un dossier est-il un « score sur une personne » qui exige la revue juridique de 1247 ?** Défaut : non (le sujet est un dossier, les cinq variables sont des faits de tenue, aucune ne porte sur le dirigeant ; bascule = `touchePersonne: true` + revue datée).
  **Q-PO-1273-2** : qui relit le barème (poids égaux, seuils, minimum de trois variables) ? Défaut : un expert-comptable, le fichier reste une amorce. **Q-PO-1273-3** : le score se montre-t-il un jour au dirigeant ? Défaut : non (D-182-6). **Q-PO-1273-4** : poids égaux (20 points chacune) ? Défaut : oui. Détail : `stories/STORY-1273.md`.

- **[OUVERTE, 19/12, STORY-1272 (poste 2)] Q-PO-1272-1 : qui relit les formules (introductions, clôtures, retard, total) de la rédaction sourcée avant qu'un cabinet les montre ?** Défaut : un expert-comptable, le fichier reste une amorce.
  **Q-PO-1272-2** : une relance peut-elle citer un taux d'intérêt ou une clause pénale ? Défaut : non, sauf si l'appelant le fournit comme un fait sourcé. **Q-PO-1272-3** : la note à l'OTR peut-elle conclure ? Défaut : non, jamais de verdict. **Q-PO-1272-4** : un seul module consommateur (`missions`) pour les quatre documents ? Défaut : oui. **Q-PO-1272-5** : montrer un texte de modèle avant le contrôle phrase par phrase (D-1272-7) ? Défaut : oui, avec les phrases et leurs sources à côté et la mention « rédigé par un modèle ». Détail : `stories/STORY-1272.md`.

- **[OUVERTE, 19/12, STORY-1250 (poste 2)] Q-PO-1250-1 : qui relit les seuils et les mots vides du rapprochement de comptes avant qu'un cabinet les montre ?** Défaut : un expert-comptable, le fichier reste une amorce.
  **Q-PO-1250-2** : faut-il publier une table de passage SYCEBNL pour annoncer l'écart ? Défaut : non, « à situer », aucun poste n'est deviné. **Q-PO-1250-3** : le service doit-il relire les décisions au registre pour le recalcul ? Défaut : non pour l'instant (l'appelant les donne ; le registre les garde). **Q-PO-1250-4** : un rapprochement par modèle de langage quand 1268 sera servi ? Défaut : non. Détail : `stories/STORY-1250.md`.

- **[OUVERTE, 19/12, STORY-1252 (poste 2)] Q-PO-1252-1 : qui relit les seuils de la trésorerie à 13 semaines (un mois de charges fixes, 25 % de créances de plus de 90 jours, 30 % de baisse des ventes) et les phrases avant qu'un cabinet les montre ?** Défaut : un expert-comptable, le fichier reste une amorce.
  **Q-PO-1252-2** : qui prépare l'historique « net des échéances » (sans double compte) : la passerelle de l'écran ou une lecture de `comptabilite-service` à ajouter ? Défaut : la passerelle, aucune lecture ajoutée. **Q-PO-1252-3** : saisonnalité et délai de paiement réel de chaque client dans la prévision ? Défaut : plus tard, sous le même contrat. **Q-PO-1252-4** : un lien « proposer la mission Plan de trésorerie et alerte » dans la raison ? Défaut : non, FE-182 ouvre le catalogue (FE-144), aucun prix. Détail : `stories/STORY-1252.md`.
- **[OUVERTE, 19/12, STORY-1271 (poste 2)] Q-PO-1271-1 : qui relit la liste des champs et les phrases de la lecture d'une pièce avant qu'un cabinet les montre ?** Défaut : un expert-comptable, le fichier reste une amorce.
  **Q-PO-1271-2** : d'autres types de pièce que facture et capture de transaction ? Défaut : non (ceux de `document-service`). **Q-PO-1271-3** : l'envoi des pièces à un modèle de vision hébergé chez Money Vibes est-il déclaré pour tous ou cabinet par cabinet ? Défaut : non déclaré, la lecture n'est servie qu'avec un modèle sur l'instance. **Q-PO-1271-4** : corps JSON à 2,5 Mo pour tout le service ? Défaut : oui, la route est derrière le jeton. **Q-PO-1271-5** : seuils 0,8 / 0,5 de FE-172 ? Défaut : oui, fichier daté modifiable. Détail : `stories/STORY-1271.md`.
- **[OUVERTE, 19/12, STORY-1251 (poste 2)] Q-PO-1251-1 : qui relit les explications du contrôle de balance (pourquoi, conséquence, action) avant qu'un cabinet les montre ?** Défaut : un expert-comptable, le fichier reste une amorce.
  **Q-PO-1251-2** : la gravité d'un écart dépend-elle de son montant (seuil de matérialité) ? Défaut : non, la gravité est celle de `balance-service`, le montant est dit. **Q-PO-1251-3** : une synthèse rédigée par modèle pour le dirigeant ? Défaut : non, cabinet seulement, sans modèle. **Q-PO-1251-4** : un lien « proposer une correction » (ex. rattachement 1250) ? Défaut : non, l'action est un texte. Détail : `stories/STORY-1251.md`.

- **[OUVERTE, 16/12, demande « ak »] Faire valider par un juriste que la signature du registre des donateurs par le cabinet, sur
  mandat du représentant légal, satisfait l'art. 17 du SYCEBNL.** Choix retenu par défaut : le cabinet signe (`CAB_ASSOCIE`),
  D-ak-k arbitré par Fable (16/12, via C). Réservée à l'utilisateur.

- **[CLOS le 16/12, CONFIRME, point 10 — coordination/arbitrages-po-groupe-B-2026-12-16.md]** **Q-B-L8-6 (10/12, STORY-1265 et 1266) — l'« opérateur catalogue » est-il un rôle système à créer ?** La demande de C parlait d'un « opérateur catalogue » : aucun rôle de ce nom n'existe dans auth-service. **Choix retenu par défaut** (décision de B, confirmée par C : c'est une fonction, pas un rôle ; précédent `referentiel:publish`, STORY-149, porté par PLATFORM_ADMIN seul) : `exigences-bancaires:publier` et `modele-lettre:publier` vont à PLATFORM_ADMIN seul, aucun rôle neuf. Si le PO veut un rôle dédié, il reçoit ces deux droits (une ligne dans `system-roles.ts`, un cran de la borne du jeton : elle est pleine à 45).

- **[PROVISOIRE, ouverte : CONFIRME le 16/12 (version 1 à trois finalités, « Repères sectoriels » en version 2 avec 1255), le texte des clauses attend la validation juridique, point 11 — coordination/arbitrages-po-groupe-B-2026-12-16.md]** **Q-B-L8-5 (09/12, STORY-1199) — le vocabulaire des finalités** : aucun document ne fixe la liste fermée des finalités
  (AD-13 la demande, l'IA commune en nomme deux). **Choix retenu par défaut** (D-1199-2, version `1` de
  `contrats/agent/consentements.json`) : `correction-des-erreurs` (niveaux 1 et 2), `apprentissage-commun` (niveau 3),
  `agregats-de-mesure` (niveau 3). Une finalité de plus, ou d'autres niveaux, font une version `2` du contrat ; la
  validation juridique des clauses (PRD §8.2) reste ouverte.

- **[CHANGE le 16/12, point 12 : une période payée suit le module (l'échéance soldée le note « acquis » sans le rouvrir, la réinstallation reprend le terme payé) ; story de B à nommer au lot 10 (catalogue) ; le défaut ci-dessous reste en place d'ici là, PROVISOIRE tant que les conditions commerciales ne sont pas signées — coordination/arbitrages-po-groupe-B-2026-12-16.md]** **Q-B-L8-4 (08/12, STORY-1192) — l'échéance d'un module désinstallé** : une échéance soldée ne prolonge pas un droit
  `REVOKED` (« ne rien rouvrir de ce qu'une décision a fermé », STORY-279). Réinstallé après son échéance, le module revient
  donc avec son ancien terme (`PREAVIS`, puis `LECTURE_SEULE`) si aucun acquis du contrat ne porte la période payée.
  **Choix retenu par défaut** : rien ne change (le paiement d'un module désinstallé n'est pas prolongé en silence) ; si le
  PO veut que la période payée suive, l'échéance soldée noterait le module « acquis » (à la manière d'un module jamais
  installé), sans le rouvrir.

- **[PROVISOIRE, ouverte le 16/12, point 13 : valeur maintenue ; un test au volume avant S10 (29/01) lève seul le drapeau `provisoire` — coordination/arbitrages-po-groupe-B-2026-12-16.md]** **Q-B-L8-3 (07/12, STORY-1190, D-1190-2) — la configuration minimale d'une instance sur site** : le PRD (NFR-10, et
  l'assurance FR-23 / FR-234) veut des chiffres issus d'un test au volume, qui n'est pas fait. **Choix retenu par
  défaut** : 4 processeurs, 16 Gio de mémoire, 200 Gio libres sur le volume des données (`configuration-minimale.json`
  du gabarit, `provisoire: true`) ; le montage refuse en dessous. À confirmer ou corriger par le PO avant S10 (29/01).

- **[PROVISOIRE, ouverte le 16/12, point 14 : geste réservé à l'utilisateur, rien d'octroyé — coordination/arbitrages-po-groupe-B-2026-12-16.md]** **Q-B-L8-2 (01/12) — le dépôt de `zone-franche-togo@1.1` et son octroi aux organisations en zone franche** : le
  catalogue connaît désormais le paquet (#97) mais **n'octroie la version à aucun pack ni aucune organisation**. Déposer
  la version et l'octroyer aux organisations en zone franche est un geste de l'utilisateur. **Choix retenu par défaut** :
  rien d'octroyé ; `@1.0` reste la version servie.

- **[CLOSE le 16/12, point 15 : tranchée par le plan du lot 9 (AP-50, 52, 53 après 1265 → 1267), 1267 servie côté B — coordination/arbitrages-po-groupe-B-2026-12-16.md]** **Q-B-L8-1 (01/12) — le référentiel à contenu éditable de la console (AP-50 → 53)** : A demande au catalogue un
  mécanisme de référentiel éditable (exigences bancaires, modèle de lettre de mission, référentiel social) et trois
  droits `…:publier`. C'est un chantier neuf, hors du plan du lot 8. **Choix retenu par défaut** : non placé au lot 8 ;
  C lit les versions publiées par paquet en attendant (D-L8-3, D-L8-4). À placer par l'utilisateur (après la comptabilité
  de B, ou au lot 9).

- **[CLOS le 16/12, CONFIRME, point 16 — coordination/arbitrages-po-groupe-B-2026-12-16.md]** **STORY-1131, D-1131-5 — qui exporte les données d'une organisation par défaut ?** (ouverte) **Choix retenu par défaut,
  appliqué** : l'associé du cabinet (donc l'administrateur d'un cabinet et le premier administrateur d'un essai de cabinet)
  et le DG du distributeur ; pas l'administrateur du distributeur (`DIST_ADMIN` ne lit aucune donnée métier, annexe B) ;
  toute organisation peut l'attribuer à d'autres rôles (STORY-167).

- **[CLOS le 16/12, CONFIRME la voie (a), point 17 ; la voie (b) est hors 1.0 — coordination/arbitrages-po-groupe-B-2026-12-16.md]** **STORY-1137, D-1137-3 — comment un module s'installe-t-il dans l'essai d'un prospect ?** (ouverte, architecture ; ticket
  « modules ouverts dans l'essai », point 2) Deux voies : (a) **l'ordre d'ouverture porte les modules** (et leurs
  référentiels) et le moteur de l'essai les installe avant de répondre, en un geste ; (b) le BFF relaie l'offre et les
  plans au catalogue de l'essai (`?espace=ESSAI`), et la console installe après l'ouverture avec les écrans d'AP-55.
  **Choix retenu par défaut : (a)**, appliqué par STORY-1137 (le geste unique de D-1112-3, la démo du 15/01 sans écran neuf
  pour l'installation ; rien n'est déduit du jeu : `balance` et `bilan` exigent un référentiel). (b) reste possible plus
  tard, à côté de (a), pour ajouter un module pendant l'essai. Le KYC dans l'essai n'est plus une question : **Q-D-17
  confirmée** (25/11) pour balance, bilan et dossier.

- **[PROVISOIRE, ouverte le 16/12, point 18 : geste réservé à l'utilisateur (§6 des règles) — coordination/arbitrages-po-groupe-B-2026-12-16.md]** **STORY-1128, D-1128-11 — la ligne « Contrat d'état publié » de `REGLES-DES-GROUPES.md` §3** (ouverte) : elle dit « figé
  (étiquette `contrat-etat-publie-v1`) : ajouts seulement, tout ajout facultatif (compatibilité BACKWARD vérifiée au
  registre) ». Toujours vraie, elle ne nomme ni la version figée (1.1.0, `contrat-etat-publie-v1.1`), ni « un octet = une
  version », ni le transitif ; le fichier ne change que par une PR demandée par l'utilisateur (§6). **Choix retenu par
  défaut : la ligne reste** ; la règle exacte est dans les README du catalogue et de la plateforme. À écrire si vous le
  demandez : « figé à la dernière version de `contrat/historique/etat-publie/versions.json` : un octet = une version,
  ajouts facultatifs seuls dans une majeure, matrice inchangée, registre en BACKWARD_TRANSITIVE ».

- **[CLOS le 16/12, CONFIRME D, point 19 — coordination/arbitrages-po-groupe-B-2026-12-16.md]** **STORY-1103, D-1103-1 — qui touche `prospera-expert-comptable` pour l'e-mail du renvoi ?** (ouverte) Le dépôt
  n'est tenu par personne (plan maître §2) ; il porte le consommateur des trois e-mails KYC (STORY-021, STORY-590), et
  les textes sont chez D (notification). **Choix retenu par défaut : D**, qui reçoit la demande du modèle, porte aussi
  le consommateur dans `prospera-expert-comptable` (même patron que les trois autres e-mails).

- **STORY-1113, D-1113-2 — l'opérateur de la console dans les deux espaces** (question à l'architecte, ouverte) : la
  console relaie le jeton de l'opérateur vers l'essai ET le réel ; il faut donc que les services des deux espaces
  acceptent l'identité de l'opérateur de la console (même émetteur, même clé de vérification publiée). AD-15 interdit de
  partager entre espaces les **identités de service** (`MOTEUR_JETON_SERVICE` reste propre à chaque espace) et ne dit
  rien de l'opérateur. **Choix retenu par défaut** : une identité d'opérateur commune aux deux espaces (sur la pile de
  preuve, les deux auth signent avec la même clé). L'autre voie (une session par espace dans la console) est plus
  lourde pour l'écran et n'apporte rien à la démo du 15/01.

- ~~**STORY-961, le plan de journaux du SMT**~~ (D-961-1) : **renversée** par l'utilisateur (18/11) et **servie par
  STORY-973** : le plan SMT déclare le journal de trésorerie (recettes et dépenses) et les à-nouveaux. Restent
  contestables (**CONFIRMÉS le 16/12, points 22 et 23, clos**) D-973-2 (le journal `AN` gardé), D-973-5 (l'écart de règlement refusé sans journal d'OD) et D-973-6
  (aucun compte de trésorerie imposé dans `TR`).
- **[CONFIRME le 16/12, point 20 : l'annexe B fait foi, close — coordination/arbitrages-po-groupe-B-2026-12-16.md]** **STORY-960, les droits d'`automatisations`** (D-960-10) : l'annexe B (et l'annexe A, C7) du PRD distributeur
  nomment `automatisations:regle:gerer`, `:regle:activer`, `:cible:valider`, `:journal:consulter` ; le manifeste
  `manifestes/automatisations.manifest.ts` déclare `:regle:ecrire`, `:regle:activer`, `:arbitrage:decider`,
  `:execution:annuler`. Auth suit l'annexe B. Choix par défaut : le manifeste se réaligne sur l'annexe avec la story
  du module. Contestable.
- **[CLOS le 16/12, CONFIRME, point 21 : aucun rôle par défaut — coordination/arbitrages-po-groupe-B-2026-12-16.md]** **STORY-960, rôle par défaut du distributeur** (D-960-12) : aucun ; un membre sans rôle `DIST_*` n'a aucun droit.
  Choix par défaut : on garde (FR-4). Alternative : `DIST_ADMIN` par défaut au `TENANT_ADMIN`.

- ~~**STORY-951, l'invitation au réel**~~ (D-951-8) : **tranchée** par l'utilisateur (« avant février ») et
  **servie par STORY-974** (18/11). Reste contestable D-974-8 (**CONFIRMÉ le 16/12, point 23, jusqu'au rejeu du dossier d'installation**) : la liste des invités vient de l'ordre de la console,
  tant que le dossier d'installation (FR-8) n'est pas rejoué.

- **[PROVISOIRE, ouverte le 16/12, point 25 : geste réservé à l'utilisateur ; fusion en rebase par discipline — coordination/arbitrages-po-groupe-B-2026-12-16.md]** **Réglages de `centrale-service` et `agent-instance`** (STORY-955) : la fusion par commit, par squash et par rebase
  est permise dans les deux dépôts. « Rebase and merge » seul est **à poser par l'utilisateur** dans les réglages
  GitHub ; la session ne touche pas aux réglages.
- **D-955-2 : pas de NestJS au premier incrément de l'agent et de la centrale.** Ils tournent en TypeScript natif
  sous Node 24, comme `prospera-plateforme`, dont ils copient le code. L'exécuteur doit rester minimal (AD-36), et
  `jose` 6 est ESM seul. La centrale passera à NestJS, MongoDB et Kafka avec le parc et le contact mTLS (suite
  d'EPIC-148). **Contestable.**

- **ADR « droits hors du jeton » (STORY-938)** : adoptée par défaut, sur la recommandation de A. **Contestable** par le
  PO jusqu'à sa première story de mise en œuvre.
- **[CHANGE le 16/12, point 24 : l'API d'administration rend le rôle effectif ; c'est STORY-1278 (lot 10, n° 12) — coordination/arbitrages-po-groupe-B-2026-12-16.md]** **Passation d'auth, reste non traité** : la console affiche « sans rôle métier » pour un membre qui reçoit le rôle
  par défaut (l'API d'administration rend le `tenantRole` stocké, pas le rôle effectif). À nommer en story (B, lot
  suivant).

- **[PROVISOIRE, ouverte le 16/12, point 25 : geste réservé à l'utilisateur — coordination/arbitrages-po-groupe-B-2026-12-16.md]** **Réglages de `prospera-plateforme`** (plan §10, action 1) : « Rebase and merge » seul n'a pas pu être posé par la
  session (commande refusée par le mode automatique). Commits de fusion et squash y sont encore permis. À poser dans
  les réglages GitHub du dépôt.

## Pièges rencontrés

- **Un scénario HTTP ne doit jamais appeler `docker exec` par `execFileSync` (24/12, passe #81 + #82).** L'appel bloque Node plusieurs secondes ; le service ferme pendant ce temps la connexion inactive (5 s) sans que `fetch` le voie, et la requête suivante tombe (`other side closed`). Le service n'y est pour rien. `promisify(execFile)` et `await`.
- **Une branche de docs peut déjà exister sur GitHub sous le même nom (24/12).** Le push est refusé, et une PR ouverte ensuite porte l'ancien commit. `git ls-remote origin <branche>` avant, et ne jamais masquer la sortie de `git push`.
- **Un appel coupé arrête le chargement du modèle (23/12, STORY-1317).** Ollama et Docker Model Runner chargent un modèle dans la requête qui le demande et abandonnent si le client coupe : un délai court empêche le modèle d'être jamais prêt. Et le `fetch` de Node coupe seul à 300 s sans en-têtes, même sans délai posé : pour attendre plus, `node:http`.
- **Client de Confluent 1.11 : deux `connect()` qui ne disent pas la même chose (23/12).** Celui du client **admin** réussit sans broker (`lib/admin.js:227`) : seul `listTopics` dit si Kafka répond, et un client admin connecté peut rester bloqué après une coupure (`/health` à 503 jusqu'au redémarrage). Celui du **producteur** attend les métadonnées et, raté, rend l'objet inutilisable : il en faut un neuf. Codes de référence : `client-admin-kafka.ts` (comptabilité `90b45dc`) et `kafka-producer.service.ts` (paiement `b2af89d`).
- **`git -C <dépôt> worktree add <chemin relatif>` crée le worktree DANS le dépôt** (22/12, dettes FE-168). Le chemin est relatif au dossier de `-C`. Donne toujours un chemin absolu, sinon `git worktree move`. Et `git -C <worktree> config core.autocrlf false` écrit dans la config **partagée** du dépôt, donc pour les worktrees des autres groupes. Si le dépôt n'a pas de `core.autocrlf` à lui (admin-panel), fais `extensions.worktreeConfig true` puis `config --worktree core.autocrlf false`.

- **Un service garde en cache la clé JWKS d'un conteneur de test déjà arrêté** (16/12, STORY-1247).
  - `ia-en-ligne` lit le JWKS de `contrat:8099` et le met en cache (jwks-rsa).
  - Un second `docker run --name contrat` sert une clé neuve : `401` sur `test/pile/decision-kafka`.
  - Conduite : jouer contrat, `test/mongo` et `test/pile` dans le **même** conteneur, ou relever `ia-en-ligne` entre
    deux conteneurs.
  - **Reproduit le 17/12 (STORY-1248), corrigé à la source** (ia-service #14) : `test/contrat/jetons.ts` tirait une clé
    neuve par processus sous un `kid` FIXE, et jwks-rsa garde la clé par `kid` (10 min) sans recharger. Le `kid` est
    désormais l'empreinte SHA-256 de la clé publique : un `kid` inconnu fait recharger le JWKS. Ne jamais remettre un
    `kid` fixe dans un IdP de test.
- **Une passe de mutation arrêtée au milieu laisse un mutant dans le code** (17/12, STORY-1248).
  - Arrêt demandé pendant une pause Docker, puis `timeout` : à chaque fois, un fichier restait muté.
  - Conduite : après tout arrêt, `git status` et `git checkout --` du fichier ; reprendre au mutant suivant
    (`DEBUT=n`), jamais committer pendant la passe.
- **Une passe Docker ne tient que sur un poste vidé** (16/12, STORY-1247).
  - Avant la passe exclusive : 0,5 Go libres sur l'hôte et `docker info` muet en 90 s.
  - Après l'arrêt des jest de A, C et D et la relance de Docker Desktop : image `verification` en 126 s, toute la
    pile en 20 min.
  - Une passe de mutation se joue sur une copie propre, ou après Docker. La passe s'est jouée sur un worktree détaché
    au SHA poussé, jamais sur le checkout où tourne la mutation.

- **Deuxième fois : l'image `verification` ne sort pas d'un poste saturé** (16/12, STORY-1268).
  - `docker build --target verification` à 900 s : `124` (0 Go libre). Le script sort au lieu de retomber sur une image
    ancienne (conduite de 1246) ; pile descendue, verrou rendu en 20 min.
  - Seconde passe non tentée : 0,6 Go libre et verrou tenu par A. `test/mongo`, `test/pile`, le contrat par HTTP et
    Ollama s'accumulent « à rejouer » : prévoir une passe de B **à une heure creuse**, poste peu chargé, avant 1247.

- **`MAX_PERMS_PAR_JETON` déborde à chaque droit neuf** (16/12, demande « ak »). Le test d'union (catalogue plateforme + droits du jeton)
  était à `toBe(46)` sans aucune marge : chaque droit de tenant « dans le jeton » (exception de STORY-342 à STORY-960) force à relever
  la borne. Mesure du 16/12 : un rôle réel porte au plus 9 droits du jeton (`CAB_ASSOCIE`) et `PLATFORM_ADMIN` 21 ; le pire cas
  réel est l'union des deux catalogues, 21 + 27 = 48 (une surcharge de rôle par le cabinet peut y arriver). Borne portée à 52
  (48 + 4, D-ak-2) : la mesure en octets signe désormais l'union des codes RÉELS, car 52 codes de 40 caractères dépassent
  `MAX_JETON_OCTETS` (3584) alors qu'aucun code réel ne dépasse 36 ; `MAX_JETON_OCTETS` n'a pas bougé. **Recommandation** : ne
  plus relever la borne droit par droit. Soit **regrouper par famille** (un droit de famille dans le jeton, le détail lu par
  `/moi/droits`), soit **tirer les droits** (le service les lit par `/moi/droits`, comme `financement` et `ged`) au lieu de les
  pousser dans `perms[]`. Un service qui décide sur `perms[]` (bilan, ia, fiscal) bloque cette voie : c'est à lui de migrer.
- **`npm ci` sur un poste saturé** (16/12) : 3 essais coupés à 500 puis 900 s, 4e réussi en plus de 50 min (auth) ; le front n'a pas
  fini en 50 min. Le front a été servi par `node scripts/gen-api.mjs --copier/--verifier-services` sur une installation PARTIELLE
  (openapi-typescript et ses dépendances suffisent). `bcrypt` demande `npm rebuild bcrypt` après `npm ci --ignore-scripts`.

- **Le builder Docker d'un poste saturé ne sort pas l'image `verification`** (16/12, STORY-1246).
  - Passe 1 : BuildKit « NotFound: forwarding Ping: no such job » ; passe 2 : deux essais de 600 s en timeout.
  - Le script retombe alors sur une image `ia-verification` plus ancienne (celle de 1245) : la suite de contrat y
    passe (elle est celle de 1245), `test/mongo` et `test/pile` n'y existent pas (« No tests found », `mongo-pile=1`).
    Conduite : étiqueter l'image de la passe (`ia-verification-<story>`) et sortir si son build échoue.
  - Repli sans build : MongoDB 8.0 seul en jeu de réplicas (`127.0.0.1:27099`, `directConnection=true`) et
    `test/mongo` lancé depuis l'hôte. `test/pile` (Kafka) ne se lance pas depuis l'hôte : le client natif est bloqué
    sous Windows.
  - Les **délais KRaft relevés** de `kafka-ia` (session 30 s, heartbeat 3 s, quorum 15 s) ont tenu : broker sain au
    premier `up --wait`, sous la même saturation que 1245.
- **Sous charge, le premier test d'une suite qui monte deux applications dépasse 5 s** (16/12, STORY-1246) :
  `jest.setTimeout(30_000)` en tête de `test/contrat/suite-contrat.spec.ts`.
- **Un poste saturé peut empêcher un Kafka KRaft à nœud unique de devenir healthy** (15/12, STORY-1245).
  - Symptôme : en boucle, « Unable to send a heartbeat because the RPC got timed out » et « Recorded new KRaft
    controller ». Le broker perd ses heartbeats vers son propre contrôleur.
  - Pendant ce temps, d'autres groupes buildent et jouent jest. `up --wait` échoue après 5 min alors que la config
    est celle des piles déjà prouvées.
  - Conduite : ne pas prolonger au-delà des 30 min du verrou. Faire `down -v`, rendre le verrou et noter le job
    comme non joué.
  - Rejouer à une heure creuse. Le build des deux images prend à lui seul environ 18 min des 30 min.
- **Un test qui lit un dépôt voisin le lit à sa référence, jamais dans le checkout du poste** (10/12, comptabilité #62).
  Les checkouts partagés (`prospera-stories`, `prospera-plateforme`, `bilan-service`) sont figés ou posés sur une
  autre branche : `git show <étiquette ou origin/main>:<chemin>` (voir `test/voisins.ts` de la comptabilité). Et un
  socle jest qui lève l'`AppModule` à chaque fichier ne se joue plus en `--runInBand` : `--maxWorkers=1
  --workerIdleMemoryLimit=1GB` (le tas retient de 30 à 55 Mo par fichier ; « heap out of memory » à 2 Go, puis
  processus pendu).
- **Node 24 sur le poste : « An Application Control policy has blocked this file »** (10/12, catalogue). La
  stratégie de contrôle des applications de Windows bloque `confluent-kafka-javascript.node` dans un worktree neuf.
  Les octets sont pourtant identiques à ceux d'un autre worktree où il se charge (son verdict est en cache dans
  l'attribut étendu `$KERNEL.PURGE.ESBCACHE`). Ne pas toucher au réglage de sécurité. Les suites Kafka se jouent
  dans l'image `verification` (`docker build --target verification`, conteneur nommé, `npx jest`).
- **L'étage `verification` ne copie que ce qu'il nomme** (10/12, catalogue) : `openapi.json` y manquait, et
  `test/openapi`, que `.dockerignore` excluait, aussi : `openapi.spec` y était rouge alors qu'il passait sur le poste.
  Tout fichier lu ou importé par un spec doit y entrer.
- **`npm ci --ignore-scripts` laisse les binaires natifs absents** (STORY-1199) : `bcrypt` (copier
  `lib/binding/napi-v3/bcrypt_lib.node` d'un checkout de même version) et le client Confluent (aucun binaire Node 25 :
  l'invariant de câblage se rejoue avec un `moduleNameMapper` vers un double du client).
- **Prettier réécrit en LF** un fichier CRLF d'un worktree en `autocrlf=true` : le lint du dépôt entier y échoue sur `␍` ;
  le juger en `endOfLine: auto`. Un fichier reformaté sans changement est à restaurer (`git checkout`).
- **Le rebase-merge de GitHub réécrit le SHA** : une étiquette posée avant la fusion est à reposer sur le SHA de `dev`.
- **Un socket d'upgrade d'un serveur HTTP Node est en demi-ouverture** (STORY-1198) : quand le client coupe, le socket du
  serveur reçoit `end` mais `destroyed` reste faux ; attendre `end`/`close`, pas `destroyed`.
- **`erasableSyntaxOnly`** (agent, centrale) : pas de propriété de paramètre (`constructor(private readonly o …)`) ; déclarer
  le champ puis l'affecter.
- **La racine d'un volume Docker n'est pas à l'utilisateur de l'image** (STORY-1197) : `minio-donnees` est `0:0 777` ; un
  `tar -x` sous 65532 y écrit, mais sort en 2 en voulant rendre son heure à `.` ; `--no-overwrite-dir`. Un banc qui écrit
  des fichiers en `root` dans un volume MinIO ne ressemble pas au réel (`--user 65532:65532`).
- **`grep -q FIN` attrape `PREUVE_NODE_FINIE`** (STORY-1197) : attendre la fin d'un script autonome sur ` FIN$`.
- **Un `deepEqual(x, [])` resserre le type à `never[]`** (STORY-1197, `tsc`) : la suite du test ne compile plus ;
  `assert.equal(x.length, 0)`.

- **`tar` de Git Bash et un chemin `C:/…`** (STORY-1196) : GNU tar lit `C:` comme un hôte distant et ne liste rien (la
  vérification a compté 0 pièce) ; `tar --force-local -tzf C:/…`.
- **Node 25 en « strip-only » refuse les propriétés de paramètre** (STORY-1196) : `constructor(private readonly a: …)` lève
  `ERR_UNSUPPORTED_TYPESCRIPT_SYNTAX` au chargement ; déclarer les champs et les affecter.
- **Un nom de variable en `_CLE` dans un gabarit** (STORY-1196) : le juge de 1190 le tient pour un secret dans
  l'environnement ; un chemin de dossier se nomme `*_TROUSSEAU`.
- **Une capture sous `docker pause` dure ce que durent les `compose run`** (STORY-1196) : ~8 s par lancement sur ce poste,
  ~24 s de suspension pour trois actions ; regrouper avant le test au volume.

- **`python -I` ignore `PYTHONIOENCODING`** (STORY-1195) : sous Windows, un script qui imprime la sortie de `node --test`
  (« ℹ ») tombe en `UnicodeEncodeError` (cp1252). Mettre `sys.stdout.reconfigure(encoding='utf-8')` dans le script.
- **Une règle neuve à la publication casse les manifestes de test d'avant** (STORY-1195) : les 3 ans par majeure ont refusé
  les `finMaintenance` arbitraires des tests de 1193/1194 (14 échecs) ; dates ramenées dans la règle, pas la règle assouplie.

- **`assert.deepEqual(x, [])` rétrécit le type de `x` en `never[]`** (STORY-1194) : TypeScript tient `deepEqual` pour une
  assertion de type ; un `x.includes('…')` plus loin ne compile plus (`tsc`), alors que `node --test` passe. Écrire
  `assert.equal(x.length, 0)`.
- **Une suite de mutation sur un poste partagé** (STORY-1194) : 3 à 4 minutes par mutant de l'agent (22 mutants, plus d'une
  heure) ; ne pas toucher au fichier de tests pendant la passe, ajouter les cas après, puis rejouer les seuls survivants.

- **Ajv strict et les sous-schémas conditionnels** (STORY-1193) : `strictRequired` veut chaque propriété de `required`
  définie dans le même sous-schéma (`then: { required: ['x'], properties: { x: true } }`), `strictTypes` veut `type` dans un
  `items` conditionnel ; et la garde « objets fermés » de `contrats-agent.test.ts` refuse un `type: 'object'` ouvert. Issue :
  pas de `type: 'object'` dans `if`/`then`/`else`, et un `items` conditionnel FERMÉ (copie du service avec la règle en plus).
- **Le poste s'est mis en veille pendant une suite** (STORY-1193, ~03:00 → ~10:00) : `subprocess` a levé un `timeout`
  négatif, git et `gh` ont échoué en « TLS handshake timeout ». Le script de mutation restaure le fichier dans un `finally` :
  vérifier `git status` puis relancer seulement les mutants restants.
- **Python `open(p, 'w')` sans `newline=''` écrit des CRLF sous Windows** (STORY-1193) : `.gitattributes` (`eol=lf`) les
  normalise au commit, mais la copie de travail reste CRLF jusqu'au prochain `checkout`.

- **Le lint en local sur un checkout CRLF cache les vraies erreurs** (STORY-1192) : des milliers de `Delete ␍` noient deux
  `no-unnecessary-type-assertion` qu'a trouvées le lint Node 24. Filtrer : `npx eslint … | grep -v "␍"`.
- **Pile de recette sur un poste chargé** (STORY-1192) : `up --build` de onze images ne tient pas dans 28 min (les
  `npm ci`). Construire d'abord par lots de deux ou trois services (`docker compose build <svc…>`, verrou rendu entre
  deux), puis `up` + recette sur un cache chaud (~10 min). Un script d'essai de prise du verrou ne se relance pas après
  « PRIS ».
- **Une réinstallation n'est pas un rejeu** (STORY-1192) : même demande, même clef dérivée ⇒ le plan d'avant. La clef
  porte la désinstallation (inchangée sans réinstallation, prouvé par un test).
- **`format: 'date-time'` dans un contrat lu par Ajv strict sans `ajv-formats`** (STORY-1191) : l'agent et la centrale
  refusent alors de compiler le schéma (« unknown format "date-time" ») ; les tests de la plateforme, eux, passaient. Un
  motif d'instant (`INSTANT_UTC`) à la place, et un test de la plateforme qui compile chaque schéma sous Ajv strict sans
  formats.
- **Écrire du TypeScript depuis Python** (STORY-1191) : dans une chaîne Python non brute, `\n` ou `\r?\n` devient un
  vrai saut de ligne dans le fichier écrit (une expression régulière ou un gabarit cassés). Chaînes brutes (`r'…'`) ou
  `chr(92)`.
- **Le `docker compose` d'un gabarit en JSON** (STORY-1190) : Compose lit le JSON (sous-ensemble de YAML) ; un juge sans
  dépendance le lit par `JSON.parse`. Les clés `x-…` sont permises dans un service ; une autre clé inconnue fait refuser le
  fichier. `$$` échappe le `$` d'une commande.
- **Mongo en jeu de réplicas : `rs.initiate` rend la main avant que le nœud soit primaire** (STORY-1190) : un `createUser`
  juste après tombe en « not primary ». Attendre `db.hello().isWritablePrimary` (borné).
- **Un balayage sans témoin ne prouve rien** (STORY-1190) : à 250 → 300 ms par connexion sur un hôte chargé, un port ouvert
  sur le même réseau était manqué. Un témoin qui écoute, vérifié puis balayé avec les cibles ; 1,5 s par connexion, toutes
  les adresses à la fois par tranches de 400 ports. Docker rend joignable, depuis un autre réseau, la cible d'un port
  publié (le 8443 de Traefik) : c'est l'entrée locale, rapportée à part.
- **Deux boucles d'attente du verrou lancées à la suite** (STORY-1190) : la première a pris le verrou et lancé la preuve, la
  seconde a continué d'attendre — et l'aurait relancée au rendu. Une seule boucle à la fois ; arrêter (`TaskStop`) toute
  boucle passée en arrière-plan.
- **421 et 422 sont des comptes collectifs** (`comptes-collectifs@1`, catégorie `SALARIE`) : une écriture proposée qui
  les mouvemente sans tiers reste en attente (`TIERS_REQUIS`), sans erreur visible au consommateur (STORY-1145). Le socle
  l'a vu ; un test qui corrige le brouillard doit aussi garder le tiers de la ligne. Un `attendre` de socle qui échoue
  gagne à dire l'état où le fait est resté (statut, motif, détails).
- **CI GitHub de la comptabilité : `startup_failure` sans job** (STORY-1145, #51, 07/12 ~19:30) : un push sur une PR
  n'a d'abord lancé aucun run, puis un run mort-né (« workflow file issue », fichier inchangé). Pas un défaut de la
  branche ; les preuves se rejouent sous Docker (étage `verification`, socle `grp-b`).
- **Une PR dont la base bouge pendant la story** (STORY-1145) : `dev` a reçu CORRECTIFS-6 (OpenAPI) ; rebase local,
  cliché OpenAPI revérifié, poussée sous `MNV-1145-b`, nouvelle PR (#51), l'ancienne fermée.

- **Une PR ouverte depuis une branche renommée** (STORY-1164) : après un rebase, la branche locale `MNV-1164` poussée
  sous `MNV-1164-b` ; un `git push` suivant (sans destination) n'a rien poussé sur `MNV-1164-b`, et la PR a fusionné
  sans le dernier commit. Toujours `git push origin HEAD:<branche-de-la-PR>` et comparer `headRefOid` au SHA local
  **avant** `gh pr merge`.
- **CORRECTIFS-6 de A dans la comptabilité** (07/12) : un cliché `openapi.json` gardé par `src/openapi.spec.ts`
  (régénérer par `npm run openapi:snapshot` à tout changement de contrat) et une garde des classes `…Dto` homonymes ;
  et une CI GitHub (unitaires et socle complets) sur chaque PR. Une collection neuve entre aussi au plan d'effacement
  (`plan-d-effacement.invariant.spec.ts`).

- **`BilanModule` est monté SEUL par ses specs de graphe** (`bilan.module.ecarts/solvabilite/depot-fiscal.spec.ts`, sans
  `ClsModule`) : un provider neuf qui injecte `ClsService` y casse 23 tests — visibles seulement sous Node 24 (sous
  Node 25, ces suites tombent avant, sur le binding de Kafka). Injecter `ClsService` en `@Optional()` et lire, à défaut,
  `ClsServiceManager.getClsService()` (STORY-1163).
- **Le checkout de bilan gardait `zone-franche-togo-1.1.json` en CRLF** (extrait avant `CORRECTIFS-2`, que `git
  checkout` d'une branche ne réécrit pas) : `GET /referentiels` rendait 502 dans `openapi-contract.e2e`. `rm` du fichier
  puis `git -c core.autocrlf=false checkout -- <fichier>` (STORY-1163).

- **`compose up` de balance avec la surcharge de développement : la compilation en « watch » a pris 4 min 30 s**
  (STORY-1162, 13:53 → 13:58) et l'attente bornée à 5 min a rougi alors que l'application allait démarrer. La preuve de
  santé se joue sans `docker-compose.override.yml` (cible `runtime` du Dockerfile, compilée à la construction) : saine
  en 4 min, construction comprise.
- **Une séquence `\u…` écrite par l'outil d'écriture ou dans un heredoc arrive comme le caractère lui-même**
  (STORY-1162) : une expression régulière `/\u202f/` devient une espace fine littérale, que `no-irregular-whitespace`
  refuse. Construire la séquence par `chr(92) + 'u202f'` dans un script Python, et relire l'octet (`od -c`).
- **Une mutation manuelle par `npx jest` complet prend quatre à cinq minutes par mutant sur le poste chargé** (STORY-1161) :
  ts-jest vérifie les types du graphe à chaque passe. Une configuration de mutation à part (`isolatedModules: true`,
  `--maxWorkers=1`, `--config` vers un JSON du scratchpad) ramène un mutant à une minute environ ; elle laisse aussi
  « vivre » les mutants qui ne compilent pas (`noUnusedLocals`) au lieu de les compter tués à tort.
- **`test:schemas` sur une pile neuve : le premier test peut dépasser 30 s** (ordre « s », 02/12). Karapace répond
  au `up --wait` mais n'est pas encore chaud ; le premier `it` (`paiement.compte.changed` s'enregistre) tombe en délai
  et emporte son `describe`. Repassé vert sans rien changer : le rejouer avant de conclure à une incompatibilité.
- **Une nouvelle nature de preuve d'encaissement (paiement)** : l'index unique partiel `(organizationId,
  cleDeclaration)` couvre toute l'origine `DECLARE`. Un document `DECLARE` sans `cleDeclaration` y collisionne dès le
  second ; ranger la clef dans `cleDeclaration`. Et `compteEncaissementId` est refusé comme champ de `demandes` :
  l'invariant « aucun champ de solde » lit `encaisse` dans le nom (`compteDeDestinationId`).
- **Worktree du catalogue sous `core.autocrlf=true`** : un script qui garde les CRLF d'une spec lui fait sortir des
  centaines d'erreurs prettier ; normaliser en LF avant le lint (Git rétablit à l'extraction).
- **Un service neuf qui injecte `PorteeDossiersService` doit importer `ReadModelsModule`** (STORY-1160) : le module
  n'est pas global ; les unitaires et l'e2e (fournisseurs en doublure) restent verts, seul `app-cablage.invariant` le
  voit, et il ne tourne que sous Node 24 (liaison native de Kafka) : la pile `compose` sort « unhealthy ».
- **Une date passée par `structuredClone` sous jest vient d'un autre « realm »** (STORY-1160) : `instanceof Date` y
  est faux, et l'empreinte canonique de 1159 la sérialise `{}`. Dans un test, refaire `new Date(…)` avant de
  recalculer une empreinte.
- **Un contrôleur neuf de balance-service rougit trois comptes tenus à la main** (STORY-1159) : la portée par
  collaborateur (e2e, nombre de contrôleurs nichés), l'invariant `portee-cabinet` (un contrôleur non niché doit porter
  `@PorteeDuCabinet()` ou sa raison) et le contrat OpenAPI (un `422` y est réservé à la balance déséquilibrée). Les
  ajuster dans la story ; l'invariant de portée n'est vu que par la suite complète.
- **`python - <<EOF` et les accents** (STORY-1159) : une chaîne accentuée passée par l'entrée standard ne se retrouve
  pas dans le fichier (décodage de la console) ; écrire le script dans un fichier.

- **Une boucle d'attente du verrou plus longue que le délai de l'outil** (STORY-1157) : sous la charge (une mutation en
  fond), quatorze tours de dix secondes dépassent 150 s ; la boucle passe en arrière-plan et peut prendre le verrou
  sans qu'on le voie. Huit tours au plus, puis relire le fichier du verrou.
- **Une référence de facture se compare sans casse ni espace, pas sans tiret** (STORY-1157) : `SG-5521` et `sg 5521`
  diffèrent ; le cas de test doit garder le tiret.

- **Une vérification d'identifiants doit lire ces identifiants** (STORY-1152) : la déclaration d'une étape vérifiait
  les écritures à rattacher contre un ensemble lu pour les déclarations déjà écrites ; une écriture neuve à rattacher
  n'y était jamais, d'où `ECRITURE_NON_LIABLE` à tort. Les unitaires (règles pures) ne le voyaient pas ; le socle, si.
  Remède : la lecture reçoit les identifiants demandés.
- **Une branche déjà poussée qu'il faut rebaser** (STORY-1152, après la fusion de 1173) : sans push forcé, pousser la
  branche rebasée sous un autre nom (`MNV-1152-b`) et ouvrir la PR depuis elle ; supprimer l'ancienne après la fusion.
- **Une propriété redéfinie (`declare`) dans un DTO enfant garde les décorateurs du parent** (STORY-1151) :
  `ModifierRisqueDto extends InscrireRisqueDto` avec `declare motif: string` et `@IsNotEmpty()` laissait passer un `PUT`
  sans motif — class-validator cumule les métadonnées, et le `@IsOptional()` du parent l'emporte. Seul le socle l'a vu
  (les unitaires appellent le service). Remède : une classe commune sans le champ, et deux classes sœurs ; un test de
  corps par `validateSync`.

- **`exercice.debut` de dossier-service est un instant ISO, pas un jour** (STORY-1149) : `${exercice.debut}T23:59:59.999Z`
  donne une date invalide (`Date { NaN }`) et une requête qui ne trouve rien, sans erreur. Passer par
  `bornesDe(exercice)` (jours civils) avant de construire une borne ; 970 le fait déjà. Trouvé par un test unitaire
  qui vérifie le filtre envoyé à Mongo.
- **Une session d'instantané ne porte pas d'opérations concurrentes** (STORY-1150) : un `Promise.all` de lectures
  dans une même session `snapshot` risque des instantanés différents ou un refus du pilote ; les lectures se font une
  après l'autre (comme 968). Et un mutant d'une valeur par défaut survit quand toutes les données de test la partagent
  (le non échu « à 0 % » sous un barème dont la première tranche est à 0 %) : un cas avec un autre barème le tue.
- **Mutants qui ne compilent pas** (STORY-1149) : `noUnusedLocals` / `noUnusedParameters` rendent « invalides » les
  mutants qui laissent une variable ou un import sans usage ; les réécrire pour qu'ils compilent (`&& false`,
  `=== 'X'`, double application).

- **Une écriture glissée en base par un test heurte les index uniques du journal** (STORY-1158, socle) : une copie
  d'une écriture validée garde `rangProvisoire` et `rang` (index `un_numero_provisoire_par_journal_v2`,
  `un_numero_definitif_par_journal`) : E11000. Lui donner des numéros libres (9999) avant `insertOne`.
- **Heredoc long et apostrophes typographiques** (STORY-1156) : deux scripts Python passés par `python - <<'EOF'` dans
  l'outil Bash ont échoué (« unexpected EOF while looking for matching `'` ») alors que le délimiteur était cité.
  Écrire le script dans le scratchpad avec l'outil d'écriture, puis `python -I <fichier>`.
- **`devise-paquet.exhaustivite` rouge sous Windows seulement** (vu par STORY-1156) : la suite compare des chemins
  `modules/…` à des chemins `modules\…` ; verte sous Node 24 (image Linux). Ce n'est pas une régression.

- ✅ **Résolu par l'ordre « n3 »** (comptabilité #35, `dev` `e1f68a4`). **`plan-du-client.socle-spec` est rouge depuis 1142** (vu par STORY-1155, aussi sur `origin/dev` `f1df6dd`) : la suite
  de 1095 attend le plan publié d'avant le texte officiel — `521200` n'a plus la racine `52` mais `521`, et `911100`
  (refusé `COMPTE_SANS_RACINE`) est désormais accepté, ce qui décale les tests suivants (9 rouges sur 16). À remettre au
  plan officiel (suite de 1142) : non fait, hors du périmètre de 1155.
- **Poste saturé = socle Docker faux rouge** (STORY-1155, 21:40 → 22:03) : CPU à 100 % (jest de `_wt-d-notif` à 7
  workers, `tsc` de `_wt-c-bilan`) ; `beforeAll` au-delà de 180 s, suites tuées à 420 s, même sur une pile neuve.
  Règle : `jest --maxWorkers=2` et mutations une à une hors Docker pendant qu'une pile tourne ; lire la charge
  (`Win32_Processor.LoadPercentage`) avant de conclure.
- **Kafka de la pile `grp-b` jamais sain** (STORY-1155, 20:03 et 20:14) : `dependency kafka failed to start`, deux fois
  de suite sur un poste sans autre pile ; sain à 20:52 sans rien changer. Le script dit désormais les journaux de Kafka.
- **Un `Buffer` relu par `lean()` est un `Binary` de MongoDB** (STORY-1154) : `Buffer.from(binaire)` rend **zéro octet**,
  sans erreur. Le procès-verbal figé se servait vide ; seul le socle (vraie base) l'a vu, les unitaires construisaient des
  `Buffer`. Lire `binaire.buffer` et revérifier l'empreinte avant de servir (`octetsDuProcesVerbal`).
- **Le poste s'est mis en veille au milieu d'une passe Docker** (STORY-1154, 15:20 → 18:28) : `timeout` ne compte pas
  le temps de veille, le verrou est resté pris trois heures. Pendant une passe, garder le poste éveillé ; au réveil, rendre
  le verrou dès la fin de la passe.
- **`ecritures.socle-spec` : stabilisé (#32)** — la borne de document-service de la suite est celle de production (3 s) ;
  mesurée, l'attente d'une doublure instantanée sous 20 saisies concurrentes monte à 631 ms (piège ci-dessous, gardé pour
  l'histoire).
- **`cloture.socle-spec`, course D-970-10 (une clôture au milieu de dix lettrages), même cause** (STORY-1154) : sous la
  charge du poste, des lettrages reçoivent 503 `DOSSIER_SERVICE_INDISPONIBLE` (borne de dossier-service de 800 ms dans
  le processus de jest) ; sur `origin/dev` comme sur 1154 (copie qui imprime les corps : clôture 201, lettrages 503).
  Remède porté par **#33** (STORY-1155, `dev` `8242f19`) : bornes de production (3 s) ; le 503 n'est plus revenu.
- **`ecritures.socle-spec`, « 20 saisies concurrentes », rougit au poste chargé** (STORY-1153) : un ou plusieurs 503
  `DOCUMENTS_INDISPONIBLES` (doublure de document-service bornée à 800 ms, dans le processus de jest). Rouge aussi sur
  une image neuve de `origin/dev` sans la story : une course de temps, pas une régression. Pour le prouver, rejouer la
  suite sur une image de `origin/dev` (archive) dans la même fenêtre. Et un mutant qui fait échouer `refus()` d'un test
  (« attendu : un refus ») est tué, même sans « Expected » dans la sortie : lire le journal du mutant.
- **Un mutant « survivant » parce que le socle n'a pas démarré** (ordre « g ») : sous charge, le `beforeAll` du socle
  `factures` a dépassé 180 s ; toutes les assertions tombent et le script (qui exige « Expected ») le dit survivant. Lire
  le journal du mutant (`Exceeded timeout`) et le rejouer seul ; un délai n'est jamais un mutant tué.
- **La pièce justificative se lit sous `pieceJustificative.pieceId`** dans la vue d'une écriture, pas `pieceId`
  (ordre « g », socle `factures`).

- **Le socle qui ne sortait pas : le producteur Kafka de la comptabilité** (STORY-1144) : `onModuleDestroy` ne
  déconnectait que le producteur ; un envoi en vol (client d'administration qui prépare un topic) restait ouvert après
  la fermeture de l'application — « Cannot log after tests are done » (`tiers`) et « Jest did not exit » (les huit
  ensemble). Corrigé : l'arrêt attend les envois en vol. Les neuf suites ensemble sortent en 0.
- **Deux socles partagent les topics de Kafka** (STORY-1144) : un groupe neuf lu `fromBeginning` relit les faits publiés
  par la suite d'avant ; `flux` comptait `F1` deux fois après `flux-paiement`. Des identifiants propres à chaque suite
  (`FP1`), et un compte filtré par organisation quand c'est possible.
- **Karapace tout juste levé** (STORY-1144) : les deux premiers enregistrements ont dépassé 30 s (`registre-spec` de
  paiement rouge en cascade) ; repassé sur le registre chaud : 19/19. Laisser chauffer le registre avant la suite.
- **Une mutation interrompue laisse son mutant** (STORY-1144) : un `TaskStop` sur le script a laissé un mutant dans
  `ecriture-d-encaissement.ts` ; `git status` après toute mutation interrompue, `git checkout --` du fichier.

- **Attendre « EN_ATTENTE » attrape un fait tout juste reçu** (STORY-1143, socle `flux`) : un fait est gardé
  `EN_ATTENTE` motif `RECU` avant d'être traité ; une attente sur le statut seul a vu `RECU` au lieu de `PERIODE_CLOSE`.
  Attendre un fait TRAITÉ (`motif !== 'RECU'`).
- **Jest résout `x.json` avant `x.ts`** (`moduleFileExtensions` `js, json, ts`) : `imputation-des-flux.json` à côté de
  `imputation-des-flux.ts` rendait le JSON à `import … from './imputation-des-flux'` (« is not a function »), alors que
  `tsc` compilait. Une donnée a un nom distinct (`…-declaree.json`).
- **Le socle à huit suites (`tiers`, `validation`, `tenue` en plus) n'est pas sorti** (« Jest did not exit ») : le
  conteneur a tenu le verrou jusqu'à `docker rm -f`. `flux` seule sort en 0. Une passe longue se surveille et le
  conteneur se tue dès le résumé écrit (STORY-1143).
- **Une PR du catalogue dépassée par `dev` ne se rebase pas ici** (push forcé refusé) : une branche neuve depuis
  `origin/dev`, recopie, PR neuve, l'ancienne fermée (#100 → #101). Et ne supprimer la branche locale qu'après avoir lu
  `mergedAt`.

- **Un mutant qui fait échouer une assertion sur des `bigint` « rougit » en « Test suite failed to run »** (STORY-1148) :
  le travailleur de jest ne sait pas sérialiser un `BigInt` (`Do not know how to serialize a BigInt`) et la suite paraît
  ne pas compiler. Jouer la mutation en `--runInBand` : l'échec d'assertion s'affiche normalement.
- **Le socle peut sortir en 1 avec toutes ses suites vertes** (STORY-1148) : « Cannot log after tests are done » du
  relais de l'outbox (client Kafka déconnecté à l'arrêt de l'application, suite `factures`). Lire le résumé ; la
  repasse de la suite seule est sortie en 0.

- **Un mutant qui laisse un import ou une variable inutilisés ne compile pas** (ordre « c ») : ts-jest refuse
  (`noUnusedLocals`), et le mutant « rougit » par compilation, ce qui ne prouve rien. Écrire le mutant pour qu'il garde
  chaque nom employé (ex. `return Boolean(MODULES_DU_PREFIXE) || prefixe === ''`). Le script doit compter les
  « 0 total » comme une compilation.

- **`manifestes:garde` lit par défaut le checkout partagé `prospera-stories`** (ordre « b », lot 8) : en retard sur
  `main`, il fait rougir la garde sur des manifestes sans rapport (`paiement`, `terrain`). Toujours
  `MANIFESTES_SOURCE=<worktree à origin/main>/manifestes`, pour `copier` ET pour `garde` (D-979-50).
- **Un script repris d'une session précédente peut être en CRLF** (ordre « b ») : un `str.replace` Python sans
  vérification n'y a rien remplacé, et la preuve a porté un attendu `undefined` (2 KO du script, pas du code). Tout
  remplacement passe par un outil qui compte les occurrences et garde la fin de ligne (`remplace.py` du scratchpad).
- **`npm ci` d'une image peut tomber sur un téléchargement GitHub** (`618 jwt:expired`, binaire prébâti de
  `@confluentinc/kafka-javascript`, puis repli sur node-gyp sans Python) : transitoire, relancer la passe ; le script
  autonome a rendu le verrou tout seul.

- **Ne jamais muter le checkout pendant une preuve Docker qui construit depuis lui** (STORY-1147). `docker compose up
  --build` prend le dossier du dépôt comme contexte : un script de mutation lancé en même temps aurait mis un mutant dans
  l'image du service. Le script a été arrêté et le fichier restauré (`git checkout`, qui a retrouvé un mutant en place).
  La mutation se joue avant ou après la passe, jamais pendant. Seule l'image `verification` part d'une archive.
- **`manifestes:copier` recopie TOUTES les sources** (STORY-1147) : la recopie de `comptabilite` a entraîné `ged` 1.12.0
  (voulu) et `declarations` 1.1.0, que la publication refuse (C7). Lancer les suites `manifeste` du catalogue ; une source
  refusée se garde à sa version par une divergence déclarée, avec une demande à son groupe.
- **Le contrôle tôt d'une story neuve peut changer l'ordre des refus d'une suite plus ancienne** (STORY-1147, AC-4) : le
  socle de 970 attend `EXERCICE_SUIVANT_NON_OUVERT` avant tout. Le contrôle neuf se place après les préalables existants,
  et celui qui fait foi reste dans la transaction.

- **Un nom de branche de docs peut déjà exister sur le distant** (STORY-1142) : `docs-1142` portait le découpage du 26/11 ;
  `git push -u origin docs-1142` a été refusé (non fast-forward) et `gh pr create --head docs-1142` a ouvert la PR sur
  l'ANCIENNE branche (#1100, fermée). Avant `gh pr create` : `git ls-remote origin <branche>` ; si elle existe, un autre nom
  (`docs-<n>-annonce`), et relire `gh pr view --json files` avant de fusionner.
- **`pdftotext -layout` mêle deux colonnes d'une liste** (STORY-1142, page 251 du SYSCOHADA : 4812 → 4818 rangés à côté de
  leurs libellés décalés) : `-simple` (xpdf 4.00 de Git for Windows) garde l'ordre de lecture. Et une regex de tête de
  classe (`CLASSE`) avale « 93 COMPTES DE RECLASSEMENTS » : ancrer `^\s*CLASSE\s*\d`.
- **`python -I` ignore `PYTHONIOENCODING`** (mode isolé) : un script qui imprime « → » plante sous cp1252 ; `python -I -X utf8`.
- **Les plans de comptes plus profonds changent les racines des tests** (STORY-1142) : 521100 passe sous 5211, 411100
  sous 4111, « 9999 » et « 911100 » sont au plan (classe 9) ; un test « hors plan » prend un numéro sans racine au
  SYSCOHADA révisé (74, 76, 80, 20, 30) et restreint les référentiels du contexte (la CIMA et le SFD ont 74).
- **Une suite rouge du poste à cause du client Kafka de Confluent se rejoue sous Node 25 avec une doublure du module**
  (`moduleNameMapper` vers un stub `KafkaJS.Kafka`, config jest temporaire hors dépôt) quand la story touche une suite qui
  ne charge Kafka que par câblage (bilan `referentiel-catalogue.spec`) — sinon elle n'est jouée nulle part avant l'image.

- **`TaskStop` sur une preuve lancée en arrière-plan ne tue pas son `bash`** (STORY-1135) : la passe arrêtée a continué,
  une seconde est partie, et les deux ont visé la même centrale en même temps (résultats mêlés, journal brouillé). Avant de
  relancer une preuve : `ps -ef | grep preuve`, `kill` des PID restants, `down -v`, puis une seule passe. Même famille que le
  piège de 1127 (boucle d'attente du verrou).
- **Ne pas changer la version d'un paquet de la plateforme que `point-de-decision` épingle** (STORY-1135) :
  `@prospera/signature` y est épinglée `"0.1.0"` ; passée en 0.2.0, `npm ci` des images cherche 0.1.0 sur le registre public
  (404) et l'image ne se construit plus, alors que les tests locaux (liens de l'espace de travail) restent verts. Un ajout
  garde la version ; l'étiquette date la copie.
- **Un exécuteur root écrit le volume d'échange en root** (STORY-1135) : le contact (`node`) reçoit `EACCES` au premier
  dépôt et s'arrête. Pour le socket Docker : `group_add: ["0"]` (socket `rw-rw----` de groupe 0 sur Docker Desktop), jamais
  `user: "0"`.
- **Git Bash réécrit le chemin passé à `docker run --entrypoint ls … /usr/local/…`** (« C:/Program Files/Git/usr/… ») :
  `MSYS_NO_PATHCONV=1` devant (rappel de §1.7, payé encore).

- **L'agent comparait le numéro d'une heure de référence sans regarder sa clé** (STORY-1134) : AD-7 dit « croît par clé » ;
  une clé renouvelée de la centrale repart de 1, et toutes ses heures auraient été refusées `HEURE_ANTERIEURE`. Tout compteur
  d'artefact signé se garde **par `kid`** (`numerosParCle`), un magasin ancien rattaché à la clé de sa licence.
- **Le résumé d'un état se compare AVANT de préparer le contact** (STORY-1134, test du jumeau) : préparer journalise
  `CONTACT_PREPARE`, ce qui change la tête du journal ; deux magasins « identiques » ne le sont plus après.
- **Volumes créés à la main dans une preuve** (`docker volume create grp-b_jumeau-*`) : sans les étiquettes de compose,
  `down -v` ne les supprime pas ; la trappe de la passe les supprime nommément.

- **Paiement, garde de STORY-284 (aucune conversion)** : elle refuse tout identifiant qui contient `taux`, **même
  `tauxTvaPourDixMille` comme clé d'objet dans une spec de `src/`** (le champ du schéma de `facturation`). Écrire la TVA d'un
  fait de test par `JSON.parse('…')` (STORY-1136).
- **Paiement, l'e2e réécrit `docs/recette-uj1-mesures.md`** à chaque passage : le remettre (`git checkout`) avant un commit
  (STORY-1136).
- **Une recette de pile qui dure plus de ~150 s se lance en arrière-plan** sous `timeout` (le premier passage de 1136, au
  premier plan sous `timeout 170`, a été coupé au milieu ; le second, en arrière-plan, a fini) (STORY-1136).
- **Catalogue : `manifestes-seed.service.spec.ts` épingle la version de chaque manifeste recopié** : une recopie
  (`manifestes:copier`) le fait rougir ; amender l'assertion de la version précédente avec la nouvelle (STORY-1136).

- **Une copie faite depuis une BRANCHE de la plateforme fait rougir « copié à une étiquette »** (STORY-1133) : c'est
  voulu pour éprouver un contrat avant de le figer (`ETIQUETTE=origin/MNV-<n> npm run plateforme:copier`), mais il faut
  recopier à l'étiquette avant la fusion, puis rejouer le test.
- **Un relais Kafka relit un offset pas encore validé après un redémarrage** (STORY-1133, pile) : l'exécuteur de la
  plateforme a relu l'offset 2 ; le dédoublonnage par `eventId` dans le magasin (pas l'offset) est ce qui tient.
- **Le journal de l'agent commence par `HORLOGE_INITIALISEE`** : un test qui lit « la première entrée » doit filtrer par
  type d'événement.

- **La clé de test `centrale-test-2026` expire le 2027-01-01** (STORY-1132) : un test qui vérifie une licence ou un état
  voulu à une heure de 2027 rougit (`CLE_EXPIREE`) alors que la dérivation est juste. Les tests de 1132 gardent l'heure de
  la centrale en décembre 2026 (les échéances, elles, sont en 2027) ; de nouveaux vecteurs sont à publier avant le 08/01.
- **Un heredoc Bash qui contient un script Python à apostrophes casse encore** (« unexpected EOF », STORY-1132) : écrire
  le script par l'outil d'écriture, même court.
- **Produire une fixture par le code d'un autre service sans Docker** (STORY-1132) : `ts-node` du checkout en
  `transpileOnly`, `require` des fichiers purs (`traces-d-abonnement.ts`, `evenement-sortant.ts`), l'enveloppe refaite
  comme `OutboxService.enfiler` avec `eventId` et `occurredAt` fixés, puis vérifiée par le garde du service :
  `s1132/capturer-paiement.js` de la session (non versionné), le commit source écrit dans la fixture.

- **Une passe sous verrou figée 2 h** (j, 27/11) : `up -d` a échoué (Docker a rendu une 500 au démarrage de Kafka), et la
  boucle d'attente de santé, bornée en tours et non en temps, ne s'arrêtait pas sur l'échec ; `timeout` de Git Bash ne tue pas
  toujours `docker.exe`. Désormais : `timeout -s KILL` partout, **échéance murale** (`date +%s`) sur chaque attente, **sortie
  immédiate avec `down -v`** sur un `build`, un `up` ou une santé en échec, la passe entière sous `timeout -s KILL 1200`, et sa
  progression relevée au premier plan toutes les deux minutes.
- **Deux scripts de mutation lancés en même temps sur le même fichier** (j) : le premier, passé en arrière-plan par l'outil, a
  continué pendant que le second tournait ; l'un a « restauré » une version déjà mutée, et le commit a emporté une valeur de
  mutant (`ORIGINE-DES-SCHEMAS.json`), vue par la suite complète du dossier. Un script de mutation à la fois ; `git diff
  --stat` contre le commit de base avant chaque commit.
- **Le client Kafka de Confluent relit aussitôt un message en échec** (j) : la supervision ne retarde que les démarrages. Un
  consommateur qui appelle un service HTTP à chaque message doit attendre lui-même entre deux échecs (D-1124-34), sinon il
  martèle le service en panne (162 appels en 111 s, jusqu'au 429).
- **Amorcer un service d'un autre groupe sans rejouer sa chaîne métier** (j) : son contexte Nest (`createApplicationContext`
  de l'`AppModule` compilé, dans son image), Kafka et Redis injoignables pour ce seul processus, et ses registres : ses
  transactions, son journal et son outbox servent, son relais publie.

- **Une boucle d'attente du verrou au premier plan est passée en arrière-plan** (STORY-1131) : 14 tours de 10 s plus une
  suite jest lancée à côté ont dépassé le seuil de l'outil. Elle a fini sans prendre le verrou, mais c'est le piège de 1127.
  Tours plus courts (≤ 100 s) et rien de lourd en parallèle pendant l'attente.
- **Une mutation qui laisse un paramètre inutilisé rougit au compilateur, pas sur une assertion** (STORY-1131, `TS6133`) :
  écrire la mutation pour qu'elle compile (`&& organisationId === ''`).
- **`docker create … sh /script.sh` sous Git Bash** : MSYS réécrit `/script.sh` en `C:/Program Files/Git/script.sh`
  (STORY-1131) ; poser `MSYS_NO_PATHCONV=1`.

- **Un relevé de mémoire en `Start-Job` a figé la passe près de quatre heures, verrou tenu** (STORY-1137, 04:32 → 08:19) : le
  `finally` attendait l'arrêt du travail (`docker stats` en boucle) avant le `down -v`. Relever la mémoire par un processus
  séparé, BORNÉ en tours, tué par son PID ; et un `timeout` sur CHAQUE commande Docker de la passe (`passe.sh` de 1137).
- **Les routes d'administration du catalogue sont sous `/api/v1/catalog/…`** (`admin/referentiels`, `entitlements`), celles du
  moteur et de l'essai à la racine (`/api/v1/installations`, `/essais`, `/jeux-demonstration`) : une recette qui vise le catalogue
  de l'essai par `ESSAI.catalogue` (`…/api/v1`) ajoute `/catalog` aux premières (404 « Cannot POST »).
- **Un `Dockerfile` lu par un test n'existe pas dans l'étage `verification`** de l'image : une garde du checkout se saute quand
  le fichier manque, sinon Node 24 rougit en `ENOENT`.
- **Un fichier de schéma qui importe un service du moteur crée un cycle d'import** (`Cannot read properties of undefined
  (reading 'name')` au chargement d'un `@InjectModel`) : les énumérations partagées par un schéma vont dans un fichier sans
  import (`statuts-d-installation.ts`).
- **Un champ `type: Object` neuf d'un schéma du catalogue rougit `schemas-sans-chemin-mixed.spec`** : l'inscrire comme objet libre
  voulu, avec sa raison.

- **Un script de preuve qui lève avant `client.close()` garde Node en vie** (STORY-1130) : la passe a attendu le `timeout`
  du script, verrou tenu, après un `E11000` du semis (deux organisations dont les quatre derniers caractères étaient
  égaux). Finir le script par `process.exit` dans `catch` et `then`, et tirer les clefs de preuve de l'identifiant entier.
- **Une suite de minuteries rougit sous la charge de l'étage `verification` du catalogue** (`jetons-du-moteur.spec`, non
  touchée, 1 test sur 1 746) : verte seule trois fois sur trois dans la même image. La rejouer seule avant d'accuser le diff.
- **Une mutation du registre survit si le double ignore `upsert`** (STORY-1130) : un faux `updateOne` qui crée toujours la
  ligne rend `{ upsert: false }` invisible. Le double imite MongoDB : sans `upsert`, une ligne absente n'est pas créée.
- **Une version neuve d'un fichier recopié peut arriver pendant la story** (paquet fiscal, STORY-340 de C) : relire la
  source juste avant la fusion, pas seulement avant la copie ; remplacer la copie dans le même commit (une seule recopie).

- **Une suite rouge connue du poste masque une assertion neuve** (suite « h » de STORY-1124) : `ged.service.spec` rougit sur
  le poste (copies CRLF) avant d'atteindre la liste des schémas consommés ; un schéma consommé neuf ne s'y voit que sous
  Node 24 (étage `verification`). Ajouter un fait consommé = mettre à jour cette liste, et lire l'étage `verification`.
- **Un fait d'un dossier reprend les attentes de ce dossier** (D-1124-21) : une preuve qui compte les appels au fiscal
  après un fait doit soustraire ceux de la reprise.
- **Le filtre global du catalogue retire en silence un champ hors de sa liste blanche** (STORY-1129) : le 409 portait
  `module`, les unitaires le voyaient (ils lisent l'exception), la pile ne le servait pas. Un refus neuf du catalogue nomme
  ses précisions dans un champ de la liste (`code`, `refus`, `modules`, `planId`…) et une recette le lit sur la pile.
- **Installer par le plan, c'est appeler les vérifications** (STORY-1129) : une recette qui passait par le `PUT` d'un module
  à adresse sans lever son service rougit en `SERVICE_INJOIGNABLE` ; lever les services qui vérifient avant le plan.
- **Un seul plan pour deux modules resserre la course de l'état publié** : le service lecteur (dossier) ne voit `EN_SERVICE`
  que quelques secondes après `TERMINE` ; une création juste après rend `403 ABONNEMENT_EXPIRE`. Rejouer sur ce seul refus.
- **Une passe de plusieurs suites en un lancement** : un `read ECONNRESET` du poste dans l'une rougit les suivantes ; jouer
  une suite par `npm run recette` (`PASSE_UNE_A_UNE`), chaque journal la sienne.
- **Une attente au premier plan de plus de ~3 min passe en arrière-plan** (l'outil la déplace) et `TaskStop` ne la tue pas :
  boucles de 165 s au plus, puis `ps -ef | grep` et `kill`.

- **Karapace rend `50003` (« Error while forwarding the request to the master ») juste après sa santé** (STORY-1128) : un
  premier `POST /subjects/…` lancé dès `healthy` échoue ; l'enregistrement du script, quelques secondes plus tard, passe.
  Attendre un premier `GET /subjects` qui répond avant d'écrire, ou rejouer une fois.
- **Un contrat JSON se compare par empreinte CANONIQUE** (`sha256` de `JSON.stringify(JSON.parse(texte))`) : le checkout du
  catalogue est en CRLF (`matrice-etats.json` 51 285 octets), l'export et l'image en LF (49 572) ; une empreinte des octets
  rougirait selon le poste.
- **Ajouter un champ à la comparaison de l'émetteur casse les cas « inchangé » des tests** (`emis` sans le champ = un état
  d'avant la livraison, donc republié) : c'est voulu ; ajouter le champ aux états émis de ces cas, et garder un cas « sans le
  champ ⇒ republié une fois ».
- **Une sous-session coupée par le réseau (ENOTFOUND) pendant une story longue** (deux fois en 1128) : tout poussé tôt
  (fiche et annonce fusionnées, branches poussées), passe Docker dans un script `nohup` à trappe qui rend le verrou : la
  reprise n'a rien perdu.

- **`TaskStop` d'une tâche de fond Bash ne tue pas la boucle qu'elle a lancée** (STORY-1127) : une boucle « attendre le
  verrou puis passer » arrêtée par `TaskStop` a survécu, a attendu la fin de la vraie passe, puis a repris le verrou à la
  seconde où il a été rendu (14:43) pour rejouer toute la passe pendant que D attendait. Après tout `TaskStop` d'une boucle :
  `ps -ef | grep <script>`, puis `kill` du parent ET de l'enfant ; la trappe `EXIT` de la passe a bien rendu le verrou. Ne
  jamais lancer une boucle d'attente en tâche de fond : attendre par `timeout 175 … while [ -e verrou ]` au premier plan,
  puis lancer la passe seule (elle prend le verrou elle-même, atomiquement).
- **Les routes du catalogue exigent `emailVerified: true` dans le jeton** (`403 EMAIL_NOT_VERIFIED`) : une doublure JWKS de
  preuve doit le poser, comme `iss`, `aud`, `org`, `perms`.
- **L'émetteur de l'état publié ne compare que ce qu'il range** (`etats_emis`) : un champ neuf du fait qui doit republier
  se range et se compare ; `versionCode` ne l'est pas (D-1127-10). Un état émis avant la livraison est republié une fois.

- **Une pile de preuve à doublure d'auth cache la limite de débit d'auth** (STORY-1126) : sept stories de la GED prouvées
  contre une doublure sans limite ; la vraie pile a rendu 503 `DROITS_INDISPONIBLES` à la cinquième boîte (la GED relisait
  `GET /moi/droits` à chaque requête, et auth limite chaque ADRESSE, donc celle de la GED, à 100 par minute). Tout service qui
  lit les droits chez auth : un cache par jeton (ou membre, organisation, `dv`), et une recette sur la vraie pile.
- **Le recensement des routes de `document-service` (STORY-695) est une liste fermée** : une route neuve du cabinet non
  inscrite fait rougir `dossier-portee-collaborateur.e2e-spec` (la route de « f » y manquait, rouge sur `dev`). Relancer
  CETTE e2e après toute route neuve.
- **Le journal d'intégrité ne chaîne que les actes probants** (versement, scellé, documents émis, vérification, fermeture,
  export) : 10 entrées pour 40 boîtes ; une recette le prouve par ses actes, jamais par un nombre de gestes.
- **Un `Start-Process` détaché porte la passe, pas l'outil** : un `run_in_background` garde un délai ; une passe qui prend le
  verrou, lève la pile, `down -v` et rend le verrou dans un `finally` ne meurt pas avec la commande qui l'a lancée.
- **Un heredoc Bash avec des apostrophes typographiques a cassé, encore** (script de docs) : écrire ces scripts par l'outil.

- **Une preuve qui compare deux corps JSON par `JSON.stringify` rougit sur l'ordre des champs** (STORY-1125 : la liste du BFF
  rendait `cabinets` avant `tronque`, contenu identique) : comparer en JSON canonique (clés triées), et garder l'ordre de la
  source dans une projection qui se veut un relais.
- **Un tableau de promesses lancées d'un coup dans un test de refus** (`for (const p of [service().a(), service().b()])`)
  laisse une promesse rejetée sans attente quand une mutation fait passer une autre : jest meurt sans ligne `Tests:` et le
  script de mutations lit « SURVIT (?) ». Lancer chaque appel dans la boucle (`() => service().a()`).
- **Une mutation qui retire un rétrécissement (`pose.quotaOctets === null`) ne compile plus** : en écrire une variante typée
  (`as number`) pour la juger sur assertion.
- **La garde `sources-des-manifestes.spec` de `document-service` rougit sous Node 25 sur ce poste** (le manifeste du checkout
  est en CRLF, l'empreinte notée est celle du LF) : troisième rouge connue du poste, verte dans l'étage `verification`.
- **Le paramètre `OrgParamsDto` des installations du BFF accepte toute chaîne** (`/^[A-Za-z0-9_-]{1,64}$/`) : une route qui
  relaie vers un service qui exige un ObjectId doit poser le sien, sinon l'erreur revient de l'amont en `404`.

- **Un schéma Mongoose strict retire en silence un champ neuf d'un `$set`** (STORY-1124) : les doubles en mémoire étaient
  verts, la pile a rendu 6 KO (la copie désinscrite ni retirée ni gardée). Tout champ neuf d'une entité persistée ⇒
  le déclarer au schéma, et un test qui construit un document du modèle et relit le champ **sans le type inféré** (sinon
  la mutation ne rougit qu'au compilateur).
- **Une mutation sur un second jugement « sous le verrou » survit en mémoire** quand le premier jugement du service a déjà
  refusé (M6, M18) : tester le dépôt directement (`DepotPhysiqueMemoire.restituer` avec une sortie ouverte).
- **Un redémarrage du poste coupe la passe ET laisse le verrou** (STORY-1124, 09:25 → 09:39) : la pile était descendue
  (`down -v` fait), seul l'étage `verification` était en cours ; à la reprise, relire `passe.log` (ce qui est prouvé) et
  rendre le verrou d'abord ; un conteneur nommé reste `Exited (255)` : `docker rm` avant la passe suivante.
- **Prouver une réception « tout ou rien » sur la pile** : un validateur posé sur `ged_boites` (`collMod`, `libelle: { $ne:
  'REFUS-DE-LA-BASE' }`) fait échouer l'`insertMany` dans la transaction ; on compte réceptions et boîtes avant et après,
  puis on retire le validateur (`validationLevel: 'off'`).

- **Une sous-session coupée par la limite de l'API (429) garde le verrou ET sa pile** (STORY-1123 : 05:11 → 07:04, C attendait
  depuis 05:14). Jouer la passe de preuve en UN script qui finit par `down -v` (et le test Node 24 à la suite), lancé en
  arrière-plan ; ne rien laisser tourner entre deux appels.
- **`timeout` qui tue un script de mutations laisse le fichier MUTÉ et un jest orphelin** (STORY-1123, M14 : la mutation du
  curseur faisait boucler la spec) : `git checkout -- <fichier>`, puis `Stop-Process` des `node … jest` restés. Donner un
  `timeout` à chaque jest du script, pas au script entier.
- **Le contrôle d'intégrité ne lit pas `ged_versions.empreinte`** : il relit l'objet et le compare à la ligne du bordereau.
  Pour provoquer un écart sur une pile, remplacer l'objet dans MinIO (`mc pipe m/ged-pieces/<objetCle>`).
- **Un quota de 1 000 octets n'est pas dépassé par des PDF de 50 octets chiffrés** (82 octets pour quatre pièces) : la
  preuve d'un quota dépose une pièce plus grosse que le quota.
- **Un remplacement d'entrée qui doit garder un champ** (l'annonce d'une échéance) : `updateOne(filtre, [{ $replaceWith:
  { $mergeObjects: [{ $literal: doc }, { $cond: [...] }] } }], { upsert: true })` garde `_id`, fait l'upsert, et heurte
  l'index unique comme `replaceOne` (prouvé sur la pile, STORY-1123).
- **Un doublon d'`_id` DANS une transaction l'annule** (la suite échoue au commit) : un état « une fois par franchissement »
  se lit puis s'écrit dans la session (le conflit d'écriture est rejoué par la transaction), jamais par un upsert qui compte
  sur `E11000`.

- **Une pile de preuve trouve ce que les doubles en mémoire ne montrent pas : le rythme** (STORY-1122) : un délai
  croissant dès le dépôt retardait un texte lu de plusieurs minutes, et 1 500 pièces sans lecture revues à chaque
  balayage ralentissaient le tour (89 s au lieu de 16). Mesurer les temps sur la pile avant de figer une règle de file.
- **La limite de débit du service (100 requêtes par minute) coupe un script de preuve qui sonde** (STORY-1122 :
  `p.json` indéfini sur un `429`) : sonder toutes les 2 s et rejouer un `429` après `Retry-After`.
- **Un mot de quatre lettres se trouve par hasard dans des jetons base64 mis en minuscules** : pour prouver « aucun mot
  en clair » dans un index à jetons, chercher hors des tableaux de jetons et contrôler la forme de chaque jeton.
- **Deux contrôleurs qui s'importent l'un l'autre** (un DTO de réponse d'un côté, un DTO de requête de l'autre) chargent
  une classe avant sa définition (`extends undefined`) : sortir les DTO dans leur fichier (`recherche.dto.ts`).
- **Prettier du dépôt exige LF** et le checkout est en CRLF : linter avec `--rule '{"prettier/prettier": ["error",
  {"endOfLine": "auto"}]}'` et formater avec `prettier --end-of-line auto`.
- **Un script de mutation Python qui imprime « → » plante sous la console cp1252** : `PYTHONIOENCODING=utf-8`.

- **La garde de STORY-395 (`piece-conservation.spec`) lit TOUT `src/` pour `removeObject(`** (STORY-1121) : sous Node 25
  sur ce poste elle rougit déjà (chemins Windows), si bien que seul l'étage `verification` (Node 24) a vu l'adaptateur de
  `ged` la faire rougir. Toujours rejouer l'étage `verification` avant de pousser un retrait de stockage.
- **`GET …/ged/cabinet/pieces/{id}` est servie par `PhysiqueController`** (la vue enrichie de l'original), pas par
  `CabinetController` : une e2e qui ne monte pas `PhysiqueController` et `PhysiqueService` rend 404 (STORY-1121).
- **`jest -t "<un test>"` d'une e2e enchaînée saute les tests qui posent l'état** (le fonds, les pièces) : le test visé
  tombe sur des variables vides (404). Rejouer le fichier entier.
- **Une course de propositions consomme des numéros** (`DES-2026-00001 → 00005` pour une seule gagnante sur la pile) :
  la séquence a des trous, jamais de doublon ; un script de preuve ne présume pas du numéro.
- **`DepotIntegriteMongo.inscrire` rejoue la transaction sur `E11000`** (8 essais) : un acte qui doit refuser une course
  sur un index unique la juge d'abord dans la session (lecture des lignes en cours) et rend `false`, sinon il épuise les
  essais avant de lever (STORY-1121, `creerDestruction`).
- **Un heredoc Bash de ~80 lignes avec des apostrophes typographiques a encore cassé** (« unexpected EOF ») : écrire les
  scripts de docs avec l'outil d'écriture.

- **Une mutation sur une empreinte survit derrière AES-GCM, encore** (STORY-1120, M10 et M12, après M12 de 1119) : un
  test qui « altère » un objet en changeant un octet du chiffré prouve le refus du déchiffrement, jamais la comparaison
  d'empreinte. Remplacer l'objet par un **autre clair, bien chiffré** avec la clé du test (`chiffrer(autre, clé)`).
- **Un refus « avant » doublé d'un conditionnel « sous la transaction »** (STORY-1120, M15 → M17) : retirer l'un laisse
  l'autre refuser, la mutation survit. Prouver le premier par ce qu'il évite (aucun objet déposé, aucun numéro pris),
  le second en appelant le dépôt directement ; une garde vraiment redondante se dit équivalente (M18).
- **`/health` de la doublure ne suffit pas à ouvrir un fonds** : le read-model des dossiers clients arrive par
  `dossier.created` (quelques secondes après le dépôt du message) ; un script de preuve réessaie l'ouverture du fonds
  (`404 DOSSIER_INCONNU` d'abord). Messages de la preuve : `preuve1120/messages.sh` de la session (non versionné).
- **Un script de preuve qui compte « le premier EXPORT » du journal se trompe dès que deux exports tournent** (l'associé
  et l'archiviste en ont demandé un chacun) : chercher l'entrée par `details.export`.

- **Pile de preuve de `document-service` sans auth réel** (STORY-1119) : une doublure Node (JWKS RS256, `GET
  /api/v1/moi/droits` par `sub`, `/jeton` pour le script) suffit ; le dossier client se pose dans `dossiers_dossier`
  (mongosh) et l'état publié de `ged` (`EN_SERVICE`) part par `kafka-console-producer` sur `etat-publie.changed.reel` :
  la garde s'ouvre en quelques secondes. Compose et script : `preuve1119/` de la session (non versionnés).
- **Un `FormData` de Node sans type MIME** sur le fichier (`new Blob([octets])`) rend `400 FORMAT_NON_CONFORME` chez la
  GED : donner `{ type: 'application/pdf' }` ou `image/png`.
- **Une mutation sur une empreinte peut survivre derrière AES-GCM** (STORY-1119, M12) : un chiffré altéré ne se
  déchiffre plus, le refus vient du déchiffrement et le contrôle d'empreinte n'est jamais mordu. Le tester par un objet
  qui se déchiffre mais ne redonne pas l'empreinte gardée.
- **`eslint --fix` retire `as DepotCabinetMemoire` d'un `app.get(DepotCabinet)`**, puis TS2339 : écrire
  `app.get<DepotCabinet, DepotCabinetMemoire>(DepotCabinet)`.
- **`document-service` sous Node 25 sur ce poste : 2 suites rouges connues** (`ged.service.spec` « copies à l'octet de
  la plateforme », fichiers en CRLF ; `piece-conservation.spec`, chemins `\`) ; vertes dans l'étage `verification`
  (Node 24, archive en LF). Le lint du dépôt exige `--max-warnings 0` : un avertissement `no-unsafe-argument` rougit.

- **Une session coupée (ENOTFOUND) garde le verrou Docker** (correctif de STORY-1115) : le build tombé sur `npm ci`,
  le fichier du verrou est resté six heures sans aucune pile levée, alors que C et D attendaient. Prendre le verrou
  juste avant le `build`, jamais avant d'en avoir besoin. Une session qui reprend relit le verrou et `docker ps`, et rend
  le verrou sur-le-champ si rien ne tourne.
- **`409` d'un dépôt de référentiel = « ce couple est pris », pas « ce sont mes octets »** : comparer l'empreinte du
  registre avant d'accepter (la recette acceptait un paquet périmé depuis STORY-901).

- **Le garde des en-têtes du BFF lit aussi les commentaires** (correctif de STORY-917) : `cors.util.spec.ts` relève
  tout `@Headers('x')` et tout `headers['x']` des sources hors specs, commentaires compris. Un commentaire qui écrit
  `@Headers('…')` fait du « … » un en-tête lu, et le garde rougit. Dans un commentaire, écrire `@Headers(nom)`.
- **Un en-tête lu par un contrôleur du BFF s'annonce au CORS dans la même PR** (`If-Match` à AP-26, `Idempotency-Key`
  à AP-55) : les e2e et un `curl` restent verts, et seul le navigateur refuse. Le garde de `cors.util.spec.ts` le
  rappelle ; un en-tête de réponse que la console doit lire s'ajoute à `EN_TETES_DE_REPONSE_EXPOSES`.
- **`node script.js` qui finit par `process.exit` pendant la fermeture de serveurs HTTP plante sous Windows**
  (`Assertion failed: !(handle->flags & UV_HANDLE_CLOSING)`, sortie 127) après un résultat juste : lire le verdict
  imprimé, pas le code de sortie, ou attendre les `close()` avant de sortir.

- **Les e2e de `dossier-service` dépassent leurs délais sous charge** (correctif de STORY-1073) : jouées en parallèle
  avec un lint, 7 tests de 4 suites (axes, participations, démonstration, dossiers) ont rougi sans lien avec le code ;
  rejouées seules en `-i`, 271/271. Ne pas lancer les e2e à côté d'une autre suite lourde ; rejouer en `-i` avant
  d'accuser le diff.

- **Le relais de ports du poste coupe aussi des REQUÊTES, pas seulement des réponses** (STORY-1116, suite de
  D-1115-12) : une des cinq ouvertures parallèles n'a jamais atteint le BFF (quatre `POST` à son journal), un dépôt de
  pièce n'a jamais atteint kyc, une réponse 200 d'auth s'est perdue. Prouver par le journal du service visé (pino : la
  ligne `request completed` et sa durée) avant d'accuser un service ; rejouer la suite seule sur pile neuve.
- **Un heredoc NON quoté (`<<EOF`) exécute les accents graves** d'un texte Markdown : `npm run recette -- …` y est parti
  du dossier racine (sans effet, ENOENT). Écrire un corps de PR par l'outil d'écriture, ou `<<'EOF'`.
- **D fusionne `dossier` et `paiement` pendant une story de B** : relire `origin/dev` de chaque service juste avant la
  recette complète et reconstruire ce qui a bougé (1116 : `4352ac3`, `e2be149`). Un `npm ci` coupé (`ECONNRESET`) pendant
  `compose build` se relance : le cache garde ce qui est fait.
- **La limite de débit d'auth (accept-invitation 5/min, global 100/min par adresse) et du BFF (100/min)** borne une
  recette qui part d'une seule adresse : `avecPatience` (`src/cinq-essais.ts`) attend un `429` sans rien rejouer d'autre.

- **`read ECONNRESET` (« fetch failed ») entre le poste et la pile** (STORY-1115) : 17 au premier passage complet,
  attribués à la connexion réutilisée après le `keepAliveTimeout` de Nest (la recette envoie désormais
  `connection: close`, comme le script de preuve de 1113) ; d'autres au passage suivant, sur connexions neuves, pendant
  une panne réseau du poste. Un `POST` coupé n'est jamais rejoué : lire la `Cause` de jest avant de chercher un défaut
  dans le service.
- **La recette fait `up` sans `--build` pour ses services de suite** (dossier, balance, bilan, BFF…) : une image
  `grp-b-*` d'un autre jour sert sans un mot (STORY-1115 : le BFF de 14 h avant, sans `/admin/essais`, 404). Avant une
  recette, `docker compose … build` de **tous** les services depuis les archives.
- **PowerShell lit `-d` et `-v` comme `-Debug` et `-Verbose`** quand un script les reçoit par
  `ValueFromRemainingArguments` : `up -d` s'est attaché, `down -v` a laissé les volumes. Passer les arguments de compose
  en une chaîne. Et `down` n'enlève pas les services d'un profil non actif (`fiscal`) : nommer `--profile fiscal`.
- **Sur des volumes conservés, auth garde la clé de son premier démarrage** : la clé commune des deux espaces ne vaut
  que sur des volumes neufs (`down -v`).

- **Les doubles en mémoire des e2e de kyc n'annulent pas la transaction** (STORY-1103) : `withTransaction` y exécute
  la fonction, sans rollback. Un refus levé APRÈS une écriture y laisse l'écriture (la capture des corps l'a montré :
  le dossier sortait de revue sur un 409). En vrai MongoDB la transaction l'annule, mais un refus métier se vérifie
  **avant** d'écrire, comme la précondition d'ETag — c'est ce qu'a retenu le renvoi.
- **`process.exit()` juste après un `fetch` plante Node 25 sous Windows** (assertion libuv `UV_HANDLE_CLOSING`, code
  de sortie 127 au lieu de 0) : un script CLI qui parle HTTP pose `process.exitCode` et laisse la boucle se vider.
- **`git stash -u` puis `pop` ressort les fichiers neufs en CRLF** (`core.autocrlf=true`) : un script de
  remplacement qui cherche des `\n` ne trouve plus son ancre. Lire le fichier, ou détecter la fin de ligne.
- **Une mutation qui retire le seul usage d'un nom ne compile plus** (TS6133, variable ou import inutilisé ; `if
  (false)` : code inaccessible) : la suite « échoue » sans qu'aucune assertion ne morde. Muter en gardant l'usage
  (`… && Date.now() < 0`), et lire la ligne `Test suite failed to run` avant de compter une mutation tuée.
- **Le BFF publiait moins que ce qu'il relayait** : `reviewStatus` et `reviewedAt` d'une pièce traversaient depuis
  STORY-128 sans figurer dans l'OpenAPI, donc sans exister pour la console. Relire la classe projetée quand on ajoute un
  champ à côté.

- **Le fixture non typé de `test/bilan-export.e2e-spec.ts` a mordu une deuxième fois** (correctif de STORY-483) : son
  commentaire « angle mort connu » le dit depuis STORY-482 — `ProjectionService` y est mocké par un littéral, donc un
  champ que l'export lit en plus (`avertissements`) passe `tsc` et rend **500** à l'exécution. Tout champ neuf lu par
  l'export ⇒ l'ajouter à ce littéral, et lancer cette e2e (les e2e de projection ne la couvrent pas).
- **Un worktree de `bilan-service` sort ses 75 JSON en CRLF** : les référentiels refusent leur empreinte
  (`ReferentielIntegrityError`) et 64 tests rougissent sans rapport avec le code. Les supprimer puis
  `git -c core.autocrlf=false checkout -- <fichiers>` ; le `node_modules` se partage par une jonction
  (`New-Item -ItemType Junction`, depuis PowerShell : `mklink` par Git Bash refuse l'option).
- **Un test qui affirme « le snapshot n'est même pas lu »** (STORY-449, AC-3) gardait le défaut de STORY-065 en même
  temps que son intention (la liasse d'un brouillon est calculée) : il a été réécrit pour garder l'intention seule.
- **Changer le sens d'un champ du service, c'est relire tous ses lecteurs** : `consulter()` a trois appelants hors du
  contrôleur ; l'analyse et la consultation lisaient `version` comme « version servie » (correct par accident, tant
  que le défaut existait). Ils lisent désormais `origine` (D-065-3).

- **Une doublure « fidèle à l'octet » sans Docker** (STORY-1114) : les corps de l'amont se produisent par **son propre
  code** (ts-node sur le checkout d'auth à `origin/dev`, `transpileOnly`, son `tsconfig` : même émission des champs ;
  ses services avec des modèles Mongo doublés, son filtre d'erreurs sur les exceptions qu'ils lèvent), puis se
  versionnent en fixtures. Constaté ainsi, pas supposé : chez auth, un refus `{ message, code }` sort avec `error:
  "BAD_REQUEST"` / `"CONFLICT"` (nom de l'énumération, pas « Bad Request »), les précisions (`roles`) **à côté** du code,
  et un `requestId`. Script : `s1114/capturer-auth.js` de la session (non versionné).
- **Mutations sous Windows** (STORY-1114) : la marque d'un test rouge de jest (`×`) arrive mal décodée par un
  `subprocess` Python ; lire la ligne `Tests: N failed`, et « Test suite failed to run » pour une mutation qui ne
  compile pas. Une mutation qui élargit un garde (`!x && false`) peut casser le rétrécissement de type de TypeScript :
  l'écrire en `… || autre condition`.
- **`@typescript-eslint/unbound-method`** sur `Classe.prototype.methode` dans un test de métadonnées : lire la méthode
  par `Object.getOwnPropertyDescriptor(prototype, 'methode')?.value`.

- **L'enveloppe d'erreur du BFF (`AllExceptionsFilter`) ne garde que `code` et `details`** (STORY-1113) : tout autre
  champ d'une `HttpException` (`modules`, `refus`, `planId`, `champs`) est retiré sans bruit. Les e2e du BFF ne
  montent pas le filtre (il est posé par `CommonModule`, `APP_FILTER`) : ils voyaient les champs, la console jamais.
  Une précision de refus va dans `details` ; un e2e qui la vérifie monte `{ provide: APP_FILTER, useClass:
  AllExceptionsFilter }`. Le relais du moteur d'installation (917, 1080) en souffrait depuis le 17/11.
- **Deux espaces sur une pile** (STORY-1113) : un Kafka et un Redis par espace (un Kafka partagé ferait connaître au
  catalogue du réel l'organisation née dans l'essai, par `identity.org.created`), des bases distinctes, des secrets du
  moteur distincts, la même clé de signature pour que le jeton de l'opérateur vaille des deux côtés
  (`JWT_SIGNING_KEY_PEM`, `JWT_SIGNING_KID` : importée au premier démarrage sur base neuve). Surcouche de la preuve :
  `preuve1113/surcouche.yml` de la session (à reprendre pour STORY-1115). 12 conteneurs, tenus par la VM de 8 Go.
- ~~**Une organisation née par le moteur n'a aucun membre**~~ (servi par la suite de 1112 : le catalogue de l'essai
  invite le premier administrateur à l'ouverture, après la liste blanche). Une adresse hors liste blanche rend
  `INTERCEPTEE` (rien ne part) : la recette met d'abord le domaine du prospect en liste blanche.
- **PowerShell 5.1 écrit les journaux `*>` en UTF-16** (suite de 1112) : `grep` ne voit rien ; lire par
  `iconv -f UTF-16LE -t UTF-8`.
- **Un paramètre par défaut avale `undefined`** (suite de 1112, e2e d'auth) : `inviter(corps, jeton = JETON)` appelé
  avec `undefined` envoie le jeton ; un test « sans jeton » passe `null`.
- **Le script de mutations joue la commande dans le dossier du fichier muté** (suite de 1112) : une mutation du profil
  (`docker-compose.recette.yml`, à la racine du dépôt) jouée depuis la racine rend `0 total` ; jouer la garde depuis
  `paquets/recette-croisee`.
- **Mutation : retirer l'usage d'une constante ou d'un paramètre ne compile plus** (`noUnusedLocals`) : muter la
  condition (`… && Date.now() < 0`, `|| x.length > 0`), pas la ligne qui seule l'utilise ; et une mutation sur une
  étiquette (le nom d'un coupe-circuit) ne mesure rien : la choisir sur un comportement.

- **`enableImplicitConversion` du `ValidationPipe` du BFF fait d'une chaîne un booléen** (STORY-1112) : `"oui"` ou
  `"false"` deviennent `true` avant `@IsBoolean`. Un booléen d'un corps se garde tel quel par
  `@Transform(({ obj }) => obj.<champ>)` ; une mutation qui retire le `@Transform` laisse l'import inutile (TS6133) :
  muter la valeur (`Boolean(obj.<champ>)`), pas la ligne.
- **`eslint --fix` a retiré `statut as HttpStatus`** (STORY-1112), puis l'import est devenu inutile : relancer `tsc`
  après `--fix` (piège de 1084, une fois de plus).
- **L'ouverture d'un essai avec un jeu dure plusieurs secondes** (8,2 s sur la pile, naissance chez auth comprise,
  sans modules levés) : tout appelant de `POST /essais` doit avoir un délai long (le BFF : `UPSTREAM_ESSAI_TIMEOUT_MS`).
- **Garde des noms de schéma au BFF** : le document de l'`AppModule` du BFF a 34 chemins (au 24/11) ; le garde
  rougit sur une seconde classe de même nom (`EssaiDto ×2`). Reste à poser au catalogue et à auth s'ils publient des
  DTO par Swagger (le contrat de l'essai est écrit à la main, `contrat/*.json`).

- **Swagger ne garde qu'une classe par nom de schéma, sans rien dire** (correctif de STORY-1084) : deux DTO de même
  nom dans deux modules donnent un seul schéma, et toutes les références pointent la même forme ; `gen:api`, `tsc` et
  le build du front restent verts sur un type faux. L'avertissement « Duplicate DTO detected » ne se déclenche presque
  jamais. Bilan a désormais `src/openapi-schemas-uniques.invariant.spec.ts` (document de tout `AppModule`) ; le même
  garde manque sans doute ailleurs (BFF, catalogue, auth) : à poser par la prochaine story de B qui touche leur
  OpenAPI. Nommer un DTO par son module (`…DetteDto`, `…ConsolideDto`, `…MensuelleDto`).
- **`@nestjs/swagger` ferme ses `exports`** : `SchemaObjectFactory` se lit par son chemin
  (`join(dirname(require.resolve('@nestjs/swagger')), 'services', 'schema-object-factory')`).
- **Les DTO de bilan sont en CRLF dans le checkout, les fichiers écrits après le clonage en LF** : un script de
  remplacement doit convertir ses motifs à la fin de ligne du fichier, sinon il ne trouve rien (ou mélange les deux).

- **Une demande « après la fusion de X » peut être servable avant la fin de la story** (STORY-979) : le code de C a
  été fusionné entre le rituel et les docs. Relire le journal du demandeur et `origin/main` juste avant la PR de docs ;
  la copie se fait alors dans la même story, après un amendement du contrat annoncé avant sa fusion.
- **`npm run manifestes:copier` recopie TOUT `manifestes/`** et écrit dans `origine` le SHA du dossier source s'il est
  un dépôt git : la lancer depuis `_wt-b-stories` en HEAD sur `origin/main` (CRLF sans effet sur les valeurs : la
  copie faite depuis `git -c core.autocrlf=false archive` est identique hors `origine`), après `manifestes:garde` pour
  voir d'abord ce qui change.
- **Un manifeste amendé sans changer de version** (facturation 1.0.0, STORY-1065) n'atteint pas une base de catalogue
  déjà semée (le semis n'écrit pas une version publiée) : le dire au propriétaire du manifeste.
- **Recopier un manifeste « depuis un SHA donné »** (suite de 979) : mettre `_wt-b-stories` en HEAD détachée sur ce
  SHA avant `manifestes:copier` (la ligne `origine` le nomme), vérifier d'abord que `manifestes/` n'a pas bougé entre ce
  SHA et `origin/main` (`git diff --stat <sha> origin/main -- manifestes/`), puis rejouer la garde contre `main`.
  Remettre le worktree sur `origin/main` avant d'écrire les docs.
- **`main` peut porter un manifeste en avance sur son code** (troisième suite de 979 : `balance` 1.2.0 de STORY-1020,
  contrat annoncé, code en cours) : copier depuis le SHA nommé par la demande, pas depuis `main` ; la garde contre
  `main` rougit alors sur ce seul manifeste, à écrire dans la fiche. La copie entière entraîne aussi les manifestes
  montés entre la dernière copie et ce SHA (`balance` 1.1.0) : regarder « → B » des autres journaux avant de copier.

- **Une construction d'image peut tomber sur le téléchargement du binaire de Confluent** (19/11 : `npm ci` de
  `fiscal-service`, « Client network socket disconnected before secure TLS connection », `node-pre-gyp` puis
  compilation impossible) : c'est le réseau, pas le code ; relancer la construction (STORY-1080, le 24/11 : verte).
- **Le portefeuille de `dossier-service` (`GET /dossiers`) range ses lignes dans `lignes`** (`PortefeuilleResponseDto`),
  pas dans `items` : `liste(corps, 'lignes')` dans la recette (STORY-1080).
- **La route du contrat de l'état publié ne se relaie pas à la console** : elle est réservée aux membres de
  l'organisation et aux identités de service (`ORGANISATION_HORS_JETON`) ; la console lit
  `GET /api/v1/console/etat-publie/{org}` (`org:read`) par le BFF (STORY-1080).
- **Ajouter un contrôleur au document de `test/openapi-contract.e2e-spec.ts` du BFF fait voir ses DTO à l'invariant
  « aucun objet sans propriétés »** : `LancerInstallationRequestDto.referentiels` y tombait (corrigé par STORY-1080).
- **`delegation` (STORY-650/651) supposait que `DIST_ADMIN` lit le journal du paiement et rédige un modèle** : faux depuis
  STORY-960 (annexe B). Une recette qui lit une donnée métier du distributeur passe par un membre au rôle composé
  (STORY-1080). Une recette complète n'avait pas été rejouée depuis 929 (17/11) : chaque story qui touche auth ou les
  droits doit rejouer les suites qui s'en servent (`delegation`, `distributeur`, `abonnement`).
- **En fin de recette complète, la notification rend 429 (plafond par adresse) et Mailhog `ECONNRESET`** : la première
  s'attend (`retry-after`), le second se soigne par `docker desktop restart` avant la pile neuve (piège de 929).
- **`docker compose … down -v` de la recette a laissé les cinq volumes nommés `grp-b_*`** (24/11) : les lister après
  (`docker volume ls --filter name=grp-b`) et les retirer (`docker volume rm`) avant une pile « neuve ».

- **Le compose racine du poste pose `INGESTION_SOURCE_SYSTEMS` sur balance** (sans la comptabilité, ni
  `microfinance-service`) : il cache le défaut du service. Le profil de recette la retire par `KEY: !reset null`
  (Compose ≥ 2.24 ; vérifier par `docker compose … config`). Hors recette, une pile racine rejette encore une balance de
  la comptabilité `SOURCE_SYSTEM_INCONNU` (STORY-1093).
- **Une écriture de la comptabilité exige une vraie pièce chez `document-service`** : sans doublure, la déposer par
  `POST /api/v1/piece-extractions` (multipart : `type` `FACTURE`, `correlationId`, `pieceId`, `dossierId`, `file`), en
  réessayant le temps que `document-service` connaisse le dossier (STORY-1093).
- **Une surcouche fiscale chargée après le profil remplace l'`AUTH_AUDIENCE` de l'IdP** : toute audience ajoutée au
  profil doit l'être aussi dans `docker-compose.fiscal.yml` (une garde l'exige depuis 1093).
- **Coupure de l'API en pleine story** (19/11, 01:10 → 01:30) : les tâches de fond (construction d'images) sont
  perdues pour la session, mais la construction elle-même a fini (journal `code 0`) ; relire le journal avant de
  relancer.

- **Un `@Body()` typé est validé AVANT le handler** (STORY-1082) : un refus d'identité ou d'espace jugé dans le handler
  rend 400 sur un corps malformé au lieu de 403. Le juger dans une garde de classe (`@UseGuards`), qui passe avant les
  pipes.
- **L'invariant de STORY-363 (dossier-service) lit le TEXTE des contrôleurs** : un commentaire qui cite
  `@RequiresDossierAccess()` fait échouer l'exclusion d'un contrôleur du moteur. Le nommer sans `@…()`.
- **Pré-projeter dans la session d'un lot ne sert à rien** (STORY-1082) : `resoudreExerciceId` et la résolution du
  référentiel de balance lisent HORS session. Écrire la pré-projection hors transaction, en `$setOnInsert`
  (l'événement, en `$set`, reste maître).
- **`fetch` de Node 25 vers un port Docker publié : `ECONNRESET` sur une connexion keep-alive réutilisée** après une
  série de `/health` (curl passe). Rejouer l'appel une ou deux fois dans le script de preuve.
- **Une mutation `x && false` ne compile pas** (TS2367/TS2872, rétrécissement) : écrire `x && Date.now() < 0`.
- **`buildkit` « frontend grpc server closed unexpectedly »** pendant une construction lancée sous charge (jest en
  parallèle) : relancer la construction, elle passe.

- ~~**Le moteur présente un jeton STATIQUE limité à une organisation**~~ (STORY-975, D-975-11) — **soldé par
  STORY-978** : le catalogue demande lui-même un jeton par organisation. Sur une pile, lui donner
  `NAISSANCE_AUTH_URL` et `MOTEUR_JETON_SERVICE` (la valeur d'auth) ; **ne plus poser `INSTALLATION_JETON_SERVICE`** : le
  catalogue refuse de démarrer.
- **Catalogue sous Node 25 : la e2e complète a 5 suites rouges sur `origin/dev`** (STORY-978, témoin par `git stash`) :
  `health` (`RedisHealthIndicator` absent du module de test), `catalog`, `packs`, `projects`, `entitlements`
  (`PublicationDesManifestes` absent, et une base) — 172 tests rouges à l'identique. Compter avant de conclure.
- **Mutation d'un décorateur de class-validator** (STORY-978) : `@IsEmpty({ groups: [...] })` s'exécute quand même
  (aucun groupe demandé à la validation) : mutation équivalente. Muter en retirant le décorateur ET son import (sinon
  TS6133, « 0 total »).
- **Une mutation qui vide un corps de méthode laisse un paramètre inutilisé** (STORY-978) : ne compile pas. Écrire
  `if (Date.now() < 0) …` à la place.
- **Un témoin semé à la main dans une base partagée du socle heurte les index uniques** (STORY-975) :
  `balances_publiees.un_fait_par_publication` sur `eventId: null`. Lire `collection.indexes()` et donner une valeur
  propre à chaque clé d'un index unique.
- **`cloture.socle-spec` (course D-970-10, une clôture au milieu de dix lettrages) a rougi une fois (409) pendant une
  construction d'image** (STORY-975) : verte seule, et au second passage complet. À relancer seule avant de conclure.
- **Surcouche compose : un `context` relatif se lit depuis le dossier du PREMIER fichier** (le compose racine), pas
  depuis la surcouche : écrire des chemins absolus.
- **Une commande Bash au premier plan de plus de 180 s part en arrière-plan** : pour attendre (verrou, `docker wait`,
  mutations) sans rendre la main, des attentes bornées `timeout 170 …` répétées, ou un seul moniteur ré-armé.

- **Paiement sur une pile de preuve : `/health` rend 503 sans les deux URL du paiement instantané** (STORY-976) :
  `API_BUSINESS` est déclaré et `FOURNISSEUR_NON_CONFIGURE` tant que `PI_SPI_API_BASE_URL` et `PI_SPI_TOKEN_URL`
  manquent ; tout le reste est `up`. La pile de `scripts/recette/976/` pose le simulateur public : 200.
- **Attendre qu'un consommateur ait traité un fait** : lire l'offset commité du groupe
  (`kafka-consumer-groups --describe`, courant = fin du journal), pas une durée ; l'offset n'avance qu'après le
  traitement (STORY-976).
- **Mutation qui accepte un autre type** (`typeof x !== 'number' && typeof x !== 'string'`) : le rétrécissement de
  `x` est perdu plus bas, elle ne compile pas. Muter aussi l'usage (`x as number`) dans la même mutation (STORY-976).
- **La sous-session de story ne rend pas la main pour attendre le verrou** (STORY-976) : un rapport « inachevé » a été
  rendu pendant l'attente de D, et la session de groupe a dû relancer. Attendre par moniteur borné, re-armé, sans
  rapport intermédiaire.

- **`grep -c $'\r$'` sous Git Bash rend 0 sur un fichier en CRLF** (STORY-1081 : dossier-service et BFF sont bien en
  CRLF dans le checkout, `core.autocrlf=true`) : compter les fins de ligne par Python (`data.count(b'\r\n')`). L'outil
  d'édition garde le CRLF ; un script de remplacement doit lire en binaire, normaliser en LF, vérifier le compte
  attendu de chaque motif, puis réécrire dans la fin de ligne d'origine.
- **dossier-service sous Node 25 : 7 suites rouges sur `origin/dev`** (6 binding de Confluent, dont le câblage du
  module racine ; `registre-pays.coherence`, qui lit les dépôts voisins) ; **9 si le paquet fiscal embarqué
  (`src/modules/portefeuille/echeance/assets/paquet-fiscal-togo-2026.json`) est sorti en CRLF** (empreinte fausse) :
  le supprimer puis `git -c core.autocrlf=false checkout -- src/modules/portefeuille/echeance/assets/`.
- **Le double Mongo de `dossiers.e2e-spec.ts` ne connaissait l'index du NIF qu'à la création** : 1081 l'a étendu à
  `findOneAndUpdate` (le dossier modifié exclu). Tout test d'écriture du NIF par la modification passe par lui.
- **Le filtre d'exceptions du BFF ajoute `requestId` à chaque corps d'erreur** : un test « au champ près » l'extrait
  avant le `toEqual`.
- **Pousser en force une branche de story est refusé par le poste** (classifieur du mode automatique, 18/11), même
  avant toute PR : relire le message de commit (chiffres des preuves) **avant** le premier `git push`. Un écart se dit
  dans la PR et la fiche.

- **`eslint --fix` retire une assertion `as T` qu'il juge inutile, et le type se resserre** (STORY-1084) : un
  `{ ...partiel, x: 0 } as Hypotheses` est devenu `{ ...partiel, x: 0 }`, puis TS2345. Écrire la variable avec son
  type (`const sans: Hypotheses = { ...h }; delete sans.champFacultatif;`) plutôt qu'une assertion.
- **`analyse.agnosticisme.spec.ts` rougit sous Windows** (STORY-1084, préexistant, dossier non touché) : il compare
  des chemins relatifs à `/` et le poste rend `dto\…`. À compter parmi les rouges connues de la suite complète de bilan
  sous Node 25 (15 suites ce jour : 13 binding, `dossier-scope.invariant`, `analyse.agnosticisme`).
- **Mutations de bilan : 28 en ~45 min** (une suite ciblée `-i` par mutation, ts-jest à froid ≈ 1,5 min) : les lancer
  en tâche de fond, et rien d'autre dans le dépôt pendant ce temps (les fichiers sont mutés en place).
- **Une coupure réseau (ENOTFOUND) a interrompu la session** pendant les mutations (18/11) : le script de mutations
  restaure chaque fichier dans un `finally` ; vérifier après reprise que `git diff --stat` est celui d'avant.

- **bilan-service, checkout du poste en retard** (STORY-1083) : `dev` local à `3f8e235`, 13 commits derrière
  `origin/dev`, `node_modules` du 15/11 (`ajv` 6, `kafkajs`) : partir d'`origin/dev` et `npm ci --ignore-scripts`.
- **bilan sous Node 25 : 16 suites rouges sur `origin/dev`** (binding de Confluent ; `dossier-scope.invariant`
  « segment `:dossierId` » qui cherche `\n` dans un décorateur sorti en CRLF). Témoin : `git worktree add --detach`
  d'`origin/dev` + jonction `mklink /J` vers `node_modules` ; **retirer la jonction par `rmdir` AVANT
  `git worktree remove`** (sinon la suppression récursive peut traverser la jonction). `export.service` et
  `homogeneisation.regles` rougissent sous la charge (délais) : les relancer seules.
- **`eslint --fix` retire les assertions de type qu'il juge inutiles** (`x as unknown as T` sur un double) puis
  signale l'import de type devenu inutile : relancer le lint après `--fix`.
- **Une mutation qui rend un symbole inutilisé ou un type plus étroit ne compile pas** (TS6133, TS2367, TS2345) :
  la réécrire (`ligne ?? { … }`, `MODULE.replace(…)`, `&& x.length < 0`). Le script de mutations le dit (« NE COMPILE
  PAS ») au lieu de la compter.
- **Python sous Windows : `print` d'une flèche « → » plante en cp1252** : `PYTHONIOENCODING=utf-8`.
- **L'invariant du plan d'effacement C13 de bilan** (928) rougit pour toute collection neuve à champ d'organisation :
  l'ajouter au plan (`plan-d-effacement.ts`) avec le bon champ ; `dossier-scope.invariant` compte les contrôleurs
  (29 / 25 nichés depuis 1083).

- **Auth : une mutation qui retire un code du catalogue ne compile plus dans les tests qui le nomment** (STORY-977) :
  `DroitDeTenant` et `TENANT_PERMISSION_LIBELLES` sont typés par le catalogue (TS2367 sur `d !== '<code>'`, TS7053
  sur l'index du libellé). Elle rougit aussi sur des assertions (résolution, catalogue de composition), mais par deux
  suites en « failed to run » : lire la ligne `Test Suites`, et compter la mutation pour ses assertions seulement.

- **Une donnée validée au chargement fait d'une mutation un échec de chargement** (STORY-973) : changer la règle des
  plans de journaux (`FORMES_DE_PLAN`) rend le plan livré invalide, et toute la suite tombe en « Test suite failed to
  run » au lieu de rougir sur une assertion. Muter la règle par ses refus (message, nature étrangère admise) ou la
  donnée par un champ que les tests lisent (version, code, libellé).
- **Quatre suites de la comptabilité sont rouges sous Node 25 sur `origin/dev`** (STORY-973) : `auth/gardes.spec` et
  `acces/etat-publie.spec` (binding de Confluent), `series-des-journaux.spec` et `module.manifest.spec` (« la copie EST
  la source » : comparées aux checkouts locaux de `prospera-plateforme` et `prospera-stories`, qui ne sont pas à
  l'étiquette). Témoin par `git stash` avant de conclure ; elles passent dans l'étage `verification` (Node 24, sans les
  checkouts).

- **Sous Node 25, le câblage du module racine rougit sans rien dire du câblage** (STORY-974) :
  `app-cablage.invariant.spec.ts` et les suites `src/kafka/*` tombent sur « Could not locate the bindings file »
  (binding natif de Confluent, absent sous Node 25). Sans Docker, les jouer avec une configuration jest qui double le
  module : `moduleNameMapper: { '^@confluentinc/kafka-javascript$': '<stub>.js' }` (le stub exporte
  `KafkaJS.Kafka`, une classe vide) et `rootDir` absolu ; `preview: true` n'instancie aucun fournisseur. Vérifier qu'il
  mord : retirer un import du module neuf ⇒ `Nest can't resolve dependencies`.
- **Une mutation qui laisse un import ou une variable inutilisés ne compile pas** (STORY-974) : ts-jest rend
  « 0 total » et le script la compte « survivante ». La réécrire pour qu'elle compile (`&& false`, `Date.now() < 0 ?
  … : undefined`, retirer aussi l'import).
- **Un heredoc de plus d'environ 200 lignes casse le shell** (« unexpected EOF ») avant même d'écrire : écrire le
  script (et le texte qu'il insère) avec l'outil d'écriture.
- **Une suite qui compare des `bigint` en jest parallèle tombe sans le dire** (STORY-970, comme 966) : le script de
  mutations a compté neuf fausses survivantes (« 24 passed, 24 total » au lieu de 44 : la suite mutée n'était plus
  comptée). Jouer les mutations en `-i`, et comparer le TOTAL des tests à celui de la suite saine.
- **Mutations du socle : sur une COPIE de l'archive**, jamais dans le dépôt (STORY-970). Copier l'export `git archive`,
  muter la copie, construire l'image de vérification (le `npm ci` reste en cache : quelques secondes), jouer la suite ;
  le dépôt reste libre pour les mutations unitaires qui tournent en même temps.
- **Une course qui ne s'entrelace pas ne prouve rien** (STORY-970) : dix lettrages lancés d'un coup avec une clôture
  passaient tous avant elle (la clôture, rejouée sur la tête de la chaîne, attend qu'ils aient fini : 10 / 0). Étalés
  de 60 ms, 1 passe avant le sceau et 9 sont refusés. Écrire dans le test (`console.log`) combien de chaque côté.
- **dossier-service : un seul exercice OUVERT par dossier (Q8)** : la clôture comptable de N vient après le `clore`
  de N et l'ouverture de N+1 chez lui ; un test qui veut prouver le sceau seul pose N OUVERT chez la doublure
  (« rouvert par le TENANT_ADMIN »), sinon le refus vient de dossier-service (`details.statut: CLOS`).
- **`DELETE …/ecritures/{id}` rend 204**, pas 200 (STORY-964).
- **Un script Python lancé en tâche de fond écrit sa sortie par blocs** : le journal reste vide jusqu'à la fin. `-u`.

- **Un `open(p, 'w')` de Python sous Windows écrit des CRLF** (STORY-969) : un fichier LF réécrit ainsi change toutes
  ses fins de ligne (`git diff --stat` le montre). Toujours `open(p, 'w', encoding='utf-8', newline='')`. Le worktree
  `_wt-b-stories` est en `core.autocrlf=true` : ses fichiers sont en CRLF sur le disque ; une édition par script garde
  le CRLF (le commit le normalise).
- **Une erreur de type dans un module importé par `await import()` dans un `beforeAll` fait rougir TOUS les tests
  sans aucun message** (STORY-969) : une mutation qui ne compile pas (`TS6133`, `TS2339`) passe pour « rouge (26) ».
  Le script de mutations du socle lance d'abord `tsc --noEmit`.
- **Les suites du socle partagent une base** (STORY-969) : un `countDocuments({ journal: 'OD' })` sans filtre compte
  les écritures des autres suites (1 attendu, 12 lus). Filtrer par organisation ou exercice.
- **`subprocess.run(['bash', …])` lance le bash de WSL** sous Windows, pas Git Bash : nommer le chemin complet de
  Git Bash (`C:/Program Files/Git/usr/bin/bash.exe`). Un heredoc qui contient `\u` casse un script Python : l'écrire
  avec l'outil d'écriture.
- **La normalisation d'une référence ne retire que les espaces** : `fa-001` = `FA-001`, mais `fa 001` = `FA001` ≠
  `FA-001` (STORY-969, le jeu de la preuve l'a appris).

- **Une promesse rejetée qu'on n'attend pas encore fait tomber jest sous Node 25** (STORY-972) : un test qui crée trois
  appels d'un coup (`for (const p of [a(), b(), c()]) await refus(p)`) laisse un rejet sans gestionnaire pendant
  l'attente du premier ; le processus sort (« Node.js v25 », pas de ligne `Tests:`) et le script de mutations compte
  la mutation comme survivante. Lancer chaque appel à son tour (`for (const appel of [() => a(), …])`).
- **L'étage `verification` ne copie que ce qu'il nomme** (STORY-972) : un spec qui lit un fichier racine neuf
  (`.env.essai.example`) passe sur le poste et rougit dans l'image. L'ajouter au `COPY` de l'étage, et au
  `.dockerignore`/`.gitignore` s'ils excluent `.env.*` (ils l'excluaient : le fichier n'était même pas suivi).
- **Une base neuve du catalogue n'a aucun référentiel** (STORY-972) : un module normatif (la comptabilité) refuse son
  PUT (`REFERENTIEL_REQUIRED`, puis 422 « référentiel inexistant ») tant que l'opérateur n'a pas enregistré une version
  (`POST /catalog/admin/referentiels`, `checksum: "sha256:<64 hexa>"`).
- **`kafka-console-consumer` lancé par `subprocess(shell=True)` sous Windows** : `cmd.exe` garde les guillemets de
  `key.separator="|"` ; lire avec le séparateur par défaut (tabulation).

- **Jest résout `./x` vers `x.json` avant `x.ts`** (`moduleFileExtensions: js, json, ts`) : un fichier de données
  nommé comme un module TS du même dossier (`comptes-collectifs.json` à côté de `comptes-collectifs.ts`) remplace le
  module sous jest (« … is not a function »), alors que `tsc` et Nest le lisent bien. Nommer les données autrement
  (`collectifs-declares.json`) (STORY-968).
- **Le contrôleur des écritures recopie les lignes champ par champ** : un champ ajouté au DTO (`tiersId`,
  `echeance`) disparaît sans erreur s'il n'est pas recopié aussi. Les tests unitaires du service ne le voient pas ;
  seul `test:socle` (HTTP réel) l'a vu (STORY-968).
- **Mutations sous ts-jest** : un `return;` posé avant un `throw` rougit par compilation (TS7027,
  `allowUnreachableCode` à faux) ; `if (objet) return` rétrécit l'objet en `never` pour la suite. Muter par une
  condition qui ne rétrécit rien (`if (ligne > 0) return;`) ; un paramètre devenu inutile rougit aussi (`delai * 0`)
  (STORY-968).
- **Une ligne de collectif sans tiers est refusée depuis 968** : toute suite, script de preuve ou jeu qui saisit sur
  401, 409, 411, 416, 419, 421, 422 (SN, SMT) doit d'abord créer un tiers (`POST /dossiers/{d}/tiers`, droit
  `comptabilite:tiers:administrer`) et le citer. Le socle a `poserLesTiers` et `avecTiers` (`test/socle/outils.ts`).

- **Le hub de balance juge le dossier sur son read-model** (STORY-967) : une balance publiée deux secondes après la
  création du dossier a été rejetée `DOSSIER_INCONNU` par le vrai balance-service (fait `dossier.*` pas encore
  projeté). La comptabilité l'a dit (`REJETEE`) et la republication a pris la version suivante. Une preuve sur pile
  attend que `balance_service.dossiers_dossier` connaisse le dossier avant de publier.
- **`mongosh` lu par l'entrée standard préfixe sa sortie de l'invite** (`rs0 [direct: primary] base> […]`) : un
  script de preuve qui ne garde que les lignes commençant par `[` ou `{` ne lit rien. Couper avant `> `.
- **La porte HTTP de balance-service** (`GET …/balances`) rend 403 `BALANCE_NOT_ENTITLED` même quand le droit
  `balance` ACTIVE est posé sur `entitlement.changed` : elle lit son droit ailleurs que le read-model de l'ingestion.
  Pour prouver une ingestion, lire `balance_service.balances` et `balance_ingestions` (STORY-967).
- **Une mutation qui retire une condition de filtre peut retomber dans la branche suivante** (STORY-967 : un topic
  non filtré retombait dans la lecture de `balance.created`, et un rejet sur un autre topic restait ignoré). Le test
  qui la tue envoie un message bien formé pour la branche où l'on retombe.
- **Une transaction perdante échoue à l'index unique AVANT l'écriture de l'outbox** (STORY-967) : « aucun fait laissé
  par une perdante » ne prouve pas que l'outbox est dans la transaction. Seule une panne injectée après elle le
  prouverait (mutation survivante nommée dans la fiche).

- **Preuve de la comptabilité en réel, par dossier-service** (STORY-971) : (1) dossier-service exige le KYC approuvé
  de l'organisation (`KYC_NOT_APPROVED`) : sans kyc-service, poser `kyc.status.changed` (`orgId`, `status:
  APPROVED`, `occurredAt`, `eventId`, `schemaVersion: 1`) sur le fil ; (2) une SARL exige un dirigeant
  (`DIRIGEANT_REQUIS`) ; (3) ouvrir l'exercice AVANT de décider les axes (`AUCUN_EXERCICE_OUVERT`), sinon la
  comptabilité rend 409 `REFERENTIEL_NON_DECIDE` ; (4) le module `comptabilite` n'est pas au catalogue : poser
  l'état publié `EN_SERVICE` sur `etat-publie.changed.reel` (clé = organisation). Détail :
  `stories/STORY-971.md`, § Preuves.
- **Le dirigeant ne s'attribue pas un rôle plus large que le sien** (`TENANT_ROLE_AUTO_ESCALADE`), et l'opérateur
  n'attribue pas `DIST_DG` (`VALIDATION_DE_REPRISE_RESERVEE_AU_DG`) : pour un jeton `DIST_DG`, le fondateur invite un
  membre et le lui attribue (STORY-971).
- **La connexion est limitée en débit** (429 `ThrottlerException`) : un script de preuve qui ouvre plus de cinq ou
  six sessions par minute doit attendre et rejouer. Une surcharge vide (`ajouts: [], retraits: []`) rend 400 : on ne
  « remet pas à zéro » une surcharge par un `PUT` vide (STORY-971).
- **Le heredoc a encore mangé un antislash** (`\n` d'un script Python de preuve, devenu une vraie fin de ligne,
  STORY-971) : écrire `chr(10)`, ou passer par l'outil d'écriture ou d'édition.

- **Jest à plusieurs workers ne sait pas sérialiser un `BigInt`** (STORY-966). Un `expect(...).toEqual` qui échoue
  sur des `bigint` fait tomber TOUTE la suite (« Do not know how to serialize a BigInt », `messageParent`) : la sortie
  n'a plus de ligne `Tests: … failed`, et un script de mutations compte la mutation comme survivante. Cinq fausses
  survivantes à 966. Jouer les mutations d'une suite à `bigint` en `--runInBand` (`-i`).
- **`sed` remplace `\n` par une vraie fin de ligne** dans un script de mutations, et casse la chaîne Python (STORY-966,
  comme le heredoc de 963). Corriger un script par un autre script écrit avec l'outil d'écriture, avec une constante
  `NL`.
- **Un `$sum` MongoDB de doubles perd l'unité au-delà de 2^53** : sommer des montants par `{ $toDecimal: { $toLong:
  champ } }` (exact), puis lire le `Decimal128` en `bigint` par son écriture décimale (STORY-966). Un `$toDecimal`
  appliqué directement à un double rend des zéros de fraction (« 1.00000000000000 ») : passer par `$toLong` d'abord.
- **Lecture cohérente de plusieurs requêtes** : `connexion.startSession({ snapshot: true })` (MongoDB ≥ 5.0, jeu de
  répliques), puis `.session(s)` sur chaque `find`, `distinct`, `countDocuments` et `aggregate`. Pas de transaction.
  La course de 966 (20 validations, 30 lectures) rougit sans l'instantané (STORY-966, mutation S9).

- **Un `afterAll` qui lève laisse la connexion MongoDB ouverte, et jest ne rend jamais la main** (STORY-965) : la
  conformité a tourné plus d'une heure, sans sortie (le `grep` de la commande retenait tout). La cause : un
  `deleteMany` sur `encaissements`, collection en ajout seul (`EcritureAppendOnlyInterdite`). Ne nettoyer que les
  collections modifiables ; lancer la conformité avec `timeout 280 … --forceExit`, sans filtrer la sortie avant la fin.
- **Karapace 6.2 accepte qu'une valeur sorte d'une énumération** (BACKWARD) : le registre ne garde pas ce cas, un
  test unitaire qui compare les énumérations du schéma à celles du code le fait (STORY-965).
- **Paiement : une `cause` ou un nom neuf ne doit pas reprendre un code d'acte** (`ENCAISSEMENT_DECLARE`,
  `_VALIDE`, `_ANNULE`) : la garde de la séparation des pouvoirs les réserve à un seul fichier (STORY-965).
- **Paiement : ajouter une dépendance à `AffecterLEncaissement` fait rougir son compte de dépendances**, et la forme
  `publier: (p) => faitsDAnnulation(p)` est lue par la garde STORY-275 : les ajuster en le disant (STORY-965).
- **Script Python qui remplace en masse dans les fichiers modifiés** : il touche aussi les occurrences
  PRÉEXISTANTES des specs (des codes d'acte renommés à tort). Restreindre aux fichiers neufs, ou comparer au blob
  `HEAD` avant d'écrire (STORY-965).
- **`node scripts/…mjs` sous Node 25 sur Windows** finit parfois par `Assertion failed: !(handle->flags &
  UV_HANDLE_CLOSING)` après un `fetch` : le travail est fait, mais le code de sortie ne vaut rien. Rejouer le
  script sous Node 24 (image `verification`) pour la preuve (STORY-965).
- **La recette `recette-uj1` réécrit `docs/recette-uj1-mesures.md`** quand on joue les e2e : `git checkout --` du
  fichier avant de commiter (STORY-965).

- **Une boucle d'attente du verrou Docker lancée en arrière-plan survit au délai de l'outil** (STORY-964). Une boucle
  `until ( set -o noclobber; … ) ; do sleep 15; done` lancée par `run_in_background` avec un délai de 10 min a continué
  après ce délai et a pris le verrou une heure plus tard, alors qu'une seconde boucle (un moniteur) tournait aussi.
  Ne lancer qu'UNE boucle d'attente, de préférence comme moniteur (tué à son expiration), et **arrêter toute boucle
  avant de rendre le verrou** : sinon elle le reprend dès que le fichier disparaît.
- **Une mutation `cond && false` rougit par compilation quand `cond` rétrécit un type utilisé dans le bloc**
  (`if (e.contrePasse && false)` puis `e.contrePasse.numero` : TS2339 sur `never`) ou laisse une variable sans usage
  (`noUnusedLocals`). Muter avec une condition fausse qui garde le type et l'usage (`&& e.dateEcriture === '§'`,
  `|| (x !== y && rang < 0)`), ou annuler l'effet (`lignesInverses(l).map(inverser)`) (STORY-964, quatre mutations).
- **Un index unique non partiel sur un champ devenu facultatif** fait collisionner les documents qui ne l'ont pas
  (`null` en double). Le rendre partiel (`partialFilterExpression: { champ: { $exists: true } }`) impose un nom neuf :
  Mongoose ne remplace pas un index de même nom aux options différentes (STORY-964, `_v2`).
- **`consigner` exige désormais une transaction** (STORY-964) : une suite ou un code qui consigne sans session lève
  `PisteHorsTransaction`.

- **Paiement : une écriture d'argent neuve doit entrer dans l'inventaire FERMÉ** de `piste-opposable.invariant.spec.ts`
  (`ECRITURES_DARGENT`) : tout fichier qui appelle `this.ecriture.executer` y est listé par son nom (STORY-963).
- **Paiement : `EcritureDArgent` ne reprend rien, et c'est voulu** ; un cas d'usage idempotent par sa clef peut
  reprendre `ECRITURE_CONCURRENTE` lui-même, aussitôt et en nombre borné (AD-12 interdit la minuterie). Mesuré sur
  `rs-paiement` : 20 ouvertures concurrentes de la même clef, trois essais suffisent, aucun 409 ne sort (STORY-963).
- **Paiement : un rejeu qui passe par `EcritureDArgent` consigne une trace même quand rien ne naît** (la trace est
  obligatoire). Pour qu'un rejeu n'écrive rien, lever une erreur sentinelle dans `ecrire` quand l'upsert n'a rien
  inséré : la transaction est abandonnée, on rend la Créance existante (`RejeuSansEffet`, STORY-963).
- **La clef primaire d'une créance est insensible à la casse** (`normaliserReferenceExterne` met en majuscules) :
  deux identifiants qui ne diffèrent que par la casse visent la même clef. Comparer l'identifiant relu à la lettre
  (STORY-963, `CREANCE_SOURCE_EN_CONFLIT`).
- **Script de mutations : ne jamais écrire `\n` dans une chaîne Python par un heredoc qui l'injecte dans un autre
  script** ; la chaîne se casse en vraie fin de ligne. Écrire le script avec l'outil d'écriture et bâtir les motifs
  multilignes avec une constante `NL` (STORY-963).

- **Une variable d'environnement requise de plus fait tomber TOUTE la suite `test:socle`** (STORY-962). `AppModule`
  valide l'environnement à son import ; les suites jouent `--runInBand` et chacune pose son environnement dans son
  `beforeAll`. Une suite qui ne pose pas la variable neuve fait sortir le processus (`process.exit called with "1"`),
  et les suites suivantes ne se jouent pas. Quand on ajoute une variable requise, la poser dans **chaque** suite du
  socle (`test/socle/*.socle-spec.ts`), même avec une adresse factice.
- **Docker Desktop s'est arrêté pendant la story** (17/11, poste B/D) : la session de groupe l'a relancé. Avant de
  lever une pile, vérifier que `docker ps` répond.

- **`series-v1` ne garantit pas l'absence de TROU** (STORY-961) : elle rend des numéros consécutifs et jamais
  réémis, mais un numéro émis par un acte qui échoue ensuite reste consommé. Pour un journal légal, passer la session
  de l'acte au dépôt (`depotMongo(collection, { session })`) : l'incrément est alors annulé avec l'acte, et
  `withTransaction` rejoue la transaction perdante d'une course (erreur transitoire). Prouvé à 50 actes concurrents,
  dont 10 abandonnés : 1 → 40 ; sans la session, la suite rougit.
- **Amorcer les séries avant la première pièce** (STORY-961) : deux premières émissions concurrentes dans une
  transaction se disputeraient l'upsert du document de la série. La comptabilité les amorce à 0 quand elle arrête le
  plan (`Series.amorcer(serie, 0)`).
- **Mutation qui ôte un garde de type** (`!chaines(x)` → `!chaines([])`) : `x` n'est plus rétréci, et la mutation
  rougit par compilation. La réécrire en gardant le rétrécissement (`!chaines(x) && !Array.isArray(x)`).

- **Deux familles de droits de tenant depuis STORY-960** : le jeton (`perms[]`) ne porte que les 24 codes de
  `TenantPermission` ; tout droit neuf est hors du jeton, servi par `/moi/droits` dans `droitsHorsJeton`. Une garde
  qui ne lit que `droits` (comptabilité, D-959-4) ne verra jamais un droit neuf : lire `droits ∪ droitsHorsJeton`.
  Même chose pour les droits neufs de `paiement` (`paiement:creance:consulter`, `:credit-tiers:imputer`, B-963/965).
- **L'inscription publique exige `vertical` et refuse `distributeur`** (`VERTICAL_FERME_A_L_INSCRIPTION`) : pour une
  preuve, s'inscrire `cabinet`, puis `PATCH /api/v1/admin/organizations/{id}/vertical` par l'opérateur. Les jetons de
  vérification et d'invitation se lisent dans les tâches BullMQ (`bull:auth-notification:*`, champ `data`) de Redis.
- **Cinq suites e2e d'auth ne compilaient plus depuis STORY-942** (`TenantRolesService` absent du module de test) :
  réparées par 960. `health.e2e` exige une vraie pile ; `auth-register.e2e` rend 500 sur `dev` aussi (à reprendre).
- **Un heredoc de plus de 90 lignes avec des apostrophes typographiques a échoué** (« unexpected EOF ») : écrire les
  scripts avec l'outil d'écriture, toujours.

- **Une mutation qui casse un rétrécissement de type rougit par compilation** (STORY-959). Exemples :
  `if (deja && false) return f(deja)` (`deja` redevient `T | null`) ; un garde de type qui n'est plus appelé
  (`noUnusedLocals`). Muter en gardant le rétrécissement (`deja && deja.tenue === 'JAMAIS'`), ou muter le corps du
  garde plutôt que son appel. Le script de mutations doit exiger `Tests: … failed` ET l'absence de `TS\d{4}`.
- **Le manifeste de `_wt-b-stories` sort en CRLF** (`core.autocrlf=true` dans le worktree). Un script qui le
  remplace doit normaliser les fins de ligne avant de chercher. La copie dans le service se fait depuis le blob de
  `main`, après la fusion de l'annonce : `git -c core.autocrlf=false show origin/main:manifestes/… > src/module.manifest.ts`.
- **`cat > fichier` sans heredoc attend l'entrée standard** : la commande ne rend jamais la main (STORY-959, un appel
  perdu). Écrire les scripts avec l'outil d'écriture.

- **`prettier --write "src/**/*.ts"` reformate aussi `src/vendor/`** (STORY-958) : la copie épinglée de la garde
  partagée a changé d'empreinte (`01f9e769…` au lieu de `a830c449…`). Seul le test d'empreinte l'a vu, sous Node 24
  (sur le poste en Node 25, la suite qui le porte ne charge pas, à cause du binding natif). `src/vendor/` va dans
  `.prettierignore` de tout service qui en a un ; ne jamais formater tout `src/`.
- **Un `AppModule` avec `ConfigModule.forRoot({ validate })` valide l'environnement dès son IMPORT** : un spec qui
  l'importe en tête plante le worker jest (« child process exceptions »). Le charger par `require` après avoir posé un
  environnement complet (STORY-958, `gardes.spec.ts`).
- **Les ports de développement 3410 → 3419 sont pris** (STORY-958) : 3410 → 3416 et 3419 par les services de C et de D,
  3417 par `prospera-ia-service`, 3418 par `prospera-ia-centrale` (spine de l'IA commune). Un port proposé par un plan
  se vérifie aussi dans les spines et les manifestes, pas seulement dans les compose.
- **Mutations sous ts-jest** : une mutation qui retire le dernier usage d'un import, ou compare deux littéraux sans
  recouvrement, rougit par compilation (`noUnusedLocals`, TS2367). Muter en gardant l'usage (`&& false`, `as string`,
  `return` avant le `throw`) pour rougir sur l'assertion (STORY-958).

- **Client de Confluent : fermer un client admin est SYNCHRONE** (destruction librdkafka) : de 0,45 à 3,8 s, Kafka
  arrêté, et la boucle d'événements est bloquée pendant ce temps (STORY-957). Un contrôle de santé qui crée et ferme
  un client à chaque appel dépasse donc sa propre borne. Garder un client, et ne fermer qu'hors du chemin d'une
  réponse.
- **Une borne ou une minuterie neuve fait rougir les gardes de minuteries** : AC-5 de notification
  (`aucune-minuterie.spec.ts`) et AD-12 de paiement (`ecriture-argent.invariant.spec.ts`). Il faut une exception
  nommée, avec son motif (STORY-957, D-957-7). Une garde qui lit la source d'un fichier (STORY-940 au catalogue)
  suit le code quand on le met en commun.
- **Mutation interrompue = fichier muté laissé** : arrêter un script de mutations en cours laisse le fichier source
  muté (vu sur paiement : borne à 4 s). Après tout arrêt, `git status`, puis `git checkout -- src/` si tout est
  commité.
- **`node_modules` du poste périmés** (paiement sans le client de Confluent, catalogue sans BullMQ) : les specs
  rougissent par compilation. `npm ci --ignore-scripts` les remet à niveau (Node 25).
- **Un heredoc de plus de 180 lignes n'écrit rien, et il mange les antislashs** (`\n` dans un script Python) :
  écrire ces fichiers avec l'outil d'écriture (STORY-957, deux fois).
- **`python -I` ignore `PYTHONIOENCODING`** : un script qui affiche des emojis sous Windows doit appeler
  `sys.stdout.reconfigure(encoding='utf-8')`.

- **Verrou Docker : une prise en deux temps est une course** (STORY-956, 17/11).
  - Ce qui s'est passé : B a lu « pas de verrou », puis a lancé dans le même message la prise du verrou et le `up` de
    sa pile. D avait pris le verrou entre-temps : `grp-b` a tourné environ une minute à côté de `grp-d-1045-verif`,
    puis B l'a descendue avec ses volumes.
  - La règle : prendre le verrou **atomiquement**, avec `( set -o noclobber; echo "B STORY-<n> <heure>" >
    .verrou-docker )`, qui échoue si le fichier existe. N'enchaîner le `up` qu'après le succès de cette commande,
    jamais dans un appel parallèle.
  - Pour attendre le verrou :
    `until ( set -o noclobber; echo … > .verrou-docker ) 2>/dev/null; do sleep 10; done`.
- **Un script Python nommé comme un module standard** (`types.py` dans le dossier de travail) est importé à sa place
  par `yaml`, `re`, `enum`… et s'exécute. Nommer les scripts sans risque de collision, et lancer `python -I`.
- **`kit-cible`, preuve sous Node 24 sans Dockerfile** : export
  `git -c core.autocrlf=false archive --format=tar HEAD`, puis un conteneur `node:24-slim` nommé dans le réseau de la
  pile (`docker create`, `docker cp`, `docker start`, `docker wait`, `docker logs`). `docker cp` vers un dossier absent
  échoue : copier le dossier entier.

- **`structuredClone` sous jest rend un `Date` d'un autre royaume** : `instanceof Date` le refuse. Un faux modèle
  Mongoose qui compare des dates doit tester `Object.prototype.toString.call(v) === '[object Date]'`, sinon un test de
  bail ou d'échéance passe pour une mauvaise raison (STORY-953).
- **La clé `centrale-test-2026` des vecteurs expire le 01/01/2027** : une preuve qui avance l'horloge au-delà (essai à
  J+60) doit certifier sa propre clé de test par `racine-test-2026` (`certifier`), sans la versionner (STORY-953).

- **DNS de la VM Docker en panne** (STORY-949, 16/11) : `lookup auth.docker.io: no such host`, alors que npm répondait.
  La ligne `# syntax=docker/dockerfile:1` fait télécharger le frontal à **chaque** construction. Pour une preuve,
  construire depuis l'export `git archive` avec cette ligne retirée (le dépôt n'est pas modifié), si les images de
  base sont locales.
- **`docker run --rm` long et client détaché** (« error waiting for container: unexpected EOF ») : le conteneur
  continue, mais `--rm` l'efface avant qu'on lise ses journaux. Pour une suite longue : `docker run -d --name …`, puis
  `docker wait` et `docker logs`.

- **Deux suites jest sous Node 24 en même temps saturent la VM Docker de ce poste** (8 Go ; catalogue et notification
  ensemble ≈ 6,5 Go). Le démon a répondu `EOF`, puis 500, et une construction d'image est tombée. Une suite à la fois.
  Lancer le conteneur **nommé, sans `--rm`**, puis `docker wait` et `docker logs` : un `--rm` perd le journal si le
  client se déconnecte, et un `npm test | tail` dans `sh -c` masque le code de retour (STORY-952).

- **La borne du jeton bloque les droits de la Reprise** (STORY-948) : `borne-du-jeton.spec.ts` exige que les deux
  catalogues tiennent dans un jeton (17 + 24 = 41 ≤ 44). Les six `reprise:*` le feraient passer à 47 : ils attendent
  STORY-949 (droits hors du jeton). Tout droit de tenant nouveau bute sur la même borne d'ici là.
- **`npm ci` sur le poste en Node 25** échoue sur les bindings natifs (`@confluentinc/kafka-javascript`, `bcrypt`).
  `npm ci --ignore-scripts` suffit pour `tsc`, le lint et les tests unitaires qui ne les chargent pas ; le reste se
  joue dans l'étage `verification` (Node 24).

- **`minio/minio` n'est plus servi** par Docker Hub (« pull access denied »), ni `quay.io/minio/minio` sans
  authentification (401) : une pile neuve du compose racine ne lève plus `minio` sur ce poste. Pour la preuve
  d'auth (STORY-942), une surcouche locale non versionnée a retiré la dépendance (`depends_on: !override`, pas
  `!reset`, qui vide tout). **Pour A** (`prospera-recette`) : choisir une image MinIO disponible avant la
  prochaine recette à froid.
- **Karapace 6.2 accepte qu'un champ facultatif existant devienne requis** (BACKWARD) : le registre ne garde pas ce
  cas, un test unitaire qui confronte un événement sans ce champ au schéma le fait (STORY-942).
- **auth-service, étage `verification`** : `sm-1.invariant.spec.ts` parcourt `test/` et lit `.env.example` ; le
  `.dockerignore` excluait `test/` (STORY-942).

- **Client de Confluent : `producer.connect()` vers un broker absent ne rejette pas vite.** L'attendre dans
  `onModuleInit` retient tout l'amorçage de Nest (107 s mesurées sur notification, Kafka arrêté). Ne jamais l'attendre
  à l'amorçage : `void this.ensureConnected().catch(…)` (STORY-950, corrigé dans notification, catalogue, paiement).
  **Même risque** chez tout service migré (C : sinistres, assurance, document-service).
- **Aucune image MinIO tirable sur le second poste** (`minio/minio` : « pull access denied » ; `quay.io` : 401). La
  pile de B y remplace MinIO par un bouche-trou ; une recette qui dépose un artefact de référentiel n'y tournera pas.
- **Supprimer un topic abonné efface les offsets du groupe** : après recréation, le client repart du début
  (`Offset out of range` ⇒ `BEGINNING`) et consomme, mais `kafka-consumer-groups` montre un offset commité vide. Pour
  chronométrer, lire la projection en base plutôt que l'offset (STORY-950).
- **L'étage `verification` révèle des gardes déjà rouges sur `dev`** (notification : l'inventaire AD-12 depuis
  MNV-607) : avant cet étage, la suite n'était jouée sur aucune image.

- **Client de Confluent, supervision** : ni `CRASH` ni `GROUP_JOIN`. Un message dont le traitement lève une erreur est
  RELIVRÉ, et le blocage se compte sur ses échecs consécutifs (STORY-937, paiement).
- **Paiement, invariants qui mordent à juste titre** : la garde ne lit aucune configuration (STORY-606) ; aucun
  identifiant ne contient « change » (STORY-284) ; seul le service des demandes écrit `$set: { etat }` (STORY-260).
- **Paiement, routes `@SurfacePlateforme()`** : elles rendent 404 à un client AVANT la garde des droits (STORY-728).
  Pour éprouver la garde du module, prendre une route sans surface plateforme (`GET /api/v1/creances`).
- **`.dockerignore` de paiement excluait `test/`** : l'étage `verification` en a besoin (`test/utils`).

- **BullMQ 6 refuse un identifiant de tâche qui contient `:`** (`Custom Id cannot contain :`) : la clef d'AD-6 en porte
  (et la date ISO aussi). Identifiant = clef avec `|` ; la clef d'origine reste dans les données (STORY-933).
- **BullMQ 6 n'a plus `queue.client` ni `ping`** : passer par l'API de la file (`getJobCounts`) pour une santé Redis.
- **Le `docker-compose.yml` racine n'est pas versionné** : une dépendance de service (ex. `depends_on: redis`) se pose
  dans `prospera-recette/docker-compose.recette.yml`. Pour démarrer l'image d'une branche dans la pile :
  `docker build --target runtime -t grp-b-platform-catalog-service .` depuis le worktree, puis `up --no-build`.
- **Un heredoc mange les antislashs d'un JSON** (`"^.+\\.(t|j)s$"`) : écrire les configurations par un script
  Python ou par l'outil d'écriture.

- **Le client de Confluent est un binding natif** (librdkafka) : ses tests se jouent sous Node 24, dans le stage
  `verification` du Dockerfile (`docker build --target verification`), pas sur le poste en Node 25.
- **Un consommateur abonné à un topic absent** ne le découvre qu'à la relecture des métadonnées (≈ 5 min), comme avec
  `kafkajs`. Sur une pile neuve, un premier message peut donc attendre quelques minutes ; il n'est pas perdu.
- **`.dockerignore` du catalogue exclut `test/`** : `test:schemas` se joue depuis le poste
  (`SCHEMA_REGISTRY_URL=http://127.0.0.1:8081 npx jest --config ./test/jest-schemas.json`), les scripts `schemas:*`
  depuis l'image (`--network grp-b_default -e SCHEMA_REGISTRY_URL=http://karapace:8081`).
- **`RECETTE_SURCOUCHES` sous Git Bash** : MSYS réécrit une liste de chemins séparés par `;` en liste POSIX à `:`,
  et la recette cherche une surcouche nommée `C`. Lancer la recette depuis PowerShell (STORY-940).
- **Une pile de recette publie des ports fixes** (3001 → 3010, 27017, 6379, 9000) : deux sessions ne peuvent pas
  avoir chacune la sienne en même temps. Regarder `docker ps` avant de lever (STORY-940, `grp-c-recette`).
- **Une signature base64url altérée sur ses DERNIERS caractères reste valide** : ils portent des bits de bourrage
  qu'un décodeur ignore. Un vecteur de signature altérée change un caractère du milieu (STORY-931).
- **Lint sur ce poste** : les fichiers suivis sortent en CRLF (`autocrlf`) ; ne linter que les fichiers touchés, avec
  `--rule '{"prettier/prettier":["error",{"endOfLine":"auto"}]}'`.

### Passe « suite complète sous Node 24 sur origin/dev » (10/12)
Node 24.24.0 par préfixe de PATH, worktrees `_wt-b-n24-*` créés en `core.autocrlf=false` (sinon eslint/prettier sort 68 000 erreurs CRLF), supprimés après. `npm ci`, puis `build`, `lint`, `test`, et `test:e2e` (sans Docker en propre : les e2e tournent sur les services mémoire ou ceux déjà levés). Seul balance a un workflow CI (mêmes étapes, plus le chargement du client Kafka, rouge ici) ; l'étage `verification` des Dockerfile = les mêmes commandes. Catalogue et comptabilité : traités par d'autres sous-sessions.

| Dépôt (SHA dev) | Avant | Après | Correction |
|---|---|---|---|
| auth-service (415908d) | unit 1699 v / 1 r (+3 suites muettes) ; e2e 289 v / 3 r ; schemas 1 v / 15 r | e2e 290 v / 2 r | PR 73 : e2e login, attente de CAB_ASSOCIE complétée de `paiement:demande:emettre` et `paiement:compte:administrer` (46731c1) |
| kyc-service (bae1159) | unit 530 v / 1 r (+3 suites muettes) ; e2e 126 v | idem | — |
| admin-panel (923419a) | unit 840 v ; e2e 362 v ; chain 0 v / 8 r | idem | — (`test:chain` = pile Docker complète, non jouée) |
| paiement (6954331) | unit 5312 v / 1 r (+11 suites muettes) ; e2e 402 v / 1 r ; schemas 1 v / 26 r ; conformité 0 v / 80 r | e2e 403 v | PR 139 : recette UJ-1, journal attendu complété de `paiement.encaissement.affecte` (MNV-1144, 8d63568) |
| balance (02599af) | unit 6594 v / 2 r (+13 suites muettes) ; e2e 2575 v | idem | — |
| bilan (c7d6d1d) | unit 15284 v / 1 r (+12 suites muettes) ; e2e 4071 v / 1 r | e2e 4072 v | — (l'e2e rouge, « AC-3 SNAPSHOT_ALTERE », est un délai de 5 s dépassé sous charge ; vert isolé) |
| dossier (08cac23) | unit 2034 v / 1 r (+5 suites muettes) ; e2e 432 v | idem | — |
| plateforme (42bc813) | typecheck OK, 963 v / 0 r | idem | — |
| agent-instance (ef6c09d) | typecheck OK, 346 v / 0 r | idem | — |
| centrale (3e1c7fb) | typecheck OK, 219 v / 0 r | idem | — |
| apprentissage (56ac5d8) | typecheck OK, 16 v / 0 r | idem | — |

Les « r » restants des unitaires sont tous un seul test, `app-cablage.invariant.spec.ts`, plus les suites « muettes » (échec au chargement), et les `schemas` / `conformité` / health e2e / register e2e d'auth : tous pour la même raison, hors dépôt.

**Cause racine du rouge Kafka sur ce poste, ce n'est pas Node 25** : Windows **Smart App Control** (mode appliqué) bloque `confluent-kafka-javascript.node` (binaire non signé), y compris sous Node 24 et après `npm rebuild` : « An Application Control policy has blocked this file » (journal CodeIntegrity, événement 3077). Seul l'utilisateur peut y toucher (réglage de Windows, irréversible) ; sinon les suites Kafka se jouent dans le stage `verification` en Docker. Les suites `schemas` (Karapace sur 8081) et `conformité` demandent aussi Docker.

Piège : `balance` compare ses artefacts à `../bilan-service/src/modules/bilan/referentiel/assets/` ; le checkout `MoneyVibes_Apps/bilan-service` est en HEAD détachée sur un vieux commit sans `syscohada-revise-2.5.json` → 1 test rouge à tort (les 16 artefacts sont identiques à ceux de `origin/dev` de bilan-service, vérifié par `git show`). À ramener sur `origin/dev` par son propriétaire. Pas de contrat touché, pas de verrou Docker pris.

### Passe « tout vert en Docker » (10 → 11/12, étage `verification` = la CI)
Images `docker build --target verification` depuis `git archive origin/dev`, voisins de la CI montés (bilan, balance, fiscal sur `dev`, stories `main`, plateforme `garde-etat-publie-v1`) ; piles privées `grp-b` descendues par `down -v`.

| Dépôt | Avant (Docker) | Après | Cause → correction (PR, SHA `dev`) |
|---|---|---|---|
| auth | unit 1723/1724 ; e2e 290/292 ; schemas non joué | unit 1724, e2e 292, **schemas 16/16** | `openapi.json` absent de l'étage `verification` ; doublure Kafka sans `listTopics` (942) ; doublures du register sans `droitsChanged` ni `ObjectId` (949 : 500 masqué) — #74, `6f969c9` |
| paiement | e2e 402/403 (AC-4 `ECONNRESET`) ; conformité 71/80 | unit 5396 (0 sauté), e2e 403, **schemas 27/27, conformité 80/80** | harnais sans socket d'écoute (`ecouterPourSupertest` existait) ; `index-du-contrat-actif` et `parrainage` (fichier de C) créent leurs bases : `MONGODB_CONFORMITE_URI_JETABLE` — #140, `2de87a2` |
| admin-panel | chain 0/8 | unit 840, e2e 362, **chain 8/8** | test resté avant 171 (`vertical`), 590/610 (objet « Confirmez votre adresse »), 182 (`If-Match`) — #54, `16db4cb` |
| kyc, dossier, balance | verts | — | kyc 558 + 126 ; dossier 2067 + 432 (voisins requis) ; balance 6638 + 2575, ses 18 tests Mongo joués sur un mongo jetable |
| bilan (C, constat) | vert | — | 15 522 unit (6 sautés par conception), e2e 4072, job Mongo 4/4 |

Aucun code de production touché, aucun skip, aucune assertion relâchée. → C (info) : `test/parrainage.conformite-spec.ts` lit `MONGODB_CONFORMITE_URI_JETABLE` (paiement #140).
Pièges : Karapace neuf, la **première écriture** dépasse 60 s (un `GET /subjects` ne suffit pas à le chauffer : écrire puis supprimer un sujet d'essai) ; une pile de chaîne en images `runtime` exige `NODE_ENV=production` (le `.env` d'expert-comptable vise la cible `base` : `pino-pretty` absent).
- balance dev 6e31d3a vert après #206 (FE-084, FE-116) et #207 (FE-117) de A (12/12) : lint, tsc, build sous Node 24 ; étage `verification` en Docker, unit 6705 + e2e 2627/2628 sur une passe chargée, les 3 rouges (export-balance.cout, plan-amortissement.regles, pieces-ocr e2e : chronométrages) verts rejoués seuls ; openapi.spec et plan-d-export.invariant verts, fiscal_actes et bornages_imputation_deficits couverts par export et effacement. rendu-excel.spec, rouge une fois sous charge, vert ensuite (exceljs déjà importé à la collecte).
