---
title: "Épics et stories — SYCEBNL, les associations et les projets (expert-comptable 1.0)"
created: 2026-12-09
demande: "l'utilisateur (08/12) : la 1.0 de l'expert-comptable comprend SYCEBNL (coordination/PLAN-LOT-9-2026-12-08.md §5)"
sources:
  - cadrage-ong-sycebnl-2026-11-23.md (décisions Q1 → Q4)
  - referentiels/ : acte-sycebnl-articles.json, etats-sycebnl-associations.json, etats-sycebnl-projets-smt.json, plan-comptable-sycebnl.json, sycebnl-amorce.json
epics: EPIC-283, EPIC-284, EPIC-285 (écrits ici ; EPIC-285 avec STORY-1235) ; EPIC-286 (réservé, écrit avec sa première fiche)
stories: STORY-1230, STORY-1231, STORY-1232, STORY-1235
---

# SYCEBNL — les associations et les projets

Les fiches détaillées (`stories/STORY-*.md`) s'écrivent juste avant de coder. Ce fichier ne porte que ce que le plan du
lot 9 (§5.3, §5.5) arrête, pour qu'une fiche suivante n'ait pas à le redire.

## EPIC-283 — SYCEBNL : le paquet, le type d'entité, le plan

*En tant qu'expert-comptable qui tient des associations, des églises, des fondations et des projets financés, j'ouvre
leur dossier sous leur référentiel, l'Acte uniforme SYCEBNL (en vigueur depuis le 1er janvier 2024), et non sous le
SYSCOHADA des entreprises.*

| Story | Objet | Pts | Dépôts | Dépend de |
|---|---|:--:|---|---|
| **STORY-1230** | paquet `sycebnl@1.0`, famille « associations et ordres professionnels » : plan de 1 130 comptes, postes du bilan et du compte de résultat, table de passage officielle (JO, p. 395-396), contrôles par classe et d'équilibre ; demande « a » à B (le plan dans `prospera-comptabilite-service`) | 8 | `bilan-service`, `balance-service` | — |
| **STORY-1231** | type d'entité `EBNL` et sa famille (association / projet), formes juridiques, résolution de référentiel, tag de balance `SYCEBNL` | 5 | `dossier-service` (passation limitée), `balance-service` | 1230 |

Décisions du plan (§5.5, D-L9-2) : un type `EBNL` et une **famille** en attribut ; le suffixe de bailleur accepté à
l'import et lu sur le compte racine (STORY-1263) ; le bénévolat au SMIG du paquet, modifiable par dossier (STORY-1264).

Ce que l'épic ne fait pas : les états eux-mêmes (bilan, compte de résultat, TFT, notes : STORY-1232, EPIC-284), le SMT
(1233), les projets de développement (1234), le registre des donateurs, le fiscal et la liasse (1235 → 1237, EPIC-285).

## EPIC-284 — SYCEBNL : les états des associations, du SMT et des projets

*En tant qu'expert-comptable qui tient une association, une petite association ou un projet financé, je produis ses
états financiers selon l'Acte uniforme SYCEBNL : ceux que l'art. 4 et les modèles du JO prévoient pour sa famille et
son système.*

| Story | Objet | Pts | Dépôts | Dépend de |
|---|---|:--:|---|---|
| **STORY-1232** | états des associations : bilan, compte de résultat, TFT (JO p. 348), notes (p. 350-394), contrôles ; paquet d'états `etats-sycebnl-associations@1.0` posé sur `sycebnl@1.0`, choisi par la famille du dossier | 8 | `bilan-service` | 1230, 1231 |
| STORY-1233 | SMT des EBNL : règle de taille par ressource (art. 6), journal de trésorerie, états SMT | 5 | `bilan-service`, `balance-service` | 1232 |
| STORY-1234 | projets de développement : emplois-ressources, compte d'exploitation, réconciliation | 8 | `bilan-service` | 1232 |
| STORY-1262 (lot 10) | budget par projet et par ligne, engagements, tableau d'exécution budgétaire (note 35) | 8 | `bilan-service` | 1234 |
| STORY-1263 (lot 10) | suivi par bailleur : suffixe de compte, compte racine, états par bailleur | 5 | `balance-service`, `bilan-service` | 1232 |

Règle de l'épic (STORY-1232, D-1232-1 et D-1232-8) : les états vivent dans des **paquets d'états** à part, posés sur le
paquet comptable `sycebnl@1.0` qui ne change pas ; un pont `référentiel@version|famille` (puis système) choisit le
paquet d'états d'un dossier ; sans pont, refus nommé `409 ETATS_EBNL_NON_SERVIS`.

## EPIC-285 — SYCEBNL : le registre des donateurs, le fiscal, la liasse, la recette

*En tant qu'expert-comptable qui tient une association ou un projet financé, je tiens son registre des donateurs signé,
je connais ses obligations fiscales au Togo et je remets une liasse SYCEBNL figée, versionnée et exportable.*

| Story | Objet | Pts | Dépôts | Dépend de |
|---|---|:--:|---|---|
| **STORY-1235** | registre des donateurs (art. 17) : écritures numérotées sans trou, signées par le représentant légal sous un droit, chaîne d'empreintes, rapprochement informatif avec le poste `RC`, export PDF et XLSX ; module `ebnl` (D-L9-4) | 5 | `bilan-service` | 1231 |
| STORY-1236 | obligations fiscales des EBNL au Togo | 5 | `prospera-fiscal-service` | 1235 |
| STORY-1237 | liasse SYCEBNL : export PDF et XLSX, figée et versionnée | 5 | `bilan-service` | 1232 → 1234 |
| STORY-1264 (lot 10) | contributions volontaires en nature (classe 9, note 1), bénévolat au SMIG du paquet | 3 | `bilan-service` | 1232 |
| STORY-1238 (lot 10) | recette SYCEBNL : association (normal), petite association (SMT), projet avec budget et deux bailleurs | 3 | `prospera-recette` | 1237, 1262 → 1264, FE-180, FE-189 |

Règle de l'épic (STORY-1235, D-1235-1) : ce qui est propre aux EBNL et n'est pas un état financier (registre, budget)
vit dans le module `ebnl` de `bilan-service`, refusé à tout dossier qui n'est pas `EBNL` (`409 …_HORS_EBNL`).
