// Manifeste M41 — La paie du cabinet : les salariés d'un client et les éléments du mois (format du contrat de module,
// clause C1, amendée le 2026-11-10, le 2026-11-11 et le 2026-11-12).
// Source : prospera-stories, `manifestes/paie.manifest.ts` (STORY-1091, 2026-12-02 ; 0.2.0 : STORY-1092, 2026-12-02 ;
// 0.3.0 : STORY-1170, 2026-12-02 ; 0.4.0 : STORY-1169, 2026-12-16 ; 0.5.0 : FE-145, 2026-12-23 ; 0.6.0 : STORY-1355,
// 2026-12-25 ; 0.7.0 : AP-53, 2026-12-25). Le service porteur en garde une copie à l'octet dans `src/vendor/manifestes/paie.manifest.ts`, gardée par
// son empreinte (`ORIGINE.json`).
// Références : prds/prd-services-cabinet-2026-11-18/prd.md (FR-20 → FR-22, §2.3, §5) ; epics-services-cabinet-2026-11-18.md
//              (EPIC-269, lot P1 : STORY-1091, 1092, FE-145, AP-53) ; plan du lot 8, D-L8-4 (le référentiel social lu
//              au paquet fiscal du Togo) ; spine du moteur AD-17, AD-24 (état publié) ; stories/STORY-1091.md,
//              stories/STORY-1092.md, stories/STORY-1170.md, stories/STORY-1169.md.
//
// Hors manifeste, pour mémoire :
// - Module porté par le service NEUF `prospera-paie-service` (code `paie`), dossier `src/modules/paie/`, derrière SA
//   garde (refus `PAIE_NOT_ENTITLED`). Verticale : cabinet.
// - La paie appartient à un dossier CLIENT du cabinet (`/api/v1/paie/dossiers/{dossierId}/…`) : portée du dossier
//   projetée de `dossier.created` et `dossier.updated` (hors portée, et pour un collaborateur hors de son portefeuille :
//   404 `DOSSIER_INTROUVABLE` ; dossier archivé : lectures seules, 409 `DOSSIER_ARCHIVE`). « Mon cabinet » n'a pas de paie.
// - Le salarié (FR-21) : identité, numéro CNSS, téléphone et coordonnées de paiement CHIFFRÉS AU REPOS (champs-sensibles
//   v1, AES-256-GCM, liés à l'organisation et au champ) ; numéro CNSS et téléphone masqués à la lecture ; l'affichage du
//   numéro CNSS est un geste à part, tracé.
// - La période `AAAA-MM` (FR-22) : `OUVERTE` → `CLOTUREE` ; une période clôturée ne se modifie plus (409
//   `PERIODE_CLOTUREE`) ; une correction passe par un rappel sur la période ouverte suivante.
// - Le référentiel social (FR-20, D-L8-4) : lu au paquet fiscal du Togo (bloc `cnss`, copie à l'octet de l'artefact de
//   balance-service) en attendant `social-tg` (AP-53) ; un élément manquant est nommé, `422 REFERENTIEL_SOCIAL_INCOMPLET`,
//   jamais une approximation. Aucun taux dans le code.
// - Aucune donnée personnelle dans les journaux, les faits ni les erreurs (AC-5).
// - 0.2.0 (STORY-1092) : les bulletins du mois (aperçu calculé, puis figés à la clôture : numéro
//   `BUL-AAAA-MM-<code client>-NNNN`, PDF et livre de paie PDF et Excel chiffrés au repos, SHA-256) ; le calcul est une
//   copie épinglée de celui du fiscal (STORY-348). La clôture publie `paie.periode.cloturee@1` (totaux par rubrique du
//   livre, aucun nom ni identifiant de salarié ; STORY-1145 le lit) et envoie la base de rémunération de chaque salarié
//   au fiscal (route de service, provenance IMPORT ; ni nom, ni matricule, ni numéro CNSS, ni contrat).
// - 0.3.0 (STORY-1170) : les ordres de virement des salaires d'une période clôturée, PRODUITS et JAMAIS EXÉCUTÉS
//   (doctrine de STORY-341) : le fichier des virements pour la banque et la liste Mobile Money (CSV, net à payer des
//   bulletins figés, coordonnées du salarié bénéficiaire), figés (SHA-256), chiffrés au repos, versionnés ; aucune route
//   qui paie, vire ou transmet à une banque, aucun accès bancaire de l'employeur (garde structurelle). Aucun fait, aucun
//   droit neuf : produire exige `paie:periode:cloturer`, le fichier en clair `paie:salarie:gerer` (tracé).
// - 0.4.0 (STORY-1169) : la déclaration CNSS mensuelle (DRC) d'une période clôturée, PRODUITE et JAMAIS DÉPOSÉE : un fichier
//   Excel au format du guide de la CNSS (v1.0, décembre 2023 : 15 colonnes), chiffres des bulletins figés, figé (SHA-256),
//   chiffré au repos, versionné ; le dépôt sur le portail de la CNSS reste au client (la route « depot » note seulement la
//   référence). Aucun fait, aucun droit neuf : produire exige `paie:periode:cloturer`, le fichier en clair `paie:salarie:gerer`.
// - 0.5.0 (FE-145, demande de FE-167) : une lecture de plus, les salariés EN POSTE et leur téléphone EN CLAIR (identifiant,
//   prénoms, nom, téléphone ; rien d'autre de la fiche), pour inviter un salarié. Droit `paie:salarie:gerer`, geste tracé
//   (un par numéro servi, sans valeur), réponse `no-store`. Aucun fait, aucun droit neuf.
// - 0.6.0 (STORY-1355) : deux faits pour la cloche, lus par notification-service. `paie.periode.cloture-demandee@1` : le
//   geste « Prévenir l'associé » (`POST …/periodes/{periode}/demande-de-cloture`, droit `paie:periode:preparer`), au plus
//   une fois par jour et par période, sans rien clôturer ; aucun montant, aucun salarié. `paie.referentiel-social.publie@1` :
//   la publication d'une version du référentiel social du Togo, fait de la PLATEFORME (aucune organisation, clé : le code
//   du référentiel). Aucun droit neuf, aucune lecture neuve.
// - 0.7.0 (AP-53) : un fait de plus. `paie.referentiel-social.retire@1` : la console retire une version programmée avant son
//   effet ; fait de la PLATEFORME, à la même clé que sa publication. Aucun droit neuf, aucune lecture neuve.
// - Droits (C7) : déclarés ici, attribués dans `auth-service` (catalogue de tenant, HORS du jeton) : `CAB_ASSOCIE` (et
//   `TENANT_ADMIN`) les quatre ; `CAB_COLLABORATEUR` (et `TENANT_USER`) tous sauf `paie:periode:cloturer` (FE-145 : le
//   collaborateur prépare, l'associé clôture). Aucun au client. Le service les lit par `GET /moi/droits`.
// - Montants entiers en FCFA (NFR-3).
// - Le catalogue ne connaît pas encore ce module (recopie par B) : tant qu'il ne publie aucun état pour `paie`, la
//   garde refuse tout (fermé, voulu).

export const MANIFESTE_PAIE = {
  code: 'paie',
  version: '0.7.0',

  // C1 : aucune dépendance dure. dossier-service est du socle : il n'entre pas dans `depends`.
  depends: [],

  enrichiPar: [],

  // Le référentiel `social-tg` (AP-53) n'est pas encore publié au catalogue : la paie lit le bloc `cnss` du paquet
  // fiscal du Togo, copié à l'octet (D-L8-4, D-1091-16), par un port que `social-tg` alimentera ensuite.
  referentielFamilies: [],

  // C7 : droits de tenant (format `<module>:<objet>:<action>`, 40 caractères au plus).
  droits: [
    'paie:salarie:gerer', // tenir les salariés d'un client (entrée, fiche, sortie), afficher un numéro CNSS et les téléphones (tracés)
    'paie:periode:preparer', // ouvrir le mois, saisir ou importer les éléments, ajuster un salaire, poser un rappel
    'paie:periode:cloturer', // clôturer la période (l'associé seul)
    'paie:dossier:consulter', // lire les salariés (masqués), les périodes, le gabarit et le référentiel social
  ],

  // C5 : faits publiés et consommés.
  publie: [
    'paie.periode.cloturee@1', // la clôture d'une période : totaux par rubrique du livre de paie (STORY-1092 ; lu par 1145)
    'paie.periode.cloture-demandee@1', // « Prévenir l'associé » : la paie du mois est prête à clôturer (STORY-1355)
    'paie.referentiel-social.publie@1', // une version du référentiel social du Togo, fait de la plateforme (STORY-1355)
    'paie.referentiel-social.retire@1', // une version programmée retirée avant son effet, fait de la plateforme (AP-53)
  ],
  consomme: [
    'etat-publie.changed.essai@1', // la garde (AD-24), dans l'espace d'essai
    'etat-publie.changed.reel@1', // la garde (AD-24), dans le réel
    'dossier.created', // la portée du dossier
    'dossier.updated',
  ],

  profilCompose: 'cabinet',

  prerequis: [],

  // C13, points 2 et 8 : aucune vérification propre au jour 1 (les données du module se créent après l'installation).
  verifications: [],

  avertissementDesinstallation:
    "Les salariés et les périodes restent enregistrés, chiffrés, et lisibles ; aucun salarié ne pourra plus être ajouté, aucune période ouverte ni clôturée.",

  retourArriere: 'SANS_PERTE',
  migrer: 'POST /api/v1/instance/paie/migrer', // à créer
  interrupteurs: [],

  // C2, C13 point 5 : routes autorisées en LECTURE_SEULE (sous /api/v1).
  routesLectureSeule: [
    'GET /api/v1/paie/referentiel-social',
    'GET /api/v1/paie/gabarit-elements',
    'GET /api/v1/paie/dossiers/{dossierId}/salaries',
    'GET /api/v1/paie/dossiers/{dossierId}/salaries/telephones',
    'GET /api/v1/paie/dossiers/{dossierId}/salaries/{salarieId}',
    'GET /api/v1/paie/dossiers/{dossierId}/salaries/{salarieId}/numero-cnss',
    'GET /api/v1/paie/dossiers/{dossierId}/periodes',
    'GET /api/v1/paie/dossiers/{dossierId}/periodes/{periode}',
    'GET /api/v1/paie/dossiers/{dossierId}/periodes/{periode}/bulletins',
    'GET /api/v1/paie/dossiers/{dossierId}/periodes/{periode}/bulletins/{salarieId}/pdf',
    'GET /api/v1/paie/dossiers/{dossierId}/periodes/{periode}/livre-de-paie/pdf',
    'GET /api/v1/paie/dossiers/{dossierId}/periodes/{periode}/livre-de-paie/xlsx',
    'GET /api/v1/paie/dossiers/{dossierId}/periodes/{periode}/ordres-de-virement',
    'GET /api/v1/paie/dossiers/{dossierId}/periodes/{periode}/ordres-de-virement/banque',
    'GET /api/v1/paie/dossiers/{dossierId}/periodes/{periode}/ordres-de-virement/mobile-money',
    'GET /api/v1/paie/dossiers/{dossierId}/periodes/{periode}/declaration-cnss',
    'GET /api/v1/paie/dossiers/{dossierId}/periodes/{periode}/declaration-cnss/fichier',
  ],

  // C13, point 7 (chemins vus par le service). À créer.
  routesInstance: {
    export: 'GET /api/v1/instance/paie/{organisationId}/export',
    import: 'POST /api/v1/instance/paie/{organisationId}/import',
    effacement: 'POST /api/v1/instance/paie/{organisationId}/effacement',
    sante: 'GET /api/v1/instance/paie/{organisationId}/sante',
    etatPublie: 'GET /api/instance/v1/etat-publie/{organisationId}', // lue chez la partie A
  },

  objetsDeReprise: [],

  domainesEchange: [],
} as const;
