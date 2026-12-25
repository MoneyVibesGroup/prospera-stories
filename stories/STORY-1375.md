# STORY-1375 : charger chez le client les images signées d'une version

Status: proposed. Fiche écrite le 2026-12-25 par A en relais, à relire par B. Aucun code.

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

## Repères

- Les images de Chainguard ne servent qu'en développement ; SILO est le secours, même format de disque. Détail : `_passation-groupe-B/lot10-etats/arbitrage-stockage-s3.md`.
- MinIO officiel n'est plus corrigé : le commit choisi doit porter les correctifs de 2026, et dire d'où ils viennent.
- L'étiquette `prospera.version` n'est plus sur les services (STORY-1344) : AC-5 suffit pour ne recréer que ce qui change.
- La veille mensuelle des failles est STORY-1384.

## Reste à trancher

- Tranché par B : pas de registre, un seul chemin pour les sites en ligne et coupés. AD-9 est amendée (prospera-stories #1970).
- **Au juriste** : la forme de l'offre du code source (AGPL-3.0), dans l'archive ou par une adresse.
