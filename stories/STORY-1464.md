# STORY-1464 : activer sa double authentification dans « Mon profil » de la coque

Status: proposed. Fiche écrite le 2026-12-30 par A, demandée par l'arbitrage de STORY-1462 (`arbitrage-1462.md`, point b), par délégation
de l'utilisateur.
**Complexité :** petite. **Dépôt :** `prospera-app`.
**Pour :** avant la première installation servie par la coque. Pas nécessaire pour un cabinet, dont l'application a déjà ce geste (FE-166).
Pas pour la v1.0.

---

## Pourquoi

Dans la coque, on n'active sa double authentification que si l'organisation l'exige, à la connexion (STORY-1453). Si elle est
facultative, « Mon profil » dit « Pas encore activée », sans bouton. Un administrateur dans ce cas ne peut pas réinitialiser celle d'un autre membre
(STORY-1462) : l'écran l'envoie à Money Vibes. Avec ce bouton, il s'en sort seul.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Dans « Mon profil », une personne dont la double authentification n'est pas active peut l'activer. Une activation commencée puis quittée se recommence, avec une nouvelle clé |
| AC-2 | Trois temps, comme à la connexion : scanner le carré (ou recopier la clé), taper le code à 6 chiffres, garder les dix codes de secours. Mêmes textes et mêmes composants |
| AC-3 | Les dix codes se montrent une seule fois. Quitter sans les avoir gardés demande un second geste |
| AC-4 | Ni la clé, ni le code, ni les codes de secours ne vont dans une adresse, un journal ou le cache de requêtes. Quitter la page les oublie |
| AC-5 | Chaque refus dit quoi faire : code faux, expiré ou déjà utilisé (avec les essais restants), pause, clé de plus de 15 minutes, déjà active, service pas réglé |
| AC-6 | Réponse perdue après le code : l'écran relit l'état. Active : il propose de refaire la feuille de codes, car la première n'a pas été vue. Pas active : on recommence |
| AC-7 | Après une réinitialisation (par le support aujourd'hui, par un administrateur quand auth l'exigera, STORY-1462), `auth` refuse ce geste (401 `SECOND_FACTEUR_A_ACTIVER`) : l'écran dit de se reconnecter, où l'activation est demandée. Ce n'est pas une session perdue |
| AC-8 | Le refus de STORY-1462 devient : « Pour ce geste, activez d'abord votre propre double authentification, dans « Mon profil ». Rien n'a été changé. », avec un lien vers la page |
| AC-9 | Maquette dans le prototype cumulatif, à la suite de « Coque · mon profil » ; images vues à 1280 et 360 |

## Ce qui existe (lu dans le code le 2026-12-30)

- **auth, rien à ajouter pour ces critères** : `GET /users/me/second-facteur` (`INACTIF`, `EN_ATTENTE`, `ACTIF`) ; `POST …/enrolement` (clé, adresse du carré,
  expiration à 15 minutes ; 409 `SECOND_FACTEUR_DEJA_ACTIF`) ; `POST …/enrolement/confirmation` avec `code` (dix codes ; 422 code refusé,
  409 `ENROLEMENT_INTROUVABLE`, 429 `SECOND_FACTEUR_BLOQUE`). Les deux envois : 503 `SECOND_FACTEUR_NON_CONFIGURE`, dix appels par minute.
- **Cabinet, à prendre comme modèle** : `double-authentification.tsx` et `api/profil.ts` de `src/features/second-facteur` (FE-166,
  prospera-frontend-expert-comptable#181, en brouillon).
- **Coque** : le carré, la saisie du code et la feuille sont dans `src/coque/connexion/activation.tsx` (STORY-1453). La page est
  `src/coque/profil/second-facteur.tsx`, ses routes serveur `src/coque/securite/compte-serveur.ts` (STORY-1455). Il manque deux routes
  serveur (commencer, confirmer) et le bouton.

## Dépend de

STORY-1453 (#35), STORY-1455 (#36). L'AC-8 dépend aussi de STORY-1462 (#37).

## Hors périmètre

- Retirer sa double authentification soi-même.
- La liste des appareils connectés.
