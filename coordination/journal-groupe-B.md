# Journal du groupe B

> Écrit par le groupe B seulement. Lot 1 : `PLAN-4-SESSIONS-2026-11-14.md` §4 (le moteur). **Lot 2 :
> `PLAN-4-SESSIONS-LOT-2-2026-11-16.md` §3** (le socle partout, le kit des cibles, l'installation, l'essai).

## État

### Lot 8 (ouvert le 2026-12-01)

- **Plan** : `PLAN-LOT-8-2026-11-27.md` §2 (validé par l'utilisateur le 27/11) — **la comptabilité tenue, complète**
  (STORY-1142 → 1164, 23 stories, §2.1), **puis la suite du moteur** (STORY-1190 → 1202, 13 stories, §2.2) : 36 stories,
  231 points, fin visée la semaine du 14/12. **Lancé par l'utilisateur le 01/12** (« lot 8 group B tu peux débuter »).
  Une sous-session neuve par story (`REGLES-DES-GROUPES.md` §1.2).
- **Poste** : inchangé (plan §1.4) — B, C et D sur ce poste et le verrou `MoneyVibes_Apps\.verrou-docker` ; piles
  `grp-b` seulement ; tout travail Docker dans un script autonome qui rend le verrou à sa fin.
- **Dépôts de B au lot 8** (plan §1.1) : **`prospera-comptabilite-service`** (reçu de C ; dossiers `import-ecritures`
  et `automatisation` à D), **`balance-service`** (reçu de C), **`bilan-service` par dossier** (B : la copie du plan de
  comptes, 1142 ; le jeu d'états et sa part « résultat fiscal », 1163 — le reste à C), le BFF (dossier `espace-client`
  à D), `prospera-recette` (parcours `espace-client` à D), `platform-catalog-service`, `prospera-plateforme` (part
  « moteur »), `prospera-paiement-service` (dossier `parrainage` à C), `kyc-service`, `agent-instance`,
  `centrale-service`, `auth-service` et `dossier-service` (**prêtés à D** pour 1171, 1172, 1174 : §1.3),
  `apprentissage-service` (à créer par l'utilisateur). **Plus à B** : `document-service` (passé à D, « Passations »).
  Règle des fichiers communs (D-L8-1) sur les six dépôts partagés.
- **D-L8B-1 — identifiants** : aucun neuf. STORY-1142 → 1164 (réservées le 26/11) et 1190 → 1202 (réservées par le
  plan) ; les demandes reçues passent sous la story qu'elles complètent, lettrées comme au lot 7 (D-L7B-2).
- **D-L8B-2 — une demande adressée à B passe avant la story suivante**, lettrée (« a », « b »…) dans le tableau
  ci-dessous ; une demande qui demande un chantier neuf (pas une suite d'une story faite) s'écrit « à placer par
  l'utilisateur » et n'entre pas au lot sans lui.
- **D-L8B-3 — les demandes de A du 28/11 au 30/11, triées à l'ouverture** (journal de A, « → B » et « → C » du bloc de la
  comptabilité, qui est à B au lot 8) :
  1. **`document-service`** (FE-143 : liste des lots et rattachement au fonds ; FE-151 : origine du classement et
     **deux fuites**, `boiteId`/`cote` d'un autre client dans une suggestion `MEMOIRE_CABINET`, tiers d'une nature
     sensible ; FE-166 → 172 : empreinte SHA-256, HEIC, lien pièce ↔ ligne de demande ; AP-51 : compteur des archives
     scellées) : **le dépôt est à D au lot 8** (plan §1.1) ⇒ transmises à D (« Demandes », ci-dessous), les deux fuites
     en tête. B n'y écrit plus.
  2. **`auth-service`** (FE-166 → 172 : état intermédiaire du login, rôles `CLIENT_DIRIGEANT` / salarié ; FE-173 → 178 :
     rôles client des devis) : couverts par 1171 et 1174 de D, qui tient `auth-service` pendant le prêt (§1.3).
  3. **`prospera-comptabilite-service`** : la demande « → C (30/11, FE-159 → FE-165) » est à B ; **chaque story de
     §2.1 lit les « Écarts » de la fiche FE qui la porte** (FE-159 : 1143, 1144, 1146 ; FE-160 : 1147 → 1152 ; FE-161 :
     1150, 1151 ; FE-162 : 1153 → 1156 ; FE-163 : 1158 ; FE-164 : 1159 → 1162 ; FE-165 : 1164) et y répond, ou nomme
     l'écart pour plus tard. Le fait « encaissement affecté » (FE-159) entre dans **1144**. `GET …/ecritures` sans
     origine ni fait source, filtre `origine` à étendre (FE-166 → 172) : **dans 1143**, la première story qui pose une
     origine neuve (`FLUX`) ; l'énumération accepte aussi `IMPORT`, `REGLE`, `RECURRENTE`, `MODELE`, que D émettra.
     La mémoire des choix qui sait qu'une règle la précède : avec 1204 de D (« → B » si le brouillard doit changer).
  4. **`balance-service`** : les lignes de la balance N-1 (FE-164) entrent dans **1159** ; la lignée des versions d'une
     balance (FE-084, non bloquante) attend l'écran FE-125 de A : non placée.
  5. **`prospera-paiement-service`** (FE-144 : créance au créancier « cabinet », lien vers le compte du cabinet, paiement
     partiel, PDF figés) : servie avec **1090 de C**, quand C la demande (plan §6).
  6. **BFF** : le `User-Agent` reporté sur les routes du second code et de l'activation (FE-166 → 172) : servi quand 1171
     de D publie ces routes (demande lettrée à ce moment). **Servi le 01/12 (ordre « e », suite de STORY-917)** : la
     pile de recette a la clé du second facteur ; le BFF de B n'ouvre aucune session, le report revient aux Route
     Handlers Next de A (D-917-9, « → A (01/12, ordre « e ») »).
  7. **Catalogue** : `parrainage:gerer` (FE-173 → 178) quand 1209 de C le déclare ; « facturation » installable seule
     chez la PME : avec 1185 de D (recopie du manifeste). SMS (codes, relances) : `notification-service`, à D.
  8. **Console AP-50 → 53** : un **mécanisme de référentiel à contenu éditable** au catalogue (brouillon, date d'effet,
     version programmée, version figée, comparaison, relecture tracée) et trois droits `…:publier` : **chantier neuf, à
     placer par l'utilisateur** (le plan §3.5, D-L8-3, dit que 1085 n'attend pas la console). Question à l'utilisateur
     ci-dessous (Q-B-L8-1).
- **D-L8B-4 — `apprentissage-service` n'existe pas au 01/12** (`gh repo list` : absent) : 1201 et 1202 attendent le
  geste de l'utilisateur (plan §7, 3) ; s'il manque quand B y arrive, elles passent après le lot 8 (« ⏸ dépôt à créer »).
- **D-L8B-5 — STORY-1145 attend la 1092 de C** (plan §2.1, n° 23) ; si 1092 n'est pas sur `dev` à la fin de §2.1, elle
  passe après le moteur.
- **Ordre** :

  | Ordre | Story | Ce que c'est |
  |:--:|---|---|
  | a | STORY-1130 (suite, D-L7B-16) | recopie permanente du paquet fiscal Togo 2026 dans `dossier-service` (balance `ab2ad72` et après : empreinte `72d2d6ed…` ou la dernière de `origin/dev`) |
  | b | STORY-1125 (suite B) et STORY-979 (8ᵉ suite) | deux demandes de D du 01/12 : le BFF relaie `bordereauxScelles`, `nom`, `pays` (AP-51) ; `notification` 1.1.0 recopié au catalogue |
  | c | STORY-979 (9ᵉ suite) | demande de C du 01/12 (voie b) : C7 accepte un préfixe de droit rattaché au module par `MODULES_DU_PREFIXE` ; `declarations` 1.1.0 recopié au catalogue |
  | d | STORY-979 (suite) | demande de C du 01/12 (STORY-1168) : `zone-franche-togo@1.1` dans `referentiels-packages.snapshot.ts` du catalogue — **faite (#97, `dev` `e04477b`)** |
  | e | STORY-917 (suite) | demandes de A (FE-166, écart 3) et de D (STORY-1171) : la clé du second facteur dans la pile de recette ; le report du `User-Agent` (BFF) |
  | g | STORY-1097 (suite) | demande de D (STORY-1175) : le lot de factures 1097 reprend une pièce déjà au dossier par `pieceId` (SHA-256 du contenu) — **faite (comptabilité #28, `dev` `a59e0ba`)** |
  | h | STORY-979 (suite) | demande de C (STORY-1105, bilan #199, `dev` `5969124`) : manifeste `financement` 0.4.0 au catalogue — **faite (#102, `dev` `bca9c6c`)** |
  | i | STORY-979 (suite) | demande de C (STORY-1106, bilan #200, `dev` `90491ad`) : manifeste `financement` 0.5.0 au catalogue — **faite (#105, `dev` `006864a`)** |
  | j | STORY-979 (suite) | demande de C (STORY-1110, bilan #201, `dev` `88bad83`) : manifeste `financement` 0.6.0 au catalogue — **faite (#106, `dev` `a081f38`)** |
  | k | STORY-979 (suite) | demande de C (STORY-1111, bilan #202, `dev` `afcc941`) : manifeste `financement` 0.7.0 au catalogue — **faite (#108, `dev` `5918e13`)** |
  | l | STORY-979 (suite) | demande de D (STORY-1177, notification #98, `dev` `6ed0c01`) : manifeste `notification` 1.2.0 au catalogue — **faite (#109, `dev` `d88b5a7`)** |
  | m | STORY-979 (suite) | demande de C (STORY-1109, bilan #204, `dev` `487d70c`) : manifeste `financement` 0.8.0 au catalogue — **faite (#111, `dev` `f04a352`)** |
  | n1 | STORY-1143 → 1155 (suite) | relais par le BFF des routes de comptabilité servies à A (FE-159 → FE-162) — **rien à relayer** : A appelle `comptabilite-service` en direct |
  | n2 | STORY-1129 (suite) | réponse à A (FE-040, piège 1) : octroyer un module par le moteur dans `e2e/gate/pile.ts` — **répondue** |
  | n3 | STORY-1142 (suite) | socle `plan-du-client` remis au plan officiel — **faite (comptabilité #35, `dev` `e1f68a4`)** |
  | n4 | STORY-979 (suite) | demande de C (STORY-1085, bilan #205, `dev` `174d6bb`) : manifeste `financement` 0.9.0 au catalogue — **faite (#113, `dev` `b9b087f`)** |
  | o | STORY-979 (suite) | demande de D (STORY-1178, notification #100, fusionnée) : manifeste `notification` 1.3.0 au catalogue — **faite (#113, `dev` `b9b087f`)** |
  | p | STORY-979 (suite) | demande de C (STORY-1086, bilan #206, `dev` `599f723`) : manifeste `financement` 0.10.0 au catalogue — **faite (#116, `dev` `d944b06`)** |
  | q | STORY-979 (suite) | demandes de D (STORY-1185) et de C (STORY-1107, 1108) : manifestes `facturation` 1.3.0 et `financement` 0.12.0 au catalogue — **faite (#120, `dev` `5d51cf6`)** |
  | s | STORY-1090 de C (demande ferme) | paiement : la Créance au créancier « cabinet » (plan §6, l. 425 ; FE-144, écart 1 ; D-L8B-3 point 5) — **faite (paiement #129, `dev` `37b39dc`)** |
  | r | STORY-1089 → 1091 de C | manifestes `missions` 0.2.0 et `paie` 0.1.0 au catalogue — **faite (#125, `dev` `888b25a`)** |
  | t | STORY-1185 de D | `facturation` sans famille de référentiels au catalogue (D-L8B-t-1) — **faite (#126, `dev` `5379cb9`)** |
  | u | STORY-1092 et 1170 de C | manifeste `paie` 0.3.0 au catalogue (remplace 0.2.0) — **faite avec STORY-1145 (#131, `dev` `3c09576`)** |
  | w | STORY-1211 de C | manifeste `paiement` 1.6.0 au catalogue — **faite avec STORY-1145 (#131, `dev` `3c09576`)** |
  | 1 | STORY-1142 | le plan SYSCOHADA révisé complet, depuis le texte officiel |
  | 2 | STORY-1147 | le mois se clôt et se verrouille |
  | 3 | STORY-1148 | les contrôles avant de clore un mois |
  | 4 | STORY-1143 | la facture émise et l'avoir proposent leur écriture de vente |
  | 5 | STORY-1144 | l'encaissement affecté propose son écriture de trésorerie, lettrée |
  | 6 | STORY-1146 | dotations et cessions d'immobilisations |
  | 7 | STORY-1153 | caisse et monnaie électronique jamais créditeurs |
  | 8 | STORY-1154 | l'arrêté de caisse, billetage et procès-verbal |
  | 9 | STORY-1155 | le mobile money a son journal et ses comptes |
  | 10 | STORY-1156 | les relevés de mobile money, profil déclaré (D-L8-12) |
  | 11 | STORY-1158 | le fichier des écritures et sa preuve d'intégrité |
  | 12 | STORY-1149 | régularisations et contrepassation |
  | 13 | STORY-1150 | dépréciation des créances par ancienneté |
  | 14 | STORY-1151 | le registre des provisions |
  | 15 | STORY-1152 | les travaux d'inventaire dans l'ordre |
  | 16 | STORY-1157 | les anomalies du journal, par règles |
  | 17 | STORY-1159 | la revue analytique contre N-1 |
  | 18 | STORY-1160 | la justification des comptes |
  | 19 | STORY-1161 | le programme de travail de la clôture |
  | 20 | STORY-1162 | recommandations et contrôle interne |
  | 21 | STORY-1163 | le résultat fiscal et la liquidation de l'IS (bilan) |
  | 22 | STORY-1164 | le reporting du mois en une page |
  | 23 | STORY-1145 | l'écriture de paie du mois (attend 1092 de C) |
  | 24 → 36 | STORY-1190 → 1202 | la suite du moteur (plan §2.2, dans l'ordre) |

- **Avancement** :
  - **a — suite de STORY-1130 (01/12, D-L7B-16) — faite** : le paquet fiscal Togo 2026 recopié à l'octet dans
    `dossier-service` (← C, STORY-564 ; versions de 350 et 566). **dossier-service #63** (`45e5d6f` sur `dev`,
    `headRefOid` `4047ea0`, arbres identiques) : balance-service `origin/dev` **`1bc539d`** (MNV-566, après `ab2ad72`,
    #179, MNV-350), sha256 LF **`8da471cc68cc5eff10175c80060ef275423b48b5eab8ac7316f1bcc7eba95970`** (remplace `c2915555…`,
    couvre `72d2d6ed…` de 350), vérifiée sur le fichier, le blob indexé et `origin/dev` après fusion ; `.gitattributes`
    `-text` inchangé ; empreinte reportée dans `paquet-fiscal.util.ts` et sa spec. Ajouts seulement (rubrique
    `rapprochementSocial`, bloc `irpp.leviers`, `_meta.revision`), lus par fiscal-service ; `_meta.consommateurs`,
    `acomptesProvisionnels` et `depot` intacts : aucun contrat touché. Node 25 : `src/modules/portefeuille` 7/7 suites,
    136 tests ; lint des fichiers touchés, `nest build` 0 ; mutation (ancienne empreinte) 13 rouges. Sans Docker, verrou
    non pris. Rituel : aucune branche ni PR de D dans `dossier-service` ; aucune demande neuve à B chez A, C et D hors
    D-L8B-3. **D prévenu à la fusion** (`moneyvibes-apps-d2`) : `dossier-service` libre pour son prêt (« Passations »).
    Recopie permanente : les versions suivantes du paquet passent par une demande à D pendant le prêt.
  - **1 — STORY-1142 (01/12) — faite** : le plan SYSCOHADA révisé complet, relevé dans le texte officiel. **bilan #196**
    (`e9d89db`), **balance #181** (`d4c4620`), **comptabilité #23** (`56bc40d`), **catalogue #93** (`3af822f`) ; annonce
    et fiche avant le code (stories #1101, `572f823`) ; arbres identiques, aucune PR de C ou D en vol. `syscohada-revise@2.4`
    (`e7a3d1a3…`) et `smt-togo@1.1` (`e92560dd…`) : 1 410 comptes, page de chaque compte (pages 223 à 276), sens normal et
    catégorie ; tables `@2.3` + 404, 413, 415 ; pont `SN` `@2.4` en tête, `SMT` `@1.1` puis `@1.0` ; 413, 415, 404
    réévaluables ; plan publié de la comptabilité et packs du catalogue à `@2.4`. Preuves Node 25 (bilan 12 689, balance
    5 950 + e2e 212, comptabilité 1 067, catalogue 259 + e2e 17 ; suites rouges du poste rejouées avec une doublure du
    client Kafka) ; mutations 12/12 (extracteur) et 11/11 ; lint 0 ; `nest build` 0 ×4. **Verrou Docker jamais pris**.
    Décisions D-1142-1 → 14 ; demandes → D (miroir de `dossier-service`), → C (2393 / 2394 / 2395 dans la table), → A
    (information). FE-159 → 162 : écarts du plan répondus dans la fiche (192, 552, 616, 6052, 4452, 6812, 6813, 4431).
  - **2 — STORY-1147 (01/12) — faite** : le mois se clôt et se verrouille. **comptabilité #24** (`dev` `43a70b9`, avec
    `f8bd4d7` ; `headRefOid` `7ca599e`, arbres identiques), **catalogue #94** (`dev` `e9aeafa`) ; annonce et fiche avant le
    code (stories **#1104**). Périodes mensuelles ; l'état « clos jusqu'au » est sur la tête de la chaîne de piste et
    `consigner` le relit dans la transaction de chaque acte qui date une écriture. Le refus est 422 `PERIODE_CLOSE`.
    Le report se fait d'un geste : `dateDOrigine` sur la saisie et la correction, `reporter` sur l'inscription d'une
    facture. Clôture dans l'ordre, réouverture motivée qui rouvre aussi les mois suivants. La clôture de l'exercice
    exige ses mois clos (`PERIODES_NON_CLOSES`). Faits `comptabilite.periode.cloturee` et `rouverte` v1 ; manifeste
    0.7.0. Preuves :
    - Node 25 : 1 116 tests, avec les 4 suites rouges du poste ;
    - Node 24 (image) : 77/77 suites, 1 132 tests ;
    - `compose up` : service healthy ;
    - socle sur pile `grp-b` neuve : 6 suites, 132 tests, dont la nouvelle suite `periodes` et la course mars contre
      cinq saisies ;
    - mutation : 14/14 ;
    - catalogue : garde verte, 74 tests du manifeste.
    Verrou Docker pris de 02:11 à 02:21, rendu. Décisions D-1147-1 → 15. Demandes : → D (le droit) **servie** par
    auth #54 ; → C (`declarations` 1.1.0 refusé par le catalogue, gardé en 1.0.0). Recopie de `ged` 1.12.0 faite au
    passage (← D, 01/12).
  - **b — suite de STORY-1125 et huitième suite de STORY-979 (01/12) — faite** : les deux demandes de D du 01/12.
    Annonce avant la fusion (stories **#1111**, `main` `fedc8b1`).
    - **BFF admin-panel #48** (`dev` **`6ef27c6`**, `headRefOid` `48d3ee5`, arbres identiques) : la projection de
      l'archivage recopie `bordereauxScelles` (total et mois, exigé : D-1125-17) et `nom` / `pays` du cabinet
      (facultatifs, jamais `503` : D-1125-18) ; OpenAPI des quatre DTO. Node 25 : 771/771, e2e 309/309 ; lint, build ;
      mutations 7/7. Appel réel : pile `grp-b` neuve, GED depuis l'archive d'`origin/dev` `cc5ad5a` (dépôt de D, checkout
      non touché), identité du cabinet par `identity.org.created`, BFF construit : liste et détail relayés à l'identique,
      même ordre de champs ; cabinet inconnu de l'annuaire sans nom ni pays ; 12 OK, 2 KO du script (l'attendu Mongo
      des scellés manquait au script repris, « Pièges ») ; 0 erreur au journal.
    - **Catalogue #95** (`dev` **`6d2c585`**, `headRefOid` `8cf7cfa`, arbres identiques) : `notification` 1.1.0 (seul
      `consomme`) ; `ged` 1.12.0 déjà recopié par #94 ; `declarations` gardé en 1.0.0. Garde verte (48), mutations 2/2,
      74 tests du manifeste ; les 3 suites rouges de la suite complète le sont sur `origin/dev` (Kafka, Node 25).
    - **Verrou Docker** 03:04 → 03:06 (`npm ci` de l'image coupé par GitHub, `618 jwt:expired`) et 03:07 → 03:14 ;
      rendu, aucun conteneur `grp-b` ; C et D prévenus. Décisions D-1125-17, 18, D-979-50. Demandes : → A (AP-51,
      ci-dessous) ; « → D (26/11, STORY-1123) » servie par C ; points (2), (3), (5) de « → D (01/12, ouverture) » servis
      par D. Rituel : aucune demande neuve à B chez A, C, D hors D-L8B-3 et ces deux-là.
  - **c — neuvième suite de STORY-979 (01/12) — faite** : la demande de C du 01/12 (voie b).
    - **Catalogue #96** (`dev` **`19b9763`** ; `headRefOid` `efaa018`, arbres identiques). C7 accepte un droit dont
      le préfixe est rattaché au module par la table fermée `MODULES_DU_PREFIXE` (`fiscalite` → `declarations`). C'est
      la même table que `droitsEffectifs` (D-979-51), et tout autre préfixe étranger reste refusé (D-979-52).
    - `declarations` **1.1.0** est recopié depuis `prospera-stories@8515feb` (seul ce manifeste change), et
      `divergences.json` revient à `{}`. C7 est amendé dans `CONTRAT-DE-MODULE-2026-11-09.md`, ainsi que la description
      de `droits` du schéma du manifeste (D-979-53).
    - **Annonce avant la fusion** : stories **#1116** (`main` `6b1c198`).
    - **Preuves** : garde verte (48), mutations de la garde 2/2 ; 84 tests (4 suites) ; mutations de C7 **5/5** sur
      assertion ; complète 1 857/1 858 (3 suites Kafka du poste) ; lint 0, build 0.
    - **Docker** : sans Docker (D-979-54), verrou non pris.
    - **C** a été prévenue à la fusion. Rituel : aucune demande neuve à B chez A, C, D.
  - **d — dixième suite de STORY-979 (01/12) — faite** : la demande de C du 01/12 (STORY-1168), sans identifiant neuf.
    - **Catalogue #97** (`dev` **`e04477b`** ; `headRefOid` `36798f2`). `zone-franche-togo@1.1` entre dans
      `referentiels-packages.snapshot.ts` juste après `@1.0`, comme dans le manifeste de `bilan-service` (#197, `dev`
      `a64223b`, sha256 `83413c4a…0d4e50`) : **dix-sept** couples. `@1.0` reste packagé ; garde nominative dans
      `referentiels-cites.spec.ts`. Patron : STORY-1142 (#93, `3af822f`).
    - **Aucun octroi** : ni pack ni organisation ne reçoit la version (voir Q-B-L8-2). Aucun contrat touché.
    - **Preuves** : `src/modules/catalog` et `src/modules/packs`, 24 suites, 486 tests verts ; lint 0 (fins de ligne
      mises en `auto`, le poste est en CRLF) ; `nest build` 0. Sans Docker, verrou non pris.
    - **C** prévenue à la fusion.
  - **e — suite de STORY-917 (01/12) — faite** : demandes de A (FE-166, écart 3) et de D (STORY-1171), D-L8B-3 point 6.
    - **`prospera-recette` #39** (`dev` **`3dd6b39`**, `headRefOid` `ff739e7`, arbres identiques) : `SECOND_FACTEUR_CLE`
      à `auth-service` et `auth-essai`, tirée par le paquet dans `.recette/`, une par espace, jamais dans le dépôt
      (D-917-11, 12). Annonce avant la fusion : stories **#1122** (`main` `148e946`).
    - **BFF : rien à relayer** (D-917-9) : `admin-panel` n'a aucune route qui ouvre une session ; console et cabinet se
      connectent par les Route Handlers Next de A ⇒ « → A (01/12, ordre « e ») » (D-917-10).
    - **Preuves** : 205/205 (20 suites), `verifier` vert, mutations 6/6 ; pile `grp-b` neuve avec auth de l'archive
      d'`origin/dev` `bcd9a68` et la clé du paquet : login → défi sans jeton → second code (secours, puis TOTP) →
      session sous l'agent de la seconde étape ; sans clé, 503 (**15/15**).
    - **Verrou Docker** 04:15 → 04:18, rendu ; C et D prévenus. D prévenu à la fusion. Rituel : demande neuve « → B
      (01/12, STORY-1168) » de C, placée en « d ».
  - **f — onzième suite de STORY-979 (01/12) — faite** : la demande de C du 01/12 (STORY-1104), sans identifiant neuf.
    - **catalogue #99** (`dev` **`16c9995`**, `headRefOid` `6e29b2a`, arbres identiques) : `financement` 0.3.0 recopié
      depuis `prospera-stories@b533aa2` (sha256 sur LF `b8246f2f…b2fbb` vérifié par `git show origin/main:…` avant la
      copie) : quatre lectures de plus (projet, documents, aperçu, fichier), aucun droit, aucun fait. Garde : seul
      `financement` divergeait ; `manifestes:copier` n'a changé que lui (et `origine`). Preuves : jest `manifeste` 79
      verts, lint et prettier 0. Sans Docker, verrou non pris. Dépôt de C : `bilan-service` #198 (`dev` `7835d04`).
  - **h — douzième suite de STORY-979 (01/12) — faite** : la demande de C du 01/12 (STORY-1105), sans identifiant neuf.
    - **catalogue #102** (`dev` **`bca9c6c`**, `headRefOid` `ba8941e`, arbres identiques) : `financement` 0.4.0 recopié
      depuis `prospera-stories@ddaa2f0` (sha256 sur LF `9a7a9519…ed8c5af` vérifié par `git show origin/main:…` avant la
      copie) : deux lectures de plus (banques, profil), aucun droit, aucun fait. Garde : `manifestes:copier` avait aussi
      bougé `comptabilite` (0.10.0) et un autre manifeste (1.4.0), non pris ; seuls `financement` et `origine` changent.
      Preuves : jest `manifeste` 82 verts, prettier 0. Sans Docker, verrou non pris. Dépôt de C : `bilan-service` #199.
  - **i — treizième suite de STORY-979 (01/12) — faite** : la demande de C du 01/12 (STORY-1106), sans identifiant neuf.
    - **catalogue #105** (`dev` **`006864a`**, `headRefOid` `d6d468f`, arbres identiques) : `financement` 0.5.0 recopié
      depuis `prospera-stories@ea363be` (sha256 sur LF `e33ddb02…d767b7` vérifié par `git show ea363be:…`, identique à
      `origin/main`) : trois lectures de plus (garanties, garanties/types, garanties/suggestions), aucun droit, aucun fait.
      Garde : `manifestes:copier` lancé depuis un worktree neuf ; seuls `financement` et `origine` ont changé (`comptabilite`
      0.10.0 et `paiement` 1.4.0 déjà au catalogue). Preuves : jest `manifeste` 84 verts. Sans Docker, verrou non pris.
      Dépôt de C : `bilan-service` #200.
  - **j — quatorzième suite de STORY-979 (01/12) — faite** : la demande de C du 01/12 (STORY-1110), sans identifiant neuf.
    - **catalogue #106** (`dev` **`a081f38`**, `headRefOid` `aba439a`, arbres identiques) : `financement` 0.6.0 recopié
      depuis `prospera-stories@2a78fdc` (sha256 sur LF `86b6d8e8…f9faa3` vérifié par `git show 2a78fdc:…`, main n'a pas
      bougé sur ce fichier) : une lecture de plus (`GET …/tresorerie-mensuelle`), aucun droit, aucun fait. Garde :
      `manifestes:copier` lancé depuis un worktree neuf (`npm ci --ignore-scripts`, sans jonction) ; seuls `financement`
      et `origine` changent. Preuves : jest `manifeste` 85 verts, garde verte contre main à jour (48 manifestes).
      Sans Docker, verrou non pris. Dépôt de C : `bilan-service` #201.
  - **3 — STORY-1148 (01/12) — faite** : les contrôles avant de clore un mois.
    - **comptabilité #25** (`dev` **`8f37b1d`**, avec `6296d07` et `90a0d2a` ; `headRefOid` `85b0d25`, arbres
      identiques) ; **catalogue #98** (`dev` **`cd84af9`**, `headRefOid` `262d3a4`, arbres identiques) : `comptabilite`
      0.8.0, seul manifeste changé. Annonce et fiche avant la fusion : stories **#1126** (`main` `1ad981d`).
    - Donnée versionnée `controles-de-cloture@1` 1.0.0 (SN, SMT = SN ; CIMA et SFD-BCEAO : le brouillard seul) ;
      `GET …/periodes/{p}/controles` (rien d'écrit), `POST …/controles/{code}/levee` (motif, piste `CONTROLE_LEVE`, levée
      liée à l'empreinte du constat), `PUT /dossiers/{d}/controles-de-cloture/reglages` (tolérance de la TVA) ; la clôture
      refuse `CONTROLES_BLOQUANTS` puis `POINTS_A_EXPLIQUER` (D-1148-4) ; collections `levees_de_controle`,
      `reglages_des_controles` au plan d'effacement. Aucun droit neuf, aucun fait neuf.
    - **Preuves** : Node 25, 79 suites dont 75 vertes, 1 163 tests (les 4 rouges du poste) ; Node 24 (image
      `verification`) 79/79 suites, 1 182 tests ; `compose up` sain ; socle sur pile `grp-b` neuve : 6 suites, 99 tests
      (`controles` neuve, `periodes`, `cloture`, `factures`, `ecritures`, `instance`) ; mutation 18/18 (deux cas ajoutés
      pour deux survivants) ; lint 0, `nest build` 0 ; catalogue : garde verte (48), suites `manifeste` 79/79.
    - **Verrou Docker** 05:09 → 05:15, puis 05:16 → 05:17 (repasse de `factures` + `controles` : exit 0, voir
      « Pièges ») ; rendu, aucun conteneur `grp-b` ; C et D prévenus. Décisions D-1148-1 → 14. FE-160 : écarts 1, 3, 4, 5,
      6 répondus (fiche). Demande « → D (01/12, STORY-1142) » marquée servie. Rituel : aucune demande neuve à B.
  - **4 — STORY-1143 (01/12) — faite** : la facture émise et l'avoir proposent leur écriture de vente.
    - **comptabilité #26** (`dev` **`7278bd2`**, avec `40e626a`, `ef4915e`, `4d0ba17` ; `headRefOid` `dc268de`, arbres
      identiques) ; **catalogue #101** (`dev` **`f9de883`**, `headRefOid` `629ea0e`) : `comptabilite` 0.9.0 seul (#100
      fermée, `financement` 0.3.0 déjà recopié par l'ordre « f »). Annonce et fiche avant le code : stories **#1137**
      (`main` `b533aa2`), source du manifeste **#1140** (`main` `9fdd126`).
    - `facturation.facture.emise@1` et `facturation.avoir.emis@1` consommés (copies à l'octet, `contrat/consommes/`) ;
      chaque fait gardé une fois (`faits_de_flux` : `PROPOSE`, `EN_ATTENTE`, `IGNORE`, motif) ; **le dossier vient du
      fait** (`dossierId`, que D pose dans 1189 ; sans lui : `EN_ATTENTE` `DOSSIER_NON_RATTACHE`) ; exercice de la tenue
      locale (`finExercice` gardé à l'ouverture) ; table `imputation-des-flux@1` (SN, `a-valider-par-expert`) ; client
      par référence de vente, puis NIF, sinon créé ; TVA par taux (prorata à l'unité) ; écriture `FLUX` au brouillard du
      journal des ventes, piste `ECRITURE_PROPOSEE` ; ligne `IMPUTATION_A_CHOISIR` sans compte, refusée à la validation ;
      `POST …/ecritures/{id}/imputation`, `GET /dossiers/{d}/flux`, `POST …/flux/reprise { reporter }` ; mois clos ⇒
      en attente, report d'un geste (1147) ; brouillard bloquant (1148). `GET …/ecritures` : `origine`, `fait`,
      `complete`, filtres `origine` (six valeurs, dont celles de D), `fait`, `statut` (D-L8B-3, point 3).
    - **Preuves** : Node 25 (doublure Kafka) 84 suites, 82 vertes, 1 270 tests (2 rouges du poste) ; Node 24 (image)
      84/84, 1 272 ; `compose up` sain ; socle `grp-b` neuve : 7 suites existantes 128 tests, `flux` (neuve) 13/13 en
      repasse ; mutation 27/27 ; lint 0, `tsc` 0 ; catalogue : garde verte (48), `manifeste` 81/81.
    - **Verrou Docker** 06:43 → 06:51, 06:52 → 06:54, 06:54 → 06:56 (deux repasses de `flux`, voir « Pièges ») ; rendu,
      aucun conteneur `grp-b` ; C et D prévenus. Décisions D-1143-1 → 15. FE-159 : écarts 1, 2, 4 → 7 répondus, écart 3
      (validation en lot) nommé (fiche). Demande « → D (01/12, STORY-1143) » (1189) ; « → A » ci-dessous. Rituel : la
      demande de C (01/12, STORY-1104) était neuve ; servie par l'ordre « f ».

  - **5 — STORY-1144 (01/12) — faite** : l'encaissement affecté propose son écriture de trésorerie, lettrée.
    - **paiement #128** (`dev` **`8d63568`**), **comptabilité #27** (`dev` **`0a541df`**, cinq commits ; `headRefOid`
      `fa86184`), **catalogue #104** (`dev` **`3a4d054`**) : arbres identiques. Annonce et fiche avant le code : stories
      **#1144** (`main` `6e61ad1`).
    - `paiement.encaissement.affecte@1` (topic existant, sans consommateur jusque-là) publié à chaque encaissement devenu
      certain (notification rattachée, validation, affectation) avec canal, montants, frais ; schémas affecte et annule.
      La comptabilité les consomme (`faits_de_flux`, même garde et même reprise que 1143, cadre et écriture mis en
      commun) ; dossier, client, référence pris de la facture gardée ; une facture proposée relance ses encaissements ;
      annulation : brouillard retiré ou contre-passation proposée ; lettrage RÉFÉRENCE partiel ; `GET
      …/comptes-de-banque/mois-mouvementes` (C, D-1105-11, forme `{ compte, libelle, mois }`). Manifestes
      `comptabilite` 0.10.0, `paiement` 1.4.0 ; `financement` laissé à 0.4.0 au catalogue.
    - **Preuves** : Node 24 1 327 (86/86) ; paiement 304, registre 19/19 ; socle `grp-b`, chaque suite seule : 10 suites,
      175 tests ; les neuf ensemble (huit de 1143 + `flux-paiement`) 149, **sortie 0** ; mutation 30/30 ; lint, `tsc` 0.
    - **Verrou Docker** 09:33 → 09:54, 09:54 → 10:06, 10:10 → 10:15 ; rendu, aucun conteneur `grp-b` ; C et D prévenus.
      Décisions D-1144-1 → 11. FE-159 : écarts 2, 6, 7 servis (fiche). Demande de C (D-1105-11) **servie** ; C prévenue.
      Rituel : demande neuve « → B (01/12, STORY-1175) » de D (une pièce déjà au dossier dans un lot de factures, 1097),
      **ouverte, à placer par la session de groupe** (D-L8B-2) ; « financement 0.4.0 » de C servie à part (ordre « h »).

  - **g — STORY-1097, suite (01/12) — faite** : une pièce déjà au dossier entre dans un lot de factures (demande de D,
    STORY-1175). **comptabilité #28** (`dev` **`a59e0ba`**, avec `f590e85` ; `headRefOid` `309e14c`, arbres identiques) ;
    annonce et fiche avant la fusion : stories **#1154** (`main` `0fc5efd`). `POST …/factures/lots/pieces-du-dossier`
    (201 ; `?pieceId=` chez document-service, jeton du membre ; inconnu ⇒ 422 `PIECE_JUSTIFICATIVE_INCONNUE`),
    `depot` `AU_DOSSIER`, `provenance` `LOT` | `DOSSIER`. Preuves : Node 24 1 331 (87/87) ; socle `factures` 15/15 ;
    mutation 11/11 (adaptateur 5/5 en unitaires, service 6/6 sur le socle). Verrou 10:43 → 10:50, 10:50 → 11:13, puis
    un mutant rejoué dans la passe de 1146. D-1097-15 → 19. D prévenu (SendMessage). Aucun manifeste.
  - **6 — STORY-1146 (01/12) — faite** : les dotations et les cessions d'immobilisations proposent leurs écritures
    d'inventaire.
    - **balance #182** (`dev` **`5a91c89`**, `headRefOid` `480c6c1`) ; **comptabilité #29** (`dev` **`429136f`**,
      `headRefOid` `39a5331`) ; **catalogue #107** (`dev` **`299e4ba`**, `headRefOid` `b0aad45`) : arbres identiques.
      Annonce et fiche avant le code : stories **#1157** ; sources des manifestes **#1163** (`main` `2561d16`).
    - `immobilisations.inventaire.publie@1` publié avec le tableau (même transaction) ; la comptabilité le décompose en
      faits gardés (`DOTATIONS_D_INVENTAIRE`, `CESSION_DOTATION`, `CESSION_SORTIE`, `CESSION_PRIX`) ; dotations au
      journal OD à la clôture pour l'écart seul ; trois écritures par cession (81x/82x par classe, 485) ; contrôle
      `IMMOBILISATIONS_ECART_REGISTRE` jugé au mois de clôture. Manifestes `balance` 1.3.0, `comptabilite` 0.11.0 ;
      `financement` non touché (0.6.0 de C déjà au catalogue).
    - **Preuves** : Node 24 comptabilité 1 384 (89/89), balance 6 012 (303/303) ; `compose up` sain ; socle `grp-b`,
      chaque suite seule : `flux-immobilisations` 4, `flux` 13, `flux-paiement` 8, `controles` 9, `periodes` 15,
      `ecritures` 19 ; mutation 17/17 mutants valides (un mutant ne compilait pas, écarté) ; catalogue : garde verte
      (48), `manifeste` 86/86 ; lint, `tsc` 0.
    - **Verrou Docker** 11:50 → 12:13 ; rendu, aucun conteneur `grp-b` ; C et D prévenus. Décisions D-1146-1 → 16.
      « → A (01/12, STORY-1146) » ci-dessous. Rituel : aucune demande neuve à B.
  - **7 — STORY-1153 (01/12) — faite** : un compte de caisse ou de monnaie électronique ne devient jamais créditeur.
    - **comptabilité #30** (`dev` **`14707af`**, `headRefOid` `f2a66bc`, arbres identiques). Annonce et fiche avant le
      code : stories **#1168** (`main` `bc17998`). Aucun manifeste, aucune route, aucun droit, aucun fait.
    - 422 `TRESORERIE_CREDITRICE` à la validation et à la contre-passation (`details { compte, date, solde, manque,
      aNouveauxPasses }`) ; comptes de la règle `JAMAIS_CREDITEUR` de `controles-de-cloture@1` (57, 55) ; solde de fin
      de journée des écritures validées de l'exercice, à la date de l'écriture et après ; seules les sorties jugées ; 52
      libre ; lecture dans la transaction (la tête de piste sérialise). Socle `controles` : F2 posée validée en base.
    - **Preuves** : Node 24 91/91, 1 415 ; `compose up` sain ; socle `grp-b` : `controles` 15/15, `periodes` 15/15,
      `cloture` 30/30 (repasse seule), `flux-paiement` 8/8, `ecritures` 18/19 (course de temps du poste, rouge aussi sur `origin/dev` : voir « Écarts ») ; mutation 21/21 ; lint, `tsc` 0.
    - **Verrou Docker** 12:42 → 13:08, puis six fenêtres courtes de 13:23 à 14:02 (socle restant et enquête sur `ecritures`) ; rendu, aucun conteneur `grp-b` ; C et D prévenus. Décisions D-1153-1 → 12. FE-162 :
      écarts 1 et 5 répondus, route de solde renvoyée à 1154 (D-1153-10). « → A » et « → D » (information) ci-dessous.
      Rituel : aucune demande neuve à B.
  - **8 — STORY-1154 (01/12) — faite** : l'arrêté de caisse, avec billetage et procès-verbal.
    - **comptabilité #31** (`dev` **`f1df6dd`**, `headRefOid` `6596b95`, arbres identiques) et **#32** (socle
      `ecritures` stabilisé, `dev` `54674ca`) ; **catalogue #110** (`dev` `090aea6`, `comptabilite`
      0.12.0 ; garde contre `main` : `comptabilite` conforme, seul `financement` 0.8.0 de C, pas encore fusionné,
      diverge) ; source du manifeste stories #1185. Annonce et fiche avant le code : #1176.
    - Routes : solde de trésorerie à une date (FE-162, D-1153-10), table des coupures, plafonds, compter / recompter,
      signatures (caissier puis contrôleur, `PV_MEME_SIGNATAIRE`), procès-verbal figé (`X-Empreinte-Sha256`), décision,
      rangement à la GED (route de service de 1213 : `A_RANGER` tant que D ne l'ouvre pas). `controles-de-cloture` 1.1.0 :
      `ECART_DE_CAISSE_NON_DECIDE`, `PLAFOND_D_ENCAISSE_DEPASSE`, `DEPENSE_EN_ESPECES_AU_DELA_DU_PLAFOND` (à expliquer).
    - **Preuves** : Node 24 96/96 suites, 1 471 tests (3 ignorés) ; `compose up` sain ; socle `grp-b` : `caisse` 17/17, `controles` 15/15,
      `periodes` 15/15, `cloture` 29/30 : la course D-970-10 rougit sous la charge du poste, comme sur `origin/dev` (la clôture passe, des lettrages reçoivent 503 `DOSSIER_SERVICE_INDISPONIBLE` à la borne de 800 ms de la suite : voir les pièges) ; le cas isolé est vert sur 1154 ; mutation 30/30 ; `ecritures` stabilisé 5/5 (#32).
    - **Verrou Docker** : 15:17 → 18:33 (poste en veille de 15:20 à 18:28, passe reprise au réveil), 18:33 → 18:44, 18:55 → 19:06 (après D), 19:12 → 19:23, 19:24 → 19:28, 19:29 → 19:44 ; rendu, aucun conteneur `grp-b` ; C et D prévenus. Décisions D-1154-1 → 13. FE-162 : écarts 1, 4, 6, 7, 8
      répondus. « → D » et « → A » ci-dessous. Rituel : aucune demande neuve à B.
  - **9 — STORY-1155 (01/12) — faite** : le mobile money a son journal et ses comptes, par portefeuille.
    - **comptabilité #34** (`dev` **`bc1214b`**, `headRefOid` `986963a`, arbres identiques) ; **#33** (socle `cloture`
      stabilisé, `dev` `8242f19`) ; **catalogue #112** (`dev` `9d880ae`, `comptabilite` 0.13.0 ; `financement` 0.9.0
      de C non recopié) ; source du manifeste stories #1197. Annonce et fiche avant le code : #1187.
    - Portefeuille déclaré (Mixx by Yas, Moov Money, autre nommé ; numéro marchand ; titulaire `ENTREPRISE`) : compte du
      dossier `5520<rang>`, journal du dossier `MM<rang>` (type `MONNAIE_ELECTRONIQUE`), actes du dossier et piste
      (numéro masqué) ; fermeture à solde nul, compte et journal désactivés ; le plan propre refuse
      `ELEMENT_D_UN_PORTEFEUILLE`. SN version 2 (journal `MM`) ; encaissement par mobile money au seul portefeuille
      ouvert (plusieurs : `PORTEFEUILLE_A_CHOISIR`) ; table : 552, 6317, 7072, 585.
    - **Preuves** : Node 24 97/97 suites, 1 499 tests (3 ignorés) ; `compose up` sain ; socle `grp-b` : `portefeuilles`
      14/14, `journaux` 14/14, `flux-paiement` 8/8 ; `plan-du-client` rouge avant 1155 (voir les pièges) ; mutation 30/30 ;
      `cloture` (#33) 30/30 deux fois, le 503 n'est plus revenu (les autres rouges sous un poste saturé) ; lint, `tsc` 0.
    - **Verrou Docker** : 20:02 → 20:10, 20:14 → 20:21 (Kafka jamais sain), 20:48 → 21:06, 21:09 → 21:35, 21:37 → 22:03 ;
      rendu, aucun conteneur `grp-b` ; C et D prévenus. Décisions D-1155-1 → 12. « → D » de 1154 servie par D (marquée).
      « → A » ci-dessous. Relevés réels de Mixx et Moov : toujours le geste de l'utilisateur (1156 coupée, D-L8-12).
      Rituel : aucune demande neuve à B (A, FE-040 : « → B/C adapter `e2e/gate/pile.ts` » vise le dépôt de A, à placer
      par la session de groupe).
  - **n — quatre demandes groupées (01/12, §1.10 point 2)** :
    - **n1 — rien à relayer** : `admin-panel` est le BFF de la console (AP-*) ; les écrans FE-159 → FE-162 sont dans
      `prospera-frontend-expert-comptable`, qui appelle `comptabilite-service` en direct (`NEXT_PUBLIC_COMPTABILITE_URL`,
      :3420, comme FE-149). Les routes de 1143, 1144, 1146, 1148, 1153, 1154, 1155 sont donc débloquées par leur
      seule fusion ; la ligne « → A » de 1155 est corrigée. Aucun code.
    - **n2 — répondue à A** (« Réponses aux demandes reçues ») : `balance`, `bilan`, `comptabilite`, `conseil`
      s'installent par l'offre et `POST /api/v1/installations` dès que le catalogue de la pile les nomme dans
      `INSTALLATION_SERVICES` ; aide de référence : `prospera-recette`, `paquets/recette-croisee/src/moteur.ts`.
      `pile.ts` est à A : B n'y écrit pas.
    - **n3 — faite** : comptabilité #35 (`dev` `e1f68a4`) ; `plan-du-client.socle-spec` attend le plan officiel de
      1142 : racine `521` de 521200, comptes 52 → 5267 du référentiel avant le cabinet et le dossier, 5211 sous le
      préfixe 5211, et `801100` (le compte 80 n'est au plan ni en SN ni en SMT) pour `COMPTE_SANS_RACINE`. Rien n'est
      affaibli : les listes restent exactes, le refus nomme le numéro. Code du service inchangé.
      Preuve : socle `plan-du-client` 16/16 sur pile `grp-b` neuve (image `verification` depuis la branche poussée, 88 s) ; prettier, eslint, `tsc` 0 ; verrou Docker 22:27 → 22:30, rendu ; C et D prévenus.
    - **n4** — **faite le 01/12** (reprise de l'ordre : STORY-1085 fusionnée depuis dans bilan, #205, `dev` `174d6bb`) : catalogue **#113** (`dev` `b9b087f`), `financement` 0.9.0, sha256 sur LF `1eb2b441…bf911` vérifié sur `prospera-stories@72f2191` ; deux lectures de plus (exigences, demandes-pieces/message), aucun droit, aucun fait.
    - **o — faite le 01/12** : même PR catalogue **#113** (`dev` `b9b087f`), `notification` 1.3.0, sha256 sur LF `d5f4aff1…43966` vérifié sur `prospera-stories@118aa67` (identique sur `origin/main`) ; seul `consomme` change (+ `document.commentaire.mentionne@1`). Seuls financement et notification recopiés (garde verte contre `origin/main`, 48 manifestes ; jest manifeste 93/93).
    - **p — faite le 02/12** : catalogue **#116** (`dev` `d944b06`), `financement` 0.10.0, sha256 sur LF `00a70ca2…b04f6` vérifié sur `prospera-stories@c511e85` (fichier identique sur `origin/main`) ; trois lectures de plus (banques/{banqueId}/dossier, /pdf, /xlsx), aucun droit, aucun fait ; seul financement recopié (comptabilité 0.15.0 déjà au catalogue, `origine` = c511e85 ; garde verte contre `origin/main`, 48 manifestes ; jest manifeste 96/96).
    - **q — faite le 02/12** : catalogue **#120** (`dev` `5d51cf6`, `headRefOid` `6a53e27`), `facturation` 1.3.0 (sha256 sur LF `038516a3…7ca8d` vérifié sur `prospera-stories@48d0968`) : `depends` vide, catalogue/pdv/paiement en `enrichiPar`, critères C13 réécrits, aucun droit ; `financement` 0.12.0 (sha256 sur LF `40197797…ab789` vérifié sur `prospera-stories@1cd7feb`, inclut 0.11.0) : + `…/suivi`, `…/suivi/comparatif`, `…/suivi/{banqueId}/conditions`, aucun droit, aucun fait. Seuls ces deux manifestes recopiés (comptabilité 0.19.0 intacte, `origine` = abc1191, fichiers identiques sur `origin/main`) ; garde verte contre `origin/main`, 48 manifestes ; jest manifeste 102/102, tsc, eslint, prettier verts ; ni la garde, ni la spec, ni le graphe n'ont refusé `enrichiPar`. Pas de Docker.

  - **10 — STORY-1156 (01/12) — faite** : les relevés de mobile money, moitié sans opérateur (D-L8-12).
    - **balance #185** (`dev` **`95ce641`**, `headRefOid` `9ed59d5`, arbres identiques après rebase sur `878d7d5`).
      Annonce et fiche avant le code : stories **#1200**. Aucune route, aucun droit, aucun fait, aucune migration ;
      manifeste `balance` inchangé (pas de recopie au catalogue).
    - Profil de relevé **déclaré** (profil d'import `RELEVE`) : `formatDate`, `separateurDecimal`, colonnes `frais` et
      `commissions` (`FORMAT_HORS_CIBLE` hors relevé) ; **retenu par compte** (`profilReleveId`, `profilImportId`
      facultatif, `PROFIL_RELEVE_A_DECLARER`) ; frais et commissions en lignes `FRAIS` / `COMMISSION` ; solde de clôture
      contrôlé (`controleSolde`, non bloquant, écrit sur le lot) ; rapprochement par référence d'abord (`REFERENCE`).
    - **Preuves** : Node 24 307/307 suites, 6 137 tests ; e2e 38 suites, 2 342 tests ; mutation 50/50 ; lint, `tsc`,
      build 0. **Verrou Docker** 23:30 → 23:36 (image `verification` seule), rendu ; C et D prévenus.
    - Décisions D-1156-1 → 10 (D-1156-7 précisé : sans solde déclaré, pas de second avertissement). Ce qui attend les
      relevés réels (geste de l'utilisateur, plan §7 point 4) : les deux profils tout faits, le PDF, la grille des
      frais et la TAF, le rattachement par numéro marchand. « → A » ci-dessous. Rituel : aucune demande neuve à B.


  - **11 — STORY-1158 (02/12) — faite** : le fichier des écritures, et la preuve qu'il est entier (avancée pour 1173 de D).
    - **comptabilité #36** (`dev` **`4052d8c`**, `headRefOid` `8aeafb4`, arbres identiques) ; **catalogue #114** (`dev`
      **`44df58a`**, `comptabilite` 0.14.0 seul ; `financement` 0.10.0 de C non recopié) ; source du manifeste stories
      **#1211** (`main` `61221c3`). Annonce et fiche avant le code : stories **#1209** (`main` `71800b0`).
    - Format `prospera-fichier-des-ecritures` 1.0.0 (CSV UTF-8 avec BOM, `;`, CRLF, RFC 4180, 17 colonnes) et son
      lecteur, réutilisé par l'import de D ; export CSV ou XLSX de l'exercice clôturé, des mois clos ou d'un mois clos,
      gardé (gzip, ajout seul) et retéléchargeable à l'octet ; SHA-256, totaux, tête de la piste ; entrée
      `FICHIER_DES_ECRITURES_EXPORTE` (qui porte l'empreinte), admise sur une chaîne scellée ; preuve en texte, format
      joint. `…/piste/verification` rapproche chaque écriture validée de son entrée (`ECRITURE_ABSENTE`, `_ALTEREE`,
      `_HORS_PISTE`, `derniereDateConnue`). Droit `comptabilite:ecritures:exporter` (servi par D, auth #59).
    - **Preuves** : Node 24 (image `verification`) 100/100 suites, 1 535 tests ; `compose up` sain ; socle `grp-b` :
      `fichier-des-ecritures` 12/12 (repasse après correction du test), `validation` 28/28, `periodes` 15/15, `lettrage`
      26/26, `balance` 18/18 ; mutation 26/26 ; catalogue `manifeste` 94/94, garde rouge sur `financement` seul (attendu) ;
      lint, `tsc` 0.
    - **Verrou Docker** 00:16 → 00:26, 00:26 → 00:29 ; rendu, aucun conteneur `grp-b` ; C et D prévenus. D prévenu de la
      forme (annonce, fusion). Décisions D-1158-1 → 13. FE-163 : écarts 3, 4, 5, 6 répondus. « → A » ci-dessous.
      Rituel : aucune demande neuve à B (la demande « → D » de 1158 servie par D le 02/12).
  - **12 — STORY-1149 (02/12) — faite** : les régularisations de fin de période, et leur contrepassation.
    - **comptabilité #37** (`dev` **`4c97605`**, `headRefOid` `e01932b`, arbres identiques) ; **catalogue #115** (`dev`
      **`b70534f`**, `comptabilite` 0.15.0 seul ; `financement` 0.10.0 de C non recopié) ; source du manifeste stories
      **#1214** (`main` `bfc4f4d`). Annonce et fiche avant le code : stories **#1213** (`main` `c9feff4`).
    - `POST …/regularisations` (quatre natures, `regularisations@1` SN/SMT : 4081/4455, 4181/4435, 476, 477 ; prorata
      des jours, arrondi au franc ; 471 refusé `COMPTE_ATTENTE_INTERDIT`) au brouillard OD, `origine: REGULARISATION`,
      calcul sur l'écriture ; la validation crée la contrepassation au brouillard du lendemain, liée, proposée par la
      machine (`CONTREPASSATION_PROPOSEE`), dans l'exercice suivant au dernier mois ; rapprochement de la facture non
      parvenue (`rapprochements_de_regularisation`) ; `GET …/regularisations` ; ni droit ni fait neuf.
    - **Preuves** : Node 24 103/103 suites, 1 579 tests ; `compose up` sain ; socle `grp-b` : `regularisations` 7/7,
      `validation` 28/28, `ecritures` 19/19, `periodes` 15/15, `instance` 12/12 ; mutation 39/39 ; AC-6 : 13 cas du
      livre joués ou écartés ; catalogue `manifeste` 95/95 ; lint, `tsc` 0.
    - **Verrou Docker** 01:54 → 02:01 ; rendu, aucun conteneur `grp-b` ; C et D prévenus. Décisions D-1149-1 → 17.
      FE-160 : écart 1 et la route des régularisations servis ; « Prospera prépare d'après les factures » nommé pour plus
      tard (D-1149-15). « → A » ci-dessous. Rituel : aucune demande neuve à B.
  - **14 — STORY-1151 (02/12) — faite** : le registre des provisions pour risques et charges.
    - **comptabilité #39** (`dev` **`e366476`**, `headRefOid` `269c8d6`, arbres identiques) ; **catalogue #118** (`dev`
      **`67219cb`**, `comptabilite` 0.17.0 seul ; `financement` 0.11.0 de C non recopié) ; source du manifeste stories
      **#1229** (`main` `0443c4b`). Annonce et fiche avant le code : stories **#1226** (`main` `68f6400`).
    - Registre par dossier (`GET`/`POST /dossiers/{d}/provisions`, `PUT …/{risqueId}` motif exigé, `POST …/fin` motif
      et pièce), versions en ajout seul ; trois conditions, passif éventuel ; `provisions-pour-risques@1` (SN, à valider
      par un expert : 191, 192, 197, 1981, 1988 ; exploitation 6911/7911, financier 6971/7971, HAO 854/864 ; 6971 « HAO »
      du livre non repris) ; `GET …/exercices/{e}/provisions` (besoin, existant, dotation ou reprise, `aRevoir`) ;
      `POST …/provisions/revue` (une décision par risque ouvert, piste `PROVISIONS_REVUES`, dotation et reprise au
      brouillard OD, `origine: PROVISION`) ; la clôture de l'exercice refuse `REVUE_DES_PROVISIONS_MANQUANTE`. Ni droit
      ni fait neuf. **Demande de D servie** (`DemandeDeSaisie.origine`, « Réponses »).
    - **Preuves** : Node 24 107/107 suites, 1 655 tests ; `compose up` sain ; socle `grp-b` : `provisions` 6/6 (chiffres
      de la maquette FE-161 : 950 000 / 400 000), `cloture` 30/30, `instance` 12/12, `depreciations` 5/5, `ecritures`
      19/19 ; mutation 38/38 ; catalogue `manifeste` 98/98 ; lint, `tsc` 0.
    - **Verrou Docker** 04:14 → 04:25, 04:25 → 04:29 ; rendu, aucun conteneur `grp-b` ; C et D prévenus. Décisions
      D-1151-1 → 13. FE-161 : écarts 1 et 4 répondus (fiche). « → A » ci-dessous. Rituel : aucune demande neuve à B hors
      celle de D, placée dans la story par la session de groupe.
  - **15 — STORY-1152 (02/12) — faite** : les travaux d'inventaire, dans l'ordre, avant la centralisation (clôt EPIC-272).
    - **comptabilité #41** (`dev` **`dc8c6e9`**, `headRefOid` `133b5e8`, arbres identiques ; rebasée sur `f3db4eb`, 1173
      de D fusionnée avant) ; **catalogue #119** (`dev` **`4ac99ca`**, `comptabilite` **0.19.0** seul, qui porte aussi
      0.18.0 de 1173 ; `financement` de C non recopié) ; source du manifeste stories **#1234** (`main` `2a5ed2c`).
      Annonce et fiche avant le code : stories **#1231** (`main` `e04d871`).
    - `GET …/exercices/{e}/travaux-inventaire` (huit étapes dans l'ordre, statut, raison, déclaration, écritures liées
      par l'origine, les comptes ou à la main, deux résultats, `complet`, `manquantes`) ; `PUT …/travaux-inventaire/
      {etape}` (déclarée en ajout seul, à la piste `TRAVAIL_D_INVENTAIRE_DECLARE`) ; `POST …/travaux-inventaire/impot`
      (D 891 | 895 / C 441 du montant liquidé lu par l'écran sur `balance-service`, origine `IMPOT`, non corrigeable) ;
      `travaux-d-inventaire@1` (SN) ; la clôture de l'exercice refuse `TRAVAUX_INVENTAIRE_INCOMPLETS`. Ni droit ni fait.
    - **Preuves** : Node 24 114/114 suites, 1 744 tests ; `compose up` sain ; socle `grp-b` : `travaux-inventaire` 4/4,
      `cloture` 31/31, `provisions` 6/6, `ecritures` 19/19, `instance` 12/12 ; mutation 49/49 ; catalogue `manifeste`
      99/99 ; lint, `tsc` 0.
    - **Verrou Docker** 05:30 → 05:42, 05:48 → 05:58 ; rendu, aucun conteneur `grp-b` ; C et D prévenus. Décisions
      D-1152-1 → 10. FE-161 : écarts 4, 5, 6, 8 répondus (fiche). « → A » ci-dessous. Demande (2) de D servie
      (« Réponses »). Rituel : aucune demande neuve à B. **EPIC-272 fini** au tracker (1147 → 1152).
  - **16 — STORY-1157 (02/12) — faite** : les anomalies du journal, par règles (EPIC-118).
    - **comptabilité #42** (`dev` **`e14ab0c`**, `headRefOid` `ed25cf1`, arbres identiques) ; **catalogue #121** (`dev`
      **`859aa73`**, `comptabilite` **0.20.0** seul ; `missions` non recopié) ; source du manifeste stories **#1241**
      (`main` `4f896d5`). Annonce et fiche avant le code : stories **#1237** (`main` `c35d16e`).
    - Catalogue `anomalies-du-journal@1` 1.0.0 (dix règles SN, SMT renvoie à SN ; codes et gravités de la maquette
      FE-163, sources : livre, tableaux 9.2, 9.3, 9.5, 14.3), publié par `GET …/anomalies/regles` ; `GET
      …/periodes/{periode}/anomalies` (sans rien écrire, filtres `gravite`, `etat`) ; levée motivée et remise à
      regarder (`ANOMALIE_LEVEE`, `ANOMALIE_REMISE`, `levees_d_anomalie`) ; la clôture du mois les évalue et scelle
      `anomalies` et `anomaliesOuvertes` à `PERIODE_CLOTUREE`. Ni droit ni fait neuf.
    - **Preuves** : Node 24 116/116 suites, 1 791 tests ; `compose up` sain ; socle `grp-b` : `anomalies` 7/7 (neuve),
      `periodes` 15/15, `controles` 15/15, `instance` 12/12 ; mutation 45/45 (quatre survivants au premier tour, tués
      par quatre cas de plus) ; catalogue `manifeste` 103/103 ; lint, `tsc` 0.
    - **Verrou Docker** 06:54 → 07:09 ; rendu, aucun conteneur `grp-b` ; C et D prévenus. Décisions D-1157-1 → 18.
      FE-163 : écarts 1, 2, 6, 8, 11 répondus (fiche). « → A » ci-dessous. Rituel : aucune demande neuve à B (les
      recopies `financement` 0.11.0 / 0.12.0 de C sont à l'ordre « q »).
  - **33 — STORY-1199 (09/12) — faite** : le registre des consentements (EPIC-157, FR-27 ; AD-13, AD-4, AD-22, AD-37).
    - **plateforme #55** (`dev` **`02fa2a0`**, `headRefOid` `f6758e2`, étiquette **`contrats-agent-v1.10`** reposée sur le
      SHA fusionné), **agent #14** (`dev` **`fdd23f3`**, `headRefOid` `235c782`, **`agent-0.12.0`**), **centrale #15**
      (`dev` **`47b5ebd`**, `headRefOid` `28550d6`), **paiement #138** (`dev` **`6954331`**, `headRefOid` `ab90b7d`),
      **auth #71** (`dev` **`7d4d3c1`**, `headRefOid` `3a19c10`) ; fiche et annonce avant le code : stories **#1411**.
    - Seul le DG enregistré (l'état voulu) consent ou désigne (`CONSENTEMENT_RESERVE_AU_DG`) ; aucun consentement sans la
      clause du contrat client signé (`CLAUSE_ABSENTE`) ; commande `commande-consentement@1` revérifiée (jeton RS256,
      organisation du jeton), une fois, inerte sans JWKS ; **un retrait vide la file d'export `<echange>/exports/<org>/
      <finalite>` avant d'être écrit** (`FILE_EXPORT_VIDEE` puis `CONSENTEMENT_RETIRE`, sinon `RETRAIT_EN_ATTENTE`) ; la
      tête du registre dans l'état de confiance ; la copie complète signée par l'identité mTLS part au contact suivant ; la
      centrale la vérifie par le certificat du contact et la garde (recul, divergence à part ; jamais un refus de contact) ;
      `PUT …/contrat-client` pose le DG et les clauses dans l'état voulu ; sur la plateforme, `paiement.abonnement.contrat.
      signe@1` alimente le registre (signataire = DG). Auth : `PUT /api/v1/interne/organisations/{id}/dirigeant`.
    - **Preuves** : Node 25 plateforme 906/906, agent 294/294, centrale 200/200, paiement 5 312 passés, auth 1 697 passés et
      e2e `dirigeant` 4/4 ; lint, `tsc`, `nest build` verts ; les seuls échecs (paiement, auth) viennent du binaire
      Confluent absent sous Node 25, et l'invariant de câblage, rejoué avec un double du client, est vert ; mutations 20/20
      (agent), 16/17 (centrale, une équivalente), 14/14 (paiement), 7/7 (auth) ; **copie réelle en mTLS sans Docker**.
      Fusion sur preuves locales.
    - **Verrou Docker** : jamais pris (tenu par A en fin de story). Décisions D-1199-1 → 13. Manifeste `paiement` 1.7.0
      (docs), recopié au catalogue. Demandes neuves : aucune. Rituel : aucune demande neuve à B (PRA-09 × 2 et « a » de C
      restent à placer).
  - **36 — STORY-1202 (10/12) — faite** : l'apprentissage garde le consentement ; contributions et modèle commun
    (EPIC-158, FR-28 → FR-31 ; AD-13, AD-14, AD-39). **Lot 8 de B fini (36/36).**
    - **plateforme #58** (`dev` **`42bc813`**, `headRefOid` `4910db4`, étiquette **`contrats-agent-v1.13`** posée sur le
      SHA fusionné), **prospera-apprentissage-service #2** (`dev` **`56ac5d8`**, `headRefOid` `4d89d7a`, **0.2.0**),
      **centrale #18** (`dev` **`3e1c7fb`**, `headRefOid` `93befa4`), **agent #17** (`dev` **`ef6c09d`**, `headRefOid`
      `08b3cda`, **agent-0.15.0**) ; fiche et annonce avant le code : stories **#1420**.
    - Le contact pousse la copie du registre, signée par l'instance (`PUT …/registre`, une fois par copie et toutes les
      24 h). Le service garde la plus récente par rang : il refuse ce qu'elle ne couvre pas, met en quarantaine ce
      qu'une copie ultérieure retire, et ne se fie pas à une copie vue il y a plus de 14 jours. Niveau 2 fermé ;
      `apprentissage-commun` au niveau 3 ; tout export non envoyé et toute table purgés à 30 jours. Le modèle commun
      redescend en artefact signé (usage `modele`), installé en sœur, la précédente intacte.
    - **Preuves** : Node 25 plateforme 963/963, service 16/16, centrale 219/219, agent 346/346 ; `tsc` vert ; mutations
      12/12 (service), 18/22 (agent, 4 équivalentes) ; sans Docker. Fusion sur preuves locales.
    - **Verrou Docker** : jamais pris. Décisions D-1202-1 → 10. Écarts : `contact.openapi.json` 1.11.0, vecteurs du
      modèle dans `vecteurs/modeles/`, `AGENT_MODELES` à l'exécuteur. Demandes neuves : aucune. Rituel : aucune demande
      neuve à B (PRA-09 × 2 et « a » de C, plan SYCEBNL 1230, restent à placer).
  - **35 — STORY-1201 (10/12) — faite** : l'apprentissage, niveau 1 (EPIC-158, FR-28 ; AD-14, AD-13, AD-37, AD-22).
    - **plateforme #57** (`dev` **`9b373b3`**, `headRefOid` `cdec6df`, étiquette **`contrats-agent-v1.12`** posée sur le
      SHA fusionné), **agent #16** (`dev` **`091eb1f`**, `headRefOid` `71744d3`, **agent-0.14.0**), **centrale #17**
      (`dev` **`f29df3e`**, `headRefOid` `7bd2682`), **prospera-apprentissage-service #1** (dépôt neuf, `dev`
      **`9cb6231`**, `headRefOid` `26c1a1b`) ; fiche et annonce avant le code : stories **#1416**.
    - L'exécuteur prépare les lots de la file d'export d'une finalité de niveau 1 consentie : pseudonyme HMAC-SHA256 au sel
      tiré par export, k = 5, morceaux JSONL et manifeste ; table et sel hors de l'échange. Il revérifie la décision du
      DG et lit l'approbation du responsable des données dans l'état voulu (liée au condensat) ; l'état de confiance
      ferme l'envoi. Le contact porte les manifestes signés, range le jeton et envoie en mTLS par morceaux repris ; le
      service vérifie tout hors ligne.
    - **Preuves** : Node 25 plateforme 958/958, agent 340/340, centrale 218/218, service 10/10 ; `tsc` vert ; mutations
      7/7, 4/4, 7/7 ; sans Docker. Fusion sur preuves locales.
    - **Verrou Docker** : jamais pris. Décisions D-1201-1 → 14. Écart : `CONTACT_APPRENTISSAGE` et
      `CONTACT_AC_APPRENTISSAGE` (pas `AGENT_APPRENTISSAGE`), `AGENT_APPRENTISSAGE_PRIVE` à l'exécuteur. Réglages du dépôt
      neuf : la protection de branche n'est pas offerte sur ce plan, le reste est en place. Demandes neuves : aucune.
      Rituel : aucune demande neuve à B (PRA-09 × 2 et « a » de C restent à placer).
  - **34 — STORY-1200 (10/12) — faite** : les indicateurs de niveau 0 (EPIC-157, FR-26 ; AD-9, AD-14, AD-13).
    - **plateforme #56** (`dev` **`d15b4d7`**, `headRefOid` `03c81c4`, étiquette **`contrats-agent-v1.11`** posée sur le
      SHA fusionné), **agent #15** (`dev` **`87ba902`**, `headRefOid` `3c0d35e`, **`agent-0.13.0`**), **centrale #16**
      (`dev` **`79eec47`**, `headRefOid` `18f5dd7`) ; fiche et annonce avant le code : stories **#1413**.
    - `instance.indicateurs` jugé par le schéma fermé `instance-indicateurs@1`, la famille de la source et l'unicité des
      codes : un champ non déclaré, un numéro, un montant ou un nom est écarté, compté et journalisé sans contenu ; le
      dernier instantané par source ; le signal revalidé part à chaque contact ; la centrale garde chaque signal distinct
      (`GET …/instances/{instanceId}/indicateurs`) ; l'exécuteur sert `GET /indicateurs`. Le niveau 0 reste hors du
      registre des consentements et ne porte rien de ce que le registre réserve.
    - **Preuves** : Node 25 plateforme 939/939, agent 327/327, centrale 211/211 ; `tsc` vert ; mutations 19/19 (agent),
      11/11 (centrale) ; **bout à bout réel en mTLS sans Docker** et trois processus réels. Fusion sur preuves locales.
    - **Verrou Docker** : jamais pris. Décisions D-1200-1 → 9. Karapace et la passe Confluent sous Node 24 restent à la
      prochaine pile `grp-b`. Demandes neuves : aucune.
  - **32 — STORY-1198 (09/12) — faite** : le support à distance à la demande (EPIC-154, FR-23 ; AD-20, AD-37, AD-36).
    - **plateforme #54** (`dev` **`de06d16`**, `headRefOid` `ed1cb46`, étiquette **`contrats-agent-v1.9`**), **agent #13**
      (`dev` **`c6f8fff`**, `headRefOid` `6052eb5`, **`agent-0.11.0`**), **centrale #14** (`dev` **`883ae42`**,
      `headRefOid` `81f72fb`) ; arbres identiques ; fiche et annonce avant le code : stories **#1407**.
    - Commande `commande-support@1` (le corps d'AD-37, par l'échange tant que la route de la partie A manque), **jeton
      revérifié par l'agent** (RS256 du JWKS de l'auth du réel, `exp`, `instance:support:ouvrir`) ; sans `AGENT_AUTH_JWKS`,
      **inerte** (`DROIT_INVERIFIABLE`) ; une seule fois par `id`. Tunnel et comptes Money Vibes : deux ouvertures, 2 h par
      défaut, prolongeables (8 h devant soi au plus), fermées à l'échéance (horloge scellée) ou au clic ; comptes fermés par
      défaut. Tunnel : processus `agent-support` (sortant en mTLS, upgrade `prospera-support/1`, trames, une seule cible,
      aucune écoute) ; centrale : certificat jugé avant tout, écoute d'opérateur sur sa boucle locale. Journal : `SUPPORT_*`,
      `COMPTES_MONEY_VIBES_*`, `SUPPORT_SESSION` (opérateur, durée, octets) ; `GET /support`.
    - **Preuves** : Node 25 plateforme 880/880, agent 270/270, centrale 197/197 ; `typecheck` verts ; mutations 27/27 (agent) et 11/11 (centrale), une à une ;
      **tunnel réel sans Docker** (vrai serveur mTLS de la centrale, vraie AC de test, vrais exécuteur et `agent-support`) :
      `DROIT_ABSENT` sans le droit ; relié jusqu'à +2 h ; opérateur `rachid` 25 → 33 octets jusqu'à la cible ;
      `SUPPORT_SESSION` au journal ; fermé à l'échéance des deux côtés ; chaîne intacte, aucun jeton au journal. Fusion sur
      preuves locales.
    - **Verrou Docker** : jamais pris (D-1198-10). Décisions D-1198-1 → 10. Demande « → D » (garde des comptes Money Vibes
      dans `auth-service`, non bloquante ; message à `moneyvibes-apps-d3`). Rituel : aucune demande neuve à B (PRA-09 et
      « a » de C restent à placer).
  - **31 — STORY-1197 (09/12) — faite** : restaurer sans jamais reculer la confiance, et le test mensuel (EPIC-153, NFR-7 ;
    AD-16, AD-35).
    - **plateforme #53** (`dev` **`df47cdf`**, `headRefOid` `39ee658`, étiquette **`contrats-agent-v1.8`**), **agent #12**
      (`dev` **`359fb4a`**, `headRefOid` `c0234f7`, **`agent-0.10.0`**), **centrale #13** (`dev` **`4428b25`**,
      `headRefOid` `98a5074`) ; fiche et annonce avant le code : stories **#1397**.
    - **Preuves** : Node 25 plateforme 864/864, agent 244/244, centrale 191/191 ; `typecheck` verts ; mutations 30/30 et 15/15
      (quatre survivants tués par des cas ajoutés) ; **pile `grp-b-1197` réelle** : test mensuel `REUSSI` (157 = 157, projet
      jetable détruit) ; restauration `RESTAUREE` (157 = 157 après 494, `piece-3` ôtée, minio et écrivain redémarrés, époque
      1, confiance inchangée). Deux essais d'abord en échec (MinIO : pièces du banc en `root`, puis racine du volume
      `0:0 777`) : corrigé par `--no-overwrite-dir` (plateforme `39ee658`). Fusion sur preuves locales.
    - **Verrou Docker** 19:57 → 19:59, 20:11 → 20:13, 20:39 → 20:41 ; rendu, aucun conteneur ni volume `grp-b-1197`.
      Décisions D-1197-1 → 13 (écarts : `DEPUIS_LE_PLAN`, un geste lourd par tour, première mise en place sans capture,
      copie de l'hôte en secours à la centrale). Demandes : aucune.
  - **30 — STORY-1196 (09/12) — faite** : sauvegarder en 3-2-1 (EPIC-153, NFR-7 ; AD-16, AD-35, AD-36).
    - **plateforme #52** (`dev` **`ad3b89a`**, `headRefOid` `d28a578`, étiquette **`contrats-agent-v1.7`**), **agent #11**
      (`dev` **`69c7679`**, `headRefOid` `21cf079`, **`agent-0.9.0`**), **centrale #12** (`dev` **`cbdcd3c`**, `headRefOid`
      `dfb3c9c`) ; arbres identiques ; fiche et annonce avant le code : stories **#1394**.
    - Gabarit : politique `sauvegardes.json` (complète quotidienne, incrément horaire, 7/4/3, réel, volumes de l'état de
      confiance exclus), ses cas `sauvegardes.cas.json`, la capture `sauvegarde.compose.json` (sortie standard ;
      `minio-donnees` et secrets en lecture ; juge `VOLUME_EXCLU`, `CAPTURE_EN_ECRITURE`), volumes `sauvegardes`,
      `sauvegardes-hors-machine`, `cle-sauvegardes`, oplog de 2 h ; `GET /sauvegardes`. Agent `src/sauvegardes/` : écrivains
      suspendus pendant point, Mongo, MinIO ; `PSV1` en flux ; jeu authentifié ; copie hors machine par le contact ; purge
      des deux côtés ; `agent-montage cle-de-secours`. Centrale : base (`VACUUM INTO`) et AC, copie sur l'hôte de la plateforme.
    - **Preuves** : Node 25 plateforme 846/846, agent 223/223, centrale 183/183 ; `typecheck` verts ; mutations 31/31 et
      18/18 (quatre survivants tués par des cas ajoutés) ; **pile `grp-b-1196` réelle** : écrivain `paused` pendant la
      capture ; complète restaurée 94 = insertions de l'oplog jusqu'au point ; incrément 91 dans `]p1, p2]`, 0 hors tranche ;
      MinIO `piece-1` puis `piece-2` seule ; copie hors machine ×2. Fusion sur preuves locales (commentaires sur #52, #11, #12).
    - **Verrou Docker** 15:25 → 15:28 ; rendu, aucun conteneur ni volume `grp-b-1196`. Décisions D-1196-1 → 12 (écarts :
      `*_TROUSSEAU` au lieu de `*_CLE`, nommé par le juge). Nommé : une seule exécution de capture (suspension ~24 s
      aujourd'hui) ; pour 1197 : `lireJeu`, `dechiffrerFichier`, `chaineRestaurable`, la sauvegarde forcée avant `MIGRER_REEL`.
      Rituel : aucune demande neuve à B (celles de PRA-09 et « a » de C restent à placer).
  - **29 — STORY-1195 (09/12) — faite** : fin de maintenance et version figée (EPIC-152, AD-30, FR-32).
    - **plateforme #51** (`dev` **`c6e3217`**, `headRefOid` `35f0add`, étiquette **`contrats-agent-v1.6`**), **agent #10**
      (`dev` **`166d73d`**, `headRefOid` `aecac07`, **`agent-0.8.0`**), **centrale #11** (`dev` **`e19cd76`**, `headRefOid`
      `db56105`) ; arbres identiques ; fiche, annonce et demande à D avant le code : stories **#1392**.
    - 3 ans par majeure jugés à la publication (`422 MAINTENANCE_NON_CONFORME | MAINTENANCE_DIVERGENTE`) ; l'agent : figée
      quand le jour scellé dépasse `miseAJour` de la licence (jamais la plateforme), seuls les correctifs critiques de la
      version du réel, majeure maintenue, avancent, le reste attend `VERSION_FIGEE`, retour jamais bloqué, `/confiance`
      rend `versionFigee` ; la centrale : ni correctif non critique (annonce, livraison, imposition) ni cible plus haute
      (`409 VERSION_FIGEE`) pour une instance figée ; alerte `FIN_DE_MAINTENANCE` au DG et à Money Vibes 90 jours avant.
    - **Preuves** : Node 25 plateforme 833/833, agent 190/190, centrale 162/162 ; `typecheck` verts ; mutations 3/3, 16/16,
      24/24 (deux survivants de l'agent tués par des cas ajoutés ; deux équivalents de la centrale retirés). Sans Docker :
      **verrou non pris**. Fusion sur preuves locales (commentaires sur #51, #10, #11).
    - Décisions D-1195-1 → 10. **Demande à D** : modèle `fin-de-maintenance` (d'ici là `HORS_PERIMETRE`, rejoué ; message à
      D le 09/12) ; `correctif-securite` (1193) toujours ouvert (notification `dev` `087ac2a`). Rituel : aucune demande neuve
      à B (les deux de PRA-09 de C restent à placer).
  - **28 — STORY-1194 (09/12) — faite** : le correctif s'applique seul à 72 heures (EPIC-152, FR-19 ; AD-31, AD-32).
    - **centrale #10** (`dev` **`5477d5f`**, `headRefOid` `0cf4b71`), **agent #9** (`dev` **`6139280`**, `headRefOid`
      `a44a279`, **`agent-0.7.0`**, copie `contrats-agent-v1.5`) ; arbres identiques ; fiche et annonce avant le code :
      stories **#1387**.
    - Centrale : échéance = `prevenuLe` + 72 h ; un seul report (≤ 7 j, avant l'échéance ; route d'opérateur `POST
      …/correctifs/annonces/{id}/report`) ; à l'échéance, le tour impose cible et fenêtre `[échéance, + 30 j[` (reposées
      tant que le correctif n'est pas en service ; jamais à un agent < 0.7.0 ; aucune vague) ; appliqué / revenu lus au
      rapport ; `403 APPELANT_HORS_PERIMETRE` ⇒ `HORS_PERIMETRE`, rejoué. Agent : `correctifs` déposés ; retour au niveau
      de correctif courant ; un correctif ne déplace pas la version d'avant ; en gel, correctif déposé par
      `CORRECTIF_PAR_FICHIER` sans fenêtre ; abandon `CIBLE_CHANGEE` d'un plan qui attend sa date.
    - **Preuves** : Node 25 centrale 150/150, agent 177/177 ; `typecheck` verts ; mutations 26/26 et 22/22 (quatre survivants
      tués par des cas ajoutés). Sans Docker : **verrou non pris**. Fusion sur preuves locales (commentaires sur #10 et #9).
    - Décisions D-1194-1 → 12 ; **D-1194-11** : l'horloge ne part que de `prevenuLe` ; sans le modèle de D, rien ne
      s'applique seul (risque nommé). Demande à D (`correctif-securite`, 1193) toujours ouverte : notification `dev`
      `087ac2a`. Rituel : aucune demande neuve à B.
  - **27 — STORY-1193 (09/12) — faite** : l'artefact de correctif, sans migration (EPIC-152, FR-19 ; AD-30, AD-31).
    - **plateforme #50** (`dev` **`f7957f0`**, `headRefOid` `74eb945`, étiquette **`contrats-agent-v1.5`**), **centrale #9**
      (`dev` **`a7c01ef`**, `headRefOid` `26ef7d1`) ; arbres identiques ; annonce, fiche et demande à D avant le code :
      stories **#1380**.
    - Le correctif est un manifeste `nature: CORRECTIF` (avis, CVSS, faille exploitée, `critique` liée par le schéma à CVSS ≥ 9
      ou exploitée ; `migrer: false` et les migrations de sa base, service par service) ; la CI de publication
      (`scripts/publication.ts`) le refuse avant signature s'il porte une migration, une perte, une majeure hors maintenance,
      deux correctifs d'une majeure… ; la centrale le rejuge (`422 BASE_NON_PUBLIEE | MAJEURE_HORS_MAINTENANCE |
      BASE_SANS_MIGRATIONS | CORRECTIF_AVEC_MIGRATION`), l'annonce par instance (ticket d'appel), envoie l'e-mail au DSI et à
      Money Vibes (`correctif-securite`), date `prevenuLe`, et le rend dans la réponse du contact à un agent ≥ 0.7.0 (1194).
    - **Preuves** : Node 25 plateforme 831/831, centrale 139/139 ; `typecheck`/`tsc` verts ; mutations 18/18 et 19/19 (quatre
      survivants tués par des tests ajoutés). Sans Docker (aucun Nest, dépendance ni Dockerfile) : **verrou non pris**.
    - Décisions D-1193-1 → 9. Demande à D : modèle `correctif-securite` (prise par D le 09/12). Rituel : deux demandes neuves
      de C à B du 09/12 (« b » : `sycebnl@1.0` au cliché du catalogue, 1231 ; le BFF relaie les routes des familles
      `exigences-bancaires-uemoa` et `modele-lettre-mission`, 1265 et 1266) — **à placer par la session de groupe**, non
      servies ici. Poste en veille de ~03:00 à ~10:00 pendant les mutations (horloge sautée : `timeout` négatifs, réseau coupé).
  - **26 — STORY-1192 (08/12 → 09/12) — faite** : désinstaller et réinstaller un module (EPIC-144, FR-39, FR-3 ; C9).
    - **catalogue #135** (`dev` **`f8ce638`**, `headRefOid` `4e4ae8a`), **BFF #51** (`dev` **`9267c55`**, `headRefOid`
      `9cd6bdf`), **recette #42** (`dev` **`0964abc`**, `headRefOid` `faf2ff0`) ; arbres identiques ; annonce et fiche
      avant la fusion : stories **#1347**.
    - `POST /api/v1/desinstallations` (et le `DELETE` de la console pour un module du moteur) : `MODULE_REQUIS_PAR` nomme
      les dépendants ; le droit reste, `REVOKED`, avec configuration et référentiels ; état publié `DESINSTALLE`, les
      gardes refusent ; réinstaller par un plan les retrouve (clef dérivée distincte, D-1192-8) ; `PUT` → `409
      MODULE_DESINSTALLE`. BFF : `POST /api/v1/admin/orgs/{orgId}/desinstallations`, quatre codes relayés.
    - **Preuves** : Node 25 catalogue 1 932/1 933 (3 suites Kafka du poste), BFF 839/839 et e2e 186/186 ; Node 24
      1 943/1 944 (`src/openapi.spec.ts` rouge sur `dev` aussi : `test/` absent de l'étage) ; mutation 17/17 ; socle 10/10 ;
      recette `comptabilite` **7/7** sur pile `grp-b-recette` (désinstaller par le BFF, garde 403, réinstaller, écriture
      retrouvée). Garde des manifestes contre `main` : `missions` 0.6.0 seul rouge (1184 de C, recopie à venir).
    - **Verrou Docker** 13:49 → 14:12, 15:15 → 16:15 (pile coupée pendant la construction), constructions par lots
      17:33 → 18:01, 22:52 → 23:13, 23:16 → 23:19, 23:50 → 23:51, 23:58 → 00:08, recette 00:43 → 00:54 et 00:58 → 01:08
      (09/12) ; rendu, aucun conteneur `grp-b`. ⚠ Deux reprises de trop (23:19, 00:58 : passe relancée par erreur, sans les
      3 min ; la seconde avant le tour promis à D). Décisions D-1192-1 → 13 ; Q-B-L8-4 au PO. Aucune demande aux autres
      groupes.
  - **25 — STORY-1191 (08/12) — faite** : superviser le parc (EPIC-148, FR-16 ; AD-9, AD-10, AD-40, SM-3).
    - **plateforme #48** (`dev` **`8bba39b`**, `headRefOid` `98d43fc`, étiquette **`contrats-agent-v1.4`**) et **#49**
      (`dev` **`7b6fd11`**, `headRefOid` `27d5b06`, étiquette **`contrats-agent-v1.4.1`**, D-1191-11), **agent #8**
      (`dev` **`73b9e5a`**, `headRefOid` `30330bb`, `agent-0.6.0`), **centrale #8** (`dev` **`7bd01fc`**, `headRefOid`
      `ebe6538`) ; arbres identiques ; annonce et fiche avant le code : stories **#1330**.
    - Parc (`GET /api/centrale/v1/parc`, voyants), alertes `AGENT_MUET` (J+7, horloge de la centrale, un rejeu n'est pas
      un contact), `CENTRALE_MUETTE` (jugée par l'agent après 24 h d'échecs, reprise du contact toutes les heures),
      `ECART_SONDE` ; envois au DSI et à Money Vibes par la route directe de notification-service ; sonde SM-3 et santé.
    - **Preuves** : Node 25 plateforme 786/786, agent 164/164, centrale 131/131 ; Node 24 (étage `verification`) agent
      164/164, centrale 131/131 ; mutation 20/20 ; pile `grp-b` : parc, tour à J+8 (deux envois reçus par un témoin de
      notification-service, rejeu sans effet), centrale muette (horloge scellée), sonde contre un vrai Docker. ⚠ Un essai
      sur trois sans l'alerte `CENTRALE_MUETTE` en 150 s (sorties écrasées, cause non établie ; piste dans la fiche).
    - **Verrou Docker** 12:06 → 12:11, 12:24 → 12:26, 12:28 → 12:31 (08/12) ; rendu, aucun conteneur `grp-b`. Poste
      redémarré à 11:13 pendant l'attente du verrou (C, puis D). Décisions D-1191-1 → 11. Demande à D servie
      (notification #106). Rituel : aucune demande neuve à B.
  - **24 — STORY-1190 (07/12 → 08/12) — faite** : monter une instance sur site (EPIC-148, FR-25 ; première du moteur).
    - **plateforme #47** (`dev` **`5424232`**, `headRefOid` `761aa43`, étiquette **`contrats-agent-v1.3`**), **centrale #7**
      (`dev` **`564ea16`**, `headRefOid` `283b31a`), **agent #6** (`dev` **`bab5b07`**, `headRefOid` `2adce26`,
      `agent-0.5.0`) ; arbres identiques ; annonce et fiche avant le code : stories **#1313**.
    - Gabarit Compose `gabarits/instance/` (agent : Traefik seul à publier le 443 de l'adresse locale, exécuteur seul au
      socket Docker, contact seul à sortir ; espace : socle sans port publié, secrets en fichiers) et son juge (19 gabarits
      fautifs vus) ; montage (refus, secrets, clé ECDSA P-256, certificat par le jeton, confiance, bilan) ; AC d'enrôlement,
      jeton à usage unique, contact en mTLS (`CENTRALE_CONTACT=mtls`).
    - **Preuves** : Node 25 plateforme 777/777, centrale 110/110, agent 154/154 ; Node 24 (étage `verification`) vert hors
      le test d'étiquette (copie de branche) ; mutation 26/26 (25 au premier tour ; le survivant — un magasin sans montage — tué par un test ajouté : agent **#7**, `dev` `9d308f5`) ; pile `grp-b` : refus réel (mémoire, disque non chiffré),
      montage, rejeu du jeton 401, `DEJA_MONTEE`, contact mTLS, bilan `MONTEE`, Mongo authentifié par ses secrets, balayage
      `AUCUN_PORT_ENTRANT` (témoin vu).
    - **Verrou Docker** 00:35 → 00:46, 01:11 → 01:38, 09:56 → 10:07 (08/12) ; rendu, aucun conteneur `grp-b`. Verrou de C
      tenu de 01:42 à ~09:55 (poste en veille ?) : signalé à C (5b), rendu. Décisions D-1190-1 → 12 ; Q-B-L8-3 (configuration
      minimale) au PO. Rituel : aucune demande neuve à B ; « x » servie à part.
  - **23 — STORY-1145 (07/12) — faite** : la paie clôturée propose l'écriture de paie du mois (clôt EPIC-271).
    - **comptabilité #51** (`dev` **`faa9adf`**, `headRefOid` `97e923d`, arbres identiques ; #50 fermée, branche rebasée
      sur `dev` `1dfda5b` et poussée sous `MNV-1145-b`) ; **catalogue #131** (`dev` **`3c09576`**, `comptabilite`
      0.22.0, `paie` 0.3.0 — demande « u » —, `paiement` 1.6.0 — demande « w », 1211 fusionnée, paiement #133) ;
      annonce, fiche et source du manifeste avant la fusion : stories **#1303** (`main` `b8e963c`).
    - `paie.periode.cloturee@1` (C, 1092) consommé, copie à l'octet (sha256 `20496c9a…`) ; un fait gardé par période ;
      écriture OD au dernier jour de la période (6611/6612/6617, 6641 ; 422 et 4211 au tiers collectif « Personnel
      (paie) », 4311/4312/4313, AMU 4333, 4472, 781 ; retenues diverses à choisir) ; table `imputation-des-flux@1` SN v5 ;
      validation refusée si charges 66 ≠ coût employeur (422 `PAIE_ECART_LIVRE`) ; cas de référence de 1092 au franc près.
    - **Preuves** : Node 24 125/125 suites (1 921) ; socle `grp-b` : `flux-paie` 6/6, `flux` 13/13, `flux-paiement` 8/8,
      `flux-immobilisations` 4/4, `tiers` 27/27, `validation` 28/28 ; `compose up` sain (image `runtime`) ; mutation
      29/29 ; lint, `tsc`, cliché OpenAPI. CI GitHub : `startup_failure` sur #51 (hors de B), preuves rejouées sous Docker.
    - **Verrou Docker** 19:08 → 19:23, 19:57 → 20:12, 22:12 → 22:19 (flux-paie 6/6 sur 97e923d) ; rendu, aucun conteneur `grp-b`. **Verrou orphelin** 20:25 → 21:56 (coupure réseau de la sous-session avant le lancement du script ; aucun conteneur ; rendu par la session de groupe). Décisions
      D-1145-1 → 12. FE-159 : écarts 1, 2 et `PAIE_ECART_LIVRE` répondus (fiche). « → A » : types à générer (FE-159).
      Rituel : aucune demande neuve à B ; C prévenu des recopies.
  - **22 — STORY-1164 (06/12 → 07/12) — faite** : le reporting du mois en une page (clôt EPIC-276).
    - **comptabilité #47** (`dev` **`6891c62`**, `headRefOid` `f4c837a`) et **#48** (`dev` **`f12af96`**, `headRefOid`
      `8b47d61`), arbres identiques ; **catalogue #130** (`dev` **`37a821e`**, `comptabilite` 0.21.0 seul ; `paie` non
      recopié) ; annonce, fiche et source du manifeste avant la fusion : stories **#1295** (`main` `c6f9054`). Reprise
      après une coupure réseau (06/12) et la limite hebdomadaire (07/12).
    - Un mois **clos** seulement (409 `PERIODE_NON_CLOSE`), tout recalculé : SIG (`XB`, `XA`, `XC`, `XD`, `XI`) du mois et
      du cumul par la copie épinglée de la table de passage de `bilan-service` (AC-4 : fixture produite par son code,
      mêmes sorties sur deux balances), N-1 s'il est clos, trésorerie nette et prévision 30/60 j (restes non lettrés
      clients et fournisseurs), délais (`enJours` de 461, assiettes TTC mesurées), échéances de `fiscal-service` au jeton
      du membre (`INDISPONIBLE` sans tomber), mot du cabinet (collaborateur), trois messages ; envoi (associé) : PDF figé,
      fait `comptabilite.reporting.envoye` v1, rangement GED (`A_RANGER` sans jeton de service).
    - **Preuves** : Node 24 123/123 suites (1 843) ; socle `reporting` 7/7, `tiers` 27/27, `caisse` 17/17 ; CI GitHub
      verte (#47, #48) ; mutation 21/21 ; `compose up` sain (image `runtime`) ; lint, `tsc` 0.
    - **Verrou Docker** 06/12 22:27 → 22:38, 07/12 18:06 → 18:17 ; rendu, aucun conteneur `grp-b`. Décisions
      D-1164-1 → 13. « → D » et « → A » ci-dessous ; D-1185-12 marquée servie. Rituel : aucune demande neuve à B.
  - **21 — STORY-1163 (02/12) — faite** : le résultat fiscal et la liquidation de l'IS dans la liasse figée (clôt EPIC-275).
    - **bilan #212** (`dev` **`cb4f08a`**, avec `7e0ad35` ; `headRefOid` `cdebf5c`, arbres identiques) ; annonce et
      fiche avant la fusion : stories **#1280** (`main` `f33ebd1`). Dossier de B seulement ; C prévenu de la fusion (5b).
    - AC-1 : `fiscal-service` ne remplissait pas ces feuilles (`NON_MODELISEE`) ; la liasse les porte désormais. Au
      figement, lecture de `balance-service` au jeton du membre (`resultat-fiscal`, `liquidation`, bornes de
      l'exercice) ; `liasse.etatsFiscaux` scellé (empreinte) : postes `RESULTAT_FISCAL` / `LIQUIDATION_IS` du
      référentiel, synthèse, source ; contrôles bloquants ⇒ `422 ETATS_FISCAUX_INCOHERENTS` (AC-3 :
      `RESULTAT_FISCAL_ARTICULE`), `IMPOT_COMPTABILISE` informatif (D-1152-7) ; refus nommé (TPU…) ⇒ `NON_PRODUITS` ;
      panne ⇒ `503`. Contenu adressé : `etats`, `controles`, bloc `etatsFiscaux` ; note de la DTO retirée (AC-4).
      Déductibilité des provisions (D-1151-11) : cases 20 / 90 de balance, report du registre nommé pour plus tard.
    - **Preuves** : Node 24 411/411 suites, 15 387 tests ; e2e 53/53 (4 066) ; mutation 27/27 ; `compose up` sain
      (image `runtime`) ; lint, `tsc` 0.
    - **Verrou Docker** 16:07 → 16:14, 16:26 → 16:49 ; rendu, aucun conteneur `grp-b`. Décisions D-1163-1 → 11.
      « → C » ci-dessous. Rituel : aucune demande neuve à B (les recopies `financement` de C sont à l'ordre « q »).
  - **20 — STORY-1162 (02/12) — faite** : les recommandations au client et le contrôle interne (clôt EPIC-274).
    - **balance #191** (`dev` **`694091e`**, `headRefOid` `704c17c`, arbres identiques) ; **catalogue #127**
      (`dev` **`85db8a8`**, `balance` 1.5.0 seul ; `paie` 0.2.0 de C non recopié) ; annonce, fiche et source du manifeste
      avant le code : stories **#1270** (`main` `793bd42`).
    - Grille `controle-interne@1` 1.0.0 (`GET /controle-interne/grille`) : les douze questions du modèle 49, réponse
      attendue par question (CI-01 « la même personne saisit et paie ? » attend Non : défaut du modèle non repris, cas
      de test) ; `PUT …/controle-interne/{code}` (OUI | NON | PARTIEL ; non conforme ⇒ observation toute écrite, redevenue
      conforme ⇒ RETIREE) ; observations (`GET`/`POST`/`PUT …/observations`, `POST …/observations/anomalies` : anomalies
      ouvertes de 1157 lues à la comptabilité, mois 12, jeton du membre) ; suivi de N-1 ; lettre (`GET`/`POST …/lettre`,
      `GET …/lettre/{v}/pdf`, `POST …/lettre/{v}/ranger`) : PDF figé, SHA-256 des octets, versions, périmée, rangée à la
      GED (`NOTE_DE_SYNTHESE`, fonds qui couvre la clôture ; un échec se lit dans la version). Aucun droit, aucun fait.
    - **Preuves** : Node 24 (étage `verification`, sur `704c17c`) 320/322 suites (2 sautées), 6 522 tests — les invariants de câblage et de portée compris ; e2e (Node 25) 42 suites, 2 569 tests ; unitaires de 1162 : grille et règles 28, service en mémoire 24, adaptateurs de la comptabilité et de la GED et PDF 43, e2e des routes 15 ; `compose up` sain (image `runtime`, sans la surcharge de développement dont la compilation en « watch » a dépassé 5 min sur le poste chargé), routes neuves montées (401) ; mutation : 51 mutants, 51 tués (4 survivants au premier tour : 3 tués par 3 cas, 1 mutant mal visé — un commentaire — revisé et tué) ; catalogue `manifeste` 108/108, garde contre main : aucune divergence sur `balance` (rouge sur `paie` seul, 0.2.0 de C non recopié) ; lint, `tsc`, `nest build` 0 ; CI GitHub verte.
    - **Verrou Docker** 13:40 → 13:59, 14:16 → 14:21 ; rendu, aucun conteneur `grp-b`. Décisions D-1162-1 → 13. FE-164 : écarts 1, 8, 9,
      10, 11 répondus (fiche). « → A » et « → D » ci-dessous. Rituel : aucune demande neuve à B (1173 de D servie).
  - **19 — STORY-1161 (02/12) — faite** : le programme de travail de la clôture du dossier (EPIC-274).
    - **balance #190** (`dev` **`e1b9ff7`**, `headRefOid` `1dfccfd`, arbres identiques). Annonce et fiche
      avant le code : stories **#1262** (`main` `8659836`). Manifeste `balance` inchangé (D-1161-12) : pas de recopie.
    - Référentiel `programme-de-travail@1` 1.0.0 (donnée versionnée vérifiée au chargement, `GET
      /programme-de-travail/referentiel`) : 35 travaux annuels relus des 50 points du livre (non repris : 1, 5 ; le 48
      est « terminer »), 20 contrôles mensuels publiés, non instanciés ; `GET …/exercices/{e}/programme` (n'écrit rien ;
      échéances depuis la clôture ou la date de dépôt lue au paquet, ramenées au dépôt), `PUT …/programme/{code}`
      (`NOTE` | `PIECE_GED` vérifiée | `CONTROLES_DU_MOIS` lus à la comptabilité, mois 12, jeton du membre ; revue et
      feuilles automatiques), `PUT …/{code}/responsable` et `POST …/terminer` (associé ; figé, empreinte), `GET
      /programme-de-travail/portefeuille` (avancement, charge par responsable). Collection `programmes_de_travail` (36
      objets d'export). Aucun droit, aucun fait.
    - **Preuves** : Node 24 (étage `verification`, sur `289c7fa`) 315/315 suites (2 sautées), 6 423 tests — les invariants de
      câblage et de portée compris ; e2e (Node 25) 41 suites, 2 493 tests ; unitaires du programme 91 (référentiel,
      échéances, avancement, geste ; service en mémoire) et de l'adaptateur de la comptabilité ; `compose up` sain (délai de
      démarrage à 5 min par la surcharge de 1160), routes neuves montées (401) ; mutation : 44 mutants, 42 tués (4 survivants
      tués par 4 cas), 2 équivalents (dont un retiré du code) ; lint, `tsc` 0 ; CI GitHub verte.
    - **Verrou Docker** 12:27 → 12:36, 12:37 → 12:41 ; rendu, aucun conteneur `grp-b`. Décisions D-1161-1 → 13. FE-164 : écarts 1,
      6, 8, 11 répondus (fiche). « → A » ci-dessous. Rituel : aucune demande neuve à B (les ordres « r » et « t »,
      tenus par une autre sous-session, sont servis).
  - **18 — STORY-1160 (02/12) — faite** : la justification des comptes, feuille par feuille (EPIC-274).
    - **balance #188** (`dev` **`14be042`**, `headRefOid` `b873592`, arbres identiques) ; **catalogue #124**
      (`dev` **`f0d2f67`**, `balance` 1.4.0 seul ; `missions` et `paie` non recopiés) ; annonce, fiche et source du manifeste avant
      le code : stories **#1248** (`main` `2178d97`).
    - **Vérification laissée par 1159** : `portee-cabinet.invariant` sous Node 24 (image `verification`) sur `dev`
      `6028cdd` : **vert** (5/5), aucun correctif.
    - Dix feuilles par cycle (préfixes, le plus long l'emporte ; classes 6 à 9 sans feuille) sur la balance de référence
      validée ; `PUT …/elements` (pièce de la GED vérifiée au **jeton du membre**, rapprochement, tableau importé),
      `preparer` (écart nul ou expliqué), `revoir` (une autre personne ; figée, empreinte SHA-256), `renvoyer` ; une
      autre balance de référence rend la feuille « périmée » ; structure de N-1 reconduite ; `GET
      /justification/portefeuille` (portée). Collection `feuilles_justification` (35 objets d'export). Aucun droit.
    - **Preuves** : Node 24 (étage `verification`) 311/312 suites, 6 286 tests — le seul rouge, `export-balance.cout` (rapport
  de temps sous charge), rejoué vert ; l'invariant de câblage, rouge à la première passe (`ReadModelsModule` manquant),
  corrigé et vert ; e2e 40 suites, 2 442 tests ; `compose up` sain (délai de démarrage porté à 5 min par un fichier
  de surcharge de la preuve), routes neuves montées (401) ; mutation 51/51 (4 survivants tués par 4 cas) ; catalogue
  `manifeste` 105/105 ; lint, `tsc` 0 ; CI GitHub verte.
    - **Verrou Docker** 09:22 → 09:37, 10:37 → 10:48, 10:49 → 10:51 ; rendu, aucun conteneur `grp-b` ; C et D prévenus. Décisions D-1160-1 → 14
      (D-1160-14 : la revue analytique de 1159 entre aussi en `routesLectureSeule`). FE-164 : écarts 1, 3, 4, 5, 8, 10
      répondus (fiche). « → A » et « → D » ci-dessous. Rituel : demande de C (STORY-1089, recopie de `missions`,
      « groupée avec 1160 ») **non servie ici** (consigne de la session de groupe : balance seul) ; garde des manifestes
      rouge sur `missions` seul (source sans copie).
  - **17 — STORY-1159 (02/12) — faite** : la revue analytique d'une balance contre N-1 (ouvre EPIC-274).
    - **balance #186** (`dev` **`6028cdd`**, `headRefOid` `0e09bfd`, arbres identiques). Annonce et fiche avant le code :
      stories **#1244** (`main` `cd466b7`). Manifeste `balance` inchangé : pas de recopie au catalogue.
    - Module `revision` : `GET …/exercices/{e}/revue-analytique` (N validée, N-1 de référence ; soldes signés, variation,
      nature, double seuil du générateur FE-164 ; n'écrit rien), `PUT …/explications/{compte}`, `POST …/terminer` (422
      `EXPLICATIONS_MANQUANTES`, puis figée avec les balances et l'empreinte ; 409 `REVUE_TERMINEE`), seuils du dossier
      (`PUT`/`DELETE`, l'associé) et du cabinet (`GET`/`PUT /revue-analytique/seuils`) ; 15 % et 0,5 % du chiffre
      d'affaires de la liquidation, à valider par un expert. Deux collections, au plan d'effacement et d'export (34).
    - **Preuves** : Node 24 308/309 suites, 6 184 tests (invariant de portée corrigé dans `0e09bfd`, vert) ; e2e 39
      suites, 2 390 tests ; `compose up` sain, routes montées ; mutation 40/42 (deux équivalents) ; lint, `tsc`, build 0.
    - **Verrou Docker** 08:14 → 08:23 ; rendu, aucun conteneur `grp-b` ; C et D prévenus. Décisions D-1159-1 → 14.
      FE-164 : écarts 1 et 2, questions 1 et 3 répondus (fiche). « → A » ci-dessous. Rituel : aucune demande neuve à B.
  - **13 — STORY-1150 (02/12) — faite** : la dépréciation des créances clients par ancienneté.
    - **comptabilité #38** (`dev` **`000cea5`**, `headRefOid` `c9f3d4a`, arbres identiques) ; **catalogue #117** (`dev`
      **`ced1bfe`**, `comptabilite` 0.16.0 seul ; `financement` 0.11.0 de C non recopié) ; source du manifeste stories
      **#1223** (`main` `91f87ce`). Annonce et fiche avant le code : stories **#1220** (`main` `32340b8`).
    - Barème du cabinet (`GET`/`PUT /cabinet/depreciations/bareme`, `depreciations-des-creances@1` SN, à valider par un
      expert ; l'associé le règle), procédure d'un client (cas par cas) ; `GET …/depreciations/creances` : calcul par
      client sur la base HT (TVA lue sur l'écriture de la facture), crédits non lettrés imputés (même référence, puis la
      plus ancienne), existant des écritures validées ; `POST …/proposition` : dotation D 6594 / C 4912, reprise D 4912 /
      C 7594, reclassement D 4162 / C 411x, au brouillard OD, `origine: DEPRECIATION` ; `POST …/{tiersId}/irrecouvrable`
      (6511, TVA déclarée, reprise ; motif et pièce). Aucun droit neuf, aucun fait.
    - **Preuves** : Node 24 105/105 suites, 1 612 tests ; `compose up` sain ; socle `grp-b` : `depreciations` 5/5,
      `ecritures` 19/19, `instance` 12/12, `regularisations` 7/7 ; mutation 59/59 ; cas du livre (1 382 500 TTC,
      1 171 611 HT) ; catalogue `manifeste` 97/97 ; lint, `tsc` 0.
    - **Verrou Docker** 03:08 → 03:18 ; rendu, aucun conteneur `grp-b` ; C et D prévenus. Décisions D-1150-1 → 13.
      FE-161 : écarts 1 → 4 et 7 répondus (fiche). « → A » ci-dessous. Rituel : demande neuve de C (STORY-1107,
      « À B : recopie de `financement` 0.11.0 au catalogue ; réponse sur l'unité appliquée »), **ouverte, à placer par
      la session de groupe** (D-L8B-2).
  - **s — demande de C pour STORY-1090 (02/12) — faite** : la Créance au créancier « cabinet » dans
    `prospera-paiement-service` (plan §6, l. 425 ; FE-144 écart 1).
    - **paiement #129** (`dev` **`37b39dc`**, `headRefOid` `61f6897`, arbres identiques) ; **comptabilité #43** (`dev`
      **`d52cb92`** : copie du schéma `affecte@1` recopiée, `HONORAIRE` lu et ignoré) ; **catalogue #122** (`dev`
      **`290e65e`** : `paiement` 1.5.0 seul ; `balance` de 1160 et `missions`, l'ordre « r », ne sont pas recopiés) ;
      annonce et fiche avant la fusion : stories **#1252** (`main` `7d5d9d9`).
    - **Preuves** : Node 24, étage `verification` : 358/358 suites, 4 945 tests. Node 25 : `src/application/honoraires`
      71 tests ; e2e du lien 17/17 (la preuve de sécurité : compte de Money Vibes ou d'un autre cabinet ⇒ 422, champ
      bénéficiaire ⇒ 400, jeton d'un autre cabinet ⇒ 404, sans module ⇒ 403, aucune demande émise). Mutations
      manuelles 20/20. Pile `grp-b` (976) : `compose up` sain ; recette `scripts/recette/1090/` 26/26 ; `test:schemas`
      25/25 (au premier passage, un délai dépassé au réveil de Karapace, voir « Pièges ») ; conformité 9/9 suites,
      51 tests. Lint des fichiers touchés et `nest build` : 0. Comptabilité `src/flux` : 182 tests.
    - **Verrou Docker** 10:10 → 10:16 et 10:19 → 10:25 ; rendu, aucun conteneur `grp-b`.
    - **Précisions de C (02/12), appliquées avant la fusion** : l'`encaissementId` porte déjà `missions:<uuid>` et est
      repris tel quel ; `factureId`, `avoirId` et `dossierId` sont des ObjectId. Schémas copiés de cabinet-service
      `3730fcd`. C a été prévenu (PR, SHA, (a), (b)) ; une demande va à D (« Demandes »).
    Relu sur `origin/dev` `8d63568` : la source `FACTURE` (`SOURCES_SERVIES`, `OuvrirLaCreance`,
    `ReduireLaCreanceParLAvoir`, `paiement.encaissement.affecte@1` de 1144). Décisions :
    - **D-1090B-1** — `HONORAIRE` déclarée et servie, module `MISSIONS` (déduit, jamais reçu) ; clef
      `<orgId>|MISSIONS|HONORAIRE:<factureId>`. `missions.facture.emise@1` l'ouvre par `OuvrirLaCreance` (même rejeu sans
      effet, mêmes refus ignorés et journalisés) : `orgId` = `organisationId` (le cabinet), `tiersId` = `dossierId`,
      `perimetre` du fait, montant = `netAPayerMineur`, `echeanceLe`, libellé = `numero` ; net 0 ⇒ aucune Créance
      (`SANS_CREANCE`). Le `tiersId` du fait n'est pas lu (le tiers est le dossier, demande de C).
    - **D-1090B-2** — `HONORAIRE` ne s'ouvre que par son fait : `PUT /creances/sources/HONORAIRE/{id}` rend
      `422 SOURCE_OUVERTE_PAR_SON_FAIT` (`SOURCES_OUVERTES_PAR_LEUR_FAIT`).
    - **D-1090B-3** — `missions.avoir.emis@1` passe par `ReduireLaCreanceParLAvoir`, généralisé par la source : le
      registre des avoirs range `reductionCreanceMineur` (pas le TTC), rang 1, cumul = max(TTC, réduction) ;
      réduction 0 ⇒ rien d'inscrit. `paiement` ne crée aucun crédit du tiers (C garde `creditGenereMineur`). Un avoir
      avant sa facture est inscrit et compté à la naissance (D-1136-4). Reste nommé : si `paiement` a reçu par un lien
      un paiement que C ne connaissait pas encore, l'excédent apparaît en trop-perçu dans `paiement`.
    - **D-1090B-4** — `missions.encaissement.saisi@1` ⇒ encaissement **certain** : preuve neuve `SAISIE_DU_CREANCIER`
      (le créancier atteste avoir reçu ; l'état `CONFIRME` se DÉRIVE de la preuve, `origine` `DECLARE`), sans
      encaisseur, sans validation, sans délai ; clef = l'`encaissementId` de C **tel quel** (il porte déjà
      `missions:<uuid>`, précision de C du 02/12 ; rangée aussi dans `cleDeclaration` :
      l'index unique partiel de l'origine `DECLARE` l'exige) ; moyens `ESPECES` | `CHEQUE` | `VIREMENT` ; avant sa
      Créance, inscrit sous la clef calculée et compté à la naissance ; la `reference` (texte libre) n'est lue nulle
      part, `paiementId` va au journal d'audit seulement. Le dernier paiement publie `paiement.creance.soldee`.
    - **D-1090B-5** — il est republié dans `paiement.encaissement.affecte@1` (avec `paiement.encaissement.constate`) :
      `encaissementId` = celui de C, inchangé (`missions:<uuid>` ; **C reconnaît le sien et ne l'impute pas deux
      fois**), `source` `HONORAIRE`, `sourceId` = `factureId`, `origine` `DECLARE`, `origineAffectation`
      `MANUELLE` (la répartition a été décidée par l'associé), `moyen`. Aucune valeur d'énumération neuve hors `source`.
    - **D-1090B-6 — réponse (a)** — la route du lien exige **`paiement:demande:emettre`** (droit existant : c'est une
      demande de paiement) et **le module `paiement` installé chez le cabinet** (gate de la classe : droit d'usage
      `ACTIVE` et KYC approuvé ; sinon `403 PAIEMENT_NOT_ENTITLED` ou `KYC_NOT_APPROVED`) : comptes d'encaissement,
      vérification chez le fournisseur et KYC du bénéficiaire sont à `paiement`. **La liste
      `GET /api/v1/comptes-encaissement` reste sous `paiement:compte:administrer`** (elle montre l'adresse de
      notification et les termes des clefs). Aucun droit neuf ; **→ D** : attribuer ces deux droits existants aux
      rôles du cabinet (associé : `demande:emettre` ; administrateur du cabinet : `compte:administrer`) s'ils ne les
      ont pas. Les faits, eux, n'exigent rien (D-976-3) : la Créance d'honoraires existe même sans le module.
    - **D-1090B-7** — sécurité du lien : organisation = celle du jeton ; Créance relue par `(orgId, HONORAIRE,
      factureId)` (`404 CREANCE_INTROUVABLE` sinon, jamais `403`) ; compte relu par le **couple (compte, organisation)**
      — un compte d'une autre organisation, Money Vibes comprise, et un compte inconnu rendent le même
      `422 COMPTE_NON_AUTORISE` ; organisation sans compte : `409 COMPTE_ENCAISSEMENT_ABSENT` ; aucun champ bénéficiaire
      (le `ValidationPipe` refuse tout champ inconnu, `400`) ; bénéficiaire = identité projetée de l'organisation du
      jeton (`EmettreLaDemande`). `payeur` facultatif (`nom`, `telephone`, `courriel`) ; à défaut, le numéro de facture.
    - **D-1090B-8 — réponse (b)** — oui : la Créance tient plusieurs encaissements (registre par Créance ; reste dû =
      origine − avoirs − encaissements certains). Le lien demande au plus le reste dû certain relu juste avant
      (`422 MONTANT_SUPERIEUR_AU_RESTE_DU` au-delà, `409 CREANCE_SOLDEE` à 0 ou close) ; plusieurs liens partiels
      peuvent se suivre ; chaque paiement par lien publie son `affecte@1` (`NOTIFICATION`, source `HONORAIRE`). Reste
      nommé : deux liens ouverts ensemble peuvent dépasser le reste dû ; l'excédent devient trop-perçu (comme `FACTURE`).
    - **D-1090B-9** — le compte choisi est figé sur la demande (`compteDeDestinationId`, champ facultatif de
      `demandes`) et `CompteDeLaDemande` le relit par le couple au lieu du défaut pays × devise. Un compte non vérifié
      n'est pas refusé à l'émission (comme toute émission) ; la poussée le refuse (`COMPTE_NON_VERIFIE`).
    - **D-1090B-10** — les trois schémas de C copiés à l'octet dans `contrat/consommes/` : d'abord de la branche
      `MNV-1090` `2563628`, puis vérifiés identiques à `prospera-cabinet-service@3730fcd` (1090 de C fusionnée, #2),
      noté comme origine (ORIGINE épinglée, sha256) ; les faits des tests y sont conformes. `factureId`, `avoirId`, `dossierId` sont des ObjectId (précision de C) : un fait qui en dévie est
      illisible ; `{factureId}` de la route : `400 CREANCE_INVALIDE`. `missions` au catalogue : ordre « r », à part.
    - **D-1090B-11** — Karapace : l'ajout d'une valeur d'énumération est BACKWARD (`test:schemas` contre les versions de
      1144 et 1136). Consommateurs relus : comptabilité (1144) ignore toute source autre que `FACTURE`
      (`SOURCE_NON_TENUE`, chemin existant ; sa copie épinglée du schéma est recopiée) ; `ventes`/facturation écarte
      toute source autre que `FACTURE` ; `ventes`/commande (crédit) et le paquet `encours` lisent la source comme une
      chaîne, par organisation (un cabinet n'a ni commande ni encours) ; recouvrement, croissance, pilotage : déclarés
      au manifeste seulement.
  - **r — STORY-1089 → 1091 de C (02/12) — faite** : catalogue **#125** (`dev` **`888b25a`**, `headRefOid` `238becf`,
    arbres identiques) : `missions` **0.2.0** (source `dd43ec0`, sha256 LF `e379f93f…bf9d6279`) et `paie` **0.1.0**
    (source `566a792`, sha256 LF `e60d5505…e850bc948`) vérifiés, recopiés depuis `prospera-stories@c870498` ; aucune
    version plus récente sur `main`. Garde contre main à jour : rouge avant (missions, paie sans copie), **verte, 50
    manifestes** après. Jest Node 25 : `manifeste` 107/107, specs lisant les copies 122/122. Sans Docker. C prévenu.
  - **t — STORY-1185 de D (02/12) — faite** : catalogue **#126** (`dev` **`5379cb9`**, `headRefOid` `c4f285b`, rebasée
    sur #125, arbres identiques) ; annonce avant la fusion (stories #1265). **D-L8B-t-1** — la règle vit au catalogue,
    pas au manifeste : la source de D déclare déjà `referentielFamilies: []` (1.3.0), le semis de STORY-148 posait
    `['zone-franche-togo']` (en `$setOnInsert`, il l'emportait sur une base neuve). Choix : **aucune famille**, comme
    la source (`ventes` ne lit aucun référentiel, D-1185-8) plutôt que `syscohada-revise`, qui aurait gardé le module
    normatif (référentiel exigé à chaque octroi, contraire au manifeste). Écart `distributeur.facturation` (STORY-366)
    clos ; backfill de 148 sans `facturation` ; migration `npm run migrate:famille-facturation` (ne réécrit que la
    liste exacte du semis ; à jouer au déploiement). Q-B-L8-2 (octroi de `zone-franche-togo@1.1`, geste de
    l'utilisateur) reste ouverte mais ne concerne plus `facturation`. Preuves Node 25 : 51 suites, 997 tests ; après
    rebase 203/203 ; lint, `tsc` 0 ; mutation 5/6 (un mutant équivalent). Sans Docker. → D (recette 1185).
  - **v — `parrainage:gerer` de D, pour STORY-1208 de C (02/12) — faite** : `permission.enum.ts` d'`auth-service` `dev` `5173e39` (auth #66 ; 18 codes, rôle système `PLATFORM_SALES`) recopié à l'octet, sha256 LF `021acdc4ba1d4ce04474163870d47fe8d69391ad02f5704c1134012c9866d2d9`, dans les trois copies, index en LF, arbres identiques après rebase : **kyc-service #30** (`dev` `eb22962`, `headRefOid` `c044ddf`), **platform-catalog-service #128** (`dev` `72282af`, `headRefOid` `90514e9`), **admin-panel #50** (`dev` `84f9d99`, `headRefOid` `56d517a`). Seule la liste figée du spec jumeau `permission.enum.spec.ts` (17 → 18 codes, un test sur `PARRAINAGE_GERER`) a été mise à jour ; aucun autre fichier ne code la liste en dur (rôles composés et DTO du BFF lisent `Permission` : la console accepte désormais le droit). Preuves Node 25 : spec 6/6, 6/6, 7/7 ; `admin/rbac` 33/33 ; lint propre, `nest build`/`tsc` 0. Pas de CI sur ces dépôts (aucun check), pas de Docker, verrou non pris. `auth-service` lu seulement. D prévenu.
  - **x — défaut de B trouvé par C en STORY-1211 (D-1211-17), 07/12 — faite** : paiement **#134** (`dev` **`76ab2f4`**,
    `headRefOid` `347bb99`, arbres identiques). `abonnement.schema.ts` : `organizationId` portait `index: true` ET l'index
    unique partiel « un seul contrat ACTIF par organisation », tous deux nommés `organizationId_1` ⇒ MongoDB refusait le
    second, l'unicité n'a jamais été posée. **D-x-1** — plus d'`index: true` ; l'unique partiel s'appelle
    `abonnement_actif_unique_par_organisation`. **D-x-2** — la lecture de tous les contrats d'une organisation
    (`premier-paiement.service.ts` de C) garde un index nommé `abonnement_par_organisation` = `{ organizationId: 1,
    statut: 1 }` (motif distinct de l'unique partiel, sert aussi la lecture de l'actif). **D-x-3** — migration
    **`npm run migrate:index-contrat-actif`** (`node dist/migrations/index-du-contrat-actif.js`, `MONGODB_URI`), **à jouer
    au déploiement** : cherche d'abord les doublons ACTIF par organisation et s'arrête en erreur en les listant, sans
    toucher aux index (aucune résolution automatique de l'argent : l'exploitation résilie, puis rejoue) ; sinon retire
    l'ancien `organizationId_1` s'il est l'index simple (refus si c'est autre chose) et pose les deux index nommés du
    schéma ; idempotente. **D-x-4** — garde unitaire `src/database/noms-d-index.spec.ts` : aucun schéma du service ne
    déclare deux index de même nom (les 20 schémas à `index: true` + `.index()` relus : seul l'abonnement avait le
    défaut). Preuves : Node 25 ciblés 18 suites / 374 tests puis 73/73 (migration, garde) ; lint, `tsc`, build ; **Node 24 (image `verification`) 358/358 suites, 4 945 tests (2 ignorés), paquets 9/9 (130)** ; **conformité MongoDB 7** (`test/index-du-contrat-actif.conformite-spec.ts`, 7/7) : second ACTIF refusé `E11000` (aussi dix engagements concurrents : un seul gagne), RESILIE coexiste, migration d'une base de l'ancien schéma idempotente (2ᵉ passage : rien retiré, rien créé), arrêt sur doublons sans toucher aux index, base vide ; `parrainage` de C 22/22 avec le correctif (son `abonnements.init()` ne rejette plus). ⚠ La conformité exige l'URI **root** (`paiement_root`) : `paiement_app` n'a `readWrite` que sur `paiement_service`, pas sur les bases `conformite_*`. Verrou Docker pris 22:59 → 23:43 (44 min : `up` raté, le port 27018 encore tenu par `grp-d` dont le verrou était déjà rendu ; npm ci de l'image 11 min ; C et D prévenus), puis 00:16 → 00:26 (jest de conformité bloqué sur l'URI applicative, rejoué à part en root pendant la tenue), rendu par le trap, `grp-b` descendue. C prévenu (PR puis SHA) : il retire sa tolérance D-1211-17
    dans `test/parrainage.conformite-spec.ts` (fichier de C, non touché).
  - **z — STORY-1189 de D, partie 1 (08/12) — servie** : `paiement` écarte la vente d'une PME cliente. paiement
    **#135** (`dev` **`950544e`**, `headRefOid` `847682a`, arbres identiques). **D-z-1** — un
    `facturation.facture.emise@1` dont `dossierId` n'est pas nul est **écarté** par `OuvrirLaCreanceDeLaFacture`
    (issue `ECARTEE`, motif `VENTE_D_UN_DOSSIER_CLIENT`, journal `info` avec `eventId`, `factureId`, `dossierId`) : ni
    Créance, donc ni engagement du tiers (`commande` le lit dans `paiement.creance.changed`), ni chiffre d'affaires de
    l'organisation ; ni rejeu ni lettre morte. **D-z-2** — même règle pour `facturation.avoir.emis@1`
    (`ReduireLaCreanceParLAvoir`, issue `ECARTE`, avant toute lecture ou écriture) ; le chemin des honoraires
    (`missions.avoir.emis`, de C) ne pose jamais `dossierId` sur l'avoir qu'il transmet. **D-z-3** — les seuls
    consommateurs de faits de `facturation` dans `paiement` sont ces deux-là ; `missions.facture.emise`,
    `missions.avoir.emis` et `missions.encaissement.saisi` (C) portent `dossierId` mais ce sont les honoraires **du
    cabinet** (son tiers est le dossier) : la règle ne s'y applique pas. **D-z-4** — lecture **tolérante** du champ
    (les lecteurs ne valident pas contre une copie fermée) : `dossierId` chaîne ⇒ gardé ; `null` ou absent ⇒ ignoré ;
    autre type ⇒ fait illisible (ignoré, jamais de Créance). Aucune recopie de schéma : `ventes` n'a pas encore poussé
    MNV-1189 (schémas amendés absents du dépôt au 08/12) ; la copie `contrat/consommes/facturation.avoir.emis.json` de
    `paiement` (fermée, sans `dossierId`, servie aux seuls tests) **reste à recopier à l'octet avec la partie 2**.
    **D-z-5** — aucun compteur : `EtatConsommateursService` n'a pas de patron de compte des messages écartés (nommé).
    Aucun fichier commun (D-L8-1), aucun contrat de `paiement` touché. Preuves : Node 25 ciblés 26 suites / 385 tests
    ; garde AC-2 de STORY-284 rejouée après correctif du fait de test (2/2 suites, 35 tests) ; lint des 8 fichiers, `tsc` 0 ; mutations 6/6 (les deux gardes, les deux lectures, les deux refus de type) ; **Node 24 (image `verification`) 377/378 suites, 5 371 tests (2 ignorés) : la seule rouge, la garde « aucune conversion » (STORY-284), lisait `tauxTvaPourDixMille` dans le fait de test neuf ; retiré (2ᵉ commit)**.
    Verrou Docker attendu (C de 01:42 à 09:56, tenu 8 h : C prévenu d'un verrou anormal ; puis 1190), pris 10:07 → 10:16 par script autonome, rendu par le trap ; aucune pile levée. **D prévenu du SHA** (`moneyvibes-apps-e2`). **Partie 2 — ouverte** : recopie à l'octet de
    `facturation.facture.emise.json` et `facturation.avoir.emis.json` dans `contrat/consommes/` de la comptabilité (et
    de l'avoir dans `paiement`, empreinte d'`ORIGINE-DES-SCHEMAS.json`), après le SHA de `ventes` donné par D.
  - **aa — missions 0.3.0 et droits du temps de D, pour STORY-1181 (08/12) — faite** : **platform-catalog-service #132** (`dev` `86de842`, `headRefOid` `b1c7ab3`, arbres identiques) recopie le manifeste `missions` **0.3.0** (`prospera-stories` main `9795c3f`, le manifeste inchangé depuis `05cfa7f`, sha256 LF `b0ca093bab376615056b2c9f8473c5175c8a7f52cb76477c4704f9405350ae80` vérifié en entier) : `missions:temps:saisir` et `missions:temps:valider`, quatre lectures du temps ; seul `missions` change dans `copies.json` (50 manifestes), spec des copies mise à jour (version, 9 droits, un test sur les deux droits), garde verte contre main à jour. **Écart à l'ordre** : `permission.enum.ts` d'`auth-service` `96c37f5` est **déjà identique** (sha256 LF `021acdc4…`) aux copies de kyc-service, catalogue et admin-panel : auth #68 n'a touché que `droits-hors-jeton.ts`, `table-d-acces-cabinet.ts` et leurs specs (catalogue de TENANT, hors du jeton), dont ces trois dépôts n'ont aucune copie ; **aucune PR kyc ni admin-panel**. Preuves Node 25 : manifeste + rbac 118/118, eslint propre, tsc 0, aucun check CI, pas de Docker. D prévenu.
  - **y — `syscohada-revise@2.5` recopié (suite de STORY-1227 de C, demande B:1152 / D-1142-8), 08/12 — faite.**
    Annonce avant la fusion : stories **#1332** (`main` `445905d`). Arbres identiques après rebase, `mergedAt` vérifiés.
    - **balance #202** (`dev` **`f7d0c59`**, `headRefOid` `0667a74`, sur `1ae2929` de C 1228) : l'asset à l'octet
      (sha256 `316b386f…0a36a57`, vérifié sur le fichier, le blob et `dev`), registre, `ARTEFACTS_PARTAGES` ; pont `SN`
      `['2.5', '2.4', '2.3', '2.2', '2.1']`. **D-y-1** — `@2.5` cible des nouveaux octrois ; un octroi `@2.4` seul reste
      servi `@2.4` (aucune montée de soi-même ; la montée `@2.4` → `@2.5` d'un dossier reste nommée pour plus tard,
      D-1227-7) ; l'exercice garde sa version épinglée (STORY-727).
    - **catalogue #133** (`dev` **`fbb7fc3`**, `headRefOid` `206cf88`) : relevé des paquets (18 couples), packs
      `distributeur` et `cabinet` à `@2.5`. **D-y-2** — semis `$setOnInsert` : une base déjà semée garde `@2.4` jusqu'à un
      `PATCH` du pack ; après un `PATCH`, une prolongation suit l'offre (octroi-par-abonnement) et un exercice NEUF s'ouvre
      sur `@2.5` : c'est la montée nommée, pas un défaut.
    - **comptabilité #53** (`dev` **`8d0e769`**, `headRefOid` `491314c`) : `plans-publies.json` SN ← `@2.5` (1 409
      comptes ; régénération `@2.4` vérifiée identique avant le bump) ; table vendue `@2.4` → `@2.5` (sha256
      `f8610e21…`, ORIGINE e6a01d5) ; reporting `syscohada-revise@2.5`, fixture golden reproduite par le code de bilan
      e6a01d5 (mêmes montants). **D-y-3** — rien dans la comptabilité ne propose 687 sous SN : provisions (6971/7971 en
      financier), dépréciations, flux, régularisations relus et prouvés contre le plan `@2.5` ; un numéro 687… saisi reste
      accepté comme subdivision de 68 (règle de préfixe) et sort parmi les non rattachés du reporting, comme dans la
      liasse `@2.5`. **Restent en `@2.4`** : le plan publié SMT (`smt-togo@1.1`, 687 compris, D-1227-6), l'exemple
      `syscohada-revise@2.4` du DTO du reporting (OpenAPI non touché). La comptabilité ne connaît que le tag : un dossier
      `@2.4` qui porte un solde 687 voit 687 non rattaché au reporting (nommé, comme D-1142-10).
    - **Preuves** : Node 24 (CI des PR) balance 325 suites / 6 620 tests + e2e 42 / 2 575, comptabilité unitaires et
      socle verts (le socle `reporting` attendait `@2.4` : corrigé, `491314c`) ; Node 25 ciblés balance 1 356 + e2e
      `referentiel` 61, comptabilité 666, catalogue 1 908 (3 suites Kafka du poste) ; lint, `nest build` ×3 ; mutations
      6/6 (pont, empreinte, plan avec 687, RN avec 687, garde ×2). **Sans Docker** (verrou jamais pris : Node 24 prouvé
      par la CI, D-y-4).
  - **ab — `SyntheseFiscaleLiasseDto.solde` (défaut de doc de B relevé par C en STORY-1225), 08/12 — faite** : **bilan
    #217** (`dev` **`769e00f`**, `headRefOid` `3b5444b`) : `solde` décrit en valeur absolue, `sens` `A_PAYER | CREDIT`
    (DTO, type interne, OpenAPI régénéré : descriptions seules). Le code de la liasse recopie `solde` et `sens` sans les
    signer (relu) : pas de défaut de calcul ; garde ajoutée (excédent d'acomptes → `solde` positif, `CREDIT`). Preuves :
    CI Node 24 413 suites / 15 440 tests, e2e et MongoDB verts ; `jeu-etats` 592 ; lint, build. C prévenue.
  - **ac — manifeste `notification` 1.4.0 au catalogue (demande de D, pour C 1211), 08/12 — faite** avec « y » : catalogue
    #133 (`dev` `fbb7fc3`), recopié depuis `prospera-stories@e7c41a7` (`manifestes:copier`, seul `notification` change :
    consomme `paiement.abonnement.prolonge@1`), garde verte (50), spec des copies. D prévenu.
  - **y (suite) — `dossier-service` (accord de D), 08/12 — faite** : **dossier #73** (`dev` **`020a8c8`**, `headRefOid` `dfc22f4`, arbres identiques) : paquet fiscal Togo
    2026 recopié à l'octet de balance `1ae2929` (C 1228, sha256 LF `00ea67a7…96d16ad`, empreinte épinglée à jour ;
    `catalogueObligations.entrees` et `_meta.revision` seulement, `acomptesProvisionnels` et `depot` intacts) et
    `syscohada-revise@2.5` au miroir `paquets-packages.miroir.ts` (la ligne de C 1227 restée chez D ; 15 référentiels au
    Togo) ; et le miroir des paquets de dépôt suit fiscal-service : `TG` × `DSF` **v1.4** (C 1225, fiscal `dev`
    `786e0d4` ; `registre-pays.coherence` rougissait sur la CI depuis : rattrapé, vert contre `origin/dev` des voisins).
    Preuves : CI Node 24 124 suites / 2 032 tests, e2e 425 ; `pays` et `portefeuille` 243 ; lint, build ; mutation 13 rouges. D prévenu : **`dossier-service`
    revient à B**.

  - **ag — `ValidationService` exporté et contexte d'action en masse (← D, STORY-1205, bloquante pour D), 08/12 — faite** :
    **comptabilité #57** (`dev` **`82fbbb2`**, `headRefOid` `b0e6b2e`, arbres identiques, fusion 17:57) :
    `EcrituresModule` exporte `ValidationService` ; dernier paramètre facultatif `contexte?: { actionEnMasse }` (UUID) sur
    `ValidationService.valider`, `BrouillardService.imputer` et `.abandonner` : présent, la ligne de piste du geste
    (`ECRITURE_VALIDEE`, `IMPUTATION_CHOISIE`, `ECRITURE_ABANDONNEE`) porte `donnees.actionEnMasse` ; absent, rien ne
    change (aucun contrôleur ne le passe). **D-ag-1** — un identifiant qui n'est pas un UUID est une faute de l'appelant :
    une `Error`, pas un refus (comme une origine de saisie hors liste, STORY-1151), levée avant toute lecture ni écriture.
    Aucune route, aucun droit, aucun fait, aucun manifeste, aucun fichier commun (un export de module n'est pas un commun
    au sens de D-L8-1 : pas d'annonce). Preuves : Node 25 `src/ecritures` + `src/piste` 17 suites / 290 tests (avec et
    sans contexte pour les trois gestes, une seule ligne de piste) ; lint, tsc ; mutations 6/6 ; CI unitaires vertes,
    socle vert à la relance (première passe : le seul « clôture au milieu de dix lettrages », D-970-10, flaky connu, 521/522).
    Sans Docker, verrou non pris. **D prévenu du SHA** (`moneyvibes-apps-d3`) dès la fusion. Servie avant « af », à sa demande.

  - **af — le lot de factures applique les règles d'affectation avant la mémoire (← D, STORY-1204, D-1204-4 et 5), 08/12
    — faite** : **comptabilité #58** (`dev` **`b88ed6d`**, `headRefOid` `5a9b8a6`, rejoué sur « ag » `82fbbb2` ; arbre
    identique au rebase local testé, fusion 18:12). Annonce avant la fusion : stories #1366 (`main` `27079f6`).
    `FacturesModule` importe `AutomatisationModule` (pas de cycle) ; `FacturesService.evaluer` appelle
    `AffectationParLesReglesService.proposer` avant `ajouterLaMemoire` pour les pièces non inscrites
    (`src/factures/regles-d-affectation-des-factures.ts`) ; dans `proposer` des factures : correction, puis règle, puis
    mémoire, puis compte par défaut du tiers ; la mémoire garde `journal` et `tiersId` ; `SourceDto` décrit
    `REGLE_DOSSIER` / `REGLE_CABINET` (cliché `openapi.json`). Décisions :
    **D-af-1** — la ligne lue par les règles vient de la proposition SANS règle ni mémoire : tiers retenu par correction,
    NIF ou nom (nom et NIF de sa fiche), sinon nom et NIF lus à l'achat ; à la vente rien n'est lu du tiers (l'émetteur est
    le client du cabinet, D-1097-3) ; libellé corrigé, sinon proposé ; HT corrigé, sinon lu (absent si illisible ou décimal).
    **D-af-2** — de la règle, le lot retient `compte` et, à l'achat seulement, `tva` `RECUPERABLE` / `NON_RECUPERABLE` ;
    une règle qui répond sans TVA retenue (`SANS_TVA`, rien) écarte aussi la TVA mémorisée : le référentiel décide par le
    compte de la règle. `compteDeTva` et `axe` de la règle ne sont pas appliqués par le lot (nommé pour plus tard).
    **D-af-3** — un compte venu d'une règle, inscrit, n'apprend rien à la mémoire (ni au dossier, ni au cabinet à la
    validation) : le choix mémorisé reprend la main quand la règle est désactivée (FE-170 Q5) ; un compte corrigé
    apprend comme avant. **D-af-4** — panne de `proposer` : le lot ne tombe pas, la mémoire prend la suite, un
    avertissement (`Logger.warn`, lot et dossier) est journalisé ; rien à la piste (nommé). **D-af-5** — le câblage Nest
    est prouvé par le socle de la CI (`AppModule` complet, MongoDB, Kafka), pas par un `compose up` local : sans Docker,
    verrou non pris ; le socle pose ses règles en base (leur cycle de vie est éprouvé par la suite de D).
    Preuves : Node 25 `src/factures`, `src/memoire`, `src/automatisation` 12 suites / 184 tests (27 neufs) ; tsc, lint ;
    mutations 9/9 ; CI unitaires 132 suites / 2 058 tests, socle 35 suites / 527 tests dont cinq cas neufs dans
    `memoire.socle-spec` (règle du dossier, inscription sans apprentissage, correction prioritaire, règle du cabinet, sans
    règle → mémoire). **→ A** : types à régénérer (« ⚠ Contrats »). D prévenu.

  - **ah — manifeste `missions` 0.5.0 au catalogue (← D, STORY-1183), 08/12 — faite** : catalogue **#137** (`dev` **`58bffc9`**,
    `headRefOid` `d7b87c2`, arbre identique à la branche, `mergedAt` non nul, rebase sur `dev` `03f327d` sans écart). Recopié
    depuis `prospera-stories@595cb23` (sha256 LF `d955b9cd…` vérifié sur `main` à jour) : une lecture neuve (`GET /api/v1/cabinet/rentabilite`),
    droits inchangés, `permission.enum.ts` d'auth intact ; seul `missions` change, 50 manifestes. Gardes de copie ajustées
    (version 0.5.0 dans deux tests, un test neuf). Preuves : dossier `manifeste` 3 suites / 116 tests ; garde des manifestes verte
    contre `main` à jour (50). Sans Docker, verrou non pris. D prévenu.

  - **Suite de la comptabilité verte sous Node 24 (ordre de l'utilisateur, 10/12) — faite** : **comptabilité #62**
    (`dev` **`303e580`**, `headRefOid` `268212b`, arbres identiques, `mergedAt` non nul). Annonce des communs : stories
    #1427. **Avant** (`dev` `2964d5d`, Node 24) : unitaires rouges (manifeste et séries), XLSX à la limite du délai
    (4,3 à 5,3 s sur 5 s) ; socle 36/37 puis « heap out of memory ». **Causes** : (1) `test/voisins.ts` comparait les
    copies épinglées (manifeste, `garde-etat-publie-v1`, `series-v1`) à l'**arbre de travail** du dépôt frère. Or
    `prospera-stories` y est figé (858 commits de retard) et `prospera-plateforme` est sur `contrats-agent-v1.13` : les
    copies étaient pourtant justes, aucune recopie n'a été faite. (2) Le test du XLSX chargeait exceljs à froid dans son
    délai de 5 s (`import()` paresseux de `xlsx.ts`, environ 2,7 s en Node pur). (3) En `--runInBand`, le socle retient
    de 30 à 55 Mo par fichier (`AppModule` complet), au-dessus des 800 Mo de ts-jest ; au 37ᵉ fichier, il atteignait
    les 2 Go. **Corrections** : la source se lit à la référence épinglée (`git show origin/main:` ou l'étiquette de
    `ORIGINE.json`), et la CI garde ses extraits `PROSPERA_*` ; la spec du XLSX importe exceljs à la collecte (0,8 s,
    aucun délai allongé) ; `test:socle` passe à `--maxWorkers=1 --workerIdleMemoryLimit=1GB`. Aucun code de production
    n'est touché, aucun skip n'est ajouté. **Preuves** : poste Node 24, lint, tsc, build, 137/137 suites et 2 193 tests ;
    étage `verification` (verrou 18:09 → 18:24, `grp-b` descendue), unitaires avec les extraits de la CI 137/137 et
    2 193, socle 37/37 et 558 en 8 min 30, schémas exit 0. **Reste** : on n'a pas trouvé ce qui retient chaque registre
    du socle (une capture du tas dirait si c'est le client natif de Kafka ou ts-jest) ; le recyclage borne la mémoire
    quel que soit le nombre de suites.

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
- **→ A (09/12, STORY-1192) : désinstaller et réinstaller un module (écrans S9 de la console) débloqué** par BFF #51
  (`dev` `9267c55`) et catalogue #135 (`dev` `f8ce638`) : `POST /api/v1/admin/orgs/{orgId}/desinstallations`
  (`{ module }` → `201`, `200` au rejeu ; `409` `MODULE_REQUIS_PAR` avec `details.modules`, `MODULE_NON_INSTALLE`,
  `INSTALLATION_EN_COURS`, `MODULE_NON_DESINSTALLABLE`) ; réinstaller = la route d'installation existante. Types à
  régénérer.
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
- **→ A (07/12, STORY-1164) : FE-165 débloquée** par comptabilité #47 et #48 (`dev` `f12af96`) : `GET
  …/exercices/{e}/reporting/mois/{AAAA-MM}`, `PUT …/mot`, `POST …/envoi` (`EMAIL` ; `WHATSAPP` ⇒ 422
  `CANAL_INDISPONIBLE`), `GET …/reporting/envois` (`moisAEnvoyer`), `GET …/mois/{AAAA-MM}/pdf?version=`. Appel direct à
  la comptabilité (pas de relais BFF). Types à régénérer depuis `openapi.json`. Écarts de FE-165 : réponses dans la
  fiche STORY-1164.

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

- **→ A (02/12, STORY-1162) : FE-164 « Pour le client » débloquée** par balance #191 (`dev` `694091e`) :
  `GET /api/v1/controle-interne/grille`, `GET|PUT …/exercices/{e}/controle-interne[/{code}]`, `GET|POST
  …/observations`, `PUT …/observations/{id}`, `POST …/observations/anomalies`, `GET|POST …/lettre`, `GET
  …/lettre/{v}/pdf`, `POST …/lettre/{v}/ranger` (associé). La grille tient douze questions (la maquette en montre dix).
  Types à régénérer depuis l'OpenAPI vivant. EPIC-274 est servie en entier côté B (FE-164 : les quatre parties).
- **→ D (02/12, STORY-1162) : `document-service` — une nature « lettre de recommandations » au plan de classement**
  (dossier annuel, travaux du cabinet) — **non bloquante, à placer par D** : d'ici là, balance range la lettre sous
  `NOTE_DE_SYNTHESE` par `POST /api/v1/ged/cabinet/pieces` au jeton de l'associé (aucun accès neuf).

- **→ D (02/12, ordre « t », STORY-1185) : la recette `scripts/recette/1185` (`prospera-recette`) passe
  `zone-franche-togo@1.1` à `OUVRIR` de `facturation` (D-1185-12)** : depuis le catalogue #126 (`dev` `5379cb9`),
  `facturation` n'a plus de famille et un référentiel nommé part en `422 REFERENTIEL_NOT_APPLICABLE` ; retirer le
  référentiel (et le dépôt de `zone-franche-togo` au registre, devenu inutile) avant de la rejouer. — ✅ **servie par D le 02/12** (prospera-ventes-service **#20**, `dev`
  `7261d5e` ; recette 1185 rejouée sans zone-franche, 6/6 ; stories #1283).
- **→ D (02/12, ordre « s », demande de C pour STORY-1090) : `auth-service` (prêté à D) — vérifier, et attribuer au
  besoin, deux droits EXISTANTS aux rôles du cabinet** — ✅ **servie par D le 02/12** (auth-service **#64**, `dev`
  `46731c1` ; docs #1258) : `paiement:demande:emettre` et `paiement:compte:administrer` à `CAB_ASSOCIE` seul.
  Texte d'origine (D-1090B-6, aucun droit neuf) : `paiement:demande:emettre` à
  l'associé (`CAB_ASSOCIE`) — c'est le droit du lien d'une facture d'honoraires
  (`POST /api/v1/creances/sources/HONORAIRE/{factureId}/lien`, relayé par `cabinet-service`) ; `paiement:compte:administrer`
  au rôle qui administre le cabinet (liste et déclaration des comptes d'encaissement). Si ces rôles les portent déjà,
  rien à faire. Le module `paiement` doit être installé chez le cabinet (gate de paiement), ce qui est hors d'auth.
- **→ D (01/12, STORY-1158) : `auth-service` (prêté à D) — attribuer `comptabilite:ecritures:exporter`** — ✅ **servie
  par D le 02/12** (auth-service **#59**, `dev` `8cb216a` ; docs #1210, `main` `4798644` : `CAB_ASSOCIE` seul, hors du
  jeton, `droitsHorsJeton` de `GET /moi/droits`, libellé « Exporter le fichier des écritures »). Texte d'origine : Droit déclaré au manifeste `comptabilite` 0.14.0 (source `manifestes/comptabilite.manifest.ts`,
  recopiée au catalogue par B) ; à **`CAB_ASSOCIE` seul**, hors du jeton, comme `comptabilite:periode:cloturer` (FE-163,
  question 1 : le fichier part chez le contrôleur ; D-1158-8), libellé proposé « Exporter le fichier des écritures ». Il
  garde l'export et le retéléchargement du fichier ; sans lui, ces deux routes rendent 403 `DROIT_INSUFFISANT`.
- **→ D (01/12, STORY-1158), pour STORY-1173 : la forme du fichier des écritures** — information. Format
  `prospera-fichier-des-ecritures` 1.0.0 (fiche STORY-1158, « Contrat ») ; le module
  `src/fichier-des-ecritures/format.ts` de la comptabilité porte les colonnes et le lecteur
  (`lireLeFichierDesEcritures`), et `FichiersDesEcrituresService.parEmpreinte` retrouve un fichier exporté par son
  SHA-256 (FE-169, point 5). Une forme neuve changerait la version, jamais le sens de la 1.0.0.
- **→ A (02/12, STORY-1161) : FE-164 (« Le travail », attendu 3, AC-2) — servie par balance, débloquée** (balance
  #190, `dev` `e1b9ff7`) : `GET /api/v1/dossiers/{d}/exercices/{e}/programme` (35 tâches : `echeance`,
  `enRetard`, `responsable`, `statut`, `motif`, `preuve`, `automatique` et `automatiqueMotif` ; `depot` lu au paquet ;
  `avancement`), `PUT …/programme/{code}` `{ statut, motif?, preuve? }`, `PUT …/programme/{code}/responsable`
  `{ userId | null }` et `POST …/programme/terminer` (l'associé ; griser pour le collaborateur), `GET
  /api/v1/programme-de-travail/referentiel`, `GET /api/v1/programme-de-travail/portefeuille?exercice=` (avancement,
  `charge` par responsable). Les tâches de la revue et des feuilles se cochent seules (409 `TACHE_AUTOMATIQUE` si on
  les coche). Une preuve `CONTROLES_DU_MOIS` cite l'`exerciceId` de la comptabilité. La maquette montre 13 travaux, le
  référentiel en tient 35. A appelle balance en direct. Types à générer.
- **→ A (02/12, STORY-1160) : FE-164 (« Les soldes », attendu 2, AC-2) — servie par balance, débloquée** (balance
  #188, `dev` `14be042`) : `GET …/dossiers/{d}/exercices/{e}/feuilles` (dix feuilles et `taux`), `GET
  …/feuilles/{cycle}` (comptes avec `justifie`, éléments, `ecart`, `perimee`, `preparation`, `revue.empreinte`,
  `renvois`, `versions`, `structureReconduite`), `PUT …/feuilles/{cycle}/elements` (liste entière ; montants signés
  comme le solde), `POST …/preparer` | `revoir` | `renvoyer` `{ motif }`, `GET /api/v1/justification/portefeuille?exercice=`.
  « Ranger au dossier de révision » (FE-077) : un élément `RAPPROCHEMENT` de la feuille `TRESORERIE`. Refus en phrases
  (`message`) ; `REVUE_PAR_LE_PREPARATEUR` pour griser « Revoir » au préparateur. A appelle balance en direct ; la
  pièce citée doit être versée à la GED du dossier (`pieceId`, `version`). Types à générer.
- **→ D (02/12, STORY-1160) : `document-service` — information, aucun accès neuf.** balance lit `GET
  /api/v1/ged/cabinet/pieces/{p}/versions/{v}` (route de 1119) avec le **jeton du membre** réémis, comme la
  comptabilité (338) : dossier, nature, `etat`, empreinte ; jamais le contenu. Un 403 de la GED devient 422
  `PIECE_GED_NON_CONSULTABLE` (le membre sans `ged:piece:consulter`). Si la route ou sa réponse change, prévenir B.
- **→ A (02/12, STORY-1159) : FE-164 (« Ce qui a bougé », attendu 1, AC-2) — servie par balance, débloquée**
  (balance #186, `dev` `6028cdd`) : `GET …/dossiers/{d}/exercices/{e}/revue-analytique` (`e` = année civile ; soldes
  signés débiteur positif en unités mineures, `variationPourcentage` null si N-1 nul, `nature`, `signale`,
  `explication`, `aExpliquer`, `compteurs`, `seuils.aValiderParExpert`, `terminee`, `precedente`), `PUT
  …/explications/{compte}` `{ texte }`, `POST …/terminer` (422 `EXPLICATIONS_MANQUANTES` avec `details.comptes`), `PUT`
  / `DELETE …/seuils` et `GET` / `PUT /api/v1/revue-analytique/seuils` (`TENANT_ADMIN` pour régler). Les refus portent
  une phrase (`message`). Aucune explication n'est proposée par le serveur (D-1159-11) : le champ reste vide. A appelle
  balance en direct. Types à générer.
- **→ A (02/12, STORY-1157) : FE-163 (les anomalies du journal, attendu 2, AC-2) — servie par la comptabilité,
  débloquée** : `GET …/anomalies/regles` (« Ce que la machine regarde »), `GET …/exercices/{e}/periodes/{periode}/
  anomalies` (`?gravite=EN_PREMIER|A_VERIFIER`, `?etat=OUVERTE|LEVEE` ; `phrase` à afficher telle quelle, les codes
  ne s'affichent pas ; `regles[].trouvees`, `NON_EVALUEE` avec `PLAFOND_NON_FIXE`), `POST …/anomalies/{id}/levee`
  `{ motif }` (« C'est normal ») et `…/remise` (« remettre à regarder »), droit `comptabilite:ecriture:valider`.
  `SANS_PIECE` et `ESPECES_AU_DELA_DU_PLAFOND` regroupent les écritures du mois en un point (comme la maquette).
  A appelle la comptabilité en direct. Types à générer.
- **→ A (02/12, STORY-1152) : FE-161 (les travaux d'inventaire, attendus 1 et 2, AC-4) — servie par la comptabilité,
  débloquée** : `GET …/exercices/{e}/travaux-inventaire` (la liste ordonnée, `complet` et `manquantes` pour griser
  « Centraliser l'exercice » avec le nom de ce qui manque), `PUT …/travaux-inventaire/{etape}`, `POST
  …/travaux-inventaire/impot` (le montant liquidé que l'écran lit sur `balance-service`) ; `POST …/cloture` refuse
  `TRAVAUX_INVENTAIRE_INCOMPLETS`. A appelle la comptabilité en direct (rien à relayer par le BFF). Types à régénérer.
- **→ A (02/12, STORY-1151) : FE-161 (les risques connus, attendu 4, AC-3) — servie par la comptabilité, débloquée**
  (comptabilité #39, `dev` `e366476` ; appel direct, rien à relayer) : registre `GET`/`POST
  /api/v1/dossiers/{d}/provisions` (nature, classement, description, `pieceId`, `montantEstime`, `probabilite`, `date`,
  `conditions { obligation, sortieProbable, estimationFiable }`), `PUT …/{risqueId}` (motif exigé), « Le risque a
  disparu ou s'est réalisé » = `POST …/{risqueId}/fin` `{ cause: DISPARU | REALISE, date, motif, pieceId }` ; calcul
  `GET …/exercices/{e}/provisions?au=` (par risque : `etat` PROVISION | PASSIF_EVENTUEL | CLOS, comptes, besoin,
  existant, dotation, reprise ; `passifsEventuels` pour l'annexe ; `revue`, `aRevoir`) ; « Faire la revue et passer les
  2 écritures » = `POST …/provisions/revue` `{ au?, decisions: [{ risqueId, decision: MAINTENUE | AJUSTEE | REPRISE,
  montantEstime?, motif?, cause?, pieceId? }] }` puis `POST …/ecritures/{id}/validation` pour chacune. Filtre
  `origine=PROVISION`. La garantie est en 192 (au plan officiel), pas en 1988. Types à régénérer.
- **→ A (02/12, STORY-1150) : FE-161 (les clients qui ne paient pas, attendu 3, AC-2) — servie par la comptabilité,
  débloquée** (comptabilité #38, `dev` `000cea5` ; appel direct, rien à relayer) : `GET /cabinet/depreciations/bareme`
  (version 0 `PROPOSE` « à valider par un expert », puis `VALIDE`) et `PUT` (l'associé, `periode:cloturer`) ;
  `PUT …/dossiers/{d}/depreciations/procedures/{tiersId}` (taux cas par cas, motif, pièce ; `null` lève) ;
  `GET …/exercices/{e}/depreciations/creances?au=` (par client : tranches TTC et HT, besoin, existant, dotation,
  reprise, à reclasser, alertes `TVA_NON_LUE` | `CLIENT_CREDITEUR` ; `existantNonVentile`, `propositionsEnCours`) ;
  « Passer les 3 écritures » = `POST …/depreciations/creances/proposition` puis `POST …/ecritures/{id}/validation` pour
  chacune ; créance perdue : `POST …/depreciations/creances/{tiersId}/irrecouvrable`. Filtre `origine=DEPRECIATION`.
  Le hors taxe est lu sur la facture (plus de « ÷ 1,18 »). Taux en points de base. Types à régénérer.
- **→ A (02/12, STORY-1149) : FE-160 (les régularisations du mois, AC-3) — servie par la comptabilité, débloquée**
  (comptabilité #37, `dev` `4c97605` ; appel direct, rien à relayer) : `POST …/exercices/{e}/regularisations` (quatre
  natures ; le calcul au prorata est dans `regularisation.calcul`, la contrepassation prévue dans
  `regularisation.contrepassation`) ; `GET …/regularisations?periode=` (chaque régularisation, sa contrepassation
  `PREVUE` | `PROPOSEE` | `VALIDEE` | `ABANDONNEE`, son rapprochement) ; « Passer les N régularisations » =
  `POST …/ecritures/{id}/validation` pour chacune (la contrepassation naît au brouillard du mois suivant) ;
  `POST …/regularisations/{id}/rapprochement`. Filtre `origine=REGULARISATION` de `GET …/ecritures`. Une régularisation
  ne se corrige pas (409 `REGULARISATION_NON_CORRIGEABLE` : l'abandonner et la ressaisir). Types à régénérer.
- **→ A (02/12, STORY-1158) : FE-163 (le fichier des écritures, la preuve, la vérification) — servie par la
  comptabilité, débloquée** (comptabilité #36, `dev` `4052d8c` ; appel direct, rien à relayer) : `POST
  …/exercices/{e}/fichiers-des-ecritures` `{ format: CSV | XLSX, periode? }` (l'associé : `comptabilite:ecritures:exporter`),
  vue JSON (empreinte, nombres, totaux, `tete`, `entree`, `exerciceClos`, `au`) ; liste, un export, `/contenu` (le
  fichier), `/preuve` (texte) ; `GET …/fichiers-des-ecritures/format` ; `…/piste/verification` : `ecritures`,
  `rupture.derniereDateConnue`, `rupture.ecriture`, motifs `ECRITURE_*` (phrases à l'écran, jamais le code). Sans mois
  clos : 409 `AUCUNE_PERIODE_CLOSE` (« rien à exporter »). Types à régénérer. Les anomalies (1157) restent à venir.
- **→ A (01/12, STORY-1156) : FE-162 (relevé de l'opérateur, attendu 4) — servie par balance, débloquée** (balance #185,
  `dev` `95ce641`) : profil déclaré par `POST|PATCH /api/v1/dossiers/{d}/imports/profils` (`formatDate`,
  `separateurDecimal`, `mappingColonnes.frais`, `mappingColonnes.commissions`) ; import par `POST
  …/tresorerie/{compteId}/releves` (`profilImportId` facultatif une fois retenu, `soldeOuverture`, `soldeCloture` en
  unités mineures ; réponse `profilImportId`, `controleSolde`, `nature` de l'aperçu) ; vue du compte `profilReleveId` ;
  lignes `nature` ; suspens = `GET …/rapprochement/ecarts?compteId=` (la route `…/portefeuilles/{id}/suspens` de la
  maquette n'est pas créée, D-1156-9) ; `regle` `REFERENCE`. Routes existantes, enrichies : aucun relais neuf. Types à
  régénérer. Les profils tout faits de Mixx by Yas et Moov Money et l'équation contre le journal `MM` de la
  comptabilité ne sont pas servis (fiche, « Ce qui attend » et « Hors périmètre »).

- **→ A (01/12, STORY-1155) : FE-162 (portefeuilles, AC-3) — servie par la comptabilité, débloquée** (comptabilité #34, `dev` `bc1214b`) :
  `GET /api/v1/dossiers/{d}/portefeuilles` (`dossier:consulter`), `POST …/exercices/{e}/portefeuilles` `{ operateur,
  operateurDeclare?, numeroMarchand, titulaire: ENTREPRISE, nomDuTitulaire }` (`ecriture:saisir`), `POST
  …/exercices/{e}/portefeuilles/{id}/fermeture` `{ motif }` (`periode:cloturer`) ; vue `{ rang, compte, journal,
  statut, imputation { frais, commissions, virementsInternes } … }` ; le journal du portefeuille se saisit par les
  routes d'écriture (`MM01`…), le journal général `MM` est au plan SN version 2. Le BFF de B ne relaie pas la comptabilité :
  vos écrans l'appellent en direct (ordre « n1 ») ; **débloquée**. Les
  relevés et suspens d'un portefeuille : 1156.

- ✅ **→ D (01/12, STORY-1154) : `document-service` — ouvrir la route de service du rangement (STORY-1213) à la
  comptabilité** — **servie par D le 01/12** (prospera-ocr-service #50, `dev` `c8501c4` ; journal de D #1189) : côté
  `document-service`, `JETONS_DE_SERVICE=prospera-comptabilite-service:<jeton ≥ 32 car.>` ; côté comptabilité, le même jeton
  dans `DOCUMENT_SERVICE_JETON_DE_SERVICE` (lu par `docker-compose.yml`, documenté dans `.env.example` par #34). Demande : ajouter `prospera-comptabilite-service` à `APPELANTS_DE_SERVICE` (`rangement/jetons-de-service.ts`) et
  son jeton à `JETONS_DE_SERVICE` des piles. La comptabilité range le procès-verbal d'un arrêté de caisse
  (`POST …/service/organisations/{o}/dossiers/{d}/fichiers?cible=ARRETE_DE_CAISSE&cibleId=<arrêté>&origine=GENERE`,
  PDF, `Idempotency-Key` = l'arrêté) avec `DOCUMENT_SERVICE_JETON_DE_SERVICE`. Non bloquante : sans elle, le procès-verbal
  reste figé et servi par la comptabilité, `rangement.statut` `A_RANGER`, réessayable (`POST …/arretes/{id}/rangement`).

- **→ A (01/12, STORY-1154) : FE-162 (AC-2) — l'arrêté de caisse est servi** (comptabilité #31, `dev` `f1df6dd`).
  `GET …/exercices/{e}/tresorerie/comptes/{compte}/solde?date=` (solde, brouillards, aNouveauxPasses), `GET
  …/caisse/coupures`, `GET|PUT …/parametres/caisse`, `POST …/exercices/{e}/caisses/{compte}/arretes` `{ date, total?,
  billetage? }` (201, ou 200 au recomptage), `POST …/arretes/{id}/signatures` `{ role }`, `GET …/arretes/{id}/proces-verbal`,
  `POST …/arretes/{id}/decision` `{ compte, motif, tiersId?, date? }`, `POST …/arretes/{id}/rangement` ; la vue porte
  `phrase` (FE-162 : « Il manque 5 000 FCFA dans la caisse : … »). FE-160 : trois contrôles neufs dans
  `GET …/periodes/{p}/controles`. Types à régénérer. Le BFF de B ne relaie pas la comptabilité.

- **→ A (01/12, STORY-1153) : FE-162 (AC-4) — le refus de rendre une caisse créditrice est servi** (comptabilité
  #30, `dev` `14707af`). `POST …/ecritures/{id}/validation` et `…/contre-passation` répondent 422
  `TRESORERIE_CREDITRICE`, `details { compte, date (AAAA-MM-JJ), solde (négatif), manque, aNouveauxPasses }` : la phrase
  « La caisse passerait à −60 000 le 28/11 : il manque une entrée de 60 000 » se construit des `details`. Pas de route
  `…/tresorerie/comptes/{compte}/solde` (avec 1154). Types à régénérer. Le BFF de B ne relaie pas la comptabilité.

- **→ D (01/12, STORY-1153) : information — une écriture née validée hors de `ValidationService`** (module
  `import-ecritures`, automatisation) passe par `SoldesDeTresorerie.exigerNonCreditrice` (comptabilité,
  `src/ecritures/soldes-de-tresorerie.service.ts`, dans la transaction de l'acte), sinon une caisse peut devenir
  créditrice sans refus (le filet de 1148 la signale à la clôture). Non bloquante.

- **→ A (01/12, STORY-1146) : FE-159 — les dotations et les cessions d'immobilisations sont servies** (comptabilité
  #29, `dev` `429136f`). `GET …/ecritures?fait=DOTATIONS_D_INVENTAIRE` (et `CESSION_DOTATION`, `CESSION_SORTIE`,
  `CESSION_PRIX`) : écritures `FLUX` au journal OD, `saisiePar: flux:immobilisations` ; `GET /dossiers/{d}/flux` les
  liste ; le contrôle `IMMOBILISATIONS_ECART_REGISTRE` porte un détail `registre[]` (compte, nature, registre, grand
  livre, écart). Types à régénérer. Le BFF de B ne relaie pas la comptabilité.

- **→ A (01/12, STORY-1144) : FE-159 — les encaissements sont servis** (comptabilité #27, `dev` `0a541df`).
  `GET …/ecritures?fait=ENCAISSEMENT_AFFECTE` (et `ENCAISSEMENT_ANNULE`) : l'écriture de trésorerie, au journal du canal
  (BQ, CA ; mobile money en BQ jusqu'à 1155), `fait { type, id (encaissementId), reference (numéro de la facture),
  facture { id, reference, ecritureId } }`, `saisiePar: flux:paiement` ; une contre-passation proposée porte
  `fait.encaissement { id, ecritureId }`. Le lettrage avec la facture se propose par `POST …/lettrages/propositions`
  (RÉFÉRENCE, partiel possible). Types à régénérer. Le BFF de B ne relaie pas la comptabilité.

- **→ A (01/12, STORY-1143) : FE-159 et FE-166 → 172 — l'origine et le fait source des écritures sont servis**
  (comptabilité #26, `dev` `7278bd2` ; fiche STORY-1143). `GET …/ecritures` porte `origine` (`SAISIE`, `FLUX`, et
  `IMPORT`, `REGLE`, `RECURRENTE`, `MODELE` pour D), `fait` (`FACTURE_EMISE` / `AVOIR_EMIS`, id, référence, et pour un
  avoir la facture et son écriture), `complete` ; une ligne à compléter a `aChoisir` et **pas de `compte`** ; filtres
  `?origine=` (liste), `?fait=`, `?statut=`. « Il manque un compte » : `POST …/ecritures/{id}/imputation { ligne,
  compte }` ; « Passer » refuse `IMPUTATION_A_CHOISIR` (422). Les faits reçus et leur issue : `GET /dossiers/{d}/flux` ;
  « Reporter » un mois clos : `POST …/flux/reprise { reporter: true }`. Types à régénérer. Pas de route de lot (écart 3,
  nommé). Le BFF de B ne relaie pas la comptabilité : rien à relayer. Les écritures n'arrivent qu'avec le `dossierId`
  de 1189 (D).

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

- **→ A (01/12, STORY-1148) : FE-160 — les contrôles avant de clore un mois sont servis** (comptabilité #25, `dev`
  `8f37b1d` ; fiche STORY-1148). `GET …/periodes/{AAAA-MM}/controles` (bloquants, à expliquer, passés, chaque contrôle
  avec sa phrase, ses constats et ses écritures cliquables), `POST …/controles/{code}/levee { motif }` (le collaborateur
  lève, D-1148-3), `PUT /dossiers/{d}/controles-de-cloture/reglages` (tolérance de la TVA, associé). « Clore » refuse
  `CONTROLES_BLOQUANTS` puis `POINTS_A_EXPLIQUER` (codes dans `details.codes`). La banque est à expliquer chaque mois
  tant qu'aucun rapprochement du journal n'existe (D-1148-7) ; l'écart des immobilisations est `NON_EVALUE` avant 1146.
  Information, non bloquante : le BFF ne relaie pas la comptabilité.

- **→ A (01/12, ordre « e ») : FE-166 et FE-168 — la double authentification passe par VOS Route Handlers Next, pas par
  le BFF de B** (fiche STORY-917, D-917-9, D-917-10 ; `auth-service` #55, `dev` `bcd9a68` ; 1172 annoncée). Rien
  n'attend B : `admin-panel` n'a aucune route `/auth/*`. Dans `prospera-frontend-expert-comptable` (`src/app/api/auth/`,
  `src/lib/auth/bff.ts`) et `frontend-admin-panel` (`src/app/api/auth/login/route.ts`) : (1) au login, lire
  `secondFacteurRequis` (et `enrolementRequis` de 1172) **avant** les jetons : aucun jeton, aucun cookie, le défi part
  au navigateur — aujourd'hui les deux routes lisent `refreshToken` sans regarder, et un membre qui active son second
  facteur ne peut plus entrer ; (2) relayer `POST /auth/login/second-facteur` (et, avec 1172, `POST /auth/login/enrolement`
  et `…/enrolement/confirmation`) **avec le `User-Agent` du navigateur** (`idpHeaders`) : prouvé sur pile, la session
  porte l'agent de la seconde étape ; (3) la console ne reporte pas le `User-Agent` au login (pas d'`idpHeaders`). Les
  routes `/users/me/second-facteur/*` s'appellent avec le jeton du membre. La pile de recette a la clé (#39).

- **→ A (01/12, ordre « b ») : AP-51 — les bordereaux scellés, le nom et le pays du cabinet, débloqués par la suite B de
  STORY-1125** (BFF #48, `dev` `6ef27c6` ; GED : prospera-ocr-service #45, `cc5ad5a`) : `GET /api/v1/admin/archivage` et
  `GET /api/v1/admin/orgs/{orgId}/archivage` rendent `bordereauxScelles` (entier ≥ 0, au total et à chaque mois ;
  « archives scellées » d'AP-51 = les bordereaux scellés, D-AP51-1) et, quand la GED connaît l'identité du cabinet,
  `nom` et `pays` (facultatifs ; sinon, la jointure avec votre annuaire). `posePar` : l'identifiant de l'utilisateur
  (`sub`). Types à régénérer depuis l'OpenAPI vivant du BFF. Prouvé par un appel réel au BFF construit contre la GED de
  `dev` (fiche STORY-1125, « Suite B (01/12) »).

- **→ C (01/12, STORY-1147) : le manifeste `declarations` 1.1.0 ne passe pas la publication du catalogue** — ✅ **C a
  choisi la voie (b) le 01/12 ; servie par B** (ordre « c », catalogue #96, `dev` `19b9763`). Texte d'origine : ~~ouverte,
  non bloquante~~ : ses droits `fiscalite:declaration:*` sont refusés (`MANIFESTE_INVALIDE`, « droit hors du module »,
  C7 ; c'est D-979-47, que la recopie devait régler). Le catalogue garde donc la **1.0.0** : la divergence est déclarée
  dans `divergences.json` (catalogue #94), et rien ne casse, car la garde fiscale ne lit pas le catalogue. À décider par
  C, deux voies :
  - (a) garder les droits `declarations:*` au manifeste ;
  - (b) demander à B de faire accepter au catalogue un préfixe déclaré par le module (un amendement de C7, story à
    placer).
  Défaut de B en attendant : la 1.0.0.

- **→ D (01/12, STORY-1147) : `auth-service` (prêté à D) — attribuer `comptabilite:periode:cloturer`** — ✅ **servie par D**
  (auth-service **#54**, `dev` `3d382dd` : `CAB_ASSOCIE` seul, hors du jeton, libellé « Clôturer et rouvrir un mois » ;
  la garde de la comptabilité le lit par `GET /moi/droits`, `droits ∪ droitsHorsJeton`). Texte d'origine : le droit est déclaré au manifeste `comptabilite` 0.7.0 (source `manifestes/comptabilite.manifest.ts`,
  recopiée au catalogue par B) ; l'attribuer au rôle **`CAB_ASSOCIE` seul**, comme `comptabilite:exercice:cloturer`
  (D-971-2 : `CAB_COLLABORATEUR` ne l'a pas). Il garde la clôture ET la réouverture d'un mois (FE-160, question 2 : même
  droit). Sans lui, les deux routes rendent 403 `DROIT_INSUFFISANT` ; rien d'autre n'attend.

- **→ D (01/12, STORY-1142) : `dossier-service` (prêté à D) — le miroir des paquets** — **servie par D** (01/12) :
  prospera-dossier-service **#64**, `dev` **`f73ebaf`** (`syscohada-revise@2.4` et `smt-togo@1.1` au miroir ; la garde
  `registre-pays.coherence` est verte pour bilan et balance). Texte d'origine :
  ajouter `syscohada-revise@2.4` et `smt-togo@1.1` à `src/modules/pays/paquets-packages.miroir.ts` (patron de 701 et 671 :
  zone `OHADA`, pays de leur `meta`, `packageDans: ['balance-service', 'bilan-service']`). `registre-pays.coherence.spec`
  (garde locale qui lit les dépôts voisins) rougit sur le poste jusque-là ; l'image ne la joue pas.
- **→ C (01/12, STORY-1142) : la table de passage de la liasse (`bilan-service`)** — **ouverte, décision attendue** :
  2393 « Ouvrages d'infrastructure en cours » (texte, p. 233) est rangé en `AL` (aménagements) depuis STORY-676, d'après
  un libellé de site ; au sens du texte il va avec 233 en `AK` ; 2394 et 2395 (aménagements en cours) tombent en `AK` par
  239. Et 687, gardé « hors texte » dans `@2.4` parce que la table le range en `RN`. 1142 ne les corrige pas (AC-4 : la
  liasse ne bouge pas) ; une correction serait un `@2.5` (fiche STORY-1142, D-1142-8).
- **→ A (01/12, STORY-1142) : information** — le plan servi aux dossiers `syscohada-revise@2.4` porte les libellés du
  texte (capitales pour les comptes à 2 et 3 chiffres) ; la console peut citer `@2.4` et `smt-togo@1.1`
  (`referentiels-servis.ts`, miroir manuel) ; `CompteReferentielDto` de bilan : `sensNormal`, `categorie`, `page`,
  `horsTexte` facultatifs.

- **→ D (01/12, ouverture du lot 8 de B) : les demandes de A sur `document-service`, qui est à vous au lot 8** — **point (1)
  ✅ servi par D** (les deux fuites de FE-151 : prospera-ocr-service **#44**, `dev` `e6ce40a` ; stories **#1097**, `main`
  `9c828ff`) ; **points (2), (3) et (5) ✅ servis par D** (prospera-ocr-service **#45**, `dev` `cc5ad5a` ; docs **#1105** ;
  le relais du (5) par le BFF : ordre « b » de B, BFF #48) ; **point (4) ouvert chez D** (ira avec 1175, 1176)
  (journal de A, 29/11 et 30/11 ; détail dans `frontend-stories/FE-143.md`, `FE-151.md`, `FE-166.md` → `FE-172.md`,
  `AP-51`) : (1) ⚠️ **deux fuites** (FE-151, points 2 et 3) : une suggestion `MEMOIRE_CABINET` et la liste du cabinet
  rendent `boiteId` et `cote` de la boîte d'un autre client ; un bulletin de paie fait retenir le tiers, rendu à tout
  membre qui a `ged:piece:consulter` ; (2) `indexation.source` facultatif avec le `memoireId` (FE-151, point 1) ;
  (3) un `dossierId` ou `fondsNumero` facultatif à `POST /lots` et `GET …/lots?fonds=` (FE-143, avant son code) ;
  (4) empreinte SHA-256 du contenu, HEIC des iPhone, lien pièce ↔ ligne de demande (FE-166 → 172) ; (5) compteur
  « archives scellées » et nom du cabinet (AP-51). B ne les sert pas : le dépôt est passé à D (« Passations », 01/12).

- **→ D (27/11, STORY-1124 j) : la route de service du fiscal sous le limiteur par adresse — non bloquante.** — ✅ **servie
  par D** (STORY-562, prospera-fiscal-service **#96**, `dev` `81e7605` ; journal de D, #1065, `main` `02823a8`) :
  `@SkipThrottle()` sur `PiecesDepotServiceController` ; `pieces-depot-service.limiteur.spec.ts` : 150 appels par minute
  sans 429, mutation rouge. Aucun changement de la route ni du fait ; D a aussi marqué « h » servie chez lui. Texte
  d'origine : Sur la pile,
  `GET /api/v1/service/organisations/{orgId}/pieces-depot/…` a rendu **429** à la GED après 100 appels en une minute (le
  `ThrottlerGuard` global du fiscal, `THROTTLE_LIMIT` 100 par défaut). La GED n'en abuse plus (D-1124-34), mais la reprise des
  attentes d'un dossier à l'ouverture d'un fonds lit toutes ses pièces d'un coup : au-delà de cent, des 429, que la GED traite
  en source indisponible (l'attente reste, reprise au fait suivant du dossier). Proposition : `@SkipThrottle()` sur
  `PiecesDepotServiceController` (le jeton de service la garde déjà), ou une limite propre à l'appelant de service. Défaut de B
  en attendant : rien ; aucune perte.

- **→ A (2026-11-27, STORY-1131) : l'écran d'export de la coque `instance` est débloqué par STORY-1131** (EPIC-145 FR-43,
  EPIC-147 « 30 jours pour exporter ou signer ») — `GET /api/instance/v1/administration/{organisationId}/exports/{module}`
  (chemin du service `/api/v1/…`, catalogue `dev` `4d01a70`), `format` = `json` | `csv`, `objet` (exigé en CSV) ; le jeton du
  membre doit porter `instance:donnees:exporter` (associé du cabinet, DG du distributeur, ou attribué par l'organisation) ;
  ouvert dans tout état publié sauf `NON_INSTALLE` (la liste des modules : l'état publié). Réponse : `export-c13-reponse@1`
  (JSON) ou le fichier CSV (`Content-Disposition`) ; refus : 403 `DROIT_EXPORT_REQUIS` | `MODULE_NON_INSTALLE` |
  `ORGANISATION_HORS_JETON`, 404 `MODULE_INCONNU`, 400/422 du module (`FORMAT_NON_SERVI`, `OBJET_REQUIS`, `OBJET_INCONNU`),
  502/503 `EXPORT_INDISPONIBLE` (`details.raison`). Types : `prospera-plateforme@contrats-instance-v1.1`
  (`instance-c13.openapi.json`, `export-c13-reponse.schema.json`). Prouvé par un appel réel sur pile neuve (fiche 1131,
  « Preuves »). Aussi : un cabinet qui n'ouvre que `declarations` voit désormais ses `fiscalite:*` dans `droitsEffectifs`.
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

- **→ A (2026-11-27, STORY-1137) : l'installation des modules d'un essai est débloquée par STORY-1137** — `POST
  /admin/essais` du BFF accepte `installation: { modules, referentiels }` (« Installer balance et bilan »,
  `syscohada-revise@2.3`) et rend `installation` (`statut` TERMINE | EN_ATTENTE | EN_COURS | REFUSEE, `planId`, `code`) ;
  route servie et relayée, prouvée par un appel réel au BFF (`modules-dans-l-essai`, pile neuve). L'écran (AP-57) est à A ;
  types à régénérer. — information.

- **→ C (2026-11-27, STORY-1137) : la garde de `balance-service` sans KYC dans l'essai** (ticket « modules ouverts dans
  l'essai », point 3 ; D-L7B-4) — **déjà servie par STORY-1019** (`ab4e468`) : rien à faire. STORY-1137 lève
  `balance-essai` (`INSTANCE_ESPACE=ESSAI`) dans la pile de la recette, installé par le moteur de l'essai à l'ouverture,
  et un prospect sans KYC y lit les balances du jeu du cabinet. Un défaut révélé deviendrait un ticket et une demande ici.
  — information (message envoyé).
- **→ D (2026-11-27, STORY-1137) : la garde de `bilan-service` sans KYC dans l'essai** (même ticket, point 3) — **déjà
  servie par STORY-1079** (`7ed3335`, Q-D-17 confirmée) : rien à faire. `bilan-essai` est levé de même et ouvert par le
  prospect. — information (message envoyé).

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
- **→ D (2026-11-26, STORY-1129)** : même règle pour vos modules qui ont une adresse dans un espace (`commande`, `terrain`,
  `assureur-fictif` dans `.env.essai.example`) : par l'offre et `POST /installations`, plus par le `PUT`. Vos services ne
  changent pas. — information (message envoyé).

- **→ A (2026-11-26, STORY-1128) : relire `contrat-etat-publie-v1.1`, et brancher la doublure de la coque sur la copie
  publiée** — **information, non bloquante.** Le seul écart à la v1 que A a relue est `module.referentiels` (facultatif,
  STORY-1127). Le contrat est figé (un octet = une version, règle dans le README du catalogue). La coque (AD-23) et l'app du
  cabinet (EPIC-159, types générés) peuvent épingler `prospera-plateforme/contrats/etat-publie/` à l'étiquette
  `contrat-etat-publie-v1.1`. Inventaire : `stories/STORY-1128.md`, « Inventaire ».
- **→ C et D (2026-11-26, STORY-1128) : ce qui reste avant de retirer `entitlement.changed`** — **information.** Relevé du
  26/11 (`stories/STORY-1128.md`, « Ce qui reste avant de retirer `entitlement.changed` ») : chez **C**, `balance-service` et le
  fiscal (avec D) lisent encore `config` et `referentiels` dans `entitlement.changed` ; chez **D**, `bilan`, `assurance`
  (`config`, `referentiels` : la liste est servie depuis STORY-1127), `notification`, et les six services du socle
  `etat-des-modules` (ventes, terrain, recouvrement, pilotage, croissance, assureur-fictif), qui ne lisent **pas encore**
  l'état publié. `config` n'existe pas dans l'état publié : `module.interrupteurs` (au contrat, toujours vide) doit d'abord
  être tenu par B (STORY-1131 ou 1135). Aucun retrait n'est demandé avant ; chacun bascule à sa semaine, double lecture d'abord.
  **→ D** aussi : `assurance`, `liaison-assureur` et `sinistres` gardent une copie de `garde-etat-publie` **sans test de
  copie** (les autres services en ont un : empreinte de `ORIGINE.json`, et le voisin `prospera-plateforme`).

- **→ C (2026-11-26, STORY-1124) : publier `comptabilite.facture.desinscrite` v1 à l'abandon d'un brouillard né d'une
  facture inscrite** (`prospera-comptabilite-service`) — **acceptée par C le 26/11, placée dans sa STORY-338, schéma repris
  tel quel** (la GED est prête sur `dev` depuis document-service #38, `b18d3ad` ; à la fusion de C, B recopie son octet).
  Relu le 26/11 sur `dev` `e4a53cc` : `BrouillardService.abandonner` supprime le brouillard, consigne
  `ECRITURE_ABANDONNEE` et rend la facture inscriptible (`MemoireDesChoixService.surAbandon`) dans une transaction, sans
  aucun fait ; la GED garde donc la copie rangée par `comptabilite.facture.inscrite`, et une réinscription entre une
  seconde fois au fonds (D-1100-3). **Demandé** :
  - **quand** : dans la transaction de l'abandon, par l'outbox, **seulement** si le brouillard est né d'une facture (la
    pièce du lot qui portait `inscription.ecritureId` ; `surAbandon` la trouve déjà) ; topic **`comptabilite.facture.desinscrite`**,
    clé `organisationId`, en-têtes `eventId` et `schemaVersion` posés par le relais (comme l'inscription) ;
  - **forme** (schéma JSON 2020-12, `additionalProperties: false`, à mettre dans `contrat/schemas/comptabilite.facture.desinscrite.v1.json`,
    sujet neuf au registre en BACKWARD, manifeste `comptabilite` en `publie`) : `{ eventId (uuid), schemaVersion: 1,
    organisationId, dossierId, exerciceId, ecritureId, lotId (24 hex chacun), numeroProvisoire, pieceId (64 hex, le
    SHA-256 du fichier), motif: "BROUILLARD_ABANDONNE", desinscriteLe (date-time), desinscritePar (non vide) }`, tous
    requis — **ni montant, ni tiers, ni ligne** ; le texte proposé à l'octet est
    `prospera-ocr-service/contrat/consommes/comptabilite.facture.desinscrite.v1.json` (sur `dev`, sha256 `86a50e6f…2ecf`) :
    le prendre tel quel épargne une recopie ; s'il change, B recopie le vôtre (la GED écarte un message hors de sa copie,
    sans rien retirer) ;
  - **ce que fait la GED** (déjà livré par STORY-1124, groupe `ged.comptabilite`) : la copie jamais versée sort du fonds,
    la copie versée est gardée et marquée, une attente ne se range plus ; elle n'a besoin que de `organisationId`,
    `dossierId`, `ecritureId`, `desinscriteLe`, `eventId`.
  **Choix par défaut de B** : tant que le fait n'est pas publié, rien ne change pour le cabinet (la copie reste, comme
  aujourd'hui). Prévenu par message (session `moneyvibes-apps-86`).

- **→ C (2026-11-26, suite de STORY-953, D-L7B-9) : information — le contrat de l'export C13 est publié dans
  `prospera-plateforme/contrats/instance/`** (`export-c13-reponse.schema.json`, `export-c13-csv.cas.json`,
  `instance-c13.openapi.json` 1.1.0 ; plateforme #41, `d68a468`, étiquette `contrats-instance-v1.1` ; « ⚠ Contrats » du 26/11). Il
  décrit ce que `balance-service` sert depuis STORY-1021, sans écart : les huit cas du CSV passent contre
  `instance-c13/export-csv.ts` (`dev` `44be0c1`), à l'octet. Rien n'est demandé de neuf ; quand C recopie, le garde de
  copie (`contrat/copie.invariant.spec.ts`) attend l'origine `prospera-plateforme@contrats-instance-v1 ` (espace
  compris) : à ajuster pour `contrats-instance-v1.1`. Pas d'urgence.

- **→ D (2026-11-26, STORY-1123) : la cloche et l'e-mail des alertes de l'archiviste (`prospera-notification-service`)**
  — ✅ **servie par C** (STORY-1166, dans le dépôt prêté par D : prospera-notification-service **#94**, `dev` `ee1a931` ;
  stories **#1106**, `main` `2b1668a`). Écarts acceptés par B : un consommateur dédié et la porte interne au lieu de la
  liste `EVENEMENTS_DECLENCHEURS` (une règle écrite par chaque cabinet : rien ne partirait sans elle, D-1166-1) ; aucun
  lien dans les messages (notification ne connaît pas l'adresse du front, D-1166-10). Les destinataires suivent le choix
  par défaut de B. Texte d'origine : sans urgence (rien ne bloque B). La GED du cabinet publie cinq faits (document-service #37, schémas au
  dépôt `prospera-ocr-service/contrat/schemas/<topic>.json`, sujets `<topic>-value` au registre en BACKWARD ; clé
  `organisationId` ; enveloppe `eventId`, `schemaVersion: 1`, `occurredAt`, `organisationId`, `emisLe` dans la charge ;
  forme au « ⚠ Contrats » du 26/11 et dans `stories/STORY-1123.md`). Demandé : les ajouter à la liste fermée des
  déclencheurs (`EVENEMENTS_DECLENCHEURS`), avec un gabarit de cloche et d'e-mail chacun, envoyés aux **`destinataires`**
  du fait (identifiants d'utilisateur ; la GED remet la liste, FR-N28).
  | Topic | Cloche (objet) | E-mail (corps, en clair) | Destinataires |
  |---|---|---|---|
  | `ged.original.retour-en-retard` | « Original non rentré : {joursDeRetard} j de retard » | la boîte `{cote}` du fonds `{fondsNumero}`, retour prévu le `{retourPrevuLe}` ; palier 1, 7, 30 ; lien vers les sorties en retard | `destinataires` (qui a sorti, le responsable du dossier) |
  | `ged.conservation.echeance-proche` | « {pieces} pièce(s) arrivent à échéance de conservation » | fonds `{fondsNumero}`, dont `{dontEchues}` déjà échues, première échéance `{premiereEcheance}`, horizon `{jusquau}` ; lien vers `GET …/ged/cabinet/pieces-echues` | `destinataires` (le responsable du dossier) |
  | `ged.quota.depasse` | « Quota d'archivage dépassé » | `{volumeOctets}` stockés pour `{quotaOctets}` ; le dépôt n'est pas bloqué | **vide** : choix par défaut demandé, l'administrateur du cabinet (`TENANT_ADMIN`) |
  | `ged.integrite.ecart` | « Contrôle d'intégrité : {enEcart} fonds en écart » (ou « journal rompu » si `journalOk: false`) | campagne `{campagneId}` (`{origine}`), lien vers la campagne | `destinataires` (qui l'a demandée) ; **vide** pour une campagne périodique : l'administrateur du cabinet |
  | `ged.destruction.changed` | selon `etat` : « Destruction {destruction} à viser » (`PROPOSEE`), « visée » / « refusée » / « accordée par le client » / « abandonnée » / « exécutée, procès-verbal {procesVerbal} » | fonds `{fondsNumero}`, `{pieces}` pièce(s) ; lien vers la destruction | `destinataires` (les personnes de la destruction sauf `par`) ; **vide** pour `PROPOSEE` : les associés qui visent (si `notification` ne sait pas les trouver, l'administrateur du cabinet) |
  Aucun fait ne porte de contenu de pièce, de nom de client, de motif ni d'emprunteur : le gabarit nomme le fonds et
  la boîte par leurs numéros. **Choix par défaut de B** : les alertes se lisent dans l'application (`GET …/sorties?enRetard=true`,
  `GET …/pieces-echues`, `GET …/quota`, les campagnes, les destructions) ; aucun message ne part tant que `notification` ne
  consomme pas ces topics.
- **→ A (2026-11-26) : AP-51 — la console voit l'archivage de chaque cabinet, débloquée par STORY-1125** (BFF #45,
  `81817fe` sur `dev` ; document-service #39, `5c50ca6`) : `GET /api/v1/admin/archivage?mois=AAAA-MM` et `GET
  /api/v1/admin/orgs/{orgId}/archivage?du=&au=` (`org:read`), `PUT /api/v1/admin/orgs/{orgId}/archivage/quota` (corps `{
  quotaOctets: entier ≥ 1 | null, offre? }`, `entitlement:grant`). Des compteurs seulement (fonds, ouverts, fermés,
  pièces et pages versées, volume, boîtes cotées ; total et mois) et le bloc `quota` (`source` `OFFRE` | `SERVICE`,
  `depasse`, `utilisationPourcent`) ; refus `400 MOIS_INVALIDE`, `400 PERIODE_INVALIDE`, `403`, `503`. Prouvé par un appel
  réel au BFF construit contre la GED d'une pile (fiche, « Livraison »). Types depuis l'OpenAPI vivant ; l'écran est au lot 8.
- **→ A (2026-11-26) : FE-143 — les pièces échues de tout le cabinet sont servies par STORY-1123** (document-service
  #37, `7e65881` sur `dev`) : `GET /api/v1/ged/cabinet/pieces-echues?horizonJours=&curseur=&limite=`
  (`ged:fonds:gerer`) → `PiecesEchuesDuCabinetDestructionDto` (lignes de la liste d'un fonds plus `echue`, `fondsNumero`,
  `dossierId`, `raisonSociale` ; par échéance ; `400 CURSEUR_INVALIDE`). Rien n'est relayé par le BFF. — information,
  rien à faire avant le lot 8.
- **→ A (2026-11-26) : FE-143 — retrouver dans tous les fonds du cabinet est servi par STORY-1122** (document-service
  #36, `27f1e8d` sur `dev`) : `GET /api/v1/ged/cabinet/recherche` (`q`, `mois`, `nature`, `exercice`, `tiers`, `dateDu`,
  `dateAu`, `montantMin`, `montantMax`, `reference`, `rubrique`, `fonds`, `dossierId`, `limite` ≤ 100, `curseur`) →
  `ResultatsDeRechercheDto` (`fondsNumero`, `dossierId`, `raisonSociale`, cote de l'original) ; `GET
  …/fonds/{numero}/recherche` garde sa forme (mêmes résultats, curseur opaque). À afficher : un texte lu se cherche par
  mot entier, un tiers ou une référence par début de mot ; `400 CURSEUR_INVALIDE`, `503 CHIFFREMENT_INDISPONIBLE`.
  **Types à régénérer** depuis l'OpenAPI vivant. Rien n'est relayé par le BFF. — information, rien à faire avant le
  lot 8.
- **→ A (2026-11-26) : FE-143 — la destruction proposée, puis visée est servie par STORY-1121** (document-service #35,
  `023446c` sur `dev` ; droits par auth #51) : `GET …/fonds/{numero}/pieces-echues` (par pages, `echeance`, `blocage`),
  `POST`/`GET …/fonds/{numero}/gels`, `POST …/gels/{numero}/levee`, `POST`/`GET …/fonds/{numero}/destructions`, `GET
  …/destructions/{numero}` et `…/pieces`, `POST …/destructions/{numero}/visa`, `…/accord` (multipart : `decision`,
  `accordePar`, `accordeLe`, `fichier`), `…/abandon`, `…/execution` (202), `GET …/registre-des-destructions` ; documents
  `BDE-` et `PVD-` par `GET …/documents-probants/{numero}/pdf`. Refus à afficher : `409 PIECES_NON_DESTRUCTIBLES`
  (`details.pieces`), `VISA_PAR_LE_PROPOSANT`, `ETAT_DE_DESTRUCTION`, `410 PIECE_DETRUITE`, `410 EXPORT_DETRUIT`. **Types
  à régénérer** depuis l'OpenAPI vivant (DTO `…DestructionDto`). Rien n'est relayé par le BFF. — information, rien à
  faire avant le lot 8.
- **→ A (2026-11-25) : FE-143 — fin de mission et réversibilité servies par STORY-1120** (document-service #34,
  `b92ac18` sur `dev`) : `POST /api/v1/ged/cabinet/fonds/{numero}/fermeture` (la vue d'un fonds gagne `etat` et
  `fermeture`), `POST`/`GET …/fonds/{numero}/exports`, `GET …/exports/{numero}`, `GET …/exports/{numero}/volumes/{rang}`
  (`application/zip`, `attachment`, `X-Empreinte-Sha256`), `POST …/exports/{numero}/bordereau-de-restitution`, `POST`/`GET
  …/documents-probants/{numero}/exemplaire-signe` (multipart `fichier`, `signePar`, `signeLe`). Refus à afficher :
  `409 FONDS_FERME` (`details: { fermeLe, motif }`) sur les dépôts et versements d'un fonds fermé. **Types à régénérer**
  depuis l'OpenAPI vivant de `document-service` quand l'écran viendra (DTO `…ReversibiliteDto`). Rien n'est relayé par le
  BFF. — information, rien à faire avant le lot 8.

- **→ A (2026-11-25) : FE-143 — les routes de la valeur de preuve des archives sont servies par STORY-1119**
  (document-service #33, `b7b3f91` sur `dev`) : journal d'intégrité (`GET /api/v1/ged/cabinet/journal-integrite`,
  `…/verification`), contrôles des empreintes (`POST`/`GET …/controles-integrite`, `GET …/controles-integrite/{campagneId}`,
  `GET …/fonds/{numero}/controles-integrite`), documents probants (`POST …/fonds/{numero}/bordereaux/{rang}/attestation-de-numerisation`,
  `POST …/fonds/{numero}/certificat-d-integrite`, `GET …/fonds/{numero}/documents-probants`, `GET
  …/documents-probants/{numero}/pdf`). **Types à régénérer** depuis l'OpenAPI vivant de `document-service` quand l'écran
  viendra (DTO de réponse nommés `…IntegriteDto`, `DocumentProbantDto`) ; le PDF se lit en `attachment`, son empreinte
  dans `X-Empreinte-Sha256` (exposé au CORS). Rien n'est relayé par le BFF (l'app du cabinet appelle le service). —
  information, rien à faire avant le lot 8.

- **→ A (2026-11-25) : AP-55 débloquée par le correctif de STORY-917** (BFF #44 `0dfcf43`) : le `fetch` du lancement
  d'une installation (`POST /api/v1/admin/orgs/{orgId}/installations`) peut porter `Idempotency-Key` sans « échec
  réseau ». Le BFF construit l'a prouvé : il a reçu le préflight du navigateur (`204`, en-tête annoncé), puis le `POST`
  avec `Origin`, le bearer et la clé, relayé `201`, et le catalogue a reçu la clé (fiche STORY-917, « Preuves
  (correctif) »). Une même clé rejouée rend le même plan (`200`) ; une clé réemployée pour une autre demande rend `409
  CLE_IDEMPOTENCE_REUTILISEE`. `X-Request-Id` peut aussi partir du navigateur (il nomme la requête dans les journaux du
  BFF) ; `Retry-After` est lisible sur un `429` du BFF. Rien à régénérer. Le gate réel d'AP-55 est à rejouer avec
  l'en-tête remis. — **information** ; votre demande est servie (« Réponses »).

- **→ session de groupe (2026-11-25, STORY-1116) : un prospect n'ouvre aucun module dans son essai** —
  **ouverte, à placer avant la démo du 15/01**. `TICKET-BACKEND-modules-ouverts-dans-l-essai.md` : (1) le catalogue de
  l'essai ne charge que le jeu témoin (les jeux des verticales se montent à côté ; le profil de recette n'admet aucun
  volume) ; (2) rien n'installe un module dans l'espace d'essai (l'ouverture n'installe rien ; le BFF ne relaie les
  installations qu'au réel) ; (3) les gardes de `balance` (C) et de `bilan` (D) exigent un KYC `APPROVED` quel que soit
  l'espace, et l'essai n'a pas de KYC. Choix proposés par défaut dans le ticket : jeux copiés dans l'image du catalogue,
  l'ouverture installe les modules du jeu, garde sans palier KYC dans l'essai (décision d'architecture, AD-15). Ne
  bloque pas 1116 (essais à blanc, D-1116-1).

- ~~**→ B (2026-11-24, STORY-1115) : le premier membre d'un essai n'a pas de route**~~ — **servie le 24/11 par la
  suite de STORY-1112** (auth #50, catalogue #73, admin-panel #43, recette #30 ; « État » n° 11) ; ticket fermé. `TICKET-BACKEND-premier-membre-d-un-essai.md` :
  une organisation née par le moteur dans l'essai n'a aucun membre, et aucune route ne fait entrer son administrateur
  (`POST /users` exige un `TENANT_ADMIN` de l'organisation ; l'invitation au réel refuse l'essai, D-974-2). Auth,
  catalogue de l'essai (inviter `administrateur` à l'ouverture), BFF si besoin ; **→ A** l'écran ensuite. La recette
  `essai-mise-en-service` pose ce seul membre en base (D-1115-6) et ne posera plus rien quand la route existera.
- **← D (2026-11-24, journal de D, stories #812, Q-D-12 répondue) : la fiche légale et les comptes d'encaissement,
  publiés pour la facture (STORY-1073 de D en dépend)** — **retirée le 24/11 au soir : D la fait lui-même dans
  STORY-1073** (consigne de l'utilisateur ; dossier et paiement prêtés à D, voir « Passations »). Les deux stories
  ci-dessous ne seront pas écrites par B ; le consommateur de `facturation.avoir.emis@1` reste à B, seul, après le
  retour de `paiement`. Placement d'avant :
  (1) une story **`dossier-service`** (B le garde par défaut : le plan du lot 6 ne l'attribue à personne) — les champs
  facultatifs de la fiche légale dans `DossierEtatV1` (`dossier.created` / `dossier.updated`, `schemaVersion`
  inchangé) et le rejeu de l'état courant des dossiers propres ; (2) une story **`paiement`** — les comptes
  d'encaissement publiés (un fait d'état par compte, sans secret), **groupée avec le consommateur de
  `facturation.avoir.emis@1`** (demande de 1066, point 3, D-979-14). Identifiants neufs réservés à l'écriture de leurs
  fiches ; « ⚠ Contrats » avant le code.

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
- **→ C (2026-11-24, STORY-979), information : « l'archiviste ne lit rien d'autre du dossier »** est tenu par les
  droits d'auth (aucun droit hors de `ged`). Ce qu'un service accorde encore au rôle socle (`TENANT_USER`) sans lire de
  droit n'est pas dans auth : à vérifier dans `ged` le jour où un archiviste s'y connecte (D-979-5). — information.

- **→ A (2026-11-24) : AP-55 débloquée par STORY-1080** (catalogue #67, BFF #38, recette #27). Le moteur installe le
  cabinet par `POST /installations` (six vérifications de balance et de bilan servies, `VERT`) ; la console peut
  quitter le `PUT …/entitlements/{module}` pour l'installation (AC-5 d'AP-55 : la condition « 1080 fusionnée et la
  recette passe par `POST /installations` » est remplie ; le `PUT` reste servi pour la sanction et sa levée). Routes du
  BFF à appeler : `GET|PUT /admin/orgs/{orgId}/offre`, `POST|GET /admin/orgs/{orgId}/installations`,
  `GET …/installations/{planId}`, `POST …/{planId}/reprendre` (inchangées) et **`GET /admin/orgs/{orgId}/etat-publie`**
  (neuve, `org:read`, `EtatPublieOrganisationDto` : `espace`, `heureDeReference`, `modules[] { code, libelle, etat
  (neuf états), finLe?, effacementLe?, versionCode?, acquis? }` ; 404 `ORGANISATION_INCONNUE` quand l'organisation n'a
  encore ni offre ni droit). Types à régénérer depuis l'OpenAPI du BFF (`referentiels` y est désormais typé). Preuve :
  la recette `cabinet-moteur` installe une organisation par ces relais et y lit `EN_SERVICE`, `SUSPENDU`,
  `NON_INSTALLE`. — **information** ; votre demande du 24/11 est servie (« Réponses »). AP-55 est sortie de
  votre lot 6 par l'amendement du 24/11 (lot 7) : le backend l'attend, prêt.

- **→ A (2026-11-18, STORY-970) : la clôture comptable ne touche pas dossier-service ; deux verrous** — **information**,
  aucune action demandée (D-970-1). L'exercice et sa clôture administrative restent chez vous (`POST …/clore`,
  `POST …/rouvrir`, Q8). La comptabilité a son propre état « clôturé » : le sceau de la chaîne de piste de l'exercice,
  posé par `POST /api/v1/dossiers/{d}/exercices/{e}/cloture` et levé par `…/cloture/reouverture` (motif tracé). Une
  écriture exige l'exercice OUVERT chez vous ET non scellé chez nous. Conséquences de votre Q8, sans rien vous
  demander : (1) la clôture comptable de N vient APRÈS votre `clore` de N et votre ouverture de N+1 (les à-nouveaux
  vont dans N+1, qui doit être OUVERT chez vous) ; (2) pour corriger N après sa clôture, un `TENANT_ADMIN` doit aussi
  rouvrir N chez vous, donc y clore N+1 d'abord ; nos refus le disent (`EXERCICE_CLOS`, `details.statut` = `CLOS`
  chez vous, `CLOTURE` chez nous). **Question, sans urgence** : voulez-vous un jour permettre de rouvrir N alors que
  N+1 est OUVERT, pour un exercice tenu au journal ? **Choix par défaut** : rien ne change chez vous.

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

- **→ D (2026-11-17) : D-1059 est débloquée — la Créance s'ouvre, son état se lit sur le fil, ses compteurs se
  lisent par une route** — **information** (STORY-965, paiement #123, `dev` `ad35786` ; fiche `stories/STORY-965.md`).
  - **Ouvrir** : comme annoncé par 963, `PUT {PAIEMENT}/api/v1/creances/sources/FACTURE/{factureId}` (rejouable).
  - **Lire l'état** : topic `paiement.creance.changed` (contrat @1, `schemaVersion: 1`), clé `orgId`, schéma au
    registre (`paiement.creance.changed-value`, BACKWARD). `creanceId` = `FACTURE:<factureId>` ; gardez par
    `creanceId` la plus haute `revision`. Les champs de `FaitCreance` y sont sous leurs noms (`tiersId`,
    `perimetre`, `devise`, `statut`, `restantCertainMineur`, `restantAfficheMineur`, `echeanceLe`), plus
    `cleRegistre`, `cause`, `montantDeclareMineur`, `montantExigibleMineur`, `tropPercuMineur`, `livraisonId`,
    `lueLe`. L'état part dans la transaction de chaque changement (ouverture, encaissement, déclaration, validation,
    affectation, contre-passation, clôture) ; l'engagement de `commande` peut baisser à sa réception (§1.5).
  - **Le crédit du tiers** : `paiement.credit-tiers.changed@1` n'existe pas encore (crédit du tiers (2)). D'ici là,
    le crédit du tiers est le trop-perçu : un `FaitCreditTiers` se déduit de chaque état (`creditId =
    TROP_PERCU:<creanceId>`, même `revision`, `soldeMineur = tropPercuMineur`). Votre source `creditsTiers` peut donc
    passer `PRESENTE` dès que vous lisez ce topic.
  - **Les compteurs d'un tiers** : `GET {PAIEMENT}/api/v1/creances/tiers/{tiersId}/compteurs?perimetre=SOCIETE`, droit
    `paiement:creance:consulter` (hors du jeton : il doit être dans `droitsHorsJeton` du rôle, annexe B), calculés
    par `encours-v1` (même copie que la vôtre) : ouvertes, échues, restants, échu, retard, crédit du tiers ; aucun
    encours (l'engagement est chez vous).
  - **Reporté** : le consommateur de `facturation.facture.emise@1`. Dites ici les noms de champs du fait ; B
    l'écrira (il appellera la même `OuvrirLaCreance`). La route reste le chemin de 1059.
  - Une Créance du périmètre d'un freelance ne publie rien sur ce topic.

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

- **→ C (2026-11-17) : la comptabilité lit `GET /api/v1/dossiers/{dossierId}/pieces?pieceId=` de `document-service`**
  — **information**, rien n'est demandé (STORY-962, D-962-4). À la saisie d'une écriture, la comptabilité vérifie la
  pièce justificative citée : elle appelle cette route avec le jeton du membre (borne 3 s) et cherche, dans la liste,
  la pièce qui porte exactement ce `pieceId`. Elle garde `id` (comme `documentId`) et `type`. Liste vide ou 404 : la
  saisie est refusée (`PIECE_JUSTIFICATIVE_INCONNUE`) ; autre statut ou réponse hors contrat : 503. Si cette route, le
  filtre `pieceId` ou les champs `id`, `type`, `pieceId` devaient changer, le dire ici avant la fusion. Le jeton
  présenté doit porter l'audience `document-service` (c'est déjà le cas du compose racine).

- **→ D (2026-11-17) : les 15 rôles du distributeur sont servis, D-1053 est débloquée** — **information** (STORY-960,
  auth #42, `dev` `8d48710` ; fiche `stories/STORY-960.md`, § « Ce que D lit pour D-1053 »).
  - **Le jeton** : `org`, `dv` et le claim neuf `roleMetier` (`DIST_DG`, `DIST_SUPERVISEUR`…), absent pour un membre
    sans rôle. Il dit QUI, pas ce qu'il peut : ne décidez pas d'un droit sur `roleMetier` (une surcharge retire un
    droit sans changer le nom du rôle). `perms[]` ne porte que les 24 droits du jeton : aucun droit de vos modules.
  - **Les droits** : `GET {AUTH}/api/v1/moi/droits?organisationId=<org du jeton>` avec le jeton du membre. Les droits
    de tenant effectifs sont **`droits ∪ droitsHorsJeton`** (vos modules sont tous dans `droitsHorsJeton`). Cache
    `(membre, organisation, dv)`, 60 s au plus ; un jeton au `dv` plus grand force la relecture ; auth injoignable ⇒
    on ferme. Invalidation : `identity.droits.changed@1`, sur `dv` ; `roleMetierAttribue` y dit le rôle attribué
    après le changement (`null` : aucun).
  - **La table** : annexe B.2, recopiée ligne à ligne dans `auth-service/src/modules/rbac/table-d-acces-distributeur.ts`
    (vérifiée contre le PRD par un test). Les cinq `reseau:*` y sont : `noeud:consulter` (DG, DC, RESP_VENTES,
    SUPERVISEUR, RESP_STOCK, CONTROLE_GESTION, DIST_ADMIN), `noeud:modifier` (DC, DIST_ADMIN), `decoupage:modifier`
    (DC), `affectation:modifier` (DC, RESP_VENTES, DIST_ADMIN), `portee:attribuer` (DIST_ADMIN, DG).
  - **Le périmètre** reste dans `reseau.portee.changed@1` (le vôtre) : auth ne publie aucune portée.
  - ⚠ **Un membre sans rôle `DIST_*` n'a aucun droit** (D-960-12) : `TENANT_ADMIN` n'est plus « les cinq `reseau:*` ».
    Pour vos recettes : le dirigeant (le fondateur) attribue un rôle par
    `PUT /api/v1/organizations/me/members/{userId}/tenant-role { role }` ; `DIST_DG` et `DIST_DAF` portent
    `reprise:lot:valider` et ne s'attribuent que par lui (D-960-9). Paramètres de `commande` (D-1049-4, « DIST_ADMIN
    et le DG ») : l'annexe B ne nomme pas de droit pour eux ; à vous de choisir entre un droit neuf (à demander ici,
    il entrera hors du jeton) et `roleMetier`.

- **→ A (2026-11-17) : le plan de journaux est déclaré dans la comptabilité, pas dans vos paquets** — **information**,
  aucune action demandée (STORY-961, D-961-1). Vos paquets de référentiel (balance-service) portent le plan de comptes,
  pas de plan de journaux ; la comptabilité, seule à en lire un, le déclare par référentiel dans
  `src/journaux/plans-de-journaux.json` (`plans-de-journaux@1` : SN, SMT, SFD-BCEAO, CIMA ; six journaux). Si vous
  voulez un jour le porter dans les paquets, dites-le ici : seul le chargeur de la comptabilité changera.

- **→ A (2026-11-17) : la tenue d'un exercice est déclarée dans la comptabilité** — **information**, aucune action
  demandée (STORY-959, D-959-5 et D-959-6). Q1 (D-L3-4) est appliquée côté comptabilité : un exercice ouvert aux
  `CAHIERS` ne s'ouvre pas au `JOURNAL`, et l'inverse (409 `TENUE_EXCLUSIVE`). La comptabilité ne lit pas les cahiers
  de balance-service. L'Atelier ne sait donc pas encore qu'un exercice est tenu au journal. Pour le savoir sans rien
  attendre : `GET {COMPTABILITE}/api/v1/dossiers/{d}/exercices/{e}/tenue` (404 `EXERCICE_NON_OUVERT` si rien n'est
  choisi), avec le jeton du membre. Si vous voulez refuser un cahier sur un exercice tenu au journal, dites-le ici :
  B publiera `comptabilite.tenue.changed@1` (outbox, registre), annoncé dans « ⚠ Contrats ».

- **→ A (2026-11-17) : `prospera-comptabilite-service` existe, port 3420** — **information**, aucune action avant
  B-967 (STORY-958, D-958-8). Le service n'entre pas encore dans la recette : le catalogue ne connaît pas encore le
  module et la comptabilité ne publie rien. À la première recette croisée (la balance dérivée, B-967), B demandera ici :
  le service dans `docker-compose.recette.yml` (port 3420, `DOSSIER_SERVICE_URL`, `AUTH_*`) et `comptabilite-service`
  dans l'`AUTH_AUDIENCE` de l'IdP. **Ce que la comptabilité lit de dossier-service dès maintenant** (sans rien vous
  demander) : `GET /dossiers/{id}` (`id`, `orgId`, `referentielComptable`) et `GET /dossiers/{id}/axes?exerciceId=`
  (`effectifs.decision.systemeComptable`, `effectifs.herite`, `effectifs.exercice`), avec le jeton du membre. Un
  renommage de ces champs est à annoncer à B.

- **→ D (2026-11-17) : `prospera-notification-service` est à vous, D-1051 est débloquée** — **information**.
  Passation écrite plus haut (« Passations ») : dernier commit de B sur `dev` `5e6c553` (STORY-957, notification #89).
  La supervision Kafka y est corrigée, avec preuve sur pile. Pour prévenir l'assuré (1051, 1054), partez de
  `src/modules/declenchement/` (les faits qui déclenchent un envoi) et des modèles système. **AC-5** refuse toute
  minuterie : les relances de pièces espacées de 5 jours passent par une file BullMQ.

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

- **→ D (2026-11-17) : `encours/` est au README de `prospera-plateforme`, et `kit-cible` 1.0.1 est étiqueté** —
  **information** (D-L3-5, STORY-956, plateforme #22, `189183f`). **D-1047 et D-1055 sont débloquées.**
  - **`encours/`** : `npm test` joue déjà `encours/test/**/*.test.ts` et le typecheck lit `encours/**/*.ts`, avant
    même votre premier fichier, sans PR de B. La garde `test/scripts-racines.test.ts` le vérifie. Forme attendue :
    `src/`, `test/`, `scripts/` ; pas de dépendance propre (à demander ici).
  - **D-1055** : copier `bibliotheques/kit-cible/distribution/` à `kit-cible-v1.0.1`, et jamais la 1.0.0, avec
    `git -c core.autocrlf=false show`. Le banc de conformité de `reseau` fournit `panne`
    (`new PanneDeConformite()`) et enveloppe chaque raccord par `panne.envelopper(raccord)`. Une clé en double dans un
    lot est désormais refusée (422 `CLE_EN_DOUBLE`) : la Reprise doit dédoublonner.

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

- **→ A (2026-11-16) : `/moi/droits` est servi, pour A-919 (étape 3 de l'ADR, côté fiscal)** — **information**
  (STORY-949).
  - **La route** : `GET {AUTH}/api/v1/moi/droits?organisationId=<org du jeton>`, en présentant le jeton de
    l'utilisateur tel quel. 200 : `droits` (tenant), `droitsPlateforme`, `dv`. Ce que la garde fiscale compare à
    `perms[]`, c'est `droits ∪ droitsPlateforme`.
  - **`dv`** : la version des droits du membre dans l'organisation, entier croissant (absent ou 0 : jamais changé
    depuis 949). Le jeton la porte (claim `dv`) : un cache tenu à une version **inférieure** au `dv` du jeton se relit.
  - **L'invalidation** : `identity.droits.changed@1` (clé `organisationId`, champs `userId`, `organisationId`, `dv`).
    Retirer l'entrée seulement si l'événement porte un `dv` **supérieur** à celui du cache.
  - **Le cache** : 60 s au plus. Auth injoignable : la double lecture se tait, le jeton décide (pendant la double
    lecture) ; après la bascule, on ferme.
  - **Le patron** : `platform-catalog-service/src/droits-hors-du-jeton/` (cache, client, consommateur, double lecture,
    et leurs tests).
  - Un jeton dont le `dv` est plus ancien que la résolution donne un écart **attendu** (`JETON_PLUS_ANCIEN`) : ne pas
    le compter comme un défaut.

- **→ A, C, D (2026-11-16) : servir les routes de vérification de vos modules** — **information** (STORY-944). Le moteur
  installe un module seulement si chacune de ses vérifications répond `VERT` au contrat
  `verification-installation@1` (voir « ⚠ Contrats »). À faire à la gate de chaque module, avant son installation
  par le moteur : pour le cabinet, avant A-918.

- **→ A (2026-11-16) : relire `kit-cible` 1.0.0 avant le 04/12** (EPIC-161 : « relu par Dev A ») — **servie** par
  A le 16/11 (verdict : 1.0.1 nécessaire), corrigée par STORY-956 ; relecture de la 1.0.1 demandée plus haut.
  Étiquette `kit-cible-v1.0.0` sur `prospera-plateforme` (`789a11a`, STORY-947). À lire : `bibliotheques/kit-cible/src/`
  (`cible.ts`, `conformite.ts`, `mongodb.ts`), la fiche `stories/STORY-947.md` (D-947-1 → 10) et le README de la
  plateforme (section du kit). Ce qu'on attend de la relecture : la suite de conformité couvre-t-elle ce qu'un point
  d'import de `pdv` doit prouver ? la distribution CommonJS se copie-t-elle sans heurt dans un service NestJS ? Verdict
  dans le journal de A ; un défaut devient une **1.0.1**, corrigée par B dans le kit, jamais dans le dépôt de la cible.

- **→ C (2026-11-16) : les codes des domaines de `liaison-assureur`** — **question, répondue** par C (stories #1314,
  `main` `b00b7b1`, D-984-9 : codes gardés, AD-2 amendé). Le manifeste publié de
  `liaison-assureur` déclare `assurance.contrats`, `sinistres.dossiers` et `ged.documents-sinistres` : le préfixe du
  **code** n'est pas le module, alors que la spine de Connecteurs (AD-2) écrit `<module>.<domaine>`. Le catalogue ne le
  refuse pas (STORY-954, D-954-3 : seuls les objets doivent être du module) pour ne pas casser ce manifeste. À trancher
  par C : soit le pont déclare les domaines des modules qu'il sert (alors AD-2 l'écrit), soit les codes deviennent
  `liaison-assureur.<domaine>`. Choix par défaut : rien ne change tant que C ne répond pas.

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

- ✅ **← C (09/12, PRA-09) : catalogue — `GET /mises-en-service/{org}` et `GET /essais/{org}` ouverts au membre qui
  détient `instance:bilan:consulter`** — **servie** (catalogue **#144** (`dev` `122485a`), 10/12). Routes contextuelles (D-PRA09-B-1) : la console
  (`org:read`) lit toujours, pour toute organisation ; le membre lit **son** organisation avec le droit, même corps
  (D-PRA09-B-2 : aucun champ retiré, ce sont les données de son organisation) ; sinon 403 `ORGANISATION_HORS_JETON` ou
  `DROIT_BILAN_REQUIS` (`details.droit`). BFF `admin-panel` inchangé (D-PRA09-B-3 : ses relais sont ceux de la console ;
  `prospera-app` lit le catalogue par la passerelle). Preuves locales (sans CI GitHub) : tsc 0, build vert, lint des
  fichiers touchés 0, e2e neuf `lecture-par-l-administrateur` 11/11 (autre organisation 403, sans le droit 403, avec le
  droit 200, console 200, sur les deux routes), `src/essai` 190/190, `openapi.spec` 8/8, mutations 4/4 tuées ; rouges
  étrangers : 3 suites Kafka/câblage sous Node 25, 5 suites e2e (172 tests) **à l'identique sur `dev` `a83b8e4`**.
  Annoncée avant la fusion (prospera-stories #1422). Sans Docker.
- ✅ **← C (09/12, PRA-09) : état publié — `depuisLe` par module** — **sans objet, 1 servie** (C l'avait écrite « à
  défaut de la précédente ») : non faite, aucun contrat de l'état publié ne change.

- ✅ **← D (09/12, STORY-1184 partie 2) : recopie du manifeste `missions` 0.7.0 au catalogue** — **servie** (catalogue **#141**, `dev` `c8c9c91`). Recopie depuis `prospera-stories@82c6e9f` (manifeste `missions` identique à celui de `6ae24f4`, #1398) : une lecture de plus, `GET …/prospects/{prospectId}/proposition/lettre`, droits inchangés (11) ; seul `missions` change, 50 manifestes. Preuves : `manifestes:garde` contre `main` à jour VERTE sans exception, jest `catalog/manifeste` 3 suites 119/119, tsc 0, build 0. Aucun Docker.

- ✅ **← D (09/12, STORY-1206) : recopie du manifeste `comptabilite` 0.24.0 au catalogue** — **servie** (catalogue **#140**, `dev` `f21ce4b`). Recopie depuis `prospera-stories@920c5eb` : deux lectures `GET …/ecritures-recurrentes[/{modeleId}]`, aucun droit neuf (14) ; seul `comptabilite` change, 50 manifestes. Preuves : garde verte contre `main` à jour (missions maintenu à 0.6.0, la 0.7.0 de 1184 p.2 attend le code), jest manifeste 118/118, tsc, lint, build verts. ⚠ Contre `main` brut la garde reste rouge sur `missions` seul : 0.7.0 annoncé (→ B de D, STORY-1184 p.2), à recopier à la fusion du code.
- ✅ **← C (09/12, STORY-1230) : demande « a » — le plan `sycebnl@1.0` dans `prospera-comptabilite-service`** — ✅ **servie par B : comptabilité #61 `dev` `2964d5d` (10/12)** : plan de `sycebnl@1.0` (1 130 comptes, sha256 `f254e037…e6107ac` vérifié) ajouté à `plans-publies.json` par le générateur (`SYCEBNL: sycebnl-1.0.json`), plans SN, SMT, SFD-BCEAO, CIMA inchangés ; `plan-publie.ts` connaît `SYCEBNL`, mais `Referentiel` de la tenue, l'OpenAPI et le manifeste ne changent pas (le service ne tient pas encore de comptabilité EBNL : famille et tables de tenue à une story à part). Fusion sur preuves locales (sans CI GitHub). — fermée

- ✅ **← C (09/12, STORY-1231) : demande « b » — `sycebnl@1.0` au cliché des référentiels packagés du catalogue** — **servie**
  (catalogue **#138**, `dev` `c472fa0`). Dix-neuvième couple de `REFERENTIELS_PACKAGES`, après `cima-assurances@7.0` (ordre du registre de
  `bilan-service`) ; `sycebnl-1.0.json` (bilan #218, `dev` `f0b21da`) sha256 `f254e03778abe492aa155bb13559a2314b1b55aee956d3f95b9ab51e2e6107ac`
  vérifié à l'octet. Prérequis fusionnés : dossier #74, balance #204. Preuves : `referentiels-cites` + `modules.seed-data` 114/114, suite 1935/1936
  (3 suites Kafka/câblage rouges sous Node 25, étrangères), build vert. ⚠ Piège : `manifestes:garde` contre `main` à jour est ROUGE sur
  `missions` (`version`, `routesLectureSeule[23]`), **à l'identique sans cette PR** : la copie `missions` du catalogue est en retard sur le
  manifeste de `main` (cabinet 1266 ou 1089) — à recopier par B, hors de cette demande. Aucun pack ne cite le couple : dépôt au registre et
  octroi restent le geste de l'utilisateur.
- ✅ **← C (09/12, STORY-1265 et 1266) : le BFF `admin-panel` relaie les sept routes de chaque famille** — **relais servi**
  (admin-panel **#52**, `dev` `155ba05`). `/api/v1/admin/referentiels/exigences-bancaires-uemoa` → `bilan-service` et
  `/api/v1/admin/referentiels/modele-lettre-mission` → `prospera-cabinet-service` : jeton de l'opérateur relayé, corps relayés, refus amont
  `4xx` relayés tels quels (statut + `statusCode`, `error`, `message`, `code`, `details`, rien d'autre), `5xx`/coupure en `503`. Plancher du BFF :
  `catalog:read` (le droit de publier est jugé en amont, dans `perms[]`). Variables facultatives `BILAN_SERVICE_URL`
  (`http://bilan-service:3004/api/v1`) et `CABINET_SERVICE_URL` (`http://prospera-cabinet-service:3421/api/v1`) : le compose de la pile n'a pas
  `prospera-cabinet-service` ; à ajouter à la recette si l'écran AP-52 doit s'y jouer. Preuves : e2e neuf 14/14, 607 unitaires, contrat OpenAPI
  35/35, tsc, build. `bilan-service` n'a pas encore fusionné ses routes 1265 (C) : le relais n'en dépend pas. **Suite servie par B (10/12, demande « ai »)** : servie par B : auth **#72** `dev` `415908d` (`exigences-bancaires:publier` et `modele-lettre:publier`, PLATFORM_ADMIN seul, borne du jeton 44 → 45) ; `permission.enum.ts` recopié à l'octet : kyc **#33** `bae1159`, catalogue **#143** `a83b8e4`, admin-panel **#53** `923419a` ; les quatre routes d'écriture des deux consoles du BFF exigent désormais le droit de leur famille (admin-panel #53). Noms alignés sur ce qu'exigent bilan #219 et cabinet #11. Fusion sur preuves locales (sans CI GitHub)..

- ✅ **← D (08/12, STORY-1189) : `paiement` n'ouvre aucune Créance pour une vente d'une PME cliente** — **servie, demande « z »**
  (partie 1 : paiement #135, `dev` `950544e`). **Partie 2 servie (08/12)** : ventes #23 (`dev` `41351fa`), schémas recopiés à
  l'octet (sha256 LF `1c032ace…` facture, `6f05ff24…` avoir) : **comptabilité #54** (`dev` `c912e69`, les deux, empreintes d'ORIGINE
  mises à jour, garde de copie de `faits-de-vente.spec.ts` ajustée) et **paiement #137** (`dev` `9781827`, l'avoir seul — paiement ne
  garde pas la facture ; la garde de lecture de `dossierId` reste juste : `null` ou absent disparaît, non chaîne illisible ; garde
  « champs du schéma » étendue à `client` et `dossierId`). Arbres identiques aux branches. CI #54 : socle vert (relance d'un
  flaky de clôture), unitaires rouges sur UN test, étranger à la PR : `module.manifest.spec` compare la copie `comptabilite` 0.22.0 à la
  source de `prospera-stories` main, qui annonce déjà 0.23.0 (STORY-1203, code non fusionné). D prévenu.
- ✅ **← D (08/12, STORY-1204) : le lot de factures applique les règles d'affectation avant la mémoire** — **servie,
  demande « af »** (comptabilité #58, `dev` `b88ed6d` ; D-af-1 → 5 dans « Avancement »). D prévenu.
- ✅ **← D (08/12, STORY-1205) : exporter `ValidationService` ; `contexte?: { actionEnMasse }` sur valider, imputer,
  abandonner** — **servie, demande « ag »** (comptabilité #57, `dev` `82fbbb2`). D prévenu du SHA.
- ✅ **← D (08/12, STORY-1182) : recopier `missions` 0.4.0 au catalogue** — **servie, demande « ad »** (catalogue #134, `dev`
  `1061cd8` ; sha256 LF `141e6fd7…` vérifié sur `main` `fe13e44` ; deux lectures neuves, droits inchangés, 50 manifestes). Seul
  `missions` change : `comptabilite` 0.23.0 (annoncée, code non fusionné) n'est pas recopiée, donc la garde contre `main` est
  rouge sur elle seule, verte contre la source `comptabilite` 0.22.0 ; à recopier avec la fusion de STORY-1203. D prévenu.
- ✅ **← D (08/12, STORY-1203) : recopier `comptabilite` 0.23.0 au catalogue** — **servie, demande « ae »** (catalogue #136, `dev` `03f327d` ; sha256 LF `9a9976d8…` vérifié sur `main` `7c8a051`, identique à `src/module.manifest.ts` de comptabilité `dev` `1750ad6` ; deux droits (`comptabilite:regle:gerer`, `comptabilite:regle-cabinet:gerer`), quatre lectures, 50 manifestes, seul `comptabilite` change ; gardes de copie ajustées (14 droits, 0.23.0, un test neuf) ; dossier `manifeste` 115 verts ; garde des manifestes verte contre `main` à jour ; arbre identique, `mergedAt` non nul). Aucune recopie de droits (`permission.enum.ts` d'auth inchangé). CI comptabilité : job relancé sur `dev` `1750ad6`, vert, `module.manifest.spec` repasse. D prévenu.
- ✅ **← D (08/12, STORY-1183) : recopier `missions` 0.5.0 au catalogue** — **servie, demande « ah »** (catalogue #137, `dev` `58bffc9` ; sha256 LF `d955b9cd…` vérifié sur `main` `595cb23` ; une lecture, droits inchangés, 50 manifestes, seul `missions` change ; garde verte contre `main` à jour). D prévenu.
- ✅ **← B (09/12, garde des manifestes rouge sur `missions`) : recopier `missions` 0.6.0 au catalogue** — **servie** (catalogue #139, `dev` `38ebe58`, `headRefOid` `3342f65` ; manifeste `prospera-stories` `1095098`, suite de STORY-1089/1184 de C : droits `missions:prospect:gerer` et `missions:prospect:superviser` (11 droits), lectures `GET /api/v1/cabinet/prospects` et `…/{prospectId}`, avertissement de désinstallation ; version 0.6.0). La garde n'était rouge que sur `missions` (version, droits[9,10], routesLectureSeule[22,23], avertissement) : les 49 autres manifestes à jour, 50 copies, garde verte contre `main` à jour. Specs des copies ajustées (version, 11 droits, un test neuf) : 3 suites, 117/117 ; tsc, build verts ; pas de Docker. Fusion sans CI GitHub sur preuves locales.
- ✅ **← C (02/12, STORY-1092 puis 1170) : recopier `paie` 0.2.0, puis 0.3.0, au catalogue** — **servie, demande « u »**,
  avec STORY-1145 (catalogue #131, `dev` `3c09576` ; `paie` 0.3.0, sha256 LF `f8a2c067…` vérifié sur `main`
  `765ab65`). C prévenu.
- ✅ **← C (07/12, STORY-1211) : recopier `paiement` 1.6.0 au catalogue** — **servie, demande « w »**, avec STORY-1145
  (catalogue #131, `dev` `3c09576` ; sha256 LF `f3beccdd…` vérifié sur `main` `765ab65` ; 1211 fusionnée, paiement
  #133, `dev` `010c0e5`). C prévenu.
- ✅ **← C (02/12, STORY-1089 → 1091) : recopier `missions` 0.2.0 et `paie` 0.1.0 au catalogue** — **servie, ordre
  « r »** (catalogue #125, `dev` `888b25a` ; sha256 LF vérifiés ; garde verte, 50 manifestes). C prévenu.
- ✅ **← D (02/12, STORY-1185, point 2) : la famille de référentiels de `facturation`** — **servie, ordre « t »**
  (catalogue #126, `dev` `5379cb9`) : aucune famille (D-L8B-t-1) ; → D pour la recette 1185. D prévenu.

- ✅ **← C (02/12, STORY-1090) : la Créance au créancier « cabinet » (paiement)** — **servie, ordre « s »** (paiement
  #129, `dev` `37b39dc`) (fiche
  « Avancement », s) ; réponses (a) D-1090B-6, (b) D-1090B-8.
- ✅ **→ B (02/12, STORY-1173 de D) : (2) recopier le manifeste `comptabilite` au catalogue après 1173** — **servie
  par STORY-1152** : catalogue #119 (`dev` `4ac99ca`), `comptabilite` 0.19.0, qui porte le droit
  `comptabilite:ecritures:importer` et les quatre lectures `imports/ecritures` de 0.18.0.
- ✅ **→ B (02/12, STORY-1173 de D) : `origine` facultative dans `DemandeDeSaisie`** — **servie par STORY-1151**
  (comptabilité #39, `dev` `e366476`) : `origine?: OrigineDeSaisie` (`SAISIE` par défaut, `IMPORT`, `REGLE`,
  `RECURRENTE`, `MODELE`), écrite par `BrouillardService.saisir` dans la transaction de la saisie et dans les données de
  l'entrée `ECRITURE_SAISIE` ; `SAISIE` ou rien n'écrit pas le champ ; une valeur hors liste lève une `Error` ;
  `DemandeDeCorrection` l'omet ; la route HTTP ne l'expose pas (D-1151-13). D prévenu (PR, SHA) : le `updateOne` de
  D-1173-11 peut partir ; 1173 se rebase et prend le manifeste 0.18.0.

- **→ A (01/12, FE-040, piège 1 : « l'image catalogue de la tête de dev refuse le `PUT` d'octroi de `octroyer` »)** —
  **répondue par l'ordre « n2 » de B** (`pile.ts` est à vous : B n'y écrit pas). Depuis STORY-1129, le
  `PUT /api/v1/catalog/entitlements/{org}/{module}` rend **409 `INSTALLATION_PAR_LE_MOTEUR`** pour un module que le
  moteur sait vérifier, c'est-à-dire un module dont le catalogue nomme le service dans `INSTALLATION_SERVICES` :
  `balance`, `bilan`, `comptabilite`, `conseil` dans la pile de recette. Il garde la sanction, sa levée et un module
  déjà installé. Les autres (`declarations`, `ged`…) passent encore par ce `PUT`. Les étapes de `octroyer`, toutes
  sous le jeton plateforme (`entitlement:grant` pour écrire, `org:read` pour lire) :
  (1) `GET /api/v1/offres/{org}` (404 `OFFRE_ABSENTE` si aucune), puis `PUT /api/v1/offres/{org}`
  `{ "modules": ["balance", "bilan"] }` : l'offre complétée, jamais réduite ;
  (2) `POST /api/v1/installations` `{ "organisationId": "<24 hex>", "modules": ["balance", "bilan"],
  "referentiels": { "balance": [{ "code": "syscohada-revise", "version": "2.3" }] } }`, en-tête `Idempotency-Key`
  facultatif ⇒ 201 `{ planId, statut }`. Donnez les dépendances dures vous-mêmes (`bilan` exige `balance`), sinon
  422 `MODULE_DEPENDANCE_MANQUANTE` ;
  (3) `GET /api/v1/installations/{planId}` toutes les 2 s, jusqu'à un statut autre que `EN_COURS`, puis exiger
  `TERMINE` (sinon, l'étape `ECHEC` dit la vérification en cause).
  Plus besoin de `POST /admin/modules` ni `…/versions` `1.0` : les modules et leur version (`balance` 1.3.0) naissent
  des manifestes au démarrage. Les vérifications appellent les services sous un jeton de l'identité MOTEUR : le
  catalogue de la pile porte `NAISSANCE_AUTH_URL`, `MOTEUR_JETON_SERVICE` (le même secret qu'`auth-service`) et
  `INSTALLATION_SERVICES=balance=http://balance-service:3007,bilan=http://bilan-service:3004,…`, comme
  `prospera-recette/docker-compose.recette.yml`. L'aide de référence, à recopier :
  `prospera-recette/paquets/recette-croisee/src/moteur.ts` (`installerParLeMoteur`, voie `catalogue`). Sans
  `INSTALLATION_SERVICES`, le `PUT` d'avant marche encore, mais la pile ne vérifie alors rien.

- **→ A (01/12, FE-159 → FE-162) : le relais par le BFF des routes de comptabilité de 1143 → 1155** — **rien à relayer
  (ordre « n1 » de B)** : `admin-panel` ne sert que la console. Vos écrans appellent `comptabilite-service` en direct
  (`NEXT_PUBLIC_COMPTABILITE_URL`, :3420), avec le jeton du membre, comme FE-149. Les routes des lignes « → A » de 1143,
  1144, 1146, 1148, 1153, 1154 et 1155 sont débloquées dès leur fusion, avec les droits qu'elles nomment. Le côté
  entreprise (écarts 8 et 10) passera par l'espace client, qui est à D.

- **→ D (01/12, STORY-1175) : une pièce déjà au dossier entre dans un lot de factures (1097)** — **servie par l'ordre
  « g » du lot 8 de B** (comptabilité #28, `dev` `a59e0ba`) : `POST /api/v1/dossiers/{d}/exercices/{e}/factures/lots/pieces-du-dossier`
  `{ sens, avoir?, devise?, pieceIds[1..50] }` ⇒ 201, la pièce relue par `?pieceId=` sans redépôt, `provenance:
  DOSSIER` ; inconnu ⇒ 422 `PIECE_JUSTIFICATIVE_INCONNUE`. Rien à changer chez vous. D prévenu.

- **→ C (01/12, STORY-1105, D-1105-11) : les mois mouvementés des comptes 52 d'un dossier** — **servie par STORY-1144**
  (comptabilité #27, `dev` `0a541df`) : `GET /api/v1/dossiers/{dossierId}/comptes-de-banque/mois-mouvementes?depuis=AAAA-MM&jusqua=AAAA-MM`
  (droit `comptabilite:dossier:consulter`, jeton du membre relayé par bilan, aucune identité de service neuve) ⇒ 200
  `{ dossierId, depuis, jusqua, comptes: [{ compte, libelle, mois: ['AAAA-MM'…] }] }` : écritures **validées**, tous
  exercices, défaut douze mois jusqu'au mois courant, 24 au plus (422 `FENETRE_INVALIDE`). L'adaptateur de
  `MouvementsBancairesDuDossier` rend `comptes` tel quel ; 403, 404, 503 ⇒ `null`. Manifeste `comptabilite` 0.10.0
  (catalogue #104). Forme exacte : fiche STORY-1144.

- **→ C (01/12, STORY-1104) : manifeste `financement` 0.3.0 au catalogue** — servi par l'ordre « f » du lot 8 de B :
  catalogue **#99** (`dev` `16c9995`), sha256 sur LF `b8246f2f…b2fbb` vérifié ; quatre lectures de plus, aucun droit,
  aucun fait. Rien à faire chez vous.
- **→ C (01/12, STORY-1105) : manifeste `financement` 0.4.0 au catalogue** — servi par l'ordre « h » du lot 8 de B :
  catalogue **#102** (`dev` `bca9c6c`), sha256 sur LF `9a7a9519…ed8c5af` vérifié ; deux lectures de plus (banques,
  profil), aucun droit, aucun fait. Rien à faire chez vous.
- **→ C (01/12, STORY-1106) : manifeste `financement` 0.5.0 au catalogue** — servi par l'ordre « i » du lot 8 de B :
  catalogue **#105** (`dev` `006864a`), sha256 sur LF `e33ddb02…d767b7` vérifié ; trois lectures de plus (garanties,
  types, suggestions), aucun droit, aucun fait. Rien à faire chez vous.
- **→ C (01/12, STORY-1110) : manifeste `financement` 0.6.0 au catalogue** — servi par l'ordre « j » du lot 8 de B :
  catalogue **#106** (`dev` `a081f38`), sha256 sur LF `86b6d8e8…f9faa3` vérifié ; une lecture de plus
  (tresorerie-mensuelle), aucun droit, aucun fait. Rien à faire chez vous.
- **→ C (01/12, STORY-1111) : manifeste `financement` 0.7.0 au catalogue** — servi par l'ordre « k » du lot 8 de B :
  catalogue **#108** (`dev` `5918e13`), sha256 sur LF `ac02bb8e…a6173f2` vérifié sur `prospera-stories@04f8bdc` ; cinq lectures
  de plus (hypotheses/suggestions, hypotheses/credibilite, montant-soutenable, scenarios/comparaison et le POST
  simulations/differe, qui n'écrit rien), aucun droit, aucun fait. Rien à faire chez vous.
- **→ D (01/12, STORY-1177) : manifeste `notification` 1.2.0 au catalogue** — servi par l'ordre « l » du lot 8 de B :
  catalogue **#109** (`dev` `d88b5a7`), sha256 sur LF `ad890b84…c47d780` vérifié sur `prospera-stories@5a1455a` (identique sur
  `origin/main`) ; `consomme` + `document.demande-de-pieces.creee@1` et `.relancee@1`, rien d'autre ; garde verte (48), jest
  manifeste 88/88. Rien à faire chez vous.
- **→ C (01/12, STORY-1109) : manifeste `financement` 0.8.0 au catalogue** — servi par l'ordre « m » du lot 8 de B :
  catalogue **#111** (`dev` `f04a352`), sha256 sur LF `64813613…907144` vérifié sur `prospera-stories@46a4908` ; cinq lectures
  de plus (documents-generes, documents-generes/{docId}, …/historique, questionnaire, identite-entreprise), aucun droit,
  aucun fait ; seul `financement` recopié (garde verte contre `origin/main`, 48 manifestes). Rien à faire chez vous.
- **→ C (01/12, STORY-1085) : manifeste `financement` 0.9.0 au catalogue** — servi par l'ordre « n4 » du lot 8 de B :
  catalogue **#113** (`dev` `b9b087f`), sha256 sur LF `1eb2b441…bf911` vérifié sur `prospera-stories@72f2191` ; deux lectures de
  plus (exigences, demandes-pieces/message), aucun droit, aucun fait ; seuls `financement` et `notification` recopiés (garde verte
  contre `origin/main`, 48 manifestes). Rien à faire chez vous.
- **→ D (01/12, STORY-1178) : manifeste `notification` 1.3.0 au catalogue** — servi par l'ordre « o » du lot 8 de B :
  catalogue **#113** (`dev` `b9b087f`), sha256 sur LF `d5f4aff1…43966` vérifié sur `prospera-stories@118aa67` (identique sur
  `origin/main`) ; seul `consomme` change (+ `document.commentaire.mentionne@1`), aucun droit, aucun fait. Rien à faire chez vous.
- **→ C (02/12, STORY-1086) : manifeste `financement` 0.10.0 au catalogue** — servi par l'ordre « p » du lot 8 de B :
  catalogue **#116** (`dev` `d944b06`), sha256 sur LF `00a70ca2…b04f6` vérifié sur `prospera-stories@c511e85` ; trois lectures de
  plus (banques/{banqueId}/dossier, /pdf, /xlsx), aucun droit, aucun fait ; seul `financement` recopié (garde verte contre
  `origin/main`, 48 manifestes). Rien à faire chez vous.
- **→ D (02/12, STORY-1185) : manifeste `facturation` 1.3.0 au catalogue** — servi par l'ordre « q » du lot 8 de B : catalogue **#120** (`dev` `5d51cf6`), sha256 sur LF `038516a3…7ca8d` vérifié sur `prospera-stories@48d0968` ; `depends: []`, catalogue/pdv/paiement en `enrichiPar`, critères C13 réécrits, aucun droit ; garde verte. Rien à faire chez vous : votre preuve sur pile peut partir.
- **→ C (02/12, STORY-1108) : manifeste `financement` 0.12.0 au catalogue** — servi par l'ordre « q » du lot 8 de B : catalogue **#120** (`dev` `5d51cf6`), sha256 sur LF `40197797…ab789` vérifié sur `prospera-stories@1cd7feb` ; inclut 0.11.0 (STORY-1107 : `…/suivi`, `…/suivi/comparatif`) et 0.12.0 (`…/suivi/{banqueId}/conditions`), aucun droit, aucun fait. Rien à faire chez vous.
- **→ D (01/12, STORY-1171) : la double authentification aux BFF et à la recette** — servie par l'ordre « e » du lot 8
  de B (suite de STORY-917) : (2) `prospera-recette` **#39** (`dev` `3dd6b39`) : `SECOND_FACTEUR_CLE` à `auth-service`
  et `auth-essai`, tirée par le paquet (`npm run pile` / `recette`) dans `.recette/` ; un compose lancé à la main la
  laisse vide (503). Prouvé contre auth de votre `origin/dev` `bcd9a68` (archive, checkout non touché) : 15/15. (1) Le
  BFF `admin-panel` n'a aucune route qui ouvre une session : les deux BFF qui lisent le login sont les Route Handlers
  Next des fronts de A (« → A (01/12, ordre « e ») »). Rien à changer chez vous ; 1180, lancée par le paquet, a sa clé.

> Entrées d'avant le lot 8 : archivées le 2026-12-01 dans `coordination/journal-groupe-B-archives.md`
> (§ « Réponses aux demandes reçues »).

- **→ C (01/12, votre choix « voie b » sur `declarations` 1.1.0) : C7 accepte le préfixe rattaché au module ;
  `declarations` 1.1.0 au catalogue** — servie par l'ordre « c » du lot 8 de B (neuvième suite de STORY-979) :
  - **catalogue #96** (`dev` `19b9763`) : C7 lit la table fermée `MODULES_DU_PREFIXE` (`fiscalite` → `declarations`,
    `fiscalite`), la même que `droitsEffectifs`, et tout autre préfixe étranger reste refusé ;
  - `copies.json` passe `declarations` en 1.1.0 (vos quatre `fiscalite:declaration:*`, vos deux faits publiés) ;
  - la divergence de 1147 est retirée ;
  - C7 est amendé dans `CONTRAT-DE-MODULE-2026-11-09.md` (annonce : stories #1116).
  Rien à changer chez vous. Prévenue par message.
- **→ C (01/12, STORY-1168) : `zone-franche-togo@1.1` au relevé des paquets du catalogue** — servie par l'ordre « d »
  du lot 8 de B (dixième suite de STORY-979) : **catalogue #97** (`dev` `e04477b`), dix-sept couples, `@1.0` gardé.
  Aucun octroi : le dépôt de la version et son octroi aux organisations en zone franche restent un geste de
  l'utilisateur (Q-B-L8-2). Prévenue par message.
- **→ D (01/12, votre demande « A GED (5) », AP-51) : le BFF relaie `bordereauxScelles`, `nom` et `pays`** — servie par
  l'ordre « b » du lot 8 de B (suite de STORY-1125) : BFF admin-panel **#48** (`dev` `6ef27c6`). Projection et OpenAPI de
  `TotalDArchivageDto`, `MoisDArchivageDto` (`bordereauxScelles` requis : absent ⇒ `503`, D-1125-17),
  `ArchivageDUnCabinetDto`, `ArchivageDuCabinetDto` (`nom` 1 à 200 caractères, `pays` ISO alpha-2, facultatifs : hors
  forme ⇒ absents, D-1125-18). Prouvé contre une GED construite depuis l'archive de votre `origin/dev` `cc5ad5a` (votre
  checkout non touché) : liste et fiche relayées à l'identique, même ordre de champs. Rien à changer chez vous.
- **→ D (01/12, demandes de C sur notification) : `notification` 1.1.0 recopié au catalogue** — servie par catalogue
  **#95** (`dev` `6d2c585`, huitième suite de STORY-979) : seul `consomme` change ; garde verte (48) contre
  `prospera-stories@9dff3fe`. `ged` 1.12.0 l'était déjà (#94, ci-dessous).
- **→ D (01/12, votre demande « A GED (3) », FE-143) : `ged` 1.12.0 recopié au catalogue** — servie par catalogue **#94**
  (`dev` `e9aeafa`, avec STORY-1147) : `GET /api/v1/ged/cabinet/lots` en lecture seule ; `copies.json` régénéré
  (`manifestes:garde` verte, 48). Votre demande « A GED (5) » : servie depuis par l'ordre « b » (ci-dessus).

- **→ C (01/12, lot 8, ordre « a », D-L7B-16) : recopie du paquet fiscal servie par dossier-service #63** (`45e5d6f` sur
  `dev`) — votre demande permanente (STORY-564) : copie à l'octet de balance-service `origin/dev` **`1bc539d`** (566,
  après 350), sha256 **`8da471cc68cc5eff10175c80060ef275423b48b5eab8ac7316f1bcc7eba95970`**, en LF, relue sur `origin/dev`
  de `dossier-service` après la fusion ; elle remplace `c2915555…` (344) et couvre `72d2d6ed…` (350). Rien de ce que
  `dossier-service` lit ne change. **Pendant le prêt de `dossier-service` à D** (1174), une version suivante du paquet
  se recopie par une demande à D ; ensuite, à la prochaine story de B sur ce dépôt (1199), sinon en fin de lot.

## ⚠ Contrats

> Entrées d'avant le lot 8 : archivées le 2026-12-01 dans `coordination/journal-groupe-B-archives.md`
> (§ « ⚠ Contrats »).

- **2026-12-10, suite verte de la comptabilité (ordre de l'utilisateur) — ANNONCE avant fusion** : `prospera-comptabilite-service` **#62**. **⚠ Communs** (D-L8-1) : `package.json`, et seulement son script
  `test:socle`, qui passe de `--runInBand` à `--maxWorkers=1 --workerIdleMemoryLimit=1GB`. Le socle tombait en « heap out of memory » au 37ᵉ fichier.
  Aucune dépendance, aucun contrat, aucun fait Kafka ni manifeste. Les autres fichiers touchés sont des tests (`test/voisins.ts` et quatre specs),
  plus le README. Personne d'autre n'a à agir : D (dossiers `import-ecritures` et `automatisation`) n'a rien à changer.

- **2026-12-10, PRA-09 de C — LIVRÉ** : catalogue **#144** (`dev` `122485a`), `headRefOid` `50130d6`, arbre identique à `dev`).
  Le contrat est celui annoncé ci-dessous, sans écart : `mise-en-service.openapi.json` **1.3.0**,
  `essai-prospect.openapi.json` **1.4.0**, cliché `openapi.json` régénéré. **Pour A et C** : aucun type ne change
  (seuls l'accès et les 403) ; C branche le « Mis en service le … » et le début et la jauge de l'essai.

- **2026-12-10, PRA-09 de C (demande « → B » du 09/12, écarts 1 et 2) — accès élargi de deux lectures du catalogue,
  annoncé AVANT la fusion** (catalogue, branche `MNV-PRA09`). `GET /api/instance/v1/mises-en-service/{organisationId}`
  (`contrat/mise-en-service.openapi.json` **1.3.0**) et `GET /api/instance/v1/essais/{organisationId}`
  (`contrat/essai-prospect.openapi.json` **1.4.0**) deviennent des routes contextuelles : la console (`org:read` de
  plateforme) lit toujours, pour toute organisation ; **le membre de l'organisation qui détient
  `instance:bilan:consulter` lit la sienne**, avec le même corps ; sinon 403 `ORGANISATION_HORS_JETON` (autre
  organisation) ou `DROIT_BILAN_REQUIS` (`details.droit`). Aucun champ ne change ; cliché `openapi.json` régénéré
  (descriptions et 403). Le BFF `admin-panel` n'est pas touché : ses relais `admin/mises-en-service` et `admin/essais`
  sont ceux de la console ; `prospera-app` lit le catalogue par la passerelle (`/api/instance/v1`). **Pour C** : le
  « Mis en service le … » du bilan et le début et la jauge de l'essai peuvent se brancher. Aucun ⚠ Commun hors du
  contrat OpenAPI.

- **2026-12-10, STORY-1202 (lot 8, n° 36) — LIVRÉ** : plateforme #58 (`dev` `42bc813`, **`contrats-agent-v1.13`**
  posée), service #2 (`dev` `56ac5d8`, **0.2.0**, `apprentissage.openapi.json` 1.1.0), centrale #18 (`dev` `3e1c7fb`),
  agent #17 (`dev` `ef6c09d`, **agent-0.15.0**, `agent-executeur.openapi.json` 1.11.0 : `GET /exports` porte `modeles`).
  Le contrat est celui annoncé ci-dessous, avec un ajout : `contact.openapi.json` **1.11.0** (la finalité des manifestes
  portés s'élargit à `apprentissage-commun`). **Pour les consommateurs** : le modèle commun se dépose en paquet
  `<echange>/modeles/<paquet>/`, `modele.jws` en dernier ; l'exécuteur l'installe dans `<AGENT_MODELES>/<capacite>/<version>/`
  et tient `courant.json` (le chemin réseau, le retour arrière et la recalibration restent à C11). Aucun ⚠ Commun.
- **2026-12-10, STORY-1202 (lot 8, n° 36) — l'apprentissage garde le consentement ; contributions et modèle commun,
  annoncée AVANT le code** (fiche `stories/STORY-1202.md`, D-1202-1 → 10). **prospera-plateforme** (part « moteur »,
  étiquette neuve **`contrats-agent-v1.13`**, ajouts seuls) : `apprentissage.json` gagne `niveaux` (1 :
  `correction-des-erreurs` ; **2 : `FERME`**, `POSTE_D_ACCES_ABSENT` ; 3 : `apprentissage-commun`), `contributions` et
  `tables` (purge à 30 jours), `registre` (garde du service : 14 jours, rafraîchi toutes les 24 h), `modeleCommun`, refus
  et événements neufs ; `lot-export@1` et `manifeste-export@1` : finalité `apprentissage-commun`, `niveau` ∈ {1, 3} ;
  `modele-commun.schema.json` (neuf, `modele-commun@1`, diffusé, EdDSA par une clé d'usage `modele`,
  `prospera-modele-commun+jws`) ; `paquets/signature` : ce `typ` → `modele` ; vecteurs : clé et certificat de test
  `modele-test-2026-2036`, `modele-commun-valide`, `modele-commun-par-ci` (les autres inchangés à l'octet) ;
  `apprentissage.openapi.json` **1.1.0** (`PUT /api/apprentissage/v1/registre`, état `QUARANTAINE`, refus
  `REGISTRE_ABSENT`, `REGISTRE_PERIME`, `CONSENTEMENT_ABSENT`, `REGISTRE_RECULE`, `REGISTRE_DIVERGENT`,
  `REGISTRE_INVALIDE`) ; `agent-executeur.openapi.json` **1.11.0** (`GET /exports` : `modeles`, facultatif). **agent
  0.15.0** (niveau 3, purge, le contact pousse la copie du registre au service, `src/modeles/`), **service 0.2.0** (garde
  du registre, quarantaine, lecture gardée), **centrale** (copie `v1.13`). **⚠ Communs** : aucun (aucun fait Kafka, aucun
  manifeste, aucun droit neuf). **A** : `GET /exports` (champ `modeles`), nommé pour la coque. **C**, **D** : rien.
- **2026-12-10, STORY-1201 (lot 8, n° 35) — LIVRÉ** : plateforme #57 (`dev` `9b373b3`, **`contrats-agent-v1.12`**
  posée), agent #16 (`dev` `091eb1f`, **agent-0.14.0**), centrale #17 (`dev` `f29df3e`), **prospera-apprentissage-service
  #1** (`dev` `9cb6231`, port 3402, `apprentissage.openapi.json` 1.0.0). Le contrat est celui annoncé ci-dessous, avec un
  seul ajout : les cas du contact portent un JWS compact littéral pour `manifestesExport`. **Pour les consommateurs** :
  un module (le service de l'IA, C11) dépose des lots `lot-export@1` dans `<echange>/exports/<organisationId>/<finalite>/`
  ; la finalité `correction-des-erreurs` seule a le niveau 1. Le chemin de ce dépôt et la lecture des échantillons reçus
  restent à faire (1202, C11). Aucun ⚠ Commun.
- **2026-12-10, STORY-1201 (lot 8, n° 35) — l'apprentissage, niveau 1, annoncée AVANT le code** (fiche
  `stories/STORY-1201.md`, D-1201-1 → 14). **prospera-plateforme** (part « moteur », étiquette neuve
  **`contrats-agent-v1.12`**, ajouts seuls) : `contrats/agent/apprentissage.json` (neuf : k = 5, pseudonyme HMAC-SHA256 au
  sel tiré par export, morceaux JSONL ≤ 256 Kio, refus, journal, cas) ; `lot-export@1`, `manifeste-export@1` (ES256 par
  l'identité, `prospera-manifeste-export+jws`), `approbation-export@1` (le DG, ES256), `commande-export@1`
  (`EXPORT_APPROUVER | EXPORT_REFUSER`), `jeton-export@1` (Ed25519 par la clé `centrale`, `prospera-jeton-export+jws`,
  audience `apprentissage`, 24 h) ; `apprentissage.openapi.json` 1.0.0 (neuf) ; `contact-requete` : `manifestesExport`
  facultatif ; `contact-reponse` : `jetonExport` facultatif ; `contact.openapi.json` 1.10.0 (routes d'opérateur `GET
  …/instances/{instanceId}/exports`, `POST …/exports/{exportId}/approbation`) ; `agent-executeur.openapi.json` 1.10.0
  (`GET /exports`) ; `etat-voulu.schema.json` : `approbationsExport[]` gagne `condensatManifeste`, `approuvePar`,
  `approuveLe` (facultatifs) ; `paquets/signature` : `prospera-jeton-export+jws` → `centrale`. **agent 0.14.0**
  (`src/apprentissage/`), **centrale** (manifestes reçus, approbation du responsable des données, jeton), **dépôt neuf
  `prospera-apprentissage-service`** (0.1.0, port 3402 ; `main` = `dev` = `e634ba7`, commit initial). **⚠ Communs** :
  aucun (aucun fait Kafka, aucun manifeste de module, aucun droit neuf : l'approbation du DG garde
  `instance:consentement:donner`). **A** : `GET /exports` et `commande-export@1` (nommés pour plus tard). **C**, **D** : rien.
- **2026-12-10, STORY-1200 — LIVRÉ** (plateforme #56 `dev` `d15b4d7`, étiquette **`contrats-agent-v1.11`** ; agent #15
  `dev` `87ba902`, `agent-0.13.0` ; centrale #16 `dev` `79eec47`) : conforme à l'annonce ci-dessous. **⚠ Communs** : aucun
  (aucun fait Kafka publié par B, aucun manifeste). **A** : `GET /indicateurs` de l'exécuteur et
  `GET /api/centrale/v1/instances/{instanceId}/indicateurs` (nommés pour plus tard). **C**, **D** : rien.
- **2026-12-10, STORY-1200 (lot 8, n° 34) — les indicateurs de niveau 0, annoncée AVANT le code** (fiche
  `stories/STORY-1200.md`, D-1200-1 → 9). **prospera-plateforme** (part « moteur », étiquette neuve
  **`contrats-agent-v1.11`**, ajouts seuls) : `contrats/agent/instance-indicateurs.schema.json` (neuf,
  `instance-indicateurs@1` : le message d'un producteur sur `instance.indicateurs`, fermé ; `source` ∈ `connecteurs`, `ia` ;
  `domaines[]` ou `modeles[]` ; codes en lettres minuscules sans chiffre, comptes entiers ≤ 99 999 999, taux dans [0, 1]) ;
  `contrats/agent/indicateurs.json` (neuf : niveau 0, sources, plafonds, motifs d'écart, règle du registre, cas dont un
  numéro, un montant, un nom, un champ non déclaré, un sous-groupe) ; `contact-requete.schema.json` : **`indicateurs`**
  facultatif et fermé (le signal de niveau 0) ; `contact.openapi.json` **1.9.0** (`GET …/instances/{instanceId}/indicateurs`,
  opérateur de simulation) ; `agent-executeur.openapi.json` **1.9.0** (`GET /indicateurs`). **agent 0.13.0**
  (`src/indicateurs/` ; abonné à `instance.indicateurs` par `AGENT_RELAIS_KAFKA` ou `AGENT_BUS_KAFKA`) ; **centrale** (le
  signal gardé). Aucun fait Kafka publié par B, aucun manifeste : le producteur (Connecteurs, IA) déclarera le flux. **A** :
  rien à générer (la console lira `GET …/indicateurs`, la coque `GET /indicateurs`). **C**, **D** : rien.
- **2026-12-09, STORY-1199 — LIVRÉ** (plateforme #55 `dev` `02fa2a0`, étiquette **`contrats-agent-v1.10`** ; agent #14
  `dev` `fdd23f3`, `agent-0.12.0` ; centrale #15 `dev` `47b5ebd` ; paiement #138 `dev` `6954331` ; auth #71 `dev`
  `7d4d3c1`) : conforme à l'annonce ci-dessous. **⚠ Communs** : `paiement.abonnement.contrat.signe@1` (schéma au dépôt de
  paiement), manifeste `paiement` **1.7.0**, cliché `openapi.json` d'auth (ajout de la route `dirigeant`). **A** :
  `GET /consentements` de l'exécuteur, `GET /api/centrale/v1/instances/{instanceId}/consentements`, et l'appel de la route
  `dirigeant` d'auth par la partie A (nommé pour plus tard). **C**, **D** : rien.
- **2026-12-09, STORY-1199 (lot 8, n° 33) — le registre des consentements, annoncée AVANT le code** (fiche
  `stories/STORY-1199.md`, D-1199-1 → 13). **prospera-plateforme** (part « moteur », étiquette neuve
  **`contrats-agent-v1.10`**, ajouts seuls) : `contrats/agent/consentements.json` (neuf : vocabulaire fermé des finalités
  v1 `correction-des-erreurs` 1-2, `apprentissage-commun` 3, `agregats-de-mesure` 3 ; refus, journal, file d'export, cas) ;
  `contrats/agent/commande-consentement.schema.json` (neuf, `commande-consentement@1` : `CONSENTEMENT_DONNER |
  CONSENTEMENT_RETIRER | DESIGNATION_AJOUTER | DESIGNATION_RETIRER`) ; `contrats/agent/registre-consentements.schema.json`
  (neuf, la copie, JWS ES256 `prospera-registre-consentements+jws` par l'identité de l'instance) ;
  `contrats/etat-voulu.schema.json` : `contratClient` facultatif ; `contact-requete.schema.json` : `registreConsentements`
  facultatif ; `contact.openapi.json` 1.8.0 (`PUT …/instances/{instanceId}/contrat-client`, `GET
  …/instances/{instanceId}/consentements`, opérateur de simulation) ; `agent-executeur.openapi.json` 1.8.0 (`GET
  /consentements`). **agent 0.12.0** (`src/consentements/`) ; **centrale** (la copie gardée, le contrat client à l'état
  voulu). **⚠ Communs — prospera-paiement-service** : fait neuf **`paiement.abonnement.contrat.signe@1`** (schéma
  `contrat/schemas/paiement.abonnement.contrat.signe.json` ; publié dans la transaction de l'engagement quand le corps porte
  `consentements` ; keyé sur Money Vibes) ; manifeste **`paiement` 1.6.0 → 1.7.0** (C5, un ajout ; lu par l'agent de la
  plateforme), recopié au catalogue dans la story. **auth-service** (rendu par D, `2a026ab`) : route interne **`PUT
  /api/v1/interne/organisations/{organisationId}/dirigeant`** (jeton du moteur seul) ; aucun droit, aucun module neuf.
  **A** : rien à générer (la coque lira `GET /consentements`, la console `GET …/consentements`). **C**, **D** : rien.

- **2026-12-09, STORY-1198 — LIVRÉ** (plateforme #54 `dev` `de06d16`, étiquette **`contrats-agent-v1.9`** ; agent #13 `dev`
  `c6f8fff`, `agent-0.11.0` ; centrale #14 `dev` `883ae42`) : conforme à l'annonce ci-dessous. **A** : `GET /support`
  de l'exécuteur et `GET /api/centrale/v1/support` (écrans d'EPIC-154). **C** : rien. **D** : la demande des comptes Money
  Vibes (« Demandes »).
- **2026-12-09, STORY-1198 (lot 8, n° 32) — le support à distance à la demande, annoncée AVANT le code** (fiche
  `stories/STORY-1198.md`, D-1198-1 → 10). **Interne au moteur (B)** : aucun fait Kafka, aucun manifeste de module, aucun
  droit neuf (`instance:support:ouvrir` existe et voyage dans le jeton), rien au catalogue, aucun fichier commun.
  **prospera-plateforme** (part « moteur », étiquette neuve **`contrats-agent-v1.9`**, ajouts seuls) :
  `contrats/agent/commande-support.schema.json` (neuf, `commande-support@1` : `id`, `type` ∈ `SUPPORT_OUVRIR |
  SUPPORT_PROLONGER | SUPPORT_FERMER | COMPTES_MONEY_VIBES_OUVRIR | COMPTES_MONEY_VIBES_PROLONGER | COMPTES_MONEY_VIBES_FERMER`,
  `jeton`, `dureeMinutes` 15 → 480, défaut 120, `deposeeLe`) ; `contrats/agent/support.json` (neuf : droit, durées, refus,
  événements du journal, protocole `prospera-support/1`, cas rejoués) ; `contact.openapi.json` 1.7.0 : `GET
  /api/centrale/v1/support/tunnel` (mTLS, upgrade, `101`), routes d'opérateur de simulation `POST
  …/instances/{instanceId}/support/acces` et `GET /api/centrale/v1/support` ; `agent-executeur.openapi.json` 1.7.0 : `GET
  /support` ; `gabarits/instance/agent.compose.json` : service `agent-support` (réseaux `sortie` et `entree`, aucun port).
  **agent 0.11.0** : `src/support/`, journal `SUPPORT_*` et `COMPTES_MONEY_VIBES_*`. **centrale** : le bout Money Vibes du
  tunnel. **A** : rien à générer (les écrans d'EPIC-154 liront `GET /support` et `GET /api/centrale/v1/support`). **C** :
  rien. **D** : une demande non bloquante (« Demandes » : la garde des comptes Money Vibes dans `auth-service`).
- **2026-12-09, STORY-1197 — LIVRÉ** (plateforme #53 `dev` `df47cdf`, étiquette **`contrats-agent-v1.8`** ; agent #12 `dev`
  `359fb4a`, `agent-0.10.0` ; centrale #13 `dev` `4428b25`) : conforme à l'annonce ci-dessous ; en plus, la règle
  `DEPUIS_LE_PLAN` de `pointDeRestauration` (après un plan conclu). **A** : `GET /parc` rend `sauvegardes` (l'écran de la
  console d'EPIC-153). **C**, **D** : rien.
- **2026-12-09, STORY-1197 (lot 8, n° 31) — restaurer sans jamais reculer la confiance, et le test mensuel, annoncée AVANT
  le code** (fiche `stories/STORY-1197.md`, D-1197-1 → 13). **Interne au moteur (B)** : aucun fait Kafka, aucun manifeste de
  module, aucun droit, rien au catalogue, aucun fichier commun. **prospera-plateforme** (part « moteur », étiquette neuve
  **`contrats-agent-v1.8`**, ajouts seuls) : `gabarits/instance/` gagne `restauration.compose.json` (une partie déchiffrée
  sur l'entrée standard ; `minio-donnees` en écriture, secrets en lecture) et `test-restauration.compose.json` (projet
  jetable : son Mongo, son volume, son réseau, rien d'externe) ; `sauvegardes.json` : bloc `restauration` ; juge : fautes
  `TEST_NON_JETABLE`, `RESTAURATION_DIVERGENTE` ; `agent-executeur.openapi.json` 1.6.0 : `epoque` dans `GET /heure` et `GET
  /sauvegardes`, plus `pointDeRestauration`, `test`, `derniereRestauration` ; attente `SAUVEGARDE_AVANT_MIGRER` de `GET
  /promotion` ; `contact-requete.schema.json` : `supervision.sauvegardes` (facultatif). **agent 0.10.0** :
  `src/sauvegardes/restauration.ts`, `agent-montage restaurer`, journal `RESTAURATION*`, `TEST_DE_RESTAURATION`. **centrale** :
  voyant `ORANGE` sur un test échoué, `sauvegardes` dans la ligne de `GET /parc`, `npm run restaurer`. **A** : rien à générer
  (l'écran de la console d'EPIC-153 lira `GET /parc`). **C**, **D** : rien.
- **2026-12-09, STORY-1196 — LIVRÉ** (plateforme #52 `dev` `ad3b89a`, étiquette **`contrats-agent-v1.7`** ; agent #11 `dev`
  `69c7679`, `agent-0.9.0` ; centrale #12 `dev` `cbdcd3c`) : conforme à l'annonce ci-dessous, sauf le nom des variables du
  trousseau (`AGENT_SAUVEGARDES_TROUSSEAU`, `CENTRALE_SAUVEGARDES_TROUSSEAU`) ; `GET /sauvegardes` rend `echeance`. **A**,
  **C**, **D** : rien.
- **2026-12-09, STORY-1196 (lot 8, n° 30) — sauvegarder en 3-2-1, annoncée AVANT le code** (fiche `stories/STORY-1196.md`,
  D-1196-1 → 12). **Interne au moteur (B)** : aucun fait Kafka, aucun manifeste de module, aucun droit, rien au catalogue,
  aucun fichier commun. **prospera-plateforme** (part « moteur », étiquette neuve **`contrats-agent-v1.7`**, ajouts seuls) :
  `gabarits/instance/` gagne `sauvegardes.json` (politique : complète quotidienne, incrément horaire, rétention 7/4/3, volumes
  exclus), `sauvegardes.cas.json` (cas rejoués par l'agent et la centrale), `sauvegarde.compose.json` (la capture, sur sa
  sortie standard, `minio-donnees` et secrets en lecture seule) ; `agent.compose.json` gagne les volumes `sauvegardes`,
  `sauvegardes-hors-machine` (second support), `cle-sauvegardes` ; `espace.compose.json` : `--oplogMinRetentionHours 2` ;
  juge : faute `VOLUME_EXCLU` ; `agent-executeur.openapi.json` 1.5.0 : `GET /sauvegardes`. **agent 0.9.0** : `src/sauvegardes/`,
  journal `SAUVEGARDE_*`, `agent-montage cle-de-secours`. **centrale** : sa propre sauvegarde (variables
  `CENTRALE_SAUVEGARDES*`), aucune route publique changée. **A** : rien à générer. **C**, **D** : rien.
- **2026-12-09, STORY-1195 — LIVRÉ** (plateforme #51 `dev` `c6e3217`, étiquette **`contrats-agent-v1.6`** ; agent #10 `dev`
  `166d73d`, `agent-0.8.0` ; centrale #11 `dev` `e19cd76`) : conforme à l'annonce ci-dessous. **A**, **C** : rien. **D** : le
  modèle `fin-de-maintenance` (« Demandes »).
- **2026-12-09, STORY-1195 (lot 8, n° 29) — fin de maintenance et version figée, annoncée AVANT le code** (fiche
  `stories/STORY-1195.md`, D-1195-1 → 10). **Interne au moteur (B)**, plus une demande à **D** (« Demandes »). Aucun fait
  Kafka, aucun manifeste de module, aucun droit, rien au catalogue, aucun fichier commun. **prospera-plateforme** (part
  « moteur », étiquette neuve **`contrats-agent-v1.6`**, ajouts seuls) : `agent-executeur.openapi.json` 1.4.0 — l'attente
  de promotion gagne `VERSION_FIGEE`, `GET /confiance` gagne `versionFigee` (facultatif : `{ figee, miseAJour, jour }`) ;
  contact, manifeste, licence inchangés. **agent 0.8.0** : copie `v1.6` ; figée quand le jour de l'horloge scellée dépasse
  `miseAJour` de la licence acceptée (jamais la plateforme) ; figée, seul un correctif critique de la version du réel, sa
  majeure maintenue, avance ; le reste attend `VERSION_FIGEE` ; le retour jamais bloqué. **centrale** : publication `422
  MAINTENANCE_NON_CONFORME` (la première version d'une majeure promet 3 ans, à 31 jours près en deçà) `|
  MAINTENANCE_DIVERGENTE` (une autre version ou un correctif ne porte pas la date de la majeure) ; `PUT …/version-cible` `409
  VERSION_FIGEE` ; ni annonce, ni livraison, ni imposition d'un correctif non critique à une instance figée (état d'horloge
  `VERSION_FIGEE`) ; alerte `FIN_DE_MAINTENANCE` 90 jours avant la fin de maintenance de la majeure d'une instance figée,
  e-mails au **DG** (`contrat.dg`, facultatif) et à Money Vibes (modèle `fin-de-maintenance`, demandé à D ; `HORS_PERIMETRE`
  rejoué d'ici là) ; routes d'opérateur de simulation `GET /api/centrale/v1/maintenance`, `POST
  /api/centrale/v1/maintenance/tours`. **A** : rien à générer. **C** : rien. **D** : la demande ci-dessous.
- **2026-12-09, STORY-1194 — LIVRÉ** (centrale #10 `dev` `5477d5f` ; agent #9 `dev` `6139280`, `agent-0.7.0`) : conforme à
  l'annonce ci-dessous ; le tour des correctifs rend aussi `horloges`. **A**, **C**, **D** : rien de neuf.
- **2026-12-09, STORY-1194 (lot 8, n° 28) — le correctif s'applique seul à 72 heures, annoncée AVANT le code** (fiche
  `stories/STORY-1194.md`, D-1194-1 → 12). **Interne au moteur (B)** : aucun fait Kafka, aucun manifeste de module, aucun
  droit, rien au catalogue, **aucun contrat de `prospera-plateforme`** (l'agent recopie `contrats-agent-v1.5`).
  **centrale** : l'horloge (`echeanceLe` = `prevenuLe` + 72 h), le report unique (route d'opérateur de simulation `POST
  /api/centrale/v1/correctifs/annonces/{id}/report` `{ jusquau }` : `404 ANNONCE_INCONNUE`, `409 HORLOGE_NON_PARTIE |
  REPORT_DEJA_FAIT | ECHEANCE_PASSEE | CORRECTIF_APPLIQUE`, `422 REPORT_INVALIDE | REPORT_TROP_LONG`), l'imposition à
  l'échéance (cible = le correctif, fenêtre `[échéance, + 30 j[`, portées par l'état voulu ; reposée à chaque tour) ; la
  vue `GET …/correctifs` gagne `echeanceLe`, `report`, `imposeLe`, `appliqueLe`, `revenuLe`, `horloge` ; un `403
  APPELANT_HORS_PERIMETRE` de notification-service devient `HORS_PERIMETRE`, rejoué à chaque tour (l'horloge part seule
  après la fusion du modèle `correctif-securite` de D). **agent 0.7.0** : copie `v1.5`, `correctifs` déposés et lus ; le
  retour arrière relance la version d'avant au niveau de correctif courant ; en gel, un correctif déposé passe par
  `CORRECTIF_PAR_FICHIER` ; `/promotion` et `miseAJour` inchangés. **A**, **C**, **D** : rien de neuf.

- **2026-12-09, STORY-1193 (lot 8, n° 27) — l'artefact de correctif, sans migration, annoncée AVANT le code** (fiche
  `stories/STORY-1193.md`, D-1193-1 → 9). **Interne au moteur (B)**, plus une demande à **D** (« Demandes »). Aucun fait
  Kafka, aucun manifeste de module, aucun droit, rien au catalogue ; aucun fichier commun. **prospera-plateforme** (part
  « moteur », étiquette neuve **`contrats-agent-v1.5`**, ajouts facultatifs seuls) : `manifeste-version@1` gagne `nature`
  (`VERSION` | `CORRECTIF`), `correctif` (`avis`, `cvss`, `exploitee`, `critique` lié par le schéma à `cvss ≥ 9 ∨
  exploitee`, `references`) et `services[].migrations` ; un `CORRECTIF` : niveau ≥ 1, `SANS_PERTE`, `migrer: false` et
  `migrations` partout. `contact-reponse@1` gagne `correctifs` (≤ 4 JWS) ; `contact.openapi.json` 1.5.0. La CI de
  publication (`scripts/publication.ts`, `scripts/publier-version.ts`) refuse avant signature un correctif qui porte une
  migration (`CORRECTIF_AVEC_MIGRATION`), une perte, une majeure hors maintenance, deux correctifs d'une majeure.
  **centrale** : publication d'un `CORRECTIF` (`422 BASE_NON_PUBLIEE | MAJEURE_HORS_MAINTENANCE | CORRECTIF_AVEC_MIGRATION`),
  annonces par instance, ticket d'appel, e-mail au DSI et à Money Vibes (`correctif-securite`), `prevenuLe` ; `correctifs`
  dans la réponse du contact **pour un agent ≥ 0.7.0 seulement** (l'agent 0.6.0 reçoit la réponse de 1192 à l'octet) ;
  routes d'opérateur de simulation `GET /api/centrale/v1/correctifs`, `POST /api/centrale/v1/correctifs/tours`. **A** :
  rien à générer (la console et le bandeau viendront sur des routes authentifiées). **C** : rien. **D** : la demande
  ci-dessous.

- **2026-12-09, STORY-1193 — LIVRÉ** (plateforme #50 `dev` `f7957f0`, étiquette **`contrats-agent-v1.5`** ; centrale #9
  `dev` `a7c01ef`) : conforme à l'annonce, plus `422 BASE_SANS_MIGRATIONS` à la publication ; les interrupteurs d'un
  correctif sont recopiés de sa base. L'agent reste à `v1.4.1` (il recopiera `v1.5` en 1194). **A**, **C** : rien. **D** :
  le modèle `correctif-securite` (demande prise).
- **2026-12-09, STORY-1192 — LIVRÉ** (catalogue #135 `dev` `f8ce638`, BFF #51 `dev` `9267c55`, recette #42 `dev`
  `0964abc`) : conforme à l'annonce du 08/12 ci-dessous (route, `DELETE`, `409 MODULE_DESINSTALLE`, relais BFF, quatre
  codes). Aucun fait, aucun manifeste. **A** : types du BFF à régénérer.
- **2026-12-08, demande « af » — LIVRÉ** (comptabilité #58, `dev` `b88ed6d`) : conforme à l'annonce ci-dessous. **→ A** :
  régénérer les types (`npm run gen:api`) ; seule la description de `SourceDto.origine` change.
- **2026-12-08, demande « af » (← D, STORY-1204) — les règles d'affectation avant la mémoire dans le lot de factures,
  annoncée AVANT la fusion** (fichier commun : `openapi.json` de la comptabilité, D-L8-1). **`SourceDto.origine`** (lot de
  factures : `POST`, `GET` et `GET {lotId}`, `…/apercu` de `…/exercices/{exerciceId}/factures/lots`) nomme deux origines de plus : **`REGLE_DOSSIER`**,
  **`REGLE_CABINET`**, avec les précisions `regle` (numéro), `version`, `regleId` (chaînes) ; elles sortent sur
  `proposition.compte.source` et `proposition.tva.source`. Ordre : correction, puis règle, puis mémoire, puis compte par
  défaut du tiers ; la mémoire garde `journal` et `tiers`. Le changement d'OpenAPI est une **description** (le champ reste
  une chaîne libre) : aucun schéma ni route neuf, aucun fait Kafka, aucun manifeste. **→ A** : types à régénérer
  (`npm run gen:api`) ; l'écran du lot peut dire « proposé par la règle n° … (version …) » (FE-170).
- **2026-12-08, STORY-1192 (lot 8, n° 26) — désinstaller et réinstaller un module, annoncée AVANT la fusion** (fiche
  `stories/STORY-1192.md`, D-1192-1 → 13 ; fichier commun : `openapi.json` du catalogue). **Catalogue** : route neuve
  `POST /api/v1/desinstallations` (`entitlement:revoke`, `{ organisationId, module }` → `201` / `200` rejeu ; `409`
  `MODULE_REQUIS_PAR` avec `modules`, `MODULE_NON_INSTALLE`, `INSTALLATION_EN_COURS`, `MODULE_NON_DESINSTALLABLE`) ; le
  `DELETE …/catalog/entitlements/{org}/{module}` désinstalle un module installé par le moteur (mêmes refus, même réponse ;
  `operationId` `ConsoleEntitlementsController_revoke_v1`) ; le `PUT` rend `409 MODULE_DESINSTALLE` à une sanction sur un
  module désinstallé ; une réinstallation (`POST /installations`) retrouve configuration et référentiels du droit.
  **BFF** : `POST /api/v1/admin/orgs/{orgId}/desinstallations` (`{ module }`) ; quatre codes de plus relayés avec
  `details.modules`. **Aucun fait Kafka, aucun manifeste** : `entitlement.changed` `REVOKED` et `etat-publie.changed`
  `DESINSTALLE` existent ; les gardes refusent déjà `DESINSTALLE`. **A** : types du BFF à générer (une route ; écrans en
  S9). **C, D** : rien.

- **2026-12-08, demandes « y » et « ab » — LIVRÉ** (balance #202 `dev` `f7d0c59`, catalogue #133 `dev` `fbb7fc3`,
  comptabilité #53 `dev` `8d0e769`, bilan #217 `dev` `769e00f`, dossier #73 `dev` `020a8c8`) : conforme à l'annonce ;
  « ac » (`notification` 1.4.0) recopié dans catalogue #133. C et D prévenus.
- **2026-12-08, demandes « y » et « ab » (lot 8) — annoncées AVANT la fusion (D-L8-1, « ⚠ Communs »)**.
  **« y »** (suite de STORY-1227 de C, bilan #215, `dev` `e6a01d5`) : `syscohada-revise@2.5` recopié à l'octet
  (sha256 `316b386f…0a36a57`). **balance #202** : l'asset et le registre (copie de référentiel), pont `SN`
  `['2.5', '2.4', '2.3', '2.2', '2.1']` — `@2.5` cible des nouveaux octrois, un octroi `@2.4` reste servi `@2.4` ;
  `REFERENTIEL_NON_HABILITE` réclame désormais `syscohada-revise@2.5`. **catalogue #133** : relevé des paquets (18
  couples), packs `distributeur` et `cabinet` à `@2.5`. **comptabilité #53** : `plans-publies.json` SN ←
  `@2.5` (1 409 comptes, 687 n'est plus proposé), table de passage vendue `@2.4` → `@2.5` (le reporting range
  697 seul en RN ; 687 sort parmi les non rattachés) ; `table` du reporting rend `syscohada-revise@2.5`. Aucune
  route, aucun DTO, aucun fait, aucun manifeste ne change. **A** : rien à générer. **C** : rien (fiscal non
  touché). **D** : la ligne `@2.5` du miroir de `dossier-service` est faite par B dans la même suite (accord de D).
  **« ab »** : **bilan #217** — `SyntheseFiscaleLiasseDto.solde` est une **valeur absolue**, `sens` porte
  `A_PAYER | CREDIT` (la description disait « signé ») ; OpenAPI régénéré (descriptions seules, fichier commun).
  **A** : types inchangés (descriptions). **C** : fiscal lit déjà `|solde|` et `sens`.

- **2026-12-08, STORY-1191 (lot 8, n° 25) — LIVRÉ** (plateforme #48, `dev` `8bba39b`, étiquette `contrats-agent-v1.4`,
  puis #49, `dev` `7b6fd11`, étiquette **`contrats-agent-v1.4.1`** ; agent #8, `dev` `73b9e5a` ; centrale #8, `dev`
  `7bd01fc`) : conforme à l'annonce, plus **`contrats-agent-v1.4.1`** — les instants de `supervision` sont un motif
  (`INSTANT_UTC`) et non `format: 'date-time'`, que l'agent et la centrale (Ajv strict sans `ajv-formats`) refusent
  (D-1191-11). Copiez `v1.4.1`, pas `v1.4`. **A** : rien à générer (routes d'opérateur de simulation). **C** : rien.
  **D** : demande servie (notification #106).
- **2026-12-08, STORY-1191 (lot 8, n° 25) — superviser le parc, annoncée AVANT le code** (fiche `stories/STORY-1191.md`,
  D-1191-1 → 10). **Interne au moteur (B)**, plus une demande à **D** (ci-dessous, « Demandes »). Aucun fait Kafka, aucun
  manifeste, aucun droit. **prospera-plateforme** (part « moteur », étiquette neuve `contrats-agent-v1.4`, ajouts seuls ;
  aucun fichier commun) : `contact-requete@1` gagne l'objet facultatif fermé `supervision` (`sante`, `sonde`, `liaison` :
  des codes, des noms de services, des dates) ; `contact.openapi.json` 1.4.0 ; `agent-executeur.openapi.json` 1.3.0
  (`GET /supervision`). **centrale** : parc, alertes (`AGENT_MUET` à J+7, `CENTRALE_MUETTE`, `ECART_SONDE`), envoi par la
  route directe de `notification-service` ; routes d'opérateur de simulation `GET /api/centrale/v1/parc`,
  `GET /api/centrale/v1/alertes`, `POST /api/centrale/v1/supervision/tours`. **agent** (`agent-0.6.0`) : sonde, santé,
  liaison. **A** : rien à générer (la console viendra sur des routes authentifiées). **C** : rien.
- **2026-12-08, STORY-1190 (lot 8, n° 24) — LIVRÉ** (plateforme #47, `dev` `5424232`, étiquette `contrats-agent-v1.3` ;
  centrale #7, `dev` `564ea16` ; agent #6, `dev` `bab5b07`) : conforme à l'annonce, plus `ENROLEMENT_NON_LIVRE` (503) et
  `DEMANDE_TROP_GRANDE` (413) à l'enrôlement, `CENTRALE_AC` (facultative) dans le gabarit. **A** : rien à générer (routes
  d'opérateur de simulation ; la console viendra sur des routes authentifiées). **C**, **D** : rien.
- **2026-12-07, STORY-1190 (lot 8, n° 24) — monter une instance sur site, annoncée AVANT le code** (fiche
  `stories/STORY-1190.md`, D-1190-1 → 12). **Interne au moteur (B)** : aucune route, aucun fait, aucun manifeste de A, C
  ou D. **prospera-plateforme** (part « moteur », étiquette neuve `contrats-agent-v1.3`, ajouts seuls ; aucun fichier
  commun, `package.json` inchangé) : `contrats/agent/enrolement-demande@1` et `enrolement-reponse@1` ;
  `contact.openapi.json` 1.3.0 (`POST /api/centrale/v1/enrolements` ; le contact en `mutualTLS`, refus
  `401 CERTIFICAT_REQUIS | CERTIFICAT_INCONNU`, `403 CERTIFICAT_AUTRE_INSTANCE`) ; `vecteurs/mtls/` (AC d'enrôlement et
  certificat TLS de la centrale, de TEST) ; **`gabarits/instance/`** neuf (le gabarit Compose de l'instance : projets
  `-agent`, `-essai`, `-reel`, configuration minimale, secrets déclarés, balayage ; test de conformité). **centrale** :
  `CENTRALE_CONTACT=mtls`, enrôlement, routes d'opérateur de simulation (jetons, montage). **agent** (`agent-0.5.0`) :
  `src/montage/`, contact mTLS. Dépendance neuve `@peculiar/x509` ~1.14.3 (agent, centrale). **A** : les écrans de
  montage et d'enrôlement de la console viendront sur des routes authentifiées de la centrale (rien à générer ici).
  **C**, **D** : rien.
- **2026-12-07, STORY-1145 (lot 8, n° 23) — LIVRÉ** (comptabilité #51, `dev` `faa9adf` ; catalogue #131, `dev`
  `3c09576`) : conforme à l'annonce, plus **D-1145-12** : les lignes de 421 et 422 (collectifs `SALARIE`) portent un
  tiers collectif du dossier, « Personnel (paie) » (code `PAIE-PERSONNEL`, référence `paie:<dossierId>`) ;
  `clientDuFlux` reçoit une catégorie (interne). **A** : types à générer (FE-159).
- **2026-12-08, demande « x » — LIVRÉ** (paiement #134, `dev` `76ab2f4`) : conforme à l'annonce ci-dessous. **À jouer au
  déploiement de `paiement`** : `npm run migrate:index-contrat-actif`. **C** : tolérance D-1211-17 à retirer (prévenu).
- **2026-12-07, demande « x » (lot 8, défaut de B trouvé par C en STORY-1211, D-1211-17) — l'unicité du contrat ACTIF,
  annoncée AVANT la fusion** (paiement **#134**, branche `MNV-x-index-abonnement`). **Fichiers communs de `paiement`
  (D-L8-1, « ⚠ Communs »)** : `package.json` (script `migrate:index-contrat-actif`) et **une migration**,
  `src/migrations/index-du-contrat-actif.ts` — la seule en vol sur ce service (aucune PR ouverte au 07/12). Index de
  `abonnements` renommés : unique partiel `abonnement_actif_unique_par_organisation` (`{ organizationId: 1 }`, `statut`
  `ACTIF`) et `abonnement_par_organisation` (`{ organizationId: 1, statut: 1 }`) ; l'ancien `organizationId_1` disparaît.
  **À jouer au déploiement** : `npm run migrate:index-contrat-actif` (`MONGODB_URI`) — s'arrête en erreur en listant les
  organisations à plusieurs contrats ACTIF (à résoudre par l'exploitation, puis rejouer). Aucune route, aucun fait,
  aucun manifeste. **C** : retirer la tolérance D-1211-17 de `test/parrainage.conformite-spec.ts` après la fusion.
  **A**, **D** : rien.
- **2026-12-07, STORY-1145 (lot 8, n° 23) — l'écriture de paie du mois, annoncée AVANT la fusion** (fiche
  `stories/STORY-1145.md`, D-1145-1 → 11 ; comptabilité **#50**, branche `MNV-1145`). **comptabilite**, ajouts seulement :
  manifeste **0.22.0** (`consomme` += `paie.periode.cloturee@1` ; **aucun droit, aucune route, aucun fait publié**).
  **Fait consommé** `paie.periode.cloturee@1` (C, 1092) : copie à l'octet `contrat/consommes/paie.periode.cloturee.json`
  (sha256 `20496c9a…`, identique sur paie `dev` `a4e8346` et `86f1c7d`), groupe `comptabilite-flux-de-paie`
  (`KAFKA_FLUX_DE_PAIE_GROUP_ID`). Un fait gardé par période (`PAIE_PERIODE_CLOTUREE`, `sourceId` = `dossierId:AAAA-MM`) ;
  écriture `FLUX` au brouillard du journal OD au dernier jour de la période, pièce interne `PAIE-AAAA-MM`. Table
  `imputation-des-flux@1` SN **version 5** (section `paie`). **OpenAPI, additif** (cliché régénéré) : `PAIE_PERIODE_CLOTUREE`
  dans `TYPES_DE_FAIT_SOURCE` et les filtres `fait` (`GET …/ecritures`, `GET /dossiers/{d}/flux`) ; `FaitSourceDto.paie`
  `{ periode, nombreDeBulletins, coutEmployeur, netAPayer }` (facultatif) ; refus neuf **422 `PAIE_ECART_LIVRE`**
  `{ chargesDeLEcriture, coutEmployeur, ecart }` à `POST …/ecritures/{id}/validation`. **Fichiers communs de la
  comptabilité (D-L8-1, « ⚠ Communs »)** : le manifeste (source ici, recopie au catalogue dans la story), le contrat
  OpenAPI ; `app.module.ts` inchangé (le consommateur entre dans `FluxModule`) ; aucune collection neuve, aucune
  migration ; rien dans `import-ecritures` ni `automatisation`. **A** : FE-159 (filtre « paie », lien vers la période,
  refus `PAIE_ECART_LIVRE`) — types à générer. **C** : rien à faire (le fait est lu tel quel) ; demandes « u » (`paie`
  0.3.0) et « w » (`paiement` 1.6.0, si la 1211 est fusionnée) recopiées au catalogue dans cette story. **D** : rien.
- **2026-12-07, STORY-1164 (lot 8, n° 22) — LIVRÉ** (comptabilité #47, `dev` `6891c62`, et #48, `dev` `f12af96` ;
  catalogue #130, `dev` `37a821e`) : conforme à l'annonce ; `RangementDto` du reporting renommé
  `RangementDuReportingDto` (garde des homonymes) ; `openapi.json` régénéré. **A** : types à générer (FE-165).
  **D** : demande « → D » ci-dessous.
- **2026-12-06, STORY-1164 (lot 8, n° 22) — le reporting du mois en une page, annoncé AVANT la fusion** (fiche
  `stories/STORY-1164.md`, D-1164-1 → 13 ; comptabilité, branche `MNV-1164`). **comptabilite**, ajouts seulement :
  manifeste **0.21.0** (trois routes de lecture, un fait publié, **aucun droit neuf**). Routes sous
  `/api/v1/dossiers/{d}/exercices/{e}/reporting` : `GET /mois/{AAAA-MM}` (`comptabilite:dossier:consulter` ;
  `ReportingDuMoisDto` : chiffres du mois et du cumul — `chiffreAffaires`, `margeCommerciale`, `valeurAjoutee`,
  `excedentBrutExploitation`, `resultatNet`, face au même mois de N-1 s'il est clos —, `tresorerie` au dernier jour et
  `prevision` à 30 et 60 jours, `delais` constatés, `obligations` du mois suivant, `mot`, trois `messages`, dernier
  `envoi`) ; `PUT /mois/{AAAA-MM}/mot` `{ faitsMarquants, decisionsAttendues }` (`comptabilite:ecriture:saisir`) ; `POST
  /mois/{AAAA-MM}/envoi` `{ canal: EMAIL }` (`comptabilite:periode:cloturer` ; 201, 200 au rejeu) ; `GET /envois`
  (historique, `moisAEnvoyer`) ; `GET /mois/{AAAA-MM}/pdf?version=` (PDF figé, `X-Empreinte-Sha256`). Refus neufs : 409
  `REPORTING_HORS_REFERENTIEL`, `REPORTING_DEJA_ENVOYE` ; 422 `CANAL_INDISPONIBLE` ; 404 `REPORTING_NON_ENVOYE` ; 400
  `VERSION_MALFORMEE` ; un mois ouvert : 409 `PERIODE_NON_CLOSE` (existant). **Fait publié neuf**
  `comptabilite.reporting.envoye` v1 (outbox ; `contrat/schemas/comptabilite.reporting.envoye.v1.json` : dossier, mois,
  version, envoi, clôture, canal, `document { sha256, octets }`, `messages[]`, auteur, date ; ni nom ni adresse). Appel
  sortant neuf : `GET {fiscal-service}/echeances?dossierId=` au jeton du membre (`FISCAL_SERVICE_URL`, facultative :
  vide ⇒ bloc `INDISPONIBLE`). Rangement du PDF à la GED par la route de service de 1213 (`cible=REPORTING_MENSUEL`).
  Montants en francs entiers (la comptabilité), pas en unités mineures × 100. **Fichiers communs de la comptabilité
  (D-L8-1, « ⚠ Communs »)** : `app.module.ts` (module `reporting`), le manifeste (source ici, recopie au catalogue) ;
  deux collections neuves (`mots_du_reporting`, `envois_de_reporting`) au plan d'effacement C13 ; aucune migration ;
  rien dans `import-ecritures` ni `automatisation`. **A** : FE-165 (types à générer). **D** : `notification-service`
  peut consommer le fait (demande « → D » à la livraison). **C** : rien à faire.
- **2026-12-02, STORY-1163 (lot 8, n° 21) — LIVRÉ** (bilan #212, `dev` `cb4f08a`) : conforme à l'annonce. **C** : C
  prévenu de la fusion ; demande « → C » ci-dessous. **A** : types à générer (non bloquant).
- **2026-12-02, STORY-1163 (lot 8, n° 21) — le résultat fiscal et la liquidation de l'IS dans la liasse figée,
  annoncés AVANT la fusion** (fiche `stories/STORY-1163.md`, D-1163-1 → 10 ; bilan **#212**). **bilan**, ajouts
  seulement au contrat OpenAPI : `POST …/bilan/etats/{id}/valider` lit au **jeton du membre** `GET
  {balance}/dossiers/{d}/fiscal/resultat-fiscal` et `…/liquidation` (appels sortants neufs, aucun droit neuf ; adresse
  `BALANCE_SERVICE_URL`, défaut `http://balance-service:3007/api/v1`) et scelle `liasse.etatsFiscaux`
  (`EtatsFiscauxLiasseDto` : `statut PRODUITS | NON_PRODUITS`, `motif?`, `postes[] { etat, poste, montantN }`,
  `controles[]`, `synthese`, `source`) ; refus neufs de `valider` : **422 `ETATS_FISCAUX_INCOHERENTS`** (contrôles
  `RESULTAT_FISCAL_BALANCE`, `RESULTAT_FISCAL_ARTICULE`, `RESULTAT_FISCAL_ADDITION`, `RESULTAT_FISCAL_LIQUIDE`) et
  **503 `ETATS_FISCAUX_INDISPONIBLES`**. `GET …/versions/{v}/contenu` : `etats.RESULTAT_FISCAL` (cases 10 → 170) et
  `etats.LIQUIDATION_IS` (A → L) en `montantN`, cinq codes de plus dans `controles` (catégorie `BLOQUANT` /
  `INFORMATIF`, dont `IMPOT_COMPTABILISE`), bloc facultatif `etatsFiscaux { statut, motif, synthese, source }`. Aucun
  fait, aucun droit, manifeste `bilan` inchangé (dépend déjà de `balance`), aucune migration. **C** (fiscal-service) :
  les feuilles « Résultat fiscal » et « Liquidation IS_IR_MP » du gabarit `tg-dsf-1.0` et les contrôles E18 / E21
  peuvent désormais se remplir depuis le contenu (« Demandes ») ; le dossier de C dans bilan n'est pas touché. **A** :
  types à générer (écran de la liasse, non bloquant). **D** : rien à faire.

- **2026-12-02, STORY-1162 (lot 8, n° 20) — LIVRÉ** (balance #191, `dev` `694091e` ; catalogue #127, `dev`
  `85db8a8`, `balance` 1.5.0) : conforme à l'annonce. **A** : types à générer (FE-164, « Pour le client »). **D** :
  information (dépôt à la GED au jeton du membre). **C** : rien à faire.
- **2026-12-02, STORY-1162 (lot 8, n° 20) — les recommandations au client et le contrôle interne, annoncés AVANT le
  code** (fiche `stories/STORY-1162.md`, D-1162-1 → 13). **balance**, routes neuves (gate `balance`, portée du
  dossier ; `e` = année civile) : `GET /api/v1/controle-interne/grille` (`controle-interne@1` : douze questions,
  `reponseAttendue: OUI | NON`, observation toute écrite ; risque et recommandation des dix anomalies de 1157) ; `GET
  /api/v1/dossiers/{d}/exercices/{e}/controle-interne` (n'écrit rien ; réponses, `conforme`, `conformite { taux }`) ;
  `PUT …/controle-interne/{code}` `{ reponse: OUI | NON | PARTIEL, commentaire? }` (non conforme ⇒ observation
  ouverte) ; `GET …/observations` (n'écrit rien ; `observations[]`, `precedentes[]` de e-1 avec leur statut) ; `POST
  …/observations` (du cabinet) ; `PUT …/observations/{id}` (statut `OUVERTE | CORRIGEE | SANS_SUITE`, `RETIREE` par la
  grille ; `CORRIGEE` exige `verification`, `SANS_SUITE` un motif) ; `POST …/observations/anomalies` `{ exerciceId }`
  (anomalies ouvertes du mois `{e}-12` lues à la comptabilité) ; `GET …/lettre` (versions, `perimee`, rangement) ;
  `POST …/lettre` `{ fondsNumero? }` (associé ; PDF figé, SHA-256, rangé à la GED) ; `GET …/lettre/{version}/pdf` ;
  `POST …/lettre/{version}/ranger` (associé). Refus neufs : 404 `QUESTION_INCONNUE`, `OBSERVATION_INCONNUE`,
  `LETTRE_INCONNUE` ; 409 `CONTROLE_INTERNE_MODIFIE`, `LETTRE_A_JOUR`, `LETTRE_DEJA_RANGEE`, `OBSERVATION_RETIREE` ;
  422 `MOTIF_EXIGE`, `VERIFICATION_EXIGEE`, `ANOMALIES_INTROUVABLES`, `ANOMALIES_NON_CONSULTABLES`,
  `ANOMALIES_NON_EVALUABLES` ; 503 `COMPTABILITE_INDISPONIBLE`. **Manifeste `balance` 1.5.0** (source dans cette PR) :
  `routesLectureSeule` reçoit les trois lectures du programme de travail (1161, D-1161-12) et les cinq de 1162 ; aucun
  droit, aucun fait ; recopie au catalogue (balance seul). **Appels sortants neufs**, **jeton du membre** réémis : `GET
  …/periodes/{AAAA-MM}/anomalies` de la comptabilité (1157, B) ; `GET /api/v1/ged/cabinet/dossiers/{d}/fonds` et `POST
  /api/v1/ged/cabinet/pieces` de `document-service` (nature `NOTE_DE_SYNTHESE`, droit `ged:lot:numeriser` du membre) —
  **D** : information, aucun accès neuf ; une nature « lettre de recommandations » au plan de classement serait mieux
  (non bloquant, « Demandes »). **A** : types à générer (FE-164, « Pour le client »). **C** : rien à faire.
- **2026-12-02, ordre « t » (demande de D, STORY-1185) — LIVRÉ** (catalogue #126, `dev` `5379cb9`), conforme à
  l'annonce ci-dessous.
- **2026-12-02, ordre « t » (demande de D, STORY-1185) — `facturation` n'a plus de famille de référentiels au
  catalogue, annoncé AVANT la fusion** (D-L8B-t-1). Le semis (`modules.seed-data.ts`) passe `facturation` de
  `['zone-franche-togo']` à `[]`, comme le manifeste 1.3.0 de sa source ; l'écart `distributeur.facturation`
  (STORY-366) est clos ; le backfill de STORY-148 ne le touche plus ; migration neuve **`npm run
  migrate:famille-facturation`** (`src/migrations/famille-de-facturation.ts`, commun D-L8-1 avec `package.json`),
  qui ne réécrit que la liste exacte du semis. **Effet** : `facturation` s'octroie et s'ouvre SANS référentiel (le
  plan ne reste plus `EN_ATTENTE` à `OUVRIR`) ; **un octroi ou un plan qui en nomme un part en `422
  REFERENTIEL_NOT_APPLICABLE`** (règle de STORY-148). Les droits déjà octroyés gardent le leur. **D** : la recette
  `scripts/recette/1185` passe `zone-franche-togo@1.1` à `OUVRIR` (D-1185-12) : à retirer (« Demandes », → D).
  Q-B-L8-2 ne concerne plus `facturation`. Rien chez A ni C.

- **2026-12-02, STORY-1161 (lot 8, n° 19) — LIVRÉ** (balance #190, `dev` `e1b9ff7`) : conforme à l'annonce ;
  manifeste `balance` inchangé. **A** : types à générer (FE-164, « Le travail »). **C**, **D** : rien à faire.
- **2026-12-02, STORY-1161 (lot 8, n° 19) — le programme de travail de la clôture du dossier, annoncé AVANT le code**
  (fiche `stories/STORY-1161.md`, D-1161-1 → 13). **balance**, routes neuves (gate `balance`, portée du dossier ; `e` =
  année civile) : `GET /api/v1/programme-de-travail/referentiel` (`programme-de-travail@1` : 35 travaux annuels, 20
  contrôles mensuels ; `{ code, cycle, libelle, periodicite, preuveAttendue, automatique, echeance { depuis, jours },
  points[] }`) ; `GET /api/v1/dossiers/{d}/exercices/{e}/programme` (n'écrit rien ; `cloture`, `depot { date | null,
  motif? }` lu au paquet fiscal, `statut: EN_COURS | TERMINE`, `taches[]` avec échéance calculée, `enRetard`,
  responsable, `statut: A_FAIRE | FAIT | SANS_OBJET`, motif, preuve ; `avancement`) ; `PUT …/programme/{code}` `{ statut,
  motif?, preuve? }` (preuve `NOTE` | `PIECE_GED { pieceId, version }` vérifiée à la GED | `CONTROLES_DU_MOIS {
  exerciceId }` vérifiés à la comptabilité ; revue analytique et feuilles : automatiques) ; `PUT
  …/programme/{code}/responsable` `{ userId | null }` (associé) ; `POST …/programme/terminer` (associé ; figé, empreinte
  SHA-256) ; `GET /api/v1/programme-de-travail/portefeuille?exercice=` (avancement par dossier de la portée, charge par
  responsable). Refus neufs : 404 `TACHE_INCONNUE` ; 409 `TACHE_AUTOMATIQUE`, `PROGRAMME_TERMINE`, `PROGRAMME_MODIFIE` ;
  422 `MOTIF_EXIGE`, `PREUVE_EXIGEE`, `PREUVE_NON_ATTENDUE`, `TACHES_A_FAIRE`, `CONTROLES_NON_PASSES`,
  `CONTROLES_INTROUVABLES`, `CONTROLES_NON_CONSULTABLES` ; 503 `COMPTABILITE_INDISPONIBLE`. **Manifeste `balance`
  inchangé** (D-1161-12 : aucun droit, aucun fait ; `routesLectureSeule` avec 1162). **Appel sortant neuf** : `GET
  /api/v1/dossiers/{d}/exercices/{exerciceId}/periodes/{AAAA-MM}/controles` de la comptabilité (1148, B), **jeton du
  membre** réémis ; variable `COMPTABILITE_SERVICE_URL`. **A** : types à générer (FE-164, « Le travail »). **C**, **D** :
  rien à faire.
- **2026-12-02, ordre « s » (STORY-1090 de C) — LIVRÉ** (paiement #129, `dev` `37b39dc`). Conforme à l'annonce, avec
  les deux précisions de C : `encaissementId` `missions:<uuid>` repris tel quel ; identifiants en ObjectId
  (`{factureId}` mal formé ⇒ `400 CREANCE_INVALIDE`). Comptabilité #43 (copie du schéma), catalogue #122 (`paiement`
  1.5.0). **C** : `PAIEMENT_SERVICE_URL` branchable. **D** : la demande d'attribution (« Demandes »).
- **2026-12-02, ordre « s » (demande de C pour STORY-1090) — la Créance au créancier « cabinet », annoncée AVANT la
  fusion** (fiche : « Avancement », s, D-1090B-1 → 11). **paiement** : consomme `missions.facture.emise@1`,
  `missions.avoir.emis@1`, `missions.encaissement.saisi@1` (groupes `paiement-honoraires-factures`, `-avoirs`,
  `-encaissements`, depuis le début) ; **`paiement.encaissement.affecte@1` et `paiement.creance.changed@1` gagnent
  `HONORAIRE` dans l'énumération `source`** (BACKWARD au registre) ; `affecte@1` publié pour le paiement saisi :
  `encaissementId` `missions:<id>`, `MANUELLE` ; route neuve `POST /api/v1/creances/sources/HONORAIRE/{factureId}/lien`
  `{ compteEncaissementId, montantMineur, validiteJours?, payeur? }` ⇒ `201 { demandeId, url, expireLe }` ; refus
  `404 CREANCE_INTROUVABLE`, `409 COMPTE_ENCAISSEMENT_ABSENT`, `422 COMPTE_NON_AUTORISE`, `409 CREANCE_SOLDEE`,
  `422 MONTANT_SUPERIEUR_AU_RESTE_DU`, `400` (champ inconnu) ; `PUT /creances/sources/HONORAIRE/…` ⇒
  `422 SOURCE_OUVERTE_PAR_SON_FAIT`. Communs (D-L8-1) : `app.module.ts` (module `honoraires`), schéma Mongo `demandes`
  (`compteDeDestinationId` facultatif) et `encaissements` (`moduleCreancier` facultatif), deux schémas de
  `contrat/schemas/`, `.env.example` (trois groupes) ; aucune migration. **Manifeste `paiement` 1.5.0** (source dans
  cette PR ; recopie au catalogue, paiement seul). **C** : lire `affecte@1` source `HONORAIRE` ; ignorer les
  `encaissementId` préfixés `missions:` (les siens). **comptabilité (B)** : ignore `HONORAIRE` (`SOURCE_NON_TENUE`),
  copie du schéma recopiée. **D** : demande d'attribution de deux droits existants (D-1090B-6). **A** : rien (C relaie).
- **2026-12-02, STORY-1160 (lot 8, n° 18) — LIVRÉ** (balance #188, `dev` `14be042` ; catalogue #124, `dev`
  `f0d2f67`, `balance` 1.4.0) : conforme à l'annonce. **A** : types à générer (FE-164, « Les soldes »). **D** :
  information (lecture de la GED au jeton du membre). **C** : rien à faire.
- **2026-12-02, STORY-1160 (lot 8, n° 18) — la justification des comptes, feuille par feuille, annoncée AVANT le code**
  (fiche `stories/STORY-1160.md`, D-1160-1 → 14). **balance**, routes neuves (gate `balance`, portée du dossier ; `e` =
  année civile ; montants signés débiteur positif, unités mineures) : `GET /api/v1/dossiers/{d}/exercices/{e}/feuilles`
  (n'écrit rien ; dix feuilles par cycle `{ cycle, libelle, solde, totalElements, ecart, statut: A_PREPARER | PREPAREE |
  REVUE, perimee }` et `taux`) ; `GET …/feuilles/{cycle}` (comptes, éléments, écart, préparation, revue et empreinte,
  renvois, versions, `structureReconduite`) ; `PUT …/feuilles/{cycle}/elements` `{ elements[], explicationEcart? }`
  (`PIECE_GED` | `RAPPROCHEMENT` | `TABLEAU_IMPORTE`, `piece { pieceId, version }` vérifiée à la GED) ; `POST
  …/feuilles/{cycle}/preparer` | `revoir` (un autre que le préparateur ; fige avec empreinte SHA-256) | `renvoyer`
  `{ motif }` ; `GET /api/v1/justification/portefeuille?exercice=` (taux par dossier de la portée). Refus neufs : 400
  `CYCLE_INCONNU` ; 404 `BALANCE_INTROUVABLE` ; 409 `BALANCE_NON_VALIDEE`, `FEUILLE_PREPAREE`, `FEUILLE_REVUE`,
  `FEUILLE_NON_PREPAREE`, `REVUE_PAR_LE_PREPARATEUR`, `FEUILLE_MODIFIEE` ; 422 `ECART_NON_EXPLIQUE`, `ELEMENTS_MANQUANTS`,
  `COMPTE_HORS_FEUILLE`, `PIECE_JUSTIFICATIVE_INCONNUE`, `PIECE_GED_NON_CONSERVEE`, `PIECE_GED_NON_CONSULTABLE` ; 503
  `DOCUMENTS_INDISPONIBLES`. **Manifeste `balance` 1.4.0** (source dans cette PR) : `routesLectureSeule` reçoit la
  revue analytique (1159), les deux lectures des feuilles et le portefeuille ; aucun droit, aucun fait ; recopie au
  catalogue (balance seul). **Appel sortant neuf** : `GET /api/v1/ged/cabinet/pieces/{p}/versions/{v}` de
  `document-service`, **jeton du membre** réémis (comme la comptabilité, 338) — **D** : information, aucun accès neuf.
  **A** : types à générer (FE-164, « Les soldes »).
- **2026-12-02, STORY-1159 (lot 8, n° 17) — LIVRÉ** (balance #186, `dev` `6028cdd`) : conforme à l'annonce. Manifeste
  `balance` inchangé. **A** : types à générer (FE-164). **C**, **D** : rien à faire.
- **2026-12-02, STORY-1159 (lot 8, n° 17) — la revue analytique d'une balance contre N-1, annoncée AVANT le code**
  (fiche `stories/STORY-1159.md`, D-1159-1 → 14). **balance**, routes neuves (gate `balance`, portée du dossier) :
  `GET /api/v1/dossiers/{d}/exercices/{e}/revue-analytique` (`e` = année civile ; n'écrit rien ; `{ dossierId, exercice,
  statut: EN_COURS | TERMINEE, version, balanceN, balanceN1, seuils, comptes[], compteurs, aExpliquer[], terminee?,
  precedente? }`, chaque compte `{ compte, libelle, soldeN, soldeN1, variation, variationPourcentage, nature: VARIATION |
  NOUVEAU | DISPARU, signale, explication? }`, soldes signés débiteur positif en unités mineures ; `seuils` `{ pourcentage,
  partDuChiffreDAffaires, montant, chiffreDAffaires, origine: PROPOSE | CABINET | DOSSIER, aValiderParExpert }`) ;
  `PUT …/revue-analytique/explications/{compte}` `{ texte }` ; `POST …/revue-analytique/terminer` (fige : balances N et
  N-1 avec version et `checksum`, seuils, comptes, explications, empreinte SHA-256) ; `PUT` / `DELETE
  …/revue-analytique/seuils` et `GET` / `PUT /api/v1/revue-analytique/seuils` (le cabinet) — les `PUT`/`DELETE` de seuils
  à `TENANT_ADMIN` seul. Seuils proposés 15 % et 0,5 % du chiffre d'affaires (celui de la liquidation), « à valider par un
  expert ». Refus neufs : 404 `BALANCE_INTROUVABLE`, `COMPTE_HORS_REVUE` ; 409 `BALANCE_N_NON_VALIDEE`,
  `BALANCE_N1_INTROUVABLE`, `SEUIL_DE_SIGNIFICATION_INDETERMINE`, `REVUE_TERMINEE` ; 422 `EXPLICATIONS_MANQUANTES`.
  **Fichiers communs de balance (D-L8-1, « ⚠ Communs »)** : `app.module.ts` (module `RevisionModule`) ; deux collections
  neuves (`revues_analytiques`, `seuils_revue_analytique`) au plan d'effacement et d'export (34 objets exportés au lieu
  de 32). Aucun droit, aucun fait, aucune migration ; manifeste `balance` inchangé (pas de recopie au catalogue).
  **A** : FE-164 (attendu 1), types à générer. **C** et **D** : rien à faire.
- **2026-12-02, STORY-1157 (lot 8, n° 16) — LIVRÉ** (comptabilité #42, `dev` `e14ab0c` ; catalogue #121) : conforme à
  l'annonce, sauf : `SANS_PIECE` et `ESPECES_AU_DELA_DU_PLAFOND` sont **un point par mois** qui cite toutes les
  écritures en cause (comme la maquette FE-163). Manifeste 0.20.0 recopié au catalogue et aux sources. **A** : types à
  générer (FE-163). **D** : rien à faire.
- **2026-12-02, STORY-1157 (lot 8, n° 16) — les anomalies du journal, par règles, annoncées AVANT le code** (fiche
  `stories/STORY-1157.md`, D-1157-1 → 18). **comptabilité**, routes neuves sous `/api/v1/dossiers/{d}` :
  `GET …/anomalies/regles` (le catalogue `anomalies-du-journal@1` 1.0.0 par référentiel : `code`, `gravite`
  `EN_PREMIER` | `A_VERIFIER`, `libelle`, `detail`, `compteRevelateur`, `comptes`, `seuils`, `source`,
  `aValiderParExpert` ; lu aussi par `assistant-service`) ; `GET …/exercices/{e}/periodes/{periode}/anomalies`
  (`?gravite=`, `?etat=OUVERTE|LEVEE` ; `regles[]` avec `statut` `EVALUEE` | `NON_EVALUEE` et `trouvees`,
  `anomalies[]` `{ id, code, gravite, compteRevelateur, compte?, tiersId?, montant?, phrase, ecritures[],
  nombreDEcritures, empreinte, etat, levee? }`, `compteurs`) ; `POST …/anomalies/{anomalieId}/levee` `{ motif }` et
  `POST …/anomalies/{anomalieId}/remise` `{ motif? }` (201 : la liste du mois ; piste `ANOMALIE_LEVEE`,
  `ANOMALIE_REMISE`). Codes (ceux de la maquette FE-163) : `FACTURE_EN_DOUBLE`, `MEME_MONTANT_7J`,
  `FOURNISSEUR_DEBITEUR`, `CLIENT_CREDITEUR`, `ATTENTE_ANCIEN`, `SANS_PIECE`, `ESPECES_AU_DELA_DU_PLAFOND`,
  `PAIEMENT_PORTEFEUILLE_NEUF`, `COMPENSATION_SANS_CONVENTION`, `CONTREPASSATION_DOUBLE`. Lire :
  `comptabilite:dossier:consulter` ; lever et remettre : `comptabilite:ecriture:valider`. Refus neufs : 404
  `ANOMALIE_INCONNUE` ; 409 `ANOMALIE_DEJA_LEVEE`, `ANOMALIE_NON_LEVEE`. **Clôture du mois (1147)** : l'entrée
  `PERIODE_CLOTUREE` porte `anomalies` (version) et `anomaliesOuvertes` ; rien ne bloque. Collection
  `levees_d_anomalie` (ajout seul). Aucun droit neuf, aucun fait. Manifeste **0.20.0** (deux lectures de plus).
  **A** : FE-163 (attendu 2), types à générer. **D** : lecture seule de `imports_d_ecritures` (l'écriture importée
  dont la colonne pièce était vide, sans pièce rattachée depuis, est une anomalie `SANS_PIECE`, D-1157-10).
- **2026-12-02, STORY-1152 (lot 8, n° 15) — LIVRÉ** (comptabilité #41, `dev` `dc8c6e9` ; catalogue #119) : conforme à
  l'annonce, sauf : manifeste **0.19.0** (1173 de D a pris 0.18.0) ; l'impôt sur un mois clos ou un compte absent du
  plan reprend les refus de la saisie (422 `PERIODE_CLOSE`, `COMPTE_INCONNU`…) ; `PROVISIONS` faite sans revue à jour :
  409 `REVUE_DES_PROVISIONS_MANQUANTE`. **A** : types à régénérer (FE-161). **D** : `origine` a la valeur `IMPOT` ; une
  clôture SN exige les travaux (le socle `cloture` les déclare sans objet).
- **2026-12-02, STORY-1152 (lot 8, n° 15) — les travaux d'inventaire dans l'ordre, annoncés AVANT le code** (fiche
  `stories/STORY-1152.md`, D-1152-1 → 10). **comptabilité**, routes neuves sous `/api/v1/dossiers/{d}/exercices/{e}` :
  `GET …/travaux-inventaire` (les huit étapes dans l'ordre : `REGULARISATIONS`, `AMORTISSEMENTS`, `STOCKS`,
  `DEPRECIATIONS`, `PROVISIONS`, `RESULTAT_AVANT_IMPOT`, `IMPOT`, `RESULTAT_NET` ; statut `A_FAIRE` | `FAIT` |
  `SANS_OBJET`, `raison?`, `declaration?`, `ecritures` liées avec `lien: ORIGINE | COMPTE | DECLAREE`, `montant` des deux
  résultats ; `complet`, `manquantes`, `propositionDImpot?`) ; `PUT …/travaux-inventaire/{etape}` `{ statut, motif?,
  aucuneOperation?, ecritures? }` ; `POST …/travaux-inventaire/impot` `{ impotDu, base: IS | MFP, reference }` (201
  `{ ecriture }` : D 891 | 895 / C 441 du montant liquidé lu par l'écran sur `balance-service`, au brouillard OD). Lire :
  `comptabilite:dossier:consulter` ; le reste : `comptabilite:ecriture:saisir`. **Vue de l'écriture, ajouts** : `origine`
  += **`IMPOT`** ; bloc `impot { base, montant, reference, resultatAvantImpot }`. `PUT …/ecritures/{id}` : 409
  `IMPOT_NON_CORRIGEABLE`. **Clôture de l'exercice (970)** : 409 **`TRAVAUX_INVENTAIRE_INCOMPLETS`** (`details.etapes`)
  après `PERIODES_NON_CLOSES` et `REVUE_DES_PROVISIONS_MANQUANTE` (SN seul). Refus neufs : `REFERENTIEL_SANS_TRAVAUX`,
  `PREUVE_DE_L_ETAPE_ABSENTE`, `ECRITURE_NON_LIABLE` (422) ; `ETAPE_INCONNUE` (404) ; `ETAPE_CALCULEE`,
  `RESULTAT_AVANT_IMPOT_NON_ARRETE`, `IMPOT_DEJA_PROPOSE`, `IMPOT_DEJA_PASSE` (409). Donnée `travaux-d-inventaire@1`
  (SN) ; collection `travaux_d_inventaire` ; piste `TRAVAIL_D_INVENTAIRE_DECLARE`. Aucun droit neuf, aucun fait.
  Manifeste **0.18.0** (0.19.0 si 1173 de D fusionne avant). **A** : FE-161 (attendu 1 et 2) ; types à régénérer.
  **D** : `origine` a la valeur `IMPOT` ; une clôture SN exige désormais les travaux déclarés.
- **2026-12-02, STORY-1151 (lot 8, n° 14) — LIVRÉ** (comptabilité #39, `dev` `e366476` ; catalogue #118) : conforme à
  l'annonce, sauf : 422 `RISQUE_INVALIDE` (`details.raison`) de plus ; 409 `RISQUE_CLOS` aussi sur une version
  concurrente ; `existantNonVentile` sur les comptes de provision de la table ; la revue rend `revueId`. Manifeste
  0.17.0 recopié au catalogue et aux sources. **A** : types à régénérer (FE-161). **D** : `origine` a la valeur
  `PROVISION` ; `DemandeDeSaisie.origine` servie ; 1173 prend 0.18.0.
- **2026-12-02, STORY-1151 (lot 8, n° 14) — le registre des provisions pour risques et charges, annoncé AVANT le
  code** (fiche `stories/STORY-1151.md`, D-1151-1 → 13). **comptabilité**, routes neuves : sous `/api/v1/dossiers/{d}` :
  `GET` et `POST …/provisions`, `PUT …/provisions/{risqueId}` (`motif` exigé), `POST …/provisions/{risqueId}/fin`
  `{ cause: DISPARU | REALISE, date, motif, pieceId }` ; sous `…/exercices/{e}` : `GET …/provisions?au=` (le calcul par
  risque : état `PROVISION` | `PASSIF_EVENTUEL` | `CLOS`, comptes, besoin, existant, dotation, reprise ;
  `passifsEventuels`, `existantNonVentile`, `revue`, `aRevoir`, `propositionsEnCours`) et `POST …/provisions/revue`
  `{ au?, decisions: [{ risqueId, decision: MAINTENUE | AJUSTEE | REPRISE, montantEstime?, motif?, cause?, pieceId? }] }`
  (201 `{ revue, ecritures }` : zéro à deux écritures, dotation D 6911 | 6971 | 854 / C 19x, reprise D 19x / C 7911 |
  7971 | 864). Lire : `comptabilite:dossier:consulter` ; le reste : `comptabilite:ecriture:saisir`. **Vue de l'écriture,
  ajouts** : `origine` += **`PROVISION`** (énumération et filtre `origine` de `GET …/ecritures`) ; bloc `provision {
  nature: DOTATION | REPRISE, au, revue, risques: [{ risqueId, version, besoin, existant, montant }] }`. `PUT
  …/ecritures/{id}` : 409 `PROVISION_NON_CORRIGEABLE`. **Clôture de l'exercice (970)** : 409
  `REVUE_DES_PROVISIONS_MANQUANTE` (`details.risques`) quand un risque ouvert à la fin de l'exercice n'est pas revu.
  Refus neufs : `REFERENTIEL_SANS_PROVISIONS`, `REVUE_INCOMPLETE`, `RISQUE_HORS_REVUE`, `DECISION_INVALIDE` (422) ;
  `RISQUE_INTROUVABLE` (404) ; `RISQUE_CLOS`, `PROVISION_DEJA_PROPOSEE` (409). Donnée `provisions-pour-risques@1` (SN) ;
  collections `risques_et_charges`, `revues_des_provisions` (plan d'effacement) ; piste `PROVISIONS_REVUES`. Aucun droit
  neuf, aucun fait. **Interne (demande de D, STORY-1173)** : `DemandeDeSaisie.origine?` (`SAISIE` par défaut, `IMPORT`,
  `REGLE`, `RECURRENTE`, `MODELE`) écrite par `BrouillardService.saisir` dans sa transaction. **Fichiers communs
  (D-L8-1)** : le manifeste **0.17.0** (deux routes de lecture ; la mineure suivante si 1173 de D fusionne avant ;
  recopie au catalogue et aux sources), `instance/effacement/plan-d-effacement.ts` (deux collections) ;
  `app.module.ts`, `package.json`, migrations inchangés. Rebasée sur `origin/dev` juste avant la fusion. **A** : types à
  régénérer (FE-161). **D** : `origine` a la valeur `PROVISION` ; 1173 et 1151 touchent le manifeste et le plan
  d'effacement en même temps (celui qui fusionne en second se rebase et prend la mineure suivante).
- **2026-12-02, STORY-1150 (lot 8, n° 13) — LIVRÉ** (comptabilité #38, `dev` `000cea5` ; catalogue #117) : conforme à
  l'annonce, sauf : les deux lectures exigent `comptabilite:dossier:consulter` ; le barème et la procédure sont tracés
  par leurs versions en ajout seul, pas à la piste ; `DEVISE_A_PRECISER` (409) possible. Manifeste 0.16.0 recopié au
  catalogue et aux sources. **A** : types à régénérer (FE-161). **D** : `origine` a la valeur `DEPRECIATION`.
- **2026-12-02, STORY-1150 (lot 8, n° 13) — la dépréciation des créances clients par ancienneté, annoncé AVANT le
  code** (fiche `stories/STORY-1150.md`, D-1150-1 → 13). **comptabilité**, routes neuves : `GET` et `PUT
  /api/v1/cabinet/depreciations/bareme` (`PUT` : `periode:cloturer`, l'associé ; `{ tranches: [{ retardMax,
  tauxPointsDeBase }] }`) ; `PUT /api/v1/dossiers/{d}/depreciations/procedures/{tiersId}` `{ tauxPointsDeBase | null,
  motif, pieceId? }` (`ecriture:saisir`) ; sous `/api/v1/dossiers/{d}/exercices/{e}` : `GET …/depreciations/creances?au=`
  (le calcul par client : tranches TTC et HT, besoin, existant, dotation, reprise, à reclasser, alertes,
  `existantNonVentile`, `propositionsEnCours`), `POST …/depreciations/creances/proposition` `{ au? }` (201 `{ ecritures
  }`, une à trois : dotation D 6594 / C 4912, reprise D 4912 / C 7594, reclassement D 4162 / C 411x par ligne),
  `POST …/depreciations/creances/{tiersId}/irrecouvrable` `{ motif, pieceId, tvaRegularisee?, date? }` (D 6511, D 443x
  si déclarée, C les lignes ouvertes, reprise de l'existant). **Vue de l'écriture, ajouts** : `origine` +=
  **`DEPRECIATION`** (énumération et filtre `origine` de `GET …/ecritures`) ; bloc `depreciation { nature, au, bareme:
  { version, statut }, clients: [{ tiersId, ht, besoin, existant, montant }], lignes?, motif?, tvaRegularisee? }`.
  `PUT …/ecritures/{id}` : 409 `DEPRECIATION_NON_CORRIGEABLE`. Refus neufs : `REFERENTIEL_SANS_DEPRECIATIONS`,
  `DEPRECIATION_SANS_OBJET`, `CREANCE_SOLDEE`, `BAREME_INVALIDE` (422) ; `DEPRECIATION_DEJA_PROPOSEE` (409). Donnée
  `depreciations-des-creances@1` (SN) ; collections `baremes_de_depreciation`, `procedures_de_clients` (plan
  d'effacement). Aucun droit neuf, aucun fait. Manifeste 0.16.0. **A** : types à régénérer (FE-161). **D** : `origine`
  a la valeur `DEPRECIATION` ; la TVA d'une créance perdue reste une déclaration du comptable tant que le paquet fiscal
  n'en écrit pas les conditions (écart 7 de FE-161).
- **2026-12-02, STORY-1149 (lot 8, n° 12) — LIVRÉ** (comptabilité #37, `dev` `4c97605` ; catalogue #115) : conforme à
  l'annonce, sauf : les refus de l'exercice suivant gardent leur statut de 970 (**409**) ; `devise?` ajouté à la
  demande ; `FACTURES_RECUES_MULTIPLES` porte `details { nombre, ecritures, numeros }` (détails plats). Manifeste
  0.15.0 recopié au catalogue et aux sources. **A** : types à régénérer (FE-160). **D** : `origine` a la valeur
  `REGULARISATION`.
- **2026-12-02, STORY-1149 (lot 8, n° 12) — les régularisations de fin de période, et leur contrepassation, annoncé
  AVANT le code** (fiche `stories/STORY-1149.md`, D-1149-1 → 16). **comptabilité**, routes neuves sous
  `/api/v1/dossiers/{d}/exercices/{e}` : `POST …/regularisations` `{ nature, periode, compte, libelle, montantHt,
  montantTva?, service?: { du, au }, tiersId?, pieceId? }` (`ecriture:saisir`, 201 la vue de l'écriture) ;
  `GET …/regularisations?periode=` (`dossier:consulter`, `{ regularisations: [{ ecriture, contrepassation,
  rapprochement? }] }`) ; `POST …/regularisations/{ecritureId}/rapprochement` `{ ecritureId? }` (`lettrage:realiser`).
  Natures `FACTURE_NON_PARVENUE`, `FACTURE_A_ETABLIR`, `CHARGE_CONSTATEE_D_AVANCE`, `PRODUIT_CONSTATE_D_AVANCE`.
  **Vue de l'écriture, ajouts** : `origine` += **`REGULARISATION`** (énumération `OrigineDEcriture` et filtre
  `origine` de `GET …/ecritures`) ; bloc `regularisation { nature, periode, compte, montantHt, montantTva?, service?,
  calcul?: { joursDeService, joursReportes, premierJourReporte, montant }, contrepassation: { date, exerciceId },
  tiersId? }`. **`POST …/ecritures/{id}/validation`** d'une régularisation crée dans sa transaction la contrepassation
  **au brouillard** du premier jour de la période suivante (`contrePasse`, `origine: REGULARISATION`, piste
  `CONTREPASSATION_PROPOSEE`), dans l'exercice suivant au dernier mois (refus de 970 repris s'il n'est pas ouvert au
  journal). `PUT …/ecritures/{id}` : 409 `REGULARISATION_NON_CORRIGEABLE`. Refus neufs : `COMPTE_ATTENTE_INTERDIT`,
  `COMPTE_HORS_NATURE`, `PERIODE_DE_SERVICE_REQUISE`, `_INVALIDE`, `_SANS_OBJET`, `TVA_SANS_OBJET`,
  `REGULARISATION_SANS_OBJET`, `REFERENTIEL_SANS_REGULARISATIONS`, `JOURNAL_DES_OPERATIONS_DIVERSES_ABSENT`,
  `TIERS_D_UNE_AUTRE_CATEGORIE` ; rapprochement : `REGULARISATION_INTROUVABLE`, `RAPPROCHEMENT_SANS_OBJET`,
  `FOURNISSEUR_REQUIS`, `FACTURE_RECUE_INTROUVABLE`, `FACTURE_RECUE_DISCORDANTE`, `REGULARISATION_NON_VALIDEE`,
  `CONTREPASSATION_NON_VALIDEE`, `FACTURES_RECUES_MULTIPLES`, `REGULARISATION_DEJA_RAPPROCHEE`,
  `FACTURE_DEJA_RAPPROCHEE`. Donnée `regularisations@1` ; collection `rapprochements_de_regularisation` (plan
  d'effacement). Aucun droit neuf, aucun fait. **A** : types à régénérer (FE-160). **D** : `origine` a une valeur de
  plus (l'import et les actions en masse la lisent). **Fichiers communs (D-L8-1)** : le manifeste **0.15.0** (une route
  de lecture ; recopie au catalogue et aux sources) ; `app.module.ts`, `package.json`, migrations inchangés. Rebasée sur
  `origin/dev` juste avant la fusion.
- **2026-12-02, STORY-1158 (lot 8, n° 11) — LIVRÉ** (comptabilité #36, `dev` `4052d8c` ; catalogue #114) : conforme à
  l'annonce, sauf : `PERIODE_NON_CLOSE` (409) et `FICHIER_TROP_VOLUMINEUX` (422) existaient déjà (repris, pas neufs).
  Manifeste 0.14.0 recopié au catalogue. **A** : types à régénérer (FE-163). **D** : `src/fichier-des-ecritures/format.ts`
  et `FichiersDesEcrituresService.parEmpreinte` sur `dev`.
- **2026-12-01, STORY-1158 (lot 8, n° 11) — le fichier des écritures, et la preuve qu'il est entier, annoncé AVANT le
  code** (fiche `stories/STORY-1158.md`, D-1158-1 → 13). **comptabilité**, routes neuves sous `/api/v1/dossiers/{d}` :
  `POST …/exercices/{e}/fichiers-des-ecritures` `{ format: CSV | XLSX, periode?: AAAA-MM }` (droit **neuf**
  `comptabilite:ecritures:exporter`, 201) ; `GET …/exercices/{e}/fichiers-des-ecritures[/{id}]` et `…/{id}/preuve`
  (`text/plain`) (`piste:consulter`) ; `GET …/{id}/contenu` (le fichier à l'octet, `ecritures:exporter`) ;
  `GET …/fichiers-des-ecritures/format` (`dossier:consulter`). Vue : `format`, `formatDuFichier { nom, version }`,
  `perimetre` (`EXERCICE` | `MOIS_CLOS` | `PERIODE`), `periode?`, `du`, `au`, `exerciceClos`, `ecritures`, `lignes`,
  `totalDebit`, `totalCredit`, `devises`, `sha256`, `taille`, `nom`, `tete`, `entree`, `exportePar`, `exporteLe`.
  Refus neufs : 409 `AUCUNE_PERIODE_CLOSE`, `PERIODE_NON_CLOSE` ; 422 `FICHIER_TROP_VOLUMINEUX` ; 404
  `FICHIER_DES_ECRITURES_INTROUVABLE`. **`GET …/piste/verification`, ajouts seulement** : `ecritures`,
  `rupture.derniereDateConnue?`, `rupture.ecriture?`, motifs `ECRITURE_ABSENTE`, `ECRITURE_ALTEREE`,
  `ECRITURE_HORS_PISTE`. **Format `prospera-fichier-des-ecritures` 1.0.0** (CSV UTF-8 avec BOM, `;`, CRLF, RFC 4180,
  17 colonnes `journal;numero;date;piece;ligne;compte;auxiliaire;tiers;libelle;libelle_ecriture;debit;credit;devise;lettrage;validee_le;validee_par;origine`),
  lu par l'import de **D** (1173) avec le lecteur du module (`src/fichier-des-ecritures/format.ts`). Acte de piste
  `FICHIER_DES_ECRITURES_EXPORTE`, admis aussi sur une chaîne scellée. Collection `fichiers_des_ecritures` (ajout
  seul). Aucun fait. **A** : types à régénérer (FE-163). **Fichiers communs (D-L8-1)** : `app.module.ts` (module
  `fichier-des-ecritures`), le manifeste **0.14.0** (le droit, cinq routes de lecture ; recopie au catalogue et aux
  sources) ; `package.json` inchangé, aucune migration. Rebasée sur `origin/dev` juste avant la fusion.
- **2026-12-01, STORY-1156 (lot 8, n° 10) — LIVRÉ** (balance #185, `dev` `95ce641`) : conforme à l'annonce ; sans
  aucun solde déclaré, `controleSolde` est rendu sans second avertissement (D-1156-7) ; `lues` compte les lignes après
  éclatement. **A** : types à régénérer (FE-162).
- **2026-12-01, STORY-1156 (lot 8, n° 10) — les relevés de mobile money, profil déclaré par le cabinet (moitié sans
  opérateur, D-L8-12), annoncé AVANT le code** (fiche `stories/STORY-1156.md`, D-1156-1 → 10). **balance**, OpenAPI
  vivant, ajouts seulement, **aucune route neuve** : profils d'import (`POST|PATCH …/dossiers/{d}/imports/profils`)
  `formatDate?` (`JJ/MM/AAAA` | `MM/JJ/AAAA` | `AAAA-MM-JJ`), `separateurDecimal?` (`VIRGULE` | `POINT` | `AUCUN`),
  colonnes `frais?` et `commissions?` (cible `RELEVE` seulement : 400 `FORMAT_HORS_CIBLE`) ; import d'un relevé
  (`POST …/tresorerie/{compteId}/releves`) : `profilImportId` **facultatif** (le profil retenu du compte ; aucun : 400
  `PROFIL_RELEVE_A_DECLARER`), `soldeOuverture?`, `soldeCloture?` (unités mineures), réponse `profilImportId`,
  `controleSolde` (objet ou `null`), `nature` des lignes de l'aperçu ; lignes du relevé `nature` (`OPERATION` |
  `FRAIS` | `COMMISSION`) ; lots `controleSolde?` ; vue du compte de trésorerie `profilReleveId` ; rapprochement : `regle`
  gagne `REFERENCE` (par référence d'abord). Aucun droit, aucun fait, aucune migration, aucune collection ; manifeste
  `balance` inchangé. **A** : types à régénérer (FE-162 ; le suspens est `GET …/rapprochement/ecarts?compteId=`).
  **Fichiers communs (D-L8-1)** : contrat OpenAPI seulement ; rebasée sur `origin/dev` juste avant la fusion.
- **2026-12-01, STORY-1155 (lot 8, n° 9) — LIVRÉ** (comptabilité #34, `dev` `bc1214b` ; catalogue #112) : conforme à
  l'annonce ; la section `monnaieElectronique` est dans la table SN seule, lue pour toute la famille SYSCOHADA
  (D-1155-11) ; manifeste 0.13.0 recopié au catalogue. **A** : types à régénérer (FE-162).
- **2026-12-01, STORY-1155 (lot 8, n° 9) — le mobile money a son journal et ses comptes, par portefeuille, annoncé
  AVANT le code** (fiche `stories/STORY-1155.md`, D-1155-1 → 12). **comptabilité**, routes neuves : `GET
  /api/v1/dossiers/{d}/portefeuilles` (`dossier:consulter`) ; `POST …/dossiers/{d}/exercices/{e}/portefeuilles`
  `{ operateur: MIXX_BY_YAS | MOOV_MONEY | AUTRE, operateurDeclare?, numeroMarchand, titulaire: ENTREPRISE,
  nomDuTitulaire }` (`ecriture:saisir`, 201 : compte du dossier `5520<rang>`, journal du dossier `MM<rang>` de type
  `MONNAIE_ELECTRONIQUE`) ; `POST …/exercices/{e}/portefeuilles/{id}/fermeture` `{ motif }` (`periode:cloturer`, solde
  nul exigé). Refus neufs : 422 `TITULAIRE_NON_ENTREPRISE`, `NUMERO_MARCHAND_INVALIDE`, `OPERATEUR_A_DECLARER` ; 409
  `MONNAIE_ELECTRONIQUE_NON_DECLAREE`, `PORTEFEUILLE_DEJA_OUVERT`, `PORTEFEUILLES_EPUISES`, `PORTEFEUILLE_FERME`,
  `PORTEFEUILLE_NON_SOLDE`, `ELEMENT_D_UN_PORTEFEUILLE` (routes du plan propre sur le compte ou le journal d'un
  portefeuille) ; 404 `PORTEFEUILLE_INTROUVABLE`. **`plans-de-journaux@1`** : nature `MONNAIE_ELECTRONIQUE` ajoutée
  (facultative en partie double, interdite en trésorerie), **SN version 2** = version 1 + journal `MM` ; les exercices
  ouverts gardent leur version 1. **Plan du dossier** : un journal du dossier peut être de type `MONNAIE_ELECTRONIQUE`
  (créé par un portefeuille seulement). **`imputation-des-flux@1` SN version 4** : `MOBILE_MONEY` au journal
  `MONNAIE_ELECTRONIQUE` (banque dans un exercice en version 1) et au portefeuille quand le dossier en a un seul ouvert
  (plusieurs : ligne à choisir `PORTEFEUILLE_A_CHOISIR`) ; section `monnaieElectronique { racine 552, frais 6317,
  commissions 7072, virementsInternes 585 }`. Aucun droit neuf, aucun fait. **A** : types à régénérer (FE-162 ; la vue
  du plan du dossier montre le type `MONNAIE_ELECTRONIQUE` et le journal `MM`). **Fichiers communs de la comptabilité
  (D-L8-1, « ⚠ Communs »)** : `app.module.ts` (module `portefeuilles`), le manifeste **0.13.0** (route de lecture ;
  recopie au catalogue et aux sources) ; aucune migration, `package.json` inchangé. Rebasée sur `origin/dev` juste avant
  la fusion. À part, même dépôt : **#33** stabilise le socle `cloture` (bornes des doublures à 3 s, test seul).
- **2026-12-01, STORY-1154 (lot 8, n° 8) — LIVRÉ** (comptabilité #31, `dev` `f1df6dd` ; catalogue #110) : conforme à
  l'annonce ; pièce justificative de l'écriture d'écart `ARRETE-<arrêté>` (D-1154-8) ; manifeste 0.12.0 recopié au catalogue.
- **2026-12-01, STORY-1154 (lot 8, n° 8) — l'arrêté de caisse, avec billetage et procès-verbal, annoncé AVANT le
  code** (fiche `stories/STORY-1154.md`, D-1154-1 → 13). **comptabilité**, routes neuves sous `/api/v1/dossiers/{d}` :
  `GET …/exercices/{e}/tresorerie/comptes/{compte}/solde?date=` (la route de solde de FE-162, D-1153-10) ;
  `GET …/caisse/coupures` ; `GET|PUT …/parametres/caisse` (plafonds, `periode:cloturer`) ; `POST
  …/exercices/{e}/caisses/{compte}/arretes` `{ date, total?, billetage? }` ; `GET …/exercices/{e}/arretes[/{id}]` ;
  `POST …/arretes/{id}/signatures` `{ role: CAISSIER | CONTROLEUR }` ; `GET …/arretes/{id}/proces-verbal` (PDF figé,
  `X-Empreinte-Sha256`) ; `POST …/arretes/{id}/decision` `{ compte, motif }` ; `POST …/arretes/{id}/rangement`. Refus
  neufs : 422 `PV_MEME_SIGNATAIRE`, `COMPTE_HORS_CAISSE`, `COMPTE_HORS_TRESORERIE`, `BILLETAGE_INCOHERENT`,
  `COUPURE_INCONNUE`, `COMPTAGE_ABSENT`, `CONTREPARTIE_INTERDITE`, `ARRETE_SANS_ECART` ; 409 `ARRETE_FIGE`,
  `SIGNATURE_DEJA_DONNEE`, `SIGNATURE_DU_CAISSIER_D_ABORD`, `PROCES_VERBAL_NON_FIGE`, `ECART_DEJA_DECIDE`,
  `SOLDE_THEORIQUE_CHANGE`, `ARRETE_NON_DECLARE` ; 404 `ARRETE_INTROUVABLE`. `controles-de-cloture@1` en **1.1.0** :
  trois contrôles à expliquer neufs (`ECART_DE_CAISSE_NON_DECIDE`, `PLAFOND_D_ENCAISSE_DEPASSE`,
  `DEPENSE_EN_ESPECES_AU_DELA_DU_PLAFOND`). Aucun droit neuf, aucun fait. **A** : types à régénérer (FE-162, FE-160).
  **Fichiers communs de la comptabilité (D-L8-1, « ⚠ Communs »)** : `app.module.ts` (module `caisse`), le manifeste
  **0.12.0** (routes de lecture ; recopie au catalogue et aux sources), `docker-compose.yml` (variable facultative
  `DOCUMENT_SERVICE_JETON_DE_SERVICE`) ; aucune migration, `package.json` inchangé. Rebasée sur `origin/dev` juste
  avant la fusion.
- **2026-12-01, STORY-1153 (lot 8, n° 7) — LIVRÉ** (comptabilité #30, `dev` `14707af`) : conforme à l'annonce ; 422
  `TRESORERIE_CREDITRICE` sur la validation et la contre-passation, `details { compte, date, solde, manque,
  aNouveauxPasses }` ; manifeste inchangé (0.11.0).
- **2026-12-01, STORY-1153 (lot 8, n° 7) — un compte de caisse ou de monnaie électronique ne devient jamais créditeur,
  annoncé AVANT le code** (fiche `stories/STORY-1153.md`, D-1153-1 → 12). **comptabilité** : un refus neuf, 422
  **`TRESORERIE_CREDITRICE`**, sur deux routes existantes, `POST …/ecritures/{id}/validation` et `POST
  …/ecritures/{id}/contre-passation` ; `details { compte, date, solde, manque, aNouveauxPasses }` (`solde` négatif : le
  solde qu'aurait le compte en fin de journée à `date`, la première date, à partir de celle de l'écriture, où il serait
  créditeur). Comptes visés : la règle `JAMAIS_CREDITEUR` de `controles-de-cloture@1` (SN, SMT : 57, 55 ; CIMA,
  SFD-BCEAO : aucun). Aucune route neuve, aucun droit, aucun fait ; manifeste inchangé (0.11.0). **A** : types
  régénérés depuis l'OpenAPI vivant (FE-162, AC-4 : la phrase se construit des `details`, aucun code à l'écran).

- **2026-12-01, STORY-1146 (lot 8, n° 6) — LIVRÉ** (balance #182, `dev` `5a91c89` ; comptabilité #29, `dev` `429136f` ;
  catalogue #107, `dev` `299e4ba`) : conforme à l'annonce ; ajouts : le résultat du contrôle porte `registre[]` (détail
  par compte) ; une classe sans 81x/82x à la table ⇒ ligne `IMPUTATION_A_CHOISIR` (`CLASSE_SANS_COMPTE`) ;
  `controles-de-cloture@1` reste 1.0.0 (JSON inchangé). `copies.json` : seuls `balance` et `comptabilite` changent.
- **2026-12-01, ordre « g » du lot 8 — LIVRÉ** (comptabilité #28, `dev` `a59e0ba`) : conforme à l'annonce.

- **2026-12-01, STORY-1146 (lot 8, n° 6) — les dotations et les cessions d'immobilisations proposent leurs écritures
  d'inventaire, annoncé AVANT la fusion du code** (fiche `stories/STORY-1146.md`, D-1146-1 → 11). **balance-service** :
  fait neuf `immobilisations.inventaire.publie@1` (clé `dossierId`), émis à chaque publication des dotations dans la
  transaction du tableau : par catégorie (compte, `compteAmortissement`, `compteDotation`) la dotation de l'exercice
  (biens sortis exclus), les soldes de clôture au registre et le plan qui justifie (`immobilisationIds`, empreinte) ;
  chaque sortie (dotation complémentaire, cumul, valeur nette, prix HT). Schéma
  `docs/schemas/immobilisations.inventaire.publie.v1.schema.json` (modèle fermé) ; manifeste `balance` 1.3.0
  (`publie` +1). `immobilisations.tableau.publie` inchangé (bilan : rien à faire). **comptabilité** : le fait consommé
  (groupe `comptabilite-flux-d-immobilisations`) ; écritures `FLUX` au journal OD : dotations à la fin d'exercice
  (l'écart seulement), trois écritures par cession à la date de sortie (81x/82x par la classe du bien, 485) ; filtre
  `fait` += `DOTATIONS_D_INVENTAIRE`, `CESSION_DOTATION`, `CESSION_SORTIE`, `CESSION_PRIX` ; table
  `imputation-des-flux@1` SN version 3 ; contrôle `IMMOBILISATIONS_ECART_REGISTRE` jugé au mois de clôture de
  l'exercice ; manifeste `comptabilite` 0.11.0 (`consomme` +1). Aucun droit, aucune route neuve. **A** (FE-159) : les
  quatre types de fait s'affichent comme les autres ; régénérez vos types.

- **2026-12-01, ordre « g » du lot 8 (suite de STORY-1097 ; demande de D, STORY-1175) — annoncé AVANT la fusion**
  (comptabilité #28 ; fiche `stories/STORY-1097.md`, « Suite du lot 8 », D-1097-15 → 19). **Route neuve**
  `POST /api/v1/dossiers/{d}/exercices/{e}/factures/lots/pieces-du-dossier` (droit `comptabilite:ecriture:saisir`, JSON
  `{ sens, avoir?, devise?, pieceIds[1..50] }`) ⇒ 201 la vue du lot : des pièces **déjà au dossier** chez
  `document-service` (lues par `?pieceId=`, jeton du membre) entrent dans un lot sans être redéposées ; un inconnu ⇒ 422
  `PIECE_JUSTIFICATIVE_INCONNUE` (`details.pieceIds`). La vue de la pièce gagne `provenance` (`LOT` | `DOSSIER`, ajout).
  Aucun manifeste, aucun fait, aucune migration ; le BFF ne relaie pas ces routes. **A** : vos types se régénèrent de
  l'OpenAPI (un champ et une route de plus, rien d'enlevé).

- **2026-12-01, STORY-1144 (lot 8, n° 5) — LIVRÉ** (paiement #128, `dev` `8d63568` ; comptabilité #27, `dev` `0a541df` ;
  catalogue #104, `dev` `3a4d054`) : conforme à l'annonce, deux écarts : la route des mois mouvementés rend `compte`
  (et non `numero`), la forme du port de C ; `paiement.encaissement.annule` garde son nom au manifeste. `copies.json` du
  catalogue : seuls `comptabilite` 0.10.0 et `paiement` 1.4.0 changent (D-L8-1).

- **2026-12-01, STORY-1144 (lot 8, n° 5) — l'encaissement affecté propose son écriture de trésorerie, annoncé AVANT
  la fusion du code** (fiche `stories/STORY-1144.md`, D-1144-1 → 11). **paiement** : `paiement.encaissement.affecte@1`
  (topic inchangé, aucun consommateur jusqu'ici) est publié une fois par encaissement devenu certain sur une créance
  (`NOTIFICATION`, `VALIDATION`, `MANUELLE`) et porte le canal (`moyen`, `fournisseur`, `methode`), les quatre montants,
  `supportesPar`, `sourceFrais`, `survenuLe`, `affecteLe` ; les cinq champs d'aujourd'hui restent ; schémas neufs
  `paiement.encaissement.affecte.json` et `paiement.encaissement.annule.json` (ce dernier décrit le fait publié, aucun
  code changé) ; manifeste `paiement` 1.4.0 (`publie` : `paiement.encaissement.affecte@1`). **comptabilité** : les deux faits
  consommés (groupe `comptabilite-flux-de-paiement`), écriture `FLUX` au brouillard (trésorerie du canal, frais 63x,
  client de la facture avec sa référence), contre-passation proposée d'un encaissement annulé validé ; filtre `fait` +=
  `ENCAISSEMENT_AFFECTE`, `ENCAISSEMENT_ANNULE` ; table `imputation-des-flux@1` 1.1.0 ; le lettrage par référence
  propose aussi un lettrage **partiel** ; route neuve `GET /api/v1/dossiers/{dossierId}/comptes-de-banque/mois-mouvementes`
  (demande de C, D-1105-11) ; manifeste `comptabilite` 0.10.0. **Fichiers communs (D-L8-1)** : manifestes, contrat
  OpenAPI ; aucune migration, aucune collection neuve, aucun droit neuf. A régénère ses types ; recopie au catalogue dans
  la story.

- **2026-12-01, STORY-1143 (lot 8, n° 4) — LIVRÉ** (comptabilité #26, `dev` `7278bd2` ; catalogue #101, `dev` `f9de883`) :
  conforme à l'annonce ci-dessous ; seul écart : `details` de `IMPUTATION_A_CHOISIR` à plat (`nombre`, `lignes`,
  `motifs`). `copies.json` du catalogue : seul `comptabilite` 0.9.0 change (D-L8-1).

- **2026-12-01, STORY-1143 (lot 8, n° 4) — la facture émise et l'avoir proposent leur écriture de vente, annoncé AVANT
  la fusion du code** (fiche `stories/STORY-1143.md`, D-1143-1 → 15). **Fichiers communs de la comptabilité (D-L8-1,
  « ⚠ Communs »)** : `app.module.ts` (module `flux` neuf), le manifeste (0.9.0, source ici), le plan d'effacement C13
  (collection `faits_de_flux`) ; un index neuf sur `ecritures` et `tiers` ; aucune migration ; rien dans
  `import-ecritures` ni `automatisation`. **→ A** (FE-159, FE-166 → 172) : types à régénérer ; **→ D** (1189) : ce que
  la facture doit porter (« Demandes »).
  - **Faits consommés** (copies à l'octet dans `contrat/consommes/`, patron de 1136) : `facturation.facture.emise@1`,
    `facturation.avoir.emis@1`, groupe `comptabilite-flux-de-ventes`. **Le dossier vient du fait** : `dossierId`
    (facultatif, que D pose dans 1189 pour une organisation rattachée par le cabinet) ; un fait sans lui est gardé
    `EN_ATTENTE` `DOSSIER_NON_RATTACHE`. Lus s'ils sont là : `client { nom, nif }`, `lignes[]` et `tva[]` sur la facture,
    `nature` sur chaque ligne.
  - **L'écriture** (ajouts) : `origine` (`SAISIE`, `FLUX`, et pour D `IMPORT`, `REGLE`, `RECURRENTE`, `MODELE`),
    `fait { type: FACTURE_EMISE | AVOIR_EMIS, id, reference, organisationId, eventId, facture? }`, `complete` ; une
    ligne à compléter porte `aChoisir { code: IMPUTATION_A_CHOISIR, motif, nature?, compteAttendu? }` **et n'a pas de
    `compte`** (seul changement de forme d'un champ existant). Pièce interne `VENTES-FACTURE-<id>` / `VENTES-AVOIR-<id>`,
    `saisiePar` `flux:facturation`.
  - **`GET …/ecritures`** : filtres `origine` (liste), `fait`, `statut`. **Routes neuves** :
    `POST …/ecritures/{id}/imputation { ligne, compte }` (`comptabilite:ecriture:saisir`) ; `GET /dossiers/{d}/flux`
    (`comptabilite:dossier:consulter`, lecture seule) ; `POST …/exercices/{e}/flux/reprise { reporter? }`
    (`comptabilite:ecriture:saisir`). La validation refuse **422 `IMPUTATION_A_CHOISIR`**. Aucun droit neuf, aucun
    fait publié neuf.
  - **Manifeste `comptabilite` 0.9.0** : `consomme` += les deux faits ; `routesLectureSeule` += `GET …/flux`.

- **2026-12-01, STORY-1148 (lot 8, n° 3) — LIVRÉ** (comptabilité #25, `dev` `8f37b1d` ; catalogue #98, `dev` `cd84af9`) :
  conforme à l'annonce ci-dessous ; `copies.json` du catalogue : seul `comptabilite` 0.8.0 change (D-L8-1).

- **2026-12-01, STORY-1148 (lot 8, n° 3) — les contrôles avant de clore un mois, annoncé AVANT la fusion du code**
  (fiche `stories/STORY-1148.md`, D-1148-1 → 14). **Fichiers communs de la comptabilité (D-L8-1, « ⚠ Communs »)** : le
  manifeste (0.8.0, source ici), le plan d'effacement C13 (deux collections) ; aucune migration, aucun schéma de fait,
  `app.module.ts` inchangé (tout est dans `PeriodesModule`) ; rien dans `import-ecritures` ni `automatisation`. **→ A**
  (FE-160) : les contrôles, la levée et le réglage de la tolérance ; **→ D** : information (`ControlesService` exporté).
  - **Manifeste `comptabilite` 0.8.0** (ajout) : `GET …/periodes/{periode}/controles` en lecture seule. Aucun droit neuf
    (lever : `comptabilite:ecriture:valider` ; régler : `comptabilite:periode:cloturer`), aucun fait neuf.
  - **Routes** : `GET /dossiers/{d}/exercices/{e}/periodes/{AAAA-MM}/controles` (200, rien d'écrit) ;
    `POST …/periodes/{AAAA-MM}/controles/{code}/levee` `{ motif }` (201) ;
    `PUT /dossiers/{d}/controles-de-cloture/reglages` `{ toleranceTvaPointsDeBase }` (200). Forme : la fiche.
  - **Clôture d'un mois** (`POST …/cloture`, 1147) : après `BROUILLARDS_A_VALIDER`, **409 `CONTROLES_BLOQUANTS`** puis
    **409 `POINTS_A_EXPLIQUER`** (`details { periode, codes }`). Refus de la levée : `CONTROLE_INCONNU` (404),
    `CONTROLE_BLOQUANT`, `RIEN_A_EXPLIQUER`, `PERIODE_DEJA_CLOSE` (409).
  - **Codes** (donnée `controles-de-cloture@1` 1.0.0) : `BROUILLARD_DU_MOIS`, `CAISSE_CREDITRICE`,
    `VIREMENTS_INTERNES_NON_SOLDES` (bloquants) ; `COMPTE_D_ATTENTE_NON_SOLDE`, `DETTES_SOCIALES_NON_PAYEES`,
    `CLIENT_CREDITEUR`, `FOURNISSEUR_DEBITEUR`, `BANQUE_NON_RAPPROCHEE`, `IMMOBILISATIONS_ECART_REGISTRE` (non évalué
    avant 1146), `TVA_INCOHERENTE` (à expliquer).

- **2026-12-01, ordre « e » du lot 8 — LIVRÉ** (`prospera-recette` #39, `dev` `3dd6b39`) : conforme à l'annonce
  ci-dessous, sans écart.

- **2026-12-01, ordre « e » du lot 8 (suite de STORY-917) — annoncé AVANT la fusion** (demandes de A, FE-166 écart 3, et
  de D, STORY-1171 ; fiche `stories/STORY-917.md`, « Suite du lot 8 », D-917-9 → 12) :
  - **Fichier partagé de `prospera-recette` (D-L8-1, « ⚠ Communs » ; le parcours `espace-client` de 1180 est à D)** :
    `docker-compose.recette.yml` donne `SECOND_FACTEUR_CLE` à `auth-service` (`${RECETTE_SECOND_FACTEUR_CLE:-}`) et à
    `auth-essai` (`${RECETTE_SECOND_FACTEUR_CLE_ESSAI:-}`) ; le paquet (`src/second-facteur.ts`, `compose.ts`) tire
    chaque clé une fois dans `.recette/` et la passe à chaque `docker compose`. Vide (compose à la main) : 503
    `SECOND_FACTEUR_NON_CONFIGURE`. Aucune clé dans le dépôt (D-1126-2). PR `prospera-recette` (branche
    `MNV-917-second-facteur`). **→ D** : la recette de 1180, lancée par le paquet, a ses clés ; rien à poser.
  - **BFF `admin-panel` : aucun contrat ne change** (D-917-9) : il n'a aucune route qui ouvre une session ; les
    connexions passent par les Route Handlers Next des fronts de A (« → A », ci-dessous).

- **2026-12-01, ordre « c » du lot 8 — LIVRÉ** (catalogue #96, `dev` `19b9763`) : conforme à l'annonce ci-dessous,
  sans écart. C7 est amendé dans `CONTRAT-DE-MODULE-2026-11-09.md`, et `declarations` 1.1.0 est au catalogue.

- **2026-12-01, ordre « c » du lot 8 (neuvième suite de STORY-979) — annoncé AVANT la fusion** (demande de C du 01/12,
  voie b ; fiche `stories/STORY-979.md`, « Neuvième suite », D-979-51 → 54) :
  - **C7 du contrat de module, amendé** (`CONTRAT-DE-MODULE-2026-11-09.md`) : le catalogue accepte à la publication un
    droit dont le préfixe est rattaché au module par la table fermée `MODULES_DU_PREFIXE`, la même que celle de
    `droitsEffectifs`, à l'identique d'auth : `fiscalite` → `declarations`, `fiscalite`. **Tout autre préfixe étranger
    reste refusé** (`MANIFESTE_INVALIDE`, « droit « … » hors du module (C7) », même code, même texte, même ordre).
    Catalogue PR **#96** (branche `MNV-979-c7-declarations`).
  - **Contrat du manifeste** (`contrat/manifeste-module.schema.json` du catalogue et sa copie embarquée) : seule la
    description de `droits` change ; forme et `$id` (`manifeste-module@1`) inchangés.
  - **Copie de référentiel du catalogue (D-L8-1, « ⚠ Communs »)** : `copies.json` passe **`declarations` en 1.1.0**
    (droits `fiscalite:declaration:preparer | valider | deposer | regler` ; `publie` + `fiscal.obligation.alerte-echeance`,
    `fiscal.depot.piece-archivee`) depuis `prospera-stories@8515feb` ; seule `declarations` change ; `divergences.json`
    revient à `{}`. Au prochain démarrage, le catalogue publie `catalogue.manifeste.publie` pour `declarations@1.1.0`.
    L'état publié rend à un administrateur les `fiscalite:*` sous `declarations`. **→ C** : rien à changer chez vous.
    **→ A** : information, aucun type ne change. **→ D** : information.

- **2026-12-01, ordre « b » du lot 8 — LIVRÉ** (BFF #48, `dev` `6ef27c6` ; catalogue #95, `dev` `6d2c585`) : conforme à
  l'annonce ci-dessous, sans écart. **→ A (AP-51)** : types à régénérer depuis l'OpenAPI vivant du BFF.

- **2026-12-01, ordre « b » du lot 8 (suite de STORY-1125 ; huitième suite de STORY-979) — annoncé AVANT la fusion**
  (demandes de D du 01/12, journal de D, « Demandes ») :
  - **OpenAPI du BFF (`admin-panel`, PR #48, branche `MNV-1125-ap51-suite`), ajouts seuls** : `TotalDArchivageDto` et
    `MoisDArchivageDto` gagnent **`bordereauxScelles`** (entier ≥ 0, **requis**, après `pagesVersees`, comme la GED) ;
    `ArchivageDUnCabinetDto` (chaque cabinet de `GET /api/v1/admin/archivage`) et `ArchivageDuCabinetDto` (`GET
    /api/v1/admin/orgs/{orgId}/archivage`) gagnent **`nom`** (1 à 200 caractères) et **`pays`** (`^[A-Z]{2}$`),
    **facultatifs**, après `organisationId` : le nom et le pays du cabinet lui-même (l'organisation cliente de Money
    Vibes), jamais ceux d'un client (D-1125-9). `posePar` : forme inchangée, description précisée (identifiant de
    l'utilisateur). Routes, permissions et refus inchangés. Hors forme : `bordereauxScelles` ⇒ `503` comme tout compteur
    (D-1125-17) ; `nom` / `pays` ⇒ absents, jamais `503` (D-1125-18). **→ A (AP-51)** : régénérez vos types depuis
    l'OpenAPI vivant après la fusion ; tant que la GED ne connaît pas l'identité d'un cabinet, gardez la jointure avec
    l'annuaire.
  - **Copie de référentiel du catalogue (D-L8-1, « ⚠ Communs »)** : `copies.json` (PR #95, branche
    `MNV-979-manifeste-notification`) — **`notification` 1.1.0** (seul `consomme` change) ; `ged` 1.12.0 déjà recopié par
    #94 ; `declarations` gardé en 1.0.0 (divergence de 1147, question à C). Aucun fichier commun d'un autre groupe.

- **2026-12-01, STORY-1147 (lot 8, n° 2) — LIVRÉ** (comptabilité #24, `dev` `43a70b9` ; catalogue #94, `dev` `e9aeafa`) :
  conforme à l'annonce ci-dessous. Le droit est attribué par D (auth #54, `3d382dd`, `CAB_ASSOCIE` seul, hors du jeton).
  **→ A (FE-160)** : clore, rouvrir et lire les mois sont servis ; la phrase de `PERIODE_CLOSE` a sa période et son premier
  jour ouvert. Les contrôles (`GET …/periodes/{p}/controles`) attendent 1148. Le BFF ne relaie pas encore ces routes
  (comme le reste de la comptabilité). **→ D** : `PeriodesService` est exporté (`PeriodesModule`) ; `exigerPeriodeOuverte`
  est sur `PisteAuditService`.

- **2026-12-01, STORY-1147 (lot 8, n° 2) — le mois se clôt et se verrouille, annoncé AVANT le code** (fiche
  `stories/STORY-1147.md`, D-1147-1 → 15). **Fichiers communs de la comptabilité (D-L8-1, « ⚠ Communs »)** :
  `app.module.ts` (un module `PeriodesModule`), le manifeste (0.7.0, source ici), `contrat/schemas/` (deux schémas neufs),
  le schéma `Ecriture` (champ facultatif `dateDOrigine`) et la tête de la chaîne de piste (champ facultatif
  `periodesCloses`) ; aucune migration ; rien dans `import-ecritures` ni `automatisation`. **→ D** (1173, 1205, 1206) :
  lisez ci-dessous ; **→ A** (FE-160) : la clôture, la réouverture et le refus ; les contrôles attendent 1148 ; **→ C** :
  information (le fiscal peut consommer `comptabilite.periode.cloturee`).
  - **Manifeste `comptabilite` 0.7.0** (ajouts) : droit **`comptabilite:periode:cloturer`** (clore ET rouvrir, au
    `CAB_ASSOCIE` seul, attribué par `auth-service` : « Demandes », → D) ; route de lecture `GET …/periodes` ; faits publiés
    `comptabilite.periode.cloturee` et `comptabilite.periode.rouverte` (v1, outbox, clé : l'organisation).
  - **Routes** (sous `/api/v1/dossiers/{dossierId}/exercices/{exerciceId}`) : `GET /periodes` (consulter) ;
    `POST /periodes/{AAAA-MM}/cloture` (201, 200 si déjà clos) ; `POST /periodes/{AAAA-MM}/reouverture` `{ motif }` (201) ;
    toutes rendent `PeriodesDeLExerciceDto` (`closJusquAu`, `premierJourOuvert`, `prochaineACloturer`, `closes`, `total`,
    `periodes[] { periode, du, au, statut OUVERTE | CLOTUREE, rouverte, clotures, derniereCloture, derniereReouverture }`).
  - **Le refus stable : 422 `PERIODE_CLOSE`** (`details { periode, date, closJusquAu, premierJourOuvert }`) sur la saisie,
    la correction, la validation, la contre-passation, l'écart de règlement, l'inscription d'une facture. **Le report d'un
    geste** (règle de A du 30/11) : `dateDOrigine` (facultatif) sur la saisie et la correction, rendu dans la vue de
    l'écriture ; `reporter: true` par pièce sur l'inscription d'une facture ; 422 `REPORT_SANS_OBJET`. Autres refus :
    400 `PERIODE_MALFORMEE`, 404 `PERIODE_INCONNUE`, 409 `PERIODE_PRECEDENTE_OUVERTE`, `PERIODE_NON_ECHUE`,
    `PERIODE_NON_CLOSE`, `BROUILLARDS_A_VALIDER`, `EXERCICE_CLOS`, et **`PERIODES_NON_CLOSES` sur la clôture de l'exercice**
    (970 : elle exige désormais tous ses mois clos).
  - **Faits** : `cloturee` v1 (`periode`, `du`, `au`, `numero`, `clotureId`, `referentiel`, `exercice`, `balance { au,
    empreinte, comptes, devise }`, `clotureLe`, `cloturePar`) ; `rouverte` v1 (`periode`, `periodesRouvertes[]`,
    `reouvertureId`, `closJusquAu`, `rouverteLe`, `rouvertePar` ; le motif reste à la piste).
  - **Pour D, en processus** : `PeriodesService.etat(portee)` et `PisteAuditService.exigerPeriodeOuverte(portee, date)` ;
    une proposition qui passe par `BrouillardService.saisir` reçoit `PERIODE_CLOSE` d'elle-même.

- **2026-12-01, STORY-1142 (lot 8, n° 1) — LIVRÉ** (bilan #196 `e9d89db`, balance #181 `d4c4620`, comptabilité #23
  `56bc40d`, catalogue #93 `3af822f`) : conforme à l'annonce ci-dessous, sans écart ; une garde ajoutée (pont `SMT`).
  **→ A** : `CompteReferentielDto` de bilan porte les quatre champs facultatifs (types à régénérer si l'écran lit le plan
  du bilan) ; aucun écran débloqué par 1142 seule.

- **2026-12-01, STORY-1142 (lot 8, n° 1) — le plan SYSCOHADA révisé complet, relevé dans le texte officiel, annoncé
  AVANT la fusion** (fiche `stories/STORY-1142.md`, D-1142-1 → 14 ; branches `MNV-1142` poussées : bilan `15bd861`,
  balance `555dd81`, comptabilité `f917a48`, catalogue `290bed6`). **Fichiers communs (D-L8-1, « ⚠ Communs »)** : dans
  `bilan-service` (dossier de B : la copie du plan), `scripts/referentiels/build.mjs`, les sources
  `plan-comptable-syscohada-2.4.json` (copie à l'octet de balance), `table-de-passage-syscohada-2.4.json`,
  `table-de-passage-smt-1.1.json`, les assets `syscohada-revise-2.4.json` et `smt-togo-1.1.json`, le registre, le pont de
  consolidation, `CompteReferentielDto` ; dans `balance-service`, les deux assets et le registre ; dans la comptabilité,
  `plans-publies.json`. Aucune migration, aucun topic, aucun manifeste, aucune route neuve. **→ C** : information
  (`bilan-service` partagé ; rien de ton dossier ne change ; les paquets `@2.1` → `@2.3`, zone franche et SMT 1.0 restent à
  l'octet) et une décision à prendre (2393 / 2394 / 2395, D-1142-8, « Demandes ») ; **→ D** : le miroir de `dossier-service`
  (« Demandes ») ; **→ A** : information (types de bilan).
  - **`syscohada-revise@2.4`** (`e7a3d1a3…`) et **`smt-togo@1.1`** (`e92560dd…`), bumps : plan de 1 410 comptes (classes
    1 à 9), libellé du texte, et par compte `sensNormal` (`DEBIT` | `CREDIT` | `MIXTE`), `categorie` (`BILAN` |
    `GESTION` | `HAO` | `HORS_BILAN` | `ANALYTIQUE`), `page` ou `horsTexte` — facultatifs, absents des autres paquets.
    Tables : celles de `@2.3` / `@1.0` plus 404, 413, 415 (aucun préfixe ne change de poste). `@2.1` → `@2.3`,
    `smt-togo@1.0` inchangés à l'octet.
  - **OpenAPI de `bilan-service`** : `CompteReferentielDto` + `sensNormal`, `categorie`, `page`, `horsTexte` (facultatifs).
  - **`balance-service`** : pont `SN` `['2.4', '2.3', '2.2', '2.1']`, `SMT` `['1.1', '1.0']` ; la cible d'un refus
    `REFERENTIEL_NON_HABILITE` devient `syscohada-revise@2.4` / `smt-togo@1.1` ; 413, 415, 404 réévaluables en devises.
  - **Comptabilité** : `plan-publie@1` inchangé dans sa forme ; SN ← `@2.4`, SMT ← `@1.1`.
  - **Catalogue** : seize couples packagés ; packs `distributeur` et `cabinet` → `syscohada-revise@2.4` (base déjà semée :
    `@2.3` reste, `$setOnInsert`).

## Questions à l'utilisateur ou au PO

- **Q-B-L8-6 (10/12, STORY-1265 et 1266) — l'« opérateur catalogue » est-il un rôle système à créer ?** La demande de C parlait d'un « opérateur catalogue » : aucun rôle de ce nom n'existe dans auth-service. **Choix retenu par défaut** (décision de B, confirmée par C : c'est une fonction, pas un rôle ; précédent `referentiel:publish`, STORY-149, porté par PLATFORM_ADMIN seul) : `exigences-bancaires:publier` et `modele-lettre:publier` vont à PLATFORM_ADMIN seul, aucun rôle neuf. Si le PO veut un rôle dédié, il reçoit ces deux droits (une ligne dans `system-roles.ts`, un cran de la borne du jeton : elle est pleine à 45).

- **Q-B-L8-5 (09/12, STORY-1199) — le vocabulaire des finalités** : aucun document ne fixe la liste fermée des finalités
  (AD-13 la demande, l'IA commune en nomme deux). **Choix retenu par défaut** (D-1199-2, version `1` de
  `contrats/agent/consentements.json`) : `correction-des-erreurs` (niveaux 1 et 2), `apprentissage-commun` (niveau 3),
  `agregats-de-mesure` (niveau 3). Une finalité de plus, ou d'autres niveaux, font une version `2` du contrat ; la
  validation juridique des clauses (PRD §8.2) reste ouverte.

- **Q-B-L8-4 (08/12, STORY-1192) — l'échéance d'un module désinstallé** : une échéance soldée ne prolonge pas un droit
  `REVOKED` (« ne rien rouvrir de ce qu'une décision a fermé », STORY-279). Réinstallé après son échéance, le module revient
  donc avec son ancien terme (`PREAVIS`, puis `LECTURE_SEULE`) si aucun acquis du contrat ne porte la période payée.
  **Choix retenu par défaut** : rien ne change (le paiement d'un module désinstallé n'est pas prolongé en silence) ; si le
  PO veut que la période payée suive, l'échéance soldée noterait le module « acquis » (à la manière d'un module jamais
  installé), sans le rouvrir.

- **Q-B-L8-3 (07/12, STORY-1190, D-1190-2) — la configuration minimale d'une instance sur site** : le PRD (NFR-10, et
  l'assurance FR-23 / FR-234) veut des chiffres issus d'un test au volume, qui n'est pas fait. **Choix retenu par
  défaut** : 4 processeurs, 16 Gio de mémoire, 200 Gio libres sur le volume des données (`configuration-minimale.json`
  du gabarit, `provisoire: true`) ; le montage refuse en dessous. À confirmer ou corriger par le PO avant S10 (29/01).

- **Q-B-L8-2 (01/12) — le dépôt de `zone-franche-togo@1.1` et son octroi aux organisations en zone franche** : le
  catalogue connaît désormais le paquet (#97) mais **n'octroie la version à aucun pack ni aucune organisation**. Déposer
  la version et l'octroyer aux organisations en zone franche est un geste de l'utilisateur. **Choix retenu par défaut** :
  rien d'octroyé ; `@1.0` reste la version servie.

- **Q-B-L8-1 (01/12) — le référentiel à contenu éditable de la console (AP-50 → 53)** : A demande au catalogue un
  mécanisme de référentiel éditable (exigences bancaires, modèle de lettre de mission, référentiel social) et trois
  droits `…:publier`. C'est un chantier neuf, hors du plan du lot 8. **Choix retenu par défaut** : non placé au lot 8 ;
  C lit les versions publiées par paquet en attendant (D-L8-3, D-L8-4). À placer par l'utilisateur (après la comptabilité
  de B, ou au lot 9).

- **STORY-1131, D-1131-5 — qui exporte les données d'une organisation par défaut ?** (ouverte) **Choix retenu par défaut,
  appliqué** : l'associé du cabinet (donc l'administrateur d'un cabinet et le premier administrateur d'un essai de cabinet)
  et le DG du distributeur ; pas l'administrateur du distributeur (`DIST_ADMIN` ne lit aucune donnée métier, annexe B) ;
  toute organisation peut l'attribuer à d'autres rôles (STORY-167).

- **STORY-1137, D-1137-3 — comment un module s'installe-t-il dans l'essai d'un prospect ?** (ouverte, architecture ; ticket
  « modules ouverts dans l'essai », point 2) Deux voies : (a) **l'ordre d'ouverture porte les modules** (et leurs
  référentiels) et le moteur de l'essai les installe avant de répondre, en un geste ; (b) le BFF relaie l'offre et les
  plans au catalogue de l'essai (`?espace=ESSAI`), et la console installe après l'ouverture avec les écrans d'AP-55.
  **Choix retenu par défaut : (a)**, appliqué par STORY-1137 (le geste unique de D-1112-3, la démo du 15/01 sans écran neuf
  pour l'installation ; rien n'est déduit du jeu : `balance` et `bilan` exigent un référentiel). (b) reste possible plus
  tard, à côté de (a), pour ajouter un module pendant l'essai. Le KYC dans l'essai n'est plus une question : **Q-D-17
  confirmée** (25/11) pour balance, bilan et dossier.

- **STORY-1128, D-1128-11 — la ligne « Contrat d'état publié » de `REGLES-DES-GROUPES.md` §3** (ouverte) : elle dit « figé
  (étiquette `contrat-etat-publie-v1`) : ajouts seulement, tout ajout facultatif (compatibilité BACKWARD vérifiée au
  registre) ». Toujours vraie, elle ne nomme ni la version figée (1.1.0, `contrat-etat-publie-v1.1`), ni « un octet = une
  version », ni le transitif ; le fichier ne change que par une PR demandée par l'utilisateur (§6). **Choix retenu par
  défaut : la ligne reste** ; la règle exacte est dans les README du catalogue et de la plateforme. À écrire si vous le
  demandez : « figé à la dernière version de `contrat/historique/etat-publie/versions.json` : un octet = une version,
  ajouts facultatifs seuls dans une majeure, matrice inchangée, registre en BACKWARD_TRANSITIVE ».

- **STORY-1103, D-1103-1 — qui touche `prospera-expert-comptable` pour l'e-mail du renvoi ?** (ouverte) Le dépôt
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
  contestables D-973-2 (le journal `AN` gardé), D-973-5 (l'écart de règlement refusé sans journal d'OD) et D-973-6
  (aucun compte de trésorerie imposé dans `TR`).
- **STORY-960, les droits d'`automatisations`** (D-960-10) : l'annexe B (et l'annexe A, C7) du PRD distributeur
  nomment `automatisations:regle:gerer`, `:regle:activer`, `:cible:valider`, `:journal:consulter` ; le manifeste
  `manifestes/automatisations.manifest.ts` déclare `:regle:ecrire`, `:regle:activer`, `:arbitrage:decider`,
  `:execution:annuler`. Auth suit l'annexe B. Choix par défaut : le manifeste se réaligne sur l'annexe avec la story
  du module. Contestable.
- **STORY-960, rôle par défaut du distributeur** (D-960-12) : aucun ; un membre sans rôle `DIST_*` n'a aucun droit.
  Choix par défaut : on garde (FR-4). Alternative : `DIST_ADMIN` par défaut au `TENANT_ADMIN`.

- ~~**STORY-951, l'invitation au réel**~~ (D-951-8) : **tranchée** par l'utilisateur (« avant février ») et
  **servie par STORY-974** (18/11). Reste contestable D-974-8 : la liste des invités vient de l'ordre de la console,
  tant que le dossier d'installation (FR-8) n'est pas rejoué.

- **Réglages de `centrale-service` et `agent-instance`** (STORY-955) : la fusion par commit, par squash et par rebase
  est permise dans les deux dépôts. « Rebase and merge » seul est **à poser par l'utilisateur** dans les réglages
  GitHub ; la session ne touche pas aux réglages.
- **D-955-2 : pas de NestJS au premier incrément de l'agent et de la centrale.** Ils tournent en TypeScript natif
  sous Node 24, comme `prospera-plateforme`, dont ils copient le code. L'exécuteur doit rester minimal (AD-36), et
  `jose` 6 est ESM seul. La centrale passera à NestJS, MongoDB et Kafka avec le parc et le contact mTLS (suite
  d'EPIC-148). **Contestable.**

- **ADR « droits hors du jeton » (STORY-938)** : adoptée par défaut, sur la recommandation de A. **Contestable** par le
  PO jusqu'à sa première story de mise en œuvre.
- **Passation d'auth, reste non traité** : la console affiche « sans rôle métier » pour un membre qui reçoit le rôle
  par défaut (l'API d'administration rend le `tenantRole` stocké, pas le rôle effectif). À nommer en story (B, lot
  suivant).

- **Réglages de `prospera-plateforme`** (plan §10, action 1) : « Rebase and merge » seul n'a pas pu être posé par la
  session (commande refusée par le mode automatique). Commits de fusion et squash y sont encore permis. À poser dans
  les réglages GitHub du dépôt.

## Pièges rencontrés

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
