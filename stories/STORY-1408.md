# STORY-1408 : livrer les écrans du cabinet dans une installation sur site

Status: proposed. Fiche écrite le 2026-12-26 par A en relais, à relire par B. **Aucun code** : l'utilisateur n'a pas encore décidé si les stories d'installation passent avant ou après la v1.0.

**Complexité :** forte (trois dépôts, et un point à trancher qui peut en toucher d'autres)

**Épic :** EPIC-148. **Dépôts :** `prospera-frontend-expert-comptable`, `prospera-plateforme` (raccordement, manifeste, garde de publication), `agent-instance`.
**Dépend de :** 1344 (raccordements), 1374 (routes, adresse, certificat), 1379 (inscription fermée). **Avant :** le premier cabinet installé, qu'elle bloque.
**Voisines :** 1402 pose son écran d'assistance dans une application qui doit donc être livrée ; 1403 (fiche pas encore écrite, réservée) ne touche pas ces écrans.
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
| **Un lien mort** | le raccordement d'auth envoie « mot de passe oublié » vers `/reset-password` ; la page du front est `/reinitialiser-mot-de-passe` |
| **Trois services sans raccordement** | expert-comptable et kyc, pourtant obligatoires ici, et le BFF de l'espace client |

Ce qui est déjà bon : les polices sont prises à la compilation et servies par l'application. Aucune adresse extérieure n'a été trouvée dans `src`, hors exemples ; l'AC-9 le prouvera.

Ce qui est déjà écrit, à ne pas refaire : STORY-1379, front `98e3a1a` (branche `a-1379-front-inscription-fermee`). `INSTANCE_HEBERGEMENT` est lu par le serveur **à chaque demande** (`src/lib/instance.ts`), « Créer un compte » disparaît, `/register` ramène à la connexion. Il reste à lui donner ce réglage chez le client.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | **Une seule image** pour l'hébergé, l'essai et le réel de tous les clients. Aucune adresse, aucun espace, aucun nom de client dedans | la même empreinte lancée avec deux réglages donne deux installations ; recherche d'une valeur témoin dans les fichiers de l'image |
| AC-2 | Les réglages sont lus **au démarrage ou à la demande**. Plus aucune adresse dans une variable `NEXT_PUBLIC_*`. Un réglage obligatoire absent empêche le démarrage, et le journal le nomme | essai par réglage ; garde dans la CI qui refuse une `NEXT_PUBLIC_*` d'adresse |
| AC-3 | **L'écran et l'API ont la même adresse**, celle de l'espace. Le navigateur n'appelle jamais une autre origine, et `CORS_ALLOWED_ORIGINS` reste absent des services | parcours dans un vrai navigateur, liste des origines appelées |
| AC-4 | Chaque service a son chemin, sans confusion possible : un même `/dossiers/{id}` demandé à dossier, bilan, comptabilité et document arrive au bon service. Une route interne reste injoignable (1374, AC-2) | un essai par service, sur un vrai Traefik |
| AC-5 | Le serveur du front joint auth **par le réseau de l'espace**, jamais par l'adresse publique. La connexion marche avec le certificat de l'instance | essai avec l'autorité propre de l'instance |
| AC-6 | Les essais de connexion se comptent **par personne qui se connecte**, pas pour tout le cabinet. Aujourd'hui, auth ne voit que l'adresse du serveur du front (FE-072), et la route de connexion est limitée à 5 par minute | deux postes : l'un épuise ses essais, l'autre se connecte |
| AC-7 | Le front a son **raccordement**, au manifeste signé : image, port, santé, mémoire, services appelés, `INSTANCE_ESPACE`, `INSTANCE_HEBERGEMENT=SITE`. Le schéma admet un écran, sans base ni bus, **sans rien relâcher pour les services** | juge ; un raccordement fautif par faute ; ceux d'aujourd'hui rejoués |
| AC-8 | **« Créer un compte » n'apparaît pas**, et `/register` ramène à la connexion, dans l'essai comme dans le réel. `INSTANCE_HEBERGEMENT` absent ou différent : la version est refusée à la publication et chez le client (`HEBERGEMENT_ABSENT`). Si l'inscription est tentée quand même, `INSCRIPTION_FERMEE` se lit en clair | essai sur l'image livrée ; mutation : le nom du front ôté des `lecteurs` de `HEBERGEMENT` |
| AC-9 | ⛔ **Internet coupé, tout marche.** Le serveur et le poste n'ont que le réseau du client : connexion, liste des clients, balance, bilan, téléchargement d'un PDF, déconnexion. Aucune demande ne sort, aucune page n'attend une réponse extérieure | essai réseau fermé, caches du navigateur vides ; toute demande hors de l'adresse de l'espace fait échouer |
| AC-10 | Chaque lien d'un courrier ouvre une page qui existe, dans le bon espace : invitation, mot de passe oublié, vérification et changement d'adresse | essai qui compare les chemins des raccordements aux pages de l'image, puis parcours |
| AC-11 | Le bandeau de l'essai est sur **toutes** les pages, connexion comprise ; jamais dans le réel (texte de 1374). Une session de l'essai ne sert à rien dans le réel | captures à 1280 et 360 ; cookies relus |
| AC-12 | Un service que la licence n'ouvre pas ne casse aucune page : l'entrée est absente ou l'écran le dit. Aucun nom de variable ni code technique à l'écran | un essai par service retiré |
| AC-13 | Le front monte et revient en arrière **avec** les services de sa version, jamais seul. Une page ouverte pendant la mise à jour le dit au lieu d'échouer en silence | mise à jour, puis retour |
| AC-14 | L'image tourne sans être racine, en lecture seule, sans secret dedans ni dans sa composition | garde de publication, `docker inspect` |
| AC-15 | ⛔ **Un cabinet neuf peut vraiment travailler** : du premier administrateur (1379) à un bilan ouvert, dans l'essai **et dans le réel**. Voir le point 1 à trancher | parcours entier, vrai Docker |
| AC-16 | **Rien ne change sur l'hébergé** | les mêmes parcours en `PLATEFORME`, suite entière du front |

## Comment (proposé)

- **Les adresses.** La forme déjà choisie pour la coque : `/api/<code>/v1/…`, réécrit en `/api/v1/…` du service. Seul `src/lib/api/services.ts` change ; le reste du front garde ses préfixes. Sur l'hébergé et en développement, la forme d'aujourd'hui reste possible par réglage.
- ⚠ **`/api/auth` est déjà pris** : le front y sert sa session (`/api/auth/login`, `refresh`, `logout`, `accept-invitation`), et son cookie porte ce chemin. Traefik ne doit envoyer à auth que `/api/auth/v1/`, et le cookie de session partirait alors aussi vers auth. La coque a réglé ce cas en déplaçant sa session (`/coque/session`) : faire de même.
- **Les réglages.** Le serveur lit son environnement et donne à la page une petite configuration : l'espace, l'hébergement, les services présents. L'adresse interne d'auth reste au serveur. Une page rendue à la compilation figerait ces valeurs : `connection()` l'interdit, comme dans `src/lib/instance.ts`.
- **L'image.** `standalone`, Node 24, comme la coque ; les mesures d'usage de Next coupées. Les polices se prennent à la fabrication, chez Money Vibes, qui a internet.

## À trancher avant le code

| # | Question | Proposé |
|:--:|---|---|
| 1 | **Le dossier de conformité, dans l'espace réel.** dossier-service, balance et bilan refusent tout tant qu'il n'est pas approuvé (`KYC_NOT_APPROVED` ; seul l'essai en est dispensé). Seul kyc-service l'approuve, et il n'est pas livré sur site. Je n'ai trouvé ni story ni code qui réponde : **le réel d'un cabinet installé resterait fermé, écrans livrés ou non** | sur site, ne pas l'exiger : le contrat est signé et l'ordre de naissance approuvé par deux personnes de Money Vibes. Une story à part, dans chaque service qui l'exige. À confirmer par le PO |
| 2 | **expert-comptable** : le front lui demande l'état du cabinet (`/ec/tenant/state`) et les offres (`/ec/billing/plans`). Le livrer, ou s'en passer sur site ? | s'en passer : l'adresse vérifiée est dans la session, les modules ouverts dans l'état publié. Les pages « Conformité » et « Abonnement » disparaissent sur site |
| 3 | **Qui répond à la racine de l'adresse**, l'application du cabinet ou la coque ? 1374 (AC-6) y met la coque | pour un cabinet, l'application du cabinet. Une installation n'a qu'une des deux |
| 4 | **L'espace du client du cabinet** (`/espace`) passe par un BFF sans raccordement | hors de cette story : le menu ne le propose pas sur site. Une story suivante si le premier cabinet le demande |

## Hors champ

La coque et les routes de Traefik elles-mêmes (1374) ; la console de Money Vibes, jamais livrée chez un client ; l'application mobile ; l'écran d'assistance (1402).

## Pas vérifié

Rien n'a été lancé : tout ceci est lu dans le code. Le comportement de Node avec l'autorité de l'instance, le comptage des essais derrière Traefik et la compilation `standalone` de ce front restent à essayer.
