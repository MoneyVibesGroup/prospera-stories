# STORY-1419 : les noms des personnes, et « rappelé par »

Status: code (poste 2, 2026-12-26).

**Complexité :** moyenne. **Épic :** EPIC-214 / 216 — **Dépôt :** `prospera-sinistres-service`.
**Lot :** poste 2 (suite de STORY-1407). **Dépend de :** 1407 (contrat), 1401, 1417 (tête de pile `MNV-1417`).
**Ancrage :** AD-16, AD-26 ; D-1381 (un acte de fraude tu reste sans auteur).
**Hors story :** `paiement`, tout écran, tout fichier Docker, les noms dans les phrases de refus.

## Critères d'acceptation

| # | Critère | Preuve |
|:--:|---|---|
| AC-1 | Toute réponse du module qui porte l'identifiant d'un auteur porte aussi son nom « Prénom Nom » | tests, e2e |
| AC-2 | Le registre des gestionnaires (et les affectations) reste la source quand il sait ; `auth-service` ne nomme que le reste, en un lot, gardé 5 minutes | tests |
| AC-3 | Identifiant inconnu : nom `null`, sans erreur ; panne ou secret absent : la lecture aboutit, nom `null` | tests, e2e |
| AC-4 | Aucun nom dans un fait Kafka, dans le dossier rangé ni dans un journal technique | tests |
| AC-5 | Un auteur tu (acte de fraude que le lecteur ne lit pas) le reste | tests, e2e |
| AC-6 | Les contacts portent `action.faitePar` et `action.faiteParNom` (« Rappelé le … par … ») | tests |
| AC-7 | Les champs de nom sont publiés à l'OpenAPI | e2e |

## Contrat

- À côté de chaque auteur : `par` → `parNom` ; `xxxPar` → `xxxParNom` ; `acteurId` → `acteurNom` (`nom` dans un objet
  `par`) ; `auteurId` → `auteurNom` ; `delegantId` → `delegantNom` ; `presidentId` → `presidentNom` ;
  `gestionnaireId` → `gestionnaireNom` ; `assigneA` → `assigneNom` ; `agentId` → `nom` ; `{id, nom: null}` sous `par`
  ou `traitant` → `nom` rempli. Type `string | null`.
- Contacts : `action.faitePar`, `action.faiteParNom`.
- Registre des sinistres exporté : l'auteur inconnu du registre est nommé par `auth-service`.
- Configuration neuve `AUTH_JETON_NOMS` (= `NOMS_JETON_SINISTRES` d'`auth-service`), avec `AUTH_SERVICE_URL`.
- Aucun droit, aucune collection, aucun fait Kafka neuf.

## Décisions retenues (contestables)

- **D-1419-1** : les noms sont posés à la sortie du serveur (un intercepteur pour tout le module), pas dans chaque
  lecture : aucune route ne peut l'oublier, et rien n'est rangé ni publié avec un nom.
- **D-1419-2** : le registre des gestionnaires passe d'abord ; un nom déjà posé par une lecture n'est jamais remplacé.
- **D-1419-3** : les exports qui ne nommaient personne (journal, piste d'audit, archive CRCA) gardent les identifiants :
  leurs colonnes sont un format.

## Questions au PO

- **Q-PO-1419-1** : faut-il des noms dans les exports du journal, de la piste d'audit et de l'archive CRCA ? *Défaut
  appliqué : non.*

## Livraison (poste 2)

- `prospera-sinistres-service` PR #70, branche `MNV-1419`, tête `2b42e74`, base `MNV-1417`, non fusionnée.
- Aucune route nouvelle, manifeste inchangé. Les réponses portent des champs compagnons `…Nom` (nuls si inconnus).
- **Prouvé :** `tsc` 0, lint 0, build ; 156 suites + 1 sautée, 3 442 verts + 1 sauté (MongoDB en jeu de répliques hors
  dépôt) ; e2e 23 suites, 128/128 ; 14 mutations rouges. Sans Docker, Kafka et auth-service doublés.
- **Reste au poste 1 :** `AUTH_JETON_NOMS` (= `NOMS_JETON_SINISTRES`) et `AUTH_SERVICE_URL` au compose ;
  `docker compose up` ; appel réel à auth-service ; rebase ; `prospera-app` régénère ses types.
