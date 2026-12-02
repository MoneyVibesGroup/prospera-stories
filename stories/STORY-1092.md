# STORY-1092 : Le bulletin du mois, et la fiscalité qui le reprend

Status: done (2026-12-02, groupe C, lot 8, n° 18 du plan ; prospera-paie-service #2, `dev` `a4e8346` ; prospera-fiscal-service #101, `dev` `98fe039`) — fiche écrite juste avant le code, d'après l'épic
(`epics-services-cabinet-2026-11-18.md`, EPIC-269, lot P1), le PRD (FR-20, FR-23, FR-24, AD-21), le plan du lot 8
(D-L8-4 ; §6 : 1092 → B, STORY-1145 l'attend), la fiche de STORY-1091 (D-1091-1 → 26), STORY-1145
(`epics-comptabilite-complements-2026-11-26.md`, AC-1 : le fait de paie clôturée), et les demandes de A lues avant
d'écrire : « → C (29/11, FE-145) » (cinq points), « → console (29/11, FE-145, AP-53) », FE-145 (maquette validée le 29/11,
cas de référence, AC-6 et AC-7 ajoutés).

**Services :** `prospera-paie-service` (module `paie`, M41) ; `prospera-fiscal-service` (réception de la base, C titulaire)
· **Points :** 8 · **Epic :** EPIC-269
**Dépend de :** STORY-1091 (fait, `dev` `c3d1f3a`) ; STORY-345 → 348 (la base de rémunération et son calcul, fiscal).
**Débloque :** STORY-1145 (B : l'écriture de paie, lit le fait de paie clôturée), STORY-1170 (ordres de virement), FE-145.

---

## Pourquoi

« J'obtiens les bulletins justes du mois, et la base de rémunération arrive seule dans la fiscalité. » Tant que la période
est ouverte, chaque bulletin se voit en aperçu, calculé avec le référentiel social de la période ; un élément du
référentiel à compléter fait attendre les bulletins qui en dépendent, nommément. L'associé clôture : les bulletins
prennent leur numéro, leurs PDF et le livre de paie se figent, le fait de paie clôturée part pour la comptabilité (1145),
et la base de rémunération de chaque salarié part dans la fiscalité, sans nom ni numéro.

## Ce qui est attendu (épic, AC-1 → AC-5)

| AC | Critère |
|---|---|
| AC-1 | Calcul : brut, assiette, cotisations salariales et patronales, retenue sur salaires, net, coût employeur — avec le référentiel social **de la période** ; aucun taux dans le code (test d'invariant). |
| AC-2 | Élément nécessaire « à compléter » au référentiel ⇒ `422 REFERENTIEL_SOCIAL_INCOMPLET` avec l'élément nommé ; jamais d'approximation. |
| AC-3 | Bulletin numéroté `BUL-AAAA-MM-<code client>-NNNN`, PDF figé (SHA-256) ; livre de paie du mois en PDF et Excel. **Cas de référence** écrits dans le test (un salarié au SMIG, un cadre avec heures supplémentaires majorées selon le référentiel). |
| AC-4 | Clôture de la période ⇒ la base de rémunération de chaque bénéficiaire est écrite dans fiscal-service en `IMPORT` (STORY-345) : type, montants par rubrique, période, identifiant de bénéficiaire du fiscal (gardé par la paie) ; **ni nom, ni numéro CNSS, ni contrat** (test sur le corps envoyé) ; idempotente au rejeu. |
| AC-5 | Mutation sur le taux lu (un taux pris ailleurs que dans la version de la période ⇒ rouge). |

Et de FE-145 : AC-6 (brut, net, coût ; la somme des bulletins est le livre, colonne par colonne ; numéros consécutifs sans
trou) et AC-7 (ni nom, ni matricule, ni numéro CNSS, ni téléphone, ni contrat dans le corps envoyé à la fiscalité).

## Décisions du groupe C avant le code (2026-12-02) — D-1092-1 → 22

- **D-1092-1 — Un seul calcul** (FE-145 écart 3, D-1091-19 point 2) : la paie calcule les cotisations et la retenue
  d'impôt par une **copie épinglée** du calcul du fiscal (`src/domain/remuneration/calcul-social.ts`, STORY-348, et sa
  fermeture : 17 fichiers du domaine pur, `prospera-fiscal-service` `dev` `9ab5245`), copiés **à l'octet** dans
  `src/vendor/calcul-social/domain/…` (mêmes chemins relatifs, aucun octet changé), `ORIGINE.json` portant l'empreinte de
  chaque fichier (octets LF) et le test qui les compare. Le bulletin et la fiscalité ne peuvent donc pas diverger : la
  paie calcule sur la ligne même qu'elle envoie au fiscal, qui la recalcule avec le même code et le même paquet. Les règles
  du calcul sont celles de 348 : cotisations arrondies au franc le plus proche (moitié vers le haut, D-348-5), assiette des
  branches au SMIG si elle est plus basse et plus de zéro (D-348-3), AMU sur le brut (D-348-6), retenue du mois = impôt de
  l'année sur 12 mois de ce salaire ÷ 12, franc inférieur (D-348-7).
- **D-1092-2 — Le référentiel de la période** (AC-1, D-L8-4) : le port `ReferentielSocial` rend désormais aussi le
  **contenu du paquet de l'année de la période** (identité, empreinte vérifiée) que lit le calcul ; la paie lit `_meta`,
  `cnss` et, pour la retenue, `irpp`. Cinq éléments de la retenue d'impôt rejoignent les neuf de 1091 (section
  `RETENUE_SUR_SALAIRES`) : `IRPP_BAREME` (tranches de l'Art. 74), `IRPP_ARRONDIS` (assiette au millier, produit à la
  dizaine, Art. 74), `IRPP_DEDUCTIONS_DU_BRUT` (Art. 26, 1° à 3°), `IRPP_ABATTEMENT_FORFAITAIRE` (28 %, plafond annuel,
  Art. 26 dernier alinéa), `IRPP_CHARGES_DE_FAMILLE` (Art. 72 et 73). Ils sont `A_CONFIRMER` (le barème porte
  `a-valider-par-expert` ; la méthode mensuelle D-348-7 n'a pas de texte propre : FE-145 écart 2), jamais inventés.
- **D-1092-3 — Ce que le bulletin exige** (AC-2) : chaque bulletin exige `SMIG`, les trois branches CNSS, `CNSS_PLAFOND`,
  `AMU` et les cinq éléments de la retenue ; un bulletin qui porte des heures supplémentaires exige aussi
  `DUREE_LEGALE_DU_TRAVAIL` et `MAJORATIONS_HEURES_SUPPLEMENTAIRES`. Un élément `A_COMPLETER` met le bulletin **en
  attente**, l'élément nommé (code et libellé) ; un blocage rendu par le calcul lui-même (un chemin du paquet illisible) est
  traduit en l'élément du référentiel qui le porte. Les autres bulletins se calculent (FE-145 question 2). **La clôture
  exige tous les bulletins calculés** : sinon `422 REFERENTIEL_SOCIAL_INCOMPLET` `{ element, salarieIds }` (le premier
  élément manquant, et les salariés qu'il fait attendre, par identifiant : jamais un nom). Une année sans paquet : `422`,
  élément `REFERENTIEL_DE_L_ANNEE` (1091).
- **D-1092-4 — Les heures supplémentaires** : majorations et durée légale **ne sont pas au paquet** (A_COMPLETER, FE-145
  écart 1) : avec le paquet du Togo 2026, tout bulletin qui porte des heures supplémentaires est en attente, nommé
  (`DUREE_LEGALE_DU_TRAVAIL` d'abord). Forme lue dès qu'une source la publie (au paquet ou à `social-tg`, **proposée à
  AP-53**) : `cnss.dureeLegaleDuTravail { heuresParSemaine, source }` et `cnss.majorationsHeuresSupplementaires { source,
  JOUR: [{ heures, taux }], NUIT: […], DIMANCHE_OU_FERIE: […] }` (tranches dans l'ordre, la dernière à `heures: null`,
  appliquées aux heures du mois de cette nature). Montant = heures × taux horaire × (1 + majoration), où le taux horaire =
  salaire de base ÷ (heures par semaine × 52 ÷ 12), en fractions exactes, arrondi au franc le plus proche à la fin. Le cas
  de référence « cadre avec heures supplémentaires majorées » est écrit dans le test **avec un référentiel d'essai** qui
  publie ces deux valeurs (marquées fictives dans le test) ; avec le paquet réel, le même cas rend la mise en attente
  nommée. Aucune valeur inventée dans le code ni dans le paquet.
- **D-1092-5 — Le brut et ses composantes** (FE-145 AC-6) : salaire = salaire du mois (1091) − absences, au moins zéro ;
  une absence sans montant vaut salaire de base × jours ÷ jours calendaires du mois (la règle du prorata, D-1091-11),
  arrondi au franc le plus proche, moitié vers le haut ; brut = salaire + heures supplémentaires + primes + rappels +
  avantages en nature. Assiette = brut (aucun remboursement de frais n'est saisi en paie). Net à payer = brut −
  cotisations salariales − retenue d'impôt − avantages en nature (déjà fournis en nature) − avances − retenues ; coût
  employeur = brut + cotisations patronales. **Écart avec la formule de FE-145 AC-6** : l'avantage en nature entre au brut
  mais **sort du net** (il n'est pas payé en argent) ; dit à A dans le journal. Les retenues d'avantages en nature de
  l'Art. 26, 3° ne passent pas encore par le calcul (FE-145 écart 3, inchangé). Un net négatif (avance plus forte que le
  dû) est montré tel quel, jamais ramené à zéro en silence.
- **D-1092-6 — Le mois partiel** (FE-145 écart 4) : le plancher du SMIG s'applique à l'assiette des branches dès que le
  brut est entre zéro et le SMIG, même pour un mois partiel — c'est la règle de 348, gardée pour qu'il n'y ait qu'un
  calcul ; « à confirmer » par le fiscaliste, écrit au bulletin (`plancherApplique`).
- **D-1092-7 — L'aperçu** : `GET …/periodes/{p}/bulletins` (consulter) calcule les bulletins d'une période ouverte à la
  lecture (sans numéro : « Calculer tous les bulletins » de FE-145 est cette lecture ; aucune route `POST …/calcul` : rien
  n'est à stocker avant la clôture) et rend ceux d'une période clôturée tels qu'ils ont été figés. Réponse : le
  référentiel lu (source, empreinte), `complet`, les `manques` (`{ element, libelle, salarieIds }`), les bulletins (par
  ligne de la période, rangés par matricule : composantes, cotisations par branche et AMU, retenue, net, coût,
  `statut` `CALCULE` | `EN_ATTENTE`) et le **livre** (la somme, colonne par colonne). Le nom et le prénom viennent de la
  fiche déchiffrée, comme la lecture de la période (1091).
- **D-1092-8 — La numérotation** (AC-3, FE-145 question 4) : à la clôture, `BUL-AAAA-MM-<code client>-NNNN`, `NNNN` de
  `0001` dans l'ordre des matricules, une série par client et par période, sans trou (la clôture est un seul geste,
  transactionnel). **Code client** : dossier-service ne publie pas de code de client ; la paie prend les six derniers
  caractères de l'identifiant du dossier, en majuscules (stables, distincts d'un dossier à l'autre). À remplacer par le
  code du dossier quand dossier-service en publiera un (ouvert, → D).
- **D-1092-9 — Les documents figés** (AC-3, FE-145 écart 6) : à la clôture, le PDF de chaque bulletin (pdfkit, déjà en
  dépendance) et le livre de paie en **PDF** et en **Excel** (`exceljs` 4.4.0, la version de bilan-service) sont rendus
  une fois, leur SHA-256 calculé sur les octets, et rangés **chiffrés au repos** (`champs-sensibles` v1, champ
  `paie.documents` : un bulletin porte le nom et le numéro CNSS, D-1091-7) dans `paie_documents`. Servis tels quels,
  re-hachés avant d'être servis (empreinte en en-tête `X-Empreinte-Sha256`) ; aucun rendu à nouveau. Le bulletin porte le
  nom et le numéro CNSS **tels qu'à la clôture** (A, 30/11 point 3). Rangement à la GED (document-service) : plus tard,
  ouvert. Conservation dix ans (FR-23, ASSUMPTION) : aucune purge n'existe.
- **D-1092-10 — Qui lit les documents** : le PDF d'un bulletin (nom et numéro CNSS en clair) exige
  `paie:salarie:gerer` et son téléchargement est **tracé** (`paie_traces`, `TELECHARGEMENT_BULLETIN`, sans valeur) ; le
  livre de paie (nom, matricule, montants ; pas de numéro CNSS) exige `paie:dossier:consulter`. Avant la clôture : 409
  `PERIODE_NON_CLOTUREE`.
- **D-1092-11 — La clôture** (D-1091-14 complétée) : dans **une transaction** — tous les bulletins calculés (sinon 422,
  D-1092-3), lignes et bulletins figés (calcul et référentiel lu : source, empreinte), numéros, documents, totaux du livre
  sur la période, identifiants de bénéficiaire attribués (D-1092-13), envoi à la fiscalité préparé (`A_ENVOYER`), et le
  fait `paie.periode.cloturee@1` à l'outbox ; la condition `etat: OUVERTE` reste dans la mise à jour (une course rend 409).
  L'envoi à la fiscalité est tenté **après** la transaction (D-1092-14).
- **D-1092-12 — Le fait `paie.periode.cloturee@1`** (STORY-1145 AC-1 ; premier fait de la paie, D-1091-21 levée) : clé
  = `dossierId` ; charge `{ dossierId, periode, clotureeLe, nombreDeBulletins, referentiel: { nature, pays, annee,
  empreinte }, totaux }` avec `totaux` = `{ salaire, heuresSupplementaires, primes, rappels, avantagesEnNature, brut,
  cotisations: [{ organisme: 'CNSS', code, salarie, employeur }] (trois branches et `amu`), cotisationsSalariales,
  cotisationsPatronales, retenueSurSalaires, avances, retenues, netAPayer, coutEmployeur }` — entiers en FCFA, **aucun
  nom, aucun identifiant de salarié** (AC-5 de 1091). Une correction (rappel) produit le fait de la période du rappel,
  jamais une reprise de la précédente (1145 AC-5). Schéma : `contrat/schemas/paie.periode.cloturee.json`. Manifeste
  `paie` **0.2.0** : `publie: ['paie.periode.cloturee@1']`. **→ B** : le schéma et la recopie de `paie` 0.2.0.
- **D-1092-13 — L'identifiant de bénéficiaire du fiscal** (FR-24, AC-4) : attribué par la paie au premier envoi d'un
  salarié (à sa première clôture), `PAIE-` + 16 hexadécimaux tirés au hasard, gardé sur la fiche (`beneficiaireFiscalId`,
  jamais modifié). Il ne dit rien du salarié. Désignation envoyée = ce même identifiant (le fiscal exige une désignation ;
  FE-145 AC-7 exclut le matricule).
- **D-1092-14 — L'envoi à la fiscalité** (AC-4, FR-24) : la paie appelle la **route de service** du fiscal (D-1092-16)
  avec le jeton `FISCAL_JETON_DE_SERVICE` ; corps : la période et, par salarié, `{ beneficiaireId, designation,
  typeBeneficiaire: 'SALARIE', montants: { salaireDeBase, primes, gratifications: 0, commissions: 0, avantagesEnNature,
  remboursementsDeFrais: 0 }, personnesACharge }` — `salaireDeBase` = salaire + heures supplémentaires + rappels ; **ni
  nom, ni matricule, ni numéro CNSS, ni contrat, ni téléphone** (FE-145 AC-7 ; le nombre de personnes à charge seul, que
  348 exige : FE-145 écart 5 tranché). Les lignes envoyées sont **figées à la clôture** (un rejeu envoie les mêmes
  octets). État sur la période : `envoiFiscal { etat: A_ENVOYER | ENVOYE | SANS_OBJET, tentatives, dernierRefus?,
  version?, statut?, envoyeLe? }` ; `SANS_OBJET` pour une période sans salarié (le fiscal refuse une base vide). Échec
  (fiscal absent, non configuré, refus) : la clôture **reste faite**, l'envoi reste `A_ENVOYER` avec le code du refus
  (`FISCAL_NON_CONFIGURE`, `FISCAL_INJOIGNABLE`, ou le code rendu), et se rejoue par `POST …/periodes/{p}/envoi-fiscal`
  (droit `paie:periode:cloturer`). **Idempotent** : le fiscal rend `INCHANGEE` pour le même document (D-345-3).
- **D-1092-15 — Le type de bénéficiaire** : `SALARIE` pour chaque salarié de la paie (la paie ne tient que des
  salariés ; FR-F79 : jamais supposé ailleurs, ici c'est la nature même du registre). Un dirigeant rémunéré hors paie se
  déclare au fiscal par la saisie.
- **D-1092-16 — La réception dans le fiscal** (C titulaire) : `PUT
  /api/v1/service/organisations/{orgId}/dossiers/{dossierId}/remuneration/{periode}/paie`, **jeton de service**
  `paie-service` (variable `PAIE_JETON_DE_SERVICE`, 32 caractères au moins, comparé par empreinte à temps constant ;
  absente : la route refuse tout, 401 `JETON_DE_SERVICE_REQUIS`), garde propre au module `remuneration` — la liste
  fermée des appelants de `DepotsModule` (D) **n'est pas touchée** (un jeton de la paie n'ouvre pas les pièces du dépôt).
  Le service écrit par **le même chemin** que la saisie et l'import (`ecrire`, AD-20), provenance **`IMPORT`**,
  `constitueePar: 'paie-service'`, la base **complète** de la période (D-345 : une base est l'ensemble des lignes ; un
  contenu différent crée la version suivante, le même ne crée rien) ; le dossier se vérifie au read-model du fiscal
  (organisation du chemin, 404 `DOSSIER_INTROUVABLE` ; archivé : 409 `DOSSIER_ARCHIVE`) sans appel à dossier-service
  (aucun jeton d'utilisateur). Réponse 201 `CREEE` | 200 `INCHANGEE` `{ statut, version }`. Les obligations sociales de
  la période se dérivent après, comme pour la saisie (349). **Le constructeur de `RemunerationService` ne change pas**
  (D, `DepotsModule`).
- **D-1092-17 — Ce que remplace la paie** : la version reçue de la paie **remplace** la base de la période (une source
  par période) ; une saisie faite à la main ensuite crée la version suivante, visible. Dit au cabinet dans la description
  de la route.
- **D-1092-18 — Les routes** (sous `/api/v1/paie/dossiers/{dossierId}/periodes/{periode}`) : `GET /bulletins`
  (consulter) ; `GET /bulletins/{salarieId}/pdf` (`paie:salarie:gerer`, tracé) ; `GET /livre-de-paie/pdf` et
  `GET /livre-de-paie/xlsx` (consulter) ; `POST /envoi-fiscal` (cloturer) ; `POST /cloture` complétée. La lecture de la
  période rend en plus `totaux` (clôturée) et `envoiFiscal`.
- **D-1092-19 — La configuration** : `FISCAL_SERVICE_URL` et `FISCAL_JETON_DE_SERVICE` (paie) ; `PAIE_JETON_DE_SERVICE`
  (fiscal). Aucune n'est obligatoire au démarrage : sans elles, l'envoi reste `A_ENVOYER` (`FISCAL_NON_CONFIGURE`).
  Délai de l'appel : 10 s.
- **D-1092-20 — Aucun taux dans le code** (AC-1) : un test d'invariant parcourt les sources du module `paie` (hors tests)
  et refuse tout littéral décimal et toute valeur du référentiel (SMIG, taux, tranches, abattement, charges de famille).
- **D-1092-21 — La mutation sur le taux lu** (AC-5) : les tests calculent avec un paquet d'essai dont un taux diffère et
  vérifient que le bulletin le suit ; une mutation qui lit un autre paquet que celui de l'année de la période, ou une
  valeur écrite, rougit (script de mutations).
- **D-1092-22 — Les preuves** : unitaires (composantes, heures supplémentaires, absences, cas de référence, mise en
  attente, numéro, livre = somme des bulletins, corps envoyé sans donnée personnelle, copie à l'octet du calcul) ; e2e sur
  vrai MongoDB en jeu de répliques (aperçu, 422 à la clôture, clôture, numéros consécutifs, PDF et Excel servis avec leur
  empreinte, fait à l'outbox, envoi rejoué, documents chiffrés en base) sous Node 24 ; côté fiscal, unitaires de la garde
  et du chemin de réception, e2e de la route (Mongo) ; scénario de bout en bout `grp-c` (paie et fiscal réels : la
  clôture écrit la base `IMPORT` relue au fiscal, rejeu `INCHANGEE`, fait lu sur Kafka) ; mutations sur la logique neuve.

## Routes (paie, sous `/api/v1/paie/dossiers/{dossierId}/periodes/{periode}`)

| Route | Droit |
|---|---|
| `GET /bulletins` (aperçu ou figés, manques, livre) | `paie:dossier:consulter` |
| `GET /bulletins/{salarieId}/pdf` (tracé) | `paie:salarie:gerer` |
| `GET /livre-de-paie/pdf` · `GET /livre-de-paie/xlsx` | `paie:dossier:consulter` |
| `POST /cloture` (complétée) · `POST /envoi-fiscal` | `paie:periode:cloturer` |

Fiscal : `PUT /api/v1/service/organisations/{orgId}/dossiers/{dossierId}/remuneration/{periode}/paie` (jeton de service
`paie-service`).

Refus nommés ajoutés : `REFERENTIEL_SOCIAL_INCOMPLET` `{ element, salarieIds }` (clôture), `PERIODE_NON_CLOTUREE`
(documents, envoi), `BULLETIN_INTROUVABLE`, `DOCUMENT_ALTERE` (502 : des octets figés qui ne correspondent plus à leur
empreinte ne sont pas servis) ; côté envoi : `FISCAL_NON_CONFIGURE`, `FISCAL_INJOIGNABLE`.

## Livraison (2026-12-02) — groupe C, lot 8, n° 18 du plan

**Code :** `prospera-paie-service` **#2** (`dev` `a4e8346`) ; `prospera-fiscal-service` **#101** (`dev` `98fe039`).
Annonce « ⚠ Contrats » avant le code : docs #1264 (`main` `cc45555`), manifeste `paie` 0.2.0 (sha256 LF
`8593d74ea69708911714042a185e2c7d5777b204816b993ab8c2301e18ea5c22`), inchangé à la livraison.

**Ce qui est livré** (conforme à l'annonce) : le bulletin calculé par la copie épinglée du calcul de 348 (17 fichiers,
`ORIGINE.json`, test à l'octet), le référentiel de la période (cinq éléments de la retenue, durée légale et majorations lues
dès qu'une source les publie), la mise en attente nommée et le 422 à la clôture, l'aperçu et le livre, la clôture
transactionnelle (numéros `BUL-`, PDF du bulletin et livre PDF et Excel chiffrés au repos, empreintes, identifiants de
bénéficiaire, fait `paie.periode.cloturee@1` à l'outbox), l'envoi au fiscal et son rejeu, les documents servis re-hachés
(502 `DOCUMENT_ALTERE`), le téléchargement d'un bulletin tracé ; côté fiscal, la route de service et la réception par le
chemin unique d'écriture. Dépendance ajoutée : `exceljs` ^4.4.0 (celle de bilan-service).

**Décisions prises au code (D-1092-23 → 27)** :
- **D-1092-23** — Le calcul et la clôture vivent dans `BulletinsService` (`modules/paie/bulletins/`) ; la route de clôture y
  passe (même chemin, même droit). `PeriodesService` garde la période et expose ses lectures (`trouver`, `ouverte`,
  `lignesFigeables`) ; la course de deux clôtures est prouvée sur le nouveau service (faux modèle, 409).
- **D-1092-24** — Le test « aucun taux dans le code » (AC-1) refuse tout littéral décimal dans `modules/paie` hors de la mise en
  page des documents (marges, tailles de police) et d'une exception nommée (la demi-journée, borne de saisie d'une absence,
  D-1091-12), et toute valeur du paquet (SMIG, tranches, abattement).
- **D-1092-25** — L'envoi au fiscal est tenté juste après la transaction de clôture ; un échec ne la défait jamais (`A_ENVOYER`,
  `dernierRefus`, `tentatives`) ; aucun relais automatique : le rejeu est le geste de l'associé (`POST …/envoi-fiscal`).
  Un relais périodique reste ouvert (avec 1170 ou plus tard).
- **D-1092-26** — Fiscal : la réception lit le dossier au read-model **dans l'organisation du chemin** (test du filtre) ; un
  identifiant mal formé rend le même 404 ; un champ en trop dans le corps (un nom, un numéro) est refusé (400, liste blanche
  de la validation), sans écho de la valeur.
- **D-1092-27** — La pile de preuve (`scripts/recette/1092/pile-1092.yml`) lève la paie **et** le fiscal (Mongo du fiscal
  provisionné par ses scripts, Redis, MinIO) ; le même `dossier.created` alimente les deux projections.

**Preuves** :
- **Node 24** (image `verification`, pile `grp-c`) : paie unitaires **27 suites, 292 tests** ; **e2e sur vrai MongoDB 15/15** (dont l'aperçu
  et la mise en attente nommée, 422 à la clôture, clôture, numéros consécutifs, fait à l'outbox sans nom ni identifiant de
  salarié, envoi sans donnée personnelle puis rejoué deux fois aux mêmes octets, PDF et Excel servis avec leur empreinte,
  téléchargement tracé, 502 sur une empreinte altérée, documents chiffrés `cs1`) ; lint, tsc, build verts. Fiscal :
  unitaires (remuneration, gardes, câblage) **1044/1044**, e2e `remuneration-import` **41/41**, lint, tsc, build verts.
- **§1.5** : `docker compose -p grp-c up --wait` de paie-service **et** fiscal-service (images de production) : sains.
- **Scénario de bout en bout 18/18** (`scripts/recette/1092/gate-1092.mjs`, vrais paie et fiscal, vrai Kafka) : le dossier
  projeté par les deux services ; l'aperçu nomme `DUREE_LEGALE_DU_TRAVAIL` pour le cadre aux heures supplémentaires ; 422 à la
  clôture ; les cas de référence sur le vrai service (SMIG : net 47 775, coût 64 313 ; cadre : retenue 24 108, net 612 892,
  coût 857 500) ; clôture ⇒ base `IMPORT` écrite par `paie-service` au fiscal (identifiants `PAIE-…`, montants par rubrique,
  ni nom, ni matricule, ni numéro CNSS, ni contrat) ; rejeu `INCHANGEE` ; la route du fiscal refuse un jeton d'utilisateur ;
  le fait lu sur Kafka (clé dossier, brut 752 500, net 660 667, sans nom ni identifiant) ; PDF et livre servis, empreintes
  vérifiées ; base de la paie sans donnée personnelle en clair. **Journaux des deux services : 0 ligne** portant une donnée
  du banc.
- **Mutations** : paie (domaine, référentiel, client du fiscal, course) **30/30** ; services paie (e2e, MongoDB réel)
  **9/9** ; fiscal **10/10**.
- Verrou : 13:05 → 13:15 et 13:21 → 13:24 (deux passes ; les deux premières prises ont échoué au démarrage du script — chemins de Git Bash —, rendues
  aussitôt), rendu ; aucun conteneur `grp-c` restant.

**Demandes** : **→ B** — fusion annoncée (forme du fait, SHA) : STORY-1145 peut partir ; recopie de `paie` 0.2.0 au catalogue
(regroupée). Aucun droit neuf (D : rien à servir ; constructeur de `RemunerationService` inchangé).
**Ouvert** : majorations des heures supplémentaires et durée légale (AP-53, console ; forme proposée en D-1092-4) ; barème et
méthode mensuelle à confirmer par le fiscaliste ; code du client publié par dossier-service (D-1092-8, → D) ; rangement des
bulletins à la GED ; relais automatique de l'envoi au fiscal (D-1092-25) ; retenues d'avantages en nature (Art. 26, 3°) ;
`_meta.consommateurs` du paquet à compléter de `paie-service` (inchangé depuis 1091).

## Hors périmètre

Écriture de paie en comptabilité (STORY-1145, B) ; ordres de virement (STORY-1170) ; déclaration CNSS (STORY-1169) ;
lecture de `social-tg` (AP-53) ; rangement des bulletins à la GED ; code du client publié par dossier-service ; retenues
d'avantages en nature (Art. 26, 3°) ; « Prévenir l'associé » (D).
