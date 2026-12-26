# STORY-1398 : sur site, le catalogue dépose lui-même les règles et les plans livrés avec la version signée

Status: proposed. Fiche écrite le 2026-12-25 par A en relais, relue par B le même jour : d'accord pour coder.

**Complexité :** moyenne (le catalogue, plus la fabrication)

**Épic :** EPIC-148. **Dépôts :** `platform-catalog-service` ; `prospera-plateforme` (garde de publication) ; `prospera-fiscal-service` et `balance-service` (la liste des paquets fiscaux).
**Dépend de :** 1391 (le droit suit la version en service). **Avant :** la première installation chez un client.
**Remplace :** la part « référentiels » de l'AC-9 de STORY-1375.

---

## Pourquoi

Sur site, un module installé prend la plus haute version **active au catalogue** que la version de Prospera sait servir. Or rien ne met de version au catalogue d'un client : la console exige un compte de plateforme, que personne n'a sur site ; le semis ne pose volontairement aucune version ; la licence ne nomme que des codes ; le manifeste dit ce que les services savent servir, sans les octets.

Sur une instance neuve, aucun module qui a des règles ne s'ouvrirait : `VERSION_ATTENDUE`, pour toujours.

## Ce qui a été choisi

Les octets voyagent **dans l'image du catalogue**. Le manifeste signé porte l'empreinte de l'image, donc la leur. Ni canal, ni ordre, ni fichier de plus ; un site sans Internet reçoit la même image (STORY-1375). Environ 5 Mo pour tous les plans et paquets d'aujourd'hui.

Le catalogue porte un dossier `referentiels-livres/` et son index, écrits par un programme de copie : `code`, `version`, `sha256`, `octets`, dépôt, commit et fichier d'origine.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | **Copie, jamais à la main.** Un programme copie les fichiers depuis les dépôts qui les tiennent, à un commit fixé, et vérifie l'empreinte que ces dépôts déclarent. Un fichier retouché, ou absent de l'index, fait tomber l'essai | essai du catalogue, un octet changé |
| AC-2 | **Au démarrage, sur site seulement** (`INSTANCE_HEBERGEMENT=SITE`) : chaque version livrée va au stockage de l'espace, puis devient une `ReferentielVersion` `ACTIVE`, par le même chemin que STORY-149 : mêmes contrôles, empreinte calculée par le serveur, comparée à l'index | essai |
| AC-3 | ⛔ **La plateforme hébergée ne change pas** : ni fiche, ni objet, ni ligne de santé | essai, même démarrage en `PLATEFORME` |
| AC-4 | **Rejouable, jamais d'écrasement.** Même couple, même empreinte : rien. Même couple, autre empreinte : refus `REFERENTIEL_EN_CONFLIT` au journal et à la santé, avec les deux empreintes ; l'ancien reste, les autres versions se déposent | essais, dont `2024.2`, `2025.2` et `2026.3` posées ailleurs sous d'autres octets |
| AC-5 | **Deux catalogues démarrent ensemble** : une seule fiche, un seul objet, aucune erreur. ⛔ Le perdant n'efface pas l'objet du gagnant (point 2 plus bas) | essai concurrent |
| AC-6 | **Coupure entre le stockage et la base** : au redémarrage, le même objet se réécrit au même endroit, puis la fiche se crée. Aucune fiche sans son objet | essai |
| AC-7 | **Stockage vide sous une base pleine** (restauration partielle) : une fiche déposée par ce mécanisme dont l'objet manque le retrouve, à la même adresse | essai |
| AC-8 | ⛔ **Le dépôt n'empêche jamais le catalogue de démarrer.** Stockage absent ou disque plein : le service démarre, la santé le dit, le dépôt se retente (1 minute, puis de plus en plus tard, 1 heure au plus) | essais des deux pannes, puis reprise |
| AC-9 | **Un dépôt n'avance aucun droit** : 1391 seule en décide. Mais après un dépôt neuf, la projection de la licence est relancée tout de suite, sans attendre l'annonce du lendemain | essai : version annoncée d'abord, dépôt ensuite |
| AC-10 | **Un retour en arrière ne retire rien** : l'ancienne image livre moins, ce qui est posé reste | essai |
| AC-11 | **À la fabrication** : chaque couple dit par `referentielsServis()` de balance, bilan et fiscal a ses octets dans l'image du catalogue ; sinon la publication est refusée, `REFERENTIEL_NON_LIVRE`, avec le service, le code et la version. Balance et fiscal disent tous deux les paquets `fiscal-*` : un couple dit par un seul des deux est refusé, `REFERENTIEL_FISCAL_EN_DESACCORD` | garde de publication |
| AC-12 | **À la fabrication** : un couple déjà livré ne change jamais d'octets sous le même numéro | essai du catalogue, empreintes gelées |
| AC-13 | **Retirer une version reconnue fausse.** L'index porte une liste de retraits, écrite à la main et relue : code, version, motif. Au démarrage, sur site, la version passe `DEPRECATED` par le chemin existant. Rejouable, et jamais de retour à `ACTIVE`, même par une image plus ancienne. Un droit ou un exercice qui l'a déjà la garde | essais : version posée puis retirée ; retirée puis rejouée ; image d'avant |
| AC-14 | **Preuve entière** : base et stockage vides, le catalogue démarre, un module s'installe, un exercice 2027 charge son paquet fiscal par `artifactUri` | vrai MongoDB et vrai MinIO, étape à part, Docker |

La santé dit `referentiels` : `DEPOSES`, `EN_ATTENTE` ou `EN_CONFLIT`, avec les couples en cause. Elle reste à 200 : un 503 ferait tomber les services qui attendent le catalogue, donc l'installation entière.

## Quatre points, acceptés par B le 2026-12-25

1. **Personne ne dit servir les paquets `fiscal-*`.** Balance et bilan listent leurs plans ; le fiscal liste `syscohada-revise`, le seul code que ses formats de dépôt nomment, et lit les `fiscal-*` au stockage. Deux conséquences : AC-11 ne les couvre pas, et un code que personne ne dit ne bouge pas (règle de 1391), donc **une nouvelle année fiscale n'arriverait jamais chez un client déjà installé**.
   Retenu : balance et fiscal les disent tous deux, avec les mêmes codes et versions. Balance les tire de son registre (`paquet-fiscal-registry.ts`). Le fiscal, qui fabrique ces paquets (`scripts/paquets-lf/construire.mjs`), en écrit la liste, embarquée dans son image et rendue par `referentielsServis()`. Un essai relit chaque paquet listé avec le vrai lecteur. Les octets se copient depuis balance, qui les publie ; les deux dépôts doivent porter la même empreinte.
2. **Le chemin de STORY-149 a un piège ici.** Il donne à chaque objet un nom tiré au hasard, et l'efface si la fiche existe déjà. Pour AC-5 et AC-6, l'objet livré porte son empreinte dans son nom (`referentiels/<code>/<version>/<sha256>.json`) : la réécriture tombe au même endroit. Mais alors l'effacement du perdant détruirait l'objet du gagnant : il ne se fait pas pour un dépôt livré. Le dépôt par la console ne change pas.
3. **`publishedBy` ne peut pas dire le numéro de Prospera au premier démarrage** : le catalogue l'apprend de l'agent, après. Une variable qui le porterait ferait recréer le service à chaque version (AC-5 de 1375). Retenu : `livraison:<empreinte de l'index>`. L'index est dans l'image, l'image est au manifeste signé : on remonte à la version. Le journal dit les deux dès que la version est connue.
4. **Déprécier sur site n'existe pas.** Rien ne peut y retirer des règles reconnues fausses : la console est fermée. Ajouté à cette story par B : AC-13.

## Deux limites connues, sans code (relecture de B, 2026-12-26)

1. **Deux catalogues sur un même site.** Si l'un reçoit l'annonce de la licence et que l'autre fait le dépôt, aucun des deux ne relance la projection : elle attend l'annonce suivante, au plus tard le lendemain. Sans effet aujourd'hui : un site n'a qu'un catalogue. À reprendre avant d'en mettre deux.
2. **Avant la première version publiée**, un dépôt peut encore changer les octets d'un paquet sous le même numéro. La copie le refuse (AC-12), et c'est voulu. Pour repartir, dans un seul commit relu : supprimer `index.json` et `octets/`, relancer `npm run referentiels:copier` sur les nouveaux commits, puis refaire à la main les empreintes gelées de `livraison.spec.ts`. ⛔ Permis seulement tant qu'aucune version n'est publiée. Après, des octets corrigés prennent un nouveau numéro, et l'ancien va aux retraits (AC-13).

## Hors de cette story

- Livrer des règles sans nouvelle version de Prospera. Un correctif qui change l'image du catalogue les porte déjà.
- Valider une loi de finances : les paquets restent « à valider par un expert », et leur texte le dit.
- L'avertissement avant un retour en arrière : STORY-1391 et STORY-1399.
