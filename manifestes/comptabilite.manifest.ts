// Manifeste du module `comptabilite` — comptabilité générale (format du contrat de module, clause C1, amendée le
// 2026-11-10, le 2026-11-11 et le 2026-11-12).
// Source : prospera-stories, `manifestes/comptabilite.manifest.ts` (STORY-958, 2026-11-17). Le service en garde une
// copie à l'octet dans `src/module.manifest.ts` ; `src/module.manifest.spec.ts` la vérifie.
// Références : epics-comptabilite-2026-08-27.md (EPIC-111 → 120, Q1 → Q4) ; PLAN-4-SESSIONS-LOT-3-2026-11-17.md §3
//              (D-L3-4) ; STORY-422 (référentiel du dossier) ; spine du moteur AD-17, AD-24 (état publié) ;
//              spine de l'IA commune AD-1, AD-5 (proposition, jamais décision).
//
// Hors manifeste, pour mémoire :
// - Code NEUF, sans numéro M (la liste `manifestes-a-produire.md` s'arrête avant la décision du PO du 2026-08-27 qui
//   sort la comptabilité des fondations différées). À ne pas confondre avec M22 `finance-transactions` (les
//   transactions et les ordres de paiement, hors février), qui ne passe aucune écriture de grand livre.
// - Service porteur : `prospera-comptabilite-service`, port de développement 3420 (D-958-1 : 3417 et 3418 sont à
//   l'IA commune, 3419 à `reseau-service`).
// - Données par DOSSIER et par EXERCICE (`dossierId`, `exerciceId` dans l'URL, résolus par `dossier-service` avec le
//   jeton du membre : hors portée = 404). dossier-service est du socle, pas un module : il n'entre pas dans `depends`.
// - Q1 (D-L3-4) : un exercice est tenu aux cahiers (balance) OU au journal (ce module), jamais les deux (STORY-959).
// - Q2 (D-L3-4) : le brouillard est validé avant toute balance publiée (STORY-964, 967).
// - Q3 (D-L3-4) : la piste d'audit distingue « proposé par la machine » de « choisi par l'utilisateur » dès le socle
//   (`provenance` de chaque entrée, STORY-958). C11 : les capacités d'IA (EPIC-117, 118) viennent de
//   `prospera-ia-service` ; STORY-1279 (D, lot 9) déclare `comptabilite/imputation@1`, STORY-1280 `comptabilite/lettrage@1`
//   et STORY-1271 (B) `piece/lecture@1` ; STORY-1252 et 1253 (B) y ajoutent deux capacités de portée `ORGANISATION` ;
//   STORY-1273 (B) y ajoute `dossier/sante@1` (le score de santé du dossier client, portée `DOSSIER`) (`ia`, plus bas).
// - Droits (C7) : DÉCLARÉS et ATTRIBUÉS depuis STORY-971 (auth-service, catalogue de tenant, hors du jeton) : le
//   rôle `CAB_ASSOCIE` reçoit les neuf, `CAB_COLLABORATEUR` six (ni `exercice:ouvrir`, ni `journal:administrer`, ni
//   `exercice:cloturer`). Le service les lit par `GET /moi/droits` (`droits ∪ droitsHorsJeton`), jamais dans le jeton.
//   Toute route qui écrit déclare le sien (`comptabilite:exercice:ouvrir` pour ouvrir un exercice,
//   `comptabilite:ecriture:saisir` pour saisir, corriger ou abandonner un brouillard depuis STORY-962 et 964,
//   `comptabilite:ecriture:valider` pour valider et contre-passer depuis STORY-964, et pour publier la balance depuis
//   STORY-967), sinon elle est fermée. La vérification de la piste chaînée exige `comptabilite:piste:consulter`
//   (STORY-964), le grand livre et les balances publiées `comptabilite:dossier:consulter` (STORY-966, 967). Pas de
//   séparation des pouvoirs au niveau de l'acteur (D-964-7) : la piste dit qui a saisi, qui a validé, qui a publié.
//   Créer un tiers exige `comptabilite:tiers:administrer` ; les lectures des tiers, des collectifs, des auxiliaires et
//   de la balance âgée exigent `comptabilite:dossier:consulter` (STORY-968, aucun droit neuf). Lettrer, délettrer et
//   demander des propositions de lettrage exigent `comptabilite:lettrage:realiser` ; lire les lettrages et les lignes
//   à lettrer, `comptabilite:dossier:consulter` (STORY-969, aucun droit neuf). Clore et rouvrir un exercice exigent
//   `comptabilite:exercice:cloturer` (à `CAB_ASSOCIE` seul) ; lire l'état de clôture et la centralisation,
//   `comptabilite:dossier:consulter` (STORY-970, aucun droit neuf).
// - Plan comptable PROPRE du cabinet (STORY-1094) : le cabinet définit SES comptes (subdivisions d'une racine du plan
//   publié : `521100` sous `521`, jamais un compte sans racine) et SES journaux (`ACHATS`, `VENTES`, `TRESORERIE`, `OD`),
//   au niveau de l'organisation (`/api/v1/cabinet/plan-comptable/...`) ; ils sont proposés dans tous les dossiers dont le
//   référentiel porte leur racine (`GET .../exercices/{exerciceId}/plan-comptable`). Lecture : tout membre. Écriture :
//   le seul `TENANT_ADMIN` (403 `TENANT_ADMIN_REQUIS`), sans droit de tenant neuf. Un compte ou un journal mouvementé se
//   désactive, il ne se supprime pas. Les écritures (brouillard, validation) refusent un compte inconnu, sans racine ou
//   désactivé (`COMPTE_INCONNU`, `COMPTE_SANS_RACINE`, `COMPTE_DESACTIVE`).
// - Plan comptable propre d'un DOSSIER (STORY-1095) : s'ajoute au modèle du cabinet (jamais copié) ; ordre de lecture
//   référentiel, cabinet, dossier (`origine`) ; un compte du modèle se MASQUE pour ce dossier seul (non mouvementé dans le
//   dossier). Écriture : le `TENANT_ADMIN` ou le responsable du dossier ; dossier archivé : 409 `DOSSIER_ARCHIVE`.
// - Grand livre (STORY-966) : calculé à la volée sur les seules écritures VALIDÉES (contre-passations comprises, jamais
//   un brouillard), lu dans un instantané MongoDB ; par compte et par période (bornes inclusives, dans l'exercice).
// - Balance (STORY-967) : dérivée du grand livre (mouvements hors à-nouveaux, soldes de clôture), équilibrée, refusée
//   tant qu'un brouillard reste dans la période (Q2) ; publiée au hub de balance sur `balance.submitted` (origine
//   `comptabilite`, `source: direct`, émetteur `comptabilite-service`, `checksum` du hub) par une outbox écrite dans
//   la transaction de la publication, avec son entrée de piste ; idempotente (même contenu : même version, même
//   `checksum`) ; le verdict du hub (`balance.created`, `balance.rejected`) est lu et porté par la publication.
// - Comptes de tiers (STORY-968) : la comptabilité POSSÈDE ses tiers (clients, fournisseurs, salariés), un registre par
//   DOSSIER (`tiers`, en ajout seul : un tiers cité par des lignes validées ne se modifie pas) ; une référence externe
//   facultative cite le même tiers dans un autre système (paiement, réseau), sans jamais l'appeler. Les comptes
//   COLLECTIFS sont déclarés par référentiel (`comptes-collectifs@1`, donnée du service : SN et SMT 401, 409, 411, 416,
//   419, 421, 422 ; CIMA 411, 414, 420, 425 ; SFD-BCEAO aucun) ; toute ligne d'écriture sur un collectif porte un tiers
//   de sa catégorie (champ facultatif `tiersId` de la ligne, refus 422 `TIERS_REQUIS` sinon) et une échéance figée.
//   L'auxiliaire et le collectif concordent par construction (ce sont les mêmes lignes) ; la balance publiée garde le
//   compte du plan (le collectif), jamais un compte auxiliaire. Balance âgée par tiers et par tranche d'ancienneté
//   (0-30, 31-60, 61-90, 91+ par défaut, paramétrables), à une date d'arrêté (l'horloge du service par défaut), sur
//   les lignes non lettrées (le lettrage de STORY-969).
// - Lettrage (STORY-969) : des lignes VALIDÉES d'un même compte de tiers (même collectif, même tiers, même devise),
//   équilibrées ; PARTIEL (une ligne garde son reste, jamais lettrée au-delà de son montant, même sous la concurrence :
//   verrou du compte de tiers dans la transaction) ; code AA, AB… unique par compte de tiers et par exercice, jamais
//   réutilisé. Il ne touche aucune écriture : collections `lettrages` et `delettrages` en ajout seul. Un écart de
//   règlement sous le seuil (`LETTRAGE_SEUIL_ECART`, 1 000 par défaut) se solde par une écriture d'écart née validée et
//   numérotée (journal des opérations diverses ; `comptes-d-ecart@1` : SN et SMT 658 et 758, CIMA 844 et 849). Le
//   lettrage automatique PROPOSE (référence, puis montant et date dans une fenêtre de 90 jours) ; un membre accepte
//   (`PROPOSE_PAR_LA_MACHINE`) ou modifie (`CHOISI_PAR_L_UTILISATEUR`), Q3. Le délettrage est tracé, refusé sur un
//   exercice clos ; une écriture lettrée se délettre avant d'être contre-passée. La balance âgée ne prend que le
//   non-lettré ; la balance publiée ne change pas (le lettrage n'affecte aucun solde).
// - Clôture (STORY-970) : l'exercice et sa clôture administrative restent chez dossier-service (`statut: CLOS`) ; la
//   clôture COMPTABLE est un état propre au module : le SCEAU de la chaîne de piste de l'exercice, posé avec l'entrée
//   `EXERCICE_CLOTURE`, levé par `EXERCICE_ROUVERT`. Préalables : aucun brouillard (Q2), balance équilibrée, chaînes de
//   piste intactes, aucun compte hors clôture avec un solde, et l'exercice SUIVANT ouvert au journal (OUVERT chez
//   dossier-service, contigu, même référentiel, journal des à-nouveaux). Dans une transaction : la balance définitive
//   publiée au hub (ou la même reprise), la centralisation par journal et par mois figée, et les À-NOUVEAUX dérivés du
//   grand livre passés dans le journal des à-nouveaux de l'exercice suivant, nés validés et numérotés (comptes de bilan
//   reportés ; collectifs par pièce non lettrée et par tiers ; comptes de gestion soldés dans le résultat à affecter,
//   `comptes-de-cloture@1` : SN et SMT 131 / 139, CIMA 88, SFD-BCEAO 59). Un exercice clôturé refuse toute écriture,
//   validation, contre-passation, lettrage, délettrage et publication (409 `EXERCICE_CLOS`) ; il se consulte. La
//   réouverture (motif obligatoire, tracée) contre-passe les à-nouveaux dans l'exercice suivant (refusée s'ils y sont
//   lettrés) ; la clôture suivante les régénère. Collections `clotures` et `reouvertures`, en ajout seul.
// - Inaltérabilité (STORY-964) : une écriture validée porte son numéro définitif, continu et sans trou par journal et
//   par exercice ; elle ne se modifie ni ne se supprime (409 `ECRITURE_VALIDEE_INALTERABLE`), elle se contre-passe. La
//   piste d'audit est chaînée par empreinte (SHA-256), une chaîne par exercice, et se vérifie par une route.
// - Pièce justificative (STORY-962) : chaque écriture cite un `pieceId` de `document-service`, vérifié dans le dossier
//   à la saisie (`GET /api/v1/dossiers/{dossierId}/pieces?pieceId=`, jeton du membre). document-service est du
//   socle, pas un module : il n'entre pas dans `depends`.
// - Liaison écriture ↔ pièce (STORY-338, FR-F54) : d'autres pièces se rattachent à une écriture, brouillard ou validée
//   (jamais réécrite : collection `liaisons_pieces`, en ajout seul), à toute l'écriture ou à certaines lignes : une pièce
//   du dossier (vérifiée comme à la saisie) ou une version du fonds d'archives de la GED (`GET /api/v1/ged/cabinet/pieces/
//   {pieceId}/versions/{version}`, jeton du membre : même dossier, CONSERVEE). Rattacher et retirer exigent
//   `comptabilite:ecriture:saisir` ; les lectures, `comptabilite:dossier:consulter` (aucun droit neuf). La justification
//   par compte et période ne lit que les validées ; un exercice qui n'est pas tenu au journal rend la granularité
//   « compte × période » (le rapprochement du fiscal retombe dessus sans échouer).
// - Clôture du MOIS (STORY-1147) : chaque exercice tenu au journal a ses périodes mensuelles (mois civils, bornés à
//   l'exercice), `OUVERTE` puis `CLOTUREE`, closes DANS L'ORDRE ; l'état « clos jusqu'au » vit sur la tête de la chaîne
//   de piste (comme le sceau de 970) et se relit dans la transaction de chaque acte qui date une écriture. Clore et
//   rouvrir exigent `comptabilite:periode:cloturer` (à `CAB_ASSOCIE` seul) ; rouvrir exige un motif et rouvre les mois
//   suivants ; tout s'écrit à la piste (`PERIODE_CLOTUREE`, `PERIODE_ROUVERTE`). Une écriture datée d'un mois clos est
//   refusée 422 `PERIODE_CLOSE` (saisie, correction, validation, contre-passation, écart de règlement, inscription d'une
//   facture) ; elle se reporte au premier jour ouvert d'un geste explicite (`dateDOrigine`, `reporter`), jamais en
//   silence. La clôture de l'exercice exige tous ses mois clos (`PERIODES_NON_CLOSES`). Collections
//   `clotures_de_periode` et `reouvertures_de_periode`, en ajout seul.
// - Contrôles avant de clore un MOIS (STORY-1148) : codes, gravités, règles et comptes déclarés par référentiel
//   (`controles-de-cloture@1`, une donnée versionnée). Bloquants : brouillard du mois, caisse ou monnaie électronique
//   créditrice un jour du mois, virements internes (585) non soldés. À expliquer, levés par un motif écrit à la piste
//   (`CONTROLE_LEVE`, lié à l'empreinte du constat) : compte d'attente, dettes sociales après la date de paiement, client
//   créditeur, fournisseur débiteur, banque sans état de rapprochement du mois, écart registre des immobilisations,
//   cohérence de la TVA (tolérance réglée par dossier). La clôture d'un mois refuse `CONTROLES_BLOQUANTS`, puis
//   `POINTS_A_EXPLIQUER`. Lire : `comptabilite:dossier:consulter` ; lever : `comptabilite:ecriture:valider` ; régler la
//   tolérance : `comptabilite:periode:cloturer` (aucun droit neuf). Collections `levees_de_controle` et
//   `reglages_des_controles`, en ajout seul.
// - Écritures des flux (STORY-1143) : chaque facture émise et chaque avoir de `prospera-ventes-service`
//   (`facturation.facture.emise@1`, `facturation.avoir.emis@1`) deviennent une écriture PROPOSÉE au brouillard du journal
//   des ventes (origine `FLUX`, fait source, jamais validée sans un humain), pour le dossier que porte le fait, s'il est
//   tenu au journal ; imputée par la table `imputation-des-flux@1` (nature → produit et TVA facturée), une ligne sans
//   compte reste `IMPUTATION_A_CHOISIR` et bloque la validation. Un mois clos la met en attente ; la reprise
//   (`comptabilite:ecriture:saisir`) la porte au premier jour ouvert d'un geste. Collection `faits_de_flux`.
//   STORY-1146 : l'inventaire du registre des immobilisations de `balance-service`
//   (`immobilisations.inventaire.publie@1`) propose ses écritures d'inventaire au journal des opérations diverses
//   (dotations à la clôture, pour le seul écart avec celles déjà en place ; dotation complémentaire, sortie et prix de
//   chaque cession, 81x et 82x par la table) ; le contrôle de clôture compare le registre au grand livre au mois de
//   clôture de l'exercice. STORY-1145 : la paie clôturée d'une période de `prospera-paie-service`
//   (`paie.periode.cloturee@1`) propose l'écriture de paie du mois au journal des opérations diverses (charges de
//   personnel par rubrique, cotisations par organisme, dettes ; comptes de la table) ; elle ne se valide que si ses
//   charges de personnel valent le coût employeur du livre (`PAIE_ECART_LIVRE`).
// - L'arrêté de caisse (STORY-1154, EPIC-273) : un compte de caisse (57) à une date, solde théorique du grand livre
//   (fin de journée, écritures validées), comptage par un total ou un billetage (table des coupures versionnée,
//   `arretes-de-caisse@1`), écart dit en une phrase ; signé par le caissier puis par un contrôleur distinct
//   (`PV_MEME_SIGNATAIRE`) ; à la seconde signature le procès-verbal est figé (PDF, SHA-256), un écart propose son
//   écriture au compte d'attente (471) au brouillard, et le PDF est rangé à la GED du dossier par la route de service
//   de `document-service` (sinon `A_RANGER`). Une décision motivée propose l'apurement. Plafonds de caisse du dossier
//   (facultatifs), contrôlés à la clôture du mois. Le solde d'un compte de trésorerie à une date. Saisir, signer,
//   ranger : `comptabilite:ecriture:saisir` ; décider : `comptabilite:ecriture:valider` ; plafonds :
//   `comptabilite:periode:cloturer`. Collections `arretes_de_caisse`, `parametres_de_caisse` (ajout seul).
// - Les portefeuilles de monnaie électronique (STORY-1155, EPIC-273) : un portefeuille déclaré (Mixx by Yas, Moov Money
//   ou un autre opérateur nommé ; numéro marchand ; titulaire : l'entreprise) ouvre un compte du dossier sous 552
//   (`5520<rang>`) et un journal du dossier de type `MONNAIE_ELECTRONIQUE` (`MM<rang>`) ; le numéro ne se modifie pas :
//   le portefeuille se ferme à solde nul et un autre s'ouvre, à la piste. `plans-de-journaux@1` SN version 2 (journal
//   `MM`) ; l'encaissement par mobile money va au portefeuille. Ouvrir : `comptabilite:ecriture:saisir` ; fermer :
//   `comptabilite:periode:cloturer`. Collection `portefeuilles`.
// - Le fichier des écritures (STORY-1158, EPIC-120) : l'export du journal général d'un exercice clôturé, des mois clos
//   ou d'un mois clos (CSV ou XLSX, format `prospera-fichier-des-ecritures` 1.0.0, le nôtre), gardé et retéléchargeable
//   à l'octet, avec son SHA-256, ses totaux et la tête de la piste ; l'export s'écrit à la piste (y compris sur un
//   exercice clôturé) et son entrée porte l'empreinte du fichier. La vérification de la piste rapproche chaque écriture
//   validée de son entrée (une écriture retirée se voit). Exporter et retélécharger : `comptabilite:ecritures:exporter`
//   (l'associé) ; lire les exports et la preuve : `comptabilite:piste:consulter`. Collection `fichiers_des_ecritures`.
// - Les régularisations de fin de période (STORY-1149, EPIC-272) : facture non parvenue, facture à établir, charge et
//   produit constatés d'avance (`regularisations@1`, SN et SMT), au brouillard du journal OD, `origine` REGULARISATION,
//   le calcul au prorata des jours gardé sur l'écriture ; le compte d'attente refusé. Leur validation crée la
//   contrepassation au brouillard du premier jour de la période suivante (l'exercice suivant au dernier mois). Une
//   facture non parvenue se rapproche de la facture reçue. Saisir : `comptabilite:ecriture:saisir` ; rapprocher :
//   `comptabilite:lettrage:realiser` ; lire : `comptabilite:dossier:consulter`. Collection
//   `rapprochements_de_regularisation`.
// - La dépréciation des créances clients par ancienneté (STORY-1150, EPIC-272) : le barème du cabinet (versions en
//   ajout seul, l'associé l'écrit ; sans version, le barème proposé de `depreciations-des-creances@1`, à valider par un
//   expert), le taux cas par cas d'un client en procédure ; le calcul par client sur la base hors taxe (la TVA lue sur
//   l'écriture de la facture), comparé à l'existant ; une à trois écritures proposées au brouillard OD (dotation,
//   reprise, reclassement en douteux), `origine` DEPRECIATION ; la créance perdue, motif et pièce exigés. Barème :
//   `comptabilite:periode:cloturer` ; proposer, procédure, perte : `comptabilite:ecriture:saisir` ; lire :
//   `comptabilite:dossier:consulter`. Collections `baremes_de_depreciation`, `procedures_de_clients`.
// - Les provisions pour risques et charges (STORY-1151, EPIC-272) : le registre des risques d'un dossier (versions en
//   ajout seul : nature, classement, description, pièce, montant estimé, probabilité, date, les trois conditions, la
//   fin), le calcul par risque (besoin, existant, dotation ou reprise de la seule différence ; passifs éventuels), la
//   revue de clôture (maintenue, ajustée, reprise ; à la piste) qui propose au brouillard OD la dotation et la reprise
//   (`provisions-pour-risques@1`), `origine` PROVISION ; la clôture de l'exercice exige la revue. Registre et revue :
//   `comptabilite:ecriture:saisir` ; lire : `comptabilite:dossier:consulter`. Collections `risques_et_charges`,
//   `revues_des_provisions`.
// - Les travaux d'inventaire (STORY-1152, EPIC-272) : les huit étapes de fin d'exercice dans l'ordre (régularisations,
//   amortissements, stocks, dépréciations, provisions, résultat avant impôt, impôt, résultat net), leur statut déclaré
//   (`A_FAIRE`, `FAIT`, `SANS_OBJET`) et prouvé par les écritures validées (`travaux-d-inventaire@1`) ; l'écriture
//   d'impôt du montant liquidé par balance-service (891 ou 895 / 441), `origine` IMPOT ; la clôture de l'exercice
//   refuse tant qu'une étape est à faire. Déclarer, proposer l'impôt : `comptabilite:ecriture:saisir` ; lire :
//   `comptabilite:dossier:consulter`. Collection `travaux_d_inventaire`.
// - Les anomalies du journal, par règles (STORY-1157, EPIC-118) : le catalogue versionné de dix règles
//   (`anomalies-du-journal@1`, codes, gravités, compte révélateur, source), publié par une route de lecture pour
//   l'écran et `assistant-service` ; les anomalies d'un mois, calculées sur les écritures validées sans rien écrire au
//   journal, et à la clôture du mois (version et nombre d'ouvertes à son entrée de piste) ; la levée motivée et la
//   remise à regarder, à la piste (`ANOMALIE_LEVEE`, `ANOMALIE_REMISE`). Lire : `comptabilite:dossier:consulter` ;
//   lever, remettre : `comptabilite:ecriture:valider`. Collection `levees_d_anomalie`.
// - Le reporting du mois en une page (STORY-1164, EPIC-276) : d'un mois CLOS, recalculé des écritures validées —
//   chiffres du mois et du cumul (SIG de la table de passage de bilan-service, copie épinglée), face au même mois de
//   N-1 s'il est clos ; trésorerie au dernier jour et à 30 et 60 jours ; délais clients et fournisseurs constatés ;
//   échéances fiscales du mois suivant (fiscal-service, au jeton du membre) ; mot du cabinet. L'envoi fige le PDF
//   (SHA-256), publie `comptabilite.reporting.envoye` et range le PDF à la GED. Lire : `comptabilite:dossier:consulter` ;
//   le mot : `comptabilite:ecriture:saisir` ; envoyer : `comptabilite:periode:cloturer`. Collections
//   `mots_du_reporting` (ajout seul) et `envois_de_reporting`. Corrigé par STORY-1318 : les noms de l'entreprise et du
//   cabinet (auth-service, au jeton du membre), les charges, l'aperçu avant l'envoi, l'envoi refusé sans dirigeant actif,
//   la remise de l'e-mail (`notification.reporting.remise@1`) à côté de l'envoi.
// - L'imputation proposée (STORY-1279, D, EPIC-117) : à une ligne à imputer d'une écriture du brouillard, un compte, une
//   TVA et un axe proposés, avec leur provenance — « Règle » (règle d'affectation, mémoire des choix) ou « IA »
//   (`comptabilite/imputation@1` de `prospera-ia-service`, au jeton du membre, jamais bloquante) et l'article cité.
//   Jamais validée seule : accepter ou modifier impute le compte par le geste unitaire du brouillard, l'écriture reste
//   au brouillard ; la décision humaine d'une proposition de l'IA publie `ia.proposition.decidee@1`. Demander et
//   décider : `comptabilite:ecriture:saisir` ; lire : `comptabilite:dossier:consulter`. Collection
//   `propositions_au_brouillard`.
// - Le lettrage proposé (STORY-1280, D, EPIC-117) : des rapprochements de lignes de tiers validées, proposés par les
//   règles du lettrage automatique (référence, montant et date) puis, là où elles n'ont rien trouvé, par l'IA
//   (`comptabilite/lettrage@1`, jamais bloquante) ; « prêt » ou « à relire » (écart à solder, lettrage partiel).
//   Jamais lettré seul : accepter lettre par le geste du lettrage (`PROPOSE_PAR_LA_MACHINE`), rejeter ne lettre rien ;
//   en lot, 25 prêts au plus. Demander et décider : `comptabilite:lettrage:realiser` ; lire :
//   `comptabilite:dossier:consulter`. Collection `lettrages_proposes`.

export const MANIFESTE_COMPTABILITE = {
  code: 'comptabilite',
  // 0.2.0 (2026-11-23, FE-148) : les huit routes de lecture du plan comptable propre (STORY-1094, 1095). Une version
  // publiée ne change pas (STORY-934) : la 0.1.0 semée sans elles reste ce qu'elle était.
  // 0.3.0 (2026-11-23, STORY-1097) : les deux routes de lecture des lots de factures (factures/lots, factures/lots/{lotId}).
  // 0.4.0 (2026-11-23, STORY-1098) : les trois routes de lecture de la mémoire des choix.
  // 0.5.0 (2026-11-24, STORY-1100) : le fait publié `comptabilite.facture.inscrite` (une facture d'un lot inscrite au
  // brouillard ; la GED de document-service en range une copie au fonds d'archives du client). Aucune route neuve.
  // 0.6.0 (2026-11-26, STORY-338) : la liaison écriture ↔ pièce justificative — trois routes de lecture (l'écriture → ses
  // pièces, la pièce → ses écritures, la justification par compte et période pour le rapprochement du fiscal) ; le fait
  // publié `comptabilite.facture.desinscrite` (le brouillard né d'une facture est abandonné, STORY-1124 de B).
  // 0.7.0 (2026-12-01, STORY-1147) : la clôture du mois — le droit `comptabilite:periode:cloturer`, la route de lecture
  // des périodes de l'exercice, les faits publiés `comptabilite.periode.cloturee` et `comptabilite.periode.rouverte`.
  // 0.8.0 (2026-12-01, STORY-1148) : la route de lecture des contrôles d'un mois avant de le clore. Aucun droit neuf,
  // aucun fait neuf.
  // 0.9.0 (2026-12-01, STORY-1143) : les faits consommés `facturation.facture.emise@1` et `facturation.avoir.emis@1`
  // (prospera-ventes-service : chaque facture émise et chaque avoir deviennent une écriture proposée au journal des
  // ventes) et la route de lecture des faits reçus pour un dossier. Aucun droit neuf, aucun fait publié neuf.
  // 0.10.0 (2026-12-01, STORY-1144) : les faits consommés `paiement.encaissement.affecte@1` et
  // `paiement.encaissement.annule` (prospera-paiement-service : chaque encaissement certain d'une facture devient une
  // écriture de trésorerie proposée, lettrable avec la facture ; un encaissement annulé retire le brouillard ou propose
  // sa contre-passation) et la route de lecture des mois mouvementés des comptes 52 d'un dossier (demande de C,
  // D-1105-11). Aucun droit neuf, aucun fait publié neuf.
  // 0.11.0 (2026-12-01, STORY-1146) : consomme immobilisations.inventaire.publie@1 (écritures d'inventaire proposées). Aucun droit neuf, aucun fait publié neuf.
  // 0.12.0 (2026-12-01, STORY-1154) : l'arrêté de caisse (comptage, billetage, deux signatures, procès-verbal figé et
  // rangé à la GED, écriture d'écart et décision), le solde d'un compte de trésorerie à une date, les plafonds de caisse
  // du dossier ; trois contrôles de clôture neufs (controles-de-cloture 1.1.0). Aucun droit neuf, aucun fait.
  // 0.13.0 (2026-12-01, STORY-1155) : les portefeuilles de monnaie électronique (ouvrir, fermer, lire), la nature de
  // journal MONNAIE_ELECTRONIQUE (plans-de-journaux SN version 2), imputation-des-flux SN version 4. Aucun droit neuf,
  // aucun fait.
  // 0.14.0 (2026-12-02, STORY-1158) : le fichier des écritures et sa preuve — le droit
  // `comptabilite:ecritures:exporter` (l'associé), cinq routes de lecture (les exports, un export, sa preuve, son
  // fichier, le format). La vérification de la piste rapproche les écritures validées. Aucun fait.
  // 0.15.0 (2026-12-02, STORY-1149) : les régularisations de fin de période et leur contrepassation — une route de
  // lecture (les régularisations d'un exercice). Aucun droit neuf, aucun fait.
  // 0.16.0 (2026-12-02, STORY-1150) : la dépréciation des créances clients par ancienneté — deux routes de lecture (le
  // barème du cabinet, le calcul par client). Aucun droit neuf, aucun fait.
  // 0.17.0 (2026-12-02, STORY-1151) : le registre des provisions pour risques et charges — deux routes de lecture (le
  // registre du dossier, le calcul et la revue d'un exercice). Aucun droit neuf, aucun fait.
  // 0.18.0 (2026-12-02, STORY-1173, D) : l'import d'écritures depuis un fichier d'échange, au brouillard — le droit
  // `comptabilite:ecritures:importer` (associé et collaborateur), quatre routes de lecture (le format, le modèle, les
  // imports, un import). Aucun fait.
  // 0.19.0 (2026-12-02, STORY-1152) : les travaux d'inventaire dans l'ordre — une route de lecture (l'état des huit
  // étapes d'un exercice). Aucun droit neuf, aucun fait.
  // 0.20.0 (2026-12-02, STORY-1157) : les anomalies du journal — deux routes de lecture (le catalogue des règles, les
  // anomalies d'un mois). Aucun droit neuf, aucun fait.
  // 0.21.0 (2026-12-06, STORY-1164) : le reporting du mois — trois routes de lecture (le reporting d'un mois clos,
  // l'historique des envois, le PDF figé), le fait publié `comptabilite.reporting.envoye` (v1). Aucun droit neuf.
  // 0.22.0 (2026-12-07, STORY-1145) : le fait consommé `paie.periode.cloturee@1` (prospera-paie-service : la paie
  // clôturée d'une période propose l'écriture de paie du mois au journal des opérations diverses). Aucun droit neuf,
  // aucune route neuve, aucun fait publié neuf.
  // 0.23.0 (2026-12-08, STORY-1203, D) : les règles d'affectation du cabinet et des dossiers — deux droits
  // (`comptabilite:regle:gerer` : les règles d'un dossier, associé et collaborateur ; `comptabilite:regle-cabinet:gerer` :
  // celles du cabinet, associé seul), quatre routes de lecture (les règles du cabinet, une règle du cabinet, les règles
  // d'un dossier, une règle d'un dossier). Aucun fait.
  // 0.24.0 (2026-12-09, STORY-1206, D) : les écritures récurrentes du dossier — deux routes de lecture (les modèles du
  // dossier, un modèle et ses propositions). Aucun droit neuf (gestes sous `comptabilite:ecriture:saisir`), aucun fait.
  // 0.25.0 (2026-12-16, STORY-1279, D) : l'imputation proposée au brouillard — une route de lecture (les propositions
  // d'un exercice), le fait publié `ia.proposition.decidee` (v1, contrat de prospera-ia-service : la décision humaine
  // d'une proposition de l'IA), la capacité `comptabilite/imputation@1` déclarée (C11). Aucun droit neuf (demander et
  // décider : `comptabilite:ecriture:saisir`).
  // 0.26.0 (2026-12-16, STORY-1280, D) : le lettrage proposé — une route de lecture (les propositions de lettrage d'un
  // exercice), la capacité `comptabilite/lettrage@1` déclarée (C11). Aucun droit neuf (demander et décider :
  // `comptabilite:lettrage:realiser`), aucun fait neuf (`ia.proposition.decidee` publié depuis 0.25.0).
  // 0.27.0 (2026-12-21, STORY-1271, B) : la lecture d'une pièce que l'OCR ne lit pas — la capacité `piece/lecture@1`
  // déclarée (C11), finalité `lecture-pieces`, appelée par `document-service` (D, STORY-1207). Aucune route neuve,
  // aucun droit neuf, aucun fait neuf (rien n'est écrit sans confirmation de l'utilisateur).
  // 0.28.0 (2026-12-21, STORY-1252 et 1253, B) : la clause C11 des deux capacités du portefeuille — `cabinet/tresorerie-13-semaines@1`
  // et `cabinet/impact-mesure@1`, de portée `ORGANISATION` (l'associé seul, `TENANT_ADMIN`). Des propositions, jamais opposables.
  // Aucune route neuve, aucun droit neuf, aucun fait neuf. Déclarées sur l'ordre de l'utilisateur du 21/12, sans attendre
  // que les modules appellent la capacité.
  // 0.29.0 (2026-12-22, STORY-1273, B) : la clause C11 du score de santé du dossier client — `dossier/sante@1` (FE-182, cabinet
  // seulement, portée `DOSSIER`), finalité `sante-dossier`. Une note expliquée à variables fermées, jamais bloquante, jamais
  // opposable. Aucune route neuve, aucun droit neuf, aucun fait neuf.
  // 0.30.0 (2026-12-22, demande « au » de A, FE-167, B) : ce qui manque au dossier — une route de lecture (les écritures
  // sans pièce, les versements non attribués au compte d'attente et les factures illisibles d'un mois). Aucun droit neuf,
  // aucun fait neuf.
  // 0.31.0 (2026-12-22, demande FE-161 de A, B) : la piste des travaux d'inventaire — une route de lecture (déclarations
  // des étapes, versions du barème, procédures, créances perdues, registre des risques, revues des provisions) ; le calcul
  // des dépréciations sert en plus les créances ouvertes de chaque client et la déclaration de sa procédure (additif).
  // Aucun droit neuf, aucun fait neuf.
  // 0.32.0 (2026-12-22, demande FE-163 de A, B) : trois routes de lecture — les anomalies des mois commencés d'un exercice,
  // l'aperçu du fichier des écritures avant l'export, les dernières entrées de la piste. Les phrases des anomalies nomment
  // le tiers et la devise (additif : `tiersNom`, `devise`) ; catalogue `anomalies-du-journal@1` 1.1.0. Aucun droit neuf,
  // aucun fait neuf.
  // 0.33.0 (2026-12-22, demande FE-162 de A, B) : une route de lecture — le relevé de l'opérateur d'un portefeuille (lu
  // chez balance-service au jeton du membre, `BALANCE_SERVICE_URL` facultative) ; une route d'écriture propose ses lignes
  // au brouillard (droit `comptabilite:ecriture:saisir`). Un manquant de caisse admet aussi 831 (`arretes-de-caisse@1`
  // 1.1.0). Aucun droit neuf, aucun fait neuf, aucune collection neuve.
  // 0.34.0 (2026-12-24, STORY-1318, demande FE-165 de A, B) : le reporting du mois corrigé pour le dirigeant — une route
  // de lecture (l'aperçu du PDF avant l'envoi) ; un fait consommé, `notification.reporting.remise@1` (la remise de l'e-mail,
  // gardée à côté de l'envoi). Champs ajoutés à la lecture du mois ; l'envoi est refusé sans dirigeant actif. Aucun droit
  // neuf, aucun fait publié neuf, aucune collection neuve.
  // 0.35.0 (2026-12-25, STORY-1355, D) : le fait publié `comptabilite.arrete-de-caisse.signe` (v1), un par signature d'un
  // arrêté de caisse. Aucun droit neuf, aucune route neuve.
  // 0.36.0 (2026-12-31, STORY-1437, poste 2) : cinq faits consommés, `dossier.exercice.*` (les écritures au
  // brouillard laissées dehors attendent l'exercice suivant), et une lecture, `GET …/exercices/dates/suites`. Aucun droit neuf.
  version: '0.36.0',

  // La comptabilité est une source : elle n'a besoin d'aucun autre module pour enregistrer. La balance qu'elle
  // publie (STORY-967) est ingérée par `balance` si `balance` est installé (origine `comptabilite` du hub, A-921).
  depends: [],

  enrichiPar: [],

  // Les familles de référentiel que la comptabilité tient : celles de `balance`. Le plan de comptes vient du paquet du
  // référentiel ; le plan de journaux est DÉCLARÉ PAR RÉFÉRENTIEL (STORY-961, D-961-1 : une donnée du service,
  // `plans-de-journaux@1`, tant qu'aucun paquet ne le porte), jamais codé en dur.
  referentielFamilies: [
    'syscohada-revise',
    'smt-togo',
    'sfd-bceao',
    'cima-assurances',
  ],

  // C7 : droits de tenant proposés (format `<module>:<objet>:<action>`, 40 caractères au plus).
  droits: [
    'comptabilite:dossier:consulter', // référentiel, journaux, écritures, grand livre, balance, tiers (lecture)
    'comptabilite:exercice:ouvrir', // ouvrir un exercice, choisir sa tenue (STORY-959)
    'comptabilite:journal:administrer', // ajouter un journal au plan déclaré (à venir : STORY-961 déclare le plan sans geste)
    'comptabilite:ecriture:saisir', // brouillard (STORY-962)
    'comptabilite:ecriture:valider', // brouillard → définitif, contre-passation (STORY-964)
    'comptabilite:tiers:administrer', // comptes de tiers auxiliaires (STORY-968)
    'comptabilite:lettrage:realiser', // lettrage et délettrage (STORY-969)
    'comptabilite:exercice:cloturer', // clôture, à-nouveaux, réouverture tracée (STORY-970, CAB_ASSOCIE seul)
    'comptabilite:piste:consulter', // piste d'audit et fichier des écritures (EPIC-120)
    'comptabilite:periode:cloturer', // clore et rouvrir un mois (STORY-1147, CAB_ASSOCIE seul)
    'comptabilite:ecritures:exporter', // exporter et retélécharger le fichier des écritures (STORY-1158, CAB_ASSOCIE seul)
    'comptabilite:ecritures:importer', // importer un fichier d'échange au brouillard (STORY-1173 de D, associé et collaborateur)
    'comptabilite:regle:gerer', // les règles d'affectation d'un dossier (STORY-1203 de D, associé et collaborateur)
    'comptabilite:regle-cabinet:gerer', // les règles d'affectation du cabinet (STORY-1203 de D, associé seul)
  ],

  // C5 : faits publiés et consommés.
  publie: [
    'balance.submitted', // STORY-967 : la balance dérivée du grand livre, origine `comptabilite`, `checksum` (outbox)
    'comptabilite.facture.inscrite', // STORY-1100 : une facture inscrite au brouillard, v1 (outbox), lue par la GED
    'comptabilite.facture.desinscrite', // STORY-338 (demande de B, 1124) : son brouillard abandonné, v1 (outbox), lu par la GED
    'comptabilite.periode.cloturee', // STORY-1147 : un mois clos, l'empreinte de sa balance au dernier jour, v1 (outbox)
    'comptabilite.periode.rouverte', // STORY-1147 : un mois rouvert, avec les mois suivants, v1 (outbox)
    'comptabilite.reporting.envoye', // STORY-1164 : le reporting d'un mois figé (PDF, SHA-256), son envoi demandé, v1 (outbox)
    'ia.proposition.decidee', // STORY-1279 : la décision humaine d'une proposition de l'IA, v1 (contrat de prospera-ia-service, outbox)
    'comptabilite.arrete-de-caisse.signe', // STORY-1355 : une signature posée sur un arrêté de caisse, v1 (outbox), lue par la notification
  ],
  consomme: [
    'etat-publie.changed.essai@1', // la garde (AD-24), dans l'espace d'essai
    'etat-publie.changed.reel@1', // la garde (AD-24), dans le réel
    'balance.created', // STORY-967 : le hub a ingéré une balance publiée (apparié par checksum et version)
    'balance.rejected', // STORY-967 : le hub a refusé une balance publiée (apparié par submittedEventId)
    'facturation.facture.emise@1', // STORY-1143 : une facture émise ⇒ une écriture proposée au journal des ventes
    'facturation.avoir.emis@1', // STORY-1143 : un avoir ⇒ l'écriture inverse, liée à la facture
    'paiement.encaissement.affecte@1', // STORY-1144 : un encaissement certain ⇒ une écriture de trésorerie proposée
    'paiement.encaissement.annule', // STORY-1144 : retire le brouillard, ou propose la contre-passation
    'immobilisations.inventaire.publie@1', // STORY-1146 : dotations et cessions du registre
    'paie.periode.cloturee@1', // STORY-1145 : la paie clôturée d'une période ⇒ l'écriture de paie proposée au journal OD
    'notification.reporting.remise@1', // STORY-1318 : ce que notification a fait de l'e-mail du reporting, gardé sur l'envoi
    'dossier.exercice.dates-corrigees@1', // STORY-1437 : les dates corrigées d'un exercice
    'dossier.exercice.supprime@1', // STORY-1437 : un exercice vide supprimé
    'dossier.exercice.ouvert@1', // STORY-1437 : les écritures en attente sont reprises, comme aux deux suivants
    'dossier.exercice.clos@1',
    'dossier.exercice.rouvert@1',
  ],

  profilCompose: 'comptabilite',

  // C13, point 1 : rien d'extérieur. Le référentiel vient du catalogue de l'espace, le dossier de dossier-service.
  prerequis: [],

  // C13, points 2 et 8 : servie depuis STORY-975, sous l'identité du moteur seule (`verification-installation@1`).
  // La mesure lit le référentiel ARRÊTÉ à l'ouverture au journal (plan de journaux, D-961-2), exercices clôturés
  // exclus (D-975-3).
  verifications: [
    {
      code: 'referentiel-resolu',
      route:
        'POST /api/v1/instance/comptabilite/{organisationId}/verifications/referentiel-resolu',
      critere:
        "Dossiers tenus au journal dont le référentiel de l'exercice ouvert se résout (SN, SMT, SFD-BCEAO ou CIMA) : tous 🟢 ; ≥ 1 REFERENTIEL_NON_DECIDE ou REFERENTIEL_INCONNU 🔴 avec leur nombre (aucune écriture n'y serait saisissable).",
    },
  ],

  // C9 : texte rendu par la partie A avant la désinstallation.
  avertissementDesinstallation:
    "Journaux, écritures validées, tiers, lettrages, clôtures, grand livre et piste d'audit restent enregistrés et lisibles ; aucune nouvelle écriture ne pourra être saisie et aucune balance ne sera plus dérivée du grand livre.",

  // C12 : format lisible par la version précédente pendant 7 jours.
  retourArriere: 'SANS_PERTE',
  migrer: 'POST /api/v1/instance/comptabilite/migrer', // à créer ; idempotent, appelé par l'agent sous verrou
  interrupteurs: [],

  // C2, C13 point 5 : routes autorisées en LECTURE_SEULE (sous /api/v1). Une comptabilité tenue reste lisible.
  routesLectureSeule: [
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/referentiel',
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/tenue', // STORY-959
    'GET /api/v1/dossiers/{dossierId}/exercices/dates/suites', // STORY-1437 : les écritures qui attendent un exercice
    'GET /api/v1/dossiers/{dossierId}/tenues', // STORY-959 : l'historique des tenues et des bascules
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/journaux', // STORY-961 : le plan de journaux
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/ecritures', // STORY-962 : les écritures de l'exercice
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/ecritures/{ecritureId}', // STORY-962 : une écriture
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/piste/verification', // STORY-964 : la piste chaînée
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/grand-livre', // STORY-966 : les comptes mouvementés
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/grand-livre/comptes/{compte}', // STORY-966 : un compte
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/balance/publications', // STORY-967 : les balances publiées
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/balance/publications/{version}', // STORY-967 : une balance
    'GET /api/v1/dossiers/{dossierId}/tiers', // STORY-968 : le registre des tiers du dossier
    'GET /api/v1/dossiers/{dossierId}/tiers/{tiersId}', // STORY-968 : un tiers
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/comptes-collectifs', // STORY-968 : les collectifs
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/comptes-collectifs/{racine}/auxiliaires', // STORY-968
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/tiers/balance-agee', // STORY-968 : la balance âgée
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/tiers/{tiersId}/grand-livre', // STORY-968 : un auxiliaire
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/tiers/{tiersId}/lignes-a-lettrer', // STORY-969
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/lettrages', // STORY-969 : les lettrages de l'exercice
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/lettrages/{lettrageId}', // STORY-969 : un lettrage
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/cloture', // STORY-970 : l'état de clôture, l'historique
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/centralisation', // STORY-970 : par journal et par mois
    'GET /api/v1/cabinet/plan-comptable/comptes', // STORY-1094 : les comptes propres du cabinet
    'GET /api/v1/cabinet/plan-comptable/journaux', // STORY-1094 : les journaux propres du cabinet
    'GET /api/v1/cabinet/plan-comptable/actes', // STORY-1094 : le journal d'audit du plan propre
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/plan-comptable', // STORY-1094 : le plan servi au dossier
    'GET /api/v1/dossiers/{dossierId}/plan-comptable/comptes', // STORY-1095 : les comptes propres du dossier
    'GET /api/v1/dossiers/{dossierId}/plan-comptable/journaux', // STORY-1095 : les journaux propres du dossier
    'GET /api/v1/dossiers/{dossierId}/plan-comptable/masques', // STORY-1095 : les comptes du modèle masqués au dossier
    'GET /api/v1/dossiers/{dossierId}/plan-comptable/actes', // STORY-1095 : le journal du dossier
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/factures/lots', // STORY-1097 : les lots de factures
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/factures/lots/{lotId}', // STORY-1097 : un lot et ses propositions
    'GET /api/v1/dossiers/{dossierId}/memoire-des-choix', // STORY-1098 : la mémoire des choix du dossier
    'GET /api/v1/cabinet/memoire-des-choix', // STORY-1098 : la mémoire des choix du cabinet
    'GET /api/v1/cabinet/memoire-des-choix/actes', // STORY-1098 : le journal des oublis
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/ecritures/{ecritureId}/pieces', // STORY-338 : ses pièces
    'GET /api/v1/dossiers/{dossierId}/pieces/{pieceId}/ecritures', // STORY-338 : les écritures qu'une pièce justifie
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/pieces/justification', // STORY-338 : par compte et période
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/periodes', // STORY-1147 : les mois de l'exercice, clos ou ouverts
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/periodes/{periode}/controles', // STORY-1148 : les contrôles d'un mois
    'GET /api/v1/dossiers/{dossierId}/flux', // STORY-1143 : les faits de vente reçus pour le dossier, et leur issue
    'GET /api/v1/dossiers/{dossierId}/comptes-de-banque/mois-mouvementes', // STORY-1144 (C, D-1105-11) : comptes 52 et leurs mois mouvementés
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/tresorerie/comptes/{compte}/solde', // STORY-1154 : solde de fin de journée
    'GET /api/v1/dossiers/{dossierId}/caisse/coupures', // STORY-1154 : la table des coupures (arretes-de-caisse@1)
    'GET /api/v1/dossiers/{dossierId}/parametres/caisse', // STORY-1154 : les plafonds de caisse du dossier
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/arretes', // STORY-1154 : les arrêtés de caisse
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/arretes/{arreteId}', // STORY-1154 : un arrêté
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/arretes/{arreteId}/proces-verbal', // STORY-1154 : le PDF figé
    'GET /api/v1/dossiers/{dossierId}/portefeuilles', // STORY-1155 : les portefeuilles de monnaie électronique
    'GET /api/v1/dossiers/{dossierId}/fichiers-des-ecritures/format', // STORY-1158 : le format du fichier des écritures
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/fichiers-des-ecritures', // STORY-1158 : les exports
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/fichiers-des-ecritures/{fichierId}', // STORY-1158 : un export
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/fichiers-des-ecritures/{fichierId}/contenu', // STORY-1158 : le fichier
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/fichiers-des-ecritures/{fichierId}/preuve', // STORY-1158 : la preuve
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/regularisations', // STORY-1149 : les régularisations, leur contrepassation
    'GET /api/v1/cabinet/depreciations/bareme', // STORY-1150 : le barème de dépréciation du cabinet
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/depreciations/creances', // STORY-1150 : le calcul par client
    'GET /api/v1/dossiers/{dossierId}/provisions', // STORY-1151 : le registre des risques et charges
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/provisions', // STORY-1151 : le calcul et la revue
    'GET /api/v1/dossiers/{dossierId}/imports/ecritures/format', // STORY-1173 : les deux formats d'import
    'GET /api/v1/dossiers/{dossierId}/imports/ecritures/modele', // STORY-1173 : le modèle du CSV documenté
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/imports/ecritures', // STORY-1173 : les imports
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/imports/ecritures/{importId}', // STORY-1173 : un import
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/travaux-inventaire', // STORY-1152 : les travaux dans l'ordre
    'GET /api/v1/dossiers/{dossierId}/anomalies/regles', // STORY-1157 : le catalogue des anomalies
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/periodes/{periode}/anomalies', // STORY-1157 : les anomalies d'un mois
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/reporting/mois/{periode}', // STORY-1164 : le reporting d'un mois clos
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/reporting/envois', // STORY-1164 : l'historique des envois
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/reporting/mois/{periode}/pdf', // STORY-1164 : le PDF figé
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/reporting/mois/{periode}/apercu', // STORY-1318 : l'aperçu, avant l'envoi
    'GET /api/v1/cabinet/regles-d-affectation', // STORY-1203 : les règles d'affectation du cabinet
    'GET /api/v1/cabinet/regles-d-affectation/{numero}', // STORY-1203 : une règle du cabinet et ses versions
    'GET /api/v1/dossiers/{dossierId}/regles-d-affectation', // STORY-1203 : les règles du dossier, et celles du cabinet
    'GET /api/v1/dossiers/{dossierId}/regles-d-affectation/{numero}', // STORY-1203 : une règle du dossier et ses versions
    'GET /api/v1/dossiers/{dossierId}/ecritures-recurrentes', // STORY-1206 : les modèles d'écritures récurrentes du dossier
    'GET /api/v1/dossiers/{dossierId}/ecritures-recurrentes/{modeleId}', // STORY-1206 : un modèle et ses propositions
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/imputations-proposees', // STORY-1279 : les propositions d'imputation
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/lettrages-proposes', // STORY-1280 : les propositions de lettrage
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/periodes/{periode}/manques', // demande « au » : ce qui manque au dossier
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/travaux-inventaire/piste', // FE-161 : la piste des travaux d'inventaire
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/anomalies', // FE-163 : les anomalies de l'exercice
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/fichiers-des-ecritures/apercu', // FE-163 : ce que portera l'export
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/piste', // FE-163 : les dernières entrées de la piste
    'GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/portefeuilles/{portefeuilleId}/releve', // FE-162 : le relevé de l'opérateur
  ],

  // C13, point 7 (chemins vus par le service). Servis depuis STORY-975, sous l'identité du moteur seule : `import`
  // sans objet (le jeu du cabinet n'a pas de part `comptabilite`, 422 OBJET_INCONNU) et `effacement` (espace d'essai,
  // fin d'essai : tout ce que le service tient de l'organisation). `export` et `sante` : à créer.
  routesInstance: {
    export: 'GET /api/v1/instance/comptabilite/{organisationId}/export',
    import: 'POST /api/v1/instance/comptabilite/{organisationId}/import',
    effacement:
      'POST /api/v1/instance/comptabilite/{organisationId}/effacement',
    sante: 'GET /api/v1/instance/comptabilite/{organisationId}/sante',
    etatPublie: 'GET /api/instance/v1/etat-publie/{organisationId}', // lue chez la partie A
  },

  // [À CONFIRMER] La reprise d'un grand livre (écritures d'un logiciel quitté) : pas avant EPIC-120. Un cabinet qui
  // reçoit un export Sage passe par l'Atelier de balance (epics-comptabilite, « ce que ce module ne fait pas »).
  objetsDeReprise: [],

  domainesEchange: [],

  // C11 (STORY-1279) : les capacités d'IA que la comptabilité demande à `prospera-ia-service` (secteur du module, AD-47).
  ia: {
    capacites: [
      'comptabilite/imputation@1', // STORY-1279 : compte, TVA et axe proposés à une ligne du brouillard
      'comptabilite/lettrage@1', // STORY-1280 : un rapprochement de lignes de tiers que les règles du lettrage n'ont pas fait
      'piece/lecture@1', // STORY-1271 : la lecture d'une pièce que l'OCR ne lit pas, appelée par document-service (D, 1207)
      // Portée `ORGANISATION` (le portefeuille entier, pas un dossier) : l'associé seul, `TENANT_ADMIN`.
      'cabinet/tresorerie-13-semaines@1', // STORY-1252 : la trésorerie à 13 semaines et les dossiers fragiles du portefeuille
      'cabinet/impact-mesure@1', // STORY-1253 : l'impact d'une mesure sur le portefeuille, courrier prêt à relire
      'dossier/sante@1', // STORY-1273 : le score de santé du dossier client, note expliquée (portée `DOSSIER`, écran FE-182)
    ],
    finalites: [
      'imputation',
      'lettrage',
      'lecture-pieces',
      'tresorerie-13-semaines',
      'impact-mesure',
      'sante-dossier',
    ],
  },
} as const;
