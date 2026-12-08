# STORY-1183 : la rentabilité par dossier et par collaborateur

Status: done — livré le 2026-12-08 (prospera-cabinet-service #8, `dev` `685ec41`) ; fiche et contrat annoncés avant
le code (prospera-stories #1356) — lot 8 de D, n° 12

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 12. « Fini quand » : honoraires facturés et encaissés
contre le temps valorisé au taux du collaborateur (paramètre du cabinet) ; marge par dossier, par mission, par
collaborateur, par mois.
**Épic :** EPIC-279 (CH-P4, « gestion interne du cabinet ») · **Points :** 5 · **Dépend de :** 1182 (cabinet-service
#6, `a95f129` : les taux `temps_taux`, facturé et coût ; les missions dont le temps se facture), 1181 (#5 : le temps
passé), 1090 et 1226 de C (cabinet-service #2 et #4, `35e5032` : factures et avoirs d'honoraires,
`EncaissementsHtService.parMissionEtParMois`, `budgetMinutes` ; D-1226-4 : C sert l'encaissé HT, `rentabilite` le lit).
**Maquette :** FE-174 (validée le 30/11, bloc FE-173 → 178), point 5, écarts 4, 5, 5 bis, 5 ter, questions 4 et 5 :
page « Rentabilité », associé seul ; trois phrases d'abord (le dossier qui coûte plus qu'il ne rapporte, le plus
rentable, le temps validé pas encore facturé et la marge une fois facturé), puis quatre chiffres (facturé, encaissé,
temps valorisé, marge en F et en %) et trois regards (par dossier et mission, par collaborateur, par mois). Une seule
source par fait : facturé et encaissé viennent des factures d'honoraires (C), le temps de 1181, les taux de 1182 ; aucune
saisie propre. Choix par défaut de FE-174 retenus (Q4 marge sur le facturé HT, avoirs déduits, encaissé à côté ; Q5
associé seul).
**Dépôt :** `prospera-cabinet-service` (C titulaire du socle, de `missions` et `honoraires` ; dossier
`src/modules/rentabilite/` de D, D-L8-2 ; worktree `_wt-d-cabinet`, branche `MNV-1183` depuis `origin/dev` `a95f129`).
Aucun droit neuf : pas de PR auth.

## Ce qui existait déjà

- Le temps passé (1181) : `temps_lignes` (mission signée et sa chaîne, ou interne ; jour `AAAA-MM-JJ` UTC ; corrections
  signées), semaines `temps_semaines` (`VALIDEE` par l'associé) ; la facture au temps (1182) : `temps_taux` (par membre
  `tauxFactureHT`, `coutHoraire`, `nom`), `temps_missions_facturables` (par chaîne), marque `factureLot` d'un temps
  repris dans une facture ; règle `composerFacture` (une ligne par membre, arrondi au franc, demi supérieur).
- Les factures d'honoraires (1090, C) : `FacturesService.listerOrganisation` (vues de facture du portefeuille : `etat`,
  `emiseLe`, `totaux.ht`, `missionId`) et `lister(dossier)` (dont les avoirs : `factureId`, `ht`, `emisLe`) ;
  `MissionsService.lister(dossier)` (`chaineId`, `version`, `etat`, `budgetMinutes` de 1226) ;
  `EncaissementsHtService.parMissionEtParMois(organisationId, { du, au, dossierIds })` (1226) → encaissé HT par
  dossier, mission, chaîne et mois de réception.
- Aucune route de rentabilité (relevé de A, 30/11, confirmé sur `origin/dev` `a95f129`).

## Ce qui doit être vrai à la fin (critères)

- **AC-1** — Sur une période de mois (`du`, `au`), pour l'organisation du jeton : **facturé** (HT des factures émises −
  HT des avoirs), **encaissé** (HT, lu chez C), **temps** (minutes, dont non validées) et **temps valorisé** au coût de
  l'heure de chaque collaborateur (réglage du cabinet, 1182), **marge** = facturé − valorisé, en F et en %.
- **AC-2** — Trois regards et le total : par dossier (et, dessous, par mission à travers ses avenants, avec son budget
  d'heures), par collaborateur, par mois ; **mêmes totaux** (facturé, encaissé, minutes, valorisé, marge) sur les trois
  regards et au total, au franc près, par construction.
- **AC-3** — La part d'un collaborateur (FE-174 écart 5 bis) : les honoraires de chaque dossier répartis selon ce que
  valent ses heures au taux facturé, plus fort reste en entiers ; sa marge = sa part − le coût de ses heures.
- **AC-4** — Le mois pas encore facturé n'est pas une perte (écart 5 ter) : il se dit `PAS_ENCORE_FACTURE` ; les trois
  constats de FE-174 sont rendus (dossiers déficitaires, le plus rentable, le temps validé à facturer et la marge
  qu'il donnerait) ; les taux manquants sont nommés.
- **AC-5** — Droits et portée : `missions:catalogue:gerer` (associé, TENANT_ADMIN : ceux qui lisent déjà le coût de
  l'heure) ; un collaborateur 403 ; jamais le temps interne ; jamais une donnée d'une autre organisation (lecture
  croisée prouvée) ; module fermé : refus de la garde de `missions`.
- **AC-6** — Preuves : unitaires des règles pures (mutations), e2e sur vrai MongoDB en jeu de répliques sous Node 24
  (factures émises, avoir, encaissement, temps validé et non validé, deux collaborateurs, deux organisations),
  **mutations du service visées à 100 %**, invariants du socle, build, lint des fichiers touchés.

## Décisions retenues par défaut (contestables)

- **D-1183-1** — **Où** : dossier `src/modules/rentabilite/` (`DOSSIERS_SOUS_GARDE` : `rentabilite: 'missions'`, comme
  `temps`, D-1181-1), module Nest `RentabiliteModule` : importe `HonorairesModule` et `MissionsModule` de C par leurs
  services exportés seulement, lit en lecture seule les collections de D (`temps_lignes`, `temps_semaines`,
  `temps_taux`, `temps_missions_facturables`). Aucune collection neuve, aucune écriture, aucun fait publié.
- **D-1183-2** — **Aucun droit neuf** : la rentabilité montre le coût de chaque collaborateur ⇒
  `missions:catalogue:gerer` (associé, TENANT_ADMIN), celui qui lit déjà les taux et le coût de l'heure
  (`GET /temps/taux`, D-1182-2). FE-174 proposait `rentabilite:consulter` : replié (pas de PR auth, pas de recopie de
  `permission.enum.ts`).
- **D-1183-3** — **La période** : `du` et `au` en `AAAA-MM` (mois UTC), `du ≤ au`, 24 mois au plus ; par défaut les
  douze derniers mois jusqu'au mois courant (horloge du service). 400 `MOIS_INVALIDE`, `PERIODE_INVALIDE`.
- **D-1183-4** — **Le facturé** : HT de chaque facture émise (tout état sauf `BROUILLON` : émise, payée, annulée) au mois
  de son émission, moins le HT de chaque avoir au mois de **son** émission, rattaché au dossier et à la mission de sa
  facture ; toutes origines (forfait, abonnement, jalon, temps). Lu par `FacturesService.listerOrganisation` et, pour les
  seuls dossiers dont une facture porte un avoir, `FacturesService.lister`.
- **D-1183-5** — **L'encaissé** : `EncaissementsHtService.parMissionEtParMois` (D-1226-4), au mois de réception. Sur une
  période qui couvre la vie des factures, encaissé ≤ facturé ; une période qui commence après l'émission peut montrer
  un encaissé sans facturé (lu tel quel, non corrigé).
- **D-1183-6** — **Le temps valorisé** : tout le temps noté sur une mission (validé ou non ; jamais le temps interne),
  au mois de son jour, au **coût de l'heure du jour** du membre (`coutHoraire`, D-1182-5 ; pas d'historique des taux) :
  par cellule (dossier, chaîne, mois, membre), arrondi(minutes × coût ÷ 60) au franc, demi supérieur (la règle de 1182),
  puis sommé ⇒ les trois regards ont le même total. Membre sans taux : ses minutes comptent, valorisé 0, nommé dans
  `manquants.couts`. La part non validée est rendue (`nonValideMinutes`).
- **D-1183-7** — **La marge** = facturé − valorisé à chaque niveau ; `margePct` = arrondi(marge × 100 ÷ facturé), entier,
  si facturé > 0, sinon `null` (FE-174 Q4 : sur le facturé ; l'encaissé est montré à côté).
- **D-1183-8** — **La part d'un collaborateur** (écart 5 bis) : par dossier, sur la période, facturé et encaissé du
  dossier répartis entre ses membres selon la valeur de leurs heures au **taux facturé** (somme des cellules
  arrondi(minutes × `tauxFactureHT` ÷ 60) ; un membre au total ≤ 0 ou sans taux pèse 0), plus fort reste en entiers
  (égalité : identifiant croissant), signe conservé (avoirs) ; un dossier sans heure qui pèse : sa part va à la ligne
  « non réparti » (`membreId: null`). Sa marge = sa part − le coût de ses heures. Somme des parts = facturé du total.
- **D-1183-9** — **Le mois pas encore facturé** (écart 5 ter) : `etat: 'PAS_ENCORE_FACTURE'` pour un mois au temps
  valorisé > 0 et au facturé nul (sinon `FACTURE`) ; sa marge reste chiffrée (les totaux tiennent) et l'écran lit
  « Pas encore facturé : <valorisé> ».
- **D-1183-10** — **Les trois constats** (FE-174 point 5) : `deficitaires` (dossiers à marge < 0, marge croissante,
  avec `tempsFacturable` : une de ses missions est marquée) ; `plusRentable` (marge > 0 la plus haute ; égalité : raison
  sociale) ; `aFacturer` : le temps d'une semaine `VALIDEE`, non repris (sans `factureLot`), d'une mission marquée, dans
  la période, valorisé comme la facture le ferait (`composerFacture` de 1182, par chaîne et par mois : membres sans taux
  facturé ou au total ≤ 0 exclus), par dossier avec `margeApres` = marge + montant HT. Lecture seule : un brouillon
  supprimé dont 1182 n'a pas encore libéré les temps les garde « en facture » jusqu'à la prochaine lecture de 1182.
- **D-1183-11** — **Missions et dossiers** : une ligne de mission par chaîne (avenants compris) ; `missionId` = sa plus
  haute version (`MissionsService.lister`), `budgetMinutes` de cette version (1226), `tempsFacturable`. Les dossiers sont
  ceux du portefeuille (`RegistreDesDossiers.portefeuille` ; « Mon cabinet » exclu) ; un dossier sans rien sur la
  période n'est pas rendu.
- **D-1183-12** — **Une seule organisation** : chaque lecture porte l'organisation du jeton (`tenantId`) et les dossiers
  de son portefeuille ; lecture croisée entre deux organisations prouvée en e2e.

## Contrat (annoncé avant le code)

Sous `/api/v1/cabinet`, `@ExigeModule('missions')`.

| Route | Droit | Rend |
|---|---|---|
| `GET /rentabilite?du=AAAA-MM&au=AAAA-MM` (lecture) | `missions:catalogue:gerer` | ci-dessous |

`Chiffres` = `{ facture, encaisse, minutes, nonValideMinutes, valorise, marge, margePct | null }` (entiers FCFA HT ;
minutes).

```text
{ du, au, devise: 'XOF',
  totaux: Chiffres,
  parDossier: [{ dossierId, raisonSociale, ...Chiffres,
                 missions: [{ chaineId, missionId, budgetMinutes | null, tempsFacturable, ...Chiffres }] }],
  parCollaborateur: [{ membreId | null, nom | null, ...Chiffres }],      // membreId null : « non réparti »
  parMois: [{ mois, etat: 'FACTURE' | 'PAS_ENCORE_FACTURE', ...Chiffres }],
  constats: { deficitaires: [{ dossierId, raisonSociale, facture, valorise, minutes, marge, tempsFacturable }],
              plusRentable: { dossierId, raisonSociale, marge, margePct } | null,
              aFacturer: { minutes, montantHT,
                           dossiers: [{ dossierId, raisonSociale, minutes, montantHT, marge, margeApres }] } },
  manquants: { couts: [membreId], tauxFactures: [membreId] } }
```

Refus nommés : `MOIS_INVALIDE`, `PERIODE_INVALIDE` (400) ; du socle : `MISSIONS_NOT_ENTITLED`, `DROIT_INSUFFISANT`
(403). Aucune collection neuve, aucune migration. Manifeste `missions` **0.5.0** (lectures + 1 :
`GET /api/v1/cabinet/rentabilite` ; droits inchangés) ⇒ recopie au catalogue → B.

## Fichiers communs (D-L8-1)

`src/app.module.ts` (import de `RentabiliteModule`), `src/socle/etat-des-modules/modules-heberges.ts`
(`DOSSIERS_SOUS_GARDE` : `rentabilite`), `src/socle/invariants.spec.ts` (son contrôleur),
`src/vendor/manifestes/missions.manifest.ts` et `ORIGINE.json` (copie de 0.5.0), `README.md` (la rentabilité).
Manifeste `missions` de `prospera-stories` (fichier de C) : 0.5.0. Aucune dépendance, aucun Dockerfile, aucune
migration. Rien dans `src/modules/honoraires/` ni `src/modules/missions/`.

## Demandes

- → C (information) : manifeste `missions` 0.5.0 (une lecture), `RentabiliteModule` importe `HonorairesModule` et
  `MissionsModule` ; il lit `FacturesService.listerOrganisation` et `lister` (avoirs), `MissionsService.lister`,
  `EncaissementsHtService.parMissionEtParMois` : prévenir D si leur forme change.
- → B : recopie du manifeste `missions` 0.5.0 au catalogue (une lecture neuve ; droits inchangés) — ouverte, SHA
  `685ec41` envoyé à B.

## Nommé pour plus tard

- Un historique des taux (le coût d'un mois passé lu au taux du jour) ; le coût chargé (cotisations, FE-145) ; le
  temps interne réparti sur les dossiers ; l'export de la rentabilité (FE-174 écart 6) ; une vue de la rentabilité dans
  la fiche dossier ; les prospects (1184) : leurs missions ne sont pas des dossiers de rentabilité.

## Livré (2026-12-08)

- **prospera-cabinet-service #8** (`dev` `685ec41`) : dossier `src/modules/rentabilite/` — `domaine/rentabilite.ts`
  (période, valoriser, répartir au plus fort reste en entiers exacts, marge en %, calcul des trois regards et des
  constats), `RentabiliteService` (lectures : portefeuille, temps et semaines, taux et missions marquées de D ;
  `FacturesService.listerOrganisation` et `lister`, `MissionsService.lister`, `EncaissementsHtService` de C),
  `RentabiliteController` (une route). Communs (annoncés, #1356) : `app.module.ts`, `modules-heberges.ts`
  (`rentabilite: 'missions'`), `invariants.spec.ts`, manifeste `missions` 0.5.0 vendu à l'octet (`ORIGINE.json`),
  `README.md` (« La rentabilité »). Aucune collection, écriture, dépendance, Dockerfile, migration, droit ni fait.
  e2e `test/rentabilite.e2e-spec.ts` ; mutations `scripts/recette/1183/mutations-1183.mjs`.
- **Amendé au code** (conforme à l'annonce sinon) : `manquants` est `{ taux: [membreId] }` (un membre au temps compté sans taux), au lieu de `couts` et `tauxFactures` : les deux taux d'un membre se fixent ensemble (1182), les deux listes seraient toujours égales.
- **→ B** : recopie du manifeste `missions` 0.5.0 au catalogue (ouverte, SHA envoyé).

## Preuves

- **Node 25 (local)** : unitaires des règles pures 24/24 ; socle 8 suites (dont `invariants.spec.ts`) vertes ; `tsc --noEmit`
  0 ; lint des fichiers touchés 0 ; mutations des règles pures (`mutations-1183.mjs`) **55/55 tuées**.
- **Node 24 (Docker, verrou de D)** : images `verification` et `runtime` construites, `cabinet-service` levé sain (`grp-d`,
  §1.5) ; e2e `rentabilite` **8/8** (factures 1090 réelles : facture au temps émise, facture manuelle, brouillon, avoir,
  paiement saisi ; deux organisations ; module fermé ; collaborateur 403) ; toutes les e2e **5 suites, 44/44** ;
  unitaires **31 suites, 406/406**.
- **Mutations du service** (`mutations-1183.mjs --e2e`, Node 24, Mongo en jeu de répliques) : **21/21 tuées** (11 à la
  première preuve avant la borne du verrou, 10 à la reprise `--depuis=11` ; e2e rejoué 8/8 sur l'arbre de la reprise).
- **Fusion** : `gh pr merge 8 --rebase` ; arbre de `dev` `685ec41` = arbre prouvé (`3341028`), à l'octet.
- Verrou Docker rendu à zéro conteneur `grp-d` (17:33 et 22:27).

## Pièges

- **Deux conditions qui se doublent** (une facture émise a toujours `emiseLe`, un brouillon jamais ; la règle pure
  refiltre période et portée) : leurs mutations isolées sont équivalentes ; la liste de mutations ne garde que celles
  qu'un test peut voir, et les filtres doublés sont nommés comme tels dans le script.
- **Le poids d'un collaborateur au taux facturé** : la somme des arrondis par cellule peut être positive quand ses
  minutes sont nulles (corrections) ; c'est le total des minutes qui décide s'il pèse (D-1183-8).
- **Un poste mis en pause pendant une preuve** (08/12, ~18:10 → 22:12 à l'horloge du conteneur) : le `timeout` de la
  borne ne compte pas le temps suspendu, le verrou est resté pris de fait 18:01 → 22:27 ; la preuve a repris seule et
  rendu le verrou à zéro conteneur. Une borne de mutations trop courte (11/21) se reprend par `--depuis=N`.

## Suivante

STORY-1184 (les prospects du cabinet, jusqu'au dossier ouvert : module `prospects`, FE-175 ; `_wt-d-cabinet`).
