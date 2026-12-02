# STORY-1217 : Le profil de la société corrigé à la source — pays servis, création qui reprend le dossier, champ qu'on peut vider, PATCH qui porte la version

Status: done — **livrée le 2026-12-02** : dossier-service **#67** (`185b1b5` sur `dev`), balance-service **#189** (`b5512c6` sur `dev`), prospera-frontend-expert-comptable **#74** (`5b6de7e` sur `dev`). Ajout du 2026-12-02 au lot 7 du groupe A, règle de l'utilisateur : « il faut prouver ». Identifiant pris dans la plage STORY-1200 → 1499 (plafond lu : STORY-1216). Nom de travail : CORRECTIFS-2-bis. Amendement de FE-040.

## Pourquoi
FE-040 avait livré l'onglet « Identité » avec quatre écarts qu'il contournait ou taisait (fiche FE-040, « Écarts backend ») et deux refus du serveur qu'aucun test ne pouvait jouer depuis l'écran (« modifié entre-temps », « pays non pris en charge »). Règle de l'utilisateur du 01/12 : un défaut se corrige à la source, et on le prouve. Le 02/12 : « il faut prouver ».

## Ce qui a été fait

| Défaut | Correction | Où |
|---|---|---|
| **1. Pays** : aucune route ne les liste, l'écran avait la liste écrite en dur | `GET /referentiels/pays-supportes` → `{ pays: [{ code }] }`, la liste du registre des paquets fiscaux, **celle dont `PAYS_NON_SUPPORTE` se sert**. Sans dossier, mêmes gardes que les autres routes `/referentiels`. L'écran lit la liste, ne propose que ces pays, et refuse avant l'envoi un pays absent de la liste (liste illisible : il ne contraint rien, le serveur tranche) | balance-service, front |
| **2. Création** : seuls raison sociale, forme et pays étaient repris | La création reprend la déclaration du dossier : le **NIF** s'il n'est pas dans le corps, l'**activité** (objet social, code NAEMA, secteur) **en bloc** si le corps n'en porte aucun. Ce que le corps porte prime. Le NIF est projeté dans le read-model `dossiers_dossier` ; **dossier-service le publie désormais sur `dossier.created/updated` de tous les dossiers** (il n'était publié que sur le dossier propre de l'organisation, STORY-1073) | dossier-service, balance-service |
| **3. Vider un champ** : le PATCH ignorait un texte vidé | `PATCH { champ: null }` **vide** un champ facultatif (sigle, NIF, RCCM, n° CNSS, date de création, activité, capital, actionnaires, adresse, e-mail, téléphone, dirigeants) : retiré de la base (`$unset`, listes en `[]`), historisé (`apres: null`), version +1 ; le profil devient incomplet, **sans refus**. `null` sur raison sociale, forme, pays, devise : `400 PROFIL_SOCIETE_CHAMP_NON_VIDABLE`. La chaîne vide reste ignorée. L'écran : bouton « Vider » par champ renseigné, « Sera vidé à l'enregistrement : le profil sera alors incomplet » ; le pied de formulaire ne dit plus « ignoré » | balance-service, front |
| **4. Verrou optimiste** : la version lue ne voyageait pas | `PATCH { version }` (dans le corps, comme `PATCH /dossiers/{id}` de dossier-service : pas d'`If-Match`) : périmée ⇒ `409 PROFIL_SOCIETE_MODIFIE_CONCURREMMENT`, rien n'est écrit (même quand le patch ne changerait rien : le client doit relire) ; absente ⇒ pas de contrôle (clients d'avant). L'écran envoie la version **lue à l'ouverture du formulaire** (pas celle d'une relecture arrivée depuis) | balance-service, front |

Le test e2e du service qui disait « PATCH version dans le corps ⇒ 400 (le compteur n'est jamais piloté par le client) » est remplacé : `version` est la version **lue**, elle ne pilote jamais le compteur (le serveur incrémente).

## Preuves
- **balance-service** (Node 24.22.3, Windows) : unitaires **311 suites / 6 231 tests** (18 ignorés) ; une seule suite rouge sur le poste, `referentiel-assets-coherence`, parce que le `../bilan-service` voisin est le checkout principal en CRLF — rejouée avec `BILAN_SERVICE_DIR` (worktree LF) : 54/54 ; e2e **39 suites / 2 401 tests** ; CI de la PR **verte** (lint, build, unitaires, e2e : 5 min 14).
- **dossier-service** : suite complète 121 suites / 1 983 tests ; 3 tests rouges de `registre-pays.coherence.spec` **aussi rouges sur `dev` sans ce changement** (ils lisent les dépôts voisins du poste) ; le seul test rouge dû au changement (client qui ne publie que la forme) corrigé, `dossiers.service.spec` 186/186. Pas de CI dans ce dépôt.
- **front** : tsc 0, vitest complet **188 fichiers / 2 394 tests**, e2e stubbé `dossier-fiche` 11/11, CI de la PR **verte** (lint · typecheck · test · build 5 min 54 ; e2e Playwright 8 min 48).
- **Gate réel** `e2e/gate/profil-societe.spec.ts` **2/2**, pile `grp-a`, aucune interception, images reconstruites depuis `dev` (balance `b5512c6`, dossier `185b1b5`), serveur relu par l'API à chaque étape :
  1. Scénario FE-040 rejoué : le dossier est créé par l'assistant **avec NIF et activité** ; le profil créé les reprend (NIF, objet social, code NAEMA, secteur lus au serveur), ils ne sont donc plus « à compléter ».
  2. **Pays** : `GET /referentiels/pays-supportes` = `["TG"]` et la liste de l'écran = la liste du serveur ; le serveur refuse `FR` à la création (400 `PAYS_NON_SUPPORTE`) et rien n'est créé.
  3. **Création** reprenant NIF et activité du dossier, sans saisie.
  4. **Champ vidé** : « Vider » le NIF ⇒ `GET` après : le NIF est absent, version +1, la complétude le nomme, l'écran dit « Il manque N informations » avec N du serveur.
  5. **Modification concurrente** : deux contextes Playwright (deux sessions) ouvrent le même profil ; le premier enregistre (version +1) ; le second enregistre ⇒ **409 `PROFIL_SOCIETE_MODIFIE_CONCURREMMENT` du serveur** (réponse du navigateur lue), l'écran dit « Quelqu'un a modifié ce profil pendant que vous le changiez » sans aucun code, rien du second n'est écrit (GET) ; recharger et réessayer **passe** (version +2, les deux modifications présentes).
  6. **Pays non pris en charge, pour de vrai** : le formulaire de création est ouvert (liste lue : Togo) ; la publication change ; l'enregistrement reçoit **400 `PAYS_NON_SUPPORTE` du serveur**, l'écran dit « Les règles fiscales de ce pays ne sont pas encore publiées : choisissez un autre pays. Rien n'a été enregistré. » et marque le champ ; rien n'est créé ; l'écran rechargé ne propose plus le Togo mais le pays que le serveur sert (le front n'en connaît aucune liste) ; la publication rétablie, le même geste aboutit (« Profil créé »).

## Comment la publication d'un pays a été fait varier (et ce qui ne l'est pas)
**Aucune route ne publie ni ne dépublie un paquet fiscal** : le manifeste des paquets (`PaquetFiscalRegistry`) est compilé dans l'image de balance-service ; publier un pays est un **déploiement** (« une ligne de manifeste », NFR-A06). Le gate fait donc varier la publication comme un déploiement le ferait : il remplace le code pays du manifeste **compilé** du conteneur en cours (`docker exec -u root … sed`, `TG` → `BJ`) puis redémarre le conteneur — vrai serveur, vraie requête du navigateur, aucune interception — et rétablit le manifeste dans un `finally`. Ce n'est PAS un changement du code de production ; ce que cette preuve ne couvre pas : une dépublication faite par un vrai déploiement d'une autre image (même chemin de code, pas le même geste).

## Non prouvé
- Les profils **déjà créés** avant ce changement ne reprennent pas rétroactivement le NIF du dossier (seule la création le fait) ; et un dossier dont le NIF n'a pas été republié depuis ce changement n'a pas encore de NIF dans le read-model de balance-service : la reprise attend un `dossier.updated` ou la republication opérateur (`npm run republier:dossiers`, qui publie désormais le NIF). Non joué.
- `npm run gen:api` régénère tout `balance.ts` (≈ 2 900 lignes de dérive d'autres stories) : seuls les ajouts de cette story ont été reportés à la main dans `src/types/api/balance.ts` (la régénération large a sa propre story, FE-055).
- Les autres gates ne sont pas rejoués ici (CORRECTIFS-2-ter).

## Pièges
- **Un générateur de barrels crée des `index.ts` non suivis** dans les worktrees (dossier-service, front) pendant la session et en modifie deux dans le front : ne jamais `git add -A`, supprimer les `index.ts` non suivis, `git checkout` les deux modifiés.
- `getByLabel("Pays")` de Playwright est une sous-chaîne : le sélecteur de dossier (`aria-label="Dossier actif : … Pays …"`) et les boutons « Vider … » le rendent ambigu ; les gates utilisent `{ exact: true }`.
- Prettier de l'éditeur reformate des lignes sans rapport (paths.ts) : ne reprendre que ses propres hunks.
