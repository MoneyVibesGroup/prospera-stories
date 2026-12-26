# STORY-1407 : les droits en attente des sinistres et de l’assurance, et le nom des personnes pour les services

Status: in-progress (poste 2) — fiche écrite le 2026-12-26 **avant le code**.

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
