# Journal du groupe A (poste principal)

> Écrit par le groupe A seulement. Lot 1 : `PLAN-4-SESSIONS-2026-11-14.md` §3 (terminé). **Lot 2 :**
> `PLAN-4-SESSIONS-LOT-2-2026-11-16.md` §2 (STORY-905 → 919), **terminé le 2026-11-16**. **Lot 3 :** `PLAN-4-SESSIONS-LOT-3-2026-11-17.md` §2 (STORY-920 → 929), **terminé le 2026-11-17**. **Lot 4 :** `PLAN-4-SESSIONS-LOT-4-2026-11-18.md` §2 — FE-069 ✅ (18/11), puis FE-034 et AP-38.

## État

- 🖥 **poste 2** (02/01) : STORY-1478, première partie, **serveur codé** (balance #247). Le contrat pour l'écran est dans la fiche, « Livraison ». Écran à faire, maquette d'abord : on choisit ce qui s'est passé, tout est prérempli par `GET cahiers/mouvements/a-proposer`.
- 🖥 **poste 2** (02/01, accord de l'utilisateur) : STORY-1478, première partie, **serveur seul** ; l'écran reste à A, le contrat viendra dans la fiche.
- 🖥 **poste 2** (01/01) : STORY-1437, les cinq services sont corrigés. Pour l'écran : une route de plus dans `document-service` (pièces en attente) et cinq refus à traduire, en fin de fiche.
  Ne pas ouvrir l'écran aux cabinets avant l'intégration.
- 🖥 **poste 2** (01/01) : STORY-1437, supprimer un exercice vide et refus du chevauchement à l'ouverture, côté serveur (dossier #94) : routes et refus à la fin de la fiche. Rien à ouvrir aux cabinets encore.
- 🖥 **poste 2** (01/01) : STORY-1437, **les six services sont codés**, non intégrés. Pour l'écran : `GET /dossiers/{dossierId}/exercices/dates/suites` (balance et comptabilité) et
  les refus `CORRECTION_DES_DATES_EN_COURS`, `EXERCICE_PAS_A_JOUR` ; voir « Pour l'écran (A) » à la fin de la fiche. Ne pas l'ouvrir aux cabinets avant l'intégration.
- 🖥 **poste 2** (31/12) : STORY-1437, le serveur de `dossier-service` est codé (PR dossier #93). Le contrat de l'écran (aperçu, puis correction avec `empreinte` et `motif`)
  est dans la fiche, « Routes pour l'écran ». **Ne pas ouvrir l'écran aux cabinets avant la livraison des autres services** : la correction répond 503 d'ici là.
- 🖥 **poste 2** (30/12, accord de l'utilisateur) : STORY-1437, 1440, 1452, 1469 et 1470 réservées, **partie serveur seule** ; leurs écrans
  restent à A. **1470 codée le 31/12** (comptabilité #99, balance #242) : routes et refus dans la fiche, l'écran peut se préparer.
  **1469 codée le 31/12** (comptabilité #100, balance #243) : `aNouveaux.journal` peut être `null` ; « Contrat, pour l'écran » dans la fiche.
  **1452 codée le 31/12** (comptabilité #101, ventes #37) : `reglementAConfirmer`, règlements du comptable et route de réponse ; « Contrat, pour l'écran » dans la fiche.
  **1440 codée le 31/12** (bilan #277) : routes `admin/referentiels/preteurs` pour l'écran de console ; « Contrat, pour l'écran » dans la fiche. Le BFF doit accepter 2 Mo sur le brouillon des exigences.
  Elles seront codées **par-dessus vos branches ouvertes de STORY-1439** et des chaînes, pas depuis `dev`. **Ne les prenez pas.**
  Si une de ces branches change de nom ou de base, dites-le dans `journal-poste-2.md`.
- 🖥 STORY-1447 — **code** : 16 PR `MNV-1447` non fusionnées, à intégrer par le poste 1, dans n'importe quel ordre :
  admin-panel #81, auth #115, balance #240, bilan #275, document #76, dossier #91, expert-comptable #15, kyc #44, catalogue #183, assurance #38, liaison-assureur #13, microfinance #21, notification #125, paie #16, sinistres #74, ventes #36.
  Reste à vous : `paiement`. ⚠ **Une balance d'environ 580 comptes ne passe pas** par `POST …/balances` (100 Ko) : limite à relever,
  liste des routes dans la fiche (AC-5).

### Lot 9 du groupe A (depuis le 2026-12-21) — `_passation-groupe-A/brief-commun-groupe-A-lot9.md`

- **Ordre (décision de l'utilisateur, 22/12)** : FE-159 → FE-160 → **FE-167 → FE-168** → 161 → 162 → 163 → 164 → 166 → 169 → 183 → 102 → 143 → 151 → 165 → 178 → AP-50 → AP-52 → AP-53 → AP-63 → FE-094 → FE-078, puis FE-181, FE-182, FE-157 (serveur incomplet). FE-167 et FE-168 avancent pour débloquer FE-176 et FE-177 de **D** (bandeau cabinet dans « Avec le client », « Mes ventes » du dirigeant) ; D ne reprend pas FE-168. À la fusion de FE-167 puis de FE-168, A écrit à D le dépôt et le chemin de l'app de la PME et l'endroit de l'onglet « Avec le client ».
- **Sans Docker en attendant (décision de l'utilisateur, 22/12)** : pendant qu'une story de A intègre, la suivante se prépare sans pile (PR `[attend Docker]` non fusionnée), puis prend place **au bout de la file Docker commune** des groupes. File du 22/12 : A FE-159 → D FE-191 → C bilan #238 → B (at, puis 1272) → A FE-160 → B 1273.
- ✅ **FE-159 DONE (22/12)** : comptabilité #71 (dev `2a94475`), front #115 (dev `58ed19f`), docs (cette PR) ; écarts arbitrés par Fable et dettes dans la fiche (« Livraison »). Signalé à D par la session de groupe : le socle lettrage-propose AC-7 de comptabilité est rouge sur dev (outbox partagée, antérieur à #71).
- ✅ **FE-160 DONE (23/12)** : front #145 (dev `a3fe2e6`), avec #146 (déconnexion, dev `a7de2df`) et #144 (corrige FE-150, dev `76c7caa`) ; fiche, « Livraison ».
  **Leçon pour tous : une proposition ne doit pas mentir sur un point levé.** Un contrôle « expliqué » (`LEVE`) prenait le titre du contrôle réussi : « Le
  rapprochement est fait, sans écart », alors qu'il est seulement expliqué. Le prototype le rangeait aussi dans « Tout est en ordre » (corrigé). Règle :
  un point levé garde le titre du constat, à part, avec qui, quand et pourquoi. Écrans voisins relus dans le code : obligations (C) et anomalies du journal (FE-163, A)
  n'ont pas ce défaut ; à respecter par FE-161, FE-165 et tout écran qui lira `GET …/periodes/{p}/controles`.
- ✅ **FE-167 et FE-168 DONE (24/12)** : front #163 (dev `2fcd656`, remplace #119 et #121), notification #116 (dev `262bf1d`, D-1179-10 révisée) ; fiches, « Livraison ».
  **Pour D** : FE-176 et FE-177 se rebasent par `git rebase --onto origin/dev da332c0`. L'espace est sous `/espace` ; « Avec le client » est un onglet de la fiche dossier, avant « Journal ».
  Restent hors de #163 : `a-corps-json` (compte : corps partis en texte et non en JSON) et `a-relance-assistant` (FE-191). **Pour B** : les messages de compte d'auth au client disent encore « Prospera ».
- ⚠ **Pour tous (23/12) : pas de `gh pr merge --delete-branch` quand la branche est ouverte dans un worktree dont `node_modules` est une jonction.** gh 2.104
  retire ce worktree, et la suppression suit la jonction : le `node_modules` commun de A a été vidé ainsi. Fusionner sans l'option, puis `git push origin --delete <branche>`.

- **STORY-1413 et STORY-1414 réservées par A (26/12), en code.** 1413 : figer la liasse d'une balance qui porte la provision d'impôt (balance, puis
  bilan). 1414 : un seul calendrier fiscal (fiscal-service), annoncé d'abord sous le numéro 1412, que le poste 2 a pris ; il reprend 1319 et 1320 de C.
  C relit les deux avant tout dépôt.
- **STORY-1416 réservée par A (26/12)** : un portefeuille SFD validé n'annonce plus « balance validée » (balance-service, après 1413).
- **STORY-1483 réservée par A (01/01)** : changer le dirigeant d'une installation en service, à deux personnes.
- **STORY-1482 réservée par A (01/01)** : une alerte de l'installation prévient quelqu'un.
- **STORY-1481 réservée par A (31/12)** : Front du cabinet : la monnaie s'écrit F CFA partout, par une fonction commune.
- **STORY-1480 réservée par A (31/12)** : prévenir les cabinets qui ont envoyé une lettre pendant une relecture annoncée à tort.
- **STORY-1479 réservée par A (31/12)** : déclarer la TVA des prestations de services au règlement.
- **STORY-1478 réservée par A (31/12)** : aux cahiers, enregistrer un mouvement d'argent qui n'est ni une charge ni un produit.
- **STORY-1477 réservée par A (31/12)** : aux cahiers, solder une facture déjà comptée en charge l'année d'avant.
- **STORY-1476 réservée par A (31/12)** : Inviter une personne depuis la coque d'une installation.
- **STORY-1474 réservée par A (30/12)** : Imprimer et exporter le grand livre, le compte d'un tiers et la balance âgée.
- **STORY-1473 réservée par A (30/12)** : Consulter le grand livre, les comptes de tiers et la balance âgée.
- **STORY-1472 réservée par A (30/12)** : Annuler une invitation partie à la mauvaise adresse.
- **STORY-1471 réservée par A (30/12)** : La console sait jusqu'a quand un client refuse un changement de version.
- **STORY-1470 réservée par A (30/12)** : Corriger une tenue choisie par erreur, tant que rien n'est saisi.
- **STORY-1469 réservée par A (30/12)** : Clore l'exercice meme si le suivant change de systeme ou est tenu aux cahiers.
- **STORY-1468 réservée par A (30/12)** : clore la comptabilité d'un exercice à l'écran, passer les à-nouveaux, rouvrir.
- **STORY-1466 réservée par A (30/12)** : la centrale avant la page « Chez les clients » : versions, coordonnees du client, contrat sans dirigeant.
- **STORY-1465 réservée par A (30/12)** : desactiver le compte d une personne partie, dans la coque.
- **STORY-1464 réservée par A (30/12)** : activer sa double authentification dans la coque.
- **STORY-1463 réservée par A (30/12)** : un devis et une facture s'ouvrent dans la coque.
- **STORY-1462 réservée par A (30/12)** : débloquer un membre qui a perdu son second facteur.
- **STORY-1461 réservée par A (30/12)** : noter le dépôt d'une déclaration rectificative.
- **STORY-1459 réservée par A (30/12)** : ne pas proposer l'invitation d'un salarié quand l'espace du déclarant n'est pas réglé.
- **STORY-1457 réservée par A (30/12)** : dire le vrai jour du dépôt d'une déclaration sans liasse.
- **STORY-1455 réservée par A (30/12)** : « Mon profil » dans la coque.
- **STORY-1454 réservée par A (30/12)** : l'écran ouvre une déclaration rectificative.
- **STORY-1453 réservée par A (30/12)** : l'application installée chez un client a ses écrans de connexion.
- **STORY-1452 réservée par A (29/12)** : ne pas relancer un client dont le règlement est déjà en comptabilité.
- **STORY-1451 réservée par A (26/12)** : droits du service balance et du module conseil.
- **STORY-1450 réservée par A (26/12)** : corriger une implantation, et relire les motifs de clôture et de révocation.
- **STORY-1449 réservée par A (26/12)** : dire ce qui reste ouvert avant d'archiver un dossier.
- **STORY-1448 réservée par A (26/12)** : rien ne s'écrit sous un dossier qui vient d'être archivé.
- **STORY-1447 réservée par A (26/12)** : un envoi trop volumineux répond 413, pas 500.
- **STORY-1446 réservée par A (26/12)** : Garder le contrôle fiscal d'un dossier.
- **STORY-1445 réservée par A (26/12)** : Ranger un brouillon rédigé avec l'assistant.
- **STORY-1444 réservée par A (26/12)** : un administrateur ne s'ouvre pas de droits à lui-même par son rôle par défaut.
- **STORY-1443 réservée par A (29/12)** : Une étape déclarée sans objet se relit.
- **STORY-1442 réservée par A (26/12)** : Remplacer le NIF d'une personne redevable.
- **STORY-1441 réservée par A (26/12)** : noter un dépôt fait avant l'arrivée du dossier dans Prospera.
- **STORY-1440 réservée par A (26/12)** : Money Vibes ajoute les banques, les microfinances et les pièces qu elles demandent.
- **STORY-1439 réservée par A (26/12)** : Deux exercices ouverts en même temps pour un dossier.
- **STORY-1438 réservée par A (26/12)** : une liasse rouverte reprend la balance corrigée.
- **STORY-1437 réservée par A (26/12)** : corriger les dates d'un exercice, puis refuser les chevauchements.
- **STORY-1436 réservée par A (26/12)** : deux exercices clos la même année portent deux noms.
- **STORY-1435 réservée par A (26/12)** : une déclaration ne se vise qu'avec la liasse de son exercice.
- **STORY-1434 réservée par A (26/12)** : changer le nom et les adresses d'un client dans la centrale.
- **STORY-1433 réservée par A (26/12)** : une installation arrêtée chez un client prévient tout de suite.
- **STORY-1432 réservée par A (26/12)** : un ancien message de dossier ou d'exercice n'écrase plus un plus récent.
- **STORY-1430 réservée par A (26/12)** : analyser les fichiers reçus avec un antivirus.
- **STORY-1425 réservée par A (26/12)** : retirer un reclassement de compte déjà validé.
- **STORY-1423 réservée par A (26/12)** : deux opérateurs sur la même pièce KYC, aucune marque ne se perd.
- **STORY-1422 réservée par A (26/12)** : ne pas figer une liasse en silence quand l'impôt n'a pas été contrôlé (bilan, avec FE-078).
- **STORY-1420 et STORY-1421 réservées pour B (26/12), écrites par A**, trouvées pendant 1399 : prouver le retour de chaque version publiée ; restaurer remet aussi la version d'avant.

### Lot 7 du groupe A (2026-11-25) — FE-150 ✅, FE-158 ✅

- ✅ **CORRECTIFS-2-bis DONE (02/12)** (STORY-1217, amendement de FE-040) : dossier-service **#67** (`185b1b5`), balance-service **#189** (`b5512c6`), front **#74**. Les quatre écarts backend du profil sont levés à la source : `GET /referentiels/pays-supportes` (la liste dont `PAYS_NON_SUPPORTE` se sert) ; la création reprend le NIF et l'activité déclarés au dossier (le NIF est projeté dans le read-model, **dossier-service le publie désormais sur tous les dossiers**) ; `PATCH { champ: null }` vide un champ facultatif (`400 PROFIL_SOCIETE_CHAMP_NON_VIDABLE` sur raison sociale, forme, pays, devise) ; `PATCH { version }` (dans le corps, comme `PATCH /dossiers/{id}`) : périmée ⇒ `409 PROFIL_SOCIETE_MODIFIE_CONCURREMMENT`. **Les deux refus sont prouvés sur la vraie pile, serveur ET écran** (gate `profil-societe` 2/2, aucune interception) : deux contextes Playwright (le second reçoit 409, phrase à l'écran, recharger puis réessayer passe) ; pays dépublié entre la liste et l'enregistrement (400 du serveur, phrase et champ marqué, rien d'enregistré, l'écran rechargé ne propose plus le Togo). Preuves : balance 311 suites / 6 231 tests + e2e 39 / 2 401 + CI verte ; dossier 121 suites (3 rouges préexistants) ; vitest front 188 fichiers / 2 394. Pièges : (1) **aucune route ne publie ni ne dépublie un paquet fiscal** (le manifeste est compilé dans l'image : publier = déployer) — le gate remplace le code pays du manifeste compilé du conteneur (`docker exec -u root … sed`, puis `docker restart`) et le rétablit dans un `finally` ; (2) un générateur de barrels crée des `index.ts` non suivis dans les worktrees (dossier, front) et en modifie deux : jamais `git add -A` ; (3) `getByLabel("Pays")` de Playwright est une sous-chaîne (sélecteur de dossier « Dossier actif : … Pays … », boutons « Vider … ») : `{ exact: true }` ; (4) `npm run gen:api` régénère ≈ 2 900 lignes de dérive d'autres stories : seuls les ajouts reportés à la main (FE-055 pour la régénération large) ; (5) `referentiel-assets-coherence` rouge sur le poste si `../bilan-service` est le checkout principal en CRLF : `BILAN_SERVICE_DIR=<worktree LF>`. **→ B/C** : rien à servir ; les profils créés avant ce changement ne reprennent pas rétroactivement le NIF (republication opérateur `npm run republier:dossiers` publie maintenant le NIF). Suite : CORRECTIFS-2-ter.
- ✅ **CORRECTIFS-2 DONE (02/12)** (STORY-1216, socle de preuve) : bilan-service **#211**, balance-service **#187** (`5a98ef0`), document-service **#54**, front **#73**. `octroyer` : `PUT` d'abord, sur 409 `INSTALLATION_PAR_LE_MOTEUR` offre (union) + `POST /installations` attendu `TERMINE` ; la pile du gate porte `INSTALLATION_SERVICES` (balance, bilan, comptabilite) et `MOTEUR_JETON_SERVICE` (auth + catalogue). Suites jouées sur le poste : **Node 24, `node_modules` propre, `npm ci` AVEC scripts, `--maxWorkers=4`** (balance 307 suites / 6 165 ; e2e 38 / 2 344 ; document 139 / 1 809 ; e2e 21 / 308). Pièges : `sed`/`dos2unix` sur `src/` corrompt les `.gz` et `.png` (jamais sur les binaires) ; CRLF d'`autocrlf` change les empreintes (`-text` posé sur bilan et document) ; archiver un dossier pendant la propagation du départ d'un collaborateur donne un 409 juste. Gates rejoués : profil-societe, lecture-statuts, octroi-moteur ; les autres gates restent à rejouer à leur prochaine story.
- ✅ **CORRECTIFS-1 DONE (01/12)** (STORY-1215, amendement de FE-041) : balance-service **#184** (`b9dd2af` + `878d7d5` sur `dev`), document-service **#52** (`ce528eb`) et **#53** (`295f721`), prospera-frontend-expert-comptable **#72** (`243dfc9` sur `dev`). Les défauts que FE-041 avait contournés sont corrigés à la source : balance-service ne passe à `PRETE` qu'à la dernière pièce attendue et sert `pieces` (EN_ATTENTE / LUE / ILLISIBLE), 413 au-delà de 10 Mo ; document-service rend le dirigeant « Ama Testeur » (sans civilité, casse normale, accents gardés) et la page de chaque champ (relayée par balance, montrée à l'écran) ; l'écran n'attend plus « chaque pièce ou 60 s ». Preuves : jest balance 78 (ocr) + e2e 30, document 14 suites, vitest + CI front ; **gate réel vert** (3 scénarios, 5,9 min) : PRETE jamais avant la carte CFE (états observés), dirigeant, page, Relire sur profil complet, JPEG/PNG/PDF scanné lus par Tesseract, lecture peu sûre non cochée, 10 Mo lu / au-dessus refusé (écran et 413), « Vérifier à nouveau » après gel du service (`docker pause`), date future refusée (serveur et écran). Pièges : (1) **la provenance d'un champ se cherchait sur la valeur transformée** (« 10000000 » n'est le mot d'aucune page) : le capital perdait sa page, trouvé par le gate, corrigé (document-service #53) ; (2) multer coupe un fichier qui ATTEINT sa limite : `fileSize` = 10 Mo + 1 pour qu'une pièce de 10 Mo pile passe ; (3) `npm ci` en Node 25 échoue sur le binaire kafka-javascript et, lancé à travers une jonction `node_modules`, **vide le node_modules du checkout principal** (restauré par copie) : ne jamais lancer npm dans un worktree dont `node_modules` est une jonction ; (4) des worktrees `_wt-a-*` ont disparu pendant la session (coupure de la session principale) : tout est poussé avant de continuer. Non prouvé : `PAYS_NON_SUPPORTE`, profil modifié entre-temps (vitest seulement), lecture reprise après fermeture du navigateur (écart backend n° 5). Pile `down -v`, verrou rendu, Docker Desktop laissé en marche.
- ✅ **AUTEUR-PROFIL DONE (01/12)** : balance-service **#183** (`dev` `53146ea`, **STORY-1214**), prospera-frontend-expert-comptable **#71** (amendement de FE-040), docs (cette PR). Le profil de la société dit QUI : `creeParUserId` (POST), `modifieParUserId` + `modifieLe` (PATCH, application OCR), toujours du `sub` du JWT ; l'écran dit « Version N · modifiée le … par Prénom Nom » (version 1 : « créé le … par … »), « par un ancien membre du cabinet » si l'auteur est parti, rien s'il est inconnu ou si la liste des membres est tronquée. Preuves : unitaires et e2e du profil, **e2e complète de balance 38 suites / 2 340**, vitest complet 188 fichiers, **gate réel à deux utilisateurs** (créé par A, modifié par B, B parti, aucun identifiant brut) sur balance reconstruite depuis `dev`. Pièges : (1) **balance-service n'a pas de CI** : preuves locales seulement ; (2) les ports 9001 (minio) et 8025/1025 (mailhog) du compose sont pris par Herd sur ce poste : surcharge `ports: !override` (9001→19001, 1025→11025, 8025→18025, ce que `pile.ts` attend déjà) ; (3) le `node_modules` partagé du poste n'a pas le binding natif de `@confluentinc/kafka-javascript` : 12 suites `*.module.spec` de balance ne se chargent pas hors Docker ; (4) `prettier --write` sur un dossier entier réécrit les fins de ligne CRLF du worktree : ne le lancer que sur ses fichiers.
- ✅ **FE-041 DONE (01/12)** : prospera-frontend-expert-comptable **#70** (`4b50bfd` + `06c28dc` sur `dev`), docs (cette PR). « Lire les statuts » (« Relire » sur un profil complet) dans l'onglet « Identité » : dépôt des statuts et de la carte CFE, revue champ par champ (pièce et extrait lu, valeur modifiable ; valeurs sûres cochées ; lecture peu sûre, pièces divergentes et valeur qui remplacerait le profil jamais cochées), « Enregistrer N valeurs » (profil créé d'abord s'il n'existe pas), étape suivante proposée, refus en phrases. Preuves : tsc, eslint, vitest 188 fichiers / 2 367, mutations (trois passes) rouges sauf 1 équivalente, e2e stubbé `dossier-fiche` 11/11, CI verte, **gate réel vert** (vrai document-service, deux PDF synthétiques, conflit de date, valeur corrigée, ligne décochée non écrite, profil créé puis appliqué v2, collaborateur non affecté 404, archivé). Pièges : (1) **`balance-service` passe la proposition à `PRETE` dès la première pièce** et fusionne la seconde plus tard, sans route qui dise combien de pièces étaient attendues : l'écran attend chaque pièce déposée (un champ lu, ou « illisible » dit par le serveur) ou 60 s, et nomme la pièce sans valeur ⇒ **→ C (balance)** : pièces attendues/reçues, ou `PRETE` à la dernière ; (2) `getByLabel` de Playwright cherche une sous-chaîne (« Sigle » trouvait aussi la case « Enregistrer : Sigle ») : `{ exact: true }` ; (3) vitest complet depuis un `cwd` minuscule échoue sur les gardes qui scannent `src` : lancer depuis `C:\` ; (4) l'image document-service (LibreOffice par apt) a pris ~25 min à construire. Non prouvé : « Relire » sur la pile, lecture peu sûre sur la pile (le texte d'un PDF est très sûr), photo JPEG/PNG et PDF scanné, 10 Mo. **→ B (document-service)** : dirigeant lu avec civilité et majuscules (« MONSIEUR AMA TESTEUR »), page. Pile `down -v`, verrou rendu, Docker Desktop laissé en marche pour FE-097.
- ✅ **FE-040 DONE (01/12)** : prospera-frontend-expert-comptable **#69**, docs (cette PR). L'onglet « Identité » est le profil de la société : créer (3 champs d'après le dossier), compléter (seuls les manquants du serveur), corriger (seul le champ changé part), avertissements sans blocage, archivé en lecture, refus en phrases, « Confirmer le régime » → axes. Preuves : mutations 0 survivant, e2e 10/10, **gate réel vert** (création → complet → archivé, collaborateur non affecté 404). Pièges : (1) l'image catalogue de la tête de dev refuse le `PUT` d'octroi de `octroyer` (installation par le moteur) : gate joué avec le catalogue du 25/11 et seulement `balance` ⇒ **→ B/C : adapter `e2e/gate/pile.ts`** ; (2) `mutateAsync` et non `mutate(…, {onSuccess})` : la relecture qui suit l'écriture démonte le formulaire et les rappels de `mutate` meurent avec lui (vu à l'e2e) ; (3) le refus d'écriture sur dossier archivé arrive après la propagation Kafka : le gate patiente ; (4) un gate rejoué à la suite sur la même pile finit en 401 de l'IdP (limite de connexions) : une pile neuve par essai. Pile `down -v`, verrou rendu.
- ✅ **FE-095 DONE (01/12)** : prospera-frontend-expert-comptable **#68** (`f685a0c` + `aecc5de` + `86e1762` sur `dev`), docs (cette PR). Une déclaration rejetée ne clôt rien : réponse « Acceptée / Rejetée » dans la fenêtre de réponse, motif collé et rendu à l'octet, carte « Rejetée » en tête avec « Ce n'est pas terminé » lu sur `obligation.ouverte`, « Corriger la liasse » et « Redéposer la même version », tout redépôt cite le rejeté (`precedentId`), historique à deux lignes. Preuves : tsc, eslint, vitest 2 222, mutations 24/24 rouges, CI verte, **gate réel complet 1/1** (rejet à l'octet, obligation ouverte, liasse VALIDE, redépôt lié, accusé, DEPOSE). Non prouvé : « Corriger la liasse » (version suivante) hors vitest ; images grp-a hors fiscal non reconstruites (npm ci calé sur le réseau). Piège : `ECONNRESET` sur un socket refermé entre deux appels du gate (rejoué dans `pile.ts`) ; un rejet ne publie aucun événement, la liasse reste `VALIDE`. **Écart → C et D** : pas de « correction proposée » côté serveur. Pile `down -v`, verrou rendu.
- ✅ **FE-096 DONE (01/12)** : prospera-frontend-expert-comptable **#67** (`ef145d4` sur `dev`), docs (cette PR). Onglet Classeur du Bilan (décompte, situations, refus en phrase, production du fichier, joint au Dépôt). vitest 2 210, **gate réel complet vert** avec classeur synthétique (NIF posé en F29 du gabarit anonymisé) : fichier produit, transmission, accusé, DEPOSE chez bilan ; lève le gate partiel de FE-081. Piège : `GET /depots` refuse `version` (400) ; le gate a aussi besoin de `GATE_PAQUET_FISCAL`. Pile `down -v`, verrou rendu.
- ✅ **FE-081 DONE (27/11)** : prospera-frontend-expert-comptable **#66** (dépôt de la liasse et son accusé, onglet « Dépôt » du Bilan), docs (cette PR). Mode fiscal ou constat selon les modules, visa qui enchaîne validation et préparation, écart nommé, échéance et retard du serveur, rejet et redépôt gardés pour FE-095. Preuves : tsc, eslint, vitest 179 fichiers / 2 126, 27 mutations rouges sur 27, **gate réel partiel vert** ; **transmission, accusé et DEPOSE non joués sur la vraie pile** (le serveur n'accepte que son classeur, produit depuis un classeur pré-rempli au NIF du dossier ; pièce réelle non utilisée). **→ C (fiscal-service)** : un gabarit de test pré-rempli à un NIF de démo, ou un moyen de produire le livrable sans classeur de client ; codes 422 dans l'OpenAPI ; route pour la pièce de l'accusé ; délai de lecture du classeur (5 Mo).
- ✅ **CI de `dev` réparée (26/11)** : prospera-frontend-expert-comptable **#65** (`2d6836f` sur `dev`). Rouge depuis #62, #63 et #64 : le verrou écrit sous Windows n'avait ni `@emnapi/core`, ni `@emnapi/runtime`, ni `@swc/helpers` (`npm ci` : « Missing … from lock file »), puis quatre tests vitest et deux e2e périmés, cachés par l'échec de `npm ci`, ont été corrigés.
- **Pièges de FE-081 (27/11)** : (1) `.env.local` sans `NEXT_PUBLIC_FISCAL_URL` : l'écran bascule en mode constat sans rien dire (la valeur est inlinée au build, rebâtir). (2) `notification-service` doit être dans la pile (sinon le courriel « verify-email » n'arrive pas). (3) `POST /depots` refuse tout fichier qui n'est pas le classeur de dépôt (`VERSION_FORMAT_ABSENT`), et `POST /livrables-depot/TG/DSF` refuse un classeur au NIF divergent (`NIF_DIVERGENT`) ; la lecture d'un classeur de 5 Mo peut dépasser son délai (`CLASSEUR_TROP_COUTEUX`). (4) Un `return` dans `test.step` ne sort pas du test. (5) Pour FE-095 et FE-096 : voir « Pour FE-095 » et « Pour FE-096 » dans `frontend-stories/FE-081.md`.

- ✅ **FE-150 DONE (26/11)** : prospera-frontend-expert-comptable **#62** (`3ace614` + `24320f5` + `6331a28` sur `dev`), docs (cette PR). « Repris de vos choix » : marque par origine (dossier, cabinet, compte habituel, modifié par vous, suggestion écartée dite) dans la relecture des factures et l'import des cahiers, jamais appliquée seule, sans code à l'écran ; mémoire gérable par dossier (onglet de la fiche, « Mes choix pour ce client ») et par cabinet (profil, administrateur), Oublier avec confirmation, journal. Preuves : tsc, eslint, vitest 1 964/1 964, **28 mutations sur 28 rouges** (1 survivante d'abord), **gate réel vert** 1/1 (deux cabinets, même NIF client, vraie OCR) sur comptabilite `e4a53cc` et balance `58322c4`. Écarts : mémoire du cabinet réservée à l'administrateur (403 `TENANT_ADMIN_REQUIS` constaté, maquette à amender) ; cahiers non joués sur la vraie pile. Demandes à C (contrat de 1098) et à B (régénérer `balance.ts`) dans la fiche. **Pile `down -v` (0 conteneur/réseau/volume), verrou rendu.** Piège : les polices Google font échouer `next build` si le DNS est instable ; `npm run start` puis gate contre ce serveur.
- ✅ **FE-158 DONE (25/11)** : prospera-frontend-expert-comptable **#61** (`502fb69` + `6957b8e` + `c9b4286` sur `dev`), docs (cette PR). La carte « Tenue de l'exercice » en tête de l'onglet Exercices : la tenue proposée (cahiers si SMT, journal sinon, lue dans la décision d'axes), une confirmation d'une phrase, « Tenu au journal » + étape suivante + historique, 200 « Déjà choisi », 409 `TENUE_EXCLUSIVE` relu, douze refus en une phrase sans code, « Choisir la tenue » depuis le refus des factures (qui n'affiche plus son code). Preuves : tsc, eslint, vitest 1 899 (3 délais de 5 s sous charge, rejoués verts seuls), **24 mutations sur 24 rouges** (3 survivantes d'abord, tests ajoutés), e2e simulés 4/4 + 28 voisins, **gate réel vert** 1/1 (3,4 min) sur comptabilite `e4a53cc` et catalogue `0425fef` construits depuis `origin/dev` (le reste en images `grp-a`) : refus au dépôt, journal en un clic, dépôt d'une vraie image accepté, rejeu 200, cahiers 409, dossier B aux cahiers, zéro CORS. Écart : le refus « exercice non ouvert » tombe au **dépôt**, pas à l'ouverture de l'onglet (la sonde répond 200). Demandes à C dans la fiche (tenue proposée, droits, exercice ouvert, messages, sonde). **Pile `down -v`, verrou rendu.**

### Lot 6 du groupe A (2026-11-24) — FE-140 ✅, FE-149 ✅, FE-141 ✅, PRA-01 ✅, PRA-02 ✅, PRA-03 ✅ (hors écrans), PRA-04 ✅, PRA-05 ✅ (hors écrans), PRA-06 ✅ (hors maquette)

- ✅ **AP-59 DONE (26/11)** : le métier de l'organisation, `MoneyVibesGroup/frontend-admin-panel` **#39** (`dev` **`25dc9cb`**, quatre commits rejoués : logique `0665d9e`, écran `9cdf822`, gate `97e7506`, gate résilient `25dc9cb`), docs (cette PR). Le métier est lu au service (liste et fiche), dit en mot court, filtré chez auth (`?vertical=`) et changé en une phrase et un clic (« Changer », droit `entitlement:grant`, refus dits en phrases) ; `legacy` des packs = `cabinet`, `distributeur`, `imf-sfd`, `assurance-cima`, le pack d'un métier en est dérivé (écart n° 2 d'AP-55 levé : plus de métier à nommer). **Gate réel 4/4** (`e2e/gate/metier.spec.ts`) + celui d'AP-55 rejoué 4/4, zéro interception ; **851 tests, 81 fichiers** ; **mutations 24/24 rouges**. Non prouvé : le 409 `VERTICAL_ROLES_INCOMPATIBLES` sur la pile. Piège de pile : la fiche monte la mise en service d'AP-56, donc **les deux espaces + `kyc-service`** et une clé commune sur base neuve (sans `kyc-service`, chaque lecture attend 3 s et le coupe-circuit s'ouvre) ; `down -v` ne retire pas le profil `recette` sans `--profile recette`. Docker : verrou « A AP-59 » pris à 09:50, rendu, `down -v` fait (0 conteneur, réseau, volume `grp-a`). Écarts dans la fiche.
- ✅ **AP-56 DONE (25/11)** : la mise en service dans le réel et les sorties des essais, `MoneyVibesGroup/frontend-admin-panel` **#38** (`dev` **`4501d72`**, trois commits rejoués : logique `4e6d49b`, écran `11fa56b`, gate `4501d72`), docs (cette PR). Fiche d'une organisation dont l'essai est signé : frise en quatre pastilles et **un seul bouton, la prochaine étape** (« Créer dans le réel », puis « Installer l'offre », puis « Mettre en service N modules » avec invités montrés et confirmation d'une phrase) ; écran Essais : l'essai signé reste dans la liste jusqu'à sa mise en service, « Sorties des essais » (interceptions regroupées, autorisation confirmée, destinations, vérification par le catalogue). **802 tests verts**, mutations 25/25 rouges, **gate réel 3/3** sur la pile `grp-a` à deux espaces (zéro interception), `down -v` fait, verrou rendu. **Non prouvé** : « Mettre en service » jusqu'au bout sur la pile (balance et bilan absents), invitations effectives. Écarts (7) et suite pour AP-59 : `frontend-stories/AP-56.md`, « Livraison ».
- ✅ **AP-55 DONE (25/11)** : la section « Offre et mise en service » de la console, `MoneyVibesGroup/frontend-admin-panel` **#37** (`dev` **`a18dda1`**, trois commits rejoués : logique `574ae04`, écran `eede08a`, gate `a18dda1`), docs (cette PR). L'état de l'organisation en une ligne, l'offre du métier cochée d'avance (dépendances ajoutées avec leur raison, verrouillées), « Installer N modules » (offre puis plan), avancement en mots, « Reprendre » pour un plan inachevé ; « Installer l'offre » branché en liste et dans l'écran Essais ; assistant de provisioning retiré. **750 tests verts**, mutations 16/16 rouges, **gate réel 4/4** sur la pile minimale (BFF, catalogue, auth réels, zéro interception), `down -v` fait, verrou rendu. **Non prouvé** : installation jusqu'à `EN_SERVICE` (balance et bilan absents de la pile), issue de « Reprendre », boucle FE-017. **À B** : autoriser `Idempotency-Key` dans le CORS du BFF (le gate l'a bloqué) ; le `PUT` d'octroi unitaire reste côté console jusqu'à son n° 11. Écarts (métier nommé à la main, bouton de liste) et suite pour AP-56/AP-59 : `frontend-stories/AP-55.md`, « Livraison ».
- ✅ **AP-57 DONE (25/11)** : l'écran « Essais » de la console, `MoneyVibesGroup/frontend-admin-panel` **#36** (`dev` **`d2e373a`**, quatre commits rejoués : maquette `bc47c64`, types `925603a`, écran `a4693c9`, gate `96075fd`, puis `d2e373a`), docs (cette PR). Ouvrir (nom, métier, courriel, jeu coché, prénom et nom de l'administrateur facultatifs), liste à une action par ligne, prolonger, signer, reprendre l'import, effacer avec confirmation et certificat, invitation de l'administrateur (interceptée ⇒ « Autoriser cette adresse » puis ouverture rejouée). Types régénérés depuis l'OpenAPI du BFF (+18 chemins). **742 tests verts**, mutations 10/10 rouges, **gate réel 4/4** sur la pile `grp-a` à deux espaces (zéro interception), `down -v` fait, verrou rendu. **Non prouvé** : effacement complet avec certificat sur la pile, clic « Prolonger » (proposé dans la dernière semaine seulement). Maquette amendée le 25/11 (non revalidée). « Installer l'offre » désactivé jusqu'à AP-55 ; lire la fiche `frontend-stories/AP-57.md`, « Livraison », pour AP-55 et AP-56.
- ✅ **PRA-01 DONE (25/11)** : `MoneyVibesGroup/prospera-app` **#1** (`dev` `8d19099`), docs (cette PR). Premier commit du dépôt (`main` `63a1fbb`), `dev` posée par défaut, code sur `pra-01` : arbre du Structural Seed (README d'une ligne par dossier vide), kit `src/coque/ui/` (shadcn + `<Liste>`, `<EtatVide>`, `<ErreurApi>`, `<Confirmer>`), `registre.ts` et `descripteur.ts` typés, `/accueil` sur :3200, règles qui rougissent (`boundaries/dependencies`, imports d'interface hors kit, `Date.now()`, `dangerouslySetInnerHTML`, anti-verticale), budget 138 293 → 152 123 octets gzip, CI Node 24 verte. tsc 0, lint 0, Vitest 23/23, build vert, huit mutations rouges (fiche, « Livraison »). **Non prouvé** : le rouge du budget n'est pas rejoué dans la CI GitHub (prouvé en local). **Écarts** : versions de l'app expert-comptable (Next 16.2.10, React 19.2.4), en retrait de la Stack de la spine ; protection de `main` impossible (403, dépôt privé sur offre gratuite) ; `src/modules/instance/` non créé (à C, PRA-09) ; dossiers de C = un README « Squelette ».
- ✅ **PRA-02 DONE (25/11)** : le profil `coque` (Traefik 3.7.0 sur :8080), `prospera-app` **#2** (`dev` `90db6d4`), docs (cette PR). **Passation C → A** : la story est passée de C à A le 25/11, avec l'accord de la session C (PRA-03 en dépend, PRA-05 doit finir le 04/12). **C ne prend rien du lot 7 pour l'instant, PRA-07, 08 et 09 comprises : c'est l'utilisateur qui décidera.** Le compose racine n'est suivi par aucun dépôt : le profil vit dans `prospera-app/infra/compose.coque.yml` + `infra/traefik/dynamique.yml` (décision de l'utilisateur), superposé au compose racine sans le modifier (`docker compose config` identique avant/après). AC-1 → AC-6 prouvés sur `grp-a` (deux mutations rouges). **Non prouvé** : AC-2 avec un jeton valide (401 seulement). **Écarts** : fichier à part et non `docker-compose.yml` ; `/api/reseau/v1/module` n'existe pas (preuve par `/health`) ; `reseau-service` absent du compose racine. Voir « Livraison » de `frontend-stories/PRA-02.md`.
- ✅ **PRA-03 DONE HORS ÉCRANS (25/11)** : `prospera-app` **#3** (`dev` `647d336`), docs (cette PR). Routes `/coque/session/*` (POST, en-tête de la coque, contrôle d'`Origin`), cookie de refresh aux six attributs, `/coque/config`, `/coque/sante`, `proxy.ts` (CSP à nonce), jeton en mémoire + rafraîchissement sérialisé, `FournisseursCoque`. Vitest 61/61, 13 mutations rouges, e2e 3/3 sur la pile réelle, budget 146 901 / 152 123. **Les écrans de `(auth)`, AC-0 et AC-7 ne sont pas faits** : maquette absente, rien de validé par l'utilisateur ; story de suite à nommer. Voir la fiche.
- ✅ **PRA-04 DONE (25/11)** : le client d'API unique, `prospera-app` **#4** (`dev` `2ff4707`), docs (cette PR). `creerClient(code)` / `creerClientPublic(code)` (`/api/<code>/v1` relatif, jeton, `X-Request-Id`, **une** reprise sur 401 partagée, 401 tardif sans second rafraîchissement), refus de droit (`403 <MODULE>_NOT_ENTITLED`, `ABONNEMENT_EXPIRE`) levés en `RequeteAnnulee` avec une relecture par rafale de 5 s (`surRefusDeDroit`, que PRA-05 branche), `ApiError`, `signaler`, `creerTeleversement` (tus), réglages du `QueryClient`, `<ErreurApi erreur>`, `npm run contrats -- auth`. Vitest 101/101 (61 → 101), build vert, budget 147 055 / 152 123, **40 mutations rouges**. **Non prouvé** : tus contre un vrai serveur (pile fausse), `npm run contrats --depuis-url`, le client contre `auth-service` et Traefik (aucun Docker pris). **Écarts** : `RequeteAnnulee` et non une promesse éternelle ; types d'`auth` depuis la copie du contrat `moi/droits`, pas l'OpenAPI complet. Voir « Livraison » de `frontend-stories/PRA-04.md`.
- ✅ **PRA-05 DONE HORS ÉCRANS (25/11)** : l'état publié lu une seule fois, `prospera-app` **#5** (`dev` `25452ca`), docs (cette PR). Copies gardées de `etat-publie.openapi.json` 1.0.0 et `matrice-etats.json` (`versionMatrice: 1`) avec `ORIGINE.json` (catalogue `1aa17ae`), types et table « état → ouvert, écriture, bandeau, destinataire » GÉNÉRÉS, `useModule`/`useDroit`/`useMaintenant`/`useEtatPublie`, lecture sous `['coque','etat-publie']` (30 s onglet visible, retour sur l'onglet, reconnexion, refus de droit), échec = ancien état gardé, matrice inconnue ou espace différent = tout fermé, purge des requêtes d'un module qui se ferme. Vitest 179/179, 14 mutations rouges, AC-9 joué sur la pile réelle (`grp-a`), budget 148 637 / 152 123. **AD-23 (décision de A, contestable)** : la route existe depuis STORY-936, la « doublure » se réduit à neuf jeux de lecture générés, aucun serveur. **Aucun écran** : « service momentanément indisponible » et l'erreur de déploiement sont des statuts, à rendre avec la maquette de PRA-06.
- ✅ **PRA-06 DONE (25/11)** : le registre, le menu, la garde unique et les écrans d'état, `prospera-app` **#6** (`dev` `bb43d30`), docs (cette PR). `src/app/(app)/m/layout.tsx` = `<Garde>` (n'ouvre que sur `pret` + module ouvert + droit de l'entrée au plus long préfixe, lu dans `droitsEffectifs`), filet `m/[code]/[[...reste]]` (une URL saisie à la main rend « non installé »), `construireMenu`/`<Menu />`, `lienVers`, registre `[instance]` (entrée de TEST, dossiers de C), test de concordance modules/registre/pages (`outils/concordance/`), matrice jouée sur les neuf états. Vitest 256/256 (179 → 256), e2e Playwright + axe 14/14 (sans Docker, `page.route`), 23 mutations unitaires + 2 e2e rouges (une survivante au premier jet : le menu qui ignore l'état ouvert). **Budget de `/accueil` REBASÉ, pas tenu** : 148 637 → 159 378 octets gzip, budget 152 123 → 175 316 ; cause = le cœur de `use-intl` (39 Ko bruts) entre dans le premier chargement dès qu'un composant client traduit ; alternative non prise : `NextIntlClientProvider` hors du layout racine. **Décision à confirmer par l'utilisateur.** **Aucune maquette** : écrans d'état par `<EtatVide>`/`<ErreurApi>`, menu non monté (PRA-08) ; AC-7 prouvé pour axe, pas pour la conformité. `liens` du descripteur = `{ nom, chemin }`. **Non prouvé** : la garde sur la pile réelle (Integration Gate de PRA-11). **À prévenir : C** (PRA-08, PRA-09 débloquées ; `src/modules/instance/` et `m/instance/` existent avec une entrée de test à remplacer).
- **Suite** : **PRA-10** (module `reseau`) et **PRA-11** : lire « Ce que PRA-10 et PRA-11 doivent savoir » dans `frontend-stories/PRA-06.md`.

- ✅ **FE-141 DONE (25/11)** : prospera-frontend-expert-comptable **#60** (`64c5ecb` + `8ca3acd` sur `dev`), docs (cette PR). Bilan › Analyse : 19 indicateurs en quatre familles, N et N-1 du serveur, **verdicts du serveur seuls** (STORY-1076 : `POIDS_CAPITAUX_PROPRES`, `LIQUIDITE_GENERALE`, `MARGE_NETTE` sourcés BCEAO, BON et RISQUE ; les 16 autres « Aucun repère » en une phrase), ligne qui s'ouvre (formule, postes, repère et source), incalculable avec son motif traduit, non applicable, bloc « Si le prêt est accordé » **sans verdict** (D-141-3). Preuves : tsc, eslint, vitest 1 825/1 832 (7 délais de 5 s hors story, rejoués 30/30), build, e2e simulés 6/6, **gate réel vert** sur `grp-a` (bilan-service construit depuis `origin/dev` `e4cee3e` : BON sourcé, « Aucun repère », « Délai de rotation des stocks » incalculable, montant en francs, dette) et **gate FE-069 rejoué vert**. Écart à la maquette écrit dans la fiche : ses repères « exemple » ne sont pas repris. Pile `down -v`, verrou rendu, session C prévenue.
- **Suite** : lot 6 de A restant : AP-55, AP-57, AP-59 (console) ; FE-150 quand STORY-1099 sera sur `dev`.

- ✅ **FE-149 DONE (24/11)** : prospera-frontend-expert-comptable **#59** (`620b9bd` + `47f190c` sur `dev`), docs (cette PR). Atelier › Factures : déposer (vrai téléversement, « Voir » avant l'envoi), relire (champs modifiables, **écriture éditable dans son tableau**, **aperçu `POST …/apercu` à chaque modification après 400 ms**, aucun recalcul local), inscrire au brouillard, brouillard et journaux, valider avec confirmation, renvoi SMT. Preuves : tsc, eslint, vitest, build, e2e simulés 3/3 (+ suite 288/289, le rouge est `atelier-saisie`, regex d'URL antérieure), **gate réel vert** (deux vraies images lues par l'OCR, Q-209 ligne à ligne, déséquilibre dit par le serveur, validation AC-000001/2, étanchéité, zéro CORS) sur comptabilite construit depuis `origin/dev` **`979ed53`** ; **gate FE-069 rejoué vert**. Autres services de la pile : images `grp-a` existantes (écart écrit dans la fiche). Décisions D-149-1 à 6 dans la fiche. **Pile `down -v`, verrou rendu, session C prévenue.**
- **Écart nommé (D-149-1)** : comptabilite refuse tout dépôt tant que l'exercice n'est pas ouvert à la comptabilité (`EXERCICE_NON_OUVERT`) ; le choix de la tenue (JOURNAL ou CAHIERS, définitif) n'a aucun écran : le gate l'ouvre par l'API. **Story à écrire : « Choisir la tenue de l'exercice »** (maquette d'abord).
- **Suite** : **FE-150** quand STORY-1099 sera fusionnée sur `dev`, sinon **FE-141**.

- ✅ **FE-140 DONE (24/11)** : prospera-frontend-expert-comptable **#58** (`eb542a3` sur `dev`), docs (cette PR). L'onglet « Financement » (module ouvert), la liste, la création pré-remplie (objet + montant), l'étape « Les chiffres » (emprunts, échéancier, indicateurs de dette), les états et droits, les versions, les refus de 1083/1084 dits en métier ; les six autres étapes grisées « bientôt » (D-140-1). Preuves : vitest 1 768 verts, e2e simulés, **gate réel vert sur `grp-a`** (financement 1/1, FE-069 1/1) ; valeur de référence lue au franc (658 346 / 658 339 / 6 600 601). Décisions D-140-1 à 8 dans la fiche.
- **Écart backend → B (24/11) — ouverte** : `ValeurIndicateurDto` existe deux fois dans bilan-service, l'OpenAPI des indicateurs de dette est faux ; `tickets/TICKET-BACKEND-financement-schema-valeur-indicateur.md`. Aucun correctif fait par A.
- **Constats pour la suite** : (1) aucune route ne liste les banques : FE-152 attend STORY-1105 / AP-50 (D-140-2) ; (2) « Remis » ne sait pas s'il y a un dossier figé avant STORY-1086 : à masquer dans FE-142 (D-140-4) ; (3) `bilan.ts` committé avait dérivé du service (régénération large, tsc vert).
- **Suite** : **FE-149** (les factures deviennent des écritures) quand sa maquette sera validée ; puis FE-150, FE-141, AP-55, AP-57, AP-59.
- **Docker** : pile `grp-a` construite à partir des images du 19/11 (`up --no-build`) car le poste était saturé (9 `npm ci` en parallèle : >1 h, fetchs à 600 s) ; ces images contiennent 1083/1084 (bilan et auth postérieurs aux commits du 18/11) ; `down -v` fait, verrou rendu, session C prévenue.

### Pièges du 24/11 (FE-149)

- **`npm ci` échoue** (« Missing: @emnapi/core@1.11.3 from lock file ») : le verrou du front est désynchronisé depuis #56. `npm install --no-save` installe sans toucher au verrou (aucune jonction, un seul `node_modules`).
- **`.env.local` sans `NEXT_PUBLIC_COMPTABILITE_URL`** : la valeur est inlinée au build ; sans elle, tout appel à comptabilite échoue en « Le geste n'a pas abouti » sans autre trace. Rebâtir après l'avoir posée.
- **L'IdP doit stamper `comptabilite-service` dans l'`aud`** (`AUTH_AUDIENCE` de l'auth-service) ; le compose racine ne le fait pas : surcouche `gate-fe149.yml`. Le service se branche sur le Kafka RACINE (l'état publié du module y arrive).
- **L'exercice doit être ouvert à la comptabilité** (`POST …/exercices/{e}/ouverture {tenue}`) avant tout dépôt : sinon 404 `EXERCICE_NON_OUVERT`. La sonde `GET …/lots` répond 200 avant.
- **Tesseract ne lit pas un PDF** : le gate rend de vraies factures en PNG dans le navigateur (texte au format du parseur : `FACTURE N°`, `FOURNISSEUR :`, `NIF :`, `DATE DE FACTURE :`, `MONTANT HT :`, `TVA (18%) :`, `TOTAL TTC :`). L'OCR a lu les deux factures sans erreur.
- **Deux gates à la suite** épuisent les 5 connexions par minute de l'IdP : attendre 100 s entre les deux.
- **Une classe de schéma homonyme** (`PropositionDto` du lettrage et des factures) a été disambiguée côté service : la génération de types donne bien celle des factures.
- **Testing Library replie les espaces fines insécables** des montants : comparer avec `/117\s000/`.
- **Docker Desktop** : `docker_data.vhdx` resté attaché après un compactage ⇒ « unable to start » (geste de l'utilisateur, administrateur).
- **Poste** : un seul `npm install`, un seul build d'image ; `vitest` en parallèle d'un build donne des délais de 5 s (rejouer les fichiers seuls).

### Pièges du 25/11 (FE-141)

- **`git archive` sous Windows convertit les fins de ligne** (`core.autocrlf=true`) : l'asset `syscohada-revise-2.3.json` change de sha256 (122 767 octets au lieu de 117 871) et bilan-service répond **502 « Référentiel non intègre (checksum invalide) »** à la création d'une liasse. Archiver avec `git -c core.autocrlf=false archive`.
- **Prettier sur un dossier entier** (`prettier --write src/features/bilan`) réécrit des dizaines de fichiers existants : le cibler fichier par fichier.
- **Deux `playwright test` en même temps dans le même dossier** se bloquent sur `.next/lock` (le second échoue sur « next build still in progress ») : un seul à la fois, `rm -rf .next` après un arrêt brutal.
- **`getByText('Exercice précédent')` est insensible à la casse et prend les sous-chaînes** : « Comparé à l'exercice précédent » le trouve ; utiliser `{ exact: true }`.
- **Montants de la liasse** : unités mineures, lues en francs par `formatMontantMineur` (÷ 100) ; sans cela l'écran affiche 100 fois trop.
- **Gate** : la balance « validée » met quelques secondes à être lue par bilan-service (« La balance n'est pas validée » passager : rejouer le geste) ; une demande de prêt par l'API exige `exerciceReference` ; pour un incalculable, une balance sans achat (délais des stocks et des fournisseurs : « rien à diviser »).
- **`npm run build` + `vitest` complet en parallèle** : 7 tests de 4 fichiers sans rapport dépassent 5 s ; rejouer ces fichiers seuls.

### Pièges du 24/11 (FE-140)

- **Poste saturé** : RAM ~1 Go libre, disque C: plein à 100 % en fin de story (« No space left on device » sur un `git rebase`). Ne jamais lancer plusieurs builds d'images en parallèle ; ne pas dupliquer `node_modules` (copie de 400 paquets : >1 h sous charge). Mailhog et la console MinIO : surcouche `ports: !override` (8025 est tenu par Herd) et `GATE_MAILHOG_URL=http://localhost:18025`.
- **Docker Desktop a redémarré en cours de gate** (ECONNRESET) : les conteneurs d'infra sont sortis en 255 ; `up -d --no-build` de la même commande les relève.
- **Testing Library replie les espaces insécables** : comparer les montants avec `{ normalizer: (t) => t }`.
- **Un composant « Avis » qui ignore ses props** a masqué un `data-testid` jusqu'au gate : étaler `...reste`.
- `gh pr merge` peut planter par manque de mémoire (« cannot allocate memory ») après avoir fusionné : vérifier par `gh api …/pulls/<n> --jq .merged`.


### Des factures aux écritures, et la liasse face aux déclarations (2026-11-23) — session du groupe C

Consigne de l'utilisateur du 23/11 à la session du groupe C (`moneyvibes-apps-dc`) : coder **STORY-1097, puis 1098, puis
1099, puis 1101**, une à la fois ; contrat annoncé avant le code ; PR fusionnées (`gh pr merge --rebase`, code sur `dev`,
docs sur `main`) avant la suivante ; noté ici. Ne pas toucher `prospera-frontend-expert-comptable` ni
`platform-catalog-service` (tenus par la session A) ; verrou Docker demandé à la session A et rendu dès le gate fini ;
tout changement du manifeste `comptabilite` signalé à la session A, qui le recopie au catalogue.

- ✅ **STORY-1097 DONE (23/11)** : comptabilite-service **#17** (`cd737dd` sur `dev`), contrat stories **#751**.
  Unitaires Node 24 994 (+3 ignorés), mutation 10/10 sur les règles, `test:socle` 319 verts (suite `factures`), gate
  de câblage sur `grp-c` vert (healthy, routes neuves 401, OpenAPI), verrou Docker rendu (pris à A le 23/11 après
  FE-148). Manifeste `comptabilite` **0.3.0** (2 routes de lecture), dans les deux copies : **→ A, recopie au
  catalogue** (ci-dessous). Décisions D-1097-1 → 14 dans la fiche.
- ✅ **STORY-1098 DONE (23/11)** : comptabilite-service **#18** (`6e4132b` sur `dev`), contrat stories **#755**.
  Unitaires Node 24 1001 (+3 ignorés), mutation 5/5, `test:socle` 331/331 (suite `memoire`), gate `grp-c` vert.
  Manifeste `comptabilite` **0.4.0**. **Verrou Docker** : la session A était injoignable (47 disparue ; b4 et 9c ne
  sont pas A ; 88 muet) ; l'utilisateur a autorisé de prendre le verrou sur un poste libre ; rendu après le gate.
  **Catalogue** : l'utilisateur a demandé à la session C de recopier elle-même le manifeste 0.4.0 au catalogue cette
  fois (la 0.3.0 n'y a jamais été semée : on passe de 0.2.0 à 0.4.0).
- 🟡 **STORY-1099** (mémoire des choix dans les cahiers, `balance-service`) : contrat annoncé le 23/11 (« ⚠ Contrats »
  et la fiche). Code sur la branche `MNV-1099`.
- ⚠️ STORY-1101 n'est pas encore sur `main` : sa fiche est dans la PR #730, ouverte. Il faudra la fusionner avant
  d'y arriver.

### Le plan comptable propre (2026-11-21 → 23) — STORY-1094 ✅, 1095 ✅, 1096 ✅, FE-148 ✅

- ✅ **STORY-1094 DONE (21/11)** : comptabilite-service **#13** (`a98ec56` sur `dev`), contrat stories **#745**. Unitaires 889/889 (Node 24), `test:socle` 273/273 (29 neufs), mutation 18/18, gate de câblage grp-a vert (healthy, routes neuves 401), verrou Docker rendu. Décisions D-1094-1 → 8 dans la fiche (plan publié = donnée générée ; `TENANT_ADMIN` sans droit neuf ; classe 9 saisissable ; `BQ1` accepté par les écritures). Demande à B : recopier le manifeste au catalogue.
- ✅ **STORY-1096 DONE (21/11), AC-4 à rejouer sur un export réel** : comptabilite-service **#15** (`2f358dc` sur `dev`), contrat stories **#749**. Unitaires 938, `test:socle` 308/308 (19 neufs), mutation 10/10 + 5/5 au socle, gate de câblage grp-a vert, verrou rendu. Décisions D-1096-1 → 8 dans la fiche (collectifs non recréés ; un compte du plan est « déjà connu » ; aperçu puis enregistrement par version et empreinte ; un acte `PLAN_IMPORTE`). **Reste à l'utilisateur** : fournir un vrai export Sage 100 anonymisé pour rejouer l'AC-4 (surtout les mots des journaux et l'encodage). FE-148 (l'écran) peut brancher les trois stories.
- ✅ **STORY-1095 DONE (21/11)** : comptabilite-service **#14** (`0d93c5d` sur `dev`), contrat stories **#746**. Unitaires 910 (Node 24), `test:socle` 289/289 (16 neufs), mutation 10/10 (+3 au socle), gate de câblage grp-a vert, verrou rendu. Décisions D-1095-1 → 7 dans la fiche (responsable lu chez dossier-service ; `@AutoriseParLeService` ; famille du dossier ; archivé en lecture seule ; masque réservé aux comptes du modèle).
- **Suite** : STORY-1096 (import du plan de Sage 100, aperçu puis enregistrement) — dépend d'un vrai export fourni par l'utilisateur pour AC-4 ; FE-148 (l'écran) est dessiné par une autre session.
- ✅ **FE-148 DONE (23/11)** : prospera-frontend-expert-comptable **#57**. comptabilite-service branché au front (préfixe `/compta` retiré, `NEXT_PUBLIC_COMPTABILITE_URL`, types générés, 53 chemins). **Gate réel vert deux fois** (`e2e/gate/plan-comptable.spec.ts` : import Sage 13 créés, réimport sans effet, héritage, refus sans racine corrigé en un clic, masque, étanchéité A/B, collaborateur en lecture seule, zéro CORS) et gate FE-069 rejoué vert après le déplacement des gestes communs (`e2e/gate/ecran.ts`). Pile `grp-a` depuis `origin/dev` de 10 services, `down -v`, verrou rendu à la session C. Décisions D-148-1 → 8 dans la fiche. **Écarts** : aucune réactivation d'un compte ou d'un journal désactivé (désactivation sans retour, l'écran le dit) ; `ResultatDImportDto` typé faiblement dans l'OpenAPI ; manifeste `comptabilite` passé en **0.2.0** (« ⚠ Contrats »). Manifeste 0.2.0 fusionné dans les trois exemplaires : prospera-stories #752 (`c00c5bb`), comptabilite-service #16 (`41d0dbc`), catalogue #64 (`8b4c84c`, recopie depuis `c00c5bb`, garde verte, 473 tests). **Lot 5 de A clos**, sauf l'AC-4 de 1096 sur un vrai export (geste de l'utilisateur).

### Le parcours réel du dossier de financement (2026-11-21) — fiches écrites, PR de docs à présenter à l'utilisateur

- **Source** : la maquette de FE-140, **validée par l'utilisateur le 21/11** (PR #741, « identique à ce qui se passe dans la vraie
  vie pour un expert-comptable »). Chaque bloc de la maquette dit en note ce que le backend sert (1083, 1084) et ce qui vient.
  Ces notes sont devenues des stories.
- **Décisions de l'utilisateur (20-21/11), inscrites comme telles dans les fiches** : pas de consentement BIC ; pièces selon le
  **profil** (société établie, jeune société) et la **relation** avec chaque banque (déjà client à compte mouvementé, nouveau
  client) ; pro forma **obligatoire et bloquant** pour un matériel, **TTC** ; garanties **saisies** par le cabinet ; plan de
  trésorerie mensuel **exigé** pour une jeune société ; plan d'affaires et note **pré-remplis, en Word, redéposés** ; textes
  **sans IA** (option IA à décider par l'utilisateur : PRD assistant IA, FR-IA07 et FR-IA09) ; **partout où c'est déposer, un
  vrai téléversement ; tout fichier déposé ou généré se voit dans l'application avant tout téléchargement** (21/11).
- **Écrit (docs seulement, aucun code)** : STORY-1104 → 1111 (`stories/`), FE-152 → 157 (`frontend-stories/`) ; amendées « le 21/11 » :
  STORY-1085 et 1086 (**elles n'avaient pas de fiche : l'amendement est dans leur bloc de `epics-services-cabinet-2026-11-18.md`**),
  AP-50 (idem), FE-140 (portée), FE-142 (redécoupée, 5 → 3 pts), PRD §4.1 (FR-1b, 1c, 1d, 1e, 5b, 6b, amendements de FR-1, FR-2,
  FR-5, FR-17) ; table de couverture des épics.
- **Ids** : STORY-1104 → 1111 et FE-152 → 157 vérifiés libres sur toutes les branches distantes et dans les PR ouvertes (#730 tient
  1101 → 1102). `story_id_high_water_mark` : **STORY-1111**. Non slottées.
- **Le contrat commun du dépôt et de l'aperçu** (STORY-1104, D-1104-9) : un seul chemin pour tout fichier (`POST …/documents`,
  `GET …/apercu`, `GET …/fichier`), réutilisé par 1085, 1086, 1106, 1107, 1108, 1109, 1110. **Rien n'est livré** : il faut d'abord la demande
  à C ci-dessous.
- **Écarts avec la maquette, à corriger au prochain passage sur le prototype** : (1) « +150 % du CA 2025 » doit se lire « 150 % du CA
  2025 » (24 000 000 sur 16 000 000) ; (2) les brouillons chiffrés du projet (24 000 000 / 32 000 000 / 34 000 000 ; 55 % ; 3 000 000 /
  4 200 000 / 4 400 000) sont des valeurs de démonstration : le serveur n'invente aucun chiffre (STORY-1111, D-1111-1) ; (3) deux
  jeux de chiffres coexistent dans les tableaux de la maquette (couverture 1,92 / 1,62 / 1,65 pour la projection « Avec le camion
  (version 2) » déjà dessinée, 1,76 / 1,56 / 1,65 pour celle créée depuis l'historique) : **la référence des stories est le second**.
- **Nommé, sans fiche, pour plus tard** : le **lien de dépôt** envoyé au client pour qu'il téléverse lui-même ses pièces ; la **mission
  facturable du montage de dossier** (module missions, EPIC-268) ; la **lecture OCR du pro forma** ; les **alertes d'expiration** des
  pièces (pro forma, attestations OTR et CNSS) ; les documents à générer que la maquette montre et que 1109 ne couvre pas (déclaration
  de patrimoine de la caution, modèle de CV du promoteur, formulaires d'ouverture de compte et de connaissance client de la banque,
  bilan d'ouverture d'une jeune société) ; l'**enregistrement de l'emprunt décaissé** comme dette existante des dossiers suivants.
- **Ordre de réalisation proposé** (dépendances : AP-50 avant 1085 ; 1104 avant 1106, 1110 et 1111 ; 1105 avant 1107 ; 1085 avant 1086) :

  | # | Story | Points | Dépend de | Écran qui la sert |
  |:--:|---|:--:|---|---|
  | 1 | AP-50 amendée (référentiel étendu) | 8 (+3) | — | console |
  | 2 | STORY-1104 le projet financé et le contrat des documents | 5 | demande à C (dépôt, aperçu) | FE-152 |
  | 3 | STORY-1105 plusieurs banques, relation, profil | 5 | 1083 | FE-152 |
  | 4 | STORY-1106 les garanties | 5 | 1104 | FE-154 |
  | 5 | STORY-1110 la trésorerie mensuelle | 5 | 1104, 1084 | FE-157 |
  | 6 | STORY-1111 les aides à la décision | 13 | 1104, 1084, 071 | FE-157 |
  | 7 | STORY-1085 amendée (exigences par profil et relation) | 8 (+3) | AP-50, 1104, 1105 ; lit 1109, 1110, 1111 | FE-153 |
  | 8 | STORY-1109 les documents générés | 13 | 1104, 1105, 1106, 1110, 1111 ; demande à C (rendu) | FE-156 |
  | 9 | STORY-1086 amendée (un dossier par banque, synthèse) | 13 (+5) | 1085, 1106, 1109, 1110, 1111 | FE-142 (3 pts) |
  | 10 | STORY-1107 le suivi banque par banque | 8 | 1105, 1086 | FE-155 |
  | 11 | STORY-1108 conditions et décaissement | 3 | 1107 | FE-155 |

  Écrans : FE-140 (5, liste et chiffres) d'abord ; FE-152 (5) après 1104 et 1105 ; FE-154 (3) après 1106 ; FE-157 (8) après 1110 et 1111 ;
  FE-153 (8) après 1085 ; FE-156 (8) après 1109 ; FE-142 (3) après 1086 ; FE-155 (8) après 1108.
  **Points écrits ou ajoutés ce 21/11 : 106** (8 stories neuves 57 + 6 écrans neufs 40 + amendements : AP-50 +3, 1085 +3, 1086 +5,
  FE-142 −2). **Reste à construire pour le parcours complet : 134** (backend 86 : 57 neuves + AP-50 8 + 1085 8 + 1086 13 ; écrans 48 :
  40 neufs + FE-140 5 + FE-142 3). Estimation de A, à relire au prochain plan.

### Lot 4 (ordre validé le 2026-11-18) — en attente du plan

- **Réponses de l'utilisateur (2026-11-18)** à l'analyse des journaux des lots 1 à 3 :
  1. **Ordre du lot 4 de A, validé** : STORY-1080 d'abord, puis les demandes ouvertes de B et de D (ci-dessous).
     Identifiants réservés au tracker : **STORY-1080 → 1082** (au-delà de la plage de D, 1030 → 1079).
  2. **FE-069** : l'utilisateur s'en charge (porteur, date). A n'y touche pas sans consigne.
  3. **D-923-1 renversée** : le relais BFF `PATCH /dossiers/{id}` s'ouvre au **collaborateur**, comme le plan du
     lot 3 le disait ⇒ **STORY-1081**.
  4. **D-928-3 remplacée** : le dossier de démonstration se crée dans `dossier-service`, par une route appelable par le
     moteur ⇒ **STORY-1082** (ferme le ticket `dossier-de-demonstration-sans-creation-par-le-moteur`).
  5. **Confirmés** : D-926-2 (balances anciennes `NON_ENREGISTREE`, sans migration), D-926-6 (route de provenance
     sous `/balance/`), STORY-300 (tout membre du cabinet lit le fichier déposé).
  6. **Gestes réservés, vérifiés le 2026-11-18** : « Rebase and merge » seul sur les 32 dépôts dont le compte voit les
     réglages (dont `prospera-plateforme`, `reseau-service`, les cinq du distributeur, `centrale-service`,
     `agent-instance`, `prospera-comptabilite-service`, les trois de C). Réglage invisible (compte en lecture seule) :
     `prospera-frontend-admin-panel` (ancien ; la console vit dans `frontend-admin-panel`), `prospera-platform-config`,
     `prospera-infra`, `moneyvibeswebsite`. **Node 24 toujours absent du poste principal** (nvm : 25.2.1 seule ;
     Laragon : 22) : les `*.module.spec.ts` restent rouges en local (`bindings`).
- **Ordre du lot 4 de A** (identifiants des points 4 et 5 : au plan du lot 4) :
  1. **STORY-1080** : les six routes `…/verifications/…` de balance et de bilan (`verification-installation@1`) ;
     `INSTALLATION_SERVICES` au catalogue de la recette ; `cabinet-moteur` installe par `POST /installations` (le
     test D-929-1 s'inverse) ; ensuite seulement, D peut retirer le `PUT` de la console.
  2. **STORY-1081** : relais BFF ouvert au collaborateur ; au rituel, vérifier le 409 de version muet (D12) côté
     `dossier-service`.
  3. **STORY-1082** : création du dossier de démonstration par le moteur (identité `MOTEUR`, espace d'essai) ; l'import
     C13 de balance le résout au lieu de le dériver ; la balance validée de la démo arrive à bilan.
  4. **Demandes de B** : (a) `comptabilite-service` dans le défaut d'`INGESTION_SOURCE_SYSTEMS` de balance (absent de
     `dev` `98078b0`, vérifié le 18/11) ; (b) la comptabilité dans la recette (audience de l'IdP, service au compose) ;
     (c) relecture de `kit-cible` 1.0.1 (D4 → D8 restent ouverts) ; (d) client admin Kafka gardé dans `/health` et
     `renouveler()` sans attendre la fermeture (balance, bilan, fiscal, dossier, kyc).
  5. **Demande de D** : la recette de la démo assurance dans `prospera-recette`, quand C aura le parcours
     `SIN-2026-9002`.

- **2026-11-18 (suite)** : **Node 24 installé** sur le poste principal (nvm, `24.22.3`, à côté de `25.2.1` qui reste
  active : `nvm use 24.22.3` pour basculer, ou `C:\Users\thier\CONFIG~1\herd\bin\nvm\v24.22.3\node.exe` pour une
  suite). **Point 6** : le texte de la loi 2011-018 et l'avis du fiscaliste ne viendront pas de sitôt ; on avance
  sans (D-901-5 et les lectures de 568 restent telles qu'appliquées). Réponses de l'utilisateur aux questions de B, C
  et D : « Demandes aux autres groupes » ; STORY-973, 974 (B), 1015 → 1017 (C) et 1060 (D) réservées au tracker.

- **2026-11-18 (services du cabinet)** : sur demande de l'utilisateur, **PRD court** `prds/prd-services-cabinet-2026-11-18/`
  (financement bancaire, archives du client, missions et facturation, paie ; FR-1 → FR-25 ; relu, corrigé) et **épics**
  `epics-services-cabinet-2026-11-18.md` : EPIC-266 → 269, **cinq lots de quatre** (F1, F2, G1, M1, P1) :
  STORY-1083 → 1092, écrans FE-140 → 145, console AP-50 → 53. **Consigne de l'utilisateur : les lots sont désormais de
  quatre stories.** Le lot 4 de A (1080, 1081, 1082 + l'habilitation de `comptabilite-service` demandée par B) en fait
  quatre. ⚠️ La paie entre dans Prospera (renverse FR-F28, D-SC-10). Gestes réservés : créer
  `prospera-cabinet-service` et `prospera-paie-service` avant M1 et P1.

### Lot 4 (proposé le 2026-11-18) — `PLAN-4-SESSIONS-LOT-4-2026-11-18.md`

- **Consigne de l'utilisateur (18/11)** : le backend de A (1080 → 1084, 1093) est fait par **B, sur l'autre poste** ;
  A, avec l'utilisateur, fait les **écrans** : FE-069 (en cours, tenue par l'utilisateur), puis **FE-034** et **AP-38**
  (console tenue par A pour ce lot). L'ordre de lot 4 écrit plus bas (« Lot 4 (ordre validé le 2026-11-18) ») est
  **remplacé** par ce plan : ses stories passent à B.
- **Passation à B (D-L4-1), à la fusion du plan** : balance, bilan, dossier, `admin-panel-service` (BFF),
  `prospera-recette`. Derniers commits sur `dev` : balance `98078b0`, bilan `1651d33`, dossier `768a4aa`, BFF `18a9893`,
  recette `f7944dc` (vérifiés le 18/11). **B lit d'abord « Pièges rencontrés » ci-dessous.**
- **2026-11-18 (après-midi) — consigne de l'utilisateur** : « on débute par FE-069, celui qui refait tout ce qui est
  cassé au niveau du cabinet » ; maquettes de FE-034 et d'AP-38 arrêtées (rien de commité, worktrees retirés). Docker
  pris en exclusivité le temps de régénérer les types, puis rendu à C ; le code du front s'est fait sans Docker ; le
  verrou a été repris à C (fin de sa vérification de 1015) pour le seul gate final, puis rendu.
- ~~1. **FE-069**~~ ✅ **DONE (2026-11-18)** — prospera-frontend-expert-comptable **#54** (dev `6796601`). Types
  régénérés depuis origin/dev du 18/11 ; A1 → A13 et B1 → B25 traités ; tsc 65 → 0 ; Vitest 148 fichiers ; e2e simulés
  verts (7 rouges sur dev corrigés, 1 instable) ; **gate sur la vraie pile vert** (`npm run e2e:gate`, étanchéité A/B sur
  les quatre services, CORS, collaborateur). Restes nommés dans la fiche : migration STORY-356 sur données anciennes,
  AC-8 clavier, relecture des réserves de FE-059 → 068.
- **Suite du lot** : ~~FE-034 maquette~~ ✅ **validée par l'utilisateur le 2026-11-19** (prospera-stories #703 ; prototype cabinet
  réaligné sur TOUT le livré en cinq passes, version 17 ; décisions de A : Ets Kossi au régime réel partout, écart du TFT
  905 000 gardé, paquet `syscohada-revise@2.3`). **Code de FE-034 non lancé** (consigne de l'utilisateur). Puis AP-38
  (maquette console à valider).
- **2026-11-19 — consigne de l'utilisateur** : code de FE-034 lancé (sous-session, sans Docker d'abord) ; pour la
  console, « tout tester comme FE-069 avant d'ajouter AP-38 » ⇒ **AP-54** (gate de la console) créée et lancée ; AP-38
  (maquette arrêtée avant toute écriture) reprendra après AP-54.
- ✅ **2026-11-19 (soir)** : **FE-034 DONE** (prospera-frontend-expert-comptable #55, `dev` `a257ebc`, gate vert 8,6 min) ;
  **AP-54 code fusionné** (frontend-admin-panel #30, `dev` `50d9101`, gate console 69/69). Un seul passage Docker pour les
  deux (pile `grp-a`, images depuis `git archive origin/dev` du 19/11), puis `down -v` et verrou rendu. Restent pour AP-54 :
  tri du bloc C et prototype console ; puis AP-38. Ticket : `TICKET-BACKEND-liasse-rouverte-version-null.md`.
- **2026-11-19 (nuit) — AP-54, AC-4 FAIT : le bloc C est trié** (sous-session, PR docs `docs-ap-54-tri-c`). 7 stories neuves, non slottées, à placer au prochain plan : **AP-55** (offre et installation, état publié ; remplace l'octroi par `PUT`, **bloquée jusqu'à STORY-1080**), **AP-56** (mise en service, sorties d'essai), **AP-57** (essai du prospect), **AP-58** (packs et manifestes, `ready-for-dev`), **AP-59** (métier de l'organisation), **AP-60** (rôle plateforme d'un membre), **AP-61** (annuaire : actions en lot et filtre propriétaire). Réancrées : AP-17 et AP-34 (rôles de tenant, `blocked` à tort, STORY-166/167 sont `done`), AP-21 (`kycStatus` désormais servi). C10 : sans écran de console, voulu (routes du moteur). ⛔ Le BFF `admin-panel` ne relaie pas `mises-en-service`, `sorties-essai`, `naissances`, `essais`, `etat-publie` ni `vertical` : relais à demander au groupe qui le tient (aucune story backend réservée). Reste pour AP-54 : AC-5, le prototype de la console.
- **2026-11-20 — AP-54 DONE, maquette AP-38 VALIDÉE.**
  - Prototype de la console aligné (frontend-admin-panel #31) et republié en force sur son Artifact, avec l'accord de
    l'utilisateur (version 8). La version en ligne était le prototype de `dev`, plus l'enveloppe de publication.
  - Maquette AP-38 (#32, Artifact version 9) validée. Portée : rejet global seul (fiche `frontend-stories/AP-38.md`).
  - Constat : le « renvoi pour correction » n'envoie aucun motif et ne prévient pas le cabinet. D'où **STORY-1103**
    (`kyc-service`, BFF, e-mail ; non slottée, porteur à désigner au rituel) et **AP-62** (écran, bloquée).
  - Suite de A : code d'AP-38, puis FE-146.
- **2026-11-20 — AP-38 DONE** (frontend-admin-panel #33). Gate sur la vraie pile vert ; le gate de la console doit lever `document-service` (OCR) pour `kyc-chain`. Verrou Docker rendu, pile `down -v`. Suite de A : FE-146.
- **2026-11-20 — Lot 5 planifié** (`coordination/PLAN-LOT-5-2026-11-20.md`, consigne de l'utilisateur : 4 stories, expert-comptable seul, backend et écrans) : FE-140, STORY-1086, FE-141, STORY-1094 (remplaçante FE-147). 1085/FE-142 au lot 6 avec AP-50.
- 🏁 **2026-11-20 — FE-146 DONE (#56), LOT 4 DE A CLOS.** Bilan du lot :
  - FE-069 (#54), FE-034 (#55), AP-54 (#30, #31, tri C #732), AP-38 (#33), FE-146 (#56) : toutes avec un gate réel vert.
  - Créées en route, non slottées : FE-146 → 151, STORY-1094 → 1100, AP-55 → 62, STORY-1103.
  - Tickets laissés à B : liasse rouverte relue avec `version` null ; projection des remboursements non plafonnés.
  - Le prototype cabinet a une NOUVELLE adresse (`claude.ai/artifact/9iBJj5jTd1552uNPpZDJiL`) ; la console reste `7rbu7npMzRV9QE45CZsjJZ`.
  - Suite : revue UX du prototype (interrupteur « Notes de conception » d'abord), puis lot 5 (FE-140).
- **2026-11-21 — Financement : maquette refaite et validée, stories écrites ; lot 5 revu.**
  - Maquette du dossier de prêt, parcours réel UEMOA en 7 étapes : validée (#741), téléversement réel et aperçus (#743).
  - Stories : STORY-1104 → 1111, FE-152 → 157 ; 1085, 1086, AP-50, FE-140, FE-142 amendées ; PRD FR-1b → 6b (#742). Reste 134 pts.
  - Réponses de l'utilisateur : fichiers PDF/JPG/PNG/Word/Excel (+ CSV) 20 Mo ; chiffres du projet saisis par le cabinet ;
    générer → figer → prêt ; valeurs de démonstration configurables par banque (AP-50) ; autres documents plus tard.
  - Consigne : « le financement après ; progresser sur le projet ». **Lot 5 revu** (`PLAN-LOT-5-2026-11-20.md`) : le plan
    comptable propre de bout en bout, STORY-1094 → 1096 + FE-148 (maquette d'abord), 29 pts ; remplaçante FE-147.
- **Ticket ouvert pour le groupe qui tient bilan-service** : `tickets/TICKET-BACKEND-projection-remboursements-non-plafonnes.md`.
- ⏰ **À REPRENDRE EN FIN DE CHANTIER (consigne de l'utilisateur, 2026-11-19)** : `revue-ux-prototype-cabinet-2026-11-19.md`.
  Le prototype est utilisable sur le fond, mais pas facile : trop d'écrit, notes de conception mêlées à l'écran, jargon
  technique, 13 onglets dans l'Atelier. Recommandations : interrupteur « Notes de conception », passe « langage métier »,
  tableau de bord « à faire », onglets regroupés, test avec de vrais experts-comptables. Aucune story créée à ce stade.
- **FE-146 créée (2026-11-18, demande de l'utilisateur)** : le message de l'Atelier pendant la propagation des axes (409 SYSTEME_COMPTABLE_INDETERMINE juste après la décision). Front seul, 3 pts, quatrième story du lot 4 de A, après AP-38.
- **Comptabilité propre et export des clients (2026-11-18, demande de l'utilisateur)** : STORY-1094 (plan propre du
  cabinet), 1095 (plan propre d'un client), 1096 (import du plan comptable de Sage 100) dans `comptabilite-service`
  (tenu par B) ; écrans FE-147 (exporter la liste des clients, CSV ou Excel) et FE-148 (plan propre à l'écran). Règle
  retenue : un compte propre est une subdivision d'une racine du référentiel, pour que la liasse reste juste.
  Toutes non slottées : à placer au prochain plan.
- **Des factures aux écritures (2026-11-18, demande de l'utilisateur)** : STORY-1097 (facture → écriture proposée en
  partie double, achats et ventes, système normal), 1098 (mémoire des choix du cabinet pour les écritures), 1099
  (mémoire des choix pour les cahiers) ; écrans FE-149 (factures en écritures) et FE-150 (suggestions reprises).
  Jamais d'écriture sans relecture ; la proposition dit toujours sa source. Non slottées.
- **Cloisonnement par cabinet et archives (2026-11-18, demande de l'utilisateur)** : STORY-1097 → 1099 et FE-150
  amendées. Toute mémoire appartient au cabinet ; le même client suivi par deux cabinets ne partage rien (test à deux
  cabinets obligatoire). STORY-1100 (document-service, ged) : la mémoire de classement des archives, et les factures
  comptabilisées versées au fonds du client ; écran FE-151. Non slottées.
- **Passation** : `prospera-frontend-expert-comptable` reste tenu par A pour le lot 4 (FE-034) ; dernier commit sur
  `dev` : `6796601`.

### Lot 3 (depuis le 2026-11-17) — l'état courant

- ✅ **LOT 3 DE A TERMINÉ (2026-11-17) — en attente du plan suivant.** 920 → 929 : dix stories, toutes DONE le jour même.
- ~~10. **STORY-929**~~ ✅ **DONE (2026-11-17)** — prospera-recette **#25** (dev `f7944dc`). **Recette croisée complète, jouée une fois sur pile neuve : 10 suites sur 10, 134 tests sur 134, 1 044 s** (`grp-a`, volumes neufs, `RECETTE_ESPACE=ESSAI`, images des onze services construites depuis `origin/dev` par `git archive`, fiscal en surcouche, `down -v` ensuite : plus rien de `grp-a`, verrou rendu) ; **3 essais avant** (deux assertions fausses de ma recette, puis deux `ECONNRESET` sur un poste à 691 Mo libres, remède : `docker desktop restart`). **D-929-1 (b)** : le cabinet **reste installé par le `PUT`** de la console : `POST /installations` exige que chaque vérification du manifeste réponde VERT, et ni balance ni bilan ne servent leurs six routes `…/verifications/…` ; ce sont de petites routes chez A mais une story de service, que la règle de légèreté interdit ici. Rien n'est bloqué chez B. La recette **éprouve** le moteur : `POST /installations` de `conseil` s'arrête `EN_ATTENTE`, première vérification `NON_EXECUTEE`, module fermé (ce test s'inverse quand les routes existent). Ticket `verifications-de-balance-et-de-bilan-non-servies`, **story nommée STORY-1080** (id proposé, max réservé 1079). **Parcours ajoutés à `cabinet-moteur`** : complétude du dossier (924) ; relais BFF `PATCH /dossiers/{id}` **contre le vrai `dossier-service`** (succès, puis `409 CONFLIT_CONCURRENT` relayé, `message` = le code, rien d'écrit) (923) ; C13 (928) dans l'espace d'essai : jeton du moteur d'`auth-service`, import de `cabinet-demo-togo` (`IMPORTE`, rejeu `DEJA_IMPORTE`, utilisateur 403, sans jeton 401, `bilan` 422 `OBJET_INCONNU`), effacement `EFFACE` puis `DEJA_EFFACE` sur balance et bilan ; l'habilitation de référentiel vient de l'installation (le `PUT` pose le référentiel), rien posé à la main. **D-929-2** : l'espace est un réglage de la pile, `RECETTE_ESPACE` (défaut `REEL`), posé sur **tous** les services qui lisent l'état publié (catalogue, notification, paiement, balance, bilan, dossier, fiscal), pas sur balance et bilan seuls : un service ne lit que le topic de son espace. **D-929-3** : images construites depuis des extractions `git archive origin/dev`, pas depuis les checkouts (ils sont sur d'autres branches et appartiennent à d'autres sessions). Fiche : `stories/STORY-929.md`.
- **Bilan du lot 3 de A (920 → 929)** — *Livré* : MinIO à la norme (920) ; 5e origine `comptabilite` du hub (921) ; code mort de la double lecture retiré (922) ; relais BFF `PATCH /dossiers/{id}` (923) ; complétude du dossier (924) ; référentiel effectif par dossier, déclaré (925) ; provenance de chaque ligne de balance, FE-075 débloquée (926) ; jeu `cabinet-demo-togo` (927) ; routes C13 d'import et d'effacement (928) ; clôture et recette complète 134/134 (929). *Ouvert* : (1) **STORY-1080**, les six routes de vérification de balance et de bilan (puis `PUT` hors de la recette) ; (2) le **dossier de démonstration** n'existe que dans balance (ticket `dossier-de-demonstration-sans-creation-par-le-moteur`) : valider la balance de démonstration et la voir dans bilan reste à faire ; (3) `refuseeEnLectureSeule` sans appelant (dette 922) ; (4) relais BFF de la complétude, à la demande de l'écran (924) ; (5) la console doit migrer vers les routes d'installation (lot de D) ; (6) `ajv` 8 au premier niveau du lock (928). *Décisions contestables à rappeler au PO* : **D-923-1** (relais BFF réservé à `TENANT_ADMIN`, un collaborateur simple a 403 tant que D12 n'a pas son 409 muet) et **D-923-2** (refus relayés par code seulement, liste fermée de 11, jamais le texte amont) ; **D-924-1** (`dirigeants` bloquant seulement si la forme juridique en exige un) ; **D-925-1** (`referentielComptable` déduite du paquet servi, `SN`/`SMT` ⇒ SYSCOHADA) ; **D-926-2** (balances déjà stockées : `NON_ENREGISTREE`, pas de migration) et **D-926-6** (route sous `/balance/`, pas `/balances/`) ; **D-927-3** (le jeu suit les formats des services, pas un format neuf) ; **D-928-3** (dossier de démonstration dérivé et projeté dans balance seul) ; **D-929-1** (le `PUT` reste) et **D-929-2** (espace de la pile en un réglage ; `ESSAI` pour toute la pile de la recette de démonstration, jamais par défaut).
- **→ B (2026-11-17) : rien à changer chez toi pour 929.** Le moteur fait ce qu'il doit : un plan refuse d'ouvrir un module dont les vérifications ne répondent pas, et la recette le prouve. Information : le catalogue de la recette n'a pas `INSTALLATION_SERVICES` (voulu : sinon le `PUT` n'est plus « différé » et échoue) ; il devra le recevoir au moment de STORY-1080. — information.
- **→ D (2026-11-17) : la console ne doit pas retirer le `PUT` des droits avant STORY-1080** (installation par le moteur impossible pour balance et bilan sans les vérifications). — information.
- **Pièges (929)** : (1) `INSTANCE_ESPACE=ESSAI` sur balance et bilan seuls casse l'état publié (topic de l'espace) : poser l'espace sur tout ce qui garde. (2) Onze `npm ci` en parallèle ont fait tomber le moteur Docker (500 sur toute l'API) : `COMPOSE_PARALLEL_LIMIT=2`, puis `docker desktop restart`. (3) `ECONNRESET` sur `localhost` à 691 Mo libres : les services sont `healthy`, le poste est saturé ; rendre la mémoire avant la recette de preuve. (4) Les étapes `VERIFIER` qui suivent la première en échec restent `A_FAIRE`. (5) Le `message` d'un refus relayé par le BFF est le code, pas un texte absent. (6) Un heredoc de plus de 150 lignes a échoué en bloc : outil d'écriture.
- **Pour la suite** : à l'arrivée de Dev A (04/12) ou au plan suivant, STORY-1080 en premier (elle débloque la mise en service par le moteur) ; la recette est prête (RECETTE_ESPACE, garde du profil, test D-929-1 à inverser).
- ~~9. **STORY-928**~~ ✅ **DONE (2026-11-17)** — balance #156 (dev `98078b0`), bilan #179 (dev `1651d33`). Les routes C13 d'import et d'effacement des deux services, aux corps exacts de `contrats/instance/` (`contrats-instance-v1`, copies à l'octet gardées par empreinte, validées par `ajv ^8.20.0`). **Garde** : identité de service `MOTEUR` seule (jeton d'`auth-service`, STORY-948, limité à l'organisation du chemin ; un jeton de service n'ouvre aucune autre route) ; **espace d'essai seulement** (`INSTANCE_ESPACE=ESSAI`, sinon 403 `ESPACE_REEL_REFUSE`) ; import limité à `JEU_DEMONSTRATION`, effacement au motif `FIN_ESSAI`. **balance** importe `profil-societe` puis `balance` (BROUILLON, par `submitInSession`, le chemin unique du hub) ; **bilan** n'a aucun objet (tout objet 422 `OBJET_INCONNU`). **Effacement complet** par un plan de 40 (balance) et 22 (bilan) collections, gardé par un test qui lit les schémas réels ; `audit_events` effacée, copies d'identité effacées si l'organisation est leur seule appartenance ; idempotent (`EFFACE` puis `DEJA_EFFACE`, même date). **Dossier de démonstration** : `dossierId` dérivé (sha256) et projeté dans balance seul faute de création appelable dans `dossier-service` (D-928-3, ticket `dossier-de-demonstration-sans-creation-par-le-moteur`). Tests : 19 e2e par service, mutations rouges, **preuve Docker `grp-a` de bout en bout verte (29 contrôles)**. **D-918-4 soldée pour l'import et l'effacement** (restent `verifications/…`, `sante`, `export`, `migrer`). **Suite : STORY-929.**
- **Pour STORY-929** (fiche 928, « Pour STORY-929 ») : (1) les `verifications/…` des manifestes de balance et de bilan ne sont pas servies : la recette `cabinet-moteur` ne peut pas passer à `POST /installations` sans elles, à vérifier au rituel ; (2) `INSTANCE_ESPACE=ESSAI` à poser sur balance et bilan dans la recette, sinon 403 ; (3) jeton du moteur par `POST /api/v1/interne/jetons-de-service` ; (4) l'import de `balance` exige l'habilitation de référentiel (`orgbalanceentitlements`).
- **Pièges (928)** : (1) **`ajv` 8 remplace la 6 au premier niveau du lock** (eslint et webpack gardent la leur imbriquée) : prévoir ce remous au prochain `npm install`. (2) Trois invariants existants lisent tout `src/` : `lecture-profil-par-dossier` (allowlist du profil, 5 → 7), `axes-lecture-unique` (une variable nommée `profil` lue en `.systemeComptable` rougit : la renommer), `dossier-scope.invariant` (le `@Controller` doit porter un chemin LITTÉRAL, pas un gabarit ; compte de contrôleurs de bilan 27 → 28). (3) `Schema.get('collection')` ne rend rien pour un schéma sans `collection` explicite : le nom par défaut est `mongoose.pluralize()(NomDeLaClasse)` (`orgkycstatuses`, `orgbalanceentitlements`). (4) Un `@Prop({ type: Types.ObjectId })` peut ranger une chaîne : le filtre d'effacement cherche l'identifiant sous les DEUX formes. (5) Preuve Docker : un `mongosh --eval` passé par `docker exec` sous Windows perd ses guillemets : `execFileSync('docker', [..., 'sh', '-c', 'mongosh --quiet <base> --eval "$(cat)"'], { input })` ; un témoin laissé par une preuve précédente (index unique de `balances`) fait échouer la suivante : le nettoyer au début. (6) Le compose racine + la surcouche de recette ne posent pas `INSTANCE_ESPACE` : surcouche temporaire hors dépôt pour la preuve. (7) Un `jest` complet lancé avec un `( … ) &` dans la même commande ne laisse aucune sortie : le lancer seul, en arrière-plan de l'outil.
- ~~8. **STORY-927**~~ ✅ **DONE (2026-11-17)** — plateforme #25 (dev `e958bd6`), **données seules** : `jeux-demonstration/cabinet-demo-togo/` (`cabinet-demo-togo@1.0.0`, verticale `CABINET`, graine `20270115`). Une part, le module `balance` : `profil-societe` (1 enregistrement, client fictif « DÉMO NÉGOCE TOGO SARL », NIF/RCCM/CNSS préfixés `DEMO`) puis `balance` (2 enregistrements : exercices 2024 et 2025, 36 lignes chacun, quatre colonnes, équilibrées, sceau v2 de balance-service, ouverture 2025 = clôture 2024 après affectation). `generateur/generer.mjs` (sans dépendance) : même graine, mêmes octets. `npm run jeu:verifier` conforme (3 enregistrements), aussi depuis un `git archive` sans conversion ; jeu témoin de B toujours conforme ; aucun script, contrat, README ni `package.json` de B touché. **`bilan` hors jeu** (D-927-1) : il ne stocke rien à importer, ses états se calculent de la balance validée ; fiscal, consolidation, conseil, ged… sans route C13 en février (`SANS_ROUTE`). Docker non requis. **Suite : STORY-928.**
- **Pour STORY-928** (fiche 927, « Pour STORY-928 ») : importer `profil-societe` avant `balance` ; **`dossierRef` → `dossierId`** à résoudre par l'import (le jeu ne porte aucun identifiant de dossier ; si `dossier-service` n'a pas de création appelable par le moteur, ticket) ; la balance importée est un `balance.submitted` (checksum inchangé), à l'état `BROUILLON` : la démonstration la valide pour que le bilan la reçoive ; la route d'import de `bilan` n'a aucun objet ; l'effacement efface tout, `DEJA_EFFACE` au rejeu.
- **Pièges (927)** : (1) **un nombre de compte n'est pas une classe** : `compte >= 600` prenait `2844` (amortissements) pour une charge, le report à nouveau de 2025 perdait les amortissements et la banque d'ouverture devenait négative ; la classe est le premier chiffre. (2) **Un worktree n'a pas de `node_modules`** : une jonction vers le checkout principal suffit pour `jeu:verifier` (Ajv) mais casse les espaces de travail `@prospera/*` (`npm test` racine rougit en `Cannot find package '@prospera/garde-etat-publie'`) : artefact de la jonction, hors sujet (le dossier n'est pas ramassé par les scripts racines) ; la jonction n'est pas versionnée. (3) Le générateur de barrels de l'éditeur a réécrit `bibliotheques/kit-cible/src/index.ts` et `paquets/point-de-decision/src/index.ts` dans le worktree : `git checkout --` avant le commit, jamais `git add -A`. (4) Il n'existe aucun schéma d'objet pour balance ni bilan (`contrats/objets/` vide, `objetsDeReprise: []`) : le format du jeu est celui des services, écrit dans la fiche (D-927-3). (5) Les sorties de `node` relatives à `/tmp` de Git Bash partent dans `C:	mp` : passer des chemins absolus Windows (`C:/…`) aux scripts Node.
- ~~7. **STORY-926**~~ ✅ **DONE (2026-11-17)** — balance #155 (dev `6df0ce6`). Chaque ligne de balance servie porte **`provenance`** (`CAHIERS` | `FICHIER` | `DIRECTE` | `DERIVEE` | `NON_ENREGISTREE`), dérivée à la lecture de la balance (hors sceau, aucun checksum ne bouge) ; marqueur interne `Balance.adaptateur` posé par le chemin cahiers (le seul qui écrivait `source: ocr` sans rien d'autre) ; route **`GET /dossiers/{id}/balance/{balanceId}/lignes/{compte}/provenance`** : transactions des cahiers du compte (même ventilation rejouée), `pieceId`/`lotId`, totaux, **écart signé** avec la ligne, `409 PROVENANCE_NON_OUVRABLE` / `404`. Balances anciennes : `NON_ENREGISTREE` (valeur nommée, pas de migration : D-926-2). Relu d'abord : STORY-391/392 livrées depuis août ; le ticket ne manquait que la nature de la provenance et la route. e2e agregation 41/41, openapi 223/223, 22 unitaires neufs, mutations rouges x3 sur l'assertion. **Docker non requis** (verrou non pris). Contrat annoncé avant la fusion (#607). Ticket `ligne-de-balance-sans-provenance` **fermé**. **Suite : STORY-927.**
- **→ D (2026-11-17) : FE-075 débloquée par STORY-926 (balance #155, dev `6df0ce6`).** Le contrat existe : `provenance` sur chaque ligne de `GET …/balances/{id}` (enum `ProvenanceLigne`, facultatif ; `NON_ENREGISTREE` ≠ « aucune pièce » : l'écran nomme la raison, il n'ouvre pas de tiroir vide) et `GET /dossiers/{dossierId}/balance/{id}/lignes/{compte}/provenance` pour la balance `CAHIERS` (lignes avec `pieceId`/`lotId` ; ouvrir l'image par `GET /dossiers/{id}/pieces?pieceId=…`, STORY-392 ; `ecart` signé à afficher face au solde, jamais absorbé). Types : `npm run gen:api` depuis balance-service (:3007). ⚠️ Le BFF ne relaie pas ces routes à ce jour (relais à nommer par A si l'écran en a besoin). Je n'ai pas modifié la fiche FE-075 ni le tracker frontend (propriété de D) : la mention `blocked` et la dépendance au ticket sont à lever par D au réancrage (le DoD de la fiche demande de réancrer sur l'OpenAPI vivant). — information.
- **Pièges (926)** : (1) relire le code AVANT la fiche, encore : l'amont (391/392) était livré, et la vraie lacune était que le chemin cahiers n'enregistre pas sa nature (`source: ocr` ambigu), donc impossible à reconstituer pour l'ancien. (2) Le préfixe d'un contrôleur ne se surcharge pas : une route sous `/balances/` demandait un contrôleur neuf déclaré au module (donc Docker) ; placée sous `/balance/` dans `AgregationController` (D-926-6). (3) Les fichiers sont mélangés LF/CRLF (`git diff --stat` identique avec et sans `--ignore-cr-at-eol`) : scripts de remplacement qui détectent et restituent la fin de ligne ; le lint `--fix` avec `endOfLine: auto` reformate sans changer les fins de ligne. (4) `/tmp` de Git Bash n'est pas celui du Python de Windows : passer les chemins en argument. (5) Les `*.module.spec.ts` échouent en `Cannot find module 'bindings'` sous Node v25 (préexistant, prouvé en mettant la story de côté). (6) Un long heredoc avec apostrophes échoue en bloc : écrire le script avec l'outil d'écriture.
- ~~6. **STORY-925**~~ ✅ **DONE (2026-11-17)** — balance #154 (dev `055b423`). `GET /api/v1/dossiers/{dossierId}/referentiels/actifs` rend désormais **`dossierId`** et **`referentielComptable`** (`SYSCOHADA` | `SFD-BCEAO` | `CIMA`, déduite du paquet servi ; `SN`/`SMT` ⇒ SYSCOHADA) : ajouts seuls. La route était **déjà par dossier depuis STORY-422** (versions, empreinte, tampon, paquet fiscal) et 906 y avait mis `tag` : le ticket (19/08) était périmé sur l'essentiel ; le reste était la portée déclarée. e2e : deux dossiers d'un même cabinet (SN / SFD-BCEAO) ⇒ paquets et familles différents, archivé lisible, autre cabinet et inconnu 404, sans cadre ⇒ 409 nommé, formes d'origine intactes. Mutations rouges ×2 sur l'assertion. e2e referentiel + openapi-contract 275/275, unitaires referentiel 470/470, tsc et lint propres. **Docker non requis** (verrou non pris). Contrat annoncé avant la fusion (#602). Ticket `referentiel-effectif-non-resolu-par-dossier` **fermé**. **Suite : STORY-926.**
- **→ D (2026-11-17) : FE-061 peut afficher les versions du référentiel du dossier** : `GET /api/v1/dossiers/{id}/referentiels/actifs` est servie par balance-service (:3007) ; le BFF ne la relaie pas à ce jour (à vérifier côté écran, relais à nommer par A si besoin). Champs : `referentiel {code, version}`, `checksum`, `stamp`, `libelle`, `planCount`, `fiscal`, `tag`, et neufs `dossierId` (à comparer au dossier ouvert) et `referentielComptable`. Types : `npm run gen:api`. ⚠️ `referentielComptable` de cette route (paquet réellement servi) peut différer de celui de `GET /dossiers/{id}` (dérivé du seul `typeEntite`) quand le dossier porte une décision d'axes explicite : l'écran affiche celui de la route des versions, c'est ce qui valide les comptes. — information.
- **Pièges (925)** : (1) relire le code AVANT la fiche : un ticket d'août décrivait une route déjà déplacée par 422 ; la story s'est réduite à deux champs. (2) Un test unitaire qui compare le corps entier (`toEqual`) rougit sur tout ajout : réaligner l'attendu en dur, jamais en relisant la constante. (3) Les fichiers de test sont en LF et les sources en CRLF selon les cas : écrire les scripts de remplacement en lisant `
` dans le fichier ; `git diff --stat` avec et sans `--ignore-cr-at-eol` identiques. (4) Une mutation qui casse la compilation donne « 0 test » : viser une valeur, pas un identifiant.
- ~~5. **STORY-924**~~ ✅ **DONE (2026-11-17)** — dossier-service #55 (dev `768a4aa`). `GET /api/v1/dossiers/{id}/completude` (tout membre dans la portée ; 404 hors portée ; archivé lisible ; lecture pure). Bloquants/optionnels de STORY-079 (`nif` devient `nifSociete`), `dirigeants` bloquant seulement si la forme l'exige (D-924-1). Unitaires 49/49, e2e 157/157, deux mutations rouges sur l'assertion, lint propre. Docker non requis (une route de plus, rien d'autre). Ticket « trois surfaces » **fermé**. Contrat annoncé avant la fusion (PR docs #598). **Suite : STORY-925.**
- **→ D (2026-11-17) : la complétude du dossier est servie par `dossier-service`, mais le BFF ne la relaie pas encore.** L'onglet de la fiche dossier ne peut pas l'appeler depuis la console avant une story de relais BFF en lecture (modèle : STORY-923). Champs rendus : identifiants machine (`nifSociete`, `rccm`, `dirigeants`…), c'est l'écran qui les libelle. — information ; relais BFF à nommer par A si l'écran le demande.
- **Pièges (924)** : (1) un `jest` lancé en tâche de fond dans la même commande que `tsc` peut rendre une sortie vide : relancer séparément. (2) Le test e2e ne peut pas éprouver « SARL sans dirigeant » : la création le refuse déjà (`DIRIGEANT_REQUIS`) ; c'est le unitaire qui porte la mutation. (3) Un heredoc de bash contenant plusieurs blocs `EOF` et des apostrophes a échoué en bloc sans rien écrire : passer par l'outil d'écriture.
- ~~4. **STORY-923**~~ ✅ **DONE (2026-11-17)** — admin-panel #36 (dev `18a9893`). `PATCH /api/v1/dossiers/{id}` relayé par le BFF (`TENANT_ADMIN`, `DossierServiceClient`, `DOSSIER_SERVICE_URL` facultative) ; version dans le corps (pas d'`If-Match`) ; refus relayés par code HTTP + code (liste fermée de 11), **sans texte** ; OpenAPI du BFF à jour. Unitaires 43/43 (533), e2e 13/13 (232), 2 mutations rouges sur l'assertion. `docker compose up` admin-panel (grp-a, `--no-deps`) healthy, route mappée ; pile retirée, verrou rendu. **Suite : STORY-924.**
- **→ D (2026-11-17) : la route est disponible pour l'écran de la fiche dossier** (onglet Identité) : `PATCH /api/v1/dossiers/{id}` sur le BFF (:3010), corps `ModifierIdentiteDossierDto` (`version` lue au `GET`, `null` retire un champ facultatif). Sur `409` lire `code` (`CONFLIT_CONCURRENT` = recharger et rejouer ; `DOSSIER_ARCHIVE`, `DOSSIER_NIF_DEJA_UTILISE`…) : **le BFF ne fournit aucun texte**, l'écran écrit le sien. Types : `npm run gen:api` depuis l'OpenAPI du BFF. Réservé `TENANT_ADMIN` (un collaborateur simple a 403 : D12 demande d'abord un 409 muet côté dossier-service). — information.
- **Pièges (923)** : (1) le BFF n'avait AUCUN relais de `dossier-service` : le « motif des routes de dossier déjà relayées » du brief n'existait pas ; le motif suivi est celui des proxys d'écriture (`UpstreamClient.patch`, `rethrowUpstreamError`). (2) Règle du BFF (STORY-378) : jamais de corps amont relayé : on garde statut + code d'une liste fermée, le champ `message` porte le code (le filtre en exige un). Un 400 de `class-validator` sans code rend un 400 générique. (3) `forbidNonWhitelisted` global : les champs d'identité sont déclarés `@Allow()` sans type (aucune conversion implicite). (4) Les fichiers du dépôt sont en CRLF : les scripts de remplacement doivent le respecter ; les heredocs > ~180 lignes n'écrivent rien (outil d'écriture).
- ~~3. **STORY-922**~~ ✅ **DONE (2026-11-17)** — balance #153 (dev `e67034a`), bilan #178 (dev `557d402`), fiscal #53 (dev `4ee8ed7`). `decisionAncienne`, `memeDecision`, `libelle` et `DroitLu` retirés de `double-lecture.ts` (aucun appelant : code, tests, autres dépôts) ; `decisionPubliee` et `EtatPublieLu` gardés ; trois copies identiques (comparées par `diff`). Aucun champ de contrat touché (les `libelle` du paquet fiscal et des balances sont d'autres symboles). tsc, lint, read-models : balance 26/26 suites (336 tests), fiscal 14/14 (179, `-w 2`), bilan 32/34 : les 2 échecs (`read-models.module.graphe.spec.ts` : `Cannot find module 'bindings'` ; `dossier-scope.invariant.spec.ts`) sont **préexistants**, identiques sur `origin/dev` (stash de la seule modification, mêmes deux fichiers). Docker non requis. **Suite : STORY-923.**
- **Piège (922)** : le Node du poste est v25 ; `bindings` (client Kafka natif de Confluent) casse les suites qui chargent le module de lecture de bilan (ne touche pas les dépendances ; elles se jouent sous Node 24 dans l'étage `verification`). `dossier-scope.invariant.spec.ts` (bilan) met 270 s en parallèle complet et échoue aussi sur `dev`. Dette nouvelle : `refuseeEnLectureSeule` (`lecture-seule.ts`) n'a plus d'appelant hors de son spec, dans les trois dépôts ; à retirer avec son spec au prochain passage sur ces gardes.
- ~~2. **STORY-921**~~ ✅ **DONE (2026-11-17)** — balance #152 (dev `9dfd60e`). Origine `comptabilite` dans `ORIGINES_BALANCE`, publiable par ingestion directe ; mutations rouges sur l'assertion ; e2e OpenAPI 221/221 ; Docker non requis. **Suite : STORY-922.**
- **→ B (2026-11-17) : l'origine `comptabilite` est disponible pour B-967** (dev `9dfd60e`, balance-service). Forme attendue de la balance sur `balance.submitted` v1 : `balance.source = "direct"`, `balance.origine = "comptabilite"`, `dossierId` requis, `exercice`, `version` ≥ 1 (lignée propre à l'origine), `lignes` aux QUATRE colonnes de montant en unités mineures entières (SANS `aNouveau*`), `checksum` = SHA-256 de `{ exercice, source, referentiel, version, lignes triées par compte }` (voir `INTEGRATION.md` §1 ter), `referentiel` facultatif : omis, le hub le résout depuis le dossier, mais le sceau porte quand même ce tag. `sourceSystem` à faire ajouter à l'allowlist `INGESTION_SOURCE_SYSTEMS`. Balance GÉNÉRALE (pas une contribution partielle) : le hub chaîne le socle d'à-nouveaux de l'exercice, donc n'envoyer que les mouvements de l'exercice. Retours : `balance.created` ou `balance.rejected` (codes stables). — ouverte jusqu'à B-967.
- **Piège (921)** : le plan parlait de « 4 origines, la 5e `comptabilite` » ; le code a 3 sources (`sage`, `direct`, `ocr`) et 5 origines (`A_NOUVEAUX`…`INVENTAIRE`). Lecture retenue : `comptabilite` est une ORIGINE (6e symbole de `ORIGINES_BALANCE`, la 2e publiable), sur `source: direct` (D-921-1) ; contestable par B si elle attendait une source.
- ~~1. **STORY-920**~~ ✅ **DONE (2026-11-17)** — recette #24 (dev `68ef348`) ; compose racine du poste principal modifié en
  place (non versionné). Image `cgr.dev/chainguard/minio:latest`, `user: '0'` ; garde du profil réalignée (18/18,
  mutation rouge) ; pile neuve `grp-a` : recette `zone-franche` 5/5, `mc ls` voit les artefacts dans MinIO. Pile
  descendue avec ses volumes, verrou rendu. **Suite : STORY-921.**
- **Piège (920)** : l'image de Chainguard est distroless (ni `curl` ni `mc`) : pas de healthcheck `CMD` possible, MinIO
  reste en `depends_on: service_started` comme avant. Le client est `cgr.dev/chainguard/minio-client:latest-dev`
  (`--entrypoint sh`, sur le réseau de la pile). Un `docker compose down` sans le fichier fiscal laisse
  `fiscal-service` et `mongo-fiscal` : les passer tous les `-f` du `up`, ou `docker rm -f -v`.
- **Piège (920)** : le générateur de barrels de l'éditeur recrée des `index.ts` entre deux commandes : purger
  (`git ls-files --others`) dans la MÊME commande que le build.

### Lot 2 (depuis le 2026-11-16) — l'état courant

- **Consigne de l'utilisateur (2026-11-16)** : « prends le groupe A pour le terminer, celui du lot 2 » : STORY-905 →
  919 dans l'ordre du §2, sans s'arrêter ; remplaçante du §2 si une story attend B (917, 918 attendent B-945 ; 919
  attend B-949). C tourne sur le même poste : verrou `MoneyVibes_Apps\.verrou-docker`, piles `grp-a-…`.
- ~~1. **STORY-905**~~ ✅ **DONE (2026-11-16)** — balance #145 (dev `4a2abec`), bilan #173 (dev `663063d`). La garde
  d'accès lit `@LectureSeule()` ; `ROUTES_SANS_ECRITURE` déclarée (4 routes balance, 8 bilan) et balayée sur tous les
  contrôleurs ; 4 mutations rouges ; pile `grp-a-905` : dry-run en 200 avec un droit échu (témoin dev : 403).
- ~~2. **STORY-906**~~ ✅ **DONE (2026-11-16)** — balance #146 (dev `921b333`). `dossierId` publié ; `tag` servi par
  `…/referentiels/actifs` ; `409 REFERENTIEL_CONTRADICTOIRE` (`details`) ; import Sage au tag du dossier. Pile
  `grp-a-906` : SFD ⇒ `SN` refusé, `SFD-BCEAO` 201 ; témoin dev : `SN` accepté.
- ~~3. **STORY-907**~~ ✅ **DONE (2026-11-16)** — balance #147 (dev `7a885bb`), dossier #48 (dev `249b2ed`), fiscal #47
  (dev `8487497`). Paquet `togo@2026` régénéré (sha256 **`e8e94c84…`**, était `17d66e23…`) : `TPU`, `TPU_ACOMPTE`, `RSH`
  au catalogue ; conformité fiscal 65/65 (rs-fiscal) ; recette `zone-franche` 5/5 sur les branches. Le test TPU
  « CA 18 M » réaligné. ⚠️ **La procédure de publication du paquet (plus bas) cite encore `17d66e23…`** : l'empreinte
  à publier est désormais `e8e94c84…` (mise à jour ici).
- ~~4. **STORY-908**~~ ✅ **DONE (2026-11-16)** — balance #148 (dev `985e8d1`), bilan #174 (dev `982c2db`). Node 24,
  client de Confluent ; deux défauts du patron de 950 trouvés et corrigés (relance sur consommateur neuf ; `/health`
  borné à 5 s) — **demande à B et C** ci-dessous. Recettes `zone-franche` + `atelier-balance` **56/56 depuis `dev`**
  (valent aussi pour 907).
- ~~5. **STORY-909**~~ ✅ **DONE (2026-11-16)** — fiscal #48 (dev `a552d77`). Node 24, client de Confluent, les deux
  correctifs de 908 ; conformité 65/65 sous Node 24 ; pile : topic neuf vu en 6,6 s, `/health` 503 en 6,8 s sans Kafka,
  200 en 16 s au retour. Recette depuis `dev` jouée au gate de 910 (qui recette la même pile).
- ✅ **Relecture de `kit-cible` 1.0.0 (demande de B)** : `coordination/relecture-kit-cible-1.0.0-groupe-A.md`. Verdict :
  **1.0.1 nécessaire** (D1 bloquant : une clé en double dans un lot perd une ligne en silence ; D2 messages hors
  contrat ; D3 montants requis non appliqués ; trous de la suite : cloisonnement, atomicité, `controles`).
- ~~6. **STORY-910**~~ ✅ **DONE (2026-11-16)** — dossier #49 (dev `2e7e0dc`), kyc #28 (dev `d4932c6`). Node 24 : 113/113 et
  50/50 suites ; pile : topic neuf vu en 3,2 s par dossier, `/health` 503 en 3,1 s sans Kafka, 200 en 8 s au retour.
- ~~7. **STORY-911**~~ ✅ **DONE (2026-11-16)** — BFF #34 (dev `84120a5`), recette #21 (dev `979ec45`). BFF sous Node 24
  (41/41), coupe-circuit de 903 rejoué (20/20 en 200) ; piles de recette sur **MongoDB 8.0** ; garde du profil de
  recette réalignée (rouge sur `dev` depuis 933/938). **Recettes `pile` + `zone-franche` + `atelier-balance` : 63/63
  depuis `dev` sur MongoDB 8.0.38** — valent pour 909, 910 et 912.
- ~~8. **STORY-912**~~ ✅ **DONE (2026-11-16)** — balance #149 (dev `390775c`), bilan #175 (dev `d2e900b`). Garde partagée en
  double lecture ; pile : `LECTURE_SEULE` publié ferme l'écriture en 0,1-4,6 s, un rejeu ancien ne rouvre rien.
- ~~9. **STORY-913**~~ ✅ **DONE (2026-11-16)** — fiscal #49 (dev `6d424cc`), dossier #50 (dev `45f8ecd`). Garde
  partagée en double lecture dans fiscal et dossier.
- ~~10. **STORY-914**~~ ✅ **DONE (2026-11-16)** — balance #150, bilan #176, fiscal #50, dossier #51. Préavis de 30 j,
  horloge injectée, liste blanche d'export et d'états (FR-43) tenue par un invariant.
- ~~11. **STORY-915**~~ ✅ **DONE (2026-11-16)** — dossier #52. `axesDetermines` par ligne du portefeuille ; ticket fermé.
- ~~12. **STORY-916**~~ ✅ **DONE (2026-11-16)** — dossier #53. `PATCH /dossiers/{id}` journalisé ;
  `?type=MANDAT_ATTESTE` ; ticket « trois surfaces » : 1 et 3 fermées, **2 (complétude) ouverte**.
- ~~13. **STORY-917**~~ ✅ **DONE (2026-11-16)** — recette #22, BFF #35. Recettes sur le point de décision ; la console
  relaie les routes d'installation du moteur. Recettes depuis `dev` 87/87.
- ~~14. **STORY-918**~~ ✅ **DONE (2026-11-16)** — balance #151 (dev `e282c22`), bilan #177 (dev `68c6de8`), fiscal #52 (dev `a587b88`),
  dossier #54 (dev `d6dfac5`), recette #23 (dev `58ebabd`). Les gardes décident par l'état publié seul, **inconnu ⇒
  refus** ; mutation (ancienne garde rebranchée) rouge ×4 ; recettes sur pile neuve **91/91**, dont la nouvelle
  `cabinet-moteur` (inconnu refusé, installé par le moteur ouvert, `SUSPENDU` garde l'export). Deux défauts de recette
  corrigés au passage (`abonnement` dépendait de l'ordre ; `cabinet-moteur` sans axes).
- ~~15. **STORY-919**~~ ✅ **DONE (2026-11-16)** — fiscal #51. `/moi/droits` en double lecture dans la garde fiscale ;
  la décision reste celle du jeton.
- **Lot 2 de A terminé.** À l'ordre de la mise en service : `migrate:reamorcage-moteur` du catalogue (945) **avant** les
  images de 918 (D-918-3), sinon un cabinet installé avant le moteur est refusé.
- **Pièges (918)** : (1) une recette ne doit rien attendre d'une autre : sur une pile **neuve** (`down -v`), `abonnement`
  rendait 422 parce que `sfd-bceao@2.0` n'était déclaré que par `referentiel-par-dossier` ; une pile réutilisée cachait
  le défaut (917 « verte seule »). Rejouer les recettes sur une pile neuve avant de fusionner. (2) `zone-franche` lève
  fiscal-service en cours de passage : sur ce poste saturé, des appels voisins prennent `ECONNRESET` ; seule, sur la
  même pile, elle passe. (3) Un passage jest complet dans une image, sur un poste chargé, laisse des échecs de minutage :
  relancer **par chemin de fichier**, jamais par `-t` (qui charge toutes les suites).
- **Pièges (910-912)** : (1) l'éditeur régénère des `index.ts` dans **toutes** les copies, y compris celles de B, et
  casse les builds Docker depuis la copie de travail ⇒ construire les images depuis `git archive origin/dev`, et pour
  une recette, une surcouche qui remplace chaque `build` par ces images (`build: !reset null` + `image:`) ; ne jamais
  `git add -A` (un commit a embarqué 31 `index.ts`, retirés avant de pousser) ; (2) le DNS de Docker vers
  `auth.docker.io` tombe par moments : la directive `# syntax` échoue ⇒ `DOCKER_BUILDKIT=0` ; (3) un `sed` sur
  `production$` a changé `ENV NODE_ENV=production` en `production.` (BFF en boucle de redémarrage, corrigé).
- **Piège (913-916)** : `git archive` applique `core.autocrlf` du poste : l'archive d'une branche porte des CRLF
  et les empreintes des artefacts embarqués tombent (paquet fiscal `15de8f3e…` au lieu de `e8e94c84…`, 1 419 échecs
  sur bilan). **Toujours `git -c core.autocrlf=false archive`.** Contrôler par `sha256sum`, pas par `grep -c $'
'`
  (un JSON d'une ligne n'en montre aucun).
- **Piège (913-916)** : le DNS de la VM Docker est retombé (`registry.npmjs.org` introuvable) : un `npm ci` non
  caché échoue au build ; attendre, ou réutiliser une couche en cache.
- **Piège (909)** : le build de fiscal vérifie l'empreinte de ses artefacts (`paquets-depot/assets`,
  `completude-depot/assets`) ; une copie de travail Windows les a en CRLF ⇒ `PAQUET_DEPOT_INTEGRITE` au `nest build`.
  Réextraire en LF (`rm` puis `git -c core.autocrlf=false checkout --`) avant une image construite depuis la copie.
- **Piège (906)** : le `docker-compose.override.yml` racine monte le dépôt et lance `start:dev` ; une preuve sur
  image se lève avec `docker compose -f docker-compose.yml`. Le générateur de « barrels » de l'éditeur recrée des
  `index.ts` pendant la session : les purger avant chaque build.
- **Docker** : aucune pile de A ne tourne (piles de 918 descendues avec leurs volumes, verrou rendu). Deux conteneurs arrêtés d'une
  session précédente restent : `grp-a-kafka-1`, `grp-a-karapace-1`.

### Lot 1 (14 → 15/11), archivé

- **2026-11-14 (soir)** : journal ouvert. Prochaine étape : la relecture de STORY-299, 300, 365 et 563 (§3.1).
- **2026-11-14 (soir)** : STORY-569 livrée (fiscal #39, notification #86) ; elle sort du lot, remplacée par STORY-345.
  Le lot se termine par la relecture de tout ce qu'ont fait les quatre groupes (§3.4).
- Déjà fusionné le 14/11 par les deux sessions de la journée : STORY-178, 177, 175, 174, 365, 176, 100, 563, 567, 568
  (et 293 clôturée) ; STORY-299, 298, 300, 362, 305 → 312.
- **2026-11-15** : **STORY-901 DONE** (balance #143, dossier #47, fiscal #40, recette #16 ; docs #479, #482, #483).
- **2026-11-15** : **relecture §3.1 faite** (299, 300, 365, 563) →
  `coordination/relecture-groupe-A-2026-11-14.md`. Aucun bloquant dans le code livré. La migration de 563 est
  **jouée** sur la pile de recette et **inscrite** au README de fiscal-service (« Mise en service », **fiscal #41**,
  fusionnée).
- **Machine** : poste principal (Windows). **Docker** : aucune pile ne tourne. `recette100` est arrêtée (conteneurs conservés), `grp-a` descendue avec ses
  volumes.
- **Consigne de l'utilisateur (2026-11-15)** : A termine son lot, **puis fait le lot de B** (§4, B n'a pas démarré),
  puis finit par la story du seed du catalogue (`fiscal-tg-*` octroyables pour `declarations`, voir « Questions »).
  Les stories s'enchaînent **sans s'arrêter** (la consigne d'un `/clear` après chaque story est annulée). **Ce
  journal reste la mémoire du lot** si le contexte d'une session est résumé.
- **Lot de A, ordre à jour** :
  1. ~~relecture §3.1~~ ;
  2. ~~restes §3.2~~ : ticket pour D écrit, procédure écrite (voir « Procédures »), question 300 retenue par
     défaut ; STORY-903 nommée (fiche juste avant de la coder) ; la partie bloquée de 901 (texte de la loi 2011-018 :
     un scan sans texte) est consignée dans sa fiche (D-901-5) ;
  3. ~~STORY-901~~ ;
  4. ~~STORY-345~~ : **fiscal #42** (base de rémunération versionnée, D-345-1 → 5) ;
  5. ~~STORY-902~~ : **auth #37**, puis **fiscal #43** (rôles du cabinet, rôle par défaut du vertical, fin de la
     compatibilité) ;
  6. ~~STORY-903~~ : **admin-panel #33** (coupe-circuit du catalogue, fan-out borné) ;
  7. ~~STORY-313~~ : **fiscal #44** (aiguillage, état daté d'un tiers) ;
  8. ~~STORY-314~~ : **fiscal #45** (montant à saisir, contre-métrique) ;
  9. ~~STORY-904~~ : **fiscal #46** (garde du jeu de répliques, sérialisation fermée, conformité) ;
  10. ~~relecture finale §3.4~~ : `coordination/relecture-finale-groupe-A.md`.
- 🏁 **LOT DE A TERMINÉ (2026-11-15).** Docker éteint ; passations écrites (notification `8916ee4`, auth `456035f`) ;
  relecture finale livrée. **Suite (consigne de l'utilisateur) : le lot de B** (§4, STORY-930 → 939), tenu par cette
  session, qui écrit désormais aussi dans `journal-groupe-B.md`. **Puis** la story du seed du catalogue. La relecture
  finale sera **rejouée** à la fin du lot de B.
- **STORY-904 réservée par A** (fiche à écrire juste avant de la coder) : *le fiscal tient sur un vrai MongoDB*.
  Elle couvre :
  - le refus de démarrer sans jeu de répliques ;
  - la sérialisation canonique fermée (`Date`, `ObjectId` et `Buffer` refusés) ;
  - une course sur un même périmètre d'audit ;
  - l'atomicité de l'audit et de l'écriture ;
  - le rejeu de la dérivation sur une obligation d'avant 563.

  Le tout est prouvé par `test:conformite`.
- **STORY-902 élargie** par la relecture :
  - côté fiscal : fin du mode de compatibilité (mode strict), fait d'audit marqué `via` (jeton ou rôle), test
    d'invariant « toute route d'écriture est décorée » ;
  - côté auth-service : la borne du jeton contrôlée **à l'attribution** d'un rôle ou d'une surcharge
    (`@ArrayMaxSize(50)` ramené à 44), un 4xx nommé au lieu du 500 `JETON_HORS_BORNE`, et des tests de connexion et
    de rafraîchissement hors borne.

## Dépôts tenus

`prospera-balance-service`, `prospera-bilan-service`, `prospera-dossier-service`,
`prospera-kyc-service`, `prospera-admin-panel-service`, `prospera-recette`. Plus ni `prospera-notification-service`
ni `prospera-auth-service` : tous deux sont cédés à B (voir Passations).

## Passations

- **2026-11-24 : `prospera-fiscal-service` rendu à C**, dernier commit sur `dev` : **`0596fc4`** (STORY-328 fusionnée, #57). A n'y touche plus ; détail dans « Lot 6 » ci-dessous (ligne « Passation A → C »).
- **2026-11-14 : `prospera-notification-service` cédé à B**, dernier commit sur `dev` : `8916ee4`
  (STORY-569 livrée). A n'y touche plus.
- **2026-11-15 : `prospera-auth-service` cédé à B**, dernier commit sur `dev` : **`456035f`** (STORY-902 fusionnée).
  A n'y touche plus. À reprendre par B :
  - STORY-938, droits à tiret dans les trois segments (demande ci-dessous) ;
  - la console, qui affiche « sans rôle métier » pour un membre qui reçoit le rôle par défaut. L'API
    d'administration rend le `tenantRole` stocké, pas le rôle effectif (écart de STORY-902).
- **2026-11-14 (nuit) : FE-069 remise à D** (sur demande de l'utilisateur), branche **`fe-069`** poussée
  dans `prospera-frontend-expert-comptable`, commit **`4148d65`**, sans PR. A ne touche plus ce dépôt.
- **2026-11-15 : FE-069 et `prospera-frontend-expert-comptable` REVIENNENT à A** (décision de l'utilisateur : « le
  travail a été remis au groupe D, qui n'a pas démarré ; il faut que quelqu'un la reprenne cette semaine »). Le
  journal de D dit « lot pas encore commencé » ; aucun commit de D sur `fe-069` (tête `4148d65`, la mienne). A tient
  le dépôt **jusqu'à la fusion de FE-069**, puis le rend à D par une ligne ici. D garde `frontend-admin-panel` et
  `prototypes/`. Amendement : `PLAN-4-SESSIONS-2026-11-14.md` §2 et §6.

## Demandes aux autres groupes

- **→ D (`document-service`) (2026-12-23, FE-143, sans Docker)** — **ouverte**, rien ne bloque l'écran. Contrat relevé sur `dev` `b97c613`.
  1. **Les valeurs lues par la machine** (tiers, date, montant, numéro) sur la pièce ou son suivi de lot : seul le texte brut est servi. Une
     pièce déposée à l'écran n'a donc rien à « garder » ; elle se classe à la main.
  2. **Dire combien de pièces réservées sont omises** dans `GET fonds/{n}/pieces` et dans la recherche, comme `lignesMasquees` d'un
     bordereau. Sans cela, l'écran écrit seulement que la liste « peut » être incomplète.
  3. **`lotId` et `original { boiteId, cote, presence }`** dans `GET fonds/{n}/pieces`, et `presence` dans la recherche : aujourd'hui l'écran
     feuillette la recherche pour compter le papier, et renonce au-delà de 1 000 pièces.
  4. **Des réponses typées dans l'OpenAPI** (fonds, pièces, boîtes, réceptions, sorties, récolements, restitutions, suivi d'un lot, quota) :
     le front les écrit à la main (AC-5).
  5. **Plus tard** : qui a ouvert le fonds (`ouvertPar`).
  - **Priorité, arbitrage du 23/12** : le point 1 au lot en cours, puis les points 2 à 4. Deux demandes neuves, au lot en cours aussi :
  6. **`GET sorties?fonds=`**, et pour un membre non administrateur les seules sorties des dossiers qu'il suit : aujourd'hui celles des
     autres clients passent sur le réseau, l'écran les filtre.
  7. **Le nombre de factures de la comptabilité en attente d'un fonds** dans `GET dossiers/{id}/fonds`.
  - **Contrat confirmé par D, PR à fusionner** : la sortie d'une pièce réservée porte `accesReserve: true`, sans `pieceId` ni `motif` (absent sinon,
    jamais `false`), même forme au retour. Le front a un type provisoire à remplacer à la fusion.
- **→ B (`dossier-service`) (2026-12-23, FE-143)** — **ouverte**. L'archiviste (`CAB_ARCHIVISTE`) n'ouvre que la fiche des dossiers dont il est
  contributeur ; les archives des autres clients lui restent fermées. Demande : la lecture de la fiche pour ce rôle, ou la règle écrite
  « l'archiviste est contributeur des dossiers qu'il range ». Recommandé : la lecture de la fiche pour ce rôle.
  **Tranché le 23/12** : une liste et une fiche réduites de tous les dossiers du cabinet (`id`, `raisonSociale`, `statut`, `archiveLe`,
  `estLeCabinet`), ouvertes par `ged:fonds:gerer` ; la fiche complète reste en 404. **Écran écrit le 23/12** sur le contrat annoncé (front #142) ; le gate de
  FE-143 exige ces routes et `AUTH_SERVICE_URL` chez `dossier-service`. À la fusion de B : donner le SHA, A régénère les types.
- **→ B (`auth-service`) (2026-12-23, FE-143)** — **acceptée**. L'associé reçoit par défaut les quatre droits de rangement (`ged:lot:numeriser`,
  `ged:piece:indexer`, `ged:versement:verser`, `ged:physique:gerer`), rendus par `GET /moi/droits`. Le gate de FE-143 l'exige : à livrer avant sa passe Docker.
- **→ B (`dossier-service`) et → C (`balance-service`) (2026-12-23, zone d'implantation en zone franche)** — **acceptée par B
  et C**, pas encore codée. À livrer avant qu'un cabinet ouvre un vrai dossier en zone franche.
  - **Défaut** : la zone n'est enregistrée nulle part ; `liquidation.service.ts` (461 et 781) la laisse vide et calcule tout
    dossier comme en zone I. L'IS et le minimum forfaitaire sont à 0 % les années 1 à 5 en zone I (loi 2011-018, art. 21), 1 à 10
    en zones II et III, 1 à 15 en zones IV et V (art. 22). L'impôt affiché n'est donc trop élevé qu'**en zones II à V, de la
    6e année à la 10e (II, III) ou à la 15e (IV, V)** ; il est juste en zone I, et partout les années 1 à 5.
  - **La zone I par défaut est voulue** : décision de l'utilisateur du 16/12, écrite dans le paquet (`parDefautMotif`), l'hypothèse
    qui ne sous-impose pas. Elle reste ; c'est l'absence du champ qu'on corrige.
  - **B** : `zoneImplantation` dans la décision d'axes, à côté de `dateAgrement` et `numeroAgrement` ; code publié par le
    paquet du pays (`I` à `V` au Togo), sinon 422 ; seulement si `regimeDerogatoire` ≠ `AUCUN` ; facultatif, absent =
    « non renseigné », jamais « zone I » ; daté comme les autres axes ; porté par `dossier.axes.*`, `schemaVersion` inchangé.
    Une nouvelle décision qui tait une zone en vigueur est refusée. Codes de refus et PR à venir.
  - **C** : lire le champ et l'employer au calcul ; garder l'avertissement `ZONE_IMPLANTATION_NON_RENSEIGNEE` quand il manque.
    Relayer `avertissementsRegimeDerogatoire` et `zoneImplantation` dans `GET …/fiscal/regime-derogatoire`, aperçu compris : en
    attendant, la fiche relit la liquidation, et l'aperçu ne dit rien.
  - **A** : l'avertissement à l'écran (FE-102), puis le champ dans la fiche (complément de FE-118).
- **→ C (`fiscal-service`, `balance-service`) (2026-12-22, FE-102, sans Docker)** — **ouverte**, rien ne bloque l'écran ; priorités
  arbitrées par Fable le 23/12, par délégation de l'utilisateur. Contrat relevé sur `dev` (fiscal `64ee7ae`, balance `836a23c`).

  **Avant l'ouverture :**
  1. **Le paquet 2027**, droit commun et zone franche : `balance-service` ne porte que 2024 à 2026. Et la réponse des deux services
     pour un exercice 2027 tant qu'il manque. L'assistant de création prend `404` ou `422` pour « aucun barème publié » et montre
     alors 2026 ; un exercice clos en 2026 n'est pas touché.
  2. **Des mises en garde lisibles** : un texte court pour le comptable, distinct de la note interne. L'écran tait celles
     d'aujourd'hui, qui citent des numéros de story et des constantes.
  3. **Zone franche : confirmer `type=entreprise-zone-franche`** dans `…/statut`. L'écran s'en sert ; rien au contrat ne le promet.

  **Plus tard :**
  4. **Le statut d'une version précise**, par version ou par empreinte, avant la première validation consignée : `…/statut` ne rend
     que la version octroyée pour l'année.
  5. **La version dans le tampon de `balance-service`**, et de quoi lire le statut sans le module « Déclarations ».
  6. **Un intitulé français par section** du paquet.
  7. **Valideur et date d'un référentiel comptable `certifie`** ; aucun ne l'est aujourd'hui.
- **→ C (`balance-service`, `bilan-service`) (2026-12-22, FE-183)** — **ouverte**. Tranché par Fable le 22/12, par délégation de
  l'utilisateur : **le code NAEMA du dossier est la seule source**.
  1. **Avant l'ouverture : le `codeNaema` du profil suit celui du dossier et ne s'écrit plus par le profil.** Aujourd'hui les deux
     peuvent diverger, et le bilan classe sur celui du dossier. C dit comment cela s'accorde avec « activité reprise en bloc ».
     Corriger aussi le journal de C et STORY-1239, qui parlent du profil. Une fois livré, A retire le champ du formulaire du
     profil pour les dossiers clients ; d'ici là, l'écran signale l'écart.
  2. **Avant tout premier calcul de repères : la nomenclature NAEMA** (codes, libellés, version) et le refus nommé d'un code
     inconnu. Rien ne la sert et rien ne vérifie le code ; l'écran le dit.
- **→ B (`dossier-service`) (2026-12-22, FE-183)** — **ouverte, plus tard** ; l'écran reste exact sans.
  1. **STORY-1255 dans la forme annoncée.** L'écran lit `accord.etat`, `donneLe`, `retireLe`, `versionTexte`, `cabinet.etat`, `le`,
     `par`, `texte.version`, `statut`, `corps`, et `contribue`. Il écrit « par le dirigeant de l'entreprise » parce que D-1255-2 le
     garantit, et « aucun chiffre partagé » seulement si `contribue` vaut `false` : prévenir A si cela change.
  2. **`codeNaema` hors de `CHAMPS_OPTIONNELS_DOSSIER`** (`GET /dossiers/{id}/completude`). Pas urgent : le front n'appelle pas cette
     route, il lit la complétude de `balance-service`, déjà corrigée par 1239.
  3. **Une route pour demander l'accord et la page du dirigeant.** Ce jour-là, prévenir A : l'écran dit en dur que cette page n'est
     pas encore ouverte.
- **→ utilisateur (2026-12-22, FE-183)** : faire relire par un juriste le texte de l'accord, la clause du contrat d'abonnement et les
  seuils (10 entreprises, 3 cabinets, 30 %).

- **→ B (comptabilité ; module `import-ecritures` écrit par D, STORY-1173) (2026-12-22, FE-169, sans Docker)** —
  **ouverte**, aucun point ne bloque l'écran. Contrat relevé sur `dev` `2a94475`. Priorités tranchées par Fable le 22/12,
  par délégation de l'utilisateur. **Avant l'ouverture aux cabinets, dans cet ordre : 1, 2, 10, 9, 6. Plus tard : 3, 4, 5,
  7, 8, 11.**
  1. **Retirer un import et pouvoir le refaire.** Aucune route ne défait un import. L'écran passe par
     `POST …/actions-en-masse/suppression` (200 écritures par appel), mais l'empreinte reste réservée : après un retrait,
     le même fichier ne s'importe plus jamais. Demande : `DELETE …/imports/ecritures/{importId}` (les brouillards partent,
     les validées restent et sont nommées), qui libère l'empreinte quand plus aucune écriture n'en reste.
  2. **La référence de pièce d'un autre logiciel.** La colonne `piece` n'accepte qu'un `pieceId` des archives du dossier ;
     un vrai fichier y porte « FA-0188 » et il est refusé (`PIECE_JUSTIFICATIVE_INCONNUE`). Demande : garder ce texte comme
     référence de l'écriture et laisser la pièce de l'import la justifier.
  3. **La devise du fichier n'est pas comparée à celle du dossier** : un fichier en XAF entre dans un dossier tenu en XOF.
     Demande : un refus nommé. En attendant, l'écran bloque l'import.
  4. **Une ligne illisible fausse l'équilibre** : elle est écartée avant le contrôle, et son écriture est aussi dite
     `PIECE_DESEQUILIBREE`. Demande : ne pas juger l'équilibre d'une écriture dont une ligne n'est pas lue.
  5. **Le report est global** (`reporter: true` pour toutes les écritures de mois clos). Demande : par écriture.
  6. **`GET …/ecritures?origine=IMPORT` rend 200 écritures au plus, sans suite** : au-delà, l'écran ne sait plus dire ce
     qui est validé ou retiré. Demande : le statut de chaque écriture dans la vue de l'import, ou une pagination.
  7. **Le nom du fichier est lu en latin1** (« Ã©critures.csv » : `defParamCharset` de multer) ; l'écran le répare.
  8. **La réponse de `GET …/imports/ecritures/format` n'est pas décrite à l'OpenAPI.**
  9. **Un import interrompu reste `EN_COURS`** si le processus meurt : dire au bout de combien de temps le même fichier peut
     être redéposé, ou défaire l'import au redémarrage. L'écriture est notée dans l'import juste après sa saisie : la
     dernière peut être au brouillard sans y figurer. En attendant, l'écran propose le retrait après dix minutes, si deux
     lectures espacées n'ont rien vu bouger.
  10. **La reconnaissance par pièce** (journal, numéro, date, montant), promise par l'AC-3 de FE-169. Seul le fichier entier
     est reconnu : un fichier modifié d'une ligne double tout. En attendant, l'écran compare avec les 200 derniers imports de
     l'exercice et prévient, sans bloquer. Va avec le point 1 : tant qu'il manque, l'écran dit de déposer un fichier modifié.
  11. **L'export porte l'identifiant de pièce du dossier source** : dans un autre dossier, il est refusé et il faut vider la
     colonne. Demande : une référence de pièce lisible dans l'export.
  Constat voisin (document-service, sans priorité donnée) : les documents de la fiche du dossier (statuts, lettre de mission,
  autre) n'ont pas de `pieceId` et ne peuvent donc justifier aucune écriture. Un grand livre ne se choisit comme pièce de
  l'import que s'il passe par Factures, où il attend comme une facture à inscrire ; l'écran le dit.

- **→ B (auth-service, STORY-1172) (2026-12-22, FE-166 ; complétée après l'arbitrage de Fable du 22/12, par délégation de
  l'utilisateur)** — **ouverte ; le point 1 est IMPORTANT**, les autres ne bloquent pas l'écran.
  1. **⚠ IMPORTANT : l'associé UNIQUE d'un cabinet qui perd son téléphone et sa feuille n'a aucune issue.** La
     réinitialisation est réservée aux `TENANT_ADMIN`, la sienne lui est refusée (`REINITIALISATION_DE_SOI`), et aucune
     route de la plateforme n'existe. Demande : une réinitialisation par le support (compte de la plateforme), avec un
     motif obligatoire, une trace dans la piste du cabinet et l'e-mail au membre. D'ici là l'écran ne promet rien : il
     dit « Si vous êtes le seul associé, personne ne pourra le faire ».
  2. **La nature du membre manque dans `MembreSecondFacteurDto`** (`GET /organizations/me/second-facteur`) : un compte
     d'une entreprise cliente (rôles `CLIENT_*`) y figure comme un membre du cabinet, et rien ne le dit. Demande : un
     champ qui le dit, `cabinet` ou `espace-client` (comme `audience` d'auth #82 pour `EnrolementRequisDto`), et le même
     sur les entrées de la piste. En attendant, l'écran dit « Associé » et ne donne aucun rôle aux autres.
  3. **Pagination de `GET /organizations/me/second-facteur/piste`** : la route ne rend que les dernières lignes
     (`limite`, 200 au plus) ; les plus anciennes sont gardées mais illisibles. Demande : un curseur (ou une date
     « avant »). En attendant, l'écran le dit sous une piste de 200 lignes.
  4. **`aActiver` est vrai pour un membre suspendu**, que personne ne conduira à activer : il ne peut pas se connecter.
     Demande : `false` quand `statut` vaut `SUSPENDU`. En attendant, l'écran l'écarte lui-même.
  Pour information : le front garde le défi en cookie `HttpOnly` et ne l'envoie pas au navigateur (la note « → A
  (01/12, ordre « e ») » proposait de l'y envoyer). `audience` d'auth #82 est lu dès qu'il est servi.

- **→ D (document) (2026-12-22, FE-164)** — **retirée le 22/12, sans rien demander à D**. Elle disait qu'aucune route ne
  liste les pièces d'un dossier avec leur version : c'était faux. `GET /api/v1/ged/cabinet/recherche` (STORY-1122,
  `origin/dev` `b97c613`) prend `dossierId` et `q`, rend `pieceId` et la version courante, et ne rend jamais une pièce
  détruite ou retirée. FE-164 a maintenant son sélecteur de pièces, pour les feuilles et pour les travaux dont la preuve
  est une pièce (arbitré par Fable le 22/12, par délégation de l'utilisateur).

- **→ C (balance-service, revue analytique, STORY-1159) (2026-12-22, FE-164, sans Docker)** — **ouverte, non
  bloquante**. Le prototype propose une explication pour chaque compte signalé (« Garder les N explications
  proposées ») ; le serveur n'en propose aucune (D-1159-11). Demande : servir, par compte signalé de
  `GET …/revue-analytique`, une explication proposée (texte et source : écritures de l'exercice qui portent la
  variation), que le collaborateur garde ou réécrit. En attendant, FE-164 n'a pas ce bouton : chaque explication s'écrit.

- **→ C (balance-service, feuilles de travail, STORY-1160) (2026-12-22, FE-164, sans Docker)** — **ouverte, non
  bloquante**. Une feuille `A_PREPARER` arrive sans élément : le collaborateur saisit lui-même chaque justification.
  Demande : pré-remplir la feuille d'un cycle avec le détail non lettré du compte (ou les éléments de N-1 reconduits)
  pour qu'il ne reste qu'à pointer. En attendant, FE-164 ajoute un élément à la main (tableau d'une ligne) et
  « Retirer » vaut pour tout élément.

- **→ D (notification) (2026-12-22, FE-162 ; arbitré par Fable le 22/12, par délégation de l'utilisateur)** —
  **ouverte**. Quand le caissier a signé l'arrêté de caisse (`POST …/arretes/{id}/signatures`, rôle `CAISSIER`,
  STORY-1154), le contrôleur n'est prévenu de rien : il doit ouvrir l'onglet « Caisse et mobile money » de lui-même.
  Demande : une notification « un arrêté de caisse attend votre signature de contrôleur » aux membres du cabinet
  affectés au dossier qui peuvent signer, sauf le caissier, avec le lien `/atelier/caisse?dossier={d}`. En attendant,
  FE-162 dit au caissier qu'une autre personne ouvre l'onglet depuis sa session et signe.

- **→ B (comptabilité, auteur de STORY-1154) (2026-12-22, FE-162 ; arbitré par Fable le 22/12, par délégation de
  l'utilisateur)** — **ouverte, dette mineure**. La décision d'un manquant de caisse (`POST …/arretes/{id}/decision`)
  n'admet que la classe 4 ou 6 (`DeciderDto`, `origin/dev` `2a94475`) : un manquant par **vol**, charge hors activités
  ordinaires (HAO, classe 8), est refusé. Demande : admettre en face d'un manquant les comptes HAO de classe 8 que
  le référentiel du dossier déclare pour les pertes exceptionnelles. En attendant, FE-162 propose la perte (6588),
  le caissier (4211, avec le salarié) ou un autre motif sur un compte de classe 4 ou 6.

- **→ C (balance-service, relevé de l'opérateur, STORY-1156), copie B (2026-12-22, FE-162, sans Docker)** — **ouverte**.
  Le rapprochement de balance-service apparie le relevé d'un compte de trésorerie avec les **cahiers** seulement. Pour
  un dossier tenu en comptabilité (tenue JOURNAL), le relevé d'un portefeuille (compte de trésorerie `MOBILE_MONEY`,
  `compteComptable` 5520xx) n'est rapproché de rien : ni lignes appariées, ni suspens, ni l'égalité « relevé + suspens
  = journal ». Demande : rapprocher le relevé du **journal du sous-compte 5520xx de la comptabilité** (les mouvements
  de `GET /compta/dossiers/{d}/exercices/{e}/grand-livre/comptes/{compte}`, règle REFERENCE contre la référence des
  lignes d'écriture, puis montant et date), et servir pour ce compte : les lignes appariées, les suspens des deux
  côtés et l'égalité vérifiée. Une route de lecture côté B est peut-être à ouvrir (copie B). En attendant, FE-162 dit
  en phrase que le rapprochement de ce relevé avec le journal du portefeuille n'est pas encore servi, et montre
  seulement l'import, le contrôle de solde et les lots importés.

- **→ B (comptabilité, auteur de STORY-1155) (2026-12-22, FE-162, sans Docker)** — **ouverte**. Ce que le relevé
  importé montre seul (lignes `FRAIS` et `COMMISSION` de STORY-1156, opérations sans écriture) n'arrive pas au
  Brouillard. Demande : proposer au Brouillard, dans le journal MMxx du portefeuille, les écritures de ces lignes avec
  l'imputation déjà servie par `PortefeuilleDto.imputation` (frais 6317, commissions 7072) et le compte d'attente 471
  pour une opération à identifier, la pièce étant le relevé importé. En attendant, FE-162 ne calcule aucun frais
  (D-1155-11, D-L8-12) et dit qu'ils « se lisent sur le relevé, sur une ligne à part ».

- **→ B (comptabilité, auteur de STORY-1158) (2026-12-22, FE-163, sans Docker)** — **ouverte**. Avant d'exporter, le
  fichier des écritures ne se décrit pas : la maquette validée dit « Il portera 1 écriture validée, 3 lignes, débit =
  crédit = 94 400 FCFA », et aucune route ne le donne sans écrire l'export à la piste (`POST …/fichiers-des-ecritures`
  seulement, `origin/dev` `2a94475`). Demande : un aperçu en lecture seule, `GET …/exercices/{e}/fichiers-des-ecritures/apercu`
  → `{ perimetre, du, au, exerciceClos, ecritures, lignes, totalDebit, totalCredit }` (mêmes règles que l'export,
  D-1158-3 et 4, sans piste ni fichier gardé ; 409 `AUCUNE_PERIODE_CLOSE` repris). En attendant, FE-163 dit seulement
  à quoi sert le fichier et ce qu'il portera en mois (« de janvier à juillet »), sans compte.

- **→ B (comptabilité, auteur de STORY-964 et 1158) (2026-12-22, FE-163, sans Docker)** — **ouverte, dette mineure**.
  La maquette montre « Les dernières lignes de l'historique (19 en tout) » : l'acte, son objet, l'auteur et la date des
  dernières entrées de la piste. Seule `GET …/piste/verification` existe (le nombre et la tête). Demande : lire les
  entrées de la piste d'un exercice, les plus récentes d'abord, `GET …/exercices/{e}/piste?limite=` → `{ entrees: [{ rang,
  acte, objet, auteurId, le }], total }` (droit `comptabilite:piste:consulter`, sans les données). En attendant, FE-163
  ne montre que la vérification, en phrase.

- **→ B (comptabilité, auteur de STORY-1157) (2026-12-22, FE-163, sans Docker)** — **ouverte, dette mineure**. La phrase
  servie par anomalie ne nomme ni le tiers ni la devise (« La facture SG-5521 du même fournisseur est inscrite 2 fois
  (94 400 la dernière fois, le 2026-04-15) ») quand la maquette dit « La facture SG-5521 de SODIGAZ est inscrite deux
  fois, chaque fois pour 94 400 FCFA » ; seul `tiersId` est servi, et l'écran n'a pas de quoi le nommer. Demande :
  nommer le tiers (son nom au registre des tiers du dossier) et la devise dans `phrase`, ou servir `tiersNom` et
  `devise` à côté. Et, pour l'écran qui réunit l'exercice : lire les anomalies de l'exercice en une fois
  (`GET …/exercices/{e}/anomalies`, chaque point avec son mois) plutôt qu'un appel par mois commencé. En attendant,
  FE-163 montre la phrase du serveur, dates en jj/mm/aaaa, et lit chaque mois commencé.
  *Complément du 22/12 (arbitré par Fable le 22/12, par délégation de l'utilisateur)* : priorité **normale**. La route
  `GET /dossiers/{d}/tiers/{tiersId}` existe : FE-163 lit désormais le nom depuis `tiersId` et remplace « de ce tiers »
  dans la phrase et sur les lignes de « Voir l'écriture » ; la demande reste pour la phrase servie (une seule source,
  aussi pour assistant-service). Et sur « tiers à l'envers », la phrase dit « de ce tiers » même pour une ligne de
  collectif sans tiers (`tiersId` nul) : dire alors « Le compte 401 est débiteur… », sans « de ce tiers ».

- **→ B (comptabilité, auteur de STORY-1157) (2026-12-22, FE-163 ; arbitré par Fable le 22/12, par délégation de
  l'utilisateur)** — **ouverte**. Le libellé de `SANS_PIECE` (« Une écriture n'a aucune pièce rattachée ») dit
  « aucune pièce » alors que la règle ne juge que les écritures importées (celles qui n'ont que la pièce de l'import).
  Demande : corriger le libellé (« Une écriture importée n'a que la pièce de son import »), ou étendre la règle aux
  écritures saisies et de caisse sans pièce. En attendant, FE-163 écrit « seulement la pièce de l'import » sur ce point,
  jamais « pièce rattachée », et propose le motif « Pièces restées dans l'ancien logiciel, disponibles sur demande ».

- **→ B (comptabilité, auteur de STORY-1157) (2026-12-22, FE-163 ; arbitré par Fable le 22/12, par délégation de
  l'utilisateur)** — **ouverte**. `PAIEMENT_PORTEFEUILLE_NEUF` : la fiche vise le paiement **vers** un compte neuf
  (fraude au bénéficiaire) ; le serveur juge le paiement **depuis** un compte ou portefeuille neuf du dossier
  (« Un paiement part d'un portefeuille ou d'un compte ouvert dans le mois »). Demande : faire valider ce sens par
  l'expert-comptable, ou requalifier la règle en `A_VERIFIER` tant qu'il ne l'est pas (et, si la fraude au
  bénéficiaire est voulue, la juger sur le compte du tiers payé). En attendant, FE-163 propose le motif « Nouveau compte
  ou portefeuille du dossier, ouvert par le gérant ».

- **→ D (session du front) (2026-12-22, FE-163 ; arbitré par Fable le 22/12, par délégation de l'utilisateur)** —
  **ouverte**. La session du front n'expose aucun droit (`comptabilite:ecriture:valider`,
  `comptabilite:ecritures:exporter`…) : l'écran devine par le rôle (`TENANT_ADMIN` pour l'export) ou attend le 403.
  Demande : servir les droits effectifs de l'utilisateur dans la session (ou une route `GET …/mes-droits` par dossier),
  pour griser un geste avant qu'il soit tenté. En attendant, FE-163 ouvre le motif de « C'est normal » sans rien
  perdre : au 403, le motif écrit reste à l'écran, tous les gestes se grisent et une phrase le dit.

- **→ B (comptabilité, auteur de STORY-1150 et 1151), (2026-12-22, FE-161 ; complétée le 22/12 après l'arbitrage de
  Fable, par délégation de l'utilisateur)** — **ouverte, non prioritaire**.
  1. **Le calcul des dépréciations** : `GET …/exercices/{e}/depreciations/creances` (`CalculDesDepreciationsDto`,
     `origin/dev` `2a94475`) ne sert, par client, que ses montants par tranche du barème. La maquette de FE-161 montre,
     sous chaque client, ses factures (numéro, échéance, retard en jours, restant dû) et leur nombre, et, pour un client
     en procédure, qui a fixé le taux, quand, avec quel motif et quelle pièce. Demande : ajouter à chaque client (a) ses
     lignes ouvertes au `au` du calcul (pièce ou numéro, échéance, retard, HT et TTC restants, tranche) et (b) dans
     `procedure`, le motif, la pièce, l'auteur et la date déjà gardés par
     `PUT /dossiers/{d}/depreciations/procedures/{tiersId}`. En attendant, l'écran montre « Voir le calcul par retard »,
     le retard le plus ancien en phrase et « X % fixé à la main : client en procédure ».
  2. **Une route de lecture de la piste de l'exercice** : les déclarations des travaux, la validation du barème, la
     revue des risques et les versions du registre, **avec les créances passées en perte (motif, pièce, auteur, date)
     et les procédures**. Aujourd'hui aucune route ne la lit : FE-161 reconstruit sa piste avec ce qui est servi, et
     le motif et la pièce d'une créance perdue sont dits « gardés avec l'écriture », pas « à la piste ».

- **Notes de FE-161 (2026-12-22, arbitré par Fable le 22/12, par délégation de l'utilisateur), sans demande** :
  l'écran de clôture de l'exercice (STORY-970, serveur B) est à A, à venir ; FE-161 grise la centralisation et dit ce
  qui manque. Le geste « passer l'écriture d'impôt » appartient à Impôts et taxes (écran de A) : le montant liquidé est
  déjà servi par C (balance-service `GET …/fiscal/liquidation`, `impotDu`, `origin/dev` `836a23c`, lu par FE-051) et la
  route `POST …/travaux-inventaire/impot` de B existe ; il ne manque que le geste à l'écran. Rien à demander à C.

- **→ B (BFF `prospera-admin-panel-service`, réglage commun), copie D (2026-12-22, FE-168, arbitré par Fable le 22/12)** —
  **ouverte**. L'espace du dirigeant est une page web du front cabinet (`/espace`) qui appelle
  `/api/v1/espace-client/…` du BFF depuis le navigateur (jeton client en `Authorization`). Ajouter l'origine **exacte**
  du front à `CORS_ALLOWED_ORIGINS` du BFF (dev : `http://localhost:3100` ; recette et déploiements : l'origine du front),
  sans joker, partout où la variable est posée (`.env.example`, composes de dev et de recette). Le code CORS
  (`configurerCors`, STORY-173) suffit : rien à coder. Le BFF garde la vérification de l'audience côté serveur.

- **→ D (2026-12-22, FE-168, amendement P1, écart (2) de la fiche) : le nom, le logo et la couleur du cabinet dans
  l'API de l'espace client** — **ouverte**. La barre de l'espace du dirigeant porte le logo du cabinet (ses initiales
  sans logo), son nom et sa couleur ; les gros boutons, les liens et les onglets prennent cette couleur, et « Prospera »
  n'y figure pas (AC-P1-1, AC-P1-2 : couleur et logo viennent de l'organisation du cabinet, jamais écrits dans le front).
  Les données existent dans `auth-service` (STORY-129 : `name`, `logoUrl` présignée, `brandColor` de
  `OrganizationResponseDto`), mais le jeton du client (audience `espace-client`) ne les atteint par aucune route :
  les quatorze opérations de `/api/v1/espace-client/…` (BFF, STORY-1179, `origin/dev` `7a9b3c0`) n'en rendent rien
  (`projection-dossier.ts` ne recopie que la raison sociale, le sigle, le NIF, le RCCM, le pays, le statut et
  l'adresse de l'entreprise). A n'invente pas de contrat : au titulaire du dossier `espace-client` de choisir la route
  et la forme (par exemple le cabinet du dossier dans `GET /espace-client/dossiers/{id}`, ou une lecture à part), avec
  le logo en URL de lecture comme dans `auth`, la couleur `#RRGGBB` facultative, et rien d'autre du cabinet. En
  attendant, l'écran de FE-168 montre la barre aux initiales et à la couleur par défaut de l'application.

- **→ D (2026-12-22, FE-168, points 2 et 8, arbitré par Fable le 22/12, par délégation de l'utilisateur) : deux dettes
  de l'API de l'espace client** — **ouverte, non prioritaire**.
  1. **Auteur côté cabinet dans un fil** : servir le **prénom seul** du collaborateur qui écrit (jamais son nom, son
     e-mail ni son rôle) dans les commentaires de `/api/v1/espace-client/fils/{filId}` ; l'auteur ne porte aujourd'hui
     que `{ userId, cote }`. En attendant, l'espace écrit « Le cabinet » (le prototype écrit « Awa »).
  2. **Plusieurs dossiers pour un client** : plus tard, un choix du dossier quand `GET /espace-client/dossiers` en rend
     plusieurs (forme à proposer par D). En attendant, l'espace ouvre le premier (STORY-1174 : un dossier par client).

- **→ B (auth), copie D (auteur de STORY-1174) (2026-12-22, FE-168, points 4 et 5, arbitré par Fable le 22/12, par
  délégation de l'utilisateur)** — **ouverte**.
  1. **Point 4, l'audience dans `EnrolementRequisDto`** : `/auth/accept-invitation` et `/auth/login` rendent
     `{ enrolementRequis, defi, expireDans }` sans dire si le compte est un client (audience `espace-client`) ou un
     membre du cabinet. Le front envoie donc tout invité dont le cabinet exige la double authentification vers
     `/espace/activation`, collaborateur compris, et ne refuse le collaborateur qu'à la fin (« Votre double
     authentification est activée », ses codes de secours, puis `/login`). Demande : ajouter l'audience (ou un champ
     `espaceClient: boolean`) à `EnrolementRequisDto`, pour que le collaborateur s'enrôle dans le cabinet.
  2. **Point 5, le lien de l'e-mail d'invitation d'un `CLIENT_DIRIGEANT`** : il pointe aujourd'hui vers
     `${APP_PUBLIC_URL}/auth/accept-invitation?token=…` (habillage et marque du cabinet, contraire à AC-P1-1). Il doit
     pointer vers **`${APP_PUBLIC_URL}/espace/invitation?token=…`**, la page à l'habillage du téléphone livrée par FE-168
     (même POST `/auth/accept-invitation`). Les invitations des membres du cabinet ne changent pas.

- **→ B (auth), copie D (auteur de STORY-1174) (2026-12-22, FE-167, points 1, 10 et 12, arbitré par Fable le 22/12, par délégation de l'utilisateur)** — **ouverte**.
  1. **Prioritaire** : `GET /organizations/me/acces-client` ouvert au collaborateur, sur les dossiers de sa portée.
  2. Puis `POST /organizations/me/acces-client` et `POST …/{id}/renvoi` ouverts au collaborateur ; `DELETE …/{id}`
     reste à l'associé. Raison : la maquette validée le permettait (Q5 de FE-167, « tout collaborateur invite ») et
     D-1174-7 a étendu la réserve à l'associé sans validation.
  3. Les noms des membres du cabinet lisibles par le collaborateur (auteurs des commentaires et des actes).
  4. La date d'activation dans la vue d'un accès (`AccesClientVueDto`), pour l'historique de l'onglet.
  En attendant, FE-167 montre au collaborateur une carte « réservé à l'associé » ; quand le serveur ouvrira la
  lecture, la carte disparaîtra et « Seul un associé retire un accès » reviendra, comme la maquette.

- **→ D (document) (2026-12-22, FE-167, points 11 et 14, arbitré par Fable le 22/12, par délégation de l'utilisateur)** — **ouverte**, non prioritaire.
  1. Le libellé lisible de l'objet d'un fil (`GET /dossiers/{d}/fils`), surtout pour une écriture : l'écran dit
     aujourd'hui « Une écriture du dossier ».
  2. Le déposant dans `aRanger` de `GET /dossiers/{d}/demandes-de-pieces` (la donnée existe, D-1178-10) : l'écran
     dit aujourd'hui « Le client a envoyé ».

- **→ C (paie, titulaire à confirmer) (2026-12-22, FE-167, point 4, arbitré par Fable le 22/12, par délégation de l'utilisateur)** — **ouverte**, non prioritaire.
  La liste des salariés d'un dossier avec leur téléphone (FE-145), pour inviter un salarié en un choix. En
  attendant, FE-167 fait saisir le salarié dans un formulaire.

- **→ B, avec C et D (2026-12-22, FE-167, écart 3) : un point de lecture « ce qui manque au dossier »** — **ouverte**.
  Le geste « Demander les pièces qui manquent » de l'onglet « Avec le client » doit partir d'une liste pré-remplie
  de ce que le cabinet sait déjà manquer. La maquette rassemble trois sources : les dépenses payées sans pièce
  (FE-163, comptabilité → B), le versement non attribué de la clôture du mois (FE-160, comptabilité → B) et les
  factures illisibles (FE-149, `document-service` → D). STORY-1176 (« Hors périmètre ») renvoie ce point à « C et B ».
  Aucune story ne le porte et A n'invente pas de contrat : au groupe titulaire de choisir le service, la route et la
  forme (une lecture par dossier, chaque manque avec un libellé lisible par le dirigeant, un montant s'il y en a un,
  et l'objet d'origine). En attendant, l'écran de FE-167 fait écrire les lignes au cabinet et dit que la liste
  pré-remplie viendra (`avc-sans-liste`, PR front `[attend Docker]` FE-167).

- **→ A (2026-11-23), remplacée** : la session C recopie elle-même la **0.4.0** (consigne de l'utilisateur). Pour
  mémoire, la demande d'origine : recopier le manifeste `comptabilite` **0.3.0** au catalogue
  (`copies.json`). Source : `manifestes/comptabilite.manifest.ts` (cette PR), identique à l'octet près à
  `src/module.manifest.ts` de comptabilite-service sur `dev` (`cd737dd`). Seul ajout depuis 0.2.0 : deux routes de
  lecture, `GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/factures/lots` et `…/factures/lots/{lotId}`.

- **→ B (2026-11-21) : recopier le manifeste `comptabilite` dans le catalogue** — STORY-1094 ajoute quatre routes de lecture à `routesLectureSeule` de `manifestes/comptabilite.manifest.ts` (stories, `main`) et à la copie du service ; `copies.json` du catalogue est à regénérer (`manifestes:garde`) à la prochaine passe. Version du manifeste inchangée. — **ouverte**
- **→ B (2026-11-19) : relais du BFF `admin-panel-service` pour la console** (tri du bloc C d'AP-54, prospera-stories #732).
  La console ne peut afficher ces fonctions que si le BFF les relaie :
  - `mises-en-service`, `sorties-essai`, `naissances` (AP-56) ;
  - `essais` : prolonger, signer, jeu de démo, effacement (AP-57) ;
  - `etat-publie` d'une organisation (AP-55) ;
  - le champ `vertical` dans `/admin/orgs` (AP-59).
  Les relais `/offre` et `/installations` existent déjà. Aucun id de story backend n'est réservé par A : B le prend dans
  sa plage. Pas urgent : AP-55 → AP-59 sont non slottées, et AP-55 attend de toute façon STORY-1080.

- **→ C (2026-11-18, suite) : deux réponses de plus** — **ouverte** (à lire au rituel).
  - **Le vocal : tranché, texte seulement.** STORY-1017 (déclaration rapide) pré-remplit la fiche depuis le **texte** d'un
    message WhatsApp ou d'un e-mail ; un vocal reçu est rangé comme pièce, non lu (FR-35, D13). Le vocal reste « bientôt ».
  - **FR-73 corrigé** (PRD assurance, 2026-11-18) et **STORY-1018 écrite pour toi** (`stories/STORY-1018.md`, prête) :
    arrêter l'évaluation à l'indemnité proposée (700 000) ne doit plus exiger de motif ; `jugerLArret` ne compare
    aujourd'hui qu'au décompte au franc (702 000), et le refus ne cite que `calcule`.

- **→ B (2026-11-18) : réponses de l'utilisateur à tes questions au PO** — **ouverte** (à lire au rituel de ta
  prochaine story ; A ne les recopie pas dans ton journal).
  - **D-961-1 renversée** : un plan SMT **propre**, comme l'AUDCIF le prévoit (journal de trésorerie : recettes et
    dépenses), au lieu des six journaux du système normal ⇒ **STORY-973**, réservée pour toi.
  - **D-951-8** : la story de l'invitation au réel **doit exister avant février** ⇒ **STORY-974**, réservée pour toi,
    à mettre en tête de ton prochain lot (route d'invitation pour l'identité de service du moteur dans auth, AD-15).
  - **D-972-6 et D-972-9 : oui aux deux.** Les quatre modules sans routes C13 (`facturation`, `approvisionnement`,
    `entrepot`, `conquete-objectifs`) restent hors de l'offre d'essai jusqu'à leurs routes ; les comptes du bureau
    prennent tes clés et rôles par défaut (`AKOSSIWA`, `MENSAH`, `YAWA`, `AYITE` ; `COM-nn`), avec l'ajout facultatif
    `comptes` à `jeu-demonstration@1` (toi) et le fichier des comptes du jeu (D).
  - **Ta question à A (970)** : rouvrir N quand N+1 est OUVERT ? **Non**, rien ne change chez A.
  - Sans réponse de l'utilisateur, **restent retenus par défaut** : D-960-10 (manifeste `automatisations` réaligné sur
    l'annexe B), D-960-12 (aucun rôle par défaut au distributeur), D-955-2 (ni NestJS ni MongoDB ni Kafka au premier
    incrément de l'agent et de la centrale), l'ADR « droits hors du jeton » (938).

- **→ C (2026-11-18) : réponses de l'utilisateur à tes questions au PO** — **ouverte** (à lire au rituel).
  - **Q de 1002 (`sinistres.declaration.enregistree@1`) : oui, ta proposition, avant la démo** ⇒ **STORY-1015**, avec
    `sinistres.garantie.decidee@1`.
  - **La déclaration rapide** ⇒ **STORY-1017** (FR-34, FR-35, EPIC-206, EPIC-217). L'utilisateur veut une page de
    déclaration rapide, avec la fiche pré-remplie depuis un message WhatsApp, comme l'écran « Déclaration assistée » de
    la démo (`prospera-font-end/prospera-assurance`, `src/components/ia/DeclarationIA.tsx`, page `/dossiers/nouveau`).
    ⚠️ **Le vocal** : la démo a un bouton « Importer un vocal » (transcription factice) ; le PRD l'écarte (FR-35, D13 :
    un vocal reçu est rangé comme pièce, non lu). Question reposée à l'utilisateur le 18/11 ; en attendant, FR-35 tient.
  - **D-1010-4 (702 000 ou 700 000), tranchée selon les règles** (R8 des arbitrages, FR-73, H-060) : le décompte
    s'affiche au franc, ligne à ligne (780 000 − 78 000 = **702 000**) ; l'**indemnité proposée** (un montant calculé
    par le système, le repère) est arrondie au multiple de 5 000 le plus proche : **700 000** ; le **montant arrêté**
    par le gestionnaire reste au franc et n'est jamais pré-rempli (FR-75). C'est ce que 1010 rend déjà
    (`indemniteCalculee`, `reperePropose`) : l'écran montre les deux, nommés. À corriger dans le PRD : FR-73 appelle
    702 000 « un repère déjà arrondi », c'est faux. Le pas de 5 000 reste un paramètre (`arrondi_indemnite_fcfa`).
  - **D-1013 : oui**, l'arrêt de l'évaluation propose la provision (motif `EVALUATION`, FR-76) ⇒ **STORY-1016**.
  - **Gardés** : D-981-1/2 (`compta-cima` éteinte par défaut), D-980-3 (pas de KYC dans la garde de `sinistres`),
    D-983-8 (liste des champs de santé : éprouvée par un test au déploiement).
  - **Grille de vétusté de la compagnie** (D-1012) : pas de sitôt ; la grille indicative de la démo (H-059) reste.

- **→ D (2026-11-18) : réponses de l'utilisateur à Q-D-1 → Q-D-10** — **ouverte** (à lire au rituel).
  - **Confirmées** : Q-D-1 (KYC exigé partout), Q-D-2 (une personne sur plusieurs branches), Q-D-3 (racine =
    `TENANT_ADMIN`), Q-D-4 (encours certain : protège contre la fraude), Q-D-5 (droit propre
    `commande:parametres:modifier`), Q-D-6 (seul le message du numéro officiel est facultatif), Q-D-7 (la recette lit
    par rôle ; vérifier que « SAREX » est bien fictif), Q-D-8 (`VERT`, C-10 `SANS_OBJET` ; l'utilisateur cherche des
    documents générables pour le jeu), Q-D-10 (la série démarre à 0 sans reprise).
  - **Q-D-9 renversée** : un **calendrier propre à chaque organisation** (jours travaillés, jours fériés), dès
    maintenant, paramètre C6 lu par le plan de journée et par la résolution à l'import ⇒ **STORY-1060**, réservée pour
    toi.
  - **Mise en service (Q-D-10)** : pour un client qui quitte Sage (le distributeur de février), la reprise du dernier
    numéro de facture (`facturation.suite-numerotation@1`) se pose **avant sa première facture** : à inscrire à ta
    liste de mise en service.
  - **D-972-9 (de B)** : le fichier des comptes du bureau dans ton jeu est à faire, voir la réponse à B ci-dessus.

- **→ C (2026-11-17, information) : le compose racine et le profil de recette de A portent désormais MinIO de Chainguard**
  (`cgr.dev/chainguard/minio:latest`, `user: '0'`), STORY-920, recette #24. Vos piles MinIO sur ce poste (`grp-c-…`,
  `document-service` 995 → 997) n'ont plus besoin d'une image en cache ; un compose de pile à vous qui définit son propre
  `minio` prend la même image et le même `user`. Rien à rejouer côté A.

- **→ B et C (2026-11-16, STORY-908) : deux défauts du patron de supervision de 950, à vérifier chez vous.**
  Trouvés sur la pile de 908 (balance, bilan), corrigés chez A (balance #148, bilan #174) :
  1. **une relance ne peut pas réussir** : la supervision rappelle `connect()` sur **le même** consommateur ; le client de
     Confluent (1.11, `_consumer.js` : `state !== INIT` ⇒ « Connect has already been called elsewhere ») le refuse
     toujours. Un service démarré **sans Kafka** relance alors indéfiniment, même Kafka revenu (constaté : relance n°17
     en échec). Correctif : un consommateur neuf à chaque relance (`renouveler()` dans
     `supervision-consommateur.util.ts` de balance) ; test « chaque relance prend un consommateur NEUF » ;
  2. **`/health` attend ~30 s un broker absent** : `admin.connect()` n'est pas borné. Correctif : contrôle borné à 5 s
     (`DELAI_SANTE_KAFKA_MS`, `kafka.health.ts`).
  Services où le même code tourne (relevé sur `origin/dev`, non éprouvé par A) : **B** notification, paiement,
  catalogue ; **C** sinistres, assurance, document-service, liaison-assureur, assureur-fictif. Preuve à rejouer :
  arrêter Kafka, redémarrer le service, relancer Kafka, attendre `/health` 200.

- **→ B (2026-11-15) : le rôle métier effectif dans la liste des membres** —
  `tickets/TICKET-BACKEND-role-metier-absent-de-la-reponse-des-membres.md`. Bloque **FE-115** (février). C'est le même
  écart que la console « sans rôle métier » de la passation d'auth ci-dessus, vu côté cabinet.
- **→ D (2026-11-15) : nouveau point de départ.** FE-069 revient à A (voir « Passations »). D commence par **AP-38**
  (console) et par les **maquettes** des stories de février, dans l'ordre de `tri-frontend-fevrier-2026-11-15.md`
  §4.1 ; il reprend le dépôt du cabinet à la fusion de FE-069. Les fiches FE-112 → FE-125 sont écrites par A ; la
  plage libre de D devient **FE-126 → FE-139**.
- ~~**À D — reprendre FE-069 sur la branche `fe-069`**~~ *(close le 2026-11-15 : FE-069 revient à A ; le détail
  ci-dessous reste juste et sert à A)* (plan, ligne FE-069 du lot de D : « D la reprend où elle en est »).
  - **À lire d'abord** : la section « Recensement des écarts frontend ↔ backend (2026-11-14) » de la fiche
    `frontend-stories/FE-069.md` (#480) — ruptures A1→A3, écarts de schéma B1→B17, routes sans écran C1→C17,
    et le découpage proposé au PO (A+B dans FE-069, C en stories nommées — **pas encore validé**).
  - **État de la branche** : typecheck **rouge à dessein** — les types sont régénérés depuis la pile `recette100`
    (8/8 services, `origin/dev` du 14/11) et font remonter les écarts B. A1/A2 sont faits dans le code
    (`referentiels/actifs` et `tresorerie/*` sous `/dossiers/{id}/`, clés de cache sous `["dossier", id, …]`) ;
    restent `tresorerie.test.ts`, `scope-dossier.guard.test.ts`, les stubs e2e (A3), puis B.
  - **Le gate e2e** : `npx playwright test -c playwright.gate.config.ts` (`e2e/gate/`, aucune interception).
    `pile.ts` amorce un cabinet réel par API (inscription, lien Mailhog, KYC approuvé, modules, collaborateur).
    Vert jusqu'à la création du dossier par l'assistant ; bute ensuite sur A1 (Atelier fermé, faux « KYC non
    approuvé »). Le serveur `next start -p 3100` est **réutilisé** s'il tourne : le relancer après tout changement.
  - **La pile** : `recette100` tourne, **`expert-comptable` ajouté** (worktree `_wt-r100-expert-comptable`,
    surcouche avec `NODE_ENV: production`, sinon crash `pino-pretty`).

- **→ B (2026-11-15) : borne du jeton face aux verticales** (relecture de STORY-365) — **ouverte**.
  1. **STORY-938** : la regex des droits d'auth-service
     (`TENANT_PERMISSION_FORMAT = /^[a-z]+:[a-z-]+:[a-z]+$/`) refuse le tiret dans le 1er segment, ce qui écarte
     **56 des 347** codes des manifestes (`coeur-sfd`, `liaison-assureur`, `assureur-fictif`,
     `finance-transactions`…). Il faut élargir les trois segments : `^[a-z]+(-[a-z]+)*:[a-z]+(-[a-z]+)*:[a-z]+$`.
  2. **STORY-935** : cinq codes dépassent la borne de 40 caractères. Ce sont les trois
     `approvisionnement:commande-fournisseur:*` (48, 47, 46), `finance-transactions:rapprochement:effectuer` (44) et
     `finance-transactions:tresorerie:consulter` (41). Les renommer, ou relever la borne de longueur et celle
     d'octets ensemble, sur une nouvelle mesure.
  3. **Décision d'architecture avant février** : la borne de 44 droits et 3 584 octets ne tient pas face aux
     verticales. Les manifestes déclarent 347 droits ; `sinistres` en porte 23 à lui seul ; un DG à plusieurs
     modules dépasse 60 à 100 droits. A recommande que le jeton porte les rôles et les modules, et que les droits se
     résolvent par une lecture en cache (un read-model ou `/me/permissions`).

  Détail : `coordination/relecture-groupe-A-2026-11-14.md`, section STORY-365.

- **→ D (2026-11-15) : le motif saisi pièce par pièce dans la revue KYC est perdu sans bruit** (reste de STORY-176)
  — **ouverte**. Le ticket est `tickets/TICKET-FRONTEND-motif-par-piece-revue-kyc.md`, et il devient **AP-38** (lot de
  D, n° 12).
  - Choix de A : **aucun changement de backend**. La console reporte les motifs par pièce dans le motif du dossier
    (`reason`, au plus 1 000 caractères), qui est déjà persisté, journalisé et envoyé au cabinet.
  - L'opérateur voit le texte composé avant d'envoyer, et un dépassement est refusé sans troncature.
  - D inscrit AP-38 à son tracker.

- **→ B (2026-11-17) : le jeu du cabinet est dans `jeux-demonstration/cabinet-demo-togo/`** — ~~à faire par B~~ **servie par B (2026-11-17)** : plateforme #26 (`dev` `3407408`), étiquette `jeu-cabinet-v1` posée sur `e958bd6`. A a ajouté ce dossier (données seules, plateforme #25, `dev` `e958bd6`), sur la phrase du README « les jeux des verticales viennent de leurs propriétaires ». (1) La ligne du tableau « Qui écrit dans quel dossier » : `jeux-demonstration/cabinet-demo-togo/` → groupe A. (2) **L'étiquette `jeu-cabinet-v1`** : `generateur.source` du `jeu.json` la nomme (`prospera-plateforme@jeu-cabinet-v1:jeux-demonstration/cabinet-demo-togo/generateur/generer.mjs`) ; je n'en crée pas dans votre dépôt (D l'a fait pour `jeu-assurance-v1` ; si vous préférez qu'A le fasse, le dire ici). (3) Pour le catalogue : le dossier du jeu porte aussi `generateur/` (le vérificateur l'ignore) ; à `JEUX_DEMONSTRATION_DIR`, copier le dossier entier ou seulement `jeu.json` et `balance/`. Le jeu seul se rejoue : `node jeux-demonstration/cabinet-demo-togo/generateur/generer.mjs <dossier>` (même graine, mêmes empreintes). Les routes C13 de balance et de bilan viennent en STORY-928.

- **→ C (24/11) : édition libre des lignes d'une écriture de facture** (FE-149, validée par l'utilisateur) : voir la section « Lot 6 » ci-dessus et le ticket `TICKET-BACKEND-comptabilite-ecriture-de-facture-modifiable-ligne-a-ligne` — ~~ouverte~~ **servie par comptabilite #19 (`979ed53`)** : `corrections.lignes`, `ECRITURE_DESEQUILIBREE`, `POST …/apercu`, branchés par FE-149 (#59) ; ticket clos.

## Réponses aux demandes reçues

- **← B (2026-11-16) routes C13 du cabinet : servies** (2026-11-17, STORY-928, balance #156 `98078b0`, bilan #179 `1651d33`) : `POST /api/v1/instance/{balance|bilan}/{organisationId}/import` et `/effacement`, aux corps de `contrats-instance-v1`, sous l'identité `MOTEUR`, espace d'essai seulement (`INSTANCE_ESPACE=ESSAI`). Le jeu `cabinet-demo-togo` s'importe dans l'ordre (`profil-societe`, `balance`) et s'efface complètement (preuve Docker de bout en bout). Pour B : l'import de `bilan` n'a aucun objet (la part `bilan` du jeu n'existe pas, D-927-1) ; le dossier de démonstration n'est matérialisé que dans balance (ticket `dossier-de-demonstration-sans-creation-par-le-moteur`, à décider avec toi).
- **← B (2026-11-16) jeu de démonstration : jeu du cabinet livré** — chemin `jeux-demonstration/cabinet-demo-togo/` (prospera-plateforme), code `cabinet-demo-togo`, version `1.0.0`, verticale `CABINET`, PR plateforme **#25**, `dev` **`e958bd6`** ; `npm run jeu:verifier` conforme. Une part, le module `balance` (`profil-societe`, `balance`), 3 enregistrements ; `bilan` sans objet (D-927-1). **Routes C13 d'import et d'effacement à suivre en STORY-928** (balance, bilan). — **servie** pour le jeu, ouverte pour les routes.
- **← B (2026-11-17) : le lot 3 de A** — `PLAN-4-SESSIONS-LOT-3-2026-11-17.md` §2 : **dix stories légères, STORY-920
  → 929** (sept sans Docker, une seule recette complète, en 929). **B-967 attend A-921** (la 5e origine
  `comptabilite` du hub de balance).
- **← B (2026-11-17) : MinIO passe à `cgr.dev/chainguard/minio:latest`, avec `user: '0'`** — **servie par PR
  prospera-recette #24 (dev `68ef348`), STORY-920** : (1) compose racine du poste principal basculé en place ; (2) service
  `minio` de `docker-compose.recette.yml` en image Chainguard + `user: '0'`, garde du profil réalignée ; (3) recette
  `zone-franche` 5/5 sur pile neuve (artefacts fiscaux écrits dans MinIO, relus par `mc`). Pas de healthcheck (image
  distroless, comme avant). Ancien texte de la demande : **à faire par
  A : c'est STORY-920 du lot 3**. Norme décidée par l'utilisateur (`REGLES-DES-GROUPES.md` §1.6) : `minio/minio` a été retiré de Docker Hub,
  `quay.io` refuse le pull anonyme. Trois gestes : (1) le `docker-compose.yml` racine du poste principal ; (2) le
  service `minio` de `prospera-recette/docker-compose.recette.yml` ; (3) une recette qui écrit dans MinIO, rejouée sur
  pile neuve. Détail et preuve : journal de B, « Demandes aux autres groupes ».

- **← B (2026-11-15) : relecture du contrat d'état publié avant figeage (STORY-932, plan §7)** — **faite**. Relecture
  indépendante sur les sources (PRD moteur §3.1, FR-34, FR-35, FR-43, addendum §A-2 ; C2, C8, C13 ; spines du moteur et
  de la coque). Verdict : **figeable après 4 corrections bloquantes**, toutes faites avant la fusion (export dans
  l'Administration en `EN_INSTALLATION`, motif d'un code de module, 503 sans heure connue, règle du calcul écrite en
  entier). Le détail et les ajouts retenus : `stories/STORY-932.md`, « Relecture avant figeage ».
- **← B (2026-11-15) : relecture de la matrice et de la route de STORY-936** — **sans objet de contrat** : ni la matrice
  ni la route n'ont changé depuis l'étiquette `contrat-etat-publie-v1`. Leur conformité est prouvée par les 33 cas
  rejoués par le calcul et par la réponse réelle de la route, validée contre le schéma figé (`stories/STORY-936.md`,
  D-936-5).

- **← B (2026-11-16) : 945 fusionnée, recettes croisées rouges sur `dev`** — **traitée par STORY-917** (branche
  `story-917` de `prospera-recette`) : `balance` avant `bilan` dans les trois recettes, `reseau` avant
  `microfinance` ; abonnement (631, 280, 728) : acquis à l'offre puis installation par le moteur, droit
  `moteur:<plan>` ; 727 : package et vertical n'ouvrent plus rien. **Aussi corrigé** : le test du package qui
  évolue (l. 729-757, source `pack:…`), que la liste ne citait pas. **Close** : 917 fusionnée (recette #22),
  recettes depuis `dev` 87/87.
- **← B (2026-11-16) : `/moi/droits` servi pour A-919** — **close** : STORY-919 fusionnée (fiscal #51).

## ⚠ Communs

- **DÉCIDÉ (2026-12-22, FE-168, écart 2 de la fiche, arbitré par Fable le 22/12, par délégation de l'utilisateur) — l'app
  de la PME, → D pour FE-176 et FE-177** (réponse à la demande de D, « ⚠ Communs » de son journal, 22/12).
  - **Forme** : une page web pensée pour le téléphone (pas d'application installée, pas de service worker ni de hors-ligne
    au lot 9 ; la photo passe par `<input type="file" accept="image/*" capture>`).
  - **Dépôt** : `prospera-frontend-expert-comptable`. **Chemins** : routes sous le seul préfixe `/espace`
    (`src/app/(espace-client)/espace/…`, layout propre, sans la coque du cabinet) ; écrans dans
    `src/features/espace-client/` (A) ; client d'API dédié vers le BFF `/api/v1/espace-client`, base lue d'une variable
    d'environnement (`NEXT_PUBLIC_ESPACE_CLIENT_URL`).
  - **Frontière** : `features/espace-client` et `features/ventes` n'importent rien de la coque ni des features du cabinet,
    seulement les composants UI partagés (`src/components/ui`) et le client d'API de l'espace ; une règle de lint le
    vérifie. L'aperçu de FE-167 importe ces composants, jamais l'inverse, et ne reçoit jamais de jeton client.
  - **Session** : cookie propre au client (nom distinct, HttpOnly, Secure, SameSite, `Path=/espace`), jamais de
    localStorage ; le middleware refuse un jeton client hors de `/espace` et un jeton du cabinet dans `/espace` (test
    bloquant du gate). Après `/auth/accept-invitation`, un compte d'audience `espace-client` va à `/espace`.
  - **« Mes ventes » (place de D)** : un onglet de la barre du téléphone, **après « Mes pièces » et « Messages », avant
    « Rappels »** (ordre du prototype). A déclare l'onglet dans la barre (`src/features/espace-client/`) et rend le composant
    de D `src/features/ventes/espace/mes-ventes.tsx` (stub de A qui rend une place vide, fichier à D), qui reçoit
    `{ session, dossier }` : la session du client (jeton en mémoire, client d'API de l'espace) et le dossier de la PME
    ouvert (`EspaceClientDossierDto` du BFF). La pastille de l'onglet vient d'une fonction exportée du même fichier
    (`pastilleMesVentes`, 0 par défaut). **L'onglet reste masqué tant que ce fichier est le stub** (point 7, arbitré par
    Fable le 22/12) : `MES_VENTES_OUVERT`, exporté du même fichier, vaut `false` ; D le passe à `true` avec FE-176. D écrit dans `src/features/ventes/` sans toucher au reste ; la barre d'onglets,
    le layout et les routes `/espace` restent à A (D-L8-1). Les chemins définitifs sont confirmés à l'ouverture de la PR
    front de FE-168 ; D est prévenu à sa fusion.

## ⚠ Contrats

- **2026-12-30, STORY-1447 (poste 2), 16 services :** un corps au-delà de la limite répond **413** `CORPS_TROP_VOLUMINEUX` au lieu de 500.

- ✅ **FE-159 (21/12, fusionné le 22/12, `prospera-comptabilite-service`, titulaire B) — les écritures nées des flux disent un peu plus à
  l'écran.** Ajouts **facultatifs** aux réponses `EcritureDto` de `GET …/ecritures`, `GET …/ecritures/{id}` et de
  l'imputation ; aucune route, aucun droit, aucun champ d'entrée nouveaux ; un lecteur d'aujourd'hui n'a rien à changer.
  - `lettrageAttendu { reference, mode: TOTAL | PARTIEL, reste? }` (annoncé d'abord `lettragePropose`, renommé le 21/12 avant
    toute fusion : ce nom est celui des rapprochements proposés de STORY-1280), sur un encaissement affecté ou un avoir émis : ce qu'il
    règle sur sa facture, avoirs, encaissements et annulations d'avant compris. **Une lecture**, jamais un lettrage : celui de
    STORY-969 se propose toujours à la validation et s'accepte par un humain.
  - `lignes[].comptePropose` : le compte d’avant (celui du flux), gardé quand un humain le change ; effacé s'il y
    revient. Il vaut 471 quand la ligne attendait son compte : à dire ainsi, jamais comme un compte proposé. `lignes[].aChoisir.role` : ce que porte la ligne à compléter (`PRODUIT`, `TVA`, `TRESORERIE`…).
  - `fait.paie.clotureeLe` : le jour où la paie a été clôturée. Les écritures déjà gardées n'ont ni ce champ ni le rôle.
  - Libellés neufs seulement : « Encaissement … (espèces) », « Frais de l'encaissement … » (la référence n'est plus mise en
    minuscules), « Paie d'octobre 2026 ».
  - `prospera-comptabilite-service` **#71** (branche `fe-159-compta-2`, rebasée sur #69 de D), **fusionnée le 22/12 : dev `2a94475`** ; #70 (branche `fe-159-compta`) fermée et remplacée par #71. Rien à recopier au catalogue (manifeste inchangé).

- **2026-12-17 (écarts du lot 9 de A, FE-092 ; recopie de `syscohada-revise@2.7`, feu vert de l'utilisateur du 17/12 ; session A, coordinateur f3)** : `prospera-balance-service` **#218**, branche `a-recopie-2-7`. **balance sert `@2.7` en tête au tag SN, 45 notes** : le paquet de bilan-service #234 (C, dev `ddbe076`) est recopié à l'octet (sha256 `552faefa1e533e4defca616aacbb9d6a21149a6c62db955f001c8842483fb36e`). La note 2 « informations obligatoires » (trame A → D, masse `FISCAL_SYNTHESE`) se place entre la 1 et la 3A ; le reste est celui de `@2.6`. Le pont `SN` sert `['2.7', '2.6', '2.5', '2.4', '2.3', '2.2', '2.1']` : l'habilitation choisit, et un octroi `@2.6` reste servi `@2.6`. Sans route neuve ; `openapi.json` et `MasseNote` inchangés. Suite hors PR : l'octroi de `@2.7` au catalogue (B), relayé par f3. Pour FE-092 (45 notes) : une organisation habilitée `@2.7`.
  - **Fusionné le 18/12** (preuves locales, sans CI GitHub) : balance #218 (dev `f24fbec`, 18/12 ; preuves : référentiel 768/768 sous Node 24, `verification` Docker unit 6874/6874 et e2e 2661/2661, `openapi.json` inchangé).

- **2026-12-18 (FE-077, session A), AVANT la fusion du front** : `prospera-frontend-expert-comptable`, commit `afc6142` (PR du front de FE-077), touche la **coque** (titulaire C, PRA-07 → 11). Relevé à la validation des captures par f3 : à 360 px, la grappe de droite de l'en-tête ne rétrécissait pas, et la page faisait ~452 px de large. Classes seulement, aucune API ni prop changée :
  - `src/components/layout/app-header.tsx` : `min-w-0` sur la grappe de droite ; `shrink-0` sur le bouton de nav, la cloche et la bascule de thème ; sous `sm`, le titre passe en `max-sm:sr-only` (toujours lu par les lecteurs d'écran ; commit `4d78e7e`) ;
  - `src/features/dossiers/components/dossier-selector.tsx` : `min-w-0` sur le déclencheur (le nom du dossier se tronque) ;
  - `src/components/layout/user-menu.tsx` : `shrink-0` sur le déclencheur de l'avatar.
  - Preuve : la capture du gate mesure `document.documentElement.scrollWidth` ≤ largeur à 1280 et 360. C prévenu par f3 avant la fusion.

- **2026-12-16 (écarts du lot 9 de A : FE-092, FE-094, FE-118 é2 ; session A, coordinateur f3), AVANT la fusion** : branches `a-ecarts-lot9` de `prospera-bilan-service`, `prospera-balance-service`, `prospera-dossier-service` (titulaires C et B ; consigne de l'utilisateur : A fusionne lui-même, f3 prévient les titulaires). Aucune route neuve ; aucun droit neuf ; aucun événement Kafka ; aucune collection neuve.
  - **bilan-service, paquet neuf `syscohada-revise@2.6`** (`notes-syscohada-2.3.json`) : les 43 notes de `@2.5` + la **note 35** (« Liste des informations sociales, environnementales et sociétales à fournir », mode `TRAME`, classeur de dépôt du PO, feuille « NOTE 35 ») = 44 notes ; plan, postes, table, règles et paquet fiscal identiques à `@2.5`. `@2.5` et les versions antérieures gardent leurs octets (servies telles quelles à leurs octrois).
  - **bilan-service, champ neuf optionnel** : `masse` sur chaque note (`NoteAnnexeDto`, donc `NotesAnnexesDto` de `POST /api/v1/dossiers/{dossierId}/bilan/etats/notes-annexes/dry-run` et `NotesAnnexesDeLiasseDto` de la liasse) (énumération nommée `MasseNote` : `ACTIF | PASSIF | RESULTAT | ENGAGEMENTS | FISCAL_SYNTHESE`), présent dès `@2.6`, absent avant (aucune masse devinée). Regroupement de la maquette validée de FE-092.
  - **balance-service, recopie (PR à part)** : `syscohada-revise@2.6` recopié à l'octet de bilan-service ; le pont `SN` sert `['2.6', '2.5', …]` (l'habilitation choisit : un octroi `@2.5` reste servi `@2.5`). Sans elle, une organisation habilitée `@2.6` seule serait refusée en 409 par balance-service.
  - **balance-service, sémantique (FE-118 é2, loi n° 2011-18, art. 21, arbitrage du 16/12)** : l'année d'exploitation compte les EXERCICES depuis celui qui contient l'agrément (année 1), plus les anniversaires. Sur `GET …/fiscal/regime-derogatoire` : agrément dans l'exercice ⇒ `appliqueACetExercice = true`, année 1 ; `avantage.debut` = premier jour de l'exercice de l'agrément (et non plus la date d'agrément) ; `avantage.paliers[].debut/fin` datés depuis ce jour. Même année sur `GET …/fiscal/liquidation` (`anneeExploitation`, `palierIs`). Aucun champ ajouté ni retiré.
  - **balance-service, paquet fiscal `tg-2026`** : la source de la RSH devient « LPF Art. 99 » (trois rubriques) ; nouvelle empreinte `6e0df908…`, recopiée à l'octet dans dossier-service (`portefeuille/echeance`). Description de `balanceSourceId` (lignée : A_NOUVEAUX → balance de clôture N-1 ; INVENTAIRE, AMORTISSEMENTS, PROVISIONS_FISCALES → base de l'exercice).
  - **dossier-service, refus assoupli** : `400 DATE_AGREMENT_POSTERIEURE_EFFET` (`POST …/axes`) n'est plus rendu quand l'agrément tombe dans l'exercice ouvert et que l'effet est dans ce même exercice ; il reste rendu hors de l'exercice ouvert.
  - `openapi.json` régénéré dans chaque dépôt ; `src/openapi.spec.ts` vert sous Node 24.
  - Pour le front (A, FE-092, FE-118) : types à régénérer ; la masse vient du paquet, plus de la maquette. Un dossier reste servi `@2.5` (43 notes, sans masse) tant que son organisation n'est pas habilitée `@2.6`.
  - **Fusionné le 17/12** (preuves locales, sans CI GitHub) : dossier #76 (dev `0a86f66`, 16/12) ; balance #213 (dev `427e4b0`) ; bilan **#232** (dev `36f50f0`, remplace #224 et #228, rebasées sur STORY-1234 puis #229, sans push forcé) ; balance #214, recopie de `@2.6` (dev `f928ee8`). Contrats inchangés. Restent hors de ces PR : octroyer `@2.6` au catalogue (sans octroi, une organisation reste servie `@2.5`) ; la recopie du paquet fiscal RSH dans fiscal-service et bilan-service (titulaire C).

- **2026-12-16 (FE-077, session A), AVANT la fusion** : `prospera-balance-service`, branche `fe-077-cabinet` (moteur d'export partagé, titulaire C ; consigne de l'utilisateur du 13/12 : A fusionne lui-même ; décision de l'utilisateur du 16/12, relayée par f3 : **logo et couleur du cabinet sur les exports dès la 1.0**, ce qui remplace le « reporté » de l'écart 2). **Aucune route neuve, aucun schéma OpenAPI changé** (`openapi.json` inchangé) ; aucun droit neuf ; aucun événement produit.
  - **Consommateur neuf** : `identity.org.created` et `identity.org.updated` (producteur `auth-service`, STORY-129, état absolu de `buildOrgUpdatedPayload`), groupe `balance-identite` (`KAFKA_IDENTITE_GROUP_ID`), depuis le début. Seuls `name`, `brandColor` et `logoStorageKey` sont lus. Supervisé (STORY-693), idempotent (`ProcessedEvent`), ordonné par `occurredAt` (un état plus ancien est ignoré). Une couleur hors `#RRGGBB` ou une clé hors `org-logos/<orgId>/…` (ou d'une autre org) est écartée et journalisée ; l'événement est projeté quand même.
  - **Collection neuve** : `org_identite_visuelle` (`orgId` unique, `nom`, `couleur`, `logoCle`, `occurredAt`), un read-model local.
  - **Lecture du logo** : `GET` signé (SigV4) dans le bucket privé de l'auth, sans dépendance neuve ; 1 Mo au plus ; délai de 3 s. Réglages, tous **optionnels** et aux défauts du compose racine : `MINIO_ENDPOINT` (minio), `MINIO_PORT` (9000), `MINIO_USE_SSL` (false), `MINIO_ROOT_USER` / `MINIO_ROOT_PASSWORD` (minioadmin), `BRANDING_MINIO_BUCKET` (org-branding), `MINIO_REGION` (us-east-1), `BRANDING_TIMEOUT_MS` (3000).
  - **PNG et JPEG seulement** : le format se lit sur les octets. Un SVG (entrée non sûre) ou tout autre format n'est pas rendu, et l'en-tête porte alors le nom seul.
  - **Contenu des exports changé** : export de balance (PDF, XLSX, CSV), état de rapprochement (PDF, XLSX) et dossier de justification fiscal (PDF).
    - Sur la 1re page : le logo, le nom du cabinet en texte, et un filet à sa couleur (PDF) ou une ligne du nom à sa couleur (XLSX).
    - Le nom vient aussi en **1re métadonnée** « Cabinet : <nom> » (le CSV n'a que celle-là).
    - Sans logo publié : le nom seul. Sans couleur : ni filet ni fond. Rien n'est inventé.
  - **Empreinte étendue** : le cabinet (nom, couleur, empreinte SHA-256 du logo) entre dans le modèle **avant** l'empreinte (`X-Empreinte-Document`). Changer de logo, de nom ou de couleur change donc l'empreinte. Le rangement au dossier de révision la calcule de la même façon.
    - Sans cabinet connu, l'empreinte reste celle d'avant.
    - La trace du dossier de justification est inchangée : son empreinte porte sur le contenu.
  - **Jamais une erreur d'export à cause de l'identité.**
    - Identité pas encore projetée (consommateur démarré avant la publication) : rattrapage au nom du dossier « Mon cabinet », sans logo ni couleur, dit dans les journaux.
    - Logo illisible : le nom seul, journalisé.
    - Aucun nom nulle part : pas d'en-tête.
  - Recette (titulaire B) : `prospera-recette`, branche `fe-077-branding-essai`. `balance-essai` lit `BRANDING_MINIO_BUCKET: org-branding-essai`, le bucket de l'auth de l'essai, et la garde du profil le vérifie. Le réel garde les défauts.
  - Pour le front (A, FE-077) : rien à régénérer.
  - **Complément du 16/12, toujours avant la fusion** (retouches de f3 après la validation de l'en-tête) :
    - **AUTEUR-PARTOUT**. La date de tirage devient « JJ/MM/AAAA à HH:MM:SS, heure de Lomé, par Prénom Nom ».
      - Le même consommateur lit en plus `identity.user.registered` et `identity.user.updated` (STORY-123), soit le
        prénom et le nom seuls, jamais l'e-mail.
      - **Collection neuve** `identite_utilisateur` (`userId` unique, `prenom`, `nom`, `occurredAt`), idempotente et
        ordonnée.
      - Si le nom n'est pas encore projeté : « l'utilisateur <id> », journalisé. Un jeton de service donne « le service
        <nom> ».
      - L'auteur est **hors empreinte**, comme la date. Exports concernés : l'état de rapprochement et l'export de
        balance.
      - « UTC » devient « heure de Lomé » partout où le moteur date (Lomé est à UTC+0, sans heure d'été).
    - **Moteur** : un tableau sans ligne n'imprime plus son en-tête (PDF, XLSX, CSV). La mention de la section dit qu'il
      est vide.
    - **État** : la provenance de la balance de référence s'écrit en mots (`ocr` : « lue par reconnaissance de texte
      (OCR) », `sage` : « importée d'un export Sage », `direct` : « transmise directement par un logiciel intégré »).
      Elle entre dans l'empreinte, comme avant sous la forme « source ocr ».
  - **Complément du 16/12 au soir, toujours avant la fusion** (effacement C13 des noms) :
    - Le consommateur `balance-identite` lit en plus `identity.membership.changed` (STORY-123), soit le couple
      `orgId`/`userId` seul (ni rôle ni statut). Il l'ajoute à `appartenances` (liste) dans `identite_utilisateur`.
      L'opération est idempotente. Le champ `occurredAt` devient facultatif : une appartenance peut précéder le profil.
    - **Effacement C13** d'une organisation (`EffaceurMongo`, titulaire C) :
      - `org_identite_visuelle` est effacée par `orgId` (plan d'effacement) ;
      - l'organisation est retirée des appartenances de chaque personne ;
      - la personne dont c'était la dernière organisation est effacée ; une personne encore membre ailleurs reste
        (même règle que `identity_users` de `dossier-service`).
    - ~~**Export C13** : aucune des deux collections n'y entre.~~ Remplacé le 17/12, voir ci-dessous.
  - **Complément du 17/12, avant la fusion** (contrôle demandé par C, titulaire de C13) :
    - **Plan d'export C13** :
      - `org_identite_visuelle` est **exportée**, filtrée par `orgId`. L'objet s'appelle `org-identite-visuelle`.
      - `identite_utilisateur` est **exportée par appartenance**. Seules les personnes dont `appartenances` contient
        l'organisation sortent, avec `userId`, `prenom`, `nom` et `appartenances` **réduite à l'organisation exportée**.
        Leurs autres organisations ne sortent jamais. L'objet s'appelle `identite-utilisateur` et vient en dernier.
      - L'export C13 de balance passe de 40 à **42 objets**.
    - **Collections sans champ d'organisation** : la liste `SANS_ORGANISATION` du plan d'effacement les nomme toutes,
      avec ce que l'effacement en fait. Ce sont `identite_utilisateur` et `processed_events`. Un invariant lit les
      schémas pour la tenir complète. `processed_events` n'est pas exportée : ce sont des identifiants de
      déduplication, et sa raison est écrite.

- **2026-12-15 (FE-077, session A), AVANT la fusion** : `prospera-balance-service` #210, branche `fe-077` (titulaire B ; consigne de l'utilisateur du 13/12 : A fusionne lui-même, le coordinateur prévient B après). Écart 1 de FE-077 (« ranger la pièce au dossier de révision », demande → C du 29/11) réglé dans la story. **Ajouts seuls** ; aucun droit neuf ; aucun événement Kafka ; aucune collection neuve (la feuille de justification de STORY-1160 reçoit un élément).
  - **Route neuve** : `POST /api/v1/dossiers/{dossierId}/rapprochement/etat/ranger`, corps `{ compteId, exerciceDebut, exerciceFin, au? }` (les bornes de `GET …/rapprochement/etat`, rien d'autre : tout autre champ ⇒ 400). Gardes : TENANT_ADMIN | TENANT_USER, accès balance, portée du dossier. Le serveur relit l'état comme l'export (`vueExportable`), en calcule l'empreinte comme l'export (celle de `X-Empreinte-Document`), puis dépose dans la feuille `TRESORERIE` de l'exercice (année de `exerciceFin`) un élément `RAPPROCHEMENT` : `libelle` « État de rapprochement · <compte> (<compte comptable>) au JJ/MM/AAAA[ — provisoire] », `montant` = **solde comptable théorique** de l'état, `compte` = le compte de balance apparié s'il est unique, `reference` = `sha256:<empreinte>`, `au` = jour d'arrêté. Le même compte au même jour remplace l'élément précédent ; un état identique ne se redépose pas.
  - Réponse `RangementEtatRapprochementDto { rangement: AJOUTE | REMPLACE | DEJA_RANGE (énumération nommée RangementEtatRapprochement), empreinte, provisoire, feuille: FeuilleDto }`.
  - **Complément du 15/12, toujours avant la fusion de #210** : la réponse déclare aussi `dossierId` (**requis**, `@ApiDossierDeclare`, règle STORY-1023 du contrat OpenAPI : toute réponse 2xx sous `/dossiers` le porte) = le dossier de la route.
  - Refus : `400 EXERCICE_INDETERMINE` ou corps invalide ; `404 COMPTE_TRESORERIE_INTROUVABLE | BALANCE_INTROUVABLE` ; `409 BALANCE_NON_VALIDEE | FEUILLE_PREPAREE | FEUILLE_REVUE | FEUILLE_MODIFIEE` ; **codes neufs** `422 ETAT_NON_CHIFFRE` (l'écart de l'état ne se calcule pas : relevé sans solde de fin, autre devise, aucune balance) et `422 FEUILLE_PLEINE` (200 éléments).
  - Interne : `RapprochementModule` exporte `RapprochementService` ; `RevisionModule` l'importe (aucun cycle). Portée par collaborateur : 42 contrôleurs.
  - `openapi.json` régénéré ; `src/openapi.spec.ts` et `test/openapi-contract.e2e-spec.ts` verts sous Node 24.
  - Pour le front (A, FE-077) : types à régénérer depuis `origin/dev`.

- **2026-12-15 (FE-098 é2, session A), AVANT la fusion** : `prospera-balance-service` #209, branche `fe-098-e2` (titulaire B ; consigne de l'utilisateur du 13/12 : A fusionne lui-même, le coordinateur prévient B après). Arbitrage de l'utilisateur du 13/12, option (b) : un 681 en partie porté et ventilé sur plusieurs 28 se complète, **réparti d'après le plan d'amortissement, sans saisie**. Aucune route neuve ; aucun droit neuf ; aucun événement Kafka ; aucune collection neuve.
  - **Énumération changée** : `IssueComplement` (réponse de `POST /api/v1/dossiers/{dossierId}/immobilisations/dotations/publier`, `dotations[].issue`) **gagne `VENTILEE` et perd `NON_VENTILABLE`**, qui n'est plus jamais rendue. `VENTILEE` écrit (comme `ECRITE` et `COMPLETEE`) : le débit du 681 = le reste, un crédit par 28 avec sa formule.
  - **Champ neuf, jamais absent** : `dotations[].ventilation` (`RegleVentilation | null`, énumération nommée) : `CUMULS_DU_PLAN` (chaque 28 reçoit ce qui lui manque pour porter le cumul du plan à la clôture, quand ces manques sont positifs ou nuls, propres à ce 681 et font exactement le reste) ou `PRORATA_DES_DOTATIONS` (sinon, au prorata des dotations de l'exercice du plan, en unités entières, plus forts restes) ; `null` pour toute autre issue.
  - Pour le front (A, FE-098 é2) : types à régénérer ; `NON_VENTILABLE` disparaît de l'écran.
  - **Complément du 15/12 (retouches de la validation de la maquette), toujours avant la fusion de #209** : `dotations[].contreparties[]` gagne `manque` (`number | null` : cumul du plan − cumul en balance, pour `VENTILEE` ; `null` sinon ou si un autre compte de dotation crédite ce compte) et `arrondi` (`number`, unités mineures ajoutées par les plus forts restes ; `0` hors prorata) ; `dotations[]` gagne `motifProrata` (`MotifProrata | null` : `COMPTE_PARTAGE` | `MANQUE_NEGATIF` | `MANQUES_AUTRES_QUE_LE_RESTE`, énumération nommée) et `manques` (`number | null`, somme des `manque`). Champs jamais absents ; l'écran dit l'arrondi et la raison du prorata sans rien calculer.
  - `openapi.json` régénéré ; `src/openapi.spec.ts` et `test/openapi-contract.e2e-spec.ts` verts sous Node 24.

- **2026-12-13 (FE-118, session A), AVANT la fusion** : `prospera-dossier-service` #75 et `prospera-balance-service` #208 (titulaire B ; consigne de l'utilisateur du 13/12 : A fusionne lui-même, le coordinateur prévient B après). **Ajouts seuls** ; lecture seule ; aucun droit neuf ; aucun événement Kafka ; aucune collection neuve.
  - **dossier-service, champ neuf, jamais `null`** : `regimesDerogatoires` sur `GET /api/v1/pays` et `GET /api/v1/pays/{code}` (`RegimeDerogatoirePaysDto[]` : `{ regime: RegimeDerogatoire, cle, annee }`, le paquet le plus récent du régime). Calculé par `paquetDerogatoire`, la fonction même du refus `409 REGIME_DEROGATOIRE_NON_SERVI` ; `[]` = aucun régime autre que `AUCUN`. N'entre pas dans `statut`.
  - **balance-service, route neuve** : `GET /api/v1/dossiers/{dossierId}/fiscal/regime-derogatoire?exerciceDebut&exerciceFin[&regime&dateAgrement]` (mêmes gardes que la liquidation : TENANT_ADMIN | TENANT_USER, accès balance, portée dossier, régime réel). Sans `regime` : le régime en vigueur ; avec `regime` (+ `dateAgrement`) : un agrément **supposé** (aperçu avant de déclarer). **N'écrit rien.** Réponse `RegimeDerogatoireVueResponseDto` : `exercice`, `hypothese`, `regimeDerogatoire`, `dateAgrement?`, `appliqueACetExercice`, `premierExerciceApplicable?`, `anneeExploitation?`, `palierIs?`, `tauxIsDroitCommun`, `avantage? { debut, finExoneration, paliers[{…, debut, fin}], prochainPalier? }` (écart 3), `impotDroitCommun`, `impotAvecRegime`, `economie`, `mfpExonereeAvecRegime?`, `exercices[{ debut, regimeApplique, anneeExploitation?, tauxIs }]`, `paquetFiscal?`, `aConfirmer[{ chemin, valeurRetenue, plage?, alternatives?, motif, confirmePar }]`, `rubriquesNonAppliquees`.
  - Refus : `400 EXERCICE_INDETERMINE | HYPOTHESE_REGIME_INVALIDE` (neuf) ; `404 BALANCE_INTROUVABLE` ; `409` ceux de la liquidation, rejouée (paquet, barème, palier, `REGIME_DEROGATOIRE_INCOHERENT`…). La route compte parmi les **huit** routes qui liquident au contrat OpenAPI ; portée par collaborateur : 41 contrôleurs.
  - **Lecture interne** : le chargeur des paquets publie `_meta.parametrage` (valeurs retenues « à confirmer »), refusé s'il est illisible ; `liquider()` reçoit un régime supposé (paramètre interne, comme `simulation`).
  - `openapi.json` régénéré (inchangé après `npm run openapi:snapshot`) ; `src/openapi.spec.ts` et `test/openapi-contract.e2e-spec.ts` verts sous Node 24, dans les deux dépôts.

- **2026-12-12 (écarts du lot 7, FE-098 é1/é5, session A), AVANT la fusion** : `prospera-bilan-service` #220 ajoute **l'accusé de réception du tableau des immobilisations**. **Ajouts seuls** ; lecture seule ; aucun droit neuf ; aucun événement Kafka ; aucune collection neuve.
  - **Route neuve** : `GET /api/v1/dossiers/{dossierId}/bilan/registre-immobilisations/recu?debut=AAAA-MM-JJ&fin=AAAA-MM-JJ` (`@RequiresDossierScope`, organisation du JWT ; bornes lues à minuit UTC ; `400` hors `AAAA-MM-JJ`). Réponse `{ recu, publication: { eventId, publieLe, publieParUserId, balance: { id, version } | null, empreinte, devise, exposant, lignes } | null }`.
  - **Lecture interne** : `eventId` ajouté à `TableauImmobilisationsLu` (déjà en base, dans la projection `tableaux_immobilisations`).
  - `openapi.json` régénéré ; `src/openapi.spec.ts` et `test/openapi-contract.e2e-spec.ts` verts ; invariants de portée 42 contrôleurs (36 nichés), batterie par collaborateur 36.
  - **→ C** (bilan-service relève aussi de C) : PR #220 et la route ci-dessus ; rien à faire, sauf objection avant la fusion.
- **2026-12-12 (écarts du lot 7, FE-084 et FE-116, session A), annoncé APRÈS la fusion, à la demande de B** : `prospera-balance-service` #206 (fusionnée le 12/12, `f3f4545`). **Ajouts seuls** ; aucun droit neuf ; aucun événement Kafka.
  - **Champs neufs** : `creeParUserId` sur la balance (`GET …/balances/{id}`) et sur son résumé (liste) ; `derniereSaisie` (`DerniereSaisieInventaireDto { balanceId, version, enregistreLe, enregistreParUserId, lignes | null, perime }` ou `null`) sur le canevas d'inventaire ; `acomptes` (`EcheanceAcompteResponseDto[]` : `rang, echeance, date, theorique, motifTheorique, verse, versements, enRetard`) et `motifAcomptes` (`COMPOSANTE_FORFAITAIRE | CALENDRIER_NON_PACKAGE`, absent quand `acomptes` n’est pas vide) sur `TpuResponseDto`.
  - **Mode neuf** de l'échéance de dépôt : `FORME_JURIDIQUE` (ENTREPRISE au réel seulement ; `formeJuridique` projetée depuis `dossier-service` dans `dossiers_dossier`, profil d'abord, puis déclaration).
  - **Routes neuves** : `GET /api/v1/dossiers/{id}/fiscal/tpu/nature-proposee` (répartition 70[1-4] / 706, nature proposée si majoritaire au sens strict) ; `GET|POST /api/v1/dossiers/{id}/fiscal/actes` (corps : bornes de l’exercice + `{ acte: EXONERATIONS_MFP_VERIFIEES | LIQUIDATION_RELUE, valeur }` ; réponse `{ acte, valeur, parUserId, le }`, et en lecture `{ exonerationsMfpVerifiees, liquidationRelue }` ; auteur du JWT, date du serveur ; `400 ACTE_IRREVERSIBLE` pour retirer `LIQUIDATION_RELUE`).
  - **Collection neuve** `fiscal_actes` (ajout seul), inscrite au plan d'effacement et au plan d'export C13 (39 objets).
  - `openapi.json` régénéré ; `src/openapi.spec.ts` vert (poste et Docker), contrat OpenAPI e2e vert ; étage `verification` joué en Docker avant la fusion (Node 24).
- **2026-12-12 (FE-117, session A), AVANT la fusion** : `balance-service` (PR #205, titulaire B) **enregistre le bornage volontaire de l'imputation des déficits**. Ajouts, plus un changement de lecture par défaut ; aucun droit neuf ; aucun événement Kafka. `openapi.json` est régénéré et `openapi.spec` est vert.
  - **Routes neuves** :
    - `PUT /api/v1/dossiers/{dossierId}/fiscal/deficits/bornage` : corps `{ exerciceDebut, exerciceFin, plafondImputation, motifBornage }`, réponse 200 `{ plafondImputation, motifBornage, parUserId, le }`. Upsert : le choix réécrit le montant, le motif, l'auteur et la date.
    - `DELETE …/fiscal/deficits/bornage?exerciceDebut&exerciceFin` : 204, idempotent.
    - Refus : 400 validation | `EXERCICE_INDETERMINE` ; 409 `EXERCICE_CLOS` | `BALANCE_VALIDEE_IMMUABLE` (même gel que les retraitements), `IMPUTATION_OBLIGATOIRE` et les refus du paquet (`PAQUET_FISCAL_NON_PUBLIE`…).
  - **Champ neuf, nullable** : `GET …/fiscal/deficits` → `bornage` (`BornageImputationResponseDto` | `null`).
  - **Comportement changé** : sans paramètre de bornage explicite, `calculerPour` applique le bornage enregistré de l'exercice. Cela touche `GET …/resultat-fiscal`, `GET …/liquidation`, le constat de clôture (`ConstatImputationDeficitsService.preparer`), l'export, les scénarios, les provisions et l'acompte théorique de N+1.
    - Un paramètre explicite (`plafondImputation` | `plafondImputationPourcentage` + `motifBornage`) garde la priorité.
    - **Paramètre neuf** `sansBornageEnregistre=true` (resultat-fiscal et liquidation seulement ; 400 à l'export) : il rend le maximum.
  - **Calcul corrigé** (`liquidation.regles.ts`) : `rendementImputation.imputationUtile` / `plafondQuiAuraitEvite` visent le dernier résultat dont l'IS reste ≤ MFP (arrondi d'assiette compris), arrondi au franc supérieur. `seuilResultatUtile` est inchangé.
  - **Collection neuve** `bornages_imputation_deficits`, ajoutée au plan d'effacement et au plan d'export de l'instance.
  - **Lecteurs à revoir** : tout écran qui lit `resultat-fiscal` ou `liquidation` voit désormais le calcul retenu (borné si un choix est noté) ; le front de FE-117 est à jour.

- **2026-11-24 (STORY-328, session A), AVANT le code** : `prospera-fiscal-service` ajoute **les anomalies d'une obligation** (gravité, ce qui bloque, levée motivée). **Ajouts seuls** ; aucun droit neuf (`valider` lève une bloquante, `preparer` accuse un avertissement) ; aucun événement Kafka ; manifeste `declarations` et catalogue d'auth inchangés. Détail : `stories/STORY-328.md`, « Contrat annoncé avant le code » et D-328-1 à 12.
  - **Champ neuf, jamais `null`**, sur la réponse de l'obligation : `anomalies` (liste de `{ code, gravite: BLOQUANTE | AVERTISSEMENT, etat: OUVERTE | LEVEE, origine: CALCULEE | SIGNALEE, explication, action, bloque: EtatCycle[], bloqueLaProchaine, levable, droitLevee, details, levee: { motif, par, le } | null }`). **→ D (FE-081)** : types à régénérer ; griser l'étape quand `bloqueLaProchaine`, `explication` et `action` tels quels, `levee.motif` au dossier de contrôle.
  - **Routes neuves** : `POST /api/v1/obligations/{id}/anomalies/{code}/levee` (corps `{ motif }`, 200 : l'obligation) ; `GET /api/v1/exercices/{exerciceId}/obligations/anomalies` (`?redevableId=`, `?etat=OUVERTE|LEVEE`).
  - **Comportement ajouté** : toute transition vers un état qu'une anomalie `BLOQUANTE` ouverte refuse répond `409 ANOMALIE_BLOQUANTE` (`VALIDEE` : `BASE_PROVISOIRE` ; `CLOTUREE` : `DECLARE_ABSENT_AU_DEPOT`, `ECART_SANS_MOTIF`). `MOTIF_ECART_REQUIS` (322) répond toujours le premier à `VALIDEE`. **Refus neufs** : `MOTIF_DE_LEVEE_REQUIS`, `MOTIF_INVALIDE`, `ANOMALIE_INTROUVABLE`, `ANOMALIE_BLOQUANTE`, `ANOMALIE_NON_LEVABLE`, `ANOMALIE_DEJA_LEVEE`. Actes du journal chaîné : `OBLIGATION_ANOMALIE_LEVEE`, `OBLIGATION_ANOMALIE_SIGNALEE`, `OBLIGATION_ANOMALIE_RETIREE`.
  - **→ C (STORY-326, STORY-1101)** : pose ton code au catalogue (`domain/obligations/anomalies.ts`), signale par `RegistreObligations.signalerAnomalie` / `retirerAnomalie` (aucune route), déclare `bloque` pour refuser l'étape voulue (1101 : `A_DEPOSER` sur l'obligation de dépôt de la liasse). Refus et levée sont déjà là.

- **2026-11-24 (STORY-322, session A), AVANT le code** : `prospera-fiscal-service` ajoute **le triplet calculé / déclaré / payé** d'une obligation. **Ajouts seuls** ; aucun droit neuf (`preparer`) ; aucun événement Kafka ; manifeste `declarations` inchangé ; rien d'écrit ni de lu chez `balance-service`. Détail : `stories/STORY-322.md`, « Contrat annoncé avant le code » et D-322-1 à 10.
  - **Champ neuf, jamais `null`**, sur la réponse de l'obligation : `triplet` (`calcule` : `{ montant, origine: MOTEUR | SAISI_CABINET | null, indisponible: SANS_MONTANT | MONTANT_A_SAISIR | CALCUL_DELEGUE_NON_DISPONIBLE | null, message, source }` ; `declare` : `{ montant, motifEcart, calculeRetenu, fige, par, le }` ou `null` ; `paye` : `{ montant, motifEcart, par, le }` ou `null` ; `ecarts` : `{ declareMoinsCalcule, payeMoinsDeclare, motifRequis }`). **→ D (FE-081)** : types à régénérer.
  - **Routes neuves** : `POST /api/v1/obligations/{id}/montant-declare` et `…/montant-paye` (corps `{ montant, motifEcart? }`, droit `preparer`, 200 : l'obligation) ; `GET /api/v1/exercices/{exerciceId}/obligations/ecarts` (lecture).
  - **Comportement ajouté** : `POST …/transition` vers `VALIDEE` refuse `409 MOTIF_ECART_REQUIS` (déclaré ≠ calculé sans motif) et fige le calculé quand un déclaré existe. **Refus neufs** : `MONTANT_DECLARE_FIGE`, `MONTANT_DECLARE_ABSENT`, `MONTANT_DECLARE_NON_ENREGISTRABLE`, `PAIEMENT_NON_ENREGISTRABLE`, `MOTIF_ECART_REQUIS`, `MONTANT_INVALIDE`, `MOTIF_INVALIDE`. **Journal chaîné** : actes `OBLIGATION_MONTANT_DECLARE`, `OBLIGATION_MONTANT_PAYE`, `OBLIGATION_CALCULE_FIGE`. **→ C (STORY-1101)** : le déclaré se lit sur `Obligation.montantDeclare` (`RegistreObligations`).

- **2026-11-24 (STORY-320, session A), AVANT le code** : `prospera-fiscal-service` alimente **les bases fiscales depuis la balance** et nomme ce qui manque (V3). **Ajouts seuls** ; aucun droit neuf (`preparer` suffit : manifeste `declarations` et catalogue d'auth inchangés) ; aucun événement Kafka ; rien d'écrit chez `balance-service` (lecture de `GET /api/v1/dossiers/{dossierId}/balances`, jeton de l'appelant). Détail : `stories/STORY-320.md`, « Contrat annoncé avant le code » et D-320-1 à 15.
  - **Champ neuf, facultatif**, sur la réponse de l'obligation : `basesFiscales` (`null` ou `{ statut: ALIMENTEES | PROVISOIRES | BLOQUEES, constateLe, source: { balanceId, version, etat: VALIDEE | BROUILLON, statutPreuve, checksum, devise, exercice, origine, valideeLe } | null, manque: { code, message } | null }`). **→ D (FE-081)** : types à régénérer ; afficher la mention « Brouillon » et le statut de preuve quand `PROVISOIRES`, le `manque.message` tel quel quand `BLOQUEES`. `statut` du cycle ne change jamais par ce constat.
  - **Route neuve** : `POST /api/v1/obligations/{id}/bases` (droit `preparer`, 200 : l'obligation ; états `A_PREPARER` et `EN_PREPARATION` seulement) pour revérifier après avoir validé la balance. **Comportement ajouté** : `POST …/transition` vers `EN_PREPARATION` alimente les bases dans la même transaction ; **nouveau refus `409 BASES_FISCALES_BLOQUEES`** (`{ manque: { code, message } }`), le blocage étant écrit pour le calendrier. Refus `409 BASES_NON_ACTUALISABLES` ; amont : `503 SERVICE_AMONT_INDISPONIBLE` (rien d'écrit), `502 BALANCE_AMONT_INVALIDE`.
  - **Manques nommés** : `BALANCE_ABSENTE`, `BALANCE_REJETEE`, `BALANCE_DESEQUILIBREE`, `BALANCE_NON_LISIBLE`. Journal chaîné : acte `OBLIGATION_BASES_CONSTATEES`. Configuration : `BALANCE_SERVICE_URL` (défaut `http://balance-service:3007`).
  - **Amendé à la livraison (24/11)** : `basesFiscales.source.origine` est RETIRÉ du contrat (jamais publié) — AD-14 : fiscal ne lit pas l'origine d'une balance.

- **2026-11-24 (STORY-323, session A), AVANT le code** : `prospera-fiscal-service` ajoute **le cycle de vie de l'obligation** (onze états) et **le visa de l'associé** (V6). **Ajouts seuls** ; aucun droit neuf (les trois droits `fiscalite:declaration:*` suffisent : manifeste `declarations` et catalogue d'auth inchangés) ; aucun événement Kafka. Détail : `stories/STORY-323.md`, « Contrat annoncé avant le code » et D-323-1 à 12.
  - **Route** : `POST /api/v1/obligations/{id}/transition`, corps `{ vers }` (un des onze états : `A_PREPARER`, `EN_PREPARATION`, `A_CONTROLER`, `A_VALIDER`, `VALIDEE`, `A_DEPOSER`, `DEPOSEE`, `ACCUSE_RECU`, `A_PAYER`, `PAYEE`, `CLOTUREE`) ; 200 = l'obligation. Cycle strictement séquentiel ; pas de retour en arrière (STORY-325). Le droit dépend de la cible (associé : `valider` pour le contrôle, le visa et la clôture ; `deposer` pour déposer et consigner l'accusé ; `preparer` pour le reste).
  - **Champs neufs, facultatifs**, sur la réponse de l'obligation : `visa` (`{ par, nom, le }` ou `null`), `prochainEtat`, `droitRequis`. `statut` garde son nom et sa place. **→ D (FE-081, écrans du dépôt)** : types à régénérer ; griser le bouton selon `droitRequis`.
  - **Refus** : 403 `DROIT_FISCAL_REFUSE` (journalisé), 404 `OBLIGATION_INTROUVABLE`, 409 `TRANSITION_NON_PREVUE`, `VISA_REQUIS`, `OBLIGATION_DESACTIVEE`, `OBLIGATION_BLOQUEE`, `TRANSITION_CONCURRENTE`.
  - **Réconciliation avec `depots` (538)** : `depots` ne change pas d'un octet (états `TRANSMISE`/`ACCEPTEE`/`REJETEE`, `lireObligation`, `fiscal.declaration.deposee`). Le `statut` de l'objet `Obligation` est l'état du CABINET ; la lecture de `depots` est l'état de la chaîne d'UN dépôt de liasse. Correspondance écrite et éprouvée : `A_DEPOSER`→`A_DEPOSER`, `TRANSMISE`→`DEPOSEE`, `ACCEPTEE`→`ACCUSE_RECU`, `REJETEE_A_RETRANSMETTRE`→`A_DEPOSER`. La liaison automatique est à 333/334.

- **2026-11-23 (STORY-1099, session du groupe C), AVANT le code** : `prospera-balance-service` ajoute **la mémoire des choix dans les cahiers**. **Ajouts seuls** ; aucun événement ; manifeste `balance` inchangé. Détail : `stories/STORY-1099.md`.
  - **Lecture d'un lot OCR** : chaque ligne pré-proposée gagne un champ **facultatif** `suggestion` (`categorieId`, `categorieLibelle`, `compteCharge`, `compteProduit`, `source` : `MEMOIRE_DOSSIER` | `MEMOIRE_CABINET`). **→ D (FE-150)** : types à régénérer ; un client qui ignore le champ ne change rien.
  - **Routes neuves** : `GET /api/v1/dossiers/{dossierId}/cahiers/memoire-des-choix` (+ `/suggestion`), `DELETE …/{memoireId}` ; `GET /api/v1/cahiers/memoire-des-choix`, `DELETE …/{memoireId}` (`TENANT_ADMIN`), `GET /api/v1/cahiers/memoire-des-choix/actes`. Refus 404 `MEMOIRE_INTROUVABLE`.
  - **Apprentissage** à l'application d'un lot (`…/appliquer`), au dossier et au cabinet ; collections `memoires_des_choix_cahiers`, `actes_memoire_cahiers`.

- **2026-11-23 (STORY-1098, session du groupe C), AVANT le code** : `prospera-comptabilite-service` ajoute **la mémoire des choix du cabinet**. **Ajouts seuls** ; aucun droit neuf ; aucun événement. Détail : `stories/STORY-1098.md`, « Contrat annoncé avant le code ».
  - **Mémoire** à deux étages, clé `NIF` puis `NOM` puis `LIBELLE`, toujours sous l'organisation du jeton : le **dossier** apprend à l'inscription d'une facture (1097), le **cabinet** à la validation de l'écriture ; un brouillard abandonné désapprend. La proposition de 1097 la lit (dossier, puis cabinet, puis compte par défaut du tiers), avec la source `MEMOIRE_DOSSIER` | `MEMOIRE_CABINET`.
  - **Routes** : `GET /api/v1/dossiers/{dossierId}/memoire-des-choix`, `DELETE …/memoire-des-choix/{memoireId}` (saisir) ; `GET /api/v1/cabinet/memoire-des-choix`, `DELETE …/{memoireId}` (`TENANT_ADMIN`), `GET /api/v1/cabinet/memoire-des-choix/actes`. Refus 404 `MEMOIRE_INTROUVABLE`. Acte `MEMOIRE_OUBLIEE` en ajout seul.
  - **Correction de 1097** : l'abandon d'un brouillard né d'une facture rend la pièce de nouveau inscriptible.
  - **Données** : `memoires_des_choix`, `actes_de_la_memoire` au plan C13. **Manifeste** `comptabilite` **0.4.0** (3 routes de lecture) : **→ session A**, recopie au catalogue après la fusion du code.

- **2026-11-23 (FE-148, session A) : le manifeste `comptabilite` passe de 0.1.0 à 0.2.0.** Il avait gagné les 8 routes de lecture du plan comptable propre (STORY-1094, 1095) en restant en 0.1.0 ; or une version publiée ne change pas (STORY-934) : le semis du catalogue ignore une copie différente pour une version déjà semée. Changé à l'identique dans `manifestes/comptabilite.manifest.ts` (ici), `src/module.manifest.ts` de comptabilite-service (branche `MNV-1095-manifeste-0.2.0`) et la copie du catalogue (`copies.json`, catalogue #64, recopiée depuis `c00c5bb`). **Règle pour la suite** : toute route ajoutée au manifeste monte sa version ; les 2 routes de STORY-1097 iront en **0.3.0** (convenu avec la session C).
- **2026-11-23 (STORY-1097, session du groupe C), AVANT le code** : `prospera-comptabilite-service` ajoute **des factures à l'écriture proposée** (achats et ventes, système normal). **Ajouts seuls** ; aucun droit neuf ; aucun événement neuf. Détail complet : `stories/STORY-1097.md`, « Contrat annoncé avant le code ».
  - **Routes** sous `/api/v1/dossiers/{dossierId}/exercices/{exerciceId}/factures/lots` : `POST /` (multipart `fichiers` 1 à 50, PDF/JPEG/PNG 10 Mo, `sens` ACHAT|VENTE, `avoir`, `devise` ; 202 ; chaque fichier déposé chez `document-service` en type `FACTURE`, `correlationId` = lot, jeton du membre ; **aucune écriture**), `GET /`, `GET /{lotId}` (lecture des pièces chez `document-service`, proposition recalculée, signaux nommés), `POST /{lotId}/inscrire` (`{ pieces: [{ pieceId, corrections? }] }` ⇒ un brouillard par pièce par la saisie existante, résultat par pièce). Saisie et inscription : `comptabilite:ecriture:saisir` ; lectures : tout membre dont la portée couvre le dossier.
  - **Refus** : 409 `FACTURES_RESERVEES_AU_SYSTEME_NORMAL` (`details.renvoi: "cahiers"` au SMT), 404 `LOT_INTROUVABLE`, 422 `LOT_TROP_GRAND`, `FICHIER_TROP_VOLUMINEUX`, `FORMAT_NON_PRIS_EN_CHARGE`, 400 `FICHIER_ABSENT`, `SENS_REQUIS`, 503 `DOCUMENTS_INDISPONIBLES` ; par pièce : `PIECE_INCONNUE_DU_LOT`, `DEJA_INSCRITE`, `PIECE_NON_INSCRIPTIBLE`, `INSCRIPTION_EN_COURS` et les refus de la saisie.
  - **Tiers** : `POST /api/v1/dossiers/{dossierId}/tiers` accepte deux champs facultatifs, `nif` et `compteParDefaut`, servis par la vue du tiers.
  - **Données** : `comptes-de-facturation@1` (SN : 4452, 443, 401, 411) ; collection `lots_de_factures` au plan d'effacement C13.
  - **Manifeste** : `routesLectureSeule` reçoit `GET …/factures/lots` et `GET …/factures/lots/{lotId}`. **→ session A** : à recopier au catalogue (`copies.json`) après la fusion du code.

- **2026-11-21 (STORY-1096), AVANT la fusion du code** : `prospera-comptabilite-service` ajoute l'**import du plan comptable de Sage 100**, en deux temps (aperçu, puis enregistrement). **Ajouts seuls** ; aucun droit neuf ; manifeste inchangé (routes d'écriture).
  - **Routes** : `POST /api/v1/cabinet/plan-comptable/import` (cible : le modèle du cabinet ; `TENANT_ADMIN`) et `POST /api/v1/dossiers/{dossierId}/plan-comptable/import` (cible : le plan du dossier ; `TENANT_ADMIN` ou responsable du dossier ; dossier archivé : 409 `DOSSIER_ARCHIVE`). Corps `multipart/form-data` : `fichier` (CSV ou XLSX, 5 Mo au plus), `journaux` (facultatif, second fichier), `profil` et `profilJournaux` (facultatifs, JSON `{ numero, libelle, type, collectif, separateur }` / `{ code, libelle, type, compte }` : les NOMS d'en-tête des colonnes). Requête : `dryRun` (défaut `true` : l'aperçu n'écrit rien) ; `dryRun=false` exige `versionDuPlan` et `empreinteApercu` rendus par l'aperçu.
  - **Réponse 200** : `{ cible, dryRun, fichier: { nom, empreinte, lignes }, versionDuPlan, empreinteApercu, comptes: { aCreer[], dejaConnus[], dejaPresents[], anomalies[], tiersIgnores[] }, journaux: { aCreer[], dejaPresents[], anomalies[] }, compteurs, enregistre?: { versionDuPlan, comptesCrees, journauxCrees } }`. `dejaConnus` : le compte EST un compte du plan publié ; `dejaPresents` : même numéro déjà au modèle ou au dossier, jamais écrasé ; `anomalies` : `{ ligne, numero, raison, racineLaPlusProche? }` (`SANS_RACINE`, `NUMERO_INVALIDE`, `LIBELLE_ABSENT`, `LIBELLE_TROP_LONG`, `DOUBLON_DANS_LE_FICHIER`, `PORTE_PAR_UN_DOSSIER`) ; `tiersIgnores` : lignes de type Tiers ou à collectif (décision FE-148 n° 4). L'enregistrement ne crée que ce que l'aperçu annonçait.
  - **Refus nommés** : 400 `FICHIER_ABSENT`, `APERCU_REQUIS` ; 415 `FORMAT_NON_PRIS_EN_CHARGE` ; 422 `FICHIER_ILLISIBLE`, `COLONNE_INTROUVABLE` (`details.colonne`), `FICHIER_TROP_VOLUMINEUX` (plus de 5 000 lignes) ; 409 `PLAN_CHANGE_DEPUIS_L_APERCU`, `APERCU_DIFFERENT`, `DOSSIER_ARCHIVE` ; 403 `TENANT_ADMIN_REQUIS` / `RESPONSABLE_OU_ADMINISTRATEUR_REQUIS`.
  - **Audit** : un seul acte `PLAN_IMPORTE` (fichier, empreinte SHA-256, comptes et journaux créés, auteur) à `actes_du_modele` ou `actes_du_dossier`, et UNE version du plan avancée ; un import qui ne crée rien n'écrit rien. Aucune collection neuve.
- **2026-11-21 (STORY-1095), AVANT la fusion du code** : `prospera-comptabilite-service` ajoute le **plan propre d'un dossier**, qui **s'ajoute** au modèle du cabinet (jamais copié). **Ajouts seuls**.
  - **Routes** sous `/api/v1/dossiers/{dossierId}/plan-comptable` : `GET /comptes`, `POST /comptes` `{ numero, libelle }` → 201, `PATCH /comptes/{numero}` `{ libelle }`, `POST /comptes/{numero}/desactivation`, `DELETE /comptes/{numero}` → 204 ; mêmes gestes pour `/journaux` (`{ code, libelle, type, compteDeTresorerie? }`) ; **masquer** un compte du modèle du cabinet pour ce dossier seul : `GET /masques`, `POST /masques` `{ numero }` → 201 (rejouable), `DELETE /masques/{numero}` → 204 ; `GET /actes` : le **journal du dossier** (acte, objet, auteur, date, version du plan du dossier). Les racines d'un compte du dossier se calculent sur les référentiels de la famille du dossier (SYSCOHADA : SN et SMT).
  - **Droits** : lecture : tout membre dont la portée couvre le dossier (contributeurs compris) ; écriture : le `TENANT_ADMIN` du cabinet **ou le responsable du dossier** (`responsableUserId` lu chez dossier-service), sinon 403 `RESPONSABLE_OU_ADMINISTRATEUR_REQUIS` ; dossier archivé : 409 `DOSSIER_ARCHIVE` (écriture seulement). Aucun droit de tenant neuf.
  - **Plan servi** (`GET …/exercices/{e}/plan-comptable`, ajout) : ordre référentiel, puis cabinet, puis dossier ; `origine` reçoit la valeur **`DOSSIER`** ; chaque compte porte `masque` (booléen) ; un compte masqué n'est plus servi par défaut (`?etat=tous` le rend avec `masque: true`).
  - **Refus nommés** : 409 `COMPTE_DU_MODELE_DU_CABINET` / `JOURNAL_DU_MODELE_DU_CABINET` (`details` : l'élément existant et son libellé), 409 `COMPTE_DEJA_DU_DOSSIER` / `JOURNAL_DEJA_DU_DOSSIER`, 404 `COMPTE_DU_DOSSIER_INTROUVABLE` / `JOURNAL_DU_DOSSIER_INTROUVABLE`, 409 `COMPTE_MOUVEMENTE` / `JOURNAL_MOUVEMENTE` (dans ce dossier), 409 `MASQUE_REFUSE_COMPTE_MOUVEMENTE`, 422 `COMPTE_MASQUE` à la saisie. Côté cabinet : créer un compte ou un journal que l'un de ses dossiers porte déjà rend 409 `COMPTE_DEJA_AU_DOSSIER` / `JOURNAL_DEJA_AU_DOSSIER`.
  - **Données** : collections `comptes_du_dossier`, `journaux_du_dossier`, `masques_du_dossier`, `plans_du_dossier` (version), `actes_du_dossier` (ajout seul), au plan d'effacement C13.
  - **Manifeste** : quatre routes de lecture ajoutées à `routesLectureSeule` (comptes, journaux, masques et actes du dossier).
- **2026-11-21 (STORY-1094), AVANT la fusion du code** : `prospera-comptabilite-service` (tenu par B, codé par A sur demande de l'utilisateur) ajoute le **plan comptable propre du cabinet**. **Ajouts seuls**, aucun renommage ; manifeste `comptabilite` 0.1.0 inchangé en version (4 routes de lecture ajoutées à `routesLectureSeule`, aucun droit de tenant neuf).
  - **Routes du cabinet** (organisation du jeton, jamais du chemin), sous `/api/v1/cabinet/plan-comptable` : `GET /comptes` (`?referentiel=SN|SMT|SFD-BCEAO|CIMA`, `?etat=actifs|tous`, défaut `actifs`), `POST /comptes` `{ numero, libelle }` → 201, `PATCH /comptes/{numero}` `{ libelle }`, `POST /comptes/{numero}/desactivation`, `DELETE /comptes/{numero}` → 204 ; mêmes quatre gestes pour `/journaux` (`{ code, libelle, type: ACHATS|VENTES|TRESORERIE|OD, compteDeTresorerie? }`, `PATCH` : `{ libelle, compteDeTresorerie? }`), et `GET /actes` (le journal d'audit : acte, objet, auteur, date, version du modèle). Lecture : tout membre du cabinet (portée de la garde du module). **Écriture : le seul rôle `TENANT_ADMIN`** (403 `TENANT_ADMIN_REQUIS`) ; aucun droit `comptabilite:*` neuf (D-1094-3).
  - **Vue** `CompteDuCabinet` : `{ numero, libelle, classe, racines: { <referentiel>: <racine> }, collectif: { <referentiel>: <categorie> }, actif, creeLe, creePar, modifieLe, modifiePar, version }` ; la nature (classe, collectif) est **héritée** de la racine, jamais saisie ; `sens` n'est pas servi (le plan publié n'en porte pas, D-1094-2). `JournalDuCabinet` : `{ code, libelle, type, compteDeTresorerie?, actif, … }`. Le modèle porte une **version** (`versionDuModele`) qui avance à chaque écriture.
  - **Route du dossier** : `GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/plan-comptable` (`?etat=actifs|tous`, `?prefixe=`) → `{ dossierId, exerciceId, referentiel, versionDuModele, comptes[], journaux[] }`, chaque élément avec son **`origine`** (`REFERENTIEL` | `CABINET`) ; un dossier ne reçoit que les comptes propres dont le **référentiel porte la racine** (un dossier CIMA ne reçoit pas une subdivision de racine SYSCOHADA absente de son plan).
  - **Refus nommés** : 422 `COMPTE_SANS_RACINE` (`details.racineLaPlusProche`), 409 `COMPTE_DU_REFERENTIEL`, 409 `COMPTE_DEJA_PROPRE`, 404 `COMPTE_PROPRE_INTROUVABLE`, 409 `COMPTE_MOUVEMENTE` (suppression d'un compte mouvementé : il se désactive), 409 `JOURNAL_DU_REFERENTIEL`, 409 `JOURNAL_DEJA_PROPRE`, 404 `JOURNAL_PROPRE_INTROUVABLE`, 409 `JOURNAL_MOUVEMENTE`, 422 `COMPTE_DE_TRESORERIE_INVALIDE`, 403 `TENANT_ADMIN_REQUIS`. **Aux écritures** (`POST …/ecritures`, correction, validation) : 422 `COMPTE_INCONNU` (classe absente du plan), 422 `COMPTE_SANS_RACINE`, 422 `COMPTE_DESACTIVE`, 409 `JOURNAL_DESACTIVE` ; un journal propre actif est accepté comme un journal du plan arrêté, numéroté de la même façon.
  - **Règle de la liasse** : un compte propre est une subdivision d'une racine du plan publié ; le service continue de publier la balance au hub **compte par compte**, et `balance-service` rattache par préfixe (`isCompteValide`) : la balance et la liasse agrégées à la racine sont identiques (AC-2, éprouvé).
  - **Données** : `plan-publie@1` (les numéros du plan de chaque référentiel, extraits des paquets publiés de `balance-service` : SN `syscohada-revise@2.3`, SMT `smt-togo@1.0`, SFD-BCEAO `sfd-bceao@2.0`, CIMA `cima-assurances@7.0`), donnée du service comme `plans-de-journaux@1`. Collections neuves : `comptes_du_cabinet`, `journaux_du_cabinet`, `modeles_du_cabinet`, `actes_du_modele` (ajout seul), toutes au plan d'effacement C13.
  - **Fiche** : `stories/STORY-1094.md` ; décisions D-1094-1 → 6 inscrites à sa clôture.
- **2026-11-17 (STORY-928), AVANT la fusion du code** : `balance-service` et `bilan-service` servent leurs routes C13 (déclarées aux manifestes, `routesInstance`), aux corps **exacts** de `prospera-plateforme/contrats/instance/` (`contrats-instance-v1`) : `POST /api/v1/instance/balance/{organisationId}/import` et `POST /api/v1/instance/bilan/{organisationId}/import` (`import-c13-demande@1` → `import-c13-reponse@1` : `IMPORTE`, puis `DEJA_IMPORTE` au rejeu ; objets servis : `balance` = `profil-societe` puis `balance` ; `bilan` = aucun objet, tout objet rend 422 `OBJET_INCONNU`, D-927-1), et `POST /api/v1/instance/{balance|bilan}/{organisationId}/effacement` (`effacement-c13-demande@1` → `effacement-c13-accuse@1` : `EFFACE`, puis `DEJA_EFFACE`). **Ajouts seuls**, aucune route existante modifiée ; les deux services acceptent désormais un jeton de SERVICE (claims `identite`, `organisationId`, STORY-948) mais seulement sur ces routes (`@AdmetIdentitesDeService('MOTEUR')`, partout ailleurs 403 `IDENTITE_DE_SERVICE_REFUSEE`). Garde : identité `MOTEUR` seule, `organisationId` du jeton = celui du chemin (403 `ORGANISATION_HORS_JETON`), **espace d'essai seulement** (`INSTANCE_ESPACE=ESSAI`, sinon 403 `ESPACE_REEL_REFUSE`), import limité à `source = JEU_DEMONSTRATION`, effacement limité au motif `FIN_ESSAI`. Refus nommés 422 : `OBJET_INCONNU`, `SCHEMA_NON_CONFORME`, `SOURCE_NON_SERVIE`, `MOTIF_NON_SERVI`, `DOSSIER_DE_DEMONSTRATION_INCONNU`, `BALANCE_REFUSEE`. **→ B** (catalogue, STORY-953) : rien à changer chez toi, tu appelles ces chemins avec le jeton du moteur ; le dossier de démonstration n'est matérialisé que dans balance (D-928-3, ticket à venir). Fiche : `stories/STORY-928.md`. Code : balance-service et bilan-service, branches `MNV-928`.
- **2026-11-17 (STORY-926), AVANT la fusion du code** : `balance-service` ajoute (ajouts seuls, rien de renommé) : (1) un champ facultatif **`provenance`** sur chaque ligne de `BalanceResponseDto.lignes` (`GET /api/v1/dossiers/{dossierId}/balances` et `…/balances/{id}`), enum nommée `ProvenanceLigne` = `CAHIERS` | `FICHIER` | `DIRECTE` | `DERIVEE` | `NON_ENREGISTREE` (dérivé à la lecture, hors sceau, aucun checksum ne bouge ; `NON_ENREGISTREE` = balances d'avant la story, **pas** « aucune pièce ») ; (2) une route **`GET /api/v1/dossiers/{dossierId}/balance/{id}/lignes/{compte}/provenance`** (OpenAPI `ProvenanceCompteResponseDto` : `lignes[]` {transactionId, sens, date, libelle, montantDebit, montantCredit, niveauPreuve, pieceId?, lotId?}, `totaux`, `balance`, `ecart` signé {…, nul}, `nonVentilees`) ; `409 PROVENANCE_NON_OUVRABLE` (`details.provenance`) si la balance ne vient pas des cahiers, `404` balance d'un autre dossier / compte absent (`COMPTE_ABSENT_DE_LA_BALANCE`). Pour D (FE-075) : types à régénérer (`npm run gen:api`) ; le BFF ne relaie pas la route. Fiche : `stories/STORY-926.md`. Code : balance-service MNV-926.
- **2026-11-17 (STORY-925), AVANT la fusion du code** : `balance-service` ajoute deux champs à la réponse de `GET /api/v1/dossiers/{dossierId}/referentiels/actifs` (OpenAPI `ReferentielDiagnosticDto`) : **`dossierId`** (hex, toujours servi, égal à celui de l'URL) et **`referentielComptable`** (`SYSCOHADA` | `SFD-BCEAO` | `CIMA`, facultatif, déduit du paquet réellement servi ; enum `FamilleReferentielComptable`). **Ajouts seuls** : aucun champ renommé ni retiré, `tag`, `referentiel`, `checksum`, `stamp` inchangés. Pour D (FE-061 : fiche dossier, versions du plan de comptes) : types à régénérer (`npm run gen:api`) ; la route est par dossier depuis STORY-422, les versions y sont déjà.

- **2026-11-17 (STORY-924), AVANT la fusion du code** : `dossier-service` ajoute **`GET /api/v1/dossiers/{id}/completude`** (tout membre du cabinet, dans la portée du jeton ; hors portée ou autre cabinet : 404). Réponse `{ dossierId, version, complet, pretPourDsf, champsManquants[], champsBloquantsManquants[], champsOptionnelsManquants[] }` ; noms de champs = identifiants machine (`nifSociete`, `rccm`, `adresse`, `dirigeants`…), aucun texte. **Ajout seul** : une route et un DTO nouveaux, aucun renommage. Lecture pure, jamais une garde. Fiche : `stories/STORY-924.md`. Le BFF ne la relaie pas encore (suite à prévoir). Code : dossier-service MNV-924.
- **2026-11-17 (STORY-923), AVANT la fusion du code** : le BFF de la console (`admin-panel`) ajoute **`PATCH /api/v1/dossiers/{id}`** (`TENANT_ADMIN`, relais vers `dossier-service`), publié dans son OpenAPI (`/api/docs-json`, schéma `ModifierIdentiteDossierDto`, `version` exigée + seize champs d'identité). **Ajout seul**, aucun renommage. Refus relayés par code HTTP + code applicatif (liste fermée de 11 : `CONFLIT_CONCURRENT`, `DOSSIER_ARCHIVE`, `DOSSIER_INTROUVABLE`, `DOSSIER_NIF_DEJA_UTILISE`, `IDENTITE_VIDE`, `DIRIGEANT_REQUIS`, `ABONNEMENT_EXPIRE`, `EMAIL_NOT_VERIFIED`, `KYC_NOT_APPROVED`, `ORGANISATION_REQUISE`, `PORTEUR_NON_IDENTIFIABLE`), **sans texte** (`message` = le code). Code : admin-panel#36. Fiche : `stories/STORY-923.md`.
- **2026-11-17 (STORY-921), AVANT la fusion du code** : `balance.submitted` v1, champ `origine` : l'énumération reçoit `comptabilite` (**ajout seul**, facultatif, aucun renommage). Publiée par `balance-service` (`docs/schemas/balance.submitted.v1.schema.json`, `INTEGRATION.md`, OpenAPI `OrigineBalance`). Pas de registre Avro/Karapace dans ce service : aucune compatibilité de registre à vérifier ; un émetteur existant ne change rien. `source` reste `direct`. La balance `comptabilite` est une balance GÉNÉRALE (complète, base fiscale, gel de la saisie), référentiel facultatif (résolu depuis le dossier), `origine` hors sceau. **→ B** : fusionné, dev `9dfd60e` (balance-service#152).

## Front cabinet : revérification et tri du 2026-11-15

- **Demande de l'utilisateur** : remettre le front à niveau sans rien ajouter (FE-069, blocs A et B) ; transformer le
  bloc C en stories nommées et les trier pour février ; « vérifier tout avant », la logique ayant beaucoup changé
  (type de société, paquet fiscal…), en lisant les stories livrées sur la période.
- **Fait** : relecture du backend du 15/11 contre `origin/fe-069`, sur les ≈ 200 stories livrées depuis le 27/08 ;
  FE-069 étendue (A1 → A13, B1 → B25, 13 pts) ; 14 fiches neuves **FE-112 → FE-125** ; 23 fiches d'août réancrées ;
  FE-042 remplacée par FE-118 ; tracker frontend à jour (185 stories). Document de référence :
  **`tri-frontend-fevrier-2026-11-15.md`**.
- **Mes recommandations, appliquées** (règle de l'utilisateur, contestables après coup) — classées sans consigne
  explicite du PO : en février, FE-034 (cycle de la liasse, prérequis du dépôt), FE-038 (export de la liasse),
  FE-096 et FE-095 (classeur e-DSF, rejet), FE-118 (zone franche) ; après février, FE-119 (espace déclarant, aucune
  app pour le porter) et tout ce que le PO n'a pas nommé (§4.2 du tri, marqué ◆).
- **STORY-905, nommée par A** (fiche juste avant de la coder ; dépôts de A : balance, bilan) : *une simulation est une
  lecture*. Un abonnement échu met le service en lecture seule, mais `refuseeEnLectureSeule` juge sur la méthode HTTP
  (`bilan-service`, `read-models/guards/lecture-seule.ts` ; même patron dans balance) : les `POST …/dry-run` sont
  refusés en `403 ABONNEMENT_EXPIRE` alors qu'ils n'écrivent rien. Vu par le relevé du front (FE-069 A10).

- **→ C (2026-11-21) : `document-service` pour le dossier de financement** (STORY-1104 D-1104-9 et STORY-1109 D-1109-7), sans urgence
  avant que le lot soit slotté :
  1. un **dépôt rattaché au dossier client** (multipart, flux, `POST /dossiers/{dossierId}/pieces` à prolonger) avec types PDF, JPG,
     PNG, DOCX, XLSX et **20 Mo** au plus (à confirmer), refus nommés (`FORMAT_NON_ACCEPTE`, `FICHIER_TROP_VOLUMINEUX`,
     `FICHIER_ILLISIBLE`), aucun fichier à moitié rangé si l'envoi est coupé ;
  2. un **aperçu** : PDF et images tels quels, **DOCX et XLSX convertis en PDF**, URL signée de courte durée ;
  3. un **rendu** DOCX et PDF d'un contenu structuré (sections, blocs, tableaux) pour les documents générés.
  Aucun id de story n'est réservé par A : C le prend dans sa plage.

## Lot 6 (2026-11-24)

- ✅ **Ligne 0 du lot 6 faite (25/11)** : `frontend-sprint-status.yaml` 5.36.0 → 5.37.0, fiches `FE-xxx.md` alignées. **22 sur 22** : 11 `review`/`in-review` → `done` (FE-024, 025, 026, 043, 047, 048, 049, 050, 051, 058, 063, preuve = PR fusionnée ou commits sur `dev` de `prospera-frontend-expert-comptable`) ; 11 `blocked` → `ready-for-dev` (FE-032, 033, 035, 075, 079, 080, 086, 087, 091, 092, AP-29, backend lu `done` sur les fiches). Aucune laissée telle quelle. Écart au plan : FE-049, 050 et 051 étaient `in-review` (pas `review`) ; FE-063 n'a pas de PR à son nom (ses deux commits sont sur `dev`). Restent à relire par un écran avant code : FE-035 (arbitrage STORY-470 de rôle) et FE-080 (STORY-436 `needs-po-decision`, fiche backend `done`).
- ✅ **STORY-328 DONE (24/11)** : prospera-fiscal-service **#57** (`0596fc4` sur `dev`), docs (cette PR) ; contrat annoncé avant le code (#830). Les anomalies d'une obligation sont CALCULÉES à la lecture (`BASE_PROVISOIRE` bloque le visa, `ECART_SANS_MOTIF` le visa et la clôture sans se lever, `DECLARE_ABSENT_AU_DEPOT` la clôture, `CALCULE_A_SAISIR` avertit) ; une bloquante ouverte refuse l'étape (`409 ANOMALIE_BLOQUANTE`, après `MOTIF_ECART_REQUIS`) ; `POST /obligations/{id}/anomalies/{code}/levee` exige un motif (400 `MOTIF_DE_LEVEE_REQUIS`), le droit de la gravité (`valider` / `preparer`), journalise l'empreinte du motif et vaut pour le fait vu (il change : l'anomalie se rouvre) ; `GET /exercices/{id}/obligations/anomalies` nourrit le dossier de contrôle ; couture `signalerAnomalie` / `retirerAnomalie` pour 326 et 1101. Aucun droit neuf, aucun événement, manifeste inchangé. Preuves : Node 24 182 suites / 2 563 tests ; `test:conformite` 15/92 sur `mongo:7` en jeu de répliques ; e2e 3 nouveaux ; 16 mutations unitaires et 5 sur Mongo rouges sur l'assertion ; `docker compose up` sain, routes neuves en 401 ; pile `grp-a` `down -v`, verrou rendu (attendu 2 h : C le tenait pour 1100). **Non prouvé** : aucun appel de bout en bout avec un vrai jeton (le gate n'a pas d'auth-service) ; aucun code SIGNALEE n'existe encore au catalogue.
- **🏁 Passation A → C (24/11) : `prospera-fiscal-service` rendu à C ; C enchaîne 326 → 1101 → 315 → 316.** Dernier commit de A sur `dev` : **`0596fc4`** (STORY-328). A n'y touche plus. À savoir : (1) 326 et 1101 posent leur code au catalogue d'anomalies et signalent par `AnomaliesObligationsService` (voir `stories/STORY-328.md`, « Livraison ») ; (2) le déclaré se lit sur `Obligation.montantDeclare.montant` (`RegistreObligations.duDossier`), une période sans déclaré est NOMMÉE, jamais zéro ; (3) 321 (calcul par obligation au moteur de `balance-service`) n'est PAS faite : `triplet.calcule.indisponible = CALCUL_DELEGUE_NON_DISPONIBLE` ; (4) 333 et 334 (lier l'obligation à la chaîne d'un dépôt) NON faites : la correspondance est écrite dans `etatDuCycleSelonLeDepot` ; (5) le tracker fiscal 315 → 350 reste périmé en partie (333, 334, 335 couvertes par 537 → 539 et 688 → 691) ; (6) pièges du fiscal ci-dessous (« Pièges rencontrés », STORY-328) ; le worktree d'un dépôt se lance avec `core.autocrlf=false`, `test:conformite` sur un `mongo:7` jetable en jeu de répliques.
- **Suite de A : FE-141** (l'analyse financière à l'écran ; maquette validée ; attend les seuils de STORY-1076, D) puis les écrans du plan §3 (FE-150 débloquée par 1099).
- ✅ **STORY-322 DONE (24/11)** : prospera-fiscal-service **#56** (`990256a` sur `dev`), docs (cette PR) ; contrat annoncé avant le code (#818). `triplet` sur toute obligation (calculé lu : moteur, sinon montant saisi, sinon indisponible NOMMÉ ; déclaré et payé : deux champs humains, tracés avec leur précédent dans la même transaction), `POST /obligations/{id}/montant-declare` et `…/montant-paye`, `GET /exercices/{id}/obligations/ecarts`. Le visa refuse un écart sans motif (409 `MOTIF_ECART_REQUIS`) et fige le calculé. **321 NON faite (D-322-1)** : le moteur de `balance-service` est par dossier et par exercice, pas par obligation ; recommandation non bloquante pour 321 : un calcul PAR OBLIGATION côté `balance-service` (taxe, période, redevable → montant et détail). Aucun droit neuf, aucun événement, manifeste inchangé. Preuves : Node 24 180 suites / 2 510 tests ; `test:conformite` 14/82 sur `mongo:7` ; e2e 52/52 ; 5 mutations unitaires et 2 sur Mongo rouges sur l'assertion ; `docker compose up` sain, routes neuves en 401 ; pile `grp-a` `down -v`, verrou rendu. **Non prouvé** : aucun appel à `balance-service` (rien n'en a été ajouté).
- **Suite : STORY-328** (anomalies : gravité, blocage, levée motivée), puis passation du dépôt fiscal à C. À savoir : `triplet.ecarts.motifRequis`, `triplet.declare === null` à partir de `DEPOSEE`, `basesFiscales.statut = PROVISOIRES` (anomalie `BASE_PROVISOIRE` laissée par 320). STORY-1101 (C) lit `Obligation.montantDeclare`.
- ✅ **STORY-320 DONE (24/11)** : prospera-fiscal-service **#55** (`da3acd3` sur `dev`), docs (cette PR) ; contrat annoncé avant le code (#784). **321 n'était pas nécessaire** : « alimenter » = lier l'obligation à la balance de l'exercice, le calcul reste à `balance-service`. La prise en charge `A_PREPARER → EN_PREPARATION` lit les balances du dossier (jeton de l'appelant) : validée ⇒ `ALIMENTEES`, brouillon ⇒ `PROVISOIRES` (statut de preuve porté), sinon `409 BASES_FISCALES_BLOQUEES` avec le manque nommé (`BALANCE_ABSENTE`, `BALANCE_REJETEE`, `BALANCE_DESEQUILIBREE`, `BALANCE_NON_LISIBLE`) et le blocage écrit pour le calendrier ; `POST /obligations/{id}/bases` revérifie. Aucun droit neuf, aucun événement. **Amendement du contrat** : le champ `source.origine` annoncé n'a jamais été publié (la garde AD-14 interdit de lire l'origine d'une balance). Preuves : Node 24 178 suites / 2 487 tests ; `test:conformite` 13/77 sur `mongo:7` ; e2e 48/48 ; 11 mutations unitaires et 3 sur Mongo rouges sur l'assertion ; `docker compose up` sain, routes neuves en 401 ; pile `grp-a` `down -v`, verrou rendu. **Non prouvé** : lecture contre un `balance-service` réel (HTTP seul, adaptateur éprouvé contre le contrat lu dans `BalanceResponseDto`).
- **→ C (24/11) : la balance de référence d'un exercice** — **ouverte, non bloquante pour 322** : fiscal ne peut pas lire l'origine d'une balance (AD-14) et retient la plus haute version validée qui couvre l'exercice ; un socle `A_NOUVEAUX` ou une provision de version plus haute pourrait être retenu à tort. Demande : un filtre ou une route de `balance-service` qui rend LA balance de référence de l'exercice (celle de son moteur fiscal), et, si possible, un résumé sans les lignes (la liste rend les lignes de chaque balance).
- **Suite : STORY-322** (triplet calculé / déclaré / payé), puis 328. Point d'ancrage : `basesFiscales.source` dit sur quelle balance le calculé est produit ; `montantAttendu` reste `null` tant que 321 n'existe pas ; `montantSaisi` existe (314).
- *(ancien suivi)* 🟡 **STORY-320 en cours (24/11)** (n° 6 de A, chaîne 323 ✅ → 320 → 322 → 328) : fiche `stories/STORY-320.md` et contrat annoncé (« ⚠ Contrats ») avant le code. Code : `prospera-fiscal-service`, branche `MNV-320`, worktree `_wt-a-fiscal-320`. Décision d'ensemble : **321 n'est pas nécessaire** — « alimenter » = lier l'obligation à la balance (référence, état, statut de preuve), le calcul reste à `balance-service`. Point d'ancrage : la prise en charge `A_PREPARER → EN_PREPARATION`. Aucune demande à C ; recommandation non bloquante : une lecture résumée des balances par exercice (la liste rend les lignes).
- ✅ **STORY-323 DONE (24/11)** : prospera-fiscal-service **#54** (`cb672c5` sur `dev`), docs (cette PR) ; contrat annoncé avant le code (#775). `POST /api/v1/obligations/{id}/transition`, onze états strictement séquentiels, droit selon la cible (`preparer` / `valider` / `deposer`, aucun droit neuf : manifeste `declarations` et catalogue d'auth inchangés), visa de l'associé (nom copié de `identity_users`, date) exigé pour « À déposer », refus de droit journalisé, comparaison-échange, état et audit dans la même transaction. `depots` (538) inchangé ; correspondance écrite dans `etatDuCycleSelonLeDepot`. Preuves : suite entière sur Node 24 (175 suites, 2 433 tests), `test:conformite` 12/12 (70 tests) sur `mongo:7` en jeu de répliques, e2e `obligations` 41/41, 8 mutations rouges sur l'assertion, `docker compose up` sain et routes neuves en 401. Tracker : 323 `done` ; 333 et 334 NON réalignées (ce qui reste est nommé en commentaire : liaison de l'obligation au dépôt, retour en arrière). Version du tracker (7.2.0) inchangée : aucune entrée de la ligne ne l'a bougée depuis août.
- **Docker** : verrou pris puis rendu (pile `grp-a`, `down -v`, fichier supprimé). Gate sans auth-service : sain, 401 sur les routes neuves ; surcouche `ports: !reset []` sur minio (9001 pris) ; build depuis `git archive` du commit, volumes `mongo/` de l'archive (LF).
- **Suite : STORY-320** (bases fiscales alimentées par la balance validée, blocage motivé V3). Point d'ancrage : la prise en charge `A_PREPARER → EN_PREPARATION` ; le calendrier d'un dossier se lit déjà avec `blocage` (563) ; ne rien ressaisir.
- *(ancien suivi)* **2026-11-24 — STORY-323 en cours** (n° 5 de A, chaîne fiscale 323 → 320 → 322 → 328). Fiche écrite et contrat annoncé (ci-dessus, « ⚠ Contrats ») avant le code. Code : `prospera-fiscal-service`, branche `MNV-323`. Le manifeste du module est `declarations`, pas `fiscalite` : aucun droit neuf, donc rien à recopier au catalogue (pas de demande à B).

- **2026-11-24 — Maquettes de la console AP-57, AP-55, AP-59 publiées, EN ATTENTE DE VALIDATION.** Prototype console
  (`frontend-admin-panel/docs/mockups/ap-02-organisations.html`), PR **#34** (`lot6-maquettes-console`, non fusionnée).
  L'Artifact console du lot 4 (`7rbu7npMzRV9QE45CZsjJZ`) est introuvable (bascule de compte) : **nouvelle URL
  `https://claude.ai/artifact/4DyGogjGKen824fHcgViAy`**.
  - AP-57 : écran « Essais » (5 essais, une action par ligne, « Ouvrir un essai » avec le jeu coché d'avance).
  - AP-55 : section « Offre et mise en service » de la fiche (offre du métier pré-cochée, « Installer N modules », « Reprendre »).
  - AP-59 : colonne et filtre « Métier », « Changer de métier » sur la fiche.
- → B (24/11) : **STORY-1112** : relayer `POST /essais`, `GET /essais/{org}`, `POST …/prolongation`, `…/signature`,
  `…/jeu-demonstration`, `POST/GET …/effacement` (corps et codes de refus du catalogue, tels quels), **et ajouter une
  liste des essais** (`GET /admin/essais` : le catalogue ne sert que la lecture par organisation) ; recommandé aussi :
  `POST /admin/essais` qui enchaîne la naissance du prospect (`POST /naissances`) puis l'ouverture, avec le jeu choisi
  par le BFF selon le métier (le catalogue attend un code et une version de jeu, sans route pour les lister) — ouverte.
- → B (24/11) : **STORY-1114** : `vertical` (code du service) dans `GET /admin/orgs`, `GET /admin/orgs/{id}` et un filtre
  `vertical` sur la liste ; relais de `GET /admin/verticaux` et `PATCH /admin/organizations/{id}/vertical` (corps `vertical`,
  `reason` facultatif ; refus `VERTICAL_ROLES_INCOMPATIBLES` 409 et `VERTICAL_INCONNU` 400 transmis avec leur code) — ouverte.
- → B (24/11) : **AP-55** : relayer `GET /etat-publie/{org}` (aujourd'hui sans relais BFF) en lecture pour `org:read` ; les
  relais d'offre et d'installation existent déjà — ouverte.
- Questions posées à l'utilisateur pour la validation, avec la réponse par défaut :
  1. Créer le prospect dans le même geste que l'essai (nom + métier + courriel) ? Défaut : oui (AC-1 le demande).
  2. « Prêt à signer » n'existe pas côté serveur : « Signer » est proposé en principal quand l'essai est terminé ou en dernière semaine déjà prolongé, sinon dans « Détails ». OK ? Défaut : oui.
  3. « Signer » en un clic sans confirmation, « Effacer » avec confirmation ? Défaut : oui.
  4. Retirer « Activer un vertical » de la fiche (remplacé par l'offre) et garder « + Octroyer » jusqu'à la fusion de 1080 ? Défaut : oui.
  5. Mots courts des métiers (Cabinet, Distributeur, Microfinance, Assurance) au lieu des libellés du service ? Défaut : oui, table de l'écran ; « Plateforme » n'est pas proposé au changement.
  6. Les autres écrans (tableau de bord, assistant) gardent Distribution/Finance jusqu'à AP-58 ? Défaut : oui.
- ✅ **2026-11-24 — Les trois maquettes sont VALIDÉES par l'utilisateur**, avec les six réponses par défaut retenues : AP-57 et
  AP-59 d'abord, puis AP-55 une fois corrigée sa visibilité (Artifact version 2). Dans la version 1, la section était au fond de
  la fiche, sous le KYC. Elle est maintenant sous l'identité de la fiche, et « Installer l'offre » est une action de ligne de
  l'annuaire, du menu ⋮ et de l'écran Essais. PR #34 fusionnée. Code : AP-55 après STORY-1080, AP-57 après 1112, AP-59 après
  1114, toutes trois du groupe B.

- **2026-11-24 — Maquettes du cabinet FE-149, FE-150, FE-141 publiées, VALIDÉES PAR L'UTILISATEUR LE 24/11.** Prototype cabinet
  (`prototypes/prospera-prototype.html`), branche `lot6-maquettes-cabinet`. L'Artifact cabinet `9iBJj5jTd1552uNPpZDJiL` est
  illisible depuis ce compte (bascule de compte) : **nouvelle URL `https://claude.ai/artifact/FEn4wbM4pYPJYJ3uqLoBgp`**, version 1.
  - FE-149 : Atelier › « Factures » : déposer (vrai téléversement), lecture, relecture avec un seul bouton « Inscrire les 3 factures
    cochées », brouillard et journaux (valider, abandonner), renvoi des dossiers SMT vers les cahiers, refus nommés.
  - FE-150 : la marque « Repris de vos choix » (mémoire du dossier, du cabinet, compte par défaut, modifié, écarté) dans la relecture
    des factures et des cahiers ; « Choix mémorisés » en onglet du dossier et page du profil du cabinet, oublier avec confirmation.
  - FE-141 : Bilan › « Analyse » : 19 indicateurs calculés sur la liasse du prototype (assertés), lignes qui s'ouvrent, repères,
    incalculables, non applicable, et bloc des indicateurs de dette. Fiche FE-141 écrite.
  - **Écart backend à décider (FE-141)** : les paquets publiés `syscohada-revise@2.2` et `@2.3` ne déclarent AUCUN seuil
    (STORY-553 contenant seul) : aujourd'hui tous les verdicts sont « aucun repère déclaré ». La maquette dessine le verdict avec
    trois repères d'exemple, marqués. Peupler les repères est une story de sourcing (non écrite).
- ✅ **2026-11-24 — FE-149, FE-150 et FE-141 sont VALIDÉES par l'utilisateur**, avec les 7 réponses par défaut retenues ci-dessous,
  **sauf un ajout sur FE-149** : « me donner la possibilité de modifier directement » la facture à corriger. Rendu : tous les champs
  lus se modifient sur place, et l'écriture proposée se modifie directement dans son tableau (compte, débit, crédit, ajouter, supprimer,
  total et équilibre en direct, « Modifié par vous »). Artifact mis à jour (même URL). Statuts : FE-149 et FE-141 `ready-for-dev`,
  FE-150 `blocked` (attend STORY-1099).
- → C (24/11) : **l'édition libre des lignes d'une écriture de facture n'est pas servie** : `POST …/factures/lots/{lotId}/inscrire`
  n'accepte en correction que les montants, `compte`, `tiersId`, `journal`, `tva`, `compteDeTva`, `avoir`, `libelle`, `devise`, `dateEcriture`,
  `numeroFacture` ; les lignes sont dérivées (D-1097-8). Demande : `lignes[]` en correction, avec les contrôles de la saisie du brouillard
  (équilibre, comptes du plan propre, deux lignes au moins), et préciser que `inscrire` lève les signaux réparés par une correction. Ticket :
  `tickets/TICKET-BACKEND-comptabilite-ecriture-de-facture-modifiable-ligne-a-ligne.md` (GAP dans `sprint-status.yaml`) — ouverte.
- Questions posées à l'utilisateur pour la validation, avec la réponse par défaut :
  1. FE-141 : montrer les verdicts avec des repères d'exemple (marqués) tant que le référentiel n'en déclare aucun ? Défaut : oui ; le banc d'essai montre l'état réel.
  2. FE-149 : « Inscrire les 3 factures cochées » ne coche d'avance que les factures sans aucun avertissement ? Défaut : oui.
  3. FE-149 : l'onglet s'appelle « Factures » et le brouillard est une vue de cet onglet ? Défaut : oui.
  4. FE-149 : pièce illisible = « Redéposer une photo » seulement (pas de saisie à la main, absente du contrat) ? Défaut : oui.
  5. FE-150 : « Choix mémorisés » en onglet du dossier, page du profil du cabinet (lisible par tous, oubli réservé à l'administrateur) ? Défaut : oui.
  6. FE-150 : cahiers et écritures partagent le même écran de gestion de la mémoire ? Défaut : oui.
  7. FE-141 : pas de variation N / N-1 à l'écran (on ne recalcule jamais) ? Défaut : oui.

- **2026-11-24 — Le lot 6 de A change (consigne de l'utilisateur).** FE-150, AP-55, AP-57, AP-59 sortent du lot (lot 7) ;
  A prend la chaîne fiscale **323 → 320 → 322 → 328** (plan amendé, §3 et §4). Ordre : FE-149 → 323 → 320 → 322 → 328 →
  FE-141. Le financement reste après (l'utilisateur).
- **Passation (24/11) : C → A, `prospera-fiscal-service`**, accord de la session C (aucun travail en cours chez elle) ; A le
  rend à C à la fusion de 328 (ligne de passation ici). C prend 326 juste avant 1101, puis 315, 316.
- ⚠ Constat de la recherche du 24/11 : STORY-1101 dépend de 322, 326 et 328, qui n'existaient pas ; le tracker fiscal est
  périmé (315 → 350 `not_started` alors que 333, 334 et une partie de 335 sont couverts par 537 → 539, 688 → 691) ;
  `prospera-dossier-service` n'a plus rien d'ouvert pour le cabinet. Ids libres à partir de **STORY-1117**.
- → B (24/11) : deux résultats faux de `bilan-service` visibles à la démo du 15/01 : projection qui rembourse plus que la
  dette (`TICKET-BACKEND-projection-remboursements-non-plafonnes.md`, accepté par l'utilisateur le 19/11) et liasse
  rouverte lue avec `version: null` (`TICKET-BACKEND-liasse-rouverte-version-null.md`) ; à placer après 1080 — ouverte.

- → C (25/11, FE-158, `prospera-comptabilite-service`) — **ouverte, non bloquante** (l'écran tient sans) : (1) publier la tenue
  proposée (aujourd'hui une règle de l'écran : SMT ⇒ cahiers, sinon journal) ; (2) publier les droits de l'utilisateur sur
  comptabilite (`comptabilite:exercice:ouvrir`) pour griser le bouton d'avance ; (3) une route « exercice ouvert du dossier »
  (l'écran le lit dans dossier-service) ; (4) un message pour `REFERENTIEL_NON_DECIDE`, `REFERENTIEL_INCONNU` et les 403 (le
  serveur ne publie que le code) ; (5) `EXERCICE_NON_OUVERT` dès la sonde `GET …/lots` (aujourd'hui 200, le refus tombe au
  dépôt). À placer au lot 7 de C quand l'utilisateur l'ouvre.
- → B (25/11, AP-55) — ✅ **close (26/11)** : autoriser `Idempotency-Key` dans le CORS du BFF `admin-panel`, servi par admin-panel #44 (`0dfcf43`, `MNV-917`).
- → C (27/11, FE-097, `prospera-balance-service`, registre des immobilisations) — **ouverte, non bloquante** (la maquette est
  validée et l'écran tient sans ; envoyée sur consigne de l'utilisateur, « envoie cela à C ») : (1) la liste `GET …/immobilisations`
  ne porte ni l'amortissement cumulé, ni le net, ni la dotation de l'exercice : l'écran doit appeler `GET …/{id}/plan` bien par
  bien (15 appels sur le dossier de démo) ; (2) le registre ne sait pas dire qu'un terrain ne s'amortit pas (durée obligatoire,
  valeur résiduelle < valeur d'origine) : un indicateur « non amortissable » au contrat ; (3) pas de route de mise en service en
  lot : l'écran boucle, un appel par bien, et dit un refus partiel ligne par ligne ; (4) aucune durée usuelle par catégorie de
  bien (route chez C, contenu à fixer par le PO) ; (5) `compteAmortissement` et `compteDotation` sont obligatoires à
  l'acquisition et jamais proposés : l'écran les déduit (28 + suffixe du compte, 681). Détail dans `frontend-stories/FE-097.md`,
  « Écarts backend ». À placer au lot 7 de C quand il l'ouvre, avant le code de FE-097 si possible (le point 1 surtout).
- → C (27/11, FE-098, `prospera-balance-service`, plan d'amortissement) — **ouverte, non bloquante** (maquette validée le 27/11 ;
  s'ajoute aux points 1 à 5 de FE-097, dont le point 1 est en partie servi par le contrat annoncé en `edde498`) : (1) aucune
  route ne relit la dernière publication du tableau (l'aperçu est un `POST`) : l'écran ne sait pas dire « tableau déjà envoyé »
  à la réouverture ; (2) une balance qui porte une partie des dotations rend `NON_VENTILABLE` et rien ne s'écrit : pouvoir
  désigner la contrepartie (décision de produit prise : rien d'écrit d'office, l'écart montré) ; (3) `confrontation[].registre`
  ne dit pas si les biens sortis entrent dans le cumul à la clôture ; (4) l'exercice ouvert après celui de l'arrêté a-t-il sa
  ligne dans le plan ? À confirmer. Détail dans `frontend-stories/FE-098.md`, « Écarts backend ».
  **Mise à jour 08/12 (livraison de FE-098)** : (1) en partie servi (l'aperçu rend `idempotent` et `version` ; reste « tableau envoyé
  sans écriture » à relire) ; (2) reste ouvert (désigner la contrepartie) ; (3) et (4) levés par la lecture du code de balance-service.
- → D (27/11, FE-098, `prospera-bilan-service`, FE-125) — **ouverte, non bloquante** : la note 3 du Bilan ne cite pas sa source ;
  aucune route ne la rend avec le registre, l'empreinte et la version de la balance, ni n'accuse réception de
  `evenementTableau`. À prendre avec FE-125 ; à la livraison, confirmer avec A que le registre remplace la saisie de secours de
  FE-080 (lecture seule).
- → C (28/11, FE-084, `prospera-balance-service`, inventaire de clôture) — **ouverte, non bloquante** (maquette validée le
  28/11) : (1) aucune route ne relit un inventaire déjà enregistré : le stock final saisi n'est pas rendu au rechargement
  (`derniereSaisie` dans le canevas `GET …/inventaire`) ; (2) `DOTATIONS_A_REAPPLIQUER` et `PROVISIONS_FISCALES_A_REAPPLIQUER` :
  aucune route ne rejoue amortissements et provisions après l'inventaire, l'écran renvoie vers l'écran concerné (à confirmer) ;
  (3) si C le préfère à D : `margeCommerciale` dans l'aperçu `POST …/inventaire/appliquer` (`dryRun`). Détail dans
  `frontend-stories/FE-084.md`.
  **Mise à jour 11/12 (livraison de FE-084 ; balance-service est désormais à B)** : (1) reste ouvert → B : la version et la
  date d'un inventaire enregistré se retrouvent par la liste des balances, le stock saisi non ; (2) reste ouvert, l'écran renvoie
  aux écrans des immobilisations et du fiscal ; (3) sans objet : la marge est lue sur le compte de résultat de bilan-service.
- → D (28/11, FE-084, `prospera-bilan-service`) — **ouverte, non bloquante** : (1) le contrat ne rend aucune marge, seulement
  `effetResultat` : l'écran la déduit (ou C l'ajoute à l'aperçu, voir ci-dessus) ; (2) le contrôle `COHERENCE_STOCKS` de la
  liasse ne porte pas l'adresse de l'écran d'inventaire (`/atelier/inventaire`).
  **Mise à jour 11/12 (livraison de FE-084)** : (1) levé sans backend : `margeBruteN` du compte de résultat `dry-run`, lu
  sur la base puis sur la base + les écritures de l'aperçu ; (2) levé côté front (le lien est posé par l'écran sur `COHERENCE_STOCKS`).
- → B (28/11, FE-084) — **ouverte, non bloquante** : la lignée des versions d'une balance (« nouvelle version, d'origine
  Inventaire ») n'a ni route de lecture ni écran ; à ranger avec FE-125.
- → B (11/12, FE-084, `prospera-balance-service`) — **ouverte, non bloquante** : aucune route ne rend l'auteur d'une
  version de balance (`createdBy`) : à la réouverture, l'inventaire enregistré est dit avec sa version et sa date, sans « par
  Prénom Nom ». Avec le point (1) ci-dessus (`derniereSaisie`).
- → B (11/12, FE-116, `prospera-balance-service`) — **ouverte, non bloquante** : la date limite de dépôt d'une société au
  réel n'est jamais servie (`DATE_LIMITE_INDETERMINABLE`) : l'échéance `FORME_JURIDIQUE` du paquet n'est pas constatable dans
  le read-model de balance-service, alors que fiscal-service l'applique (STORY-316). L'écran dit « à confirmer » et le motif.
- → C (28/11, FE-116, `prospera-balance-service` routes `fiscal/*`, et paquet fiscal Togo) — **ouverte, non bloquante**
  (maquette validée le 28/11) : (1) la nature d'activité de la TPU n'est jamais proposée : sans elle `GET /fiscal/tpu` rend
  409 sans aucun chiffre ; (2) base du minimum forfaitaire : le paquet dit « dernier exercice clos », le moteur lit l'exercice
  liquidé — **question** : lequel fait foi ? (l'écran suit le moteur) ; (3) aucune route ne garde « j'ai vérifié les
  exonérations du minimum » ; (4) aucun acompte de TPU proposé, et l'`echeance` des versements de TPU peut-être absente alors
  que le paquet publie les quatre dates (LPF Art. 57) — à confirmer ; (5) date limite d'une société « à confirmer » dans le
  paquet (30/04 retenu), aucune pour une entreprise individuelle au réel ; paquet entier `a-valider-par-expert`, loi de
  finances 2023 seule ; (6) palier de la zone franche en hypothèse (10 ans retenu, source secondaire) ; (7) case H de la liasse
  vide en zone franche ; (8) aucune trace d'une relecture (le bouton n'écrit rien), si une trace est voulue. Détail dans
  `frontend-stories/FE-116.md`.
  **Mise à jour 11/12 (livraison de FE-116 ; balance-service est désormais à B)** : (1) l'écran pose la question au 409
  NATURE, rien n'est pré-coché, la demande reste ouverte ; (2) l'écran suit le moteur ; (5) aucune date n'est servie à une
  société au réel → B (ci-dessus) ; (3), (4), (6), (7), (8) inchangés.
- ✅ À A, lot séparé (décision de l'utilisateur, 28/11, FE-116 question 2) : aligner dans le prototype les acomptes de FE-112
  (612 500 F) et l'ancien onglet FE-051 (1 402 650 F) sur l'impôt du Bilan (160 000 F). FAIT le 29/11 : les acomptes de FE-112 sont calculés
  (quart de l'impôt 2025 du Bilan, 160 000 F, arrondi au millier = 40 000 F ; 4 échéances du paquet) au lieu de 612 500 F ; FE-116 garde ses
  58 000 F (acomptes de 2025, sur l'impôt 2024 de 234 000 F) : deux exercices, une règle. Les onglets de FE-051 (Résultat fiscal, Liquidation,
  Provisions) portent un bandeau : « Dossier importé de Sage (exemple), exercice 2024 », distinct de Kossi ; leurs 1 402 650 F ne sont plus ceux de Kossi.
- → C (29/11, FE-117, `prospera-balance-service` routes `fiscal/deficits`, `resultat-fiscal`, `liquidation`, et paquet fiscal
  Togo) — **ouverte ; le point 1 est à trancher AVANT le code de FE-117** (maquette validée le 29/11 ; les points 1 à 8 de
  FE-116 ne sont pas répétés) : (1) **le bornage n'est jamais retenu à la clôture** : c'est un paramètre de lecture non
  persisté (D-417-2) et `ConstatImputationDeficitsService.preparer` n'a aucun plafond, il constate toujours le maximum ; un
  utilisateur qui « garde 681 000 F pour plus tard » les perd à l'arrêté ; (2) garder du report est-il permis ? l'art. 101 dit
  « est déduit », le paquet laisse `imputationObligatoire: null` (« levier conseil fiscal ») — à trancher avec le fiscaliste de
  l'utilisateur ; (3) aucune route ne propose les pertes passées : l'écran relit `resultat-fiscal` exercice par exercice ;
  (4) amortissements réputés différés (art. 100) non suivis : ni durée, ni plafond, ni stock dans le paquet ; (5) « perdue »
  n'est pas un champ (c'est le `restant` d'une perte `perime`), sans effet au Togo (report illimité) ; (6) `exercicesImputation`
  donne les années consommées, pas les montants. Détail dans `frontend-stories/FE-117.md`.
  **Mise à jour 11/12 (livraison de FE-117)** : (1) RÉGLÉ dans la story (balance-service #207 : bornage enregistré,
  retenu à la clôture) ; (2) mention « règle à confirmer par le fiscaliste » à l'écran, avis attendu au mois de tests ;
  (3) balance-service ne packe que `togo@2026`, la proposition depuis une balance passée ne joue pas avant 2027 ;
  (4), (5), (6) inchangés.
- → C (29/11, FE-118, régime dérogatoire : `prospera-dossier-service` axes (STORY-492, 496 ; porteur exact du dépôt à confirmer)
  et `prospera-balance-service` moteur (STORY-901), paquet fiscal Togo) — **ouverte, non bloquante** (maquette validée le 29/11 ;
  les points de FE-116 et FE-117 ne sont pas répétés ; complète le point 6 de FE-116) : (1) `GET /pays/{code}` ne dit pas quels
  régimes sont servis (`PaquetFiscalPaysDto` n'a que `cle` et `annee`) ; (2) un agrément postérieur au début de l'exercice ne
  joue qu'à l'exercice suivant (`DATE_AGREMENT_POSTERIEURE_EFFET`) : la branche « agrément postérieur ⇒ année 1 » du moteur est
  donc inatteignable par cette route — **question** : est-ce voulu ? ; (3) aucune route ne publie début, fin et palier suivant
  de l'avantage : l'écran calcule les dates (proposition : `derogation.avantage { debut, fin, prochainPalier }`) ; (4) durée
  « de 10 à 15 ans selon le secteur » : le dossier ne porte ni secteur ni choix de durée, 10 ans retenus (contenu à fixer avec le
  fiscaliste de l'utilisateur) ; (5) conditions de maintien (80 % de la production exportée, retrait, reprise rétroactive) non
  suivies ; retirer = nouvelle décision `AUCUN` avec motif. Détail dans `frontend-stories/FE-118.md`.
  **Mise à jour 13/12 (livraison de FE-118)** : (1) RÉGLÉ dans la story (dossier-service #75 : `regimesDerogatoires`
  sur `GET /pays`) ; (3) RÉGLÉ (balance-service #208 : `GET …/fiscal/regime-derogatoire`, avantage daté) ; (2), (4), (5)
  restent à l'arbitrage du PO (décisions par défaut : comportement de l'API gardé et dit ; 10 ans retenus, « à
  confirmer » à l'écran ; conditions de maintien non suivies).
- → C (29/11, FE-077, `prospera-balance-service`, export de l'état de rapprochement, STORY-1020) — ✅ **close le 16/12** : (1) réglé par A (balance #211, route `…/rapprochement/etat/ranger`) ; (2) réglé par A dans le moteur d'export partagé (balance #217, décision de l'utilisateur du 16/12 : logo et couleur dès la 1.0). Demande d'origine :
  (maquette validée le 29/11) : (1) ranger la pièce exportée au dossier de révision : aucune route ni écran ne la reçoit
  (classement d'archives FE-151 bloqué) — l'écran le dit « pas encore disponible » ; (2) le moteur d'export ne lit ni le logo
  ni la couleur du cabinet (comme pour FE-038). Détail dans `frontend-stories/FE-077.md`.
- → B (29/11, FE-143, `document-service`, circuit des lots) — ✅ **close : servie le 01/12** (document-service #45, `GET lots?fonds=` et `fondsNumero` à `POST lots` ; vérifié le 23/12). Demande d'origine (maquette validée le
  29/11) : aucune route ne liste les lots (seuls `POST /lots`, `GET /lots/{id}`, `POST /lots/{id}/etat`) et un lot n'est rattaché
  à aucun client à sa création. Demande : un `dossierId` ou `fondsNumero` facultatif à `POST /lots` et un `GET …/lots?fonds=`.
  Sans cela l'écran ne montre que les lots dont une pièce est déjà au fonds. Détail dans `frontend-stories/FE-143.md` (écart 1).
- → D (29/11, FE-143, `notification-service`) — ✅ **close : servie par STORY-1166** (cloche et e-mail). Demande d'origine : les rappels par e-mail d'un original sorti et rendu
  en retard ne partent pas (le fait n'est pas consommé) ; à couvrir par STORY-1166 du lot 8 (cloche et e-mail des faits `ged.*`)
  si le fait du retard en fait partie. L'écran dit « bientôt », sans rien promettre. Détail dans `frontend-stories/FE-143.md` (écart 4).
- → B (29/11, FE-151, `document-service`, mémoire de classement, STORY-1100) — **ouverte ; points 2 et 3 à corriger avant le code**
  (maquette validée le 29/11) : (1) l'indexation ne garde pas l'origine du classement : ajouter un `indexation.source` facultatif
  (`MEMOIRE_FONDS`, `MEMOIRE_CABINET`, `LECTURE`, `SAISIE`) avec le `memoireId` ; (2) ⚠️ **fuite** : une suggestion `MEMOIRE_CABINET`
  et la liste du cabinet rendent `boiteId` et `cote` de la boîte d'un AUTRE client — ne pas les rendre pour l'étage `CABINET` ;
  (3) ⚠️ **fuite** : un bulletin de paie fait retenir le tiers (« Employé n° 1 ») et la liste du fonds, lisible avec
  `ged:piece:consulter`, le rend à tout membre — ne pas retenir le tiers d'une nature sensible, ou filtrer par `ged:sensible:consulter`.
  L'écran masque 2 et 3, mais la donnée part quand même au navigateur. Détail dans `frontend-stories/FE-151.md` (écarts 1 à 3).
- → C (29/11, FE-151, comptabilité, avec B) — **ouverte, non bloquante** : (1) la copie d'une facture comptabilisée ne porte que
  `origine.id` et `origine.empreinte`, pas l'exercice : confirmer que `GET /dossiers/{d}/pieces/{empreinte}/ecritures` suffit pour
  « Voir l'écriture », sinon ajouter `exerciceId` à `origine` ; (2) les factures qui attendent l'ouverture d'un fonds
  (`ged_factures_a_ranger`) n'ont pas de route de lecture (porteur B). Détail dans `frontend-stories/FE-151.md` (écart 4).
- → B (29/11, FE-144, `prospera-paiement-service` et rendu des PDF) — **ouverte, à servir avec STORY-1090** (maquette validée le 29/11) :
  (1) une créance dont le bénéficiaire est l'organisation du cabinet (`moduleAppelant: missions`), un lien de paiement vers le compte
  d'encaissement **du cabinet** seulement (jamais un compte de Money Vibes), le paiement partiel (`PARTIELLEMENT_PAYEE`) : absents ;
  à décider avec C : qui garde le crédit d'un avoir sur une facture déjà payée ; (2) qui rend la lettre et la facture en PDF figé
  (`document-service` ou `cabinet-service`), avec leur empreinte. Détail dans `frontend-stories/FE-144.md` (écarts 1 et 2).
- → C (29/11, FE-144, `prospera-cabinet-service`, STORY-1089 et 1090) — **ouverte, à lire avant d'écrire les fiches 1089 et 1090** :
  (1) publier les règles de calcul que l'écran ne doit pas deviner : TVA par ligne arrondie au franc, imputation d'un seul montant payé
  sur plusieurs factures, imputation du crédit d'un avoir sur la facture suivante, période d'une échéance d'abonnement, émission en lot
  atomique (numéros `HON-` consécutifs) ; (2) un fait `mission.signee` (ou une route) pour ajouter la preuve de mandat au journal du
  dossier ; (3) le PDF figé (avec B, point 2 ci-dessus). Le contrat de la fiche FE-144 est « à confirmer » : il a été déduit des AC.
- → D (29/11, FE-144, `notification-service` et droits) — **ouverte, non bloquante** : l'envoi du lien d'acceptation par e-mail et du
  code à six chiffres par SMS ; les droits `missions:*` à servir en attendant l'`auth-service` du lot 8 ; à décider avec A : la page
  publique d'acceptation (route hors garde de session ou petite app à part). Détail dans `frontend-stories/FE-144.md` (écarts 5 et 6).
- → console (29/11, FE-145, AP-53 référentiel social `social-tg`, porteur A) — **ouverte, bloque le cas de référence « heures
  supplémentaires » de STORY-1092** : la majoration des heures supplémentaires et la durée légale du travail n'ont aucune source dans le
  dépôt (« à compléter ») ; l'absence de plafond CNSS vient de l'utilisateur (24/11) sans texte cité. À sourcer avec le fiscaliste.
- → C (29/11, FE-145, `prospera-paie-service` et `prospera-fiscal-service`, STORY-1091 et 1092) — **ouverte, à lire avant d'écrire les
  fiches 1091 et 1092** : (1) barème `a-valider-par-expert` et méthode mensuelle D-348-7 sans texte propre ; (2) un seul calcul : la
  paie réutilise (ou appelle) `calcul-social.ts`, et les avantages en nature (Art. 26, 3°) n'y passent pas encore ; (3) mois partiel :
  prorata des jours calendaires sans règle sourcée, plancher SMIG appliqué au mois entier, à confirmer ; (4) à trancher : FR-21 interdit
  d'envoyer la situation de famille à la fiscalité, STORY-348 exige `personnesACharge` (la maquette envoie le nombre seul) ; (5) avec B :
  numéro attribué à la clôture, PDF figé du bulletin et livre de paie PDF et Excel (SHA-256). Détail : `frontend-stories/FE-145.md`.
- → D (29/11, FE-145) — **ouverte, non bloquante** : « Prévenir l'associé » quand la paie est prête à clôturer (`notification-service`) ;
  droits `paie:*` à servir en attendant l'`auth-service` du lot 8 ; trace de l'affichage du n° CNSS au journal du dossier (avec C).
- → C (30/11, bloc comptabilité FE-159 → FE-165, `prospera-comptabilite-service` et `prospera-balance-service`, STORY-1143 → 1164)
  — **ouverte, à lire avant d'écrire les fiches backend** (maquettes validées le 30/11) : aucune route de ces épics n'existe sur
  `origin/dev` ; les contrats des sept fiches sont « à confirmer ». Points principaux : table d'imputation des flux et route de
  validation en lot (FE-159) ; périodes, contrôles avant clôture, régularisations et contrepassation, droit de rouvrir (FE-160) ;
  balance âgée en hors taxes (STORY-968 rend du TTC), comptes 192 / 1988, natures HAO (FE-161) ; journal `MONNAIE_ELECTRONIQUE`,
  sous-comptes 552-xx, table des coupures BCEAO à confirmer (FE-162) ; empreinte du fichier des écritures publiée avec la tête de la
  piste, XLSX à décider (FE-163) ; balance N-1 servie avec ses lignes, route de dépôt au dossier de révision (FE-164, avec B pour
  `balance-service`) ; formules des délais et de la prévision à 30/60 jours, PDF figé du reporting (FE-165). Détail : sections
  « Écarts » de `frontend-stories/FE-159.md` → `FE-165.md`.
- → B (30/11, bloc FE-159 → FE-165) — **ouverte, non bloquante** : fait « encaissement affecté » (FE-159) ; qui publie le fait des
  factures d'honoraires (`ventes-service` ou `cabinet-service`, avec C) ; STORY-1156 attend deux relevés réels anonymisés par
  opérateur (Mixx by Yas, Moov Money : geste de l'utilisateur), frais Mixx de retrait et TAF non publiés (FE-162) ; signature à deux
  et PDF figés via `document-service` (procès-verbal de caisse, lettre au client, reporting) ; lignes de la balance N-1 (FE-164).
- → D (30/11, bloc FE-159 → FE-165) — **ouverte, non bloquante** : nommer les droits des nouveaux gestes (valider les écritures
  proposées, clore et rouvrir un mois, déprécier et provisionner, arrêter la caisse et signer, ouvrir/fermer un portefeuille,
  lever une anomalie, préparer/revoir/terminer la révision, écrire le mot et envoyer le reporting) ; consommateur de l'événement de
  clôture du mois ; envoi du reporting par e-mail (WhatsApp non disponible), adresse du dirigeant et canal choisi au dossier ;
  date de dépôt de la TVA (mensuelle ou trimestrielle) au paquet fiscal.
- → D (30/11, bloc FE-166 → FE-172, lot 8 de D : STORY-1171 → 1180, 1173, 1203 → 1207) — **ouverte, à lire avant d'écrire les
  fiches backend** (maquettes validées le 30/11 ; contrats « à confirmer » dans les sept fiches) : (1) double authentification : vrai
  TOTP, limite d'essais (5, puis 15 min), jeton de défi entre mot de passe et jetons, e-mail au membre réinitialisé (FE-166) ;
  (2) espace client : nom du rôle salarié (`CLIENT_SALARIE` supposé), SMS, tâche planifiée des relances (3 j avant, 2 j après, puis
  hebdo, 3 au plus), notifications de mention, routes `/espace-client/…`, politique de mot de passe (FE-167, FE-168) ; (3) import :
  clé de reconnaissance d'une pièce, import partiel (les prêtes partent), limites de taille et d'encodage (FE-169) ; (4) règles :
  priorité égale à départager, volume et durée de l'essai sur l'historique (FE-170) ; (5) actions en masse : contrat
  `…/ecritures/actions-en-masse`, une ligne de piste par écriture citant l'action (FE-171) ; (6) récurrentes : planificateur
  idempotent par modèle + période ; lecture par l'assistant : contrat, coût, confidentialité (avec Dev A, `prospera-ia-service`
  absent) (FE-172) ; (7) **mois clos, règle commune retenue** : refus nommé, puis report au 1er du mois ouvert d'un geste explicite,
  jamais de redatation silencieuse (STORY-1206, 1173, 1205 et le refus serveur côté C pour la comptabilité).
- → B (30/11, bloc FE-166 → FE-172) — **ouverte** : `auth-service` : état intermédiaire du login (second facteur) et rôles
  `CLIENT_DIRIGEANT` / salarié limités à leur dossier ; BFF : reporter le `User-Agent` sur les routes du second code et de l'activation
  (elles ouvrent une session) ; `document-service` : empreinte SHA-256 du contenu, format HEIC des iPhone, lien pièce ↔ ligne de
  demande ; `comptabilite` : `GET …/ecritures` ne porte ni l'origine ni le fait source (filtre `origine` à étendre : IMPORT, REGLE,
  RECURRENTE, MODELE) ; la mémoire des choix doit savoir qu'une règle la précède ; STORY-1158 dont l'import lit la forme.
- → D (30/11, bloc FE-173 → FE-178, lot 8 de D : STORY-1181 → 1189, EPIC-279 et EPIC-280) — **ouverte, à lire avant d'écrire les
  fiches backend** (maquettes validées le 30/11 ; contrats « à confirmer » dans les fiches) : (1) temps passé : saisie et chrono,
  validation hebdomadaire du collaborateur puis verrou de l'associé, budget d'heures par mission ; droits `temps:saisir`,
  `temps:valider` (FE-173) ; (2) deux taux par collaborateur (facturé, coût de l'heure), une heure ne se facture qu'une fois,
  rentabilité réservée à l'associé, « pas encore facturé » distinct d'une perte (FE-174) ; (3) prospects : droits `prospects:*`,
  « gagné » seulement à la signature de la lettre (jamais par un clic), ouverture du dossier pré-rempli (FE-175) ; (4) devis et
  proforma de la PME : acceptation par code SMS sans compte (patron du lien de 1089 : usage unique, expiration, signataire
  déclaré), transformation en facture sans trou de numérotation, avoirs en série `AV-` de `prospera-ventes-service` (FE-176) ;
  (5) récurrentes : planificateur idempotent par modèle + échéance, facture créée en brouillon ; relances avant, à et après
  l'échéance, arrêt au paiement complet, paiements partiels ; `facture.emise@1` émis sans `dossierId` côté PME ⇒ rattachement au
  dossier du cabinet à définir pour les écritures proposées (FE-177) ; (6) installation de l'offre « facturation » chez la PME
  par le cabinet, sans accord préalable du client (choix par défaut) ; prix et payeur NON fixés par l'utilisateur.
- → C (30/11, bloc FE-173 → FE-178 + AP-63, lot 8 de C : STORY-1208 → 1211, EPIC-282, `prospera-paiement-service`) — **ouverte** :
  (1) parrainage jamais validé à la création du compte (premier paiement + 30 jours sans remboursement), version du programme
  figée à la naissance du parrainage, plafond annuel de 12 mois gagnés ; (2) rattacher un code jusqu'au premier paiement et
  annuler avant J+30, motif obligatoire et tracé (AP-63) ; (3) refus en phrases à l'écran, codes (`PARRAINAGE_TROP_TARD`,
  `AUTO_PARRAINAGE`…) dans les seules notes de conception ; (4) côté comptabilité : `budgetMinutes` sur la mission, ligne de
  facture d'honoraires de type TEMPS, montant encaissé HT pour la rentabilité (FE-174).
- → B (30/11, bloc FE-173 → FE-178 + AP-63) — **ouverte** : droit `parrainage:gerer` au catalogue des permissions (profil
  « Équipe commerciale » de la console) et relais du BFF admin ; NIF inconnu de `paiement` au moment du parrainage ; rôles
  CLIENT (dirigeant) pour l'acceptation des devis et « Mes ventes » sur téléphone ; envoi des SMS (code d'acceptation,
  relances) ; dépendances entre offres (« facturation » installable seule chez la PME) au moteur d'installation.
- → B (30/11, bloc console AP-50 → AP-53, validé le 30/11) — **ouverte** : (1) `platform-catalog-service` ne sert que des paquets
  (`POST/GET /catalog/admin/referentiels`, `PATCH …/:code/:version`) : il faut UN mécanisme de référentiel à contenu éditable pour
  les trois familles `exigences-bancaires-uemoa`, `modele-lettre-mission`, `social-tg` (brouillon, date d'effet, une seule version
  programmée, version publiée figée, comparaison, source par publication ou par valeur, état « à confirmer » / « à relire »,
  relecture tracée qui ne couvre pas la version suivante) ; (2) droits `exigences-bancaires:publier`, `modele-lettre:publier`,
  `referentiel-social:publier` au catalogue des permissions (avec D) et relais du BFF admin ; (3) archivage (AP-51, routes de
  STORY-1125) : compteur « archives scellées » absent, nom du cabinet à joindre depuis l'annuaire, forme de `posePar` à confirmer.
- → C (30/11, bloc console AP-50 → AP-53) — **ouverte** : (1) `bilan-service/financement` ne lit aucune exigence bancaire : publier
  la version 1 (D-L8-3) puis lire la version en vigueur (STORY-1085, 1105) ; conditions des pièces (`SI_MATERIEL`,
  `SI_CA_A_JUSTIFIER`, `SI_JEUNE_SOCIETE`) à confirmer ; (2) `prospera-cabinet-service` (lot M1) lit la version en vigueur du modèle
  de lettre, garde son numéro dans la lettre et sert la liste des informations connues ; le composeur FE-144 lira ce modèle au lieu
  de porter ses phrases (A au codage) ; (3) `prospera-paie-service` lit `social-tg` en vigueur à la date du bulletin et garde son
  nom et son empreinte dans le bulletin clôturé ; aucun taux dans le code (AC-1 de 1092).
- → D (30/11, bloc console AP-50 → AP-53) — **ouverte** : l'alerte `ged.quota.depasse` n'est pas consommée par `notification`
  (« Money Vibes en est prévenu » d'AP-51 pas encore vrai) ; notifier les cabinets d'une nouvelle version d'un référentiel publié ;
  les trois droits `…:publier` avec B.
- ✅ (fait le 29/11 : 4 crédits = 12 000 000, 3 débits = 4 500 000, « Reste à pointer » 7, « Restent en écart » et « au total » 13 ; équation et dates inchangées ; `window.__lot7corr.verifier()` vide) À A, avec l'alignement des impôts de FE-116 (lot séparé) : rendre cohérent l'écran de rapprochement de démo (FE-049) —
  l'équation donne 12 000 000 de crédits et 4 500 000 de débits non rapprochés, « Les écarts de mars » n'en chiffre que
  5 200 000 et 1 355 000, « Reste à pointer » dit 7 lignes — et noter que la démo du rapprochement est en 2026, la liasse en 2025.
## 2026-12-03 — CORRECTIFS-2-ter (STORY-1218)

- PR fusionnées : fiscal-service #102 (f501abc), dossier-service #69 (207e1a6), balance-service #192 (3f9c6ff) et #193 (84e30dc), frontend-expert-comptable #75, recette #41.
- 14 gates rejoués sur pile neuve, images reconstruites depuis `origin/dev` : 13 verts, `financement` rouge (PRET exige un projet financé complet et des pièces, MNV-1104/1107 ; écrans à faire, FE-142 et suivantes).
- Pièges : `.env.local` du front sans les URL comptabilité et fiscalité ; comptabilite-service sans CORS ; fenêtre de l'IdP (5 connexions par minute, pause de 65 s dans `plan-comptable`) ; course de projection Kafka (`lecture-statuts` attend le dossier chez balance) ; fins de ligne CRLF (jamais commitées, `git checkout -f`).
- À poser par l'utilisateur : le secret `VOISINS_TOKEN` (lecture des dépôts voisins) dans dossier-service et balance-service pour que la comparaison tourne en CI.

## 2026-12-04 — CORRECTIFS-3 (STORY-1219)

- PR fusionnées : fiscal-service #103 (695e709), frontend-expert-comptable #76 (1f3d551), #77 (1791bb1), #78 (b756457).
- Passe unique des 15 gates sur dev fusionné, pile neuve : 1re passe 12/15 (`depot`, `export`, `memoire` rouges), défauts corrigés et fusionnés, **passe complète rejouée : 15/15 verts** (tableau dans STORY-1219).
- Défauts : le login rendait un 429 de l'IdP « Identifiants invalides » (corrigé à la source, 3 tests) ; gate `depot` périmé depuis FE-095 (le sens de la réponse se choisit d'abord) ; deux e2e (`import-sage`, `atelier-saisie`) perdaient une course contre `?dossier=` ; `correctionProposee` n'existait pas côté fiscal (conservée et servie à l'octet).
- Pièges : **`GATE_CLASSEUR`** absent = le gate `depot` SAUTE l'étape du classeur (vert qui ne prouve rien) ; `TRANSITION_PAR_BANQUE` (la remise se fait banque par banque) ; les préconditions de PRET (projet financé, pro forma adossé à une pièce, pièces bancaires) sont **posées par les API** dans le gate, leur saisie à l'écran viendra avec FE-142 et suivantes ; **fiscal-service n'a pas de CI GitHub** ; le formulaire de rejet n'a **pas de champ pour la correction proposée** : il faut d'abord une maquette, le gate passe par l'API fiscale ; un `export` rouge à la 1re passe n'a pas été reproduit.
- → À ouvrir : CI GitHub de fiscal-service ; maquette du champ « correction proposée » ; secret `VOISINS_TOKEN`.

## 2026-12-06 — CORRECTIFS-4 (STORY-1220)

- PR fusionnées : frontend-expert-comptable #79 (`824933d`), #80 (`f7d6ae1`), #81 (`3e8b3ae`) ; maquette prospera-stories #1290 (`9c52c35`).
- Champ « correction proposée » au formulaire de rejet : maquette puis écran, gate `rejet` (saisie à l'écran, relue à l'octet). Route fiscale relue : aucun défaut.
- **Rouge `export` élucidé** : Next 16 + `router.replace` sur une page préchargée remet l'URL sans `?balance=` ; corrigé par `history.replaceState` (sonde : 25/25 rouges avant, 3/3 verts préchargements coupés, 12/12 verts après). Le gate rejouait le clic toutes les 2 s, ce qui relançait la navigation.
- Deux gates durcis (`seConnecter` : hydratation ; `lecture-statuts` 3e test : projection Kafka). **Passe unique : 15/15 verts, 3e passe, pile neuve** (tableau dans STORY-1220) ; deux gates joués en même temps sur la même pile se font rougir.
- Pièges : coupure réseau et arrêt de Docker au milieu de la passe (rejouée en entier) ; `.env.local` à copier dans un worktree neuf ; autres `router.replace` de paramètres d'URL (dossier actif, filtres) non sondés.
- → À ouvrir : sonder les autres écritures de paramètres d'URL par `router.replace` ; CI GitHub de fiscal-service ; `VOISINS_TOKEN` (dossier-service #70 a pris les clés de déploiement).

## 2026-12-06 — CORRECTIFS-4-bis (STORY-1221)

- PR fusionnée : frontend-expert-comptable #82 (`8e9f142`, mergedAt 2026-12-06T19:25:44Z).
- Refus `TEXTE_REJET_INVALIDE` joué dans le gate `rejet` versionné (serveur qui refuse, phrase sans code, texte corrigé déposé) ; mutation rouge sur la vraie pile.
- Toutes les écritures de paramètres d'URL sondées avec préchargement actif : **2 rouges corrigés** (filtre « Mes dossiers » du portefeuille, `from` de la connexion), `changerDeDossier` (sans appelant) corrigé par précaution, 6 cas verts prouvés (nouveau gate `parametres-url`, pas « Ouvrir le dépôt » dans `obligations`). Table complète dans STORY-1221.
- **Passe unique 16/16 verts**, pile neuve ; la 1re passe avait un rouge `profil-rattrapage` dû à l'expiration du lancement de Chromium (0,6 Go libres) : rejouée en entier.
- Pièges : un paramètre d'URL de la même page s'écrit par `history.replaceState`/`pushState` (`@/lib/navigation/ecrire-url`), jamais par `router.replace` ; l'URL se lit au geste ; `next dev` et vitest ne préchargent pas, seul `next start` voit le défaut ; une liasse ne passe à « Validée » qu'après levée de `BASE_PROVISOIRE` en motivant.
- → Non prouvé : « Affecter » de l'écran des états (fixture manquante). À ouvrir : `VOISINS_TOKEN`, CI GitHub de fiscal-service.

## 2026-12-06 — AUTEUR-PARTOUT (STORY-1222)

- PR fusionnées : balance-service #194 (`e1b39ed`, 04/12 12:12Z), kyc-service #31 (`1d9e6d3`, 04/12 12:04Z), fiscal-service #104 (CI GitHub, `e10d72d`, 06/12 21:10Z), frontend-expert-comptable #83 (`858d387`, 06/12 21:50:24Z), docs stories (cette PR).
- Toute date d'acte du cabinet dit « par Prénom Nom » (balance validée, liasse, dépôt, KYC, financement, obligations) ; KYC revu par la plateforme : « par l'équipe Prospera ».
- Défaut corrigé : l'écartement d'une obligation affichait le userId brut. CI fiscal : 31 problèmes de lint préexistants corrigés.
- Preuves : « Affecter » (États) et bouton de la carte « suite » (Obligations), mutations rouges sur la vraie pile ; **passe unique 18/18 verts**, pile neuve depuis dev fusionné.
- Pièges : un compte « non affecté » réel ne peut être déposé que s'il est au plan sans ligne à la table de passage (ex. compte 25) — un compte inconnu est refusé au dépôt ET à la validation ; la garde de dossier rétablit `?dossier=` plus tard, donc prouver la PREMIÈRE adresse (`framenavigated`) ; `gen:api` génère 57 000 lignes de dérive (ne pas le lancer pour 2 champs) ; `.env.local` à copier dans un worktree neuf avant `npm run build`.
- → À ouvrir : ancre `#compte-…` sans cible dans la table de passage.

## 2026-12-06 — CORRECTIFS-5 (STORY-1223)

- PR fusionnée : frontend-expert-comptable #84 (`7641acb`, mergedAt 2026-12-06T23:36:28Z), CI verte ; maquette stories (cette PR).
- « Affecter » (États) : le compte voyage par `?compte=` (pas d'ancre), la table de passage le met en évidence et défile jusqu'à lui ; mutation rouge sur la vraie pile.
- Types de l'API régénérés (10 services) : **bruit d'outil nul** (régénération idempotente), dérive = **évolution réelle du contrat** ; écarts corrigés côté front : `banques[]` (banque null plantait), `DECAISSE`, `REFERENCE`, `MISSION_SIGNEE`, `frais`/`commissions`, `ValeurIndicateurDetteDto` (cast retiré), fixtures.
- **Passe unique 18/18 verts**, pile neuve depuis dev fusionné.
- Pièges : `gen:api` exige AUSSI `expert-comptable` (:3000), absent de la pile de recette — le construire depuis `origin/dev`, le lancer avec `NODE_ENV=production` (override), sinon `pino-pretty` manque et il redémarre en boucle ; `prettier --write` reformate des lignes sans rapport (dépôt non prettier-propre) : ne pas l'appliquer aux fichiers existants ; un `Record<string, never>` lisible comme dérive est en fait le ticket des objets imbriqués non typés.
- → À ouvrir : campagne `TICKET-BACKEND-objets-imbriques-non-types-dans-l-openapi` (~150 propriétés, 7 services) ; un garde-fou « types périmés » en CI (la dérive de 57 000 lignes s'était accumulée sans alarme).

## 2026-12-07 — CORRECTIFS-6 (STORY-1224)

- PR fusionnées : frontend-expert-comptable #85 (`3c8dea1`, 2026-12-07T16:49:30Z) et #86 (`6822f99`, 2026-12-07T19:06:25Z) ; services : auth #67, bilan #213 + #214, catalog #129, dossier #71 + #72, kyc #32, balance #196 + #197 + #198, document #55 + #56, expert-comptable #12, comptabilité #44 + #45 + #46 (CI GitHub) + #49, fiscal #105 + #106.
- OpenAPI typée à la source : 142 `Record<string, never>` réels → 0 (bilan 82, fiscal 19, dossier 14, catalog 10, auth 5, comptabilité 5, document 4, kyc 3) ; lecteurs dédiés du bilan et de l'atelier supprimés (≈ 975 lignes avec leurs tests).
- Garde-fou CI : clichés copiés comparés à l'`openapi.json` de `dev` des dix services (clés de déploiement lecture seule `VOISIN_CLE_*`) ; preuve rouge (run 47865237775) puis verte (47869106229).
- Défauts corrigés à la source : deux `FichierArchiveDto` en un schema (fiscal, le front perdait `url`) ; document servi dépendant de l'ordre de chargement (description d'une propriété recopiée sur une énumération partagée, 27 écarts dans 5 services) ; CI de comptabilité et huit tests du socle périmés par le plan officiel (STORY-1142).
- **Passe unique 18/18 gates verts** sur pile neuve depuis `dev` fusionné, `gen:api --verifier-pile` 10/10.
- Pièges : `git show origin/dev:chemin` sous Git Bash est réécrit en chemin Windows (poser `MSYS2_ARG_CONV_EXCL="*"`) ; le comparatif ignore `info` (une mutation de `info.version` ne rougit pas : muter `components.schemas`) ; un `docker build` peut ne rien charger (« No output specified ») : `--load`, et vérifier la date de l'image avant de croire une pile neuve ; `eslint` de bilan-service manque de mémoire sans `NODE_OPTIONS=--max-old-space-size=6144` ; les hooks de barils recréent des `index.ts` non suivis : les purger avant tsc/build.
- → À ouvrir : bilan-service n'a aucune CI GitHub ; `prospera-stories` et `bilan-service` du poste sont en retard sur `origin` (tests voisins du poste rouges en local seulement).

## Questions à l'utilisateur ou au PO

- **Parcours réel du dossier de financement (2026-11-21), avec le choix retenu par défaut** (aucune ne bloque l'écriture des fiches) :
  1. **Types de fichier et taille** : PDF, JPG, PNG, DOCX, XLSX, **20 Mo** par fichier (D-1104-9). Défaut : ceux-là.
  2. **Brouillons chiffrés du projet** (CA du camion, marge, charges) : la maquette en montre ; le serveur n'invente aucun chiffre et
     les tire d'un « modèle de projet » du référentiel AP-50 quand il existe (D-1111-1). Défaut : saisie par le cabinet, sinon rien.
  3. **Ordre générer, figer, marquer prêt** (celui de la maquette) : il amende l'AC-5 de 1086 (« générer exige `PRET` ») ; figer
     exige les exigences bloquantes remplies, et une modification après le figement périme la version (1086, AC-7). Défaut : l'ordre de la maquette.
  4. **Valeurs de démonstration à faire confirmer par une banque avant la première vente** : taux indicatif 12 %, assurance 0,30 % par
     an, décotes par défaut (30, 40, 50, 0, 28 %), repères d'apport et de couverture, seuils de crédibilité. Défaut : celles des fiches.
  5. **Les documents que la maquette montre et que 1109 ne couvre pas** (déclaration de patrimoine, modèle de CV, formulaires de la
     banque, bilan d'ouverture) : fiches maintenant ou plus tard ? Défaut : plus tard (nommés).

- **Réponses du 2026-11-18** : voir « État », lot 4 (D-923-1 renversée ; D-928-3 remplacée par STORY-1082 ; D-926-2,
  D-926-6 et la lecture du fichier déposé de 300 confirmées). **Restent retenues par défaut, sans réponse** : D-923-2,
  D-924-1, D-925-1, D-927-3, D-929-1, D-929-2 ; la question de B (970) « rouvrir N quand N+1 est OUVERT » (défaut :
  rien ne change chez A). **Pièces attendues de l'utilisateur, pas de sitôt (18/11 : on avance sans)** : le texte de la loi 2011-018 (901) ; l'avis d'un
  fiscaliste sur les deux lectures de 568.

- **STORY-300** : le mode de compatibilité par rôle des droits fiscaux (TENANT_ADMIN = tout, TENANT_USER = préparer)
  reste-t-il, et jusqu'à quand ? **Retenu par défaut (2026-11-15)**, selon la règle de l'utilisateur : « appliquer ce
  que A recommande, contestable après coup ».
  - Le mode reste jusqu'à la fusion de STORY-902, qui y met fin : un jeton sans droit fiscal est alors refusé.
    ✅ **Fait le 2026-11-15** : auth #37, puis fiscal #43.
  - STORY-902 attribue d'abord les droits `fiscalite:*` aux rôles du cabinet existants, pour que personne ne perde
    l'accès.
  - STORY-902 garde donc sa place (n° 5 du lot), sans attendre 313 et 314.
- **STORY-300, lecture du fichier déposé** : `GET /depots/:id/fichier` et `/audit` n'exigent que le rôle. Tout membre
  du cabinet lit donc le fichier déposé. **Retenu par défaut : on garde**, conformément à la règle d'or de 300 (la
  lecture suit le rôle). Si le PO veut un droit `fiscalite:declaration:lire`, il le dit.
- ✅ **Production : le seed du catalogue** — **réglée par STORY-940** (catalogue #49, recette #20 ; semis
  corrigé, migration pour les bases existantes, contournement de la recette retiré). Constat d'origine (STORY-901) : Le catalogue n'autorise aucun paquet `fiscal-tg-*`
  pour le module `declarations`, puisque `fiscalite` est retiré de l'offre. L'octroi échoue donc en
  `422 REFERENTIEL_INCOMPATIBLE`, et fiscal-service ne recevrait aucun paquet en production. La recette contourne
  par `PATCH /admin/modules/declarations`. **Demandée par l'utilisateur le 2026-11-15** : à faire **après le lot de
  B**, dans `prospera-platform-catalog-service` (dépôt de B) : corriger le seed, puis retirer le contournement de la
  recette.

## CORRECTIFS-7 (2026-12-08, STORY-1229)
- bilan-service a enfin une CI (#216) ; le lint type-checké exige `--max-old-space-size=6144` ; le test e2e `openapi-contract` n'avait pas été rejoué depuis CORRECTIFS-6 (37 opaques attendus, 0 servis).
- Les tests qui lisent un voisin : `test/voisins.ts`, variables `PROSPERA_STORIES` / `PROSPERA_PLATEFORME` / `BILAN_SERVICE_DIR`, `VOISINS_REQUIS` (liste). Les copies de `prospera-plateforme` sont épinglées à une ÉTIQUETTE (`garde-etat-publie-v1`, `series-v1`) : la CI archive l'étiquette. `prospera-stories` est public.
- Un manifeste annoncé dans stories avant la fusion du service (STORY-1145 le 07/12) rend `module.manifest.spec` rouge contre un voisin à jour : c'est le comportement voulu, la fusion du service le remet au vert.
- → coordinateur : poser `VOISIN_CLE_PLATEFORME` (lecture seule sur prospera-plateforme) dans bilan-service, balance-service et comptabilite-service.

## Dette relevée

- **Lot 2 (918, 2026-11-16)** :
  1. **Ingestion de balance** : le service d'ingestion autorise encore l'organisation par `OrgBalanceEntitlement` (identité
     de service, que la garde partagée ne modélise pas : `identite: 'UTILISATEUR'` seulement). À reprendre quand la
     matrice aura une identité de service (D-918-5).
  2. ~~**`double-lecture.ts`** (balance, bilan, fiscal) : `decisionAncienne`, `memeDecision`, `libelle` ne servent plus
     depuis 918 ; copies identiques laissées en place, à retirer ensemble.~~ **Faite par STORY-922 (2026-11-17).**
  3. **Recette `cabinet-moteur`** : installe par le `PUT` de la console (plan `CONSOLE_PUT`) — **éprouvée et écrite par STORY-929 (D-929-1) ; reste ouverte, portée par STORY-1080** ; passer à
     `POST /installations` quand balance et bilan serviront leurs routes de vérification (C13, D-918-4). **Import et effacement servis par STORY-928 (2026-11-17) ; restent les `verifications/…`** (STORY-929).
  4. ~~**BFF** : `PATCH /dossiers/{id}` (916) n'est pas relayé pour le collaborateur ; le 409 de version doit rester muet
     côté écran.~~ **Faite par STORY-923 (2026-11-17).** Reste : la console doit migrer vers les routes d'installation (lot de D).
  5. ~~**Fiche dossier, surface 2 (complétude)** : ouverte.~~ **Faite par STORY-924 (2026-11-17)**, ticket « trois surfaces » fermé. Reste le relais BFF de la complétude, à la demande de l'écran.

- **Mise en service des invitations (569)** : poser `JETONS_DE_SERVICE` dans fiscal-service, `NOTIFICATION_*` et
  `ESPACE_DECLARANT_URL` (fiche 569). Écrit jusqu'ici dans la relecture finale seulement.

- **Audit fiscal (299)** : la suppression de la **dernière** entrée d'une chaîne est indétectable. Seul le rôle
  find+insert du compte l'empêche. L'ancre externe (empreinte de tête publiée) sera à décider avec la spine fiscale.

## FE-097 — registre des immobilisations (2026-12-08)
- 19/19 gates verts en une passe sur pile neuve, mais seulement à la 4e : une pile neuve propage par Kafka ; une analyse de balance lancée juste après la création du dossier reçoit « Réessayez dans un instant » et les gates l'ignoraient (`analyse`, `etats-affecter`, `immobilisations`). Helpers `analyserAvecPatience` / `attendreLAtelierDuDossier` dans `e2e/gate/ecran.ts`.
- `factures` : la ligne de tiers copiée avant que le tiers existe n'avait pas de `tiersId` → `TIERS_REQUIS` ; le tiers du champ prime (`lignesAvecLeTiers`).
- Le CI du front compare les clichés copiés à `origin/dev` des services : ils étaient périmés (bilan, comptabilité, fiscal) ; `npm run gen:api -- --copier <dossier>` avec les `openapi.json` de `git show origin/dev:openapi.json`.
- `.env.local` du front n'est pas versionné : à copier d'un autre worktree pour `npm run build`.
- Les 5 champs d'amortissement ne sont plus requis par l'OpenAPI : le test e2e `openapi-contract` en tenait la liste.

## FE-098 — plan d'amortissement et dotations publiées (2026-12-10)
- 20/20 gates verts (24 tests) en une passe sur pile neuve (10/12, 13:35 → 15:10) ; PR #91 (`6a1b567 → ef5bd10`), qui remplace #89 (conflit du cliché comptabilité avec FE-179 ; rebase dans une nouvelle branche, sans push forcé) ; aucun défaut de backend (contrat de balance-service #200 suffisant).
- Le `:3100` était tenu par le front de C pour sa propre chaîne de gates : front du gate servi en `:3101` (config Playwright locale non versionnée) ; deux gates avaient `:3100` écrit en dur (`obligations`, `parcours-cabinet-dossier`), ils lisent désormais `baseURL`.
- **Première passe sur le nouveau poste rouge (09/12), pile du gate incomplète, pas le code** : (1) le `.env` de la racine du poste fixe `CORS_ALLOWED_ORIGINS` à 3100 et 3110 et prime sur la plage 3100-3120 du compose racine : un front en `:3101` est refusé par auth, dossier et catalogue (« Nouveau dossier client » jamais affiché) ; exporter `CORS_ALLOWED_ORIGINS` dans le shell qui lance `docker compose`. (2) Le catalogue de la recette n'a pas `declarations=http://fiscal-service:3012` dans `INSTALLATION_SERVICES` : le plan de `declarations` reste `EN_ATTENTE` (`paquet-fiscal-publie` NON_EXECUTEE, `SERVICE_NON_CONFIGURE`) ; l'ancien poste le posait par `c2-override.yml`. (3) `GATE_PIECES_DIR`, `GATE_PIECES_C1_DIR`, `GATE_CLASSEUR_SANS_NIF` et le classeur au NIF `7100123456` : tout est dans `prospera-recette`, branche `passation-groupe-a`, `passation/groupe-A/outillage` (pièces C1 régénérées par `gen_c1.py`, qui demande numpy, pillow, reportlab).
- **Poste chargé (≈ 450 Mo libres)** : des ECONNRESET vers les ports publiés (le refresh du BFF tombe et renvoie à `/login`) et une lecture OCR de plus de 60 s (l'écran cesse d'interroger). Réponses : `lecture-statuts` fait « Vérifier à nouveau », `pile.appel` rejoue après une pause (commit de #91) ; sur le poste, front du gate et Playwright sans keep-alive (`NODE_OPTIONS=--require sans-keepalive.cjs`, `undici` `pipelining: 0`) et chauffe des ports avant les gates. Sous `MSYS_NO_PATHCONV=1`, `curl -o /dev/null` échoue (code 23) : rediriger la sortie.
- **Démarrage de la pile sur poste chargé** : `up` de 13 min et kafka « unhealthy » (sa sonde lance une JVM qui dépasse 10 s) ; un `up` qui abandonne laisse les services en « Created », qu'un contrôle sur `ps` sans `-a` ne voit pas. Réponses : l'infrastructure d'abord (mongo ×3, kafka, redis, minio, mailhog) puis les services, `up` rejoué jusqu'à 3 fois, sonde de kafka patiente dans la surcouche (timeout 60 s, `start_period` 180 s), « Created »/« Exited » comptés non sains. Ne jamais modifier un script bash pendant qu'il tourne (bash le lit au fil de l'eau).
- **Gate `plan-comptable`** : son second contexte visait `http://localhost:3100` en dur ; vert seulement si un autre front tenait :3100. Il prend `test.info().project.use.baseURL` (commit de #91).
- Cliché comptabilité du front périmé : CI rouge jusqu'à `gen:api -- --copier` depuis `git show origin/dev:openapi.json`.
- Une chaîne de gates lancée deux fois (nohup + tâche de fond) : deux builds simultanés sous le même verrou ; tuer l'une par `kill -9` (pas de trap, sinon son `nettoyer` vide le verrou et la pile de l'autre).
- Archives LF : `git -c core.autocrlf=false -c core.eol=lf archive`, dans un script (un retour chariot écrit en ligne casse bash).

## FE-084 — inventaire de clôture (2026-12-11)
- 21/21 (25 tests) gates verts en une passe sur pile neuve (le 2026-12-11 à 02:08) ; PR #92 (`dev ef5bd10 → 672bfe8`), qui remplace #90 (rebasée sur dev après
  la fusion de FE-098 #91, nouvelle branche `fe-084-r`, sans push forcé) ; aucun défaut de backend.
- Décisions prises par défaut (à confirmer par le PO, détail dans la fiche) : la marge vient de bilan-service et non de
  « TA + RA + effet » ; l'onglet Inventaire est visible pour tous les dossiers et s'explique quand rien n'est à saisir ;
  l'inventaire déjà enregistré se retrouve dans la liste des balances (origine `INVENTAIRE`, `balanceSourceId`).
- Le cliché balance de MNV-1231 ajoute `SYCEBNL` : `ORDRE_REFERENTIELS` (Record) et l'e2e `atelier-saisie` (5 tags) suivent.
- Gate posé par l'API (dossier, exercice, axes, cahiers, import Sage) : il ne dépend ni du lien « Nouveau dossier client » ni de
  l'installation de `declarations` ; le cabinet du gate n'a que balance et bilan.
- Outillage de FE-098 repris tel quel (front sur `:3102`, CORS exporté, démarrage en deux temps, prise de 45 min, sans keep-alive).
- Cinq passes : les quatre premières rouges sur des gates seulement, tous corrigés dans #92 — `parcours-cabinet-dossier`
  (`waitForResponse` de 60 s armé avant `seConnecter`, qui attend 65 s sur un 429 : 5 connexions/min par le même BFF),
  `depot` (lecture du classeur sans NIF en `CLASSEUR_TROP_COUTEUX` non rejouée), `factures` (le bouton « en un clic » et celui du
  formulaire portent le même nom), `inventaire` (le cahier d'un dossier au réel ventile la TVA : données TTC/HT/TVA).
- **Piège : `timeout` ne borne pas Playwright sous Git Bash** (l'enfant Windows survit) : un lot figé a tenu le verrou 90 min.
  Borne réelle : la commande en tâche de fond, puis `taskkill //T //F //PID $(cat /proc/$!/winpid)` à l'échéance ; le trap
  tue l'arbre avant `down -v` et le rendu du verrou (`scratchpad/gate084/borne.sh`).
- **Piège : `rejet` et la lecture du classeur** : fiscal-service borne la lecture à 30 s (`LIMITES_FIL`) ; sur le poste saturé
  (CPU 82 % hors pile), le gabarit sans NIF (92 feuilles) dépasse 7 fois de suite. `rejet` en tête d'un lot, sur pile neuve.

## FE-116 — liquidation et TPU relues (2026-12-11)
- 22/22 (28 tests) gates verts en une passe sur pile neuve (le 2026-12-11 à 15:19) ; PR #93 (`dev 672bfe8 → c3ab29c`) ; aucun défaut de
  backend ; images grp-a de FE-084 réutilisées (sources origin/dev identiques, aucun build).
- **Défaut du front corrigé (FE-051)** : aucune lecture fiscale (moteur, liquidation, TPU, TVA, taxes, résultat fiscal,
  déficits) ni les provisions n'envoyaient `exerciceDebut`/`exerciceFin` ⇒ `400 EXERCICE_INDETERMINE` (D-082-2). Le gate
  `obligations` ne lisait pas ces routes : il ne l'a jamais vu. Bornes de l'exercice ouvert dans chaque appel et dans la clé.
- Le 409 `NATURE_ACTIVITE_TPU_INDETERMINEE` du moteur n'est plus une impasse : l'onglet « Impôt à payer » pose la question.
- Décisions prises par défaut (à confirmer par le PO, détail dans la fiche) : nature non pré-cochée ; au synthétique l'écran
  ouvre sur « Impôt à payer » ; tranche de la TPU seule (barème non servi) ; date du versement saisie ; pas de « base arrondie ».
- Outillage de FE-084 repris tel quel (front sur `:3103`, `scratchpad/gate116/`), `impot-a-payer` au lot 3.
- Cinq passes. (1) « Paquet fiscal togo 2026 » : balance-service sert `paquet.pays` sous la clé du paquet, pas un code
  ISO ; les fixtures disaient « TG » ⇒ corrigé dans l'écran. (2-3) **Piège : un dossier SMT exige un cabinet habilité à
  `smt-togo`** : avant l'arrivée des axes, balance-service se replie sur le profil du cabinet (SN) et accepte ; après,
  409 `REFERENTIEL_NON_HABILITE`. `accueillirLeCabinet(suffixe, modules, referentiels)` déclare et octroie la liste.
  (4) `inventaire` importait le dossier export avant ses axes (404 `BALANCE_INTROUVABLE` ne prouve pas les axes) ;
  `lecture-statuts` : `POST /api/auth/refresh` en 500 après 30 s juste après la connexion, poste saturé (constat).

## Écarts du lot 7 : FE-098, FE-084, FE-116 (2026-12-11)

Rattrapage des écarts relevés à la livraison, traités à la source chez leurs titulaires, en une seule annonce groupée à B (relayée par bc à la session moneyvibes-apps-92, le 12/12 : pas d’objection de fond ; ses trois conditions sont remplies : contrats au « ⚠ Contrats » de ce journal, suite complète sous Node 24 sur le poste, étage `verification` joué en Docker).
- **balance-service** (B), PR #206 (SHA f3f4545) :
  - FE-084 : `creeParUserId`, `derniereSaisie` ;
  - FE-116 é5 : `FORME_JURIDIQUE`, avec `formeJuridique` projeté ;
  - FE-116 é1 : `tpu/nature-proposee` ;
  - FE-116 é4 : `acomptes` de la TPU ;
  - FE-116 é3 et é8 : le journal `fiscal/actes` (`fiscal_actes` en ajout seul ; ajouté aux plans d'effacement et d'export C13).
- **bilan-service** (B, plan), PR #220 (SHA a313ab3) : FE-098 é1 et é5, `bilan/registre-immobilisations/recu` (accusé de réception de la note 3).
- **Front**, PR #95 (fusionnée le 12/12, tête cc3057e) : FE-084 (reprise de la saisie, auteur), FE-116 (nature pré-cochée, acomptes TPU, coche « vérifié par », « Relu par »), FE-098 (accusé, trois états ; un cabinet sans module Bilan : l'écran le dit en phrase et cesse d'interroger, 4a4a094 et 42efe48).
- **⚠ Correctif de FE-002 (auth, commun à tous les écrans), à part des écarts**, PR #95 (06a3f1a, cc3057e). Trouvé par la passe 10 des gates : un `POST /api/auth/refresh` en 500 (ECONNRESET vers l'IdP, poste chargé) faisait perdre la session alors que le BFF garde le cookie. Le refresh est rejoué à 1 s puis à 2 s sur un 5xx ou une erreur réseau ; un 401 n'est jamais rejoué ; un 5xx persistant perd la session comme avant ; un seul refresh en vol, rejeux compris. 6 tests, mutations 5/5.
- **Gates (outillage)**, 63c6a52 : dans la garde « aucun échec réseau » des 16 gates, un GET coupé (`net::ERR_CONNECTION_RESET`, proxy de Docker Desktop) n'est pas un refus, car TanStack Query le rejoue.
- **Maquettes** : FE-098 (accusé) et FE-116 (é3, é8), validées par Claude (groupe A) par délégation de l'utilisateur, le 11/12/2026 ; FE-098 (cabinet sans Bilan) validée de même le 12/12/2026.
- **→ C (12/12, bilan-service relève aussi de C ; C ne tourne pas)** — information : PR #220 de `prospera-bilan-service`, route `GET /dossiers/{dossierId}/bilan/registre-immobilisations/recu?debut&fin` (lecture seule ; contrat au « ⚠ Contrats »).
- **→ C (12/12, STORY-1284)** — ouverte, non bloquante : le paquet `togo@2026` publie sans accents `exonerations[].libelle` et `tauxMajore.cas`, et ne cite aucun article pour le taux majoré. L’écran affiche ses propres libellés par code ; le repli (code inconnu) et `tauxMajore.cas` viennent du paquet tels quels.
- **Preuves** :
  - jest, e2e et mutations : verts ;
  - suites Kafka : rejouées en Docker, étage `verification` ;
  - passe des gates : **verte en une seule passe, 28/28 tests, 22 gates, 7 lots** (passe 12, 12/12 de 19:30 à 20:53, pile grp-a neuve à chaque lot, front `:3105`). Les passes 10 (21/25) et 11 (30/31) sont tombées sur le poste chargé ; la passe 10 a trouvé le défaut de FE-002 corrigé ci-dessus.
- **Restent ouverts** :
  - FE-098 é2 : arbitrage du PO (règle de ventilation et maquette) ;
  - FE-084 é3 : écran de lignée, renvoyé à FE-125 ;
  - FE-116 é2, é6, é7 : la règle relève du paquet (C), comparaison seulement ; voir ci-dessous.

### FE-116 é2, é6, é7 : le paquet Togo face aux règles données par l'utilisateur (lecture seule)

| Règle de l'utilisateur (texte à vérifier, pas une source primaire) | Paquet `togo@2026` (copie de balance-service) | Écart |
|---|---|---|
| MFP = 1 % du CA HT de l'exercice clos | `minimumForfaitairePerception.taux 0.01`, base « chiffre d'affaires hors TVA du dernier exercice clos », Art. 120 CGI | aucun |
| Plancher de 20 000 FCFA (Art. 120) | `minimum.montant 20000`, texte de l'Art. 120 cité mot pour mot, **au régime réel seulement** | le paquet restreint le plancher au réel, et le cite |
| Comparaison avec l'IS à 27 % ; le plus élevé est dû | `is.taux 0.27` (Art. 113) ; `regleLiquidation` = max(MFP, IS ou IRPP-affaires) ; dû même en déficit | aucun |
| (non dit) | taux majoré de 2 % (véhicules d'occasion, Art. 120) ; 4 exonérations de l'Art. 121 | le paquet va plus loin |
| Zone franche, loi n° 2011-018 : exonération totale les premières années, puis des paliers à taux réduit | surcouche `togo-zonefranche` : source **secondaire** (Africarrières, 06/08/2026) ; loi n° 2012-016 selon cette source, n° 2011-018 selon la CNUCED (non tranché) ; IS exonéré 10 ans (paramétrable, 10 à 15), puis **un seul palier à 15 %** ; MFP exonéré (Art. 121) | le nombre de paliers et la loi de référence diffèrent ; les taux de l'utilisateur ne sont que des exemples ; aucun texte de loi cité mot pour mot |
| Case H = minimum liquidé après plancher ou régime dérogatoire : 0 en exonération totale de zone franche, sinon le taux réduit | `liquidation.postes` H → `IMPOT_REGIME_DEROGATOIRE` ; le moteur le sort à 0 marqué `nonCalcule` (`GRANDEURS_HORS_PERIMETRE_092`) ; l'écran dit « case H vide » | la règle de calcul de H n'est pas transcrite |
| Le texte appelle « FE-116 » une ligne de la liasse | — | erreur du texte, sans effet |

Aucune modification du paquet : il faut l'article du CGI ou de la loi cité mot pour mot (consigne de l'utilisateur du 11/12). C'est à C, avec STORY-1284, d'ajouter les accents aux libellés publiés (`exonerations[].libelle`, `tauxMajore.cas`) et l'article du taux majoré.

## FE-117 — déficits (2026-12-13)
- 23 gates verts (29/29 tests) en une passe sur pile neuve (le 2026-12-13 à 13:49 ; lot 54 rejoué seul sur pile neuve après une mise en veille du poste) ; balance-service #207
  (`dev f3f4545 → 6e31d3a`) puis front #96 (`dev cc3057e → 7c58f83`).
- Défaut de backend trouvé par le gate et corrigé à la source : la part utile visait le premier résultat dont l'IS
  ATTEINT la MFP ; avec l'arrondi d'assiette (Art. 113) il la dépasse d'un pas (400 140 F pour 400 000 F). Cible : le
  dernier résultat dont l'IS reste au plancher, seuil(M+1) − 1, plafond arrondi au franc supérieur.
- Écart 1 réglé dans la story (consigne du 11/12) : bornage enregistré (auteur, date), lu par défaut au calcul et à la
  clôture ; la maquette révisée validée par l'utilisateur le 11/12, avec la mention « règle à confirmer par le fiscaliste ».
- Conditions de B (session 92) : contrat au « ⚠ Contrats » (stories #1434), preuves sous Node 24 + étage `verification`
  en Docker, SHA soumis avant fusion ; #205 remplacée par #207 (rebasée sur #206 sans push forcé).
- Front #96 remplace #94 (rebasée sur dev après les écarts de A #95, sans push forcé). Dev cassait 4 tests mockés de
  `atelier-fiscal.spec` depuis #95 (TPU simulée sans `acomptes`, requis au contrat) : corrigé dans #96.
- Piège : une passe de gates exige les images de dev de TOUS les services touchés (bilan #220 pour l'accusé de FE-098).
- Piège : balance-service ne s'installe pas en local sous Node 25 (binding Kafka natif) : `npm ci --ignore-scripts`, et
  la suite qui charge Kafka se joue dans l'image `verification` (Node 24), sous verrou.

## FE-118 — régime dérogatoire (2026-12-13)
- 24 fichiers, 31/31 gates verts en une passe sur pile neuve (le 2026-12-13 à 22:14) ; dossier-service #75 (`dev 08cac23 → f90100f`),
  balance-service #208 (`dev 6e31d3a → 3bf0759`), puis front #97 (`dev 7c58f83 → 9f7b05e`).
- Consigne de l'utilisateur (13/12) : A fusionne lui-même dossier et balance, sans attendre B ; le coordinateur prévient B
  après chaque fusion (dépôt, PR, SHA). Preuves dues tenues : « ⚠ Contrats » (stories #1438), toute la suite sous Node 24,
  étage `verification` en Docker (`--memory 5g --maxWorkers=3`).
- Écarts 1 et 3 réglés dans la story ; 2, 4, 5 à l'arbitrage du PO ; 6 limite du produit, dite à l'écran.
- → C (15/12, front, STORY-1231) — **ouverte** : le cliché `src/types/api/openapi/dossier.json` du front n'a pas les ajouts
  EBNL de dossier-service (formes juridiques ASSOCIATION…PROJET, type EBNL, `familleEbnl`, refus FAMILLE_EBNL_*,
  FORME_JURIDIQUE_INCOMPATIBLE) ; `gen:api -- --verifier-services` est rouge sur `dossier` depuis la fusion de 1231. Le
  recopier impose de gérer EBNL au front (`dossier-formulaire.ts`, `dossier-presentation.ts` : Records incomplets).
- Piège : `useSearchParams()` rend `null` hors du routeur de Next (tests vitest sans mock) : `useSearchParams()?.get(…)`.
- Piège : le cliché `dossier` du front n'a pas STORY-1231 (EBNL) ; `gen:api -- --copier` l'emporterait et casserait `tsc`.
  Copier seulement ce que la story ajoute ; l'adoption de 1231 au front revient à C.

## FE-098 é2 — ventilation automatique du 681 sur les 28 (19/12/2026)
- balance-service #209 (dev `db5eedf`), puis front #101 (`149bfe7 → b8f90b0`) ; contrat au « ⚠ Contrats » (stories #1443, #1449) ; prototype #1448 (`3cdb9f2`), maquette validée par Claude (groupe A) par délégation de l'utilisateur, le 15/12/2026.
- Mutations 18/18 (backend) et 15/15 (front) rouges ; gate neuf `plan-ventilation` ; passe unique 25 fichiers, 33/33 tests verts sur pile neuve (passe 6, du 18/12 20:58 au 19/12 01:52 ; le lot 6 rejoué à part pour un rouge d'infrastructure : outillage du poste effacé).
- Correctif FE-118 pris en route (front #99, `352280b`) : `getByLabel('Régime fiscal', { exact: true })` dans `dossier-axes-dates` et `dossier-journal`.
- **Gates périmés par balance `c0bd25a` (ECARTS-LOT9, FE-118 é2 : l'année 1 est l'exercice de l'agrément), corrigés dans la story** : front **#108** (dev `1f80768`), `impot-a-payer` et `regime-derogatoire` passent à la 4e année (agréments 2023, exercice 2026) et la fin d'exonération au 31/12/2032 ; valeurs recalculées avec `debutExerciceDeLAgrement`, `calculerAnneeExploitation`, `daterPaliers`, `finExoneration` ; 5/5 sur pile neuve. ⚠ À retenir : un changement de règle de backend doit mettre à jour les gates du front qui l'exercent dans la même livraison.
- Piège : des chaînes de gates en double sous la même marque de verrou se croient toutes titulaires (`grep ^MARQUE`) et jouent en même temps sur `grp-a` : rouges croisés. Un `TaskStop` ne tue pas les enfants bash : vérifier `ps` et tuer l'arbre.
- Piège : la borne de Git Bash peut ne tuer que l'enveloppe `npx` ; Playwright finit seul. Juger un lot sur « Running N tests », `[N/N]`, le résumé et `.last-run.json`, pas sur le code 124.
- Piège : `NODE_OPTIONS=--require /c/...` casse `npx` (« Could not determine Node.js install directory ») : chemin en `C:/...`.
- Piège : l'outillage des gates (`scratchpad/gate/outillage` : `classeur-synth.xlsx`, `gabarit.xlsx`, paquets, deux PDF) a été en partie effacé pendant une passe (19/12, 00:04) ; `rejet` rouge en ENOENT. Le restaurer depuis `prospera-recette` `origin/passation-groupe-a`, `passation/groupe-A/outillage`, et rejouer le lot.
- Hors story, signalé à f3 : clichés OpenAPI auth et bilan du front dérivés de dev (`--verifier-services`), pris par B (auth) et C (bilan).

## FE-077 — export de l'état de rapprochement (livrée le 2026-12-19) — dernière story du lot 7 de A
- Passe unique des 25 gates verte sur piles neuves (18/12 23:33 → 19/12 03:57 ; `depot` et `lecture-statuts` rejoués après
  la disparition de pièces de test partagées, ENOENT) ; gate `etat-rapprochement` vert ; captures validées par f3 le 18/12.
- PR : balance-service #211 (`dev → 6b1bc96`, route ranger), balance-service #217 (`dev 427e4b0 → cc1c2c5`, en-tête du
  cabinet dans le moteur d'export partagé, read-models effacés et exportés par C13), prospera-recette #45 (`dev → 5bc645d`),
  puis front #113 (`dev b8f90b0 → a98db60`, remplace #100 et #102 ; correctif de la coque à 360 px, accord de C).
- Suite possible (remarque de f3) : la 2e page d'un PDF ne porte ni numéro de page ni rappel du cabinet ou de
  l'empreinte (moteur partagé, déjà le cas sur main) ; non faite.
- Piège : un `reload` juste avant `goto` coupe en vol le refresh silencieux du démarrage ; le cookie tourné est perdu
  et la session tombe (401). Une seule navigation.
- Piège : l'export est plafonné à 10 par minute et par IP (`THROTTLE_EXPORT`) ; deux specs de suite sur la même pile
  se le partagent.
- Consigne de l'utilisateur (13/12) : A fusionne lui-même ; f3 a prévenu B (recette) et C (moteur, titulaire ; sa 1233 était
  en vol). Preuves dues tenues : « ⚠ Contrats » (stories #1447, #1452, #1463, #1471, #1498, #1536), toute la suite sous Node 24,
  étage `verification` en Docker (`--memory 5g --maxWorkers=3`), mutations rouges.
- Écart 2 : décision de l'utilisateur du 16/12 (logo et couleur dès la 1.0 ; remplace le « reporté » du matin). En-tête
  validé par f3 sur captures de la page 1 (avec et sans logo), puis trois retouches : auteur et heure de Lomé sur la date
  de tirage, tableau vide sans en-tête, provenance de la balance en mots.
- Écarts 3 et 4 (données de démonstration du prototype FE-049) : restent à A, avec la démo.
- Piège : `identity.user.*` n'a pas d'`orgId` ; l'enveloppe commune (`parseEventEnvelope`) le rejetterait.
- Piège : un spec qui importe un `*-consumer.bootstrap.ts` charge le Kafka natif et ne tourne pas sur le poste ; les
  fonctions pures du consommateur vont dans un `*.util.ts`.
- Piège : un test e2e qui pose un double (`mockResolvedValue`) et dépasse son délai le laisse posé pour les suivants ;
  donner un délai large, remettre le double dans un `finally`.

## Procédures

### Publier le paquet fiscal Togo 2026 au catalogue, à la mise en service (geste d'administration)

Le paquet a été modifié quatre fois le 14/11 (305, 307, 308, 901). En production, **aucun** paquet `fiscal-tg-*` n'a
jamais été publié, puisque le seed ne les autorise pas : on publie donc la version `2026.1` **une fois**, avec les
octets de `balance-service` du tag déployé.

**Qui :** un administrateur de la plateforme (`PLATFORM_ADMIN`), avec son jeton, contre `platform-catalog-service`.

1. **Prendre les octets.** Le fichier se lit dans le tag de `balance-service` effectivement déployé, extrait en **LF**
   (`git -c core.autocrlf=false show <tag>:<chemin>`), et non dans un checkout Windows. Empreintes au 2026-11-15
   (`origin/dev`) :

   | Code, version | Fichier (`balance-service/src/modules/referentiel/assets/`) | sha256 |
   |---|---|---|
   | `fiscal-tg-entreprise@2026.1` | `paquet-fiscal-togo-2026.json` | `e8e94c846227e9429b4e7e641bc7ea0c8364f774616359d22ce0970f97df0dc6` (STORY-907) |
   | `fiscal-tg-entreprise-zone-franche@2026.1` | `paquet-fiscal-togo-zonefranche-2026.json` | `da92a432ed175189d46a71f2c526579194cb9b250f04e017b2d31c380f360f74` |

   L'empreinte calculée doit être celle qu'épinglent `balance-service` et `prospera-dossier-service`. Sinon, on
   s'arrête : les copies ont divergé.
2. **Publier chaque paquet** :
   `POST /admin/referentiels/<code>/<version>/artifact` (multipart : `file`, `expectedChecksum=sha256:<empreinte>`).
   Le catalogue écrit l'objet, puis crée la version `ACTIVE`. Un **409** veut dire que `(code, version)` est déjà
   pris : une version publiée ne se réécrit jamais.
3. **Ouvrir le module.** Depuis STORY-940, le semis du catalogue donne à `declarations` les deux familles
   `fiscal-tg-*`. Sur une base semée **avant** 940, on joue une fois la migration du catalogue :
   `npm run migrate:familles-fiscales` (ou `node dist/migrations/familles-fiscales-de-declarations.js` dans l'image).
   Elle ajoute seulement, et nomme les paquets pas encore déposés au registre. Plus de `PATCH` à la main.
4. **Octroyer** à chaque cabinet abonné :
   `PUT /entitlements/<organisationId>/declarations`, corps `{ "versionCode": "1.0", "status": "ACTIVE", "referentiels": [{ "code": "fiscal-tg-entreprise", "version": "2026.1" }, …] }`.
   Un utilisateur du cabinet ne voit les droits qu'après le **renouvellement** de son jeton.
5. **Contrôler.** fiscal-service sert le paquet d'un exercice (`GET …/exercices/:exerciceId/paquet-fiscal`) avec la
   même empreinte ;
   `balance-service` applique le même artefact.

**Toute modification ultérieure du paquet** passe par une **nouvelle version** (`2026.2`…), publiée par les étapes 1
à 4. L'ancienne passe ensuite en `DEPRECATED` (`PATCH /admin/referentiels/<code>/<version>`). Elle ne passe **pas** en
`RETIRED` tant que des exercices y sont rattachés : le catalogue cesse alors de la servir et de l'octroyer.

## Pièges rencontrés

- **FE-038 (26/11)** : (1) `git clean -fq` avant un build efface les fichiers neufs non suivis d'un dossier suivi : commiter d'abord, même un brouillon (j'ai perdu cinq fichiers) ; (2) `s.index('  "bilan": {')` dans `fr.json` trouve d'abord un bloc imbriqué (`    "bilan": {`) : ancrer sur la ligne `  "bilan": {` seule (retour à la ligne compris) et relire `messages.bilan.export` dans un test ; (3) `Content-Disposition` n'est pas dans `Access-Control-Expose-Headers` de bilan-service : depuis `:3100` le nom du fichier n'est pas lisible, l'écran nomme lui-même (`liasse-AAAA-vN.ext`) ; (4) `formatJour` écrit « 22 juillet 2026 », non « 22/07/2026 » ; (5) un script de mutations Python lancé par `subprocess` avec `text=True` plante sous Windows (cp1252) : `encoding="utf-8", errors="replace"` ; (6) le gate d'une liasse figée n'a besoin que de `balance` et `bilan` au catalogue, et les images `grp-a-*` en cache suffisent : seul `bilan-service` se reconstruit depuis `git -c core.autocrlf=false archive origin/dev` ; (7) l'archive du front (`git archive HEAD` dans le scratchpad, jonction `node_modules`) se construit et se sert hors du worktree : les mutations en cours n'y touchent pas ; (8) la CI du dépôt est rouge sur `npm ci` (lock sans `@emnapi/*`) : même cause pour #62, #63 et #64, sans lien avec le code.
- **FE-112 (26/11)** : (1) **la prise en charge d'une obligation refuse (409 `BASES_FISCALES_BLOQUEES`) tant que la balance de l'exercice manque** : un dossier neuf ne peut avancer aucune obligation ; le gate dépose une balance scellée (celle de la recette croisée) avant le geste ; (2) `declarations` exige `bilan` (donc `balance` puis `bilan` avant l'octroi, sinon un 422 que le repli de `octroyer` masque en 400 `REFERENTIEL_REQUIRED`) et le paquet `fiscal-tg-entreprise@2026.1` publié au catalogue ; (3) l'IdP limite les connexions à 5 par minute : l'amorçage du gate les épuise et la connexion à l'écran rend « Identifiants invalides » : attendre 65 s ; (4) `auth-service` envoie les courriels par `notification-service` : sans lui, « Toujours pas : le courriel verify-email » ; (5) la garde de dossier de l'app renvoie un collaborateur hors portée au portefeuille avant que la section ne se monte ; (6) `git clean -fq` avant un build efface les fichiers neufs non suivis d'un dossier suivi : commiter d'abord ; (7) le fiscal se construit depuis `git archive origin/dev` (`grp-a-fiscal-service:fe112`), `mongo-fiscal` avec ses scripts en LF, `--profile fiscal`, minio 19001 et mailhog 18025 en surcouche ; (8) la section « Obligations » reste lisible quand le moteur de balance-service refuse.
- **FE-158 (25/11)** : (1) le générateur de barils de l'IDE écrit des `index.ts` jusque dans un répertoire d'archive sous le dépôt (build Docker en `TS2307`) : extraire l'archive HORS du dépôt (scratchpad) et la désigner par un chemin absolu dans `build.context` ; pour le front, `git clean -fq -e .env.local` et `git checkout -- src/features/kyc` avant chaque `next build` ; (2) `.env.local` (copie de `.env.example`) est nécessaire au build, sinon « Variables d'environnement invalides » ; (3) le compose racine fixe `NODE_ENV: development` pour expert-comptable (pino-pretty absent de l'image runtime : redémarrage en boucle) : surcouche `NODE_ENV: production` ; (4) un catalogue récent refuse un référentiel associé à `comptabilite` (422 `REFERENTIEL_NOT_APPLICABLE`) et le tableau vide (400) : omettre le champ ; un catalogue plus ancien que `1aa17ae` répond `MODULE_INCONNU` : le construire depuis `origin/dev` ; (5) `GET …/lots` répond 200 avant l'ouverture : le refus `EXERCICE_NON_OUVERT` ne se voit qu'au dépôt ; (6) sous Git Bash, `git show origin/dev:.env.example` est réécrit en chemin Windows : `MSYS_NO_PATHCONV=1` ; (7) les scripts Python en heredoc avec apostrophes cassent l'outil Bash : écrire un fichier puis l'exécuter ; (8) un 503 de lecture est rejoué une fois par le hook (délai ~1 s) : un test doit attendre ou rejeter les deux tentatives.
- **AP-56 (console, 25/11)** : (1) **le coupe-circuit du BFF se lit sous charge** : une lecture de l'essai qui dépasse 3 s ouvre le coupe-circuit de l'espace d'essai 10 s, puis TOUTES les lectures suivantes rendent 503 en 1 ms ; un écran qui lance une lecture par essai à la fois (sept essais, puis trois lectures chacun) se prive lui-même : lire par petits groupes (3), ne lire que les essais en cours, et laisser « Réessayer » ; le gate réessaie comme l'opérateur ; (2) `npx prettier --write src/features` reformate des dizaines de fichiers d'autres écrans (entitlements, kyc, rbac) : ne formater que ses fichiers, puis `git diff --stat --ignore-cr-at-eol` doit ne montrer que les siens ; (3) le générateur de barils écrit des `index.ts` dans toute l'arborescence, y compris dans un dossier neuf : les supprimer (`git ls-files --error-unmatch`) avant `tsc`, les hooks et chaque commit, et ne jamais `git add -A` ; (4) un redémarrage du poste arrête Docker et tous les conteneurs : relire `docker ps` et relever la pile avant de croire un « ECONNREFUSED » ; `docker compose down -v` a laissé les conteneurs de l'essai et le réseau : les retirer à la main et vérifier `docker ps -a`, `volume ls`, `network ls` ; (5) sous Vitest, `--pool=threads --maxWorkers=2` depuis PowerShell (un démarrage de travailleur expire sous charge) ; (6) l'outil Bash du poste refuse certains heredocs à apostrophes : écrire les gros fichiers avec l'outil d'écriture ; (7) `getByText("Essai signé").locator("..")` désigne la liste et non l'élément : `getByRole("listitem").filter({ hasText })` ; (8) « socket hang up » sur la première requête d'un `APIRequestContext` après un redémarrage de la pile : la rejouer.
- **AP-55 (console, 25/11)** : (1) **le CORS du BFF refuse `Idempotency-Key`** (`allowedHeaders: Authorization, Content-Type, If-Match`) : un en-tête de plus dans un `fetch` du navigateur rend « échec réseau » sans code, que seul le gate réel voit ; le catalogue déduplique sur la demande si l'en-tête manque ; (2) l'état publié d'une organisation que le catalogue ne connaît pas rend **404 sans code** : ce n'est pas une panne, la fiche dit « pas encore installée » ; (3) la liste des plans d'une fiche peut tomber en 503 comme le reste (coupe-circuit de 10 s sous charge) : toute lecture de l'écran doit avoir son « Réessayer », sinon une lecture muette passe pour « rien à reprendre » ; (4) un `Response` de test réutilisé par `mockResolvedValue` est lu une fois (« Body is unusable ») : `mockImplementation(() => Promise.resolve(…))` ; (5) le `Link` d'une ligne de table qui porte `role="button"` : tester avec le bouton de ligne hors de la sélection du rôle, ou poser le lien dans une cellule ; (6) les modules `DEPRECATED` du catalogue (équipe, support client, tableau de bord) font apparaître dans le pack des « bientôt » trompeurs et des dépendances orphelines (réseau) : les retirer avant de lister ; (7) un script `node` écrit par heredoc avec des apostrophes casse l'outil de shell : l'outil d'écriture, puis `node fichier.js` (chemin `C:/…`, pas `/c/…`) ; (8) `purge.sh` du générateur de barils finit par `grep -c` qui rend 1 quand il y a zéro `index.ts` : ne pas l'enchaîner par `&&` ; (9) `prettier --write` sur un dossier réécrit les fins de ligne des fichiers CRLF : `git diff --stat` avec et sans `--ignore-cr-at-eol` (ici identiques) avant de committer.
- **AP-57 (console, 25/11)** : (1) `npm ci` d'un worktree de la console échoue (verrou écrit sous Windows : `@emnapi`) : une jonction `mklink /J node_modules` vers celui du checkout principal (même `package.json`) ; retirer la jonction par `rmdir`, jamais récursivement ; (2) le générateur de barils de l'IDE crée des `index.ts` (certains ignorés par git) qui cassent `tsc` : `git ls-files --others --exclude-standard` et `--ignored` avant chaque `tsc` ; (3) Vitest en pool `forks` expire (« Timeout waiting for worker ») quand la machine est chargée : `--pool=threads`, depuis `C:\\` en majuscule ; (4) les types du BFF se régénèrent sans Docker (document OpenAPI de l'`AppModule` dans un test Jest, junction vers les `node_modules` du BFF) ; (5) **auth garde sa clé de signature en base** : la clé commune des deux espaces doit être posée au premier démarrage (sinon `down -v`), et le BFF répond 503 (le catalogue d'essai rend 401) tant que les deux auth ne signent pas avec la même ; (6) le `docker-compose.recette.yml` du checkout local de `prospera-recette` était périmé (pas de `kafka-essai`) : lire celui d'`origin/dev` ; (7) sous charge (build de la console, Chromium), la première lecture du BFF rend 503 (coupe-circuit de 10 s) : l'écran dit « Réessayer », le gate réessaie ; (8) un test de page qui compte `h1` et `h2` : cibler le `level` du titre ; (9) un test d'écran qui lit « maintenant » doit le tirer de `dataUpdatedAt` de la requête (pas de `Date.now()` au rendu : `react-hooks/purity`) et le test fige `Date` seule (`vi.useFakeTimers({ toFake: ["Date"] })`) ; (10) `react-hooks/refs` refuse de passer `ref.current` à un enfant au rendu : un `useState(() => new Map())`.
- **PRA-06 (prospera-app, 25/11)** : (1) le premier composant client qui appelle `useTranslations` fait entrer le cœur de `use-intl` (39 Ko bruts, ~10,7 Ko gzip) dans le premier chargement de TOUTES les routes : budget `/accueil` 148 637 → 159 378 ; comparer les modules des chunks (`NNN:(` dans `.next/static/chunks`) entre `dev` et la branche pour trouver le coupable ; (2) `@next/next/no-assign-module-variable` refuse une variable nommée `module` ; (3) un fichier `menu.ts` à côté de `menu.tsx` : `@/coque/menu/menu` résout `.ts` d'abord, nommer autrement ; (4) une mutation « le menu ignore l'état ouvert » SURVIVAIT : les jeux n'ont aucun droit sur un module fermé, la lecture est cohérente par construction ; il faut une lecture volontairement incohérente pour prouver la défense en profondeur ; (5) `npm ci` d'un worktree neuf échoue (« lock file's @emnapi/wasi-threads@1.2.1 does not satisfy 1.2.3 ») : `npm install` règle sans toucher le verrou, et la CI Linux passe ; (6) `rm -rf node_modules` échoue sur ce poste (« Directory not empty ») : `cmd /c rmdir /s /q` ; (7) Vitest complet à 14 processus : « Timeout waiting for worker to respond » ; `--maxWorkers=4` ; (8) un heredoc de plus de ~180 lignes ou avec des apostrophes dans un `python - <<` casse : écrire le script avec l'outil d'écriture ; (9) `useSelectedLayoutSegment` sous `m/[code]/…` rend la valeur du segment (`inconnu`), pas `[code]` ; (10) Playwright sans Docker : `page.route` sur `/coque/session/rafraichir` (jeton de forme valide), `/coque/config` et la lecture suffit à jouer la garde.
- **PRA-05 (prospera-app, 25/11)** : (1) charger TanStack `useQuery` et le client d'API au layout racine ajoute 6,4 Ko gzip au premier chargement (153 452 pour 152 123) : `React.lazy` du lecteur, monté session ouverte (+1,6 Ko) ; (2) sous jsdom `import.meta.url` n'est pas un `file:` : lire les fichiers de contrat depuis `process.cwd()` ; (3) `waitFor` de Testing Library se fige sous les faux timers de Vitest : avancer à la main (`advanceTimersByTimeAsync` dans `act`) ; (4) `react-hooks/purity` refuse `performance.now()` au rendu : désactivation justifiée sur la seule ligne ; (5) le catalogue du compose racine sert l'espace REEL : une coque ESSAI lit `espace-incoherent` (c'est le bon comportement, l'e2e se joue en REEL) ; (6) pas de service de notification dans la pile : marquer `emailVerifiedAt` en base (`auth_service.users`) pour que le jeton passe `EMAIL_NOT_VERIFIED` ; (7) une mutation qui passe au vert montre un trou de test (interrupteurs absents de la lecture) : écrire le test, rejouer ; (8) l'IDE recrée des `index.ts` NON vides (barrels `export *`) qui font échouer `tsc` : supprimer tous les `index.ts` non suivis, jamais seulement les vides.
- **PRA-04 (prospera-app, 25/11)** : (1) un `queryFn` qui lève une erreur ordinaire est rejoué 3 fois par TanStack : régler `retry` (ni sur `RequeteAnnulee`, ni sur 4xx) ; (2) `new Upload(f, { metadata: undefined })` **écrase** le `{}` par défaut de tus et plante (« Cannot convert undefined or null to object ») : `?? {}` ; (3) sous Vitest, `tus-js-client` charge l'entrée « node » (lecteur de `Buffer`, pas de `Blob`) ; (4) tus résout la `Location` contre l'`endpoint` avec `new URL` : l'`endpoint` doit être ABSOLU (`location.origin`), et la `Location` d'un service (`/api/v1/…`) sort du proxy si on ne la ramène pas sous `/api/<code>/v1` ; (5) `prettier --write src/coque` reformate des dizaines de fichiers du kit : l'appliquer fichier par fichier, ou `git checkout` ce qu'on n'a pas touché ; (6) `npm ci` d'un worktree neuf : 4 min 17 s sur ce poste ; `vitest` via `npx` coûte 30 à 60 s par appel : 40 mutations = plus d'une heure, les lancer en arrière-plan ; (7) un heredoc bash qui contient des apostrophes et des `\` échoue encore (« unexpected EOF ») : outil d'écriture, puis `python fichier.py` ; (8) un motif de remplacement écrit avant `prettier` ne se retrouve plus après (lignes recoupées) : écrire les mutations APRÈS le formatage.
- **PRA-03 (prospera-app, 25/11)** : (1) une CSP à nonce impose le rendu dynamique : plus de `accueil.html`, le budget se mesure sur `next start` ; (2) un cookie `Path=/coque/session` n'est pas rendu par `context.cookies(url)` si l'URL est `/` : donner l'URL de la route de session ; (3) `next dev` (Turbopack) refuse un `node_modules` en jonction (« Symlink … points out of the filesystem root ») : `--webpack` ; (4) `POST /auth/logout` d'`auth` exige un jeton d'accès : l'appeler sans, comme le faisait l'app expert-comptable, échoue en silence et ne révoque rien ; (5) l'inscription exige `vertical`, et trois inscriptions simultanées du même e-mail font un 500 ; (6) en Python sous Windows, `subprocess.run(text=True)` plante sur l'UTF-8 de Vitest : `encoding="utf-8", errors="replace"` ; (7) une commande lancée avec `&` dans un script rend la main tout de suite : la tâche « terminée » tourne encore.
- **PRA-02 (prospera-app, 25/11)** : (1) l'entrée interne `traefik` écoute par défaut sur :8080 : avec `web` sur :8080 le conteneur plante (« address already in use ») ; la déplacer (`TRAEFIK_ENTRYPOINTS_TRAEFIK_ADDRESS=:8082`) et passer la même adresse à `traefik healthcheck`, qui n'a pas la config du conteneur. (2) Compose résout les chemins relatifs depuis le dossier du PREMIER `-f` : un montage `./traefik/…` d'un fichier superposé pointe à côté du compose racine ; variable `COQUE_INFRA` en chemin absolu. (3) `localhost` se résout en `::1` où `wslrelay` réinitialise la connexion alors que `127.0.0.1:8080` répond ; `curl -4`. (4) `TRUSTED_PROXIES=uniquelocal` est refusé en production par `reseau-service` : un CIDR. (5) `docker compose up --build <services>` reconstruit TOUS les services nommés (auth, catalogue) : sans `--build` si l'image existe déjà. (6) VS Code recrée des `index.ts` barrels dans `src/` et `outils/fixtures-lint/` d'un worktree ouvert : `git status` et `git clean` avant chaque commit, `git add infra` seulement. (7) Un `sed -i` sur un fichier monté en liaison crée un nouvel inode que le conteneur ne voit pas : écrire par `cat > fichier` puis `docker restart`.
- **PRA-01 (prospera-app, 25/11)** : (1) un verrou `package-lock.json` écrit sous Windows manque `@emnapi/core` et `@emnapi/runtime` : `npm ci` rouge sous Linux (« Missing: @emnapi/runtime from lock file ») alors que `npm ci --dry-run` passe en local ; deux devDependencies explicites suivies de `npm install --package-lock-only` règlent le cas. (2) `no-restricted-imports` en `group` est un motif de type gitignore : `sonner` attrape aussi le fichier `@/coque/ui/sonner` ; utiliser `regex` ancrée. (3) `eslint-plugin-boundaries` 7.4.4 : `policies` + `from: { element: { type } }` ; la forme `rules` / `from.type` de la doc v6 ne dit rien ; il classe depuis `process.cwd()` (variable `ESLINT_PLUGIN_BOUNDARIES_ROOT_PATH` pour un test sur fixtures) ; l'option `mode` est dépréciée. (4) Le barrel `@/coque/ui` importé dans le layout coûte 99 Ko gzip (237 212 contre 138 293) : le client ne découpe pas un `export *` de modules `"use client"`. (5) `src/test/setup.ts` doit tolérer l'environnement `node` (`typeof window`) pour les tests d'outillage. (6) Les heredocs bash qui contiennent des `\\` ou plus de ~50 lignes de JS/Markdown échouent (« unexpected EOF ») : écrire le fichier avec l'outil d'écriture. (7) `gh pr edit` échoue (jeton sans `read:org`) : `gh api -X PATCH repos/…/pulls/N -F body=@fichier`. (8) Git Bash convertit `origin/dev:.github/…` en chemin Windows : `MSYS_NO_PATHCONV=1` devant `git show`. (9) Sur ce poste chargé, ESLint met 15 à 60 s par appel : lancer les mutations en arrière-plan et attendre.

- **2026-11-25 — Une suite non rejouée après le dernier commit a laissé `dev` rouge (STORY-328).** Le test du cycle de 323
  (`DECLARE_ABSENT_AU_DEPOT`) est resté rouge sur `dev` du fiscal depuis la fusion de 328 ; C l'a corrigé avec STORY-1117
  (fiscal #58 `b2efaa7`). Règle : la suite unitaire **complète** se rejoue sur le dernier commit avant la fusion, jamais la
  seule suite corrigée ; « non prouvé » ne suffit pas pour fusionner.
- **STORY-328 (fiscal)** : (1) un `$setOnInsert` d'upsert est GARDÉ par un test qui énumère les champs humains (`mongo-registre-obligations.spec.ts`) : un champ humain neuf rougit cette suite, c'est voulu ; (2) `Object.prototype.hasOwnProperty` pour chercher un code dans le catalogue (un `catalogue['constructor']` répond sinon) ; (3) un test de comparaison-échange qui change DEUX choses à la fois (le fait et l'état) ne prouve ni l'un ni l'autre : la mutation « ignorer l'état lu » a survécu jusqu'à ce que l'état soit éprouvé SEUL ; (4) l'ordre des vérifications fait le contrat : le motif d'écart (322) répond avant la porte des anomalies, le droit avant les gardes ; (5) Git Bash : `MSYS_NO_PATHCONV=1` casse `git -C /c/...` et `tar -C` ; le poser SEUL devant la commande `docker run` qui monte un chemin Windows ou un `--entrypoint` ; (6) un `mongo:7` jetable pour `test:conformite` : `--entrypoint bash`, `demarrer-mongo-fiscal.sh` monté depuis l'archive en LF, `MONGO_HOTE_ANNONCE=127.0.0.1:27017`, port `127.0.0.1:27020` ; (7) le verrou Docker de C a tenu plus de 2 h (1100) : prévoir de coder les preuves non-Docker (mutations, e2e) pendant l'attente ; (8) `Date.now() < 0` rend une mutation inerte sans casser la compilation (import ou paramètre resté utilisé) ; un script de mutation relit chaque fichier à l'identique après coup (`git status`).
- **STORY-322 (24/11)** : (1) un DTO dont la propriété est typée par une classe définie PLUS BAS dans le fichier plante au chargement (`Cannot access 'X' before initialization`, métadonnée de décorateur) : définir les classes filles AVANT la classe mère. (2) Docker Desktop s'est arrêté en pleine suite Mongo (`EUNKNOWN`, tout rouge `ECONNREFUSED`) : vérifier `docker ps` avant d'interpréter un rouge, relancer Docker Desktop. (3) Une mutation `cond ? a : b` écrite `Date.now() < 0 ? 0 : cond ? …` reste INERTE (précédence) ; une mutation qui laisse une variable inutilisée casse la compilation : toujours vérifier que le rouge vient de l'assertion. (4) Prettier réécrit les conditions sur plusieurs lignes : le motif d'un script de mutation doit se relire sur le fichier formaté. (5) Un script Python lancé par `subprocess` sous Windows doit lire en `encoding='utf-8'`, et un `finally` doit restaurer le fichier muté. (6) Les `heredoc` de plus de ~180 lignes n'écrivent rien : utiliser l'outil d'écriture.
- **STORY-320 (24/11)** : (1) la garde `garde-agnosticisme-balance.spec.ts` (AD-14) refuse toute valeur d'origine de balance dans `src/` : `A_NOUVEAUX`, `PROVISIONS_FISCALES`… même pour les EXCLURE. (2) `RefusMetier` n'a pas de `getStatus()` : tester `code` et `nature` (le 409 est posé à la frontière). (3) Les scripts Python écrits par heredoc dans l'outil Bash cassent sur les apostrophes : écrire le script avec l'outil d'écriture. (4) Les sources du worktree sont en CRLF (autocrlf) : un remplacement multi-lignes doit normaliser les fins de ligne. (5) `mongo:7` en jeu de répliques : `demarrer-mongo-fiscal.sh` avec `MONGO_HOTE_ANNONCE=127.0.0.1:27017` et le port 27020 publié suffit à `test:conformite` (identifiants `fiscal_app_dev`). (6) Mutation qui devient une erreur de compilation (import ou paramètre inutilisé) : la rendre inerte par `Date.now() < 0` plutôt que `false`. (7) Le consommateur Kafka du service réessaie « Unknown topic or partition » sur une pile sans les topics `identity.*` : le service reste sain (déjà vu en 323).
- **STORY-323 (fiscal)** : (1) le manifeste du module est `declarations`, pas `fiscalite` ; (2) `domain/` ne peut pas importer `common/rbac` (garde de pureté) : les droits vivent en `application/` ; (3) un `ajouter(session)` du journal d'audit non transactionnel passe un test « l'audit échoue ⇒ l'état est annulé » ; il faut écrire l'audit PUIS échouer, pour voir qu'il est annulé avec l'état ; (4) sur Node 25 les suites qui chargent le client Kafka échouent (`Cannot find module 'bindings'`) : jouer la suite entière dans l'étage `verification` (Node 24) ; (5) le worktree CRLF casse les `assets/*.json` et `test/fixtures/*.json` hachés et les scripts `mongo/` (conteneur Mongo « $'\r' command not found ») : les réécrire en LF (un `rm mongo/*` est refusé par le poste) ; (6) `heredoc` Python : les `\n` et les antiquotes se perdent, écrire le script dans un fichier ; (7) un worktree se branche sur `node_modules` du checkout principal par une jonction (même `package-lock.json`).

- **(STORY-1097, groupe C)** Jest résout `./x` vers `x.json` AVANT `x.ts` (`moduleFileExtensions: js, json, ts`) :
  une donnée `comptes-de-facturation.json` à côté de `comptes-de-facturation.ts` rend un module VIDE en test (tsc ne
  voit rien). Nommer la donnée autrement (`…-declares.json`).
- **(STORY-1097)** Deux jobs Docker lourds en même temps (unitaires dans un conteneur, `test:socle` dans un autre) font
  rougir les tests de CONCURRENCE du socle (503 des doublures à 800 ms : clôture, grand livre, numérotation). Rejoués
  seuls : verts. Ne jamais les lancer ensemble.
- **(STORY-1097)** Dans les suites du socle, `jeton(...)` fabrique un jeton NEUF à chaque appel : pour comparer le
  jeton relayé à document-service, garder celui qu'on a envoyé.
- **(STORY-1097)** `module.manifest.spec.ts` compare au checkout LOCAL `MoneyVibes_Apps/prospera-stories`, souvent sur
  une autre branche : comparer plutôt à `git show origin/main:manifestes/comptabilite.manifest.ts`.
- **(STORY-1097)** Le générateur de barrels de l'IDE recrée `src/index.ts` et `src/<module>/index.ts` à chaque fichier
  neuf : les retirer avant chaque `tsc`, test et commit (`git status --short`).

- **Gate front sur la vraie pile (FE-069, 18/11)** :
  - les courriels de l'IdP passent par `notification-service` : sans lui, le courriel de vérification n'arrive jamais
    (« Échec de remise du job send-verification-email : TypeError » dans auth) ;
  - au catalogue, `bilan` exige `balance` (`422 MODULE_DEPENDANCE_MANQUANTE` si on octroie dans l'autre ordre) ;
  - `expert-comptable` plante sans `NODE_ENV: production` (`pino-pretty`) ;
  - les axes du dossier arrivent à balance par Kafka : réessayer l'analyse d'import quelques secondes ;
  - les images ont été construites depuis `git -c core.autocrlf=false archive origin/dev` dans le scratchpad, avec une
    surcouche `build.context` : aucun checkout d'un autre groupe n'est touché.
- **Vitest** se lance depuis `C:\…` en majuscule (PowerShell `Set-Location`) ; depuis Git Bash, « no tests ».
- Un `\b` écrit par un script Python dans une chaîne non brute devient un caractère de contrôle (0x08) : la regex
  compile et ne reconnaît plus rien. Écrire les regex par l'outil d'édition, ou en chaîne brute.

- **`bilan-service` aussi** : ses 72 JSON sortent en CRLF sous `core.autocrlf=true` ; son image refuse alors ses
  référentiels (« checksum invalide », 502 à la remise de `balance.created`). Il faut ré-extraire en LF
  (`git -c core.autocrlf=false checkout --`) AVANT de construire l'image.

- **Une suite qui ne COMPILE pas n'apparaît pas dans un filtre `grep "●.*›"`** : « Tests: 47 passed » venait des
  AUTRES suites. Il faut toujours lire `Test Suites: … failed` et lancer le fichier seul.

- **Un témoin « avant la correction » fait par `git switch dev` est FAUX** : le switch emporte les modifications
  non commitées, et `compose up --build` peut même ne pas recréer le conteneur (« Running »). Il faut mettre de côté
  (`git stash push -u`), puis `up --build --force-recreate`, et vérifier dans l'image que le code neuf est absent.
- **Un test qui compare à la constante qu'il teste ne mord pas** : la mutation de la borne du fan-out l'a montré. La
  valeur attendue s'écrit dans le test.

- **Deux sessions « groupe A » sur le même poste (2026-11-15)**. La même consigne a été donnée à deux sessions,
  qui ont codé STORY-345 dans le **même checkout** et se sont écrasé les fichiers. L'utilisateur a tranché : **une
  seule session porte le lot** (`moneyvibes-apps-32`). Avant d'écrire dans un dépôt partagé du poste : `git status`,
  et si des fichiers qu'on n'a pas écrits apparaissent, `ListAgents`, puis s'arrêter.
- `@Prop` de `@nestjs/mongoose` sur un champ typé par une **union** (`'A' | 'B'`) fait échouer le **chargement du
  module** (« Cannot determine a type »). `tsc` ne le voit pas ; l'invariant `app.module` et `docker compose up` le
  voient. Il faut toujours `type: String` avec un `enum`.

- La recette de `prospera-recette` fait `up` **sans** `--build` : reconstruire à la main l'image du service modifié.
- `prospera-fiscal-service` : `test:conformite` exige un MongoDB en jeu de répliques ; un `mongo:7` jetable lancé avec
  `mongo/demarrer-mongo-fiscal.sh` (scripts en LF), `-p 127.0.0.1:27020:27017`, `MONGO_HOTE_ANNONCE=localhost:27017`.
- La suite unitaire du fiscal est instable en parallèle complet : `-w 2`.
- Scripts `mongo/` de fiscal-service en CRLF sur Windows : le conteneur `mongo-fiscal` ne démarre pas. Faire
  `git -c core.autocrlf=false checkout -- mongo/`.
- Jouer une commande de fiscal-service sans lever toute la pile :
  `docker compose -p grp-a -f docker-compose.yml -f prospera-recette/docker-compose.recette.yml -f prospera-recette/docker-compose.fiscal.yml --profile fiscal run --rm --no-deps fiscal-service node dist/<script>.js`
  (après `up -d --no-deps mongo-fiscal`).
