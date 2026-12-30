# STORY-1374 : les routes de Traefik d'une instance, écrites par l'agent

Status: proposed. Fiche écrite le 2026-12-25 par A en relais, à relire par B. Relue et approuvée par B le 2026-12-25. Aucun code.

**Complexité :** moyenne

**Épic :** EPIC-148. **Dépôts :** `agent-instance`, `prospera-plateforme`, `centrale-service` (AC-6 : le refus de signer).
**Dépend de :** 1344 ; 1373 pour sauvegarder l'autorité ; **PRA-11 (l'image de la coque)** pour l'AC-6. **Avant :** la première instance ; le lien d'invitation de 1379 mène à une page de l'essai.
**Ancrage :** AD-10, AD-36, NFR-2 ; amendement du 2026-12-25.

---

## Pourquoi

Traefik lit ses routes dans le volume `routage`, mais aucun code n'y écrit. Les services tournent, et personne ne peut les atteindre.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | L'agent écrit les routes de chaque espace d'après les services posés : un nom d'hôte par espace, un chemin par service, déclaré à son raccordement | essais, vrai Traefik |
| AC-2 | Un service non posé, une route interne (`/interne`, santé, métriques) ou un service du socle ne sont **jamais** joignables de l'extérieur | juge du gabarit, puis essai de connexion |
| AC-3 | La route d'un espace ne mène jamais à un service de l'autre | essai |
| AC-4 | Les routes changent après la santé des services neufs, et avant l'arrêt des anciens ; un retour arrière remet les anciennes | essai, coupure entre deux gestes |
| AC-5 | Le fichier s'écrit d'un coup (`src/ecriture.ts`) ; un fichier refusé par Traefik laisse servir les routes d'avant, et l'agent le dit | vrai Traefik |
| AC-6 | **Amendé le 2026-12-26.** À la racine de l'adresse de l'espace : **la coque, ou l'application du métier quand l'installation en a une**, jamais les deux. L'écran a son raccordement ; écran et API sont sous la même adresse. Ce qui choisit est signé, pas un réglage posé chez le client | essai, page ouverte, avec la licence d'un cabinet et celle d'un autre métier ; **un essai par état de la licence** (expirée, lecture seule, gel) : l'application du cabinet reste à sa place ; licence à deux métiers : non signée |
| AC-7 | Les adresses publiques des liens (réinitialisation, invitation, logos, factures) mènent à une page qui existe, dans le bon espace | parcours en L5 |
| AC-8 | Un lien présigné de MinIO s'ouvre depuis le navigateur sans publier MinIO entier : lecture seule, buckets déclarés seulement | essai ; écriture et liste refusées |
| AC-9 | Sans rien demander au client, l'instance a son certificat, signé par une **autorité propre à elle** ; un certificat du client peut le remplacer | essai |
| AC-10 | Cette autorité ne peut signer **que** pour les noms de l'instance ; un certificat pour un autre nom est refusé par les navigateurs | essai sur Chrome, Edge, Firefox, Safari, Android |
| AC-11 | Un certificat renouvelé est servi **sans arrêter Traefik** ni couper une connexion en cours | vrai Traefik |
| AC-12 | Certificat du client : on prévient 30 jours avant l'échéance ; expiré, faux nom ou clé qui ne va pas, refusé à la pose et dit ; fini en service, celui de l'instance reprend et c'est dit | essai par phrase |
| AC-13 | **Amendé le 2026-12-30.** Le ruban « Mode démo » est sur toutes les pages de l'essai, connexion comprise, jamais dans le réel ; la phrase « Mode démo : rien de ce que vous saisissez ici n'est réel. » à deux endroits seulement, la connexion et l'accueil ; aucun bandeau | essais d'écran, un essai qui relit chaque page |
| AC-14 | Traefik en v3.8.x, à empreinte ; configuration d'aujourd'hui rejouée dessus | juge, vrai Traefik |
| AC-15 | La clé de la racine n'est écrite nulle part, même si l'outil est coupé au milieu ; recommencer donne une autorité neuve, jamais une moitié | essai : aucun fichier de l'instance ne la contient |
| AC-16 | **Ajouté le 2026-12-26 (STORY-1433).** Une application arrêtée, ou toutes pendant une restauration, donne une page simple en français, jamais l'erreur brute de Traefik (502, 504) ; elle disparaît seule quand l'application répond | essai, vrai Traefik, conteneurs arrêtés |
| AC-17 | **Ajouté le 2026-12-30.** Derrière l'écran, auth voit l'adresse de la PERSONNE : la limite de connexion et « Sessions ouvertes » se jugent poste par poste, jamais sur l'adresse du serveur de l'écran ; un `X-Forwarded-For` écrit par le navigateur, ou par un autre conteneur à l'entrée interne de Traefik, n'est jamais cru (limite : un conteneur de l'espace qui appelle l'écran lui-même, plus bas) | juge du gabarit, essais, vrai Traefik et vraie coque (auth simulé) |

## Traefik : quelle version

Vu le 2026-12-25 sur la source officielle ([calendrier](https://doc.traefik.io/traefik/deprecation/releases/), [versions](https://github.com/traefik/traefik/releases)) :

| Version | État |
|---|---|
| v3.3 (celle du gabarit) | plus aucun correctif |
| v3.6 et v2.11 | finies en août et septembre 2026 |
| v3.7 (écrite dans la spine jusqu'au 25/12) | correctifs de sécurité seulement ; v3.7.23 le 17/12/2026 |
| **v3.8** | soutien actif depuis le 23/11/2026 ; v3.8.3 le 17/12/2026 |

Depuis la 3.6, chaque version mineure est suivie environ six mois : le choix se refait à chaque veille (STORY-1384). Le passage de 3.3 à 3.8 traverse cinq versions ; lire leurs notes de migration d'abord.

## Les adresses (tranché)

- L'essai est `essai.<nom du réel>`. Si le réseau du client l'interdit, Money Vibes en fixe une autre à l'installation, toujours avec « essai » dedans.
- ~~Bandeau~~ : remplacé le 2026-12-30 par le ruban « Mode démo » et une phrase à deux endroits (AC-13).
- Guide : « Créez deux adresses dans votre réseau : prospera.votre-cabinet.tg pour le réel, essai.prospera.votre-cabinet.tg pour l'essai. »

## Le certificat (tranché : autorité de l'instance par défaut, certificat du client permis)

Guide : « Pour que le cadenas s'affiche, installez ce fichier une fois sur chaque ordinateur et chaque téléphone qui ouvre Prospera. Sans lui, le navigateur affiche un avertissement : n'entrez pas votre mot de passe tant qu'il n'a pas disparu. »

Et, pour qui fournit le sien : « Le certificat doit couvrir les deux adresses. » Le guide n'est pas dans ces dépôts : la phrase est à y porter.

Ce qu'on dit à la personne (arbitré le 2026-12-30, `src/certificats/phrases.ts`) :

- refusé à la pose : « Ce certificat est refusé : {raison}. Rien n'a été changé, le certificat d'avant reste en service. », puis le geste à faire quand la raison ne le dit pas ;
- une adresse manque : « Ce certificat ne couvre pas l'adresse de l'essai, {adresse}. Il doit couvrir les deux adresses. Rien n'a été changé. » ; « l'adresse du réel » dans l'autre sens ;
- fini en service : « Le certificat fourni par votre entreprise n'est plus valable depuis le {date}. Prospera utilise de nouveau son propre certificat. Sur un poste où celui-ci n'est pas installé, le navigateur affiche un avertissement. Posez un certificat valable. » (`GET /etat` et le bilan). « Prospera utilise de nouveau » n'est écrit que si c'est vrai.

⚠ **Pas prouvé, parce que pas possible aujourd'hui** : que l'alerte parte aussi aux adresses d'alerte de l'installation. C'est STORY-1434, qui n'est pas codée. D'ici là l'alerte se lit au journal, à `GET /etat`, au bilan du montage et au parc de Money Vibes ; aucun courrier ne part.

- **Limitée aux noms de l'instance** : contrainte de noms critique, qui liste **chaque** nom servi, un nom d'essai d'exception compris (il peut ne pas être sous le nom du réel) ; toute adresse IP exclue, usage serveur seul.
- ⚠ Un navigateur **n'est pas tenu** d'appliquer cette contrainte à une racine installée à la main (RFC 5280). La racine signe donc **une** autorité intermédiaire, contrainte elle aussi (contrainte critique sur les deux, `pathlen:0` sur l'intermédiaire). Tous vérifient la contrainte de l'intermédiaire.
- **La clé de la racine n'est jamais écrite** : elle naît, signe et disparaît dans la mémoire d'un seul processus. Ni disque, ni journal, ni sauvegarde.
- Traefik sert la chaîne : le certificat, puis l'intermédiaire. L'outil refuse de finir si la racine, l'intermédiaire et un certificat de contrôle ne se vérifient pas ensemble.
- **La clé de l'intermédiaire** ne quitte pas l'instance : un volume à l'exécuteur seul, jamais chez Traefik, ni dans l'échange, un journal ou le signal. Seule exception : la pièce chiffrée des sauvegardes (STORY-1373).
- **Durées** : racine et intermédiaire 10 ans, même échéance ; certificat 397 jours (si un navigateur d'AC-10 le refuse, on raccourcit), **refait par l'agent seul** 30 jours avant sa fin, avec une clé neuve. S'il n'y arrive pas, le bilan et la supervision le disent dès 21 jours avant, puis chaque jour.
- **Échéance de l'autorité** : un an avant, l'agent en crée une seconde, et le bilan alerte jusqu'au bout avec le fichier à installer ; les deux valent jusqu'à la fin de la première, puis Traefik passe à la seconde. Un poste oublié verra l'avertissement ce jour-là.
- **Une adresse change** : l'ancienne autorité ne peut pas la signer. Il en faut une neuve, à réinstaller sur chaque poste ; le dire avant de changer.
- **Restauration** : l'autorité de la sauvegarde n'est remise que si l'instance n'en a plus ; une autorité présente n'est jamais remplacée par une plus ancienne. Le certificat, lui, se refait. Autorité perdue sans sauvegarde : une neuve, à réinstaller partout.
- **Clé volée** : une autorité neuve, et l'ancienne à retirer de chaque poste ; rien ne la révoque à distance.
- ⚠ **Application mobile** : une application Android ne croit pas, par défaut, une autorité ajoutée par l'utilisateur ([source](https://android-developers.googleblog.com/2016/07/changes-to-trusted-certificate.html)). La nôtre devra l'accepter, ou le client fournir un certificat public.

**Traefik le peut** (vu le 2026-12-25). Les certificats sont dans la configuration dynamique et s'ajoutent « même quand Traefik tourne déjà » ([documentation](https://doc.traefik.io/traefik/reference/routing-configuration/http/tls/tls-certificates/)). Dans le [code de la v3.8](https://github.com/traefik/traefik/blob/v3.8/pkg/provider/file/file.go), leur contenu est lu à chaque chargement, mais seuls le dossier et ses fichiers de configuration sont surveillés, pas un sous-dossier. L'agent écrit donc le certificat et sa clé sous un **nom neuf**, puis le fichier de routes qui les nomme, en dernier.

## Qui répond à la racine (amendement du 2026-12-26)

Le cabinet ouvre son adresse pour travailler : la coque ne lui montrerait rien de son métier. Pour un cabinet, c'est donc l'application du cabinet (STORY-1408) qui répond.

⚠ Le manifeste de version est diffusé, **le même pour tous les clients** : seul, il ne peut pas dire quel écran a tel client. Il dit quels modules chaque écran sert (`raccordement.modules` : un service qui n'est pas du socle n'est lancé que si la licence ouvre l'un de ses modules), et la licence signée nomme ceux du client. Ce qui choisit est donc **le manifeste et la licence signée**, confirmé par B. La règle : si l'application du métier est lancée, elle prend la racine et la coque n'est pas lancée.

- **Le critère passera des modules au MÉTIER du client avec STORY-1460** (B, décidé le 2026-12-30) : la licence signée dira le métier, et le raccordement d'un écran les métiers qu'il sert. Un cabinet sans l'option `missions` garde ainsi son application. Rien ne change dans le code de cette story.
- **Le choix se fait sur les modules que la licence NOMME, pas sur leur état du jour.** Une licence expirée, en lecture seule ou en gel ne retire pas l'application du cabinet et ne met pas la coque à sa place : le client garde son écran, qui dit où il en est.
- **Deux applications de métier ouvertes par la même licence : la centrale refuse de la signer**, comme ses autres refus d'avant signature (`refusDeSigner`, `src/licence.ts`), avec une phrase, arbitrée le 2026-12-30 : « Ce contrat demande deux applications pour la même installation. Une installation n'en porte qu'une. Rien n'a été signé. Retirez du contrat les modules de l'une des deux. » (Les noms des applications ne sont pas au manifeste : la phrase ne les dit pas.) Un module déjà retiré, mais qui compte encore : « Le module « {module} » a été retiré, mais il compte encore. Une installation ne change pas d'application. Rien n'a été signé. » La centrale entre donc dans les dépôts de cette story.
- ⚠ Un écran de métier ne doit nommer, à son raccordement, que des modules **propres à ce métier**. Un module commun à plusieurs (la paie, la comptabilité) donnerait l'écran du cabinet à une entreprise, ou ferait refuser une bonne licence. La liste de l'application du cabinet se fixe avec 1408.

## Poser la coque : ce que son raccordement porte (AC-6 ; ajouté le 2026-12-29)

PRA-11 fait l'image, cette story la pose. Au 29/12, la coque n'a ni image ni raccordement. Ses réglages, lus dans `prospera-app` #30 (`27df931`), **à la demande**, jamais à la compilation :

| Réglage | Exigé | Ce que c'est |
|---|:--:|---|
| `PROSPERA_ESPACE` | oui | `ESSAI` ou `REEL`, en majuscules ; autre chose : `/coque/config` répond 500 |
| `PROSPERA_DEPLOIEMENT_ID` | oui | l'identifiant du déploiement ; absent : `/coque/config` répond 500 |
| `PROSPERA_PROXY_URL_INTERNE` | oui | l'adresse interne du proxy : la coque y appelle `/api/auth/v1/…` pour la session. Absente, personne ne se connecte |
| `PROSPERA_AUTRE_ESPACE_URL` | non | l'adresse de l'autre espace ; seule sa racine sert |
| `SUPPORT_TELEPHONE` | non | où joindre Money Vibes, le même réglage que `notification` ; vide ou mal formé : « aux coordonnées de votre contrat » |
| `SUPPORT_HORAIRES` | non | `HH:MM-HH:MM` ; vide ou mal formé : aucune heure n'est dite |

- Les deux derniers sont des réglages d'`installation` : leur valeur livrée est au gabarit de l'agent (plateforme, STORY-1402). Le jour où ce raccordement déclare `SUPPORT_HORAIRES`, l'ôter des `ATTENDUS` de `test/gabarits-instance.test.ts`, et lui donner une réponse factice bien formée (`08:00-18:00`) dans `scripts/garde-de-publication.ts` : sinon la sonde reçoit `factice.invalid`. Pas écrit avant : la coque se tait devant des heures mal formées, aucun essai ne rougirait.
- `NEXT_DEV_ORIGINS` ne sert qu'au développement : jamais au raccordement.
- **La santé** : `GET /coque/sante`. Elle se lit sur le réseau de l'espace (état du conteneur) et elle est **exclue de la route publique `/`** : la coque répond à la racine, donc une route posée sans exception la publierait (AC-2). Essai : l'adresse publique ne la rend pas, le conteneur est `healthy`.
- **Le port vient du raccordement**, jamais en dur dans l'agent. PRA-11 le fixe dans l'image : **3200**, lu dans `PORT`.
- **L'image, vue par PRA-11 (2026-12-29)** : utilisateur `node` (1000), commande `node --import ./brancher-journal.mjs server.js`, aucun fichier écrit, étiquettes `org.opencontainers.image.version` et `.revision`.
- ⚠ **Le raccordement d'aujourd'hui ne sait pas décrire un écran** (lu dans `prospera-plateforme`, `origin/dev`, le 2026-12-29) : `sante` n'accepte que `/api/v1/…`, donc pas `/coque/sante` ; `audience`, `mongo`, `kafka` et `espaceDans` (`PROSPERA_ESPACE` convient) sont obligatoires, et la coque n'a ni base ni Kafka ; la garde de publication joue `dist/config/env.validation.js` et `dist/config/configuration.js`, que la coque n'a pas. À ouvrir ici, dans le schéma et dans la garde, sans affaiblir la règle des services.

## Raccordement d'un écran (contrat ; 2026-12-30, approuvé par B sur le fond, corrigé le même jour)

Étiquette **`contrats-agent-v1.27`**. Les mêmes fichiers `raccordements/<service>.json`, le même manifeste signé (`services[].raccordement`). La source
est `scripts/raccordements.ts` de `prospera-plateforme` ; en cas d'écart avec cette section, c'est elle qui fait foi.

### 1. Le schéma d'un écran

Un champ de plus, `genre`. **Absent : un service, comme aujourd'hui.** Aucun champ d'un service ne devient facultatif ; un raccordement d'hier reste valable.

| Champ | Service (sans `genre`) | Écran (`genre: "ECRAN"`) |
|---|---|---|
| `mongo`, `kafka`, `audience` | obligatoires | **interdits** |
| `minio`, `redis`, `identite`, `jetons`, `public` | permis | **interdits** |
| `pages` (chemins de pages, §2) | facultatif : où il envoie une personne | obligatoire : ce qu'il sert (liste vide permise) |
| `sante` | `/api/v1/…` | `/coque/…` ; la seule forme permise |
| `sortie` | vrai ou faux | toujours `false` |
| `port`, `espaceDans`, `services`, `adresses`, `deduites`, `reglages`, `installation`, `secrets`, `memoireMio` | obligatoires | obligatoires (listes vides permises) |
| `commande`, `utilisateur` (manifeste), `lu`, `omises` (fichier) | obligatoires | obligatoires |

- Chaque refus a son essai, **dans les deux sens** : un écran qui nomme une base est refusé ; un service sans base, ou à la santé `/coque/…`, l'est aussi.
- `socle: true`, `modules: []` : la coque. `socle: false` et des `modules` : l'application d'un métier. Un écran ne nomme que des modules propres à son métier.
- **Un module peut être nommé par un service ET par un écran** (missions : `cabinet` et l'écran du cabinet), jamais par deux services ni par deux écrans.
- Un écran n'est ni dans `AUDIENCES`, ni dans `SERVICES_PAR_MODULE`, ni dans `SERVICES_DU_SOCLE` : personne ne l'appelle. Il n'a ni compte, ni base, ni secret Mongo.
- Deux valeurs déduites de plus, ouvertes à tous : `AUTRE_ESPACE` (l'adresse `https://` de l'autre espace ; **rien** quand l'organisation n'en a pas, et ce n'est pas un manque
  au bilan) et `PROXY` (`http://<adresse de Traefik dans l'espace>:8080`,
  une entrée à lui, jamais publiée, qui sert les mêmes API que l'adresse publique).

Le raccordement de la coque (`raccordements/coque.json`) :

```json
{
  "genre": "ECRAN", "service": "coque", "socle": true, "modules": [], "port": 3200, "sante": "/coque/sante", "espaceDans": "PROSPERA_ESPACE",
  "services": [], "adresses": [], "pages": [], "reglages": [], "secrets": [], "sortie": false, "memoireMio": 512,
  "deduites": [
    { "variable": "PROSPERA_DEPLOIEMENT_ID", "de": "INSTANCE", "requise": true },
    { "variable": "PROSPERA_PROXY_URL_INTERNE", "de": "PROXY", "requise": true },
    { "variable": "PROSPERA_AUTRE_ESPACE_URL", "de": "AUTRE_ESPACE", "requise": false }
  ],
  "installation": [{ "variable": "SUPPORT_TELEPHONE", "requise": false }, { "variable": "SUPPORT_HORAIRES", "requise": false }]
}
```

### 2. Les chemins publics d'un service

Un champ facultatif au schéma, `public`. **Sans lui, un service n'est jamais joignable de l'extérieur.**

```json
"public": { "codes": ["paiement"], "directs": ["/api/v1/public/liens", "/api/v1/public/notifications"], "internes": [] }
```

- `codes` : `/api/<code>/v1/<reste>` mène à `/api/v1/<reste>` du service, la forme de la coque et du cabinet (1408). Un code n'a qu'un service ; `v1` est interdit.
- `directs` : des chemins servis tels quels, pour les liens que le service bâtit lui-même. Seulement ce chemin et ce qui est dessous.
- **Toujours fermés, quoi que déclare un service** : sa route de santé (lue dans `sante`), et tout ce qui est sous `/api/v1/` puis `interne`, `service`, `instance`, `admin`,
  `console`, `health`, `metrics` ou `docs`, sans tenir compte des majuscules. Vu dans le code du 30/12 : les routes appelées de service à service sont là (celle des corrections de
  document y passe, `3d2867d`). `admin` et `console` sont à la console de Money Vibes : ni la coque (#28 à #33), ni l'écran du cabinet (`eec5ed9a`) ne les appellent.
- **La santé d'un écran l'est aussi** : `/coque/sante`, lue dans `sante`, se demande sur le réseau de l'espace et n'a aucune route à l'adresse publique.
- **La fermeture se juge sur le chemin qui ARRIVE au service**, après réécriture et décodage, pas sur l'adresse tapée. `/api/instance/v1/etat-publie/…` arrive en
  `/api/v1/etat-publie/…` : ouvert, `instance` n'est là qu'un code. `/api/dossier/v1/instance/…` arrive en `/api/v1/instance/…` : fermé. Une barre oblique, une contre-oblique ou un
  caractère nul encodés sont refusés à l'entrée. Les mêmes routes, les mêmes fermetures sur l'entrée interne (`PROXY`).
- `internes` : les préfixes de plus qu'un service veut fermer. Le catalogue ferme `catalog/admin`, `naissances` et `offres`. **Pas `mises-en-service`** : `GET /mises-en-service/{organisationId}`
  est ouvert au membre qui détient `instance:bilan:consulter` (PRA-09), pour la date que le bilan de la coque attend ; ses autres routes exigent un droit de la plateforme.
- `minio.public.buckets` : les buckets qu'un lien présigné peut ouvrir, à nommer un par un. Lecture seule, avec une signature dans l'adresse.

**Les pages envoyées aux personnes** (AC-7). `LIEN_SANS_ROUTE` ne voit que les adresses sous `/api/`. Les autres sont des pages, servies par un écran : un écran dit les siennes dans `pages` ;
un service dit dans `pages` celles qu'il bâtit lui-même (auth : `/accept-invitation`), ses `adresses` disent le reste. La publication compare, écran par écran, avec tous les services qui
peuvent tourner avec lui, et refuse la version (`PAGE_SANS_ECRAN`).

⚠ **Au 30/12, la coque n'en sert aucune.** Une version qui la porte est refusée tant qu'une page manque : un client recevrait un lien mort. Tranché le 2026-12-30 :

| Page | Qui l'envoie | Où elle s'écrit |
|---|---|---|
| `/reinitialiser-mot-de-passe`, `/accept-invitation` | auth | dans la coque, par une fiche à part du groupe A. L'écran du cabinet les a déjà |
| `/acceptation` | cabinet | déjà écrite dans FE-144 (branche `fe-144`, pas encore sur `dev`) : l'écran du cabinet (1408) doit porter FE-144 |
| `/espace-declarant/invitation` | fiscal | FE-119, bloquée. D'ici là, `ESPACE_DECLARANT_URL` n'est **pas** posée dans `raccordements/fiscal.json` et la page n'est pas déclarée ; FE-119 lèvera les deux ensemble (le lien est `${ESPACE_DECLARANT_URL}/invitation?jeton=…`) |

**Limite, tant que FE-119 n'est pas là** : l'employeur peut encore demander une invitation, et elle finit « non aboutie ». Aucun message ne part (B, lu dans fiscal `origin/dev`,
`invitations.service.ts:228-244` ; pas rejoué).
Arbitré le 2026-12-30 : cacher le geste, avec « L'invitation des salariés n'est pas disponible dans cette installation. », si l'écran **sait** que la page manque. Il ne le sait pas : au
30/12, aucun écran d'invitation n'existe dans `prospera-app` ni dans `prospera-frontend-expert-comptable` (`origin/dev`), et l'API de fiscal ne dit que `ECHEC_ENVOI`. Rien n'est donc
touché. **Demande au service fiscal** : un indicateur, ou un refus nommé, quand `ESPACE_DECLARANT_URL` n'est pas posée, avec « L'invitation n'est pas disponible dans cette installation. Aucun
message n'est parti. » FE-119 le lira.

Nouvelles fautes à la publication : `PAGE_SANS_ECRAN`, `CODE_EN_DOUBLE`, `CHEMIN_EN_DOUBLE`, `CHEMIN_FERME` (un `directs` sous un préfixe fermé), `LIEN_SANS_ROUTE` (une adresse envoyée à une
personne, sous `/api/`, que rien ne sert), `BUCKET_PUBLIC_INCONNU`, `DEUX_ECRANS_DU_SOCLE`.

⚠ **Trois adresses d'aujourd'hui ne mènent nulle part** et sont corrigées ici : `APP_PUBLIC_URL` d'auth (`/api/v1` → `/api/auth/v1`), les trois liens de ventes
(→ `/api/ventes/v1/facturation/…`), et `DESABONNEMENT_BASE_PUBLIQUE` de notification (vide → `/api/notification/v1` : le service ajoute `/desabonnement/<jeton>`, sans `/api/v1`).

### 3. La garde de publication d'un écran

La garde **ne s'ouvre pas** : même sonde, mêmes refus, aucune exception pour un écran. C'est l'image qui s'y plie. Elle porte, comme un service,
`dist/config/env.validation.js` (`validerEnvironnement`) et `dist/config/configuration.js` (`lireConfiguration`, dont le résultat a `espace`), en CommonJS, produits à sa
construction **depuis le module que l'écran emploie vraiment**. Un essai de l'écran refuse toute autre lecture de `process.env` (`NODE_ENV` excepté) : sinon la garde jugerait un
module que personne ne lit.

| La faute | Le refus |
|---|---|
| une variable requise oubliée au raccordement | `RACCORDEMENT_REFUSE_PAR_L_IMAGE` |
| une variable déclarée que l'image ne connaît pas | `VARIABLE_INCONNUE_DE_L_IMAGE` |
| une variable lue, ni posée ni dans `omises` | `VARIABLE_NON_DECLAREE` |
| l'espace mal pris, dans l'essai ou dans le réel | `ESPACE_NON_PRIS` |

### 4. Qui est lancé

`servicesLances(raccordements, modules)`, la seule définition, pour la garde et pour l'agent. `modules` : ceux que la licence **nomme**, quel que soit leur état.

1. Un écran de métier est lancé si la licence nomme l'un de ses modules.
2. S'il y en a un, l'écran du socle n'est pas lancé : l'écran de métier prend la racine.
3. Deux écrans de métier (`DEUX_ECRANS_DE_METIER`) : la centrale ne signe pas la licence. Si elle arrive quand même :
   - **une licence, sans changement de version** : l'agent la refuse, garde la précédente et l'écran en service, et le signale (son journal, son état, le contact suivant) ;
   - **une version** qui apporte le second écran : refusée à la première étape, avant de rien changer.
4. La centrale lit les applications de métier et leurs modules au manifeste **signé de la version visée** ; version pas encore publiée, elle ne juge rien. Un module payé qui ouvrirait
   la seconde application attend hors de la licence.
5. ⚠ **Limite** : un module retiré reste nommé dans la licence, donc il compte. Un client qui change de métier n'a pas de chemin aujourd'hui.

**Ce que l'agent dit** (`GET /etat`, exécuteur 1.23.0) :

- `adresses.espaces[]` : `espace`, `nom`, et `routes` (`ABSENTES`, `SERVIES`, `NON_CONFIRMEES`, `REFUSEES`) ;
- `adresses.certificat` : `null`, ou `source` (`INSTANCE`, `CLIENT`) et `expireLe` ;
- `adresses.alertes[]` : ce qui demande quelqu'un, un code et parfois une échéance ;
- `licenceRefusee` : **absent** quand rien n'est refusé (jamais `null`) ; sinon `code` (`DEUX_ECRANS_DE_METIER`) et `depuis` ;
- `texte`, sur une alerte, quand un code et une date ne suffisent pas à la personne (le certificat du client fini).

**Ce que le contact en porte** (`supervision.adresses`, contact 1.20.0 ; relevé par B le 2026-12-30) : `certificat`, `alertes[]` (`code`, `echeance`) et `licenceRefusee`. Un état,
redit à chaque contact ; ni nom d'hôte, ni phrase. Une centrale d'avant refuse tout le contact : l'agent repart sans ce champ, et l'écrit à son journal (`CENTRALE_EN_RETARD`).

**Ce que la centrale en fait** : une alerte au parc par code qui coupe l'accès (`ROUTES_REFUSEES`, `AUTORITE_ILLISIBLE`, `CERTIFICAT_NON_RENOUVELE`, `CERTIFICAT_DU_CLIENT_REFUSE`,
`CERTIFICAT_ABSENT`), levée au premier contact qui ne la dit plus ; `ROUTES_NON_CONFIRMEES` au deuxième contact de suite seulement. Le reste est un avertissement daté. Une alerte
ou une licence refusée passe le voyant à l'orange. Aucun courrier. Un contact sans ce champ ne lève rien. Le contact est quotidien : une alerte se voit au contact suivant.

**Où la centrale refuse deux applications** : à `PUT` et `GET …/modules`, au parc, à la signature, et **au choix de la version** (`PUT …/version-cible` : 409, `code` et `texte`), avant
d'écrire. Un correctif de sécurité qui ferait deux applications n'est jamais imposé (état `DEUX_ECRANS_DE_METIER` de son horloge). Limites :

- un contrat créé avec une version **pas encore publiée** n'est pas jugé à sa création ; dès la publication, le refus se voit au parc (orange) ;
- « retirez les modules » ne suffit pas pour un module déjà signé : retiré, il compte encore (d'où la seconde phrase) ;
- un écran de métier qui **change de nom** d'une version à l'autre voudrait l'adresse `.4` pendant que l'ancien l'a encore : la version échoue et revient.

### 5. Versions et ordre

- **Agent minimal : `agent-0.23.0`.** Un agent plus ancien refuse un manifeste qui porte un écran, ou un champ `public` : il garde sa version, sans rien casser.
  La **centrale** lit ce schéma elle aussi : elle passe à la v1.27 avant de recevoir la première version qui en porte. Le catalogue, non : `version-recue.ts` ne valide pas le schéma et ne
  lit pas `raccordement` (contrôlé par B sur `a473ea3`).
- Ordre : plateforme (contrat) → **centrale en service** → agent → l'image de la coque → la première version publiée avec la coque. La centrale AVANT l'agent : devant une
  centrale plus ancienne, l'agent tait `supervision.adresses` et l'éditeur ne voit aucune de ces alertes.
- ⛔ **AC-17 en service (agent, puis image de la coque) AVANT l'image d'auth de STORY-1456.** Cette story met une adresse entière en pause après 30 échecs en 15 minutes : si auth voit
  l'adresse de l'écran à la place de celle des personnes, 30 fautes de frappe ferment la connexion à toute l'organisation.
- **Traefik** : v3.8.3, à son empreinte. Les deux failles des règles par chemin y sont corrigées : CVE-2025-47952 (GHSA-vrch-868g-9jx5) depuis la 3.4.1, CVE-2025-66490 (GHSA-gm3x-23wp-hc2c)
  depuis la 3.6.3 ; la v3.3.7 d'avant avait les deux. Le comportement se prouve sur un vrai Traefik, dans la passe Docker : `INTERNE`, `%69nterne`, `%2f`, `//interne`, `/./interne`,
  `x/../interne`, à l'adresse publique et par l'entrée interne ; aucune ne doit atteindre le service. **Écrit, pas joué au 30/12.**
- `prospera-cabinet` (1408) : le même contrat, avec `socle: false`, ses modules, et sa santé sous `/coque/…`.

## L'adresse de la personne, derrière l'écran (AC-17)

Le navigateur se connecte par l'écran (`/coque/session/…`), qui appelle auth par l'entrée interne de Traefik. Sans rien faire, auth voit toutes les personnes à l'adresse de l'écran.

| Maillon | Ce qu'il fait | Ce qui l'empêche de mentir |
|---|---|---|
| Traefik, entrée publique | écrit `X-Forwarded-For` avec l'adresse du poste | aucun `trustedIPs` : l'en-tête du navigateur est effacé (juge `ORIGINE_CRUE`) |
| L'écran | le reporte **tel que reçu**, à chaque appel à auth : connexion, second facteur, enrôlement, invitation, mot de passe, **renouvellement** compris (auth compare l'adresse à celle de la session ; B et D, 2026-12-30) | un seul endroit écrit ces en-têtes (`entetesAmont`) ; un essai refuse un appel à auth qui s'en passe |
| Traefik, entrée `interne-<espace>` | croit l'écran, et ajoute l'adresse de l'écran à la suite | `trustedIPs` : les deux adresses de l'écran, `.3` (socle) et `.4` (métier), jamais une plage ; la route rend 404 à tout autre conteneur ; l'entrée n'est pas publiée sur l'hôte |
| auth | remonte la chaîne de droite à gauche | `TRUSTED_PROXIES` (`MANDATAIRES`) : Traefik **et** les deux adresses de l'écran ; Traefik seul, auth retiendrait celle de l'écran |

- **Un conteneur recréé garde son adresse** : elle est écrite dans la composition (`ipv4_address`), hors de la plage où Docker tire les autres (`.128/25`). Si elle est prise, le conteneur ne
  démarre pas et la version échoue : on ne retombe jamais sans bruit sur une adresse commune.
- **La preuve** (`passe-traefik.ts`, `docker.sh adresses`) ne dépend pas de la règle d'auth. Sur un même compte : cinq échecs depuis le poste A ; A est en pause même avec le bon mot de passe ;
  B se connecte ; un `X-Forwarded-For` écrit par le navigateur ne change rien, ni pour A ni pour B. Jouée avec la règle d'aujourd'hui (cinq demandes par minute et par adresse) et avec celle
  de STORY-1456 (cinq échecs sur le couple adresse + compte : 429 `CONNEXION_EN_PAUSE` ; trente sur l'adresse). Puis : deux postes donnent deux adresses dans « Sessions ouvertes », le
  renouvellement porte celle de chacun, et la coque **recréée** garde la sienne. ⚠ Traefik et la coque y sont vrais, **auth y est simulé** ; le vrai auth derrière la coque reste à voir en L5.
- ⚠ **Limite connue** (relevée par B, 2026-12-30) : un autre conteneur de l'espace peut appeler l'écran lui-même (`http://<écran>:3200/coque/session/ouvrir`) avec un
  `X-Forwarded-For` forgé. L'écran le reporte tel que reçu, puis Traefik et auth le croient. Il faut déjà tenir un conteneur de l'espace, et la limite par compte de STORY-1456
  reste. Le fermer demande un réseau propre à Traefik et aux écrans : hors de cette story. `docker.sh adresses` montre ce qui se passe, sans le juger.
- ⚠ Sur Docker Desktop (Windows, macOS), le port publié montre l'adresse de la passerelle de Docker à la place de celle du poste. À vérifier sur la machine du client dès le montage.

## La page quand une application est arrêtée (AC-16)

Traefik est dans le projet de l'agent : une restauration ne l'arrête pas. Il ne sert pas de page lui-même : il faut un petit serveur de plus dans ce projet (même image, sans
secret) et une règle d'erreur dans les routes, donc le gabarit et son juge à mettre à jour.

- Adresse de l'entreprise : « Prospera est fermé pour le moment. » / « Vous ne pouvez pas y travailler pour l'instant. Adressez-vous à la personne qui s'occupe de Prospera dans
  votre entreprise. »
- Adresse ouverte aux clients du cabinet, ou application demandée inconnue : ne pas nommer Prospera. « Le service est fermé pour le moment. » / « Réessayez plus tard. Si cela dure,
  adressez-vous à votre cabinet. »
- La page ne dit ni la cause, ni qu'un courrier est parti : elle ne le sait pas. Elle garde le code d'erreur (jamais 200), porte `Cache-Control: no-store` et se
  recharge seule de temps en temps.
- **Seulement sur les routes des écrans, et seulement pour 502 et 504.** Posée sur les API, la règle remplacerait les réponses 502 et 503 de nos propres services.
  Une API arrêtée laisse donc passer l'erreur brute de Traefik, qui n'est pas du JSON : l'écran doit le traiter comme une panne, avec sa phrase habituelle.
- Le petit serveur est un conteneur à part : même image, ni secret ni volume, racine en lecture seule, sur un réseau à lui avec Traefik seul. Jamais l'exécuteur (il tient
  le socket Docker) ni le contact (il tient l'identité de l'instance).
- Essais : un service qui répond lui-même 503 en JSON garde sa réponse ; conteneur arrêté et conteneur supprimé, sur un vrai Traefik 3.8 (même code ? pas mesuré).

Textes arbitrés par Fable le 2026-12-26, par délégation de l'utilisateur (`arbitrage-1433.md`, complément 2). Limites de la règle et serveur à part : B, le 2026-12-26.

## Repères

- `adresseDe` (`src/executeur/raccordement.ts`) rend déjà `essai.<nom>` : reste à permettre l'autre nom, refusé sans « essai » dedans.
- L'adresse de Traefik est fixe par espace (`TRUSTED_PROXIES` en dépend) : ne pas la changer.
- `routage` est déjà monté en écriture chez l'exécuteur, en lecture chez Traefik.

## Décisions

La racine à clé jamais écrite, l'intermédiaire et les durées : B, le 2026-12-25. L'adresse de l'essai et le certificat ont été arbitrés par Fable le 2026-12-25, par délégation de l'utilisateur. Qui répond à la racine (AC-6) : Fable, le 2026-12-26, par délégation de l'utilisateur (`arbitrage-1408.md`, point 3), d'accord avec B.

Les textes du 2026-12-30 (ruban et phrase de l'essai, deux applications, module retiré, certificat, invitation) : Fable, par délégation de l'utilisateur (`arbitrage-1374-1453.md`, points a à f), avec une exception :
le mot du ruban reste « Mode démo », choisi par l'utilisateur le 08/12. L'adresse de la personne transmise aussi au renouvellement : B et D, le 2026-12-30.
