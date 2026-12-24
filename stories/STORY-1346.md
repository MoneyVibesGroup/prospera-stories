# STORY-1346 : le plan de contrôle exécuté sur les données

Status: code (poste 2). Fiche et contrat écrits le 2026-12-24, avant le premier commit de code.

**Complexité :** forte (quatorze tests sur les données, des constats qui ne disparaissent jamais, un export de la piste d'audit)

**Épic :** EPIC-216 (le pilotage et le contrôle interne). **Dépôt :** `prospera-sinistres-service` (dossier neuf `controle/`). Aucune modification du paiement, de Docker, ni de la table des transitions.
**Lot :** lot 9 du poste 2, n° 2, PR empilée sur `MNV-1345`. **Dépend de :** 1291 (constats de séparation), 1003 (délégation), 999 (silence, agents), 1068 (provision lue), 1002 (registre), 1004 (portée), 1324 (journal), 1345 (cockpit).
**Ancrage :** FR-210, FR-149 (AUD), FR-138, AD-17.

---

## Pourquoi

Le circuit empêche ; le contrôle interne vérifie après coup, sur les données, et garde la trace de ce qu'il a vu et de la suite donnée.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | `AUD` exécute le plan ; chaque test donne sa famille, sa population, sa tolérance, sa gravité et son verdict `CONFORME`, `ALERTE`, `VIOLATION`, `SANS_OBJET` (population vide) ou `NON_DISPONIBLE` | tests, e2e |
| AC-2 | `SEP-02`, la concentration d'émission, les coordonnées modifiées, le doublon de règlement et la veille avant règlement sont `NON_DISPONIBLE`, jamais conformes | tests, mutations |
| AC-3 | `SEP-01` et `SEP-03` sur les données (niveau recalculé sur le cumul) ; une tentative bloquée est une alerte | tests, mutations |
| AC-4 | Fractionnement : plusieurs validations d'un dossier, chacune sous un seuil, dont le cumul le dépasse ; critique au-delà du double | tests, mutations |
| AC-5 | Échantillon de 12 dossiers par mois, tiré au sort par le serveur, une seule fois, qu'aucune route ne modifie | tests, mutations |
| AC-6 | Dossiers sensibles (écart évaluation / provision, amplitude) avec leurs actes sensibles ; sans provision connue : compté à part, jamais conforme | tests, mutations |
| AC-7 | Silences 8 / 15 / 30 (alerte, puis violation à 30) ; agents sans écriture depuis 10 jours ouvrés | tests, mutations |
| AC-8 | Série `DEC-` : trou ou doublon = violation, tolérance zéro, fin de série comprise ; numéros officiels en double | tests, mutations |
| AC-9 | Revue mensuelle des dossiers vivants visée par `RESP` (qui, quand) ; alerte passé le 5 du mois suivant | tests, mutations |
| AC-10 | Un constat est daté, référencé, jamais supprimé ; `AUD` le qualifie, puis il est justifié ou corrigé avec texte et auteur ; jamais par la personne en cause | tests, mutations, invariant |
| AC-11 | Files de `AUD` : constats par test et par état, modifications sensibles, ce qui n'est pas disponible | tests |
| AC-12 | Export réel de la piste d'audit (période, dossier, utilisateur, type d'acte), en CSV, réservé à `AUD`, tracé au journal, sans formule injectée, motif masqué sur un dossier corporel | tests, e2e, mutations |

## Décisions retenues par défaut (contestables)

- **D-1346-1** : le plan s'exécute à la demande de `AUD`, sur **toute l'organisation** (un contrôle partiel dirait « conforme » à tort) ; ce que chacun relit est filtré par sa portée. Aucun déclenchement automatique.
- **D-1346-2** : un constat naît d'une exécution, avec une clé stable (test, objet, occurrence) : une exécution suivante le met à jour, ne le double pas, ne le retire jamais. Une gravité qui monte est écrite à son historique. `dernierVuLe` dit s'il est encore constaté.
- **D-1346-3** : états `OUVERT → QUALIFIE → JUSTIFIE | CORRIGE`. `AUD` seul qualifie ; `AUD`, `RESP`, `DT` ou `DG` justifient ou corrigent, jamais la personne que le constat nomme (`SEPARATION_DES_TACHES`). Une nouvelle qualification rouvre. Une aggravation rouvre aussi.
- **D-1346-4** : fractionnement (définition de la démo) : au moins deux validations d'un dossier, chacune au plus au seuil, dont la somme le dépasse ; gravité critique au-delà du double. Le regroupement par bénéficiaire attend les ordres de règlement.
- **D-1346-5** : dossier sensible : |évaluation − provision| ≥ 500 000 FCFA **et** rapport ≥ 1,5 ; **amplitude** = écart entre la plus haute et la plus basse évaluation arrêtée, ≥ 1 000 000 FCFA ou ≥ 25 % de la plus basse. Dossiers non terminaux seuls.
- **D-1346-6** : un silence de 8 ou 15 jours est une alerte, de 30 jours une violation ; le constat suit le silence (une action suivie d'un nouveau silence en ouvre un autre).
- **D-1346-7** : agents contrôlés : ceux qui ont déjà écrit, et les gestionnaires actifs du registre qui n'ont jamais écrit (depuis leur inscription) ; un agent absent aujourd'hui n'est pas signalé. **Défaut corrigé à la source** : les écritures du système (`roleExerce` `SYSTEME` : `ged`, `expertises`, `liaison-assureur`) ne font plus passer ces services pour des agents sans trace.
- **D-1346-8** : échantillon : les dossiers créés avant la fin du mois, encore vivants ou écrits dans le mois ; tirage sans remise par le générateur cryptographique ; un mois futur est refusé ; lu par `AUD`, `DT`, `DG`.
- **D-1346-9** : la revue du mois M se vise à partir du 1er du mois suivant ; elle est faite quand les visas couvrent les dossiers encore vivants créés avant la fin de M ; en retard passé le 5. Le contrôle regarde les douze derniers mois échus depuis le premier dossier.
- **D-1346-10** : export de la piste : `AUD` seul, au moins un dossier, un utilisateur ou une période complète, 10 000 lignes au plus (jamais tronqué en silence) ; le motif d'un dossier corporel est remplacé par `MASQUE` (AD-8).
- **D-1346-11** : « modifications sensibles » = les actes de la liste du paramètre (affectation, évaluation, validation, garantie, provision, accord, pénalité, numéro officiel, suspension d'échéance, levée d'alerte, contrôle).

## Questions au PO (défaut appliqué)

- **Q-PO-1346-1** : que mesure « l'amplitude » d'un dossier sensible ? *Défaut : l'écart entre les évaluations arrêtées (D-1346-5).*
- **Q-PO-1346-2** : un silence est-il une violation dès 30 jours ? *Défaut : oui (D-1346-6).*
- **Q-PO-1346-3** : qui justifie un constat ? *Défaut : `AUD`, `RESP`, `DT`, `DG`, jamais la personne en cause.*
- **Q-PO-1346-4** : la revue mensuelle se vise-t-elle par portée (agence) quand le réseau est installé ? *Défaut : un visa par personne et par mois, qui couvre sa portée ; la revue est faite quand tout est couvert.*

## Contrat

Routes sous `/api/v1/sinistres/controle`. `roleExerce` obligatoire (requête ou corps) et présent dans le jeton. Lectures en `Cache-Control: no-store`, en lecture seule au manifeste.

| Route | Rôles | Rend ou fait |
|---|---|---|
| `GET plan` | `AUD`, `DT`, `DG`, `RESP` | `parametres`, `derniereExecution {le, par}` ou `null`, `tests[{code, famille, libelle, gravite, tolerance, verdict, population, ecarts, repartition?, raison?, attenduDe?, constats{OUVERT, QUALIFIE, JUSTIFIE, CORRIGE}}]` |
| `POST executions` | `AUD` | exécute, rend le plan |
| `GET constats?test&etat&qualification&dossierId&page&limite` | `AUD`, `DT`, `DG`, `RESP` | `total`, `constats[{id, reference, test, famille, qualification, gravite, etat, dossierId?, numero?, personne?, periode?, libelle, detail, constateLe, dernierVuLe, constate, version, historique[]}]` |
| `POST constats/{id}/qualification` | `AUD` | `{versionLue, qualification: ALERTE\|VIOLATION\|CONFORME, texte}` |
| `POST constats/{id}/traitement` | `AUD`, `RESP`, `DT`, `DG` | `{versionLue, decision: JUSTIFIE\|CORRIGE, texte}` |
| `GET files` | `AUD` | constats par test, mois des échantillons, `modificationsSensibles`, `nonDisponibles` |
| `POST echantillons/{periode}` | `AUD` | tire (une fois) l'échantillon du mois |
| `GET echantillons/{periode}` | `AUD`, `DT`, `DG` | les dossiers tirés, par qui, quand |
| `GET revues/{periode}` | `RESP`, `DT`, `DG`, `AUD` | dossiers vivants (statut, provision, dernière action, échéance), visas, `echeanceLe`, `faite`, `enRetard` |
| `POST revues/{periode}/visa` | `RESP` | vise la revue |
| `GET piste-audit?du&au&dossierId&acteurId&acte&page&limite` | `AUD` | les lignes de la piste d'audit |
| `GET piste-audit/export?…` | `AUD` | les mêmes, en CSV `;` |

**Tests :** `SEP-01`, `SEP-02`, `SEP-03`, `FRACTIONNEMENT` (séparation) ; `CONCENTRATION_EMISSION`, `COORDONNEES_MODIFIEES`, `DOUBLON_REGLEMENT`, `VEILLE_REGLEMENT_SENSIBLE` (décaissement) ; `AGENTS_SANS_TRACE`, `SERIE_DEC`, `NUMEROS_OFFICIELS`, `REVUE_MENSUELLE` (traçabilité) ; `DOSSIERS_SENSIBLES`, `SILENCES` (dossier).

**Refus :** `DROIT_INSUFFISANT` (403), `SEPARATION_DES_TACHES` (403), `CONSTAT_INTROUVABLE`, `ECHANTILLON_INTROUVABLE` (404), `PERIODE_INVALIDE`, `TEXTE_EXIGE`, `CRITERE_EXIGE` (400), `ETAT_PERIME`, `ETAT_INCOMPATIBLE`, `REVUE_TROP_TOT`, `REVUE_DEJA_VISEE`, `EXPORT_TROP_VOLUMINEUX`, `PERIMETRE_TROP_VASTE` (409).

**Collections neuves** (ajout seul, aucune suppression) : `sinistres_controle_constats` (unique `organisation, cle`), `sinistres_controle_executions`, `sinistres_controle_echantillons` (unique `organisation, periode`), `sinistres_controle_visas` (unique `organisation, periode, par`). **Index neuf** sur la piste d'audit : `organisation, le`. **Aucun fait Kafka.**

**Journal des consultations :** écrans `CONTROLE` (le refus seul) et `CONTROLE_EXPORT` (piste d'audit lue ou exportée, tracée).

**Paramètres :** `controle/controle-2026.1.json` (empreinte testée).

## Reste (hors 1346)

Écrans (`prospera-app`) ; exécution planifiée et alertes poussées (`notification`) ; conclusion écrite par dossier de l'échantillon ; file de revue de fraude (1348, 1349) et graphe des liens ; valeurs avant et après des champs sensibles dans la piste d'audit (FR-138 : la ligne ne les garde pas) ; trous de la série des numéros officiels (format du LC inconnu).

## Livraison (poste 2)

**Statut : `code`** (2026-12-24). Sinistres PR #49 (`MNV-1346`, tête `4876a66`, base `MNV-1345`), non fusionnée.

**Ce qui est livré** (`src/modules/sinistres/controle/`) : quatorze tests, dont neuf exécutés et cinq
`NON_DISPONIBLE` (`SEP-02`, concentration d'émission, coordonnées modifiées, doublon de règlement, veille avant
règlement) ; les constats, jamais supprimés ; les files de `AUD` ; l'échantillon de 12, tiré une fois par mois ; la
revue mensuelle visée par `RESP` ; la piste d'audit listée et exportée en CSV ; douze routes, quatre collections,
un index. Corrigé à la source : les écritures du système ne comptent plus comme celles d'un agent.

**Preuves** (sans Docker, `mongod` 7.0.14 local en jeu de répliques, arrêté ensuite) : 138 tests du dossier
`controle/` ; 46 règles mutées, 46 rouges ; suite complète une fois : 2 250 passés, 35 en échec, 1 sauté sur
2 286, les échecs étant des délais de 5 s sous charge (les 3 suites relancées seules : 397/397) et les 2 suites
de câblage faute de module Kafka natif (avec une doublure hors dépôt : 5/5) ; e2e avec la même doublure : 55/55 ;
`tsc`, eslint, prettier et `nest build` propres.

**Reste au poste 1** : `docker compose up` (câblage `ControleController`, `ControleService`, `DepotControleMongo`,
`TirageAleatoire`, quatre modèles) ; suites de câblage et Kafka sans doublure ; une exécution réelle du plan sur la
pile et sa mesure à volume ; rebase de la pile jusqu'à #48 puis #49 (l'empreinte du manifeste change).

**Limites** : le plan charge tous les dossiers (refus `PERIMETRE_TROP_VASTE` au-delà de 50 000) ; la provision est
lue dossier par dossier ; la piste d'audit ne garde pas les valeurs avant et après (FR-138) ; aucune exécution
planifiée ni alerte poussée ; le fractionnement est cherché par dossier seulement.
