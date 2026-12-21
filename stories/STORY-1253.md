# STORY-1253 : L'impact d'une mesure sur le portefeuille, courrier prêt — la même règle avant et après, chaque phrase du courrier reliée à sa source

Status: done (2026-12-21, ia-service #34, dev `e7d2dbc`) — **poste 2** (règle §1.11) ; lot 9 de B, n° 10 (`coordination/PLAN-LOT-9-2026-12-08.md`
§4.2, ligne 10), reprise par le poste 2 (décision de l'utilisateur du 19/12). Sera marquée `code` (PR non fusionnée, base
`MNV-1252`) et intégrée par le poste 1 **après STORY-1252** (ia #22).

**Épic :** EPIC-251 (« les capacités de langage et de calcul : prévoir, rédiger… ») · FR-105 (la prévision est une règle versionnée),
FR-107 (aucun chiffre officiel calculé), FR-112 (un brouillon n'est jamais envoyé seul ; il dit s'il vient d'un gabarit), FR-120 (la
règle fait foi), FR-125 (une simulation n'entre dans aucun indicateur ni aucun état) · spines AD-6, AD-7, AD-15, AD-26 de l'IA commune.
**Rempart :** **P6, le mode crise** du portefeuille (« rien ne s'arrête », plan du lot 9 §2.3), avec 1252 : l'autre moitié.
**Dépôt :** `prospera-ia-service` (module propre `src/modules/ia/mesure/`, copie épinglée du fichier daté dans `src/vendor/mesure/`).
**Points :** 5 · **Dépend de :** STORY-1246, 1247, 1248 (fusionnées) et **STORY-1252** (`ServiceTresorerie.prevoirDossier`, ia #22 non
fusionnée : PR empilée sur elle).
**Attendue par :** FE-182 (A, onglet « Impact d'une mesure »), STORY-1272 (la rédaction sourcée reprend la forme du courrier).
**Sources :** `coordination/PLAN-LOT-9-2026-12-08.md` (l. 118, l. 263, §2.3, §4) ; `epics-ia-commune-2026-11-13.md` (EPIC-251, FR-112,
FR-125) ; `coordination/analyse-ia-maquette-2026-12-17.md` (l. 55, l. 167 : « signaler, expliquer, préparer le courrier », règles
puis classeur) ; `frontend-stories/FE-182.md` (onglet 3, D-182-4 : sans mesure publiée, « Aucune mesure publiée », sans exemple) ;
`prototypes/exemples/generer-lot9-a.py` (la forme que la maquette montre : mesure, concernés avec montant et dates d'avant / d'après,
non-concernés avec leur raison, courrier phrase par phrase avec sa source) ; `stories/STORY-1252.md` (« Ce que 1253 doit savoir »).

---

## Pourquoi

Une mesure publique tombe (report d'une échéance fiscale ou sociale) : le cabinet doit savoir **quels dossiers de son portefeuille
sont concernés, de combien, et ce que cela change pour leur trésorerie**, puis prévenir chaque dirigeant, sans passer une journée à
chercher dans les dossiers. L'IA le fait **dossier par dossier** : elle repère les échéances que la mesure déplace, **mesure la
trésorerie avec la règle de 1252 avant puis après** (le plus bas niveau prévu, le passage sous zéro), classe le portefeuille, et
prépare pour chaque dossier concerné un **brouillon de courrier** par gabarit fermé, **chaque phrase reliée à sa source** (la mesure,
l'échéance du dossier). Règle N0 d'un fichier daté, **aucun modèle de langage**, **jamais bloquante** : rien n'est envoyé, rien n'est
validé, aucun prix n'en découle.

## Ce qui existait déjà (relu avant la fiche)

- **STORY-1252** (ia #22) : `ServiceTresorerie.prevoirDossier(dossier)` rend, pour **un** dossier, `DossierRendu` (état `PREVU |
  SANS_PREVISION | HORS_CHAMP`, `prevision.plusBas`, `prevision.sousZero`, `verdict`) ou `sansExplication { code, raison }`. Mêmes
  entrées fermées (une clé de plus ⇒ `ENTREE_HORS_LISTE`), mêmes natures d'échéance (liste de son fichier daté). C'est **l'unique**
  calcul de semaines : 1253 ne le refait pas.
- **Le port unique** (1246) : `explication` ne porte qu'**une** clé (`regleAppliquee`) ; une règle peut rendre `rienAProposer(motif)` ⇒
  état `RIEN_A_PROPOSER` avec `motif`, rien de stocké (1248) ; `effets: []` + `NON_ENGAGEANT` ⇒ jamais engageante (1247). Un champ non
  déclaré dans la demande est refusé par le port (`ENTREE_NON_DECLAREE`).
- **STORY-1254** (ia #13, non fusionnée) fixe la forme d'un texte par gabarit : `contenu.redaction { texte, mode: 'GABARIT',
  versionGabarit, mention, motifRepli }` avec la mention de la passerelle (`MENTION_SANS_MODELE`). 1253 reprend cette forme **par courrier**.
- **FE-182 / la maquette** : l'onglet « Impact d'une mesure » montre une mesure (« exemple » dit à l'écran), le nombre de dossiers
  concernés et le montant total, par dossier le montant, la date d'avant et d'après, les non-concernés avec leur raison, un courrier prêt
  par dossier (chaque phrase avec sa source) et « Marquer relu ». D-182-4 : en production, sans mesure publiée, « Aucune mesure publiée ».
- **Aucune mesure n'existe aujourd'hui** dans le paquet fiscal ni dans aucun référentiel : la mesure de la maquette est un exemple
  fictif, qui ne doit **pas** devenir une donnée (aucune mesure inventée).

## Contrat annoncé avant le code (« ⚠ Contrats » du journal de B, 19/12)

**Aucun contrat de plateforme, aucune route, aucun fait Kafka, aucun manifeste, aucun code neuf** (`codes-ia.json` reste v4/v5/v6,
`contrats-ia-v6`). La capacité est **`cabinet/impact-mesure@1`** (famille `simulation`, origine `REGLE`, niveau `ANALYSE`, maturité `N0`,
`NON_ENGAGEANT`, `effets: []`, droit `ia:capacite:consulter`). Elle passe par le **port unique** quand 1248 l'inscrira ; rien n'est servi avant.

- **Entrée** (`donnees`, **deux** champs déclarés : `mesureId`, `dossiers` de 1 à 100) :
  - `mesureId` : l'identifiant d'une mesure de la **liste fermée** du fichier daté. **Une mesure ne se décrit pas dans la demande** : toute
    autre clé (`mesure`, `effet`, `date`, `montant`, `taux`, `nature`, `critere`…) ⇒ aucun impact, motif `ENTREE_HORS_LISTE` ; un
    identifiant qui n'est pas dans la liste ⇒ `MESURE_HORS_LISTE`.
  - `dossiers[]` : **exactement la forme de 1252** (`{ id, nature, tresorerie?, chargesFixesMensuelles?, creancesClients?, ventes? }`,
    avec `tresorerie.echeances[]` : `{ id, date, nature, montant, source }`). Le portefeuille est celui que la passerelle de l'écran envoie
    (comme 1252) ; **la capacité ne lit rien** (D-1253-3). Un dossier illisible ou une clé de trop ⇒ aucun impact (`ENTREE_ILLISIBLE`,
    `ENTREE_HORS_LISTE`) ; deux dossiers de même `id` ⇒ `ENTREE_ILLISIBLE`.
- **Sortie** (`contenu`) : `regle` (`impact-mesure@0`), `versionRegle`, `statutRegle`, `avertissement`, `portee: "INFORMATION"`,
  `simulation: true`, `mesure` `{ id, titre, publieLe, source { statut: OFFICIELLE | A_VALIDER, reference? }, effet { type:
  "REPORT_ECHEANCE", nature, natureLibelle, de, a }, regle }`, `synthese` `{ dossiers, concernes, nonConcernes, nonEvalues, montantTotal,
  sousZeroLeves, sousZeroSubsistants, sousZeroApparus, impactsNonEvalues }`, `dossiers[]` triés (**concernés d'abord**, par montant décroissant
  puis `id` ; puis non évalués ; puis non concernés) : chacun
  `{ dossierId, nature, etat (CONCERNE | NON_CONCERNE | NON_EVALUE), motif? { code, phrase, action }, echeances[] { id, nature,
  natureLibelle, montant, avant, apres, source }, montant, impact?, courrier? }`.
  - `impact` (dossier concerné) : `{ etat: "EVALUE", avant { plusBas, sousZero, verdict, verdictLibelle }, apres { … }, ecartPlusBas,
    sousZero { evolution (AUCUN | LEVE | REPOUSSE | AVANCE | INCHANGE | APPARAIT), phrase }, dansLaFenetre { avant, apres }, regle {
    code: "T-01", version } }` — `plusBas` et `sousZero` sont **ceux que `prevoirDossier` a rendus** (jamais recalculés ici) — ou
    `{ etat: "NON_EVALUE", motif { code, phrase, action } }` quand 1252 ne peut pas prévoir ce dossier (`SANS_PREVISION`, `HORS_CHAMP`) :
    **jamais « aucun impact »**. Une trésorerie qui ne bouge pas, **calculée**, se dit `INCHANGE` / `AUCUN` avec ses deux nombres égaux.
  - `courrier` (dossier concerné, y compris si son impact est non évalué : l'échéance, elle, est connue) : `{ etat: "A_RELIRE", phrases[]
    { type: "FORMULE" | "FAIT", texte, sources[] { type, ref, extrait? } }, texte, redaction { texte, mode: "GABARIT", versionGabarit, mention,
    motifRepli }, avertissement?, mention }`. **Une phrase `FAIT` a au moins une source** (la mesure, l'échéance du dossier : sa
    `source` d'entrée) ; une `FORMULE` (salutation, clôture) vient du fichier et n'affirme rien. **Le courrier ne cite ni verdict, ni plus
    bas niveau, ni passage sous zéro** : ce sont des informations du cabinet, jamais du dirigeant (D-182-6, 1252). Si la source de la mesure
    est `A_VALIDER`, le courrier le dit (phrase conditionnelle) et porte l'`avertissement` « ne pas envoyer avant de l'avoir vérifiée ».
  - `explication.regleAppliquee` = « Règle » + code `impact-mesure` ; `sources[]` de la proposition = la mesure (`{ type: "mesure", ref:
    "<id>", extrait }`) puis un `{ type: "impact-mesure", ref: "<dossier.id>", extrait }` par dossier concerné ou non évalué ; `confiance` : 1
    si aucun impact n'est « non évalué » et aucun dossier `NON_EVALUE`, 0,7 sinon.
- **Sans proposition** : `rienAProposer("<CODE> : <raison>")` ⇒ `RIEN_A_PROPOSER` avec `motif` : `ENTREE_HORS_LISTE`, `ENTREE_ILLISIBLE`,
  `MESURE_HORS_LISTE`, `AUCUN_DOSSIER`. Sans mesure publiée (la liste est vide aujourd'hui), **toute demande** rend `MESURE_HORS_LISTE`
  (FE-182 : « Aucune mesure publiée »).
- **Pour A (FE-182, onglet « Impact d'une mesure »)** : l'en-tête lit `mesure` (titre cité, `source.statut`) ; « dossiers concernés » et
  « montant total » lisent `synthese.concernes` et `synthese.montantTotal` (jamais recalculés) ; le tableau lit `dossiers[]` (`echeances[]`
  `avant` / `apres`, `montant`, `impact.apres.plusBas`, `impact.sousZero.phrase`) ; les non-concernés disent `motif.phrase` ; les `NON_EVALUE`
  aussi (écran : « non évalué », jamais « sans impact ») ; le courrier se lit phrase par phrase (`courrier.phrases[]`, `sources[]` en infobulle),
  « Marquer relu » est un geste d'écriture **d'A** (statut de la proposition par `ia.proposition.decidee@1`, pas une route d'ici).

## Le fichier daté (amorce : `referentiels/mesures-portefeuille-togo.json`, `impact-mesure@0`, 2026-12-19)

Il porte : les paramètres de taille, **la liste fermée des mesures** (aujourd'hui **vide** : aucune mesure n'a été publiée ; une mesure :
`{ id, titre, publieLe, source { statut: OFFICIELLE + référence | A_VALIDER }, effet { type: REPORT_ECHEANCE, nature, de, a }, concerne {
naturesDossier[] }, regle }`), la liste fermée des types d'effet (un seul : le report d'une échéance de décaissement), les phrases d'évolution
du passage sous zéro, les motifs « non concerné » et « non évalué », les gabarits du courrier (salutation, mesure, mesure à valider, échéance,
clôture, avertissement) et les motifs « sans proposition ». **Aucun chiffre dans un gabarit** : un nombre vient de l'entrée, d'une mesure du
fichier ou du calcul (le titre et la référence d'une mesure sont des citations et peuvent en porter). Le code ne porte ni phrase, ni mesure, ni
type d'effet connu du fichier seul : le fichier est copié à l'octet dans `src/vendor/mesure/` avec `ORIGINE.json`, son empreinte est vérifiée
au démarrage (`REFERENTIEL_ALTERE`). Le chargeur refuse : une mesure dont la nature d'échéance n'est pas un décaissement de la liste de 1252,
dont `a` n'est pas après `de`, dont la source officielle n'a pas de référence, un identifiant en double, une nature de dossier inconnue.

## Ce qui doit être vrai à la fin

1. **L'impact est la différence de la même règle** : `impact.avant` et `impact.apres` sont ce que `prevoirDossier` rend pour les échéances
   d'avant et d'après, **sur la même échéance déplacée** (même `id`, même montant, seule la date change) ; rien d'autre ne change.
2. **Aucune mesure inventée** : seules les mesures du fichier existent ; la demande ne peut ni en décrire une, ni en modifier une
   (`ENTREE_HORS_LISTE`, `MESURE_HORS_LISTE`) ; une mesure sans source officielle est `A_VALIDER` et le courrier le dit.
3. **« Non évalué » n'est pas « sans impact »** : un dossier sans prévision ou hors champ de la trésorerie a un impact `NON_EVALUE` avec
   son motif ; un dossier sans échéance fournie est `NON_EVALUE` (on ne sait pas), pas `NON_CONCERNE` ; `NON_CONCERNE` se dit avec sa raison.
4. **Le portefeuille est trié et reste lisible** : concernés (montant décroissant, puis `id`), non évalués, non concernés ; `synthese` =
   comptes et somme des dossiers (AD-26).
5. **Chaque phrase du courrier est reliée à sa source** : toute phrase `FAIT` a au moins une source ; les formules viennent du fichier ;
   le courrier ne cite aucun verdict ni nombre de la trésorerie ; une mesure `A_VALIDER` est dite ; le brouillon est `A_RELIRE`, dit qu'il
   est rédigé sans modèle de langage, et **n'est jamais envoyé** par la capacité.
6. **Jamais bloquant, jamais une écriture** : `effets: []`, `NON_ENGAGEANT`, `portee: "INFORMATION"`, `simulation: true` ; aucun client réseau, ni
   Kafka, ni base dans le module ; aucune route ; aucun prix ni honoraire n'en découle.
7. **Aucun nombre inventé (AD-26)** ; **isolation par organisation** (le port) ; **déterminisme** (mêmes entrées, mêmes phrases, même ordre) ;
   **le fichier est vérifié** (empreinte, aucun chiffre dans un gabarit, liste fermée).

## Décisions retenues par défaut (contestables)

- **D-1253-1** — **Module propre, fiche fabriquée** : `src/modules/ia/mesure/` (règles pures, service, fiche, module) ; `ficheImpactMesure(service)` rend
  la fiche que 1248 inscrira. `capacites/**`, `capacitesServies` et les packs ne sont pas touchés ; `ia.module.ts` ne reçoit que
  `imports: [ModuleMesure]` (⚠ Commun : même ligne que #13, #19, #20, #21, #22). Le module importe `ModuleTresorerie` (1252) : PR empilée.
- **D-1253-2** — **Le fichier daté part VIDE de mesures** : aucune mesure n'est publiée, la maquette en montre un exemple fictif ; ne pas en
  faire une donnée. Le mécanisme est livré et prouvé sur des fichiers d'essai ; la première mesure réelle s'ajoute par une **nouvelle version** du
  fichier, avec sa source officielle (Q-PO-1253-1). Tant que la liste est vide, FE-182 dit « Aucune mesure publiée ».
- **D-1253-3** — **L'IA ne lit rien** : les dossiers, leurs échéances et leurs relevés sont des données de l'appelant (comme 1252) ; aucune
  lecture de `fiscal-service`, `comptabilite-service` ni `paie` ; la règle est pure et synchrone.
- **D-1253-4** — **Un seul effet : le report d'une échéance de décaissement** (`REPORT_ECHEANCE`). Un changement de taux ou d'abattement change
  le montant, que ni 1252 ni ce fichier ne calcule (le moteur fiscal le fait) : hors périmètre, dit plutôt que deviné. La **famille** est
  `simulation` (FR-125) et `contenu.simulation: true` ; le port copie l'indicateur de la demande, qui peut le poser (non imposé ici : demande à B).
- **D-1253-5** — **« Concerné » = nature d'échéance et jour dus** : une échéance du dossier est déplacée si sa `nature` et sa `date` sont celles de la
  mesure ; le dossier doit être d'une nature de dossier de la mesure (`concerne.naturesDossier`, p. ex. pas les SFD). Aucune autre échéance ne bouge.
- **D-1253-6** — **Tri** : concernés (montant total déplacé décroissant, puis `id`), puis non évalués, puis non concernés ; les comptes de
  `synthese` sont ceux de la liste. Le tri est celui du cabinet qui veut appeler d'abord les plus exposés.
- **D-1253-7** — **Le courrier ne dit que la mesure et l'échéance** : pas de verdict, pas de plus bas niveau, pas de conseil de trésorerie ; ces
  lectures sont celles du cabinet. Un courrier est produit **même si l'impact est non évalué** (l'échéance reportée, elle, est connue).
- **D-1253-8** — **Brouillon par gabarit fermé** : `redaction.mode: GABARIT` avec la mention de la passerelle (« Rédigé sans modèle de langage »),
  comme 1254 ; 1272 pourra proposer une rédaction plus fluide sous la **même forme**, avec les mêmes sources (« Ce que 1272 doit savoir »).
- **D-1253-9** — **Pas de route, pas de modèle de langage** : l'écran passe par le port ; « Marquer relu » est une décision de la proposition (A).
- **D-1253-10** — **Identité `cabinet/impact-mesure@1`**, famille `simulation`, module consommateur `comptabilite` (comme 1252, 1273) ; à confirmer
  par B à l'inscription.
- **D-1253-11** — **Dossier concerné mais impact non évalué ⇒ compté dans `impactsNonEvalues`**, jamais dans `sousZero*` ; une échéance hors de
  la fenêtre de treize semaines avant ET après est dite (`dansLaFenetre`) : le nombre égal n'est pas alors un « aucun impact » de la mesure sur
  les treize semaines, c'est une échéance hors de la veille.

## Questions au PO (avec leur défaut)

- **Q-PO-1253-1** — Qui publie la première mesure, avec quelle source officielle ? **Défaut** : le fichier part vide ; le paquet fiscal (C)
  propose la mesure avec son texte, le PO la valide ; sans référence officielle, la mesure est `A_VALIDER` et son courrier ne part pas.
- **Q-PO-1253-2** — Les phrases du courrier (une phrase par fait, formules de politesse) sont-elles celles que les cabinets veulent signer ?
  **Défaut** : amorce, à relire par un expert-comptable ; le cabinet relit chaque courrier avant l'envoi (jamais envoyé seul).
- **Q-PO-1253-3** — Faut-il un jour des effets autres que le report (taux, abattement, exonération) ? **Défaut** : non ici ; une mesure de
  cette sorte passe par le moteur fiscal pour son montant, sous le même contrat (nouvelle version du fichier et de la règle).
- **Q-PO-1253-4** — Le courrier doit-il parler du plan de trésorerie (mission FE-144) ? **Défaut** : non ; c'est l'écran qui ouvre le catalogue des missions, sans prix.

## Demandes

- **→ B (1248)** : après la fusion de 1252 puis de 1253, ajouter à `packs/cabinet.pack.json` la ligne `{ "capacite": "cabinet/impact-mesure@1",
  "module": "comptabilite", "statut": "EN_SERVICE", "libelle": "Impact d'une mesure sur le portefeuille", "depuis": "<date de fusion>" }`
  et inscrire `ficheImpactMesure(service)` au catalogue (`ServiceMesure` par injection, `ModuleMesure`). Faire poser `simulation: true` par le port pour
  la famille `simulation` si B le veut. **Clause C11** du manifeste `comptabilite` : à ajouter par le groupe qui le tient (C).
- **→ A (FE-182)** : voir « Pour A ».
- **→ C (paquet fiscal)** : fournir, le jour où une mesure est publiée, son texte officiel (titre, référence, date de publication) et son effet
  (nature d'échéance, date d'avant, date d'après, natures de dossier) ; elle entre par une nouvelle version du fichier daté, jamais par une route.
- **→ 1272 (rédaction sourcée)** : voir « Ce que 1272 doit savoir ».

## Ce que 1272 doit savoir (rédaction sourcée : lettre de mission, courrier, note à l'OTR, relance)

- **Le courrier d'ici est la forme de base d'un brouillon sourcé** : `courrier.phrases[]` (`type`, `texte`, `sources[]`), `redaction { texte, mode,
  versionGabarit, mention, motifRepli }`, `etat: A_RELIRE`. Un modèle de langage qui le reformule doit **garder les mêmes `sources` par phrase**,
  ne dire que les nombres et dates des phrases `FAIT` (AD-26 : tout nombre du texte se retrouve dans les sources), ne rien ajouter qui ne soit
  sourcé, et retomber sur le gabarit (avec la mention) au moindre doute.
- **Jamais d'envoi seul** : la capacité rend un brouillon `A_RELIRE`, la décision d'envoyer est celle du cabinet (« Marquer relu » puis envoi depuis
  « Avec le client », FE-167) ; une mesure `A_VALIDER` porte un `avertissement` que la rédaction ne doit pas effacer.
- **Un courrier au dirigeant ne cite ni verdict ni lecture interne de trésorerie** (D-1253-7) ; à reprendre tel quel pour les autres courriers.
- **Gabarits sans chiffre** (le chargeur les refuse) : les nombres viennent d'une entrée ou d'un calcul ; un titre cité peut en porter.

## Rempart

**P6 (le mode crise) est fermé côté serveur** avec cette story : le cabinet voit les dossiers qui manqueront de trésorerie (1252) et, quand une mesure
est publiée, ce qu'elle change pour chaque dossier, avec le courrier prêt à relire. Reste l'écran (FE-182, A) et la publication d'une première mesure (C, PO).

## Hors périmètre

L'écran (FE-182, A) ; la publication d'une mesure et son texte (C, PO) ; la lecture des dossiers, échéances et relevés (l'appelant) ; l'envoi du
courrier (le cabinet) ; la rédaction par un modèle (1272) ; les mesures qui changent un montant (le moteur fiscal) ; un prix ou des honoraires ;
tout blocage, refus ou écriture.

## Fusion après 1252

La PR de code est **empilée** sur `MNV-1252` (base `MNV-1252`, ia #22), en `code`, **non fusionnée** : à rebaser sur `dev` après 1248 puis #22.
Le module est inerte tant que le catalogue ne l'inscrit pas. `ia.module.ts` reçoit `imports: [ModuleMesure]` : conflit trivial possible avec
#13, #19, #20, #21 et #22, même ligne.

## Livraison (poste 2, 19/12)

- **PR** : prospera-ia-service **#23** (`MNV-1253`, tête `47fda92`, **base `MNV-1252`** = ia #22, **non fusionnée**, à rebaser sur `dev` après 1248 puis #22). Fiche, fichier daté et annonce : stories #1612.
- **Prouvé sans Docker** : eslint 0, tsc 0, build (fichier dans `dist/vendor/mesure/`), jest complet 24 suites passées / 2 sautées, 482 verts / 74 sautés (50 de 1253), balayage 52/52 ; **mutations 59/59 tuées** sur l'assertion (mesure hors liste ou décrite dans la demande, échéance déplacée hors de sa nature ou de son jour, montant ou date inchangés, avant et après, ecart du plus bas, évolutions LEVE / APPARAIT / INCHANGE / REPOUSSE, dossier sans prévision ou sans échéance dit « évalué » ou « non concerné », tri, total et décomptes, montant du dossier, dossier en double, salutation prise pour un fait, phrase de fait sans source, mesure à valider non dite, courrier « envoyé », mention sans modèle, verdict dans le courrier, confiance, portée, simulation, sources, fiche engageante, champ de fiche, famille, empreinte, chiffre dans un gabarit, variable inconnue, nature qui n'est pas un décaissement, report vers l'arrière ou sur place, mesure ou identifiant en double, listes fermées) ; le module se câble (TestingModule) ; la capacité passe par le port (proposition conforme, `RIEN_A_PROPOSER` avec motif, champ non déclaré refusé, isolation par organisation).
- **Reste à prouver sur le poste 1** : `docker compose up` (câblage réel de `ModuleMesure`), `test/mongo`, `test/pile`, suites Kafka (Node 24), lecture réelle des dossiers et échéances par la passerelle de l'écran, inscription de `ficheImpactMesure(service)` et ligne `cabinet/impact-mesure@1` (module `comptabilite`) au pack cabinet après 1248, clause C11 du manifeste `comptabilite` (C), **première mesure réelle** (C, PO, Q-PO-1253-1), rebase (`ia.module.ts` : même ligne que #13, #19, #20, #21, #22).
- **Écarts** : le fichier daté part **sans mesure** (aucune mesure publiée ; la mesure de la maquette est un exemple fictif) : toute demande rend `MESURE_HORS_LISTE` jusqu'à la première mesure ; le test de 1252 « seul `ia.module.ts` importe ce module » ignore désormais le dossier `mesure` (qui appelle `ServiceTresorerie`) ; gabarits sans chiffre (le chargeur les refuse), seuls le titre et la référence d'une mesure, qui sont des citations, peuvent en porter ; `npm ci` sur ce poste : `--ignore-scripts`. Aucun défaut trouvé dans #22.
- **→ A (FE-182)** : voir « Pour A ». **→ 1272** : voir « Ce que 1272 doit savoir ».

## Intégration par le poste 1 (2026-12-21)

- **PR** : ia-service #34 (dev `e7d2dbc`), qui remplace la PR #23 du poste 2 (rebasée, commit d'origine gardé).
- **Inscription** : `cabinet/impact-mesure@1` au montage et au pack cabinet, module `comptabilite`, **`BIENTOT` jusqu'à la clause C11** de ce module ; portée `ORGANISATION` (contrats-ia-v7).
- **Conséquence de la portée** : l'associé seul (`TENANT_ADMIN`) demande et lit la proposition ; un collaborateur reçoit `404`.
- La liste des mesures reste vide : la première mesure réelle est à publier (C, PO).
- **Preuves** (sans CI GitHub ; une seule passe pour toute la pile, sommet `3f30cd8`) : étage `verification` vert (779 réussis, 76 sautés), contrat HTTP 30/30 contre les deux profils, MongoDB et décision Kafka de bout en bout 74 réussis (0 échec) ; ia-service #35 (dev `204646f`) passe aussi `PILE_KAFKA` à l'étape du contrat dans `ci.yml`.
