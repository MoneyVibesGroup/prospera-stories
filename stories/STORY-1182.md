# STORY-1182 : la facture au temps passé

Status: in-progress — fiche et contrat annoncés avant le code (2026-12-08) — lot 8 de D, n° 11

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 11. « Fini quand » : les temps validés d'une période
deviennent les lignes d'une facture d'honoraires (série et règles de 1090, jamais une seconde numérotation) ; un temps
facturé ne se refacture pas.
**Épic :** EPIC-279 (CH-P4, « gestion interne du cabinet ») · **Points :** 5 · **Dépend de :** 1090 de C
(cabinet-service #2, `3730fcd` : `FacturesService.preparerBrouillon`, série `HON-`), 1181 (#5, `b55f5ed` : le temps
passé, la semaine validée par l'associé).
**Maquette :** FE-174 (validée le 30/11, bloc FE-173 → 178), points 1 à 4 et 6 (la rentabilité, point 5, est 1183) :
« Facturer les 40 h 30 validées de novembre » prépare un brouillon de facture d'honoraires de FE-144 (une ligne par
collaborateur, heures × taux = montant HT, TVA par ligne, sans numéro) ; l'émission prend le prochain `HON-` ; un temps
facturé sort des heures à facturer (« 40 h 30 dans la facture HON-… ») ; un brouillon supprimé libère ses temps, une
facture émise jamais (avoir compris) ; seul le temps d'une semaine verrouillée, d'une mission signée dont le temps se
facture, jamais le temps du cabinet ; deux taux par collaborateur, réglage du cabinet ; « Tout facturer (N factures) ».
Choix par défaut de FE-174 retenus (Q1 deux taux, Q2 missions marquées, Q3 brouillon supprimé : libéré, Q5 associé seul).
**Dépôt :** `prospera-cabinet-service` (C titulaire du socle et de `honoraires` ; sous-dossier
`src/modules/temps/facturation/` de D, D-L8-2 ; worktree `_wt-d-cabinet`, branche `MNV-1182` depuis `origin/dev`
`b55f5ed`). Aucun droit neuf : pas de PR auth.

## Ce qui existait déjà

- Le temps passé (1181) : lignes `temps_lignes` (mission signée et sa chaîne, ou interne), semaine `VALIDEE` par
  l'associé et verrouillée, corrections avec motif ; `TempsService` exporté.
- Les factures d'honoraires (1090) : `HonorairesModule` exporte `FacturesService` ; `preparerBrouillon(dossier, userId,
  { missionId, origine: 'TEMPS', reference?, lignes })` → brouillon sans numéro, puis le chemin commun (modification,
  suppression d'un brouillon, émission par l'associé, numéro `HON-AAAA-NNNNNN` sans trou, PDF figé, avoir, créance).
  Quantités entières (`LigneFactureDto.quantite` entier ≥ 1, `chiffrer` refuse un HT non entier) ; TVA par ligne.
- Aucune route de taux horaire ni de facture au temps (relevé de A, 30/11, confirmé sur `origin/dev` `b55f5ed`).

## Ce qui doit être vrai à la fin (critères)

- **AC-1** — Les heures à facturer d'un mois : par mission, le temps **validé** (semaine `VALIDEE`), d'une mission dont
  le temps se facture, pas encore facturé ; une ligne par collaborateur (minutes, taux, montant HT) ; à côté, le temps
  pas encore validé, les factures au temps déjà préparées ou émises (numéro), les taux manquants. Jamais le temps
  interne, jamais celui d'une autre organisation.
- **AC-2** — Facturer : un brouillon de facture d'honoraires de 1090 (origine `TEMPS`, série unique, sans numéro),
  une ligne par collaborateur, heures × taux = montant HT arrondi au franc ; l'émission est celle de 1090 (`HON-`
  suivant, sans trou ni doublon).
- **AC-3** — Un temps n'entre jamais dans deux factures, même sous deux demandes concurrentes ; un brouillon supprimé
  libère ses temps ; une facture émise (avoir compris) jamais.
- **AC-4** — Réglages (associé) : deux taux entiers par collaborateur (facturé, coût) ; par mission, « le temps se
  facture » (non par défaut) ; un taux changé ne touche pas une facture déjà préparée ; taux manquant : refus nommé.
- **AC-5** — Droits et portée : à facturer et facturer `missions:facture:emettre` ; taux et missions facturables
  `missions:catalogue:gerer` (un collaborateur ne voit ni taux ni montant) ; dossier hors portée 404, archivé 409 ;
  lecture croisée entre organisations prouvée.
- **AC-6** — Preuves : unitaires des fonctions pures (mutations), e2e sur vrai MongoDB en jeu de répliques sous Node 24
  (dont deux facturations concurrentes : une seule passe), invariants du socle, build, lint des fichiers touchés.

## Décisions retenues par défaut (contestables)

- **D-1182-1** — **Où** : sous-dossier `src/modules/temps/facturation/` (dossier `temps`, sous la garde et le manifeste
  de `missions`, D-1181-1), module Nest `FacturationDuTempsModule` (importe `HonorairesModule` et `MissionsModule` de C
  par leurs services exportés seulement). `TempsModule` reste sans dépendance aux factures.
- **D-1182-2** — **Aucun droit neuf** : voir et préparer la facture au temps montre taux et montants ⇒
  `missions:facture:emettre` (associé, TENANT_ADMIN : celui qui émet) ; taux et missions facturables sont un réglage
  du cabinet tenu au Catalogue ⇒ `missions:catalogue:gerer` (associé, TENANT_ADMIN). FE-174 proposait
  `facturation:taux:gerer` : replié (pas de PR auth, pas de recopie de `permission.enum.ts`).
- **D-1182-3** — **Le temps facturable** : ligne non interne de la chaîne de la mission (`chaineId` : avenants
  compris), datée du mois demandé (`mois=AAAA-MM`, UTC, D-1181-3), dont la semaine du membre est `VALIDEE`, sans lot
  actif. Les corrections (D-1181-8) comptent avec leur signe ; un membre dont le total du mois est ≤ 0 n'est pas facturé
  (ses lignes restent à facturer, rendues dans `ecartes`).
- **D-1182-4** — **La mission dont le temps se facture** : un indicateur par chaîne (`temps_missions_facturables`),
  **non par défaut** (FE-174 Q2 : le forfait couvre le temps sauf mission marquée) ; `PUT …/facturation-temps
  { actif }` ; facturer une mission non marquée : 409 `TEMPS_NON_FACTURABLE`.
- **D-1182-5** — **Les taux** (`temps_taux`) : par membre, `tauxFactureHT` et `coutHoraire` entiers en FCFA (0 →
  10 000 000), `nom` (2 → 60 caractères, celui d'auth à l'écran, porté sur la ligne de facture). Le coût n'est lu que
  par 1183. Taux facturé manquant d'un membre à facturer : 422 `TAUX_MANQUANT` (`details.membres`).
- **D-1182-6** — **La ligne de facture** : une par collaborateur, par nom ; libellé « Temps passé — Kofi Santos :
  28 h 30 à 10 000 F de l'heure » ; `quantite` 1 et `prixUnitaireHt` = montant HT = arrondi(minutes × taux ÷ 60) au
  franc, demi supérieur ; TVA : le taux par défaut des réglages de facturation de 1090. Les règles de 1090 veulent des
  quantités entières ; minutes, taux et montant restent au lot (l'état : heures × taux = montant HT, prouvé).
- **D-1182-7** — **Un temps ne se facture qu'une fois** : un lot `temps_factures` et une marque `factureLot` sur chaque
  ligne reprise, posées dans **une transaction**, sous condition d'absence de marque ; une demande concurrente perd :
  409 `TEMPS_DEJA_FACTURE`. Puis le brouillon par `preparerBrouillon` (origine `TEMPS`, référence
  `temps:AAAA-MM:<lot>`) ; s'il échoue, la marque est retirée (compensation) et le refus de 1090 est rendu.
- **D-1182-8** — **Le lot suit sa facture** (rapprochement à chaque lecture ou facturation du dossier, par
  `FacturesService.lister`) : brouillon supprimé ⇒ lot `LIBERE`, temps de nouveau à facturer ; facture émise (quel que
  soit son état ensuite, avoir compris) ⇒ lot `EMISE` avec son numéro, jamais libéré ; lot resté `PREPARATION` plus de
  2 minutes sans son brouillon (arrêt du service) ⇒ libéré ; un brouillon apparu après cette libération est supprimé.
- **D-1182-9** — **« Tout facturer (N factures) »** = N demandes, une par mission (chacune son brouillon) : pas de
  route de lot (chaque facture garde ses refus propres).
- **D-1182-10** — **Aucun fait publié** : l'émission publie déjà `missions.facture.emise@1` (1090) ; 1183 lit les lots
  et les taux dans le même service.

## Contrat (annoncé avant le code)

Sous `/api/v1/cabinet`, `@ExigeModule('missions')`.

| Route | Droit | Rend / corps |
|---|---|---|
| `GET /temps/a-facturer?mois=AAAA-MM&dossierId=` (lecture) | `missions:facture:emettre` | `mois`, `totaux { minutes, montantHT, nonValideMinutes }`, `missions[]` : `dossierId`, `raisonSociale`, `missionId`, `chaineId`, `tempsFacturable`, `aFacturer { minutes, montantHT, lignes[{ membreId, nom?, minutes, tauxHoraire \| null, montantHT \| null }] }`, `nonValideMinutes`, `tauxManquants[]`, `ecartes[]`, `factures[{ lotId, factureId, numero?, etat, minutes, montantHT }]` |
| `GET /temps/taux` (lecture) | `missions:catalogue:gerer` | `taux[{ membreId, nom, tauxFactureHT, coutHoraire, majLe }]`, `missionsFacturables[{ dossierId, chaineId, actif }]` |
| `PUT /temps/taux` | `missions:catalogue:gerer` | `{ membreId, nom, tauxFactureHT, coutHoraire }` → le taux |
| `PUT /dossiers/{d}/missions/{m}/facturation-temps` | `missions:catalogue:gerer` | `{ actif }` → `{ chaineId, actif }` |
| `POST /dossiers/{d}/missions/{m}/factures-temps` | `missions:facture:emettre` | `{ mois }` → 201 `{ lot, facture }` (la vue de facture de 1090) |

Refus nommés : `MOIS_INVALIDE` (400), `TEMPS_NON_FACTURABLE`, `RIEN_A_FACTURER`, `TEMPS_DEJA_FACTURE` (409),
`TAUX_MANQUANT` (422) ; de 1090 et du socle : `MISSION_NON_SIGNEE`, `MISSION_INTROUVABLE`, `DOSSIER_INTROUVABLE`,
`DOSSIER_ARCHIVE`. Collections neuves : `temps_taux`, `temps_missions_facturables`, `temps_factures` ; champ
`factureLot` sur `temps_lignes` (Mongoose, aucune migration). Manifeste `missions` **0.4.0** (lectures + 2, droits
inchangés) ⇒ recopie au catalogue → B.

## Fichiers communs (D-L8-1)

`src/app.module.ts` (import de `FacturationDuTempsModule`), `src/socle/invariants.spec.ts` (ses contrôleurs),
`src/vendor/manifestes/missions.manifest.ts` et `ORIGINE.json` (copie de 0.4.0), `README.md` (la facture au temps,
pour 1183). Manifeste `missions` de `prospera-stories` (fichier de C) : 0.4.0. Aucune dépendance, aucun Dockerfile,
aucune migration. Rien dans `src/modules/honoraires/` ni `src/modules/missions/`.

## Demandes

- → C (information) : manifeste `missions` 0.4.0 (deux lectures), `FacturationDuTempsModule` importe `HonorairesModule`
  et `MissionsModule` ; communs ci-dessus.
- → C (non bloquante) : FE-174 veut qu'une ligne au temps ne se change pas à la main ; `modifier` de 1090 accepte de
  nouvelles lignes sur un brouillon d'origine `TEMPS` (le lot garderait l'ancien calcul). Proposition : refuser la
  modification des lignes d'un brouillon d'origine `TEMPS` (409), sa suppression restant libre.
- → B : recopie du manifeste `missions` 0.4.0 au catalogue.

## Nommé pour plus tard

- Le temps repris d'avant Prospera, jamais facturable (FE-174 écart 3, EPIC-161) ; un historique des taux (1183 lit le
  taux du jour) ; une facture au temps sur plusieurs mois en une fois.
