# STORY-1389 : sur site, les échéances suivent l'horloge scellée de l'agent

Status: proposed. Fiche écrite le 2026-12-25 par A en relais, acceptée par B le même jour. Aucun code.

**Complexité :** moyenne (trois dépôts, un chemin réseau, peu de code)

**Épic :** EPIC-148. **Dépôts :** `prospera-plateforme` (gabarit, juge, raccordement), `agent-instance`, `platform-catalog-service`.
**Dépend de :** 1344, 1382. **Avant :** la première instance chez un client.
**Ancrage :** AD-5, AD-6, AD-34, AD-36. Aucun amendement : AD-34 prévoit déjà ce chemin, le gabarit l'a oublié.

---

## Pourquoi

Sur site, le catalogue lit l'horloge de la machine (`HorlogeDeLaPlateforme`). Reculer la date du serveur prolonge donc une licence, l'avancer la fait tomber : c'est ce qu'AD-5 et AD-6 interdisent. Il ne peut pas lire l'agent : les réseaux `raccord-*` ne portent que l'agent et Kafka, et son raccordement ne donne aucune adresse. La version hébergée ne change pas.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | L'exécuteur ouvre une **seconde écoute**, sur un autre port que 3403, qui ne sert **que** `GET /heure`. Toute autre route ou méthode y rend 404, `/decision`, `/support`, `/confiance` et `/health` compris | essai de chaque route de l'exécuteur sur la seconde écoute |
| AC-2 | Le gabarit relie le catalogue de chaque espace, et lui seul, à cette écoute. **Le port 3403 ne répond pas sur ce réseau-là** : l'exécuteur l'ouvre aujourd'hui sans adresse, donc sur tous ses réseaux. L'essai et le réel ne se voient pas ; aucun port n'est publié sur la machine | vrai Docker, depuis le conteneur du catalogue (le juge ne peut pas voir le port 3403) |
| AC-3 | Le juge refuse tout autre service sur ce chemin, et un catalogue qui n'y est pas | un gabarit fautif par cas |
| AC-4 | L'adresse est posée par le raccordement du catalogue. Sur site sans adresse, **le service refuse de démarrer** ; sur la plateforme, une adresse posée est refusée aussi | essais de démarrage |
| AC-5 | Sur site, `HORLOGE_DE_REFERENCE` lit l'agent, délai court, et rend `horlogeId: SCELLEE` et le numéro de l'heure de référence. Entre deux lectures, l'heure avance au **temps mesuré** (`performance.now()`), et les 5 minutes d'AC-6 se comptent de même : avec `Date.now()`, reculer la date du poste rajeunirait la dernière lecture. Une réponse hors contrat, champ `anomalie` absent compris, vaut une panne | essais, réponses fausses comprises ; mutation vers `Date.now()` |
| AC-6 | Agent injoignable, heure lue depuis plus de 5 minutes, ou anomalie : `HORLOGE_INDISPONIBLE`. Aucune échéance ne tombe ni ne se reporte, l'état publié se calcule sur la **dernière heure scellée lue**, gardée en base (instant et numéro) et rendue comme `dernierInstantConnu`, même après un redémarrage. Jamais aucune heure lue : 503 `HORLOGE_INDISPONIBLE`, jamais « expiré » par défaut. **Jamais de repli sur l'horloge de la machine** | essais, et une mutation qui remet `new Date()` |
| AC-7 | Une correction signée de l'heure annule puis recalcule les tâches en attente, sans nouvelle action de personne, en avant comme en arrière. Une heure rejouée ne crée rien | essai avec correction dans les deux sens |
| AC-8 | Au redémarrage du catalogue, les échéances manquées sont rejouées à l'heure scellée, une seule fois | essai |
| AC-9 | Plus aucune décision d'échéance sur l'horloge de la machine (voir Repères) : une garde refuse un appel sans heure | garde, et mutation |
| AC-10 | Heure du serveur reculée, puis avancée de plusieurs mois, agent et catalogue allumés : aucun état ne change. Agent coupé puis revenu : rien ne tombe entre les deux. Les deux espaces lisent la même heure | passe Docker |

## Repères

- Le port existe dans `src/echeances/horloge-de-reference.ts` : son type prévoit déjà `SCELLEE`, `numero` et `HORLOGE_INDISPONIBLE`. Il manque la seconde mise en œuvre et le choix dans `echeances.module.ts`, qui crée toujours `HorlogeDeLaPlateforme`.
- **Deux lectures contournent le port** : `statutEffectif(droit, maintenant = new Date())` (`src/modules/entitlements/terme.ts`) est appelée sans heure par `projects.service.ts` (le module est-il ouvert ?) et par `entitlement-response.dto.ts`. Retirer la valeur par défaut : l'oubli devient une erreur de type.
- Restent sur l'horloge de la machine, à raison : baux, relais d'événements, dates d'écriture, étapes d'un plan. Ce sont des minuteurs techniques, pas des échéances.
- Le catalogue apprend une correction par `numeroHeureReference` : la relire à intervalle court (5 minutes au plus), et comparer au numéro gardé.
- L'avance de recette (`RECETTE_HORLOGE_AVANCE_JOURS`) ne s'applique pas sur site.
- Ne pas confondre avec la base restaurée (STORY-1382), qui n'a pas besoin de l'époque.

## Tranché par B (2026-12-25)

1. **`anomalie`** : champ toujours rendu par `GET /heure`, `null` ou `JOURNAL_RETOUCHE`. C'est un ajout au contrat de l'agent (`contrats-agent-v1.19`). Un magasin illisible ne peut pas répondre : c'est une panne, pas un code. `RECUL_LOCAL` n'en est pas une, l'heure vient alors du miroir ; une horloge en arrière après un long arrêt non plus (AD-5). La chaîne du journal n'est pas relue à chaque appel : résultat gardé une minute au plus.
2. **Redémarrage du catalogue pendant une panne de l'agent** : la dernière heure scellée lue (AC-6), et non l'état gardé dans `etats_emis`, qui n'est que la mémoire de l'émetteur, sans interrupteurs ni droits. Le type et `lecture-etat-publie.service.ts` savent déjà calculer avec `dernierInstantConnu`. Même règle pour `projects.service.ts` et `entitlement-response.dto.ts`.
