# STORY-1401 : le registre des réclamations et la file de décision

Status: code (poste 2, 2026-12-26).

**Complexité :** moyenne. **Épic :** EPIC-213 — **Dépôt :** `prospera-sinistres-service`.
**Lot :** poste 2 (demandes de PRA-105 et PRA-106). **Dépend de :** 1326, 1345, 1365, 1385, 1397, 1400.
**Ancrage :** FR-78, FR-79, FR-156, AD-8 (santé), AD-26 (portée).
**Hors story :** `paiement`, `machine/table.ts`, tout écran, l'envoi par `notification`.

> Fiche écrite après le premier lot de code (le registre), avant la file de décision.

## Critères d'acceptation

| # | Critère | Preuve |
|:--:|---|---|
| AC-1 | Registre et alertes : numéro du dossier, réclamant (nom masqué au corporel à qui ne lit pas la santé), termes, envois, jours de retard | tests, e2e |
| AC-2 | Parts sur 12 mois : accusées à temps, répondues à temps, fondées ; rien à juger donne `null`, jamais 0 % | tests |
| AC-3 | File `validation` : évalué, provision, écart, montant de l'expert, terme de l'offre, auteur de la soumission ; un montant inconnu garde son état | tests |
| AC-4 | Le nom à côté de chaque identifiant d'auteur (fiche, renvois, visas, comité, offre et ses réponses) ; inconnu du registre : identifiant seul | tests |
| AC-5 | Séance : victime par dossier selon le droit santé et fraude ; président nommé | tests |
| AC-6 | Les gestes du comité annoncés sont ceux que les commandes acceptent | tests |
| AC-7 | Schémas de réponse publiés (réclamations, décision, offres, comité), vérifiés contre les réponses réelles | tests, e2e |

## Contrat

- `GET sinistres/reclamations` : lignes `+dossierNumero, reclamant {qualite, nom?}, santeMasquee?, termes, accuseeLe?,
  repondueLe?, joursDeRetard` ; `+taux {du, au, recues, accuseesATemps, reponduesATemps, fondees}` ({nombre, sur,
  pourcentage|null}). `GET …/alertes` : `+dossierNumero, reclamant, santeMasquee?`.
- `GET sinistres/files/validation` : `lignes[].aValider {evalue, provision {etat, montant}, ecart, expert,
  termeDeLOffre?, soumis?}`.
- `GET …/dossiers/{id}/decision` : `composeeParNom`, `renvois[].parNom`, `decisions[].parNom|delegantNom`,
  `comite[].parNom`. `GET …/offre` : `prepareParNom`, `gestionnaireNom`, `parNom` sur l'envoi et les réponses.
- Comité : `dossiers[].volet|victimes|santeMasquee|gestes {voter, decider, exclu?}`, `presidentNom`,
  `convoqueeParNom`, `gestes {ouvrir, cloturer}` ; composition `+gestes.composer` ; liste des séances
  `+gestes.convoquer`.
- Schémas OpenAPI de réponse sur les routes ci-dessus et les actes des réclamations et du comité.
- Aucune route, aucun droit, aucun fait Kafka neuf.

## `notification` (intention, non codée)

L'accusé et la réponse sont aujourd'hui **constatés** par l'agent. Leur envoi passera par le module `notification`
(demande d'envoi avec canal, destinataire et pièce jointe) quand il sera branché ; l'envoi rendra alors `envoyeLe` et
`canal`. Rien n'est codé ni publié.

## Décisions retenues (contestables)

- **D-1401-1** : le réclamant suit la règle existante : le nom d'une victime d'un corporel est une donnée de santé.
- **D-1401-2** : parts sur 12 mois des réclamations reçues depuis un an, sur toute la portée de l'agent (les filtres du
  registre ne les changent pas) ; un terme n'est jugé qu'une fois l'envoi fait, le terme passé ou la réclamation close ;
  la réponse vaut accusé (D-1326-5).
- **D-1401-3** : jours de retard depuis le plus ancien terme encore dépassé, escalade comprise.
- **D-1401-4** : écart = évalué moins provision ; expert = chiffrage de l'évaluation arrêtée, sinon des missions
  validées ou arbitrées ; terme de l'offre = la ligne légale, sinon l'interne.
- **D-1401-5** : noms du registre des gestionnaires et des affectations ; au comité, ceux de la composition d'abord.
- **D-1401-6** : aucun droit d'écriture neuf : la composition se juge sur `sinistres:comite:composer`, les présents et la
  décision sur la présidence (droit de signature), le vote sur le siège. L'écran lit les `gestes`.
- **D-1401-7** : les blocs figés profonds (points de la fiche, postes d'une offre, procès-verbal) restent libres au schéma.

## Questions au PO

- **Q-PO-1401-1** : le registre et les séances nomment une victime à qui lit la santé sans écrire de ligne de
  consultation (comme les files ; le registre ne trace que les refus). *Défaut appliqué : inchangé.*
- **Q-PO-1401-2** : un membre du comité sans droit santé délibère sans le nom de la victime d'un corporel. *Défaut
  appliqué : masqué.*

## Livraison (poste 2)

- `prospera-sinistres-service` PR #68, branche `MNV-1401`, tête `d8cec22`, base `MNV-1400`, non fusionnée.
- **Prouvé :** `tsc` 0, lint 0 sur les fichiers suivis, build ; 154 suites + 1 sautée, 3409 verts + 1 sauté ; e2e
  21 suites, 118/118 ; 14 mutations rouges. Sans Docker. Les schémas sont vérifiés contre les réponses réelles (e2e
  pour les réclamations, la décision et les offres ; tests de service pour le comité et les offres).
- **Reste au poste 1 :** `docker compose up`, câblage de `LectureDeLaProvision` dans `FilesService` avec
  `assurance` réel, e2e sur la pile, rebase ; `prospera-app` régénère ses types et lit `aValider`, les noms et les
  `gestes`.
