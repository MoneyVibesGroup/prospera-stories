# STORY-1484 : le recours dans l'échéancier et la file du gestionnaire

Status: in-progress (poste 2, 2027-01-02).

**Complexité :** moyenne. **Épic :** EPIC-212. **Dépôts :** `prospera-sinistres-service`, `prospera-plateforme`.
**Dépend de :** 1424 (le recours). **Écran :** PRA-113.
**Ancrage :** FR-106, FR-108, FR-110, FR-118 ; annexe des notifications (recours créé, relance due, prescription à
90 jours : `GREC`, `RESP`) ; AD-16, AD-27.
**Hors story :** `notification` (aucune entrée ne reçoit ce fait), envoi de courriers, `paiement`, écran, Docker.

## Ce qui existait

Les échéances du recours se calculaient à la lecture du recours (D-1424-8). L'échéancier des délais
(`GET /sinistres/echeancier`), la file et le dossier ne les montraient pas ; l'échéancier à tâches (BullMQ) ne les
connaissait pas ; aucun fait n'était publié.

## Critères d'acceptation

| # | Critère |
|:--:|---|
| AC-1 | `GET /sinistres/echeancier` rend, pour qui a `sinistres:recours:consulter`, les termes des recours ouverts (lettre, relance, réponse à la mise en demeure, audience, sentence, prescription), dossiers clos compris, à part des délais légaux |
| AC-2 | Le sien : qui gère les recours (`recours:gerer`) voit ceux de sa portée ; les autres, ceux de leurs dossiers. La portée réseau s'applique |
| AC-3 | Les lignes de la file du gestionnaire portent la prochaine échéance du recours, « à relancer » et l'alerte de prescription |
| AC-4 | `GET /sinistres/dossiers/{id}/echeances` rend aussi les termes des recours du dossier, avec les jalons constatés |
| AC-5 | L'échéancier à tâches pose et constate, une fois, les jalons du recours (dont la prescription à 90 jours du terme) ; un jalon d'avant l'époque est noté non rejoué |
| AC-6 | `sinistres.recours.changed@1` est publié par l'outbox dans la transaction de chaque écriture et de chaque jalon constaté : état absolu, `versionEtat` croissant, sans aucun nom |
| AC-7 | Le contrat du fait est dans `prospera-plateforme` et le fait publié s'y conforme |

## Décisions

- **D-1484-1** Aucun droit neuf : tout se lit avec `sinistres:recours:consulter`.
- **D-1484-2** Les termes du recours sont une section à part de l'échéancier (comme les rappels, 1388) : ils ne se
  mêlent pas aux compteurs des délais légaux.
- **D-1484-3** La prescription a deux jalons : alerte à 90 jours, puis terme ; toujours « à vérifier ».
- **D-1484-4** `versionEtat` est un compteur propre au fait : un jalon constaté ne change pas la `version` du recours
  (un geste en cours n'est pas périmé par une échéance qui tombe).
- **D-1484-5** La cloche : `notification` ne reçoit aujourd'hui aucun message de ce genre (listes fermées). Le fait est
  publié ; sa consommation est demandée à `notification`.
