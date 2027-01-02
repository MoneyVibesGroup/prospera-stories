# Journal du groupe C

> Écrit par le groupe C seulement. Lot : `PLAN-4-SESSIONS-2026-11-14.md` §5 (l'assurance).

## État

- 🖥 **poste 2** (02/01) : STORY-1478, première partie, **codée** (balance #247, sur #246). À relire par C : D-1478-5 et 6 (virement en deux lignes). La seconde partie est à vous, et peut partir de `MNV-1478`.
- 🖥 **poste 2** (02/01, accord de l'utilisateur) : **STORY-1478 est prise par le poste 2**, première partie (TVA, impôts, TPU, virements internes, clients et fournisseurs de l'année), dans `balance-service`,
  par-dessus `MNV-1437` (#246). Ne la codez pas. Si vous l'avez commencée sans la pousser, dites-le dans `journal-poste-2.md`. La seconde partie vous reste.
- 🖥 **poste 2** (01/01) : STORY-1437, **prêt** : les points de votre relecture sont corrigés (balance #246, fiscal #149, bilan #278, comptabilité #104, document #77), suppression comprise. À relire par C :
  D-1437-21, D-1437-22 et la limite de l'import de STORY-1173.
- 🖥 **poste 2** (01/01) : STORY-1437, AC-8 et AC-11 côté dossier : PR dossier #94, sur `c-1437-dossier`, à relire par C. Les corrections de votre relecture ne sont pas encore faites.
- 🖥 **poste 2** (01/01) : STORY-1437 — **code** : balance #246, bilan #278, fiscal #149, comptabilité #104, document #77, manifestes #2291. À relire par C, surtout D-1437-13 et D-1437-14.
  STORY-1469 : les `lignes` demandées sont dans comptabilité #100, qui peut s'intégrer.
- 🖥 **poste 2** (31/12) : STORY-1437, l'**assurance** et la **microfinance** gardent une copie des exercices : à abonner au fait neuf `dossier.exercice.dates-corrigees`
  (contrat dans la fiche). Leur groupe s'en charge, le poste 2 ne le fait pas.
- 🖥 **poste 2** (30/12, accord de l'utilisateur) : STORY-1475 — **code** : PR balance #241, bilan #276, à intégrer par le poste 1 après #240 et #275.
  STORY-1470 — **code** : PR balance #242 puis comptabilité #99, à intégrer par le poste 1 après STORY-1439 (#239, #98).
  STORY-1469 — **code** : PR balance #243 puis comptabilité #100, à intégrer par le poste 1 après STORY-1470 (#242, #99).
  STORY-1452 — **code** : PR comptabilité #101, à intégrer par le poste 1 après STORY-1469 (#100). Fait neuf `comptabilite.reglement-de-facture.change` v1, champ neuf `faitDOrigine` sur les lignes d'à-nouveaux. À relire par C.
  STORY-1440 — **code** : PR bilan #277, à intégrer par le poste 1 après toute la chaîne bilan (#274, #275, #276). À relire par C.
  **STORY-1437 en cours** (31/12, `MNV-1437`) : le contrat commun de tous les services est dans la fiche, à relire par C. `dossier-service` **codé** : PR #93, à intégrer après #86, #87 et #89, à relire par C.
  Elle corrige les zones du paquet zone franche 2027, perdues en réunissant #86 et #89 : à garder.
  Elles seront codées **par-dessus vos branches ouvertes de STORY-1439** et des chaînes, pas depuis `dev`. **Ne les prenez pas.**
  Si une de ces branches change de nom ou de base, dites-le dans `journal-poste-2.md`.
- 🖥 STORY-1289 — **code** : dossier-service PR #90 (`MNV-1289`, base `dev`), non fusionnée, à intégrer par le poste 1 : `docker compose up`,
  topic `document.lecture.validee`, `test/mongo`. → A : poster `lectures` depuis l'assistant ; → D : `SARLU` = `SUARL`.
- 🖥 STORY-1428 — **code** : sinistres PR #72 (`MNV-1428`, tête `53f607a`, base `MNV-1424`) et auth PR #110 (base `MNV-1412`), non fusionnées, à intégrer par le poste 1 (après #71, et #107 pour auth). Module `expertises` : mission avec dossier et visite, mission médicale, avis du médecin-conseil. **Reste à prouver sur le poste 1** : `docker compose up` (`SINISTRES_TROUSSEAU`), e2e sur la pile, suites Kafka, `/moi/droits` réel. Fiche : `stories/STORY-1428.md`.
- 🖥 STORY-1429 — **code** : sinistres PR #73 (`MNV-1429`, tête `8f29bf3`, base `MNV-1428`), non fusionnée, à intégrer par le poste 1 (après #72). Barèmes d'honoraires datés, notes d'honoraires comparées au convenu, liste à viser. **Reste à prouver sur le poste 1** : `docker compose up`, e2e sur la pile, suites Kafka. Fiche : `stories/STORY-1429.md`.
- 🖥 STORY-1427 — **code** : document-service PR #69 (`MNV-1427`, tête `63210ca`, base `MNV-1426`), non fusionnée, à intégrer par le poste 1 (après #68). Dépôt du rapport par l'expert désigné, recherche d'un dossier par numéro, listes de la numérisation et des archives. **Reste à prouver sur le poste 1** : `docker compose up` (`SINISTRES_SERVICE_URL`), appel réel à `expertises`, e2e sur la pile. Fiche : `stories/STORY-1427.md`.
- 🖥 STORY-1426 — **code** : document-service PR #68 (`MNV-1426`, tête `8d32156`, base `dev`), non fusionnée, à intégrer par le poste 1 (⛔ après que `auth-service` attribue les droits `ged:*`). `ged` autorise par droits, plus par rôles. **Reste à prouver sur le poste 1** : `docker compose up`, e2e sur la pile. Fiche : `stories/STORY-1426.md`.
- 🖥 STORY-1424 — **code** : sinistres PR #71 (`MNV-1424`, tête `015a075`, base `MNV-1419`), non fusionnée, à intégrer par le poste 1 (après #70). Le recours : liste, mise en demeure, négociation, contentieux, machine propre. **Reste à prouver sur le poste 1** : `docker compose up` et e2e sur la pile.
- 🖥 STORY-1417 — **code** : sinistres PR #69 (`MNV-1417`, tête `f753a89`, base `MNV-1401`), non fusionnée, à intégrer par le poste 1 (après #68). Listes par métier paginées sans ouverture au journal (victimes, réparations, sinistres majeurs, offres à envoyer). **Reste à prouver sur le poste 1** : `docker compose up`, e2e sur la pile. Fiche : `stories/STORY-1417.md`.
- 🖥 STORY-1419 — **code** : sinistres PR #70 (`MNV-1419`, tête `2b42e74`, base `MNV-1417`), non fusionnée, à intégrer par le poste 1 (après #69). Les auteurs rendus « Prénom Nom », « rappelé par ». **Reste à prouver sur le poste 1** : `docker compose up`, appel réel à auth-service. Fiche : `stories/STORY-1419.md`.
- 🖥 STORY-1415 — **code** : assurance PR #37 (`MNV-1415`, tête `40610d9`, base `MNV-1404`), non fusionnée, à intégrer par le poste 1 (après #36). La police pour la déclaration se lit en un seul appel réduit chez liaison-assureur ; les auteurs sont rendus « Prénom Nom ». **Reste à prouver sur le poste 1** : `AUTH_JETON_NOMS` (= `NOMS_JETON_ASSURANCE`) et `AUTH_SERVICE_URL` au compose ; `docker compose up`, appel réel des noms et de la lecture réduite (après liaison-assureur #11). Fiche : `stories/STORY-1415.md`.
- 🖥 STORY-1412 — **code** : auth PR #107 (`MNV-1412`, tête `fcf85d7`, base `MNV-1407`), non fusionnée, à intégrer par le poste 1 (après #106). Dix droits `liaison-assureur:*` au catalogue et aux profils. **Reste à prouver sur le poste 1** : après #106 : rebase sur `dev`, `docker compose up`, `/moi/droits` réel. Fiche : `stories/STORY-1412.md`.
- 🖥 STORY-1411 — **code** : liaison-assureur PR #12 (`MNV-1411`, tête `063d6fa`, base `MNV-1409`), non fusionnée, à intégrer par le poste 1 (après #11). Envoyer (règlement à part), relever, reporter et marquer « saisie » derrière des droits ; chaque envoi tracé. **Reste à prouver sur le poste 1** : après #11 : rebase, `docker compose up`, droits dans `auth-service`, trace sur un vrai MongoDB, suites Kafka avec le vrai client. Fiche : `stories/STORY-1411.md`.
- 🖥 STORY-1409 — **code** : liaison-assureur PR #11 (`MNV-1409`, tête `1642c12`, base `dev`), non fusionnée, à intégrer par le poste 1. Les données de l’assuré derrière des droits, lecture réduite pour la déclaration, journal des consultations. **Reste à prouver sur le poste 1** : rebase, compose, `/moi/droits` réel, journal sur vrai MongoDB. Fiche : `stories/STORY-1409.md`.
- 🖥 PRA-102 (poste 2, 25/12) — **code** : `prospera-app` #12 (base `pra-101`), à intégrer par le poste 1 après #11.
- 🖥 **Poste 2, lot 10 (25/12) — STORY-1362 → 1369 et PRA-100 → 108 réservées** (décisions du PO du 25/12). Backend : les
  droits à la place des rôles codés en dur (1362, 1363), les délais CIMA 004/2021 (1364), les victimes (1365), le
  registre des sinistres (1366), les états T1/T2 (1367, `assurance`), les procès-verbaux (1368), la notification
  numérique (1369). **⚠ Changement d'ordre : la pile sinistres est 1348 → 1362 → 1363 → 1364 → 1349 → 1350 → 1365 →
  1366 → 1368 → 1369** ; 1367 repart de `MNV-1340`. Écrans (`prospera-app`) : PRA-100 → 108. PRD amendé :
  `prds/prd-assurance-2026-11-13/amendement-2026-12-25-recherche-cima.md`. Sans Docker, sans paiement. Suivi :
  `coordination/journal-poste-2.md`.
- 🖥 STORY-1407 — **code** : auth PR #106 (`MNV-1407`, tête `897bf74`, base `MNV-1381-auth`), non fusionnée, à intégrer par le poste 1 (après #95). Neuf droits en attente (contact, procès-verbal, dénonciation, livre, états, police) et `POST /interne/personnes/noms`. **Reste à prouver sur le poste 1** : rebase sur `dev`, les deux secrets au compose, `docker compose up`, `/moi/droits` réel. Fiche : `stories/STORY-1407.md`.
- 🖥 STORY-1404 — **code** : assurance PR #36 (`MNV-1404`, tête `1ef641d`, base `MNV-1395`), non fusionnée, à intégrer par le poste 1 (après #35). Lire une police par son numéro pour pré-remplir la déclaration ; la recevabilité juge le contrat au jour du sinistre. **Reste à prouver sur le poste 1** : compose, `liaison-assureur` réel, rebase. Fiche : `stories/STORY-1404.md`.
- 🖥 STORY-1401 — **code** : sinistres PR #68 (`MNV-1401`, tête `d8cec22`, base `MNV-1400`), non fusionnée, à intégrer par le poste 1 (après #67). Registre des réclamations (réclamant, retards, parts sur 12 mois), bloc « À valider », auteurs nommés, victime et gestes au comité, schémas de réponse. **Reste à prouver sur le poste 1** : Docker, pile réelle, rebase. Fiche : `stories/STORY-1401.md`.
- 🖥 STORY-1400 — **code** : sinistres PR #67 (`MNV-1400`, tête `9a2daf7`, base `MNV-1397`), non fusionnée, à intégrer par le poste 1 (après #66). Art. 231 et pénalité au corporel automobile seul ; la branche se déduit d'un type `AUTO_*` (sans elle, un corporel auto n'avait ni délai ni pénalité). **Reste à prouver sur le poste 1** : rattrapage sur MongoDB réel, Docker, rebase. Fiche : `stories/STORY-1400.md`.
- 🖥 STORY-1397 — **code** : sinistres PR #66 (`MNV-1397`, tête `66cb72f`, base `MNV-1396`), non fusionnée, à intégrer par le poste 1 (après #65). Files paginées, gestes ouverts et fermés, schémas de réponse, libellés. **Reste à prouver sur le poste 1** : Docker, pile réelle, rebase. Fiche : `stories/STORY-1397.md`.
- 🖥 STORY-1396 — **code** : sinistres PR #65 (`MNV-1396`, tête `30c919e`, base `MNV-1392`), non fusionnée, à intégrer par le poste 1 (après #64). Circonstances de la déclaration, pièces demandées, rapport de police conditionnel. **Reste à prouver sur le poste 1** : Docker, MongoDB et Kafka réels, rebase. Fiche : `stories/STORY-1396.md`.
- 🖥 STORY-1395 — **code** : assurance PR #35 (`MNV-1395`, tête `b492f12`, base `MNV-1394`), non fusionnée, à intégrer par le poste 1 (après #34). La charge et la réassurance pour la direction : `GET /api/v1/assurance/charge`, lecture seule ; payé, recours, primes « non disponibles ». **Reste à prouver sur le poste 1** : droit `assurance:etats:consulter` dans `auth-service`, `docker compose up`, e2e sur la pile. Fiche : `stories/STORY-1395.md`.
- 🖥 STORY-1394 — **code**, corrigé le 25/12 (réouverture : provision « provisoire, à confirmer », `GET …/provisions/a-confirmer`, export marqué) : assurance PR #34 (`MNV-1394`, tête `e033509`, base `MNV-1367`), non fusionnée, à intégrer par le poste 1 (après #33 et plateforme #88). T2 : carte brune et recours par compagnie ; provision à zéro à `dossier.cloture`, rétablie à `.rouvert`. **Reste à prouver sur le poste 1** : sujets et schémas, `docker compose up`, suites Kafka et de câblage, e2e sur la pile. Fiche : `stories/STORY-1394.md`.
- 🖥 STORY-1392 — **code** : sinistres PR #64 (`MNV-1392`, base `MNV-1369`, tête `8c02287`) et plateforme PR #88 (base `MNV-1350`), non fusionnées, à intégrer par le poste 1 (après sinistres #63 et plateforme #84). Faits `dossier.ouvert`, `.cloture`, `.rouvert` émis ; carte brune et compagnie adverse au dossier et dans `dossier.changed@1`. **Reste à prouver sur le poste 1** : sujets et schémas, `docker compose up`, suites Kafka et de câblage, e2e sur la pile. Fiche : `stories/STORY-1392.md`.
- 🖥 STORY-1367 — **code** : assurance PR #33 (`MNV-1367`, tête `bffad3e`, base `MNV-1380`), non fusionnée, à intégrer par le poste 1 (après #32). Les états trimestriels T1 et T2 : sinistres ouverts et clos en stock et flux, datés, avec auteur et échéance ; payé, recours entre compagnies et carte brune « non disponibles ». **Reste à prouver sur le poste 1** : `docker compose up` (avec `AUTH_SERVICE_URL`), suites Kafka et de câblage, e2e sur la pile, droits `assurance:etats:*`. Fiche : `stories/STORY-1367.md`.
- 🖥 STORY-1369 — **code** : sinistres PR #63 (`MNV-1369`, tête `edc9c2d`, base `MNV-1368`), non fusionnée, à intégrer par le poste 1 (après #62). La notification numérique : dénonciation de la transaction par tout moyen qui fait foi, preuve de réception exigée, transition 42 enfin praticable, offre `2026.2`. **Reste à prouver sur le poste 1** : `docker compose up`, suites Kafka et de câblage, e2e sur vrai MongoDB, rebase de la pile. Fiche : `stories/STORY-1369.md`.
- 🖥 STORY-1368 — **code** : sinistres PR #62 (`MNV-1368`, tête `396e9ae`, base `MNV-1388`), non fusionnée, à intégrer par le poste 1 (après #61). Le procès-verbal : réception qui arrête le suivi, relance à l'unité avec courrier prêt, rectificatif sans écraser, dossier qui avance sans lui au corporel automobile. **Reste à prouver sur le poste 1** : `docker compose up`, suites Kafka et de câblage, pièce `ged` réelle, jalons sur Redis, droit dans `auth-service`, rebase de la pile. Fiche : `stories/STORY-1368.md`.
- 🖥 **Poste 2, lot 9 (24/12) — STORY-1345 → 1350 réservées** (EPIC-216 : cockpit et indicateurs, plan de contrôle,
  dossier CRCA ; volet fraude d'EPIC-212 : signaux et score, revue humaine, dossier `BLOQUE`), sans Docker, sans
  paiement, sans recours. `prospera-sinistres-service`, dossiers neufs du module `sinistres` (`pilotage/`, `controle/`,
  `crca/`, `fraude/`), branches `MNV-1345` → `MNV-1350` empilées sur `MNV-1326`. La table des transitions n'est pas
  modifiée ; seule 1350 écrit au dossier (`signauxBloquants`, constats de la revue) : collision possible avec
  1296, 1297, 1311 et 1298 sur `dossiers/`, à résoudre au rebase. Suivi : `coordination/journal-poste-2.md`.
- 🖥 STORY-1366 — **code** : sinistres PR #59 (`MNV-1366`, tête `c27a267`, base `MNV-1365`), non fusionnée, à intégrer par le poste 1 (après #58). Le registre des sinistres : numéro continu par exercice de survenance, évaluations et provisions en historique, listes mensuelle et annuelle, export signé ; payé et recours « non disponibles ». **Reste à prouver sur le poste 1** : rebase de la pile, `docker compose up`, suites Kafka et de câblage, droits `sinistres:livre:*` dans auth-service. Fiche : `stories/STORY-1366.md`.
- 🖥 STORY-1365 — **code** : sinistres PR #58 (`MNV-1365`, tête `fe7acd8`, base `MNV-1381`), non fusionnée, à intégrer par le poste 1 (après #57). Les victimes du corporel automobile (conducteur, passager, piéton) : refus de garantie et baisses fermés pour qui ne conduisait pas, réserve de recours ; corrige aussi les transitions 4, 13, 24, qu'aucune commande n'ouvrait. **Reste à prouver sur le poste 1** : rebase de la pile, `docker compose up`, suites Kafka et de câblage. Fiche : `stories/STORY-1365.md`.
- 🖥 STORY-1350 — **code** : sinistres PR #56 (`MNV-1350`, tête `ed8db46`, base `MNV-1349`), non fusionnée, à intégrer par le poste 1 (après #55). Le dossier `BLOQUE` : suspension portée au dossier, constats de la revue pour les transitions 37 et 38, escalade du corporel, suites de la confirmation, jamais « fraude » vers l'extérieur. **Reste à prouver sur le poste 1** : `docker compose up`, suites Kafka et de câblage, rattrapage des dossiers existants, rebase de la pile. Fiche : `stories/STORY-1350.md`.
- 🖥 STORY-1349 — **code** : sinistres PR #55 (`MNV-1349`, tête `183bb55`, base `MNV-1364`), non fusionnée, à intégrer par le poste 1 (après #54). La revue humaine de la fraude : ouverte à `SUSPECT`, `BLOQUE` ou sur signalement, avis du contrôle interne, écartement ou confirmation motivés, séparation des fonctions, file priorisée, cockpit et plan ; droits existants, rien au dossier. **Reste à prouver sur le poste 1** : `docker compose up`, suites Kafka et de câblage, rattrapage des revues sur une base existante. Fiche : `stories/STORY-1349.md`.
- 🖥 STORY-1364 — **code** : sinistres PR #54 (`MNV-1364`, tête `52ed158`, base `MNV-1363`), non fusionnée, à intégrer par le poste 1 (après #53). Les délais CIMA 004/2021 en version `2026.2` (date d'effet 01/08/2023 réglable, à confirmer par un juriste), décès « un mois après les pièces », dossiers ouverts recalculés au démarrage avec trace. **Reste à prouver sur le poste 1** : `docker compose up`, suites Kafka et de câblage, recalcul sur une base existante, jalons sur vrai Redis. Fiche : `stories/STORY-1364.md`.
- 🖥 STORY-1348 — **code** : sinistres PR #51 (`MNV-1348`, tête `5bb2aea`, base `MNV-1347`), non fusionnée, à intégrer par le poste 1 (après #50). Les signaux de fraude et le score à quatre niveaux : neuf règles paramétrées (la compagnie publie ses versions), « non calculé » distinct d'absent, historique, recalcul à l'écriture, la nuit et à la demande ; aucun effet sur le dossier. **Reste à prouver sur le poste 1** : `docker compose up`, suites Kafka et de câblage, balayage sur vrai Redis, police lue chez `assurance`, volume. Fiche : `stories/STORY-1348.md`.
- 🖥 STORY-1347 — **code** : sinistres PR #50 (`MNV-1347`, tête `929f7ce`, base `MNV-1346`), non fusionnée, à intégrer par le poste 1 (après #49). Le dossier prêt pour la CRCA : complétude puis, en un geste, une archive (document et tableurs) ; santé par type seulement ; pièces sans version ni empreinte, règlements et quittances « non disponibles » ; journal remis à `AUD` seul (Q-PO-1347-1). **Reste à prouver sur le poste 1** : `docker compose up`, suites Kafka et de câblage, un export sur la pile et sa mesure. Fiche : `stories/STORY-1347.md`.
- 🖥 STORY-1346 — **code** : sinistres PR #49 (`MNV-1346`, tête `9350b58`, base `MNV-1345`), non fusionnée, à intégrer par le poste 1 (après #48). Le plan de contrôle interne : quatorze tests sur les données (cinq « non disponibles » tant que les règlements n'y sont pas), constats jamais supprimés, files de `AUD`, échantillon tiré au sort, revue mensuelle visée, export de la piste d'audit. Fiche : `stories/STORY-1346.md`.
- 🖥 STORY-1345 — **code** : sinistres PR #48 (`MNV-1345`, tête `ece7d1d`, base `MNV-1326`), non fusionnée, à intégrer par le poste 1 (après #47). Le cockpit des sinistres par rôle et par portée : dix-neuf indicateurs recalculés à la lecture, chaque nombre menant à sa liste, export ; ce qui dépend du paiement est « non disponible » ; corrigé : `REGLE` dans les files de silence, cumul dans les gestes de « à valider ». **Reste à prouver sur le poste 1** : `docker compose up`, suites de câblage et Kafka, mesure à volume, rebase de la pile. Fiche : `stories/STORY-1345.md`.
- 🖥 **Poste 2, lot 7 groupe 1 suite (24/12) — STORY-1337 → 1340 réservées** (EPIC-215 : réassurance par traité et
  millésime, coassurance, état PSAP, export comptable des provisions et cessions), sans Docker, sans paiement.
  `prospera-assurance-service` (module `assurance`, hors de la comptabilité CIMA éteinte), branches `MNV-1337` →
  `MNV-1340` empilées sur `dev`. Le triangle de liquidation, le boni/mali et les données CRCA (FR-189 fin, FR-192)
  attendent les montants payés de `paiement` : non pris. Suivi : `coordination/journal-poste-2.md`.
- 🖥 STORY-1340 — **code** : assurance PR #31 (`MNV-1340`, base `MNV-1339`, tête `95039e4`), non fusionnée, à intégrer par le poste 1 après #28, #29 et #30. L'export pour la comptabilité des provisions et des cessions : propositions de mouvements numérotées par période, idempotentes par clé d'origine, débits = crédits, table des comptes de démonstration remplaçable par celle de la compagnie, CSV ; jamais une écriture au grand livre, rien de `paiement`. Prouvé sans Docker : 26 tests unitaires neufs, e2e 11/11, 17 mutations rougies. Aucune demande aux autres groupes. **EPIC-215 : le lot du poste 2 (1337 → 1340) est rendu en `code`.**
- 🖥 STORY-1337 — **code** : assurance PR #28 (`MNV-1337`, base `dev`), non fusionnée, à intégrer par le poste 1. Les traités de réassurance par millésime (quote-part, excédent de sinistre ; versionnés sans écraser ; `DT`/`DG` saisissent, `GEST`/`CPT` lisent ; démonstration marquée ; LC reçu), la cession de chaque dossier rangée en mouvement à chaque mouvement de provision effectif, l'avis « à aviser » au seuil majeur ; 10 mutations rouges. Reste au poste 1 : `docker compose up`, e2e MongoDB, consommateur Kafka. Demande à B : envoyer l'avis au réassureur (notification).
- 🖥 STORY-1338 — **code** : assurance PR #29 (`MNV-1338`, base `MNV-1337`, tête `fea270f`), non fusionnée, à intégrer par le poste 1 après #28. La clé de coassurance lue du LC (qui fait foi) ou saisie par `RESP`/`DT` avec sa pièce justificative (somme 100 %, apériteur ou coassureur, versionnée sans écraser) ; le dossier rattaché à sa police par un acte daté ; la cession de 1337 calculée sur la part de la compagnie après la clé, dans son point unique ; la charge nette lisible par dossier (`brut = part des coassureurs + cédé + net`). Prouvé sans Docker : 49 tests unitaires neufs, e2e 11/11, 13 mutations rougies. Demande à `sinistres` : le numéro de police dans `sinistres.dossier.changed` ; demande à B : informer les coassureurs à l'ouverture. La part des coassureurs sur les règlements attend `paiement`. Détail : `stories/STORY-1338.md`.
- 🖥 STORY-1339 — **code** : assurance PR #30 (`MNV-1339`, base `MNV-1338`, tête `2d79ed6`), non fusionnée, à intégrer par le poste 1 après #28 et #29. L'état des provisions à une date d'arrêté choisie, reconstruit des mouvements sans recalcul : par exercice de survenance, brut, part cédée, part des coassureurs, net, dernier mouvement ; total = somme des dossiers au franc près ; « sans traité » jamais cédé à zéro ; IBNR renseigné ou importé, jamais calculé (J-22) ; export CSV. Prouvé sans Docker : 25 tests unitaires neufs, e2e 11/11, 15 mutations rougies. Demande à `sinistres` : le motif `RISQUE_PENALITE`. Triangle, boni/mali et note de synthèse attendent `paiement`. Détail : `stories/STORY-1339.md`.
- 🖥 **Poste 2, lot 7 (24/12) — STORY-1322 → 1326 réservées** (EPIC-213 : la recherche unique, ses filtres et sa
  mesure de volume, le journal des consultations, la fiche « répondre pendant l'appel », les réclamations), sans Docker,
  sans paiement. `prospera-sinistres-service`, dossiers neufs du module `sinistres` (`recherche/`, `consultations/`,
  `fiche/`, `reclamations/`), branches `MNV-1322` → `MNV-1326` empilées sur `MNV-1295` (pile du lot 6). Aucune
  transition de la table touchée : pas de collision voulue avec 1311 → 1298. Suivi : `coordination/journal-poste-2.md`.
- 🖥 STORY-1326 — **code** : sinistres PR #47 (`MNV-1326`, tête `f69c41a`, base `MNV-1325`), non fusionnée, à intégrer par le poste 1 (après #46). Les réclamations des assurés : accusé J+5, réponse J+30, escalade J+60 au DG par l'échéancier, verdict avec preuve du dossier, plan d'action de la qualité, santé masquée ; le dossier n'est jamais modifié. **Reste à prouver sur le poste 1** : `docker compose up`, suites de câblage et Kafka, un jalon réel sur Redis, rebase de la pile. Fiche : `stories/STORY-1326.md`. **EPIC-213 : le lot 7 sinistres du poste 2 (1322 → 1326) est rendu en `code` ; intégrer #43 → #47 dans l'ordre, après #34 → #39.**
- 🖥 STORY-1325 — **code** : sinistres PR #46 (`MNV-1325`, tête `6886da8`, base `MNV-1324`), non fusionnée, à intégrer par le poste 1 (après #45). La fiche « répondre pendant l'appel », son impression et le téléphone révélé par un geste tracé ; santé masquée selon AD-8 dans toute vue du dossier. ⚠ `declaration.telephone` devient `telephoneMasque`. **Demandes au groupe C (poste 1)** : (a) la chaîne 1296/1297/1311 range au dossier « payé », « reste à payer » et le motif d'un ordre non émis, puis `fiche/fiche.ts` les lit ; (b) `liaison-assureur` publie la date de dernière lecture aussi tant que la donnée reste fraîche. **Reste à prouver sur le poste 1** : `docker compose up`, suites de câblage et Kafka, rebase de la pile. Fiche : `stories/STORY-1325.md`.
- 🖥 STORY-1324 — **code** : sinistres PR #45 (`MNV-1324`, tête `7fe5319`, base `MNV-1323`), non fusionnée, à intégrer par le poste 1 (après #44). Journal des consultations (AD-17) : toute lecture de dossier, résultat de recherche ouvert et refus tracés, santé en ligne distincte sans aucune valeur, pas de trace = pas de donnée, `AUD` seul, « mon historique », export, contrôle de chaîne. **Reste à prouver sur le poste 1** : `docker compose up`, suites de câblage et Kafka, index sur la pile, rebase de la pile. Fiche : `stories/STORY-1324.md`.

- 🖥 STORY-1323 — **code** : sinistres PR #44 (`MNV-1323`, tête `b7b9e06`, base `MNV-1322`), non fusionnée, à intégrer par le poste 1 (après #43). Filtres cumulables (volet, étape, gestionnaire, sans gestionnaire, pièces manquantes, hors délai, chèque à remettre lu du statut du dossier : rien du paiement), regroupement sous la police, ligne de résultat (origine, étape + phase, dernière action et auteur, cote affichée jamais cherchée), index 2026.2. **Défaut de 1322 corrigé** : en Mongo la portée du rôle était écrasée par la saisie à deux mots (un `GEST` voyait un autre volet). Mesure réelle sur 50 000 lignes : pire p95 294 ms en mémoire, 625 ms sur MongoDB 7.0.14 local. **Reste à prouver sur le poste 1** : `docker compose up`, suites Kafka et de câblage, banc sur la pile, rebase, `POST …/recherche/reconstruction`. Fiche : `stories/STORY-1323.md`.
- 🖥 STORY-1322 — **code** : sinistres PR #43 (`MNV-1322`, base `MNV-1295`), non fusionnée, à intégrer par le poste 1 (après #34 → #39). L'index `sinistres_recherche` écrit au seul point `inserer`/`remplacer` de la transaction du dépôt, la recherche unique `GET …/recherche` (sept critères, accents/casse/ponctuation, préfixe, mots cumulés, téléphone et pièce par index aveugle, portée du rôle, 3 caractères, « aucun résultat pour … »), la reconstruction idempotente. **Reste à prouver sur le poste 1** : `docker compose up`, suites de câblage et Kafka, banc MongoDB réel, rebase de la pile. Fiche : `stories/STORY-1322.md`.
- **STORY-1263, correctif Q-PO-1263-7 — FUSIONNÉ le 23/12** : bilan-service #238 (`dev` `c98dddc`), `gate-1263` 31/31. Un
  suffixe fait de zéros est refusé au registre des bailleurs et n'est plus nommé dans « suffixes non déclarés ». Fiche :
  `stories/STORY-1263.md`.
- **FE-091 (lot 9, 5 pts) — DONE le 23/12** : liasse au système minimal de trésorerie, onglets pilotés par le référentiel,
  frontend-expert-comptable #136 (`dev` `e1c28ac`), sans Docker ; fiche `frontend-stories/FE-091.md` (done), captures
  validées (28, 1280/360). Vitest complet : 42 échecs sous charge, rejoués à part (296/296), suite non relancée d'un bloc.
  Rien vérifié contre un service déployé. **Non tenus** : notes du SMT (absentes de `smt-togo@1.1`), comparaison au seuil
  de l'art. 13 (publié nulle part). **Tâche backend de C n° 8** (`bilan-service`, prioritaire, après #238) : (c) l'axe SN/SMT
  d'une entreprise n'est pas lu (409 `REFERENTIEL_AMBIGU`, ou liasse au SN pour une balance au SMT) ; (a) notes du SMT ;
  (b) seuils de l'art. 13 ; (d) CRD/CRE/CRF à 0 sans « non calculé » ; (e) libellés de contrôles et mots internes.
- **FE-033 (lot 9, 5 pts) — DONE le 22/12** : TFT, notes annexes et contrôles de cohérence, frontend-expert-comptable #129
  (`dev` `2e13b3b`), sans Docker ; fiche `frontend-stories/FE-033.md` (done), captures validées (32, 1280/360). Hors
  story : « Aller à une note » → FE-092 (A), intermontants DSF → FE-078 (A), compléments → FE-080. Écart du TFT de démo à
  300 000 (STORY-434). Défaut non bloquant du mock e2e : sans comparatif, `ZA` reste à 700 000 (tuile « non calculable »).
- **FE-032 (lot 9, 3 pts) — DONE le 22/12** : compte de résultat N/N-1, frontend-expert-comptable #118 (`dev` `f695359`),
  sans Docker ; fiche `frontend-stories/FE-032.md` (done), captures validées (22, 1280/360). Rendus sans maquette validés,
  à porter au prototype : encart « balance après détermination du résultat », tableau à 360 px (libellé figé, montants
  défilants). Export → FE-038 ; contrôles 3 et 5 attendus de FE-078 (→ A) ; repères CA/VA/EBE sur `XB`/`XC`/`XD` (SYSCOHADA).
- 🖥 STORY-1311 — **en cours (sans Docker)** : l'amendement `2026.3` de la table des sinistres (arbitrages de Fable
  Q-PO-1296-4 et Q-PO-1297-3) : ligne 14b `EN_VALIDATION → ORDRE_EMIS` (l'accord rangé repris après un rejet, sans
  nouvelle offre) ; la quittance d'un ordre électronique séparée de sa libération, dans les deux sens. Branche `MNV-1311`,
  base `MNV-1297`. Fiche : `stories/STORY-1311.md`.
- 🖥 STORY-1297 — **code** : sinistres #41, à intégrer sous Docker (`MNV-1297`, tête `32e1387`, base `MNV-1296`, après
  #34 → #40). La quittance née avec l'ordre, signée avant tout paiement électronique ; le chèque émis (17), remis au
  guichet (20), opposé (21), paliers du chèque non retiré ; statut écrit = statut dérivé ; route `quittance` ; deux faits
  (schémas à publier dans la plateforme). Suite 90/91 (1 ignorée), 32 mutations rouges. Suivante : 1298 sur `MNV-1297`.
  Fiche : `stories/STORY-1297.md`.
- 🖥 STORY-1296 — **code** : sinistres #40, à intégrer sous Docker (`MNV-1296`, tête `d827081`, base `MNV-1295`, après
  #34 → #39). L'ordre de règlement né de l'accord (transition 14), identité `REG-…` et empreinte, libération 24 h,
  suspension, rejet par la comptabilité (19), vue `reglements`, quatre faits (schémas à publier dans la plateforme).
  Suite 89/90 (1 ignorée), 22 mutations rouges. Suivante : 1297 sur `MNV-1296`. Fiche : `stories/STORY-1296.md`.
- 🏁 **lot 6 du poste 2 terminé** (1290 → 1295 en `code`, pile #34 → #39 à intégrer dans l'ordre ; 1296 → 1299 rendues au groupe C).
- 🖥 STORY-1295 — **code** : sinistres PR #39 (`MNV-1295`, tête `d1fc92a`, base `MNV-1294`), non fusionnée, à intégrer par le
  poste 1 (après #34 → #38). L'accord enregistré par l'accueil sur la pièce signée (identité, empreinte de l'offre signée,
  double enregistrement au-dessus de 3 000 000 FCFA, `eligibleLe` au corporel), la contre-proposition (15, l'instruction
  reprend), le refus qui mène au litige (16), le silence (relance J+15, alerte J+30, `EXPIREE` lue, arbitrage, pli
  `RETOURNEE`, 27 calculée). Aucun ordre de règlement ni transition 14. **Reste à prouver sur le poste 1** : `docker
  compose up`, banc MongoDB réel, suites Kafka et de câblage, rebase de la pile. Fiche : `stories/STORY-1295.md`.
- 🖥 STORY-1294 — **code** : sinistres PR #38 (`MNV-1294`, tête `71909a0`, base `MNV-1293`), non fusionnée, à intégrer par le
  poste 1 (après #34, #35, #36 et #37). Les délais légaux du corporel automobile : chronomètre calculé à chaque lecture
  (12 mois, décès 8 mois, provisionnelle, définitive après consolidation, demande motivée 30 jours), séparé des délais
  internes ; suspensions automatiques des art. 247 et 249-250 fusionnées avec les saisies ; pénalité de 5 % par mois
  entamé exposée (montant, base, période, source, « estimation, base non validée »), jamais payée ; faits datés et
  signés ; réduction motivée du `RESP` ou du `DG`. 1 GET en lecture seule (manifeste `7f151b7f`), 2 POST ; aucun fait
  neuf, aucun paiement. **Reste à prouver sur le poste 1** : `docker compose up`, banc MongoDB réel (`delaisLegaux`), e2e
  sans stub, suites de câblage et Kafka, rebase après #34 → #37. **Demande → B** : l'alerte « échéance légale proche ou
  dépassée » se lit sur `GET …/delais-legaux` et sur les jalons de 989. Fiche : `stories/STORY-1294.md`.
- 🖥 STORY-1293 — **code** : sinistres PR #37 (`MNV-1293`, tête `c737a39`, base `MNV-1292`), non fusionnée, à intégrer par le
  poste 1 (après #34, #35 et #36). L'offre définitive, provisionnelle (corporel) ou partielle (hors corporel) née de la
  décision validée, scellée par son empreinte, avec ses mentions légales verrouillées ; l'envoi est la transition 10b avec
  canal, personne et preuve (le constat de preuve est calculé par le service) ; délai de 48 heures ouvrées du calendrier de
  la compagnie, tenu ou non rangé à l'envoi ; alerte du `RESP` lue sur `GET …/offres/a-envoyer` (2 GET en lecture seule).
  **Reste à prouver sur le poste 1** : `docker compose up`, banc MongoDB réel (`offres`), e2e sans stub, suites de câblage
  et Kafka, rebase après #34, #35, #36. **Demande → B** : l'envoi physique de l'offre (notification, courrier, SMS,
  WhatsApp) part du fait `sinistres.dossier.changed@1` au statut `OFFRE_ENVOYEE` ; l'alerte « validée et non envoyée »
  se lit sur `GET …/offres/a-envoyer`. Fiche : `stories/STORY-1293.md`.
- 🖥 STORY-1292 — **code** : sinistres PR #36 (`MNV-1292`, tête `0f4d7d6`, base `MNV-1291`), non fusionnée, à intégrer par le
  poste 1 (après #34 et #35). Le comité sinistres : composition à 4 sièges (titulaire + suppléant), séance convoquée sur une liste
  de dossiers, quorum de 3 sièges, votes nominatifs (instructeur exclu), majorité des présents et voix du président, délai de
  5 jours ouvrés (alerte au 3e, repli en délibération écrite), refus motivé qui renvoie le dossier, procès-verbal scellé SHA-256 et
  rangé au dossier ; le visa du `DT` (le `DG` s'il a voté) est la transition 10a ; les votants entrent dans `ceuxQuiOntDecide`
  (4 GET en lecture seule). **Reste à prouver sur le poste 1** : `docker compose up` (modèles Mongo `SinistresComiteComposition` et
  `SinistresComiteSeance`), suites de câblage et Kafka, banc MongoDB réel (séances en Mixed, verrou `version`), e2e sans stub,
  rebase après #34 et #35. **Demande → B** : convocation, alerte du 3e jour ouvré et bascule en délibération écrite au 5e (état
  lu sur `GET …/comite/seances/{id}` : `delai.etat`, `mode`). Fiche : `stories/STORY-1292.md`.
- 🖥 STORY-1291 — **code** : sinistres PR #35 (`MNV-1291`, tête `dcadd72`, base `MNV-1290`), non fusionnée, à intégrer par le
  poste 1 (après #34). La matrice de délégation appliquée à la décision : suppléance datée (personne nommée, 30 jours,
  registre), limites de paiement et de provision séparées par rôle, montant validé du signataire, cumul anti-fractionnement
  (`validation.decisions`), « celui qui décide ne paie pas » par la personne, constats de séparation lisibles de `AUD`
  (`GET …/dossiers/{id}/separation`, `GET /sinistres/suppleances`). **Reste à prouver sur le poste 1** : `docker compose up`,
  suites de câblage et Kafka, banc MongoDB réel, e2e sans stub, recopie du manifeste `sinistres` depuis le SHA fusionné,
  rebase après #34. Fiche : `stories/STORY-1291.md`.
- 🖥 STORY-1290 — **code** : sinistres PR #34 (`MNV-1290`, tête `459ba43`, base `dev`), non fusionnée, à intégrer par le
  poste 1 (en tête de la pile 1290 → 1299). Envoi en validation avec une fiche de décision figée (points forts et vigilances
  sourcés, tolérances 10 % / 25 % datées, aucun pourcentage au corporel, fraude seule bloquante) et renvoi motivé (11, 12, 13)
  montré dans la file ; `GET …/dossiers/{id}/decision`. **Reste à prouver sur le poste 1** : `docker compose up`, suites de
  câblage et Kafka (binding natif absent ici), banc MongoDB réel, e2e sans stub, recopie du manifeste `sinistres` depuis le
  SHA fusionné de la PR de docs, rebase. Fiche : `stories/STORY-1290.md`.
- ↩ **STORY-1296 → 1299 rendues au groupe C par l'utilisateur (20/12)** : elles touchent au paiement (ordre de
  règlement, quittance et chèque, espèces/LBC-FT/72 h/export, clôture) ; le poste 2 s'arrête à 1295. Plus réservées,
  aucune fiche : C les prend sur le poste 1 dans l'ordre du dossier, après l'intégration de la pile 1290 → 1295.
- 🖥 **poste 2 : STORY-1290 → 1295 réservées (19/12 ; 1296 → 1299 rendues le 20/12), codées dans l'ordre du dossier** (lot 6 du poste 2, décision de
  l'utilisateur du 19/12) : l'assurance de la décision à la clôture, `prospera-sinistres-service` (module `sinistres`),
  EPIC-209 → 211 — 1290 envoi en validation (FR-77, 80), 1291 délégation et « celui qui décide ne paie pas » (FR-78, 81),
  1292 comité sinistres (FR-79), 1293 offre sous 48 h ouvrées (FR-82, 84), 1294 délais légaux du corporel et pénalité
  de 5 % (FR-85), 1295 accord, contre-proposition, refus, relances (FR-86 → 89, 124), 1296 ordre de règlement (FR-90 →
  92, 99), 1297 quittance et chèque (FR-94, 96, 97, 101), 1298 espèces, LBC/FT, 72 h, export (FR-98, 100, 102, 103),
  1299 clore, sortir, rouvrir (FR-104, 105, 107, 121, 123, 126). PR empilées dans cet ordre. **Aucune session du
  poste 1 ne les prend.** Elles reviendront marquées `code` (PR non fusionnées). Suivi : `coordination/journal-poste-2.md`.
- **STORY-1263 (lot 10 n° 36, EPIC-284, 5 pts) — DONE le 21/12** : suivi par bailleur SYCEBNL (suffixe de compte, compte racine,
  états par bailleur), codé par le poste 2, **intégré par le poste 1** : balance #219 → `dev` `836a23c`, bilan #237 → `dev`
  `9fc92a3`. Compteurs 47/41 et 41/29 ; `openapi.json` de bilan régénéré (+587). Contrat tel qu'annoncé le 19/12.
  **⚠ Défaut de STORY-1237, déjà sur `dev`, corrigé dans #237** : `PUT …/bilan/etats/{id}/complements` répondait 200 et perdait
  `projet` (`H`, premier exercice, reprise des cumuls) ; la liasse d'un projet SYCEBNL ne pouvait pas être figée par l'API. Contrat
  inchangé. Preuves : balance `gate-1263` 11/11, bilan lint/tsc/build 0, unitaires 460 suites (16 042), e2e 54 suites (4 181), MongoDB réel 46/46,
  `gate-1263` 30/30. **→ A (FE-189, porté par C)** : confirmée, lire `bailleurs` et `par-bailleur` ; exports par bailleur à faire
  (Q-PO-1263-6). **→ B, → D** : aucune demande. Fiche `stories/STORY-1263.md` (done).
- **STORY-1264 (lot 10 n° 37, EPIC-285, 3 pts) — DONE le 20/12** : contributions volontaires en nature SYCEBNL (classe 9,
  note 1), bénévolat au SMIG du paquet fiscal, codé par le poste 2, **intégré par le poste 1** : bilan #236 → `dev` `986bc70`.
  Compteurs 46/40 et 40/28 ; `openapi.json` régénéré (+989). **Défaut corrigé** : le SMIG se lit au paquet de l'année de
  clôture (Q-PO-1264-6, « ⚠ Contrats », docs #1664). Unitaires 453/453 suites, e2e 54/54, MongoDB réel 40/40, `gate-1264`
  31/31 sur vrai fiscal-service (`fiscal-tg-entreprise@2026.2` du catalogue lu, 30 289, sans valeur en dur). **→ A (FE-189,
  porté par C)** : note 1 et `smigHoraire.version` aux routes. bilan #237 (1263) reciblée sur `dev` (à rebaser
  `--onto origin/dev b99d5f9`). Fiche `stories/STORY-1264.md` (done).
- **FE-180 (lot 9, 8 pts) — DONE le 18/12** : SYCEBNL à l'écran, frontend-expert-comptable #111 (`dev` `149bfe7`).
  Fiche `frontend-stories/FE-180.md` (done), preuves locales sur `9f0a12b`, captures v2 validées.
  Les éléments neufs restent à porter au prototype. Points ouverts, hors FE-180 :
  - **Ouvert (C, écrans Bilan)** : la carte « Dossier : … » de Bilan s'écrase en colonne étroite à 360 px.
  - **Ouvert (→ A, FE-077, commit `afc6142`, PR front de FE-077)** : la coque déborde à 360 px (avatar, étapes
    d'activation).
  - **Ouvert (C, Validation)** : la modale de validation écrit « XOF » quand les états écrivent « F ».
- **STORY-1237 (lot 9 n° 15, EPIC-285, 5 pts) — DONE le 17/12** : la liasse SYCEBNL figée et versionnée, exportée
  en PDF et XLSX (gel commun, paquet d'états scellé `etatsEbnl`, cumuls du tableau emplois-ressources repris de la N-1
  figée, sections SYCEBNL de l'export) ; choix de Fable appliqués (premier exercice attesté, `H` saisi, gel refusé sans
  eux, `ESTIME` imprimé). Fiche `stories/STORY-1237.md` (done) ; bilan-service #230 (`dev` `e2206e4`). Contrat publié
  (« ⚠ Contrats ») ; Q-PO-1237-1 → 4 (défauts appliqués) ; → A (FE-180, porté par C). Débloque FE-180 (liasse), 1238.
  **Correctif du 17/12** (Fable : Q1, Q2 et Q4 confirmées, Q3 changée) : reprise `projet.cumulsDebut`, gel refusé pour
  `CUMULS_A_COMPLETER` et `N1_ROUVERTE`, bilan-service #233 (`dev` `7c1a31d`). La réserve de Q1 est notée dans
  STORY-1262, et FE-180 est complétée (« ⚠ Contrats »). **Correctif du 18/12 (FE-180)** : la reprise ne saisit que
  les lignes de flux de détail, les totaux se calculent, et le gel n'exige plus de total (bilan-service #235, `dev` `30fe7d8` ; « ⚠ Contrats »).
- **STORY-1285 (lot 10, EPIC-268, 8 pts, P5) — DONE le 20/12** : la lettre adaptée pour un client, codée par le poste 2,
  **intégrée par le poste 1** : cabinet #16 → `dev` `af8b6d1`. Unitaires 583 ; e2e MongoDB réel 82/82 (dont
  `lettre-adaptee` 8/8, écrit à l'intégration) ; `docker compose up` ; `gate-1285` 30/30 (garde réelle, `typeEntite` par
  Kafka, y compris un dossier d'avant la story au `dossier.updated`, gestes par l'API, OpenAPI des 8 routes). Corrigé à
  l'intégration : une réécriture identique au modèle n'écrit plus `CLAUSE_REECRITE` à l'historique (rien, ou
  `CLAUSE_RETOUR_AU_MODELE`). Forme des contrats inchangée. **Recopie du manifeste `missions` : elle attend #17** (B fera
  une seule recopie, en 0.10.0, après #16 et #17 ; pas de demande 0.9.0). Fiche `stories/STORY-1285.md` (done).
- **STORY-1286 (lot 10, EPIC-268, 5 pts, P5) — DONE le 20/12** : le modèle de base 2027.1 à variantes par famille de
  mission (annexes A et B obligatoires, clause du mandat des EBNL), codé par le poste 2, **intégré par le poste 1** :
  cabinet #17 → `dev` `46fbd80`. Unitaires 663 ; e2e MongoDB réel 89/89 (dont `modele-2027-variantes` 7/7, écrit à
  l'intégration) ; `docker compose up` ; `gate-1286` 18/18 (garde réelle, famille au catalogue, 2026.1 sans régression,
  console, OpenAPI). Corrigé à l'intégration : des tests périmés par 1286 (49 informations, `identite.inscription`, pastille
  du mandat D-1286-15 ; 11 rouges, code du service inchangé). **Q-PO-1286-6 et 7 tranchées par Fable (20/12)** : la 2027.1
  garde `objet` (rang 5, ouverture M4, `{{mission.perimetre}}`) et `responsabilites` (M8, M9) ; 2027.1 d'essai et note
  § 4.2 alignées. **La 2027.1 n'est pas publiée** : relecture d'un expert-comptable inscrit. **→ B** : recopie du manifeste
  `missions` 0.10.0 (demande ci-dessous). Fiche `stories/STORY-1286.md` (done).
- **STORY-1262 (lot 10 n° 35, EPIC-284, 8 pts) — DONE le 19/12** : budget SYCEBNL par exercice et par ligne (versions
  append-only), engagements, tableau d'exécution budgétaire, codé par le poste 2, **intégré par le poste 1** : bilan #231 →
  `dev` `dcbf0e5`. Conflits résolus (plans C13 ; contrôleurs gardés 45/39 et 39/27 après 1239) ; `openapi.json` régénéré
  (+1032). **Réserve de Fable sur Q-PO-1237-1 appliquée** : `valider` refuse sur `figeable.ok` (`AUCUN_BUDGET`,
  `DECAISSEMENTS_NON_RATTACHES`), tableau scellé dans la liasse figée et joint à l'export, par `PortExecutionBudgetaire`
  (« ⚠ Contrats », docs #1637). Unitaires 448/448 suites, e2e 54/54, MongoDB réel 35/35, `docker compose up`, `gate-1262`
  24/24, mutations 6/6. **→ A (FE-189, porté par C)** : l'exécution se lit à la route ; le refus `AUCUN_BUDGET` mène au
  budget. bilan #236 (1264) reciblée sur `dev` (à rebaser `--onto origin/dev 741c189`). Fiche `stories/STORY-1262.md` (done).
- ⏩ **Consigne de l'utilisateur (17/12, `REGLES-DES-GROUPES.md` §1.11 point 7)** : à la fin de **chaque** story,
  intégrer **une** PR `code` du poste 2 (la première prête de la file du groupe dans « File d'intégration » de
  `coordination/journal-poste-2.md`), puis la cocher dans cette file.
- **STORY-1243 (lot 9 n° 20, 2 pts, P7, R2) — DONE le 19/12** : le statut du paquet fiscal (`GET …/paquets-fiscaux/
  {type}/{pays}/{annee}/statut`), codé par le poste 2, **intégré par le poste 1** : fiscal #110 → `dev` `33edba8`.
  Unitaires 4 803 verts, e2e 463/463, conformité MongoDB réel `statut-paquet` 4/4, `docker compose up`, `gate-1243` 14/14.
  `openapi.json` inchangé après rebase ; contrat inchangé ; aucun défaut ; garantie hors serveur (décision du 16/12).
  **→ A : FE-102** lit la route. #111 (1284) repassée en base `dev`. Fiche `stories/STORY-1243.md` (done).
- **STORY-1284 (lot 9 n° 20 bis, 5 pts, R1, R2) — DONE le 19/12** : un paquet fiscal Togo par loi de finances (2024, 2025,
  2026 enrichi ; 2027 refusé tant que la LF n'est pas parue), codé par le poste 2, **intégré par le poste 1** : fiscal #111 →
  `dev` `969473f`. **Corrigé à la source** : zone franche sur la **loi n° 2011-018** (décision de l'utilisateur du 16/12,
  remplace D-901-6), version datée, `regimesDerogatoires.zoneFranche` (« ⚠ Contrats ») ; paquets régénérés sur le tg-2026
  de `dev`. Unitaires 320 suites, 4 852 verts, e2e 20/20 suites, 463/463, conformité MongoDB réel 6/6 + 4/4 + 10/10, `docker compose up`, `gate-1243` 14/14 ;
  `openapi.json` inchangé. Demande de A (accents, article du taux majoré) servie. **→ B** : publier les six paquets ;
  **→ A (FE-118)** : lire `regimesDerogatoires.zoneFranche`. Q-PO-1284-6 et -7. Fiche `stories/STORY-1284.md` (done).
  **Suite du 20/12 livrée** (verdict Fable) : fiscal #114 → `dev` `64ee7ae` (surcouches zone franche, nouvelle version) ;
  balance #220 → `dev` `2ec517f` (six paquets publiés par C ; MFP exonéré pendant la période à 0 %, puis max(IS palier,
  IMF proportionnel) ; zone non renseignée visible) ; `gate-1284` 31/31. **→ B** : catalogue (demande ci-dessous).
- **STORY-1239 (lot 9 n° 17, 4 pts, P8, R6) — DONE le 19/12** : NAEMA facultatif, indicateurs gardés sans affichage,
  codés par le poste 2, **intégrés par le poste 1** : balance #215 → `dev` `5aa06f1`, bilan #227 → `dev` `8b34b8d`.
  balance : `gate-1239` 14/14 (profil complet sans NAEMA, code gardé, vidé, plus réclamé), e2e 2 661/2 661. bilan :
  repères MongoDB réels 30/30 (cinq gardes simultanées → une ligne ; NAEMA saisi → ligne remplacée et classée), e2e
  4 113/4 113, `docker compose up`, `gate-1239` 13/13 (index unique posé, métadonnées seules, isolation). `openapi.json`
  inchangé ; contrat inchangé. **Défauts d'intégration corrigés** : comptes de contrôleurs gardés après 1235 (invariant
  44/38, portée 38/26) — à reprendre par #231, #236, #237 s'ils ajoutent un contrôleur ; garde `@Optional()` prouvée
  au graphe réel. **→ A (FE-183)** : la route de métadonnées est sur `dev`, aucune forme ne change. Fiche `stories/STORY-1239.md` (done).
- **STORY-1241 (lot 9 n° 19, 3 pts, P3, R4) — DONE le 19/12** : le visa du cabinet sur le dossier pour la banque, codé
  par le poste 2, **intégré par le poste 1** : bilan #226 → `dev` `b780f85`. Repères MongoDB réels 23/23 (visa 5/5 :
  rangé et relu, non réécrit, cinq visas simultanés → un seul), e2e 4 109/4 109, `docker compose up`, `gate-1241` 18/18
  (OpenAPI, garde réelle, refus 401/403/400/404/409, visa relu caduc). `openapi.json` inchangé après rebase ; contrat
  inchangé ; aucun défaut. **→ C** : FE-155 (P3) lit `visa` sur `GET …/dossier`. Fiche `stories/STORY-1241.md` (done).
- **STORY-1240 (lot 9 n° 18, 5 pts, P5) — DONE le 19/12** : les sept missions clés en main et le compteur « honoraires
  facturés grâce à Prospera », codés par le poste 2, **intégrés par le poste 1** : cabinet #15 → `dev` `e60e584`. e2e
  MongoDB réel 74/74, `docker compose up`, `gate-1240` 31/31 (garde réelle du module, compteur par l'API, OpenAPI 3/3).
  Corrigé à l'intégration : une facture annulée (émise puis soldée par avoir) compte et son avoir la retire (le
  compteur retirait deux fois) ; refus de validation 400 (la fiche disait 422). Forme des contrats inchangée. **→ B**
  ouverte : recopie de `missions` 0.8.0. **→ A/C** : FE-144 (P5) lit les trois routes. Fiche `stories/STORY-1240.md` (done).
- **STORY-1169 (lot 9 n° 21, 8 pts) — DONE le 19/12** : la DRC CNSS, codée par le poste 2, **intégrée par le poste 1** :
  paie #6 → `dev` `4ff8690`. e2e MongoDB réel 22/22, `docker compose up`, `gate-1169` 20/20 (OpenAPI 4/4 ; fichier conforme
  au guide public de la CNSS v1.0 : 15 libellés, formatage, codes). Corrigé à l'intégration : les valeurs de départ 2026.2
  (toutes `A_CONFIRMER`) sont nommées dans les réserves de la DRC ; l'e2e du poste 2 (jamais joué) retrouve les lignes par
  matricule. Aucun contrat ne bouge. **Ouvert** : Q-PO-1169-1 (gabarit réel de `compte.cnss.tg`, à comparer au premier
  fichier du cabinet pilote). **→ B** : recopie de `paie` 0.4.0 ✅ servie (catalogue #152, `3211262`). Fiche `stories/STORY-1169.md` (done).
- **Lot bilan, suite du 16/12 (choix de Fable, provisoires) — code livré : bilan-service #229 → `dev` `e465088`.**
  Art. 6 : avertissement non bloquant `systemeEbnl.avertissements[]` (N + N-1 au-delà de 30 M sans bascule) ; pied de
  l'export du registre des donateurs, mot pour mot (PDF, XLSX) ; signature du registre **par le cabinet, sur mandat**
  (`mode: SUR_MANDAT`, `mandat { date, piece }`, 422 sans eux ; « ⚠ Contrats ») ; Q-PO-1234-3 changée (FA, FC, FD
  `ESTIME` quand un compte de l'État ou d'autres financeurs bouge). Fiches `STORY-1235.md` (D-1235-3 corrigée, « Suite du
  16/12 ») et `STORY-1234.md` (« Suite du 16/12 »). **`syscohada-revise@2.7` annulée (17/12)** : la demande
  de B (D-1142-8) est dépassée par le texte (D-1227-1 p. 1049, D-1227-4 p. 265 ; `STORY-1227.md`).
- **STORY-1234 (lot 9 n° 12, EPIC-284, 8 pts) — DONE le 16/12** : les projets de développement sous SYCEBNL
  (art. 4) : tableau emplois-ressources et réconciliation de trésorerie reconstitués des balances, bilan et compte
  d'exploitation du JO (p. 401-402, tables p. 430-431), 26 notes ; paquet d'états `etats-sycebnl-projets@1.0`. Fiche
  `stories/STORY-1234.md` (done) ; bilan-service #225 (`dev` `bfe0ef8`). Contrat publié (« ⚠ Contrats ») ;
  Q-PO-1234-1 → 6 (défauts appliqués) ; → A (FE-180, FE-189, portés par C). Débloque 1237, 1238, 1262 → 1264.
- **Valeurs de départ du référentiel social (16/12, demande de l'utilisateur, valeurs de Fable) — DONE :
  `prospera-paie-service` #5 → `dev` `0c5a96c`.** Version **2026.2 embarquée** (asset `versions/social-tg-2026.2.json`,
  vérifiée au démarrage comme une publication de la console), effet 2026-01-01 : durée légale 40 h, majorations (JOUR 20 %
  sur 34,67 h/mois puis 40 %, NUIT 65 %, DIMANCHE_OU_FERIE 65 %), SMIG 302,89, AMU 5 % + 5 %, toutes `A_CONFIRMER`.
  Un bulletin avec heures supplémentaires se calcule (e2e MongoDB 16/16). Q-PO-1267-1 changée ; fiche
  `stories/STORY-1267.md` § « Valeurs de départ » ; « ⚠ Contrats ». STORY-1169 (poste 2, même dépôt) se rebase sur
  `0c5a96c` : la période 2026-11 de `test/paie.e2e-spec.ts` lit la 2026.2 et n'attend plus.
- **STORY-1236 (lot 9 n° 14, EPIC-285, 5 pts) — DONE le 16/12 : fiscal-service #109, `dev` `e4ad9c4`** (docs #1468 et
  cette PR). Le **report des échéances au premier jour ouvrable** (LPF Art. 5 et 19, arbitrage de Fable du 16/12) dans
  le calcul commun : samedi (à confirmer par le fiscaliste), dimanche, jours fériés publiés par la console ; dépôts et
  paiements, toutes entités, TG. `echeanceOuvrable` servi ; retard, pénalités et tri sur la date effective. Les
  obligations fiscales des EBNL : référentiel sourcé (LPF Art. 22, 23, 26, 27, 49, 50, 99 ; IS, TVA, patente à
  confirmer) et `GET /dossiers/{id}/ebnl/obligations-fiscales`. Q-PO-1236-1 → 6 (défauts appliqués). → B servie (« al »),
  → A ouverte (FE-094, écran de la console). Pièges : (1) **le binaire natif de Kafka ne se charge pas** dans ce
  worktree (« The specified module could not be found ») : câblage, module racine et OpenAPI prouvés avec un doublon
  de la lib (`moduleNameMapper`) ; (2) sous la charge du poste, le fil xlsx dépasse sa minuterie
  (`CLASSEUR_TROP_COUTEUX`) : les suites des livrables se rejouent seules ; (3) les e2e d'obligations datées un samedi
  ou un dimanche changent de date (nouveau contrat) : `obligations.e2e` mis à jour.
- **STORY-1235 (lot 9 n° 13, EPIC-285, 5 pts) — DONE le 16/12 : bilan-service #222, `dev` `5e28873`** (docs #1459 et
  #1465). Le registre des donateurs des EBNL (art. 17) : module `ebnl`, écritures numérotées sans trou, signature du
  représentant légal et chaîne d'empreintes, rapprochement informatif avec le poste RC, export PDF et XLSX (« ⚠ Contrats »).
  Q-PO-1235-1 provisoire, 1235-3 confirmée, 1235-2 changée (adresse électronique déclarable absente). **→ B ouverte** :
  le droit `registre-donateurs:signer`. Reste à C : la case « Le donateur n'a pas d'adresse électronique » au prototype
  (FE-180). Débloque 1236, FE-180, 1237.
- **STORY-1233 (lot 9 n° 11, EPIC-284, 5 pts) — DONE le 16/12** : le SMT des EBNL. Livraison : balance-service
  #212 (`dev` `b3fd9e3`) et bilan-service #223 (`dev` `1f39842`). Q-PO-1233-1 et 1233-2 sont appliquées
  par défaut. Contrat publié (« ⚠ Contrats »). → A : FE-180 (porté par C). Débloque FE-180, 1237 et 1238.
- **Plan des lots 9 et 10 (08/12, décisions de l'utilisateur) : `coordination/PLAN-LOT-9-2026-12-08.md`** — l'expert-comptable 1.0 complète vers le 15/01 : lot 9 jusqu'au 21/12 (recette intermédiaire 1244 et revue de la date le 18-19/12), lot 10 du 04/01 (recette finale 1283 les 13-14/01, verdict le 15/01). C : FE-179, PRA-07 → 09, PRA-11, FE-188, SYCEBNL (1230 → 1238, 1262 → 1264, FE-189), console (1265 → 1267), remparts (1239 amendée, 1240, 1241, 1243, 1169), écrans (FE-032, 033, 091, 180, 144, 145, 152 → 156). 1242 (P2) hors 1.0. Arrêts : 11/12 et 16/12 (maquettes), modèle de langage avant le 14/12. Lancement par l'utilisateur.
- **STORY-1232 (lot 9 n° 10, EPIC-284, 8 pts) — DONE le 15/12 : bilan-service #221, `dev` `70c1893`** (docs #1442 et
  #1457). Ce sont les états des associations sous SYCEBNL : un TFT direct reconstitué des balances, 45 notes et les
  contrôles existants. Le paquet d'états `etats-sycebnl-associations@1.0` est composé sur `sycebnl@1.0`, inchangé. Le refus
  `409 ETATS_EBNL_NON_SERVIS` est publié (« ⚠ Contrats »). Q-PO-1232-1 et 1232-2 sont appliquées par défaut. Rien n'est
  demandé à B ni à D ; → A : FE-180 (porté par C). Débloque 1233, 1234, 1237, FE-180.
  **Ouvert (C, bilan-service, vu en 1232)** : `BilanProductionService` (`emettreActif` / `emettrePassif`) n'émet que les
  postes présents dans la balance N. Un poste porté en N-1 et absent de la balance N (emprunt remboursé, fonds affecté
  repris, si l'import écarte les comptes soldés) perd son comparatif et sa variation au TFT. Cela vaut pour tous les
  référentiels, et 1232 ne le corrige pas. Une story est à placer.
- **Programme sans Dev A, S5 → S14 (08/12, à valider par l'utilisateur)** : `coordination/PLAN-SANS-DEV-A-S5-S14-2026-12-08.md`. Ordre : cabinet, puis assurance, puis le reste. Lot 9 de C proposé : `prospera-sinistres-service` (rendu par D), 205 → 213, 216, recette de la démo de l'assurance (≈ 245 pts), dès la fusion de l'écran 159 et de PRA-10.

### Lot 8 (lancé le 2026-12-01) — `PLAN-LOT-8-2026-11-27.md` §3

- **PRA-09 (Administration, première partie) — DONE le 09/12 : prospera-app #9, `dev` `9f9b9a5`.** Bilan d'installation,
  rôles et droits, données, essai, rendus comme la vue « Espace applicatif » du prototype (captures côte à côte
  `frontend-stories/captures/PRA-09/`) ; maquette validée le 08/12 (`1796753280-d9f9`). Écritures sous `<Ecriture>`,
  exports hors garde. AC-2 sur la vraie pile et Integration Gate d'AC-7 reportés à PRA-11. Deux demandes à B (ci-dessous).
  Q-PO `instance:roles:*` (défaut : `instance:bilan:consulter`). Fichiers de A dits dans la PR (`fr.json`, `generer.mjs`,
  `contrat/README.md`, types d'auth générés, `sonner.tsx`).
- **Sans CI GitHub (décision de l'utilisateur, 09/12)** : GitHub Actions refuse les jobs depuis le 08/12 à 23:55 (facturation),
  et l'utilisateur ne veut pas payer pour le moment. Les PR de C se fusionnent sur les preuves des mêmes étapes jouées sur
  le poste (lint, tsc, tests, build, budget, e2e), dites dans la PR. PRA-09 est la première fusionnée ainsi.
- **PRA-08 (coque) — DONE le 08/12 : prospera-app #8, `dev` `7ca78d8`.** La coque reprend l'« Espace applicatif »
  du prototype (barre latérale et barre du haut de l'app du cabinet ; captures côte à côte `frontend-stories/captures/PRA-08/`),
  ruban « Mode démo » de PRA-07 monté (ses 4 e2e verts), habillage AD-13, contrat d'emplacement AD-16, accueil.
  Q-PO, défauts appliqués : navigation à l'orange Prospera, `instance` = « Administration » sous « Réglages », « Bonjour »
  sans nom, icône générique de module. **Budget de `/accueil` rebasé à 214 655 octets gzip (mesure 195 140), à confirmer.**
  Fichiers de A dits dans la PR (`menu.tsx`, `matrice.test.tsx`, `icones.ts`, `fr.json`, `layout.tsx`). Débloque PRA-10 (tuiles).
- **PRA-07 (coque, décision de l'utilisateur du 08/12) — DONE le 08/12 : prospera-app #7, `dev` `fb6525e`.** Bandeaux
  d'AD-7, `<Ecriture>`, actions hors garde, `<ProtectionObjet>`, fraîcheur ; ruban « Mode démo » (maquette validée le 08/12).
  → C (PRA-08) : monter `<RubanDemo />` et `<PrefixeModeDemo />`, puis passer `COQUILLE_MONTEE` à `true`. PRA-09 et
  PRA-10 (à C depuis le 08/12) peuvent employer `<Ecriture>`.

- **FE-179 (hors plan, écran d'EPIC-159, décision de l'utilisateur du 08/12) — DONE le 10/12 : prospera-frontend-expert-comptable #88, `dev` bb54ac6** (preuves locales sans CI GitHub ; fiche écrite avant le code le 08/12).
  `prospera-frontend-expert-comptable` (dépôt de A), branche `fe-179` : l'app lit l'état publié par la vraie route au lieu
  des entitlements, types générés depuis la copie de `contrat-etat-publie-v1.1`, matrice partagée, menu, garde, bandeaux
  de préavis et de lecture seule. 13 pts. Jalon : 18/12.
  **Ouvert (C, fiscal-service, vu au gate de FE-179 le 09/12)** : sur `dev`, l'installation de `declarations` par le moteur
  reste `EN_ATTENTE`, car la vérification `paquet-fiscal-publie` est en échec à l'étape 2. Trois gates sont rouges
  (`octroi-moteur`, `obligations`, `rejet`), aussi avec le front de `dev`. À traiter quand l'utilisateur lancera le lot 9.
  Le gate du front doit aussi lever `notification-service` (et `mongo-notification`), sans quoi aucun « verify-email » n'arrive.

- **STORY-1089, suite (hors plan, demande de D en 1184 partie 2) — DONE le 09/12 : prospera-cabinet-service #14,
  `dev` d8776e8.** Sans nouvel id. La vue de la mission (dossier et prospect) porte `lien: { statut: ACTIF | UTILISE |
  ANNULE | BLOQUE, expireLe } | null`, le dernier lien créé, jamais le jeton (D-1089-35). Manifeste `missions` inchangé
  (la vue n'y est pas décrite), champ additif. Node 24 : unitaires 496, e2e missions 13/13 et les sept autres suites
  vertes ; mutations 8/8 (service) et 11/13 pures, deux équivalentes nommées. Verrou rendu. → D : SHA et forme envoyés.

- **STORY-1089, suite (hors plan, demande de D en 1184, FE-175 écart 1) — DONE le 09/12 : prospera-cabinet-service #10,
  `dev` a66b7a9.** Sans nouvel id (D-1089-28). La mission d'un prospect : portée `{ organisationId, prospectId,
  raisonSociale }`, une vivante par prospect, signée sans fait, puis `rattacherAuDossier` qui publie
  `missions.mission.signee@1` (charge inchangée ; 409 `MISSION_DEJA_RATTACHEE`) ; `dossierId` facultatif, index par
  dossier et par prospect, ancien `dossierId_1` supprimé au démarrage (D-1089-29 → 34). Annonce docs #1370. Node 24 :
  e2e missions 13/13, unitaires 414 ; mutations 23/23. Manifeste inchangé ; `lister` inchangé pour un dossier.
  Verrou rendu. → D : SHA et forme envoyés.

- **STORY-1090, suite (hors plan, demande de D en 1182, FE-174) — DONE le 08/12 : prospera-cabinet-service #7, `dev`
  137bbbd.** Sans nouvel id (D-1090-24). `PUT` d'un brouillon d'origine `TEMPS` avec `lignes` → 409
  `LIGNES_AU_TEMPS_NON_MODIFIABLES` ; échéance et adresse modifiables ; suppression libre (D-1090-25, 26). Annonce docs
  #1342. Node 24 : unitaires 29 suites / 375 tests, e2e Mongo réel 11/11 ; mutations 31/31. Verrou 12:48 → 12:52, rendu.
  → D : SHA envoyé.

- **STORY-1227 (hors plan, unité U2 du relevé) — DONE le 08/12 : bilan-service #215, `dev` e6a01d5.** `syscohada-revise@2.5`,
  pour les nouveaux octrois seulement : 2394, 2395, 2398 en AL ; 2393 reste en AL, car le tableau de correspondance du
  texte l'y range (p. 1049, D-1227-1) ; RN = 697 ; 687 sort du plan (p. 265), qui compte 1 409 comptes. `@2.4` et
  tous les autres assets restent à l'octet. Empreinte `316b386f62bc382dc408bc35b0e360539e7f868492a753985e58fba5d0a36a57`. Spec 17/17, mutations 12/12, sans Docker.
  Accord de B sous cinq conditions (D-1227-7). → B : recopie (SHA, empreinte et chemin envoyés) ; → D : miroir de
  `dossier-service`. Verrou jamais pris.

- **STORY-1228 (hors plan, unité U4 du relevé, Q-D-35) — DONE le 08/12 : prospera-balance-service #201, `dev` 1ae2929 ;
  prospera-fiscal-service #108, `dev` 7195615.** Les entrées de `catalogueObligations` du paquet fiscal Togo 2026
  référencent leurs comptes déjà publiés (`comptes: { ref, filtre?, champ? }`) : TVA, IS_ACOMPTE, TAF, TCA, TPU,
  TPU_ACOMPTE. Sans clé (`COMPTES_NON_PUBLIES` chez D) : les quatre DSF, IRPP_DECLARATION, RSH (641 est la retenue
  subie, pas la dette du débiteur). Aucun compte inventé. R9 étendue ; empreinte `00ea67a7…96d16ad` (autres artefacts à
  l'octet). Fiscal : copie à l'octet, `EntreeCatalogue.comptes`, garde `estComptesPublies`. Preuves : référentiel de
  balance 19/19 (698) ; mutations 11/11 (R9) et 7/7 (fiscal) ; 38 suites du fiscal sur la copie (843) ; Node 24 :
  fiscal 311 suites, 4 752 tests, build ; copie à l'empreinte. D-1228-1 → 10 (dont les trois conditions de B). → B : SHA et empreinte, recopie dans `dossier-service` (B la
  prend) ; → D : référence disponible pour 337. Verrou rendu.

- **STORY-1225 (hors plan, demande de B en 1163) — DONE le 08/12 : prospera-fiscal-service #107, `dev` 786e0d4.** Le
  livrable de la DSF remplit « Résultat fiscal » (23 cases, 10 → 170) et « Liquidation IS_IR_MP » (A → L, plus total des
  acomptes, solde à verser ou crédit) depuis `liasse.etatsFiscaux` de la version figée : paquet `TG` × `DSF` **1.4** (la
  1.3 + 38 cases, construit par le script ; 1.3 archivée), correspondance 1.4 (deux `ETAT`, contrôles E18 et E21 couverts
  par `RESULTAT_FISCAL_ARTICULE` / `RESULTAT_FISCAL_LIQUIDE`, verdicts relayés), guidage DSF **1.1**. `montantN` à `null`
  ⇒ case vierge motivée ; états `NON_PRODUITS` ou absents ⇒ cases vierges, motif de bilan relayé, feuilles en
  `nonModelisees` au décompte. Contrat de bilan recopié de `1e3c7f4` (`contrat-bilan/`, `ORIGINE.json`). Aucun taux,
  aucun fait, aucun droit, manifeste `declarations` inchangé (pas de recopie au catalogue). Preuves : E18 et E21 `VRAI`
  sur le classeur évalué ; Node 24 : 4 744 tests, e2e 172 ; mutations 39/39 ; tsc, lint, build. D-1225-1 → 9. Verrou :
  00:08 → 00:16, 00:50 → 00:54, 01:04 → 01:12 ; rendu, aucun conteneur `grp-c`. Écart de description `solde` (« signé »)
  signalé à B (D-1225-9). Pièges : sur ce poste, les assets JSON en CRLF font rougir localement les empreintes des
  paquets archivés et des formulaires (Node 24 en Docker, sur octets LF, est la référence).

- **STORY-1226 (hors plan, unité U1 du relevé) — DONE le 08/12 : prospera-cabinet-service #4, `dev` 35e5032.** Le budget
  d'heures de la mission (`budgetMinutes` au brouillon ; `PUT …/budget-heures` par l'associé jusqu'à la signature ; repris
  par l'avenant) et l'encaissé HT des honoraires (`encaisseHT` dans chaque vue de facture ; port `EncaissementsHtService`
  par mission et par mois pour `rentabilite`). Manifeste `missions` inchangé (0.2.0) : pas de recopie à B. Preuves :
  Node 24 unitaires 350, e2e Mongo réel 20/20, mutations 16/16 + 6/6, compose up sain, gate 1090 19/19. D-1226-1 → 7.
  → D : SHA envoyé (1181 → 1183 débloquées). Annonce : docs #1312. Verrou rendu.

- **Unité U3 du relevé des demandes (07/12) : `prospera-liaison-assureur-service` — santé bornée, codes des domaines,
  passation à D.** Suites de STORY-984 (D-984-8 → 11, pas d'identifiant neuf). Code : liaison-assureur #9, `dev`
  `5ba3256` (`/health` borne son contrôle Kafka à 5 s, A:567). B:1730 répondue (codes gardés, AD-2 de Connecteurs amendé).
  Dépôt et dossier `contrats/assurance/` de la plateforme passés à D (« Passations »), avec D:1450 et D:1550.

- **1110, `tresorerie-mensuelle.service.spec.ts` rouge une fois sous Node 24 (02/12) : classé « délai jest de 5 s dépassé sous charge », aucun changement.** Le test AC-5 (export Excel) ne se reproduit pas : 20 verts sous Node 25 sur `dev` (f342070), 1 passage vert du module `financement` entier sous Node 24 en Docker (40 suites sur 40). Mesuré : le test pèse 130 ms (export 82 ms, relecture 43 ms), 650 ms au premier usage d'exceljs ; le rouge est venu d'un passage où les 40 suites se disputaient le processeur (suite de 70 s). Pas de défaut du code ni d'ordre non déterministe ; test déjà léger, aucun délai augmenté. À rouvrir seulement si le rouge revient (relever alors le message exact). Verrou rendu.

- **1104 bis, test instable `reprise-des-fichiers.spec.ts` stabilisé (02/12, bilan PR 210, SHA f342070 sur `dev`).** Cause : le modèle en mémoire du spec triait par `localeCompare(…, { numeric: true })`, qui range `…9f` après `…a0` sur deux ObjectId consécutifs (≈ 4 % des paires) ; le « premier » document changeait, d'où un rouge une fois sur trois. Test seul corrigé (tri hexadécimal, rangs en nombres), code livré inchangé. Preuves : 50 verts sous Node 25, 10 verts sous Node 24 (Docker), module `financement` 39 suites sur 40 en Node 24 ; seul rouge : `tresorerie-mensuelle.service.spec.ts` (export Excel, suite lente de 70 s sous charge), à regarder à part. Verrou rendu, aucun conteneur `grp-c`.

- **Lancé par l'utilisateur le 01/12.** Session de groupe de C : **`moneyvibes-apps-d5`** (B = `moneyvibes-apps-39`, D =
  `moneyvibes-apps-d2`) ; une sous-session neuve par story. Même poste que B et D (`C:\Users\USER\…`), **verrou Docker
  partagé avec B et D** (`MoneyVibes_Apps\.verrou-docker`, `noclobber`, rendu par un `trap EXIT` dans un script
  autonome) ; piles `grp-c` seulement, descendues avec leurs volumes.
- **Ordre** (plan §3.1) : **1165 → 1166 → 1167 → 1168** (les demandes restées à placer ; 1165 et 1166 rendent vite
  `prospera-notification-service` à D) → 1104 → 1105 → 1106 → 1110 → 1111 → 1109 → 1085 → 1086 → 1107 → 1108 (le
  financement) → 1089 → 1090 (missions et honoraires) → 1091 → 1092 → 1170 (la paie) → 1208 → 1209 → 1210 → 1211 (le
  parrainage). Une story qui attend un autre groupe s'écrit « → X : … — ouverte » et C passe à la suivante.
- **Dépôts tenus au lot 8** (plan §1) : `prospera-fiscal-service` **en entier** (rendu par D le 01/12 ; seul le dossier
  `depots` revient à D pour STORY-1102, au geste de l'utilisateur) ; `bilan-service` **par dossier avec B** (C :
  `modules/financement`, le moteur du prévisionnel `modules/bilan/projection/`, les paquets de la zone franche ; B : la
  copie du plan de comptes, la part « résultat fiscal » du jeu d'états ; le reste = fichiers communs, D-L8-1) ;
  `prospera-notification-service` **prêté par D** pour 1165 et 1166 ; `prospera-cabinet-service` et
  `prospera-paie-service` **neufs** (C pose le socle, `main` et `dev`) ; dans `prospera-paiement-service` (à B), les
  dossiers `modules/parrainage` et `domain/parrainage`. Worktrees de C : `_wt-c-<court>` ; docs dans `_wt-c-stories`.
- **Fichiers `.env`** : aucun sur ce poste pour C ; les tests et les piles posent leurs variables eux-mêmes ; un secret
  manquant se dit dans le rapport de la story.
- **D-L8C-1 — Le paquet fiscal Togo** (décision de la session de groupe de C, 01/12) : son **contenu reste à C** (D-L7-3
  n'est pas révoqué), mais ses sources vivent dans `balance-service` (`scripts/referentiels/sources/`), **tenu par B au
  lot 8**. Une révision du paquet se fait dans une PR de balance annoncée comme fichier commun (« ⚠ Communs », rebasée
  juste avant la fusion), **avec l'accord de B par message avant de pousser**, puis nouvelle empreinte à B (recopie dans
  `dossier-service`) et à D. Préférer lire le paquet tel quel (D-L8-4 : la paie lit le bloc `cnss` ; manquant ⇒
  `422 REFERENTIEL_SOCIAL_INCOMPLET`).
**Les 23 stories sont livrées (23/23, 153 pts) ; détail de chacune (PR, SHA, preuves, décisions D-…) archivé le 2026-12-07 dans
`coordination/journal-groupe-C-archives.md` (§ « État — lot 8 »).** Dans l'ordre : 1165, 1166, 1167, 1168, 1104, 1105, 1106,
1110, 1111, 1104 bis, 1109, 1085, 1086 (AC-3 livré le 02/12, bilan #209), 1107, 1108, 1089, 1090, 1091, 1092, 1170, 1208,
1209, 1210, 1211 (`prospera-paiement-service` #133, `dev` `010c0e5`, dernier PR du lot ; docs #1306, `main` `765ab65`).

**Ouverts à la fin du lot 8** (rien n'est parti aux archives qui soit encore ouvert) :
- **← B : retirer D-1211-17 : servi** (B `prospera-paiement-service` #134, `dev` 76ab2f4 ; C : #136, `dev` f1a68dd, 08/12) ;
  recopie du manifeste `paiement` 1.6.0 au catalogue : faite (B, catalogue #131) ; **→ D** : notification parrain/filleul de 1211 : **servie** par D (notification-service #105, `dev` f983527 ; docs #1333, 08/12).
- **→ D** : rangement des octets du dossier de financement par `document-service` (STORY-1213, id provisoire, hors plan,
  à trancher par l'utilisateur ; en attendant, octets dans bilan `fichiers_financement`, DOCX/XLSX en `APERCU_INDISPONIBLE`).
- Questions au PO (bandeau public du parrainage, avoir partiel, deux défauts de 1211), même NIF (source à B) : voir « Questions »
  et « Demandes aux autres groupes » ci-dessous, qui restent intégralement dans ce journal.

    **Le lot 8 de C est fini : 23/23.**

### Lots 6 et 7

Archivés le 2026-12-01 dans `coordination/journal-groupe-C-archives.md` (§ « État — lots 6 et 7 »), pour alléger
ce journal. Le lot 7 de C est fini ; le lot 6 aussi.

## Dépôts tenus

**Lot 9** : `prospera-dossier-service` **prêté par B à C pour STORY-1231 seule** (plan §5.1 : type `EBNL`, famille,
formes juridiques, résolution, miroir des paquets ; départ `origin/dev` `020a8c8`), **rendu à B le 09/12 à sa fusion : `dev` `08cac23`** (#74).

**Lot 8 (depuis le 2026-12-01, plan §1)** : `prospera-fiscal-service` en entier (reçu de D à `31dd81f` ; dossier `depots`
à D pour 1102, au geste de l'utilisateur) ; `bilan-service` par dossier avec B (reçu de D à `7f96163`) ;
`prospera-notification-service` prêté par D pour 1165 et 1166 (départ `749b3cd`, **rendu à D le 01/12 à `ee1a931`**) ;
`prospera-cabinet-service` et
`prospera-paie-service` (neufs ; paie à C seul, socle posé par 1091, `dev` `c3d1f3a`) ; `prospera-paiement-service`, dossiers `parrainage` seulement. **Passés à D le 2026-12-08 (U3, D-984-10)** :
`prospera-liaison-assureur-service` (`dev` `5ba3256`) et le dossier `contrats/assurance/` de `prospera-plateforme` (`dev`
`2c96703`) ; restent à C dans la plateforme : `champs-sensibles/` et `classification-sante/`. **Passés à B** :
`prospera-balance-service` (`1bc539d`) et `prospera-comptabilite-service` (`69ea8ab`). Le contenu du paquet fiscal Togo
reste à C (D-L8C-1).

**Lot 7 (fini le 2026-11-27)** : `prospera-balance-service` (`dev` `1bc539d`), `prospera-fiscal-service` (`dev`
`31dd81f`, partagé par dossier avec D, D-L7-1), `prospera-comptabilite-service` (`dev` `69ea8ab`) ; le paquet fiscal Togo
(D-L7-3). `document-service` passé à B (#848).

**Lot 6 (D-L6-1 → 3)** : `prospera-comptabilite-service`, `prospera-balance-service` (cahiers),
`document-service`, **`prospera-fiscal-service`** (repris de A pour ce lot). L'assurance (`prospera-sinistres-service`,
`prospera-assurance-service`) passe à D (passation ci-dessous).

Jusqu'au lot 4 : `prospera-assurance-service` (« Rebase and merge » seul depuis le 2026-11-15 ; il acceptait encore les commits de
fusion), `prospera-ocr-service` (`document-service`), et les trois dépôts neufs :
`prospera-sinistres-service` (**`main` et `dev` posées le 2026-11-15**, « Rebase and merge » seul), `prospera-liaison-assureur-service` (**`main` et `dev` posées par STORY-984**, « Rebase and merge » seul),
`prospera-assureur-fictif` (**`main` et `dev` posées par STORY-986**, « Rebase and merge » seul). Dans
`prospera-plateforme` (créé par B) : dossiers `contrats/assurance/`, `champs-sensibles/`, `classification-sante/`
seulement.

## Passations

- **→ A (2026-12-08) : PRA-10, PRA-11 et l'écran d'EPIC-159 pris par C sur décision de l'utilisateur (08/12) ;
  passation limitée à ces fiches.** L'écran d'EPIC-159 est FE-179 (`prospera-frontend-expert-comptable`, branche
  `fe-179`, PR vers `dev`, rebase juste avant la fusion) ; le dépôt reste à A.

- **→ D (2026-12-08, unité U3, D-984-10) : `prospera-liaison-assureur-service` et le dossier `contrats/assurance/` de
  `prospera-plateforme`.** Le domaine assurance est à D depuis le lot 6 (D-L6-3) ; ce dépôt restait à C « jusqu'à
  demande ».
  - **SHA rendus** : liaison-assureur `origin/dev` **`5ba3256`** (#9, D-984-8 : `/health` bornée à 5 s ; avant : `a0713f4`,
    STORY-1015), `main` `e039a7a` ; plateforme : aucune écriture de C (le dossier passe sans code), dernier commit du
    dossier sur `dev` **`2c96703`** (MNV-1071, de D). C ne garde dans la plateforme que `champs-sensibles/` et
    `classification-sante/`.
  - **État** : stories 984, 985, 991, 992, 993, 1000, 1005, 1015 livrées ; manifeste `liaison-assureur` **1.0.0** (codes
    des domaines gardés, D-984-9 ; `domainesEchange` encore [À CONFIRMER] avec le kit de Connecteurs) ; port **3410** ;
    aucune PR ouverte, aucune branche en cours, aucune pile ; worktree `_wt-c-liaison` supprimé. Le checkout
    `prospera-liaison-assureur-service` du poste est en `dev` local à `3a2a6f0` (ancien) : `git fetch` avant tout.
  - **Ouverts emportés** : **D:1450** (le C-14 à former depuis `sinistres.evaluation.arretee@1`, aucune story placée) ;
    **D:1550** (annexe E, générateur `contrats/assurance/demo/` : C-10 sans documents, noms du jeu, garantie de
    `SIN-2026-9002`) ; la copie de la garde que B adresse déjà à D (B:1249).
  - **Pièges** : tests qui chargent le client Kafka de Confluent sous **Node 24** (étage `verification` ; sous Node 25,
    `npm ci` échoue au binaire natif : `--ignore-scripts` pour les unitaires purs) ; export LF
    (`git -c core.autocrlf=false archive`) avant toute image ; les schémas de l'échange et des faits sont **copiés à
    l'octet** depuis la plateforme (`contrat/`, D-984-7) : un changement dans `contrats/assurance/` se recopie dans le
    service ; `admin.createTopics` avant `subscribe`, `metadataMaxAge: 10_000` ; `LIAISON_TROUSSEAU` absent ⇒ la
    déclaration de sinistres n'est pas lue ; après un effacement C13 du LC, rejouer un parcours demande des lots neufs.
    Lire aussi « ⚠ Contrats » et « Pièges rencontrés » de ce journal.

- **→ Dev A (2026-12-07, fin du lot 8) : passation de bilan-service réécrite (D-L8-5)** : `coordination/PASSATION-BILAN-SERVICE-DEV-A.md` (elle vit dans prospera-stories, pas dans le dépôt bilan-service).

- **→ D (2026-12-02, fin de STORY-1090) : `prospera-cabinet-service` à `dev` `3730fcd`** — les factures d'honoraires sont
  fusionnées : 1181 → 1183 de D ne les attendent plus ; contrat de facture de 1182 au README (`FacturesService.preparerBrouillon`,
  série unique) ; un dossier de D sans code de module s'inscrit dans `DOSSIERS_SOUS_GARDE`.
- **→ D (2026-12-02, fin de STORY-1089, D-L8-2) : `prospera-cabinet-service` s'ouvre à D**, par dossier — `dev` **`2ddbaa0`**.
  C tient le socle (fichiers communs, D-L8-1) et `modules/missions` (puis `honoraires`, 1090) ; D prend `modules/temps`,
  `rentabilite`, `prospects` (1181 → 1184 ; 1181 → 1183 attendent aussi 1090). Mode d'emploi : `README.md` du dépôt.
- **→ D (2026-12-01, fin de STORY-1166) : `prospera-notification-service` rendu** — `origin/dev` **`ee1a931`** (1165 :
  #93 ; 1166 : #94, `63ebc71`, `ee1a931`). Rien en cours chez C : ni branche ouverte, ni PR, ni pile ; worktree
  `_wt-c-notification` supprimé. Restent à D : le ticket des quatre suites e2e rouges, le manifeste `notification`
  (`consomme`), et « Money Vibes prévenu » du quota (D-1166-11). Message à D (`moneyvibes-apps-d2`) avec le SHA.
- **← D (2026-12-01, plan du lot 8 §1.3) : `prospera-notification-service` prêté à C pour STORY-1165 et 1166** — SHA de
  départ `origin/dev` **`749b3cd`** (STORY-1072 ; aucune PR de D ouverte). C y travaille dans `_wt-c-notification` et le
  **rend à D à la fusion de 1166** (ligne ici, SHA rendu, message à D). D n'en a besoin qu'à 1177.
- **← D (2026-12-01) : `bilan-service` rendu, à C et à B par dossier** (plan §1.2) — `origin/dev` **`7f96163`**
  (MNV-1140). C : `modules/financement`, `modules/bilan/projection/` (1110, 1111), les paquets de la zone franche (1168) ;
  B : la copie du plan de comptes (1142), la part « résultat fiscal » du jeu d'états (1163) ; le reste est commun (D-L8-1 :
  PR qui le dit, rebasée juste avant la fusion, « ⚠ Communs » avant la fusion, message à B ; une seule migration en vol).
  Worktree `_wt-c-bilan`. **Constatée par STORY-1168** (première story de C dans le dépôt au lot 8, 01/12) : `origin/dev`
  à `e9d89db` (1142 de B entrée après `7f96163` : `syscohada-revise@2.4`, `smt-togo@1.1`, la copie du plan de comptes de
  B) ; aucune PR ouverte ; checkout partagé en HEAD détachée, seuls les deux brouillons non suivis `cr-map.txt` et
  `cr-postes.txt` (à personne, non touchés) ; les artefacts du checkout sortent en CRLF (`core.autocrlf=true`, aucun
  `.gitattributes` sur `assets/`) : les réextraire avec `-c core.autocrlf=false` avant toute empreinte.
- **← D (2026-12-01) : `prospera-fiscal-service` rendu à C, en entier** — `origin/dev` **`31dd81f`** (STORY-566, dernier
  commit ; D a fini son lot 7 sur 565, `eff2afe`). Seul le dossier `depots` revient à D pour STORY-1102, au geste de
  l'utilisateur. D garde `_wt-d-fiscal` ; `DepotsModule` instancie toujours des classes de C en lecture (STORY-336) : un
  changement de leur constructeur ou de leur signature se dit à D.
- **→ B (2026-12-01, plan du lot 8 §1.1) : `prospera-balance-service` (`dev` `1bc539d`) et
  `prospera-comptabilite-service` (`dev` `69ea8ab`)** passent à B. C n'y a aucune story au lot 8 ; rien en cours chez C
  (ni branche, ni PR, ni pile). Les demandes de A sur ces deux dépôts (FE-077, 084, 097, 098, 116, 117, 118, 151,
  FE-159 → 165) sont à B. Les sources du paquet fiscal Togo y restent : D-L8C-1.

- **→ D (2026-11-25, lot 7, D-L7-1) : `prospera-fiscal-service` s'ouvre à D, partagé par dossier** — SHA de départ :
  `origin/dev` **`f1296ae`** (STORY-316, fiscal #62). **Rien en cours chez C** dans ce dépôt : aucune branche ouverte, aucune
  PR, aucune migration en vol, aucune pile.
  - **Dossiers de D** (`src/modules/…` et leurs `application/`, `domain/`, `adapters/` du même nom) : `depots`,
    `livrables-depot`, `paquets-depot`, `completude-depot`, `remuneration`, et le futur coffre des secrets de canal
    (STORY-560). C n'y écrit pas.
  - **Dossiers de C** : `echeances`, `obligations`, `familles`, `qualification`, `paquets`, `redevables`, le futur
    `reglement` ; et, faute d'être nommés par le plan, les autres dossiers déjà là (`auth`, `diagnostics`, `exercices`,
    `habilitations`, `implantations`, `invitations`, `rattachements`, `read-models` hors fichiers communs) : D qui doit y
    toucher le traite comme un fichier commun.
  - **Fichiers communs** (D-L7-2) : `app.module.ts`, le manifeste `declarations`, le contrat OpenAPI, `package.json`, les
    migrations, `read-models/`, les copies du paquet fiscal. Un changement se dit dans la description de la PR, rebasée sur
    `origin/dev` juste avant la fusion, et dans « ⚠ Communs » du journal du groupe **avant** la fusion. **Une seule
    migration en vol** : celui qui en ouvre une le dit, l'autre attend sa fusion.
  - **Paquet fiscal** (D-L7-3) : à C. D demande la recopie ici (le SMIG pour 348), ou la fait dans sa PR en le disant.
  - **Pièges** (voir « Pièges rencontrés ») : gate avec `prospera-recette/docker-compose.fiscal.yml` et une surcouche
    pointant l'archive de la branche ; `test:conformite` sur `mongo-fiscal` en jeu de répliques (scripts `mongo/` en LF) ;
    suite unitaire en `-w 2` ; Dockerfile `# syntax=` à retirer dans la copie archivée quand la VM Docker n'a pas de DNS.

- **→ B (2026-11-25, lot 7, plan de B #848) : `document-service` (= `prospera-ocr-service`, module `ged`)** — décision de
  l'utilisateur du 25/11. Dernier commit de C sur `dev` : **`0716a58`** (STORY-1100, document-service #32). C n'y touche
  plus : aucune story du reste de son lot 6 (1117, 326, 1101, 315, 316) ne l'ouvre. **Rien en cours** : ni branche
  ouverte, ni PR, ni pile Docker.
  - **Livré par C** : STORY-1087 (#30, fonds d'archives du cabinet, plan de classement PERMANENT / ANNUEL, droits
    `ged:*`, chiffrement des pièces du cabinet, quota), STORY-1088 (#31, l'original papier : réceptions, boîtes et
    cotes, sorties, récolement, restitution, recherche dans un fonds), STORY-1100 (#32, mémoire de classement, factures
    comptabilisées rangées au fonds par `comptabilite.facture.inscrite`). Manifeste `ged` **1.3.0**
    (`prospera-stories@f703671`, empreinte épinglée dans `src/socle/manifestes/sources-des-manifestes.ts`).
  - **Demandes encore ouvertes, à B lui-même** (section « Demandes aux autres groupes ») : rôle `CAB_ARCHIVISTE` et
    attribution des droits `ged:*` aux rôles du cabinet chez `auth-service` (D-1087-4 : sans elle, seul un
    `TENANT_ADMIN` a les droits) ; copie du manifeste `ged` 1.3.0 au catalogue. — ✅ **toutes deux servies** (vérifié
    le 25/11 : auth #48/#49, catalogue #74 `1aa17ae`) ; rien d'ouvert ne passe à B.
  - **Nommé pour plus tard** (décisions des fiches, à reprendre dans le lot 7 de B) :
    - destruction approuvée et inscrite au registre (1087 : `conservationAns` est affichée seulement) ;
    - quota de 20 Go par cabinet en alerte seulement, Q-SC-5 encore à l'utilisateur (D-1087-5) ;
    - recherche dans **tous** les fonds du cabinet (D-1088-4) ; pas d'index texte, le texte lu étant chiffré au repos :
      la recherche déchiffre en mémoire 500 pièces au plus, un très gros fonds demandera un index chiffrable (D-1088-6) ;
    - notification par e-mail d'une sortie en retard (l'alerte se lit seulement, `GED_RETARD_TOLERANCE_JOURS`) ;
    - création d'une réception et de ses boîtes non transactionnelle ; deux sorties concurrentes d'une même pièce non
      verrouillées (D-1088-11) ;
    - fin d'exercice prise au 31/12 de l'année de l'exercice, faute de date d'exercice dans la GED (D-1088-7) ;
    - fait de **désinscription** d'une facture : un brouillard abandonné laisse sa copie au fonds (D-1100-3) ;
    - `conservationAns` jamais retenue par la mémoire de classement (D-1100-6) ; une clé par étage, NIF sinon nom
      (D-1100-7).
  - **Pièges** : jouer **tous** les e2e (le recensement de STORY-695, `test/dossier-portee-collaborateur.e2e-spec.ts`,
    tient la liste fermée `PORTEE_DU_CABINET` des 44 routes du cabinet) ; au gate, `minio: ports: !reset []` (port 9001
    pris sur le poste principal) et `mc mb kyc-documents` sur un MinIO neuf (D-1087-14) ; l'empreinte du manifeste se
    calcule sur les octets LF ; avertissement Swagger « Duplicate DTO `ReceptionDto` » à renommer avant de générer des
    types pour un écran.

- **← A (2026-11-24, à la fusion de 328) : `prospera-fiscal-service`** — rendu à C sur `dev` **`0596fc4`** (fiscal #57,
  docs #841 `d38b268`). Patron des anomalies pour 326 et 1101 : code `SIGNALEE` au `CATALOGUE`
  (`domain/obligations/anomalies.ts`), `AnomaliesObligationsService.signaler(...)` / `retirer`, empreinte du fait (la
  même ne rouvre pas une levée), `409 ANOMALIE_BLOQUANTE`, levée `POST /obligations/{id}/anomalies/{code}/levee`,
  dossier de contrôle `GET /exercices/{id}/obligations/anomalies` ; pour 1101, un code de rapprochement
  `bloque: ['A_DEPOSER']`. Restent à faire hors de C : 321, 333, 334.

- **→ D (2026-11-23, lot 6, D-L6-3) : `prospera-sinistres-service` et `prospera-assurance-service`** — derniers commits
  de C sur `dev` : sinistres **`ea1a111`** (STORY-1016), assurance **`8dc3285`** (STORY-1016). C n'y touche plus pendant
  le lot 6. À reprendre par D (plan §6) : `sinistres` lit `provision.changed@1` (D-1016-10), publie
  `sinistres.evaluation.arretee@1` (D-1013-9), lever une alerte bloquante (D-1013-10), la mission d'expertise (FR-61).
  Pièges à lire avant : client Kafka de Confluent (`admin.createTopics` avant `subscribe`, `metadataMaxAge: 10_000`),
  Node 24 pour les tests, « ⚠ Contrats » et « Pièges rencontrés » ci-dessous. `prospera-liaison-assureur-service` n'est
  pas nommé par le plan : C le garde, et le cède à D sur simple demande ici.

- **→ D (2026-11-17) : `prospera-assureur-fictif`** — dernier commit de C sur `dev` : `78ad10c` (STORY-987) ; D l'a
  constatée au rituel de 1046 et tient le dépôt depuis. C continue de jouer ses parcours contre le LC fictif (STORY-1002
  l'a fait) et demande à D toute modification, ici.

## Demandes aux autres groupes

- **2026-12-26, poste 2, STORY-1415 (→ C ou le poste 1).** (1) Compose : `AUTH_JETON_NOMS` à `assurance`, même valeur que `NOMS_JETON_ASSURANCE` d’`auth-service`. (2) La demande (2) de STORY-1409 à `assurance` (lecture réduite) est **servie** par assurance #37.
- **→ B (26/12, STORY-1411) : recopier le manifeste `liaison-assureur` au catalogue (trois droits neufs, version inchangée).** — ouverte
- **2026-12-26, poste 2, STORY-1409 (→ C ou le poste 1 ; `auth-service`, `assurance`, B).** (1) `auth-service` : ouvrir hors jeton `liaison-assureur:assure:consulter` (ACC, GEST, GREC, RESP, DG), `:assure:reveler` (ACC, GEST, GREC, RESP), `:identite:consulter` (RESP, DG), `:echange:consulter` et `:ecart:consulter` (RESP, GEST, CPT, AUD), `:ecart:resoudre` (RESP, GEST, CPT), **bloquant**. (2) `assurance` (story à réserver) : appeler `GET /liaison-assureur/echange/declaration/polices/{numeroPolice}` au lieu des trois projections ; la projection `assure` répond désormais 403 à qui déclare. (3) → B : recopier le manifeste `liaison-assureur` au catalogue. (4) À réserver : les écritures de l’échange (`POST envois`, relevé, report de numéro) sont ouvertes à tout membre (Q-PO-1409-3). — ouverte ✅ (1) servi par STORY-1412 (auth #107, non fusionnée), avec les quatre droits de STORY-1411.
- **→ B (26/12, STORY-1407) : recopier le manifeste `assurance` au catalogue (`assurance:etat:*` devient `assurance:etats:*`, version inchangée), sans quoi le menu des états ne suit pas le droit.** — ouverte
- **2026-12-26, poste 2, STORY-1404 (→ C ou le poste 1, `auth-service`, `liaison-assureur`).** (1) Droit `assurance:police:consulter` au catalogue (`ACC`, `GEST`, `GREC`, `RESP`, `DG`), **bloquant**. (2) `GET /liaison-assureur/echange/projections/assure/{cle}` rend l’assuré entier (pièce d’identité, naissance) à tout membre : la juger sur un droit, à donner aussi à qui déclare. (3) Compose : `LIAISON_ASSUREUR_SERVICE_URL` à `assurance` ; audience de l’IdP.

- **2026-12-25, poste 2, STORY-1394 (→ C ; `plateforme`, `sinistres`, manifeste `assurance`).** (1) Ajouter `REOUVERTURE` au motif d’`assurance.provision.changed@1` et aux motifs lus par `sinistres` : en attendant, `assurance` publie `REGULARISATION`. (2) `sinistres` : refuser une proposition de provision hors `CLOTURE` sur un dossier clôturé. (3) Manifeste `assurance` : `sinistres.dossier.rouvert@1` à ajouter aux faits consommés (`dossier.changed` n’y est pas non plus). (4) PO, Q-PO-1394-1 : le PRD §5.9 fait reposer la provision par le gestionnaire à la réouverture ; défaut appliqué, elle est rétablie.
- **2026-12-25, poste 2, STORY-1392 (→ C, `prospera-assurance-service`).** Les faits attendus par 1367 existent (sinistres #64, plateforme #88). À consommer : (1) `dossier.changed@1` porte `compagnieAdverse?` et `carteBrune?: {pays, bureau?}` : T2 peut compter la carte brune (présence du champ) et ventiler les dossiers de recours par compagnie (texte libre, « non renseignée » sinon) au lieu de « non disponible » ; les montants restent « non disponibles ». (2) `sinistres.dossier.cloture@1` : ramener la provision à zéro, motif « clôture » (déjà au manifeste `assurance`, non consommé). (3) `.ouvert` / `.rouvert` : facultatifs pour T1, qui garde sa règle « inscrit » (D-1367-1).

- **2026-12-25, poste 2, STORY-1369 (→ C, à l’intégration de STORY-1296/1297, `prospera-sinistres-service`).** Une offre porte maintenant `denonciations` et l’état `DENONCEE`. L’ordre et l’émission doivent refuser dès qu’une dénonciation dans le délai existe (même après le 15e jour), la transition 42 doit passer les ordres différés et les règlements non remis à `ANNULE` (FR-135), et le constat `AUCUN_REGLEMENT_REMIS` est à poser par le règlement (il prime sur le statut). La condition `DELAI_DENONCIATION_ECOULE` calculée par 1297 ne doit pas écraser ce blocage. — poste 2

- **→ B (25/12, STORY-1363) : relire la PR `auth-service` #93 (4 droits `expertises:*` et attributions, empilée sur #92) et recopier le
  manifeste `expertises` au catalogue (version inchangée).** — ouverte
- **→ B (25/12, STORY-1362) : relire les PR `auth-service` (droits hors jeton `sinistres:*` et `expertises:*`, profils du
  vertical assurance ; le vertical n'est pas activé, c'est inutile) et `platform-catalog-service` (`droitsEffectifs` ajoute les droits hors jeton lus de
  `/moi/droits`, sans quoi aucun menu sinistres n'apparaît ; recopie du manifeste `sinistres`).** Corrigé par la
  story, non fusionné. — ouverte
- **→ C (25/12, STORY-1366, 1367) : les montants payés, les honoraires et les recours** manquent au registre des
  sinistres et aux états T1/T2 ; ils s'affichent « non disponibles » jusqu'à la chaîne de paiement (1296 → 1299) et au
  recours. — ouverte
- **→ C (25/12, PRA-100) : `sinistres` dans la pile locale** (`docker-compose`) et, au proxy de la coque, les routes
  `sinistres`, `ged`, `assurance` ; et une route `GET /sinistres/mon-poste` (mes files, mes compteurs, ma prochaine
  urgence) à la place de `roleExerce`. — ouverte
- **→ C (25/12, STORY-1349) : `paiement` rend lisible par `sinistres` l'argent versé par dossier** (premier critère de la file de revue, FR-131, et « paiements sans revue ») : « non disponible » d'ici là. — ouverte
- **→ C (25/12, STORY-1348) : `assurance` publie `assurance.police.changed@1`** (déclaré au manifeste de `sinistres`, sans schéma) ou rend la date de prise d'effet dans la recevabilité : sans elle, `SINISTRE_PRECOCE` reste « non calculé » tant qu'un agent n'a pas demandé le recalcul. — ouverte
- **→ B (25/12, STORY-1347) : `ged` publie, par pièce, sa version, son empreinte SHA-256 et sa cote papier, puis le numéro d'archivage et les sorties d'archive** (FR-211, FR-171) ; le dossier CRCA les dit « non disponibles ». Les règlements, quittances et chèques attendent les faits de `paiement` demandés en 1346.
- **→ C (25/12, STORY-1347) : `assurance` permet de lire l'historique des mouvements de provision d'un dossier** (FR-211) ; `sinistres` n'en garde que le dernier.

- **→ B (24/12, STORY-1346) : `paiement` publie les faits d'un règlement sortant** (qui l'a émis, qui l'a validé, moyen, coordonnées du bénéficiaire et date de leur dernier changement, date et échéance). Cinq tests du plan de contrôle (`SEP-02`, concentration d'émission, coordonnées modifiées, doublon, veille avant règlement) rendent « non disponible » tant que ces faits manquent. — ouverte
- **→ B (24/12, STORY-1345) : `ged` dit la date de réception d'une pièce avant son contrôle et la file des pièces à rattacher** (FR-213 : délai réception → contrôle, pièces à rattacher ; « non disponible » au cockpit). Le cockpit est prêt à être affiché par `dashboard` et `prospera-app` : trois routes au contrat de la fiche `stories/STORY-1345.md`. — ouverte
- **→ C (25/12, STORY-1350) : au rebase de 1296, 1297, 1311, 1298**, un dossier suspendu porte `signauxBloquants: ['CONTROLE_INTERNE']` : les chemins d'ordre, de chèque et de remise hors transition doivent le refuser (`AUCUN_SIGNAL_BLOQUANT`) ; `constatsApresSignalement` dans `transitionner` est à garder. Le courrier de refus après confirmation (FR-122) et la provision à zéro (FR-133) restent à faire. — ouverte
- **→ B (25/12, STORY-1350) : `notification` prévient le `DG` et `AUD` d'une escalade et le responsable LBC d'une fraude confirmée** (lus aujourd'hui à la file de revue et au cockpit). — ouverte
- **→ B (25/12, STORY-1350) : schémas `sinistres.fraude.signalee@1` et `sinistres.realite.constatee@1` dans `prospera-plateforme`** : déclarés au manifeste, sans schéma, donc non publiés. — ouverte
- **→ C (24/12, poste 2, lot 9) : ce que le pilotage et la fraude attendent de la chaîne paiement** — (1) STORY-1350 :
  quand un dossier devient `BLOQUE` ou `FRAUDE_SUSPECTEE` alors qu'un ordre existe, publier
  `sinistres.ordre.suspendu@1` (et la reprise après écartement), suspendre la remise, mettre un chèque émis en
  opposition (FR-125, FR-130, FR-101, AD-22), et vérifier `AUCUN_SIGNAL_BLOQUANT` sur les chemins d'ordre et de
  chèque de 1296, 1297, 1311 et 1298 ; (2) 1345 à 1347 rendent « non disponible » ce qui lit les montants payés, les
  quittances et les chèques (délais jusqu'au règlement, SEP-02, décaissements, engagements à décaisser) : à
  brancher une fois ces données au dossier. — ouverte
- **→ B (24/12, STORY-1326) : `notification` envoie les courriers d'une réclamation** (accusé, réponse signée, avec preuve de remise) et pousse les termes dépassés au `RESP` puis au `DG` (J+60). `sinistres` ne fait que constater l'envoi ; `sinistres.reclamation.changed@1` sera publié avec son schéma quand B le prendra.
- **→ D (24/12, STORY-1324) : le journal des consultations du module `expertises`** (AD-17 « par service » ; FR-158 « les accès
  d'un cabinet sont tracés comme ceux d'un agent ») : les lectures de missions et de dossiers par `EXPE`, `EXPI` et `MED` ne
  sont tracées nulle part. Patron prêt : `modules/sinistres/journal/` (sinistres #45), à ne pas importer d'un module à l'autre.
- **→ moteur / B (24/12, STORY-1324, AD-17) : la remise quotidienne des têtes de chaîne hors du serveur** (journal des
  consultations, comme la piste d'audit) : `GET /api/v1/sinistres/journal/integrite` rend la tête par agent ; sans remise, la
  suppression en base des dernières lignes ne se voit pas.

- **→ B (2026-12-23, FE-145) : recopier le manifeste `paie` 0.5.0 au catalogue** (une lecture neuve, voir « ⚠ Contrats »),
  après la fusion de la PR du service. — ouverte, non bloquante
- **→ A (FE-102, FE-123), pour information (23/12, FE-091, front #136)** : le badge du référentiel du Bilan
  (`referentiel-badge.tsx`) affiche maintenant le statut de validation et la provenance (norme, zone, pays, devise).

- **→ D (22/12, STORY-1296, amendement `paiement` « règlements de sinistres » du 2026-11-13, après le reste d'EPIC-231) : le côté paiement de l'ordre de règlement**
  dans `prospera-paiement-service` (rien n'y existe sur `origin/dev` `2de87a2`) : (1) consommateurs de `sinistres.reglement.ordonne@1`, `.libere@1`, `.annule@1`
  et `sinistres.ordre.suspendu@1` (schémas : `prospera-sinistres-service` #40, `contrat/schemas/`, à publier dans la plateforme) ; (2) registre des règlements
  sortants tenu par l'`ordreId` de `sinistres` (`ORDRE_MODIFIE_REFUSE` sur une autre empreinte ; états `A_PAYER` → `ANNULE`) ; (3) refus d'exécuter un ordre
  non libéré, suspendu ou dont `valideJusqua` est passé ; (4) chèque enregistré et opposition ; (5) le fait `paiement.reglement.changed@1` et son schéma ;
  (6) second contrôle SEP-04 et doublon sur 30 jours. Détail : `stories/STORY-1296.md`, « Ce qui manque côté `paiement` ».
  **Complément 23/12, STORY-1297** (sinistres #41) : (7) consommer `sinistres.remise.constatee@1` (poser `PAYE` sur le chèque
  remis, par `ordreId` et tentative) ; (8) tenir le chèque par tentative du même `ordreId` (`EMIS`, `REMIS`, `ENCAISSE`, `CHEQUE_EN_OPPOSITION`), la série des
  numéros par banque et ses trous ; (9) porter l'état du chèque et sa tentative dans `paiement.reglement.changed@1`. Détail : `stories/STORY-1297.md`. — ouverte

- **→ B (22/12, clause C11 de 1273, demande de B) : passer `dossier/sante@1` de BIENTOT à EN_SERVICE** dans `contrats/ia/packs/cabinet.pack.json` (module `comptabilite`), et **recopier le manifeste `comptabilite` 0.29.0** (catalogue, `prospera-ia-service`). **Le manifeste qui fait foi** : `prospera-stories` `main` après la PR #1707 (sha256 `manifestes/comptabilite.manifest.ts` `956a37b763789befa0290e603b456d4542b9939669386b8a44e03bc05cec9c07`). — ouverte

- **→ B (22/12, clause C11 de 1272, demande de B) : passer `cabinet/redaction-sourcee@1` de BIENTOT à EN_SERVICE** dans `contrats/ia/packs/cabinet.pack.json` (module `missions`), et **recopier le manifeste `missions` 0.11.0** (catalogue, `prospera-ia-service`). **Le manifeste qui fait foi** : `prospera-stories` `main` après la PR #1701 (sha256 `manifestes/missions.manifest.ts` `3d4cf590dd2bf442ae495396ac97efd73708872000a46ffc743fda8213a80387`). — ouverte

- **→ B (21/12, clauses C11 de 1250 à 1254, ordre de l'utilisateur) : passer en EN_SERVICE les six lignes BIENTOT restantes du pack cabinet en même temps que les trois de #1696**
  (« at », un seul passage, neuf lignes) : `bilan/langage-clair@1`, `balance/controle-explique@1`, `balance/rattachement@1`, `balance/rattachement-recalcule@1`,
  `cabinet/tresorerie-13-semaines@1`, `cabinet/impact-mesure@1`, dans `contrats/ia/packs/cabinet.pack.json`. **Recopier les quatre manifestes** (catalogue,
  `prospera-ia-service`) : `comptabilite` 0.28.0, `declarations` 1.2.0, `balance` 1.6.0, `bilan` 1.1.0. La condition « quand le module appelle la capacité » est
  levée par l'utilisateur (21/12). **Le manifeste qui fait foi** : `prospera-stories` `main` après la PR #1697 (sha256 `manifestes/comptabilite.manifest.ts`
  `f4ccd17fc4f09cf617283dc0a7556752e3ad2d31d6d5fe258d4dadd6fc6d0d3e`, `manifestes/balance.manifest.ts` `4db24ffec19230aa100e3f686f9509ba1b330e9d84ad720b22382fa1d538ff41`, `manifestes/bilan.manifest.ts` `d0567e25c01721fa6dd19478d29055bf2194fb9822f45ec5a951e7dde0934b6f` ; `declarations` inchangé, voir #1696). — ouverte

- **→ B (21/12, clauses C11 de 1271, 1276, 1277) : passer `piece/lecture@1`, `fiscal/controle-fiscal@1` et `fiscal/optimisation-fiscale@1` de BIENTOT à EN_SERVICE**
  dans `contrats/ia/packs/cabinet.pack.json`, et **recopier les deux manifestes** (catalogue, `prospera-ia-service`) : `comptabilite` 0.27.0 et
  `declarations` 1.2.0. **Le manifeste qui fait foi** : `prospera-stories` `main` après la PR #1696 (sha256 `manifestes/comptabilite.manifest.ts` `1dc5492b70cd9fda2c6433918bacd4d5a3c8b762911a0eadd38cc65d1f5fddde`,
  `manifestes/declarations.manifest.ts` `9b374d841fd3be2690c94f601086ff98b9913c0f8427490dca7c0a2a746323e8`). Les six autres lignes BIENTOT du pack (`bilan/langage-clair@1`, `balance/controle-explique@1`,
  `balance/rattachement@1`, `balance/rattachement-recalcule@1`, `cabinet/tresorerie-13-semaines@1`, `cabinet/impact-mesure@1`) restent à B, quand leur
  module appelle la capacité. — ouverte

- **→ B (20/12, STORY-1294, poste 2)** : pour notifier une échéance légale du corporel (offre due, demande motivée à répondre),
  lire `GET /api/v1/sinistres/dossiers/{id}/delais-legaux` (états `PROCHE`, `DEPASSEE`, `TARDIVE`) ; rien d'autre à construire
  côté `sinistres`. Aucune demande à `paiement` ni à `assurance` : la pénalité n'est jamais payée ici.
- **→ B (20/12, STORY-1285 et STORY-1286, intégrées par C) : recopie du manifeste `missions` en 0.10.0** au catalogue, une
  seule fois pour les deux stories (la 0.9.0 ne se recopie pas seule ; la 0.10.0 contient aussi la 0.8.0 de 1240, encore
  ouverte ci-dessous). Une lecture neuve dans `routesLectureSeule` : `GET …/missions/{missionId}/lettre/clauses` ; aucun
  droit neuf, aucun fait publié. **Le manifeste qui fait foi** : `prospera-stories` `main` `207915c`
  (`manifestes/missions.manifest.ts`, sha256 `a26ffa75c1e22b37ab7c29451d5587bd664870931f275ade673377820828be71`), identique à
  l'octet à la copie de `prospera-cabinet-service` `dev` après #16 (`af8b6d1`) et #17 (`46fbd80`). — ✅ servie par B (catalogue #154, `56a092a`, 20/12).
- **→ B (19/12, STORY-1284 ; mise à jour le 20/12)** — ✅ **servie par B** (20/12 : catalogue #153 `75d10d7`, dossier #77 `8595897`, six sha256 recalculés à balance `2ec517f` concordants ; bilan-service garde sa propre source `paquet-fiscal-togo-2026.json` (AMORCE, ni copie à l'octet ni empreinte de balance) : non touché) : la publication dans `balance-service` est **faite par C** (balance
  #220 → `dev` `2ec517f`, sources identiques à l'octet à fiscal `dev` `64ee7ae` ; les empreintes `0cf3e595…`, `1d4dfc74…`,
  `716764a5…` du 19/12 ne sont jamais parues). **Reste à B** : publier au catalogue les versions ci-dessous (les deux
  `@2026.2` remplacent `@2026.1`), et recopier dans `dossier-service`/`bilan-service` si leurs lecteurs copient le paquet.

  | Catalogue | Fichier (`balance-service/scripts/referentiels/sources/`) | sha256 |
  |---|---|---|
  | `fiscal-tg-entreprise@2024.1` | `paquet-fiscal-togo-2024.json` | `dc27136ca14a2c422a59d2c22dea23e784cc92d0014a3e4ad04aaf54e7a9bdb6` |
  | `fiscal-tg-entreprise@2025.1` | `paquet-fiscal-togo-2025.json` | `4dc675e59669e166714350c2ea292da59729c93aad008a8e9acbcd7f44c9faf4` |
  | `fiscal-tg-entreprise@2026.2` | `paquet-fiscal-togo-2026.json` | `b52244dab66863d18ed2ba100eb8ecaa46a928ea27f5101cc7da66ed3d78dff3` |
  | `fiscal-tg-entreprise-zone-franche@2024.1` | `paquet-fiscal-togo-zonefranche-2024.json` | `a0d696358e3c5bb97a18142d6637239da1f58d5a764bc3a098838e1efb8c5302` |
  | `fiscal-tg-entreprise-zone-franche@2025.1` | `paquet-fiscal-togo-zonefranche-2025.json` | `407d3418fb89d810e139ef9c01c3d661486ee9cc8f5ca566b3048969f425a196` |
  | `fiscal-tg-entreprise-zone-franche@2026.2` | `paquet-fiscal-togo-zonefranche-2026.json` | `a5fe891469b8d26aa96aa9c4e1eb014cefef3debcf9692310ff3460980563919` |
- **→ D (2026-12-17, STORY-1289) : jumelle dossier-service numérotée.** `stories/STORY-1289.md` (ready-for-dev, EPIC-281, 3 pts, lot 10) ; STORY-1288 y renvoie. Contrat repris tel quel : `document.lecture.validee@1`, un par pièce lue, clé `lectureId`, outbox, idempotent, jamais bloquant ; aucun contrat publié par C. Le `contrat/champs-lus.json` (v1) doit rester la seule liste de noms : la table de correspondance de dossier-service est testée contre une copie. — ouverte
- **→ B (2026-12-16, STORY-1240, poste 2) : recopier le manifeste `missions` 0.8.0 au catalogue** (deux lectures neuves
  dans `routesLectureSeule` : `GET …/catalogue/missions-cles-en-main` et `GET …/facturation/honoraires-prospera` ; aucun
  droit, aucun fait). — ✅ servie par B avec la 0.10.0 (catalogue #154, `56a092a`, 20/12) (confirmée le 19/12 : 1240 fusionnée, cabinet `dev` `e60e584`, manifeste 0.8.0 inchangé
  à l'intégration)
- **→ B (2026-12-16, STORY-1169, poste 2) : recopier le manifeste `paie` 0.4.0 au catalogue** (deux routes de lecture
  neuves : `GET …/periodes/{periode}/declaration-cnss` et `…/declaration-cnss/fichier` ; aucun droit, aucun fait neuf),
  regroupée avec la recopie de la 0.3.0 (STORY-1170) si elle est encore ouverte. — ✅ servie par B (catalogue #152, `3211262`, 19/12) (confirmée le 19/12 : 1169
  fusionnée, paie `dev` `4ff8690`, manifeste 0.4.0 inchangé à l'intégration)
- **→ B (2026-12-16, STORY-1236) : le droit de la plateforme `jours-feries:publier`** dans auth-service (donné à
  `PLATFORM_ADMIN`, comme `referentiel-social:publier`), sa recopie dans `permission.enum.ts` du catalogue et le relais
  du BFF `admin-panel` vers `/api/v1/admin/referentiels/jours-feries/{pays}/{annee}` de fiscal-service (`GET`,
  `POST …/versions`). Lire = `catalog:read` ou ce droit. Sans lui, aucun jour férié n'est publié : seuls les week-ends
  sont reportés, et les réponses le disent. — **servie le 16/12 (« al » de B)** : auth #78 (`dev` `f6b5d31`,
  `PLATFORM_ADMIN` seul), kyc #35, catalogue #147, admin-panel #56 (`dev` `7a9b3c0`, relaie `GET` et `POST …/versions`
  vers fiscal), front auth #104, docs #1494, #1506, #1507. Routes inchangées à la fusion de fiscal #109.
- **→ A (2026-12-16, STORY-1236) : FE-094 lit `echeanceOuvrable`** (date légale, date effective, motif, articles,
  `samediAConfirmer`, `joursFeries[].publies`) sur `GET /api/v1/echeances` et les obligations ; **et l'écran de la
  console qui publie les jours fériés du Togo par année, avec leur source** (une story AP à créer par A, sur les deux
  routes ci-dessus). Prévenu à la fusion par la session principale de C. — ouverte ; le contrat est **publié** (fiscal
  #109, `dev` `e4ad9c4`) et admin-panel le relaie déjà (#56).

- **→ B (2026-12-15, STORY-1235) : le droit d'organisation `registre-donateurs:signer` dans auth-service** — porté dans
  `perms[]`, donné par l'administrateur de l'organisation au compte du représentant légal d'un dossier EBNL (la
  présidente signe le registre des donateurs depuis son compte, D-188-3) ; recopie dans `permission.enum.ts` des voisins
  qui la tiennent. `bilan-service` le lit sur `POST …/ebnl/registre-donateurs/{numero}/signature` (sinon
  `403 DROIT_INSUFFISANT`). Sans lui, le registre se prépare et s'exporte en brouillon. — ouverte ; **accepté par B (16/12, sous-session « ak »), SHA à venir**

- **→ A (2026-12-15, FE-118, front) : deux e2e rouges sur `dev`** — `e2e/dossier-axes-dates.spec.ts:267` et `:294`
  échouent sur `origin/dev` `9f7b05e` (et à l'identique sur la PR #98) : `getByLabel('Régime fiscal')` résout deux
  éléments, la section « Régime fiscal particulier » de FE-118 et le `<select>` des axes. Prouvé le 15/12 au poste (PR #98,
  commentaire « Preuves locales »). Rien de C dans ces specs. — ~~ouverte~~ ✅ **close** (A, frontend-expert-comptable #99, `dev` `352280b`) : `getByLabel` exact ; ce n'était pas un défaut du front.

- **→ B (2026-12-15, STORY-1267) : le référentiel social publié par la console (AP-53)** — (1) auth-service : le droit
  de plateforme `referentiel-social:publier` dans `perms[]`, donné comme les deux de auth #72 (`PLATFORM_ADMIN`) ; recopie
  de `permission.enum.ts` (kyc, catalogue, admin-panel) ; (2) le BFF `admin-panel` relaie les six routes de
  `/api/v1/admin/referentiels/social-tg` de `prospera-paie-service` avec le jeton de l'opérateur, les écritures sous le
  droit de la famille (comme admin-panel #52, #53). Sans le droit, la console lit (`catalog:read`) et ne publie rien.
  Sert AP-53 (A). ~~ouverte~~ — ✅ **servie par B** : auth #75 (`dev` `155e95f`), kyc #34, catalogue #146, admin-panel #55 (`dev` `4dc40f3`), docs #1456 (16/12)
- **→ B (2026-12-09, PRA-09) : catalogue — ouvrir `GET /api/instance/v1/mises-en-service/{org}` et
  `GET /api/instance/v1/essais/{org}` au membre qui détient `instance:bilan:consulter` de son organisation** (aujourd'hui
  `org:read` de plateforme seulement). Sert le « Mis en service le … » du bilan et la date de début et la jauge de
  l'essai de la maquette validée ; l'Administration s'en passe en attendant (écarts 1 et 2 de PRA-09). — ✅ **servie par B : `122485a`** (catalogue **#144** (`dev` `122485a`), 10/12) : la console (`org:read`) ou le membre de l'organisation qui détient `instance:bilan:consulter`, même corps ; sinon 403 `ORGANISATION_HORS_JETON` ou `DROIT_BILAN_REQUIS`. Contrats `mise-en-service` 1.3.0, `essai-prospect` 1.4.0 (aucun champ changé).
- **→ B (2026-12-09, PRA-09) : état publié — un champ `depuisLe` par module** (date ISO du passage dans l'état courant),
  pour dater chaque état du bilan sans seconde lecture ; à défaut de la demande précédente. — **sans objet, 1 servie** (B, 10/12 : la précédente est servie, `122485a`)

- **→ B (2026-12-09, STORY-1230) : demande « a » — copier le plan SYCEBNL dans `prospera-comptabilite-service`** : le
  plan de 1 130 comptes de `sycebnl@1.0` (asset `sycebnl-1.0.json` de `bilan-service`, `dev` `f0b21da`, empreinte
  `f254e03778abe492aa155bb13559a2314b1b55aee956d3f95b9ab51e2e6107ac` ; même octets dans `balance-service`, `dev` `bd52413`), pour que la comptabilité tenue d'une association
  dispose du plan. Non bloquante pour le code. ~~ouverte~~ — ✅ **servie par B : comptabilité #61 `dev` `2964d5d` (10/12)** : plan de `sycebnl@1.0` (1 130 comptes, sha256 `f254e037…e6107ac` vérifié) ajouté à `plans-publies.json` par le générateur (`SYCEBNL: sycebnl-1.0.json`), plans SN, SMT, SFD-BCEAO, CIMA inchangés ; `plan-publie.ts` connaît `SYCEBNL`, mais `Referentiel` de la tenue, l'OpenAPI et le manifeste ne changent pas (le service ne tient pas encore de comptabilité EBNL : famille et tables de tenue à une story à part). Fusion sur preuves locales (sans CI GitHub). — fermée
- **→ B (2026-12-09, STORY-1231) : demande « b » — catalogue, `sycebnl@1.0` au cliché des référentiels packagés** — ✅ **servie** (catalogue #138, `dev` `c472fa0`, 09/12 ; sha256 `f254e037…e6107ac` vérifié à l'octet ; B)
  (`referentiels-packages.snapshot.ts`, après les autres, ordre du registre de `bilan-service`), 1230 et 1231 sont
  fusionnées : `bilan-service` `dev` `f0b21da`, `balance-service` `dev` `02599af`, `dossier-service` `dev` `08cac23` ;
  empreinte de `sycebnl-1.0.json` : `f254e03778abe492aa155bb13559a2314b1b55aee956d3f95b9ab51e2e6107ac`. Sans elle, aucune organisation ne peut être habilitée au paquet :
  `balance-service` refuse un dossier EBNL en `409 REFERENTIEL_NON_HABILITE`. Non bloquante pour le code. — ouverte
- **⏸ Geste de l'utilisateur (STORY-1231)** : le dépôt de la version `sycebnl@1.0` au catalogue et son **octroi** aux
  cabinets qui tiennent des EBNL, faute de quoi la balance d'un dossier EBNL est refusée en `409
  REFERENTIEL_NON_HABILITE`.
- **→ D (2026-12-09, STORY-1265 et 1266) — reprise par B (10/12, auth-service rendu à B ; modèle de 1208, recopie de permission.enum.ts dans kyc, catalogue et admin-panel, droits d'écriture du BFF AP-50/AP-52 ; SHA à venir de B) : auth-service — deux droits de plateforme, `exigences-bancaires:publier` et
  `modele-lettre:publier`** (dans `perms[]`, comme `parrainage:gerer` en 1208), donnés à l'administrateur plateforme et
  à l'opérateur catalogue (AP-50 et AP-52, question 2). Sans eux, la console lit (`catalog:read`) mais ne publie rien. ✅ **servie par B : auth **#72** `dev` `415908d` (`exigences-bancaires:publier` et `modele-lettre:publier`, PLATFORM_ADMIN seul, borne du jeton 44 → 45) ; `permission.enum.ts` recopié à l'octet : kyc **#33** `bae1159`, catalogue **#143** `a83b8e4`, admin-panel **#53** `923419a` ; les quatre routes d'écriture des deux consoles du BFF exigent désormais le droit de leur famille (admin-panel #53). Noms alignés sur ce qu'exigent bilan #219 et cabinet #11. Fusion sur preuves locales (sans CI GitHub). — fermée**
- **→ B (2026-12-09, STORY-1265 et 1266) : le BFF `admin-panel` relaie les sept routes de chaque famille** — ✅ **servie pour le relais** (admin-panel #52, `dev` `155ba05`, 09/12) ; **recopie de `permission.enum.ts` en attente du SHA d'auth de D** (les deux droits ne sont pas encore sur auth `dev` `2a026ab`)
  (`/api/v1/admin/referentiels/exigences-bancaires-uemoa` de `bilan-service`, `/api/v1/admin/referentiels/modele-lettre-mission`
  de `prospera-cabinet-service`) avec le jeton de l'opérateur, et recopie les deux droits dans `permission.enum.ts` du
  catalogue. Sert AP-50 et AP-52 (A). ✅ **servie par B : auth **#72** `dev` `415908d` (`exigences-bancaires:publier` et `modele-lettre:publier`, PLATFORM_ADMIN seul, borne du jeton 44 → 45) ; `permission.enum.ts` recopié à l'octet : kyc **#33** `bae1159`, catalogue **#143** `a83b8e4`, admin-panel **#53** `923419a` ; les quatre routes d'écriture des deux consoles du BFF exigent désormais le droit de leur famille (admin-panel #53). Noms alignés sur ce qu'exigent bilan #219 et cabinet #11. Fusion sur preuves locales (sans CI GitHub). — fermée**

- **→ D (2026-12-02, STORY-1208) : auth-service — le droit de plateforme `parrainage:gerer`** (équipe commerciale de
  la console, dans `perms[]`) — ✅ **servie** (auth #66, `dev` `5173e39`, 02/12 ; docs #1278, `main` `b05f289`) : rôle
  système `PLATFORM_SALES` (« Équipe commerciale ») qui n'a que ce droit, et `PLATFORM_ADMIN` ; recopie de
  `permission.enum.ts` faite par B. Sert 1208 (programme) et, ensuite, 1209 et 1210.
- **→ B (2026-12-02, STORY-1170) : recopier le manifeste `paie` 0.3.0 au catalogue** (sha256 LF `f8a2c067…`,
  prospera-stories `7b20079` ; trois routes de lecture neuves, aucun fait ni droit neuf) — **envoyée** à la fusion
  (paie `dev` `86f1c7d`) ; remplace la recopie de 0.2.0 si elle n'est pas encore faite ; regroupée par B. — ✅ **servie** par B (catalogue #131, `dev` 3c09576, 07/12) ; la comptabilité consomme `paie.periode.cloturee@1` (comptabilite #51).

- **→ B (2026-12-02, STORY-1092) : STORY-1145 peut partir ; recopier le manifeste `paie` 0.2.0** (sha256 LF `8593d74e…`,
  prospera-stories `cc45555`) — **envoyée** à la fusion (forme du fait `paie.periode.cloturee@1`, schéma
  `contrat/schemas/paie.periode.cloturee.json`, paie `dev` `a4e8346`, cas de référence) ; recopie regroupée par B. — ouverte

- **→ D (2026-12-02, STORY-1091) : auth-service — créer et attribuer les droits `paie:*`** — ✅ **servie** (auth #64, `dev`
  `46731c1`, docs #1258) : `paie:salarie:gerer`, `paie:periode:preparer`, `paie:periode:cloturer`, `paie:dossier:consulter`
  hors jeton ; `CAB_ASSOCIE` et `TENANT_ADMIN` les quatre, `CAB_COLLABORATEUR` et `TENANT_USER` tous sauf `cloturer`, ni le
  client ni l'archiviste. Libellés repris des commentaires du manifeste 0.1.0 : relus, conformes.
- **→ B (2026-12-02, STORY-1091) : catalogue — recopier le manifeste `paie` 0.1.0** (sha256 LF `e60d5505…`, prospera-stories
  `566a792`) — **envoyée à la fusion** (SHA de paie-service) ; B regroupe les recopies.
- **→ B (2026-12-02, STORY-1090) : paiement — la créance au créancier « cabinet »** (FE-144 écart 1, plan §6) — **acceptée
  et annoncée par B** (stories #1252, D-1090B-1 → 11 ; code `MNV-1090-honoraire` `bab6ea9`, fusion après ses preuves) :
  contrat confronté le 02/12, aucun écart ; route `{ compteEncaissementId, montantMineur, validiteJours?, payeur? }`, droits
  `paiement:demande:emettre` et `paiement:compte:administrer` demandés par B à D ; recopie des trois schémas à l'octet
  depuis cabinet-service `dev` `3730fcd`. Demande d'origine
  (message à `moneyvibes-apps-f3`, 02/12 ; patron de `facturation.facture.emise` / `facturation.avoir.emis`). (1) Source
  `HONORAIRE` (module `MISSIONS`) servie : consommer `missions.facture.emise@1`, ouvrir la créance `(HONORAIRE, factureId)`
  du `netAPayerMineur` (orgId = `organisationId` du fait : le cabinet est le créancier ; tiers = `dossierId` ; périmètre
  `SOCIETE` ; rien si 0) ; (2) consommer `missions.avoir.emis@1` : réduire de `reductionCreanceMineur` seulement (le crédit
  du client reste chez C) ; (3) consommer `missions.encaissement.saisi@1` : encaissement certain, clé de rejeu
  `encaissementId` (`missions:…`), à garder dans `paiement.encaissement.affecte@1` ; (4) `HONORAIRE` dans l'énumération
  `source` de `paiement.encaissement.affecte` ; (5) `POST /api/v1/creances/sources/HONORAIRE/{factureId}/lien`, jeton du
  membre relayé, `{ compteEncaissementId, montantMineur, validiteJours? }` → 201 `{ demandeId, url, expireLe }` ; refus 409
  `COMPTE_ENCAISSEMENT_ABSENT`, 422 `COMPTE_NON_AUTORISE`, 404 `CREANCE_INTROUVABLE`, 409 `CREANCE_SOLDEE`. Question : quel
  droit et quel module exiger d'un associé de cabinet (par défaut, C relaie le jeton tel quel). Schémas : `contrat/schemas/`
  de cabinet-service à la fusion. En attendant : port `PaiementDuCabinet`, saisie manuelle seule (D-1090-12).
- **→ D (2026-12-02, STORY-1090) : auth-service — trois droits de plus**, joints à la demande « droits `missions:*` » de 1089
  — ✅ **servie** (auth #62, `dev` `1a22a7d`, 02/12) (message du 02/12) : `missions:facture:preparer` (associé, collaborateur, TENANT_ADMIN, TENANT_USER) ;
  `missions:facture:emettre` et `missions:paiement:saisir` (associé et TENANT_ADMIN seulement) ; aucun au client.
- **→ D (2026-12-02, STORY-1089) : auth-service — créer et attribuer les droits `missions:*`** — ✅ **servie** (auth #62,
  `dev` `1a22a7d`, 02/12 : les sept droits, rôles du cabinet) (id de D : en
  attente). Au catalogue des codes de droits et aux rôles (patron de STORY-1158, auth #59 ; signalé par B) :
  `missions:catalogue:gerer` (catalogue, réglages, modèle de lettre) et `missions:mission:envoyer` (envoi, lien, scan
  signé, fin) à l'associé et à TENANT_ADMIN ; `missions:mission:consulter` et `missions:mission:preparer` aussi au
  collaborateur et à TENANT_USER ; aucun au client. Lus hors du jeton (`GET /moi/droits`). Sans eux, personne n'a accès.
- **→ D (2026-12-02, STORY-1089) : notification — l'appelant `cabinet-service` et deux modèles** — ✅ **servie**
  (notification #102, `dev` `e451619`, 02/12 ; l'envoi réel du code est une configuration de cabinet-service) : route
  directe `POST /api/v1/service/envois` (jeton de service, 32 caractères au moins) ; `missions-lien-acceptation` (EMAIL ;
  signataire, cabinet, lien, expireLe) et `missions-code-acceptation` (SMS, porteur de secret ; code, minutes). Sans eux,
  le code répond 503 `ENVOI_DU_CODE_INDISPONIBLE` (le lien est rendu au cabinet, le scan reste possible).
- **→ D (2026-12-02, STORY-1089) : dossier-service — consommer `missions.mission.signee@1`** — ✅ **servie** par D (dossier-service #68, b9156e3 ; annonce #1266 ; noté le 10/12) (AC-5 de 1089) :
  une preuve de mandat DE PLUS au journal du dossier, `MANDAT_ATTESTE` inchangé ; clé = `dossierId` ; schéma
  `contrat/schemas/missions.mission.signee.json` de cabinet-service.
- **→ B (2026-12-02, STORY-1089) : catalogue — recopier le manifeste `missions` 0.1.0** — **acceptée par B** (à la fin de sa
  STORY-1160, groupée) ; source `main` `2af14fa`, sha256 LF `f96979a443b82637322270ef5c44def4f88fb22d90f7e7092650768b7097cb59`,
  porteur cabinet-service `dev` `2ddbaa0`.
- **→ D (2026-12-01, STORY-1085, D-1085-9) : `notification-service` — l'e-mail de la demande de pièces au client** —
  **ouverte, non bloquante, après le lot 8**. Aujourd'hui `POST …/demandes-pieces` enregistre la demande et l'écran ouvre
  WhatsApp ou la messagerie (`envoi: 'PAR_LE_CABINET'`). Forme proposée : bilan publie un fait
  `financement.pieces.demandees@1` (dossier, destinataire, objet, texte, pièces) que notification consomme pour envoyer
  l'e-mail ; la forme exacte se fixe avec D avant le code.
- **→ B (2026-12-02, STORY-1108) : catalogue — recopier le manifeste `financement` 0.12.0** — groupée (D-L8 « recopie
  groupée »), SHA de bilan `d3ffbde` envoyé ; sha256 `401977879b4f…` (stories `main` `1cd7feb`). Remplace la recopie
  de 0.11.0 si elle n'est pas encore faite. — ouverte
- **→ B (2026-12-02, STORY-1107) : catalogue — recopier le manifeste `financement` 0.11.0** — groupée, SHA de bilan
  `fdda198` envoyé : deux lectures de plus dans `routesLectureSeule` (`…/suivi`, `…/suivi/comparatif`), aucun droit,
  aucun fait ; empreinte `e7835d41…d128`.
- **→ B (2026-12-02, STORY-1086) : catalogue — recopier le manifeste `financement` 0.10.0** — groupée (consigne du
  01/12, 21:30), SHA de bilan `599f723` envoyé : trois lectures de plus dans `routesLectureSeule` (`…/banques/{banqueId}/dossier`,
  `…/dossier/pdf`, `…/dossier/xlsx`), aucun droit, aucun fait ; empreinte `00a70ca2…eab04f6`.
- **→ B (2026-12-01, STORY-1085) : catalogue — recopier le manifeste `financement` 0.9.0** — à l'annonce de la fusion
  (SHA de bilan envoyé) : deux lectures de plus dans `routesLectureSeule` (`…/exigences`, `…/demandes-pieces/message`),
  aucun droit, aucun fait ; empreinte `1eb2b441…f911`.
- **→ D (2026-12-01, STORY-1104, D-1104-14 et 15) : `document-service` — ranger les documents du dossier de financement**
  — **placée → STORY-1213 de D** (01/12, décision de l'utilisateur : n° 5 bis du lot 8 de D, juste après 1176 ; `main`
  `ddaa2f0`, #1146 ; D prévient C quand c'est servi, rien ne change dans le code d'ici là). Avant : en attente côté D (01/12 : D la classe non bloquante et propose d'en faire sa **STORY-1213** — id
  provisoire —, juste après 1176, environ 8 points ; **hors plan : à trancher par l'utilisateur**), non bloquante (1104
  range provisoirement dans bilan ; contrat publié, bilan #198, `7835d04` ; contrat et port `EntrepotDeFichiers` gardés tels quels). Reprend la « → C (21/11) » de A, adressée à D qui
  tient le dépôt au lot 8. (1) Un **rangement interne** (service à service) rattaché au dossier client, **hors du module
  `ged`** : PDF, JPEG, PNG, DOCX, XLSX, 20 Mio, reçu en flux, rien à moitié rangé si l'envoi est coupé ; rend une référence
  stable, les octets à l'identique et l'empreinte. (2) Un **aperçu** : DOCX et XLSX convertis en PDF (le fichier d'origine
  reste celui du téléchargement). (3) Une **URL signée de courte durée** pour l'aperçu. (4) Plus tard (STORY-1109) : le rendu
  DOCX et PDF d'un contenu structuré. Forme côté bilan : port `EntrepotDeFichiers` (`ranger`, `lire`, `retirer`), la
  reprise des octets déjà rangés dans bilan se fera avec l'adaptateur. Id de story à prendre par D dans sa plage.
- **→ B (2026-12-01, STORY-1105, D-1105-11) : `prospera-comptabilite-service` — les mois mouvementés des comptes 52 d'un
  dossier** — **acceptée par B, placée en STORY-1144** (juste après sa 1143 ; 01/12), non bloquante (sans elle, toute relation tombe en `NOUVEAU_CLIENT`, `PAR_DEFAUT`, la plus
  exigeante). Une lecture service à service : pour un dossier client, chaque compte de classe 52 (numéro, libellé) et la
  liste des mois (`AAAA-MM`) qui portent au moins une écriture sur les douze derniers mois. Forme côté bilan : port
  `MouvementsBancairesDuDossier` (`moisMouvementes(dossier, depuis, jusqua)`), un adaptateur HTTP remplacera
  `AucunReleveDesMouvements` sans toucher au contrat. Id de story à prendre par B dans sa plage.
- **→ B (2026-12-01, STORY-1105) : catalogue — recopier le manifeste `financement` 0.4.0** — **acceptée par B** (01/12 : il la recopie à l'annonce de la fusion ; SHA de bilan `5969124` envoyé), non bloquante,
  depuis la copie de 0.3.0 (#99, `16c9995`) : deux lectures de plus dans `routesLectureSeule` (`…/banques`, `…/profil`),
  aucun droit, aucun fait ; source `prospera-stories` `manifestes/financement.manifest.ts` (empreinte à la publication).
- ✅ **→ B (2026-12-01, STORY-1104) : catalogue — recopier le manifeste `financement` 0.3.0** — **servie par B le 01/12**
  (`platform-catalog-service` #99, `dev` `16c9995`, empreinte `b8246f2f…` vérifiée par B). Demande d'origine, non bloquante :
  quatre lectures de plus dans `routesLectureSeule` (aucun droit, aucun fait) ; source `prospera-stories`
  `manifestes/financement.manifest.ts` (sha256 LF `b8246f2f…`).

- **→ D (2026-12-01, STORY-1168) : `dossier-service` (prêté à D) — le miroir des paquets** — **acceptée, placée après
  1171** (D la fait juste après sa STORY-1171, avant 1172, groupée avec la demande de B pour 1142 ; D prévient C à la
  fusion), non bloquante : ajouter `zone-franche-togo@1.1` à `src/modules/pays/paquets-packages.miroir.ts`, patron de l'entrée
  `@1.0` (zone `OHADA`, pays `['TG']`, `packageDans: ['bilan-service']` : la zone franche n'est pas packagée dans
  `balance-service`). `registre-pays.coherence.spec` (garde locale qui lit les dépôts voisins) rougit sur le poste
  jusque-là ; l'image ne la joue pas. Même forme que la demande de B pour 1142.
- **→ B (2026-12-01, STORY-1168) : catalogue — `zone-franche-togo@1.1`** — **acceptée : ordre « d » du lot 8 de B**,
  lancé après la fusion de 1168 et après son ordre « c » (B prévenu de la fusion, session `moneyvibes-apps-f3`) : la
  transcription `src/modules/catalog/referentiels-packages.snapshot.ts` (dix-sept couples, `zone-franche-togo@1.1` après
  `@1.0`, dans l'ordre du registre de `bilan-service`). Non bloquante.
- **⏸ Geste de l'utilisateur (STORY-1168)** : le **dépôt de la version** `zone-franche-togo@1.1` au catalogue
  (`ReferentielVersion`, par un `PLATFORM_ADMIN`) et son **octroi aux organisations en zone franche**. Sans lui, elles
  restent servies en `@1.0` et leurs liasses bloquées par `CASCADE_SOUS_TOTAUX`. Aucune migration d'octrois n'est
  outillée (registre, doctrine de `@2.1`) ; ni B ni C ne la font.

- **→ D (2026-12-01, STORY-1166) : le manifeste `notification` ne liste pas ce que le service consomme depuis 1165 et
  1166** (`manifestes/notification.manifest.ts`, `consomme` : `fiscal.obligation.alerte-echeance` et les cinq `ged.*`) —
  **information**, non bloquante (aucune garde ne compare encore). Et « Money Vibes prévenu » du quota dépassé (D-1166-11),
  si la console le veut.
- **→ D (2026-12-01, STORY-1165) : quatre suites e2e de `prospera-notification-service` rouges sur `dev`** — ✅ **servie** par D (notification #95, dev 38fe4ea ; noté le 10/12),
  non bloquante. `envois`, `appel-de-service`, `rail-notification` (`UtilisateurModel` absent des modules de test depuis
  STORY-651) et `health` (faux client Kafka sans `admin().listTopics`) : 68 tests, identiques sur `749b3cd` et après
  1165. Ticket `tickets/TICKET-BACKEND-notification-e2e-rouges.md`. C ne les corrige pas (dépôt de D).

- **→ B (2026-11-27, STORY-566) : recopier au catalogue le manifeste `declarations` 1.1.0** — ✅ **servie par B le
  01/12** (catalogue **#96**, `dev` `19b9763`, avec l'amendement de C7 : voie (b) ; divergence retirée) — fermée. Texte
  d'origine : non bloquante
  (le fiscal ne lit pas le catalogue pour ses droits). Source `manifestes/declarations.manifest.ts` (`main` `3359e91`, blob
  LF sha256 `5adf76d6…d56d`) : droits `fiscalite:declaration:preparer | valider | deposer | regler` (les huit
  `declarations:*` sortent), `publie` + `fiscal.obligation.alerte-echeance`, `fiscal.depot.piece-archivee`. C'est le point (3)
  de la demande de 342 et ton ordre « k » ; D-979-47 (le préfixe des droits du module) est à régler à la recopie. Message
  envoyé. Le paquet révisé (`8da471cc`, balance `1bc539d`) suit la recopie permanente de `dossier-service`.

- **→ D (2026-11-27, STORY-566) : information, aucune action exigée** — l'explication de l'IRPP lit vos lignes de
  rémunération (`RemunerationService.baseDuCalcul`) et votre calcul social de la même version
  (`CalculRemunerationService.calculer`), en lecture ; tant que `DIRIGEANT` part sur `REMUNERATION_GERANT` et que
  `cnss.affiliation.DIRIGEANT` n'est pas au paquet, l'explication d'un dirigeant sort `BLOQUEE` avec vos motifs (question au
  PO ci-dessous). Si un jour l'aiguillage distingue le dirigeant salarié, rien n'est à changer chez C.

- **→ B (2026-11-27, STORY-342) : attribuer le droit `fiscalite:declaration:regler` chez auth-service** — ~~ouverte~~
  **← B : servie** par auth #52 (`dev` `d037506` ; journal de B « Réponses », `main` `ac208c6`) : dans le jeton, à
  `CAB_ASSOCIE` et `CAB_COLLABORATEUR`, jamais à l'archiviste ; (3) le manifeste `declarations` est noté pour sa prochaine
  version (journal de B, « → C »). Employée par STORY-343 (fiscal #94). Texte d'origine :
  **bloquante pour l'usage réel de la route** (pas pour la livraison). fiscal-service le vérifie (`@ExigeDroitFiscal`) sur
  `POST /api/v1/obligations/{id}/reglements` (rapprocher un règlement constaté, FR-F48) ; aucun droit ne l'implique (FR-F59) :
  tant qu'auth ne l'émet pas, la route refuse à tous `403 DROIT_FISCAL_REFUSE` (voulu : plus de compatibilité par le rôle
  depuis 902). Demandé : (1) `TenantPermission.FISCALITE_DECLARATION_REGLER = 'fiscalite:declaration:regler'` (codes
  identiques à l'octet, libellé proposé « Rapprocher le règlement d'une déclaration fiscale ») ; (2) la table d'accès du
  cabinet : **choix par défaut, `CAB_ASSOCIE` et `CAB_COLLABORATEUR`** (au PRD fiscalité §8, c'est la collaboratrice qui
  rapproche ; l'associé garde `valider` et `deposer` seul) ; (3) le manifeste `declarations` : il porte déjà
  `declarations:reglement:preparer`, et ses codes (`declarations:*`) ne sont pas ceux que le service vérifie
  (`fiscalite:declaration:*`) — écart antérieur à 342 ; **choix par défaut** : le noter à la prochaine version du manifeste
  (avec Q-D-34 et le texte du coffre de 560), sans retarder (1) et (2). Prévenu par message.

- **→ B (2026-11-27, STORY-342, puis 344) : recopier le paquet fiscal Togo 2026 dans `dossier-service`** — ✅ **servie
  (`c2915555`)** par B : dossier-service **#62** (`dev` `9541fad`, depuis balance `a931877`, sha256 `c2915555…937c`) ;
  journal de B (prospera-stories #1066, `main` `89f2562`). La recopie reste **permanente** : une révision du paquet se signale
  à B par message (SHA et empreinte), sans rouvrir de ligne ici. Texte d'origine : demande permanente de B
  (27/11), signalée par message. Source : balance-service `dev` `4f75f4e` (#176),
  `src/modules/referentiel/assets/paquet-fiscal-togo-2026.json`, sha256
  **`4959061a28feb884a7efbc77f6249a80b95e6023bba0adc4104075db1a96e3e2`** (LF) ; elle remplace `6eebc02f` (341).
  `reglement.canaux`, `reglement.quittance`, la caisse de la TVA et du solde de TPU ; rien de ce que `dossier-service` lit
  ne change.
- **→ B (2026-11-27, STORY-341) : recopier le paquet fiscal Togo 2026 dans `dossier-service`** — remplacée par la ligne du dessus (342).
  Source : balance-service `dev` `53e1595` (#175), `src/modules/referentiel/assets/paquet-fiscal-togo-2026.json`, sha256
  **`6eebc02f6712feece1913bd62303955ce9741ff1ac5fc58cfe34ab3f15e7baa7`** (LF) ; elle remplace `d620df8b` (340). `reglement.obligations.<CODE>.versement` et `reglement.ordre` ; rien de ce
  que `dossier-service` lit ne change. Prévenu par message.
- **→ B (2026-11-27, STORY-340) : recopier le paquet fiscal Togo 2026 dans `dossier-service`** — remplacée par la ligne du dessus (341).
  Source : balance-service `dev` `e68ae10` (#174), `src/modules/referentiel/assets/paquet-fiscal-togo-2026.json`, sha256
  **`d620df8bf6bf43689f7a263c905965243f133d6a41e90f13290dcb737a33fca6`** (LF) ; elle remplace les versions précédentes (`62563b3c`
  de 339). Bloc neuf `reglement` et une ligne de `aFaire` ; rien de ce que `dossier-service` lit ne change. Prévenu par message.

- **→ B (2026-11-27, STORY-338) : recopier au catalogue le manifeste `comptabilite` 0.6.0** — ✅ **servie par B** (ordre « i »,
  D-L7B-13 : catalogue **#88**, `dev` `e528afc`, annonce stories #1018 ; `copies.json` depuis `prospera-stories@c926f55`, notre
  source `0acfd14` inchangée, avec `ged` 1.11.0 ; droits inchangés ; journal de B « → C (27/11, ordre « i ») »). Code fusionné :
  prospera-comptabilite-service #21 (`58803f5`) ; source `manifestes/comptabilite.manifest.ts` (`prospera-stories@0acfd14`,
  #1007) : `publie` + `comptabilite.facture.desinscrite`, trois routes de lecture neuves (`…/ecritures/{ecritureId}/pieces`,
  `…/pieces/{pieceId}/ecritures`, `…/pieces/justification`) ; droits inchangés. Prévenu par message.
- **→ D (2026-11-27, STORY-338), information pour STORY-337** : la liaison écriture ↔ pièce est servie (comptabilité
  #21). Lire `GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/pieces/justification?comptes=&du=&au=` avec le
  jeton du membre ; `granularite: PIECE` (pièces et montants par compte) ou `COMPTE_PERIODE` + `raison` ; retomber aussi sur
  le compte × période sur 403 `COMPTABILITE_NOT_ENTITLED`, 404, 5xx et délai. Détail : `stories/STORY-338.md`. Prévenu par
  message.
- **→ B (2026-11-26, STORY-324) : la pièce de validation du client dans la GED (`document-service`)** — **information,
  non bloquante**. Depuis fiscal #74 (`060c85c`), le cabinet range l'accord du client (document signé, courriel, capture) dans
  sa GED par `POST /api/v1/ged/cabinet/pieces` (inchangé) ; le fiscal n'en garde que la référence (`gedPieceId`,
  `gedVersion`) et le SHA-256, au format de `ged.piece.recue`. Demandé, sans urgence : (1) une nature « validation du
  client » au plan de classement par défaut du fonds annuel (le cabinet la crée aujourd'hui par `POST …/natures`) ; (2) une
  lecture des métadonnées d'une version par sa référence (`pieceId`, `version` → empreinte, taille, nature, dossier ; sans
  contenu), au jeton du membre, pour que le dossier de contrôle (336) vérifie une référence sans télécharger la pièce.
  **Choix par défaut de C** (D-324-2, D-324-3) : la référence et l'empreinte sont déclarées et attribuées ; le fiscal
  n'appelle pas la GED. Prévenu par message. — ✅ **servie par B** (STORY-1119, document-service **#40**, `dev` `5d060aa` ;
  réponse au journal de B, `main` `c2da232`) : la nature `VALIDATION_CLIENT` au plan de classement du cabinet 2026.2, et
  `GET …/ged/cabinet/pieces/{pieceId}/versions/{version}` (empreinte au format de `ged.piece.recue`, taille, nature, dossier,
  jamais le contenu ; manifeste `ged` 1.10.0). À lire par 336 (D) au jeton du membre.

- **→ D (2026-11-26, STORY-318) : prévenir par e-mail ou dans la cloche à l'approche d'une échéance fiscale
  (`prospera-notification-service`)** — ✅ **servie par C lui-même au lot 8** (STORY-1165, dans le dépôt prêté par D :
  notification #93, `dev` `45fb9e9`, 01/12). Texte d'origine : **Publié depuis fiscal #70 (`dev` `cefbe20`).** Le fiscal produit l'alerte (une par obligation, état
  et échéance applicable) et la publie : **`fiscal.obligation.alerte-echeance`** v1 (forme au « ⚠ Contrats » ;
  `etat` `EN_RETARD_DE_PREPARATION` | `ECHEANCE_DEPASSEE`, `responsable` = identifiant d'utilisateur ou `null`).
  Demandé : la consommer et prévenir le `responsable` (sans responsable : les associés du cabinet). **Choix par défaut de
  C** : l'alerte se lit dans l'application (`GET /api/v1/obligations/alertes`, calendrier) ; aucun message ne part tant
  que notification ne consomme pas le topic. Rien ne bloque 318 ni 319.

- **→ D (2026-11-25, STORY-1022), information** : `soldesChecksum` / `soldesChecksumVersion` (`soldes-v1`) publiés sur
  `balance.created` et `balance.etat.document.change` (balance-service `dev` `d5878be`) ; D-1078-10 peut se faire
  (algorithme et vecteur dans « ⚠ Contrats » et `stories/STORY-1022.md`). Prévenu par message (session
  `moneyvibes-apps-83`).

- **→ B (2026-11-25, STORY-564, mise à jour le 26/11 par STORY-317, 327 et 339) : recopier le paquet fiscal Togo 2026 dans
  `dossier-service`** — **ouverte** (plan du lot 7 §6 : à ta prochaine story sur le service, en LF). **Dernière version
  (STORY-339, 26/11) : prospera-balance-service `dev` `61997fd`, sha256
  `62563b3c9d99a5474a0d41a73de36c0bf3fd6b1fc0c8a984fdc6e85185e94415`** (elle contient les précédentes et ajoute
  `basesLegales`, `irpp.retenueALaSource.reversement.organisme` et la source du crédit de TVA, que `dossier-service` ne lit
  pas ; B prévenu par message, session `moneyvibes-apps-be`). Avant : `effdc4a`, `412770f5…6fd6` (327) (elle contenait les précédentes et ajoutait
  `continuite.reports` et `coherence.tolerances.DSF`, que `dossier-service` ne lit pas : une seule recopie suffit ; B prévenu
  par message, session `moneyvibes-apps-be`). Avant : `44be0c1`, `d0558c54…2465` (564 et `cnss.collecte`). Avant : `dev` `c9e94c6`,
  `src/modules/referentiel/assets/paquet-fiscal-togo-2026.json`, sha256 `bfcc3fc9…c065` ; cible :
  `src/modules/portefeuille/echeance/assets/paquet-fiscal-togo-2026.json` (la copie actuelle, `e8e94c84…dc6`, n'a déjà ni
  `coherence` ni `rapprochementAnnuel`) ; `git -c core.autocrlf=false show origin/dev:<chemin> > <copie>`, puis son
  empreinte notée s'il y en a une. Clés ajoutées seulement (IRPP, CNSS) ; textes de `aFaire` et de `_meta` changés.
  Prévenu par message (session `moneyvibes-apps-5e`).
- **→ D (2026-11-25, STORY-564), information** : 564 fusionnée, 348 débloquée (SHA, empreinte, chemins des clés envoyés
  par message, session `moneyvibes-apps-83`). Un **gérant majoritaire** n'a pas la base d'un salarié (CGI Art. 28 : 20 %
  sur la fraction ≤ 10 M, sans autre abattement ; seul le barème est commun, Art. 75) : le paquet le déclare non couvert
  (`REMUNERATION_GERANT`) et le calcul le bloque (D-564-5). Le calcul annuel est réutilisable
  (`domain/familles/irpp-traitements-salaires.ts`, dossier de C) ; la mensualisation de la retenue reste à 348.

- **→ B (2026-11-25, STORY-1019) : la recette `atelier-balance` doit octroyer `conseil` au cabinet** — **ouverte**.
  Depuis balance-service #166 (`ab4e468`), les routes des scénarios et de la justification exigent l'état publié du
  module `conseil` : l'étape « ⚡ conseil » de `paquets/recette-croisee/recette/atelier-balance.recette.ts` (STORY-100,
  `POST …/fiscal/scenarios`, `…/simuler`, `…/comparatif`, `…/dossier-justification`) reçoit **403
  `CONSEIL_NOT_ENTITLED`** avec un cabinet qui n'a que `balance` et `bilan`. Demandé : `await octroyer(cabinet, 'conseil')`
  après `balance` (le `PUT` de la console diffère ses vérifications tant que `conseil` n'a pas d'adresse, comme
  aujourd'hui). Facultatif : `conseil=http://balance-service:3007` dans `INSTALLATION_SERVICES` (ses deux vérifications
  sont servies : `aucun-scenario-applique`, `gate-conseil`) — le test FR-6 de `cabinet-moteur`, qui prend `conseil` pour
  module « sans adresse », devra alors en prendre un autre (`declarations`). Et pour l'essai : `INSTANCE_ESPACE=ESSAI` sur
  le `balance-service` de l'espace d'essai (KYC non lu). Rien à recopier au catalogue (manifeste `conseil` inchangé).
- **→ A (2026-11-25, STORY-1019), information** : un cabinet sans le module `conseil` reçoit `403 CONSEIL_NOT_ENTITLED`
  sur les scénarios et le dossier de justification (proposer l'option), `ABONNEMENT_EXPIRE` en écriture s'il est en
  lecture seule ; aucun type généré ne change de forme (descriptions 403 seulement).

- **→ B (24/11, STORY-1087)** : dans `auth-service`, créer le rôle **`CAB_ARCHIVISTE`** et attribuer les droits `ged:*`
  selon la matrice du PRD des services du cabinet (§2.3) : `CAB_ASSOCIE` : `ged:fonds:gerer`, `ged:piece:consulter`,
  `ged:sensible:consulter` ; `CAB_COLLABORATEUR` : `ged:piece:consulter` ; `CAB_ARCHIVISTE` : `ged:fonds:gerer`,
  `ged:lot:numeriser`, `ged:piece:indexer`, `ged:versement:verser`, `ged:physique:gerer`, `ged:piece:consulter`,
  `ged:sensible:consulter` (et rien d'un autre module). Sans cela, seul un `TENANT_ADMIN` a ces droits (D-1087-4). —
  ✅ **close le 25/11** : servie par B en STORY-979 (auth #48 `c0f6243`, #49 `b49d8ab`) ; matrice relue par C dans le
  diff (les sept `ged:*`, `CAB_ARCHIVISTE`, hors du jeton).
- **→ B (24/11, STORY-1087, 1088 puis 1100)** : recopier au catalogue le manifeste `ged` — désormais **1.3.0** (code
  fusionné : document-service #30 `1db0a8f`, #31 `9d0cfd3`, #32 `0716a58` ; source `manifestes/ged.manifest.ts`,
  `f703671`). Les 1.1.0 et 1.2.0 n'ont pas à être semées seules. — ✅ **close le 25/11** : catalogue #74 `1aa17ae`
  (STORY-979).
- **→ B (25/11, STORY-326, puis 1101)** : **republier le paquet togo@2026** dans les deux buckets de la recette
  (`referentiel-packages` pour le fiscal, `docker-compose.fiscal.yml:80` ; `referentiel-packages-essai` pour l'essai,
  `docker-compose.recette.yml:369`), puis vérifier que le contrôle de cohérence ne rend plus `NON_EXECUTE`
  `TOLERANCE_ABSENTE`. Empreinte après 326 : `e2230569…` (balance-service #162) ; **à republier dans sa dernière
  version : `5c683d16…`** (balance-service #164, après 1101 et 316), qui porte aussi `rapprochementAnnuel` et
  l'échéance des sociétés par la forme juridique. Ce n'est pas un script de C qui publie : `balance-service` n'écrit pas dans ce bucket, et le
  fiscal lit le pointeur que lui donne l'événement de publication. C n'a pas trouvé l'éditeur ; `prospera-recette` est
  à B. — ~~ouverte~~ **servie par B** (recette #32, `cd62296` sur `dev`, correctif de STORY-1115 ; lu au rituel de
  STORY-1019) : la pile sème elle-même les paquets de balance-service dans les deux catalogues (`npm run pile` avec
  `docker-compose.fiscal.yml`, recettes de l'essai) ; détail au journal de B. À revérifier côté C au prochain gate du
  fiscal (contrôle de cohérence, plus de `TOLERANCE_ABSENTE`).
- **→ B (25/11, STORY-1020)** : recopier au catalogue le manifeste `balance` **1.2.0** (source `manifestes/balance.manifest.ts`,
  contrat de STORY-1020) : une route d'export neuve en `routesLectureSeule` (`…/rapprochement/etat/export`). Elle contient
  la 1.1.0 ci-dessous : une seule recopie suffit. — ouverte.
- **→ B (25/11, STORY-1117)** : recopier au catalogue le manifeste `balance` **1.1.0** (code fusionné :
  balance-service #161 `e968388` ; source `manifestes/balance.manifest.ts`, #842) : deux routes de lecture neuves
  (`…/balances/reference`, `…/balances/resumes`). — ouverte.
- **→ B (24/11, STORY-1100)** : recopier au catalogue le manifeste `comptabilite` **0.5.0** (code fusionné :
  comptabilite-service #20 `e4a53cc` ; source `manifestes/comptabilite.manifest.ts`, `a525d76`) : il publie
  `comptabilite.facture.inscrite`, aucune route neuve. — ✅ **close le 25/11** : catalogue #74 `1aa17ae` (STORY-979).

- **→ B (2026-11-15) : la garde partagée (STORY-937) et `sinistres-service`** — **information**. Le squelette de
  `prospera-sinistres-service` garde ses modules par un port, `EtatDesModules`, alimenté aujourd'hui par
  `entitlement.changed` (D-980-2). Quand la garde partagée de STORY-937 sera publiée dans `prospera-plateforme`, C
  branchera ce port sur l'état publié dans une story de sa plage. Rien à faire chez B, sauf l'annoncer ici comme prévu.
- **→ B (2026-11-15) : le plafond `story_id_high_water_mark` vaut STORY-980** — **information**. C l'a relevé en
  écrivant sa première fiche ; c'est le maximum écrit toutes plages confondues. Les fiches 934 → 979 de B restent
  sous ce plafond : ne pas le faire redescendre en les écrivant.

- **→ B (2026-11-15) : les ports du compose racine pour la recette de l'Atelier** — **ouverte**. Pour fusionner
  STORY-982, C doit rejouer `atelier-balance.recette.ts` sur la pile de `prospera-recette` (projet `grp-c-recette`,
  volumes neufs, images construites depuis des exports d'`origin/dev`, sans lire les checkouts partagés). Cette pile
  publie les ports du compose racine (3001 → 3010, 27017, 6379, 9000, 9001, 18025), tenus par `grp-b` quand elle est
  levée. C a joué une recette pendant une descente de `grp-b` ; `grp-b` s'est relevée pendant la suivante. C attend,
  ne touche pas à votre pile, et avance sur STORY-983 puis STORY-990.
- **→ B (2026-11-15) : la recette d'`origin/dev` ne démarre pas sur une pile NEUVE** — **ouverte** (catalogue et
  recette, dépôts tenus par B). `globalSetup` attend le groupe `platform-catalog-abonnements` ; il n'existe pas tant
  que les topics `paiement.abonnement.echeance.encaissee`, `.impayee` et `.regularise` n'existent pas, et rien ne les
  crée avant le premier abonnement payé. Le client de Confluent ne crée pas un topic en s'y abonnant (`kafkajs` le
  faisait) et ne voit un topic créé plus tard qu'au rafraîchissement des métadonnées (5 minutes). Constaté sur pile
  neuve `grp-c-recette` : « La pile de recette n'est pas prête : platform-catalog-service : le groupe Kafka
  platform-catalog-abonnements n'existe pas ». C l'a contourné sur sa pile jetable en créant les trois topics à la
  main. Correctif possible, celui de C (STORY-990, ocr #25 : `src/kafka/supervision-consommateur.util.ts`) : créer
  les topics abonnés absents avant `subscribe` **et** passer `metadataMaxAge: 10_000` au consommateur ; l'un sans
  l'autre ne suffit pas (291 s → 6,9 s mesurés). **Même risque** pour tout consommateur migré vers Confluent
  (paiement, notification…).
- **→ B (2026-11-15) : `prospera-plateforme`, deux points** — **ouverte**. (1) `npm ci` échoue : le `package-lock.json`
  ne connaît pas l'espace de travail `@prospera/garde-etat-publie` (« Missing: @prospera/garde-etat-publie@1.0.0
  from lock file ») ; C a installé sans réécrire le verrou. (2) Le `npm test` et le `typecheck` racines ne lisent pas
  `champs-sensibles/`, `classification-sante/` (STORY-983) ni `contrats/assurance/` (STORY-984) ; ajouter
  `"champs-sensibles/test/**/*.test.ts" "classification-sante/test/**/*.test.ts" "contrats/assurance/test/**/*.test.ts"`
  au script `test`, et leurs `src`, `test`, `scripts` à l'`include` du `tsconfig.json` racine. D'ici là, chaque
  dossier a son `package.json` et se teste seul.

- **→ B (2026-11-16) : recopier deux manifestes amendés au catalogue** — `manifestes/liaison-assureur.manifest.ts`
  (consomme `sinistres.dossier.changed@1`) et `manifestes/assurance.manifest.ts` (consomme
  `liaison-assureur.fraicheur.changed@1`) ont changé sur `main` (amendement d'AD-16, D-991-2 tranchée par
  l'utilisateur, D-993-2). Si la garde des manifestes du catalogue (`scripts/manifestes/garde.mjs`) compare aux
  sources de `prospera-stories`, elle rougira jusqu'à la recopie. C recopie de son côté ceux de ses services.

- **→ B (2026-11-17) : recopier le manifeste `expertises` amendé au catalogue** — `manifestes/expertises.manifest.ts`
  a changé sur `main` (`50883fa`, PR #630, STORY-1014 : une route de lecture seule de plus,
  `GET /api/v1/expertises/experts/{expertId}`). Même remarque que ci-dessus. — ouverte

- **→ B (2026-11-17) : recopier le manifeste `sinistres` amendé au catalogue** — `manifestes/sinistres.manifest.ts` a
  changé sur `main` (`7bba9ca`, PR #643, STORY-1013 : une route de lecture seule de plus,
  `GET /api/v1/sinistres/dossiers/{id}/evaluations`). Même remarque que ci-dessus. — ouverte

## Réponses aux demandes reçues

- **← A (12/12, STORY-1284) accents et article du taux majoré : servie le 19/12** (fiscal #111, `dev` `969473f`) : le paquet
  2026 enrichi (nouvelle version, `b52244da…`, et 2024, 2025) publie `minimumForfaitairePerception.exonerations[].libelle`
  (CGI Art. 121 cité mot pour mot) et `tauxMajore.cas` (« Ce taux est porté à 2% en ce qui concerne l’importation en vue de
  la revente, des véhicules d’occasion mis en circulation sur le territoire togolais. », `source` « CGI Art. 120 (édition OTR
  2025, p. 69) ») avec leurs accents ; `togo@2026` publié (`6e0df908…`) n'est pas réécrit. Visible quand B aura publié la
  nouvelle version (→ B ci-dessous).
- **T2 « openapi-bilan » (17/12) : cliché OpenAPI du bilan resynchronisé dans le front** : `src/types/api/openapi/bilan.json` = `openapi.json` de bilan-service `origin/dev` 7c1a31d à l'octet, `src/types/api/bilan.ts` régénéré par `npm run gen:api bilan` (174 chemins ; +942 lignes : `systemeEbnl`, `etatsEbnl`, registre des donateurs, `CodeRefusJeuEtats` complété, `TableauApercuDto`/`TableauDocumentGenereDto` redéfinis). Aucun contrat modifié ; FE-180 se rebase dessus.
- **← A (17/12) RSH « LPF Art. 99 » et NOTE 2 : servies** (T1 « rsh-note2 ») : **← A RSH** fiscal-service #113 (`dev`
  `d34c98a`) : copie de test du paquet `tg-2026` recopiée à l'octet de balance (`6e0df908…`) ; bilan-service : sa copie
  `scripts/referentiels/sources/paquet-fiscal-togo-2026.json` n'est **pas** une copie de celle de balance (squelette de
  MNV-038, 97 lignes, embarqué tel quel dans chaque `syscohada-revise@x` publié ; ni RSH ni « Art. 99 ») : rien à recopier,
  une version publiée ne se réécrit pas. **← A NOTE 2** bilan-service #234 (`dev` `ddbe076`) : ajoutée en
  `syscohada-revise@2.7` (`552faefa…`, 45 notes, la 2 en trame de quatre rubriques, Q-PO-rsh-1 et 2). Contrats annoncés
  (#1576). **→ A** : recopie de `@2.7` dans balance-service, tag SN, octroi au catalogue (« ⚠ Contrats »).

- **← D (16/12) demande de D lettre de mission : servie** (prospera-stories #1502, `main` `a44a5c6`) : **STORY-1285**
  (la lettre adaptée pour un client) et **STORY-1286** (le modèle de base 2027.1 à variantes par famille, avant la
  publication de la 2027.1, publication après relecture par un expert-comptable inscrit), « à planifier, lot 10 » ;
  FE-144 amendée (AC-8 → 17) ; arbitrages PO du 16/12 (Fable, huit choix) dans la note de D § 9 ; maquette de l'étape
  « Lettre » et du registre des donateurs signé sur mandat (pied de l'export) au prototype cumulatif, Artifact à
  republier après revue des captures.

- **← B (16/12, arbitrage Fable de D-1142-8) : table de passage SYSCOHADA, 2393 en AK avec 233, dans `syscohada-revise@2.6`** (la 2.5 est publiée, STORY-1227) ; 2394 et 2395 à vérifier sur le tableau de correspondance ; 687 hors texte en RN. Prise par C après les fusions de 1233 et 1234. **Close le 17/12 : dépassée par le texte (D-1227-1 p. 1049, D-1227-4 p. 265)**, voir `stories/STORY-1227.md`. Le tableau de correspondance écrit « AL Aménagements, agencements et installations : 234, 235, 238, 2392, 2393 » : 2393 reste en `AL`. 687 est absent du texte (le 68 ne porte que 681 ; `RN` = 697 seul) : il reste hors du plan. Décision de C, titulaire de bilan : le texte prime sur l'arbitrage de D-1142-8. La `syscohada-revise@2.7` n'a plus d'objet ; aucun code n'est changé.

- **← A (15/12, STORY-1231, cliché dossier du front) — servie** (`prospera-frontend-expert-comptable` #98, `dev`
  `e2da40e`) : cliché `dossier` recopié depuis dossier-service `dev` `f90100f` (EBNL, `familleEbnl`, cinq formes,
  `SYCEBNL`, refus `FAMILLE_EBNL_*`, `FORME_JURIDIQUE_INCOMPATIBLE`) ; `auth` et `catalog`, rouges eux aussi, recopiés ;
  `gen:api -- --verifier-services` 11/11. Front : EBNL et ses formes libellés (`LIBELLE_FAMILLE_EBNL`, EBNL → SYCEBNL),
  **non proposés** par l'assistant de création avant FE-180 ; l'OCR ne lit plus une forme d'EBNL comme `SA`. Annonce
  « ⚠ Communs » #1446.

- **← D 1184 partie 2 (09/12) : l'état du dernier lien d'acceptation dans `vueMission` — servie** (suite de
  STORY-1089, `prospera-cabinet-service` #14, `dev` `d8776e8`) : `lien: { statut, expireLe } | null` sur toutes les vues
  de `MissionsService`, de dossier comme de prospect ; un lien échu reste `ACTIF` (l'échéance se lit dans `expireLe`) ;
  ni jeton ni empreinte (D-1089-35). Manifeste inchangé. SHA et forme envoyés à D.

- **← D (08/12, STORY-1184, FE-175 écart 1) : la mission d'un prospect, rattachée au dossier ouvert — servie** (suite de
  STORY-1089, `prospera-cabinet-service` #10, `dev` `a66b7a9` ; annonce docs #1370) : portée `ProspectEnPortee`,
  une mission vivante par prospect, signée sans fait, `rattacherAuDossier(organisationId, missionId, dossierId, par)`
  publie `missions.mission.signee@1` ; `vueMission` sert la mission de prospect (D-1089-28 → 34). SHA et forme envoyés à D.

- **← D (08/12, STORY-1182, FE-174) : une ligne au temps ne se change pas à la main — servie** (suite de STORY-1090,
  `prospera-cabinet-service` #7, `dev` `137bbbd` ; annonce docs #1342) : `PUT` d'un brouillon d'origine `TEMPS` avec
  `lignes` → 409 `LIGNES_AU_TEMPS_NON_MODIFIABLES` ; échéance et adresse restent modifiables ; la suppression reste libre
  (D-1090-24 → 26). SHA envoyé à D.

- **← D (1211) notification parrain/filleul : servie** (notification #105, `f983527`).

- **← B (1227) recopies `@2.5`** : balance #202, catalogue #133, comptabilité #53 ; dossier-service #73 en cours.

- **← B (« ab ») : description de `solde` corrigée** (bilan #217) ; rien à changer dans le fiscal.

- **← D (27/11, STORY-337, journal de D l. 1189 ; Q-D-35) : servie** (08/12, STORY-1228 : balance #201 `1ae2929`,
  fiscal #108 `7195615`). Q-D-35 : oui, par référence seulement, vers les comptes que le paquet publie déjà
  (D-1228-1 → 4) ; six entrées reliées, six sans compte publié (`COMPTES_NON_PUBLIES`). 337 lit
  `EntreeCatalogue.comptes` par `resoudre(contenu, entree.comptes, estComptesPublies)`.

- **← B : recopies `paie` 0.3.0 et `paiement` 1.6.0 faites : servies** (catalogue #131, `dev` 3c09576, 07/12) ; la comptabilité consomme `paie.periode.cloturee@1` (comptabilite #51).

- **← B (01/12, STORY-1142) : la table de passage de la liasse, 2393 / 2394 / 2395 et 687 (D-1142-8) : servie** (08/12,
  STORY-1227, bilan-service #215, `dev` e6a01d5) : bump `syscohada-revise@2.5`. Le texte (p. 1049) range 2393 en AL : il
  n'en bouge pas. 2394, 2395 et 2398 passent en AL ; 687 sort de RN et du plan (p. 265, p. 1050). La recopie de la table @2.5 : **servie** (08/12) par B, ordre « y » : balance #202, catalogue #133, comptabilité #53 ; prospera-dossier-service #73 fusionnée (`main` 020a8c8).

- **← B (1163) : servie** (08/12, STORY-1225, prospera-fiscal-service #107, `dev` 786e0d4) : « Résultat fiscal » et
  « Liquidation IS_IR_MP » remplies depuis la liasse figée (paquet `TG` × `DSF` 1.4), E18 et E21 couverts.

- **← A (30/11, bloc FE-173 → FE-178 + AP-63) point 4 : servie** (08/12, STORY-1226, prospera-cabinet-service #4,
  `dev` 35e5032) : `budgetMinutes` sur la mission ; ligne `TEMPS` déjà servie par 1090 (D-1090-16) ; encaissé HT pour la
  rentabilité (`encaisseHT` par facture, et par mission et par mois pour D). Les points 1 à 3 : servis par 1208 → 1211.

- **← A (16/11, STORY-908) : deux défauts de supervision Kafka** — **servie pour liaison-assureur (08/12, U3)** :
  défaut 2 corrigé, `/health` bornée à 5 s (liaison-assureur #9, `dev` `5ba3256`, D-984-8) ; **défaut 1 absent de ce
  dépôt** (un consommateur neuf à chaque relance, dans les deux consommateurs). Sinistres, assurance, assureur-fictif et
  document-service sont à D : rien à faire chez C.
- **← B (16/11) : les codes des domaines de `liaison-assureur`** — **répondue (08/12, U3, D-984-9)** : les codes
  restent `assurance.contrats`, `sinistres.dossiers` et `ged.documents-sinistres` ; un module pont déclare les domaines
  des modules qu'il sert. AD-2 de la spine de Connecteurs est amendé et le contrat de module renvoie à l'amendement ;
  pas de 1.0.1 du manifeste, rien à recopier au catalogue. D-954-3 (seuls les objets contrôlés) devient la règle.
- **← D (24/11, STORY-1069) : `sinistres.evaluation.arretee@1` publié, pour le C-14** — **passée à D avec le dépôt (08/12,
  U3, D-984-10)** : aucune story C-14 n'était placée ; le C-14 est désormais à D.
- **← D (17/11, STORY-1057) : annexe E, trois écarts du générateur `contrats/assurance/demo/`** — **passée à D avec le
  dossier (08/12, U3, D-984-10)** : (1) C-10 sans documents, (2) noms du jeu, (3) garantie de `SIN-2026-9002` se
  tranchent et se font chez D.

> Entrées du lot 8 : archivées le 2026-12-07 dans `coordination/journal-groupe-C-archives.md`
> (§ « Réponses aux demandes reçues — lot 8 »).

> Entrées d'avant le lot 8 : archivées le 2026-12-01 dans `coordination/journal-groupe-C-archives.md`
> (§ « Réponses aux demandes reçues »).

## ⚠ Communs

> Lot 7, D-L7-2 : un fichier commun de `prospera-fiscal-service` (`app.module.ts`, manifeste `declarations`, contrat
> OpenAPI, `package.json`, migrations, `read-models/`, copies du paquet, et tout fichier d'un dossier de D) ne change que
> dans une PR qui le dit, rebasée sur `origin/dev` juste avant la fusion, et annoncée ici **avant** la fusion. Une seule
> migration en vol sur le service.
>
> Lot 8, D-L8-1 : même règle dans `prospera-bilan-service`, partagé par dossier avec B (C : `modules/financement`, le
> moteur du prévisionnel `modules/bilan/projection/`, les paquets de la zone franche ; B : la copie du plan de comptes
> de 1142, la part « résultat fiscal » du jeu d'états de 1163). Commun : le socle, `app.module.ts`, le manifeste,
> l'OpenAPI, `package.json`, les migrations, `read-models/`, les copies de référentiels, le générateur et le registre
> des paquets ; message à B (`moneyvibes-apps-39`) à chaque annonce.

- **2026-12-15, demande de A (STORY-1231 au front) — `prospera-frontend-expert-comptable`, annoncé AVANT la fusion
  (PR #98, branche `c-ebnl-cliche-dossier`) — fusionné : #98 `e2da40e`, conforme à l'annonce.** Fichiers communs : les clichés `src/types/api/openapi/{dossier,auth,catalog}.json`
  recopiés à l'octet depuis `openapi.json` des services en `dev` (dossier-service `f90100f`, FE-118 compris) et leurs types
  générés `src/types/api/{dossier,auth,catalog}.ts`. `auth` et `catalog` étaient aussi rouges sur `origin/dev` (ajouts seuls,
  aucun code du front touché) ; les huit autres clichés ne bougent pas ; `package.json` inchangé. Code : `features/dossiers`
  (EBNL libellé, non proposé à la création avant FE-180). PR rebasée sur `origin/dev` juste avant la fusion.

- **PUBLIÉ (2026-12-09 : cabinet #10 `a66b7a9`), conforme à l'annonce ;** **2026-12-08, suite de STORY-1089 (demande de D en STORY-1184, FE-175 écart 1) — `prospera-cabinet-service`, annoncé
  AVANT le code (branche `MNV-1089-prospect`, dossier `modules/missions`, une ligne de `modules/honoraires`).** La mission
  d'un prospect : portée `{ organisationId, prospectId, raisonSociale }` acceptée par `MissionsService` (lister, lire,
  lettre, scan, creer, modifier, supprimer, envoyer, nouveauLien, annulerLien, deposerScan, trouver), une seule mission
  vivante par prospect (409 `MISSION_EN_COURS`), signature sans fait, puis `rattacherAuDossier(organisationId, missionId,
  dossierId, par)` qui publie `missions.mission.signee@1` (charge inchangée ; 409 `MISSION_DEJA_RATTACHEE`). Schéma Mongo
  `missions_missions` : `dossierId` facultatif (exigé sans `prospectId`), `prospectId`, `rattacheeLe` ; l'index unique
  partiel `dossierId_1` est remplacé au démarrage (migration idempotente). Les lectures de D (`MissionsService.lister`,
  `FacturesService.lister`/`listerOrganisation`, `EncaissementsHtService.parMissionEtParMois`) gardent leur forme et leur
  comportement. Manifeste `missions` inchangé (0.5.0), aucun fait ni route neufs. Fiche : `STORY-1089.md`, « Suite
  (2026-12-08) », D-1089-28 → 34. **→ D** : à lire ; rebasée sur `origin/dev` juste avant la fusion.

- **2026-12-08, STORY-1228 (unité U4, demande de D du 27/11, Q-D-35) — `balance-service` (sources du paquet fiscal, à B :
  D-L8C-1) et `prospera-fiscal-service`, annoncé AVANT le code et la fusion (branches `MNV-1228`) — fusionné : balance #201 `1ae2929`, fiscal #108 `7195615`.** Balance :
  `scripts/referentiels/sources/paquet-fiscal-togo-2026.json` (six références `comptes`, `_meta.revision`, note du
  catalogue), `scripts/referentiels/paquet-fiscal.schema.json` (la clé), `scripts/referentiels/valider-paquet-fiscal.mjs`
  (R9), l'artefact `src/modules/referentiel/assets/paquet-fiscal-togo-2026.json`, `paquet-fiscal-registry.ts`
  (empreinte), `paquet-fiscal-schema.spec.ts` et les tests qui épinglent l'empreinte. Fiscal : la copie du paquet
  (`test/fixtures/paquet-fiscal/paquet-fiscal-togo-2026.json`) et `src/domain/obligations/catalogue.ts` (C) ; aucun
  fichier de D, aucune signature de classe instanciée par `DepotsModule` ne change. Aucune migration. Accord de B par
  message avant de pousser dans balance ; PR rebasées sur `origin/dev` juste avant la fusion.

- **2026-12-08, STORY-1227 (unité U2, demande de B du 01/12) — `bilan-service`, annoncé AVANT le code et la fusion
  (branche `MNV-1227`).** Fichiers communs : `scripts/referentiels/build.mjs` (définition de `syscohada-revise@2.5`,
  retrait gardé du compte hors texte 687), `scripts/referentiels/sources/table-de-passage-syscohada-2.5.json` (neuve),
  l'asset `syscohada-revise-2.5.json` (neuf), `referentiel-registry.ts`, `regles-consolidation-registry.ts`, et les
  gardes d'énumération du référentiel. La copie du plan reste à l'octet ; tous les autres paquets aussi. Aucune
  migration. Accord de B par message, sous cinq conditions (fiche, D-1227-7) ; PR rebasée sur `origin/dev` juste avant la
  fusion.

- **2026-12-07, STORY-1225 — `prospera-fiscal-service`, annoncé AVANT la fusion (branche `MNV-1225`).** Fichiers communs :
  le cliché `openapi.json` (deux descriptions : `nonModelisees` de la complétude, `motif` de la trace du livrable) ;
  deux fichiers de test du dépôt (dossier de D) dont seules les attentes suivent le format actif —
  `test/depots-declaration.e2e-spec.ts` (DSF `1.3` → `1.4`, guidage DSF `1.0` → `1.1`) et
  `src/application/depots/rejets-depot.service.spec.ts` (`1.3` → `1.4`). Aucun code du dossier `depots`, aucune
  signature de classe instanciée par `DepotsModule` ne change. PR rebasée sur `origin/dev` juste avant la fusion ; D prévenu.

> Entrées du lot 8 : archivées le 2026-12-07 dans `coordination/journal-groupe-C-archives.md`
> (§ « ⚠ Communs — lot 8 »).

- **2026-12-17, STORY-1285 (poste 2) — `prospera-cabinet-service`, annoncé avant la PR.** Fichiers communs touchés, listés dans le
  corps de la PR : `socle/dossiers/*` (la projection garde `typeEntite`), `domaine/modele-lettre.ts` (la règle
  `verifierModeleDuCabinet`, commune au `PUT` du cabinet et à la console), `modele-de-base/modele-de-base.domaine.ts` (la
  console garde `verrou` et `pourFamilleClient`), `dto/missions.dto.ts`, `schemas/schemas.ts`, `missions.module.ts`,
  `socle/invariants.spec.ts`, manifeste `missions` 0.9.0 et `ORIGINE.json` : **tous aussi touchés par #15 (1240)**, d'où la
  PR empilée sur `MNV-1240` (D-1285-11).

## ⚠ Contrats

**2027-01-01, `bilan` : figement, reprise d'une balance, exercices datés (STORY-1391, 1413, 1422, 1425, 1432, 1436, 1438, 1461, et 1110, 1111).** Sur `dev` : `3a1d386` (#260 → #269, #271, #273, #274, #272).

⛔ **Mise en service, dans cet ordre** : balance #233 et #234 d'abord, puis bilan, **en même temps que l'écran FE-078** (front #212). Une balance plus ancienne refuse `balanceId` : plus aucune liasse ne se figerait. Un écran plus ancien n'envoie pas la confirmation de l'impôt : le figement répondrait 422. Retour arrière : bilan d'abord.

#### ⚠ Ce qui change pour un appelant
- **Un nombre ou un booléen du corps est jugé tel que reçu** (#272) : `"3"`, `""` ou `"non"` répondent 400. Avant, un vide devenait 0 et « non » devenait oui. Les adresses et les formulaires avec fichier ne changent pas.
- **`POST …/bilan/etats/{id}/valider`** accepte un corps, facultatif : `{ confirmationChiffreAffaires?, confirmationImpotNonControle? }`. Refus neufs, en 422 : `CONFIRMATION_CHIFFRE_AFFAIRES_REQUISE` et `_REFUSEE`, `CONFIRMATION_IMPOT_NON_CONTROLE_REQUISE` et `_REFUSEE`, `ETATS_FISCAUX_REFUSES`. Le détail est dans `details.controles`, `details.motif`, `details.reclassements`.
- **Deux chiffres d'affaires différents ne se confirment jamais** : écart, 422 `ETATS_FISCAUX_INCOHERENTS`.
- **409 `REFERENTIEL_VERSION_NON_SERVIE`** sur toutes les routes d'un dossier : le plan comptable de l'année n'est pas servi par cette version de Prospera. Les versions figées se lisent encore.
- **Listes fermées qui s'allongent** : statut d'un reclassement `RETIRED` ; journal `MAPPING_SURCHARGE_RETIREE` et `JEU_BALANCE_REPRISE`.
- **Créer ou recalculer une liasse** avec des soldes différents de ceux de la balance nommée est refusé.

#### Routes neuves (préfixe `/api/v1/dossiers/{dossierId}/bilan`)
| Route | Sert à |
|---|---|
| `GET /etats/{id}/controles-fiscaux` | Ce que le figement déciderait maintenant ; rien n'est enregistré. Balance en panne : 200 et `ILLISIBLE` |
| `POST /etats/{id}/reprendre-balance/apercu` | Les chiffres avant et après, sans rien écrire |
| `POST /etats/{id}/reprendre-balance` | Une liasse en brouillon reprend une autre balance validée du même exercice |
| `POST /mapping-overrides/{id}/retirer` | Un administrateur retire un reclassement validé ; `{ motif }` obligatoire |

#### Champs ajoutés
- Liste des liasses : `exerciceId`, `datesExercice`, `planServi` ; `planServi` aussi dans chaque réponse qui rend une liasse.
- `etatsFiscaux` d'une liasse : `confirmationChiffreAffaires`, `confirmationImpotNonControle`, `raisonSansImpot`, tous facultatifs.
- `POST …/deposer` : `empreinteAccuse`, facultatif ; une autre empreinte que celle de la version répond 409 `EMPREINTE_DIVERGENTE`.
- Reclassements : `motifRetrait`, `retireAt`, `retirePar` (`null` hors retrait).
- Financement : `premierMoisCivil` (plan mensuel), `exercicesSansDate` (suggestions) ; refus 409 `DEMANDE_MODIFIEE_DEPUIS_AJUSTEMENT` au retour à la demande initiale.

#### Ce que chacun doit changer
- **Écrans du cabinet** (A) : régénérer les types ; les écrans FE-078, FE-030, reprise d'une balance et FE-157 attendaient ce contrat.
- **fiscal** : rien à changer au contrat de l'événement de dépôt. #145 et #146 peuvent suivre ce bilan.
- **Autres services** : rien à changer.

**2026-12-31, `balance`, STORY-1477 (PR #245, pas encore sur `dev`) :** aux cahiers, « Ce qui vient de l'année d'avant ». Routes neuves sous
`/api/v1/dossiers/:dossierId/cahiers` : `GET /ouverture`, `GET`, `POST` et `DELETE /reglements`, `GET`, `POST` et `DELETE /reprises-de-regularisations` ; lecture libre,
écriture avec `balance:cahier:saisir`. Ajouts ailleurs : `sens` `REGLEMENT` et `REPRISE_REGULARISATION` au détail d'un compte ; `ENCAISSEMENT`, `PAIEMENT` et l'écart
`REGLEMENT_SANS_MOUVEMENT` au rapprochement ; `details.ouverture` dans `CAHIERS_DEJA_SAISIS`. Rien n'est retiré. Le SHA suivra à la fusion.

**2026-12-31, `balance`, STORY-1451 (PR #244, pas encore sur `dev`) :** chaque geste de balance et du conseil demande son droit ; sans lui, 403 `DROIT_INSUFFISANT`.
**Ordre de mise en service : auth #114, puis l'écran #235, puis balance #244.** Un autre ordre ferme l'Atelier à tout le monde.

**2026-12-31, `bilan` : exigences des banques et financement (STORY-1356, 1357).** Sur `dev` : #252 `04aa7a5`, #254 `f70684b`, #255 `2160c2a`.

#### #252 : une garantie s'écrit à la révision lue (⚠ casse le contrat)
Préfixe : `/api/v1/dossiers/{dossierId}/financements/{financementId}`.

- **`GET`, `POST`, `PUT /garanties`** rendent `revision` (nombre ; 0 pour un dossier d'avant).
- **`POST` et `PUT /garanties`** exigent `revision` dans le corps ; **`DELETE /garanties/{id}`** exige `?revision=`. Il rend toujours 204 : la liste passe à la révision envoyée, plus 1.
- **Refus** : révision absente, vide ou non numérique, 400 ; une autre révision, 409 `CONFLIT_CONCURRENT`, rien n'est écrit.
- **`PUT /banques` et la console des exigences** : même contrôle. Une révision vide, `true` ou `"0x4"` n'est plus prise pour un nombre : 400.
- **Qui est touché** : l'écran des garanties du cabinet (front #166, FE-154), seul appelant, qui envoie déjà la révision. Il fusionne après.

Les deux PR suivantes n'ont que des ajouts : aucun champ retiré ni renommé, aucun droit neuf, aucun refus changé sur une route existante. Tous les champs ajoutés aux réponses sont **obligatoires** : toujours présents, une liste vide plutôt qu'une absence.

#### #254, STORY-1356 : annuler la relecture d'une banque notée par erreur (console)
Préfixe : `/api/v1/admin/referentiels/exigences-bancaires-uemoa`.

- **Route neuve** : `POST /versions/{version}/relecture/annulation`, droit `exigences-bancaires:publier` (il existe déjà). Corps, tout obligatoire : `banque` (code), `saisieLe` (la date lue dans `relectures[]`, renvoyée telle quelle), `motif` (3 à 500 caractères). Réponse 201 : la version.
- **Refus** : 400 champ inconnu ; 403 `DROIT_INSUFFISANT` ou `EMAIL_NOT_VERIFIED` ; 404 `VERSION_INTROUVABLE` ; 422 `EXIGENCES_VALEUR_HORS_LIMITES`. **Deux codes neufs, en 409** : `EXIGENCES_RELECTURE_ABSENTE` (aucune relecture en cours pour cette banque) et `EXIGENCES_RELECTURE_CHANGEE` (une autre l'a remplacée). Rien n'est alors écrit.
- **Champ ajouté** à chaque version rendue, par toutes les routes du préfixe sauf `…/differences` : `relecturesAnnulees[]` = `{ banque, nom, date, origine, saisiePar, saisieLe, motif, annuleePar, annuleeLe }`, des textes. Une relecture annulée n'est plus dans `relectures[]`.

#### #255, STORY-1357 : dire d'où viennent les repères et les décotes
**Console**, même préfixe, toutes les routes sauf `…/differences` :
- `provenances[]` sur `enVigueur`, `programmee`, `brouillon` et la version détaillée (pas sur les lignes de `versions[]`) : `{ chemin: string, version, dateEffet, publieeLe, source: string | null, depart: boolean }`. C'est la dernière version où chaque valeur a changé ; les quatre `null` ensemble : changée dans le brouillon.

**Cabinet**, préfixe `/api/v1/dossiers/{dossierId}/financements/{financementId}` :

| Routes | Champ ajouté | Sens |
|---|---|---|
| `GET`, `PUT /banques` | `versionsIntrouvables: { banqueId: string, version: string }[]` | Les banques à retirer ou à remplacer ; `seuilsRetenus` est `null` dès qu'il y en a une |
| Toutes celles qui rendent `seuilsRetenus` : `/banques`, `/garanties`, `/indicateurs`, `/hypotheses/credibilite`, `/montant-soutenable`, `/projet`, `/questionnaire` (écritures comprises) | `propre: boolean` dans chaque `origine` | Vrai : la banque a fixé la valeur elle-même ; faux : valeur générale de Prospera |
| `GET /garanties/types`, `GET /garanties/suggestions` | `propre: boolean` dans `types[].origine` et `suggestions[].origineDecote` | Le même |
| `/suivi` et ses gestes (`banques[].offreCalculee.assurance`), `GET /suivi/comparatif` (`offres[].assurance`) | `tauxSaisi: boolean` | Vrai : taux saisi par le cabinet, même 0 ; faux : celui de la banque |

- **Codes d'erreur** : aucun neuf.
- **À savoir** : `assurance.tauxAnnuelPct` ne sert que si `estime` est vrai. Avec un montant saisi (`estime: false`), ne jamais écrire « au taux de… ».

#### Ce que chacun doit changer
- **Écrans du cabinet** (`prospera-frontend-expert-comptable`) : rien ne casse à l'exécution. En régénérant `src/types/api/bilan.ts`, ajouter `propre`, `versionsIntrouvables` et `tauxSaisi` aux réponses simulées typées. L'affichage suivra : A s'en charge.
- **Console** (`frontend-admin-panel`) : le bouton d'annulation est dans #45 : le BFF et le service sont sur `dev`, elle peut passer. L'affichage des provenances suivra : A s'en charge. Autres écrans : rien à changer.
- **BFF** (`prospera-admin-panel-service`) : la route d'annulation est déjà sur `dev` (#75). Les champs ajoutés passent tels quels : rien à changer pour #255.
- **Autres services** : rien à changer, aucun ne lit ces routes.
- **Qui lance bilan-service** : l'annulation demande un MongoDB en « replica set » (`?replicaSet=rs0`, déjà dans `.env.example`).

**2026-12-31, STORY-1469 (poste 2), `comptabilite`, `balance`, annonce avant le code :** la clôture passe de SN à SMT, de SMT à SN et vers un exercice aux
cahiers. Dans la vue d'une clôture, `aNouveaux.journal` devient nullable ; champs neufs `passesEnEcritures`, `soldes`, `referentiel`. La correction de tenue gagne
`EXERCICE_PRECEDENT_CLOTURE`. `balance-service` détermine le résultat d'une balance de la comptabilité arrêtée au dernier jour. **B relit ; questions D-1469-3 et D-1469-4 pour B.**

**2026-12-31, STORY-1470 (poste 2), `comptabilite`, `balance`, annonce avant le code :** `POST …/exercices/{e}/tenue/correction` corrige une tenue tant
que rien n'est saisi. `balance` : `PUT …/exercices/{e}/cahiers/gel` et `POST …/cahiers/gel/issue`, et deux refus neufs à la saisie d'un cahier
(`CHANGEMENT_DE_TENUE_EN_COURS`, `EXERCICE_TENU_AU_JOURNAL`). Détail dans la fiche. **B relit ; question D-1470-1 pour B.**

**2026-12-31, STORY-1475 (poste 2), `balance`, `bilan` :** les balances, les lots de cahier, les éléments d'une feuille de justification et les états du bilan
acceptent un corps JSON jusqu'à **2 Mo**, au lieu de 100 Ko. Au-delà : 413 `CORPS_TROP_VOLUMINEUX`. Aucun champ ne change ; rien à faire côté écran.

**2026-12-30, STORY-1289 (poste 2), `dossier-service` :** champ facultatif neuf `lectures: [{ lectureId, typeDocument: STATUTS | CARTE_CFE }]` (10 au plus) sur `POST /dossiers` et `PATCH /dossiers/{id}` ; `dossier-service` émet `document.lecture.validee@1`, une fois par lecture et par organisation. Schéma de STORY-1288 inchangé.

**2026-12-26, STORY-1415 (poste 2), `assurance` :** champs neufs `auteurNom`, `parNom`, `saisiParNom`, `par.nom` (`string | null`) à côté des identifiants d’auteur ; `GET /assurance/polices/{numero}/declaration` inchangé. Configuration neuve `AUTH_JETON_NOMS` (= `NOMS_JETON_ASSURANCE` d’`auth-service`).

**2026-12-26, STORY-1412 (poste 2), `auth-service` :** dix droits `liaison-assureur:*` au catalogue, hors du jeton, lus par `GET /moi/droits` : `assure:consulter`, `assure:reveler`, `identite:consulter`, `echange:consulter`, `ecart:consulter`, `ecart:resoudre`, `envoi:transmettre`, `reglement:transmettre`, `releve:declencher`, `numero:reporter`.

**2026-12-26, STORY-1411 (poste 2), `liaison-assureur` :** `POST /liaison-assureur/echange/{envois,releves,numeros,a-saisir/{id}/saisie}` jugent désormais un droit (403 `DROIT_INSUFFISANT`) : `liaison-assureur:envoi:transmettre`, `:reglement:transmettre` (objet `reglement`), `:releve:declencher`, `:numero:reporter`. Corps et réponses inchangés. À ouvrir dans `auth-service`.

- **2026-12-26, poste 2 — STORY-1409 (`prospera-liaison-assureur-service`, annoncé avant le code ; → `assurance`, `auth-service`, `prospera-app`).** Les routes qui rendent une donnée personnelle jugent un droit ; la projection `assure` exige `liaison-assureur:identite:consulter` (journalisée). Lecture réduite neuve `GET /api/v1/liaison-assureur/echange/declaration/polices/{numeroPolice}` (droit `liaison-assureur:assure:consulter`), que `assurance` doit appeler à la place des trois projections. Fiche : `stories/STORY-1409.md`.
- **2026-12-26, poste 2 — STORY-1407 (`prospera-auth-service`, annoncé avant le code ; → `sinistres`, `assurance`).** Route interne `POST /api/v1/interne/personnes/noms` (`{organisationId, userIds[1..200]}` → `personnes: {id: {prenom, nom} | null}`), secrets `NOMS_JETON_SINISTRES` et `NOMS_JETON_ASSURANCE` ; neuf droits hors jeton ouverts (contact, procès-verbal, dénonciation, livre, états, police). Manifeste `assurance` : `assurance:etat:*` devient `assurance:etats:*`. Fiche : `stories/STORY-1407.md`.
- **2026-12-26, poste 2 — STORY-1404 (`prospera-assurance-service` ; → `prospera-app`, `auth-service`, `liaison-assureur`).** `GET /api/v1/assurance/polices/{numero}/declaration[?date=]`, droit `assurance:police:consulter` ; l’identité se lit à la demande chez `liaison-assureur` (`LIAISON_ASSUREUR_SERVICE_URL`). La recevabilité juge le contrat à la date du sinistre (point `ETAT_DE_LA_POLICE_A_VERIFIER`). Détail : `stories/STORY-1404.md`.
- **2026-12-26, poste 2 — STORY-1400 et 1401 (`prospera-sinistres-service` ; → `prospera-app`, `auth-service`).** 1400 : `branche` posée pour les types `AUTO_*`, `recalculs[].branche` ; au corporel hors automobile, plus de mentions des art. 232 et 235 ni de dénonciation. 1401 : registre et alertes des réclamations enrichis (`reclamant`, `taux`), `files/validation` : `lignes[].aValider`, `parNom` à la décision et aux offres, comité : `victimes`, `presidentNom`, `gestes` ; schémas de réponse OpenAPI. Détail : `stories/STORY-1400.md`, `STORY-1401.md`.
- **2026-12-25, poste 2 — STORY-1396 et 1397 (`prospera-sinistres-service`, annoncé avant le code ; → `prospera-app`).** Déclaration : `delitDeFuite`, `constat`, `constatConteste`, `quiDeclare`, `uniteDuPv` ; refus `CONSTAT_INCOHERENT_AVEC_LA_FUITE` ; `GET /api/v1/sinistres/pieces-demandees` et `…/dossiers/{id}/pieces-demandees` (rapport de police conditionnel) ; files `page` ; `gestes` sur `GET dossiers/{id}` ; `GET /api/v1/sinistres/libelles`.
- **2026-12-25, poste 2 — STORY-1392 (`prospera-sinistres-service`, annoncé avant le code ; → `assurance`, `ged`, `liaison-assureur`, `prospera-app`).** Faits neufs émis : `sinistres.dossier.ouvert@1` (`ouvertLe` ; premier passage à `OUVERT`), `.cloture@1` (`clotureLe` ; statut `CLOTURE` seul, ni refus ni sans suite), `.rouvert@1` (`rouvertLe`, `statutAvant`) ; schémas dans `prospera-plateforme`. `dossier.changed@1` gagne `compagnieAdverse?` et `carteBrune?: {pays, bureau?}` (compatibles). Route neuve `POST /sinistres/dossiers/{id}/adverse` (droit `sinistres:dossier:instruire`) ; `declaration.carteBrune` à la déclaration.
- **2026-12-25, poste 2 — STORY-1367 (`prospera-assurance-service`, les états T1 et T2 ; annoncé avant le code ; → `prospera-app`, `auth-service`).** Routes `GET /api/v1/assurance/etats/{t1,t2}[/export]?trimestre=AAAA-Tn` et `…/etats/productions` ; droits `assurance:etats:consulter` et `:exporter` ; consomme `sinistres.dossier.changed@1` dans un groupe neuf `assurance.etats-dossier` (contrat inchangé) ; réglage neuf `AUTH_SERVICE_URL`.
- **2026-12-25, poste 2 — STORY-1369 (`prospera-sinistres-service`, la notification numérique ; annoncé avant le code ; → `prospera-app`, `auth-service`, 1296/1297).** Routes `GET` et `POST /api/v1/sinistres/dossiers/{id}/denonciation` ; droit `sinistres:denonciation:recevoir` ; offre : état `DENONCEE`, champ `denonciations` ; paramètre `offre` `2026.2`. Fiche : `stories/STORY-1369.md`.
- **2026-12-25, poste 2 — STORY-1368 (`prospera-sinistres-service`, le procès-verbal ; annoncé avant le code ; → `prospera-app`, `auth-service`).** Routes `GET` et `POST /api/v1/sinistres/dossiers/{id}/proces-verbal`, `POST …/proces-verbal/relance`, `POST …/proces-verbal/a-corriger` ; droit neuf `sinistres:proces-verbal:suivre` ; champ `procesVerbal` du dossier. Au corporel automobile, le PV ne bloque plus la complétude du dossier. Aucun fait Kafka neuf.

- **2026-12-25, PRA-101 — la recherche unique (`prospera-app` #11, poste 2 ; → `sinistres`, B).** Consomme `GET sinistres/recherche` (tous les filtres), `sinistres/gestionnaires`, `journal/mon-historique`, `/moi/droits`. Aucune route neuve. Demandes à `sinistres-service` : assuré, date de survenance, immatriculation, libellé de la dernière action et total des pièces dans la ligne de résultat ; noms à côté des identifiants ; numéro, assuré et statut dans « mon historique » (journal du poste 2). Coque : descripteur `rechercheGlobale` (bouton et « / »). Fiche : `frontend-stories/PRA-101.md`. — poste 2
- **2026-12-25, poste 2 — STORY-1366 (sinistres, registre des sinistres)** : `GET /api/v1/sinistres/livre?exercice=|mois=` et `…/export` ; droits `sinistres:livre:consulter` et `:exporter` au manifeste (`auth-service` à suivre) ; numéro `AAAA-NNNNNN` par exercice de survenance ; payé, frais, recours, actions en justice `NON_DISPONIBLE`. Fiche : `stories/STORY-1366.md`.
- **2026-12-25, poste 2 — STORY-1365 (sinistres, victimes)** : `POST …/dossiers/{id}/victimes` (qualité conducteur, passager, piéton) ; vue `victimes[]` et `protectionDesVictimes` ; `409 REFUS_INOPPOSABLE_A_LA_VICTIME` / `QUALITE_DE_VICTIME_ABSENTE` sur la garantie et les transitions 4, 13, 24 ; `causeDeLaReduction` exigée quand la validation ou l'offre baisse le montant d'un corporel automobile (`400 CAUSE_DE_LA_REDUCTION_ABSENTE`, `409 REDUCTION_INOPPOSABLE_A_LA_VICTIME`) ; réserve `RECOURS_CONTRE_L_ASSURE_A_EXAMINER`. Aucun fait, aucun droit neuf. Fiche : `stories/STORY-1365.md`.

- **2026-12-25, STORY-1350 — le dossier BLOQUE (`prospera-sinistres-service`, poste 2, annoncé avant le code ; → C (1296, 1297, 1311, 1298), `prospera-app`).** Le dossier reçoit `signauxBloquants: ['CONTROLE_INTERNE']` et les constats `REVUE_ECARTE`, `REVUE_CONFIRME`, `AVIS_AUD_REQUIS`, `CONSERVATION_LONGUE` (commande système chaînée) ; les transitions 31 à 36 retirent les trois premiers ; vue `suspension` ; route `POST …/fraude/revues/{dossierId}/escalade` ; refus `MOT_INTERDIT`. Table des transitions intacte, aucun droit neuf, aucun fait neuf. Fiche : `stories/STORY-1350.md`. — poste 2
- **2026-12-25, STORY-1349 — la revue humaine de la fraude (`prospera-sinistres-service`, poste 2, annoncé avant le code ; → 1350, `prospera-app`).** Routes `/api/v1/sinistres/fraude/revues…` (file, détail, prise, avis, conclusion) ; collection `sinistres_revues_de_fraude` ; écran `REVUE_FRAUDE` ; indicateur `REVUES_DE_FRAUDE` au cockpit ; test `REVUE_BLOCAGES` au plan. Droits existants seulement (rien dans `auth-service`), aucun fait Kafka, rien au dossier, table des transitions intacte. Fiche : `stories/STORY-1349.md`. — poste 2
- **2026-12-25, STORY-1364 — les délais CIMA 004/2021 (`prospera-sinistres-service`, poste 2, annoncé avant le code ; → 1368, `prospera-app`).** Référentiel des échéances et paramètres des délais légaux `2026.2` (date d'effet = réglage `SINISTRES_DATE_EFFET_CIMA_2021`, défaut 01/08/2023, à confirmer par un juriste) ; ligne neuve `OFFRE_DECES_PIECES` au chronomètre ; dossiers ouverts recalculés au démarrage (`recalculs[]`, audit `RECALCULER_ECHEANCES`, `dossier.changed@1` avec `versionEcheances` = `2026.2`). Aucune route ni fait neuf, table des transitions intacte. Fiche : `stories/STORY-1364.md`. — poste 2
- **2026-12-25, PRA-100 — le module d’écran `sinistres` (`prospera-app` #10, poste 2 ; → `sinistres`, B).** Consomme `files/:file`, `pilotage/cockpit`, `reclamations/alertes`, `expertises/missions`, `/moi/droits`. Aucune route neuve (pas de `mon-poste`). Demandes à `sinistres-service` : schémas de réponse dans l’OpenAPI ; noms à côté des identifiants (gestionnaire, auteur du dernier acte) ; montant et assuré dans les lignes de file ; échéancier des délais ; tension par gestionnaire ; dossiers suspendus avec provision ; historique mensuel des entrées et sorties. À B : `prospera-sinistres-service` au `docker-compose` racine.
- **2026-12-25, STORY-1348 — signaux et score de fraude (`prospera-sinistres-service`, poste 2, annoncé avant le code ; → 1349, 1350, `prospera-app`).** Quatre routes sous `/api/v1/sinistres/fraude/…` (deux lectures au manifeste, recalcul, publication des paramètres par `DG`/`DT`) ; trois collections `sinistres_fraude_*` ; file BullMQ `sinistres-fraude` ; écran `FRAUDE` au journal ; `GET /api/v1/assurance/polices/{numero}` lu avec le jeton de l'agent. **Aucun effet sur le dossier** (`signauxBloquants` non écrit), aucun fait Kafka, table des transitions intacte. Fiche : `stories/STORY-1348.md`. — poste 2
- **2026-12-24, STORY-1347 — le dossier prêt pour la CRCA (`prospera-sinistres-service`, poste 2, annoncé avant le code ; → 1348, `ged`, `assurance`, `prospera-app`).** Deux lectures sous `/api/v1/sinistres/crca/…` (`completude`, `export` en ZIP), rôles `AUD` et `DT`, inscrites au manifeste ; deux écrans au journal des consultations. Aucune collection, aucun fait Kafka, table des transitions intacte. Fiche : `stories/STORY-1347.md`. — poste 2
- **2026-12-24, STORY-1346 — le plan de contrôle interne (`prospera-sinistres-service`, poste 2, annoncé avant le code ; → 1347, 1349, `dashboard`, `prospera-app`).** Douze routes sous `/api/v1/sinistres/controle/…` (sept lectures au manifeste, cinq écritures), quatre collections neuves `sinistres_controle_*`, un index `organisation, le` sur la piste d'audit, deux écrans au journal des consultations. Aucun fait Kafka, table des transitions intacte ; `derniersEcritsDesAgents` ne compte plus les écritures du système. Fiche : `stories/STORY-1346.md`. — poste 2
- **2026-12-24, STORY-1345 — le cockpit des sinistres (`prospera-sinistres-service`, poste 2, annoncé avant le code ; → 1346, 1349, `dashboard`, `prospera-app`).** Trois routes `GET /api/v1/sinistres/pilotage/…` en lecture seule (`cockpit`, `indicateurs/{code}/lignes`, `indicateurs/{code}/export`), calculées à la lecture, aucune collection, aucun fait, table des transitions et `dossiers/` intacts. Deux corrections dans `files/` : `REGLE` entre dans les files de silence, et les gestes de « à valider » comptent le cumul anti-fractionnement. Fiche : `stories/STORY-1345.md`. — poste 2
- **2026-12-24, STORY-1326 — les réclamations des assurés (`prospera-sinistres-service`, poste 2, annoncé avant le code ; → B pour l'envoi).** Routes neuves `/api/v1/sinistres/dossiers/{id}/reclamations` (saisir, lire, `accuse`, `reponse`, `cloture`, `traitant`) et `/api/v1/sinistres/reclamations` (registre, `alertes` pour `RESP` et `DG`, `plan-action` pour `RESP`, `DG`, `AUD`). Collection `sinistres_reclamations` ; rien n'est écrit au dossier ; aucun fait publié. Fiche `stories/STORY-1326.md`.

- **2026-12-24, STORY-1340 — l'export comptable des provisions et des cessions (`prospera-assurance-service`, annoncé avant le code ; poste 2).** Routes neuves `/api/v1/assurance/export-comptable` : `POST /` `{du, au}` (`CPT`), `GET /`, `GET /:numero`, `GET /:numero/csv`, `GET table`, `POST table` (`CPT`) ; lecture `CPT`, `DT`, `DG`, `AUD`. Collections `assurance_compta_exports|export_lignes|tables`. Propositions de mouvements, jamais une écriture ; une clé d'origine sort une seule fois ; débits = crédits. Aucun fait neuf, rien de `paiement` (les règlements s'exportent par lui, AD-11). Fiche : `stories/STORY-1340.md`. — poste 2
- **2026-12-24, STORY-1339 — l'état des provisions (PSAP) à une date d'arrêté (`prospera-assurance-service`, poste 2 ; → `sinistres`).** Routes neuves `/api/v1/assurance/psap/` : `GET etat?arrete=`, `GET export?arrete=` (CSV), `POST ibnr` (`DT`, `CPT`), `GET ibnr?arrete=` ; lecture `DT`, `DG`, `CPT`, `AUD`. Collection `assurance_psap_ibnr` (ajout seul) ; `assurance_dossiers_contexte` gagne `volet` et `statut`. Aucun fait neuf. **Demande à `sinistres`** : le motif `RISQUE_PENALITE` dans l'énumération de `sinistres.provision.revisee` (additif). Fiche : `stories/STORY-1339.md`. — poste 2

- **2026-12-24, STORY-1338 — la clé de coassurance et la charge nette (`prospera-assurance-service`, annoncé avant le code ; poste 2 ; → `sinistres` et B).** Routes neuves `/api/v1/assurance/coassurance/` : `POST cles` (`RESP`, `DT`, pièce justificative obligatoire, somme 100 %), `GET cles/{numeroPolice}`, `POST dossiers/{reference}/rattachement` (`RESP`, `DT`), `GET dossiers/{reference}/charge-nette`. Collections `assurance_coassurance_cles` et `assurance_coassurance_rattachements` (ajout seul) ; le mouvement de cession de 1337 gagne `coassurance` et le statut `COASSURANCE_ILLISIBLE` : la cession porte sur la part de la compagnie après la clé, `brut = partCoassureurs + cedee + retenue`. Aucun fait neuf. **Demande à `sinistres`** : porter le numéro de police du LC dans `sinistres.dossier.changed` (aujourd'hui le rattachement dossier → police est un acte du `RESP`/`DT`). **Demande à B** : informer les coassureurs à l'ouverture (FR-191) en lisant `GET …/cles/{numeroPolice}`. La part des coassureurs sur les règlements attend `paiement`. Fiche : `stories/STORY-1338.md`. — poste 2

- **2026-12-24, STORY-1337 — les traités de réassurance et la cession de chaque dossier (`prospera-assurance-service`, annoncé avant le code ; poste 2 ; → B pour l'envoi de l'avis).** Routes neuves `/api/v1/assurance/reassurance/` : `POST traites` (`DT`, `DG`), `GET traites`, `GET traites/{cle}`, `POST traites/demo`, `GET dossiers/{reference}/cession`, `GET avis`. Collections `assurance_reassurance_traites|cessions|avis` et `assurance_dossiers_contexte` ; la cession est un mouvement (ajout seul) recalculé à chaque mouvement de provision effectif, dans sa transaction ; `sinistres.dossier.changed@1` est consommé pour la branche et la date de survenance ; aucun fait neuf. Demande à B : envoyer l'avis « à aviser » au réassureur (notification). 1338 à 1340 lisent la forme du mouvement de cession (fiche). Fiche : `stories/STORY-1337.md`. — poste 2

- **2026-12-24, STORY-1322 — l'index `sinistres_recherche` et la recherche unique (`prospera-sinistres-service`, poste 2, annoncé avant le code ; → 1323 → 1326).** `GET /api/v1/sinistres/recherche?q&roleExerce&limite` (déjà au manifeste), `POST …/recherche/reconstruction` (`ADMIN`, idempotent). Collection `sinistres_recherche` (mots, identifiants, index aveugles `telephones[]` et `pieces[]` par `champs-sensibles`, volet, statut, nœud, gestionnaire, pièces manquantes, hors délai pour 1323), écrite **au seul point `inserer`/`remplacer` de la transaction du dépôt** (tout écrivain futur du dossier l'alimente sans y penser). Aucun fait neuf. La police du LC n'est pas lisible dans `sinistres` : ligne `POLICE_LC` au modèle, non alimentée (Q-PO-1322-1, défaut appliqué). Fiche : `stories/STORY-1322.md`. — poste 2

- **2026-12-24, STORY-1325 — la fiche « répondre pendant l'appel » (`prospera-sinistres-service`, poste 2 ; annoncé avec la PR, et non avant).** `GET …/dossiers/{id}/fiche`, `…/fiche/impression`, `…/telephone` (`ACC`, `GEST`, `GREC`, `RESP`, `CPT`). ⚠ **Contrat changé** : `declaration.telephone` disparaît des vues du dossier (`telephoneMasque`), `santeMasquee` apparaît, circonstances, gravité et victime d'un corporel absentes pour qui ne lit pas la santé. Aucun fait, aucun consommateur ajouté.
- **2026-12-24, STORY-1324 — le journal des consultations (`prospera-sinistres-service`, poste 2, annoncé avant le code ; → 1325).** `GET /api/v1/sinistres/journal` (`AUD`), `…/journal/mon-historique` (tout agent), `…/journal/export` (JSON/CSV, `AUD`), `…/journal/integrite` (`AUD`) ; `PUT|PATCH|DELETE …/journal/{id}` refusés à tous (`JOURNAL_IMMUABLE`) et tracés ; `GET …/dossiers/{id}?depuis=RECHERCHE`. Collection `sinistres_journal` (ajout seul, une chaîne par agent), aucun fait, aucune donnée de santé dans une ligne (codes de catégories seulement). Toute lecture de dossier écrit une ligne ; **pas de trace, pas de donnée** (503 `JOURNAL_INDISPONIBLE`). Fiche `stories/STORY-1324.md`.

- **2026-12-24, STORY-1323 — les filtres cumulables, le regroupement sous la police, la ligne de résultat et la mesure de volume (`prospera-sinistres-service`, poste 2, annoncé avant le code ; → 1324).** `GET /api/v1/sinistres/recherche` gagne `volet`, `statuts`, `gestionnaireId`, `sansGestionnaire`, `piecesManquantes`, `horsDelai`, `chequeARemettre` (ET ; la saisie de 3 caractères reste obligatoire) ; la réponse gagne `filtres`, `groupes` (sous la police) et, par ligne, `origineLibelle`, `etape` (statut + phase), `derniereAction` (date, auteur), `piecesManquantes`, `prochainTermeLe`, `horsDelai`, `cotePhysique` (affichée, jamais cherchée). « Chèque à remettre » = le statut `CHEQUE_A_REMETTRE` déjà au dossier : **rien n'est lu ni écrit au paiement**. Refus neufs : `FILTRE_INVALIDE`, `FILTRES_INCOMPATIBLES`. Index `sinistres_recherche` en version `2026.2` (`policeLibelle`, `derniereActionPar`, `cotePhysique`), réécrit par la reconstruction de 1322. Aucun fait, manifeste inchangé. Script de mesure `scripts/mesure/mesure-recherche.ts` (50 000 dossiers, 95e centile). Fiche : `stories/STORY-1323.md`. — poste 2

- **2026-12-24, STORY-1320 — les échéances de la paie et le jour ouvrable (`prospera-fiscal-service` ; → B pour STORY-1318, → D).** Le contrat
  de 1319 ne change pas de forme. La retenue d'IRPP se reporte au jour ouvrable (LPF Art. 5 et 19) ; les cotisations sociales gardent la date
  du texte, le 15, même un samedi ou un jour férié. Champ ajouté sur l'obligation : `reportJourNonOuvrable`
  `{ applicable, articles, motif, statut }`, `null` pour une obligation du catalogue. Paquets `fiscal-tg-entreprise@2024.2`, `@2025.2`,
  `@2026.3` (surcouches inchangées) : à déposer et à octroyer. Fiche : `stories/STORY-1320.md`.

- **2026-12-24, STORY-1319 — les échéances d'un dossier sur un mois (`prospera-fiscal-service`, annoncé avant le code ; → B pour STORY-1318).**
  Route neuve `GET /api/v1/dossiers/{dossierId}/obligations/echeances?echeanceDu&echeanceAu` (62 jours au plus), au jeton du membre, mêmes
  gardes que `obligations/calendrier`. Rend `lignes[]` avec la date à montrer déjà calculée, `sansDate {nombre, lignes}`, `ecartees`, `complet`,
  et `etabli.{fiscal,social}.etat` : `ETABLI`, `A_CONFIRMER`, `NON_ETABLI`, avec des motifs nommés par année et par mois de paie.
  Dossier inconnu, d'ailleurs, hors portée, archivé ou pas encore projeté : **404 `DOSSIER_INTROUVABLE`**, jamais une liste vide.
  Rien d'existant ne change. Les calculs faits avant cette story rendent `A_CONFIRMER` jusqu'à la dérivation suivante. Fiche et exemples :
  `stories/STORY-1319.md`.

- **2026-12-23, STORY-1311 — la table des transitions `2026.3` (`prospera-sinistres-service`, annoncé avant le code).** Tout
  nouveau dossier s'ouvre sous `2026.3` ; `2026.1` et `2026.2` restent, inchangées, pour les dossiers déjà ouverts. Ligne
  neuve **`14b`** (route unique, champ `ordre` de la 14) : `EN_VALIDATION → ORDRE_EMIS`, `ACC`, conditions
  `VALIDATION_ACQUISE`, `ACCORD_ENREGISTRE`, `MONTANT_VALIDE`, `SEPARATION_DES_TACHES`, `AUCUN_SIGNAL_BLOQUANT` : après un
  rejet (19) et une revalidation (10a) au plus égale à l'accepté, l'accord rangé fait naître un nouvel ordre sans nouvelle
  offre (raisons de refus neuves `AUCUN_ORDRE_REJETE`, `NOUVELLE_OFFRE_REQUISE`). Paramètre de séparation `2026.2`
  (`14b` → `ENREGISTRER_ACCORD`). `…/liberation` et `…/quittance` (`SIGNER`) refusent `SEPARATION_DES_TACHES` (cumul 15)
  sur un ordre électronique : qui signe ne libère pas, qui libère ne signe pas. Vue : `reglements.ordres[].reprise?`.
  **Aucun fait neuf, manifeste inchangé.** Pour les écrans (A) : la 14b apparaît dans `transitionsPossibles` de `ACC` en
  `EN_VALIDATION`. Fiche : `stories/STORY-1311.md`.
- **2026-12-23, FE-145 — `prospera-paie-service`, annoncé AVANT la fusion.** Une lecture neuve, demandée par A pour FE-167 :
  `GET /api/v1/paie/dossiers/{dossierId}/salaries/telephones` (`paie:salarie:gerer`, portée du dossier, `no-store`, un geste
  tracé par numéro servi, sans valeur) → `{ salaries: [{ salarieId, prenoms, nom, telephone | null }] }`, les salariés en poste
  aujourd'hui. Manifeste `paie` **0.4.0 → 0.5.0** (cette lecture à `routesLectureSeule`), aucun droit ni fait neuf ; sha256 LF
  `6d9e37a3469f361350f8d4d9cb777d19643128968ed90deab18860d6c55fd256`. Le service versionne désormais son `openapi.json` et décrit
  toutes les réponses de la paie. Même PR : `PUT /salaries/{id}` garde un numéro masqué absent du corps (`null` l'efface),
  `PUT|DELETE /salaries/{id}/sortie` (corriger, annuler), `par` sur la DRC produite et ses dépôts, réserves de la DRC en libellés,
  référentiel social 2026.3 (mêmes valeurs, textes relus), et `GET …/periodes` dit pour chaque mois clôturé où en est sa déclaration
  CNSS (`declarationCnss` : état, échéance, retard). Fiche : `frontend-stories/FE-145.md`, « Contrat réel ».

- **2026-12-22, STORY-1297 — la quittance et le chèque (`prospera-sinistres-service`, annoncé avant le code).** Deux faits publiés
  pour la première fois (déjà au manifeste `sinistres`, aucun changement de manifeste) : `sinistres.quittance.changed@1` (état
  absolu de la quittance : numéro `QUI-AAAA-NNNNN-RR-TT`, état `PRETE | EDITEE | SIGNEE | REMISE | ANNULEE`, `ordreId`, moyen,
  banque, numéro et état du chèque) et `sinistres.remise.constatee@1` (ordre, tentative, banque, numéro, montant, auteur,
  date ; jamais l'identité du retirant). Transitions (route unique, table `2026.2` inchangée) : 17 gagne `cheque`, 20 `remise`,
  21 `opposition` ; le statut écrit est le statut **dérivé** des règlements (AD-4). Écriture neuve :
  `POST …/dossiers/{id}/reglements/{ordreId}/quittance` (`ACC`, `GEST`, `CPT` : éditer, signer). La libération d'un ordre
  électronique exige la quittance signée. → D : `paiement` consomme `sinistres.remise.constatee@1`. Fiche : `stories/STORY-1297.md`.

- **2026-12-22, clause C11 du score de santé du dossier (STORY-1273) — `manifestes/comptabilite.manifest.ts` 0.28.0 → 0.29.0, documentation seule (PR #1707).**
  `ia.capacites` gagne `dossier/sante@1` (le score de santé du dossier client, note expliquée, variables fermées, jamais bloquante ; portée `DOSSIER`, écran FE-182) et `ia.finalites` gagne `sante-dossier` (finalité demandée par B le 22/12, pas `sante` seul). L'en-tête du manifeste énumère la capacité. Aucune route, aucun droit, aucun fait publié neuf. Orthographe vérifiée sur `prospera-plateforme` `origin/dev` `268f9ff` (`contrats/ia/packs/cabinet.pack.json`, pack 2026.8, ligne `BIENTOT`, module `comptabilite`). sha256 : `comptabilite` `956a37b763789befa0290e603b456d4542b9939669386b8a44e03bc05cec9c07`. **→ B** : voir « Demandes aux autres groupes ».

- **2026-12-22, STORY-1296 — l'ordre de règlement (`prospera-sinistres-service`, annoncé avant le code).** Quatre faits publiés
  pour la première fois (déjà au manifeste `sinistres`, aucun changement de manifeste) : `sinistres.reglement.ordonne@1` (un par
  ordre : `ordreId` `REG-AAAA-NNNNN-RR` stable, `empreinteOrdre`, nature, bénéficiaire nom et qualité, montant, devise, moyen,
  `libere`, `valideJusqua?`, `ordonnePar`, `accordEnregistrePar`, `valideePar`), `sinistres.reglement.libere@1` (`valideJusqua`,
  24 h), `sinistres.reglement.annule@1` (cause codée, jamais le motif écrit), `sinistres.ordre.suspendu@1` (absolu, motif codé).
  Jamais de champ de santé ni de date d'éligibilité (`paiement` ne calcule aucun délai). Transitions : 14 gagne `ordre`, 19 gagne
  `rejet.ordreId` ; deux POST neufs (`…/reglements/{ordreId}/liberation`, `…/suspension`) ; la vue du dossier gagne `reglements`.
  Schémas écrits dans `contrat/schemas/` du service, **à publier dans `prospera-plateforme` `contrats/assurance/sinistres/`
  à l'intégration** (auteur : groupe C). Consommateur attendu : `paiement` (→ D, voir « Demandes aux autres groupes »).

- **2026-12-22, clause C11 de la rédaction sourcée (STORY-1272) — `manifestes/missions.manifest.ts` 0.10.0 → 0.11.0, documentation seule (PR #1701).**
  Première clause `ia` de `missions` : `cabinet/redaction-sourcee@1` (lettre de mission, courrier au client, note à l'OTR, relance d'honoraires), portée `DOSSIER`, finalité `redaction-sourcee` (finalité = code de la capacité, demandée ainsi par B le 22/12). Proposition, jamais appliquée seule : `missions` la rejoue contre sa règle commune (`verifierModeleDuCabinet`, segment verrouillé, `LETTRE_VARIABLE_MANQUANTE`). L'en-tête du manifeste gagne la ligne C11 ; aucune route, aucun droit, aucun fait publié neuf. Orthographe vérifiée sur `prospera-plateforme` `origin/dev` (`contrats/ia/packs/cabinet.pack.json`, pack 2026.6, ligne `BIENTOT`, module `missions`). sha256 : `missions` `3d4cf590dd2bf442ae495396ac97efd73708872000a46ffc743fda8213a80387`. **→ B** : voir « Demandes aux autres groupes ».

- **2026-12-21, clauses C11 des six autres capacités d'IA du pack cabinet (STORY-1250 à 1254) — `manifestes/comptabilite.manifest.ts` 0.27.0 → 0.28.0, `manifestes/balance.manifest.ts` 1.5.0 → 1.6.0, `manifestes/bilan.manifest.ts` 1.0.0 → 1.1.0, documentation seule (PR #1697).**
  Ordre de l'utilisateur du 21/12 : déclarer maintenant les six lignes BIENTOT restantes, sans attendre que les modules appellent la capacité. `comptabilite` :
  `ia.capacites` gagne `cabinet/tresorerie-13-semaines@1` (1252) et `cabinet/impact-mesure@1` (1253), de portée `ORGANISATION` (associé seul, `TENANT_ADMIN`),
  finalités `tresorerie-13-semaines` et `impact-mesure`. `balance` : première clause `ia`, `balance/controle-explique@1` (1251), `balance/rattachement@1` et
  `balance/rattachement-recalcule@1` (1250), finalités `controle-explique`, `rattachement`, `rattachement-recalcule` ; la suggestion de compte reste une règle déterministe.
  `bilan` : première clause `ia`, `bilan/langage-clair@1` (1254), finalité `langage-clair` ; les états et le prévisionnel restent déterministes. L'en-tête C11
  « sans objet » est corrigé dans `balance` et `bilan`. Propositions, jamais opposables ; aucune route, aucun droit, aucun fait publié neuf. Orthographe des
  capacités vérifiée sur `prospera-plateforme` `dev` (`contrats/ia/packs/cabinet.pack.json`) et les fiches de `prospera-ia-service` `dev` ; finalités = le code de la
  capacité (même règle que `imputation`, `lettrage`, `controle-fiscal`). sha256 : `comptabilite` `f4ccd17fc4f09cf617283dc0a7556752e3ad2d31d6d5fe258d4dadd6fc6d0d3e`, `balance` `4db24ffec19230aa100e3f686f9509ba1b330e9d84ad720b22382fa1d538ff41`, `bilan` `d0567e25c01721fa6dd19478d29055bf2194fb9822f45ec5a951e7dde0934b6f`. **→ B** : voir « Demandes aux autres groupes ».

- **2026-12-21, clauses C11 des capacités d'IA de B (STORY-1271, 1276, 1277) — `manifestes/comptabilite.manifest.ts` 0.26.0 → 0.27.0 et `manifestes/declarations.manifest.ts` 1.1.0 → 1.2.0, documentation seule (PR #1696).**
  `comptabilite` : `ia.capacites` gagne `piece/lecture@1` (la lecture d'une pièce que l'OCR ne lit pas, appelée par `document-service`, D, 1207),
  `ia.finalites` gagne `lecture-pieces`. `declarations` : première clause `ia`, `fiscal/controle-fiscal@1` et `fiscal/optimisation-fiscale@1`,
  finalités `controle-fiscal` et `optimisation-fiscale` ; l'en-tête C11 n'est plus « sans objet » (propositions, jamais opposables ; le calcul
  opposable reste déterministe, NFR-F03). Aucune route, aucun droit, aucun fait publié neuf. Orthographe vérifiée sur `prospera-plateforme`
  `dev` (`contrats/ia/packs/cabinet.pack.json`, `proposition.schema.json`). **→ B** : voir « Demandes aux autres groupes ».

- **2026-12-21, STORY-1263, correctif Q-PO-1263-7 (Fable : CHANGÉE) — `bilan-service` (module `ebnl`), annoncé AVANT le code.**
  **Refus neuf** : `POST /api/v1/dossiers/{dossierId}/ebnl/bailleurs` et `PATCH …/bailleurs/{id}` avec un `suffixe` fait uniquement de
  zéros (`0`, `00`, `000`, `0000`) → `422 BAILLEUR_INVALIDE`, `details: [{ champ: "suffixe", code: "SUFFIXE_FORME", raison }]` (code déjà
  publié, cas neuf). **Lecture** : `GET …/par-bailleur` ne nomme plus dans `suffixesNonDeclares` un suffixe non déclaré fait de zéros
  (`521100` = `5211` + `00`, compte complété) ; la ligne reste dans `nonAffecte` (bailleurs + non affecté = combiné inchangé) ; tout autre
  suffixe non déclaré (`521199`) reste nommé. Forme des réponses inchangée ; `balance-service` et `decomposerCompte` inchangés. **→ A (FE-189,
  porté par C)** : l'écran du registre montre `SUFFIXE_FORME` sous le champ suffixe pour `00` aussi (raison du service) ; l'avertissement
  « suffixes non déclarés » n'affiche plus `00`. **→ B** : aucune demande. Fiche : `stories/STORY-1263.md`.
- **2026-12-20, STORY-1295 (poste 2) — `sinistres` : l'accord enregistré, la contre-proposition, le refus qui mène au litige, les relances d'une offre sans réponse, annoncés avant la PR.**
  **Écritures neuves** : `POST /api/v1/sinistres/dossiers/{id}/offre/accord` (`ACC` seul ; pièce signée + SHA-256, identité du signataire, empreinte de l'offre signée, date de signature ; double enregistrement par deux agents au-dessus de 3 000 000 FCFA ; séparation des tâches, nouvel acte `ENREGISTRER_ACCORD`) ; `POST …/offre/retour` (`ACC`, `GEST`, `RESP` ; pli retourné). **Transitions 15 et 16** (route unique) : champ neuf `reponse { montantDemande?, contreExpertiseDemandee?, recueLe? }` ; faits calculés `CONTRE_PROPOSITION_ENREGISTREE`, `REFUS_ENREGISTRE`, `OFFRE_SANS_REPONSE` (27). **Lecture** : `GET …/offre` gagne `suivi` (aucune route de lecture neuve, manifeste inchangé).
  **Ce que 1296 lira** (l'ordre n'est PAS codé ici) : `offre.accord.complet`, `empreinteOffre`, `eligibleLe` (signature + 15 jours au corporel), `conclusionLe`, `enregistrements[].par`, constat `ACCORD_ENREGISTRE` (la transition 14 reste intacte). **Aucun fait Kafka neuf**, table `2026.2` inchangée. Fiche : `stories/STORY-1295.md`.
- **2026-12-19, STORY-1294 (poste 2) — `sinistres` : les délais légaux du corporel et la pénalité de 5 % par mois, annoncés avant la PR.**
  **Écritures neuves** (jamais en lecture seule) : `POST /api/v1/sinistres/dossiers/{id}/delais-legaux/faits` (`GEST`, `GREC`, `RESP` ; `fait` = `DECES` | `CONSOLIDATION_CONNUE` | `AVIS_RECU` | `DEMANDE_MOTIVEE_RECUE` | `REPONSE_DEMANDE_MOTIVEE_ENVOYEE`, `le`, `demandeRang?`, `motif?` ; un fait unique ne se ressaisit que par rectification motivée du `RESP` ; refus `DELAIS_LEGAUX_NON_APPLICABLES`, `FAIT_DEJA_ENREGISTRE`, `DATE_FUTURE`, `DATE_ANTERIEURE_A_L_ACCIDENT`, `DATE_ANTERIEURE_A_LA_DEMANDE`, `DEMANDE_INCONNUE`, `MOTIF_ECRIT`) et `POST …/delais-legaux/penalite/reduction` (`RESP`, `DG` ; `echeance`, `mode` `ANNULATION` | `REDUCTION`, `pourcentageRetenu`, `cause` `CIRCONSTANCES_NON_IMPUTABLES`, `motif` écrit ; refus `PENALITE_SANS_OBJET`, `POURCENTAGE_INVALIDE`, `MOTIF_ECRIT`).
  **Lecture neuve** (lecture seule au manifeste) : `GET …/dossiers/{id}/delais-legaux` → chronomètre légal calculé à l'instant (offre 12 mois, décès 8 mois, provisionnelle 6 mois, définitive après consolidation 6 mois, réponse à la demande motivée 30 jours ; suspensions art. 247 et 249-250 automatiques, saisies de 989 comprises, terme de base conservé ; état `EN_COURS`, `PROCHE`, `DEPASSEE`, `RESPECTEE`, `TARDIVE`), pénalité 5 % par mois entamé exposée (montant, base, période, source art. 233, libellé « estimation, base non validée »), jamais payée ; un dossier hors corporel automobile répond `applicable: false` avec ses seuls délais internes.
  **Données** : `Dossier.delaisLegaux { faits[], reductions[] }` (Mixed, ajout seul) ; **aucun fait Kafka neuf**, table des transitions inchangée (`2026.2`) ; à l'envoi de l'offre (10b) l'échéancier de 989 reçoit `OFFRE_PROVISIONNELLE_ENVOYEE` ou `OFFRE_DEFINITIVE_ENVOYEE`. **Aucune écriture de paiement, aucune provision** : la ligne « risque de pénalité » de la provision attend la validation de la base par le juriste (J-12). **Demande → B** : l'alerte « échéance légale proche ou dépassée » se lit sur `GET …/delais-legaux` et sur les jalons de 989. Fiche : `stories/STORY-1294.md`.
- **2026-12-19, STORY-1293 (poste 2) — `sinistres` : l'offre définitive ou provisionnelle, envoyée sous 48 heures ouvrées, annoncée avant la PR.**
  **Écriture neuve** : `POST /api/v1/sinistres/dossiers/{id}/offre` (`GEST`, `RESP` ; `nature` `DEFINITIVE` | `PROVISIONNELLE` (corporel seul, postes établis) | `PARTIELLE` (hors corporel, part contestée) ; montant proposé = montant validé, écart motivé ; bénéficiaire, postes, tiers payeurs ; refus `VALIDATION_ACQUISE`, `OFFRE_HORS_VALIDATION`, `OFFRE_AU_DELA_DU_VALIDE`, `MOTIF_ECRIT`, `MENTION_LEGALE_ABSENTE`…). **Transition 10b** (route unique, inchangée) : champ neuf `offre: { canal, preuve: { type, reference } }` ; le constat `PREUVE_ENVOI_ABSENTE` est désormais **calculé par le service** (offre prête, non périmée, canal joignable, preuve conforme) ; refus précis `OFFRE_NON_PREPAREE`, `OFFRE_PERIMEE`, `OFFRE_ALTEREE`, `CANAL_INJOIGNABLE`, `PREUVE_ENVOI_ABSENTE`. **Lectures neuves** (lecture seule au manifeste) : `GET …/dossiers/{id}/offre`, `GET /sinistres/offres/a-envoyer` (alerte du `RESP` : terme, retard en heures ouvrées). Délai : 48 heures **ouvrées** du calendrier de la compagnie, paramètre du référentiel des échéances (`OFFRE_VALIDEE_ENVOYEE`). Données : `Dossier.offres[]` (ajout seul, empreinte SHA-256, `envoi { canal, le, par, preuve, delaiEnvoi }`). **Aucun fait neuf**, table inchangée (`2026.2`), aucune collection neuve. **Demande → B** : l'envoi physique de l'offre (notification, courrier, SMS, WhatsApp) part du fait `sinistres.dossier.changed@1` au statut `OFFRE_ENVOYEE` ; l'alerte « validée et non envoyée » se lit sur `GET …/offres/a-envoyer`. Les tests qui posaient `PREUVE_ENVOI_ABSENTE` à la main préparent maintenant une vraie offre. Fiche : `stories/STORY-1293.md`.
- **2026-12-20, STORY-1292 (poste 2) — `sinistres` : le comité sinistres (quorum, votes, procès-verbal) et le visa du directeur technique, annoncés avant la PR.**
  **Écritures neuves** (toutes `POST /api/v1/sinistres/comite/…`, jamais en lecture seule) : `composition` (`DG` : 4 sièges, titulaire + suppléant, sièges `RESP` et `DT` ; refus `COMITE_INCOMPLET`), `seances` (`RESP` convoque une liste de dossiers `EN_VALIDATION` dont la fiche porte l'instance `COMITE` ; refus `COMITE_NON_REQUIS`, `AUCUN_SIGNAL_BLOQUANT`, `DOSSIER_DEJA_INSCRIT`), `seances/{id}/ouverture` (président `RESP`, sinon `DG` ; `QUORUM_NON_ATTEINT`), `seances/{id}/votes` (membre présent : `POUR` | `CONTRE` | `ABSTENTION` ; instructeur exclu : `SEPARATION_DES_TACHES`), `seances/{id}/decision` (majorité des présents, voix prépondérante ; refus du comité = motif + renvoi 11), `seances/{id}/cloture` (procès-verbal scellé SHA-256, rangé au dossier). **Lectures neuves** (lecture seule au manifeste) : `GET …/comite/composition`, `…/comite/seances`, `…/comite/seances/{id}`, `…/comite/seances/{id}/proces-verbal`. **Transition 10a** (route unique, inchangée) : au niveau `COMITE`, signée par le `DT` (le `DG` si le siège `DT` a voté ; `VISA_DT_INTERDIT`) **seulement avec un accord du comité sur la fiche en vigueur** (`DECISION_DU_COMITE_ABSENTE` ; sans accord : `DROIT_INSUFFISANT` instance `COMITE`). Données : `Dossier.validation.comite[]` + `validation.decisions[].comite` (voix nominatives, visa) ; collections `sinistres_comite_compositions`, `sinistres_comite_seances`. **Aucun fait neuf**, table inchangée (`2026.2`). **`ceuxQuiOntDecide` rend désormais aussi les votants** (abstentions comprises) et la personne qui donne le visa : 1296 les refuse à l'émission de l'ordre. **→ B** : convocation, alerte du 3e jour ouvré et bascule en délibération écrite au 5e (`sinistres` ne les envoie pas : l'état se lit sur la séance). Fiche : `stories/STORY-1292.md`.
- **2026-12-20, STORY-1284 (suite, verdict Fable du 19/12, feu vert de l'utilisateur du 20/12) — annoncé AVANT le code.**
  **`prospera-fiscal-service` — nouvelle version des surcouches `togo-zonefranche` 2024, 2025, 2026** (celles de `969473f`
  ne sont pas réécrites) : `minimumForfaitairePerception.exonerationRegime` devient **bornée** (`portee:
  "PALIER_IS_A_TAUX_NUL"`, `anneesParZone { I: 5, II: 10, III: 10, IV: 15, V: 15 }` ; Art. 21 a, 22, 23) — un lecteur qui
  l'ignorerait exonérerait à vie : balance-service la lit dans la PR 2 ; rubrique **neuve**
  `minimumForfaitairePerception.imfProportionnel` (`lecture: "ratio-taux-palier-sur-27"`, `tauxReference: 0.27`,
  `regleImpotDu: "MAX_IS_PALIER_IMF_PROPORTIONNEL"`, `autreLecture`, `miseEnGarde`) ; `regimesDerogatoires.zoneFranche.zones
  .avertissementSansZone` (texte) ; `is.zonesImplantation` (renvoi). Aucune route, aucun topic, `openapi.json` inchangé.
  **`balance-service` — six paquets publiés** (`togo@2024`, `togo@2025`, nouvelle version de `togo@2026`,
  `togo-zonefranche@2024`, `@2025`, nouvelle version de `togo-zonefranche@2026`) ; **liquidation** : MFP exonéré tant que le
  palier d'IS est à 0 %, ensuite `max(IS palier, IMF proportionnel)`, champs de réponse neufs pour l'IMF proportionnel et
  **l'avertissement « zone d'implantation non renseignée »** (exposé dans la réponse, `openapi.json` régénéré). **→ B** :
  recopie dans dossier-service et catalogue (versions et empreintes à la fin de la PR 2). **→ A (FE-118)** : l'attribut zone
  d'implantation ; l'écran lit l'avertissement. Fiche `stories/STORY-1284.md` (section « Suite »).
- **2026-12-19, STORY-1291 (poste 2) — `sinistres` : la matrice de délégation appliquée à la décision, la suppléance datée, « celui qui décide ne paie pas », annoncés avant la PR.**
  **Écriture neuve** : `POST /api/v1/sinistres/suppleances` (le délégant : `RESP`, `DT`, `DG`) `{ roleDuDelegant, suppleantId, suppleantNom?, du, au, motif }`
  (personne nommée, motif, 30 jours au plus ; refus `SUPPLEANCE_NON_NOMMEE`, `SUPPLEANCE_NON_DATEE`, `SUPPLEANCE_TROP_LONGUE`). **Transition 10a** (route
  unique, inchangée) : champs optionnels `montantValide` (la délégation s'applique à lui), `nature` (`INDEMNITE` | `COMMERCIAL` : le `DG` seul), `suppleanceId`
  (le suppléant signe avec le rôle du délégant, sans le dépasser) ; refus neufs `MONTANT_VALIDE_AU_DELA`, `SUPPLEANCE_INCONNUE`, `SUPPLEANCE_HORS_DATES`. **Lectures neuves**
  (lecture seule au manifeste `sinistres`) : `GET /api/v1/sinistres/suppleances?actives=` (`AUD`, `DG`, `DT`, `RESP`) et `GET …/dossiers/{id}/separation` (trois
  constats `CONFORME` / `ALERTE` / `VIOLATION`). Donnée : `Dossier.validation.decisions[]` (ajout seul, états `EN_COURS` / `ENGAGEE` / `SANS_EFFET` : le cumul
  anti-fractionnement = les décisions `ENGAGEE` + le montant en cours ; 15, 16, 27, 42 les rendent sans effet) ; collection `sinistres_suppleances`. **Aucun fait neuf**,
  table des transitions inchangée (`2026.2`). Limites par rôle (`paiement`, `provision`) en paramètre daté ; l'application de la limite de provision revient à la
  validation d'une provision chez `assurance` (→ groupe C/assurance). **→ B** : une alerte `AUD` à la création d'une suppléance (H-276), `sinistres` n'envoie rien.
  Pour 1292 : écrire les voix du comité dans `validation.decisions` ; pour 1296 : refuser `ceuxQuiOntDecide` (cumul 2). Fiche : `stories/STORY-1291.md`.
- **2026-12-19, STORY-1290 (poste 2) — `sinistres` : la fiche de décision à l'envoi en validation, annoncée avant la PR.**
  **Aucune route d'écriture neuve** : la fiche est un effet de la transition 8 (`POST …/dossiers/{id}/transitions`,
  `transition: "8"`), le renvoi un effet de 11, 12, 13 (motif écrit obligatoire, déjà dans la machine). **Lecture neuve**
  `GET /api/v1/sinistres/dossiers/{id}/decision` (lecture seule au manifeste `sinistres`, copie à recopier depuis le SHA
  fusionné) : `{ dossierId, version, statut, fiche | null, fiches[], renvois[] }` ; une fiche = points forts et vigilances
  sourcés, tolérances (`tolerance_expert_pct` 10, `tolerance_provision_pct` 25, paramètres datés copiés dans la fiche),
  `fraude.bloquant`, niveau de délégation requis ; **au corporel aucun pourcentage** ; la provision est retirée pour un
  rôle qui ne la lit pas. Ligne de file : champ optionnel `renvoi { issue, motif, par, role, le }`. **Aucun fait neuf**
  (`sinistres.dossier.changed@1` seul), table des transitions inchangée (`2026.2`). Fiche : `stories/STORY-1290.md`. — poste 2.

- **2026-12-17, demandes de A (lot 9, T1 « rsh-note2 ») — `bilan-service` et `prospera-fiscal-service`, annoncé avant la fusion.**
  **bilan-service : paquet référentiel neuf `syscohada-revise@2.7`** (empreinte `552faefa…`), BUMP pour les nouveaux octrois :
  **45 notes**, la **note 2** « INFORMATIONS OBLIGATOIRES » (mode `TRAME`, `autonome`, masse `FISCAL_SYNTHESE`, quatre
  colonnes = les rubriques A → D du classeur de dépôt du PO, feuille « NOTE 2 ») entre la 1 et la 3A ; plan, postes, table,
  règles et paquet fiscal de `@2.6` à l'octet ; `@2.6` et antérieures inchangées. Catalogue `GET /api/v1/referentiels` :
  **21** paquets (`@2.7` après `@2.6`). Aucun DTO, aucune route, `openapi.json` inchangé (`MasseNote` inchangée).
  **fiscal-service** : la copie de test du paquet fiscal `tg-2026` (`test/fixtures/paquet-fiscal/`) recopiée à l'octet de
  balance-service (`6e0df908…`, RSH « LPF Art. 99 ») ; le service lit le paquet publié (MinIO), aucun contrat ne bouge.
  **→ A** : recopier `syscohada-revise@2.7` à l'octet dans balance-service (comme balance #214 pour `@2.6`), le servir en
  tête au tag SN et l'octroyer au catalogue ; l'écran des notes (FE-092) itère : 45 notes, la 2 en trame.

- **2026-12-18, STORY-1286 (lot 10, EPIC-268, poste 2) — `prospera-cabinet-service`, module `missions`, annoncé AVANT le code.**
  **Additifs seulement, aucune route neuve** : `famille` (`TENUE_PRESENTATION`, `SOCIAL`, `FISCAL`, `CONSEIL`) sur la prestation du
  catalogue (corps et vue) et sur les lignes d'une mission ; `variantes` (`{ FAMILLE: segs[] }`) dans la forme d'une clause du
  modèle du cabinet et de la console ; `mandat { reference, date? }` et `preavisMois` sur le corps d'une mission ;
  `identite.inscription` aux réglages ; informations neuves à la liste fermée (`cabinet.inscription`, `referentiel`,
  `lettre.date`, `mission.preavis`, `mandat.reference`, `mandat.date`, `repartition`, `rapport.forme` et le reste du § 4.4 de
  la note). **Refus neuf** : `422 LETTRE_AUCUNE_FAMILLE` ; `LETTRE_VARIABLE_MANQUANTE` s'étend à une pastille obligatoire
  de SA clause ; `LETTRE_PIED_VERROUILLE` vaut aussi pour un segment verrouillé d'une variante. La 2026.1 se rend à l'identique.
  Manifeste `missions` **0.10.0**. **→ B** : recopie. **→ A (AP-52, FE-144, portées par C)** : lire/écrire `variantes`,
  `famille`, la répartition préremplie. **Commun** : `domaine/modele-lettre.ts` et `modele-de-base.domaine.ts` (règle commune),
  `dto/missions.dto.ts`, `schemas/schemas.ts`, `missions.module.ts`, `invariants.spec.ts`, `ORIGINE.json` : tous touchés par #15 et
  #16, d'où la PR empilée sur `MNV-1285`. Fiche : `stories/STORY-1286.md`.
- **2026-12-17, STORY-1285 (lot 10, EPIC-268, poste 2) — `prospera-cabinet-service`, module `missions`, annoncé AVANT le code.**
  **Huit routes neuves** sous `/api/v1/cabinet/dossiers/{dossierId}/missions/{missionId}/lettre` (portée du dossier ; la fiche
  disait `/cabinet/missions/{id}`) : `GET /clauses` (`consulter`), `PUT /clauses/{cle}` (réécrire), `POST /clauses`
  (ajouter, `apres`), `DELETE /clauses/{cle}` (retirer), `POST /clauses/{cle}/retour-au-modele`, `POST /recomposer`, `POST
  /clauses/{cle}/proposition/confirmation` et `/proposition/ecart` (tous `preparer`, mission `BROUILLON` seulement : sinon
  409 `MISSION_NON_MODIFIABLE`). **Additifs** : `lettre.nbAdaptations` et `lettre.modeleAChange` sur la vue d'une mission (un
  brouillon porte désormais `lettre`, réduite à ces champs) ; `historique[].clause` et `.motif` ; `segs[].verrou` (segment
  texte) et `pourFamilleClient` (clause) au modèle du cabinet et à la console. **Refus neufs** : `422
  LETTRE_MOTIF_REQUIS`, `LETTRE_CLAUSE_NON_APPLICABLE`, `LETTRE_SOURCES_MANQUANTES`, `404 LETTRE_CLAUSE_INTROUVABLE`,
  `LETTRE_PROPOSITION_INTROUVABLE` ; `LETTRE_PIED_VERROUILLE` s'étend au segment et à la clause verrouillés (nomme le
  segment), au `PUT /cabinet/modele-lettre` et à la console comme à la mission. Manifeste `missions` **0.9.0** (une lecture
  de plus), aucun droit, aucun fait publié. **Rien ne change dans le PDF** : aucune marque « adaptée ». **→ B** : recopie du
  manifeste. **→ A (AP-52, FE-144 amendée, portées par C)** : lire `segs[].verrou`, `pourFamilleClient`, les routes
  ci-dessus. **Commun** : la projection des dossiers gagne `typeEntite`. Fiche : `stories/STORY-1285.md`.
- **2026-12-17, lot bilan (suite du 16/12 de STORY-1235 et 1233, choix de Fable) — `bilan-service`, annoncé avant la fusion.**
  **Rupture** sur `POST /api/v1/dossiers/{dossierId}/ebnl/registre-donateurs/{numero}/signature` : le corps exige en plus
  `mode` (`SUR_MANDAT`, seul accepté en 1.0 ; `DIRECTE` → `422 MODE_DE_SIGNATURE_NON_OUVERT`) et `mandat` { `date`
  `AAAA-MM-JJ`, `piece` } ; sans eux ou incomplets → `422 SIGNATURE_SUR_MANDAT_REQUISE` (`details.manquants`) ; mandat
  daté après le jour de la signature → `422 MANDAT_POSTERIEUR_A_LA_SIGNATURE`. Ils entrent dans l'empreinte canonique ;
  `signeParUserId` reste l'utilisateur du cabinet. **Additifs** : `signature.mode` et `signature.mandat` (`null` pour une
  signature d'avant le 16/12), `signature.mention` (« signé par le cabinet pour le compte de <nom>, <qualité>, sur mandat
  du <date> ») ; `LiasseDto.systemeEbnl.avertissements[]` (`{ code: CUMUL_DEUX_EXERCICES_AU_DELA_DU_SEUIL, message }`,
  non bloquant) ; pied mot pour mot de l'export du registre. **→ A (FE-180 / FE-189, portés par C)** : l'écran de
  signature envoie `mode` et `mandat`, affiche `mention` et les avertissements de l'art. 6.
- **2026-12-17, STORY-1262 (lot 10 n° 35, EPIC-284, poste 2) — `bilan-service`, module `ebnl`, annoncé AVANT le code.**
  **Six routes neuves** sous `/api/v1/dossiers/{dossierId}/ebnl` : `GET|PUT /budgets/{exercice}` (lignes `{ code, libelle,
  comptes, montant }`, version, `modifiePar`), `GET|POST /engagements?exercice=` et `PATCH|DELETE /engagements/{id}`
  (`{ id, piece, date, tiers, ligneCode, nature: CONTRAT | BON_DE_COMMANDE, montant, soldeLe | null }`), `GET
  /execution-budgetaire?jeuEtatsId=` (colonnes 1 → 6 lues sur le serveur, `fournisseursNonVentiles`, `lignesSansBudget`,
  `decaissementsNonRattaches`, `totaux`, `controleEmplois`, `note` `SERVIE | A_COMPLETER | SANS_OBJET`, `figeable`). Refus
  neufs : `409 BUDGET_HORS_EBNL`, `404 BUDGET_INTROUVABLE`, `422 BUDGET_LIGNE_INVALIDE` (`details: [{ index, champ, raison }]`),
  `409 BUDGET_FIGE`, `409 BUDGET_CONCURRENT`, `422 ENGAGEMENT_INVALIDE`, `404 ENGAGEMENT_INTROUVABLE`, `409
  EXECUTION_HORS_SYCEBNL`. Deux collections neuves (`ebnl_budgets`, `ebnl_engagements`, plans C13). **`LiasseDto` ne change
  pas** : l'exécution n'est PAS `projetEbnl.executionBudgetaire` (Q-PO-1262-1 : cycle `BilanModule` ↔ `EbnlModule`).
  **→ A (FE-189, porté par C)** : lire l'exécution à `GET …/ebnl/execution-budgetaire`, pas dans la liasse. **→ 1237** : le
  refus de figer sans budget (Q-PO-189-2) se pose dans `valider` à partir de `figeable.ok`. Fiche : `stories/STORY-1262.md`.
- **2026-12-19, STORY-1262 — `bilan-service`, réserve de Fable sur Q-PO-1237-1 appliquée à l'intégration du poste 1 (annoncé
  AVANT la fusion de #231).** **`valider` refuse** une liasse SYCEBNL dont le tableau d'exécution n'est pas figeable : même
  `422 LIASSE_NON_VALIDABLE`, lignes neuves de `message` `AUCUN_BUDGET : note 24, …` (projet sans budget) et
  `DECAISSEMENTS_NON_RATTACHES : note 24|35, … (comptes …)` (Q-PO-189-2) ; une association sans budget se fige. **Le tableau lu
  au gel est scellé dans la liasse figée** (`LiasseProduite.executionBudgetaire`, couvert par l'empreinte du snapshot) et
  **joint à l'export figé** PDF/XLSX : métadonnée « Tableau d'exécution budgétaire » (version du budget, état de la note) et
  section « Tableau d'exécution budgétaire (note 24|35 : …) » (colonnes 1 → 6, « Fournisseurs, non ventilé », total), plus
  le contrôle face aux emplois. Port `PortExecutionBudgetaire` exporté par `BilanModule`, branché par `EbnlModule` (aucun
  import de `EbnlModule` dans `BilanModule`). **`LiasseDto` ne change pas** (le tableau scellé n'y est pas exposé), aucune
  route neuve, `openapi.json` = celui de #231 régénéré après rebase (+1032 lignes, additif). **→ A (FE-189, porté par C)** :
  le refus de figer nomme `AUCUN_BUDGET` ou `DECAISSEMENTS_NON_RATTACHES` ; l'écran mène au budget de l'exercice.
- **2026-12-19, STORY-1263 (lot 10 n° 36, EPIC-284, poste 2) — `bilan-service` (module `ebnl`) et `balance-service`, annoncé AVANT le code.**
  **Convention de suffixe** (guide p. 18, `sycebnl-amorce.json`) : numéro d'un compte du plan + identifiant du bailleur, sans séparateur
  (`2451` + `25` = `245125`) ; défaut Prospera : suffixe de 1 à 4 chiffres, **à valider par un expert-comptable**. **Quatre routes neuves** sous
  `/api/v1/dossiers/{dossierId}/ebnl` : `GET|POST /bailleurs` (`{ id, code: FA | FB | B3…, nom, suffixe, creePar, creeLe, modifiePar,
  modifieLe }` ; POST `{ nom, suffixe }`), `PATCH /bailleurs/{id}`, et `GET /par-bailleur?jeuEtatsId=` → `{ exercice, jeuEtatsId, parBailleur:
  null | { paquet, bailleurs: [{ code, nom, suffixe, ressources (GR), emplois { FE… }, debut (GW), encaisseCalculee (GX), fondsFin (GY),
  controleVVI { ok, ecart } (GZ), tableau }], nonAffecte { montant, comptesTotal, comptes [{ compte, racine, poste, montant }], tableau },
  combine, suffixesNonDeclares [{ suffixe, comptes }], controleSomme { ok, ecarts } }, motif: AUCUN_BAILLEUR | PAS_DE_TABLEAU_EMPLOIS_RESSOURCES }`.
  Refus neufs : `422 BAILLEUR_INVALIDE` (`details: [{ champ, code, raison }]`), `404 BAILLEUR_INTROUVABLE`, `409 BAILLEURS_HORS_EBNL`,
  `409 BAILLEUR_CONCURRENT`, `409 PAR_BAILLEUR_HORS_SYCEBNL`. Une collection neuve (`ebnl_bailleurs`, plans C13). **`LiasseDto` ne change pas** : les
  états par bailleur sont une vue de lecture (somme exacte : bailleurs + non affecté = combiné, au franc) ; un compte sans suffixe connu est
  « non affecté », jamais réparti. La table de passage lit la **racine** d'un compte suffixé (paquet SYCEBNL seul). `balance-service` : aucune route, le
  paquet `sycebnl@1.0` expose `decomposerCompte` ; l'import accepte déjà les suffixés (prouvé). **→ A (FE-189, porté par C)** : lire ces routes ;
  `suffixesNonDeclares` est l'avertissement nommé. **→ B** : aucune demande (1250 : fiche D-1263-10). Fiche : `stories/STORY-1263.md`.
- **2026-12-19, STORY-1264 (lot 10 n° 37, EPIC-285, poste 2) — `bilan-service`, module `ebnl`, annoncé AVANT le code.**
  **Six routes neuves** sous `/api/v1/dossiers/{dossierId}/ebnl` : `GET|POST /contributions-nature?exercice=` et
  `PATCH|DELETE /contributions-nature/{id}` (`{ id, exercice, date, categorie: DON_EN_NATURE | MISE_A_DISPOSITION |
  PRESTATION | BENEVOLAT | SECOURS, contributeur, objet, methode: SMIG_HORAIRE | VALEUR_DE_MARCHE | AUTRE | null,
  precisionMethode, quantite, unite, valeurUnitaire, montant, compteEmploi, compteRessource, piece, numeroRegistre, smig,
  statut: VALORISEE | NON_VALORISEE }` ; la liste rend aussi `note1 { statut, rendu, emplois, ressources, equilibre,
  nonValorisees }` et `fige`), `GET /parametres?exercice=` (`smigHoraire { valeur, mensuel, texte, version, origine,
  surchargeDossier }`) et `PUT /parametres/smig-horaire` (`{ valeur | null, motif? }`, versions append-only avec auteur).
  Refus neufs : `409 CONTRIBUTIONS_HORS_EBNL`, `409 CONTRIBUTIONS_FIGEES`, `422 CONTRIBUTION_INVALIDE` (`details: [{ champ,
  code, raison }]`), `404 CONTRIBUTION_INTROUVABLE`, `422 SMIG_INVALIDE`, `409 SMIG_CONCURRENT`, `503 SMIG_INDISPONIBLE`. Deux collections neuves
  (`ebnl_contributions_nature`, `ebnl_parametres`, plans C13). **`LiasseDto` ne change pas** (même cycle de modules que
  1262) : la note 1 se lit à la route, pas dans la liasse. **Lecture du SMIG** : `fiscal-service`
  `GET /paquets-fiscaux/entreprise/TG/{année}` avec le jeton du membre ; variables neuves `FISCAL_SERVICE_URL` (`-` :
  aucune source) et `FISCAL_SERVICE_DELAI_MS`. **→ A (FE-189, porté par C)** : lire la note 1 et le SMIG à ces routes ;
  projet : `note1.rendu = INFORMATIONS_COMPLEMENTAIRES`. **→ B** : aucune demande. Fiche : `stories/STORY-1264.md`.
- **2026-12-20, STORY-1264 — `bilan-service`, précision à l'intégration du poste 1 (annoncé AVANT la fusion de #236).**
  **L'année du paquet lu pour le SMIG est l'année de clôture de l'exercice** : la dernière année à quatre chiffres du libellé
  (`2025` ⇒ 2025, `2025-2026` ⇒ 2026), comme `fiscal-service` rattache un paquet à un exercice (`anneeDuPaquet`, STORY-298) ;
  la version de `poste 2` lisait l'année d'ouverture. **Q-PO-1264-6** (défaut appliqué : année de clôture). Rien d'autre ne
  bouge : mêmes six routes, mêmes refus, `openapi.json` régénéré après rebase sur `dev` (additif). Version lue : celle que
  l'organisation a octroyée pour l'année (`fiscal-tg-entreprise@2026.2` au catalogue depuis le 20/12), rendue avec son empreinte ;
  aucune valeur écrite dans le code. **→ A (FE-189, porté par C)** : `smigHoraire.version` nomme la version du paquet lue.
- **2026-12-16, STORY-1237 (lot 9 n° 15, EPIC-285) — `bilan-service`, annoncé AVANT le code, PUBLIÉ le 17/12 (bilan #230 `dev` `e2206e4`).** Additif facultatif sur
  les routes existantes du jeu d'états : `LiasseDto.etatsEbnl` (`EtatsEbnlDto` : `paquet` `code@version`, `checksum`
  sha256 du paquet d'états, `famille` `ASSOCIATION` | `PROJET`, `systeme` `SN` | `SMT`), servi pour une liasse `EBNL`,
  absent sinon ; `ProjetEbnlDto.tableauEmploisRessources.cumulsDepuis` (`{ jeuEtatsId, version, exercice } | null`) et
  colonnes `cumulDebut` / `cumulFin` remplies depuis la liasse N-1 figée. L'export PDF / XLSX de la liasse gagne, pour
  une liasse SYCEBNL seulement, des métadonnées (paquet d'états, système) et des sections (art. 6, tableau
  emplois-ressources, réconciliation). Ni route, ni topic, ni paquet au catalogue. Fiche : `stories/STORY-1237.md`.
  **→ A (FE-180, porté par C)** : `etatsEbnl`, `cumulsDepuis`, la saisie de `H` et la case « premier exercice » ; et
  depuis le 17/12, **la saisie des cumuls de reprise** (`projet.cumulsDebut`, ligne `cumulable`, `cumulsOrigine`), plus
  les refus du gel `CUMULS_A_COMPLETER` et `N1_ROUVERTE` (`cumulsDepuis.rouverte`).
- **2026-12-17, STORY-1237, correctif Q-PO-1237-3 (choix de Fable) — `bilan-service`, annoncé AVANT le code, PUBLIÉ le 17/12 (bilan #233 `dev` `7c1a31d`).** Additif :
  - `PUT …/complements` accepte `projet.cumulsDebut: [{ code, montant }]` (entier), rendu dans `complements.projet.cumulsDebut`.
    Il n'est permis qu'avec `ouvertureN1: BALANCE` et sans liasse N-1 figée ; sinon, 422 `COMPLEMENT_NON_COMPLETABLE`.
    Un code saisi deux fois donne `COMPLEMENT_DUPLIQUE`.
  - `tableauEmploisRessources.cumulsOrigine` : `LIASSE_N1 | SAISIE | null`.
  - `lignes[].cumulable` : vrai pour une ligne de flux.
  - `cumulsDepuis.rouverte` : vrai si le jeu N-1 lu a été rouvert.
  - `POST …/valider` refuse aussi en 422 `LIASSE_NON_VALIDABLE` dans deux cas : `CUMULS_A_COMPLETER` (ligne de flux sans
    cumul de début, avec une balance N-1) et `N1_ROUVERTE`.
  Fiche : `stories/STORY-1237.md`, section « Arbitrages de Fable (17/12) ». **→ A (FE-180, porté par C)** : ci-dessus.
  **Complété le 17/12 (choix de Fable, Q-PO-1234-4/5)** : `tableauEmploisRessources.premierExerciceAtteste` ;
  `PUT …/complements` accepte `projet: { reconciliation: [{ code, montant }], premierExercice }` (rendu dans
  `complements.projet`) ; `POST …/valider` refuse en 422 `LIASSE_NON_VALIDABLE` un projet à `H` vide
  (`RECONCILIATION_A_COMPLETER`) ou sans N-1 ni attestation (`PREMIER_EXERCICE_NON_ATTESTE`). **→ A (FE-180)** : saisie
  de `H` et case « premier exercice du projet » dans l'onglet de la liasse.
- **2026-12-18, STORY-1237, correctif du 18/12 (FE-180) — `bilan-service`, annoncé AVANT la fusion, PUBLIÉ le 18/12 (bilan #235 `dev` `30fe7d8`).**
  Reprise des cumuls (`projet.cumulsDebut`) : **seules les lignes de flux de détail** (`cumulable` et `type: detail`) se
  saisissent ; le cumul de début d'un total (`GR`, `GS`, `GT`, `GU`, `GV`) se calcule à partir de ses composantes. Un
  total dans `PUT …/complements` est refusé en 422 `COMPLEMENT_NON_COMPLETABLE` (ignoré dans une saisie enregistrée
  avant). `CUMULS_A_COMPLETER` ne nomme plus que des lignes de détail. Liasse N-1 figée : inchangé. `openapi.json` :
  trois descriptions, aucun schéma. **→ A (FE-180, porté par C)** : ne saisir que les lignes de détail ; recopie de
  `bilan.json` inutile. Fiche : `stories/STORY-1237.md`, section « Correctif du 18/12 (FE-180) ».
- **2026-12-16, STORY-1239 (lot 9 n° 17, EPIC-286, P8, R6, poste 2) — `balance-service` et `bilan-service`, annoncé AVANT le code.**
  **balance-service : aucune route, aucun DTO, aucun fait.** Seul changement visible : `GET …/profil-societe/completude` ne
  compte plus `codeNaema` parmi les champs optionnels (un profil sans code est `complet`, `champsManquants` ne le nomme plus) ;
  le champ reste saisissable, gardé, vidable. **bilan-service : une route neuve en lecture** `GET /api/v1/dossiers/{dossierId}/bilan/indicateurs-gardes`
  (mêmes droits que l'analyse, aucun droit neuf) → `{ gardes: [{ exercice, balanceId, balanceVersion, nombre, classeParNaema,
  gardeLe }] }` : **métadonnées seules, jamais une valeur, un verdict ni le code NAEMA**. Collection neuve `indicateurs_gardes`
  (par dossier, une ligne par balance, au plan d'effacement C13, **non exportée**) écrite à chaque création ou rafraîchissement
  d'un jeu d'états sur une balance validée, sans jamais bloquer. **Aucun topic, aucun fait sortant, aucun consommateur Kafka
  neuf.** Les valeurs ne sortent qu'avec le registre des consentements de STORY-1255 (B). Fiche : `stories/STORY-1239.md`.
  **→ A (FE-183)** : la route donne le « combien / quel exercice / quelle balance » ; **→ B (1255)** : la sortie est à vous.

- **2026-12-19, STORY-1284 — `prospera-fiscal-service`, la surcouche zone franche sur la loi n° 2011-018 (annoncé AVANT la
  fusion de #111).** Décision de l'utilisateur du 16/12 : **D-901-6 est remplacée**. Les surcouches `togo-zonefranche@2024,
  2025, 2026` (nouvelle version pour 2026) portent `_meta.regimeJuridique` (`TG-ZONE-FRANCHE-LOI-2011-018`, `2011-06-24`,
  `remplaceePar: null` : une loi ZES sera une nouvelle version) et une rubrique **neuve** `regimesDerogatoires.zoneFranche`
  : `zones { liste[{code, region, exonerationIsAnnees, texte, source}], parDefaut: "I" }` (Art. 3), `paliersIs { parZone
  { I…V: [{de, a, taux, source}] } }` (Art. 21 a, 22), `anneeAgrementCompteEntiere { valeur: true, regle }`,
  `conditionsDeMaintien { liste[{code, libelle, article, texte, source}] }` (Art. 8, 28, 35). **Champs qui changent de
  valeur** : `is.paliers` = zone I (0 % de 1 à 5, 8 % de 6 à 10, 10 % de 11 à 20, 20 % ensuite, au lieu de 0 % puis 15 %) ;
  `revenusValeursMobilieres` et `taxeProfessionnelle` par `paliers` (`partDuDroitCommun`), `revenusValeursMobilieres.taux`
  retiré ; `conditionsAgrement.partProductionExporteeMin` (0,8) retiré ; `_meta.parametrage` vide. Rien ne change au paquet
  de droit commun sauf la nouvelle version 2026 enrichie (accents, Art. 120 cité). Aucune route, aucun topic, `openapi.json`
  inchangé ; `ReglesLoiDeFinancesService.paliersZoneFranche(…, zone?)` (interne). **→ A (FE-118)** : les paliers du
  régime et le « 80 % exporté » changent ; lire `regimesDerogatoires.zoneFranche` ; la zone d'implantation (I à V, I par
  défaut) est un attribut du régime à ajouter au dossier. **→ B** : publier les six paquets (sources, `build.mjs`, catalogue).

- **2026-12-16, STORY-1284 (lot 9 n° 20 bis, EPIC-286, R1, R2, poste 2) — `prospera-fiscal-service`, annoncé AVANT le code.** **Le contrat de lecture d'un paquet ne change pas** : le paquet se choisit déjà par l'année de clôture de l'exercice (version `<année>.x` du code `fiscal-tg-entreprise`). **Ajouts seulement** : trois paquets (2024, 2025, 2026 enrichi) et trois surcouches zone franche, rubriques neuves `reportDeficits`, `amortissementsReputesDifferes`, `minimumForfaitairePerception.plafond`, `liquidation.caseH` (chacune avec sa source, `ABSENT_DU_CORPUS` quand le corpus ne dit rien) ; un service interne `ReglesLoiDeFinancesService` (aucune route, aucun DTO, aucun topic). Fiche : `stories/STORY-1284.md`. **→ B (recopie)** : déposer les six sources de `test/fixtures/paquet-fiscal/par-loi-de-finances/` (PR fiscal) dans `balance-service/scripts/referentiels/sources/`, rejouer `build.mjs`, publier les empreintes ; recopier dans `dossier-service` et `bilan-service` si leurs lecteurs copient le paquet. Le paquet 2026 publié (`00ea67a7…`) reste à l'octet.

- **2026-12-16, STORY-1243 (lot 9 n° 20, EPIC-286, P7, poste 2) — `prospera-fiscal-service`, annoncé AVANT le code.** Une
  route de lecture neuve : `GET /api/v1/paquets-fiscaux/{type}/{pays}/{annee}/statut` (mêmes droits et refus que la lecture
  du paquet ; aucun droit neuf) → `{ code, version, checksum, statut: VALIDE|PARTIEL|A_VALIDER, statutPublie, derniereValidation:
  { par, le } | null, valideurs[], sections[{ chemin, statut, valideePar, valideeLe, elementsValides }] }`, calculé de
  `_meta.validations` du paquet octroyé et vérifié (fail-closed). **La garantie n'est pas livrée** : retirée de FE-102 par
  l'utilisateur le 16/12 (aucun champ, aucun texte). Aucun fait, aucun topic, aucun manifeste. Fiche :
  `stories/STORY-1243.md`. **→ A (FE-102)** : le marqueur et le détail des sections lisent cette route.

- **2026-12-16, STORY-1240 (lot 9 n° 18, EPIC-286, P5, poste 2) — `prospera-cabinet-service`, annoncé AVANT le code.** Trois
  routes neuves sous `/api/v1/cabinet` : `GET /catalogue/missions-cles-en-main` (les sept missions, adoptées ou non,
  `prixConseilleHt: null` : D-L9-5 ; `missions:mission:consulter`), `POST /catalogue/missions-cles-en-main/{code}/adoption`
  (`{ prix: [{ ref, prixHt }] }` : crée les prestations marquées `cleEnMain` au catalogue du cabinet ;
  `missions:catalogue:gerer`), `GET /facturation/honoraires-prospera?mois=AAAA-MM` (`{ devise, mois, factureHt, avoirsHt,
  netHt, factures, parMission[] }` : HT des lignes marquées des factures émises du mois, net d'avoirs, **facturé** et
  non encaissé ; `missions:mission:consulter`). Refus `MISSION_CLE_INCONNUE` (404), `MISSION_CLE_DEJA_ADOPTEE` (409),
  `PRIX_A_FIXER` (422), `MOIS_INVALIDE` (422) ; `PRESTATION_EN_DOUBLE` repris. `PrestationVue` gagne `cleEnMain?`.
  Manifeste `missions` **0.8.0** (deux lectures neuves), aucun droit, aucun fait, aucun topic. Fiche :
  `stories/STORY-1240.md`. **→ B** : recopie du manifeste au catalogue. **→ A/C (FE-144 amendée P5)** : l'écran lit ces
  routes.

- **2026-12-16, STORY-1169 (lot 9 n° 21, EPIC-269, poste 2) — `prospera-paie-service`, annoncé AVANT le code.** Quatre routes
  neuves sous `/api/v1/paie/dossiers/{dossierId}/periodes/{periode}` : `GET /declaration-cnss` (aperçu : récapitulatif,
  lignes aux numéros d'assuré masqués, échéance, manques, version produite et dépôts ; `paie:dossier:consulter`),
  `POST /declaration-cnss` (produire ou rendre la version courante ; `paie:periode:cloturer`), `GET
  /declaration-cnss/fichier` (le `.xlsx` figé au format du guide de la CNSS, 15 colonnes, `X-Empreinte-Sha256`,
  téléchargement tracé ; `paie:salarie:gerer`), `POST /declaration-cnss/depot` (`{ reference, deposeLe? }` : noter le
  dépôt fait par le client sur le portail, rien n'est transmis ; `paie:periode:cloturer`). Refus : `422
  DONNEES_DRC_MANQUANTES { manques }`, `404 DRC_NON_PRODUITE` ; repris `PERIODE_NON_CLOTUREE`, `PRODUCTION_CONCURRENTE`,
  `DOCUMENT_ALTERE`. Manifeste `paie` **0.4.0** (deux lectures neuves), aucun droit, aucun fait, aucun topic. Document
  `paie_documents` nature `DRC_CNSS`. Fiche : `stories/STORY-1169.md`. **→ B** : recopie au catalogue. **→ A/C (FE-145
  amendée R1)** : l'écran lit ces routes.
- **2026-12-16, STORY-1234 (lot 9 n° 12, EPIC-284) — `bilan-service`, annoncé AVANT le code, PUBLIÉ le 16/12 (bilan #225 `dev` `bfe0ef8`).** Additif facultatif
  `LiasseDto.projetEbnl` (`ProjetEbnlDto`) : `{ paquet, tableauEmploisRessources: { ouvertureN1, lignes: [{ code,
  libelle, type, montantN, cumulDebut, cumulFin, statut, posteeParProspera, comptes, motif }], horsTableau, controleVVI },
  reconciliationTresorerie: { lignes, controle } }`, servi pour un dossier `EBNL` / `PROJET` au système normal, absent
  sinon. `systemeEbnl` servi aussi pour un projet (art. 6, 4°). `409 ETATS_EBNL_NON_SERVIS` ne sort plus pour `PROJET`
  (il reste pour une famille inconnue). Le bilan, le compte d'exploitation et les notes d'un projet passent par les DTO
  existants (TFT `NON_APPLICABLE`). Ni route, ni topic, ni paquet au catalogue (paquet d'états interne). Points
  d'extension : `executionBudgetaire` (1262), `parBailleur` (1263), note 1 zone D (1264). Fiche : `stories/STORY-1234.md`.
  **→ A (FE-180 et FE-189, portés par C)** : `projetEbnl` et la liasse des projets.
- **2026-12-16, STORY-1267, valeurs de départ — `prospera-paie-service` (`dev` `0c5a96c`).** Sans publication à la
  console, `GET /api/v1/paie/referentiel-social` et les bulletins de 2026 lisent désormais la **2026.2 embarquée** :
  `source.nature` `SOCIAL_TG`, `source.version` `2026.2`, `origine` `social-tg@2026.2` et une valeur **additive** de
  `source.statut` : `valeurs-de-depart-a-confirmer` (une version de la console garde `publie-par-la-console`). Aucun
  élément `A_COMPLETER` ; durée, majorations, SMIG, AMU `A_CONFIRMER` avec `aConfirmer`. La console voit la 2026.2 en
  vigueur et la 2026.1 remplacée ; sa prochaine publication est la 2026.3. Routes, schémas, fait
  `paie.periode.cloturee@1` et manifeste inchangés (le fait porte `referentiel.nature` `SOCIAL_TG`, déjà annoncé).
- **2026-12-16, STORY-1236 (lot 9 n° 14, EPIC-285) — `prospera-fiscal-service`, annoncé AVANT le code, PUBLIÉ le 16/12 (#109 `dev` `e4ad9c4`).**
  **Écarts à l'annonce** : la « taxe professionnelle » est la **patente** (CGI Art. 251), à confirmer ; trois refus de
  plus sur la route des EBNL, `404 DOSSIER_INTROUVABLE`, `404 EXERCICE_INTROUVABLE`, `404 CABINET_INTROUVABLE` ; la
  route des EBNL est bornée à l'organisation (comme `GET /echeances`), pas au portefeuille du collaborateur. Objet commun
  `echeanceOuvrable` = `{ dateLegale, dateEffective, reportee, motif, joursFeries }` ; `motif` = `null` ou
  `{ code: 'JOUR_NON_OUVRABLE', joursNonOuvrables: [{ date, raison: SAMEDI|DIMANCHE|JOUR_FERIE, libelle }],
  articles: ['LPF Art. 5', 'LPF Art. 19'], samediAConfirmer }` ; `joursFeries` = `[{ annee, publies, version }]`.
  **Additif** sur les lignes de `GET /api/v1/echeances`, `GET /api/v1/obligations/calendrier` et
  `GET /api/v1/exercices/{id}/obligations`. **Sens changé** : `date` (`/echeances`) et `echeanceLegale` (obligations)
  sont la date **effective** (report de l'art. 5 compris) ; la date du texte est `echeanceOuvrable.dateLegale`.
  **Routes neuves** : `GET` et `POST …/versions` sous `/api/v1/admin/referentiels/jours-feries/{pays}/{annee}` (droits
  `catalog:read`, `jours-feries:publier`) ; `GET /api/v1/dossiers/{dossierId}/ebnl/obligations-fiscales?exerciceId=`.
  Refus neufs : `422 PAYS_SANS_REGLE_DE_REPORT`, `422 JOURS_FERIES_INVALIDES`, `409 CONFLIT_CONCURRENT`,
  `409 OBLIGATIONS_HORS_EBNL`, `409 OBLIGATIONS_EBNL_PAYS_NON_COUVERT`, `403 DROIT_INSUFFISANT`. Collection neuve
  `jours_feries_publies` (référentiel de la plateforme). Aucun topic, aucun paquet publié ne change. Fiche :
  `stories/STORY-1236.md`. **→ B** : le droit (« Demandes »). **→ A** : FE-094 et l'écran de la console.
- **2026-12-15, STORY-1233 (lot 9 n° 11, EPIC-284) — `balance-service` et `bilan-service`, annoncé AVANT le code, PUBLIÉ le 16/12 (balance #212 `dev` `b3fd9e3`, bilan #223 `dev` `1f39842`).**
  `balance-service` : un dossier `EBNL` décidé `SMT` n'est plus refusé (`SYSTEME_COMPTABLE_INDETERMINE` / `SYCEBNL-SMT`
  ne sort plus) ; ses balances, saisies ou agrégées des cahiers, portent le tag `SYCEBNL`. Ni route, ni champ, ni topic.
  `bilan-service` : additif facultatif `LiasseDto.systemeEbnl` (`SystemeEbnlDto` : système déclaré, appliqué, verdict et
  critère de l'art. 6, ressources, motif) ; nouveau consommateur de `dossier.axes.decides` (groupe `bilan-axes`,
  producteur inchangé) ; un dossier `EBNL` / `ASSOCIATION` au SMT reçoit les états SMT du JO (p. 434-438) par les mêmes
  DTO. Paquet d'états `etats-sycebnl-smt@1.0`, interne. Fiche : `stories/STORY-1233.md`. **→ A (FE-180, porté par C)** :
  `systemeEbnl` et la liasse SMT. **→ B (pour information)** : un consommateur de plus sur `dossier.axes.decides`.
- **2026-12-15, STORY-1235 (lot 9 n° 13, EPIC-285) — `bilan-service`, annoncé AVANT le code, PUBLIÉ le 16/12 (#222 `dev` `5e28873`).** Module neuf `ebnl`, six
  routes sous `/api/v1/dossiers/{dossierId}/ebnl/registre-donateurs` : `GET` (registre par période, totaux, état de la
  chaîne), `POST` (écriture), `PATCH /{numero}`, `POST /{numero}/signature` (droit `registre-donateurs:signer`),
  `GET /rapprochement?jeuEtatsId=` (dons en numéraire face au poste `RC`, informatif), `GET /export?format=pdf|xlsx`.
  Refus neufs : `409 REGISTRE_DONATEURS_HORS_EBNL`, `422 ECRITURE_DONATEUR_INVALIDE`, `404 ECRITURE_DONATEUR_INTROUVABLE`,
  `422 ECRITURE_INCOMPLETE`, `409 ECRITURE_SIGNEE`, `409 REGISTRE_CONCURRENT`, `409 RAPPROCHEMENT_HORS_SYCEBNL` ;
  `403 DROIT_INSUFFISANT`. Collection neuve `ebnl_registre_donateurs` (plans C13). Aucun topic, aucun DTO existant ne
  change. Fiche : `stories/STORY-1235.md`. **→ B** : le droit (« Demandes »). **→ A (FE-180, porté par C)** : l'onglet
  « Registre des donateurs » lit ces routes. **Publié avec deux ajouts** : un refus de plus, `409 RAPPROCHEMENT_SANS_PERIODE`
  (bornes de l'exercice du jeu inconnues) ; le champ `donateur.adresseElectroniqueAbsente` (Q-PO-1235-2 changée le 16/12,
  scellé dans l'empreinte). L'export C13 de bilan sert un objet de plus, `ebnl-registre-donateurs` (neuf objets).

- **2026-12-15, STORY-1232 (lot 9 n° 10, EPIC-284) — `bilan-service`, annoncé AVANT le code, PUBLIÉ le 15/12 (#221 `dev` `70c1893`).** Un refus neuf,
  `409 ETATS_EBNL_NON_SERVIS` (dossier `EBNL` de famille `PROJET` jusqu'à STORY-1234, ou de famille inconnue). Les
  états d'un dossier `EBNL` / `ASSOCIATION` portent désormais un TFT (JO p. 348) et 45 notes, par les mêmes DTO et
  routes. `bilan-service` lit en plus `familleEbnl` sur `dossier.created` / `dossier.updated` (publiée par 1231,
  producteur inchangé) ; `EBNL` → `SYCEBNL` et le tag de balance `SYCEBNL` y sont reconnus. Le paquet d'états
  `etats-sycebnl-associations@1.0` est un artefact `_meta` interne (ni catalogue, ni miroir) ; `sycebnl@1.0` ne change
  pas d'un octet. Aucune route, aucun topic. Fiche : `stories/STORY-1232.md`. **→ A (FE-180, porté par C)** : le TFT et
  les notes SYCEBNL arrivent par les routes existantes de la liasse.

- **2026-12-15, STORY-1267 (lot 9 n° 9, EPIC-269) — `prospera-paie-service`, annoncé AVANT le code.** Six routes neuves
  pour la console (AP-53), sous `/api/v1/admin/referentiels/social-tg` : `GET`, `GET /versions/{version}`, `PUT` et
  `DELETE /brouillon`, `POST /versions` (`dateEffet`, `motif`), `GET /versions/{version}/differences` ; pas de relecture
  (« à confirmer » se lève dans une nouvelle version). Droits `catalog:read` et `referentiel-social:publier` dans `perms[]`.
  Refus `SOCIAL_*`, `CONFLIT_CONCURRENT`, `DROIT_INSUFFISANT`. Additif sur `GET /api/v1/paie/referentiel-social` :
  `source.nature` `SOCIAL_TG` et `source.version`, `article`, `date`, `lien` sur la source d'un élément, `manque`
  `NON_PUBLIE`. Fait `paie.periode.cloturee@1` : schéma inchangé, `referentiel.nature` peut valoir `SOCIAL_TG`.
  Manifeste `paie` inchangé ; aucun topic. Fiche : `stories/STORY-1267.md`.
- **2026-12-15, STORY-1267 — livrée, sans CI GitHub** (preuves locales en commentaire de la PR) : `prospera-paie-service`
  #4 → `dev` `5f66f52`. Contrat publié tel qu'annoncé. La demande → B (droit `referentiel-social:publier`, relais du BFF)
  reste ouverte ; sans elle, AP-53 lit mais ne publie pas.

- **2026-12-09, STORY-1231 (lot 9 n° 6, EPIC-283) — `dossier-service` (prêté par B) et `balance-service`, annoncé AVANT
  le code, PUBLIÉ le 09/12 (#74 `dev` `08cac23`, #204 `dev` `02599af`).** **OpenAPI de `dossier-service`** : `TypeEntite` gagne `EBNL` ; `FormeJuridique` gagne `ASSOCIATION`,
  `FONDATION`, `ORGANISATION_RELIGIEUSE`, `ORDRE_PROFESSIONNEL`, `PROJET` ; `ReferentielComptable` gagne `SYCEBNL`
  (`EBNL` → `SYCEBNL`) ; `familleEbnl` (`ASSOCIATION` | `PROJET`) facultatif à la création, requis pour `EBNL`, figé,
  lu sur le dossier ; trois `400` (`FAMILLE_EBNL_REQUISE`, `FAMILLE_EBNL_HORS_EBNL`, `FORME_JURIDIQUE_INCOMPATIBLE`).
  **Événements** : `familleEbnl` additif sur `dossier.created` / `dossier.updated` (absent hors EBNL, `schemaVersion`
  inchangé). Miroir des paquets : `sycebnl@1.0` (une entrée de plus dans `referentielsDisponibles` des pays OHADA).
  **OpenAPI de `balance-service`** : l'énumération des tags de balance gagne `SYCEBNL` (pont → `sycebnl@1.0`),
  `FamilleReferentielComptable` gagne `SYCEBNL`. Aucune route, aucun topic. Fiche : `stories/STORY-1231.md`.
  **→ A** : le front consomme `TypeEntite` (et `FormeJuridique`, `ReferentielComptable`) par les types générés depuis
  `openapi.json` de `dossier-service` : des valeurs de plus, un `switch` exhaustif ne compilera plus sans elles.
  **→ B** : demande « b » ; `dossier-service` rendu à la fusion.

- **2026-12-09, STORY-1265 (lot 9 n° 7, EPIC-266) — `bilan-service`, annoncé AVANT le code.** Sept routes neuves pour la
  console (AP-50), sous `/api/v1/admin/referentiels/exigences-bancaires-uemoa` : `GET` (en vigueur, programmée,
  brouillon, versions), `GET /versions/{version}`, `PUT` et `DELETE /brouillon`, `POST /versions` (`source`,
  `dateEffet`), `GET /versions/{version}/differences`, `POST /versions/{version}/relecture` (`banque`, `date`). Droits de
  plateforme lus dans `perms[]` : `catalog:read` (lire), `exigences-bancaires:publier` (écrire). Refus nommés
  `EXIGENCES_*`, `CONFLIT_CONCURRENT`, `DROIT_INSUFFISANT`. Le port lu par le dossier (STORY-1085) et les routes du
  dossier ne changent pas. Aucun topic. Fiche : `stories/STORY-1265.md`.

- **2026-12-09, STORY-1266 (lot 9 n° 8, EPIC-268) — `prospera-cabinet-service`, annoncé AVANT le code.** Sept routes
  neuves pour la console (AP-52), sous `/api/v1/admin/referentiels/modele-lettre-mission`, de la même forme que 1265
  (relecture : `par`, `date`) ; droits `catalog:read` et `modele-lettre:publier` dans `perms[]` (la stratégie JWT
  projette désormais `perms`). Refus `LETTRE_*` (ceux de STORY-1089 et `LETTRE_SANS_SOURCE`, `LETTRE_DATE_PASSEE`,
  `LETTRE_RIEN_A_PUBLIER`, `LETTRE_VERSION_DEJA_PROGRAMMEE`, `LETTRE_DEJA_RELUE`, `LETTRE_VERSION_INTROUVABLE`).
  `GET /api/v1/cabinet/modele-lettre` garde sa forme ; `base` y suit la version en vigueur. Manifeste `missions`
  inchangé ; aucun topic. Fiche : `stories/STORY-1266.md`.
- **2026-12-09, STORY-1265 et 1266 — livrées, sans CI GitHub (preuves locales en commentaire des PR).**
  `bilan-service` #219 → `dev` `c7d6d1d` ; `prospera-cabinet-service` #11 → `dev` `3d840cb`. Écarts aux annonces :
  refus `LETTRE_VALEUR_HORS_LIMITES` (422) ajouté au cabinet ; `perms` projeté dans l'utilisateur courant des deux
  services s'il est porté. Les demandes → D (droits dans auth) et → B (relais du BFF admin-panel) restent ouvertes.

- **2026-12-09, STORY-1230 (lot 9 n° 5, EPIC-283) — `bilan-service` et `balance-service`, annoncé AVANT le code, PUBLIÉ le 09/12 (#218 `dev` `f0b21da`, #203 `dev` `bd52413`).** Un
  paquet neuf, `sycebnl@1.0` (famille « associations et ordres professionnels »), de la forme de `ReferentielPackage`
  (aucun champ neuf) : plan de 1 130 comptes, postes du bilan et du compte de résultat du JO, table de passage officielle
  (p. 395-396), statut `amorce`. Servi par `GET /api/v1/referentiels` (une entrée de plus) ; `FamilleReferentiel` gagne
  `SYCEBNL`. Recopie à l'octet dans `balance-service` (registre seul : ni tag ni pont, c'est STORY-1231). Aucune route,
  aucun DTO, aucun topic. Fiche : `stories/STORY-1230.md`. **→ B** : demande « a » à la fusion (le plan dans la
  comptabilité).

- **2026-12-08, FE-179 — annoncé AVANT le code : aucun contrat changé, un consommateur de plus.** L'app du cabinet
  lit `GET /api/v1/etat-publie/{organisationId}` du catalogue et ne lit plus `GET /api/v1/catalog/entitlements/{org}`.
  Elle garde une **copie épinglée** de `contrat/etat-publie.openapi.json` et de `contrat/matrice-etats.json`
  (`contrat-etat-publie-v1.1`, `efedd3e`, empreintes dans `src/features/modules/contrat/ORIGINE.json`), comparée au
  catalogue `dev` en CI. **→ A et B** (catalogue) : à lire ; un changement de ces fichiers rougit la CI du front.

- **PUBLIÉ (2026-12-08 : cabinet #7 `137bbbd`), conforme à l'annonce ;** **2026-12-08, suite de STORY-1090 (demande de D en STORY-1182, FE-174) — `prospera-cabinet-service`, annoncé AVANT le
  code.** `PUT /api/v1/cabinet/dossiers/{d}/factures/{f}` sur un brouillon d'origine `TEMPS` avec `lignes` : **409
  `LIGNES_AU_TEMPS_NON_MODIFIABLES`** (`details.origine = 'TEMPS'`). Sans `lignes`, l'échéance et l'adresse restent
  modifiables ; la suppression du brouillon reste libre (204, elle libère les temps, D-1182-8). Aucune route, aucun droit,
  aucun fait ; manifeste `missions` inchangé (D le porte à 0.4.0 dans 1182). Fiche : `STORY-1090.md`, « Suite (2026-12-08) »,
  D-1090-24 → 26. **→ D** : à lire.

- **2026-12-08, STORY-1228 (hors plan, unité U4 : demande de D du 27/11, Q-D-35) — paquet fiscal Togo 2026, annoncé
  AVANT le code.** Les entrées de `catalogueObligations` gagnent une clé facultative `comptes`, une référence
  `{ ref, filtre?, champ? }` vers des comptes que le paquet publie déjà : `TVA` → `tva.declaration.comptes`,
  `IS_ACOMPTE` → `provisions.comptes`, `TAF` et `TCA` → `taxes.types[code].compteComptable`, `TPU` et `TPU_ACOMPTE` →
  `regimesImposition.synthetique_entreprenant_tpu.comptes`. Sans clé (donc `COMPTES_NON_PUBLIES`) : les quatre `DSF`,
  `IRPP_DECLARATION`, `RSH` (D-1228-4). Fiscal : `EntreeCatalogue.comptes: Reference | null` et le garde
  `estComptesPublies`. Additif : aucune route, aucun DTO, aucun topic. **→ D** (337) : à lire ; **→ D ou B** : recopie
  dans `dossier-service`.

- **2026-12-08, STORY-1227 (hors plan, unité U2 : demande de B du 01/12, D-1142-8) — `bilan-service`, annoncé AVANT le
  code.** Un paquet neuf, `syscohada-revise@2.5`, de même forme que `@2.4`, pour les nouveaux octrois seulement. Sa table
  range 2394, 2395 et 2398 en `AL` (avant : `AK`). 2393 y reste, car le texte l'y range (p. 1049, tableau de
  correspondance). `RN` = 697 seul, et 687 sort du plan (p. 265, p. 1050) : le plan compte 1 409 comptes. Aucune route,
  aucun DTO ni topic ne change. **→ B** après la fusion : recopie dans balance (registre, tête du pont `SN`), au catalogue
  (packs) et dans le plan publié `SN` de la comptabilité.

- **2026-12-07, STORY-1226 (hors plan, unité U1 : demande de A du 30/11 point 4, FE-173/174) — `prospera-cabinet-service`,
  annoncé AVANT le code.** Ajouts seuls (forme exacte : `stories/STORY-1226.md`). Mission : `budgetMinutes` (0 → 600 000,
  facultatif) au brouillon, lu `number | null` ; `PUT …/missions/{missionId}/budget-heures` `{ minutes | null }`, droit
  `missions:mission:envoyer`, brouillon, envoyée ou signée en vigueur, sinon 409 `BUDGET_NON_MODIFIABLE` ; l'avenant
  reprend le budget. Facture : `encaisseHT` dans chaque vue (part HT des encaissements imputés, au plus le HT net des
  avoirs). Port interne `EncaissementsHtService.parMissionEtParMois` exporté par `HonorairesModule` pour `rentabilite`
  (D). Manifeste `missions` inchangé (0.2.0) : pas de recopie. → D (1181 → 1183) par message ; A : aucune session
  active désignée par son journal, l'annonce reste ici.

- **2026-12-07, STORY-1225 (hors plan, demande de B en 1163) — `prospera-fiscal-service`, annoncé AVANT le code.**
  Paquet de dépôt **`TG` × `DSF` 1.4 actif** (la 1.3 entière, plus les cases de « Résultat fiscal » et de « Liquidation
  IS_IR_MP » ; la 1.3 archivée, servie quand on la nomme) ; postes neufs `RESULTAT_FISCAL|<case>|montantN`,
  `LIQUIDATION_IS|<lettre>|montantN` et `PAIEMENT_IS|<champ>`, lus dans `liasse.etatsFiscaux` de `GET …/versions/:version`
  (aucun appel neuf). **Guidage DSF 1.1** actif (le 1.0, qui guide aussi la 1.4). **Complétude** : les deux feuilles en
  `produites` (états fiscaux `PRODUITS`) ou en `nonModelisees` avec le motif de `bilan` ; contrôles 3 (E18) et 4 (E21)
  couverts par `RESULTAT_FISCAL_ARTICULE` et `RESULTAT_FISCAL_LIQUIDE`. **Livrable** : une case fiscale à `null` reste
  `NON_PRODUIT` avec son motif ; un contrôle fiscal bloquant non satisfait ⇒ `LIASSE_EN_ANOMALIE`. OpenAPI : descriptions
  seulement. Aucun fait, aucun droit, manifeste `declarations` inchangé, aucune migration ; classes instanciées par
  `DepotsModule` de D : signatures inchangées.

> Entrées du lot 8 : archivées le 2026-12-07 dans `coordination/journal-groupe-C-archives.md`
> (§ « ⚠ Contrats — lot 8 »).

> Entrées d'avant le lot 8 : archivées le 2026-12-01 dans `coordination/journal-groupe-C-archives.md`
> (§ « ⚠ Contrats »).

- **2026-12-16, STORY-1241 (lot 9 n° 19, EPIC-286, P3, R4) — `bilan-service`, module `financement`, annoncé AVANT le code (poste 2).** Une route
  neuve : `POST /api/v1/dossiers/{dossierId}/financements/{financementId}/banques/{banqueId}/dossier/viser` (200), corps
  `{ version?, accuses?: [{ documentId, source: OTR|CNSS|AUTRE, libelle? }] }` : le visa de l'associé sur la version figée et à
  jour du dossier de la banque. Droit lu dans `perms[]` : `financement:dossier:valider` (existant, **aucun droit neuf**, aucune
  demande à B). Champ neuf, en ajout seul, sur chaque génération de `GET …/dossier` : `visa` (`viseLe`, `visePar` = le `sub`,
  `cabinet`, `version`, `empreinteDonnees`, `niveau` : DECLARE|ETABLI|ETABLI_ET_DEPOSE calculé, `accuses[]`, `mention`,
  `caduc`). Refus nommés : `DOSSIER_BANQUE_NON_FIGE`, `DOSSIER_BANQUE_PERIME`, `DOSSIER_BANQUE_DEJA_VISE` (409),
  `ACCUSE_INTROUVABLE` (422), `DOSSIER_FINANCEMENT_NON_MODIFIABLE`. Aucun topic, aucune migration. FE-155 (P3) lira `visa`
  sur `GET …/dossier`. Fiche : `stories/STORY-1241.md`.

**2026-12-26, STORY-1424 (poste 2), `sinistres` :** `GET /sinistres/recours?roleExerce&etape&aRelancer&alerte&page&limite` ; `GET|POST /sinistres/dossiers/{id}/recours` ; gestes sous `…/recours/{recoursId}/`. Droits neufs `sinistres:recours:consulter|qualifier|valider` (profils 2026.7). La transition 22 juge désormais `RECOURS_QUALIFIE`. Détail : `stories/STORY-1424.md`.

**2026-12-26, STORY-1428 (poste 2), `sinistres` module `expertises` :** `GET /expertises/missions[/{id}]` rend `dossier {numero, assure?, survenuLe}`, `visite`, `visites` et, au médical, `avisMedical {rendu, conclusion?, detail?}`, `santeMasquee?` ; `POST …/missions/{id}/visite`, `…/visite/constat`, `…/avis-medical`. Droits neufs `expertises:avis:rendre` (MED) et `expertises:santeaffectee:consulter` (GEST) ; manifeste `expertises` 1.1.0. Aucun fait neuf. Détail : `stories/STORY-1428.md`.

**2026-12-26, STORY-1429 (poste 2), `sinistres` module `expertises` :** `GET /expertises/baremes?roleExerce&le=` ; `GET /expertises/honoraires?roleExerce&page&limite` ; `POST …/missions/{id}/honoraires-convenus` et `…/notes-honoraires` ; la mission rend `honoraires {convenu, facture, notes[{ecart, signaux}], reglement}`. Manifeste `expertises` 1.2.0. Aucun droit ni fait neuf. Détail : `stories/STORY-1429.md`.

## Questions à l'utilisateur ou au PO

- **❓ 2026-12-24 — STORY-1320 : à confirmer AVANT LA MISE EN SERVICE, le report au jour ouvrable des échéances de la paie.** Appliqué en
  attendant : les cotisations sociales restent au 15, la retenue d'IRPP se reporte. **Q-PO-1320-1** — loi n° 2011-006, Art. 17 (délai de
  versement, report éventuel ; texte non lu) ; **Q-PO-1320-2** — arrêté n° 002/2012, Art. 50 et 51 (texte non lu) ; **Q-PO-1320-3** — la
  pratique de la CNSS quand le 15 n'est pas un jour ouvrable ; **Q-PO-1320-4** — l'Art. 5 du LPF appliqué au reversement de la retenue sur
  les salaires (Art. 27). Une réponse contraire se règle au paquet fiscal, sans code.
- **❓ 2026-12-18 — STORY-1286 : le modèle de base 2027.1 à variantes (poste 2).** **Choix par défaut appliqués** (fiche
  `stories/STORY-1286.md`) : **Q-PO-1286-1** — annexe B : aucune répartition client/cabinet proposée d'avance, le cabinet coche
  (défaut : oui) ; **Q-PO-1286-2** — préavis de dénonciation 3 mois par défaut, par mission (défaut) ; **Q-PO-1286-3** —
  référentiel dérivé du type d'entité, EBNL → SYCEBNL, sinon SYSCOHADA révisé (défaut) ; **Q-PO-1286-4** — informations du § 4.4
  sans source au service rendues « … » jusqu'à leur story de projection (défaut) ; **Q-PO-1286-5** — le mandat se saisit sur la
  mission en attendant la pièce (défaut). Reste à l'utilisateur : la relecture par l'expert-comptable (2027.1, annexes A et B).
  **Ajoutées à la livraison (18/12)** : **Q-PO-1286-6** — `{{mission.perimetre}}` (obligatoire) n'est dans aucune clause du texte de la note :
  à placer dans une clause commune (défaut : oui) ; **⚠ Q-PO-1286-7** — la console refuse la 2027.1 du plan de la note (elle retire
  `objet` et `responsabilites`, obligatoires de la 2026.1) : défaut, la 2027.1 garde ces deux clés ; sinon une story de `retraits`
  explicites au brouillon. D-1286-25 à 27 : la console déclare `oblig`, reformule le pied, annexes avant le pied.
  **Tranchées par Fable le 20/12 : Q-PO-1286-6 et Q-PO-1286-7 CONFIRMÉES** : la 2027.1 garde `objet` (paragraphe
  d'ouverture M4, rang 5, `{{mission.perimetre}}` ; pas de clé `ouverture`) et `responsabilites` (M8, M9, sorties de
  `notre-mission`) ; pas de story `retraits` sauf exigence du relecteur. Appliqué à la 2027.1 d'essai (cabinet `dev`
  `46fbd80`) et à la note § 4.2 et § 4.3. « La console laisse-t-elle placer `objet` au rang 5 ? » : vérifié à l'intégration
  (spec de la console, e2e MongoDB). La publication reste bloquée par la relecture d'un expert-comptable inscrit.
- **❓ 2026-12-17 — STORY-1285 : la lettre adaptée pour un client (poste 2).** **Choix par défaut appliqués** (fiche
  `stories/STORY-1285.md`) : **Q-PO-1285-1** — une lettre dont une adaptation est « à revoir » peut partir (non appliquée,
  gardée à l'historique ; défaut : oui) ; **Q-PO-1285-2** — `sources` de l'assistant = liste de textes (défaut) ; **Q-PO-1285-3**
  — la famille de client est le `typeEntite` du dossier (défaut) ; **Q-PO-1285-4** — réécriture identique au modèle = retour au
  modèle (défaut).
- **✅ 2026-12-17 — Arbitrages de Fable appliqués (lot bilan)** : Q-PO-1234-1, 2, 4, 5, 6 **CONFIRMÉES** ; **Q-PO-1234-3
  CHANGÉE** (FA, FC, FD `ESTIME` dès qu'un des comptes 163, 463, 4693, 164, 464, 4694 bouge ; GR reste calculé ; B et D de
  la réconciliation héritent), livrée par bilan-service #229. Points 5 à 7 des valeurs de départ (art. 6, pied du
  registre, signature sur mandat) livrés au même SHA. Reste à l'utilisateur : la validation juridique du mandat et son
  modèle ; la relecture par l'expert de la table emplois-ressources (`C` = 77 hors 779, `FT`, le 20 en `FD`).
- **❓ 2026-12-17 — STORY-1262 : budget et exécution budgétaire SYCEBNL (poste 2).** **Choix par défaut appliqués** (fiche
  `stories/STORY-1262.md`) : **Q-PO-1262-1** — l'exécution est une route à part, pas un champ de la liasse (cycle de modules ;
  défaut : route) ; **Q-PO-1262-2** — décaissement lu des soldes (classe 2 par variation, classes 6 et 8 par solde N), pas
  des mouvements ; **Q-PO-1262-3** — `481` au non ventilé, tiers `42`/`43`/`44`/`47` hors formule (écart nommé) ;
  **Q-PO-1262-4** — un engagement soldé après la clôture compte encore ; **Q-PO-1262-5** — colonnes 2 et 3 : formules du
  guide, non confirmées par le JO.
- **❓ 2026-12-19 — STORY-1263 : suivi par bailleur SYCEBNL (poste 2).** **Choix par défaut appliqués** (fiche `stories/STORY-1263.md`) :
  **Q-PO-1263-1** — convention : suffixe de 1 à 4 chiffres sans séparateur, ambiguïté levée par le suffixe déclaré puis la racine la plus longue,
  **à valider par un expert-comptable** (défaut : cela) ; **Q-PO-1263-2** — codes `FA`, `FB`, puis `B3`… ; **Q-PO-1263-3** — un suffixe qui compose un
  compte du plan est lu comme ce compte ; **Q-PO-1263-4** — trésorerie d'un bailleur = ses comptes de trésorerie suffixés ; **Q-PO-1263-5** — bailleur et
  donateur du registre restent deux objets ; **Q-PO-1263-6** — exports PDF/Excel par bailleur non faits ici (FE-189). **Ajoutée à
  l'intégration (21/12, poste 1)** : **Q-PO-1263-7** — un numéro complété par des zéros (`521100`) se lit comme un suffixe `00` non
  déclaré, « non affecté » et nommé (défaut : cela). **Tranchée par Fable le 21/12 : CHANGÉE** — un suffixe tout en zéros
  n'est plus nommé (la ligne reste non affectée) et un bailleur ne peut pas porter un tel suffixe (`422 SUFFIXE_FORME`) ; correctif bilan-service.
- **❓ 2026-12-19 — STORY-1264 : contributions volontaires en nature SYCEBNL (poste 2).** **Choix par défaut appliqués**
  (fiche `stories/STORY-1264.md`) : **Q-PO-1264-1** — SMIG lu au paquet fiscal `entreprise/TG/{année de l'exercice}`
  avec le jeton du membre, jamais l'année la plus récente (défaut : cela) ; **Q-PO-1264-2** — méthodes `SMIG_HORAIRE`,
  `VALEUR_DE_MARCHE`, `AUTRE`, **à valider par un expert-comptable** ; **Q-PO-1264-3** — secours en nature : contrepartie
  laissée au cabinet (Fable, 16/12) ; **Q-PO-1264-4** — aucun rapprochement avec les soldes de classe 9 de la balance ;
  **Q-PO-1264-5** — compte 842 non utilisé, usage non sourcé. **Ajoutée à l'intégration (20/12, poste 1)** : **Q-PO-1264-6** — l'année du
  paquet d'un exercice à cheval (`2025-2026`) est celle de sa clôture, comme `fiscal-service` (défaut appliqué, corrigé dans #236).
- **❓ 2026-12-16 — STORY-1237 : la liasse SYCEBNL figée.** **Choix par défaut appliqués, à trancher par Fable** (fiche
  `stories/STORY-1237.md`) : **Q-PO-1237-1** — un seul geste de gel, celui de toutes les liasses (`valider`, `rouvrir`,
  version N+1, export `?version=N`), pas de route « liasse SYCEBNL » (défaut : chemin commun). **Q-PO-1237-2** — le
  système est épinglé par le snapshot : une version figée garde le sien, un brouillon suit la décision du jour (défaut :
  rien de stocké sur le jeu). **Q-PO-1237-3** — colonnes cumulées du tableau emplois-ressources lues sur la dernière
  version figée de l'exercice N-1 désigné, ligne par code ; sinon `null` à compléter (défaut : cette règle).
  **Q-PO-1237-4** — le registre des donateurs n'est pas joint à la liasse, il garde son export (défaut : non joint).
  **Tranché par Fable (17/12)** : Q1, Q2 et Q4 sont confirmées. La réserve sur Q1 va dans STORY-1262 (refus sans budget,
  exécution budgétaire jointe à l'export figé par un port). **Q3 est CHANGÉE** : reprise saisie `projet.cumulsDebut`, gel
  refusé pour `CUMULS_A_COMPLETER` et pour `N1_ROUVERTE`. Deux points restent à l'utilisateur, avec une valeur
  provisoire : la source admise pour la reprise (les derniers états arrêtés, sans pièce) et le refus pendant que N-1 est
  rouverte (il pourra devenir un avertissement).
- **❓ 2026-12-16 — STORY-1239 : NAEMA facultatif et indicateurs gardés (poste 2).** **Choix par défaut appliqués** (fiche
  `stories/STORY-1239.md`) : **Q-PO-1239-1** — les indicateurs sont gardés quand `bilan-service` tient les soldes d'une balance
  validée (création et rafraîchissement du jeu d'états), car le fait de validation ne porte pas les lignes ; défaut, on ne
  change pas le contrat de B pour couvrir une balance validée sans jeu ; **Q-PO-1239-2** — pas de rattrapage des balances déjà
  validées (gardées au prochain rafraîchissement) ; **Q-PO-1239-3** — au retrait de l'accord (1255), la ligne reste mais rien
  ne sort : la règle de sortie est celle de 1255.

- **❓ 2026-12-20 — STORY-1284, suite (verdict Fable du 19/12).** **Q-PO-1284-6 changée** : MFP exonéré pendant la seule
  période à 0 %, puis `max(IS palier, IMF proportionnel)` ; la lecture `ratio-taux-palier-sur-27` (et la reprise de
  l'Art. 21 à l'année atteinte) reste à valider par un fiscaliste togolais, l'autre lecture (MFP entier) est publiée ;
  lecture inconnue ⇒ MFP entier. **Q-PO-1284-7 confirmée** : zone I par défaut avec avertissement visible ; l'attribut est
  à A (FE-118 compléments). La transcription Droit-Afrique de la loi n° 2011-018 est à confronter au Journal officiel.
  Q-PO-1284-2 à 5 restent sur leurs défauts. Fiche `stories/STORY-1284.md`.
- **❓ 2026-12-19 — STORY-1284, intégration (zone franche, loi n° 2011-018).** **Q-PO-1284-5** close pour la zone franche
  (décision de l'utilisateur du 16/12 ; la case H reste ouverte). **Q-PO-1284-6** — MFP en zone franche : l'Art. 21 a)
  prévoit « l'impôt minimum forfaitaire proportionnellement correspondant » ; défaut : l'exonération totale (CGI Art. 121)
  reste, signalée. **Q-PO-1284-7** — la liquidation de balance-service lit `is.paliers` (zone I) ; défaut : zone I tant que la
  zone d'implantation n'est pas un attribut du régime du dossier (A, FE-118). Lecture retenue : après l'exonération de l'Art. 22,
  l'Art. 21 reprend à l'année atteinte. Fiche `stories/STORY-1284.md`.
- **❓ 2026-12-16 — STORY-1284 : un paquet fiscal par loi de finances (poste 2).** **Choix par défaut appliqués** (fiche `stories/STORY-1284.md`) : **Q-PO-1284-1** — plancher du minimum forfaitaire **20 000 FCFA au régime réel** (le corpus tranche : CGI Art. 120 ; le 50 000 et le plafond de 500 M des sources anciennes n'y sont pas) ; **Q-PO-1284-2** — **texte des amortissements réputés différés absent du corpus** (report illimité, condition de déclaration, ordre d'imputation, fin en cas de reprise) : à fournir ; défaut, les ARD ne se calculent pas ; **Q-PO-1284-3** — arrondi du minimum forfaitaire au franc le plus proche ; **Q-PO-1284-4** — **textes des lois de finances 2024, 2025, 2026 (JO) et 2027** à fournir : sans eux, 2024 et 2025 portent les valeurs de la LF 2023 du corpus, mises en garde ; **Q-PO-1284-5** — règle de la case H et paliers de la zone franche (loi n° 2012-016 ou 2011-018) : texte à fournir ; défaut, règle vide.

- **❓ 2026-12-16 — STORY-1243 : le statut du paquet fiscal (poste 2).** **Choix par défaut appliqués** (fiche
  `stories/STORY-1243.md`) : **Q-PO-1243-1** — la garantie ne revient pas (décision de l'utilisateur du 16/12, FE-102) :
  aucun champ ; si elle revient, un champ facultatif additif, vide tant que le texte et le plafond ne sont pas fixés ;
  **Q-PO-1243-2** — le paquet n'est `VALIDE` que si toutes ses rubriques le sont, sinon `PARTIEL`.

- **❓ 2026-12-16 — STORY-1240 : les sept missions clés en main et le compteur (poste 2).** **Choix par défaut appliqués**
  (fiche `stories/STORY-1240.md`) : **Q-PO-1240-1** — prix conseillé de chaque mission : **vide** (D-L9-5) tant que
  l'utilisateur ne le fixe pas ; **Q-PO-1240-2** — les sept missions de la note P5, l'archivage en deux prestations
  (mise en archive au forfait, conservation en abonnement annuel) ; **Q-PO-1240-3** — le compteur compte le **facturé**
  net d'avoirs, pas l'encaissé ; **Q-PO-1240-4** — les prestations déjà au catalogue ne sont pas marquées après coup.

- **❓ 2026-12-16 — STORY-1169 : la DRC CNSS (poste 2).** **Choix par défaut appliqués** (fiche `stories/STORY-1169.md`) :
  **Q-PO-1169-1** — modèle `.xlsx` de la CNSS inconnu (portail) : un onglet `DRC`, en-tête des 15 libellés du guide en
  ligne 1 ; **Q-PO-1169-2** — une ligne par salarié, nature de rémunération 1 ; **Q-PO-1169-3** — arrondi : la somme des
  entiers des bulletins ; **Q-PO-1169-4** — échéance le 15 sans report d'un jour non ouvré, majorations non calculées ;
  **Q-PO-1169-5** — motifs de sortie aux codes à trois chiffres (101 → 206), colonnes « complément AMU » non produites.
- **❓ 2026-12-16 — STORY-1234 : les projets de développement sous SYCEBNL.** **Choix par défaut appliqués, à trancher
  par Fable** (fiche `stories/STORY-1234.md`) : **Q-PO-1234-1** — compte d'exploitation : `RC` (`71`) repris de la
  table p. 431 bien qu'absent de la p. 402, `XA` = `RA` → `RE` ; les codes `TJ` et `TK` imprimés deux fois deviennent
  `TJ2` (dotations) et `TK2` (produits HAO), `repere` = le code imprimé ; aucune ligne inventée pour les comptes que le
  JO ne range pas (`COMPTES_NON_AFFECTES` les nomme). **Q-PO-1234-2** — renvois de notes selon la fiche récapitulative
  (p. 403), la colonne « Note » des états étant décalée d'un rang. **Q-PO-1234-3** — tableau emplois-ressources : table
  d'amorce de Prospera (variation des comptes de bilan, solde des comptes de gestion), dettes fournisseurs (`40`, `481`)
  sur des rangées « non ventilé » `FTN` et `FLN` posées par Prospera (pas de clé de répartition, comme Q-PO-189-4),
  toute la trésorerie en `FU` / `FX`, écart V = VI nommé et informatif. **Q-PO-1234-4** — colonnes cumulées : premier
  exercice (sans N-1) début 0 et fin = N ; sinon `null` jusqu'à la liasse N-1 figée (1237). **Q-PO-1234-5** —
  réconciliation : `E` (virements sur comptes opérationnels) = 0, trésorerie prise en bloc ; `H` (paiements en instance)
  à compléter. **Q-PO-1234-6** — un projet peut être au SMT (art. 6, 4°) : pont `PROJET|SMT` vers les états SMT, règle de
  taille de 1233.
- **❓ 2026-12-16 — FE-189 : SYCEBNL (2) à l'écran (budget, bailleurs, contributions en nature).** Maquette validée par
  Claude (groupe C) par délégation de l'utilisateur, le 16/12/2026 (#1469, Artifact `1797394789-1578`). **Choix par défaut
  appliqués, à trancher par Fable** (fiche `frontend-stories/FE-189.md`) : **Tranchées par Fable le 16/12 : 7 confirmées, Q-PO-189-4 changée (termes fournisseurs jamais répartis, rangée « Fournisseurs, non ventilé », engagement soldé dès sa facture) et Q-PO-189-8 changée (projet : contributions en note 1 zone D). Restent à l'utilisateur : la relecture des couples de classe 9 et du compte 842, la base horaire du SMIG (arrêté n° 3790).** Textes d'origine :
  **Q-PO-189-1** — une ligne budgétaire déclare ses comptes (racines du plan SYCEBNL) ; un compte ne porte qu'une ligne ; le
  poste du tableau emplois-ressources s'en déduit. **Q-PO-189-2** — projet : sans budget, ou une ligne décaissée sans
  budget, note 24 « à compléter » et liasse non figeable (art. 4) ; association : sans budget, note 35 « sans objet »,
  liasse validable. **Q-PO-189-3** — un dépassement se montre tel quel (crédit disponible négatif), ne bloque rien,
  s'explique en note annexe. **Q-PO-189-4** — engagements = contrats et bons de commande saisis par le cabinet + solde
  créditeur des fournisseurs lu dans la balance (formule du guide). **Q-PO-189-5** — comptes sans suffixe dans un projet
  suivi par bailleur : avertissement et colonne « Non affecté » du combiné, jamais de répartition automatique.
  **Q-PO-189-6** — contreparties de classe 9 : mise à disposition 901 / 910 (application 20 du guide), prestation
  902 / 911, bénévolat 904 / 914 ; 86 et 87 ne les portent pas. **Q-PO-189-7** — SMIG horaire 302,89 F (52 500 F,
  arrêté n° 3790/MFPTDS/DGT, ÷ 173,33 h, tel que le paquet) ; durée légale non relue : « base horaire à confirmer ».
  **Q-PO-189-8** — l'onglet « Contributions en nature » existe aussi pour un projet (mêmes routes, notes annexes du
  projet). **Q-PO-189-9** — registre : cocher la case alors qu'une adresse est saisie ne l'efface pas ; l'erreur demande
  de choisir (`422 ECRITURE_DONATEUR_INVALIDE`).
- **❓ 2026-12-16 — STORY-1236 : obligations fiscales des EBNL et report des échéances.** **Choix par défaut
  appliqués** : **Q-PO-1236-1** — pas de paquet fiscal `fiscal-tg-ebnl` en 1.0 : une route de lecture et un référentiel
  sourcé (extraits mot pour mot du LPF) dans fiscal-service. **Q-PO-1236-2** — IS, TVA et taxe professionnelle des EBNL
  ne sont pas servis comme obligations : « à confirmer par le fiscaliste », avec les articles lus (CGI Art. 92, 93,
  112). **Q-PO-1236-3** — la date de déclaration suit le système décidé par dossier-service (pas celui appliqué par
  bilan-service après l'art. 6). **Q-PO-1236-4** — un exercice qui ne clôt pas au 31/12 : déclaration `INDETERMINABLE`
  avec son motif. **Q-PO-1236-5** — pas de migration des obligations déjà dérivées : le report vient à la prochaine
  dérivation ou à la publication des jours fériés de leur année. **Q-PO-1236-6** — aucune règle de report hors du Togo.
  **✅ Arbitrages de Fable (17/12)** : 1, 3, 4, 5, 6 confirmées ; **Q-PO-1236-2 CHANGÉE** — toujours « à confirmer »,
  mais sources corrigées (CGI Art. 92 2-k et 93 pour l'IS, Art. 180 IV-1 p. 89 pour la TVA, Art. 251 pour la patente ;
  « dépend du caractère lucratif des activités, que Prospera ne connaît pas ») : fiscal-service #112 `dev` `06b62ab`,
  forme de la réponse inchangée. Limite de Q3 → **FE-180** : avertir quand `systemeEbnl.applique ≠ declare`. Condition
  d'exploitation de Q5 : publier les jours fériés 2026 et 2027 du Togo avant le premier cabinet réel.
- **❓ 2026-12-15 — STORY-1233 : quelles ressources pour la règle de l'art. 6 ?** L'acte nomme cinq ressources sans
  comptes. **Choix par défaut appliqué (Q-PO-1233-1)** : la table de D-1233-4 (produits de classe 7 et 8, hausse des
  fonds `10x`, `14`, `16x`), à valider par un expert ; total N-1 lu sur les produits seuls (minorant) ; hors franc CFA,
  règle non évaluable. **❓ STORY-1233 : un EBNL décidé `SMT` qui franchit un seuil.** **Choix par défaut appliqué
  (Q-PO-1233-2)** : la liasse bascule au système normal et le dit (`systemeEbnl.applique: SN`, critère et chiffre),
  au lieu de refuser.

- **Arbitrage par Fable le 16/12** : Q-PO-1230-1/2, 1231-1/2, 1232-1/2, 1233-1/2, 1235-1/3, 1267-1/2, défauts de FE-188
  et PRA-09 confirmés ; Q-PO-1235-2 changée (adresse électronique déclarable absente). Restent à l'utilisateur : la
  lecture de l'art. 6 (cumul sur deux exercices), la valeur opposable du registre (cotation et paraphe, art. 17), les
  textes de la durée légale et des majorations, le décret AMU intégral.
- **❓ 2026-12-15 — STORY-1235 : le registre des donateurs.** **Choix par défaut appliqués** : **Q-PO-1235-1** — signer =
  le droit `registre-donateurs:signer` du représentant légal et une chaîne d'empreintes sha256 (rang, empreinte
  précédente) ; ni signature électronique qualifiée, ni lien de signature par courriel. **Q-PO-1235-2** — tous les
  champs de l'art. 17 sont exigés pour signer, adresse électronique comprise (**changée le 16/12** : l'adresse peut
  être déclarée absente ; livré dans #222). **Q-PO-1235-3** — le rapprochement des
  dons en numéraire avec le poste `RC` est informatif, jamais bloquant (le `704` porte aussi des quêtes sans donateur
  nommé ; un don affecté à un investissement va en `16x`).
- **Q-PO-1267-1 (15/12, STORY-1267)** — durée légale et majorations des heures supplémentaires : rien d'inventé, elles restent
  à compléter jusqu'à la saisie sourcée par la console (défaut : aucune valeur d'essai en production). **Q-PO-1267-2** — une
  version qui prend effet en cours de mois vaut pour tout le mois (défaut : le dernier jour du mois fait foi, comme
  `enVigueurDepuis`). Textes à fournir par l'utilisateur ou son fiscaliste. **Q-PO-1267-1 changée le 16/12** (demande de l'utilisateur,
  valeurs de Fable) : valeurs de départ en `A_CONFIRMER` dans la 2026.2 embarquée (`0c5a96c`), au lieu de « à compléter ».
- **❓ 2026-12-15 — STORY-1232 : le TFT des associations depuis une balance.** Le JO (p. 348) impose la méthode directe ;
  une balance N et N-1 ne porte pas les mouvements. **Choix par défaut appliqué (Q-PO-1232-1)** : chaque ligne lit des
  postes (table de D-1232-4, lignes « estimé »), `FD` (manifestations, `706` rangé en `RG` par le JO), `FL`, `FO`, `FQ`
  à compléter ; la variation reconstituée égale celle du bilan quand le résultat N-1 est en réserves ; le contrôle de
  trésorerie reste informatif, comme au SYSCOHADA.
- **❓ 2026-12-15 — STORY-1232 : un dossier EBNL de famille PROJET avant STORY-1234.** **Choix par défaut appliqué
  (Q-PO-1232-2) : refus nommé** `409 ETATS_EBNL_NON_SERVIS`, jamais les états des associations (les comptes `46` et
  `702` des projets n'y ont pas de poste).
- **✅ 2026-12-08 — PRA-09 : maquette validée par l'utilisateur le 08/12/2026** (l'Administration dans « Espace
  applicatif » : bilan, rôles et droits, données, essai ; Artifact https://claude.ai/artifact/FEn4wbM4pYPJYJ3uqLoBgp, version `1796753280-d9f9`).
  Code livré le 09/12 (prospera-app #9).
- **Q-PO 2026-12-09 — PRA-09 : un droit `instance:roles:*` pour « Rôles et droits » ?** (défaut : `instance:bilan:consulter`)
  Aucun droit `instance:roles:*` n'existe ; l'onglet et ses deux écritures exigent `instance:bilan:consulter`. Un droit
  propre demanderait D (auth-service) et le manifeste `instance`.

- **❓ 2026-12-09 — STORY-1231 : un dossier EBNL dont la décision d'axes dit `SMT`.** Le SMT des EBNL (art. 6) n'a pas de
  paquet avant STORY-1233. **Choix par défaut appliqué (Q-PO-1231-1) : refus nommé** (`SYSTEME_COMPTABLE_INDETERMINE`,
  valeur `SYCEBNL-SMT`) plutôt que le plan SYSCOHADA ; `SN` ou aucune décision → `sycebnl@1.0` (D-1231-7).
- **❓ 2026-12-09 — STORY-1231 : formes juridiques des EBNL.** **Choix par défaut appliqué (Q-PO-1231-2) : les cinq formes
  du cadrage** (association, fondation, organisation religieuse, ordre professionnel, projet) et `AUTRE` pour les autres
  (partis, syndicats) ; une forme de société est refusée pour un EBNL, une forme d'EBNL pour un autre type (D-1231-2).
- **❓ 2026-12-09 — STORY-1230 : les comptes des projets (`46`, `702`), les virements internes (`58`) et la classe 9 dans le
  paquet des associations ?** Absents du tableau de correspondance des associations (JO p. 395-396). **Choix par défaut
  appliqué (Q-PO-1230-1) : hors table, nommés** parmi les comptes non mappés s'ils portent un solde ; le cabinet peut les
  ranger par une surcharge. Les projets ont leur table à STORY-1234, la classe 9 sa note à STORY-1264.
- **❓ 2026-12-09 — STORY-1230 : le total `XA` du compte de résultat des associations.** Le JO imprime « Somme RA à RG »,
  qui oublie `RH` (reprises, compte 79) ; recopié tel quel, le résultat `XE` serait faux dès qu'une reprise de fonds
  existe. **Choix par défaut appliqué (Q-PO-1230-2) : `XA` = `RA` → `RH`**, dit dans la mise en garde du paquet.

- **✅ 2026-12-08 — PRA-07 : maquette validée par l'utilisateur le 08/12** (ruban « Mode démo » sous PROSPERA, préfixe du titre sur téléphone, bandeaux rouge, ambre et orange ; version `1796747456-0e80`). ~~À valider~~ : (règle « Maquette d'abord »). Vue
  « Coque · bandeaux et essai » du prototype cumulatif, Artifact https://claude.ai/artifact/FEn4wbM4pYPJYJ3uqLoBgp
  (version `1796738176-23ca`) : les douze bandeaux d'AD-7 au style du prototype (icône, titre, texte ; alerte, attention,
  information), leurs destinataires (membre, administrateur, DG), la marque d'essai (bandeau, bordure et titre `[ESSAI]`,
  violet `#6d28d9` à valider), `<Ecriture>` (« Nouvel article » désactivé en lecture seule), l'export hors garde,
  `<ProtectionObjet>` (historique, montant à saisir, en attente, ligne de la source). Code prêt sur `prospera-app`
  `pra-07` (`b3529c6`), sans PR : la suite reprend après la validation.

- **❓ 2026-12-08 — FE-179 : une maquette avant le code ?** ~~Choix par défaut appliqué : non~~ **Corrigé le 08/12 :
  oui** (Q-PO-179-1) : « Maquette d'abord » vaut aussi pour les bandeaux et les écrans d'état. Onglet « Cabinet · état
  publié » du prototype cumulatif (`FEn4wbM4pYPJYJ3uqLoBgp`), aligné sur la maquette des bandeaux de PRA-07 ; la PR
  de code attend sa validation avant la fusion. Le menu pendant la lecture de l'état : l'entrée reste
  (Q-PO-179-2). La lecture seule bouton par bouton et l'Administration du cabinet : fiche suivante d'EPIC-159 (Q-PO-179-3).

- **❓ 2026-12-06 — STORY-1210 : un avoir partiel sur la première échéance du filleul annule-t-il le parrainage ?** **Choix par défaut appliqué : non** — seul un avoir qui annule toute la première échéance l'annule (D-L8-15, « un avoir qui annule la première facture ») ; un avoir partiel est un geste commercial. L'autre choix : tout avoir annule. (Aujourd'hui aucun avoir ne vise une échéance d'abonnement : la règle est prête pour le jour où il y en aura.)
- **❓ 2026-12-02 — STORY-1209 : le bandeau « Vous venez de la part du Cabinet Diallo & Associés » s'affiche-t-il avant la création du compte ?** Il demande une route publique qui résout un code en nom de cabinet (surface non authentifiée de plus, liste énumérée de STORY-253 tenue par B ; elle dit à qui devine un code qu'un cabinet est client). **Choix par défaut appliqué : pas de route publique** ; l'écran montre le code reçu par le lien, et la confirmation après la première connexion dit le nom du parrain et si le code est retenu. L'autre choix : une route publique en lecture, bornée, décidée avec B.
- **❓ 2026-12-02 — STORY-1208 : un cabinet sans le module `paiement` actif (ou au KYC non approuvé) voit-il son
  code de parrainage ?** Le gate d'AD-16 couvre toute route métier de `paiement` (invariant de STORY-239, tenu par B).
  **Choix par défaut appliqué : le gate s'applique** ; l'équipe commerciale lit tout code par la console (1209).
  L'autre choix : une exception nommée pour `modules/parrainage` (authentifié, sans KYC ni module), décidée avec B.
- ✅ **Répondue par B le 02/12 (unités mineures), appliquée par STORY-1107 (D-1107-13).** **❓ 2026-12-02 — STORY-1086 : l'unité des montants de la liasse lus par le module `financement`.** Les exports des
  états divisent les montants de la liasse par 10² (unités mineures, `montant.ts`) ; l'historique et l'analyse lus par
  `financement` (1109, 1111, 1086) les prennent tels quels, en FCFA. Les tests de référence sont cohérents (montants
  semés en FCFA) ; un vrai jeu d'états, s'il porte des centimes, sortirait cent fois trop grand dans le dossier pour la
  banque. **Faut-il convertir à la lecture ?** Choix par défaut : rien ne change tant qu'une liasse réelle validée n'a
  pas été vérifiée de bout en bout (à faire avec B, qui tient le jeu d'états).
- **❓ 2026-12-02 — STORY-1086 (D-1086-14) : l'analyse dans les exports existants des états (AC-3)** — hors du dossier de
  C ; choix par défaut : une story à placer au prochain plan, avec B.
- **❓ 2026-12-01 — STORY-1109 (D-1109-23) : la projection d'une jeune société depuis le questionnaire.** Le moteur du
  prévisionnel projette par taux de croissance depuis les produits d'une base validée ; une jeune société sans exercice
  complet n'en a pas (produits nuls). Le questionnaire alimente donc le plan d'affaires (CA visé, marge brute, charges
  fixes, excédent estimé) mais ne crée pas de jeu du prévisionnel. **Faut-il ouvrir une story pour un levier « produits
  par exercice » dans le moteur ?** Choix par défaut : plus tard, sans fiche ; le plan d'affaires montre les trois années
  du questionnaire.
- **❓ 2026-11-27 — STORY-566 (D-566-5) : le dirigeant SALARIÉ face au gérant majoritaire.** Une ligne de rémunération ne
  désigne un redevable que si elle est `DIRIGEANT` ou `ASSOCIE` (563), et le calcul social range ces types sous
  `REMUNERATION_GERANT` (CGI Art. 28 : 20 %, « sans abattement d'aucune sorte ») ; leurs cotisations attendent une
  affiliation que le paquet ne déclare pas (`cnss.affiliation`, 364). Or un dirigeant **salarié** (directeur général de SA,
  gérant minoritaire de SARL) relève de l'Art. 26 (le forfait de 28 %), comme un salarié. **Faut-il distinguer, sur la ligne
  ou sur le redevable, le dirigeant salarié du gérant majoritaire, et sourcer l'affiliation CNSS des dirigeants ?**
  **Choix par défaut** : non au lot 7 ; l'explication d'un dirigeant sort `BLOQUEE`, nommée mois par mois (jamais chiffrée
  comme un salarié) ; elle se chiffre dès que le calcul social chiffre la ligne. À trancher avec un fiscaliste togolais.

- **❓ 2026-11-27 — STORY-350 (D-350-5) : les comptes et la tolérance du rapprochement social.** Le paquet Togo 2026 rapproche
  les cotisations dues du **crédit de 431** « Sécurité sociale », la part patronale du **débit de 664** (le compte que le
  paquet range déjà à `CNSS_PATRONALE`), les retenues d'IRPP du **crédit de 447** « État, impôts retenus à la source » (447
  peut porter d'autres retenues : l'écart le montre), avec une tolérance de travail de 1 000 F. **Choix par défaut** : ces
  trois couples, à confirmer par un expert-comptable togolais ; une autre valeur entre au paquet, sans livraison du fiscal.

- **❓ 2026-11-27 — FE-097 de A (D-FE097-4, D-FE097-5) : le terrain et les durées usuelles.** (a) Le registre des
  immobilisations doit-il tenir les biens **non amortissables** (terrains, sauf gisements et terrains agricoles, que le plan
  amortit en 282) ? STORY-526 (M9) les a exclus ; les admettre change le plan (527), la publication des dotations et la
  note 3 (528) — une story à placer. **Choix par défaut** : non au lot 7 ; l'écran de A garde le terrain hors du registre.
  (b) Une **table de durées usuelles** par catégorie de bien : le CGI (Art. 100) renvoie aux « usages de chaque nature
  d'industrie, de commerce ou d'exploitation », sans table, et aucun référentiel du dépôt n'en porte. **Choix par défaut** :
  aucune table ; la durée proposée est celle du dernier bien du même compte au registre (servie), comme la maquette validée
  le 27/11 (« sans table d'usages pour l'instant ») ; une table sourcée (texte ou décision du PO) entrerait au référentiel.

- **2026-11-27 — STORY-342 (D-342-12) : réponse trouvée au texte pour la question du dessous.** LPF Art. 460 : « Les
  impôts et taxes visés par la législation fiscale sont payables à la caisse de l'Office » — règle générale de toutes les
  impositions ; 342 l'inscrit au paquet pour la TVA et le solde de TPU (« caisse de l'Office », cité), et l'ordre ne porte
  plus la réserve `ORGANISME_A_CONFIRMER` pour elles. Reste à valider par un fiscaliste, comme tout le paquet ; le
  télé-paiement, lui, est nommé par le même article (délai supplémentaire de trois jours), sans portail décrit.
- **❓ 2026-11-27 — STORY-341 (D-341-5) : où se paient la TVA et le solde de TPU ?** Le corpus OTR 2025 nomme la caisse des
  acomptes d'IS et de TPU (« caisse du receveur des impôts », LPF Art. 55 et 57), de la RSH (« caisse du receveur chargé du
  recouvrement », Art. 99) et de la retenue d'IRPP (« caisse du service des impôts », Art. 27) ; il ne la nomme ni pour la
  TVA (Art. 60 : la déclaration se souscrit « auprès du service des impôts ») ni pour le solde de TPU (Art. 57 : « acquitté
  spontanément, au moment du dépôt des états financiers »). **Choix par défaut** : `aConfirmer` au paquet ; l'ordre est
  produit avec la réserve `ORGANISME_A_CONFIRMER`, jamais un organisme supposé ; à confirmer par un fiscaliste togolais (et,
  s'il y a lieu, le télé-paiement de l'OTR, qu'aucun texte du corpus ne décrit).

- **❓ 2026-11-27 — STORY-340 (D-340-11, D-340-12) : le solde d'IS et ses crédits d'impôt.** LPF Art. 55 : le solde d'IS est
  « acquitté spontanément, au moment du dépôt de la déclaration de résultat » ; au catalogue du paquet, la DSF est déclarative
  (sans montant) et aucune obligation ne porte ce solde. Le moteur de balance-service le liquide déjà (`GET …/fiscal/liquidation` :
  max(IS ; MFP) − acomptes − crédits d'impôt), sur ses propres enregistrements d'acomptes et de crédits, distincts des payés des
  `IS_ACOMPTE` du fiscal. Faut-il une obligation `IS_SOLDE` (avec la DSF au réel), chiffrée par cette liquidation, ses acomptes
  pris des payés du fiscal ? **Choix par défaut** : nommé, non codé au lot 7 ; à placer. De même pour les retenues subies
  attestées (LPF Art. 99) et l'IRPP de la personne (déclaratif ; l'imputation des retenues de l'employeur est le calcul de 564,
  que 566 expliquera).

- **❓ 2026-11-18 — STORY-1016, décisions contestables (D-1016-1 → 10, fiche).** Les quatre qui comptent : D-1016-4 (rien
  ne part sans provision ouverte : un corporel jamais ouvert à la main n'est pas aligné), D-1016-6 (le corporel propose
  aussi : le montant est celui du gestionnaire), D-1016-7 (`GREC` propose comme `GEST`, le seuil glissant s'applique à lui),
  D-1016-10 (`sinistres` ne lit pas la réponse d'`assurance` : l'écran ne dit pas encore si l'alignement est retenu ou attend
  le `RESP`).
- **❓ 2026-11-17 — STORY-1002, question au PO : qui porte `sinistres.declaration.enregistree@1` ?** La spine (AD-16)
  le fait consommer par `liaison-assureur` ; aucune story ne le crée. Proposition de C : une story de C dans son lot 3
  (schéma dans `prospera-plateforme`, publication par `sinistres` à la déclaration, consommation par
  `liaison-assureur` qui enfile la ligne C-13), avec `sinistres.garantie.decidee@1` (différé par D-1001-5). En
  attendant, la déclaration ne part pas seule au LC.

Retenu par défaut le 2026-11-15, selon la règle de l'utilisateur (« appliquer ce que je recommande, contestable après
coup ») ; détail dans `stories/STORY-980.md`, « Décisions retenues par défaut » :

- **D-980-1** : le plan dit « gate `assurance` » pour STORY-980 ; la spine (AD-3) et le manifeste disent **un gate par
  module**. Retenu : `SINISTRES_NOT_ENTITLED` et `EXPERTISES_NOT_ENTITLED`. Le code `assurance` reste celui de
  `prospera-assurance-service`.
- **D-981-1 / D-981-2** : en attendant l'état publié, la position de `compta-cima` se lit dans la configuration du droit
  `assurance` (même forme que le contrat figé), **éteint par défaut** ; refus nommé `COMPTA_CIMA_ETEINTE`, après le droit
  et avant la lecture seule. Si le PO veut la comptabilité CIMA **allumée par défaut** pour les cabinets, c'est un
  changement d'une ligne, mais il contredit « un nom absent se lit éteint ».
- **D-983-8** : la liste des champs et pièces de santé du registre est un **défaut** tiré de FR-9, FR-70 et R5 ; le
  médecin-conseil et le juriste la relisent (J-02).
- **D-992-1 → D-992-6** (`stories/STORY-992.md`) : natures non reçues en paramètre ; correspondance des natures ;
  police « à relire » jugée sur l'objet `police` de l'organisation ; garde par une table `2026.2` ; alerte « sans
  numéro » avec 999 ; `numeroOfficiel` facultatif dans `dossier.changed`.
- ~~**D-991-2 — question au PO**~~ **TRANCHÉE le 2026-11-16 par l'utilisateur** (« oui il faut l'y autoriser ») :
  `liaison-assureur` consomme `sinistres.dossier.changed@1` (source de C-17). AD-16 et le manifeste `liaison-assureur`
  amendés (PR « amendement AD-16 ») ; la consommation se code avec la story qui envoie C-17.
- **D-993-1, D-993-2 — amendements d'AD-16 retenus par défaut, contestables** (même PR) : les faits `.recu` des objets
  du contrat portent leurs champs métier non personnels ; `assurance` consomme `liaison-assureur.fraicheur.changed@1`.
- **D-1014-1 → D-1014-10** (`stories/STORY-1014.md`) : un référentiel, un champ `genre` (garages et assureurs adverses
  hors story) ; externe sans agrément daté = non désignable (échec fermé) ; la date de fin est le dernier jour valide ;
  un agrément qui échoit après la désignation ne touche pas la mission ; règles de fiche (interne = `SALARIE`, domaines
  paramétrés) ; « non désignable » prouvé par `exigerDesignable` + route de contrôle (409) + `designation` de chaque
  ligne ; le gestionnaire ne voit que les désignables ; prolongation = pièce obligatoire, date qui suit l'actuelle ;
  paramètre figé `experts-2026.1.json` ; manifeste amendé pour la fiche en lecture seule. ⚠️ Écart : aucun
  `docker compose up` du service pour cette story (plan : « Docker : non ») ; droits fins `expertises:*` toujours à poser.

- **D-1010-1 → D-1010-10** (`stories/STORY-1010.md`) : pas de commande « arrêter l'évaluation » (c'est 1013) ; table
  `decompte-2026.1` datée, jugée à la survenance ; lignes entières de francs, demi vers le haut, arithmétique entière ;
  **le PRD se contredit sur 702 000** : indemnité calculée au franc (702 000) et repère arrondi (700 000), question au PO ;
  adaptateur du formulaire ; franchise après le plafond ; corporel renvoyé au barème ; matériel automobile renvoyé à 1012
  (point d'insertion : variante `PAR_AGE_SUR_PIECES` de `Vetuste`, table `2026.2`) ; alertes du décompte seulement.
  **→ PO** : l'écran affiche-t-il 702 000 ou 700 000 comme repère ? (défaut : 702 000, repère arrondi à côté).
- **D-1012-1 → D-1012-12** (`stories/STORY-1012.md`) : **table de vétusté distincte** (`vetuste-automobile-2026.1`) et non
  `decompte-2026.2` comme le pensait D-1010-9 (pas de rétroactivité, `decompte-2026.1` intacte, le décompte rend
  `tableVersion` et `tableDeVetusteVersion`) ; quatre catégories de pièces portant toutes la grille indicative de la
  démo (H-059) ; âge = année de survenance − année de mise en circulation, bornes comprises ; vétusté sur pièces seulement ;
  épave si la remise en état dépasse **strictement** la valeur vénale, sans vétusté, décision validée prioritaire, sans
  valeur vénale `A_DECIDER` ; RC seule fautif = zéro et `BLOQUANT`, franchise nulle en RC ; **« 775 000 » non reproduit**
  (entrées absentes de tout extrait) ; contexte en 5e paramètre de l'adaptateur ; alertes d'instruction (H-046) hors
  story. **→ PO** : la grille de vétusté de la compagnie (A-5, H-059) est à obtenir ; les quatre catégories attendent
  ses valeurs.
- **D-1018-1 → D-1018-3** (`stories/STORY-1018.md`) : deux montants « conformes » à l'arrêt (décompte au franc et
  indemnité proposée), tout autre se motive ; le nom d'écran est « indemnité proposée », le champ garde `reperePropose` ;
  le pas reste le paramètre `arrondi_indemnite_fcfa` (5 000, H-060). Contestables ; aucune question ouverte.
- **D-1017-1 → D-1017-9** (`stories/STORY-1017.md`) : brouillon dans la ligne du registre (jamais un dossier) ; une ligne
  du registre par usage, écrite par `sinistres` ; mots-clés et confiances en paramètre figé, formats dans le code ; police
  lue par son numéro seul (pas de recherche par plaque ou téléphone chez `assurance`) ; vocal refusé sans trace ; dates en
  jours ; « pas de blessé » = gravité légère ; lecture du registre et fait `sinistres.ia.decision.enregistree@1` renvoyés
  (manifeste) ; extracteur derrière un port pour l'IA commune. Contestables ; aucune question ouverte.
- **D-1013-1 → D-1013-12** (`stories/STORY-1013.md`) : commande à part avant la transition 7 ; montant obligatoire, au
  franc, jamais écrit d'office ; décompte calculé une fois et copié ; les DEUX tables jugées à la survenance ; ajout seul,
  motif dès la version 2, permis en instruction et en évalué ; rôles de la transition 7 et partie « évaluer » ; motif
  comparé au décompte (le chiffrage de l'expertise viendra avec FR-61) ; **la provision n'est pas réalignée** (motif
  absent de la liste fermée et du schéma : contrat) ; pas de fait `evaluation.arretee@1` ; alerte bloquante = refus
  (lever : à écrire) ; sans formulaire, pas d'évaluation ; corporel sans décompte. **→ PO** : veut-il que l'arrêt de
  l'évaluation propose la provision à `assurance` (motif `EVALUATION`, FR-76) dans une story de plus ? (défaut : oui,
  plus tard, avec l'ajout facultatif du motif au fait.)
- **D-1011-1 → D-1011-9** (`stories/STORY-1011.md`) : six familles de formulaires, AT et décès renvoyés au barème
  corporel ; champs seulement, ni calcul ni alerte (1010, 1012) ; version figée à l'entrée en instruction (à défaut au
  premier enregistrement) ; tout ou rien, défauts pour les facultatifs ; écriture en `EN_INSTRUCTION` par GEST, GREC, RESP ;
  enregistrer = acte `INSTRUIRE` ; aucune valeur dans la piste ni dans un fait ; lecture réservée (liste à confirmer avec
  l'annexe B) ; aucun champ de santé (le corporel aura son canal, FR-70).
- **D-1009-1 → D-1009-11** (`stories/STORY-1009.md`) : la demande se joint à la transition (pas de route) ; pièces
  demandées obligatoires ; catalogue de `pieces-2026.1`, pas de pièce libre ; motif de la pièce ou de la transition
  (10 caractères) ; pièce déjà attendue refusée, déjà reçue redemandable ; attente toujours celle de l'assuré ;
  suspension FR-85 non posée (date conservée) ; la piste nomme les pièces ; paramètre figé `demande-de-pieces-2026.1` ;
  constat `RELANCES_EPUISEES` levé avec les relances ; pièce rejetée gardant son motif. ⚠️ Écart : aucun
  `docker compose up` du service pour cette story (plan : « Docker : non »).
- **D-1008-1 → D-1008-7** (`stories/STORY-1008.md`) : l'ouverture = transitions 1 et 2 (3 en rattrapage), listes en
  paramètre figé ; corporel et recours exclus (FR-49 contre « grille par volet » du plan) ; rôle du fait `RESP` ou
  `GEST` ; estimation avant gravité, jamais d'erreur ; devise `XOF` du paramètre ; identifiant de proposition dérivé du
  dossier ; pas de ligne d'audit propre. ⚠️ Écart à connaître : le plan dit « grille par volet et gravité » alors que
  FR-49 réserve le corporel à la saisie humaine — C a suivi le PRD.
- **D-1007-1 → D-1007-5** (`stories/STORY-1007.md`) : dossier complet = passage de « il manque » à « aucune pièce
  obligatoire ne manque » sur un contrôle validé ; date du contrôle ; événement `ACCUSE_POSE` ajouté à l'arrêt (sans
  émettre `DOSSIER_COMPLET`, qui ouvre l'offre) et `DOSSIER_OUVERT` conservé ; l'accusé est un courrier du dossier ;
  posé une seule fois. ⚠️ Écart de lecture avec FR-48 (« s'arrête à l'envoi ») jusqu'à EPIC-220.

- **D-1006-1 → D-1006-8** (`stories/STORY-1006.md`) : l'interrupteur est `module.interrupteurs[]` du module
  `assurance` ; mêmes règles de droit que 1005 ; entrée illisible = éteinte ; un module fermé n'allume rien ;
  référentiels toujours lus dans `entitlement.changed` ; ordre de la garde inchangé ; collection
  `org_assurance_etat_publie` ; `src/vendor` hors lint.
- **D-1005-1 → D-1005-7** (`stories/STORY-1005.md`) : l'état publié décide seul, sans double lecture ; `LECTURE_SEULE`
  traduit en `ACTIVE` à échéance d'époque 0 ; espace = `INSTANCE_ESPACE`, l'autre est ignoré ; idempotence par
  `(epoque, numero)`, plus de registre d'`eventId` ; `reseau` reste un voisin suivi dans `sinistres` ; collection
  orpheline laissée ; erreur de lint de `document-service` corrigée ici.
- **D-1004-1 → D-1004-7** (`stories/STORY-1004.md`) : deux couches fail-closed ; `reseau` installé lu dans l'état
  des modules (voisin suivi) ; volet du GEST lu au registre ; périmètres de MED et CPT ; `noeudId` au dossier ; jamais
  la portée dans le jeton ; commandes du système hors portée.
- **D-1003-1 → D-1003-8** (`stories/STORY-1003.md`) : actes lus dans l'historique ; évaluer compte comme instruire ;
  affecter puis valider permis ; émettre n'est plus interdit à l'instructeur (FR-7) ; niveau 1 signé par RESP, DT ou
  DG ; cumul = montant évalué ; au-delà du niveau 1, aucun signataire seul ; le contrôle pose `CONTROLE_ABSENT`.
- **D-1015-1 → D-1015-10** (`stories/STORY-1015.md`) : le fait ne porte que des clés, la ligne C-13 chiffrée ; le
  déclarant est l'assuré saisi ; seule une déclaration créée publie (ni rattachement, ni recours) ; sans trousseau elle ne
  part pas seule (config `SINISTRES_TROUSSEAU` = `LIAISON_TROUSSEAU`) ; incomplète = écart `DECLARATION_INCOMPLETE` ;
  relevé déclenché après l'enfilage ; module en service requis (sinon écarté) ; garantie gardée par version sans envoi ;
  `LIAISON_ATTRIBUTEUR` ; garantie de la preuve jouée par `RESP`.
- **D-1002-1 → D-1002-8** (`stories/STORY-1002.md`) : registre tenu par `sinistres` ; poids de type à 1, poids de
  dossier non arrondi ; capacité de 20 points ; affecter est une commande hors transition ; cible surchargée ou absente
  = motif ; `RESP` seul ; fait du dossier inchangé ; envoi de la déclaration à la main dans la preuve.
- **D-1001-1 → D-1001-8** (`stories/STORY-1001.md`) : `assurance` calcule, `sinistres` lit par un port (jeton
  transmis) ; recevabilité ajoutée et datée ; pièce reçue = validée au contrôle ; délai de la garantie en jours
  calendaires, jamais sous le plancher ; différés nommés ; pièce de santé = première pièce médicale attendue ; un seul
  consommateur supervisé ; rôles du circuit du jeton chez `assurance`.
- **D-1000-1 → D-1000-7** (`stories/STORY-1000.md`) : déclaration rangée au dossier, jamais dans un fait ; doublon
  par empreinte HMAC à clé d'instance partagée ; le choix de l'agent dans la même commande ; délais de déclaration en
  paramètre (planchers légaux), celui de la garantie avec 1001 ; pas d'envoi de l'accusé ici ; formulaire facultatif
  pour cette version ; l'urgence trie les files.
- **D-996-1 → D-996-10**, **D-997-1 → D-997-7**, **D-999-1 → D-999-6** (fiches) : lecture par version et file
  BullMQ ; moteur du service hors des modules (`ocr` admis par l'invariant) ; seuils de lecture en paramètre `2026.2` ;
  contrôle par NUM, l'agent récepteur, GEST/GREC/RESP ; lots par NUM/RESP ; numéro `ARC-` par compteur, jamais rendu ;
  valeur des pièces en paramètre `2026.3` ; scellé sur les fichiers ; `/Cn` lié au précédent ; relances « à confirmer »
  (pas d'envoi) ; l'attente d'un tiers comme état du dossier, pas une échéance ; seuils du silence en paramètre.
- **D-998-1 → D-998-4** (`stories/STORY-998.md`) : volet en paramètre jusqu'à la portée (1004) ; files des autres
  modules lues par statut ; `prochainTermeLe` dérivé stocké ; dossiers muets et « à surveiller » en STORY-999.
- **D-995-1 → D-995-7** (`stories/STORY-995.md`) : dossier connu par `sinistres.dossier.changed` ; noms de routes et
  bucket proposés ; rôles lus dans le jeton ; types de la démo reliés aux classes du registre ; AES-256-GCM sans clé par
  défaut ; antivirus absent ⇒ « à scanner » ; `recue` au dépôt.
- **D-994-1 → D-994-6** (`stories/STORY-994.md`) : périmètre (lecture par `sinistres` et ouverture par la commande
  avec 1001) ; clé `DEC-` ; seuil glissant depuis la dernière validation du `RESP` ; grille chez `assurance` ; décision
  chez `assurance` ; propositions rejetées gardées sans fait.
- **D-993-3 → D-993-9** (`stories/STORY-993.md`) : version de la table choisie à l'ouverture du dossier ; gardes
  comptables par route ; `NON_INSTALLE` chez l'appelant ; `JAMAIS_LUE` sans fraîcheur reçue ; groupe
  `assurance.liaison-assureur` ; routes portées par l'organisation, pas par un dossier ; droits fins `assurance:*` pas
  encore posés (rôles tenant).
- **D-991-1 → D-991-6** (`stories/STORY-991.md`) : liste « à saisir » reportée à 992 ; graphie des sujets ;
  transactions de `liaison-assureur` par le stockage local asynchrone de Mongoose ; fraîcheur des fichiers 24 h ;
  `rang` = version de l'objet.
- **D-989-1 → D-989-8** (`stories/STORY-989.md`) : tâche différée à identifiant stable ; époque par la configuration ;
  constater sans envoyer (STORY-999) ; `survenuLe` à la création ; heures ouvrées = heures des jours ouvrés ; une
  échéance plus courte que sa fenêtre d'alerte est sous alerte dès son départ.
- **D-988-1 → D-988-7** (`stories/STORY-988.md`) : conditions lues dans les constats du dossier en échec fermé ; rôle
  exercé lu dans le jeton ; création minimale ; `COMITE` est une instance ; la version lue se contrôle avant la
  transition ; seule une commande acceptée consomme sa clé d'idempotence.
- **D-980-3** : **pas de KYC** dans le gate de `sinistres-service` (C2 ne demande que le droit du module). Si le PO veut
  le KYC de la compagnie à chaque requête, comme dans `assurance-service`, il le dit.

- **❓ 2026-12-16 — STORY-1241 : le visa du cabinet.** Choix par défaut appliqués : **Q-PO-1241-1** la remise n'exige pas le
  visa (facultatif) ; **Q-PO-1241-2** pas d'accusé joint après le visa (nouvelle version, nouveau visa) ; **Q-PO-1241-3** pas de
  droit propre `financement:dossier:viser`, `valider` suffit. Le PO dit s'il en veut autrement.

- **❓ 2026-12-17 — demande de A : la NOTE 2 dans la trame des notes.** Choix par défaut appliqués : **Q-PO-rsh-1** la note 2
  « informations obligatoires » entre au gabarit publié (`syscohada-revise@2.7`, trame de quatre rubriques de texte) : la
  décision du 2026-09-24 (STORY-559, « feuilles narratives 2 et 35 hors périmètre ») a été levée pour la 35 par FE-092 (`@2.6`),
  et la 2 est l'un des 45 titres officiels (STORY-437, annexe B), due par toute entité du Système Normal (la 35 ne l'est
  qu'au-delà de 250 salariés) ; le classeur de dépôt du PO la porte (titre B7, rubriques A B9, B B14, C B20, D B26). **Q-PO-rsh-2**
  sa masse est `FISCAL_SYNTHESE` (avec 31, 34 et 35), pas une masse neuve : `MasseNote` ne bouge pas. Le PO dit s'il en veut autrement.

## Pièges rencontrés

- **(STORY-1089, 02/12) En `lean()`, un champ `Buffer` revient en `Binary` BSON** : `Buffer.from(binary)` rend un tampon
  **vide** sans erreur (lettre et scan servis à 0 octet, l'en-tête d'empreinte restait juste). Lire `binary.buffer`
  (borné à `length()`), ou ne pas passer par `lean()` pour des octets.
- **(STORY-1089)** L'outil d'écriture rend `\u2212`, `\u00A0`, `\b` d'un source TypeScript en caractères réels (ESLint
  `no-irregular-whitespace`, `\b` devenu un retour arrière) : écrire `String.fromCharCode(0x2212)` ou vérifier les octets.
- **(STORY-1089)** `docker compose run` ne donne pas au conteneur l'alias de son service : `--use-aliases` pour qu'un banc
  (`gate`) soit joignable par son nom. Et `createPublicKey(cléPublique)` lève sous Node 24 : exporter la clé publique
  directement.
- **(STORY-1168, 01/12) Une variable d'environnement est bornée à 128 Kio sous Linux** (`E2BIG`) : une spec qui passe un
  gros JSON à un processus fils par `env` (la garde de nomenclature, avec le plan complet de 1 410 comptes) est verte
  sous Windows et tombe dans l'image Node 24 en « Converting circular structure to JSON » (l'erreur du fils ne passe pas
  le canal du worker). Passer les données par l'entrée standard (`execFileSync(…, { input })`, `readFileSync(0)`).
- **(STORY-1168)** La suite unitaire complète de `bilan-service` dépasse 25 min sous la charge du poste (B, C, D) :
  la couper en deux par `--shard=1/2` et `--shard=2/2`, une prise du verrou chacune (≈ 15 min) ; l'e2e (≈ 2 min) à part.
- **(STORY-1168)** Dans `_wt-c-bilan`, les artefacts `assets/*.json` sortent en CRLF (pas de `.gitattributes` sur eux) :
  les supprimer et les réextraire avec `git -c core.autocrlf=false checkout` avant de lancer `build.mjs` ou de comparer
  une empreinte. Les sources (`scripts/referentiels/sources/`) aussi.
- **(STORY-1168)** Un script Python qui réécrit un autre script Python : `'\\r\\n'` dans une chaîne non brute y entre en
  vrais sauts de ligne, et le script réécrit ne compile plus. Écrire le code avec l'outil d'écriture, ou `repr()`.

- **(STORY-1167, 01/12) Git Bash réécrit `/provisionnement/…` et `/app/src` dans un `docker run`** : `bash:
  C:/Program Files/Git/provisionnement/…: No such file`, le MongoDB de conformité ne démarre pas et la suite tombe en
  « cannot join network namespace ». `MSYS_NO_PATHCONV=1` **devant chaque `docker run`**, jamais en `export` : exporté, il
  casse aussi les chemins passés à `python` et à `docker compose -f` (`C:\c\Users\…`).
- **(STORY-1167)** une méthode non `async` qui lève **avant** de rendre sa promesse (`if (…) throw` puis `return
  executerEnTransaction(…)`) lève de façon synchrone : `expect(f()).rejects` ne l'attrape pas. Lever dans le rappel.
- **(STORY-1167)** le push forcé d'une branche de travail (réunir ses commits WIP) est refusé par le classifieur : ouvrir
  la PR depuis une branche neuve, `git merge --squash` de la branche de travail, arbre vérifié identique.
- **(STORY-1167)** `python -I` ignore `PYTHONIOENCODING` : un script qui imprime `⛔` meurt en `cp1252` ; `python -I -X
  utf8`. Et une jonction `node_modules` dans un worktree se retire par `cmd /c rmdir` **avant** `git worktree remove`.

- **(STORY-1166, 01/12) une mutation qui rend un import ou une variable inutile ne compile pas** (`noUnusedLocals`,
  `noUnusedParameters` de notification) : 8 sur 32 au premier tour, comptées « COMPILATION » par le script. Écrire la
  variante qui garde le symbole (`cond && false`, `cond || true`, un `return` à la place d'un `throw` qui narrow), puis la
  rejouer.
- **(STORY-1166)** la garde « aucun secret sur le bus » de notification encadre le mot dans l'identifiant entier :
  `numero` y trouvait `fondsNumero`. Un contrat lu neuf peut la faire rougir sur un champ innocent : nommer le mot non
  ambigu, jamais une exception (D-1166-14).
- **(STORY-1166)** une commande d'attente au premier plan passe en arrière-plan après 180 s : borner les boucles à
  170 s, ou lancer en arrière-plan et attendre la notification.

- **(STORY-350, 27/11) `eslint --fix` retire un `as unknown as string` qu'il juge inutile**
  (`no-unnecessary-type-assertion`), puis `no-unsafe-assignment` refuse le `expect.stringContaining(…)` laissé nu dans un
  `toMatchObject` : passer par une variable `const x: unknown = expect.stringContaining(…)`.
- **(STORY-350)** un `cat > fichier` sans heredoc dans une commande composée attend l'entrée standard : la commande se fige
  jusqu'au délai de l'outil (elle est passée en arrière-plan, rien n'a été créé). Écrire les fichiers par l'outil d'écriture.
- **(FE-158, 27/11)** une deuxième campagne de mutations a été lancée sur le même checkout avant la fin de la première (sur
  d'autres fichiers, sans dommage : vérifié par `git status`, propre). Le piège de 339 vaut toujours : attendre le `FIN` du
  fichier `.txt` de la campagne, pas la fin apparente de son journal.
- **(STORY-350)** balance-service sert la balance de référence **sans lignes** (`GET …/balances/reference`, 1117) : les
  lignes se lisent par `GET …/balances/{id}`, en vérifiant que la balance relue est la balance désignée.

- **(FE-097 de A, 27/11) une propriété `@ApiPropertyOptional({ type: XDto, description })` se publie en `allOf: [{ $ref }]`**,
  pas en `$ref` direct : un test du contrat qui lit `.$ref` reçoit `undefined`. Lire `p.$ref ?? p.allOf?.[0].$ref` (le patron
  `refDe` de `openapi-contract.e2e-spec.ts`).

- **(STORY-340, 27/11) `git reset --soft origin/dev` pour réunir ses commits, après un `fetch` qui a avancé `dev`** : le commit
  « réuni » contenait l'**inverse** des commits de D fusionnés entre-temps (335 : 38 fichiers, 3 055 suppressions). Réunir sur
  **sa base d'origine** (`git reset --soft <base>`, puis `rebase origin/dev`), et lire `git show --stat` avant de pousser.
- **(STORY-340)** un `python - <<'EOF'` qui remplace une regex (`\b`, `\.`) avale les antislashs : `AssertionError: 0`. L'outil
  d'édition pour les motifs à antislash.
- **(STORY-340)** une attente `timeout 590 … until grep -q ^FIN` qui expire rend la main **avec le code 0** : la notification
  ne dit pas que la campagne est finie. Relire `^FIN` dans le fichier avant de conclure.
- **(STORY-340)** une mutation qui retire un rétrécissement de type (`estNature`, `texte`) ne compile plus (7 sur 49 au premier
  jet) : garder le garde et ajouter une condition (`&& x !== 'AVOIR'`), puis `as Type` au point d'usage (`avant2`).

- **(STORY-338, 27/11) un banc de conformité qui réemploie une taxe déjà déposée par un autre cas** : `obligation('TVA')` du banc
  des versions retrouve l'obligation que le premier cas a déjà scellée en version 1 ; un dépôt de plus rejoue le numéro 1
  (`E11000 version_de_l_obligation`). Prendre une taxe qu'aucun autre cas n'emploie (`IRCM`).
- **(STORY-338)** comptabilité : `src/module.manifest.spec.ts` compare la copie au checkout PARTAGÉ `prospera-stories` (379
  commits de retard sur ce poste) : il rougit sous Node 25 en local ; dans l'image (sans `prospera-stories`), il est ignoré.
  Vérifier la copie par `git show origin/main:manifestes/… | cmp` depuis le worktree `_wt-c-stories`.
- **(STORY-338)** la suite du socle de la comptabilité sous la charge : la course « une clôture au milieu de dix lettrages »
  (`cloture.socle-spec.ts`, STORY-970) a rendu 409 au lieu de 201 dans la suite entière ; jouée seule, elle passe (29/29, deux fois) : une course sensible à la charge, pas une régression ; la rejouer seule avant de conclure.
- **(STORY-338)** une mutation qui retire une ligne rend un paramètre inutilisé (`TS6133`) ou laisse un type nullable : la
  réécrire en condition fausse (`numero < 0`, `dossierId === ''`) plutôt que de supprimer la ligne.

- **(STORY-339, 26/11) un `… &` lancé par l'outil Bash survit à l'appel, et une deuxième campagne de mutations sur le même
  checkout lit comme « original » le fichier que la première a muté** : à la restauration, la mutation serait réécrite pour de
  bon. Une seule campagne à la fois, lancée par `run_in_background` (jamais `&`) ; avant d'en relancer une, vérifier qu'aucun
  `mut.py` ne tourne (`Win32_Process`) et `git checkout -- src test`. Les motifs multi-lignes s'écrivent en CRLF après le lint.
- **(STORY-339)** une PR d'un autre groupe peut fusionner pendant la story : ce qui « passe à la suivante » se reprend en tête,
  PR à part partie d'`origin/dev` à jour, après un commit WIP de la story en cours ; la story se rebase ensuite.

- **(STORY-329, 26/11) une méthode ajoutée à un port abstrait casse le double d'un autre groupe** : `JournalAudit` gagnait
  `textes()` ; `audit-depots.service.spec.ts` (D) passe un objet `{ chaine }` typé `JournalAudit`, et `tsc` l'a refusé. Un
  besoin neuf de lecture se range dans **un port à part** (`TextesAudit`), que l'adaptateur implante aussi.
- **(STORY-329)** `eslint --fix` retire des `as unknown as X` qu'il juge inutiles et laisse les imports de type orphelins
  (`TS6133`) : relancer `tsc` après le lint, et reprendre les motifs des mutations sur le fichier **lint passé** (une mutation
  écrite avant le lint se lit « MOTIF INTROUVABLE »).
- **(STORY-329)** une réécriture de mutations faite par un heredoc Python dans la MÊME commande que leur relance en arrière-plan
  n'a rien écrit (le script est reparti sur les anciennes : 8 « COMPILATION » de nouveau) : écrire le script de mutations avec
  l'outil d'écriture, puis le lancer.

- **(STORY-327, 26/11) une obligation DÉCLARATIVE n'a pas de montant déclaré** : la DSF (`famille: DECLARATIVE`) refuse
  `…/montant-declare` (`MONTANT_NON_SAISISSABLE`) ; une donnée annoncée « dans le déclaré » lui est inaccessible. Lire la
  famille au catalogue du paquet avant d'y ranger un champ (amendement #983 avant la fusion).
- **(STORY-327)** un contrôle qui s'ajoute à `POST …/coherence` rougit les tests de 326 qui figent toute la liste
  (`toEqual([…])`) : filtrer par code dans les tests anciens, et la continuité se déclenche sur le **vrai** paquet de l'e2e
  (`TOGO`) dès qu'il porte le bloc.
- **(STORY-327)** une mutation qui retire un `&& o.active` ne rougit qu'avec un double qui RENVOIE les écartées
  (`duDossier` réel les filtre) ; une mutation « suivante close » survit si le calendrier du test ne contient pas la
  précédente : le contrôle n'avait rien à dire de toute façon. Construire le cas où la garde est la seule défense.
- **(STORY-327)** `python - <<'EOF'` sous Git Bash : un `\\n` d'un script qui ÉCRIT un autre script Python redevient un vrai saut
  de ligne ; et `print` d'un `→` lève `UnicodeEncodeError` (cp1252) : `PYTHONIOENCODING=utf-8`, et l'outil d'écriture pour
  les scripts de mutation.

- **(STORY-325, 26/11) un schéma rendu immuable fait rougir le nettoyage des bancs** : `afterAll` de la conformité de 324
  supprimait les pièces par `modele.deleteMany` ; les crochets de `rendreImmuable` le refusent (`ReecritureInterdite`).
  Nettoyer par `modele.collection.deleteMany` (le banc n'est pas un chemin applicatif).
- **(STORY-325)** un constructeur d'adaptateur qui gagne un paramètre casse tous les bancs qui l'instancient (15 fichiers,
  dont un de D) : le rendre facultatif et le prendre de la connexion par défaut, plutôt que de toucher les bancs des autres.
- **(STORY-325)** le fixture `base()` de `cycle-obligations.service.spec.ts` n'avait ni `annee` ni `taxe` : l'empreinte
  canonique refuse une valeur indéfinie. Un fixture partiel `as Obligation` cache ce que le code neuf lit.
- **(STORY-325)** un e2e qui fait confier une obligation (`/obligations/affectation`) signe un jeton dont le `sub` est un
  `ObjectId`, et le dossier de la réplique doit avoir un `responsableUserId` en `ObjectId` (sinon `400 IDENTIFIANT_MALFORME`).

- **(STORY-324, 26/11) la garde `aucune-date-en-dur` (316) lit aussi les exemples Swagger des DTO** : un `example: 'Courriel
  du 20/11/2026…'` l'a rougie (seule la suite entière l'a vu). Écrire les exemples sans date `JJ/MM`.
- **(STORY-324)** une mutation « l'acte écrit hors de la session » survit à un test de panne qui ne relit que l'état :
  relire aussi la **chaîne** après la panne (l'acte écrit avant l'échec doit disparaître avec la transaction).
- **(STORY-324)** un e2e qui fait voir un dossier à un **collaborateur** doit signer un jeton dont le `sub` est un
  `ObjectId` responsable du dossier : `sub: 'u1'` ne voit rien (filtre de portée, fail-closed) et la route rend 404.
- **(STORY-324)** une PR de D fusionnée pendant la preuve Docker (349) : arrêter le script par `kill` du `bash` puis du
  `docker run` (le `trap` rend le verrou), rebaser, relancer — jamais `kill -9`.

- **(STORY-321, 26/11) une spec qui fige la forme d'une écriture rougit quand un champ change de nature** :
  `mongo-registre-obligations.spec.ts` liste les champs dérivés (`$set`) et humains (`$setOnInsert`) ; passer
  `montantAttendu` d'un côté à l'autre la rougit, et seul le Node 24 complet l'a vu (les specs ciblées ne la jouaient
  pas). Jouer la suite entière avant de lancer la preuve Docker, pas pendant.
- **(STORY-321)** les mutations jouées en local pendant une suite Docker chargent le poste : une spec chronométrée de D
  (`libelle-imprime.spec.ts`, borne de 500 ms) rougit, verte seule. Ne pas lancer les deux ensemble ; une mutation qui laisse
  un symbole inutilisé ou rétrécit un type rougit par `TS` (6 sur 28 au premier jet) : la réécrire.

- **(STORY-319, 26/11) un test qui règle l'horizon par la configuration ne prouve pas l'horizon du cabinet** : la mutation
  « `horizon(null)` » (le défaut au lieu de celui de l'organisation) a survécu tant que le test passait l'horizon par le
  `ConfigService` ; il faut le régler par `changerHorizon` sur l'organisation, défaut différent. De même, un acte testé avec
  `avant: null` ne prouve pas que `avant` est recopié.
- **(STORY-319)** le script de mutations s'écrit avec des motifs d'une ligne : un `\n` dans une chaîne Python passée par heredoc
  devient un vrai saut de ligne et casse le script.

- **(STORY-318, 26/11) un `tsc` vert avant la dernière retouche ne prouve rien** : un `delete` sur une propriété `readonly`,
  écrit après le dernier `tsc --noEmit` pour satisfaire le lint, a cassé la compilation de deux specs ; les mutations (qui
  rougissaient « COMPILATION ») l'ont vu, après que l'image de preuve était lancée sur le commit fautif. Rejouer `tsc` juste
  avant le commit, et une mutation qui rougit « COMPILATION » partout désigne le code, pas la mutation.
- **(STORY-318)** une mutation qui rend un paramètre inutilisé rougit par `TS6133` (`noUnusedParameters`) : garder le symbole
  lu (`limite !== ''`, `etat.slice(0, 0)`).
- **(STORY-318)** sous Node 25, `npm install` échoue sur le binding natif de Confluent : `npm install --ignore-scripts` pour
  ajouter une dépendance (le verrou s'écrit, l'image Node 24 construit le binding).
- **(STORY-318)** deux répliques du fiscal sur la pile : un service `fiscal-service-b` dans la surcouche (même contexte, cible
  `runtime`, sans port, `depends_on: fiscal-service: service_healthy`) ; sa santé se lit par `docker exec … node -e fetch`.
  Obligations semées par `mongosh --eval` (scripts `s318/semer.js`, `compter.js` du bloc-notes de la session).

- **(STORY-317, 26/11) un fichier qui lit le paquet se cherche dans `*.e2e-spec.ts` et `*.conformite-spec.ts` aussi** : le
  repérage des tests de D qui attendaient `NON_DECLAREE` par `grep … --include=*.spec.ts` a manqué
  `test/remuneration-import.e2e-spec.ts` ; l'e2e Node 24 l'a vu. Chercher dans `src` **et** `test`, tous suffixes.
- **(STORY-317)** un script Python passé par heredoc à `bash` échoue au-delà d'environ 180 lignes (« unexpected EOF ») et
  `runpy` ne lit pas `/dev/stdin` sous Windows : écrire les scripts et leurs paires de remplacement avec l'outil d'écriture.
- **(STORY-317)** `git stash` puis `stash pop` réécrit en CRLF une copie du paquet suivie sans `-text` (`test/fixtures/…`) :
  son empreinte change dans la copie de travail. Recopier l'artefact après un `stash` (l'index et l'archive restent en LF).

- **(STORY-1023, 26/11) l'entrée standard de Python sous Windows est en cp1252** : un script de remplacement qui lit
  ses paires par `json.load(sys.stdin)` depuis un heredoc écrit des accents en mojibake (`âš¡`, `Ã©`). Lire
  `sys.stdin.buffer.read().decode('utf-8')`, ou écrire le script avec l'outil d'écriture ; réparer une ligne par
  `ligne.encode('cp1252').decode('utf-8')`.
- **(STORY-1023)** un DTO Swagger qui HÉRITE d'un autre et y redéclare une propriété (`declare dossierId` sous
  `@ApiProperty`) modifie les métadonnées du parent : le schéma parent est devenu `required: [dossierId]`. Passer par
  `OmitType(Parent, ['champ'])`, qui copie les métadonnées.
- **(STORY-1023)** Ajv sur des corps réels d'e2e : les suites qui doublent leurs services par des objets partiels
  rougissent à bon droit sur le schéma complet ; n'exiger le schéma complet que là où le service est réel, et le seul
  champ visé ailleurs. Ajv a trouvé deux écarts véritables (agrégation, rapprochement) et deux codes que le contrat
  taisait (200 / 201).
- **(STORY-1023)** dans une pile semée à la main, `GET …/cahiers/categories` rend une liste vide : le service ne sème
  ses catégories par défaut que depuis le référentiel du dossier ; semer une catégorie en base pour une preuve.

- **(STORY-1022, 25/11) une mutation `x && false ? {…}` rougit par compilation** : TypeScript réduit la branche à
  `never` et l'accès `x.champ` ne compile plus. Écrire `x && Date.now() < 0` pour une mutation qui doit rougir sur
  l'assertion.
- **(STORY-1022)** sur une pile `grp-c` semée à la main (état publié, KYC, dossier), le **rejet** d'une balance passe
  mais la **validation** rend `403 BALANCE_NOT_ENTITLED` : l'écriture de validation exige aussi le read-model
  d'abonnement. Le semer si une preuve doit valider.

- **(STORY-564, 25/11) le paquet du 24/11 n'était pas dans la source** : la PR du plan du lot 7 a écrit le SMIG, la CNSS et
  `irpp.traitementsSalaires` dans `prospera-stories/referentiels/paquet-fiscal-togo-2026.json`, l'**amorce** (23 Ko), qui
  n'est la copie de personne : rien n'était entré dans `balance-service/scripts/referentiels/sources/` ni dans les
  artefacts. Avant de dire « le paquet porte … », comparer à la **source** de balance, pas à la copie de référence.
- **(STORY-564)** la source du paquet est mise en forme à la main (objets courts sur une ligne) : un `json.dump` la
  reformate entière (3 500 lignes de diff). L'éditer par remplacements textuels ancrés (une occurrence exactement), puis
  `build.mjs`, qui produit l'artefact.
- **(STORY-564)** la garde R4 se contente d'une `source` sur un ancêtre : `irpp.source` couvrait les huit tranches d'un coup.
  Une exigence « élément par élément » demande sa propre règle (R11).

- **(STORY-1021, 25/11) `fetch().text()` retire le BOM UTF-8** : un script de preuve qui vérifie le BOM d'un CSV doit lire
  `arrayBuffer()` et comparer les trois premiers octets (`ef bb bf`) ; sinon il croit le BOM absent.
- **(STORY-1021)** un enregistrement exporté (`_id`, enveloppes Extended JSON) est refusé par `import-c13-demande@1` au
  schéma (`SCHEMA_NON_CONFORME`), avant le contrôle de l'objet : pour éprouver `OBJET_INCONNU`, n'envoyer que des champs
  `^[a-z]…`.
- **(STORY-1021)** la garde STORY-529 (`profil-societe/lecture-profil-par-dossier.spec.ts`) tient une **liste fermée et
  comptée** des fichiers qui nomment `profils_societe` : un plan C13 neuf (export) doit y entrer. Elle n'est pas dans
  `instance-c13/` : jouer **toute** la suite unitaire avant de prendre le verrou pour les e2e, pas seulement les dossiers
  touchés.
- **(STORY-1021)** l'outil d'écriture transforme `\uFEFF` en vrai caractère BOM dans le fichier écrit (un test qui compare un
  CSV porte alors un BOM littéral) : réécrire l'échappement par `chr(92) + 'uFEFF'` en Python, puis vérifier par `grep -c`
  des octets `ef bb bf`.
- **(STORY-1021)** EJSON relaxed rend un `Long` en nombre JS (au-delà de 2^53, la précision se perd) : un test qui attend
  `$numberLong` en relaxed rougit ; seul le mode canonique le garde.

- **(STORY-1019, 25/11) un tour de verrou perdu sur un script de preuve jamais joué** : `createPublicKey(publicKey)` sur
  une clé déjà publique (`generateKeyPairSync` sans encodage rend des `KeyObject`) lève `ERR_CRYPTO_INVALID_KEY_OBJECT_TYPE`
  — `publicKey.export({ format: 'jwk' })` suffit. `node --check` ne le voit pas : jouer le script de preuve (sa partie
  IdP) en local **avant** de prendre le verrou. Le verrou rendu, B et D l'ont repris dans la minute : le tour suivant a
  coûté 27 minutes.
- **(STORY-1019)** une mutation qui retire un décorateur ou un appel laisse un import inutilisé : `ts-jest` rougit par
  compilation (`Tests: 0 total`), ce qui ne prouve rien ; retirer aussi l'import (ou garder le symbole lu, `void x`).
- **(STORY-1019)** un `jest.mock('@confluentinc/kafka-javascript', () => ({ KafkaJS: {} }))` en tête d'un spec permet
  d'éprouver un consommateur sous Node 25 (il n'en lit que le type) ; `EtatConsommateursService` se double par un `Proxy`.

- **(STORY-1020, 25/11) un PDF de pdfkit se relit en WinAnsi, pas en latin1** : le tiret cadratin et l'apostrophe
  typographique y sont `0x97` et `0x92` ; décodés en latin1 (ou par `TextDecoder('windows-1252')` de Node, qui fait
  pareil) ils deviennent des caractères de contrôle et un test croit le texte perdu. Table à la main dans le test.
- **(STORY-1020)** le classeur neutralise toute cellule de texte qui commence par `=`, `+`, `-`, `@` : un libellé de
  rubrique « = Solde… » s'y lit « '= Solde… ». Écrire les rubriques sans ce premier caractère.
- **(STORY-1020)** recopier un paquet SYSCOHADA de bilan-service change aussi ce que des gardes de balance comptent
  (taille du plan dans `referentiel.e2e-spec`, canevas d'inventaire, comptes du poste `BI`) : jouer **toute** la suite
  e2e en Node 24 après une recopie, pas seulement `src/modules/referentiel`.
- **(STORY-1020)** coupure réseau en tenant le verrou : lancer la preuve Docker par **un script autonome** (`nohup`) qui
  prend le verrou par `noclobber`, construit (`npm ci` réessayé : il échoue sur une coupure, `ENOTFOUND`), joue
  unitaires, e2e et build, puis rend le verrou par un `trap EXIT` — une session coupée ne laisse ainsi aucun verrou
  orphelin.

- **(STORY-1101, 25/11) la VM Docker sans DNS** (`lookup registry-1.docker.io: no such host`) : un Dockerfile qui
  commence par `# syntax=docker/dockerfile:1` (le fiscal) ne se construit plus. Retirer la ligne **dans la copie
  archivée** (jamais dans le dépôt) : les couches npm en cache suffisent tant que `package.json` n'a pas changé.
  Démonter d'abord une pile qui monte le dossier archivé (`mongo-fiscal`) avant de le recréer.

- **(STORY-326, 25/11) gate du fiscal** : pas de compose dans son dépôt ; `docker compose -p grp-c -f docker-compose.yml
  -f prospera-recette/docker-compose.fiscal.yml -f <surcouche> --profile fiscal up -d --build balance-service
  fiscal-service`, la surcouche pointant les deux `build.context` sur l'archive de la branche et
  `mongo-fiscal.volumes: !override` sur son dossier `mongo/` ; `BALANCE_SERVICE_URL` à poser. Le paquet fiscal se
  modifie dans **sa source** (`balance-service/scripts/referentiels/sources/`), puis `node
  scripts/referentiels/build.mjs` et l'empreinte au registre : jamais l'artefact à la main. Les suites lentes
  (`export-balance.cout`, `livrable-notes`, `plan-amortissement`) échouent sous la charge d'une suite entière et passent
  seules.

- **(STORY-1100, 24/11) document-service : jouer TOUS les e2e**, pas seulement `test/ged*` : le recensement de
  STORY-695 (`dossier-portee-collaborateur.e2e-spec.ts`) exige que chaque route de `src/` soit classée ; il rougissait
  depuis 1087 sans qu'on le voie. Une route neuve du cabinet s'inscrit dans `PORTEE_DU_CABINET`.
- **(STORY-1100)** comptabilité, `test:socle` dans Docker : les 16 suites passent en ≈ 200 s, puis Jest **ne sort pas**
  (poignées du client Kafka de Confluent) ; lire `docker logs`, puis `docker rm -f`. Le conteneur « tourne » sinon des
  heures en tenant le verrou.
- **(STORY-1100)** document-service, au démarrage d'une pile neuve : 7 consommateurs déjà là journalisent
  « Unknown topic or partition » (leurs topics n'existent pas) et réessaient ; bruit connu, pas une panne. Avertissement
  Swagger « Duplicate DTO `ReceptionDto` » (1088 et un autre module) : à renommer avant de générer les types de FE-143.

- **(STORY-1087, 24/11) document-service au gate** : le port hôte 9001 (console MinIO) est pris sur ce poste par autre
  chose que Docker : surcouche `minio: ports: !reset []`. Sans `kyc-service`, un MinIO neuf n'a pas `kyc-documents` et
  la santé tombe : `mc mb` avec `cgr.dev/chainguard/minio-client:latest-dev` sur le réseau de la pile.
- **(STORY-1087)** L'épingle du manifeste (`src/socle/manifestes/sources-des-manifestes.ts`) se calcule sur les octets
  LF : sur le poste (CRLF), le test d'empreinte rougit ; dans l'image construite depuis `git archive`, il passe.

- **(STORY-1099, 24/11) balance-service** : ses sources sont en CRLF dans le checkout ; un script de remplacement doit
  normaliser `\r\n` en `\n` avant de chercher son motif (sinon « 0 occurrence »), et `eslint --fix` réécrit en LF tout
  un dossier : ne commiter que les fichiers dont `git diff --ignore-cr-at-eol` montre un vrai changement, **par leur nom**.
- **(STORY-1099)** L'invariant STORY-694 (`portee-cabinet.invariant.spec.ts`) tient une **liste fermée** des contrôleurs
  hors `/dossiers/:dossierId` : un contrôleur neuf au niveau du cabinet doit porter `@PorteeDuCabinet()` ET y être
  inscrit.
- **(STORY-1099)** Pas de banc sur vrai MongoDB dans balance : un test `*.mongo.spec.ts` sauté sans `MONGODB_URI_TEST`,
  joué contre un `mongo:7` jetable (`docker run --rm -p 127.0.0.1:27031:27017 mongo:7`), suffit pour l'étanchéité.
- **(STORY-1099)** Poste saturé (≈ 1 Go libre) : une seule construction d'image à la fois ; Mongo jetable, puis image de
  vérification, puis gate, l'un après l'autre.

- **Un schéma de fait avec `required` dans un `then`/`else` sans `properties` est refusé par Ajv strict**
  (`strictRequired`) côté service, pas côté plateforme si son test valide en non strict (vu en 1015) : déclarer les
  propriétés (et les interdire par `false`), et valider le schéma en `strict: true` dans la plateforme.
- **La projection de l'état publié vit dans `socle_etat_publie`** (`etatPublie`), plus dans `socle_etat_des_modules` : une
  boucle d'attente sur l'ancienne collection ne sort jamais ; une pile de preuve doit publier
  `etat-publie.changed.reel` (`module: {code, etat: EN_SERVICE}`, `versionMatrice`, `espace`, `epoque`, `numero`).
- **Un `GEST` sans registre de gestionnaire n'a aucun dossier** (STORY-1004) : dans une preuve, la garantie se décide par
  `RESP` ; un 404 `DOSSIER_INTROUVABLE` n'est pas un défaut de route.
- **`pkill` n'existe pas dans Git Bash** : tuer un script par `ps -ef | grep … | awk '{print $2}'` puis `kill` ; son `trap`
  rend le verrou, mais la pile reste à descendre.

- **La suite complète de `sinistres` en parallèle rougit sur MongoDB quand le poste est chargé** (1010 : 8 puis 29 échecs,
  jamais les mêmes, sur des suites sans rapport avec le code ; les mêmes suites passent seules, 210/210, et la suite
  entière passe en `npx jest -w 2`, 1139/1139). Dans l'étage de vérification, jouer `npx jest -w 2`.

- **Un test d'absence d'argument passe par le défaut du paramètre** (vu en 1012) : `refus(e, undefined)` d'un assistant de test
  à valeur par défaut rend la grille par défaut ; pour éprouver « sans grille », appeler la fonction sans le troisième argument.
- **Une mutation qui rend une variable inutile ne compile plus** (vu en 1012, M2) : `Tests: 0 total` ne prouve rien ; écrire la
  mutation de façon que la variable reste lue (`(c ?? 0) + 3000`).
- **Le manifeste copié a une empreinte notée dans le service** (vu en 1011) : amender le manifeste dans
  `prospera-stories` puis recopier ne suffit pas, `src/socle/manifestes/sources-des-manifestes.ts` porte le commit et le
  sha256 de la source, et `pile-du-moteur.invariant.spec.ts` rougit (Node 24 seulement dans l'étage de vérification) tant
  qu'ils ne suivent pas. Les mettre à jour dans le même commit que la copie.
- **Une suite « sinistres » peut rougir une fois sous charge sans que le code soit en cause** (1011 : la suite du service
  a échoué sur l'export de `dev` pendant que A chargeait le poste, puis passé 190/190 seule ; la même branche avait passé
  deux fois). Relancer le dossier, lire le nom du test avec `●.*›`, ne pas conclure sur le décompte.
- **Les tests qui publient une version de paramètre de plus** modifient l'objet du registre (`FORMULAIRES_D_INSTRUCTION`) :
  toujours dans un `try … finally { delete … }`, sinon la version reste pour les tests suivants.

- **Un constat dérivé d'une liste doit suivre la liste** (vu en 1009) : 999 levait les relances à la sortie de l'attente
  mais laissait `RELANCES_EPUISEES` à vrai ; invisible tant que rien ne ramenait le dossier en attente, il ouvrait le
  classement sans suite dès la première demande de pièces suivante. Recalculer le constat là où la liste change.
- **Un objet reconstruit « champ par champ » perd les champs ajoutés plus tard** : `rejeterLaPiece` ne recopiait que
  trois champs ; le motif de la demande a failli s'y perdre. Retirer ce qui s'efface (`pieceId`, `recueLe`) plutôt que
  recopier ce qu'on garde.
- **Un `e2e` qui charge `gardesGlobalesDeclarees()` lit `AppModule`, donc le client de Confluent : il ne se joue
  qu'en Node 24** (« Could not locate the bindings file » sous Node 25 local). Les unitaires sans Kafka passent en local ;
  le `e2e` se joue dans l'étage `verification`. Une mutation de test se joue en local sur les unitaires.
- **Une mutation qui compare un littéral hors de l'union (`=== 'JAMAIS'`) ne compile pas** (TS2367) : rougir par une
  condition toujours fausse (`Date.now() < 0 && …`) pour que la suite échoue sur l'assertion.

- **Un fait relu sur le banc MongoDB porte son enveloppe d'outbox** (`eventId`, `schemaVersion`…) que le banc mémoire
  n'a pas : comparer un fait publié par `toMatchObject`, jamais par `toEqual` (vu en 1008).
- **Deux passages de la vérification sur `origin/dev` ont rougi sur des tests MongoDB sans rapport** (portée,
  idempotence de 1002, création de 988 : un test différent à chaque fois) pendant que le groupe A chargeait le poste
  (suites à 120–136 s au lieu de 87 s) ; le troisième passage, identique, était vert. Relancer avant de chercher une
  régression, et lire le nom des tests tombés : s'ils changent d'un passage à l'autre, c'est la charge.
- **La garde de portée du dossier précède la garde d'accès d'`assurance`** : sur pile, une route `dossiers/:id/…` d'un
  dossier inconnu rend 404 `DOSSIER_INTROUVABLE`, jamais le refus du gate. Publier un `dossier.created` avant de
  prouver un refus de gate. Et le graphe d'injection (`app.module.injection.spec.ts`) sert une config doublée : tout
  nouveau consommateur qui lit `kafka.*` à la construction doit y être servi.
- **Un fichier copié à l'octet (`src/vendor`) échoue au lint de prettier** : l'ignorer dans eslint, jamais le reformater.
- **Un script de preuve interrompu ne doit pas rendre le verrou d'un autre** : le `trap` ne s'arme qu'après la prise.

- **Un e2e peut rougir une fois sous charge et se montrer vert ensuite** (`liaison-assureur`, `echange.e2e-spec.ts`,
  12 échecs dans l'étage de vérification, jamais reproduits ni en isolé ni en suite). Avant de chercher une
  régression, rejouer le fichier seul, puis la suite, puis la séquence complète de la preuve.
- **`fetch` réutilise une connexion que le serveur a fermée** (`SocketError: other side closed`) après une pause de
  12 s entre deux appels de la preuve : demander `connection: close` et réessayer ; ce n'est pas un défaut du service.
- **Le lint d'un dépôt peut être rouge sur `dev` depuis avant ta story** (`document-service`) : l'exporter et le
  vérifier avant de croire à une régression.
- **L'étiquette d'image Docker doit être en minuscules** (`grp-c-…-doc-MNV` refusée) ; un shell qui dépasse 180 s
  passe en arrière-plan, la sortie se lit alors dans son fichier.

- **`git archive` applique `core.autocrlf`** : l'export d'un dépôt Windows sort en CRLF (65 354 erreurs de lint, et
  les empreintes des référentiels embarqués fausses). Toujours `git -c core.autocrlf=false archive`.
- **`prettier --write` sur tout `src/` réécrit les fins de ligne de tous les fichiers** du dépôt `assurance` (CRLF de
  la copie de travail → LF) : sans changement de contenu, `git add` ne les retient pas, mais `git status` les montre
  tous ; ne formater que les fichiers touchés.
- **Trois images construites en parallèle par `docker compose up --build`** : BuildKit tombe (« frontend grpc server
  closed unexpectedly »). Construire service par service, puis `up`.

- **`prettier --write src` reformate aussi les `.json`** : il a cassé les copies à l'octet du contrat d'échange. Ne le
  passer que sur `"src/**/*.ts"`.
- **Le générateur de barrels de l'éditeur modifie aussi des `index.ts` SUIVIS** (dans `prospera-plateforme` : ceux de
  B, `bibliotheques/kit-cible/`, `paquets/point-de-decision/`) : vérifier `git status` avant chaque commit et restaurer
  ce qui n'est pas à soi.
- **Un dossier neuf à la racine d'un service (`contrat/`, `scripts/`) doit entrer dans l'étage `verification` du
  Dockerfile**, sinon ses tests ne s'y jouent pas (« suite failed to run » noyé dans un total vert).
- **L'IdP de test réécrit son jeton à chaque démarrage** : le lire APRÈS avoir levé la pile.

- **BullMQ 6.7 ne joint pas Redis si `ioredis` n'est pas déclaré** dans `package.json` (« could not load the optional
  'ioredis' package ») : les tests en mémoire passent, le service ne joint jamais Redis. Seul un banc sur un vrai Redis
  le voit.

- **`docker exec … /opt/kafka/bin/…` depuis Git Bash** : le chemin est réécrit en `C:/Program Files/Git/opt/…`.
  Préfixer `MSYS_NO_PATHCONV=1`.
- **Sur une pile neuve, le consommateur journalise « Unknown topic or partition » une fois**, juste après avoir créé
  `entitlement.changed` : c'est sa relance, pas une panne ; le droit est projeté quelques secondes plus tard
  (STORY-990). Une preuve qui publie un droit doit **attendre la projection** avant d'appeler une route gardée.

- **Un renommage en masse touche aussi les copies à l'octet.** Un `sed` `assurance-service` → `sinistres-service` sur
  `src/` a modifié la copie d'un manifeste ; le test d'empreinte l'a vu. Recopier depuis le blob :
  `git -c core.autocrlf=false show origin/main:manifestes/<code>.manifest.ts > src/modules/<code>/module.manifest.ts`.
- **Le générateur de « barrels » de l'éditeur** recrée des `index.ts` dans le dépôt neuf à chaque passage (huit à la
  fois) : les supprimer avant chaque `tsc`, chaque build d'image et chaque commit.
- **Un heredoc mange les antislashs** d'un `package.json` (`".*\\.spec\\.ts$"` devient invalide) : écrire ces fichiers
  avec l'outil d'écriture, pas en shell.
- **Le client de Confluent sur ce poste** : `npm install --ignore-scripts` suffit au typage, au lint et au build ; les
  tests se jouent dans le stage `verification` (Node 24), en montant `src/` et `test/` pour éviter de reconstruire.
- **Un consommateur sur une pile neuve** : le topic `entitlement.changed` n'existe qu'au premier message, et le groupe
  ne le découvre qu'à la relecture des métadonnées (environ 4 minutes mesurées). Attendre avant de conclure.
- **Une route absente rend 404 avant toute garde** : le refus d'écriture en lecture seule ne se prouve en e2e qu'avec
  une vraie route d'écriture ; en attendant, il est prouvé sur la garde.
- **`git archive` sous `core.autocrlf=true` sort les fichiers en CRLF**, même quand l'index est en LF (`git ls-files
  --eol` : `i/lf`). Pour construire une image de vérification fidèle : `git -c core.autocrlf=false archive HEAD | tar -x`.
  Sinon les empreintes des artefacts JSON sont fausses et le lint compte des dizaines de milliers d'erreurs.
- **`git checkout -- <fichier>` ne réécrit pas un fichier qu'il croit intact** : pour ramener les artefacts en LF dans
  le checkout, les SUPPRIMER puis `git -c core.autocrlf=false checkout -- <dossier>`.
- **Une mutation qui rend un import ou une variable inutilisés rougit par erreur de compilation** (`noUnusedLocals`),
  ce qui ne prouve rien : retirer aussi l'import, ou garder la variable lue.
- **⛔ Le client de Confluent ne crée pas un topic en s'y abonnant** (`kafkajs` le faisait ; `allowAutoTopicCreation`
  vaut pourtant `true` par défaut dans sa couche KafkaJS, et le broker l'autorise). Un topic créé ensuite par son
  producteur n'est vu qu'au rafraîchissement des métadonnées : **5 minutes**. Sur une pile neuve, un read-model rate
  donc les premiers faits : la recette de l'Atelier a rendu 502 (404 « Dossier introuvable »). Les « environ 4
  minutes » relevés en STORY-980 étaient ce même défaut, à tort rangé en simple attente.
  **⛔ Créer le topic ne suffit pas** (STORY-990) : abonné à un topic à peine créé, sans leader encore, le client
  prend « Unknown topic or partition » et attend encore 5 minutes. Mesuré : **291 s** avec `createTopics` seul,
  **6,9 s** en ajoutant `metadataMaxAge: 10_000` au consommateur. Il faut les deux. **Pour B** : même correctif pour
  le catalogue, paiement et notification.
- **Une recette verte ne mesure pas une latence** : la mise en place de la recette dure plus de 5 minutes, donc elle
  passe APRÈS le rafraîchissement des métadonnées et masque ce défaut. Mesurer la latence à part, chronomètre en main,
  sur pile neuve.
- **Une recette sur pile neuve se joue d'un bout à l'autre** : la même recette sur une pile déjà servie passait (les
  topics existaient). Ne conclure qu'avec des volumes neufs.
- **Karapace, juste après son démarrage**, répond 500 « Error while forwarding the request to the master » le temps
  d'élire son maître, même `healthy` : relancer quelques secondes.
- **Docker sous Git Bash** : `docker exec … /opt/kafka/bin/…` est réécrit en `C:/Program Files/Git/opt/…` ; préfixer
  `MSYS_NO_PATHCONV=1`.
- **Le client de Confluent ne crashe pas sur un `eachMessage` qui lève** : il journalise et relit le même message
  (`lib/kafkajs/_consumer.js`). La santé d'un consommateur bloqué se mesure donc aux échecs consécutifs par partition.
- **Un e2e qui pose un dossier directement dans le dépôt doit lui donner une déclaration COMPLÈTE** (STORY-1013) : `vueDeLaDeclaration` fait `new Date(recueLe).toISOString()`, qui lève sur une date absente ; la route rend 500 alors que le service a écrit. Poser `canal`, `typeSinistre`, `recueLe` et `saisieLe`, pas seulement le type.
- **Un motif de test de « 10 caractères au moins » : compter** (STORY-1013) : `trop court` en fait dix et passe ; écrire `trop bref` pour un refus.
- **La suite unitaire de `sinistres` sur MongoDB réel rougit au hasard quand elle tourne en parallèle sur un poste chargé** (STORY-1018 : 5 échecs sur `dossiers.service.spec` en `-w 2`, tests sans rapport ; la même suite seule, `-w 1`, passe 214/214). Rejouer le fichier rouge seul avant de chercher un défaut.
- **Un script de vérification Docker lancé avant une pause de verrou se tue en `kill -9`** : son `trap` supprimerait le verrou d'un autre groupe (STORY-1018).
- **Une regex JS avec `\b` ne voit pas « à »** (STORY-1017) : `\b` est ASCII même avec `u`. Pour une préposition accentuée, `(?<![\p{L}\d])`.
- **Une espace insécable littérale dans une regex fait rougir `no-irregular-whitespace`** (STORY-1017) : écrire `\u00a0\u202f` ; vérifier par `cat -A` (un `\u00a0` dans une chaîne Python non brute remet le caractère).
- **Le checkout `prospera-sinistres-service` porte une autre branche : ne pas y lancer `docker compose up`** (STORY-1017) : exporter la branche par `git archive` et lancer le compose depuis l'export (`COMPOSE_PROJECT_NAME=grp-c-<n>`).
- **Les deux invariants `app.module` / `app-cablage` ne tournent qu'en Node 24** (client Kafka natif) : 5 échecs attendus sous Node 25, verts dans l'image `verification`.
- **Git Bash convertit `-w /w` en `W:/`** (STORY-1016) : `export MSYS_NO_PATHCONV=1` avant un `docker run -v … -w /w`.
- **Un test du banc MongoDB peut rougir au hasard dans la suite complète** (STORY-1003, « réaffecté reste partie », 1016) : le
  fichier rejoué seul en `-w 1` passe (238/238) ; ne pas corriger le code d'une autre story sur ce seul signal.
- **L'outil coupe à 180 s et passe la commande en arrière-plan** (1016) : lancer les scripts de vérification avec
  `run_in_background`, redirigés dans un fichier, et attendre leur notification ; ne jamais enchaîner des `sleep`.

**2026-12-26, STORY-1417 (poste 2), `sinistres` :** `GET /sinistres/listes/{victimes,reparations,sinistres-majeurs}?roleExerce&perimetre&page&limite` ; `GET /sinistres/offres/a-envoyer?page&limite` (champs en plus). Détail : `stories/STORY-1417.md`.

**2026-12-26, STORY-1419 (poste 2), `sinistres` :** tout auteur rendu porte un champ compagnon `…Nom` (« Prénom Nom », `null` si inconnu) ; contacts : `action.faitePar`, `action.faiteParNom`. Détail : `stories/STORY-1419.md`.
