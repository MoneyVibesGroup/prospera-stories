# STORY-1164 : Le reporting du mois en une page

Status: done — **livrée le 2026-12-07** : prospera-comptabilite-service **#47** (`dev` `6891c62`) et **#48**
(`dev` `f12af96`), platform-catalog-service **#130** (`dev` `37a821e`) ; fiche et contrat annoncés avant la fusion
(stories **#1295**, `main` `c6f9054`) ; voir « Livraison ». Lot 8 de B, n° 22, `coordination/PLAN-LOT-8-2026-11-27.md`
§2.1 ligne 22 ; identifiant réservé le 26/11, D-L8B-1.

> **Amendée le 2026-12-24 par [STORY-1318](STORY-1318.md)** (demandes de A pour FE-165) : noms et libellés du PDF,
> échéances, champs ajoutés, aperçu, refus d'envoi, signes. Le contrat à coder est celui de 1318.

**Épic :** EPIC-276 · **Points :** 5 · **Dépôts :** `prospera-comptabilite-service` (tout sauf `import-ecritures` et
`automatisation`, à D) ; `platform-catalog-service` (recopie du manifeste `comptabilite` 0.21.0) ; `prospera-stories`
(source du manifeste). **Dépend de :** STORY-1147 (livrée).
**Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1164, AC-1 → AC-4) ; `frontend-stories/FE-165.md`
(« Écarts » 1 → 11, « Questions » 1 → 5) ; fiche STORY-1147 (D-1147-8 et D-1147-14, « nommé pour 1164 ») ;
STORY-461 (délais constatés) ; `bilan-service` `origin/dev` `cb4f08a` (compte de résultat, SIG, table de passage
`syscohada-revise@2.4`) ; code relu sur `origin/dev` de la comptabilité **`d52cb92`**.

---

## Pourquoi

Le dirigeant d'une PME reçoit au mieux sa liasse une fois l'an. Le livre (chap. 13) veut, chaque mois clos, une page :
ce que le mois a donné, l'argent disponible et à venir, les délais clients et fournisseurs, ce qui attend le mois
suivant, et le mot du cabinet. STORY-1147 clôt les mois ; rien ne s'en servait pour le dirigeant.

## Ce qui existait (relu avant d'écrire)

- **La clôture du mois** (1147) : `PeriodesService.etat` rend chaque mois (`CLOTUREE` / `OUVERTE`) et sa dernière
  clôture (`id`, `numero`, `empreinte` de la balance du début de l'exercice au dernier jour). Le fait
  `comptabilite.periode.cloturee@1` est publié ; aucun consommateur.
- **Le grand livre** (966) : `GrandLivreService.comptesMouvementes(portee, exercice, { du, au }, codesDesANouveaux)` rend,
  par compte, l'ouverture, les à-nouveaux, les mouvements de la période et le solde de clôture, en `bigint`.
- **La balance âgée** (968) : la fonction pure `balanceAgee` et la lecture des lignes non lettrées des collectifs
  (`CLIENT`, `FOURNISSEUR`, `SALARIE`) avec leur échéance, dans `AuxiliairesService` (privée).
- **Le PDF figé sans bibliothèque** (1154) : `rendreLeProcesVerbal` (une page A4, Helvetica WinAnsi, octets
  déterministes, SHA-256) ; **le rangement à la GED** par la route de service de `document-service`
  (`RangementALaGedHttp`, jeton de service, `A_RANGER` sans exception).
- **Rien du reporting** : aucune route, aucune collection, aucun appel à `fiscal-service`, aucun fait vers
  `notification-service`. Aucune formule de SIG dans la comptabilité : elles vivent dans `bilan-service` (table de
  passage, `CompteResultatProductionService`, `EvaluateurFormuleService`), les délais constatés dans `bfr.ts` (461).
- **L'envoi par `notification-service`** : sa route directe (`/service/envois`) est réservée aux messages porteurs d'un
  secret (`CHEMIN_D_ENTREE_INADAPTE` sinon) ; les messages du système passent par un **fait consommé** (patron de
  1165, 1166, 1177). Il n'y a ni « canal choisi au dossier » ni adresse du dirigeant (FE-165, écart 8).

## Contrat annoncé avant le code (2026-12-02)

Manifeste `comptabilite` **0.21.0** (ajouts seulement) : trois routes de lecture, un fait publié
`comptabilite.reporting.envoye` (v1). **Aucun droit neuf.** Deux collections neuves (`mots_du_reporting`, en ajout
seul ; `envois_de_reporting`), au plan d'effacement C13. Aucune migration. **Fichiers communs (D-L8-1)** :
`app.module.ts` (module `reporting`), le manifeste (source ici, recopie au catalogue). Un appel sortant neuf : `GET {fiscal-service}/echeances?dossierId=`
au **jeton du membre** (adresse `FISCAL_SERVICE_URL`, facultative).

| Route (sous `/api/v1/dossiers/{dossierId}/exercices/{exerciceId}/reporting`) | Droit | Réponse |
|---|---|---|
| `GET /mois/{periode}` | `comptabilite:dossier:consulter` | 200 `ReportingDuMoisDto` |
| `PUT /mois/{periode}/mot` `{ faitsMarquants, decisionsAttendues }` | `comptabilite:ecriture:saisir` | 200 `ReportingDuMoisDto` |
| `POST /mois/{periode}/envoi` `{ canal: 'EMAIL' }` | `comptabilite:periode:cloturer` | 201 `EnvoiDeReportingDto` (200 : déjà envoyé pour cette clôture) |
| `GET /envois` | `comptabilite:dossier:consulter` | 200 `EnvoisDeReportingDto` |
| `GET /mois/{periode}/pdf` (`?version=`) | `comptabilite:dossier:consulter` | 200 `application/pdf`, en-tête `X-Empreinte-Sha256` |

`ReportingDuMoisDto` : `dossierId`, `exerciceId`, `referentiel`, `periode`, `du`, `au`, `devise`, `cloture { id, numero,
clotureLe, empreinte }`, `balance { au, empreinte, concordeAvecLaCloture }`, `formules { table, sha256 }`,
**`chiffres`** (`mois`, `cumul`, `moisN1` | `null`, `cumulN1` | `null` : `chiffreAffaires`, `margeCommerciale`,
`valeurAjoutee`, `excedentBrutExploitation`, `resultatNet` ; `comparaisonN1 { statut: DISPONIBLE | SANS_EXERCICE_PRECEDENT
| MOIS_N1_NON_CLOS, periode }`), **`tresorerie`** (`disponible`, `actif`, `passif`, `prevision[] { horizonJours, au,
encaissements, decaissements, solde }`), **`delais`** (`creancesClients`, `creancesEchues`, `dettesFournisseurs`,
`clientsJours` | `null`, `fournisseursJours` | `null`, `assiettes { chiffreAffairesTtc, achatsTtc, jours }`),
**`obligations`** (`statut: DISPONIBLE | INDISPONIBLE`, `raison`, `mois`, `echeances[] { etat, date, periode, statut }`),
**`mot`** (`faitsMarquants`, `decisionsAttendues`, `ecritPar`, `ecritLe`) | `null`, **`messages[]`** (trois phrases),
**`envoi`** (le dernier, ou `null`). Montants : entiers signés, dans la devise de tenue (francs entiers, comme la
balance de la comptabilité — **pas** les unités mineures × 100 de `balance-service` et `bilan-service`).

`EnvoiDeReportingDto` : `id`, `periode`, `version`, `clotureId`, `clotureNumero`, `canal`, `sha256`, `octets`,
`envoyePar`, `envoyeLe`, `statut: DEMANDE`, `rangement { statut: RANGE | A_RANGER, ref | raison }`.
`EnvoisDeReportingDto` : `envois[]` (récents d'abord), `moisAEnvoyer[]` (mois clos dont la dernière clôture n'a pas
d'envoi, dans l'ordre).

**Refus** : 404 `PERIODE_INCONNUE` ; 400 `PERIODE_MALFORMEE` ; **409 `PERIODE_NON_CLOSE`** (`details { periode,
closJusquAu }`, « Le mois d'août 2026 n'est pas encore clos ») ; **409 `REPORTING_HORS_REFERENTIEL`** (SFD-BCEAO,
CIMA) ; **409 `REPORTING_DEJA_ENVOYE`** (le mot d'un mois déjà envoyé pour sa dernière clôture) ; **422
`CANAL_INDISPONIBLE`** (`WHATSAPP` : `details.canal`) ; 404 `REPORTING_NON_ENVOYE` (le PDF d'un mois jamais envoyé) ;
400 sur un corps hors contrat (mot de plus de 2 000 caractères chacun).

**Le fait `comptabilite.reporting.envoye` v1** (outbox, dans la transaction de l'envoi ; clé : `organisationId`) :
`eventId`, `schemaVersion`, `organisationId`, `dossierId`, `exerciceId`, `periode`, `version`, `envoiId`, `clotureId`,
`canal`, `document { sha256, octets }`, `messages[]` (les trois phrases), `envoyePar`, `envoyeLe`. Ni nom, ni adresse,
ni identifiant de tiers.

## Ce qui doit être vrai à la fin

- AC-1 : les cinq blocs, du mois et du cumul, comparés au même mois de N-1 quand il est clos à la comptabilité.
- AC-2 : un mois ouvert est refusé (409 `PERIODE_NON_CLOSE`) ; tout se recalcule des écritures validées au dernier jour,
  jamais saisi (seul le mot du cabinet l'est).
- AC-3 : le PDF figé (SHA-256), rangé à la GED du dossier ; l'envoi est demandé à `notification-service` par le fait.
- AC-4 : les SIG viennent de la **même** table de passage que `bilan-service` (copie à l'octet, empreinte épinglée), et un
  test compare, sur une même balance, les sorties de la comptabilité à celles de `bilan-service` (fixture produite par
  son code `cb4f08a`) ; les délais suivent la formule d'`enJours` de 461.

## Décisions retenues par défaut (contestables)

- **D-1164-1 — un module `reporting`** dans la comptabilité ; rien n'est stocké des chiffres : la lecture recalcule (AC-2).
- **D-1164-2 — les formules** : copie à l'octet de `scripts/referentiels/sources/table-de-passage-syscohada-2.4.json` de
  `bilan-service` (`cb4f08a`) sous `src/vendor/table-de-passage/` (sha256 épinglé, `-text`) ; rattachement par le plus
  long préfixe, premier poste `COMPTE_RESULTAT` de règle `PRODUIT` / `CHARGE` ; SIG par leurs `operandes` en cascade
  (`XA` marge commerciale, `XB` chiffre d'affaires, `XC` valeur ajoutée, `XD` EBE, `XI` résultat net) ; position de
  trésorerie par le marqueur `tresorerie`, créances et dettes par le marqueur `bfr` (`CREANCES_CLIENTS`,
  `DETTES_FOURNISSEURS`). SN et SMT lisent cette table (les comptes du SMT sont ceux du SN) ; SFD-BCEAO et CIMA : 409
  `REPORTING_HORS_REFERENTIEL`. Les surcharges de table d'une organisation (bilan, STORY-058) ne sont pas lues ici.
- **D-1164-3 — le mois et le cumul** : le mois = mouvements du mois (hors à-nouveaux) ; le cumul = du début de
  l'exercice au dernier jour du mois ; les positions (trésorerie, créances, dettes) = soldes au dernier jour.
- **D-1164-4 — N-1** : l'exercice précédent tenu au journal (`tenues_exercice.precedente`), même mois civil un an plus
  tôt, **clos** à la comptabilité ; sinon `null` et le motif (`SANS_EXERCICE_PRECEDENT`, `MOIS_N1_NON_CLOS`).
- **D-1164-5 — la balance lue** : celle des écritures validées au dernier jour, au moment de la lecture ; son empreinte
  (même calcul que la clôture) est rendue avec `concordeAvecLaCloture`. Les à-nouveaux passés après la clôture de
  janvier (D-1147-8, « nommé pour 1164 ») y entrent : ils ne touchent aucun SIG ; l'écart est dit, pas refusé.
- **D-1164-6 — la prévision à 30 et 60 jours** = disponible au dernier jour + reste signé des lignes non lettrées
  `CLIENT` et `FOURNISSEUR` dont l'échéance tombe au plus tard à J+30 (J+60), échues comprises (même lecture que la
  balance âgée de 968). Les salariés n'y entrent pas (la paie, 1145).
- **D-1164-7 — les délais** : `arrondi(montant × jours / assiette)`, `null` si l'assiette est nulle (la formule
  d'`enJours` de 461), sur le cumul : `jours` = 30 × mois écoulés de l'exercice (base 360 de 461 sur douze mois).
  Assiettes **TTC mesurées** dans la comptabilité (469 : « les délais du métier se calculent TTC ») : clients = chiffre
  d'affaires `XB` + TVA facturée (`443`) ; fournisseurs = achats (postes marqués `masse_analyse: ACHATS`) + TVA
  récupérable sur achats (`4452`). Déclaration versionnée `reporting-du-mois@1` (à valider par un expert). Écart
  assumé avec 461 côté fournisseurs : 461 rapporte au coût des ventes du modèle (prévisionnel), ici aux achats constatés.
- **D-1164-8 — les obligations du mois suivant** : `fiscal-service` `GET /echeances?dossierId=` au jeton du membre ;
  retenues celles dont la date tombe dans le mois suivant. Absent, en panne ou refusé : bloc `INDISPONIBLE` et sa
  raison ; le reporting ne tombe pas. Les cotisations sociales (« le 15 ») ne sont pas inventées (écart 6).
- **D-1164-9 — le mot du cabinet** : deux textes (faits marquants, décisions attendues), 2 000 caractères chacun, en
  ajout seul (le dernier vaut, auteur et date) ; écrit par le collaborateur (`comptabilite:ecriture:saisir`). Après
  l'envoi de la dernière clôture du mois : 409 `REPORTING_DEJA_ENVOYE` (le mois envoyé est figé, question 5).
- **D-1164-10 — les trois messages** : les ventes toujours, puis les deux plus fortes variations relatives parmi la
  marge, l'argent disponible, les clients en retard et le résultat (face au même mois de N-1, sinon au mois précédent),
  en phrases simples (« Vos ventes ont baissé de 12 % : … »).
- **D-1164-11 — l'envoi** : associé seul (`comptabilite:periode:cloturer`, aucun droit neuf ; écart 9) ; canal `EMAIL`
  seul (`WHATSAPP` : 422 `CANAL_INDISPONIBLE`, écart 8) ; un envoi par clôture : un nouvel envoi du même mois exige une
  réouverture puis une nouvelle clôture (version n + 1) ; le rejeu rend 200 et l'envoi existant (il retente seulement
le rangement d'un PDF resté `A_RANGER`). Dans UNE transaction :
  l'envoi (PDF figé, SHA-256) et le fait ; puis le rangement à la GED (`cible=REPORTING_MENSUEL`, `cibleId` = l'envoi,
  `origine=GENERE`), `A_RANGER` sans faire tomber l'envoi. Statut de l'envoi : `DEMANDE` (l'accusé de
  `notification-service` est nommé pour plus tard).
- **D-1164-12 — le PDF** : le moteur sans bibliothèque de 1154, extrait dans `src/common/pdf.ts` (plusieurs pages si
  besoin ; une seule page : octets identiques à ceux de 1154).
- **D-1164-13 — pas d'entrée de piste** : l'envoi ne change aucune écriture ; la trace est l'envoi lui-même (ajout seul,
  auteur, date, empreinte) et le fait.

## Réponse aux « Écarts » de FE-165

1 (backend) : servi. 5 (formules) : D-1164-2, D-1164-7. 6 (TVA, cotisations) : D-1164-8, nommé. 7 (PDF à la GED) :
D-1164-11, D-1164-12. 8 (canal, adresse du dirigeant) : `EMAIL` seul ; destinataires résolus par `notification-service`
(→ D). 9 (droits) : droits existants (D-1164-9, D-1164-11). 2, 3, 4, 10, 11 : données de démonstration et app de
l'entreprise, à A.

## Demandes

- **→ D** : `notification-service` consomme `comptabilite.reporting.envoye@1` et prévient le dirigeant (les comptes
  client du dossier, comme 1177), par e-mail ; non bloquante (l'envoi reste `DEMANDE`).
- **→ A** : information à la livraison (FE-165 débloquée), types à régénérer.

## Livraison (2026-12-07)

- **comptabilité #47** (`dev` `b51b31a` → `6891c62`, cinq commits rebasés sur `c24c402` de A, CORRECTIFS-6 ;
  `headRefOid` `f4c837a`, arbres identiques) et **#48** (`dev` `f12af96`, `headRefOid` `8b47d61`, arbres identiques : le
  commit poussé après l'ouverture de #47, voir « Écarts »). Module `src/reporting/` (calcul pur `soldes.ts`,
  `reporting.ts`, `rapport.ts` ; service, contrôleur, DTO, schémas, fait, porte vers `fiscal-service`), copie épinglée
  `src/vendor/table-de-passage/` (sha256 `0caa1c0f…`, `-text`), fixture `test/fixtures/bilan-service/reporting-1164.golden.json`
  (produite par le code de `bilan-service` `cb4f08a`, script hors dépôt), moteur PDF extrait dans `src/common/pdf.ts`,
  `AuxiliairesService.lignesAAger` (balance âgée inchangée), plan d'effacement, `openapi.json` régénéré, manifeste 0.21.0.
- **catalogue #130** (`dev` `37a821e`, arbres identiques) : `comptabilite` 0.21.0 recopié depuis `prospera-stories@c6f9054`
  ; seul `comptabilite` change (`paie` non recopié : STORY-1145). `manifestes:garde` : rouge sur `paie` seul (attendu).

### Preuves

- **Node 24, image `verification`** de `dedd61b` (= `f12af96`) : **123/123 suites, 1 843 tests verts** (3 sautés).
- **Socle sur une pile `grp-b` neuve** (Mongo rs0, vrai Kafka) : `reporting` **7/7** (mois ouvert 409, cinq blocs de
  juillet recalculés face à juillet 2025, balance qui concorde avec la clôture, prévision, délais 210 j, échéances lues
  au jeton du membre, premier exercice sans N-1, mot, envoi 403 / 422 / 400 / 201, PDF servi à l'octet et à l'empreinte,
  fait valide au schéma, rejeu 200, mot 409, historique, version 2 après réouverture et reclôture) ; `tiers` 27/27 et
  `caisse` 17/17 (les deux extractions) sur `3b36294`. **CI GitHub de #47 et #48** : unitaires et socle complets verts
  (dont `cloture`, D-970-10).
- **`compose up -p grp-b`** (image `runtime`, sans surcharge de développement) : `healthy` ; `/health` 200 ; les routes
  du reporting répondent 401 sans jeton ; l'OpenAPI vivant porte les cinq chemins.
- **AC-4** : sur deux balances, les neuf SIG, la trésorerie nette, les créances clients et les dettes fournisseurs de la
  comptabilité égalent ceux de `CompteResultatProductionService`, `BilanProductionService` et `bfrReel` ; le délai
  clients d'un exercice de douze mois sans TVA égale `delaisConstates` de 461.
- **Mutation** : **21/21 mutants rouges** (soldes, délais, TVA, prévision, retard, messages, obligations, PDF, N-1).
  Deux ont d'abord survécu (le plus long préfixe ; trois messages au plus) : deux cas ajoutés ; le second a révélé un
  défaut (le message « clients en retard » se classait par une variation négative et ne sortait jamais), corrigé.
- Lint 0 sur les fichiers touchés ; `tsc` 0 ; `nest build` 0 ; octets du procès-verbal de 1154 inchangés (deux
  empreintes relevées avant et après l'extraction). **Verrou Docker** 06/12 22:27 → 22:38 et 07/12 18:06 → 18:17,
  rendus par la trappe ; aucun conteneur `grp-b`.

### Écarts à l'annonce

- Aucun sur le contrat. Le dernier commit (score des messages, deux cas de test) a été poussé sur la branche initiale
  après le renommage de la branche de la PR (`MNV-1164-b`, rebasée sur CORRECTIFS-6) : il est passé par **#48**.
- `RangementDto` renommé `RangementDuReportingDto` (garde des classes homonymes de CORRECTIFS-6).

## Nommé pour plus tard

- L'accusé de `notification-service` (`notification.envoi.delivre`) : l'envoi reste `DEMANDE`.
- Les surcharges de table d'une organisation (bilan, STORY-058) ; SFD-BCEAO et CIMA (409).
- Les cotisations sociales du mois suivant (avec 1145, la paie) ; WhatsApp ; l'app de l'entreprise.
- Un retour au mois précédent pour la comparaison du cumul ; `MOIS_N1_NON_CLOS` n'est prouvé qu'en unitaire.

## Hors périmètre

L'écran (FE-165, à A) ; l'app de l'entreprise ; l'accusé de remise de `notification-service` ; WhatsApp ; un reporting
de groupe ; le commentaire proposé par l'assistant.

## Côté `notification-service` (groupe D, contrat du 2026-12-24, avant la fusion du code)

Branche `MNV-1164-notif`, **pas encore fusionnée ni prouvée**. S'accorde avec STORY-1318, § 15 et § 16.

### Ce qui part

- À la lecture de `comptabilite.reporting.envoye@1` : chaque **dirigeant** (`CLIENT_DIRIGEANT`) dont l'accès au dossier est
  `INVITE` et le compte `ACTIVE` reçoit un **e-mail avec le PDF figé en pièce jointe**, et une cloche sans document.
  Un salarié (`CLIENT_MEMBRE`) ne reçoit rien.
- Le PDF est lu à la route du § 16 de 1318 **au moment de la remise**, à chaque essai. Ses octets ne sont écrits ni en
  base, ni dans la file, ni au journal. Empreinte et taille sont comparées à `document {sha256, octets}` du fait ; un
  écart, ou plus de 5 Mo, et l'e-mail ne part pas.
- Document toujours illisible après les essais : **aucun e-mail**, et une cloche au membre qui a envoyé, qui lui dit de
  télécharger le document et de le remettre lui-même. Un e-mail de reporting ne se rejoue pas à la main, pour la même raison.
- Rien pour un envoi d'avant la mise en service (`REPORTING_MENSUEL_DEPUIS`), ni de plus de 30 jours.

### Fait publié : `notification.reporting.remise@1`

Topic `notification.reporting.remise`, par l'outbox, dans la transaction qui constate le dernier résultat. Clé de partition :
`organisationId`. En-têtes `eventId` et `schemaVersion`.

| Champ | Forme |
|---|---|
| `eventId` | chaîne non vide, **pas un UUID** : `reporting-remise:<envoiId>:<rang>`, fixé quand le fait est écrit dans l'outbox ; une republication garde le même. Livraison au moins une fois : c'est lui qui dédoublonne |
| `rang` | entier ≥ 1 : 1 pour le premier état final de l'envoi, 2 pour le suivant, sans trou |
| `schemaVersion` | `1` |
| `occurredAt` | ISO 8601 UTC, l'instant du dernier résultat ; **pour l'affichage seulement** |
| `organisationId`, `dossierId`, `envoiId` | recopiés tels quels du fait reçu (`envoiId` = l'envoi de comptabilité) |
| `etat` | voir le tableau |
| `destinataires`, `confies`, `echecs` | entiers ≥ 0 ; `confies + echecs = destinataires`, toujours |
| `orgId` | égal à `organisationId` : l'enveloppe commune à tous les topics `notification.*` l'exige |

Le schéma est **ouvert** (`additionalProperties: true`, règle de tous les contrats de ce service) : le consommateur ignore un
champ qu'il ne connaît pas. Ni nom, ni adresse, ni identifiant de personne.

| `etat` | `destinataires` | `confies` | `echecs` | Quand |
|---|---|---|---|---|
| `CONFIE_AU_SERVEUR` | N ≥ 1 | N | 0 | tous les e-mails acceptés par le serveur de messagerie |
| `PARTIEL` | N ≥ 2 | 1 à N − 1 | N − `confies` | au moins un accepté et un échoué, quelle que soit la cause |
| `ECHEC` | N ≥ 1 | 0 | N | aucun accepté, et le document n'est en cause pour aucun |
| `DOCUMENT_ILLISIBLE` | N ≥ 1 | 0 | N | aucun accepté, et le document était illisible pour au moins un |
| `SANS_DIRIGEANT` | 0 | 0 | 0 | aucun dirigeant actif à la lecture du fait |
| `TROP_TARD` | 0 | 0 | 0 | fait lu plus de 30 jours après l'envoi ; les comptes ne sont pas lus |

- Les nombres comptent des **e-mails**, un par dirigeant. La cloche n'y entre pas.
- **Un seul fait par envoi en temps normal** (`rang` 1), quand chaque e-mail a son résultat définitif, essais compris. Un
  second fait (`rang` 2) n'est publié que si l'état final change : un e-mail compté en échec, puis accepté. Il porte un
  état complet.
- **Entre deux faits d'un même envoi, le lecteur garde le plus grand `rang`**, quel que soit l'ordre d'arrivée. `occurredAt`
  ne départage rien.
- **Aucun fait**, donc « Remise inconnue » : envoi d'avant la mise en service, consommateur non réglé, ou remise en cours.
- `confies` veut dire accepté par le serveur de messagerie : **ni remis, ni lu**.

```json
{
  "eventId": "reporting-remise:6720aa0e9b1d4a0012340077:1",
  "schemaVersion": 1,
  "rang": 1,
  "occurredAt": "2026-11-06T08:31:12.480Z",
  "orgId": "665f1c2e9b1d4a0012340000",
  "organisationId": "665f1c2e9b1d4a0012340000",
  "dossierId": "665f1c2e9b1d4a0012345678",
  "envoiId": "6720aa0e9b1d4a0012340077",
  "etat": "PARTIEL",
  "destinataires": 2,
  "confies": 1,
  "echecs": 1
}
```

### Réglages à la livraison (compose racine)

`REPORTING_MENSUEL_DEPUIS` (avant le premier envoi), `AUTH_BASE_URL`, `AUTH_JETON_ACCES_CLIENT`, `COMPTABILITE_BASE_URL` et
`REPORTING_JETON_NOTIFICATION` (32 caractères au moins, le même des deux côtés). S'il en manque un, le consommateur ne
démarre pas et le dit au journal ; les faits attendent dans Kafka, le temps de sa rétention.
