// Manifeste M39 — Les missions du cabinet : catalogue, lettre de mission, factures d'honoraires et encaissement (format du contrat de module,
// clause C1, amendée le 2026-11-10, le 2026-11-11 et le 2026-11-12).
// Source : prospera-stories, `manifestes/missions.manifest.ts` (STORY-1089, 2026-12-02 ; 0.2.0 : STORY-1090, 2026-12-02 ; 0.3.0 : STORY-1181
// de D, 2026-12-08, le temps passé ; 0.4.0 : STORY-1182 de D, 2026-12-08, la facture au temps passé ;
// 0.5.0 : STORY-1183 de D, 2026-12-08, la rentabilité ; 0.6.0 : STORY-1184 de D, 2026-12-08, les prospects ; 0.7.0 : STORY-1184 de D, partie 2, 2026-12-09, la proposition ; 0.8.0 : STORY-1240 de C, 2026-12-16, les missions clés en main et le compteur ; 0.9.0 : STORY-1285 de C, 2026-12-17, la lettre adaptée pour un client ; 0.10.0 : STORY-1286 de C, 2026-12-18, le modèle de base 2027.1 à variantes par famille de mission ; 0.11.0 : STORY-1272 de B, 2026-12-22, la clause C11 de la rédaction sourcée ; 0.12.0 : C, 2026-12-24, l'état du SMS et du courriel du cabinet ; 0.13.0 : STORY-1386, 2026-12-25, l'exemplaire signé part de la lettre envoyée ; 0.14.0 : STORY-1445, 2026-12-29, les brouillons relus d'un dossier ; 0.15.0 : STORY-1449, 2026-12-29, ce qui reste ouvert avant d'archiver un dossier ; 0.16.0 : STORY-1480, 2026-12-31, l'avis d'une relecture annulée). Le service porteur en garde une
// copie à l'octet dans `src/vendor/manifestes/missions.manifest.ts`, gardée par son empreinte (`ORIGINE.json`).
// Références : prds/prd-services-cabinet-2026-11-18/prd.md (FR-12, FR-13, FR-18, §2.3, NFR-1 → NFR-5, D-SC-7, D-SC-8,
//              D-SC-9) ; epics-services-cabinet-2026-11-18.md (EPIC-268, lot M1 : STORY-1089, 1090, FE-144, AP-52) ;
//              spine du moteur AD-17, AD-24 (état publié) ; stories/STORY-1089.md (D-1089-1 → 26) ;
//              stories/STORY-1090.md (D-1090-1 → 18 : FR-14, FR-15) ; stories/STORY-1181.md (D-1181-1 → 13, EPIC-279, FE-173) ;
//              stories/STORY-1182.md (D-1182-1 → 10, EPIC-279, FE-174) ;
//              stories/STORY-1183.md (D-1183-1 → 12, EPIC-279, FE-174) ;
//              stories/STORY-1184.md (D-1184-1 → 21, EPIC-279, FE-175) ;
//              stories/STORY-1240.md (D-1240-1 → 10, EPIC-286, P5, FE-144) ;
//              stories/STORY-1285.md (D-1285-1 → 26, EPIC-268, P5, FE-144 amendée) ;
//              stories/STORY-1286.md (D-1286-1 → 26, EPIC-268, P5, FE-144 amendée, AP-52) ;
//              stories/STORY-1445.md (FE-190).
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
//   (2026.1, AP-52 ; « Aucun modèle de l'Ordre n'a été trouvé », Q-SC-2) ; figée à l'envoi (octets et SHA-256). La
//   signer ne la réimprime pas : l'exemplaire signé, figé à son tour, est fait des octets de la lettre envoyée, intacts,
//   puis d'une page d'acceptation (STORY-1386). Une lettre figée ne se réécrit jamais.
// - La signature (FR-13, D-SC-9) : dépôt du scan (PDF, JPEG ou PNG, 10 Mo au plus), ou lien d'acceptation sans compte
//   (`/api/v1/cabinet/acceptation/{jeton}`, route PUBLIQUE, hors garde de module) : signataire déclaré, code à six
//   chiffres par SMS, usage unique, expiration à 7 jours, annulable, trois codes faux puis blocage. Refus nommés :
//   `LIEN_INCONNU`, `LIEN_EXPIRE`, `LIEN_ANNULE`, `LIEN_DEJA_UTILISE`, `LIEN_BLOQUE`, `CODE_FAUX`, `CODE_EXPIRE`.
//   Par scan comme par lien, si la lettre envoyée est absente ou différente de son empreinte, rien n'est signé : 409
//   `LETTRE_ENVOYEE_ILLISIBLE`.
// - Droits (C7) : déclarés ici, attribués dans `auth-service` (catalogue de tenant, HORS du jeton) : `CAB_ASSOCIE` (et
//   `TENANT_ADMIN`) les quatre ; `CAB_COLLABORATEUR` (et `TENANT_USER`) consulter et préparer (FE-144 : le
//   collaborateur prépare, l'associé envoie et dépose la signature). Le service les lit par `GET /moi/droits`
//   (`droits ∪ droitsHorsJeton`), jamais dans le jeton. Factures (STORY-1090) : `CAB_COLLABORATEUR` (et `TENANT_USER`)
//   prépare les brouillons ; seuls `CAB_ASSOCIE` (et `TENANT_ADMIN`) émettent, font l'avoir et saisissent le paiement.
//   Temps passé (STORY-1181) : tout membre (`CAB_ASSOCIE`, `CAB_COLLABORATEUR`, `TENANT_ADMIN`, `TENANT_USER`) note son
//   temps ; seuls `CAB_ASSOCIE` (et `TENANT_ADMIN`) voient l'équipe et valident les semaines.
// - Temps passé (STORY-1181 de D, EPIC-279 ; dossier `temps` sous la garde de `missions`, D-1181-1) : sur une mission
//   SIGNEE d'un dossier du portefeuille, ou « interne » (la vie du cabinet) ; chrono tenu par le serveur ; semaine
//   envoyée par le membre à partir du vendredi, validée par l'associé puis verrouillée ; budget d'heures de la mission
//   (STORY-1226) consommé et restant. Aucun fait publié (D-1181-11).
// - Facture au temps passé (STORY-1182 de D, sous-dossier `temps/facturation`) : le temps VALIDÉ d'un mois, d'une mission
//   dont le temps se facture (indicateur de l'associé, non par défaut), devient un BROUILLON de facture d'honoraires de
//   la série unique `HON-` (une ligne par collaborateur : heures × taux facturé = HT) ; un temps n'entre que dans une
//   facture (un brouillon supprimé le libère, une facture émise jamais). Taux horaires (facturé, coût) et missions
//   facturables : `missions:catalogue:gerer` ; à facturer et facturer : `missions:facture:emettre`. Aucun droit neuf,
//   aucun fait publié (D-1182-2, D-1182-10).
// - Rentabilité (STORY-1183 de D, dossier `rentabilite` sous la garde de `missions`) : sur une période de mois, facturé
//   (HT émis − avoirs), encaissé HT, temps valorisé au coût de l'heure de chaque collaborateur, marge, par dossier et
//   mission, par collaborateur (part des honoraires au prorata de la valeur des heures au taux facturé) et par mois.
//   Lecture seule, réservée à `missions:catalogue:gerer` (le coût d'un collaborateur). Aucun droit neuf, aucun fait
//   publié (D-1183-2).
// - Prospects (STORY-1184 de D, dossier `prospects` sous la garde de `missions`) : le prospect, son origine, son étape
//   (à contacter, rendez-vous, proposition, gagné, perdu), sa prochaine action datée ; « gagné » = lettre de mission
//   signée et dossier client ouvert chez dossier-service (`POST /api/v1/dossiers`, jeton de l'associé). Tout membre
//   (`CAB_ASSOCIE`, `CAB_COLLABORATEUR`, `TENANT_ADMIN`, `TENANT_USER`) gère SES prospects (`missions:prospect:gerer`) ;
//   `CAB_ASSOCIE` (et `TENANT_ADMIN`) voit et gère tous ceux du cabinet et ouvre le dossier
//   (`missions:prospect:superviser`). Aucun fait `prospect.*` (D-1184-11). Partie 2 (0.7.0) : la proposition EST la
//   mission de 1089 du prospect (portée prospect, D-1089-29 → 34), composée, envoyée et signée sous
//   `/api/v1/cabinet/prospects/{prospectId}/proposition…` avec les droits de la mission (`preparer`, `envoyer`,
//   `consulter`) dans la portée du prospect ; « gagné » rattache la mission signée au dossier ouvert
//   (`missions.mission.signee@1` part alors, déjà publié par le module) ; une lecture de plus (la lettre). Aucun droit neuf.
// - Factures (FR-14, STORY-1090) : numéro `HON-AAAA-NNNNNN` attribué à l'émission, série par cabinet et par année, sans
//   trou ; avoirs `AVO-AAAA-NNNNNN` qui citent leur facture ; une facture émise ne se modifie ni ne se supprime (409
//   `FACTURE_EMISE_IMMUABLE`) ; PDF figé à l'émission (SHA-256). Un avoir au-delà du reste dû laisse un crédit du client,
//   gardé par ce service et imputé sur sa facture suivante.
// - Encaissement (FR-15, SM-1) : chaque facture émise devient une créance de `paiement-service` par le fait
//   `missions.facture.emise@1` (créancier : l'organisation du cabinet ; source `HONORAIRE`, moduleAppelant `MISSIONS`) ;
//   le lien de paiement n'est proposé que sur un compte d'encaissement DU cabinet (lu chez paiement avec le jeton du
//   membre : aucun compte de Money Vibes n'y figure) ; sinon, saisie manuelle seule.
// - Missions clés en main (STORY-1240, P5 ; 0.8.0) : sept missions que Prospera propose au catalogue du cabinet (une
//   lecture, une adoption qui crée les prestations du cabinet, marquées) ; le prix conseillé est vide tant que le PO ne
//   le fixe (D-L9-5). Le compteur « honoraires facturés grâce à Prospera » LIT les factures d'honoraires émises du mois
//   dont une ligne reprend une prestation marquée, nettes d'avoirs : rien d'automatique côté facture. Une lecture de
//   plus pour chacun, une écriture (`missions:catalogue:gerer`). Aucun droit neuf, aucun fait publié (D-1240-9).
// - Lettre adaptée pour un client (STORY-1285, P5 ; 0.9.0) : au-dessus du modèle du cabinet, la mission d'un dossier porte ses
//   adaptations (clause réécrite, retirée si facultative, ajoutée ; retour au modèle), tracées (qui, quand, motif, origine
//   humaine ou assistant avec sources), figées avec la lettre ; le modèle du cabinet n'est jamais modifié ; aucune marque
//   dans le PDF. Segment verrouillé (422 `LETTRE_PIED_VERROUILLE`), clause obligatoire jamais retirable (motif de 10 à 300
//   caractères pour la réécrire, 422 `LETTRE_MOTIF_REQUIS`), clause réservée à une famille de client (422
//   `LETTRE_CLAUSE_NON_APPLICABLE`). À l'avenant, les adaptations précédentes sont proposées, une confirmation par clause.
//   Sept routes d'écriture sous `…/missions/{missionId}/lettre` (droit `missions:mission:preparer`), une lecture de plus.
//   Aucun droit neuf, aucun fait publié.
// - Modèle de base 2027.1 à variantes par famille de mission (STORY-1286, P5 ; 0.10.0) : une prestation du catalogue porte une
//   `famille` (`TENUE_PRESENTATION`, `SOCIAL`, `FISCAL`, `CONSEIL`), copiée sur les lignes de la mission ; une clause du modèle
//   porte un texte commun, des `variantes{ famille → morceaux }`, ou les deux, et la lettre prend celles des familles de la
//   mission (422 `LETTRE_AUCUNE_FAMILLE` sans famille quand une clause n'existe que par ses variantes). Le segment verrouillé
//   d'une variante se protège comme celui du texte commun ; la console déclare `oblig` (annexes A et B obligatoires, non
//   retirables) et peut reformuler le pied, qui reste verrouillé. Informations neuves (inscription du cabinet, référentiel,
//   date de la lettre, préavis, mandat du registre des donateurs, répartition de l'annexe B…) ; clause `mandat-registre-donateurs`
//   réservée aux EBNL, dont la référence est exigée à l'envoi (422 `LETTRE_VARIABLE_MANQUANTE`). Champs de plus au corps
//   d'une mission (`mandat`, `preavisMois`), aux réglages (`identite.inscription`), au catalogue (`famille`) et à la forme
//   d'une clause (`variantes`, `oblig`). Aucune route neuve, aucun droit neuf, aucun fait publié.
// - C11 (STORY-1272, B) : une capacité d'IA de `prospera-ia-service` (clause `ia`, plus bas), une PROPOSITION, jamais appliquée
//   seule : la rédaction sourcée (`cabinet/redaction-sourcee@1`, portée `DOSSIER` : lettre de mission, courrier au client,
//   note à l'OTR, relance d'honoraires), rejouée contre la règle commune du module (`verifierModeleDuCabinet`, segment verrouillé,
//   `LETTRE_VARIABLE_MANQUANTE`). Le reste du module reste déterministe.
// - Brouillons relus d'un dossier (STORY-1445 ; 0.14.0) : le texte qu'une personne a relu phrase par phrase, avec ses sources
//   déclarées, rangé, remplacé à la version lue (409 `BROUILLON_MODIFIE_ENTRE_TEMPS`) ou retiré (le texte s'efface, il reste qui
//   et quand) ; une phrase sans source que personne n'a relue est refusée (422 `BROUILLON_PHRASE_SANS_SOURCE`) ; 100 au plus par
//   dossier. Trois écritures sous `missions:mission:preparer`, deux lectures. Aucun envoi, aucun droit neuf, aucun fait publié.
// - Ce qui reste ouvert sur un dossier, avant de l'archiver (STORY-1449 ; 0.15.0) : chronos en marche, lettres envoyées et pas encore
//   signées, factures à payer. Sans `missions:temps:valider`, les chronos des autres ne sont pas lus et la réponse le dit
//   (`nonVisibles`). Une lecture ; un avertissement, jamais un blocage.
// - Relecture du modèle de lettre annulée (STORY-1480 ; 0.16.0) : quand Money Vibes annule une relecture notée par erreur
//   (STORY-1358), chaque cabinet qui a envoyé une lettre de cette version pendant qu'elle était affichée donne UN fait,
//   `missions.lettre.relecture-annulee@1` ; notification prévient ses associés dans leur cloche. Il ne nomme que ses clients ;
//   ni le motif, ni l'auteur de l'annulation. Aucune route, aucun droit neuf.
// - Montants entiers en FCFA (NFR-3), TVA par ligne arrondie au franc, demi supérieur (`(ht × taux + 50) div 100`).
// - Le catalogue ne connaît pas encore ce module (recopie par B) : tant qu'il ne publie aucun état pour `missions`, la
//   garde refuse tout (fermé, voulu).

export const MANIFESTE_MISSIONS = {
  code: 'missions',
  // 0.11.0 (2026-12-22, STORY-1272, B) : la clause C11 — `ia` déclare `cabinet/redaction-sourcee@1` (portée `DOSSIER`, proposition,
  // jamais appliquée seule). Aucune route, aucun droit, aucun fait neuf.
  // 0.12.0 (2026-12-24, C) : une lecture de plus, `GET /cabinet/canaux/{canal}` (`sms` ou `email`), sous `missions:mission:envoyer` :
  // le canal du cabinet peut-il remettre un message ? Aucun droit neuf, aucun fait neuf.
  // 0.13.0 (2026-12-25, STORY-1386) : l'exemplaire signé part de la lettre envoyée, et un refus de plus, 409
  // `LETTRE_ENVOYEE_ILLISIBLE`. Aucune route, aucun droit, aucun fait neuf.
  // 0.14.0 (2026-12-29, STORY-1445) : les brouillons relus d'un dossier, deux lectures de plus. Aucun droit neuf, aucun fait neuf.
  // 0.15.0 (2026-12-29, STORY-1449) : une lecture de plus, `GET /cabinet/dossiers/{dossierId}/reste-ouvert`, sous
  // `missions:mission:consulter`. Aucun droit neuf, aucun fait neuf.
  // 0.16.0 (2026-12-31, STORY-1480) : un fait publié de plus, `missions.lettre.relecture-annulee@1`. Aucune route, aucun droit neuf.
  version: '0.16.0',

  // C1 : aucune dépendance dure. dossier-service est du socle : il n'entre pas dans `depends`.
  depends: [],

  // C4 : sans `notification`, le lien d'acceptation est rendu au cabinet seul (à transmettre lui-même) et la demande du
  // code par SMS répond 503 `ENVOI_DU_CODE_INDISPONIBLE` : la signature par scan reste possible. Jamais bloquant.
  // `notification` joignable, mais SMS (ou courriel) du cabinet non réglé : la lettre ne part pas avec un lien (422
  // `SMS_DU_CABINET_NON_PRET`, `COURRIEL_DU_CABINET_NON_PRET`), et un code demandé répond 422 `CODE_NON_REMIS`.
  // Sans `paiement` (créance, comptes, lien) : les factures s'émettent et le paiement se saisit à la main ; la demande
  // d'un lien répond 409 `COMPTE_ENCAISSEMENT_ABSENT` ou 503 `LIEN_DE_PAIEMENT_INDISPONIBLE`. Jamais bloquant.
  enrichiPar: ['notification', 'paiement'],

  // Le modèle de lettre (`modele-lettre-mission`, AP-52) n'est pas encore un référentiel du catalogue : le service en
  // tient une copie datée et sourcée (2026.1), lue par un port que la console alimentera (D-1089-9).
  referentielFamilies: [],

  // C7 : droits de tenant (format `<module>:<objet>:<action>`, 40 caractères au plus).
  droits: [
    'missions:catalogue:gerer', // tenir le catalogue, les réglages de facturation et le modèle de lettre du cabinet
    'missions:mission:consulter', // lire le catalogue, les missions, les lettres et leurs versions
    'missions:mission:preparer', // composer une mission, modifier un brouillon, préparer un avenant
    'missions:mission:envoyer', // envoyer la lettre, gérer le lien, déposer la signature, terminer ou résilier
    'missions:facture:preparer', // composer, modifier, supprimer un brouillon de facture ; préparer les échéances
    'missions:facture:emettre', // émettre une facture (à l'unité ou en lot), faire un avoir
    'missions:paiement:saisir', // saisir un paiement reçu, demander un lien de paiement
    'missions:temps:saisir', // noter son temps, tenir son chrono et ses habitudes, envoyer ou rouvrir sa semaine
    'missions:temps:valider', // voir le temps de l'équipe, valider les semaines (verrou)
    'missions:prospect:gerer', // ajouter un prospect, lire et avancer les siens (rendez-vous, relance, perdu, reprise)
    'missions:prospect:superviser', // lire et avancer tous les prospects du cabinet, ouvrir le dossier d'un prospect
  ],

  // C5 : faits publiés et consommés.
  publie: [
    'missions.mission.signee@1', // la mission signée : une preuve de mandat DE PLUS au journal du dossier (FR-13)
    'missions.facture.emise@1', // la facture émise : paiement en ouvre la créance (source HONORAIRE, FR-15)
    'missions.avoir.emis@1', // l'avoir émis : paiement réduit la créance de la part imputée (le crédit reste ici)
    'missions.encaissement.saisi@1', // le paiement reçu à la main, réparti par facture : paiement l'enregistre
    'missions.lettre.relecture-annulee@1', // STORY-1480 : une relecture annoncée à tort : notification prévient les associés
  ],
  consomme: [
    'etat-publie.changed.essai@1', // la garde (AD-24), dans l'espace d'essai
    'etat-publie.changed.reel@1', // la garde (AD-24), dans le réel
    'dossier.created', // la portée du dossier
    'dossier.updated',
    'paiement.encaissement.affecte@1', // les paiements par lien (source HONORAIRE) : imputés sur la facture
  ],

  profilCompose: 'cabinet',

  prerequis: [],

  // C13, points 2 et 8 : aucune vérification propre au jour 1 (les données du module se créent après l'installation).
  verifications: [],

  avertissementDesinstallation:
    "Le catalogue, les missions, leurs lettres, les factures, les avoirs, les temps notés et les prospects restent enregistrés et lisibles ; aucune mission ne pourra plus être composée, envoyée ni signée, aucune facture émise, aucun temps noté, aucun prospect ajouté ni avancé, et les liens d'acceptation en cours ne s'ouvriront plus.",

  retourArriere: 'SANS_PERTE',
  migrer: 'POST /api/v1/instance/missions/migrer', // à créer
  interrupteurs: [],

  // C2, C13 point 5 : routes autorisées en LECTURE_SEULE (sous /api/v1).
  routesLectureSeule: [
    'GET /api/v1/cabinet/catalogue',
    'GET /api/v1/cabinet/catalogue/missions-cles-en-main',
    'GET /api/v1/cabinet/reglages-facturation',
    'GET /api/v1/cabinet/modele-lettre',
    'GET /api/v1/cabinet/modele-lettre/informations',
    'GET /api/v1/cabinet/canaux/{canal}',
    'GET /api/v1/cabinet/dossiers/{dossierId}/missions',
    'GET /api/v1/cabinet/dossiers/{dossierId}/missions/{missionId}',
    'GET /api/v1/cabinet/dossiers/{dossierId}/missions/{missionId}/lettre',
    'GET /api/v1/cabinet/dossiers/{dossierId}/missions/{missionId}/lettre/clauses',
    'GET /api/v1/cabinet/dossiers/{dossierId}/missions/{missionId}/scan',
    'GET /api/v1/cabinet/dossiers/{dossierId}/brouillons',
    'GET /api/v1/cabinet/dossiers/{dossierId}/brouillons/{brouillonId}',
    'GET /api/v1/cabinet/dossiers/{dossierId}/reste-ouvert',
    'GET /api/v1/cabinet/dossiers/{dossierId}/factures',
    'GET /api/v1/cabinet/dossiers/{dossierId}/factures/{factureId}',
    'GET /api/v1/cabinet/dossiers/{dossierId}/factures/{factureId}/pdf',
    'GET /api/v1/cabinet/dossiers/{dossierId}/avoirs/{avoirId}/pdf',
    'GET /api/v1/cabinet/factures',
    'GET /api/v1/cabinet/facturation/synthese',
    'GET /api/v1/cabinet/facturation/honoraires-prospera',
    'GET /api/v1/cabinet/reglages-facturation/comptes',
    'GET /api/v1/cabinet/temps',
    'GET /api/v1/cabinet/temps/habitudes',
    'GET /api/v1/cabinet/temps/equipe',
    'GET /api/v1/cabinet/dossiers/{dossierId}/missions/{missionId}/temps',
    'GET /api/v1/cabinet/temps/a-facturer',
    'GET /api/v1/cabinet/temps/taux',
    'GET /api/v1/cabinet/rentabilite',
    'GET /api/v1/cabinet/prospects',
    'GET /api/v1/cabinet/prospects/{prospectId}',
    'GET /api/v1/cabinet/prospects/{prospectId}/proposition/lettre',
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

  // C11 (STORY-1272) : la capacité d'IA que `missions` demande à `prospera-ia-service` (secteur `cabinet`, AD-47). Une proposition
  // (AD-1, AD-5), jamais appliquée seule : le modèle du cabinet, la lettre et les factures restent déterministes.
  ia: {
    capacites: [
      'cabinet/redaction-sourcee@1', // STORY-1272 : lettre de mission, courrier au client, note à l'OTR, relance d'honoraires
    ],
    finalites: ['redaction-sourcee'],
  },
} as const;
