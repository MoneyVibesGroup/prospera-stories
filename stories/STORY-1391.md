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

| AC-10 | Une version plus récente d'un **plan comptable** (`syscohada-revise` 2.6 → 2.7) arrive sur un module installé, ou l'accusé dit qu'elle attend. La règle exacte dépend des trois questions à C, plus bas | à écrire après les réponses |

## Le plan comptable, resté sans règle (trouvé le 2026-12-25)

`syscohada-revise` est passé de 2.1 à 2.7, et chaque version corrige ou complète. Sur site, un module installé garderait pour toujours la version de son premier jour, sans que rien ne le dise. Dans 1382, `REFERENTIEL_ATTENDU` ne se dit pas pour ce cas, et c'est voulu : le module travaille, il n'attend rien.

**Trois questions à C :**

1. Quand la plateforme hébergée passe un cabinet de 2.6 à 2.7, que deviennent les exercices ouverts et clos sur 2.6 ? Le droit garde-t-il les deux versions, ou la nouvelle remplace-t-elle l'ancienne ?
2. Une version plus récente peut-elle s'ajouter toute seule au droit, l'exercice ouvert restant sur la sienne, ou faut-il un geste du cabinet ?
3. `balance`, `bilan` et `declarations` portent le même code : doivent-ils avancer ensemble ? Sans doute, mais c'est à prouver.

**Préférence de B, si C ne voit pas d'obstacle** : la version neuve s'ajoute, l'ancienne reste, et un exercice ne change de version que par une personne. Un motif d'accusé à part peut venir avec cette story.

## Ce que fait le service fiscal aujourd'hui (lu sur `dev`, 64ee7ae)

- **L'exercice : bon.** `PaquetExerciceService.lire` charge la version rattachée par `chargerReference`, « même si elle n'est plus la version octroyée courante ». AC-5 n'est qu'une preuve à écrire.
- **L'obligation : défaut.** `chargerVersionDeLObligation` (`paquets.service.ts`) cherche la version **dans le droit actif** et refuse `PAQUET_FISCAL_NON_PUBLIE` sinon ; `paquetDeLObligation` en fait un `null`. Dès qu'une édition corrigée remplace l'ancienne, les obligations déjà calculées perdent, sans message clair, leur base légale, leur contrôle de cohérence et leur montant à régler.
- **Correction proposée** : garder le contrôle du droit fiscal actif, mais lire la version de l'obligation par `chargerReference`, comme l'exercice : l'objet publié est immuable et son empreinte est vérifiée. L'obligation ne garde que le code, la version et l'empreinte (`obligation.schema.ts`), pas l'adresse de l'objet : la prendre dans le rattachement de l'exercice, versions passées comprises, ou la garder désormais sur l'obligation. À trancher au premier essai, avec C.
- ⚠ Ce défaut ne dépend pas du site : la plateforme hébergée y est exposée au premier remplacement d'une édition. Il peut donc être corrigé seul, avant cette story.

## Reste à trancher

1. **B** : la note de réservation dit « on ajoute, on ne retire jamais » ; AC-3 remplace l'édition dans le droit. Les deux tiennent si « jamais retirer » parle de la **lecture** (AC-5, AC-6), pas du droit. **Tranché (B, 2026-12-25)** : oui. Le droit remplace, la lecture ne perd jamais.
2. **B** : AC-9, un code retiré d'une licence. **Tranché (B, 2026-12-25)** : rien ne se ferme, même à l'échéance du module ; le code cesse seulement d'avancer.
3. **C** (service fiscal) : qui corrige AC-6. **Tranché (C, 2026-12-25)** : A, dans une PR à part du service fiscal, sans attendre cette story. **B demande** qu'elle soit fusionnée avant qu'une édition corrigée (2024.2, 2025.2, 2026.3 : STORY-1387) remplace l'ancienne dans le droit d'un cabinet.
4. **C** : le plan comptable (AC-10), les trois questions ci-dessus.
