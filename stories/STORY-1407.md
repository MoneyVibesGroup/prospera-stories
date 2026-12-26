# STORY-1407 : les droits en attente des sinistres et de l’assurance, et le nom des personnes pour les services

Status: code (poste 2) — fiche écrite le 2026-12-26 **avant le code** ; code rendu le 2026-12-26 : auth PR **#106** (`MNV-1407`, tête `897bf74`, base `MNV-1381-auth`), non fusionnée.

**Complexité :** moyenne (neuf droits au catalogue et aux profils ; une route interne neuve)

**Épic :** EPIC-212 / EPIC-216 — **Dépôt :** `prospera-auth-service`.
**Lot :** poste 2. **Dépend de :** 1362, 1363, 1381 (table de l’assurance). Base `MNV-1381-auth` (PR auth #95).
**Ancrage :** FR-9, FR-10, AD-26 ; demandes de 1366, 1367, 1368, 1369, 1385, 1388, 1395, 1404 au journal du poste 2.
**Hors story :** `paiement`, `sinistres-service`, `assurance-service`, `liaison-assureur`, tout écran, tout fichier Docker.

---

## Pourquoi

Des routes livrées en `code` se jugent sur des droits qu’`auth-service` ne connaît pas : elles répondent 403 à tous. Et les services ne nomment que les personnes de leurs propres registres : l’accueil, la direction ou l’auditeur s’affichent « agent non identifié ».

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Les neuf droits du tableau ci-dessous sont au catalogue, hors du jeton, avec une phrase en français ; ils sont attribuables à un rôle composé | un test par droit |
| AC-2 | Les rôles de base de l’assurance les reçoivent selon le tableau, et aucun autre rôle | un test par droit |
| AC-3 | Un rôle inventé par la compagnie, muni d’un de ces droits, l’obtient dans `GET /moi/droits` ; un rôle `PERSO_*` reste intact au démarrage ; les rôles de base déjà semés sont réalignés | tests |
| AC-4 | `POST /api/v1/interne/personnes/noms` rend « prénom, nom » des membres de l’organisation demandée, `null` pour tout autre identifiant, sans e-mail ni téléphone | tests, e2e HTTP, mutations |
| AC-5 | Seuls les secrets des services appelants ouvrent la route ; sans secret configuré, elle refuse tout | tests |

## Les droits (profils lus dans les fichiers de profils des services)

| Droit | Rôles de base | Story demandeuse |
|---|---|---|
| `sinistres:contact:noter` | ACC, GEST, GREC, RESP | 1388 |
| `sinistres:contact:consulter` | ACC, GEST, GREC, RESP | 1388 |
| `sinistres:proces-verbal:suivre` | ACC, GEST, GREC, RESP | 1368 |
| `sinistres:denonciation:recevoir` | ACC, GEST, RESP | 1369 |
| `sinistres:livre:consulter` | DG, DT, RESP, AUD | 1366 |
| `sinistres:livre:exporter` | DG, DT, RESP, AUD | 1366 |
| `assurance:etats:consulter` | DG, DT, RESP, AUD, CPT | 1367, 1395 |
| `assurance:etats:exporter` | DG, DT, RESP, AUD | 1367 |
| `assurance:police:consulter` | ACC, GEST, GREC, RESP, DG | 1404 |

Déjà au catalogue depuis 1362, inchangés : `sinistres:comite:composer` (DG), `sinistres:comite:consulter` (DG, DT, RESP, AUD), `sinistres:comite:decider` (aucun rôle de base), `sinistres:registre:consulter` (DG, DT, RESP, AUD).

## Contrat : le nom des personnes

`POST /api/v1/interne/personnes/noms`, `Authorization: Bearer <secret du service>`.

```json
{ "organisationId": "<24 hex>", "userIds": ["<id>", "…"] }
```

Réponse 200, `Cache-Control: no-store` :

```json
{ "organisationId": "<24 hex>", "personnes": { "<id demandé>": { "prenom": "Afi", "nom": "Mensah" }, "<autre>": null } }
```

- De 1 à 200 identifiants ; les doublons sont admis. Identifiant inconnu, mal formé ou d’une autre organisation : `null`.
- Une personne suspendue ou supprimée garde son nom (ses actes restent signés).
- Refus : 401 `JETON_DE_SERVICE_INVALIDE`, 400 (`IDENTIFIANT_MALFORME` sur l’organisation ; liste vide, de plus de 200, champ en trop).
- Secrets : `NOMS_JETON_SINISTRES`, `NOMS_JETON_ASSURANCE` (32 caractères au moins, un par service). Débit commun : 100 appels par minute et par adresse : **le service appelant groupe et garde les noms en cache**.
- **`organisationId` vient du jeton de l’utilisateur servi, jamais du corps ni de l’adresse de la requête reçue.**

## Décisions retenues par défaut (contestables)

- **D-1407-1** : droits hors du jeton, comme tous ceux de 1362 ; le jeton ne grossit pas.
- **D-1407-2** : les rôles sont ceux des fiches et des fichiers de profils des services ; aucun droit neuf pour le comité ni le registre.
- **D-1407-3** : un droit n’entre au catalogue que si une route livrée le lit. Les autres droits des manifestes `assurance` et `liaison-assureur` (leurs routes jugent encore par `@Roles`) n’y entrent pas.
- **D-1407-4** : le code lu est `assurance:etats:*` (assurance #33, `prospera-app`) ; le manifeste `assurance` disait `assurance:etat:*` : il est corrigé.
- **D-1407-5** : un secret propre à chaque service, qui n’ouvre que cette route et n’obtient aucun jeton (patron de 1316), plutôt qu’une identité de service de plus qui signerait des jetons admis ailleurs.
- **D-1407-6** : l’organisation borne les données : seule une personne qui en a été membre est nommée.

## Questions au PO (défaut appliqué)

- **Q-PO-1407-1 — Faut-il ouvrir dès maintenant les autres droits d’`assurance` (provisions, traités, export) et de `liaison-assureur` ?** Défaut : non, avec la story qui fera juger leurs routes sur un droit.
- **Q-PO-1407-2 — Comment nommer un geste du support de la plateforme ?** Défaut : la route rend `null` ; l’écran dit « l’équipe Prospera » quand le service sait que l’auteur est un opérateur.
- **Q-PO-1407-3 — Qui siège au comité ?** `sinistres:comite:decider` n’est donné à aucun rôle de base. Défaut : la compagnie le coche sur le rôle de ses membres.

## Hors story (à réserver ensuite)

Une story de consommation par service (`sinistres`, `assurance`) pour remplacer « agent non identifié ».

## Consommer le nom des personnes (`sinistres`, `assurance`)

1. Configuration : `AUTH_SERVICE_URL` (déjà là) et un secret neuf côté service (`AUTH_JETON_NOMS`), égal à `NOMS_JETON_SINISTRES` ou `NOMS_JETON_ASSURANCE` d’`auth-service`. Absent : on n’appelle pas, l’écran reste comme aujourd’hui.
2. N’appeler que pour les identifiants que le registre du service ne nomme pas, en un seul lot par réponse (200 au plus, découper au-delà), avec l’`organisationId` du jeton de l’utilisateur.
3. Garder chaque nom en cache 5 minutes, clé (organisation, identifiant) : la limite est de 100 appels par minute et par adresse.
4. Échec, délai ou `null` : la mention actuelle (« agent non identifié ») reste. La lecture du dossier n’échoue jamais pour un nom.
5. Aucun nom dans un fait Kafka ni dans un journal technique (AD-16).

## Livraison (poste 2)

**Prouvé (sans Docker ; Kafka doublé hors dépôt, pas de prébuild win32 ; aucun `mongod` démarré, le dépôt teste sur collections en mémoire) :**

- au départ, sur `MNV-1381-auth` : 117 suites, **1 823 tests verts** ;
- à la fin : 119 suites, **1 846 tests verts** (`--maxWorkers=2`) ;
- **24 mutations de comportement sur 24 rouges** ;
- `tsc` 0, lint 0 (`endOfLine: auto`, les fichiers du poste sont en CRLF), `nest build`, `openapi.json` régénéré ;
- invariant de 1363 (`droits-presence.invariant.spec.ts`, dans `sinistres`, inchangé) : 6/6 ;
- attributions d’avant inchangées : sans les neuf droits, l’empreinte est celle de 1381.

**Reste au poste 1 :** auth #92 → #93 → #95 → #106 ; rebase sur `dev` (conflits vus dès #95 dans `tenant-permission.enum.spec.ts` et `organization-roles.service.spec.ts`, comptes à recaler, `openapi.json` à régénérer) ; `NOMS_JETON_SINISTRES` et `NOMS_JETON_ASSURANCE` au compose ; `docker compose up` ; `GET /moi/droits` et les requêtes du nom sur un vrai MongoDB, rôles de base déjà semés.
