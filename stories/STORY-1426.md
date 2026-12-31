# STORY-1426 : `ged` autorise selon les droits `ged:*`, plus selon les rôles du jeton

Status: code (poste 2, 2026-12-26).

**Complexité :** grande. **Dépôt :** `prospera-document-service` (module `ged`). **Lot :** poste 2.
**Dépend de :** rien dans le code (`origin/dev`) ; **à fusionner seulement quand `auth-service` attribue les droits** (voir plus bas).
**Écran :** PRA-115. **Ancrage :** FR-9, FR-153, FR-162 → FR-169 ; AD-8, AD-9, AD-26 ; « droits, jamais rôles ».
**Hors story :** dépôt par l'expert, recherche par numéro, listes (STORY-1427) ; tout écran ; `auth-service` ; Docker.

## Défaut

`ged/acces.ts` porte des listes de codes de rôles (`ACC`, `NUM`, `GEST`…) comparées aux rôles du jeton. La compagnie compose
ses propres rôles : aucune de ces listes ne suit ses réglages, et les droits `ged:*` du manifeste ne sont lus par aucune route.

## Critères d'acceptation

| # | Critère |
|:--:|---|
| AC-1 | Toute route `ged` de l'assurance juge un droit lu chez `auth-service` (`GET /moi/droits`, cache 60 s), jamais un nom de rôle ; panne ⇒ 503 `DROITS_INDISPONIBLES`, aucun droit ⇒ 403 `DROIT_INSUFFISANT_GED` |
| AC-2 | Un compte avec le droit et sans le rôle passe ; un compte avec le rôle et sans le droit est refusé |
| AC-3 | Pièce de santé : contenu, nom, texte lu, empreinte seulement avec `ged:sante:consulter` ; sans lui, le type rendu est `DOCUMENT_MEDICAL` et le contenu est refusé |
| AC-4 | Sans `ged:controle:tous`, on ne contrôle que les pièces qu'on a reçues |
| AC-5 | `roleExerce` reste accepté et tracé (rôle du jeton ou rôle métier), devient facultatif ; il ne donne aucun droit |
| AC-6 | Les réponses des comptes qui ont les droits ne changent pas ; l'archivage de la plateforme et le cabinet ne changent pas |
| AC-7 | Schémas des réponses des routes `ged` de l'assurance publiés à l'OpenAPI |

## Droit par geste (profils par défaut = les accès d'avant, demandés à `auth-service`)

| Droit | Gestes | Profils (annexe B) |
|---|---|---|
| `ged:piece:consulter` | lire pièce, lecture, contenu | ACC NUM GEST GREC RESP DT DG CPT AUD MED ARCH |
| `ged:sante:consulter` | contenu d'une pièce de santé | GEST GREC RESP DT MED |
| `ged:piece:recevoir` | recevoir, versionner, relancer, saisir, « à rattacher », « à refaire », suivi d'un lot | ACC NUM GEST GREC RESP |
| `ged:piece:rattacher` | rattacher | NUM GEST RESP |
| `ged:piece:controler` | contrôler ses propres réceptions | ACC NUM GEST GREC RESP |
| `ged:controle:tous` (**neuf**) | contrôler toute pièce | NUM GEST GREC RESP |
| `ged:lot:numeriser` | créer un lot, changer son état | NUM RESP |
| `ged:fonds:verser` | verser, compléter | ARCH |
| `ged:fonds:sceller` | sceller | ARCH |
| `ged:fonds:verifier` | vérifier | ARCH AUD |
| `ged:fonds:consulter` (**neuf**) | lire une archive | ARCH AUD GEST GREC RESP DT DG |

`ADMIN` (et donc le `TENANT_ADMIN` d'une compagnie) n'en reçoit aucun (annexe A, C2).

## Décisions

- **D-1426-1** — Le contrôle unique est celui que le service a déjà pour le cabinet (`GET /moi/droits`, `CacheDesDroits`) : pas de second mécanisme.
- **D-1426-2** — Le port des droits rend aussi le rôle métier : il sert à tracer et à accepter `roleExerce`, jamais à autoriser.
- **D-1426-3** — La règle « au guichet, on contrôle ce qu'on a reçu » devient l'absence de `ged:controle:tous`.
- **D-1426-4** — ⛔ **Ordre de fusion** : `auth-service` attribue d'abord les droits, sinon tous les comptes de l'assurance perdent `ged`. Pas de repli par rôle (il remettrait le défaut).

## Livraison (poste 2)

`prospera-document-service` PR #68 (`MNV-1426`, tête `8d32156`, base `dev`), **non fusionnée**.

- Un seul contrôle par droits `ged:*` (`ged/acces.ts`), lus chez `auth-service` ; aucun code de rôle dans les sources de `ged` (test d'invariant).
- Schémas de réponse publiés à l'OpenAPI ; manifeste `ged` 1.13.0.
- **Preuves** : droit sans rôle passe, rôle sans droit refusé ; e2e `ged` 7/7 ; 8 mutations rouges sur 8 ; tsc et lint propres ; suite complète au sommet de la pile (1427) : 145 suites, 1904 verts, 9 ignorés.
- **Reste au poste 1** : attribuer les droits chez `auth-service` **avant** la fusion (D-1426-4), `AUTH_SERVICE_URL` au compose, `docker compose up`, e2e sur la pile, rebase.
