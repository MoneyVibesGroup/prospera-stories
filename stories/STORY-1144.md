# STORY-1144 : L'encaissement affecté propose son écriture de trésorerie, lettrée avec la facture

Status: done — **livrée le 2026-12-01** : prospera-paiement-service **#128** (`dev` `8d63568`),
prospera-comptabilite-service **#27** (`dev` `0a541df`), platform-catalog-service **#104** (`dev` `3a4d054`) ; fiche et
contrat annoncés avant le code (stories **#1144**, `main` `6e61ad1`) ; voir « Livraison ». Lot 8 de B, n° 5,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 5 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-271 · **Points :** 8 · **Dépôts :** `prospera-paiement-service` (le fait publié, son schéma) ;
`prospera-comptabilite-service` (tout sauf `import-ecritures` et `automatisation`, à D) ; `platform-catalog-service`
(recopie des manifestes `paiement` 1.4.0 et `comptabilite` 0.10.0) ; `prospera-stories` (sources des manifestes).
**Aucun droit neuf ; un fait publié élargi et versionné, deux faits consommés ; une route de lecture neuve (demande de C).**
**Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1144, AC-1 → AC-6) ; `frontend-stories/FE-159.md`
(« Écarts » 2, 6, 7) ; journal de B, D-L8B-3 point 3 ; fiche STORY-1143 (D-1143-1 → 15 : garde par fait, table,
mois clos et reprise) ; fiches 1147 (`PERIODE_CLOSE`) et 1148 (`CLIENT_CREDITEUR`, `BANQUE_NON_RAPPROCHEE`) ; journal
de C, « → B (2026-12-01, STORY-1105, D-1105-11) » ; code relu sur `origin/dev` : comptabilité **`7278bd2`**, paiement
**`0067c2c`**.

---

## Ce qui existait (relu avant d'écrire)

- **paiement** publie, sans schéma au dépôt, `paiement.encaissement.constate` (notification rattachée),
  `…declare`, `…valide` (sans `encaissementId`), `…annule` et `paiement.encaissement.affecte` — ce dernier
  **seulement** pour l'affectation à la main d'un orphelin (cinq champs : `encaissementId`, `creanceId`,
  `montantImputeMineur`, `devise`, `origineAffectation: MANUELLE`), **sans aucun consommateur** (catalogue des faits de
  `ventes` : `consommateurs: []`). Aucun de ces faits ne dit le canal (le `moyen` d'une déclaration, le fournisseur ou
  la méthode d'une notification restent à la piste d'audit). La créance d'une facture a la clé `FACTURE:<factureId>`,
  `factureId` étant l'identifiant interne de `ventes` (celui de `facturation.facture.emise@1`).
- **comptabilité** (1143) : `faits_de_flux` (une garde par fait, `PROPOSE` / `EN_ATTENTE` / `IGNORE`), table
  `imputation-des-flux@1` (SN), écriture `FLUX` au brouillard, reprise avec report (1147), brouillard bloquant (1148).
  L'écriture de la facture porte, sur la ligne du client, le tiers et la **référence** (numéro de la facture).
- Le lettrage automatique (969) propose par **référence** seulement des groupes équilibrés (ou à un écart sous le
  seuil) : un règlement partiel n'y est jamais proposé.
- 1148 a déjà `CLIENT_CREDITEUR` (à expliquer) et `BANQUE_NON_RAPPROCHEE` (à expliquer chaque mois, D-1148-7).
- Aucune lecture des mouvements des comptes 52 par mois.

## Contrat annoncé avant la fusion du code (2026-12-01)

### Le fait publié : `paiement.encaissement.affecte@1` (prospera-paiement-service)

Topic `paiement.encaissement.affecte` (inchangé), schéma neuf `contrat/schemas/paiement.encaissement.affecte.json`
(draft-07, modèle FERMÉ, BACKWARD). **Publié une fois par encaissement, quand l'argent devient certain sur une
créance** : notification du fournisseur rattachée (`NOTIFICATION`), validation d'une déclaration (`VALIDATION`),
affectation d'un orphelin (`MANUELLE`, comme aujourd'hui). Un encaissement déclaré non validé ne part pas. Les cinq
champs d'aujourd'hui restent (un ajout).

| Champ | Type | Sens |
|---|---|---|
| `schemaVersion`, `eventId`, `orgId`, `occurredAt` | enveloppe de paiement | `occurredAt` = `affecteLe` |
| `organisationId` | 24 hex | la même organisation (graphie des contrats neufs) |
| `encaissementId` | chaîne | la clé de rejeu |
| `creanceId` | `<SOURCE>:<id>` | la créance réglée ; `source`, `sourceId` en clair à côté |
| `origine` | `PSP` \| `DECLARE` | |
| `origineAffectation` | `NOTIFICATION` \| `VALIDATION` \| `MANUELLE` | |
| `montantPayeMineur`, `montantImputeMineur`, `fraisAppliquesMineur`, `netBeneficiaireMineur` | entiers ≥ 0 | tels que figés à l'encaissement |
| `supportesPar` | `PAYEUR` \| `BENEFICIAIRE` | |
| `sourceFrais` | `REEL` \| `BAREME` | |
| `devise` | ISO 4217 | |
| `moyen` | `ESPECES` \| `MOMO_DIRECT` \| `VIREMENT` \| `CHEQUE` \| `null` | une déclaration |
| `fournisseur` | chaîne \| `null` | une notification |
| `methode` | `MOBILE_MONEY` \| `CARTE` \| `VIREMENT` \| `PI_SPI` \| `null` | une notification, quand le fournisseur la dit |
| `survenuLe`, `affecteLe` | ISO 8601 | le jour de l'argent ; le jour où il est devenu certain |

Ni motif, ni auteur, ni nom de payeur (règle de 271, inchangée).

### Le fait décrit : `paiement.encaissement.annule`

Schéma `contrat/schemas/paiement.encaissement.annule.json` du fait **tel qu'il est publié** (aucun changement de
code) : enveloppe, `encaissementId`, `creanceId`, `montantContrePasseMineur`, `devise`, `constateeLe`.

Manifeste `paiement` **1.4.0** : `publie` nomme `paiement.encaissement.affecte@1` ; `paiement.encaissement.annule` garde son nom (le domaine d'échange `paiement.encaissements` le cite).

### La comptabilité (prospera-comptabilite-service)

**Faits consommés** (copies à l'octet dans `contrat/consommes/`) : `paiement.encaissement.affecte@1`,
`paiement.encaissement.annule` ; groupe neuf `comptabilite-flux-de-paiement`, `fromBeginning` ; clé Kafka `orgId`
(les deux topics d'une organisation arrivent dans l'ordre de chacun). Gardés dans `faits_de_flux` (types
`ENCAISSEMENT_AFFECTE`, `ENCAISSEMENT_ANNULE`), même garde unique, mêmes statuts, même reprise que 1143.

**L'écriture d'encaissement** (au brouillard, origine `FLUX`, `saisiePar: flux:paiement`, pièce interne
`PAIEMENT-ENCAISSEMENT-<id>`, type `ENCAISSEMENT_AFFECTE`) :
- débit du compte de trésorerie du canal, du **net encaissé** ;
- débit des frais (63x du canal), **seulement** si le fait les publie à la charge du bénéficiaire ;
- crédit du client de la facture (son tiers, son collectif), du **montant imputé**, avec la **référence** de la ligne
  du client de la facture (son numéro) ;
- `fait { type: ENCAISSEMENT_AFFECTE, id, reference, organisationId, eventId, facture { id, reference, ecritureId } }`.

**La contre-passation proposée** d'un encaissement annulé validé : `fait { type: ENCAISSEMENT_ANNULE, …, encaissement
{ id, ecritureId } }`.

**`GET …/ecritures`** : le filtre `fait` accepte aussi `ENCAISSEMENT_AFFECTE`, `ENCAISSEMENT_ANNULE`.
**`GET /dossiers/{d}/flux`** : les faits de paiement y paraissent (`numero` = l'`encaissementId`).

**Route neuve (demande de C, D-1105-11)** :

| Route | Droit | Réponse |
|---|---|---|
| `GET /api/v1/dossiers/{dossierId}/comptes-de-banque/mois-mouvementes` (`?depuis=AAAA-MM&jusqua=AAAA-MM`) | `comptabilite:dossier:consulter` | 200 `{ dossierId, depuis, jusqua, comptes: [{ compte, libelle, mois: ['AAAA-MM'…] }] }` : chaque compte de classe 52 du dossier qui porte au moins une écriture **validée** dans la fenêtre, et ses mois mouvementés (croissants). Défaut : les douze mois jusqu'au mois courant. 422 `FENETRE_INVALIDE` (bornes mal formées, inversées, plus de 24 mois) |

**La forme exacte, pour le port de C** (`bilan-service`, `src/modules/financement/banques/ports.ts`,
`MouvementsBancairesDuDossier.moisMouvementes(depuis, jusqua)` → `[{ compte, libelle, mois: ['AAAA-MM'] }] | null`,
précision de C du 01/12 après bilan #199, `dev` `5969124`) :

```
GET /api/v1/dossiers/{dossierId}/comptes-de-banque/mois-mouvementes?depuis=2025-12&jusqua=2026-11
Authorization: Bearer <jeton du membre, relayé par bilan>
200 {
  "dossierId": "<24 hex>",
  "depuis": "2025-12",
  "jusqua": "2026-11",
  "comptes": [
    { "compte": "5211", "libelle": "Banques en monnaie nationale", "mois": ["2026-03", "2026-04"] }
  ]
}
```

`comptes` est triée par numéro, `mois` croissants, sans doublon ; un compte sans écriture validée dans la fenêtre
n'y paraît pas (liste vide : aucune relation connue). L'adaptateur de C rend `comptes` tel quel ; 404
`DOSSIER_INTROUVABLE`, 403 (droit) ou 503 (dossier-service) ⇒ `null` côté port. Écart à l'annonce du matin : le champ
s'appelle `compte` (et non `numero`), pour coller au port.

**Manifeste `comptabilite` 0.10.0** (ajouts) : `consomme` += les deux faits ; `routesLectureSeule` += la route.
**Table `imputation-des-flux@1` 1.1.0** (ajout `encaissements`, SN). **Fichiers communs (D-L8-1)** : `app.module.ts`
(rien de neuf : le module `flux` existe), manifestes ; aucune migration ; aucune collection neuve.

## Ce qui doit être vrai à la fin

| AC | Critère | Où |
|---|---|---|
| AC-1 | Le canal décide du compte et du journal : banque 5211 (BQ), mobile money 552 (BQ jusqu'à 1155, qui donne son journal et un compte par portefeuille), espèces 5711 (CA) ; un canal inconnu ⇒ ligne de trésorerie `IMPUTATION_A_CHOISIR` (`CANAL_INCONNU`) | `ecriture-d-encaissement.spec.ts`, socle `flux` |
| AC-2 | Frais publiés à la charge du bénéficiaire ⇒ ligne de charge distincte (6318 banque, 6317 monnaie électronique, 6315 carte), net au compte de trésorerie ; sans frais publiés, aucune ligne de frais | idem |
| AC-3 | L'écriture porte la référence de la facture ; validée, la règle REFERENCE de 969 propose le lettrage avec la facture | `propositions.spec.ts`, socle |
| AC-4 | Partiel ⇒ proposition de lettrage PARTIEL ; trop-perçu ⇒ le surplus reste au crédit du client (`CLIENT_CREDITEUR`, 1148) | idem |
| AC-5 | Annulé : brouillard ⇒ retiré (piste `ECRITURE_ABANDONNEE`) ; validée ⇒ contre-passation proposée au brouillard | `flux-de-paiement.spec.ts`, socle |
| AC-6 | Rejeu ⇒ une écriture ; équilibre vérifié avant le brouillard | socle |
| 1147 | Mois clos ⇒ `EN_ATTENTE` `PERIODE_CLOSE`, puis report d'un geste | socle |
| C | Les mois mouvementés des comptes 52 | `mois-mouvementes.spec.ts`, socle |

## Décisions retenues par défaut (contestables)

- **D-1144-1 — Le fait est `paiement.encaissement.affecte@1`, publié par paiement (dépôt de B)** à chaque encaissement
  devenu certain sur une créance (notification rattachée, validation, affectation), et non les faits `constate` /
  `valide` : un seul fait, une seule clé (`encaissementId`), qui porte le canal et les frais. Le topic existant n'avait
  aucun consommateur ; ses cinq champs restent.
- **D-1144-2 — Le canal se lit sur le fait, le compte dans la table** : paiement publie ce qu'il sait (`moyen`,
  `fournisseur`, `methode`), la comptabilité décide du compte (`imputation-des-flux@1`, section `encaissements`) :
  `ESPECES` → espèces ; `VIREMENT`, `CHEQUE`, méthode `VIREMENT` ou `PI_SPI` → banque ; `MOMO_DIRECT`, méthode
  `MOBILE_MONEY` → mobile money ; méthode `CARTE` → carte (banque 5211, frais 6315). Une notification sans méthode : le
  compte de trésorerie est à choisir. Aucun numéro de compte dans le code.
- **D-1144-3 — Le dossier vient de la facture** : `FACTURE:<factureId>` ⇒ le fait `FACTURE_EMISE` gardé (même
  organisation émettrice) ⇒ son dossier, son cabinet, son écriture. Rien n'est demandé à paiement ni à D. Facture
  inconnue : `EN_ATTENTE` `FACTURE_INCONNUE` ; reçue mais pas proposée : `EN_ATTENTE` `FACTURE_NON_PROPOSEE` ; ignorée :
  `IGNORE` `FACTURE_IGNOREE` ; autre source que `FACTURE` : `IGNORE` `SOURCE_NON_TENUE`. Quand une facture est
  proposée, les encaissements qui l'attendaient sont retraités aussitôt ; la reprise les reprend aussi.
- **D-1144-4 — Le client et la référence sont ceux de la ligne du client de l'écriture de la facture** (son tiers, son
  compte, sa référence) : jamais un autre auxiliaire ; la règle REFERENCE de 969 rapproche les deux lignes.
- **D-1144-5 — Les montants** : crédit du client = `montantImpute` ; débit de trésorerie = `netBeneficiaire` ; frais =
  imputé − net, qui doit valoir `fraisAppliques` si `BENEFICIAIRE` et 0 si `PAYEUR` ; sinon `IGNORE`
  `FAIT_INCOHERENT` (jamais « arrangé », D-1143-8).
- **D-1144-6 — La date est le jour UTC de `survenuLe`** (le jour de l'argent, pas celui de la validation) ; mois clos :
  D-1143-11 tel quel.
- **D-1144-7 — Le lettrage partiel par référence** : un groupe de même référence que les restes n'équilibrent pas
  (au-delà du seuil d'écart) devient une proposition `REFERENCE` **partielle** : le côté le plus faible est pris entier,
  l'autre dans l'ordre des dates jusqu'à concurrence ; écart nul ; acceptée telle quelle, elle fait un lettrage
  `PARTIEL` (969). La machine ne lettre jamais (Q3).
- **D-1144-8 — Le trop-perçu** : l'écriture crédite le client de tout l'imputé ; la facture soldée, le surplus reste au
  crédit, et `CLIENT_CREDITEUR` (1148) le montre à expliquer. `paiement.creance.troppercu.constate` n'est pas consommé :
  il redirait ce que l'écriture porte déjà.
- **D-1144-9 — L'annulation** : encaissement inconnu ⇒ `EN_ATTENTE` `ENCAISSEMENT_INCONNU` (retraitée quand il arrive) ;
  encaissement non écrit ⇒ il passe `IGNORE` `ENCAISSEMENT_ANNULE`, l'annulation `IGNORE` `SANS_ECRITURE` ; écriture au
  brouillard ⇒ retirée par la machine (piste `ECRITURE_ABANDONNEE`, auteur `flux:paiement`), l'annulation `IGNORE`
  `ECRITURE_RETIREE` ; écriture validée ⇒ contre-passation **proposée** au brouillard (l'inverse exact si tout
  l'imputé est annulé ; sinon client au débit, trésorerie au crédit, du montant annulé), datée du jour de
  l'annulation (jamais avant l'écriture) ; un lettrage existant se défait à la main.
- **D-1144-10 — Qui propose** : `flux:paiement`, provenance `PROPOSE_PAR_LA_MACHINE`, piste `ECRITURE_PROPOSEE`,
  capacité `comptabilite/imputation-des-flux@1` (D-1143-10).
- **D-1144-11 — Les mois mouvementés des comptes 52 (C, D-1105-11) sont servis ici** : la story écrit dans les
  comptes 52, la lecture est voisine. Écritures **validées** seulement (un brouillard s'abandonne), tous exercices du
  dossier. Le **jeton du membre**, relayé par bilan, comme la comptabilité le fait vers `dossier-service` : aucune
  identité de service neuve (`auth-service` est prêté à D).

## Hors périmètre (nommé)

- Le journal et les comptes par portefeuille de mobile money (1155) ; SMT, CIMA, SFD (pas de table, comme 1143).
- Les encaissements d'une créance qui n'est pas une facture de `ventes` (échéances de prêt, primes).
- Délettrer automatiquement à l'annulation ; un rapprochement bancaire (la banque reste « à expliquer », D-1148-7).

## Réponse aux « Écarts » de FE-159 (D-L8B-3)

2. *Faits à publier* (B : encaissement affecté, trop-perçu) : **servi** — `paiement.encaissement.affecte@1` publié par
   paiement (D-1144-1) ; le trop-perçu n'a pas besoin de son fait : l'écriture crédite le client de tout l'imputé, le
   surplus reste au crédit et `CLIENT_CREDITEUR` (1148) le montre (D-1144-8).
6. *Lettrage* : **proposé**, jamais accompli : la ligne du client porte la référence de la facture ; validée, la règle
   RÉFÉRENCE propose le lettrage, partiel si l'encaissement l'est (D-1144-7).
7. *Bientôt* : frais du prestataire (ligne distincte seulement s'ils sont publiés à la charge du bénéficiaire) et
   contre-passation d'un encaissement annulé : **servis** (AC-2, AC-5). TVA sur cession, dotation recalculée : 1146.

## Livraison (2026-12-01)

- **paiement #128** : `dev` **`8d63568`** (`headRefOid` `b128d7b`, arbres identiques) : `faitDEncaissementAffecte` publié
  à la notification rattachée, à la validation, à l'affectation ; schémas `paiement.encaissement.affecte.json` (sha256
  LF `58aed9f5…736f`) et `paiement.encaissement.annule.json` (`ab55285a…8bf2`).
- **comptabilité #27** : `dev` **`0a541df`** (`headRefOid` `fa86184`, arbres identiques ; cinq commits) : `src/flux/`
  (`faits-de-paiement`, `ecriture-d-encaissement`, `flux-de-paiement.consumer`, `mois-mouvementes.service`), le service
  des flux mis en commun (`cadre`, `ecrire`, relance de ce qui attend), lettrage partiel, copies à l'octet, manifeste
  0.10.0, et l'arrêt du producteur Kafka (voir « Écarts »).
- **catalogue #104** : `dev` **`3a4d054`** (`headRefOid` `f06afdb`) : `comptabilite` 0.10.0 et `paiement` 1.4.0 seuls
  (`financement` reste à 0.4.0 : la 0.5.0 de C n'est pas servie).

### Preuves

- comptabilité, Node 25 : 86 suites, 81 vertes, 1 298 tests (les rouges du poste : client Kafka, copies épinglées des
  checkouts partagés) ; **Node 24 (image `verification`) : 86/86 suites, 1 327 tests** ;
- paiement, Node 24 : `encaissements` et `notifications`, 23 suites, **304 tests** ; registre Karapace (`jest-schemas`)
  **19/19** : les deux schémas s'enregistrent en BACKWARD ;
- `compose up` : service sain ; socle sur pile `grp-b` neuve, **chaque suite dans son conteneur** : `flux-paiement`
  (neuve) 8/8, `flux` 13, `lettrage` 26, `periodes` 15, `controles` 9, `ecritures` 19, `validation` 28, `tiers` 27,
  `tenue` 16, `factures` 14 — 175 tests ; puis **les neuf ensemble** (les huit de 1143 + `flux-paiement`) : 149 tests,
  **sortie 0 en 208 s** (le piège « Jest did not exit » est levé, voir « Écarts ») ;
- `flux-paiement` : encaissement par virement avec frais (5211 net, 6318 frais, client de la facture avec sa
  référence), rejeu (3 réceptions, 1 écriture), lettrage RÉFÉRENCE partiel proposé puis accepté `PARTIEL`, encaissement
  arrivé avant sa facture (`FACTURE_INCONNUE` puis proposé, espèces au journal CA, 5711), annulation au brouillard
  (retiré, piste `ECRITURE_ABANDONNEE` par `flux:paiement`), annulation validée (contre-passation proposée, liée),
  créance hors facture (`SOURCE_NON_TENUE`), mois mouvementés (5211 : `2026-03`) et 422 ;
- mutation **30/30** sur assertion (canaux, frais, cohérence, contre-passation, lecture, lettrage partiel, fenêtre des
  mois, préfixes de la table, arrêt du producteur) ; lint 0, `tsc` 0 ; catalogue : garde verte (48), `manifeste` 83/83.
- Verrou Docker : 09:33 → 09:54, 09:54 → 10:06, 10:10 → 10:15 ; rendu, aucun conteneur `grp-b` ; C et D prévenus.

### Écarts à l'annonce

- La route des mois mouvementés rend `compte` (et non `numero`) : la forme du port de C (précision du 01/12).
- `paiement.encaissement.annule` garde son nom au manifeste (le domaine d'échange le cite) ; consommé tel quel.
- Hors contrat : **l'arrêt du producteur Kafka attend les envois en vol** (`producteur-kafka.service.ts`) : le client
  d'administration d'un topic en préparation restait ouvert après la fermeture de l'application — c'était la suite qui
  gardait le processus ouvert (socle `tiers` : « Cannot log after tests are done » ; les huit suites ensemble : « Jest
  did not exit », piège de 1143).
- Un mois clos sur un encaissement passe par l'écriture commune (`ecrire`), prouvée par le socle de 1143 ; pas de cas
  neuf dans `flux-paiement`.
