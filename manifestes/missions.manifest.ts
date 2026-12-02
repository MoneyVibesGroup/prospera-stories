// Manifeste M39 — Les missions du cabinet : catalogue des prestations et lettre de mission (format du contrat de module,
// clause C1, amendée le 2026-11-10, le 2026-11-11 et le 2026-11-12).
// Source : prospera-stories, `manifestes/missions.manifest.ts` (STORY-1089, 2026-12-02). Le service porteur en garde une
// copie à l'octet dans `src/vendor/manifestes/missions.manifest.ts`, gardée par son empreinte (`ORIGINE.json`).
// Références : prds/prd-services-cabinet-2026-11-18/prd.md (FR-12, FR-13, FR-18, §2.3, NFR-1 → NFR-5, D-SC-7, D-SC-8,
//              D-SC-9) ; epics-services-cabinet-2026-11-18.md (EPIC-268, lot M1 : STORY-1089, 1090, FE-144, AP-52) ;
//              spine du moteur AD-17, AD-24 (état publié) ; stories/STORY-1089.md (D-1089-1 → 20).
//
// Hors manifeste, pour mémoire :
// - Module porté par le service NEUF `prospera-cabinet-service` (D-SC-7 : le code de M39 est `missions`), dossier
//   `src/modules/missions/`, derrière SA garde (refus `MISSIONS_NOT_ENTITLED`). Verticale : cabinet. Le même service
//   accueillera les dossiers `temps`, `rentabilite`, `prospects` du groupe D (EPIC-279, plan du lot 8, D-L8-2).
// - Une mission appartient à un dossier CLIENT du cabinet (`/api/v1/cabinet/dossiers/{dossierId}/missions`) : portée du
//   dossier projetée de `dossier.created` et `dossier.updated` (hors portée, et pour un collaborateur hors de son
//   portefeuille : 404 `DOSSIER_INTROUVABLE` ; dossier archivé : lectures seules, 409 `DOSSIER_ARCHIVE`). Le dossier
//   « Mon cabinet » n'a pas de mission.
// - États (FR-13) : `BROUILLON` → `ENVOYEE` → `SIGNEE` → `TERMINEE` | `RESILIEE` ; `ENVOYEE` → `RESILIEE` aussi (la
//   lettre n'est jamais signée) ; toute autre transition : 409 `TRANSITION_INTERDITE`. Une seule mission vivante par
//   dossier (409 `MISSION_EN_COURS`) ; un avenant d'une mission signée crée la version n+1 en brouillon, la précédente
//   reste lisible et signée ; à la signature de l'avenant, elle garde son état et reçoit `remplaceeParId`.
// - La lettre (FR-13, FR-18) : rendue en PDF par le service depuis le modèle du cabinet, copie de la version de base lue
//   (2026.1, AP-52 ; « Aucun modèle de l'Ordre n'a été trouvé », Q-SC-2) ; figée à l'envoi (octets et SHA-256), puis
//   figée signée à la signature (mention de signature et empreinte de la lettre envoyée). Une lettre figée ne se
//   réécrit jamais.
// - La signature (FR-13, D-SC-9) : dépôt du scan (PDF, JPEG ou PNG, 10 Mo au plus), ou lien d'acceptation sans compte
//   (`/api/v1/cabinet/acceptation/{jeton}`, route PUBLIQUE, hors garde de module) : signataire déclaré, code à six
//   chiffres par SMS, usage unique, expiration à 7 jours, annulable, trois codes faux puis blocage. Refus nommés :
//   `LIEN_INCONNU`, `LIEN_EXPIRE`, `LIEN_ANNULE`, `LIEN_DEJA_UTILISE`, `LIEN_BLOQUE`, `CODE_FAUX`, `CODE_EXPIRE`.
// - Droits (C7) : déclarés ici, attribués dans `auth-service` (catalogue de tenant, HORS du jeton) : `CAB_ASSOCIE` (et
//   `TENANT_ADMIN`) les quatre ; `CAB_COLLABORATEUR` (et `TENANT_USER`) consulter et préparer (FE-144 : le
//   collaborateur prépare, l'associé envoie et dépose la signature). Le service les lit par `GET /moi/droits`
//   (`droits ∪ droitsHorsJeton`), jamais dans le jeton. STORY-1090 ajoutera les droits des factures.
// - Montants entiers en FCFA (NFR-3), TVA par ligne arrondie au franc, demi supérieur (`(ht × taux + 50) div 100`).
// - Le catalogue ne connaît pas encore ce module (recopie par B) : tant qu'il ne publie aucun état pour `missions`, la
//   garde refuse tout (fermé, voulu).

export const MANIFESTE_MISSIONS = {
  code: 'missions',
  version: '0.1.0',

  // C1 : aucune dépendance dure. dossier-service est du socle : il n'entre pas dans `depends`.
  depends: [],

  // C4 : sans `notification`, le lien d'acceptation est rendu au cabinet seul (à transmettre lui-même) et la demande du
  // code par SMS répond 503 `ENVOI_DU_CODE_INDISPONIBLE` : la signature par scan reste possible. Jamais bloquant.
  enrichiPar: ['notification'],

  // Le modèle de lettre (`modele-lettre-mission`, AP-52) n'est pas encore un référentiel du catalogue : le service en
  // tient une copie datée et sourcée (2026.1), lue par un port que la console alimentera (D-1089-9).
  referentielFamilies: [],

  // C7 : droits de tenant (format `<module>:<objet>:<action>`, 40 caractères au plus).
  droits: [
    'missions:catalogue:gerer', // tenir le catalogue, les réglages de facturation et le modèle de lettre du cabinet
    'missions:mission:consulter', // lire le catalogue, les missions, les lettres et leurs versions
    'missions:mission:preparer', // composer une mission, modifier un brouillon, préparer un avenant
    'missions:mission:envoyer', // envoyer la lettre, gérer le lien, déposer la signature, terminer ou résilier
  ],

  // C5 : faits publiés et consommés.
  publie: [
    'missions.mission.signee@1', // la mission signée : une preuve de mandat DE PLUS au journal du dossier (FR-13)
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
    "Le catalogue, les missions et leurs lettres restent enregistrés et lisibles ; aucune mission ne pourra plus être composée, envoyée ni signée, et les liens d'acceptation en cours ne s'ouvriront plus.",

  retourArriere: 'SANS_PERTE',
  migrer: 'POST /api/v1/instance/missions/migrer', // à créer
  interrupteurs: [],

  // C2, C13 point 5 : routes autorisées en LECTURE_SEULE (sous /api/v1).
  routesLectureSeule: [
    'GET /api/v1/cabinet/catalogue',
    'GET /api/v1/cabinet/reglages-facturation',
    'GET /api/v1/cabinet/modele-lettre',
    'GET /api/v1/cabinet/modele-lettre/informations',
    'GET /api/v1/cabinet/dossiers/{dossierId}/missions',
    'GET /api/v1/cabinet/dossiers/{dossierId}/missions/{missionId}',
    'GET /api/v1/cabinet/dossiers/{dossierId}/missions/{missionId}/lettre',
    'GET /api/v1/cabinet/dossiers/{dossierId}/missions/{missionId}/scan',
  ],

  // C13, point 7 (chemins vus par le service). À créer.
  routesInstance: {
    export: 'GET /api/v1/instance/missions/{organisationId}/export',
    import: 'POST /api/v1/instance/missions/{organisationId}/import',
    effacement: 'POST /api/v1/instance/missions/{organisationId}/effacement',
    sante: 'GET /api/v1/instance/missions/{organisationId}/sante',
    etatPublie: 'GET /api/instance/v1/etat-publie/{organisationId}', // lue chez la partie A
  },

  objetsDeReprise: [],

  domainesEchange: [],
} as const;
