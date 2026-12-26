# STORY-1404 : lire une police par son numéro pour pré-remplir la déclaration

Status: code (poste 2) — fiche écrite le 2026-12-26 **avant le code** ; code rendu le 2026-12-26 : assurance PR **#36** (`MNV-1404`, tête `1ef641d`, base `MNV-1395`), non fusionnée.

**Complexité :** moyenne (lecture seule ; une lecture d'un service voisin).

**Épic :** EPIC-207 / EPIC-208 — **Dépôt :** `prospera-assurance-service` (module `assurance`).
**Dépend de :** 984 (projections de `liaison-assureur`), 993 (copie des contrats), 1001 (recevabilité), 1367 (droits). Base `MNV-1395`.
**Ancrage :** FR-186, FR-187, AD-1, AD-2, AD-16 (D-993-1), AD-26, H-122 ; demande de PRA-104 (l'écran de déclaration fait saisir le contrat à la main) ; règle du PO « tout pré-rempli ».
**Hors story :** `paiement`, tout écran, `prospera-sinistres-service`, `liaison-assureur`, tout fichier Docker.

## D'où viennent les données

| Donnée | Source |
|---|---|
| période, statut, branche, produit, garanties, type de l'intermédiaire | copie de lecture d'`assurance` (faits `liaison-assureur.*.recu`) |
| nom de l'assuré, téléphone, immatriculation, nom du courtier | **projection de `liaison-assureur`**, lue à la demande par sa route de lecture |

Le nom, le téléphone et l'immatriculation **ne peuvent pas** être dans la copie : aucun fait ne porte de donnée personnelle (AD-16, D-993-1). La source qui les tient est `liaison-assureur`, et AD-2 prévoit sa route de lecture. Rien n'est recopié ni rangé.

## Critères d'acceptation

| # | Critère | Preuve |
|:--:|---|---|
| AC-1 | `GET /api/v1/assurance/polices/{numero}/declaration?date=` rend assuré, période, couverture à la date, produit, branche, garanties, véhicule (automobile), téléphone masqué, courtier | tests, e2e |
| AC-2 | Couverture à la date du sinistre : `EN_VIGUEUR`, `SUSPENDUE`, `RESILIEE`, `ECHUE`, `PAS_ENCORE_EN_VIGUEUR`, `A_VERIFIER`, chacune avec sa phrase | tests, mutations |
| AC-3 | Police inconnue (ou d'une autre organisation) : `404 POLICE_INCONNUE_DU_LC` avec sa phrase | tests, e2e |
| AC-4 | Le téléphone n'est jamais rendu en clair ; pièce d'identité et date de naissance jamais rendues | tests, mutations |
| AC-5 | `liaison-assureur` absent, muet ou sans la donnée : `200`, la donnée est `NON_DISPONIBLE` avec sa raison | tests, mutations |
| AC-6 | Droit `assurance:police:consulter` jugé par `peut()` ; refus `DROIT_INSUFFISANT_POLICE` ; `auth-service` muet : refus | tests, e2e, mutations |
| AC-7 | Date absente : aujourd'hui ; illisible ou à venir : `400 DATE_SINISTRE_INVALIDE` | tests |
| AC-8 | La recevabilité (STORY-1001) juge le contrat à la date du sinistre avec la même règle | tests, mutations |
| AC-9 | Schéma de réponse publié à l'OpenAPI ; `Cache-Control: no-store` ; rien n'est écrit | e2e |

## Décisions retenues (contestables)

- **D-1404-1** : l'identité se lit à la demande chez `liaison-assureur` (`GET /api/v1/liaison-assureur/echange/projections/{objet}/{cle}`), avec le jeton de l'appelant ; jamais rangée ni journalisée. Réglage `LIAISON_ASSUREUR_SERVICE_URL`.
- **D-1404-2** : la déclaration n'attend pas le logiciel de la compagnie (AD-1) : toute lecture manquée donne `NON_DISPONIBLE` et une phrase, jamais un refus.
- **D-1404-3** : un droit neuf, `assurance:police:consulter` ; profils par défaut `ACC`, `GEST`, `GREC`, `RESP`, `DG`.
- **D-1404-4** : le nom est en clair (comme sur la fiche du dossier) ; le téléphone est masqué (H-122, deux derniers chiffres, indicatif devant). Aucune route de révélation ici, donc aucune trace de révélation.
- **D-1404-5** : la version de la police retenue est la dernière dont la date de valeur précède le sinistre et dont la période le couvre ; à défaut la courante. `EXPIREE` se juge sur la période. Une suspension ou une résiliation datée après le sinistre, sans version antérieure : `A_VERIFIER`.
- **D-1404-6** (défaut corrigé à la source) : la recevabilité jugeait le contrat sur le statut **d'aujourd'hui** : une police échue depuis le sinistre était dite « non valide ». Elle prend la même règle ; point neuf `ETAT_DE_LA_POLICE_A_VERIFIER` (réserve, jamais un refus).
- **D-1404-7** : le courtier n'est rendu que si l'intermédiaire est de type `COURTIER`.
- **D-1404-8** : garanties dans leur version courante (code, libellé, statut, délai de déclaration).

## Questions au PO (défaut appliqué)

- **Q-PO-1404-1 — « Le petit assureur » ?** Aucun rôle de ce nom au catalogue. Défaut : le dirigeant (`DG`) reçoit le droit.
- **Q-PO-1404-2 — Pré-remplir le téléphone du déclarant ?** Défaut : non ; masqué seulement (le déclarant n'est pas toujours l'assuré).
- **Q-PO-1404-3 — La route des projections de `liaison-assureur` rend l'assuré entier** (pièce d'identité, naissance) à tout membre de l'organisation qui a le module. Défaut : inchangé ici ; demande au groupe titulaire de la juger sur un droit (à donner aussi à l'accueil).

## Contrat

`GET /api/v1/assurance/polices/{numero}/declaration[?date=AAAA-MM-JJ]` →
`{numeroPolice, source: 'LC', lueLe, etatDeLecture, dateSinistre, couverture: {etat, phrase}, periode: {dateEffet?, dateEcheance?}, produit?: {code, libelle?}, branche?, garanties: [{code, libelle?, statut, delaiDeclarationJours?}], assure: {etat, nom?, type?, telephoneMasque?, motif?, message?}, vehicule?: {etat, immatriculation?, motif?, message?}, courtier?: {etat, nom?, motif?, message?}}`.

Refus : `POLICE_INCONNUE_DU_LC` (404), `DROIT_INSUFFISANT_POLICE` (403), `DATE_SINISTRE_INVALIDE` (400). Aucune collection, aucun index, aucun fait.

---

## Livraison (poste 2)

**Base :** `origin/MNV-1395` (tête `b492f12`). Référence avant de coder : 143 suites, 2 806 tests.

**Prouvé (sans Docker) :** `tsc` 0, lint 0, `nest build` ; unitaires 146 suites, 2 850 tests (client Kafka doublé hors dépôt) ; e2e 21 suites, 462 tests (dont `assurance-declaration-police`, qui vérifie le schéma publié à l’OpenAPI) ; 29 mutations sur 29 rouges.

**Écarts**

- Le nom, le téléphone et le véhicule ne viennent pas de la copie de lecture : ils se lisent chez `liaison-assureur`. Sans ce module (police reprise ou saisie), ils sont « non disponibles ».
- Le nom de l’assuré est en un seul champ (`nom` du contrat C-1) : pas de NOM et Prénom séparés.
- Aucune route de révélation du téléphone ici, donc aucune trace ajoutée.
- L’invariant `compta-cima` du service a été complété pour le contrôleur neuf.

**Demandes**

- `auth-service` : `assurance:police:consulter` au catalogue, pour `ACC`, `GEST`, `GREC`, `RESP`, `DG`. **Bloquante** : sans elle, 403 à tous.
- `liaison-assureur` : juger la route des projections sur un droit (Q-PO-1404-3).
- `prospera-app` (PRA-104) : appeler la route, régénérer les types, porter `branche` à la déclaration.

**Reste au poste 1 :** pile assurance jusqu’à #35 ; rebase ; `LIAISON_ASSUREUR_SERVICE_URL` au compose ; audience de l’IdP couvrant `assurance-service` et `liaison-assureur-service` (le jeton est transmis) ; `docker compose up` (câblage) ; e2e sur la pile avec `liaison-assureur` réel (forme de la projection, refus du module).
