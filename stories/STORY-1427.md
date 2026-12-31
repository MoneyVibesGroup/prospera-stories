# STORY-1427 : `ged` — dépôt du rapport par l'expert désigné, recherche d'un dossier par numéro, listes paginées

Status: code (poste 2, 2026-12-26).

**Complexité :** grande. **Dépôt :** `prospera-document-service` (module `ged`). **Lot :** poste 2.
**Dépend de :** STORY-1426 (empilée). Appelle `expertises` (`prospera-sinistres-service`), sans le modifier.
**Écrans :** PRA-114, PRA-115. **Ancrage :** FR-160, FR-162, FR-165, FR-168, FR-174, FR-180 ; AD-8, AD-9, AD-26.
**Hors story :** sorties de chemises et reconstitutions (FR-170, 171, 173 : aucune écriture n'existe dans `ged`), sources
`TELEPHONE` et `COURTIER`, mission médicale, paiement, écrans, Docker.

## Critères d'acceptation

| # | Critère |
|:--:|---|
| AC-1 | `POST /ged/expertises/missions/{missionId}/pieces` (`ged:rapport:deposer`) : l'expert dépose sur sa mission seulement ; le dossier vient de la mission, la source est `PORTAIL_EXPERT`, le type est `PV_EXPERTISE` ou `PHOTOS_SINISTRE` |
| AC-2 | Mission d'un autre, inconnue ou refusée ⇒ 403 `HORS_MISSION` ; `expertises` muet ou non configuré ⇒ 503 ; mission close au dépôt ⇒ 409 ; rien n'est alors écrit |
| AC-3 | La réponse ne porte que la pièce déposée (identifiant, version, type, date) |
| AC-4 | `GET /ged/dossiers?reference=DEC-AAAA-NNNNN` (`ged:dossier:retrouver`) rend l'identifiant et la référence, rien d'autre ; numéro exact seulement |
| AC-5 | Listes paginées, sans écriture au journal : lots, pièces d'un lot avec leur contrôle, dossiers terminés à verser (retard après 75 jours), conservation du fonds (10 ans au moins) |
| AC-6 | Une pièce médicale n'y dit que `DOCUMENT_MEDICAL` à qui n'a pas `ged:sante:consulter` |
| AC-7 | Schémas publiés à l'OpenAPI |

## Décisions

- **D-1427-1** — La désignation se lit chez `expertises` (`GET /expertises/missions/{id}`, jeton de l'expert relayé) : son service juge déjà « sa mission seulement ». Le fait `expertises.mission.changed@1` ne nomme pas l'expert, et le jeton ne porte aucune portée de mission.
- **D-1427-2** — Un appelant qui lit toutes les missions (`expertises:mission:consulter`) ne prouve pas sa désignation par cette lecture : refus (`DESIGNATION_NON_VERIFIABLE`). Il dépose par `ged:piece:recevoir` s'il l'a.
- **D-1427-3** — Dépôt ouvert dans les états `EN_COURS`, `RAPPORT_ATTENDU`, `COMPLEMENT_DEMANDE`.
- **D-1427-4** — Conservation : 10 ans après la clôture ; volets corporel et recours : conservation définitive (défauts du PRD). `ged` ne connaît pas les natures « mortel », « litige », « fraude » : la date rendue est un plancher (« à examiner à partir du »), jamais un droit de détruire.

## Droits neufs

`ged:dossier:retrouver` (ACC NUM GEST GREC RESP), `ged:rapport:deposer` (EXPI EXPE MED).

## Questions au PO

- **Q-PO-1427-1** — Sorties de chemises et reconstitutions : aucune écriture n'existe, donc aucune liste. **Défaut appliqué** : une story à part (FR-170, 171, 173).
- **Q-PO-1427-2** — L'expert relit-il ce qu'il a déposé ? **Défaut appliqué** : non (dépôt seul).

## Livraison (poste 2)

`prospera-document-service` PR #69 (`MNV-1427`, tête `63210ca`, base `MNV-1426`), **non fusionnée**.

- Routes : `POST /ged/expertises/missions/{missionId}/pieces`, `GET /ged/dossiers?reference=`, `GET /ged/lots`, `GET /ged/lots/{lotId}/controles`, `GET /ged/fonds`, `GET /ged/fonds/a-verser` ; manifeste `ged` 1.14.0.
- **Preuves** : suite unitaire 145 suites, 1904 verts, 9 ignorés ; e2e 307/310 au passage complet, puis recensement des routes (STORY-695) corrigé et 2 échecs de charge (délai, ECONNRESET) verts : 82/82 sur les deux fichiers ; tsc 0, lint 0, build ; mutations rouges (deux survivantes tuées par deux assertions ajoutées) ; nouvelles requêtes prouvées sur un mongod jetable, arrêté.
- **Reste au poste 1** : après #68, `SINISTRES_SERVICE_URL` et `AUTH_SERVICE_URL` au compose, `docker compose up`, appel réel à `expertises`, e2e sur la pile, rebase.
