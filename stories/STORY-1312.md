# STORY-1312 : la limite de débit compte par utilisateur

Status: in-progress (2026-12-23) — prioritaire, hors du plan du lot 10. Référence fusionnée (dossier #81, dev `bb1f282`) ; portage dans les autres dépôts de B en cours.

**Points :** 3 · **Dépôts :** `dossier-service` (référence, branche `MNV-debit`), puis les autres dépôts de B : `kyc-service`,
`platform-catalog-service`, `prospera-paiement-service`, `admin-panel`, et `auth-service` en dernier (après STORY-1310).
A, C et D portent le même fichier dans les leurs.
**Source :** défaut constaté par D le 23/12 (FE-191) : 171 appels en une minute pour un seul utilisateur, 429 puis 503.
**Décision :** `architecture-debit-par-utilisateur-2026-12-23.md` (D-1312-1 → 6).

## Ce qui doit être vrai à la fin

1. **AC-1** — Deux utilisateurs derrière la même IP ont chacun leur compteur ; un utilisateur derrière deux IP n'en a qu'un ; le
   même utilisateur dans deux organisations en a deux.
2. **AC-2** — Sans jeton, ou avec un jeton invalide, expiré, d'un autre émetteur ou d'une autre audience, le compte se fait par
   IP, à `THROTTLE_LIMIT` (100).
3. **AC-3** — Une rafale de jetons invalides tient dans une clé, ne bloque pas les utilisateurs de la même IP et coûte au plus dix
   appels à l'IdP par minute.
4. **AC-4** — Le cas du 23/12 (98 lectures de dossiers et 73 d'axes en une minute), avec un second utilisateur, passe sans 429.
5. **AC-5** — Aucune limite de route plus basse n'est relevée ; une route publique reste comptée par IP.
6. **AC-6** — Le 429 porte `Retry-After`, et le journal dit la portée du refus sans identité ni adresse.
7. **AC-7** — Un service dont la configuration ne donne pas la limite par utilisateur ne démarre pas.

## Référence livrée : dossier-service #81, dev `bb1f282`

| AC | Preuve |
|---|---|
| 1, 2, 5, 6, 7 | `ip-throttler.guard.spec.ts`, 31 tests ; 16 mutations sur 16 tuées par une assertion |
| 3 | spec (une clé pour 40 jetons forgés) et e2e (150 clés de signature inconnues : au plus dix lectures du JWKS) |
| 4 | e2e (98 et 73 appels, puis un second utilisateur) et pile Docker (120 et 80 appels par utilisateur, deux à la fois, 6,6 s) |

Pile Docker : 601 appels sur une route donnent 600 réponses 200 et un 429, `Retry-After: 60` ; l'autre utilisateur passe. Coût
d'une vérification de jeton : 0,24 ms pour un jeton de 3 054 octets, sur le poste chargé.

**Jamais exécuté** : le parcours réel par comptabilité (les appels de la passe partaient d'un conteneur de test, d'une seule IP) ;
plusieurs instances. Le parcours FE-191 de D, à rejouer sans `THROTTLE_LIMIT=600`, en sera la preuve.
