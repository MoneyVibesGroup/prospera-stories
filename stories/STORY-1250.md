# STORY-1250 : Le rattachement d'un compte inconnu — l'IA propose le compte du plan, annonce l'écart que ce choix produit sur les états, et le recalcule quand le cabinet a décidé

Status: done (2026-12-21, ia-service #32, dev `0e61638`) — **poste 2** (règle §1.11) ; lot 9 de B, n° 7 (`coordination/PLAN-LOT-9-2026-12-08.md`
§4.2, ligne 7), reprise par le poste 2 (décision de l'utilisateur du 19/12). Sera marquée `code` (PR non fusionnée, base
`dev`) et intégrée par le poste 1.

**Épic :** EPIC-100 (« le rattachement d'un compte et le conseil fiscal sont proposés dans un flux qui reste maître » ; repris
tel quel par l'IA commune, `epics-ia-commune-2026-11-13.md`) · FR-111, FR-124 (« l'IA propose un rattachement ; elle ne
valide jamais et n'écrit jamais d'écriture »), SM-7 (l'impact recalculé après une proposition acceptée, AD-13) · spines AD-6,
AD-7, AD-15, AD-26, AD-41 de l'IA commune.
**Dépôt :** `prospera-ia-service` (module propre `src/modules/ia/rattachement/`, copies épinglées dans
`src/vendor/rattachement/`). **Points :** 13 · **Dépend de :** STORY-1246, 1247, 1248 (fusionnées).
**Attendue par :** FE-181 (A, file « à valider » : « les capacités qui alimentent la file : 1250, 1251, 1252… ») et
l'écran du rattachement au plan (FE-046 ; FE-148 pour le plan du cabinet) ; ligne A6 de `analyse-ia-maquette-2026-12-17.md`
(P1 : « proposer le compte d'après le libellé et la classe ; compte retenu = `ia.proposition.decidee@1` »).
**Sources :** `epics-ia-commune-2026-11-13.md` (EPIC-100, FR-111, FR-124) ; plan du lot 9 §4.2 ligne 7 ;
`coordination/analyse-ia-maquette-2026-12-17.md` (A6) ; `frontend-stories/FE-181.md` ; `balance-service` relu sur
`origin/dev` (`controles.regles.ts` : `COMPTE_HORS_PLAN`, `EQUILIBRE_ACTIF_PASSIF` ; `balance.service.ts` : `estDeposable`,
`ramenerAuPlan`) ; `referentiels/plan-comptable-syscohada.json`, `plan-comptable-sycebnl.json`,
`table-de-passage-syscohada.json` ; patrons 1251, 1273, 1254, 1280 (règle pure + service + fiche fabriquée + fichier daté
épinglé, échec fermé, `rienAProposer`).

---

## Pourquoi

Une balance importée porte des comptes que le plan du référentiel ne connaît pas : un sous-compte du client (`6051234`), un
numéro de logiciel, une faute de frappe. `balance-service` le dit déjà (`COMPTE_HORS_PLAN`, bloquant : la validation refuse) mais
n'aide pas à choisir. Le cabinet cherche à la main le compte du plan, sans savoir **ce que son choix change** : tant que le
compte n'est pas rattaché, son solde n'entre dans aucun poste des états ; rattaché, il entre au poste que la table de passage
désigne. L'IA :

1. **propose** le compte du plan (cible), avec sa **provenance** (le préfixe, le libellé) et sa **confiance** ;
2. **annonce l'écart** : combien reste hors des états sans rattachement, et dans quel poste ce solde entrerait avec lui ;
3. **recalcule** l'écart de la balance quand le cabinet a **décidé** (accepté, corrigé, refusé), compte par compte.

Elle **ne rattache jamais seule** : la décision est le fait d'intention `ia.proposition.decidee@1` du module consommateur
(AD-41) ; la capacité ne fait aucune écriture, n'appelle aucun service, ne garde aucun état. Règle N0 sans modèle de langage.

## Ce qui existait déjà (relu avant la fiche)

- `balance-service` : `COMPTE_HORS_PLAN` (`BLOQUANT`) liste les comptes que le plan ne reconnaît pas (`estDeposable`, compte de
  détail du plan du dossier) ; `ramenerAuPlan` ramène un numéro de logiciel au plan à l'import ; le contrôle
  `EQUILIBRE_ACTIF_PASSIF` rend un écart signé (net créditeur) pour les classes qu'aucun état ne reprend. **Rien n'est refait ici**
  (D-098-9) : l'appelant met dans la demande le compte et ses soldes tels que la balance les sert.
- Les plans publiés de `prospera-stories/referentiels/` : `plan-comptable-syscohada.json` (174 comptes : numéro, libellé,
  classe), `plan-comptable-sycebnl.json` (1 130), et la **table de passage** SYSCOHADA (`table-de-passage-syscohada.json` : poste
  de la liasse par préfixes de comptes, règle `NET_ACTIF`, `SOLDE_CREDITEUR`, `CHARGE`, `PRODUIT`). Pas de table de passage
  SYCEBNL publiée : pour ce référentiel, le poste n'est pas dit (écart « à situer », jamais inventé).
- 1246 : `rienAProposer(motif)` ⇒ état `RIEN_A_PROPOSER`, rien de stocké ; un niveau `RECOMMANDATION` sans règle citée est
  `NON_SOURCEE`. 1247 : une capacité qui ne déclare pas d'effets, ou dont la catégorie est `JURIDIQUE_OU_FINANCIER`, n'est
  jamais `AUTO` ; AD-26 : tout nombre rendu se retrouve dans les entrées.

## Contrat annoncé avant le code (« ⚠ Contrats » du journal de B, 19/12)

**Aucun contrat de plateforme, aucune route, aucun fait Kafka, aucun manifeste, aucun code neuf** (`codes-ia.json` reste
v4/v5/v6, `contrats-ia-v6`). **Deux capacités**, un seul module, deux fiches fabriquées (le catalogue de 1248 les inscrira ;
rien n'est servi avant) :

| Capacité | Famille | Origine / niveau / maturité | Catégorie | Effets | Module consommateur |
|---|---|---|---|---|---|
| **`balance/rattachement@1`** : propose le compte du plan et annonce l'écart | `recommandation` | `REGLE` / `RECOMMANDATION` / `N0` | `JURIDIQUE_OU_FINANCIER` (jamais `AUTO`) | `rattachement` | `balance` |
| **`balance/rattachement-recalcule@1`** : recalcule l'écart de la balance une fois des décisions prises | `controle-coherence` | `REGLE` / `ANALYSE` / `N0` | `NON_ENGAGEANT` | `[]` | `balance` |

Droit : `ia:capacite:consulter` pour les deux. Les deux règles sont **pures** (ni horloge, ni réseau, ni base).

### `balance/rattachement@1` — une proposition par compte inconnu

- **Entrée** (`donnees`, champs `referentiel`, `exposant`, `compte`) : `referentiel` : `SYSCOHADA` | `SYCEBNL` ; `compte` :
  `{ numero (1 à 20 caractères alphanumériques, deux chiffres en tête au moins), libelle? (≤ 200), soldeDebit, soldeCredit
  (entiers ≥ 0, unités de la devise du dossier) }`. Toute clé de plus ⇒ `ENTREE_HORS_LISTE`. Une proposition par compte :
  la décision (accepter, corriger, refuser) est celle d'un compte.
- **Règle** (seuils et phrases dans le fichier daté `rattachement-compte@0`, jamais dans le code) :
  1. un numéro déjà au plan du référentiel ⇒ rien à rattacher (`COMPTE_DEJA_CONNU`) ;
  2. **préfixe** : le plus long compte du plan qui préfixe les chiffres de tête du numéro (au moins deux chiffres) ; trois chiffres
     ou plus ⇒ confiance 0,9, deux ⇒ 0,6 ; **corroboration** par le libellé (+0,05, plafond 0,95) quand le compte et le
     plan partagent un mot de quatre lettres au moins (hors mots vides du fichier) ;
  3. **libellé seul** (aucun préfixe) : le compte du plan de **la même classe que le premier chiffre** dont le libellé partage le
     plus de mots (indice de Jaccard ≥ 0,75), s'il est **unique** ; confiance 0,6 ; sinon `RAPPROCHEMENT_AMBIGU` /
     `AUCUN_RAPPROCHEMENT` ;
  4. une confiance sous le seuil (0,6) ⇒ `CONFIANCE_INSUFFISANTE`. **Rien de sûr ⇒ `rienAProposer("<CODE> : <phrase>")`** : le
     cabinet choisit, aucune proposition n'est stockée.
- **Sortie** (`contenu`) : `plan` (`plan-comptable-<référentiel>@<date>`), `versionRegles`, `statutRegles` (« AMORCE »),
  `avertissement`, `portee: "INFORMATION"`, `compte` (repris : numéro, libellé, soldes), `cible { numero, libelle, classe }`,
  `provenance { type: "PREFIXE" | "LIBELLE", prefixe?, mots?, phrase }`, `ecart` (voir ci-dessous), `valeurRetenue`
  (`{ cible: "<numero>" }`, ce que `ia.proposition.decidee@1` portera dans `decision.valeurRetenue` quand la décision est
  `ACCEPTEE` ou `MODIFIEE`). `explication.regleAppliquee` = « Règle » + code `rattachement-compte` ; `sources[]` = un
  `{ type: "plan-comptable", ref: "<référentiel>:<numero cible>", extrait }` (+ `{ type: "table-de-passage", ref: "<poste>" }`
  quand un poste est dit) ; `confiance` : celle de la règle.
- **L'écart annoncé** (`contenu.ecart`) : `{ solde { debiteur, crediteur, net, sens }, avant { horsEtats }, apres { horsEtats },
  poste? { etat, code, libelle }, phrase }`. `horsEtats` = la valeur absolue du solde net du compte (`soldeDebit − soldeCredit`),
  recopiée de l'entrée, **aucun autre calcul** ; `apres.horsEtats` = 0 si la **table de passage** a un poste pour la cible dans le
  sens du solde (le plus long préfixe de la table ; une ligne `NET_ACTIF` ou `CHARGE` pour un solde débiteur, `SOLDE_CREDITEUR`
  ou `PRODUIT` pour un solde créditeur), sinon le même montant (`sansPoste`, ou `sansTable` pour le SYCEBNL) ; solde nul ⇒ aucun
  écart. Une phrase du fichier le dit ; le poste n'est jamais deviné.
- **Sans proposition** : `rienAProposer` avec le motif `ENTREE_HORS_LISTE`, `REFERENTIEL_INCONNU`, `COMPTE_ILLISIBLE`,
  `COMPTE_DEJA_CONNU`, `AUCUN_RAPPROCHEMENT`, `RAPPROCHEMENT_AMBIGU`, `CONFIANCE_INSUFFISANTE`.
- **Décision** (module consommateur, AD-41) : `ACCEPTEE` (le compte est rattaché à `contenu.cible.numero`), `MODIFIEE` (le
  cabinet choisit un autre compte du plan : `valeurRetenue.cible`, motif `VALEUR_CORRIGEE`), `REJETEE` (`INCORRECTE`). Motifs
  de la fiche : `CORRECTE`, `INCORRECTE`, `VALEUR_CORRIGEE`.

### `balance/rattachement-recalcule@1` — l'écart de la balance, après les décisions

- **Entrée** (champs `referentiel`, `exposant`, `comptes`, `decisions`) : `comptes[]` (1 à 100) : les comptes inconnus de la balance
  (`{ numero, libelle?, soldeDebit, soldeCredit }`, numéros distincts) ; `decisions[]` (1 à 100) : ce que le module a décidé
  (`{ propositionId (24 caractères hexadécimaux), numero, statut: ACCEPTEE | MODIFIEE | REJETEE, cible? }`) ; `cible` est
  **exigée** pour `MODIFIEE` (un compte du plan) ; pour `ACCEPTEE`, la règle **recalcule** la cible de `balance/rattachement@1`
  et ne retient que celle-là (une cible fournie qui diffère, ou une règle qui ne sait plus rien proposer ⇒
  `DECISION_INCOHERENTE`). Un compte sans décision reste « en attente ».
- **Après décision seulement** : sans aucune décision, `rienAProposer("AUCUNE_DECISION : …")` ; un compte non décidé ou
  refusé reste **hors des états** dans l'écart recalculé ; seules `ACCEPTEE` et `MODIFIEE` l'en sortent, et seulement si la
  table de passage a un poste.
- **Sortie** (`contenu`) : `comptes[]` `{ numero, etat: RATTACHE | RATTACHE_SANS_POSTE | EN_ATTENTE | REFUSE | SOLDE_NUL, cible?, poste?,
  solde, phrase }`, `postes[]` (par poste touché : débit et crédit entrés), `ecart { avant { debiteur, crediteur, net, sens,
  nbComptes }, apres { … } }`, `synthese { comptes, rattaches, sansPoste, enAttente, refuses }`, phrases du fichier. Chaque
  nombre est une somme des soldes reçus (AD-26). `sources[]` : un `{ type: "decision", ref: "<propositionId>" }` par décision
  prise ; `NON_ENGAGEANT`, `effets: []`, `portee: "INFORMATION"`.
- **Limite connue** (D-1250-5) : le module consommateur donne les décisions dans la demande ; une règle pure ne peut pas relire
  le registre. Le recalcul est une **information** (ni écriture, ni statut) ; la vérification des décisions contre le registre
  (la proposition existe, est `ACCEPTEE` dans l'organisation) est une demande à B (voir « Demandes »).

### Pour A (FE-181, FE-046 / FE-148) et le module consommateur

Afficher `contenu.cible`, `contenu.provenance.phrase`, `confiance` et `contenu.ecart.phrase` à côté du compte inconnu ; trois
gestes (accepter, choisir un autre compte du plan, refuser) qui sont des **décisions** envoyées par le module (`ia.proposition.decidee@1`,
`valeurRetenue.cible` pour la correction) ; pour `RIEN_A_PROPOSER`, dire le motif et laisser choisir le compte. Après les décisions, une
demande à `balance/rattachement-recalcule@1` rend l'écart de la balance à afficher. **Aucune route d'écriture ici** : le
rattachement lui-même (écrire le compte retenu dans la balance) est celui de `balance-service`, sur la décision.

## Le fichier daté (amorce : `referentiels/rattachement-compte-togo.json`, `rattachement-compte@0`, 2026-12-19)

Les seuils (longueurs de préfixe, confiances, bonus, seuil, indice de libellé, mots vides) et **toutes les phrases** (provenances,
écart, motifs sans proposition, états du recalcul) ; **aucun chiffre dans un texte** (un nombre vient de l'entrée). Les plans et
la table de passage sont ceux de `referentiels/` (copiés à l'octet) ; le fichier dit lequel sert à quel référentiel.

## Ce qui doit être vrai à la fin

1. **Jamais appliqué seul** : aucune des deux fiches n'écrit, ne décide, ne change un statut ; la catégorie de `rattachement@1` est
   `JURIDIQUE_OU_FINANCIER` (jamais `AUTO`) ; aucun client réseau, Kafka ni base dans le module ; aucune route.
2. **Écart annoncé juste** : le montant hors des états est la valeur absolue de `soldeDebit − soldeCredit` recopiée de l'entrée ;
   il tombe à 0 si et seulement si la table de passage a un poste dans le sens du solde ; sinon il est dit « reste hors des états ».
3. **Recalcul après décision seulement** : sans décision, rien ; un compte non décidé ou refusé reste dans l'écart ; une
   décision incohérente refuse tout le recalcul (aucun résultat partiel).
4. **Un compte déjà connu n'est pas proposé** (`COMPTE_DEJA_CONNU`).
5. **Rien de sûr = `rienAProposer` avec motif** : ambiguïté, absence de rapprochement, confiance sous le seuil ; jamais une cible
   devinée.
6. **Isolation par organisation** : la proposition est rendue et lue dans l'organisation de l'appelant (port, 1246) ; le module ne
   garde aucun état.
7. **Provenance de chaque proposition** : le préfixe ou les mots du libellé, le plan et sa date, la règle ; chaque proposition
   a au moins une source ; une sortie sans provenance serait `NON_SOURCEE`.
8. **Entrées fermées** ; **fichiers épinglés, échec fermé** (copie à l'octet, empreinte vérifiée au démarrage,
   `REFERENTIEL_ALTERE`) ; **déterminisme** : mêmes entrées ⇒ mêmes phrases, même cible.

## Décisions retenues par défaut (contestables)

- **D-1250-1** — **Module propre, fiches fabriquées** : `src/modules/ia/rattachement/` ; `capacites/**`, `capacitesServies` et les
  packs ne sont pas touchés ; `ia.module.ts` ne reçoit que l'import du module (⚠ Commun : même ligne que #13, #19, #20).
- **D-1250-2** — **Deux capacités** (la proposition, puis le recalcul) : la proposition est décidée par un humain, le recalcul est
  une information sans effet ; les mélanger ferait d'un calcul une décision.
- **D-1250-3** — **Une proposition par compte** : la décision de l'humain est atomique et se rejoue compte par compte ; l'écart de
  toute la balance est le rôle du recalcul.
- **D-1250-4** — **Plans et table de passage épinglés, seuils et phrases en fichier daté** : ni phrase, ni seuil, ni numéro de
  compte dans le code. Le SYCEBNL n'a pas de table de passage : l'écart est dit « à situer ».
- **D-1250-5** — **L'appelant donne les décisions** ; la règle ne relit pas le registre (pureté, AD-26). À renforcer par B si le PO
  le veut (Q-PO-1250-3).
- **D-1250-6** — **La cible d'une `ACCEPTEE` est recalculée, pas crue** : la règle ne retient que ce qu'elle sait fonder.
- **D-1250-7** — **Pas de modèle de langage** : le libellé n'est comparé que par mots (règle N0) ; un rapprochement plus fin viendra
  sous le même contrat quand 1268 sera servi, si le PO le veut (Q-PO-1250-4).
- **D-1250-8** — **« Connu » = présent au plan du référentiel** (numéro exact) : `balance-service` juge sur les comptes de détail
  du plan du dossier ; un compte de regroupement du plan est donc « connu » ici ; à aligner si le PO le demande.

## Questions au PO (avec leur défaut)

- **Q-PO-1250-1** — Qui relit les seuils et les mots vides du rapprochement avant qu'un cabinet les montre ? **Défaut** : un
  expert-comptable ; le fichier reste une amorce.
- **Q-PO-1250-2** — La table de passage SYCEBNL doit-elle être publiée pour que l'écart y soit annoncé ? **Défaut** : non,
  « à situer » (aucun poste n'est deviné).
- **Q-PO-1250-3** — Les décisions du recalcul doivent-elles être relues au registre par le service (une proposition `ACCEPTEE`
  existante) ? **Défaut** : non pour l'instant (D-1250-5) ; le registre garde les décisions.
- **Q-PO-1250-4** — Un rapprochement par modèle de langage, quand 1268 sera servi ? **Défaut** : non (D-1250-7).

## Demandes

- **→ B (1248)** : après la fusion de 1250, ajouter au pack cabinet les lignes `{ "capacite": "balance/rattachement@1", "module":
  "balance", … }` et `{ "capacite": "balance/rattachement-recalcule@1", "module": "balance", … }` et inscrire
  `ficheRattachement(service)` et `ficheRattachementRecalcule(service)` au catalogue (`ServiceRattachement`,
  `ModuleRattachement`). **Clause C11** du manifeste du module `balance` : à ajouter par le groupe qui le tient (C).
- **→ A (FE-181, FE-046)** : voir « Pour A ».
- **→ C** : aucune route nouvelle ; l'appelant lit `COMPTE_HORS_PLAN` du rapport de contrôles et ses lignes de balance, et
  les met dans `donnees`.

## Rempart

Aucun rempart du cabinet n'est fermé par cette story seule ; elle fait gagner du temps à la reprise d'un client (plan à 8
caractères, plan du cabinet) sans rien décider à la place du cabinet.

## Hors périmètre

L'écran (A) ; le contrôle `COMPTE_HORS_PLAN` et la porte de validation (`balance-service`) ; l'écriture du rattachement dans la
balance ; le routage des postes de la liasse (`bilan-service`) ; la table de passage SYCEBNL ; le regroupement des variantes
d'un tiers (autre capacité) ; le conseil fiscal ; tout modèle de langage ; toute écriture, tout statut, tout blocage.

## Fusion après 1248

La PR de code est sur `dev`, en `code`, **non fusionnée**, à fusionner après 1248. Le module est inerte tant que le catalogue ne
l'inscrit pas. `ia.module.ts` reçoit `imports: [ModuleRattachement]` : conflit trivial possible avec #13, #19, #20 (même ligne).

## Livraison (poste 2, 19/12)

- **PR** : prospera-ia-service **#21** (`MNV-1250`, tête `8d1d471`, base `dev`, **non fusionnée**, à fusionner après 1248). Docs : stories #1602 (fiche, contrat), #1603 (état `SOLDE_NUL` du fichier daté).
- **Prouvé sans Docker** : eslint 0, tsc 0, build (fichiers dans `dist/vendor/rattachement`), jest complet 23 suites passées / 2 sautées, 427 verts / 74 sautés (dont 46 de 1250), balayage 52/52 ; **mutations 45/45 tuées** sur l'assertion (écart signé ou sommé, sens inversé, écart qui tombe à zéro sans poste, poste choisi au hasard ou à contre-sens, compte connu proposé, préfixe le plus court, confiance et plafond, classe du libellé, ambiguïté, seuil, décision incohérente ou en double, non décidé ou refusé sorti de l'écart, cible d'une acceptée crue, fiche engageante, source, empreinte, chiffre dans le fichier…). Un code mort (libellé vide) a été retiré.
- **Reste à prouver sur le poste 1** : `docker compose up` (câblage de `ModuleRattachement`), `test/mongo`, `test/pile`, suites Kafka (Node 24), lecture d'un vrai rapport `COMPTE_HORS_PLAN` et des lignes de balance de `balance-service`, inscription des deux fiches et lignes `balance/rattachement@1` et `balance/rattachement-recalcule@1` (module `balance`) au pack cabinet après 1248, clause C11 du manifeste `balance` (C), rebase sur `dev` (conflit trivial possible sur `ia.module.ts`).
- **Écarts** : « connu » = présent au plan (D-1250-8) ; le recalcul ne relit pas le registre (D-1250-5, Q-PO-1250-3) ; état `SOLDE_NUL` ajouté au recalcul (compte à solde nul) ; pas de table de passage SYCEBNL (l'écart est « à situer »).
- **→ A (FE-181, FE-046)** : lire `contenu.cible`, `provenance.phrase`, `ecart.phrase`, `valeurRetenue.cible` et, pour `RIEN_A_PROPOSER`, son `motif` ; le recalcul : `comptes[].etat`, `ecart.avant` / `ecart.apres`, `synthese`.
- **→ 1252 / 1253** : module propre sans toucher `capacites/**`, `ia.module.ts` ne reçoit que `imports: [Module…]` ; fichiers épinglés avec `ORIGINE.json` (empreinte logique) ; dans les tests publier `etatPublie(org, 'balance')` et des `cleIdempotence` de 8 caractères au moins.

## Intégration par le poste 1 (2026-12-21)

- **PR** : ia-service #32 (dev `0e61638`), qui remplace la PR #21 du poste 2 (rebasée, commit d'origine gardé).
- **Inscription** : `balance/rattachement@1` et `balance/rattachement-recalcule@1` au montage et au pack cabinet, module `balance`, **`BIENTOT` jusqu'à la clause C11** de ce module ; portée `DOSSIER` (contrats-ia-v7).
- La lecture d'un vrai `COMPTE_HORS_PLAN` se prouve avec l'appelant, à la clause C11.
- **Preuves** (sans CI GitHub ; une seule passe pour toute la pile, sommet `3f30cd8`) : étage `verification` vert (779 réussis, 76 sautés), contrat HTTP 30/30 contre les deux profils, MongoDB et décision Kafka de bout en bout 74 réussis (0 échec) ; ia-service #35 (dev `204646f`) passe aussi `PILE_KAFKA` à l'étape du contrat dans `ci.yml`.

## Correction du 2026-12-29 (trouvée par A en écrivant FE-182)

- **Montants cent fois trop grands.** `bilan-service` et `balance-service` servent des unités mineures avec un `exposant`
  (2 pour le franc CFA de Prospera, STORY-489) ; la capacité les écrivait comme des francs. Rien n'était livré à un client.
- `exposant` (entier de 0 à 6) est désormais **obligatoire** : au premier niveau de `donnees`, dans les deux capacités. Absent ou illisible, rien n'est proposé (`COMPTE_ILLISIBLE`, `COMPTES_ILLISIBLES`). Les phrases disent la valeur
  réelle ; les montants du contenu restent en unités mineures, à côté de l'`exposant` rendu.
