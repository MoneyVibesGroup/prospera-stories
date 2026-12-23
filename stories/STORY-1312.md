# STORY-1312 : la limite de débit compte par utilisateur

Status: in-progress (2026-12-23) — prioritaire, hors du plan du lot 10. Décision écrite avant le code.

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

## À jouer à la passe Docker

Rejouer le cas de D sur la pile : plus de 180 demandes en 90 s par comptabilité pour un utilisateur, et un second utilisateur en
même temps, sans 429. Vérifier dans le journal de `dossier-service` que l'appelant est bien `comptabilite-service`. Puis dépasser
600 sur une route avec un seul utilisateur : 429, `Retry-After`, ligne « portée : utilisateur », et le second passe toujours.
