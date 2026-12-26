# STORY-1424 : le recours — liste, mise en demeure, négociation, contentieux

Status: code (poste 2, 2026-12-26).

**Complexité :** grande. **Épic :** EPIC-212 — **Dépôt :** `prospera-sinistres-service`.
**Lot :** poste 2. **Dépend de :** 1392 (partie adverse), 1419 (tête de pile `MNV-1419`). **Écran :** PRA-113.
**Ancrage :** FR-32, FR-104, FR-106, FR-108 → FR-118 ; UJ-5 ; AD-4, AD-17, AD-26.
**Hors story :** `paiement` (rien n'est consommé), encaissements (FR-117), IA (FR-120), envoi par `notification`, fait
`sinistres.recours.changed@1`, rôle `CPT`, tout écran, tout fichier Docker.

## Ce qui existait

Le droit `sinistres:recours:gerer`, la condition `RECOURS_QUALIFIE` de la transition 22 (aucun juge : la clôture était
impossible), les échéances de référentiel `RELANCE_RECOURS` et `PRESCRIPTION_RECOURS` (aucun événement ne les arrête),
la partie adverse et la carte brune (1392). Ni agrégat, ni machine, ni route de recours.

## Critères d'acceptation

| # | Critère |
|:--:|---|
| AC-1 | Un dossier ouvert avec un tiers en cause reçoit un recours `A_QUALIFIER` sans geste, avec sa lettre de mise en cause à préparer ; les dossiers d'avant sont rattrapés au démarrage |
| AC-2 | « Aucun tiers en cause » se note avec un motif ; un recours ouvert ou cette décision remplit `RECOURS_QUALIFIE` |
| AC-3 | Machine propre au recours (R1 → R15), en donnée versionnée : hors table refusé, condition nommée, motif, séparation des tâches ; `machine/table.ts` intacte |
| AC-4 | Montant réclamé = base × part du tiers (arrondi au franc inférieur), base payée attestée, sinon évaluée et dite indicative ; montant obtenu = montant de l'accord ; encaissé « non installé · Paiement » |
| AC-5 | Lettre depuis un modèle versionné, envoi tracé (canal, preuve), relance à 15 jours, arrêtée par la réponse |
| AC-6 | Mise en demeure : rédigée, validée par un autre, envoyée avec preuve ; sans preuve de réception, pas de réception confirmée ; sans réponse au terme de 30 jours |
| AC-7 | Négociation : offres et contre-offres jamais écrasées, écart en FCFA et en %, refus motivé, accord avec pièce |
| AC-8 | Contentieux : juridiction, avocat, audiences, issue ; arbitrage entre assureurs ; abandon proposé par l'un, décidé par un autre |
| AC-9 | Liste paginée sans ouverture au journal : assuré, compagnie adverse, étape, montants, prochaine échéance, prescription (terme indicatif, alerte à 90 jours) |
| AC-10 | Tout passe par `peut()` ; auteurs « Prénom Nom » ; schémas publiés à l'OpenAPI ; portée réseau appliquée |

## Décisions

- **D-1424-1** Le recours est un agrégat à part (`sinistres_recours`), jamais un statut du dossier ; une écriture du
  recours ne touche pas le dossier. `RECOURS_QUALIFIE` se juge au moment de la transition, sans écrire au dossier.
- **D-1424-2** Droits : `recours:consulter` (GEST, GREC, RESP, DG, DT, AUD), `recours:qualifier` (créer, « aucun
  tiers » : GEST, GREC, RESP), `recours:gerer` (GREC, RESP), `recours:valider` (RESP). Profils 2026.7.
- **D-1424-3** La portée d'un recours est la portée réseau du dossier ; la portée de volet ne s'applique pas (le recours
  porte sur un dossier matériel ou corporel que `GREC` ne voit pas par son volet).
- **D-1424-4** R1, R2, R3 se franchissent seuls quand la donnée arrive (débiteur, pièce probante), au nom de celui qui
  l'a notée. Les autres sont des gestes.
- **D-1424-5** `paiement` absent : le paiement de l'assuré (`PAIEMENT_ASSURE`) se constate à la main (montant, date,
  référence), comme le chèque saisi à la main (FR-221). R14 reste fermé (`NON_INSTALLE`).
- **D-1424-6** La mise en demeure envoyée franchit R7 ; une offre ou une réponse du débiteur franchit R8.
- **D-1424-7** Prescription : survenance + 730 jours (paramètre), alerte à 90 jours, jamais « prescrit ».
- **D-1424-8** Les échéances se calculent à la lecture ; l'échéancier et la cloche ne sont pas alimentés.
- **D-1424-9** Concurrence par `versionLue` (refus `ETAT_PERIME`).

## Questions au PO (défaut appliqué)

- **Q-PO-1424-1** Le constat à la main du paiement de l'assuré suffit-il pour envoyer la réclamation ? Défaut : oui.
- **Q-PO-1424-2** `GEST` lit-il les recours et note-t-il « aucun tiers » ? Défaut : oui.
- **Q-PO-1424-3** Arbitrage entre assureurs automobiles actif ? Défaut : oui (H-088).
- **Q-PO-1424-4** Au corporel, la négociation d'un recours reste-t-elle chiffrée à la main ? Défaut : oui (H-089 ne vise
  que l'IA).

## Contrat

- `GET /api/v1/sinistres/recours` (`roleExerce`, `etape`, `aRelancer`, `alerte`, `page`, `limite`).
- `GET|POST /api/v1/sinistres/dossiers/{id}/recours`, `POST …/recours/aucun-tiers`, `GET …/recours/{recoursId}`.
- `POST …/recours/{recoursId}/` : `qualifier`, `paiement-assure`, `soumettre`, `valider`, `renvoyer`, `courriers`,
  `courriers/{courrierId}/valider|envoyer|reception`, `relances`, `reponse`, `offres`, `offres/refuser`, `accord`,
  `contentieux`, `contentieux/actes`, `arbitrage`, `abandon/proposer`, `abandon/decider`.
- Collections `sinistres_recours` (unique `organisationId, recoursId` ; unique `organisationId, dossierId, debiteurCle`)
  et `sinistres_recours_sans_tiers` (unique `organisationId, dossierId`).

## Livraison (poste 2)

- `prospera-sinistres-service` PR #71, branche `MNV-1424` (tête `015a075`), base `MNV-1419` (#70). Non fusionnée.
- Preuves, sans Docker et Kafka doublé : `tsc` 0, lint 0, build ; suite complète 3 481 verts et 1 sauté sur MongoDB
  réel (référence 3 442 et 1) ; e2e 132/132 ; 20 mutations rouges sur 20.
- Corrigé à la source : `RECOURS_QUALIFIE` sans juge ; `ouNul` sans `null` dans les énumérations publiées.

**Écarts :** pas de fait `sinistres.recours.changed@1` ; échéancier et cloche non alimentés ; `GREC` n'ouvre toujours pas
la fiche d'un dossier matériel (la vue du recours en donne le résumé) ; paiement de l'assuré constaté à la main ; R14 et
encaissements « non installé · Paiement » ; IA et envoi par `notification` non branchés ; rôle `CPT` et FR-117 hors
story ; réclamation complémentaire non traitée quand le payé dépasse le validé.

**Reste au poste 1 :** rebase après #70, `docker compose up`, e2e sur la pile, types et écran PRA-113 de
`prospera-app`.
