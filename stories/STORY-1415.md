# STORY-1415 : `assurance` lit la police par la lecture réduite et nomme les auteurs « Prénom Nom »

Status: code (poste 2) — fiche écrite le 2026-12-26 **avant le code** ; code rendu le 2026-12-26 : assurance PR **#37** (`MNV-1415`, tête `40610d9`, base `MNV-1404`), non fusionnée.

**Complexité :** moyenne.
**Épic :** EPIC-207 / EPIC-216 — **Dépôt :** `prospera-assurance-service`, branche `MNV-1415` depuis `origin/MNV-1404` (PR #36).
**Ancrage :** AD-1, AD-2, AD-16, AD-26, H-122 ; STORY-1409 (lecture réduite), STORY-1407 (nom des personnes), règle « par Prénom Nom partout ».
**Hors story :** `paiement`, `sinistres`, `liaison-assureur`, `auth-service`, écrans, fichiers Docker.

---

## Pourquoi

Les trois projections que 1404 lit chez `liaison-assureur` exigent désormais des droits que l’accueil n’a pas ; et les
auteurs d’`assurance` s’affichent par un identifiant.

## Critères d’acceptation

| # | Critère |
|:--:|---|
| AC-1 | La police pour la déclaration se lit par **un seul** appel `GET /api/v1/liaison-assureur/echange/declaration/polices/{numeroPolice}`, jeton de l’appelant ; la réponse d’`assurance` garde la même forme |
| AC-2 | Le téléphone arrive masqué et est rendu tel quel (pas remasqué) ; une valeur non masquée n’est pas rendue |
| AC-3 | Lecture refusée, police inconnue, service absent ou réponse illisible : donnée `NON_DISPONIBLE` avec sa raison, jamais un refus |
| AC-4 | Partout où `assurance` renvoie un auteur (provisions, états, export comptable, et aussi PSAP, traités, cessions, coassurance), un champ « Prénom Nom » l’accompagne : `auteurNom`, `parNom`, `saisiParNom`, `par.nom` ; l’export CSV des états écrit le nom |
| AC-5 | Les noms viennent de `POST /api/v1/interne/personnes/noms`, en lots de 200 au plus, avec l’organisation du jeton ; cache 5 minutes |
| AC-6 | Appel en échec, secret absent, nom inconnu ou auteur système : le nom est `null`, la lecture n’échoue pas |

## Décisions retenues par défaut (contestables)

- **D-1415-1** : la route à jeton d’utilisateur (celle que 1409 recommande), pas la route interne à secret : les droits de l’appelant continuent de juger.
- **D-1415-2** : le champ du nom s’ajoute à côté de l’identifiant, sans rien renommer ni retirer : aucun consommateur ne casse.
- **D-1415-3** : un seul point d’ajout (intercepteur des réponses des contrôleurs qui rendent des auteurs) ; les registres gardent l’identifiant, jamais le nom.
- **D-1415-4** : le secret s’appelle `AUTH_JETON_NOMS` côté `assurance` (fiche 1407), égal à `NOMS_JETON_ASSURANCE` d’`auth-service`.
- **D-1415-5** : un échec n’est pas mis en cache ; un `null` répondu par `auth-service` l’est.

## Questions au PO (défaut appliqué)

- **Q-PO-1415-1 — Que dit l’écran quand le nom est `null` ?** Défaut : la mention actuelle (« agent non identifié ») ; le service ne fabrique pas de texte.

## Contrat

Champs neufs, toujours `string | null` : `auteurNom` (à côté de `auteurId`), `parNom` (à côté de `parId` ou d’un `par` en texte), `saisiParNom`, `par.nom`.
Configuration : `AUTH_SERVICE_URL` (déjà là), `AUTH_JETON_NOMS` (32 caractères au moins ; absent : noms `null`).

## Livraison (poste 2, 2026-12-26)

assurance PR **#37**, `MNV-1415` (tête `40610d9`) sur `MNV-1404`, non fusionnée.

- AC-1 à AC-3 : un seul appel à la route réduite ; `masquage.ts` supprimé (le numéro arrive masqué).
- AC-4 à AC-6 : intercepteur sur les neuf contrôleurs qui rendent des auteurs ; le CSV des états écrit le nom.
- **D-1415-6** : « partout » comprend les routes par dossier (sinistres, provisions, provisions techniques) : `enregistreParNom`, `enregistreeParNom`, `evalueParNom`, déclarés à l’OpenAPI.
- **D-1415-7** : le lecteur des noms est fourni par `CommonModule`, global.

Preuves : `tsc` 0, lint 0, build ; 146 suites / 2874 tests (base 146 / 2850) ; e2e 22 suites / 465 (base 21 / 462) ; 19 mutations rouges sur 19 ; aucun mongod, ni Docker.

Reste au poste 1 : intégrer après #36 ; `AUTH_JETON_NOMS` et `AUTH_SERVICE_URL` au compose ; appels réels.
