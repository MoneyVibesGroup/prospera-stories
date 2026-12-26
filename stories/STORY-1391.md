# STORY-1391 : sur site, un module installé reçoit ses nouveaux référentiels

Status: proposed. Fiche écrite le 2026-12-25 par A en relais, relue et acceptée par B le même jour. Aucun code.

**Complexité :** moyenne (deux dépôts, plus une correction dans le service fiscal)

**Épic :** EPIC-148. **Dépôts :** `platform-catalog-service`, `prospera-plateforme` (accusé), `prospera-fiscal-service` (AC-6).
**Dépend de :** 1382. **Avant :** la première instance chez un client.

---

## Pourquoi

STORY-1382 ne pose les référentiels qu'à l'installation d'un module. Deux nouveautés n'atteignent donc jamais un module déjà installé :

- un **code** ajouté ensuite par une licence ;
- une **version** livrée par une nouvelle version signée de Prospera : l'année suivante, ou une édition corrigée de la même année.

Sans la seconde, un cabinet installé en 2027 ne pourrait clore aucun exercice 2028.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Un code ajouté par une licence s'ajoute au droit du module **installé**, sans réinstallation ni geste de personne. S'il n'est pas encore au catalogue de l'instance, l'accusé garde `REFERENTIEL_ATTENDU` avec ce code, et le droit se complète quand il arrive | essais, dans les deux ordres d'arrivée |
| AC-2 | Une version signée de Prospera qui apporte une **année nouvelle** l'ajoute au droit des modules qui portent ce code **et dont la licence le nomme encore**. Les années déjà ouvertes restent | essai ; un code sorti de la licence ne reçoit pas l'année nouvelle |
| AC-3 | Une **édition corrigée** remplace, dans le droit, celle de la même année : jamais deux éditions d'une même année, qui donneraient `PAQUET_FISCAL_AMBIGU` | essai : 2027.1, puis 2027.2 |
| AC-4 | Les codes fiscaux et leurs éditions se reconnaissent par la règle de `editions-fiscales.ts` (catalogue #168, reprise dans #169), la **même** pour l'octroi, l'installation et la mise à jour | essai, et mutation |
| AC-5 | Un exercice déjà rattaché garde sa version, et la lit encore quand elle n'est plus dans le droit. Le passage à la nouvelle reste un recalcul, motivé, fait par une personne | essai du fiscal, avec les deux éditions |
| AC-6 | **Une obligation déjà calculée se lit encore sur la version qui l'a produite**, même remplacée (voir plus bas) | essai du fiscal, rouge aujourd'hui |
| AC-7 | Module suspendu, retiré, ou désinstallé par une personne : son droit ne se rouvre pas parce qu'un référentiel arrive | un essai par cas |
| AC-8 | Le droit, l'état publié et l'accusé s'écrivent dans une seule transaction ; une licence ou une version rejouée ne change rien et n'émet rien | essai, vrai MongoDB |
| AC-9 | Un code qui **disparaît** d'une licence ne ferme rien : aucune date n'est signée, comme pour un module. Il reste dans le droit avec les versions déjà ouvertes, ne reçoit plus d'année nouvelle ni d'édition corrigée, et l'accusé le dit (`REFERENTIEL_RETIRE_SANS_DATE`). S'il revient dans une licence, il se complète | essai : disparu, version neuve livrée, revenu |
| AC-10 | **Une seule version par code dans un droit**, partout, plateforme hébergée comprise : la nouvelle version d'un plan comptable REMPLACE l'ancienne. Un exercice déjà commencé garde la sienne ; seule une personne peut l'en changer. `smt-togo` et `syscohada-revise` sont deux codes : un cabinet peut porter les deux | essais du catalogue (octroi, package, offre qui réunit plusieurs packages : la plus récente reste ; les deux codes ensemble) |
| AC-11 | **Le droit suit la version de Prospera en service.** Il porte, pour chaque code, la plus haute version que TOUS les services du code savent servir (`balance`, `bilan`, `declarations`). Il n'avance pas au démarrage du catalogue seul, mais quand la version est en service **dans son espace** : l'essai après sa vérification de santé, le réel à `PROMUE`. L'essai reçoit donc la version nouvelle avant le réel, sans rien changer au réel | essai avec un bilan pas encore à jour : le droit ne bouge pas ; essai et réel en deux versions : deux droits |
| AC-12 | **Le retour en arrière ramène le droit**, par la même règle : la version de Prospera en service a changé, le droit se recalcule dans l'autre sens. Rejouer ne change rien | essai : promue, puis revenue sans restauration de la base ; un exercice neuf s'ouvre |
| AC-13 | Un exercice commencé sur une version que l'instance n'a plus (après un retour) n'est ni perdu, ni jugé sur une autre version : saisie, calcul et préparation d'une déclaration refusés en 409, avec un code à part, et l'écran le dit. Ce qui est figé se lit, si aucun plan n'est relu. Constater un accusé de dépôt déjà reçu reste permis : c'est un fait, aucun plan n'est lu | essais de `balance` et de `bilan`, écran à 1280 et 360 |
| AC-14 | Aucun pack ne cite une version de plan comptable que le **dépôt** n'accepte pas (voir « declarations », plus bas). C'est un contrôle **à la fabrication**, pas un refus à l'octroi : sinon 2.7 cesserait d'être octroyée dès aujourd'hui, et le bilan avec elle | essai croisé : chaque version octroyée par un pack est acceptée par le format de dépôt actif |

## Le plan comptable, resté sans règle (trouvé le 2026-12-25)

`syscohada-revise` est passé de 2.1 à 2.7, et chaque version corrige ou complète. Sur site, un module installé garderait pour toujours la version de son premier jour, sans que rien ne le dise. Dans 1382, `REFERENTIEL_ATTENDU` ne se dit pas pour ce cas, et c'est voulu : le module travaille, il n'attend rien.

**Réponses de C (2026-12-25), lues sur `dev` de balance et de bilan, pas rejouées :**

1. **Exercices ouverts et clos** : ils restent sur leur version. Chaque service la retient au premier jugement de l'exercice (STORY-727). Balance la sert quelle que soit la version du droit ; bilan la suit tant que le droit porte le même **code**. Retirer le code entier, lui, casserait.
2. **Toute seule ou par un geste** : toute seule dans le droit, puisqu'elle ne touche que les exercices neufs. Changer celle d'un exercice commencé est le geste d'une personne (aucune route vérifiée à ce jour).
3. **Ensemble** : oui. Chacun retient la version de son côté : un décalage donnerait un exercice jugé en 2.7 par l'un et en 2.6 par l'autre.

**Pourquoi remplacer, et non ajouter** : avec deux versions du même code, le bilan refuse tout exercice pas encore commencé (`REFERENTIEL_AMBIGU`, 409). Le catalogue les accepte pourtant, exprès (« migration en cours », STORY-533) : aucun service ne sait suivre cette intention. **Tranché (B, 2026-12-25)** : une seule version par code, refusée à l'octroi (422) comme pour le fiscal.

**Première livraison, à part (catalogue, après #168)** : AC-10 seul. `editions-fiscales.ts` devient la règle générale : la clé est le code, plus l'année pour un code `fiscal-*`. Pas de second fichier. Même refus `REFERENTIEL_EDITIONS_CONCURRENTES`, avec une phrase qui vaut pour les deux.

### L'ordre et le retour (AC-11 à AC-13)

- L'agent promeut par étapes, et le catalogue peut démarrer avant `balance` et `bilan`. Tant que le plan n'est pas `PROMUE`, le droit garde l'ancienne version : un échec avant ce point (`REVENIR_REEL`) n'a donc rien à ramener.
- Après `PROMUE`, la version d'avant peut encore être relancée sans restaurer la base. Le droit porterait alors 2.8 et les services ne connaîtraient que 2.7 : plus aucun exercice neuf ne s'ouvrirait. La règle d'AC-11 ramène le droit à 2.7.
- **Le cas dur** : un exercice commencé sur 2.8 entre-temps. On ne le rejuge jamais sur 2.7 tout seul. Aujourd'hui `bilan` répondrait 500 `REFERENTIEL_UNAVAILABLE` et `balance` `REFERENTIEL_NON_PACKAGE` : à remplacer par un 409 à part. Texte : voir « Arbitrages du 2026-12-25 », (b).
- Après une vraie **restauration** de la base, le droit et les exercices reviennent ensemble : rien à faire.

### Arbitrages du 2026-12-25

Arbitré par Fable le 2026-12-25, par délégation de l'utilisateur. Les textes de l'administrateur sont ceux de l'arbitrage de 1399, qui remplacent les premiers.

**(a) Avant toute annonce de l'agent, l'installation prend la plus haute version active.** « Active » exclut une version dépréciée ou retirée. Un exercice commencé garde la sienne.

**(b) Un retour en arrière qui ferme des exercices n'est pas refusé, mais l'administrateur est averti avant, puis après.** C'est un geste de secours : le refuser pourrait enfermer un client dans une version qui ne marche pas.

- **Données** : l'exercice reste, avec sa version. Rien n'est effacé, rien n'est recalculé sur une version plus ancienne. Ni saisie, ni calcul, ni dépôt. « Ni dépôt » vise la **préparation** d'une déclaration. Un accusé déjà reçu se constate quand même (à la main ou par l'événement du fiscal) : le dépôt a eu lieu, le refuser le ferait seulement perdre de vue. Préparer une rectificative reste impossible : il faudrait rouvrir la liasse.
- **Déjà produit** (liasse figée, fichiers, PDF) : lisible seulement si le service le rend sans relire le plan manquant (C le vérifie, service par service). Dans le doute, fermé.
- **Écran du cabinet (AC-13)** : « Cet exercice a été commencé avec un plan comptable que la version installée de Prospera ne connaît pas. Il est fermé pour le moment : vos données sont gardées, rien n'est recalculé. Il se rouvrira quand une version de Prospera qui connaît ce plan sera installée. » et, sur la même page, « Vos autres exercices ne sont pas touchés. »
- **Avant le retour, à l'administrateur** : « Cette version de Prospera ne sait pas lire le plan comptable 2027.1. Les exercices commencés avec lui, s'il y en a, seront fermés tant qu'une version de Prospera qui sait lire ce plan n'est pas installée : ni saisie, ni calcul, ni dépôt. Les données sont gardées. Prévenez les personnes qui s'en servent avant de continuer, surtout si un dépôt est proche. » Boutons : « Revenir à la version d'avant » / « Rester sur cette version ».
- **Après** : « Retour fait. Fermés tant qu'une version de Prospera qui sait lire ce plan n'est pas installée : les exercices commencés avec le plan comptable 2027.1, s'il y en a. » Les autres cas (on ne sait pas, rien ne se ferme) : STORY-1399.
- ⛔ L'agent nomme la version. Il ne voit pas les exercices : il n'en donne jamais le nombre.
- **Retour automatique** (mise à jour ratée) : pas de confirmation. L'avis va au journal de l'installation (`RETOUR_FAIT`, `automatique`, `alerte` : écrit ici) et à l'administrateur (envoyé par STORY-1399, AC-10).

**(c) Un retour ne ramène ni un code sorti de la licence, ni une version dépréciée.** Si l'ancien programme ne connaît que la version dépréciée, c'est le cas (b), et le même avertissement. Texte : « Cette version de Prospera ne connaît que des règles fiscales retirées depuis. Les déclarations de cette année, s'il y en a, seront fermées tant qu'une version de Prospera qui connaît les règles en vigueur n'est pas installée. »

**Où cela se passe.** L'agent compare ce que les deux manifestes signés disent servir. Avant : l'attente `RETOUR_PROPOSE` de `GET /promotion` nomme les versions. Après : le journal de l'installation, et `fermetures` de `GET /promotion`, par espace, jusqu'à la version qui les sert. Un code dont l'ancien manifeste ne dit rien est donné à part : on ne sait pas s'il se ferme.

**Limite connue, sans code (relecture de B, 2026-12-26).** Seules les versions fermées se reportent d'une version de Prospera à la suivante, pas les codes inconnus. Si l'espace passe par une version dont le manifeste ne dit rien d'un code, ce qui était fermé devient « inconnu », puis disparaît à la mise à jour d'après, même si elle ne le sert toujours pas. Il faut pour cela un manifeste d'avant `contrats-agent-v1.20` : aucun client n'en a.

**Pas encore couvert : STORY-1399.** (1) Accepter un retour : ni commande ni écran n'existent ; aujourd'hui un retour proposé reste sans suite. (2) Envoyer l'avis à l'administrateur : l'agent ne peut écrire à personne ; le catalogue de l'espace le peut. (3) Dire qu'une version est dépréciée : l'agent ne le sait pas, le catalogue si ; l'agent donne donc le texte (b), et le texte (c) demande le catalogue. Dû avant le premier client sur site ; le texte et le 409 d'AC-13, avant la 1.0.

**À l'utilisateur, le jour où un client sur site existe** : qui, chez Money Vibes, est prévenu d'un retour, et sous quel délai la mise à jour suivante est due.

### `declarations` (lu le 2026-12-25 sur `dev`, 64ee7ae) : un obstacle, déjà présent

- Le service ne lit pas la version du droit : il lit celle de la **liasse figée**, et la compare au couple exact `code@version` accepté par le format de dépôt.
- Le format actif, `TG × DSF` 1.4, n'accepte que `syscohada-revise` **2.1, 2.2 et 2.3** (notes : 2.3 et 2.2). Toute autre est refusée : `REFERENTIEL_NON_ACCEPTE`, pour le fichier à déposer et pour le contrôle de complétude.
- Or les packs octroient **2.7** aux nouveaux cabinets depuis le 18/12 (2.6 depuis le 17/12). **Un cabinet neuf ne pourrait donc pas produire son fichier de déclaration annuelle**, hébergé compris. Lu, pas rejoué.
- **Correction, à part et avant la recette de la 1.0 : STORY-1393** (réservée le 2026-12-25). Un format 1.5 qui accepte 2.4 à 2.7, après avoir mesuré ce que chaque version change aux postes et aux notes ; et l'essai croisé d'AC-14, pour que cela ne revienne pas.

## Ce que fait le service fiscal aujourd'hui (lu sur `dev`, 64ee7ae)

- **L'exercice : bon.** `PaquetExerciceService.lire` charge la version rattachée par `chargerReference`, « même si elle n'est plus la version octroyée courante ». AC-5 n'est qu'une preuve à écrire.
- **L'obligation : défaut.** `chargerVersionDeLObligation` (`paquets.service.ts`) cherche la version **dans le droit actif** et refuse `PAQUET_FISCAL_NON_PUBLIE` sinon ; `paquetDeLObligation` en fait un `null`. Dès qu'une édition corrigée remplace l'ancienne, les obligations déjà calculées perdent, sans message clair, leur base légale, leur contrôle de cohérence et leur montant à régler.
- **Correction proposée** : garder le contrôle du droit fiscal actif, mais lire la version de l'obligation par `chargerReference`, comme l'exercice : l'objet publié est immuable et son empreinte est vérifiée. L'obligation ne garde que le code, la version et l'empreinte (`obligation.schema.ts`), pas l'adresse de l'objet : la prendre dans le rattachement de l'exercice, versions passées comprises, ou la garder désormais sur l'obligation. À trancher au premier essai, avec C.
- ⚠ Ce défaut ne dépend pas du site : la plateforme hébergée y est exposée au premier remplacement d'une édition. Il peut donc être corrigé seul, avant cette story.

## Reste à trancher

1. **B** : la note de réservation dit « on ajoute, on ne retire jamais » ; AC-3 remplace l'édition dans le droit. Les deux tiennent si « jamais retirer » parle de la **lecture** (AC-5, AC-6), pas du droit. **Tranché (B, 2026-12-25)** : oui. Le droit remplace, la lecture ne perd jamais.
2. **B** : AC-9, un code retiré d'une licence. **Tranché (B, 2026-12-25)** : rien ne se ferme, même à l'échéance du module ; le code cesse seulement d'avancer.
3. **C** (service fiscal) : qui corrige AC-6. **Tranché (C, 2026-12-25)** : A, dans une PR à part du service fiscal, sans attendre cette story. **B demande** qu'elle soit fusionnée avant qu'une édition corrigée (2024.2, 2025.2, 2026.3 : STORY-1387) remplace l'ancienne dans le droit d'un cabinet.
4. **C** : le plan comptable. **Répondu (C) et tranché (B), 2026-12-25** : AC-10 à AC-14.
5. **C** : qui écrit le format de dépôt 1.5. Numéro : **STORY-1393**.
6. **B** : dans AC-11, qui dit au catalogue que la version est `PROMUE` : l'agent, par un fait signé de l'exécuteur, ou le catalogue qui le lit ? Proposition : la même voie que la licence de 1382. **Tranché (B, 2026-12-25)** : l'agent, par la même voie, mais dans un message à part, `instance.version.en-service@1` : l'espace, la version, et son **manifeste signé** (`manifeste-version@1`), que le catalogue revérifie comme il revérifie la licence. État absolu, topic compacté, redit au démarrage et chaque jour. Le catalogue n'appelle pas l'agent et ne suppose rien : sans ce message, le droit ne bouge pas. Ce que chaque service sait servir se lit dans ce manifeste, rempli à la fabrication depuis les listes des services, jamais à la main ; ce champ est à ajouter, facultatif.
