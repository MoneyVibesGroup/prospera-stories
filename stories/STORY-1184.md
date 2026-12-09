# STORY-1184 : les prospects du cabinet, jusqu'au dossier ouvert

Status: in-progress — **partie 1** (le cycle du prospect et l'ouverture du dossier) **fusionnée le 2026-12-09**
(cabinet #12, `dev` `c11a004`) ;
**partie 2** (la proposition devient une mission de 1089, « gagné » rattache la mission) **en attente de C** (suite de
STORY-1089, D-1089-28 → 34, **fusionnée** : cabinet #10, `dev` `a66b7a9`) — lot 8 de D, n° 13

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 13. « Fini quand » : prospect, origine, étape, prochaine
action et sa date ; une proposition devient une mission de 1089 ; « gagné » ouvre le dossier client par la route
existante de `dossier-service`.
**Épic :** EPIC-279 (CH-P4, « gestion interne du cabinet ») · **Points :** 5 · **Dépend de :** 1089 (cabinet-service #1 :
socle, missions, lettre, lien d'acceptation) et sa **suite** (demande de D, journal de D « → C (2026-12-08, STORY-1184) »,
docs #1369 ; réponse de C annoncée #1370, `main` `9627d04`, fiche STORY-1089 « Suite », D-1089-28 → 34) pour la partie 2
seulement ; `dossier-service` (`POST /api/v1/dossiers`, `PATCH /api/v1/dossiers/{id}/affectation`, routes existantes de B :
appel seulement).
**Maquette :** FE-175 (validée le 30/11, bloc FE-173 → 178 ; choix par défaut des questions 1 → 5 retenus) : page
« Prospects » ; « 3 actions à faire aujourd'hui » ; cinq étapes et leurs compteurs (à contacter, rendez-vous,
proposition, gagné, perdu) ; origine ; prochaine action en une phrase et sa date ; ajout paresseux (un nom, un
téléphone) ; avancer sans écrire (rendez-vous prérempli, « rappeler dans 3 jours », perdu en un clic, reprise) ; la
proposition est la mission de FE-144 ; « gagné » = lettre signée **et** dossier ouvert, jamais un clic ; l'associé voit
tout, le collaborateur les siens ; l'associé envoie la lettre et ouvre le dossier.
**Dépôts :** `prospera-cabinet-service` (C titulaire du socle ; dossier `src/modules/prospects/` de D, D-L8-2 ; worktree
`_wt-d-cabinet`, branche `MNV-1184` depuis `origin/dev` `685ec41`) ; `auth-service` (prêté par B, worktree `_wt-d-auth`) :
deux droits de tenant hors du jeton, en PR à part.

## Ce qui existait déjà

- Le socle de cabinet-service (1089) : garde des modules, droits lus par `GET /moi/droits` (`SourceDesDroits`), portée
  du dossier, projection des dossiers (`dossier.created`, `dossier.updated`), `Horloge`, `refus`, `DOSSIERS_SOUS_GARDE`.
- La mission (1089, 1090, 1226) : sous un dossier seulement (`Mission.dossierId` requis sur `dev` `685ec41`).
- `dossier-service` (B) : `POST /api/v1/dossiers` (rôle `TENANT_ADMIN` du jeton, attestation de mandat obligatoire,
  forme juridique et type d'entité obligatoires, NIF facultatif, corps en liste blanche stricte) ; `PATCH
  /api/v1/dossiers/{id}/affectation` (`TENANT_ADMIN`, `responsableUserId`).
- Aucune route de prospect (relevé de A, 30/11, confirmé sur `dev` `685ec41`).

## Ce qui doit être vrai à la fin (critères)

Partie 1 (sans C) :

- **AC-1** — **Ajouter un prospect** = un nom et un téléphone : il arrive « à contacter », la prochaine action « Appeler
  <nom> pour proposer un rendez-vous » datée d'aujourd'hui, responsable = son auteur. Un nom déjà prospect du cabinet
  (`PROSPECT_EN_DOUBLE`) ou déjà client (dossier du portefeuille, `DEJA_CLIENT`) est refusé (409), comparaison sans
  casse, accents ni ponctuation ; téléphone absent ou illisible : 400.
- **AC-2** — **La fiche se complète après** : personne à contacter et sa qualité, téléphone, e-mail, adresse, activité,
  origine `{ code, de? }` (recommandé par un client, adressé par un confrère, appel ou visite, site ou réseaux, salon,
  autre). « Adressé par un confrère » est une origine sans récompense, distincte du parrainage (FE-175 écart 6, Q5).
- **AC-3** — **Avancer sans écrire** : « Rendez-vous pris » (date et heure ; à défaut, prochain jour ouvré à 10 h) ;
  « Pas de réponse » (rappeler dans 3 jours, date de la dernière relance gardée) ; une prochaine action libre datée ;
  « Perdu » avec un motif en un clic (le prix, un autre cabinet, pas prêt, ne répond plus, autre + texte), gardé sur la
  carte ; « Reprendre contact » le remet à contacter **en gardant l'ancien motif**. Une transition hors de la table :
  409 `TRANSITION_INTERDITE`.
- **AC-4** — **La page** : compteurs des cinq étapes dont la somme est le nombre de prospects visibles ; les actions à
  faire aujourd'hui (et en retard) ; un prospect ouvert (à contacter, rendez-vous) a toujours une prochaine action datée ;
  un prospect perdu n'en a pas et garde son motif ; filtres étape et responsable (« les miens »).
- **AC-5** — **Droits et portée** : un collaborateur voit et gère **ses** prospects (un autre lui répond 404) ; l'associé
  voit et gère tous ceux du cabinet ; seul l'associé ouvre le dossier ; jamais une donnée d'une autre organisation
  (lecture croisée prouvée) ; module fermé : refus de la garde de `missions`.
- **AC-6** — **Ouvrir le dossier** (« Ouvrir son dossier », associé) : exige une lettre de mission signée du prospect ;
  appelle `POST /api/v1/dossiers` de `dossier-service` **avec le jeton de l'associé** avec ce que l'on sait (nom,
  téléphone, e-mail, adresse, activité, dirigeant = le signataire), la forme juridique et le type de client demandés, et
  l'attestation de mandat = la lettre signée (référence : sa date et son empreinte) ; puis affecte le dossier au
  responsable du prospect ; le prospect passe « gagné » avec son `dossierId`. Idempotent (un gagné rend son dossier
  sans rappeler `dossier-service`) ; deux clics simultanés n'ouvrent qu'un dossier ; un refus de `dossier-service` est
  relayé par son code, une panne rend 503 `DOSSIER_SERVICE_INDISPONIBLE` et le prospect reste où il était.
- **AC-7** — Preuves : unitaires des règles pures (mutations), e2e sur vrai MongoDB en jeu de répliques sous Node 24
  (deux organisations, associé et collaborateur, faux `dossier-service` HTTP qui contrôle jeton et corps, lettre signée
  simulée par le port de la partie 2), **mutations du service visées à 100 %**, invariants du socle, build, lint des
  fichiers touchés, `cabinet-service` levé sain (§1.5 : module Nest neuf).

Partie 2 — **⏸ en attente de la demande → C** (suite de 1089, SHA `dev` relayé par la session de groupe) :

- **AC-8** ⏸ — **« Faire une proposition »** compose une mission de 1089 pour le prospect (`ProspectEnPortee`,
  D-1089-29) par `MissionsService` : le prospect passe « proposition » tout seul ; le prix de la carte est celui de la
  mission (HT, TTC par périodicité), jamais ressaisi ; une seule mission vivante par prospect (409 `MISSION_EN_COURS`).
  Sans personne à contacter, « Qui signera la lettre ? » est demandé d'abord.
- **AC-9** ⏸ — **La prochaine action d'une proposition se déduit de la mission** (FE-175 écart 5) : lettre prête →
  « Envoyer la lettre à … » ; envoyée → « Relancer … : le lien est valable jusqu'au … » trois jours après l'envoi ; lien
  expiré, annulé ou bloqué → « Envoyer un nouveau lien » ; signée → « … a signé la lettre : ouvrir son dossier client ».
  Seule la date de la dernière relance se stocke. L'envoi de la lettre reste à l'associé (`missions:mission:envoyer`).
- **AC-10** ⏸ — **Perdu** annule le lien actif ; une lettre signée ne se « perd » plus (409).
- **AC-11** ⏸ — **« Gagné »** : la lettre signée lue chez `MissionsService` remplace le port de la partie 1 ; après la
  création du dossier, `rattacherAuDossier(organisationId, missionId, dossierId, par)` (D-1089-32) publie
  `missions.mission.signee@1` ; la mission signée apparaît dans « Mission et factures » du dossier. Une mission de
  prospect n'entre ni dans la facturation ni dans la rentabilité (D-1089-34, déjà vrai).
- **AC-12** ⏸ — e2e du chemin complet sur vrai backend : prospect ajouté, rendez-vous, proposition, lettre signée par le
  lien, dossier créé, mission rattachée ; mutations du service à 100 %.

## Décisions retenues par défaut (contestables)

- **D-1184-1** — **Où** : dossier `src/modules/prospects/` (`DOSSIERS_SOUS_GARDE` : `prospects: 'missions'`, comme
  `temps` et `rentabilite`), module Nest `ProspectsModule`, collection neuve `prospects_fiches`. Rien dans
  `src/modules/missions/` (la partie 2 appellera `MissionsService` exporté).
- **D-1184-2** — **Deux droits** au manifeste `missions` 0.6.0 (C7), attribués dans `auth-service` hors du jeton :
  `missions:prospect:gerer` (associé, collaborateur, `TENANT_ADMIN`, `TENANT_USER`) : ajouter un prospect, lire et
  avancer **les siens** ; `missions:prospect:superviser` (associé, `TENANT_ADMIN`) : lire et avancer **tous** ceux du
  cabinet, ouvrir le dossier. FE-175 proposait `prospects:consulter|gerer` et la demande à C `missions:prospect:consulter|gerer` :
  repliés, parce que « consulter » ne distinguait rien (chaque membre lit ses prospects) et que la ligne de partage
  de FE-175 Q1 est « les siens » / « tous et l'ouverture ». La portée se lit au geste par `SourceDesDroits` (le port de
  la garde, jeton du membre relayé) : une lecture de plus chez auth par requête, sans cache (gestes rares).
- **D-1184-3** — **Le modèle** (prêt pour la partie 2, sans migration) : `organisationId`, `responsableId`, `nom`,
  `cleDuNom` (unique par organisation), `telephone`, `contact?` `{ nom, qualite? }`, `email?`, `adresse?`, `activite?`,
  `origine?` `{ code, de? }`, `etape` (`A_CONTACTER`, `RENDEZ_VOUS`, `PROPOSITION`, `GAGNE`, `PERDU` : l'étape
  `PROPOSITION` est dans l'énumération dès la partie 1, aucun geste de la partie 1 n'y mène), `prochaineAction?`
  `{ texte, date }`, `rendezVous?` `{ date, heure }`, `relances`, `derniereRelanceLe?`, `perte?` `{ motif, texte?, le,
  par, etapeAvant }` (gardée après la reprise, `reprisLe`), `ouverture?` (verrou d'ouverture), `gagne?` `{ dossierId, le,
  par }`, `journal[]` `{ geste, le, par }`. **La mission de la partie 2 se retrouve par `prospectId`** (= `_id` du
  prospect, D-1089-29) : aucun champ de mission n'est stocké ici ; `raisonSociale` de la portée = `nom`.
- **D-1184-4** — **Le nom** : `cleDuNom` = minuscules, sans accents, toute suite de caractères non alphanumériques
  réduite à une espace, bornes retirées ; 2 à 200 caractères. Doublon de prospect : index unique `{ organisationId,
  cleDuNom }` (gagnés et perdus compris), 409 `PROSPECT_EN_DOUBLE` sans dire de qui il est ; déjà client : un dossier
  projeté de l'organisation (hors « Mon cabinet ») de même clé, 409 `DEJA_CLIENT`. Le renommage par la fiche suit les
  mêmes refus.
- **D-1184-5** — **Le téléphone** : 6 à 15 chiffres, `+` en tête permis, espaces, points, tirets et parenthèses tolérés
  (gardé tel que saisi, bornes retirées) ; sinon 400 `TELEPHONE_INVALIDE`. E-mail : forme simple, 320 au plus.
- **D-1184-6** — **Les jours** sont des jours UTC `AAAA-MM-JJ` (Togo, UTC+0), à l'horloge du service ; une date de geste
  (rendez-vous, prochaine action) n'est jamais passée (400 `DATE_PASSEE`) ni à plus de 366 jours (400 `DATE_TROP_LOINTAINE`) ;
  heure `HH:MM`. Prochain jour ouvré : le lendemain, sauté samedi et dimanche (pas de calendrier des fériés).
- **D-1184-7** — **La table des gestes** (partie 1) :

  | Geste | Depuis | Vers | Prochaine action |
  |---|---|---|---|
  | ajout `{ nom, telephone }` | — | `A_CONTACTER` | « Appeler <nom> pour proposer un rendez-vous », aujourd'hui |
  | rendez-vous `{ date?, heure? }` | `A_CONTACTER`, `RENDEZ_VOUS` | `RENDEZ_VOUS` | « Rendez-vous avec <nom> à <heure> », jour du rendez-vous |
  | relance | `A_CONTACTER`, `RENDEZ_VOUS` | inchangée | « Rappeler <nom> », aujourd'hui + 3 jours ; `relances` + 1 |
  | prochaine action `{ texte, date }` | `A_CONTACTER`, `RENDEZ_VOUS` | inchangée | le texte (200 au plus) et la date |
  | perdu `{ motif, texte? }` | `A_CONTACTER`, `RENDEZ_VOUS` | `PERDU` | aucune ; `perte` gardée |
  | reprise | `PERDU` | `A_CONTACTER` | « Reprendre contact avec <nom> », aujourd'hui ; `perte` gardée |
  | fiche (PATCH) | toute étape sauf `GAGNE` | inchangée | recalculée si le nom change |
  | ouverture du dossier | `A_CONTACTER`, `RENDEZ_VOUS`, `PROPOSITION` + lettre signée | `GAGNE` | aucune |

  Autre cas : 409 `TRANSITION_INTERDITE` `{ etape, geste }` ; un gagné : 409 `PROSPECT_GAGNE` sur la fiche (le dossier
  fait foi). Motif `AUTRE` sans texte : 400 `MOTIF_A_PRECISER`. La partie 2 ajoute la proposition et `PROPOSITION` aux
  départs de « perdu » et de « relance ».
- **D-1184-8** — **Chaque geste est une écriture conditionnelle** (`findOneAndUpdate` sur l'organisation, la portée et
  les étapes de départ) : deux gestes concurrents ne passent pas tous deux une transition. Aucun fait, donc pas de
  transaction.
- **D-1184-9** — **La liste** : `GET /prospects?etape=&responsable=moi|<membreId>` ; compteurs des cinq étapes sur les
  prospects visibles après le filtre de responsable, avant celui d'étape (leur somme = `total`) ; `aFaire` : les
  prospects ouverts dont la prochaine action est datée d'aujourd'hui ou avant (`enRetard`), date puis nom ; liste triée
  par date de prochaine action (les sans-date à la fin) puis nom ; 1 000 au plus (`tronque`).
- **D-1184-10** — **L'ouverture du dossier** (`POST /prospects/{id}/dossier`, `missions:prospect:superviser`) :
  1. un gagné rend `{ dossierId, deja: true }` sans appel ; 2. la lettre signée est lue par le port
  `LettresDesProspects` (partie 1 : **aucune**, 409 `LETTRE_NON_SIGNEE` ; partie 2 : la mission signée du prospect chez
  `MissionsService`) ; 3. un dossier du portefeuille de même clé : 409 `DEJA_CLIENT` ; 4. verrou `ouverture` posé
  atomiquement (un autre en cours depuis moins de 2 min : 409 `OUVERTURE_EN_COURS`) ; 5. `POST
  {DOSSIER_SERVICE_URL}/api/v1/dossiers` avec le jeton de l'associé : `raisonSociale` = nom, `formeJuridique` et
  `typeEntite` (du corps, obligatoires : l'écran préremplit SARL et ENTREPRISE), `pays` (du corps, défaut `TG`),
  `telephone`, `email?`, `adresse?`, `secteur` = activité, `dirigeants: [{ nom, fonction }]` = le signataire de la lettre
  (sinon la personne à contacter, sinon aucun), `attestationMandat: { atteste: true, qualiteSignataire` (du corps, défaut
  « Associé, signataire de la lettre de mission »)`, reference: « Lettre de mission signée le JJ/MM/AAAA — SHA-256
  <16 premiers> » }` ; 6. `PATCH …/dossiers/{id}/affectation { responsableUserId }` = responsable du prospect (échec : le
  dossier est ouvert, `affectation: 'A_REFAIRE'` dans la réponse, journalisé) ; 7. le prospect passe `GAGNE` avec
  `gagne.dossierId`, verrou levé. Refus de `dossier-service` (400, 403, 409, 422) : même statut, `code` et `message` de
  `dossier-service` (`details.source: 'dossier-service'`) ; 5xx, délai (`DOSSIER_DELAI_MS`, 5 s), injoignable ou adresse
  absente : 503 `DOSSIER_SERVICE_INDISPONIBLE` ; dans tous ces cas le verrou est levé et le prospect reste où il était.
  Reste nommé : une coupure du service entre la création chez `dossier-service` et l'écriture du gagné laisse un dossier
  sans prospect gagné ; le nouvel essai est alors arrêté par `DEJA_CLIENT` dès que la projection a reçu le dossier.
- **D-1184-11** — **Aucun fait publié** en partie 1 (FE-175 proposait `prospect.cree`, `prospect.perdu`,
  `prospect.gagne` : aucun consommateur ; nommé pour plus tard). Le gagné se dit par le dossier ouvert (`dossier.created`
  de B) et, en partie 2, par `missions.mission.signee@1` au rattachement.
- **D-1184-12** — **Une seule organisation** : chaque lecture et écriture porte l'organisation du jeton ; lecture croisée
  entre deux organisations prouvée en e2e (404 `PROSPECT_INTROUVABLE`, liste vide, même nom permis dans l'autre).
- **D-1184-13** — **Configuration** (communs) : `DOSSIER_SERVICE_URL` (origine du service, sans `/api/v1` ; vide :
  ouverture indisponible, 503) et `DOSSIER_DELAI_MS` (5 000).

## Contrat (annoncé avant le code)

Sous `/api/v1/cabinet`, `@ExigeModule('missions')`.

| Route | Droit | Rend |
|---|---|---|
| `GET /prospects?etape=&responsable=` (lecture) | `missions:prospect:gerer` | `{ compteurs, total, aFaire[], prospects[], tronque }` |
| `GET /prospects/{prospectId}` (lecture) | `missions:prospect:gerer` | `Prospect` |
| `POST /prospects` `{ nom, telephone }` | `missions:prospect:gerer` | 201 `Prospect` |
| `PATCH /prospects/{prospectId}` `{ nom?, telephone?, contact?, email?, adresse?, activite?, origine? }` (`null` efface) | `missions:prospect:gerer` | `Prospect` |
| `POST /prospects/{prospectId}/rendez-vous` `{ date?, heure? }` | `missions:prospect:gerer` | `Prospect` |
| `POST /prospects/{prospectId}/relance` | `missions:prospect:gerer` | `Prospect` |
| `POST /prospects/{prospectId}/prochaine-action` `{ texte, date }` | `missions:prospect:gerer` | `Prospect` |
| `POST /prospects/{prospectId}/perdu` `{ motif, texte? }` | `missions:prospect:gerer` | `Prospect` |
| `POST /prospects/{prospectId}/reprise` | `missions:prospect:gerer` | `Prospect` |
| `POST /prospects/{prospectId}/dossier` `{ formeJuridique, typeEntite, pays?, qualiteSignataire? }` | `missions:prospect:superviser` | `{ prospect, dossierId, deja, affectation: 'FAITE' \| 'A_REFAIRE' }` |

Un prospect d'un autre membre, pour qui n'a que `gerer`, répond 404 comme un inconnu.

```text
Prospect = { id, nom, telephone, contact: { nom, qualite? } | null, email | null, adresse | null, activite | null,
  origine: { code: RECOMMANDE_PAR_UN_CLIENT | ADRESSE_PAR_UN_CONFRERE | APPEL_OU_VISITE | SITE_OU_RESEAUX | SALON | AUTRE,
             de? } | null,
  etape: A_CONTACTER | RENDEZ_VOUS | PROPOSITION | GAGNE | PERDU, responsableId,
  prochaineAction: { texte, date, aujourdhui, enRetard } | null, rendezVous: { date, heure } | null,
  relances, derniereRelanceLe | null,
  perte: { motif: PRIX | AUTRE_CABINET | PAS_PRET | NE_REPOND_PLUS | AUTRE, texte?, le, etapeAvant } | null, reprisLe | null,
  dossierId | null, gagneLe | null, creeLe, modifieLe }
compteurs = { A_CONTACTER, RENDEZ_VOUS, PROPOSITION, GAGNE, PERDU }
```

Refus nommés : 400 `NOM_INVALIDE`, `TELEPHONE_INVALIDE`, `EMAIL_INVALIDE`, `DATE_INVALIDE`, `HEURE_INVALIDE`,
`DATE_PASSEE`, `DATE_TROP_LOINTAINE`, `MOTIF_A_PRECISER`, `ETAPE_INCONNUE` (et la validation des corps) ; 404
`PROSPECT_INTROUVABLE` ; 409 `PROSPECT_EN_DOUBLE`, `DEJA_CLIENT`,
`TRANSITION_INTERDITE`, `PROSPECT_GAGNE`, `LETTRE_NON_SIGNEE`, `OUVERTURE_EN_COURS` ; 503
`DOSSIER_SERVICE_INDISPONIBLE` ; relayés de `dossier-service` ; du socle `MISSIONS_NOT_ENTITLED`, `DROIT_INSUFFISANT`,
`DROITS_INDISPONIBLES`. Aucun fait. Manifeste `missions` **0.6.0** : droits + 2 (`missions:prospect:gerer`,
`missions:prospect:superviser`), lectures + 2 (`GET /api/v1/cabinet/prospects`, `GET
/api/v1/cabinet/prospects/{prospectId}`) ⇒ recopie au catalogue → B ; droits attribués dans `auth-service`.
Partie 2 (annoncée ici, codée après le SHA de C) : `POST /prospects/{prospectId}/proposition` et les gestes de la lettre
(envoi, nouveau lien, annulation, dépôt du scan, lecture de la lettre) sous `/prospects/{prospectId}/proposition…`, avec
les droits de 1089 (`missions:mission:preparer`, `missions:mission:envoyer`, `missions:mission:consulter`) ;
`Prospect.proposition` (vue de la mission, prix HT et TTC) ; manifeste 0.7.0.

## Fichiers communs (D-L8-1)

`src/app.module.ts` (import de `ProspectsModule`), `src/socle/etat-des-modules/modules-heberges.ts`
(`DOSSIERS_SOUS_GARDE` : `prospects`), `src/socle/invariants.spec.ts` (son contrôleur),
`src/vendor/manifestes/missions.manifest.ts` et `ORIGINE.json` (copie de 0.6.0), `src/config/configuration.ts` et
`src/config/env.validation.ts` (`DOSSIER_SERVICE_URL`, `DOSSIER_DELAI_MS`), `README.md` (les prospects). Manifeste
`missions` de `prospera-stories` (fichier de C) : 0.6.0. Aucune dépendance, aucun Dockerfile, aucune migration (collection
neuve, index déclarés au schéma). Rien dans `src/modules/missions/` ni `honoraires/` (C y code sa suite en parallèle :
rebase sur `origin/dev` avant la fusion).

## Demandes

- → C (information) : manifeste `missions` 0.6.0 (deux droits, deux lectures) ; les droits proposés dans la demande
  (`consulter|gerer`) deviennent `gerer|superviser` (D-1184-2). La partie 2 attend le SHA de la suite de 1089.
- → B : recopie du manifeste `missions` 0.6.0 au catalogue (après la fusion, SHA donné) ; `auth-service` prêté : deux
  droits hors du jeton (PR de D, dite dans « Passations »).
- → A (FE-175, information) : contrat ci-dessus ; l'ouverture prend `formeJuridique` et `typeEntite` ; les refus sont des
  codes (aucun à l'écran).

## Nommé pour plus tard

- Faits `prospect.*` (D-1184-11) ; rappel des actions du jour par notification (FE-175 écart 7) ; changement de
  responsable ; import d'une liste de contacts ; honoraires attendus par étape ; calendrier des jours fériés pour le
  prochain jour ouvré ; effacement des prospects avec l'organisation (routes d'instance « à créer » du manifeste).

## Livré — partie 1 (2026-12-09)

- **prospera-cabinet-service #12** (`dev` `c11a004`), qui remplace #9 (sa branche ne se rebasait plus sans conflit sur
  `src/socle/invariants.spec.ts` après STORY-1266 ; push forcé exclu) : dossier `src/modules/prospects/` (domaine pur,
  `ProspectsService`, `ProspectsController` : 10 routes sous `/api/v1/cabinet/prospects`, adaptateur HTTP de
  `dossier-service` : `POST /api/v1/dossiers` puis l'affectation, avec le jeton de l'associé ; port des lettres : partie 1,
  409 `LETTRE_NON_SIGNEE`). Communs annoncés (#1372) : `app.module.ts`, `modules-heberges.ts` (`prospects: 'missions'`),
  `invariants.spec.ts`, manifeste `missions` 0.6.0 vendu à l'octet (`ORIGINE.json`), `configuration.ts`,
  `env.validation.ts` (`DOSSIER_SERVICE_URL`, `DOSSIER_DELAI_MS`), `.env.example`, `README.md`. Collection
  `prospects_fiches` ; aucune dépendance, Dockerfile, migration ni fait.
- **auth-service #70** (`dev` `2a026ab`) : `missions:prospect:gerer` (tous les rôles du cabinet), `missions:prospect:superviser`
  (associé), hors du jeton.
- **→ B** : recopie du manifeste `missions` 0.6.0 au catalogue — **servie** par B : platform-catalog-service #139 (`dev`
  `38ebe58`, depuis stories `main` `1095098`), journal de B #1391. **→ C** : prévenu (manifeste, droits).
- **Partie 2** (proposition = mission de prospect, « gagné » rattache la mission par `rattacherAuDossier`) : le contrat de C
  est fusionné (cabinet #10, `a66b7a9`) ; elle se code dans une session neuve (AC-8 → 12).

## Preuves — partie 1

- Node 25 : unitaires prospects + invariants 40/40, lint 0, tsc 0, mutations pures 55/55 ; Node 24 (Docker) : unitaires 39 suites 478/478, e2e prospects 12/12, toutes les e2e 7 suites 63/63, tsc 0, build 0, `cabinet-service` sain (§1.5 : runtime + compose grp-d, /health 200, 401 sans jeton, 0 secret aux journaux) ; mutations du service 45/45 (43/46, deux cas e2e de plus, une équivalente nommée).
- CI GitHub absente du dépôt ; règle du 09/12 : étapes du workflow jouées sur le poste, commentaire « Preuves locales (sans
  CI GitHub) » sur la PR. Fusion `gh pr merge 12 --rebase --delete-branch` ; arbre de `dev` = arbre prouvé (`d76904d`).
- Verrou Docker pris par scripts autonomes (trap : rendu à zéro conteneur `grp-d`), rendu à 14:05, 14:35 et à la fin de la
  reprise ; aucun message de verrou.

## Pièges — partie 1

- **Une PR dont la base bouge deux fois** (1266 puis la suite de 1089) : sans push forcé, la branche d'origine ne se
  rebase plus côté GitHub au premier conflit ; une branche neuve (`MNV-1184-p1`) et une PR neuve, l'ancienne fermée en
  la nommant.
- **Quatre groupes sur un verrou** : deux attentes de plus de 2 h perdues (boucle de 240 × 30 s) ; la boucle se borne
  par `TENTATIVES`/`ATTENTE` (1440 × 10 s).
- **Une passe de mutations interrompue** laisse la mutation en cours écrite dans le fichier : `git status` avant toute
  reprise, `git checkout --` du fichier, puis `--depuis=N`.
