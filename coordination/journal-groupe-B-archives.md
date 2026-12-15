# Journal du groupe B — archives

> Archivé le 2026-12-01 depuis `journal-groupe-B.md` (lot 8, point 1 des économies de tokens demandées par
> l'utilisateur). Contenu repris tel quel, sans retouche. Les demandes, passations, questions et pièges restent
> dans le journal vivant.

## État — lots 1 à 7

### Lot 7 (ouvert le 2026-11-25)

- **Plan** : `PLAN-LOT-7-GROUPE-B-2026-11-25.md` (validé par l'utilisateur le 25/11) — première partie : les archives,
  complètes (`document-service`, n° 1 → 8) ; deuxième partie : le backend prêt pour janvier, février et après (moteur,
  n° 9 → 18). Lancé par l'utilisateur le 25/11 à 10:00. Une sous-session neuve par story.
- **Poste** : B, **C** (arrivé du poste principal, `PLAN-LOT-7-2026-11-24.md` §2) et D partagent ce poste et son verrou
  `MoneyVibes_Apps\.verrou-docker` : une seule pile lourde à la fois (`grp-b`, `grp-c`, `grp-d`), `down -v` dès la
  preuve faite ; d'abord les tests du service, une pile seulement quand la story l'exige.
- **Dépôts de B au lot 7** : **`document-service`** (`prospera-ocr-service`, module `ged`, repris de C : dernier commit
  de C `0716a58`, passation lue, « Réponses »), `platform-catalog-service`, `auth-service`, `admin-panel` (le BFF),
  `prospera-recette`, `centrale-service`, `agent-instance`, la part « moteur » de `prospera-plateforme`, `kyc-service`,
  `dossier-service` et `prospera-paiement-service` (rendus par D le 25/11, #852). **Pas à B** : balance, comptabilité,
  fiscal (C ; fiscal partagé avec D par dossier, D-L7-1), bilan, notification, sinistres, assurance (D).
- **D-L7B-1 — identifiants réservés d'un coup : STORY-1119 → 1137** (tracker, `reserved_ranges`). Le plan dit « pris à
  l'écriture » ; trois groupes écrivent maintenant dans le même tracker depuis le même poste, et une réservation
  évite deux fiches au même numéro (même geste que D pour 1118). Un numéro non employé reste à B.
- **D-L7B-2 — les demandes reçues passent d'abord** (§1.1), sans identifiant neuf :
  1. la **troisième suite de STORY-979** : recopier `facturation` 1.2.0 et `paiement` 1.1.0 au catalogue (← D, 1073 ;
     sans Docker) ;
  2. le **correctif de STORY-1073** : `formeJuridique` sur les dossiers CLIENTS aussi (`dossier-service`, ← D,
     STORY-1077 ; un champ déjà déclaré facultatif, puis `npm run republier:dossiers`).
- **D-L7B-3 — le n° 18 est la première remplaçante** : STORY-1116 est finie au lot 6 (recette #31) ; le n° 18 devient
  **le consommateur de `facturation.avoir.emis@1` dans `paiement`** (← D, 1066, D-979-14 ; `paiement` est revenu ;
  tenir compte de `publier(resultat, entree)` de 1073).
- **D-L7B-4 — `TICKET-BACKEND-modules-ouverts-dans-l-essai.md` (part de B) = STORY-1137, placée après le n° 12** :
  même terrain (le catalogue de l'essai), et la démo du 15/01 l'exige. La décision d'architecture sur le KYC dans
  l'essai se prend par défaut dans sa fiche et s'écrit en question à l'utilisateur ; les gardes de balance (C) et de
  bilan (D) leur sont demandées dans leurs journaux.
- **D-L7B-5 — les dates passent avant l'ordre** (plan §3) : le n° 9 (`referentiels`, avant le gel du 11/12) est fusionné
  au plus tard le 09/12, le n° 10 le 11/12, le n° 11 le 18/12. Si le n° 9 n'est pas commencé le 05/12, les n° 9 → 11
  passent devant les archives restantes.
- **Ordre et identifiants** :

  | Ordre | Story | Ce que c'est |
  |:--:|---|---|
  | a | STORY-979 (3ᵉ suite) | recopies `facturation` 1.2.0, `paiement` 1.1.0 |
  | b | STORY-1073 (correctif) | `formeJuridique` sur les dossiers clients |
  | c′ | STORY-917 (correctif) | CORS du BFF : `Idempotency-Key` annoncé (← A, AP-55 ; D-L7B-7) |
  | c | STORY-1115 (correctif) | republier togo@2026 (`5c683d16…`) dans les deux buckets de la recette (← C) |
  | d | STORY-100 (correctif) | `atelier-balance` octroie `conseil` au cabinet (← C, STORY-1019 ; D-L7B-8 : demande de C placée avant 1119) |
  | 1 | STORY-1119 | les archives ont valeur de preuve |
  | 2 | STORY-1120 | fin de mission et réversibilité |
  | 3 | STORY-1121 | la destruction proposée, puis visée |
  | 4 | STORY-1122 | retrouver dans tous les fonds du cabinet |
  | 5 | STORY-1123 | les alertes de l'archiviste |
  | e | STORY-953 (suite) | le contrat de l'export C13 publié dans `contrats/instance/` (← D, STORY-1140 ; D-L7B-9) |
  | 6 | STORY-1124 | le circuit sans trou |
  | 7 | STORY-1125 | l'archivage se mesure et se vend |
  | f | STORY-1119 (suite) | la nature « validation du client » et la référence d'une version (← C, STORY-324 ; D-L7B-10) |
  | g | STORY-979 (5ᵉ suite) | recopies `paiement` 1.2.0 et `ged` 1.10.0 au catalogue (← D, STORY-1141 ; D-L7B-11) |
  | 8 | STORY-1126 | la recette des archives de bout en bout |
  | 9 | STORY-1127 | `referentiels` dans l'état publié |
  | 10 | STORY-1128 | le contrat d'état publié figé, inventaire d'EPIC-142 → 147 et 159 |
  | 11 | STORY-1129 | le cabinet sur le moteur |
  | h | STORY-1124 (suite) | les pièces du dépôt d'une déclaration au fonds du client (← D, STORY-335 ; D-L7B-12) |
  | i | STORY-979 (6ᵉ suite) | recopie `comptabilite` 0.6.0 au catalogue, avec « h » (← C, STORY-338 ; D-L7B-13) |
  | 12 | STORY-1130 | effacer le dossier de démonstration à la fin d'un essai |
  | 12 bis | STORY-1137 | les modules s'ouvrent dans l'essai (ticket de 1116) |
  | k | STORY-979 (7ᵉ suite) | le droit `fiscalite:declaration:regler` chez auth (← C, STORY-342 ; D-L7B-15) |
  | j | STORY-1124 (2ᵉ suite) | les faits proposés publiés, l'aller-retour GED ↔ fiscal joué (← D, après fiscal #89 ; D-L7B-14) |
  | 13 | STORY-1131 | les restes d'EPIC-145, 146, 147 |
  | 14 | STORY-1132 | la licence signée, premier incrément |
  | 15 | STORY-1133 | l'interface de l'agent publiée |
  | 16 | STORY-1134 | l'instance garde la confiance, coupée de Money Vibes |
  | 17 | STORY-1135 | mettre à jour sans peur, premier incrément |
  | 18 | STORY-1136 | le consommateur de `facturation.avoir.emis@1` dans `paiement` |
  | l | STORY-1130 (suite) | recopie permanente du paquet fiscal Togo 2026 dans `dossier-service`, fin de lot (← C, STORY-564 → 344 ; D-L7B-16) |

- **D-L7B-6 — deux demandes de C placées par la session de groupe (25/11)** (§1.1 : une demande adressée à B passe
  avant la story suivante ; aucun identifiant neuf) :
  1. **Ordre « c »** (après « b », avant STORY-1119) : « → B (25/11, STORY-326, puis 1101) » du journal de C —
     **republier le paquet `togo@2026` dans sa dernière version** (empreinte **`5c683d16…`**, balance-service #164,
     après 1101 et 316 ; elle porte `rapprochementAnnuel` et l'échéance des sociétés par la forme juridique) dans les
     **deux buckets de la recette** : `referentiel-packages` (le fiscal, `docker-compose.fiscal.yml:80`) et
     `referentiel-packages-essai` (l'essai, `docker-compose.recette.yml:369`) ; puis vérifier que le contrôle de
     cohérence ne rend plus `NON_EXECUTE` `TOLERANCE_ABSENTE`. **Correctif rattaché à STORY-1115** (recette #28,
     `af13aac` : la story de B qui a monté le second bucket, `referentiel-packages-essai`, dans le profil de recette) ;
     `referentiel-packages` est le bucket par défaut du catalogue (STORY-149), relié au fiscal de la recette par
     `docker-compose.fiscal.yml` (STORY-901, A) — la sous-session le confirme en relisant le code avant d'écrire, et
     cherche l'éditeur que C n'a pas trouvé (dans la recette, seul `zone-franche.recette.ts` publie un paquet fiscal,
     lu dans le checkout de `balance-service`). Commits `MNV-1115(recette): …`.
  2. **« → B (25/11, STORY-1020) »** — recopier `balance` **1.2.0** au catalogue : **dès que le code de C est fusionné
     sur `dev` de `balance-service`**, comme une **quatrième suite de STORY-979**, entre deux stories ; **pas avant**
     (D-979-24 : un manifeste ne précède pas son code au catalogue).

- **D-L7B-7 — ordre « c′ » : la demande de A placée avant c** (25/11, session de groupe ; §1.1) : « → B (25/11,
  AP-55) : autoriser `Idempotency-Key` dans le CORS du BFF `admin-panel` » (journal de A, « Pièges », AP-55). Demande
  de A placée avant c : petite, sans Docker, elle débloque AP-55 déjà livrée. **Correctif rattaché à STORY-917**
  (BFF #35, `f27d10a` : la story qui a ouvert le relais de `Idempotency-Key`, D-917-4) ; aucun identifiant neuf ;
  commits `MNV-917(admin-panel): …`.

- **D-L7B-8 — ordre « d » : la demande de C placée avant 1119** (25/11, session de groupe ; §1.1) : « → B
  (2026-11-25, STORY-1019) : la recette `atelier-balance` doit octroyer `conseil` au cabinet » (journal de C). Petite,
  dans la recette de B, et la suite de l'Atelier rougit sans elle. **Correctif rattaché à STORY-100** (la story qui a
  écrit l'octroi des droits du cabinet dans `atelier-balance`, `0874cff`) ; aucun identifiant neuf ; commits
  `MNV-100(recette): …`.

- **D-L7B-9 — ordre « e » : la demande de D placée après STORY-1123, avant STORY-1124** (26/11, session de groupe ;
  §1.1) : « → B (2026-11-26, STORY-1140) : publier le contrat de l'export C13 en CSV de `prospera-bilan-service` dans
  `prospera-plateforme/contrats/instance/` » (journal de D, « Demandes », docs #953, `main` `67efaf9`). Part « moteur » de
  B dans la plateforme, sans Docker ; deux services servent déjà la forme (balance, STORY-1021 ; bilan, STORY-1140), et
  chacun s'y rangera par une recopie à l'octet. **Suite de STORY-953** (plateforme #17, `5a50249` : la story qui a publié
  `contrats/instance/`, étiquette `contrats-instance-v1`) ; aucun identifiant neuf ; commits `MNV-953(plateforme): …` ;
  décisions D-953-10 → 15 dans sa fiche (« Suite du 2026-11-26 »).

- **D-L7B-10 — ordre « f » : la demande de C placée après STORY-1125, avant STORY-1126** (26/11, session de groupe ;
  §1.1) : « → B (2026-11-26, STORY-324) : la pièce de validation du client dans la GED (`document-service`) » (journal
  de C, « Demandes aux autres groupes », `main` `8f7fb2c` ; fiche `STORY-324.md`, D-324-2, D-324-3 ; fiscal #74, `dev`
  `060c85c`). Sans urgence (le défaut de C tient : rien n'est vérifié chez la GED), mais dans le dépôt que B tient, et
  STORY-1125 l'occupait : elle passe dès sa fin, avant la recette des archives (1126), qui la rejouera. Deux gestes : une
  nature `VALIDATION_CLIENT` au plan du cabinet (table `2026.2`) et la lecture des métadonnées d'une version par sa
  référence (`GET …/ged/cabinet/pieces/{pieceId}/versions/{version}`, manifeste `ged` 1.10.0). **Suite de STORY-1119**
  (document-service #33, `b7b3f91` : la story de B qui a donné aux archives leur valeur de preuve ; le plan de
  classement vient de STORY-1087, de C) ; aucun identifiant neuf ; commits `MNV-1119(ged): …` ; décisions D-1119-19 → 26
  dans sa fiche (« Suite du 2026-11-26 »). Recopie au catalogue avec « g » (D-1119-25).

- **D-L7B-11 — ordre « g » : la demande de D placée après « f », avant STORY-1126** (26/11, session de groupe ; §1.1) :
  « → B (2026-11-26, STORY-1141) : recopier le manifeste `paiement` 1.2.0 au catalogue » (journal de D, « Demandes » ;
  source `main` `6a5d3ab`, #967 ; code fusionné : paiement #126). Minuscule, sans Docker, dans le catalogue de B. Le même
  geste que « a » : **cinquième suite de STORY-979** (la story des recopies de manifestes au catalogue : #71, #74, #75, #76) ;
  aucun identifiant neuf ; commits `MNV-979(manifestes): …` ; décisions D-979-35 → 40 dans sa fiche
  (« Cinquième suite (2026-11-26) »). La copie est entière : elle porte aussi `ged` 1.10.0 de « f » (D-1119-25). Sa PR
  de docs finale ferme aussi la passation de `prospera-paiement-service` (prêtée à D pour STORY-1141, rendue le 26/11).

- **D-L7B-12 — ordre « h » : la demande de D placée après STORY-1129, avant STORY-1130** (26/11 au soir, session de
  groupe ; §1.1) : « → B (2026-11-26, STORY-335) : recevoir dans le fonds d'archives du client les pièces du dépôt d'une
  déclaration » (journal de D, « Demandes », stories #1009, `main` `af552d3` ; fiche `STORY-335.md`, D-335-9, Q-D-31).
  Non urgente, mais D ne code rien avant le choix de la forme, et elle est dans le dépôt que B tient (`document-service`).
  **Suite de STORY-1124** (document-service #38, `b18d3ad` : la story de B qui a fait entrer au fonds ce qu'un autre
  service annonce par un fait proposé par B) ; aucun identifiant neuf ; commits `MNV-1124(ged): …` ; décisions D-1124-13 →
  24 dans sa fiche (« Suite du 2026-11-27 »). Le fiscal (dépôt de C, D y écrit par dossier) n'est que lu.

- **D-L7B-13 — ordre « i » : la demande de C placée avec « h »** (27/11, session de groupe ; §1.1) : « → B : recopier au
  catalogue le manifeste `comptabilite` 0.6.0 » (journal de C, #1015, `main` `9149604` ; source `prospera-stories@0acfd14`,
  code fusionné : comptabilite #21, STORY-338). La recopie de `ged` 1.11.0 de « h » est entière (`manifestes:copier`) :
  elle emporte `comptabilite` 0.6.0, déjà sur `main`. **Suite de STORY-979** (la story des recopies au catalogue) ; aucun
  identifiant neuf ; même PR du catalogue que « h ». La route que la comptabilité lit dans la GED (`GET
  …/ged/cabinet/pieces/{pieceId}/versions/{version}` : empreinte, nature, dossierId, etat, version) n'est pas touchée par
  « h ».

- **D-L7B-14 — ordre « j » : la suite de « h » placée après STORY-1137 et « k », avant STORY-1131** (27/11, session de
  groupe ; §1.1) : D a fusionné le fait et la route dans le fiscal (`prospera-fiscal-service` #89, `dev` `dae6a10` ; docs
  #1023, #1028, `main` `5a07107`) et n'a pas joué l'aller-retour. Trois gestes dans `document-service` : vérifier que
  l'octet du fiscal et celui de C (`comptabilite.facture.desinscrite`, comptabilite #21, `58803f5`) sont ceux de la GED,
  passer les deux faits de « proposition » à « publié », et jouer l'aller-retour réel sur une pile `grp-b` neuve, avec
  le vrai fiscal (image depuis l'archive de `origin/dev` du dépôt de C, lecture seule) et un jeton de service né dans la
  pile. **Deuxième suite de STORY-1124** (la story de « h ») ; aucun identifiant neuf ; commits `MNV-1124(ged): …` ;
  décisions D-1124-27 → 33 dans sa fiche (« Suite du 2026-11-27 (bis) »). « k » (droit `regler`, `auth-service`) est servie
  à part, par une autre sous-session.

- **D-L7B-15 — ordre « k » : la demande de C placée en tête, après STORY-1137, avant la demande « j »** (27/11, session
  de groupe ; §1.1 ; D-L7B-14 est celui de « j ») : « → B (2026-11-27, STORY-342) : attribuer le
  droit `fiscalite:declaration:regler` chez auth-service » (journal de C, « Demandes aux autres groupes », `main`
  `dec9891` ; annonce #1031 ; code fusionné : fiscal #93, `dev` `6cd99ee`). **Elle bloque C** : tant qu'auth ne l'émet pas,
  `POST /api/v1/obligations/{id}/reglements` refuse `403 DROIT_FISCAL_REFUSE` à tout le monde. Petite, sans Docker, dans
  auth (dépôt de B). **Septième suite de STORY-979** (la story des droits du cabinet au catalogue de tenant : `ged:*`,
  puis le même geste que STORY-1121) ; aucun identifiant neuf ; commits `MNV-979(auth): …` ; décisions D-979-43 → 49 dans
  sa fiche (« Septième suite (2026-11-27) »). Le point (3) de C (le manifeste `declarations`) est noté, pas fait (choix
  par défaut de C).

- **D-L7B-16 — ordre « l » : la recopie permanente du paquet fiscal, faite en fin de lot 7** (27/11, session de groupe ;
  §1.1) : la demande de C « → B (2026-11-25, STORY-564) : recopier le paquet fiscal Togo 2026 dans `dossier-service` »,
  servie par STORY-1130 (`e68ae10`, `d620df8b…`) puis devenue permanente (341, 342, 344 de C : « à la prochaine story de B
  dans `dossier-service`, sinon en fin de lot »). Aucune story de B n'y est revenue après 1137 : elle se fait en fin de lot,
  avec la version la plus récente relue au moment de copier (balance-service `origin/dev` `a931877`, #177, STORY-344 ; plus
  récente que le journal de C, qui nommait encore `4959061a` de 342). **Suite de STORY-1130** (la story qui a servi la
  demande et posé `.gitattributes` `-text`) ; pas une story du plan, aucun identifiant neuf ; commit `MNV-1130(portefeuille): …`.
  La recopie **reste permanente pour le lot 8** : à chaque story de B dans `dossier-service`, ou en fin de lot.

- **Avancement** :
  - **a — troisième suite de STORY-979 (25/11) — faite** : `facturation` 1.2.0 et `paiement` 1.1.0 recopiés au
    catalogue depuis `prospera-stories@bd9340e` (← D, STORY-1073) ; `balance` 1.1.0 entraînée par la copie entière
    (← C, STORY-1117, servie ici ; la 1.2.0 de STORY-1020 attend la fusion de son code, D-979-24) ; **catalogue #75**
    (`0425fef` sur `dev`) ; contrat annoncé avant la fusion (stories #891, `78c2268`). `manifestes:garde` verte (48)
    contre `bd9340e` ; catalogue 1 621 passés (3 suites rouges connues) ; 3/3 mutations. Sans Docker, verrou non pris.
    Tracker refermé.
  - **b — correctif de STORY-1073 (25/11) — fait** : `formeJuridique` publiée sur tout dossier, client compris ; les
    huit autres champs de la fiche restent au seul dossier propre (← D, STORY-1077, servie) ; **dossier-service #59**
    (`645a699` sur `dev`) ; contrat annoncé avant la fusion (stories #895, `6587f56`). Node 25 : 3/3 suites par
    chemin (208), complète 109/116 (7 rouges connues), e2e 10/10 (395) ; lint, build ; 6/6 mutations. Rejeu : `npm run
    republier:dossiers`, aucune pile semée sur ce poste (D-1073-15). Sans Docker, verrou non pris. Fiche D-1073-13 → 17.
  - **c′ — correctif de STORY-917 (25/11) — fait** : le CORS du BFF annonce `Idempotency-Key` et `X-Request-Id`,
    expose `Retry-After` (← A, AP-55, servie) ; **BFF #44** (`0dfcf43` sur `dev`) ; contrat annoncé avant la fusion
    (stories #901, `000dddf`). `configurerCors` partagé par `main.ts` et les e2e, garde des en-têtes lus (D-917-5).
    Node 25 : unitaires 722/722, e2e 298/298 ; lint, `tsc`, build ; 4/4 mutations ; BFF construit démarré, préflight
    et `POST` d'installation relayé avec la clé (7/7), contre-épreuve sur `dev`. Sans Docker, verrou non pris (tenu par
    C). Fiche D-917-4 → 8.
  - **c — correctif de STORY-1115 (25/11) — fait** : la pile sème les paquets fiscaux de `balance-service` dans ses deux
    catalogues (← C, STORY-326 puis 1101 et 316, servie). Le seul déposant était `zone-franche`, qui acceptait un `409`
    en silence ; personne ne déposait à l'essai.
    - **recette #32** (`cd62296` sur `dev`) ; contrat annoncé avant la fusion (stories #907, `171dc33`).
    - Unitaires 159/159 ; 6/6 mutations.
    - Pile `grp-b-recette` neuve depuis `origin/dev` : `zone-franche` + `essai-mise-en-service` 14/14 ;
      `5c683d16…` aux deux registres (`referentiel-packages`, `referentiel-packages-essai`).
    - Le contrôle de cohérence d'une TVA s'exécute (`ECART`, tolérance 1 000 du paquet) ; contre-épreuve : le paquet
      de 907 refusé `PERIME`.
    - Verrou tenu à tort pendant une coupure réseau (14:14 → 20:00), puis repris et rendu à 20:29 après C. Fiche
      D-1115-13 → 18.
  - **Quatrième suite de STORY-979 (25/11, D-L7B-6, 2) — faite** : `balance` 1.2.0 recopié au catalogue depuis
    `prospera-stories@ac8e450` (← C, STORY-1020, servie ; code fusionné : balance-service #165, `58322c4`) ; la copie
    entière n'entraîne rien d'autre (seul `bdf7218` touche `manifestes/` depuis `bd9340e`) ; **catalogue #76**
    (`66a4f6c` sur `dev`) ; contrat annoncé avant la fusion (stories #913, `0ee7144`). `manifestes:garde` verte (48)
    contre `main` ; catalogue 61/61 par chemin, complète 1 622 passés (3 suites rouges connues) ; 3/3 mutations. Sans
    Docker, verrou non pris. Tracker refermé. Fiche D-979-29 → 34.
  - **d — correctif de STORY-100 (25/11, D-L7B-8) — fait** : `atelier-balance` octroie `conseil` au cabinet après
    `balance`, attend la porte du conseil (Kafka), et le voisin (`balance` sans `conseil`) éprouve `403
    CONSEIL_NOT_ENTITLED` (← C, STORY-1019, servie) ; **recette #33** (`9ca8abc` sur `dev`) ; aucun contrat touché.
    Pile `grp-b-recette` neuve depuis `origin/dev` (balance `ab4e468`) : rouge sur `dev` 10 échecs / 51, tous
    `CONSEIL_NOT_ENTITLED` ; vert `atelier-balance` 52/52 et `cabinet-moteur` 9 passés (2 sautés, essai seulement ; FR-6
    intact). `INSTALLATION_SERVICES` inchangé : `conseil` y entre avec STORY-1129 (D-100-4) ; `INSTANCE_ESPACE` du balance
    déjà réglé par `RECETTE_ESPACE` (D-100-5). Verrou 20:56 → 21:15, `down -v`. Fiche D-100-1 → 6.
  - **1 — STORY-1119 (25/11) — faite** : les archives du cabinet ont valeur de preuve. **document-service #33**
    (`b7b3f91` sur `dev`) ; **catalogue #77** (`f4fcee0`, `ged` 1.4.0 recopié) ; contrat annoncé avant le code (stories
    #918, `13e17a4`). Journal d'intégrité chaîné par cabinet (atomique avec l'acte ; consultation sensible sans trace =
    503), contrôle des empreintes par la file BullMQ du service (`GED_CONTROLE_INTEGRITE_MOTIF`, écarts nommés, deux
    neufs), attestation et certificat figés. Aucun droit neuf (auth inchangé), aucun fait Kafka neuf. Node 25 : unitaires
    1196, e2e 209/209 ; Node 24 : 1198, 209/209 ; mutations 15/15 (+2/2) ; pile `grp-b` neuve (doublure d'auth) : 20
    consultations simultanées sans fourche, octet changé dans MinIO nommé par la campagne périodique, entrée réécrite
    nommée au rang 5. Verrou 22:14 → 22:23. Fiche D-1119-1 → 18. Passation de `document-service` lue au rituel (C,
    `0716a58`) ; worktree prunable d'un autre poste retiré, branche locale `ocr-pdf` (équivalente à `dev`) supprimée.
  - **2 — STORY-1120 (25/11) — faite** : fin de mission et réversibilité. **document-service #34** (`b92ac18` sur
    `dev`) ; **catalogue #78** (`ea10b51`, `ged` 1.5.0 recopié) ; contrat annoncé avant le code (stories #926, `f3be71e`).
    Fermeture d'un fonds à la main ou **avec son dossier client archivé** (la GED consomme `dossier.updated`, déjà publié
    par `dossier-service`, groupe `ged.dossiers-clients` ; `dossier-service` inchangé), 409 `FONDS_FERME` sur tout
    versement neuf ; export complet en volumes ZIP par la file `ged-exports` (index, bordereaux, journal du fonds,
    contrôle, certificat neuf ou sa raison, originaux papier, `empreintes.sha256`) ; bordereau de restitution `BRN-` et
    exemplaire signé. Aucun droit neuf, aucun fait publié, aucune dépendance neuve. Node 25 : unitaires 1243, e2e
    213/213 ; Node 24 : 1250, 213/213 ; mutations 21/22 (+1 équivalente) ; pile `grp-b` neuve : fermeture par le dossier
    en 0,1 s, export en 0,6 s, `sha256sum -c` 12/12 OK. Verrou 23:37 → 23:44. Fiche D-1120-1 → 15. **La recopie du
    paquet fiscal de STORY-564 dans `dossier-service` (← C) n'est pas faite** : 1120 n'a pas touché ce dépôt (D-1120-9) ;
    elle reste ouverte pour la prochaine story de B sur `dossier-service` (n° 12, STORY-1130, au plus tard), sauf si la
    session de groupe la place avant.
  - **3 — STORY-1121 (26/11) — faite** : la destruction proposée, puis visée. **document-service #35** (`023446c` sur
    `dev`) ; **auth #51** (`e9c32c1` : `ged:destruction:proposer` à `CAB_ARCHIVISTE` et `CAB_ASSOCIE`,
    `ged:destruction:viser` à `CAB_ASSOCIE`, hors du jeton, 167 codes) ; **catalogue #79** (`08f08d6`, `ged` 1.6.0
    recopié) ; contrat annoncé avant le code (stories #933, `5031fc8`). « En litige ou en contrôle » n'existait nulle
    part : un **gel** posé dans la GED (fonds, exercices ou pièces ; levé par qui vise). Pièces échues lues par pages ;
    proposition `DES-` (une pièce dans une seule proposition en cours), visa jamais par le proposant (bordereau `BDE-`),
    accord du client = son bordereau signé déposé, exécution par la file `ged-destructions` sur un geste humain
    seulement ; pièces gelées, sorties ou augmentées d'une version entre-temps retirées et gardées ; fichiers, texte lu,
    tiers/NIF/montant et copies d'export détruits ; identité, empreintes, scellés, journal, `BDE-`, accord et `PVD-`
    gardés ; une version détruite n'est jamais `FICHIER_ABSENT`. Aucun fait publié (STORY-1123). Node 25 : unitaires
    1290, e2e 217/217 ; Node 24 : 112/112 suites, 217/217 ; mutations 18/18 ; pile `grp-b` neuve (course de 5
    propositions : 1 × 201, 4 × 409 ; exécution en 0,7 s ; MinIO vidé des pièces détruites). Verrou 02:24 → 02:39. Fiche
    D-1121-1 → 16. Rituel : la passation de `prospera-paiement-service` à D pour STORY-1141 (← D) est servie par la
    session de groupe (`6812a4a`), pas par cette story.
  - **4 — STORY-1122 (26/11) — faite** : retrouver dans tous les fonds du cabinet. **document-service #36** (`27f1e8d`
    sur `dev`) ; **catalogue #80** (`98d6b25`, `ged` 1.7.0 recopié) ; contrat annoncé avant le code (stories #943,
    `f7837c8`), amendé avant la fusion (#947). `GET …/ged/cabinet/recherche` dans la portée du dossier ; la recherche
    d'un fonds servie par le même **index aveugle** (`ged_index_recherche` : jetons HMAC sous une clé du cabinet dérivée
    de `GED_CLE_CABINET`, aucun mot en clair, aucun texte déchiffré à la recherche ; texte par mot entier, métadonnées par
    début de mot), tenu après chaque écriture, vidé dans la transaction d'une destruction, rattrapé par la file
    `ged-index` (`GED_INDEX_BALAYAGE_SECONDES`, tour quotidien) ; le versement d'un fonds de plus de 1 000 pièces. Aucun
    droit neuf, aucun fait publié. Node 25 : unitaires 1318, e2e 217/217 ; Node 24 : 114/114 suites, 217/217 ; mutations
    23/24 (+1 équivalente) ; pile `grp-b` neuve 39/39 (1 500 pièces d'avant la story indexées par le tour en 62 s,
    versement de 1 500 lignes, pièce détruite introuvable). Verrou en trois passages (03:23 → 03:28, 03:33 → 03:40,
    04:00 → 04:14). Fiche D-1122-1 → 16. La liste des pièces échues de tout le cabinet va à STORY-1123 (D-1122-11).
    Rituel : aucune demande neuve à B chez A, C et D.
  - **5 — STORY-1123 (26/11) — faite** : les alertes de l'archiviste. **document-service #37** (`7e65881` sur `dev`) ;
    **catalogue #81** (`85aee3a`, `ged` 1.8.0 recopié) ; contrat annoncé avant le code (stories #950, `becec97`). Cinq faits
    publiés par l'outbox dans la transaction de leur cause : `ged.original.retour-en-retard` (1, 7, 30 jours),
    `ged.conservation.echeance-proche` (par fonds et par passage), `ged.quota.depasse` (par franchissement),
    `ged.integrite.ecart`, `ged.destruction.changed` (six étapes) ; `destinataires` connus de la GED ; aucun contenu de pièce.
    Passage quotidien porté par le balayage `ged-index` (aucune minuterie neuve, D-1123-3) ; l'échéance dans l'index, tenue
    par le tour ; `GET …/ged/cabinet/pieces-echues` (tout le cabinet, par échéance : D-1122-11 servie). Quota : celui du service
    (D-1123-4, compteurs à STORY-1125). Aucun droit neuf. Node 25 : unitaires 1 336, e2e 217/217 ; Node 24 : 115/115 suites,
    217/217 ; mutations 13/14 (+1 équivalente) ; pile `grp-b` neuve : les cinq faits relayés et lus sur Kafka, valides, registre
    14 sujets BACKWARD. Verrou 05:11 → 07:04 (sous-session coupée par la limite de l'API, piège) puis 07:17 → 07:26. Fiche
    D-1123-1 → 14. **→ D** : la cloche et l'e-mail (« Demandes »). Rituel : aucune demande neuve à B chez A, C et D.
  - **e — suite de STORY-953 (26/11, D-L7B-9) — faite** : le contrat de l'export C13 publié dans `contrats/instance/` (← D,
    STORY-1140, servie) : `export-c13-reponse@1`, `export-c13-csv.cas.json` (huit règles, huit cas à l'octet),
    `instance-c13.openapi.json` 1.1.0 (route `GET …/export`, `Cache-Control: no-store`, refus dans leur ordre ; `Refus`
    gagne `error` et `details` facultatifs) ; **plateforme #41** (`d68a468` sur `dev`), étiquette
    **`contrats-instance-v1.1`** ; contrat annoncé avant la fusion (stories #957, `329b9d4`). Preuves : `test/contrats-instance.test.ts` 29/29 (17 avant), `npm test` 669/669, `typecheck` vert (Node 25) ; 7/7 mutations rouges sur l'assertion visée ; les huit cas du CSV rejoués à l'octet contre le code de balance (`dev` `44be0c1`) et de bilan (`MNV-1140` `e13d874`) : 8/8 chacun.
    Aucune recopie au catalogue (copie épinglée à v1, il n'appelle pas l'export ; D-953-15). Sans Docker, verrou non pris.
    Fiche D-953-10 → 15.
  - **6 — STORY-1124 (26/11) — faite** : le circuit sans trou. **document-service #38** (`b18d3ad` sur `dev`) ; **catalogue
    #82** (`9674aeb`, `ged` 1.9.0 recopié) ; contrat annoncé avant le code (stories #959, `95d4465`). Réception et boîtes dans
    une transaction ; **un verrou par boîte** (la boîte écrite d'abord dans la transaction, `ged_boites.mouvements`) pour la
    sortie d'une boîte ou d'une pièce, le retour, la restitution et l'original relié (409 `PIECE_SORTIE` neuf ; la sortie
    relit la boîte de l'original sous le verrou, 409 `PIECE_HORS_BOITE`) ; **`comptabilite.facture.desinscrite` v1 consommé**
    (proposé à C, **accepté par C pour STORY-338**, schéma repris tel quel) dans le groupe `ged.comptabilite` : copie jamais
    versée retirée du fonds (409 `PIECE_RETIREE`, hors liste, versement, export, échues et index, fichiers gardés), copie
    versée gardée, attente désinscrite jamais rangée, désinscription lue avant l'inscription notée. Aucune route ni droit
    neufs, aucun fait publié. Node 25 : unitaires 1 359, e2e 217/217 ; Node 24 : 116/116 suites, 217/217 ; mutations 24/24 ;
    pile `grp-b` neuve 41/41 (10 sorties simultanées d'une pièce : 1 × 201, 9 × 409 ; 10 retours : 1 ; restitution et
    sortie : une seule ; réception refusée par la base sans rien écrire ; RETIREE et GARDEE sur de vrais faits Kafka).
    Verrou 09:08 → 09:19, 09:22 → 09:25, gardé par le redémarrage du poste jusqu'à 09:39 (rendu à la reprise), puis
    10:04 → 10:07 (étage `verification`). Fiche D-1124-1 → 12. Rituel : aucune demande neuve à B chez A, C et D.
  - **7 — STORY-1125 (26/11) — faite** : l'archivage se mesure et se vend. **document-service #39** (`5c50ca6` sur `dev`) ;
    **BFF #45** (`959aeee`, `81817fe` sur `dev`) ; contrat annoncé avant le code (stories #969, `33ef00e`). Surface de la
    plateforme de la GED (`GET …/ged/plateforme/archivage`, `GET …/cabinets/{org}/archivage` : `org:read` ; `PUT
    …/cabinets/{org}/quota` : `entitlement:grant` ; `perms` du jeton projeté par la `JwtStrategy`) ; compteurs calculés à la
    lecture (fonds, pièces et pages versées, volume hors versions détruites, boîtes cotées non restituées ; total et mois
    UTC), aucune donnée de pièce ; quota de l'offre posé par Money Vibes (`ged_quotas_cabinet`), sinon celui du service ; le
    cabinet (`quotaSource`) et le passage des alertes le lisent (`ged.quota.depasse` inchangé) ; relais du BFF (AP-51). Aucun
    droit ni fait neufs, manifeste `ged` inchangé (aucune recopie). Node 25 : unitaires 1 379, e2e 220/220 ; BFF 740/740,
    307/307 ; Node 24 : 117/117 suites, 220/220 ; mutations 21/21 (+1 au compilateur) et 9/9 ; pile `grp-b` neuve avec le
    BFF construit appelé pour de vrai, 35/35. Verrou 11:22 → 11:30. Fiche D-1125-1 → 16. Q-SC-5 (valeur et prix de l'offre)
    reste à l'utilisateur. Rituel : aucune demande neuve à B chez A, C et D.
  - **f — suite de STORY-1119 (26/11, D-L7B-10) — faite** : la validation du client et la référence d'une version (← C,
    STORY-324, servie). **document-service #40** (`5d060aa` sur `dev`) ; contrat annoncé avant la fusion (stories #976,
    `10d9d6e`). Plan de classement du cabinet **2026.2** : `VALIDATION_CLIENT` (annuel, fiscal, non sensible, 10 ans après
    la fin de l'exercice), servie à tous les fonds, ouverts avant ou après (le plan est servi par cabinet, jamais figé par
    fonds) ; un code déjà pris par un cabinet reste le sien. **`GET …/ged/cabinet/pieces/{pieceId}/versions/{version}`** :
    empreinte au format de `ged.piece.recue`, taille, nature, dossier, état (`CONSERVEE` | `DETRUITE` | `RETIREE`) ; jamais
    le contenu, le nom du fichier ni l'index ; garde de la pièce. Manifeste `ged` 1.10.0, recopié au catalogue avec « g »
    (copie entière, D-1119-25). Node 25 : unitaires 1 390 (2 suites rouges connues du poste), e2e 222/222 ; mutations
    12/12. Sans Docker, verrou non pris ; recette de l'Atelier non rejouée (ni OCR, ni extractions, ni module commun :
    D-1119-26). Fiche D-1119-19 → 26.
  - **g — cinquième suite de STORY-979 (26/11, D-L7B-11) — faite** : `paiement` 1.2.0 recopié au catalogue depuis
    `prospera-stories@59ed625` (← D, STORY-1141, servie ; code fusionné : paiement #126, `64b5838`) ; `ged` 1.10.0 de
    « f » entraîné par la copie entière (D-1119-25, D-979-36) ; **catalogue #83** (`ce8cbc0` sur `dev`) ; contrat annoncé
    avant la fusion (stories #980, `59ed625`). `manifestes:garde` verte (48) contre `main` ; catalogue 69/69 par chemin,
    complète 1 630 passés (3 suites rouges connues) ; 3/3 mutations. Sans Docker, verrou non pris. Fiche D-979-35 → 40.
    Passation de `prospera-paiement-service` (STORY-1141) refermée : rendu le 26/11 (« Passations »).
  - **8 — STORY-1126 (26/11) — faite** : la recette des archives de bout en bout. **prospera-recette #34** (`585d8bd`,
    `9a7749a`, `3ca9907` sur `dev`) ; défaut révélé corrigé à part : **document-service #41** (`5261720`, `57f9581`) ; contrat
    annoncé avant la fusion (stories #982, `30a833b`). `recette/archives.recette.ts` (13 tests) : la console ouvre `ged` par le
    BFF ; l'archiviste reçoit 40 boîtes, les cote (étiquettes), les numérise dans leur lot (vrai PDF à couche texte lu par la
    GED, contrôlé, relié à son original), verse et scelle (attestation) ; **la facture de 2019 en deux gestes** (D-1126-8 :
    recherche du fournisseur dans l'exercice, avec la cote de l'original ; la copie) ; par le mois, par le texte lu (jamais
    celui d'une nature sensible) ; la référence d'une version (« f ») ; sortie et retour ; récolement ; la console compte par
    le BFF et pose le quota ; restitution des 40 boîtes, fermeture, export, `BRN-` ; journal intact. Le profil pose sur
    `document-service` l'espace, `AUTH_SERVICE_URL` et `GED_CLE_CABINET` (tirée par le paquet dans `.recette/`). **Défaut** :
    la GED relisait `GET /moi/droits` à chaque requête, auth limitait son adresse, 503 `DROITS_INDISPONIBLES` à la cinquième
    boîte → cache des droits 60 s par jeton (D-1126-11) ; et le recensement STORY-695 complété (la route de « f » y manquait,
    e2e rouge sur `dev`). Recette 175/175, mutations 10/10 ; GED Node 25 1 396, e2e 222/222, mutations 8/8, Node 24 117/117
    suites, 222/222 ; pile `grp-b-recette` neuve depuis `origin/dev` : **13/13** (numérisation des 40 boîtes 81 s, recherche et
    copie 126 ms). Verrou 12:48 → 13:02, 13:23 → 13:35, 13:44 → 13:49. Fiche D-1126-1 → 13. **La partie archives du lot 7 est
    finie.** Rituel : aucune demande neuve à B chez A, C et D.
  - **9 — STORY-1127 (26/11) — faite** : les référentiels habilités dans l'état publié. **catalogue #84** (`efedd3e` sur
    `dev`), étiquette **`contrat-etat-publie-v1.1`** ; contrat annoncé avant le code (stories #992, `650024d`).
    `module.referentiels` (la liste du droit, forme de `entitlement.changed` v2, `artifactUri` et `checksum` pour les modules
    fiscaux ; omise hors installation, jamais vide) à la route, à la console (1080) et dans `etat-publie.changed@1` ; l'émetteur
    republie sur un changement de liste (et une fois au premier démarrage, pour les droits qui en portent) ; OpenAPI 1.1.0 ;
    manifeste `instance` 1.1.0 recopié. BFF et plateforme inchangés (D-1127-8, 9). Node 25 : 1 657 passés (3 rouges
    connues) ; mutations 14/14 ; Node 24 : 104/104 suites, 1 676 ; pile `grp-b` neuve : Karapace v1 → neuf BACKWARD, test:schemas
    6/6, test:socle 19/19, catalogue construit (n° 5 republié, n° 1 fiscal avec intégrité, n° 6 sur changement, second
    démarrage muet ; route et console). Verrou 14:29 → 14:43, 14:51 → 14:52. Fiche D-1127-1 → 13. **→ C et D** prévenus
    (message ; D tient `assurance`). Date dure tenue (fusion le 26/11, D-L7B-5). Rituel : aucune demande neuve à B chez A, C et D.
  - **10 — STORY-1128 (26/11) — faite** : le contrat d'état publié figé. **catalogue #85** (`2a19265`, `e35d6a0` sur `dev`) ;
    **plateforme #42** (`758568e`, étiquette **`contrat-etat-publie-v1.1`**) ; contrat annoncé avant le code (stories #1000,
    `6742cfb`). Un octet = une version : `contrat/historique/etat-publie/` (versions, photos 1.0.0 et 1.1.0, empreinte
    canonique) et la garde du gel (changement non versionné, ajouts seuls dans une majeure, matrice figée dans la majeure 1) ;
    Karapace `BACKWARD_TRANSITIVE` sur `etat-publie.changed.*` ; la copie publiée dans `prospera-plateforme/contrats/etat-publie/`,
    la garde partagée rejouée contre elle sans se sauter ; l'émetteur republie sur `versionCode` (D-1127-10 refermée). Aucun
    octet du contrat ne change (1.1.0). Node 25 : 1 699 passés (3 rouges connues), plateforme 674/674 ; mutations 18/18 ; Node 24 :
    105/105 suites, 1 719 ; pile `grp-b` neuve : test:schemas 9/9, test:socle 20/20, compatibilité transitive verte. Verrou
    20:38 → 20:44. Fiche D-1128-1 → 15, et **l'inventaire d'EPIC-142 → 147 et 159** (livré, story, SHA, reste, à qui ; ce qui
    reste avant de retirer `entitlement.changed`) pour STORY-1131. Date dure tenue (fusion le 26/11, D-L7B-5). Deux coupures
    du réseau pendant la story (reprises par la session de groupe). Rituel : aucune demande neuve à B chez A, C et D.
  - **11 — STORY-1129 (26/11) — faite** : le cabinet sur le moteur. **catalogue #86, #87** (`18b03ae`, `7aa5623` sur `dev`),
    **BFF #46** (`eb2fe4b`), **recette #35, #36, #37** (`d06173f`, `6fc9467`, `c0594e3`) ; contrat annoncé avant le code
    (stories #1005, `c89a3f6`). Le `PUT` d'octroi n'installe plus un module que le moteur sait vérifier (aucune vérification
    au manifeste, ou une adresse dans `INSTALLATION_SERVICES`) : 409 `INSTALLATION_PAR_LE_MOTEUR` (`modules`), rien d'écrit ;
    sanction, levée, réécriture d'un module installé et passage transitoire des modules sans adresse inchangés ; le `PUT` du
    BFF relaie les codes du moteur ; `conseil=http://balance-service:3007` (D-100-4 refermée) ; six recettes par l'offre et
    `POST /installations` (`src/moteur.ts`). AP-55 livrée (A) : rien n'est gardé derrière un drapeau (D-1129-1). Node 25 :
    catalogue 1 716 passés (3 rouges connues), BFF 744/744 et e2e 308/308, recette 189/189 ; mutations 9/9, 2/2, 9/9 ; Node 24
    106/106 suites, 1 735 ; pile `grp-b-recette` neuve (trois passes) : `cabinet-moteur` 11, `atelier-balance`, `comptabilite`
    5/5, `referentiel-par-dossier` 9/9, `abonnement` 15/15, `zone-franche` 6/6. Verrou 21:57 → 22:20, 22:23 → 22:32,
    23:29 → 00:02. Fiche D-1129-1 → 16. Une coupure du réseau (22:31 → 23:27, reprise par la session de groupe). Date dure
    tenue (fusion le 26/11, D-L7B-5). Rituel : aucune demande neuve à B chez A, C et D.
  - **h — suite de STORY-1124 (27/11, D-L7B-12) — faite** : les pièces du dépôt d'une déclaration au fonds du client (← D,
    STORY-335, servie côté GED). Forme (1) : le fait `fiscal.depot.piece-archivee` v1 (proposé à D) et une route de
    service du fiscal d'où la GED tire les octets (D-1124-14). **document-service #42** (`8f9040d` sur `dev`) ; **catalogue
    #88** (`e528afc`, `ged` 1.11.0) ; contrat annoncé avant la fusion (stories #1014, `dc05d12`). Livrable → copie
    `DECLARATION_FISCALE`, accusé → `ACCUSE_DEPOT` (plan 2026.3), validation du client rattachée sans copie ;
    `ged_pieces_fiscales` (unique sur obligation + version + nature) ; attentes nommées ; formats du fiscal (XLSX, JSON,
    XML sans lecture ; le scellé ne l'attend pas) ; `GET …/ged/cabinet/dossiers/{dossierId}/pieces-fiscales`. Node 24 :
    121/121 suites (1 448), e2e 224/224 ; Node 25 : e2e 224/224 ; mutations 23/23 ; pile `grp-b` neuve 42/43 (le KO, une
    assertion du script : la reprise voulue du dossier, D-1124-26). Verrou 01:08 → 01:17, 01:25 → 01:27. Fiche D-1124-13 →
    26. Recette de l'Atelier non rejouée (D-1124-24). **→ D** : le fait et la route à écrire tels quels (« Réponses ») ;
    **→ C** : information (le fiscal portera la route et le fait de D).
  - **i — sixième suite de STORY-979 (27/11, D-L7B-13) — faite** : `comptabilite` 0.6.0 recopié au catalogue avec `ged`
    1.11.0 depuis `prospera-stories@c926f55` (← C, STORY-338, servie ; code fusionné : comptabilite #21) ; **catalogue
    #88** (`e528afc`) ; annonce stories #1018. `manifestes:garde` verte (48) ; 71/71 par chemin. Fiche D-979-41 → 42.
    **Information** : la demande de STORY-1124 à C est servie par C (comptabilite #21, `dev` `58803f5`, schéma
    `comptabilite.facture.desinscrite` copié à l'octet de `e51c4d5`) ; la recopie de l'octet de C dans la GED (le même
    texte) reste à la prochaine story de B sur `document-service`.
  - **12 — STORY-1130 (27/11) — faite** : effacer le dossier de démonstration à la fin d'un essai (D-1082-10 refermée).
    **dossier-service #60** (`a1bf7fa`, `653a70b` sur `dev`) ; **catalogue #89** (`14c644d`) ; contrat annoncé avant la fusion
    (stories #1021, `da2dc7f`). `POST /api/v1/instance/dossier/{organisationId}/effacement` (moteur seul, essai seul,
    `effacement-c13-*@1` copiés à l'octet et jugés par le schéma copié) efface TOUT ce que le service tient de
    l'organisation (plan gardé par un invariant sur tous les schémas, journal par le pilote, outbox par `payload.orgId`,
    personnes orphelines ; `DEJA_EFFACE` au rejeu) ; au catalogue, `dossier` est **propriétaire du socle** de chaque essai,
    en tête, à la route que le moteur fixe et à l'adresse de **`SOCLE_SERVICES`** (aucun certificat sans lui ; un plan ouvert
    avant la livraison le gagne). **← C (STORY-564 → 340) servie** : paquet fiscal `e68ae10` / `d620df8b…` en LF,
    `.gitattributes` `-text` (« Réponses »). Node 25 : dossier e2e 405/405 ; Node 24 : dossier 120/120 suites, catalogue
    106/107 (suite non touchée, verte seule) ; mutations 20/20 et 9/9 ; pile `grp-b` neuve 24/24 (certificat signé nommant
    `dossier`, 22 enregistrements, 671 ms). Verrou en quatre passes courtes (02:41 → 03:08). Fiche D-1130-1 → 15. Rituel :
    aucune demande neuve à B chez A, C et D (la mise à jour 340 de C transmise par la session de groupe, servie ici).
  - **12 bis — STORY-1137 (27/11) — faite** : les modules s'ouvrent dans l'essai (ticket de 1116, refermé). **dossier-service
    #61** (`2f6e058` sur `dev`), **catalogue #90** (`be072bc`, `3454f13`, `12c4c84`), **BFF #47** (`7ac4db4`), **recette #38**
    (`e83c737`, `7999caf`) ; contrat annoncé avant le code (stories #1027, `cf8e2c5`). L'image du catalogue porte les cinq jeux
    publiés ; `POST /essais` accepte `installation` (modules, référentiels) : l'offre, puis un plan du moteur avant l'import du
    jeu et l'invitation, l'issue gardée (`essai-prospect` 1.3.0) ; le BFF relaie ; la garde de dossier ne lit pas le KYC dans
    l'essai (Q-D-17) ; la pile lève `dossier-essai`, `balance-essai`, `bilan-essai`. Node 25 : catalogue 1 802/1 804 (3 rouges
    connues), BFF 759/759 et 309/309, recette 195/195, dossier acces 53/53 et e2e 14/14 ; mutations 23/23, 15/15, 9/9, 6/6 ;
    Node 24 : dossier 120/120 (1 955), catalogue 1 821/1 822 (le rouge corrigé) ; pile `grp-b-recette` neuve depuis `origin/dev` :
    `modules-dans-l-essai` 4/4, `cinq-essais` 6/6 (cinq prospects lisent chacun son jeu sans KYC, 60 lectures croisées refusées ;
    pile ≤ 4,0 Gio). Verrou 04:25 → 08:23 (passe figée sur son relevé de mémoire, piège ; coupée à la demande de la session de
    groupe), 08:35 → 08:44, 08:48 → 08:58. Fiche D-1137-1 → 16. Q de D-1137-3 (« Questions »). Rituel : aucune demande neuve à B
    chez A, C et D.
  - **k — septième suite de STORY-979 (27/11, D-L7B-15) — faite** : le droit `fiscalite:declaration:regler` chez auth (← C,
    STORY-342, servie). **auth #52** (`d037506` sur `dev`) ; contrat annoncé avant la fusion (stories #1038, `df5f813`).
    `TenantPermission.FISCALITE_DECLARATION_REGLER`, libellé « Rapprocher le règlement d'une déclaration fiscale », **dans
    le jeton** (exception à STORY-960 : la garde fiscale décide sur `perms[]`, sa double lecture ne lit pas
    `droitsHorsJeton` ; borne 42 ≤ 44) ; à `CAB_ASSOCIE` et `CAB_COLLABORATEUR`, jamais à l'archiviste ; catalogue 168
    codes. Node 25 : 408/408 par chemin, complète 1 468 passés (4 suites rouges connues), e2e 271/273 (deux rouges aussi
    sur `dev`) ; jeton signé d'un collaborateur : `preparer` et `regler` ; 5/5 mutations. Sans Docker, verrou non pris.
    Fiche D-979-43 → 49. **Pas fait (défaut de C)** : le manifeste `declarations` garde ses codes `declarations:*` (→ C,
    « Demandes »). Rituel : demande permanente de C (342) de recopier le paquet fiscal `4959061a` dans `dossier-service`,
    ouverte, à la prochaine story de B sur ce dépôt.
  - **13 — STORY-1131 (27/11) — faite** (premier incrément des restes d'EPIC-145 → 147) : l'Administration exporte, module par
    module, dans tout état (`ESSAI_TERMINE` compris). **catalogue #91** (`4d01a70` sur `dev`), **auth #53** (`c6b8e2b`) ; contrat
    annoncé avant la fusion (stories #1041, `71a3245`). `GET /api/v1/administration/{org}/exports/{module}` (détenteur de
    `instance:donnees:exporter`, état publié ≠ `NON_INSTALLE`, le module appelé à sa route du manifeste sous le jeton du moteur,
    relayé) ; l'export C13 du module `instance` servi (D-1128-9 : `import`, `effacement` jamais appelés, `sante`, `migrer` →
    STORY-1133) ; `droitsEffectifs` : `fiscalite:*` ouvert par `declarations` (D-979-47, côté catalogue) ;
    `instance:donnees:exporter` à `CAB_ASSOCIE` et `DIST_DG` ; copies `contrats-instance-v1.1`. Interrupteurs et `config` →
    STORY-1135 (D-1128-10, D-1131-4). BFF inchangé. Node 25 : catalogue 1 849/1 850 (3 rouges connues), auth 1 469/1 470 (4
    connues) ; mutations 17/17 et 3/3 ; **Node 24, étage `verification` complet du catalogue : 111/111 suites, 1 867** (rejoue
    `12c4c84` de 1137 : vert) ; pile `grp-b-recette` neuve depuis `origin/dev` : `modules-dans-l-essai` 4/4 et la preuve ad hoc
    (l'associée de l'essai exporte `balance` et `instance`, 200 ; `stock` 403 `MODULE_NON_INSTALLE` ; un autre essai 403).
    Verrou 13:34 → 14:06. Fiche D-1131-1 → 10. Rituel : aucune demande neuve à B chez A, C et D.
  - **j — deuxième suite de STORY-1124 (27/11, D-L7B-14) — faite** : les deux faits proposés sont publiés, l'aller-retour
    GED ↔ vrai fiscal joué (← D, après fiscal #89). **document-service #43** (`f6c00d6` sur `dev`) ; annonce stories #1037
    (`c82795a`). Octets vérifiés : `fiscal.depot.piece-archivee` = `dae6a10` du fiscal (`51838a86…`),
    `comptabilite.facture.desinscrite` = `58803f5` de C (`86a50e6f…`), ceux des copies de la GED ; `ORIGINE` nomme les
    producteurs, garde-fou au test ; manifeste `ged` 1.11.0 (deux commentaires, catalogue non touché). **Défaut révélé et
    corrigé** : le groupe `ged.fiscal` relisait un message en échec sans pause (162 appels au fiscal en 111 s, jusqu'à son
    429) ; il attend désormais 1 → 30 s (D-1124-34 ; 7 appels en 66 s). Pile `grp-b` neuve avec le vrai fiscal (image depuis
    l'archive de `origin/dev` de C), jeton de service né dans la pile : **32/32** (classeur et accusé rangés au fonds de la
    période, octets relus, rejeu par le relais et trois fois le message : une copie ; 401, 502 `ORIGINAL_ALTERE`, 404 ;
    Karapace : un seul schéma). Node 24 : unitaires 121/121 suites, 1 450 passés (5 ignorés), e2e 17/17 suites, 224/224 ; mutations 6/6 et 5/5. Verrou 10:17 → 12:26 (passe
    figée, piège), 12:26 → 12:40, 13:19 → 13:34, 14:06 → 14:11 (Node 24). Fiche D-1124-27 → 36. **→ D** : « Réponses » et une
    demande non bloquante (le limiteur sur la route de service).
  - **14 — STORY-1132 (27/11) — faite** (premier incrément d'EPIC-150) : **un paiement ouvre la licence, le suivant la
    prolonge**. **centrale-service #2** (`75977de` sur `dev`) ; contrat annoncé avant le code (stories #1047, `1682f33`).
    « Signée » = la mécanique de 955 (clé d'exécution `centrale`, JWS EdDSA, compteur par clé ; même famille que le
    certificat d'effacement de 1130 ; clé de test seulement), vérifiée hors ligne par l'agent (D-1132-1). La centrale reçoit
    `paiement.abonnement.echeance.encaissee` dans la section `faitsDePaiement` du contact de l'agent de la **plateforme**
    (AD-25 ; `PLATEFORME` seule, sinon 403), le lit selon les règles du catalogue, dédoublonne, garde, acquitte ; le parc
    dit quelle organisation une instance sur site sert (hébergée ⇒ aucune licence, AD-19) ; ouvrir : `ABONNEMENT`,
    `preavisJusquau` = fin de la période payée + 30 j ; prolonger : le maximum, jamais raccourci ; perpétuel sans validité ;
    licence réémise et inscrite au contact suivant. Paiement et auth inchangés (aucun fait neuf, aucune route
    authentifiée : D-1132-11) ; fixture produite par le code de paiement. Node 25 59/59 ; mutations 18/18 ; Node 24 59/59 ;
    pile `grp-b` 14/14 (l'agent passe de la n° 2 à la n° 10 en 16 s, puis à la n° 15 prolongée, même numéro qu'à la
    centrale ; rejeu sans effet ; 403). Verrou 14:38 → 14:40. Fiche D-1132-1 → 13. **Reste nommé** (fiche) : le relais par
    l'agent de la plateforme (STORY-1133), packages et dépendances, sanctions, perpétuel et échelonné, envoi au DSI,
    alerte J-7, remise aux espaces. **⚠ À placer avant STORY-1133** : la clé de test `centrale-test-2026` des vecteurs de
    la plateforme expire le **2027-01-01** (la centrale de simulation refuse alors de démarrer, et les tests qui vérifient
    une licence après cette date rougissent) : publier de nouveaux vecteurs dans `prospera-plateforme` (part « moteur » de
    B) avant le 08/01. Rituel : aucune demande neuve à B chez A, C et D.
  - **15 — STORY-1133 (27/11) — faite** : **l'interface de l'agent publiée**, et des vecteurs de test qui n'expirent plus en
    silence. **Vecteurs d'abord** (bloquant de 1132) : **plateforme #43** (`b98d1d0`, étiquette **`vecteurs-v2`** : clés de
    test `centrale-test-2026-2036`, `ci-test-2026-2036`, 2026-01-01 → 2036-01-01, générées par le script, validité longue et
    fixe, D-1133-1), **centrale #3** (`a790a46`), **agent #2** (`5998597`) ; **garde des 60 jours** dans les trois dépôts (heure
    du système, exprès ; hors la clé d'un vecteur `CLE_HORS_VALIDITE`). Seuls centrale et agent épinglent ces vecteurs (recherche
    sur tout le poste et les dépôts non clonés) : aucune demande à C ni D. **Puis l'interface** : **plateforme #44** (`c481f00`,
    étiquette **`contrats-agent-v1`** : `contrats/agent/`, le contact et les routes de l'exécuteur), **centrale #4** (`9942cf1`,
    le contact jugé par la copie du contrat), **agent #3** (`ea634af`, **le relais réel** : l'exécuteur de la plateforme consomme
    `paiement.abonnement.echeance.encaissee`, le contact relaie, les acquittements reviennent par le volume) ; contrat annoncé
    avant le code (stories #1051, `e791a31`). Node 25 : plateforme 697/697, centrale 74/74, agent 78/78 ; mutations 7/7, 8/8,
    5/5, 4/4, 5/5, 23/23 ; Node 24 (étage `verification`) ; pile `grp-b --profile relais` **9/9** : un fait produit par le code de
    paiement, publié sur Kafka, est acquitté en 15 s et ouvre `fiscalite` sur site en 29 s (licence n° 16), rejeu sans effet.
    Verrou 15:31 → 15:36. Fiche D-1133-1 → 13. `sante` et `migrer` d'`instance` : pas ici (D-1133-11 : `migrer` → STORY-1135,
    `sante` → la supervision d'EPIC-148). Rituel : aucune demande neuve à B chez A, C et D.
  - **18 — STORY-1136 (27/11) — faite** (la remplaçante de STORY-1116, D-L7B-3 ; ← D, STORY-1066, D-1066-13 (3)) :
    **l'avoir émis réduit la Créance de sa facture**. **paiement #127** (`0067c2c` sur `dev`) ; contrat annoncé avant la
    fusion (stories #1052, `f836480`) ; manifeste `paiement` **1.3.0** (stories #1055, `b7eb9a8`) recopié au **catalogue #92**
    (`480c445`). Consommateur de `facturation.avoir.emis@1` (groupe `paiement-avoirs`, clé `avoirId`) ; registre des avoirs
    en ajout seul, sommé au seul lieu des restants : reste dû = origine − avoirs − encaissements, le montant d'origine figé ;
    au-delà, l'argent reçu devient le trop-perçu (crédit du tiers de cette version) ; écriture d'argent tracée
    (`CREANCE_REDUITE_PAR_AVOIR`), état absolu cause `AVOIR`, `avoirsMineur` facultatif (BACKWARD) ; un avoir avant sa
    Créance est compté à la naissance (D-1136-4). La licence de 1132 n'est pas touchée (D-1136-10). Les deux e2e rouges sur
    `e2be149` réparés (MNV-957, MNV-965). Node 25 e2e 386/386 ; mutations 21/21 ; Node 24 354/354 suites ; pile `grp-b` :
    recette 35/35 (reste dû réduit en 3,2 à 3,7 s, crédit du tiers 50 000), conformité 29/29 (10 livraisons simultanées ⇒ 1
    réduction), `test:schemas` 17/17. Verrou 15:38 → 15:55. Fiche D-1136-1 → 11. **→ D** : « Réponses ». Rituel : aucune
    demande neuve à B chez A, C et D.
  - **16 — STORY-1134 (27/11) — faite** (premier incrément d'EPIC-149) : **l'instance garde la confiance, coupée de Money
    Vibes**. **plateforme #45** (`ed51833`, étiquette **`contrats-agent-v1.1`**), **centrale #5** (`205e71b`), **agent #4**
    (`7d7c087`, `agent-0.3.0`) ; contrat annoncé avant le code (stories #1058, `f53e359`). États de confiance nommés sur
    l'horloge scellée depuis le dernier contact vu (`NORMAL`, `SILENCE` à 7 j, `GEL` à `gelApresJours`, `RECUL_LOCAL`) et
    matrice ouvert / fermé publiée (`etats-de-confiance.json` : en gel, ni installation ni mise à jour ; le travail quotidien
    jamais fermé) — **STORY-1135 la lit** ; contact préparé (compteur, empreinte chaînée avec un aléa) ; miroir qui n'avance
    que (`AGENT_MIROIR`) et recul local ; centrale témoin (`409 CONFIANCE_EN_ANOMALIE` sur recul, bifurcation, recul local) ;
    rotation et révocation sans appel (certificats de clé et fichiers d'urgence par le dépôt) ; **numéros d'heure de
    référence par clé** (défaut trouvé : la rotation de la clé aurait été refusée). Node 25 : plateforme 709/709, centrale
    89/89, agent 103/103 ; mutations 9/9, 10/10, 30/30 ; Node 24 vert ; pile `grp-b` **21/21** (centrale coupée, +31 j par
    `/simulation/horloge` ⇒ gel sans rien fermer du travail quotidien, urgence déposée hors ligne, gel levé au premier
    contact, jumeau vu en bifurcation). Verrou 18:41 → 18:45. Fiche D-1134-1 → 14 ; reste nommé (ré-ancrage, prolongation,
    `instance.etat.modifie` et bandeau de gel, consentements, ré-émission sous la remplaçante). Rituel : aucune demande neuve
    à B chez A, C et D (la demande permanente de C, paquet fiscal dans `dossier-service`, attend la prochaine story de B sur
    ce dépôt). Coupure réseau (ENOTFOUND) pendant la story, reprise sans perte.
  - **l — suite de STORY-1130 (27/11, D-L7B-16) — faite** : le paquet fiscal Togo 2026 recopié à l'octet dans
    `dossier-service` (← C, STORY-564 → 344, servie). **dossier-service #62** (`9541fad` sur `dev`) : balance-service
    `origin/dev` **`a931877`** (#177), sha256 LF **`c29155550f66b25f90f806dbc24f23fda453dbd8e9f6ec69e2904fb800d0937c`** (remplace
    `d620df8b…`), vérifiée sur le fichier, le blob indexé et `origin/dev` après fusion ; `.gitattributes` `-text` inchangé ;
    empreinte reportée dans `paquet-fiscal.util.ts`. Ajouts seulement (`reglement` : versement, ordre, canaux, quittance ;
    `penalites`), lus par fiscal-service ; `_meta.consommateurs`, `acomptesProvisionnels` et `depot` intacts : aucun contrat
    touché. Node 25 : `src/modules/portefeuille` 7/7 suites, 136 tests ; lint des fichiers touchés, `nest build` 0 ; mutation
    (ancienne empreinte) 13 rouges ; `registre-pays.coherence` rouge à l'identique sur `dev` (piège connu). Sans Docker,
    verrou non pris. Recopie permanente pour le lot 8 (D-L7B-16).
  - **17 — STORY-1135 (27/11) — faite** (premier incrément d'EPIC-151) : **mettre à jour sans peur — essayer, promouvoir,
    revenir**. **plateforme #46** (`fe278b6`, étiquette **`contrats-agent-v1.2`**), **centrale #6** (`010bdca`), **agent #5**
    (`b40d965`, `agent-0.4.0`) ; contrat annoncé avant le code (stories #1067, `2c74384`). Une version = un manifeste signé
    par une clé de CI, diffusé (`manifeste-version@1`) ; la centrale le vérifie et le publie, vise une cible et la fenêtre du
    DSI (`fenetreDSI` dans l'état voulu), rend le manifeste au contact qui porte `miseAJour` et garde son rapport (routes
    d'opérateur de simulation) ; l'agent joue un **plan enregistré** par `docker compose` (essai à côté du réel, migrer en
    conteneur dédié, santé, réel dans la fenêtre du DSI, pas deux promotions en 7 jours sauf correctif, interrupteurs
    allumés, retour automatique aux empreintes de la précédente, `AVEC_PERTE` ⇒ arrêt et alerte), **rien en gel ni en recul
    local** (matrice de 1134), `GET /promotion`. Node 25 : plateforme 731/731, centrale 100/100, agent 139/139 ; mutations
    9/9, 10/10, 35/35 ; Node 24 vert ; pile `grp-b` **33/33** (1.2.0 malade dans le réel ⇒ revenue à 1.0.0 saine ; 1.1.0
    promue ; 1.3.0 bloquée `MISE_A_JOUR_FERMEE` en gel, le réel inchangé). Verrou 19:34 → 19:51, 20:13 → 20:14. Fiche
    D-1135-1 → 16. **Interrupteurs et `config` de l'état publié** : nommés pour plus tard (D-1135-11 : sur site, aucun
    interrupteur ne reste éteint ; la source est la partie A avec la variante plateforme ; D-1135-12 : `config` attend un
    consommateur) ; **`migrer` du module `instance`** : pas servie (D-1135-6, le `migrer` de l'agent est le point d'entrée de
    l'image). Reste nommé (fiche) : CI de publication et `cosign`, tirage des images, retour choisi par le DSI, commandes
    d'AD-37, sauvegarde avant promotion, verrou côté partie A, variante plateforme. Rituel : aucune demande neuve à B chez A,
    C et D. Écart : `@prospera/signature` reste en 0.1.0 (épinglée par `point-de-decision`).
  - **Lot 7 de B fini (27/11), lot 8 en attente du lancement par l'utilisateur** (`PLAN-LOT-8-2026-11-27.md` : un groupe qui
    a fini son lot 7 s'arrête et attend). Les n° 1 → 18 et les demandes « a » → « l » sont faites.

### Lot 6 (ouvert le 2026-11-24)

- **Plan** : `PLAN-LOT-6-2026-11-23.md` §5 (validé le 23/11) : B tient le **BFF** (`admin-panel-service`), la
  **recette**, le **catalogue**, **auth**, **kyc** (neuf pour B) et la **plateforme** (hors dossiers de C et D) ;
  **balance (cahiers) et la comptabilité passent à C** (D-L6-1). ~~bilan~~ : **`prospera-bilan-service` passe à D**
  (amendement du 24/11 au soir, D-L6-5, stories #815 ; D prend STORY-1074 → 1078) — passation écrite (« Passations »). Ordre : **1080, 1112, 1113, 1114, 1103, 1115,
  1116** ; 1112 → 1116 réservés par le plan, fiches écrites juste avant de coder. Une sous-session neuve par story. Même
  poste que D (1065 → 1071), même verrou Docker.
- **Ouverture** : la session de B du 19/11 s'était arrêtée au milieu de 1080 (recette non committée, verrou « B
  STORY-1080 03:27 » orphelin) ; le verrou a été **rendu le 24/11 par la session de groupe** (aucune pile `grp-b` ne
  tournait). Checkouts constatés : `admin-panel` sur `MNV-1081`, catalogue sur `MNV-978`, auth sur `MNV-1083`, balance
  et bilan sur `MNV-1080` — **toutes fusionnées** ; `bilan-service` garde ses deux brouillons du 15/11.
- **Avancement** :
  1. ~~STORY-1080~~ : **catalogue #67** (`fddfa7d` sur `dev`), **admin-panel #38** (`7c85076`), **recette #27**
     (`a6da2ea`), après balance #159 et bilan #182 (19/11) ; contrats annoncés avant la fusion (stories #728, #764).
     Le cabinet installé par le moteur : six vérifications `VERT` par `POST /installations`, aucun jeton posé à la
     main ; **AP-55 débloquée** — la console lit l'état publié d'une organisation (route de la console au catalogue,
     `org:read`, D-1080-14 ; relais typé au BFF, D-1080-15) et installe par les relais du BFF (preuve : la recette).
     **Recette croisée complète sur pile neuve : 11/11 suites, 142/142 tests, 1 160 s**
     (`cabinet-moteur` 11/11). Verrou pris à 02:00, rendu à 03:26 ; aucun conteneur, volume ni réseau
     `grp-b` ne reste.
  - **Trois demandes reçues le 24/11, hors des lignes du plan** (**servies par STORY-979**, ci-dessous) (« Réponses ») : D (1065) `facturation:parametres:modifier`
    au `DAF` et la recopie du manifeste `facturation` ; C (1087) le rôle `CAB_ARCHIVISTE` et les droits `ged:*` des
    rôles du cabinet dans auth, puis la recopie du manifeste `ged` 1.1.0 après la fusion de C. Toutes dans auth et le
    catalogue, sans Docker : **une story neuve de la plage de B** (le dernier identifiant libre, **STORY-979**, vérifié
    libre sur `main` et dans les PR ouvertes le 24/11, non réservé ici), **à placer par la session de groupe**
    (recommandé : après 1112, avant 1113 ; la recopie de `ged` attend la fusion de 1087).
  2. ~~STORY-979~~ : **auth #48** (`c0f6243` sur `dev`), **catalogue #68** (`d7e67f1`) et **#69** (`b75e34b`) ;
     contrat annoncé avant la fusion (stories #777, amendé par #778). Placée **avant 1112** par la session de groupe
     (§1.1 : une demande adressée à B passe avant la story suivante ; D-979-1, contre la proposition de 1080).
     - Auth : `facturation:parametres:modifier` au `DIST_DAF` seul (`AJOUTS_A_L_ANNEXE_B`) ; les sept `ged:*` du
       cabinet selon la matrice §2.3 (associé : fonds, pièces, sensibles ; collaborateur : pièces) et le **rôle neuf
       `CAB_ARCHIVISTE`** (les sept, rien d'autre ; partiel ; attribué, jamais par défaut). Hors du jeton ; catalogue
       164 codes (24 + 140), borne inchangée.
     - Catalogue : `facturation` recopiée (`droits[6]`, version 1.0.0 gardée par la source : D-979-7), puis **`ged`
       1.1.0** après la fusion de C, dans la même story (D-979-8) ; `manifestes:garde` verte (48).
     Node 25 : auth 38 suites 677/677, complète 1 445 passés (4 suites rouges connues), câblage vert (binding doublé) ;
     catalogue 1 597 passés (3 connues) ; 12/12 mutations. **Sans Docker** (D-979-9) : verrou non pris.
  4. ~~STORY-1112~~ : **catalogue #70** (`706f1b8` sur `dev`), **admin-panel #39** (`3071886`) ; contrat annoncé
     avant la fusion (stories #786). **AP-57 débloquée** : la console ouvre, suit, prolonge, signe un essai, reprend
     l'import du jeu, efface et lit le certificat, par le BFF.
     - Catalogue (D-1112-1, même solution que D-1080-14) : `GET /essais` (liste, prospect lu dans sa naissance
       d'essai, par fin, 200 au plus) et `GET /jeux-demonstration` (`org:read`) ; contrat `essai-prospect` 1.1.0.
     - BFF : huit routes sous `/api/v1/admin/essais`, projetées champ par champ (ni `detail`, ni identifiant
       d'opérateur) ; `POST /admin/essais` enchaîne le jeu du métier (choisi par le BFF, D-1112-4), la naissance et
       l'ouverture ; refus par leur code (liste fermée par statut) ; `UPSTREAM_ESSAI_TIMEOUT_MS` (D-1112-7) ; **garde
       des noms de schéma uniques posé** (D-1112-8, piège de 1084).
     Node 25 : catalogue 1 607 passés (3 suites rouges connues), e2e 5 rouges à l'identique ; BFF 604/604, e2e 247/247 ;
     mutations 7/7 et 13/13. **Pile `grp-b`** (ESSAI, vrai auth, vrai catalogue) : **38/38 contrôles**, ouverture
     201 en 8,2 s. Verrou pris à 09:58 (après D-1066), rendu à 10:07 ; aucun conteneur, volume ni réseau `grp-b` ne
     reste.
  - **Reçue le 24/11, hors des lignes du plan : → B de D (STORY-1066)** — le droit `facturation:avoir:valider` au
    `DIST_DAF` (auth, hors du jeton), la recopie du manifeste `facturation` 1.1.0 depuis prospera-stories `24049e4`
    (catalogue), et le consommateur de `facturation.avoir.emis@1` dans `paiement`. Placée par la session de groupe :
    (1) et (2) en **suite de STORY-979** (ci-dessous), (3) en story neuve **après les sept stories du lot 6**
    (D-979-14).
  5. ~~Suite de STORY-979~~ (24/11, placée après 1112, avant 1113 ; aucun identifiant neuf : D-979-10) : **auth #49**
     (`b49d8ab` sur `dev`), **catalogue #71** (`de988b1`) ; contrat annoncé avant la fusion (stories #789). Entrée du
     tracker rouverte puis refermée.
     - Auth : `facturation:avoir:valider` (« Valider un avoir au-delà du seuil ») au `DIST_DAF` seul
       (`AJOUTS_A_L_ANNEXE_B`), hors du jeton ; catalogue 165 codes (24 + 141), borne inchangée, `dv` inchangé.
     - Catalogue : `facturation` 1.1.0 recopiée depuis `prospera-stories@24049e4` (sha256 vérifié) ; ses huit droits =
       la section `facturation` d'auth ; `manifestes:garde` verte (48).
     Node 25 : auth 36 suites 592/592, complète 1 448 passés (4 suites rouges connues) ; catalogue 1 607 passés (3
     connues) ; 5/5 mutations. **Sans Docker** (D-979-15) : verrou non pris.
  - ~~Demande ouverte~~ **Servie le 27/11 par STORY-1136** (paiement #127, `0067c2c`) : le consommateur de `facturation.avoir.emis@1` dans `paiement`
    (point (3) de D, STORY-1066 ; D-979-14) : une **story neuve**, placée par la session de groupe **après les sept
    stories du lot 6** (1080, 1112, 1113, 1114, 1103, 1115, 1116), sous un **identifiant neuf réservé à l'écriture de
    sa fiche** (au-delà de la marque haute ; la plage de B 930 → 979 est épuisée). Aucun identifiant n'est réservé ici.
    Charge : « ⚠ Contrats » de D (STORY-1066) ; topic `facturation.avoir.emis`, Créance `(FACTURE, factureId)`,
    `montantTtcMineur`, rejeu sur `avoirId`, crédit du tiers au-delà du reste dû ; preuve sur pile. **Seule, et après
    le retour de `paiement`** (prêté à D pour STORY-1073 le 24/11, voir « Passations ») : elle n'est plus groupée
    avec les comptes d'encaissement, que D publie lui-même dans 1073. **`paiement` est rendu le 25/11** : placée par la
    session de groupe après STORY-1116 et la troisième suite de STORY-979 (recopie de `facturation` 1.2.0 et `paiement`
    1.1.0, ci-dessous) ; tenir compte de la signature `publier(resultat, entree)` d'`EcritureDArgent` (1073).
  6. ~~STORY-1113~~ : **catalogue #72** (`45971cf` sur `dev`), **admin-panel #40** (`25aed19`, `dcd76df`) ; contrat
     annoncé avant la fusion (stories #791, amendé par #794). **AP-56 débloquée** : la console fait naître au réel,
     met en service avec les membres de l'essai, tient les sorties de l'essai, par le BFF.
     - **La console parle aux deux espaces** (D-1113-1) : `CATALOG_ESSAI_SERVICE_URL`, `AUTH_ESSAI_SERVICE_URL`
       (facultatives, défaut : le réel) ; les essais de 1112 et les sorties vont à l'essai, la naissance au réel et la
       mise en service au réel ; un coupe-circuit par catalogue. Le jeton de l'opérateur vaut dans les deux espaces :
       condition de déploiement (D-1113-2, question à l'architecte ci-dessous).
     - BFF : `/admin/naissances` (identité reprise de l'essai), `/admin/mises-en-service` (membres de l'essai invités,
       sans les comptes du jeu ; `…/invites` les montre avant le geste), `/admin/sorties-essai` (liste blanche,
       vérification, interceptions). Catalogue : la vérification pour la console, sans journal (contrat 1.2.0).
     - **D-1113-10, trouvé par la preuve** : l'enveloppe d'erreur du BFF ne garde que `code` et `details` ; les
       précisions des refus vont dans `details`, et le relais du moteur d'installation (917, 1080) est corrigé de même.
     Node 25 : catalogue 1 612 passés (3 suites rouges connues) ; BFF 670/670, e2e 257/257 ; mutations 3/3 et 25/25.
     **Pile `grp-b` à deux espaces** (deux auth, deux catalogues, BFF) : **47/47 contrôles**. Verrou pris à 11:04,
     rendu à 11:11 (correction de D-1113-10), repris à 11:19, rendu à 11:22 ; aucun conteneur, volume ni réseau `grp-b`
     ne reste.
  7. ~~STORY-1114~~ : **admin-panel #41** (`3a5f5ef` sur `dev`) ; contrat annoncé avant la fusion (stories #798).
     **AP-59 débloquée** : la console lit le métier dans l'annuaire et la fiche, filtre la liste par métier, lit les
     métiers et change celui d'une organisation, par le BFF.
     - **BFF seul** (D-1114-1) : auth sert tout depuis STORY-171 (`vertical` en liste et en détail, `?vertical=` validé
       contre le référentiel, `GET /admin/verticaux`, `PATCH …/vertical`) ; le catalogue et les naissances ne servent pas
       le métier de l'annuaire. L'annuaire est le réel : pas de second espace ici (D-1114-2 ; le métier d'un prospect en
       essai est dans `GET /admin/essais`, 1112).
     - BFF : `vertical` dans la ligne et l'identité, filtre relayé ; `GET /admin/verticaux` (`org:read`) et `PATCH
       /admin/orgs/{orgId}/vertical` (`entitlement:grant` ; chemin des actions d'une organisation au BFF, D-1114-3) ;
       refus `VERTICAL_INCONNU`, `VERTICAL_REQUIS` (400 ; la liste rendait 503), `VERTICAL_ROLES_INCOMPATIBLES` (409,
       `details.roles`). **Aucun contrôleur ni fournisseur neuf** (D-1114-4) : les routes vont à `AdminRolesController`
       (monté sur `admin/`) et `AdminOrgActionsController`.
     Node 25 : BFF 700/700, e2e 278/278 ; mutations 13/13. **Preuve sans Docker** : e2e avec le vrai client d'auth en
     HTTP contre une doublure qui rend les corps **produits par le code d'auth** `origin/dev` `b49d8ab` (filtre
     d'erreurs, services, DTO ; fixtures `test/fixtures/auth-metier/`) ; verrou non pris.
  9. ~~STORY-1103~~ : **kyc #29** (`9cef9cb` sur `dev`), **admin-panel #42** (`c451b17`) ; contrat annoncé **avant le
     code** (stories #805, AC-1). **`kyc.correction.requested@1` publié** (outbox, schéma
     `contrat/schemas/kyc.correction.requested.json`, BACKWARD) ; **AP-62 débloquée** (« Réponses » : → A).
     - **`kyc-service` constaté le 24/11** : `origin/dev` = **`d4932c6`** (STORY-910, A) ; le checkout du poste était
       sur `dev`, un commit derrière (`de5e6d1`), propre ; branche `MNV-1103` partie d'`origin/dev`, `npm ci
       --ignore-scripts` (Node 25). Aucun piège propre à kyc dans le journal de A ; ceux du socle valent.
     - kyc : motif facultatif sur la marque d'une pièce (`motifRenvoi`, rendu au cabinet et à la console) ; `POST
       /admin/kyc/:orgId/request-correction` (`UNDER_REVIEW → PENDING_DOCUMENTS`, journal `RENVOI_CORRECTION`,
       `kyc.status.changed` + `kyc.correction.requested` dans une transaction ; 409 `RENVOI_SANS_PIECE_A_CORRIGER`
       refusé avant toute écriture) ; retour en revue quand toutes les pièces renvoyées sont remplacées (D-1103-2) ;
       texte du cabinet composé par kyc (D-1103-5) ; script du registre par `fetch`, sans dépendance neuve (D-1103-6).
     - BFF : corps facultatif de la marque, route `…/kyc/request-correction`, champs neufs du détail publiés (dont
       `reviewStatus`/`reviewedAt` de la pièce, servis depuis 128 et jamais publiés).
     - **L'e-mail au cabinet n'est pas dans un dépôt de B** (D-1103-1) : `prospera-expert-comptable` (tenu par
       personne) consomme les événements KYC et demande les messages à `prospera-notification-service` (D). Demande
       à D ouverte, D prévenu par message le 24/11 ; **l'AC-5 (mailhog) reste ouvert** avec elle.
     Node 25 : kyc unitaires 521 passés (4 suites rouges connues : binding natif, identiques sur `dev`), e2e 121/121 ;
     BFF 711/711, e2e 294/294 (doublure HTTP de kyc aux corps produits par le code de kyc de la story) ; mutations
     16/16 (kyc) et 8/8 (BFF) ; schéma validé contre l'événement produit (ajv) ; script du registre éprouvé contre un
     faux registre. **Sans Docker** (aucun module, dépendance ni Dockerfile ne change) : verrou non pris.
  10. ~~STORY-1115~~ : **recette #28** (`af13aac` sur `dev`) et **#29** (`b38b268`, défaut révélé par la recette) ;
     contrat annoncé avant la fusion (stories #808). **Le parcours « essayer, puis mettre en service » vert de bout en
     bout sur pile neuve.**
     - **Le second espace dans le profil de recette** (D-1115-1 → 5) : `auth-essai` (`127.0.0.1:3021`), `catalogue-essai`
       (`127.0.0.1:3023`), `kafka-essai`, `redis-essai`, levés à la demande ; aucune adresse du réel (garde) ; secret du
       moteur propre ; aucune sortie de messages ; le BFF à deux espaces. **Identité d'opérateur commune** (D-1113-2, choix
       par défaut gardé, question toujours ouverte) : la clé de signature des deux auth, tirée par le paquet dans
       `.recette/` (non versionné).
     - **Recette `essai-mise-en-service` 7/7** : essai ouvert par la console ; l'administratrice entre (premier membre
       **posé en base** : aucune route, ticket ci-dessous), invite un collègue, essaie sous un compte du jeu ; signé ;
       né au réel sous le même identifiant ; `balance` et `bilan` installés par le moteur (six `VERT`) puis **mis en
       service** (un vrai sous-ensemble, la limite de 1113 levée) ; les deux membres invités au réel sous leur identifiant
       d'essai, entrent par le lien reçu ; KYC approuvé par la console ; dossier créé ; `balance` et `bilan` ouverts.
     - **D-1115-12, trouvé par la recette** : 17 `read ECONNRESET` rougissaient quatre suites ; une connexion par appel
       (`connection: close`), PR à part — **cause non prouvée** (des coupures sont revenues avec l'en-tête, pendant la
       panne réseau du poste).
     - Recette complète sur pile neuve (images depuis `origin/dev`) : **8/12 suites, 135 tests verts, 12 rouges** —
       toutes des connexions du poste vers la pile coupées (`ECONNRESET`, « injoignable ») pendant la panne réseau du
       poste, aucune sur le second espace ; non relancée (D attendait le verrou). Unitaires 119/119 ; mutations 24/24. **Karapace** : `kyc.correction.requested@1`
       enregistré (id 1, BACKWARD), compatible ; témoin (champ neuf obligatoire) `INCOMPATIBLE`. Verrou pris à 15:47,
       rendu à 16:36, repris 16:38 → 17:05 et 17:07 → 18:20 (session coupée par la panne réseau) ; aucun conteneur, volume ni réseau `grp-b` ne reste.
  11. ~~Suite de STORY-1112 — le premier membre d'un essai~~ (`TICKET-BACKEND-premier-membre-d-un-essai.md`, D-1115-6 ;
     **placée par la session de groupe le 24/11, avant STORY-1116** et avant la démo du 15/01 ; aucun identifiant neuf,
     D-1112-10) : **auth #50** (`d69e34c` sur `dev`), **catalogue #73** (`0894425`), **admin-panel #43** (`911c450`),
     **recette #30** (`c99257a`) ; contrat annoncé avant la fusion (stories #833). Entrée du tracker rouverte puis
     refermée ; **ticket fermé**.
     - auth : la route d'invitation du moteur servie dans l'essai pour **le premier administrateur seul** (un membre
       `TENANT_ADMIN`, aucun autre administrateur actif) ; tout le reste 403 `ESPACE_D_ESSAI_REFUSE` avant le corps ;
       réel inchangé ; garde des droits et `permission.enum.ts` intacts (D-1112-11).
     - catalogue : l'essai invite son administrateur à l'ouverture, sous l'identité du moteur, **après la liste blanche
       de l'essai** (`INTERCEPTEE` sinon, journalisée), sous un identifiant tiré de l'organisation ; l'ordre rejoué
       reprend ; `invitationAdministrateur`, `identiteAdministrateur` (contrat `essai-prospect` 1.2.0 ; D-1112-12 → 15).
     - BFF : aucune route neuve ; le nom relayé, l'issue projetée (D-1112-16).
     - recette : **plus rien en base** (garde `recettes-sans-base`) ; la sortie de messages de l'essai tenue par la
       recette (`auth-essai` → `host.docker.internal:18026`, D-1112-17, D-1115-5 amendée).
     Node 25 : auth 46/46, e2e 3/3 (complète 1 464 passés, 4 suites rouges connues) ; catalogue 1 618 passés (3 connues),
     e2e 11/11 ; BFF 718/718, e2e 295/295 ; recette 137/137 ; **mutations 32/32**. **Pile `grp-b` neuve** (images depuis
     `origin/dev`) : `docker compose up` sain (catalogue et auth des deux espaces, BFF) ; **`essai-mise-en-service` 8/8
     sans aucune pose en base** ; recette croisée complète sur pile neuve 10/12 suites, 144 tests verts, 4 rouges sur deux read ECONNRESET poste ↔ pile prouvés par les journaux des services (le BFF a répondu 200 en 28 ms ; notification a servi 21 accusés puis la connexion s'est coupée), les quatre rouges de 1115 verts (atelier-balance, renvoi-du-lien, zone-franche, pile), facturation 7/7 et cabinet-moteur 9/9 rejouées seules sur pile neuve. Verrou pris à 20:17, rendu à 21:30 (construction des images, essai-mise-en-service, recette complète, deux rejeux) ; `down -v` à chaque fois ; aucun conteneur, volume ni réseau `grp-b` ne reste
  12. ~~Seconde suite de STORY-979~~ (24/11 au soir) : la demande de C (« Réponses » : ← C, STORY-1088 puis 1100),
     **placée par la session de groupe maintenant, avant STORY-1116** (aucun identifiant neuf, D-979-17, même patron
     que la recopie de `facturation` 1.1.0, D-979-10) : **catalogue #74** (`1aa17ae` sur `dev`) ; contrat annoncé
     avant la fusion (stories #843). Entrée du tracker rouverte puis refermée.
     - Catalogue : `ged` 1.1.0 → **1.3.0** et `comptabilite` 0.4.0 → **0.5.0** recopiés depuis
       `prospera-stories@f703671` (`a525d76` en est un ancêtre ; sha256 vérifiés) ; seuls ces deux manifestes changent ;
       `manifestes:garde` verte (48) ; le test de semis suit la version de `comptabilite`.
     - Auth inchangé : ses droits `comptabilite:*` et `ged:*` du cabinet sont ceux des manifestes ; les treize `ged:*`
       de l'assurance (depuis la 1.0.0) restent hors d'auth (D-979-19, « → C »).
     Node 25 : catalogue 1 619 passés (3 suites rouges connues) ; lint, build ; 2/2 mutations. **Sans Docker**
     (D-979-21) : verrou non pris.
  13. ~~STORY-1116~~ : **recette #31** (`29256bb`, `8d4d88c` sur `dev`) ; aucun contrat ne bouge (aucune annonce). Le
     catalogue n'a pas changé : rien n'a cassé sous cinq ouvertures parallèles (D-1116-6).
     - **Recette `cinq-essais`** : cinq cabinets prospects ouverts au même instant par la console, chacun intercepté dans
       SON essai hors liste blanche, puis invité par la sortie de l'essai au nom de SON cabinet ; les cinq
       administratrices entrent en même temps par leur lien (collègue, rôle, comptes du jeu, « en tant que ») ; **20
       couples** : aucun ne voit les membres, les comptes du jeu, les messages ni les destinataires d'un autre, et aucun
       geste de l'un ne change rien chez l'autre (« en tant que » un compte d'un autre 404, suspendre 404, relancer 409) ;
       contre-épreuve : une adresse administratrice d'un essai n'en tient pas un sixième (`REFUSEE`,
       `MEMBRE_EN_CONFLIT`) — **une adresse par essai**, à dire aux commerciaux.
     - **Essais à blanc** (D-1116-1, réponse à la question de 1115) : un prospect n'ouvrirait aucun module dans l'essai
       (jeu non chargé par le catalogue de l'essai de la pile, rien n'installe dans l'essai, gardes de balance et bilan
       au KYC) ⇒ `TICKET-BACKEND-modules-ouverts-dans-l-essai.md`, **à placer par la session de groupe avant le 15/01**.
     - **Mesures** : ouverture de chacun des cinq en parallèle **1,27 → 1,31 s** ; reprise 0,41 → 0,60 s ; entrée d'une
       administratrice 2,0 → 2,5 s. Mémoire (VM 7,6 Gio) : pile de base ≈ 2,0 Gio, **2,9 Gio** avec l'espace d'essai et
       les cinq essais ; recette complète **4,5 Gio au plus** (24 conteneurs). **La pile tient.**
     Node 25 : paquet 148/148 ; mutations 14/14. **Pile `grp-b` neuve** (images depuis `origin/dev`) : `cinq-essais`
     **6/6** ; recette croisée complète sur pile neuve (après la fusion ; dossier `4352ac3` et paiement `e2be149`, fusionnés par D pendant la story, reconstruits) **10/13 suites, 139 tests verts, 15 rouges** sur trois `read ECONNRESET` poste ↔ pile prouvés par les journaux des services (auth a servi `GET /users/me` 200 en 10 ms ; un dépôt de pièce KYC et une des cinq ouvertures ne sont **jamais arrivés** au service), les trois suites rejouées seules sur pile neuve vertes (`renvoi-du-lien` 8/8, `essai-mise-en-service` 8/8, `cinq-essais` 6/6). Verrou attendu de 00:09 à 00:31 (D, STORY-1073), pris à 00:31,
     rendu à 01:41 ; `down -v` à chaque fois ; aucun conteneur, volume ni réseau `grp-b` ne reste.
- **Clôture du lot 6 de B (2026-11-25)** — les sept stories du plan (§5) sont livrées, fusionnées en rebase, et leurs
  fiches sont `done` :

  | # | Story | Ce qui est vrai | Dépôts (PR) | Écran débloqué |
  |:--:|---|---|---|---|
  | 1 | STORY-1080 | balance et bilan servent leurs six vérifications ; la recette installe le cabinet par le moteur | catalogue #67, BFF #38, recette #27 (balance #159, bilan #182) | AP-55 |
  | 2 | STORY-1112 | le BFF relaie les essais d'un prospect ; **suite** : le premier membre d'un essai entre par de vraies routes | catalogue #70, #73 ; BFF #39, #43 ; auth #50 ; recette #30 | AP-57 |
  | 3 | STORY-1113 | le BFF relaie la mise en service, les sorties de l'essai, les naissances (deux espaces) | catalogue #72, BFF #40 | AP-56 |
  | 4 | STORY-1114 | le BFF relaie le métier des organisations | BFF #41 | AP-59 |
  | 5 | STORY-1103 | renvoyer un dossier KYC pour correction ; `kyc.correction.requested@1` publié | kyc #29, BFF #42 | AP-62 |
  | 6 | STORY-1115 | « essayer, puis mettre en service » de bout en bout sur pile neuve ; le second espace dans le profil | recette #28, #29 | — |
  | 7 | STORY-1116 | cinq essais simultanés sur la même pile, aucun ne voit les données d'un autre | recette #31 | — |

  **Hors des lignes du plan, servies pendant le lot** (demandes reçues, placées par la session de groupe, aucun
  identifiant neuf sauf 979) : STORY-979 et ses deux suites (droits de facturation et `ged:*` dans auth, rôle
  `CAB_ARCHIVISTE` ; manifestes `facturation` 1.0.0 → 1.1.0, `ged` 1.1.0 → 1.3.0, `comptabilite` 0.5.0 au catalogue :
  auth #48, #49 ; catalogue #68, #69, #71, #74) ; correctif de STORY-1084 (bilan #183, garde des noms de schéma) ;
  correctifs de STORY-483 et STORY-065 (bilan #184, #185 : remboursements plafonnés, version de la liasse rouverte).
  `prospera-bilan-service` est passé à D (D-L6-5) ; dossier et paiement, prêtés à D pour 1073, sont revenus le 25/11.

  **Ce qui reste ouvert à la fin du lot 6 de B** (dans l'ordre placé par la session de groupe) :
  1. **Troisième suite de STORY-979** : recopier `facturation` 1.2.0 et `paiement` 1.1.0 au catalogue (← D, 1073 ;
     placée juste après 1116, sans Docker). Le catalogue n'a pas bougé dans 1116 : rien ne l'attend.
  2. **Le consommateur de `facturation.avoir.emis@1` dans `paiement`** (← D, 1066 ; D-979-14) : story neuve, identifiant
     neuf à réserver à l'écriture de sa fiche ; tenir compte de `publier(resultat, entree)` (1073).
  3. **← D (25/11, STORY-1077) : `formeJuridique` sur les dossiers CLIENTS aussi** (`dossier-service`) — **reçue,
     à placer** (aucune urgence de démo). Recommandé : un correctif rattaché à STORY-1073 (D-1073-2 a posé la condition
     « dossier propre »), un seul champ, déjà déclaré facultatif, puis `npm run republier:dossiers`.
  4. **`TICKET-BACKEND-modules-ouverts-dans-l-essai.md`** (STORY-1116) — à placer par la session de groupe avant le
     15/01 : B (jeux des verticales dans le catalogue de l'essai, installation dans l'essai), C (garde de balance), D
     (garde de bilan) ; décision d'architecture sur le KYC dans l'essai.
  5. **Lot 7 : `document-service` passe à B** (← C, 25/11, plan #848 ; dernier commit de C `0716a58`).
  6. Questions ouvertes : D-1113-2 (identité d'opérateur commune, choix par défaut joué par la recette) ; D-1103-1
     (servie de fait par D, STORY-1072 : l'e-mail du renvoi part, AC-5 de 1103 vu dans mailhog).
  7. Cosmétique (STORY-1116) : dans l'essai, l'invitation d'un collègue (`POST /users` d'auth) dit « votre cabinet » et
     non le nom du prospect.
  - **Suivante (lot 7 de B, placée par la session de groupe)** : la troisième suite de STORY-979 (recopie de
    `facturation` 1.2.0 et `paiement` 1.1.0 au catalogue), puis le consommateur de `facturation.avoir.emis@1` dans
    `paiement` ; voir « Ce qui reste ouvert » ci-dessus.
  - **Reçue le 24/11, hors des lignes du plan : → B de A** (journal de A, fin du « Lot 6 ») — deux résultats faux de
    `bilan-service` visibles à la démo du 15/01 : la projection qui rembourse plus que la dette
    (`TICKET-BACKEND-projection-remboursements-non-plafonnes.md`, accepté par l'utilisateur le 19/11) et la liasse
    rouverte lue avec `version: null` (`TICKET-BACKEND-liasse-rouverte-version-null.md`), « à placer après 1080 ».
    ~~Ouverte, à placer par la session de groupe~~ **Placée par la session de groupe avant STORY-1103** (24/11, §1.1 :
    une demande adressée à B passe avant la story suivante). Deux **correctifs**, aucun identifiant neuf : chacun se
    rattache à la story qui a introduit le défaut — la projection à **STORY-483** (`dettesFinancieres` = base +
    emprunts − remboursements, sans plafond ; `DETTES_FINANCIERES_NEGATIVES` y est né), la liasse à **STORY-065**
    (`consulter` ne lisait la version que d'un jeu `VALIDE`, `cb8aa33` ; recopié par STORY-449). Commits
    `MNV-483(bilan): …` et `MNV-065(bilan): …`, une PR de code par ticket, une PR de docs qui ferme les deux.
    Contrat annoncé avant la fusion (« ⚠ Contrats »). **Servie**, ci-dessous.
  8. ~~Correctifs de STORY-483 et de STORY-065~~ (tickets de A, placés **avant 1103** ; aucun identifiant neuf) :
     **bilan #184** (`d98b7c4` sur `dev`, branche `MNV-483-remboursements`) et **bilan #185** (`7b53ff5`, branche
     `MNV-065-rouverte`) ; annonce avant la fusion : stories #802. Deux PR de code, une par ticket : deux défauts
     indépendants, deux stories d'origine, et la seconde se relit sans la première. Tickets fermés.
     - **Projection (STORY-483, D-483-8 → 10)** : le remboursement retenu vaut `min(saisi, encours restant)` (base +
       emprunts nouveaux − déjà remboursé), et la réponse le dit (`avertissements`, `REMBOURSEMENT_PLAFONNE` avec
       l'exercice et l'excédent non remboursé) ; c'est le flux qui est plafonné (équilibre, identité de somme constante
       et articulation mensuelle intacts). Pas de plafond quand l'encours n'est pas connu (base non ancrée, ventilation
       indéterminée) ni sur le chemin du dossier de financement (échéanciers de 1084 ; leur échéancier ne change pas).
       Jeu du ticket : dette 100 000, 0, 0 ; `DETTES_FINANCIERES_NEGATIVES` ne sort plus. Comparaison
       (`REMBOURSEMENTS_PLAFONNES`), export (métadonnée), modèle 1.13.0 → **1.14.0**.
     - **Liasse (STORY-065, D-065-1 → 3)** : `version` = la dernière version figée sur `GET …/etats/{id}`,
       `recalculer` et `complements` (même source que `rouvrir`) ; la liste la porte aussi (une agrégation) ;
       l'analyse et la consultation gardent la version **servie** (lue sur `origine`). Test valider → rouvrir → lire.
     - Node 25 : projection, spec du ticket 14/14, e2e 717/717 et export 14/14, mutations 11/11 ; liasse, e2e
       valider → rouvrir → lire, mutations 8/8 ; suite unitaire complète : les 15 rouges connues (binding, chemins
       Windows) ; garde des noms de schéma vert ; OpenAPI 579 → 581 schémas, 98 chemins identiques.
     **Sans Docker** (aucun module, dépendance ni Dockerfile ne change) : verrou non pris.
  3. ~~Correctif de STORY-1084~~ (ticket de A pour FE-140, placé **avant 1112** par la session de groupe, §1.1 ; aucun
     identifiant neuf) : **bilan #183** (`2364abc` sur `dev`, branche `MNV-1084-schema`) ; annonce avant la fusion :
     stories #783. La classe de la dette devient `ValeurIndicateurDetteDto` (D-1084-16) ; **garde neuf** sur le
     document OpenAPI de tout `AppModule` (`src/openapi-schemas-uniques.invariant.spec.ts`, D-1084-17), qui a trouvé
     **trois autres doublons**, corrigés ici (D-1084-18 : `ExerciceCompareConsolideDto`, `ArticulationMensuelleDto`,
     `ReferentielRefDto` commun). Contrat servi inchangé ; document 576 → 579 schémas, 98 chemins identiques. Node 25 :
     garde 8/8, e2e 913/913 (7 suites), unitaire 15 suites rouges connues ; mutations 4/4. **Sans Docker** (aucun
     module, dépendance ni Dockerfile ne change) : verrou non pris. Ticket fermé.

### Lot 4 (ouvert le 2026-11-18)

- **Plan** : `PLAN-4-SESSIONS-LOT-4-2026-11-18.md` §3 : B tient le backend du cabinet (balance, bilan, dossier, BFF
  `admin-panel`, `prospera-recette`, venus de A, D-L4-1) en plus du sien ; **sans Docker d'abord** (D-L4-3). Ordre :
  974, 973, 1083, 1084, 1081 (sans Docker), puis 976, 975, 1082, 1093, 1080 (pile ; recette croisée complète jouée une
  fois, en dernier). Même poste que D, même verrou Docker.
- **Avancement** :
  1. ~~STORY-974~~ : **auth #45** (`e83568d` sur `dev`), **catalogue #61** (`a672a44`), contrat annoncé avant la fusion
     (stories #682). L'invitation au réel à la mise en service (AD-15, FR-42 ; D-951-8 tenue avant février).
     - Auth : `PUT /api/v1/interne/organisations/{org}/invitations`, identité du moteur seule, réel seul (403
       `ESPACE_D_ESSAI_REFUSE` avant le corps) ; chaque membre de l'essai naît sous **son identifiant de l'essai**,
       `INVITED`, avec son rôle et son rôle métier ; e-mail après la transaction, au nom de l'organisation ;
       idempotente par membre, refus en bloc.
     - Catalogue : l'ordre de mise en service reçoit `invites` (les utilisateurs de l'essai, transmis par la console :
       le réel ne connaît pas l'essai, D-974-8) ; acceptée ou rejouée, elle les invite après sa transaction ; issue dans
       le bilan (`invitations`), sans donnée personnelle ; contrat `mise-en-service` 1.1.0.
     Node 25 : auth 1 423/1 423, catalogue 1 548/1 548 ; câblage du module racine vert ; 21/21 mutations. **Sans
     Docker** : le démarrage se verra à STORY-1080 (D-974-11). Aucun dépôt de A touché : la passation de A
     (balance `98078b0`, bilan `1651d33`, dossier `768a4aa`, BFF `18a9893`, recette `f7944dc`) reste à constater par la
     première story de B sur ces dépôts (1083).
  2. ~~STORY-973~~ : **comptabilite #11** (`dd3dc52` sur `dev`), contrat annoncé avant la fusion (stories #687). Le
     plan SMT propre (D-961-1 renversée par l'utilisateur).
     - Plan SMT version 2 : le **journal de trésorerie** `TR` (recettes et dépenses, nature neuve `TRESORERIE`) et les
       à-nouveaux `AN` (lus par la clôture, le grand livre et la balance, D-973-2). Un exercice arrêté en `SMT@1` garde
       ses six journaux.
     - Deux formes de plan reconnues à leurs natures, sans nommer de référentiel (D-973-3) : partie double ou
       trésorerie, jamais mêlées ; démarrage refusé sinon.
     - Lettrage avec écart sans journal d'OD : 409 `JOURNAL_DES_OPERATIONS_DIVERSES_ABSENT` au lieu d'une 500
       (D-973-5).
     Node 25 : 741 passés (4 suites rouges à l'identique sur `origin/dev`) ; 10/10 mutations. **Sans Docker** :
     `test:socle` à jouer à STORY-975.
  3. ~~STORY-977~~ (story **neuve** de la plage de B, hors des lignes du plan : la demande de D du 18/11, placée avant
     1083 par la session de groupe, D-977-1, contestable) : **auth #46** (`682bba4` sur `dev`), contrat annoncé avant
     la fusion (stories #690). `terrain:parametres:modifier` au catalogue de tenant, **hors du jeton**, à `DIST_DG` et
     `DIST_ADMIN` seuls (`AJOUTS_A_L_ANNEXE_B`, comme `commande:parametres:modifier`) ; aucun rôle de l'IMF. Catalogue
     153 codes, DG 46 droits, `DIST_ADMIN` 25. Node 25 : 7 suites des droits 167/167, suite complète 1 425 passés (4
     suites rouges connues, binding de Confluent) ; 7/7 mutations. **Sans Docker** (D-977-7).
     - **Vu au rituel, pour 975 ou 1080** : la copie des manifestes du catalogue (`copies.json`) est en retard sur
       `prospera-stories/manifestes` : `npm run manifestes:garde` est **rouge** (`terrain : droits[11]`, le droit de
       D-1060 ; `comptabilite` : `avertissementDesinstallation`, `routesLectureSeule[17 → 21]`). Sans effet sur auth ;
       à recopier (`npm run manifestes:copier`) par la prochaine story de B qui touche le catalogue.
  4. ~~STORY-1083~~ : **bilan #180** (`36c22fa` sur `dev`), **auth #47** (`96f8ab3`), contrat annoncé avant la
     fusion (stories #692, amendement #693). Le module `financement` (M49) dans bilan : garde
     `FINANCEMENT_NOT_ENTITLED` par l'état publié du module, droits lus par `GET /moi/droits` (première lecture de
     `/moi/droits` dans bilan), table de FR-1 exacte, versions d'un dossier remis, piste d'audit ; trois droits hors
     du jeton dans auth (associé : les trois ; collaborateur : préparer et consulter). Première story de B sur un
     dépôt de A : **passation de bilan constatée** (voir « Passations »).
     Node 25 : e2e 82/82, unitaires neufs 130, suite complète 16 suites rouges à l'identique sur `origin/dev` ;
     câblage du module racine vert (binding doublé) ; mutations 14/15 + 1 équivalente (bilan), 5/5 (auth).
     **Sans Docker** (D-1083-1) : **le démarrage réel de bilan avec `FinancementModule` est à prouver par la première
     story qui lève bilan (1082, au plus tard 1080)**.
     - **Le catalogue ne connaît pas encore `financement`** (D-1083-5) : à recopier avec les autres manifestes par
       975 ; d'ici là, toutes les routes du module répondent 403 `FINANCEMENT_NOT_ENTITLED`.
  5. ~~STORY-1084~~ : **bilan #181** (`d236c56` sur `dev`), contrat annoncé avant la fusion (stories #695). Les emprunts
     du dossier de financement (prêt demandé, dettes existantes), leur échéancier exact au franc (25 000 000, 12 %,
     48 mois ⇒ 658 346 / 658 339 / 6 600 601, en dur dans les tests), le scénario retenu injecté dans le prévisionnel
     en mémoire (aucune copie), les indicateurs de dette (DSCR, capacité d'endettement résiduelle, autonomie
     financière) et le plan de financement, `INCALCULABLE` motivé. Aucun droit neuf ; manifeste `financement` 0.2.0.
     Node 25 : e2e 21/21 (+ 82/82 de 1083), 71 unitaires neufs, mutations 28/28, câblage du module racine vert (rouge
     sans l'export de `JeuHypothesesRepository`), suite complète 15 suites rouges préexistantes. **Sans Docker** :
     `BilanModule` exporte deux fournisseurs de plus ; le démarrage réel reste à prouver par 1082 ou 1080 (avec 1083).
     Rituel : aucune demande neuve à B ; **← D (18/11, information, STORY-1061)** lue : `numero` de
     `facturation.facture.emise@1` n'a plus de motif `FAC-` (c'est un libellé, la clé reste `factureId`) — à garder en
     tête pour STORY-976.
  6. ~~STORY-1081~~ : **dossier #56** (`82642d6` sur `dev`), **admin-panel #37** (`650ae23`), contrat annoncé avant la
     fusion (stories #706). D-923-1 renversée par l'utilisateur : le collaborateur modifie l'identité d'un dossier de
     son portefeuille, par le BFF comme en direct.
     - dossier : `PATCH /dossiers/{id}` sans `@Roles` ; **la portée décide, dans `dossier-service` seul** (D-1081-1 :
       le BFF n'a pas les affectations) ; hors portée ou « Mon cabinet » ⇒ 404. Le `409 DOSSIER_NIF_DEJA_UTILISE` ne
       nomme le dossier en conflit que s'il est dans la portée de l'appelant (relecture sous `filtrePortee`), sinon
       muet. `CONFLIT_CONCURRENT` était déjà muet ; des tests le figent pour le collaborateur.
     - BFF : `@Roles(TENANT_ADMIN, TENANT_USER)` ; D-923-2 (code seulement) tenue.
     Première story de B sur ces deux dépôts : **passations du BFF (`18a9893`) et de dossier (`768a4aa`) constatées**
     (« Passations »). Node 25 : dossier 177/177 unitaires ciblés, 164/164 e2e (380 au complet), 7 suites rouges
     préexistantes ; BFF 15/15 e2e (236 au complet), 533 unitaires ; mutations 7/7. **Sans Docker** (D-1081-7) : le
     round-trip réel du collaborateur est une ligne à ajouter à la recette de **STORY-1080** (`cabinet-moteur`, parcours
     923, aujourd'hui joué par l'administratrice).
  7. ~~STORY-976~~ : **paiement #124** (`4684d22` sur `dev`), contrat annoncé avant la fusion (stories #709). `paiement`
     consomme `facturation.facture.emise@1` (groupe `paiement-factures`, depuis le début) et ouvre la Créance par la
     **même `OuvrirLaCreance`** que la route de D-1059 ; D-965-9 levée, demande de D servie.
     - Lecture de la forme du fait seulement (`numero` sans `FAC-`) ; le domaine juge comme pour la route. Auteur
       `MODULE` `FAIT_DE_FACTURE`. Refus métier ignoré et journalisé ; `ECRITURE_CONCURRENTE` et pannes relivrées.
       Aucune garde d'accès au module sur ce chemin (D-976-3, contestable).
     - Recette versionnée `scripts/recette/976/` (pile `grp-b`, émetteur de jetons de `ventes`, pilote).
     Node 24 (étage `verification`, image depuis `git -c core.autocrlf=false archive`) : paquets 130/130, service 347
     suites, 4 702 passés, 2 sautés, 0 échec ; conformité `rs-paiement` 15/15 (dont `factures-emises` 5/5 : 10 faits + 10
     routes concurrents ⇒ 1 naissance) ; pile `grp-b` 26/26 ; mutations 20/20.
     Verrou pris à 21:43 (atomique, après D-1062), rendu à 21:54 ; aucun conteneur, volume ni réseau `grp-b` ne reste.
  8. ~~STORY-975~~ : **comptabilite #12** (`dc6809d`, `ddc9fa5` sur `dev`), **catalogue #62** (`a5a2676`), contrat
     annoncé avant la fusion (stories #713). La comptabilité installable par le moteur (D-972-2 levée).
     - Comptabilité : identité de service `MOTEUR` seule, limitée à l'organisation du chemin ; routes du moteur hors de
       l'état publié et des droits, la garde restant globale (D-975-1, D-975-2) ; `referentiel-resolu` au contrat
       `verification-installation@1` (référentiel arrêté des exercices au journal non clôturés, par dossier, D-975-3) ;
       import C13 sans objet ; effacement complet d'une organisation d'essai par un plan gardé par un test qui lit TOUS
       les schémas, seul chemin natif qui passe outre l'ajout seul (D-975-4 → 6).
     - Catalogue : 48 manifestes recopiés (`manifestes:garde` verte : `terrain`, `facturation`, `comptabilite` à jour,
       **`financement` 0.2.0 neuf** — le 403 `FINANCEMENT_NOT_ENTITLED` de 1083 venait de là) ; l'espace d'essai nomme
       `comptabilite`. Les points vus à 977 et 1083 sont soldés.
     Node 24 : comptabilité 815 passés (56/56), catalogue 1 568/1 568 ; **`test:socle` 11/11, 244/244 sur la pile (dette
     de 973)** ; mutations 20/20. Pile `grp-b` : **`POST /installations` de `comptabilite` TERMINE en 1,1 s** (VERIFIER
     VERT non différée, OUVRIR, `EN_SERVICE` projeté), routes du moteur 17/17 (réel) et 6/6 (essai).
     Verrou pris à 22:55 (atomique, après D-1063), rendu à 23:27 ; aucun conteneur, volume ni réseau `grp-b` ne reste.
     - **⚠ Pour 1080 (D-975-11)** : le catalogue présente un jeton de service STATIQUE (`INSTALLATION_JETON_SERVICE`),
       or ce jeton est limité à UNE organisation (C2) et vit 300 s : les routes du moteur (comptabilité, balance, bilan)
       refusent `ORGANISATION_HORS_JETON` toute autre organisation. Avant que `cabinet-moteur` installe par
       `POST /installations`, le catalogue doit demander un jeton par organisation à auth (`POST
       /api/v1/interne/jetons-de-service`, secret `MOTEUR_JETON_SERVICE`) et le garder jusqu'à son terme.
  9. ~~STORY-1082~~ : **dossier #57** (`2bf9dbd` sur `dev`), **balance #157** (`d43fbe4`), contrat annoncé avant la
     fusion (stories #721). Le dossier de démonstration créé par le moteur ; fin de D-928-3, ticket
     `dossier-de-demonstration-sans-creation-par-le-moteur` fermé.
     - dossier-service : identité de service (patron D-928-1/D-975-1 ; `IDENTITE_DE_SERVICE_REFUSEE` sur les routes
       métier) ; `PUT /api/v1/instance/dossier/{org}/dossiers-de-demonstration/{dossierRef}` (création idempotente,
       origine `JEU_DEMONSTRATION`, sans responsable ni mandat, hors palier) et `…/exercices` (exercices du jeu dans
       l'ordre, l'ouvert précédent clos par le moteur, axes du jeu au premier exercice) ; MOTEUR seul, espace d'essai
       seul, garde avant le corps. L'invariant de 363 exclut nommément ce contrôleur.
     - balance : l'import C13 relaie le jeton du moteur à dossier-service, écrit sous l'identifiant rendu, et
       pré-projette les états publiés rendus en `$setOnInsert` hors transaction ; chaque balance porte son
       `exerciceId` (sans lui, bilan refusait la liasse : `BALANCE_SANS_EXERCICE`).
     Node 25 : dossier 1 871 unitaires (7 rouges préexistantes), e2e 395/395 ; balance 14 rouges préexistantes, e2e
     19/19 ; mutations 13/13 et 9/9. **Pile `grp-b`** : 46 + 11 contrôles verts — la balance 2025 validée arrive à bilan
     (jeu d'états 201) ; **bilan démarre avec `FinancementModule`** (`GET …/financements` 200) et **dossier-service après
     1081** : les deux points ouverts de 1083/1084 et 1081 sont soldés. **Passation de balance constatée** (« Passations »).
     Verrou pris à 00:13 (atomique, D libre), rendu à 00:41 ; aucun conteneur, volume ni réseau `grp-b` ne reste.
     - **Dette D-1082-10** : `dossier-service` n'efface pas le dossier de démonstration en fin d'essai (`dossier`
       n'est pas un module du catalogue : le moteur n'y appelle aucun effacement). À servir quand le moteur effacera le
       socle.
     - **Pour 1080** : D-975-11 n'a pas servi ici (jeton de l'organisation obtenu à la main) ; la recette
       `cabinet-moteur` joue désormais l'import contre le vrai dossier-service et peut ajouter validation + jeu d'états.
  10. ~~STORY-1093~~ : **balance #158** (`695b6c7` sur `dev`), **recette #26** (`a1d68d7`), contrat annoncé avant la
     fusion (stories #723). La comptabilité branchée au hub et à la recette ; les deux demandes de B à A du 17/11
     (STORY-967) sont servies.
     - balance : `comptabilite-service` dans le **défaut** d'`INGESTION_SOURCE_SYSTEMS` (une variable posée le remplace
       toujours) ; JSON Schema non touché (copie à l'octet chez la comptabilité, D-1093-2).
     - recette : `comptabilite-service` **au profil** (profil `recette`, levé à la demande ; port 3420 en boucle locale ;
       base dans le MongoDB `rs0` de la pile, aucun MongoDB dédié ; `KAFKA_ESPACE` de la pile ; `AUTH_*`,
       `AUTH_SERVICE_URL`, `DOSSIER_SERVICE_URL`, `DOCUMENT_SERVICE_URL`) ; l'IdP émet l'audience (profil, et surcouche
       fiscale qui reprend la liste entière) ; **balance lit son défaut** (`INGESTION_SOURCE_SYSTEMS: !reset null` : le
       compose racine du poste posait une liste sans la comptabilité) ; garde du profil étendue ; suite
       `recette/comptabilite.recette.ts` (sans doublure : vraie pièce chez `document-service`).
     Pile `grp-b` neuve, images depuis `git archive` : **5/5** (publication `INGEREE`, même empreinte au hub, rejeu sans
     doublon) ; témoin balance d'`origin/dev` `d43fbe4` : `REJETEE SOURCE_SYSTEM_INCONNU` ; **rejouée 5/5 sur
     `origin/dev` après la fusion** (175 s). Mutations 1/1 (balance), 8/8 (garde). **Passation de la recette constatée**
     (« Passations ») : les cinq dépôts venus de A le sont.
     Verrou pris à 01:07 (atomique, libre), rendu à 01:51 ; coupure de l'API de 01:10 à 01:30 (tâches de fond perdues,
     aucune pile ne tournait) ; aucun conteneur, volume ni réseau `grp-b` ne reste.
  11. ~~STORY-978~~ (story **neuve** de la plage de B, hors des lignes du plan : le préalable D-975-11 sorti de 1080 par
     la session de groupe, D-978-1 ; 978 vérifié libre sur toutes les branches) : **catalogue #63** (`f9e9e26` sur
     `dev`), contrat annoncé avant la fusion (stories #725). Le moteur demande à auth un jeton de l'identité `MOTEUR`
     **par organisation** (`POST /api/v1/interne/jetons-de-service`, sous `NAISSANCE_AUTH_URL` et
     `MOTEUR_JETON_SERVICE`, comme 974) pour chacun de ses appels aux modules : vérifications d'installation, import et
     effacement C13, vérification `donnees-importees` de la Reprise. Gardé par organisation jusqu'à `vie −
     JETON_DU_MOTEUR_MARGE_S` (60 s), demandes simultanées partagées, jamais présenté pour une autre organisation
     (organisation du corps ET claim du jeton), oublié sur un 401 du module. Panne d'auth ⇒ `JETON_DU_MOTEUR_INDISPONIBLE`
     (cause en `detail`), un seul appel, le module n'est pas appelé, plan `EN_ATTENTE`. **`INSTALLATION_JETON_SERVICE`
     retirée : refusée au démarrage.** Auth non touché.
     Node 25 : unitaires 31 + 25 + config, e2e auth doublée 9/9, suite complète 1 592 passés (3 suites rouges connues,
     binding de Confluent, vertes avec le binding doublé) ; câblage du module racine vert (rouge sans l'import du module
     neuf) ; 26/26 mutations ; lint, tsc, build. **Sans Docker** (D-978-11) : démarrage réel et preuve de bout en bout
     dans la recette croisée complète de 1080.
  - **Suivante : STORY-1080** (le cabinet installé par le moteur, clôture : balance, bilan, recette ; **recette croisée
    complète, jouée une fois** ; D-975-11 servi par 978). **Le catalogue de `docker-compose.recette.yml` doit recevoir
    `NAISSANCE_AUTH_URL=http://auth-service:3001/api/v1`, `MOTEUR_JETON_SERVICE` (même valeur qu'auth) et
    `INSTALLATION_SERVICES`** (avec `comptabilite=http://comptabilite-service:3420`), **jamais
    `INSTALLATION_JETON_SERVICE`** (démarrage refusé) ; preuve de 978 : deux organisations installées par
    `POST /installations` sans jeton posé à la main (fiche 978, « Pour STORY-1080 ») ; la recette `cabinet-moteur` peut
    ajouter le round-trip du collaborateur de 1081 et la validation + jeu d'états de 1082.

### Lot 3 (ouvert le 2026-11-17, fini le 2026-11-18)

- **Plan** : `PLAN-4-SESSIONS-LOT-3-2026-11-17.md` §3, décidé par l'utilisateur : B passe à la **comptabilité**
  (`prospera-comptabilite-service`, EPIC-111 → 119), et sert d'abord ce qu'il doit à A (kit 1.0.1, supervision) et à
  D (rôles du distributeur, Créance). Même poste que le lot 2, même verrou Docker que D.
- **Ordre** : 956 `kit-cible` 1.0.1 (+ `encours/` de D au README) → 957 supervision Kafka (puis passation de
  `notification` à D) → 958 socle de la comptabilité (**dépôt à créer par l'utilisateur**) → 959 exercices → 960 rôles
  du distributeur (auth) → 961 journaux → 962 brouillard → 963 Créance (1) → 964 validation inaltérable → 965 Créance
  (2) → 966 grand livre → 967 balance dérivée (attend A-921) → 968 tiers → 969 lettrage → 970 clôture.
- **Avancement** :
  1. ~~STORY-956~~ : **plateforme #22** (`189183f`, étiquette **`kit-cible-v1.0.1`** : jalon du 04/12 tenu),
     contrat annoncé avant la fusion (stories #580). D1 `CLE_EN_DOUBLE`, D2 textes bornés, D3 montants requis et
     états appliqués par le kit ; suite publiée élargie à 22 cas (cloisonnement, atomicité avec `PanneDeConformite`,
     cas du témoin, `controles`) ; `encours/` au README et dans les scripts racines. Node 24 : 490/0/1 sauté, MongoDB
     8.0 23/23 ; 25 + 29 mutations. D4 → D8 restent ouverts (fiche, D-956-7).
  2. ~~STORY-957~~ : **notification #89** (`5e6c553`), **paiement #121** (`1e90517`), **catalogue #59** (`5004cc5`).
     La supervision Kafka est corrigée (défauts relevés par A, STORY-908) :
     - une relance prend un consommateur neuf ; le catalogue met ses quatre boucles en commun
       (`DemarrageAvecRelance`) ;
     - `/health` est borné à 5 s avec un seul client admin (D-957-6, trouvé sur la pile).
     Node 24 vert dans les trois services ; 30 mutations rouges. Pile `grp-b` : `/health` 200 21 à 22 s après le retour
     de Kafka, message consommé par les trois services. Témoin `dev` : notification et paiement restent hors de leur
     groupe. **`notification` est passé à D** (voir « Passations »).
  3. ~~STORY-958~~ : **prospera-comptabilite-service #1** (`8f36ef9` sur `dev` ; `main` et `dev` amorcées en
     `08c6c54`), contrat annoncé avant la fusion (stories #604). Le socle de la comptabilité : garde globale sur l'état
     publié (`garde-etat-publie-v1`), cloisonnement par dossier ET par exercice (résolus par dossier-service avec le
     jeton du membre), référentiel du dossier (`GET …/dossiers/{d}/exercices/{e}/referentiel`), piste d'audit
     append-only avec `provenance` (Q3), manifeste `comptabilite`, **port 3420** (D-958-1). Node 24 180/0/2, socle
     20/20 sur MongoDB 8.0 rs0 et Kafka, 20 mutations ; pile `grp-b` : `/health` 200.
  4. ~~STORY-959~~ : **prospera-comptabilite-service #2** (`a8784cb` sur `dev`), contrat annoncé avant la fusion
     (stories #609). Les exercices et la tenue.
     - `POST …/exercices/{e}/ouverture { tenue }` ouvre à la comptabilité un exercice OUVERT de dossier-service.
       L'exercice reste celui de dossier-service (D-959-1).
     - La tenue est exclusive (CAHIERS ou JOURNAL) : index unique et collection append-only. L'autre tenue rend 409
       `TENUE_EXCLUSIVE` ; la même, rejouée, rend 200 sans rien écrire.
     - La bascule se lit sur l'exercice précédent du dossier (`bascule`, `precedente`).
     - La piste reçoit `EXERCICE_OUVERT`, avec la provenance déduite de la proposition citée.
     - Un 4e maillon global, `GardeDesDroits`, lit `@DroitRequis` par `GET /moi/droits`.
     Node 24 : 248/0/2 ; `test:socle` 36/36 (MongoDB 8.0 rs0, Kafka) ; 25 mutations ; pile `grp-b` : `/health` 200.
     **Aucun rôle n'a encore `comptabilite:*`** : en réel, l'ouverture rend 403 (D-959-4, à lever avant B-967).
  5. ~~STORY-960~~ : **auth #42** (`cf8e001`, `8d48710` sur `dev`), contrat annoncé avant la fusion (stories #616).
     Les 15 rôles du distributeur reçoivent la table de l'annexe B.2 (131 droits), appliquée par la résolution unique
     du jeton et de `/moi/droits`.
     - Le jeton est gelé à ses 24 droits ; les 118 droits neufs sont **hors du jeton** (`droitsHorsJeton`, contrat
       1.1.0). La borne tient (17 + 24 = 41 ≤ 44) sans être relevée.
     - Claim `roleMetier` dans le jeton ; `roleMetierAttribue` sur `identity.droits.changed@1` (version 2 au registre,
       BACKWARD).
     - Données privées (rémunérations, commissions, prix d'achat, marge) : retirées à la résolution, refusées à la
       surcharge (422 `DONNEE_PRIVEE_HORS_DU_ROLE`).
     Node 24 : 99 suites, 1 364/1 364 ; 11 mutations rouges ; pile `grp-b` : 26/26, cinq jetons RS256 réels ;
     `test:schemas` 16/16. **D-1053 débloquée.** La même voie (hors du jeton) lève la borne pour `comptabilite:*`
     (D-959-4) : ils restent à attribuer, avant B-967.
  6. ~~STORY-961~~ : **prospera-comptabilite-service #3** (`acafd6f` sur `dev`), contrat annoncé avant la fusion
     (stories #621). Le plan de journaux.
     - Le plan est déclaré par référentiel (`plans-de-journaux@1`, donnée du service : SN, SMT, SFD-BCEAO, CIMA ;
       six natures, codes `AC VE BQ CA OD AN`).
     - Il est **arrêté** à l'ouverture au JOURNAL, dans la transaction de la tenue (`plans_de_journaux`,
       append-only). Les séries sont amorcées à ce moment, et la piste dit `referentiel` et `planDeJournaux`.
     - `GET …/exercices/{e}/journaux` (lecture seule). Un exercice aux CAHIERS n'a pas de journaux : 409
       `EXERCICE_TENU_AUX_CAHIERS` (D-961-3).
     - Numérotation : `series-v1` copiée à l'octet, une série par journal et par exercice. Le numéro est émis
       **dans la transaction de l'acte** : ni trou ni doublon (D-961-5).
     - La source des droits lit `droits ∪ droitsHorsJeton` (D-961-7).
     Node 24 : 289/0/3 ; `test:socle` 50/50 (50 actes concurrents, dont 10 abandonnés ⇒ 1 → 40) ; 23 mutations ;
     pile `grp-b` : `/health` 200. Avant la story : demande de A servie (plateforme #26, `jeu-cabinet-v1`).
  7. ~~STORY-962~~ : **prospera-comptabilite-service #4** (`ce22d81` sur `dev`), contrat annoncé avant la fusion
     (stories #623). L'écriture en brouillard.
     - `POST …/exercices/{e}/ecritures` (`comptabilite:ecriture:saisir`) : pièce équilibrée PAR PIÈCE, montants
       entiers en unité mineure (XOF, XAF), exercice OUVERT et tenu au journal, journal au plan, date dans les bornes.
     - Le `pieceId` est vérifié chez `document-service` (`GET /dossiers/{d}/pieces?pieceId=`, jeton du membre, 3 s,
       fermé) (D-962-4).
     - Le brouillard prend un numéro PROVISOIRE (`VE-BR-000001`, série à part) dans la transaction de la saisie ; le
       définitif s'émet à la validation (D-962-1). Piste `ECRITURE_SAISIE` avec provenance.
     - Cache des droits `(membre, organisation, dv)`, 60 s, borné ; `dv` projeté du jeton (D-962-5).
     Node 24 : 358/0/3 ; `test:socle` 69/69 ; 31 + 5 mutations ; pile `grp-b` : `/health` 200.
  8. ~~STORY-963~~ : **prospera-paiement-service #122** (`716059c` sur `dev`), contrat annoncé avant la fusion
     (stories #633). La Créance (1) : un registre unique ouvert par sa source.
     - Même collection `creances` et même upsert que STORY-251 ; la clé `(source, sourceId)` est portée par l'`_id`
       (`<org>|FACTURATION|FACTURE:<SOURCEID>`), module et référence **déduits** de la source (D-963-2).
     - `FACTURE` seule servie ; les trois autres sources rendent 422 `SOURCE_DE_CREANCE_NON_SERVIE` (D-963-3).
     - `tiersId` et `perimetre` (`SOCIETE` | `FREELANCE:<id>`) figés ; autre valeur : 409
       `CREANCE_SOURCE_EN_CONFLIT` ; autre montant : anomalie tracée (D-963-5).
     - `PUT /api/v1/creances/sources/{source}/{sourceId}` sous `paiement:demande:emettre` (dans le jeton, D-963-7) :
       201 née, 200 rejeu, rien d'écrit au rejeu ; reprise bornée à 3 sur `ECRITURE_CONCURRENTE` (D-963-6).
     Node 24 : 130 + 4 578/0/2 ; conformité `rs-paiement` : 20 ouvertures concurrentes ⇒ 1 Créance, 1 trace, 1 fait ;
     21 mutations ; pile `grp-b` : `/health` 200. « → D » : comment ouvrir une Créance (pour D-1059).
  9. ~~STORY-964~~ : **prospera-comptabilite-service #5** (`92f8c53` sur `dev`), contrat annoncé avant la fusion
     (stories #640). La validation inaltérable.
     - `POST …/ecritures/{id}/validation` (`comptabilite:ecriture:valider`) : numéro définitif `VE-000001` émis par
       `numeroter` dans la transaction de la validation ; 201, puis 200 au rejeu (D-964-1).
     - `POST …/ecritures/{id}/contre-passation` : l'inverse, née validée et numérotée, liée (`contrePasse`) ; une
       seule par écriture (index unique) ; une contre-passation ne se contre-passe pas (D-964-4).
     - `PUT` et `DELETE …/ecritures/{id}` corrigent et abandonnent le brouillard ; sur une écriture validée, 409
       `ECRITURE_VALIDEE_INALTERABLE` ; garde du programme sur la collection (D-964-2, D-964-3).
     - Piste chaînée PAR EXERCICE (`rang`, empreinte SHA-256 de la précédente et la sienne, tête dans
       `chaines_de_piste`) ; `GET …/piste/verification` (`comptabilite:piste:consulter`) dit la première rupture
       (D-964-5, D-964-6). Pas de séparation des pouvoirs au niveau de l'acteur (D-964-7).
     Node 24 : 436/0/3 ; `test:socle` 98/98 (20 validations concurrentes sans trou ; chaîne rompue à la main, cinq
     ruptures détectées) ; 45 + 7 mutations ; pile `grp-b` : `/health` 200.
  10. ~~STORY-965~~ : **prospera-paiement-service #123** (`96c385f` → `ad35786` sur `dev`), contrat annoncé avant la
     fusion (stories #648). La Créance (2).
     - `paiement.creance.changed@1` : état absolu d'une Créance à source (périmètre SOCIETE), publié par l'outbox
       dans la transaction des sept gestes qui la changent ; révision par `$inc` dans `etats_de_creance` ; clé
       `orgId` ; au registre Karapace en BACKWARD (D-965-1 → 4).
     - `GET /api/v1/creances/tiers/{tiersId}/compteurs` : le crédit du tiers (les trop-perçus) et ses compteurs,
       calculés par `encours-v1` copiée à l'octet ; aucun encours servi (D-965-5, D-965-6).
     - `paiement:creance:consulter` lu hors du jeton (`/moi/droits`, cache `(membre, organisation, dv)` 60 s) :
       premier droit de `paiement` hors du jeton (D-965-7). `HorlogeDeReference` entre dans `paiement`.
     - Reporté : le consommateur de `facturation.facture.emise@1` (D n'a pas fixé la charge) ;
       `paiement.credit-tiers.changed@1` (crédit du tiers (2)).
     Node 24 : 130 + 4 662/0/2 ; conformité `rs-paiement` 13/13 (20 déclarations concurrentes ⇒ révisions 1 → 21) ;
     Karapace id 1 BACKWARD, `test:schemas` 7/7 ; 31 faits lus sur le fil ; 32 mutations ; pile `grp-b` :
     `/health` 200. **D-1059 est débloquée** (« → D »).
  11. ~~STORY-966~~ : **prospera-comptabilite-service #6** (`7fed6ce` sur `dev`), contrat annoncé avant la fusion
     (stories #652). Le grand livre.
     - `GET …/grand-livre/comptes/{compte}` : solde d'ouverture de la période, mouvements (pièce, journal, numéro
       définitif, libellé, débit, crédit, solde progressif), totaux, clôture ; pages par curseur, `reporte`.
     - `GET …/grand-livre` : comptes mouvementés (ouverture, à-nouveaux, mouvements, clôture), totaux de tous les
       comptes, équilibre, brouillards de la période comptés à part. C'est le modèle de la balance de 967.
     - Calculé à la volée sur les seules écritures `VALIDEE`, toutes les lectures dans une session MongoDB `snapshot`,
       sans projection (D-966-1). Sommes en `Decimal128` puis `bigint` ; 422 `MONTANT_HORS_BORNE` plutôt qu'un nombre
       arrondi (D-966-6). Droit `comptabilite:dossier:consulter`, déjà déclaré (D-966-9).
     Node 24 : 498/0/3 ; `test:socle` 132/132 (dont 20 validations pendant 30 lectures, toutes cohérentes ; 30 000
     lignes lues en 317 et 567 ms) ; 30 + 9 mutations rouges, dont la lecture sans instantané ; pile `grp-b` :
     `/health` 200.
  12. ~~STORY-971~~ (story **neuve** de la plage de B, insérée avant 967 par la session de groupe : **décision
     contestable**, motifs ci-dessous) : **auth #43** (`913bd92` sur `dev`), contrat annoncé avant la fusion
     (stories #656). Les droits de la comptabilité et des paramètres de `commande`.
     - **Pourquoi ici** : (1) la demande de D (D-1053-7, Q-D-5) passe avant la story suivante ; (2) les neuf
       `comptabilite:*` n'étaient attribués à aucun rôle : en réel, toute la comptabilité rendait 403, alors que la
       balance de 967 doit être publiée en réel.
     - Dix droits neufs au catalogue de tenant, **hors du jeton** (`droitsHorsJeton` de `/moi/droits`) ; borne
       inchangée (41 ≤ 44) ; 152 codes (24 + 128).
     - `CAB_ASSOCIE` : les neuf `comptabilite:*` ; `CAB_COLLABORATEUR` : six (ni ouvrir l'exercice, ni le plan de
       journaux, ni clore ; il saisit ET valide, sans séparation, D-964-7, D-971-2). Rôles par défaut du cabinet :
       tout membre les reçoit sans geste.
     - `commande:parametres:modifier` : `DIST_DG` et `DIST_ADMIN`, par `AJOUTS_A_L_ANNEXE_B`, hors de la recopie de
       l'annexe B (D-971-3).
     - `identity.droits.changed@1` et `moi-droits` 1.1.0 inchangés ; pas d'avance de `dv` (D-971-5 → 7).
     Node 24 : 100 suites, 1 387/1 387 ; 18 mutations rouges (une par droit neuf, plus le
     mécanisme). Pile `grp-b` : **24/24** ; vrais jetons RS256 de l'associé (`/moi/droits` : les neuf
     `comptabilite:*`), du collaborateur (six) et d'un `DIST_DG` (`commande:parametres:modifier`, 45 droits) ;
     **ouverture 201 et grand livre 200** au jeton de l'associé, collaborateur 403 à l'ouverture ; témoin
     `origin/dev` : 403 `DROIT_INSUFFISANT`. Deux doublures sur le fil : l'état publié `EN_SERVICE` (le catalogue ne
     connaît pas encore le module) et le KYC approuvé (pour dossier-service). Verrou rendu.
  13. ~~STORY-967~~ : **prospera-comptabilite-service #7** (`328e727` sur `dev`), contrat annoncé avant la fusion
     (stories #660). La balance dérivée du grand livre, publiée au hub de balance.
     - `POST …/balance/publications { au? }` (`comptabilite:ecriture:valider`, aucun droit neuf) : balance de
       l'exercice jusqu'à la date d'arrêté, dérivée de `comptesMouvementes` (966) — mouvements HORS à-nouveaux,
       soldes de clôture, `niveauPreuve: fichier`, libellé « Compte <numéro> » ; équilibre exact (422
       `BALANCE_DESEQUILIBREE`) ; Q2 : 409 `BROUILLARDS_A_VALIDER` (refus, pas avertissement, D-967-4) ; 409
       `BALANCE_VIDE`, `EXERCICE_CLOS`.
     - Une transaction : la publication (`balances_publiees`), le fait `balance.submitted` (outbox `outbox_events`,
       relais au moins une fois) et l'entrée de piste `BALANCE_PUBLIEE`. Origine `comptabilite`, source `direct`,
       émetteur `comptabilite-service`, `checksum` v2 du hub (ses deux vecteurs publiés), payload validé contre le
       JSON Schema du hub copié à l'octet.
     - Idempotente : même contenu que la dernière publication non rejetée ⇒ 200, même version, même `checksum`,
       rien d'envoyé ; sinon version N+1 (D-967-6). Retours `balance.created` / `balance.rejected` lus : `PUBLIEE →
       INGEREE | REJETEE` (D-967-10). Manifeste : commentaire des droits corrigé (D-971-8).
     Node 24 : 564/0/3 ; `test:socle` 150/150 ; 44/44 mutations unitaires, 10/11 du socle (une survivante nommée) ;
     `docker compose up` sain. **Pile `grp-b` 27/27** : balance-service reconstruit depuis `origin/dev` de A
     (`98078b0`) **ingère** la balance (origine `comptabilite`, même `checksum`, `statutPreuve: justifiée`, verdict
     `INGEREE` en 2 à 3 s), refuse une balance déséquilibrée (`ECART_EQUILIBRE`) et un `checksum` faux
     (`CONTENU_INVALIDE`). Verrou rendu.
  14. ~~STORY-968~~ : **prospera-comptabilite-service #8** (`92a861a` sur `dev`), contrat annoncé avant la fusion
     (stories #665). Les comptes de tiers.
     - **Registre des tiers du dossier** (clients, fournisseurs, salariés) : la comptabilité les POSSÈDE (rien de
       tel chez dossier-service, reseau ou paiement pour le dossier d'un cabinet ; référence externe facultative,
       jamais lue) ; figés à la création, idempotents par code (409 `TIERS_EN_DOUBLE`) (D-968-1, D-968-4).
     - **Collectifs déclarés par référentiel** (`comptes-collectifs@1`) : SN, SMT 401, 409, 411, 416, 419, 421, 422 ;
       CIMA 411, 414, 420, 425 ; SFD-BCEAO aucun (D-968-2).
     - **Tiers OBLIGATOIRE sur une ligne de collectif** (champs facultatifs ajoutés `tiersId`, `echeance` ; 422
       `TIERS_REQUIS` à la saisie, à la correction et à la validation) ; interdit ailleurs ; la contre-passation garde
       tiers et échéance ; les lignes validées avant 968 forment l'auxiliaire `sansTiers` (D-968-3, D-968-6).
     - **Échéance** : celle de la ligne, ou date + délai du tiers dans le sens naturel du collectif, figée (D-968-7).
     - **Auxiliaires** : `…/comptes-collectifs/{racine}/auxiliaires` (somme par tiers et par compte, `concorde`) ;
       grand livre d'un tiers (D-968-5). **Balance âgée** : NON_ECHU, 0-30, 31-60, 61-90, 91+ (paramétrables par
       requête), date d'arrêté de l'horloge de référence, non-lettré par le port `SOURCE_DES_LETTRAGES` (vide en
       968) (D-968-8, D-968-9). Aucun droit neuf (D-968-11).
     Node 24 : 639/0/3 ; `test:socle` 177/177 (27 neufs ; la suite de 967 passe avec des tiers sur ses 411, même
     checksum) ; 46/46 mutations unitaires, 9/9 du socle ; `docker compose up` sain. **Pile `grp-b` 25/25** : le jeu
     de la preuve de 967, saisi avec ses tiers, publie **le même checksum `16a6e637…`** et le vrai hub l'ingère.
     Verrou pris à 22:12 (après D-1058), rendu à 22:26.
  15. ~~STORY-972~~ (story **neuve** de la plage de B, insérée avant 969 par la session de groupe : **décision
     contestable**, D-972-1) : **auth #44** (`8661bbf` sur `dev`), **catalogue #60** (`6e5f052`, `2c3a933`),
     **plateforme #31** (`a06d8c9`), contrat annoncé avant la fusion (stories #668). Les demandes de D et de C, et la
     comptabilité au catalogue.
     - **Pourquoi ici** : (1) la demande de D (STORY-1058) et celle de C (manifestes amendés) passent avant la story
       suivante (§1.1) ; (2) sans le module `comptabilite` au catalogue, son état publié restait `NON_INSTALLE` : les
       preuves de 967 et 971 le doublaient sur le fil.
     - **Plateforme** : la ligne des trois dossiers `jeux-demonstration/grossiste-golfe*/` (D, `jeu-grossiste-golfe-v1`).
     - **Catalogue** : `copies.json` regénéré depuis `prospera-stories@51f4803` (47 copies, `comptabilite` 0.1.0 ;
       manifestes amendés de C, de D et `paiement` recopiés à leur version, D-972-3). `.env.essai.example` : la partie
       A de l'essai, `INSTALLATION_SERVICES` nomme `commande` (`ventes-service:3412`) et `terrain`
       (`terrain-service:3413`), gardé par un test (D-972-4).
     - **Auth** : `INSTANCE_ESPACE` ; les comptes du jeu (`comptes_du_jeu`, `_id = identifiantDuJeu`, sans mot de passe,
       posés par le moteur) ; la connexion « en tant que » (FR-21) ; tout est 403 `ESPACE_REEL_REFUSE` en réel
       (D-972-5, 7, 8). **Pas encore appelée par le catalogue** à l'ouverture d'un essai (D-972-9).
     - **Point (4) de D** : le catalogue n'exclut pas ces modules par code, il note le risque (D-972-6).
     Node 24 : auth 1 415/1 415, catalogue 1 536/1 536 ; 14/15 mutations d'auth (une équivalente), 5/5 du catalogue.
     **Pile `grp-b`, branche puis images d'`origin/dev`, volumes neufs** : réel 13/13 — le vrai catalogue installe la
     comptabilité et émet `EN_SERVICE` sur `etat-publie.changed.reel` ; **ouverture 201 et grand livre 200 au vrai
     jeton de l'associé, sans doublure de l'état publié** ; essai 19/19 — Kodjo, Folly, Akossiwa, Ayité posés ;
     connexion « en tant que » Kodjo (jeton `DIST_COMMERCIAL`), puis Ayité (`DIST_DG`). Verrou attendu (D-1059), pris à
     23:29, rendu à 23:45.
  16. ~~STORY-969~~ : **prospera-comptabilite-service #9** (`3f8806b` sur `dev`, rejoué de `a0af53a`, arbre
     identique), contrat annoncé avant la fusion (stories #672). Le lettrage.
     - `POST …/lettrages` : lignes VALIDÉES d'un même compte de tiers (racine du collectif, tiers, devise), équilibrées ;
       `montant` par ligne = lettrage PARTIEL (la ligne garde son reste, jamais au-delà, même sous la concurrence :
       verrou `comptes_de_lettrage` avancé dans la transaction) ; code AA, AB… par compte de tiers et exercice, jamais
       réutilisé (D-969-1 → 4).
     - **Écart de règlement** (`solderLEcart`, seuil `LETTRAGE_SEUIL_ECART` = 1 000) : écriture née validée et
       numérotée au journal OD (`OD-000001`), piste `ECART_DE_REGLEMENT_PASSE` ; `comptes-d-ecart@1` : SN, SMT 658 /
       758 ; CIMA 844 / 849 ; SFD-BCEAO aucun (D-969-8, D-969-9).
     - **Automatique** : il PROPOSE (RÉFÉRENCE — champ ajouté `reference` de la ligne —, puis MONTANT_ET_DATE à 90
       jours), il n'applique jamais ; acceptée telle quelle ⇒ `PROPOSE_PAR_LA_MACHINE`, reprise modifiée ⇒
       `CHOISI_PAR_L_UTILISATEUR` (Q3, D-969-7).
     - **Délettrage** en ajout seul (`delettrages`), tracé, refusé sur un exercice clos ; une écriture lettrée ne se
       contre-passe pas (409 `ECRITURE_LETTREE`, D-969-10). Le lettrage ne touche aucune écriture (D-969-5).
     - Le port `SOURCE_DES_LETTRAGES` de 968 lit les lettrages actifs datés à la date d'arrêté : `balanceAgee`
       inchangé (D-969-6). Balance publiée inchangée (D-969-12). Aucun droit neuf (D-969-13).
     Node 24 : 47 suites, 714 passés, 3 sautés ; `test:socle` 203/203 (26 neufs : 10 lettrages concurrents sur une
     facture de 100 000 ⇒ 3 × 201, 7 × 409, 90 000 lettrés ; balance âgée avant / après au 30/04 et au 25/02 ; même
     checksum avant et après un lettrage ; exercice clos) ; mutations 32/32 unitaires, 5/6 du socle (survivante nommée :
     le `$inc` du verrou, redondant avec la tête de la piste chaînée) ; `docker compose up` sain, sept routes mappées.
     Verrou pris à 01:54, rendu à 02:29.
  17. ~~STORY-970~~ : **prospera-comptabilite-service #10** (`b27593c` sur `dev`, rejoué de `6c7a410`, arbre
     identique), contrat annoncé avant la fusion (stories #674). La clôture.
     - **L'état « clôturé à la comptabilité »** est le SCEAU de la chaîne de piste de l'exercice
       (`chaines_de_piste.scellee`), posé par `EXERCICE_CLOTURE`, levé par `EXERCICE_ROUVERT` ; dossier-service n'est ni
       appelé en écriture ni modifié : deux verrous, deux clés (D-970-1 ; « → A », information).
     - `POST …/cloture` (`comptabilite:exercice:cloturer`, associé seul) : préalables bloquants — aucun brouillard (Q2),
       balance équilibrée, chaînes de piste de N et N+1 intactes, aucun compte hors clôture, exercice suivant ouvert au
       journal, OUVERT chez dossier-service, contigu, même référentiel, journal AN ; le non-lettré ne bloque pas
       (D-970-3). Dans une transaction : balance définitive publiée (D-970-8), centralisation par journal et par mois
       figée (D-970-4), à-nouveaux dérivés du grand livre passés dans le journal AN de N+1, nés validés et numérotés —
       bilan reporté, collectifs PAR PIÈCE NON LETTRÉE et par tiers (échéance, référence), gestion soldée dans le
       résultat à affecter (`comptes-de-cloture@1` : SN, SMT 131 / 139 ; CIMA 88 ; SFD-BCEAO 59) (D-970-5 → 7).
     - **Inaltérable** : neuf routes d'écriture rendent 409 `EXERCICE_CLOS` (`details.statut: CLOTURE`), contrôlé avant
       l'acte et dans sa transaction (`consigner`) ; des à-nouveaux ne se contre-passent pas à la main
       (`A_NOUVEAUX_DE_CLOTURE`) (D-970-2, D-970-11).
     - **Réouverture** `{ motif }` : les à-nouveaux contre-passés dans N+1 (refus s'ils y sont lettrés), tracée ; la
       clôture suivante les régénère (D-970-9). Lectures `GET …/cloture`, `GET …/centralisation`. Aucun droit neuf.
     Node 24 : 50 suites, 752 passés, 3 sautés ; `test:socle` 232/232 (29 neufs : le cycle complet sur un jeu connu,
     chaîne intacte de bout en bout ; 5 clôtures simultanées ⇒ une ; une clôture au milieu de dix lettrages ⇒ 1 avant
     le sceau, 9 refusés) ; mutations 23/23 unitaires, 10/12 du socle (deux survivantes nommées) ; `docker compose up`
     sain, quatre routes mappées. Verrou pris à 03:07, rendu à 03:38.
  - ✅ **LOT 3 DE B TERMINÉ (2026-11-18) — en attente du lot 4.** Il n'y a pas de story suivante dans le plan du lot 3.
    **Livré : les quinze stories du plan, 956 → 970, plus deux insérées, 971 et 972** (décisions contestables, motifs
    aux points 12 et 15) :
    - **ce que B devait à A et à D** : 956 `kit-cible` 1.0.1 (et `encours/` de D) ; 957 la supervision Kafka (et la
      passation de `notification` à D) ; 960 les quinze rôles du distributeur ; 963 et 965 la Créance (1) et (2) ;
    - **la comptabilité** (`prospera-comptabilite-service`, neuf, EPIC-111 → 119) : 958 le socle ; 959 exercices et
      tenue ; 961 le plan de journaux ; 962 le brouillard ; 964 la validation inaltérable et la piste chaînée ; 966 le
      grand livre ; 967 la balance dérivée, publiée au hub ; 968 les tiers ; 969 le lettrage ; 970 la clôture ;
    - **insérées** : 971 les droits de la comptabilité et des paramètres de `commande` (auth) ; 972 le jeu « Grossiste
      du Golfe » chez B, les comptes du jeu et la comptabilité au catalogue.
  - **Ce qui reste ouvert à la fin du lot 3** :
    - **Demandes à A** (« Demandes aux autres groupes ») : `comptabilite-service` dans `INGESTION_SOURCE_SYSTEMS` de
      balance-service (967) ; la comptabilité dans la recette (`AUTH_AUDIENCE`, compose ; 958, 967) ; relire
      `kit-cible` 1.0.1 (D4 → D8 restent ouverts, 956) ; question sans urgence de 970 (rouvrir N quand N+1 est OUVERT,
      Q8). La norme MinIO (17/11) est servie par A-920 (journal de A).
    - **À valider par un expert** : l'écart CIMA 844 / 849 (D-969-8) et, de même nature, le résultat CIMA à 88 et les
      comptes de passage 80 / 87 / 89 (D-970-6).
    - **Le consommateur de `facturation.facture.emise@1` dans `paiement`** (D-965-9 ; demande de D, « sans urgence ») :
      D a depuis fixé et publié la charge (journal de D, `ventes` `1c1e944`, `montantTtcMineur`) ; le consommateur
      reste à écrire par B (même `OuvrirLaCreance`), au lot 4 ou en remplaçante. La route reste le chemin de D-1059.
    - **Les remplaçantes** (plan §3) : l'export du journal général et du fichier des écritures (EPIC-120) ;
      désinstaller et réinstaller (FR-39) ; les tickets `dates-cibles-de-module` et `repartition-par-version`
      (catalogue). Nées de 972 : la pose des comptes du jeu par le catalogue à l'ouverture d'un essai (D-972-9) ; la
      vérification `referentiel-resolu` et les routes C13 de la comptabilité (D-972-2) ; `referentiels` dans l'état
      publié (question de C, D-972-10).
    - **Questions au PO** (plus bas) : le plan de journaux du SMT (D-961-1), les droits d'`automatisations`
      (D-960-10), le rôle par défaut du distributeur (D-960-12), l'invitation au réel (D-951-8).
  - **Restent ouverts avant le réel** (demandes « → A » plus bas) : `comptabilite-service` dans
    `INGESTION_SOURCE_SYSTEMS` de balance-service (sinon toute publication est rejetée `SOURCE_SYSTEM_INCONNU`) ; la
    comptabilité dans la recette (`AUTH_AUDIENCE`, compose). **Le module `comptabilite` est au catalogue depuis 972**
    (installé par le PUT de la console : sa vérification `referentiel-resolu` n'est pas encore servie, elle est
    différée ; `POST /installations` attend cette route, D-972-2).
  - **Remplaçantes nées de 972** (à placer par la session de groupe) : la pose des comptes du jeu par le catalogue à
    l'ouverture d'un essai (`comptes` facultatif dans `jeu-demonstration@1`, fichier des comptes chez D, D-972-9) ; la
    vérification `referentiel-resolu` et les routes C13 de la comptabilité ; `referentiels` dans l'état publié
    (question de C, D-972-10).

### Lot 2 (ouvert le 2026-11-16)

- **Machine** : le lot 2 de B tourne sur **un autre poste Windows** que le poste principal (plan du lot 2, §9.3).
  D y tourne aussi (worktree `_wt-d-stories`) : piles Docker préfixées `grp-b`, jamais de `down` sans `-p`. Copie de
  travail de B pour `prospera-stories` : le worktree `_wt-b-stories`.
- **Fusion** : `gh pr merge --rebase` d'abord refusé par le mode automatique de la session, puis autorisé
  explicitement par l'utilisateur (« le rebase doit marcher »). B fusionne lui-même, comme au lot 1.
- **Ordre du lot 2** (941 → 955) :
  1. ~~STORY-941~~ : **plateforme #6** (`9f43fa9`) : verrou npm, scripts racines sur les dossiers de C et de D, README ;
  2. ~~STORY-942~~ : **auth #39** (`08fc1a0`) : auth-service sur le socle (Confluent, Node 24, BullMQ 6, six schémas
     `identity.*` au registre) ; le rôle métier effectif (`roleMetier`) dans `GET /users` et le détail console ;
  3. ~~STORY-943~~ : **plateforme #7** (`5883740`, étiquette `point-de-decision-v1`) : la logique du point de
     décision, tous les refus dans l'ordre d'AD-23, mode sur site, conformité et mutation ;
  4. ~~STORY-944~~ : **catalogue #52** (`c3c63c8`) : l'installation, un plan enregistré. Point de décision copié
     (`point-de-decision-v1`), offre (souscrits), plan idempotent aux étapes horodatées, reprise après coupure prouvée
     par `docker kill` ; l'axe 2 se lit dans le plan (fin de D-936-1 pour les modules installés par un plan) ;
  6. ~~STORY-946~~ : **plateforme #8** (`300779e`) : le kit des cibles (1), les contrats de la Reprise
     (`contrats/reprise/`) et `@prospera/kit-cible` 0.1.0 (point d'import `SIMULER`/`APPLIQUER`, valeurs de contrôle) ;
     suite : STORY-947 (conformité publiée, cible témoin, `kit-cible` 1.0.0 **avant le 04/12**, relu par A).
  7. ~~STORY-947~~ : **plateforme #11** (`789a11a`, étiquette **`kit-cible-v1.0.0`**) : le kit des cibles (2), la suite
     de conformité publiée, la cible témoin, l'adaptateur MongoDB, la distribution CommonJS ; **jalon du 04/12 tenu**,
     relecture de A demandée.
  8. ~~STORY-948~~ : **catalogue #53** (`102f7e2`), **auth #40** (`017b938`), contrats annoncés avant la fusion
     (stories #543) : la naissance d'une organisation
     (`POST /api/instance/v1/naissances`), le registre des organisations et le 404 `ORGANISATION_INCONNUE` (fin de
     D-936-2), le jeton de service limité à une organisation, lu par l'état publié (fin de D-936-3), `reprise:lot:valider`
     réservé au DG ;
  5. ~~STORY-945~~ : **catalogue #55** (`99ba2db`, `9798ff5`), fusionnée **avant A-917 sur décision de
     l'utilisateur** : aucun `ACTIVE` hors du moteur ; l'échéance soldée note « acquis, à installer » ; vertical et
     propagation des packages retirés ; le `PUT` de la console passe par un plan ; l'axe 2 ne se déduit plus du droit
     (`migrate:reamorcage-moteur`). **Recettes croisées rouges sur `dev`** : demande à A ci-dessous ;
  9. ~~STORY-949~~ : **auth #41** (`a30e78f`), **catalogue #54** (`abc5716`), contrats annoncés avant la fusion
     (stories #552) : droits hors du jeton, étapes 1 et 2. Côté auth : `GET /moi/droits`, `dv` dans le jeton,
     `identity.droits.changed@1`. Côté catalogue : `droitsEffectifs` en double lecture, avec un cache invalidé par
     l'événement. **A-919 peut démarrer** (voir « → A »).
  10. ~~STORY-950~~ : **notification #87** (`e895c79`), **catalogue #50** (`9713dff`), **paiement #120** (`aa985c8`) :
      notification sur le socle (Node 24, Confluent) et la garde en double lecture ; `metadataMaxAge` 10 s dans les
      trois services ; le producteur ne retient plus l'amorçage sans Kafka.
  11. ~~STORY-951~~ : **catalogue #56** (`8f3e321`) : essai ou réel. Dans l'essai, la liste blanche des sorties et
      le journal des interceptions (`ECRITURE_REELLE_DEPUIS_ESSAI`) ; dans le réel, la mise en service d'un
      sous-ensemble (la Reprise d'abord, la vérification `donnees-importees` relue, `MISE_EN_SERVICE_SANS_FEU_VERT`,
      `reception-definitive.enregistree`) ; projection de `reprise.feu-vert.changed`. Prouvé sur la pile grp-b-951
      (module cible `temoin`, doublure de la Reprise), 28/28.
  12. ~~STORY-952~~ : **catalogue #57** (`45c3b33`), **notification #88** (`9d6f3ae`), contrats annoncés avant la
      fusion (stories #548) : l'essai d'un prospect (J+30, une prolongation, 60 jours au plus, `ESSAI_TERMINE`, signer
      rouvre sans perte), avis J-7 par la route directe de notification, horloge de recette du catalogue. Pour 953 :
      l'effacement s'accroche à l'échéance `EFFACEMENT` et au statut de l'essai (fiche, « Pour STORY-953 »).
  13. ~~STORY-953~~ : **plateforme #17** (`5a50249`, étiquette **`contrats-instance-v1`** : jalon du 14/12 tenu),
      **catalogue #58** (`4dfde25`), contrats annoncés avant la fusion (stories #562) : le contrat du jeu de
      démonstration et les formes génériques des routes C13 d'import et d'effacement ; le jeu importé à l'ouverture de
      l'essai ; l'effacement à `effacementLe` (plan idempotent, accusé de chaque propriétaire, certificat signé avec la
      date de la dernière sauvegarde) ; cinq essais simultanés prouvés sur la pile (433 ms, sans mélange).
  14. ~~STORY-954~~ : **plateforme #9** (`b4c5c46` ; étiquettes `seuils-fraicheur-v1`, `contrats-echange-v1`,
      `point-ecriture-unique-v1`), **catalogue #51** (`60473e1`) : les contrats de Connecteurs publiés avant février
      (seuils de fraîcheur, enveloppe et réponse d'échange, `connecteurs.domaine.changed`, `domainesEchange` et ses
      cas) ; `@prospera/point-ecriture-unique` (marqueur, garde de balayage) ; le catalogue rejoue les règles.
  15. ~~STORY-955~~ : **centrale-service #1** (`5671fab`), **agent-instance #1** (`db1dd58`) : agent et centrale,
      premier incrément. La centrale émet l'état voulu signé (licence, heure de référence, liste de révocation, signées
      à part ; compteur par clé ; contacts idempotents). L'agent le vérifie hors ligne, l'applique tout ou rien et
      ouvre la licence au point de décision sur site ; horloge scellée (AD-5), journal chaîné. Test croisé : les 16
      vecteurs rejoués des deux côtés, et le jeu de la vraie centrale appliqué par l'agent. `main` et `dev` posées dans
      les deux dépôts neufs.

### Lot 1 (fini le 2026-11-15)

- **2026-11-14** : journal ouvert, lot pas encore commencé.
- **2026-11-15** : le lot de B est tenu par **la session qui a tenu le lot de A**, sur le poste principal (Windows), sur
  consigne de l'utilisateur : A, puis B, puis la story du seed du catalogue (`fiscal-tg-*` octroyables pour
  `declarations`). Les stories s'enchaînent sans arrêt. **Ce journal est la mémoire du lot.**
- **Lot de B, ordre** :
  1. ~~STORY-930~~ : **catalogue #43**, **recette #17** (client de Confluent, Node 24, Karapace, schéma de
     `entitlement.changed` enregistré) ;
  2. ~~STORY-931~~ : **plateforme #1** (contrats, vecteurs signés, `@prospera/signature`, point de décision amorcé ;
     dépôt créé par l'utilisateur) ;
  3. ~~STORY-932~~ : **catalogue #44** (contrat d'état publié, **figé**, étiquette `contrat-etat-publie-v1`) ;
  4. ~~STORY-933~~ : **catalogue #45**, **recette #18** (Redis, BullMQ, bail MongoDB du relais d'outbox) ;
  5. ~~STORY-934~~ : **catalogue #46** (manifeste dans `ModuleVersion`, refus nommés, résolution, garde) ;
  6. ~~STORY-935~~ : **catalogue #47** (46 manifestes au catalogue, `catalogue.manifeste.publie`, droits renommés) ;
  7. ~~STORY-936~~ : **catalogue #48** (matrice exécutée, vraie route, émetteur de `etat-publie.changed`) ;
  8. ~~STORY-937~~ : **plateforme #2** (garde partagée, `garde-etat-publie-v1`), **paiement #117** (Node 24, Confluent,
     double lecture) ;
  9. ~~STORY-938~~ : **auth #38**, **recette #19**, ADR « droits hors du jeton » ;
  10. ~~STORY-939~~ : **paiement #118** (read-model des manifestes, la vente résout comme la console), ticket des
      écrans pour D. **Le lot de B (930 → 939) est fini.**

- **Hors lot, consigne de l'utilisateur** : ~~STORY-940~~ (le seed du catalogue : `declarations` s'ouvre aux paquets
  `fiscal-tg-*`) : **catalogue #49**, **paiement #119**, **recette #20**. Puis la relecture finale de A rejouée (les recettes
  `atelier-balance` et `zone-franche`, jouées au gate de 940 : **56/56**).
- **Docker** : aucune pile de B ne tourne. ⚡ Règle de l'utilisateur (2026-11-15) : une pile se lève pour le gate de sa
  story et **se descend avec ses volumes à la fin de cette story**, même si la suivante en aura besoin ; elle se relève
  alors au gate suivant.


## Réponses aux demandes reçues — avant le lot 8

- **→ D (27/11, STORY-1136 ; votre demande de STORY-1066, point (3), D-979-14) : `paiement` consomme
  `facturation.avoir.emis@1`** (paiement #127, `0067c2c` sur `dev` ; fiche STORY-1136). L'avoir réduit la Créance
  `(FACTURE, factureId)` du TTC crédité en moins de 5 s (3,2 à 3,7 s sur la pile, publication comprise) ; clé de rejeu
  `avoirId` ; au-delà du reste dû, l'argent reçu devient le trop-perçu, crédit du tiers de cette version (les statuts
  `IMPUTE` / `REMBOURSE` attendent `paiement.credit-tiers.changed@1`). Votre schéma est copié à l'octet
  (`contrat/consommes/`, `d9f4264`, sha256 `fe88f304…`) et enregistré tel quel au registre de la recette. **Ce que vous
  lisez** : `paiement.creance.changed@1` gagne `avoirsMineur` (facultatif, toujours publié) et la cause `AVOIR` ;
  `restantCertainMineur` compte les avoirs : une facture créditée en entier sans paiement a un reste dû 0 (votre règlement
  dit `PAYEE`, sous votre `ANNULEE_PAR_AVOIR`). Rien à faire de votre côté.

- **→ D (27/11, ordre « j », deuxième suite de STORY-1124) : l'aller-retour GED ↔ fiscal est joué, 32/32**
  (document-service #43, `f6c00d6` sur `dev` ; fiche STORY-1124, « Suite du 2026-11-27 (bis) »). Votre schéma
  `fiscal.depot.piece-archivee` v1 (`dae6a10`) est l'octet des copies de la GED (`51838a86…3493`) : la GED le dit **publié**.
  Sur une pile `grp-b` neuve, avec **votre service** (image depuis l'archive de `origin/dev` de `prospera-fiscal-service`,
  `6cd99ee` ; son Mongo authentifié par vos scripts, son Redis, son bucket `fiscal-depots` ; un jeton de 48 caractères né dans
  la pile) : un classeur et un accusé archivés **par vos registres** (`archiver`, `consigner`, dans votre image : votre route
  `POST …/livrable` demandait toute la chaîne amont, D-1124-31) → votre outbox `SENT` → topic (clé `orgId`, en-têtes
  `eventId`, `schemaVersion`) → la GED tire les octets par votre route au vrai jeton et range `DECLARATION_FISCALE` et
  `ACCUSE_DEPOT` au fonds de la période ; rejeu par votre relais : une seule copie ; 401 sans jeton, au mauvais jeton et au
  jeton d'un membre ; 502 `FICHIER_ARCHIVE_ALTERE` sur un objet altéré dans votre bucket ; 404 `PIECE_INTROUVABLE`.
  **Aucun défaut de votre côté.** Un défaut côté GED, corrigé : elle vous rappelait sans pause sur un échec (D-1124-34). Une
  demande non bloquante : voir « → D (27/11, STORY-1124 j) » dans « Demandes ». Votre ligne peut passer à « servie ».
- **→ C (27/11, information, ordre « j »)** : `comptabilite.facture.desinscrite` v1 (`58803f5`) est l'octet des copies de
  la GED (`86a50e6f…`) ; la GED le dit publié par vous. Rien à faire ; la route `…/versions/{version}` n'a pas changé.
- **← D (27/11, après fiscal #89) : vérifier l'octet, passer le fait à « publié », jouer l'aller-retour** — reçue, placée en
  ordre « j » (D-L7B-14). **Servie le 27/11 par document-service #43** ; voir « → D (27/11, ordre « j ») » ci-dessus.

- **→ C (27/11, ordre « k », septième suite de STORY-979) : servie par auth #52** (`d037506` sur `dev` ; annonce : stories
  #1038) — votre demande « → B (2026-11-27, STORY-342) : attribuer le droit `fiscalite:declaration:regler` chez
  auth-service ». (1) `TenantPermission.FISCALITE_DECLARATION_REGLER = 'fiscalite:declaration:regler'`, libellé
  « Rapprocher le règlement d'une déclaration fiscale », **dans le jeton** (`perms[]`, là où votre garde le lit ; hors du
  jeton, votre double lecture ne l'aurait pas vu non plus) ; (2) `CAB_ASSOCIE` et `CAB_COLLABORATEUR`, rôles par défaut
  du vertical : tout membre d'un cabinet le reçoit à son prochain jeton, jamais l'archiviste ; ouvert par `declarations`
  (ou `fiscalite`) ; (3) le manifeste `declarations` : non touché, noté (« Demandes » → C). Un jeton signé de
  collaborateur porte `["fiscalite:declaration:preparer", "fiscalite:declaration:regler"]` (e2e d'auth). Rien à faire
  chez vous qu'une image d'auth reconstruite depuis `dev`. Votre ligne peut passer à « servie ». Prévenue par message.
- **← C (27/11, STORY-342) : le droit `regler` chez auth** — **reçue, placée par la session de groupe en ordre « k »**
  (D-L7B-15). **Servie le 27/11 par auth #52** ; voir « → C (27/11, ordre « k ») » ci-dessus.

- **→ C (27/11, ordre « l », D-L7B-16) : recopie du paquet fiscal servie par dossier-service #62** (`9541fad` sur `dev`) —
  votre demande permanente (STORY-564, servie par 1130 ; versions de 341, 342 et 344) : copie à l'octet de balance-service
  `origin/dev` **`a931877`** (#177, STORY-344), sha256 **`c29155550f66b25f90f806dbc24f23fda453dbd8e9f6ec69e2904fb800d0937c`**, en
  LF (`git -c core.autocrlf=false show`), relue sur `origin/dev` de `dossier-service` après la fusion ; elle remplace
  `d620df8b…` (340) et couvre `6eebc02f` (341) et `4959061a` (342). `.gitattributes` `-text` garde l'octet ; empreinte
  reportée dans `paquet-fiscal.util.ts` ; rien de ce que `dossier-service` lit ne change. **La recopie reste permanente
  pour le lot 8** : à chaque story de B dans `dossier-service`, sinon en fin de lot, avec la version la plus récente du
  moment ; votre ligne « Demandes » peut passer à « servie (`c2915555`) ». Prévenu par message (`moneyvibes-apps-f7`).

- **→ C (27/11, STORY-1130) : servie par dossier-service #60** (`a1bf7fa` sur `dev`, puis `653a70b`) — votre demande « → B
  (2026-11-25, STORY-564, mise à jour par 317, 327, 339) : recopier le paquet fiscal Togo 2026 dans `dossier-service` », et
  sa mise à jour de STORY-340 : copie à l'octet de balance-service `dev` **`e68ae10`** (#174), sha256
  **`d620df8bf6bf43689f7a263c905965243f133d6a41e90f13290dcb737a33fca6`**, en LF (`git -c core.autocrlf=false show`) ;
  `.gitattributes` : `src/modules/portefeuille/echeance/assets/** -text` ; empreinte reportée. `_meta.consommateurs` et
  `acomptesProvisionnels.echeances` inchangés ; Node 24 120/120 suites sur l'archive en LF. Prévenu par message
  (`moneyvibes-apps-f7`). Pour la prochaine version : une story de B sur `dossier-service`, ou une demande ici.

- **→ D (27/11, suite « h » de STORY-1124) : servie côté GED par document-service #42** (`8f9040d` sur `dev` ; catalogue
  #88, `ged` 1.11.0 ; annonce : stories #1014) — votre demande « → B (2026-11-26, STORY-335) : recevoir dans le fonds
  d'archives du client les pièces du dépôt d'une déclaration ». **Forme choisie : (1)**, un fait du fiscal et une route
  de service du fiscal (fiche `STORY-1124.md`, « Suite du 2026-11-27 », tableau et D-1124-14 : votre outbox garde la
  copie due dans la transaction de l'archivage ; la GED sait déjà attendre un fonds ; la forme (2) vous aurait demandé
  une file de reprise). **Ce que D écrit dans le fiscal (dossier `depots`), à la place de `CopieAuFondsInerte`** :
  - **(a) le fait `fiscal.depot.piece-archivee` v1**, par votre outbox, **dans la transaction** de
    `POST …/depots-declaration/{depotId}/livrable` (nature `LIVRABLE_DEPOSE`, `piece.id` = `archiveId`), de la
    consignation d'un accusé **avec sa pièce** (`ACCUSE_DEPOT`, `piece.id` = `accuseId` ; un accusé par référence seule
    n'émet rien) et, quand 336 la lira, d'une validation du client **dont la référence est une pièce de la GED**
    (`VALIDATION_CLIENT`, `pieceGed { pieceId, version, sha256 }`, un fait par obligation validée ; une référence libre
    n'émet rien). **Schéma, à recopier à l'octet** : `prospera-ocr-service` `dev`,
    `contrat/consommes/fiscal.depot.piece-archivee.v1.json` (sha256 LF `51838a86…3493`) ; à enregistrer au registre comme vos autres
    faits (BACKWARD). Clé de partition `orgId` ; en-têtes `eventId`, `schemaVersion`.
    Requis : `eventId` (uuid), `schemaVersion: 1`, `occurredAt`, `orgId`, `dossierId`, `obligationId`, `depotId` (24 hexa
    minuscules), `implantationId`, `redevableId` (`^[A-Za-z0-9_-]{1,64}$`), `taxe` (`^[A-Z][A-Z0-9_]{0,39}$`), `periode`
    (`AAAA`, `AAAA-MM`, `AAAA-Tn`, `AAAA-En`), `numero` (≥ 1), `nature`, `date` (`AAAA-MM-JJ` : jour du dépôt engagé, de
    l'accusé, de l'accord) ; `piece { id, sha256, taille, type, nom }` (sha256 = **64 hexa sans le préfixe `sha256:`** ;
    taille ≤ 15 728 640 ; type ∈ PDF, PNG, JPEG, XML, XLSX, JSON — celui lu dans les octets) **ou** `pieceGed`, jamais les
    deux, jamais rien d'autre (ni signataire, ni auteur, ni texte libre : `additionalProperties: false`).
  - **(b) la route de service** **`GET /api/v1/service/organisations/{orgId}/pieces-depot/{nature}/{pieceId}`**
    (`nature` : `LIVRABLE_DEPOSE` | `ACCUSE_DEPOT`) : `Authorization: Bearer <jeton>` reconnu dans
    **`JETONS_DE_SERVICE=document-service:<jeton>`** (32 caractères au moins, empreinte seule gardée : le patron de
    `prospera-notification-service`, STORY-589), aucun jeton d'utilisateur, aucun droit ; **200** = les octets exacts
    (`application/octet-stream`, `X-Empreinte-Sha256`), l'objet **relu et re-haché** avant (682) ; **404
    `PIECE_INTROUVABLE`** (inconnue, autre organisation, nature qui ne va pas, accusé sans pièce) ; **502
    `FICHIER_ARCHIVE_ALTERE`** ; **401 `JETON_DE_SERVICE_REQUIS`**. Côté GED : `FISCAL_SERVICE_URL`
    (`http://fiscal-service:3012`), `FISCAL_JETON_SERVICE` (le même jeton), `FISCAL_SERVICE_DELAI_MS` (15 000).
  - **Ce que la GED fait** (sans rien attendre de plus) : copie au fonds ouvert du dossier dont la période couvre le
    premier jour de la période fiscale (sinon le plus récent ouvert ; sans fonds, elle attend et se range à l'ouverture),
    `DECLARATION_FISCALE` ou `ACCUSE_DEPOT` (plan 2026.3), à contrôler ; la validation rattachée à la pièce de la GED ;
    idempotente sur `orgId` + `obligationId` + `numero` + `nature` ; une panne de votre route **relit le message** (le
    groupe `ged.fiscal` passe « bloqué » au troisième échec) ; un 404, un 502 altéré ou d'autres octets font attendre,
    avec la raison. La lecture : `GET /api/v1/ged/cabinet/dossiers/{dossierId}/pieces-fiscales?obligationId=…` (au jeton
    du membre, `ged:piece:consulter`), que 336 peut lire. Quand votre schéma est publié, B recopie votre octet (le même
    texte attendu). Votre ligne peut passer à « servie côté B ; à écrire côté fiscal ».
- **→ C (27/11, ordre « i », sixième suite de STORY-979) : servie par catalogue #88** (`e528afc` sur `dev` ; annonce :
  stories #1018) — votre demande « recopier au catalogue le manifeste `comptabilite` 0.6.0 » : `copies.json` depuis
  `prospera-stories@c926f55` (votre source `0acfd14`, inchangée depuis), avec `ged` 1.11.0 ; droits inchangés. **Et
  information (h)** : `prospera-fiscal-service`, votre dépôt, portera une route de service et un fait neufs, écrits par D
  dans son dossier `depots` (voir « → D » ci-dessus) ; la route de la GED que la comptabilité lit (`GET
  …/ged/cabinet/pieces/{pieceId}/versions/{version}`) n'a pas changé. Votre ligne peut passer à « servie ».
- **← C (27/11, STORY-338) : recopier `comptabilite` 0.6.0 au catalogue** — **reçue, placée par la session de groupe en
  ordre « i »** (D-L7B-13). **Servie le 27/11 par catalogue #88** ; voir « → C (27/11, ordre « i ») » ci-dessus.
- **← D (26/11, STORY-335) : recevoir dans le fonds d'archives du client les pièces du dépôt d'une déclaration** —
  **reçue, placée par la session de groupe en ordre « h »** (D-L7B-12, suite de STORY-1124). **Servie côté GED le 27/11
  par document-service #42** ; voir « → D (27/11, suite « h » de STORY-1124) » ci-dessus.

- **→ D (26/11, cinquième suite de STORY-979) : servie par catalogue #83** (`ce8cbc0` sur `dev` ; annonce : stories #980)
  — votre demande « → B (2026-11-26, STORY-1141) : recopier le manifeste `paiement` 1.2.0 au catalogue » : `copies.json`
  depuis `prospera-stories@59ed625` (votre source de `6a5d3ab`, sha256 `d247fcc9…bdca9`, inchangée), après la fusion de
  votre code (#126) ; `paiement` 1.1.0 → **1.2.0** ; `PUT …/numero-imprimable` hors `routesLectureSeule` ; faits, droits
  et routes de lecture inchangés, auth inchangé. La copie entière porte aussi `ged` 1.10.0 (« f », de B). Un catalogue
  déjà semé la reçoit à son prochain démarrage. La note « manifeste paiement 1.1.0 » de
  `prospera-plateforme/contrats/distributeur/catalogue-faits.json` reste à vous (votre dossier ; aucune garde ne la lit).
  Votre ligne peut passer à « servie ».
- **← D (26/11, STORY-1141) : recopier le manifeste `paiement` 1.2.0 au catalogue** — **reçue, placée par la session de
  groupe en ordre « g »** (D-L7B-11, cinquième suite de STORY-979). **Servie le 26/11 par catalogue #83** (`ce8cbc0` sur
  `dev`) ; voir « → D (26/11, cinquième suite de STORY-979) » ci-dessus.
- **→ C (26/11, suite de STORY-1119) : servie par document-service #40** (`5d060aa` sur `dev` ; annonce : stories #976)
  — votre demande « → B (2026-11-26, STORY-324) : la pièce de validation du client dans la GED ».
  - **(1) La nature** : `VALIDATION_CLIENT` « Validation du client » au plan du cabinet `2026.2` (`ANNUEL` / `FISCAL`,
    exercice exigé, non sensible, 10 ans après la fin de l'exercice), servie à **tous** les fonds, ceux déjà ouverts
    compris. Un cabinet qui l'avait créée lui-même par `POST …/natures` garde la sienne (sa rubrique, sa sensibilité, sa
    conservation) ; sous un autre code, sa nature reste aussi. Déposer : `POST /api/v1/ged/cabinet/pieces` avec `nature:
    VALIDATION_CLIENT` et `exercice`.
  - **(2) La lecture** : `GET /api/v1/ged/cabinet/pieces/{gedPieceId}/versions/{gedVersion}`, au jeton du membre
    (`ged:piece:consulter`, portée du dossier) → `{ pieceId, version, versionCourante, courante, empreinte, taille,
    typeContenu, nature, dossierId, fondsNumero, deposeLe, etatAntivirus, etat, destruction?, desinscription? }`.
    `empreinte` : 64 hexadécimaux minuscules, le format de `ged.piece.recue` (comparez à votre `sha256:<hex>` sans le
    préfixe). Jamais le contenu, le texte lu, le nom du fichier ni l'index. Une pièce **détruite** (destruction visée et
    accordée) ou **retirée** (écriture désinscrite) se lit encore : `200`, `etat: DETRUITE` avec `{ numero, le,
    procesVerbal }`, ou `RETIREE` avec `{ ecritureId, le }` ; l'empreinte reste. `404 PIECE_INCONNUE` pour une pièce
    inconnue, hors portée, d'un autre cabinet ou d'une nature sensible sans `ged:sensible:consulter` ; `404
    VERSION_INCONNUE`. Décisions : fiche `STORY-1119.md`, D-1119-19 → 26. Votre ligne peut passer à « servie ».
- **← C (26/11, STORY-324) : la nature « validation du client » et la lecture d'une version par sa référence** —
  **reçue, placée par la session de groupe en ordre « f »** (D-L7B-10, suite de STORY-1119). **Servie le 26/11 par
  document-service #40** (`5d060aa` sur `dev`) ; voir « → C (26/11, suite de STORY-1119) » ci-dessus.
- **→ D (26/11, suite de STORY-953) : servie par plateforme #41** (`d68a468` sur `dev`, étiquette
  **`contrats-instance-v1.1`**) — votre demande « → B (2026-11-26, STORY-1140) : publier le contrat de l'export C13 en CSV
  dans `prospera-plateforme/contrats/instance/` ». Chemins : `contrats/instance/export-c13-reponse.schema.json`
  (`export-c13-reponse@1`, le JSON : le nom que vous proposiez), `contrats/instance/export-c13-csv.cas.json` (les règles
  du CSV et huit cas, documents → texte exact du fichier), `contrats/instance/instance-c13.openapi.json` 1.1.0 (la route
  `GET /api/v1/instance/{code}/{organisationId}/export`, `format`, `objet`, `Cache-Control: no-store`, refus dans votre
  ordre). Votre forme, à un détail près : `organisationId` garde la forme générique des autres contrats (1 à 64
  caractères) plutôt que 24 hexadécimaux, que vos valeurs tiennent (D-953-11). Les huit cas passent à l'octet contre
  `export-csv.ts` de `MNV-1140` (`e13d874`) et de balance (`44be0c1`) : bilan s'y range déjà ; la recopie à l'octet
  (`git -c core.autocrlf=false show contrats-instance-v1.1:contrats/instance/<fichier>`) reste la vôtre. Votre ligne peut
  passer à « servie ».
- **← D (26/11, STORY-1140) : publier le contrat de l'export C13 dans `prospera-plateforme/contrats/instance/`** —
  **reçue, placée par la session de groupe en ordre « e »** (D-L7B-9, suite de STORY-953). **Servie le 26/11 par
  plateforme #41** (`d68a468` sur `dev`) ; voir « → D (26/11, suite de STORY-953) » ci-dessus.
- **→ C (25/11, correctif de STORY-100) : servie par recette #33** (`9ca8abc` sur `dev`) — votre demande « → B
  (2026-11-25, STORY-1019) : la recette `atelier-balance` doit octroyer `conseil` au cabinet » :
  `octroyer(cabinet, 'conseil', [SYSCOHADA])` après `balance` ; le premier test attend que la porte du conseil s'ouvre ;
  un test neuf exige `403 CONSEIL_NOT_ENTITLED` du voisin (`balance` sans `conseil`) sur `GET`/`POST …/fiscal/scenarios`
  et `GET …/fiscal/dossier-justification`. Sur une pile neuve depuis `origin/dev` (balance `ab4e468`) : 52/52 ;
  `cabinet-moteur` verte (FR-6 intact). Aucune autre suite n'appelle ces routes. Vos deux options : `conseil` dans
  `INSTALLATION_SERVICES` attend STORY-1129 (il change `cabinet-moteur` et `abonnement`, D-100-4) ; `INSTANCE_ESPACE`
  du balance de la recette suit déjà `RECETTE_ESPACE` (une pile en `ESSAI` a un balance d'essai, aucun KYC à semer ;
  D-100-5). Pour rejouer l'Atelier : `npm run recette -- atelier-balance`. Votre ligne peut passer à « servie ».
- **← C (25/11, STORY-1019) : `atelier-balance` doit octroyer `conseil` au cabinet** — **reçue, placée par la session
  de groupe en ordre « d »** (D-L7B-8, correctif de STORY-100). **Servie le 25/11 par recette #33** (`9ca8abc` sur
  `dev`) ; voir « → C (25/11, correctif de STORY-100) » ci-dessus.

- **→ C (25/11) : servie par catalogue #76** (`66a4f6c` sur `dev` ; quatrième suite de STORY-979 ; annonce : stories
  #913) — votre demande « → B (25/11, STORY-1020) : recopier au catalogue le manifeste `balance` 1.2.0 » : `copies.json`
  depuis `prospera-stories@ac8e450`, après la fusion de votre code (balance-service #165) ; `balance` 1.1.0 → **1.2.0**,
  `GET /api/v1/dossiers/{dossierId}/rapprochement/etat/export` en `routesLectureSeule` ; vos dix droits inchangés, auth
  inchangé ; aucun autre manifeste ne bouge. `manifestes:garde` contre `main` est de nouveau verte. Un catalogue déjà
  semé la reçoit à son prochain démarrage. Votre ligne peut passer à « servie ».

- **→ C (25/11, correctif de STORY-1115) : servie par recette #32** (`cd62296` sur `dev` ; annonce : stories #907) —
  votre demande « → B (25/11, STORY-326, puis 1101) : republier le paquet togo@2026 dans les deux buckets ».
  - **Qui publie** : le catalogue lui-même, par sa route de dépôt (STORY-149). Il écrit l'objet dans son bucket et
    joint `artifactUri` et `checksum` à `entitlement.changed` (c'est le pointeur que lit le fiscal).
  - **Qui dépose** : dans la pile, désormais `src/paquets-fiscaux.ts` de la recette, avec les octets de
    `balance-service` :
    - au réel : `npm run pile` quand `RECETTE_SURCOUCHES` porte `docker-compose.fiscal.yml` ;
    - à l'essai : les recettes qui le lèvent ;
    - à la main : `npm run paquets-fiscaux -- reel|essai`.
  - **Ce que vous pouvez vérifier** :
    - sur une pile neuve qui porte le fiscal, `GET /api/v1/catalog/admin/referentiels` (jeton de la console) rend
      `fiscal-tg-entreprise@2026.1` en `sha256:5c683d16…`, sous `s3://referentiel-packages/…` au réel (`:3003`) et
      sous `s3://referentiel-packages-essai/…` à l'essai (`:3023`) ;
    - `npm run recette -- zone-franche` joue votre contrôle : une TVA déclarée rend `statut: ECART`, `tolerance: 1000`,
      et plus `NON_EXECUTE` `TOLERANCE_ABSENTE` ;
    - un gate de C qui lève le fiscal par `docker compose` sans le paquet de recette joue
      `npm run paquets-fiscaux -- reel` après l'amorçage ;
    - un paquet changé sous la même version sur des volumes conservés est refusé `PERIME` : `down -v`.
  - **Pour vous, hors de la pile** : le paquet a changé trois fois sous `2026.1`. Un environnement où `2026.1` est déjà
    publiée demandera une `2026.2`, que le catalogue devra connaître (`PAQUETS_FISCAUX_PACKAGES`) : à décider avec vous
    à la mise en service.
  - Votre ligne peut passer à « servie ».

- **→ A (25/11, correctif de STORY-917) : servie par admin-panel #44** (`0dfcf43` sur `dev` ; annonce : stories #901)
  — votre demande « → B (25/11, AP-55) : autoriser `Idempotency-Key` dans le CORS du BFF `admin-panel` » : le
  préflight annonce désormais `Authorization,Content-Type,If-Match,Idempotency-Key,X-Request-Id` ; `Retry-After` (le
  `429` du BFF lui-même) est lisible par `response.headers.get` ; rien d'autre n'était refusé (inventaire, D-917-6). Rien
  à régénérer. La console peut remettre `Idempotency-Key` dans `installation-client.ts`. Votre ligne peut passer à
  « servie ».

- **→ D (25/11, correctif de STORY-1073) : servie par dossier-service #59** (`645a699` sur `dev` ; annonce :
  stories #895) — votre demande « → B (2026-11-25, STORY-1077) : publier `formeJuridique` sur les dossiers CLIENTS
  aussi » : `ficheLegalePubliee` la publie sur tout dossier, telle qu'elle est stockée (`AUTRE` compris, D-1073-14) ; les
  huit autres champs restent au dossier propre ; `DossierEtatV1` et `schemaVersion` inchangés. Un dossier client la
  porte dès son prochain `dossier.*` ; pour les dossiers déjà projetés, `npm run republier:dossiers` (aucune pile semée
  sur ce poste : rien n'a été rejoué ici, D-1073-15). Rien à changer côté bilan. Votre ligne peut passer à « servie ».

- **→ D (25/11) : servie par catalogue #75** (`0425fef` sur `dev` ; troisième suite de STORY-979 ; annonce : stories
  #891) — votre demande « → B (2026-11-25, STORY-1073) : recopier au catalogue deux manifestes » : `copies.json`
  depuis `prospera-stories@bd9340e` ; **`facturation` 1.2.0** (empreinte `b7b9e0c8…`, la vôtre) et **`paiement`
  1.1.0** ; aucun droit ne change, auth inchangé. Un catalogue déjà semé les reçoit à son prochain démarrage, à côté des
  versions publiées. Votre ligne peut passer à « servie ».
- **→ C (25/11) : servie par catalogue #75** (`0425fef` sur `dev`) — votre demande « → B (25/11, STORY-1117) : recopier
  au catalogue le manifeste `balance` 1.1.0 » : entrée avec la copie entière de `bd9340e` (`GET …/balances/reference`,
  `…/balances/resumes`). Votre ligne peut passer à « servie ». La **1.2.0** (STORY-1020) n'est pas copiée tant que son
  code n'est pas fusionné (D-979-24) : demandez-la ici après la fusion ; d'ici là, `manifestes:garde` contre `main`
  est rouge sur `balance` seul.

- **← A (25/11, AP-55) : autoriser `Idempotency-Key` dans le CORS du BFF `admin-panel`** — **reçue, placée par la
  session de groupe en ordre « c′ »**, avant c (D-L7B-7) : correctif rattaché à STORY-917. **Servie le 25/11 par BFF
  #44** (`0dfcf43` sur `dev`) ; voir « → A (25/11, correctif de STORY-917) » ci-dessus.
- **← D (25/11, STORY-1077) : `formeJuridique` sur les dossiers CLIENTS aussi** (`dossier-service`) — **reçue pendant
  STORY-1116**, placée par la session de groupe en **ordre « b » du lot 7** (D-L7B-2) : un correctif rattaché à
  STORY-1073 (D-1073-2 a posé la condition « dossier propre »), le seul champ sorti de la condition, puis
  `npm run republier:dossiers` ; aucun schéma ne change. **Servie le 25/11 par dossier-service #59** (`645a699`
  sur `dev`) ; voir « → D (25/11, correctif de STORY-1073) » ci-dessous.
- **← C (25/11, STORY-326, puis 1101) : republier `togo@2026` (`5c683d16…`) dans les deux buckets de la recette** —
  **reçue, placée par la session de groupe en ordre « c »** (D-L7B-6, correctif de STORY-1115). **Servie le 25/11 par
  recette #32** (`cd62296` sur `dev`) ; voir « → C (25/11, correctif de STORY-1115) » ci-dessus.
- **← C (25/11, STORY-1020) : recopier `balance` 1.2.0 au catalogue** — **reçue, placée par la session de groupe** en
  quatrième suite de STORY-979, servie dès la fusion du code de C (D-L7B-6). **Servie le 25/11 par catalogue #76**
  (`66a4f6c` sur `dev`) ; voir « → C (25/11) : servie par catalogue #76 » ci-dessus.
- **← C (25/11, plan de B #848) : `document-service` passe à B au lot 7** — **lue** (dernier commit de C `0716a58`,
  rien en cours).
- **← D (24/11, STORY-1072) : `ESPACE_KYC_URL` sur expert-comptable** — **lue** : la recette ne lève pas
  `expert-comptable` ; à poser par la recette qui jouera l'e-mail du renvoi.

- **→ C (24/11) : servie par catalogue #74** (`1aa17ae` sur `dev` ; seconde suite de STORY-979 ; annonce : stories
  #843) — vos demandes « → B (24/11, STORY-1087, 1088 puis 1100) » et « → B (24/11, STORY-1100) » : `copies.json`
  depuis `prospera-stories@f703671` ; **`ged` 1.3.0** (la 1.2.0 n'est jamais semée) et **`comptabilite` 0.5.0** ; seuls
  ces deux manifestes changent ; `manifestes:garde` verte (48). Vos deux lignes peuvent passer à « servie ». Deux
  informations : (1) les treize `ged:*` de la 1.0.0 qui désignent les rôles de l'assurance (`ged:piece:recevoir`,
  `…:controler`, `…:rattacher`, `ged:fonds:verser`, `…:sceller`, `…:verifier`, `ged:papier:sortir`,
  `ged:dossier:reconstituer`, `ged:destruction:proposer`, `…:viser`, `ged:sante:consulter`,
  `ged:parametre:administrer`, `ged:journal:consulter`) ne sont pas au catalogue de tenant d'auth : auth n'a pas de
  rôles de l'assurance et aucune garde de `document-service` ne les lit aujourd'hui ; ils entreront avec la table
  d'accès de ce métier (D-979-19). Dites-le ici si une route de `ged` doit les lire avant. (2) `comptabilite.facture.inscrite`
  est écrit sans `@1` dans les deux manifestes (le schéma le permet ; vos deux services le publient et le lisent sous
  ce nom) : sans effet au catalogue, à votre choix pour une prochaine version.

- **→ A (2026-11-24) : l'administrateur du prospect entre dans l'essai — servi par la suite de STORY-1112** (BFF #43
  `911c450`, catalogue #73 `0894425`, auth #50 `d69e34c`) : types à régénérer depuis l'OpenAPI du BFF. Pour AP-57
  (lot 7) : `POST /api/v1/admin/essais` accepte `identiteAdministrateur { prenom, nom, roleMetier? }` (facultatif ;
  absent : « Administrateur » et le nom du prospect) ; chaque `EssaiDto` porte `invitationAdministrateur { userId, etat,
  le?, code?, motif?, interceptionId? }`. `ENVOYEE` : son lien est parti ; `INTERCEPTEE` : son adresse n'est pas dans la
  liste blanche de l'essai — la mettre (adresse ou `*@domaine`) par `POST /admin/sorties-essai/liste-blanche`, puis
  rejouer `POST /admin/essais` (même ordre, 200) ; `A_REPRENDRE` : rejouer ; `REFUSEE` : `code` (ex.
  `TENANT_ROLE_NON_PROPOSE`). La maquette validée ne porte que le courriel : à amender avant le code. Preuve : la recette
  `essai-mise-en-service` (8/8), qui joue ce chemin par le BFF.
- **← D (24/11, information) : STORY-1072 livrée** (notification #92, expert-comptable #11 ; l'AC-5 de 1103 vu dans
  mailhog) — reçue ; la demande « → D : consommer `kyc.correction.requested@1` » reste écrite telle quelle, sa clôture
  revient à la session de groupe.

- **← D (25/11, STORY-1073) : recopier au catalogue `facturation` 1.2.0 et `paiement` 1.1.0** (journal de D, « → B
  (2026-11-25, STORY-1073) » ; source prospera-stories `main` **`bd9340e`**, #845 ; empreinte de `facturation`
  `b7b9e0c8…`). `facturation` consomme `dossier.created`, `dossier.updated`, `paiement.compte.changed@1` ; `paiement`
  publie `paiement.compte.changed@1` ; aucun droit, aucune route. — **reçue le 25/11 pendant STORY-1116, placée par la
  session de groupe juste après 1116** (troisième suite de STORY-979, sans Docker, même patron que catalogue #71 et
  #74) : 1116 modifie le catalogue en ce moment, la recopie attend sa fusion. Puis le consommateur de
  `facturation.avoir.emis@1` dans `paiement`. **Servie le 25/11 par catalogue #75** (`0425fef` sur `dev` ; lot 7 de
  B, ordre « a » ; annonce : stories #891) ; voir « → D (25/11) » ci-dessus.

- **← C (24/11, STORY-1088 puis STORY-1100) : recopier au catalogue `ged` (désormais 1.3.0, après 1.2.0) et
  `comptabilite` 0.5.0** (journal de C : « → B (24/11, STORY-1087 puis 1088) » et « ⚠ Contrats » de 1100 ; `main`
  `f703671`, `a525d766`) — **reçue le 24/11 pendant la suite de 1112, à placer par la session de groupe** (recommandé :
  une suite de STORY-979, copies de manifestes sans Docker, avant ou juste après 1116 ; la 1.2.0 n'a pas à être semée
  seule). Non servie ici : hors du ticket placé. **Placée par la session de groupe le 24/11 au soir : maintenant,
  avant STORY-1116, en seconde suite de STORY-979** (aucun identifiant neuf ; D-979-17). **Servie par catalogue #74**
  (`1aa17ae` sur `dev` ; annonce : stories #843) ; voir « → C (24/11) » ci-dessus.

- **← A (24/11) : servis par bilan #184 et #185** (`d98b7c4` et `7b53ff5` sur `dev` ; correctifs de STORY-483 et de
  STORY-065, annonce stories #802) — les deux résultats faux de `bilan-service` visibles à la démo du 15/01 :
  `TICKET-BACKEND-projection-remboursements-non-plafonnes.md` (remboursements plafonnés à l'encours, avertissement
  nommé) et `TICKET-BACKEND-liasse-rouverte-version-null.md` (version de la liasse rouverte), **fermés**. Voir « → A ».
- **← D (24/11) : (1) et (2) servis par auth #49, catalogue #71 ; (3) placé après le lot 6** (STORY-1066 de D ;
  suite de STORY-979, annonce : stories #789). (1) `facturation:avoir:valider` au catalogue de tenant d'auth, hors du
  jeton, au **`DIST_DAF` seul**, libellé « Valider un avoir au-delà du seuil » (`b49d8ab` sur `dev`) ; servi par
  `GET /moi/droits` dans `droitsHorsJeton`, pas d'avance de `dv` (60 s de cache au plus). (2) `copies.json` depuis
  `prospera-stories@24049e4`, `facturation` 1.1.0 (`de988b1` sur `dev`), `manifestes:garde` verte ; ses huit droits
  sont ceux d'auth. (3) Le consommateur de `facturation.avoir.emis@1` dans `paiement` : **ouverte**, story neuve de B
  **après les sept stories du lot 6**, identifiant réservé à l'écriture de sa fiche (D-979-14 ; « État », lot 6). D
  prévenue directement (session du groupe D).

- **← A (2026-11-24) : STORY-1114, `vertical` dans `GET /admin/orgs`, `GET /admin/orgs/{id}` et un filtre ; relais de
  `GET /admin/verticaux` et `PATCH /admin/organizations/{id}/vertical` ; refus par leur code** — **servie par
  STORY-1114** (BFF #41). Avec la demande du 19/11 (tri du bloc C d'AP-54 : « le champ `vertical` dans `/admin/orgs` »).
  Le changement est servi au BFF sous **`PATCH /admin/orgs/{orgId}/vertical`** (la famille des actions d'une
  organisation au BFF ; `admin/organizations` n'y existe pas, D-1114-3).
- **→ A (2026-11-24) : AP-59 débloquée par STORY-1114** (BFF #41 `3a5f5ef`) : types à régénérer depuis l'OpenAPI du
  BFF. Routes : `GET /api/v1/admin/orgs?vertical=<code>` (chaque ligne : `vertical?`, absent seulement avant migration ;
  inconnu : 400 `VERTICAL_INCONNU`, vide : 400 `VERTICAL_REQUIS`) ; `GET /api/v1/admin/orgs/{orgId}`
  (`identity.vertical`) ; `GET /api/v1/admin/verticaux` (`org:read`, `VerticauxDto { verticaux: [{ code, libelle, statut,
  inscriptionOuverte, description? }] }`, dans l'ordre d'auth ; **`statut` en minuscules, `actif` | `a_venir`**, pas
  `ACTIF` comme dans la maquette ; `plateforme` y figure, l'écran ne le propose pas) ; `PATCH
  /api/v1/admin/orgs/{orgId}/vertical` (`entitlement:grant`, `{ vertical, reason? }` ; rend l'identité de la fiche avec
  le métier changé ; 409 `VERTICAL_ROLES_INCOMPATIBLES` avec `details.roles`, les rôles à réattribuer d'abord ; 404
  organisation inconnue). Preuve : appel réel au BFF contre une doublure HTTP aux corps produits par le code d'auth
  (fiche STORY-1114, « Preuves ») ; le gate réel d'AP-59 sera le premier contre un vrai auth.
- **→ A (2026-11-24) : AP-62 débloquée par STORY-1103** (kyc #29 `9cef9cb`, BFF #42 `c451b17`) : types à régénérer
  depuis l'OpenAPI du BFF. Routes : `POST /api/v1/admin/orgs/{orgId}/kyc/documents/{documentId}/reject` avec le corps
  facultatif `{ motif? }` (500 au plus ; la réponse porte `motifRenvoi`) ; **`POST
  /api/v1/admin/orgs/{orgId}/kyc/request-correction`** (`kyc:reject`, `If-Match` = l'`etag` du détail, `{ message? }`
  1 000 au plus) → `{ orgId, status: PENDING_DOCUMENTS }` ; refus 409 `RENVOI_SANS_PIECE_A_CORRIGER` (aucune pièce
  marquée à corriger), 409 `KYC_DECISION_CONFLIT` avec `details` (comme `reject` ; la décision gagnante peut être un
  renvoi, `verdict: PENDING_DOCUMENTS`), 428, 400. Détail (`GET /api/v1/admin/orgs/{orgId}`, bloc `kyc`) : chaque
  pièce porte `reviewStatus`, `reviewedAt?`, `motifRenvoi?` ; le dossier `correctionDemandeeLe?` ; la chronologie
  l'entrée `RENVOI_CORRECTION` avec `message?`, `texte` (ce que le cabinet a lu) et `piecesRenvoyees`. Le texte composé
  suit la règle de la maquette (le mot, puis `— <libellé> : <motif>`), plus `— <libellé>` pour une pièce sans motif.
  Preuve : appel réel au BFF (vrai client de kyc en HTTP) contre une doublure aux corps produits par le code de kyc de
  la story (`test/fixtures/kyc-renvoi/`) ; le gate réel d'AP-62 sera le premier contre un vrai kyc.
- **← A (2026-11-19, tri du bloc C d'AP-54) : relayer `mises-en-service`, `sorties-essai`, `naissances` (AP-56)** —
  **servie par STORY-1113** (catalogue #72, BFF #40). La naissance est relayée seule, au réel, avec l'identité de
  l'essai ; la mise en service reprend les membres de l'essai ; `POST /sorties-essai/{org}/verifier` n'est pas relayée
  (route des modules, sous leur identité de service) : le catalogue sert à la place une vérification pour la console,
  sans journal (D-1113-5, D-1113-6).
- **→ A (2026-11-24) : AP-56 débloquée par STORY-1113** (catalogue #72 `45971cf`, BFF #40 `25aed19`/`dcd76df`) :
  types à régénérer depuis l'OpenAPI du BFF quand l'écran viendra (maquette d'abord, aucune encore). Routes :
  `GET /admin/naissances/{orgId}` (`NaissancesDto` : `essai?`, `reel?`), `POST /admin/naissances` (`{ organisationId }`
  seul après un essai : l'identité est reprise ; 422 `PROSPECT_SANS_NAISSANCE_D_ESSAI` ; 409 `NAISSANCE_DIVERGENTE`
  avec `details.champs`) ; `GET /admin/mises-en-service/{orgId}/invites` (« les invités repris », `ecartes`), `POST
  /admin/mises-en-service/{orgId}` (`{ modules, reprendreLesMembres? }` ; 404 `ORGANISATION_INCONNUE` avant la
  naissance au réel ; 409 `MISE_EN_SERVICE_*` avec `details.modules` pour « ceux qui ne le sont pas disent pourquoi » ;
  `invitations.etat` `ENVOYEES` | `A_REPRENDRE` | `REFUSEES`), `GET …/{orgId}` (bilans) ; `GET|POST
  /admin/sorties-essai/liste-blanche`, `DELETE …/{id}` (l'`id` encodé), `POST …/liste-blanche/verification`, `GET
  /admin/sorties-essai/{orgId}/interceptions` (`origine`). Ordre proposé à l'écran : signer (AP-57) → naître au réel →
  installer l'offre (AP-55) → mettre en service. **Pour AP-55** : les refus du moteur d'installation portent désormais
  `details.modules`, `details.refus`, `details.planId` (ils n'arrivaient pas : D-1113-10), là où `grant-errors.ts` les
  lit déjà. Preuve : appel réel au BFF sur une pile à deux espaces, 47/47 (fiche STORY-1113, « Preuves »).
- **← A (2026-11-24) : STORY-1112, relayer `/essais` et ajouter une liste ; recommandé `POST /admin/essais` qui
  enchaîne la naissance et l'ouverture avec le jeu du métier** — **servie par STORY-1112** (catalogue #70, BFF #39).
  Les deux lectures manquantes (liste, jeux chargés) sont servies par le catalogue (D-1112-1) ; le jeu du métier est
  choisi par le BFF (D-1112-4) ; `commercial` est exigé dans l'ordre (le jeton de l'opérateur ne porte pas son
  adresse, la console la connaît : « Suivi par vous »).
- **→ A (2026-11-24) : AP-57 débloquée par STORY-1112** (catalogue #70 `706f1b8`, BFF #39 `3071886`) : régénérer les
  types de la console depuis l'OpenAPI du BFF (`/api/v1/admin/essais`, `EssaiDto`, `EssaisDto`, `EffacementDto`,
  `OuvrirEssaiRequestDto`) ; l'organisation d'un prospect neuf est choisie UNE fois par la console (24 hexadécimaux,
  gardée pour le rejeu) ; la table des refus de la maquette se branche sur `code` (`JEU_DEMONSTRATION_ABSENT` en
  plus) ; la prochaine action d'une ligne se calcule depuis `finLe`, `effacementLe`, `prolongations`, `statut`. Preuve :
  appel réel au BFF contre le vrai catalogue sur une pile `grp-b`, 38/38 (fiche STORY-1112, « Preuves »).

- **← A (2026-11-24) : AP-55, relayer `GET /etat-publie/{org}` en lecture pour `org:read`** — **servie par STORY-1080**
  (catalogue #67, BFF #38). La route du contrat ne peut pas être relayée telle quelle : elle refuse tout appelant qui
  n'est pas membre de l'organisation (`ORGANISATION_HORS_JETON`, contrat figé). Le catalogue sert donc une route de la
  console (même calcul, sans `utilisateur`), et le BFF la relaie en `GET /admin/orgs/{orgId}/etat-publie` (« → A »).
- **← A (2026-11-21, STORY-1094) : recopier le manifeste `comptabilite` au catalogue** — **servie** par la session de C
  à la demande de l'utilisateur (catalogue `eb495b5` et `acfb751`, manifeste 0.4.0, `manifestes:garde` verte), constatée
  par STORY-1080 sur `origin/dev`. Rien à faire de plus.
- **← A (24/11) : servie par bilan #183** (`2364abc` sur `dev` ; correctif de STORY-1084, annonce stories #783) —
  deux `ValeurIndicateurDto` dans bilan, l'OpenAPI des indicateurs de dette faux
  (`tickets/TICKET-BACKEND-financement-schema-valeur-indicateur.md`, **fermé**). `IndicateurDetteDto.valeurs` publie
  `ValeurIndicateurDetteDto` `{ rang, exercice, statut, valeur, motif }` ; le garde demandé est écrit et a trouvé trois
  autres doublons, corrigés aussi (« ⚠ Contrats »). Voir « → A ».
- **← D (24/11) : `facturation:parametres:modifier` au catalogue de tenant d'auth (DAF) et recopie du manifeste
  `facturation`** (STORY-1065) — **servie par STORY-979** (auth #48, `c0f6243` sur `dev` ; catalogue #68, `d7e67f1` ;
  annonce : stories #777). Hors du jeton, servi par `GET /moi/droits` dans `droitsHorsJeton` ; au **`DIST_DAF` seul**
  (libellé « Modifier les paramètres de la facture ») ; pas d'avance de `dv` (60 s de cache au plus). `copies.json`
  depuis `prospera-stories@1561370`, `manifestes:garde` verte. D prévenue directement (session du groupe D). Information
  (D-979-7) : votre manifeste est resté en 1.0.0 ; voir « → D ».
- **← C (24/11) : le rôle `CAB_ARCHIVISTE` et les droits `ged:*` des rôles du cabinet dans auth** (STORY-1087) —
  **servie par STORY-979** (auth #48, `c0f6243` sur `dev` ; annonce : stories #777). La matrice §2.3 à la lettre :
  `CAB_ASSOCIE` ← `ged:fonds:gerer`, `ged:piece:consulter`, `ged:sensible:consulter` ; `CAB_COLLABORATEUR` ←
  `ged:piece:consulter` ; `CAB_ARCHIVISTE` (rôle neuf du socle, vertical `cabinet`, couverture `partiel`) ← les sept,
  aucun droit d'un autre module. Il n'est le rôle par défaut de personne : l'administrateur du cabinet l'attribue
  (`tenantRole`). Les codes sont ceux de votre `DROITS_GED` et de la 1.1.0, à l'octet.
- **← C (24/11) : recopier le manifeste `ged` 1.1.0 au catalogue après la fusion** (STORY-1087) — **servie par
  STORY-979** (catalogue #69, `b75e34b` sur `dev` ; amendement annoncé : stories #778) : `copies.json` depuis
  `prospera-stories@4fab396`, seul `ged` change (1.0.0 → 1.1.0), `manifestes:garde` verte (48).

- **← D (2026-11-18, STORY-1064) : `comptes` dans `jeu-demonstration@1` et la pose des comptes par le catalogue** —
  **lue, gardée pour la remplaçante de B** (D-972-9, plan §3) ; pas dans STORY-975. La forme proposée (un `comptes`
  facultatif à la racine du jeu, `{ fichier, enregistrements, sha256 }`, vérifié comme un objet, posé après l'import
  des parts) convient a priori ; elle sera confirmée ou amendée ici à l'ouverture de la story.
- **← D (2026-11-18, STORY-1063) : la part `reseau` du jeu 1.1.0** — **lue** : le jour où le catalogue monte
  `jeu-grossiste-golfe-v1.1`, `reseau=http://reseau-service:3419` entre dans `INSTALLATION_SERVICES` de l'essai.

- **← D (2026-11-17, STORY-1059) : consommer `facturation.facture.emise@1` dans `paiement`** — **servie par
  STORY-976** (paiement #124, `dev` `4684d22` ; annonce : stories #709). Groupe `paiement-factures`, depuis le début
  du topic : les factures déjà émises ouvrent leur Créance, celles que la route a ouvertes retombent sur leur clé sans
  rien écrire. Une facture `A_OUVRIR` chez vous (paiement arrêté, puis `ventes` redémarré) s'ouvre donc sans membre.
  Charge lue telle que vous l'avez fixée (`montantTtcMineur`, `numero` libellé sans `FAC-`, `livraisonId` `null` ⇒
  absent). Rien à faire chez vous ; la route reste servie. `paiement.creance.changed@1` inchangé. Information
  (D-976-7) : les motifs de votre schéma sont plus larges que ceux de la Créance (`tiersId` avec `:` ou `.`,
  `factureId` qui commence par `_` ou `-`, `livraisonId` avec `:`) : une telle facture serait refusée
  `CREANCE_INVALIDE` par la route comme par le fait.
- **← D (2026-11-18, STORY-1061) : `numero` sans motif `FAC-`** — **lue**, tenue par STORY-976 (le numéro n'est pas
  validé, c'est le libellé).
- **← A (2026-11-18) : réponses de l'utilisateur à nos questions au PO** — **lues**. D-951-8 servie par STORY-974 ;
  **D-961-1 renversée, servie par STORY-973** (comptabilite #11, `dev` `dd3dc52`) ; D-972-6 et D-972-9 acceptées
  (la pose des comptes par le catalogue reste une remplaçante du lot 4) ; 970 : rien ne change.
- **← D (2026-11-18, STORY-1060) : `terrain:parametres:modifier` au catalogue de tenant** — **servie par STORY-977**
  (auth #46, `dev` `682bba4` ; annonce : stories #690). Le code est au catalogue de tenant, **hors du jeton** : servi
  par `GET /moi/droits` dans `droitsHorsJeton`, jamais dans `perms[]`. Rôles par défaut : **`DIST_DG` et
  `DIST_ADMIN`**, eux seuls (`AJOUTS_A_L_ANNEXE_B`, comme `commande:parametres:modifier` ; si le PO répond autrement
  à Q-D-5, les deux lignes se retirent ensemble). Aucun rôle de l'IMF (D-1060-6 : avec la story qui emploie `terrain`
  en microfinance). Aucun `dv` n'avance à la livraison : vos caches `(membre, organisation, dv)` le voient à leur
  terme (60 s au plus). Pour votre recette : `PUT /api/v1/terrain/parametres` doit passer pour un DG ou un
  `DIST_ADMIN` sur une image d'auth reconstruite depuis `dev`. Preuve sans Docker (fiche `stories/STORY-977.md`,
  § Preuves) ; le mécanisme a sa preuve de bout en bout par vrai jeton RS256 à STORY-971.

- **← D (2026-11-17, STORY-1058) : le jeu « Grossiste du Golfe »** — **servie par STORY-972** (fiche
  `stories/STORY-972.md`).
  1. **README** : plateforme #31 (`dev` `a06d8c9`), la ligne des trois dossiers → groupe D, `jeu-grossiste-golfe-v1`.
  2. **`INSTALLATION_SERVICES` de l'essai** : catalogue #60 (`dev` `6e5f052`, `2c3a933`), `.env.essai.example` :
     `commande=http://ventes-service:3412`, `terrain=http://terrain-service:3413` (noms des services de vos compose),
     avec `INSTANCE_ESPACE=ESSAI`. Prouvé : le catalogue de l'essai appelle `terrain-service:3413` pour les
     vérifications de `terrain`. Vos services y tournent avec `INSTANCE_ESPACE=ESSAI` (chez vous).
  3. **Les comptes du jeu (FR-21)** : auth #44 (`dev` `8661bbf`). Le moteur les pose par
     `PUT /api/v1/interne/organisations/{org}/comptes-du-jeu` (`{ comptes: [{ objet, cle, prenom, nom, roleMetier }] }`),
     sous `identifiantDuJeu(org, objet, cle)` — le compte de Kodjo a l'identifiant de votre `commercial` `COM-01`. Le
     prospect passe d'un compte à l'autre par `POST /api/v1/essai/connexion-en-tant-que { compteId }`. Les jeux du
     cabinet et de l'assurance n'avaient rien chez auth (rien à faire « pareil »). **Ce qui reste** : la liste des
     comptes n'est pas dans le jeu ; le catalogue ne pose pas encore les comptes à l'ouverture (D-972-9, voir « → D »).
  4. **Point (4)** : décision D-972-6 (« → D » plus haut).

- **← D (2026-11-17, STORY-1053) : un droit neuf, `commande:parametres:modifier`, au catalogue de tenant** —
  **servie par STORY-971** (auth #43, `dev` `913bd92` ; annonce : stories #656). Le code est au catalogue de
  tenant, **hors du jeton** : servi par `GET /moi/droits` dans `droitsHorsJeton`, jamais dans `perms[]`. Rôles par
  défaut : **`DIST_DG` et `DIST_ADMIN`**, comme demandé, et eux seuls (`AJOUTS_A_L_ANNEXE_B`, à part de la recopie de
  l'annexe B : si le PO répond autrement à Q-D-5, la ligne se retire). Aucun `dv` n'avance à la livraison : vos caches
  `(membre, organisation, dv)` le voient à leur terme (60 s au plus). Preuve sur la pile `grp-b` : un vrai jeton
  RS256 `DIST_DG` obtient le droit par `/moi/droits` (fiche `stories/STORY-971.md`, § Preuves). Pour votre recette :
  `PUT /api/v1/commande/parametres` doit passer pour un DG ou un `DIST_ADMIN` sur une image d'auth reconstruite
  depuis `dev`.
- **← D (2026-11-17, STORY-1055) : `reseau` sur `kit-cible` 1.0.1, D6 et la chaîne** — **lue**. D6 (la version par
  `lotId`) reste ouvert avec D4 → D8 (fiche 956, D-956-7). L'option de profil `chaine.longueur` est notée pour la
  prochaine version du kit, sans urgence.
- **← C (2026-11-16 et 17) : recopier au catalogue les manifestes amendés** (`liaison-assureur`, `assurance`,
  `expertises`, `sinistres`) — **servie par STORY-972** (catalogue #60, `dev` `6e5f052`) : `copies.json` regénéré par
  `manifestes:copier` depuis `prospera-stories@51f4803`, `manifestes:garde` verte (47). Les quatre sont recopiés **à
  leur version 1.0.0** : voir « → C » (D-972-3).

- **← C (2026-11-17, STORY-1006) : les référentiels habilités dans l'état publié ?** — **servie par STORY-1127** (catalogue
  #84, `dev` `efedd3e`, étiquette `contrat-etat-publie-v1.1` ; annonce : stories #992) : `module.referentiels`, la liste de
  `entitlement.changed` v2, à la route et dans `etat-publie.changed@1`. C et D (qui tient `assurance` depuis le lot 6)
  prévenus par message le 26/11. Historique : **lue, prise en charge.** Le choix par défaut de C convient : garder `entitlement.changed` pour le seul champ `referentiels`
  (D-1006-5). Le contrat d'état publié est figé (`contrat-etat-publie-v1`, ajouts facultatifs seuls, BACKWARD) : un
  champ facultatif `referentiels` y entrera par une story de B au catalogue, à placer comme remplaçante du lot 3 ou au
  lot suivant. Elle sera annoncée ici avant sa fusion ; C basculera alors. **Toujours ouverte après STORY-972**
  (D-972-10 : pas « simple » à côté du reste : route, événement, deux schémas, registre, émetteur).

- **← A (2026-11-17, STORY-927) : le jeu du cabinet est dans `jeux-demonstration/cabinet-demo-togo/`** — **servie
  avant STORY-961** (plateforme #26, `dev` `3407408`). (1) La ligne `jeux-demonstration/cabinet-demo-togo/` → groupe
  A est au tableau « Qui écrit dans quel dossier » du README, avec celle du jeu de l'assurance → groupe D (lue plus
  bas). (2) L'étiquette **`jeu-cabinet-v1`** est posée par B sur `e958bd6` (le commit du jeu, comme `jeu-assurance-v1`
  sur celui de D) et poussée : `generateur.source` du `jeu.json` se résout. (3) Le catalogue copiera le dossier
  entier à `JEUX_DEMONSTRATION_DIR` (le vérificateur ignore `generateur/`), à la story qui branchera le jeu du
  cabinet sur l'essai.

- **← D (2026-11-17, STORY-1050) : attribuer les droits `reseau:*` par auth-service** — **servie par STORY-960**
  (auth #42, `dev` `8d48710`). Les cinq `reseau:*` sont dans la table des 15 rôles (détail dans « → D » plus haut),
  servis par `/moi/droits` dans `droitsHorsJeton`. **Écart à la demande** : la table rôle socle (`TENANT_ADMIN` les
  cinq, `TENANT_USER` la consultation) n'est pas reprise ; il faut un rôle `DIST_*` (D-960-12, contestable).

- **← A (2026-11-16, STORY-908) : deux défauts du patron de supervision de 950** — **servie par STORY-957**
  (notification #89 `5e6c553`, paiement #121 `1e90517`, catalogue #59 `5004cc5`). Les deux défauts étaient présents
  à l'octet dans notification et paiement. Le catalogue avait déjà un consommateur neuf par relance, mais il attendait
  la fermeture de l'ancien, et `/health` n'était pas borné. Preuve rejouée comme demandé : Kafka arrêté, service
  redémarré, Kafka relancé, `/health` 200, plus un message consommé. La borne de 5 s ne suffisait pas seule : voir
  « → A » (D-957-6).
- **← A (2026-11-17) : l'origine `comptabilite` est disponible pour B-967** — **lue**, gardée pour STORY-967 (forme
  de `balance.submitted` v1, `sourceSystem` à ajouter à `INGESTION_SOURCE_SYSTEMS`, mouvements de l'exercice
  seulement).
- **← D (2026-11-17) : ce que la bibliothèque d'encours lit de la Créance** — **lue**, gardée pour STORY-963 et 965 :
  état absolu par clé, révision croissante, `statut`, les deux restants, `echeanceLe`, `perimetre`, `devise`, et le
  `solde` du crédit du tiers. Tout écart de `paiement.creance.changed@1` sera dit ici avant la fusion de 965.
- **← D (2026-11-17) : le jeu de l'assurance est dans `jeux-demonstration/`** — **lue**. La ligne
  `jeux-demonstration/assurance-compagnie-demo-reduite/` → groupe D entrera au tableau du README de
  `prospera-plateforme` avec la prochaine story de B qui touche la plateforme.

- **← A (2026-11-16) : relecture de `kit-cible` 1.0.0, « 1.0.1 nécessaire »**
  (`coordination/relecture-kit-cible-1.0.0-groupe-A.md`) — **servie par STORY-956** (plateforme #22, `189183f`,
  étiquette `kit-cible-v1.0.1`).
  - Servis : D1, D2, D3 et les trous de la suite (cloisonnement, atomicité, `rattacherA`, `REFUSE_PAR_LA_CIBLE`,
    `REQUALIFIE`, régime non admis, majeure, `OBJET_INCONNU`, 1 Mio, `controles`, `saisirMontant`).
  - Ouverts : D4 à D8 (fiche 956, D-956-7) ; relecture de la 1.0.1 demandée ci-dessus.

- **← C (2026-11-15) : la recette d'`origin/dev` ne démarre pas sur une pile NEUVE** — **servie par STORY-940**
  (catalogue et paiement créent leurs topics abonnés absents avant `subscribe`, le correctif de C). Plus besoin de
  créer les trois topics `paiement.abonnement.*` à la main une fois les images reconstruites depuis `dev`.
- **← C (2026-11-15) : `prospera-plateforme`, verrou et scripts racines** — **servie par STORY-941** (plateforme #6,
  `9f43fa9`). `npm ci` passe ; `npm test` et `npm run typecheck` racines jouent `champs-sensibles/`,
  `classification-sante/`, `contrats/assurance/` (et `demo/`). Garde `test/scripts-racines.test.ts` : un fichier de C
  que la racine ne joue pas fait rougir la CI. Vos `package.json` restent, sans dépendance propre (D-941-2).
- **← C (2026-11-15) : les ports du compose racine pour la recette de l'Atelier** — **servie**. `grp-b` est descendue
  avec ses volumes après STORY-939, et B ne garde plus de pile levée entre deux stories. La recette de 940 a attendu
  que `grp-c-recette` libère les ports.

- **← A (2026-11-15) : le rôle métier effectif dans la liste des membres**
  (`TICKET-BACKEND-role-metier-absent-de-la-reponse-des-membres`) — **servie par STORY-942** (auth #39, `08fc1a0`).
  Les quatre critères du ticket sont prouvés en direct ; **FE-115 est débloquée**. C'est aussi le reste de la
  passation d'auth (« sans rôle métier » dans la console) : le détail d'organisation publie le même `roleMetier`.

- **← A (2026-11-15) : borne du jeton face aux verticales** — **prise en charge**, pas encore servie :
  1. regex des droits à tiret ⇒ **STORY-938** ;
  2. cinq codes de plus de 40 caractères ⇒ **STORY-935** ;
  3. décision d'architecture « droits hors du jeton » ⇒ à écrire avant février, au plus tard avec STORY-938.
  — **avancée par STORY-949** (2026-11-16) : l'ADR, écrite avec 938, a ses étapes 1 et 2 (`/moi/droits`, `dv`,
  `identity.droits.changed@1`, double lecture dans la partie A). La borne reste jusqu'au retrait de `perms[]` (étape 4) ;
  les droits `reprise:*` n'entrent au catalogue de tenant qu'à ce moment (D-949-1).


## ⚠ Contrats — avant le lot 8

- **2026-11-27, STORY-1135 (n° 17) — LIVRÉ** (plateforme #46, `fe278b6`, étiquette `contrats-agent-v1.2` ; centrale #6,
  `010bdca` ; agent #5, `b40d965`) : conforme à l'annonce ci-dessous, un écart — **`@prospera/signature` garde la version
  0.1.0** (épinglée à l'octet par `point-de-decision` ; le type du manifeste est un ajout). Aucun lecteur hors de B.

- **2026-11-27, STORY-1135 (n° 17) — mettre à jour sans peur, annoncé AVANT le code** (`prospera-plateforme` étiquette
  neuve **`contrats-agent-v1.2`**, `centrale-service`, `agent-instance` ; fiche `stories/STORY-1135.md`, D-1135-1 → 16).
  Lu par **B** seul (centrale, agent) ; **→ C, D** : information, aucun contrat que vous lisez ne change ; **→ A** :
  information, aucun écran débloqué (les gestes de la coque `instance` attendent les commandes d'AD-37).
  - **`manifeste-version@1`** (neuf) : JWS `prospera-manifeste-version+jws`, signé par une clé **`ci`**, diffusé (ni
    `instanceId` ni `audience`) : `version`, `niveauCorrectif`, `retourArriere`, `finMaintenance`, `services[]` (`nom`,
    `image`, `empreinte`, `migrer`), `interrupteurs[]`.
  - **`@prospera/signature` 0.2.0** : le type ci-dessus → `ci`, diffusé ; les autres types inchangés.
  - **`contact-requete@1`** (ajout facultatif) : `miseAJour { enService, plan }` ; **`contact-reponse@1`** (ajout
    facultatif) : `manifestes` (≤ 4), rendu seulement à un contact qui porte `miseAJour` ; sinon réponse à l'octet de 1134.
  - **`contact.openapi.json` 1.2.0**, **`agent-executeur.openapi.json` 1.2.0** : `GET /promotion`.
  - **Centrale** : routes d'opérateur **de simulation** (`POST /api/centrale/v1/versions`, `PUT …/instances/{id}/version-cible`,
    `GET …/instances/{id}/mise-a-jour`) ; l'état voulu porte `fenetreDSI` (déjà au contrat) quand elle est choisie.
  - **Agent** `agent-0.4.0` : `AGENT_EXECUTANT=compose`, `AGENT_PROJET` ; le dépôt accepte les manifestes.
  - **Inchangés** : contrat d'état publié (1.1.0 ; `module.interrupteurs` et `config` nommés pour plus tard, D-1135-11, 12),
    `etat-voulu@1`, `licence@1`, `etats-de-confiance.json`, `vecteurs-v2`, catalogue, paiement, auth.

- **2026-11-27, STORY-1134 (n° 16) — LIVRÉ** (plateforme #45 `ed51833` `contrats-agent-v1.1` ; centrale #5 `205e71b` ; agent
  #4 `7d7c087`) : conforme à l'annonce ci-dessous, sans écart. **→ C, D** : information seulement ; **→ A** : information,
  aucun écran débloqué (le bandeau de gel de la coque viendra avec `instance.etat.modifie`).

- **2026-11-27, STORY-1134 (n° 16) — l'instance garde la confiance, coupée de Money Vibes, annoncé AVANT le code**
  (`prospera-plateforme` étiquette neuve **`contrats-agent-v1.1`**, `centrale-service`, `agent-instance` ; fiche
  `stories/STORY-1134.md`, D-1134-1 → 14). Lu par **B** seul (centrale, agent ; STORY-1135 lira la matrice) ; **→ C, D** :
  information, aucun contrat que vous lisez ne change ; **→ A** : information, aucun écran débloqué (le bandeau de gel de la
  coque vient avec le raccordement aux espaces).
  - **`contact-requete@1`** (ajout facultatif) : `confiance { compteur, empreinte, empreintePrecedente, etat, niveauAncrage }`,
    `etat` ∈ `NORMAL` | `SILENCE` | `GEL` | `RECUL_LOCAL`.
  - **`contact-reponse@1`** (ajout facultatif) : `certificats` (≤ 8 JWS de la racine), rendu seulement à un contact qui porte
    `confiance` ; sinon réponse à l'octet de 1133.
  - **`contact.openapi.json` 1.1.0** : `409 CONFIANCE_EN_ANOMALIE` (`{ code, nature }`, recul, bifurcation, recul local) :
    ni état voulu ni licence, anomalie ouverte jusqu'au ré-ancrage.
  - **`agent-executeur.openapi.json` 1.1.0** : `GET /confiance` ; `POST /simulation/horloge` (racine de test seulement, `404`
    ailleurs).
  - **`etats-de-confiance.json`** (neuf) : seuils (silence 7 j, gel 30 j par défaut), états, opérations, matrice ouvert /
    fermé.
  - **Agent** `agent-0.3.0` : `AGENT_MIROIR` (facultatif) ; le dépôt accepte aussi certificats de clé et fichiers d'urgence.
  - **Inchangés** : contrat d'état publié (1.1.0), `etat-voulu@1`, `licence@1`, `vecteurs-v2`, paiement, catalogue, auth.

- **2026-11-27, STORY-1136 (n° 18) — LIVRÉ** (paiement #127, `0067c2c` sur `dev` ; manifeste 1.3.0, stories #1055 ;
  catalogue #92, `480c445`) : conforme à l'annonce ci-dessous, sans écart. **→ D** : « Réponses ».

- **2026-11-27, STORY-1133 (n° 15) — LIVRÉ** (plateforme #43 `b98d1d0` `vecteurs-v2`, #44 `c481f00` `contrats-agent-v1` ;
  centrale #3 `a790a46`, #4 `9942cf1` ; agent #2 `5998597`, #3 `ea634af`) : conforme à l'annonce ci-dessous, sans écart.
  **→ C, D** : information seulement, aucun contrat que vous lisez ne change. **→ A** : information (Dev A bâtira
  `sauvegardes/` et `support/` sur `contrats-agent-v1` et le volume d'échange décrit au README de l'agent) ; aucun écran
  débloqué.

- **2026-11-27, STORY-1136 (n° 18) — l'avoir émis réduit la Créance de sa facture, annoncé AVANT la fusion du code**
  (`prospera-paiement-service`, branche `MNV-1136` ; fiche `stories/STORY-1136.md`, D-1136-1 → 11). Lu par **D**
  (`facturation`, `recouvrement`, `pdv` lisent `paiement.creance.changed@1`) ; **→ A** : information (aucune route du BFF).
  - **Consommation neuve** : `paiement` lit `facturation.avoir.emis@1` (groupe `paiement-avoirs`, depuis le début ; variable
    facultative `KAFKA_AVOIRS_GROUP_ID`) et réduit la Créance `(FACTURE, factureId)` du TTC de l'avoir (clé de rejeu
    `avoirId`) ; l'argent reçu au-delà de ce qui est dû devient le trop-perçu, crédit du tiers de cette version (D-965-6).
    Le schéma du producteur est copié à l'octet (`contrat/consommes/`, `prospera-ventes-service@d9f4264`, sha256 `fe88f304…`).
  - **`paiement.creance.changed@1`** (ajout seul, Karapace BACKWARD contre le schéma de 965) : `avoirsMineur` facultatif
    (toujours publié), cause `AVOIR` (un état de plus à chaque avoir) ; `restantCertainMineur`, `restantAfficheMineur`,
    `montantExigibleMineur`, `tropPercuMineur` comptent les avoirs (`dû = origine − avoirs`) ; `montantOrigineMineur` ne
    bouge pas. **→ D** : une facture créditée en entier sans paiement a `restantCertainMineur` 0 (votre règlement lu dit
    `PAYEE`, sous votre `ANNULEE_PAR_AVOIR`) ; `avoirsMineur` permet de le distinguer.
  - **`GET /api/v1/creances/{id}/restants`** : `avoirsMineur` en plus.
  - **Manifeste `paiement` 1.3.0** après la fusion du code, recopié au catalogue.
  - **Inchangés** : les faits fins `.soldee` et `.troppercu.constate` (un avoir ne les émet pas), les faits et le cycle des
    abonnements (la licence de 1132 n'est pas touchée, D-1136-10), toute route d'écriture.

- **2026-11-27, STORY-1133 (n° 15) — l'interface de l'agent publiée, annoncé AVANT le code** (`prospera-plateforme`,
  `centrale-service`, `agent-instance` ; fiche `stories/STORY-1133.md`, D-1133-1 → 13). Lu par **B** seul ; **→ C, D** :
  information, aucun contrat que vous lisez ne change (aucun de vos dépôts n'épingle les vecteurs : recherche dans la
  fiche) ; **→ A** : information (Dev A bâtira `sauvegardes/` et `support/` sur ce contrat ; aucun écran débloqué).
  - **Vecteurs v2** (`prospera-plateforme/vecteurs/`, étiquette **`vecteurs-v2`**) : clés de test neuves
    `centrale-test-2026-2036` et `ci-test-2026-2036` (racine `racine-test-2026` inchangée, validité 2026-01-01 →
    2036-01-01) ; `centrale-pretendue-production` recertifiée sur la même période ; `centrale-test-2025` gardée (expirée
    exprès) ; `centrale-test-2026` et `ci-test-2026` retirées. Mêmes 16 vecteurs et verdicts, octets neufs. Garde des 60
    jours (plateforme, centrale, agent).
  - **`contrats/agent/`** (neuf, étiquette **`contrats-agent-v1`**) : `contact-requete@1` (le corps de `POST
    /api/centrale/v1/contacts`, à l'identique de 1132), `contact-reponse@1`, `agent-executeur.openapi.json` 1.0.0 (`GET
    /heure`, `/etat` + `relais` facultatif, `/decision`, `/health`), `contact.cas.json`.
  - **Centrale** : contact inchangé (même corps, mêmes codes), validé par la copie du contrat publié.
  - **Agent** : l'exécuteur de la plateforme consomme `paiement.abonnement.echeance.encaissee` (groupe
    `agent.relais-paiement`, seulement si `AGENT_RELAIS_KAFKA`) ; `charge-contact.json` gagne `faitsDePaiement`
    (facultatif) ; acquittements par `<echange>/acquittements/`. Un agent sur site ne change pas.
  - **Inchangés** : paiement (le fait gagne le consommateur que l'AD-17 nomme déjà), contrat d'état publié, licence.

- **2026-11-27, STORY-1132 (n° 14) — LIVRÉ** (centrale-service #2, `75977de` sur `dev`) : conforme à l'annonce
  ci-dessous, sans écart. **→ D, A** : information seulement ; aucun contrat que vous lisez ne change.

- **2026-11-27, STORY-1132 (n° 14) — la licence signée, premier incrément, annoncé AVANT le code** (`centrale-service`,
  branche `MNV-1132` ; fiche `stories/STORY-1132.md`, D-1132-1 → 13). Lu par **B** seul (l'agent de la plateforme le
  parlera, STORY-1133) ; **→ D** : information (vos faits d'abonnement sont lus tels quels, rien ne change chez vous) ;
  **→ A** : information (les « licences émises » de la console viendront sur une route authentifiée, plus tard).
  - **Centrale, `POST /api/centrale/v1/contacts`** (profil de simulation, comme depuis 955) : section **facultative**
    `faitsDePaiement` (≤ 50 : `{ eventId, topic, valeur }` ; `topic` en liste fermée, `paiement.abonnement.echeance.encaissee`
    seul ; `valeur` = le message du bus tel que paiement l'a publié) ; portée par l'instance de rôle `PLATEFORME` seule, sinon
    `403 FAITS_DE_PAIEMENT_HORS_PLATEFORME` (rien d'appliqué) ; réponse : `faitsDePaiement[]` = un acquittement par fait
    (`eventId`, `issue` `APPLIQUE` | `SANS_EFFET` | `SANS_INSTANCE_SUR_SITE` | `ILLISIBLE`, `dejaVu`, `motif`, `instanceId`,
    `modules[] { code, issue OUVERT | PROLONGE | INCHANGE | PERPETUEL | HORS_INCREMENT }`, `ecarts` `PACKS_NON_RESOLUS`) ;
    corps borné à 128 Kio. Sans la section : réponse de 955 à l'octet.
  - **Centrale, semis du parc** : `organisationId` (unique) et `role` (`SITE` | `PLATEFORME`) facultatifs par instance.
  - **La licence `licence@1`** : inchangée ; un module ouvert par un paiement : `ABONNEMENT`, `droits: []`, `preavisJusquau`
    = fin de la période payée + 30 jours (maximum, jamais raccourci) ; `miseAJour` avance jusqu'à la fin de la période payée.
  - **Inchangés** : contrat d'état publié (gel 1.1.0), faits et manifeste de paiement, auth, vecteurs de la plateforme, jeu
    croisé r1 → r3, agent.

- **2026-11-27, deuxième suite de STORY-1124 (ordre « j ») — LIVRÉ** (document-service #43, `f6c00d6` sur `dev`) : conforme
  à l'annonce ci-dessous, sans écart de contrat. Un comportement change, sans forme neuve : un échec du groupe `ged.fiscal`
  attend 1 s → 30 s avant d'être relu (D-1124-34). **→ A, C, D** : rien à faire.

- **2026-11-27, STORY-1131 (n° 13) — LIVRÉ** (catalogue #91, `4d01a70` sur `dev` ; auth #53, `c6b8e2b`) : conforme à
  l'annonce ci-dessous, sans écart. **→ A** : la ligne « → A » de « Demandes » ; **→ C, D** : information (messages).

- **2026-11-27, STORY-1131 (n° 13) — l'export par l'Administration, annoncé AVANT la fusion** (`platform-catalog-service`,
  `prospera-auth-service`, branches `MNV-1131` ; fiche `stories/STORY-1131.md`, D-1131-1 → 8). Lu par **A** (coque `instance` :
  écran d'export, fin d'essai ; types générés depuis l'OpenAPI du catalogue), par **C** et **D** (vos routes d'export C13 sont
  appelées par la partie A, sous le jeton du moteur, rien ne change chez vous).
  - **Catalogue, route neuve** : `GET /api/v1/administration/{organisationId}/exports/{module}` (public
    `/api/instance/v1/administration/…`), `format` (`json` | `csv`) et `objet` relayés ; réservée au membre de l'organisation
    qui détient `instance:donnees:exporter` ; tout état publié sauf `NON_INSTALLE` (`ESSAI_TERMINE`, `LECTURE_SEULE`,
    `SUSPENDU` compris) ; le module est appelé à SA route `routesInstance.export`, à son adresse `INSTALLATION_SERVICES`, sous
    le jeton du moteur ; JSON vérifié (`export-c13-reponse@1`, même module, même organisation) ; CSV à l'octet ; ses refus
    400/403/422 relayés tels quels ; sinon 403 `ORGANISATION_HORS_JETON` | `DROIT_EXPORT_REQUIS` | `MODULE_NON_INSTALLE`, 404
    `ORGANISATION_INCONNUE` | `MODULE_INCONNU`, 503 `HORLOGE_INDISPONIBLE`, 503/502 `EXPORT_INDISPONIBLE` (`details.raison`
    nommée) ; `Cache-Control: no-store`. `EXPORT_C13_DELAI_MS` (60 s par défaut).
  - **Catalogue, route déclarée depuis 953, enfin servie** : `GET /api/v1/instance/instance/{organisationId}/export` (C13 du
    module `instance`, forme de `instance-c13` 1.1.0) : organisation, naissances, offre, droits, installations, plans,
    essai (sans adresses), mises en service, interceptions, effacements ; au moteur limité à l'organisation et au détenteur
    du droit ; 403 `INSTANCE_NOT_ENTITLED` pour une organisation inconnue de l'espace. `import`, `effacement` d'`instance` :
    jamais appelés (D-1131-2) ; `sante`, `migrer` → STORY-1133.
  - **Catalogue, `droitsEffectifs`** (comportement, forme inchangée ; contrat d'état publié 1.1.0 intact) : `fiscalite:*` est
    effectif quand `declarations` OU `fiscalite` est ouvert (règle `MODULES_DU_PREFIXE` d'auth ; D-979-47 réglé côté
    catalogue). **→ A** : un cabinet qui n'ouvre que `declarations` voit désormais ses droits fiscaux.
  - **Catalogue, copies** : `contrat/copies/instance/` à `contrats-instance-v1.1` (`d68a468`).
  - **Auth** : `instance:donnees:exporter` (déjà au jeton) attribué par défaut à `CAB_ASSOCIE` et `DIST_DG` ; jeton de
    l'associé : ses quatre droits fiscaux et ce code. Catalogue de tenant, borne, `moi-droits`, `identity.droits.changed@1`
    inchangés.
  - **Inchangés** : le contrat d'état publié (gel 1.1.0), le manifeste `instance` 1.1.0, les topics, la garde partagée, le BFF.

- **2026-11-27, septième suite de STORY-979 (ordre « k ») — LIVRÉ** (auth #52, `d037506` sur `dev`) : conforme à
  l'annonce ci-dessous, sans écart. **→ C** : rien à faire (le code est le vôtre, à l'octet). **→ A** : le catalogue de
  composition d'un rôle offre un code de plus sous `declarations` ; aucun type ne change.

- **2026-11-27, septième suite de STORY-979 (ordre « k », D-L7B-15) — le droit `fiscalite:declaration:regler`, annoncé
  AVANT la fusion** (`prospera-auth-service`, branche `MNV-979-regler` ; fiche `stories/STORY-979.md`, « Septième suite
  (2026-11-27) », D-979-43 → 49). Lu par **C** (fiscal : `POST /api/v1/obligations/{id}/reglements`, FR-F48), par la
  console (composition d'un rôle) et par **A** (types).
  - **Catalogue de tenant** : `fiscalite:declaration:regler`, libellé « Rapprocher le règlement d'une déclaration
    fiscale », **DANS le jeton** (`TenantPermission.FISCALITE_DECLARATION_REGLER`, 25ᵉ code de `perms[]`, seule exception à
    la règle de STORY-960 : la garde fiscale décide sur `perms[]`) ; ouvert par le module `declarations` (ou l'ancien
    `fiscalite`). Catalogue 168 codes (25 + 143) ; borne 17 + 25 = 42 ≤ 44.
  - **Table d'accès du cabinet** : à `CAB_ASSOCIE` et `CAB_COLLABORATEUR` (rôles par défaut du vertical : tout membre
    d'un cabinet le reçoit sans geste), jamais à `CAB_ARCHIVISTE` ; surchargeable par le cabinet (STORY-167). Le jeton du
    collaborateur porte `["fiscalite:declaration:preparer", "fiscalite:declaration:regler"]`, celui de l'associé les quatre
    droits fiscaux.
  - **Formes inchangées** : claims du jeton, `moi-droits` 1.1.0 (`droits` gagne la valeur), `identity.droits.changed@1`.
    Socle réaligné au démarrage d'auth, aucune migration ; le droit arrive avec le prochain jeton du membre.
  - **Pas fait (choix par défaut de C)** : le manifeste `declarations` garde ses codes `declarations:*` (écart antérieur,
    à la prochaine version de C) ; aucune recopie au catalogue.

- **2026-11-27, deuxième suite de STORY-1124 (ordre « j », D-L7B-14) — les deux faits proposés sont PUBLIÉS, annoncé
  AVANT la fusion** (`document-service`, GitHub `prospera-ocr-service`, branche `MNV-1124-j` ; fiche `stories/STORY-1124.md`,
  « Suite du 2026-11-27 (bis) », D-1124-27 → 33). **Aucun changement de forme** : ni schéma, ni route, ni droit, ni fait
  publié ; le manifeste `ged` reste **1.11.0** (deux commentaires, aucune valeur : D-1124-30), le catalogue n'est pas
  touché.
  - **`fiscal.depot.piece-archivee` v1 — publié par D** (`prospera-fiscal-service` #89, `dev` `dae6a10`,
    `src/kafka/events/fiscal.depot.piece-archivee.v1.json`) : sha256 LF `51838a86…3493`, **l'octet des deux copies de la
    GED** ; consommé dans le groupe `ged.fiscal`, octets tirés par `GET
    /api/v1/service/organisations/{orgId}/pieces-depot/{nature}/{pieceId}` (`FISCAL_SERVICE_URL`, `FISCAL_JETON_SERVICE`).
  - **`comptabilite.facture.desinscrite` v1 — publié par C** (`prospera-comptabilite-service` #21, `dev` `58803f5`,
    `contrat/schemas/`) : sha256 LF `86a50e6f…2ecf`, l'octet des deux copies de la GED (groupe `ged.comptabilite`).
  - `contrat/ORIGINE-DES-SCHEMAS.json` nomme ces deux sources ; manifeste `[proposition, à …]` → `[publié par …]`.
  - **→ D** : rien à faire avant le résultat de l'aller-retour (« Réponses » à la fin). **→ C** : rien à faire ; la route
    `GET …/ged/cabinet/pieces/{pieceId}/versions/{version}` que la comptabilité lit n'est pas touchée. **→ A** : rien.

- **2026-11-27, STORY-1137 — LIVRÉ** (dossier-service #61, `2f6e058` ; catalogue #90, `12c4c84` ; BFF #47, `7ac4db4` ; recette #38,
  `7999caf` sur `dev`) : conforme à l'annonce ci-dessous, **un ajout** : le BFF juge lui-même la forme des référentiels (400
  `REFERENTIELS_INVALIDES`, le code du catalogue) avant la naissance (D-1137-16) ; les référentiels de l'ordre ne sont jamais
  rendus (D-1137-15). **→ A** : `EssaiInstallationDto` et `EssaiInstallationRequestDto` dans l'OpenAPI du BFF.
  **→ C, D** : rien à faire.

- **2026-11-27, STORY-1137 — les modules s'ouvrent dans l'essai (ticket de 1116, D-L7B-4), annoncé AVANT le code**
  (`platform-catalog-service`, `admin-panel`, `dossier-service`, `prospera-recette`, branches `MNV-1137` ; fiche
  `stories/STORY-1137.md`, D-1137-1 → 13). Lu par **A** (console des essais, AP-57) et par qui déploie l'espace d'essai.
  - **Catalogue — `essai-prospect.openapi.json` 1.2.0 → 1.3.0** (ajouts facultatifs) : `POST /api/v1/essais` accepte
    **`installation: { modules: string[] (1 → 20), referentiels?: { <module>: [{ code, version }] } }`** ; l'essai (lecture,
    liste, réponse de l'ordre) rend **`installation: { demandes, modules, statut: TERMINE | EN_ATTENTE | EN_COURS | REFUSEE,
    planId?, code? }`**. L'ouverture choisit l'offre (dépendances dures ajoutées) et joue un plan du moteur avant de
    répondre (point de décision, vérifications FR-6, droit `moteur:<plan>`), puis importe le jeu, puis invite
    l'administrateur. Refus neufs, rien d'écrit : **422 `MODULE_INCONNU`** (`modules`), **400 `REFERENTIELS_HORS_DEMANDE`** ;
    `ESSAI_DIVERGENT` (409) s'étend à une installation demandée autrement. L'image porte les **jeux des verticales**
    (`cabinet-demo-togo`, `grossiste-golfe`, `-petit`, `-grand`, `assurance-compagnie-demo-reduite`, à leur étiquette de
    `prospera-plateforme`) : `GET /api/v1/jeux-demonstration` en rend six. Contrat d'état publié, événements, autres routes :
    **inchangés**.
  - **BFF — `POST /api/v1/admin/essais`** : `installation` facultatif (même forme), relayé tel quel ; `EssaiDto` gagne
    `installation` ; `MODULE_INCONNU` et `REFERENTIELS_HORS_DEMANDE` traversent par leur code.
  - **`dossier-service`** : aucune route ne change ; sur une instance `INSTANCE_ESPACE=ESSAI`, la garde ne lit plus le KYC
    (Q-D-17 confirmée) ; au réel, inchangé.
  - **→ A** : la console peut envoyer `installation` (« Installer balance et bilan », `syscohada-revise@2.3`) et montrer
    `installation.statut` ; types à régénérer depuis l'OpenAPI du BFF ; sans cela rien ne change. **→ C, D** : rien à faire
    (vos gardes de 1019 et 1079 sont rejouées sur la pile de l'essai).

- **2026-11-27, STORY-1130 — LIVRÉ** (dossier-service #60, `a1bf7fa`, `653a70b` ; catalogue #89, `14c644d` sur `dev`) :
  conforme à l'annonce ci-dessous, **un écart** : le paquet fiscal recopié est celui de **STORY-340 de C** (`e68ae10`,
  sha256 `d620df8b…3fca6`, bloc `reglement` en plus), signalé pendant la story, au lieu de `61997fd` / `62563b3c…` ; ce que
  `dossier-service` lit est inchangé. **→ A** : la console des essais montre `dossier` en tête des propriétaires. **→ C,
  D** : rien à faire.

- **2026-11-27, STORY-1130 — effacer le dossier de démonstration à la fin d'un essai (D-1082-10), annoncé AVANT la fusion**
  (`dossier-service`, `platform-catalog-service`, branches `MNV-1130` ; fiche `stories/STORY-1130.md`, D-1130-1 → 15). Lu
  par qui déploie l'espace d'essai et par qui lit le plan d'effacement (**A**, la console des essais par le BFF).
  - **`dossier-service`** : route neuve **`POST /api/v1/instance/dossier/{organisationId}/effacement`**, au moteur seul
    (`@AdmetIdentitesDeService('MOTEUR')`, organisation du chemin), **espace d'essai seulement** (403
    `ESPACE_REEL_REFUSE` avant le corps) : `effacement-c13-demande@1` → `effacement-c13-accuse@1` (`module: "dossier"`),
    copiés à l'octet de `prospera-plateforme@contrats-instance-v1.1` dans `src/vendor/contrats-instance/`. Efface **tout** ce
    que le service tient de l'organisation (dossiers, journal par le pilote, exercices, axes, périmètre, copies des voisins,
    messages sortants par `payload.orgId`, la personne dont c'était la dernière appartenance) ; rejouée : `DEJA_EFFACE`.
    Refus : 422 `SCHEMA_NON_CONFORME` (`details.erreurs`), 400 `ORGANISATION_INCOHERENTE`, 422 `MOTIF_NON_SERVI`
    (`FIN_CONTRAT`) ; 401, 403 `IDENTITE_DE_SERVICE_REQUISE`, `ORGANISATION_HORS_JETON`, `IDENTITE_DE_SERVICE_REFUSEE`.
    Aucun événement neuf ni changé. Le paquet fiscal Togo 2026 embarqué recopié (← C, STORY-564 : `61997fd`, `62563b3c…`).
  - **`platform-catalog-service`** : variable neuve, facultative, **`SOCLE_SERVICES`** (`dossier=http://dossier-service:3009`,
    même forme qu'`INSTALLATION_SERVICES`, jamais confondue avec elle) ; le plan d'effacement d'**un essai** compte
    **`dossier` en tête** de ses propriétaires, à la route que le moteur fixe (`PROPRIETAIRES_DU_SOCLE`) ; sans adresse ou
    injoignable, le plan reste `EN_COURS` et aucun certificat ne sort (D-953-4). Un plan ouvert avant la livraison gagne le
    socle. `essai-prospect.openapi.json` et `certificat-effacement@1` **inchangés** (la valeur `dossier` apparaît dans
    `proprietaires[].module`) ; le contrat d'état publié n'est pas touché ; le BFF ne change pas. `.env.essai.example`
    pose `SOCLE_SERVICES`.
  - **→ A** : la console des essais montre un propriétaire de plus (`dossier`, en tête) ; aucun type ne change. **→ C, D** :
    rien à faire ; une recette qui jouera l'effacement d'un essai jusqu'au certificat pose `SOCLE_SERVICES` sur le catalogue
    de l'essai.

- **2026-11-27, suite « h » de STORY-1124 et ordre « i » — LIVRÉ** (document-service #42, `8f9040d` ; catalogue #88,
  `e528afc` sur `dev`) : conforme aux deux annonces ci-dessous, sans écart de contrat. **→ D** : le fait et la route de
  service à écrire tels quels (« Réponses ») ; jusque-là, rien n'arrive à la GED. **→ A** : `PiecesFiscalesDto` et
  `PieceFiscaleDto` dans l'OpenAPI vivant de `document-service` (tag `ged-cabinet`) ; `GET …/natures` rend `version:
  "2026.3"`. **→ C** : la route de « f » que la comptabilité lit est inchangée.

- **2026-11-27, ordre « i » (D-L7B-13) et recopie de « h » — annoncé AVANT la fusion** (`platform-catalog-service`, branche
  `MNV-1124-fiscal`) : `copies.json` recopié depuis `prospera-stories@c926f55` ; seuls deux manifestes changent : **`ged`
  1.10.0 → 1.11.0** (`fiscal.depot.piece-archivee` en `consomme`, `GET …/ged/cabinet/dossiers/{dossierId}/pieces-fiscales`
  en lecture seule ; code fusionné : document-service #42, `8f9040d`) et **`comptabilite` 0.5.0 → 0.6.0** (← C : publie
  `comptabilite.facture.desinscrite`, trois routes de lecture neuves ; droits inchangés ; code fusionné : comptabilite
  #21). Aucune route ni topic du catalogue ne change de forme ; une base déjà semée reçoit les deux versions à son
  prochain démarrage. **→ A, C, D** : rien à faire.

- **2026-11-27, suite de STORY-1124 (ordre « h », D-L7B-12) — les pièces du dépôt d'une déclaration au fonds du client,
  annoncé AVANT la fusion** (`document-service`, GitHub `prospera-ocr-service`, branche `MNV-1124-fiscal` ; fiche
  `stories/STORY-1124.md`, « Suite du 2026-11-27 », D-1124-13 → 24). Demandé par D (STORY-335). **Ajouts seuls** ; aucun
  droit neuf (auth inchangé), aucun fait publié, aucune route d'écriture.
  - **Forme (1)** : **fait `fiscal.depot.piece-archivee` v1, proposé par B à D** (le fiscal le publie par son outbox,
    dans la transaction de l'archivage ; la GED le consomme, groupe `ged.fiscal`) et **route de service du fiscal,
    proposée à D**, par laquelle la GED tire les octets : `GET
    /api/v1/service/organisations/{orgId}/pieces-depot/{nature}/{pieceId}` (jeton de service `document-service`,
    `JETONS_DE_SERVICE` du patron de STORY-589 ; 200 octets + `X-Empreinte-Sha256` ; 404 `PIECE_INTROUVABLE`, 502
    `FICHIER_ARCHIVE_ALTERE`, 401 `JETON_DE_SERVICE_REQUIS`). Schéma : `prospera-ocr-service`
    `contrat/consommes/fiscal.depot.piece-archivee.v1.json` (requis : `eventId`, `schemaVersion: 1`, `occurredAt`, `orgId`,
    `dossierId`, `obligationId`, `implantationId`, `redevableId`, `taxe`, `periode`, `numero`, `depotId`, `nature`
    `LIVRABLE_DEPOSE | ACCUSE_DEPOT | VALIDATION_CLIENT`, `date` ; `piece { id, sha256, taille, type, nom }` pour le
    livrable et l'accusé, `pieceGed { pieceId, version, sha256 }` pour la validation, exclusifs).
  - **GED** : copie au fonds ouvert du dossier (période fiscale → exercice), à contrôler ; idempotente sur
    `(organisation, obligationId, numero, nature)` ; attentes nommées (`SANS_FONDS`, `PIECE_INTROUVABLE`,
    `ORIGINAL_ALTERE`, `EMPREINTE_DIVERGENTE`, `PIECE_GED_INTROUVABLE`, `SOURCE_INDISPONIBLE`, refus de fichier) ; la
    validation du client rattachée, jamais copiée ; formats du fiscal (PDF, PNG, JPEG, XML, XLSX, JSON, 15 Mo), seuls le
    PDF et les images lus. Variables neuves `FISCAL_SERVICE_URL`, `FISCAL_JETON_SERVICE`, `FISCAL_SERVICE_DELAI_MS`.
  - **Plan du cabinet `2026.3`** : 2026.2 et **`ACCUSE_DEPOT`** (`ANNUEL` / `FISCAL`, non sensible, 10 ans après la fin de
    l'exercice) ; `GET …/natures` rend `version: "2026.3"`.
  - **Route neuve `GET /api/v1/ged/cabinet/dossiers/{dossierId}/pieces-fiscales`** (`ged:piece:consulter`, portée du
    dossier ; filtres `obligationId`, `periode`, `implantationId`, `nature`) → `{ pieces: [{ obligationId, implantationId,
    redevableId, taxe, periode, numero, nature, depotId, date, statut: RANGEE | EN_ATTENTE, raison?, pieceId?, version?,
    fondsNumero?, empreinte, recueLe, rangeeLe? }] }` ; `404 DOSSIER_INCONNU`.
  - **Manifeste `ged` 1.11.0** (cette PR) : le fait en `consomme` [proposition, à D], la route en `routesLectureSeule` ;
    recopié dans le service par le code, puis au catalogue. **→ D** : écrire le fait et la route tels quels (« Réponses »
    à la fusion). **→ A** : types à régénérer depuis l'OpenAPI vivant de `document-service` (tag `ged-cabinet`) le jour
    où un écran lit la route. **→ C** : le fiscal portera la route et le fait, écrits par D dans son dossier `depots`.

- **2026-11-26, STORY-1129 — LIVRÉ** (catalogue #86, #87, `18b03ae`, `7aa5623` ; BFF #46, `eb2fe4b` ; recette #35 → #37,
  `c0594e3` sur `dev`) : conforme à l'annonce ci-dessous, **deux écarts** : (1) le corps du 409 nomme le module dans
  **`modules: [module]`** (le filtre global du catalogue ne laisse passer que sa liste blanche ; `module` n'est pas servi,
  D-1129-12) ; le BFF le relaie dans `details.modules` ; (2) **`.env.essai.example` inchangé** : `conseil` n'y est pas
  (balance-service ne sert pas ses routes C13 d'import et d'effacement, D-972-6, D-1129-11). **→ A** : ajouter le code à
  `GRANT_REFUSAL_CODES` ; régénérer les types du BFF si le 409 est lu. **→ C, D** : rien à faire hors de vos recettes.

- **2026-11-26, STORY-1129 — le cabinet sur le moteur : le `PUT` d'octroi n'installe plus ce que le moteur sait
  installer, annoncé AVANT le code** (`platform-catalog-service`, `admin-panel`, `prospera-recette`, branches `MNV-1129` ;
  fiche `stories/STORY-1129.md`, D-1129-1 → 10). Lu par la console (**A**, panneau des droits d'AP-05, qui appelle le
  catalogue directement) et par qui installe dans une recette (**C**, **D**). (1) **Catalogue**, `PUT
  /api/v1/catalog/entitlements/{orgId}/{moduleCode}` : refus neuf **409 `INSTALLATION_PAR_LE_MOTEUR`** (`{ statusCode, error,
  message, code, module }`) quand le corps demande `ACTIVE` (ou omet `status`) pour un module **pas installé** que le moteur
  sait vérifier (son manifeste ne déclare aucune vérification, ou `INSTALLATION_SERVICES` lui donne une adresse) ; rien
  n'est écrit. Sanction, levée, réécriture d'un module installé, et l'installation transitoire d'un module sans adresse
  (plan `CONSOLE_PUT`, vérifications différées) : **inchangées**. (2) **BFF**, `PUT
  /api/v1/admin/orgs/{orgId}/entitlements/{moduleCode}` (toujours `deprecated`) : ses 404, 409, 422 portant un code du
  moteur gardent ce code et `details` (`modules`, `refus`, `planId`), comme `…/installations` ; `CODES_DU_MOTEUR` gagne
  `INSTALLATION_PAR_LE_MOTEUR`. OpenAPI du catalogue et du BFF : descriptions et réponse 409. (3) **Réglage** :
  `INSTALLATION_SERVICES` de la pile de recette et de `.env.essai.example` gagne `conseil=http://balance-service:3007`.
  (4) **Recettes** : `balance`, `bilan`, `comptabilite`, `conseil` s'installent par l'offre et `POST /installations`
  (aide `installerParLeMoteur`, `src/moteur.ts`) ; FR-6 de `cabinet-moteur` sur `declarations`. **Inchangés** :
  `entitlement.changed`, l'état publié, `POST /installations`, l'offre, `DELETE`, auth, manifestes. **→ A** : ajouter
  `INSTALLATION_PAR_LE_MOTEUR` à `GRANT_REFUSAL_CODES` (sinon phrase générique, rien ne casse) ; types à régénérer si le
  409 du BFF est lu. **→ C, D** : une recette qui installe ces quatre modules par le `PUT` passe par l'aide ; vos services
  ne sont pas touchés.

- **2026-11-26, STORY-1128 — LIVRÉ** (catalogue #85, `2a19265`, `e35d6a0` sur `dev` ; plateforme #42, `758568e`, étiquette
  **`contrat-etat-publie-v1.1`** dans la plateforme) : conforme à l'annonce ci-dessous, sans écart. Karapace : les sujets de
  l'état publié en `BACKWARD_TRANSITIVE`. **→ A, C, D** : rien à faire ; une copie de l'état publié s'épingle désormais sur
  `prospera-plateforme/contrats/etat-publie/` (`ORIGINE.json`) ; tout ajout futur = une version neuve, annoncée ici.

- **2026-11-26, STORY-1128 — le contrat d'état publié figé, annoncé AVANT le code** (`platform-catalog-service` et
  `prospera-plateforme`, branches `MNV-1128` ; fiche `stories/STORY-1128.md`, D-1128-1 → 12). Lu par tous les consommateurs
  de l'état publié (coque et app du cabinet de **A**, gardes des modules de **C** et **D**). **Aucun octet du contrat ne
  change** : la version figée est **1.1.0** (`contrat-etat-publie-v1.1`, `efedd3e`). Ce qui change : (1) **un octet = une
  version** : `contrat/historique/etat-publie/versions.json` et la photo de chaque version ; la garde du gel rougit sur tout
  changement non versionné des trois fichiers (OpenAPI, matrice, schéma de l'événement), et sur une version qui n'est pas un
  ajout seul (rien ne disparaît ni ne change de type, de borne ou de motif ; `required` et `enum` identiques ; un champ neuf
  jamais exigé) ; **la matrice est figée pour la majeure 1** (une cellule changée = `versionMatrice` 2, contrat 2.0.0,
  événement `@2`) ; (2) Karapace : `etat-publie.changed.essai-value` et `.reel-value` en **`BACKWARD_TRANSITIVE`** ; (3)
  **`prospera-plateforme/contrats/etat-publie/`** : la copie à l'étiquette, `ORIGINE.json`, étiquette
  `contrat-etat-publie-v1.1` dans la plateforme ; la garde partagée (`garde-etat-publie-v1`) y est rejouée, **son fichier
  ne change pas** (les douze copies restent vraies) ; (4) **comportement** : l'émetteur republie sur une montée de
  `versionCode` seule (D-1127-10) ; au premier démarrage du catalogue livré, chaque module installé qui porte une version
  est republié **une fois** (`numero` + 1, même état). **Inchangés** : route, événement, topics, `entitlement.changed`, BFF,
  auth, manifestes. **→ A, C, D** : rien à faire ; tout ajout futur demande une version neuve annoncée ici.

- **2026-11-26, STORY-1127 — LIVRÉ** (catalogue #84, `efedd3e` sur `dev` ; étiquette **`contrat-etat-publie-v1.1`**) :
  conforme à l'annonce ci-dessous, sans écart. Karapace : la v1 → le neuf **compatible BACKWARD**, enregistré sur les deux
  sujets. **→ C et D** : `module.referentiels` est servi ; `assurance` peut retirer son consommateur de
  `entitlement.changed` (D-1006-5). **→ A** : rien à régénérer côté BFF.

- **2026-11-26, STORY-1127 — les référentiels habilités dans l'état publié, annoncé AVANT la fusion**
  (`platform-catalog-service`, branche `MNV-1127` ; fiche `stories/STORY-1127.md`, D-1127-1 → 11). Lu par tous les
  consommateurs de l'état publié (coque, app du cabinet, gardes des modules) et d'abord par **C et D** (`assurance`, D-1006-5 ;
  le fiscal et balance pour EPIC-159). **Un ajout facultatif seul**, au modèle fermé `module`, à la route
  (`GET /api/v1/etat-publie/{organisationId}`, `ModuleEtatPublie` ; la lecture de la console de 1080 aussi) et à
  l'événement (`etat-publie.changed.essai@1`, `.reel@1`), même définition des deux côtés : **`module.referentiels`** =
  `[{ code, version, artifactUri?, checksum? }]` (`minItems: 1` ; `checksum` = `sha256:<64 hexa>`), **la liste du droit,
  celle de `entitlement.changed` v2**, même ordre ; `artifactUri` et `checksum` pour `fiscalite` et `declarations`
  seulement. Présente quand le droit en porte et que le module est installé (comme `versionCode` : jamais en `NON_INSTALLE`
  ni `EN_INSTALLATION`) ; omise sinon, **jamais vide** ; elle **n'ouvre rien** (seul `etat` ouvre). Un changement de la liste
  seule publie un état neuf (`numero` suivant) ; au premier démarrage du catalogue livré, chaque module dont le droit porte
  des référentiels est republié une fois. `schemaVersion` 1, `schemaEtatPublie` 1, topics inchangés (BACKWARD, prouvé sur
  Karapace) ; `contrat/etat-publie.openapi.json` 1.0.0 → **1.1.0**, étiquette **`contrat-etat-publie-v1.1`** (la v1 reste) ;
  manifeste `instance` 1.0.0 → **1.1.0** (`publie` inchangé), recopié dans `copies.json`. **Inchangés** : `entitlement.changed`,
  la matrice, la garde partagée, le BFF (la console lit les référentiels par AP-10, D-1127-8), `prospera-plateforme`, auth.
  **→ A** : rien à régénérer côté BFF ; la coque peut lire le champ en lecteur tolérant.

- **2026-11-26, STORY-1126 — LIVRÉ** (prospera-recette #34, `585d8bd` sur `dev`) : conforme à l'annonce ci-dessous, sans écart.
  **En plus, un comportement de `document-service` (#41, `5261720`), sans contrat** : la GED garde les droits d'un membre
  **60 s par jeton** (`GET /moi/droits` lu une fois par minute au plus) ; un droit retiré chez auth se voit dans la GED en
  une minute au plus (comme dans la comptabilité). Aucune route, aucun fait, aucune variable. **→ A** : rien à régénérer.

- **2026-11-26, STORY-1126 — la GED du cabinet dans le profil de recette, annoncé AVANT la fusion** (`prospera-recette`,
  branche `MNV-1126` ; fiche `stories/STORY-1126.md`, D-1126-1 → 10). Lu par tous ceux qui lèvent la pile de recette (A, C,
  D). **Ajouts seuls**, des réglages : `document-service` reçoit `INSTANCE_ESPACE: ${RECETTE_ESPACE:-REEL}`,
  `AUTH_SERVICE_URL: http://auth-service:3001/api/v1` et `GED_CLE_CABINET: ${RECETTE_GED_CLE_CABINET:-}` ; le paquet tire la
  clé une fois dans `.recette/cle-ged-cabinet.b64` (non versionné) et la passe à chaque `docker compose` qu'il lance (comme
  la clé de signature commune, D-1115-3) ; un compose lancé à la main garde la GED du cabinet fermée (503). Recette neuve :
  `npm run recette -- archives` (lève `dossier-service`, `document-service`, `admin-panel` à la demande). Aucune autre
  recette ne change ; aucune route, aucun fait ni droit d'un service (un défaut révélé par la recette sera annoncé à part).

- **2026-11-26, cinquième suite de STORY-979 — LIVRÉ** (catalogue #83, `ce8cbc0` sur `dev`) : conforme à l'annonce
  ci-dessous, sans écart. `copies.json` depuis `prospera-stories@59ed625` : `paiement` 1.2.0 et `ged` 1.10.0 ; aucun
  autre manifeste. **→ A** : rien à régénérer (aucune OpenAPI du catalogue ni du BFF ne change).
- **2026-11-26, cinquième suite de STORY-979 (ordre « g », D-L7B-11) — deux manifestes recopiés au catalogue, annoncé
  AVANT la fusion** (`platform-catalog-service`, branche `MNV-979-manifestes-paiement-ged` ; fiche `stories/STORY-979.md`,
  « Cinquième suite (2026-11-26) », D-979-35 → 40). `copies.json` depuis `main` (copie entière) : **`paiement` 1.1.0 →
  1.2.0** (← D, STORY-1141 : `paiement.compte.changed@1` gagne `numeroImprimable` facultatif ; `PUT
  /api/v1/comptes-encaissement/{compteId}/numero-imprimable` hors lecture seule) et **`ged` 1.9.0 → 1.10.0** (« f » :
  `GET /api/v1/ged/cabinet/pieces/{pieceId}/versions/{version}` en `routesLectureSeule`). Aucun autre manifeste, aucun
  droit (auth inchangé), aucune route ni aucun topic du catalogue ne change ; une base déjà semée reçoit les deux versions
  à son prochain démarrage.

- **2026-11-26, suite de STORY-1119 — LIVRÉ** (document-service #40, `5d060aa` sur `dev`) : conforme à l'annonce
  ci-dessous, sans écart. Manifeste `ged` 1.10.0 dans le service (`prospera-stories@10d9d6e`, sha256 `0a0f6826…acbb0`) ;
  au catalogue avec « g ». **→ C** : la route est servie (voir « Réponses »). **→ A** : `MetadonneesDeVersionDto`,
  `DestructionDUneVersionDto`, `DesinscriptionDUneVersionDto` dans l'OpenAPI vivant de `document-service` (tag
  `ged-cabinet`) ; `GET …/natures` rend `version: "2026.2"`.
- **2026-11-26, suite de STORY-1119 (ordre « f », D-L7B-10) — la validation du client et la référence d'une version,
  annoncé AVANT la fusion** (`document-service`, GitHub `prospera-ocr-service`, branche `MNV-1119-reference` ; fiche
  `stories/STORY-1119.md`, « Suite du 2026-11-26 », D-1119-19 → 26). Demandé par C (STORY-324). **Ajouts seuls** ; aucun
  droit neuf (auth inchangé), aucun fait neuf ni changé, aucune collection ni variable.
  - **Plan de classement du cabinet `2026.2`** (`GET …/ged/cabinet/natures` : `version: "2026.2"`) : 2026.1 et une nature
    **`VALIDATION_CLIENT`** « Validation du client » — `ANNUEL` / `FISCAL` (exercice exigé), non sensible, 10 ans après la
    fin de l'exercice ; servie à tous les fonds, ouverts avant ou après. Un cabinet qui l'avait déjà créée garde la sienne.
  - **Route neuve `GET /api/v1/ged/cabinet/pieces/{pieceId}/versions/{version}`** (jeton du membre, `ged:piece:consulter`,
    portée du dossier) → `MetadonneesDeVersionDto` `{ pieceId, version, versionCourante, courante, empreinte, taille,
    typeContenu, nature, dossierId, fondsNumero, deposeLe, etatAntivirus, etat: CONSERVEE | DETRUITE | RETIREE,
    destruction?: { numero, le, procesVerbal }, desinscription?: { ecritureId, le } }` ; `empreinte` = SHA-256 du clair,
    64 hexadécimaux minuscules (format de `ged.piece.recue`). ⛔ Ni contenu, ni texte lu, ni nom de fichier, ni index.
    Refus : `403 DROIT_INSUFFISANT`, `403 GED_NOT_ENTITLED`, `404 PIECE_INCONNUE` (hors portée, autre cabinet, sensible
    sans son droit compris), `404 VERSION_INCONNUE`, `400`. Une pièce détruite (1121) ou retirée (1124) : `200`, l'état
    le dit.
  - **Manifeste `ged` 1.10.0** (`manifestes/ged.manifest.ts`, cette PR) : la route en `routesLectureSeule` ; recopié
    dans le service par le code, au catalogue avec « g » (copie entière, D-1119-25). **→ C** (STORY-336) : la route à
    appeler au jeton du membre. **→ A** : types à régénérer depuis l'OpenAPI vivant (`MetadonneesDeVersionDto`) quand
    un écran lira la référence (FE-081, FE-143).

- **2026-11-26, STORY-1125 — LIVRÉ** (document-service #39, `5c50ca6` sur `dev` ; BFF #45, `959aeee` et `81817fe`) :
  conforme à l'annonce ci-dessous ; écarts D-1125-14 → 16 (la liste du BFF garde l'ordre des champs de la GED ; `orgId` du
  BFF exigé en ObjectId ; refus de plateforme en `403` générique). Manifeste `ged` inchangé. **Types à régénérer** (A)
  depuis les deux OpenAPI vivants : BFF `ArchivageDesCabinetsDto`, `ArchivageDuCabinetDto`, `ArchivageDUnCabinetDto`,
  `TotalDArchivageDto`, `MoisDArchivageDto`, `QuotaDArchivageDto`, `PoserQuotaDArchivageRequestDto` ; `document-service`
  : les mêmes noms (tag `ged-plateforme`) et `quotaSource` sur `GET …/ged/cabinet/quota`.
- **2026-11-26, STORY-1125 — l'archivage se mesure et se vend, annoncé AVANT le code** (`document-service`, GitHub
  `prospera-ocr-service`, et le BFF `admin-panel`, branches `MNV-1125` ; fiche `stories/STORY-1125.md`, D-1125-1 → 13).
  **Ajouts seuls** ; aucun droit neuf (auth inchangé), aucun fait neuf, **`ged.quota.depasse` inchangé** (il lit désormais
  le quota du cabinet), manifeste `ged` inchangé (D-1125-12, aucune recopie au catalogue).
  - **`document-service`, surface de la plateforme** (permissions du jeton, `perms`, patron de STORY-105 ; sans elle
    `403`) : `GET /api/v1/ged/plateforme/archivage?mois=AAAA-MM` (`org:read`) → `{ mois, calculeLe, cabinets: [{
    organisationId, total, mois, quota }], tronque }` ; `GET /api/v1/ged/plateforme/cabinets/{organisationId}/archivage?du=&au=`
    (`org:read`) → `{ organisationId, calculeLe, total, mois: [...], quota }` (douze mois par défaut, 36 au plus) ;
    `PUT /api/v1/ged/plateforme/cabinets/{organisationId}/quota` (`entitlement:grant`), corps `{ quotaOctets: entier ≥ 1 |
    null, offre? }` → le bloc `quota`. Compteurs : `fonds`, `fondsOuverts`, `fondsFermes`, `piecesVersees`, `pagesVersees`,
    `volumeOctets`, `boitesCotees` (le total dit ce qui est là, le mois ce qui a été fait, D-1125-2) ; quota : `{
    quotaOctets, source: OFFRE | SERVICE, offre?, poseLe?, posePar?, volumeOctets, depasse, utilisationPourcent }`. Refus
    `400 MOIS_INVALIDE`, `400 PERIODE_INVALIDE`. ⛔ Aucun numéro de fonds, dossier, nom ni contenu de pièce (AC-3).
  - **`document-service`, côté cabinet** : `GET …/ged/cabinet/quota` et l'accusé d'un dépôt rendent le quota du cabinet
    (celui de son offre, sinon celui du service) et un champ facultatif neuf **`quotaSource`** (`OFFRE` | `SERVICE`).
  - **Collection neuve** `ged_quotas_cabinet` (le quota posé par Money Vibes, l'offre, qui, quand, les 50 derniers
    changements).
  - **BFF** (relais de la console, AP-51) : `GET /api/v1/admin/archivage?mois=` et `GET
    /api/v1/admin/orgs/{orgId}/archivage?du=&au=` (`org:read`), `PUT /api/v1/admin/orgs/{orgId}/archivage/quota`
    (`entitlement:grant`) ; projection champ par champ, `503` sur un corps hors forme ; variable facultative neuve
    `DOCUMENT_SERVICE_URL` (défaut `http://document-service:3006/api/v1`). **→ A** : les types se génèrent depuis les deux
    OpenAPI vivants après la fusion ; l'écran AP-51 est au lot 8.

- **2026-11-26, STORY-1124 — LIVRÉ** (document-service #38, `b18d3ad` sur `dev` ; catalogue #82, `9674aeb`) : conforme à
  l'annonce ci-dessous ; écarts D-1124-9 → 12 (la sortie d'une pièce rend aussi 409 `PIECE_HORS_BOITE`, code existant,
  quand son original vient de changer de boîte ; `desinscription` déclarée au schéma Mongo). **`comptabilite.facture.desinscrite`
  v1** : schéma `prospera-ocr-service/contrat/consommes/comptabilite.facture.desinscrite.v1.json` (`86a50e6f…2ecf`),
  **accepté par C** (STORY-338) tel quel. **→ A** : types à régénérer depuis l'OpenAPI vivant (champ `desinscription` de
  la vue d'une pièce, refus `PIECE_SORTIE` et `PIECE_RETIREE` ; aucun DTO de réponse neuf).
- **2026-11-26, STORY-1124 — le circuit sans trou, annoncé AVANT le code** (`document-service`, GitHub
  `prospera-ocr-service`, branche `MNV-1124` ; fiche `stories/STORY-1124.md`, D-1124-1 → 8). **Aucune route neuve, aucun
  droit neuf, aucun fait publié.** Ajouts seuls :
  - **Réception** (`POST …/ged/cabinet/fonds/{numero}/receptions`) : bordereau et boîtes dans une transaction MongoDB ;
    réponse inchangée.
  - **Mouvements d'une boîte verrouillés** (sortie d'une boîte ou d'une pièce, retour, restitution, original relié) : la
    boîte s'écrit d'abord dans la transaction (`ged_boites.mouvements`), l'état se rejuge dans la session. Refus
    inchangés (`DEJA_SORTIE`, `DEJA_RENTREE`, `BOITE_RESTITUEE`, `BOITE_SORTIE`) ; **refus neuf 409 `PIECE_SORTIE`** sur
    `PUT …/pieces/{pieceId}/original` quand l'original est dehors.
  - **Facture désinscrite** : la GED consomme **`comptabilite.facture.desinscrite` v1, proposé à C** (« Demandes »), dans
    le groupe `ged.comptabilite` ; une copie jamais versée est **retirée** du fonds (liste, versement, reprises, export,
    échues, index ; fichiers gardés ; **refus neuf 409 `PIECE_RETIREE`** sur contrôle, indexation, version, original),
    une copie versée est **gardée** ; une attente désinscrite ne se range plus.
  - **Vue d'une pièce** (`GET …/ged/cabinet/pieces/{pieceId}` et toute réponse qui la rend) : champ facultatif neuf
    **`desinscription?: { ecritureId, le, issue: RETIREE | GARDEE }`**.
  - **Manifeste `ged` 1.9.0** (`manifestes/ged.manifest.ts`, cette PR) : `comptabilite.facture.desinscrite` en
    `consomme` ; recopié dans le service par le code, puis au catalogue. **→ A** : types à régénérer depuis l'OpenAPI
    vivant (descriptions seules, aucun DTO de réponse neuf) ; rien à faire avant le lot 8.

- **2026-11-26, suite de STORY-953 — PUBLIÉ** (plateforme #41, `d68a468` sur `dev`, étiquette **`contrats-instance-v1.1`**) :
  conforme à l'annonce ci-dessous, sans écart. Empreintes (sha256) à l'étiquette : `export-c13-reponse.schema.json`
  `93074ea3…4dba`, `export-c13-csv.cas.json` `2a139ec9…b1c4`, `instance-c13.openapi.json` `c128e320…3052` ; les cinq
  autres fichiers inchangés depuis `contrats-instance-v1`.
- **2026-11-26, suite de STORY-953 (ordre « e », D-L7B-9) — le contrat de l'export C13, annoncé AVANT la fusion**
  (`prospera-plateforme`, branche `MNV-953-export`, PR #41 ; fiche `stories/STORY-953.md`, « Suite du 2026-11-26 », D-953-10 →
  15). **Ajouts seuls** à `contrats/instance/` : l'import, l'effacement, le certificat et le jeu ne changent pas d'un
  octet. Demandé par D (STORY-1140) ; la forme est celle que servent `balance-service` (STORY-1021, D-1021-6 → 8) et
  `prospera-bilan-service` (STORY-1140), relue dans leur code. Étiquette neuve **`contrats-instance-v1.1`** après la fusion.
  - **`export-c13-reponse@1`** (neuf, `export-c13-reponse.schema.json`) : la réponse 200 en JSON de `GET
    /api/v1/instance/<code>/{organisationId}/export` — `{ schemaVersion: 1, module, organisationId, espace: ESSAI | REEL,
    exporteLe, objets: [{ objet, collection, nombre ≥ 0, enregistrements: documents en Extended JSON relaxed }] }`, objets
    dans l'ordre du plan d'export du module (avec `objet`, ce seul objet).
  - **`export-c13-csv.cas.json`** (neuf, contrat `export-c13-csv@1`) : les huit règles du CSV d'un objet (BOM, `;`, CRLF,
    RFC 4180, en-tête par ordre d'apparition, `a.b`, feuilles `$…`, tableau en JSON, formules neutralisées puis échappées,
    nombres jamais neutralisés) et **huit cas** (documents → texte exact du fichier) : les six vecteurs de balance et
    deux de plus (tabulation, CR, `+`, guillemets, saut de ligne, booléen, `$numberLong` négatif ; feuille à valeur
    composée `$binary`, `$date` hors plage). Rejoués à l'octet contre le code de balance (`dev` `44be0c1`) et de bilan
    (`MNV-1140` `e13d874`) : 8/8 chacun.
  - **`instance-c13.openapi.json` 1.1.0** : la route `GET …/export` (paramètres `format` = `json` (défaut) | `csv`,
    `objet` exigé en CSV ; 200 `application/json` ou `text/csv` en pièce jointe `export-<code>-<objet>-<organisationId>.csv`
    ; en-tête `Cache-Control: no-store`) ; refus dans leur ordre : 401 ; 403 `IDENTITE_DE_SERVICE_REQUISE` |
    `IDENTITE_DE_SERVICE_REFUSEE` | `ORGANISATION_HORS_JETON` ; 400 `FORMAT_NON_SERVI` (`details.formatsServis`) ; 400
    `OBJET_REQUIS` (`details.objetsServis`) ; 422 `OBJET_INCONNU` (`details.objetsServis`) ; 403 `{MODULE}_NOT_ENTITLED`
    (`details.etatPublie`). Le corps `Refus` commun gagne `error` et `details` **facultatifs** (ce que les modules servent
    déjà) ; `RefusExport` nomme les `details` de l'export.
  - **Qui recopie** : balance (C) et bilan (D), à l'octet, à l'étiquette `contrats-instance-v1.1` (le garde de balance
    attend l'origine `contrats-instance-v1 ` : C l'ajuste en recopiant). Le catalogue garde sa copie épinglée à
    `contrats-instance-v1` (il n'appelle pas l'export, D-953-15). **→ A** : rien (aucune route d'écran, aucun type à
    régénérer).

- **2026-11-26, STORY-1123 — LIVRÉ** (document-service #37, `7e65881` sur `dev` ; catalogue #81, `85aee3a`) : conforme
  à l'annonce ci-dessous ; écarts D-1123-12 → 14 (curseur rendu dès qu'une page est pleine ; quota regardé au passage du
  jour). Sujets au registre : `<topic>-value`, schémas `prospera-ocr-service/contrat/schemas/`. **Types à régénérer**
  (A) depuis l'OpenAPI vivant : `PiecesEchuesDuCabinetDestructionDto`.
- **2026-11-26, STORY-1123 — les alertes de l'archiviste, annoncé AVANT le code** (`document-service`, GitHub
  `prospera-ocr-service`, branche `MNV-1123` ; fiche `stories/STORY-1123.md`, D-1123-1 → 11). **Ajouts seuls** ; le
  chemin de l'assurance ne change pas. Consommateur attendu : **`prospera-notification-service` (D)**, cloche et e-mail
  (demande au § « Demandes »).
  - **Cinq topics neufs** (outbox, dans la transaction de leur cause ; clé `organisationId` ; schémas JSON au dépôt,
    `contrat/schemas/`, sujets neufs au registre, BACKWARD) : **`ged.original.retour-en-retard`** (une sortie non rentrée
    à 1, 7, 30 jours de retard), **`ged.conservation.echeance-proche`** (un fait par fonds et par passage : les pièces qui
    entrent dans l'horizon, `GED_ALERTE_ECHEANCE_JOURS` = 90, ou déjà échues), **`ged.quota.depasse`** (une fois par
    franchissement), **`ged.integrite.ecart`** (une campagne en écart ou au journal rompu), **`ged.destruction.changed`**
    (`PROPOSEE`, `VISEE`, `REFUSEE`, `ACCORDEE`, `ABANDONNEE`, `EXECUTEE`). Chaque fait porte `destinataires` (identifiants
    d'utilisateur connus de la GED ; vide : à `notification` de choisir). ⛔ Aucun contenu de pièce (ni tiers, ni NIF, ni
    montant, ni texte lu), ni motif, ni emprunteur, ni raison sociale.
  - **Route neuve** : `GET /api/v1/ged/cabinet/pieces-echues?horizonJours=&curseur=&limite=` (`ged:fonds:gerer`) : les
    pièces échues (et, avec l'horizon, proches) de tout le cabinet, par échéance ; les lignes de la liste d'un fonds plus
    `echue`, `fondsNumero`, `dossierId`, `raisonSociale` ; `400 CURSEUR_INVALIDE`.
  - **Données** : `ged_index_recherche.echeance` et `.echeanceAnnoncee` ; `ged_sorties.retardAnnonce` ; collection
    `ged_alertes`. Variable `GED_ALERTE_ECHEANCE_JOURS`. Aucun droit neuf, aucune file ni minuterie neuve (le passage
    quotidien est porté par le balayage `ged-index` de STORY-1122).
  - **Manifeste `ged` 1.8.0** (cette annonce) : cinq faits publiés, une route de lecture ; recopié au catalogue par B
    après la fusion du code.

- **2026-11-26, STORY-1122 — retrouver dans tous les fonds du cabinet, annoncé AVANT le code** (`document-service`,
  GitHub `prospera-ocr-service`, branche `MNV-1122` ; fiche `stories/STORY-1122.md`, D-1122-1 → 12). **Ajouts seuls**,
  sous `/api/v1/ged/cabinet` ; le chemin de l'assurance ne change pas.
  - **Route neuve** : `GET …/recherche` (`ged:piece:consulter`) : les critères de `…/fonds/{numero}/recherche` (`q`,
    `mois`, `nature`, `exercice`, `tiers`, `dateDu`, `dateAu`, `montantMin`, `montantMax`, `reference`, `rubrique`,
    `limite` ≤ 100, `curseur`) plus `fonds` et `dossierId` → `{ total, resultats, curseurSuivant? }`. Portée : tout le
    cabinet pour `TENANT_ADMIN` et `ged:fonds:gerer`, ses dossiers pour un collaborateur. Nature sensible : absente sans
    `ged:sensible:consulter`, appariée par ses seules métadonnées avec ; pièce détruite : jamais.
  - **`GET …/fonds/{numero}/recherche`** : même forme ; chaque résultat **gagne** `fondsNumero`, `dossierId`,
    `raisonSociale?` ; le curseur reste opaque (sa valeur change de forme : ne pas le fabriquer). **L'appariement
    change** : texte lu par mot entier (sans accents ni casse), métadonnées par début de mot (trois caractères au
    moins) ; `tiers`/`reference` par début de mot (« `tiers=eet` » ne trouve plus « CEET »). Plus de borne de 500 textes.
  - **Index aveugle** : collection neuve `ged_index_recherche` (jetons `HMAC-SHA256` tronqués sous une clé du cabinet
    dérivée de `GED_CLE_CABINET` ; aucun mot en clair) ; file BullMQ neuve **`ged-index`** (planificateur répétable
    `ged-index-balayage`) ; variable neuve **`GED_INDEX_BALAYAGE_SECONDES`** (défaut 15, `0` coupe). Une recherche par
    mots sans `GED_CLE_CABINET` : 503 `CHIFFREMENT_INDISPONIBLE` (code existant).
  - **Versement, liste des pièces d'un fonds, reprises** : sans la borne de 1 000 ; aucune forme ne change.
  - DTO de réponse neufs à l'OpenAPI de `document-service` (`ResultatsDeRechercheDto`). Aucun droit neuf (auth
    inchangé), aucun fait Kafka, aucune dépendance neuve.
  - **Manifeste `ged` 1.7.0** (`manifestes/ged.manifest.ts`, cette PR) : `GET /api/v1/ged/cabinet/recherche` en
    `routesLectureSeule` ; recopié dans le service par le code, **puis au catalogue par B** après la fusion du code.
    **→ A (FE-143)** : types à régénérer quand l'écran viendra. **Pour C et D** : rien.
  - **Amendé au code, AVANT la fusion** (document-service #36) : refus neuf **`400 CURSEUR_INVALIDE`** (un curseur qui ne
    vient pas d'une page) ; `fonds` (80 caractères au plus) et `dossierId` (24 hexadécimaux) validés (400). Un texte lu
    attendu se revoit au balayage suivant tant que sa lecture est planifiée (40 balayages au plus), avec un délai
    croissant (jusqu'à 24 h) pour une lecture en échec ou absente. Aucune autre forme ne change.
  - **Livré le 26/11** : document-service #36 (`27f1e8d`), catalogue #80 (`98d6b25`, `ged` 1.7.0 au catalogue).

- **2026-11-26, STORY-1121 — la destruction proposée, puis visée, annoncé AVANT le code** (`document-service`, GitHub
  `prospera-ocr-service`, branche `MNV-1121` ; `auth-service`, branche `MNV-1121` ; fiche `stories/STORY-1121.md`,
  D-1121-1 → 10). **Ajouts seuls**, sous `/api/v1/ged/cabinet` ; le chemin de l'assurance ne change pas.
  - **Droits (auth)** : `ged:destruction:proposer` (`CAB_ARCHIVISTE`, `CAB_ASSOCIE`) et `ged:destruction:viser`
    (`CAB_ASSOCIE`) entrent au catalogue de tenant, **hors du jeton** (`droitsHorsJeton` de `GET /moi/droits`), dans la
    table d'accès du cabinet. Les deux codes sont **déjà au manifeste `ged`** : `droits` ne change pas. Catalogue 165 →
    167 codes (24 + 143), borne inchangée ; `moi-droits` 1.1.0 et `identity.droits.changed@1` inchangés.
  - **Gel** (« en litige ou en contrôle », qui n'existait nulle part) : `POST …/fonds/{numero}/gels` `{ motif: LITIGE |
    CONTROLE_FISCAL | CONTROLE_SOCIAL | AUTRE_CONTROLE, reference?, observation?, exercices?, pieces? }` → 201
    (`GEL-AAAA-NNNNN`, `ged:fonds:gerer`) ; `GET …/fonds/{numero}/gels` ; `POST …/gels/{numero}/levee` `{ observation }`
    (`ged:destruction:viser`). Refus neufs : `404 GEL_INCONNU`, `409 GEL_DEJA_LEVE`.
  - **Pièces échues** : `GET …/fonds/{numero}/pieces-echues?curseur=&limite=` (`ged:fonds:gerer`), lue par pages ; chaque
    ligne porte `echeance` et `blocage?` (`GEL`, `SORTIE`, `PROPOSEE`). Une pièce permanente n'est échue qu'après la
    fermeture du fonds.
  - **Destruction** : `POST …/fonds/{numero}/destructions` `{ pieces?, observation? }` → 201 (`DES-AAAA-NNNNN`,
    `ged:destruction:proposer`) ; `GET …/fonds/{numero}/destructions`, `GET …/destructions/{numero}`, `GET
    …/destructions/{numero}/pieces` (`ged:fonds:gerer`) ; `POST …/destructions/{numero}/visa` `{ decision: VISEE |
    REFUSEE, observation? }` (`ged:destruction:viser`, jamais le proposant) ; `POST …/destructions/{numero}/accord`
    (multipart : `decision`, `accordePar`, `accordeLe`, `fichier`) ; `POST …/destructions/{numero}/abandon` ; `POST
    …/destructions/{numero}/execution` → 202 (file BullMQ neuve **`ged-destructions`**) ; `GET
    …/registre-des-destructions`. Documents probants de types neufs **`BORDEREAU_DE_DESTRUCTION`** (`BDE-`, émis au
    visa, l'accord signé du client en `exemplaireSigne`) et **`PROCES_VERBAL_DE_DESTRUCTION`** (`PVD-`). Refus neufs :
    `404 DESTRUCTION_INCONNUE`, `409 PIECES_NON_DESTRUCTIBLES`, `AUCUNE_PIECE_DESTRUCTIBLE`, `ETAT_DE_DESTRUCTION`,
    `VISA_PAR_LE_PROPOSANT`, `PIECE_DETRUITE`, `400 OBSERVATION_REQUISE`, `410 PIECE_DETRUITE`, `410 EXPORT_DETRUIT`.
  - **Une pièce détruite** : la vue gagne `destruction?` (`{ numero, le, procesVerbal }`), ses versions `detruite` ;
    contenu et texte lu en 410 ; `ResultatDuControle` (vérification, campagnes) gagne `detruites` : une version détruite
    régulièrement **n'est jamais `FICHIER_ABSENT`** ; l'export la liste sans fichier ; l'export gagne `volumesDetruits`.
  - **Journal d'intégrité** : actes neufs `GEL`, `GEL_LEVE`, `DESTRUCTION_PROPOSEE`, `DESTRUCTION_VISEE`,
    `DESTRUCTION_ACCORDEE`, `DESTRUCTION_ABANDONNEE`, `DESTRUCTION` (l'énumération `acte` de l'OpenAPI s'élargit).
  - Collections neuves `ged_gels`, `ged_destructions`, `ged_destructions_lignes` ; champs neufs `destruction`
    (`ged_pieces`, `ged_versions`), `volumesDetruits` (`ged_exports_fonds`). **Aucun fait Kafka publié** (STORY-1123).
    Aucune dépendance neuve, aucune variable neuve.
  - **Manifeste `ged` 1.6.0** (`manifestes/ged.manifest.ts`, cette PR) : six routes `GET` neuves en
    `routesLectureSeule` ; `droits`, `publie`, `consomme` inchangés ; recopié dans le service par le code, **puis au
    catalogue par B** après la fusion du code. **→ A (FE-143)** : types à régénérer depuis l'OpenAPI de
    `document-service` quand l'écran viendra. **Pour C et D** : rien (D : l'alerte d'échéance viendra par STORY-1123).
  - **Livré le 26/11** : document-service #35 (`023446c`), auth #51 (`e9c32c1`), catalogue #79 (`08f08d6`, `ged` 1.6.0 au
    catalogue). Au code, ajouts seuls (D-1121-11 → 13) : raison de retrait `VERSION_AJOUTEE`, `procesVerbal` dans la
    marque d'une pièce, exécution redemandable sur `EN_EXECUTION`, `restantes`, `bordereauDocument`,
    `procesVerbalDocument`, `destructionNumero`, `volumesDetruits`, `detruites` (contrôle de campagne).

- **2026-11-25, STORY-1120 — fin de mission et réversibilité, annoncé AVANT le code** (`document-service`, GitHub
  `prospera-ocr-service`, branche `MNV-1120` ; fiche `stories/STORY-1120.md`, D-1120-1 → 9). **Ajouts seuls**, sous
  `/api/v1/ged/cabinet` ; le chemin de l'assurance ne change pas.
  - **Fermeture du fonds** : `POST …/fonds/{numero}/fermeture` `{ motif: FIN_DE_MISSION | DEPART_DU_CLIENT,
    observation? }` (`ged:fonds:gerer`) → le fonds ; **et avec le dossier client** : la GED consomme **`dossier.updated`**
    (topic existant de `dossier-service`, groupe neuf `ged.dossiers-clients`) et ferme les fonds ouverts d'un dossier
    `ARCHIVE` (motif `DOSSIER_ARCHIVE`). Irréversible. La vue d'un fonds gagne `etat` (`OUVERT` | `FERME`) et
    `fermeture?` `{ le, par, motif, origine, observation? }`. **Refus neufs** : `409 FONDS_FERME` (`details: { fermeLe,
    motif }`) sur `POST …/pieces`, `…/pieces/{id}/versions`, `…/fonds/{n}/versements`, `…/reprises`, `…/receptions` ;
    `409 FONDS_DEJA_FERME`. Une facture inscrite par la comptabilité attend un fonds ouvert (`SANS_FONDS`).
  - **Export complet** : `POST …/fonds/{numero}/exports` → 202 `{ numero: EXP-AAAA-NNNNN, etat, demandeLe }`, `GET
    …/fonds/{numero}/exports`, `GET …/exports/{numero}`, `GET …/exports/{numero}/volumes/{rang}` (`application/zip`,
    `attachment`, `X-Empreinte-Sha256`). Produire et télécharger : `ged:fonds:gerer` **et** `ged:sensible:consulter`.
    File BullMQ neuve `ged-exports` ; variable neuve **`GED_EXPORT_VOLUME_OCTETS`** (défaut 50 000 000). Volumes ZIP
    sans compression : les fichiers en clair, et un volume d'index (`index.json`, `index.csv`, `bordereaux.json`,
    `journal-integrite.json`, `controle-integrite.json`, `originaux-papier.json`, documents probants, `empreintes.sha256`
    pour `sha256sum -c`) ; un certificat d'intégrité neuf quand le fonds le permet. Refus neufs : `404 EXPORT_INCONNU`,
    `VOLUME_INCONNU`, `409 EXPORT_NON_TERMINE`, `409 INTEGRITE_EN_ECART`, `503 FILE_INDISPONIBLE`, `503
    JOURNAL_INDISPONIBLE`.
  - **Bordereau de restitution** : `POST …/exports/{numero}/bordereau-de-restitution` `{ remisA, remisLe, moyen:
    TELECHARGEMENT | SUPPORT_REMIS, observation? }` → 201, document probant de type neuf **`BORDEREAU_DE_RESTITUTION`**
    (`BRN-AAAA-NNNNN`, PDF par `GET …/documents-probants/{numero}/pdf`) ; `POST …/documents-probants/{numero}/exemplaire-signe`
    (multipart `fichier`, `signePar`, `signeLe`) → 201, `GET …/documents-probants/{numero}/exemplaire-signe`. Le document
    probant gagne `exemplaireSigne?`. Refus neufs : `409 EXPORT_AVANT_FERMETURE`, `BORDEREAU_DEJA_EMIS`,
    `EXEMPLAIRE_NON_ATTENDU`, `EXEMPLAIRE_DEJA_DEPOSE`, `404 EXEMPLAIRE_ABSENT`.
  - **Journal d'intégrité** : actes neufs `FERMETURE`, `EXPORT`, `EXPORT_TELECHARGE`, `EXEMPLAIRE_SIGNE` (l'énumération
    `acte` de l'OpenAPI s'élargit) ; `DOCUMENT_EMIS` porte aussi le bordereau de restitution.
  - Collection neuve `ged_exports_fonds` ; champs neufs `fermeture` (`ged_fonds_cabinet`), `exemplaireSigne`
    (`ged_documents_probants`). **Aucun droit neuf** : auth et la table d'accès du cabinet inchangés. **Aucun fait Kafka
    publié** ; un topic existant consommé en plus. Aucune dépendance neuve. **`dossier-service` inchangé** (il publie
    déjà `statut: ARCHIVE` sur `dossier.updated`).
  - **Manifeste `ged` 1.5.0** (`manifestes/ged.manifest.ts`, cette PR) : `consomme` gagne `dossier.updated` ; quatre
    routes `GET` neuves en `routesLectureSeule` ; recopié dans le service par le code, **puis au catalogue par B** après
    la fusion du code. **→ A (FE-143)** : types à régénérer depuis l'OpenAPI de `document-service` quand l'écran
    viendra. **Pour C et D** : rien.
  - **Livré le 25/11** : document-service #34 (`b92ac18`), catalogue #78 (`ea10b51`, `ged` 1.5.0 au catalogue). Au code,
    ajouts seuls (D-1120-10, 11) : `fermeture.journalRang`, `exportNumero` d'un document probant ; DTO de réponse
    `…ReversibiliteDto`, `ExemplaireSigneProbantDto`.

- **2026-11-25, STORY-1119 — les archives ont valeur de preuve, annoncé AVANT le code** (`document-service`, GitHub
  `prospera-ocr-service`, branche `MNV-1119` ; fiche `stories/STORY-1119.md`, D-1119-1 → 11). **Ajouts seuls**, sous
  `/api/v1/ged/cabinet` ; le chemin de l'assurance ne change pas.
  - **Journal d'intégrité chaîné, un par cabinet** : entrées `{ rang, le, acte, acteurId, fondsNumero?, pieceId?,
    version?, details, precedente, empreinte }` (SHA-256 de la forme canonique ; 64 zéros avant la première). Actes :
    `VERSEMENT`, `SCELLEMENT`, `VERIFICATION`, `CONTROLE_PERIODIQUE`, `CONSULTATION_SENSIBLE` (contenu ou texte lu d'une
    nature sensible), `DOCUMENT_EMIS`. `GET …/journal-integrite?depuisRang=&limite=&fondsNumero=`, `GET
    …/journal-integrite/verification` (`rupture: { rang, raison }`, raisons `EMPREINTE_FAUSSE`, `LIEN_ROMPU`,
    `RANG_MANQUANT`). **Refus neuf** : `503 JOURNAL_INDISPONIBLE` sur le contenu ou le texte d'une pièce sensible quand
    l'entrée ne peut pas s'écrire.
  - **Contrôle périodique des empreintes** : file BullMQ `ged-integrite`, planificateur `ged-controle-integrite`,
    variable neuve **`GED_CONTROLE_INTEGRITE_MOTIF`** (cron, défaut `0 3 * * *` UTC, `AUCUN` le coupe). `POST
    …/controles-integrite` (202), `GET …/controles-integrite`, `GET …/controles-integrite/{campagneId}`, `GET
    …/fonds/{numero}/controles-integrite`. Écarts nommés : `FICHIER_MODIFIE`, `FICHIER_ABSENT`, `VERSION_AJOUTEE`, et
    **deux neufs** `SCELLE_MODIFIE`, `LIEN_ROMPU` (aussi dans la réponse de `POST …/fonds/{numero}/verification`, sans
    `pieceId` ni `version`) ; `JOURNAL_ROMPU` au niveau d'une campagne.
  - **Documents probants figés** (NFR-4) : `POST …/fonds/{numero}/bordereaux/{rang}/attestation-de-numerisation`
    (`ATT-AAAA-NNNNN`), `POST …/fonds/{numero}/certificat-d-integrite` (`CERT-AAAA-NNNNN`), `GET
    …/fonds/{numero}/documents-probants`, `GET …/documents-probants/{numero}/pdf` (`attachment`, `X-Empreinte-Sha256`).
    Refus neufs : `409 BORDEREAU_NON_SCELLE`, `409 AUCUN_SCELLE`, `409 INTEGRITE_EN_ECART` (`details.ecarts`), `409
    JOURNAL_ROMPU`.
  - Collections neuves `ged_journal_integrite`, `ged_journal_integrite_tetes`, `ged_campagnes_integrite`,
    `ged_controles_integrite`, `ged_documents_probants`. **Aucun droit neuf** (`ged:fonds:gerer` lit et émet,
    `ged:versement:verser` lance un contrôle) : **auth et la table d'accès du cabinet inchangés**. **Aucun fait Kafka
    neuf.** Aucune dépendance neuve.
  - **Manifeste `ged` 1.4.0** (`manifestes/ged.manifest.ts`, cette PR) : sept routes `GET` neuves en
    `routesLectureSeule` ; recopié dans le service par le code, **puis au catalogue par B** après la fusion du code
    (suite de 1119). **→ A (FE-143)** : types à régénérer depuis l'OpenAPI de `document-service` quand l'écran viendra.
    **Pour C et D** : rien.
  - **Livré le 25/11** : document-service #33 (`b7b3f91`), catalogue #77 (`f4fcee0`, `ged` 1.4.0 au catalogue : un
    catalogue neuf le sème, un catalogue semé le reçoit à son prochain démarrage). Au code, deux ajouts au contrat
    (D-1119-12, 13) : le CORS du service **expose** `X-Empreinte-Sha256` et `Content-Disposition` ; les dix routes
    neuves ont leurs DTO de réponse à l'OpenAPI (`…IntegriteDto`, `DocumentProbantDto`).

- **2026-11-25, quatrième suite de STORY-979 — le manifeste `balance` 1.2.0 publié au catalogue, annoncé AVANT la
  fusion du code** (`prospera-platform-catalog-service`, branche `MNV-979-manifeste-balance`, PR #76 ; fiche
  `stories/STORY-979.md`, « Quatrième suite (2026-11-25) », D-979-29 → 34 ; demande de C, STORY-1020). Aucune route,
  aucun champ, aucun topic du catalogue ne change de forme ; aucun droit ne change.
  - **`copies.json`** recopié depuis `prospera-stories@ac8e450` (sha256 de `manifestes/balance.manifest.ts` :
    `44f89c99…d8fefe`) ; seul un manifeste change : **`balance` 1.1.0 → 1.2.0**, `GET
    /api/v1/dossiers/{dossierId}/rapprochement/etat/export` en `routesLectureSeule` (servie par balance-service #165,
    fusionné). Ses dix `droits` inchangés. La copie entière n'entraîne rien d'autre (seul `bdf7218` touche
    `manifestes/` depuis `bd9340e`, la copie de #75).
  - La garde contre `main` redevient verte (48) : la réserve de D-979-24 est levée.
  - **Auth inchangé.** **Pour C** : un catalogue neuf sème la 1.2.0 ; un catalogue déjà semé la reçoit à son prochain
    démarrage (D-979-13). **Pour A et D** : rien à régénérer.

- **2026-11-25, correctif de STORY-1115 — la pile de recette sème ses paquets fiscaux, annoncé AVANT la fusion du
  code** (`prospera-recette`, branche `MNV-1115-paquets-fiscaux`, PR #32 ; fiche `stories/STORY-1115.md`, « Correctif
  du 2026-11-25 », D-1115-13 → 18 ; demande de C, STORY-326). Le paquet de recette, que les quatre groupes lancent,
  change de comportement ; aucun compose, aucun service, aucune route ne change.
  - **`npm run pile`** : quand `RECETTE_SURCOUCHES` contient `docker-compose.fiscal.yml`, la pile dépose
    `fiscal-tg-entreprise@2026.1` et `fiscal-tg-entreprise-zone-franche@2026.1` au catalogue du réel
    (`referentiel-packages`), avec les octets de `balance-service` (`RECETTE_BALANCE_SERVICE`, sinon le dépôt à
    côté), en LF. Sans le fiscal, rien ne change.
  - **Recettes qui lèvent l'essai** (`essai-mise-en-service`, `cinq-essais`) : les mêmes paquets sont déposés au
    catalogue de l'essai (`referentiel-packages-essai`).
  - **Commande neuve** : `npm run paquets-fiscaux -- reel|essai` dépose les paquets sur une pile levée à la main (un
    gate de groupe). Elle sort en `1` si la pile en porte d'autres octets.
  - **Refus neuf** : un `409` sur d'autres octets (une pile dont les volumes ont survécu à un changement du paquet) est
    `PERIME`, et la pile ou la recette s'arrête avec la consigne `down -v`. Avant, `zone-franche` l'acceptait en silence.
  - **Pour C et D** : un gate qui lève le fiscal par `docker compose` sans le paquet de recette doit jouer
    `npm run paquets-fiscaux -- reel` après l'amorçage, sinon le fiscal n'a aucun pointeur. **Pour A** : rien.

- **2026-11-25, correctif de STORY-917 — le CORS du BFF `admin-panel`, annoncé AVANT la fusion du code**
  (`prospera-admin-panel-service`, branche `MNV-917-cors`, PR #44 ; fiche `stories/STORY-917.md`, « Correctif du
  2026-11-25 », D-917-4 → 8 ; demande de A, AP-55). Le CORS fait partie du contrat que la console consomme. **Ajouts
  seuls** : aucune route, aucun champ, aucun schéma OpenAPI ne change ; l'allowlist d'origines (`CORS_ALLOWED_ORIGINS`),
  la liste vide ⇒ CORS non activé, `credentials: false` et les méthodes ne bougent pas.
  - **`Access-Control-Allow-Headers`** : `Authorization,Content-Type,If-Match` ⇒
    **`Authorization,Content-Type,If-Match,Idempotency-Key,X-Request-Id`**. `Idempotency-Key` : le lancement d'une
    installation (`POST /api/v1/admin/orgs/{orgId}/installations`), relayé tel quel au catalogue (une clé déjà vue
    rejoue le même plan, `200` ; une clé réemployée pour une autre demande : `409 CLE_IDEMPOTENCE_REUTILISEE`).
    `X-Request-Id` : facultatif, il nomme la requête dans les journaux du BFF (sinon le BFF en tire un) ; il n'est pas
    relayé aux amont.
  - **`Access-Control-Expose-Headers: Retry-After`** (neuf) : posé par le garde de débit du BFF sur son propre `429`
    (secondes) ; la console peut le lire par `response.headers.get('Retry-After')`. Les `X-RateLimit-*` restent
    illisibles du navigateur (D-917-6). Un `429` d'un amont (le quota d'auth sur les relances) n'en porte toujours pas.
  - **Pour A** : `Idempotency-Key` peut partir du navigateur (`installation-client.ts` le retire aujourd'hui, à cause
    de ce refus) ; rien à régénérer (aucune OpenAPI ne change). **Pour C et D** : rien.

- **2026-11-25, correctif de STORY-1073 — `formeJuridique` publiée sur les dossiers CLIENTS aussi, annoncé AVANT la
  fusion du code** (`prospera-dossier-service`, branche `MNV-1073-clients`, PR #59 ; fiche `stories/STORY-1073.md`,
  « Correctif du 2026-11-25 », D-1073-13 → 17 ; demande de D, STORY-1077). **Ajout seul** : aucun champ, aucune route,
  aucun topic n'est renommé ni retiré.
  - **`DossierEtatV1`** (`dossier.created`, `dossier.updated` ; `schemaVersion` **1 inchangé** ; aucun schéma de
    registre) : **`formeJuridique`** (`SA`, `SARL`, `SAS`, `SUARL`, `EI`, `AUTRE`, telle qu'elle est stockée, `AUTRE`
    compris) est désormais **présente sur tout dossier**, client compris — elle n'était publiée que sur le dossier
    propre (`estLeCabinet: true`, D-1073-2). Clé absente, jamais `null` ni vide, si le dossier n'en porte pas (la base
    l'exige : en pratique toujours présente). **Les huit autres champs de la fiche légale** (`sigle`, `nifSociete`,
    `rccm`, `numeroCnss`, `capitalSocial`, `adresse`, `telephone`, `email`) **restent sur le seul dossier propre**.
  - **Mêmes charges servies par HTTP** : les réponses du moteur de démonstration (`PUT
    /api/v1/instance/dossier/{organisationId}/dossiers-de-demonstration/{dossierRef}` et `…/exercices`, STORY-1082)
    portent `etatPublie` et gagnent donc la clé (D-1073-17). Aucune route du cabinet ni de la console ne change.
  - **Rejeu** : `npm run republier:dossiers` (STORY-696) republie la forme des dossiers clients existants, à leur version
    courante ; à jouer une fois sur un environnement durable après le déploiement (aucune pile semée sur ce poste,
    D-1073-15).
  - **Pour D (bilan)** : rien à changer ; un dossier client rend `formeJuridique.statut: CONNUE` dès son prochain
    `dossier.*` (ou la republication). **Pour C (balance, comptabilité, fiscal, document)** et les autres consommateurs
    de `dossier.*` (ventes, microfinance) : rien à faire, ils lisent nommément ; `facturation` ignore toujours un dossier
    client. **Pour A** : rien à régénérer (aucune OpenAPI du BFF ni du cabinet ne change).

- **2026-11-25, troisième suite de STORY-979 — les manifestes `facturation` 1.2.0, `paiement` 1.1.0 et `balance`
  1.1.0 publiés au catalogue, annoncés AVANT la fusion du code** (`prospera-platform-catalog-service`, branche
  `MNV-979-manifestes-facturation-paiement`, PR #75 ; fiche `stories/STORY-979.md`, « Suite du 2026-11-25 »,
  D-979-23 → 28). Aucune route, aucun champ, aucun topic du catalogue ne change de forme ; aucun droit ne change.
  - **`copies.json`** recopié depuis `prospera-stories@bd9340e` (sha256 de `manifestes/facturation.manifest.ts` :
    `b7b9e0c8…1bd933`, celle que D nomme ; de `paiement.manifest.ts` : `11685333…58ab2f` ; de `balance.manifest.ts` :
    `097fa17e…cd6b0f`) ; seuls trois manifestes changent :
    - **`facturation` 1.1.0 → 1.2.0** : consomme `paiement.compte.changed@1`, `dossier.created`, `dossier.updated`.
      Ses huit `droits`, ses routes inchangés.
    - **`paiement` 1.0.0 → 1.1.0** : publie `paiement.compte.changed@1`. Ses droits, ses routes inchangés.
    - **`balance` 1.0.0 → 1.1.0** (← C, STORY-1117) : `GET /api/v1/dossiers/{dossierId}/balances/reference` et
      `…/balances/resumes`. La **1.2.0** de `main` (STORY-1020, code non fusionné) n'est pas copiée : la garde contre
      `main` reste rouge sur `balance` seul jusqu'à sa recopie (D-979-24).
  - **Auth inchangé.** **Pour D et C** : un catalogue neuf sème ces versions ; un catalogue déjà semé les reçoit à son
    prochain démarrage (D-979-13). **Pour A** : rien à régénérer.

- **2026-11-24 au soir, seconde suite de STORY-979 — les manifestes `ged` 1.3.0 et `comptabilite` 0.5.0 publiés au
  catalogue, annoncés AVANT la fusion du code** (`prospera-platform-catalog-service`, branche
  `MNV-979-manifestes-ged-comptabilite`, PR #74 ; fiche `stories/STORY-979.md`, « Suite du 2026-11-24 (soir) »,
  D-979-17 → 22). Aucune route, aucun champ, aucun topic du catalogue ne change de forme ; aucun droit ne change.
  - **`copies.json`** recopié depuis `prospera-stories@f703671` (sha256 de `manifestes/ged.manifest.ts` :
    `d40d604d…2f0626` ; de `manifestes/comptabilite.manifest.ts`, identique à `a525d76` : `b129d891…63538c`) ; seuls
    deux manifestes changent :
    - **`ged` 1.1.0 → 1.3.0** (semée à côté de la 1.1.0 sur une base déjà semée ; la 1.2.0 n'est jamais semée) :
      consomme `comptabilite.facture.inscrite` ; quatorze routes de lecture du cabinet de plus (réceptions et leur
      bordereau, boîtes et leur étiquette, sorties, récolements, restitutions et leur bordereau, recherche, suggestion,
      mémoire de classement d'un fonds et du cabinet). Ses vingt `droits` inchangés.
    - **`comptabilite` 0.4.0 → 0.5.0** : publie `comptabilite.facture.inscrite` (sans suffixe, comme le code des deux
      services). Ses neuf `droits`, ses routes inchangés.
  - **Auth inchangé** : les neuf `comptabilite:*` et les sept `ged:*` du cabinet y sont déjà ; les treize `ged:*` de
    l'assurance (depuis la 1.0.0) n'y sont pas et n'y entrent pas ici (D-979-19, « → C »).
  - **Pour C** : un catalogue neuf sème `ged` 1.3.0 et `comptabilite` 0.5.0 ; un catalogue déjà semé les reçoit à son
    prochain démarrage. **Pour A** : rien à régénérer (aucune forme du BFF ni du catalogue ne change).
  - **Fusionné le 24/11** : catalogue #74 (`1aa17ae` sur `dev`), sans écart au contrat annoncé.

- **2026-11-24, suite de STORY-1112 — le premier membre d'un essai, annoncé AVANT la fusion** (`prospera-auth-service`,
  `prospera-platform-catalog-service`, `prospera-admin-panel-service`, `prospera-recette`, branches
  `MNV-1112-premier-membre` ; fiche `stories/STORY-1112.md`, « Suite du 2026-11-24 », D-1112-10 → 18). **Ajouts et une
  ouverture bornée** : aucune route, aucun champ, aucun topic existant ne change de nom ni de type.
  - **auth** — `PUT /api/v1/interne/organisations/{id}/invitations` (identité du moteur) : dans l'espace d'**essai**,
    la demande du **premier administrateur** (un seul membre, `role: TENANT_ADMIN`, aucun autre administrateur actif dans
    l'organisation) est servie (201, ou 200 rejouée : `EXISTANT`) ; tout le reste y reste 403 `ESPACE_D_ESSAI_REFUSE`
    (avant la lecture du corps, sauf l'organisation déjà pourvue, refusée après lecture sans rien écrire). Le réel ne
    change pas. Son e-mail part par la notification de l'espace d'essai. Résumé et description OpenAPI de la route
    complétés.
  - **catalogue** — `contrat/essai-prospect.openapi.json` **1.1.0 → 1.2.0** (ajouts facultatifs) :
    `OrdreDOuverture.identiteAdministrateur { prenom, nom, roleMetier? }` ; `EssaiProspect.invitationAdministrateur {
    userId, etat: ENVOYEE | A_REPRENDRE | INTERCEPTEE | REFUSEE, le?, code?, motif?, interceptionId? }`. À l'ouverture
    (et à l'ordre rejoué tant que l'état n'est pas `ENVOYEE`), l'administrateur est invité chez l'auth de l'essai sous
    un identifiant tiré de l'organisation, **après la liste blanche de l'essai** (hors liste : `INTERCEPTEE`, rien ne
    part). Le journal des interceptions peut porter `module: essai`, `demandeePar: service:moteur`.
  - **BFF (OpenAPI : A génère ses types)** — `POST /api/v1/admin/essais` : `identiteAdministrateur` facultatif
    (`EssaiIdentiteAdministrateurDto`) ; `EssaiDto.invitationAdministrateur` facultatif
    (`EssaiInvitationAdministrateurDto`, énumération `EtatDInvitationDeLAdministrateurDEssai`), rendu par toutes les
    routes qui rendent un essai. Aucune route neuve.
  - **recette (profil, lu par qui lance la pile)** — `auth-essai` reçoit `NOTIFICATION_BASE_URL`
    (`http://host.docker.internal:${RECETTE_SORTIE_ESSAI_PORT:-18026}`), `NOTIFICATION_JETON_SERVICE` et `extra_hosts:
    host-gateway` : la sortie de messages de l'essai, tenue par la recette (`src/sortie-de-l-essai.ts`). **Le port 18026
    doit être libre** sur le poste qui joue `essai-mise-en-service`. Garde neuve `src/recettes-sans-base.spec.ts`.
  - **→ A (AP-57, lot 7)** : nommer l'administrateur du prospect à l'ouverture (prénom, nom, rôle métier) et montrer
    l'issue de son invitation (`INTERCEPTEE` ⇒ mettre son adresse ou son domaine en liste blanche, puis rejouer
    l'ouverture) ; écrit à la fin de la suite (« Réponses »).
  - **Fusionné le 24/11** : auth #50 (`d69e34c`), catalogue #73 (`0894425`), admin-panel #43 (`911c450`), recette #30
    (`c99257a`), **sans écart au contrat annoncé**.

- **2026-11-24, STORY-1115 (lot 6, n° 6) — le second espace dans le profil de recette, annoncé AVANT la fusion**
  (`prospera-recette`, branche `MNV-1115` ; fiche `stories/STORY-1115.md`, D-1115-1 → 11). Aucun service, aucune
  route, aucun topic ne change. Ce qui change pour qui **lance** la pile de recette :
  - `docker-compose.recette.yml` : quatre services **neufs, levés à la demande** (`profiles: ['recette']`, comme la
    comptabilité) : `kafka-essai`, `redis-essai` (sans port publié, sans volume), `auth-essai`
    (`127.0.0.1:3021`, base `auth_essai`, `INSTANCE_ESPACE=ESSAI`) et `catalogue-essai` (`127.0.0.1:3023`, base
    `catalog_essai`). La pile de base reste à cinq services.
  - `auth-service` : `JWT_SIGNING_KEY_PEM` et `JWT_SIGNING_KID`, interpolées de `RECETTE_CLE_COMMUNE_PEM` et
    `RECETTE_CLE_COMMUNE_KID`, **vides par défaut** (auth tire alors sa clé, comme aujourd'hui). Le paquet de
    recette les tire une fois dans `prospera-recette/.recette/` (non versionné) : l'identité de l'opérateur commune
    aux deux espaces (D-1113-2, choix par défaut gardé). ⚠️ Sur des volumes conservés, auth garde la clé de son
    premier démarrage.
  - `admin-panel` (BFF) : `CATALOG_ESSAI_SERVICE_URL` et `AUTH_ESSAI_SERVICE_URL` vers l'essai de la pile : les
    routes d'essai du BFF (`/admin/essais`, `/admin/sorties-essai`, la lecture des membres de l'essai) vont à
    `catalogue-essai` et `auth-essai` ; les autres ne changent pas.
  - Recette neuve `essai-mise-en-service` (dans `npm run recette`, sautée en `RECETTE_ESPACE=ESSAI`).
  - **Fusionné le 24/11** : recette #28 (`af13aac` sur `dev`), **sans écart au contrat annoncé** ; puis #29
    (`b38b268`) : le transport de la recette envoie `connection: close` (D-1115-12, rien de visible pour qui lance
    la pile, sinon des recettes qui ne meurent plus en `ECONNRESET`).

- **2026-11-24, STORY-1103 (lot 6, n° 5) — renvoyer un dossier KYC pour correction, annoncé AVANT le code (AC-1)**
  (`prospera-kyc-service` et `prospera-admin-panel-service`, branches `MNV-1103` ; fiche `stories/STORY-1103.md`,
  D-1103-1 → 10). **Ajouts seuls** : aucune route, aucun champ, aucun topic existant ne change de nom ni de type ; le
  rejet global ne change pas (`reason` obligatoire, 1 000 au plus).
  - **kyc** : corps **facultatif** `{ motif? }` (500 au plus, rogné, vide ⇒ absent) sur `POST
    /admin/kyc/:orgId/documents/:documentId/reject` ; **`POST /admin/kyc/:orgId/request-correction`** (`kyc:reject`,
    `If-Match` obligatoire, corps facultatif `{ message? }`, 1 000 au plus) → `AdminKycReviewItemDto` ; refus 404, 428
    `PRECONDITION_REQUISE`, 409 `KYC_DECISION_CONFLIT` (`details`), **409 `RENVOI_SANS_PIECE_A_CORRIGER`**, 400.
    Champs neufs facultatifs : `motifRenvoi` (pièce, cabinet et console), `correctionDemandeeLe` (détail admin et
    `GET /kyc/status`), chronologie : type **`RENVOI_CORRECTION`**, `message?`, `texte?`, `piecesRenvoyees?`.
  - **Machine à états** : arc neuf **`UNDER_REVIEW → PENDING_DOCUMENTS`**, publié sur **`kyc.status.changed`**
    (`reviewedBy` présent). Les consommateurs relus n'ouvrent leur garde que sur `APPROVED` : aucun ne change. Le
    dossier ne repasse en revue que lorsque toutes les pièces renvoyées sont remplacées (journal `RESOUMISSION`).
  - **Topic neuf `kyc.correction.requested` v1** (clé `orgId`, outbox, une fois par renvoi, même transaction) :
    `schemaVersion`, `eventId`, `occurredAt`, `orgId`, `demandeLe`, `demandePar`, `message?`, `pieces[]` (≥ 1 ;
    `documentId`, `type` `RCCM` | `CFE`, `libelle`, `version`, `motifRenvoi?`), `texte`. Modèle fermé ; schéma au
    dépôt (`contrat/schemas/`), sujet `kyc.correction.requested-value`, BACKWARD. Consommateur : demandé à D
    (« Demandes »).
  - **BFF, OpenAPI** (A génère ses types depuis lui) : corps facultatif `RejeterPieceKycRequestDto { motif? }` sur
    `POST /api/v1/admin/orgs/{orgId}/kyc/documents/{documentId}/reject` ; **`POST
    /api/v1/admin/orgs/{orgId}/kyc/request-correction`** (`kyc:reject`, `If-Match` relayé,
    `DemanderCorrectionKycRequestDto { message? }`) → `KycDecisionResultDto` ; refus par leur code (409
    `RENVOI_SANS_PIECE_A_CORRIGER`, 409 `KYC_DECISION_CONFLIT` avec `details`, 428, 400, 403, 404, 503). Détail du
    dossier : `KycDocumentDto` gagne `reviewStatus`, `reviewedAt?` (servis depuis STORY-128, jamais publiés) et
    `motifRenvoi?` ; `KycDetailDto` gagne `correctionDemandeeLe?` ; `KycEvenementDossierDto` gagne le type
    `RENVOI_CORRECTION`, `message?`, `texte?`, `piecesRenvoyees?` (`KycPieceRenvoyeeDto`) ; `KycDocumentReviewDto`
    gagne `motifRenvoi?`.
  - **Pour A (AP-62)** : types à régénérer depuis l'OpenAPI du BFF ; l'aperçu « Ce que lira le cabinet » est le
    `texte` que kyc compose (D-1103-5) ; un dossier renvoyé sort de la file `UNDER_REVIEW`.
  - **Fusionné le 24/11** : kyc #29 (`9cef9cb` sur `dev`), BFF #42 (`c451b17`), **sans écart au contrat annoncé**.
    Deux précisions de comportement : le refus `RENVOI_SANS_PIECE_A_CORRIGER` est rendu **avant toute écriture** ; un
    dossier déjà sorti de revue **et** sans pièce rejetée reçoit le refus commun (409 `KYC_DECISION_CONFLIT`, qui
    nomme la décision gagnante), pas `RENVOI_SANS_PIECE_A_CORRIGER`. Schémas neufs au document du BFF :
    `KycPieceRenvoyeeDto`, `RejeterPieceKycRequestDto`, `DemanderCorrectionKycRequestDto`.

- **2026-11-24, correctifs de STORY-483 et de STORY-065 (lot 6, tickets de A avant la démo du 15/01) — annoncés
  AVANT la fusion du code** — **fusionnés** : bilan #184 (`d98b7c4`) et #185 (`7b53ff5`) ; document OpenAPI 579 →
  581 schémas (deux ajoutés, aucun retiré), 98 chemins identiques, aucun champ requis ajouté (`prospera-bilan-service`, branches `MNV-483-remboursements` et `MNV-065-rouverte` ;
  tickets `TICKET-BACKEND-projection-remboursements-non-plafonnes.md` et `TICKET-BACKEND-liasse-rouverte-version-null.md` ;
  fiches `stories/STORY-483.md` et `stories/STORY-065.md`, « Correctif du 2026-11-24 »). **Ajouts facultatifs
  seulement** : aucune route, aucun champ existant ne change de nom ni de type, aucun appelant actuel n'est cassé.
  - **Projection (correctif de STORY-483)** : un remboursement saisi au-delà de l'**encours restant** (dette de la
    base + emprunts nouveaux − déjà remboursé) est **ramené à l'encours** ; la dette financière projetée ne devient
    plus négative par cette porte. Aucun plafond quand l'encours n'est pas connu (dette de la base non ancrée,
    ventilation indéterminée) ni sur le chemin du dossier de financement (les échéanciers de STORY-1084 font foi).
    - `GET …/bilan/hypotheses/{id}/projection` et `…/projection-mensuelle` : champ neuf **`avertissements`**
      (facultatif au contrat, toujours servi, vide quand rien n'est à dire) → schéma neuf
      **`AvertissementProjectionDto`** `{ code, message, rang, libelle, exercice, remboursementSaisi,
      encoursAvantRemboursement, remboursementRetenu, excedentNonRembourse }`, énumération nommée neuve
      **`CodeAvertissementProjection`** = `REMBOURSEMENT_PLAFONNE`. Le mensuel republie ceux de son exercice, et sa
      ligne `remboursements` répartit le remboursement **retenu** (l'articulation reste nulle).
    - Comparaison (`…/hypotheses/comparaison`) : **`CodeAvertissementComparaison` gagne `REMBOURSEMENTS_PLAFONNES`**
      (énuméré déclaré ouvert, D-476-5), `hypothesesIds` = les scénarios écrêtés.
    - **`modeleVersion` 1.13.0 → 1.14.0** (doctrine du modèle : la valeur produite change, le tampon aussi). Seuls
      les jeux qui remboursaient au-delà de l'encours changent de montants (trésorerie, financement net cumulé,
      dette, ratios) ; tous les autres rendent les chiffres de 1.13.0 au franc.
    - Export du prévisionnel : une métadonnée neuve « Remboursements » (« Tels que saisis », ou les écrêtements).
  - **Liasse (correctif de STORY-065)** : sur un jeu **rouvert**, `version` rend la **dernière version figée** (celle
    que `POST …/rouvrir` rend déjà), comme le DTO le documente depuis STORY-065 (« null si jamais validé »).
    - `GET …/bilan/etats/{id}`, `POST …/{id}/recalculer`, `PUT …/{id}/complements` : `version` passe de `null` à la
      dernière version figée sur un brouillon rouvert ; inchangé ailleurs (`origine` dit toujours d'où sort la liasse).
    - `GET …/bilan/etats` (liste) : champ neuf **`version`** (facultatif, nullable, même sens) dans
      `JeuEtatsSommaireDto`, lu en une agrégation.
    - **Inchangés en sens** : `source.version` de l'analyse et `vue.version` de la consultation restent la version
      **servie** (`null` pour un brouillon, même rouvert).
  - **→ A** : régénérer `bilan.ts` après la fusion ; l'écran de FE-034 peut retirer son contournement (« Demandes »).

- **2026-11-24, STORY-1114 (lot 6, n° 4) — le métier des organisations relayé à la console (AP-59), annoncé AVANT la
  fusion du code** (`prospera-admin-panel-service`, branche `MNV-1114` ; fiche `stories/STORY-1114.md`, D-1114-1 → 9).
  **Ajouts seuls** : aucune route, aucun champ, aucun code existant ne change de forme ; auth ne change pas (il sert
  déjà tout, STORY-171).
  - **BFF, OpenAPI** (A génère ses types depuis lui) : `vertical` (facultatif, code du service : `cabinet`,
    `distributeur`, `imf-sfd`, `assurance-cima`, `plateforme`…) dans `AdminOrgListItemDto` (`GET /api/v1/admin/orgs`)
    et dans `OrganizationDetailDto` (`identity` de `GET /api/v1/admin/orgs/{orgId}`, où il arrivait déjà sans être
    publié) ; paramètre facultatif **`vertical`** de `GET /api/v1/admin/orgs` (appliqué en base par auth, avec les
    autres filtres) ; **`GET /api/v1/admin/verticaux`** (`org:read`) → `VerticauxDto { verticaux: VerticalDto[] }`,
    `VerticalDto` = `code`, `libelle`, `statut` (`actif` | `a_venir`), `inscriptionOuverte`, `description?` ;
    **`PATCH /api/v1/admin/orgs/{orgId}/vertical`** (`entitlement:grant`, corps `ChangerDeMetierRequestDto { vertical,
    reason? }`) → `OrganizationDetailDto` (l'identité, métier changé). Le chemin est celui des actions d'une
    organisation au BFF (`admin/orgs/{orgId}/…`), pas `admin/organizations` d'auth (D-1114-3).
  - **Refus par leur code** (liste fermée, D-1114-6) : 400 `VERTICAL_INCONNU`, `VERTICAL_REQUIS` (liste filtrée et
    changement ; sur la liste, au lieu du 503 d'aujourd'hui) ; 409 `VERTICAL_ROLES_INCOMPATIBLES` avec
    **`details.roles`** (les rôles de tenant en cause). 403, 404 (sans code) et 503 comme toujours.
  - **Pour A (AP-59, lot 7)** : types à régénérer depuis l'OpenAPI du BFF ; les mots courts restent une table de
    l'écran indexée par `code` ; `statut` est en minuscules (`actif`, `a_venir`), pas `ACTIF` comme dans la maquette.
  - **Fusionné le 24/11** : BFF #41 (`3a5f5ef` sur `dev`), sans écart au contrat annoncé.

- **2026-11-24, STORY-1113 (lot 6, n° 3) — la mise en service relayée à la console, annoncée AVANT la fusion du
  code** (`prospera-platform-catalog-service` et `prospera-admin-panel-service`, branches `MNV-1113` ; fiche
  `stories/STORY-1113.md`, D-1113-1 → 9). **Ajouts seuls** : aucune route, aucun champ, aucun code existant ne change
  de forme.
  - **Catalogue, contrat `contrat/mise-en-service.openapi.json` 1.1.0 → 1.2.0** : `POST
    /api/v1/sorties-essai/liste-blanche/verification` (`org:read`, corps `Destination`) : la décision de la liste
    blanche de l'espace pour une destination, **sans journal** ; toujours 200, `{ autorisee: true, motif: REEL |
    LISTE_BLANCHE }` ou `{ autorisee: false, code: ECRITURE_REELLE_DEPUIS_ESSAI }` (D-1113-6).
  - **BFF, OpenAPI** (A génère ses types depuis lui) : `GET /api/v1/admin/naissances/{orgId}` (`org:read`, la
    naissance de chaque espace, `NaissancesDto`) et `POST /api/v1/admin/naissances` (`entitlement:grant`, naissance au
    réel, identité reprise de l'essai si l'ordre n'en donne pas ; 201 / 200 ; 422 `PROSPECT_SANS_NAISSANCE_D_ESSAI`) ;
    `GET /api/v1/admin/mises-en-service/{orgId}` (les bilans), `GET …/{orgId}/invites` (les membres de l'essai qui
    partiront), `POST …/{orgId}` (`{ modules, reprendreLesMembres? }`, 201 / 200 ; 422 `TROP_DE_MEMBRES_A_INVITER`) ;
    `GET`/`POST /api/v1/admin/sorties-essai/liste-blanche`, `DELETE …/liste-blanche/{id}` (204), `POST
    …/liste-blanche/verification`, `GET /api/v1/admin/sorties-essai/{orgId}/interceptions`. Schémas : `NaissanceDto`,
    `NaissancesDto`, `NaissanceEtapeDto`, `NaitreAuReelRequestDto`, `MiseEnServiceDto`, `MisesEnServiceDto`,
    `MiseEnServiceAttenduDto`, `MiseEnServiceInvitationsDto`, `MiseEnServiceInvitesDto`, `MiseEnServiceInviteDto`,
    `MettreEnServiceRequestDto`, `SortieDEssaiDto`, `SortiesDEssaiDto`, `AjouterSortieDEssaiRequestDto`,
    `DestinationDEssaiRequestDto`, `VerificationDeSortieDto`, `InterceptionDEssaiDto`, `InterceptionsDEssaiDto`.
    Refus par leur code (liste fermée, D-1113-7), avec `modules` (codes en cause) et `champs` quand l'amont les donne.
  - **BFF, déploiement** : deux variables **facultatives**, `CATALOG_ESSAI_SERVICE_URL` et `AUTH_ESSAI_SERVICE_URL`
    (défaut : celles du réel, `CATALOG_SERVICE_URL`, `AUTH_SERVICE_URL`). Posées, les routes `/admin/essais` (1112) et
    `/admin/sorties-essai` vont à l'essai, la mise en service et la naissance au réel au réel. Condition : le jeton de
    l'opérateur est accepté par les services des deux espaces (D-1113-2).
  - **Pour A (AP-56)** : types à régénérer depuis l'OpenAPI du BFF quand l'écran viendra (maquette d'abord).
  - **Amendement du 24/11, avant la fusion (D-1113-10, trouvé par la preuve sur pile)** : les précisions d'un refus
    relayé vont dans **`details`** (`details.modules`, `details.champs`), pas à côté du code : l'enveloppe d'erreur du
    BFF (`AllExceptionsFilter`) ne garde que `code` et `details`. **Même correction pour le relais du moteur
    d'installation** (917, 1080 : `POST /admin/orgs/{orgId}/installations`, `…/reprendre`, l'offre) : `modules`,
    `refus` et `planId` d'un refus passent désormais dans `details` — avant, ils étaient retirés sans bruit et
    n'atteignaient jamais la console, qui les lit déjà là (`frontend-admin-panel`, `grant-errors.ts`, `details.refus`,
    `details.modules`). Le `code` et le statut ne changent pas.
  - **Fusionné le 24/11** : catalogue #72 (`45971cf` sur `dev`), BFF #40 (`25aed19`, `dcd76df`), sans écart au contrat
    annoncé et amendé.

- **2026-11-24, suite de STORY-979 (lot 6) — `facturation:avoir:valider` au catalogue de tenant d'auth, hors du
  jeton, et le manifeste `facturation` 1.1.0 au catalogue, annoncés AVANT la fusion du code**
  (`prospera-auth-service` et `prospera-platform-catalog-service`, branches `MNV-979-avoir` ; fiche
  `stories/STORY-979.md`, « Suite du 2026-11-24 », D-979-10 → 16). Tout est AJOUT : aucune route, aucun champ, aucun
  topic ne change de forme.
  - **Catalogue de tenant** (`DROITS_HORS_JETON`) : `facturation:avoir:valider` (« Valider un avoir au-delà du
    seuil »), à la fin de la section `facturation`, après `facturation:parametres:modifier` (l'ordre des `droits` du
    manifeste 1.1.0). 165 codes en tout (24 du jeton, 141 hors du jeton). **Jamais dans `perms[]`** : la borne du jeton
    ne bouge pas (17 + 24 = 41 ≤ 44). Servi par `GET /api/v1/moi/droits`, dans `droitsHorsJeton` (`moi-droits` 1.1.0,
    inchangé).
  - **Attribution par défaut** : au **`DIST_DAF` seul** (`AJOUTS_A_L_ANNEXE_B`, D-1066-9) ; il détient déjà
    `facturation:avoir:emettre`. Ni le comptable, ni le DG, ni l'administrateur (une surcharge de l'organisation peut
    le leur donner).
  - **Pas d'avance de `dv`** à la livraison (D-949-3 : 60 s de cache au plus) ; `identity.droits.changed@1` inchangé.
  - **Catalogue** : `copies.json` recopié depuis `prospera-stories@24049e4` (sha256 de
    `manifestes/facturation.manifest.ts` : `80933b61…f273458`, vérifié) ; seul `facturation` change : version
    1.0.0 → **1.1.0** (semée à côté de la 1.0.0) et `droits[7]` = `facturation:avoir:valider`. Les huit `droits` de la
    1.1.0 sont, à l'octet et dans l'ordre, la section `facturation` du catalogue d'auth.
  - **Pour D** : un avoir au-delà du seuil passe pour un `DIST_DAF` dès le déploiement d'auth (cache de 60 s compris) ;
    il refuse toujours `VALIDATION_DU_DAF_REQUISE` aux autres. **Pour A** : un droit de plus dans le catalogue de
    composition d'un rôle (console) ; aucun type à régénérer.
  - **Fusionné le 24/11** : auth #49 (`b49d8ab` sur `dev`), catalogue #71 (`de988b1`), sans écart au contrat annoncé.

- **2026-11-24, STORY-1112 (lot 6, n° 2) — les essais d'un prospect relayés à la console, annoncés AVANT la fusion du
  code** (`prospera-platform-catalog-service` et `prospera-admin-panel-service`, branches `MNV-1112` ; fiche
  `stories/STORY-1112.md`). **Ajouts seuls** : aucune route, aucun champ, aucun code existant ne change.
  - **Catalogue, contrat `contrat/essai-prospect.openapi.json` 1.0.0 → 1.1.0** (deux lectures, `org:read`, aucune
    vérification d'espace ; même solution que D-1080-14) :
    - `GET /api/v1/essais?statut=OUVERT|SIGNE|EFFACE` → `{ essais: [...], tronquee }` : chaque essai à la forme de
      `GET /essais/{organisationId}` (`EssaiProspect`), plus **`prospect { nom, vertical, pays? }`** lu dans sa
      naissance de l'espace d'essai ; par `finLe` croissante, 200 au plus (`tronquee: true` au-delà) ;
    - `GET /api/v1/jeux-demonstration` → `{ jeux: [{ code, version, verticale, titre, parts: [{ module,
      enregistrements }] }] }` : les jeux chargés par le registre (`JEUX_DEMONSTRATION_DIR`), triés par code puis
      version.
  - **BFF, OpenAPI (A génère ses types de la console depuis lui)** — huit routes neuves sous **`/api/v1/admin/essais`**
    (lire : `org:read` ; écrire : `entitlement:grant`) :
    - `GET /admin/essais?statut=` → `EssaisDto { essais: EssaiDto[], tronquee }` ;
    - **`POST /admin/essais`** (`OuvrirEssaiRequestDto` : `organisationId` 24 hexadécimaux choisi une fois par la
      console, `nom`, `vertical`, `pays?`, `administrateur`, `commercial`, `langue?`, `avecJeu?` vrai par défaut) :
      le jeu du métier choisi par le BFF (D-1112-4), `POST /naissances` puis `POST /essais` ; 201 ouvert par cet ordre,
      200 rejoué → `EssaiDto` ;
    - `GET /admin/essais/{orgId}` → `EssaiDto` ; `POST …/prolongation` (`ProlongerEssaiRequestDto { jours? }` de 1 à
      30) → `EssaiDto` ; `POST …/signature` → `EssaiDto` ; `POST …/jeu-demonstration` → `EssaiDto` ;
      `POST …/effacement` et `GET …/effacement` → `EffacementDto` (`planId`, `organisationId`, `espace`, `motif`,
      `statut`, `demandeLe`, `declenchement` `AUTOMATIQUE`|`REPRISE`|`OPERATEUR` (sans l'identifiant de
      l'opérateur), `proprietaires[{ module, statut, effaceLe?, enregistrements?, raison?, tentatives }]`, `effaceLe?`,
      `derniereSauvegardeExpireLe?`, `enAttente?`, `certificat?{ jws, kid, numero, certificatDeCle? }`). Le `detail`
      libre du catalogue (une part, un propriétaire) ne traverse pas.
    - `EssaiDto` : `organisationId`, `statut` (`OUVERT`, `SIGNE`, `EFFACE`), `debutLe`, `finLe`, `effacementLe`,
      `prolongations`, `prolongeLe?`, `signeLe?`, `effaceLe?`, `langue`, `destinataires[{ role, email }]`,
      `avisEnvoyes[{ fin, echeanceLe, role }]` (la clé interne du catalogue décomposée), `jeu?{ code, version,
      parts[{ module, statut, enregistrements?, raison?, importeLe? }] }`, `prospect?{ nom, vertical, pays? }`.
    - **Refus traversant par leur code** (liste fermée, message du BFF) : 404 `ESSAI_INCONNU`,
      `ORGANISATION_INCONNUE`, `EFFACEMENT_INCONNU` ; 409 `ESSAI_DIVERGENT`, `NAISSANCE_EN_COURS`,
      `ESSAI_HORS_ESPACE_D_ESSAI`, `ESSAI_DEJA_PROLONGE`, `ESSAI_TERMINE`, `ESSAI_SIGNE`,
      `DELAI_DE_SIGNATURE_ECOULE`, `ESSAI_SANS_JEU`, `ESSAI_EFFACE`, `EFFACEMENT_PREMATURE`, `NAISSANCE_DIVERGENTE` ;
      422 `PROLONGATION_AU_DELA_DE_60_JOURS`, `JEU_DEMONSTRATION_INCONNU`, `NAISSANCE_REFUSEE`, et **le code neuf du
      BFF `JEU_DEMONSTRATION_ABSENT`** (aucun jeu chargé pour ce métier, rien n'est écrit) ; 503
      `HORLOGE_INDISPONIBLE`, `AUTH_INJOIGNABLE`. Tout autre échec : la traduction générique (503 si l'amont ne
      répond pas).
    - **Déploiement** : variable facultative `UPSTREAM_ESSAI_TIMEOUT_MS` (30 000 par défaut), le délai des écritures
      d'essai (l'ouverture importe le jeu, l'effacement appelle chaque module). Le BFF parle au catalogue de SON
      espace (`CATALOG_SERVICE_URL`) : face au réel, `ESSAI_HORS_ESPACE_D_ESSAI` (D-1112-6).
  - **Pour A (AP-57, lot 7)** : régénérer les types de la console depuis l'OpenAPI du BFF ; la liste, la prochaine
    action et le certificat se lisent dans ces DTO ; la table des refus de la maquette se branche sur `code`.

- **2026-11-24, correctif de STORY-1084 (lot 6, ticket de A pour FE-140) — quatre noms de schéma de l'OpenAPI de
  bilan, annoncés AVANT la fusion du code** (`prospera-bilan-service`, branche `MNV-1084-schema` ; ticket
  `tickets/TICKET-BACKEND-financement-schema-valeur-indicateur.md`). **Le contrat servi ne change pas** : aucune
  route, aucun champ, aucune valeur rendue ; ce n'est pas un `@2`. Ce qui change, c'est le **document OpenAPI**
  (`GET /api/docs-json`) : Swagger range les schémas par nom de classe et ne gardait qu'une classe par nom, si bien que
  trois références publiaient la forme d'une autre classe. Le garde neuf les a trouvées toutes (voir « Pièges »).
  - **`IndicateurDetteDto.valeurs`** (`GET /dossiers/{dossierId}/financements/{financementId}/indicateurs`) →
    schéma neuf **`ValeurIndicateurDetteDto`** `{ rang, exercice, statut, valeur, motif }` (tous requis ; `exercice`,
    `valeur` et `motif` nullables). Il pointait `ValeurIndicateurDto`, la forme de l'analyse (STORY-552), qui garde
    son nom et ses champs.
  - **`ComparatifDto.exercice`** (états consolidés, STORY-548) → schéma neuf **`ExerciceCompareConsolideDto`**
    `{ exerciceId, libelle, debut?, fin? }`. Il pointait `ExerciceCompareDto`, celui de la comparaison d'exercices
    (STORY-430), qui garde son nom et ses champs.
  - **`ProjectionMensuelleResponseDto.articulation`** (projection mensuelle) → schéma neuf
    **`ArticulationMensuelleDto`** `{ ecartArticulation, articule }`. Il pointait `ControleArticulationDto`, celui des
    contrôles de cohérence (STORY-401), qui garde son nom et ses champs.
  - `VersionCompareeDto.referentiel` (comparaison de versions figées) : la classe locale `ReferentielRefDto` (mêmes
    champs `code`, `version`) est remplacée par la commune ; **le document ne change pas** (Swagger gardait déjà la
    commune).
  - Document : 576 → 579 schémas, trois ajoutés, aucun retiré ; trois schémas modifiés (la seule référence
    ci-dessus) ; les 98 chemins identiques à l'octet.
  - **Pour A** : régénérer `bilan.ts` (`npm run gen:api -- bilan`) dans le front du cabinet ; les trois noms neufs
    apparaissent, les trois références deviennent justes. Aucun code du front ne nomme ces quatre schémas hors des
    types générés (vérifié en lecture le 24/11) ; retirer `ValeurIndicateurDette` écrit à la main dans FE-140.
  - **Fusionné le 24/11** : bilan #183 (`2364abc` sur `dev`), sans écart au contrat annoncé.

- **2026-11-24, STORY-979 (lot 6) — huit droits neufs au catalogue de tenant d'auth, hors du jeton, et le rôle
  `CAB_ARCHIVISTE`, annoncés AVANT la fusion du code** (`prospera-auth-service` et
  `prospera-platform-catalog-service`, branches `MNV-979` ; fiche `stories/STORY-979.md`, D-979-1 → 9). Tout est
  AJOUT : aucune route, aucun champ, aucun topic ne change de forme.
  - **Catalogue de tenant** (`DROITS_HORS_JETON`) : `facturation:parametres:modifier` (« Modifier les paramètres de
    la facture », fin de la section `facturation`) ; section `ged` neuve : `ged:fonds:gerer`, `ged:lot:numeriser`,
    `ged:piece:indexer`, `ged:versement:verser`, `ged:physique:gerer`, `ged:piece:consulter`,
    `ged:sensible:consulter`. 164 codes en tout (24 du jeton, 140 hors du jeton). **Jamais dans `perms[]`** : la
    borne du jeton ne bouge pas (17 + 24 = 41 ≤ 44). Servis par `GET /api/v1/moi/droits`, dans `droitsHorsJeton`
    (contrat `moi-droits` 1.1.0, inchangé).
  - **Attribution par défaut** : `facturation:parametres:modifier` au **`DIST_DAF` seul** (`AJOUTS_A_L_ANNEXE_B`,
    D-1065-13) ; `ged:*` selon la matrice §2.3 du PRD des services du cabinet : `CAB_ASSOCIE` ← `ged:fonds:gerer`,
    `ged:piece:consulter`, `ged:sensible:consulter` ; `CAB_COLLABORATEUR` ← `ged:piece:consulter` ;
    **`CAB_ARCHIVISTE`** ← les sept, et aucun droit d'un autre module.
  - **Rôle neuf du socle de tenant** : `CAB_ARCHIVISTE` (« Archiviste », vertical `cabinet`, couverture `partiel`),
    réaligné au démarrage d'auth ; rôle par défaut d'aucun rôle du socle (`TENANT_ADMIN` → associé, `TENANT_USER` →
    collaborateur, inchangés) : il s'attribue (`tenantRole`) comme tout rôle du socle du métier. Visible dans les
    listes de rôles de la console et du cabinet.
  - **Pas d'avance de `dv`** à la livraison (D-949-3) ; `identity.droits.changed@1` inchangé.
  - **Catalogue** : `copies.json` recopié depuis `prospera-stories@1561370` ; seul `facturation` change (`droits[6]`,
    version 1.0.0 gardée par la source, D-979-7). **`ged` 1.1.0 n'est pas recopié** : il attend la fusion du code de C
    (D-979-8).
  - **Amendement (24/11), annoncé AVANT la fusion** : le code de C est fusionné (document-service #30) et la 1.1.0 est
    sur `main` ; le catalogue la recopie dans la même story (branche `MNV-979-ged`, depuis
    `prospera-stories@4fab396`) : `ged` passe de 1.0.0 à **1.1.0** (version neuve semée à côté de l'ancienne), cinq
    droits du cabinet de plus, `routesLectureSeule` remises sur les routes réelles. Ses sept `ged:*` du cabinet sont
    ceux qu'auth attribue (D-979-3 vérifiée). Rien d'autre ne change.
  - **Fusionné le 24/11** : auth #48 (`c0f6243` sur `dev`), catalogue #68 (`d7e67f1`) et #69 (`b75e34b`), sans écart
    au contrat annoncé.
  - **Pour D** : `PUT /api/v1/facturation/parametres` passe pour un `DIST_DAF` dès le déploiement d'auth (cache de
    60 s compris). **Pour C** : les routes du cabinet de `ged` passent pour l'associé, le collaborateur et l'archiviste
    selon la matrice. **Pour A** : un rôle de plus dans la liste des rôles d'un cabinet (console, AP-38 et suivantes) ;
    aucun type à régénérer (aucune forme ne change).

- **2026-11-24, STORY-1080 (amendement, lot 6) — la console lit l'état publié d'une organisation (AP-55), annoncé
  AVANT la fusion du code** (`prospera-platform-catalog-service` et `prospera-admin-panel-service`, branches `MNV-1080` ;
  fiche `stories/STORY-1080.md`, D-1080-14 → 17). **Le contrat figé de l'état publié (`contrat-etat-publie-v1`), sa
  route et son événement ne changent pas.** Aucun topic, aucune collection, aucun droit neuf.
  - **Catalogue — route neuve** `GET /api/v1/console/etat-publie/{organisationId}` (surface plateforme, permission
    **`org:read`**, aucune identité de service) : le calcul de `GET /etat-publie/{organisationId}`, réponse du contrat
    **sans `utilisateur`** et sans les `droits` des modules. Refus : 401, 403 (sans `org:read` ; un membre de
    l'organisation compris), 400 `ORGANISATION_ID_INVALIDE`, 404 `ORGANISATION_INCONNUE`, 503 `HORLOGE_INDISPONIBLE`.
  - **BFF — route neuve** `GET /api/v1/admin/orgs/{orgId}/etat-publie` (**`org:read`**) → 200
    `EtatPublieOrganisationDto` : `schemaEtatPublie`, `versionMatrice`, `organisationId`, `espace` (`ESSAI`|`REEL`),
    `heureDeReference { instantUtc, statut }`, `modules[] { code, libelle, etat, finLe?, effacementLe?, versionCode?,
    acquis? }` ; `etat` est l'une des neuf valeurs (énumération `EtatPublieDuModule`), un état inconnu est rendu
    `NON_INSTALLE`. Refus : 404 `ORGANISATION_INCONNUE` (code gardé), les autres traduits comme les relais du moteur
    (503 si le catalogue est injoignable ou l'heure indisponible).
  - **BFF — OpenAPI amendée, sans changement de comportement** : `LancerInstallationRequestDto.referentiels`
    (`POST /admin/orgs/{orgId}/installations`) publie sa forme, `{ [module]: { code, version }[] }`.
  - **Pour A (AP-55)** : régénérer les types depuis l'OpenAPI du BFF ; la ligne « où en est l'organisation » lit
    `GET /admin/orgs/{orgId}/etat-publie` ; les relais de l'offre, des installations et de la reprise sont inchangés.
  - **Fusionné le 24/11** : catalogue #67 (`fddfa7d` sur `dev`), BFF #38 (`7c85076`), sans écart au contrat annoncé.

- **2026-11-19, STORY-1080 — balance et bilan servent leurs vérifications d'installation ; le catalogue de la recette
  installe par le moteur, annoncé AVANT la fusion du code** (`prospera-balance-service`, `prospera-bilan-service`,
  `prospera-recette`, branches `MNV-1080` ; fiche `stories/STORY-1080.md`, D-1080-1 → 13). Ticket
  `verifications-de-balance-et-de-bilan-non-servies`. **Aucune route existante, aucun topic, aucun schéma de fait ne
  change.**
  - **Routes neuves** (chemins déjà déclarés aux manifestes), sous l'**identité de service `MOTEUR` seule**, limitée à
    l'organisation du chemin, **dans les deux espaces** : `POST /api/v1/instance/balance/{organisationId}/verifications/
    {referentiel-resolu|paquet-fiscal-disponible|balances-equilibrees}` et `POST /api/v1/instance/bilan/{organisationId}/
    verifications/{referentiel-resolu|snapshots-intacts|consommateurs-actifs}` → 200 `verification-installation@1`
    (`VERT` à 0 ; `ROUGE`, ou `ORANGE` pour le paquet fiscal ; `mesure`, `detail`, `action`). Corps ignoré,
    `Idempotency-Key` acceptée et non exigée ; rien d'écrit.
  - **Refus** : ceux des routes C13 (401 `JETON_DE_SERVICE_INVALIDE`, 403 `IDENTITE_DE_SERVICE_REQUISE`,
    `ORGANISATION_HORS_JETON`, `IDENTITE_DE_SERVICE_REFUSEE`) ; **code neuf** 404 `VERIFICATION_INCONNUE`
    (`details.verificationsServies`).
  - **Ce que mesure chaque vérification** : fiche, D-1080-2 → 7 (l'habilitation n'est pas lue : le droit n'est pas encore
    `ACTIVE` pendant le plan, D-1080-1).
  - **`prospera-recette`** (pile partagée) : le catalogue reçoit `NAISSANCE_AUTH_URL`, `MOTEUR_JETON_SERVICE` (même
    valeur qu'auth) et `INSTALLATION_SERVICES=balance=…:3007,bilan=…:3004,comptabilite=…:3420`. **Pour A, C, D** : dans
    toute recette, le `PUT` de la console sur `balance`, `bilan` ou `comptabilite` (première installation) joue
    désormais les VRAIES vérifications ; un cabinet qui aurait, AVANT d'installer `balance`, un exercice ouvert sur une
    année sans paquet fiscal (2025, 2027 au Togo) recevrait 409 `INSTALLATION_INACHEVEE` (`paquet-fiscal-disponible`
    🟠). Aucune recette d'aujourd'hui ne le fait. Les autres modules (`conseil`, `declarations`, …) restent sans
    adresse : différés par le `PUT`, refusés par `POST /installations`. `cabinet-moteur` installe par
    `POST /installations` ; le `PUT` n'y sert plus qu'à la sanction et à sa levée.
  - **Pour A (relecture, console)** : rien à changer ; les bilans d'un plan d'installation de `balance` et `bilan`
    portent désormais des voyants mesurés.
  - **Fusionné** : balance #159 (`4edb4c8`) et bilan #182 (`0f17ec4`) le 19/11 ; recette #27 (`a6da2ea`) le 24/11,
    sans écart au contrat annoncé.

- **2026-11-19, STORY-978 — le catalogue demande un jeton du moteur par organisation, annoncé AVANT la fusion du
  code** (`prospera-platform-catalog-service`, branche `MNV-978` ; fiche `stories/STORY-978.md`, D-978-1 → 11).
  **Aucune route, aucun topic, aucune collection ne change ; auth-service n'est pas touché.**
  - **Ce que voient les modules** (comptabilité, balance, bilan, Reprise, ventes, terrain, assureur fictif…) : sur leurs
    routes du moteur (`…/{organisationId}/verifications/…`, import et effacement C13), le jeton présenté est désormais
    celui de l'identité `MOTEUR` **pour l'organisation du chemin**, émis par l'auth-service de l'espace
    (`POST /api/v1/interne/jetons-de-service`, STORY-948) et renouvelé avant son terme. Rien à changer chez eux : leur
    garde (`ORGANISATION_HORS_JETON`) est enfin satisfaite pour toute organisation.
  - **Configuration du catalogue** (pour qui lève une pile, dont `prospera-recette`) :
    - **`INSTALLATION_JETON_SERVICE` est RETIRÉE** : posée (non vide), **le catalogue refuse de démarrer** (message qui
      nomme la remplaçante). Aucun compose versionné ne la pose ;
    - le moteur lit l'adresse et le secret de la naissance : **`NAISSANCE_AUTH_URL`** (`http://auth-service:3001/api/v1`)
      et **`MOTEUR_JETON_SERVICE`** (la valeur d'auth-service) ; sans eux, chaque appel du moteur à un module rend
      `JETON_DU_MOTEUR_INDISPONIBLE` (cause `NON_CONFIGURE`) au lieu d'appeler le module ;
    - variable **neuve, facultative** : `JETON_DU_MOTEUR_MARGE_S` (60 par défaut, 1 → 3 600).
  - **Raison neuve, chaîne libre (ajout)** : `JETON_DU_MOTEUR_INDISPONIBLE`, cause dans `detail` (`NON_CONFIGURE`,
    `AUTH_INJOIGNABLE`, `DELAI_DEPASSE`, `ORGANISATION_INCONNUE`, `HTTP_<n>`, `REPONSE_HORS_CONTRAT`) : dans l'étape
    `VERIFIER` d'un plan d'installation (`resultat.voyant: NON_EXECUTEE`, plan `EN_ATTENTE`, jamais différée par le
    `PUT` de la console) et dans la part non importée d'un essai (`essai-prospect.openapi.json`, description de
    `raison` ; type et version inchangés). **Pour A (console)** : un libellé à prévoir si l'écran traduit les raisons.
  - **Pour la recette (STORY-1080, B)** : le catalogue de `docker-compose.recette.yml` doit recevoir
    `NAISSANCE_AUTH_URL`, `MOTEUR_JETON_SERVICE` (même valeur qu'auth) et `INSTALLATION_SERVICES`.
  - **Fusionné le 19/11** : catalogue #63 (`f9e9e26` sur `dev`), sans écart au contrat annoncé.

- **2026-11-19, STORY-1093 — la comptabilité branchée au hub et à la recette, annoncé AVANT le code**
  (`prospera-balance-service` et `prospera-recette`, branches `MNV-1093` ; fiche `stories/STORY-1093.md`, D-1093-1 →
  10). **Aucune route, aucun topic, aucun schéma ne change.**
  - **balance-service** : le **défaut** de l'allowlist d'ingestion directe (`INGESTION_SOURCE_SYSTEMS`) nomme
    `comptabilite-service` (en plus de `ComptabiliteServiceIMF`, `ComptabiliteServiceDistributeur`,
    `microfinance-service`) : une balance d'origine `comptabilite` publiée par la comptabilité est acceptée sur toute
    pile qui ne pose pas la variable. Une variable posée remplace toujours le défaut. Le JSON Schema
    `balance.submitted.v1` n'est pas touché (D-1093-2).
  - **prospera-recette** (pile partagée par les quatre groupes) : `comptabilite-service` au profil
    (`docker-compose.recette.yml`, profil `recette`, levé à la demande, port **3420 sur la boucle locale**, base
    `comptabilite_service` dans le MongoDB `rs0` de la pile, `KAFKA_ESPACE: ${RECETTE_ESPACE:-REEL}`, `AUTH_*`,
    `AUTH_SERVICE_URL`, `DOSSIER_SERVICE_URL`, `DOCUMENT_SERVICE_URL`) ; l'IdP émet l'audience `comptabilite-service`
    (le profil reprend la liste du compose racine et l'ajoute ; `docker-compose.fiscal.yml` la reprend avec
    `fiscal-service`) ; balance-service ne reçoit plus la liste d'émetteurs du compose racine du poste
    (`INGESTION_SOURCE_SYSTEMS: !reset null`, Compose 2.24 ou plus) : il lit son défaut. Une suite neuve,
    `recette/comptabilite.recette.ts`. **Pour A, C, D** : une pile de recette levée avant ce changement émet des jetons
    sans l'audience de la comptabilité ; la descendre et la relancer.
  - **Fusionné le 19/11** : balance #158 (`695b6c7` sur `dev`), recette #26 (`a1d68d7`), sans écart au contrat annoncé.

- **2026-11-19, STORY-1082 — le dossier de démonstration créé par le moteur dans `dossier-service`, résolu par
  l'import C13 de balance, annoncé AVANT le code** (`prospera-dossier-service` et `prospera-balance-service`, branches
  `MNV-1082` ; fiche `stories/STORY-1082.md`, D-1082-1 → 11). **Aucun événement, aucune route existante, aucun corps
  C13 ne change** ; fin de D-928-3 (ticket `dossier-de-demonstration-sans-creation-par-le-moteur`). **Fusionné le 19/11** :
  dossier #57 (`2bf9dbd` sur `dev`), balance #157 (`d43fbe4`), sans écart au contrat annoncé.
  - **dossier-service, routes neuves**, sous l'**identité de service `MOTEUR` seule**, limitée à l'organisation du
    chemin, **espace d'essai seulement** (`INSTANCE_ESPACE=ESSAI`, jugé avant le corps) :
    - `PUT /api/v1/instance/dossier/{organisationId}/dossiers-de-demonstration/{dossierRef}` (corps : l'identité de
      `POST /dossiers` sans `typeEntite` ni `attestationMandat`, plus `systemeComptable` et `regimeFiscal`) → 200
      `{ dossierId, cree, dossier: <état publié de dossier.created> }` ; crée une fois (publie `dossier.created`),
      rejouée rend le même ;
    - `PUT …/{dossierRef}/exercices` (`{ debut, fin }`) → 200 `{ dossierId, exerciceId, ouvert, dossier, exercices[],
      axes[] }` (états publiés) ; ouvre l'exercice (l'ouvert antérieur clos par le moteur), décide les axes du jeu au
      premier exercice ; publie `dossier.exercice.*` et `dossier.axes.decides` comme les routes du cabinet.
    - Refus : 401 `JETON_DE_SERVICE_INVALIDE` ; 403 `IDENTITE_DE_SERVICE_REQUISE`, `ORGANISATION_HORS_JETON`,
      `ESPACE_REEL_REFUSE` ; 400 `DOSSIER_REF_INVALIDE` (et ceux du DTO) ; 404 `DOSSIER_DE_DEMONSTRATION_INCONNU` ; 409
      `EXERCICE_DE_DEMONSTRATION_HORS_ORDRE` ; les refus de la création et de l'ouverture (`PAYS_NON_SERVI`,
      `DIRIGEANT_REQUIS`, `DOSSIER_NIF_DEJA_UTILISE`, `EXERCICE_BORNES_DEJA_UTILISEES`…).
    - **Routes existantes** : un jeton de service y est refusé 403 `IDENTITE_DE_SERVICE_REFUSEE` (code neuf des gardes,
      `RefusGardeDto`) ; il l'était déjà par `EMAIL_NOT_VERIFIED`. Rien ne change pour un utilisateur.
    - Le dossier de démonstration : `origine: JEU_DEMONSTRATION` et `demonstration` (clef du jeu, axes) **non
      publiés** ; sans responsable (l'administratrice le voit et l'affecte) ; sans mandat ; hors palier.
  - **balance-service** : l'import C13 (`import-c13-*@1`, corps inchangés) appelle `dossier-service` avec le jeton du
    moteur relayé ; l'identifiant du dossier de démonstration n'est **plus dérivé** (sha256) : c'est un `ObjectId` de
    `dossier-service` ; chaque balance du jeu porte son `exerciceId`. Refus neufs (ajouts) : 422
    `DOSSIER_DE_DEMONSTRATION_REFUSE` (statut et code de `dossier-service` dans `details`), 502
    `DOSSIER_SERVICE_INJOIGNABLE`. Réglages neufs : `DOSSIER_SERVICE_URL` (défaut `http://dossier-service:3009`, le nom
    et le port du compose et de la recette), `DOSSIER_SERVICE_TIMEOUT_MS`.
  - **Déploiement** : `INSTANCE_ESPACE=ESSAI` sur `dossier-service` dans un espace d'essai (la recette le pose déjà,
    D-929-2). **Effacement** : `dossier-service` n'efface rien en fin d'essai (D-1082-10, dette nommée).
  - **Pour A (relecture)** : la console verra le dossier de démonstration dans le portefeuille d'un essai. **Pour C,
    D** : rien.

- **2026-11-18, STORY-975 — la comptabilité sert ses routes C13 (vérification, import, effacement) et le catalogue
  recopie ses manifestes, annoncé AVANT le code** (`prospera-comptabilite-service` et `platform-catalog-service`,
  branches `MNV-975` ; fiche `stories/STORY-975.md`, D-975-1 → 10). **Aucune route, aucun champ, aucun topic existant
  ne change** ; le manifeste `comptabilite` ne change que dans ses commentaires (0.1.0, D-975-9). **Fusionné le 18/11** :
  comptabilite #12 (`dc6809d`, `ddc9fa5` sur `dev`), catalogue #62 (`a5a2676`), sans écart au contrat annoncé.
  - **comptabilité, routes neuves** (chemins déjà déclarés au manifeste), sous l'**identité de service `MOTEUR` seule**,
    limitée à l'organisation du chemin (jeton de `POST /api/v1/interne/jetons-de-service` d'auth-service) :
    - `POST /api/v1/instance/comptabilite/{organisationId}/verifications/referentiel-resolu` → 200
      `verification-installation@1` (`VERT` / `ROUGE`, `mesure` = dossiers dont un exercice au journal non clôturé n'a
      pas de référentiel arrêté ou tenu) ; servie dans les deux espaces ; un autre code : 404 `VERIFICATION_INCONNUE` ;
    - `POST …/import` (`import-c13-demande@1`) : **sans objet**, tout objet 422 `OBJET_INCONNU`
      (`objetsImportables: []`) ; espace d'essai seulement ;
    - `POST …/effacement` (`effacement-c13-demande@1` → `effacement-c13-accuse@1`) : espace d'essai, motif
      `FIN_ESSAI` seul ; efface tout ce que le service tient de l'organisation ; `EFFACE` puis `DEJA_EFFACE`.
  - **Refus neufs** (corps `{ statusCode, error, code, message, details? }`) : 401 `JETON_DE_SERVICE_INVALIDE` ; 403
    `IDENTITE_DE_SERVICE_REQUISE` (jeton d'utilisateur sur une route du moteur), `IDENTITE_DE_SERVICE_REFUSEE` (jeton de
    service sur une route métier, ou autre identité), `ORGANISATION_HORS_JETON`, `ESPACE_REEL_REFUSE` ; 400
    `ORGANISATION_INCOHERENTE` ; 422 `SCHEMA_NON_CONFORME`, `SOURCE_NON_SERVIE`, `MOTIF_NON_SERVI`, `OBJET_INCONNU`. Les
    routes métier ne changent pas pour un utilisateur ; un jeton de service y est désormais refusé 403 (il l'était
    déjà, par l'e-mail non vérifié : le code change, `IDENTITE_DE_SERVICE_REFUSEE` au lieu d'`EMAIL_NOT_VERIFIED`).
  - **Les routes du moteur ne lisent pas l'état publié** (D-975-2) : la matrice les ouvre déjà au `MOTEUR` ; seuls le
    délai de propagation et `NON_INSTALLE` diffèrent.
  - **Catalogue** : `copies.json` recopié depuis `prospera-stories@origin/main` (48 manifestes, `manifestes:garde`
    verte) : `terrain` (droit de D-1060), `facturation` (D-1061), `comptabilite` (avertissement, routes de 969 et
    970) et **`financement` 0.2.0, neuf au catalogue** (STORY-1083, 1084 : ses routes cessent de répondre 403
    `FINANCEMENT_NOT_ENTITLED` dès qu'il est installé). `.env.essai.example` : `INSTALLATION_SERVICES` nomme
    `comptabilite=http://comptabilite-service:3420`.
  - **Déploiement** : `comptabilite-service` dans l'`AUTH_AUDIENCE` de l'IdP (déjà requis par 958) ; le catalogue doit
    connaître l'adresse du service (`INSTALLATION_SERVICES`) et présenter le jeton du moteur
    (`INSTALLATION_JETON_SERVICE`) pour que `POST /installations` l'installe. La recette : STORY-1093.
  - **Pour A (relecture)** : la console et le cabinet ne voient rien de neuf ; `financement` apparaît au catalogue.
    **Pour D** : rien.

- **2026-11-18, STORY-976 — `paiement` consomme `facturation.facture.emise@1` et ouvre la Créance, annoncé AVANT le
  code** (`prospera-paiement-service`, branche `MNV-976` ; fiche `stories/STORY-976.md`, D-976-1 → 7). Demande de D
  (STORY-1059) ; D-965-9 levée. **Aucune route, aucun champ, aucun topic publié ne change.** **Fusionné le 18/11** :
  paiement #124, `4684d22` sur `dev`, sans écart au contrat annoncé.
  - **Consommation neuve** : topic `facturation.facture.emise` (producteur `ventes`, schéma
    `facturation.facture.emise-value` au registre), groupe **`paiement-factures`**, depuis le début du topic. Champs
    lus : `eventId` (l'en-tête prime), `schemaVersion` (1), `occurredAt`, `organisationId`, `factureId` (le
    `sourceId`), `numero` (le libellé, **sans motif `FAC-`**, STORY-1061), `tiersId`, `perimetre`, `devise`,
    `montantTtcMineur` (le montant d'origine), `echeanceLe`, `livraisonId` (`null` ⇒ absent). Non lus : `commandeId`,
    `montantHtMineur`, `montantTvaMineur`, `emiseLe`, `rang`.
  - **Effet** : la même `OuvrirLaCreance` que `PUT /creances/sources/FACTURE/{factureId}`, auteur `MODULE`
    `FAIT_DE_FACTURE`. Le premier chemin arrivé fait naître la Créance (trace, `paiement.creance.materialisee`,
    `paiement.creance.changed@1` révision 1) ; l'autre, et tout fait relivré, n'écrit rien. La route reste servie,
    inchangée. Une facture laissée `A_OUVRIR` par `ventes` (paiement arrêté) s'ouvre ainsi sans membre.
  - **Refus** : un fait mal formé, ou que la route refuserait (`CREANCE_INVALIDE`, `CREANCE_SOURCE_EN_CONFLIT`), est
    ignoré et journalisé avec son code (l'offset avance) ; une panne ou `ECRITURE_CONCURRENTE` le fait relivrer.
    **Aucune garde d'accès au module** sur ce chemin (D-976-3).
  - **Variable facultative neuve** : `KAFKA_FACTURES_GROUP_ID` (défaut `paiement-factures`).
  - **Pour D** : rien à faire ; `ventes` peut garder la route. Information (D-976-7) : les motifs du schéma de `ventes`
    sont plus larges que ceux de la Créance (`tiersId` avec `:` ou `.`, `factureId` qui commence par `_` ou `-`,
    `livraisonId` avec `:`) ; une telle facture est refusée `CREANCE_INVALIDE` par la route comme par le fait.

- **2026-11-18, STORY-1081 — `PATCH /api/v1/dossiers/{id}` ouvert au collaborateur, dans `dossier-service` et dans le
  BFF, annoncé AVANT le code** (`prospera-dossier-service` et `prospera-admin-panel-service`, branches `MNV-1081` ;
  fiche `stories/STORY-1081.md`, D-1081-1 → 7). D-923-1 renversée par l'utilisateur (18/11). **Aucune route, aucun
  champ, aucun code neuf** ; aucun topic touché. **Fusionné le 18/11** : dossier #56 (`82642d6` sur `dev`),
  admin-panel #37 (`650ae23`), sans écart au contrat annoncé.
  - **dossier-service** : la route n'exige plus `TENANT_ADMIN` ; tout membre du cabinet modifie l'identité **dans sa
    portée** (`TENANT_USER` : dossiers dont il est responsable ou contributeur ; hors portée ou « Mon cabinet » ⇒
    `404 DOSSIER_INTROUVABLE`, jamais `403`). Le `403` « réservé à TENANT_ADMIN » de cette route disparaît.
  - **dossier-service, `409 DOSSIER_NIF_DEJA_UTILISE`** (création et modification) : `details.dossierId` et
    `details.raisonSociale` ne sont rendus **que si le dossier en conflit est dans la portée de l'appelant** ; sinon le
    refus part **sans `details`** (même code, même statut). Pour `TENANT_ADMIN`, rien ne change. Un écran qui lit
    `details` doit déjà tolérer son absence (clé inexploitable, STORY-354).
  - **`409 CONFLIT_CONCURRENT`** : inchangé, sans `details` (D12 : muet) ; par le BFF, `{ statusCode, error,
    message: code, code }`.
  - **BFF** : `@Roles(TENANT_ADMIN, TENANT_USER)` au lieu de `TENANT_ADMIN` ; un opérateur plateforme sans rôle de
    cabinet reste refusé `403` avant l'amont. Liste fermée des codes relayés inchangée (D-923-2). OpenAPI du BFF : la
    description de la route change, son schéma non (`npm run gen:api` ne produit aucun type neuf).
  - **Pour A (écrans)** : l'onglet Identité de la fiche dossier peut s'ouvrir au collaborateur (FE-061, D12) ; sur
    `404`, « introuvable » ; sur `409 DOSSIER_NIF_DEJA_UTILISE` sans `details`, aucun lien vers le dossier existant.

- **2026-11-18, STORY-1084 — emprunts, échéancier, scénario retenu et indicateurs de dette du module `financement`,
  annoncés AVANT le code** (`prospera-bilan-service`, branche `MNV-1084` ; fiche `stories/STORY-1084.md`,
  D-1084-1 → 15 ; manifeste `manifestes/financement.manifest.ts` 0.2.0). Tout est AJOUT : aucune route, aucun champ,
  aucun topic existant ne change de forme ; **aucun droit neuf** (`preparer` pour saisir, `consulter` pour lire).
  **Fusionné le 18/11** : bilan #181, `d236c56` sur `dev`, sans écart au contrat annoncé.
  - **Routes neuves de bilan** (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes et
    même portée que 1083) : `GET /emprunts` (consulter : chaque emprunt avec son échéancier — numéro, date, échéance,
    intérêts, capital, restant dû — et ses totaux), `POST /emprunts` (préparer, 201), `PUT /emprunts/{empruntId}`
    (préparer, 200), `DELETE /emprunts/{empruntId}` (préparer, 204), `GET /indicateurs` (consulter : dette par
    exercice N+1 → N+3, indicateurs `COUVERTURE_SERVICE_DETTE`, `CAPACITE_ENDETTEMENT_RESIDUELLE`,
    `AUTONOMIE_FINANCIERE` avec formule et sources, plan de financement emplois / ressources par année ; chaque
    valeur `CALCULE` ou `INCALCULABLE` avec son motif, jamais 0). Saisie des emprunts en `BROUILLON` seulement.
  - **Champs ajoutés** : `PATCH /{financementId}` et `POST /{financementId}/versions` acceptent `scenarioRetenu`
    (`{ hypothesesId }` ou `null`) ; le dossier, sa liste et ses versions rendent `emprunts` (paramètres : `id`,
    `libelle`, `nature` `DEMANDE`|`EXISTANT`, `capital`, `tauxAnnuelPct`, `dureeMois`, `differeMois`, `periodicite`
    `MENSUELLE`|`TRIMESTRIELLE`|`SEMESTRIELLE`|`ANNUELLE`, `mode` `ECHEANCES_CONSTANTES`|`AMORTISSEMENT_CONSTANT`,
    `dateDebut`) et `scenarioRetenu` dans leur contenu.
  - **Refus neufs** : 404 `EMPRUNT_INTROUVABLE` ; 400 `DUREE_HORS_PERIODICITE` (durée ou différé qui n'est pas un
    multiple de la période) et `DIFFERE_INVALIDE` (déjà connu, pour un emprunt) ; 422 `EMPRUNTS_TROP_NOMBREUX` (20
    au plus) et `SCENARIO_INTROUVABLE` (jeu d'hypothèses absent de ce dossier client). 409
    `DOSSIER_FINANCEMENT_NON_MODIFIABLE` et `CONFLIT_CONCURRENT` gardent leur sens.
  - **Motifs d'`INCALCULABLE`** (fermés) : `SCENARIO_NON_RETENU`, `SCENARIO_INTROUVABLE`,
    `EXERCICE_DE_BASE_SANS_MILLESIME`, `VENTILATION_FINANCEMENT_INDETERMINEE`, `AUCUN_SERVICE_DE_LA_DETTE`,
    `RESSOURCES_STABLES_NON_POSITIVES`.
  - **Prévisionnel** : aucune route ne change ; le moteur reçoit, pour `financement` seulement, les séries des
    échéanciers en mémoire (sans elles, il rend la même projection qu'avant, au franc). Piste d'audit : aucun type
    neuf (`FINANCEMENT_MODIFIE` avec `emprunt` et `geste`).
  - **Manifeste `financement` 0.2.0** : `routesLectureSeule` + les deux lectures neuves ; copie à l'octet dans bilan.
    Toujours pas au catalogue (975).
  - **Pour A** (écrans, FE-140, FE-141) : types à générer depuis l'OpenAPI vivant de bilan. **Pour C, D** : rien.

- **2026-11-18, STORY-1083 — le module `financement` (M49) dans bilan-service, et ses trois droits dans auth,
  annoncés AVANT la fusion du code** (`prospera-bilan-service` et `prospera-auth-service`, branches `MNV-1083` ; fiche
  `stories/STORY-1083.md`, D-1083-1 → 17 ; manifeste `manifestes/financement.manifest.ts`). Tout est AJOUT : aucune
  route, aucun champ, aucun topic existant ne change de forme. **Fusionné le 18/11** : bilan #180 (`36c22fa` sur
  `dev`), auth #47 (`96f8ab3`), sans écart au contrat annoncé (amendement #693 compris).
  - **Manifeste neuf** `financement` 0.1.0 (verticale cabinet, `depends: bilan`, profil compose `bilan`), copié à
    l'octet dans bilan (`src/vendor/manifestes/`). **Pas encore au catalogue** (D-1083-5 : la copie des manifestes du
    catalogue est déjà en retard ; à recopier par 975) : tant que le moteur ne publie aucun état pour `financement`,
    toutes ses routes répondent 403 `FINANCEMENT_NOT_ENTITLED`.
  - **Routes neuves de bilan** (sous `/api/v1/dossiers/{dossierId}/financements`, portée du dossier, `TENANT_ADMIN`
    et `TENANT_USER`) : `POST /`, `GET /`, `GET /{financementId}`, `PATCH /{financementId}`,
    `POST /{financementId}/transitions`, `POST /{financementId}/versions`, `GET /{financementId}/versions`,
    `GET /{financementId}/versions/{version}`. États `BROUILLON`, `PRET`, `REMIS`, `ACCORDE`, `REFUSE`, `ABANDONNE`.
  - **Refus neufs** : 403 `FINANCEMENT_NOT_ENTITLED`, `DROIT_INSUFFISANT` (`details.droit`) ; 503
    `DROITS_INDISPONIBLES` ; 404 `DOSSIER_FINANCEMENT_INTROUVABLE`, `VERSION_INTROUVABLE` ; 409
    `TRANSITION_INTERDITE` (`details.depuis`, `details.vers`), `VERSION_FIGEE_ABSENTE`,
    `DOSSIER_FINANCEMENT_NON_MODIFIABLE`, `CONFLIT_CONCURRENT` ; 422 `TRANSITION_INCOMPLETE` (`details.champs`) ;
    **400 `DIFFERE_INVALIDE`** (un différé qui n'est pas strictement inférieur à la durée ; ajouté au code, annoncé
    le 18/11 avant la fusion par un amendement de cette annonce).
    `ABONNEMENT_EXPIRE`, `EMAIL_NOT_VERIFIED`, `KYC_NOT_APPROVED` gardent leur sens.
  - **Piste d'audit** (`GET /dossiers/{id}/bilan/audit`) : quatre valeurs AJOUTÉES à `type` — `FINANCEMENT_CREE`,
    `FINANCEMENT_MODIFIE`, `FINANCEMENT_ETAT_CHANGE`, `FINANCEMENT_VERSION_OUVERTE`.
  - **Bilan lit `GET /api/v1/moi/droits` d'auth** (jeton du membre relayé ; nouveau pour ce service). Variable
    `AUTH_SERVICE_URL` **facultative** (défaut : l'origine d'`AUTH_JWKS_URI` + `/api/v1`) : aucun compose à changer.
  - **Bilan projette l'état publié de `financement`** depuis le même `etat-publie.changed.<espace>` (collection
    `etats_publies_financement`). Collections neuves `dossiers_financement`, `versions_dossier_financement` (dans le
    plan d'effacement C13 de bilan).
  - **Auth** (`DROITS_HORS_JETON`, section `financement`) : `financement:dossier:preparer` (« Préparer un dossier de
    financement »), `financement:dossier:valider` (« Valider un dossier de financement »),
    `financement:dossier:consulter` (« Consulter les dossiers de financement »). **Jamais dans `perms[]`** (borne
    du jeton inchangée). Attribution par la table d'accès du cabinet : préparer et consulter à `CAB_ASSOCIE` et
    `CAB_COLLABORATEUR`, valider à `CAB_ASSOCIE` (PRD §2.3). Contrat `moi-droits` 1.1.0 et
    `identity.droits.changed@1` inchangés.
  - **Pour A** (écrans, FE-140) : types à générer depuis l'OpenAPI vivant de bilan quand l'écran viendra ; un
    collaborateur n'a pas `valider` (« Valider » caché). **Pour C, D** : rien chez vous.

- **2026-11-18, STORY-977 — `terrain:parametres:modifier` au catalogue de tenant d'auth, hors du jeton, annoncé AVANT
  la fusion du code** (`prospera-auth-service`, branche `MNV-977` ; fiche `stories/STORY-977.md`, D-977-1 → 7).
  **Fusionné le 18/11** : auth #46, `682bba4` sur `dev` (annonce : stories #690), sans écart au contrat annoncé. Tout
  est AJOUT : aucune route, aucun champ, aucun topic ne change de forme.
  - **Catalogue** (`DROITS_HORS_JETON`, section `terrain`) : `terrain:parametres:modifier` (« Modifier les paramètres
    du terrain »), déclaré au manifeste `terrain` par D-1060. 153 codes en tout (24 du jeton, 129 hors du jeton).
    **Jamais dans `perms[]`** : la borne du jeton ne bouge pas (17 + 24 = 41 ≤ 44).
  - **Servi par** `GET /api/v1/moi/droits`, dans `droitsHorsJeton` (contrat `moi-droits` 1.1.0, inchangé).
  - **Attribution par défaut** : `DIST_DG` et `DIST_ADMIN`, eux seuls (`AJOUTS_A_L_ANNEXE_B`, comme
    `commande:parametres:modifier`). Le DG passe à 46 droits de tenant, `DIST_ADMIN` à 25. Aucun rôle de l'IMF
    (D-977-4).
  - **Pas d'avance de `dv`** à la livraison (D-949-3) : les caches `(membre, organisation, dv)` voient le droit à leur
    terme (60 s au plus). `identity.droits.changed@1` ne change pas (il ne porte aucun droit).
  - **Pour D** : `PUT /api/v1/terrain/parametres` passe pour un DG ou un `DIST_ADMIN` dès le déploiement d'auth.
    **Pour A, C** : rien chez vous.

- **2026-11-18, STORY-973 — le plan SMT propre, annoncé AVANT la fusion du code** (`prospera-comptabilite-service`,
  EPIC-112 ; fiche `stories/STORY-973.md`, D-973-1 → 7). **Fusionné le 18/11** : comptabilite #11, `dd3dc52` sur
  `dev` (annonce : stories #687), sans écart au contrat annoncé. D-961-1 renversée par l'utilisateur. Rien n'est
  renommé ; une valeur d'énumération et un refus AJOUTÉS.
  - **Plan SMT, version 2** (`plans-de-journaux@1`, donnée du service) : le **journal de trésorerie** `TR`
    (« Journal de trésorerie (recettes et dépenses) », nature neuve `TRESORERIE`) et le journal des à-nouveaux `AN`
    (D-973-2), au lieu de `AC VE BQ CA OD AN`. SN, SFD-BCEAO et CIMA ne changent pas (six journaux, version 1). Un
    exercice SMT déjà ouvert au journal garde son plan arrêté `SMT@1` (D-961-2) ; un exercice SMT ouvert après la
    fusion reçoit `SMT@2` : `GET …/exercices/{e}/journaux` rend `versionDuPlan: 2` et deux journaux, la piste
    `EXERCICE_OUVERT` porte `planDeJournaux: SMT@2`. La forme des réponses ne change pas.
  - **OpenAPI** : l'énumération `NatureDeJournal` reçoit `TRESORERIE`. Un lecteur qui fait un `switch` exhaustif sur
    la nature doit prévoir la valeur.
  - **Refus neuf** : `POST …/lettrages` et `POST …/lettrages/propositions/{id}/acceptation` rendent 409
    `JOURNAL_DES_OPERATIONS_DIVERSES_ABSENT` (`details.planDeJournaux`) quand un écart de règlement serait passé sur
    un exercice dont le plan n'a pas de journal d'OD (un plan de trésorerie) ; c'était une 500. L'écart s'y passe par
    une écriture saisie (D-973-5).
  - Aucun topic, aucun schéma au registre, aucune variable. **Pour A** (front du cabinet) : une saisie SMT propose
    `TR` et `AN` ; rien d'autre. **Pour C, D** : rien chez vous.

- **2026-11-18, STORY-974 — l'invitation au réel à la mise en service, annoncé AVANT la fusion du code**
  (`prospera-auth-service`, `prospera-platform-catalog-service` ; fiche `stories/STORY-974.md`, D-974-1 → 11).
  **Fusionné le 18/11** : auth #45 `e83568d`, catalogue #61 `a672a44` (annonce : stories #682), sans écart au contrat
  annoncé. Tout est AJOUT : aucune route, aucun champ, aucun topic existants ne changent de forme.
  - **Auth, route neuve (moteur)** : `PUT /api/v1/interne/organisations/{organisationId}/invitations`, sous l'identité
    de service du moteur seule (`MOTEUR_JETON_SERVICE`, comme la naissance et les comptes du jeu ; tout autre jeton,
    même d'un administrateur de la plateforme : 401 `IDENTITE_DU_MOTEUR_REQUISE`), **dans l'espace réel seulement**
    (`INSTANCE_ESPACE=ESSAI` : 403 `ESPACE_D_ESSAI_REFUSE` avant la lecture du corps). Corps `{ membres: [{ userId,
    email, prenom, nom, role?, roleMetier? }] }` (1 à 200 ; `role` = `TENANT_ADMIN` | `TENANT_USER`, défaut
    `TENANT_USER`). Chaque membre naît **sous le `userId` qu'il a dans l'essai** (FR-42), `INVITED`, membre de
    l'organisation avec son rôle et son rôle métier ; l'e-mail d'invitation part après la transaction (même file et
    même gabarit que l'invitation d'un administrateur ; `orgName` = le nom de l'organisation, `inviterName` =
    `Prospera`). Réponse `{ organisationId, invites, existants, membres: [{ userId, issue: INVITE | EXISTANT }] }` :
    **201** si un membre est invité, **200** sinon. Idempotente : un membre déjà là n'est ni réécrit ni réinvité. Refus
    (rien d'écrit) : 404 `ORGANISATION_INCONNUE` ; 422 `MEMBRE_EN_DOUBLE`, `COMPTE_DU_JEU_HORS_DU_REEL` (adresse
    `@jeu-demonstration.invalid`), `TENANT_ROLE_INCONNU`, `TENANT_ROLE_NON_PROPOSE` ; 409 `MEMBRE_EN_CONFLIT`.
    `identity.user.registered@1` (statut `INVITED`), `identity.membership.changed@1` et `identity.droits.changed@1`
    partent dans la transaction, **charges inchangées**, aucun schéma touché.
  - **Catalogue, contrat `mise-en-service.openapi.json` 1.0.0 → 1.1.0** (ajouts facultatifs) :
    `POST /api/instance/v1/mises-en-service/{organisationId}` reçoit `invites` (facultatif, 200 au plus, schéma
    `InviteDuReel` : la forme d'un membre ci-dessus) ; le bilan reçoit `invitations` (facultatif,
    `InvitationsDeLaMiseEnService` : `{ etat: ENVOYEES | A_REPRENDRE | REFUSEES, demandes, invites?, existants?, code?,
    motif?, le? }`, sans nom ni adresse). Une mise en service acceptée (201) ou rejouée (200) avec `invites` appelle la
    route d'auth APRÈS sa transaction ; elle ne la conditionne pas ; un refus (404, 409, 503) n'invite personne ;
    rejouer l'ordre avec la liste reprend une invitation `A_REPRENDRE`. Aucune variable neuve : l'adresse d'auth et le
    secret de la naissance (`NAISSANCE_AUTH_URL`, `MOTEUR_JETON_SERVICE`, `NAISSANCE_DELAI_MS`).
  - **Pour A** (console, D-L4-2) : l'écran de mise en service pourra transmettre les utilisateurs de l'essai
    (`invites`, lus dans l'auth de l'essai) et afficher `invitations` ; sans écran, rien ne change. **Pour C, D** :
    rien chez vous.

- **2026-11-18, STORY-970 — la clôture, annoncé AVANT la fusion du code** (`prospera-comptabilite-service`, EPIC-119 ;
  fiche `stories/STORY-970.md`, D-970-1 → 14). **Fusionné le 18/11** : comptabilite #10, `b27593c` sur `dev` (annonce :
  stories #674), sans écart au contrat annoncé. Des routes, un champ et des collections AJOUTÉS, rien de renommé ;
  **deux comportements changent** : un exercice clôturé refuse toute écriture, et des à-nouveaux nés d'une clôture ne
  se contre-passent pas à la main.
  - **Routes neuves** sous `/api/v1/dossiers/{d}/exercices/{e}`, écriture sous **`comptabilite:exercice:cloturer`**
    (déclaré en 958, attribué à `CAB_ASSOCIE` seul en 971 : **aucun droit neuf**) :
    - `POST …/cloture` (sans corps) → **201** `Cloture`, **200** au rejeu (rien d'écrit) ;
    - `POST …/cloture/reouverture { motif }` (obligatoire, pas fait d'espaces, 500 au plus) → **201** `EtatDeCloture` ;
    - lecture (`comptabilite:dossier:consulter`, au manifeste en `routesLectureSeule`) : `GET …/cloture`
      (`EtatDeCloture` : `etat` NON_CLOTURE | CLOTURE | ROUVERT, `derniere`, `historique`) et `GET …/centralisation`
      (`{ figee, clotureId, centralisation: { lignes: [{ journal, mois, devise, pieces, debit, credit, equilibree }],
      journaux, totaux } }`).
    - `Cloture` = `{ id, numero, referentiel, devise, debutExercice, finExercice, centralisation, resultat: { sens:
      BENEFICE | PERTE | NUL, montant, compte, totalCharges, totalProduits }, aNouveaux: { exerciceId, ecritureId,
      numero, journal, dateEcriture, nombreDeLignes, piecesOuvertes, totalDebit, totalCredit }, balance: { version,
      checksum, publieeParLaCloture } | null, nombreDeComptes, rangDansLaPiste, cloturePar, clotureLe, reouverture }`.
  - **Champ AJOUTÉ, facultatif** : `aNouveauDe: { clotureId, exerciceId }` sur toute écriture lue (les à-nouveaux nés
    d'une clôture et leur contre-passation par la réouverture).
  - **Comportements** : sur un exercice **clôturé**, saisie, correction, abandon, validation, contre-passation,
    lettrage, propositions, acceptation, délettrage et publication de la balance rendent 409 **`EXERCICE_CLOS`** avec
    `details: { statut: 'CLOTURE', clotureId }` — même si dossier-service l'a rouvert (dossier-service CLOS garde
    `details.statut = 'CLOS'`) ; la consultation reste ouverte. La contre-passation d'à-nouveaux nés d'une clôture : 409
    **`A_NOUVEAUX_DE_CLOTURE`** (seule la réouverture les annule).
  - **Ce que fait la clôture**, dans une transaction : la balance définitive au 31/12 publiée sur `balance.submitted`
    (le fait de 967, inchangé ; ou la même, déjà publiée, reprise) ; la centralisation figée ; l'écriture
    d'à-nouveaux passée dans le journal `AN` de l'exercice SUIVANT (née validée, numérotée, datée du premier jour) ; le
    sceau sur la chaîne de piste. `comptes-de-cloture@1` (donnée du service) : SN et SMT bilan 1-5, gestion 6-8,
    résultat 131 / 139 ; CIMA bilan 1-5 et 88, gestion 6, 7, 82-86, résultat 88 ; SFD-BCEAO bilan 1-5, gestion 6, 7,
    résultat 59.
  - **Refus nommés neufs** : 409 `PISTE_ROMPUE`, `COMPTES_HORS_CLOTURE`, `EXERCICE_SUIVANT_NON_OUVERT`,
    `EXERCICE_SUIVANT_TENU_AUX_CAHIERS`, `EXERCICE_SUIVANT_CLOS`, `EXERCICE_SUIVANT_CLOTURE`, `EXERCICES_NON_CONTIGUS`,
    `REFERENTIELS_DIFFERENTS`, `JOURNAL_DES_A_NOUVEAUX_ABSENT`, `EXERCICE_NON_CLOTURE`, `A_NOUVEAUX_LETTRES`,
    `A_NOUVEAUX_DE_CLOTURE` ; 422 `A_NOUVEAUX_TROP_VOLUMINEUX`. Piste : `EXERCICE_CLOTURE`, `EXERCICE_ROUVERT`,
    `A_NOUVEAUX_GENERES`, `A_NOUVEAUX_CONTREPASSES`.
  - **Base** : collections neuves `clotures`, `reouvertures` (en ajout seul) ; champ `scellee` sur `chaines_de_piste` ;
    champ `aNouveauDe` sur `ecritures`. Aucun topic, aucun schéma au registre, aucune variable.
  - **Manifeste** (`manifestes/comptabilite.manifest.ts`, amendé dans cette PR) : deux routes de lecture, commentaire
    de la clôture et des droits, « clôtures » dans l'avertissement de désinstallation.
  - **Pour A** (relecture) : rien à changer chez vous ; dossier-service n'est ni appelé en écriture ni modifié (voir
    « → A » : les deux verrous). **Pour D** : rien.

- **2026-11-18, STORY-969 — le lettrage, annoncé AVANT la fusion du code** (`prospera-comptabilite-service`, EPIC-116 ;
  fiche `stories/STORY-969.md`, D-969-1 → 14). **Fusionné le 18/11** : comptabilite #9, `3f8806b` sur `dev` (annonce :
  stories #672), sans écart au contrat annoncé. Des routes, un champ et des collections AJOUTÉS, rien de renommé ; **un
  comportement change** : la contre-passation d'une écriture lettrée est refusée.
  - **Routes neuves** sous `/api/v1/dossiers/{d}/exercices/{e}`, écriture sous **`comptabilite:lettrage:realiser`**
    (déclaré en 958, attribué en 971 aux deux rôles du cabinet : **aucun droit neuf**) :
    - `POST …/lettrages` `{ lignes: [{ ecritureId, ligne, montant? }] (2 à 200), solderLEcart?, propositionId? }` →
      201 `Lettrage` (`code` AA, AB…, `type` COMPLET | PARTIEL, `etat` ACTIF | DEFAIT, `dateDuLettrage`, `lignes` avec
      `montant` et `resteApres`, `ecart` | null, `provenance`, `proposition` | null, `delettrage` | null) ;
    - `POST …/lettrages/propositions` `{ tiersId?, fenetreJours? }` → 201 `{ fenetreJours, seuilEcart, propositions:
      [{ id, critere: REFERENCE | MONTANT_ET_DATE, racine, tiers, lignes, totalDebit, totalCredit, ecart }] }` (rien
      n'est lettré) ; `POST …/lettrages/propositions/{id}/acceptation` → 201 `Lettrage` (`PROPOSE_PAR_LA_MACHINE`) ;
    - `POST …/lettrages/{id}/delettrage` `{ motif }` → 201 `Lettrage` (`etat: DEFAIT`) ;
    - lecture (`comptabilite:dossier:consulter`, au manifeste en `routesLectureSeule`) : `GET …/lettrages`, `GET
      …/lettrages/{id}`, `GET …/tiers/{tiersId}/lignes-a-lettrer`.
  - **Champ AJOUTÉ, facultatif** : `reference` (1 à 40 caractères) sur les lignes de `POST …/ecritures` et `PUT
    …/ecritures/{id}`, sur les lignes de toute écriture lue et sur les mouvements du grand livre.
  - **Comportement** : `POST …/ecritures/{id}/contre-passation` d'une écriture dont une ligne est lettrée ⇒ 409
    **`ECRITURE_LETTREE`** (`details.codes`) : délettrer d'abord.
  - **Écart de règlement** : sous le seuil (variable facultative neuve **`LETTRAGE_SEUIL_ECART`**, 1 000 par défaut,
    0 à 100 000), une écriture née VALIDÉE et numérotée dans le journal des opérations diverses (`OD-000001`), comptes
    `comptes-d-ecart@1` (SN, SMT : 658 / 758 ; CIMA : 844 / 849 ; SFD-BCEAO : aucun). Elle entre au grand livre et à
    la balance comme toute écriture validée.
  - **Refus nommés neufs** : 422 `LIGNE_EN_DOUBLE`, `LIGNE_NON_LETTRABLE` (`details.motif` : NON_VALIDEE,
    HORS_COLLECTIF, SANS_TIERS), `COMPTES_DE_TIERS_DIFFERENTS`, `LETTRAGE_D_UN_SEUL_SENS`, `LETTRAGE_DESEQUILIBRE`,
    `ECART_SUR_LETTRAGE_PARTIEL`, `ECART_AU_DELA_DU_SEUIL`, `FENETRE_INVALIDE` ; 409 `LIGNE_DEJA_LETTREE`,
    `ECART_NON_DECLARE`, `LETTRAGE_DEJA_DEFAIT`, `ECRITURE_LETTREE` ; 404 `LIGNE_INTROUVABLE`, `LETTRAGE_INTROUVABLE`,
    `PROPOSITION_INTROUVABLE`. Piste : `LETTRAGE_REALISE`, `LETTRAGE_DEFAIT`, `ECART_DE_REGLEMENT_PASSE`.
  - **Base** : collections neuves `lettrages`, `delettrages`, `propositions_de_lettrage` (en ajout seul),
    `comptes_de_lettrage` (versionnée : verrou et compteur des codes). **Aucune écriture n'est modifiée.**
  - **Inchangé** : `balance.submitted` (le lettrage n'affecte aucun solde : même version, même `checksum`) ; aucun
    topic, aucun schéma au registre.
  - **Manifeste** (`manifestes/comptabilite.manifest.ts`, amendé dans cette PR) : trois routes de lecture, commentaire
    du lettrage et des droits, « lettrages » dans l'avertissement de désinstallation.
  - **Pour A** (relecture) : rien chez vous. **Pour D** : rien.

- **2026-11-17, STORY-972 — les comptes du jeu et la connexion « en tant que » dans auth, la comptabilité au
  catalogue, annoncé AVANT la fusion du code** (`prospera-auth-service`, `prospera-platform-catalog-service`,
  `prospera-plateforme` ; fiche `stories/STORY-972.md`, D-972-1 → 10). **Fusionné le 17/11** : auth #44 `8661bbf`,
  catalogue #60 `6e5f052` et `2c3a933`, plateforme #31 `a06d8c9` (annonce : stories #668), sans écart au contrat
  annoncé. Tout est AJOUT : aucune route, aucun champ, aucun topic existants ne changent de forme.
  - **Auth, variable neuve** `INSTANCE_ESPACE` (facultative, la même que chez A et D) : `ESSAI` seulement si dit,
    sinon `REEL`. En réel, les trois routes ci-dessous rendent **403 `ESPACE_REEL_REFUSE`** avant la lecture du corps.
  - **Auth, route neuve (moteur)** : `PUT /api/v1/interne/organisations/{organisationId}/comptes-du-jeu`, sous
    l'identité de service du moteur (`MOTEUR_JETON_SERVICE`, comme la naissance ; 401 `IDENTITE_DU_MOTEUR_REQUISE`).
    Corps `{ comptes: [{ objet, cle, prenom, nom, roleMetier }] }` (1 à 200). Chaque compte naît sous
    `identifiantDuJeu(organisationId, objet, cle)` (D-1058-4 ; `commercial`, `COM-nn` pour un agent) : utilisateur
    `ACTIVE`, sans mot de passe, adresse `<objet>.<cle>.<org>@jeu-demonstration.invalid`, membre `TENANT_USER` avec son
    rôle métier (du socle, proposé au métier de l'organisation). Réponse `{ organisationId, poses, existants, comptes:
    [{ userId, objet, cle, prenom, nom, roleMetier }] }` : **201** si un compte naît, **200** au rejeu (rien de
    réécrit). Refus : 404 `ORGANISATION_INCONNUE` ; 422 `COMPTE_EN_DOUBLE`, `TENANT_ROLE_INCONNU`,
    `TENANT_ROLE_NON_PROPOSE` ; 409 `COMPTE_DU_JEU_EN_CONFLIT` (un utilisateur qui n'est pas un compte du jeu sous cet
    identifiant).
  - **Auth, routes neuves (membre de l'essai)** : `GET /api/v1/essai/comptes-du-jeu` → `{ comptes: [...] }` (même
    forme) ; `POST /api/v1/essai/connexion-en-tant-que { compteId }` → **200**, la paire de jetons de la connexion
    (`accessToken`, `refreshToken`, `tokenType`, `expiresIn`), émise pour le compte visé (son `roleMetier`, ses
    droits, son `dv`). Refus : 403 `APPELANT_HORS_ORGANISATION` (l'appelant n'est pas membre actif de l'organisation
    de son jeton) ; 404 `COMPTE_DU_JEU_INCONNU` (tout ce qui n'est pas un compte du jeu actif de cette organisation).
  - **Auth, base** : collection neuve `comptes_du_jeu` (en ajout seul, index unique `(organisationId, objet, cle)`).
    `identity.user.registered@1`, `identity.membership.changed@1` et `identity.droits.changed@1` partent à la pose,
    **charges inchangées**, aucun schéma touché.
  - **Catalogue** : le module `comptabilite` 0.1.0 entre au catalogue (copie de son manifeste, 47 copies) ; les
    manifestes amendés de C, de D et de `paiement` sont recopiés à leur version. Fichier neuf `.env.essai.example` (la
    partie A de l'essai : `INSTALLATION_SERVICES` nomme `commande` et `terrain`). Aucune route, aucun schéma, aucun
    topic du catalogue ne change.
  - **Plateforme** : une ligne du README, rien d'autre.
  - **Pour D** : vos services ne changent rien ; le compte de Kodjo a l'identifiant de son `commercial` `COM-01`.
    **Pour A** (relecture) : rien chez vous. **Pour C** : D-972-3 (vos manifestes recopiés à leur version).

- **2026-11-17, STORY-968 — les comptes de tiers, annoncé AVANT la fusion du code** (`prospera-comptabilite-service`,
  EPIC-115 ; fiche `stories/STORY-968.md`, D-968-1 → 12). **Fusionné le 17/11** : comptabilite #8, `92a861a` sur
  `dev` (annonce : stories #665), sans écart au contrat annoncé. Des routes et des champs AJOUTÉS, rien de renommé ; **un
  comportement change** : une ligne sur un compte collectif sans tiers est refusée.
  - **Routes neuves** (droit de lecture `comptabilite:dossier:consulter`, au manifeste en `routesLectureSeule`) :
    - `POST /api/v1/dossiers/{d}/tiers` (**`comptabilite:tiers:administrer`**, déjà déclaré et attribué en 971 : aucun
      droit neuf) : `{ code, nom, categorie: CLIENT | FOURNISSEUR | SALARIE, delaiDePaiementJours?, referenceExterne?:
      { systeme, id } }` → 201, 200 au rejeu, 409 `TIERS_EN_DOUBLE` ; `GET /api/v1/dossiers/{d}/tiers` (pages par
      code) et `GET /api/v1/dossiers/{d}/tiers/{tiersId}` ;
    - sous `/api/v1/dossiers/{d}/exercices/{e}` : `GET …/comptes-collectifs` (`comptes-collectifs@1`), `GET
      …/comptes-collectifs/{racine}/auxiliaires` (par tiers, `sansTiers`, `collectifAuGrandLivre`, `concorde`), `GET
      …/tiers/balance-agee?au=&categorie=&tranches=&devise=` (tranches `NON_ECHU`, `0-30`, `31-60`, `61-90`, `91+` par
      défaut ; montants signés débit − crédit ; `au` absente = horloge du service), `GET …/tiers/{tiersId}/grand-livre`
      (la forme du grand livre d'un compte, avec `tiers` et le `compte` de chaque mouvement).
  - **Champs AJOUTÉS, facultatifs** : `tiersId` et `echeance` sur les lignes de `POST …/ecritures` et `PUT
    …/ecritures/{id}`, sur les lignes de toute écriture lue, et sur les mouvements de `GET …/grand-livre/comptes/{c}`.
  - **Comportement** : une ligne sur un collectif (SN, SMT : 401, 409, 411, 416, 419, 421, 422 ; CIMA : 411, 414, 420,
    425 ; SFD-BCEAO : aucun) sans tiers ⇒ 422 **`TIERS_REQUIS`**, à la saisie, à la correction ET à la validation (un
    brouillard d'avant 968 se corrige avant d'être validé). Un tiers ou une échéance hors collectif ⇒ 422
    `TIERS_HORS_COLLECTIF`. Les écritures déjà validées ne changent pas.
  - **Refus nommés neufs** : 422 `TIERS_REQUIS`, `TIERS_INCONNU`, `TIERS_HORS_COLLECTIF`, `ECHEANCE_INVALIDE`,
    `TRANCHES_INVALIDES` ; 409 `TIERS_EN_DOUBLE` ; 404 `TIERS_INTROUVABLE`, `COLLECTIF_INCONNU`.
  - **Base** : collection neuve `tiers` (en ajout seul), index neuf `grand_livre_par_tiers` sur `ecritures`.
  - **Inchangé** : `balance.submitted` (la balance publiée porte toujours le compte du plan, le collectif, jamais un
    compte auxiliaire : le hub n'a rien à changer). Aucun topic, aucun schéma, aucune variable.
  - **Manifeste** (`manifestes/comptabilite.manifest.ts`, amendé dans cette PR) : six routes de lecture, commentaire
    des tiers et des droits, « tiers » dans l'avertissement de désinstallation.
  - **Pour A** (relecture) : rien à changer chez vous. **Pour D** : un tiers de la comptabilité peut citer un point de
    vente (`referenceExterne: { systeme: 'paiement', id: 'pdv-0042' }`) ; il n'est jamais lu chez vous.

- **2026-11-17, STORY-967 — la balance dérivée du grand livre, publiée au hub, annoncé AVANT la fusion du code**
  (`prospera-comptabilite-service`, EPIC-114 ; fiche `stories/STORY-967.md`, D-967-1 → 12). **Fusionné le 17/11** :
  comptabilite #7, `328e727` sur `dev` (annonce : stories #660), sans écart au contrat annoncé. Le PREMIER fait produit
  par le service. Tout est AJOUT : rien d'existant ne change de forme.
  - **Fait produit** : `balance.submitted` v1, le contrat d'ENTRÉE de `balance-service` (A), **inchangé** (JSON
    Schema `docs/schemas/balance.submitted.v1.schema.json`, pas de registre). Clé `orgId`, en-têtes `eventId` et
    `schemaVersion: "1"`, par une outbox écrite dans la transaction de la publication. `sourceSystem:
    "comptabilite-service"` ; `balance.source: "direct"`, `balance.origine: "comptabilite"` (A-921) ; `referentiel`
    (tag du dossier pour l'exercice) et `devise` déclarés ; `exercice` = bornes de dossier-service en ISO ; lignes aux
    quatre colonnes en unités mineures entières : **mouvements hors à-nouveaux**, **soldes de clôture** à la date
    d'arrêté, `niveauPreuve: "fichier"`, libellé « Compte <numéro> » ; `checksum` = sceau v2 du hub (prouvé sur ses
    deux vecteurs) ; `metadata.periode` = date d'arrêté.
  - **Faits consommés** : `balance.created` et `balance.rejected` (groupe `comptabilite-retours-balance`), pour porter
    le verdict du hub sur la publication.
  - **Routes neuves** (sous `/api/v1/dossiers/{d}/exercices/{e}`) :
    - `POST …/balance/publications`, droit **`comptabilite:ecriture:valider`** (déjà déclaré et attribué : aucun droit
      neuf, rien à faire dans auth), corps `{ au? }` → 201 (version neuve) ou 200 (même contenu que la dernière
      publication non rejetée : même version, même `checksum`, rien d'envoyé) ;
    - `GET …/balance/publications` et `GET …/balance/publications/{version}`, droit `comptabilite:dossier:consulter`,
      au manifeste en `routesLectureSeule`.
    - Une publication : `{ publicationId, dossierId, exerciceId, version, origine, source, sourceSystem, periode: {
      du, au }, exercice: { debut, fin }, referentiel, devise, checksum, eventId, nombreDeComptes, totaux: {
      mouvementDebit, mouvementCredit, soldeDebiteur, soldeCrediteur }, lignes?, etat: PUBLIEE | INGEREE | REJETEE,
      hub: null | { balanceId?, code?, motif?, recuLe }, publieePar, publieeLe }`.
  - **Refus nommés neufs** : 409 `BROUILLARDS_A_VALIDER` (`details.brouillards`, `au` : Q2, refus et non
    avertissement, D-967-4), 409 `BALANCE_VIDE`, 422 `BALANCE_DESEQUILIBREE` (`details.ecartMouvements`,
    `ecartSoldes`), 404 `PUBLICATION_INTROUVABLE`.
  - **Base** : collections neuves `balances_publiees` et `outbox_events`. **Variables facultatives** :
    `OUTBOX_RELAIS_INTERVALLE_MS`, `KAFKA_RETOURS_BALANCE_GROUP_ID`. **Manifeste** (`manifestes/comptabilite.manifest.ts`,
    amendé dans cette PR) : commentaire des droits corrigé (D-971-8), `publie`, `consomme`, deux routes de lecture.
  - **Pour A** (relecture) : `balance-service` n'a rien à changer, sauf l'allowlist (« → A » ci-dessus).

- **2026-11-17, STORY-971 — dix droits neufs au catalogue de tenant d'auth, hors du jeton, annoncés AVANT la fusion
  du code** (`prospera-auth-service`, branche `MNV-971` ; fiche `stories/STORY-971.md`, D-971-1 → 8). **Fusionné le
  17/11** : auth #43, `913bd92` sur `dev` (annonce : stories #656). Tout est AJOUT : aucune route, aucun champ, aucun
  topic ne change de forme.
  - **Catalogue** (`DROITS_HORS_JETON`) : `commande:parametres:modifier` (demande de D, D-1053-7) et les neuf droits du
    manifeste `comptabilite` (`comptabilite:dossier:consulter`, `:exercice:ouvrir`, `:journal:administrer`,
    `:ecriture:saisir`, `:ecriture:valider`, `:tiers:administrer`, `:lettrage:realiser`, `:exercice:cloturer`,
    `:piste:consulter`). 152 codes en tout (24 du jeton, 128 hors du jeton). **Jamais dans `perms[]`** : la borne du
    jeton ne bouge pas (17 + 24 = 41 ≤ 44).
  - **Servis par** `GET /api/v1/moi/droits`, dans `droitsHorsJeton` (contrat `moi-droits` 1.1.0, inchangé). Les droits
    de tenant effectifs restent `droits ∪ droitsHorsJeton`.
  - **Attributions par défaut** :
    - `CAB_ASSOCIE` (rôle par défaut du `TENANT_ADMIN` d'un cabinet) : les neuf `comptabilite:*` ;
    - `CAB_COLLABORATEUR` (rôle par défaut du `TENANT_USER`) : `dossier:consulter`, `ecriture:saisir`,
      `ecriture:valider`, `tiers:administrer`, `lettrage:realiser`, `piste:consulter` (ni ouvrir, ni arrêter le plan
      de journaux, ni clore : D-971-2) ;
    - `DIST_DG` et `DIST_ADMIN` : `commande:parametres:modifier` (D-971-3). Aucun autre rôle.
  - **Pas d'avance de `dv`** à la livraison (D-949-3) : les caches `(membre, organisation, dv)` des services voient les
    droits neufs à leur terme (60 s au plus). Le jeton ne change pas.
  - **`identity.droits.changed@1` ne change pas** : il ne porte aucun droit (D-949-4) ; schéma non touché, rien à
    enregistrer au registre.
  - **Pour D** : `PUT /api/v1/commande/parametres` passe pour un DG ou un `DIST_ADMIN` dès le déploiement d'auth (cache
    compris). **Pour la comptabilité (B)** : sa garde lit déjà `droits ∪ droitsHorsJeton` (D-961-7) ; rien n'y change.
    Un rôle personnalisé ou une surcharge peuvent désormais composer ces dix droits (module souscrit exigé, STORY-167).

- **2026-11-17, STORY-966 — le grand livre, annoncé AVANT la fusion du code** (`prospera-comptabilite-service`,
  EPIC-114 ; fiche `stories/STORY-966.md`, D-966-1 → 11). **Fusionné le 17/11** : comptabilite #6, `7fed6ce` sur
  `dev` (annonce : stories #652). Tout est AJOUT : rien d'existant ne change de forme.
  - **Routes neuves** (sous `/api/v1/dossiers/{d}/exercices/{e}`), droit **`comptabilite:dossier:consulter`** (déjà
    déclaré au manifeste depuis 958 : aucun droit neuf ; lu par `/moi/droits`, `droits ∪ droitsHorsJeton`), au
    manifeste en `routesLectureSeule` :
    - `GET …/grand-livre?du=&au=&devise=&apres=&limite=` → les comptes mouvementés de la période : `{ dossierId,
      exerciceId, exercice: { debut, fin }, periode: { du, au }, devise, brouillardsDansLaPeriode, comptes: [{ compte,
      soldeOuverture: { soldeDebiteur, soldeCrediteur }, aNouveaux: { debit, credit }, mouvements: { debit, credit },
      soldeCloture: { soldeDebiteur, soldeCrediteur }, nombreDeLignes }], totaux: { soldeOuverture, aNouveaux,
      mouvements, soldeCloture, equilibre }, nombreDeComptes, suivant }` (comptes en ordre de points de code, curseur =
      dernier compte rendu, `limite` 1 → 1 000, 500 par défaut) ;
    - `GET …/grand-livre/comptes/{compte}?du=&au=&devise=&apres=&limite=` → `{ dossierId, exerciceId, compte, exercice,
      periode, devise, soldeOuverture, totaux: { debit, credit }, soldeCloture, nombreDeMouvements, reporte, mouvements:
      [{ ecritureId, numero, journal, dateEcriture, ligne, libelle, libelleEcriture, pieceId, debit, credit,
      soldeDebiteur, soldeCrediteur, contrePasse? }], suivant }` (ordre : date, journal, numéro définitif, ligne ;
      curseur opaque ; `limite` 1 → 1 000, 200 par défaut).
  - **Sémantique** : seules les écritures `VALIDEE` (contre-passations comprises) ; `du` et `au` inclusifs, par défaut
    les bornes de l'exercice ; solde d'ouverture = cumul avant `du` dans l'exercice ; montants entiers en unité mineure
    (nombres JSON), sommés exactement ; soldes en deux colonnes (`soldeDebiteur`, `soldeCrediteur`) comme le contrat
    canonique de balance ; à-nouveaux = journaux de nature `A_NOUVEAUX` du plan arrêté.
  - **Refus nommés neufs** : 422 `PERIODE_HORS_EXERCICE` (`details.du`, `au`, `debut`, `fin`), `PERIODE_INVALIDE`
    (`details.du`, `au`), `MONTANT_HORS_BORNE` (`details.quoi`, `valeur` en chaîne) ; 409 `DEVISE_A_PRECISER`
    (`details.devises`) ; 400 `COMPTE_MALFORME`, `CURSEUR_INVALIDE`. Existants : 409 `EXERCICE_TENU_AUX_CAHIERS`, 404
    `EXERCICE_NON_OUVERT`, `EXERCICE_INTROUVABLE`, 403 `DROIT_INSUFFISANT`.
  - **Base** : index neuf `grand_livre_par_compte` sur `ecritures`. **Manifeste** (`manifestes/comptabilite.manifest.ts`,
    amendé dans cette PR) : les deux routes en `routesLectureSeule`, commentaire des droits et du grand livre.
  - Aucun topic, aucun schéma au registre, aucune variable. **Pour A** (relecture) : la forme de la liste des comptes
    est celle dont 967 dérivera `balance.submitted` (origine `comptabilite`) ; rien n'est publié par 966.

- **2026-11-17, STORY-965 — la Créance (2) : `paiement.creance.changed@1`, le crédit du tiers et ses compteurs,
  annoncé AVANT la fusion du code** (`prospera-paiement-service`, EPIC-231 ; fiche `stories/STORY-965.md`,
  D-965-1 → 12). **Fusionné le 17/11** : paiement #123, `96c385f` → `ad35786` sur `dev` (annonce : stories #648).
  Sujet `paiement.creance.changed-value` enregistré (id 1, BACKWARD) sur le Karapace de la pile de preuve. Tout est
  AJOUT : rien d'existant ne change de forme.
  - **Topic neuf `paiement.creance.changed`** (contrat `@1`, `schemaVersion: 1`), producteur unique
    `paiement-service`, par son outbox, **dans la transaction de chaque changement** d'une Créance à source du
    périmètre `SOCIETE` : ouverture (`OUVERTURE`), encaissement constaté (`ENCAISSEMENT`), déclaré (`DECLARATION`),
    validé (`VALIDATION`), affecté (`AFFECTATION`), contre-passé (`CONTRE_PASSATION`), clôture (`CLOTURE`).
    **Clé de partition : `orgId`.** Schéma au registre Karapace, sujet `paiement.creance.changed-value`,
    compatibilité **BACKWARD**, modèle fermé (`contrat/schemas/paiement.creance.changed.json`).
  - **Charge (état absolu, tout requis)** : enveloppe `schemaVersion`, `eventId`, `orgId`, `occurredAt` ; puis
    `organisationId`, `creanceId` (= `<source>:<sourceId>`, K-7), `cleRegistre` (l'`id` de `GET /creances/{id}`),
    `revision` (entier ≥ 1, strictement croissant par Créance, donné par la base), `cause`, `source`, `sourceId`,
    `tiersId`, `perimetre` (`SOCIETE`), `livraisonId` (ou `null`), `devise`, `statut` (`OUVERTE` | `CLOTUREE`),
    `montantOrigineMineur`, `confirmeMineur`, `montantDeclareMineur`, `annuleMineur`, `restantCertainMineur`,
    `restantAfficheMineur`, `montantExigibleMineur` (= le certain), `tropPercuMineur`, `echeanceLe` (`AAAA-MM-JJ`),
    `lueLe` (ISO). Montants entiers en unité mineure.
  - **Écarts à ce que D attendait** (« → B, ce que la bibliothèque d'encours lit ») : aucun pour `FaitCreance`
    (mêmes noms, révision, deux restants). **`paiement.credit-tiers.changed@1` n'est PAS publié par 965** : le crédit
    du tiers de cette version, ce sont les trop-perçus, portés par `tropPercuMineur` (D-965-6). Une Créance du
    périmètre d'un freelance ne publie rien sur ce topic (amendement §1.2).
  - **Route neuve** `GET /api/v1/creances/tiers/{tiersId}/compteurs?perimetre=SOCIETE|FREELANCE:<id>`, droit
    **`paiement:creance:consulter`, lu hors du jeton** (`GET /moi/droits`, `droits ∪ droitsHorsJeton`, cache
    `(membre, organisation, dv)` 60 s), garde du module → `{ tiersId, perimetre, le, parDevise: [{ devise,
    nombreDeCreancesOuvertes, nombreDeCreancesEchues, restantCertainMineur, restantAfficheMineur, echuCertainMineur,
    plusAncienneEcheance, retardMaxJours, creditDuTiersMineur, versionEncours }] }`, calculé par `encours@1` (copie à
    l'octet de `encours-v1`), sans encours (l'engagement est à `commande`). Refus : 400 `CREANCE_INVALIDE`
    (`tiersId`), 400 de validation (`perimetre`), 403 `PAIEMENT_NOT_ENTITLED`, 403 `PERMISSION_DENIED`
    (`details.droit`), 503 `DROITS_INDISPONIBLES`.
  - **Collection neuve** `etats_de_creance` (le dernier état publié, la révision). **Variables neuves, facultatives** :
    `AUTH_SERVICE_URL` (forme `http://auth-service:3001/api/v1` ; absente, la route ferme en 503),
    `AUTH_SERVICE_TIMEOUT_MS` (3 000). **Manifeste** (`manifestes/paiement.manifest.ts`, amendé dans cette PR) : la
    route en `routesLectureSeule`.
  - **Pour `catalogue-faits@1` (D)** : `paiement.creance.changed@1` y est déjà ; rien à demander.

- **2026-11-17, STORY-964 — la validation inaltérable, annoncé AVANT la fusion du code** (`prospera-comptabilite-service`,
  EPIC-113 et 120 ; fiche `stories/STORY-964.md`, D-964-1 → 9). **Fusionné le 17/11** : comptabilite #5, `92f8c53` sur
  `dev` (annonce : stories #640). Tout est AJOUT, sauf un champ de la vue d'une écriture
  qui devient facultatif (`numeroProvisoire`, absent d'une contre-passation) ; aucun client ne lit encore ces routes.
  - **Routes neuves** (sous `/api/v1/dossiers/{d}/exercices/{e}`) :
    - `POST …/ecritures/{id}/validation`, droit `comptabilite:ecriture:valider`, corps vide : brouillard → définitif,
      numéro `VE-000001` continu par journal et par exercice, émis dans la transaction de la validation. 201, puis 200
      au rejeu (rien d'écrit) ;
    - `POST …/ecritures/{id}/contre-passation`, droit `comptabilite:ecriture:valider`, corps `{ dateEcriture, motif }`
      → 201, l'écriture inverse, née validée, numérotée, liée (`contrePasse`) ;
    - `PUT …/ecritures/{id}` (corps de la saisie sans `journal`) et `DELETE …/ecritures/{id}` (204), droit
      `comptabilite:ecriture:saisir` : corriger et abandonner un BROUILLARD ;
    - `GET …/piste/verification`, droit `comptabilite:piste:consulter` → `{ dossierId, exerciceId, intacte, entrees,
      tete: { rang, empreinte } | null, rupture?: { rang, motif, entreeId? }, verifieeLe }`. Motifs :
      `ENTREE_HORS_CHAINE`, `RANG_INATTENDU`, `EMPREINTE_ALTEREE`, `MAILLON_ROMPU`, `TETE_DISCORDANTE`. Au manifeste en
      `routesLectureSeule`.
  - **Vue d'une écriture** : `statut` admet `VALIDEE` ; champs facultatifs neufs `numero`, `valideePar`, `valideeLe`,
    `corrigeePar`, `corrigeeLe`, `contrePasse: { ecritureId, numero }`, `contrePasseePar: { ecritureId, numero }`.
    `numeroProvisoire` devient facultatif (absent d'une contre-passation). La liste trie par journal, puis brouillards,
    puis numéro définitif.
  - **Refus nommés neufs** : 409 `ECRITURE_VALIDEE_INALTERABLE` (`details.numero`), `ECRITURE_NON_VALIDEE`
    (`details.statut`), `ECRITURE_DEJA_CONTREPASSEE` (`details.contrePassation`, `numero`),
    `CONTREPASSATION_NON_CONTREPASSABLE` (`details.contrePasse`) ; 422 `DATE_ANTERIEURE_A_L_ORIGINALE`
    (`details.date`, `dateOriginale`).
  - **Piste** : actes neufs `ECRITURE_VALIDEE`, `ECRITURE_CONTREPASSEE`, `ECRITURE_CORRIGEE`, `ECRITURE_ABANDONNEE` ;
    champs neufs sur chaque entrée : `rang` (continu par exercice), `empreintePrecedente`, `empreinte` (SHA-256 hex de
    la forme canonique, version 1). Collection neuve `chaines_de_piste` (la tête de chaque exercice).
  - **Base** : l'index `un_numero_provisoire_par_journal` devient `un_numero_provisoire_par_journal_v2` (partiel) ;
    index neufs `un_numero_definitif_par_journal`, `une_contre_passation_par_ecriture`, `un_rang_par_exercice`.
  - **Manifeste** (`manifestes/comptabilite.manifest.ts`, amendé dans cette PR) : la route de vérification en
    `routesLectureSeule` ; commentaire des droits (pas de séparation des pouvoirs au niveau de l'acteur, D-964-7) et de
    l'inaltérabilité.
  - Aucun topic, aucun schéma au registre, aucune variable.

- **2026-11-17, STORY-963 — la Créance (1), annoncé AVANT la fusion du code** (`prospera-paiement-service`, EPIC-231 ;
  fiche `stories/STORY-963.md`, D-963-1 → 12). **Fusionné le 17/11** : paiement #122, `716059c` sur `dev` (annonce :
  stories #633). Tout est AJOUT : rien d'existant ne change de forme.
  - **Route neuve** `PUT /api/v1/creances/sources/{source}/{sourceId}`, droit `paiement:demande:emettre` (dans le
    jeton), garde du module (pas une surface plateforme). Corps : `{ tiersId, perimetre: SOCIETE | FREELANCE:<id>,
    montantOrigineMineur (entier > 0, unité mineure), devise, echeanceLe: AAAA-MM-JJ, libelle, livraisonId?, payeur? }`.
    201 (née) ou 200 (rejeu, rien d'écrit) → la vue d'une créance. Clé : `(source, sourceId)`, `sourceId` =
    identifiant interne `[A-Za-z0-9_-]{1,64}` ; l'`id` de la créance est `<orgId>|FACTURATION|FACTURE:<SOURCEID>`.
  - **Refus nommés neufs** : 422 `SOURCE_DE_CREANCE_NON_SERVIE` (`details.source` ; `RELEVE_VENTE_COMPTE`,
    `ECHEANCE_DE_PRET`, `PRIME`) ; 409 `CREANCE_SOURCE_EN_CONFLIT` (`details.champ` : `source`, `sourceId`, `tiersId`,
    `perimetre`). `CREANCE_INVALIDE` (400) couvre aussi `source`, `sourceId`, `tiersId`, `perimetre`, `livraisonId`,
    `echeanceLe`, `rattachement`.
  - **`GET /api/v1/creances`** : filtres facultatifs `source`, `sourceId`, `tiersId`, `perimetre` (égalités exactes).
  - **Vue d'une créance** (toutes les routes qui la rendent) : champs facultatifs `source`, `sourceId`, `tiersId`,
    `perimetre`, `livraisonId`, absents pour une créance sans source.
  - **`paiement.creance.materialisee`** (topic JSON, sans registre) : mêmes champs facultatifs, ajoutés quand la Créance
    a une source. La piste (`CREANCE_MATERIALISEE`) les reçoit aussi.
  - Aucun topic neuf, aucun schéma au registre, aucune variable, aucun amendement du manifeste (la route de lecture
    `GET /api/v1/creances` y est déjà). `paiement.creance.changed@1` : STORY-965.

- **2026-11-17, STORY-962 — l'écriture en brouillard, annoncé AVANT la fusion du code** (`prospera-comptabilite-service`,
  EPIC-113 ; fiche `stories/STORY-962.md`, D-962-1 → 10). **Fusionné le 17/11** : comptabilite #4, `ce22d81` sur
  `dev` (annonce : stories #623). Tout est AJOUT : rien d'existant ne change de forme.
  - **Route neuve** `POST /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/ecritures`, droit
    `comptabilite:ecriture:saisir` (lu par `/moi/droits`). Corps : `{ journal, dateEcriture: AAAA-MM-JJ, libelle,
    pieceId, devise: XOF|XAF, lignes: [{ compte, libelle?, debit, credit }] (2 à 500), proposition? }`. **Montants :
    entiers en unité mineure** (comme `balance.submitted` v1 et paiement), jamais un flottant.
    201 → `{ id, dossierId, exerciceId, journal, statut: BROUILLARD, numeroProvisoire: VE-BR-000001, dateEcriture,
    libelle, devise, lignes, totalDebit, totalCredit, pieceJustificative: { pieceId, documentId, type, verifieeLe },
    saisiePar, saisieLe, provenance }`.
  - **Routes neuves de lecture** : `GET …/ecritures?journal=` et `GET …/ecritures/{ecritureId}`, ouvertes à tout
    membre dont la portée couvre le dossier ; au manifeste en `routesLectureSeule`.
  - **Refus nommés neufs** : 422 `PIECE_DESEQUILIBREE` (`details.totalDebit`, `totalCredit`, `ecart`),
    `LIGNE_SANS_MONTANT`, `LIGNE_DEBIT_ET_CREDIT` (`details.ligne`, `compte`), `PIECE_HORS_BORNE`,
    `DATE_HORS_EXERCICE` (`details.date`, `debut`, `fin`), `PIECE_JUSTIFICATIVE_INCONNUE` (`details.pieceId`) ;
    404 `ECRITURE_INTROUVABLE` ; 503 `DOCUMENTS_INDISPONIBLES`. Un `details` peut porter des nombres.
  - **Numérotation** : un brouillard prend un numéro PROVISOIRE (`<code>-BR-000001`, série à part par journal et par
    exercice, dans la transaction de la saisie) ; le numéro définitif viendra à la validation (STORY-964, D-962-1).
  - **Piste** : acte neuf `ECRITURE_SAISIE`, avec sa provenance (Q3).
  - **Lu chez C** (`document-service`, **sans rien lui demander de changer**) : `GET /api/v1/dossiers/{dossierId}/pieces?pieceId=`,
    avec le jeton du membre, borné à 3 s (D-962-4).
  - **Lu chez B (auth)** : le claim `dv` du jeton, qui clé le cache des droits `(membre, organisation, dv)` (D-962-5).
  - Variable neuve, requise : `DOCUMENT_SERVICE_URL`. Aucun topic, aucun schéma au registre.

- **2026-11-17, STORY-961 — le plan de journaux, annoncé AVANT la fusion du code** (`prospera-comptabilite-service`,
  EPIC-112 ; fiche `stories/STORY-961.md`, D-961-1 → 7). **Fusionné le 17/11** : comptabilite #3, `acafd6f` sur
  `dev` (annonce : stories #621). Tout est AJOUT : rien d'existant ne change de forme.
  - **Route neuve** : `GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/journaux` → `{ dossierId, exerciceId,
    referentiel, versionDuPlan, arreteLe, journaux: [{ code, libelle, nature, dernierNumero }] }`. Ouverte à tout
    membre dont la portée couvre le dossier ; au manifeste en `routesLectureSeule`.
  - **Le plan** est déclaré par référentiel (`plans-de-journaux@1`, donnée du service : SN, SMT, SFD-BCEAO, CIMA ;
    six natures `ACHATS`, `VENTES`, `BANQUE`, `CAISSE`, `OPERATIONS_DIVERSES`, `A_NOUVEAUX` ; codes `AC`, `VE`, `BQ`,
    `CA`, `OD`, `AN`). Il est arrêté pour l'exercice à son ouverture au JOURNAL, dans la transaction de la tenue.
  - **Refus nommés neufs** : 409 `EXERCICE_TENU_AUX_CAHIERS` (`details.tenue`), 409 `PLAN_DE_JOURNAUX_ABSENT`,
    404 `JOURNAL_INCONNU` (numérotation, pour 962).
  - **Piste** : l'entrée `EXERCICE_OUVERT` d'une ouverture au journal reçoit `donnees.referentiel` et
    `donnees.planDeJournaux` (`<référentiel>@<version>`).
  - **Numérotation** : `series-v1` de `prospera-plateforme` (dossier de D), copiée à l'octet, une série par journal et
    par exercice, numéro émis dans la transaction de l'acte. Aucune route ne l'expose avant 962.
  - **Lu chez B (auth)** : `droitsHorsJeton` de `GET /moi/droits` (contrat 1.1.0) ; la garde lit désormais
    `droits ∪ droitsHorsJeton`.
  - Aucun topic, aucun schéma au registre.

- **2026-11-17, STORY-960 — les 15 rôles du distributeur dans auth, annoncé AVANT la fusion du code**
  (`prospera-auth-service`, EPIC-223 ; fiche `stories/STORY-960.md`, D-960-1 → 12). **Fusionné le 17/11** : auth #42,
  `cf8e001` et `8d48710` sur `dev` (annonce : stories #616) ; `identity.droits.changed-value` version 2 au registre.
  Tout est AJOUT ; deux rôles du socle perdent ou gagnent des droits (ci-dessous).
  - **Rôles** : les 15 rôles `DIST_*` reçoivent la table de l'annexe B.2 du PRD distributeur (131 droits). Aucun rôle
    n'est plus « en attente de module » (ils passent `partiel`). **Changements de droits existants** : `DIST_ADMIN`
    perd `paiement:journal:consulter` et `notification:modele:rediger` ; `DIST_COMPTABLE` déclare, valide et annule
    (cumul signalé ; paiement refuse toujours de valider sa propre déclaration) ; `DIST_SUPERVISEUR` valide les
    encaissements (remises d'espèces). Attribuer `DIST_DG` ou `DIST_DAF` est réservé au dirigeant (ils portent
    `reprise:lot:valider`, 403 `VALIDATION_DE_REPRISE_RESERVEE_AU_DG`).
  - **Catalogue de tenant : 24 → 142 codes.** Les 118 nouveaux sont **hors du jeton** : jamais dans `perms[]`. Le
    jeton reste borné à ses 24 droits (17 + 24 = 41 ≤ 44). `support-client:*` n'y est pas.
  - **`GET /api/v1/moi/droits`** (contrat `moi-droits.openapi.json` 1.1.0) : champ AJOUTÉ `droitsHorsJeton`
    (tableau trié). `droits ∪ droitsPlateforme` reste exactement le `perms[]` du jeton ; **les droits de tenant
    effectifs sont `droits ∪ droitsHorsJeton`**. Pour un lecteur, absent = `[]`.
  - **Jeton d'accès** : claim AJOUTÉ `roleMetier` (code du rôle métier effectif, absent sans rôle). `roles` ne change
    pas.
  - **`identity.droits.changed@1`** : propriété AJOUTÉE, facultative, `roleMetierAttribue` (chaîne ou `null`, 64
    caractères au plus), sujet `identity.droits.changed-value` en **BACKWARD** au registre.
  - **Refus NOUVEAU** : 422 `DONNEE_PRIVEE_HORS_DU_ROLE` (`permissions`) sur la surcharge d'un rôle du socle qui
    gagnerait une donnée privée interdite (rémunérations, commissions, prix d'achat, marge : D-960-4). La résolution
    les retire aussi du jeton et de `/moi/droits`.
  - **Écritures de rôle** : `permissions`, `ajouts`, `retraits` acceptent 256 codes au plus (au lieu de 44).

- **2026-11-17, STORY-959 — les exercices et la tenue, annoncé AVANT la fusion du code**
  (`prospera-comptabilite-service`). **Fusionné le 17/11** : comptabilite #2, `a8784cb` sur `dev` (annonce : stories
  #609). Tout est AJOUT : rien d'existant ne change de forme.
  - **Trois routes neuves** :
    - `POST /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/ouverture`, corps `{ tenue: CAHIERS|JOURNAL,
      proposition? }`. 201 à l'ouverture ; 200 si la même tenue est déjà choisie (rien n'est écrit). Droit exigé :
      `comptabilite:exercice:ouvrir`, lu par `GET /moi/droits` d'auth-service avec le jeton du membre.
    - `GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/tenue` : la tenue de l'exercice.
    - `GET /api/v1/dossiers/{dossierId}/tenues` : les tenues du dossier, du plus récent au plus ancien.
    - Réponse : `{ dossierId, exerciceId, tenue, debutExercice, precedente?: { exerciceId, tenue }, bascule,
      ouvertPar, ouvertLe }`.
  - **Refus nommés neufs** :
    - 409 `TENUE_EXCLUSIVE` (`details.tenueExistante`, `details.tenueDemandee`) ;
    - 409 `EXERCICE_CLOS` (`details.statut`) ;
    - 404 `EXERCICE_NON_OUVERT` ;
    - 403 `DROIT_INSUFFISANT` (`details.droit`) ;
    - 503 `DROITS_INDISPONIBLES`.
    Les refus portent désormais un `details` facultatif (ajout).
  - **Manifeste amendé** (`manifestes/comptabilite.manifest.ts`, copie à l'octet dans le service) :
    - les deux lectures entrent dans `routesLectureSeule` ;
    - le commentaire des droits dit qu'ils se lisent par `/moi/droits`.
  - **Ce que le service lit chez B (auth)** : `GET /api/v1/moi/droits?organisationId=` → `droits` (tableau de
    chaînes), avec le jeton du membre. Variable neuve, requise : `AUTH_SERVICE_URL`.
  - **Pas encore** : aucun topic produit, aucun schéma au registre (D-959-5). `comptabilite:*` n'est attribué à aucun
    rôle dans auth-service. En réel, l'ouverture répond donc 403 `DROIT_INSUFFISANT` jusqu'à ce qu'il le soit
    (D-959-4).

- **2026-11-17, STORY-958 — un module NEUF, `comptabilite`, annoncé AVANT la fusion du code**
  (`prospera-comptabilite-service`, dépôt neuf). **Fusionné le 17/11** : comptabilite #1, `8f36ef9` sur `dev`
  (annonce : stories #604). Tout est AJOUT : rien d'existant ne change.
  - **Manifeste neuf** : `manifestes/comptabilite.manifest.ts` (code `comptabilite`, sans numéro M ; copie à l'octet
    dans le service, `src/module.manifest.ts`). Neuf droits `comptabilite:*` **déclarés, pas encore attribuables**
    (borne du jeton, jusqu'à l'étape 4 de l'ADR « droits hors du jeton »). Le catalogue ne le connaît pas encore : tant
    qu'il ne l'a pas, le module se lit `NON_INSTALLE` et la garde refuse tout (fermé). Le porter au catalogue est une
    story de B (« Pour la suite » de la fiche 958).
  - **Topic consommé, existant** : `etat-publie.changed.reel` (ou `.essai`, selon `KAFKA_ESPACE`), groupe neuf
    `comptabilite-etat-publie`, au contrat figé `contrat-etat-publie-v1`. **Aucun topic produit, aucun schéma au
    registre** : le premier fait (exercice, STORY-959) sera annoncé ici avant sa fusion.
  - **Route neuve** : `GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/referentiel` → `{ dossierId,
    exerciceId, referentiel: SN|SMT|SFD-BCEAO|CIMA, famille: SYSCOHADA|SFD-BCEAO|CIMA, systemeComptable?, herite,
    exercice }`. Refus nommés : 403 `EMAIL_NOT_VERIFIED`, `COMPTABILITE_NOT_ENTITLED`, `ABONNEMENT_EXPIRE`,
    `KYC_NOT_APPROVED` (relayé) ; 404 `DOSSIER_INTROUVABLE` (hors portée compris), `EXERCICE_INTROUVABLE` ; 400
    `IDENTIFIANT_MALFORME` ; 409 `REFERENTIEL_NON_DECIDE`, `REFERENTIEL_INCONNU` ; 503 `DOSSIER_SERVICE_INDISPONIBLE`.
  - **Ce que le service lit chez A** (dossier-service, sans rien lui demander de changer) : `GET /dossiers/{id}`
    (`id`, `orgId`, `referentielComptable`) et `GET /dossiers/{id}/axes?exerciceId=` (`effectifs.decision.
    systemeComptable`, `effectifs.herite`, `effectifs.exercice`), **avec le jeton du membre** : la portée de
    dossier-service s'applique. Un renommage de ces champs casserait la comptabilité : à annoncer à B.
  - **Port** : 3420 (3417 et 3418 sont à l'IA commune, 3419 à `reseau-service`).

- **2026-11-17, STORY-957 — aucun contrat ne change** (notification, paiement, catalogue). Mêmes topics, mêmes
  groupes, mêmes routes ; `/health` garde sa forme. Seul le texte du message `down` du contrôle Kafka est nouveau
  (« broker muet après 5000 ms (connexion ou métadonnées) »). Effet visible : Kafka arrêté, `/health` répond en
  5,3 s au plus en régime, au lieu de 7,8 s ou plus. Kafka revenu, notification et paiement retrouvent leurs groupes
  sans redémarrage.

- **2026-11-17, STORY-956 — `kit-cible` 1.0.1, annoncé AVANT la fusion** (`prospera-plateforme`, étiquette
  `kit-cible-v1.0.1`). **Fusionné le 17/11** : plateforme #22, `189183f` sur `dev`, étiquette posée et poussée. Il corrige D1, D2 et D3 de la relecture de A
  (`coordination/relecture-kit-cible-1.0.0-groupe-A.md`). **Pour A (Dev A, `pdv`), C, D-1055 et tout module cible :
  prendre la 1.0.1, jamais la 1.0.0** : la 1.0.0 perd une ligne en silence quand une clé figure deux fois dans un lot.
  - **Contrat `refus-reprise@1`** : un code de requête **ajouté**, `CLE_EN_DOUBLE` (422). Il refuse toute la requête
    quand une clé d'origine ou un alias est porté par deux lignes, avec le même corps en `SIMULER` et en `APPLIQUER`,
    et `erreurs` nomme les lignes fautives. `code` est un motif, pas une liste fermée : c'est un ajout. La description
    des 422 de `reprise-cible.openapi.json` est complétée. Rien n'est retiré ni renommé, et `reponse-reprise@1` ne
    change pas.
  - **Comportements qui se resserrent** (les contrats ne changent pas, les bornes y étaient déjà) :
    - un montant de `montantsRequis` absent et non marqué dans `montantsASaisir`, ou un état de `champEtat` hors de
      `etats`, donne 422 `SCHEMA_NON_CONFORME` sur toute la requête ;
    - un `etatRetenu` hors de `etats` rendu par le `juger` d'un module donne `REFUSE` / `REFUSE_PAR_LA_CIBLE` ;
    - `message` est borné à 1 024, `erreurs[].message` à 512, `chemin` à 256 et `raison` à 512 (texte coupé par « … ») ;
    - au démarrage, un montant requis déclaré `required` dans le schéma est refusé (`DeclarationInvalide`).
  - **La suite de conformité** (`casDeConformite`) gagne des cas : clé en double, textes bornés, cloisonnement,
    atomicité, `rattacherA`, `controles`, montant requis, saisie refusée, circuit, régime non admis.
    - **Le banc doit désormais fournir `panne`** (`new PanneDeConformite()`, exportée par `conformite.ts`) et en
      envelopper **chaque** raccord de sa cible (`panne.envelopper(raccord)`). Sans elle, le cas d'atomicité échoue.
    - Deux entrées facultatives du profil : `circuit` et `regimeNonAdmis`. `casSansObjet` les nomme quand elles
      manquent.
    - Aucun module n'a encore embarqué la 1.0.0.

- **2026-11-16, STORY-953 — les contrats de l'essai prospect (plateforme, étiquette `contrats-instance-v1`) et leur
  usage par le catalogue, annoncés AVANT la fusion.** Tout est AJOUT : rien d'existant ne change de forme. **Jalon du
  14/12 (EPIC-147) : contrat du jeu de démonstration publié.**
  - **Plateforme, `contrats/instance/`** (générés par `npm run contrats:instance`), pour **tout groupe qui écrit un
    module** (A, C, D) :
    - `jeu-demonstration@1` : un jeu est un dossier, `jeu.json` et ses fichiers de données. Le `jeu.json` porte le
      code, la version, la verticale et un générateur à graine fixe éventuel. Il a une part par module, dans l'ordre
      d'import, et, par objet, un fichier (un tableau JSON), son nombre d'enregistrements et son sha256.
      `npm run jeu:verifier -- <dossier>` le vérifie avant livraison. Jeu témoin de B : `jeux-demonstration/temoin/`.
    - `import-c13-demande@1` et `-reponse@1` : la forme GÉNÉRIQUE de `POST /api/v1/instance/<code>/{organisationId}/import`
      (la route `routesInstance.import` du manifeste). Un lot porte les enregistrements d'**un** objet. Il est
      idempotent sur `idempotence` : `IMPORTE`, puis `DEJA_IMPORTE` au rejeu. `source` vaut `JEU_DEMONSTRATION`
      (avec `jeu`) ou `DOSSIER_INSTALLATION`.
    - `effacement-c13-demande@1` et `-accuse@1` : la forme GÉNÉRIQUE de
      `POST /api/v1/instance/<code>/{organisationId}/effacement` (`routesInstance.effacement`). Le module efface tout
      ce qu'il tient de l'organisation dans l'espace servi, puis accuse : `EFFACE`, ou `DEJA_EFFACE` au rejeu. Tout
      autre statut ou un corps hors contrat n'est PAS un effacement.
    - `certificat-effacement@1` : la charge du JWS `prospera-certificat-effacement+jws`, signé par une clé d'usage
      `centrale`, audience `prospect`. Il donne chaque propriétaire et son accusé (`EFFACE`, `DEJA_EFFACE`, ou
      `SANS_ROUTE` s'il ne déclare aucune route), et la date d'expiration de la dernière sauvegarde.
      `@prospera/signature` reconnaît ce `typ` (ajout à `SIGNATAIRE_DE`).
    - `instance-c13.openapi.json` : les deux routes génériques.
  - **Catalogue (`contrat/essai-prospect.openapi.json`, ajouts facultatifs)** :
    - `POST /api/instance/v1/essais` accepte `jeuDemonstration: { code, version }`. Un jeu inconnu rend
      **422 `JEU_DEMONSTRATION_INCONNU`**.
    - L'essai porte `jeu` (code, version, état d'import par part : `A_IMPORTER`, `IMPORTE`, `NON_IMPORTE` et sa
      raison) et `effaceLe`. Son `statut` gagne **`EFFACE`** (lecteur tolérant : une valeur de plus).
    - Routes nouvelles :
      - `POST …/essais/{organisationId}/jeu-demonstration` : rejouer l'import ;
      - `POST` et `GET …/essais/{organisationId}/effacement` : le plan, les accusés et le certificat. Refus :
        **409 `EFFACEMENT_PREMATURE`** avant `effacementLe`, `ESSAI_SIGNE`, `ESSAI_SANS_JEU`, `ESSAI_EFFACE`, 404
        `EFFACEMENT_INCONNU`.
    - L'effacement part **seul** à `effacementLe` (file BullMQ `effacements-d-essai`). Une fois effacée,
      l'organisation voit ses modules `DESINSTALLE` dans l'espace d'essai.
    - Configuration nouvelle : `JEUX_DEMONSTRATION_DIR` (le jeu témoin est dans l'image), `JEUX_DEMONSTRATION_LOT`,
      `EFFACEMENT_KID`, `EFFACEMENT_CLE_PRIVEE_JWK`, `EFFACEMENT_CERTIFICAT_DE_CLE`,
      `EFFACEMENT_RETENTION_SAUVEGARDES_JOURS` (92 par défaut). Sans clé, ou avec une clé hors de sa validité,
      l'organisation est effacée mais le certificat attend (`CLE_DE_SIGNATURE_ABSENTE`,
      `CLE_DE_SIGNATURE_HORS_VALIDITE`).
  - **Pour A, C et D** : chaque module de démo (EPIC-160) sert ces deux routes C13 à ses chemins déclarés, et livre son
    jeu au format `jeu-demonstration@1`. Voir « Demandes aux autres groupes ».

- **2026-11-16, STORY-951 — essai ou réel (catalogue #56, `8f3e321`), annoncé AVANT la fusion.** Tout est AJOUT :
  rien d'existant ne change de forme. Contrat : `platform-catalog-service/contrat/mise-en-service.openapi.json`.
  - **Routes nouvelles** (service `/api/v1`, public `/api/instance/v1`) :
    - `POST /sorties-essai/{organisationId}/verifier` `{ module, destination: { type, adresse } }` : 200
      `{ autorisee: true, motif: REEL | LISTE_BLANCHE }`, ou **403 `ECRITURE_REELLE_DEPUIS_ESSAI`** (avec
      `interceptionId`), journalisé ; jeton du membre ou identité de service, limité à l'organisation ;
    - `GET|POST /sorties-essai/liste-blanche`, `DELETE /sorties-essai/liste-blanche/{id}`,
      `GET /sorties-essai/{organisationId}/interceptions` (console) ;
    - `POST|GET /mises-en-service/{organisationId}` (`entitlement:grant` / `org:read`) : 201, puis 200 au rejeu ;
      refus **409** `MISE_EN_SERVICE_HORS_DU_REEL`, `MISE_EN_SERVICE_MODULE_NON_INSTALLE` (`modules`),
      `MISE_EN_SERVICE_REPRISE_D_ABORD`, **`MISE_EN_SERVICE_SANS_FEU_VERT`** (`modules` :
      `{ module, etat, epoque, numero }`), **503** `VERIFICATION_DONNEES_IMPORTEES_NON_EXECUTEE` (`raison`).
  - **Topic nouveau, produit** : `reception-definitive.enregistree` (AD-17), clé `organisationId`, schéma
    `contrat/schemas/reception-definitive.enregistree.json` (fermé ; registre au prochain `schemas:enregistrer`).
    Consommateur prévu : reprise-service.
  - **Topic nouveau, consommé** (réel seulement) : `reprise.feu-vert.changed`, groupe `platform-catalog-feux-verts`,
    lu au contrat publié par la plateforme (`kit-cible-v1.0.0`).
  - **La partie A appelle la Reprise** : `POST /api/v1/instance/reprise/{org}/verifications/donnees-importees`, à
    l'adresse du module `reprise` (`INSTALLATION_SERVICES`), sous `INSTALLATION_JETON_SERVICE`.
  - **Pour tout module qui écrit vers l'extérieur** (notification : courriels et SMS ; paiement ; Connecteurs ;
    C : sinistres, liaison-assureur) : dans l'espace d'essai, appeler `verifier` avant chaque envoi, et ne pas envoyer
    sur un 403. Rien n'est imposé aujourd'hui (aucun module n'est encore déployé en essai) ; chaque groupe le branchera
    avec son espace d'essai. **Pour D** : les écrans de la liste blanche, du journal et de la mise en service viendront
    au lot frontend.

- **2026-11-16, STORY-945 — la bascule (catalogue #55, `99ba2db`, `9798ff5`), annoncée AVANT la fusion ; fusionnée
  avant A-917 sur décision de l'utilisateur.**
  - **`PUT /api/v1/catalog/entitlements/{org}/{module}`** : même chemin, même corps, mêmes succès (201, 200). Mais :
    - le droit est posé **par un plan** (`origine: CONSOLE_PUT`, joué avant la réponse) ;
    - `source` vaut `moteur:<plan>` et non plus `admin` (une sanction `SUSPENDED` reste `admin`) ;
    - **refus nouveaux** : 422 `MODULE_DEPENDANCE_MANQUANTE` (champ `refus` : ouvrir la dépendance d'abord),
      422 `MODULE_INCONNU` (module sans manifeste), 409 `INSTALLATION_EN_COURS`, 409 `INSTALLATION_INACHEVEE`
      (champ `planId`) ;
    - **pour D** (console, lot frontend) : ces codes entrent dans l'union des refus du `PUT`.
  - **L'échéance soldée n'ouvre plus aucun module** (PRD FR-4, chemin 2) : elle prolonge ceux qui sont installés et
    note les autres « acquis, à installer ». `entitlement.changed` n'est émis que pour une prolongation. **Pour A** (le
    cabinet) : un cabinet qui paie n'a son module qu'une fois installé par le moteur ; c'est l'objet d'A-917.
  - **Le vertical n'ouvre plus rien** : plus de droit `source: vertical:<v>`. Plus de propagation d'un package modifié
    aux titulaires : il ne vaut que pour les nouveaux contrats.
  - **`GET /api/v1/offres/{org}`** : champ nouveau `acquis` (`code`, `source`, `depuisLe`, et pour le contrat
    `echeanceLe`, `dossiersMax`, `packs`, `referentiels`) ; les souscrits du point de décision l'incluent. Plans :
    champ nouveau `origine` (`INSTALLATION` | `CONSOLE_PUT`).
  - **L'état publié** : un module **sans ligne d'installation est `NON_INSTALLE`**, droit ou pas (fin de D-936-1). Les
    droits d'avant le moteur se réamorcent par `npm run migrate:reamorcage-moteur`, à jouer au déploiement : sans
    elle, une base existante lit ses modules `NON_INSTALLE`. Les gardes du cabinet, qui lisent encore
    `entitlement.changed`, ne voient rien changer. Notification et paiement, en double lecture, voient un écart
    jusqu'au réamorçage.

- **2026-11-16, STORY-949 — les droits hors du jeton (ADR, étapes 1 et 2) : ajouts, annoncés AVANT la fusion du
  code** (auth, catalogue). Rien d'existant ne change : `perms[]` reste dans le jeton, avec sa borne.
  - **Route nouvelle (auth)** : `GET /api/v1/moi/droits?organisationId=<org du jeton>`, avec le jeton de l'utilisateur.
    Réponse `{ organisationId, userId, dv, roleMetier: { code, origine } | null, droits: string[], droitsPlateforme:
    string[] }` ; `droits ∪ droitsPlateforme` = le `perms[]` du jeton. Refus : 400 `ORGANISATION_REQUISE`, 403
    `ORGANISATION_HORS_JETON`, 403 `APPARTENANCE_INACTIVE` ; un jeton de service : 401. Contrat :
    `auth-service/contrat/moi-droits.openapi.json`.
  - **Claim nouveau (jeton d'accès)** : `dv`, entier, la version des droits du porteur dans `org` (absent sans
    organisation et sur un jeton antérieur). Les lecteurs l'ignorent tant qu'ils ne lisent pas `/moi/droits`.
  - **Topic nouveau** : `identity.droits.changed` (contrat `@1`, sujet `identity.droits.changed-value` en BACKWARD),
    clé `organisationId`, `{ schemaVersion: 1, eventId, occurredAt, userId, organisationId, dv, cause }`, **sans les
    droits**. Une version plus récente que celle d'un cache l'invalide. Producteur : auth-service seul.
  - **Champ nouveau en base** : `memberships.dv` (absent = 0).
  - **Catalogue** : un consommateur de plus (groupe `platform-catalog-droits`) ; les réglages `DROITS_*` sont
    facultatifs (adresse d'auth par défaut : `NAISSANCE_AUTH_URL`). La réponse de l'état publié ne change pas.

- **2026-11-16, STORY-952 — l'essai d'un prospect : ajouts, annoncés AVANT la fusion du code** (catalogue #57,
  notification #88 ; annonce fusionnée par stories #548, avant le code).
  - **Catalogue, contrat NOUVEAU `contrat/essai-prospect.openapi.json`**, servi par la partie A de l'**espace
    d'essai** seulement (409 `ESSAI_HORS_ESPACE_D_ESSAI` dans le réel) :
    - `POST /api/instance/v1/essais` (`entitlement:grant`) ouvre l'essai (J0 → J+30), idempotent sur
      l'organisation. Corps : `organisationId`, `administrateur`, `commercial` (e-mails), `langue?`. L'organisation
      doit être née dans l'espace d'essai (404 `ORGANISATION_INCONNUE`, 409 `NAISSANCE_EN_COURS`) ;
    - `GET …/essais/{organisationId}` (`org:read`) ;
    - `POST …/prolongation` (`jours?` de 1 à 30) : 409 `ESSAI_DEJA_PROLONGE`, `ESSAI_TERMINE` ou `ESSAI_SIGNE`, 422
      `PROLONGATION_AU_DELA_DE_60_JOURS` ;
    - `POST …/signature` : 409 `DELAI_DE_SIGNATURE_ECOULE` passé `effacementLe` ;
    - **pour D** : les écrans d'essai de la console (créer, prolonger, signer) se génèrent depuis ce fichier.
  - **État publié (contrat figé, forme inchangée)** : un module installé d'une organisation en essai se lit
    `ESSAI_PROSPECT` (`finLe`), puis `ESSAI_TERMINE` (`effacementLe`), comme la matrice figée le prévoyait. Une fois
    signé, il se lit `EN_SERVICE`. Les événements `etat-publie.changed.essai` suivent.
  - **Notification** : deux modèles système nouveaux, `essai-fin-proche` et `essai-effacement-proche` (e-mail,
    `fr`/`en`). `platform-catalog-service` entre au périmètre de la route directe, limité à ces deux avis.
    **Déploiement** : ajouter `platform-catalog-service:<jeton>` à `JETONS_DE_SERVICE` de notification, et
    `NOTIFICATION_URL` et `NOTIFICATION_JETON_SERVICE` au catalogue. Sans eux, l'essai court et l'avis ne part pas
    (journal : `AVIS_NON_CONFIGURE`).
  - **Recette (A)** : `RECETTE_HORLOGE_AVANCE_JOURS` existe désormais aussi au catalogue (heure de référence avancée
    d'un nombre entier de jours ; **refusée en production** au démarrage).

- **2026-11-16, STORY-948 — la naissance, le jeton de service, le 404 : ajouts, annoncés AVANT la fusion du code**
  (catalogue #53, auth #40 ; annonce fusionnée par stories #543, avant le code).
  - **Catalogue, contrat NOUVEAU `contrat/naissance.openapi.json`** :
    - `POST /api/instance/v1/naissances` (`entitlement:grant`) et `GET …/naissances/{organisationId}` (`org:read`) ;
    - refus : 409 `NAISSANCE_DIVERGENTE` (`champs`), 422 `NAISSANCE_REFUSEE` (`cause`), 503 `AUTH_INJOIGNABLE`
      (`cause`) et `HORLOGE_INDISPONIBLE`, 404 `NAISSANCE_INCONNUE` ;
    - **pour D** : l'écran de naissance de la console se génère depuis ce fichier ; la console choisit
      `organisationId` une fois et le donne aux deux espaces.
  - **État publié (contrat figé `contrat-etat-publie-v1`, forme inchangée)** :
    - la route rend désormais le **404 `ORGANISATION_INCONNUE`** déjà au contrat, après le 403 ;
    - elle **admet les identités de service** `MOTEUR`, `REPRISE`, `CONNECTEURS` (claim `organisationId`), comme le
      contrat le décrivait. `utilisateur.id` = `service:<identité>`, sans droit effectif.
  - **Auth, route NOUVELLE `POST /api/v1/interne/jetons-de-service`** :
    - le secret de l'identité (`MOTEUR_JETON_SERVICE`, **`REPRISE_JETON_SERVICE`**, **`CONNECTEURS_JETON_SERVICE`**,
      nouveaux) donne un jeton RS256 de 300 s : `sub: service:<identité>`, `identite`, `organisationId`, sans `org`,
      `roles: []`, `perms: []`, `emailVerified: false` ;
    - **pour C et D** (et la Reprise) : c'est le jeton qu'un service présente aux routes `…/{organisationId}/…`
      d'une cible (AD-27). Un service qui ne connaît pas la claim `identite` le refuse par sa garde d'e-mail (403) :
      il faut l'admettre expressément, comme le catalogue le fait (`@AdmetIdentitesDeService`) ;
    - auth-service refuse ce jeton sur ses propres routes (401 `IDENTITE_DE_SERVICE_REFUSEE`).
  - **Auth, refus NOUVEAU** : `VALIDATION_DE_REPRISE_RESERVEE_AU_DG` (403) quand un autre que le DG fait gagner
    `reprise:lot:valider`. Le code n'est pas encore au catalogue de tenant (STORY-949, borne du jeton).
  - **Catalogue, filtre d'erreurs** : `cause` et `champs` passent la liste blanche (chaîne, liste de chaînes).
  - **Recette (A)** : `NAISSANCE_AUTH_URL` (`http://auth-service:3001/api/v1`) et `MOTEUR_JETON_SERVICE` (la valeur
    d'auth) sont à poser sur le catalogue de `docker-compose.recette.yml` pour que la naissance y passe ; sans eux,
    elle répond 503 `AUTH_INJOIGNABLE`, `cause: NAISSANCE_NON_CONFIGUREE`, et rien d'autre ne change.

- **2026-11-16, STORY-944 — l'installation : routes et un contrat NOUVEAUX, rien d'existant ne change** (catalogue #52,
  annoncé avec la PR de docs, juste après la fusion du code : écart à la règle « avant la fusion », sans effet ici
  puisque tout est ajout).
  - **Routes neuves de la console** (surface plateforme, `entitlement:grant` pour écrire, `org:read` pour lire) :
    - `PUT|GET /api/v1/offres/{organisationId}` : l'offre, dépendances dures ajoutées avec leur raison ;
    - `POST /api/v1/installations` : `Idempotency-Key` ; 201 pour un plan créé, 200 pour un plan rejoué ;
    - `GET /api/v1/installations?organisationId=` et `GET /api/v1/installations/{planId}` : étapes horodatées, bilan,
      `interrompueA` ;
    - `POST /api/v1/installations/{planId}/reprendre`.
  - **Refus** :
    - 422 `MODULE_NON_SOUSCRIT`, `MODULE_HORS_LICENCE`, `MODULE_DEPENDANCE_MANQUANTE` : tous rendus dans `refus`, dans
      l'ordre d'AD-23 ; `MODULE_INCONNU` ;
    - 409 `MODULE_DEJA_INSTALLE`, `INSTALLATION_EN_COURS`, `CLE_IDEMPOTENCE_REUTILISEE`.
  - **Corps d'erreur du catalogue** : trois champs facultatifs de plus, `refus`, `modules` et `planId`.
  - **Pour A, C et D, propriétaires de modules : le contrat des routes de vérification**
    (`platform-catalog-service/contrat/verification-installation.schema.json`, C13 points 2 et 8).
    - La route : `POST /api/v1/instance/<code>/{organisationId}/verifications/<code-de-verification>`, appelée sous
      l'identité du moteur avec `Idempotency-Key`. Elle répond 200 et `{ schemaVersion: 1, code, voyant:
      VERT|ORANGE|ROUGE, mesure?, detail?, action? }`.
    - Tant qu'un module ne la sert pas, chacune de ses vérifications est `NON_EXECUTEE` : il **ne s'installe pas**
      par le moteur.
    - L'adresse du service se déclare au catalogue : `INSTALLATION_SERVICES=code=url,…`.
  - **État publié** : l'axe 2 d'un module installé par un plan vient du plan. Pour un consommateur, un tel module passe
    `EN_INSTALLATION` avant `EN_SERVICE`. Les autres modules ne changent pas.
  - **Droits** : un droit posé par le moteur porte `source: moteur:<planId>`. `entitlement.changed` ne change pas.

- **2026-11-16, STORY-947 — `kit-cible` 1.0.0 est publié** (`prospera-plateforme`, étiquette `kit-cible-v1.0.0`).
  **Pour A (Dev A, `pdv` en S5), C et D-1041, et tout module cible** :
  - **Comment le prendre** : copier `bibliotheques/kit-cible/distribution/` à l'étiquette, à l'octet
    (`git -c core.autocrlf=false show kit-cible-v1.0.0:bibliotheques/kit-cible/distribution/<fichier>`), dans le
    service (par ex. `src/vendor/kit-cible/`), avec `EMPREINTES.json` et un test qui revérifie les sha256. Elle se
    compile en CommonJS ; le service déclare `ajv` ^8 (`mongodb` vient de Mongoose).
  - **Ce que chaque module cible joue** : `casDeConformite(profil)` (`conformite.ts`), dans sa CI, sous jest
    (`it(c.nom, c.jouer)`) : objet simple, objet chaîné, et s'il en a, montant requis et ouverture.
  - **Sur MongoDB** : `ouvrirMagasinMongo(client, { base })` exige un **jeu de répliques** (`JEU_DE_REPLIQUES_EXIGE`) ;
    le kit pose ses collections `reprise_*`.
  - **Contrat `refus-reprise@1`** : `OUVERTURE_CLOSE` (409) **ajouté** aux codes ; `reprise-cible.openapi.json` gagne
    une réponse 409. Rien de retiré ni de renommé.
  - **API ajoutée au kit** : `saisirMontant` (motif exigé, trace), `lireFiche`, `lireTraces`, `ouvertureClose` /
    `ouvertureCloseHorsInstallation`. `Session` gagne `tracer` et `lireTraces` (un raccord maison les implémente).

- **2026-11-16, STORY-954 — DES CONTRATS NOUVEAUX, rien d'existant ne change** (`prospera-plateforme`, EPIC-169).
  - **`seuils-fraicheur@1`** (`contrats/seuils-fraicheur.json`, étiquette `seuils-fraicheur-v1`) : immédiat 5 / 15 min,
    heure 1 h / 3 h, nuit rouge à 06:00 heure locale, `messageDes`. **Pour la coque (Dev A, 11/12)** : générer la
    table de fraîcheur depuis ce fichier, copie épinglée ; aucune autre table.
  - **`contrats/echange/`** (étiquette `contrats-echange-v1`) : `echange-enveloppe@1`, `echange-reponse@1`,
    `connecteurs.domaine.changed@1`, `domaines-echange@1` (corps identique au champ C1 du catalogue) et
    `domaines-echange.cas.json`. Consommateurs : le kit des cibles (EPIC-170), Connecteurs, le catalogue.
  - **`@prospera/point-ecriture-unique`** (étiquette `point-ecriture-unique-v1`). **Pour A, C et D, dans tout module
    qui déclare `domainesEchange`** : copier `paquets/point-ecriture-unique/src/index.ts` à l'étiquette (sha256 dans un
    `ORIGINE.json`, patron de la garde de 937), poser `@PointDEcriture('<module>.<domaine>')` sur **la** méthode de
    service qui écrit chaque domaine, et jouer `verifierPointsDEcriture` dans un test (gabarit dans l'en-tête du
    fichier). Les faits du domaine portent `objetId` (stable) et `rang`.
  - **Catalogue** : aucun changement de comportement. `domainesEchange` de C1 est désormais une **copie** du contrat de
    la plateforme (`contrat/copies/echange/`, empreintes gardées) : un changement du champ passe par une version
    étiquetée de la plateforme, puis la copie.

- **2026-11-16, STORY-942 — `auth-service` : un champ AJOUTÉ, rien de changé sur le fil.**
  - **`GET /api/v1/users`** et **`GET /api/v1/admin/organizations/{id}`** (membres) gagnent `roleMetier`, facultatif :
    `{ code, libelle | null, origine: ATTRIBUE | PAR_DEFAUT, droits: string[] }`, ou `null` pour un membre sans rôle
    métier. Mêmes règle et droits que le jeton (surcharge appliquée). `role` et `tenantRole` ne changent pas. **Pour D**
    (et A, FE-115) : régénérer les types depuis l'OpenAPI ; l'écran n'a plus à deviner le rôle par défaut.
  - **Les six événements `identity.*` ont un schéma** (`auth-service/contrat/schemas/`), enregistrés au registre en
    BACKWARD (sujets `<topic>-value`) : désormais, **ajouts facultatifs seulement**. Le format sur le fil est
    inchangé (JSON nu, mêmes clés, aucun en-tête de registre). `identity.org.created` garde `createdByUserId`
    facultatif (STORY-938).
  - Le client Kafka d'auth-service passe à Confluent : aucun effet pour les lecteurs.

- **2026-11-16, STORY-950 — aucun contrat ne change sur le fil.** notification lit désormais
  `etat-publie.changed.<espace>` (groupe nouveau `notification-etat-publie` ; variables facultatives
  `KAFKA_ETAT_PUBLIE_GROUP_ID` et `INSTANCE_ESPACE`, défaut `REEL`). Ce qu'il publie est inchangé. **Pour A**
  (recette) : aucune variable à ajouter au compose. **Pour tous** : sans Kafka, notification, le catalogue et paiement
  démarrent désormais leur HTTP tout de suite (le producteur n'est plus attendu à l'amorçage).

- **2026-11-16, STORY-946 — les CONTRATS DE LA REPRISE et le KIT DES CIBLES sont publiés** (`prospera-plateforme`,
  commit `300779e`). Contrats neufs, rien d'existant ne change. **Pour A, C et D, qui écriront des cibles :**
  - `contrats/reprise/` (draft-07, `@1`, ajouts facultatifs seulement, annoncés ici) : `enveloppe-reprise`,
    `reponse-reprise`, `refus-reprise`, `controles-demande`, `controles-reponse`, `declaration-objet` (`x-reprise`),
    `reprise.feu-vert.changed` (réel seulement), `reprise.historique.livre`, `verification-donnees-importees`, `sante`,
    et deux OpenAPI 3.1 (`reprise-cible`, `reprise-c13`). Générés par `npm run contrats:reprise` : n'éditez pas les
    fichiers.
  - **Un schéma d'objet** (votre module, `contrats/objets/<code>/<objet>@<n>.<m>.json`) : JSON Schema draft-07 FERMÉ des
    `champs`, `$id` terminé par `/objets/<code>/<objet>@<n>.<m>.json`, déclaration de reprise dans `x-reprise`
    (`references`, `regimes`, `etats`, `champEtat`, `montantsRequis`, `valeursDeControle`).
  - **`@prospera/kit-cible` 0.1.0** (`bibliotheques/kit-cible`) : `creerCible({ code, objets: [{ schema, raccord }],
    transactions, etatPublie })` puis `traiterRequete(cible, { methode, chemin, appelant, corps, octets })` dans votre
    contrôleur. Refus de requête : 404 `OBJET_INCONNU`, 403 `ORGANISATION_HORS_JETON` ou code de garde de la matrice,
    413 `LOT_TROP_GROS`, 422 `ENVELOPPE_NON_CONFORME` | `SCHEMA_NON_CONFORME` | `VALIDATION_ABSENTE`. Codes d'objet :
    `REFERENCE_INCONNUE`, `VERDICT_DIFFERENT`, `ALIAS_DEJA_UTILISE`, `VERSION_ANTERIEURE` (avec `INCHANGE`),
    `OBJET_HISTORIQUE`, `RATTACHE` (avec `INCHANGE`), `REFUSE_PAR_LA_CIBLE`. ⚠ Réglez votre analyseur de corps
    au-dessus de 1 Mio : c'est le kit qui répond 413. **0.x : la forme peut encore bouger jusqu'à la 1.0.0 de
    STORY-947** ; ne l'embarquez pas avant.

- **2026-11-16, STORY-943 — le POINT DE DÉCISION est publié** (`prospera-plateforme/paquets/point-de-decision`,
  étiquette `point-de-decision-v1`, commit `5883740`). Contrat neuf, rien d'existant ne change.
  - `decider({ lieu: 'PLATEFORME' | 'SITE', organisationId, module, souscrits, licence: string[] | null, dependances,
    installes, planifies? })` ⇒ `{ ouvert: true }` ou `{ ouvert: false, code, refus: [{ code, modules? }] }` :
    **tous** les refus, dans l'ordre `MODULE_NON_SOUSCRIT`, `MODULE_HORS_LICENCE`, `MODULE_DEPENDANCE_MANQUANTE`
    (`modules` : dépendances manquantes) ; `code` est le premier. Sur site, `MODULE_HORS_LICENCE` seul, et pas de
    licence = fermé ; sur la plateforme, `licence: null` = hébergé.
  - **Copie** : `src/index.ts` (sha256 `de37c40e…d940`) et `conformite.json` (sha256 `6f3eb92c…af97b`), recopiés
    depuis le blob de l'étiquette, avec un `ORIGINE.json` ; le consommateur rejoue `conformite.json` contre sa copie.
    Consommateurs prévus : le catalogue (STORY-944), la centrale (STORY-955).
  - `@prospera/point-de-decision/licence` : `lireLicence` (sur site ; horloge scellée ; refus `HORLOGE_INDISPONIBLE`,
    `LICENCE_AUTRE_INSTANCE`, `LICENCE_ANTERIEURE`, `LICENCE_INVALIDE`).

- **2026-11-15, STORY-940 — catalogue : `declarations` consomme les paquets fiscaux.**
  - Le semis donne à `declarations` les familles `syscohada-revise`, `zone-franche-togo`, **`fiscal-tg-entreprise`**,
    **`fiscal-tg-entreprise-zone-franche`**. L'octroi d'un paquet `fiscal-tg-*` à `declarations` est accepté (il
    partait en 422 `REFERENTIEL_INCOMPATIBLE`) ; aucun refus nouveau.
  - **Une base déjà semée** se répare par `npm run migrate:familles-fiscales` (ajout seul, idempotent), à jouer au
    déploiement du catalogue. Le semis ne réécrit jamais un module présent.
  - **Pour A et la recette** : `zone-franche.recette.ts` ne patche plus `declarations` ; elle vérifie le semis.
  - **Pour D** : `GET /api/v1/catalog/admin/modules` rend deux familles de plus pour `declarations` ; l'écran
    d'octroi les propose.
  - **Régression de STORY-930/937 corrigée (catalogue et paiement)** : sous le client de Confluent, un consommateur
    abonné à un topic que personne n'a encore écrit ne crée pas son groupe, et ne voit le topic qu'au
    rafraîchissement des métadonnées (5 minutes) ; kafkajs le faisait créer. Sur une pile neuve,
    `platform-catalog-abonnements` n'existait donc pas, et **le `globalSetup` de la recette s'arrêtait**. Correctif de
    C (`document-service`, STORY-982) repris : les deux consommateurs du catalogue et la supervision de paiement
    **créent les topics abonnés absents avant `subscribe`**, aux réglages du broker ; un échec est journalisé et
    n'empêche pas l'abonnement. (`allow.auto.create.topics` ne suffit pas : la couche de compatibilité le pose déjà.)

- **2026-11-15, STORY-939 — `paiement` :**
  - **`POST /api/v1/abonnements` peut répondre 422 `MODULE_NON_VENDABLE`** (champ `modules`) pour un module à la
    carte sans manifeste vendable au catalogue, ou dont une dépendance n'en a pas. La casse ne compte pas
    (`MICROFINANCE` = `microfinance`). Tant que le catalogue n'a publié aucun manifeste, rien n'est refusé. Les
    modules vendus par la recette (`conseil`, `microfinance`, `assurance`, ceux des packages) ont tous un manifeste :
    rien ne change pour elle.
  - Route nouvelle : `GET /api/v1/offres/resolution?modules=a,b` (surface plateforme, droit
    `paiement:demande:emettre`), réponse `{ modules: [{ code, ajoutePar: { code, raison } | null }], inconnus }`.
  - Consommateur nouveau de `catalogue.manifeste.publie`, groupe `paiement-manifestes`.
  - **Pour D** : `tickets/TICKET-FRONTEND-console-manifestes.md` (les écrans de la console pour les manifestes).

- **2026-11-15, STORY-938 — `auth-service` :**
  - **`identity.org.created` : `createdByUserId` devient FACULTATIF** (absent pour une organisation née du moteur),
    plus un champ facultatif `origine` (`INSCRIPTION` | `MOTEUR`). Lecteurs :
    - `dossier-service` tolère (chaîne vide) ;
    - `expert-comptable` range la valeur telle quelle ;
    - **pour C** : le type de `document-service` (`src/kafka/events/identity-events.ts`) le déclare obligatoire, à
      relâcher (lecteur tolérant, C12).
  - **Catalogue de tenant : 16 → 24 codes** (8 droits `instance:*`, hors souscription). La regex des droits admet le
    tiret dans les trois segments. **Pour D** : l'écran des rôles reçoit les droits `instance:*`, toujours
    disponibles.
  - Route interne nouvelle : `POST /api/v1/interne/organisations` (jeton de service du moteur, `MOTEUR_JETON_SERVICE`).
  - Décision d'architecture : **les droits de tenant sortent du jeton**
    (`architecture/decisions/ADR-droits-hors-du-jeton-2026-11-15.md`) ; rien ne change avant ses stories.

- **2026-11-15, STORY-937 — la GARDE PARTAGÉE est publiée** (`prospera-plateforme/paquets/garde-etat-publie`, étiquette
  `garde-etat-publie-v1`). **Pour tout groupe qui garde un module** (C : sinistres, assurance ; A et les propriétaires de
  bilan, balance, microfinance, notification) : copier `src/index.ts` à cette étiquette dans le service, garder son
  sha256 (patron : `prospera-paiement-service/src/vendor/garde-etat-publie/`), projeter `etat-publie.changed.<espace>`
  (appliquer si `(epoque, numero)` est plus récent), puis jouer la double lecture. Aucun contrat existant ne change :
  paiement continue de lire `entitlement.changed` pour l'ancienne garde.

- **2026-11-15, STORY-936 — la vraie route est servie, rien ne change au contrat.**
  `GET /api/instance/v1/etat-publie/{organisationId}` (service `/api/v1/…`) répond au contrat figé
  `contrat-etat-publie-v1`, et `etat-publie.changed.reel` est émis (topic par espace, `numero` croissant). **Pour D** :
  la doublure de la coque peut être comparée à la vraie route dès maintenant. Écarts connus, sans changement de forme :
  l'axe 2 se déduit du droit jusqu'à EPIC-144 ; pas encore de 404 ni de jeton de service (STORY-938) ; `interrupteurs`
  vide, `estDG` faux (STORY-936, D-936-1 → 4).

- **2026-11-15, STORY-935 — un contrat NOUVEAU, cinq droits RENOMMÉS.**
  - `catalogue.manifeste.publie` (AD-17) : l'état absolu d'une `ModuleVersion` (module, version, statut, manifeste
    C1), clé `<module>@<version>`, topic **compacté**. Schéma :
    `platform-catalog-service/contrat/schemas/catalogue.manifeste.publie.json`, au registre. Consommateur prévu :
    paiement (STORY-939).
  - **Droits renommés** (borne de 40 caractères du jeton ; manifestes, PRD du distributeur et de la microfinance,
    épics du distributeur) : `approvisionnement:commande-fournisseur:{valider,suggerer,consulter}` →
    `approvisionnement:bon-commande:{valider,suggerer,consulter}` ; `finance-transactions:rapprochement:effectuer` →
    `finance-transactions:releve:rapprocher` ; `finance-transactions:tresorerie:consulter` →
    `finance-transactions:tresorerie:lire`. **Pour D et C** : aucun écran ni service ne les employait encore ; tout
    écran à venir prend les nouveaux noms.
  - Le catalogue sème les 46 manifestes au démarrage (dont `instance`). La garde source/copie se joue par
    `MANIFESTES_SOURCE=<prospera-stories>/manifestes npm run manifestes:garde` : **tout groupe qui modifie un manifeste
    de `prospera-stories/manifestes/` le dit ici**, B en tire une copie (une version nouvelle si la version publiée
    change).

- **2026-11-15, STORY-934 — deux contrats NOUVEAUX** (rien d'existant ne change) dans `platform-catalog-service/contrat/` :
  - `manifeste-module.schema.json` : le manifeste C1 (draft-07, fermé). Un droit tient en **40 caractères**, à tiret
    dans ses trois segments ; un topic existant garde sa graphie sans `@`. La source reste `src/module.manifest.ts` de
    chaque service ; le catalogue garde une copie, comparée par une garde (motif obligatoire pour toute divergence) ;
  - `resolution-dependances.json` : les cas de la résolution des dépendances dures. **paiement** (STORY-939) et la
    **console** (D) en gardent une copie et les rejouent : la même offre se résout à l'identique.
  - `POST /api/v1/catalog/admin/modules/:code/versions` accepte un champ facultatif `manifeste` ; refus 422 nommés
    (`MANIFESTE_INVALIDE`, `MANIFESTE_OBJET_HORS_MODULE`, `MANIFESTE_ARGENT_SANS_CONTROLE`,
    `AVEC_PERTE_INTERDIT_PLATEFORME`, `MANIFESTE_DEPENDANCE_MINEURE`, `MANIFESTE_CYCLE`).

- **2026-11-15, STORY-932 — LE CONTRAT D'ÉTAT PUBLIÉ EST FIGÉ** (catalogue #44, étiquette `contrat-etat-publie-v1`).
  À lire par **tous** (plan §7, « B → tous ») :
  - `platform-catalog-service/contrat/etat-publie.openapi.json` : `GET /api/instance/v1/etat-publie/{organisationId}`
    (service : `/api/v1/…`) ; 403 `ORGANISATION_HORS_JETON`, 404 `ORGANISATION_INCONNUE`, 503 `HORLOGE_INDISPONIBLE` ;
  - `contrat/matrice-etats.json` : neuf états ; menu, bandeau et destinataires ; garde par sorte de route (16) et par
    identité (`UTILISATEUR`, `MOTEUR`, `REPRISE`, `CONNECTEURS`) ; 33 cas de calcul ;
  - `contrat/schemas/etat-publie.changed.json` : l'événement sur `etat-publie.changed.essai` / `.reel` (même définition
    d'un module ; `numero` croissant : un consommateur n'applique que si `(epoque, numero)` dépasse le dernier appliqué).

  **Désormais : ajouts facultatifs seulement**, chacun annoncé ici avant sa fusion. Les consommateurs en gardent une copie
  testée, lisent en lecteur tolérant (champ inconnu ignoré, état inconnu = `NON_INSTALLE`) et ferment sur une
  `versionMatrice` inconnue. **Pour D** : la doublure de la coque (PRA-01) et l'app expert-comptable se génèrent depuis
  ces fichiers. La vraie route arrive avec STORY-936.

- **2026-11-15, STORY-930 — aucun changement sur le fil.** Le catalogue publie `entitlement.changed` avec le client
  de Confluent : même JSON, même clé (`orgId`), aucun en-tête de registre. Le **schéma** du payload v2 est désormais
  versionné (`platform-catalog-service/contrat/schemas/entitlement.changed.json`, modèle fermé) et enregistré sous
  le sujet `entitlement.changed-value`, en compatibilité BACKWARD : tout ajout doit être **facultatif**. Un champ
  requis ajouté, un type changé ou une propriété retirée sont refusés (`npm run schemas:compatibilite`, code 1).

## Lot 8 — État (fini le 10/12, 36/36)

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

## Lot 8 — Demandes aux autres groupes, entrées closes d'avant le 11/12

- **→ A (09/12, STORY-1192) : désinstaller et réinstaller un module (écrans S9 de la console) débloqué** par BFF #51
  (`dev` `9267c55`) et catalogue #135 (`dev` `f8ce638`) : `POST /api/v1/admin/orgs/{orgId}/desinstallations`
  (`{ module }` → `201`, `200` au rejeu ; `409` `MODULE_REQUIS_PAR` avec `details.modules`, `MODULE_NON_INSTALLE`,
  `INSTALLATION_EN_COURS`, `MODULE_NON_DESINSTALLABLE`) ; réinstaller = la route d'installation existante. Types à
  régénérer.
- **→ A (07/12, STORY-1164) : FE-165 débloquée** par comptabilité #47 et #48 (`dev` `f12af96`) : `GET
  …/exercices/{e}/reporting/mois/{AAAA-MM}`, `PUT …/mot`, `POST …/envoi` (`EMAIL` ; `WHATSAPP` ⇒ 422
  `CANAL_INDISPONIBLE`), `GET …/reporting/envois` (`moisAEnvoyer`), `GET …/mois/{AAAA-MM}/pdf?version=`. Appel direct à
  la comptabilité (pas de relais BFF). Types à régénérer depuis `openapi.json`. Écarts de FE-165 : réponses dans la
  fiche STORY-1164.

- **→ A (02/12, STORY-1162) : FE-164 « Pour le client » débloquée** par balance #191 (`dev` `694091e`) :
  `GET /api/v1/controle-interne/grille`, `GET|PUT …/exercices/{e}/controle-interne[/{code}]`, `GET|POST
  …/observations`, `PUT …/observations/{id}`, `POST …/observations/anomalies`, `GET|POST …/lettre`, `GET
  …/lettre/{v}/pdf`, `POST …/lettre/{v}/ranger` (associé). La grille tient douze questions (la maquette en montre dix).
  Types à régénérer depuis l'OpenAPI vivant. EPIC-274 est servie en entier côté B (FE-164 : les quatre parties).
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

- **→ D (2026-11-26, STORY-1129)** : même règle pour vos modules qui ont une adresse dans un espace (`commande`, `terrain`,
  `assureur-fictif` dans `.env.essai.example`) : par l'offre et `POST /installations`, plus par le `PUT`. Vos services ne
  changent pas. — information (message envoyé).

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

- **→ D (2026-11-17) : `encours/` est au README de `prospera-plateforme`, et `kit-cible` 1.0.1 est étiqueté** —
  **information** (D-L3-5, STORY-956, plateforme #22, `189183f`). **D-1047 et D-1055 sont débloquées.**
  - **`encours/`** : `npm test` joue déjà `encours/test/**/*.test.ts` et le typecheck lit `encours/**/*.ts`, avant
    même votre premier fichier, sans PR de B. La garde `test/scripts-racines.test.ts` le vérifie. Forme attendue :
    `src/`, `test/`, `scripts/` ; pas de dépendance propre (à demander ici).
  - **D-1055** : copier `bibliotheques/kit-cible/distribution/` à `kit-cible-v1.0.1`, et jamais la 1.0.0, avec
    `git -c core.autocrlf=false show`. Le banc de conformité de `reseau` fournit `panne`
    (`new PanneDeConformite()`) et enveloppe chaque raccord par `panne.envelopper(raccord)`. Une clé en double dans un
    lot est désormais refusée (422 `CLE_EN_DOUBLE`) : la Reprise doit dédoublonner.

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


## Lot 8 — Réponses aux demandes reçues, entrées closes d'avant le 11/12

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

## Lot 8 — ⚠ Contrats, entrées d'avant le 11/12 (toutes livrées)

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
