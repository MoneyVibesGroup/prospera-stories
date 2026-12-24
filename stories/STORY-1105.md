# STORY-1105 : Plusieurs banques par demande, la relation du client avec chacune, le profil de l'entreprise

Status: done — **livrée le 2026-12-01** (groupe C, lot 8, n° 6) : `prospera-bilan-service` #199 (`dev` `5969124`).
Créée le 2026-11-21 à la demande de l'utilisateur, après validation de la maquette de FE-140 (PR #741).

**Service :** `prospera-bilan-service`, module `financement` · **Points :** 5
**Dépend de :** STORY-1083 (livrée) ; STORY-1104 pour le repère d'apport selon le profil (lecture seule, sans blocage).
**Débloque :** STORY-1085 (les exigences varient par profil et par relation), STORY-1086 (un dossier par banque), STORY-1107
(le suivi banque par banque), FE-152.
**Écran :** FE-152 (étape 2 « Les banques »).
**Suite :** STORY-1106.

---

## Pourquoi

STORY-1083 a posé **une seule** banque cible (`banque.code`). Dans la vraie vie, un cabinet remet une demande à **deux ou
trois banques** en même temps, compare les offres, et le client choisit. La liste des pièces **n'est pas la même** pour
chacune : une banque qui tient déjà le compte du client voit ses mouvements et connaît son client ; un nouveau client doit
tout fournir. Elle ne l'est pas non plus pour une **société établie** (qui montre son historique) et une **jeune société**
(qui présente un plan d'affaires).

**Décisions de l'utilisateur (20-21/11) :** pas de consentement BIC ; les pièces dépendent du **profil** de l'entreprise
(société établie ou jeune société) et de la **relation** avec chaque banque (déjà client à compte mouvementé, ou nouveau
client).

## Ce qui est attendu

1. **De 1 à 3 banques** par demande, chacune avec son propre suivi plus tard (1107), choisies dans le référentiel
   `exigences-bancaires-uemoa` ; une banque inconnue prend la « banque générique UEMOA » (FR-2), en gardant son nom.
2. **La relation avec chaque banque** : `CLIENT_MOUVEMENTE` (« déjà client, compte mouvementé ») ou `NOUVEAU_CLIENT`
   (« nouveau client ou compte récent »), préremplie quand elle se déduit.
3. **Le profil de l'entreprise** : `ETABLIE` ou `JEUNE`, déduit et modifiable (avec motif).
4. **Le remplacement de la banque cible unique** de 1083, avec la migration des dossiers existants.

## Décisions retenues par défaut (contestables)

- **D-1105-1 — `banques[]` remplace `banque`.** Contenu de la version du dossier (archivé avec elle, D-1083-10) : de 1 à 3
  entrées `{ id, code, libelle, versionReferentiel, relation, relationSource, note }`.
  - `id` : identifiant stable (24 hexadécimaux), clé de tout le suivi.
  - `code` : code du référentiel (`[A-Z0-9_-]`, 2 à 40) ; banque absente du référentiel : `UEMOA_GENERIQUE`.
  - `libelle` : le nom affiché (« Orabank Togo », « Ecobank Togo »), 2 à 100 ; pour une banque générique, c'est le nom saisi.
  - `versionReferentiel` : la version lue **à l'ajout de la banque**, jamais relue après (D-1083-12, FR-17 : « une nouvelle
    version ne change pas un dossier créé »).
  - `relation` ∈ `CLIENT_MOUVEMENTE`, `NOUVEAU_CLIENT` ; `relationSource` ∈ `SAISIE`, `DEDUITE`, `PAR_DEFAUT` ; `note` (200 au
    plus, facultative : « Compte depuis 2019, recettes domiciliées »).
  - Valeurs de la maquette : BOA Togo `NOUVEAU_CLIENT` (« compte ouvert récemment, peu de mouvements »), Orabank Togo
    `CLIENT_MOUVEMENTE` (« compte depuis 2019, recettes domiciliées »), Ecobank Togo `NOUVEAU_CLIENT` et générique (« pas
    encore cliente »).
- **D-1105-2 — La relation se déduit quand la comptabilité la montre.** Une banque `CLIENT_MOUVEMENTE` est proposée
  (`relationSource = DEDUITE`) quand la balance du dossier client porte un compte de classe 52 dont le libellé nomme la banque
  et qui a des mouvements sur au moins **6 des 12 derniers mois** (seuil par défaut, contestable). Sinon, ou sans balance :
  `NOUVEAU_CLIENT` en `PAR_DEFAUT`, **la plus exigeante** : mieux vaut demander une pièce de trop qu'oublier une pièce. Le
  cabinet confirme ou corrige (`SAISIE`) ; une valeur saisie n'est jamais écrasée par la déduction.
- **D-1105-3 — Le profil.** `profil: { valeur, source, dateCreation, exercicesValides, motif }`.
  - Déduction : `JEUNE` si l'entreprise a moins de **24 mois** à la date de création du dossier de financement **ou** moins
    de **2 exercices validés** dans Prospera ; `ETABLIE` sinon. La date de création est celle du profil de la société
    (RCCM) ; à défaut, la date d'ouverture du dossier client.
  - Référence : Ets Kossi Distribution, SARL créée en mars 2019 (7 ans), exercices 2024 et 2025 validés (2023 à importer) :
    `ETABLIE`. Une société créée en 2025 sans exercice complet : `JEUNE`.
  - Modifiable : `PUT /{id}/profil` `{ valeur, motif }` (motif de 10 à 300 caractères), `source = SURCHARGE`. `DELETE
    /{id}/profil/surcharge` revient à la déduction. Tant que le dossier est `BROUILLON`, le profil déduit se recalcule à la
    lecture ; il est **figé** à `PRET`, en même temps que la liste des exigences.
- **D-1105-4 — Les routes** (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes, portée et
  droits que 1083 ; écriture en `BROUILLON` seulement, sinon 409 `DOSSIER_FINANCEMENT_NON_MODIFIABLE`) :

  | Route | Droit | Effet |
  |---|---|---|
  | `GET /banques` | consulter | les banques, avec la relation suggérée et sa raison |
  | `PUT /banques` | préparer | remplace la liste (1 à 3) ; garde l'`id` des banques qui restent |
  | `GET /profil` | consulter | le profil, sa source, ses deux faits (date de création, exercices validés) |
  | `PUT /profil` | préparer | surcharge du profil |
  | `DELETE /profil/surcharge` | préparer | retour à la déduction |

  `POST /` (création, 1083) accepte `banques` ; `GET /{id}` rend `banques` et `profil`.
- **D-1105-5 — Refus** : 422 `BANQUES_TROP_NOMBREUSES` (plus de 3), 422 `AUCUNE_BANQUE` (liste vide, et au passage `PRET`),
  409 `BANQUE_EN_DOUBLE` (même `code` hors générique, ou même `libelle`), 404 `BANQUE_INTROUVABLE`, 409
  `BANQUE_DEJA_SUIVIE` (retirer une banque dont le suivi a commencé, STORY-1107), 422 `RELATION_INVALIDE`, 422
  `MOTIF_REQUIS` (surcharge du profil sans motif de 10 caractères au moins), 409 `CONFLIT_CONCURRENT`.
- **D-1105-6 — Migration et compatibilité** (la banque unique de 1083 disparaît).
  - Aucun dossier `REMIS`, `ACCORDE` ou `REFUSE` n'existe en production : ces états n'étaient pas atteignables par l'API
    (D-1083-9). Seuls des dossiers `BROUILLON`, `PRET` ou `ABANDONNE` portent l'ancien champ `banque`.
  - Migration idempotente au démarrage (script rejouable, écrit dans le dossier des migrations de bilan) : `banque` →
    `banques[0]` avec `relation = NOUVEAU_CLIENT`, `relationSource = PAR_DEFAUT`, `libelle` = le code, `versionReferentiel` =
    celle de l'ancienne banque ; les versions archivées sont traitées de la même façon.
  - Pendant **une version du contrat** : la lecture rend encore `banque` (= `banques[0]`, marquée dépréciée dans l'OpenAPI) ;
    l'écriture de `banque` est refusée 400 `CHAMP_REMPLACE` (`details.parBanques`). FE-140, pas encore codé, ne lit que
    `banques`.
  - L'ancienne banque générique par défaut (D-1083-12) devient la valeur de `UEMOA_GENERIQUE`.
- **D-1105-7 — Piste d'audit** : `FINANCEMENT_MODIFIE` avec `banque` (identifiant) et `geste` (`AJOUT`, `RETRAIT`, `RELATION`)
  ou `profil` et `geste` (`SURCHARGE`, `RETOUR_DEDUCTION`), comme D-1084-14. Effacement C13 : rien de neuf.
- **D-1105-8 — Les lectures sont hors jeton**, comme le reste du module (D-1083-3) ; le manifeste M49 passe en 0.3.0 avec
  les deux lectures neuves dans `routesLectureSeule`.

## Critères d'acceptation

- **AC-1** : trois banques acceptées, la quatrième refusée `BANQUES_TROP_NOMBREUSES` ; une banque sans code du référentiel
  prend `UEMOA_GENERIQUE` et garde son nom ; un doublon est refusé.
- **AC-2** : la relation d'Orabank Togo (compte depuis 2019, mouvements sur 12 mois) est déduite `CLIENT_MOUVEMENTE` ; celle
  d'un compte à 4 mois de mouvements ne l'est pas (`NOUVEAU_CLIENT`, `PAR_DEFAUT`) ; une relation saisie n'est jamais écrasée.
- **AC-3** : le profil d'Ets Kossi est `ETABLIE` ; celui d'une société créée il y a 10 mois est `JEUNE` ; la surcharge exige un
  motif ; le profil est figé à `PRET` (relire après un changement de balance rend la même valeur).
- **AC-4** : la migration convertit `banque` en `banques[0]` sans perte, deux exécutions de suite donnent le même résultat ;
  l'écriture de `banque` est refusée `CHAMP_REMPLACE`.
- **AC-5** : une banque dont le suivi a commencé ne se retire pas (`BANQUE_DEJA_SUIVIE`) ; la version référentielle d'une banque
  déjà ajoutée ne change pas quand le référentiel est republié ; mutation.
- **AC-6** : droits et portée comme 1083 ; contrat publié, typé dans l'OpenAPI, annoncé dans « ⚠ Contrats » avant le code.

## Mise à jour du 2026-12-01 (groupe C, lot 8) — ce que le code fait, décidé avant le code

Lu avant d'écrire : FE-152 (étape 2), la « → C (30/11, AP-50 → AP-53) » point 1 du journal de A (bilan ne lit encore aucune
exigence bancaire : la lecture du référentiel vient avec 1085), D-1104-18 (repère d'apport « en attendant le profil »), le
code de 1083, 1084 et 1104. **Constats** : bilan n'a ni le grand livre ni les lignes de la balance (read-model de la
balance « métadonnées seulement », voie A′) ; le read-model du dossier ne garde pas `dateCreation`, que `dossier-service`
publie pourtant depuis STORY-529 ; les exercices validés se lisent dans les jeux d'états de bilan (`VALIDE`, `DEPOSE`).

- **D-1105-9 — Le code d'une banque.** L'écran donne `code` (lu dans le référentiel quand AP-50 sera publié) et
  `versionReferentiel` (facultative, `null` sinon, D-1083-12) ; bilan ne lit pas encore `exigences-bancaires-uemoa`
  (1085). Une banque **sans `code`** prend `UEMOA_GENERIQUE` et garde son `libelle`. `id` : 24 hexadécimaux, posé par le
  service à l'ajout. Pour une banque qui reste (`id` envoyé), `code` et `versionReferentiel` **ne changent plus** (les valeurs
  envoyées sont ignorées : FR-17) ; `libelle`, `relation` et `note` se modifient.
- **D-1105-10 — `PUT /banques`** : `{ banques: [{ id?, code?, libelle, versionReferentiel?, relation?, note? }] }`. `id`
  absent ⇒ ajout ; `id` inconnu ⇒ `404 BANQUE_INTROUVABLE` ; une banque absente de la liste est retirée (`409
  BANQUE_DEJA_SUIVIE` si son suivi a commencé). `relation` présente ⇒ `SAISIE` ; **absente** ⇒ une relation `SAISIE` est
  gardée, sinon la relation est déduite ; **`null`** ⇒ retour à la déduction. Une valeur hors des deux ⇒ `422
  RELATION_INVALIDE`. Liste vide ⇒ `422 AUCUNE_BANQUE` ; plus de 3 ⇒ `422 BANQUES_TROP_NOMBREUSES` (aussi au `POST` du
  dossier) ; doublon (même `code` hors générique, ou même `libelle` sans casse ni accents) ⇒ `409 BANQUE_EN_DOUBLE`
  (`details.libelle`). Réponse : la liste, comme `GET /banques`.
- **D-1105-11 — La déduction de la relation passe par un port, `MouvementsBancairesDuDossier`** : « les mois mouvementés
  de chaque compte de classe 52 du dossier client », ou `null` quand la source ne répond pas. La règle de D-1105-2 est codée
  et prouvée : le libellé du compte **nomme la banque** quand tous les mots distinctifs du `libelle` de la banque (en
  majuscules, sans accents, hors mots génériques : BANQUE, BANK, TOGO, SA, DE, DU, DES, LA, LE, ET…) y figurent ; au moins
  **6 des 12 mois** civils qui finissent au mois du jour ⇒ `CLIENT_MOUVEMENTE`, `DEDUITE` ; sinon `NOUVEAU_CLIENT`,
  `PAR_DEFAUT`. **Adaptateur livré : `AucunReleveDesMouvements`** (rend `null` : tout tombe en `NOUVEAU_CLIENT`,
  `PAR_DEFAUT`, la valeur la plus exigeante) — bilan n'a pas les mouvements, qui sont chez `prospera-comptabilite-service`
  (à B). **→ B** : une lecture des mois mouvementés des comptes 52 d'un dossier (comptabilité, grand livre), ouverte ;
  l'adaptateur HTTP remplacera celui-ci sans toucher au contrat. AC-2 est prouvé par la règle et par l'e2e avec un
  adaptateur de test ; « déduit sur la vraie comptabilité » reste ouvert sur cette demande.
- **D-1105-12 — `GET /banques`** rend, pour chaque banque, sa `suggestion` : `{ relation, source (DEDUITE | PAR_DEFAUT),
  raison (COMPTE_MOUVEMENTE | MOUVEMENTS_INSUFFISANTS | AUCUN_COMPTE_DE_LA_BANQUE | MOUVEMENTS_INDISPONIBLES), compte,
  moisMouvementes }`, calculée à la lecture dans un brouillon, `null` ailleurs ; plus `max: 3`.
- **D-1105-13 — Les faits du profil.** `dateCreation` : celle que publie `dossier-service` (`dossier.created` /
  `dossier.updated`, STORY-529), désormais **projetée dans le read-model du dossier** de bilan (`dateCreationSource:
  RCCM`) ; absente : la date où bilan a connu le dossier (`OUVERTURE_DOSSIER`, `createdAt` du read-model). `exercicesValides`
  : le nombre d'exercices distincts du dossier client qui ont un jeu d'états `VALIDE` ou `DEPOSE`. Date de référence : la
  création du dossier de financement. `ageMois` : mois révolus. `JEUNE` si `ageMois < 24` ou `exercicesValides < 2`.
- **D-1105-14 — Le profil rendu** : `{ valeur, source (DEDUIT | SURCHARGE), valeurDeduite, dateCreation,
  dateCreationSource, ageMois, exercicesValides, motif, fige, figeLe }`. La surcharge (`PUT /profil`, `valeur` ∈ `ETABLIE`,
  `JEUNE`, `motif` 10 à 300 caractères, sinon `422 MOTIF_REQUIS`) est gardée sur le dossier ; `DELETE /profil/surcharge`
  l'efface (sans surcharge : rend le profil quand même, idempotent). **Figé au passage `BROUILLON → PRET`** (`profil.fige`,
  dans le contenu de la version, archivé avec elle) ; tout retour en `BROUILLON` (`PRET → BROUILLON`, version n+1) le
  défige. Le passage `PRET` exige aussi au moins une banque (`422 AUCUNE_BANQUE`).
- **D-1105-15 — Le repère d'apport suit le profil** (D-1104-4, D-1104-18) : `APPORT_SOUS_REPERE` sous **20 %** pour une
  société établie, sous **30 %** pour une jeune société, dans `GET /projet` et sur le dossier. Avertissement seul.
- **D-1105-16 — La concurrence** : `PUT /banques` est conditionnel sur `revisionBanques`, `PUT` et `DELETE /profil` sur
  `revisionProfil` (compteurs du dossier, hors version), en plus de l'état et de la version : deux saisies en même temps, la
  seconde est refusée `409 CONFLIT_CONCURRENT`.
- **D-1105-17 — La migration** (D-1105-6) : un service du module, `MigrationBanquesMultiples`, lancé au démarrage
  (`OnApplicationBootstrap`), écrit en une passe par collection (`updateMany` en pipeline) `banques` depuis `banque` sur
  les dossiers et sur `contenu` des versions archivées qui ne l'ont pas encore ; `id` = l'identifiant du dossier de
  financement (stable : deux passes donnent le même résultat), `libelle` = le code, `relation: NOUVEAU_CLIENT`,
  `relationSource: PAR_DEFAUT`, `note: null` ; le code `BANQUE-GENERIQUE-UEMOA` (le seul générique écrit sous 1083) devient
  `UEMOA_GENERIQUE`. L'ancien champ `banque` est **laissé** sur les documents (retour arrière possible) et n'est plus lu ;
  un document que la migration n'a pas encore vu se lit pareil (conversion à la lecture).
- **D-1105-18 — La compatibilité** : la lecture rend encore `banque` (`{ code, versionReferentiel }` de `banques[0]`,
  `deprecated` dans l'OpenAPI) pendant le contrat 0.4.0 ; un `banque` envoyé au `POST`, au `PATCH` ou à la correction
  (`POST …/versions`) ⇒ `400 CHAMP_REMPLACE` (`details.parBanques`). `POST /` exige `banques` (1 à 3). `PATCH` ne touche pas
  aux banques (`PUT /banques`).
- **D-1105-19 — Le suivi passe par un port**, `SuiviDesBanques` (« le suivi de cette banque a-t-il commencé ? ») ; adaptateur
  livré : `AucunSuiviDeBanque` (STORY-1107 le remplace). `BANQUE_DEJA_SUIVIE` est prouvé avec un adaptateur de test.
- **D-1105-20 — Le manifeste M49 passe en 0.4.0** (0.3.0 est pris par 1104 et recopié au catalogue par B, #99) : deux
  lectures de plus dans `routesLectureSeule` (`GET …/banques`, `GET …/profil`) ; aucun droit, aucun fait. Piste d'audit :
  `FINANCEMENT_MODIFIE` avec `banque` et `geste` (`AJOUT`, `RETRAIT`, `RELATION`), ou `profil` et `geste` (`SURCHARGE`,
  `RETOUR_DEDUCTION`), une entrée par geste.

Fichiers communs (D-L8-1) touchés : le read-model du dossier (`read-models/schemas/dossier-dossier.schema.ts`,
`dossier-payload.util.ts`, `kafka/events/dossier-events.ts` : `dateCreation`, ajout seul), la copie à l'octet du manifeste
0.4.0 et son `ORIGINE.json`, les gardes de compte des contrôleurs nichés (un contrôleur de plus), et **une migration de
données** (dans le dossier de C, lancée au démarrage). Aucune dépendance, aucun droit, aucun fait.

## Livraison (2026-12-01) — groupe C, lot 8, n° 6

- **Code** : `prospera-bilan-service` **#199** (`dev` **5969124**, départ `7835d04`), dossier de C `src/modules/financement`
  plus les communs annoncés (« ⚠ Communs ») : `read-models/` (`dateCreation` projetée : schéma, `dossier-payload.util.ts`, leurs
  specs), `kafka/events/dossier-events.ts`, la copie à l'octet du manifeste 0.4.0 (`9a7a9519…`) et son `ORIGINE.json`, les deux
  gardes de compte des contrôleurs nichés (33 contrôleurs, 28 nichés ; e2e de portée 28, hors consolidation 16), la migration
  `MigrationBanquesMultiples`. Annonce avant le code : `prospera-stories` #1141 (`main` `d5c2caa`).
- **Ce qui est livré** : `GET`/`PUT …/banques` (1 à 3, identifiants stables, générique `UEMOA_GENERIQUE`, doublons, suggestion de la
  comptabilité et sa raison), `GET`/`PUT …/profil`, `DELETE …/profil/surcharge` ; `banques` et `profil` sur le dossier et dans le
  contenu de chaque version ; profil figé au passage `PRET` (qui exige une banque), défigé au retour en brouillon ; repère
  d'apport 20 % / 30 % selon le profil ; `banque` lu (déprécié), refusé à l'écriture (`400 CHAMP_REMPLACE`) ; migration au
  démarrage. Ports : `MouvementsBancairesDuDossier` (aucune source : STORY-1144 de B), `SuiviDesBanques` (1107),
  `SourceDesFaitsDuProfil` (read-model du dossier, jeux d'états de bilan).
- **Preuves** :
  - unitaires (Node 25, par chemin) : `banques.spec.ts` (AC-1, AC-2 dont le seuil 6/5 et la fenêtre de 12 mois, AC-5, conversion
    d'un dossier de 1083), `profil.spec.ts` (AC-3, seuils 24 mois et 2 exercices, figement), `banques-financement.service.spec.ts`
    (écritures conditionnelles sur les compteurs, `BANQUE_DEJA_SUIVIE`, `MOTIF_REQUIS`, piste d'audit), `ports.spec.ts` (faits du
    profil, condition du compteur, migration), `financement.service.spec.ts` (création, `CHAMP_REMPLACE`, figement à `PRET`,
    `AUCUNE_BANQUE`, correction), `dossier-payload.util.spec.ts` (`dateCreation`) ;
  - e2e `test/financement-banques.e2e-spec.ts` **22/22** (vraies gardes, vrais services ; AC-1 → AC-6, dont le dossier écrit
    sous 1083 lu par `banques[0]`, le repère d'apport à 30 %, le profil figé relu après un changement des faits) ; les trois e2e du
    financement mis à jour (141/141) ;
  - Node 24 (image `verification` depuis l'archive LF de HEAD) : unitaires 383 suites (13 101 réussis, 9 sautés), e2e 47 suites (3 726), sur l'archive LF de `6c798cf` (le second commit n'ajoute qu'un cas de test) ;
  - mutations : 29/29 tuées (une survivante, `every` → `some` du nom de la banque, tuée par un cas ajouté) ;
  - `docker compose -p grp-c up` de bilan depuis l'image de HEAD (§1.5 : le module Nest change), sur un Mongo semé de deux
    dossiers et d'une version écrits sous 1083 : sain (healthy, /health mongodb et kafka up) ; migration écrite au premier démarrage (« 2 dossier(s) de financement, 1 version(s) archivée(s) », `id` = l'identifiant du dossier, `BANQUE-GENERIQUE-UEMOA` → `UEMOA_GENERIQUE`, l'ancien `banque` laissé), second démarrage : documents identiques à l'octet ; `…/banques` et `…/profil` 401 sans jeton, publiées dans l'OpenAPI ;
  - lint des fichiers touchés, `tsc` vert.
- **Ouvert** : « déduit sur la vraie comptabilité » (AC-2) attend la lecture des mois mouvementés des comptes 52 → **B**,
  **placée en STORY-1144 de B** (juste après sa 1143, non bloquante) ; recopie de `financement` 0.4.0 au catalogue → **B** (à
  l'annonce de la fusion, depuis 0.3.0 : #99, `16c9995`) ; le retrait d'une banque suivie se branchera sur STORY-1107.

## Correctif du 2026-12-23 (trouvé en codant FE-152) — les banques connues, la création sans banque, le conflit

Codé dans `prospera-bilan-service`, branche `c-financement-fe152` (contrat annoncé dans « ⚠ Contrats » du journal de C).

- **D-1105-21 — Le cabinet lit les banques connues** : `GET …/{financementId}/banques/connues` (droit `consulter`) rend
  `{ version, banques: [{ code, nom, pays }] }`, la version des exigences en vigueur ce jour, **sans** la banque générique.
  Avant, seule la console lisait ces codes : toute banque saisie à l'écran était lue comme générique. Une banque saisie à la main
  (sans `code`) reste possible. Le chemin suit `…/garanties/types` ; sous `/financements/banques-connues`, il serait pris
  pour un identifiant de dossier.
- **D-1105-22 — `banques` est facultatif au `POST`** (amende D-1105-18) : absent ⇒ liste vide, la banque se choisit à
  l'étape 2. Une liste vide envoyée reste refusée `422 AUCUNE_BANQUE`, comme au `PUT` (1 à 3) ; `BROUILLON → PRET` exige toujours une
  banque. Sans banque, `GET …/exigences` rend `complet: false` (rendait `true`).
- **D-1105-23 — La reprise des fausses banques** : au démarrage, après la migration de D-1105-17. L'écran de FE-140 écrivait
  « Banque à choisir » (générique) ou `A-DEFINIR` faute de choix, et cette ligne passait la garde `AUCUNE_BANQUE`. Elle est
  retirée si elle est telle que l'écran l'a écrite : libellé et code d'origine, relation non saisie, sans note. Tout autre
  libellé, code, relation saisie ou note la garde. **Brouillons seulement**, et jamais une banque suivie ou dont un dossier a été
  figé ; versions archivées intactes. Écriture conditionnelle (état, version, `revisionBanques`), rejouable, journal : dossiers
  changés, dossiers laissés.
- **D-1105-24 — `PUT …/banques` exige la `revision` lue** (amende D-1105-16) : `GET` et `PUT …/banques` rendent `revision` ; une autre
  valeur ⇒ `409 CONFLIT_CONCURRENT`, rien n'est écrit, jugé avant les refus de la liste ; absente ⇒ 400. Même modèle que le brouillon
  des exigences de la console (STORY-1265). Avant, la liste d'un collègue était écrasée sans avertissement.
- **D-1105-25 — Le manifeste M49 passe en 0.13.0** : une lecture de plus (`GET …/banques/connues`) ; aucun droit, aucun fait.
- **AC-7** : trois banques connues en 1.0, jamais la générique ; un dossier créé sans banque ne passe pas `PRET`.
- **AC-8** : la reprise ne retire qu'une fausse banque non retouchée d'un brouillon ; la seconde passe ne change rien.
- **AC-9** : deux lectures, deux écritures : la seconde est refusée `409`, la liste de la première reste.

## Correctif du 2026-12-23 (trouvé en codant FE-155) — l'état de chaque banque avec la demande

Codé dans `prospera-bilan-service`, branche `c-financement-fe155` (contrat annoncé dans « ⚠ Contrats » du journal de C).

- **D-1105-26** — `banques[].etatSuivi` sur la demande (liste, lecture, toute réponse `DossierFinancementDto`) : l'état du suivi de 1107,
  `A_REMETTRE` tant que rien n'est remis. Les versions ne le portent pas.

## Correctif du 2026-12-24 (trouvé en codant FE-142) — l'état du dossier de chaque banque avec la demande

Codé dans `prospera-bilan-service`, branche `c-financement-fe142` (contrat annoncé dans « ⚠ Contrats » du journal de C).

- **D-1105-27** — `banques[].etatDossier` (`A_GENERER`, `GENERE`, `FIGE`) et `banques[].versionFigee` (la dernière, ou `null`) sur la demande,
  lus en base sans calcul : la péremption reste dite par la route du dossier de la banque. Les versions ne les portent pas.

## Hors périmètre

- Les exigences de chaque banque et leur calcul (STORY-1085, AP-50).
- Le suivi de chaque banque (STORY-1107).
- Ajouter une banque à un dossier déjà `REMIS` (passe par une nouvelle version, STORY-1083).
- Le consentement du client à la consultation de son historique de crédit (BIC) : **écarté par l'utilisateur** (20/11).
