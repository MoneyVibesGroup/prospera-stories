# STORY-1181 : le temps passé, par collaborateur, par dossier et par mission, et le budget d'heures

Status: done — livré le 2026-12-08 (prospera-cabinet-service #5, `dev` `b55f5ed` ; prospera-auth-service #68,
`dev` `96c37f5`) ; fiche et contrat annoncés avant le code (prospera-stories #1320) — lot 8 de D, n° 10

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 10. « Fini quand » : saisie et chrono ; validation
hebdomadaire par le collaborateur, verrou après validation par l'associé ; budget d'heures par mission, consommé et
restant.
**Épic :** EPIC-279 (CH-P4, « gestion interne du cabinet », complète EPIC-268 de C) · **Points :** 8 · **Dépend de :**
1089 (cabinet-service #1, `dev` `2ddbaa0`), 1090 (#2, `3730fcd`), 1226 de C (#4, `35e5032` : `budgetMinutes` de la
mission et `PUT …/missions/{missionId}/budget-heures`).
**Maquette :** FE-173 (validée le 30/11, bloc FE-173 → 178) : chrono depuis le dossier ou la page « Temps », un seul par
membre, durée à l'horloge du serveur ; semaine pré-remplie par les habitudes (« Tout reprendre », jamais deux fois la
même habitude dans une semaine) ; « Ajouter du temps » par pas de 15 minutes ; « Valider ma semaine » dès le vendredi,
rouvrable tant que l'associé ne l'a pas validée ; l'associé valide l'équipe en un clic ; semaine validée : plus rien ne
se modifie, une erreur se note dans la semaine en cours avec son motif ; budget « consommé et restant », « bientôt
atteint » dès 80 %, « dépassé de … » ; une mission non signée ne porte aucun temps. Choix par défaut de FE-173 retenus
(Q1 → Q5). Demande de A « → D (30/11, bloc FE-173 → FE-178) », point (1) : servie ici.
**Dépôts :** `prospera-cabinet-service` (C titulaire du socle ; dossier `src/modules/temps/` de D, D-L8-2 ; worktree
`_wt-d-cabinet`, branche `MNV-1181` depuis `origin/dev` `35e5032`) ; `auth-service` (prêté par B, worktree
`_wt-d-auth`) : deux droits de tenant hors du jeton, en PR à part.

## Ce qui existait déjà

- Le socle de cabinet-service (1089) : garde des modules, droits lus par `GET /moi/droits`, portée du dossier,
  `RegistreDesDossiers`, `Horloge`, `refus`, `DOSSIERS_SOUS_GARDE` (1090).
- La mission (1089, 1090, 1226) : états `BROUILLON` → `ENVOYEE` → `SIGNEE` → `TERMINEE` | `RESILIEE`, `chaineId`
  (la mission et ses avenants), `budgetMinutes` fixé par l'associé (`missions:mission:envoyer`), repris par l'avenant.
- Aucune route de temps passé (relevé de A, 30/11, confirmé sur `origin/dev` `35e5032`).

## Ce qui doit être vrai à la fin (critères)

- **AC-1** — Un membre note son temps : sur une mission **signée** d'un dossier de son portefeuille, ou en temps
  « interne » (la vie du cabinet : sans dossier, ni mission, ni budget). Pas de 15 minutes (15 → 1 440) ; jamais de
  temps à venir ; jamais plus de 24 h par jour ; la durée d'une ligne se change, une ligne se retire, tant que sa
  semaine est ouverte.
- **AC-2** — Le chrono : un seul par membre, tenu par le serveur (il survit à la fermeture de l'onglet), durée lue à
  l'horloge du serveur ; à l'arrêt, une ligne du jour du départ ; un chrono oublié est plafonné (minuit du jour du
  départ, et 24 h par jour) et la ligne le dit.
- **AC-3** — Les habitudes : chaque membre tient les siennes ; la reprise d'une semaine crée leurs lignes pour les jours
  déjà venus, jamais deux fois la même habitude dans une semaine.
- **AC-4** — La semaine : le membre l'envoie à partir du vendredi, la rouvre tant qu'elle n'est pas validée ; l'associé
  valide en un geste un lot de semaines envoyées (et la sienne directement) ; une semaine validée ne se modifie plus
  (aucune ligne ajoutée, changée ni retirée) ; une erreur se corrige dans une semaine ouverte, avec son motif.
- **AC-5** — La vue de la semaine : lignes, total, par jour, par mission, état, chrono en cours ; total = somme par
  jour = somme par mission (même calcul, prouvé).
- **AC-6** — L'équipe (associé) : les semaines qui attendent sa validation ; pour une semaine, chaque membre, son état et
  ses heures.
- **AC-7** — Le budget d'une mission : budget, consommé (tout le temps noté de la chaîne de la mission, validé ou non,
  corrections comprises), part pas encore validée, restant, dépassement, pourcentage, alerte (`BIENTOT_ATTEINT` dès
  80 %, `DEPASSE` au-delà du budget), répartition par membre.
- **AC-8** — Droits et portée : `missions:temps:saisir` pour noter, `missions:temps:valider` pour l'équipe et la
  validation, `missions:mission:consulter` pour lire ; jamais une ligne d'une autre organisation ni d'un autre membre
  (lecture croisée prouvée) ; dossier hors portée 404, archivé 409.
- **AC-9** — Preuves : unitaires du domaine (mutations sur la logique neuve), e2e sur un vrai MongoDB en jeu de
  répliques sous Node 24 (dont saisies concurrentes : jamais plus de 24 h par jour), invariants du socle verts, build,
  lint des fichiers touchés.

## Décisions retenues par défaut (contestables)

- **D-1181-1** — `temps` est un **dossier sous la garde et le manifeste de `missions`** (`DOSSIERS_SOUS_GARDE`, comme
  `honoraires`), pas un module à code propre : un code neuf demanderait une offre, un état publié et une recopie au
  catalogue, qui ne connaît pas encore `missions` lui-même. « Module non ouvert » de FE-173 = `MISSIONS_NOT_ENTITLED`.
- **D-1181-2** — **Deux droits neufs** au manifeste `missions` (0.3.0) : `missions:temps:saisir` (associé,
  collaborateur, `TENANT_ADMIN`, `TENANT_USER`) et `missions:temps:valider` (associé, `TENANT_ADMIN`), hors du jeton
  comme les autres `missions:*`. Lire sa semaine et le budget : `missions:mission:consulter` (« sans le droit de saisir :
  on lit »). Fixer le budget : la route de 1226 (`missions:mission:envoyer`). `temps:budget:gerer` et
  `temps:equipe:consulter` de FE-173 sont repliés (budget : 1226 ; équipe : `valider`).
- **D-1181-3** — **Le jour et la semaine** : une date `AAAA-MM-JJ` en UTC (Lomé, UTC+0) ; la semaine ISO est nommée par
  son lundi (`semaine=AAAA-MM-JJ`, un lundi, sinon 400 `SEMAINE_INVALIDE`). Q-D-54.
- **D-1181-4** — **Une ligne** porte une mission (avec son dossier) ou `interne: true`. La mission doit être `SIGNEE`
  (409 `MISSION_NON_SIGNEE` en brouillon ou envoyée ; 409 `MISSION_CLOSE` terminée ou résiliée) et son dossier dans le
  portefeuille du membre (404 `DOSSIER_INTROUVABLE`, 409 `DOSSIER_ARCHIVE`). La ligne garde le `chaineId` : le
  consommé suit la mission à travers ses avenants (le budget est repris par l'avenant).
- **D-1181-5** — **Durées** : saisie et habitude par pas de 15 minutes (15 → 1 440) ; chrono à la minute (arrondie au-dessus,
  au moins 1) ; jour ≤ 1 440 minutes (409 `JOURNEE_TROP_LONGUE`) ; date ≤ aujourd'hui (409 `TEMPS_A_VENIR`) ; semaine
  ouverte seulement (409 `SEMAINE_ENVOYEE`, 409 `SEMAINE_VERROUILLEE`).
- **D-1181-6** — **Le chrono** : un document par membre (index unique ⇒ 409 `CHRONO_DEJA_EN_MARCHE`) ; l'arrêt crée la
  ligne `CHRONO` datée du jour du départ, plafonnée à minuit de ce jour et au reste de la journée (`plafonne: true`) ;
  `DELETE …/chrono` l'abandonne ; arrêt sans chrono : 409 `AUCUN_CHRONO`. Si la semaine du départ n'est plus ouverte,
  l'arrêt est refusé et le chrono reste (l'abandonner).
- **D-1181-7** — **Les habitudes** : liste du membre (10 au plus : libellé, jour 1 → 7, minutes par 15, mission ou
  interne), remplacée d'un bloc. La reprise d'une semaine (« Tout reprendre ») crée les lignes `HABITUDE` des jours déjà
  venus ; clé unique (membre, semaine, habitude) ⇒ jamais deux fois ; jours à venir rendus dans `aVenir`, habitude
  devenue impossible (mission non signée, journée pleine…) rendue dans `ecartees` avec son code.
- **D-1181-8** — **La semaine** : `OUVERTE` → `ENVOYEE` (à partir du vendredi 00:00, sinon 409 `SEMAINE_TROP_TOT`) →
  `OUVERTE` par la réouverture (tant que non validée) ; `VALIDEE` ne se rouvre jamais. **Correction** d'une semaine
  validée : une ligne de la semaine ouverte avec `correction: { semaine, motif }` (semaine validée et antérieure, sinon
  409 `CORRECTION_IMPOSSIBLE`), minutes ± (par 15, jamais 0), même rattachement ; une correction négative ne compte pas
  dans les 24 h du jour.
- **D-1181-9** — **La validation de l'associé** : un lot (1 → 50) de `{ membreId, semaine }`, tout ou rien dans une
  transaction ; une semaine d'un autre membre doit être `ENVOYEE` (sinon 409 `SEMAINE_NON_ENVOYEE`, détail par
  semaine) ; la sienne peut être `OUVERTE` ou `ENVOYEE` (à partir du vendredi) et se verrouille directement ; déjà
  validée : rien ne change (`dejaValidee`). La semaine retient qui l'a validée et quand.
- **D-1181-10** — **Le budget** : `consommeMinutes` = somme des lignes de la chaîne (validées ou non, corrections
  comprises) ; `nonValideMinutes` = celles des semaines non validées ; `restantMinutes`, `depassementMinutes`,
  `pourcentage` (entier, **arrondi au plus proche** — amendé au code : l'annonce disait « au-dessous » ; 79,6 %
  se lit 80 % comme à l'écran, l'alerte se juge sur la valeur exacte ; `null` sans budget ou à budget 0) ; `alerte` : `SANS_BUDGET`,
  `DANS_LE_BUDGET`, `BIENTOT_ATTEINT` (≥ 80 %), `DEPASSE` (> budget). La répartition par membre est rendue à qui lit la
  mission (même équipe de dossier) ; l'écran la montre à l'associé.
- **D-1181-11** — **Aucun fait publié** par 1181 : 1182 et 1183 vivent dans le même service et lisent `TempsService`
  (exporté par `TempsModule`). `temps.budget.depasse` : nommé pour plus tard (aucun consommateur).
- **D-1181-12** — **L'équipe** : les membres connus du temps sont ceux qui ont une ligne ou une semaine ; les noms et la
  liste complète viennent d'auth à l'écran (FE-166). Le rappel à qui n'a pas envoyé : nommé pour plus tard.
- **D-1181-13** — **Concurrence** : chaque écriture prend le document de la semaine du membre dans sa transaction
  (`rev` incrémenté) : le verrou et les 24 h par jour se décident sous sérialisation ; une clé dupliquée de création
  concurrente est rejouée une fois.

## Contrat (annoncé avant le code)

Sous `/api/v1/cabinet`, `@ExigeModule('missions')`. Lectures (au `routesLectureSeule` du manifeste 0.3.0) :

| Route | Droit | Rend |
|---|---|---|
| `GET /temps?semaine=AAAA-MM-JJ` | `missions:mission:consulter` | ma semaine : `semaine`, `etat`, `envoyeeLe?`, `valideeLe?`, `valideePar?`, `envoiPossibleLe`, `lignes[]`, `totalMinutes`, `parJour` (7 jours), `parMission[]`, `chrono?` |
| `GET /temps/habitudes` | `missions:mission:consulter` | mes habitudes |
| `GET /temps/equipe?semaine=` | `missions:temps:valider` | `aValider[]` (semaines envoyées de l'organisation) ; avec `semaine` : `membres[]` (état, total, par jour) |
| `GET /dossiers/{dossierId}/missions/{missionId}/temps` | `missions:mission:consulter` | `budgetMinutes`, `consommeMinutes`, `nonValideMinutes`, `restantMinutes`, `depassementMinutes`, `pourcentage`, `alerte`, `parMembre[]` |

Écritures :

| Route | Droit | Corps |
|---|---|---|
| `POST /temps` | `missions:temps:saisir` | `{ date, minutes, missionId + dossierId \| interne: true, note?, correction?: { semaine, motif } }` |
| `PATCH /temps/{ligneId}`, `DELETE /temps/{ligneId}` | `missions:temps:saisir` | `{ minutes?, note? }` |
| `POST /temps/chrono`, `POST /temps/chrono/arret`, `DELETE /temps/chrono` | `missions:temps:saisir` | `{ missionId + dossierId \| interne: true, note? }` |
| `PUT /temps/habitudes` | `missions:temps:saisir` | `{ habitudes: [{ id?, libelle, jour, minutes, missionId + dossierId \| interne }] }` |
| `POST /temps/semaines/{semaine}/reprise`, `/envoi`, `/reouverture` | `missions:temps:saisir` | — |
| `POST /temps/semaines/validation` | `missions:temps:valider` | `{ lot: [{ membreId, semaine }] }` |

Refus nommés : `SEMAINE_INVALIDE`, `TEMPS_A_VENIR`, `JOURNEE_TROP_LONGUE`, `SEMAINE_ENVOYEE`, `SEMAINE_VERROUILLEE`,
`SEMAINE_TROP_TOT`, `SEMAINE_NON_ENVOYEE`, `MISSION_NON_SIGNEE`, `MISSION_CLOSE`, `MISSION_INTROUVABLE`,
`DOSSIER_INTROUVABLE`, `DOSSIER_ARCHIVE`, `CHRONO_DEJA_EN_MARCHE`, `AUCUN_CHRONO`, `LIGNE_INTROUVABLE`,
`CORRECTION_IMPOSSIBLE`. Collections : `temps_lignes`, `temps_semaines`, `temps_chronos`, `temps_habitudes`.
Manifeste `missions` **0.3.0** (droits + 2, lectures + 4) ⇒ recopie au catalogue → B ; auth : les deux droits → PR à
part (prêt de B).

## Fichiers communs (D-L8-1)

`src/app.module.ts` (import de `TempsModule`), `src/socle/etat-des-modules/modules-heberges.ts` (`DOSSIERS_SOUS_GARDE`
+ `temps`), `src/socle/invariants.spec.ts` (contrôleurs de `TempsModule`), `src/vendor/manifestes/` (copie 0.3.0 et
`ORIGINE.json`), `README.md` (le temps, pour 1182 et 1183). Manifeste `missions` de `prospera-stories` (fichier de C) :
0.3.0. Aucune dépendance, aucun Dockerfile, aucune migration (collections neuves, index par Mongoose).

## Demandes

- → C : le manifeste `missions` passe à 0.3.0 (deux droits, quatre lectures), dossier `temps` sous la garde de
  `missions` ; fichiers communs ci-dessus.
- → B : recopie du manifeste `missions` 0.3.0 au catalogue — **servie** (ordre « aa » de B : platform-catalog-service
  #132, `dev` `86de842` ; `permission.enum.ts` déjà identique à auth `96c37f5`, aucune PR kyc ni admin-panel).

## Questions

- **Q-D-54** — le jour d'une saisie se compte en UTC (Lomé) : un cabinet hors UTC+0 voudra-t-il son fuseau ? Défaut :
  UTC, nommé pour plus tard.

## Nommé pour plus tard

- Le fait `temps.budget.depasse` (aucun consommateur) ; le rappel à qui n'a pas envoyé sa semaine (notification) ; la
  reprise des temps d'avant Prospera (FE-173 écart 4, EPIC-161) ; le fuseau du cabinet (Q-D-54).

## Livré (2026-12-08)

- **prospera-cabinet-service #5** (`dev` `b55f5ed`, avec `dbb25b2`) : dossier `src/modules/temps/` sous la garde de
  `missions` — fonctions pures `domaine/temps.ts` (semaine ISO, pas de 15 min, 24 h par jour, chrono plafonné à minuit,
  envoi dès le vendredi, refus de la semaine, budget : consommé, non validé, restant, dépassement, pourcentage au plus
  proche, alerte à 80 %), schémas `temps_lignes`, `temps_semaines`, `temps_chronos`, `temps_habitudes`, `TempsService`
  (exporté pour 1182 et 1183), `TempsController` (15 routes, droits `missions:temps:saisir` et `missions:temps:valider`).
  Communs (annoncés, #1320) : `app.module.ts`, `modules-heberges.ts` (`DOSSIERS_SOUS_GARDE` + `temps`), `invariants.spec.ts`,
  manifeste `missions` 0.3.0 vendu à l'octet (`ORIGINE.json`), `README.md` (« Le temps passé »). Aucune dépendance,
  aucun Dockerfile, aucune migration, aucun fait publié (D-1181-11). Mutations : `scripts/recette/1181/mutations-1181.mjs`.
- **prospera-auth-service #68** (`dev` `96c37f5`, prêt de B) : `missions:temps:saisir` (associé, collaborateur,
  TENANT_ADMIN, TENANT_USER) et `missions:temps:valider` (associé, TENANT_ADMIN), hors jeton (`droits-hors-jeton.ts`).
- **→ B** : manifeste `missions` 0.3.0 recopié au catalogue (ordre « aa », platform-catalog-service #132, `dev` `86de842`).

## Preuves

- **Node 24** (étage `verification` de l'archive `2a03814`, arbre identique à `b55f5ed` ; pile `grp-d` de 1089, MongoDB
  en jeu de répliques et Kafka) : e2e **3/3 suites, 29 tests**, dont `test/temps.e2e-spec.ts` **9/9** (saisie sur mission
  signée ou interne et refus nommés ; total de la semaine = somme par jour = somme par mission ; **saisies concurrentes :
  jamais plus de 24 h par jour** ; chrono un par membre, horloge du serveur, plafonné ; habitudes reprises une fois ;
  envoi dès le vendredi, réouverture, validation de l'équipe en lot tout ou rien ; semaine validée verrouillée,
  correction avec motif dans la semaine ouverte ; budget de la chaîne et répartition par membre ; **lecture croisée :
  une autre organisation ne voit ni ne touche rien**) ; unitaires **29/29 suites, 371 tests**.
- **Mutations** : service **14/14** rouges (e2e Node 24) ; fonctions pures **28/28** rouges (Node 25) ; auth **2/2**.
- **Node 25** : domaine `temps.spec.ts` 21/21, `invariants.spec.ts` 7/7 ; `tsc` 0 ; lint des fichiers touchés 0 ;
  auth 452/452.
- **§1.5** : images `verification` et `runtime` construites ; `docker compose -p grp-d` : `cabinet-service` **healthy**
  (module neuf).
- **Verrou Docker** : une session, 08/12 12:16 → 12:24 (8 min), rendu par `trap EXIT` après zéro conteneur `grp-d`.
  Deux lancements antérieurs n'avaient jamais pris le verrou (arrêt imposé à 10:05 ; poste saturé, « fork: Resource
  temporarily unavailable », puis redémarrage du poste à 11:13).

## Pièges

- **Un script nohup ne survit pas au redémarrage du poste** : relancer la preuve depuis le fichier d'état ; l'archive
  `git archive` du commit poussé se compare à l'octet (`cmp`) avant de la réutiliser.
- **Poste saturé (« fork: Resource temporarily unavailable »)** : la boucle d'attente du verrou meurt sans rien écrire
  d'utile ; le fichier de résultat sans « FIN » ni « VERROU PRIS » signale une preuve jamais jouée.
- **Attente du verrou à 30 s** : les boucles des autres sessions (10 s) le prennent avant ; sans gravité (C est
  prioritaire), mais compter jusqu'à 30 min d'attente.

## Suivante

STORY-1182 (la facture au temps passé : `TempsService` et `FacturesService.preparerBrouillon` de C ; `_wt-d-cabinet`,
docs `_wt-d-stories-3`).
