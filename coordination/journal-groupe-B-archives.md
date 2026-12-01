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
