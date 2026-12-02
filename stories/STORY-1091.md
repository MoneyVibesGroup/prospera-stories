# STORY-1091 : Le service de paie et les salariés

Status: done (2026-12-02, groupe C, lot 8, n° 17 du plan ; prospera-paie-service #1, `dev` `c3d1f3a`) — fiche écrite juste avant le code, d'après l'épic
(`epics-services-cabinet-2026-11-18.md`, EPIC-269, lot P1), le PRD (FR-20 → FR-22, §2.3, §5), le plan du lot 8 (D-L8-4)
et les demandes de A lues avant d'écrire : « → C (29/11, FE-145) » (cinq points), « → console (29/11, FE-145, AP-53) » et
« → C (30/11, AP-50 → AP-53) » point 3 (journal du groupe A) ; FE-145 (maquette validée le 29/11).

**Service :** `prospera-paie-service` (**neuf** : cette story en pose le socle et le premier commit), module `paie` (M41)
· **Points :** 8 · **Epic :** EPIC-269
**Dépend de :** le dépôt créé vide par l'utilisateur (fait) ; STORY-1089 (le socle de `prospera-cabinet-service`, repris).
**Débloque :** STORY-1092 (le bulletin du mois, dans ce dépôt), STORY-1170 (ordres de virement) ; FE-145 (écran).

---

## Pourquoi

« Je tiens les salariés d'un client et je saisis les éléments du mois. » Le collaborateur entre les salariés d'un dossier
client employeur (fiche protégée), ouvre le mois (les salariés, leur salaire et les éléments « chaque mois » sont repris
du mois précédent), saisit ou importe ce qui change ; l'associé clôture ; un mois clôturé ne se modifie plus et se corrige
par un rappel sur le mois suivant. Le calcul des bulletins vient avec STORY-1092.

## Ce qui est attendu (épic, AC-1 → AC-5)

| AC | Critère |
|---|---|
| AC-1 | Socle au patron des services récents ; garde `PAIE_NOT_ENTITLED` ; droits `paie:salarie:gerer`, `paie:periode:preparer`, `paie:periode:cloturer`, `paie:consulter`, attribués selon la matrice §2.3 du PRD (clôture : associé seul). |
| AC-2 | Fiche salarié (identité, n° CNSS, entrée, contrat, catégorie, salaire de base, situation pour l'impôt, mode de paiement) ; champs personnels **chiffrés au repos** ; lecture par le portefeuille du dossier seulement. |
| AC-3 | Période `AAAA-MM` : éléments variables (heures supplémentaires, absences, primes, avantages, avances, retenues), saisie et import d'un gabarit fourni (erreurs ligne par ligne). |
| AC-4 | Période `CLOTUREE` immuable ; une correction passe par un rappel sur la période suivante. |
| AC-5 | Aucune donnée personnelle dans les logs, les faits Kafka ni les erreurs. |

## Décisions du groupe C avant le code (2026-12-02) — D-1091-1 → 20

- **D-1091-1 — Le premier commit** (modèle D-1089-18) : le dépôt était vide et sans branche par défaut. Commit initial
  minimal `d2ff8ba` (README, `.gitignore`, `.gitattributes`) poussé sur `main`, `dev` tiré de `main` au même commit, puis
  le socle et la story par PR vers `dev`, fusionnée en rebase. **Aucun réglage GitHub touché** (GitHub a posé `main`
  comme branche par défaut au premier push ; « Rebase and merge » seul est déjà le réglage du dépôt).
- **D-1091-2 — Le socle** est celui de `prospera-cabinet-service` (`dev` `3730fcd`, D-1089-1 → 4), repris fichier par
  fichier et renommé : NestJS 11, MongoDB en jeu de répliques, Kafka par `@confluentinc/kafka-javascript`, santé Kafka
  bornée à 5 s, consommateurs supervisés, état publié (garde partagée `garde-etat-publie-v1`, copie épinglée), droits hors
  du jeton par `GET /moi/droits` (fermé : 503 `DROITS_INDISPONIBLES`), portée du dossier projetée de `dossier.created` et
  `dossier.updated` (404 `DOSSIER_INTROUVABLE`, 409 `DOSSIER_ARCHIVE`, « Mon cabinet » exclu), outbox transactionnelle
  et relais à bail (aucun fait en 1091 : la clôture de 1092 en publiera), OpenAPI `/api/docs`, Dockerfile Node 24
  (`verification`, `runtime`, sonde de santé). **Port 3422** (libre : 3421 est le cabinet, 3420 la comptabilité ; 3417
  et 3418 réservés par les spines de l'IA). Base `paie_service`, groupes Kafka `paie-service.*`, audience `paie-service`.
  Dépendances identiques à celles du cabinet (le rendu PDF servira à 1092).
- **D-1091-3 — Le module hébergé** : `paie` seul (`src/modules/paie/`) ; garde `@ExigeModule('paie')` : e-mail vérifié,
  état publié (inconnu ou fermé : 403 `PAIE_NOT_ENTITLED` ; lecture seule : 403 `ABONNEMENT_EXPIRE` sur une écriture),
  droit de la route (403 `DROIT_INSUFFISANT`). Pas de KYC (D-980-3, D-1089-3).
- **D-1091-4 — Les droits** (C7, format `<module>:<objet>:<action>`) : `paie:salarie:gerer`, `paie:periode:preparer`,
  `paie:periode:cloturer` et **`paie:dossier:consulter`** — le `paie:consulter` de l'épic n'a que deux segments et
  le format d'auth en exige trois (même correction que `missions:mission:consulter`, D-1089-5). `CAB_ASSOCIE` et
  `TENANT_ADMIN` : les quatre ; `CAB_COLLABORATEUR` et `TENANT_USER` : tous sauf `paie:periode:cloturer` (PRD §2.3 ;
  FE-145 question 1) ; aucun au client. **→ D** (auth) : créer les codes et les attribuer.
- **D-1091-5 — Les routes** sous `/api/v1/paie` (la base supposée par FE-145) ; celles d'un salarié ou d'une période
  **sous le dossier** (`/paie/dossiers/{dossierId}/…`, la portée se lit au chemin, comme D-1089-6) ; une période se
  désigne par son code `AAAA-MM`. Table ci-dessous.
- **D-1091-6 — La fiche salarié** (FR-21) : `matricule` (1 → 20, `[A-Za-z0-9-]`, unique dans le dossier ; absent :
  `S0001`, `S0002`… ; 409 `MATRICULE_DEJA_PRIS`), `nom`, `prenoms`, `dateNaissance?`, `numeroCnss?` (chiffres, 6 → 15),
  `telephone?`, `poste?`, `categorie` (texte de la convention, 1 → 60), `contrat` { `type` `CDI` | `CDD` | `STAGE` |
  `APPRENTISSAGE` | `AUTRE`, `finLe?` (CDD) }, `dateEntree`, `salaireDeBase` (FCFA par mois, entier, 1 → 1 000 000 000),
  **situation pour l'impôt = `personnesACharge`** (entier 0 → 20 : la seule donnée que lit l'impôt, CGI Art. 72 et 73 ;
  aucune situation matrimoniale gardée, par minimisation), `paiement` { `mode` `VIREMENT` | `MOBILE_MONEY` | `ESPECES` |
  `CHEQUE`, `banque?`, `compte?` (virement), `numero?` (mobile money) }. La sortie est un geste à part
  (`POST …/sortie` { `date` ≥ entrée, `motif` `DEMISSION` | `LICENCIEMENT` | `FIN_DE_CONTRAT` | `RETRAITE` | `DECES` |
  `AUTRE` }) ; aucun salarié ne s'efface. Chaque fiche garde `historique[]` (`le`, `par`, `geste`), jamais de valeur.
- **D-1091-7 — Le chiffrement au repos** : la bibliothèque partagée `champs-sensibles-v1` (prospera-plateforme `16cc114`,
  copie épinglée de sinistres, sha256 `a3888df4…`, `ORIGINE.json` et ses vecteurs rejoués) : AES-256-GCM, enveloppe liée
  à l'organisation et au champ (`paie.salaries.personnel`). Sont chiffrés **ensemble, dans une enveloppe** : nom,
  prénoms, date de naissance, numéro CNSS, téléphone, banque, compte, numéro mobile money. En clair (ce que la paie trie,
  filtre et calcule) : matricule, poste, catégorie, contrat, dates, salaire, personnes à charge, mode de paiement. Le
  trousseau `PAIE_TROUSSEAU` (JSON, clés de chiffrement et d'index distinctes) est **obligatoire** : sans lui le service
  ne démarre pas (aucune donnée personnelle n'est jamais écrite en clair). Rotation : une clé active, toutes déchiffrent.
- **D-1091-8 — Le masquage** (FE-145) : les lectures rendent `numeroCnssMasque` et `telephoneMasque` (`•••• 1234`, les
  quatre derniers chiffres), jamais la valeur. `GET …/salaries/{s}/numero-cnss` (droit `paie:salarie:gerer`) rend le
  numéro et **trace le geste** dans `paie_traces` (`le`, `par`, `geste: AFFICHAGE_NUMERO_CNSS`, dossier, salarié ; aucune
  valeur). Le journal du dossier (dossier-service) n'est pas touché ici : FE-145 écart 7, avec D, plus tard.
- **D-1091-9 — La période** (FR-22) : `AAAA-MM` (2000-01 → le mois suivant le mois courant) ; états `OUVERTE` →
  `CLOTUREE` ; **une seule période ouverte par dossier** (index unique partiel ; 409 `PERIODE_OUVERTE_EXISTANTE`) ; la
  première est libre, les suivantes se suivent (409 `PERIODE_NON_CONSECUTIVE`) ; 409 `PERIODE_EXISTANTE`. Ouvrir le mois
  **reprend la précédente** : les éléments marqués « chaque mois » (`recurrent` : prime, avantage, retenue) des salariés
  encore présents, origine `REPRISE`.
- **D-1091-10 — Les lignes du mois** se calculent à la lecture tant que la période est ouverte (une fiche corrigée se
  voit aussitôt) : chaque salarié **présent** dans le mois (entré au plus tard le dernier jour, sorti au plus tôt le
  premier), ses jours présents, son **salaire proposé** et son **salaire du mois** (`PUT …/periodes/{p}/salaires/{s}`
  { `montant` | `null` } : « Salaire du mois différent », `null` revient à la proposition). Un salarié qui n'est pas
  présent mais porte un rappel a sa ligne, à salaire nul. La clôture **fige** les lignes dans la période.
- **D-1091-11 — Le prorata** (FE-145 point 3, question 3) : salaire proposé = salaire de base × jours présents ÷ jours
  calendaires du mois, **arrondi au franc le plus proche, demi supérieur**, en entiers ; modifiable. Le plancher du SMIG
  sur l'assiette d'un mois partiel est une règle du calcul (1092), « à confirmer » (FE-145 point 3).
- **D-1091-12 — Les éléments du mois** (AC-3) : `HEURES_SUPPLEMENTAIRES` { `heures` (0 → 300, deux décimales au plus),
  `nature` `JOUR` | `NUIT` | `DIMANCHE_OU_FERIE` } ; `ABSENCE` { `jours` (0,5 → 31, par demi-journée), `montant?` } ;
  `PRIME`, `AVANTAGE` { `montant`, `libelle`, `recurrent?` } ; `AVANCE` { `montant` } ; `RETENUE` { `montant`, `libelle`,
  `recurrent?` } ; `RAPPEL` (seulement par la route des rappels). Montants entiers en FCFA, 1 → 1 000 000 000 ; libellé
  1 → 80. Un élément pour un salarié absent du mois : 422 `SALARIE_ABSENT_DE_LA_PERIODE`. Les heures se majorent et les
  absences sans montant se chiffrent au calcul (1092), selon le référentiel, jamais ici.
- **D-1091-13 — L'import** (AC-3) : gabarit CSV (`GET /paie/gabarit-elements`, `text/csv`, UTF-8 avec BOM, séparateur
  `;`) : `matricule;type;montant;heures;jours;nature;libelle;chaque_mois`. `POST …/periodes/{p}/import` { `contenu`,
  `confirmer` } : 1 Mo, 2 000 lignes au plus (413 `IMPORT_TROP_VOLUMINEUX`) ; rend `{ prets[], erreurs[{ ligne,
  colonne?, code }], ecrits }`. **Rien n'est écrit sans `confirmer: true`** ; confirmé, seules les lignes prêtes
  s'écrivent (origine `IMPORT`), les erreurs restent à corriger. Une erreur nomme la ligne, la colonne et un code
  (`MATRICULE_INCONNU`, `TYPE_INCONNU`, `MONTANT_INVALIDE`, `HEURES_INVALIDES`, `JOURS_INVALIDES`, `NATURE_INCONNUE`,
  `LIBELLE_INVALIDE`, `SALARIE_ABSENT_DE_LA_PERIODE`, `COLONNES_INVALIDES`…), **jamais la valeur lue**.
- **D-1091-14 — La clôture** (AC-4, `paie:periode:cloturer`) : `OUVERTE` → `CLOTUREE`, lignes et éléments figés,
  `clotureeLe`, `clotureePar` ; toute écriture ensuite : 409 `PERIODE_CLOTUREE` (la condition `etat: OUVERTE` est dans
  chaque mise à jour : aucune course). STORY-1092 ajoutera ses conditions (bulletins calculés, référentiel complet,
  numéros, envoi à la fiscalité).
- **D-1091-15 — Le rappel** (AC-4, `paie:periode:preparer`) : `POST …/periodes/{p}/rappels` { `salarieId`, `montant`
  (entier non nul), `motif` } sur une période **clôturée** (409 `PERIODE_NON_CLOTUREE`) écrit, sur **la période ouverte
  suivante** (409 `AUCUNE_PERIODE_OUVERTE`), un `RAPPEL` (montant positif : rappel brut) ou une `RETENUE` (négatif : un
  trop-perçu), avec `rappelDe: p`. La période clôturée ne bouge pas.
- **D-1091-16 — Le référentiel social** (FR-20, D-L8-4 ; A 30/11 point 3) : copie **à l'octet** de l'artefact du paquet
  fiscal du Togo 2026 (balance-service `1bc539d`, `src/modules/referentiel/assets/paquet-fiscal-togo-2026.json`, sha256
  `8da471cc68cc5eff10175c80060ef275423b48b5eab8ac7316f1bcc7eba95970`, la même que fiscal et dossier), `ORIGINE.json`,
  empreinte vérifiée au chargement (sinon rien n'est servi). La paie ne lit que `_meta` (identité) et le bloc **`cnss`**.
  Éléments servis en 1091 (les cinq de la retenue d'impôt viennent avec 1092) : `CNSS_PRESTATIONS_FAMILIALES`,
  `CNSS_RISQUES_PROFESSIONNELS`, `CNSS_PENSIONS`, `CNSS_PLAFOND`, `AMU`, `SMIG`, `DATE_DE_VERSEMENT`,
  `MAJORATIONS_HEURES_SUPPLEMENTAIRES`, `DUREE_LEGALE_DU_TRAVAIL` ; chacun avec sa valeur, sa source, son entrée en
  vigueur et son statut `PUBLIE` | `A_CONFIRMER` (avec ce qui reste à vérifier : les trois branches, le plafond, la date
  de versement, comme AP-53) | `A_COMPLETER` (valeur ou source absente, ou pas encore en vigueur à la période). Les
  majorations et la durée légale **ne sont pas au paquet** : `A_COMPLETER`, nommées, rien d'inventé. Le port
  `ReferentielSocial.exiger(periode, code)` lève **422 `REFERENTIEL_SOCIAL_INCOMPLET`** `{ element }` ; une année sans
  paquet : 422, élément `REFERENTIEL_DE_L_ANNEE`. Route : `GET /paie/referentiel-social?periode=AAAA-MM` (« Les taux
  utilisés », avec le nom et l'empreinte du paquet). `_meta.consommateurs` du paquet ne nomme pas encore `paie-service` :
  la paie ne l'exige pas (elle tient sa copie comme dossier-service) ; à ajouter à la prochaine révision du paquet (C,
  avec l'accord de B). `social-tg` (AP-53) remplacera la source derrière le même port.
- **D-1091-17 — Aucune donnée personnelle hors de l'enveloppe** (AC-5) : les journaux ne portent que méthode, chemin
  (des identifiants) et statut ; un refus de validation nomme le champ, jamais la valeur ; aucun fait Kafka en 1091 ;
  l'historique et les traces ne gardent aucune valeur. Preuves : e2e qui relit le document MongoDB brut (ni nom, ni numéro
  CNSS, ni téléphone en clair) et les corps de refus (aucune valeur soumise).
- **D-1091-18 — Le manifeste** `paie` **0.1.0** (`manifestes/paie.manifest.ts`), copié à l'octet dans
  `src/vendor/manifestes/paie.manifest.ts` avec `ORIGINE.json` (empreinte sur les octets LF) et le test qui les compare.
  **→ B** : le recopier au catalogue.
- **D-1091-19 — Réponse aux cinq points de A** (« → C (29/11, FE-145) ») : (1) barème `a-valider-par-expert` et méthode
  D-348-7 : servis avec la retenue d'impôt en 1092, statut « à confirmer » porté ; (2) un seul calcul : 1092 (la paie
  reprendra `calcul-social.ts` en copie épinglée plutôt qu'une seconde formule — à trancher dans sa fiche) ; (3) mois
  partiel : prorata des jours calendaires, modifiable (D-1091-11), plancher SMIG avec 1092 ; (4) `personnesACharge` :
  gardé en nombre seul (D-1091-6) ; ce que reçoit la fiscalité se tranche en 1092 (recommandation : le nombre seul, ni
  nom ni numéro) ; (5) numéro, PDF et livre : 1092. Et « → console (FE-145, AP-53) » : majorations et durée légale
  restent `A_COMPLETER`, nommées (D-1091-16).
- **D-1091-20 — Les preuves** : unitaires (domaine pur : période, prorata, éléments, import, référentiel, masque,
  chiffrement) ; e2e sur vrai MongoDB en jeu de répliques (garde, portée, droits, salariés, périodes, import, clôture,
  rappel, référentiel, document brut sans donnée personnelle) sous Node 24 ; `compose up` sain ; scénario de bout en bout
  `grp-c` (vrai Kafka : état publié et dossiers projetés ; JWKS et auth simulés par le banc) ; mutations sur la logique
  neuve.

## Routes (sous `/api/v1/paie`)

| Route | Droit |
|---|---|
| `GET /referentiel-social?periode=AAAA-MM` · `GET /gabarit-elements` | `paie:dossier:consulter` |
| `GET /dossiers/{d}/salaries` · `GET /dossiers/{d}/salaries/{s}` | `paie:dossier:consulter` |
| `POST /dossiers/{d}/salaries` · `PUT /dossiers/{d}/salaries/{s}` · `POST …/{s}/sortie` · `GET …/{s}/numero-cnss` (tracé) | `paie:salarie:gerer` |
| `GET /dossiers/{d}/periodes` · `GET /dossiers/{d}/periodes/{p}` | `paie:dossier:consulter` |
| `POST /dossiers/{d}/periodes` · `POST …/{p}/elements` · `DELETE …/{p}/elements/{e}` · `PUT …/{p}/salaires/{s}` · `POST …/{p}/import` · `POST …/{p}/rappels` | `paie:periode:preparer` |
| `POST /dossiers/{d}/periodes/{p}/cloture` | `paie:periode:cloturer` |

Refus nommés (dans les notes de l'écran seulement, FE-145) : `PAIE_NOT_ENTITLED`, `ABONNEMENT_EXPIRE`,
`DROIT_INSUFFISANT`, `DROITS_INDISPONIBLES`, `DOSSIER_INTROUVABLE`, `DOSSIER_ARCHIVE`, `SALARIE_INTROUVABLE`,
`MATRICULE_DEJA_PRIS`, `SALARIE_DEJA_SORTI`, `DATE_DE_SORTIE_INVALIDE`, `PERIODE_INVALIDE`, `PERIODE_EXISTANTE`,
`PERIODE_OUVERTE_EXISTANTE`, `PERIODE_NON_CONSECUTIVE`, `PERIODE_INTROUVABLE`, `PERIODE_CLOTUREE`,
`PERIODE_NON_CLOTUREE`, `AUCUNE_PERIODE_OUVERTE`, `ELEMENT_INTROUVABLE`, `SALARIE_ABSENT_DE_LA_PERIODE`,
`IMPORT_TROP_VOLUMINEUX`, `REFERENTIEL_SOCIAL_INCOMPLET`.

## Livraison (2026-12-02) — groupe C, lot 8, n° 17 du plan

**Code :** `prospera-paie-service` **#1** (`dev` `c3d1f3a` ; deux commits `b92e14d` et `c3d1f3a` : leur réunion avant la fusion, par un push forcé, a été refusée par le classifieur ; arbre identique à la branche vérifiée). Premier commit du dépôt : `d2ff8ba` (README, `.gitignore`,
`.gitattributes`) poussé sur `main`, `dev` tiré de `main` au même commit (D-1091-1), puis le socle et la story par PR vers
`dev`, fusionnée en rebase. Annonce « ⚠ Contrats » avant le code : docs #1255 (`main` `566a792`).

**Ce qui est livré** (conforme à l'annonce ; manifeste `paie` 0.1.0 inchangé, sha256 LF
`e60d5505ff924e71ccdf3efa74c606d55e642a1b5e51b374503e1e9e850bc948`) : le socle (D-1091-2, 3), les quatre droits
(D-1091-4), les salariés chiffrés au repos et masqués (D-1091-6 → 8), les périodes, le prorata, les éléments, l'import, la
clôture et le rappel (D-1091-9 → 15), le référentiel social lu au paquet fiscal (D-1091-16), aucune donnée personnelle
hors de l'enveloppe (D-1091-17), le manifeste copié à l'octet (D-1091-18) ; `README.md` (mode d'emploi du dépôt).

**Décisions prises au code (D-1091-21 → 26)** :
- **D-1091-21** — Aucun fait publié : `TopicPublie = never` et une liste vide (`topics.ts`) ; l'invariant « fait ⇔
  manifeste ⇔ schéma » reste en place pour 1092.
- **D-1091-22** — Le corps JSON est borné à 3 Mo (`LIMITE_CORPS_JSON`) : l'import (1 Mo de CSV au plus) y tient avec ses
  échappements ; le refus nommé (413 `IMPORT_TROP_VOLUMINEUX`) vient du service. Pas d'analyseur d'octets (aucun fichier
  binaire en 1091).
- **D-1091-23** — Les chemins retirés des journaux s'étendent au salarié et à l'import (`CHEMINS_IDENTITE_MASQUES` :
  `nom`, `prenoms`, `dateNaissance`, `numeroCnss`, `telephone`, `paiement`, `contenu`), testés.
- **D-1091-24** — Les dates de la fiche sont des jours civils valides (le 30 février est refusé) et la fin d'un CDD suit
  l'entrée : 422 `DATE_INVALIDE` `{ champs }` ; une entrée qui suivrait la sortie : 422 `DATE_D_ENTREE_INVALIDE`. Un
  élément refusé par le domaine : 422 `ELEMENT_INVALIDE` `{ erreurs: [{ code, champ }] }` (jamais la valeur).
- **D-1091-25** — Les lignes et la liste des salariés sont rangées par matricule ; l'ouverture d'une période ne reprend
  pas un rappel (origine `RAPPEL`), même d'une prime.
- **D-1091-26** — La course entre une écriture et la clôture est prouvée par un faux modèle qui applique le filtre de
  `updateOne` (la période lue OUVERTE, stockée CLOTUREE : 409) ; la mutation `j >= n` → `j > n` du prorata est
  équivalente (un mois entier donne la base exacte par la formule), écartée et justifiée dans le script.

**Preuves** :
- **Node 24** (image `verification`, pile `grp-c`) : unitaires **24 suites, 267 tests** ; **e2e sur vrai MongoDB en jeu de répliques
  13/13** (garde, portée, archivé, salariés, matricule, refus sans valeur, numéro CNSS tracé, sortie, référentiel,
  gabarit, ouverture et prorata, salaire du mois, éléments, import aperçu puis confirmé, 413, clôture par l'associé seul,
  409 sur toute écriture, rappel et trop-perçu, reprise « chaque mois », base brute sans donnée personnelle) ; lint, tsc,
  build verts.
- **§1.5** : `docker compose -p grp-c up` du service (image de production), **healthy en 10 s**.
- **Scénario de bout en bout 16/16** (`scripts/recette/1091/gate-1091.mjs`, vrai Kafka, auth simulé par le banc) : 403
  `PAIE_NOT_ENTITLED` avant l'état publié, état publié et dossiers projetés depuis Kafka, « Mon cabinet » 404, salarié
  masqué, numéro en clair tracé, référentiel (empreinte `8da471cc`, deux éléments à compléter), 422 de l'année sans
  référentiel, prorata, import, clôture, rappel, **base brute relue : enveloppes `cs1`, aucune donnée personnelle en
  clair**, collaborateur retiré par `dossier.updated` ⇒ 404. **Journaux du service : 0 ligne** portant une donnée du banc.
- **Mutations** : domaine et socle **36/36** (unitaires) ; services **8/8** (e2e sur vrai MongoDB). Une mutation
  équivalente écartée (D-1091-26).
- Verrou : 11:12 → 11:17, 11:18 → 11:19 et 11:22 → 11:25 (trois passes ; la deuxième a trouvé deux mutations survivantes des services, tuées par un test de la course et un cas e2e), rendu ; aucun conteneur `grp-c` restant.

**Demandes** : → D droits `paie:*` — ✅ **servie** (auth-service #64, `dev` `46731c1`, docs #1258 ; libellés repris des
commentaires du manifeste, relus : conformes) ; → B recopie du manifeste `paie` 0.1.0 au catalogue (SHA envoyé à la fusion,
B regroupe les recopies).
**Ouvert** : `_meta.consommateurs` du paquet fiscal à compléter de `paie-service` à sa prochaine révision (C, PR de
balance avec l'accord de B) ; trace de l'affichage du numéro CNSS au journal du dossier (FE-145 écart 7, avec D) ;
majorations des heures supplémentaires et durée légale (AP-53, console) ; STORY-1092 (bulletin) suit dans ce dépôt.
**Gestes de l'utilisateur** : aucun réglage GitHub n'a été touché ; la branche par défaut est `main` (posée par GitHub au
premier push) — **à confirmer** par l'utilisateur ; « Rebase and merge » seul est déjà le réglage du dépôt ; la protection
de branche n'est pas offerte par le plan (comme les autres dépôts privés).

## Hors périmètre

Calcul des bulletins, numérotation, PDF, livre de paie, base de rémunération envoyée à la fiscalité, fait de paie
clôturée (STORY-1092) ; ordres de virement (STORY-1170) ; déclaration CNSS (STORY-1169) ; « Prévenir l'associé »
(notification, D) ; trace au journal du dossier (dossier-service, D) ; routes d'instance C13 (export, import,
effacement, santé : déclarées « à créer » au manifeste) ; lecture de `social-tg` au catalogue (AP-53).
