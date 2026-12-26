# STORY-1412 : ouvrir les droits de `liaison-assureur`

Status: code (poste 2) — fiche écrite le 2026-12-26 **avant le code** ; code rendu le 2026-12-26 : auth PR **#107** (`MNV-1412`, tête `fcf85d7`, base `MNV-1407`), non fusionnée.

**Complexité :** faible à moyenne (dix droits au catalogue et aux profils).
**Épic :** EPIC-212 — **Dépôt :** `prospera-auth-service`, branche `MNV-1412` depuis `origin/MNV-1407` (PR #106).
**Ancrage :** FR-9, FR-10, AD-26 ; demandes de STORY-1409 et STORY-1411.
**Hors story :** tout autre service, `paiement`, écrans, fichiers Docker.

---

## Pourquoi

Les routes de `liaison-assureur` (PR #11 et la suivante) se jugent sur des droits qu’`auth-service` ne connaît pas : elles
répondent 403 à tous.

## Critères d’acceptation

| # | Critère | Preuve attendue |
|:--:|---|---|
| AC-1 | Les dix droits ci-dessous sont au catalogue, hors du jeton, avec une phrase en français, attribuables à un rôle composé | un test par droit |
| AC-2 | Les rôles de base de l’assurance les reçoivent selon le tableau, et aucun autre rôle | un test par droit |
| AC-3 | Les rôles `PERSO_*` restent intacts au démarrage ; les rôles de base déjà semés sont réalignés ; un rôle composé obtient ces droits dans `GET /moi/droits` | tests |
| AC-4 | Les attributions d’avant sont inchangées (empreinte) | test |

## Les droits (préfixe `liaison-assureur:`)

| Droit | Rôles de base | Demandé par |
|---|---|---|
| `assure:consulter` | ACC, GEST, GREC, RESP, DG | 1409 |
| `assure:reveler` | ACC, GEST, GREC, RESP | 1409 |
| `identite:consulter` | RESP, DG | 1409 |
| `echange:consulter` | RESP, GEST, CPT, AUD | 1409 |
| `ecart:consulter` | RESP, GEST, CPT, AUD | 1409 |
| `ecart:resoudre` | RESP, GEST, CPT | 1409 |
| `envoi:transmettre` | RESP, GEST | 1411 |
| `reglement:transmettre` | RESP, CPT | 1411 |
| `releve:declencher` | RESP, GEST | 1411 |
| `numero:reporter` | RESP, GEST, ACC | 1411 |

## Décisions retenues par défaut (contestables)

- **D-1412-1** : droits hors du jeton, comme ceux de 1407 ; le jeton ne grossit pas.
- **D-1412-2** : un droit n’entre au catalogue que si une route livrée le lit (D-1407-3) : `echange:configurer` et `liste-a-saisir:exporter` du manifeste n’y entrent pas.

## Questions au PO (défaut appliqué)

- **Q-PO-1412-1 — Le même responsable peut-il transmettre un règlement et l’ordonner ailleurs ?** Défaut : oui, il ne fait que transmettre au logiciel de la compagnie une donnée déjà décidée ; la compagnie peut retirer le droit par un rôle composé.

## Hors story

Audience de l’IdP et variables au compose ; recopie du manifeste au catalogue.

## Livraison (poste 2)

**Prouvé (sans Docker ; Kafka doublé hors dépôt ; aucun `mongod` démarré) :**

- au départ, sur `MNV-1407` : 119 suites, 1 846 tests verts ; e2e 22 suites, 300 ;
- à la fin : 119 suites, **1 857 tests verts** ; e2e 22 suites, **300** ;
- **12 mutations sur 12 rouges** ;
- `tsc` 0, lint 0, `nest build`, `openapi.json` régénéré.

**Reste au poste 1 :** auth #92 → #93 → #95 → #106 puis celle-ci ; rebase sur `dev` ; `docker compose up` ; `GET /moi/droits` sur un vrai MongoDB, rôles de base déjà semés.
