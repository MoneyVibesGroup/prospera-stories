# STORY-1220 : La correction proposée se saisit à l'écran au rejet, et le rouge `export` est élucidé (Next 16 remettait l'URL de la page préchargée)

Status: done — **livrée le 2026-12-04** : prospera-frontend-expert-comptable **#79** (`4ed45a7`, `824933d` sur `dev`, mergedAt 2026-12-04T13:22:33Z), **#80** (`f7d6ae1`, 2026-12-06T16:17:20Z), **#81** (`3e8b3ae`, 2026-12-06T17:12:25Z), maquette prospera-stories **#1290** (`9c52c35`). Identifiant pris dans la plage STORY-1200 → 1499 (plafond lu : STORY-1219 ; **1220 libre** sur `origin/main` et dans `_wt-a-ap-docs`, AUTEUR-PARTOUT n'en a pas pris). Nom de travail : CORRECTIFS-4. Suite de STORY-1219 ; règles de l'utilisateur : « corriger, pas contourner » et « il faut prouver ». AUTEUR-PARTOUT, en pause pendant cette story, reprend ensuite.

## Pourquoi
Deux restes de CORRECTIFS-3 : (1) le cabinet ne pouvait pas **saisir** à l'écran la correction proposée par l'avis de rejet (fiscal-service la conserve et la sert depuis #103, mais seul le gate la postait par l'API) ; (2) le rouge `export` de la première passe (« la sélection de la balance ne change pas l'URL ») n'avait pas été reproduit.

## 1. La correction proposée au rejet
- **Maquette d'abord** (prospera-stories #1290, sur `main`) : champ facultatif « Ce que l'administration propose de corriger » sous le motif du formulaire « Rejetée » de l'onglet Dépôt du Bilan ; la carte « Rejetée » la rend sous le motif, telle quelle. Vide au départ : le texte de l'administration n'est lisible par aucune machine, le pré-remplir reviendrait à le reformuler (AC-3 de FE-095).
- **Écran** (front #79) : `depot-correction` (textarea, 2 000 caractères, `CORRECTION_MAX` = celui de fiscal-service) ; elle part dans `POST /depots/{id}/rejet` **à l'octet** (jamais de `trim`), et **ne part pas** si le champ est vide ou blanc (le serveur refuse un texte blanc). Au-delà de 2 000 caractères le bouton se bloque et une phrase le dit. Un refus `TEXTE_REJET_INVALIDE` (caractère de contrôle, trop longue) se dit en une phrase, sans code.
- **Route fiscale** : relue, aucun défaut : `correctionProposee` optionnelle, 1 à 2 000 caractères, sauts de ligne admis, refusée en `TEXTE_REJET_INVALIDE` si blanche, trop longue ou avec un caractère de contrôle (tests de domaine, de service et e2e `test/depots-declaration.e2e-spec.ts` de fiscal-service, déjà livrés par #103). Rien à corriger côté serveur.
- **Gate `rejet`** : la correction est **saisie à l'écran** (le second rejet) et relue à l'octet chez fiscal-service ; le premier rejet, saisi sans correction, n'en porte aucune côté serveur. Un `\n` de textarea : le navigateur normalise `\r\n`, la constante du gate est en `\n`.
- **Preuves** : vitest 4 tests nouveaux (envoi à l'octet, rien si vide ou blanc, plafond, refus en une phrase) + 1 sur la clef de refus ; **mutations rouges** : envoi supprimé, `trim` à l'envoi, plafond 2001, envoi systématique (4/4).

## 2. Le rouge `export` : cause trouvée, corrigée à la source
**Cause : un défaut de l'écran, déclenché par Next 16.2.10, pas une course de chargement.** « Balance source » choisit la balance par `router.replace('/bilan?dossier=…&balance=…')`. Les liens de l'onglet Bilan (dont « Balance source » elle-même) **préchargent** leur page ; une fois le préchargement arrivé, `router.replace` réutilise l'entrée préchargée et **remet l'URL de cette entrée, sans `?balance=`** : aucune requête n'est faite, l'URL ne change pas, rien ne se coche. Le clic n'a plus aucun effet.
- **Reproduit** : sonde jouée sur la vraie pile (balance validée, `/bilan?dossier=`, un clic sur la balance) : **25 essais sur 25 rouges**, sur pile neuve ; un second clic aussi, un délai de 1 à 4 s avant le clic aussi, un `window.next.router.replace` direct aussi. Avec les préchargements `_rsc` coupés (`page.route`) : **3 essais sur 3 verts**. La course se joue entre l'arrivée du préchargement et le clic : sur une pile rapide le clic passe avant (vert), sur pile chargée ou après un délai il passe après (rouge). Le gate rejouait le clic toutes les 2 s (`toPass`, `toHaveURL` à 2 s) : chaque clic **relançait** la navigation et l'empêchait d'aboutir (cette boucle explique aussi la durée de 5,5 min du gate).
- **Correction à la source** (`balance-source-provider.tsx`) : `ecrireParam` écrit par **`window.history.replaceState`** (l'API que Next documente pour un paramètre qui ne se lit que dans le navigateur ; `useSearchParams` se met à jour sans aller-retour serveur), et lit l'URL **au moment du geste** (`window.location`), pas la photo du dernier rendu. **Après : 12 essais sur 12 verts** avec préchargements actifs et stockage vidé à chaque essai.
- **Tests** : `balance-source-provider.test.tsx` (6) : l'URL est écrite par `replaceState` et jamais par `router.replace`, les autres paramètres sont ceux de l'URL courante, `oublier` retire le paramètre, un brouillon ne s'écrit pas, un identifiant inconnu est retiré, la balance retenue est reproposée. **2 mutations rouges** (URL non écrite : 5 tests rouges ; photo du rendu au lieu de l'URL courante : 1 rouge).
- **Gate `export`** : il attend le bon signal, jamais un délai : il laisse les préchargements finir (`networkidle`), clique **une fois**, attend la balance cochée (`aria-checked`) puis l'URL. Vert en 99 s (avant : 5,5 min).

## La passe unique — pile `grp-a` neuve (`down -v`), front construit depuis `dev`
Images (inchangées depuis CORRECTIFS-3 sauf balance et kyc, reconstruits sur la tête de `dev`) : catalogue `72282af`, auth `5173e39`, notification `9aa4b43`, balance `e1b39ed`, bilan `cb4f08a`, dossier `207e1a6`, fiscal `695e709`, comptabilité `d52cb92`, document `4b59cd3`, kyc `1d9e6d3`. Rien ne s'est corrigé entre deux gates d'une même passe.

Passes jouées (reprise du 06/12 après une coupure réseau) : **1re passe (04/12, front `824933d`) : 11 verts sur 12 joués, `parcours-cabinet-dossier` rouge** (la saisie faite avant l'hydratation du formulaire de connexion était effacée : champ e-mail vide, « Adresse e-mail invalide ») → gate corrigé (`seConnecter` attend l'hydratation du bouton puis vérifie que la saisie a tenu, front #80 `f7d6ae1`) ; **2e passe, pile neuve (front `f7d6ae1`) : 14/15, `lecture-statuts` rouge** (3e test : 404 `DOSSIER_INTROUVABLE` quatre secondes après la création du dossier, projection Kafka vers balance-service pas encore faite ; le 2e test avait déjà l'attente) → gate corrigé (même attente par signal ; le helper de gate qui choisit la balance ne rejoue plus le clic, front #81 `3e8b3ae`) ; **3e passe complète, pile neuve, front `3e8b3ae` : 15/15 verts** (tableau).

| Gate | Résultat (3e passe) | Durée |
|---|---|---|
| analyse | vert | 49 s |
| depot | vert | 178 s |
| export | vert | 98 s |
| factures | vert | 98 s |
| financement | vert | 164 s |
| lecture-statuts | vert | 288 s |
| memoire | vert | 198 s |
| obligations | vert | 176 s |
| octroi-moteur | vert | 111 s |
| parcours-cabinet-dossier | vert | 130 s |
| plan-comptable | vert | 114 s |
| profil-rattrapage | vert | 181 s |
| profil-societe | vert | 283 s |
| rejet | vert | 227 s |
| tenue | vert | 128 s |

Les images de la 3e passe : balance `8833bda` et dossier `42db2f4` (fusionnés par les autres sessions entre-temps, CI seulement) ; les autres inchangées. `--output` par gate et par passe (`c4-out/<gate>-final3`). Un seul gate à la fois : deux gates joués en même temps sur la même pile se font rougir mutuellement (constaté, résultat écarté).

## Défauts trouvés et corrigés
1. **Écran** : `router.replace` ne changeait pas l'URL de « Balance source » une fois les liens préchargés (cause du rouge `export`) → `history.replaceState`.
2. **Gate `export`** : clic rejoué toutes les 2 s → un clic, attente de la balance cochée.
3. **Gate `seConnecter`** : saisie avant hydratation effacée → attente de l'hydratation, saisie vérifiée.
4. **Gate `lecture-statuts`** (3e test) : 404 `DOSSIER_INTROUVABLE` avant la projection Kafka → attente par signal.
5. **Poste** : Docker Desktop arrêté et machine redémarrée (ENOTFOUND) : la passe a été rejouée en entier.

## Pièges
- **Next 16 + préchargement + `router.replace` sur la même page** : le changement de paramètre d'URL qui ne regarde que le navigateur se fait par `history.replaceState`. Toute autre écriture d'un paramètre de requête par `router.replace` sur une page déjà préchargée est à soupçonner (le dossier actif, les filtres de l'Atelier). Elles n'ont pas été sondées : voir « non prouvé ».
- Un clic rejoué par `toPass` à intervalle court **annule** la navigation en cours : attendre un signal de l'écran, cliquer une fois.
- `.env.local` du front à poser dans un worktree neuf (URLs `NEXT_PUBLIC_*`) ; le hook de barrels crée des `index.ts` non suivis : purgés avant chaque commit et chaque construction.

## Reste non prouvé
- Le refus serveur `TEXTE_REJET_INVALIDE` n'est pas dans le gate versionné : il a été **joué une fois sur la vraie pile par une sonde non versionnée** (copie du gate `rejet` avec un caractère de contrôle dans la correction : le serveur refuse, l'écran dit la phrase « La correction proposée ne peut pas être gardée telle quelle… » sans le code, puis la saisie corrigée passe jusqu'à la liasse déposée) ; la sonde n'a pas été ajoutée au gate pour ne pas changer le code déjà rejoué en passe complète.
- Les autres écritures de paramètres d'URL par `router.replace` (dossier actif, filtres) : même mécanisme possible, non sondées.
- La saisie à l'écran des préconditions de PRET : FE-142 et suivantes.
- `VOISINS_TOKEN` et la CI GitHub de fiscal-service : hors de cette story, à la décision de l'utilisateur.
