# STORY-1368 : le procès-verbal (réception, relance à l'unité, rectificatif)

Status: in-progress (poste 2) — fiche écrite le 2026-12-25 **avant le code**.

**Épic :** EPIC-216 (lot 10) — **Dépôt :** `prospera-sinistres-service` — **Groupe :** C (poste 2).
**Branche :** `MNV-1368`, base `MNV-1388` (PR #61), PR `[poste 2]` non fusionnée.
**Ancrage :** amendement du 25/12 §6 (**FR-268**, précise FR-44 à FR-46 et FR-141) ; art. 230 du Code CIMA ; AD-8, AD-16, AD-27.
**Hors périmètre :** le paiement ; l'écran (`prospera-app`) ; envoyer le courrier (il est « à imprimer ») ; le fait `ged` lui-même.

## Le défaut corrigé

L'échéance `PROCES_VERBAL_ACCIDENT` attend l'événement `PROCES_VERBAL_RECU`, que **personne n'émet** : elle ne s'arrête jamais, même quand le procès-verbal est au dossier. La durée (2 mois, STORY-1364) ne change pas.

## Ce qui doit être vrai à la fin

| # | Critère |
|:--:|---|
| AC-1 | La réception du procès-verbal, notée par un agent (date, unité de police ou de gendarmerie, numéro) ou par la pièce `RAPPORT_POLICE` / `PROCES_VERBAL` validée par la `ged`, **arrête** l'échéance à la date de première réception ; les jalons à venir ne produisent plus rien |
| AC-2 | Une pièce rejetée au contrôle ne compte plus ; sans autre version valide, le suivi reprend |
| AC-3 | Relance en **un geste** : l'unité déjà connue est reprise, le courrier est prêt (« à imprimer »), l'unité destinataire et l'auteur sont notés ; pas deux fois en 5 jours, sauf dérogation motivée |
| AC-4 | « PV à corriger » se signale avec son motif ; la relance demande alors la rectification |
| AC-5 | Un rectificatif est une **nouvelle version** : aucune version n'est effacée ni réécrite ; son motif est exigé |
| AC-6 | Au corporel automobile, le dossier **avance sans le PV** : complétude, accusé, ouverture, instruction, offre ; le PV manquant ne suspend aucun délai |
| AC-7 | Le PV manquant ou à corriger est une **réserve visible** (vue du dossier, route du PV, fiche de décision) |
| AC-8 | Droit `sinistres:proces-verbal:suivre`, portée respectée, chaque acte daté avec son auteur dans la piste ; aucun nom de victime ni donnée de santé dans le courrier |

## Décisions (défaut appliqué)

- **D-1368-1** — Sont concernés : le corporel automobile, et tout dossier dont les pièces attendues comptent `RAPPORT_POLICE` ou `PROCES_VERBAL`.
- **D-1368-2** — Une saisie sans motif qui ne fait que **remplir des blancs** (unité, numéro, pièce) de la version en vigueur la complète ; sinon c'est une nouvelle version et le motif est exigé. Le scan de `ged` qui suit une saisie manuelle se rattache à elle.
- **D-1368-3** — « PV à corriger » ne rouvre pas le suivi à 2 mois (le PV est reçu) ; la correction se suit par les relances.
- **D-1368-4** — Les relances à l'unité sont tenues **à part** des relances FR-143 : après trois relances sans effet, celles-ci ouvrent le classement sans suite, ce qu'un silence de la police ne doit jamais faire. Même intervalle (5 jours) et même droit de dérogation.
- **D-1368-5** — La relance n'est pas un « contact » de STORY-1388 : celui-ci trace un appel ou une visite **reçus** (assuré, victime, tiers), sans sens sortant ni qualité « police ».
- **D-1368-6** — Courrier : modèle versionné (référence du dossier, date et lieu de l'accident, immatriculation) ; ni nom de victime ni donnée de santé ; pas d'envoi.
- **D-1368-7** — Au corporel automobile, `RAPPORT_POLICE` et `PROCES_VERBAL` ne comptent plus dans « toutes les pièces reçues », ni dans le point de départ de l'offre en cas de décès, ni dans les suspensions pour pièces demandées (le PV vient de l'unité, art. 230, pas de la victime). La pièce reste attendue et demandée.
- **D-1368-8** — Droit neuf `sinistres:proces-verbal:suivre` (ACC, GEST, GREC, RESP ; profils par défaut 2026.5) ; la lecture suit `sinistres:dossier:consulter`.

## Questions au PO

- **Q-PO-1368-1** — Hors corporel automobile (vol, incendie, collision), le PV doit-il aussi cesser de bloquer ? Défaut : non, il reste obligatoire.
- **Q-PO-1368-2** — La rédaction du courrier convient-elle ? Défaut : le modèle 2026.1.
- **Q-PO-1368-3** — L'accueil peut-il noter la réception et relancer ? Défaut : oui.

## Contrat

Routes (préfixe `/api/v1/sinistres/dossiers/{id}`) : `GET proces-verbal`, `POST proces-verbal` (réception ou version), `POST proces-verbal/relance`, `POST proces-verbal/a-corriger`. Champ neuf du dossier `procesVerbal` (versions et relances, en ajout seul) ; aucune collection, aucun index, aucun fait Kafka neuf.
