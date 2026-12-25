// Manifeste M49 — Le dossier de financement bancaire (format du contrat de module, clause C1, amendée le 2026-11-10,
// le 2026-11-11 et le 2026-11-12).
// Source : prospera-stories, `manifestes/financement.manifest.ts` (STORY-1083, 2026-11-18). Le service porteur en
// garde une copie à l'octet dans `src/vendor/manifestes/financement.manifest.ts`, gardée par son empreinte.
// Références : prds/prd-services-cabinet-2026-11-18/prd.md (FR-1 → FR-6, FR-17, §2.3, NFR-1 → NFR-5, D-SC-1, D-SC-2,
//              D-SC-3) ; epics-services-cabinet-2026-11-18.md (EPIC-266, lots F1 et F2 : STORY-1083 → 1086,
//              FE-140 → 142, AP-50) ; spine du moteur AD-17, AD-24 (état publié).
//
// Hors manifeste, pour mémoire :
// - Module NEUF (M49 proposé par le PRD), porté par `bilan-service` (D-SC-1 : il a déjà les états, le prévisionnel
//   et l'analyse), dossier `src/modules/financement/`, derrière SA garde (refus `FINANCEMENT_NOT_ENTITLED`), comme
//   `consolidation` est un module à part dans le même service. Verticale : cabinet.
// - Le dossier de financement appartient à un dossier CLIENT du cabinet (`/dossiers/{dossierId}/financements`) :
//   portée du dossier (hors portée, et pour un collaborateur hors de son portefeuille : 404), piste d'audit du
//   dossier (`GET /dossiers/{dossierId}/bilan/audit`). dossier-service est du socle : il n'entre pas dans `depends`.
// - États (FR-1) : `BROUILLON` → `PRET` → `REMIS` → `ACCORDE` | `REFUSE` | `ABANDONNE` ; toute autre transition est
//   refusée (409 `TRANSITION_INTERDITE`). Depuis STORY-1107 (amendement 0.11.0), `REMIS`, `ACCORDE`, `REFUSE` et
//   `DECAISSE` (état neuf, STORY-1108) sont des EFFETS du suivi de chaque banque (409 `TRANSITION_PAR_BANQUE` à la main) ;
//   la remise à une banque exige la dernière version figée de CETTE banque à jour (`VERSION_FIGEE_ABSENTE`,
//   `VERSION_FIGEE_PERIMEE`).
//   `BROUILLON` → `PRET` exigera que rien de bloquant ne manque (FR-2, STORY-1085).
//   Un dossier `REMIS` ne se modifie plus : une correction ouvre la version n+1, la précédente reste lisible.
// - Droits (C7) : déclarés ici, attribués dans `auth-service` (catalogue de tenant, HORS du jeton, STORY-1083) :
//   `CAB_ASSOCIE` (et `TENANT_ADMIN`) les trois, `CAB_COLLABORATEUR` (et `TENANT_USER`) préparer et consulter (PRD
//   §2.3). Le service les lit par `GET /moi/droits` (`droits ∪ droitsHorsJeton`), jamais dans le jeton. Créer et
//   modifier un brouillon exigent `financement:dossier:preparer` ; toute transition, et la correction d'un dossier
//   remis, `financement:dossier:valider` ; toute lecture, `financement:dossier:consulter`.
// - Banque cible : code du référentiel `exigences-bancaires-uemoa` (console, AP-50) et version lue, gardée par le
//   dossier (NFR-8). La lecture du référentiel et la complétude viennent avec STORY-1085.
// - Emprunts et échéancier (FR-3, STORY-1084, amendement 0.2.0) : le prêt demandé et les dettes existantes se saisissent
//   dans un brouillon (`…/financements/{financementId}/emprunts`, droit `preparer`) ; l'échéancier est calculé au franc
//   (échéance et intérêts arrondis, écart sur la dernière). Le dossier retient un jeu d'hypothèses du prévisionnel
//   (FR-6) : ses emprunts y remplacent `empruntsNouveaux`, les remboursements et les intérêts, en mémoire (aucune
//   copie). Indicateurs de dette et plan de financement : `…/indicateurs` (droit `consulter`). Aucun droit neuf.
// - Le projet financé et les documents du dossier (STORY-1104, amendement 0.3.0) : pro forma (TTC, validité, pièce),
//   frais annexes, apport, montant demandé calculé (`…/projet`, droit `preparer` pour écrire) ; le prêt demandé proposé
//   d'office (`…/emprunts/depuis-projet`) ; un seul contrat de dépôt, d'aperçu et de téléchargement pour tout fichier du
//   parcours (`…/documents`, droits `preparer` et `consulter`). Aucun droit neuf, aucun fait.
// - Plusieurs banques par demande, la relation avec chacune, le profil de l'entreprise (STORY-1105, amendement 0.4.0) :
//   de 1 à 3 banques (`…/banques`, droit `preparer` pour écrire), la relation du client avec chacune (déduite des
//   comptes 52 quand la comptabilité la montre, sinon « nouveau client »), le profil `ETABLIE` ou `JEUNE` (déduit,
//   surchargeable avec un motif, figé au passage `PRET` ; `…/profil`). `banques[]` remplace `banque` (lu encore,
//   déprécié, pendant cette version). Aucun droit neuf, aucun fait.
// - Les garanties, leur décote et la couverture retenue (STORY-1106, amendement 0.5.0) : 20 garanties au plus, saisies
//   par le cabinet dans un brouillon (`…/garanties`, droit `preparer` pour écrire) ; la décote proposée selon le type
//   (table de repli tant que le référentiel `exigences-bancaires-uemoa` ne la porte pas), surchargeable ; la couverture
//   déclarée et la couverture retenue en pourcentage du montant demandé ; les types (`…/garanties/types`) et la
//   suggestion du matériel financé comme gage (`…/garanties/suggestions`), jamais ajoutée sans geste du cabinet. Le
//   champ texte `garanties` de 1083 se lit encore (`garantiesTexteHerite`) et ne s'écrit plus. Aucun droit neuf, aucun
//   fait.
// - La trésorerie mensuelle de la première année du projet (STORY-1110, amendement 0.6.0) : douze mois à partir du
//   mois d'acquisition, tirés du scénario retenu (`…/tresorerie-mensuelle`, droit `consulter`), le solde cumulé de
//   chaque décembre égal au franc à la trésorerie du plan de financement annuel (sinon 422, jamais servi) ; le plan en
//   Excel, document généré du dossier (`…/tresorerie-mensuelle/export`, droit `preparer`, brouillon seul), avec son
//   aperçu en tableau. Aucun droit neuf, aucun fait.
// - Les aides à la décision (STORY-1111, amendement 0.7.0) : les hypothèses suggérées depuis l'historique validé, chacune
//   avec sa source (`…/hypotheses/suggestions`) ; la projection créée depuis l'historique, un jeu du prévisionnel retenu
//   d'office (`…/projection/depuis-historique`, droit `preparer`) ; la crédibilité de chaque hypothèse face à
//   l'historique, des avertissements (`…/hypotheses/credibilite`) ; le montant soutenable (`…/montant-soutenable`) et
//   l'ajustement de la demande, réversible (`…/montant-soutenable/appliquer`, droit `preparer`) ; la simulation d'un
//   différé, qui n'écrit rien (`POST …/simulations/differe`, droit `consulter`) ; le scénario prudent, créé
//   (`…/projection/prudent`, droit `preparer`) ou désigné (`scenarioPrudent`), comparé au retenu
//   (`…/scenarios/comparaison`) ; le mot du repère de chaque indicateur de dette (`…/indicateurs`). Aucun droit neuf,
//   aucun fait.
// - Les documents générés du dossier (STORY-1109, amendement 0.8.0) : note de présentation, plan d'affaires, lettre
//   de demande et engagement de domiciliation (une par banque), lettre d'affirmation, décision des associés, remplis
//   avec les données du dossier, des blocs « à compléter » et deux brouillons par bloc tirés d'une table de modèles,
//   SANS IA (`…/documents-generes`, `…/documents-generes/{docId}`, droit `consulter` ; génération, saisie d'un bloc,
//   validation et rendu Word et PDF, droit `preparer`, brouillon seul) ; l'historique des versions
//   (`…/documents-generes/{docId}/historique`), la version modifiée redéposée par `…/documents` ; le questionnaire de la
//   jeune société (`…/questionnaire`) et l'identité de l'entreprise que bilan ne connaît pas (`…/identite-entreprise`).
//   Aucun droit neuf, aucun fait.
// - Ce que la banque exige, et ce qu'il manque (STORY-1085, amendement 0.9.0) : la version 1.0 « banque générique
//   UEMOA » du référentiel `exigences-bancaires-uemoa` est publiée par bilan comme une donnée datée, marquée « à relire
//   par une banque » (D-L8-3), lue par un port que la console (AP-50) alimentera ; chaque banque garde la version lue à
//   son ajout. Pour chaque banque : les exigences de son profil et de sa relation, fournies (pièce déposée ou reprise
//   du dossier client, document généré, exercice validé, emprunts, projection), manquantes (bloquantes ou non, avec
//   l'action), expirées, sans objet, déjà à la banque, fournies par la banque (`…/exigences`, droit `consulter`) ; le
//   sans objet saisi avec un motif (`…/exigences/{code}/sans-objet`, droit `preparer`) ; le message au client et la
//   demande enregistrée (`…/demandes-pieces/message`, `…/demandes-pieces`). `BROUILLON` → `PRET` refusé tant qu'une
//   exigence bloquante manque (409 `EXIGENCES_BANCAIRES_INCOMPLETES`). Aucun droit neuf, aucun fait.
// - Le dossier pour la banque, assemblé et figé, un par banque (STORY-1086, amendement 0.10.0) : pour chaque banque, un
//   PDF et un Excel rendus par bilan (synthèse d'une page, points forts et de vigilance tirés de règles, sans IA,
//   historique, analyse, prévisionnel, trésorerie mensuelle si exigée, plan de financement, échéancier, garanties, note
//   ou plan d'affaires, annexe « scénario prudent », pièces jointes de cette banque ; mention de responsabilité du
//   cabinet en pied de chaque page), rangés chez document-service (`…/banques/{banqueId}/dossier/generer`, droit
//   `preparer`, brouillon ou prêt) ; figer la génération relue (`…/dossier/figer`, droit `valider`) exige les exigences
//   bloquantes de la banque et aucun pro forma expiré ; une version figée garde ses octets, son empreinte SHA-256, ses
//   hypothèses et la version du référentiel, et passe « périmée » quand le dossier a changé depuis ; l'état, la
//   synthèse et les fichiers se lisent (`…/dossier`, `…/dossier/pdf`, `…/dossier/xlsx`, droit `consulter`). `PRET` →
//   `REMIS` exige une version figée à jour (409 `VERSION_FIGEE_ABSENTE`, `VERSION_FIGEE_PERIMEE`). Aucun droit neuf,
//   aucun fait.
// - Le suivi banque par banque (STORY-1107, amendement 0.11.0) : par banque, remise (date, interlocuteur), compléments
//   demandés puis fournis, passage en comité, réponse (accord, refus motivé, contre-proposition) avec l'offre détaillée ;
//   la comparaison des offres (coût total, coût pour 1 000 000 empruntés, la moins chère) ; le choix du client, qui range
//   les autres banques « non retenues » et fait passer le dossier `ACCORDE` en une écriture ; l'annulation du choix. Le
//   dossier passe `REMIS` à la première remise, `REFUSE` quand toutes les banques ont refusé. Écrire = `valider` (fournir
//   un complément : `preparer`) ; lire (`…/suivi`, `…/suivi/comparatif`) = `consulter`. Les montants lus des états du
//   Bilan (unités mineures) sont rendus en francs à la frontière du module. Aucun droit neuf, aucun fait.
// - Les conditions préalables et le décaissement (STORY-1108, amendement 0.12.0) : les conditions de l'offre retenue,
//   levées une à une avec leur pièce (rangée chez document-service, cible `CONDITION`) ou un motif ; le décaissement
//   (date, montant, première échéance calculée par l'échéancier de 1084) refusé tant qu'une condition reste ouverte
//   (409 `CONDITIONS_OUVERTES`), qui fait passer la banque et le dossier `DECAISSE` en une écriture ; le choix du client
//   ne s'annule plus dès qu'une condition est levée. Lever = `preparer` ; ajouter, rouvrir, décaisser = `valider` ; lire
//   (`…/suivi/{banqueId}/conditions`) = `consulter`. Aucun droit neuf, aucun fait.
// - Les banques connues (STORY-1105, D-1105-21 ; amendement 0.13.0) : le cabinet lit le code, le nom et le pays des banques
//   des exigences en vigueur (`…/banques/connues`), sans la banque générique. Lire = `consulter`. Aucun droit neuf,
//   aucun fait.
// - Les prêteurs du pays de l'emprunt (STORY-1378 ; amendement 0.14.0) : le cabinet lit les banques, établissements
//   financiers et microfinances d'un pays de l'UEMOA (`…/preteurs?pays=TG`), avec la source et la date de chaque liste
//   officielle. Lire = `consulter`. Aucun droit neuf, aucun fait.
// - Montants entiers en FCFA (NFR-3) ; aucune transmission à la banque (D-SC-2) : le cabinet remet le document figé.
// - Le catalogue ne connaît pas encore ce module (copie des manifestes en retard, STORY-977) : tant qu'il ne publie
//   aucun état pour `financement`, la garde refuse tout (fermé, voulu).

export const MANIFESTE_FINANCEMENT = {
  code: 'financement',
  version: '0.14.0',

  // C1 : bilan est une dépendance DURE. Le dossier de financement lit les états validés (historique), le prévisionnel
  // (scénario retenu, STORY-1084) et l'analyse (indicateurs) du module Bilan, dans le même service.
  depends: [
    {
      code: 'bilan',
      raison:
        "Le dossier présenté à la banque se construit sur les états validés, le prévisionnel et l'analyse du module Bilan.",
    },
  ],

  // C4 : `ged` (archives du client, EPIC-267) enrichira la liste des pièces ; sans lui, les pièces se lisent dans
  // document-service (socle), STORY-1085.
  enrichiPar: [],

  referentielFamilies: ['syscohada-revise'],

  // C7 : droits de tenant (format `<module>:<objet>:<action>`, 40 caractères au plus).
  droits: [
    'financement:dossier:preparer', // créer un dossier de financement, modifier un brouillon (STORY-1083)
    'financement:dossier:valider', // toute transition d'état (FR-1), correction d'un dossier remis (version n+1)
    'financement:dossier:consulter', // lire les dossiers de financement du client et leurs versions
  ],

  // C5 : faits publiés et consommés.
  publie: [],
  consomme: [
    'etat-publie.changed.essai@1', // la garde (AD-24), dans l'espace d'essai
    'etat-publie.changed.reel@1', // la garde (AD-24), dans le réel
  ],

  // Même service que `bilan` : même profil compose.
  profilCompose: 'bilan',

  prerequis: [],

  // C13, points 2 et 8 : aucune vérification propre au jour 1 (les données du module se créent après l'installation).
  verifications: [],

  avertissementDesinstallation:
    "Les dossiers de financement et leurs versions restent enregistrés et lisibles ; aucun dossier ne pourra plus être créé, modifié ni changer d'état.",

  retourArriere: 'SANS_PERTE',
  migrer: 'POST /api/v1/instance/financement/migrer', // à créer
  interrupteurs: [],

  // C2, C13 point 5 : routes autorisées en LECTURE_SEULE (sous /api/v1).
  routesLectureSeule: [
    'GET /api/v1/dossiers/{dossierId}/financements',
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}',
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/versions',
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/versions/{version}',
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/emprunts', // STORY-1084
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/indicateurs', // STORY-1084
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/projet', // STORY-1104
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/documents', // STORY-1104
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/documents/{documentId}/apercu', // STORY-1104
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/documents/{documentId}/fichier', // STORY-1104
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/banques', // STORY-1105
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/banques/connues', // STORY-1105 (D-1105-21)
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/preteurs', // STORY-1378
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/profil', // STORY-1105
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/garanties', // STORY-1106
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/garanties/types', // STORY-1106
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/garanties/suggestions', // STORY-1106
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/tresorerie-mensuelle', // STORY-1110
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/hypotheses/suggestions', // STORY-1111
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/hypotheses/credibilite', // STORY-1111
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/montant-soutenable', // STORY-1111
    'POST /api/v1/dossiers/{dossierId}/financements/{financementId}/simulations/differe', // STORY-1111 (n'écrit rien)
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/scenarios/comparaison', // STORY-1111
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/documents-generes', // STORY-1109
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/documents-generes/{docId}', // STORY-1109
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/documents-generes/{docId}/historique', // STORY-1109
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/questionnaire', // STORY-1109
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/identite-entreprise', // STORY-1109
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/exigences', // STORY-1085
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/demandes-pieces/message', // STORY-1085
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/banques/{banqueId}/dossier', // STORY-1086
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/banques/{banqueId}/dossier/pdf', // STORY-1086
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/banques/{banqueId}/dossier/xlsx', // STORY-1086
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/suivi', // STORY-1107
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/suivi/comparatif', // STORY-1107
    'GET /api/v1/dossiers/{dossierId}/financements/{financementId}/suivi/{banqueId}/conditions', // STORY-1108
  ],

  // C13, point 7 (chemins vus par le service). À créer : l'effacement de l'organisation passe aujourd'hui par celui de
  // `bilan` (`POST /api/v1/instance/bilan/{organisationId}/effacement`), qui efface aussi les collections du module.
  routesInstance: {
    export: 'GET /api/v1/instance/financement/{organisationId}/export',
    import: 'POST /api/v1/instance/financement/{organisationId}/import',
    effacement: 'POST /api/v1/instance/financement/{organisationId}/effacement',
    sante: 'GET /api/v1/instance/financement/{organisationId}/sante',
    etatPublie: 'GET /api/instance/v1/etat-publie/{organisationId}', // lue chez la partie A
  },

  objetsDeReprise: [],

  domainesEchange: [],
} as const;
