# STORY-1391 : sur site, un module installé reçoit ses nouveaux référentiels

Status: proposed. Fiche écrite le 2026-12-25 par A en relais, à relire par B. Aucun code.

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
| AC-2 | Une version signée de Prospera qui apporte une **année nouvelle** l'ajoute au droit des modules qui portent ce code. Les années déjà ouvertes restent | essai |
| AC-3 | Une **édition corrigée** remplace, dans le droit, celle de la même année : jamais deux éditions d'une même année, qui donneraient `PAQUET_FISCAL_AMBIGU` | essai : 2027.1, puis 2027.2 |
| AC-4 | Les codes fiscaux se reconnaissent par la liste nommée, comme dans 1382, et la règle est écrite **une fois** pour l'installation et pour la mise à jour | essai, et mutation |
| AC-5 | Un exercice déjà rattaché garde sa version, et la lit encore quand elle n'est plus dans le droit. Le passage à la nouvelle reste un recalcul, motivé, fait par une personne | essai du fiscal, avec les deux éditions |
| AC-6 | **Une obligation déjà calculée se lit encore sur la version qui l'a produite**, même remplacée (voir plus bas) | essai du fiscal, rouge aujourd'hui |
| AC-7 | Module suspendu, retiré, ou désinstallé par une personne : son droit ne se rouvre pas parce qu'un référentiel arrive | un essai par cas |
| AC-8 | Le droit, l'état publié et l'accusé s'écrivent dans une seule transaction ; une licence ou une version rejouée ne change rien et n'émet rien | essai, vrai MongoDB |
| AC-9 | Un code qui **disparaît** d'une licence ne ferme rien d'un exercice en cours : le référentiel reste lisible, et l'accusé le dit | essai |

## Ce que fait le service fiscal aujourd'hui (lu sur `dev`, 64ee7ae)

- **L'exercice : bon.** `PaquetExerciceService.lire` charge la version rattachée par `chargerReference`, « même si elle n'est plus la version octroyée courante ». AC-5 n'est qu'une preuve à écrire.
- **L'obligation : défaut.** `chargerVersionDeLObligation` (`paquets.service.ts`) cherche la version **dans le droit actif** et refuse `PAQUET_FISCAL_NON_PUBLIE` sinon ; `paquetDeLObligation` en fait un `null`. Dès qu'une édition corrigée remplace l'ancienne, les obligations déjà calculées perdent, sans message clair, leur base légale, leur contrôle de cohérence et leur montant à régler.
- **Correction proposée** : garder le contrôle du droit fiscal actif, mais lire la version de l'obligation par `chargerReference`, comme l'exercice : l'objet publié est immuable et son empreinte est vérifiée. L'adresse de l'objet se lit là où l'obligation ou l'exercice l'a gardée ; à vérifier au premier essai.
- ⚠ Ce défaut ne dépend pas du site : la plateforme hébergée y est exposée au premier remplacement d'une édition. Il peut donc être corrigé seul, avant cette story.

## Reste à trancher

1. **B** : la note de réservation dit « on ajoute, on ne retire jamais » ; AC-3 remplace l'édition dans le droit. Les deux tiennent si « jamais retirer » parle de la **lecture** (AC-5, AC-6), pas du droit. À confirmer.
2. **B** : AC-9, un code retiré d'une licence. Proposition de A : rien ne se ferme avant la prochaine échéance du module.
3. **C** (service fiscal) : qui corrige AC-6, et dans quelle PR.
