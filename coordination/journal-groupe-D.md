# Journal du groupe D

> Écrit par le groupe D seulement. Lot 1 : `PLAN-4-SESSIONS-2026-11-14.md` §6 (le frontend, jamais commencé). **Lot 2 :
> `PLAN-4-SESSIONS-LOT-2-2026-11-16.md` §5 (backend : `reseau-service`, puis le socle du distributeur).**

## État

- 🖥 **poste 2** (30/12, accord de l'utilisateur) : STORY-1452 — **code** : PR ventes #37 (et comptabilité #101), à intégrer par le poste 1 ; contrat et décisions dans la fiche, à relire par D. La relecture de D est
  gardée. STORY-1418 (index refusés, **code**, plateforme #111) part du code de `prospera-notification-service`, que le poste 2 ne modifie pas.
- 🖥 **poste 2** (30/12) : STORY-1331, travail en cours sauvegardé sur `MNV-1331` de `prospera-terrain-service` (`8404dc1`), non testé,
  sans PR : ne pas l'intégrer. STORY-1331 → 1336 restent réservées au poste 2.
- **STORY-1456 — in-progress** (D, 30/12) : la connexion compte les échecs, plus les réussites. Auth `b4c88c7` (avec 1451), relue par B, à tester ; cabinet et espace client `0e5b53f0`, console `23ae983`. → A : la coque transmet l’adresse du navigateur. ⛔ Pas chez un client avant la preuve de l’AC-12.
- **STORY-1431 — in-progress** (D, 26/12) : un service prévenu par Docker s’arrête de lui-même. Notification écrite (`563c7b1`), à prouver dans Docker. → A, B, C : vos services et le correctif sont dans la fiche.
- 🖥 **poste 2 : STORY-1327 → 1336 réservées (24/12), backend seul, sans toucher à `paiement-service`** (lot 7 du
  poste 2, distributeur suite, consigne de l'utilisateur du 24/12). Recouvrement (sur MNV-1304) : 1327 zone du tiers et
  portée du dossier, 1328 prévision d'encaissement et provision (FR-117). Terrain (sur MNV-1309) : 1329 consommateurs
  des commerciaux et de l'état des tiers, plan proposé chaque soir ; conquête EPIC-238 (`conquete-objectifs`) : 1330
  zones non couvertes et prospects (FR-76, 77), 1331 entonnoir et garde-fous (FR-78, 79), 1332 ouverture, survie,
  valeur nette (FR-80 → 82), 1333 passation (FR-83), 1334 objectifs, atterrissage (FR-84, 85), 1335 mix, marge,
  distribution numérique (FR-86). En dernier : 1336 visite de recouvrement aller-retour (FR-121, FR-102). Écrans à D.
  **Aucune session du poste 1 ne les prend.** Suivi : `coordination/journal-poste-2.md`.
- 🖥 STORY-1300 — **code** (19/12) : recouvrement PR #3 (base dev, non fusionnée, tête 12c5d27), à intégrer par le poste 1 : le dossier de recouvrement par tiers, ouvert depuis les créances échues (EPIC-235), `prospera-recouvrement-service`. Prouvé : eslint, tsc, build, 127 tests neufs (434 verts, 2 suites Kafka rouges aussi sur dev), mutations 30/30. Reste au poste 1 : `docker compose up`, `test:int` sur vrai MongoDB, droit `recouvrement:creance:abandonner` (→ B). 1301 → 1305 s'empilent sur `MNV-1300`. Suivi : `coordination/journal-poste-2.md`.
- 🖥 STORY-1301 — **code** (19/12) : recouvrement PR #4 (base `MNV-1300`, non fusionnée, tête d0bdf2b), à intégrer par le poste 1 après #3 : l'échelle d'escalade paramétrable (versionnée, tracée) et la file du jour triée par valeur espérée (EPIC-235, FR-114 et FR-120), `prospera-recouvrement-service`. Prouvé : eslint, tsc, build, 80 tests neufs (514 verts, 2 suites Kafka rouges aussi sur dev), mutations 40/40. Rien n'est exécuté : port `EXECUTEURS_DE_PALIER` pour 1302/1304/1305. Reste au poste 1 : `docker compose up`, `test:int`, `regle:definir` à DIST_ADMIN et au DAF (→ B). 1302 → 1305 s'empilent sur `MNV-1301`. Suivi : `coordination/journal-poste-2.md`.
- 🖥 STORY-1302 — **code** (20/12) : recouvrement PR #5 (base `MNV-1301`, non fusionnée, tête b791e79) et notification PR #108 (additive), à intégrer par le poste 1 après #3, #4 : la relance qui part vraiment, WhatsApp avec repli SMS, dite envoyée au seul accusé de `notification` (EPIC-235, FR-115 du PRD), `prospera-recouvrement-service`. Prouvé : eslint, tsc, build, 53 suites vertes sur 56 (2 suites Kafka rouges aussi sur dev), contrats de dépôt sur copies en mémoire, HTTP avec les vraies gardes, mutations 26/26. Reste au poste 1 : `docker compose up`, `test:int` (`relances.int-spec.ts`), Kafka, jeton `recouvrement-service` chez notification, un envoi réel. 1303 → 1305 s'empilent sur `MNV-1302`. Suivi : `coordination/journal-poste-2.md`.
- 🖥 STORY-1303 — **code** (20/12, poste 2) : les promesses de paiement déplacées de `paiement` vers le recouvrement ; une promesse non tenue relance l'escalade (EPIC-235, **FR-118** du PRD : la liste dit « FR-117, 118 », FR-117 est la probabilité, servie par 1301). PR `prospera-recouvrement-service` #6 (base `MNV-1302`) et `prospera-paiement-service` #141 (retrait), NON fusionnées : à intégrer par le groupe D sur le poste 1 après notification #108 et recouvrement #3, #4, #5, #141 en dernier (reprise des promesses d'abord). Demandes : → groupe du catalogue (recopier le manifeste `paiement` 1.8.0, retirer `paiement.promesse.enregistree` du catalogue de faits) ; → 1307 (`POST /recouvrement/dossiers/{id}/promesses`, `canal: VISITE`, `visiteId`). Livraison : `stories/STORY-1303.md`.
- 🖥 STORY-1304 — **code** (20/12, poste 2) : le crédit bloqué après 60 jours d'échéance ; seul le DAF le débloque (EPIC-235, **FR-119** du PRD : la liste dit « FR-119, 120 », FR-120 est la file du jour, servie par 1301). PR `prospera-recouvrement-service` #7 (base `MNV-1303`, tête bbef970) et `prospera-ventes-service` #24 (base `dev`, tête a4f4c4c), NON fusionnées : à intégrer par le groupe D sur le poste 1 après notification #108 et recouvrement #3 → #6 (paiement #141 après #6), puis #7 ; ventes #24 à tout moment. Prouvé : eslint, tsc, build ; recouvrement 792/792 unitaires, e2e 15/15, `test:int` 72/72 sur MongoDB local sans Docker, mutations 18/18 ; ventes 893/893, `test:int` 234/234, mutations 6/6. `pdv-service` n'existe pas : `commande` lit directement `recouvrement.credit.bloque@1` / `.debloque@1`. Reste au poste 1 : `docker compose up`, relais et consommateur sur un vrai broker, droit `credit:debloquer` au DAF seul (→ B), ⚠ le premier balayage bloque les tiers déjà à plus de 60 jours. Demandes : → `notification` (prévenir l'agent et le superviseur), → catalogue de faits (`commande` consommateur). Écrans : D. 1305 retirée par l'utilisateur. Fiche : `stories/STORY-1304.md`.
- 🖥 STORY-1327 — **code** (24/12, poste 2) : la zone du tiers, le dossier de recouvrement entre dans la portée réseau (EPIC-235, suite de 1300). PR `prospera-recouvrement-service` #8 (base `MNV-1304`, tête e859778), NON fusionnée : à intégrer par le groupe D sur le poste 1 après #7. Prouvé : eslint, tsc, unitaires 847/847, invariants 30/30, e2e 15/15, `test:int` 80/80 sur MongoDB local sans Docker, mutations 17/17. **Aucun fait publié ne donne la zone d'un tiers** (`reseau` ne publie aucun rattachement de lieu, `pdv` n'existe pas) : consommateur posé sur `pdv.point-de-vente.changed@1` (même motif que `terrain_points_de_vente`), lecture attendue `{ schemaVersion: 1, organisationId, pointDeVenteId, noeudId | null, revision }` **à figer par pdv/reseau**. Le dossier naît dans la zone ; le dossier ouvert suit le tiers (journal `ZONE_DU_TIERS_CHANGEE`), le clos garde sa zone, une zone nulle ne déplace rien, le blocage du crédit est réaligné. Manifeste recouvrement 1.0.2. Reste au poste 1 : `docker compose up`, un vrai broker, `recouvrement` consommateur au catalogue de faits. 1328 s'empile sur `MNV-1327`. Fiche : `stories/STORY-1327.md`.
- 🖥 STORY-1328 — **code** (24/12, poste 2) : la prévision d'encaissement et la provision (EPIC-235, **FR-117**). PR `prospera-recouvrement-service` #9 (base `MNV-1327`, tête 854d284), NON fusionnée : à intégrer par le groupe D sur le poste 1 après #8. Prouvé : eslint, tsc, build, unitaires 949/949, e2e 15/15, `test:int` 87/87 sur MongoDB local sans Docker, mutations 25/25. La probabilité de 1301 est réutilisée (une seule fonction pour la file et la prévision) ; la prévision est par jour, horizon (7/30/60/90) et zone **lue sur le dossier** (rien de recopié, le tiers qui change de zone change de ligne) ; une promesse en cours compte à son jour promis ; la provision = pourcentage saisi (`POST /dossiers/{id}/provision`) sinon barème par organisation (versionné, tracé, défaut écrit à la fiche : 0/10/25/50/75/100 % à 0/31/61/91/181/361 jours), entiers de FCFA, reproductible (`?jour=`, `?bareme=`). **Aucune écriture comptable ni fait publié** ; manifeste inchangé (1.0.2). Reste au poste 1 : `docker compose up`, vrai broker. 1336 : base `MNV-1328`.
- 🖥 **poste 2 : STORY-1300 → 1309 réservées (19/12), backend seul, codées dans l'ordre** (lot 6 du poste 2,
  groupe 2 « distributeur », décision de l'utilisateur du 19/12). Recouvrement, `prospera-recouvrement-service`
  (EPIC-235) : 1300 dossier par tiers (FR-113, 114), 1301 escalade et file du jour (FR-115), 1302 relance WhatsApp et
  repli SMS (FR-116), 1303 promesses déplacées de `paiement` (FR-117, 118), 1304 crédit bloqué à 60 jours, déblocage
  par le DAF (FR-119 ; 120 est la file du jour de 1301) — **chaîne recouvrement finie le 20/12 (1300 → 1304 en PR empilées #3 → #7)**, ~~1305 paiement depuis le dossier (FR-121)~~ ⏸ retirée par l'utilisateur le
  20/12 « pour le moment » (non commencée, réservation levée). Terrain, `prospera-terrain-service` (EPIC-233) :
  1306 plan de journée (FR-173, 100), 1307 la visite (FR-101 → 103), 1308 commande, espèces, remise et écart (FR-104 →
  106), 1309 vue du superviseur, backend (FR-107, 108, 174). Deux chaînes de PR empilées (1300 → 1304, 1306 → 1309).
  Les écrans restent à D. **Aucune session du poste 1 ne les prend.** Suivi : `coordination/journal-poste-2.md`.
- 🖥 STORY-1306 — **code** (19/12) : terrain PR #5 (base dev, non fusionnée, tête d0bba4d), à intégrer par le poste 1 : le plan de journée et la tournée ordonnée, `prospera-terrain-service` (module `terrain`, EPIC-233 ; 1307 s'empile dessus).
- 🖥 STORY-1307 — **code** (20/12) : terrain PR #6 (base `MNV-1306`, non fusionnée, tête 5a24859), à intégrer par le poste 1 après #5 : la visite, « Y aller » (une seule `EN_COURS` par agent), clôture à 200 m ou avec motif, une seule visite comptée, fait `terrain.visite.changed@1` par outbox (relais Kafka au poste 1), `prospera-terrain-service` (module `terrain`, EPIC-233 ; 1308 s'empile dessus). Prouvé : tsc, lint, build, unitaires 446, e2e 41, intégration 38/38 sur vrai MongoDB 7 (sans Docker), mutations 30/32 ; corrige `poserEtatDuTiers` de 1306. Suivi : `coordination/journal-poste-2.md`.
- 🖥 STORY-1308 — **code** (20/12) : terrain PR #7 (base `MNV-1307`, non fusionnée, tête f5db90b), à intégrer par le poste 1 après #5 et #6 : liens visite ↔ commande / encaissement vérifiés chez `ventes` / `paiement`, clôture qui exige l'objet lié, remise de caisse et écart calculé (« remise non saisie »), rapprochement qui valide chez `paiement`, carte de l'équipe (données), `prospera-terrain-service` (aucune touche à `ventes` ni `paiement`). Prouvé : tsc, lint, build, unitaires 503, e2e 48, intégration 46/46 sur MongoDB 7 (sans Docker), mutations 35/38 + 4/4. Suivi : `coordination/journal-poste-2.md`.
- 🖥 STORY-1329 — **code** (24/12, poste 2) : le terrain apprend les commerciaux et l'état des tiers et propose le plan chaque soir (FR-173), terrain PR #9 (base `MNV-1309`, tête e052d61, non fusionnée), à intégrer après #8. Prouvé : lint, tsc, build, unitaires 674, e2e 53, int 66 sur MongoDB 7 local, mutations. Reste au poste 1 : `docker compose up`, vrai Kafka avec les deux topics, tâche du soir multi-instances.
- 🖥 **poste 2** : STORY-1331 en cours (entonnoir, goulot, garde-fous ; `conquete-objectifs`, sur `MNV-1330`).
- 🖥 STORY-1330 — **code** (24/12, poste 2) : la conquête — zones non couvertes, recensement, carnet de prospects (FR-76, FR-77), terrain PR #10 (base `MNV-1329`, non fusionnée), à intégrer après #9. Prouvé : lint, tsc, build, unitaires 872, e2e 64, int 89 sur MongoDB 7 local, mutations. Reste au poste 1 : `docker compose up`, vrai Kafka avec les trois topics lus, relais de l'outbox du fait `conquete-objectifs.prospect.changed@1`.
- 🖥 STORY-1309 — **code** (20/12, poste 2) : la vue du superviseur, backend seul (FR-107, FR-174, FR-182 ; FR-108 non codable, `stock` n'existe pas), terrain PR #8 (base `MNV-1308`, non fusionnée, tête 9283f67), à intégrer par le poste 1 après #5, #6, #7. Chaîne terrain 1306 → 1309 finie. Suivi : `coordination/journal-poste-2.md`.
- 🖥 STORY-1207 — **code** (19/12) : ocr PR #58 (base dev, non fusionnée, tête b7384f1), à intégrer par le poste 1 (avec ia #24) : lecture d'une pièce par le modèle quand l'OCR échoue, `prospera-ocr-service` (module `lecture-assistant`, lot 10).
  Prouvé : tsc, build, eslint, jest 45 verts (suite 1908 verts, 1 rouge préexistant), mutations 10/10. Reste au poste 1 : vrai `ia-service` (#24), pile, vrais PDF, test Mongo, `IA_SERVICE_URL`. Suivi : `coordination/journal-poste-2.md`.
- 🖥 **STORY-1282 — **code** (17/12) : ia PR #18 (base MNV-1281, empilée sur #16, non fusionnée, tête ef6239f), à intégrer par le poste 1** : automatisations par règles planifiées, file d'arbitrage bornée, journal (EPIC-254), `prospera-ia-service (src/modules/automatisations/regles)`. Prouvé : eslint, tsc, build, balayage 0 faute, jest 479 verts, mutations 20/20. La décision d'un élément passe par le fait `ia.proposition.decidee@1` (aucune route, D-1282-11). **Reste à prouver sur le poste 1** : `docker compose up`, `test/mongo/regles.mongo.spec.ts`, balayage sur Redis, consommateur sur Kafka, suites de pile ; **→ B** : capacité `cabinet/arbitrage@1` au catalogue (1248) ; **→ D (FE-192)** : « accepter / écarter » par le module qui émet le fait ; exécutant de décision et portée des dossiers. À rebaser sur `dev` après la fusion de #16.
  Réservée par le poste 2 (règle §1.11 de `REGLES-DES-GROUPES.md`) : **aucune session du poste 1 ne la prend**. Suivi : `coordination/journal-poste-2.md`.
- 🖥 **STORY-1281 — **code** (17/12) : ia PR #16 (base dev, non fusionnée, tête a8426e3), à intégrer par le poste 1** : agents sous mandat : types d'action, mandat borné, plafond, interrupteur (EPIC-254), `prospera-ia-service (src/modules/automatisations/agents)`. Prouvé : eslint, tsc, build, balayage, jest 434 verts, mutations 22/22. **Reste à prouver sur le poste 1** : `docker compose up`, `test/mongo/agents.mongo.spec.ts`, suites de pile ; droits auth (→ B : sept droits `automatisations:*`) ; exécutant `assistant` et faits `ia.execution.*` ; portée des dossiers par `public.ts` d'`ia`. STORY-1282 part de la branche `MNV-1281`.
  Réservée par le poste 2 (règle §1.11 de `REGLES-DES-GROUPES.md`) : **aucune session du poste 1 ne la prend**. Elle
  reviendra marquée `code` (PR non fusionnée) pour intégration ici. Suivi : `coordination/journal-poste-2.md`.
### Lot 9 (lancé par l'utilisateur le 2026-12-16) — `PLAN-LOT-9-2026-12-08.md` §6

- **Ordre de l'utilisateur (16/12, « suis cet ordre »)**, échéance : recette intermédiaire de la 1.0 le 19/12.
  Voie IA (comptabilité) : **1279** imputation proposée → **1280** lettrage proposé → **FE-191** imputation et
  lettrage dans le brouillard. Voie écrans : maquettes **FE-191 et FE-192**, puis **FE-170** → **FE-171** →
  **FE-172 « récurrentes »** → **FE-176 et FE-177** → **FE-173 et FE-174**. Ensuite (plan §6.2) : FE-175, 1281 → 1282,
  FE-192, 1207, FE-172 « assistant » (lot 10).
- **Dépôts (§6.1)** : `prospera-comptabilite-service` (`modules/import-ecritures`, `modules/automatisation` ; passation
  limitée de B pour 1279 et 1280, rendue à leur fusion), `prospera-ia-service` (B titulaire ; capacités dans
  `src/modules/ia/capacites/`, `src/modules/automatisations` à D pour 1281 et 1282), `prospera-frontend-expert-comptable`
  (`features/automatisation`, `temps`, `ventes` ; communs : A titulaire, C y écrit), ventes, document, notification,
  cabinet (`temps`, `rentabilite`, `prospects`). Worktrees stories : `_wt-d-stories` (voie IA), `_wt-d-stories-2`
  (maquettes puis voie écrans), `_wt-d-stories-3` (ouverture, demandes). Brief : `.reprise-groupe-D/brief-commun-groupe-D-lot9.md`.
- **Décisions de la session de groupe (16/12, contestables)** : **D-L9D-1** deux voies en parallèle (IA et écrans)
  pour tenir le 19/12 ; **D-L9D-2** la demande de B STORY-1198 (`auth-service`, comptes `PLATFORM_*`) passe après les
  douze stories, avec un prêt d'auth à ce moment ; **D-L9D-3** les arbitrages du PO de D sont confiés à un sous-agent
  Fable (consigne de l'utilisateur du 16/12), ses choix appliqués puis listés à l'utilisateur ; **D-L9D-4** prototype
  pris par D le 16/12 après la FE-189 de C (main `6102c83`), A et C prévenus.
- **Sessions** : groupe D `65016d` ; A = f3, B = ef, C = 17.
- **Pause levée par l'utilisateur le 21/12** ; ordre fixé, une story à la fois : **FE-191 → FE-176 → FE-177 → FE-173 →
  FE-174 → FE-175 → STORY-1281 en dernier**.
- **FE-191** (imputation et lettrage proposés dans le brouillard) ✅ **FAITE le 24/12** : front #132 (`dev` `fee0c5b`), comptabilité #69, #77, #80 (`2501492`), docs #1778 ; suites #147 (tests lents) et #148 (empreinte, après comptabilité #83). — 21/12 : comptabilité #69 (`MNV-191`, écarts 1 et
  6 à la source : le 471 reçoit un compte proposé, rejet non refait, `enAttente` servi) ; front `fe-191` (cartes,
  marques de la liste, lot, refus en phrases ; gate `e2e/gate/brouillard-propositions.spec.ts`) ; maquette réalignée
  (PR de docs `fe-191-docs`). Avec elle, le correctif de FE-172 demandé par A (geste « Faire revenir » retiré des
  écritures de flux). Fiche `frontend-stories/FE-191.md`, « Livraison en cours ». Reprise : `.reprise-groupe-D/etat-FE-191.md`.
- **STORY-1279** (imputation proposée, voie IA n° 1) ✅ — livrée le 17/12 : comptabilité #63 (`dev` `9404242`),
  ia-service #8 (`dev` `d2d2021`), sans CI GitHub sur preuves locales (fiche, « Preuves »). Capacité ouverte par 1248
  (ia #14, `458feda`). Restent : N0 `rienAProposer` côté ia (PR relue par B) ; la preuve « langage » (vrai modèle) dans
  la fenêtre mémoire commune avec 1280 ; D-1279-16 (niveau de langage de l'imputation après documents et lots, Fable).
- **STORY-1280** (lettrage proposé, voie IA n° 2) ✅ — livrée le 19/12 : comptabilité #68 (`dev` `47a8224`),
  ia-service #12 et #15 (`dev` `6f1da24`), sans CI GitHub sur preuves locales (fiche, « Preuves »). Preuve « langage »
  faite le 18/12 (Docker Model Runner, `ai/qwen3:4b-instruct-2507-q4_K_M`, 6/6 en 9,8 s ; le lettrage n'appelle pas le
  modèle). Passation de `prospera-comptabilite-service` **rendue à B** (1279 et 1280 fusionnées).
- **Lettre de mission (demande de l'utilisateur du 16/12)** : recherche faite, note `coordination/recherche-lettre-de-mission-2026-12-16.md`. Q-SC-2 : aucun modèle de l'ONECCA-Togo ; modèle réel retenu,
  l'exemple de lettre de présentation de comptes du Guide pratique OHADA Tome 2 (règlement n° 01/CM/2017) ; proposition
  2027.1 [R] à faire relire par un expert-comptable inscrit ; personnalisation par client proposée à C (story à numéroter,
  amendement de FE-144).
- **STORY-1287** (PaddleOCR dans `document-service`, demande de l'utilisateur du 17/12, hors plan) ✅ **livrée le
  19/12** : prospera-ocr-service #57 → `dev` `b97c613` ; facture tournée à 90° lue à 4,8 % d'erreur par Paddle contre
  82 % par Tesseract, scans droits à égalité (Tesseract 2 à 3 fois plus rapide) ; sidecar 1,35 Gio en pointe. Pièges :
  paddleocr 3.1.0 ne borne pas paddlex (épingler le trio) ; l'étage `verification` du Dockerfile ne copie pas
  `openapi.json` (cliché rouge en Docker seulement, à corriger). Suivante : STORY-1288 (corrections des lectures). Fiche écrite
  avant le code (`stories/STORY-1287.md`, D-1287-1 → 10, Q-D-59 → 62) ; note d'épopée du socle « documents et lots »
  (`coordination/socle-documents-et-lots-2026-12-17.md` : six étapes, porteurs, corrections comme données
  d'entraînement, NOTE Qwen-VL et olmOCR). Code `MNV-1287` (`_wt-d-document`) pendant la pause Docker ; preuves sous
  le verrou par `.reprise-groupe-D/travail-paddle.sh` après « Docker rendu ».
- **STORY-1288** (les corrections des lectures : la donnée d'apprentissage, `document-service`, demande de l'utilisateur
  du 17/12, lot 10) 📝 — fiche `ready-for-dev` (`stories/STORY-1288.md`, D-1288-1 → 11, Q-D-63 → 66 tranchées par Fable le 17/12). Contrat proposé
  par C, retenu par D, complété par les trois demandes de A du 17/12. Dépend de 1287 ; liens 1274 et 1275 (B). Code
  `MNV-1288` (`_wt-d-document`) au lot 10.

- **FE-170** (règles d'affectation à l'écran, voie écrans n° 3, 8 pts) ✅ — livrée le 19/12 : front #112 (`dev`
  `2e96f0b`, remplace #105 fermée : rebase sans push forcé), sans CI GitHub sur preuves locales (commentaire de #112) ;
  docs #1517 (maquette alignée). Captures validées par la session de groupe le 19/12 (ambre « hors plan » compris). Défaut
  trouvé par le gate et corrigé : une règle active perdait la trace de son essai (activer fait une version côté
  comptabilité). Passe des 7 lots verte sauf `lecture-statuts.spec.ts:440` (pièce de test absente, hors FE-170).
  Écarts acceptés : ambre plus pâle que la maquette ; libellé du compte absent sous « mettre le compte » (D-170-8).
  Suivante : FE-171. Reprise : `.reprise-groupe-D/etat-FE-170.md`.

- **FE-171** (actions en masse dans le brouillard, voie écrans n° 4) 🚧 — 17/12 : maquette alignée sur le contrat servi
  (D-171-1 → 8, PR de docs `docs-fe171`, captures `cap171`, attend le feu vert) ; front `fe-171` (PR ouverte, gates
  après « FE-171 : à toi pour Docker ») ; défaut de STORY-1205 corrigé à la source : comptabilité `MNV-171` #66
  (`COMPTE_D_UNE_AUTRE_FAMILLE`). Fiche `frontend-stories/FE-171.md`, « Livraison en cours ». Suivante : FE-172
  « récurrentes ». Reprise : `.reprise-groupe-D/etat-FE-171.md`.

- **FE-172 « récurrentes »** (voie écrans n° 5, 5 pts) ✅ — livrée le 19/12 : front #110 (`dev` `f13bb89`), sans CI
  GitHub sur preuves locales ; docs #1578 (maquette, Artifact `1797595218-ff67`), #1620 (communs annoncés). Gate
  `recurrentes` vert, captures validées par la session de groupe (deux revues : journal en clair, « revient déjà »,
  lignes dans « Prête à revenir », boutons longs à la ligne à 360). Passe : 31 verts, 3 échecs hors FE-172 (FE-116 et
  FE-118 `anneeExploitation` servie 4 au lieu de 3 par fiscal-service → A ; CORRECTIFS-1 pièce de test absente du
  poste). D-172-12 : le doublon d'un modèle n'est empêché qu'à l'écran (refus côté comptabilité à proposer au lot 10).
  **21/12 (constat de A)** : « Faire revenir chaque mois » retiré des écritures de flux (écran et maquette, avec FE-191) ;
  **refus serveur à prévoir au lot 10 avec D-172-12** : la création d'un modèle ne connaît pas l'écriture source
  (`ecritureSource` facultatif à ajouter, puis refuser une source `FLUX` et un doublon).
  Partie « assistant » au lot 10. Suivante : FE-176 et FE-177. Fiche `frontend-stories/FE-172.md`, « Livraison ».
- **22/12 : ordre réel de D, décision de l'utilisateur** : FE-191 → FE-173 → FE-174 → FE-175 → STORY-1281, puis FE-176 et FE-177 à la fusion de FE-168 (A avance FE-167 et FE-168 après FE-160).

### Lot 8 (archivé le 16/12) — voir `journal-groupe-D-archives.md`, « Lot 8 (archivé le 16/12) »

- **25/26 stories livrées** ; clôture du 09/12 (PR de docs #1404). **1207** attend EPIC-250 et 255 de Dev A : au lot 10.
- Demandes encore ouvertes à la clôture : → A information FE-172 ; la demande → C `vueMission` est **servie** (09/12,
  cabinet #14, `d8776e8`). Le détail des autres est sous « Demandes aux autres groupes ».
- Règle en vigueur depuis le 09/12 : **sans CI GitHub** (preuves locales + commentaire, `gh pr merge --rebase`).


Lots 1 à 7 : voir `journal-groupe-D-archives.md` (archivé le 2026-12-01, §1.10).

## Dépôts tenus

- **`prospera-liaison-assureur-service` (reçu de C le 2026-12-08, unité U3, D-984-10)** : `dev` `5ba3256` (#9), `main`
  `e039a7a` ; port 3410 ; manifeste `liaison-assureur` 1.0.0 ; « Rebase and merge » seul. Dans `prospera-plateforme`,
  le dossier `contrats/assurance/` passe aussi à D (`dev` `2c96703`) ; **C garde `champs-sensibles/` et
  `classification-sante/`**. Checkout du poste ancien (`dev` local `3a2a6f0`) : `git fetch` avant tout.
- **Lot 7 (D-L7-1, ouvert par C le 2026-11-25, constaté au rituel de 560)** : `prospera-fiscal-service` (3012),
  **partagé par dossier avec C**. Dossiers de D : `src/modules/` (et `application/`, `domain/`, `adapters/` du même
  nom) `depots`, `livrables-depot`, `paquets-depot`, `completude-depot`, `remuneration`, `coffre-secrets` (560). Le
  reste est à C ; les fichiers communs suivent D-L7-2 (« ⚠ Communs »). Worktree `_wt-d-fiscal`.
- **Lot 6 (D-L6-3, reçus de C le 2026-11-23, constatés au rituel de 1068)** : `prospera-sinistres-service` (3409, modules
  `sinistres` et `expertises`) et `prospera-assurance-service` (3013, module `assurance`) ; dans `prospera-plateforme`,
  `contrats/assurance/`, `champs-sensibles/`, `classification-sante/`. `prospera-liaison-assureur-service` reste à C.
- Distributeur (lot 2) : `prospera-ventes-service` (3412), `prospera-terrain-service` (3413),
  `prospera-recouvrement-service` (3414), `prospera-pilotage-service` (3415), `prospera-croissance-service` (3416).
- `prospera-plateforme` : `series/` (`series-v1`, **`series-v1.1`** depuis STORY-1052), `vocabulaires/` (`vocabulaires-v1`), `contrats/distributeur/`
  (`contrats-distributeur-v1` ; **`acces-distributeur-v1`** depuis STORY-1053, `src/acces.ts`) ; **lot 3** : `encours/` (inscrit au README par B-956) ;
  `contrats/objets/reseau/` (module `reseau`, README ; **`objets-reseau-v1`** depuis STORY-1055) ;
  `jeux-demonstration/grossiste-golfe-petit/`, `grossiste-golfe/` (avec son générateur), `grossiste-golfe-grand/`
  (**`jeu-grossiste-golfe-v1`** depuis STORY-1058) ; **lot 4** : `contrats/distributeur/src/calendrier.ts`
  (**`calendrier-distributeur-v1`** depuis STORY-1060).
- **`prospera-assureur-fictif`** (lot 3, reçu de C, passation constatée le 2026-11-17 au rituel de 1046) : port 3411,
  profil `assureur-fictif`, « Rebase and merge » seul ; dans `prospera-plateforme`, le jeu
  `jeux-demonstration/assurance-compagnie-demo-reduite/` (étiquette `jeu-assurance-v1`). Le générateur reste dans le
  dossier de C (`contrats/assurance/demo/generateur.ts`), copié à l'octet.
- **`prospera-notification-service`** (lot 3, reçu de B à la fusion de B-957, passation constatée le 2026-11-17 au
  rituel de 1051) : port 3008, compose racine du poste (`notification-service`, `mongo-notification`, `kafka`, `redis`,
  `mailhog`).

- `reseau-service` (lot 2) : `main` et `dev` posées le 2026-11-16 ; port de développement **3419** ; piles Docker
  `grp-d`.
- À venir : `prospera-ventes-service`, `prospera-terrain-service`, `prospera-recouvrement-service`,
  `prospera-pilotage-service`, `prospera-croissance-service` (à créer par l'utilisateur) ; dans `prospera-plateforme` :
  `series/`, `vocabulaires/`, `contrats/distributeur/`.
- Lot 1 (frontend) : rien n'a été écrit ; `frontend-admin-panel` n'est tenu par personne pendant le lot 2.

## Passations

- **← B (2026-12-16, lot 9, plan §6.1) : `prospera-comptabilite-service` — PASSATION LIMITÉE À D pour 1279 et 1280**
  (imputation et lettrage proposés), confirmée par B le 16/12 : aucune PR de B ouverte, `origin/dev` `303e580`. D y
  crée le dossier `src/propositions/` ; les communs touchés sont annoncés sous « ⚠ Communs ». Rendue à B à la fusion
  de 1280 (pas à celle de 1279).
- **← B (2026-12-16) : `prospera-ia-service`, dossier `src/modules/ia/capacites/` — PRÊTÉ À D jusqu'à la fusion de
  1280**, à trois conditions : (a) des fichiers neufs, une fiche et sa règle N0 par capacité, plus une ligne
  d'enregistrement dans `capacites/index.ts` (commun : annoncé, rebasé sur `origin/dev` avant la fusion, B relit la
  PR) ; (b) pas de fusion avant celle de STORY-1268 de B (qui change `fiche.ts` et `index.ts`), `fiche.ts` inchangé
  (une forme qui manque ⇒ « → B ») ; (c) arbitrage du PO du 16/12 (points 1, 7, 8) : aucune capacité métier servie
  avant la garde `IA_NOT_ENTITLED` de 1248 — les capacités de D fusionnent déclarées mais fermées, comme l'essai.
- **→ B (2026-12-09, fin du lot 8, plan §1.3) : `auth-service` RENDU À B** à `origin/dev` **`2a026ab`** (auth #70 de
  STORY-1184 : `missions:prospect:gerer` et `missions:prospect:superviser`). Aucune PR de D n'est ouverte, et
  `_wt-d-auth` est propre, en HEAD détachée sur `origin/dev`, sans aucun travail de D. Les communs que D a touchés
  pendant le prêt sont décrits dans les entrées #66 (1208), #68 (1203) et #70 (1184) de ce journal.
  - **Demande de B STORY-1198 gardée par D pour son lot 9** (accord de B du 09/12) : la garde des comptes
    `PLATFORM_*` d'une instance sur site. Elle touche `auth-service`, qui est maintenant à B. D demandera un prêt
    d'`auth-service`, ou la rendra à B, à l'ouverture du lot 9.
- **← C (2026-12-08, unité U3, D-984-10) : `prospera-liaison-assureur-service` et `contrats/assurance/` de la plateforme
  — REÇUE** (journal de C, « Passations », main b00b7b1). Aucune PR ouverte, aucune pile, `_wt-c-liaison` supprimé.
  Ouverts emportés : **D:1450** (C-14 depuis `sinistres.evaluation.arretee@1`), **D:1550** (annexe E, générateur
  `contrats/assurance/demo/`), la copie de la garde (B:1249) — hors lot 8, aucune story placée. Pièges : Kafka natif
  sous Node 24 (`--ignore-scripts` pour les unitaires purs sous Node 25), export LF avant image, schémas copiés à
  l'octet depuis la plateforme (D-984-7), `LIAISON_TROUSSEAU` requis.
- **→ B (2026-12-08) : `dossier-service` RENDU À B** à `origin/dev` **`020a8c8`** (dossier #73 de B : ligne
  `syscohada-revise@2.5` du miroir, demande 1227 de C, avec le paquet fiscal Togo de C 1228 et TG × DSF v1.4).
  `_wt-d-dossier` retiré. Les communs que D y a touchés pendant le prêt sont dits plus bas (#66, #68).
- **`auth-service` (prêté par B à D) — demande de C (STORY-1208) servie (2026-12-02)** : #66, `dev` `5173e39` —
  `parrainage:gerer` au catalogue de la plateforme, rôle système neuf `PLATFORM_SALES` (seed). **Fichier commun** :
  `src/common/rbac/permission.enum.ts` (copie à l'octet dans kyc, catalogue, admin-panel : recopie → B) ; et
  `system-roles.ts`, `permission-catalog.ts`, leurs specs, `borne-du-jeton.spec.ts` (43/44), deux compteurs e2e. À rendre
  avec le reste du prêt. `_wt-d-auth` en HEAD détachée sur `origin/dev`.
- **`dossier-service` (prêté par B à D) — demande 3 de C (STORY-1089) servie (2026-12-02)** : #68, `dev` `b9156e3`.
  Communs (D-L8-1, annoncés #1266) : `app.module.ts` (`MandatsModule`), `configuration.ts` et `env.validation.ts`
  (groupe `dossier-missions`, `KAFKA_MISSIONS_GROUP_ID` facultative), `TypeEvenementDossier` (`MISSION_SIGNEE`) et ses
  libellés, plan d'effacement (`missions_signees_recues`), invariants (7 consommateurs, 15 types), `journal.e2e-spec`.
  Un consommateur Kafka de plus à déclarer au déploiement (topic `missions.mission.signee`). À rendre avec le reste du
  prêt. `_wt-d-dossier` en HEAD détachée sur `b9156e3`.
- **← B (ordre s) et ← C (STORY-1091) : auth-service #64 (`dev` `46731c1`) — droits `paiement:*` à l'associé, `paie:*` — servies** (voir « Réponses »).
- **`prospera-ventes-service` (D titulaire) — STORY-1185 livrée (2026-12-02)** : #18, `dev` `62e77ef`. Communs
  (D-L8-1, annoncés #1235) : manifeste `facturation` 1.3.0 et son empreinte, stratégie JWT (audience `espace-client`),
  `JwtAuthGuard`, invariants d'accès, copie `verification-installation.schema.json`. Variable neuve
  `DOSSIER_SERVICE_URL` (la fiche légale de la PME). Worktree `_wt-d-ventes` gardé pour 1186 → 1189 (HEAD détachée).
- **`prospera-ventes-service` (D titulaire) — STORY-1186 livrée (2026-12-02)** : #19, `dev` `bfec2c2`. Communs
  (D-L8-1, annoncés #1261) : configuration et validation d'environnement, invariant des routes publiques. Variables
  neuves `FACTURATION_DEVIS_LIENS_BASE_URL`, `NOTIFICATION_SERVICE_URL`, `NOTIFICATION_JETON_DE_SERVICE`,
  `NOTIFICATION_DELAI_MS`. Worktree `_wt-d-ventes` gardé pour 1187 → 1189 (HEAD détachée sur `bfec2c2`).
- **`prospera-notification-service` (D titulaire) — STORY-1186 (2026-12-02)** : #103, `dev` `9aa4b43` — appelant
  `ventes-service` (`JETONS_DE_SERVICE=ventes-service:<jeton ≥ 32>`), modèles SMS `facturation-devis-lien` et
  `facturation-devis-code`, porteurs de secret. Worktree `_wt-d-notif` en HEAD détachée sur `origin/dev`.
- **`auth-service` (prêté par B à D) — STORY-1186 (2026-12-02)** : #65, `dev` `ac39c83` — `CLIENT_DIRIGEANT` ←
  `facturation:proforma:gerer` (hors jeton) ; `tenant-system-roles.ts` et `roles-client.spec.ts`. À rendre avec le
  reste du prêt.
- **`auth-service` (prêté par B à D) — STORY-1185 (2026-12-02)** : #61, `dev` `61a3437` — `CLIENT_DIRIGEANT` ←
  `facturation:facture:emettre`, `facturation:facture:consulter` (couverture partielle) ; `CAB_ASSOCIE` ←
  `facturation:numerotation:administrer`, `facturation:parametres:modifier`, `facturation:facture:consulter` ;
  `CAB_COLLABORATEUR` ← `facturation:facture:consulter`. Communs : table d'accès du cabinet, rôles du socle et leurs
  gardes. À rendre avec le reste du prêt.

- **`prospera-auth-service` (prêté à D, D-L8-2) — demande de C (STORY-1089 et 1090) livrée (2026-12-02)** : #62, `dev` `1a22a7d` (`droits-hors-jeton.ts`, table d'accès du cabinet, ses specs). Worktree `_wt-d-auth-c1089` retiré. Une branche MNV-1185 reste en cours dans `_wt-d-auth` (autre sous-session de D) : à rebaser sur `dev` avant sa fusion (compteurs du catalogue : 178 codes dont 153 hors du jeton, avant les droits de 1185).

- **`prospera-comptabilite-service` (dossier de D `src/automatisation`) — STORY-1203 livrée (2026-12-08)** : #55, `dev`
  `1750ad6`. Fichiers de B touchés (D-L8-1, annoncés #1343) : `app.module.ts`, manifeste 0.23.0 et sa garde, plan
  d'effacement (trois collections), `openapi.json`. Worktree `_wt-d-compta` en HEAD détachée sur `origin/dev`, gardé
  pour 1204 → 1206.
- **`auth-service` (prêté par B à D) — STORY-1203 (2026-12-08)** : `comptabilite:regle:gerer` (associé, collaborateur),
  `comptabilite:regle-cabinet:gerer` (associé), hors du jeton ; #69, `dev` `3dd7995`. À rendre avec le reste du prêt.
- **`prospera-comptabilite-service` (dossier de D `src/import-ecritures`) — STORY-1173 livrée (2026-12-02)** : #40,
  `dev` `f3db4eb`. Fichiers de B touchés (D-L8-1, annoncés #1225) : `app.module.ts`, manifeste 0.18.0 et sa garde,
  plan d'effacement (`imports_d_ecritures`). Worktree `_wt-d-compta` gardé pour 1203 → 1206, en HEAD détachée sur
  `origin/dev`.
- **`auth-service` (prêté par B à D) — STORY-1173 (2026-12-02)** : `comptabilite:ecritures:importer`, hors du jeton, à
  `CAB_ASSOCIE` et `CAB_COLLABORATEUR` ; prospera-auth-service #60, `dev` `f47e33d`. Aucun commun (catalogue, table
  d'accès et leurs gardes). À rendre avec le reste du prêt.

- **`prospera-recette` (B ; parcours de D `espace-client`) — STORY-1180 livrée (2026-12-02)** : #40, `dev` `88f3794`.
  Fichiers de B touchés (D-L8-1, annoncés) : `docker-compose.recette.yml` (secret des destinataires sur auth et
  notification, `AUTH_BASE_URL`, `TRUSTED_PROXIES` en CIDR sur dossier, document, notification), `src/compose.ts`, garde
  du profil, `src/archives.spec.ts`, README. Worktree `_wt-d-recette` remis en HEAD détachée sur `origin/dev`.

- **`auth-service` (prêté par B à D) — demande de B STORY-1158 servie (2026-12-02)** : `comptabilite:ecritures:exporter`,
  à `CAB_ASSOCIE` seul, hors du jeton ; prospera-auth-service #59, `dev` `8cb216a` (après #58 `776b295`). Aucun commun
  touché (catalogue et table d'accès seuls). À rendre avec le reste du prêt.

- **← B (STORY-1154, 01/12) : document-service #50 (`dev` `c8501c4`) — la comptabilité est appelant de service du rangement — servie** (voir « Réponses »).

- **`auth-service` (prêté par B à D) — STORY-1177 (2026-12-01), annoncé avant le code** : une route interne neuve
  `GET /api/v1/interne/acces-client/destinataires` (module `acces-client`, garde dédiée au secret
  `ACCES_CLIENT_JETON_NOTIFICATION`, variable d'environnement neuve ; aucune collection, aucun droit, aucun fait, aucune
  migration). À rendre avec le reste du prêt. **Fusionné** : prospera-auth-service #58, `dev` `776b295`.

- **← C : `prospera-notification-service` RENDU (2026-12-01, fin de STORY-1166) — constaté par D le 01/12**
  (sous-session des demandes de C) : `origin/dev` = **`ee1a931`**, exactement le SHA écrit par C (« Passations » de son
  journal) ; `gh pr list --state open` : aucune PR ; checkout du poste sur `dev`, propre, en retard de 5 (749b3cd) puis
  avancé par `git pull --ff-only` ; `_wt-c-notification` supprimé par C ; les worktrees « prunable » venus de l'autre
  poste sont laissés. Retouches de C dans les fichiers de D (dites par C) : `ConsommateurReadModel.lire` reçoit le topic
  en 3e paramètre facultatif (D-1166-2), la garde `aucun-secret-sur-le-bus.spec.ts` ne nomme plus `numero` seul
  (D-1166-14). D en est seul titulaire ; prochaine story de D dans ce dépôt : 1177.

- **→ C : `prospera-fiscal-service` RENDU EN ENTIER (2026-12-01, ouverture du lot 8, plan §1.1).** `origin/dev` =
  **`31dd81f`** (MNV-566 de C). Derniers commits de D sur `dev` : 565 (`eff2afe`, #97). **Aucune PR de D ouverte.**
  Le worktree `_wt-d-fiscal` reste en HEAD détachée sur `31dd81f`, propre ; D n'y écrit plus. Seule exception : le
  dossier `depots` revient à D pour STORY-1102, si un cabinet pilote arrive (plan §1.3, geste de l'utilisateur), par
  une passation de C limitée à cette story. À rappeler à C : `CalculRemunerationService` et `RemunerationService`
  (dossier `remuneration`, écrit par D) sont lus par `RapprochementSocialModule` et `ExplicationIrppModule` de C ; la
  migration `npm run migrate:portee-coffre-redevable` se joue une fois par environnement au déploiement (565).
- **→ C et B : `bilan-service` RENDU (2026-12-01, ouverture du lot 8, plan §1.1 et §1.2).** `origin/dev` =
  **`7f96163`** (MNV-1140, dernier commit de D). **Aucune PR de D ouverte.** Le checkout du poste est sur `dev` à jour,
  propre, hormis les deux brouillons non suivis `cr-map.txt` et `cr-postes.txt` (brouillons du 15/11, gardés ;
  ne pas les supprimer). Par dossier : **C** tient `modules/financement`, `modules/bilan/projection/` et les
  paquets de la zone franche ; **B** tient la copie du plan de comptes (1142) et le jeu d'états, résultat fiscal
  compris (1163). Ce que D y a laissé : 1138 (rapprochement liasse ↔ balance par `soldesChecksum`), 1139 (repères
  des seize indicateurs, sourcés), 1140 (export C13 en CSV, copies du contrat de B gardées par sha256) ; lot 6 amendé
  1074 → 1078. Les pièges de D dans bilan sont dans « Pièges rencontrés ».
- **→ C : `prospera-notification-service` PRÊTÉ pour STORY-1165 et 1166 (2026-12-01, plan §1.3) — rendu le 01/12 à
  `ee1a931` (ci-dessus).** SHA de départ
  `origin/dev` = **`749b3cd`** (MNV-1072). **Aucune PR de D ouverte.** C travaille dans un worktree à lui
  (`_wt-c-notification`), jamais dans le checkout de D. C le rend à la fusion de 1166 par une ligne de son journal ;
  D n'en a besoin qu'à 1177.
- **← B : `auth-service` et `dossier-service` PRÊTÉS pour STORY-1171, 1172 et 1174 (plan §1.3) — à constater par
  1171.** B (lot 8 lancé le 01/12) recopie d'abord le paquet fiscal dans `dossier-service` (son ordre « a ») et
  prévient D à la fusion. `origin/dev` au 01/12 : auth **`c6b8e2b`**
  (MNV-1131), dossier **`9541fad`** (MNV-1130). D y travaille par des worktrees à lui (`_wt-d-auth`,
  `_wt-d-dossier`), jamais dans les checkouts de B. Pendant le prêt, D sert les droits que B et C demandent.
  **`auth-service` constaté le 01/12 (STORY-1171, après la demande 1147 de B)** : `origin/dev` = **`c6b8e2b`**,
  exactement le SHA écrit par B (journal de B, « Passations ») ; `gh pr list --state open` : aucune PR ; checkout de B
  en HEAD détachée sur `c6b8e2b`, propre. Worktree **`_wt-d-auth`** créé (`git -C auth-service worktree add
  ../_wt-d-auth --detach origin/dev`). **Ce que D y change pendant le prêt** : #54 (1147 de B : `comptabilite:periode:cloturer`
  à `CAB_ASSOCIE`, `dev` `3d382dd`) ; **#55** (STORY-1171, `dev` `bcd9a68` : module neuf `second-facteur`,
  `auth.module.ts`, `auth.service.ts`, `auth.controller.ts`, filtre d'erreurs, `logger.config.ts`, `env.validation.ts`,
  `.env.example` ; collections neuves `seconds_facteurs`, `defis_second_facteur`, `piste_second_facteur` ; variable neuve
  `SECOND_FACTEUR_CLE`). Après #55 : `_wt-d-auth` en HEAD détachée sur `bcd9a68`, propre ; aucune PR de D ouverte. **#56** (STORY-1172, `dev` `fc2d8df` :
  module `second-facteur` — règle, réinitialisation, piste de l'organisation —, `auth.service.ts`, `auth.controller.ts`,
  deux motifs de fermeture de session, file de notification (un travail de plus) ; collection neuve
  `regles_second_facteur`). Après #56 : `_wt-d-auth` en HEAD détachée sur `fc2d8df`, propre ; aucune PR de D ouverte.
  **`dossier-service` constaté le 01/12 (sous-session des demandes de B 1142 et de C 1168 sur le miroir des paquets,
  première unité de D dans ce dépôt au lot 8)** : `origin/dev` = **`45e5d6f`** (MNV-1130, #63 : la recopie « a » du
  paquet fiscal), exactement le SHA écrit par B (journal de B, « Passations ») ; `gh pr list --state open` : aucune PR ;
  checkout de B en HEAD détachée sur `45e5d6f`, propre. Worktree **`_wt-d-dossier`** créé (`git -C dossier-service
  worktree add ../_wt-d-dossier --detach origin/dev`). **Ce que D y change pendant le prêt** : la copie de référentiel
  `src/modules/pays/paquets-packages.miroir.ts` (+ `syscohada-revise@2.4`, `smt-togo@1.1`) et les deux specs du
  registre qui énumèrent les référentiels servis (`registre-pays.spec.ts`, `pays.controller.spec.ts`) — **#64**, `dev`
  **`f73ebaf`**. Après #64 : `_wt-d-dossier` en HEAD détachée sur `f73ebaf`, propre ; aucune PR de D ouverte. Reste à
  y faire pendant le prêt : la ligne `zone-franche-togo@1.1` (← C 1168, après la publication de C) et STORY-1174.
  **STORY-1174 (01/12)** — `auth-service` **#57**, `dev` **`3e80e3b`** : module neuf `acces-client` (`app.module.ts`),
  `auth.service.ts`, `token.service.ts`, `jwt.strategy.ts`, `jwt-payload.interface.ts`, `tenant-system-roles.ts` (deux
  rôles), `regle-du-cabinet.ts`, `tenant-role-assignment.service.ts`, `organization-roles.service.ts`,
  `invitations-au-reel.service.ts`, `user-management.service.ts`, file de notification ; collection neuve
  `acces_client`. `dossier-service` **#66**, `dev` **`bd23670`** : `jwt.strategy.ts`, `current-user.decorator.ts`,
  `codes-refus-garde.ts`, `portee.util.ts`, `dossiers.controller.ts`, `portefeuille.repository.ts`, module `acces`
  (`espace-client.ts`, garde), `test/utils/rs256.ts`. Après : `_wt-d-auth` et `_wt-d-dossier` en HEAD détachée sur ces
  SHA, propres ; aucune PR de D ouverte. **Le prêt de `auth-service` (1171, 1172, 1174) est achevé** : B le reprend
  quand il veut ; celui de `dossier-service` aussi (reste la ligne `zone-franche-togo@1.1`, déjà servie par #65).
- **← B : `document-service` (titulaire D au lot 8, plan §1.1) — passation écrite par B le 01/12** (« Passations » du
  journal de B, PR d'ouverture du lot 8 de B) : `origin/dev` **`f6c00d6`** (MNV-1124), aucune PR ouverte. B y transmet
  les demandes de A sur la GED, dont **deux fuites de FE-151, à traiter en premier** (une demande à D passe avant sa
  story). Constat par la première sous-session de D qui y entre. **Constatée le 01/12 (demande A FE-151 (1))** :
  `origin/dev` = `f6c00d6`, le SHA de B ; aucune PR ouverte ; checkout sur `dev`, propre. D travaille dans le checkout
  `document-service` (titulaire seul : aucun worktree). Après la fusion de #44 : `dev` `e6ce40a`, checkout remis sur
  `dev`, propre, branche locale supprimée.

- **← B : passation de `prospera-paiement-service` (1141) — rendu à B** (2026-11-26, fin de STORY-1141). Le prêt (#936,
  journal de B, « Passations ») a commencé à l'ouverture de 1141, à `origin/dev` **`e2be149`**.
  - Derniers commits de D sur `dev` : **`f6a4800`** (MNV-1141, le numéro à imprimer) et **`64b5838`** (MNV-1141,
    `test:schemas`), par **#126**, fusionnée en rebase. **SHA final : `64b5838`.**
  - **Aucune PR de D ouverte.** Le checkout du poste est sur `dev`, à jour (`64b5838`) et propre ; la branche locale
    `MNV-1141` est supprimée.
  - **Ce qui a changé** (information à B) :
    - `numeroImprimable` est facultatif à la déclaration.
    - Deux routes `PUT …/numero-imprimable` : celle de l'organisation et celle de la surface déléguée.
    - Un acte neuf `COMPTE_ENCAISSEMENT_NUMERO_IMPRIMABLE_DECLARE`, avec sa phrase de signalement.
    - Une propriété facultative de `paiement.compte.changed@1`.
    - Manifeste 1.2.0 à la source.
  - **Les deux suites e2e déjà rouges sur `e2be149`** restent à B :
    - `health` : `admin.listTopics` manque au double (MNV-957).
    - `notifications-webhook` : `EtatsDeCreance` manque au module de test (MNV-965). Cette suite compile de nouveau
      (`publier` à deux arguments).
  - L'e2e `recette-uj1` réécrit `docs/recette-uj1-mesures.md` à chaque passage (remis en place).

- **← C, `prospera-fiscal-service` partagé par dossier, constatée par D au rituel de 560, le 2026-11-25** (lot 7,
  D-L7-1 ; passation de C du 25/11, « Passations » de son journal). Constat : `origin/dev` = **`f1296ae`** (MNV-316,
  fiscal #62), **exactement le SHA de la passation** ; `gh pr list --state open` : aucune PR ; aucune migration en vol
  chez C (sa section « ⚠ Contrats » n'annonce que 316, 315, 1101, 326, fusionnées) ; worktree `_wt-d-fiscal` en HEAD
  détachée sur `f1296ae`, propre, sans `node_modules`. Les deux worktrees « prunable » du checkout, venus de l'autre
  poste, sont laissés. Repris de la passation : dossiers de D et de C, règle des communs, une seule migration en vol,
  paquet à C ; pièges du fiscal (gate avec `prospera-recette/docker-compose.fiscal.yml` et une surcouche pointant
  l'archive de la branche, `test:conformite` sur `mongo-fiscal` en jeu de répliques, scripts `mongo/` en LF, suite
  unitaire en `-w 2`, `# syntax=` à retirer dans la copie archivée si la VM Docker n'a pas de DNS).

- **→ B (2026-11-25, fin de STORY-1073) : `prospera-dossier-service` et `prospera-paiement-service` sont RENDUS À B.**
  Derniers commits de D sur `dev` : dossier **`4352ac3`** (MNV-1073, #58 ; avant lui `2bf9dbd` de B), paiement
  **`e2be149`** (MNV-1073, #125 ; avant lui `4684d22` de B). **Aucune PR de D ouverte** dans ces deux dépôts. Checkouts
  remis comme D les a trouvés : `dossier-service` sur `MNV-1082` (propre), `prospera-paiement-service` sur `dev` à jour
  (`e2be149`), propre ; les branches locales `MNV-1073` supprimées (les distantes restent, fusionnées). Pièges vus :
  « Pièges rencontrés », STORY-1073. D n'y écrit plus ; une demande passe par le journal de B.

- **← B (2026-11-24, soir, prospera-stories #837, `main` dde8f19) : `prospera-dossier-service` et
  `prospera-paiement-service` prêtés à D pour STORY-1073 seule — constatée par STORY-1073** (rituel, 24/11) :
  `origin/dev` de dossier = **`2bf9dbd`** (MNV-1082), de paiement = **`4684d22`** (MNV-976), les SHA nommés par B ;
  **aucune PR ouverte** (`gh pr list`, deux dépôts). Checkouts : `dossier-service` sur `MNV-1082` (propre, fusionnée) —
  branche `MNV-1073` partie d'`origin/dev`, `MNV-1082` gardée ; `prospera-paiement-service` sur `dev` à jour, propre. D
  les rend à B par une ligne de ce journal à la fin de 1073.

- **← B, `prospera-bilan-service`, constatée par D au rituel de 1076, le 2026-11-24** (lot 6 amendé, D-L6-5 ; passation
  de B du 24/11, « Passations » de son journal, prospera-stories #820). Constat de la sous-session de 1076 :
  `origin/dev` = **`7b53ff5`** (MNV-065), **exactement le SHA de la passation** ; `gh pr list --state open` : aucune PR
  ; le checkout du poste (`bilan-service`) était sur `dev` à `7b53ff5`, propre hormis les deux brouillons connus
  `cr-map.txt` et `cr-postes.txt` (non suivis, laissés). Repris de la passation : le garde des noms de schéma
  (D-1084-17), le modèle de projection 1.14.0, la `version` de la liasse rouverte, les trois vérifications
  d'installation ; les pièges (15 suites rouges connues sous Node 25, CRLF des JSON d'un worktree, fixture de
  `bilan-export.e2e`, plan d'effacement C13, mutations longues). À reprendre (plan §6) : 1076 → 1077 → 1078 → 1074 →
  1075.

- **← C, `prospera-sinistres-service` et `prospera-assurance-service`, constatée par D au rituel de 1068, le 2026-11-24**
  (lot 6, D-L6-3 ; passation de C du 2026-11-23, « Passations » de son journal). Constat de la session de groupe à 11:06,
  revérifié par la sous-session de 1068 : `origin/dev` de sinistres = **`ea1a111`** (MNV-1016), d'assurance =
  **`8dc3285`** (MNV-1016), **exactement les SHA de la passation** ; aucune PR ouverte dans les deux dépôts ; checkouts
  propres mais en retard (33 et 11 commits) : 1068 part d'`origin/dev` (`npm ci --ignore-scripts` refait : les
  dépendances avaient changé). Repris de la passation : Node 24 pour les tests du client de Confluent (étage
  `verification`), `admin.createTopics` avant `subscribe` et `metadataMaxAge: 10_000` (le patron des consommateurs de
  sinistres le porte déjà), les « ⚠ Contrats » de C (1015, 1016 : le motif `EVALUATION` des trois faits de provision) et
  ses « Pièges rencontrés ». À reprendre (plan §6) : 1068 (`provision.changed@1`, D-1016-10), 1069
  (`sinistres.evaluation.arretee@1`, D-1013-9), 1070 (lever une alerte bloquante, D-1013-10), 1071 (la mission
  d'expertise, FR-61). **`prospera-liaison-assureur-service` reste à C** (le plan ne le nomme pas ; C le cède sur simple
  demande dans son journal) : D n'y touche pas. Dans `prospera-plateforme`, les dossiers que C y tenait
  (`contrats/assurance/`, `champs-sensibles/`, `classification-sante/`) passent par `_wt-d-plateforme`.

- **← B, `prospera-notification-service`, constatée par D au rituel de 1051, `dev` 5e6c553** (2026-11-17, D-L3-3). Au
  rituel : aucune PR ouverte, dernier commit sur `dev` = celui de la passation (MNV-957), checkout propre. Repris de la
  passation : Node 24 (`verification`) seulement pour les tests du client de Confluent ; AC-5 refuse toute minuterie ;
  sonde `/api/v1/health` ; ouvert : la vérification des sorties d'essai avant envoi (STORY-951), la bascule de la garde
  sur l'état publié seul, les canaux sms, whatsapp et push sans adaptateur configuré sur la pile, le résidu de 957
  (7,5 s au redémarrage sans Kafka).
- **← C, `prospera-assureur-fictif`, constatée par D au rituel de 1046, `dev` 78ad10c** (2026-11-17, plan du lot 3
  §5). C n'avait pas écrit sa passation (« Passations : aucune ») ; au rituel : aucune PR ouverte, dernier commit sur
  `dev` du 2026-11-16 (MNV-987). C est actif ailleurs (sinistres, 1001 → 1002), pas sur ce dépôt.
- **→ Dev A (mise à jour complète le 2026-11-25, à la fin du lot 6 amendé ; les précédentes : 2026-11-24, fin du lot
  6 ; 2026-11-17, fin du lot 3 ; D-L2-5, D-L3-6 : avant le 04/12) : le distributeur, l'assurance reprise de C, le
  bilan repris de B, et ce que D tient d'autre.** La synthèse
  d'abord, puis le détail par sujet (les sous-points qui suivent).
  - **Dépôts tenus par D** : `reseau-service` (3419), `prospera-ventes-service` (3412 : `commande`, `facturation`,
    `approvisionnement`, `entrepot`), `prospera-terrain-service` (3413 : `terrain`, `conquete-objectifs`),
    `prospera-recouvrement-service` (3414), `prospera-pilotage-service` (3415), `prospera-croissance-service` (3416),
    `prospera-assureur-fictif` (3411, reçu de C), `prospera-notification-service` (3008, reçu de B), **et depuis le lot
    6 (D-L6-3) `prospera-sinistres-service` (3409, modules `sinistres` et `expertises`) et `prospera-assurance-service`
    (3013)**, **et depuis le lot 6 amendé (D-L6-5) `prospera-bilan-service` (3004, modules `bilan`, `consolidation`,
    `financement`), repris de B le 24/11 : il revient à la décision du prochain plan** (dernier commit de D sur `dev` :
    `4317dd2`, aucune PR de D ouverte ; le checkout du poste garde les deux brouillons non suivis `cr-map.txt` et
    `cr-postes.txt`, laissés) ; `prospera-expert-comptable` porté le temps de 1072 seulement (Q-D-13) ;
    `prospera-dossier-service` et `prospera-paiement-service` prêtés pour 1073 et **rendus à B** ; dans
    `prospera-plateforme` : `series/`, `vocabulaires/`, `contrats/distributeur/`, `encours/`,
    `contrats/objets/reseau/`, `jeux-demonstration/grossiste-golfe*/` et `assurance-compagnie-demo-reduite/`, **et
    `contrats/assurance/`, `champs-sensibles/`, `classification-sante/`** (repris de C ; `prospera-liaison-assureur-service`
    reste à C). Étiquettes : `series-v1`,
    `series-v1.1`, `vocabulaires-v1`, `contrats-distributeur-v1`, `acces-distributeur-v1`, `encours-v1`,
    `objets-reseau-v1`, `jeu-grossiste-golfe-v1`, `jeu-grossiste-golfe-v1.1`, `jeu-grossiste-golfe-v1.2`,
    `calendrier-distributeur-v1`, `jeu-assurance-v1`, `conformite-portee-reseau-v1`. Fusion en « Rebase
    and merge » seulement ; branches `MNV-<n>` depuis `origin/dev` ; Node 24 pour les tests du client Kafka de Confluent
    (étage `verification` des Dockerfile).
  - **Livré** : lot 2 (1030 → 1044 : `reseau-service` complet, les cinq squelettes, `series-v1`) ; lot 3 (1045 → 1059) :
    vocabulaires et catalogue des faits, encours, garde-fous et plafond, séries hébergées sans perte, les 15 rôles dans
    les cinq services, la Reprise réseau, la commande (1), le jeu « Grossiste du Golfe » et ses routes C13, **la facture
    juste (1)** ; côté assurance : compagnie de démonstration, LC fictif refusé en réel, sa recette, prévenir l'assuré (1)
    et (2) ; **lot 4** (1060 → 1064) : le calendrier de l'organisation, la facture juste (2), la commande (2), la
    tranche de `reseau`, les comptes du jeu ; **lot 6** (1065 → 1071) : la facture juste (3) (mentions légales, PDF
    figé, lien public), l'avoir, la commande (3) (modifier une commande transmise), puis l'assurance : `sinistres` lit
    la provision en vigueur (1068), publie `sinistres.evaluation.arretee@1` (1069), lève une alerte bloquante (1070), et
    la mission d'expertise avec sa machine unique, l'évaluation qui l'attend (1071) ; **lot 6 amendé** (le 24 et le
    25/11) : le cabinet prévenu d'un renvoi KYC (1072), la facture qui lit sa fiche légale et ses comptes d'encaissement
    (1073), puis le bilan : les seuils de l'analyse (1076), l'alerte « capitaux propres < ½ capital » (1077), les
    contrôles d'intégrité de la liasse (1078), les amortissements rattachés aux postes (1118), la garde dans l'essai
    (1079), la consolidation à part (1074), les routes d'instance `export`, `sante`, `migrer` (1075). Détail et SHA :
    « État », plus haut.
  - **Mise en service d'un client qui quitte Sage** (réponse de l'utilisateur à Q-D-10, 2026-11-18) : la reprise du
    dernier numéro de facture (`facturation.suite-numerotation@1`, EPIC-244) se pose **avant sa première facture** ; à
    la liste de mise en service du distributeur de février.
  - **Le calendrier de l'organisation** (STORY-1060, lot 4 ; `terrain` `dev` 17bdba7, plateforme `8c61c48`) : la règle
    est `prospera-plateforme/contrats/distributeur/src/calendrier.ts` (`calendrier-distributeur-v1`), copiée à l'octet dans
    `terrain/src/socle/calendrier/` (empreinte dans `src/calendrier.invariant.spec.ts`) ; `pilotage` la copiera pour
    compter les jours ouvrés du mois (FR-85) et lira le calendrier de `terrain` (route ou fait à ajouter, D-1060-10). Le
    paramètre est `terrain_parametres` (`src/modules/terrain/parametres/`) : les distances et le géorepérage de `terrain`
    (AD-12) s'y ajoutent comme clés de plus (valeurs complètes à chaque version). Un plan de journée garde
    `parametresVersion` ; un plan créé ailleurs qu'à l'import (EPIC-233) se datera par `dateDuPlanDeJournee`.
  - **Ce qui reste, dans l'ordre conseillé (mis à jour le 2026-11-25, fin du lot 6 amendé)** — d'abord le bilan et les
    demandes ouvertes, puis les restes nommés par les fiches 1065 → 1071 et la liste d'avant (qui garde son
    historique) :
    - **Bilan (`prospera-bilan-service`), dans l'ordre** : (a) **à placer** : `zone-franche-togo@1.1`, qui reprend la
      correction de la cascade des sous-totaux de `@2.2` (STORY-678) — une entité en zone franche n'a pas de liasse
      `valide: true` (constat de 1118 ; en attente de la décision de l'utilisateur) ; (b) le rapprochement de la liasse
      et de sa balance par l'empreinte, dès que STORY-1022 (C) est livrée (D-1078-10) ; (c) les droits C7
      `consolidation:*` au catalogue d'auth (B), puis un droit par route (D-1074-4), et `consolidation` dans
      `INSTALLATION_SERVICES` de la recette (B) ; (d) les routes d'instance de `consolidation` et de `financement`
      (export, import, effacement, santé, `migrer`), sur le patron de 1075 ; (e) les contrats d'export et de `migrer`,
      quand B les publie (Q-D-19, Q-D-20) : recopie à l'octet, CSV, pagination de l'export ; les commentaires « à créer »
      du manifeste `bilan` à sa prochaine révision ; (f) l'alerte « ½ capital » sur un dossier client, dès que B publie
      sa forme juridique et son capital (D-1077) ; les seize indicateurs de l'analyse sans repère (Q-D-14) ; (g) le
      consommateur de `fiscal.declaration.deposee` hors de la règle de l'essai (D-1079-5).
    - **Facture (`ventes`), restes de 1073** (D-1073-12) : le numéro complet imprimé si le PO le veut (Q-D-15, une donnée
      non secrète déclarée chez `paiement`, B) ; la republication des comptes déclarés avant 1073 (B) ; l'écran des
      paramètres de la facture (A ou D, front) ; le statut et le libellé d'un compte retiré (`paiement`, B) ; 1072 : une
      pile qui veut l'e-mail du renvoi KYC pose `ESPACE_KYC_URL`.
    - **Demandes ouvertes chez B** : `dossier-service` — la règle de l'essai (KYC non lu, 1079) et la forme juridique
      (et le capital) des dossiers clients publiés (1077) ; recette — `INSTANCE_ESPACE=ESSAI` sur le bilan de l'essai
      (1079) ; `paiement` — le consommateur de `facturation.avoir.emis@1` (1066, rendu à B) ; catalogue — les recopies
      des manifestes `facturation` 1.2.0 et `paiement` 1.1.0 (1073). **Chez C** : la recopie à l'octet des paquets
      révisés par 1076, 1077, 1078 et 1118 (quatre artefacts, `smt-togo-1.0.json` compris) ; STORY-1022 (l'empreinte de
      la balance, avec son algorithme et sa version) ; la règle de l'essai (KYC non lu) dans `balance-service`.
    - **Questions au PO ouvertes** : Q-D-14 (repères de l'analyse sans source), Q-D-15 (numéro de compte imprimé), Q-D-16
      (capitaux propres des art. 371 et 664), Q-D-17 (KYC sauté dans l'essai, AD-15), Q-D-18 → 20 (l'export de
      l'utilisateur, la forme de l'export, le contrat de `migrer`) ; chacune a son défaut appliqué. Q-D-12 et Q-D-13 sont
      répondues ou closes.
    - ~~**Placée** : **STORY-1072**~~ **livrée le 2026-11-24** (notification #92, expert-comptable #11) — la demande de B (STORY-1103) : le cabinet prévenu par e-mail d'un renvoi de son
      dossier KYC (modèle `kyc-dossier-renvoi-correction` dans `notification`, consommateur de
      `kyc.correction.requested@1` dans `prospera-expert-comptable`, preuve AC-5 dans mailhog) ; voir « Réponses aux
      demandes reçues ».
    - ~~**Placée** : **STORY-1073**~~ **livrée le 2026-11-24** (dossier #58, paiement #125, ventes #16, plateforme #40) — la facture lit sa fiche légale (Q-D-12 répondue par l'utilisateur, D-Q12-1) :
      l'identité légale projetée du dossier propre de l'organisation (`dossier-service`), les coordonnées de paiement
      des comptes d'encaissement de `paiement` ; le DAF ne choisit plus que le ou les comptes imprimés ; la fiche saisie
      en 1065 n'est plus lue. **D fait aussi les deux côtés producteurs** (consigne de l'utilisateur du 24/11 (soir) : « gère tout cela dans la story 1073 sans attendre la livraison de B ») :
      les champs légaux dans `DossierEtatV1` (`dossier-service`) et la publication des comptes d'encaissement
      (`paiement`), après la passation de B limitée à 1073 ; fiche à écrire juste avant de coder.
    - **Distributeur**, dans l'ordre : (a) **l'envoi de la facture par `notification`** (D-1065-14 (2) : le geste
      « envoyer », lien public, WhatsApp puis SMS, e-mail avec le PDF ; `ENVOYE` / `ECHEC`) ; (b) **l'avoir (2)**
      (D-1066-14 : la demande du comptable validée par le DAF, `IMPUTE` / `REMBOURSE` lus chez `paiement`, le retour en
      stock, `facturation.facture.changed@1`, l'envoi et la liste des avoirs, les avoirs du freelance, les routes C13) ;
      (c) **la commande (4)** (D-1067-16 : ajouter un point de stock ou vider un bon d'une `VALIDEE`, la modification qui
      attend la réservation, `commande.commande.changed@1`, la modification par l'application terrain, la facture
      complémentaire), puis la livraison et le reliquat (`entrepot`) et la facture par livraison, l'allocation du matin,
      la remise, la dérogation (D-1062-12) ; (d) la liste des factures, les balances, la proforma, le lien de paiement,
      les routes C13 de `facturation` (D-1065-14 (3)–(5)) ; (e) les portées des comptes du jeu (3 bis, plus bas) ; (f)
      les consommateurs `pdv`, `catalogue`, `stock` et les routes C13 des autres modules (4), (5) plus bas.
    - **Assurance**, dans l'ordre : (a) **la mission (2)** (D-1071-12) : la contre-expertise qui ouvre sa mission
      (FR-66, `CONTRE_EXPERTISE_NON_AUTORISEE`, la contestée `ARBITREE` à sa validation), le passage outre du `RESP` sur
      un complément non revenu (FR-67), les seuils et le classement de la désignation (FR-62, FR-59 : validation du
      `RESP`, externe au-delà de 3 000 000), le rapport déposé dans `ged` par la mission (`expertises.rapport.depose@1`),
      les honoraires (cinq montants, visa, FR-68, FR-182), le retard de rapport (FR-184) ; (b) **`expertises` lit le
      dossier** (`sinistres.dossier.changed@1` : existence, volet, portée de l'agent, D-1071-11) et la provision pour le
      budget indicatif (D-1068-11, FR-185) ; (c) **la mission médicale** (FR-63, FR-63a : sous-étapes, convocation,
      `MED`, santé ; D-1071-5) ; (d) les autres alertes de FR-55 (vol sans plainte, seuils d'`alertes_instruction`) et
      l'écran « Lever » (D-1070-11) ; (e) « en attente du `RESP` » au dossier (`assurance.provision.a-valider@1`, amender
      la spine, D-1068-6, D-1068-11) ; (f) le « montant validé » du C-14 (`sinistres.decision.validee@1`, D-1069-11) ; (g)
      les routes C13 et les vérifications d'`expertises` (manifeste), la proposition de l'IA (`SUGGEREE`, FR-58), le
      portail des cabinets (AD-15), les écrans (coque `prospera-app`).
    - **La liste d'avant (lots 3 et 4)** : (1) ~~la facture juste (2)~~ **livrée par 1061** (suite de Sage, format,
    `PARTIELLE`/`PAYEE`) ; ~~la facture juste (3)~~ **livrée par 1065** (mentions légales en paramètre, PDF figé, lien
    public d'AD-33 ; reste l'envoi par `notification`, D-1065-14) ; puis, dans l'ordre de D-1061-12 : l'avoir ; la facture par livraison et `SANS_BON` (après la commande (2)) ;
    la liste des factures et les balances ; (2) ~~la commande (2)~~ **livrée par 1062** (`CMD-`, `TRANSMISE`, annuler) ;
    **la commande (3)** et suivantes, dans l'ordre de D-1062-12 : modifier, livraison et reliquat (avec `entrepot`, puis la
    facture par livraison), allocation du matin, remise, dérogation ; détail plus bas, « La commande (2) » ; (3) ~~les remplaçantes d'EPIC-227~~
    **la tranche de `reseau` livrée par 1063** (gabarit à zones à plat, zones et lieux rattachés du jeu, routes C13) ;
    restent, dans `reseau`, les commerciaux du jeu, le consommateur de `pdv.point-de-vente.changed@1`, les faits
    d'entrepôt de `stock`, l'export et la santé C13 (D-1063-12) ; **(3 bis) avant que la démo se joue : les portées des
    comptes du jeu dans `reseau`** (D-1064-8 ; un objet de plus dans la part `reseau`, 1.3.0) : chaque agent → sa zone,
    Yawa → `LOME-CENTRE`, Ayité, Akossiwa, Mensah → `TOTALE` ; sans elles, un compte du jeu ne voit aucun point de vente
    (échec fermé) ; avec elles, les commerciaux du jeu dans `reseau` (même identité que leur compte) ; puis, quand B aura
    `comptes` dans `jeu-demonstration@1`, **déclarer `comptes.json` dans `jeu.json`** (D-1064-4) ; (4) les consommateurs qui
    rempliront les read-models aujourd'hui remplis par personne (`pdv`, `catalogue`, `stock`) ; (5) les routes C13 de
    `facturation`, `approvisionnement`, `entrepot`, `conquete-objectifs` ; (6) les dettes héritées de `notification`
    (4 suites e2e rouges). Les restes nommés par story, dans les fiches : D-1061-12 (la facture), D-1062-12 (la
    commande), D-1063-12 (`reseau`), D-1064-9 (les comptes du jeu).
  - **Demandes ouvertes chez les autres groupes** (détail dans « Demandes aux autres groupes ») : **chez B (lot 6)** —
    **le consommateur de `facturation.avoir.emis@1` dans `paiement`** (STORY-1066, point (3) : après le lot 6 de B,
    D-979-14 ; d'ici là, le reste dû lu chez `paiement` ne baisse pas après un avoir), `terrain:parametres:modifier`
    (1060), `comptes` dans `jeu-demonstration@1` (1064) ; **chez C (lot 6)** — consommer `sinistres.evaluation.arretee@1`
    pour l'envoi C-14 (1069, information) ; **chez B (lots 3 et 4)** — le jeu
    « Grossiste du Golfe » (README, `INSTALLATION_SERVICES` avec `commande` et `terrain`, comptes du jeu : STORY-972
    annoncée), **le consommateur de `facturation.facture.emise@1`** (charge fixée par 1059), le crédit du tiers (2)
    (`paiement.credit-tiers.changed@1`) ; **chez C** — la part Prospera de l'annexe E et trois écarts du générateur
    (documents C-10, noms, garantie de 9002), l'enregistrement du destinataire de l'assuré (1051), les consentements et
    l'accusé (1054), la suite de conformité de la portée pour `sinistres` (C-1004) ; **chez A** — assembler la recette de
    la démo assurance (information).
  - **Questions au PO, avec le choix retenu par défaut** (détail dans « Questions à l'utilisateur ou au PO ») : Q-D-4
    (encours certain pour le plafond), Q-D-5 (`commande:parametres:modifier`, DG et `DIST_ADMIN`), Q-D-6 (seul le numéro
    officiel est facultatif à l'assuré), Q-D-7 (la recette lit la personne par son rôle), Q-D-8 (`objets-de-l-annexe-c`
    vert sans documents), Q-D-9 (dimanche chômé, samedi travaillé), **Q-D-10** (la série `FAC-` démarre à 0 sans reprise
    de Sage), **Q-D-11** (les jours fériés du calendrier par défaut : du lundi au samedi travaillés, dix fériés du Togo),
    **Q-D-12** (la fiche légale de l'organisation saisie par le DAF dans les paramètres de la facture, D-1065-2) ;
    **Q-D-13** (qui tient `prospera-expert-comptable` : choix par défaut, D y porte le consommateur de
    `kyc.correction.requested@1` pour 1072).
  - **Pièges** : la section « Pièges rencontrés » (par story, la plus récente d'abord). À lire avant tout : le verrou
    Docker du poste et les commandes courtes (1058-5, 1055-2), les fins de ligne et `git archive` (§1.7), les mutations
    qui rougissent sur une compilation (1053-2, 1058-2, 1059-1), `--load` au `docker build` (1056-1), Karapace qui
    répond 500 juste après `healthy`, `pino-pretty` absent de l'image `runtime` (1052-2, 1058-1).
  - Le détail, sujet par sujet :
  - `reseau-service` complet pour le lot (EPIC-044 → 053) : `dev` 5922180 ; contrat `reseau.portee.changed@1` publié
    et au registre ; suite de conformité `conformite-portee-reseau-v1` ; C-1004 est le premier consommateur attendu.
  - Les cinq services du distributeur en squelette (garde par module, profil, manifestes, piste d'audit chaînée,
    aucun import croisé) : ventes 3412, terrain 3413, recouvrement 3414, pilotage 3415, croissance 3416.
  - `prospera-plateforme/series/` : `series-v1` (STORY-1044) et **`series-v1.1`** (STORY-1052, `dev` 1fe8c5e),
    copiée dans ventes (`src/socle/series/series.ts`, empreinte `68833b1a…` figée par `src/series.invariant.spec.ts`).
    **Les séries hébergées** (STORY-1052) :
    - **Émettre un numéro** = `NumerotationDesSeries.emettreDansUneTransaction(module, organisationId, serie,
      travail)` : la transaction (`majority`) porte le numéro ET la pièce que `travail` écrit avec la session ; le
      numéro est confirmé dans l'ancre après l'acquittement ; une transaction périmée (`SERIE_INSTABLE`) est rejouée.
      **1056** l'emploie pour `BL-` (série `bons-livraison`, déclarée par `SeriesDeCommande`) ; `facturation`
      déclarera ses séries de même (`declarer('facturation', { … })`). Ne jamais tirer un numéro hors d'elle.
    - **L'hébergé est une configuration** (AD-26) : `SERIES_ANCRE_URI` (l'ancre, une base **hors** de celle du
      service ; en production, celle de la plateforme Money Vibes), `MONGODB_MEMBRES_PORTEURS_MIN=3` ; sans elles, le
      service se comporte comme `series-v1` et le dit (`SERIES_SANS_ANCRE`). Profil de pile :
      `docker-compose.heberge.yml`.
    - **Une restauration se voit seule** : au démarrage (avant d'écouter) ou à l'émission, la série est relevée au
      maximum de l'ancre, le trou est déclaré (`GET /api/v1/commande/series`), tracé dans `commande_audit` et signalé
      `SERIE_DERIVE` au journal (l'alerte d'AD-32, à brancher sur la supervision). Le résidu (une panne entre
      l'acquittement et la confirmation, puis une restauration) est écrit dans la fiche (D-1052-6).
    - Reste : publier `commande.serie.changed@1` (1056, avec le manifeste), remettre chaque jour la tête à l'agent
      (EPIC-148, B), brancher l'alerte `SERIE_DERIVE` sur la supervision du moteur (AD-40) ; la route de recette
      (`SERIES_EMISSIONS_DE_RECETTE`, jamais en production) sert les recettes de restauration.
  - `prospera-plateforme/vocabulaires/` (`vocabulaires-v1`) et `contrats/distributeur/` (`contrats-distributeur-v1`),
    STORY-1045, `dev` baa38dd : le vocabulaire par verticale et la garde du catalogue des faits d'AD-20. **Aucun
    service ne les copie encore** : chacun les copie à l'octet (empreintes dans `stories/STORY-1045.md`) avec sa
    première story qui affiche un libellé ou publie un fait, et rejoue `verifierFaitsDuModule` sur la clause C5 de
    chacun de ses manifestes. Les 13 faits « nouveaux » d'AD-20 manquent encore aux manifestes (PR d'AD-27).
  - ~~`vocabulaires/` et `contrats/distributeur/` dans la plateforme (D-1042-3)~~ : **soldé par STORY-1045**.
  - `prospera-plateforme/encours/` (`encours-v1`, STORY-1047, `dev` b061cec) : **la seule règle de calcul de
    l'encours** (AD-9), pour `commande`, `pdv` et `recouvrement`. **`ventes` la copie depuis STORY-1049**
    (`src/socle/encours/`, empreintes figées par `src/encours.invariant.spec.ts`, vecteurs d'or rejoués) ; `pdv` et
    `recouvrement` la copieront de même. Ce qui en est exclu et pourquoi : D-1047-3. Reste à y ajouter, en `1.x`, l'exclusion du
    montant dérogé pour l'évaluation du blocage (avec la story de `recouvrement`). La correspondance avec les faits de
    B-963 et B-965 est **faite par 1059**, chez le consommateur (`src/modules/commande/credit/faits-lus.ts`).
  - ~~Le volet Reprise de l'import réseau (D-1041-3)~~ : **soldé par STORY-1055** (`dev` c62f586 → d31f744) :
    - **la cible** : `src/modules/reseau/reprise/`, sur `src/vendor/kit-cible/` (`kit-cible-v1.0.1`, empreintes dans
      `src/reprise.invariant.spec.ts`). Pour passer à une version suivante du kit, recopier toute la distribution à la
      nouvelle étiquette (`git -c core.autocrlf=false show`), refiger les empreintes, puis rejouer
      `test/integration/reprise-conformite.int-spec.ts` sans y toucher ;
    - **les schémas** : écrits dans `prospera-plateforme/contrats/objets/reseau/` (`objets-reseau-v1`, `a458b26`).
      Une mineure (`zone@1.1`) se publie là, s'étiquette, puis se recopie dans `reprise/objets/` avec `ORIGINE.json` ;
    - **le moteur des zones** (`import/moteur-des-zones.ts`, `regles-des-zones.ts`) est le seul chemin d'une zone en
      nombre. Un redécoupage ou un import futur passe par lui ;
    - restent hors de la reprise : agences (avec la microfinance), portées (AD-8), responsable, affectations antérieures
      (une mineure `commercial@1.1`), déplacement ou fermeture d'une zone existante (actes de Prospera) ;
    - pour la Reprise (`reprise-service`) : un lot par sorte d'objet, car la version vaut par `lotId` (D6 du kit). Les
      zones partent avant les commerciaux, le parent avant l'enfant.
    ~~D-1034-5, D-1032-2, D-1030-2~~ : **soldées par STORY-1050** (`dev` a3d2f59, 49c4d01) :
    - la garde de `reseau` lit l'état publié seul (`src/socle/etat-des-modules/`, projection `socle_etats_publies`,
      copie `src/vendor/garde-etat-publie/` à `garde-etat-publie-v1`) ; `socle_etat_des_modules` (ancienne projection
      d'`entitlement.changed`) n'est plus lue : la supprimer d'une base existante est sans risque ;
    - les droits viennent de `/moi/droits` (`src/socle/droits-du-membre/`, `AUTH_SERVICE_URL` requise) ; aucune table
      de rôles dans le service ; **1053** n'aura qu'à vérifier que la table d'accès de B-960 rend les cinq `reseau:*`
      aux bons rôles (rien à coder côté garde) ;
    - le commercial suit son compte (`personnes/comptes-des-commerciaux.ts`, suites inscrites dans
      `socle/identite/suites-de-l-identite.ts`) ; `comptePublie` retenu sur la fiche ;
    - la doublure de recette de `/moi/droits` est dans l'émetteur du profil `recette` (revendications
      `droitsDeRecette`, `droitsHorsJetonDeRecette`).
  - Outils : banc HTTP d'intégration sur MongoDB réel (`test/integration/application-http.ts`), émetteur de jetons de
    recette (profil compose `recette`), Karapace (profil `registre`).
  - **Assurance (lot 3), pour mémoire** : D tient aussi `prospera-assureur-fictif` (la démo, EPIC-204), qui n'est pas
    du distributeur ; le jeu de l'assurance et les routes C13 y sont depuis STORY-1046, le refus de l'espace réel
    (`INSTANCE_ESPACE`, sortie 78) et la remise à zéro qui rejoue les quatre scénarios depuis STORY-1048 (`dev`
    4f4aa89) ; la recette de la démo (`npm run recette:demo`, table de l'annexe E classée), les cinq routes de
    vérification C13 et la boîte aux lettres fermée après un effacement depuis STORY-1057 (`dev` f9bbea5). Ce qui
    reste à l'assurance de D : rien d'ouvert dans le dépôt ; les demandes à C (documents C-10, noms, garantie de 9002)
    changent le générateur de C, que D recopie alors à l'octet (empreinte du jeu à refiger).
  - **Les garde-fous de `commande`** (STORY-1049, `ventes` `dev` c8f5fd2), `src/modules/commande/garde-fous/` :
    - paramètres versionnés (`commande_parametres`, une version immuable par changement, la première écrite à la
      première lecture) ; changés par `TENANT_ADMIN` jusqu'à 1053 ; un acte garde sa `parametresVersion` ;
    - le crédit se lit par le port `SourcesDuCredit` dans des read-models **remplis par personne aujourd'hui** :
      `commande_plafonds` (projection future de `pdv.plafond.changed@1`, avec `suspendu` = crédit bloqué, **toujours
      remplie par personne** hors du jeu C13), `commande_creances`, `commande_credits_tiers` et
      `commande_sources_encours` : **remplis depuis 1059** par le consommateur de `paiement.creance.changed@1` (sans
      Créance projetée pour l'organisation, la source reste `ABSENTE` et la commande à crédit est refusée
      `ENCOURS_NON_INSTALLE`) ;
    - ~~l'acte reçoit la commande dans son corps (squelette, D-1049-9)~~ : **soldé par 1056** (voir « La commande (1) »
      plus bas) ;
    - l'adaptateur de `stock` est `ReservationStockNonBranchee` (motif `RESERVATION_NON_BRANCHEE`) tant que l'API de
      réservation de `stock` n'existe pas ; la projection des droits garde le voisin `stock` (`MODULES_VOISINS`).
  - **`prospera-notification-service` (reçu de B, lot 3), pour mémoire** : D y porte la communication de l'assurance
    (EPIC-220), pas du distributeur. Depuis STORY-1051 (`dev` b3d4388) : `src/domain/assurance/` (matrice statut →
    message, interdits, relances), `src/modules/assurance/` (consommateur de `sinistres.dossier.changed@1`, groupe
    `notification-assurance` ; route de service du destinataire, `sinistres-service` seul), file
    `notification:relances-pieces` (`adapters/bullmq/relances-pieces-*.ts`), neuf modèles `assurance-*` au socle,
    copie `src/vendor/classification-sante/` (à recopier et refiger si C change son registre). Depuis STORY-1054 (`dev`
    e0a50c0) : `assurance_messages` (journal des messages de l'assuré : voie, accusé calculé des `Envoi`, cloche),
    `assurance_consentements` (actes en ajout seul, deux finalités), `MessagesAssureService` (tout message de
    l'assurance y passe : relances comprises), `FinsDeChaine` dans `envois` (l'assurance s'y inscrit ; un autre module
    peut le faire), trois routes de la même porte de service (`sinistres-service` seul). Reste : WhatsApp et ses
    modèles approuvés (D-1054-12), le courrier avec preuve, un fait d'accusé poussé si C le demande, l'effacement des
    destinataires de l'assuré par les droits des personnes (dette de 1051, toujours ouverte).
    Dettes héritées : 4 suites e2e rouges (voir « Pièges ») ; ouvert de la passation de B (vérification des sorties
    d'essai, bascule de la garde sur l'état publié seul).
  - **L'accès des cinq services** (STORY-1053, EPIC-223) :
    - **la règle** : `prospera-plateforme/contrats/distributeur/src/acces.ts` (`acces-distributeur-v1`, e3727f8),
      copiée à l'octet dans `src/socle/acces/acces-distributeur.ts` de chaque service (empreinte dans
      `src/acces.invariant.spec.ts`) ; le dossier `src/socle/acces/` est **le même dans les cinq** : une évolution se
      fait dans `ventes`, puis se recopie dans les quatre autres (vérifier avec `diff -r`) ;
    - **une route neuve** déclare `@ExigeDroit('<droit du manifeste>', …)` (l'un suffit) ou `@ExigeUnDroitDuModule()` ;
      sinon `src/acces.invariant.spec.ts` rougit. Les droits viennent de `/moi/droits` ; jamais de `roles`,
      `perms[]` ou `roleMetier` ;
    - **la portée** : `PorteesDesMembres.portee(org, userId, 'LECTURE'|'ECRITURE')` (échec fermé), ou
      `.condition(org, userId, sorte, '<champ du nœud>')` à **ajouter** à la condition d'organisation ; lecture hors
      portée ⇒ 404, écriture ⇒ 403 `HORS_PORTEE` (patron : `commande`, `garde-fous.service.ts`) ; les douze autres
      modules l'appliqueront avec leur première route de données ;
    - **une donnée privée** : la déclarer dans les champs privés du module (`ChampsPrives`, patron
      `commande/garde-fous/donnees-privees.ts`) : elle est retirée de la réponse (clé absente) et sa consultation
      journalisée (`DONNEE_PRIVEE_SERVIE`) ;
    - **recette** : l'émetteur de jetons de 1053 dérive les droits de chaque rôle de
      `auth-service/src/modules/rbac/table-d-acces-distributeur.ts` (scripts décrits dans la fiche) ; un vrai
      auth-service se branche par `AUTH_SERVICE_URL` et `AUTH_JWKS_URI`.
  - **La commande (1)** (STORY-1056, `ventes` `dev` 10b8ba5 → 7221f4c), `src/modules/commande/commandes/` :
    - **la saisie** (`commandes.service.ts`) lit le point de vente dans `commande_points_de_vente` et les prix dans
      `commande_prix` : **personne ne les remplit encore**. Les consommateurs de `pdv.point-de-vente.changed@1` (nœud,
      point de stock source) et de `catalogue.grille.publiee@1` (prix « ce client » et société, unité, **taux de TVA du
      paquet fiscal**, version de grille) sont à écrire quand `pdv` et `catalogue` publieront ; sans document,
      `POINT_DE_VENTE_INCONNU` ou `ARTICLE_SANS_PRIX` (échec fermé) ;
    - **la validation** : `CommandesDuModule.valider` construit l'acte depuis la commande (`entreeDe`, déterministe) et
      appelle `GardeFousDeCommande.valider` avec `dansLaTransaction` (le lien de la commande) ; l'engagement part dans
      l'outbox de la même transaction ;
    - **l'émission** (`emission-des-bons.service.ts`) : seul chemin d'un numéro `BL-`. Elle tourne après la réservation
      (validation) et après la reprise ; un bon déjà émis annule la transaction (le numéro n'est pas engagé) ;
    - **les transitions** sont une donnée (`transitions.ts`, `transitions-commande@1`) : la commande (2) y ajoute ses
      routes sans changer la table (ou publie une v2 que les commandes neuves portent) ;
    - **l'outbox** est au socle (`src/kafka/outbox/`) : un module neuf (`facturation`) déclare son énumération de
      topics dans `topics.ts`, ses schémas dans `contrat/schemas/`, et l'invariant `contrats-distributeur.invariant`
      exige le manifeste et le catalogue ;
    - **recette** : `COMMANDE_RESERVATION_STOCK=recette` (refusé en production) réserve tout ; la surcouche de pile
      (émetteur de jetons, Karapace) et le script de recette sont décrits dans la fiche ;
    - **reste (la commande (2), remplaçante)** : `TRANSMISE` (terrain, WhatsApp transmis, `PRIX_CHANGE`,
      `COMMANDE_PROBABLEMENT_DOUBLE`) ; modifier, annuler (delta de réservation, bons `ANNULE` qui gardent leur numéro,
      historique) ; remise et décision ; dérogation au plafond et son fait ; numéro `CMD-` ; `commande.commande.chiffree@1`,
      `.changed@1`, `.annulee@1` ; marge (coût de `stock`) ; livraison et reliquat (`livre@1`) ; allocation du matin ; PDF
      du bon ; alertes à N jours ; les consommateurs qui remplissent les read-models ; la rétention sans expiration du
      topic `commande.serie.changed` (réglage du broker) ; l'API de réservation de `stock`.
  - **Le jeu « Grossiste du Golfe » et les routes C13** (STORY-1058, étiquette `jeu-grossiste-golfe-v1` ; ventes
    `dev` 7f674ef, terrain `dev` 068e1c0) :
    - **le jeu** : `prospera-plateforme/jeux-demonstration/grossiste-golfe*/` ; le régénérer :
      `node jeux-demonstration/grossiste-golfe/generateur/generer.mjs <dossier> PETIT|MOYEN|GRAND`, puis
      `node --test …/generer.test.mjs` (les empreintes des `jeu.json` y sont figées : une version neuve du jeu les
      refige et change `version`) ; une part de plus (pdv, catalogue, stock, facturation…) s'ajoute au générateur, dans
      l'ordre des dépendances ;
    - **la règle des identifiants** : `src/socle/instance/identifiant-du-jeu.ts` (24 hex de
      `sha256("jeu-demonstration|<org>|<objet>|<clef>")`) ; tout module qui reçoit une part l'applique ;
    - **le socle C13** : `src/socle/instance/` (identique dans ventes et terrain, `diff -r`) ; un module de plus sert ses
      routes avec un contrôleur `@RoutesDInstance('<code>')` + `@AdmetIdentitesDeService('MOTEUR')`, une `PartDuModule`
      (objets, `ouVivent`, plan d'effacement), un invariant d'inventaire du plan, et son code dans
      `MODULES_AVEC_ROUTES_C13` (`src/droits-des-modules.ts`) ;
    - **la recette** : pilote de la partie A et surcouche (émetteur RS256, `INSTANCE_ESPACE=ESSAI`) décrits dans la fiche ;
    - **reste** : les routes C13 de `facturation`, `approvisionnement`, `entrepot`, `conquete-objectifs` ; ~~la part
      `reseau`~~ (**livrée par 1063**) ; les routes de lecture des tournées (EPIC-233).
  - **La facture juste (1)** (STORY-1059, `ventes` `dev` 1c1e944 → bd8d211), `src/modules/facturation/` et
    `src/modules/commande/credit/` :
    - **l'émission** (`factures/factures.service.ts`) : `POST /facturation/factures { commandeId }` facture une commande
      `VALIDEE` (option « dès la validation », AD-29 : quantités commandées, prix figés) ; la commande est lue dans
      `facturation_commandes_chiffrees` (projection de `commande.commande.chiffree@1`, jamais le code de `commande`) ;
      l'échéance vient de `facturation_conditions_reglement` (**remplie par personne** : projection future de
      `pdv.point-de-vente.changed@1` ; sans elle, `CONDITIONS_REGLEMENT_MANQUANTES`) ; le numéro `FAC-` est tiré dans
      la transaction de la facture (série `factures`, `SERIES_DE_FACTURATION`) ; clé d'origine `<commandeId>:facture`
      (index unique) ;
    - **la Créance** (`creances/`) : port `OuvertureDeCreance` (adaptateur HTTP vers `PUT
      {PAIEMENT_SERVICE_URL}/api/v1/creances/sources/FACTURE/{factureId}`, jeton du membre) ; `OuverturesDesCreances`
      note l'issue (`A_OUVRIR`, `OUVERTE`, `REFUSEE`) et relance en mémoire tant que le jeton vit ; après un
      redémarrage, une facture `A_OUVRIR` se reprend par le rejeu ou `POST …/factures/{id}/creance` — **jusqu'au
      consommateur de `facturation.facture.emise@1` chez B**, qui la rendra durable (même clé) ;
    - **la projection du crédit** (`commande/credit/`) : groupe `ventes-service.creances` sur `paiement.creance.changed`
      et `facturation.facture.emise` ; plus haute révision par Créance ; crédit du tiers = trop-perçu (B-965) ; sources
      de l'encours posées au premier fait de l'organisation ; l'engagement baisse du TTC à la Créance de la facture,
      une fois (`commande_factures.engagementSolde`) ;
    - **pour la facture par livraison (2)** : une seconde clé d'origine (`<livraisonId>:facture`), la quantité facturée
      par ligne de bon, la lecture de `commande.bon-livraison.livre@1` ; le mode se fige par commande (AD-29) ;
    - **recette** : pile `grp-d` avec le vrai `paiement` d'`origin/dev` (Mongo `rs-paiement` provisionné par ses
      scripts, Redis, `NODE_ENV=production`, `/health/live` : il est `unhealthy` par construction), KYC et droit
      `paiement` publiés sur Kafka, jetons à double audience (`ventes-service`, `paiement-service`) avec
      `perms: ['paiement:demande:emettre']` ; pilote et surcouche décrits dans la fiche 1059.
  - **La facture juste (2)** (STORY-1061, `ventes` `dev` 33bd0e7 → 68b293c), `src/modules/facturation/numerotation/` et
    `reglements/` :
    - **la suite de Sage** : `SuitesDeNumerotation.poser` est **le** geste ; le point d'import de la Reprise
      (`facturation.suite-numerotation@1`, EPIC-244) l'appellera tel quel (même corps). Une série de plus qui reprend
      Sage (avoir, proforma) s'ajoute à `SERIES_REPRISES` et à l'énumération de la route ;
    - **le format** se lit par `SuitesDeNumerotation.formatDe(org, série, session)` **dans** la transaction du numéro ;
      `mettreEnForme` / `lireLeNumero` (`numerotation/format.ts`) sont la seule règle ;
    - **le socle** : `NumerotationDesSeries.amorcerDansUneTransaction` (le compteur amorcé et l'écrit dans une même
      transaction ; plancher posé dans l'ancre après) ;
    - **le règlement** : `ReglementsDesFactures.reglement(org, factureId, echeanceLe)` ; la balance clients et la balance
      âgée liront `facturation_creances_lues` ;
    - ~~défaut latent nommé~~ (`ProjectionDuCredit.plusHauteRevision`, `CommandesChiffrees.appliquer`) : **corrigé par
      1062** (`dev` b9a82a6), prouvé rouge puis vert sur MongoDB réel ;
    - **recette** : `scripts/recette/1061/` (pile sans `paiement`, son fait publié par le pilote ; mutations).
  - **La commande (2)** (STORY-1062, `ventes` `dev` 339a1ad → f49f3a6), `src/modules/commande/commandes/` :
    - **le numéro `CMD-`** : série `commandes` de `SeriesDeCommande`, tirée dans la transaction de la saisie
      (`emettreDansUneTransaction`) ; une commande d'avant 1062 n'a pas de numéro (`null`) ;
    - **la commande terrain** : `TRANSMISE` dès la saisie ; `jugerLePrix` (commandes.service) relit la grille à la
      validation et pose `ecartDePrix` ; la confirmation cite la révision ; le double se cherche par `empreinteDuContenu`
      **dans** la transaction du numéro (le compteur sérialise deux transmissions) ;
    - **l'annulation** : `AnnulationDesCommandes` ; le port `ReservationStock.liberer` est celui que l'API de `stock`
      devra servir (même clé `<bonId>:<ligne>`) ; une ligne `A_LIBERER` se rend au rejeu de l'annulation ;
    - **facturation** lit `commande.commande.annulee@1` (groupe `ventes-service.commandes-chiffrees`,
      `facturation_commandes_annulees`) ; la fenêtre résiduelle (facture émise avant que l'annulation soit lue) est
      tracée `FACTURE_D_UNE_COMMANDE_ANNULEE` et se corrigera par l'avoir ;
    - **recette** : `scripts/recette/1062/` (pile sans `stock` ni `paiement`, adaptateur de réservation de recette).
  - **Les référentiels côté réseau** (STORY-1063, `reseau` `dev` 25de958 → 4b55ac1 ; plateforme 26977ca,
    `jeu-grossiste-golfe-v1.1`), `src/modules/reseau/instance/` et `src/socle/instance/` :
    - **la part du jeu** (`part-reseau.ts`) : `hierarchie` (le gabarit, `HierarchieService.configurerDansLaSession`),
      `zone` (moteur des zones, identifiant imposé `identifiantDuJeu(org, 'zone', clé)` ; une zone déjà là est gardée),
      `rattachement` (`RattachementsService.rattacherEnNombreDansLaSession` ; la zone vérifiée dans la transaction, car
      l'identifiant d'un nœud est un ObjectId que la vérification des références du socle ne voit pas) ;
    - **un objet de plus** (les commerciaux du jeu : `commercial`) s'ajoute à `partDuReseau` et au générateur
      (`PARTS`, part `reseau`), dans l'ordre des références ; le jeu change de version et ses empreintes se refigent ;
    - **le plan d'effacement** (`PLAN_DE_RESEAU`, `EXCLUES_DU_PLAN`) : une collection neuve du service rougit
      `plan-d-effacement.invariant.spec.ts` tant qu'elle n'y est pas (les constantes `COLLECTION_* = '…'` sont lues) ;
    - **le socle C13** est la copie de `ventes` (Ajv 8 dans `contrats-instance.ts`) : une évolution du socle se fait dans
      `ventes`, puis se recopie ici et dans `terrain` ;
    - **l'espace** : `KAFKA_ESPACE` (pas `INSTANCE_ESPACE`) ; **recette** : `scripts/recette/1063/` (pilote de la pile,
      mutations).
  - **Les comptes du jeu** (STORY-1064, plateforme `50c12a6`, `jeu-grossiste-golfe-v1.2` ; `ventes` `edb3f8f`) :
    - **le fichier** : `jeux-demonstration/grossiste-golfe*/comptes.json`, produit par le générateur (`COMPTES_DU_BUREAU`,
      `ROLE_METIER_DES_AGENTS`, `compteDeLAgent`), sans tirer un nombre ; le corps exact de `PUT
      /api/v1/interne/organisations/{org}/comptes-du-jeu` d'auth (B, STORY-972) : un champ de plus y est refusé ;
    - **la déclaration** dans `jeu.json` attend `comptes` dans `jeu-demonstration@1` (B) : ajouter alors l'entrée au
      manifeste dans `jeu()` du générateur, version 1.3.0, et refiger les empreintes de `generer.test.mjs` ;
    - **l'identité** : un compte d'agent = son commercial de `terrain` ; un compte du bureau a l'objet `compte` ; vecteurs
      dans `generer.test.mjs` et `ventes` (`src/socle/instance/identifiant-du-jeu.spec.ts`) ;
    - **les portées** des comptes dans `reseau` sont la suite (D-1064-8, « Ce qui reste » (3 bis)).
  - **Le lot 3 de D est fini.** **Le lot 4 de D est fini** (1060 → 1064, le 2026-11-18) : ~~les remplaçantes
    d'EPIC-227 (1063)~~ **livrée**, ~~les comptes du jeu (1064)~~ **livrée**. **Le lot 6 de D est fini** (1065 → 1071,
    le 2026-11-24).
  - **L'assurance reprise de C (lot 6), pour Dev A** :
    - **`sinistres`** : le dossier et sa machine (table `table-des-transitions-2026.2.json`, conditions lues dans les
      constats ou calculées : `CONDITIONS_CALCULEES` de `machine/machine.ts`, dont **`EXPERTISE_VALIDEE` depuis 1071**) ;
      toute écriture du dossier passe par `ecrireUneCommande` (version, piste chaînée, `dossier.changed@1`, faits de
      l'acte dans la même transaction) ; un fait d'un autre module s'applique par une commande du système (patron :
      `appliquerPieceControlee`, `appliquerMissionChangee`).
    - **Les consommateurs** (patron : `provision/consommateur-provision.service.ts`, `missions/consommateur-missions.service.ts`) :
      topic créé avant l'abonnement, `metadataMaxAge: 10_000`, relance avec recul, fait hors contrat écarté ; tests du
      client de Confluent sous Node 24 (étage `verification`).
    - **Les faits publiés** : schéma dans `prospera-plateforme/contrats/assurance/<module>/`, chaque champ classé au
      registre `classification-sante`, copie à l'octet dans `contrat/schemas/` (empreintes dans
      `ORIGINE-DES-SCHEMAS.json`) ; l'outbox du service sert `sinistres` ET `expertises` (`kafka/outbox/topics.ts`).
    - **`expertises`** : le référentiel des experts (1014 : `exigerDesignable`) et la mission (1071 : la machine en données
      `machine-des-missions-2026.1.json`, `jugerLActe` pur, `MissionsService`). Un acte de plus = une ligne de la table
      (et sa règle dans `jugerLActe`) ; une version neuve de la table se publie à côté, la mission garde la sienne.
    - **Bancs MongoDB** : une base par fichier, vidée entre deux tests (D-1070-10) ; jamais de DDL par test.
    - **Recettes** : `scripts/recette/1068` → `1071` (piles `grp-d`, pilotes Python, mutations).

## Demandes aux autres groupes

- **→ C (2026-12-22, FE-173) : trois points du cabinet** — (1) la réponse de `GET /cabinet/dossiers/{id}/missions` n'est
  pas décrite dans l'OpenAPI de cabinet-service (le front la type à la main, D-173-11) ; (2) le menu de l'app n'a pas de
  section Clients : « Temps » est rangé après « Dossiers clients » (D-173-1), à déplacer si la coque crée la section ;
  (3) l'onglet « Mission et factures » (FE-144) recevra le rappel du temps (budget en une phrase, « Démarrer le chrono sur
  ce dossier ») : D l'ajoutera quand l'onglet existera (D-173-2). Relire aussi le socle touché (« ⚠ Communs », 22/12).
- **→ D (2026-12-20, STORY-1309, poste 2) : FR-108, la route de disponibilité de `commande`** — trois états seulement (`DISPONIBLE`, `LIMITE`, `RUPTURE`), jamais un nombre de stock, calculés sur l'entrepôt source du Tiers, « non installé » sans `stock` ; elle lira `stock.disponible.changed@1`. Rien à coder tant que `stock` n'existe pas (aucun dépôt, aucune route) ; à écrire avec lui, avec un test de non-fuite sur les clés de la réponse. — ouverte
- **→ C (2026-12-19, vu aux captures de FE-170, hors FE-170) : coque à 360 px** — sur une page dossier, l'en-tête
  avec la pastille « Dossier actif » portait la page à environ 452 px de large, et le nom du dossier était coupé en « E… »
  dans la fiche (captures `cap170app/app-03-dossier-360.png`, front `77b40e3`). FE-077 (A, `dev` `01fbd4d`) annonce
  « l'en-tête ne déborde plus à 360 px » : à vérifier sur `dev` ; le nom coupé de la fiche reste à regarder.
- **→ A (2026-12-19, vu à la passe de FE-172) : deux gates rouges hors FE-172** — `e2e/gate/impot-a-payer.spec.ts:260`
  (FE-116) et `e2e/gate/regime-derogatoire.spec.ts:177` (FE-118) attendent `anneeExploitation` 3 (agréé le 12/06/2023,
  exercice ouvert le 01/01/2026) et fiscal-service (`origin/dev`) sert 4. À trancher : le test ou le calcul. Pour
  information, `lecture-statuts.spec.ts:440` (CORRECTIFS-1) lit une pièce de test dans le scratchpad d'une autre session.
- **→ A (2026-12-17, FE-172) : deux points du plan unique d'Ets Kossi** (`prototypes/exemples/generer-plan-dossier.py`) :
  (1) le compte propre `622300` « Loyer boutique Bè » est rangé sous `6223` « Locations de matériels et outillages » ; un
  loyer de boutique va sous `6222` « Locations de bâtiments » (employé par FE-149, 150, 169, 170, 171, 172) ; (2) `401`
  « Fournisseurs » et `4452` « État, TVA récupérable sur achats » diffèrent du plan publié (« Fournisseurs, dettes en
  compte », « T.V.A. récupérable sur achats » ; 4452 est repris par `comptes-de-facturation@1`). Ouverte, non bloquante.
- **→ B (2026-12-17, STORY-1282, poste 2)** : **déclarer au catalogue (1248) la capacité d'automatisation** du module
  `automatisations` (`{ secteur: 'cabinet', code: 'arbitrage', majeure: 1 }`, `SYNC`, `droitRequis`
  `automatisations:mandat:consulter`, aucune donnée d'entrée) : sans elle le port rend `CAPACITE_NON_DECLAREE` et les
  éléments de la file n'ont pas de proposition, donc aucune décision possible (fiche 1282, D-1282-11). Ouverte, non bloquante
  pour la PR de code.
- **→ A (2026-12-17, FE-171) : libellés du plan SYSCOHADA publié** (`balance-service`, paquet `syscohada-revise`,
  repris tel quel par `plans-publies.json` de la comptabilité) : `6051` « Fournitures non stockables -Eau » et `6052`
  « Fournitures non stockables - Electricité » ont un tiret court et pas d'accent, alors que `6053` porte « – Autres
  énergies ». Demande : « Fournitures non stockables – Eau » et « – Électricité ». Le prototype affiche déjà la forme
  corrigée ; l'app lit le libellé servi. Non bloquante.

- **→ B (2026-12-17, STORY-1281, poste 2)** : droits `automatisations:mandat:consulter`, `:mandat:delivrer`,
  `:mandat:revoquer`, `:interrupteur:basculer`, `:autorite:fixer`, `:execution:demander`, `:portee:portefeuille`
  (manifeste, catalogue de permissions, rôles du cabinet) ; claim `name` du jeton ; `codes-ia.json` v6
  (`AUTORITE_INSUFFISANTE`, `MODE_NON_PERMIS_CABINET`, `GRAMMAIRE_FERMEE`) ; référentiel des types d'action ; faits
  `ia.execution.demandee@1`, `ia.execution.terminee@1`, `action.executee@1`, `action.annulee@1` ; export par `public.ts`
  d'`ia` de la portée des dossiers (fiche 1281, D-1281-11). Ouverte, non bloquante pour la PR de code.

- **→ C (2026-12-17, STORY-1288) : envoyer la validation des lectures depuis `dossier-service`** (assistant « nouveau
  dossier », `ocr-profil`, `lecture-statuts`, panneau `dossier-lecture-statuts`) : côté serveur, après l'enregistrement
  du dossier, un envoi par pièce lue (`lectureId` + `{ champ, valeurRetenue }` des seuls champs repris) par
  l'événement `document.lecture.validee@1` (outbox) ; noms des champs dans `contrat/champs-lus.json`. Contrat :
  `stories/STORY-1288.md`, « Le contrat » et « Consommateurs ». Ouverte, lot 10.
- **→ A (2026-12-17, STORY-1288) : envoyer la validation des lectures depuis `balance-service`** — les trois demandes de
  A sont dans la fiche : `pieces/ocr/:lotId/appliquer` (un envoi par pièce appliquée, rien pour une pièce écartée),
  `profil-societe/ocr/:extractionId/appliquer` (deux routes, champs retenus seulement, à chaque lecture dont le type
  porte le champ, D-1288-9) ; balance de référence « OCR » et relevés du rapprochement vérifiés : aucune lecture de
  `document-service` derrière, hors champ. Voie : événement par l'outbox, jamais bloquant. Contrat :
  `stories/STORY-1288.md`. Ouverte, lot 10.
- **→ B (2026-12-17, STORY-1288, information pour 1274 et 1275)** : source `document` de la boucle locale (route
  `GET /api/v1/lectures/corrections`, paires prédiction / réalité) et colonnes proposées du `lot-export@1` (pseudonymes,
  k = 5, ni image ni texte complet, champs `personnel` en statut et écart seulement) ; le dépôt dans la file d'export
  est fait par 1275 (D-1288-7). `stories/STORY-1288.md` §3 et §4. Ouverte, lot 10.
- **→ B (2026-12-17, STORY-1288, arbitrage de Fable du 17/12) : retrait du consentement** — il arrête les exports à
  venir (la route de `document-service` ne rend plus rien pour la finalité retirée) ; **le sort des lots déjà déposés
  est à traiter dans 1275** (purge de la file, quarantaine côté `apprentissage-service` comme 1202). Aussi pour 1275 :
  champs `selon-tiers` en valeur seulement pour une personne morale avérée et derrière `EXPORT_VALEURS_TIERS`, coupé
  jusqu'à l'avis d'un juriste. `stories/STORY-1288.md` §4. Ouverte, lot 10.
- **→ C (2026-12-16, lettre de mission, demande de l'utilisateur) : la lettre adaptée pour un client** (ajouter, retirer
  une facultative, réécrire une clause pour une seule mission, sans toucher au modèle du cabinet ; marque « adaptée pour
  ce client », trace, refus nommés, effet d'un changement de modèle, assistant FE-190) et le modèle de base 2027.1 à
  variantes par famille : story backend à numéroter par C (§ 5.3) et amendement de FE-144 (§ 5.4) dans
  `coordination/recherche-lettre-de-mission-2026-12-16.md`. Ouverte.
- **→ B (2026-12-16, 1279 → 1281) : capacités dans `prospera-ia-service` `src/modules/ia/capacites/` — prêt de ce dossier demandé (ou capacités écrites par B) — ✅ servie (prêt accordé ; ia #8, `d2d2021`).**
- **→ B (2026-12-16, 1279) : le droit IA des rôles du cabinet dans le jeton — ✅ servie (auth #79, `1b78320`).**
- **→ B (2026-12-16, 1279) : N0 « rien à proposer » — ✅ servie par 1248 (ia #14, `458feda`, `rienAProposer`) ; lu par la comptabilité (#63).**
- **→ B (2026-12-16, 1279) : recopie du manifeste `comptabilite` 0.25.0 au catalogue — ✅ servie (catalogue #148, `c46a390`).**
- **→ B (2026-12-16) : passation limitée de `prospera-comptabilite-service` pour 1279 et 1280, prise par D — ✅ rendue à B le 19/12 (1279 #63, 1280 #68 fusionnées).**
- **→ B (2026-12-19, 1280) : recopie du manifeste `comptabilite` 0.26.0 au catalogue — fusion comptabilité #68, `dev` `47a8224e04f75b2eb09bf1c5abdfd263f6ab17a6`** (source : `prospera-stories` `manifestes/comptabilite.manifest.ts` 0.26.0, identique à `src/module.manifest.ts`). ✅ servie (catalogue #151, `bac5bc2`).
- **→ A (2026-12-16, FE-191, écart) : l'en-tête de l'Atelier écrit « Dossier : Ets Kossi Distribution · exercice 2024 »
  en dur** (code commun de l'Atelier), alors que le brouillard et les propositions de FE-191 sont de décembre 2026 :
  l'en-tête doit suivre l'exercice des données de la vue. Non touché par D. Ouverte, non bloquante.
- **→ B et D (2026-12-16, FE-192, D-192-2 tranchée par Fable) : les types sous mandat (lettrer, inscrire au brouillard)
  sont à déclarer au référentiel des types d'action dans une autre catégorie que `JURIDIQUE_OU_FINANCIER`**, sinon
  `TYPE_NON_AUTONOMISABLE` les refuse. Ouverte, à servir avec STORY-1281 / 1282.
- **→ D (2026-12-16, note pour STORY-1281, Q-D-57 tranchée par Fable)** : autorité de délégation par associé dans le
  profil du cabinet, fixée par le titulaire sans valeur par défaut, en cumul (somme des plafonds mensuels des mandats
  actifs), refus nommés (« Aucun plafond de délégation n'est fixé pour vous… », « Vous avez déjà délégué X F sur Y F… »),
  retombée en « à valider » des mandats en excédent si elle baisse (notifiée), trace « par Prénom Nom, le … » ;
  exécutions et file filtrées par dossiers en charge pour un collaborateur (D-192-1) ; élément d'arbitrage issu d'une
  proposition hors décision groupée (D-192-3). `frontend-stories/FE-192.md`.
- **→ A (2026-12-16, FE-191, information) : FE-181 cite « Règle R-07 · SOTOCO → 601 » et « L-01 »**, absentes des
  règles numérotées de FE-170 (n° 1 → 9) ; FE-191 affiche « Règle n° k · … » de FE-170 : harmoniser l'étiquette dans
  FE-181 (ouverte, non bloquante).
- **→ B (2026-12-16, FE-191, FE-192, `contrats-ia-v2`) : à prévoir en v3** — liste publiée des motifs de rejet
  (`MOTIF_HORS_LISTE`) ; codes `AUTORITE_INSUFFISANTE`, `MODE_NON_PERMIS_CABINET`, `GRAMMAIRE_FERMEE` (PRD FR-127, 135,
  137) ; référentiel des types d'action et faits `action.executee` / `action.annulee` (EPIC-254). Ouverte, non bloquante
  pour les maquettes.
- **→ B (2026-12-09, STORY-1206) : recopie du manifeste `comptabilite` 0.24.0 au catalogue (deux lectures
  `GET /api/v1/dossiers/{dossierId}/ecritures-recurrentes[/{modeleId}]` ; droits inchangés ; `dev` `ec80295`) — servie (09/12, catalogue #140, `dev` `f21ce4b`).**
- **→ A (2026-12-09, STORY-1206, information FE-172) : les routes des écritures récurrentes, le passage à appeler à
  l'ouverture de l'Atelier et du Brouillard (`POST …/exercices/{e}/ecritures-recurrentes/propositions`), la proposition
  `REFUSEE` `PERIODE_CLOSE` et son report d'un geste (`reporter: true`) ; types depuis l'OpenAPI vivant — ouverte.**
- **→ C (2026-12-09, STORY-1184 partie 2) : `vueMission` expose l'état du dernier lien d'acceptation — SERVIE par C le 09/12 (cabinet #14, `dev` `d8776e8` ; docs #1408 ; D-1089-35 ; un lien échu reste `ACTIF`). Demande initiale : ouverte, non
  bloquante.** `lien: { statut: ACTIF | UTILISE | ANNULE | BLOQUE, expireLe } | null` dans la vue de la mission (prospect
  et dossier). D garde en attendant sa copie du lien rendu à l'envoi et au nouveau lien (D-1184-17) : un lien bloqué
  (trois codes faux) s'y lit encore actif. C donne le SHA `dev` ; D lira alors l'état réel.
- **→ B (2026-12-09, STORY-1184 partie 2) : recopie du manifeste `missions` 0.7.0 au catalogue** (une lecture neuve :
  `GET /api/v1/cabinet/prospects/{prospectId}/proposition/lettre` ; droits inchangés) — ouverte (2026-12-09 : stories
  `main` `6ae24f4`, cabinet `dev` `442cfa8`, PR #13), non bloquante (le service vit sur sa copie à l'octet).
- **→ C (2026-12-08, STORY-1184, FE-175 écart 1 et question 4) : une mission de 1089 qui naît d'un prospect, sans
  dossier, puis se rattache au dossier ouvert au « gagné » — ouverte, BLOQUANTE pour 1184.** Constat sur `dev` `685ec41` :
  `Mission.dossierId` est requis, chaque méthode de `MissionsService` prend un `DossierEnPortee`, et
  `missions.mission.signee@1` exige `dossierId` (sa clé). Un prospect n'a pas de dossier, et le dossier brouillon créé
  dès la proposition est écarté (FE-175, écart 1, validé le 30/11 : il remplirait le portefeuille). `dossier-service`
  (rendu à B) n'accepte pas d'identifiant fourni : réserver l'identifiant du futur dossier n'est pas une issue. Contrat
  proposé (défaut de FE-175 ; C choisit la forme, D s'y range) :
  (1) `MissionsModule` exporte de quoi **composer, modifier, envoyer (lien, nouveau lien, annuler le lien), déposer un
  scan, lire la mission et sa lettre pour un prospect** : une portée `{ organisationId, prospectId, raisonSociale }` à la
  place du dossier (la mission porte `prospectId`, pas de `dossierId`) ; « une seule mission vivante » se compte par
  prospect ; aucune route neuve chez C (D expose `/cabinet/prospects/{id}/proposition…` et appelle le service) ;
  (2) la signature (lien public ou scan) d'une mission de prospect la passe à `SIGNEE` **sans publier**
  `missions.mission.signee@1` (aucun dossier à qui le dire) ;
  (3) `rattacherAuDossier(organisationId, missionId, dossierId, par)` : une mission `SIGNEE` de prospect reçoit son
  `dossierId` dans une transaction qui publie alors `missions.mission.signee@1` (charge inchangée, `signeeLe` d'origine) ;
  idempotent (même dossier : rien ; autre dossier : 409) ; ensuite c'est une mission du dossier comme une autre (« Mission
  et factures », budget, temps, facture) ;
  (4) les lectures par dossier, `FacturesService`, l'encaissé et la rentabilité ignorent une mission de prospect (déjà vrai :
  filtre par `dossierId`) ; `vueMission` sert aussi une mission de prospect (D en déduit la prochaine action : état, lien
  actif et `expireLe`, envoi, signature, prix HT et TTC des lignes).
  Côté D, sans C : `missions:prospect:consulter|gerer` au manifeste `missions` (0.6.0, communs annoncés), le cycle du
  prospect (ajout nom et téléphone, fiche, origine, rendez-vous, relance, perdu avec motif, reprise, prochaine action
  datée) et l'ouverture du dossier par `POST /api/v1/dossiers` de `dossier-service` avec le jeton de l'associé (route
  existante). C donne le SHA `dev` à la fusion ; D écrit alors la fiche et code 1184.
  **SERVIE par C (2026-12-09)** : cabinet #10, `dev` `a66b7a9` (D-1089-28 → 34 ; README « La mission d'un prospect ») ;
  la partie 2 de 1184 s'y range.
- **→ B (2026-12-08, STORY-1205, demande « ag ») : la piste des gestes unitaires cite l'action en masse — SERVIE par B
  (comptabilité #57, `dev` `82fbbb2`).** (1) `src/ecritures/ecritures.module.ts` exporte `ValidationService` ;
  (2) un dernier paramètre facultatif `contexte?: { actionEnMasse: string }` à `ValidationService.valider`,
  `BrouillardService.imputer` et `BrouillardService.abandonner` : présent, la ligne de piste du geste
  (`ECRITURE_VALIDEE`, `IMPUTATION_CHOISIE`, `ECRITURE_ABANDONNEE`) porte `donnees.actionEnMasse` ; absent, rien ne change.
  Fiche `stories/STORY-1205.md`, D-1205-10. B donne le SHA `dev` à la fusion.
- **→ B (08/12, STORY-1183) : recopie du manifeste `missions` 0.5.0 au catalogue** (une lecture neuve :
  `GET /api/v1/cabinet/rentabilite` ; droits inchangés, `permission.enum.ts` inchangé) — ouverte (SHA `dev` `685ec41` envoyé à B), non bloquante (le
  service vit sur sa copie à l'octet). **SERVIE par B (ordre « ah ») : catalogue #137, `dev` `58bffc9`.**
- **→ B (2026-12-09, STORY-1184 partie 1) : recopie du manifeste `missions` 0.6.0 au catalogue** (deux droits de tenant
  hors jeton `missions:prospect:gerer|superviser`, deux lectures) — **SERVIE par B** : platform-catalog-service #139
  (`dev` `38ebe58`, depuis stories `main` `1095098`), journal de B docs #1391 (`main` `ab05583`).
- **→ B (2026-12-08, STORY-1204) : le lot de factures applique les règles d'affectation avant la mémoire — SERVIE par B
  (demande « af », comptabilité #58, `dev` `b88ed6d` ; D-af-1 → 5 au journal de B).** Dans `FacturesModule`, importer `AutomatisationModule` (dossier de D) ; dans `FacturesService.evaluer`,
  avant `ajouterLaMemoire`, appeler `AffectationParLesReglesService.proposer({ organisationId, dossierId },
  ctx.referentiel.referentiel, lignes)` pour les pièces non inscrites (ligne : `sens` du lot ; `tiers` nom et NIF du tiers
  retenu, sinon lus ; `libelle` de la pièce ; `montantHt` corrigé, sinon lu). Une règle qui répond tient la place du
  choix mémorisé pour `compte` et `tva` (`RECUPERABLE` / `NON_RECUPERABLE` à l'achat), avec sa `source` (`REGLE_DOSSIER` /
  `REGLE_CABINET`, `regle`, `version`) ; la mémoire garde `journal` et `tiersId` ; une `CORRECTION` l'emporte toujours
  (FE-170 points 2 et 7, Q5). Fiche `stories/STORY-1204.md`, D-1204-4 et 5 ; le service est sur `dev` depuis
  `7112f0a` (#56), SHA donné à B le 08/12.
- **→ B (08/12, STORY-1203) : recopie du manifeste `comptabilite` 0.23.0 au catalogue** (deux droits :
  `comptabilite:regle:gerer`, `comptabilite:regle-cabinet:gerer` ; quatre lectures `GET …/regles-d-affectation` du
  cabinet et du dossier) — **servie** par B (ordre « ae », catalogue #136, `dev` `03f327d`) ; SHA `dev` `1750ad6`. `module.manifest.spec` de la
  comptabilité rouge jusque-là.
- **→ B (08/12, STORY-1182) : recopie du manifeste `missions` 0.4.0 au catalogue — servie** (ordre « ad » de B :
  platform-catalog-service #134, `dev` `1061cd8`) (deux lectures neuves :
  `GET /api/v1/cabinet/temps/a-facturer`, `GET /api/v1/cabinet/temps/taux` ; droits inchangés, `permission.enum.ts`
  inchangé).
- **→ C (08/12, STORY-1182) : une ligne au temps ne se change pas à la main (FE-174) — servie** par C
  (cabinet-service #7, `dev` `137bbbd` : 409 `LIGNES_AU_TEMPS_NON_MODIFIABLES`, suppression libre ; stories #1346) — `FacturesService.modifier`
  accepte de nouvelles lignes sur un brouillon d'origine `TEMPS` ; le lot de D garderait l'ancien calcul. Proposition :
  409 sur la modification des lignes d'un brouillon d'origine `TEMPS` (sa suppression reste libre et libère les temps,
  D-1182-8).
- **→ B (08/12, STORY-1181, ordre « aa ») : recopie du manifeste `missions` 0.3.0 au catalogue et de
  `permission.enum.ts` (auth `96c37f5`) — servie** : platform-catalog-service #132 (`dev` `86de842`) ; `permission.enum.ts`
  déjà identique (auth #68 n'a touché que `droits-hors-jeton.ts`), aucune PR kyc ni admin-panel.
- **→ B (07/12, demande de C STORY-1211) : recopier le manifeste `notification` 1.4.0 au catalogue**
  (`manifestes/notification.manifest.ts` : `consomme` + `paiement.abonnement.prolonge@1`) — **servie** par B :
  platform-catalog-service #133 (`dev` `fbb7fc3`).

- **→ B (08/12, STORY-1189, ordre « z ») : `prospera-paiement-service` — n'ouvrir aucune Créance pour une vente d'une PME
  cliente** — partie 1 **servie** (paiement #135, `dev` `950544e`) ; partie 2 (recopie) **servie** (comptabilité #54,
  `dev` `c912e69`), SHA de ventes
  `41351fa` (ventes #23) donné à B (fiche STORY-1189, D-1189-2). La facture de la PME publie désormais
  `facturation.facture.emise@1` avec `dossierId` (votre contrat de 1143) ; son reste dû est tenu par `ventes`
  (D-1188-4, Q-D-53). `OuvrirLaCreanceDeLaFacture` ouvre une Créance pour tout fait lisible : prière d'écarter (journaliser,
  ne pas rejouer) un fait qui porte `dossierId` non nul. Et recopie à l'octet des deux schémas amendés
  (`facturation.facture.emise.json`, `facturation.avoir.emis.json`) dans `contrat/consommes/` de la comptabilité à la
  fusion de ventes (SHA donné alors).
- **→ B (02/12, STORY-1208 de C) — servie** (B, ordre « v » : kyc #30 `eb22962`, catalogue #128 `72282af`,
  admin-panel #50 `84f9d99` ; journal de B #1281) : recopier **à l'octet**
  `src/common/rbac/permission.enum.ts` d'auth-service (`dev` `5173e39`, 18 codes, `parrainage:gerer` en dernier) dans
  `kyc-service`, `platform-catalog-service` et `admin-panel` (K4, STORY-105/106). Sans la copie d'`admin-panel`, son
  `CreatePlatformRoleDto` refuse en 400 un rôle **composé** qui coche `parrainage:gerer` ; attribuer le rôle système
  `PLATFORM_SALES` à un membre de Money Vibes marche sans elle. Le relais du BFF de la console vers
  `/api/v1/parrainage/programmes` reste à B (demande de A du 30/11).
- **→ B (02/12, STORY-1185) : (1) recopier le manifeste `facturation` 1.3.0 au catalogue — servie** (catalogue #120,
  `dev` `5d51cf6`, sha256 `038516a3` vérifié ; garde du catalogue verte avec `depends: []`). **(2) — servie** (B, ordre « t », catalogue #126,
  `dev` `5379cb9` : `facturation` sans famille ; recette de 1185 alignée par ventes #20, `dev` `7261d5e`) : la famille de référentiels de `facturation` au catalogue (`zone-franche-togo` seule, « écart de
  famille » de votre seed) oblige une PME de droit commun à nommer un référentiel de zone franche pour OUVRIR le
  module ; recommandation : y admettre `syscohada-revise` (ou aucune famille : `ventes` ne lit pas de référentiel,
  son barème est le sien, D-1185-8). La preuve de 1185 passe `zone-franche-togo@1.1` (D-1185-12).
- **→ B (02/12, STORY-1173)** — (1) **servie** par STORY-1151 (#39, `dev` `e366476`) ; (2) **ouverte**, version **0.18.0**. Texte d'origine : (1) `origine` facultative dans `DemandeDeSaisie` (`IMPORT`, `REGLE`,
  `RECURRENTE`, `MODELE`), posée dans la transaction de la saisie ; D pose aujourd'hui `origine: IMPORT` juste après
  `saisir`, par une mise à jour du seul champ du brouillard créé (D-1173-11), et la retirera ; utile aussi à 1203 → 1206.
  (2) Recopier le manifeste `comptabilite` au catalogue après la fusion de 1173 (droit et quatre lectures) — **ouverte**.

- **→ B (01/12, STORY-1178) : recopier le manifeste `notification` 1.3.0 au catalogue** (`prospera-stories`,
  `manifestes/notification.manifest.ts` : `consomme` + `document.commentaire.mentionne@1`) — **servie** par B
  (platform-catalog-service #113, `dev` `b9b087f` ; journal de B #1205). STORY-1179 ne change pas le manifeste (1.3.0).
- **→ B (01/12, STORY-1178), pour information** : `document-service` lit une écriture par
  `GET /api/v1/dossiers/{d}/exercices/{e}/ecritures/{id}` avec le jeton du membre relayé (`COMPTABILITE_SERVICE_URL`) ;
  rien ne change chez B ; la route ne doit pas changer de forme sans prévenir D.

- **→ B (2026-12-01, STORY-1177) : recopier le manifeste `notification` 1.2.0 au catalogue — servie** par B
  (platform-catalog-service #109, `dev` `d88b5a7` ; journal de B, #1181, `main` `b687856`). STORY-1212 ne monte pas le
  manifeste (D-1212-7) : rien de plus à recopier.
  Source `manifestes/notification.manifest.ts` (`main`, PR de docs de 1177) : seul `consomme` change
  (`document.demande-de-pieces.creee@1`, `document.demande-de-pieces.relancee@1`) ; aucun droit, aucune route.
- **→ B (2026-12-01, STORY-1175) : `prospera-comptabilite-service` (lot de factures, 1097) — une pièce déjà au dossier
  entre dans un lot — servie** par B (ordre « g », prospera-comptabilite-service #28, `dev` `a59e0ba` avec `f590e85` :
  `POST …/factures/lots/pieces-du-dossier {{ sens, avoir?, devise?, pieceIds[1..50] }}`, pièce lue chez
  document-service par `?pieceId=`, `422 PIECE_JUSTIFICATIVE_INCONNUE` ; fiche STORY-1097 « Suite du lot 8 »,
  D-1097-15 → 19 ; rien à changer chez D). Texte d'origine : La pièce téléversée par la PME (`origine: CLIENT`) est une pièce
  comptable de `document-service` : lue par l'OCR, listée par `GET /dossiers/{d}/pieces` (`pieceId` = SHA-256 du
  contenu, la clé de vos lots ; `correlationId` = `espace-client-<dossierId>`), citable à la saisie (962). Mais la
  **proposition automatique** d'écriture (1097) ne lit que les fichiers téléversés dans le lot lui-même : il manque un
  geste « prendre dans le lot des pièces déjà au dossier » (par `pieceId`, lecture `?pieceId=` existante), à placer
  par B. Sans lui, le cabinet saisit l'écriture à la main en citant la pièce, ou téléverse le fichier dans un lot.
  B prévenu par message.

- **→ B (2026-12-01, STORY-1174) : les clients du cabinet — information, non bloquante.** Rôles métier
  `CLIENT_DIRIGEANT`, `CLIENT_MEMBRE` au socle (aucun droit : **rien à recopier au catalogue**) ; leur jeton a
  l'audience `espace-client` seule : **tous les services de B le refusent (401)** sans changement, et c'est voulu ; un
  service qui ouvrira une route au client le fera par sa story (patron : `dossier-service`, `src/modules/acces/
  espace-client.ts`). Les listes des membres (`GET /users`) et `org-members` de `dossier-service` contiennent les
  clients (rôle socle `TENANT_USER`, rôle métier lisible). Le prêt d'`auth-service` à D est achevé. B prévenu par
  message.

- **→ B (2026-12-01, STORY-1172) : la règle du cabinet et l'enrôlement exigé — information, non bloquante.** Le login et
  l'acceptation d'invitation ont une troisième forme (`EnrolementRequisDto`, `enrolementRequis: true`, aucun jeton) ;
  `POST /auth/login/enrolement` puis `…/confirmation` (cette dernière ouvre la session). Le BFF de B n'ouvrant aucune
  session (D-917-9 → 12), rien à recopier ; la console, si elle relaie un jour le login, lit cette forme. B prévenu par
  message.

- **→ B (2026-12-01, STORY-1171) : la double authentification aux BFF et à la recette — information, non bloquante ;
  (2) servi par B (STORY-917, prospera-recette #39, `dev` `3dd6b39` : `SECOND_FACTEUR_CLE` à chaque IdP) ; (1) le BFF de B
  n'ouvre aucune session : l'écart 3 de FE-166 est aux Route Handlers Next de A (journal de B, D-917-9 → 12).**
  (1) Le BFF de la console (`admin-panel`) et celui du cabinet lisent `secondFacteurRequis` dans la réponse de
  `POST /auth/login` (`DefiSecondFacteurDto` : aucun jeton) et relaient `POST /auth/login/second-facteur` en
  reportant le `User-Agent` comme `login` (écart 3 de FE-166, porteur B). (2) Avant STORY-1180 : la pile de recette
  pose `SECOND_FACTEUR_CLE` (32 octets en base64) à `auth-service` ; absente, les routes rendent 503
  `SECOND_FACTEUR_NON_CONFIGURE`. B prévenu par message.

- **→ B (2026-12-01, demandes de C sur notification) : recopier le manifeste `notification` 1.1.0 au catalogue —
  servie (catalogue #95, `dev` `6d2c585`).** Source `manifestes/notification.manifest.ts` (`main`, PR de docs des demandes de C) : seul
  `consomme` change — `fiscal.obligation.alerte-echeance`, `ged.original.retour-en-retard@1`,
  `ged.conservation.echeance-proche@1`, `ged.quota.depasse@1`, `ged.integrite.ecart@1`, `ged.destruction.changed@1`,
  `sinistres.dossier.changed@1` (toutes au motif du schéma du catalogue) ; ni droit, ni fait publié, ni dépendance.
  `copies.json` à regénérer (`manifestes:garde`) à la prochaine passe ; sans la recopie, le catalogue garde la 1.0.0.
  Prévenu par message.

- **→ B (2026-12-01, demande A GED (5), AP-51) : relayer à la console les ajouts de l'archivage — servie (BFF
  `admin-panel` #48, `dev` `6ef27c6`, fusionnée le 01/12, prouvée contre la GED `cc5ad5a`).** `document-service` rend désormais (annonce « ⚠ Contrats » du 01/12 ; `stories/STORY-1125.md`, « Suite D
  (01/12) ») `bordereauxScelles` (entier ≥ 0) dans `total` et dans chaque `mois`, et `nom`, `pays` (textes facultatifs)
  sur chaque cabinet de `GET …/ged/plateforme/archivage` et sur la fiche `GET …/ged/plateforme/cabinets/{org}/archivage`.
  Le BFF (`src/admin/archivage/`, à B) recopie champ par champ : sans recopie, ces champs s'arrêtent au BFF (rien ne
  casse, aucun `503`). À faire : les recopier dans la projection et les DTO de la console (`TotalDArchivageDto`,
  `MoisDArchivageDto`, `ArchivageDUnCabinetDto`, `ArchivageDuCabinetDto`). `posePar` : confirmé, identifiant
  d'utilisateur (aucun changement).
- **→ B (2026-12-01, demande A GED (3), FE-143) : recopier le manifeste `ged` 1.12.0 au catalogue — servie
  (catalogue #94, `dev` `e9aeafa`, avec `comptabilite` 0.7.0 ; journal de B).** Une route de lecture de plus dans `routesLectureSeule` (`GET /api/v1/ged/cabinet/lots`) ; `copies.json`
  à regénérer (`manifestes:garde`) à la prochaine passe. Sans la recopie, le catalogue garde la 1.11.0 : seule la liste
  des lots d'un fonds manque en lecture seule.

- **→ C (2026-11-27, STORY-561) : déclarer la rubrique `automatisation` au schéma du paquet fiscal — servie (C 344,
  balance #177, `dev` a931877 ; fiscal #95, `dev` 535e190 ; concordance vérifiée par D en 562).** Le connecteur de dépôt (561) lit, dans le paquet de l'obligation, une rubrique racine **facultative**
  `automatisation` (forme : `stories/STORY-561.md`, « Le contrat du bloc ») : des connecteurs, chacun avec son `code`
  (le canal au coffre de 560), le `canal` et les `obligations` du catalogue qu'il sert, l'adresse du portail, ses
  conditions d'utilisation (texte, date de relevé, source), son rythme, ses marqueurs et son parcours. Le schéma de
  `balance-service` ne refuse pas une rubrique racine inconnue ; la demande est de la **déclarer** (patron des autres
  rubriques), sans l'exiger. ⛔ **Aucune instance au paquet Togo** : rien n'est relevé sur dimana ni sur le GUDEF (le
  relevé est un geste de 1102). D valide lui-même le bloc à la lecture et teste contre un double du paquet : rien ne
  l'attend. Quand C l'aura déclarée, une recopie du paquet n'est pas nécessaire tant qu'aucune instance n'existe.
  **Reçue par C** (complément de 342) : placée au plus tard en 344. 561 est livrée sur un double du paquet (fiscal#92,
  `dev` `997e29a`) ; la demande reste ouverte jusqu'à la fusion de C.
  - **Complément du 2026-11-27 (STORY-562) — → C (suivi) — servie (C 350, balance #179)** (fiscal #98, `dev` `261217b` ; paquet `72d2d6ed…56af` : `suivi` déclaré sous `automatisation.connecteurs[]`, sans instance ; constaté par la 565 de D) (C rendra aussi
    `attend` requis sur chaque étape). La clé `suivi` de chaque connecteur, réservée par 561, reçoit sa forme
    (`stories/STORY-562.md`, D-562-3 : `rythme`, `parcours`, `issues`, `accuse`, `rejet`) ; même règle — facultative,
    aucune instance au paquet Togo. 562 se livre sur un double du paquet ; rien ne l'attend.

- **→ C (2026-11-27, STORY-337) : information, non bloquante — relier chaque obligation du catalogue du paquet à ses
  comptes, si le PO le veut (Q-D-35).** — **répondue par C (08/12, STORY-1228) : oui** (voir Q-D-35). Le rapprochement des pièces lit les comptes que le chemin nomme (le moteur, depuis
  `tva.declaration.comptes`) : seule la TVA en a. Le paquet publie d'autres comptes (`provisions.comptes`, les comptes
  de la TPU, `taxes.types[].compteComptable`), mais aucune entrée de `catalogueObligations` ne désigne les siens ; D ne
  les relie pas dans le code (D-337-2). Si le PO répond oui à Q-D-35, une référence par entrée (par exemple `comptes: {
  ref: "provisions.comptes" }`) suffira, et 337 la lira.

- **→ C (2026-11-27, STORY-336) : information, non bloquante — exporter, si C le préfère,
  `HistoriqueObligationsService` et `RegistreValidationsClient` depuis `ObligationsModule` — répondue par C (27/11) : pas
  d'export pour l'instant, accord ci-dessous (« Réponses »).** Le dossier de contrôle lit le
  chemin d'un montant (329, 339) et les pièces de validation du client (324) ; `ObligationsModule` ne les exporte pas, et
  D les fournit donc lui-même dans `DepotsModule`, en lecture, avec les adaptateurs de C (D-336-4), sans toucher un fichier
  de C. Si C exporte les deux, D importera au lieu de fournir (une ligne). Un constructeur qui change chez C se verra au
  démarrage de la pile (§1.5) : le dire à D dans « ⚠ Communs » de C suffit.

- **→ B (2026-11-26, STORY-335) : recevoir dans le fonds d'archives du client les pièces du dépôt d'une déclaration —
  servie** (aller-retour réel joué par B le 27/11, « j » : 32/32 contre le vrai fiscal, schéma `fiscal.depot.piece-archivee` v1
  publié côté GED, document-service #43, `dev` f6c00d6 ; journal de B `main` 9a3f9e4). Servie côté B le 27/11 (document-service #42, catalogue #88 ; « Réponses ») ; écrite côté fiscal : suite de 335,
  fiscal #89, `dev` `dae6a10`.** Placée par B (« h », après sa 1129, avant 1130). B choisira la forme (un fait consommé par la GED, ou une
  route de dépôt de la GED) et répondra dans « Réponses » de son journal, avec un message, avant tout code de D. Côté D,
  le lien est derrière le port `CopieAuFondsDArchives` (adaptateur inerte, fiscal #85).
  - Pourquoi : AC-1 de 335 (« archivé dans `document-service`, rattaché au dossier, à l'implantation, à l'obligation et à
    la période ») et V9 de la salle du 19/11 (« la liasse figée, son accusé et la validation du client dans le même fonds
    d'archives que les pièces », 1100). Le fonds est la GED de B ; sa pièce ne s'indexe aujourd'hui ni par obligation, ni
    par implantation, ni par période, et aucun fait du fiscal n'y est consommé.
  - Ce que D fournit (fiscal, `MNV-335`) : l'original, dans le bucket privé du fiscal (682), rattaché (`obligationId`,
    `dossierId`, `implantationId`, `redevableId`, `taxe`, `periode`, `numero`, `empreinte` sha256), relu par URL présignée
    re-vérifiée ; l'archive par version (`GET /api/v1/depots-declaration/archives?obligationId=…`).
  - Ce que B choisit : la forme de la copie (un fait du fiscal, `fiscal.depot.piece-archivee`, que la GED consomme en
    demandant les octets par une route de service du fiscal ; ou une route de dépôt de la GED que le fiscal appelle), et
    l'indexation (obligation, implantation, période, version). D émet le fait ou appelle la route dès que B a choisi ; rien
    n'est émis d'ici là (D-335-9). La copie ne remplace pas l'original : la preuve reste re-vérifiée au fiscal (Q-D-31).

- **→ C (2026-11-26, STORY-334) : ouvrir `DEPOSEE → A_DEPOSER` sur un rejet consigné — servie (C, fiscal #86, `dev`
  `ffd6f2a`).** Livré par D :
  fiscal #82 (`dev` `69d7e65`) ; le SHA a été envoyé à C (`moneyvibes-apps-f7`).
  - Pourquoi : AC-1 de 334 (« un rejet enregistré, l'obligation revient dans le cycle sans qu'aucune version antérieure
    ne soit altérée ») ; D-325-9 laisse ce retour à 334, mais il est dans `CycleObligationsService.revenir` et
    `verifierRetour` (`domain/obligations/version-declaration.ts`), fichiers de C, et le service n'est pas exporté.
  - Ce que D fournit (fiscal, `MNV-334`) : `AccusesDepotModule` (le même qu'en 333, sans `ObligationsModule`) exporte
    aussi le port `PreuvesDeRejet` (`src/ports/preuves-rejet.ts` : `rejetDe(orgId, obligationId, numero)`) ; la règle pure
    `verifierRejetAuRetour(preuve, { obligationId, numero })` (`src/domain/depot/rejet-depot.ts`) lève `409 REJET_REQUIS`.
  - Ce que C fait : dans `revenir`, de `DEPOSEE` vers `A_DEPOSER` seulement (les autres retours au-delà du dépôt restent
    `RETOUR_AU_DELA_DU_DEPOT`), `verifierRejetAuRetour(await preuves.rejetDe(orgId, id, versionCouranteDe(o).numero), …)` ;
    la version scellée n intacte ; le pointeur passe à `{ numero: n + 1, nature: 'RETRANSMISSION', versionId: null }` ; le
    dépôt suivant scelle n + 1. Le motif du retour reste exigé ; l'acte peut citer `rejetId`. Aucune migration. Le même
    import d'`AccusesDepotModule` que la garde `ACCUSE_REQUIS` de 339.
  - En attendant : la reprise passe par la rectificative de 325 (n + 1 nommée `RECTIFICATIVE`, la version n intacte).

- **→ C (2026-11-26, STORY-333) : garde ACCUSE_REQUIS — servie (fiscal #83, 74b33ec).** `ObligationsModule` importe
  `AccusesDepotModule` ; les doubles de C doublent `PreuvesDAccuse` (consigné par défaut). Acceptée d'abord, placée en tête
  de 339 (après la fusion de 333).
  333 est fusionnée (fiscal #81, `dev` `fc317a1`) ; le SHA a été envoyé à C (`moneyvibes-apps-f7`).
  - Pourquoi : AC-3 de 333 (« une obligation sans accusé ne passe pas à "Accusé reçu" ») ; `DEPOSEE → ACCUSE_RECU` n'a
    aujourd'hui aucune garde, et le service n'est pas exporté : D ne peut pas le garder sans toucher le dossier de C.
  - Ce que D fournit (fiscal, `MNV-333`) : le module `AccusesDepotModule` (`src/modules/depots/accuses-depot.module.ts`,
    il n'importe pas `ObligationsModule`) qui exporte le port `PreuvesDAccuse` (`src/ports/preuves-accuse.ts`) ; la règle
    pure `verifierAccuseAuRecu(accuse)` (`src/domain/depot/accuse-depot.ts`), qui lève `409 ACCUSE_REQUIS`.
  - Ce que C fait : importer `AccusesDepotModule` dans `ObligationsModule` ; injecter `PreuvesDAccuse` dans
    `CycleObligationsService` ; à `vers === 'ACCUSE_RECU'`, `verifierAccuseAuRecu(await preuves.accuseDe(orgId, id,
    versionCouranteDe(obligation).numero))`, après les gardes d'état. Aucune migration. Les fixtures de C qui passent à
    `ACCUSE_RECU` devront consigner un accusé (ou doubler le port).

- **→ B (2026-11-26, STORY-1141) : recopier le manifeste `paiement` 1.2.0 au catalogue — servie (catalogue #83, dev
  `ce8cbc0` ; journal de B `main` 1206297).**
  - Source : `prospera-stories/manifestes/paiement.manifest.ts`, `main` 6a5d3ab (#967).
  - Cible : `platform-catalog-service/src/modules/catalog/manifeste/copies.json`, où `paiement` est encore en 1.1.0.
  - Ce qui change : `paiement.compte.changed@1` gagne `numeroImprimable`, facultatif, et part aussi au changement de ce
    numéro. La route d'écriture neuve `PUT /api/v1/comptes-encaissement/{compteId}/numero-imprimable` reste hors
    `routesLectureSeule`. La liste des faits, les droits et les routes de lecture seule ne changent pas.
  - Le schéma est au dépôt de paiement (`contrat/schemas/paiement.compte.changed.json`), au registre par son script.
  - La note du catalogue des faits du distributeur (`prospera-plateforme/contrats/distributeur/catalogue-faits.json`)
    dit encore « manifeste paiement 1.1.0 » : une note, qu'aucune garde ne lit.
  - Prévenu par SendMessage.

- **→ C (2026-11-26, STORY-349) — information, non bloquante** : (1) le paquet ne nomme pas l'organisme du reversement
  de la retenue d'IRPP : le canal de `RETENUE_IRPP` sort `NON_DECLARE` ; `irpp.retenueALaSource.reversement.organisme`
  le nommerait sans livraison. (2) `COTISATIONS_SOCIALES` et `RETENUE_IRPP` sont écrites par la dérivation sociale
  de D ; si le catalogue les porte un jour, il fait foi (D-349-5). (3) Pour 350 : `ObligationsModule` ne peut pas
  importer `RemunerationModule` sans `forwardRef` (cycle) ; un module de 350 peut importer les deux.
  - **→ C : canal de la retenue d'IRPP — servie (339, fiscal #84 c459960 ; balance #173 61997fd ; organisme « service des
    impôts », LPF Art. 27).** Le format `TG × RETENUE-IRPP` (D-331-9) reste à écrire par D, par donnée du paquet de dépôt.
  - **Ajout du 2026-11-26 (STORY-331), toujours non bloquant — → C : nommer le canal du reversement de la
    retenue d'IRPP au paquet fiscal — servie (ci-dessus)** (rappelée à la clôture de 331, fiscal #78, `dev` `6e9fbbe`) : le point (1) a désormais un effet visible. Un paquet de
    formulaire sert une déclaration par son `canal` et sa `taxe` (D-331-3) : tant que le canal de `RETENUE_IRPP` sort
    `NON_DECLARE`, la retenue sur salaires (déposée sur dimana, 1102) n'a pas de format. Dès que le paquet fiscal nomme
    ce canal, D ajoute `TG × RETENUE-IRPP` par donnée seule (D-331-9). Prévenu par SendMessage.

- **← B : cloche et e-mail des cinq faits `ged.*` de la GED du cabinet (document-service #37 ; demande au journal de B,
  `main` f760f37) — ✅ servie par C au lot 8 (STORY-1166, notification #94, `dev` `ee1a931`, dans le dépôt prêté par
  D).** Consommateur dédié et porte interne, pas la liste `EVENEMENTS_DECLENCHEURS` (D-1166-1).

- **→ B (2026-11-26, STORY-1140) : publier le contrat de l'export C13 en CSV de `prospera-bilan-service` dans
  `prospera-plateforme/contrats/instance/` — servie (plateforme #41, d68a468)** ; placée par B en demande « e »
  (D-L7B-9), réponse dans « Réponses » du journal de B (`main` 1f2ccb9) : `export-c13-reponse.schema.json`,
  `export-c13-csv.cas.json` (huit règles, huit cas), `instance-c13.openapi.json` 1.1.0, étiquette
  `contrats-instance-v1.1`. Un seul écart : `organisationId` générique (1 → 64 caractères), où nos 24 hex tiennent.
  Recopié à l'octet par bilan dans 1140 (#195, `7f96163`). Demande d'origine : La réponse de l'utilisateur à Q-D-19 (25/11) le place chez B.
  Deux services servent déjà la même forme : `balance-service` (STORY-1021, C, `b52d262`) et `bilan-service`
  (STORY-1140) ; les deux recopieront le contrat à l'octet et s'y rangeront. **La forme exacte servie** (fiche
  `stories/STORY-1140.md`, « Contrat » ; `stories/STORY-1021.md`, D-1021-6 → 8) :
  - **Route** `GET /api/v1/instance/<module>/{organisationId}/export` (chemin `routesInstance.export` du manifeste),
    identité `MOTEUR` seule, limitée à l'organisation du chemin ; requête : `format` = `json` (défaut) | `csv`, `objet` =
    un objet du plan du module (motif `^[a-z0-9][a-z0-9-]*$`), exigé en CSV, filtre aussi le JSON.
  - **200 `application/json`** (à nommer `export-c13-reponse@1`) : `{ schemaVersion: 1, module, organisationId (24 hex),
    espace: 'ESSAI' | 'REEL', exporteLe (date-time), objets: [{ objet, collection, nombre (entier ≥ 0), enregistrements:
    object[] (MongoDB Extended JSON relaxed) }] }`, objets dans l'ordre du plan d'export du module.
  - **200 `text/csv; charset=utf-8`** : `Content-Disposition: attachment; filename="export-<module>-<objet>-<organisationId>.csv"` ;
    BOM UTF-8, `;`, CRLF (la dernière ligne comprise), RFC 4180 ; une ligne d'en-tête (chemins des champs, dans l'ordre
    de leur première apparition), une ligne par document ; sous-document aplati en `a.b` ; objet à une seule clé en `$`
    = feuille (sa valeur) ; tableau en JSON ; `{}` ⇒ `{}` ; absent ou `null` ⇒ vide ; texte (noms de colonnes compris)
    commençant par `=`, `+`, `-`, `@`, tabulation ou CR ⇒ préfixe `'`, puis échappé ; nombre, booléen, `$number…` :
    échappés seulement ; aucun document ⇒ BOM + CRLF.
  - **En-tête** `Cache-Control: no-store` (JSON et CSV).
  - **Refus, dans cet ordre** : 401 ; 403 `IDENTITE_DE_SERVICE_REQUISE` | `IDENTITE_DE_SERVICE_REFUSEE` |
    `ORGANISATION_HORS_JETON` ; 400 `FORMAT_NON_SERVI` (`details.formatsServis`) ; 400 `OBJET_REQUIS`
    (`details.objetsServis`) ; 422 `OBJET_INCONNU` (`details.objetsServis`) ; 403 `<MODULE>_NOT_ENTITLED`
    (`details.etatPublie`, état absent ou `NON_INSTALLE`) — aucun document lu avant le dernier.
  - Une forme différente dans le contrat publié : bilan (et balance) s'y rangeront dans une story de reprise ; rien ne
    bloque d'ici là.

- **← C : notification sur `fiscal.obligation.alerte-echeance@1` (prévenir le responsable de l'obligation, ou à défaut
  les associés du cabinet) — ✅ servie par C au lot 8** (STORY-1165, notification #93, `dev` `45fb9e9`, dans le dépôt
  prêté par D) (2026-11-26, après STORY-318 de C : fiscal #70, `dev` `cefbe20` ; docs #949).

- **→ C (2026-11-26, pour STORY-349) : STORY-319** (plan §5 : 349 attend 319) — **ouverte**. État constaté au journal de
  C (`origin/main`, 26/11 à 00:40) : 319 **pas commencée**. C est sur STORY-1023 (`balance-service`, annonce `main`
  28dc047), puis fera 317 → 318 → **319** ; ni fiche ni branche pour 319. Prévenir D à la fusion de 319.

- **→ C (2026-11-26, STORY-364) : la règle d'affiliation des gérants au paquet fiscal Togo** — **information, non
  bloquante**. Le calcul social lit **`cnss.affiliation.<TYPE>`** (`DIRIGEANT`, `ASSOCIE`) : `{ regime, source }`. Il
  ne sait chiffrer que `regime: 'salarie'` (`cnss.branches.salarie`, `cnss.assiette`, `cnss.amu`) ; un autre régime
  bloque, avec son nom. Tant que la clé manque, les cotisations des dirigeants et des associés sortent `BLOQUEE` en citant
  `cnss.aCompleter`. Le jour où l'affiliation des gérants sera sourcée (relecture du bloc `cnss` par un fiscaliste,
  geste de l'utilisateur, plan §8), l'écrire dans la source de `balance-service` puis dans la recopie du fiscal : la
  ligne se calculera **sans livraison**. La demande `cnss.collecte` (348) reste **ouverte**, non servie au 26/11.

- **← C : `cnss.collecte` — servie (317, balance #171, fiscal #69)** (constaté le 2026-11-26 au rituel de STORY-1139 :
  paquet de `balance-service` `dev` `44be0c1`, recopie du fiscal `dev` `8f6b1ba`). Les cotisations sortent désormais
  `DECLAREE`, exigibles le 15 du mois suivant : le dernier point du « Fini quand » de 348 est tenu, sans livraison de D.
  Demande d'origine :
- **→ C (2026-11-25, STORY-348) : la date de collecte des cotisations sociales au paquet fiscal Togo** — servie (ci-dessus).
  Le paquet 2026 ne porte la date de collecte de la CNSS (et de l'AMU, qu'elle collecte) qu'en texte
  (`cnss.amu.collecte.versement` : « au plus tard le 15 du mois suivant ») ; la retenue d'IRPP l'a structurée
  (`irpp.retenueALaSource.reversement` `{ jourLimite: 15, moisSuivant: true, article, millesime }`). Demandé : un bloc
  **`cnss.collecte`** `{ jourLimite, moisSuivant, organisme, source }` (le texte qui fixe le 15 : Code de sécurité
  sociale ou décret, à citer), dans la source de `balance-service` puis la recopie du fiscal. 348 le lit déjà : absent
  ⇒ échéance `NON_DECLAREE` nommée (D-348-9) ; présent ⇒ le 15 du mois suivant, **sans livraison**. Sans urgence :
  rien ne bloque 348 ni 364.

- **→ C (2026-11-25, STORY-347, pour STORY-348) : STORY-564, le barème IRPP au paquet fiscal Togo, et la recopie du
  paquet dans `prospera-fiscal-service`** — ~~ouverte~~ **← C : 564 — servie** (prospera-fiscal-service#66, `dev` `fd34834`, balance-service#168 `c9e94c6` ; annonce #921 ; paquet LF sha256 `bfcc3fc9…c065` recopié sous `test/fixtures/paquet-fiscal/`). État constaté au journal de C (`origin/main`, 25/11 au soir) :
  564 **en cours** chez C (fiche relue, D-564-1 → 12, et annonce avant le code, `main` 1d64753 ; branche `MNV-564` du fiscal, recopie du paquet comprise ; C préviendra D à la fusion). 348 lit le barème (`irpp.traitementsSalaires.ordreDeCalcul`), le SMIG (`cnss.assiette.smig`), la ventilation
  par branche et l'AMU dans la copie du paquet du service (D-L7-3 : la copie est à C ; plan §6 : recopiée au plus tard
  avant 348). La base que 348 lira est prête (`baseDuCalcul`, STORY-347). Prévenir D à la fusion de 564.

- **→ B et → C (2026-11-25, STORY-1079) : dans l'espace d'essai, la garde de `dossier-service` (B) et celle de
  `balance-service` (C, `@RequiresBalanceAccess`) ne lisent pas le KYC** — **ouverte** (ticket
  `TICKET-BACKEND-modules-ouverts-dans-l-essai.md`, point 3 ; Q-D-17, choix par défaut). Bilan le fait depuis
  STORY-1079 (fiche, « Ce que `dossier-service` et `balance-service` devront faire de même ») : (1) lire l'espace de
  l'**instance** dans `INSTANCE_ESPACE` (`ESSAI` | `REEL`, validée au démarrage, absente ⇒ `REEL`), une fois, jamais
  dans le jeton, la requête ni le message projeté ; (2) dans l'essai, sauter **le seul palier KYC** de la garde, sans
  lire le read-model ; e-mail vérifié et état publié (garde partagée) restent exigés, dans le même ordre ; (3)
  fail-closed : une garde sans espace fourni exige le KYC ; (4) preuves : un prospect sans KYC lit dans l'essai, la
  même requête rend `403 KYC_NOT_APPROVED` sur une instance réelle, une mutation qui saute le KYC hors de l'essai
  rougit. Pour `dossier-service` : vérifier d'abord quelle garde lit le KYC (le ticket dit « à vérifier »). À placer
  par B et par C.

- **→ B (2026-11-25, STORY-1077) : publier `formeJuridique` sur les dossiers CLIENTS aussi** — **ouverte**.
  `prospera-dossier-service` (rendu à B à la fin de 1073) ne publie la fiche légale que sur le dossier propre (D-1073-2).
  `bilan-service` lit désormais `formeJuridique` de `dossier.created` / `dossier.updated` pour l'alerte « capitaux
  propres < ½ capital » (AUSCGIE 371-373 SARL, 664-669 SA) : sans la forme d'un dossier client, l'alerte rend son
  constat chiffré **sans échéance** (`FORME_JURIDIQUE_INCONNUE`). Demandé : (1) dans la fonction de STORY-1073 qui pose
  la fiche légale, sortir **le seul `formeJuridique`** de la condition « dossier propre » (les autres champs gardent la
  liste blanche « ni NIF, ni coordonnées ») — même champ, déjà déclaré facultatif dans `DossierEtatV1`, `schemaVersion`
  inchangé, aucun schéma de registre ; (2) rejouer l'état courant par `npm run republier:dossiers` (STORY-696) sur les
  piles semées. Rien à changer côté bilan. Le capital social n'est pas demandé : il sort de la liasse (poste du capital).
  À placer par B (aucune urgence de démo : sans elle l'alerte se lit, sans date).

- **→ B (2026-11-25, STORY-1073) : recopier au catalogue (`platform-catalog-service`) deux manifestes amendés à la
  source** — **ouverte**. `manifestes/facturation.manifest.ts` **1.2.0** (C5 : + `dossier.created`, `dossier.updated`,
  `paiement.compte.changed@1` consommés ; aucun droit, aucune route) et `manifestes/paiement.manifest.ts` **1.1.0** (C5 :
  + `paiement.compte.changed@1` publié), tous deux à `main` **`bd9340e`** (prospera-stories #845) ; empreinte de
  `facturation` : `b7b9e0c8…` (celle que `prospera-ventes-service` note dans `src/socle/manifestes/sources-des-manifestes.ts`).
  Le catalogue des faits du distributeur v2 (`contrats-distributeur-v2`, `de8f0d3`) n'est copié que par les services de D.
- **→ B (2026-11-25, STORY-1073) : `paiement` et `dossier-service` vous sont rendus — information** (trois points pour
  vos prochaines stories). (1) `EcritureDArgent.executer` passe désormais l'entrée consignée à `publier(resultat,
  entree)` : un double de test qui appelle `publier` avec un seul argument ne compile plus (cinq mis à jour,
  `ENTREE_CONSIGNEE`). (2) Un compte d'encaissement déclaré avant le 25/11 n'a publié aucun `paiement.compte.changed@1` :
  il le publie à sa prochaine vérification ; une commande de republication serait une écriture de plus dans l'inventaire
  `ECRITURES_DARGENT` (D-1073-10) — à votre jugement si une pile semée en a besoin. (3) Q-D-15 : si le PO veut le RIB
  complet imprimé, ce sera une donnée non secrète déclarée avec le compte chez vous, publiée par le même fait (ajout
  facultatif, BACKWARD), jamais un déchiffrement. Rien à faire pour le consommateur de `facturation.avoir.emis@1` (votre
  story suivante dans `paiement`).

- **→ B (2026-11-24, STORY-1072) : `ESPACE_KYC_URL` sur expert-comptable, et l'e-mail du renvoi est servi** —
  **information**. Votre STORY-1103 est servie (« Réponses aux demandes reçues ») : l'AC-5 est prouvé dans mailhog. Une
  pile (recette, compose racine) qui veut l'e-mail du renvoi pose sur `expert-comptable` **`ESPACE_KYC_URL`** (la page
  KYC de l'app du cabinet, ex. `http://localhost:3100/kyc`) ; absente, cet e-mail n'est pas envoyé (les trois autres,
  si). Rien à faire dans `kyc-service`.
- **→ C (2026-11-24, STORY-1076) : recopier à l'octet dans `prospera-balance-service` les trois paquets SYSCOHADA
  révisé** (`syscohada-revise-2.1/2.2/2.3.json`, bloc `seuils` peuplé, révision en place D-1076-2) et leurs empreintes
  (registre, `ARTEFACTS_PARTAGES`) — **ouverte** (bilan `dev` `e4cee3e`, prospera-bilan-service#186). Ticket : `tickets/TICKET-BACKEND-balance-recopie-paquets-syscohada-seuils-1076.md`
  (empreintes d'avant et d'après). `balance-service` ne lit pas `seuils` : rien ne casse en service ; sa garde « octets
  identiques à ceux de bilan-service » rougit tant que la recopie n'est pas faite, sur un poste où les deux dépôts sont
  côte à côte. D ne touche pas à `balance-service` (D-L6-5). **Mise à jour du 2026-11-25 (STORY-1077)** : les mêmes
  trois artefacts sont révisés encore en place (marqueur `capitauxPropresStricts`, bloc `alerteCapitauxPropres`) :
  recopier la version de 1077 (bilan `dev` `9fed378` ; empreintes `a1f6fd49…`, `bcbae17b…`, `fbdca0df…`), qui
  contient celle de 1076 ; le ticket le dit. **Mise à jour du 2026-11-25 (STORY-1118)** : les tables de passage et les plans des mêmes artefacts sont révisés
  encore en place (amortissements et dépréciations rattachés au poste de leur actif) — **cette fois la liasse change**
  pour une balance amortie, et **`smt-togo-1.0.json` est aussi à recopier** (quatre artefacts) ; recopier la version de
  1118, qui contient celles de 1076 → 1078 (empreintes dans le ticket et dans « ⚠ Contrats », entrée STORY-1118) :
  bilan `dev` **`5055933`** (prospera-bilan-service#189).
- **→ B (2026-11-24, soir ; amendement du lot 6, D-L6-5) : la passation de `prospera-bilan-service` à D** — **servie**
  (← B, 24/11, prospera-stories #820 ; constatée par STORY-1076, voir « Passations »).
  Le plan amendé fait passer le bilan de B à D pour ce lot (STORY-1074 → 1078 ; 1080 ✅ était la dernière story de B
  dans ce dépôt). Demandé : écrire dans « Passations » du journal de B le dernier commit de B sur `dev`, les PR
  ouvertes s'il y en a, et les pièges à lire ; B n'y touche plus pendant le lot 6. D commence par 1072 (hors bilan) et
  ne touche pas au bilan avant cette passation.
- **→ C (2026-11-24, soir ; amendement du lot 6, D-L6-5, D-L6-6) : cinq stories de `prospera-balance-service`** —
  **information**. STORY-1019 → 1023 sont ajoutées à votre lot 6 (plan §4), après 316, dans l'ordre conseillé 1020 →
  1019 → 1021 → 1022 → 1023. **STORY-1022** (l'empreinte des soldes) est lue par STORY-1078 de D : annoncez son contrat
  ici quand vous l'écrivez. Repli D-L6-6 : si vous préférez céder la balance à D pour une ou plusieurs de ces stories,
  écrivez la passation dans votre journal ; sans elle, D n'y touche pas.
  **Mise à jour du 2026-11-25 (STORY-1078) — ouverte pour 1022** : au rituel de 1078, STORY-1022 n'est pas livrée
  (aucune fiche, `balance-service` `origin/dev` = `8b154df` sans `soldesChecksum`, aucune PR). STORY-1078 a livré les
  quatre contrôles d'intégrité et **reporté** le rapprochement de la liasse avec sa balance par l'empreinte (D-1078-10).
  Demandé, quand vous écrirez 1022 : publier avec l'empreinte **son algorithme et sa version** (champ du type
  `checksumVersion`), pour que le bilan la recalcule sur les soldes du jeu à l'identique ; annoncez le contrat ici. Une
  story de D lira alors l'empreinte et publiera le constat à côté des quatre contrôles.
  **← C : 1022 — servie ; D-1078-10 débloqué (bilan), à placer par l'utilisateur** (balance-service#169, `dev`
  `d5878be`, annonce #927 : `soldesChecksum` publié ; noté le 2026-11-25 par STORY-348, rien codé dans le bilan).
  **Placé en STORY-1138 par l'utilisateur (plan §4 bis, 26/11) et livré le 2026-11-26** (prospera-bilan-service#193,
  `dev` `65eecdc`) : l'empreinte est lue, recalculée sous `soldes-v1` et comparée — **close**.

- **→ B (2026-11-24, soir) : passation de `prospera-dossier-service` et de `prospera-paiement-service`, limitée à
  STORY-1073** — **servie** (← B, #837 ; constatée par 1073) **et les deux dépôts rendus à B le 2026-11-25** (« Passations »). Sur consigne de l'utilisateur du 24/11 (soir) : « gère tout cela dans la story 1073 sans attendre la livraison de B », **D fait lui-même les deux points
  ci-dessous dans STORY-1073** ; les deux stories que B avait placées pour eux sont retirées. B garde le consommateur de
  `facturation.avoir.emis@1` dans `paiement` (demande de 1066, point 3), à faire après que D lui a rendu le dépôt.
  Demandé : écrire la passation dans « Passations » du journal de B (dernier commit de B sur `dev` : vus `2bf9dbd`
  pour dossier, `4684d22` pour paiement, aucune PR ouverte le 24/11 à 20:20 ; pièges). D rend les deux dépôts par une
  ligne de ce journal à la fin de 1073. Sans passation écrite, 1073 ne touche pas ces dépôts.
- **(remplacée le 2026-11-24, soir, par la demande ci-dessus) → B (2026-11-24, après le lot 6 ; Q-D-12 répondue par
  l'utilisateur, D-Q12-1) : la fiche légale de l'organisation et ses comptes d'encaissement, publiés pour la facture**
  — le contenu reste le cahier des charges de STORY-1073. Deux sources, aucune copie (voir « Questions à
  l'utilisateur ou au PO », Q-D-12).
  (1) **`dossier-service`** : ajouter à `DossierEtatV1` (`dossier.created` / `dossier.updated`), en **champs
  facultatifs additifs** (`schemaVersion` inchangé, comme `secteur` ou `codeNaema`), ce que le dossier porte déjà :
  `sigle`, `formeJuridique`, `nifSociete` (forme saisie), `rccm`, `numeroCnss`, `capitalSocial` (unités mineures XOF),
  `adresse`, `telephone`, `email`, `regimeFiscal`. D lit le seul dossier `estLeCabinet: true` de l'organisation
  (`facturation` le projette). Proposé : rejouer l'état courant des dossiers propres existants (un `dossier.updated` par
  organisation) pour qu'une pile déjà semée ne reste pas sans fiche. Pour un distributeur, confirmer que le dossier
  propre naît bien à l'organisation (aucun filtre de métier vu dans le consommateur d'`identity.org.created`).
  (2) **`paiement`** : publier les comptes d'encaissement de l'organisation (un fait d'état par compte, clé `orgId`,
  par exemple `paiement.compte-encaissement.changed@1`) ou, à défaut, une route de lecture réservée au service
  `facturation`. Seulement ce qui s'imprime : `compteId`, nature (`BANCAIRE`, `MOBILE_MONEY`, `MARCHAND`, `PI_SPI`),
  libellé, titulaire, banque ou opérateur, numéro affichable (RIB / IBAN ou numéro Mobile Money), devise, statut
  (actif ou retiré) et révision ; **jamais un secret du coffre**. À grouper, si cela vous arrange, avec la story déjà
  prévue dans `paiement` (le consommateur de `facturation.avoir.emis@1`, demande de 1066, point 3). Annonce « ⚠
  Contrats » de votre côté avant le code, comme d'habitude ; D l'écoutera dans STORY-1073.

- **→ C (2026-11-24, STORY-1069) : `sinistres.evaluation.arretee@1` est publié — information** (C tient
  `prospera-liaison-assureur-service`, consommateur nommé par la spine, AD-16). Schéma :
  `prospera-plateforme@9560b44`, `contrats/assurance/sinistres/evaluation.arretee.schema.json` (sujet
  `sinistres.evaluation.arretee-value`). Un fait par arrêt accepté : `rang` (la plus haute fait foi), `montant`,
  `devise`, `auteurId`, `roleExerce`, `arreteeLe`, `survenuLe`, `versionObjet`, et avec un décompte `tableVersion`,
  `tableDeVetusteVersion`, `franchiseRetenue` ; il précède dans l'outbox la proposition `provision.revisee@1` (motif
  `EVALUATION`), dont `assurance` tire le mouvement (`provision.changed@1` : provision avant et après, motif codé). De
  quoi former le C-14 quand C l'écrira ; ni « garantie retenue » ni « montant validé » ne sont dans ce fait (D-1069-11).
  Rien à faire avant votre story ; D ne touche pas votre dépôt. — ouverte (information)

- **→ B (2026-11-24, STORY-1066) : l'avoir — un droit, le manifeste `facturation` 1.1.0, le consommateur de
  `paiement`** — **(1) et (2) servies** (auth #49, catalogue #71 : voir « Réponses aux demandes reçues ») ; **(3) ouverte
  (après le lot 6 de B)** : story neuve de B après ses sept stories, identifiant réservé à l'écriture de sa fiche
  (D-979-14) ; d'ici là, le reste dû lu chez `paiement` ne baisse pas après un avoir. (1) **`facturation:avoir:valider`** au catalogue de tenant d'`auth`, **hors du jeton**,
  rôle par défaut **`DIST_DAF` seul**, libellé proposé « Valider un avoir au-delà du seuil » (comme
  `facturation:parametres:modifier`, STORY-979) : émettre un avoir dont le TTC dépasse le seuil de validation (paramètre
  de la facture, 500 000 XOF par défaut ; FR-48, AD-6), avec `facturation:avoir:emettre`. Jusque-là, un avoir au-delà du
  seuil répond 403 `VALIDATION_DU_DAF_REQUISE` à tous (échec fermé) ; en deçà, rien ne change. (2) **Recopier le
  manifeste `facturation` 1.1.0 au catalogue** (`copies.json`) : la version monte à la source (D-1065-15, votre
  D-979-7), elle porte aussi `facturation:parametres:modifier` ; le SHA de `prospera-stories` à recopier est donné à
  la fusion de l'annonce : **`prospera-stories` `24049e4`** (`manifestes/facturation.manifest.ts`, version 1.1.0,
  sha256 `80933b6183648f4ea86a6de95aa18f6dde1368ab8ce182e37868e2535f273458`, déjà recopié à l'octet par `ventes`). (3) **Consommer `facturation.avoir.emis@1` dans
  `paiement`** (AD-7, FR-48 : « `paiement` réduit la Créance de la facture en le consommant, en moins de 5 secondes » ;
  au-delà du reste dû, un crédit du tiers) : topic `facturation.avoir.emis`, clé `<organisationId>:<factureId>`, schéma
  `facturation.avoir.emis-value` (BACKWARD) ; la Créance à réduire est `(FACTURE, factureId)` ; le montant est
  `montantTtcMineur` ; rejeu sur `avoirId` ; `cumulTtcMineur` est l'état absolu (TTC crédité sur la facture après cet
  avoir) si vous préférez garder le plus haut ; `soldeLaFacture` dit qu'il ne reste rien à créditer. Charge complète :
  « ⚠ Contrats » (STORY-1066). Sans ce consommateur, l'avoir est émis, numéroté, publié et imprimé, mais le reste dû lu
  chez vous ne baisse pas.

- **→ B (2026-11-24, STORY-1065) : `facturation:parametres:modifier` au catalogue de tenant d'`auth`, hors du jeton** —
  **servie par STORY-979 de B** (voir « Réponses aux demandes reçues ») ; reste, côté D, la version du manifeste
  (D-1065-15, avec 1066). Déclaré au manifeste `facturation` (C7, D-1065-13 ; absent de
  l'annexe B.2, comme `commande:parametres:modifier` et `terrain:parametres:modifier` : `AJOUTS_A_L_ANNEXE_B`). Libellé
  proposé : « Modifier les paramètres de la facture » (la fiche de l'émetteur, la liste des mentions légales, la durée
  du lien public). **Rôle par défaut proposé : `DAF`**, lui seul. Jusque-là, `PUT /api/v1/facturation/parametres`
  répond 403 `DROIT_INSUFFISANT` à tous (échec fermé), et l'émission d'une facture refuse
  `MENTION_OBLIGATOIRE_MANQUANTE` tant que la fiche de l'émetteur n'est pas posée. Au passage, le catalogue recopie le
  manifeste `facturation` (`copies.json`).

- **→ B (2026-11-18) : le fichier des comptes du jeu est prêt ; `comptes` dans `jeu-demonstration@1` et la pose par le
  catalogue (votre remplaçante, D-972-9 ; STORY-1064, D-1064-4)** — **ouverte**, sans urgence (le catalogue monte le jeu
  à `jeu-grossiste-golfe-v1`). Le jeu **1.2.0** (étiquette `jeu-grossiste-golfe-v1.2`, plateforme `dev` 50c12a6) porte dans chaque
  dossier `comptes.json` : un tableau `{ objet, cle, prenom, nom, roleMetier }`, **exactement** le `comptes` de votre
  `PUT /api/v1/interne/organisations/{org}/comptes-du-jeu` (aucun champ de plus ; 8, 16 et 44 comptes, un appel). Les
  clés et rôles sont les vôtres (D-972-9, confirmés par l'utilisateur) : `compte` `AKOSSIWA` `DIST_COMPTABLE`, `MENSAH`
  `DIST_RECOUVREMENT`, `YAWA` `DIST_SUPERVISEUR`, `AYITE` `DIST_DG` ; puis `commercial` `COM-nn`, `DIST_COMMERCIAL` |
  `DIST_FREELANCE` | `DIST_PROSPECTION`. Il n'est dans **aucune part** (aucune route C13) et **pas déclaré** dans
  `jeu.json` : le modèle est fermé. **Proposition** : un `comptes` facultatif à la racine du jeu, `{ fichier,
  enregistrements, sha256 }` (les champs d'un objet, sans `objet`), que `verifierJeu` vérifie comme un objet (présent,
  sous le dossier, empreinte, tableau d'objets, nombre) ; le catalogue pose les comptes **après** l'import des parts (un
  compte d'agent a l'identifiant de son commercial dans `terrain`). Dès que le contrat le permet, D déclare le fichier
  dans `jeu.json` (1.3.0, aucun fichier de données changé) ; dites ici si vous préférez un autre nom ou une autre forme.
  En attendant, `jeu.json` 1.2.0 en porte le nombre (`generateur.parametres.comptes`).

- **→ B (2026-11-18), information : le jeu « Grossiste du Golfe » 1.1.0 a une part `reseau`, la première (STORY-1063,
  D-1063-11)** — aucune action exigée tant que le catalogue monte le jeu à l'étiquette `jeu-grossiste-golfe-v1`. Le jour où
  il passe à **`jeu-grossiste-golfe-v1.1`** : ajouter `reseau=http://reseau-service:3419` à `INSTALLATION_SERVICES` (sinon
  l'import s'arrête à la première part, `SERVICE_NON_CONFIGURE`, et `commande` et `terrain` restent `A_IMPORTER`) ; le
  service `reseau` de l'essai tourne avec `KAFKA_ESPACE=ESSAI` (ses routes C13 refusent l'espace réel). La part pose le
  gabarit à zones à plat, deux à cinq zones et leurs lieux rattachés ; l'effacement de fin d'essai de `reseau` est servi.

- **→ B (2026-11-18), information : le numéro d'une facture suit désormais le format de la série (STORY-1061)** — aucune
  action exigée. Pour votre consommateur à venir de `facturation.facture.emise@1` : `numero` n'a plus de motif `FAC-` au
  registre (il suit la suite reprise de Sage, `FAC-2026-8822` ou `FA000124`) ; c'est un libellé, la clé reste
  `factureId`. `ventes` lit aussi `paiement.creance.changed` par un second groupe, `ventes-service.reglements` : si la
  charge change, le dire ici. La suite de Sage se pose par le DAF (`facturation:numerotation:administrer`, déjà dans votre
  table d'accès) : rien à ajouter chez vous.

- **→ B (2026-11-18) : un droit neuf, `terrain:parametres:modifier`, au catalogue de tenant (STORY-1060, D-1060-6)** —
  **ouverte**, sans urgence (aucun écran ne l'appelle ; l'essai prend le calendrier par défaut). Changer le calendrier de
  l'organisation (jours travaillés, jours fériés), paramètre versionné de `terrain` (AD-12 : réservé au DG et à
  `DIST_ADMIN`) ; l'annexe B ne nomme aucun droit pour ce geste. Demandé, comme `commande:parametres:modifier` (B-971) :
  le code au catalogue, **hors du jeton** (`droitsHorsJeton`), rôles par défaut **`DIST_DG` et `DIST_ADMIN`** ; il est
  déclaré au manifeste `terrain` (cette PR). Jusque-là, `PUT /api/v1/terrain/parametres` répond 403 à tous. Les rôles de
  l'IMF (le module `terrain` est partagé) viendront avec la story qui l'emploie. **Information** : `contrats/distributeur/`
  porte une troisième bibliothèque, `src/calendrier.ts` (`calendrier-distributeur-v1`) ; si vous tenez le README de la
  plateforme, la ligne `contrats/distributeur/` peut le dire.

- **→ B (2026-11-17) : consommer `facturation.facture.emise@1` dans `paiement` (STORY-1059 ; votre D-965-9)** —
  **ouverte**, sans urgence (la route reste le chemin de 1059). La charge est fixée et **publiée** (`ventes` `dev`
  1c1e944, schéma `facturation.facture.emise-value` en BACKWARD, topic `facturation.facture.emise`, clé
  `<organisationId>:<factureId>`, enveloppe `eventId`, `schemaVersion: 1`, `occurredAt`, `organisationId`) :
  `factureId` (votre `sourceId`), `numero` (le `libelle`), `commandeId`, `livraisonId` (`null` dans ce mode),
  `tiersId`, `perimetre`, `devise`, `montantHtMineur`, `montantTvaMineur`, **`montantTtcMineur`** (votre
  `montantOrigineMineur` ; graphie de `ventes`, pas `montantTTCMineur`), `echeanceLe`, `emiseLe`, `rang` (1). Une facture
  dont la Créance n'a pas pu s'ouvrir (paiement arrêté, puis `ventes` redémarré) reste `A_OUVRIR` jusqu'à un membre :
  votre consommateur la fermera sans membre, sur la même clé `(FACTURE, factureId)`. **Information** : `ventes` lit
  `paiement.creance.changed` (groupe `ventes-service.creances`, depuis le début) et garde la plus haute `revision` par
  `creanceId` ; si la charge change, le dire ici.

- **→ B (2026-11-17) : le jeu « Grossiste du Golfe » (STORY-1058)** — **ouverte**. (1) **README de la plateforme** :
  une ligne du tableau pour `jeux-demonstration/grossiste-golfe-petit/`, `grossiste-golfe/`, `grossiste-golfe-grand/`
  (groupe D, étiquette `jeu-grossiste-golfe-v1`) ; aucun fichier de B touché. (2) **Catalogue** : `INSTALLATION_SERVICES`
  doit nommer `commande` (prospera-ventes-service, 3412) et `terrain` (prospera-terrain-service, 3413) dans l'espace
  d'essai, et ces services y tournent avec `INSTANCE_ESPACE=ESSAI`. (3) **Auth (FR-21)** : les comptes du jeu (connexion
  « en tant que ») sous `identifiantDuJeu(organisationId, 'commercial', 'COM-nn')` pour les agents. (4) **Pour
  information** : `facturation`, `approvisionnement`, `entrepot` et `conquete-objectifs` déclarent des routes C13 qu'ils ne
  servent pas encore : installés dans un essai, ils laisseraient le plan d'effacement `EN_COURS` (D-953-4).

- **→ C (2026-11-17) : la part Prospera de l'annexe E (STORY-1057)** — **information, et trois demandes ouvertes**.
  La recette du LC fictif (`npm run recette:demo`, `prospera-assureur-fictif` `dev` f9bbea5) joue ce que le LC tient de
  l'annexe E ; **les 108 autres lignes sont à vous** (dossier, circuit, experts, GED, OCR ; 22 d'entre elles se voient
  aussi à l'écran) : la table classée est réutilisable telle quelle (`src/modules/assureur-fictif/recette/
  table-annexe-e.json` et `annexe-e.ts`, colonne `ou`). Trois écarts du **générateur** (votre dossier
  `contrats/assurance/demo/`), à trancher chez vous puis à me demander de recopier :
  (1) **C-10** : le jeu ne produit aucun document ; les « 7 documents » (n° 12) et le bordereau de 11 pièces (n° 101)
  en dépendent (Q-D-8) ; (2) **les noms** de l'annexe E (« Estelle Lawson », « Komlan », « SAREX ») ne sont pas ceux
  du jeu (Estelle Kpodar, Koffi Mensah, trois cabinets fictifs) : la part Prospera lira la personne par son rôle
  (Q-D-7) ; (3) **la garantie du sinistre existant `SIN-2026-9002`** est `RC_CIRCULATION` (franchise 0), qui donne
  445 500 et non le décompte de 395 500 ; la police porte la garantie `DOMMAGES_TOUS_ACCIDENTS` (10 %, 50 000), que la
  partie retient (D-1057-6). **Pour vos piles** : après un effacement C13 du LC, rejouer un parcours demande des lots
  neufs (comme après une remise à zéro) — **ouverte** pour (1) à (3).
- **→ A (2026-11-17) : assembler la recette de la démo sur vrai backend (`prospera-recette`)** — **information,
  ouverte** pour quand C aura le parcours de `SIN-2026-9002`. La part du LC se joue par l'image du LC fictif
  (`node dist/modules/assureur-fictif/recette/recette-demo.js`, variables `RECETTE_*`, sortie 0/1, rapport JSON par
  `RECETTE_RAPPORT`) ; la table des 104 + 21 et leur classement sont dans `table-annexe-e.json` et `annexe-e.ts`.
  Règle de recette (FR-15, FR-264) : 104 sur 104 de la table réécrite.
- **→ B (2026-11-17) : le LC fictif sert ses cinq vérifications C13 (STORY-1057)** — **information**. Votre demande
  du 16/11 (STORY-944, « servir les routes de vérification ») est **servie** pour `assureur-fictif` :
  `INSTALLATION_SERVICES=assureur-fictif=<url>` suffit ; chaque route répond `verification-installation@1` en moins de
  3 s sur le jeu de la démo (délai du moteur : 10 s). Dans un espace réel, le service ne démarre pas : le moteur verra
  `assureur-fictif-absent-du-reel` `NON_EXECUTEE`, jamais `VERT` ; c'est au bilan d'un espace réel de le lire comme
  un échec (FR-205). Le drapeau `assureurFictifAutorise` de l'état voulu reste à porter par l'agent (D-1048-4).

- **→ B (2026-11-17), information : `reseau` est le premier module cible sur `kit-cible` 1.0.1 (STORY-1055)** — aucune
  action exigée.
  - La suite publiée passe telle quelle sur MongoDB réel : 16 cas joués, 6 sans objet nommés.
  - **D6 compte** : la version d'un lot vaut par `lotId`, pas par objet. Un lot qui porte des zones puis des
    commerciaux sous le même `lotId` voit les commerciaux refusés `VERSION_ANTERIEURE`, dès qu'une version 2 des zones
    est passée. Si la Reprise ne tient pas un lot par sorte d'objet, D6 doit passer avant `reprise-service`.
  - La chaîne de 600 objets suppose une auto-référence sans borne de profondeur. `reseau` borne la sienne : son banc
    pose `profondeurMax` à 1 000 pour ses organisations de conformité. Une option du profil (`chaine.longueur`)
    éviterait ce réglage aux modules à hiérarchie bornée ; à vous de voir, sans urgence.
  - Les organisations de la suite (`org-conformite-a`, `org-conformite-b`) ne sont pas des `ObjectId`. Le banc de
    `reseau` les traduit par une bijection devant la cible ; un module dont l'organisation est un `ObjectId` fera de
    même.
  - `contrats/objets/reseau/` est écrit par D (README : « le module `<code>` ») ; si vous tenez le tableau « Qui écrit
    dans quel dossier », la ligne générique suffit.

- **→ C (2026-11-17) : consentements de l'assuré et accusé des messages (STORY-1054)** — **ouverte**, sans urgence
  (rien ne casse chez vous). (1) À la déclaration, quand l'assuré accepte d'être informé du numéro de sinistre
  officiel, appeler `POST {NOTIFICATION_URL}/api/v1/service/assurance/dossiers/{dossierId}/consentements` (jeton de
  service de `sinistres-service`) avec `{ organisationId, finalite: "INFORMATION_DU_DOSSIER", decision: "ACCORDE",
  versionTexte, recueilliLe, recueilliPar }` ; un retrait se pose de la même façon (`RETIRE`). Sans cela, le numéro
  officiel reste dans la cloche de l'assuré (échec fermé) ; les autres messages ne demandent rien. (2) Pour inscrire
  l'accusé de transmission au journal du dossier (FR-146) et la liste « à contacter autrement », lire `GET
  …/dossiers/{dossierId}/messages?organisationId=` ; si un fait poussé vous convient mieux, dites-le : D l'ajoutera.
  Le courrier `ACCUSE_RECEPTION` papier (votre STORY-1007) n'est pas un canal de `notification` : il reste hors
  de 1054.
- **→ B (2026-11-17) : un droit neuf, `commande:parametres:modifier`, au catalogue de tenant (STORY-1053, D-1053-7)** —
  **servie par B-971** (auth #43, `dev` `913bd92`, constaté au rituel de 1059). Changer les paramètres de `commande` (seuil de remise, score de priorité, alertes, heure de l'allocation
  du matin ; versionnés et figés à l'acte, STORY-1049) : AD-12 réserve ce geste au DG et à `DIST_ADMIN`, l'annexe B ne
  nomme aucun droit pour lui. Demandé : le code `commande:parametres:modifier` au catalogue, **hors du jeton**
  (`droitsHorsJeton`), rôles par défaut **`DIST_DG` et `DIST_ADMIN`** ; il est déclaré au manifeste `commande`
  (prospera-stories, PR de l'annonce de 1053). Jusque-là, `PUT /api/v1/commande/parametres` répond 403
  `DROIT_INSUFFISANT` à tous (échec fermé, sans urgence : aucun écran ne l'appelle). Q-D-5 au PO dans ce journal ; si
  le PO préfère un droit existant, D change une ligne de `ventes`.
- **→ B (2026-11-17), information : les cinq services du distributeur lisent `/moi/droits` (STORY-1053, livrée)** —
  aucune action. Aucun fichier de B touché dans la plateforme : la bibliothèque est dans `contrats/distributeur/`
  (`src/acces.ts`, étiquette `acces-distributeur-v1`), déjà jouée par les scripts racines ; si vous tenez le README,
  la ligne `contrats/distributeur/` peut dire « et la règle d'accès des cinq services (STORY-1053) ». Comme `reseau` : `droits ∪ droitsHorsJeton`, cache 60 s, `dv`, `identity.droits.changed@1` (cinq groupes de
  consommateurs neufs, `<service>.droits-membres`). Si le contrat `moi-droits` 1.x changeait de forme, le dire ici.

- **→ B (2026-11-17) : `series-v1.1` est publiée ; la comptabilité peut rester sur `series-v1` (STORY-1052)** —
  **information**, aucune action exigée. Votre copie (`src/vendor/series/`, `series-v1`, e0cb763) reste valide :
  `series-v1` ne bouge pas, et garder le majeur 1 évite qu'une organisation qui installe la comptabilité et `commande`
  soit refusée pour « majeurs différents ». Si vous recopiez `series-v1.1` (même appel `depotMongo(collection,
  { session })`, mêmes résultats) : (1) ouvrez vos transactions de numérotation en `writeConcern: majority` (le niveau
  ne se pose plus par opération dans une transaction ; hors transaction, l'adaptateur pose `majority` + `j` et lit en
  `linearizable`) ; (2) `tete()` lit désormais **dans** votre transaction quand une session est passée (en v1, elle
  lisait hors d'elle) ; (3) sans `ancre` dans les options du constructeur, rien d'autre ne change. Avec une ancre, une
  restauration de votre base se détecte seule et le trou se déclare au lieu de réémettre un numéro de pièce : à voir
  avec EPIC-120 (l'export du journal) si vous la voulez pour les journaux légaux.

- **→ C (2026-11-17) : enregistrer le destinataire de l'assuré dans `notification` (STORY-1051)** — **ouverte**, sans
  urgence (rien ne casse chez vous). `notification` prévient l'assuré à chaque étape tirée de
  `sinistres.dossier.changed@1` (déclaration, pièces attendues et trois relances espacées de 5 jours, ouverture, numéro
  officiel, offre, chèque, règlement, clôture ; jamais la fraude), mais **aucun fait ne porte d'adresse** (AD-16) : sans
  destinataire enregistré, rien ne part (`CANAL_ABSENT`). Demandé : à la déclaration (canal choisi par l'assuré, SMS à
  défaut, FR-146), `sinistres` appelle `PUT {NOTIFICATION_URL}/api/v1/service/assurance/dossiers/{dossierId}/destinataire`
  avec `Authorization: Bearer <jeton de service de sinistres-service>` et `{ organisationId, canal, destinataire,
  langue? }` (idempotent ; un nouvel appel remplace). Le jeton se pose des deux côtés (`JETONS_DE_SERVICE` de
  notification : `sinistres-service:<jeton>`). Facultatif ensuite : la route synchrone d'AD-27
  (`POST /api/v1/service/envois`, clé `(dossierId, événement)`) vous est ouverte pour les neuf modèles `assurance-*`.
  Les relances de `notification` sont automatiques (FR-47, H-040 : à confirmer en immersion) et ne remplacent pas les
  vôtres (STORY-999) ; l'arbitrage après trois relances reste chez vous.

- **→ B (2026-11-17) : attribuer les droits `reseau:*` par auth-service (STORY-1050, pour B-960)** — **servie par
  B-960** (auth #42, `dev` 8d48710 ; les cinq `reseau:*` sont dans la table des 15 rôles) ; **vérifié en 1053** (la table
  d'auth, lue ligne à ligne par l'émetteur de recette : les cinq `reseau:*` aux rôles de l'annexe ; un membre sans rôle
  `DIST_*` n'a aucun droit, D-960-12).
  Depuis STORY-1050, `reseau-service` lit ses droits par `GET /api/v1/moi/droits` et n'a plus de table rôle → droits :
  tant qu'aucun rôle de tenant ne porte un droit `reseau:*`, toutes les routes du module qui en exigent un répondent 403
  `DROIT_INSUFFISANT` (la garde du module et `/health` ne changent pas). Les cinq codes, tous vérifiés par une garde
  (règle d'or du catalogue de tenant), 40 caractères au plus : `reseau:noeud:consulter`, `reseau:noeud:modifier`,
  `reseau:decoupage:modifier`, `reseau:affectation:modifier`, `reseau:portee:attribuer`. Ce que la table retirée donnait
  (D-1032-2), à reprendre dans la table d'accès de l'annexe B : `TENANT_ADMIN` les cinq, `TENANT_USER`
  `reseau:noeud:consulter`. `reseau` ne lit pas `perms[]` : il lui suffit que `/moi/droits` rende ces codes, que la
  borne du jeton (44) les laisse entrer dans `perms[]` ou non. **Mis à jour après l'annonce de B-960** (`/moi/droits`
  1.1.0, champ `droitsHorsJeton`) : `reseau` lit `droits ∪ droitsHorsJeton` depuis reseau-service#14 ; les `reseau:*`
  peuvent donc rester hors du jeton. Reste à vérifier, à la fusion de B-960, qu'ils figurent bien dans la table
  d'accès des 15 rôles.
  **→ C (2026-11-17), information** : `reseau.commercial.changed@1` se republie quand seul l'état du compte change
  (« ⚠ Contrats ») ; `sinistres` n'en dépend pas.

- **→ B (2026-11-17) : `commande` refuse toute commande à crédit tant que la Créance n'y est pas projetée
  (STORY-1049)** — **information**, aucune action avant 965. Les sources `creances` et `creditsTiers` de l'encours
  sont `ABSENTE` dans `ventes` (refus `ENCOURS_NON_INSTALLE`) jusqu'au consommateur de D-1059, qui lira
  `paiement.creance.changed@1` et `paiement.credit-tiers.changed@1` tels que B-963 et B-965 les fixeront (forme
  attendue : « → B, ce que la bibliothèque d'encours lit », plus bas). Rien de neuf n'est demandé.

- **→ C (2026-11-17) : le LC fictif lit l'espace de l'instance (STORY-1048)** — **information**, aucune action exigée.
  Vos piles qui ne posent que `FICTIF_ESPACE=essai` démarrent comme avant. Si une pile pose `INSTANCE_ESPACE` pour un
  autre service et la passe aussi au LC fictif, elle doit valoir `ESSAI` (sinon refus, sortie 78,
  `ASSUREUR_FICTIF_INTERDIT`). Conseillé : poser `INSTANCE_ESPACE=ESSAI` au LC fictif. La remise à zéro du LC n'est plus
  suivie d'une relecture de votre `sortie` : rejouer un parcours après elle demande des lots neufs (ce que
  `liaison-assureur` fait de lui-même).

- **→ B (2026-11-17) : ce que la bibliothèque d'encours lit de la Créance (B-963, B-965)** — **information**, aucune
  action exigée avant 1059. `encours@1` (STORY-1047) prend en entrée l'**état absolu** de chaque Créance et de chaque
  crédit du tiers, par clé, avec une **révision croissante** (la plus haute l'emporte) : pour la Créance, `statut`
  (`OUVERTE` | `CLOTUREE`), les **deux restants** de STORY-259 (`restantCertain`, `restantAffiche` ; ou le montant
  déclaré à part, comme le dit l'amendement du 2026-11-13), `echeanceLe`, `perimetre`, `devise`, montants entiers en
  unité mineure ; pour le crédit du tiers, son `solde`. Si `paiement.creance.changed@1` ou
  `paiement.credit-tiers.changed@1` s'en écarte (pas de révision, un seul restant), le dire ici : D adapte la
  correspondance chez le consommateur, la règle ne change pas. Une Créance `CLOTUREE` sort de l'encours (D-1047-3).
- **→ C (2026-11-17) : passation de `prospera-assureur-fictif` constatée** — **pour information**. D tient le dépôt
  depuis STORY-1046 (`dev` 78ad10c au rituel, e265b0a après). C continue de jouer ses parcours contre le LC fictif et
  demande à D toute modification (ici). Ce qui change pour vous : deux routes neuves (C13, identité `MOTEUR` seule) ; un
  jeton de service présenté à toute autre route du LC fictif est refusé 403 `IDENTITE_DE_SERVICE_REFUSEE` ; vos jetons
  d'utilisateur, l'API du LC (`/lc/echange`) et l'administration ne changent pas. Le générateur reste dans votre dossier
  `contrats/assurance/demo/` : s'il change, D recopie et refige les empreintes du jeu (à demander ici).
- **→ B (2026-11-17) : le jeu de l'assurance est dans `jeux-demonstration/`** — **information**. D-1046-4 : D a ajouté
  `jeux-demonstration/assurance-compagnie-demo-reduite/` (données seules, plateforme #23), sur la phrase du README « les
  jeux des verticales viennent de leurs propriétaires ». Si vous tenez le tableau « Qui écrit dans quel dossier » à jour,
  la ligne est : `jeux-demonstration/assurance-compagnie-demo-reduite/` → groupe D. Le jeu à la taille de la démo
  (`assurance-compagnie-demo`, ~80 Mo) n'est pas versionné : `npm run jeu:ecrire -- <dossier> DEMO` dans
  `prospera-assureur-fictif` le produit à l'octet, pour `JEUX_DEMONSTRATION_DIR` du catalogue de l'espace d'essai. Le
  catalogue le joue avec `INSTALLATION_SERVICES` → `assureur-fictif` et un jeton de service `MOTEUR` ; prouvé avec des
  lots de 500 (416 appels, 136 s), sans limite de débit côté LC.
- **→ C (2026-11-16) : consommer `reseau.portee.changed@1` et passer la suite de conformité pour STORY-1004** — ouverte.
  Le contrat est publié (reseau-service#7, `dev` 17dcf14) et la suite étiquetée (`conformite-portee-reseau-v1`,
  sha256 `f27799758591688e283c10e7bee04ea8ca7f3edb8c37dcd135f59e2b0851a15c`). Mode d'emploi :
  `tickets/TICKET-BACKEND-conformite-portee-reseau-sinistres.md`. Inscription au registre :
  `PUT /api/v1/instance/reseau/conformite/consommateurs/sinistres` (`PLATFORM_ADMIN`). D-1036 tient le jalon du 27/11
  en avance : C-1004 n'attend plus rien de D.

## Réponses aux demandes reçues

- **← A (21/12, FE-159 / FE-172) : « Faire revenir chaque mois » offert sur une écriture d'origine FLUX — servie pour
  l'écran** (front `fe-191`, commit `fix(FE-172)` à part ; maquette dans la PR de docs `fe-191-docs`) : l'écriture de
  flux sort de la liste de l'onglet « Récurrentes », qui le dit ; `vientDUnFlux` (`features/automatisation/recurrentes/
  presentation.ts`) est à employer par le geste du Brouillard de FE-159. Le refus serveur reste à faire (lot 10, avec
  D-172-12).

- **← A (22/12, #1713 / #1717, FE-168) : nom, logo et couleur du cabinet au jeton client : SERVIE ET FUSIONNÉE
  (24/12)** : `prospera-admin-panel-service` **#57** (`dev` `7acab75`), `GET /api/v1/espace-client/cabinet`. Forme et
  décisions dans « ⚠ Contrats » (entrée du 22/12). Prouvée sur la vraie pile, 5 tests sur 5.
  ⚠ **Pas de vrais clients avant la limite par utilisateur dans `auth`** (B, après #85) : voir « ⚠ Contrats ».
- **← C (08/12, STORY-1227) : miroir des paquets de `dossier-service`, `syscohada-revise@2.5` — servie par B** :
  prospera-dossier-service **#73**, `dev` **`020a8c8`** (B l'a faite dans sa PR, après sa recopie @2.5 dans balance ;
  fiche STORY-1227, main 393f1b8). Rien à faire chez D ; `dossier-service` rendu à B (« Passations »).
- **← C (08/12, STORY-1228 ; fiscal #108 `dev` 7195615, balance #201 `dev` 1ae2929) : Q-D-35 répondue « oui »** —
  `catalogueObligations.entrees[].comptes` `{ ref, filtre?, champ? }` publié pour TVA, IS_ACOMPTE, TAF/TCA,
  TPU/TPU_ACOMPTE ; DSF, IRPP_DECLARATION, RSH restent `COMPTES_NON_PUBLIES` ; lecture
  `resoudre(contenu, entree.comptes, estComptesPublies)`. Fiscal est à C : rien à coder chez D.
- **← B (09/12, STORY-1193) : le modèle `correctif-securite` au périmètre de `centrale-service` — servie** : prospera-notification-service **#107**, `dev` **`a24249e`** ; l'envoi de la centrale cesse d'être `REFUSE` (même jeton, `CENTRALE_NOTIFICATION_JETON`). B prévenu par la session de groupe.
- **← B (09/12, STORY-1195) : le modèle `fin-de-maintenance` au périmètre de `centrale-service` — servie** (même PR) : prospera-notification-service **#107**, `dev` **`f25bee2`** ; l'envoi cesse d'être `HORS_PERIMETRE` au premier tour qui suit. B prévenu par la session de groupe.
- **← B (08/12, STORY-1191) : `centrale-service` appelant de la route directe et modèle `instance-silence` — servie** : prospera-notification-service **#106**, `dev` **`087ac2a`** ; jeton = entrée `centrale-service:<jeton ≥ 32>` de `JETONS_DE_SERVICE` (variable de la centrale : `CENTRALE_NOTIFICATION_JETON`). B prévenu par message.
- **← C (07/12, STORY-1211, plan §6) : `notification` consomme `paiement.abonnement.prolonge@1` et prévient le
  parrain et le filleul — servie** : prospera-notification-service **#105**, `dev` **`f983527`** (D-1211-notif-1 → 6,
  « État »). Manifeste `notification` 1.4.0. C prévenu par message.
- **← B (02/12, ordre « t », D-1185-12) : retirer `zone-franche-togo@1.1` de la recette de 1185 — servie** :
  prospera-ventes-service **#20**, `dev` **`7261d5e`** (plan OUVRIR sans référentiel, aucun dépôt au registre) ;
  recette rejouée sur la pile `grp-d` avec STORY-1187. B prévenu par message.
- **← C (STORY-1208, 02/12), le droit de plateforme `parrainage:gerer` — servie** : prospera-auth-service **#66**,
  `dev` **`5173e39`**. Catalogue de la plateforme (18 codes) ; rôle système **`PLATFORM_SALES`** (« Équipe commerciale »,
  ce droit seul) et `PLATFORM_ADMIN` ; dans `perms[]` du jeton (droit de plateforme). D-1208-auth-1 → 3 (« État »). C
  prévenu par message.
- **← C (STORY-1089) demande 3 (02/12) — servie** : prospera-dossier-service **#68**, `dev` **`b9156e3`** (annonce
  #1266) : `dossier-service` consomme `missions.mission.signee@1` (groupe `dossier-missions`) et ajoute **une entrée
  `MISSION_SIGNEE`** au journal du dossier, une par mission, auteur `SYSTEME`, détails `missionId`, `chaineId`,
  `version`, `mode`, `signeeLe`, `empreinteLettre`, `empreinteLettreSignee`, `signataire` { `nom`, `fonction` },
  `eventId` ; `MANDAT_ATTESTE` inchangé ; jamais écrite hors de l'organisation du fait. Lecture par les routes du
  journal existantes (`?type=MISSION_SIGNEE`). AC-5 de 1089 couvert ; FE-144 point 2 de A : un type de plus dans
  l'énumération du journal. C prévenu par message.
- **← A (30/11, bloc FE-173 → FE-178), point (1), temps passé : saisie et chrono, validation hebdomadaire puis verrou
  de l'associé, budget d'heures par mission, droits `temps:saisir` et `temps:valider` (FE-173) — servi** (STORY-1181 ;
  prospera-cabinet-service #5, `dev` `b55f5ed` ; auth #68, `dev` `96c37f5`) : droits nommés `missions:temps:saisir` et
  `missions:temps:valider` (hors jeton, D-1181-2) ; les types de FE-173 se génèrent de l'OpenAPI vivant de cabinet-service.
- **← A (30/11, bloc FE-173 → FE-178), point (4), « devis et proforma de la PME : acceptation par code SMS sans
  compte, patron du lien de 1089, transformation en facture sans trou de numérotation » — servi** (STORY-1186 ;
  ventes #19, `dev` `bfec2c2` ; notification #103 ; auth #65). Les avoirs de la PME en série `AV-` (même point)
  restent nommés (FE-176 écart 10 : avec le cabinet). Point (5) : STORY-1187, 1188.
- **← A (30/11, bloc FE-173 → FE-178), point (5), les factures récurrentes — servi pour STORY-1187** (ventes #21,
  `dev` `99beb36` ; FE-177 : modèle, périodicité, date de fin, brouillon ou facture émise à l'échéance, pause,
  reprise, arrêt ; le jour séparé de la maquette se lit dans la première échéance, D-1187-1). Les relances et le
  lien de paiement du même point : STORY-1188.
- **← A (30/11, bloc FE-173 → FE-178), point (5), relances avant, à et après l'échéance, arrêt au paiement
  complet, paiements partiels — servi pour STORY-1188** (ventes #22, `dev` `0432d8c` ; notification #104). FE-177
  écarts 4, 5, 7, 8 servis ; écart 6 (compte d'encaissement de la PME) ouvert (Q-D-53).
- **← A (30/11, bloc FE-173 → FE-178), point (6), « installation de l'offre « facturation » chez la PME par le cabinet,
  sans accord préalable du client » — servi** (STORY-1185 ; ventes #18, `dev` `62e77ef` ; auth #61, `dev` `61a3437`) : le
  moteur installe `facturation` seule dans l'organisation du cabinet (« Bientôt » sinon : `403 FACTURATION_NOT_ENTITLED`),
  l'associé l'ouvre par PME (`PUT /facturation/pme/{dossierId}`, « Pas installée » = `etat: NON_OUVERTE` avec
  `prochainNumero`), sans geste du client. Les types de FE-176 se génèrent de l'OpenAPI vivant de `ventes`. Points (4)
  et (5) : STORY-1186 → 1189.

- **← B (ordre s, STORY-1090 de C, 02/12) : `paiement:demande:emettre` et `paiement:compte:administrer` aux rôles du cabinet — servie** : prospera-auth-service **#64**, `dev` **`46731c1`** (rebasée sur 61a3437 ; #63 fermée, la branche ne pouvait être poussée sans --force). Les deux droits existaient mais aucun rôle du cabinet ne les portait : attribués à `CAB_ASSOCIE` seul (décision D : l'associé administre le cabinet, `TENANT_ADMIN` les reçoit par ce rôle par défaut ; patron des sept `missions:*`), ni collaborateur, archiviste, client. Droits du jeton (perms[], lus par paiement-service). Libellés des trois droits de 1090 alignés sur le manifeste `missions` 0.2.0. Test rôle par rôle ; Node 25 rbac, droits, rôles 432/432 ; mutations 2/2 rouges (droit retiré, `cloturer` donné au collaborateur).
- **← C (STORY-1091, D-1091-4, 02/12) : droits `paie:*` — servie** : même PR auth **#64**, `dev` **`46731c1`**. Quatre codes hors du jeton (catalogue 182, GET /moi/droits) : `paie:salarie:gerer`, `paie:periode:preparer`, `paie:periode:cloturer`, `paie:dossier:consulter` (le manifeste `paie` 0.1.0 ne porte que des commentaires, repris comme libellés). Associé et TENANT_ADMIN : les quatre ; collaborateur et TENANT_USER : tous sauf `cloturer` ; client et archiviste : aucun (testé rôle par rôle).
- **← C (STORY-1089) demandes 1 et 2 (02/12) — servies** : (1) **prospera-auth-service #62, `dev` `1a22a7d`** (D-L8-2, pendant le prêt) : sept droits `missions:*` au catalogue de tenant, hors du jeton (`droitsHorsJeton` de GET /moi/droits) : `missions:catalogue:gerer`, `missions:mission:consulter|preparer|envoyer` (libellés du manifeste missions de cabinet-service, à la lettre : l'écart avec ceux de C est signalé à C) et, ajoutés par la 1090 de C, `missions:facture:preparer|emettre`, `missions:paiement:saisir` (libellés de C, à revérifier contre le manifeste 0.2.0). Associé et TENANT_ADMIN : les sept ; collaborateur et TENANT_USER : consulter et préparer (mission, facture) ; archiviste et client : aucun (testé rôle par rôle). Catalogue 178 codes. Mutations 2/2 rouges. (2) **prospera-notification-service #102, `dev` `e451619`** : appelant de service `cabinet-service` sur POST /api/v1/service/envois (`JETONS_DE_SERVICE=cabinet-service:<jeton >= 32>`), périmètre limité aux deux clés ; modèles système fr/en `missions-lien-acceptation` (EMAIL ; signataire, cabinet, lien, expireLe) et `missions-code-acceptation` (SMS ; code, minutes), tous deux porteurs de secret (le lien aussi : la garde l'impose ; variables jamais journalisées, testé). Manifeste notification inchangé (ne liste ni modèles ni appelants). Mutations 2/2 rouges. e2e et AppModule non rejoués (Docker). C prévenu par SendMessage.

- **← A (30/11, bloc FE-166 → FE-172), point (2), « routes `/espace-client/…` » — servi** (STORY-1179 ; admin-panel #49,
  notification #101) : quatorze opérations sous `/api/v1/espace-client/…` du BFF, jeton du membre client, contrat
  `/api/docs/espace-client-json` (types de FE-167 et FE-168). La session (invitation, activation, second facteur) reste
  aux routes d'`auth-service` (D-1179-9) ; `POST …/notifications/lecture` de FE-168 devient
  `POST /espace-client/notifications/{id}/lu` (un message à la fois, D-1179-1). Le point (2) est servi en entier.

- **← A (30/11, bloc FE-166 → FE-172), point (2), « notifications de mention » — servi** (STORY-1178 ; ocr #51,
  notification #100) : un fil par pièce, demande ou écriture, mentions prévenues (cloche, e-mail) au membre qui a
  accès, lu ou non lu par lecteur, fil d'écriture interne. Restent du point (2) : routes `/espace-client/…` (1179).

- **← B (01/12, STORY-1154) : `document-service` — ouvrir la route de service du rangement (STORY-1213) à la comptabilité —
  servie** (prospera-ocr-service #50, `dev` `c8501c4`). `prospera-comptabilite-service` rejoint `APPELANTS_DE_SERVICE`
  (liste fermée) ; B pose `JETONS_DE_SERVICE=prospera-comptabilite-service:<jeton ≥ 32 car.>` côté document-service et le
  même jeton dans `DOCUMENT_SERVICE_JETON_DE_SERVICE` côté comptabilité (aucun compose versionné ne portait déjà
  `bilan-service:` pour document-service : `.env.example` documente la variable). `ARRETE_DE_CAISSE` passe le motif
  des étiquettes neutres sans rien changer. Isolation entre appelants prouvée dans les deux sens (unitaire et e2e :
  404 sur la référence de l'autre) ; unitaires 17/17, e2e rangement 24/24, mutation (appelant retiré) rouge. Aucune pile Docker.

- **← C (01/12, STORY-1104, D-1104-14 et 15) : `document-service` — ranger les documents du dossier de financement —
  servie** (STORY-1213, prospera-ocr-service #48, `dev` `95a9466` ; fiche `stories/STORY-1213.md`). Rangement
  interne de service à service hors de `ged` (PDF, JPEG, PNG, DOCX, XLSX ; 20 Mio ; en flux ; rien à moitié rangé),
  référence stable, octets à l'identique, SHA-256, retrait ; aperçu en PDF des DOCX et XLSX (LibreOffice) ; URL signée
  de 300 s et octets de l'aperçu pour bilan (D-1213-14) ; jeton de service seulement, lecture croisée prouvée. C branche
  son adaptateur derrière `EntrepotDeFichiers` sans changer le contrat de bilan ; reprise des octets : D-1213-12. Le
  rendu DOCX/PDF d'un contenu structuré reste à **STORY-1109** (nommé). C prévenue par message.

- **← A (30/11, bloc FE-166 → FE-172), point (2), en partie — servi** (STORY-1174) : le rôle salarié s'appelle
  `CLIENT_MEMBRE` (le nom du plan, pas `CLIENT_SALARIE`) ; l'invitation part par e-mail **ou SMS** (modèle
  `invitation-espace-client`). Restent du point (2) : relances (1177), mentions (1178), routes `/espace-client/…`
  (1179), politique de mot de passe (inchangée : celle de tout membre). Et la part « rôles `CLIENT_DIRIGEANT` / salarié
  limités à leur dossier » de « → B (30/11, bloc FE-166 → FE-172) » : **servie par D** (`auth-service` prêté). A
  prévenu par ce journal.

- **← A (30/11, bloc FE-166 → FE-172), point (1), l'e-mail au membre réinitialisé — servi** (STORY-1172 ;
  prospera-notification-service #96, `dev` `2d5bd6a` ; prospera-auth-service #56, `dev` `fc2d8df`). A n'a pas de
  session sur ce poste : prévenu par ce journal.
- **← C (01/12, STORY-1167) — information reçue** : fiscal #100 fusionnée (`dev` `9ab5245`) : `VALIDATION_CLIENT` est
  publié au dépôt (`fiscal.depot.piece-archivee` v1) ; le consommateur `ged.fiscal` de `document-service` le lit déjà
  (`rattacher()`), inchangé. La ligne → C de D-335-14 (STORY-335, « Ce qui reste ») passe à « servie ».
- **← B (01/12, STORY-917) — information reçue** : `SECOND_FACTEUR_CLE` posée à chaque IdP de la pile de recette
  (prospera-recette #39, `dev` `3dd6b39`) : le point (2) de « → B (2026-12-01, STORY-1171) » est servi ; le point (1)
  (BFF) revient à A, aux Route Handlers Next (D-917-9 → 12).

- **← B (01/12, STORY-1142) : `dossier-service` (prêté à D) — le miroir des paquets** (journal de B, « Demandes ») :
  `syscohada-revise@2.4` et `smt-togo@1.1` dans `paquets-packages.miroir.ts` — **servie** (2026-12-01 ;
  prospera-dossier-service **#64**, `dev` `f73ebaf` ; « ⚠ Communs »). B prévenu par message à la fusion.
- **← C (01/12, STORY-1168) : `dossier-service` (prêté à D) — le miroir des paquets — servie** (prospera-dossier-service
  **#65**, `dev` **`ba10363`** ; annonce prospera-stories #1114) : `zone-franche-togo@1.1`, `packageDans:
  ['bilan-service']`, après `@1.0`, relevé sur bilan `dev` `a64223b` (PR #197 de C). Aucun décompte de bout en bout ne
  change (bilan seul) : aucune spec à réaligner. Rouge de poste : la garde AC-5 « EXACTEMENT les référentiels packagés
  dans bilan » lit le checkout `bilan-service` du poste, détaché sur un SHA antérieur à `a64223b` — à remettre sur
  `origin/dev` pour la voir verte. **→ C** prévenu par message.
- **← B (01/12, STORY-1158) : attribuer `comptabilite:ecritures:exporter` (`auth-service`, prêté à D) — servie**
  (2026-12-02 ; prospera-auth-service **#59**, `dev` `8cb216a`) : au catalogue de tenant, hors du jeton, au seul
  `CAB_ASSOCIE` ; libellé « Exporter le fichier des écritures » ; catalogue 170 codes ; servi par `GET /moi/droits` dans
  `droitsHorsJeton`. Même forme que 1147 (#54). → B : la recopie du manifeste `comptabilite` 0.14.0 au catalogue est faite
  côté `auth-service` à la lettre (code et libellé) ; rien d'autre à recopier. B prévenu par message à la fusion.
- **← B (01/12, STORY-1147) : attribuer `comptabilite:periode:cloturer` (`auth-service`, prêté à D) — servie**
  (2026-12-01 ; prospera-auth-service **#54**, `dev` `3d382dd`) : au catalogue de tenant, hors du jeton, au seul
  `CAB_ASSOCIE` ; servi par `GET /moi/droits` dans `droitsHorsJeton`. B prévenu par message à la fusion.
- **← A (30/11, bloc FE-166 → FE-172), point (1) double authentification** : vrai TOTP, cinq essais puis quinze
  minutes, jeton de défi entre le mot de passe et les jetons — **servie par STORY-1171** (2026-12-01 ; auth **#55**,
  `dev` `bcd9a68`) ; l'e-mail au membre réinitialisé : STORY-1172, **pris par elle** (annoncé le 01/12 ; modèle `second-facteur-reinitialise`, D-1172-9). A n'a pas de session sur ce poste : prévenu par ce
  journal.
- **← C (01/12, fin de STORY-1165 et 1166), `prospera-notification-service`** (journal de C, « Demandes ») :
  - **Les quatre suites e2e rouges (ticket) — servie** (2026-12-01 ; notification **#95**, `dev` `38fe4ea` ; ticket
    fermé). C prévenu par message.
  - **Le manifeste `notification` (`consomme`) — servie** (manifeste 1.1.0, PR de docs des demandes de C). → B : la recopie
    au catalogue.
  - **« Money Vibes en est prévenu » du quota dépassé (D-1166-11) — ✅ SERVIE par STORY-1212 (notification #99, `dev`
    `0dccd0f`, `e6e68c4`) ; PLACÉE le 01/12 par l'utilisateur au lot 8 : STORY-1212,
    à côté de 1177** (plan §4.1, n° 6 bis ; la recommandation ci-dessous devient son « Fini quand »). Évaluation d'origine :
    Pas un ajout court et sûr : (a) notification n'a pas de destinataire de plateforme — la porte interne n'adresse un
    message qu'aux membres de l'organisation du fait, et c'est le producteur qui nomme les destinataires (AD-19) ;
    prévenir Money Vibes, c'est écrire un `Envoi` dans l'organisation de la plateforme à partir du fait d'un cabinet, un
    passage entre organisations que ce service ne fait nulle part ; (b) qui prévenir chez Money Vibes est un choix du PO ;
    (c) le message doit nommer le cabinet (une donnée d'un client au journal des envois de la plateforme) ; (d) un modèle
    système de plus ferme l'inventaire de plusieurs gardes (modèles, porteur de secret, porte interne) et demande sa
    preuve sur pile. Rien n'est perdu d'ici là : la console lit déjà `depasse` (`GET /api/v1/admin/archivage`) et les
    associés du cabinet sont prévenus (1166). **Recommandation** : les membres actifs `TENANT_ADMIN` de l'organisation
    `ORGANISATION_PLATEFORME_ID` (déjà lue par la porte de la plateforme ; aucune liste d'adresses en configuration : un
    départ se gère par l'IdP) ; un modèle système `archives-quota-depasse-plateforme`, cloche et e-mail, qui dit le nom
    et le pays du cabinet (read-model d'identité), le volume et le quota, sans identifiant interne ; clé
    `archives:<eventId>:plateforme` ; dans le consommateur `alertes-archives` de 1166 ; rien à changer dans la GED.
    **Estimation : 2 points** (une demi-journée : domaine, modèle, gardes, mutations, pile `grp-d`). À placer dans un lot
    (ou à côté de 1177, même dépôt).
- **← A (29/11, FE-143) → D : les rappels d'un original sorti et rendu en retard — ✅ servie par STORY-1166 de C**
  (notification #94, `ee1a931` : `ged.original.retour-en-retard`, cloche et e-mail à chaque palier 1, 7, 30). A n'a pas de
  session sur ce poste : prévenu par ce journal ; l'écran peut dire que le rappel part.
- **← A (30/11, bloc console AP-50 → AP-53) → D : `ged.quota.depasse` non consommé — ✅ servie pour le cabinet par
  STORY-1166 de C** (ses associés reçoivent cloche et e-mail) ; « Money Vibes en est prévenu » (AP-51) : à placer par
  l'utilisateur (ci-dessus). Les deux autres points (référentiel publié, droits `…:publier`) restent hors de ce dépôt.

- **← B (01/12, ouverture du lot 8 de B), les demandes de A sur `document-service` (journal de A, 29/11 et 30/11)** :
  - **(1) les deux fuites de FE-151 — servie (fuites)** (2026-12-01 ; prospera-ocr-service **#44**, `dev` `e6ce40a` ;
    annonce #1095, `main` `ab74704` ; fiche `stories/STORY-1100.md`, « Correctif FE-151 (D, 01/12) », D-FE151-1 → 5).
    La boîte d'un autre client ne sort plus par l'étage `CABINET` ; une nature sensible n'est plus apprise, et ce qui
    l'a été avant n'est rendu qu'avec `ged:sensible:consulter`. **← A** (texte d'origine : « → B (29/11, FE-151, …
    STORY-1100) », points 2 et 3) : servie ; A n'a pas de session sur ce poste, prévenu par ce journal seulement.
    B prévenu par message.
  - **(2) `indexation.source` facultatif et `memoireId` (FE-151, écart 1) — servie** (2026-12-01 ; prospera-ocr-service
    **#45**, `23e381f`, `dev` `cc5ad5a` ; annonce #1098 ; `stories/STORY-1100.md`, « Suite D (01/12) »).
  - **(3) `dossierId` ou `fondsNumero` facultatif à `POST /lots` et `GET …/lots?fonds=` (FE-143, avant son code) —
    servie** (2026-12-01 ; #45, `0dcb053`, `cc5ad5a` ; `stories/STORY-1087.md`, « Suite D (01/12) ») : `fondsNumero`
    seul (D-FE143-1). A peut coder FE-143.
  - **(4) empreinte SHA-256 du contenu, HEIC des iPhone, lien pièce ↔ ligne de demande (FE-166 → 172) — servie**
    (le lien pièce ↔ ligne par STORY-1176, 2026-12-01 ; prospera-ocr-service #47, `dev` `613cda0` : `demandeId` et
    `ligneId` au dépôt, `PUT|DELETE /espace-client/pieces/{id}/ligne`, `…/lignes/{l}/piece` du cabinet) ; avant,
    par STORY-1175 (2026-12-01 ; prospera-ocr-service #46, `dev` `6c25e1a`) : l'empreinte SHA-256 du contenu (sur
    toute pièce comptable neuve, doublon jugé par dossier) et le HEIC (accepté, gardé tel quel, sans conversion ni lecture
    automatique, D-1175-7).
  - **(5) compteur « archives scellées » et nom du cabinet (AP-51) — servie côté `document-service`** (2026-12-01 ;
    #45, `14b2e19` ; `stories/STORY-1125.md`, « Suite D (01/12) ») ; la console ne les verra qu'après la recopie du BFF
    (→ B, ouverte).
  (2) → (5) se placent par la session de groupe de D dans son ordre du lot 8 (1175, 1176, 1178 et 1207 sont dans
  `document-service`) ; aucune n'est un chantier commencé.

Lots 1 à 7 : voir `journal-groupe-D-archives.md` (archivé le 2026-12-01, §1.10).

## Demandes à l'utilisateur (gestes réservés)

- **`reseau-service` : poser « Rebase and merge » seul.** Au 2026-11-16, la fusion par squash et par commit de fusion
  est encore permise. La session ne fusionne qu'en `gh pr merge --rebase`.
- ~~Créer les cinq dépôts du distributeur~~ : **faits** ; D y a posé `main` et `dev`. **Poser « Rebase and merge »
  seul** sur chacun (squash et commit de fusion encore permis), comme sur `reseau-service`.

## ⚠ Communs
- **ANNONCÉ (2026-12-22, FE-173 « temps passé ») ; FUSIONNÉ le 24/12 (front #120, `dev` `f0ebade` ; cabinet #18, `dev` `800f1ba`)** —
  `prospera-frontend-expert-comptable`, branche `fe-173` : `src/components/layout/nav-config.ts` (entrée « Temps » après
  « Dossiers clients », section Cabinet ; `badge?: "activiteNonLus" | "temps"`), `src/components/layout/app-sidebar.tsx`
  (`NavBadge` aiguille `temps` vers `PastilleDuTemps`) et son test (mock de la pastille), `src/lib/api/services.ts` (préfixe
  `/cabinet`, `strip:false`, avant `/kyc`), `src/lib/env.ts`, `.env.example`, `vitest.config.ts` (`NEXT_PUBLIC_CABINET_URL`),
  `scripts/gen-api.mjs` (service `cabinet`), `.github/workflows/ci.yml` (variable, secret `VOISIN_CLE_CABINET`, clone du
  voisin), `src/i18n/messages/fr.json` (`nav.temps`, `pages.temps`). Ajouts seulement ; le reste dans `src/features/temps`
  (dossier de D). `prospera-cabinet-service`, branche `MNV-173` : socle de C touché — `package.json` (script
  `openapi:snapshot`), `openapi.json` (cliché neuf, 82 chemins), `src/openapi.spec.ts`, `test/openapi/construire-document.ts`,
  `scripts/openapi-snapshot.mjs` (mécanisme copié de comptabilite-service). → A, C : information ; → C : relire le socle.
- **ANNONCÉ (2026-12-22, FE-176 et FE-177, → A pour FE-167 et FE-168) — les places que D occupera** — D livrera FE-176 et FE-177
  dans deux endroits que A construit. (1) Côté cabinet, un bandeau « Facturation de l'entreprise » **en tête de l'onglet « Avec
  le client »** (FE-167) : offre installée ou non, bouton « Installer » (réservé à l'associé), besoins du client, accès à ses
  ventes ; FE-177 y ajoute un bloc (relances, écritures proposées). (2) Côté téléphone du dirigeant (FE-168), un **4ᵉ onglet
  « Mes ventes »**, après « Mes pièces » et « Messages » : devis, proformas, factures (FE-176), puis « Qui me doit de l'argent »,
  factures qui reviennent, relances (FE-177). Besoin de A, cabinet : un emplacement en tête de l'onglet, qui reçoit le dossier
  ouvert et les droits du rôle. Besoin de A, téléphone : l'onglet déclaré dans la barre d'onglets, la session et l'organisation
  de la PME accessibles aux écrans de l'onglet, et le dossier `src/features/ventes` (ou son équivalent dans l'app de la PME) à D.
  D écrit dans ces deux endroits sans toucher au reste ; menu, layout et barre d'onglets restent à A (D-L8-1). Décision de
  l'utilisateur du 22/12 : A avance FE-167 puis FE-168 juste après FE-160 ; D fait FE-176 et FE-177 à la fusion de FE-168.
  **Demande à A** : dire dans « ⚠ Communs » de son journal le dépôt et le chemin retenus pour l'app de la PME.
- **ANNONCÉ (2026-12-19, FE-172 « récurrentes », avant la fusion de #110)** — `prospera-frontend-expert-comptable`, branche
  `fe-172` : `src/features/atelier/components/atelier-nav.tsx` (onglet « Récurrentes » après « Brouillard »),
  `src/i18n/messages/fr.json` (`atelier.nav.recurrentes`). Ajouts seulement ; le reste dans `src/features/automatisation/
  recurrentes` (dossier de D), la page `src/app/(app)/atelier/recurrentes` et `e2e/gate/recurrentes.spec.ts`. PR rebasée
  sur `origin/dev` juste avant la fusion. → A, C : information.
- **ANNONCÉ (2026-12-17, FE-172, avant la fusion de la maquette)** — `prototypes/exemples/generer-plan-dossier.py` et le bloc
  `#planDossierData` du prototype (plan unique d'Ets Kossi, A) : `162` « Emprunts et dettes auprès des établissements de
  crédit » et `671` « Intérêts des emprunts » (libellés du plan publié syscohada-revise@2.5) passent au plan de départ
  d'Ets Kossi (69 comptes) et sortent de `absentsDeDepart` : ils étaient « ajoutés par un geste » de FE-172, que le
  serveur ne sert pas (un compte propre est une subdivision d'une racine publiée). Aucun autre écran ne les employait.
- **ANNONCÉ (2026-12-17, FE-171, avant la fusion)** — `prospera-frontend-expert-comptable`, branche `fe-171` :
  `src/features/atelier/components/atelier-nav.tsx` (onglet « Brouillard » après « Factures »), `src/i18n/messages/fr.json`
  (`atelier.nav.brouillard`). Ajouts seulement ; le reste dans `src/features/automatisation` (dossier de D) et la page
  `src/app/(app)/atelier/brouillard`. PR rebasée sur `origin/dev` juste avant la fusion. → A, C : information.
- **ANNONCÉ (2026-12-17, FE-171, PR de docs `docs-fe171`)** — prototype, onglet « Brouillard » (`data-bro-root`) aligné
  sur STORY-1205 (D-171-1 → 8) : plus de lot « Sans pièce », de bascule de comptabilité ni de piste en bas d'écran ;
  « sans effet » et panne en route au bilan. Les blocs voisins (FE-191 `data-d9="bro"`) ne changent pas, sauf qu'ils se
  cachent quand le module n'est pas ouvert.

> Lot 7, D-L7-2 : un fichier commun de `prospera-fiscal-service` (`app.module.ts`, manifeste `declarations`, contrat
> OpenAPI, `package.json`, migrations, `read-models/`, copies du paquet, et tout fichier d'un dossier de C) ne change
> que dans une PR qui le dit, rebasée sur `origin/dev` juste avant la fusion, et annoncée ici **avant** la fusion.
> Une seule migration en vol sur le service.
- **ANNONCÉ (2026-12-17, STORY-1282, poste 2, avant le code)** — `prospera-ia-service` : aucun fichier commun touché
  hors `src/modules/automatisations/` (le module `automatisations.module.ts` enregistre le planificateur) ; BullMQ déjà
  dépendance (aucun `package.json` modifié) ; la file `automatisations-regles` et son job scheduler à clé fixe `balayage`
  (identifiant sans `:`, §1.9) ; l'acteur du service s'écrit `{ userId: 'systeme', nom: "l'équipe Prospera" }`. La PR de
  code est empilée sur ia #16 (base `MNV-1281`).
- **ANNONCÉ (2026-12-16, STORY-1280, avant le code)** — `prospera-comptabilite-service` (passation limitée de B pour
  1279 et 1280), branche `MNV-1280` empilée sur `MNV-1279` : **`src/lettrage/lettrage.service.ts` (fichier de B)** —
  `DemandeDeLettrage.reprise` (interne, jamais lue du corps HTTP : la proposition de 1280 reprise, origine `REGLE` ou
  `MODELE`), `choixDuLettrage` en tire l'origine (figée à `REGLE` jusqu'ici), lecture publique `lignesOuvertes` (la
  lecture en instantané de `proposer`) ; routes de 969 inchangées (D-1280-5) ; **`src/lettrage/lettrage.module.ts`
  (fichier de B)** : `exports: [LettrageService]` (complément du 16/12). `src/module.manifest.ts` et sa garde
  (**0.26.0**), `src/instance/effacement/plan-d-effacement.ts` (`lettrages_proposes`), `openapi.json` (cliché). Source
  `manifestes/comptabilite.manifest.ts` 0.26.0 (cette PR) ; recopie au catalogue → B. Aucune migration, dépendance ni
  Dockerfile. `prospera-ia-service` (prêt de B) : `src/modules/ia/capacites/index.ts` (une ligne). Fiche
  `stories/STORY-1280.md`.
- **ANNONCÉ (2026-12-16, FE-170, avant la fusion)** — `prospera-frontend-expert-comptable`, branche `fe-170` :
  `src/components/layout/nav-config.ts` (entrée « Règles d’affectation » sous « Choix mémorisés »),
  `src/features/dossiers/components/dossier-detail-view.tsx` (onglet `regles`), `src/features/plan-comptable/
  components/profil-onglets.tsx` (onglet du profil), `src/i18n/messages/fr.json` (`nav.reglesDAffectation`,
  `pages.reglesDAffectation`), `src/features/memoire/lib/memoire-presentation.ts` (greffe FE-149/150 :
  `marqueDeRegle`, lue en tête de `marqueDuCompte`). Ajouts seulement. A (f3) et C (17) : message impossible le
  16/12 (sessions hors d'atteinte après la relance) — cette annonce en tient lieu ; PR rebasée sur `origin/dev`
  juste avant la fusion.
- **ANNONCÉ (2026-12-16, FE-170, PR de docs #1511)** — prototype, plan unique d'Ets Kossi
  (`prototypes/exemples/generer-plan-dossier.py`, `#planDossierData`) : les libellés de 6041, 6052, 6053 et 6055 sont
  repris du plan publié `syscohada-revise@2.5` (ils étaient inventés). Numéros inchangés ; tous les écrans qui lisent
  `window.planDossier` les affichent ; les 34 vérificateurs de la page rendent `[]`. A et C : information.
- **FUSIONNÉ (2026-12-17 : comptabilité #63 `9404242`, ia-service #8 `d2d2021`), conforme à l'annonce ; ANNONCÉ (2026-12-16, STORY-1279, avant le code)** — `prospera-comptabilite-service` (passation limitée de B ;
  dossier neuf de D `src/propositions/`), branche `MNV-1279` : `src/app.module.ts` (`PropositionsModule`),
  `src/module.manifest.ts` et sa garde (**0.25.0** après 0.24.0 de 1206), `src/config/configuration.ts` et
  `src/config/env.validation.ts` (`IA_SERVICE_URL`, `IA_DELAI_MS`, facultatives), `src/instance/effacement/
  plan-d-effacement.ts` (`propositions_au_brouillard`), `src/ecritures/action-en-masse.ts` (`ContexteDuGeste` : la
  proposition citée à la piste du geste unitaire), `openapi.json` (cliché), `contrat/ia/` (copie neuve). Source du
  manifeste `manifestes/comptabilite.manifest.ts` 0.25.0 (cette PR) ; recopie au catalogue → B. Aucune migration,
  dépendance ni Dockerfile. `prospera-ia-service` (prêt de B) : `src/modules/ia/capacites/index.ts` (une ligne). Fiche
  `stories/STORY-1279.md`.
- **FUSIONNÉ (2026-12-09 : cabinet #13 `442cfa8`), conforme à l'annonce ; ANNONCÉ (2026-12-09, STORY-1184 partie 2, avant la fusion)** — `prospera-cabinet-service` (C titulaire du socle ;
  dossier `src/modules/prospects/` de D), branche `MNV-1184-p2` : `src/vendor/manifestes/missions.manifest.ts` et
  `ORIGINE.json` (copie de **0.7.0**), `README.md` (la proposition), `test/prospects.e2e-spec.ts` (outbox au socle de
  test). Manifeste `missions` 0.7.0 de `prospera-stories` (fichier de C : une lecture de plus, aucun droit) dans cette
  annonce ⇒ C prévenu ; recopie au catalogue → B après la fusion. `ProspectsModule` importe `MissionsModule` et appelle
  `MissionsService` exporté : **rien dans `src/modules/missions/`**. Aucune dépendance, Dockerfile, migration. Fiche
  `stories/STORY-1184.md`.
- **FUSIONNÉ (2026-12-09 : comptabilité #60 `ec80295`), conforme à l'annonce ; ANNONCÉ (2026-12-09, STORY-1206, avant le code)** — `prospera-comptabilite-service` (fichiers de B, D-L8-1 ; le
  dossier `src/automatisation` est à D), branche `MNV-1206` : `src/module.manifest.ts` et `src/module.manifest.spec.ts`
  (**0.24.0** : deux lectures `GET /api/v1/dossiers/{dossierId}/ecritures-recurrentes[/{modeleId}]` ; aucun droit,
  aucun fait), `src/instance/effacement/plan-d-effacement.ts` (deux collections neuves effacées avec l'organisation),
  `openapi.json` (cliché régénéré, additif). Ni `app.module.ts`, ni migration, dépendance ou Dockerfile ; rien dans
  `src/ecritures` (la saisie de B est appelée par son service). Recopie du manifeste au catalogue → B après la fusion.
  Fiche `stories/STORY-1206.md`.
- **ANNONCÉ (2026-12-08, STORY-1184 partie 1, avant le code)** — `prospera-cabinet-service` (C titulaire du socle ; dossier
  `src/modules/prospects/` de D), branche `MNV-1184` : `src/app.module.ts` (`ProspectsModule`),
  `src/socle/etat-des-modules/modules-heberges.ts` (`DOSSIERS_SOUS_GARDE` : `prospects: 'missions'`),
  `src/socle/invariants.spec.ts` (son contrôleur), `src/vendor/manifestes/missions.manifest.ts` et `ORIGINE.json` (copie
  de 0.6.0), `src/config/configuration.ts` et `src/config/env.validation.ts` (`DOSSIER_SERVICE_URL`, `DOSSIER_DELAI_MS`),
  `README.md` (les prospects). Manifeste `missions` **0.6.0** de `prospera-stories` (fichier de C : deux droits
  `missions:prospect:gerer|superviser`, deux lectures) dans cette annonce ⇒ C prévenu ; recopie au catalogue → B.
  `auth-service` (prêté) : `droits-hors-jeton.ts`, `table-d-acces-cabinet.ts` et leurs gardes, en PR à part. Rien dans
  `missions/` ni `honoraires/` (C y code la suite de 1089 en parallèle : rebase avant la fusion) ; collection neuve
  `prospects_fiches` ; aucune dépendance, aucun Dockerfile, aucune migration. Fiche `stories/STORY-1184.md`.
  **FUSIONNÉ (2026-12-09, prospera-cabinet-service#12, `dev` `c11a004`)**, conforme à l'annonce ; rebasée sur `a66b7a9`
  (suite de 1089 de C) ; `.env.example` en plus (les deux variables).

- **FUSIONNÉ (2026-12-08 : comptabilité #59 `6eb2eb3`), conforme à l'annonce ; ANNONCÉ (2026-12-08, STORY-1205, avant le code)** — `prospera-comptabilite-service` (fichier de B, D-L8-1 ; le
  dossier `src/automatisation` est à D) : `openapi.json` seul (cliché régénéré, additif : les trois routes des actions
  en masse). Ni `app.module.ts`, ni manifeste (0.23.0 inchangé), ni plan d'effacement (aucune collection), ni migration,
  dépendance ou Dockerfile. Les deux retouches de `src/ecritures` sont faites par B (demande « ag »). Fiche
  `stories/STORY-1205.md`.
- **FUSIONNÉ (2026-12-08 : cabinet-service #8 `685ec41`), conforme à l'annonce ; ANNONCÉ (2026-12-08, STORY-1183, avant le code)** — `prospera-cabinet-service` (C titulaire du socle ; dossier
  `src/modules/rentabilite/` de D), branche `MNV-1183` : `src/app.module.ts` (`RentabiliteModule`),
  `src/socle/etat-des-modules/modules-heberges.ts` (`DOSSIERS_SOUS_GARDE` : `rentabilite: 'missions'`),
  `src/socle/invariants.spec.ts` (son contrôleur), `src/vendor/manifestes/missions.manifest.ts` et `ORIGINE.json`
  (copie de 0.5.0), `README.md` (la rentabilité). Manifeste `missions` **0.5.0** de `prospera-stories` (fichier de C :
  une lecture, droits inchangés) dans cette annonce ⇒ C prévenu ; recopie au catalogue → B. Rien dans `honoraires/` ni
  `missions/` (lus par leurs services exportés) ; aucune dépendance, aucun Dockerfile, aucune migration, aucune
  collection neuve.
- **FUSIONNÉ (2026-12-08 : comptabilité #56 `7112f0a`), conforme à l'annonce ; ANNONCÉ (2026-12-08, STORY-1204, avant le code)** — `prospera-comptabilite-service` (fichier de B, D-L8-1 ; les
  dossiers `src/automatisation` et `src/import-ecritures` sont à D) : `openapi.json` seul (cliché régénéré, additif :
  la route de l'essai, `dernierEssai`, `comptesAbsents[].regles`). Ni `app.module.ts`, ni manifeste (0.23.0 inchangé),
  ni plan d'effacement, ni migration, dépendance ou Dockerfile. Fiche `stories/STORY-1204.md`.
- **FUSIONNÉ (2026-12-08 : comptabilité #55 `1750ad6`), conforme à l'annonce ; ANNONCÉ (2026-12-08, STORY-1203, avant le code)** — `prospera-comptabilite-service` (fichiers de B, D-L8-1 ; le
  dossier `src/automatisation` est à D) : `src/app.module.ts` (un module, `AutomatisationModule`), `src/module.manifest.ts`
  et sa garde `module.manifest.spec.ts` (deux droits, quatre routes de lecture, **0.23.0** après 0.22.0 de 1145),
  `src/instance/effacement/plan-d-effacement.ts` (trois collections effacées avec l'organisation), `openapi.json`
  (cliché régénéré). Aucune migration, dépendance ni Dockerfile. Source du manifeste `manifestes/comptabilite.manifest.ts`
  0.23.0 (cette PR). `auth-service` (prêté) : `droits-hors-jeton.ts`, `table-d-acces-cabinet.ts` et leurs gardes, en PR
  à part. Fiche `stories/STORY-1203.md`.
- **FUSIONNÉ (2026-12-08 : cabinet-service #6 `a95f129`), conforme à l'annonce ; ANNONCÉ (2026-12-08, STORY-1182, avant le code)** — `prospera-cabinet-service` (C titulaire du socle ; sous-dossier
  `src/modules/temps/facturation/` de D), branche `MNV-1182` : `src/app.module.ts` (`FacturationDuTempsModule`),
  `src/socle/invariants.spec.ts` (ses contrôleurs), `src/vendor/manifestes/missions.manifest.ts` et `ORIGINE.json`
  (copie de 0.4.0), `README.md` (la facture au temps, pour 1183). Manifeste `missions` **0.4.0** de `prospera-stories`
  (fichier de C : deux lectures, droits inchangés) dans cette annonce ⇒ C prévenu ; recopie au catalogue → B. Rien dans
  `honoraires/` ni `missions/` ; aucune dépendance, aucun Dockerfile, aucune migration (trois collections neuves
  `temps_taux`, `temps_missions_facturables`, `temps_factures`, champ `factureLot` sur `temps_lignes`).
- **FUSIONNÉ (2026-12-08 : ventes #23 `41351fa`), conforme à l'annonce ; ANNONCÉ (2026-12-08, STORY-1189, avant le code)** — `prospera-ventes-service` (D titulaire) : contrat
  `contrat/schemas/facturation.facture.emise.json` et `facturation.avoir.emis.json` (ajouts facultatifs : `dossierId`,
  `client`, `lignes[]`, `tva[]`, `nature`) ; `facturation_pme` + `natureDesVentes` (champ Mongoose, aucune migration) ;
  lecteur `commande/credit/faits-lus.ts`. Aucun manifeste (facturation reste 1.3.0), aucune dépendance, aucun
  Dockerfile, aucun droit. Fiche `stories/STORY-1189.md`.
- **FUSIONNÉ (2026-12-08 : cabinet-service #5 `b55f5ed`), conforme à l'annonce ; ANNONCÉ (2026-12-08, STORY-1181, avant le code)** — `prospera-cabinet-service` (C titulaire du socle ; dossier
  `src/modules/temps/` de D, D-L8-2), branche `MNV-1181` : `src/app.module.ts` (`TempsModule`),
  `src/socle/etat-des-modules/modules-heberges.ts` (`DOSSIERS_SOUS_GARDE` + `temps: 'missions'`, D-1181-1),
  `src/socle/invariants.spec.ts` (contrôleurs de `TempsModule`), `src/vendor/manifestes/missions.manifest.ts` et
  `ORIGINE.json` (copie de 0.3.0), `README.md` (le temps, pour 1182 et 1183). Manifeste `missions` **0.3.0** de
  `prospera-stories` (fichier de C : deux droits, quatre lectures) dans cette annonce ⇒ C prévenu ; recopie au
  catalogue → B. Aucune dépendance, aucun Dockerfile, aucune migration (quatre collections neuves `temps_*`).
- **FUSIONNÉ (2026-12-07 : notification #105 `f983527`), conforme à l'annonce ; ANNONCÉ (2026-12-07, demande de C — STORY-1211, plan §6, avant la fusion)** — `prospera-notification-service`
  (D titulaire), branche `MNV-1211-notification` : `src/app.module.ts` (`ParrainageModule`), `src/config/configuration.ts`,
  `src/config/env.validation.ts` et `.env.example` (`KAFKA_PARRAINAGE_GROUP_ID`, groupe `notification-parrainage`),
  `src/domain/envoi/appelants-de-service.ts` (porte interne), catalogue et inventaire des modèles système (trois
  modèles), gardes d'inventaire (12 consommateurs, 60 modèles). Aucune collection, aucune migration, aucune
  dépendance, aucun Dockerfile. Manifeste `notification` **1.4.0** (`consomme` + `paiement.abonnement.prolonge@1`)
  dans la PR de docs de la fusion ⇒ recopie au catalogue → B.
- **FUSIONNÉ (2026-12-07 : ventes #22 `0432d8c`, notification #104 `6a3be8b`), conforme à l'annonce ; ANNONCÉ (2026-12-02, STORY-1188, avant le code)** — `prospera-ventes-service` (D titulaire) : `src/config/configuration.ts`
  et `src/config/env.validation.ts` (`FACTURATION_RELANCES_INTERVALLE_MS`, `FACTURATION_FACTURES_LIENS_BASE_URL`,
  `FACTURATION_FACTURES_LIENS_SECRET`), `src/modules/facturation/facturation.module.ts` (contrôleurs et services des
  relances, des paiements et de la page de la facture). **Ajouté à la fusion** : `src/socle/acces/route-publique.decorator.ts` (la page de la
  facture parmi les routes publiques nommées, AD-33 ; l'invariant rougissait au contrôle final). Collections neuves `facturation_paiements_pme`,
  `facturation_relances_pme`, `facturation_relances_pme_reglages`, `facturation_clients_sans_relance_pme` ; index unique
  partiel `lienEmpreinte` sur `facturation_factures_pme` (index Mongoose, aucune migration). `prospera-notification-service`
  (D titulaire) : `src/domain/envoi/appelants-de-service.ts` et `porteur-de-secret.ts`, catalogue et inventaire des
  modèles système (deux modèles). Aucun manifeste, aucune dépendance, aucun Dockerfile. Fiche `stories/STORY-1188.md`.
- **FUSIONNÉ (2026-12-02 : auth #66 `5173e39`) ; ANNONCÉ dans la PR (demande de C, STORY-1208)** — `auth-service`
  (prêté par B) : `src/common/rbac/permission.enum.ts`, **copie à l'octet** du catalogue de la plateforme (quatre
  copies, K4) : `parrainage:gerer` en plus (18 codes). Recopie dans kyc, catalogue, admin-panel → B (« Demandes »).
  Aussi `system-roles.ts` (rôle `PLATFORM_SALES`, seed) et la borne du jeton (43/44).

- **FUSIONNÉ (2026-12-02 : ventes #21 `99beb36`), conforme à l'annonce ; ANNONCÉ (2026-12-02, STORY-1187, avant le code)** — `prospera-ventes-service` (D titulaire) : `src/config/configuration.ts`
  et `src/config/env.validation.ts` (`FACTURATION_RECURRENTES_INTERVALLE_MS`, le balayage du planificateur),
  `src/modules/facturation/facturation.module.ts` (contrôleurs et services des factures récurrentes). Collections neuves
  `facturation_modeles_recurrents_pme`, `facturation_echeances_recurrentes_pme` (index unique `(organisationId, modeleId,
  echeance)`), `facturation_brouillons_pme` ; index unique partiel `brouillonId` sur `facturation_factures_pme` (index
  Mongoose, aucune migration). Aucun manifeste, aucune dépendance, aucun Dockerfile. Fiche `stories/STORY-1187.md`.
- **FUSIONNÉ (2026-12-02 : dossier #68 `b9156e3`), conforme à l'annonce ; ANNONCÉ (2026-12-02, demande 3 de C — STORY-1089, avant la fusion)** — `dossier-service` (prêté par B à D ;
  worktree `_wt-d-dossier`, branche `MNV-1089-dossier`) : un **consommateur Kafka neuf** de `missions.mission.signee@1`
  (module `src/modules/mandats/`, groupe **`dossier-missions`**, variable facultative `KAFKA_MISSIONS_GROUP_ID`).
  Fichiers communs : `src/app.module.ts` (`MandatsModule`), `src/config/configuration.ts` et `env.validation.ts` (le
  groupe), l'énumération `TypeEvenementDossier` (`MISSION_SIGNEE`) et `libelles-evenement.ts`, le plan d'effacement
  (`missions_signees_recues`, par `orgId`), les invariants des consommateurs (6 → 7) et des libellés (14 → 15),
  `test/journal.e2e-spec.ts` (quinze types). Collection neuve `missions_signees_recues` (index unique `missionId`,
  Mongoose, aucune migration). Aucune dépendance, aucun Dockerfile ; §1.5 : `compose up` sain dans la preuve.
  `dossier-service` n'a pas de manifeste de module (ni dans le dépôt ni au catalogue) : **aucune recopie → B**.
- **FUSIONNÉ (2026-12-02 : ventes #19 `bfec2c2`, notification #103 `9aa4b43`, auth #65 `ac39c83`), conforme à l'annonce (de plus : `src/config/env.validation.ts`) ; ANNONCÉ (2026-12-02, STORY-1186, avant le code)** — `prospera-ventes-service` (D titulaire) : `src/config/configuration.ts`
  et `.env.example` (`FACTURATION_DEVIS_LIENS_BASE_URL`, `NOTIFICATION_SERVICE_URL`, `NOTIFICATION_JETON_DE_SERVICE`,
  `NOTIFICATION_DELAI_MS`), l'invariant `src/acces.invariant.spec.ts` et `src/socle/acces/route-publique.decorator.ts`
  (la liste exacte des routes publiques admises : le lien de facture de 1065 et les quatre routes du lien de devis,
  D-1186-10). Collection neuve `facturation_devis_pme`, index unique partiel `devisId` sur `facturation_factures_pme`
  (index Mongoose, aucune migration). Aucun manifeste, aucune dépendance, aucun Dockerfile.
  `prospera-notification-service` (D titulaire) : `appelants-de-service.ts` (appelant `ventes-service`),
  `porteur-de-secret.ts`, le catalogue des modèles système (`facturation-devis-lien`, `facturation-devis-code`, SMS) ;
  manifeste inchangé. `auth-service` (prêté) : la table des rôles du cabinet (`CLIENT_DIRIGEANT` ←
  `facturation:proforma:gerer`) et ses gardes. Fiche `stories/STORY-1186.md`.
- **FUSIONNÉ (2026-12-02 : ventes #18 `62e77ef`, auth #61 `61a3437`), conforme à l'annonce (de plus : `DOSSIER_SERVICE_URL`, `refus.nonTraitable`, `facturation:parametres:modifier` à l'associé) ; ANNONCÉ (2026-12-02, STORY-1185, avant le code)** — `prospera-ventes-service` (D titulaire) : le manifeste
  `facturation` **1.3.0** (source `manifestes/facturation.manifest.ts`, cette PR ; copie à l'octet et empreinte dans
  `src/socle/manifestes/sources-des-manifestes.ts`) — `depends: []`, `catalogue`, `pdv`, `paiement` en `enrichiPar`,
  critères C13 réécrits ; la stratégie JWT et la configuration (audience `espace-client` acceptée, client borné) ; les
  invariants `acces.invariant.spec.ts` et `pile-du-moteur.invariant.spec.ts` ; la copie `verification-installation.schema.json`
  du catalogue (`ORIGINE.json`). Collections neuves `facturation_pme`, `facturation_factures_pme`,
  `facturation_dossiers_clients` (index Mongoose, aucune migration). Aucune dépendance, aucun Dockerfile. `auth-service`
  (prêté) : `table-d-acces-cabinet.ts`, `tenant-system-roles.ts` et leurs gardes. **→ B** : recopie du manifeste 1.3.0
  au catalogue. Fiche `stories/STORY-1185.md`.
- **FUSIONNÉ (2026-12-02 : comptabilité #40 `f3db4eb`, auth #60 `f47e33d`), conforme à l'annonce (manifeste en 0.18.0, après 1151) ; ANNONCÉ (2026-12-02, STORY-1173, avant le code)** — `prospera-comptabilite-service` (fichiers de B, D-L8-1 ; le
  dossier `src/import-ecritures` est à D) : `src/app.module.ts` (un module, `ImportEcrituresModule`),
  `src/module.manifest.ts` et sa garde `module.manifest.spec.ts` (droit `comptabilite:ecritures:importer`, quatre routes
  de lecture, la mineure qui suit celle de 1150 de B), `src/instance/effacement/plan-d-effacement.ts` (collection
  `imports_d_ecritures` effacée avec l'organisation). Aucune migration, dépendance ni Dockerfile. Rebasée après 1150.
  `auth-service` (prêté) : `droits-hors-jeton.ts`, `table-d-acces-cabinet.ts` et leurs gardes. Fiche `stories/STORY-1173.md`.

- **FUSIONNÉ (2026-12-02 : prospera-recette #40 `88f3794`), conforme à l'annonce (`TRUSTED_PROXIES` en CIDR, D-1180-6) ; ANNONCÉ (2026-12-02, STORY-1180, avant le code)** — `prospera-recette` (fichiers de B, D-L8-1 ; le parcours
  `espace-client` est à D) : `docker-compose.recette.yml` (réglages seulement : `ACCES_CLIENT_JETON_NOTIFICATION` sur
  `auth-service` et `AUTH_JETON_ACCES_CLIENT` + `AUTH_BASE_URL` sur `notification-service`, le secret interpolé et tiré
  par le paquet dans `.recette/` ; `TRUSTED_PROXIES` sur `dossier-service`, `document-service`, `notification-service`,
  D-1179-12), `src/compose.ts` (le secret avec les autres clés de la pile), `src/profil-de-recette.spec.ts` (la garde),
  `README.md`. Aucun service, contrat ni manifeste. Fiche `stories/STORY-1180.md` (D-1180-1 → 7).

- **FUSIONNÉ (2026-12-02 : admin-panel #49 `6025df8`, notification #101 `f02de57`), conforme à l'annonce ; ANNONCÉ (2026-12-01, STORY-1179, avant le code)** — BFF `admin-panel` (dossier de D `src/espace-client/`, D-L8-1) :
  `app.module.ts` (module neuf `EspaceClientModule`), `main.ts` (le document OpenAPI dédié de l'espace client, servi à
  `/api/docs/espace-client` ; celui de la console ne change pas) ; configuration lue dans le dossier de D
  (`NOTIFICATION_SERVICE_URL`, `ESPACE_CLIENT_*`), `configuration.ts` et `env.validation.ts` inchangés ; ni dépendance
  neuve, ni Dockerfile. `prospera-notification-service` (titulaire D) : contrat OpenAPI de la cloche (ouverte au
  client), stratégie et garde d'authentification (audience `espace-client`, `@OuvertAuClient`), invariant des routes
  ouvertes au client. Aucune migration, aucun fait ; manifeste `notification` inchangé (1.3.0). Fiche `stories/STORY-1179.md`.

- **FUSIONNÉ (2026-12-01 : ocr #51 `16af99a`, notification #100 `78f9bef`), conforme à l'annonce ; ANNONCÉ (2026-12-01, STORY-1178, avant le code)** — `document-service` (titulaire D, D-L8-1) : `app.module.ts`
  (module neuf `EchangesModule`), `contrat/schemas/` (un schéma neuf `document.commentaire.mentionne`) et
  `contrat/ORIGINE-DES-SCHEMAS.json`, configuration (`COMPTABILITE_SERVICE_URL`, `COMPTABILITE_SERVICE_DELAI_MS`), le
  recensement de la portée (huit routes neuves) et l'invariant de l'espace client (quatre routes ouvertes au client).
  `prospera-notification-service` (titulaire D) : `app.module.ts` (module `commentaires`), configuration
  (`KAFKA_COMMENTAIRES_GROUP_ID`), l'inventaire des consommateurs et des modèles système (+ `commentaire-mention`) et
  leurs gardes. Manifeste `notification` 1.3.0 (`prospera-stories`). Aucune migration, aucune dépendance, aucun
  Dockerfile. Fiche `stories/STORY-1178.md`.

- **FUSIONNÉ (2026-12-01 : notification #99 `0dccd0f`, `e6e68c4`), conforme à l'annonce ; ANNONCÉ (2026-12-01, STORY-1212, avant le code)** — `prospera-notification-service` (titulaire D, D-L8-1) :
  `src/modules/read-models/` (`org_profils` gagne un champ facultatif `nom`, projeté du `name` d'`identity.org.*` ;
  aucune migration), l'inventaire des modèles système (49 → 50 : `archives-quota-depasse-plateforme`) et les gardes qui
  le ferment (porteur de secret, porte interne), une garde neuve du passage entre organisations (D-1212-4). Aucun fait,
  aucune route, aucune dépendance, aucun Dockerfile ; manifeste `notification` inchangé (D-1212-7). Fiche
  `stories/STORY-1212.md`.

- **FUSIONNÉ (2026-12-01 : ocr #49 `844450c`, notification #98 `6ed0c01`, auth #58 `776b295`), conforme à l'annonce ; ANNONCÉ (2026-12-01, STORY-1177, avant le code)** — `document-service` (titulaire D, D-L8-1) : `app.module.ts`
  (aucun module neuf attendu : le planificateur et la règle vivent dans `DemandesDePiecesModule`, qui importe l'outbox
  et la file), `contrat/schemas/` (deux schémas neufs) et `contrat/ORIGINE-DES-SCHEMAS.json`, configuration
  (`DEMANDES_RELANCES_SECONDES`), le recensement de la portée (trois routes neuves). `prospera-notification-service`
  (titulaire D) : `app.module.ts` (module `demandes-de-pieces`), configuration et `.env.example` (`AUTH_BASE_URL`,
  `AUTH_JETON_ACCES_CLIENT`, `AUTH_DELAI_MS`, `KAFKA_DEMANDES_DE_PIECES_GROUP_ID`), gardes d'inventaire (consommateurs,
  modèles système, porteur de secret, aucun secret sur le bus). `auth-service` (prêté, « Passations ») : configuration
  (`ACCES_CLIENT_JETON_NOTIFICATION`), module `acces-client`. `prospera-stories` : manifeste `notification` 1.2.0
  (`consomme` + les deux faits) → B : recopie au catalogue. Aucune dépendance npm, aucun Dockerfile, aucune migration.

- **FUSIONNÉ (2026-12-01, prospera-ocr-service#48, `dev` `95a9466`), conforme à l'annonce (LibreOffice : +575 Mo, non +350) ; ANNONCÉ (2026-12-01, STORY-1213, avant le code)** — `document-service` (titulaire D, D-L8-1) : **`app.module.ts`**
  (module neuf `RangementModule`, hors de `ged`), **`Dockerfile`** (étage `runtime` : LibreOffice sans interface,
  `libreoffice-writer-nogui`, `libreoffice-calc-nogui`, polices Liberation et DejaVu, environ +350 Mo, D-1213-10), la
  garde `src/modules/piece-extraction/piece-conservation.spec.ts` (**seconde exception nommée** à « aucun
  `removeObject` » : l'adaptateur du rangement, sur son seul bucket, D-1213-9), le recensement de la portée
  (`test/dossier-portee-collaborateur.e2e-spec.ts`, cinq routes de service classées) ; **collection neuve**
  `fichiers_ranges`, **bucket neuf** `rangement-fichiers` ; **variables neuves** `JETONS_DE_SERVICE`
  (`bilan-service:<jeton>`), `RANGEMENT_BUCKET`, `RANGEMENT_CONVERSION`, `RANGEMENT_URL_DUREE_SECONDES`. Aucune
  dépendance npm, aucun manifeste (D-1213-1), aucune migration.

- **FUSIONNÉ (2026-12-01, prospera-ocr-service#47, `dev` `613cda0`), conforme à l'annonce ; ANNONCÉ (2026-12-01,
  STORY-1176, avant le code)** — `document-service` (titulaire D, D-L8-1) :
  **`app.module.ts`** (module neuf `DemandesDePiecesModule`), **`modules/read-models/portee-collaborateur.util.ts`**
  (fonction neuve `filtrePortefeuille`, `filtrePorteeDossier` inchangée) et `read-models/dossier.gate.ts` (lecture
  neuve `dossiersDuPortefeuille`), `piece-extraction.repository.ts` (deux lectures neuves, aucune écriture ni
  suppression), `EspaceClientModule` (trois routes du client, deux champs facultatifs au dépôt) ; **collection neuve**
  `demandes_de_pieces` (index, dont l'unique partiel sur `piecesRattachees` ; aucune migration de données) ; le
  recensement de la portée (`test/dossier-portee-collaborateur.e2e-spec.ts`) et l'invariant des routes ouvertes au
  client ; aucun manifeste, aucun `package.json`, Dockerfile ni variable.

- **FUSIONNÉ (2026-12-01, prospera-ocr-service#46, `dev` `6c25e1a`), conforme à l'annonce, sauf : aucun retrait de
  ligne (garde de conservation) ; `test/dossier-portee-collaborateur.e2e-spec.ts` (recensement) ; ANNONCÉ (2026-12-01,
  STORY-1175, avant le code)** — `document-service` (titulaire D, D-L8-1) :
  **`app.module.ts`** (module neuf `EspaceClientModule`), `modules/auth/strategies/jwt.strategy.ts` et
  `types/jwt-payload.interface.ts` (audience `espace-client`, client reconnu), `common/guards/jwt-auth.guard.ts` (le
  client hors des routes ouvertes), `common/decorators/current-user.decorator.ts`, `common/erreurs/codes-refus-garde.ts`,
  **`modules/read-models/portee-collaborateur.util.ts`** (portée du client, en tête), le schéma `piece_extractions`
  (champs `empreinteSha256`, `origine`, `format`, `taille` ; **index neuf** partiel `(orgId, dossierId,
  empreinteSha256)`, aucune migration de données), le dépôt du cabinet (empreinte calculée, aucun refus neuf), la vue
  de `GET /dossiers/{d}/pieces` (champs ajoutés) ; aucun manifeste, aucun `package.json`, Dockerfile ni variable.

- **FUSIONNÉ (2026-12-01, prospera-auth-service#57, `dev` `3e80e3b` ; prospera-dossier-service#66, `dev` `bd23670`),
  conforme à l'annonce ; bases à jour (`fc2d8df`, `ba10363` : aucun rebase), arbres de `dev` identiques aux arbres
  éprouvés ; ANNONCÉ (2026-12-01, STORY-1174, avant le code)** — dépôts **prêtés par B** (D-L8-1 ; dit aussi dans « Passations »).
  `auth-service` (branche `MNV-1174`) : **`app.module.ts`** (module neuf `acces-client`), `auth.service.ts` (émission
  du jeton : audience et claim du client), `token.service.ts`, `strategies/jwt.strategy.ts` (audience `espace-client`
  acceptée), `rbac/tenant-system-roles.ts` (deux rôles du socle), `regle-du-cabinet.ts` (1172), l'attribution et la
  surcharge des rôles métier, `invitations-au-reel.service.ts`, `user-management.service.ts`, la file de notification
  (`mail.constants.ts`, `messages-de-compte.ts`, `notification.client.ts` : le canal) ; **collection neuve**
  `acces_client` (index, aucune migration de données) ; aucun `package.json`, Dockerfile ni variable d'environnement.
  `dossier-service` (branche `MNV-1174`) : `auth/strategies/jwt.strategy.ts`, `current-user.decorator.ts`,
  `dossiers/portee.util.ts`, `dossiers.controller.ts` (deux routes marquées), le module `acces` (garde, décorateur) ;
  aucun module neuf, aucune migration, aucun manifeste. `prospera-notification-service` (titulaire D) : le socle des
  modèles (un modèle système de plus) ; aucun manifeste.

- **FUSIONNÉ (2026-12-01, prospera-dossier-service#64, `dev` `f73ebaf`), conforme à l'annonce ; base à jour (`45e5d6f`),
  arbre de `dev` identique à l'arbre éprouvé ; ANNONCÉ (2026-12-01, demande de B STORY-1142 sur `dossier-service`,
  prêté à D), avant la fusion** — une **copie de
  référentiel** (D-L8-1) : `src/modules/pays/paquets-packages.miroir.ts` reçoit `syscohada-revise@2.4` (après `@2.3`) et
  `smt-togo@1.1` (après `@1.0`), zone `OHADA`, pays de leur `meta`, `packageDans: ['balance-service', 'bilan-service']`
  — relevé sur les artefacts de bilan `e9d89db` et balance `d4c4620` (`origin/dev`). Conséquence voulue : le Togo est
  servi de quatorze référentiels de bout en bout, les dix-sept pays OHADA reçoivent `@2.4` dans `GET /pays` ; aucun statut
  de pays ne change. Specs alignées : `registre-pays.spec.ts`, `pays.controller.spec.ts`. Aucune migration, aucun
  module, aucune dépendance, aucune route ni aucun champ. **`zone-franche-togo@1.1` (← C, 1168) n'y est PAS** : il
  n'est pas encore publié sur `origin/dev` de bilan (« Réponses aux demandes reçues »).

- **ANNONCÉ (2026-12-01, demandes de C sur notification), dans la même PR de docs** — le **manifeste `notification`
  1.1.0** (`manifestes/notification.manifest.ts`) : seul `consomme` change (sept topics ajoutés, déjà consommés par le
  code : 1165, 1166, 1051) ; ni droit, ni fait publié, ni dépendance, ni route. Le service n'en a pas de copie
  (`src/module.manifest.ts` n'existe pas encore) ; **→ B** : la copie du catalogue (`copies.json`). La PR de code
  (#95) ne touche aucun fichier commun.

- **FUSIONNÉ (2026-12-01, prospera-ocr-service#45, `dev` `cc5ad5a`), conforme à l'annonce ; base à jour (`e6ce40a`),
  arbre de `dev` identique à l'arbre éprouvé ; empreinte notée mise à jour (`sources-des-manifestes.ts`) ;
  ANNONCÉ (2026-12-01, demande A GED (2, 3, 5), avant le code)** — le **manifeste `ged` 1.12.0** : la route
  `GET /api/v1/ged/cabinet/lots` (les lots d'un fonds, `?fonds=`) entre dans `routesLectureSeule` ; rien d'autre ne
  change dans le manifeste (ni fait, ni droit, ni dépendance). Copie de `prospera-stories` (`manifestes/ged.manifest.ts`,
  dans la PR d'annonce) puis de `document-service` (`src/modules/ged/module.manifest.ts`, à l'octet, PR de code).
  `document-service` est à D seul au lot 8 (aucun co-titulaire) ; aucune migration (un index Mongoose de plus sur
  `ged_lots`, `lots_du_fonds`). **→ B** : la copie du catalogue (`copies.json`, `manifestes:garde`) à refaire à la
  prochaine passe (« Demandes aux autres groupes »).

- **FUSIONNÉ (2026-11-27, prospera-fiscal-service#97, `dev` `eff2afe`, rebasée sur `origin/dev` `261217b` ; head `e37302a`), conforme à l'annonce, un écart de forme (le détail de la portée sur toutes les raisons du coffre) ; rebasée localement sur 261217b sans conflit, sans push forcé, arbre de `dev` identique à l'arbre éprouvé (32204c9) ; la migration n'est plus en vol ;
  ANNONCÉ (2026-11-27, STORY-565, avant le code)** — branche `MNV-565` de `prospera-fiscal-service`, partie
  d'`origin/dev` `81e7605`. **Une migration en vol** (D-565-2) : `src/migrate-portee-coffre-redevable.ts` et son script
  `migrate:portee-coffre-redevable` dans **`package.json`** — la portée du coffre (560) gagne le redevable : rangement de
  `redevableId: 'entreprise'` sur les canaux et jetons sans ce champ, index unique `coffre_une_portee_redevable` créé
  avant la suppression de `coffre_une_portee`. Touché aussi parmi les communs : **le contrat OpenAPI** (« ⚠ Contrats »).
  Ni `app.module.ts` (`ConnecteurDepotModule` et `DepotsModule` importent `ReglementModule` de C, sans cycle ;
  `CoffreSecretsModule` importe `RedevablesModule` de C), ni `read-models/`, ni `config/`, ni copie du paquet (un double
  du paquet), ni manifeste `declarations`, ni fichier de C ; la garde FR-F47 de C passe sans modification. Les
  fournisseurs de C en lecture de 336 (D-336-4) ne changent pas. **→ C** : aucune migration à ouvrir sur le fiscal
  avant la fusion de 565. Fiche : `stories/STORY-565.md` (« Réalignement du 2026-11-27 »).

- **FUSIONNÉ (2026-11-27, prospera-fiscal-service#96, `dev` `81e7605`, rebasée sur `origin/dev` `535e190` ; head `f2110da`), conforme à l'annonce (rebasée localement sur 535e190 sans conflit, sans push forcé : la fusion `--rebase` a rejoué la branche, et l'arbre de `dev` est identique à l'arbre rebasé et éprouvé, 6a521db) ;
  ANNONCÉ (2026-11-27, STORY-562, avant le code)** — branche `MNV-562` de `prospera-fiscal-service`, partie
  d'`origin/dev` `997e29a`. **Aucune migration** : une collection neuve de D, `suivis_connecteur` (index unique par
  dépôt, posé par Mongoose au démarrage), et deux champs à défaut (`source`, `releve`) sur `accuses_depot` et
  `rejets_depot`. Touché parmi les communs : **le contrat OpenAPI** seul (« ⚠ Contrats »). Ni `app.module.ts` (la file
  BullMQ `fiscal-suivi-depot` se déclare dans `ConnecteurDepotModule`, importé par `DepotsModule`), ni `package.json`
  (BullMQ est déjà une dépendance, 318), ni `redis/files.ts` de C (le nom de la file vit dans le module de D), ni
  `config/`, ni `read-models/`, ni copie du paquet (D-562-11 : un double du paquet), ni manifeste `declarations`, ni
  fichier de C ; la garde des minuteries de 318 n'a pas de ligne neuve. Les fournisseurs de C en lecture de 336
  (D-336-4) ne changent pas. Fiche : `stories/STORY-562.md` (« Réalignement du 2026-11-27 »).

- **FUSIONNÉ (2026-11-27, prospera-fiscal-service#92, `dev` `997e29a`, rebasée sur `origin/dev` `57c7504` avant la fusion ; head `9a951af`), conforme à l'annonce (rebasée localement sur 57c7504 sans conflit, sans push forcé : la fusion `--rebase` a rejoué la branche, et l'arbre de `dev` est identique à l'arbre rebasé et éprouvé) ;
  ANNONCÉ (2026-11-27, STORY-561, avant le code)** — branche `MNV-561` de `prospera-fiscal-service`, partie
  d'`origin/dev` `680164e`. **Aucune migration** : deux collections neuves de D, `parcours_connecteur` et
  `conditions_connecteur`, dont les index uniques sont posés par Mongoose au démarrage (patron d'`engagements_depot`).
  Ni `app.module.ts` (le module neuf `connecteur-depot`, dossier de D, est importé par `DepotsModule`, déjà monté), ni
  `package.json` (D-561-1 : le pilote HTTP emploie le `fetch` de Node, aucune dépendance), ni `read-models/`, ni
  `config/`, ni copie du paquet (D-561-2 : les tests emploient un double du paquet ; le bloc réel est une demande à C),
  ni manifeste `declarations`. Touchés parmi les communs : **le contrat OpenAPI** (« ⚠ Contrats ») et
  **`src/garde-minuteries.spec.ts`** (une ligne à la liste fermée de 318 : le délai déclaré entre deux actions sur un
  portail, une attente bornée, jamais un travail planifié, D-561-7). **Aucun fichier de C** ; les fournisseurs de C en
  lecture de 336 (D-336-4) ne changent pas ; `paquetDeLObligation` et `PaquetsService` (C) sont employés tels quels,
  comme en 336. Dossiers neufs de D : `domain|application|adapters|modules/connecteur-depot`, `ports/connecteur-depot.ts`,
  `ports/pilote-de-portail.ts`, `ports/registre-parcours-connecteur.ts`. La garde D-560-2 reste verte : seul le module
  `connecteur-depot` importe le coffre.

- **FUSIONNÉ (2026-11-27, prospera-fiscal-service#90, `dev` `680164e`, rebasée sur `origin/dev` `481a8f4` (341 de C, qui touchait aussi le contrat OpenAPI : aucun conflit) avant la fusion ; head `2da41dc`), conforme à l'annonce ;
  ANNONCÉ (2026-11-27, STORY-337, avant le code)** — branche `MNV-337` de `prospera-fiscal-service`, partie
  d'`origin/dev` `dae6a10`. **Aucune migration**, aucune collection, aucun index, aucune écriture ; ni `app.module.ts` (le
  cas d'usage entre dans `DepotsModule`, fichier de D, déjà monté), ni `config/` (`COMPTABILITE_SERVICE_URL` est lue par
  un fournisseur de `DepotsModule`, patron du coffre de 560 et des jetons de 335), ni `package.json`, ni `read-models/`
  (le schéma `ExerciceDossier` est **enregistré en lecture** dans `DepotsModule`, comme `IdentityUser` en 336), ni copie
  du paquet, ni manifeste `declarations`. Touchés parmi les communs : **le contrat OpenAPI** (`rapprochementPieces` typé)
  et **`.env.example`** (`COMPTABILITE_SERVICE_URL`, commentée). **Aucun fichier de C** ; les fournisseurs de C en lecture
  de 336 (D-336-4) ne changent pas. Aucune minuterie neuve (garde de 318 : le délai de l'appel est un `AbortSignal`, comme
  les autres amonts).

- **FUSIONNÉ (2026-11-27, prospera-fiscal-service#89, `dev` `dae6a10`, partie d'`origin/dev` `efd0992`, à jour au
  moment de la fusion (aucun rebase nécessaire) ; head `63b08fd`, arbre identique), conforme à l'annonce ;
  ANNONCÉ (2026-11-27, suite de STORY-335, avant le code)** — branche `MNV-335-suite` de `prospera-fiscal-service`,
  partie d'`origin/dev` `efd0992` (340 de C). **Aucune migration**, aucune collection, aucun index ; ni `app.module.ts`
  (la route entre dans un contrôleur neuf de `DepotsModule`, déjà monté), ni `config/` (la variable est lue par un
  fournisseur de `DepotsModule`, patron du coffre de 560), ni `package.json` (aucune dépendance neuve), ni `read-models/`,
  ni copie du paquet, ni manifeste `declarations`. Touchés parmi les communs : **le contrat OpenAPI** (une route neuve),
  **`src/garde-acces-client.spec.ts`** (une ligne à la liste fermée des routes `@Public()`, avec sa raison : la route de
  service, gardée par le jeton de service) et **`.env.example`** (`JETONS_DE_SERVICE`, commentée, sans valeur). **Aucun
  fichier de C.** Aucune minuterie neuve (garde de 318). `src/kafka/events/` reçoit deux fichiers neufs (le contrat TS et
  le schéma), sans toucher ceux de 681 et 318.

- **FUSIONNÉ (2026-11-27, prospera-fiscal-service#87, `dev` `a991963`, partie d'`origin/dev` `108221e`, à jour au moment de la fusion (aucun rebase nécessaire) ; head `1e6ec93`, arbre identique), conforme à l'annonce ;
  ANNONCÉ (2026-11-27, STORY-336, avant le code)** — branche `MNV-336` de `prospera-fiscal-service`, partie de
  `origin/dev` `108221e`. **Aucune migration**, aucune collection, aucune écriture ; ni `app.module.ts` (la route entre
  dans `DepotsModule`, fichier de D, déjà monté), ni `package.json`, ni `read-models/` (deux schémas lus, `IdentityUser` et
  `IdentityMembership`, enregistrés en lecture dans `DepotsModule` pour l'annuaire du chemin), ni copie du paquet, ni
  manifeste `declarations`. Touché parmi les communs : **le contrat OpenAPI** (une route neuve). **Aucun fichier de C** :
  `HistoriqueObligationsService` (le chemin) et `RegistreValidationsClient` (les pièces du client), que `ObligationsModule`
  n'exporte pas, sont **fournis en lecture** par `DepotsModule` avec les adaptateurs de C (D-336-4). Aucune minuterie neuve
  (garde de 318).

- **FUSIONNÉ (2026-11-27, prospera-fiscal-service#85, `dev` `108221e`, rebasée sur `origin/dev` `ffd6f2a` (C #86, D-334-8 servie) sans conflit avant la fusion ; un commit à part met à jour la description de `RetransmissionDto`), conforme à l'annonce ;
  ANNONCÉ (2026-11-26, STORY-335, avant le code)** — branche `MNV-335` de `prospera-fiscal-service`, partie de
  `origin/dev` `69d7e65`. **Aucune migration** (une collection neuve, `livrables_archives_depot`, index posés par Mongoose
  au démarrage), ni `app.module.ts` (les routes entrent dans `DepotsDeclarationController`, déjà monté ; le registre des
  livrables archivés est fourni par `AccusesDepotModule`, fichier de D, qui n'importe toujours pas `ObligationsModule`),
  ni `package.json`, ni `read-models/`, ni copie du paquet, ni manifeste `declarations`. Touché parmi les communs : **le
  contrat OpenAPI** (quatre routes neuves). **Aucun fichier de C.** Aucune minuterie neuve (garde de 318).

- **FUSIONNÉ (2026-11-26, prospera-fiscal-service#82, `dev` `69d7e65`, rebasée sur `origin/dev` `c459960` — 339 de C, au-dessus de `74b33ec`, qui touchait aussi le contrat OpenAPI et `ObligationsModule` : aucun conflit — avant la fusion), conforme à l'annonce ;
  ANNONCÉ (2026-11-26, STORY-334, avant le code)** — branche `MNV-334` de `prospera-fiscal-service`, partie de
  `origin/dev` `fc317a1`. **Aucune migration** (une collection neuve, `rejets_depot`, index posés par Mongoose au
  démarrage), ni `app.module.ts` (les routes neuves entrent dans `DepotsDeclarationController`, déjà monté ; le registre
  des rejets est fourni par `AccusesDepotModule`, fichier de D), ni `package.json`, ni `read-models/`, ni copie du paquet,
  ni manifeste `declarations`. Touché parmi les communs : **le contrat OpenAPI** (trois routes neuves, un refus de plus sur
  la route de l'accusé). **Aucun fichier de C** : le retour du cycle est demandé à C (« → C : … — ouverte »). Pour ne pas
  croiser la garde `ACCUSE_REQUIS` que C pose en tête de 339 : D ne touche ni `obligations.module.ts` ni le cycle ;
  `AccusesDepotModule` garde son nom et ses exports (`PreuvesDeRejet` s'y ajoute).

- **FUSIONNÉ (2026-11-26, prospera-fiscal-service#81, `dev` `fc317a1`, rebasée sur `origin/dev` `94baf9f` — 329 de C,
  qui touchait aussi le contrat OpenAPI : aucun conflit — avant la fusion), conforme à l'annonce ; ANNONCÉ (2026-11-26,
  STORY-333, avant le code)** — branche `MNV-333` de `prospera-fiscal-service`, partie de
  `origin/dev` `8d85c10`. **Aucune migration** (une collection neuve, `accuses_depot`, index posé par Mongoose au
  démarrage), ni `app.module.ts` (les routes neuves entrent dans `DepotsDeclarationController`, déjà monté ;
  `AccusesDepotModule`, neuf, est importé par `DepotsModule`, fichier de D), ni `package.json`, ni `read-models/`, ni
  copie du paquet, ni manifeste `declarations`. Touché parmi les communs : **le contrat OpenAPI** (trois routes neuves).
  **Aucun fichier de C** : `qualifierRetard`, le cycle, les ports des obligations et des versions sont lus. C a 329 en
  vol sur le contrat OpenAPI et le journal partagé : la PR de 333 se rebase sur sa fusion si elle passe avant.

- **FUSIONNÉ (2026-11-26, prospera-fiscal-service#79, `dev` `8d85c10`, sur `origin/dev` `6e9fbbe`, qui n'avait pas
  bougé : aucun rebase), conforme à l'annonce ; ANNONCÉ (2026-11-26, STORY-332, avant le code)** — branche `MNV-332` de `prospera-fiscal-service`, partie de
  `origin/dev` `6e9fbbe`. **Aucune migration** (aucun stockage ne change), ni `app.module.ts` (la route neuve entre dans
  `DepotsDeclarationController`, déjà monté ; le service neuf est fourni par `DepotsModule`, fichier de D), ni
  `package.json` (le `prebuild` appelle la même garde, étendue aux guidages), ni `read-models/`, ni copie du paquet
  fiscal, ni manifeste `declarations`. Touché parmi les communs : **le contrat OpenAPI** (une route neuve : « ⚠
  Contrats »). Données neuves dans le dossier de D : `modules/paquets-depot/assets/manifeste-guidages.json`,
  `tg-tva-guidage-1.0.json` et `tg-dsf-guidage-1.0.json` (LF, vérifiées par sha256) ; les formats et leurs deux
  manifestes **intacts**. **Lus, sans y écrire** (dossiers de C) : `REDEVABLE_ENTREPRISE` et `NatureRedevable`
  (`domain/redevables/redevable.ts`), les ports des obligations et des versions. **→ C** : rien à faire pour un rebase.
- **FUSIONNÉ (2026-11-26, prospera-fiscal-service#78, `dev` `6e9fbbe`, rebasée sur `origin/dev` `9db1653` — 327
  de C, qui touchait aussi le contrat OpenAPI — avant la fusion), conforme à l'annonce ; ANNONCÉ (2026-11-26,
  STORY-331, avant le code)** — branche `MNV-331` de `prospera-fiscal-service`, partie de
  `origin/dev` `7d48fd9`. **Aucune migration** (aucun stockage ne change), ni `app.module.ts` (la route neuve entre dans
  `LivrablesDeclarationController`, déjà monté), ni `package.json` (le `prebuild` appelle la même garde, étendue), ni
  `read-models/`, ni copie du paquet fiscal, ni manifeste `declarations`. Touché : **le contrat OpenAPI** (une route
  neuve, un refus de plus sur la route du classeur de 330, un champ `nature` sur les deux réponses du dépôt engagé :
  « ⚠ Contrats »). Données neuves dans le dossier de D : `modules/paquets-depot/assets/manifeste-formulaires.json` et
  `tg-tva-1.0.json` (LF, vérifiées par sha256) ; `manifeste.json` et `tg-dsf-*.json` **intacts**. **Lus, sans y écrire**
  (dossiers de C) : `domain/obligations/version-declaration.ts` (`contenuDeclareDe`), les ports des obligations et des
  versions. **→ C** : rien à faire pour un rebase ; `etatsActifs` (le calendrier des dépôts que lisent les échéances) ne
  voit jamais un formulaire (D-331-2).
- **FUSIONNÉ (2026-11-26, prospera-fiscal-service#76, `dev` `7d48fd9`, sur `origin/dev` `7e2bff8`, qui n'avait pas
  bougé : aucun rebase), conforme à l'annonce, plus un fichier de D : `src/modules/coffre-secrets/garde-ad13.spec.ts`
  (la route du livrable d'une déclaration reçoit le classeur de 537, D-330-17) ; ANNONCÉ (2026-11-26, STORY-330, avant
  le code)** — branche `MNV-330` de `prospera-fiscal-service`, partie de
  `origin/dev` `7e2bff8`. **Aucune migration** (une collection neuve, `engagements_depot`, son index unique partiel posé
  par Mongoose au démarrage), ni `app.module.ts` (les deux contrôleurs neufs entrent dans `DepotsModule` et
  `LivrablesDepotModule`, déjà montés ; ces deux modules importent `ObligationsModule`), ni `package.json`, ni
  `read-models/`, ni copie du paquet, ni manifeste `declarations`. Touchés : **le contrat OpenAPI** (trois routes neuves :
  « ⚠ Contrats ») et **`src/main.ts`** (transverse : deux en-têtes de réponse de plus dans `exposedHeaders` du CORS,
  `X-Declaration-Version` et `X-Declaration-Empreinte`). **Lus, sans y écrire** (dossiers de C) :
  `ports/registre-obligations.ts`, `ports/registre-versions-declaration.ts` (exporté pour 330, D-325-11),
  `domain/obligations/version-declaration.ts` (`contenuDeclareDe`, `empreinteDuContenu`, `versionCouranteDe`),
  `domain/obligations/cycle.ts` (`CYCLE`, `obligationDesactivee`), `test/utils/registre-obligations-memoire.ts` (l'e2e).
  Tout le reste dans les dossiers de D (`depots`, `livrables-depot`, `adapters/canal-depot`, `adapters/mongo` de
  l'engagement, `ports/canal-depot.ts`, `ports/registre-engagements-depot.ts`) et une garde neuve
  `src/modules/depots/garde-ad12.spec.ts`. **→ C** : rien à faire pour un rebase ; aucune voie de D ne passe une obligation
  à « Déposée » (D-330-7).
- **FUSIONNÉ (2026-11-26, prospera-fiscal-service#73, `dev` `136efdf`, rebasée sur `origin/dev` `493a817` avant la
  fusion), conforme à l'annonce, plus un fichier de D : `src/domain/paquets-depot/libelle-imprime.spec.ts` (la borne de
  temps passe de 500 à 2000 ms, demande de C, commit séparé) ; ANNONCÉ (2026-11-26, STORY-349, avant le code)** —
  branche `MNV-349` de `prospera-fiscal-service`. **Aucune
  migration**, aucune collection, aucun index ; ni `app.module.ts` (`RemunerationModule` et `ObligationsModule` y sont
  déjà), ni `package.json`, ni `read-models/`, ni copie du paquet, ni manifeste `declarations`. Touché : **le contrat
  OpenAPI** (un champ ajouté à deux réponses : « ⚠ Contrats »). **Lus, sans y écrire** (dossiers de C) :
  `ports/registre-obligations.ts` (`RegistreObligations.enregistrer`, exporté par `ObligationsModule`),
  `domain/obligations/derivation.ts` (le type `ObligationDerivee`), `catalogue.ts` (`lireCatalogue`), `montant.ts`
  (`modeDuMontant`), `domain/paquet-fiscal/validation-paquet.ts` (`signalementsNonValides`). Tout le reste dans le dossier
  `remuneration` de D : `remuneration.module.ts` importe `ObligationsModule`. **→ C** : rien à faire pour un rebase ; les
  obligations `COTISATIONS_SOCIALES` et `RETENUE_IRPP` sont écrites par la dérivation sociale (le catalogue fait foi s'il
  les porte un jour, D-349-5) ; pour 350, `ObligationsModule` ne peut pas importer `RemunerationModule` sans
  `forwardRef` (cycle) : le module de 350 peut importer les deux.
- **Note de lecture (2026-11-26, après STORY-318 de C, fiscal #70, `dev` `cefbe20`)** : depuis 318, le relais de l'outbox
  du fiscal tourne sur **BullMQ** — toute pile ou tout e2e de D qui démarre le fiscal doit lever **Redis** ; une garde
  par l'AST interdit `setInterval` dans le fiscal.
- **← C (2026-11-26, STORY-317, prospera-fiscal-service#69, `dev` `98ab317` / `8f6b1ba`) : trois specs du dossier
  `remuneration` de D modifiées par C — acceptées par D** : `src/domain/remuneration/calcul-social.spec.ts`,
  `src/application/remuneration/calcul-remuneration.service.spec.ts` et `test/remuneration-import.e2e-spec.ts` (elles
  attendaient `NON_DECLAREE` ; le vrai paquet déclare désormais `cnss.collecte`). Dit par C dans « ⚠ Communs » de son
  journal.
- **FUSIONNÉ (2026-11-25, prospera-fiscal-service#67, `dev` `bc0c09f`, rebasée sur `origin/dev` avant la fusion) ; ANNONCÉ (2026-11-25, STORY-348, avant le code)** — branche `MNV-348`. **Aucune migration** (un champ facultatif
  `personnesACharge`, `null` par défaut, sur `lignes_remuneration` : une ligne déjà écrite se lit `null`), ni
  `app.module.ts` (`RemunerationModule` est déjà monté), ni `package.json`, ni `read-models/`, ni copie du paquet, ni
  manifeste `declarations`. Touché : **le contrat OpenAPI** (une route neuve, un champ facultatif : « ⚠ Contrats »).
  **Lu, sans y écrire** : `src/domain/familles/irpp-traitements-salaires.ts` et `decimal-exact.ts` (dossier de C),
  importés par le calcul de D (D-348-1). Tout le reste est dans les dossiers de D (`remuneration`). **→ C** : rien à
  faire pour un rebase ; 350 lira `CalculRemunerationService` (exporté par `RemunerationModule`).
- **FUSIONNÉ (2026-11-25, prospera-fiscal-service#64, `dev` `e4630f1`, rebasée sur `origin/dev` avant la fusion) ; ANNONCÉ (2026-11-25, STORY-346, avant le code)** — branche `MNV-346`. **Aucune migration** (aucune collection,
  aucun index, aucun champ neuf : l'import écrit dans `bases_remuneration` et `lignes_remuneration` de 345), ni
  `app.module.ts` (`RemunerationModule` est déjà monté), ni `package.json` (multer vient avec
  `@nestjs/platform-express`), ni `read-models/`, ni copie du paquet, ni manifeste `declarations`. Touché : **le contrat
  OpenAPI**, une route neuve (« ⚠ Contrats »). Tout le reste est dans les dossiers de D (`remuneration`).
  **→ C** : rien à faire.
- **FUSIONNÉ (2026-11-25, prospera-fiscal-service#63, `dev` `cf8b583`, rebasée sur `origin/dev` `f1296ae` avant la
  fusion) ; ANNONCÉ (2026-11-25, STORY-560, avant le code)** — branche `MNV-560`. **Aucune migration** (deux collections
  neuves, `coffre_canaux` et `coffre_jetons`, index posés par Mongoose au démarrage), ni `package.json`, ni
  `read-models/`, ni copie du paquet, ni manifeste `declarations` (sa note « aucun secret de canal n'est stocké »
  devient périmée : à corriger à la prochaine version du manifeste, avec 561, qui apporte la vraie ressource
  extérieure). Touchés :
  - `src/app.module.ts` : import de `CoffreSecretsModule` ;
  - **complément du 2026-11-25, avant la fusion (#905 ne le nommait pas)** —
    `src/common/filters/all-exceptions.filter.ts` et son test (dossier transverse, donc commun) : une
    `BadRequestException` née du `SyntaxError` de body-parser (hors route, message de `JSON.parse`) rend désormais un
    message constant et le code **`CORPS_ILLISIBLE`** au lieu de recopier un extrait du corps reçu (D-560-15 : sur
    `POST /coffre/depots`, l'extrait peut être le mot de passe du client). **Vaut pour toutes les routes du service** :
    un client qui lisait le message de `JSON.parse` lit maintenant `code`. Aucun autre 400 ne change (un 400 levé par
    une route garde son message) ;
  - le contrat OpenAPI : huit routes neuves (« ⚠ Contrats ») ;
  - `src/garde-routes-ecriture.spec.ts` : les deux routes publiques du client (`POST /coffre/depots`,
    `POST /coffre/revocations`) entrent dans la liste des écritures sans droit fiscal, avec leur raison ;
  - `src/domain/habilitations/natures-acces.ts` et son test (dossier de C) : `COMPTE_DE_CANAL` passe de
    `JAMAIS_STOCKEE` à `COFFRE_SEUL` (D-560-14) ;
  - `.env.example` : `COFFRE_CLE_MAITRE` et `COFFRE_CLE_ID`, commentées, sans valeur ;
  - fichiers neufs dans `src/ports/` (`coffre-*.ts`).
  **→ C** : rien à faire ; un rebase de C après la fusion ne rencontre que ces lignes.

## ⚠ Contrats
- **FUSIONNÉ (#77, `9ac42c7`) — ANNONCÉ (2026-12-22, FE-191, D-191-13 tranché par Fable : choix A, périmètre étroit)** — `prospera-comptabilite-service`,
  `POST …/ecritures/{e}/validation` (et la validation en masse, STORY-1205, qui la reprend) : **deux refus neufs, 422**,
  en phrase : `COMPTE_EN_ATTENTE` (`details` : `ligne`, `compte`) — une ligne sans tiers d'une écriture venue d'une machine
  (import, règle, modèle, récurrente) est encore au 471 ; `PROPOSITION_A_DECIDER` (`details` : `ligne`) — un compte proposé
  encore ouvert sur la ligne. Le 471 saisi par un humain, ou gardé par « Changer le compte » (`POST …/imputation` vers un
  compte d'attente), se valide : la ligne porte alors **`attenteAssumee`** (`par`, `le`), quitte `enAttente` et ne reçoit
  plus de proposition. **→ B** : relecture (validation, brouillard) ; aucun appelant à changer, la phrase du serveur est
  montrée telle quelle par FE-171 et FE-191. **Mis à jour le 2026-12-22 après la relecture de B (accord)** : le champ
  **`attenteAssumee` { `par`, `le` } se lit** sur chaque ligne de `EcritureDto` (`LigneDEcritureDto`, facultatif, additif) ;
  `PUT …/ecritures/{e}` (corriger) le garde si la ligne garde son compte, l'efface sinon. Consommateur : le front de D
  (FE-171 / FE-191, « Gardée au compte d’attente par Prénom Nom, le … »).
  **Corrigé (relevé de B le 22/12)** : à la correction, la marque ne se reporte que si le nombre de lignes est inchangé,
  sinon elle est perdue. Elle passait par rang de ligne, d'une ligne supprimée à une autre au même 471. PR comptabilité
  **#77**, qui remplace #72.
- **FUSIONNÉ (#69, `fa74a86`) — ANNONCÉ (2026-12-21, FE-191, avant la fusion de comptabilité #69)** — `prospera-comptabilite-service`,
  `GET /api/v1/comptabilite/dossiers/{d}/exercices/{x}/imputations-proposees` : champ neuf **`enAttente`** (les lignes du
  brouillard en attente : `ecritureId`, `numeroProvisoire`, `ligne`, `compteActuel`, `propositionId` ou null),
  additif ; la forme du lettrage proposé ne change pas (promis à A pour #70). Le 471 peut recevoir un compte proposé ;
  un rejet n'est pas refait. Consommateur : le front de D (FE-191).
- **FUSIONNÉ le 24/12 (annoncé le 22/12, FE-173, `prospera-cabinet-service` #18, `dev` `800f1ba`) — le temps passé décrit dans l'OpenAPI** : les 15
  routes de `/api/v1/cabinet/temps` (et `PUT …/missions/{id}/budget-heures`) ont leurs réponses décrites (`src/modules/temps/
  dto/vues.dto.ts`) ; `GET /cabinet/temps/equipe` : chaque `membres[]` gagne `envoyeeLe`, `valideeLe` (ISO) et `valideePar`
  (identifiant), ajouts seulement. Aucune route ni lecture neuve : manifeste `missions` inchangé. → C, B : information.
- **SERVI (2026-12-22, demande #1717 de A, FE-168, AC-P1-1 et AC-P1-2) : la marque du cabinet au jeton client**
  (`prospera-admin-panel-service` **#57**, **fusionnée le 24/12**, `dev` `7acab75` ; dossier `src/espace-client/` de D seulement).
  - **Route** : `GET /api/v1/espace-client/cabinet`, sans paramètre, **jeton du client seul** (audience `espace-client`, rôle `CLIENT_*`).
    Un jeton du cabinet reçoit 401 et `auth` n'est pas appelé.
  - **Réponse 200**, avec `Cache-Control: no-store` :
    `{ "nom": string | null, "logoUrl": string | null, "couleur": string | null }`
    (exemple : `{ "nom": "Cabinet Kossi & Associés", "logoUrl": "https://…présignée…", "couleur": "#0F766E" }`).
    - Les trois clés sont toujours présentes. `null` : la donnée manque ou elle est illisible, et l'écran revient aux
      initiales et à la couleur par défaut.
    - `couleur` est toujours `#RRGGBB` en majuscules.
    - `logoUrl` est une URL absolue `http(s)` présignée qui **expire**. Elle se relit à chaque ouverture de l'espace,
      se met telle quelle dans `<img src>` et ne se garde jamais.
  - **Refus** : 401 (`JETON_CLIENT_INVALIDE` ou autre audience), 403 `EMAIL_NOT_VERIFIED`, 404 relayé d'`auth`
    (organisation introuvable), 429 `TROP_DE_REQUETES`, 503 `SERVICE_INDISPONIBLE`. Le repli de l'écran est le même que pour `null`.
  - **Contrat** : `/api/docs/espace-client-json`, schéma `EspaceClientCabinetDto` (15 opérations).
  - **Source** : `auth-service` `GET /organizations/me` (STORY-129), lu avec le jeton du client relayé. `auth` accepte
    l'audience `espace-client` sur ses routes « moi » (D-1174-3), et l'`org` du jeton client est le cabinet.
    **Aucune route neuve dans `auth`**, donc aucune demande à B.
  - **Décisions** :
    - D-1717-1 : une route à part plutôt qu'un ajout à `GET /dossiers/{id}`, car la marque est celle du cabinet et non du dossier ;
    - D-1717-2 : le repli `null` se fait champ par champ, et seul un corps qui n'est pas un objet donne 503 ;
    - D-1717-3 : couleur `#RRGGBB` en majuscules ; logo `http(s)` absolu de 4 096 caractères au plus (ni `javascript:` ni `data:`) ;
    - D-1717-4 : `no-store`.
  - **→ A (FE-168)** : brancher ce contrat dans `src/lib/espace-client/` (type tiré du contrat OpenAPI de l'espace)
    maintenant que #57 est fusionnée, à la place de la barre par défaut.
  - **Prouvé sur la vraie pile (passe D1, 24/12)** : vrai client invité et enrôlé au second facteur → BFF → vrai `auth` ;
    nom, couleur et logo MinIO présigné affiché par le navigateur ; jeton du cabinet, de la plateforme ou absent : 401.
  - **⚠ Condition d'ouverture** : `auth` compte par adresse, et le BFF n'en a qu'une. Tous les clients partagent donc
    100 lectures par minute, puis reçoivent un 429 (mesuré). La route **ne s'ouvre pas à de vrais clients** avant le
    portage par B de la limite par utilisateur dans `auth` (jeton `espace-client`, 600 par minute et par client, après sa PR #85).
- **ANNONCÉ (2026-12-19, STORY-1300, poste 2, avant le code) — le dossier de recouvrement** (fiche `stories/STORY-1300.md`, D-1300-1 → 11) : `prospera-recouvrement-service`, `/api/v1/recouvrement` : `GET /dossiers`, `GET /dossiers/{id}`, `GET /dossiers/chiffres`, `POST /dossiers` (ouverture à la main), `POST /dossiers/{id}/notes`, `/annulations`, `/cloture`, `POST /dossiers/balayage`. Le dossier a un sujet `{ genre, id }` (TIERS au distributeur, PRET à l'IMF), un statut dérivé du journal (ajout seul, auteur et heure), s'ouvre seul depuis `paiement.creance.changed@1` (déjà au manifeste), au plus un dossier ouvert par sujet. **Droit neuf `recouvrement:creance:abandonner` (DAF seul)** → **B : à ajouter au catalogue d'auth-service et au rôle DAF**. Rien n'est publié (l'outbox et `recouvrement.dossier.changed@1` viennent avec 1304). → **D (reseau/pdv)** : un fait donnant le nœud (zone) du tiers, pour la portée de « Mes dossiers » (Q-PO-1300-3). → **D (écrans)** : « Mes dossiers » lit `GET /dossiers`.
- **ANNONCÉ (2026-12-19, STORY-1301, poste 2, avant le code) — l'échelle d'escalade paramétrable et la file du jour** (fiche `stories/STORY-1301.md`, D-1301-1 → 13 ; réalise **FR-114 et FR-120**, la liste dit « FR-115 » qui est la relance, 1302) : `prospera-recouvrement-service`, `/api/v1/recouvrement` : `GET /echelle`, `GET /echelle/versions/{n}`, `PUT /echelle` (`regle:definir`, versionné et tracé, motif de `terrain_parametres`), `GET /file-du-jour` (triée par valeur espérée = reste dû × probabilité FR-117, capacité 12 par appelant, action recommandée lue de l'échelle), `POST /dossiers/{id}/reports`, `POST /dossiers/balayage` (+ `paliersConsignes`). Faits de journal neufs `PALIER_ATTEINT` (le palier atteint, consigné une fois, `execution.etat` A_EXECUTER | A_VALIDER) et `REPORTE`. Collection `recouvrement_echelles`. **Rien n'est exécuté** : port `ExecuteurDePalier` / jeton `EXECUTEURS_DE_PALIER` (vide) où 1302 (relance), 1304 (blocage, alerte direction) et 1305 (visite) s'inscrivent ; blocage = palier au délai 61. Aucun fait Kafka, aucun droit neuf, manifeste inchangé. → **B** : `recouvrement:regle:definir` à `DIST_ADMIN` et au DAF (FR-114). → **D (écrans)** : « File du jour » et « Échelle ».
- **ANNONCÉ (2026-12-20, STORY-1302, poste 2, avant le code) — la relance qui part vraiment, WhatsApp avec repli SMS** (fiche `stories/STORY-1302.md`, D-1302-1 → 14 ; réalise **FR-115** du PRD, la liste dit « FR-116 » qui est le paiement depuis le dossier, 1305) : `prospera-recouvrement-service`, `/api/v1/recouvrement` : `POST /dossiers/{id}/relances` (`recouvrement:relance:envoyer`, `Idempotency-Key`, **202** « demandée » : l'envoi n'est dit fait qu'à l'accusé), `GET /dossiers/{id}/relances` (tentatives, échec final visible), `PUT|GET /dossiers/{id}/contact` (contact saisi au dossier tant que `pdv` ne le publie pas), `POST /dossiers/balayage` (+ `relances`). Faits de journal : `RELANCE_DEMANDEE`, `RELANCE_ECHOUEE`, `RELANCE_NON_ENVOYEE`, `CONTACT_RENSEIGNE` ; `RELANCE_ENVOYEE` (et `EN_RELANCE`) **à l'accusé seulement**, non annulable ; auteur `SYSTEME:RELANCE` pour une relance de palier. **Consomme** `notification.envoi.delivre|lu|echoue` (manifeste amendé à la source) ; **ne publie rien** ; collections `recouvrement_relances`, `recouvrement_contacts`. Envoi par la route directe `POST /api/v1/service/envois` de `notification` (contrat existant) ; **repli SMS piloté par `recouvrement`**, un canal à la fois. **`prospera-notification-service` (PR `MNV-1302`, additive)** : appelant `recouvrement-service`, modèles système `recouvrement-rappel-preventif|relance-douce|relance-ferme` (sms, whatsapp, email, fr/en). → **poste 1 / exploitation** : jeton `recouvrement-service` dans `JETONS_DE_SERVICE` de `notification`, **approbation des modèles WhatsApp** chez le fournisseur, `NOTIFICATION_SERVICE_URL` et `NOTIFICATION_JETON_DE_SERVICE` côté recouvrement. → **1303** : réutiliser `RelanceService`. → **D (écrans)** : « Envoyer maintenant » = `POST …/relances`.
- **ANNONCÉ (2026-12-20, STORY-1303, poste 2, avant le code) — les promesses de paiement déplacées de `paiement` vers le recouvrement ; une promesse non tenue relance** (fiche `stories/STORY-1303.md`, D-1303-1 → 15 ; réalise **FR-118**, la liste dit « FR-117, 118 », FR-117 étant la probabilité de 1301) : `prospera-recouvrement-service`, `/api/v1/recouvrement` : `POST /dossiers/{id}/promesses` (`recouvrement:promesse:enregistrer`, `Idempotency-Key`, 201 ; montant par défaut le reste dû, date au plus 90 jours, une promesse en cours par Créance, accord écrit exigé après deux promesses rompues), `GET /dossiers/{id}/promesses` (avec la fiabilité tenues ÷ faites, « aucune promesse » sans promesse), `POST /promesses/{id}/annulations`, `POST /promesses/reprise` ; faits de journal `PROMESSE_TENUE`, `PROMESSE_PARTIELLEMENT_TENUE`, `PROMESSE_ROMPUE`, `PROMESSE_ANNULEE` ; **une promesse rompue remet le dossier dans la file, remonte d'un palier et relance** (grâce de 24 h pour la première) ; **publie `recouvrement.promesse.changed@1`** par une outbox `recouvrement_evenements_sortants` (relais Kafka : poste 1) et **consomme `paiement.promesse.constatee`** ; collections neuves `recouvrement_promesses`, `recouvrement_evenements_sortants` ; script de reprise `npm run reprise:promesses` (promesses de `paiement`, idempotent, même identifiant). **`prospera-paiement-service` (PR `MNV-1303`, RETRAIT)** : `POST|GET /creances/{id}/promesses` et le fait `paiement.promesse.enregistree` **retirés** (404 ; **aucun consommateur trouvé** dans tout l'espace de travail : `prospera-app`, fronts, recette, jeux de démonstration, `ventes`, `notification`, plateforme) ; **gardés** : `paiement.promesse.constatee` (graphie inchangée) et `promessesEnCours` de `GET /creances/{id}/restants` ; **neuf** : consomme `recouvrement.promesse.changed@1` (groupe `paiement.promesses`) ; manifeste `paiement` 1.7.0 → 1.8.0 à la source. **Ordre de fusion : la chaîne recouvrement (#3 → #4 → #5 → 1303) avant `paiement` 1303.** → **1304** : l'outbox (`SortieDeFaits`, `RelaisDeLOutbox`) est la sienne. → **1307** : appeler `POST /dossiers/{id}/promesses` (`canal: 'VISITE'`, `visiteId`) à la clôture d'une visite « promesse » (FR-102). → **groupe du catalogue de faits** : retirer `paiement.promesse.enregistree` de `prospera-plateforme/contrats/distributeur/catalogue-faits.json` (copie `ventes`). → **poste 1** : relais Kafka, deux consommateurs, veille BullMQ de `paiement`, reprise sur les bases réelles.
- **ANNONCÉ (2026-12-20, STORY-1304, poste 2, avant le code) — le crédit bloqué après 60 jours d'échéance ; seul le DAF le débloque** (fiche `stories/STORY-1304.md`, D-1304-1 → 12 ; réalise **FR-119** du PRD, la liste dit « FR-119, 120 », FR-120 étant la file du jour de 1301) : `prospera-recouvrement-service`, `/api/v1/recouvrement` : `GET /dossiers/{id}/credit`, `GET /credits-bloques`, `POST /dossiers/{id}/credit/blocages` (`recouvrement:credit:bloquer`, motif, `Idempotency-Key`), `POST /dossiers/{id}/credit/deblocages` (`recouvrement:credit:debloquer`, **DAF seul**, motif, condition constatée par le serveur : acompte ou promesse avec pièce, sinon `422 CONDITION_DE_DEBLOCAGE_ABSENTE`), `POST /credits/reprise` ; exécuteurs de palier `BLOCAGE_CREDIT` (délai 61 : **60 jours ne bloque pas**, 61 oui ; auteur système `SYSTEME:BLOCAGE`, idempotent par `PALIER:<dossierId>:BLOCAGE_CREDIT`, une règle ne rebloque pas un dossier que le DAF a débloqué) et `ALERTE_DIRECTION` (**amendement de D-1301-6** : `ACTIONS_DE_PALIER.ALERTE_DIRECTION.avisInterne`, l'exécuteur est appelé même pour un palier `A_VALIDER` ; la mise en demeure n'est jamais envoyée) ; **jamais de déblocage automatique** (créance payée ou dossier résolu : `deblocagePossible` seulement) ; **publie** `recouvrement.credit.bloque@1`, `recouvrement.credit.debloque@1` (état absolu, `revision` croissante sur les deux topics, sans motif ni nom) et `recouvrement.alerte-direction.emise@1` par l'outbox de 1303 ; faits de journal `CREDIT_BLOQUE`, `CREDIT_DEBLOQUE` ; collection neuve `recouvrement_blocages_credit`. **`prospera-ventes-service` (PR `MNV-1304`)** : consomme les deux faits (groupe `ventes-service.blocages`, `KAFKA_BLOCAGES_GROUP_ID`), projection `commande_credits_bloques`, refus **`CREDIT_BLOQUE`** avant `PLAFOND_INCONNU` ; aucun manifeste à amender. **`pdv-service` n'existe pas** : le blocage ne passe pas par lui (PRD §6.0). → **B** : `credit:debloquer` au DAF seul. → **`notification`** : prévenir l'agent et le superviseur. → **catalogue de faits** : inscrire `commande` comme consommateur des deux faits. Non fait : blocage posé par l'encours au-dessus du plafond (Q-PO-1304-1), décision du DG sur dossier `CRITIQUE`, interrupteur `blocage-automatique-au-seuil` (l'échelle fait foi).
- **ANNONCÉ (2026-12-24, STORY-1328, poste 2, avant le code) — la prévision d'encaissement et la provision** (fiche `stories/STORY-1328.md`, D-1328-1 → 12) : `prospera-recouvrement-service`, routes neuves `GET /api/v1/recouvrement/previsions` (série par jour, horizons 7/30/60/90, quatre groupes, perte attendue, par devise puis par zone lue à l'instant), `GET …/provisions` (provision par dossier et par zone, `?jour=` et `?bareme=` pour la rejouer, provenance : règle, version du barème, `calculeLe`), `GET/PUT …/bareme-provision` (+ `versions/{n}`) et `POST …/dossiers/{id}/provision` (pourcentage saisi, journal `PROVISION_SAISIE`) ; collection neuve `recouvrement_baremes_provision` ; **aucun droit neuf, aucun fait publié, manifeste `recouvrement` inchangé (1.0.2)**. Probabilité de 1301 réutilisée (une seule fonction pour la file et la prévision). **→ `finance-transactions` (D, pilotage) : DEMANDE** — la proposition d'écriture de provision (FR-129, 657100 / 491200, `ATTENTE_VALIDATION`) se construit en LISANT `GET /recouvrement/provisions` quand le module existera ; `recouvrement` n'écrit aucune écriture et ne publie aucun fait de provision. → **1336** : base `MNV-1328`.
- **ANNONCÉ (2026-12-24, STORY-1327, poste 2, avant le code) — la zone du tiers : le dossier de recouvrement entre dans la portée réseau** (fiche `stories/STORY-1327.md`, D-1327-1 → 10) : `prospera-recouvrement-service` **consomme `pdv.point-de-vente.changed@1`** (topic `pdv.point-de-vente.changed`, groupe `recouvrement-service.zones`, variable `KAFKA_ZONES_GROUP_ID`) ; **lecture attendue, charge utile figée nulle part : `{ schemaVersion: 1, organisationId, pointDeVenteId, noeudId: string | null, revision }`** (état absolu, `revision` croissante par point de vente) — **demande → `pdv` / `reseau`** : la confirmer, la corriger, ou publier un fait de rattachement de lieu à une zone. Collection neuve `recouvrement_zones_des_sujets` (unique `(organisationId, sujet.genre, sujet.id)`), type de journal neuf `ZONE_DU_TIERS_CHANGEE`, refus `422 NOEUD_DIFFERENT_DE_LA_ZONE` sur `POST /dossiers` ; aucune route, aucun droit neufs ; manifeste `recouvrement` **1.0.2** (consomme `pdv.point-de-vente.changed@1`). Le microfinance ajoute sa ligne à la table `FAITS_DE_ZONE` (aucune branche par verticale). → catalogue de faits (`prospera-plateforme`) : inscrire `recouvrement` aux consommateurs de `pdv.point-de-vente.changed@1`.
- **ANNONCÉ (2026-12-19, STORY-1306, poste 2, avant le code, lot 6 groupe 2) — le plan de journée et la tournée ordonnée**
  (fiche `stories/STORY-1306.md`, D-1306-1 → 15) : `prospera-terrain-service`, module `terrain`, routes neuves `/api/v1/terrain/` : `GET plans`, `GET plans/{id}`,
  `GET plans/semaine`, `GET visites/historique`, `GET visites/{id}`, `POST plans/proposer`, `POST plans/{id}/valider`, `POST plans/{id}/visites`, `PATCH plans/{id}/visites/{visiteId}`.
  Collections neuves `terrain_visites` (l'arrêt = la visite planifiée, que 1307 fera vivre) et `terrain_etat_des_tiers` ; paramètres : clé `plan` (motifs, fréquences, horaires) ;
  droits existants (`terrain:visite:realiser`, `terrain:tournee:planifier`, `terrain:equipe:consulter`), aucun droit ni fait neuf, manifeste inchangé. L'agent ne lit que son plan,
  le superviseur sa portée. → **1307** : empiler sur `MNV-1306`. → **poste 1** : consommateurs `reseau.commercial.changed@1` (`userId`), `paiement.creance.changed@1` (état du Tiers), tâche du soir.
- **ANNONCÉ (2026-12-19, STORY-1307, poste 2, avant le code, lot 6 groupe 2) — la visite : « Y aller », clôture à 200 m ou avec motif, une seule visite comptée**
  (fiche `stories/STORY-1307.md`, D-1307-1 → 12) : `prospera-terrain-service`, module `terrain`, routes neuves `POST /api/v1/terrain/visites/{id}/demarrer` et
  `POST …/visites/{id}/cloturer` (droit existant `terrain:visite:realiser`, agent propriétaire seul ; refus `VISITE_DEJA_EN_COURS`, `VISITE_PAS_ENCORE`, `VISITE_NON_DEMARREE`,
  `MOTIF_HORS_RAYON_REQUIS`, `COMMENTAIRE_OBLIGATOIRE`, `DEMONSTRATION_INTERDITE`) ; `PATCH plans/{id}/visites/{id}` accepte aussi `REPORTEE`/`ANNULEE` sur une visite `EN_COURS` ;
  `VisiteDto` s'enrichit (démarrage, clôture, distance, `surPlace`, signalements, sans coordonnées). **Fait neuf publié : `terrain.visite.changed@1`** (état complet, `versionDuFait`,
  déjà au manifeste `terrain`, qui reste inchangé) par une outbox `terrain_evenements_sortants` écrite dans la transaction de la transition ; **le relais Kafka est à porter par le poste 1**
  (patron `ventes`). Collections neuves `terrain_positions` (TTL 90 jours, A-2) et `terrain_evenements_sortants`, index unique partiel « une seule `EN_COURS` par agent » sur `terrain_visites` ;
  paramètres : clé `visite` (rayon 200 m, conservation 90 j, résultats). → **1308** : base `MNV-1307`, rattacher commande et encaissement à une visite `EN_COURS`, poser la vérification des objets liés
  à la clôture. → **consommateurs** : `credit`, IA (`terrain.visite.changed@1`), alerte hors rayon (FR-174, 1309).
- **ANNONCÉ (2026-12-20, STORY-1308, poste 2, avant le code, lot 6 groupe 2) — la commande et l'encaissement d'espèces en visite, la remise de caisse et son écart**
  (fiche `stories/STORY-1308.md`, D-1308-1 → 11) : `prospera-terrain-service`, module `terrain`, **aucune touche à `ventes` ni à `paiement`** (leurs routes existantes suffisent :
  commande du canal `TERRAIN` avec `visiteId`, déclaration `ESPECES` puis validation par `remise`). Routes neuves (droits existants) : `POST /api/v1/terrain/visites/{id}/commandes` et
  `…/encaissements` (le **lien** de la visite, vérifié par lecture chez le propriétaire avec le jeton de l'agent), `POST /terrain/remises`, `GET /terrain/remises`, `GET /terrain/caisse`,
  `POST /terrain/remises/{id}/rapprochement` (valide chez `paiement` avec le jeton du rapprocheur, **sans changer l'écart**), `GET /terrain/equipe/carte` ; la clôture de 1307 gagne
  `COMMANDE_LIEE_REQUISE` / `ENCAISSEMENT_LIE_REQUIS`. L'écart est **calculé** sur les espèces déclarées de la tournée, « remise non saisie » plutôt que 0. **Fait publié :
  `terrain.remise.declaree@1`** (état complet, déjà au manifeste) par l'outbox de 1307, relais Kafka au poste 1. Collections neuves `terrain_liens_de_visite`, `terrain_remises` (plan C13).
  Appels sortants neufs (`VENTES_SERVICE_URL`, `PAIEMENT_SERVICE_URL`) : droits de lecture des agents à confirmer au poste 1. → **1309** : base `MNV-1308`, lire visites, liens, espèces déclarées,
  remises et écart. → **consommateurs** : alerte `ECART_DE_CAISSE`, « non remis » (`notification`).
- **ANNONCÉ (2026-12-20, STORY-1309, poste 2, avant le code, lot 6 groupe 2) — la vue du superviseur : la tournée telle qu'elle s'est passée**
  (fiche `stories/STORY-1309.md`, D-1309-1 → 11) : `prospera-terrain-service`, module `terrain`, **lecture seule sauf un champ** (droit existant `terrain:equipe:consulter`, portée de lecture appliquée par le serveur) : 
  `GET /api/v1/terrain/tournees?date=` (une ligne par agent visible, triée par couverture croissante : planifiées / réalisées / avec commande, conversion, espèces déclarées, écart réel, jours sans remise, kilomètres, 
  clôtures hors rayon avec leur motif, statut et couleurs, alertes `ECART_DE_CAISSE` / `TOURNEE_NON_TENUE` / `CONVERSION_FAIBLE` / `VISITE_HORS_RAYON`, 6 au plus), `GET /terrain/tournees/{commercialId}` (le détail, le relevé d'exécution), 
  `GET /terrain/couverture?du=&au=` (FR-182 : taux de couverture du secteur par commercial et rang, source `reseau.zone` + `pdv.point-de-vente`). La clôture de 1307 gagne `execution: [{ critere, conforme }]` facultatif 
  (`CRITERE_INCONNU`, `CRITERE_EN_DOUBLE`, `RELEVE_EXECUTION_REQUIS`) ; paramètres : clé `tournee` (seuils, couleurs, critères d'exécution). **Aucune collection, aucun droit, aucun fait neuf, aucune touche ailleurs ; manifeste inchangé.** 
  **FR-108 (disponibilité sans quantités) n'est pas codée** : c'est la route `/disponibilite` du module `commande` qui lira `stock`, et `stock` n'existe pas encore. → **groupe D, écran « Tournées »** : appeler ces trois routes. 
  → **poste 1** : alertes poussées (`notification`) = consommateurs de `terrain.visite.changed@1` et `terrain.remise.declaree@1`.
- **ANNONCÉ (2026-12-24, STORY-1329, poste 2, avant le code, lot 7 groupe 2) — le terrain apprend les commerciaux et l'état des tiers, et propose le plan chaque soir**
  (fiche `stories/STORY-1329.md`, D-1329-1 → 14 ; réalise **FR-173** et la part « son compte » de **FR-100**) : `prospera-terrain-service`, module `terrain`, empilée sur `MNV-1309`. **Faits LUS, aucun publié,
  `paiement` et `reseau` non touchés** : `reseau.commercial.changed@1` (état absolu **sans révision** : l'ordre est `occurredAt`, le plus récent gagne ; zone = affectation `MEMBRE` en vigueur,
  `RESPONSABLE` n'en donne pas ; recalculée au jour du plan) → `terrain_commerciaux` (`userId`, `etat`, `affectations`, `faitLe`) ; `paiement.creance.changed@1` (lecture copiée de `recouvrement`,
  source `FACTURE` seule : le `tiersId` d'une facture de `ventes` est le `pointDeVenteId`) → `terrain_creances_lues` (révision la plus haute gagne) puis **`plusAncienneEcheanceLe`** du Tiers dans
  `terrain_etat_des_tiers` (écriture partielle : ni segment, ni réclamation, ni lancement ; révision de l'échéance = somme des révisions des créances du Tiers). **Tâche du soir dans le processus**
  (`PLAN_DU_SOIR_INTERVALLE_MS`, 5 min, `0` la coupe) : par organisation au module `terrain` ACTIF et non expiré, à `soir.heure` (clé de paramètres neuve `soir { active, heure }`, défaut 19:00, heure de Lomé),
  propose le plan du **prochain jour ouvré** (calendrier de 1060) pour chaque agent EN_POSTE avec une zone ; **une proposition par agent et par jour** (identifiant déterministe + index unique,
  trace unique `(organisationId, jour)` dans `terrain_propositions_du_soir`, écrite à la fin) ; auteur **`SYSTEME`**. Groupes Kafka `terrain-service.commerciaux`, `terrain-service.creances`.
  **Manifeste `terrain` amendé** (`consomme` + `paiement.creance.changed@1`), recopié à l'octet. Collections neuves au plan d'effacement C13. Aucune route neuve. → **poste 1** : `docker compose up`, vrai broker
  avec les deux topics, la tâche sur plusieurs instances. → **1330** (conquête) : base `MNV-1329`. Hors story : `pdv.point-de-vente.changed@1` (zones et positions des points de vente), segment / réclamation / lancement.
- **ANNONCÉ (2026-12-24, STORY-1330, poste 2, avant le code, lot 7 groupe 2) — la conquête : les zones non couvertes, le recensement et le carnet de prospects**
  (fiche `stories/STORY-1330.md`, D-1330-1 → 15 ; réalise **FR-76** et **FR-77**) : `prospera-terrain-service`, module `conquete-objectifs`, empilée sur `MNV-1329`. **Faits LUS** (groupe `terrain-service.conquete`) :
  `reseau.noeud.created@1` (zones), `pdv.point-de-vente.changed@1` (contenu attendu `{schemaVersion:1, organisationId, pointDeVenteId, noeudId|null, revision}`, à confirmer par `pdv`), `reseau.commercial.changed@1` (manifeste amendé : `consomme` +
  ce fait, prospera-stories #1857). **Fait PUBLIÉ** (état complet, outbox du module `conquete-objectifs_evenements_sortants`, relais au poste 1) : `conquete-objectifs.prospect.changed@1` (clé `organisationId:prospectId`, téléphone en clair
  pour `pdv` seul, position, `revision` monotone). Zone **non couverte** = aucun commercial `EN_POSTE` affecté `MEMBRE` en vigueur ; **blanche** = en plus aucun point de vente ni prospect ; le module ne crée jamais de zone. Recensement idempotent
  par `Idempotency-Key` ; doublon : même téléphone = refus dur, nom proche + lieu proche (30 m ou même adresse) = signalé et confirmable ; **positions 90 jours** (TTL, jamais dans le dossier, A-2) ; téléphone **masqué** à tout affichage.
  Étapes `RECENSE → QUALIFIE → PREMIER_CONTACT → OFFRE_ENVOYEE` à la main, `PREMIERE_COMMANDE` jamais à la main (1332), `PERDU` et retrait avec motif ; bloqué à 21 jours. Routes sous `/api/v1/conquete-objectifs/` (zones, recensements,
  prospects, parametres). Collections `conquete-objectifs_*` ; **leur plan d'effacement C13 est dû quand les routes C13 du module seront servies**. → **poste 1** : relais Kafka de l'outbox du module, `docker compose up`, broker avec les trois topics.
  → **1331** : base `MNV-1330`. Hors story : proforma à l'offre, tournée, score, carte, coût de desserte.
- **ANNONCÉ (2026-12-24, STORY-1331, poste 2, avant le code) — l'entonnoir de conquête, le goulot et les garde-fous** (fiche `stories/STORY-1331.md`, D-1331-1 → 13 ;
  FR-78, FR-79), `prospera-terrain-service`, module `conquete-objectifs`, sur `MNV-1330`. **Aucun fait neuf ni fait lu neuf.** `conquete-objectifs.prospect.changed@1` gagne
  `plafondPremiereCommandeMineur`, `devise`, `capacitePaiement`, `caEstimeMensuelMineur`, `categorieDePerte`. Routes neuves : `GET entonnoir`, `GET alertes`,
  `POST zones/{id}/desserte`, `POST prospects/{id}/{evaluation,relances,derogations}`, `GET prospects/{id}/garde-fous`. **Rupture avant fusion** : `…/perdu` exige
  `categorie` ; `ENVOYER_OFFRE` refuse sans distance saisie ; `PUT parametres` passe à `conquete-objectifs:parametres:modifier` (manifeste amendé à la source).
  → **B** : ajouter le droit `conquete-objectifs:parametres:modifier` au catalogue de tenant (DG, DIST_ADMIN ; absent de l'annexe B.2, comme
  `terrain:parametres:modifier`). → **D (`ventes`, `commande`)** : à la validation d'une **première** commande d'un point de vente `PROSPECT` à crédit au-dessus du seuil,
  refus `PLAFOND_PREMIERE_COMMANDE`, levée par acompte de 50 % ou validation du DAF avec motif ; prospect `CREDIT_30J` au CA estimé > 2 × le seuil : acompte de 50 % ou DAF.
  Le seuil appartient à `conquete-objectifs` (`GET /conquete-objectifs/parametres`, et le plafond du point de vente que `pdv` pose depuis le fait). → **écran (D)** :
  le formulaire « perdu » demande la catégorie ; la fiche de zone saisit la distance au dépôt.
- **ANNONCÉ (2026-12-19, STORY-1207, poste 2, avant le code, lot 10) — la lecture d'une pièce par le modèle quand l'OCR échoue**
  (fiche `stories/STORY-1207.md`, D-1207-1 → 9) : `prospera-ocr-service` (`document-service`), module neuf `lecture-assistant` :
  `POST /api/v1/piece-extractions/{id}/lecture-assistant` (corps facultatif `{ relancer }`, `TENANT_ADMIN` | `TENANT_USER`, portée du dossier gardée), qui relaie
  **le jeton de l'utilisateur** à `POST /api/v1/ia/{organisationId}/propositions` (capacité `piece/lecture@1` de STORY-1271, ia #24). `200 { etat: PROPOSEE |
  RIEN_A_PROPOSER | INDISPONIBLE | NON_INSTALLE | CAPACITE_BIENTOT, tentative, motif?, phrase, champs[], aConfirmer: true }` ; `404` ; `409 LECTURE_PAR_OCR_REUSSIE` |
  `LECTURE_OCR_EN_COURS`. Sous-document facultatif `lectureAssistant` sur `piece_extractions` ; `champs`, `statut` et `document.piece.extrait@1` **inchangés**.
  Configuration : `IA_SERVICE_URL`, `IA_DELAI_MS`. Additif (aucun renommage, aucun fait, aucun droit, manifeste inchangé). Attend ia #24 pour la preuve réelle. → **A / FE-172** : l'écran « Faire lire par l'assistant » appelle cette route.
- **ANNONCÉ (2026-12-17, FE-171, avant la fusion) — la réimputation en masse garde la famille du compte**
  (`prospera-comptabilite-service` #66, `MNV-171`, dossier `src/automatisation` de D) : `POST …/actions-en-masse/
  reimputation` refuse par écriture `COMPTE_D_UNE_AUTRE_FAMILLE` (`details.ancien`, `details.compte`) quand la ligne
  changée est en 6 ou en 7 et que le compte choisi n'est pas de la même famille (deux chiffres, 60 à 63 ensemble,
  Q-D-67 tranché le 17/12) ; rien n'est écrit. Additif (un code de
  refus de plus, description de `RefusDUneEcritureDto.code`). Aucun droit, aucun fait, manifeste inchangé. D-171-4, Q-D-67.
- **ANNONCÉ (2026-12-17, STORY-1281, poste 2, avant le code, lot 9) — les agents sous mandat** (fiche
  `stories/STORY-1281.md`, « Contrat annoncé », D-1281-1 → 14) : `prospera-ia-service`, module `automatisations`,
  dossier `src/modules/automatisations/agents/`, sous `/api/v1/instance/automatisations/{organisationId}/` :
  `GET types-action`, `GET|POST mandats` (`201 { delivre: true }` ou `200 { delivre: false, motif }` :
  `AUTORITE_NON_FIXEE`, `AUTORITE_INSUFFISANTE`, `CUMUL_DEPASSE` ; `422 TYPE_NON_AUTONOMISABLE`),
  `POST mandats/{id}/revoquer`, `GET interrupteur`, `POST interrupteur/couper|remettre`, `GET autorites`,
  `PUT autorites/{userId}`, `POST executions` (idempotente ; statut `FAITE | DEMANDEE | REFUSEE | EN_FILE`, motif fermé
  D-1281-7), `GET executions`, `POST executions/{id}/annuler`. Écritures : `auteurNom` (« Prénom Nom ») dans le corps.
  Aucun fait Kafka, aucun topic, aucune capacité, aucun fichier d'`ia`. Collections `agents_*` (mémoire sans
  infrastructure). **→ B** : sept droits `automatisations:*` (manifeste, auth), claim `name`, codes v6, référentiel des
  types d'action, faits `ia.execution.*` et `action.*`, export de la portée des dossiers par `public.ts`. **→ A** :
  client généré (FE-192, lot 10) à régénérer depuis `openapi.json` de la PR.

- **ANNONCÉ (2026-12-17, STORY-1282, poste 2, avant le code, lot 10) — les automatisations par règles planifiées** (fiche
  `stories/STORY-1282.md`, « Contrat annoncé », D-1282-1 → 11 ; **corrigé le 17/12 : plus de route de décision**) :
  `prospera-ia-service`, module `automatisations`, dossier `src/modules/automatisations/regles/`, sous
  `/api/v1/instance/automatisations/{organisationId}/` : `GET|POST regles`, `PATCH regles/{id}`,
  `POST regles/{id}/mode|activer|suspendre` (`200 { change: false, motif: 'AUCUN_MANDAT_ACTIF' }`,
  `422 TYPE_NON_AUTONOMISABLE`), `GET arbitrage` (`{ elements (avec `proposition { etat, id? }`), bornes 25 / 100 / 30
  jours / 500 en file, signal }`), `GET declenchements`, `GET journal`. **Retirée : `POST arbitrage/decider`** (la règle de
  la CI `route-ecriture-statut` reste intacte, D-1282-11) : la décision d'un élément arrive par le fait
  `ia.proposition.decidee@1` (`ia/public.ts` : « demandent par le port et décident par le fait »). **Consommé** :
  `ia.proposition.decidee@1` (seul topic, groupe `{clientId}-automatisations-arbitrage`) ; **appelé** : `PortDesPropositions`
  (capacité `cabinet/arbitrage@1` du module `automatisations`). Écritures : `auteurNom` dans le corps. Aucun fait publié,
  aucun nouveau droit. Collections `automatisations_*` (mémoire sans infrastructure) ; file BullMQ `automatisations-regles`,
  job scheduler `balayage` (60 s). Refus de grammaire : `DEMANDE_INVALIDE` (détail `GRAMMAIRE_FERMEE`) tant que B n'a pas
  la v6. **→ B** : déclarer la capacité au catalogue (1248). **→ D (FE-192)** : « accepter / écarter » passe par le module
  qui émet le fait, plus par `ia-service`. **→ A** : client généré de FE-192 à régénérer.

- **ANNONCÉ (2026-12-17, STORY-1288, avant le code, lot 10) — les corrections des lectures** (fiche
  `stories/STORY-1288.md`, « Le contrat ») : `lectureId` et `page` ajoutés, facultatifs, à `document.piece.extrait` et
  `document.profil.extrait` ; `contrat/champs-lus.json` (champs par type de document) ; consommé
  `document.lecture.validee@1` (`lectureId`, `champs[{ champ, valeurRetenue }]`, `valideePar`, `valideeLe`) et
  `PUT /api/v1/lectures/{lectureId}/validation` (jeton de service ; 200 rejeu identique, 409 `LECTURE_DEJA_VALIDEE`,
  404 `LECTURE_INCONNUE`, 400 `CHAMP_INCONNU`) ; publié `document.lecture.corrigee@1` (sans valeurs) ;
  `GET /api/v1/lectures/corrections` (boucle locale), `GET /api/v1/lectures/qualite` (mesure par moteur) ; après Fable (17/12) : `formeJuridiqueTiers` facultatif dans l’envoi, `POST /api/v1/lectures/effacements-tiers`, drapeau `EXPORT_VALEURS_TIERS`. **→ C, → A**
  (envoi), **→ B** (1274, 1275).
- **ANNONCÉ (2026-12-16, STORY-1280, avant le code) — le lettrage proposé** (fiche `stories/STORY-1280.md`, « Contrat »,
  D-1280-1 → 12) : sous `/api/v1/dossiers/{d}/exercices/{e}/lettrages-proposes`, `POST` (`{ tiersId?, fenetreJours? }` ;
  `comptabilite:lettrage:realiser`) → des rapprochements de lignes de tiers validées (provenance `REGLE` — le lettrage
  automatique de B, critère cité — ou `IA`, `comptabilite/lettrage@1`), `prete` et `reserves` (`ECART_A_SOLDER`,
  `LETTRAGE_PARTIEL`), l'état de l'IA (jamais bloquante) ; `GET` (`comptabilite:dossier:consulter`, lecture seule) ;
  `POST /{id}/decision` (`ACCEPTEE | REJETEE` seulement ; accepter lettre par `LettrageService.lettrer`, Q3
  `PROPOSE_PAR_LA_MACHINE` ; 409 `PROPOSITION_DEJA_DECIDEE | _CADUQUE | _EXPIREE`) ; `POST /acceptation-en-lot` (25
  prêtes au plus, tracées une à une, 409 `PROPOSITION_NON_PRETE`). Fait `ia.proposition.decidee@1` (déjà publié par
  1279) pour une proposition de l'IA. Manifeste 0.26.0 : une lecture, C11 `comptabilite/lettrage@1` ; aucun droit, fait
  ni réglage neuf. **→ FE-191** : quatre routes. **→ B** : recopie du manifeste au catalogue.
- **PUBLIÉ (2026-12-17 : comptabilité #63 `9404242`), conforme à l'annonce et à son complément ; ANNONCÉ (2026-12-16, STORY-1279, avant le code) — l'imputation proposée** (fiche `stories/STORY-1279.md`,
  « Contrat », D-1279-1 → 12) : sous `/api/v1/dossiers/{d}/exercices/{e}/imputations-proposees`, `POST` (1 à 50
  écritures du brouillard ; `comptabilite:ecriture:saisir`) → au plus une proposition par ligne à imputer (compte, TVA,
  axe ; provenance `REGLE` — règle du dossier ou du cabinet, mémoire des choix — ou `IA`, `comptabilite/imputation@1`,
  article cité) et l'état de l'IA (jamais bloquante) ; `GET` (`comptabilite:dossier:consulter`, lecture seule) ;
  `POST /{propositionId}/decision` (`ACCEPTEE | MODIFIEE | REJETEE` ; accepter ou modifier impute le compte par
  `BrouillardService.imputer`, l'écriture reste au brouillard ; 409 `PROPOSITION_DEJA_DECIDEE | _CADUQUE | _EXPIREE`).
  **Fait publié** `ia.proposition.decidee@1` (contrat de B, copie épinglée) pour une proposition de l'IA. Manifeste
  0.25.0 : une lecture, un fait publié, C11 `ia.capacites` ; aucun droit neuf. **→ A (FE-191)** : l'écran lit ces
  trois routes (types de l'`openapi.json` de `origin/dev` après la fusion). **→ B** : recopie du manifeste au
  catalogue ; le droit IA des rôles du cabinet dans le jeton (avec 1248).
  **COMPLÉMENT ANNONCÉ (2026-12-16, avant le code, choix du PO tranchés par Fable, D-1279-13 → 15)** : `Proposition`
  gagne `prete` (critères factuels, aucun seuil de confiance) et `reserves` (`REGLE_EN_ESSAI_CONTREDITE` : une règle à
  l'essai contredite → « à relire »), `decision.enLot` ; une quatrième route `POST …/imputations-proposees/
  acceptation-en-lot` (`comptabilite:ecriture:saisir` ; 25 propositions **prêtes** au plus, même dossier et exercice,
  chacune décidée et tracée une à une « acceptée en lot », son fait pour l'IA ; 409 `PROPOSITION_NON_PRETE`). Accepter
  ne valide jamais. **→ A (FE-191)** : quatre routes, `prete` et `reserves` pour « prête » / « à relire ».
- **PUBLIÉ (2026-12-09 : cabinet #13 `442cfa8`), conforme à l'annonce ; ANNONCÉ (2026-12-09, STORY-1184 partie 2, avant la fusion) — la proposition d'un prospect** (fiche
  `stories/STORY-1184.md`, « Contrat — partie 2 », D-1184-14 → 21) : sous `/api/v1/cabinet/prospects/{id}`,
  `POST|PUT /proposition` (`missions:mission:preparer` ; `signataire` facultatif : la personne à contacter, sinon 400
  `SIGNATAIRE_A_DEMANDER`), `POST /proposition/envoi|lien|lien/annulation|signature` (`missions:mission:envoyer`),
  `GET /proposition/lettre` (`missions:mission:consulter`), dans la portée du prospect. `Prospect.proposition` (mission,
  prix HT et TTC par période, lettre, lien `ACTIF|EXPIRE|ANNULE`, dossier) et prochaine action **déduite** de la mission
  (FE-175 écart 5) ; perdu : 409 `LETTRE_SIGNEE` si signée, sinon lien annulé ; reprise d'une mission vivante →
  `PROPOSITION`. L'ouverture du dossier rattache la mission signée (`rattacherAuDossier`, `missions.mission.signee@1`
  chez C) et rend `rattachement: FAIT | A_REFAIRE` (refait par l'appel suivant). Manifeste 0.7.0 → B (recopie). → A
  (FE-175) : information.
- **PUBLIÉ (2026-12-09 : comptabilité #60 `ec80295`), conforme à l'annonce ; ANNONCÉ (2026-12-09, STORY-1206, avant le code) — les écritures récurrentes du dossier** (fiche
  `stories/STORY-1206.md`, « Contrat », D-1206-1 → 12) : modèles sous `/api/v1/dossiers/{d}/ecritures-recurrentes`
  (`GET`, `GET /{modeleId}` sous `comptabilite:dossier:consulter` ; `POST`, `PATCH /{modeleId}`, `POST /{modeleId}/
  suspension|reprise|arret` sous `comptabilite:ecriture:saisir`) ; nature `FIXE` (lignes équilibrées) ou `EMPRUNT`
  (capital, taux en points de base, durée, mensualité facultative : échéancier calculé, capital et intérêts séparés) ;
  `periodicite` MENSUELLE|TRIMESTRIELLE|ANNUELLE, `jour`, `debut`, `fin?` (`AAAA-MM`), `pieceId` vérifiée.
  Passage du planificateur `POST /api/v1/dossiers/{d}/exercices/{e}/ecritures-recurrentes/propositions` (jeton du
  membre, au plus 100) → `{ proposees, refusees, dejaFaites, reprises, restantes, complete, interrompu?, propositions }` ;
  une proposition par modèle et par mois (index unique, réservée avant la saisie de B, reprise sans doublon) ;
  `PERIODE_CLOSE` de B gardée sur la proposition `REFUSEE`, jamais rejouée seule ; `POST …/{modeleId}/propositions/
  {periode}` `{ reporter? }` : nouvel essai, ou report au `premierJourOuvert` avec `dateDOrigine`. Refus neufs de D :
  404 `MODELE_INTROUVABLE`, `PROPOSITION_INTROUVABLE` ; 409 `MODELE_ARRETE`, `PROPOSITION_EN_COURS` ; 422
  `FIN_AVANT_DEBUT`, `EMPRUNT_INCOHERENT`, `MODELES_TROP_NOMBREUX`, `REPORT_SANS_OBJET`. Origine `RECURRENTE` (1151).
  Manifeste 0.24.0 → B (recopie). → A (FE-172) : information.
- **ANNONCÉ (2026-12-08, STORY-1184 partie 1, avant le code) — les prospects du cabinet** (fiche `stories/STORY-1184.md`,
  « Contrat », D-1184-1 → 13) : sous `/api/v1/cabinet`, garde de `missions` ; `GET /prospects?etape&responsable`
  (compteurs des cinq étapes, `aFaire`, liste), `GET /prospects/{id}`, `POST /prospects { nom, telephone }`, `PATCH
  /prospects/{id}` (fiche, origine), `POST /prospects/{id}/rendez-vous|relance|prochaine-action|perdu|reprise`
  (`missions:prospect:gerer` : les siens ; `superviser` : tous) ; `POST /prospects/{id}/dossier { formeJuridique,
  typeEntite, pays?, qualiteSignataire? }` (`missions:prospect:superviser`) : exige la lettre signée (partie 2 ; d'ici là
  409 `LETTRE_NON_SIGNEE`), appelle `POST /api/v1/dossiers` de dossier-service avec le jeton de l'associé puis
  l'affectation au responsable ; prospect `GAGNE` + `dossierId`, idempotent. Refus 409 `PROSPECT_EN_DOUBLE`,
  `DEJA_CLIENT`, `TRANSITION_INTERDITE`, `PROSPECT_GAGNE`, `OUVERTURE_EN_COURS`, 503 `DOSSIER_SERVICE_INDISPONIBLE`,
  refus de dossier-service relayés. Aucun fait. Manifeste `missions` 0.6.0 → B (recopie). → A (FE-175) : information.
  Partie 2 (proposition = mission de 1089 par `ProspectEnPortee`, D-1089-29 → 34) après le SHA de C.

- **PUBLIÉ (2026-12-08 : comptabilité #59 `6eb2eb3`), conforme à l'annonce ; ANNONCÉ (2026-12-08, STORY-1205, avant le code) — les actions en masse dans le brouillard** (fiche
  `stories/STORY-1205.md`, « Contrat », D-1205-1 → 12) : neuf `POST /api/v1/dossiers/{d}/exercices/{e}/actions-en-masse/
  validation` (`comptabilite:ecriture:valider`), `…/reimputation` et `…/suppression` (`comptabilite:ecriture:saisir`) ;
  corps `{ ecritureIds[1..200] }` (+ `compte` pour la réimputation) → 200 `{ actionEnMasse, geste, compte?, demandees,
  appliquees, sansEffet, refusees, nonTraitees, complete, interrompue?, resultats[{ ecritureId, numeroProvisoire?,
  dateEcriture?, issue: APPLIQUEE | SANS_EFFET | REFUSEE | INTERROMPUE | NON_TRAITEE, numero?, ligne?, ancien?, refus? }] }`.
  Chaque écriture passe par le service unitaire de B (ses refus, dont `PERIODE_CLOSE` et `premierJourOuvert`) ; codes
  neufs de D : `ECRITURE_CALCULEE`, `LIGNE_A_REIMPUTER_INTROUVABLE`, `LIGNE_A_REIMPUTER_AMBIGUE`. Piste : la ligne du
  geste unitaire porte `donnees.actionEnMasse` (→ B). Aucun fait, aucun droit, manifeste inchangé. → A (FE-171) :
  information ; le report au mois ouvert reste la correction unitaire (D-1205-11).
- **PUBLIÉ (2026-12-08 : cabinet-service #8 `685ec41`), conforme à l'annonce, sauf `manquants` = `{ taux }` (une liste au lieu de deux) ; ANNONCÉ (2026-12-08, STORY-1183, avant le code) — la rentabilité** (fiche `stories/STORY-1183.md`, « Contrat »,
  D-1183-1 → 12) : sous `/api/v1/cabinet`, garde de `missions` ; `GET /rentabilite?du=AAAA-MM&au=AAAA-MM`
  (`missions:catalogue:gerer`, lecture seule) → `totaux`, `parDossier[]` (et `missions[]` par chaîne, `budgetMinutes`),
  `parCollaborateur[]`, `parMois[]` (`FACTURE` | `PAS_ENCORE_FACTURE`), chacun `{ facture, encaisse, minutes,
  nonValideMinutes, valorise, marge, margePct }` ; `constats` (déficitaires, plus rentable, temps validé à facturer et
  marge après) ; `manquants` (coûts, taux facturés). Facturé = HT émis − avoirs (C) ; encaissé = `EncaissementsHtService`
  (C, D-1226-4) ; valorisé au coût de l'heure du jour (1182). Aucun droit neuf, aucun fait publié ; manifeste
  `missions` 0.5.0 (lectures + 1).
- **PUBLIÉ (2026-12-08 : comptabilité #56 `7112f0a`), conforme à l'annonce sauf `comptesAbsents[].regles` dans l'aperçu seulement ; ANNONCÉ (2026-12-08, STORY-1204, avant le code) — les règles s'appliquent aux écritures proposées** (fiche
  `stories/STORY-1204.md`, « Contrat », D-1204-1 → 11) : neuf `POST /api/v1/dossiers/{d}/regles-d-affectation/{numero}/essai`
  (règle du dossier ou du cabinet de son référentiel ; droit `comptabilite:dossier:consulter`) → 200 `{ regle, du, au,
  ecrituresLues, lignesLues, tronque, auPlanDuDossier, refus?, concernees, gagnees, changees, depassees, nonAppliquees,
  exemples[] }` sur six mois d'écritures (2 000 au plus) ; `POST …/{numero}/activer` → **409 `ESSAI_REQUIS`** sans essai
  de la version courante ; `VueDeRegle.dernierEssai?` ; import (1173) : `comptesAbsents[].regles[]` `{ numero, version,
  portee, compte, lignes }`. Service exporté `AffectationParLesReglesService.proposer` → `{ compte, tva?, compteDeTva?, axe?,
  regle, source: { origine: REGLE_DOSSIER | REGLE_CABINET, regle, version } }`. Aucun fait, aucun droit, manifeste
  inchangé. **→ B** : le lot de factures l'appelle avant la mémoire (« Demandes »). → A (FE-169, FE-170) : information.
- **PUBLIÉ (2026-12-08 : comptabilité #55 `1750ad6`, auth #69 `3dd7995`), conforme à l'annonce ; ANNONCÉ (2026-12-08, STORY-1203, avant le code) — les règles d'affectation du cabinet** (fiche `stories/STORY-1203.md`,
  « Contrat », D-1203-1 → 13) : sous `/api/v1/cabinet/regles-d-affectation` (droit `comptabilite:regle-cabinet:gerer`,
  associé) et `/api/v1/dossiers/{d}/regles-d-affectation` (droit `comptabilite:regle:gerer`, associé et collaborateur) :
  `GET` (liste ; celle du dossier rend aussi les règles du cabinet de son référentiel, `auPlanDuDossier` et le refus),
  `GET /{numero}` (la règle et ses versions), `POST` `{ si, alors, priorite?, referentiel (cabinet) }` → 201
  `A_ESSAYER`, `PUT /{numero}` (version suivante, remise à `A_ESSAYER`), `POST /{numero}/activer|desactiver|priorite`.
  `si` : `sens`, `tiers[]`, `libelle[]`, `montantMin`, `montantMax` ; `alors` : `compte`, `tva?`, `compteDeTva?`, `axe?`.
  Ordre total : dossier puis cabinet, rang unique par portée. Refus 422 `REGLE_SANS_CONDITION`, `FOURCHETTE_INVERSEE`,
  `TVA_INCOHERENTE`, `MOTIF_VIDE`, `PRIORITE_HORS_BORNES`, `REGLES_TROP_NOMBREUSES` et ceux du plan de B ; 404
  `REGLE_INTROUVABLE`. Aucun fait. Manifeste `comptabilite` 0.23.0 → B (recopie au catalogue). → A (FE-170) : information.
- **PUBLIÉ (2026-12-08 : cabinet-service #6 `a95f129`), conforme à l'annonce, sauf : totaux des seules missions marquées, refus de plus 503 `FACTURE_AU_TEMPS_INTERROMPUE` ; ANNONCÉ (2026-12-08, STORY-1182, avant le code) — la facture au temps passé** (fiche `stories/STORY-1182.md`,
  « Contrat », D-1182-1 → 10) : sous `/api/v1/cabinet`, garde de `missions` ; `GET /temps/a-facturer?mois=AAAA-MM`
  et `POST /dossiers/{d}/missions/{m}/factures-temps { mois }` (`missions:facture:emettre`) : le temps validé du mois
  d'une mission marquée devient un brouillon de facture d'honoraires de 1090 (`preparerBrouillon`, origine `TEMPS`,
  série `HON-` unique ; une ligne par collaborateur, quantité 1, HT = arrondi(minutes × taux ÷ 60)) ; un temps n'entre
  que dans une facture (409 `TEMPS_DEJA_FACTURE`), un brouillon supprimé le libère, une facture émise jamais ;
  `GET|PUT /temps/taux` et `PUT /dossiers/{d}/missions/{m}/facturation-temps { actif }` (`missions:catalogue:gerer`).
  Aucun droit neuf, aucun fait publié ; manifeste `missions` 0.4.0 (lectures + 2).
- **PUBLIÉ (2026-12-08 : ventes #23 `41351fa`), conforme à l'annonce ; ANNONCÉ (2026-12-08, STORY-1189, avant le code) — les ventes de la PME portent son dossier** (fiche
  `stories/STORY-1189.md`, « Contrat », D-1189-1 → 7, Q-D-55 ; contrat de 1143 de B) : chaque facture émise de la PME
  publie `facturation.facture.emise@1` dans la transaction de son numéro, avec les ajouts **facultatifs** `dossierId`,
  `client { nom, nif }`, `lignes[]` (`articleId: null`, `nature`) et `tva[]` ; `tiersId` `pme:<clientCle>`,
  `commandeId` et `livraisonId` `null`. `facturation.avoir.emis@1` : mêmes ajouts au schéma (la PME n'a pas encore
  d'avoir). **Règle** : un fait qui porte `dossierId` est la vente d'une PME cliente du cabinet — ni Créance, ni
  engagement, ni chiffre d'affaires de l'organisation. `PUT /api/v1/facturation/pme/{dossierId}` + `natureDesVentes`
  (une des sept natures du compte 70, ou `null`). **→ B** : `paiement` écarte ces faits ; recopie à l'octet des deux
  schémas (`contrat/consommes/` de la comptabilité).
- **PUBLIÉ (2026-12-08 : cabinet-service #5 `b55f5ed`, auth #68 `96c37f5`), conforme à l'annonce sauf `pourcentage` arrondi au plus proche (D-1181-10 amendé) ; ANNONCÉ (2026-12-08, STORY-1181, avant le code) — le temps passé du cabinet** (fiche `stories/STORY-1181.md`,
  « Contrat », D-1181-1 → 13, Q-D-54) : sous `/api/v1/cabinet`, garde de `missions` ; lectures `GET /temps?semaine=`,
  `GET /temps/habitudes`, `GET /temps/equipe` (`missions:temps:valider`), `GET /dossiers/{d}/missions/{m}/temps`
  (budget, consommé, part non validée, restant, alerte, par membre) ; écritures `missions:temps:saisir` (`POST /temps`,
  `PATCH|DELETE /temps/{id}`, chrono `POST /temps/chrono`, `/chrono/arret`, `DELETE /temps/chrono`, `PUT /temps/habitudes`,
  `POST /temps/semaines/{s}/reprise|envoi|reouverture`) et `missions:temps:valider` (`POST /temps/semaines/validation`).
  Droits neufs `missions:temps:saisir` (associé, collaborateur, TENANT_ADMIN, TENANT_USER) et `missions:temps:valider`
  (associé, TENANT_ADMIN), hors du jeton : auth (prêt de B), PR à part. Aucun fait publié ; `TempsModule` exporte
  `TempsService` pour 1182 et 1183.
- **PUBLIÉ (2026-12-07 : notification #105 `f983527`), conforme à l'annonce ; ANNONCÉ (2026-12-07, demande de C — STORY-1211, plan §6) — `notification` consomme `paiement.abonnement.prolonge@1`**
  (schéma fermé de paiement, `dev` `010c0e5`, paiement #133 ; D-1211-9 de C) : groupe `notification-parrainage` ; le
  cabinet prévenu est `organisationAbonnee` (ses associés `TENANT_ADMIN` actifs ; l'`orgId` du fait, la plateforme,
  n'est que la clé de partition) ; cloche et e-mail, `fr` ; trois modèles système `parrainage-parrain-prolonge`
  (filleul, mois, echeance), `parrainage-parrain-plafond-atteint` (`mois < moisPrevus`), `parrainage-filleul-prolonge`
  (echeance) ; le filleul nommé par l'annuaire local `org_profils` (« nom non connu » sinon) ; clé
  `prolongation:<origine>:<reference>` ; péremption 72 h. Aucune route, aucun droit, aucune publication.
- **PUBLIÉ (2026-12-07 : ventes #22 `0432d8c`), conforme à l'annonce ; ANNONCÉ (2026-12-02, STORY-1188, avant le code) — les relances des factures impayées de la PME** (fiche
  `stories/STORY-1188.md`, « Contrat », D-1188-1 → 13, Q-D-53) : sous `/api/v1/facturation/pme/{dossierId}`, ouvertes
  au client, toutes `facturation:facture:emettre` : `POST /factures/{id}/envoi` (SMS et e-mail avec le lien de la
  facture) ; `GET|POST /factures/{id}/paiements` (`Idempotency-Key` ; sans montant : le reste) ; `GET|POST
  /factures/{id}/relances` (une manuelle par jour) ; `GET|PUT /relances` (calendrier : AVANT, ECHEANCE, APRES_1 → 3,
  canaux, modalités de paiement) ; `PUT /relances/clients/{clientCle}` ; `GET /impayes` (« Qui me doit de l'argent »).
  Public : `GET /api/v1/facturation/factures-publiques/{jeton}` (un lien par facture, pour sa vie). Facture de la PME
  `+ payeMineur`, `resteDuMineur`, `statutDeReglement`, `soldeeLe`, `envoyeeLe`, `clientCle`, `client.email`
  facultatif. Planificateur horaire (`FACTURATION_RELANCES_INTERVALLE_MS`) ; une relance par facture et par étape (clé
  unique). `notification` : modèles `facturation-facture-lien` et `facturation-facture-relance` (SMS et e-mail, porteurs
  de secret, appelant `ventes-service`). Aucun fait, aucun droit neuf, manifeste inchangé.
- **PUBLIÉ (2026-12-02 : ventes #21 `99beb36`), conforme à l'annonce ; ANNONCÉ (2026-12-02, STORY-1187, avant le code) — les factures récurrentes de la PME** (fiche `stories/STORY-1187.md`,
  « Contrat », D-1187-1 → 12) : sous `/api/v1/facturation/pme/{dossierId}`, ouvertes au client, toutes
  `facturation:facture:emettre` : `POST /modeles-recurrents` (`{ factureSourceId? | client, lignes, periodicite: MENSUELLE
  | TRIMESTRIELLE | ANNUELLE, premiereEcheance?, finLe?, mode?: BROUILLON | EMISE }`), `GET /modeles-recurrents`, `GET
  /modeles-recurrents/{id}` (+ les 24 dernières échéances traitées), `POST …/{id}/suspension`, `…/reprise`, `…/arret` ;
  `GET /brouillons`, `GET`, `PUT`, `DELETE /brouillons/{id}`, `POST /brouillons/{id}/emission` (`Idempotency-Key` ;
  numéro `FAC-` de la série de la PME à l'émission). Planificateur horaire (`FACTURATION_RECURRENTES_INTERVALLE_MS`) ;
  une échéance traitée une fois (clé unique `(modèle, échéance)`). Vue de la PME `+ recurrentesActives`,
  `brouillonsARelire` ; facture de la PME `+ brouillonId`, `modeleId`, `echeanceDuModele`. Refus nommés dans la fiche
  (`MODELE_*`, `BROUILLON_*`). Aucun fait, aucun droit neuf, manifeste inchangé.
- **PUBLIÉ (2026-12-02 : dossier #68 `b9156e3`), conforme à l'annonce ; ANNONCÉ (2026-12-02, demande 3 de C — STORY-1089, avant la fusion)** — `dossier-service` **consomme**
  `missions.mission.signee@1` (schéma `contrat/schemas/missions.mission.signee.json` de `prospera-cabinet-service`,
  inchangé) et écrit au journal du dossier **une entrée neuve `MISSION_SIGNEE`** (libellé « Lettre de mission
  signée »), une par mission (`missionId`), auteur `SYSTEME` (`systeme: true`), `le` = l'heure d'enregistrement ;
  `details` : `missionId`, `chaineId`, `version`, `mode` (`SCAN` | `LIEN`), `signeeLe`, `empreinteLettre`,
  `empreinteLettreSignee`, `signataire` { `nom`, `fonction` }, `eventId`. `MANDAT_ATTESTE` inchangé. Lecture :
  routes du journal existantes (`GET …/dossiers/{id}/journal`, `?type=MISSION_SIGNEE`, fil d'activité), rien de neuf.
  **Pour A** (FE-144 point 2) : un type de plus dans l'énumération du journal (OpenAPI vivant de `dossier-service`).
- **PUBLIÉ (2026-12-02 : ventes #19 `bfec2c2`, notification #103 `9aa4b43`, auth #65 `ac39c83`), conforme à l'annonce (de plus : `409 MENTION_OBLIGATOIRE_MANQUANTE` à l'envoi, D-1186-12 ; `ACCEPTATION_INVALIDE` en 422) ; ANNONCÉ (2026-12-02, STORY-1186, avant le code) — le devis et la proforma de la PME, acceptés en ligne, convertis
  en facture** (fiche `stories/STORY-1186.md`, « Contrat », D-1186-1 → 11) : sous `/api/v1/facturation/pme/{dossierId}`,
  ouvertes au client : `POST /devis` (brouillon sans numéro, `{ type: DEVIS | PROFORMA, client, lignes, validiteJours? }`),
  `PUT` et `DELETE /devis/{id}` (brouillon seul), `GET /devis`, `GET /devis/{id}`, `POST /devis/{id}/envoi` (numéro
  `DEV-` ou `PRO-` de la série de la PME, lien de 7 jours, SMS ; rend l'adresse du lien une fois), `POST /devis/{id}/liens`
  (remplace le lien), `POST /devis/{id}/annulation`, tous `facturation:proforma:gerer` ; `POST /devis/{id}/facture`
  (`facturation:facture:emettre`, `Idempotency-Key` ; un devis accepté, une seule fois). Routes publiques
  `/api/v1/facturation/devis-publics/{jeton}` : `GET`, `POST /code`, `POST /acceptation` `{ code, nom }`, `POST /refus`
  `{ motif? }`. Vue de la PME `+ devisEnAttente`, `devisATransformer` ; facture de la PME `+ devisId`, `devisNumero`.
  Refus nommés dans la fiche (`DEVIS_*`, `LIEN_*`, `CODE_*`, `CODES_EPUISES`, `TELEPHONE_DU_CLIENT_MANQUANT`,
  `ENVOI_DU_CODE_INDISPONIBLE`). Droit (auth, prêté) : `CLIENT_DIRIGEANT` ← `facturation:proforma:gerer` (hors jeton).
  `notification` : appelant `ventes-service`, modèles SMS `facturation-devis-lien` et `facturation-devis-code`, porteurs
  de secret. Aucun fait neuf ni changé.
- **PUBLIÉ (2026-12-02 : ventes #18 `62e77ef`, auth #61 `61a3437`), conforme à l'annonce (de plus : `400 FACTURE_PME_INVALIDE`, `OUVERTURE_INVALIDE`, `503 FICHE_DU_DOSSIER_INDISPONIBLE` — la fiche légale lue chez `dossier-service`, D-1185-11 ; `facturation:parametres:modifier` à l'associé) ; ANNONCÉ (2026-12-02, STORY-1185, avant le code) — la facturation de la PME cliente, installée par le moteur**
  (fiche `stories/STORY-1185.md`, « Contrat », D-1185-1 → 10) : manifeste `facturation` 1.3.0 sans dépendance dure ;
  sous `/api/v1/facturation/pme/{dossierId}` : `PUT` (ouvrir pour une PME, associé, `facturation:numerotation:administrer` ;
  `{ dernierNumero?, delaiDeReglementJours?, regimeFiscal? }`), `GET` (état, ouvert au client), `POST /factures`
  (`Idempotency-Key`, lignes libres, ouvert au client, `facturation:facture:emettre`), `GET /factures`,
  `GET /factures/{id}` ; refus `404 FACTURATION_PME_INCONNUE`, `DOSSIER_CLIENT_INCONNU`, `FACTURE_INCONNUE`, `409
  FACTURATION_PME_NON_OUVERTE`, `MENTION_OBLIGATOIRE_MANQUANTE`, `SERIE_DEJA_ENTAMEE`, `CLE_REUTILISEE_AVEC_AUTRE_CHARGE`,
  `422 TAUX_DE_TVA_HORS_BAREME`, `PAYS_SANS_BAREME_DE_TVA`, `NUMERO_HORS_FORMAT`. Vérifications C13 servies : `POST
  /instance/facturation/{organisationId}/verifications/{code}` (`MOTEUR`). Droits (auth, prêté) : `CLIENT_DIRIGEANT` ←
  `facturation:facture:emettre`, `facturation:facture:consulter` ; `CAB_ASSOCIE` ← `facturation:numerotation:administrer`,
  `facturation:facture:consulter` ; `CAB_COLLABORATEUR` ← `facturation:facture:consulter`. Aucun fait neuf ni changé.
- **PUBLIÉ (2026-12-02 : comptabilité #40 `f3db4eb`), conforme à l'annonce (origine passée à la saisie de B, D-1173-11 révisée) ; ANNONCÉ (2026-12-02, STORY-1173, avant le code) — l'import d'écritures** (fiche `stories/STORY-1173.md`, « Contrat »,
  D-1173-1 → 14) : sous `/api/v1/dossiers/{d}` : `GET /imports/ecritures/format`, `GET /imports/ecritures/modele`
  (CSV documenté `prospera-ecritures-a-importer` 1.0.0) ; `POST /exercices/{e}/imports/ecritures/apercu` (multipart
  `fichier`, `pieceId?`, `decisions?` `{ remplacer?: [{ de, vers }], reporter? }`, rien d'écrit) ; `POST
  /exercices/{e}/imports/ecritures` (201 ; 200 `dejaImporte` ; 422 `IMPORT_REFUSE` avec `problemes[]` { enregistrement,
  colonne, code, message } ; 409 `FICHIER_EXPORTE_PAR_CE_DOSSIER`, `IMPORT_EN_COURS`) ; `GET /exercices/{e}/imports/ecritures`
  et `/{importId}`. Droit neuf `comptabilite:ecritures:importer` (associé et collaborateur). Écritures : brouillards
  d'origine `IMPORT`. Aucun fait.

- **PUBLIÉ (2026-12-02 : admin-panel #49 `6025df8`, notification #101 `f02de57`), conforme à l'annonce (de plus : `X-Forwarded-For` relayé aux services, D-1179-12) ; ANNONCÉ (2026-12-01, STORY-1179, avant le code) — l'API mobile de la PME** (fiche `stories/STORY-1179.md`, D-1179-1 → 11) :
  BFF `/api/v1/espace-client/…`, jeton du membre client seul (audience `espace-client`) : `GET /dossiers`,
  `GET /dossiers/{id}` (projetés : ni responsable, ni contributeurs, ni version, ni archivage), `GET /demandes`,
  `GET|POST /pieces` (multipart en flux, 20 Mio de transport), `PUT|DELETE /pieces/{id}/ligne`, `GET /fils`,
  `GET /fils/{f}`, `POST /commentaires`, `POST /fils/{f}/lecture`, `GET /notifications`, `GET /notifications/compteur`,
  `POST /notifications/{id}/lu` ; réponses de `document-service` et de `notification` relayées telles quelles (codes
  compris), 5xx ou coupure → `503 SERVICE_INDISPONIBLE` ; limite de débit 120 / min par membre, 20 téléversements / min,
  600 / min par IP → `429 TROP_DE_REQUETES` (`Retry-After`, `details.limite`) ; contrat OpenAPI dédié
  `/api/docs/espace-client-json` (D-L8-7). `notification` : `GET /cloche`, `GET /cloche/compteur`, `POST /cloche/{id}/lu`
  ouverts à l'audience `espace-client` (destinataire du jeton) ; toute autre route `403 ESPACE_CLIENT_HORS_PORTEE`.
  **→ A** (information) : FE-168 génère ses types depuis ce document ; la session (activation, connexion, second
  facteur) reste aux routes d'`auth-service` (D-1179-9).

- **PUBLIÉ (2026-12-01 : ocr #51 `16af99a`, notification #100 `78f9bef`), conforme à l'annonce (liste du fil : `liste` ; mention sans variable) ; ANNONCÉ (2026-12-01, STORY-1178, avant le code) — les commentaires** (fiche `stories/STORY-1178.md`, D-1178-1 → 15) :
  routes `document-service` `GET /api/v1/dossiers/{d}/fils`, `GET …/fils/{f}`, `POST /api/v1/dossiers/{d}/commentaires`
  (`{ objet { type PIECE | DEMANDE | ECRITURE, id, exerciceId? }, texte 1–2 000, mentions 0–10 }`), `POST …/fils/{f}/lecture`
  et leurs sœurs du client `/api/v1/espace-client/fils…`, `/espace-client/commentaires` (jamais un fil d'écriture) ;
  fait v1 `document.commentaire.mentionne` (`organisationId`, `dossierId`, `filId`, `commentaireId`, `objetType`,
  `auteurId`, `mentionnes`, `collaborateurs`, `porteeClient`, `deposantId?` ; jamais le texte ni un nom) consommé par
  `notification` (groupe `notification-commentaires`, modèle `commentaire-mention`) ; l'écriture se lit chez la
  comptabilité par `GET /api/v1/dossiers/{d}/exercices/{e}/ecritures/{id}` avec le jeton du membre (**→ B, pour
  information** : rien ne change chez B). Manifeste `notification` 1.3.0 : **→ B** recopie au catalogue à la fusion.

- **PUBLIÉ (2026-12-01 : ocr #49 `844450c`, notification #98 `6ed0c01`, auth #58 `776b295`), conforme à l'annonce ; ANNONCÉ (2026-12-01, STORY-1177, avant le code) — les relances de la demande de pièces** (fiche
  `stories/STORY-1177.md`, D-1177-6 → 12) : faits v1 `document.demande-de-pieces.creee` (`organisationId`, `dossierId`,
  `demandeId`, `echeance`, `attendues`) et `document.demande-de-pieces.relancee` (+ `recues`, `mode` AUTO | MANUELLE,
  `rang`, `jour`, `joursAvantEcheance`), sans motif, libellé, nom ni coordonnée ; routes `GET|PUT
  /api/v1/demandes-de-pieces/regle-de-relance` (PUT : associé ; `{ avantJours 0–30 | null, apresJours 0–30,
  intervalleJours 1–30, relancesMax 0–10 }`, défauts 3, 2, 7, 3) et `POST /api/v1/dossiers/{d}/demandes-de-pieces/{id}/relance`
  (`409 DEMANDE_FERMEE`, `409 RELANCE_DEJA_FAITE`) ; vue de la demande + `relances { faites, derniere?, prochaine? }`
  (ajout) ; `auth-service` : `GET /api/v1/interne/acces-client/destinataires?organisationId=&dossierId=` →
  `{ destinataires: [{ userId, role, telephone? }] }` (secret de `notification`) ; modèles système
  `demande-de-pieces-a-deposer`, `demande-de-pieces-relance`, `demande-de-pieces-en-retard` (in-app, email, sms ; fr, en).
  Pour 1179 (BFF) : la règle, la relance manuelle et la vue s'appellent telles quelles ; la cloche du client reste à
  ouvrir à l'audience `espace-client` (D-1177-14).

- **PUBLIÉ (2026-12-01, prospera-ocr-service#48, `dev` `95a9466`) conforme à l'annonce amendée (D-1213-14 → 17) ; ANNONCÉ (2026-12-01, STORY-1213, avant le code) — le rangement des documents du dossier de financement**
  (`document-service`, hors de `ged` ; demande de C, D-1104-14 et 15). Fiche `stories/STORY-1213.md`, D-1213-1 → 12.
  Routes de **service** (jeton de service seulement : tout jeton d'utilisateur, du cabinet ou d'un client, `401
  JETON_DE_SERVICE_REQUIS`), sous `/api/v1/service/organisations/{o}/dossiers/{d}/fichiers` :
  - `POST` (octets bruts en flux, `application/octet-stream` ; `?cible=&cibleId=&origine=` neutres, dont `GENERE` du plan de trésorerie de 1110 ; `X-Nom-Fichier`,
    `Idempotency-Key` facultatifs) → `201 FichierRange` (`200` : même clé, mêmes octets) ; PDF, JPEG, PNG, DOCX, XLSX
    (type réel) ; 20 Mio au plus (`413 FICHIER_TROP_VOLUMINEUX`) ; envoi coupé : `400 ENVOI_INTERROMPU`, rien d'écrit ;
    `409 CLE_DEJA_EMPLOYEE`, `415 FORMAT_NON_PRIS_EN_CHARGE`, `404 DOSSIER_INTROUVABLE`.
  - `GET …/{ref}` (la référence), `GET …/{ref}/contenu` (octets à l'identique, `X-Empreinte-Sha256` ; `410
    FICHIER_RETIRE`), `GET …/{ref}/apercu` (`{ mode: PDF | IMAGE, url, expireLe, pages: null }`, URL signée 300 s ;
    DOCX et XLSX convertis en PDF ; `422 APERCU_INDISPONIBLE`, `details.raison` `CONVERSION_NON_SERVIE` |
    `CONVERSION_ECHOUEE`), `DELETE …/{ref}` (`204`, idempotent : octets effacés, trace `RETIRE` gardée).
  - `FichierRange` = `{ ref, organisationId, dossierId, appelant, cible, cibleId, nom, mime, taille, empreinteSha256,
    rangeLe, statut (RANGE | RETIRE), retireLe }` (et `origine`). L'aperçu `TABLEAU` d'un tableur généré reste à bilan (D-1213-13). Hors portée (autre organisation, autre dossier, autre appelant) : `404
    FICHIER_INTROUVABLE`, corps identique à l'inconnue.
  - **Pour C** : l'adaptateur derrière `EntrepotDeFichiers` (`ranger` → `POST`, `lire` → `GET …/contenu`, `404`/`410`
    → `null`, `retirer` → `DELETE`) et la reprise des octets déjà rangés (D-1213-12 : `Idempotency-Key:
    bilan-fichier:<fichierId>`, empreinte comparée) ; le contrat de bilan ne change pas. **Relu par C le 01/12 : d'accord, quatre remarques intégrées** (amendement avant le code, D-1213-14 → 17) : route `GET …/{ref}/apercu/contenu` (les octets du PDF à afficher, pour bilan qui relaie sous session) ; conversions simultanées (même fichier : la même conversion ; autre fichier : 60 s d'attente au plus, sinon `503 CONVERSION_OCCUPEE`, `Retry-After: 30`) ; dossier vérifié au seul rangement (lire, aperçu, retrait servis pour un dossier archivé ; dossier pas encore projeté : `404`, rejouer avec la même clé) ; clé rejouée sur une référence retirée : `409 CLE_DEJA_EMPLOYEE` (`details.statut: RETIRE`).

- **PUBLIÉ (2026-12-01, prospera-ocr-service#47, `dev` `613cda0`) conforme à l'annonce, un ajout : le cabinet confirme
  une pièce posée sur une demande satisfaite ; ANNONCÉ (2026-12-01, STORY-1176, avant le code) — le cabinet demande des
  pièces au client, et suit la demande**
  (`document-service`). Fiche `stories/STORY-1176.md`, D-1176-1 → 12. **Rien ne change** pour les routes existantes,
  sinon des champs facultatifs ajoutés aux pièces du client.
  - **Cabinet** (`TENANT_ADMIN`, `TENANT_USER` dans son portefeuille ; hors portée : 404 `DOSSIER_INTROUVABLE`) :
    `POST /api/v1/dossiers/{d}/demandes-de-pieces` `{ motif, echeance, lignes: [{ libelle }] }` → 201 ; `GET
    …/demandes-de-pieces?etat=` → `{ demandes, aRanger }` ; `GET …/{id}` ; `PUT` et `DELETE
    …/{id}/lignes/{l}/piece` (`{ pieceId }` = l'`id` de la pièce) ; `POST …/{id}/cloture` `{ motif }` ; portefeuille
    `GET /api/v1/demandes-de-pieces?etat=&enRetard=`.
  - **Demande** : `{ id, dossierId, motif, echeance, etat (OUVERTE | PARTIELLE | SATISFAITE | CLOSE), enRetard, lignes:
    [{ ligneId, libelle, recue, piece? }], recues, attendues, creeeLe, creeePar, satisfaiteLe?, closeeLe?, closeePar?,
    motifCloture? }` ; l'état se calcule sur les lignes servies ; satisfaite et close sont terminales.
  - **Client** (`@OuvertAuClient`) : `GET /api/v1/espace-client/demandes?dossierId=` (sans les closes, sans créateur ni
    motif de clôture) ; `POST /api/v1/espace-client/pieces` + `demandeId`, `ligneId` facultatifs (réponse `ligne?`) ;
    `PUT` et `DELETE /api/v1/espace-client/pieces/{id}/ligne` ; `GET /espace-client/pieces` : `ligne?` par pièce.
  - **Refus** : `404 DEMANDE_INTROUVABLE`, `LIGNE_INTROUVABLE`, `PIECE_INTROUVABLE` ; `409 DEMANDE_FERMEE`,
    `LIGNE_DEJA_SERVIE`, `PIECE_DEJA_RATTACHEE`, `PIECE_RANGEE_PAR_LE_CABINET`, `PIECE_DEJA_DEMANDEE`,
    `DEMANDE_MODIFIEE`, `DOSSIER_ARCHIVE` ; `400 LIGNES_EN_DOUBLE`, `LIGNE_A_PRECISER` ; `422 ECHEANCE_PASSEE`,
    `DOSSIER_DU_CABINET`.
  - **→ A** (information, ici) : FE-167 et FE-168 lisent ces routes au travers du BFF (1179) ; types à régénérer depuis
    l'OpenAPI vivant. **→ 1177** : aucun fait publié encore (D-1176-9).

- **PUBLIÉ (2026-12-01, prospera-ocr-service#46, `dev` `6c25e1a`) conforme à l'annonce ; ANNONCÉ (2026-12-01,
  STORY-1175, avant le code) — la PME téléverse ses factures elle-même** (`document-service`).
  Fiche `stories/STORY-1175.md`, D-1175-1 → 11. **Rien ne change pour un membre du cabinet** (ses routes, ses refus
  422, le fait `document.piece.extrait`), sinon des champs ajoutés.
  - **Audience `espace-client` acceptée et gardée** : jeton client illisible `401 JETON_CLIENT_INVALIDE` ; toute route
    non ouverte au client `403 ESPACE_CLIENT_HORS_PORTEE` (toute la GED, `piece-extractions`, `dossiers/{d}/pieces`,
    profil, KYC) ; les routes du client refusent un membre du cabinet `403 ESPACE_CLIENT_RESERVE`.
  - **`POST /api/v1/espace-client/pieces`** (multipart : `fichier` ; `dossierId?` ; `type?` `FACTURE` par défaut |
    `CAPTURE_TRANSACTION`) → **202** `{ id, pieceId, dossierId, type, origine: CLIENT, nomOrigine?, format, taille,
    empreinteSha256, statut, deposeeLe }`. Refus : `400 FICHIER_MANQUANT`, `400 DOSSIER_A_PRECISER` (plusieurs
    dossiers au jeton), `404 DOSSIER_INTROUVABLE` (hors `dossiersClient`, autre organisation, dossier du cabinet),
    `409 DOSSIER_ARCHIVE`, `409 PIECE_DEJA_ENVOYEE` (`details.empreinteSha256` : même contenu dans le dossier),
    `413 PIECE_TROP_VOLUMINEUSE` (10 Mo), `415 FORMAT_NON_PRIS_EN_CHARGE` (PDF, JPEG, PNG, HEIC/HEIF par leurs octets).
    `pieceId` = l'empreinte SHA-256 (citable à la saisie d'une écriture, 962) ; `correlationId` =
    `espace-client-<dossierId>`. HEIC gardé tel quel, lecture non tentée (`statut` `ECHEC`).
  - **`GET /api/v1/espace-client/pieces?dossierId=`** → les pièces déposées par le client (dirigeant : toute son
    entreprise ; membre : les siennes), `{ id, pieceId, dossierId, type, nomOrigine?, format?, taille?,
    empreinteSha256?, statut, deposeeLe, deposeeParMoi }` ; jamais une pièce du cabinet, une URL ni un champ lu.
  - **`GET /api/v1/dossiers/{d}/pieces`** (cabinet) : champs ajoutés `origine` (`CABINET` | `CLIENT`, toujours),
    `empreinteSha256?`, `format?`, `taille?`. **→ A** (information, ici) : FE-167 et FE-168 lisent `origine` pour
    « déposée par le client » ; types à régénérer depuis l'OpenAPI vivant. **→ B** (information) : rien à recopier au
    catalogue (aucun manifeste, aucun droit).

- **PUBLIÉ (2026-12-01, prospera-auth-service#57, `dev` `3e80e3b` ; prospera-dossier-service#66, `dev` `bd23670` ;
  prospera-notification-service#97, `dev` `db5f1f5`) conforme à l'annonce, un ajout : la recherche du portefeuille
  s'ajoute à la portée (correctif, aucune forme ne change) ; ANNONCÉ (2026-12-01, STORY-1174, avant le code) —
  l'entreprise cliente a ses comptes** (`auth-service` et
  `dossier-service`, prêtés par B ; `notification-service`). Fiche `stories/STORY-1174.md`, D-1174-1 → 13. **Rien ne
  change pour un membre du cabinet** (son jeton, ses routes, sa règle de double authentification).
  - **Rôles** : `CLIENT_DIRIGEANT`, `CLIENT_MEMBRE` — rôles métier du socle de tenant (vertical cabinet, **aucun
    droit**), sur le rôle socle `TENANT_USER` ; attribués par l'invitation seule : ailleurs `422
    ROLE_CLIENT_PAR_INVITATION` (`PUT …/members/{userId}/tenant-role` et sa route de console, `PUT
    …/tenant-roles/{roleName}/surcharge`, invitation au réel, `PATCH /users/{id}` d'un compte client).
  - **Routes neuves** (associé, `TENANT_ADMIN`, organisation du jeton) : `POST /organizations/me/acces-client`
    `{ dossierId, role, prenom, nom, email, canal?: EMAIL | SMS, telephone? }` (201 l'accès) ; `GET
    /organizations/me/acces-client?dossierId=` ; `POST /organizations/me/acces-client/{id}/renvoi` ; `DELETE
    /organizations/me/acces-client/{id}` `{ motif? }`. Vue : `{ id, dossierId, userId, role, prenom, nom, email,
    canal, etat: EN_ATTENTE | EXPIREE | ACTIF | RETIRE, inviteLe, expireLe, renvois, retireLe, motifRetrait }` —
    jamais un jeton ni une empreinte. Refus : `404 ACCES_CLIENT_INTROUVABLE` (autre organisation compris), `409`
    générique (adresse connue), `409 DIRIGEANT_DEJA_INVITE`, `RENVOIS_EPUISES`, `ACCES_NON_EN_ATTENTE`,
    `ACCES_DEJA_RETIRE` ; `422` (téléphone absent ou invalide pour le SMS).
  - **Jeton d'un membre client** : audience **`espace-client`** (au lieu de la liste `AUTH_AUDIENCE`) et claim additif
    **`dossiersClient: string[]`** ; `roleMetier` = `CLIENT_DIRIGEANT` | `CLIENT_MEMBRE`. **Tout service qui n'accepte
    que son nom le refuse (401)** : c'est voulu. Pour ouvrir une route au client, un service ajoute `espace-client` à
    ses audiences et garde la route (patron de `dossier-service` ci-dessous).
  - **`dossier-service`** : `GET /dossiers` et `GET /dossiers/{id}` ouverts au client, bornés à `dossiersClient` dans
    l'organisation du jeton ; toute autre route `403 ESPACE_CLIENT_HORS_PORTEE` ; un jeton client illisible `401
    JETON_CLIENT_INVALIDE`.
  - **Double authentification** : la règle de 1172 vise toujours `CLIENT_DIRIGEANT`, et `CLIENT_MEMBRE` sous `TOUS`.
  - **`notification-service`** : modèle système neuf `invitation-espace-client` (e-mail et SMS, fr et en ; `nom`,
    `cabinetNom`, `lien`, `dateLimite` ; porteur de secret ; appelant `auth-service`). Aucun fait Kafka neuf, aucun
    manifeste. **→ A** (information, ici) : FE-167 et FE-168 génèrent leurs types depuis l'OpenAPI vivant d'`auth-service`
    ; le salarié s'appelle `CLIENT_MEMBRE`. **→ B** (information) : rien à recopier au catalogue (aucun droit) ; le
    BFF de l'espace client est 1179 (D).

- **PUBLIÉ (2026-12-01, prospera-auth-service#56, `dev` `fc2d8df` ; prospera-notification-service#96, `dev`
  `2d5bd6a`) conforme à l'annonce, sans écart ; ANNONCÉ (2026-12-01, STORY-1172, avant le code) — le cabinet impose la double authentification, l'associé la
  réinitialise, la piste la trace** (`auth-service`, prêté par B ; partie d'`origin/dev` `bcd9a68`). Fiche
  `stories/STORY-1172.md`, D-1172-1 → 12. **Rien ne change pour une organisation dont la règle reste « facultative »**
  (le défaut).
  - **`POST /auth/login`** et **`POST /auth/accept-invitation`** : une forme de plus, quand la règle vise le membre et
    que son second facteur n'est pas actif — `{ enrolementRequis: true, defi, expireDans: 900 }`, **aucun jeton, aucune
    session** (OpenAPI : `oneOf`).
  - **Routes publiques neuves** : `POST /auth/login/enrolement` `{ defi }` (201 `cle`, `uriOtpauth`, `expireLe`) ;
    `POST /auth/login/enrolement/confirmation` `{ defi, code }` (200 le couple de jetons, `etat`, `activeLe`,
    `codesDeSecours` ; la session s'ouvre, origine captée côté serveur). Refus : `401` `DEFI_INVALIDE`, `CODE_INVALIDE`,
    `CODE_EXPIRE`, `CODE_DEJA_UTILISE` (`essaisRestants`) ; `409` `ENROLEMENT_INTROUVABLE`, `SECOND_FACTEUR_DEJA_ACTIF` ;
    `429 SECOND_FACTEUR_BLOQUE` ; `503 SECOND_FACTEUR_NON_CONFIGURE`.
  - **`POST /auth/refresh`** : `401 SECOND_FACTEUR_A_ACTIVER` (session fermée) pour un membre visé sans second facteur
    actif (D-1172-5, Q-D-40) ; un compte sans mot de passe (compte du jeu) n'est pas visé.
  - **Routes de l'associé neuves** (`TENANT_ADMIN`, organisation du jeton) : `GET /organizations/me/second-facteur`
    (`regle`, `modifieeLe`, `membres[]`) ; `PUT /organizations/me/second-facteur` `{ regle: FACULTATIVE | ASSOCIES |
    TOUS }` (`409 SECOND_FACTEUR_DE_L_ASSOCIE_REQUIS`, `503`) ; `GET /organizations/me/second-facteur/piste?limite=` ;
    `POST /users/{id}/second-facteur/reinitialisation` `{ motif, precision? }` (200 `etat`, `sessionsFermees`,
    `aActiverALaProchaineConnexion` ; `404 MEMBRE_INTROUVABLE`, `422 REINITIALISATION_DE_SOI`, `409
    SECOND_FACTEUR_INACTIF`, `400`).
  - **Routes du profil (1171)** : `POST /users/me/second-facteur/retrait` rend `409 SECOND_FACTEUR_IMPOSE` quand la
    règle vise le membre ; `GET /users/me/second-facteur` gagne `imposeParLeCabinet`.
  - **`notification-service`** : modèle système neuf `second-facteur-reinitialise` (e-mail, fr et en ; variables `nom`,
    `auteur`, `motif` ; appelant `auth-service` seul).
  - Aucun fait Kafka, aucun droit, aucun manifeste, aucun catalogue ; collection neuve `regles_second_facteur` ; deux
    motifs de fermeture de session (`SECOND_FACTEUR_A_ACTIVER`, `SECOND_FACTEUR_REINITIALISE`) ; aucune migration.
  - **→ B (information)** : le BFF de la console et celui du cabinet lisent `enrolementRequis` au login et à
    l'acceptation d'invitation ; les deux routes d'enrôlement reportent le `User-Agent` (la confirmation ouvre la
    session : écart 3 de FE-166). **→ A (information)** : FE-166 et FE-168 génèrent leurs types depuis l'OpenAPI vivant ;
    la règle s'écrit en capitales (`FACULTATIVE`, `ASSOCIES`, `TOUS`) ; « associé » = administrateur (écart 6).

- **PUBLIÉ (2026-12-01, prospera-auth-service#55, `dev` `bcd9a68`) conforme à l'annonce, sans écart ; ANNONCÉ
  (2026-12-01, STORY-1171, avant le code) — la double authentification** (`auth-service`, prêté par B ;
  partie d'`origin/dev` `3d382dd`). Fiche `stories/STORY-1171.md`, D-1171-1 → 12. **Rien ne change pour un membre sans
  second facteur actif.**
  - **`POST /auth/login`** : même statut (200) ; quand le second facteur est actif, le corps devient
    `{ secondFacteurRequis: true, defi, expireDans: 300, methodes: ['TOTP', 'CODE_DE_SECOURS'] }` — **aucun jeton,
    aucune session**. OpenAPI : `oneOf` (`AuthTokensDto` | `DefiSecondFacteurDto`). Bloqué : `429 SECOND_FACTEUR_BLOQUE`.
  - **Route publique neuve `POST /auth/login/second-facteur`** `{ defi, code }` ou `{ defi, codeSecours }` : 200 le couple
    de jetons (`AuthTokensDto`, plus `codesDeSecoursRestants` quand un code de secours a servi) et la session ouverte
    (origine captée côté serveur) ; `401` `DEFI_INVALIDE`, `CODE_INVALIDE`, `CODE_EXPIRE`, `CODE_DEJA_UTILISE`,
    `CODE_DE_SECOURS_INVALIDE`, `CODE_DE_SECOURS_DEJA_UTILISE` (détail `essaisRestants`) ; `429 SECOND_FACTEUR_BLOQUE`
    (détail `debloqueLe`) ; `400 UN_SEUL_CODE` ; `503 SECOND_FACTEUR_NON_CONFIGURE`.
  - **Routes du profil neuves** (membre connecté, e-mail vérifié) : `GET /users/me/second-facteur` ;
    `POST /users/me/second-facteur/enrolement` (201 `cle`, `uriOtpauth`, `expireLe`) ;
    `POST …/enrolement/confirmation` `{ code }` (200 `codesDeSecours` : dix, une seule fois) ;
    `POST …/codes-de-secours` `{ code }` ; `POST …/retrait` `{ code }` ou `{ codeSecours }`. Refus de code en **422**
    (mêmes codes qu'au login) ; `409 SECOND_FACTEUR_DEJA_ACTIF`, `ENROLEMENT_INTROUVABLE`, `SECOND_FACTEUR_INACTIF` ;
    `429`, `503` comme ci-dessus.
  - **Erreurs** : deux détails de plus relayés par le filtre (`essaisRestants`, `debloqueLe`).
  - **Variable neuve `SECOND_FACTEUR_CLE`** (32 octets en base64) : absente, le service démarre et les routes rendent
    503 ; mal formée, il refuse de démarrer.
  - Aucun fait Kafka, aucun droit, aucun manifeste ; collections neuves `seconds_facteurs`, `defis_second_facteur`,
    `piste_second_facteur` (aucune migration).
  - **→ B (information)** : le BFF de la console et celui du cabinet lisent `secondFacteurRequis` au login ; la route du
    second code ouvre une session : elle reporte le `User-Agent` comme `login` (écart 3 de FE-166, porteur B). **→ A
    (information)** : FE-166 et FE-168 génèrent leurs types depuis l'OpenAPI vivant après la fusion ; le retrait est un
    `POST …/retrait`, pas un `DELETE` (D-1171-8).

- **PUBLIÉ (2026-12-01, prospera-ocr-service#45, `dev` `cc5ad5a`) conforme à l'annonce, sans écart ; ANNONCÉ
  (2026-12-01, demande A GED (2, 3, 5), avant le code) — l'origine du classement gardée sur la pièce, les lots
  rattachés au fonds d'un client et leur liste, les bordereaux scellés et le nom du cabinet à la console**
  (`document-service`, module `ged` ; partie d'`origin/dev` `e6ce40a`). **Ajouts, rétrocompatibles** (tout champ neuf
  est facultatif en entrée ; un client d'aujourd'hui ne voit rien changer). Fiches : `stories/STORY-1100.md`, `STORY-1087.md`,
  `STORY-1125.md`, sections « Suite D (01/12) » (D-FE151-6 → 10, D-FE143-1 → 6, D-AP51-1 → 5).
  - (2) `POST …/ged/cabinet/pieces/{id}/indexation` : `source` (`MEMOIRE_FONDS` | `MEMOIRE_CABINET` | `LECTURE` |
    `SAISIE`) et `memoireId` facultatifs ; `indexation.source` et `indexation.memoireId` rendus ; `400
    SOURCE_D_INDEXATION_INVALIDE`, `422 MEMOIRE_INTROUVABLE` ; une indexation sans `source` l'efface, une nature
    corrigée au contrôle la passe à `SAISIE`.
  - (3) `POST …/ged/cabinet/lots` : `fondsNumero` facultatif (`404 FONDS_INCONNU`, `409 FONDS_FERME`) ; suivi d'un lot :
    `fondsNumero`, `dossierId` ; **route neuve** `GET …/ged/cabinet/lots?fonds=` (`ged:piece:consulter`) ; `409
    LOT_D_UN_AUTRE_FONDS` au dépôt dans un autre fonds ; un lot rattaché hors portée : `404 LOT_INCONNU`.
  - (5) `GET …/ged/plateforme/archivage` et `…/cabinets/{org}/archivage` : `bordereauxScelles` au total et au mois ;
    `nom` et `pays` facultatifs du cabinet ; `posePar` confirmé (identifiant d'utilisateur). **→ B** : le BFF ne les
    relaie qu'après recopie dans `src/admin/archivage/` (« Demandes aux autres groupes »).
  - Aucun fait Kafka, aucun droit neuf. **Manifeste `ged` 1.12.0** : la route neuve des lots d'un fonds entre dans
    `routesLectureSeule` (« ⚠ Communs »). **→ A** (FE-143, FE-151, AP-51) : types à régénérer depuis l'OpenAPI vivant.

- **PUBLIÉ (2026-12-01, prospera-ocr-service#44, `dev` `e6ce40a`) conforme à l'annonce, sans écart ; ANNONCÉ (2026-12-01, demande A FE-151 (1), avant le code) — la mémoire de classement ne rend plus la boîte d'un
  autre client ni le tiers d'une nature sensible** (`document-service`, module `ged`, routes de STORY-1100 ; branche
  `MNV-FE151`, partie d'`origin/dev` `f6c00d6`). Fiche : `stories/STORY-1100.md`, « Correctif FE-151 (D, 01/12) »
  (D-FE151-1 → 5). **Aucune forme ne change** (routes, champs, codes de refus identiques ; `boiteId` et `cote` étaient
  facultatifs). Les valeurs rendues changent :
  - `GET …/pieces/{pieceId}/suggestion` : une suggestion `source.origine: MEMOIRE_CABINET` ne porte jamais `boiteId`
    ni `cote` ; une mémoire de nature sensible (ou hors du plan servi) n'est proposée qu'à qui a
    `ged:sensible:consulter` ;
  - `GET …/memoire-de-classement` : les lignes `etage: CABINET` sans `boiteId` ni `cote` ; les mémoires (et les oublis)
    de nature sensible seulement avec `ged:sensible:consulter` ;
  - `GET …/fonds/{numero}/memoire-de-classement` : les mémoires de nature sensible seulement avec
    `ged:sensible:consulter` ;
  - `DELETE …/memoire-de-classement/{memoireId}` : `404 MEMOIRE_INTROUVABLE` sur une mémoire de nature sensible sans
    ce droit ;
  - une nature sensible n'est plus apprise. **→ A** (FE-151) : rien à changer à l'écran ; ce qu'il masquait n'arrive
    plus. Aucun autre consommateur.

Lots 1 à 7 : voir `journal-groupe-D-archives.md` (archivé le 2026-12-01, §1.10).

## Questions à l'utilisateur ou au PO
- **Q-1207-1 → Q-1207-3 (2026-12-19, STORY-1207, poste 2) — défauts retenus, à confirmer par le PO** : Q-1207-1 `ia.proposition.decidee@1` non consommé par `document-service` en v1 ;
  Q-1207-2 le texte lu par l'OCR n'est pas envoyé à l'IA (images seules) ; Q-1207-3 pas de lecture automatique à l'échec (le worker n'a pas de jeton d'utilisateur ; un jeton de service d'instance serait une décision de sécurité). Fiche `stories/STORY-1207.md`.
- **Q-D-69 (2026-12-17, FE-172) — tranché PO (Fable, 17/12), défaut confirmé** : un emprunt renégocié ne se modifie pas à l'écran (le `PATCH`
  des termes n'est pas employé) : on arrête le modèle et on fait revenir l'échéance du nouveau tableau de la banque.
- **Q-D-70 (2026-12-17, FE-172) — tranché PO (Fable, 17/12), défaut confirmé** : « Faire revenir une écriture déjà passée » propose les quatre
  achats les plus récents du dossier (jusqu'à aujourd'hui), sans recherche ; le même geste viendra sur une ligne du
  Brouillard après la fusion de FE-171. Fiche `frontend-stories/FE-172.md`, D-172-2 et D-172-6.
- **Q-1282-1 → Q-1282-5 (2026-12-17, STORY-1282, poste 2) — défauts retenus, à confirmer par le PO** : Q-1282-1 un élément
  non décidé expire à 30 jours ; Q-1282-2 une échéance manquée de plus de 24 h est journalisée, jamais rattrapée ;
  Q-1282-3 signal des 90 % sur au moins 20 décisions en 30 jours ; Q-1282-4 accepter un élément le transmet à l'exécutant
  sous les droits de celui qui a accepté ; Q-1282-5 le fait de décision est émis par le module exécutant (défaut). Fiche `stories/STORY-1282.md`.
- **Q-D-67 (2026-12-17, FE-171) — tranché par le PO (Fable, 17/12), MODIFIÉ** : la ligne changée en masse garde sa
  famille, sur deux chiffres, avec 60 à 63 qui n'en font qu'une ; 64 → 69 et chaque famille de produits sont isolées ;
  6 → 2 est refusé ; la ligne à compléter reste libre (limite nommée). Appliqué : comptabilité #66 (`familleDuCompte`,
  le message nomme la famille), prototype, fiche FE-171 D-171-4.
- **Q-D-68 (2026-12-17, FE-171) — tranché par le PO (Fable, 17/12)** : les huit écarts D-171-1 → 8 sont acceptés ;
  D-171-3 (numéro de règle) et D-171-7 (demande d'ouverture) restent des dettes nommées dans « Hors de l'écran ».
- **Q-1281-1 → Q-1281-4 (2026-12-17, STORY-1281, poste 2) — défauts retenus, à confirmer par le PO** : Q-1281-1 le nom
  « Prénom Nom » vient du BFF (`auteurNom`), le jeton ne le porte pas (sinon claim `name`, → B) ; Q-1281-2 un mandat peut
  couvrir « tous les dossiers » ; Q-1281-3 plafond sur le mois civil ; Q-1281-4 un message à une personne n'est jamais
  délégable (D-192-5), à rouvrir avec un juriste. Fiche `stories/STORY-1281.md`.

- **Q-D-63 → Q-D-66 (2026-12-17, STORY-1288) — TRANCHÉES par Fable (PO délégué) le 17/12, appliquées dans la fiche** :
  Q-D-63 **modifié** (valeurs non personnelles gardées autant que la pièce, purge des seuls champs `personnel`, durée en
  paramètre d'instance) ; Q-D-64 **modifié** (`dirigeant`, `adresse` personnels, 12 mois, jamais exportés ; `tiers`,
  `fournisseur` gardés comme les autres, exportés en valeur seulement pour une personne morale avérée, derrière le
  drapeau `EXPORT_VALEURS_TIERS` coupé jusqu'à l'avis d'un juriste ; nature `selon-tiers`, dans le doute personnel) ;
  Q-D-65 **confirmé** (`NON_RETENU` à part, jamais une étiquette négative) ; Q-D-66 **confirmé** (boucle locale sans
  consentement : mention au contrat et à la notice, données bornées à l'organisation, effacement avec la pièce).
  Ajouts : effacement par tiers dans AC-7 (D-1288-10) ; juriste avant l'export (IPDCP, qualification de « personne
  morale »). Détail : `stories/STORY-1288.md`.
- **Q-D-59 → Q-D-61 (2026-12-17, STORY-1287) — TRANCHÉES, choix du PO (Fable), 17/12 ; Q-D-62 tranchée par
  l'utilisateur le 17/12** : Q-D-59 (modifié) Tesseract reste le défaut, `OCR_PROVIDER=auto` ajouté (images à Paddle,
  PDF à Tesseract), `auto` deviendra le défaut de la 1.0 si Paddle fait nettement moins d'erreurs sur un échantillon
  réel de photos, en 10 s par page au plus et 2 Go au plus (chiffres à ajuster) ; Q-D-60 (confirmé) 40/100 jusqu'à la
  mesure, dans `OCR_PADDLE_MIN_CONFIDENCE`, valeur finale par la mesure de STORY-1288 ; Q-D-61 (confirmé) français
  seul, `PADDLE_LANGUE=fr` ; D-1287-6 renvoie à Q-D-60. Appliqués dans prospera-ocr-service #57 ; Q-D-62 Qwen-VL et
  olmOCR (**tranchée par l'utilisateur, 17/12** : une simple note, hors 1.0 ; Fable ne s'y prononce pas). Détail : `stories/STORY-1287.md`.
- **Q-D-58 (2026-12-16, FE-170) — TRANCHÉE par Fable le 16/12 (PO délégué)** : les écarts de l'écran livré à la
  maquette sont acceptés et le prototype s'aligne (PR de docs `docs-fe170-2`) ; D-170-1 retouchée (« Enregistrer et
  essayer »), D-170-4 corrigée pour la fenêtre d'essai (libellé du compte lu au plan du dossier choisi), les autres
  décisions confirmées. Détail : `frontend-stories/FE-170.md`, « Choix du PO ». **Trois stories à créer, à numéroter** :
  1. comptabilité, à la suite de STORY-1203 : « suggestions de règles et rejeu de l'ordre » (« choix répétés », « Voir
     l'ordre sur un exemple de ligne »), avec sa greffe au front — **porteur : D** ;
  2. comptabilité : « servir le plan publié d'un référentiel » (libellé du compte sur les cartes du profil du
     cabinet) — **porteur : D** ;
  3. « registre et écran des axes analytiques » (liste fermée à la place du texte libre) — **porteurs : C et D**.
  « Fichier importé » passera « En service » avec l'écran d'import de FE-169 (**A**).
- **Q-D-56 (2026-12-16, FE-191) — TRANCHÉE par Fable le 16/12 (arbitrage du PO délégué par l'utilisateur)** : le lot
  reste dans FE-191 (homogène, non engageant, défaisable, servi par le serveur ; 25 au plus par geste ; aucun seuil de
  confiance ; ouverture réelle après la garde de STORY-1248) ; FE-181 reste à l'unité (D-181-2 « hors champ »).
  Question d'origine : accepter en lot les propositions « prêtes » du brouillard ?
  FE-181 a retenu « pas d'acceptation groupée en 1.0 » (D-181-2) ; le plan (§6.2, 1280 « acceptés en masse ») et FE-191
  la demandent. Défaut : le lot reste dans FE-191, borné aux « prêtes » servies, avec confirmation ; l'écriture reste au
  brouillard. `frontend-stories/FE-191.md`.
- **Q-D-57 (2026-12-16, FE-192) — TRANCHÉE par Fable le 16/12** : paramètre par associé dans le profil du cabinet,
  fixé par le titulaire sans défaut, en cumul ; règles complètes dans FE-192 et la note → D ci-dessus.
  **Q-D-57 bis — tranchée par l'utilisateur le 16/12 : non, pas de mention pour l'instant.** Question d'origine : la lettre de mission ou les conditions du cabinet doivent-elles mentionner qu'un
  agent agit seul, sous mandat, sur le dossier d'un client ? Question d'origine : d'où vient l'autorité de délégation
  d'un associé ?
  Défaut : un paramètre par associé dans le profil du cabinet (5 000 000 F par mois pour Awa Diallo dans la maquette).
  `frontend-stories/FE-192.md`.
- **Q-D-55 (2026-12-08, STORY-1189, choix par défaut appliqué) — les paiements saisis par le dirigeant deviennent-ils
  une écriture de trésorerie ?** 1144 de B propose l'écriture de l'encaissement affecté de `paiement` ; la PME n'emploie
  pas `paiement` (Q-D-53 : son reste dû est tenu par `ventes`). Un fait de paiement de `ventes` serait un topic neuf
  (catalogue des faits `contrats-distributeur`) et un consommateur neuf chez B. Défaut : pas de fait dans 1189 ; le
  cabinet saisit l'encaissement (521, 571) au vu du reste dû. L'autre choix : `facturation.paiement-pme.enregistre@1`
  (dossier, facture, montant, moyen, date) et sa lecture par la comptabilité — une story de D et une de B, nommées.
- **Q-D-54 (2026-12-08, STORY-1181, choix par défaut appliqué) — le jour d'une saisie de temps se compte-t-il dans le
  fuseau du cabinet ?** Défaut retenu : UTC (Lomé, UTC+0) ; le fuseau d'un cabinet hors UTC+0 est nommé pour plus tard
  (D-1181-3).
- **Q-D-53 (2026-12-02, STORY-1188, choix par défaut appliqué) — quel est « le lien de paiement existant » de la
  facture de la PME ?** La facture de la PME n'a pas de Créance (D-1185-2) et la PME n'a pas de compte d'encaissement
  (FE-177 écart 6, B et D) : une demande de `paiement` ferait payer le client de la PME vers le compte du cabinet.
  Défaut : le lien est celui de la facture, tenu par `ventes` (un pour sa vie, D-1188-2) ; la page dit le total, le
  déjà payé, le reste et les modalités de paiement de la PME ; le dirigeant enregistre ce qu'il reçoit (D-1188-4).
  L'autre choix : une demande de paiement Mobile Money vers le compte de la PME, quand elle en aura un — nommé.
- **Q-D-52 (2026-12-02, STORY-1187, choix par défaut appliqué) — d'où vient la fiche légale de la PME sur une facture
  émise par le planificateur (mode « émise et envoyée ») ?** Le planificateur n'a pas le jeton du dirigeant, et
  `dossier-service` ne rend la fiche qu'à lui (D-1185-11). Défaut : la fiche est lue à la source à la programmation et à
  chaque reprise du modèle, gardée dans le modèle, et imprimée par les émissions planifiées (D-1187-7). L'autre choix :
  un jeton de service de `ventes` admis par `dossier-service` (dépôt prêté par B), pour relire la fiche à chaque
  émission — nommé pour plus tard.
- **Q-D-51 (2026-12-02, STORY-1186, choix par défaut appliqué) — le client de la PME qui refuse un devis saisit-il le
  code SMS ?** Défaut : non — le lien est le secret porté à son téléphone, refuser n'engage rien et le dirigeant peut
  refaire un devis ; l'acceptation, elle, exige le code (D-1186-5).
- **Q-D-50 (2026-12-02, STORY-1185, choix par défaut appliqué) — les trois dépendances dures de `facturation`
  (`catalogue`, `pdv`, `paiement`, validées le 12/11) passent-elles en `enrichiPar` ?** Défaut : oui (manifeste 1.3.0) —
  sinon l'offre « facturation » installe tout le distributeur chez une PME ; le distributeur les garde par `commande`.
- **Q-D-49 (2026-12-02, STORY-1185, choix par défaut appliqué) — la PME cliente est-elle une organisation à part ?**
  Défaut : non — un dossier client du cabinet (1174) ; le moteur installe `facturation` dans l'organisation du
  cabinet, l'associé l'ouvre par PME, les ventes sont cloisonnées par dossier (D-1185-1).
- **Q-D-45 (2026-12-01, STORY-1177, choix par défaut appliqué) — un client invité par SMS reçoit-il le SMS en plus de
  l'e-mail et de la cloche ?** Défaut : oui (le cabinet a choisi le SMS pour le joindre).
- **Q-D-44 (2026-12-01, STORY-1177, choix par défaut appliqué) — un client invité qui n'a pas encore activé son compte
  reçoit-il la demande et ses relances ?** Défaut : non (seuls les comptes activés ; l'invitation et ses renvois sont
  son chemin d'entrée ; il voit les demandes ouvertes à son arrivée).

- **Q-D-43 (2026-12-01, STORY-1176, choix par défaut appliqué) — une demande satisfaite est-elle définitive (une
  pièce mal rangée se corrige par une demande neuve), et une demande close disparaît-elle de l'espace du client ?**
  Choix retenu : oui et oui (D-1176-5, D-1176-7).

- **Q-D-42 (2026-12-01, STORY-1175, choix par défaut appliqué) — une photo que le cabinet a déjà (même contenu, même
  dossier), renvoyée par le client : refusée ?** **Choix par défaut** : oui, `409 PIECE_DEJA_ENVOYEE` (FE-168, AC-3).
  Autre choix : l'accepter et la marquer « doublon probable ».
- **Q-D-41 (2026-12-01, STORY-1174, choix par défaut appliqué) — une invitation par SMS : l'adresse e-mail donnée par le
  cabinet est-elle tenue pour vérifiée à l'activation ?** **Choix par défaut** : oui (le lien prouve le téléphone ; le
  cabinet connaît son client et répond de l'adresse). Autre choix : un e-mail de vérification à l'activation d'un compte
  invité par SMS.
- **Q-D-40 (2026-12-01, STORY-1172, livrée avec le choix par défaut) — la règle imposée doit-elle couper une session déjà ouverte ?** **Choix par
  défaut** : oui, au rafraîchissement suivant (15 minutes au plus, `401 SECOND_FACTEUR_A_ACTIVER`) ; le membre se
  reconnecte et s'enrôle. Autre choix : attendre sa prochaine connexion au mot de passe (jusqu'à sept jours, et jamais
  si le rafraîchissement glisse).

- **Q-D-39 (2026-12-01, STORY-1171, livrée avec le choix par défaut) — faut-il prévenir le membre par e-mail quand sa double authentification est
  activée, retirée ou bloquée ?** **Choix par défaut** : pas dans 1171 ; la piste le trace (`piste_second_facteur`,
  D-1171-9). L'e-mail au membre dont un associé réinitialise le second facteur (FE-166, question 5) est de STORY-1172.

- **Q-D-38 (2026-11-27, STORY-565) — faut-il exiger un verdict « doit déclarer » (568) enregistré avant de déposer la
  déclaration de revenus du dirigeant ?** 568 ne stocke aucun verdict (aucune liste de personnes « non en règle ») ; une
  dispense établie se traduit par l'obligation **écartée** avec son motif (FR-F08), et le dépôt d'une obligation écartée
  est refusé en citant ce motif (D-565-6). **Choix par défaut** : aucun verdict stocké ; une obligation dérivée et active
  est due ; l'écarter est l'acte du professionnel qui a lu le verdict.

- **Q-D-37 (2026-11-27, STORY-562) — faut-il un fait pour qu'on apprenne qu'un suivi s'arrête ou ne sait pas lire ?**
  La notification est hors périmètre ; le cabinet le voit dans le produit (`GET /connecteurs-depot/suivis/a-traiter`,
  D-562-7). **Choix par défaut** : aucun fait neuf ; un fait `fiscal.depot.suivi-arrete` se publiera si la chaîne de
  notification le demande.

- **Q-D-36 (2026-11-27, STORY-561) — le connecteur doit-il piloter un navigateur ?** Au lot 7, il parle HTTP au
  portail (D-561-1). Si le relevé du premier dépôt réel (1102) montre que dimana ou le GUDEF n'acceptent qu'un
  navigateur, un pilote de navigateur se branchera derrière le même port, avec le même bloc en donnée (et une dépendance
  lourde à l'image). **Choix par défaut** : HTTP, tant que le relevé ne dit pas le contraire.

- **Q-D-35 (2026-11-27, STORY-337) — Quels comptes rapprocher pour une obligation dont le moteur ne nomme pas les
  comptes ?** Seule la TVA a ses comptes nommés aujourd'hui (`443`, `445`, par le moteur). **Choix par défaut**
  (D-337-2) : rien n'est inventé ; ces obligations rendent `COMPTE_PERIODE` / `COMPTES_NON_PUBLIES`. Si oui : C relie
  chaque entrée du catalogue du paquet à ses comptes, et 337 les lit (→ C, « Demandes »). **Répondue « oui » (08/12,
  C, STORY-1228)** : voir « Réponses aux demandes reçues ».

- **Q-D-34 (2026-11-27, suite de STORY-335) — Le manifeste `declarations` doit-il publier ses faits ?** Son `publie`
  (C5) ne porte ni `fiscal.depot.piece-archivee` (suite de 335) ni `fiscal.obligation.alerte-echeance` (318) ; il n'a pas
  changé depuis le 12/11 et n'est pas recopié dans le fiscal. **Choix par défaut** (D-335-19) : non touché ; la GED porte
  le fait en `consomme` (`ged` 1.11.0). Une version du manifeste, recopiée au catalogue par B, est à placer par
  l'utilisateur.

- **Q-D-33 (2026-11-27, STORY-336) — La production d'un dossier de contrôle se trace-t-elle ?** Qui l'a produit, quand,
  sur quel périmètre, avec quelle empreinte. **Choix par défaut** (D-336-3) : non, c'est une lecture ; l'empreinte rendue
  prouve qu'un exemplaire remis n'a pas été retouché. Si oui : un acte au journal chaîné d'un périmètre
  `dossier-controle:<dossierId>`.

- **Q-D-31 (2026-11-26, STORY-335) — La preuve du dépôt vit dans le fiscal ; le fonds du client en reçoit-il une
  copie ?** L'AC-1 de 335 dit « dans `document-service` » ; le lot 6 a mis la preuve du dépôt dans le bucket privé du
  fiscal (682). **Choix par défaut** (D-335-9) : l'original reste au fiscal (l'empreinte, l'URL présignée re-vérifiée) ;
  la GED de B en reçoit une copie rattachée quand B l'aura ouverte (« → B » ci-dessus).

- **Q-D-30 (2026-11-26, STORY-333) — Les majorations de retard des déclarations du mois : quel paquet les déclare ?**
  **Choix par défaut** (D-333-8) : seul le paquet de dépôt de la liasse (`TG × DSF`) porte `penalites[]`. Le retard d'une
  déclaration du mois est qualifié (jours, `EN_RETARD`), et son risque dit `source: null` (« aucun paquet ne déclare de
  pénalité ») au lieu d'inventer un taux. Les déclarer ne coûtera qu'une donnée de paquet.

- **Q-D-29 (2026-11-26, STORY-332) — Les écrans réels de dimana et du GUDEF : quelles étapes, dans quel ordre ?**
  **Choix par défaut** : deux guidages `amorce` de six étapes (se connecter avec le compte du redevable, ouvrir,
  reporter les valeurs ou téléverser le fichier, vérifier, valider, relever l'accusé). Ils seront relevés sur les
  portails au premier dépôt réel (1102). Changer une étape ne coûte qu'une version du paquet de guidage, sans code et sans
  toucher au format. Les lignes du formulaire réel que le produit ne tient pas (Q-D-28) restent à remplir sur le
  portail, et la consigne de l'étape de saisie le dit.

- **Q-D-28 (2026-11-26, STORY-331) — Le formulaire mensuel de TVA de dimana : quelles lignes, dans quel ordre ?**
  **Choix par défaut** (D-331-9) : les trois valeurs que le produit tient (la période, la base imposable, la TVA due),
  dans cet ordre, au paquet `TG × TVA` 1.0 en `statut: 'amorce'` ; le relevé du formulaire réel se fait au premier dépôt
  réel (1102). Une ligne de plus ne coûte qu'une version du paquet si sa valeur existe dans le produit ; sinon, elle reste
  à saisir sur le portail, et le guidage (332) le dira.

- **Q-D-27 (2026-11-26, STORY-330) — Engager un dépôt fait-il passer la déclaration à « Déposée » ?** **Choix par
  défaut** (D-330-7) : non. « Déposée » est la transmission (D-323-3) et reste la porte de C, avec l'accord du client et
  le scellement de la version ; un dépôt engagé que personne n'a encore fait sur le portail garde son alerte d'échéance. Si
  le PO veut l'inverse, l'engagement appellera la porte de C (D-324-7), sans autre changement.

- **Q-D-26 (2026-11-26, STORY-1141) — Un compte `MARCHAND` (ou `PI_SPI`) peut-il porter un numéro imprimable ?**
  **Choix par défaut** (D-1141-3) : non. Seuls `BANCAIRE` et `MOBILE_MONEY` en portent un : un compte marchand se paie
  par un lien, et un compte PI-SPI imprime déjà sa destination en clair. Pour l'ouvrir au marchand, il suffit d'ajouter
  une valeur à une liste du domaine, sans toucher au contrat.

- **Q-D-24 (2026-11-26, STORY-349) — Un mois sans base de rémunération doit-il porter ses obligations sociales ?**
  Une obligation sociale naît de la base d'une période (D-349-2) : un mois sans base n'en a pas. **Choix par défaut** :
  non — rien ne dit au code qu'un dossier est employeur ce mois-là, et une déclaration « néant » à la CNSS n'est pas
  sourcée au paquet. Une réponse contraire demande une donnée du dossier (« employeur depuis… ») et la règle de la
  déclaration néant au paquet.
- **Q-D-25 (2026-11-26, STORY-349) — Sur quoi se fonde la prise en charge d'une obligation sociale ?** Elle suit le même
  cycle que les fiscales (D-349-7) : à la prise en charge, ses bases sont la balance du dossier qui couvre le dernier
  jour du mois (320). **Choix par défaut** : gardé tel quel ; la base de rémunération reste son fondement de calcul (`GET
  …/calcul`). Une réponse contraire (« les bases d'une obligation sociale sont sa base de rémunération ») touche les
  bases de 320 et le triplet (dossier de C).

- **Réponses de l'utilisateur du 2026-11-25 (après la clôture du lot 6 amendé de D), données à la session de groupe
  de D.** Chaque question garde son énoncé ci-dessous ; la réponse fait foi. **Aucune story n'est créée ni placée pour
  les suites** : l'utilisateur gère lui-même le lot 7 (« ne touche rien pour le lot 7, laisse-moi, je vais gérer ça »).
  - **Q-D-17 — confirmée.** Dans l'espace d'essai, la garde saute le seul palier KYC et l'état publié décide
    (D-1079-1 → 4 tels quels). La même règle vaudra pour `balance-service` (C) et `dossier-service` (B) : leurs demandes
    (« Demandes aux autres groupes », STORY-1079) ne sont plus un choix par défaut.
  - **Q-D-15 — un numéro imprimable.** Le DAF déclare avec le compte un numéro « à imprimer », non secret et tracé ;
    `paiement` le publie avec le compte ; la facture et son PDF l'impriment en entier. Jamais un déchiffrement du
    coffre. Le choix par défaut de D-1073-6 (l'empreinte visible seule) reste en service jusqu'à la story qui le fera.
  - **Q-D-13 — personne.** `prospera-expert-comptable` reste sans titulaire ; chaque story qui en a besoin l'emprunte par
    une passation écrite.
  - **Q-D-16 — la lecture stricte est gardée** (D-1077-4 tel quel) : l'alerte se juge sans subventions d'investissement
    ni provisions réglementées ; la lecture large reste publiée à côté.
  - **Q-D-14 — chercher sur le web les seuils des seize autres indicateurs, modifiables ensuite.** Chaque seuil trouvé
    porte sa source ; un seuil introuvable reste sans repère ; les seuils doivent pouvoir être modifiés après coup, sans
    version neuve du moteur, et la modification doit être tracée.
  - **Q-D-18 → 20 — validés, avec le CSV en plus.** L'export reste réservé au moteur (Q-D-18), la migration garde sa
    route sans corps (Q-D-20), et l'export sort **aussi en CSV** (Q-D-19, C13 point 7). Les contrats restent à publier
    par B dans `prospera-plateforme/contrats/instance/`.
  - **La zone franche** : `zone-franche-togo@1.1`, qui reprend la correction des sous-totaux de `@2.2` (STORY-676, 678),
    se fera **au lot 7**.

- **Q-D-23 (2026-11-26, STORY-1139) — Les repères de l'analyse : par dossier, et les repères d'usage écartés.**
  La recherche du 26/11 (fiche, S1 → S6) ne trouve aucune norme sur la même formule que l'un des seize indicateurs : ils
  restent « aucun repère déclaré ». **Choix par défaut appliqués** : (1) les repères se modifient **par dossier**
  (`TENANT_ADMIN`, D-1139-3, D-1139-7), pas pour tout un cabinet ni pour toute la plateforme ; (2) les repères d'usage
  français que la source n'attache pas à notre formule (« inférieur à 1 » pour l'endettement, « 1 à 2 » pour la liquidité,
  Les clés de la banque) **ne sont pas importés** (D-1139-2) — un cabinet peut les déclarer sur un dossier, avec
  `nature: USAGE`. Une réponse contraire en (1) ajoute un niveau « cabinet » (une route hors dossier) ; en (2), une
  révision des paquets.

- **Q-D-22 (2026-11-25, STORY-348) — L'AMU : qui la collecte, et sa part salariale sort-elle de la base de l'IRPP ?**
  Deux points laissés ouverts par le plan (§8, relecture du bloc `cnss` par un fiscaliste, geste de l'utilisateur).
  **Choix par défaut appliqués (D-348-6, D-348-7, D-348-9)** : (1) **la CNSS** collecte l'AMU avec les cotisations, à
  la même échéance (`cnss.amu.collecte.CNSS` : salariés relevant du Code du travail ; l'INAM ne vise que les agents
  publics) ; (2) **la part salariale (5 %) est retranchée du brut** avant l'IRPP, au titre de l'Art. 26, 2°
  (`cnss.amu.deductibiliteIRPP`). Le décret n° 2023-097/PR reste à lire. Une réponse contraire change le paquet (C), pas
  le code, sauf pour (1) si l'AMU avait sa propre échéance (une échéance de plus au résultat).

- **Q-D-21 (2026-11-25, STORY-346) — Quel outil de paie, et quel fichier en sort ?** C'est la question ouverte n° 2 du
  PRD fiscalité ; la pièce n° 8 de `demande-pieces-fiscales-2026-08-03.md` (« un export de votre outil de paie ») n'a
  jamais été reçue. **Choix par défaut appliqué (D-346-1)** : le gabarit CSV de Prospera, aux noms des champs de la
  saisie ; le cabinet y verse la sortie de son outil. Un export réel reçu ⇒ une correspondance de colonnes devant le
  même lecteur, sans rien changer d'autre.

- **Q-D-20 (2026-11-25, STORY-1075) — Le contrat de `migrer`.** Le manifeste déclare `POST /api/v1/instance/bilan/migrer`
  et AD-33 dit « idempotent, additif, appelé par l'agent sous verrou », mais aucun schéma de la plateforme ne fixe la
  demande, la réponse ni l'échec (et AD-33 parle d'un point d'entrée lancé « en conteneur dédié », le manifeste d'une
  route). **Choix par défaut appliqué (D-1075-9)** : la route, sans corps, sous l'identité du moteur (n'importe quelle
  organisation de son jeton : la migration vaut pour le service) ; 200 `{ schemaVersion: 1, module, statut: 'MIGRE',
  migrations: [{ code, ...rapport }] }` ; des orphelins ⇒ 409 `MIGRATION_INCOMPLETE` avec le rapport. À trancher par
  l'architecte du moteur (B) en publiant le contrat dans `prospera-plateforme/contrats/instance/`.

- **Q-D-19 (2026-11-25, STORY-1075) — La forme de l'export C13 (et le CSV).** C13 point 7 dit « un export en CSV et
  JSON » ; aucun schéma ne fixe le corps. **Choix par défaut appliqué (D-1075-6)** : du JSON seul, une enveloppe
  `{ schemaVersion: 1, module, organisationId, espace, exporteLe, objets: [{ objet, nombre, enregistrements }] }`, les
  documents en MongoDB Extended JSON (relaxed), aucun CSV (des documents imbriqués n'ont pas de CSV évident). À trancher
  avec Q-D-20 (contrat publié par B) ; bilan suivra.

- **Q-D-18 (2026-11-25, STORY-1075) — L'utilisateur détenteur de `instance:donnees:exporter` appelle-t-il la route
  d'export du module, ou la partie A ?** Le tableau de C13 le nomme (« par le chemin public ») ; AD-37 fait passer
  l'export de l'écran Administration par les commandes de la partie A, qui appelle le module sous l'identité du moteur.
  **Choix par défaut appliqué (D-1075-3)** : le moteur seul ; un jeton d'utilisateur reçoit 403
  `IDENTITE_DE_SERVICE_REQUISE` (le jeton que lit bilan ne projette pas `perms[]`). Si le PO retient le chemin public :
  projeter `perms[]` dans la stratégie JWT du service et ouvrir la route au détenteur du droit, limité à son organisation.

- **Q-D-17 (2026-11-25, placée par STORY-1078, pour STORY-1079 ; choix par défaut APPLIQUÉ par 1079, fiche D-1079-1 →
  4, toujours à confirmer) — Dans l'espace d'essai, la garde de `bilan-service` peut-elle sauter le palier KYC ?** Un prospect n'a pas de KYC (l'espace d'essai n'a ni `kyc-service` ni
  `kyc.status.changed`) : aujourd'hui `requires-bilan-access` rend `403 KYC_NOT_APPROVED` même module installé (ticket
  `TICKET-BACKEND-modules-ouverts-dans-l-essai.md`, point 3). **Choix par défaut (appliqué par 1079 sans réponse) :
  `INSTANCE_ESPACE=ESSAI` ⇒ le palier KYC est sauté, l'état publié du module décide seul** (l'essai est déjà borné par
  `ESSAI_PROSPECT` et son effacement, AD-15) ; dans l'espace réel, rien ne change (e-mail vérifié, KYC `APPROVED`, état
  publié). C'est une décision d'architecture (AD-15, NFR-A01) : à confirmer par l'architecte ou le PO avant la démo du
  15/01. La même règle vaudra pour `balance-service` (C) et `dossier-service` (B).

- **Q-D-16 (2026-11-25, STORY-1077) — Les capitaux propres des art. 371 et 664 de l'AUSCGIE comprennent-ils les
  subventions d'investissement et les provisions réglementées ?** Le SYSCOHADA révisé les range dans « capitaux propres et
  ressources assimilées ». **Choix par défaut appliqué (D-1077-4)** : l'alerte se juge sans eux (lecture stricte, plus
  prudente : elle se déclenche plus tôt), la lecture large est publiée à côté avec son propre constat
  (`atteinteSurRessourcesAssimilees`) et le message dit laquelle déclenche. Si la doctrine retient la lecture large :
  poser `COMPOSANTE` sur les deux postes par une révision du paquet, rien à changer dans le code. Question à poser à un
  expert-comptable inscrit à l'Ordre.

- **Q-D-15 (2026-11-24, STORY-1073) — Le numéro complet d'un compte d'encaissement (RIB, IBAN, numéro Mobile Money)
  s'imprime-t-il sur la facture ?** Dans `paiement`, l'identifiant d'un compte est **scellé au coffre** (STORY-243, AD-14
  : « aucun chemin ne restitue ») ; seule son empreinte visible (« ••••4521 ») est en clair, avec la destination d'un
  compte PI-SPI (numéro de compte et participant, en clair par construction). **Choix par défaut appliqué (D-1073-6) :**
  la facture imprime l'empreinte visible (et, pour un compte PI-SPI, sa destination), le titulaire et le fournisseur ;
  jamais le clair. Un payeur qui doit virer sur un RIB complet ne le lit donc pas sur la facture. Si le PO veut le RIB
  complet imprimé : une donnée **non secrète** « numéro imprimable » déclarée avec le compte dans `paiement` (tracée
  comme la déclaration), publiée par le même fait — une story de `paiement` (B), jamais un déchiffrement.

- **Q-D-14 (2026-11-24, STORY-1076) — Les repères de l'analyse financière sans source citable.** Seuls trois des 19
  indicateurs ont une norme publiée par une source citable sur la même formule (BCEAO, accords de classement, mars
  2020 : autonomie financière ≥ 20 %, liquidité générale ≥ 1, marge nette positive) ; ils sont livrés. **Choix par
  défaut appliqués :** (1) les seize autres restent **sans repère** (« aucun repère déclaré ») jusqu'à une source
  citable par indicateur (exigences écrites d'une banque, Q-SC-1 / STORY-1085 ; étude sectorielle BCEAO ou INSEED ;
  validation écrite d'un expert-comptable inscrit) ; (2) **pas** de 20ᵉ indicateur « capacité de remboursement à la
  formule BCEAO » (dettes financières / CAFG ≤ 4 ; l'indicateur publié divise par l'EBE, D-1076-8) ; (3) la norme de
  liquidité s'applique **à tous les secteurs**, télécommunications comprises (la BCEAO cite leur « cas particulier »
  sans le chiffrer). Détail : `stories/STORY-1076.md`.

- **Q-D-13 — choix par défaut appliqué par STORY-1072 (2026-11-24) : D a porté `prospera-expert-comptable` le temps de
  la story (#11) ; le dépôt reste sans titulaire.** Énoncé d'origine :
- **Q-D-13 (2026-11-24, STORY-1071, pour STORY-1072) — Qui tient `prospera-expert-comptable` ?** Le dépôt n'a pas de
  titulaire (plan maître §2) ; la demande de B (STORY-1103) y place le consommateur de `kyc.correction.requested@1`, à
  côté de celui de `kyc.status.changed` (les trois e-mails KYC du cabinet en partent). **Choix par défaut : D le porte**
  avec le modèle `kyc-dossier-renvoi-correction` de `notification` (STORY-1072), le temps de cette story ; le dépôt ne
  change pas de titulaire pour autant. À trancher par l'utilisateur avant 1072 si un autre groupe doit le tenir.

- **Q-D-12 — répondue par l'utilisateur le 2026-11-24 (après le lot 6), appliquée par STORY-1073.** « La fiche légale
  de l'organisation est normalement renseignée lors de la création d'un dossier. » Vérifié sur `origin/dev` de
  `dossier-service` : chaque organisation a son **dossier propre** (`estLeCabinet: true`, posé par le consommateur
  d'`identity.org.created`, un seul par organisation, ni supprimable ni détachable, aucun filtre de métier) qui porte
  `raisonSociale`, `sigle`, `formeJuridique`, `nifSociete`, `rccm`, `numeroCnss`, `capitalSocial`, `adresse`, `email`,
  `telephone`, `regimeFiscal`, `systemeComptable`. Mais `dossier.created` / `dossier.updated` (`DossierEtatV1`) n'en
  publient ni le NIF, ni le RCCM, ni la forme juridique, ni le capital, ni l'adresse ; et le RIB n'est dans aucun
  dossier. **Décision de l'utilisateur (« fais-le comme tu le vois ») — D-Q12-1 : une seule source par donnée.**
  L'identité légale vient du dossier propre de l'organisation (`dossier-service`) ; les coordonnées de paiement
  imprimées (RIB, Mobile Money) viennent des **comptes d'encaissement** de `paiement` (STORY-242, FR-P01 → P03, NFR-1 :
  titulaire identifié, saisie tracée, secrets au coffre), et non d'un champ neuf du dossier (un second registre de
  comptes) ni de la saisie du DAF (une troisième copie ; le changement de RIB est la fraude classique de la facture).
  Il ne reste au DAF que le choix du ou des comptes imprimés (un compte par défaut). La saisie de D-1065-2 devient ce
  choix, et la fiche saisie en 1065 cesse d'être lue dès que les deux sources sont publiées. Demandes à B ci-dessus
  (« Demandes aux autres groupes », 2026-11-24, fiche légale) ; story de D : **STORY-1073**, placée après 1072.
  — Énoncé d'origine :
- **Q-D-12 (2026-11-24, STORY-1065) — Qui tient la fiche légale de l'organisation (raison sociale, forme juridique,
  capital, siège, NIF, RCCM, régime fiscal, RIB, compte Mobile Money) qu'imprime chaque facture ?** FR-44 la veut « lue
  de la fiche de l'Organisation », mais aucun service ne la porte : `auth` publie le nom, le pays et le logo
  (`identity.org.*`), `kyc` ne publie aucune donnée déclarée. **Choix par défaut (D-1065-2) : le DAF la saisit dans les
  paramètres versionnés de `facturation`** (`PUT /api/v1/facturation/parametres`, droit `facturation:parametres:modifier`),
  jamais en dur ; le jour où un propriétaire la publie (`auth`, ou une fiche de l'organisation du moteur), `facturation`
  la lit. **Et A-1 reste à faire** : la liste de travail des mentions (quatorze codes, toutes exigées par défaut) et la
  durée de conservation (10 ans) attendent l'expert-comptable du client avant la recette de la facture ; elles se
  corrigent par le même paramètre, sans développement.

- **Q-D-11 (2026-11-18, STORY-1060) — Quels jours fériés le calendrier par défaut déclare-t-il ?** Choix par défaut
  (D-1060-4) : du lundi au samedi travaillés ; dix jours fériés légaux du Togo que l'on sait dater : 1er janvier, lundi
  de Pâques, 27 avril, 1er mai, Ascension, lundi de Pentecôte, 21 juin, 15 août, 1er novembre, 25 décembre. Les fêtes
  musulmanes (Aïd el-Fitr, Tabaski, Maouloud s'il est chômé) se déclarent par l'organisation en `DATE`, chaque année.
  **À confirmer** : la liste, et le 13 janvier. Une organisation la change par `PUT /api/v1/terrain/parametres`.

- **Réponses de l'utilisateur (2026-11-18, journal de A, « → D »)** : Q-D-1 → Q-D-8 et Q-D-10 **confirmées** (les choix par
  défaut tiennent ; Q-D-7 : vérifier que « SAREX » est bien fictif ; Q-D-8 : l'utilisateur cherche des documents
  générables pour le jeu) ; **Q-D-9 renversée** ⇒ STORY-1060 ; Q-D-10 : la reprise du dernier numéro de facture
  (`facturation.suite-numerotation@1`) se pose avant la première facture d'un client qui quitte Sage.

- **Q-D-10 (2026-11-17, STORY-1059) — Une organisation qui n'a rien à reprendre de Sage émet-elle ses factures dès
  `FAC-AAAA-000001` ?** AD-5 veut que la série des factures reprenne le dernier numéro de Sage, posé une fois par la
  Reprise (`facturation.suite-numerotation@1`), et refuse l'émission tant qu'elle ne l'est pas
  (`NUMEROTATION_NON_INITIALISEE`). La Reprise de la facturation (EPIC-244) n'existe pas encore. **Choix par défaut : la
  série démarre à 0** (essai, démonstration, client sans Sage) ; la reprise devra se poser avant la première facture
  d'un client qui migre (EPIC-244 refusera une initialisation après elle). Alternative : refuser toute facture tant que
  la suite n'est pas posée, au prix de bloquer l'essai.

- **Q-D-9 (2026-11-17, STORY-1058) — Les jours d'un plan de journée du jeu sautent-ils le seul dimanche ?** **Renversée par l'utilisateur le 2026-11-18** :
  un calendrier propre à chaque organisation ⇒ STORY-1060. Le jeu dit
  « aujourd'hui et les dix jours ouvrés suivants » (FR-9). **Choix par défaut : le dimanche est chômé, le samedi
  travaillé** (commerce de gros au Togo) ; les jours fériés ne sont pas sautés. Alternative : un calendrier en
  paramètre de l'organisation (C6), qui changerait la résolution à l'import.

- **Q-D-8 (2026-11-17, STORY-1057) — La vérification C13 `objets-de-l-annexe-c` est-elle verte sans documents
  (C-10) ?** Le générateur du jeu n'en produit pas. **Choix par défaut : `VERT`**, C-10 nommé `SANS_OBJET` dans le
  détail (avec C-18 et C-19, exports tirés de Prospera, jamais déposés au LC) ; demande à C pour les documents.
  Alternative : `ORANGE` (le moteur n'installerait plus le LC fictif) tant que le jeu n'a pas de documents.
- **Q-D-7 (2026-11-17, STORY-1057) — Les noms de l'annexe E (« Estelle Lawson », « Komlan », « SAREX ») sont-ils à
  garder ?** Ce sont ceux de la démo d'origine ; le jeu fictif en a d'autres (Estelle Kpodar, Koffi Mensah, cabinets
  fictifs). **Choix par défaut : la recette lit la personne par son rôle dans le jeu**, la part du LC ne juge aucun nom
  (D-1057-8). Alternative : le générateur de C reprend les noms de l'annexe (s'ils sont fictifs, FR-202).

- **Q-D-6 (2026-11-17, STORY-1054) — Quels messages à l'assuré demandent son consentement ?** FR-19 veut un
  consentement par finalité ; FR-36, FR-48 et FR-18 font des étapes du dossier des messages dus. **Choix par défaut :
  seul le numéro officiel (« assuré (information) », FR-146) est facultatif** (`INFORMATION_DU_DOSSIER`, échec
  fermé) ; les relances de pièces restent du suivi obligatoire (D-1054-6). Alternative : rendre les relances
  facultatives aussi (une ligne de la table des finalités).
- **Q-D-5 (2026-11-17, STORY-1053) — Quel droit change les paramètres de `commande` ?** AD-12 nomme le DG et
  `DIST_ADMIN` ; l'annexe B n'a pas de droit pour ce geste. **Choix par défaut : un droit propre,
  `commande:parametres:modifier`, donné au DG et à `DIST_ADMIN`** (D-1053-7), comme `commande:plafond:deroger` l'a été le
  13/11. Alternative : se contenter d'un droit existant (`dashboard:alerte:configurer`, qui va déjà au DG et à
  `DIST_ADMIN`), au prix d'un sens détourné.

- **Q-D-4 (2026-11-17, STORY-1047) — La commande se juge-t-elle sur l'encours certain ou sur l'encours affiché ?** Le
  PRD dit qu'un encaissement déclaré (espèces, virement) « diminue l'encours affiché » et que le blocage « lit le reste
  dû confirmé », sans trancher pour le plafond. **Choix par défaut : l'encours certain** (D-1047-2) : un encaissement
  déclaré mais non confirmé ne libère pas de crédit ; celui qui déclare ne confirme pas (FR-P60).
- **Q-D-1 (2026-11-16, STORY-1031) — Le KYC dans la garde de `reseau` en mode « sur site ».** La spine (AD-10)
  exige le KYC Money Vibes de l'organisation ; une instance installée chez le client (EPIC-148) n'aura pas forcément
  de `kyc-service`. **Choix par défaut : KYC exigé partout** (D-1031-2), à revoir avec l'agent d'instance.
- **Q-D-2 (2026-11-16, STORY-1034) — Q3 du PRD réseau** : une personne peut-elle être affectée à des nœuds de branches
  différentes ? **Choix par défaut : oui** (avis du PRD, le superviseur itinérant ; D-1034-1).
- **Q-D-3 (2026-11-16, STORY-1035) — Qui est la racine de l'autorité sur les portées ?** Sans racine, personne ne peut
  attribuer la première portée (AD-8 : nul n'attribue plus que la sienne). **Choix par défaut : le `TENANT_ADMIN` de
  l'organisation**, qui détient par son rôle une portée totale pour la gouvernance, non publiée (D-1035-3). Les portées
  « totales » attribuées à quelqu'un d'autre lèvent l'alerte CM-2.

## Pièges rencontrés

- **FE-170 (18-19/12)** : (1) **masquer un compte au plan d'un dossier** : seul un compte du modèle du cabinet se
  masque (`COMPTE_PROPRE_INTROUVABLE` sinon) ; un gate « hors plan » crée d'abord un compte propre du cabinet.
  (2) **activer, déplacer, désactiver une règle font une version** sans changer son contenu : ne pas comparer
  `dernierEssai.version` à la version courante pour une règle active. (3) Le portefeuille d'un cabinet de gate compte
  aussi le dossier du cabinet lui-même : choisir le dossier explicitement dans un sélecteur. (4) Sortie de Python sous
  Windows en cp1252 : un `grep` UTF-8 ne la voit pas (`LC_ALL=C grep -a`).
- **FE-171 (18-19/12)** : (1) **une caisse ne devient jamais créditrice** : la contrepartie d'un gate qui valide va en
  banque (521, journal BANQUE). (2) **`GET …/journaux` rend `PlanDeJournauxDto { journaux }`**, pas un tableau. (3) Un
  sous-compte d'une racine publiée (699999) est accepté au plan arrêté : le compte « hors plan » d'un gate est sans racine
  (801100). (4) `getByText("Validée")` trouve aussi « Validée par … » : `exact: true`. (5) `next build` Turbopack refuse
  la jonction `node_modules` d'un worktree : `--webpack`.
- **FE-172 (18-19/12)** : (1) **capture `fullPage` de l'app** : la page défile dans son cadre, pas dans la fenêtre ; la
  capture ne montre que le haut — amener la zone testée dans le champ (`scrollIntoView`) avant chaque capture.
  (2) **`verrou-d.sh` attend 3 h au plus** : un lot « jamais pris » ne tourne pas, la passe continue sans lui ; deux
  scripts d'une même marque peuvent se croire tous deux titulaires — une marque par file (`FE-172`, `FE-172r`, `FE-172s`).
  (3) **réécrire un fichier en Python sous Windows** (`write_text`) passe les fins de ligne en CRLF : écrire en octets ou
  `newline="\n"`.

- **STORY-1206 (09/12)** : (1) **mutations tuées par leur `timeout`** : le mutant en cours reste appliqué ; restaurer
  au commit, rejouer à partir du mutant coupé. (2) **`docker run -i` sous `timeout`** : le conteneur survit au client ;
  le nommer et le `rm -f`. (3) **jonction `node_modules` dans un worktree temporaire** : `git worktree remove` la suit
  et efface la cible ; `rmdir` de la jonction d'abord. (4) **compte « sans racine » de socle** : `999999` a la
  racine `99` au plan SN (modèle créé, dix tests en cascade) ; prendre `801100`.
- **STORY-1205 (08/12)** : (1) **coder contre une signature demandée à B** : copie locale non committée de la signature,
  commit des seuls fichiers de D, puis rebase sur le SHA de B avant les preuves finales. (2) **Un nom de DTO déjà pris**
  dans un autre module : la garde OpenAPI des homonymes rougit ; renommer.
- **STORY-1183 (08/12)** : (1) **le poste mis en pause pendant une preuve** (~18:10 → 22:12 à l'horloge du conteneur) :
  le `timeout` ne compte pas le temps suspendu ; le verrou est resté pris de fait 18:01 → 22:27, la preuve a repris seule
  et l'a rendu à zéro conteneur. (2) **Une borne de mutations trop courte** (11/21 avant la fin du créneau) : reprise par
  `mutations-1183.mjs --e2e --depuis=11` dans un second créneau. (3) Deux filtres qui se doublent (service et règle pure)
  font des mutations équivalentes : ne lister que celles qu'un test peut voir.
- **STORY-1204 (08/12)** : (1) **une mutation qui rougit par la compilation** (`noUnusedLocals`, narrowing perdu) : 5 sur
  31, réécrites. (2) **Le script Docker lancé tôt** attendait le verrou depuis 2 h (B puis C) : relancé avec une nouvelle
  attente (aucun verrou pris par l'ancien : son `trap` ne s'arme qu'après la prise).
- **STORY-1203 (08/12)** : (1) **`DOCUMENT_SERVICE_URL`** est exigée par la configuration du socle de la comptabilité
  (8 tests tombés avant toute assertion). (2) **Mutations rouges par la compilation** (`noUnusedLocals`, `unknown` d'un
  `catch`) : 6 sur 36, réécrites en conditions fausses à l'exécution. (3) **Python en mode texte écrit des CRLF** :
  `newline=''`, `--ignore-cr-at-eol`, `prettier`.
- **STORY-1189 (08/12)** : (1) **une mutation qui rougit par la compilation** ne prouve pas l'assertion (P3 → P3b).
  (2) **Le redémarrage du poste (11:13) a tué les scripts `nohup`** : fichier de résultat vide, verrou pris avant le
  redémarrage orphelin ; repartir du fichier d'état du scratchpad. (3) `noUnusedLocals` : retirer une ligne laisse
  un import inutilisé, la mutation ne compile pas (S1) : la neutraliser par `void …`. (4) TVA facturée : la
  comptabilité crédite 4431 pour des MARCHANDISES, 4432 pour des prestations ; une attente de preuve se lit dans le
  code du consommateur (spec du socle corrigée).
- **STORY-1188 (07/12)** : (1) **un banc qui double le service appelé ne prouve pas son contrat** : le canal `SMS`
  passait les bancs de 1186 et 1188 et rendait 400 sur la vraie `notification` (`sms` attendu) — la recette de bout
  en bout l'a trouvé. (2) **Une facture de banc sans adresse du client** : `409 MENTION_OBLIGATOIRE_MANQUANTE`.
  (3) **Le cache de construction peut avoir disparu** : `up --build` de la recette a tout reconstruit (12 min).
  (4) **`nohup … &` lancé par un appel d'outil peut survivre en silence** : deux copies d'un même script de preuve
  ont écrit dans le même fichier ; lancer un script autonome une seule fois, en tâche de fond suivie.
- **STORY-1187 (02/12)** : (1) **une mutation survivante derrière une clé unique** : le comportement visible ne
  change pas (l'index refuse le doublon), seul le bilan du passage le trahit — l'asserter (`dejaTraitees`).
  (2) **`noUnusedLocals`** : un mutant `true || …` laisse un import sans usage et ne compile pas. (3) **Le
  planificateur balaie toute la base** : arrêter les modèles d'un scénario de banc avant le suivant.
- **Demande 3 de C (1089, 02/12)** : `kafka-consumer-groups.sh --reset-offsets` refuse tant que le groupe est
  `Stable` — un `docker stop` du service ne suffit pas, il faut attendre l'expiration de la session du membre (ou
  arrêter le service, attendre `Empty`, puis remettre les offsets). Créer le topic **avant** de lever le service :
  un consommateur abonné à un topic absent attend le rafraîchissement des métadonnées.
- **STORY-1186 (02/12)** : (1) **les bancs d'intégration de `ventes` chargent `AppModule`** (client Kafka natif) :
  intégration sous Node 24 seulement, Mongo sur un réseau Docker à part ; `--forceExit`, sinon `jest` garde le verrou
  après un `beforeAll` en échec. (2) **Défense en profondeur** : une mutation isolée peut être équivalente ; muter le
  point sans double et ajouter le test qui manque. (3) **`@Get()` porte le chemin `/`** (l'aide `routesDe` de
  l'invariant d'accès écrivait une double barre). (4) **Git Windows et `MSYS_NO_PATHCONV=1`** : `git -C /c/…`
  ne trouve plus le dépôt ; chemin `C:/…`.
- **STORY-1185 (02/12)** : (1) **les faits `dossier.*` d'un dossier client ne portent pas la fiche légale** (liste
  blanche de 1073) : un banc d'intégration qui sème une projection plus riche que les faits ment ; seule la pile l'a
  vu. (2) **Le catalogue n'OUVRE un module qu'avec un référentiel de sa famille** : le plan reste `EN_ATTENTE`,
  vérifications déjà `VERT`. (3) **Paramètre par défaut qui avale `undefined`** et **cache des droits par membre**
  (déjà vus à 1180 et 1065) : revus dans les bancs. (4) **Kafka `unhealthy`** au lever d'un service sur un poste
  chargé : attendre Kafka sain avant la recette ; **démarrage à froid** de la pile de recette : 15 min, d'où un
  dépassement des 30 min sous le verrou (B et C prévenus). (5) **Une boucle d'attente sur un fichier de résultat
  d'un passage précédent** sort aussitôt : vider le fichier ou attendre le « FIN » du bon script. (6) **Éditer un
  script bash qui tourne** le corrompt : l'arrêter d'abord.

- **STORY-1173 (02/12)** : (1) **`forbidNonWhitelisted` et champs de classe ES2023** : une propriété de DTO sans décorateur
  de validation (la partie `fichier` d'un multipart, gardée pour l'OpenAPI) existe sur l'instance et rend 400 ; un DTO de
  documentation à part pour `@ApiBody`. Seul le socle l'a vu : écrire une spec du contrôleur en multipart. (2) **Suites
  du socle de la comptabilité dans une même base** : elles comptent leurs collections (1158 attend zéro export) ; une base
  par suite. (3) **Mutants `if (false)`** : `tsc` les refuse (code inaccessible, membre privé inutilisé) ; une condition
  fausse à l'exécution. (4) **Heredoc vers `python` dans l'outil Bash** : les barres obliques inverses doublées y sont
  réduites ; écrire les scripts par l'outil d'écriture.

- **STORY-1180 (02/12)** : (1) **`TRUSTED_PROXIES` : un sous-réseau nommé (`uniquelocal`) est refusé au démarrage sous
  `NODE_ENV=production`** (dossier, document ; D-133-5) — déclarer un CIDR ou l'adresse du BFF ; (2) **l'appartenance du
  client arrive à `notification` par Kafka**, aucune route ne la montre : une demande créée juste après l'activation
  peut ne prévenir personne ; (3) **le lecteur de factures prend la première occurrence** de chaque motif (numéro avant
  tout autre « FACTURE », date en « EMISE LE ») ; (4) **heredoc Python par l'outil Bash** : un `\n` écrit dans le
  script est arrivé en vrai saut de ligne — un script Python s'écrit par l'outil d'écriture.

- **STORY-1179 (02/12)** : (1) **les limites par IP des services voient le BFF** — derrière un relais, tous les clients
  ont l'adresse du BFF (429 de `notification` sur la pile) : `X-Forwarded-For` relayé et `TRUSTED_PROXIES` au déploiement
  (D-1179-12). (2) **Mutation qui fait attendre une réponse qui ne vient pas** : jest ne sort jamais, et le lanceur
  (`subprocess.run` avec `capture_output`) reste bloqué au-delà de son délai ; `--forceExit` et un délai côté client
  désormais (un processus jest de la première campagne est resté bloqué sur le poste). (3) Répondre avant la fin d'un
  corps : le client lit `ECONNRESET` ; jeter le reste (borné), puis répondre. (4) La garde CORS du BFF lit
  `headers['…']` : lire `Content-Length` et `Transfer-Encoding` par déstructuration.

- **STORY-1178 (01/12)** : (1) **poste partagé** — jest par défaut prend sept workers ; deux campagnes de mutations en
  parallèle ont mis le poste à 100 % et fait dépasser leurs délais aux piles de B et de C (consigne du coordinateur) :
  `npx jest --maxWorkers=2`, une campagne à la fois, jamais deux suites lourdes en parallèle. (2) Mutations qui ne
  compilent pas (`noUnusedParameters`, rétrécissement des unions de littéraux) : rouges à tort, lues « 0 total » ou à un
  total de tests réduit ; réécrites. (3) Des membres du cabinet créés en base pour une preuve ne sont pas connus de
  `notification` : poser leur projection (`org_membres`, `utilisateurs`).

- **STORY-1212 (01/12)** : (1) dans `envois`, `destinataireRef` d'un envoi e-mail par la porte interne est l'ADRESSE
  résolue, pas l'identifiant (la cloche garde l'identifiant) : un pilote qui compare aux identifiants rougit à tort.
  (2) Une mutation qui rougit sur « Test suite failed to run » n'est pas forcément une compilation : l'invariant du
  catalogue de socle (`Catalogue de socle incohérent`) jette au chargement — c'est un vrai rouge ; lire le message.

- **STORY-1177 (01/12)** : (1) un `npm ci` sous Node 25 échoue sur le client Kafka natif de Confluent : `npm ci
  --ignore-scripts` suffit aux unitaires purs ; tout ce qui charge le client natif (`app-cablage`, consommateurs) se
  juge sous Node 24. (2) Une mutation qui laisse un import, une variable ou un paramètre sans usage casse la compilation
  (`noUnusedLocals`, `noUnusedParameters`, « Tests: 0 total ») : elle ne compte pas, la réécrire en gardant l'usage.
  (3) Dans un script de preuve, un sujet d'e-mail encodé (RFC 2047) se décode en joignant deux mots encodés adjacents
  (§6.2) : sinon « le  08/12/2026 », « 20 26 » et un faux KO. (4) Le poste peut se suspendre des heures : une boucle
  d'attente du verrou bornée en nombre d'essais (60 × 120 s) tient, une borne en temps mural non.

- **STORY-1213 (`document-service`)** :
  - **`noUnusedLocals` : une mutation qui retire un usage casse la compilation** (`TYPE_OCTETS`, un paramètre, un
    import devenus inutilisés) : `ts-jest` rend « Test suite failed to run », un faux rouge. Muter en gardant l'usage
    (`… && false`, `… && Date.now() < 0`), et classer « COMPILE » toute sortie qui contient `error TS`.
  - **`prettier --write test/utils`** réécrit en LF les utilitaires voisins (CRLF dans le worktree) : `git checkout`
    de ceux qu'on n'a pas touchés avant le commit.
  - **Un 413 avant la lecture du corps** : `supertest` qui envoie 20 Mio reçoit `EPIPE`, pas la réponse. Le prouver
    par une requête `http` brute qui n'envoie qu'un premier morceau, puis lit la réponse (`Connection: close`).
  - **`structuredClone` perd le prototype d'un `ObjectId`** (`toHexString` absent) : copier à la main dans les doubles.
  - **LibreOffice dans l'image** : +575 Mo, et la construction de l'image runtime passe de 2 à environ 12 min sous le
    verrou ; prévoir la pile dans le même script que la construction.

- **STORY-1176 (`document-service`)** :
  - **N'éditer aucun fichier source pendant que le script de mutations tourne** : il restaure chaque fichier à la copie
    lue AVANT sa mutation ; une édition faite entre-temps est perdue en silence (un test neuf rougit alors partout, et
    tous les « rouges » qui suivent sont faux) : refaire la passe.
  - **Un index unique sur un tableau de sous-documents** compte une clé nulle par ligne vide : il bloquerait deux
    demandes qui ont chacune une ligne sans pièce. Indexer un tableau de valeurs seules (`piecesRattachees`), partiel
    (`$type: 'string'`), et ne jamais garder un tableau vide (`$unset`).
  - **Une commande au premier plan passe en arrière-plan après 180 s** : attendre par boucles de 160 s au plus.

- **STORY-1175 (`document-service`)** :
  - **Aucune suppression dans `piece-extraction.repository.ts`** (`piece-conservation.spec`, rouge seulement sous Node 24 :
    sous Node 25 la suite a déjà deux rouges connues, CRLF et chemins) : pour un dépôt « tout ou rien », écrire l'objet
    d'abord, la ligne ensuite.
  - **Toute route neuve se classe au recensement** de `test/dossier-portee-collaborateur.e2e-spec.ts` (batterie, hors
    portée justifiée, ou portée du cabinet), sinon l'e2e rougit.
  - **Le script de mutations met sa sortie en tampon** : `python -u`, et ne rien committer pendant qu'il tourne (il
    modifie l'arbre de travail). Une mutation qui casse la compilation sort « 0 total » : la réécrire.
  - **Kafka `unhealthy` sous la charge du poste** (mutations et constructions d'images en même temps) : surcouche
    `healthcheck` plus patiente (`start_period` 60 s, 40 essais) et attente explicite de Kafka avant les services.

- **STORY-1174 (`auth-service`, `dossier-service`)** :
  - **Une recherche qui pose `filtre.$and = …` après `...filtrePortee(p)` écrase la portée** si la portée elle-même
    passe par `$and` : toujours concaténer (`[...(filtre.$and ?? []), ...et]`). De même, un `_id` étalé après une
    portée qui porterait `_id` la remplacerait : d'où le `$and` de la portée du client.
  - Mutations qui ne compilent plus (« `Tests: 0 total` » ou une suite qui ne se lance pas, comptée « rouge » par le
    script) : `&& false` sur une condition, un import devenu inutile (`INDEX_DIRIGEANT`, `VERTICAL_CABINET`), un
    paramètre plus lu — les réécrire en gardant la lecture (`… + 'x'`, `organisationId.length < 0 ? … : {}`), et lire
    la ligne `Tests:` avant de croire le rouge.
  - Un paramètre par défaut d'une fonction d'essai (`roleMetier = 'CLIENT_DIRIGEANT'`) avale un `undefined` voulu :
    prendre `null` comme « absent ».
  - Un `python - <<'EOF'` dont le texte contient des apostrophes typographiques et des `$` a été refusé par le
    shell : écrire le texte dans un fichier (outil d'écriture), puis le lire.

- **STORY-1172 (`auth-service`)** :
  - Le poste mélange les fins de ligne : les fichiers de 1171 sont en LF dans le worktree, les autres en CRLF ; un script
    d'édition doit lire la fin de ligne de CHAQUE fichier (`chr(13)+chr(10) in t`) avant de chercher son ancre.
  - `password.service.spec` (bcrypt coût 12) rougit sous Node 24 quand le poste est chargé (délai de 5 s de Jest) : le
    rejouer seul, puis la suite en `-w 1`, avant de le croire rouge.
  - Les identifiants d'organisation arrivent sous trois formes (chaîne, `ObjectId`, objet de test `{ toHexString }`) :
    `new Types.ObjectId(typeof id === 'string' ? id : id.toHexString())` les prend toutes.

- **Demandes 1142 / 1168 (`dossier-service`, le miroir des paquets)** :
  - `registre-pays.coherence.spec` cherche le manifeste de dépôt dans `<racine>/fiscal-service` ; sur ce poste le dépôt
    s'appelle `prospera-fiscal-service` : le recalcul se fait sans paquet de dépôt et « le registre recalculé … MÊME
    statut » rougit sur le Togo (`depot` DSF), sur `origin/dev` comme après. Rouge du poste, sans rapport avec le miroir ;
    les confrontations à bilan et balance, elles, sont jouées (les deux dépôts sont côte à côte).
  - La garde lit les **checkouts** voisins (`bilan-service`, `balance-service`), pas `origin/dev` : vérifier qu'ils sont
    sur `origin/dev` avant de croire un vert ou un rouge (au 01/12 : bilan `e9d89db`, balance `d4c4620`, oui).
  - `npm ci` sous Node 25 : `--ignore-scripts` (binding de Confluent) ; les 6 suites qui chargent le client Kafka natif
    ne se lancent pas — Node 24 dans Docker les joue ; inutile ici (aucune ne porte sur le registre des pays).
- **STORY-1171 (`auth-service`)** :
  - `npm ci` d'un worktree neuf sous Node 25 échoue sur le binding de Confluent (Visual Studio absent) : `npm ci
    --ignore-scripts`, puis **`npm rebuild bcrypt`** (sans lui, toute suite qui charge `PasswordService` ne se lance pas).
    `app-cablage.invariant.spec` et les trois suites Kafka restent rouges sous Node 25 : Node 24 dans Docker les joue.
  - Une preuve HTTP qui enchaîne les connexions bute sur `@Throttle` du login (**5 par minute et par IP**, l'adresse est
    la même depuis le conteneur) : respirer 61 s entre les lots.
  - Une mutation qui rend un paramètre inutilisé (`userId`, `origin`, une variable lue) ne compile plus (`Test suite
    failed to run`) : la réécrire en gardant la lecture (`${userId.length}`, `origin ? undefined : undefined`).
  - `eslint --fix` retire une assertion de type devenue inutile (`as unknown as X`) et laisse l'import orphelin.
  - Un test « aucun secret » doit choisir des secrets qui ne peuvent pas apparaître par hasard (un code `000000` dans un
    identifiant hexadécimal) ; un conteneur témoin d'`auth-service` refuse de démarrer sans
    `PASSWORD_RESET_URL_TENANT` et `…_PLATFORM` avant même de lire la variable éprouvée.

- **Demandes de C sur notification** :
  - (1) **Un `@InjectModel` de plus dans `EnvoisService` fait tomber trois suites e2e en entier** (`envois`,
    `appel-de-service`, `rail-notification` construisent le service à la main, modèle par modèle) : STORY-651 l'avait
    oublié, et le rouge est resté invisible jusqu'à 1165. Après tout ajout au constructeur, `grep -l getModelToken test/`
    et fournir le modèle partout (faux `collection()`).
  - (2) **Les quatre suites se jouent aussi sous Node 25** (aucune ne charge le binding Kafka natif) : un rouge e2e de
    notification se diagnostique sans Docker ; la preuve de la suite complète reste à l'étage `verification`.

- **Demande A GED (2, 3, 5)** (`document-service`) :
  - (1) **Changer le manifeste `ged` exige de changer son empreinte notée** (`src/socle/manifestes/sources-des-manifestes.ts` :
    commit de stories et sha256 des octets LF) : la garde rougit toujours sous Node 25 (CRLF), on ne la voit qu'à l'étage
    `verification`. Calculer `git show origin/main:manifestes/ged.manifest.ts | sha256sum`.
  - (2) **Un `MinIO` neuf n'a pas `kyc-documents` : `document-service` reste `unhealthy`** (D-1087-14, piège de C) :
    `docker run --rm --network grp-d_default --entrypoint sh cgr.dev/chainguard/minio-client:latest-dev -c 'mc alias set
    m http://minio:9000 minioadmin minioadmin && mc mb -p m/kyc-documents'` avant de lever le service.
  - (3) **`docker cp … conteneur:/tmp/x` depuis Git Bash** : le chemin est réécrit en chemin Windows (`ENOENT`) ;
    `export MSYS_NO_PATHCONV=1` dans le script.
  - (4) **Mutations qui rougissent au compilateur** (11 sur 32) : en plus de `noUnusedLocals` (piège FE-151 (1)), un
    `if (false)` ou `false && x` rétrécit le type à `never` dans la branche (`lot.lotId` n'existe plus) ; muter par une
    comparaison impossible mais typée (`f.numero === 'JAMAIS'`, `(domaine as string) === 'JAMAIS'`).

- **Demande A FE-151 (1)** (`document-service`) :
  - (1) **Toute la suite e2e de `document-service` passe sous Node 25 sur ce poste** (17/17 suites, 225 tests : aucune
    ne charge le client Kafka natif) ; seules les 3 suites unitaires connues rougissent (`ged.service.spec`,
    `piece-conservation.spec`, `sources-des-manifestes.spec`, CRLF et chemins `\`). Une preuve de la GED sans module,
    dépendance ni Dockerfile touché se fait donc sans Docker ni verrou.
  - (2) **Une mutation qui retire l'usage d'une variable rougit sur la compilation** (`TS6133`, `noUnusedLocals`) :
    5 des 13 premières mutations. Garder la variable lue (`.filter((m) => lisible(m) || true)`,
    `(droits.a(…) && false) ||`, `...(absents && {})`) pour qu'elle rougisse sur l'assertion.
  - (3) **Retirer un champ d'un `$set` ne l'efface pas en base** : la mémoire « remplacée » gardait la boîte d'avant
    (le double en mémoire, qui remplace l'objet entier, ne le montrait pas). Un champ facultatif absent du nouveau choix
    se met dans `$unset`, jamais aussi dans `$set` (Mongo refuse un chemin à la fois posé et effacé).

- **STORY-565** (fiscal) :
  - (1) **Changer la clé d'unicité d'une collection déjà en service demande une migration** : Mongoose crée le nouvel
    index au démarrage mais ne supprime jamais l'ancien, qui refuse alors la seconde portée (patron de 563). Créer le
    nouveau avant de supprimer l'ancien ; ranger la valeur par défaut sur les documents existants, sans quoi un filtre
    exact ne les lit plus.
  - (2) **Une mutation qui rend un paramètre inutile rougit en compilation** (`noUnusedParameters`, déjà le piège (4) de
    561) : cinq mutations de 565 l'ont refait ; les écrire en gardant chaque paramètre lu.
  - (3) **Un contexte de chiffrement (AAD) ou un périmètre d'audit qui gagne une dimension** : garder à l'octet ceux de
    l'existant (l'entreprise), sinon aucun secret déjà rangé ne se déchiffre plus ; seule la portée neuve nomme la
    dimension neuve.
- **STORY-562** (fiscal) :
  - (1) **Un heredoc bash qui contient un script Python avec des `${…}` et des apostrophes échoue** (« unexpected EOF »)
    sans rien écrire : les scripts d'édition vont dans un fichier (outil d'écriture), jamais en heredoc (le brief le dit).
  - (2) **Un `print` de Python sur la console Windows (cp1252) plante sur « → »** : le lanceur de mutations s'arrête au
    premier nom non ASCII (le fichier muté est restauré par le `finally`). Lancer avec `PYTHONIOENCODING=utf-8`.
  - (3) **Un script de porte copié dans `/tmp` du conteneur ne trouve pas `bullmq`** (`require` part du dossier du
    script) : `require(require.resolve('bullmq', { paths: [process.cwd()] }))`, avec `docker exec -w /app`. En local, le
    `dist` du scratchpad demande `NODE_PATH` vers les `node_modules` du worktree.
  - (4) **Une branche poussée ne se rebase pas sans force** : la travailler rebasée sous `-verif`, et pousser chaque
    commit sur la branche d'origine par un worktree temporaire (`git worktree add <scratchpad> MNV-<n>`,
    `cherry-pick`, push normal) ; le diff entre les deux n'est alors que les fichiers de l'autre groupe.
- **STORY-561** (fiscal) :
  - (1) **`eslint --fix` lancé sur un dossier entier (`src/application`) récrit aussi les fichiers de C** : il a retiré
    des assertions de type dans deux specs d'`obligations` (et `tsc` rougit, TS6133). Ne lancer `--fix` que sur ses
    fichiers, par leur nom ; vérifier `git status` après, et `git checkout --` ce qui n'est pas à soi.
  - (2) **Une e2e qui lit les paquets de dépôt rend 502 sous Node 25 local** : les copies sont en CRLF dans le worktree,
    leur empreinte ne correspond plus (`INTEGRITE_ARTEFACT`). Les réécrire en LF par `git show HEAD:<chemin>` le temps
    des preuves locales, ne jamais les committer, puis `git checkout --`.
  - (3) **`AbortSignal.timeout` sous Node 25** : l'erreur de `fetch` n'a pas toujours le nom `TimeoutError` ; il est
    parfois dans sa `cause`. Lire les deux.
  - (4) **Une mutation qui retire un opérande laisse un paramètre inutilisé** (`noUnusedParameters`) : elle rougit en
    compilation ; la réécrire en gardant le paramètre vivant (patron du piège (2) de 337).
  - (5) **Un script de preuve qui attend le verrou ne doit pas courir pendant les mutations locales** : le tuer avant
    qu'il prenne le verrou (aucun `trap` n'est encore posé, rien à rendre), lancer les mutations, puis le relancer.
  - (6) **Les suites d'un module ne voient pas le câblage du module racine** : un contrôleur neuf dont la garde
    (`DroitsFiscauxGuard`) exige `JournalHabilitations` passe ses propres specs et son e2e (module de test monté à la
    main), mais rougit `app-cablage.invariant.spec.ts`, et l'application ne démarrerait pas. Toute route sous
    `@ExigeDroitFiscal` : importer `HabilitationsModule`. Jouer la suite unitaire **complète** sous Node 24 avant la
    fusion, pas seulement celle du dossier.
  - (7) **`kill -TERM` d'un script de preuve pendant un `docker run` : le `trap … EXIT` ne court pas** (bash attend
    l'enfant ; `timeout` le tue). Ajouter `trap 'exit 143' TERM INT HUP` à côté du `trap … EXIT`. Sinon, nettoyer à la
    main (conteneurs, réseau, image, puis le verrou s'il est à soi) et prévenir B et C.
- **STORY-337** (fiscal) :
  - (1) **`eslint --fix` retire une assertion de type `as unknown as Port` qu'il juge inutile**, puis l'import de type
    devient inutilisé et `tsc` rougit (TS6196) : relancer `tsc` après chaque `--fix`, et retirer l'import.
  - (2) **Une mutation qui remplace un calcul par une constante laisse ses variables inutilisées** (`noUnusedLocals`) :
    elle rougit en compilation ; la réécrire en gardant les variables vivantes (`dernierJour(a, m) - 1`).
  - (3) **Ne pas jouer les mutations locales pendant la passe unitaire Node 24** : sous cette charge,
    `livrable-ac7.spec.ts` dépasse le délai de lecture du classeur (`CLASSEUR_TROP_COUTEUX`, 83 rouges) et chaque jest
    local prend une minute. Lancer les mutations après l'étape `UNIT24` du script (elles peuvent courir pendant l'e2e).

- **Suite de STORY-335** (fiscal) :
  - (1) **Le pilote §1.5 d'une route se monte dans l'image, jamais dans l'archive** : un fichier `*.conformite-spec.ts`
    copié dans l'archive serait joué par `test:conformite` sans la pile, et rougirait. Le monter (`--mount … readonly`)
    au seul `docker run` du pilote, sur le réseau de la pile (`grp-d_default`).
  - (2) **Le statut publié de l'outbox du fiscal est `SENT`**, pas `PUBLISHED` : le compilateur le dit (`OutboxStatus`).
  - (3) **Une mutation sur un décorateur ou sur un appel unique rougit d'abord en compilation** (`noUnusedLocals`,
    `noUnusedParameters`, TS1329 pour un décorateur sans paramètre) : garder l'import vivant (`empreinteHexadecimale(autre
    chose)`), ou nommer le paramètre `_cible`.

- **STORY-333** (fiscal) :
  - (1) **Un heredoc de bash qui contient du TypeScript ou du Python avec apostrophes casse la commande entière**
    (« unexpected EOF while looking for matching `'` ») : rien n'est écrit, et rien ne le dit. Écrire les fichiers et les
    scripts par l'outil d'écriture, puis les lancer (la règle du brief, vérifiée deux fois).
  - (2) **Un `'﻿'` écrit par un script Python dans une chaîne non brute devient un vrai BOM dans le source** :
    `no-irregular-whitespace` le refuse. Garder l'échappement dans le source (`/^﻿/u`).
  - (3) **Le service de cycle de C n'est pas exporté** par `ObligationsModule` : une story de D qui doit faire avancer
    une obligation, ou garder une transition, demande à C (export ou garde) au lieu de fournir le service dans son
    module. 333 a fourni la preuve et la règle dans un module qui n'importe pas `ObligationsModule`, pour que C puisse
    l'importer sans cycle.
- **STORY-332** (fiscal) :
  - (1) **Une mutation qui laisse une variable ou un paramètre inutilisé rougit en compilation, pas sur une
    assertion.** Avec `noUnusedLocals` et `noUnusedParameters`, supprimer un appel (`verifierEstampille(depot, courante)`)
    ou une lecture (`parCode.get(code)`) rend `courante` ou `code` inutilisés. Écrire la mutation en gardant l'usage :
    rendre la condition toujours fausse (`&& x < 0`), ou passer une valeur neutre (`{ ...courante, numero:
    depot.numero, … }`).
  - (2) **Une mutation restée verte peut révéler du code mort, pas un test manquant.** La garde « deux guidages actifs
    de la même version » ne pouvait jamais se déclencher : `analyserManifeste` refuse déjà deux entrées actives d'un même
    couple (`PAQUET_DEPOT_AMBIGU`). Avant d'écrire un test de plus, chercher si une couche plus basse tient déjà la
    règle. Si c'est le cas, retirer le code et le dire dans la fiche.
  - (3) Sous Node 25, les trois tests de régénération du classeur à l'octet (`paquet-tg-dsf-11/12/13`) rougissent tant
    que les copies de `completude-depot/assets/` sont en CRLF (le piège (1) de 331, qui vaut aussi pour ce dossier).
    Ils sont verts sous Node 24.
- **STORY-331** (fiscal) :
  - (1) **Les copies du paquet de dépôt en CRLF doivent être réécrites par `git show` pour les tests locaux.** Cela vaut
    aussi pour les deux copies neuves, `manifeste-formulaires.json` et `tg-tva-1.0.json`. Avec `core.autocrlf=true`,
    un fichier ajouté ou rebasé ressort en CRLF, et son sha256 ne correspond plus au manifeste. Sous Node 25, avant les
    suites, faire `git show HEAD:<f> > <f>` sur chaque copie de `paquets-depot/assets/` et de `completude-depot/assets/`.
    `git status` les dit alors « M » sans aucun diff (`--ignore-cr-at-eol` vide). Ne jamais les ajouter, et faire
    `git checkout -- <dossiers>` avant le commit et avant de rendre le worktree. L'archive LF de Docker n'a pas ce
    problème.
  - (2) **Un motif de mutation doit viser un texte unique dans le fichier, pas un texte partagé.** Un motif qui se
    trouve aussi ailleurs dans le fichier mute la mauvaise occurrence, ou les deux. La mutation rougit alors pour une
    autre raison que celle qu'elle prétend éprouver, ou ne rougit pas. Le script compte les occurrences (exactement 1,
    sinon il s'arrête), et le motif est élargi jusqu'à la ligne qui ne se trouve qu'à l'endroit visé.

- **STORY-330** (fiscal) :
  - (1) **Les copies du paquet de dépôt (`paquets-depot/assets/`, `completude-depot/assets/`) sont vérifiées par leur
    sha256 sur les octets LF du dépôt** ; avec `core.autocrlf=true`, le checkout les écrit en CRLF et les suites du
    livrable rougissent localement (« L'empreinte du paquet de dépôt ne correspond pas au manifeste »). Pour les
    tests sous Node 25, réécrire les blobs (`git show HEAD:<f> > <f>`) : `git status` les dit alors « M » sans aucun
    diff. Ne jamais les ajouter ; `git checkout -- <dossiers>` avant de rendre le worktree. L'archive LF de Docker
    n'a pas ce problème.
  - (2) **Une route neuve qui reçoit un fichier rougit la garde d'AD-13 de 560** (« une seule route reçoit un
    fichier ») : elle n'est vue qu'à la suite complète. L'ajouter à `ROUTES_DE_FICHIER` avec sa raison, dans la même PR.
  - (3) **Un motif de mutation écrit sur une ligne que prettier a coupée** n'est pas trouvé (« MOTIF INTROUVABLE ») :
    écrire le motif sur le texte formaté (retour à la ligne compris) et rejouer la mutation seule.

- **STORY-1141** (paiement, ventes) :
  - (1) **Le tamis du journal de paiement refuse une VALEUR qui a la forme d'un téléphone**, pas seulement un nom de
    champ (`verifierCeQuiNeDoitPasEntrerAuJournal`). Un numéro Mobile Money en clair ferait refuser l'opération entière.
    Le faux `EcritureDArgent` des specs existantes ne passe que le tamis « paiement » : un test neuf doit passer le
    tamis complet.
  - (2) **Karapace dit compatible le passage d'une propriété facultative à requise** quand elle existe déjà dans la
    dernière version. Il faut juger contre la version d'avant (`/compatibility/subjects/{s}/versions/1`).
  - (3) **Les suites e2e de paiement ne sont pas toutes vertes sur `dev`** (`health`, `notifications-webhook`). Avant
    de croire un rouge sien, monter `src` et `test` de `dev` dans la même image (`-v …:/app/src:ro`).
  - (4) **Une mutation qui laisse un import ou une variable sans usage ne compile pas** (`noUnusedLocals`). Il faut
    garder l'usage (`…length > 0`) au lieu de le supprimer.
  - (5) **Un `heredoc` Python qui écrit un motif `\+` ou un `'\n'`** casse le fichier écrit (JSON invalide, chaîne
    coupée). Le Write ou l'Edit le fait juste, comme le dit le brief.

- **STORY-349** (fiscal) :
  - (1) **Un redémarrage du poste tue la sous-session et ses boucles, pas le travail poussé** : la tête poussée et la PR
    restent, la preuve Docker non rendue se refait (vécu à 09:29 : le script n'avait pas pris le verrou ; relancé à
    09:41). Après un redémarrage, vérifier `docker ps -a`, `docker volume ls`, le fichier du verrou, puis relancer.
  - (2) **Les noms des sessions de groupe changent après un redémarrage** : `SendMessage` vers `moneyvibes-apps-86` /
    `-5e` échoue (« not reachable »). Ne pas deviner : le dire dans le rapport, la session de groupe relaie.
  - (3) **Un test de conformité qui compare la réponse entière** (`toEqual({ statut, version })`) rougit dès qu'un champ
    s'ajoute ; la conformité ne tourne que sous Docker, donc la faute ne se voit qu'au verrou. Chercher les `toEqual` sur
    la réponse modifiée dans `test/*.conformite-spec.ts` avant la passe, et compter les obligations mensuelles du vrai
    paquet (`TVA` **et** `RSH`) avant d'écrire une liste attendue.
  - (4) **Une borne de temps dans un test unitaire** (`libelle-imprime.spec.ts`, 500 ms) rougit sous la suite complète
    d'un poste chargé (851 ms chez C) : borner large (2000 ms), là où un comportement quadratique prendrait des minutes.
- **STORY-1140** (dixième passage de D dans `bilan-service`) :
  - (1) **`MSYS_NO_PATHCONV=1` et `curl.exe`** : dans un script de preuve, `curl -o /c/…` n'écrit rien (le chemin POSIX
    n'est plus converti, et `curl` est un binaire Windows). Passer les chemins de sortie par `cygpath -m`. Vécu : une
    pile saine sans aucune réponse enregistrée, rejouée.
  - (2) **Mutations sur un paramètre ou un import** : le service compile avec `noUnusedLocals` / `noUnusedParameters`
    (`TS6133`) ; une mutation qui supprime l'usage d'un paramètre de contrôleur ou d'une fonction importée ne compile pas
    (« 0 total », ou « 8 passed » sans la suite visée). La réécrire en gardant l'usage (`format === 'csv' ? undefined :
    format`, `slice(1)`).
  - (3) **`sed 's/…/\\uFEFF/'`** : `\u` est pour GNU sed « la lettre suivante en majuscule » ; il écrit `FEFF`. Écrire les
    échappements par un script Python ou par l'outil d'écriture (un BOM littéral dans un test rougit aussi
    `no-irregular-whitespace`).

- **STORY-1139** (neuvième passage de D dans `bilan-service`) :
  - (1) **Deux e2e comptent en dur ce que les invariants unitaires comptent aussi** : `bilan-dossier-portee-collaborateur`
    (contrôleurs gardés, dont ceux hors consolidation) et `instance-c13` (les objets de l'export, dans l'ordre). Un
    contrôleur niché ou une collection au plan C13 de plus ⇒ les mettre à jour avec `dossier-scope.invariant`,
    `plan-d-export.invariant` et `export-c13.spec` — sinon une seconde passe Docker (vécu ici).
  - (2) **Un nom de fichier qui finit comme un autre** : `reperes-analyse.controller.ts` finit par `analyse.controller.ts`,
    et le filtre `endsWith('analyse.controller.ts')` de l'invariant de portée en voyait deux. Filtrer avec le séparateur.
  - (3) **`analyse.agnosticisme` coupe les mots aux lettres accentuées** : « DERNIÈRE » donne le jeton `RE` (`` ne voit
    pas `È` comme une lettre), pris pour un code de poste. Pas de majuscules accentuées dans les commentaires du module.
  - (4) **La garde des objets opaques de `openapi-contract` attrape un `string | null` sans `type: String`** dans un
    `@ApiPropertyOptional` (publié `object`) : la poser sur chaque champ nullable d'un DTO de requête aussi.
  - (5) **Le verrou s'attrape mal à une minute d'intervalle** : B et C l'ont repris entre deux essais. Tenter toutes les
    10 s (journaliser une fois sur trente), et ne poser le `trap` de reddition qu'après la prise — un script tué en
    attente ne doit jamais effacer le verrou d'un autre groupe.

- **STORY-1138** (huitième passage de D dans `bilan-service`) :
  - (1) **Un champ neuf d'un producteur est « reçu et jeté » en silence** : la projection ne recopie que les champs que
    `versBalanceProjetable` connaît, et Mongoose (`strict`) retire du `$set` un champ que le schéma ne déclare pas —
    aucune erreur nulle part. Un test sur le **vrai schéma** (`new Modele({...}).toObject()`) le voit ; les tests de la
    projection, qui mockent le modèle, non.
  - (2) **La suite unitaire complète de bilan sous Node 24 a pris plus de 40 min** (12 min au 25/11) sous la charge du
    poste : le `timeout 2400 docker wait` du script l'a coupée à 286/369 suites, sans un rouge, et le conteneur a été
    retiré avec sa sortie partielle. Seconde passe sur la liste des suites restantes (`comm` des fichiers `*.spec.ts`
    et des lignes `PASS`). Attendre un conteneur par son état (`docker inspect -f '{{.State.Running}}'`) avec une borne
    large, et copier la sortie avant de le retirer.
  - (3) **`MSYS_NO_PATHCONV=1` casse le contexte de `docker build` en Git Bash** (« path "/c/Users/…" not found ») :
    passer les chemins de l'hôte par `cygpath -m` (contexte, `-f`, destination de `docker cp`).
  - (4) **`analyse.agnosticisme.spec.ts` balaie les commentaires du module d'analyse** : un mot de deux majuscules
    (« CE dossier ») y est pris pour un code de poste du référentiel ; et la liste des fichiers du module y est fermée
    (un fichier neuf s'y ajoute).
  - (5) Trois mutations sur dix-huit « rougissaient » à la compilation (constante de forme devenue inutilisée,
    rétrécissement de type perdu) : réécrites en gardant la constante lue (`!(FORME.test(x) || /^.+$/.test(x))`) et le
    type (`version as string`), puis tuées sur une assertion.

- **STORY-364** (le refus sourcé du dirigeant) :
  - (1) **Six mutations sur dix « rougissaient » sur une erreur de compilation**, pas sur une assertion. Trois causes :
    un `return` qui laisse du code mort derrière lui ; `if (false as boolean)` qui retire le rétrécissement du type (un
    `affiliation.motif` qui ne compile plus) ; une fonction ou un paramètre devenu inutilisé (`noUnusedLocals`,
    `noUnusedParameters`). Le script de mutations classe donc `COMPILATION` à part de `ROUGE`. Pour garder la mutation
    compilable : ajouter `&& (false as boolean)` à la condition plutôt que la remplacer, garder l'appel `(f(x), null)`,
    garder le paramètre lu `p.code.slice(0, 0)`, et préférer `if (objet) return …` (toujours vrai) à un `return` nu.
  - (2) Le piège (1) de 348 vaut aussi pour **`cat >> fichier <<'EOF'`** (environ 150 lignes de TS avec des `’`) : il
    échoue sans rien écrire. Ajouter un bloc de tests par l'outil d'édition.
  - (3) **La limite de 5 h de l'API** a interrompu la sous-session après les mutations, avant le commit, sans verrou
    tenu. La reprise s'est faite sans perte, depuis le worktree non commité. Commiter dès que les preuves locales sont
    vertes, avant la passe Docker.

- **STORY-348** (le calcul des cotisations et des retenues) :
  - (1) **Un heredoc de plus de ~180 lignes vers `python -`** échoue (« unexpected EOF while looking for matching `'` »)
    sans rien écrire : script par l'outil d'écriture, le bloc de texte inséré passé dans un second fichier.
  - (2) **`pgrep` n'existe pas dans Git Bash** : une attente `until [ -s f ] || ! pgrep …` sort aussitôt. Attendre sur
    le seul fichier de résultat (`timeout … bash -c "until [ -s f ]; do sleep 15; done"`).
  - (3) **Rien sur le worktree pendant un script de mutations** : un `prettier`, un `tsc` ou un `jest` lancé à côté lit
    le fichier muté (et `prettier --write` le réécrirait). Attendre la fin du script.
  - (4) **`npm run build` échoue en local** sur le `prebuild` (paquets de dépôt en CRLF, `PAQUET_DEPOT_INTEGRITE`) :
    `npx nest build` prouve la compilation ; l'image de l'archive LF passe le `prebuild`.
  - (5) **Une mutation `if (true)` sur une condition qui rétrécit le type ne compile pas** (`p` devient `never` plus
    bas) : muter l'affectation (`plafond = null`) ou garder la variable lue (`typeof x === 'boolean'`).

- **STORY-347** (la saisie de la paie) :
  - (1) Le piège (6) de 560 vaut aussi pour **`'\r\n'` dans un script Python passé par heredoc** : le fichier TS reçoit
    un vrai CRLF au milieu d'une chaîne (`Unterminated string literal`). Écrire le script par l'outil d'écriture, ou
    `bytes([92])` pour la barre oblique inverse.
  - (2) **L'e2e de la base de rémunération tourne sous Node 25** (il ne monte que `RemunerationController`, sans
    `AppModule` ni client Kafka) : les mutations du contrôleur s'y jouent sans Docker ni verrou.
- **STORY-346** (le fichier de paie) :
  - (1) **Un échappement `\uXXXX` écrit par l'outil d'écriture arrive en caractère réel** dans le fichier (une espace
    insécable dans une classe de regex, un BOM dans une chaîne de test) : `eslint` le voit (`no-irregular-whitespace`),
    `tsc` non. Le repérer par `od -c`, le réécrire en échappement par un script Python **dans un fichier** (un heredoc
    vers `python -` n'y arrive pas non plus).
  - (2) **La garde AD-13 de 560 rougit pour toute route neuve qui reçoit un fichier** (`garde-ad13.spec.ts`,
    critère 8) : la suite unitaire du seul module ne la voit pas. Lancer la suite complète (Node 25 suffit pour les
    unitaires purs) **avant** de prendre le verrou ; sinon il faut une seconde passe Docker.
  - (3) **`String.prototype.trim()` retire U+FEFF** : une mutation « BOM gardé » survit tant qu'aucun test ne place
    un champ entre guillemets juste derrière le BOM.
  - (4) Une mutation qui rend un import inutile ne compile pas (`noUnusedLocals`) : la garder lue (`void f;`).
- **STORY-560** (premier passage de D dans `prospera-fiscal-service`, worktree `_wt-d-fiscal`) :
  - (1) **`npm ci` échoue sur ce poste** (le client Kafka de Confluent compile son binding sous Node 25, faute de
    binaire, et Visual Studio manque) : `npm ci --ignore-scripts`. Sous Node 25, 18 suites unitaires et 4 e2e rougissent
    alors (client Kafka natif absent, paquets de dépôt en CRLF) ; sous Node 24, sur l'archive LF, tout passe.
  - (2) **`JSON.parse` cite un extrait du corps reçu** (`Unexpected token 'Z', ..."DePasse": Zq7…" is not valid JSON`),
    et Nest le renvoie tel quel (`routes-resolver.js`, `mapExternalException`) : le filtre global le masque désormais
    (`CORPS_ILLISIBLE`). Un témoin doit employer un corps qui produit CE message (une valeur sans guillemets) : `{…, oups}`
    donne « Expected double-quoted property name », sans extrait, et ne prouve rien.
  - (3) **`@nestjs/testing` tait les `warn` et `log` de Nest** : un test qui cherche une fuite dans les journaux doit
    poser `.setLogger(new ConsoleLogger())` sur le module de test, et vérifier que la capture voit bien une ligne.
  - (4) **Un assistant de test à paramètre par défaut** (`construire(cle = CLE)`) : `construire(undefined)` reprend le
    défaut (piège déjà payé par C) ; passer `null`.
  - (5) **Une mutation qui rend un paramètre inutile ne compile pas** (`noUnusedParameters`) : la garder lue
    (`contexte.slice(0, 0)`, `&& acte === …`).
  - (6) **Un `\n` écrit dans une chaîne Python par heredoc ou par l'outil d'écriture devient un vrai retour à la ligne** :
    `chr(10)` ou une chaîne entre triples guillemets.
  - (7) Le verrou a été tenu par C puis par B plus de 40 min : le script autonome réessayé par une boucle de relance
    (huit prises de 9 min au plus) a pris la main sans intervention.

- **STORY-1075** (septième passage de D dans `bilan-service`) :
  - (1) **Une route de santé qui ne lit que le registre des consommateurs dit `OK` broker arrêté** : le client de
    Confluent ne marque pas « hors groupe » quand Kafka tombe (mesuré : `OK` pendant 2 min, `/health` déjà 503). Lire la
    sonde Kafka de `/health` (broker borné à 5 s), pas seulement le registre.
  - (2) **Les noms d'objet C13 n'admettent pas `_`** (`^[a-z0-9][a-z0-9-]*$`) : un nom pris d'une collection
    (`jeux_etats`) est refusé `SCHEMA_NON_CONFORME` par l'import avant même `OBJET_INCONNU`.
  - (3) **Sous la charge du poste** (suite Node 24 dans la VM, build, mutations en local), une mutation a dépassé 400 s
    (le script l'a abandonnée en restaurant le fichier) et une suite ciblée sous Node 25 a pris 100 s : lancer les
    mutations après les suites Docker, avec un délai large.
  - (4) **Les boucles d'attente au premier plan sont coupées vers 150-180 s** (passées en arrière-plan) : des boucles
    courtes, ou `run_in_background` avec un seul observateur (arrêter les doublons).

- **STORY-1074** (sixième passage de D dans `bilan-service`) :
  - (1) **La première sous-session s'est figée 600 s** (sans verrou, rien d'engagé), sur une commande de lecture sans
    `timeout`. Mettre `timeout` même aux lectures (`grep`, `find`, `git grep`).
  - (2) **Un remplacement par script Python sur un checkout CRLF échoue en silence** (le motif écrit en LF ne correspond
    pas) : normaliser en LF, remplacer, réécrire dans la fin de ligne d'origine, et exiger exactement une occurrence.
  - (3) **Un contrôleur dont le chemin contient `consolidation`** (`instance/consolidation`) entre dans le balayage par
    chemin de `portee-groupe.invariant` (13 au lieu de 12) et dans le compte de `dossier-scope.invariant` (29 → 30) :
    exclusion justifiée des routes C13 dans le premier, compte relevé dans le second — le second vu seulement par la
    suite complète.
  - (4) **Importer `AppModule` dans une spec unitaire** charge le client Kafka natif : l'ordre des `APP_GUARD` se lit
    sur le texte d'`app.module.ts`.
  - (5) **Une sélection de suites sans `-w` dans le conteneur Node 24** : un worker tué par SIGKILL (mémoire) rend une
    suite rouge sans rapport ; garder `-w 2` (ou `-w 4 --workerIdleMemoryLimit=700MB`) même pour une sélection.
  - (6) **Mutations** : retirer un décorateur ou une constante laisse un import inutilisé ⇒ « Tests: 0 total » (la
    mutation « survit » sans rien prouver) ; garder l'usage (`@(Decorateur(), (() => undefined) as ClassDecorator)`).
    Un script Python qui imprime « Σ » sous la console cp1252 meurt après la première mutation :
    `sys.stdout.reconfigure(encoding='utf-8')`.

- **STORY-1079** (cinquième passage de D dans `bilan-service`) :
  - (1) **`docker compose exec … /opt/kafka/bin/…` depuis Git Bash** : le chemin est réécrit en
    `C:/Program Files/Git/opt/…` (« no such file ») ; poser `MSYS_NO_PATHCONV=1`.
  - (2) **Deux instances du même service sur un même Kafka** se partagent les partitions si elles gardent les groupes
    de consommateurs par défaut : donner à chacune ses `KAFKA_*_GROUP_ID` (dix variables dans bilan).
  - (3) **Une mutation qui laisse un paramètre inutilisé ne compile pas** sous ts-jest (« Tests: 0 total », suites
    rouges) : elle « meurt » sans rien prouver. Écrire des mutations qui gardent le paramètre lu
    (`espace?.estEssai() === undefined`).
  - (4) **Un script de mutation arrêté en cours laisse le fichier muté et son `.bak`** : indexer le code juste avant
    (`git add`), puis restaurer par `git checkout --` depuis l'index.
  - (5) **`useMocker(() => ({}))` fournit `{}` aussi aux dépendances `@Optional()`** : une garde qui fait
    `dep?.methode()` lève un `TypeError` dans les batteries qui montent les contrôleurs ainsi
    (`bilan-dossier-portee-collaborateur`) — vu seulement par la suite e2e complète ; rejouer l'e2e qu'on a réparé APRÈS
    avoir codé. Tester `instanceof` de la classe attendue.

- **STORY-1118** (quatrième passage de D dans `bilan-service`) :
  - (1) **Une balance de test générée des préfixes de la table** (`notes-syscohada-2.2.spec.ts`, `balances()`) change de
    rang — donc de sens et de montant pour CHAQUE compte — dès qu'on ajoute un préfixe à la table : ses empreintes et ses
    écarts « mesurés à la main » rougissent sans rapport avec la règle touchée. Écarter les préfixes neufs du générateur
    garde la balance d'avant (et prouve la non-régression), plutôt que de remesurer.
  - (2) **Un compte « qu'aucun poste ne reçoit » dans un test** (`281000` en consolidation) cesse de l'être quand la
    table s'étend : prendre un compte hors des classes 2 à 5, que la garde de nomenclature ne couvre pas (`108000`).
  - (3) **Une mutation qui retire un préfixe long peut être équivalente** : le préfixe résiduel (`284` en `AM`) reprend le
    compte (`2844`). Choisir le compte dont le résidu va ailleurs (`2845` : sans lui, `284` l'envoie en `AM` au lieu
    d'`AN`).
  - (4) **Muter un artefact sans réépingler le registre** fait rougir le checksum, pas l'assertion : réécrire l'empreinte
    du registre dans la même mutation (script `muter_artefact`), puis tout restaurer par
    `git -c core.autocrlf=false checkout --` et relancer `build.mjs`.
  - (5) **Deux e2e sont rouges sur `dev` avant toute story** (`ecoute-stable`, `bilan-dossier-portee-collaborateur`) :
    une suite e2e complète qui sort « 2 failed » n'accuse pas forcément la story — rejouer les deux sur une image de `dev`
    avant de conclure.
  - (6) `@2.1` et la zone franche ne rendent pas `valide: true` sur une balance réaliste, même équilibrée :
    `CASCADE_SOUS_TOTAUX` (STORY-678) reste bloquant ; une attente « liasse valide » s'écrit sous `@2.2`/`@2.3`.

- **STORY-1078** (troisième passage de D dans `bilan-service`) :
  - (1) **Un `git stash` / `git stash pop` dans `bilan-service` réécrit en CRLF les JSON des paquets** (`autocrlf` du
    poste) : empreintes fausses, garde et registre rouges sans que le diff le montre. Ne pas stasher ; si c'est fait,
    reconstruire les artefacts par `node scripts/referentiels/build.mjs` (ou `git -c core.autocrlf=false checkout --`),
    puis vérifier `sha256sum` contre le registre.
  - (2) **Le démon Docker ne résout pas `registry-1.docker.io`** pour la ligne `# syntax=docker/dockerfile:1` du
    Dockerfile (téléchargement du frontend BuildKit) : contourné par un `Dockerfile.local` sans cette ligne, écrit dans
    la copie d'archive (`tail -n +2 Dockerfile > Dockerfile.local`, `docker build -f Dockerfile.local --target
    verification --load`) ; l'image `node:24-slim` en cache suffit.
  - (3) **Les tables de passage SYSCOHADA ne rattachent aucun compte d'amortissement** : un jeu de test « réaliste »
    qui porte un `28x` sort déséquilibré ; les contrôles qui doivent le voir lisent les soldes, pas la liasse (D-1078-5,
    ticket ouvert).

- **STORY-1077** (deuxième passage de D dans `bilan-service`) :
  - (1) **Un heredoc de Git Bash mange un antislash même entre apostrophes** (`<<'EOF'`) : `'\\'` d'un script Python y
    devient `'\'` (chaîne non fermée), et `split('\\')` d'un TypeScript y perd le sien. Écrire tout script qui porte un
    antislash avec l'outil d'écriture, puis le lancer.
  - (2) **La suite complète de bilan sous Node 24 sature la VM Docker** (8 cœurs, 7,6 Gio) : à 8 workers, quatre workers
    tués (SIGKILL), des hooks au-delà de 5 s, puis l'API de Docker en 500 (« unexpected EOF » sur `docker run`, `docker ps`
    qui ne répond plus) — le conteneur `--rm` tourne encore, et disparaît avec sa sortie. **Jouer la suite en `-w 4
    --workerIdleMemoryLimit=700MB`, dans un conteneur nommé sans `--rm`, sortie écrite dans le conteneur** (`> /tmp/jest.txt`,
    lue par `docker exec`), puis `docker rm -f`. Jamais une suite complète pendant qu'une pile tourne.
  - (3) Les textes du paquet citent la loi avec l'apostrophe droite (`'`), le code du message la typographique (`’`) :
    une attente de test qui recopie le message doit garder celle de la donnée.
  - (4) `scripts/*.mjs` est hors du projet ESLint (« not found by the project service ») et hors de prettier, comme
    `gardes-analyse.mjs` : `node --check` et la spec en `node` fils sont leurs preuves.

- **STORY-1073** (D dans `dossier-service` et `paiement`, dépôts de B prêtés) :
  - (1) **Une coupure du réseau pendant les `docker build`** (« lookup auth.docker.io: no such host », `npm ci` de 6 546 s,
    binaire de Confluent introuvable sur GitHub) : 1 h 50 de verrou perdues sans qu'aucune commande n'échoue vite. Avant
    un `docker build` sous le verrou : `curl -sS -o /dev/null -w '%{http_code}' https://registry.npmjs.org/` ; un build qui
    dépasse 10 min est à regarder, pas à attendre.
  - (2) **Karapace 500 juste après `healthy`, encore** (`PUT /config/<sujet>` du script `registre.mjs enregistrer`) : une
    recette qui l'oublie lit un registre vide — et un fait validé contre le schéma relu **vide** (`{}`) passe toujours.
    Enregistrer en boucle bornée (20 × 3 s) et vérifier le sujet avant de valider un fait.
  - (3) **`dossier-service` en `NODE_ENV=staging` ne démarre pas sur son image runtime** (« unable to determine transport
    target for pino-pretty ») : `production` sur une pile.
  - (4) **`PATCH /dossiers/{id}` d'une SARL exige un dirigeant** (`400 DIRIGEANT_REQUIS`) : la forme juridique et les
    dirigeants se posent ensemble.
  - (5) **Changer la signature d'un rappel de `EcritureDArgent` rougit cinq suites à la compilation** (doubles qui appellent
    `operation.publier?.(resultat)`), visibles seulement à la ligne `Test Suites:` (§1.5) : les autres doubles, typés
    plus lâchement, passent.
  - (6) **Un motif de mutation lu en JSON perd ses échappements** : `"\u00a0"` y devient le caractère insécable, et le
    motif ne se trouve plus dans le source (qui porte les six caractères) ; l'écrire par Python (`chr(92)`).

- **STORY-1076** (premier passage de D dans `bilan-service`) :
  - (1) **`prettier --write` sur un motif (`referentiel/*.spec.ts`) réécrit en LF tous les fichiers du dossier** du
    checkout (CRLF par `autocrlf`) : `git status` les dit modifiés sans aucun diff (`--ignore-cr-at-eol` identique).
    Ne passer à prettier que ses fichiers ; sinon `git checkout --` des seuls fichiers sans diff avant le commit.
  - (2) **Un artefact de référentiel se restaure par `git -c core.autocrlf=false checkout --`** (sinon CRLF, empreinte
    fausse) ; un `.ts` du checkout par un `git checkout --` ordinaire (il y est en CRLF). Les sources JSON et les
    artefacts réécrits par `build.mjs` sont en LF dans le checkout. **Le `git switch dev` d'après la fusion
    les a réécrits en CRLF** (empreinte de `@2.3` fausse) : supprimer, puis `git -c core.autocrlf=false checkout --`.
  - (3) **Jest écrit son rapport sur stderr** : `npx jest > f 2>&1`, jamais `2>&1 > f` (le fichier reste vide).
  - (4) **Un paquet livré porte désormais des seuils** : une spec qui fabrique une variante de l'artefact réel pour
    éprouver un AUTRE bloc doit retirer `seuils` (sinon la version citée par le seuil appliqué suit la variante) ; le
    patron est dans `analyse.lecture-alternative.spec.ts`.
  - (5) **Changer une empreinte de paquet** : elle est épinglée dans le registre et dans quatre specs
    (`referentiel-registry`, `referentiels-additionnels-coherence`, `notes-syscohada-2.2`, `titres-rubriques-2.2`) ;
    un remplacement des quatre valeurs par un script, puis un commentaire « MAJ STORY-n » à chaque endroit.

- **STORY-1072** :
  - (1) **Un e-mail envoyé deux fois à un seul des destinataires** : chercher le rejeu côté `notification`, pas chez
    l'appelant. Le flux `notification:transactionnel:events` (Redis, `XRANGE`) le montre : le travail passe `delayed`
    juste après une remise acceptée. Cause : une transaction écrite à la main (sans rejeu de
    `TransientTransactionError`) qui partage un compteur avec une transaction concurrente ; patron :
    `withTransaction`, ou rejouer sur l'étiquette (D-1072-12). Les journaux de `notification` ne disent rien de
    l'échec intermédiaire (seul l'échec final est consigné).
  - (2) **Une suite Node 24 complète lancée en même temps qu'une pile** fait passer Kafka `unhealthy` (son contrôle de
    santé dépasse son délai) : `up` refuse de lever les services. Jouer la suite, puis la pile.
  - (3) **L'objet d'un e-mail arrive en mots encodés RFC 2047** (`=?UTF-8?Q?…?= =?UTF-8?Q?…?=`) : l'espace entre deux
    mots adjacents ne compte pas ; le corps texte est en quoted-printable (décoder en octets, puis UTF-8).
  - (4) Une mutation qui compare un littéral sans recouvrement (`fait.schemaVersion === -1` sur un type `1`) ou qui
    lit un champ hors du rétrécissement d'une union (`lecture.raison` dans la branche `lisible`) ne compile pas :
    garder sur une autre variable (`&& corps.length < 0`). Un texte d'essai sans espaces autour rend la mutation
    « rogné » équivalente : éprouver « tel quel » avec des espaces.
  - (5) Un `python - <<'EOF'` qui écrit `\n` dans une chaîne Python d'un fichier CRLF y met des LF seuls (fichier
    mixte) : passer par l'outil d'écriture ou convertir la fin de ligne du fichier.

- **STORY-1071** :
  - (1) **Une condition de la machine du dossier peut n'être posée par personne** : `EXPERTISE_VALIDEE` était un constat
    (échec fermé, D-988-1) qu'aucune commande n'écrivait — la transition 7 refusait tout dossier, et les tests la
    posaient à la main. Avant de compter sur un constat, chercher qui l'écrit (`grep "constats"` dans `dossiers.service.ts`) ;
    sinon, en faire une condition calculée (`CONDITIONS_CALCULEES`) et l'éprouver dans les tests générés de la table.
  - (2) **Une mutation qui laisse une variable sans usage, ou qui compare deux littéraux sans recouvrement, ne compile
    pas** (`m.etat === ''` dans un bloc qui teste `m.etat === 'COMPLEMENT_DEMANDE'` ; `close &&` retiré) : muter la
    valeur (`const close = m.etat !== ''`) ou garder sur une autre variable (`m.version < 0`).
  - (3) Le pilote Python imprime des `✔` : sous Git Bash la sortie est en cp1252 (`UnicodeEncodeError`) ; lancer
    `python -X utf8`.
  - (4) Une recherche de bloc YAML par `index('  mongo:')` trouve d'abord `      mongo:` (une dépendance) : chercher
    `'\n  mongo:\n    image'`.

- **STORY-1070** :
  - (1) **Les délais de crochet du banc MongoDB (1069-1) venaient de la DDL par test, pas du code** : une suite verte
    une fois (1366/1366, 168 s) a rougi au rejeu (7 délais). Un banc créait par test une base, six `createCollection` +
    `syncIndexes`, puis un `dropDatabase`, sérialisés dans `mongod` (0,5 s seul, 1,6 s à 4 bancs, 2,8 s à 8). Corrigé
    dans `dossiers.service.spec.ts` (#32) : base créée une fois par fichier, `deleteMany` entre deux tests, `afterAll`
    qui la supprime ⇒ 0 délai, 85 s. Un nouveau banc MongoDB suit ce patron ; on ne relève pas le délai.
    Une seule réussite ne prouve pas l'absence de délai : rejouer.
  - (2) **Une mutation qui lit un champ absent du type ne compile pas** (`e.code` dans `alertesDuFormulaire`) : la
    garder sur une variable du bloc (`moment.enregistrement < 0 ? … : undefined`).
  - (3) Une portée de dossier : un gestionnaire non affecté ne voit pas le dossier (404 `DOSSIER_INTROUVABLE`, pas 403) ;
    un test d'un « autre » acteur passe par le `RESP` qui a affecté.
  - (4) Un paramètre par défaut d'une aide de test (`motif = '…'`) avale un `undefined` explicite : passer `''`.

- **STORY-1069** :
  - (1) **Délais de crochet de 5 s sur le banc MongoDB réel sous charge** : la suite complète (`-w 2`) a compté 8
    échecs « Exceeded timeout of 5000 ms for a hook » (portée, relances 999), jamais sur les tests de la story ; rejoués
    seuls : portée verte, puis `dossiers.service.spec` encore 4 délais (1002) en `-w 1`, vert à `--testTimeout=20000`
    (244/244). Lire le message (`thrown: "Exceeded timeout…"`) avant de chercher une régression.
  - (2) **Un `docker run` de jest sans `--forceExit` ne s'arrête pas** (poignée ouverte) : le conteneur est resté en
    marche, a tenu le réseau de la pile (`Resource is still in use` au `down`) ; `docker rm -f`, et toujours
    `--forceExit` pour un rejeu.
  - (3) **`gh pr merge` a répondu « TLS handshake timeout » mais la fusion était faite** côté GitHub : relire
    `gh pr view` (`MERGED`, `headRefOid`) avant de relancer (« already merged »).
  - (4) **Une mutation par `sed` d'une ligne qui figure dans plusieurs modules** (`"rang",` dans `ged` et `sinistres` du
    registre) les retire toutes ; et `git checkout --` pour rendre le fichier efface aussi les modifications non
    commitées : copier le fichier avant, muter par numéro de ligne, rendre la copie.
  - (5) Le « Rebase and merge » de la plateforme change le SHA : l'origine des copies (`ORIGINE-DES-SCHEMAS.json`) se
    corrige dans un second commit, après la fusion de la plateforme (patron de 1016).

- **STORY-1068** :
  - (1) **`NODE_ENV: staging` fait tomber `assurance-service` au démarrage** (« unable to determine transport target for
    "pino-pretty" » : le paquet n'est pas dans l'image de production) ; `sinistres` aussi le lirait. Sur une pile de
    preuve des deux services d'assurance : `NODE_ENV: production` (comme leurs compose de développement).
  - (2) **Une mutation qui rend un import ou une fonction inutiles ne compile pas** (piège 1063-1, encore) : retirer
    `entierPositif(...)` ou `EntitlementStatus.REVOKED` ; la garder lue (`entierPositif(x) || x === 0`,
    `!== ("X" as EntitlementStatus)`). Dans un script de mutations, une apostrophe dans une chaîne entre apostrophes casse
    le script entier en silence : `node --check` avant de le lancer.
  - (3) **La course d'un upsert ne se prouve pas par `Promise.all`** (piège 1062-1) : l'espion sur `updateOne` du modèle
    joue l'écrivain concurrent (il insère, puis rend `matchedCount: 0`) ; la mutation « le perdant abandonne » n'est
    tuée que par lui.
  - (4) Le checkout de `sinistres` avait 33 commits de retard et ses dépendances avaient changé (`bullmq`, `ioredis`,
    `ajv`…) : `npm ci --ignore-scripts` avant toute suite locale.

- **STORY-1067** :
  - (1) **Un pilote qui « attend » un refus en rejouant l'acte le fait passer** : la boucle qui guettait
    `COMMANDE_FACTUREE` a modifié la commande facturée avant que `commande` sache la facture (la fenêtre de D-1067-14,
    jouée pour de vrai : anomalie `FACTURE_D_UNE_COMMANDE_MODIFIEE`, engagement juste). Attendre l'état voulu en base
    (`commande_factures`), puis jouer l'acte une fois ; rejouer le pilote sur une organisation neuve.
  - (2) **Une garde jouée deux fois** (avant la transaction, puis dedans) fait survivre une mutation qui n'en retire
    qu'une : muter la règle elle-même. Une mutation qui casse le rétrécissement d'une union (`reponse.issue === 'X'`)
    ne compile pas : ajouter une condition au lieu de changer le littéral.
  - (3) Une ligne neuve d'une facture exige la fiche de son article (`LIGNE_DESIGNATION`, 1065) : la poser dans le test.
  - (4) `docker compose down` d'une pile qui monte `${RECETTE_DIR}` échoue sans la variable (« empty section between
    colons ») : la reposer au `down -v`.

- **STORY-1066** :
  - (1) **`npm ci` de l'étage `base` a échoué deux fois** (DNS de GitHub injoignable depuis le constructeur, puis
    « Completion callback never invoked » au déballage du binaire de Confluent) : le cache de la couche était perdu.
    Vérifier la sortie (`VERIF 1`), relancer la construction ; ne jamais lever une pile sur une image du même nom plus
    ancienne (piège 1065-4).
  - (2) **Une pile recomposée par copie de deux piles** (1065 + le bloc Karapace de 1061) a gardé deux fois
    `emetteur-de-test` : `docker compose` refuse (« mapping key already defined »). Relire le YAML assemblé.
  - (3) **Importer une fixture d'un `*.spec.ts`** dans une autre suite y rejoue ses `describe` : la reposer dans le test.
    Une série de plus change les lectures qui listent les séries et un PUT vers une série qui devient servie : les
    tests de 1061 qui comparaient en `toEqual` ou attendaient 400 ont été mis à jour (piège 1062-4).
  - (4) **Une mutation sur une règle d'arrondi peut être équivalente sur les cas d'UJ-1** (le reste exact égale l'arrondi) :
    un cas de 12 F à 18 % (cinq avoirs de 1 F, puis le reste) la tue.
  - (5) La session a été coupée par une limite d'API à 04:30 (travail non commité intact, repris à 09:01) : commiter par
    étapes dès que le code compile.

- **STORY-1065** :
  - (1) **Un PDF à police embarquée n'a pas de texte lisible dans ses flux** (glyphes en hexadécimal) : un test qui
    cherche « FAC-2026-000001 » dans les octets ne trouve rien. Vérifier les mentions par un espion sur
    `PdfDocument.prototype.text` (unitaires) et lire le PDF servi avec un vrai lecteur (`pdfjs-dist` de
    `document-service`, hors des dépendances du service, `scripts/recette/1065/texte-du-pdf.mjs`) ; `pdfjs` rend l'espace
    insécable comme une espace : comparer sans elle. Les métadonnées (`/CreationDate`, `/Title`) sont des objets
    indirects : chercher `(D:…)`, pas `/CreationDate (D:…)`.
  - (2) **Le cache des droits est par membre (piège 1056-3) a resservi** dans un test HTTP : un membre lu d'abord avec
    d'autres droits garde ceux-là ; un refus (403) se prouve avec un membre neuf, et chaque jeu de droits a son membre.
  - (3) **Le verrou a été tenu 87 min par B (1080, recette complète)** : code, unitaires sous Node 25, mutations pures,
    lint, recette et fiche faits d'abord ; boucles bornées de 9 min ; une prise, toutes les preuves d'affilée (41 min).
  - (4) **Un `docker compose up` lancé pendant la construction `--no-cache` prend l'ancienne image du même nom** (la
    construction n'avait pas fini) : attendre « IMAGES OK », vérifier `docker images` (« Created ») et le contenu de
    l'image (les polices dans `dist`) avant de lever la pile du rejeu ; la pile levée trop tôt a été descendue sans
    preuve.
  - (5) Une mutation qui retire un décorateur rend son import inutile (`noUnusedLocals`) : la garder par
    `...[Public()].filter(() => false)`. Un heredoc Python long avec des apostrophes a encore échoué : script ou
    remplacements par l'outil d'édition.

- **STORY-1064** :
  - (1) **Le piège 1063-2 (CRLF du journal) a resservi**, aggravé : un script de remplacements corrigé par un second
    script **écrit par heredoc** a perdu ses antislashs (`\r\n` devenus de vraies fins de ligne), puis réécrit en mode
    texte sous Windows (chaque `\n` devenu `\r\n`, et `\r\n` devenu `\r\r\n`). Écrire ces scripts **avec l'outil
    d'écriture**, et y nommer les fins de ligne par `chr(13)` et `chr(10)`, jamais par un littéral (§1.7).
  - (2) **Sous Node 25, deux suites de `ventes` rougissent** (`app.module.invariant`, `app-cablage.invariant` : elles
    chargent l'`AppModule` et le client Kafka natif) : attendu ; la suite complète se juge sous Node 24 (étage
    `verification`).
  - (3) **Un contrat fermé** (`additionalProperties: false`) qu'on ne tient pas : ne rien y glisser (le jeu serait refusé
    par `jeu:verifier` et par le catalogue) ; poser le fichier à côté, le vérifier par son propre test (la règle de
    `verifierJeu` jouée par le test, plus les règles du consommateur), et demander le champ au groupe qui tient le
    contrat.
  - (4) Le verrou Docker était tenu par B (975, pris à 22:55) : tout ce qui ne demandait pas Docker (code, tests sous
    Node 25, mutations, PR, annonce fusionnée) a été fait d'abord ; attente par boucles bornées de 9 min ; une prise.

- **STORY-1063** :
  - (1) **Une mutation qui rend une variable « peut-être `undefined` »** (`if (!noeud && …) throw`, puis `noeud.nature`)
    ne compile pas (TS18048) : muter l'appel (`if (lignes.length < 0) await exigerLesZones(…)`). Retirer une constante
    d'un tableau rend son import inutile (`noUnusedLocals`) : la garder par `...[X].filter((c) => c.length < 0)`.
  - (2) **Le journal de D et le tracker sont en CRLF dans `_wt-d-stories`** (`core.autocrlf=true`) ; une fiche neuve écrite
    par l'outil est en LF : un remplacement Python sur `\n` ne trouve rien dans le journal. Normaliser à la lecture, rendre
    les fins de ligne d'origine à l'écriture (script de remplacements de la session).
  - (3) **Un pilote HTTP sur la pile, entre deux `docker compose exec`** : le serveur ferme la connexion gardée ouverte
    (5 s), `fetch` échoue « other side closed » au milieu d'un import ; et des organisations fixes rendent le pilote non
    rejouable après un passage partiel. Rejouer sur `UND_ERR_SOCKET` (la route est idempotente) ; deux organisations
    neuves à chaque passage.
  - (4) **Le kit des cibles assemble le nom de ses collections à l'exécution** (préfixe `reprise_`) : l'invariant du plan
    d'effacement ne les lit pas dans les sources ; elles sont nommées dans la part, et un test vérifie que le kit les crée.
  - (5) Le verrou Docker était libre au rituel suivant (B l'avait rendu) : tout ce qui ne demandait pas Docker (générateur,
    code, unitaires sous Node 25, lint) était fait avant ; une seule prise, toutes les preuves d'affilée.
  - (6) **Sous charge (une construction `--no-cache` en parallèle)**, une passe d'intégration a compté un échec que la sortie
    résumée ne nommait pas, et un `docker exec … mongosh` du pilote a échoué sans message (déjà vu en 1061-4). Rejouées
    seules : vertes (deux fois). Ne pas jouer une suite pendant une construction ; garder la sortie complète (`●`), pas
    seulement le résumé, pour pouvoir nommer un échec.

- **STORY-1062** :
  - (1) **Une course réelle ne prouve pas à chaque passage** : le test de dix états concurrents (même sur trente objets)
    n'a montré le défaut que deux fois sur trois ; une mutation a survécu. Rendre la course **déterministe** : un espion
    sur `updateOne` du modèle joue l'écrivain concurrent (la ligne d'un état plus ancien) puis lève l'erreur 11000.
  - (2) **Karapace refuse une contrainte ajoutée** : remplacer une énumération par `minLength: 1` est `INCOMPATIBLE` ;
    retirer l'énumération sans rien ajouter est BACKWARD. Vérifier la compatibilité **avant** d'enregistrer (le script
    s'arrête au premier refus, mais il avait déjà enregistré les sujets précédents).
  - (3) **L'invariant des modules isolés vaut aussi pour les tests** : un `*.spec.ts` de `commande` qui importe le
    lecteur de `facturation` le fait rougir. La lecture du fait se prouve dans `facturation`, sur un fait écrit à la main
    et validé contre le schéma publié.
  - (4) Une série de plus (`commandes`) change les lectures qui listent les séries (`GET /commande/series`) et un
    paramètre de plus change toute version lue (`parametres.valeurs`) : des tests HTTP de 1052 et 1049 les comparaient
    en `toEqual`. Les jouer tous sous Node 24 avant de pousser.
  - (5) Une commande Docker longue (`jest` complet) dépasse les 180 s de l'outil et part en arrière-plan : écrire sa
    sortie dans un fichier et attendre ce fichier, une suite par conteneur, en parallèle.
  - (6) La session a été coupée une fois par une erreur réseau pendant l'écriture de la recette ; le travail non commité
    était intact. Commiter par étapes (test rouge, correctif, la story) avant de longues écritures.

- **STORY-1061** :
  - (1) **Deux classes `@Schema` du même nom dans deux modules d'un même service** (`CreanceLue` de `commande` et de
    `facturation`) : le nom de la classe est celui du modèle Mongoose, et la connexion est partagée ; l'un écrivait dans la
    collection de l'autre, sans erreur de compilation ni de démarrage. Seuls les tests d'intégration de 1059 (rouges sur
    des montants) l'ont montré. Invariant `src/modeles-uniques.invariant.spec.ts` : nommer un modèle par son module.
  - (2) **Un upsert conditionnel sur une ligne absente perd le plus récent sous concurrence** (déjà vu en 1050) : un test
    de dix états simultanés passait deux fois sur trois. Jouer chaque test de concurrence **plusieurs fois** avant de
    conclure (cinq passages d'affilée ici).
  - (3) **Karapace juge un motif modifié incompatible, un motif retiré compatible** : un relâchement passe par le retrait
    (motif, énumération), jamais par un motif élargi ; témoin joué.
  - (4) Sous Git Bash, un `docker exec` (producteur et consommateur de console Kafka) échoue parfois sans message sur le
    poste chargé, et le consommateur sort sur son délai avec un code non nul : le pilote rejoue et lit la sortie, pas le
    code.
  - (5) Les commandes passent en arrière-plan après 180 s : attendre sur le **fichier de sortie** que la commande écrit,
    pas sur la sortie de la tâche (un `grep` sur le mauvais fichier n'aboutit jamais). Un heredoc avec des apostrophes et
    des antiquotes a encore échoué : script écrit par l'outil d'écriture.

- **STORY-1060** :
  - (1) **Un mutant « lu hors de la transaction » survit aux tests d'intégration de l'import C13** : les références se
    vérifient avant l'écriture, si bien qu'aucun lot refusé n'atteint `ecrire` ; et lire le calendrier hors de la session
    rend le même résultat sans concurrence. Le tuer par un test unitaire de `ecrire` sur une connexion factice qui note la
    session de chaque appel.
  - (2) **L'invariant du plan d'effacement lit `collection: '…'` en clair dans les sources** : un `@Schema({ collection:
    UNE_CONSTANTE })` lui échappe (la collection paraît inconnue, le plan « nomme une coquille »). Écrire le nom en clair
    dans le décorateur, et vérifier la constante par un test.
  - (3) **`python - <<'EOF'` avec des accents dans le script** : sous Git Bash, l'entrée standard n'arrive pas en UTF-8 et
    une assertion `s.count(…) == 1` échoue sur un motif accentué ; la commande suivante (après `;`) tourne quand même.
    Écrire le script au fichier (outil d'écriture), le lancer avec `python -X utf8`, et chaîner par `&&`.
  - (4) Le verrou Docker était libre au rituel ; tout ce qui ne demandait pas Docker (règle, tests locaux sous Node 25,
    mutations unitaires, annonce fusionnée, pile et pilote écrits) a été fait **avant** de le prendre : une seule prise.

- **STORY-1059** :
  - (1) **`eslint --fix` retire un `as string` devenu inutile après une garde** (`if (c.creanceId !== \`…\`)` rétrécit
    le type) : une mutation qui affaiblit la garde (`&& …`) casse alors la compilation (TS2322). Muter vers une garde
    qui garde le rétrécissement (`typeof c.creanceId !== 'string'`).
  - (2) **Une vérification redondante rend une mutation équivalente** : `FacturesDuModule` et `OuverturesDesCreances`
    vérifient tous deux « déjà `OUVERTE` » ; muter l'un survit. Éprouver le chemin intérieur directement (`tenter`), et
    la condition d'écriture (`$ne: 'OUVERTE'`) par une tentative qui finit **après** une ouverture concurrente.
  - (3) **Un état absolu rejoué à l'identique ne prouve pas « la plus haute révision »** : `updateOne` sur `$lte` rend
    `modifiedCount: 0` si le contenu ne change pas. Rejouer la même révision **avec un autre contenu**.
  - (4) **`paiement` met le `sourceId` en majuscules dans l'identifiant du registre** (`…|FACTURE:D079FA5B-…`), pas dans
    `creanceId` (`FACTURE:d079fa5b-…`) ni dans `referenceExterne` : ne jamais rapprocher par `cleRegistre`.
  - (5) **La pile avec le vrai `paiement`** : il est `unhealthy` par construction (fournisseurs déclarés sans
    raccordement) : `depends_on` en `service_started`, vivacité sur `/api/v1/health/live` ; son MongoDB exige les
    scripts de `mongo/` du dépôt en LF (`git -c core.autocrlf=false archive`), montés en lecture ; il lit le KYC
    (`kyc.status.changed`, `APPROVED`) et son droit (`entitlement.changed`, `moduleCode: paiement`) sur Kafka ; le jeton
    porte les deux audiences et `perms: ['paiement:demande:emettre']` (lu dans le jeton, pas dans `/moi/droits`).
  - (6) **Le rejeu de `terrain` laissé par 1058 a pris dix minutes** sous le verrou (image `--no-cache` en arrière-plan,
    pilote en commande courte) : le jouer dès la prise du verrou, avant les preuves de la story.

- **STORY-1058** :
  - (1) **`terrain-service` hors `NODE_ENV=production` ne démarre pas** dans l'image `runtime` : `pino-pretty` (dépendance
    de développement) y manque ; `ventes` lit `LOG_PRETTY`, `terrain` non. Une surcouche de recette de `terrain` garde
    `production` (à corriger avec une story du socle de terrain).
  - (2) **Une mutation qui laisse un import ou un paramètre inutilisé ne compile pas** (`noUnusedLocals`,
    `noUnusedParameters`) : muter la condition (`… && false`, `'REPRISE'` pour `'MOTEUR'`), jamais retirer la ligne.
  - (3) **Un banc qui lève « aucun refus »** fait rougir le test sur une exception, pas sur l'assertion : rendre un
    résultat sentinelle (`AUCUN_REFUS`) que l'`expect` compare.
  - (4) **Express plafonne un corps JSON à 100 Ko** : un lot C13 de 500 plans de journée le dépasse ;
    `app.useBodyParser('json', { limit: '10mb' })` dans `main.ts`.
  - (5) **Une suite longue (rejeu complet) lancée en arrière-plan avec une attente qui boucle** a bloqué la session :
    commandes courtes, une étape à la fois, et le verrou rendu aussitôt la pile descendue.

- **STORY-1057** :
  - (1) **Un `foo.ts` et un `foo.json` dans le même dossier** (`annexe-e.ts`, `annexe-e.json`) : `import … from
    './annexe-e'` charge le JSON sous `ts-node` et jest (« not iterable ») ; le `dist` compilé, lui, marche. Nommer le
    JSON autrement (`table-annexe-e.json`). Déjà vu en 1051 : à éviter d'emblée.
  - (2) **`cat > fichier` sans entrée en tête d'une commande** attend la console : la commande ne finit jamais (tâche
    d'arrière-plan à arrêter). Et un heredoc mange encore l'antislash d'un `'\n'` dans un script Python : écrire au
    fichier, ou par l'outil d'édition.
  - (3) **Les e2e chargent `AppModule`** (la chaîne de gardes) : elles tirent le client Kafka natif et ne tournent que
    sous Node 24, dans l'image `verification` ; les unitaires purs tournent sous Node 25 en local.
  - (4) Un `tsc --noEmit` local écrit `dist/tsconfig.tsbuildinfo` (incrémental) : supprimer `dist/` avant de rendre
    le checkout.
  - (5) Sous Git Bash, `docker compose run -e RECETTE_RAPPORT=/tmp/r.json` réécrit le chemin en chemin Windows :
    `MSYS_NO_PATHCONV=1`.
  - (6) Un message d'échec énorme (une expression régulière sur 46 000 lignes) dépasse le tampon de `spawnSync` : la
    mutation paraît survivre (« Tests: ? »). Écrire l'assertion sur une liste courte (`filter` puis `toEqual([])`).
  - (7) **Un contrôle de rejeu « mêmes réponses » survit à un état gardé** (deux parties identiques, mais fausses) :
    exiger aussi les réponses attendues au rejeu.
  - (8) `rm -rf "$S/…"` est refusé par la garde de l'outil : écrire `"${S:?}"/…`.

- **STORY-1056** :
  - (1) **`docker build` sur ce poste passe par le constructeur `desktop-linux` (pilote `docker-container`)** : sans
    `--load`, l'image reste dans le cache de build et `docker images` ne la voit jamais (« No output specified »). Une
    attente « jusqu'à ce que l'image existe » tourne alors sans fin : construire avec `--load`.
  - (2) Un tableau de promesses de refus créées d'avance (`[['CODE', service.saisir(…)], …]`) les lance toutes en
    parallèle ; leurs rejets sont pris en charge trop tard et jest compte un échec par rejet. Mettre des fonctions
    (`() => service.saisir(…)`) et les appeler une par une.
  - (3) Un test HTTP qui veut un 403 pour un membre « avec moins de droits » doit prendre un **membre neuf** : le cache
    des droits est par membre (60 s), un jeton réduit d'un membre déjà lu garde ses anciens droits.
  - (4) Karapace a encore répondu 500 au premier enregistrement juste après `healthy` (§1.9) : rejouer.
  - (5) Une mutation qui retire la seule lecture d'un paramètre (`empreinte`) casse la compilation
    (`noUnusedParameters`) : la tourner (`&& empreinte.length > 0`).
  - (6) Un heredoc Python de plus de ~180 lignes, ou qui porte des antiquotes, échoue (« unexpected EOF ») : script écrit
    par l'outil d'écriture, puis lancé.

- **STORY-1055** :
  - (1) **La version d'un lot du kit vaut par `lotId`** : un banc qui livre des zones puis des commerciaux sous le même
    lot voit `INCHANGE/VERSION_ANTERIEURE`. Il faut un lot par sorte d'objet.
  - (2) **Le verrou Docker a été tenu 80 min par B.** Coder et pousser d'abord tout ce qui ne demande pas Docker :
    tsc, lint, unitaires locaux. Ceux du client de Confluent échouent sous Node 25 (« Could not locate the bindings
    file »), c'est attendu. Puis tout jouer d'affilée sous le verrou.
  - (3) **La suite de conformité doit passer sans retouche** : le banc s'adapte au module (organisations traduites,
    profondeur posée), jamais la suite.
  - (4) **Un manifeste recopié change son empreinte** : mettre à jour `socle/manifestes/sources-des-manifestes.ts`
    (commit et sha256) dans le même commit, sinon `pile-du-moteur.invariant` rougit.
  - (5) **Un script Python passé par heredoc** qui écrit une séquence d'échappement de fin de ligne écrit de vrais
    retours chariot dans son propre source. Un heredoc d'une centaine de lignes avec des apostrophes échoue aussi.
    Écrire le script avec l'outil d'écriture (`chr(13)`).
  - (6) `python -I` ignore `PYTHONIOENCODING` : employer `python -X utf8 -I` pour afficher les émojis du tracker.

- **STORY-1054** : (1) **deux suites e2e de `notification` lancées en parallèle dans deux conteneurs ont fait tomber
  Docker Desktop** (API en 500, conteneurs orphelins) ; une à la fois, `--runInBand --forceExit`, sortie écrite dans
  un fichier du conteneur. Un `--memory 4g` sur la suite unitaire complète fait tomber six suites « failed to run »
  (aucun test rouge) : sans plafond, 287/287. (2) Une mutation `if (false && …)` ou une comparaison sans recouvrement
  casse la compilation (ts-jest) : écrire `… && x.length < 0`. (3) Le motif d'un `Envoi` échoué est le **texte** de
  l'adaptateur (« Le canal SMS n'est pas configuré… »), pas un code : ne le recopier que s'il a la forme d'un code
  nommé. (4) Un heredoc de plus de ~180 lignes échoue (« unexpected EOF ») : bloc écrit par l'outil d'écriture puis
  ajouté par un petit script.

- **STORY-1053** : (1) un émetteur de jetons de recette qui **régénère sa clé** à chaque démarrage, arrêté puis relancé
  (recette « auth arrêté »), fait répondre **401** à tous les services (même `kid`, clé changée, JWKS en cache) : garder
  la clé dans un fichier du conteneur. (2) Une mutation qui retire un appel laisse un import ou un paramètre inutilisé :
  ts-jest refuse de charger la suite (« Test suite failed to run ») ; tourner la mutation pour garder le symbole
  (`… && unParmi.length < 0`, `delaiMs * 1000`). (3) Sous Git Bash, `python` (Windows) ne lit pas `/tmp/…` : écrire
  les réponses de `curl` dans un chemin `cygpath -m`. (4) Le cache des droits compte son âge depuis l'**écriture** :
  une recette longue qui suppose qu'un membre lu au début est encore en cache après `stop` d'auth se trompe (60 s) ;
  prendre un membre jamais lu pour prouver le 503. (5) Un dossier racine neuf dans la plateforme fait rougir
  `test/scripts-racines.test.ts` tant que B ne l'a pas inscrit : mettre le code de D dans un dossier déjà lu
  (`contrats/distributeur/`).

- **STORY-1052** : (1) **deux transactions MongoDB qui créent le même document (upsert) ne se heurtent qu'à
  l'acquittement** : chacune voit son propre document neuf et tire le même numéro ; sur un document qui existe, le
  second incrément est refusé tout de suite (`WriteConflict`, rejoué par `withTransaction`). Une logique qui lit un
  état extérieur pendant la transaction (ici l'ancre) voit alors ce qu'a écrit la gagnante : créer le document hors
  de la transaction avant d'y entrer. Mesuré : rouge une fois sur trois, vert seul ; un diagnostic instrumenté (une
  ligne par appel) l'a montré, pas la relecture du code. (2) `NODE_ENV=staging` sur l'image runtime de `ventes` : pas
  de `pino-pretty`, le service ne démarre pas ; poser `LOG_PRETTY=false`. (3) `docker compose … down -v` lit les
  variables d'interpolation de la surcouche : sans elles, la descente échoue en silence (sortie redirigée) ;
  vérifier `docker ps -a` et `docker volume ls` après. (4) Un heredoc de plus de cent lignes avec des apostrophes et
  des antiquotes échoue au découpage (« unexpected EOF ») : script Python écrit par l'outil d'écriture. (5) Un mutant
  peut être équivalent sur le chemin employé (ancre « état d'après » au lieu d'« état d'avant » avec `$max`) : le
  dire, le remplacer par une mutation qui compte.

- **STORY-1051** : (1) **quatre suites e2e de `notification` sont rouges sur `dev` avant 1051** (témoin rejoué :
  `appel-de-service`, `envois`, `rail-notification` — le banc n'a pas `UtilisateurModel`, ajouté à `EnvoisService` par
  STORY-651 — et `health` — le faux client Kafka n'a pas `admin.listTopics`, depuis STORY-957) : 68 tests rouges des
  deux côtés ; à réparer dans une story de D (dette héritée), pas à confondre avec une régression. (2) Sous jest, un
  `foo.ts` et un `foo.json` dans le même dossier : `import … from './foo'` résout le JSON (ordre `js, json, ts`) ; d'où
  `garde.ts` pour la copie de C. (3) La garde « une seule porte de service » (`appel-de-service.invariant.spec.ts`), la
  garde de suppression complète (toute collection à `organizationId` dans `COLLECTIONS_A_SUPPRIMER`) et le relevé des
  consommateurs supervisés rougissent sur un ajout légitime : les inventorier, avec le motif. (4) L'image `runtime` pose
  `NODE_ENV=production`, qui refuse `RECETTE_HORLOGE_AVANCE_JOURS` : une pile de recette pose `NODE_ENV=staging`. (5)
  `docker run node … /chemin` sous Git Bash : `MSYS_NO_PATHCONV=1` aussi devant `docker create`. (6) `npm run
  test:conformite` complet sur la pile reste bloqué (les autres suites visent des hôtes par défaut `127.0.0.1`) :
  jouer la suite visée par chemin. (7) Un BullMQ `promote()` d'une relance trop tôt la replace à son échéance
  (`moveToDelayed`) : c'est la preuve que rien ne part avant l'intervalle.

- **STORY-1050** : (1) un `docker run … sh -c '… | grep …' | tail` ne montre rien tant que tout n'est pas fini : écrire
  la sortie dans un fichier et le lire ; une suite d'intégration qui casse au montage du module (dépendance Nest
  manquante dans le banc HTTP) ressemble alors à un blocage. (2) Le banc HTTP (`application-http.ts`) prend les
  fournisseurs de `ReseauModule` : tout fournisseur neuf du module dont la dépendance vient d'un module global du socle
  (ici `SuitesDeLIdentite`) doit y être fourni aussi. (3) Une mutation qui laisse une variable inutilisée échoue à la
  compilation (ts-jest) : la tourner pour garder le symbole employé. (4) `git checkout -- <fichier>` pour défaire une
  mutation jouée sur un fichier **non commité** défait aussi le vrai changement : muter seulement après le commit. (5)
  Deux écritures concurrentes sur une ligne absente : l'upsert conditionnel perd le plus récent sur la clé dupliquée ;
  rejouer une fois. (6) Dans une transaction MongoDB, pas de `Promise.all` de lectures sur la même session.

- **STORY-1049** : (1) un banc HTTP monté sur `monterSurMongo` se ferme **base d'abord** (`dropDatabase`, puis
  `app.close()`) : fermer l'application ferme la connexion, et un `dropDatabase` posé ensuite reste en attente pour
  toujours (la suite ne finit pas, `Test suite failed to run` au `afterAll`). (2) Sous MongoDB, deux transactions qui
  écrivent le même document se gênent d'elles-mêmes (conflit d'écriture, la seconde est rejouée par
  `withTransaction`) : une mutation qui retire seulement la condition de révision **survit** ; le verrou se prouve en
  sortant l'incrément de la transaction. (3) `MSYS_NO_PATHCONV=1` aussi devant `docker run -v …:/mutations`, sinon
  Git Bash réécrit le chemin du conteneur.
- **STORY-1048** : (1) un script de mutations qui compte les `✕` ne voit rien quand jest joue plusieurs suites (pas de
  détail par test) : lire `Tests: N failed` et l'absence de `Test suite failed to run`. (2) Les routes d'administration du
  LC fictif passent la garde du module : sur une pile sans catalogue, publier le droit sur `entitlement.changed` par
  `kafka-console-producer.sh` du conteneur Kafka (`orgId`, `moduleCode: assureur-fictif`, `status: ACTIVE`,
  `occurredAt`, `eventId`) ; deux services sur le même groupe de consommateurs se partagent le message. (3) Un pilote
  qui écrit dans le volume d'échange tourne sous l'uid du service (`--user 1000:1000`), sinon le LC ne peut plus créer
  `entree`. (4) `AUTH_ISSUER` et `AUTH_AUDIENCE` sont exigées par `validateEnv` (un `docker run` sans elles sort en 1).

- **Prettier réécrit une copie « à l'octet »** si on lui passe le dossier : STORY-1046 l'a fait sur les schémas C13
  copiés, aussitôt recopiés ; `.prettierignore` de `prospera-assureur-fictif` les exclut désormais
  (`src/modules/*/instance/contrat/*.schema.json`). Toujours revérifier les empreintes après un `prettier --write`.
- `node --test` sous Node 24 (plateforme) résume en `ℹ tests 513 / ℹ pass … / ℹ fail 0`, pas en `# tests` : un `grep`
  sur l'ancien format ne trouve rien et casse la chaîne de commandes.
- Une pile du LC fictif sans auth-service : un petit émetteur RS256 (JWKS + `/jeton?identite=MOTEUR&org=…`) sur le
  réseau `grp-d_default`, et `AUTH_JWKS_URI` pointé dessus ; `publicKey` de `generateKeyPairSync` est déjà un
  `KeyObject` (pas de `createPublicKey` dessus).
- **Verrou Docker du poste** (`MoneyVibes_Apps\.verrou-docker`, une ligne : groupe, story, heure) : B l'a adopté sur ce
  poste ; D le prend avant toute pile ou image et le rend après `down -v`. Une attente de B (STORY-942) a duré ~30 min :
  D a avancé 1033 → 1035 sur des branches empilées pendant ce temps, puis a tout prouvé et fusionné d'une traite.

- Le poste de D est **partagé avec B** (piles `grp-b`) : toujours `docker compose -p grp-d …`, jamais un `down` sans
  `-p` ; ne jamais écrire dans les copies de travail de B (`_wt-b-stories`, `prospera-plateforme`).
- Un JSON écrit par heredoc perd ses antislashs (`"^.+\.(t|j)s$"` de `jest-int.json`) : outil d'écriture seulement.

- Poste de D : Node 25 en local. Le client Kafka de Confluent est natif : les tests se jouent dans le stage
  `verification` du `Dockerfile` (Node 24), `npm ci --ignore-scripts` suffit en local pour `tsc` et le lint.
- Plateforme sous Node 24 sans toucher au `node_modules` du poste :
  `git -c core.autocrlf=false archive HEAD | docker run --rm -i node:24-slim sh -c 'mkdir /w && cd /w && tar -x && npm ci && npm run typecheck && npm test'`
  (sous le verrou ; un test de B y est ignoré : la matrice du catalogue n'est pas dans le conteneur).
- AD-20 ne nomme que quelques exceptions (« les faits que les spines fixent font foi ») : avant de déclarer un nom
  « hors catalogue », chercher sa source (spines, PRD des verticales, `git grep` dans `prospera-paiement-service`).
  STORY-1045 : 25 noms des manifestes en avaient tous une.
