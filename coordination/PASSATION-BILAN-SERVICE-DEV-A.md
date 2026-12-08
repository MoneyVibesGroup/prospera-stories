# Passation de `bilan-service` à Dev A (réécrite par C le 2026-12-07, fin du lot 8)

> Décision D-L8-5 du plan `PLAN-LOT-8-2026-11-27.md` (§ décisions) : le financement est resté à C jusqu'à la fin du
> lot 8 ; C réécrit ici la passation de D-L3-6. Elle remplace, pour `prospera-bilan-service`, la section « → Dev A » de
> `journal-groupe-D.md` (mise à jour de D du 25/11, `bilan-service` `dev` `7f96163` à l'époque), qui garde l'historique
> des lots 6 et 6 amendé (1074 → 1079, 1118). Le détail de chaque story du lot 8 (PR, SHA, preuves, décisions D-…) est
> dans `journal-groupe-C-archives.md` (§ « État — lot 8 », « ⚠ Contrats — lot 8 », « ⚠ Communs — lot 8 »), à lire par
> recherche (`grep -n "STORY-1105"`), jamais en entier.

## 1. Le dépôt, en bref

- Dépôt GitHub `MoneyVibesGroup/prospera-bilan-service` ; checkout du poste : `MoneyVibes_Apps\bilan-service` (le dossier
  s'appelle `bilan-service`). Port **3004**, base `bilan_service`, NestJS + MongoDB + Kafka, `dev` = branche d'intégration,
  « Rebase and merge » seul (`gh pr merge --rebase`). Tête de `dev` au 07/12 : `1e3c7f4` (CORRECTIFS-6, le cliché
  `openapi.json` versionné et gardé par un test : une route ou un DTO qui change l'OpenAPI change ce cliché).
- Démarrage : jamais isolé ; par le `docker-compose.yml` racine de `prospera-plateforme` (pile `grp-<lettre>` des groupes,
  recette `prospera-recette`). Variables : `.env.example` ; `DOCUMENT_SERVICE_URL` et un jeton de 32 caractères au moins
  branchent le rangement chez `document-service` (sans eux, l'entrepôt provisoire `fichiers_financement`).
- Modules (`src/modules/`) : `bilan` (états, analyse, projection, jeu d'états, export, consolidation, référentiels),
  `financement` (le dossier de financement bancaire), `instance-c13` (routes d'instance), `migration`, `read-models`,
  `auth`.

## 2. Qui tient quoi (D-L8-1, partage par dossier)

- **C (jusqu'au lot 8, puis Dev A)** : `src/modules/financement` en entier ; le moteur du prévisionnel
  `src/modules/bilan/projection/` ; les paquets de la zone franche (`zone-franche-togo@1.1`, dans
  `src/modules/bilan/referentiel/assets/`, sources dans `balance-service/scripts/referentiels/sources/`, D-L8C-1).
- **B** : la copie du plan de comptes (1142, `e9d89db` : `syscohada-revise@2.4` et `smt-togo@1.1`, plan complet de
  1 410 comptes) ; le jeu d'états `src/modules/bilan/jeu-etats/` pour la part « résultat fiscal et liquidation de l'IS »
  (1163 : `7e0ad35`, `cb4f08a`, bilan #212 ; l'adaptateur de balance reçoit `ClsService` en facultatif).
- **Fichiers communs** (toute PR qui les touche le dit, est rebasée sur `origin/dev` juste avant la fusion et annonce le
  fichier dans « ⚠ Communs » avant de fusionner ; message à B) : le socle, `app.module.ts`, le manifeste, l'OpenAPI et son
  cliché, `package.json`, les migrations, `read-models/`, les copies de référentiels, le générateur et le registre des
  paquets, `modules/bilan/export`, `src/openapi-schemas-uniques.invariant.spec.ts`.

## 3. Ce que C a livré dans bilan au lot 8 (PR, SHA sur `dev`, manifeste `financement`)

| Story | PR | SHA | Manifeste | Points clés |
|---|---|---|---|---|
| 1168 | #197 | `cdb0f08`, `a64223b` | zone-franche-togo@1.1 | liasse `valide: true` en zone franche (présentation de `syscohada-revise@2.4`, paquet fiscal de `@1.0` inchangé) ; garde de nomenclature par l'entrée standard |
| 1104 | #198 | `7835d04` | 0.3.0 | projet financé (pro forma, apport, montant demandé calculé ou saisi, `PROJET_INCOMPLET`), contrat des documents (multipart, 20 Mio, historique, aperçu) |
| 1105 | #199 | `5969124` | 0.4.0 | 1 à 3 banques, profil `ETABLIE`/`JEUNE`, relation banque saisie jamais écrasée, migration au démarrage |
| 1106 | #200 | `90491ad` | 0.5.0 | garanties (20 au plus), décote, couvertures déclarée et retenue, adaptateur HTTP réel des mois mouvementés des comptes 52 (jeton relayé, jamais bloquant) |
| 1110 | #201 | `88bad83` | 0.6.0 | trésorerie mensuelle de la première année, `422 ECART_AVEC_LE_PLAN_ANNUEL`, export Excel `GENERE` |
| 1111 | #202 | `afcc941` | 0.7.0 | aides à la décision (hypothèses suggérées, crédibilité, montant soutenable, différé simulé, scénario prudent) ; invariant des schémas OpenAPI uniques |
| 1104 bis | #203, #210 | `4ae9150`, `f342070` | inchangé | octets rangés par `document-service` (port `EntrepotDeFichiers`, reprise au démarrage) ; test de reprise stabilisé (tri d'identifiants) |
| 1109 | #204 | `487d70c` | 0.8.0 | six modèles de documents générés (sans IA), Word et PDF (`pdfkit`), aperçu, version modifiée redéposée |
| 1085 | #205 | `174d6bb` | 0.9.0 | exigences bancaires (référentiel `exigences-bancaires-uemoa` v1.0, à relire par une banque), six statuts, `EXIGENCES_BANCAIRES_INCOMPLETES` |
| 1086 | #206 | `599f723` | 0.10.0 | dossier pour la banque, un par banque, figé ; `PRET` → `REMIS` exige une version figée à jour |
| 1107 | #207 | `fdda198` | 0.11.0 | suivi banque par banque, comparaison au franc, choix du client ; montants des états convertis en francs à la frontière (`unites-des-etats.ts`) |
| 1108 | #208 | `d3ffbde` | 0.12.0 | conditions préalables, décaissement (`CONDITIONS_OUVERTES`) |
| 1086 AC-3 | #209 | `6e58956` | inchangé | analyse financière ajoutée à l'export des états, en ajout seul ; `montant.ts` seul diviseur |

Le lot 8 de C en bilan est complet. Convention commune du financement : le dossier est
versionné par une empreinte des données ; toute écriture est conditionnelle sur sa révision ; rien n'est inventé (une
valeur manquante est `A_COMPLETER`).

## 4. Pièges (à lire avant de toucher)

- Unités : les états sont en unités mineures (centimes, `EXPOSANT_RENDU`) ; **une seule conversion**
  (`unites-des-etats.ts`, appelée par les quatre ports) ; ne jamais diviser ailleurs (`aucune-conversion.spec.ts`).
- Fins de ligne : les artefacts `assets/*.json` et `scripts/referentiels/sources/` ne subissent aucune conversion
  (`-text`, CORRECTIFS-2) ; sous Windows, les réextraire avec `git -c core.autocrlf=false checkout` avant `build.mjs` ou
  de comparer une empreinte.
- Une variable d'environnement est bornée à 128 Kio sous Linux (`E2BIG`) : passer les gros JSON aux processus fils par
  l'entrée standard.
- `lean()` rend un champ `Buffer` en `Binary` BSON : lire `binary.buffer`.
- Toute nouvelle forme dans `financement` doit nommer son schéma OpenAPI de façon unique (l'invariant échoue sinon ;
  `ComparatifOffresDto`, pas `ComparatifDto`).
- Document-service refuse « : » dans une étiquette (`CODE-<banqueId>`, bilan garde la cible `CODE:<banqueId>`).
- Un paquet de référentiel recopié change aussi ce que comptent des gardes de balance (B).
- La suite unitaire complète dépasse 25 min sous charge : `--shard=1/2` puis `--shard=2/2` ; l'e2e à part (≈ 2 min).
- Sous Node 24, un test de trésorerie mensuelle peut dépasser le délai jest de 5 s sous charge (classé, sans changement).
- Les autres pièges sont dans `journal-groupe-C.md` (« Pièges rencontrés »).

## 5. Comment lancer et tester

```bash
npm ci
npm run lint                         # 0 warning
npx jest <chemin du spec>            # d'abord ciblé
npx jest --shard=1/2 ; npx jest --shard=2/2   # la suite unitaire, en deux
npm run test:e2e                     # e2e
npm run build
```

Preuves attendues par story : unitaires sous Node 24, e2e, conformité MongoDB réel pour toute écriture concurrente,
mutations (les survivantes tuées par des tests), recette `grp-c` sur pile saine. Le poste partage le verrou Docker
(`MoneyVibes_Apps\.verrou-docker`) entre B, C et D ; avec Dev A, appliquer la même règle (une pile lourde à la fois).

## 6. Ouverts à la fin du lot 8 (détail dans « Demandes aux autres groupes » de `journal-groupe-C.md`)

- **→ B : recopie au catalogue des manifestes `financement` 0.9.0 → 0.12.0** (groupée, non bloquante) : **faite** par B
  — 0.9.0 au catalogue #113, 0.10.0 au #116, 0.12.0 au #120 (qui englobe 0.11.0).
- **Geste de l'utilisateur** : dépôt de `zone-franche-togo@1.1` au catalogue (B, ordre « d » de son lot 8) ; **→ D** : le
  miroir des paquets dans `dossier-service`.
- **Exigences bancaires v1.0** : référentiel publié par bilan (D-L8-3), à faire relire par une banque.
- **Questions au PO** du financement : voir « Questions à l'utilisateur ou au PO » du journal de C (défauts appliqués).
- Restes de D (bilan, lots 6 amendé) encore valables : rapprochement de la liasse et de sa balance par l'empreinte,
  droits `consolidation:*` (B), routes d'instance de `consolidation` et de `financement` sur le patron de 1075, alerte
  « ½ capital » sur dossier client (B), consommateur de `fiscal.declaration.deposee` hors de la règle de l'essai : voir
  `journal-groupe-D.md` (« Ce qui reste »).
