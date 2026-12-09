---
title: "Épics et stories — SYCEBNL, les associations et les projets (expert-comptable 1.0)"
created: 2026-12-09
demande: "l'utilisateur (08/12) : la 1.0 de l'expert-comptable comprend SYCEBNL (coordination/PLAN-LOT-9-2026-12-08.md §5)"
sources:
  - cadrage-ong-sycebnl-2026-11-23.md (décisions Q1 → Q4)
  - referentiels/ : acte-sycebnl-articles.json, etats-sycebnl-associations.json, etats-sycebnl-projets-smt.json, plan-comptable-sycebnl.json, sycebnl-amorce.json
epics: EPIC-283 (écrit ici) ; EPIC-284 → EPIC-286 (réservés, écrits avec leur première fiche)
stories: STORY-1230, STORY-1231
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
