# STORY-1282 : Les automatisations par règles planifiées, la file d'arbitrage bornée, le journal

Status: in-progress (2026-12-17) — **poste 2** (règle §1.11) ; lot 10 de D, n° 13, prise en avance
(`coordination/PLAN-LOT-9-2026-12-08.md` §6.2 ligne 13). Sera marquée `code` (PR non fusionnée, **empilée sur la PR #16
de STORY-1281**) et intégrée par le poste 1.

**Épic :** EPIC-254 · FR-127 (un seul moteur d'automatisation, le mode le plus strict par défaut ; grammaire fermée ;
file d'arbitrage bornée ; journal des déclenchements), FR-134 → FR-137 par la dépendance à 1281 · spine de l'IA commune
AD-29, AD-30, AD-37 (travaux planifiés à clé fixe), AD-45.
**Dépôt :** `prospera-ia-service`, dossier `src/modules/automatisations/regles/` (module `automatisations`, tenu par D).
**Points :** 8 · **Rempart :** R7 (rien d'engageant en automatique) · **Dépend de :** STORY-1281 (PR #16, `MNV-1281`),
1246, 1247. **Attendue par :** FE-192 (D, maquette validée le 16/12, lot 10 : onglets « À arbitrer » et « Automatisations »).
**Sources :** fiche 1281 (« Ce que 1282 doit savoir », D-1281-7, D-1281-11), `epics-ia-commune-2026-11-13.md`
(EPIC-254), `frontend-stories/FE-192.md` (points 5 et 6, D-192-3, D-192-5, D-192-6), fiches 1246 et 1247, plan du lot 9
§6.2, journal de D (« Pièges » : BullMQ ; §1.9 : identifiant de tâche sans `:`).

---

## Pourquoi

Le cabinet pose une règle : « chaque lundi à 8 h, sur ces dossiers, préparer les rapprochements ». À l'heure dite le
service **demande** l'action ; si elle est couverte par un mandat actif (1281) elle se fait seule, sinon elle attend
une décision. Ce que l'agent ne peut pas faire seul (règle « à valider », action engageante, hors mandat, plafond
atteint) va dans une **file d'arbitrage bornée** où un humain décide, « par Prénom Nom ». Tout est journalisé. Rien
d'engageant ne s'exécute seul.

## Ce qui existait déjà (relu avant la fiche)

- 1281 (`MNV-1281`, `a8426e3`) : `AgentsService` exporté (`demanderExecution` idempotente, `mandatActifPour`,
  `executions`, `annuler`, `enregistrerResultat`), `Execution.enFile`, motifs fermés D-1281-7, ports `ExecuteurDAction`,
  `PorteeDesDossiers` (vide), `HORLOGE_AGENTS`, droits `automatisations:*` (`DROITS`), `Auteur { userId, nom }`.
- 1246/1247 : `Mode` (`SUGGESTION`, `VALIDATION`, `AUTO`, `AUTO_SOUS_MANDAT`), `TYPE_NON_AUTONOMISABLE`.
- `src/modules/ia/travaux/travaux.ts` : le patron des travaux planifiés (BullMQ 5 déjà au `package.json`, `redis.url`,
  `upsertJobScheduler` à clé fixe, démarrage non attendu). **Aucune dépendance neuve.**
- Manifeste `automatisations` : droits `automatisations:regle:ecrire`, `:regle:activer`, `:arbitrage:decider`,
  `:execution:annuler` (déjà au manifeste) ; **cette story n'en demande aucun de plus** (elle réutilise
  `:mandat:consulter`, `:portee:portefeuille` demandés par 1281).
- Table des codes v5 : ni `GRAMMAIRE_FERMEE` ni `MODE_NON_PERMIS_CABINET` (→ B, v6, déjà demandés par 1281).

## Contrat annoncé avant le code (« ⚠ Contrats » du journal de D, 17/12)

Routes sous `/api/v1/instance/automatisations/{organisationId}/` (jeton RS256, organisation du jeton, `@ModuleDeLaRoute`,
OpenAPI typée, `Refus` nommés ; écritures : `auteurNom` « Prénom Nom » dans le corps, D-1281-12) :

| Route | Droit | Rend |
|---|---|---|
| `GET regles` | `automatisations:mandat:consulter` | les règles : `quand`, `si`, `perimetre`, `alors`, `mode`, `modeEffectif` (`A_VALIDER` si le mandat n'est plus actif), `active`, `quotaMensuel`, `prochaineEcheance`, `dernierPassage { le, resume }`, créée / modifiée par |
| `POST regles` | `automatisations:regle:ecrire` | `201` la règle (mode `SUGGESTION` par défaut, ou `VALIDATION`) ; `AUTO_SOUS_MANDAT` refusé à la création |
| `PATCH regles/{id}` | `automatisations:regle:ecrire` | modifie nom, quand, si, périmètre, alors, quota ; une règle `AUTO_SOUS_MANDAT` dont le type ou le périmètre change retombe en `VALIDATION` |
| `POST regles/{id}/mode` | `automatisations:regle:activer` | on baisse toujours ; on monte à `AUTO_SOUS_MANDAT` seulement si le type est délégable (`422 TYPE_NON_AUTONOMISABLE`) et si un mandat actif couvre chaque dossier (`200 { change: false, motif: 'AUCUN_MANDAT_ACTIF' }`) |
| `POST regles/{id}/activer`, `POST regles/{id}/suspendre` | `automatisations:regle:activer` | la règle |
| `GET arbitrage` | `…:mandat:consulter` | `{ elements, bornes { groupe: 25, maximum: 100, expirationJours: 30 }, signal }` ; filtré par portée |
| `POST arbitrage/decider` | `automatisations:arbitrage:decider` | `{ decision: 'ACCEPTER' \| 'ECARTER', elementIds, motifLibre?, auteurNom }` → `{ decides, ignores[{ id, raison }] }` |
| `GET declenchements` | `…:mandat:consulter` | le journal des déclenchements (règle, échéance, issue, résultats par dossier), filtré par portée, `?regleId=` |
| `GET journal` | `…:mandat:consulter` | les actes humains et du service : règle créée / modifiée / activée / changée de mode, élément décidé ou expiré, règle retombée, par qui, quand |

**Faits : aucun** (§1.9, D-1281-8) : notification d'une règle qui retombe et faits `ia.execution.*` restent **→ B** /
poste 1. **Données** : collections `automatisations_regles`, `automatisations_declenchements` (unique
`(organisationId, regleId, echeance)`), `automatisations_arbitrage` (unique `(organisationId, cleOrigine)`),
`automatisations_journal` (ajout seul) ; mémoire quand le service est monté sans infrastructure.
**Planification** : file BullMQ `automatisations-regles`, un job scheduler à clé fixe `balayage` toutes les 60 s
(patron de `TravauxIa`) ; démarrage non attendu, Redis absent ne retarde pas l'HTTP.

## Ce qui doit être vrai à la fin

1. **Grammaire fermée** : une règle est `quand` (`QUOTIDIEN { heure }`, `HEBDOMADAIRE { jour 1-7, heure }`,
   `MENSUEL { jour 1-28, heure }`, heure `HH:MM` de Lomé = UTC), `si` (au plus 3 conditions parmi `JOUR_OUVRE` et
   `MOIS { mois[] }`), `perimetre` (`{ tous }` ou dossiers nommés), `alors` (`typeAction` du catalogue de 1281 et
   `montant` entier en francs CFA, plafond de réservation de chaque demande). Toute clé ou valeur hors grammaire est
   refusée à l'enregistrement (`DEMANDE_INVALIDE`, détail `GRAMMAIRE_FERMEE`) ; aucun texte libre n'est évalué.
2. **Le mode le plus strict par défaut** : règle neuve en `SUGGESTION` (ou `VALIDATION`) ; `AUTO` n'existe pas pour
   une règle du cabinet ; `AUTO_SOUS_MANDAT` n'est permis que pour un type délégable couvert par un mandat actif.
3. **Échéance calculée juste** : `prochaineEcheance(quand, après)` est la première échéance strictement postérieure ;
   un balayage ne déclenche que les échéances échues, une seule fois chacune.
4. **Règle à mandat non actif ne déclenche rien seule** : `AUTO_SOUS_MANDAT` sans mandat actif (coupé, expiré, révoqué,
   suspendu, hors périmètre) retombe « à valider » : un élément d'arbitrage `MANDAT_NON_ACTIF`, aucune demande
   d'exécution ; `modeEffectif = A_VALIDER` à la lecture.
5. **Sous mandat** : la règle appelle `AgentsService.demanderExecution` (clé `regle-{id}-{échéance}-{dossier}`,
   demandeur `{ type: 'REGLE', ref }`) ; jamais d'écriture directe ; les `REFUSEE` / `EN_FILE` entrent dans la file.
6. **`VALIDATION` et `SUGGESTION`** : un élément par dossier ; accepter un élément `VALIDATION` transmet la décision à
   l'exécutant par un port (`ExecutantDeDecision`, adaptateur livré : en attente) ; accepter une suggestion la prend en
   note sans rien transmettre.
7. **File bornée** : au plus 25 éléments par décision sans motif ; de 26 à 100 un `motifLibre` est exigé ; plus de 100
   est refusé ; un élément issu d'une proposition ne se décide jamais en groupe (D-192-3) ; un élément non décidé
   **expire au bout de 30 jours** ; décider ce qui est déjà décidé ou expiré l'ignore (`ignores`).
8. **Signal des 90 %** : si celui qui lit a accepté plus de 90 % de ses décisions des 30 derniers jours (au moins 20),
   la lecture le dit ; rien n'est bloqué (FR-127).
9. **Décision humaine journalisée** : accepter / écarter garde qui (`userId` et « Prénom Nom »), quand, motif ; ajout
   seul. Idem pour chaque acte sur une règle.
10. **Engageant jamais seul** : un type non délégable ne peut être en `AUTO_SOUS_MANDAT` ; une demande qu'il ferait quand
    même est mise en proposition par 1281 ; le quota de sollicitation (obligatoire pour un type qui touche une
    personne) borne le nombre d'éléments par mois et par règle ; au-delà, `QUOTA_ATTEINT`.
11. **Rejeu idempotent** : un même passage (règle, échéance) rejoué ne crée ni deuxième déclenchement, ni deuxième
    demande, ni deuxième élément (clés uniques) ; un passage interrompu (`EN_COURS`) est repris sans doublon.
12. **Passage manqué** : une échéance échue de plus de 24 h (service arrêté) est journalisée `MANQUE`, jamais rattrapée.
13. **Portée** (D-192-1, D-192-6) : un collaborateur lit et décide les éléments et déclenchements de ses dossiers ; sans
    portée connue il ne lit rien (fermé).
14. **Aucun code ni nom de champ à l'écran** : motifs fermés ; `Refus` HTTP de la table des codes.

## Décisions retenues par défaut (contestables)

- **D-1282-1 — Un module dans le dossier de 1281** : `regles/` à côté de `agents/`, mêmes conventions ; **aucun fichier
  de 1281 modifié**, sauf `automatisations.module.ts` (enregistrement) ; 1282 n'appelle que l'API publique d'`AgentsService`.
- **D-1282-2 — Planification** : un seul balayage à clé fixe toutes les 60 s (BullMQ, AD-37) qui parcourt les règles
  actives et leur `prochaineEcheance` stockée ; la logique est dans `PlanificateurDeRegles.balayer(maintenant)`
  (testable sans Redis), le travailleur BullMQ ne fait que l'appeler. Pas de `setInterval` ; pas de `cron`.
- **D-1282-3 — Un déclenchement se réserve par sa clé** `(règle, échéance)` avant d'agir, puis agit par des clés
  idempotentes ; le rejeu d'un passage ne fait rien de plus.
- **D-1282-4 — Le montant d'une règle** est le plafond de réservation de chaque demande ; le montant réel vient de
  l'exécutant avec son résultat (poste 1).
- **D-1282-5 — Une file, trois origines** : `EXECUTION` (les exécutions `enFile` de 1281, importées par clé
  `execution-{id}`, sans dupliquer le journal des exécutions), `REGLE`, `PROPOSITION` (réservée à l'assistant : la
  méthode existe, aucune route).
- **D-1282-6 — Accepter = décider, pas exécuter** : la décision est transmise au port `ExecutantDeDecision` sous la
  responsabilité de celui qui accepte ; faute d'exécutant l'élément reste `ACCEPTE`, `transmise: false`, et le dit.
- **D-1282-7 — Décision groupée** : tout ou rien pour les bornes et les propositions (rien n'est décidé si la demande
  viole une borne) ; les éléments déjà décidés ou expirés sont ignorés et listés.
- **D-1282-8 — Qui change un mode** : `automatisations:regle:activer` (l'associé, D-192-4) ; écrire une règle
  (`regle:ecrire`) ne peut ni élever un mode ni activer.
- **D-1282-9 — L'acteur du service** : `{ userId: 'systeme', nom: "l'équipe Prospera" }` pour les expirations et les
  retombées (revue plateforme, règle « par Prénom Nom partout »).
- **D-1282-10 — Pas de nouveau droit** : lecture par `mandat:consulter`, écriture par `regle:ecrire`, mode et
  activation par `regle:activer`, décision par `arbitrage:decider`.

## Questions au PO (avec leur défaut)

- **Q-1282-1** : un élément non décidé expire-t-il à 30 jours (FE-192) ? Défaut : oui.
- **Q-1282-2** : une échéance manquée par une panne est-elle rattrapée ? Défaut : non au-delà de 24 h (journalisée).
- **Q-1282-3** : seuil du signal : plus de 90 % sur au moins 20 décisions en 30 jours. Défaut : oui.
- **Q-1282-4** : accepter un élément par un associé suffit-il à lancer l'action engageante par l'exécutant ? Défaut :
  oui, sous les droits de celui qui accepte (D-192-3) ; l'exécutant refait ses propres contrôles.

## Demandes

- **→ B (contrats)** : `GRAMMAIRE_FERMEE` et `MODE_NON_PERMIS_CABINET` au `codes-ia.json` v6 (déjà demandés par 1281) ;
  fait de notification « règle retombée à valider » ; fait `ia.arbitrage.decide@1` si l'exécutant veut consommer les
  décisions par un fait plutôt que par le port.
- **→ poste 1** : adaptateur de `ExecutantDeDecision` et de `PorteeDesDossiers` ; le balayage sur un vrai Redis ; les
  suites de pile.
- **→ A** : client généré de FE-192 à régénérer depuis `openapi.json`.

## Hors périmètre

L'écran (FE-192) ; l'exécutant `assistant` ; la notification ; les règles propres à chaque logiciel (distributeur :
EPIC-242) ; les quotas de sollicitation par personne contactée (un seul quota mensuel par règle).

## Fusion

La PR de code est **non fusionnée** (poste 2) et **empilée sur la PR #16** (base `MNV-1281`) : à rebaser sur `dev`
après la fusion de #16, puis intégrée par le poste 1.
