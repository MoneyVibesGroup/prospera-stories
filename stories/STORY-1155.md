# STORY-1155 : Le mobile money a son journal et ses comptes, par portefeuille

Status: done — **livrée le 2026-12-01** : prospera-comptabilite-service **#34** (`dev` `bc1214b`) et **#33**
(socle `cloture` stabilisé, `dev` `8242f19`) ; catalogue **#112** (`dev` `9d880ae`) ; source du manifeste stories
**#1197** ; fiche et contrat annoncés avant le code (stories **#1187**). Lot 8 de B, n° 9,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 9 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-273 · **Points :** 5 · **Dépôt :** `prospera-comptabilite-service` (hors `import-ecritures` et
`automatisation`, à D). **Dépend de :** STORY-1142 (compte 552 au plan publié, comptabilité #23).
**Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1155, AC-1 → AC-5 ; STORY-1144, AC-1) ;
`frontend-stories/FE-162.md` (attendu 3, AC-3, routes « à confirmer », « Écarts » 1, 3, 6, question 5) ; FE-163
(écart 2 : la règle « paiement vers un portefeuille ouvert dans le mois » de 1157 lit les portefeuilles) ; fiches
STORY-1142 (« 1155 posera la convention de numérotation »), 1144 (D-1144-2 : le canal donne le compte ; mobile money
en `552` au journal de banque « jusqu'à 1155 »), 1153 (D-1153-1 : `JAMAIS_CREDITEUR` lit `55`), 1154 (AC-5 : la remise
par le 585, déjà vraie par 1148), 961 (plan de journaux versionné, exercices ouverts gardent le leur), 1095 (plan
propre du dossier) ; code relu sur `origin/dev` de la comptabilité **`f1df6dd`**.

---

## Pourquoi

Chaque portefeuille de monnaie électronique de l'entreprise (Mixx by Yas, Moov Money, un autre opérateur déclaré) a son
compte, son journal et ses frais. Changer le numéro de réception est une fraude décrite par le livre : un numéro ne se
modifie pas, il se ferme et un autre s'ouvre, à la piste.

## Ce qui existait (relu avant d'écrire)

- `plans-de-journaux@1` (961) : SN version 1, six journaux (AC, VE, BQ, CA, OD, AN) ; natures fixées dans le code, une
  nature hors de la forme du plan est refusée au démarrage ; le plan est **arrêté** à l'ouverture de l'exercice et ne
  change plus (append-only).
- Plan propre du dossier (1095) : **comptes du dossier** (subdivisions d'une racine du plan publié) et **journaux du
  dossier** (`ACHATS`, `VENTES`, `TRESORERIE`, `OD`, compte de trésorerie facultatif), versionnés, actes du dossier en
  ajout seul ; la saisie, la validation et la numérotation admettent déjà un journal du dossier actif
  (`exigerLeJournal`, `NumerotationService`) et refusent un compte ou un journal désactivé (`COMPTE_DESACTIVE`,
  `JOURNAL_DESACTIVE`).
- Plan publié (1142) : SN et SMT portent `552` « Monnaie électronique - téléphone portable », `6317` « Frais sur
  instruments monnaie électronique », `7072` « Commissions et courtages », `585` « Virements de fonds » ; dans SFD-BCEAO
  et CIMA, `552` est un autre compte (réserves, titres).
- 1144 : `imputation-des-flux@1` SN version 3 — `MOBILE_MONEY` ⇒ trésorerie `552`, journal `BANQUE`, frais `6317`.
- 1153 / 1148 : `JAMAIS_CREDITEUR` (préfixes `57`, `55`) refuse la sortie qui rend un compte créditeur et la signale à
  la clôture ; `VIREMENTS_INTERNES_NON_SOLDES` (585) **bloque** la clôture du mois.
- **Rien** : ni portefeuille, ni nature `MONNAIE_ELECTRONIQUE`, ni compte de commissions dans la table.

## Contrat annoncé avant le code (2026-12-01)

Routes neuves (OpenAPI vivant, A génère ses types) :

| Route | Droit | Ce qu'elle fait |
|---|---|---|
| `GET /api/v1/dossiers/{d}/portefeuilles` | `dossier:consulter` | tous les portefeuilles du dossier, ouverts et fermés |
| `POST /api/v1/dossiers/{d}/exercices/{e}/portefeuilles` | `ecriture:saisir` | ouvrir (201) : compte, journal, actes, piste |
| `POST /api/v1/dossiers/{d}/exercices/{e}/portefeuilles/{id}/fermeture` `{ motif }` | `periode:cloturer` | fermer (200), solde nul exigé |

- Corps d'ouverture : `{ operateur: MIXX_BY_YAS | MOOV_MONEY | AUTRE, operateurDeclare? (exigé pour AUTRE, interdit
  sinon), numeroMarchand, titulaire: ENTREPRISE, nomDuTitulaire }`.
- Vue : `{ id, rang, operateur, operateurDeclare?, libelleOperateur, numeroMarchand, titulaire, nomDuTitulaire, compte,
  journal, statut (OUVERT | FERME), ouvertLe, ouvertPar, exerciceDOuverture, fermeture { motif, le, par, exerciceId } |
  null, imputation { frais, commissions, virementsInternes } }`.
- Refus neufs : 422 `TITULAIRE_NON_ENTREPRISE`, `NUMERO_MARCHAND_INVALIDE`, `OPERATEUR_A_DECLARER` ; 409
  `MONNAIE_ELECTRONIQUE_NON_DECLAREE` (référentiel sans `552` de monnaie électronique), `PORTEFEUILLE_DEJA_OUVERT`,
  `PORTEFEUILLES_EPUISES`, `PORTEFEUILLE_FERME`, `PORTEFEUILLE_NON_SOLDE` (`details { compte, solde, brouillards,
  aNouveauxPasses }`), `ELEMENT_D_UN_PORTEFEUILLE` ; 404 `PORTEFEUILLE_INTROUVABLE`.
- `plans-de-journaux@1` : nature **`MONNAIE_ELECTRONIQUE`** ajoutée (facultative dans la forme « partie double »,
  interdite dans la forme « trésorerie ») ; **SN version 2** = la version 1 plus le journal `MM` « Journal de monnaie
  électronique ». SMT, SFD-BCEAO, CIMA inchangés.
- Plan du dossier : un journal du dossier peut être de type **`MONNAIE_ELECTRONIQUE`** (seul un portefeuille en crée
  un ; la route de création d'un journal propre ne l'accepte pas). FE-162 et la vue du plan le montrent tel quel.
- `imputation-des-flux@1` SN **version 4** : `encaissements.MOBILE_MONEY.journal` = `MONNAIE_ELECTRONIQUE` ; section
  neuve `monnaieElectronique { racine: 552, frais: 6317, commissions: 7072, virementsInternes: 585 }`.
- Collection neuve `portefeuilles` (plan d'effacement C13). **Aucun droit neuf, aucun fait publié ni consommé neuf.**
  Manifeste **0.13.0** (route de lecture), recopié au catalogue.
- **Fichiers communs (D-L8-1)** : `app.module.ts` (module `portefeuilles`), manifeste ; aucune migration,
  `package.json` inchangé.

## Ce qui doit être vrai à la fin

1. AC-1 : un portefeuille déclaré (opérateur, numéro marchand, titulaire = l'entreprise) ouvre, dans la même
   transaction, un compte du dossier sous `552` et un journal du dossier de nature `MONNAIE_ELECTRONIQUE` portant ce
   compte ; saisir, valider et numéroter dans ce journal marche ; un titulaire autre que l'entreprise est refusé.
2. AC-2 : SN version 2 déclare la nature par ajout ; un exercice ouvert avant garde sa version 1 (sans `MM`) ; le
   journal du portefeuille, du dossier, y est admis dès l'ouverture.
3. AC-3 : frais de l'opérateur en `6317`, commissions perçues en `7072`, lus de la table ; un encaissement par mobile
   money va au compte et au journal du portefeuille quand le dossier en a un seul ouvert.
4. AC-4 : un transfert vers la banque passe par le 585 en deux écritures ; le 585 non soldé bloque la clôture du mois
   (1148) ; le portefeuille ne devient jamais créditeur (1153).
5. AC-5 : aucune route ne change le numéro ; fermer exige un solde nul, désactive le compte et le journal, et s'écrit
   à la piste de l'exercice et aux actes du dossier ; rouvrir le même numéro crée un autre portefeuille (autre compte,
   autre journal).
6. Preuves : unitaires, socle `grp-b` (`portefeuilles` neuf, `journaux`, `flux-paiement`, `plan-du-client`), Node 24,
   mutation sur les règles neuves.

## Décisions retenues par défaut (contestables)

- **D-1155-1 — Le portefeuille est un élément du plan du dossier** : son compte est un compte du dossier, son journal un
  journal du dossier (1095), pas un journal ajouté au plan arrêté de l'exercice. Un portefeuille vit plus longtemps
  qu'un exercice ; le plan arrêté reste intouché (règle de 961) et le journal sert dès l'ouverture, même dans un
  exercice ouvert en SN version 1.
- **D-1155-2 — Numérotation** (1142 : « 1155 posera la convention ») : le rang du portefeuille dans le dossier (01 → 99)
  donne le compte `5520<rang>` (`552001`, `552002`…) et le journal `MM<rang>` (`MM01`…). Un rang n'est jamais repris ;
  si le compte ou le code est déjà pris (modèle du cabinet, dossier), le rang suivant libre ; au-delà de 99 :
  `PORTEFEUILLES_EPUISES`. La forme « 552-01 » de la maquette n'est pas un numéro.
- **D-1155-3 — SN version 2 déclare un journal `MM` général**, de nature `MONNAIE_ELECTRONIQUE` (AC-2 : la nature entre
  au plan par ajout) : il reçoit ce qui n'a pas de portefeuille désigné. La nature est **facultative** dans la forme
  « partie double » et **interdite** dans la forme « trésorerie » (SMT : le journal TR seul, D-973-3 ; un journal du
  dossier de type `MONNAIE_ELECTRONIQUE` n'y est pas admis, le compte reste saisissable au journal TR).
- **D-1155-4 — Référentiels** : un portefeuille s'ouvre dans un dossier de la famille SYSCOHADA (SN, SMT : `552` est la
  monnaie électronique) ; SFD-BCEAO et CIMA : 409 `MONNAIE_ELECTRONIQUE_NON_DECLAREE` (leur `552` est un autre compte).
- **D-1155-5 — Titulaire** : `titulaire` vaut `ENTREPRISE` et rien d'autre (422 `TITULAIRE_NON_ENTREPRISE`) ;
  `nomDuTitulaire` est le nom de l'entreprise tel qu'il figure chez l'opérateur, écrit par le cabinet. Aucun champ ne
  désigne une personne.
- **D-1155-6 — Opérateur** : `MIXX_BY_YAS`, `MOOV_MONEY`, ou `AUTRE` avec `operateurDeclare` (2 → 60 caractères). Le
  numéro marchand : chiffres, `+` initial permis, espaces retirés, 6 → 15 chiffres (aucun format d'opérateur supposé,
  D-L8-12). Un numéro déjà ouvert dans le dossier : 409 `PORTEFEUILLE_DEJA_OUVERT`.
- **D-1155-7 — Ouvrir et fermer se font dans un exercice** (route sous `exercices/{e}`, tenu au journal) : chaque acte
  s'écrit à la **piste chaînée** de cet exercice (`PORTEFEUILLE_OUVERT`, `PORTEFEUILLE_FERME`, numéro masqué sauf les
  quatre derniers chiffres) et aux **actes du dossier** (avec ceux du compte et du journal), dans la transaction. Un
  exercice clos (piste scellée) refuse (`EXERCICE_CLOS`).
- **D-1155-8 — Le numéro ne se modifie pas** (AC-5) : aucune route ne le change ; le compte et le journal d'un
  portefeuille portent son identifiant et les routes du plan propre refusent de les modifier, désactiver ou supprimer
  (409 `ELEMENT_D_UN_PORTEFEUILLE`). Rouvrir le même numéro après fermeture crée un portefeuille neuf, d'un autre rang.
- **D-1155-9 — Fermer exige un solde nul** dans l'exercice nommé : écritures validées (à-nouveaux compris) à zéro dans
  chaque devise, et aucun brouillard sur le compte ; sinon 409 `PORTEFEUILLE_NON_SOLDE`, qui dit aussi si les
  à-nouveaux de l'exercice sont passés. Fermer désactive le compte et le journal (nouvelles saisies refusées ;
  l'historique se lit). Droit : `periode:cloturer` (l'associé, FE-162 question 5).
- **D-1155-10 — L'encaissement par mobile money (1144) va au portefeuille** : un seul portefeuille ouvert dans le
  dossier ⇒ son compte et son journal ; aucun ⇒ `552` au journal de nature `MONNAIE_ELECTRONIQUE` (ou au journal de
  banque dans un exercice en SN version 1, comme avant) ; plusieurs ⇒ la ligne de trésorerie est **à choisir**
  (`PORTEFEUILLE_A_CHOISIR`), au journal `MM`. Le fait de paiement ne dit pas le numéro qui a reçu : nommé pour plus
  tard (le compte d'encaissement sur `paiement.encaissement.affecte`, dépôt de B).
- **D-1155-11 — Frais et commissions** (AC-3) : `monnaieElectronique` de la table (SN, SMT) : frais `6317`, commissions
  `7072`, virements `585`, servis dans la vue de chaque portefeuille. Aucun relevé réel n'existe (geste de
  l'utilisateur, D-L8-12) : aucune grille de frais n'est calculée ; le relevé (1156) et l'écran lisent ces comptes.
- **D-1155-12 — Le transfert vers la banque** (AC-4) : deux écritures, `585` / `5520xx` au journal du portefeuille puis
  `52x` / `585` au journal de banque, comme la remise d'espèces (1154) ; aucune route neuve : le contrôle bloquant de
  1148 et le refus de 1153 suffisent ; prouvé par le socle.

## Réponse aux « Écarts » de FE-162

1. Backend : 1155 livre les portefeuilles ; numérotation `5520<rang>` / `MM<rang>` (D-1155-2) ; nature
   `MONNAIE_ELECTRONIQUE` au plan SN version 2 (D-1155-3).
3. Frais : comptes `6317` et `7072` lus de la table (D-1155-11) ; grille de Mixx, TAF de 10 % : attendent un relevé réel
   (geste de l'utilisateur) ; rien n'est calculé.
6. Droits : ouvrir `ecriture:saisir`, fermer `periode:cloturer` (l'associé) ; aucun droit neuf.
FE-163, écart 2 : 1157 lira `ouvertLe` des portefeuilles (une seule source).

## Ce qui dépend des relevés réels de Mixx by Yas et de Moov Money (geste de l'utilisateur, D-L8-12)

- Les profils tout faits de 1156 et l'appariement d'un relevé à un portefeuille par son numéro marchand.
- La grille des frais (retrait Mixx non publié ; trois transferts gratuits chez Moov Money, six par jour chez Mixx puis
  1 %) et la TAF de 10 % sur les commissions : ventilée ou non, à lire sur un relevé.
- Le sens et le libellé des commissions perçues (produit `7072`) : aucune ligne réelle vue.
Aucun de ces points ne bloque 1155 : les comptes sont déclarés, les montants viendront du relevé.

## Hors périmètre

- L'écran (A, FE-162) ; les relevés (1156) ; l'anomalie « paiement vers un portefeuille ouvert dans le mois » (1157).
- Le numéro de réception sur le fait de paiement (D-1155-10, nommé).

## Livraison (2026-12-01)

- **prospera-comptabilite-service #34** (`dev` **`bc1214b`**, `headRefOid` `986963a`, arbres identiques) ; **#33**
  (socle `cloture` stabilisé, commit à part, `dev` **`8242f19`**, `headRefOid` `66b2da7`) ; **platform-catalog-service
  #112** (`dev` `9d880ae`, manifeste `comptabilite` 0.13.0 ; garde contre `main` : `comptabilite` conforme, seul
  `financement` 0.9.0 de C, à la source, diverge et n'est pas recopié) ; source du manifeste : stories #1197 (`main`
  `6dbbcc1`). Annonce et fiche avant le code : stories **#1187** (`main` `9da0629`). Conforme à l'annonce, aux écarts près.
- Fichiers : `src/portefeuilles/` (règles pures, schéma, service, contrôleur, vues), `plan-de-journaux` (nature
  facultative), `plans-de-journaux.json` (SN version 2), `imputation-des-flux` (section `monnaieElectronique`, SN
  version 4), l'encaissement par mobile money au portefeuille, `plan-dossier.schema` (type `MONNAIE_ELECTRONIQUE`,
  `portefeuilleId`), garde `exigerHorsPortefeuille` du plan propre, `SoldesDeTresorerie.soldesParDevise`, refus, plan
  d'effacement C13, `app.module.ts`, manifeste 0.13.0, `.env.example` (`DOCUMENT_SERVICE_JETON_DE_SERVICE`, demande du
  coordinateur, une ligne).

### Preuves

- Node 25 : suites touchées vertes (`src/portefeuilles`, `src/journaux`, `src/flux` hors Kafka natif, `src/plan-propre`,
  manifeste, effacement), `tsc` 0, lint des fichiers touchés 0.
- Node 24 (image `verification`, archive de la branche) : **97/97 suites, 1 499 tests (3 ignorés)**.
- `compose up` sain (pile `grp-b` construite depuis l'archive, santé 200).
- Socle `grp-b` : `portefeuilles` **14/14** (neuf), `journaux` **14/14** (SN version 2), `flux-paiement` **8/8**.
  `plan-du-client` : **rouge avant 1155** (`origin/dev` `f1df6dd` aussi) : la suite de 1095 attend le plan publié
  d'avant 1142 (`521` et `911` y sont désormais) ; voir les pièges.
- Mutation : **30/30** mutants tués (règles 20, plan de journaux 2, table 4, encaissement 3, plan propre 1) ; un mutant
  qui ne compilait pas (`compte-pris`) remplacé et tué ; quatre que le script disait survivants rougissent sur une
  assertion (lus dans leur journal) ou au chargement de la déclaration livrée (`facultative`).
- Verrou Docker : 20:02 → 20:10 et 20:14 → 20:21 (Kafka jamais sain, rien joué), 20:48 → 21:06, 21:09 → 21:35, 21:37 →
  22:03 (arrêtée avant la troisième passe pour tenir 30 min) ; rendu, aucun conteneur `grp-b` ; C et D prévenus.

### Le socle `cloture` (#33, à part)

- Les bornes de dossier-service, auth-service et document-service de la suite passent de 800 ms à celle de production
  (3 s), comme `ecritures` (#32) ; aucune preuve de borne n'est dans cette suite. Un refus de la clôture au milieu des
  dix lettrages se dit désormais avec son corps.
- Passes : **30/30** deux fois (21:01, 21:24) ; le 503 `DOSSIER_SERVICE_INDISPONIBLE` n'est plus revenu. Autres rouges,
  tous sous un poste saturé (CPU à 100 %, mutation ou jest d'autres groupes) : une fois 29/30 (la clôture elle-même
  rend 409, corps inconnu avant le diagnostic), deux fois le `beforeAll` au-delà de 180 s, deux passes tuées à 420 s.

### Écarts à l'annonce

- **D-1155-11** : la section `monnaieElectronique` n'existe que dans la table SN (la table n'a pas de SMT : le système
  minimal ne reçoit pas de flux) ; un dossier SYSCOHADA la lit chez SN pour ses deux référentiels (le plan SMT porte
  les mêmes comptes).
- Aucune route ne « change le numéro » : AC-5 est tenue par l'absence de route et par le refus du plan propre ; le
  numéro complet reste dans le portefeuille (le relevé de 1156 l'appariera), la piste n'en garde que les quatre derniers
  chiffres.
