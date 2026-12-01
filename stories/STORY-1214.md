# STORY-1214 : Le profil de la société dit QUI l'a créé et QUI l'a modifié en dernier

Status: done — **livrée le 2026-12-01** : prospera-balance-service **#183** (`dev` `53146ea`, fusionnée en rebase le 2026-12-01 à 21:34 UTC) ; voir « Livraison ». Ajout du 2026-12-01 au lot 7 du groupe A
(`coordination/PLAN-LOT-7-GROUPE-A-2026-11-25.md`), demande de l'utilisateur : « c'est important de le savoir ».
Identifiant pris dans la plage ouverte STORY-1200 → 1499 (plafond lu : STORY-1213).

**Épic :** EPIC-SOCLE-PROFIL (profil société, STORY-079 / 529) · **Dépôt :** `balance-service` · **Frontal associé :**
`FE-040` (écart levé, `prospera-frontend-expert-comptable`).

---

## Pourquoi

Après FE-040, l'écran du profil affichait « Version N · modifiée le … » sans le « par … » de la maquette. Le service
gardait déjà l'auteur de chaque champ modifié dans `profils_societe_audit` (`parUserId`, `le`, `version`), mais aucune
route ne le servait, la version 1 (création) n'avait aucun auteur, et `ProfilSocieteResponseDto` ne rendait que
`version` et `updatedAt`.

## Contrat (champs OPTIONNELS : rien ne casse)

`ProfilSocieteResponseDto`, sur les routes du dossier **et** sur les routes dépréciées `/profil-societe` :

| Champ | Sens |
|---|---|
| `creeParUserId` | `sub` du JWT de la création (POST). Absent d'un profil créé avant cette story : jamais inventé. |
| `modifieParUserId` | `sub` du JWT de la dernière écriture (PATCH, application OCR). |
| `modifieLe` | date ISO de cette écriture. |

## Décisions

- D-1214-1 : l'auteur vient **toujours** du `sub` du JWT, jamais d'un champ du client (le corps est en liste blanche :
  `modifieParUserId` dans un PATCH ⇒ 400). Il est posé dans la même opération atomique que le `$inc` de `version`
  (`appliquerPatch`) et à l'insertion (`inserer`).
- D-1214-2 : écritures concernées : `creer`, `modifier`, `appliquerDepuisOcr` (le profil n'est écrit nulle part ailleurs ;
  le régime n'écrit plus le profil depuis STORY-303 ; l'importateur de démonstration et la migration n'ont pas
  d'utilisateur : auteur absent).
- D-1214-3 : un profil **ancien** (version ≥ 2, sans `modifieParUserId`) retrouve son dernier modificateur dans la
  dernière entrée d'audit de son dossier (`parUserId` et `le` de la plus haute version), posé en mémoire à la lecture,
  jamais écrit. Le créateur d'avant reste inconnu (la version 1 n'est pas historisée).
- D-1214-4 : l'événement Kafka `profil.societe.consolide` n'est **pas** modifié : c'est le canal de la migration D8
  (balance → dossier-service), contrat copié octet pour octet chez le consommateur (`PROFIL_EVENT_SCHEMA_VERSION` = 1,
  changement de contrat = 2 dépôts), et aucun consommateur n'a besoin de l'auteur.

## Ce qui doit être vrai à la fin

1. AC-1 : POST ⇒ `creeParUserId` = `sub` du jeton ; PATCH par un autre utilisateur ⇒ `modifieParUserId` = ce `sub`,
   `creeParUserId` inchangé, `modifieLe` posé.
2. AC-2 : l'application OCR signe le profil comme un PATCH.
3. AC-3 : un profil d'avant : la lecture rend le `parUserId` de la dernière entrée d'audit ; sans entrée, pas d'auteur.
4. AC-4 : un auteur envoyé dans le corps est refusé (400) ; jamais écrit.
5. AC-5 : les routes dépréciées servent les mêmes champs.

## Livraison

**PR** : prospera-balance-service #183 (`53146ea` sur `dev`) ; front associé : prospera-frontend-expert-comptable #71 (`df4ea57` sur `dev`, FE-040, amendement AUTEUR-PROFIL).

**Preuves** : unitaires du profil (service, repository, application OCR : sub du JWT passé à l'écriture, ancien profil ⇒ audit le plus haut, version 1 ou sans audit ⇒ pas d'auteur) ; e2e du contrat HTTP `profil-societe` (créé par A, modifié par B ; profil d'avant ; `modifieParUserId` dans le corps ⇒ 400) ; **e2e complète du service : 38 suites, 2 340 tests verts** ; unitaires : 5 978 verts, 3 en échec sur `referentiel-assets-coherence` (compare à la copie de `bilan-service` du poste, sans rapport) et 12 suites qui ne se chargent pas sur l'hôte (binding natif `@confluentinc/kafka-javascript` absent) : le service démarre dans l'image Docker (gate). **Gate réel** (`docker compose up`, image reconstruite depuis `dev` `53146ea`) : voir FE-040, amendement AUTEUR-PROFIL.

**Pas de CI** sur le dépôt balance-service : les preuves ci-dessus sont locales. **Non modifié** : événement `profil.societe.consolide` (D-1214-4) ; importateur de démonstration et migration (pas d'utilisateur ⇒ auteur absent).
