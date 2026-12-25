# STORY-1380 : la provision à zéro quand la fraude est confirmée

Status: in-progress (poste 2) — fiche écrite le 2026-12-25 **avant le code**.

**Complexité :** moyenne à forte (première écriture de provision par le système ; idempotence et ordre d'arrivée entre deux topics ; cession et coassurance recalculées ; exception du corporel)

**Épic :** EPIC-215 — **Dépôt :** `prospera-assurance-service` (module `assurance`).
**Lot :** poste 2, demande de STORY-1350. **Dépend de :** 994 (mouvements), 1337, 1338 (cession, coassurance), 1339 (PSAP), 1340 (export), 1350 (le fait).
**Ancrage :** FR-133, FR-121 (art. 237), AD-11, AD-16.
**Contrats :** `sinistres.fraude.confirmee@1` (plateforme PR #84) ; `assurance.provision.changed@1` amendé (motif `FRAUDE_CONFIRMEE`, origine `SYSTEME` ; plateforme PR #85).
**Hors story :** `paiement` (aucun fait consommé, aucune ligne modifiée), la notification de la direction (B), l'acte d'arbitrage d'un corporel, tout écran.

---

## Pourquoi

Une fraude confirmée laisse aujourd'hui sa provision dans la PSAP et dans les cessions. Par AD-11, seul `assurance` peut l'écrire.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | `assurance` consomme `sinistres.fraude.confirmee@1` (groupe `assurance.sinistres-fraude`) ; un message illisible est écarté, jamais levé | tests, contrat copié à l'octet |
| AC-2 | Dossier non corporel avec une provision : un mouvement daté ramène la provision à 0, motif `FRAUDE_CONFIRMEE`, origine `SYSTEME`, auteur `systeme:assurance`, rattaché à l'`eventId` du fait ; sans provision, aucun mouvement | tests, mutations |
| AC-3 | **Idempotent** : le fait rejoué ne crée ni second mouvement ni seconde cession | tests, mutations |
| AC-4 | La cession aux réassureurs et la part des coassureurs sont recalculées par le point unique de 1337/1338, dans la même écriture | tests, mutations |
| AC-5 | `CORPOREL` : provision intouchée ; le dossier est signalé « à arbitrer » dans l'état PSAP (liste, colonne de la ligne et du CSV) et dans la réponse de l'export comptable | tests, e2e, mutations |
| AC-6 | La PSAP à une date antérieure à la remise à zéro garde l'ancienne provision et ne porte aucun signal | tests, e2e, mutations |
| AC-7 | L'export comptable propose la reprise de provision et la reprise de cession, libellées | tests |
| AC-8 | **Ordre d'arrivée** : une proposition antérieure à la confirmation qui arrive après le fait est rejetée (`ANTERIEURE_A_LA_FRAUDE`), une décision du `RESP` sur elle aussi (`PROPOSITION_PERIMEE`) ; une proposition postérieure s'écrit | tests, mutations |

## Décisions retenues par défaut (contestables)

- **D-1380-1** : `dateValeur` = `confirmeeLe` ; `effectiveLe` = l'instant d'enregistrement (comme tout mouvement, D-1339-3).
- **D-1380-2** : la confirmation est gardée dans `assurance_provisions_fraudes` (une par dossier), écrite avec le mouvement dans une transaction.
- **D-1380-3** : deux topics, aucun ordre entre eux : la confirmation gardée juge les propositions qui arrivent en retard.
- **D-1380-4** : une proposition postérieure à la confirmation reste (une personne l'a proposée) ; le système ne l'écrase pas, même si le fait arrive après elle.
- **D-1380-5** : la remise à zéro ne compte pas dans le seuil glissant (D-994-3) : le cumul repart d'elle.
- **D-1380-6** : le signal d'un corporel reste tant que sa provision à la date lue n'est pas nulle.
- **D-1380-7** : le signal est dans la réponse JSON de l'export, pas dans son CSV d'écritures (un fichier importé en comptabilité).

## Questions au PO (défaut appliqué)

- **Q-PO-1380-1 — Un corporel peut-il être remis à zéro, et par quel geste ?** Défaut : jamais par le système ; la direction le fait par une révision ordinaire proposée dans `sinistres`.
- **Q-PO-1380-2 — Une proposition de provision postérieure à la confirmation ?** Défaut : écrite (défaut de la demande de 1350).
- **Q-PO-1380-3 — Le volet `RECOURS` est-il remis à zéro ?** Défaut : oui (tout ce qui n'est pas `CORPOREL`).
