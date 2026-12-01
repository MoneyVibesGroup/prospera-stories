# STORY-1143 : La facture émise et l'avoir proposent leur écriture de vente

Status: done — **livrée le 2026-12-01** : prospera-comptabilite-service **#26** (`dev` `7278bd2`), platform-catalog-service
**#101** (`dev` `f9de883`) ; fiche et contrat annoncés avant la fusion du code (stories **#1137**, manifeste **#1140**) ;
voir « Livraison ». Lot 8 de B, n° 4,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 4 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-271 · **Points :** 8 · **Dépôts :** `prospera-comptabilite-service` (tout sauf `import-ecritures` et
`automatisation`, à D) ; `platform-catalog-service` (recopie du manifeste `comptabilite` 0.9.0) ; `prospera-stories`
(source du manifeste). **Aucun droit neuf, aucun fait publié neuf ; deux faits consommés.**
**Sources :** `epics-comptabilite-complements-2026-11-26.md` (§3 règles communes ; STORY-1143, AC-1 → AC-6) ;
`frontend-stories/FE-159.md` (« Routes », « Écarts » 1 → 7) ; journal de A « → B (30/11, FE-166 → 172) » et « → D (30/11,
FE-173 → 178) » point 5 ; journal de B, D-L8B-3 point 3 ; fiches STORY-1147 (`PERIODE_CLOSE`, report d'un geste) et 1148
(brouillard bloquant) ; schémas `facturation.facture.emise@1` et `facturation.avoir.emis@1` de `prospera-ventes-service`
(`origin/dev` `dcb5d3b`) ; copie de 1136 dans `prospera-paiement-service` (patron) ; code relu sur `origin/dev` de la
comptabilité **`8f37b1d`**.

---

## Pourquoi

Une facture inscrite d'un lot déposé (1097) arrive au brouillard ; une facture **émise** par Prospera (le module
`facturation` de `prospera-ventes-service`) n'y arrive pas : le comptable la ressaisit. 1143 fait de chaque facture émise
et de chaque avoir une **écriture proposée** au journal des ventes, jamais validée sans un humain.

## Ce qui existait (relu avant d'écrire)

- La comptabilité ne lit **aucun fait de `ventes`** ; elle consomme l'état publié et les retours du hub de balance.
- Une écriture porte `provenance` (`PROPOSE_PAR_LA_MACHINE` depuis 1097), **ni `origine` ni fait source** ;
  `GET …/ecritures` ne filtre que par journal (FE-159 « Routes », demande de A FE-166 → 172).
- Toute écriture exige une pièce justificative et un auteur humain ; la clôture d'un exercice (970) se donne déjà une
  pièce interne (`CLOTURE-<id>`). La saisie résout l'exercice chez `dossier-service` **avec le jeton du membre** : un
  consommateur Kafka n'en a pas. Localement : la tenue (`tenues_exercices`, début seulement), le plan de journaux arrêté
  (référentiel, journal `VENTES`), le plan du dossier, les tiers, la chaîne de piste (mois clos, sceau).
- `comptes-de-facturation@1` (1097) déclare le collectif client (411) ; **aucune table nature → compte de produit**.
- Le plan SN (`syscohada-revise@2.4`, 1142) a 7011 → 7078 et 4431, 4432, 4433.
- **`facturation.facture.emise@1` ne porte ni lignes, ni TVA par taux, ni NIF, ni dossier** (17 champs requis :
  montants HT, TVA, TTC seulement). `facturation.avoir.emis@1` porte ses lignes (sans nature) et sa TVA par taux, ni NIF
  ni dossier. Aucun article de `ventes` n'a de nature comptable.

## Comment une facture trouve son dossier (⚠ contrat, → D pour 1189)

La comptabilité est celle d'un **dossier** d'un cabinet ; la facture est émise par l'**organisation de la PME**
(`organisationId` du fait), qui n'est pas celle du cabinet. Le lien se pose **côté ventes** (1189 de D, plan §2 n° 19 :
« la PME est rattachée au dossier de son cabinet ; ses faits portent ce dossier ») :

1. **D pose `dossierId`** (24 hexadécimaux, facultatif, ajout BACKWARD) sur `facturation.facture.emise@1` et
   `facturation.avoir.emis@1` (et sur le fait d'encaissement que lira 1144), **seulement** pour une organisation
   rattachée par le cabinet de ce dossier. La comptabilité fait confiance au producteur (topic de `ventes`) ;
2. la comptabilité accepte le fait si **le dossier est tenu chez elle** (une tenue d'exercice existe pour ce `dossierId`) ;
   elle en tire l'organisation du **cabinet** (celle de la tenue), jamais celle du fait ;
3. un fait **sans `dossierId`** (tout ce que `ventes` émet aujourd'hui) est reçu, gardé, et reste `EN_ATTENTE`
   (`DOSSIER_NON_RATTACHE`) : rien n'est perdu, il est proposé au premier rejeu qui le porte. Un dossier inconnu ici :
   `EN_ATTENTE` (`DOSSIER_INCONNU`).

**Ce que D est prié de poser (facultatif, ajouts seuls, dans 1189)**, lu par 1143 dès qu'il est là :
- `dossierId` (les deux faits) ;
- `client { nom, nif }` (les deux faits ; `nif` tel qu'imprimé, `null` si inconnu) : l'auxiliaire est créé avec son NIF
  (AC-3) ;
- sur `facture.emise@1` : `lignes[]` de la forme de l'avoir (`ligne`, `articleId`, `quantite`, `prixUnitaireHtMineur`,
  `tauxTvaPourDixMille`, `montantHtMineur`) et `tva[]` par taux (`tauxTvaPourDixMille`, `baseHtMineur`, `montantMineur`),
  comme `Facture.lignes` et `Facture.tva` de `ventes` ;
- sur chaque ligne des deux faits : `nature` (la nature de vente de l'article, une valeur de `NATURES_DE_VENTE` :
  `MARCHANDISES`, `PRODUITS_FINIS`, `PRODUITS_INTERMEDIAIRES`, `PRODUITS_RESIDUELS`, `TRAVAUX`, `SERVICES`,
  `PRODUITS_ACCESSOIRES`), `null` si l'article n'en déclare pas.

Sans ces champs, la proposition est faite quand même, **incomplète** : une ligne de produit et une ligne de TVA
`IMPUTATION_A_CHOISIR` (le comptable choisit, FE-159 « Il manque un compte »).

## Contrat annoncé avant la fusion du code (2026-12-01)

**Faits consommés** (copies à l'octet dans `contrat/consommes/`, empreintes dans `contrat/ORIGINE-DES-SCHEMAS.json`,
patron de 1136) : `facturation.facture.emise@1`, `facturation.avoir.emis@1` (topics `facturation.facture.emise`,
`facturation.avoir.emis`, groupe `comptabilite-flux-de-ventes`, `fromBeginning`). Le lecteur lit les champs requis et,
s'ils sont là, les ajouts ci-dessus ; un message illisible est ignoré (journalisé), jamais rejoué.

**L'écriture** (`GET …/ecritures`, `GET …/ecritures/{id}`, ajouts) :
- `origine` : `SAISIE` (tout ce qui existe et toute saisie d'un humain), `FLUX` (1143 → 1146), et, réservés pour D,
  `IMPORT`, `REGLE`, `RECURRENTE`, `MODELE` ; jamais absent de la vue ;
- `fait` (sur une écriture `FLUX`) : `{ type: FACTURE_EMISE | AVOIR_EMIS, id, reference, organisationId, eventId,
  facture? { id, reference, ecritureId? } }` — le lien vers la facture (et, pour un avoir, vers la facture créditée et
  l'écriture proposée pour elle) ;
- `complete` (booléen) ; sur une ligne, `aChoisir { code: IMPUTATION_A_CHOISIR, motif, nature?, compteAttendu? }`, et
  alors **`compte` absent** de la ligne (`motif` : `NATURE_INCONNUE`, `NATURE_SANS_COMPTE`, ou le refus du plan du
  dossier : `COMPTE_INCONNU`, `COMPTE_MASQUE`, `COMPTE_DESACTIVE`, `COMPTE_SANS_RACINE`) ;
- la pièce justificative d'une écriture `FLUX` est interne, comme celle d'une clôture : `pieceId` `VENTES-FACTURE-<id>` ou
  `VENTES-AVOIR-<id>`, `type` `FACTURE_EMISE` ou `AVOIR_EMIS`, `documentId` = l'identifiant de la facture ;
  `saisiePar` = `flux:facturation` (aucun humain n'a saisi ; l'humain s'engage en validant).

**Filtres de `GET …/ecritures`** (ajouts, facultatifs) : `origine` (une ou plusieurs, séparées par des virgules, parmi
les six), `fait` (`FACTURE_EMISE`, `AVOIR_EMIS`), `statut` (`BROUILLARD`, `VALIDEE`).

**Routes neuves** (aucun droit neuf) :

| Route | Droit | Réponse |
|---|---|---|
| `POST /dossiers/{d}/exercices/{e}/ecritures/{id}/imputation` `{ ligne, compte }` | `comptabilite:ecriture:saisir` | 200 l'écriture ; la ligne n° `ligne` (1, 2…) reçoit `compte` (plan du dossier), `aChoisir` part ; la provenance devient `CHOISI_PAR_L_UTILISATEUR` ; piste `IMPUTATION_CHOISIE` |
| `GET /dossiers/{d}/flux` (`?statut=EN_ATTENTE,IGNORE,PROPOSE`) | `comptabilite:dossier:consulter` | 200 les faits reçus pour ce dossier (200 au plus), avec leur statut, motif, écriture |
| `POST /dossiers/{d}/exercices/{e}/flux/reprise` `{ reporter? }` | `comptabilite:ecriture:saisir` | 200 `{ resultats[] }` : chaque fait `EN_ATTENTE` du dossier daté dans l'exercice est proposé ; `reporter: true` porte au premier jour ouvert ceux d'un mois clos (`dateDOrigine`) |

**Refus** : la validation (`POST …/validation`) d'une écriture incomplète rend **422 `IMPUTATION_A_CHOISIR`**
(`details.lignes`) ; l'imputation : 404 `ECRITURE_INTROUVABLE`, 409 `ECRITURE_VALIDEE_INALTERABLE`, 422
`LIGNE_INCONNUE`, `LIGNE_DE_TIERS` (la ligne du client ne se change pas ici), et les refus du plan (`COMPTE_INCONNU`…).

**Manifeste `comptabilite` 0.9.0** (ajouts) : `consomme` += `facturation.facture.emise@1`, `facturation.avoir.emis@1` ;
`routesLectureSeule` += `GET /api/v1/dossiers/{dossierId}/flux`. Collection neuve `faits_de_flux` (au plan d'effacement
C13). **Fichiers communs (D-L8-1)** : `app.module.ts` (le module `flux`), le manifeste, le plan d'effacement ; aucune
migration ; rien dans `import-ecritures` ni `automatisation`.

## Ce qui doit être vrai à la fin

| AC | Critère | Où |
|---|---|---|
| AC-1 | Facture émise, dossier tenu au journal ⇒ écriture proposée au journal des ventes : débit du client auxiliaire (collectif 411), crédit des produits par nature, crédit de la TVA facturée **par taux** (443x), à la date de la facture, son numéro en référence | `ecriture-de-vente.spec.ts`, socle `flux` |
| AC-2 | Avoir ⇒ l'écriture inverse, liée à la facture (`fait.facture`) ; un avoir partiel ne contrepasse que son montant | idem |
| AC-3 | Client trouvé par la référence de la vente (`ventes`, organisation + `tiersId`), sinon par NIF, sinon créé avec son NIF ; jamais deux clients au même NIF dans un dossier | `registre-des-tiers.spec.ts`, socle |
| AC-4 | Nature imputée par la table `imputation-des-flux@1` résolue sur le plan du dossier ; sinon ligne `IMPUTATION_A_CHOISIR`, jamais de compte de repli ; la validation refuse une écriture incomplète | `imputation-des-flux.spec.ts`, socle |
| AC-5 | Un fait reçu deux fois (rejeu complet du topic) ⇒ une seule proposition | socle `flux` (rejeu des deux topics) |
| AC-6 | Équilibre vérifié avant le brouillard ; TTC de l'écriture = TTC de la facture (facture à deux taux) | `ecriture-de-vente.spec.ts`, socle |
| 1147 | Facture d'un mois clos : jamais au brouillard en silence ; `EN_ATTENTE` `PERIODE_CLOSE`, puis report d'un geste | socle `flux` |
| 1148 | La proposition est un brouillard : la clôture du mois la voit (`BROUILLARDS_A_VALIDER`) | socle `flux` |

## Décisions retenues par défaut (contestables)

- **D-1143-1 — Le dossier vient du fait** (`dossierId`, posé par `ventes` pour une organisation rattachée, 1189) ; la
  comptabilité exige que le dossier soit tenu chez elle et prend l'organisation du cabinet de sa tenue. Un rattachement
  déclaré dans la comptabilité aurait doublé celui de 1189.
- **D-1143-2 — Tout fait est gardé** (`faits_de_flux`, une entrée par `(type, organisation émettrice, id)`) avec son
  statut : `PROPOSE` (l'écriture), `EN_ATTENTE` (motif : `DOSSIER_NON_RATTACHE`, `DOSSIER_INCONNU`,
  `EXERCICE_NON_OUVERT`, `BORNES_INCONNUES`, `PERIODE_CLOSE`, `EXERCICE_CLOS`, `JOURNAL_DES_VENTES_ABSENT`,
  `COMPTE_CLIENT_REFUSE`, `TIERS_EN_CONFLIT`) ou `IGNORE` (motif : `TENU_AUX_CAHIERS` — l'épic : « ignore les faits,
  sans erreur » —, `REFERENTIEL_SANS_TABLE`, `DEVISE_NON_TENUE`, `PERIMETRE_FREELANCE`, `FAIT_INCOHERENT`). Un fait
  `PROPOSE` ou `IGNORE` n'est jamais retraité (AC-5) ; un fait `EN_ATTENTE` est retenté à chaque rejeu et par la reprise.
- **D-1143-3 — L'exercice se résout sans `dossier-service`** : la tenue du dossier dont le début est le plus proche avant
  la date ; sa fin est gardée désormais à l'ouverture (`finExercice`, ajout sur la tenue) ; à défaut, la veille du début
  de la tenue suivante ; sinon `BORNES_INCONNUES` (la reprise, faite par un humain, lit les bornes chez
  `dossier-service`). Un exercice clos chez `dossier-service` mais pas scellé ici reçoit la proposition ; sa validation
  le refusera (`EXERCICE_CLOS`), comme aujourd'hui.
- **D-1143-4 — La date de l'écriture est le jour UTC de `emiseLe` / `emisLe`** (Lomé est à UTC+0). La référence de la
  ligne du client est le numéro de la facture (pour l'avoir : celui de la facture créditée, que le lettrage rapproche)
  s'il suit le motif des références (`MOTIF_REFERENCE`) ; sinon pas de référence, le numéro reste au libellé et au fait.
- **D-1143-5 — La table `imputation-des-flux@1`** (donnée du service, version 1, `a-valider-par-expert`, source : plan
  SYSCOHADA révisé, `syscohada-revise@2.4`) : SN seul (comme `comptes-de-facturation@1`, AC-6 de 1097 ; SMT, système
  minimal de trésorerie, n'enregistre pas la créance) ; journal de nature `VENTES` du plan arrêté ; par nature :
  `MARCHANDISES` 7011 / 4431, `PRODUITS_FINIS` 7021 / 4431, `PRODUITS_INTERMEDIAIRES` 7031 / 4431, `PRODUITS_RESIDUELS`
  7041 / 4431, `TRAVAUX` 7051 / 4433, `SERVICES` 7061 / 4432, `PRODUITS_ACCESSOIRES` 7078 / 4432 (« dans la Région » :
  la vente d'une PME du Togo ; « hors Région » se choisit à la ligne). Le collectif client vient de
  `comptes-de-facturation@1` (411). Validée au démarrage contre le plan publié.
- **D-1143-6 — La TVA par taux** : une ligne de TVA par (taux, compte de TVA). Quand des natures d'un même taux ont des
  comptes de TVA différents (4431 et 4432), la TVA du taux se répartit au prorata du HT, **à l'unité entière, plus
  forts restes** (égalité : le plus fort HT, puis l'ordre des comptes) ; la somme est exacte. Une facture sans `tva[]` :
  une ligne de TVA `IMPUTATION_A_CHOISIR` (la nature décide du compte).
- **D-1143-7 — L'avoir** : ses lignes (nature de la ligne, sinon celle de la ligne de même numéro de la facture reçue) ;
  un avoir sans ligne (`MONTANT`) : une ligne de produit par taux, de la nature de la facture à ce taux si elle est
  unique. Débit des produits et de la TVA, crédit du client, du montant de l'avoir seul (AC-2). La facture inconnue ici :
  l'avoir est proposé quand même, sans `fait.facture.ecritureId`.
- **D-1143-8 — Un fait incohérent n'est jamais « arrangé »** : lignes ≠ HT, `tva[]` ≠ TVA, HT + TVA ≠ TTC ⇒ `IGNORE`
  `FAIT_INCOHERENT` (détails gardés, journalisé) ; l'équilibre est vérifié par `verifierPiece` avant le brouillard.
- **D-1143-9 — Le client** : par `referenceExterne { systeme: 'ventes', id: '<organisation émettrice>:<tiersId>' }`,
  sinon par NIF parmi les **clients** du dossier (un fournisseur au même NIF reste un autre auxiliaire), sinon créé
  (code `V` + 10 hexadécimaux de l'empreinte de la référence, nom du fait sinon « Client <tiersId> », NIF s'il suit
  `MOTIF_NIF`), provenance `PROPOSE_PAR_LA_MACHINE`, créé par `flux:facturation`. Un code déjà pris par un autre tiers :
  `EN_ATTENTE` `TIERS_EN_CONFLIT`.
- **D-1143-10 — Qui propose** : l'écriture `FLUX` est `saisiePar: 'flux:facturation'`, provenance
  `PROPOSE_PAR_LA_MACHINE` ; la piste reçoit `ECRITURE_PROPOSEE` (auteur technique `flux:facturation`, proposition
  `REGLE`, capacité `comptabilite/imputation-des-flux@1`). La machine n'engage personne : l'humain s'engage à la
  validation (`ECRITURE_VALIDEE`, son identifiant), comme Q3 le veut ; choisir un compte la fait passer en
  `CHOISI_PAR_L_UTILISATEUR`.
- **D-1143-11 — Mois clos (1147)** : la proposition consigne avec les dates de l'écriture ; un mois clos lève
  `PERIODE_CLOSE` dans la transaction, la proposition n'est pas écrite, le fait reste `EN_ATTENTE` `PERIODE_CLOSE`. Le
  report se fait d'un geste (`POST …/flux/reprise { reporter: true }`), au premier jour ouvert, la date de la facture en
  `dateDOrigine` (D-1147-9). Jamais de redatation silencieuse.
- **D-1143-12 — Le brouillard bloque la clôture (1148)** : une proposition est un brouillard comme un autre ; une
  proposition incomplète aussi. Le comptable la complète (imputation), la valide, ou l'abandonne ; **une proposition
  abandonnée ne revient pas** (le fait reste `PROPOSE`).
- **D-1143-13 — Une écriture par fait** : index unique partiel `(organisation, dossier, fait.type, fait.id)` sur les
  écritures, en plus de l'état du fait : deux traitements concurrents (rejeu et reprise) n'écrivent qu'une écriture.
- **D-1143-14 — `origine` est stockée sur les écritures neuves** (`FLUX`) ; une écriture sans `origine` se lit `SAISIE`,
  et le filtre `origine=SAISIE` la trouve. `IMPORT`, `REGLE`, `RECURRENTE`, `MODELE` sont acceptés par le filtre et le
  schéma, posés par les modules de D.
- **D-1143-15 — Une facture de freelance** (`perimetre` `FREELANCE:…`) n'est pas une vente de la société (AD-31) :
  `IGNORE`. Une devise que la comptabilité ne tient pas (hors XOF, XAF) : `IGNORE`.

## Réponse aux « Écarts » de FE-159 (D-L8B-3)

1. *Backend et table d'imputation* : servis pour la facture et l'avoir (table `imputation-des-flux@1`, D-1143-5) ;
   encaissement (1144), dotations (1146), paie (1145) suivent.
2. *Faits à publier* : facture et avoir sont publiés par `ventes` (D) ; ce qui manque au fait est demandé à D (« → D »).
   **Les factures d'honoraires du cabinet** (`cabinet-service`, 1090 de C) ne passent pas par 1143 tant qu'elles ne
   publient pas ce fait : nommé, à décider entre C et D (rien n'est inventé ici).
3. *Validation en lot* : **écart nommé** — pas de route de lot dans 1143 ; l'écran boucle sur `POST …/validation`, qui
   refuse nommément `IMPUTATION_A_CHOISIR`. Les actions en masse (FE-171, `…/ecritures/actions-en-masse`) sont à D.
4. *« Qui a validé »* : `valideePar` reste l'identifiant ; le nom est résolu par l'écran (écart de C et D, inchangé).
5. *Le droit* : aucun droit neuf ; « passer » = `comptabilite:ecriture:valider`, « compléter » =
   `comptabilite:ecriture:saisir`.
6. *Lettrage* : la référence de la ligne du client (numéro de la facture, aussi sur l'avoir) permet à la règle de 969 de
   le proposer ; 1144 le propose à l'encaissement.
7. *Bientôt* : rien de promis par 1143.

Pour FE-166 → 172 (demande de A) : `GET …/ecritures` porte `origine` et `fait`, et filtre par `origine` (six valeurs),
`fait` et `statut`.

## Livraison (2026-12-01)

- **comptabilité #26** : `dev` **`7278bd2`** (avec `40e626a`, `ef4915e`, `4d0ba17`) ; `headRefOid` `dc268de`, arbres
  identiques ; aucune PR de D en vol dans le dépôt. Module `src/flux/` ; `contrat/consommes/` (sha256 `347768e1…` facture,
  `fe88f304…` avoir, celle de 1136) ; la table s'appelle `imputation-des-flux-declaree.json` (jest résout un `.json` avant
  un `.ts` de même nom).
- **catalogue #101** : `dev` **`f9de883`** (`headRefOid` `629ea0e`) : `comptabilite` 0.9.0, seul manifeste changé (la #100
  est fermée : `financement` 0.3.0 était déjà sur `dev` par l'ordre « f »). Source : stories **#1140** (`main` `9fdd126`).

### Preuves

- Node 25 (doublure du client Kafka) : 84 suites, 82 vertes, 1 270 tests (les 2 rouges du poste : copies épinglées du
  checkout partagé) ; Node 24 (image `verification`) : **84/84 suites, 1 272 tests** ;
- `compose up` : service sain ; socle sur pile `grp-b` neuve : 7 suites existantes, 128 tests verts (`periodes`,
  `controles`, `ecritures`, `validation`, `tiers`, `tenue`, `factures`) ; suite neuve **`flux` 13/13** (repasse seule) :
  facture à deux taux, client créé avec son NIF, rejeu (3 réceptions, 1 écriture), même NIF ⇒ même client, facture sans
  lignes incomplète ⇒ 422 puis imputation puis validation `VE-000001`, avoir partiel lié, filtres, sans dossier puis
  republié, dossier inconnu, tenu aux cahiers, février bloqué par ses brouillards (1148), puis clos : `PERIODE_CLOSE`,
  reprise sans geste, puis `reporter` au 1er mars (1147) ;
- mutation **27/27** sur assertion (`ecriture-de-vente`, lecteur, filtres, `exigerComplete`, vue, `imputer`, table, NIF) ;
  deux gardes équivalentes retirées ; lint 0, `tsc` 0 ; catalogue : garde verte (48), suites `manifeste` 81/81.
- Verrou Docker : 06:43 → 06:51, 06:52 → 06:54, 06:54 → 06:56 ; rendu, aucun conteneur `grp-b` ; C et D prévenus.

### Écarts à l'annonce

- Aucun sur le contrat. La validation renvoie `details { nombre, lignes, motifs }` (chaînes : les détails d'un refus sont
  plats) au lieu d'une liste.
- Le consommateur ne lit pas l'état publié du cabinet (un fait est proposé même si le module n'est pas `EN_SERVICE` ;
  les routes, elles, restent gardées) : nommé.

## Hors périmètre (nommé)

- La table d'imputation propre à un dossier ou à un cabinet (les règles de 1203 → 1204 de D) ; la mémoire des choix sur
  les flux.
- Une proposition qui retient le compte choisi par le comptable sur la facture pour imputer l'avoir.
- Les factures d'honoraires du cabinet (Écart 2) ; la comptabilité du cabinet lui-même (un dossier à son nom).
- Un fait reçu avant 1189 reste `DOSSIER_NON_RATTACHE` jusqu'à ce que `ventes` le republie avec son dossier.
