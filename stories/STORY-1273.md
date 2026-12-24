# STORY-1273 : Le score de santé du dossier client — une note expliquée, des variables fermées, jamais bloquante

Status: done (2026-12-24) — intégrée par le poste 1 (section « Intégration par le poste 1 ») ; code (2026-12-18) — **poste 2** (règle §1.11) ; lot 10 de B, n° 17 (`coordination/PLAN-LOT-9-2026-12-08.md` §4.2,
ligne 17). Sera marquée `code` (PR non fusionnée, base `dev`) et intégrée par le poste 1.

**Épic :** EPIC-249 (« les capacités du jugement : scores, probabilités, relances, recommandations ») · FR-93 (un score est une
note expliquée, avec sa règle v0, puis un modèle sous le même contrat), FR-94 (liste fermée de variables, suivi d'équité),
FR-95 (un score est une information : il ne refuse pas, ne bloque pas, ne fixe pas de prix) · rempart **P6** (le mode crise :
rien ne s'arrête) · spines AD-6, AD-7, AD-8, AD-15, AD-26 de l'IA commune.
**Dépôt :** `prospera-ia-service` (module propre `src/modules/ia/sante-dossier/`, copie épinglée du barème dans
`src/vendor/sante-dossier/`). **Points :** 8 · **Dépend de :** STORY-1246, 1247, 1248 (fusionnées). **Attendue par :** FE-182
(A, cinquième onglet « Score de santé », paquet 2).
**Sources :** `epics-ia-commune-2026-11-13.md` (EPIC-249, FR-93 → FR-95) ; plan du lot 9 §2.1 ligne 11, §4.2 ligne 17 ;
`coordination/analyse-ia-maquette-2026-12-17.md` (famille 4 : « une raison nommée par alerte ; jamais bloquant ») ;
`frontend-stories/FE-182.md` (paquet 2 : cinq variables, vingt points chacune, provenance `sante-dossier@0`, sans score pour
moins de douze mois ou hors champ, visible du cabinet seulement D-182-6) ; maquette `prototypes/prospera-prototype.html`
(`#lot9aData.sante`) ; patrons 1254, 1276, 1277 (règle pure + service + fiche fabriquée + référentiel daté épinglé, échec fermé) ;
1248 (catalogue, pack cabinet, `rienAProposer`), 1247 (garde-fous, `touchePersonne`).

---

## Pourquoi

Le cabinet suit des dizaines de dossiers : il lui faut un repère pour savoir où regarder en premier. Le score de santé est
**une note sur cent**, calculée par une règle lisible sur **cinq variables toujours les mêmes**, et **expliquée** : chaque point
gagné ou perdu est relié à sa variable, à la valeur observée et à la source de la donnée. C'est une **information** pour le
cabinet : elle ne bloque rien, ne refuse rien, ne fixe aucun prix (honoraires compris), et ne se montre pas au dirigeant.
Quand une donnée manque, la variable est **« non évaluée »**, jamais un zéro inventé ; sans assez de données, pas de note.

## Ce qui existait déjà (relu avant la fiche)

- Le port unique (1246) rend une proposition conforme au contrat : `explication` ne porte qu'**une seule** clé (`facteurs`
  pour un modèle, `regleAppliquee` pour une règle : l'origine `REGLE` exige la règle citée) ; niveau `ANALYSE` sans source ⇒
  `NON_SOURCEE` ; une règle peut rendre `rienAProposer(motif)` ⇒ état `RIEN_A_PROPOSER` avec son motif, rien de stocké (1248).
- La famille `score-tiers` existe au contrat (`proposition.schema.json`, annexe A.1) : c'est celle d'un score.
- 1247 : `effets: []` + `NON_ENGAGEANT` ⇒ jamais engageante ; `touchePersonne` + revue juridique datée ⇒ servie seulement
  avec la revue (pour un score de crédit, de sinistre, de tarif).
- Le patron des référentiels épinglés (1254) : fichier daté de `prospera-stories/referentiels/`, copie à l'octet dans
  `src/vendor/<nom>/` avec `ORIGINE.json` (sha256 et empreinte du contenu vérifiées au démarrage), échec fermé.
- 1252 (trésorerie à 13 semaines, B, lot 9) servira le verdict `SAIN | A_SURVEILLER | FRAGILE` : c'est la source de la
  variable « trésorerie » ; 1273 ne le recalcule pas.

## Contrat annoncé avant le code (« ⚠ Contrats » du journal de B, 18/12)

**Aucun contrat de plateforme, aucune route, aucun fait Kafka, aucun manifeste, aucun code neuf** (`codes-ia.json` reste v4/v5/v6,
`contrats-ia-v6`). La capacité est **`dossier/sante@1`** (famille `score-tiers`, origine `REGLE`, niveau `ANALYSE`, maturité
`N0`, `NON_ENGAGEANT`, `effets: []`, droit `ia:capacite:consulter`, `touchePersonne` absent : D-1273-5). Elle passe par le **port
unique** quand 1248 l'inscrira ; rien n'est servi avant.

- **Entrée** (`donnees`, deux champs déclarés : `dossier`, `variables`) :
  - `dossier` : `{ id, nature (ENTREPRISE | SFD | ASSOCIATION), ancienneteMois }` (entiers ≥ 0).
  - `variables` : un objet **à clés fermées**, les cinq codes du barème, chacun facultatif (absent ou `null` = donnée manquante) :
    - `depots` : `{ total, enDefaut }` — échéances de dépôt et de paiement échues sur 12 mois, et celles en retard, rejetées ou non faites (source : `fiscal-service`, échéances du dossier) ;
    - `pieces` : `{ total, enDefaut }` — mois observés (≤ 12) et mois dont les pièces sont arrivées après la clôture (source : `document-service`, date de réception) ;
    - `treso` : `{ verdict }` — `SAIN | A_SURVEILLER | FRAGILE`, tel que servi par 1252 (source : 1252) ;
    - `creances` : `{ total, enDefaut }` — montant ouvert des comptes clients (411) et part ouverte depuis plus de 90 jours, en francs entiers (source : `comptabilite-service`, lignes ouvertes par ancienneté) ;
    - `rappro` : `{ comptes, moisDeRetard }` — comptes bancaires suivis et retard du plus en retard, en mois entiers (source : `comptabilite-service`, dernier mois rapproché).
  - Toute autre clé (dans `dossier`, dans `variables`, dans une variable) ⇒ **aucune note**, motif `ENTREE_HORS_LISTE`.
- **Sortie** (`contenu`) : `bareme` (`sante-dossier@0`), `versionBareme` (date), `statutBareme` (« AMORCE »), `avertissement` (« Une
  information, pas un verdict… »), `portee: "INFORMATION"`, `dossier` (repris), `note` (`{ valeur, sur: 100, evaluees, variables: 5,
  pointsGagnes, pointsPossibles, pointsPerdus }`), `variables[]` — **toujours les cinq, dans l'ordre du barème** : `{ code, libelle,
  statut: EVALUEE | NON_EVALUEE, points?, max, perdus?, palier?, valeur? (les entrées retenues, + `pourcent` calculé), raison, source:
  { service, objet, detail } }` ; `NON_EVALUEE` porte `motifNonEvaluee` (`DONNEE_ABSENTE`, `SANS_OBSERVATION`, `ENTREE_INCOHERENTE`,
  `VALEUR_INCONNUE`). `explication.regleAppliquee` = « Règle » + code `sante-dossier` ; `sources[]` = un `{ type: "donnee-dossier",
  ref, extrait }` par variable évaluée ; `confiance` = variables évaluées / 5.
- **Sans note** : la règle rend `rienAProposer("<CODE> : <raison>")`, donc l'état `RIEN_A_PROPOSER` avec `motif` (codes :
  `ENTREE_HORS_LISTE`, `NATURE_INCONNUE`, `HORS_CHAMP`, `ANCIENNETE_INCONNUE`, `HISTORIQUE_INSUFFISANT`, `DONNEES_INSUFFISANTES`).
- **Pour A (FE-182, onglet « Score de santé »)** : afficher `note.valeur` / 100, les cinq `variables[]` avec `points` / `max` et
  `raison` (le détail des chiffres est dans `valeur`), « non évaluée » avec sa raison quand `statut: NON_EVALUEE`, la provenance
  « Règle sante-dossier@0 » ; pour un dossier sans note, l'état `RIEN_A_PROPOSER` et son `motif` (« pas de score » + raison) ;
  l'avertissement en tête ; le collaborateur ne voit que ses dossiers (portée du port) ; jamais montré au dirigeant (D-182-6).

## Les variables et le barème (amorce : `referentiels/bareme-sante-dossier-togo.json`, `sante-dossier@0`, 2026-12-18)

Cinq variables, **20 points chacune** (note sur 100), listées dans le fichier et nulle part ailleurs ; une variable se mesure par
**paliers** (le fichier porte les seuils et les phrases, le code aucun) :

| # | Variable | Mesure | Source de la donnée | Paliers (points) |
|:-:|---|---|---|---|
| 1 | `depots` Dépôts et paiements à l'heure (12 mois) | part en défaut | `fiscal-service` : échéances du dossier | 0 % : 20 · ≤ 10 % : 16 · ≤ 25 % : 12 · ≤ 50 % : 6 · au-delà : 0 |
| 2 | `pieces` Pièces reçues avant la clôture du mois | part en défaut | `document-service` : date de réception | 0 % : 20 · ≤ 17 % : 16 · ≤ 25 % : 14 · ≤ 34 % : 12 · ≤ 42 % : 10 · au-delà : 4 |
| 3 | `treso` Trésorerie prévue à 13 semaines | catégorie | 1252 : verdict de la prévision | SAIN : 20 · A_SURVEILLER : 12 · FRAGILE : 0 |
| 4 | `creances` Créances clients de plus de 90 jours | part en montant | `comptabilite-service` : comptes 411 par ancienneté | 0 % : 20 · ≤ 5 % : 16 · ≤ 10 % : 14 · ≤ 20 % : 10 · ≤ 35 % : 4 · au-delà : 0 |
| 5 | `rappro` Rapprochement bancaire à jour | retard en mois | `comptabilite-service` : dernier mois rapproché | 0 : 20 · 1 : 15 · 2 : 10 · 3 : 5 · au-delà : 0 |

**La note** = total des points des variables **évaluées** × 100 ÷ total de leurs poids, entier, arrondi à l'entier le plus
proche (moitié vers le haut) ; toutes évaluées ⇒ la somme des points. **Minimum de 3 variables évaluées**, sinon pas de note
(`DONNEES_INSUFFISANTES`). **Champ** : nature `ENTREPRISE` seulement (`SFD` et `ASSOCIATION` : `HORS_CHAMP`) ; ancienneté
**≥ 12 mois** (sinon `HISTORIQUE_INSUFFISANT`). Le barème est **versionné** : toute modification est une nouvelle version du
fichier, dite dans chaque note (`versionBareme`).

## Ce qui doit être vrai à la fin

1. **Variables fermées** : le barème porte exactement cinq variables ; une clé hors liste (au niveau du dossier, des variables ou
   d'une variable) ⇒ aucune note, `ENTREE_HORS_LISTE`. Aucune variable ne porte sur la personne du dirigeant.
2. **Donnée manquante ≠ zéro** : une variable absente, nulle, sans observation, incohérente (`enDefaut` > `total`, entier
   négatif ou non entier) ou de valeur inconnue est `NON_EVALUEE` avec son motif ; elle ne compte ni dans les points, ni dans
   le total des poids ; la note se ramène à cent sur les variables évaluées ; moins de 3 évaluées ⇒ pas de note.
3. **Note expliquée** : chaque variable évaluée dit ses points, son maximum, ses points perdus, son palier, ses entrées, sa phrase
   et sa source ; `pointsGagnes + pointsPerdus = pointsPossibles` ; la note se retrouve par le calcul des variables.
4. **Aucun nombre inventé** : tout nombre d'une phrase est une entrée de l'appelant ou le pour cent entier calculé (arrondi par
   excès : un défaut non nul n'est jamais dit « 0 % ») ; le fichier ne porte aucun chiffre dans ses phrases (refusé au chargement).
5. **Jamais bloquant** : `effets: []`, `NON_ENGAGEANT`, `portee: "INFORMATION"` ; aucun code du service, hors de ce module, ne lit le
   score ; aucun refus, blocage, prix ni honoraires n'en dépend ; le module n'importe aucun client réseau, Kafka, base ni modèle.
6. **Barème versionné et épinglé** : copie à l'octet, empreinte vérifiée au démarrage (`REFERENTIEL_ALTERE`, échec fermé) ; un
   barème dont les poids ne font pas cent, dont les paliers ne croissent pas, dont une raison contient un chiffre ou une variable
   inconnue est refusé au chargement.
7. **Sans note, un état nommé** : hors champ, ancienneté inconnue ou courte, données insuffisantes ⇒ `RIEN_A_PROPOSER` avec un
   motif codé ; jamais une note par défaut.
8. **Isolation par organisation** : la proposition est rendue et lue dans l'organisation de l'appelant ; une autre organisation ne
   la lit pas (port, 1246) ; le module ne garde aucun état entre deux appels.
9. **Déterminisme** : mêmes entrées ⇒ même note, mêmes phrases ; aucune horloge.

## Décisions retenues par défaut (contestables)

- **D-1273-1** — **Module propre, fiche fabriquée** : `src/modules/ia/sante-dossier/` (règles pures, service, fiche, module) ;
  `ficheSanteDuDossier()` rend la fiche que 1248 inscrira ; `capacites/**`, `capacitesServies` et les packs ne sont pas touchés ;
  `ia.module.ts` ne reçoit que l'import du module (une ligne, ⚠ Commun).
- **D-1273-2** — **Le barème est un fichier daté** : `referentiels/bareme-sante-dossier-togo.json` (de `prospera-stories`), copié à
  l'octet dans `src/vendor/sante-dossier/` avec `ORIGINE.json`. Ni poids, ni seuil, ni phrase dans le code.
- **D-1273-3** — **Les chiffres sont des données de l'appelant** : la règle est pure et synchrone (AD-26) ; l'appelant (la
  passerelle de l'écran) agrège les cinq variables à partir de leurs services et les met dans la demande. L'IA ne lit rien chez
  `fiscal-service`, `document-service` ni `comptabilite-service`, et ne recalcule pas le verdict de la trésorerie (1252).
- **D-1273-4** — **Identité `dossier/sante@1`**, famille `score-tiers`, module consommateur proposé `comptabilite` (qui détient
  trois des cinq sources et figure déjà au pack cabinet) : à confirmer par B à l'inscription (→ B).
- **D-1273-5** — **`touchePersonne` absent** : le sujet du score est un dossier (une entreprise cliente du cabinet), les cinq
  variables sont des faits de tenue du dossier, aucune ne porte sur le dirigeant, le score ne se montre qu'au cabinet (D-182-6) et
  ne décide de rien. Si le PO y voit un score « sur une personne » (entreprise individuelle), la bascule est une ligne
  (`touchePersonne: true` + revue juridique datée) : Q-PO-1273-1.
- **D-1273-6** — **Sans note = `rienAProposer(motif)`** (1248, D-1248-6), pas une proposition vide : l'écran dit « pas de score »
  et la raison ; rien n'est stocké ni publié.
- **D-1273-7** — **Note ramenée à cent sur les variables évaluées** (et non zéro pour les manquantes) : un dossier dont une seule
  variable manque n'est pas puni ; la couverture est dite (`evaluees` / `variables`). Minimum de trois variables évaluées.
- **D-1273-8** — **Entiers seulement** : montants et comptes en entiers (`BigInt` pour la part en montant) ; pour cent entier arrondi
  **par excès** pour dire le palier sans jamais afficher « 0 % » quand il y a un défaut.
- **D-1273-9** — **Explication par la règle** : le contrat n'admet qu'une clé d'`explication` (`regleAppliquee` pour l'origine
  `REGLE`) ; le détail point par point est dans `contenu.variables[]` (et non dans `facteurs[]`, réservés au modèle). Un modèle
  futur rendra `facteurs[]` sous le même contenu (FR-93).
- **D-1273-10** — **Pas de suivi d'équité dans cette story** : le module ne garde rien ; le suivi d'équité (FR-94) mesure les
  propositions rendues et décidées, il vit avec la boucle locale et la mesure (EPIC-256). Les cinq variables ne portent sur aucune
  caractéristique d'une personne.
- **D-1273-11** — **Pas de route** : l'écran passe par le port, comme toute capacité (D-1249-9).

## Questions au PO (avec leur défaut)

- **Q-PO-1273-1** — Le score de santé d'un dossier est-il un « score sur une personne » qui exige la revue juridique de 1247 ?
  **Défaut** : non (D-1273-5) ; si oui, la capacité n'est servie qu'avec sa revue datée.
- **Q-PO-1273-2** — Qui relit le barème (poids égaux, seuils, minimum de trois variables) avant qu'un cabinet s'y fie ? **Défaut** :
  un expert-comptable ; le fichier reste une amorce et la version est dite à l'écran.
- **Q-PO-1273-3** — Le score se montre-t-il un jour au dirigeant ? **Défaut** : non (D-182-6) ; rien dans ce service ne le lui
  montre, l'écran le garde au cabinet.
- **Q-PO-1273-4** — Les poids restent-ils égaux (20 points chacune) ? **Défaut** : oui (maquette validée) ; changer un poids =
  une version du barème.

## Demandes

- **→ B (1248)** : après la fusion de 1273, ajouter à `packs/cabinet.pack.json` la ligne `{ "capacite": "dossier/sante@1", "module":
  "comptabilite", "statut": "EN_SERVICE", "libelle": "Score de santé du dossier client", "depuis": "<date de fusion>" }` et
  inscrire `ficheSanteDuDossier(service)` au catalogue ; le service s'obtient par injection (`ServiceSanteDossier`,
  `ModuleSanteDossier`). Clause C11 du manifeste du module consommateur : à ajouter par le groupe qui le tient (C).
- **→ A (FE-182)** : voir « Pour A ».
- **→ A, C (appelant)** : l'agrégation des cinq variables (échéances 12 mois, pièces par mois, comptes 411 par ancienneté,
  rapprochement) est faite par l'appelant ; le détail des champs est ci-dessus.

## Rempart : P6

Le score aide le cabinet à voir où regarder en premier ; il ne ferme aucun rempart seul (la trésorerie à 13 semaines et les
dossiers fragiles sont 1252).

## Hors périmètre

L'écran (FE-182, A) ; l'agrégation des cinq variables à partir de leurs services (l'appelant) ; la prévision de trésorerie et son
verdict (1252) ; un modèle statistique (sous le même contrat, plus tard) ; le suivi d'équité (EPIC-256) ; tout refus, blocage,
prix ou honoraires fondé sur le score (interdit par construction) ; la route et le catalogue (1248).

## Fusion après 1248

La PR de code est sur `dev`, en `code`, **non fusionnée** : à rebaser sur `dev` après 1248 (garde `IA_NOT_ENTITLED`). Le module est
inerte tant que le catalogue ne l'inscrit pas. `ia.module.ts` reçoit `imports: [ModuleSanteDossier]` : conflit trivial possible
avec la PR #13 (1254, même ligne).

## Livraison (poste 2, 18/12)

- **PR** : prospera-ia-service **#19** (`MNV-1273`, tête `126e5f3`, base `dev`, **non fusionnée**). Fiche, barème et annonce : stories #1584.
- **Prouvé sans Docker** : eslint 0, tsc 0, build (barème dans `dist/vendor/`), balayage 52/52, jest complet 23 suites passées / 2 sautées, 470 verts / 74 sautés
  (dont 89 de 1273) ; **mutations 25/25 tuées** (variable ou champ hors liste ignorés, minimum de variables évaluées, note non ramenée sur les évaluées, pour cent
  tronqué, seuils inclus / exclus, points perdus, ancienneté, défaut > total, total nul, hors champ, raison sans ses nombres, verdict inconnu pris pour le pire,
  source d'une variable non évaluée, version du barème, confiance, effet et catégorie de la fiche, empreinte, poids, chiffre dans une raison, points croissants) ;
  la capacité passe par le port (proposition conforme au contrat, `RIEN_A_PROPOSER` avec motif, champ non déclaré refusé, isolation par organisation).
- **Reste à prouver sur le poste 1** : `docker compose up` (câblage de `ModuleSanteDossier`), `test/mongo`, `test/pile`, suites Kafka (Node 24), inscription de
  `ficheSanteDuDossier(service)` et ligne `dossier/sante@1` au pack cabinet après 1248 (module consommateur à confirmer, D-1273-4), clause C11 (C), rebase sur `dev`.
- **Écarts** : le barème est une amorce (Q-PO-1273-2) ; pas de suivi d'équité dans cette story (D-1273-10) ; l'agrégation des cinq variables reste à l'appelant.
- **→ A (FE-182)** : lire `contenu.note`, `contenu.variables[]` (`points`, `max`, `raison`, `valeur`, `source`, `statut`, `motifNonEvaluee`), `contenu.versionBareme`
  et `contenu.avertissement` ; pour un dossier sans score, l'état `RIEN_A_PROPOSER` et son `motif` (`CODE : raison`) ; types générés depuis l'OpenAPI du port.

## Intégration par le poste 1 (2026-12-22 → 2026-12-24)

- **PR** : ia-service **#45** (dev `8b12b24`, remplace #38 et #19). Historique : **#38** (brouillon, branche `MNV-1273-integ`), qui remplacera #19 du poste 2 ; commit d'origine gardé
  (`126e5f3` rejoué en `46afc7b`) et un commit d'intégration (`fec401a`). Empilée sur MNV-at (#37) et l'intégration de 1272
  (sauvegarde `14a5e3e`) : rebase sur `dev` après leurs fusions, au moment de la passe. Plateforme **#71** (dev `268f9ff`, étiquette
  `contrats-ia-v13`, pack cabinet 2026.8), annoncée avant la fusion (stories #1705).
- **Câblage** : conflit `ia.module.ts` résolu en passant par `capacites-fabriquees.ts` (ligne `ModuleSanteDossier`,
  `ServiceSanteDossier`, `ficheSanteDuDossier`) ; `ia.module.ts` inchangé. Pack cabinet 2026.8 : `dossier/sante@1`, module
  `comptabilite` (**D-1273-4 confirmé**), **`BIENTOT` jusqu'à la clause C11** de ce module (→ C) ; copies épinglées `contrats-ia-v13`.
  Tests suivis : catalogue (pack 2026.8, ligne BIENTOT), démarrage (fiche servie par le catalogue), port (ligne du pack réel :
  `CAPACITE_BIENTOT`, rien de stocké ; `DOSSIER_REQUIS`), suite de contrat (pack 2026.8).
- **D-1273-12 — Portée `DOSSIER`** (correctif de 1248, arbitrage du 17/12 point 12, toute fiche la déclare) : une note est celle d'un
  dossier client ; sans `dossierId`, `422 DOSSIER_REQUIS` ; seuls les affectés du dossier la demandent et la lisent. Écart nommé :
  la règle ne voit pas le `dossierId` de la demande, `contenu.dossier.id` est repris tel que l'appelant le donne (l'appelant met le
  même identifiant ; un contrôle croisé demanderait que le port passe `dossierId` à la règle, hors de cette story).
- **D-1273-13 — Finalité C11 proposée `sante-dossier`** (et non `sante`, le code de la capacité) : « santé » seul se confondrait avec
  la santé des personnes (1247, `classification-sante`) ; demande « → C » du 22/12.
- **Preuves sans Docker** (Node 24.24.0, SHA `fec401a`) : lint 0, typecheck 0, build 0 (barème dans `dist/vendor/sante-dossier/`) ;
  jest ciblé : `sante-dossier` 91/91 (89 du poste 2 + 2) ; jest complet **991 réussis, 80 sautés, 0 échec** (35 suites, 3 sautées :
  Mongo, pile, Kafka) ; mutations de l'intégration **4/4 tuées** (portée `ORGANISATION`, ligne retirée du registre, module du pack
  changé, ligne du pack `EN_SERVICE`) ; plateforme : typecheck 0, 991/991.
- **Clause C11 servie par C (22/12)** : `comptabilite` 0.29.0 (prospera-stories #1707, main `9d29c9e`, finalité `sante-dossier`,
  D-1273-13 retenu). Plateforme **#72** (dev `3b28be0`, étiquette `contrats-ia-v14`, pack cabinet 2026.9) : `dossier/sante@1`
  **`EN_SERVICE`** depuis le 2026-12-22 ; le test « bientôt daté » de la plateforme cherche la ligne BIENTOT (et non l'indice 12).
  Catalogue **#157** (dev `6827d6f`) : recopie de `comptabilite` 0.29.0 (`copies.json`, `comptabilite` seul ; jest manifeste 126/126). ia #38 : copies v14 et `comptabilite` 0.29.0
  (`c1879b1`) ; la capacité est servie par le pack réel (test sans ligne simulée) ; la clause C11 croise la ligne EN_SERVICE.
  Collision : 1269 avait annoncé `contrats-ia-v14` 4 minutes avant l'étiquette ; 1269 passe en v15 (stories #1709).
  Preuves (Node 24, `c1879b1`) : jest complet **991 réussis, 80 sautés, 0 échec** ; copies comparées aux sources (`codes.spec`,
  voisins `9d29c9e` et `contrats-ia-v14`) 18/18 ; lint 0, typecheck 0 ; plateforme typecheck 0, 990/991 puis le test corrigé 28/28.
- **Rebase du 23/12** : « at » et 1272 fusionnées (dev `7aa2e7b`) ; branche neuve `MNV-1273-integ2`, ia **#45** (brouillon) remplace #38 et
  #19 ; l'écart avec l'ancienne tête `c1879b1` est exactement celui de `dev` (diff identique). Ajouts, essais seulement : `dossier/sante@1`
  prouvée par HTTP dans la suite de contrat (note, `RIEN_A_PROPOSER`, `DOSSIER_REQUIS`, en ligne et en local), donc aussi contre les
  conteneurs ; les essais nomment le même dossier que `dossierId`.
- **Arbitrages du PO du 22/12 (points 17 à 21)** : D-1273-12 et les défauts des Q-PO-1273-1 à 4 confirmés. Ajout du point 17 (refuser un
  `dossier.id` autre que `dossierId` avant de servir la capacité à un cabinet) : porté par ia #42, fusionnée après ; **pas de livraison
  à un cabinet avant #42**.
- **Passe Docker de B (24/12, SHA `e5a3a0e`)** : image `verification` 993 réussis, 0 échec ; pile en ligne et locale saine, `/health` lu en entier (Mongo et Kafka « up »), aucun port publié en local ; contrat HTTP 35/35 sur les deux profils ; vrai Mongo et vrai Kafka 76 réussis, 0 échec, 5 sautés (suites du modèle de langage, sans objet ici).
