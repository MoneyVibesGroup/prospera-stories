# STORY-1221 : Les paramètres d'URL écrits par le code survivent au préchargement, et le refus `TEXTE_REJET_INVALIDE` est prouvé au gate

Status: done — **livrée le 2026-12-06** : prospera-frontend-expert-comptable **#82** (`8e9f142` sur `dev`, mergedAt 2026-12-06T19:25:44Z). Identifiant pris dans la plage STORY-1200 → 1499 (plafond lu : STORY-1220 ; **1221 libre** sur `origin/main` et dans `_wt-a-ap-docs`). Nom de travail : CORRECTIFS-4-bis. Suite de STORY-1220 ; règles de l'utilisateur : « corriger, pas contourner » et « il faut prouver ». AUTEUR-PARTOUT reste en pause.

## Pourquoi
Deux « non prouvé » de STORY-1220 : (1) le refus serveur `TEXTE_REJET_INVALIDE` n'avait été joué que par une sonde non versionnée ; (2) le mécanisme qui avait fait rougir `export` (Next 16 + `router.replace` d'un paramètre sur une page préchargée) pouvait toucher les autres écritures de paramètres d'URL du front, qu'on n'avait pas sondées.

## 1. Le refus `TEXTE_REJET_INVALIDE`, dans le gate `rejet` versionné
Dans le second rejet saisi à l'écran : une correction avec un caractère de contrôle (BEL). **Le serveur refuse** (`400 TEXTE_REJET_INVALIDE`), l'écran dit la phrase « La correction proposée ne peut pas être gardée telle quelle… » **sans le code** (`data-refus` porte la clef, le texte ne la contient pas), la saisie reste ouverte, rien n'est consigné ; puis le **texte corrigé passe** et c'est lui, à l'octet, que fiscal-service garde et que l'écran rend.
- **Mutation rouge jouée sur la vraie pile** : la clef retirée de la liste des refus connus → `data-refus` vaut `AUTRE` au lieu de `TEXTE_REJET_INVALIDE` : gate rouge (141 s). Restaurée : vert.
- Mutation unitaire déjà en place (vitest `depot-view`, refus en une phrase).

## 2. Toutes les écritures de paramètres d'URL du front, inventoriées et sondées
Recherche exhaustive dans `src/` : `router.replace`, `router.push`, `redirect(`, `history.*`, `<Link>` porteurs de paramètres, `location.*`. Chaque cas a été **sondé sur la vraie pile (`next start`, préchargement actif)** par une copie du gate dont chaque étape est jouée sans arrêter les suivantes ; le nouveau gate versionné **`parametres-url`** garde la preuve.

| # | Écriture | Mécanisme | Sondé avant | Décision | Preuve versionnée |
|---|---|---|---|---|---|
| 1 | Filtre « Mes dossiers » du portefeuille (`?affectation=`) | `router.replace`, même page | **ROUGE** : le paramètre n'arrivait jamais dans l'URL | corrigé : `history.replaceState`, URL lue au geste | gate `parametres-url` §1 ; vitest ×2 ; 2 mutations rouges |
| 2 | Retour après connexion (`?from=`) | `router.replace('/login?from=' + pathname)` | **ROUGE** : `from` = `/bilan`, le `?dossier=` se perdait | corrigé : `hrefConnexion(pathname, search)` | gate §5 ; vitest ×4 ; mutation rouge (3 tests) |
| 3 | `changerDeDossier` du contexte (même page, autre `?dossier=`) | `router.push` | non joignable à l'écran (aucun appelant : le sélecteur est un `<Link>`) ; même piège | corrigé par précaution : `pushState` sur la même page, `router.push` si la page change | vitest ×2 ; 2 mutations rouges |
| 4 | Dossier restauré dans l'URL d'un module (`scope-manquant`) | `router.replace` au montage | VERT (hypothèse non vérifiée : le remplacement part au montage, avant la fin des préchargements) | laissé | gate §2 (deux modules) |
| 5 | Bascule par le sélecteur de dossier | `<Link href>` | VERT | laissé | gate §4 (autres paramètres conservés) |
| 6 | Renvoi au portefeuille avec `?raison=` | `router.replace`, autre page | VERT | laissé | gate §3 (phrase lue, code absent) |
| 7 | « Ouvrir le dépôt » des obligations (bouton de la ligne ; le bouton « suite » de la carte fait le même appel, vitest seulement) | `router.push(hrefAvecDossier(...))`, autre page | VERT | laissé | gate `obligations` (nouveau pas : liasse amenée à « À déposer » par l'API, puis clic, URL `/bilan/depot?dossier=`) |
| 8 | Création d'un dossier → `/dossiers/{id}` | `router.push`, autre page | VERT | laissé | `creerUnDossier` dans tous les gates (+ §6) |
| 9 | Balance source (`?balance=`) | déjà `replaceState` (STORY-1220) | VERT | — | gate `export` et les gates qui choisissent la balance |
| 10 | Redirections sans paramètre (menu utilisateur, profil, mot de passe, invitation, fil d'activité, `/kyc`, `/dossiers` hors portée) | `router.push/replace` | sans objet : aucun paramètre à perdre | laissé | — |

**Non prouvé au gate** : « Affecter » de l'écran des états (`router.push(hrefPassage + '#compte-…')`, `etats-view`). C'est un changement de page, vers une adresse déjà préchargée par un lien identique ; il faudrait une balance qui laisse un compte non affecté jusqu'à l'écran des états, absente des fixtures des gates. Couvert par vitest seulement.

## 3. Le nouveau gate `parametres-url`
Un cabinet, deux dossiers créés à l'écran, puis six cas joués **après `networkidle`** (préchargements finis : l'état où le défaut se produisait), l'URL elle-même étant le signal : filtre (avec `?raison=` conservé, tenu au rechargement, retiré par « Tous »), dossier restauré, renvoi au portefeuille (phrase sans code), bascule de dossier (autres paramètres conservés), retour après connexion (`from` complet puis page ouverte avec `?dossier=`), création d'un dossier. **Avant les corrections : ROUGE sur les cas 1 et 5** (2 sondes) ; après : vert.

## La passe unique — pile `grp-a` neuve (`down -v`), front construit depuis `dev` (`8e9f142`)
Images : balance `8833bda`, dossier `42db2f4`, document `4b59cd3` reconstruits sur la tête de `dev` ; les autres inchangées (catalogue `72282af`, auth `5173e39`, bilan `cb4f08a`, kyc `1d9e6d3`, notification, fiscal, comptabilité). Rien ne s'est corrigé entre deux gates d'une même passe. Un seul gate à la fois, `--output` par gate.

**1re passe : 15 verts sur 16, `profil-rattrapage` ROUGE** — cause lue : `browserType.launch: Timeout 180000ms exceeded` (Chromium n'a pas démarré en 3 minutes, **0,6 Go de mémoire libre sur 14,8** : Docker/WSL 3,4 Go + navigateur de l'utilisateur), **ni le produit ni le gate**. Règle appliquée : la passe est **rejouée en entier** sur une pile neuve.

**2e passe (pile neuve, front `8e9f142`) : 16 verts sur 16.**

| Gate | Résultat | Durée |
|---|---|---|
| analyse | vert | 45 s |
| depot | vert | 205 s |
| export | vert | 37 s |
| factures | vert | 170 s |
| financement | vert | 137 s |
| lecture-statuts | vert | 361 s |
| memoire | vert | 218 s |
| obligations (avec le nouveau pas « Ouvrir le dépôt ») | vert | 171 s |
| octroi-moteur | vert | 80 s |
| parcours-cabinet-dossier | vert | 111 s |
| **parametres-url** (nouveau) | vert | 171 s |
| plan-comptable | vert | 166 s |
| profil-rattrapage | vert | 135 s |
| profil-societe | vert | 215 s |
| rejet (avec le refus `TEXTE_REJET_INVALIDE`) | vert | 212 s |
| tenue | vert | 105 s |

Les 15 autres gates de la 1re passe étaient verts aussi (`--output` par gate et par passe : `c4-out/<gate>-final4`, `-final5`). Pile abattue ensuite (`down -v --remove-orphans`), verrou Docker retiré.

## Défauts trouvés et corrigés
1. **Écran** : filtre « Mes dossiers » jamais écrit dans l'URL (préchargement) → `replaceState`.
2. **Écran** : `from` de la connexion sans la requête (`?dossier=` perdu) → `hrefConnexion`.
3. **Écran, latent** : `changerDeDossier` (sans appelant) exposé au même piège → `pushState` / `router.push`.
4. **Gate `obligations`** : un point bloquant (`BASE_PROVISOIRE`) se lève en motivant avant de passer la liasse à « Validée » ; sans cela le pas « Ouvrir le dépôt » ne pouvait pas être joué.
5. **Poste** : mémoire saturée → un lancement de navigateur expiré (1re passe, rejouée).

## Pièges
- Une écriture de paramètre d'URL **sur la même page** se fait par `history.replaceState` / `pushState` (`@/lib/navigation/ecrire-url`), jamais par `router.replace` / `router.push` : Next 16 remet l'URL de la page préchargée. Un changement de **page** reste une navigation.
- Lire l'URL **au moment du geste** (`window.location.search`), pas la photo du dernier rendu.
- Un gate qui ne joue pas la page préchargée ne verra jamais ce défaut : `next dev` ne précharge pas, les tests unitaires non plus.

## Reste non prouvé
- « Affecter » de l'écran des états (voir plus haut) : vitest seulement.
- `VOISINS_TOKEN` et la CI GitHub de fiscal-service : hors de cette story, à la décision de l'utilisateur.
