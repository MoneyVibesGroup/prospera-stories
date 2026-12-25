# STORY-1369 : la notification numérique (dénonciation de la transaction avec preuve de réception)

Status: in-progress (poste 2) — fiche écrite le 2026-12-25 **avant le code**.

**Épic :** EPIC-216 (lot 10) — **Dépôt :** `prospera-sinistres-service` — **Groupe :** C (poste 2).
**Branche :** `MNV-1369`, base `MNV-1368` (PR #62), PR `[poste 2]` non fusionnée.
**Ancrage :** amendement du 25/12 §5 (**J-39 levé et remplacé**, J-50 ; modifie FR-82, FR-86, FR-111, FR-114) ; art. 235 du Code CIMA ; règlement 006/2024 ; FR-135, FR-136 (transition 42) ; FR-141 ; AD-4, AD-16, AD-26.
**Hors périmètre :** le paiement (ordres, règlements, encaissement) ; l'écran (`prospera-app`) ; les autres notifications (mises en demeure) ; la table des transitions.

## Le défaut corrigé

La transition 42 (transaction dénoncée) exige `DENONCIATION_RECUE` et `AUCUN_REGLEMENT_REMIS`, deux constats que **personne ne pose** : elle est refusée à tout dossier, quel que soit le moyen de la dénonciation. L'échéance `DENONCIATION_TRANSACTION` attend le même événement `DENONCIATION_RECUE`, que personne n'émet.

## Ce qui doit être vrai à la fin

| # | Critère |
|:--:|---|
| AC-1 | Une offre corporelle préparée à partir de la date d'effet porte la mention de dénonciation de la version `2026.2`, qui admet les moyens numériques ; la version `2026.1` reste intacte |
| AC-2 | Une offre **déjà partie** garde son texte et se répond comme avant ; une offre préparée avec l'ancien texte et pas encore partie est à préparer à nouveau (`OFFRE_PERIMEE`) |
| AC-3 | Les moyens admis et la preuve que chacun exige sont un paramètre daté (lettre recommandée, recommandé électronique, e-mail, SMS, WhatsApp, main propre) |
| AC-4 | Une dénonciation sans moyen admis, sans preuve de réception de ce moyen, ou sans la pièce versée est refusée (`PREUVE_RECEPTION_ABSENTE`) |
| AC-5 | La dénonciation reçue dans les 15 jours de la signature est versée au dossier, arrête l'échéance et ouvre la transition 42 ; reçue après, elle est versée et dite hors délai, sans effet |
| AC-6 | La transition 42 rend la transaction `DENONCEE` : l'accord ne vaut plus, la décision engagée ne compte plus au cumul, une nouvelle offre peut être préparée |
| AC-7 | La 42 est refusée dès qu'un règlement est remis ; aucune transition de paiement ne passe sur une transaction dénoncée |
| AC-8 | Droit `sinistres:denonciation:recevoir`, portée respectée, chaque acte daté avec son auteur dans la piste |

## Décisions (défaut appliqué)

- **D-1369-1** — Paramètre `offre` `2026.2`, en vigueur au **2026-12-25** (`aConfirmerParUnJuriste`). Versions datées, jamais d'écrasement : chaque offre se relit avec sa version. Au moment de l'envoi (10b), une mention qui n'est plus celle en vigueur fait refuser l'offre : on la prépare à nouveau.
- **D-1369-2** — Les moyens admis sont un paramètre à part (`denonciation-2026.1.json`, en vigueur au 2025-01-01, date d'effet du règlement 006/2024, `aConfirmerParUnJuriste`). Il s'applique quelle que soit la version de l'offre : la règle est favorable à la victime.
- **D-1369-3** — « Versée au dossier » : la pièce (référence et empreinte SHA-256) et la preuve de réception (type et référence) sont rangées en ajout seul sur l'offre acceptée.
- **D-1369-4** — Le délai se compte en jours de calendrier : dans le délai si le jour de réception ne dépasse pas le jour de signature + les 15 jours de la mention (le 15e jour compte).
- **D-1369-5** — `DENONCIATION_RECUE` et `AUCUN_REGLEMENT_REMIS` deviennent des conditions **calculées** (la table ne change pas). `AUCUN_REGLEMENT_REMIS` est faux dès le statut `REGLE` : `sinistres` ne sait pas si un règlement est encaissé (échec fermé).
- **D-1369-6** — La 42 passe l'offre à `DENONCEE`, retire `ACCORD_ENREGISTRE` et passe la décision engagée `SANS_EFFET` (`TRANSACTION_DENONCEE`).
- **D-1369-7** — Dénonciation reçue avant que l'ordre soit passé (`OFFRE_ENVOYEE`) : la table n'ouvre pas la 42 depuis ce statut. L'accord complet reste, pour que la 14 puis la 42 se fassent ; un accord incomplet ne se complète plus (`ACCORD_DENONCE`). La lecture dit l'étape suivante.
- **D-1369-8** — Droit neuf `sinistres:denonciation:recevoir` (ACC, GEST, RESP ; profils par défaut 2026.6). La transition 42 reste à GEST et RESP.

## Questions au PO

- **Q-PO-1369-1** — Rédaction exacte de la mention et date d'effet (J-50) : au juriste. Défaut : le texte `2026.2`, au 2026-12-25.
- **Q-PO-1369-2** — Faut-il un départ direct de `OFFRE_ENVOYEE` vers l'instruction à la dénonciation ? Défaut : non (14 puis 42).
- **Q-PO-1369-3** — Règlement « remis mais non encaissé » (FR-135) : défaut : la 42 est refusée tant que l'encaissement n'est pas connu de `sinistres`.
- **Q-PO-1369-4** — Qui note la dénonciation reçue ? Défaut : accueil, gestionnaire, responsable.

## Contrat

Routes : `GET` et `POST /api/v1/sinistres/dossiers/{id}/denonciation` (moyen, `recueLe`, `preuve{type,reference}`, `piece{reference,empreinte}`, `roleExerce`, `versionLue`, `cleIdempotence`). Refus : `DENONCIATION_SANS_OBJET`, `DENONCIATION_DEJA_ENREGISTREE`, `PREUVE_RECEPTION_ABSENTE`, `DATE_DE_RECEPTION_INVALIDE`, `MOT_INTERDIT`, `ACCORD_DENONCE`. Offre : état neuf `DENONCEE`, champ `denonciations` (ajout seul). Aucune collection, aucun index, aucun fait Kafka neuf.
