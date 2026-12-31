# STORY-1375 : charger chez le client les images signées d'une version

Status: in-progress. Codée le 2026-12-31 dans les trois dépôts par A en relais de B, PR en brouillon. ⛔ Rien de ce qui demande un vrai Docker n'est joué : la construction de `minio` et de `mc`, AC-3, AC-8. Fiche écrite le 2026-12-25.

**Complexité :** forte (transport, vérification, et deux images bâties par nous)

**Épic :** EPIC-148. **Dépôts :** `agent-instance`, `centrale-service`, `prospera-plateforme` (la publication).
**Dépend de :** 1193 (publication), 1344. **Avant :** la première instance.
**Ancrage :** AD-7, AD-9, AD-11, FR-22 ; arbitrage du 2026-12-25 sur le stockage S3.

---

## Pourquoi

L'agent refuse une version dont une image manque (`IMAGE_ABSENTE`), et rien n'en charge aucune. Aucune version ne peut donc s'installer.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | L'agent obtient les images d'une version, socle et agent compris, **une archive par image, au format OCI**, tirée de la centrale en mTLS par le contact ; sur un site coupé, les mêmes archives déposées (FR-22). Une seule façon de les lire ensuite | essais des deux chemins |
| AC-2 | Chaque image est comparée à l'empreinte du manifeste signé **avant** d'être utilisable ; une image fausse est effacée et dite | essai, image retouchée |
| AC-3 | L'image chargée se retrouve par la référence que l'agent emploie, empreinte comprise (l'archive OCI garde l'index et l'empreinte ; `docker load` peut les perdre) | vrai Docker |
| AC-4 | Une coupure reprend où elle en était ; le disque est mesuré avant de commencer (`DISQUE_INSUFFISANT`) | essais |
| AC-5 | **Une image inchangée garde la même référence d'une version à l'autre** ; sinon Compose recrée un service qui n'a pas changé | garde de publication |
| AC-6 | Les images de la version en service et de la précédente ne sont jamais effacées ; les plus anciennes le sont | essai |
| AC-7 | `minio` et `mc`, celui de l'image de l'agent compris, sont bâtis par nous depuis les sources, à commit fixé ; licence AGPL-3.0 et code source joints à la version | version publiée |
| AC-8 | À chaque changement de `minio` ou de `mc` : une **ancienne sauvegarde** se relit, et la pose des comptes se rejoue sans erreur | passe Docker |
| AC-9 | La version signée apporte ce que la partie A attend : catalogue, packs, référentiels. Ce qui manque est nommé à la publication | garde de publication |
| AC-10 | L'image de l'agent se charge et se met à jour par le même chemin, hors du plan d'une version (AD-3) | essai |

## Ce qui est fait

| # | Où | État |
|:--:|---|---|
| AC-1 | `agent-instance` `contact/images.ts`, `executeur/images.ts` ; `centrale-service` `images.ts` | codé, essais verts |
| AC-2 | copie privée comparée à l'empreinte signée, puis chargée ; l'archive fausse est effacée et dite (`ARCHIVE_FAUSSE`) | codé, essais verts |
| AC-3 | `docker image save` par le **nom** de l'image ; après le chargement, l'empreinte est relue. Magasin d'images de containerd exigé (`MAGASIN_D_IMAGES_ANCIEN`) | codé, essais sur un faux Docker ; **vrai Docker à jouer** |
| AC-4 | reprise au dernier octet (`Range`) ; place mesurée avant de demander quoi que ce soit | codé, essais verts |
| AC-5 | `REFERENCE_CHANGEE`, `REFERENCE_REUTILISEE` à la publication ; `--precedente` reprend l'archive telle quelle | codé, essais verts |
| AC-6 | purge : jamais une version en service, d'avant, visée, d'un plan ou d'une réponse ; seulement ce que l'agent a chargé ; jamais de force | codé, essais verts |
| AC-7 | `images/minio/Dockerfile` (plateforme), étape `mc` du `Dockerfile` de l'agent : commit fixé, vérifié, licence et code source **dans** l'image | écrit, **jamais construit** |
| AC-8 | – | **à jouer** en passe Docker |
| AC-9 | `SOCLE_INCOMPLET` nomme chaque service du socle absent de la version ; `IMAGE_NON_LIVREE` chaque image absente | codé, essais verts |
| AC-10 | l'image de l'agent est livrée et chargée par le même chemin, jamais posée par un plan | chargement codé ; **son remplacement reste un geste de l'installateur** (à arbitrer) |

## Le parcours

1. **Publication** (`publier-version.ts --archives <dossier>`) : une archive par image, nommée `<sha256>.tar` ; le manifeste signé porte `images[]`
   (rôle, référence, empreinte, empreinte et taille de l'archive, place prise une fois chargée).
2. **Centrale** : les archives d'abord, dans `CENTRALE_IMAGES` ; le manifeste ensuite. Une archive absente ou coupée : `422 ARCHIVES_ABSENTES`.
3. **Agent** : la version visée est connue, le plan attend (`IMAGES_EN_CHEMIN`, ou `DISQUE_INSUFFISANT` avec ce qu'il faut libérer). Ce n'est pas
   une version en échec.
4. **Site relié** : le contact tire `GET /api/centrale/v1/images/{sha256}`, au même certificat que le contact, une image à la fois.
   **Site coupé** : les mêmes fichiers déposés dans `images/` du volume d'échange ; `GET /promotion` les nomme.
5. L'exécuteur compare, charge, relit l'empreinte, efface l'archive. La dernière image chargée, le plan s'ouvre.

**Contrat :** `contrats-agent-v1.31` (contact 1.24.0, exécuteur 1.25.0). **Agent :** `agent-0.26.0`.

## Mise en service

1. La centrale, avec `CENTRALE_IMAGES`.
2. L'agent 0.26.0 partout. ⚠ Un agent d'avant refuse un manifeste qui porte `images`.
3. Bâtir `images/minio`, poser son nom et son empreinte dans `gabarits/instance/espace.compose.json`. ⛔ D'ici là aucune version ne se publie avec
   ses images : celle de Chainguard n'a pas d'étiquette (`IMAGE_SANS_ETIQUETTE`).
4. La première version avec `images`.

La toute première fois chez un client, l'agent n'existe pas : l'archive de l'agent et celle de Traefik se comparent et se chargent à la main
(`gabarits/instance/README.md`).

## Décisions prises

- **L'archive est signée à l'octet**, pas seulement l'image : une seule comparaison, avant que Docker ne lise quoi que ce soit.
- **Docker lit une copie privée**, jamais l'échange : le contact, sans privilège, y écrit encore.
- **Un site coupé et un site relié lisent les mêmes fichiers** ; seul celui qui les pose change.
- **Le corps d'une publication peut faire 1 Mio** à la centrale, contre 128 Kio pour les autres gestes : seize raccordements pèsent déjà 57 Kio, un
  manifeste avec tous les métiers et ses images aurait été refusé.
- **Une image que la machine ne sert pas** (un modèle de langage au-dessus de son palier) n'est ni demandée ni attendue.
- Réserve de disque : 2 Gio libres une fois tout chargé. L'échange et Docker sont supposés sur le **même disque**.

## Repères

- Les images de Chainguard ne servent qu'en développement ; SILO est le secours, même format de disque. Détail : `_passation-groupe-B/lot10-etats/arbitrage-stockage-s3.md`.
- MinIO officiel n'est plus corrigé : le commit choisi doit porter les correctifs de 2026, et dire d'où ils viennent.
- L'étiquette `prospera.version` n'est plus sur les services (STORY-1344) : AC-5 suffit pour ne recréer que ce qui change.
- La veille mensuelle des failles est STORY-1384.

## Reste à trancher

- Tranché par B : pas de registre, un seul chemin pour les sites en ligne et coupés. AD-9 est amendée (prospera-stories #1970).
- **Au juriste** : la forme de l'offre du code source (AGPL-3.0). Fait en attendant : la licence et le code source exact, dépendances comprises,
  sont dans l'image (`/usr/share/minio`, `/usr/share/mc`).
- **À arbitrer** : qui remplace l'agent qui tourne ? Recommandation : l'installateur, comme aujourd'hui ; l'image neuve est déjà sur la machine. Un
  agent qui se remplace seul et échoue laisse l'installation sans personne pour revenir en arrière.
- **À décider avec 1384** : combien de versions la centrale garde dans `CENTRALE_IMAGES` (plusieurs dizaines de Gio chacune). Recommandation :
  toute version encore servie ou visée par une installation, puis un ménage à la main.
