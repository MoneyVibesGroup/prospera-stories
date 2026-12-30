# STORY-1408 : livrer les écrans du cabinet dans une installation sur site

Status: proposed. Fiche écrite le 2026-12-26 par A en relais. Approuvée par B le même jour, avec cinq compléments ; quatre points tranchés par Fable, par délégation de l'utilisateur. **Aucun code** : l'utilisateur n'a pas encore décidé si les stories d'installation passent avant ou après la v1.0.

**Complexité :** forte (quatre dépôts)

**Épic :** EPIC-148. **Dépôts :** `prospera-frontend-expert-comptable`, `prospera-plateforme` (raccordement, manifeste, garde de publication), `agent-instance`, `prospera-auth-service` (AC-6, si ses réglages d'aujourd'hui ne suffisent pas).
**Dépend de :** 1344 (raccordements), 1374 (routes, adresse, certificat), 1379 (inscription fermée), **1410** (contrôle d'identité porté par l'ordre signé, pour l'AC-15). **Avant :** le premier cabinet installé, qu'elle bloque.
**Voisines :** 1402 pose son écran d'assistance dans une application qui doit donc être livrée ; 1403 (la centrale reconnaît les personnes de Money Vibes) ne touche pas ces écrans.
**Ancrage :** spine du moteur, AD-10 et AD-36 ; spine de `prospera-app`, règle « aucune valeur propre à une instance dans une variable `NEXT_PUBLIC_*` ».

---

## Pourquoi

Les services d'un cabinet ont un raccordement : l'agent sait les lancer. Ses écrans n'en ont pas. STORY-1374 ne livre que la coque (`prospera-app`), et la coque laisse l'application de l'expert-comptable hors de son champ. Un cabinet installé aurait donc des services, et aucune page à ouvrir.

## Ce qui est figé aujourd'hui

Lu dans le front, branche `a-chf-200-textes-fiscaux`, `fa5de33` (worktree `_wt-a-chaine-front`). Next recopie chaque `NEXT_PUBLIC_*` dans les fichiers à la compilation, **côté navigateur et côté serveur** : les changer au démarrage ne fait rien.

| Figé à la compilation | Où | Effet chez un client |
|---|---|---|
| **Douze adresses de services.** Obligatoires : `NEXT_PUBLIC_AUTH_URL`, `EC`, `KYC`, `DOSSIER`. Facultatives : `CATALOG`, `DOCUMENT`, `BALANCE`, `ESPACE_CLIENT`, `BILAN`, `COMPTABILITE`, `FISCAL`, `CABINET` | `src/lib/env.ts` | une image par client et par espace |
| Elles doivent être **complètes** (`z.url()`) : `/api` seul est refusé | même fichier | l'application ne peut pas dire « la même adresse que la page » |
| L'appel de **serveur à serveur** vers auth prend la même adresse, publique | `src/lib/auth/bff.ts`, `src/lib/espace-client/session-bff.ts` | la connexion passerait par l'adresse publique, dont Node ne connaît pas le certificat (autorité propre à l'instance, 1374) |
| `NEXT_PUBLIC_VERTICAL` ; absente, `cabinet` | `src/features/modules/config/registry.ts` | sans gravité ici |

Ce qui manque aussi :

| Manque | Constat |
|---|---|
| **Aucune image** | ni `Dockerfile`, ni `.dockerignore`, ni `output: "standalone"` dans `next.config.ts` |
| **Aucune route de santé** | sous `src/app/api`, seulement `auth/*` ; un raccordement exige `sante` |
| **Le schéma des raccordements refuse un écran** | il exige une base Mongo, Kafka, une audience et une variable d'espace (`scripts/raccordements.ts`) |
| **Des chemins qui se heurtent** | dossier, bilan, comptabilité et document servent tous `/api/v1/dossiers/{id}/…`. Aujourd'hui, seul le port les sépare |
| **Un lien mort** | le raccordement d'auth envoie « mot de passe oublié » vers `/reset-password` ; la page du front est `/reinitialiser-mot-de-passe`. **Corrigé tout de suite dans la plateforme de 1379** (`raccordements/auth.json`, l. 47 et 48), avec un essai qui fige les chemins ; ici, l'AC-10 le constate |
| **Trois services sans raccordement** | expert-comptable et kyc, pourtant obligatoires ici, et le BFF de l'espace client |

Ce qui est déjà bon : les polices sont prises à la compilation et servies par l'application. Aucune adresse extérieure n'a été trouvée dans `src`, hors exemples ; l'AC-9 le prouvera.

Ce qui est déjà écrit, à ne pas refaire : STORY-1379, front `98e3a1a` (branche `a-1379-front-inscription-fermee`). `INSTANCE_HEBERGEMENT` est lu par le serveur **à chaque demande** (`src/lib/instance.ts`), « Créer un compte » disparaît, `/register` ramène à la connexion. Il reste à lui donner ce réglage chez le client.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | **Une seule image** pour l'hébergé, l'essai et le réel de tous les clients. Aucune adresse, aucun espace, aucun nom de client dedans | la même empreinte lancée avec deux réglages donne deux installations ; recherche d'une valeur témoin dans les fichiers de l'image |
| AC-2 | Les réglages sont lus **au démarrage ou à la demande, partout** : chez le client, sur l'hébergé, en développement et en CI. Ils ont **d'autres noms** ; plus aucune adresse dans une variable `NEXT_PUBLIC_*`. Tout ce qui posait les anciennes (liste plus bas) change **dans la même story**. Un réglage obligatoire absent empêche le démarrage, et le journal le nomme | essai par réglage ; garde dans la CI qui refuse une `NEXT_PUBLIC_*` d'adresse ; une ancienne variable posée seule ne fait rien démarrer |
| AC-3 | **L'écran et l'API ont la même adresse**, celle de l'espace. Le navigateur n'appelle jamais une autre origine, et `CORS_ALLOWED_ORIGINS` reste absent des services | parcours dans un vrai navigateur, liste des origines appelées |
| AC-4 | Chaque service a son chemin, sans confusion possible : un même `/dossiers/{id}` demandé à dossier, bilan, comptabilité et document arrive au bon service. Une route interne reste injoignable (1374, AC-2) | un essai par service, sur un vrai Traefik |
| AC-5 | Le serveur du front joint auth **par le réseau de l'espace**, jamais par l'adresse publique. La connexion marche avec le certificat de l'instance | essai avec l'autorité propre de l'instance |
| AC-6 | Les essais de connexion se comptent **par personne qui se connecte**, pas pour tout le cabinet. Aujourd'hui, auth ne voit que l'adresse du serveur du front (FE-072), et la route de connexion est limitée à 5 par minute. **Auth ne croit l'adresse transmise que si l'appel vient du serveur du front ou de Traefik** ; sinon, un en-tête écrit à la main donnerait des essais sans limite | deux postes : l'un épuise ses essais, l'autre se connecte ; **un en-tête forgé**, envoyé par le navigateur et par un autre conteneur, ne change pas le compte |
| AC-7 | Le front a son **raccordement**, au manifeste signé : image, port, santé, mémoire, services appelés, `INSTANCE_ESPACE`, `INSTANCE_HEBERGEMENT=SITE`. Le schéma admet un écran, sans base ni bus, **sans rien relâcher pour les services** | juge ; un raccordement fautif par faute ; ceux d'aujourd'hui rejoués |
| AC-8 | **« Créer un compte » n'apparaît pas**, et `/register` ramène à la connexion, dans l'essai comme dans le réel. `INSTANCE_HEBERGEMENT` absent ou différent : la version est refusée à la publication et chez le client (`HEBERGEMENT_ABSENT`). Si l'inscription est tentée quand même, `INSCRIPTION_FERMEE` se lit en clair | essai sur l'image livrée ; mutation : le nom du front ôté des `lecteurs` de `HEBERGEMENT` |
| AC-9 | ⛔ **Internet coupé, tout marche.** Le serveur et le poste n'ont que le réseau du client : connexion, liste des clients, balance, bilan, téléchargement d'un PDF, déconnexion. Aucune demande ne sort, aucune page n'attend une réponse extérieure | essai réseau fermé, caches du navigateur vides ; toute demande hors de l'adresse de l'espace fait échouer |
| AC-10 | Chaque lien d'un courrier ouvre une page qui existe, dans le bon espace : invitation, mot de passe oublié, vérification et changement d'adresse. **Aucun geste, aucun courrier n'envoie un client du cabinet vers une page qui n'existe pas** (invitation d'un client, demande de pièce, partage d'un document) : le geste est absent, ou dit le texte du point 4 | essai qui compare les chemins des raccordements aux pages de l'image, puis parcours ; un essai par geste de l'espace du client |
| AC-11 | Le bandeau de l'essai est sur **toutes** les pages, connexion comprise ; jamais dans le réel (texte de 1374). Une session de l'essai ne sert à rien dans le réel | captures à 1280 et 360 ; cookies relus |
| AC-12 | Un service que la licence n'ouvre pas ne casse aucune page : l'entrée est absente ou l'écran le dit. Aucun nom de variable ni code technique à l'écran. **expert-comptable et kyc, jamais livrés ici, ne sont plus obligatoires** (`src/lib/env.ts` les exige aujourd'hui), et aucune page n'en dépend | un essai par service retiré, dont « expert-comptable absent » et « kyc absent » ; `/kyc` et `/billing` tapées à la main donnent le texte du point 2 ; `KYC_NOT_APPROVED` donne le texte de 1410 |
| AC-13 | Le front monte et revient en arrière **avec** les services de sa version, jamais seul. Une page ouverte pendant la mise à jour le dit au lieu d'échouer en silence, et prévient que la saisie non enregistrée est à refaire | mise à jour, puis retour |
| AC-14 | L'image tourne sans être racine, en lecture seule, sans secret dedans ni dans sa composition | garde de publication, `docker inspect` |
| AC-15 | ⛔ **Un cabinet neuf peut vraiment travailler** : du premier administrateur (1379) à un bilan ouvert, dans l'essai **et dans le réel**. ⛔ **Bloqué par STORY-1410** | parcours entier, vrai Docker |
| AC-16 | **Rien ne change sur l'hébergé** pour qui s'en sert ; seuls les noms des réglages changent (AC-2) | les mêmes parcours en `PLATEFORME`, suite entière du front |
| AC-17 | **À la racine de l'adresse, l'application du cabinet** (1374, AC-6 amendé). **Tranché le 2026-12-30** : le choix entre elle et la coque se lit dans le **métier signé par la licence** (STORY-1460) ; aucun module n'y entre, ni aucun réglage posé chez le client. Une installation n'a qu'une des deux | essai : un cabinet **sans** `missions` ouvre bien l'application du cabinet ; la licence d'un autre métier ouvre la coque ; jamais les deux. ⛔ **Ne peut pas passer avant STORY-1460** : non coché |
| AC-18 | **Ajouté le 2026-12-29.** Un cabinet n'a pas la coque : son application montre **le même numéro de Money Vibes**, avec la même règle. `SUPPORT_TELEPHONE` et `SUPPORT_HORAIRES` réglés : le numéro, cliquable, et les heures ; vide ou mal formé : « aux coordonnées de votre contrat ». Aucun numéro écrit dans une phrase. **Précisé le 2026-12-30** : une seule formule partout, écrite à un seul endroit du code, « Prévenez Money Vibes au +228 70 51 77 94, de 8 h à 18 h. », sans nommer de jour | essai : réglage changé, toutes les phrases changent ; réglage vide, aucun trou |

## Comment (proposé)

- **Les adresses.** La forme déjà choisie pour la coque : `/api/<code>/v1/…`, réécrit en `/api/v1/…` du service. La construction des adresses est dans `src/lib/api/services.ts`, et à part pour l'espace du client (`src/lib/espace-client/client.ts`) ; le reste du front garde ses préfixes. Une adresse par service reste un réglage possible, là où il n'y a pas de Traefik (développement, hébergé d'aujourd'hui) : **même lecture, au démarrage, partout**.
- **Qui pose les anciennes variables**, et change ici : dans le front, `.env.example`, `.github/workflows/ci.yml`, `vitest.config.ts`, `scripts/gen-api.mjs`, `.claude/rules/integration-gate.md`, les essais d'écran (`playwright.config.ts` et `playwright.gate.config.ts` lancent le front avec l'environnement du poste) et les `.env.local` des postes. Cherché aussi dans les compose de la racine et dans `prospera-recette` : aucun ne les pose. `frontend-admin-panel` a les siennes, hors de cette story.
- **Auth sait déjà ne croire que des adresses déclarées** (`TRUSTED_PROXIES`) ; chez un client, le raccordement n'y met que Traefik. Il faut y ajouter le serveur du front, à une adresse qui ne bouge pas, et que le front transmette l'adresse reçue de Traefik au lieu de la sienne.
- ⚠ **`/api/auth` est déjà pris** : le front y sert sa session (`/api/auth/login`, `refresh`, `logout`, `accept-invitation`), et son cookie porte ce chemin. Traefik ne doit envoyer à auth que `/api/auth/v1/`, et le cookie de session partirait alors aussi vers auth. La coque a réglé ce cas en déplaçant sa session (`/coque/session`) : faire de même.
- **Les réglages.** Le serveur lit son environnement et donne à la page une petite configuration : l'espace, l'hébergement, les services présents. L'adresse interne d'auth reste au serveur. Une page rendue à la compilation figerait ces valeurs : `connection()` l'interdit, comme dans `src/lib/instance.ts`.
- **Où joindre Money Vibes** (AC-18). La règle est écrite dans la coque, `src/coque/espace/money-vibes.ts` (`prospera-app` #30, STORY-1402) : mêmes noms, mêmes formes, mêmes mots. Les deux réglages sont à son raccordement, `installation`, non requis ; la valeur livrée est au gabarit de l'agent.
- **L'image.** `standalone`, Node 24, comme la coque ; les mesures d'usage de Next coupées. Les polices se prennent à la fabrication, chez Money Vibes, qui a internet.

## Contrat (A, le 2026-12-30)

Approuvé par B le 2026-12-30, avec trois réponses portées ici. Il s'appuie sur le raccordement d'un écran de STORY-1374 (`contrats-agent-v1.27`) ; le champ `metiers` y viendra avec STORY-1460, qu'écrit B. Aucune ligne n'est jouée.

### Ce que le raccordement `prospera-cabinet` dit

| Champ | Valeur | Pourquoi |
|---|---|---|
| `genre`, `socle` | `ECRAN`, `false` | un écran de métier : adresse fixe `.4`, page de panne `/cabinet/{status}` |
| `modules` | `["missions"]`, **provisoire** | devient `metiers: ["cabinet"]` avec STORY-1460 (AC-17). D'ici là, un cabinet dont la licence ne nomme pas `missions` ouvre la coque. Le choix n'est écrit qu'à cette ligne du raccordement |
| `port`, `sante` | `3100`, `/coque/sante` | libre au manifeste ; forme exigée d'un écran |
| `memoireMio` | `512` | comme la coque, à mesurer en L5 |
| `espaceDans` | `INSTANCE_ESPACE` | `ESSAI` ou `REEL` : le ruban |
| `reglages` | `INSTANCE_HEBERGEMENT=SITE` | AC-8 ; `prospera-cabinet` entre dans `HEBERGEMENT.lecteurs` : absent, `HEBERGEMENT_ABSENT` |
| `deduites` | `PROSPERA_PROXY_URL_INTERNE` (`PROXY`), requise | auth, joint par l'entrée interne |
| `installation` | `SUPPORT_TELEPHONE`, `SUPPORT_HORAIRES`, non requises | AC-18 |
| `services` | `PROSPERA_<SERVICE>_URL` : auth, catalogue et dossier requis ; document, balance, bilan, comptabilite, fiscal, cabinet, paie, ventes, ia non requis | dit seulement **quels services sont là**. L'adresse interne ne quitte jamais le serveur |
| `omises` | `PROSPERA_EC_URL`, `PROSPERA_KYC_URL`, `PROSPERA_ESPACE_CLIENT_URL`, `PROSPERA_VERTICAL` | les trois premiers ne sont pas livrés sur site ; le métier absent, c'est le cabinet |
| `pages` | `/accept-invitation`, `/reinitialiser-mot-de-passe`, `/verify-email`, `/confirmer-adresse`, `/acceptation`, `/devis`, `/facture` | chaque lien d'un courrier ouvre une page (AC-10) |

Trouvé par B à la relecture, vérifié dans `prospera-ventes-service` : les liens du devis et de la facture envoyés (`FACTURATION_DEVIS_LIENS_BASE_URL`, `FACTURATION_FACTURES_LIENS_BASE_URL`) menaient à des routes de l'API, qui rendent du JSON. Dans `raccordements/ventes.json`, ils mènent maintenant à `/devis` et `/facture`, et un essai fige les deux chemins. `FACTURATION_LIENS_BASE_URL` reste sous `/api/` : cette route rend un PDF.

⚠ **La coque n'a pas ces deux pages.** Une version qui la porte avec les ventes est refusée (`PAGE_SANS_ECRAN`), et c'est voulu : le refus tombera quand la coque servira `/devis/{jeton}` et `/facture/{jeton}`. À porter dans la fiche de STORY-1453, en cours de modification dans une autre branche.

### Ce qui se règle au démarrage, et plus à la compilation

- Un réglage par service, **`PROSPERA_<SERVICE>_URL`** à la place de `NEXT_PUBLIC_<SERVICE>_URL`. La valeur ne change pas : sur l'hébergé et les postes, on renomme.
- **Transition** : hors installation, l'ancien nom est encore lu quand le nouveau manque, à l'exécution seulement, par un seul fichier (`src/lib/reglages/anciens-noms.ts`), et le journal le dit. L'image livrée ne contient ni ne lit aucun ancien nom : un essai de son contenu le vérifie. **L'ancien nom sera retiré quand la file du front sera vide** ; c'est alors que l'AC-2 (« une ancienne variable posée seule ne fait rien démarrer ») sera tenu partout, et pas seulement dans l'image.
- **Une seule adresse** dès que `PROSPERA_PROXY_URL_INTERNE` est posée : le navigateur appelle `/api/<code>/v1/…` sur l'adresse de la page, le serveur appelle auth à `<entrée interne>/api/auth/v1/…`. Non posée (développement, hébergé d'aujourd'hui) : chaque service à son adresse, comme avant.
- `INSTANCE_HEBERGEMENT=SITE` sans entrée interne, ou sans `INSTANCE_ESPACE` : le serveur ne démarre pas.
- AC-11 suit l'AC-13 de 1374, amendé le 2026-12-30 : le ruban « Mode démo » sur toutes les pages de l'essai ; la phrase « Mode démo : rien de ce que vous saisissez ici n'est réel. » à la connexion et à l'accueil seulement.
- Le serveur écrit dans la page une petite configuration (hébergement, espace, chemins des services présents, numéro de Money Vibes). Aucune adresse interne n'y est.
- `dist/config/env.validation.js` et `dist/config/configuration.js` sont dans l'image, sans dépendance : la garde de publication les joue, comme pour la coque.

### Ce que l'agent doit savoir

- **Rien de neuf** : la route d'un écran de métier, son adresse `.4`, l'entrée interne et le refus de deux écrans de métier sont ceux de 1374.
- ⚠ **La session change de chemin** : `/api/auth/{login,refresh,logout,accept-invitation}` devient `/coque/session/…`, cookie compris. L'écran ne reçoit rien sous `/api/` : sans cela, personne ne se connecterait. Effet sur l'hébergé : chacun se reconnecte une fois.
- L'écran transmet à auth l'adresse reçue de Traefik, renouvellement compris (1374, AC-17) : l'AC-6 ne demande rien de plus à auth.
- ⚠ **Limite de l'AC-6**, la même que celle de l'AC-17 de 1374 : un autre conteneur de l'espace qui appelle l'écran **directement**, avec un `X-Forwarded-For` forgé, est cru. L'écran ne sait pas qui l'appelle ; il transmet la chaîne reçue. Le navigateur, lui, passe toujours par Traefik, qui efface la sienne.

### Une route fermée que l'écran appelait

« Agents et automatisations » (FE-192) appelait `/api/v1/instance/automatisations/{organisation}/…` du service `ia`. Le préfixe `instance` est **toujours fermé** par 1374, et il le reste.

Tranché avec B le 2026-12-30, puis fait par D : `ia` (`b28d149`) sert ces routes sous `/api/v1/automatisations/{organisation}/…`, et l'écran suit (front `0da967b0`, branche `d-chaine-front-3`). `ia` est un service non requis du raccordement ; sans son module, la page dit que ce n'est pas ouvert.

⚠ `0da967b0` n'est pas encore dans la branche de #238. Quand il y entre, l'exception `EN_COURS` de `src/app/adresses.test.ts` s'enlève. Les deux changements passent **avant** la première version publiée avec cet écran.

### À faire à la fusion

- **Front #181 (`fe-166-preuve`, FE-166) n'est pas dans la branche de #238** et doit être fusionné avant la première installation d'un cabinet : c'est là que l'associé réinitialise le second facteur d'un membre. #181 ajoute `/api/auth/second-code`, `/api/auth/activation` et `/api/auth/activation/confirmation`. Git ne verra aucun conflit, mais l'agent n'envoie rien à l'écran sous `/api/` : ces routes passent sous `/coque/session/…`, et la liste fermée des essais s'allonge d'autant. **La seconde des deux à fusionner s'en charge**, en corrigeant les routes, pas l'essai.
- **`lu.commit` du raccordement et `ORIGINE.json` de l'agent** citent des commits de branches : les remettre sur les commits de `dev`.

## Tranché (Fable, le 2026-12-26, par délégation de l'utilisateur ; `arbitrage-1408.md`)

| # | Question | Décision |
|:--:|---|---|
| 1 | Le dossier de conformité, dans l'espace réel | **kyc-service n'est pas exigé sur site, mais le verrou reste** : il s'ouvre sur une attestation de contrôle portée par l'ordre de naissance signé. Une story à part, **STORY-1410**, qui bloque l'AC-15 |
| 2 | expert-comptable-service | **On s'en passe sur site.** « Conformité » et « Abonnement » ne sont pas au menu. Une adresse tapée à la main ne donne ni page blanche ni erreur, mais le texte ci-dessous |
| 3 | Qui répond à la racine | **L'application du cabinet.** Une installation n'a qu'une des deux, et le choix est dans le manifeste signé (AC-17 dit comment). STORY-1374, AC-6, est amendée |
| 4 | L'espace du client du cabinet (`/espace`) | **Pas dans la première installation** : il ouvrirait l'installation à des personnes de dehors, par internet. Sa story viendra. Retirer l'entrée du menu ne suffit pas : voir AC-10 et AC-12 |

Textes, au mot près :

- Point 2 : « Cette page n'existe pas dans une installation chez vous. Votre abonnement et la vérification de votre cabinet sont réglés par votre contrat avec Money Vibes. »
- Point 4 : « L'espace de vos clients n'est pas disponible dans cette installation. »
- Espace réel pas encore ouvert : « L'espace réel n'est pas ouvert : Money Vibes n'a pas terminé la vérification de votre cabinet. », suivi de la formule de l'AC-18.
- Après une mise à jour (AC-13), la phrase finit par : « Ce que vous étiez en train de saisir sans l'avoir enregistré sera à refaire. »

**Ce que la phrase du point 4 remplace** (précisé le 2026-12-30) : les quatre vues de l'onglet « Avec le client » (Demandes, Accès, Relances, Commentaires). Toutes dépendent de l'espace des clients ; les commentaires aussi, car un fil s'ouvre sur une demande ou sur une pièce envoyée par le client. **« Facturation de l'entreprise » n'en dépend pas : elle reste**, si la licence l'ouvre, et disparaît sinon. Le geste qui l'installe chez une entreprise est absent : son dirigeant s'en sert depuis l'espace des clients. L'écran dit alors « Pas installée chez {entreprise}. Le dirigeant s'en sert depuis l'espace de vos clients. » (texte de A, à relire par le PO).

## Reste à l'utilisateur

- Installation avant ou après la v1.0.
- Dire au premier cabinet, **avant la signature**, que l'espace de ses clients et les pages « Abonnement » et « Conformité » ne sont pas dans son installation.

## Hors champ

La coque et les routes de Traefik elles-mêmes (1374) ; la console de Money Vibes, jamais livrée chez un client ; l'application mobile ; l'écran d'assistance (1402).

## Pas vérifié

Rien n'a été lancé : tout ceci est lu dans le code. Le comportement de Node avec l'autorité de l'instance, le comptage des essais derrière Traefik et la compilation `standalone` de ce front restent à essayer.
