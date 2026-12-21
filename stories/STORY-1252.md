# STORY-1252 : La trésorerie à 13 semaines et les dossiers fragiles — chaque semaine reliée à ses flux, chaque raison à sa règle

Status: done (2026-12-21, ia-service #33, dev `36699a3`) — **poste 2** (règle §1.11) ; lot 9 de B, n° 9 (`coordination/PLAN-LOT-9-2026-12-08.md`
§4.2, ligne 9), reprise par le poste 2 (décision de l'utilisateur du 19/12). Sera marquée `code` (PR non fusionnée, base
`dev`) et intégrée par le poste 1.

**Épic :** EPIC-251 (« les capacités de langage et de calcul : prévoir… ») · FR-105 (la prévision de trésorerie est une règle
versionnée), FR-107 (la prévision ne calcule aucun chiffre officiel), FR-120 (toute proposition s'explique, la règle fait foi)
· spines AD-6, AD-7, AD-15, AD-26 de l'IA commune.
**Rempart :** **P6, le mode crise** du portefeuille (« rien ne s'arrête », plan du lot 9 §2.3), avec 1253.
**Dépôt :** `prospera-ia-service` (module propre `src/modules/ia/tresorerie/`, copie épinglée du fichier daté dans
`src/vendor/tresorerie/`). **Points :** 8 · **Dépend de :** STORY-1246, 1247, 1248 (fusionnées).
**Attendue par :** FE-182 (A, la veille du portefeuille : onglets « Trésorerie à 13 semaines » et « Dossiers fragiles »),
FE-181 (file « à valider » : « les capacités qui alimentent la file : 1250, 1251, 1252… »), STORY-1273 (la variable `treso`
du score de santé), STORY-1253 (l'impact d'une mesure s'appuie sur cette prévision).
**Sources :** `coordination/PLAN-LOT-9-2026-12-08.md` (l. 118, l. 262, §2.3, §4) ; `epics-ia-commune-2026-11-13.md`
(EPIC-251, FR-105, FR-107) ; `coordination/analyse-ia-maquette-2026-12-17.md` (l. 155 : « règles T-01 → T-03, puis stat. » ;
l. 212 : saisonnalité et délais de paiement = plus tard) ; `frontend-stories/FE-182.md` (l'écran qui la lira) ;
`prototypes/exemples/generer-lot9-a.py` (la forme que la maquette montre : règles T-01, T-02, T-03, C-05, S-01, verdict
*sain / à surveiller / fragile*, dossiers sans prévision) ; `stories/STORY-1273.md` (le score lit le verdict d'ici) ;
`stories/STORY-1251.md` et `STORY-1250.md` (patrons : règle pure + service + fiche fabriquée + fichier daté épinglé,
`rienAProposer`).

---

## Pourquoi

En temps de crise (retard de paiement des clients, fêtes, fiscalité qui change), le cabinet doit voir **quels dossiers de son
portefeuille vont manquer de trésorerie, et quand**, avant que le dirigeant ne l'appelle. Aujourd'hui rien ne le prévoit
(analyse du 17/12, l. 155 : « rien d'outillé »). L'IA calcule, pour chaque dossier, la **trésorerie semaine par semaine sur
13 semaines**, dit **la semaine la plus basse** et **la semaine où elle passe sous zéro**, et classe le dossier *sain / à surveiller /
fragile* par des **critères en liste fermée**, chacun avec sa règle (T-02, T-03, C-05, S-01) et les données qui l'ont déclenché.
Règle N0 d'un fichier daté, **aucun modèle de langage**, **jamais bloquante** : c'est une information pour le cabinet, pas un verdict
sur le client, et aucun prix n'en découle.

## Ce qui existait déjà (relu avant la fiche)

- La trésorerie **mensuelle** et les aides à la décision du cabinet (FE-157, FE-140) : ce sont des écrans et des lectures
  de `comptabilite-service` / `bilan-service` ; il n'existe **aucune prévision à la semaine** ni aucune lecture de portefeuille.
  `balance-service` et `bilan-service` servent des soldes de comptes, pas des flux hebdomadaires ; les échéances fiscales et
  sociales viennent de `fiscal-service` (déclarations à venir), la paie de `paie`, les factures ouvertes de la compta.
  **Cette capacité ne lit aucun de ces services** (D-1252-3) : l'appelant (la passerelle de l'écran) met les relevés et les
  échéances dans la demande, comme 1251 pour le rapport de balance.
- Le port unique (1246) rend une proposition conforme au contrat : `explication` ne porte qu'**une** clé (`regleAppliquee`
  pour l'origine `REGLE`) ; niveau `ANALYSE` sans source ⇒ `NON_SOURCEE` ; une règle peut rendre `rienAProposer(motif)` ⇒ état
  `RIEN_A_PROPOSER` avec `motif`, rien de stocké (1248). 1247 : `effets: []` + `NON_ENGAGEANT` ⇒ jamais engageante. AD-26 :
  tout nombre rendu se retrouve dans les entrées ou le calcul de la règle.
- **STORY-1273** (score de santé, #19) a une variable `treso` qui attend « le verdict de 1252 » ; la variable `creances`
  (créances de plus de 90 jours) recoupe le critère **C-05** d'ici : **la donnée est la même, la question diffère** (1273 donne des
  points sur cinq variables fixes, 1252 dit *pourquoi un dossier est fragile*). Aucune des deux ne recalcule l'autre ; chacune
  reçoit sa donnée de l'appelant. Dit ici pour qu'un écran ne montre pas deux chiffres différents : l'appelant fournit
  **les mêmes** créances aux deux.
- `comptabilite` est le module consommateur du pack cabinet le plus proche (comme 1273) ; la ligne du pack est à B (1248).

## Contrat annoncé avant le code (« ⚠ Contrats » du journal de B, 19/12)

**Aucun contrat de plateforme, aucune route, aucun fait Kafka, aucun manifeste, aucun code neuf** (`codes-ia.json` reste v4/v5/v6,
`contrats-ia-v6`). La capacité est **`cabinet/tresorerie-13-semaines@1`** (le nom que la maquette montre ; famille `prevision`,
origine `REGLE`, niveau `ANALYSE`, maturité `N0`, `NON_ENGAGEANT`, `effets: []`, droit `ia:capacite:consulter`). Elle passe par
le **port unique** quand 1248 l'inscrira ; rien n'est servi avant.

- **Entrée** (`donnees`, **un** champ déclaré : `dossiers`, de 1 à 100) : chaque dossier est
  `{ id, nature (ENTREPRISE | ASSOCIATION | SFD), tresorerie?, chargesFixesMensuelles?, creancesClients?, ventes? }` :
  - `tresorerie` : `{ debut (un lundi, AAAA-MM-JJ), soldeDeDepart: { montant, source: { type, ref } } | null,
    historique: [{ lundi, encaissements, decaissements, source: { type, ref } }], echeances: [{ id, date, nature, montant,
    source: { type, ref } }] }`. `nature` d'une échéance : liste fermée du fichier (`FACTURE_CLIENT` encaissement ; `FACTURE_FOURNISSEUR`,
    `PAIE`, `CNSS`, `TVA`, `IMPOT`, `LOYER`, `EMPRUNT` décaissements : le sens se déduit de la nature, jamais de l'appelant).
    Les montants sont des **francs entiers** ; une semaine d'historique est un lundi **avant** `debut`.
  - `chargesFixesMensuelles` : franc entier ou `null` ; `creancesClients` : `{ total, plusDe90Jours, source }` (francs entiers) ;
    `ventes` : `{ mois (AAAA-MM), montant, montantAnneePrecedente, source }` (le même mois, un an avant) ; la `source`
    `{ type, ref }` est exigée (chaque raison cite la donnée qui l'a déclenchée).
  - **Toute clé de plus** (à la demande, au dossier, à un bloc, à une ligne), en particulier **un critère** (`criteres`, `verdict`,
    `seuil`), ⇒ **aucune prévision**, motif `ENTREE_HORS_LISTE`. Une valeur hors règle (date qui n'est pas un lundi, montant non
    entier ou négatif, nature inconnue, `id` en double, `plusDe90Jours` > `total`…) ⇒ `ENTREE_ILLISIBLE`, avec le dossier et le champ.
- **Sortie** (`contenu`) : `regle` (`tresorerie-13-semaines@0`), `versionRegle` (date du fichier), `statutRegle` (« AMORCE »),
  `avertissement`, `portee: "INFORMATION"`, `synthese` `{ dossiers, prevus, sansPrevision, horsChamp, fragiles, aSurveiller,
  sains, nonEvalues }`, `dossiers[]` — triés **fragiles d'abord** (puis à surveiller, sains, non évalués), les fragiles par semaine
  de passage sous zéro, puis par `id` : chacun
  `{ dossierId, nature, etat (PREVU | SANS_PREVISION | HORS_CHAMP), motif? { code, phrase, action, n?, minimum? },
  verdict (FRAGILE | A_SURVEILLER | SAIN | NON_EVALUE), verdictLibelle, prevision?, raisons[], nonEvalues[], pistes[] }` ;
  `fragiles[]` (les dossiers `FRAGILE` et `A_SURVEILLER` seuls, avec leurs raisons : **les sains ne sont pas listés**).
  - `prevision` : `{ regle { code: "T-01", libelle, version }, debut, soldeDeDepart, habituel { semainesRetenues,
    encaissements, decaissements, sources[] }, semaines[13] { rang, lundi, encaissements, decaissements, solde, flux[] }, plusBas
    { rang, lundi, solde }, sousZero { rang, lundi } | null, horsFenetre[] { id, date, motif, phrase } }`. Un **flux** :
    `{ type: HABITUEL | ECHEANCE, sens, nature?, libelle, echeanceId?, montant, source | sources[] }` : **chaque semaine se
    retrouve dans ses flux** (encaissements = somme des flux d'encaissement, solde = solde d'avant + encaissements − décaissements)
    et **chaque flux dans sa source**.
  - `raisons[]` : `{ code (T-02 | T-03 | C-05 | S-01), niveau, famille, phrase, regle { code, libelle, version }, valeurs, sources[] }`.
    `nonEvalues[]` : `{ code, motif, phrase }` (un critère dont la donnée manque ou dont la base est nulle : **jamais un zéro**).
  - `explication.regleAppliquee` = « Règle » + code `tresorerie-13-semaines` ; `sources[]` de la proposition = un
    `{ type: "tresorerie-13-semaines", ref: "<dossier.id>", extrait }` par dossier ; `confiance` : 1 si aucun critère n'est « non évalué »,
    0,7 sinon.
- **Sans proposition** : `rienAProposer("<CODE> : <raison>")` ⇒ état `RIEN_A_PROPOSER` avec `motif` : `ENTREE_HORS_LISTE`, `ENTREE_ILLISIBLE`,
  `AUCUN_DOSSIER`, `AUCUN_DOSSIER_EVALUABLE` (ni prévision, ni critère évalué pour aucun dossier : les motifs de chacun sont dits).
- **Le verdict** (`SAIN | A_SURVEILLER | FRAGILE`, la même liste que 1273 attend) se déduit **des seuls critères déclenchés** :
  `FRAGILE` si l'un est de niveau FRAGILE, `A_SURVEILLER` si l'un est de niveau A_SURVEILLER, `SAIN` si tous sont évalués et aucun
  déclenché, **`NON_EVALUE`** sinon : jamais un « sain » par défaut.
- **Pour A (FE-182, onglets « Trésorerie à 13 semaines » et « Dossiers fragiles »)** : le tableau lit `dossiers[]` (aujourd'hui
  `prevision.soldeDeDepart`, plus bas `prevision.plusBas`, sous zéro `prevision.sousZero`, `verdictLibelle`) ; les dossiers sans prévision
  disent leur `motif.phrase` (« 4 semaines de relevés seulement : la prévision en demande 8 au moins », « SFD : ne s'applique pas ») ;
  « Voir les 13 semaines » lit `prevision.semaines[]` (barres = `solde` servi, jamais recalculé) ; les raisons portent leur règle
  (`raisons[].regle.code`) ; la provenance est `prevision.regle`, `versionRegle` et `provenance.dateCalcul` de la proposition ;
  l'onglet « Dossiers fragiles » lit `fragiles[]`. **Aucun geste d'écriture** : les `pistes` sont des textes (la mission « Plan de trésorerie
  et alerte » de FE-144 s'ouvre depuis l'écran, sans prix : D-182-3).

## Le fichier daté (amorce : `referentiels/tresorerie-13-semaines-togo.json`, `tresorerie-13-semaines@0`, 2026-12-19)

Il porte : les paramètres (13 semaines ; historique de 8 à 12 semaines ; limites de taille), les **natures d'échéance** et leur sens, les
natures de dossier (SFD hors champ), la liste fermée des **critères** (`T-02` sous zéro : FRAGILE ; `T-03` plus bas niveau sous un mois
de charges fixes : À SURVEILLER ; `C-05` créances de plus de 90 jours à partir de 25 % des créances ouvertes : À SURVEILLER ; `S-01`
baisse des ventes d'au moins 30 % sur le même mois de l'an passé : À SURVEILLER), chacun avec sa règle, sa phrase à variables, sa piste et
ses seuils, les motifs « non évalué », « sans prévision », « hors champ », « hors fenêtre » et « sans proposition ». **Aucun chiffre dans
un texte** : un nombre vient de l'entrée, d'un paramètre du fichier ou du calcul de la règle. **Les seuils sont une amorce** à relire
par un expert-comptable (Q-PO-1252-1). Le code ne porte ni phrase, ni seuil, ni code de critère connu du fichier seul : le fichier est
copié à l'octet dans `src/vendor/tresorerie/` avec `ORIGINE.json`, son empreinte est vérifiée au démarrage (`REFERENTIEL_ALTERE`).

## Ce qui doit être vrai à la fin

1. **Chaque semaine est reliée à ses flux et à leurs sources** : les 13 semaines sont calculées, chacune porte la liste de ses flux (le
   flux habituel et les échéances de la semaine), chaque flux sa source ; encaissements, décaissements et solde de la semaine se
   retrouvent en additionnant ses flux ; une échéance hors des 13 semaines n'est pas comptée et est **dite** (`horsFenetre`).
2. **Donnée manquante = « non évaluée », jamais zéro** : sans bloc `tresorerie`, sans solde de départ ou avec moins de semaines de relevés
   que le minimum du fichier, le dossier n'a **pas de prévision** et le dit en phrase (jamais un solde ou un plus bas inventé) ; un critère
   dont la donnée manque est `nonEvalue` avec son motif ; un dossier sans critère déclenché mais avec un critère non évalué est
   `NON_EVALUE`, pas `SAIN`.
3. **Critères en liste fermée et versionnée** : seuls les critères du fichier existent ; l'entrée ne peut ni en ajouter ni changer un seuil
   (`ENTREE_HORS_LISTE`) ; un fichier qui ajoute, retire ou ne sait pas évaluer un critère est refusé au chargement ; chaque raison dit sa
   règle (code, libellé, version du fichier) et les données qui l'ont déclenchée.
4. **Les seuils sont ceux du fichier daté** : un seuil modifié change le verdict, une valeur juste en dessous ne déclenche pas.
5. **Jamais bloquant** : `effets: []`, `NON_ENGAGEANT`, `portee: "INFORMATION"` ; aucun écrit, aucun client réseau, ni Kafka, ni base dans
   le module ; aucune route ; aucun prix ni honoraire n'en découle.
6. **Aucun nombre inventé (AD-26)** : tout nombre rendu est une entrée, un paramètre du fichier ou le résultat d'un calcul de la règle
   (somme, moyenne arrondie au franc, pourcentage arrondi vers le bas) ; aucun texte du fichier ne porte de chiffre.
7. **Isolation par organisation** : la proposition est rendue et lue dans l'organisation de l'appelant (port, 1246) ; le module ne
   garde aucun état entre deux appels.
8. **Déterminisme** : mêmes entrées ⇒ mêmes semaines, mêmes phrases, même ordre ; aucune horloge, aucun hasard.
9. **Rien sans donnée** : aucune donnée évaluable pour aucun dossier ⇒ `RIEN_A_PROPOSER` avec son motif, rien de stocké.

## Décisions retenues par défaut (contestables)

- **D-1252-1** — **Module propre, fiche fabriquée** : `src/modules/ia/tresorerie/` (règles pures, service, fiche, module) ;
  `ficheTresorerie13Semaines(service)` rend la fiche que 1248 inscrira. `capacites/**`, `capacitesServies` et les packs ne sont pas
  touchés ; `ia.module.ts` ne reçoit que `imports: [ModuleTresorerie]` (⚠ Commun : même ligne que #13, #19, #20, #21).
- **D-1252-2** — **Une demande = un ou plusieurs dossiers** : l'écran du portefeuille envoie tous ses dossiers (tableau et onglet
  « Dossiers fragiles » viennent du même calcul) ; la file à valider (FE-181) peut n'en envoyer qu'un. Même forme de sortie.
- **D-1252-3** — **L'IA ne lit rien** : relevés, échéances, créances et ventes sont des **données de l'appelant** (comme le rapport
  de balance de 1251) ; aucun client HTTP vers `comptabilite-service`, `fiscal-service` ou `paie`. La règle est pure et synchrone.
- **D-1252-4** — **Le flux habituel est la moyenne arrondie des semaines de relevés** (au plus 12, les plus récentes ; au moins 8),
  encaissements et décaissements à part ; les échéances connues s'y ajoutent à leur semaine. Pas de saisonnalité ni de délai de
  paiement observé : c'est la règle « stat. » de l'analyse du 17/12, **plus tard**, sous le même contrat.
- **D-1252-5** — **Pas de double compte, côté appelant** : l'historique ne doit pas contenir ce que l'appelant liste en échéances. La règle
  ne peut pas le vérifier ; le fichier et la fiche le disent (Q-PO-1252-2).
- **D-1252-6** — **Le verdict `NON_EVALUE` existe** (en plus des trois que 1273 attend) : un dossier sans critère déclenché dont un critère
  n'est pas évalué n'est pas « sain ». 1273 le reçoit comme **variable absente** (donnée manquante), jamais comme `SAIN`.
- **D-1252-7** — **Quatre critères amorcés** (T-02, T-03, C-05, S-01 : ceux que la maquette montre), seuils du fichier. C-05 et S-01 ne
  dépendent pas de la prévision : un dossier sans prévision peut être `A_SURVEILLER` par eux.
- **D-1252-8** — **SFD hors champ** : `nature: SFD` ⇒ `HORS_CHAMP`, phrase du fichier, aucun verdict (la maquette : « ne s'applique pas à ce
  référentiel ») ; les associations sont évaluées comme les entreprises.
- **D-1252-9** — **Une échéance hors fenêtre n'est ni comptée ni perdue** : elle est listée avec son motif (avant le début, après la 13e semaine).
- **D-1252-10** — **Identité `cabinet/tresorerie-13-semaines@1`**, famille `prevision`, module consommateur `comptabilite` (comme 1273) ;
  à confirmer par B à l'inscription.
- **D-1252-11** — **Pas de route, pas de modèle de langage** : l'écran passe par le port ; une rédaction plus fluide viendrait avec 1272
  sous la même forme `contenu.redaction`, si le PO la veut.
- **D-1252-12** — **`prevoirDossier` est exportée** : la règle du calcul d'un dossier est utilisable par 1253 (« Ce que 1253 doit savoir »).

## Questions au PO (avec leur défaut)

- **Q-PO-1252-1** — Qui relit les seuils (un mois de charges fixes, 25 % de créances de plus de 90 jours, 30 % de baisse des ventes) et les
  phrases avant qu'un cabinet les montre ? **Défaut** : un expert-comptable ; le fichier reste une amorce, sa version est dite dans
  chaque résultat.
- **Q-PO-1252-2** — Qui prépare l'historique « net des échéances » (sans double compte) : la passerelle de l'écran, ou une lecture de
  `comptabilite-service` à ajouter ? **Défaut** : la passerelle ; aucune lecture ajoutée ici (D-1252-3, D-1252-5).
- **Q-PO-1252-3** — La prévision doit-elle un jour tenir compte de la saisonnalité et du délai de paiement réel de chaque client ?
  **Défaut** : plus tard, sous le même contrat (D-1252-4).
- **Q-PO-1252-4** — Un lien « proposer la mission Plan de trésorerie et alerte » dans la raison d'un dossier fragile ? **Défaut** : non, c'est
  FE-182 qui ouvre le catalogue des missions (FE-144) ; ici, une piste en texte, aucun prix.

## Demandes

- **→ B (1248)** : après la fusion de 1252, ajouter à `packs/cabinet.pack.json` la ligne `{ "capacite": "cabinet/tresorerie-13-semaines@1",
  "module": "comptabilite", "statut": "EN_SERVICE", "libelle": "Trésorerie à 13 semaines et dossiers fragiles", "depuis": "<date de
  fusion>" }` et inscrire `ficheTresorerie13Semaines(service)` au catalogue ; le service s'obtient par injection (`ServiceTresorerie`,
  `ModuleTresorerie`). **Clause C11** du manifeste du module `comptabilite` : à ajouter par le groupe qui le tient (C).
- **→ A (FE-182)** : voir « Pour A ».
- **→ 1273 (score de santé)** : alimenter la variable `treso` avec `dossiers[].verdict` quand il vaut `SAIN`, `A_SURVEILLER` ou `FRAGILE` ; la
  laisser **absente** pour `NON_EVALUE` et pour `SANS_PREVISION`/`HORS_CHAMP`.
- **→ C** : aucune route nouvelle ; l'appelant lit les relevés et les échéances et les met dans `donnees.dossiers`.

## Ce que 1253 doit savoir (impact d'une mesure sur le portefeuille, courrier prêt)

- **L'impact d'une mesure sur la trésorerie se mesure avec la même règle** : 1253 peut importer `ModuleTresorerie` et appeler
  `ServiceTresorerie.prevoirDossier(...)` deux fois, avec les échéances **d'avant** et **d'après** la mesure (par exemple l'acompte
  d'IS de nature `IMPOT` déplacé du 31/01 au 30/04), et comparer `prevision.plusBas` et `prevision.sousZero` : ce sont les nombres qui
  disent ce que la mesure change, sans que 1253 refasse un calcul de semaines.
- **Ce que 1252 ne fait pas** : elle ne dit pas quels dossiers une mesure *concerne* (règle fiscale, 1253 et le paquet fiscal), ne
  rédige aucun courrier, ne lit aucune mesure. Elle ne connaît que des échéances qu'on lui donne.
- **Mêmes entrées, mêmes sorties** : `dossiers[]` à clés fermées, mêmes natures d'échéance (liste du fichier : une mesure sur la TVA
  ou la CNSS s'écrit avec `TVA` ou `CNSS`) ; un dossier `SANS_PREVISION` ou `HORS_CHAMP` n'a **pas** d'impact chiffrable sur la
  trésorerie : 1253 doit le dire « non évalué », pas « aucun impact ».
- **Un seul vocabulaire de verdict** (`FRAGILE`, `A_SURVEILLER`, `SAIN`, `NON_EVALUE`) pour que l'écran de la veille ne montre pas deux
  mots différents pour la même situation ; le courrier d'un dirigeant dont le dossier est fragile ne cite **pas** le verdict (information
  du cabinet, jamais du dirigeant ; D-182-6 pour le score).

## Rempart

**P6 (le mode crise) est à moitié fermé** par cette story : le cabinet voit les dossiers qui manqueront de trésorerie et pourquoi. L'autre
moitié est 1253 (quelle mesure, quel montant, quel courrier) et l'écran FE-182 (A).

## Hors périmètre

L'écran (FE-182, A) ; la lecture des relevés, factures, paie et déclarations (l'appelant) ; la liste des mesures et leur effet (1253) ; le
courrier au dirigeant (1253, 1272) ; la saisonnalité et le délai de paiement observé (plus tard) ; le score de santé (1273) ; un prix ou des
honoraires ; tout blocage, refus ou écriture.

## Fusion après 1248

La PR de code est sur `dev`, en `code`, **non fusionnée** : à rebaser sur `dev` après 1248 (garde `IA_NOT_ENTITLED`). Le module est inerte tant que
le catalogue ne l'inscrit pas. `ia.module.ts` reçoit `imports: [ModuleTresorerie]` : conflit trivial possible avec les PR #13, #19, #20 et #21,
même ligne.

## Livraison (poste 2, 19/12)

- **PR** : prospera-ia-service **#22** (`MNV-1252`, tête `e2ca2b3`, base `dev`, **non fusionnée**, à fusionner après 1248). Fiche, fichier daté et annonce : stories #1607 et #1609.
- **Prouvé sans Docker** : eslint 0, tsc 0, build (fichier dans `dist/vendor/tresorerie/`), jest complet 23 suites passées / 2 sautées, 432 verts / 74 sautés (51 de 1252), balayage 52/52 ; **mutations 57/57 tuées** sur l'assertion (semaine reliée à ses flux et sources, moyenne arrondie, douze semaines, échéance hors fenêtre, sens par la nature, plus bas, zéro non « sous zéro », seuils T-02/T-03/C-05/S-01 aux limites, pourcentage arrondi vers le bas, « sain par défaut », tri, entrées fermées, liste fermée des critères, donnée manquante non évaluée, SFD hors champ, confiance, portée, fiche engageante, empreinte, chiffre dans le fichier) ; la capacité passe par le port (proposition conforme, `RIEN_A_PROPOSER` avec motif, champ non déclaré refusé, isolation par organisation).
- **Reste à prouver sur le poste 1** : `docker compose up` (câblage de `ModuleTresorerie`), `test/mongo`, `test/pile`, suites Kafka (Node 24), lecture réelle des relevés, échéances, créances et ventes par la passerelle de l'écran, inscription de `ficheTresorerie13Semaines(service)` et ligne `cabinet/tresorerie-13-semaines@1` (module `comptabilite`) au pack cabinet après 1248, clause C11 du manifeste `comptabilite` (C), rebase sur `dev`.
- **Écarts** : la `source` des créances et des ventes est exigée (ajout à l'entrée annoncée) ; le fichier daté a dû écrire « treize semaines » en lettres dans la phrase hors champ (le chargeur refuse un chiffre dans un texte, #1609) ; seuils amorcés, à relire (Q-PO-1252-1) ; `npm ci` sur ce poste : `--ignore-scripts` (la compilation native de Kafka échoue sous Node 25).
- **→ A (FE-182)** : voir « Pour A » ; types générés depuis l'OpenAPI du port. **→ 1253** : voir « Ce que 1253 doit savoir ».

## Intégration par le poste 1 (2026-12-21)

- **PR** : ia-service #33 (dev `36699a3`), qui remplace la PR #22 du poste 2 (rebasée, commit d'origine gardé).
- **Inscription** : `cabinet/tresorerie-13-semaines@1` au montage et au pack cabinet, module `comptabilite`, **`BIENTOT` jusqu'à la clause C11** de ce module ; portée `ORGANISATION` (contrats-ia-v7).
- **Conséquence de la portée** : l'associé seul (`TENANT_ADMIN`) demande et lit la proposition ; un collaborateur reçoit `404`.
- La lecture réelle des relevés, échéances, créances et ventes se prouve avec l'appelant, à la clause C11.
- **Preuves** (sans CI GitHub ; une seule passe pour toute la pile, sommet `3f30cd8`) : étage `verification` vert (779 réussis, 76 sautés), contrat HTTP 30/30 contre les deux profils, MongoDB et décision Kafka de bout en bout 74 réussis (0 échec) ; ia-service #35 (dev `204646f`) passe aussi `PILE_KAFKA` à l'étape du contrat dans `ci.yml`.
