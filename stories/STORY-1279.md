# STORY-1279 : l'imputation proposée — compte, TVA et axe proposés à chaque écriture du brouillard

Status: done — livrée le 2026-12-17 (prospera-comptabilite-service #63, dev `9404242` ; prospera-ia-service #8, dev `d2d2021`) ; fiche et contrat annoncés avant le code le 2026-12-16 — lot 9 de D, n° 9 (voie IA, n° 1)

**Plan :** `coordination/PLAN-LOT-9-2026-12-08.md` §6.2, ligne n° 9 : « imputation proposée : compte, TVA et axe
proposés à chaque écriture, provenance, jamais validée seule » ; §2.1 étape 3 (« imputation et lettrage proposés ») ;
§2.3 P4 (« l'IA propose, le cabinet signe »). Recette intermédiaire du 19/12 : tête du chemin critique de l'IA (1279 →
1280 → FE-191).
**Épic :** EPIC-117 (assistance à l'imputation et au lettrage ; doctrine DO-1 : une suggestion en échec ne bloque
jamais la saisie ; Q3 : la piste distingue « proposé par la machine » de « choisi par l'utilisateur ») · **Points :** 8
· **Dépend de :** STORY-1246 de B ✅ (`prospera-ia-service` #2, `dev` `def6b1d` ; `contrats-ia-v2`). **Rempart :**
aucun (P4).
**Contrat de B :** journal de B, « → D (2026-12-16) » et « ⚠ Contrats » du 15/12 (STORY-1246) ; `stories/STORY-1246.md`
(D-1246-1 → 15 et l'arbitrage du PO du 16/12) ; `prospera-plateforme/contrats/ia/` à l'étiquette `contrats-ia-v2`.
**Dépôts :**
- `prospera-comptabilite-service` (B titulaire) — **passation limitée de B à D pour 1279 et 1280** (plan §6.1,
  confirmée par B le 16/12 : aucune PR de B ouverte) ; worktree `_wt-d-compta`, branche `MNV-1279` depuis `origin/dev`
  `303e580`. Dossier neuf de D : `src/propositions/`.
- `prospera-ia-service` (B titulaire) — **prêt du dossier `src/modules/ia/capacites/`** jusqu'à la fusion de 1280,
  accordé par B le 16/12 à trois conditions : fichiers neufs (une fiche et sa règle N0 par capacité) et une ligne
  d'enregistrement dans `capacites/index.ts` (commun : annoncé, rebasé avant la fusion, relu par B) ; pas de fusion
  avant celle de STORY-1268 (qui change `fiche.ts` et `index.ts`) ; `fiche.ts` inchangé ; aucune capacité métier
  **servie** avant la garde `IA_NOT_ENTITLED` de STORY-1248 (arbitrage du PO du 16/12, points 1, 7 et 8) : la capacité
  fusionne déclarée mais fermée.

**Rituel (16/12)** : aucune PR ouverte sur la comptabilité ni sur `prospera-stories` ; aucune migration en vol ; aucune
demande « → D » neuve sur ce dépôt chez A, B ou C. Le brouillard (`src/ecritures`) reste à B : l'imputation d'une ligne
passe par son service (`BrouillardService.imputer`), jamais par une écriture directe.

## Ce qui existait déjà

- D (lot 8) : les règles d'affectation (1203) et leur application aux lignes proposées
  (`AffectationParLesReglesService.proposer`, 1204 : règle du dossier, puis du cabinet, au plan du dossier ; source
  `REGLE_DOSSIER | REGLE_CABINET`, la règle citée) ; les actions en masse (1205, `ContexteDuGeste` cité à la piste) ;
  les écritures récurrentes (1206).
- B : la mémoire des choix (1098, `MemoireService.suggestions` : clé NIF, nom ou libellé, dossier puis cabinet) ;
  `BrouillardService.imputer` (1143 : la ligne n reçoit un compte du plan du dossier, piste `IMPUTATION_CHOISIE`,
  provenance `CHOISI_PAR_L_UTILISATEUR`, jamais une validation) ; l'outbox du service (`outbox_events`).
- `prospera-ia-service` (1246) : le port `POST /api/v1/ia/{organisationId}/propositions` (jeton de l'utilisateur,
  réponse `200` « une proposition OU un état », jamais bloquante) ; le fait d'intention `ia.proposition.decidee@1`
  (producteur : le module consommateur ; `MODIFIEE` exige `valeurRetenue`) ; une seule capacité, `essai/parite@1`, servie
  sous `IA_CAPACITE_ESSAI=ACTIVE`.
- Le manifeste `comptabilite` 0.24.0 : C11 vide (« les capacités d'IA viendront de `prospera-ia-service` »).

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Proposer.** Pour des écritures du brouillard choisies (1 à 50), chaque ligne à imputer reçoit **au plus une
  proposition** : un compte, une TVA (régime et compte de TVA) et un axe, avec sa **provenance** — « Règle » (une règle
  d'affectation du dossier ou du cabinet, citée par son numéro et sa version ; ou la mémoire des choix du dossier ou du
  cabinet, citée par son choix d'origine) ou « IA » (la capacité `comptabilite/imputation@1`, sa version, sa confiance,
  son explication et l'**article cité**). Un compte proposé est au plan du dossier et n'est pas un collectif (sinon la
  proposition n'est pas rendue, et le compte l'est). Rien n'est écrit sur l'écriture.
- **AC-2 — Jamais bloquant.** L'IA absente (adresse non configurée), lente (délai), en panne, qui refuse ou qui répond
  hors contrat : les propositions des règles et de la mémoire sont rendues, et la réponse dit l'état de l'IA (`etat`,
  `raison`) ; aucune erreur.
- **AC-3 — Jamais validée seule.** Une proposition ne change rien tant qu'un humain ne l'a pas décidée. **Accepter**
  ou **modifier** impute le compte retenu à la ligne par `BrouillardService.imputer` (mêmes contrôles et refus, piste
  `IMPUTATION_CHOISIE` citant la proposition) ; l'écriture **reste au brouillard** : sa validation reste un geste à
  part. **Rejeter** ne change rien à l'écriture. Une décision n'est prise qu'une fois (409 `PROPOSITION_DEJA_DECIDEE`).
- **AC-4 — Le fait de la décision.** La décision humaine d'une proposition « IA » publie `ia.proposition.decidee@1`
  par l'outbox, dans la transaction de la décision (`decideur: HUMAIN`, `decision.auteur`, `motifCode` de la liste de la
  capacité ; `MODIFIEE` porte `valeurRetenue`), validé par Ajv contre la copie épinglée du contrat de B. Une proposition
  « Règle » n'a pas de fait IA : sa décision est à la piste.
- **AC-5 — Caduque, échue.** Une proposition dont la ligne a changé depuis (compte, montants, libellé) ou dont
  l'écriture n'est plus au brouillard est **caduque** : sa décision est refusée (409 `PROPOSITION_CADUQUE`) et une
  nouvelle demande la remplace. Une proposition « IA » passée son `expireLe` est **échue** (`EXPIREE` en lecture, 409
  `PROPOSITION_EXPIREE` à la décision).
- **AC-6 — Lire.** Les propositions d'un exercice, filtrées par écriture et par statut, avec leur provenance et leur
  décision (« par » l'identifiant de l'auteur, « le » la date) ; lecture ouverte en lecture seule.
- **AC-7 — Cloisonnement.** Tout est borné à l'organisation du jeton et au dossier résolu par `dossier-service` : une
  autre organisation ne lit ni ne décide une proposition (404), même avec son identifiant.
- **AC-8 — La capacité.** `comptabilite/imputation@1` est déclarée au manifeste (C11) et, dans `prospera-ia-service`,
  par sa fiche et sa règle N0 (`src/modules/ia/capacites/`), **fermée** jusqu'à 1248 ; la comptabilité fonctionne sans
  elle (AC-2).
- **AC-9 — Accepter n'écrit que le compte** (D-1279-4, confirmé par Fable le 16/12). Accepter ou modifier n'écrit que
  le compte sur la ligne du brouillard ; la TVA et l'axe retenus se lisent dans la décision : `decision.valeurRetenue`
  (la valeur proposée quand on accepte, la valeur corrigée quand on modifie) et, pour une proposition « IA » modifiée,
  `decision.valeurRetenue` du fait `ia.proposition.decidee@1` (le contrat de B ne la porte qu'à `MODIFIEE`).

## Décisions retenues par défaut (contestables)

- **D-1279-1** — Un dossier neuf de D, `src/propositions/` (« les propositions au brouillard »), porte un objet commun
  à 1279 et 1280 : une proposition vise une écriture et une **cible** (`ligne` pour l'imputation ; 1280 y ajoutera ses
  lignes à lettrer) et a une **nature** (`IMPUTATION` ; `LETTRAGE` réservé à 1280). Le port vers l'IA, la décision, le
  fait et la lecture sont communs ; seul le calcul des candidats est propre à la nature. Collection
  `propositions_au_brouillard`.
- **D-1279-2** — **Une proposition par ligne, la plus forte** : règle du dossier, puis règle du cabinet (l'ordre de
  1204), puis mémoire du dossier, puis mémoire du cabinet (l'ordre de 1098), puis l'IA. L'IA n'est demandée **que pour
  une ligne qu'aucune règle ni mémoire ne connaît** (sobriété ; le cabinet garde la main sur ce qu'il a déjà décidé).
  Les alternatives (plusieurs sources sur une même ligne) sont nommées pour plus tard. **Confirmé par Fable (PO,
  16/12)** : l'IA vient en dernier.
- **D-1279-3** — Les lignes à imputer d'une écriture : une ligne **à compléter** (`aChoisir`, 1143) et une ligne **sans
  tiers de charges (6) ou de produits (7)** (le périmètre de 1204 et de la réimputation de 1205). Le sens : charge au
  débit = achat, produit au crédit = vente ; une ligne à compléter au débit = achat, au crédit = vente. Le tiers est
  celui de la ligne de tiers de l'écriture. Une proposition **identique au compte actuel** n'est pas rendue (rien à
  décider).
- **D-1279-4** — **TVA et axe sont proposés et gardés avec la décision, pas écrits sur l'écriture** : une ligne du
  brouillard ne porte ni régime de TVA ni axe analytique (la ligne de TVA est une ligne à part, l'analytique n'existe
  pas encore au journal). Accepter ou modifier n'écrit que le **compte** ; la TVA et l'axe retenus vont à la décision
  (et à `valeurRetenue` du fait). L'axe écrit sur la ligne viendra avec l'analytique. **Confirmé par Fable (PO, 16/12)**
  : critère AC-9.
- **D-1279-5** — La décision applique d'abord le compte (`BrouillardService.imputer`, sa transaction et ses refus), puis
  écrit la décision et le fait dans une seconde transaction, conditionnée au statut `PROPOSEE`. Deux décisions
  concurrentes : la seconde reçoit 409 `PROPOSITION_DEJA_DECIDEE` (le compte imputé est le même geste, rejoué). Un refus
  de l'imputation (période close, compte désactivé…) laisse la proposition `PROPOSEE`.
- **D-1279-6** — Les motifs d'une décision (liste fermée, celle de la fiche de la capacité, `MOTIF_HORS_LISTE` chez
  `ia`) : `CORRECTE` (accepter), `VALEUR_CORRIGEE` (modifier), `INCORRECTE` ou `NON_PERTINENTE` (rejeter ; défaut
  `INCORRECTE`). Le commentaire libre reste dans la comptabilité (AD-41), jamais dans le fait. `decideur` vaut toujours
  `HUMAIN` (aucune règle, aucun mandat : 1281). `cleIdempotence` du fait : `decision-<propositionId>`.
- **D-1279-7** — Demander l'IA : `POST {IA_SERVICE_URL}/ia/{organisationId}/propositions` **au jeton du membre**,
  délai `IA_DELAI_MS` (défaut 3 000 ms), une demande par ligne, `cleIdempotence` = `imputation-<ecritureId>-<ligne>-
  <empreinte de la ligne>` (un rejeu rend la même proposition ; une ligne changée en demande une autre), `vocabulaire`
  `cabinet`, `objetRef { type: 'ecriture', id }`, `versionParametres` `imputation@1`, `mode` `SUGGESTION`. Données
  (minimisées, AD-1) : `sens`, `libelle`, `libelleEcriture`, `montantHt`, `referentiel`, `tiersNom` (jamais le NIF).
  Adresse absente : `NON_CONFIGURE` ; toute réponse non `200`, hors contrat, ou d'une autre capacité : `INDISPONIBLE`
  et sa raison. La proposition « IA » garde `propositionId`, `expireLe`, `confiance`, la version de la règle et
  l'explication (`regleAppliquee.article` ⇒ l'article cité).
- **D-1279-8** — Une demande porte **1 à 50 écritures** du brouillard de l'exercice (le brouillard affiché à l'écran) :
  une écriture validée ou d'un autre exercice est ignorée et comptée. Une proposition `PROPOSEE` encore valable est
  **rendue telle quelle** (aucune nouvelle demande à l'IA) ; une caduque ou échue est remplacée (`remplace` à l'IA).
- **D-1279-9** — Les droits : demander et décider sous `comptabilite:ecriture:saisir` (le geste d'imputer) ; lire sous
  `comptabilite:dossier:consulter`. Aucun droit neuf dans la comptabilité. Côté `ia`, la fiche exige
  `ia:capacite:consulter` (le droit des capacités du manifeste `ia`).
- **D-1279-10** — La capacité `comptabilite/imputation@1` (secteur `comptabilite`, code `imputation`, famille
  `recommandation`, niveau `RECOMMANDATION`, maturité `N0`, origine `REGLE`, **`JURIDIQUE_OU_FINANCIER`**, appel
  `SYNC`) : une règle N0 pure, un lexique de libellés vers les comptes SYSCOHADA, la TVA selon le sens, l'article cité
  (le compte du plan SYSCOHADA révisé et, pour la TVA, la règle de déduction). Servie **seulement** avec la capacité
  d'essai (`IA_CAPACITE_ESSAI=ACTIVE`, développement et recette) jusqu'à la garde de 1248, qui l'ouvrira : « déclarée
  mais fermée » (réponse de B, 16/12). La règle remplit toujours `regleAppliquee` (1247 : sinon `NON_SOURCEE`).

  **Modifié par Fable (PO, 16/12) : le contenu du lexique est fixé.** Correspondance sur le **mot entier** (accents,
  casse et ponctuation ignorés), sur le libellé de la ligne, à défaut sur celui de l'écriture, parmi les entrées du sens
  de la ligne. **Deux entrées ou aucune : pas de proposition N0** (contenu vide, confiance 0 ; la comptabilité ne rend
  rien). Un compte absent du plan du dossier n'est jamais proposé (D-1279-3, côté comptabilité). TVA à 18 % selon le
  sens : déductible (445) à l'achat, facturée (443) à la vente ; aucune TVA sur les salaires, la CNSS, l'assurance et
  les frais bancaires ; carburant : TVA proposée mais **non déductible** (CGI Togo, art. 197, 7°).

  Chaque numéro contrôlé contre le plan publié du dépôt (`src/plan-propre/plans-publies.json`, référentiel `SN`,
  `syscohada-revise@2.5`) ; le compte retenu est le compte de détail que le référentiel donne :

  | Entrée (mots) | Sens | Compte (Fable → retenu) | TVA |
  |---|---|---|---|
  | loyer, loyers, bail | achat | 6222 Locations de bâtiments | récupérable, 4454 |
  | eau | achat | 6051 Fournitures non stockables – eau | récupérable, 4452 |
  | électricité | achat | 6052 Fournitures non stockables – électricité | récupérable, 4452 |
  | carburant(s), gasoil, gazole, essence | achat | 6042 → **6053** Fournitures non stockables – autres énergies (6042 : matières combustibles *stockées*) | non récupérable (art. 197, 7°) |
  | fournitures de bureau | achat | 6047 → **6055** Fournitures de bureau non stockables (6047 : *stockées*) | récupérable, 4452 |
  | téléphone | achat | 628 → **6281** Frais de téléphone | récupérable, 4454 |
  | internet | achat | 628 → **6288** Autres frais de télécommunications | récupérable, 4454 |
  | assurance(s) | achat | 625 → **6251** Assurances multirisques | sans TVA |
  | entretien, réparation(s) | achat | 624 → **6242** Entretien et réparations des biens mobiliers | récupérable, 4454 |
  | publicité | achat | 627 → **6271** Annonces, insertions | récupérable, 4454 |
  | honoraires | achat | 6324 Honoraires des professions réglementées | récupérable, 4454 |
  | frais bancaires, agios | achat | 631 → **6318** Autres frais bancaires | sans TVA |
  | salaire(s) | achat | 661 → **6611** Appointements, salaires et commissions | sans TVA |
  | CNSS | achat | 664 → **6641** Charges sociales sur rémunération du personnel national | sans TVA |
  | achat(s) de marchandises | achat | 601 → **6011** Achats de marchandises dans la Région | récupérable, 4452 |
  | vente(s) de marchandises | vente | 701 → **7011** Ventes de marchandises dans la Région | facturée, 4431 |
  | prestation(s) | vente | 706 → **7061** Services vendus dans la Région | facturée, **4432** (sur prestations) |

  Corrections : 6053 et 6055 (les deux doutes de Fable, tranchés par le référentiel : non stockables) ; les comptes à
  trois chiffres de Fable sont des rubriques, le compte de détail du référentiel est retenu ; « téléphone et internet »
  devient deux entrées (6281, 6288), un libellé qui dit les deux est ambigu ; TVA de détail : 4452 (achats de biens),
  4454 (services extérieurs), 4431 (ventes), 4432 (prestations). Retirées : les synonymes de fournisseurs (CEET, TdE,
  opérateurs), les déplacements (6181) et les mots trop larges (« service », « mission », « conseil », « vente »).
- **D-1279-11** — `ia.proposition.statut.change@1` n'est **pas consommé** par 1279 : la décision locale fait foi pour
  le brouillard, l'échéance est lue de `expireLe`. Une décision que `ia` refuserait (journalisée chez `ia`, sans fait)
  ne change rien au brouillard. Le consommateur vient avec 1280 ou FE-191 s'il faut montrer le statut du registre.
  **Confirmé par Fable (PO, 16/12)** : le consommateur reste nommé pour 1280 ou FE-191.
- **D-1279-12** — Les propositions sont effacées avec l'organisation (plan d'effacement) ; elles ne sont pas exportées
  (calculées, et redemandables).

### Choix du PO, tranchés par Fable (16/12, arbitrage délégué par l'utilisateur)

- **D-1279-13** — *Tranché par Fable.* L'état **« prête »** se définit sur des critères factuels servis par le
  serveur : la proposition est complète, son compte est au plan du dossier, aucune règle n'est contredite, aucune
  réserve. **Aucun seuil de confiance** n'entre dans cette définition (FR-134 : la confiance s'affiche, elle n'ouvre
  rien). Application : `prete = statut PROPOSEE ∧ non caduque ∧ compte et TVA donnés ∧ reserves = []` ; le plan est
  contrôlé quand la proposition est faite (un compte hors plan ou collectif n'est jamais proposé, D-1279-3) et de
  nouveau par `imputer` à la décision. Une proposition qui n'est pas prête est « à relire ». *Au PO* : la TVA exigée
  pour « complète ».
- **D-1279-14** — *Tranché par Fable.* Le serveur sert, pour chaque proposition, sa provenance (règle n°, IA, article
  cité) **et une réserve éventuelle** ; la maquette FE-191 montre une règle à l'essai contredite par l'article 197, 7°
  du CGI, qui fait passer la proposition à « à relire ». Application : `reserves: Reserve[]`, calculées quand la
  proposition est faite ; une seule réserve aujourd'hui, `REGLE_EN_ESSAI_CONTREDITE` : une règle **à essayer** (1204,
  du dossier puis du cabinet, ses comptes au plan) répond à la ligne et dit un autre compte ou une autre TVA que la
  proposition. *Au PO* : seules les règles à l'essai font une réserve (une règle active l'emporte déjà, D-1279-2).
- **D-1279-15** — *Tranché par Fable.* L'**acceptation en lot** porte sur **25 propositions au plus par geste**
  (FR-127), d'un **même dossier** (et du même exercice : la route est sous l'exercice ; une proposition d'ailleurs est
  `PROPOSITION_INTROUVABLE`). Chaque décision est tracée **une à une**, avec la mention « acceptée en lot »
  (`decision.enLot: true`) : c'est ce qui sert la mesure « qui avait raison » de 1274 ; chaque proposition de l'IA a
  son fait `ia.proposition.decidee@1`. Accepter range l'écriture au brouillard ; **cela ne la valide jamais**.
  Application (*au PO*) : seules les propositions **prêtes** s'acceptent en lot (sinon 409 `PROPOSITION_NON_PRETE` pour
  elle) ; un refus nommé (4xx) n'arrête pas le lot, une panne (5xx) l'arrête et le reste est `NON_TRAITEE` (patron de
  D-1205-6).
- **D-1279-16** — *Déjà tranché par Fable (17/12), pas de nouvelle question.* L'imputation aura un **niveau de
  langage** (N2), mais **après** le socle des documents et des lots, dans cet ordre : 1) lecture OCR et extraction des
  pièces, 2) lots de pièces, 3) imputation N2, story portée par B. Garanties : le choix reste **fermé dans le plan du
  dossier**, la proposition **cite** sa source, et la **validation est humaine**. D'ici là, `comptabilite/imputation@1`
  reste une règle N0 : un libellé hors lexique n'atteint jamais le modèle (constaté par la preuve réelle du 17/12 ; le
  modèle de langage n'y est prouvé que par `essai/redaction@1`).
- **D-1279-17** — *#80, fusionnée.* **Une TVA annoncée sans sa ligne dans l'écriture est une réserve.** Accepter
  n'écrit que le compte (AC-9, D-1279-4) : une proposition qui annonce une TVA `RECUPERABLE` ou `FACTUREE` sur une
  écriture sans ligne de cette TVA (racine 445 ou 443) laisserait croire que la TVA est passée. Elle porte la réserve
  `TVA_ABSENTE_DE_L_ECRITURE` (`code`, `message` ; ni `regle` ni `valeurDeLaRegle`, désormais facultatifs) et `prete =
  false`, quelle que soit sa source (règle, mémoire, IA). L'acceptation en lot la refuse côté serveur
  (`PROPOSITION_NON_PRETE`) sans arrêter le lot ; l'acceptation une par une reste possible et n'écrit toujours que le
  compte. La réserve se calcule à chaque lecture et au moment du geste, sur l'écriture telle qu'elle est : elle n'est
  pas gardée, vaut pour les propositions déjà faites, et tombe quand la ligne de TVA est ajoutée. Elle ne se sert plus
  une fois la proposition décidée, échue ou caduque. Toute subdivision de 445 convient : le choix entre 4452 et 4454
  n'est pas jugé ici (question réservée à un expert). Référentiel sans racine de TVA déclarée (CIMA, SFD-BCEAO) : le
  compte de TVA annoncé par la proposition fait foi ; sans lui, à relire. Exemple d'origine : « Loyer dépôt », 150 000
  FCFA, 6222 et 401100.
- **D-1279-18** — *#82, pas encore fusionnée.* **La décision garde les réserves présentes au moment du geste.**
  `decision.reservesAuGeste` : les codes des réserves de la proposition, calculés par le serveur sur l'écriture relue,
  avant que le geste ne la change ; jamais reçus du client (un corps qui les porte est refusé, 400). Vaut pour
  accepter, modifier et rejeter, seul ou en lot, et pour le lettrage proposé (`ECART_A_SOLDER`, `LETTRAGE_PARTIEL`).
  Pour une proposition modifiée, ce sont les réserves de la valeur proposée, celles que la personne avait sous les
  yeux. Liste vide : aucune réserve ; champ absent : non connu (décision antérieure). Pas de migration. Servi à la
  lecture après la décision. Le fait `ia.proposition.decidee@1` et la piste d'audit ne changent pas : la piste cite la
  proposition, qui porte la décision.
  **Une proposition décidée ne disparaît pas**, compte ou lettrage : ni TTL, ni purge, ni suppression ; tout
  remplacement (`REMPLACEE`) et toute décision ne touchent qu'une proposition encore `PROPOSEE`. Corriger, abandonner
  ou contrepasser l'écriture, délettrer, rouvrir l'exercice : la proposition et sa décision restent. Seule exception,
  l'effacement C13 de fin d'essai, qui efface aussi la piste. Cette garde est tenue par les services, pas par le
  schéma (la collection n'est pas en ajout seul). Limites connues, sans code : cette garde n'est pas dans le schéma ;
  la lecture des propositions est bornée à 500 et n'a pas de route par identifiant.
- **D-1279-19** — *#83, pas encore fusionnée.* **La décision et son geste s'écrivent dans une seule transaction.**
  Accepter ou modifier une proposition de compte, accepter un rapprochement : la prise de la proposition (seulement si
  elle est encore `PROPOSEE`), le geste de B (imputer, lettrer), sa piste, la décision et le fait à l'outbox sont
  validés ensemble, ou rien ne l'est. Ce qui lit le réseau ou crée le verrou du compte de tiers se fait avant ;
  caducité et réserves se rejugent dans la transaction ; les identifiants et le fait sont fixés avant, une reprise
  n'en crée pas d'autres. Deux gestes simultanés : un gagne, l'autre reçoit 409 `PROPOSITION_DEJA_DECIDEE`. Un code de
  lettrage en double rejoue le tout, trois tentatives.
  **Une ligne qui a changé n'est jamais imputée à la place d'une autre** : la ligne est relue dans la transaction ;
  différente, 409 `LIGNE_CHANGEE` (details.ligne, première ligne = 1), rien n'est écrit ; la réimputation en masse
  envoie l'empreinte de la ligne lue par le lot : changée depuis, l'écriture est REFUSEE et le lot continue. Chaque
  ligne d'une écriture au brouillard sert son `empreinte`, une valeur opaque (compte, libellé, montants, tiers,
  échéance, référence, 471 gardé par « Changer le compte ») ; le client la renvoie telle quelle à l'imputation,
  facultative, pour couvrir aussi le temps entre l'affichage et le clic ; périmée, elle est refusée avant
  `LIGNE_INCONNUE` et `LIGNE_DE_TIERS`, qui parleraient d'une autre ligne. Elle n'est pas celle qui juge une
  proposition, gardée en base et inchangée.
- **D-1279-20** — *#83, pas encore fusionnée.* **Une proposition garde le tiers sur lequel elle s'appuie.**
  L'identifiant du tiers de l'écriture (sa première ligne de tiers), quelle que soit la source : règle, mémoire, IA.
  Un autre tiers, un tiers ajouté ou retiré : la proposition est caduque, comme si la ligne avait changé ; elle ne se
  décide plus, se refait pour le nouveau tiers (autre clé d'idempotence, sans l'identifiant du tiers) et ne bloque
  plus la validation. Un rejet ne vaut que pour le même tiers. `null` : pas de tiers alors, jugé ; champ absent
  (proposition d'avant) : non connu, non jugé. Acceptable parce que rien n'est en service ; à revoir si une instance
  ouvre avant cette livraison. Pas de migration.
  **Voulu** : une ligne encore au 471 d'une écriture venue d'une machine reste refusée par `COMPTE_EN_ATTENTE`, même
  si sa proposition est caduque. Rien ne se valide sans compte choisi.
- **D-1279-21** — *#84, pas encore fusionnée.* **Une proposition de l'IA déjà décidée, échue ou écartée ne bloque ni sa
  ligne ni les suivantes.** Pour une clé d'idempotence, l'IA rend toujours la même proposition, à son statut du moment.
  La clé porte donc, dans son condensé, la dernière proposition de l'IA qui ne vaut plus pour la même ligne (ou le même
  compte de tiers) ; un statut déjà fermé se lit « rien à proposer », jamais comme une panne. Le contrat de l'IA ne
  change pas.
  **Une proposition écartée ici dès sa réception est gardée**, au statut `ECARTEE`, une seule fois par proposition de
  l'IA, même en demandes simultanées : sa cible, son échéance et son motif (`VALEUR_ILLISIBLE`, `HORS_DU_PLAN`,
  `COLLECTIF`, `COMPTE_INCHANGE`, `DEJA_REJETEE` ; au lettrage `CONTENU_VIDE`, `VALEUR_ILLISIBLE`, `DEJA_REJETEE`). Avant
  l'échéance, la clé reste la même : l'IA ne recalcule pas une valeur déjà écartée. Après, la demande suivante est neuve.
  Personne ne l'a décidée : elle ne sort ni dans la liste, ni dans les comptes, ni dans les rejets, ne se décide pas (404
  `PROPOSITION_INTROUVABLE`) et ne dépose aucun fait `ia.proposition.decidee@1`. `ECARTEE` n'est pas un statut du contrat
  servi. Pas de migration.
- **D-1279-22** — *#88, pas encore fusionnée.* **Une écriture que l'IA ne sait pas traiter ne prive pas les suivantes.** Un
  échec propre à un objet (proposition sans source, données refusées en 400, 413 ou 422, réponse illisible) laisse demander les
  objets suivants ; au lettrage, de même, compte par compte. Adresse absente, délai dépassé, réseau coupé, droit refusé, 429,
  5xx, module ou capacité fermés : la demande s'arrête, comme avant. L'état rendu est « disponible » dès que l'IA a répondu pour
  un objet ; si aucun n'a eu de réponse, l'échec se dit, pour qu'un contrat rompu ne passe pas pour « rien à proposer ». Le
  contrat servi ne change pas.

## Contrat (annoncé avant le code)

`prospera-comptabilite-service`, manifeste **0.25.0** (après 0.24.0 de 1206), sous `/api/v1/dossiers/{dossierId}/
exercices/{exerciceId}/imputations-proposees` :

| Route | Droit | Corps / réponse |
|---|---|---|
| `POST …/imputations-proposees` | `comptabilite:ecriture:saisir` | `{ ecritureIds: string[1..50] }` → `200 { propositions: Proposition[], ia: { etat: 'DISPONIBLE' \| 'NON_CONFIGURE' \| 'INDISPONIBLE' \| 'NON_INSTALLE' \| 'DEGRADE' \| 'CAPACITE_BIENTOT' \| 'NON_DEMANDEE', raison? }, ecrituresIgnorees: number, lignesSansProposition: number }` |
| `GET …/imputations-proposees?ecritureId=&statut=` | `comptabilite:dossier:consulter` (lecture seule) | `200 { propositions: Proposition[] }` (500 au plus, les plus récentes d'abord) |
| `POST …/imputations-proposees/{propositionId}/decision` | `comptabilite:ecriture:saisir` | `{ decision: 'ACCEPTEE' \| 'MODIFIEE' \| 'REJETEE', valeurRetenue?: Valeur, motif?: 'INCORRECTE' \| 'NON_PERTINENTE', commentaire?: string ≤ 500 }` → `200 { proposition: Proposition }` |
| `POST …/imputations-proposees/acceptation-en-lot` (D-1279-15) | `comptabilite:ecriture:saisir` | `{ propositionIds: string[1..25], distincts }` → `200 { resultats: Array<{ propositionId, issue: 'ACCEPTEE' \| 'REFUSEE' \| 'NON_TRAITEE', proposition?: Proposition, refus?: { code, message, details? } }>, acceptees: number, refusees: number }` |

- `Proposition` : `{ propositionId, nature: 'IMPUTATION', ecritureId, numeroProvisoire, ligne, compteActuel | null,
  valeur: Valeur, provenance: Provenance, statut: 'PROPOSEE' | 'ACCEPTEE' | 'MODIFIEE' | 'REJETEE' | 'EXPIREE', caduque:
  boolean, prete: boolean, reserves: Reserve[], proposeeLe, proposeePar, decision?: { decision, par, le, motif,
  valeurRetenue?, commentaire?, enLot? } }` (`prete`, `reserves`, `enLot` : D-1279-13 → 15).
- `Reserve` : `{ code: 'REGLE_EN_ESSAI_CONTREDITE', message, regle: { numero, version, portee }, valeurDeLaRegle:
  Valeur }`.
- `Valeur` : `{ compte, tva?: 'RECUPERABLE' | 'NON_RECUPERABLE' | 'FACTUREE' | 'SANS_TVA', compteDeTva?, axe? }` (les
  formes de `Resultat` des règles de 1203).
- `Provenance` : `{ type: 'REGLE' | 'IA', source: 'REGLE_DOSSIER' | 'REGLE_CABINET' | 'MEMOIRE_DOSSIER' |
  'MEMOIRE_CABINET' | 'IA', regle?: { numero, version, portee }, memoire?: { memoireId, choisiLe, choisiPar }, ia?: {
  propositionId, capacite: 'comptabilite/imputation@1', version, confiance, expireLe }, explication: string, article?:
  string }`.
- Refus : 400 `IDENTIFIANT_MALFORME`, corps invalide, `VALEUR_RETENUE_REQUISE` (modifier sans valeur),
  `VALEUR_RETENUE_INVALIDE` (une valeur retenue mal formée), `VALEUR_RETENUE_INATTENDUE` (accepter ou rejeter avec une
  valeur), `VALEUR_IDENTIQUE` (modifier vers la valeur proposée), `MOTIF_INATTENDU` (un motif hors du rejet) ; 404
  `PROPOSITION_INTROUVABLE` (hors portée compris) ; 409 `PROPOSITION_DEJA_DECIDEE`, `PROPOSITION_CADUQUE`,
  `PROPOSITION_EXPIREE`, `PROPOSITION_NON_PRETE` (en lot seulement) ; et les refus de `BrouillardService.imputer` (`PERIODE_CLOSE`,
  `COMPTE_*`, `TIERS_REQUIS`, `ECRITURE_VALIDEE_INALTERABLE`…).
- **Fait publié** : `ia.proposition.decidee@1` (contrat de B, `prospera-plateforme/contrats/ia/faits/`, copie à
  l'octet dans `src/propositions/contrat/` avec son empreinte, `ORIGINE.json`) — producteur : le module `comptabilite`, pour une proposition « IA »
  seulement. Rien au catalogue (le fait y est déjà, B le 15/12).
- **Manifeste** : `routesLectureSeule` + la lecture ; `publie` + `ia.proposition.decidee` ; `ia: { capacites:
  ['comptabilite/imputation@1'], finalites: ['imputation'] }` (C11). Aucun droit neuf. Configuration neuve :
  `IA_SERVICE_URL` (facultative, préfixe d'API compris, `http://ia-en-ligne:3417/api/v1`), `IA_DELAI_MS`.
- **Piste** : le geste unitaire d'imputation (B) cite la proposition — `donnees: { proposition, sourceProposee }`
  (`ContexteDuGeste`, à côté de l'action en masse).
- **Pour A (FE-191)** : l'écran lit ces quatre routes (types générés d'`openapi.json` de `origin/dev` après la fusion) ;
  « Règle » ou « IA » et l'article viennent de `provenance` ; « par Prénom Nom » de `decision.par` et `proposeePar` ; « prête » ou « à relire » de `prete` et `reserves` (D-1279-13, 14) ; l'acceptation en lot, de la quatrième
  route (25 au plus, D-1279-15).

## Fichiers communs (D-L8-1)

- `prospera-comptabilite-service` : `src/app.module.ts` (un module), `src/module.manifest.ts` et sa garde (0.25.0),
  `src/config/configuration.ts` et `src/config/env.validation.ts` (deux variables facultatives),
  `src/instance/effacement/plan-d-effacement.ts` (une collection), `src/ecritures/action-en-masse.ts`
  (`ContexteDuGeste` : la proposition citée à la piste, à côté de l'action en masse), `openapi.json` (cliché),
  `src/propositions/contrat/` (copie neuve, dossier de D). Source du manifeste : `manifestes/comptabilite.manifest.ts` 0.25.0 (prospera-stories) ;
  recopie au catalogue → B.
- `prospera-ia-service` : `src/modules/ia/capacites/index.ts` (une ligne d'enregistrement, prêt de B).

## Demandes

- → B (16/12, réponse reçue) : prêt de `capacites/` (accordé, trois conditions) ; passation limitée confirmée.
- → B : le droit `ia:capacite:consulter` (ou le droit que 1248 retiendra) dans le jeton des rôles du cabinet
  (`CAB_ASSOCIE`, `CAB_COLLABORATEUR`) : sans lui, `ia` refuse la demande (404 `ROLE_NON_AUTORISE`) et la comptabilité
  dit l'IA `INDISPONIBLE`. À servir avec 1248.

## Preuves (2026-12-17, sans CI GitHub)

- Comptabilité `3d4620f` (sur `dev` `303e580`, sans rebase) : lint, tsc, build 0 ; `npm test -- --ci` dans l'image de
  vérification Linux 140/140 suites, 2252 passés ; socle Docker `imputation-proposee` 21/21, `regles-d-affectation`,
  `actions-en-masse`, `ecritures`, `memoire`, `instance` verts ; `schemas:compatibilite` 0 ; mutants 14/14 tués.
- Preuve réelle `test/socle/ia-reelle` contre `prospera-ia-service` `dev` `458feda` (cas réel de 1248 : état publié
  `ia` et `comptabilite` EN_SERVICE, capacité ouverte sans essai) : 4 passés (électricité 6052/4452 idempotente,
  libellé inconnu, jeton sans droit INDISPONIBLE, fait `ia.proposition.decidee@1` décidé ACCEPTEE au registre).
- Ajouts depuis le contrat, au fil de B : `RIEN_A_PROPOSER` lu comme « source suivante », `CAPACITE_NON_DECLAREE`,
  `IA_NOT_ENTITLED`, `NON_INSTALLE`, `NON_SOURCEE` lus sans exception (INDISPONIBLE ou état), `dossierId` envoyé (v5).
- ia-service #8 : lexique N0 de 17 entrées (D-1279-10), 29 tests ; capacité ouverte par 1248 (`CAPACITES_METIER`).
- Hors de la fusion compta, faits ensuite : N0 « rien à proposer » côté ia (`rienAProposer`, ia #17, `dev` `99e3e02`) ;
  preuve « langage » ci-dessous (D-1279-16).

### Preuve « langage » avec un vrai modèle (2026-12-18)

- Modèle : `ai/qwen3:4b-instruct-2507-q4_K_M` (instruct, sans « thinking »), servi par **Docker Model Runner**
  (llama.cpp, CPU, sur l'hôte, port 7777, API compatible OpenAI). `ia-en-ligne` le joint par
  `http://host.docker.internal:7777/engines/v1`, admis par `LLM_HOTES_INTERNES` (D-1268-3) ; sans cette liste,
  le démarrage est refusé (`FOURNISSEUR_HORS_PROFIL`), comme attendu.
- Testé : comptabilité `dev` `9404242`, ia `dev` `99e3e02`, `test/socle/ia-reelle` avec `IA_LANGAGE_REEL` : **6/6**.
- Temps : chauffe 49,8 s (un premier appel à froid a dépassé 4 min plus tôt ; la chauffe admet 300 s) ; puis
  `essai/redaction@1` en 13,7 s, `origine` LANGAGE, `provenance.versionLangage` = le modèle ; un libellé hors lexique
  rend `RIEN_A_PROPOSER` (« aucune entrée du lexique »), sans proposition inventée.
- Fiabilité : sans RAG, ce modèle a défini le compte 6052 comme « frais de transport » (faux). C'est ce que les
  garde-fous arrêtent : sources exigées, refus `NON_SOURCEE`, choix fermé dans le plan du dossier, décision humaine.

## Nommé pour plus tard

- Les alternatives rendues à l'humain (plusieurs sources par ligne) ; la consommation de `statut.change` (D-1279-11) ;
  l'axe écrit sur la ligne avec l'analytique (D-1279-4) ; l'ouverture de la capacité après 1248 ; 1280 (le lettrage
  proposé) dans le même dossier ; FE-191.
