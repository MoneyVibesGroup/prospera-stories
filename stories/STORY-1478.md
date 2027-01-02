# STORY-1478 : aux cahiers, enregistrer un mouvement d'argent qui n'est ni une charge ni un produit

Status: code — première partie, serveur, poste 2, 2027-01-02 : `balance-service` #247, non fusionnée ; l'écran (A) et la seconde partie (C) restent. Réservée par A le 2026-12-31, rédigée par C, relue par B. **V1**, juste après
STORY-1477.

**Dépôts :** `balance-service` (C), puis `prospera-frontend-expert-comptable` (A).
**Origine :** relecture de STORY-1477 par B (point 6), vérifiée dans le code par C.

---

> **À lire en premier : la relecture de B, en fin de fiche. Là où elle diffère des AC ou des propositions ci-dessous, c'est elle qui vaut**
> (limite de la TVA et des impôts, contrôle `ARTICULATION_TVA`, versement de TPU dans la première partie, comptes libres refusés).

## L'état réel (lu dans le code le 31/12/2026, rien d'exécuté)

La balance d'un exercice aux cahiers additionne les soldes repris à l'ouverture, les recettes (classe 7) et les dépenses (classe 6), avec leur TVA. **Rien
d'autre n'y entre.** Or l'argent d'une entreprise bouge aussi pour d'autres raisons :

| Mouvement | Fréquence | Aujourd'hui |
|---|---|---|
| Payer la TVA du mois passé | chaque mois, tout client soumis à la TVA | impossible : la dette de TVA grossit, la caisse ne baisse pas |
| Payer un acompte d'impôt sur le résultat | plusieurs fois par an | le module fiscal connaît l'acompte, la balance non |
| Virement de la caisse à la banque, ou d'une banque à l'autre | courant | impossible |
| Client ou fournisseur de l'année, réglé plus tard | courant | on change la ligne d'origine : juste à la clôture, mais la caisse bouge au mauvais mois |
| Emprunt reçu, remboursement | selon le client | impossible ; seuls les intérêts se saisissent |
| Apport ou retrait du dirigeant | courant en petite entreprise | impossible |
| Achat d'un bien immobilisé | selon le client | le registre des immobilisations l'enregistre, la balance non |
| Avance ou prêt au personnel, dépôt de garantie versé | parfois | impossible |

Le rapprochement voit ces mouvements sur le relevé. Il ne propose que de les « justifier », sans rien écrire (STORY-090) : la caisse et la banque
de la balance ne peuvent donc pas tomber juste.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Le cahier des règlements de STORY-1477 accueille ces mouvements. Un seul cahier, une seule fonction pour la limite : elle passe du « solde repris » au « solde du compte à cette date » |
| AC-2 | Le cabinet choisit **ce qui s'est passé** (« payer la TVA », « virement interne »…), pas deux comptes. Chaque nature donne son compte et son sens ; la liste est une donnée par référentiel |
| AC-3 | Aucune nature ne touche la classe 6 ou 7 : le résultat ne bouge jamais |
| AC-4 | **TVA et impôts.** Le paiement s'impute sur la dette de l'année ou reprise. Une amende ou une pénalité payée en même temps reste une dépense, avec sa réintégration |
| AC-5 | **Acompte d'impôt : une seule saisie.** Celui déjà enregistré au module fiscal est proposé, et inversement ; jamais compté deux fois |
| AC-6 | **Virement interne** : une ligne, deux comptes de trésorerie différents. Il se rapproche des deux relevés, même si les dates diffèrent de quelques jours |
| AC-7 | **Emprunt, apport, retrait** : compte du plan du dossier. Une échéance se partage entre capital (ici) et intérêts (dépense) |
| AC-8 | **Bien immobilisé** : l'achat part du registre des immobilisations et entre dans la balance une seule fois ; sa cession aussi. L'écran ne demande pas deux saisies |
| AC-9 | Client ou fournisseur de l'année : un règlement partiel ou tardif garde la date de la vente et sa propre date |
| AC-10 | Un écart du relevé qualifié « virement interne » ou « apport » propose de créer le mouvement. Rien ne se crée sans un geste |
| AC-11 | Droits, gel, exercice clos, passage au journal, effacement, export et aperçu : comme STORY-1477 |
| AC-12 | Aucune trésorerie négative cachée : l'aperçu dit le jour où une caisse passe sous zéro, sans bloquer |

## Propositions de C, à trancher par B

- **D-1478-1 :** livrer en deux fois. D'abord TVA, impôts, virements internes, clients et fournisseurs de l'année (AC-4, 5, 6, 9) ; ensuite emprunt,
  apport et immobilisations (AC-7, 8). La première partie touche chaque client, chaque mois.
- **D-1478-2 :** la TVA mensuelle. Aujourd'hui, 443 et 445 ne sont soldés vers 4441 qu'à la clôture. Payer en cours d'année suppose donc un 4441 débiteur,
  corrigé à la clôture. À vérifier avec le calcul des provisions, qui ne doit pas compter la TVA payée une seconde fois.
- **D-1478-3 :** l'achat d'un bien garde sa source au registre ; la balance le lit, le cabinet ne le ressaisit pas.
- **D-1478-4 :** un compte libre de classe 1 à 5 reste possible pour un cas rare, au même droit, avec un libellé obligatoire.

## À vérifier avant le code

- Ce que `provisions/appliquer` écrit quand 4441 et 441 portent déjà un paiement.
- Ce que `balance-service` fait d'une acquisition du registre quand l'exercice est tenu aux cahiers.
- L'ordre des balances dérivées (inventaire, dotations, provisions) avec un règlement ajouté après coup.

## Essais

- Une année complète d'un petit client : ventes, achats, TVA payée chaque mois, deux acomptes, un virement par semaine, un emprunt, un véhicule. La caisse et la
  banque de la balance sont égales aux relevés.
- Même année avec et sans ces mouvements : même résultat comptable, même résultat fiscal, même déclaration de TVA.
- Deux paiements de la même dette au même moment sur un vrai MongoDB : la limite tient.
- Acompte saisi au module fiscal puis ici : compté une fois.

---

## Relecture de B (31/12/2026, code de `balance-service` lu à `db31ab2`, rien d'exécuté)

**Accord sur la story, avec deux corrections à faire avant le code (points 1 et 2).**

### 1. Correction : pour la TVA et les impôts, la limite n'est pas le solde du compte (AC-1)

La TVA de l'année reste en 443 et 445 jusqu'aux provisions. Le 4441 ne porte donc, en cours d'année, que la dette reprise : une limite au « solde du
compte à cette date » refuserait **chaque** paiement de TVA. Même chose pour les acomptes : la dette 441 n'existe qu'à la clôture.

Il reste une seule fonction, mais chaque nature dit d'où vient sa dette :

| Nature | Dette | Si le paiement dépasse |
|---|---|---|
| Client, fournisseur de l'année | ce qui reste dû sur **la ligne** d'origine | refusé ; le surplus est une avance (409, 419), comme en 1477 |
| Solde repris | solde repris du compte, comme en 1477 | refusé |
| TVA | dette 4441 reprise + `aPayer` des périodes déclarées − paiements déjà saisis | accepté et signalé : l'argent est sorti, la banque le prouve |
| Acompte d'impôt, versement de TPU | aucune limite ; l'échéance vient du calendrier du paquet | signalé au-delà du montant proposé |
| Virement interne | aucune | AC-12 seulement |

Le paiement de TVA dit **quelle période** il règle. Une ligne de cahier corrigée ensuite peut rendre le paiement supérieur à la dette : on le montre, on
n'annule rien.

### 2. Correction : le contrôle `ARTICULATION_TVA` donnerait une fausse alerte

`controlerArticulationTva` (`controles.regles.ts`) exige « solde du 4441 = TVA à payer de l'année ». Dès le premier paiement, c'est faux. Il faut :
**solde du 4441 = dette reprise + TVA à payer de l'année − paiements de l'année**. De plus, avant les provisions, ce contrôle ne se tait que si le 4441 est
**absent** de la balance ; un paiement l'y fait entrer. La condition doit devenir « balance non provisionnée », sans regarder si le compte est là.

### 3. Réponses aux propositions

- **D-1478-1 : oui**, en deux fois. Ajouter à la première partie le **versement de TPU** : c'est l'impôt des plus petits clients, et le module fiscal a déjà
  son registre (`tpu-versement`), avec le même risque de double saisie que l'acompte.
- **D-1478-2 : oui, le 4441 débiteur en cours d'année, sans soldage mensuel.** Vérifié : `construireSoldageTva` crédite 4441 de la TVA à payer de toute l'année
  et la fusion fait la différence avec ce qui est payé. Rien n'est compté deux fois. Un soldage mensuel, lui, le serait. Une condition : le paiement va
  toujours au compte `due` du paquet fiscal, jamais en 443 ou 445 (sinon `SOLDE_TVA_DIVERGENT`). L'écran dit « TVA payée, soldée à la clôture » au lieu
  de montrer une créance sur l'État.
- **D-1478-3 : oui**, avec les conditions du point 5.
- **D-1478-4 : oui, mais pas tout compte de 1 à 5.** Refuser ceux qui ont déjà leur propre source : 443 et 445, les comptes de TVA et d'impôt du paquet, le
  résultat (13), les immobilisations et amortissements (2), les stocks (3), les dépréciations (29, 39, 49, 59) et la trésorerie (virement interne).

### 4. Réponses aux vérifications demandées

- **`provisions/appliquer` quand 441 porte déjà un paiement : juste.** `construireEcritureImpot` compare l'impôt dû à la charge **891**, pas au 441 ; les
  acomptes y sont supposés déjà comptabilisés (D-094-6). Le 441 ressort net. La TPU suit la même règle (charge 641, dette 441).
- **Limite à couvrir :** un acompte déjà saisi comme **dépense** en 641 ou 891, puis comme règlement, ferait sortir l'argent deux fois. La proposition d'AC-5
  regarde donc aussi les dépenses de même montant et de date proche, et prévient.
- **Comptes d'impôt :** ils se lisent dans le **paquet fiscal** (`due`, `detteImpot`, `detteTpu`), pas dans la liste par référentiel d'AC-2. Sinon le
  paiement et la provision peuvent viser deux comptes différents.
- **Acompte payé après la clôture :** le registre le range dans l'exercice de l'**impôt**, avec sa date de paiement à part. S'il est payé en janvier, il
  n'entre pas dans la balance de l'année passée : c'est le règlement d'un solde repris de la nouvelle année (1477).
- **Ordre des balances :** les balances dérivées ne servent pas de base à elles-mêmes. Un règlement ajouté après coup demande donc de refaire l'agrégation, puis
  inventaire, dotations et provisions, dans cet ordre, comme pour une vente ajoutée après coup. L'écran doit le dire dans les deux cas.
- **Régime synthétique :** la nature « payer la TVA » n'y est pas proposée, sauf pour une dette reprise.

### 5. Deuxième partie : à régler avant de la coder

- **TVA d'un bien immobilisé.** La déclaration ne lit que les cahiers, et une dépense doit être de classe 6. La TVA déductible d'une machine n'est donc déclarée
  nulle part. Si le registre l'apporte, la déclaration change : l'essai « même déclaration de TVA » ne vaut que **sans** achat de bien. Le registre ne porte
  aujourd'hui ni TVA ni mode de règlement.
- **Cession.** Elle touche la classe 8, donc le résultat : AC-3 ne la couvre pas. Elle s'écrit depuis le registre, pas depuis une nature du cahier.
- **Biens anciens.** Seuls ceux acquis **dans** l'exercice entrent par le registre. Les autres sont déjà dans les soldes repris.

### 6. Virement interne (AC-6)

- La ligne porte **deux dates**, sortie et entrée. Entre les deux, l'argent est sur le compte de virements de fonds (58). Une remise d'espèces du 31/12 reçue
  le 2 janvier est ainsi juste des deux côtés de la clôture.
- « Deux comptes différents » se juge sur les comptes de trésorerie du dossier, pas sur le numéro : deux banques peuvent partager le 521. Le virement ne change
  alors pas la balance, mais il sert au rapprochement.
- Le rapprochement doit pouvoir lier **un** virement à **une ligne de chaque** relevé, sans que la première interdise la seconde.

### 7. Client ou fournisseur de l'année (AC-9)

Le règlement est lié à **la ligne** et reprend le compte que cette ligne a mouvementé, même si le réglage des comptes a changé depuis. Une ligne qui a déjà un moyen
de paiement n'a plus rien à régler. Une ligne qui a un règlement ne peut plus recevoir de moyen de paiement, ni voir son montant passer sous ce
qui est réglé, sans annuler d'abord le règlement. Mettre à jour les deux dans la même transaction.

### 8. Essais à ajouter

- TVA payée en cours d'année, avant toute provision : acceptée. Après les provisions : le 4441 vaut la dette restante et `ARTICULATION_TVA` est vert.
- Client au régime synthétique : deux versements de TPU, puis les provisions. Le 641 vaut la TPU due, le 441 le reste à payer.
- Dernier acompte de l'année payé en janvier : absent de la balance de l'année passée.
- Virement parti le 31/12 et reçu le 2/01 : juste dans les deux exercices.
- Règlement partiel d'une vente et correction de cette vente au même moment, sur un vrai MongoDB.

---

## Livraison du poste 2 : première partie, serveur (2027-01-02)

Code : `balance-service` #247 (branche `MNV-1478`, sur `MNV-1437` #246). Non fusionnée. Écran : A. Seconde partie (emprunt, apport, retrait, biens immobilisés, comptes
libres) : C, rien n'en est codé.

| AC | État |
|:--:|---|
| AC-1 à 6, 9 | codés, avec les corrections de B (§1, 2, 3, 4, 6, 7) |
| AC-10 | codé pour « virement interne » et les paiements ; « apport » attend la seconde partie |
| AC-11 | même cahier, même verrou, même droit `balance:cahier:saisir` que STORY-1477 : l'effacement, l'export et le passage au journal suivent sans code de plus |
| AC-12 | codé : l'aperçu dit le premier jour où la caisse finit sous zéro, et de combien |
| AC-7, 8 | seconde partie |

### Contrat, pour l'écran

Toutes les routes sont sous `dossiers/:dossierId/cahiers/mouvements`. Montants en unités mineures.

| Route | Ce qu'elle fait |
|---|---|
| `GET a-proposer?exercice=` | tout ce qui reste à enregistrer, déjà rempli : `natures` possibles pour ce dossier, `tva[]` (`periode, aPayer, paye, reste`), `echeances[]` (`echeance, date, propose, verse`), `versementsAPorter[]` (déjà au module fiscal, pas aux cahiers), `factures[]` (200 au plus, `facturesTotal` exact), `virementsEnRoute[]`. `motifSansImpot` si l'impôt ne se calcule pas : le reste se propose quand même |
| `POST` | enregistre. Rend `mouvements[]` (une ligne, deux pour un virement arrivé) et `avertissements[]`, des phrases à afficher telles quelles |
| `POST virements/:virementId/arrivee` | `{exercice, date}` : l'argent parti est arrivé, dans cet exercice ou le suivant |
| `DELETE :id` | annule le mouvement **entier** : les deux côtés d'un virement, l'acompte né avec son paiement. Accepte aussi un règlement de STORY-1477 |

Corps du `POST` : `exercice`, `nature`, `date`, `montant`, `moyenPaiement`, puis selon la nature :

| `nature` | Champs propres |
|---|---|
| `TVA` | `periode` (`AAAA-MM`, premier mois). Une période d'avant l'exercice règle la dette reprise |
| `ACOMPTE_IMPOT` | `echeance` (`JJ-MM`), ou `versementFiscalId` seul : date, montant et échéance sont repris |
| `TPU` | `echeance` facultative, ou `versementFiscalId` |
| `FACTURE` | `ligneOrigine {cahier, ligneId}` ; sans `montant`, tout ce qui reste dû |
| `VIREMENT_INTERNE` | `de` et `vers` : chacun `compteTresorerieId` **ou** `moyenPaiement` ; `dateArrivee` si elle diffère, ou `enRoute: true`. Pas de `moyenPaiement` |

Refus à traduire, en plus de ceux de STORY-1477 :

| Code | Quoi montrer |
|---|---|
| `PEUT_ETRE_DEJA_SAISI` | `details.ou` = `MOUVEMENT`, `FISCAL` ou `DEPENSE`, avec `id` et `date`. « C'est un autre paiement » renvoie le même corps avec `confirmer: true`. Pour `FISCAL`, proposer d'abord de porter ce versement (`versementFiscalId`) |
| `REGLEMENT_SUPERIEUR_A_LA_FACTURE` | `details.reste` : proposer ce montant |
| `LIGNE_DEJA_REGLEE` (corriger ou supprimer une vente ou une dépense) | `details.motif` = `SUPPRESSION`, `MOYEN_PAIEMENT` ou `MONTANT`, `details.regle` |
| `VERSEMENT_AUX_CAHIERS` (supprimer un acompte ou une TPU au module fiscal) | `details.mouvementId` : mener au mouvement |
| `EST_UN_MOUVEMENT` (`DELETE reglements/:id`) | utiliser `DELETE mouvements/:id` |
| `ARRIVEE_SANS_EXERCICE` | proposer « encore en route » |

Rapprochement : un écart du relevé porte `mouvementsPossibles[]` ; l'écran ouvre le `POST` ci-dessus prérempli. L'ordre des balances à refaire est dit dans `avertissements`.

### Choix faits en écrivant, à relire par C et B

- **D-1478-5 : un virement est deux lignes du même cahier**, sortie et arrivée, liées, chacune avec sa date et **son exercice**, au compte 585. Un virement du 31/12 reçu le
  2/01 est donc juste des deux côtés, et chaque moitié se rapproche du relevé de son compte sans interdire l'autre.
- **D-1478-6 : annuler l'arrivée** tombée dans l'exercice suivant la retire seule (l'argent redevient « en route ») ; annuler le départ retire les deux, si aucun des deux exercices n'est clos.
- **D-1478-7 : le droit de saisir aux cahiers suffit** pour un acompte ou une TPU, bien que le versement fiscal naisse avec. Le supprimer au module fiscal demande toujours `balance:fiscal:calculer`.
- **D-1478-8 : on demande, on n'interdit pas.** Un paiement semblable (même geste le même jour ; versement fiscal de même montant et échéance ; dépense de même montant au
  compte de l'impôt à 10 jours près) est refusé une fois, puis accepté avec `confirmer`.
- **D-1478-9 : `ARTICULATION_TVA`.** La formule de B est appliquée. Le contrôle se tait avant les provisions dès que le 4441 est absent **ou** qu'il porte une dette reprise ou un paiement. Sans
  l'un ni l'autre, il juge comme avant : une balance importée de Sage garde son contrôle.
- **D-1478-10 : la caisse se juge le soir**, pas entre deux opérations du même jour.
- **Limite connue :** si une correction de dates (STORY-1437) fait passer une vente dans un autre exercice que son règlement, le reste de ce compte n'en tient pas compte.
- **Limite connue :** un acompte saisi **au module fiscal après** l'avoir payé aux cahiers n'est pas arrêté là-bas ; il se voit, l'échéance étant versée deux fois.

### Essais

Suites complètes jouées. Seuls rouges restants, déjà rouges sans ce changement : `referentiel-assets-coherence` (1, unitaire), `suggestion` (1) et `referentiel` (2), HTTP.
Gestes simultanés prouvés sur un vrai MongoDB : deux règlements de la même vente, règlement pendant une suppression, double clic sur un acompte, versement porté pendant qu'on
le supprime au fiscal, deux arrivées du même virement.

**Pas fait :** l'essai « année complète d'un petit client » d'un seul tenant (ses morceaux sont essayés un par un, sans emprunt ni véhicule), Docker, et la correction simultanée
du **montant** d'une vente pendant son règlement (c'est la suppression simultanée qui est jouée ; la correction passe par la même garde, essayée seule).

