# Journal du groupe C

> Écrit par le groupe C seulement. Lot : `PLAN-4-SESSIONS-2026-11-14.md` §5 (l'assurance).

## État

### Lot 8 (lancé le 2026-12-01) — `PLAN-LOT-8-2026-11-27.md` §3

- **1110, `tresorerie-mensuelle.service.spec.ts` rouge une fois sous Node 24 (02/12) : classé « délai jest de 5 s dépassé sous charge », aucun changement.** Le test AC-5 (export Excel) ne se reproduit pas : 20 verts sous Node 25 sur `dev` (f342070), 1 passage vert du module `financement` entier sous Node 24 en Docker (40 suites sur 40). Mesuré : le test pèse 130 ms (export 82 ms, relecture 43 ms), 650 ms au premier usage d'exceljs ; le rouge est venu d'un passage où les 40 suites se disputaient le processeur (suite de 70 s). Pas de défaut du code ni d'ordre non déterministe ; test déjà léger, aucun délai augmenté. À rouvrir seulement si le rouge revient (relever alors le message exact). Verrou rendu.

- **1104 bis, test instable `reprise-des-fichiers.spec.ts` stabilisé (02/12, bilan PR 210, SHA f342070 sur `dev`).** Cause : le modèle en mémoire du spec triait par `localeCompare(…, { numeric: true })`, qui range `…9f` après `…a0` sur deux ObjectId consécutifs (≈ 4 % des paires) ; le « premier » document changeait, d'où un rouge une fois sur trois. Test seul corrigé (tri hexadécimal, rangs en nombres), code livré inchangé. Preuves : 50 verts sous Node 25, 10 verts sous Node 24 (Docker), module `financement` 39 suites sur 40 en Node 24 ; seul rouge : `tresorerie-mensuelle.service.spec.ts` (export Excel, suite lente de 70 s sous charge), à regarder à part. Verrou rendu, aucun conteneur `grp-c`.

- **Lancé par l'utilisateur le 01/12.** Session de groupe de C : **`moneyvibes-apps-d5`** (B = `moneyvibes-apps-39`, D =
  `moneyvibes-apps-d2`) ; une sous-session neuve par story. Même poste que B et D (`C:\Users\USER\…`), **verrou Docker
  partagé avec B et D** (`MoneyVibes_Apps\.verrou-docker`, `noclobber`, rendu par un `trap EXIT` dans un script
  autonome) ; piles `grp-c` seulement, descendues avec leurs volumes.
- **Ordre** (plan §3.1) : **1165 → 1166 → 1167 → 1168** (les demandes restées à placer ; 1165 et 1166 rendent vite
  `prospera-notification-service` à D) → 1104 → 1105 → 1106 → 1110 → 1111 → 1109 → 1085 → 1086 → 1107 → 1108 (le
  financement) → 1089 → 1090 (missions et honoraires) → 1091 → 1092 → 1170 (la paie) → 1208 → 1209 → 1210 → 1211 (le
  parrainage). Une story qui attend un autre groupe s'écrit « → X : … — ouverte » et C passe à la suivante.
- **Dépôts tenus au lot 8** (plan §1) : `prospera-fiscal-service` **en entier** (rendu par D le 01/12 ; seul le dossier
  `depots` revient à D pour STORY-1102, au geste de l'utilisateur) ; `bilan-service` **par dossier avec B** (C :
  `modules/financement`, le moteur du prévisionnel `modules/bilan/projection/`, les paquets de la zone franche ; B : la
  copie du plan de comptes, la part « résultat fiscal » du jeu d'états ; le reste = fichiers communs, D-L8-1) ;
  `prospera-notification-service` **prêté par D** pour 1165 et 1166 ; `prospera-cabinet-service` et
  `prospera-paie-service` **neufs** (C pose le socle, `main` et `dev`) ; dans `prospera-paiement-service` (à B), les
  dossiers `modules/parrainage` et `domain/parrainage`. Worktrees de C : `_wt-c-<court>` ; docs dans `_wt-c-stories`.
- **Fichiers `.env`** : aucun sur ce poste pour C ; les tests et les piles posent leurs variables eux-mêmes ; un secret
  manquant se dit dans le rapport de la story.
- **D-L8C-1 — Le paquet fiscal Togo** (décision de la session de groupe de C, 01/12) : son **contenu reste à C** (D-L7-3
  n'est pas révoqué), mais ses sources vivent dans `balance-service` (`scripts/referentiels/sources/`), **tenu par B au
  lot 8**. Une révision du paquet se fait dans une PR de balance annoncée comme fichier commun (« ⚠ Communs », rebasée
  juste avant la fusion), **avec l'accord de B par message avant de pousser**, puis nouvelle empreinte à B (recopie dans
  `dossier-service`) et à D. Préférer lire le paquet tel quel (D-L8-4 : la paie lit le bloc `cnss` ; manquant ⇒
  `422 REFERENTIEL_SOCIAL_INCOMPLET`).
1. ✅ **STORY-1165 DONE (01/12)** : notification **#93** (`7ae59eb`, `2e85382`, `45fb9e9` sur `dev` ; prêté par D,
   départ `749b3cd`), annonce #1096 avant le code. L'alerte d'échéance fiscale arrive au cabinet : consommateur neuf de
   `fiscal.obligation.alerte-echeance@1` (groupe `notification-echeances-fiscales`, `schemaVersion` 1, périmé après
   72 h) ; **cloche et e-mail** au `responsable` s'il est membre actif, sinon aux associés actifs (`TENANT_ADMIN`), par la
   porte interne (module appelant `notification-service`), clé `echeance-fiscale:<eventId>` ; deux modèles système
   `echeance-fiscale-a-preparer` et `echeance-fiscale-depassee` (sans lien ni montant). Node 24 : unitaires 292/292
   suites, 4 355 ; e2e 16/20 (les 4 rouges le sont à l'identique sur `749b3cd` : ticket à D) ; mutations 18/18 ; pile
   `grp-c` **30/30** (mailhog et cloche, rejeu muet, hors contrat et périmé écartés) ; verrou pris deux fois (00:49 →
   00:59, 00:59 → 01:05), rendu. D-1165-1 → 13 dans la fiche. **Sert la demande « → D (26/11, STORY-318) »** (servie par
   C dans le dépôt prêté). **D prévenu.** Suivante : **STORY-1166** (les cinq faits `ged.*`, même dépôt prêté).
2. ✅ **STORY-1166 DONE (01/12)** : notification **#94** (`63ebc71`, `ee1a931` sur `dev` ; départ `45fb9e9`), annonce
   #1102 avant le code. Les alertes de l'archiviste arrivent au cabinet : consommateur neuf des cinq faits `ged.*` de
   STORY-1123 (groupe `notification-alertes-archives`, un membre, chaque fait lu selon le contrat de son topic,
   `schemaVersion` 1, périmé après 72 h) ; **cloche et e-mail** aux destinataires de la GED encore membres actifs, sinon
   aux associés (`TENANT_ADMIN`), jamais à `par` d'une destruction ; clé `archives:<eventId>` ; onze modèles système
   `archives-*` (sans lien, montant ni identifiant interne). Node 24 : unitaires 296/296 suites, 4 666 ; e2e 16/20
   (identiques à `45fb9e9`) ; mutations 32/32 ; pile `grp-c` **36/36** ; verrou 01:38 → 01:55, rendu. D-1166-1 → 14
   dans la fiche. **Sert** « → D (26/11, STORY-1123) » de B, « → D (29/11, FE-143) » et le quota de « → D (30/11,
   AP-50 → AP-53) » de A (« Money Vibes prévenu » nommé, D-1166-11). **`prospera-notification-service` rendu à D** à
   `ee1a931` (Passations) ; B et D prévenus. Suivante : **STORY-1167** (`VALIDATION_CLIENT` avec `pieceGed`, fiscal).
3. ✅ **STORY-1167 DONE (01/12)** : fiscal **#100** (`9ab5245` sur `dev` ; départ `31dd81f`), annonce #1107 avant le code.
   La validation du client devient une pièce de la GED : `fiscal.depot.piece-archivee` v1 émet **`VALIDATION_CLIENT`**
   (`pieceGed { pieceId, version, sha256 }`, sans `piece`) **au dépôt** `A_DEPOSER → DEPOSEE`, dans la transaction de
   l'état et de la version scellée (D-1167-1 : une pièce par `(obligation, numero)`, la clé de la GED ; à la
   consignation, ni `depotId` ni « la dernière fait foi ») ; `depotId` = le dépôt engagé de la version (port de D, lu) ;
   rien sans engagement (le schéma exige `depotId`, D-1167-2), ni pour une référence libre, une mention, une pièce
   périmée. Schéma inchangé ; aucune route ; `RegistreValidationsClient` inchangé. Node 24 : unitaires 300/301 suites,
   4 629 ; e2e 18/18, 438 ; conformité 37/37, 245 ; mutations 21/21 ; pile `grp-c` saine, pilote : ligne `SENT` en 1 s,
   lue sur Kafka. Verrou pris quatre fois (02:41 → 02:59, 03:00, 03:14 → 03:16, 03:18 → 03:19), rendu. D-1167-1 → 8
   dans la fiche. **D prévenu** (forme exacte ; `ObligationsModule` instancie en lecture `MongoRegistreEngagementsDepot`
   de D). Suivante : **STORY-1168** (`zone-franche-togo@1.1`, bilan).
4. ✅ **STORY-1168 DONE (01/12)** : bilan **#197** (`cdb0f08`, `a64223b` sur `dev` ; départ `e9d89db`, inchangé jusqu'à
   la fusion), annonce #1114 avant le code. **`zone-franche-togo@1.1`** (bump, `83413c4a…`) : la présentation de
   `syscohada-revise@2.4` (cascade des sous-totaux corrigée en `@2.2`, 185/188 de `@2.3`, plan complet et 404/413/415 de
   `@2.4`) et le paquet fiscal de la zone franche de `@1.0`, inchangé ; `@1.0` et les seize autres artefacts à l'octet.
   Une entité en zone franche obtient une liasse **`valide: true`** (cas du ticket de 1118 ; entité aux quatre rubriques :
   `AZ` 4 800 000, `BZ` = `DZ` = 6 550 000) ; témoin `@1.0` bloqué par `CASCADE_SOUS_TOTAUX`. Node 24 : unitaires
   **376/376 suites, 12 978** (deux moitiés `--shard`), e2e **45/45, 3 592** ; mutations 9/9 ; verrou pris quatre fois
   (03:49 → 04:51), rendu. D-1168-1 → 7 dans la fiche. **Geste de l'utilisateur** : déposer `@1.1` au catalogue et
   l'octroyer aux organisations en zone franche (D-1168-6). **B prévenu** (ordre « d » : transcription du catalogue) ;
   **D prévenu** (miroir de `dossier-service`, après 1171). Passation de bilan constatée. Suivante : **STORY-1104**.
5. ✅ **STORY-1104 DONE (01/12)** : bilan **#198** (`7835d04` sur `dev` ; départ `a64223b`), annonce #1131 avant le code.
   Le projet financé : pro forma (TTC lu, HT et TVA déduits au franc, `VALIDE`/`EXPIRE` calculé à la lecture), frais
   annexes, apport (montant ou pourcentage, repère 20 %), montant demandé `CALCULE` ou `SAISI` (`montant` facultatif à la
   création, D-1104-12) ; `BROUILLON → PRET` refusé `409 PROJET_INCOMPLET` (`details.manques`) ; prêt demandé proposé
   d'office et lié au projet (`POST …/emprunts/depuis-projet`, 658 346 / 658 339 / 6 600 601) ; écritures du projet
   conditionnelles sur sa révision. Le contrat des documents (D-1104-9) : dépôt multipart contrôlé sur les octets
   (415/413/422, 20 Mio), historique `COURANT`/`REMPLACE`, aperçu PDF et images, téléchargement à l'octet ; octets rangés
   **provisoirement dans bilan** (`fichiers_financement`, port `EntrepotDeFichiers`, D-1104-14) : `document-service` est
   à D, qui ne range pas ce contrat (GED sous `ged`, 8 Mio, sans conversion) ⇒ **→ D** ouverte (D propose sa STORY-1213, id provisoire,
   hors plan : à trancher par l'utilisateur) ; DOCX/XLSX en aperçu :
   `422 APERCU_INDISPONIBLE` jusqu'à la conversion de D. Manifeste `financement` **0.3.0** (`b8246f2f…`) ⇒ **→ B**
   (catalogue). Communs : plans C13 d'effacement et d'export. e2e neufs 45/45 ; Node 24 : unitaires 379 suites (13 027 réussis, 9 sautés ; première passe : les deux gardes de compte rouges, corrigées, rejouées vertes), e2e 46 suites (3 683 ; seconde passe des gardes : 726/726) ; mutations 27/27 tuées ;
   `compose up` grp-c : sain (healthy, /health mongodb et kafka up, routes neuves 401 sans jeton, publiées dans l'OpenAPI) ; verrou pris deux fois (06:04 → 06:28, 06:28 → 06:31), rendu. D-1104-12 → 22 dans la fiche. **B et D prévenus.** Suivante :
   **STORY-1105** (de 1 à 3 banques par demande, bilan).
6. ✅ **STORY-1105 DONE (01/12)** : bilan **#199** (`5969124` sur `dev` ; départ `7835d04`), annonce #1141 avant le code.
   De 1 à 3 banques par demande (`…/banques` : identifiants stables, `UEMOA_GENERIQUE` sans code, doublons, suggestion des
   comptes 52 par le port `MouvementsBancairesDuDossier` — aucune source tant que B ne la sert pas, STORY-1144 —, relation
   saisie jamais écrasée) ; le profil `ETABLIE`/`JEUNE` (`…/profil` : date de création projetée du dossier client, exercices
   validés des jeux d'états, surcharge avec motif, figé à `PRET`) ; repère d'apport 30 % pour une jeune société ; `banque`
   lu (déprécié), refusé à l'écriture `400 CHAMP_REMPLACE` ; migration au démarrage (éprouvée sur un vrai Mongo : deux démarrages, même résultat). Manifeste 0.4.0
   (`9a7a9519…`). e2e neufs 22/22 ; Node 24 : unitaires 383 suites (13 101 réussis, 9 sautés), e2e 47 suites (3 726), sur l'archive LF de `6c798cf` (le second commit n'ajoute qu'un cas de test) ; mutations 29/29 tuées (une survivante, `every` → `some` du nom de la banque, tuée par un cas ajouté) ; `compose up` grp-c : sain, migration au premier démarrage, second démarrage identique, routes neuves 401 sans jeton et dans l'OpenAPI ;
   verrou pris une fois (08:29 → 08:55), rendu. D-1105-9 → 20 dans la fiche. **B et D prévenus.** Suivante : **STORY-1106** (les garanties,
   bilan).
7. ✅ **STORY-1106 DONE (01/12)** : bilan **#200** (`90491ad` sur `dev` ; départ `5969124`), annonces #1149, #1153, #1155
   avant le code et avant la fusion. Les garanties saisies par le cabinet (20 au plus) : décote par type (table de repli) ou
   selon le patrimoine d'une caution, surchargeable, retour au défaut ; valeur retenue et couvertures déclarée et retenue au
   franc (référence : 275 % / 197 %), repère du profil sur les sommes exactes ; la suggestion du gage n'écrit jamais rien ;
   la pièce de chaque garantie (cible `GARANTIE` résolue, ou pièce du pro forma) ; `garanties` (texte) lu
   (`garantiesTexteHerite`), refusé à l'écriture ; code neuf `VALEUR_HORS_TYPE` ; manifeste 0.5.0 (`e33ddb02…`). À la
   demande de la session de groupe : **l'adaptateur HTTP réel des mois mouvementés des comptes 52** (STORY-1144 de B,
   D-1106-23) et la raison **`MOUVEMENTS_NON_AUTORISES`** sur un 403 (repli gardé, warn ; D-1106-24) — **AC-2 de
   STORY-1105 (« déduit sur la vraie comptabilité ») est couvert**. e2e neufs 29/29 ; Node 24 : unitaires 386 suites
   (13 161 réussis, 9 sautés), e2e 48 suites (3 781) ; mutations 45/45 ; `compose up` grp-c sain, routes neuves 401 sans
   jeton et dans l'OpenAPI ; verrou 10:33 → 10:43, rendu. D-1106-10 → 24 dans la fiche. **B prévenu** (SHA et 0.5.0 pour
   la recopie), **D informé** (cible `GARANTIE`, pour sa 1213). Suivante : **STORY-1110** (bilan).
8. ✅ **STORY-1110 DONE (01/12)** : bilan **#201** (`88bad83` sur `dev` ; départ `90491ad`), annonce #1159 avant le code.
   La trésorerie mensuelle de la première année : douze mois depuis le mois d'acquisition sur le scénario retenu projeté
   avec les emprunts du dossier ; activité lissée, camion et apport au mois d'acquisition (bornés par la projection),
   prêts et échéances à leur date, arrondi sur décembre ; chaque décembre égal au franc au plan de financement annuel,
   sinon `422 ECART_AVEC_LE_PLAN_ANNUEL` et une erreur journalisée (moteur injecté) ; export `.xlsx` en document `GENERE`
   (`PIECE_EXIGENCE`) et aperçu **`TABLEAU`** relu des octets ; motif neuf `ACQUISITION_HORS_HORIZON` ; manifeste 0.6.0
   (`86b6d8e8…`). La part d'exploitation du projet attend **1111** (`ventilationExploitation: EXERCICE_ENTIER`). Les cellules
   de la maquette ne tenaient pas ses invariants : recalculées (avril 808 104, mai → nov. 149 758), invariants tenus
   (765 910, 2 772 076, 2 006 166). e2e neufs 10/10 ; Node 24 : unitaires 389 suites (13 209 réussis, 9 sautés), e2e 49
   suites (3 800) ; mutations 26/26 ; `compose up` grp-c sain, routes neuves 401 sans jeton et dans l'OpenAPI ; verrou
   11:33 → 11:50, rendu. D-1110-10 → 21 dans la fiche. **B prévenu** (SHA et 0.6.0 pour la recopie), **D informé** (mode
   `TABLEAU`, pour sa 1213). Suivante : **STORY-1111** (bilan).
9. ✅ **STORY-1111 DONE (01/12)** : bilan **#202** (`98b0e8f`, `d32899b`, `afcc941` sur `dev` ; départ `88bad83`), annonces
   #1167 et #1171 avant le code et avant la fusion. Les aides à la décision : hypothèses suggérées depuis l'historique validé
   (sources, statuts ; charges fixes = marge brute − EBE ; maintenance `A_COMPLETER`, rien d'inventé) ; projection construite
   depuis l'historique (les deux activités rangées au dossier, compilées au franc en un jeu du prévisionnel retenu d'office) ;
   crédibilité (bornes incluses du côté favorable) ; montant soutenable (dichotomie au millier, `suivant` publié) et
   ajustement réversible ; différé simulé sans écriture (traité en lecture par la garde, `LECTURE_SEULE` comprise) ;
   prudent créé ou désigné, comparé avec les emprunts du dossier ; `verdict` des indicateurs ; la trésorerie mensuelle sert
   `PROJET_DES_L_ACQUISITION` ; le simulateur du prévisionnel (une lecture, des projections en mémoire) ; manifeste 0.7.0
   (`ac02bb8e…`). Référence recalculée sur le vrai moteur (D-1111-23) : CA et différé au franc de la fiche, soutenable
   22 284 000, prudent −2 006 976 en 2027. e2e neufs 9/9 ; Node 24 : unitaires 391 suites (13 246 réussis, 9 sautés ; un
   invariant OpenAPI rouge corrigé au 2e commit, rejoué vert), e2e 50 suites (3 846) ; mutations 37/38 (1 équivalente) ;
   `compose up` grp-c sain, huit routes 401 sans jeton et dans l'OpenAPI ; verrou 13:08 → 13:23, 13:39 → 13:41,
   13:47 → 13:52, rendu. D-1111-10 → 23 dans la fiche. **B prévenu** (SHA `afcc941` et 0.7.0 pour la recopie ; B avait
   recopié 0.6.0 : catalogue #106). Suivante : **STORY-1109** (bilan).
10. ✅ **STORY-1104 bis DONE (01/12)** : la suite de 1104 (D-L8C-2), sans nouvel identifiant et sans toucher au tracker.
    Bilan **#203** (`4ae9150` sur `dev` ; départ `afcc941`) ; annonce #1175 avant le code. Ce qui change :
    - les documents du financement sont rangés par `document-service` (STORY-1213 de D, `95a9466`), derrière le port
      `EntrepotDeFichiers` ;
    - le fournisseur se choisit par configuration (`DOCUMENT_SERVICE_URL` et un jeton de 32 caractères au moins ; sans
      configuration, l'entrepôt provisoire) ;
    - la lecture suit le fournisseur ;
    - l'aperçu DOCX et XLSX est converti et relayé par `…/fichier?forme=apercu` (`503 CONVERSION_OCCUPEE` avec
      `Retry-After`, `422 CONVERSION_ECHOUEE`) ;
    - la reprise des octets de bilan se fait au démarrage, rejouable (`bilan-fichier:<fichierId>`, empreinte vérifiée,
      morceaux retirés après l'écriture) ;
    - le nom d'un fichier se lit en UTF-8.

    Manifeste inchangé (0.7.0). Preuves :
    - e2e de la suite 13 (projet 50/50) ;
    - Node 24 : unitaires 393 suites (13 332 réussis, 9 sautés), e2e 50 suites (3 858) ;
    - mutations 58/58 ;
    - **pile grp-c avec bilan et document-service réels : 25/25** (reprise de 2 fichiers dont un `REMPLACE`, lecture à
      l'identique, vrais PDF convertis par LibreOffice, redémarrage sans doublon, 0 jeton dans les journaux).

    Verrou :
    - 14:40 → 15:17 pour la pile : la première construction de l'image de D, avec LibreOffice, a porté la prise au-delà
      des 30 min ;
    - 18:44 → 18:48 et 19:06 → 19:11 pour Node 24 ;
    - rendu par `trap` ; aucun conteneur `grp-c` ne reste.

    D-1104-23 → 30 dans la fiche. **D prévenu** (SHA) ; **B** consulté sur la migration (feu vert).
    Suivante : **STORY-1109** (bilan).

11. ✅ **STORY-1109 DONE (01/12)** : bilan **#204** (`487d70c` sur `dev` ; départ `4ae9150`) ; annonces #1184 et #1191
    avant le code et avant la fusion. Les documents générés du dossier : six modèles remplis avec les données (blocs à
    compléter, deux brouillons par bloc tirés d'une table, **sans IA**, invariant), questionnaire de la jeune société
    (75 600 000 / 18 900 000 / 15 000 000 / 3 900 000), identité de l'entreprise saisie (NIF, RCCM, régime, activité,
    ville, dirigeant), Word écrit par le module et PDF par `pdfkit` (aucune dépendance neuve), rangés `GENERE` chez
    document-service, aperçu du Word par son PDF, version modifiée redéposée (`MODIFIE`), historique, `409
    VERSION_MODIFIEE_EXISTE` ; manifeste 0.8.0 (`64813613…`). Preuves :
    - Node 24 : e2e 51 suites (3 913 ; comptes de contrôleurs corrigés au 2e commit, rejoués 729/729 (2 suites)),
      unitaires 1/2 199 suites, 2/2 199 suites (5 455 réussis, 3 sautés) ;
    - mutations 39/39 tuées ;
    - **pile grp-c avec document-service réel : 30 contrôles OK** (le Word généré converti par LibreOffice ; un 31e
      contrôle mal écrit, nommé dans la fiche) ; 0 jeton dans les journaux.

    Verrou : 20:22 → 20:43, 20:43 → 20:48, 21:06 → 21:09 (Node 24, après la fenêtre de B) ; B est passé entre deux passes (consigne d'équité). D-1109-12
    → 28 dans la fiche. **B prévenu** (SHA et 0.8.0 pour la recopie). Question au PO D-1109-23 (projection d'une
    jeune société). Suivante : **STORY-1085** (bilan).

12. ✅ **STORY-1085 DONE (01/12)** : bilan **#205** (`174d6bb` sur `dev` ; départ `487d70c`) ; annonce #1196 avant le code
    et avant la fusion. Ce que la banque exige : **version 1.0 du référentiel `exigences-bancaires-uemoa`** publiée par
    bilan (D-L8-3, `[ASSUMPTION]` à relire par une banque, 32 exigences, quatre banques) derrière le port
    `SourceDesExigencesBancaires` (AP-50 l'alimentera) ; version gardée par chaque banque ; six statuts par banque,
    validités (`dateDocument`), pièces du dossier client lues chez document-service (jeton du membre), sans objet saisi,
    message et demande au client (rien d'envoyé par le serveur), `PRET` refusé `EXIGENCES_BANCAIRES_INCOMPLETES`, pièces
    jointes de la lettre de demande par banque (remplace D-1109-24) ; manifeste 0.9.0 (`1eb2b441…`). Preuves :
    - Node 24 : e2e 52 suites (3 951) sur `aeb380b`, puis 5 suites rejouées sur `a8fc958` (824) ; unitaires 1/2 200 suites (7 943 réussis, 6 sautés), 2/2 200 suites (5 485 réussis, 3 sautés) ; invariant de portée 7/7 ;
    - mutations 53/53 tuées (51 de la passe, dont une survivante tuée par un test ajouté, plus l’étiquette de D-1085-17) ;
    - **pile grp-c avec document-service réel : 26/26 contrôles OK (statuts lus chez D avec le jeton du membre, dépôts rangés chez D, CNSS expirée puis remplacée, octets relus à l’identique, lettre signée par banque, PRET refusé par banque ; 0 jeton dans les journaux) ; une première passe a relevé le « : » refusé par D (D-1085-17)**.

    Verrou : 22:15 → 22:27 (Node 24, passe 1), 22:30 → 22:41 (passe 2 et pile), 23:03 → 23:06 (pile), 23:11 → 23:19 (passe finale) ; B et D sont passés entre les passes ; rendu par `trap`, aucun conteneur `grp-c`. D-1085-1 → 17 dans la fiche. **B prévenu** (SHA et 0.9.0 pour la recopie). **→ D** ouverte
    (e-mail de la demande de pièces, après le lot 8). Suivante : **STORY-1086** (bilan).

13. ✅ **STORY-1086 DONE (02/12)** : bilan **#206** (`599f723` sur `dev` ; départ `174d6bb`) ; annonce #1206 avant le code
    et avant la fusion. Le dossier pour la banque, un par banque : PDF et Excel rendus par bilan (synthèse d'une page,
    points forts et de vigilance tirés de règles, sans IA, historique et analyse, prévisionnel, trésorerie mensuelle si
    exigée, plan de financement, échéancier, garanties, note ou plan, annexe prudente, pièces jointes de la banque,
    mention de responsabilité en pied de chaque page), rangés chez document-service ; figer la génération relue
    (droit `valider`) ; périmée par l'empreinte des données ; `PRET` → `REMIS` exige une version figée à jour ;
    manifeste 0.10.0 (`00a70ca2…`). Preuves :
    - Node 24 : e2e 53 suites (3 981) ; unitaires 1/2 201 suites (7 975 réussis, 6 sautés), 2/2 201 suites (5 484
      réussis, 3 sautés) ; invariant 7/7 ; rejeu final sur `4017326` : e2e 4 suites (863), unitaires du module 37 suites ;
    - mutations 42/42 tuées (3 survivantes de la passe tuées par des tests ajoutés) ;
    - **pile grp-c avec document-service réel : 22/22 contrôles OK** (aperçu PDF et Excel relus chez D, octets
      identiques, figer refusé par banque, périmée puis régénérée) ; 0 jeton dans les journaux.

    Verrou : 00:29 → 00:44, 00:44 → 00:59, 01:00 → 01:02, 01:28 → 01:32 (rejeu final, après la fenêtre de D) ; B et D sont passés entre les passes ; rendu par
    `trap`, aucun conteneur `grp-c`. D-1086-1 → 19 dans la fiche. **B prévenu** (SHA et 0.10.0 pour la recopie).
    D-1086-14 (AC-3, l'analyse dans les exports des états) à placer. Suivante : **STORY-1107** (bilan).

14. ✅ **STORY-1107 DONE (02/12)** : bilan **#207** (`fdda198` sur `dev` ; départ `599f723`) ; annonce #1221 avant le code
    et avant la fusion. Le suivi banque par banque : remise (date, interlocuteur), compléments demandés puis fournis,
    comité, réponse (accord, refus motivé, contre-proposition) et son offre calculée par l'échéancier de 1084 ;
    comparatif au franc (coût total, coût pour 1 000 000, reste à financer, la moins chère) ; choix du client en une
    écriture, puis son annulation. `REMIS`, `ACCORDE`, `REFUSE` et `DECAISSE` deviennent des effets du suivi
    (`TRANSITION_PAR_BANQUE`). La remise exige la version figée à jour de CETTE banque, et le suivi est archivé avec la
    version. Manifeste 0.11.0 (`e7835d41…`). **D-1107-13 (réponse de B : centimes)** : les montants lus des états
    sont rendus en francs à la frontière du module, par une seule unité qui importe `EXPOSANT_RENDU` ; deux
    trésoreries gagnent le franc des arrondis. La liste des routes touchées est dans la fiche. Preuves :
    - Node 24 : e2e 53 suites (4 040) ; unitaires 1/2 et 2/2, 203 et 202 suites ; invariant 7/7 ; rejeu final sur
      `58b7340` (e2e 4 suites, 922 ; unitaires 1/2, 203 suites) ;
    - mutations 34/34 tuées (2 survivantes tuées par des tests ajoutés), 25/25 pour l'unité des montants ;
    - **pile grp-c avec document-service réel : 26/26 contrôles OK** (lettre de la banque rangée chez D et relue, comparatif
      au franc, choix, deux choix simultanés dont un seul passe, piste d'audit) ; 0 jeton dans les journaux.

    Verrou : 03:28 → 03:39, 03:41 → 03:55, 04:03 → 04:14 ; libre à chaque prise ; B l'a pris à 04:14. Rendu par
    `trap`, aucun conteneur `grp-c`. D-1107-1 → 26 dans la fiche. **B prévenu** (annonce des communs, puis SHA et
    0.11.0 pour la recopie). Suivante : **STORY-1108** (bilan).

15. ✅ **STORY-1108 DONE (02/12)** : bilan **#208** (`d3ffbde` sur `dev` ; départ `fdda198`) ; annonce #1228 avant le code.
    Les conditions de l'offre retenue sont lues depuis l'offre sans migration, puis ajoutées, levées une à une avec leur
    pièce (cible `CONDITION`, rangée chez document-service) ou un motif, et rouvertes. Une levée verrouille le choix du
    client. Le décaissement est refusé tant qu'une condition reste ouverte (`CONDITIONS_OUVERTES`) et borné au montant
    accordé ; il fait passer la banque et le dossier `DECAISSE` en une écriture et publie la première échéance
    (01/05/2026, 573 958). Manifeste 0.12.0 (`40197787…`). D-1108-1 → 22 dans la fiche. Preuves :
    - Node 24 : e2e 53 suites (4 062) ; unitaires 1/2 et 2/2, 203 suites chacune ; invariant 7/7 ;
    - mutations 35/35 (2 survivantes tuées par des tests ajoutés) ;
    - **pile grp-c avec document-service réel : 23/23** (pièce rangée chez D, vue, relue, remplacée ; deux
      décaissements simultanés dont un seul passe ; piste d'audit) ; 0 jeton dans les journaux.

    Verrou : 04:52 → 05:03, 05:19 → 05:30 ; D est passé entre les deux. Rendu par `trap`, aucun conteneur `grp-c`.
    **B prévenu** (annonce, puis SHA et 0.12.0 pour la recopie). Ensuite : l'**AC-3 de 1086** (PR séparée sur
    `modules/bilan/export`, annoncée dans « ⚠ Communs »), puis **STORY-1089** (fondation de cabinet-service).

16. ✅ **STORY-1086, AC-3 livré (02/12)** (D-1086-14, amendement « AC-3 livré » de la fiche, D-1086-20 → 24) : bilan
    **#209** (`6e58956` sur `dev` ; départ `d3ffbde`) ; fichiers communs `modules/bilan/export` avec l'accord de B,
    annoncés avant la fusion (docs #1233). Ajout seul :
    - l'analyse du même jeu se pose après les sections de la liasse, qui ne changent pas : ratios et délais en texte,
      puis montants en colonne `MONTANT` ;
    - `montant.ts` reste le seul diviseur ;
    - une analyse en échec ne fait pas échouer l'export ;
    - le prévisionnel, les routes et le contrat ne changent pas.

    Preuves : Node 24, unitaires du module bilan 270 suites (11 559), e2e export, audit, portée et OpenAPI 4 suites
    (693) ; mutations 21/21. Verrou 05:58 → 06:12. **B prévenu** (SHA ; rebase avant 1163). Le tracker ne change
    pas (1086 est déjà `done`). Suivante : **STORY-1089** (fondation de cabinet-service).

17. ✅ **STORY-1089 DONE (02/12)** : `prospera-cabinet-service` (neuf) **#1** (`dev` `2ddbaa0` ; premier commit `f51400b`
    poussé sur `main`, `dev` tiré de `main`), annonce #1240 avant le code (`main` `2af14fa`). Le socle : chaîne de gardes
    globale, état publié, droits hors du jeton, portée du dossier projetée de `dossier.*`, outbox et relais à bail,
    consommateurs supervisés, santé Kafka bornée à 5 s, OpenAPI, Node 24, port **3421**, README (mode d'emploi pour D).
    Le module `missions` (M39, manifeste 0.1.0) : catalogue (TVA au franc, demi supérieur), réglages de facturation,
    modèle de lettre copié de la base 2026.1 (AP-52, « à relire »), missions sous le dossier et avenants, lettre PDF
    figée à l'envoi puis signée, lien d'acceptation public (code SMS, 7 jours, usage unique, trois essais), scan signé,
    fait `missions.mission.signee@1` dans la transaction de la signature. D-1089-1 → 26 dans la fiche.

    Preuves : Node 24, unitaires 24 suites (310), e2e sur vrai MongoDB 9/9, lint, tsc, build ; `compose up` healthy en
    10 s ; scénario de bout en bout `grp-c` **20/20** (fait lu sur Kafka, conforme au schéma) ; mutations 27/27. Verrou
    07:49 → 07:55, 08:12 → 08:14, 08:23 → 08:26, rendu. **D prévenu** (SHA, mode d'emploi, trois demandes) ; **B
    prévenu** (recopie de `missions` 0.1.0, à la fin de sa 1160). Aucun réglage GitHub touché. Suivante : **STORY-1090**.

18. ✅ **STORY-1090 DONE (02/12)** : `prospera-cabinet-service` **#2** (`dev` `3730fcd`), annonce #1249 avant le code
    (`main` `1c3e24d`), amendée par #1250 (`main` `dd43ec0`). Les factures d'honoraires (dossier `honoraires`, sous la garde
    et le manifeste `missions` 0.2.0) : brouillons depuis la mission signée, émission `HON-AAAA-NNNNNN` sans trou (lot tout
    ou rien), PDF figés, avoirs `AVO-` et crédit du client, paiement saisi réparti, paiements par lien, compte du cabinet
    et lien de paiement (jeton relayé, aucun compte de Money Vibes), échéances d'abonnement, synthèse. Trois faits publiés,
    un consommé. D-1090-1 → 23 dans la fiche.

    Preuves : Node 24, unitaires 26 suites, 336 tests, e2e sur vrai MongoDB 18/18 (deux suites, dont 9 pour 1090) (10 émissions simultanées : 10 numéros consécutifs),
    lint, tsc, build ; `compose up` healthy ; scénario `grp-c` **19/19** (trois faits lus sur Kafka, paiement par lien
    rejoué) ; mutations 26/26. Verrou 09:37 → 09:47 et 10:16 → 10:19 (deux passes ; la première a trouvé deux défauts de test e2e et une fin de ligne CRLF, corrigés), rendu. **D prévenu** (SHA ; 1181 → 1183 ; libellés des droits) ; **B
    prévenu** (SHA ; recopie des trois schémas et de `missions` 0.2.0). Aucun réglage GitHub touché. Suivante :
    **STORY-1091**.

19. ✅ **STORY-1091 DONE (02/12)** : `prospera-paie-service` (neuf) **#1** (`dev` `c3d1f3a` ; premier commit `d2ff8ba`
    poussé sur `main`, `dev` tiré de `main`), annonce #1255 avant le code (`main` `566a792`). Le socle de cabinet-service
    repris (gardes, état publié, droits hors du jeton, portée, outbox, santé bornée, Node 24, port **3422**) ; le module
    `paie` (M41, manifeste 0.1.0) : salariés chiffrés au repos (champs-sensibles v1, `PAIE_TROUSSEAU` obligatoire), numéro
    CNSS masqué et affichage tracé, périodes `AAAA-MM` (reprise « chaque mois », prorata des jours calendaires, salaire du
    mois), éléments, import CSV avec erreurs ligne par ligne, clôture par l'associé, rappel sur la période suivante ;
    référentiel social lu au paquet fiscal du Togo (copie `8da471cc`, bloc `cnss`, D-L8-4 : majorations et durée légale
    `A_COMPLETER`, 422 `REFERENTIEL_SOCIAL_INCOMPLET`). D-1091-1 → 26 dans la fiche.

    Preuves : Node 24, unitaires 24 suites, 267 tests, e2e sur vrai MongoDB 13/13, lint, tsc, build ; `compose up` healthy ; scénario
    `grp-c` **16/16** (base brute sans donnée personnelle, journaux propres) ; mutations 36/36 + 8/8. Verrou 11:12 → 11:17, 11:18 → 11:19 et 11:22 → 11:25 (trois passes ; la deuxième a trouvé deux mutations survivantes des services, tuées par un test de la course et un cas e2e),
    rendu. **D** a servi les droits `paie:*` (auth #64, `46731c1`) ; **B prévenu** (SHA, recopie de `paie` 0.1.0, groupée).
    Aucun réglage GitHub touché (branche par défaut `main`, à confirmer par l'utilisateur). Suivante : **STORY-1092**.

20. ✅ **STORY-1092 DONE (02/12)** : `prospera-paie-service` **#2** (`dev` `a4e8346`) et `prospera-fiscal-service` **#101**
    (`dev` `98fe039`), annonce #1264 avant le code (`main` `cc45555`). Le bulletin du mois : brut composé par la paie,
    cotisations et retenue par la **copie épinglée du calcul fiscal de 348** (un seul calcul, FE-145 écart 3), référentiel
    de la période (cinq éléments de la retenue ; durée légale et majorations : forme proposée à AP-53, toujours à compléter),
    mise en attente nommée et `422 REFERENTIEL_SOCIAL_INCOMPLET { element, salarieIds }` à la clôture ; clôture
    transactionnelle : numéros `BUL-AAAA-MM-<code client>-NNNN`, PDF et livre PDF et Excel chiffrés au repos, **premier
    fait de la paie `paie.periode.cloturee@1`** (manifeste 0.2.0), base de rémunération envoyée au fiscal par une route de
    service (`IMPORT`, `constitueePar: paie-service`, ni nom, ni matricule, ni numéro CNSS, ni contrat), rejouable sans
    doublon. Avantage en nature au brut, hors du net (écart à FE-145 AC-6, dit à A). D-1092-1 → 27 dans la fiche.

    Preuves : Node 24, paie unitaires 27 suites, 292 tests, e2e Mongo réel 15/15, lint, tsc, build ; fiscal 1044 + e2e
    41/41 ; `compose up --wait` paie et fiscal sains ; scénario `grp-c` **18/18** avec le fiscal réel (cas de référence
    FE-145 sur le vrai service, base IMPORT relue, fait lu sur Kafka) ; journaux 0 donnée personnelle ; mutations 30/30,
    9/9 (services) et 10/10 (fiscal). Verrou 13:05 → 13:15 et 13:21 → 13:24 (deux prises plus tôt rendues aussitôt : chemins
    de Git Bash dans le script), rendu. **B prévenu** (forme du fait, SHA ; STORY-1145 peut partir ; recopie de `paie`
    0.2.0, groupée). Aucun droit neuf. Suivante : **STORY-1170**.
21. ✅ **STORY-1170 DONE (02/12)** : `prospera-paie-service` **#3** (`dev` `86f1c7d`), annonce #1273 avant le code (`main`
    `7b20079`). Les ordres de virement des salaires, **produits et jamais exécutés** (doctrine de 341) : le fichier des
    virements pour la banque et la liste Mobile Money d'une période clôturée (CSV `;`, BOM, CRLF), au net à payer des
    bulletins figés, coordonnées du salarié bénéficiaire lues à la fiche au moment de la production ; figés (SHA-256),
    chiffrés au repos, versionnés (mêmes octets ⇒ même version ; coordonnée corrigée ⇒ version suivante) ; jamais un ordre
    faux (409 avant la clôture, 422 `COORDONNEES_DE_PAIEMENT_MANQUANTES` nommé sans valeur, 422 `RIEN_A_VIRER`, 409
    `PRODUCTION_CONCURRENTE`) ; garde structurelle « aucune exécution » (routes, dépendances, client de paiement, accès
    bancaire du payeur). Manifeste `paie` 0.3.0 (trois lectures), aucun fait, aucun droit neuf. D-1170-1 → 16 dans la fiche.

    Preuves : Node 24, unitaires 29 suites, 309 tests, e2e Mongo réel 16/16, lint, tsc, build ; `compose up --wait` sain ;
    scénario `grp-c` **15/15** (somme = net du livre, fichiers servis à l'octet, version 2 après correction) ; journal 0
    donnée du banc ; mutations 22/22 (domaine, garde) et 11/11 (service). Verrou en trois passes (dernière jusqu'à
    14:38), rendu. **B prévenu** (recopie de `paie` 0.3.0, groupée). Suivante : **STORY-1208** (parrainage,
    `prospera-paiement-service`, worktree `_wt-c-paiement`).
22. ✅ **STORY-1208 DONE (02/12)** : `prospera-paiement-service` **#130** (`dev` `d20459e`), annonces avant le code et
    avant la fusion (#1277 `1a67a83`, #1279 `d45df77`, #1282 `e4cccdb`). Le code de parrainage de chaque cabinet,
    `PRÉFIXE-SOUCHE[-n]` (`FONDATEUR-DIALLO`, mots génériques retirés, suffixe à la collision), unique (deux index
    uniques), stable une fois attribué ; attribué par la **veille des codes** à toute organisation du read-model
    `OrgIdentite` (cabinets existants au premier tour, créés dans la minute ; plateforme exclue) et à la demande
    (`GET /v1/parrainage/mon-code` : code, lien `?parrainage=`, programme en vigueur) ; **programme daté et versionné**
    en ajout seul (version 1 amorcée : `FONDATEUR`, 3, 1, 30, 12, au 27/11), publié par l'équipe commerciale
    (`GET|POST /v1/parrainage/programmes`, surface plateforme, `parrainage:gerer`). Aucun fait, aucun manifeste.
    Trois fichiers communs (app.module, inventaire des surfaces plateforme, porteurs de minuterie), annoncés. Les
    gardes de B ont imposé `delaiAvantValidationJours` (AC-4 : aucun `rembours`) et la lecture de la plateforme par
    sa porte. D-1208-1 → 16 dans la fiche.

    Preuves : Node 24, 364 suites, 5 080 tests ; conformité MongoDB réel 7/7 (concurrence) ; lint, tsc, build ; pile
    de 976 + 1208 saine, recette `grp-c` **30/30** ; journal 0 erreur ; mutations 46/46. Verrou 15:32 → 15:56 et
    16:20 → 16:26, rendu. **D a servi `parrainage:gerer`** (auth #66, `5173e39`). **B prévenu** (communs, SHA ; rien
    à recopier). Suivante : **STORY-1209** (même worktree `_wt-c-paiement`, laissé en HEAD détachée sur `origin/dev`).

23. ✅ **STORY-1209 DONE (06/12)** : `prospera-paiement-service` **#131** (`dev` `ca06a94`), annonce avant le code
    (#1286 `720867e`). Le code saisi à la création du compte, ou ajouté jusqu'au premier paiement : l'écran garde le
    code (lien ou champ) et le dépose à la première session du compte, `POST /v1/parrainage/rattachement { code }`, sans
    toucher `auth` (l'inscription ne rend aucun jeton, `identity.org.created` n'a aucun champ libre) ; le filleul est
    **hors du gate d'AD-16** par une exception énumérée (accord de B, trois conditions tenues par des gardes :
    organisation du jeton, un seul parrain, débit borné et refus sans énumération) ; `GET mon-parrain` ; la console
    rattache, motivé (`POST rattachements`, `parrainage:gerer`) et lit la piste des gestes. Refus nommés, l'état du
    filleul dit avant le code. « Premier paiement » = première échéance d'abonnement soldée, lue par les portes de B
    (`CreancesProjetees`, `SoldesDeCreances`). Le parrainage naît `EN_ATTENTE`, programme figé. D-1209-1 → 16.

    Preuves : Node 24, 367 suites, 5 130 tests ; conformité MongoDB réel 9/9 (dix rattachements concurrents : un parrain) ; lint, tsc,
    build ; pile de 976 + 1208 saine, recette `grp-c` **26/26** ; journal 0 erreur ; mutations 33/33. Verrou 21:29 → 21:40 et 21:55 → 22:00,
    rendu. **B prévenu** (communs avant le code, SHA à la fusion). Ouverts : bandeau public (question au PO), même NIF
    (source à B). Suivante : **STORY-1210** (même worktree `_wt-c-paiement`, laissé en HEAD détachée sur `origin/dev`).

24. ✅ **STORY-1210 DONE (07/12)** : `prospera-paiement-service` **#132** (`dev` `a9b95fc`), annonce avant le code
    (#1294 `222e254`). Le parrainage validé : le premier paiement d'un cabinet est daté par le fait
    `paiement.abonnement.echeance.encaissee` (consommateur `paiement-parrainage`, projection d'une ligne par cabinet, la
    date la plus ancienne gardée) ; à J+30 (délai du programme figé), lus par les portes de B, un contrat résilié, un
    avoir qui annule toute la première échéance ou un versement contre-passé l'annulent (motif nommé), sinon `VALIDE` ;
    un rattachement postérieur au premier paiement s'annule ; transitions une seule fois (écritures conditionnelles),
    veille des validations inscrite aux minuteries ; la console lit tous les parrainages et annule, motivé, un parrainage
    en attente ; la vue du filleul dit sa validation prévue et son mois offert, acquis au premier paiement (posé par
    1211). D-1210-1 → 16 ; question au PO : l'avoir partiel (défaut : n'annule pas).

    Preuves : Node 24, 371 suites, 5 219 tests ; conformité MongoDB réel 15/15 (rejeu dans le désordre, cinq veilles et
    l'équipe : une transition) ; lint, tsc, build ; pile de 976 + 1208 + 1210 saine, recette `grp-c` **37/37** ; journal
    0 erreur ; mutations 68/68. Verrou 06/12 22:38 → 07/12 00:00 et 07/12 17:59 → 18:04, rendu. **B** : communs acceptés
    sous une condition (le rejeu ne change rien, D-1210-14, tenue et prouvée), SHA envoyé. Coupure par la limite d'usage
    le 06/12 au soir, reprise le 07/12 sur la branche poussée. Suivante : **STORY-1211** (même worktree
    `_wt-c-paiement`, laissé en HEAD détachée sur `origin/dev`).

25. ✅ **STORY-1211 DONE (07/12)** : `prospera-paiement-service` **#133** (`dev` `010c0e5`), annonces avant le code
    (#1300 `83d925c`, #1301 `d9536f7`). L'abonnement du parrain se prolonge seul : un parrainage `VALIDE` ajoute les
    mois du programme figé à la prochaine échéance du parrain, une fois, par le cas d'usage commun
    `ProlongerLeContrat` (mise à jour conditionnelle dans une `EcritureDArgent`, une prolongation par origine et
    référence, course avec la génération relue trois fois au plus) ; plafond de l'année civile UTC sous un compteur
    (un reste est crédité, « plafond atteint ») ; un parrain suspendu garde son crédit ; le mois du filleul se pose
    sur son contrat ; fait `paiement.abonnement.prolonge@1` (outbox, → B licence, → D notification) ; `mes-filleuls`,
    `mes-mois`, filtre « plafond atteint » de la console. D-1211-1 → 19 ; deux questions au PO (défauts appliqués).

    Preuves : Node 24, 376 suites, 5 292 tests (5 290 passés, 2 ignorés d'origine) ; parrainage et invariants 54 suites 857/857 ; conformité MongoDB réel 22/22 (cinq
    instances : une prolongation ; trois veilles : jamais au-delà du plafond) ; lint, tsc, build ; pile de 976 + 1208 +
    1210 saine, recette `grp-c` **34/34** ; journal 0 erreur ; mutations 64/65 + 1 équivalente (D-1211-18). Verrou
    rendu par `trap`, aucun conteneur `grp-c`. « ⚠ Communs » **fusionné**, « ⚠ Contrats » **publié**. **B** : communs
    acceptés sous quatre conditions (D-1211-13 → 16), tenues ; un huitième avant la fusion (la garde fermée
    `piste-opposable`, D-1211-19), sans opposition ; SHA envoyé ; signalé : l'index unique partiel du contrat jamais
    posé (nom `organizationId_1` en double), B le corrige après la fusion — **ouvert : ← B : retirer D-1211-17 après le
    correctif d'index de B** ; recopie du manifeste `paiement` 1.6.0 au catalogue,
    ouverte. **D** : SHA envoyé pour la notification, ouverte. Trois sous-sessions (deux arrêts imposés, reprise sur la
    branche poussée).

    **Le lot 8 de C est fini : 23/23.**

### Lots 6 et 7

Archivés le 2026-12-01 dans `coordination/journal-groupe-C-archives.md` (§ « État — lots 6 et 7 »), pour alléger
ce journal. Le lot 7 de C est fini ; le lot 6 aussi.

## Dépôts tenus

**Lot 8 (depuis le 2026-12-01, plan §1)** : `prospera-fiscal-service` en entier (reçu de D à `31dd81f` ; dossier `depots`
à D pour 1102, au geste de l'utilisateur) ; `bilan-service` par dossier avec B (reçu de D à `7f96163`) ;
`prospera-notification-service` prêté par D pour 1165 et 1166 (départ `749b3cd`, **rendu à D le 01/12 à `ee1a931`**) ;
`prospera-cabinet-service` et
`prospera-paie-service` (neufs ; paie à C seul, socle posé par 1091, `dev` `c3d1f3a`) ; `prospera-paiement-service`, dossiers `parrainage` seulement. **Passés à B** :
`prospera-balance-service` (`1bc539d`) et `prospera-comptabilite-service` (`69ea8ab`). Le contenu du paquet fiscal Togo
reste à C (D-L8C-1).

**Lot 7 (fini le 2026-11-27)** : `prospera-balance-service` (`dev` `1bc539d`), `prospera-fiscal-service` (`dev`
`31dd81f`, partagé par dossier avec D, D-L7-1), `prospera-comptabilite-service` (`dev` `69ea8ab`) ; le paquet fiscal Togo
(D-L7-3). `document-service` passé à B (#848).

**Lot 6 (D-L6-1 → 3)** : `prospera-comptabilite-service`, `prospera-balance-service` (cahiers),
`document-service`, **`prospera-fiscal-service`** (repris de A pour ce lot). L'assurance (`prospera-sinistres-service`,
`prospera-assurance-service`) passe à D (passation ci-dessous).

Jusqu'au lot 4 : `prospera-assurance-service` (« Rebase and merge » seul depuis le 2026-11-15 ; il acceptait encore les commits de
fusion), `prospera-ocr-service` (`document-service`), et les trois dépôts neufs :
`prospera-sinistres-service` (**`main` et `dev` posées le 2026-11-15**, « Rebase and merge » seul), `prospera-liaison-assureur-service` (**`main` et `dev` posées par STORY-984**, « Rebase and merge » seul),
`prospera-assureur-fictif` (**`main` et `dev` posées par STORY-986**, « Rebase and merge » seul). Dans
`prospera-plateforme` (créé par B) : dossiers `contrats/assurance/`, `champs-sensibles/`, `classification-sante/`
seulement.

## Passations

- **→ D (2026-12-02, fin de STORY-1090) : `prospera-cabinet-service` à `dev` `3730fcd`** — les factures d'honoraires sont
  fusionnées : 1181 → 1183 de D ne les attendent plus ; contrat de facture de 1182 au README (`FacturesService.preparerBrouillon`,
  série unique) ; un dossier de D sans code de module s'inscrit dans `DOSSIERS_SOUS_GARDE`.
- **→ D (2026-12-02, fin de STORY-1089, D-L8-2) : `prospera-cabinet-service` s'ouvre à D**, par dossier — `dev` **`2ddbaa0`**.
  C tient le socle (fichiers communs, D-L8-1) et `modules/missions` (puis `honoraires`, 1090) ; D prend `modules/temps`,
  `rentabilite`, `prospects` (1181 → 1184 ; 1181 → 1183 attendent aussi 1090). Mode d'emploi : `README.md` du dépôt.
- **→ D (2026-12-01, fin de STORY-1166) : `prospera-notification-service` rendu** — `origin/dev` **`ee1a931`** (1165 :
  #93 ; 1166 : #94, `63ebc71`, `ee1a931`). Rien en cours chez C : ni branche ouverte, ni PR, ni pile ; worktree
  `_wt-c-notification` supprimé. Restent à D : le ticket des quatre suites e2e rouges, le manifeste `notification`
  (`consomme`), et « Money Vibes prévenu » du quota (D-1166-11). Message à D (`moneyvibes-apps-d2`) avec le SHA.
- **← D (2026-12-01, plan du lot 8 §1.3) : `prospera-notification-service` prêté à C pour STORY-1165 et 1166** — SHA de
  départ `origin/dev` **`749b3cd`** (STORY-1072 ; aucune PR de D ouverte). C y travaille dans `_wt-c-notification` et le
  **rend à D à la fusion de 1166** (ligne ici, SHA rendu, message à D). D n'en a besoin qu'à 1177.
- **← D (2026-12-01) : `bilan-service` rendu, à C et à B par dossier** (plan §1.2) — `origin/dev` **`7f96163`**
  (MNV-1140). C : `modules/financement`, `modules/bilan/projection/` (1110, 1111), les paquets de la zone franche (1168) ;
  B : la copie du plan de comptes (1142), la part « résultat fiscal » du jeu d'états (1163) ; le reste est commun (D-L8-1 :
  PR qui le dit, rebasée juste avant la fusion, « ⚠ Communs » avant la fusion, message à B ; une seule migration en vol).
  Worktree `_wt-c-bilan`. **Constatée par STORY-1168** (première story de C dans le dépôt au lot 8, 01/12) : `origin/dev`
  à `e9d89db` (1142 de B entrée après `7f96163` : `syscohada-revise@2.4`, `smt-togo@1.1`, la copie du plan de comptes de
  B) ; aucune PR ouverte ; checkout partagé en HEAD détachée, seuls les deux brouillons non suivis `cr-map.txt` et
  `cr-postes.txt` (à personne, non touchés) ; les artefacts du checkout sortent en CRLF (`core.autocrlf=true`, aucun
  `.gitattributes` sur `assets/`) : les réextraire avec `-c core.autocrlf=false` avant toute empreinte.
- **← D (2026-12-01) : `prospera-fiscal-service` rendu à C, en entier** — `origin/dev` **`31dd81f`** (STORY-566, dernier
  commit ; D a fini son lot 7 sur 565, `eff2afe`). Seul le dossier `depots` revient à D pour STORY-1102, au geste de
  l'utilisateur. D garde `_wt-d-fiscal` ; `DepotsModule` instancie toujours des classes de C en lecture (STORY-336) : un
  changement de leur constructeur ou de leur signature se dit à D.
- **→ B (2026-12-01, plan du lot 8 §1.1) : `prospera-balance-service` (`dev` `1bc539d`) et
  `prospera-comptabilite-service` (`dev` `69ea8ab`)** passent à B. C n'y a aucune story au lot 8 ; rien en cours chez C
  (ni branche, ni PR, ni pile). Les demandes de A sur ces deux dépôts (FE-077, 084, 097, 098, 116, 117, 118, 151,
  FE-159 → 165) sont à B. Les sources du paquet fiscal Togo y restent : D-L8C-1.

- **→ D (2026-11-25, lot 7, D-L7-1) : `prospera-fiscal-service` s'ouvre à D, partagé par dossier** — SHA de départ :
  `origin/dev` **`f1296ae`** (STORY-316, fiscal #62). **Rien en cours chez C** dans ce dépôt : aucune branche ouverte, aucune
  PR, aucune migration en vol, aucune pile.
  - **Dossiers de D** (`src/modules/…` et leurs `application/`, `domain/`, `adapters/` du même nom) : `depots`,
    `livrables-depot`, `paquets-depot`, `completude-depot`, `remuneration`, et le futur coffre des secrets de canal
    (STORY-560). C n'y écrit pas.
  - **Dossiers de C** : `echeances`, `obligations`, `familles`, `qualification`, `paquets`, `redevables`, le futur
    `reglement` ; et, faute d'être nommés par le plan, les autres dossiers déjà là (`auth`, `diagnostics`, `exercices`,
    `habilitations`, `implantations`, `invitations`, `rattachements`, `read-models` hors fichiers communs) : D qui doit y
    toucher le traite comme un fichier commun.
  - **Fichiers communs** (D-L7-2) : `app.module.ts`, le manifeste `declarations`, le contrat OpenAPI, `package.json`, les
    migrations, `read-models/`, les copies du paquet fiscal. Un changement se dit dans la description de la PR, rebasée sur
    `origin/dev` juste avant la fusion, et dans « ⚠ Communs » du journal du groupe **avant** la fusion. **Une seule
    migration en vol** : celui qui en ouvre une le dit, l'autre attend sa fusion.
  - **Paquet fiscal** (D-L7-3) : à C. D demande la recopie ici (le SMIG pour 348), ou la fait dans sa PR en le disant.
  - **Pièges** (voir « Pièges rencontrés ») : gate avec `prospera-recette/docker-compose.fiscal.yml` et une surcouche
    pointant l'archive de la branche ; `test:conformite` sur `mongo-fiscal` en jeu de répliques (scripts `mongo/` en LF) ;
    suite unitaire en `-w 2` ; Dockerfile `# syntax=` à retirer dans la copie archivée quand la VM Docker n'a pas de DNS.

- **→ B (2026-11-25, lot 7, plan de B #848) : `document-service` (= `prospera-ocr-service`, module `ged`)** — décision de
  l'utilisateur du 25/11. Dernier commit de C sur `dev` : **`0716a58`** (STORY-1100, document-service #32). C n'y touche
  plus : aucune story du reste de son lot 6 (1117, 326, 1101, 315, 316) ne l'ouvre. **Rien en cours** : ni branche
  ouverte, ni PR, ni pile Docker.
  - **Livré par C** : STORY-1087 (#30, fonds d'archives du cabinet, plan de classement PERMANENT / ANNUEL, droits
    `ged:*`, chiffrement des pièces du cabinet, quota), STORY-1088 (#31, l'original papier : réceptions, boîtes et
    cotes, sorties, récolement, restitution, recherche dans un fonds), STORY-1100 (#32, mémoire de classement, factures
    comptabilisées rangées au fonds par `comptabilite.facture.inscrite`). Manifeste `ged` **1.3.0**
    (`prospera-stories@f703671`, empreinte épinglée dans `src/socle/manifestes/sources-des-manifestes.ts`).
  - **Demandes encore ouvertes, à B lui-même** (section « Demandes aux autres groupes ») : rôle `CAB_ARCHIVISTE` et
    attribution des droits `ged:*` aux rôles du cabinet chez `auth-service` (D-1087-4 : sans elle, seul un
    `TENANT_ADMIN` a les droits) ; copie du manifeste `ged` 1.3.0 au catalogue. — ✅ **toutes deux servies** (vérifié
    le 25/11 : auth #48/#49, catalogue #74 `1aa17ae`) ; rien d'ouvert ne passe à B.
  - **Nommé pour plus tard** (décisions des fiches, à reprendre dans le lot 7 de B) :
    - destruction approuvée et inscrite au registre (1087 : `conservationAns` est affichée seulement) ;
    - quota de 20 Go par cabinet en alerte seulement, Q-SC-5 encore à l'utilisateur (D-1087-5) ;
    - recherche dans **tous** les fonds du cabinet (D-1088-4) ; pas d'index texte, le texte lu étant chiffré au repos :
      la recherche déchiffre en mémoire 500 pièces au plus, un très gros fonds demandera un index chiffrable (D-1088-6) ;
    - notification par e-mail d'une sortie en retard (l'alerte se lit seulement, `GED_RETARD_TOLERANCE_JOURS`) ;
    - création d'une réception et de ses boîtes non transactionnelle ; deux sorties concurrentes d'une même pièce non
      verrouillées (D-1088-11) ;
    - fin d'exercice prise au 31/12 de l'année de l'exercice, faute de date d'exercice dans la GED (D-1088-7) ;
    - fait de **désinscription** d'une facture : un brouillard abandonné laisse sa copie au fonds (D-1100-3) ;
    - `conservationAns` jamais retenue par la mémoire de classement (D-1100-6) ; une clé par étage, NIF sinon nom
      (D-1100-7).
  - **Pièges** : jouer **tous** les e2e (le recensement de STORY-695, `test/dossier-portee-collaborateur.e2e-spec.ts`,
    tient la liste fermée `PORTEE_DU_CABINET` des 44 routes du cabinet) ; au gate, `minio: ports: !reset []` (port 9001
    pris sur le poste principal) et `mc mb kyc-documents` sur un MinIO neuf (D-1087-14) ; l'empreinte du manifeste se
    calcule sur les octets LF ; avertissement Swagger « Duplicate DTO `ReceptionDto` » à renommer avant de générer des
    types pour un écran.

- **← A (2026-11-24, à la fusion de 328) : `prospera-fiscal-service`** — rendu à C sur `dev` **`0596fc4`** (fiscal #57,
  docs #841 `d38b268`). Patron des anomalies pour 326 et 1101 : code `SIGNALEE` au `CATALOGUE`
  (`domain/obligations/anomalies.ts`), `AnomaliesObligationsService.signaler(...)` / `retirer`, empreinte du fait (la
  même ne rouvre pas une levée), `409 ANOMALIE_BLOQUANTE`, levée `POST /obligations/{id}/anomalies/{code}/levee`,
  dossier de contrôle `GET /exercices/{id}/obligations/anomalies` ; pour 1101, un code de rapprochement
  `bloque: ['A_DEPOSER']`. Restent à faire hors de C : 321, 333, 334.

- **→ D (2026-11-23, lot 6, D-L6-3) : `prospera-sinistres-service` et `prospera-assurance-service`** — derniers commits
  de C sur `dev` : sinistres **`ea1a111`** (STORY-1016), assurance **`8dc3285`** (STORY-1016). C n'y touche plus pendant
  le lot 6. À reprendre par D (plan §6) : `sinistres` lit `provision.changed@1` (D-1016-10), publie
  `sinistres.evaluation.arretee@1` (D-1013-9), lever une alerte bloquante (D-1013-10), la mission d'expertise (FR-61).
  Pièges à lire avant : client Kafka de Confluent (`admin.createTopics` avant `subscribe`, `metadataMaxAge: 10_000`),
  Node 24 pour les tests, « ⚠ Contrats » et « Pièges rencontrés » ci-dessous. `prospera-liaison-assureur-service` n'est
  pas nommé par le plan : C le garde, et le cède à D sur simple demande ici.

- **→ D (2026-11-17) : `prospera-assureur-fictif`** — dernier commit de C sur `dev` : `78ad10c` (STORY-987) ; D l'a
  constatée au rituel de 1046 et tient le dépôt depuis. C continue de jouer ses parcours contre le LC fictif (STORY-1002
  l'a fait) et demande à D toute modification, ici.

## Demandes aux autres groupes

- **→ D (2026-12-02, STORY-1208) : auth-service — le droit de plateforme `parrainage:gerer`** (équipe commerciale de
  la console, dans `perms[]`) — ✅ **servie** (auth #66, `dev` `5173e39`, 02/12 ; docs #1278, `main` `b05f289`) : rôle
  système `PLATFORM_SALES` (« Équipe commerciale ») qui n'a que ce droit, et `PLATFORM_ADMIN` ; recopie de
  `permission.enum.ts` faite par B. Sert 1208 (programme) et, ensuite, 1209 et 1210.
- **→ B (2026-12-02, STORY-1170) : recopier le manifeste `paie` 0.3.0 au catalogue** (sha256 LF `f8a2c067…`,
  prospera-stories `7b20079` ; trois routes de lecture neuves, aucun fait ni droit neuf) — **envoyée** à la fusion
  (paie `dev` `86f1c7d`) ; remplace la recopie de 0.2.0 si elle n'est pas encore faite ; regroupée par B. — ouverte

- **→ B (2026-12-02, STORY-1092) : STORY-1145 peut partir ; recopier le manifeste `paie` 0.2.0** (sha256 LF `8593d74e…`,
  prospera-stories `cc45555`) — **envoyée** à la fusion (forme du fait `paie.periode.cloturee@1`, schéma
  `contrat/schemas/paie.periode.cloturee.json`, paie `dev` `a4e8346`, cas de référence) ; recopie regroupée par B. — ouverte

- **→ D (2026-12-02, STORY-1091) : auth-service — créer et attribuer les droits `paie:*`** — ✅ **servie** (auth #64, `dev`
  `46731c1`, docs #1258) : `paie:salarie:gerer`, `paie:periode:preparer`, `paie:periode:cloturer`, `paie:dossier:consulter`
  hors jeton ; `CAB_ASSOCIE` et `TENANT_ADMIN` les quatre, `CAB_COLLABORATEUR` et `TENANT_USER` tous sauf `cloturer`, ni le
  client ni l'archiviste. Libellés repris des commentaires du manifeste 0.1.0 : relus, conformes.
- **→ B (2026-12-02, STORY-1091) : catalogue — recopier le manifeste `paie` 0.1.0** (sha256 LF `e60d5505…`, prospera-stories
  `566a792`) — **envoyée à la fusion** (SHA de paie-service) ; B regroupe les recopies.
- **→ B (2026-12-02, STORY-1090) : paiement — la créance au créancier « cabinet »** (FE-144 écart 1, plan §6) — **acceptée
  et annoncée par B** (stories #1252, D-1090B-1 → 11 ; code `MNV-1090-honoraire` `bab6ea9`, fusion après ses preuves) :
  contrat confronté le 02/12, aucun écart ; route `{ compteEncaissementId, montantMineur, validiteJours?, payeur? }`, droits
  `paiement:demande:emettre` et `paiement:compte:administrer` demandés par B à D ; recopie des trois schémas à l'octet
  depuis cabinet-service `dev` `3730fcd`. Demande d'origine
  (message à `moneyvibes-apps-f3`, 02/12 ; patron de `facturation.facture.emise` / `facturation.avoir.emis`). (1) Source
  `HONORAIRE` (module `MISSIONS`) servie : consommer `missions.facture.emise@1`, ouvrir la créance `(HONORAIRE, factureId)`
  du `netAPayerMineur` (orgId = `organisationId` du fait : le cabinet est le créancier ; tiers = `dossierId` ; périmètre
  `SOCIETE` ; rien si 0) ; (2) consommer `missions.avoir.emis@1` : réduire de `reductionCreanceMineur` seulement (le crédit
  du client reste chez C) ; (3) consommer `missions.encaissement.saisi@1` : encaissement certain, clé de rejeu
  `encaissementId` (`missions:…`), à garder dans `paiement.encaissement.affecte@1` ; (4) `HONORAIRE` dans l'énumération
  `source` de `paiement.encaissement.affecte` ; (5) `POST /api/v1/creances/sources/HONORAIRE/{factureId}/lien`, jeton du
  membre relayé, `{ compteEncaissementId, montantMineur, validiteJours? }` → 201 `{ demandeId, url, expireLe }` ; refus 409
  `COMPTE_ENCAISSEMENT_ABSENT`, 422 `COMPTE_NON_AUTORISE`, 404 `CREANCE_INTROUVABLE`, 409 `CREANCE_SOLDEE`. Question : quel
  droit et quel module exiger d'un associé de cabinet (par défaut, C relaie le jeton tel quel). Schémas : `contrat/schemas/`
  de cabinet-service à la fusion. En attendant : port `PaiementDuCabinet`, saisie manuelle seule (D-1090-12).
- **→ D (2026-12-02, STORY-1090) : auth-service — trois droits de plus**, joints à la demande « droits `missions:*` » de 1089
  — ✅ **servie** (auth #62, `dev` `1a22a7d`, 02/12) (message du 02/12) : `missions:facture:preparer` (associé, collaborateur, TENANT_ADMIN, TENANT_USER) ;
  `missions:facture:emettre` et `missions:paiement:saisir` (associé et TENANT_ADMIN seulement) ; aucun au client.
- **→ D (2026-12-02, STORY-1089) : auth-service — créer et attribuer les droits `missions:*`** — ✅ **servie** (auth #62,
  `dev` `1a22a7d`, 02/12 : les sept droits, rôles du cabinet) (id de D : en
  attente). Au catalogue des codes de droits et aux rôles (patron de STORY-1158, auth #59 ; signalé par B) :
  `missions:catalogue:gerer` (catalogue, réglages, modèle de lettre) et `missions:mission:envoyer` (envoi, lien, scan
  signé, fin) à l'associé et à TENANT_ADMIN ; `missions:mission:consulter` et `missions:mission:preparer` aussi au
  collaborateur et à TENANT_USER ; aucun au client. Lus hors du jeton (`GET /moi/droits`). Sans eux, personne n'a accès.
- **→ D (2026-12-02, STORY-1089) : notification — l'appelant `cabinet-service` et deux modèles** — ✅ **servie**
  (notification #102, `dev` `e451619`, 02/12 ; l'envoi réel du code est une configuration de cabinet-service) : route
  directe `POST /api/v1/service/envois` (jeton de service, 32 caractères au moins) ; `missions-lien-acceptation` (EMAIL ;
  signataire, cabinet, lien, expireLe) et `missions-code-acceptation` (SMS, porteur de secret ; code, minutes). Sans eux,
  le code répond 503 `ENVOI_DU_CODE_INDISPONIBLE` (le lien est rendu au cabinet, le scan reste possible).
- **→ D (2026-12-02, STORY-1089) : dossier-service — consommer `missions.mission.signee@1`** — **ouverte** (AC-5 de 1089) :
  une preuve de mandat DE PLUS au journal du dossier, `MANDAT_ATTESTE` inchangé ; clé = `dossierId` ; schéma
  `contrat/schemas/missions.mission.signee.json` de cabinet-service.
- **→ B (2026-12-02, STORY-1089) : catalogue — recopier le manifeste `missions` 0.1.0** — **acceptée par B** (à la fin de sa
  STORY-1160, groupée) ; source `main` `2af14fa`, sha256 LF `f96979a443b82637322270ef5c44def4f88fb22d90f7e7092650768b7097cb59`,
  porteur cabinet-service `dev` `2ddbaa0`.
- **→ D (2026-12-01, STORY-1085, D-1085-9) : `notification-service` — l'e-mail de la demande de pièces au client** —
  **ouverte, non bloquante, après le lot 8**. Aujourd'hui `POST …/demandes-pieces` enregistre la demande et l'écran ouvre
  WhatsApp ou la messagerie (`envoi: 'PAR_LE_CABINET'`). Forme proposée : bilan publie un fait
  `financement.pieces.demandees@1` (dossier, destinataire, objet, texte, pièces) que notification consomme pour envoyer
  l'e-mail ; la forme exacte se fixe avec D avant le code.
- **→ B (2026-12-02, STORY-1108) : catalogue — recopier le manifeste `financement` 0.12.0** — groupée (D-L8 « recopie
  groupée »), SHA de bilan `d3ffbde` envoyé ; sha256 `401977879b4f…` (stories `main` `1cd7feb`). Remplace la recopie
  de 0.11.0 si elle n'est pas encore faite. — ouverte
- **→ B (2026-12-02, STORY-1107) : catalogue — recopier le manifeste `financement` 0.11.0** — groupée, SHA de bilan
  `fdda198` envoyé : deux lectures de plus dans `routesLectureSeule` (`…/suivi`, `…/suivi/comparatif`), aucun droit,
  aucun fait ; empreinte `e7835d41…d128`.
- **→ B (2026-12-02, STORY-1086) : catalogue — recopier le manifeste `financement` 0.10.0** — groupée (consigne du
  01/12, 21:30), SHA de bilan `599f723` envoyé : trois lectures de plus dans `routesLectureSeule` (`…/banques/{banqueId}/dossier`,
  `…/dossier/pdf`, `…/dossier/xlsx`), aucun droit, aucun fait ; empreinte `00a70ca2…eab04f6`.
- **→ B (2026-12-01, STORY-1085) : catalogue — recopier le manifeste `financement` 0.9.0** — à l'annonce de la fusion
  (SHA de bilan envoyé) : deux lectures de plus dans `routesLectureSeule` (`…/exigences`, `…/demandes-pieces/message`),
  aucun droit, aucun fait ; empreinte `1eb2b441…f911`.
- **→ D (2026-12-01, STORY-1104, D-1104-14 et 15) : `document-service` — ranger les documents du dossier de financement**
  — **placée → STORY-1213 de D** (01/12, décision de l'utilisateur : n° 5 bis du lot 8 de D, juste après 1176 ; `main`
  `ddaa2f0`, #1146 ; D prévient C quand c'est servi, rien ne change dans le code d'ici là). Avant : en attente côté D (01/12 : D la classe non bloquante et propose d'en faire sa **STORY-1213** — id
  provisoire —, juste après 1176, environ 8 points ; **hors plan : à trancher par l'utilisateur**), non bloquante (1104
  range provisoirement dans bilan ; contrat publié, bilan #198, `7835d04` ; contrat et port `EntrepotDeFichiers` gardés tels quels). Reprend la « → C (21/11) » de A, adressée à D qui
  tient le dépôt au lot 8. (1) Un **rangement interne** (service à service) rattaché au dossier client, **hors du module
  `ged`** : PDF, JPEG, PNG, DOCX, XLSX, 20 Mio, reçu en flux, rien à moitié rangé si l'envoi est coupé ; rend une référence
  stable, les octets à l'identique et l'empreinte. (2) Un **aperçu** : DOCX et XLSX convertis en PDF (le fichier d'origine
  reste celui du téléchargement). (3) Une **URL signée de courte durée** pour l'aperçu. (4) Plus tard (STORY-1109) : le rendu
  DOCX et PDF d'un contenu structuré. Forme côté bilan : port `EntrepotDeFichiers` (`ranger`, `lire`, `retirer`), la
  reprise des octets déjà rangés dans bilan se fera avec l'adaptateur. Id de story à prendre par D dans sa plage.
- **→ B (2026-12-01, STORY-1105, D-1105-11) : `prospera-comptabilite-service` — les mois mouvementés des comptes 52 d'un
  dossier** — **acceptée par B, placée en STORY-1144** (juste après sa 1143 ; 01/12), non bloquante (sans elle, toute relation tombe en `NOUVEAU_CLIENT`, `PAR_DEFAUT`, la plus
  exigeante). Une lecture service à service : pour un dossier client, chaque compte de classe 52 (numéro, libellé) et la
  liste des mois (`AAAA-MM`) qui portent au moins une écriture sur les douze derniers mois. Forme côté bilan : port
  `MouvementsBancairesDuDossier` (`moisMouvementes(dossier, depuis, jusqua)`), un adaptateur HTTP remplacera
  `AucunReleveDesMouvements` sans toucher au contrat. Id de story à prendre par B dans sa plage.
- **→ B (2026-12-01, STORY-1105) : catalogue — recopier le manifeste `financement` 0.4.0** — **acceptée par B** (01/12 : il la recopie à l'annonce de la fusion ; SHA de bilan `5969124` envoyé), non bloquante,
  depuis la copie de 0.3.0 (#99, `16c9995`) : deux lectures de plus dans `routesLectureSeule` (`…/banques`, `…/profil`),
  aucun droit, aucun fait ; source `prospera-stories` `manifestes/financement.manifest.ts` (empreinte à la publication).
- ✅ **→ B (2026-12-01, STORY-1104) : catalogue — recopier le manifeste `financement` 0.3.0** — **servie par B le 01/12**
  (`platform-catalog-service` #99, `dev` `16c9995`, empreinte `b8246f2f…` vérifiée par B). Demande d'origine, non bloquante :
  quatre lectures de plus dans `routesLectureSeule` (aucun droit, aucun fait) ; source `prospera-stories`
  `manifestes/financement.manifest.ts` (sha256 LF `b8246f2f…`).

- **→ D (2026-12-01, STORY-1168) : `dossier-service` (prêté à D) — le miroir des paquets** — **acceptée, placée après
  1171** (D la fait juste après sa STORY-1171, avant 1172, groupée avec la demande de B pour 1142 ; D prévient C à la
  fusion), non bloquante : ajouter `zone-franche-togo@1.1` à `src/modules/pays/paquets-packages.miroir.ts`, patron de l'entrée
  `@1.0` (zone `OHADA`, pays `['TG']`, `packageDans: ['bilan-service']` : la zone franche n'est pas packagée dans
  `balance-service`). `registre-pays.coherence.spec` (garde locale qui lit les dépôts voisins) rougit sur le poste
  jusque-là ; l'image ne la joue pas. Même forme que la demande de B pour 1142.
- **→ B (2026-12-01, STORY-1168) : catalogue — `zone-franche-togo@1.1`** — **acceptée : ordre « d » du lot 8 de B**,
  lancé après la fusion de 1168 et après son ordre « c » (B prévenu de la fusion, session `moneyvibes-apps-f3`) : la
  transcription `src/modules/catalog/referentiels-packages.snapshot.ts` (dix-sept couples, `zone-franche-togo@1.1` après
  `@1.0`, dans l'ordre du registre de `bilan-service`). Non bloquante.
- **⏸ Geste de l'utilisateur (STORY-1168)** : le **dépôt de la version** `zone-franche-togo@1.1` au catalogue
  (`ReferentielVersion`, par un `PLATFORM_ADMIN`) et son **octroi aux organisations en zone franche**. Sans lui, elles
  restent servies en `@1.0` et leurs liasses bloquées par `CASCADE_SOUS_TOTAUX`. Aucune migration d'octrois n'est
  outillée (registre, doctrine de `@2.1`) ; ni B ni C ne la font.

- **→ D (2026-12-01, STORY-1166) : le manifeste `notification` ne liste pas ce que le service consomme depuis 1165 et
  1166** (`manifestes/notification.manifest.ts`, `consomme` : `fiscal.obligation.alerte-echeance` et les cinq `ged.*`) —
  **information**, non bloquante (aucune garde ne compare encore). Et « Money Vibes prévenu » du quota dépassé (D-1166-11),
  si la console le veut.
- **→ D (2026-12-01, STORY-1165) : quatre suites e2e de `prospera-notification-service` rouges sur `dev`** — **ouverte**,
  non bloquante. `envois`, `appel-de-service`, `rail-notification` (`UtilisateurModel` absent des modules de test depuis
  STORY-651) et `health` (faux client Kafka sans `admin().listTopics`) : 68 tests, identiques sur `749b3cd` et après
  1165. Ticket `tickets/TICKET-BACKEND-notification-e2e-rouges.md`. C ne les corrige pas (dépôt de D).

- **→ B (2026-11-27, STORY-566) : recopier au catalogue le manifeste `declarations` 1.1.0** — ✅ **servie par B le
  01/12** (catalogue **#96**, `dev` `19b9763`, avec l'amendement de C7 : voie (b) ; divergence retirée) — fermée. Texte
  d'origine : non bloquante
  (le fiscal ne lit pas le catalogue pour ses droits). Source `manifestes/declarations.manifest.ts` (`main` `3359e91`, blob
  LF sha256 `5adf76d6…d56d`) : droits `fiscalite:declaration:preparer | valider | deposer | regler` (les huit
  `declarations:*` sortent), `publie` + `fiscal.obligation.alerte-echeance`, `fiscal.depot.piece-archivee`. C'est le point (3)
  de la demande de 342 et ton ordre « k » ; D-979-47 (le préfixe des droits du module) est à régler à la recopie. Message
  envoyé. Le paquet révisé (`8da471cc`, balance `1bc539d`) suit la recopie permanente de `dossier-service`.

- **→ D (2026-11-27, STORY-566) : information, aucune action exigée** — l'explication de l'IRPP lit vos lignes de
  rémunération (`RemunerationService.baseDuCalcul`) et votre calcul social de la même version
  (`CalculRemunerationService.calculer`), en lecture ; tant que `DIRIGEANT` part sur `REMUNERATION_GERANT` et que
  `cnss.affiliation.DIRIGEANT` n'est pas au paquet, l'explication d'un dirigeant sort `BLOQUEE` avec vos motifs (question au
  PO ci-dessous). Si un jour l'aiguillage distingue le dirigeant salarié, rien n'est à changer chez C.

- **→ B (2026-11-27, STORY-342) : attribuer le droit `fiscalite:declaration:regler` chez auth-service** — ~~ouverte~~
  **← B : servie** par auth #52 (`dev` `d037506` ; journal de B « Réponses », `main` `ac208c6`) : dans le jeton, à
  `CAB_ASSOCIE` et `CAB_COLLABORATEUR`, jamais à l'archiviste ; (3) le manifeste `declarations` est noté pour sa prochaine
  version (journal de B, « → C »). Employée par STORY-343 (fiscal #94). Texte d'origine :
  **bloquante pour l'usage réel de la route** (pas pour la livraison). fiscal-service le vérifie (`@ExigeDroitFiscal`) sur
  `POST /api/v1/obligations/{id}/reglements` (rapprocher un règlement constaté, FR-F48) ; aucun droit ne l'implique (FR-F59) :
  tant qu'auth ne l'émet pas, la route refuse à tous `403 DROIT_FISCAL_REFUSE` (voulu : plus de compatibilité par le rôle
  depuis 902). Demandé : (1) `TenantPermission.FISCALITE_DECLARATION_REGLER = 'fiscalite:declaration:regler'` (codes
  identiques à l'octet, libellé proposé « Rapprocher le règlement d'une déclaration fiscale ») ; (2) la table d'accès du
  cabinet : **choix par défaut, `CAB_ASSOCIE` et `CAB_COLLABORATEUR`** (au PRD fiscalité §8, c'est la collaboratrice qui
  rapproche ; l'associé garde `valider` et `deposer` seul) ; (3) le manifeste `declarations` : il porte déjà
  `declarations:reglement:preparer`, et ses codes (`declarations:*`) ne sont pas ceux que le service vérifie
  (`fiscalite:declaration:*`) — écart antérieur à 342 ; **choix par défaut** : le noter à la prochaine version du manifeste
  (avec Q-D-34 et le texte du coffre de 560), sans retarder (1) et (2). Prévenu par message.

- **→ B (2026-11-27, STORY-342, puis 344) : recopier le paquet fiscal Togo 2026 dans `dossier-service`** — ✅ **servie
  (`c2915555`)** par B : dossier-service **#62** (`dev` `9541fad`, depuis balance `a931877`, sha256 `c2915555…937c`) ;
  journal de B (prospera-stories #1066, `main` `89f2562`). La recopie reste **permanente** : une révision du paquet se signale
  à B par message (SHA et empreinte), sans rouvrir de ligne ici. Texte d'origine : demande permanente de B
  (27/11), signalée par message. Source : balance-service `dev` `4f75f4e` (#176),
  `src/modules/referentiel/assets/paquet-fiscal-togo-2026.json`, sha256
  **`4959061a28feb884a7efbc77f6249a80b95e6023bba0adc4104075db1a96e3e2`** (LF) ; elle remplace `6eebc02f` (341).
  `reglement.canaux`, `reglement.quittance`, la caisse de la TVA et du solde de TPU ; rien de ce que `dossier-service` lit
  ne change.
- **→ B (2026-11-27, STORY-341) : recopier le paquet fiscal Togo 2026 dans `dossier-service`** — remplacée par la ligne du dessus (342).
  Source : balance-service `dev` `53e1595` (#175), `src/modules/referentiel/assets/paquet-fiscal-togo-2026.json`, sha256
  **`6eebc02f6712feece1913bd62303955ce9741ff1ac5fc58cfe34ab3f15e7baa7`** (LF) ; elle remplace `d620df8b` (340). `reglement.obligations.<CODE>.versement` et `reglement.ordre` ; rien de ce
  que `dossier-service` lit ne change. Prévenu par message.
- **→ B (2026-11-27, STORY-340) : recopier le paquet fiscal Togo 2026 dans `dossier-service`** — remplacée par la ligne du dessus (341).
  Source : balance-service `dev` `e68ae10` (#174), `src/modules/referentiel/assets/paquet-fiscal-togo-2026.json`, sha256
  **`d620df8bf6bf43689f7a263c905965243f133d6a41e90f13290dcb737a33fca6`** (LF) ; elle remplace les versions précédentes (`62563b3c`
  de 339). Bloc neuf `reglement` et une ligne de `aFaire` ; rien de ce que `dossier-service` lit ne change. Prévenu par message.

- **→ B (2026-11-27, STORY-338) : recopier au catalogue le manifeste `comptabilite` 0.6.0** — ✅ **servie par B** (ordre « i »,
  D-L7B-13 : catalogue **#88**, `dev` `e528afc`, annonce stories #1018 ; `copies.json` depuis `prospera-stories@c926f55`, notre
  source `0acfd14` inchangée, avec `ged` 1.11.0 ; droits inchangés ; journal de B « → C (27/11, ordre « i ») »). Code fusionné :
  prospera-comptabilite-service #21 (`58803f5`) ; source `manifestes/comptabilite.manifest.ts` (`prospera-stories@0acfd14`,
  #1007) : `publie` + `comptabilite.facture.desinscrite`, trois routes de lecture neuves (`…/ecritures/{ecritureId}/pieces`,
  `…/pieces/{pieceId}/ecritures`, `…/pieces/justification`) ; droits inchangés. Prévenu par message.
- **→ D (2026-11-27, STORY-338), information pour STORY-337** : la liaison écriture ↔ pièce est servie (comptabilité
  #21). Lire `GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/pieces/justification?comptes=&du=&au=` avec le
  jeton du membre ; `granularite: PIECE` (pièces et montants par compte) ou `COMPTE_PERIODE` + `raison` ; retomber aussi sur
  le compte × période sur 403 `COMPTABILITE_NOT_ENTITLED`, 404, 5xx et délai. Détail : `stories/STORY-338.md`. Prévenu par
  message.
- **→ B (2026-11-26, STORY-324) : la pièce de validation du client dans la GED (`document-service`)** — **information,
  non bloquante**. Depuis fiscal #74 (`060c85c`), le cabinet range l'accord du client (document signé, courriel, capture) dans
  sa GED par `POST /api/v1/ged/cabinet/pieces` (inchangé) ; le fiscal n'en garde que la référence (`gedPieceId`,
  `gedVersion`) et le SHA-256, au format de `ged.piece.recue`. Demandé, sans urgence : (1) une nature « validation du
  client » au plan de classement par défaut du fonds annuel (le cabinet la crée aujourd'hui par `POST …/natures`) ; (2) une
  lecture des métadonnées d'une version par sa référence (`pieceId`, `version` → empreinte, taille, nature, dossier ; sans
  contenu), au jeton du membre, pour que le dossier de contrôle (336) vérifie une référence sans télécharger la pièce.
  **Choix par défaut de C** (D-324-2, D-324-3) : la référence et l'empreinte sont déclarées et attribuées ; le fiscal
  n'appelle pas la GED. Prévenu par message. — ✅ **servie par B** (STORY-1119, document-service **#40**, `dev` `5d060aa` ;
  réponse au journal de B, `main` `c2da232`) : la nature `VALIDATION_CLIENT` au plan de classement du cabinet 2026.2, et
  `GET …/ged/cabinet/pieces/{pieceId}/versions/{version}` (empreinte au format de `ged.piece.recue`, taille, nature, dossier,
  jamais le contenu ; manifeste `ged` 1.10.0). À lire par 336 (D) au jeton du membre.

- **→ D (2026-11-26, STORY-318) : prévenir par e-mail ou dans la cloche à l'approche d'une échéance fiscale
  (`prospera-notification-service`)** — ✅ **servie par C lui-même au lot 8** (STORY-1165, dans le dépôt prêté par D :
  notification #93, `dev` `45fb9e9`, 01/12). Texte d'origine : **Publié depuis fiscal #70 (`dev` `cefbe20`).** Le fiscal produit l'alerte (une par obligation, état
  et échéance applicable) et la publie : **`fiscal.obligation.alerte-echeance`** v1 (forme au « ⚠ Contrats » ;
  `etat` `EN_RETARD_DE_PREPARATION` | `ECHEANCE_DEPASSEE`, `responsable` = identifiant d'utilisateur ou `null`).
  Demandé : la consommer et prévenir le `responsable` (sans responsable : les associés du cabinet). **Choix par défaut de
  C** : l'alerte se lit dans l'application (`GET /api/v1/obligations/alertes`, calendrier) ; aucun message ne part tant
  que notification ne consomme pas le topic. Rien ne bloque 318 ni 319.

- **→ D (2026-11-25, STORY-1022), information** : `soldesChecksum` / `soldesChecksumVersion` (`soldes-v1`) publiés sur
  `balance.created` et `balance.etat.document.change` (balance-service `dev` `d5878be`) ; D-1078-10 peut se faire
  (algorithme et vecteur dans « ⚠ Contrats » et `stories/STORY-1022.md`). Prévenu par message (session
  `moneyvibes-apps-83`).

- **→ B (2026-11-25, STORY-564, mise à jour le 26/11 par STORY-317, 327 et 339) : recopier le paquet fiscal Togo 2026 dans
  `dossier-service`** — **ouverte** (plan du lot 7 §6 : à ta prochaine story sur le service, en LF). **Dernière version
  (STORY-339, 26/11) : prospera-balance-service `dev` `61997fd`, sha256
  `62563b3c9d99a5474a0d41a73de36c0bf3fd6b1fc0c8a984fdc6e85185e94415`** (elle contient les précédentes et ajoute
  `basesLegales`, `irpp.retenueALaSource.reversement.organisme` et la source du crédit de TVA, que `dossier-service` ne lit
  pas ; B prévenu par message, session `moneyvibes-apps-be`). Avant : `effdc4a`, `412770f5…6fd6` (327) (elle contenait les précédentes et ajoutait
  `continuite.reports` et `coherence.tolerances.DSF`, que `dossier-service` ne lit pas : une seule recopie suffit ; B prévenu
  par message, session `moneyvibes-apps-be`). Avant : `44be0c1`, `d0558c54…2465` (564 et `cnss.collecte`). Avant : `dev` `c9e94c6`,
  `src/modules/referentiel/assets/paquet-fiscal-togo-2026.json`, sha256 `bfcc3fc9…c065` ; cible :
  `src/modules/portefeuille/echeance/assets/paquet-fiscal-togo-2026.json` (la copie actuelle, `e8e94c84…dc6`, n'a déjà ni
  `coherence` ni `rapprochementAnnuel`) ; `git -c core.autocrlf=false show origin/dev:<chemin> > <copie>`, puis son
  empreinte notée s'il y en a une. Clés ajoutées seulement (IRPP, CNSS) ; textes de `aFaire` et de `_meta` changés.
  Prévenu par message (session `moneyvibes-apps-5e`).
- **→ D (2026-11-25, STORY-564), information** : 564 fusionnée, 348 débloquée (SHA, empreinte, chemins des clés envoyés
  par message, session `moneyvibes-apps-83`). Un **gérant majoritaire** n'a pas la base d'un salarié (CGI Art. 28 : 20 %
  sur la fraction ≤ 10 M, sans autre abattement ; seul le barème est commun, Art. 75) : le paquet le déclare non couvert
  (`REMUNERATION_GERANT`) et le calcul le bloque (D-564-5). Le calcul annuel est réutilisable
  (`domain/familles/irpp-traitements-salaires.ts`, dossier de C) ; la mensualisation de la retenue reste à 348.

- **→ B (2026-11-25, STORY-1019) : la recette `atelier-balance` doit octroyer `conseil` au cabinet** — **ouverte**.
  Depuis balance-service #166 (`ab4e468`), les routes des scénarios et de la justification exigent l'état publié du
  module `conseil` : l'étape « ⚡ conseil » de `paquets/recette-croisee/recette/atelier-balance.recette.ts` (STORY-100,
  `POST …/fiscal/scenarios`, `…/simuler`, `…/comparatif`, `…/dossier-justification`) reçoit **403
  `CONSEIL_NOT_ENTITLED`** avec un cabinet qui n'a que `balance` et `bilan`. Demandé : `await octroyer(cabinet, 'conseil')`
  après `balance` (le `PUT` de la console diffère ses vérifications tant que `conseil` n'a pas d'adresse, comme
  aujourd'hui). Facultatif : `conseil=http://balance-service:3007` dans `INSTALLATION_SERVICES` (ses deux vérifications
  sont servies : `aucun-scenario-applique`, `gate-conseil`) — le test FR-6 de `cabinet-moteur`, qui prend `conseil` pour
  module « sans adresse », devra alors en prendre un autre (`declarations`). Et pour l'essai : `INSTANCE_ESPACE=ESSAI` sur
  le `balance-service` de l'espace d'essai (KYC non lu). Rien à recopier au catalogue (manifeste `conseil` inchangé).
- **→ A (2026-11-25, STORY-1019), information** : un cabinet sans le module `conseil` reçoit `403 CONSEIL_NOT_ENTITLED`
  sur les scénarios et le dossier de justification (proposer l'option), `ABONNEMENT_EXPIRE` en écriture s'il est en
  lecture seule ; aucun type généré ne change de forme (descriptions 403 seulement).

- **→ B (24/11, STORY-1087)** : dans `auth-service`, créer le rôle **`CAB_ARCHIVISTE`** et attribuer les droits `ged:*`
  selon la matrice du PRD des services du cabinet (§2.3) : `CAB_ASSOCIE` : `ged:fonds:gerer`, `ged:piece:consulter`,
  `ged:sensible:consulter` ; `CAB_COLLABORATEUR` : `ged:piece:consulter` ; `CAB_ARCHIVISTE` : `ged:fonds:gerer`,
  `ged:lot:numeriser`, `ged:piece:indexer`, `ged:versement:verser`, `ged:physique:gerer`, `ged:piece:consulter`,
  `ged:sensible:consulter` (et rien d'un autre module). Sans cela, seul un `TENANT_ADMIN` a ces droits (D-1087-4). —
  ✅ **close le 25/11** : servie par B en STORY-979 (auth #48 `c0f6243`, #49 `b49d8ab`) ; matrice relue par C dans le
  diff (les sept `ged:*`, `CAB_ARCHIVISTE`, hors du jeton).
- **→ B (24/11, STORY-1087, 1088 puis 1100)** : recopier au catalogue le manifeste `ged` — désormais **1.3.0** (code
  fusionné : document-service #30 `1db0a8f`, #31 `9d0cfd3`, #32 `0716a58` ; source `manifestes/ged.manifest.ts`,
  `f703671`). Les 1.1.0 et 1.2.0 n'ont pas à être semées seules. — ✅ **close le 25/11** : catalogue #74 `1aa17ae`
  (STORY-979).
- **→ B (25/11, STORY-326, puis 1101)** : **republier le paquet togo@2026** dans les deux buckets de la recette
  (`referentiel-packages` pour le fiscal, `docker-compose.fiscal.yml:80` ; `referentiel-packages-essai` pour l'essai,
  `docker-compose.recette.yml:369`), puis vérifier que le contrôle de cohérence ne rend plus `NON_EXECUTE`
  `TOLERANCE_ABSENTE`. Empreinte après 326 : `e2230569…` (balance-service #162) ; **à republier dans sa dernière
  version : `5c683d16…`** (balance-service #164, après 1101 et 316), qui porte aussi `rapprochementAnnuel` et
  l'échéance des sociétés par la forme juridique. Ce n'est pas un script de C qui publie : `balance-service` n'écrit pas dans ce bucket, et le
  fiscal lit le pointeur que lui donne l'événement de publication. C n'a pas trouvé l'éditeur ; `prospera-recette` est
  à B. — ~~ouverte~~ **servie par B** (recette #32, `cd62296` sur `dev`, correctif de STORY-1115 ; lu au rituel de
  STORY-1019) : la pile sème elle-même les paquets de balance-service dans les deux catalogues (`npm run pile` avec
  `docker-compose.fiscal.yml`, recettes de l'essai) ; détail au journal de B. À revérifier côté C au prochain gate du
  fiscal (contrôle de cohérence, plus de `TOLERANCE_ABSENTE`).
- **→ B (25/11, STORY-1020)** : recopier au catalogue le manifeste `balance` **1.2.0** (source `manifestes/balance.manifest.ts`,
  contrat de STORY-1020) : une route d'export neuve en `routesLectureSeule` (`…/rapprochement/etat/export`). Elle contient
  la 1.1.0 ci-dessous : une seule recopie suffit. — ouverte.
- **→ B (25/11, STORY-1117)** : recopier au catalogue le manifeste `balance` **1.1.0** (code fusionné :
  balance-service #161 `e968388` ; source `manifestes/balance.manifest.ts`, #842) : deux routes de lecture neuves
  (`…/balances/reference`, `…/balances/resumes`). — ouverte.
- **→ B (24/11, STORY-1100)** : recopier au catalogue le manifeste `comptabilite` **0.5.0** (code fusionné :
  comptabilite-service #20 `e4a53cc` ; source `manifestes/comptabilite.manifest.ts`, `a525d76`) : il publie
  `comptabilite.facture.inscrite`, aucune route neuve. — ✅ **close le 25/11** : catalogue #74 `1aa17ae` (STORY-979).

- **→ B (2026-11-15) : la garde partagée (STORY-937) et `sinistres-service`** — **information**. Le squelette de
  `prospera-sinistres-service` garde ses modules par un port, `EtatDesModules`, alimenté aujourd'hui par
  `entitlement.changed` (D-980-2). Quand la garde partagée de STORY-937 sera publiée dans `prospera-plateforme`, C
  branchera ce port sur l'état publié dans une story de sa plage. Rien à faire chez B, sauf l'annoncer ici comme prévu.
- **→ B (2026-11-15) : le plafond `story_id_high_water_mark` vaut STORY-980** — **information**. C l'a relevé en
  écrivant sa première fiche ; c'est le maximum écrit toutes plages confondues. Les fiches 934 → 979 de B restent
  sous ce plafond : ne pas le faire redescendre en les écrivant.

- **→ B (2026-11-15) : les ports du compose racine pour la recette de l'Atelier** — **ouverte**. Pour fusionner
  STORY-982, C doit rejouer `atelier-balance.recette.ts` sur la pile de `prospera-recette` (projet `grp-c-recette`,
  volumes neufs, images construites depuis des exports d'`origin/dev`, sans lire les checkouts partagés). Cette pile
  publie les ports du compose racine (3001 → 3010, 27017, 6379, 9000, 9001, 18025), tenus par `grp-b` quand elle est
  levée. C a joué une recette pendant une descente de `grp-b` ; `grp-b` s'est relevée pendant la suivante. C attend,
  ne touche pas à votre pile, et avance sur STORY-983 puis STORY-990.
- **→ B (2026-11-15) : la recette d'`origin/dev` ne démarre pas sur une pile NEUVE** — **ouverte** (catalogue et
  recette, dépôts tenus par B). `globalSetup` attend le groupe `platform-catalog-abonnements` ; il n'existe pas tant
  que les topics `paiement.abonnement.echeance.encaissee`, `.impayee` et `.regularise` n'existent pas, et rien ne les
  crée avant le premier abonnement payé. Le client de Confluent ne crée pas un topic en s'y abonnant (`kafkajs` le
  faisait) et ne voit un topic créé plus tard qu'au rafraîchissement des métadonnées (5 minutes). Constaté sur pile
  neuve `grp-c-recette` : « La pile de recette n'est pas prête : platform-catalog-service : le groupe Kafka
  platform-catalog-abonnements n'existe pas ». C l'a contourné sur sa pile jetable en créant les trois topics à la
  main. Correctif possible, celui de C (STORY-990, ocr #25 : `src/kafka/supervision-consommateur.util.ts`) : créer
  les topics abonnés absents avant `subscribe` **et** passer `metadataMaxAge: 10_000` au consommateur ; l'un sans
  l'autre ne suffit pas (291 s → 6,9 s mesurés). **Même risque** pour tout consommateur migré vers Confluent
  (paiement, notification…).
- **→ B (2026-11-15) : `prospera-plateforme`, deux points** — **ouverte**. (1) `npm ci` échoue : le `package-lock.json`
  ne connaît pas l'espace de travail `@prospera/garde-etat-publie` (« Missing: @prospera/garde-etat-publie@1.0.0
  from lock file ») ; C a installé sans réécrire le verrou. (2) Le `npm test` et le `typecheck` racines ne lisent pas
  `champs-sensibles/`, `classification-sante/` (STORY-983) ni `contrats/assurance/` (STORY-984) ; ajouter
  `"champs-sensibles/test/**/*.test.ts" "classification-sante/test/**/*.test.ts" "contrats/assurance/test/**/*.test.ts"`
  au script `test`, et leurs `src`, `test`, `scripts` à l'`include` du `tsconfig.json` racine. D'ici là, chaque
  dossier a son `package.json` et se teste seul.

- **→ B (2026-11-16) : recopier deux manifestes amendés au catalogue** — `manifestes/liaison-assureur.manifest.ts`
  (consomme `sinistres.dossier.changed@1`) et `manifestes/assurance.manifest.ts` (consomme
  `liaison-assureur.fraicheur.changed@1`) ont changé sur `main` (amendement d'AD-16, D-991-2 tranchée par
  l'utilisateur, D-993-2). Si la garde des manifestes du catalogue (`scripts/manifestes/garde.mjs`) compare aux
  sources de `prospera-stories`, elle rougira jusqu'à la recopie. C recopie de son côté ceux de ses services.

- **→ B (2026-11-17) : recopier le manifeste `expertises` amendé au catalogue** — `manifestes/expertises.manifest.ts`
  a changé sur `main` (`50883fa`, PR #630, STORY-1014 : une route de lecture seule de plus,
  `GET /api/v1/expertises/experts/{expertId}`). Même remarque que ci-dessus. — ouverte

- **→ B (2026-11-17) : recopier le manifeste `sinistres` amendé au catalogue** — `manifestes/sinistres.manifest.ts` a
  changé sur `main` (`7bba9ca`, PR #643, STORY-1013 : une route de lecture seule de plus,
  `GET /api/v1/sinistres/dossiers/{id}/evaluations`). Même remarque que ci-dessus. — ouverte

## Réponses aux demandes reçues

- **← D (07/12, MNV-1188 : canal de notification en minuscules dans cabinet-service)** — **servie (07/12)** :
  cabinet #3, `dev` `e459ba2` ; l'appel à notification envoie `email` et `sms`, le domaine garde `EMAIL` et `SMS`
  (D-1089-27, fiche 1089 « Correctif du canal »).
- **← A (29/11, FE-145, STORY-1091 et 1092)** — **servie par 1092 (02/12)** pour les points restants : (1) barème et
  méthode mensuelle portés `A_CONFIRMER` au référentiel et au bulletin ; (2) un seul calcul : copie épinglée de
  `calcul-social.ts` (D-1092-1) ; les retenues d'avantages en nature (Art. 26, 3°) restent hors calcul ; (3) plancher du
  SMIG appliqué au mois partiel, règle de 348, à confirmer (D-1092-6) ; (4) la fiscalité reçoit le nombre de personnes à
  charge seul (D-1092-14) ; (5) numéro à la clôture, PDF et livre PDF et Excel figés avec empreinte (D-1092-8, 9). Écart
  à l'AC-6 de FE-145 : l'avantage en nature entre au brut et sort du net (D-1092-5). Servie d'abord en partie par 1091 (02/12), réponse point par point en
  D-1091-19 : (1) barème et méthode du mois avec 1092, statut porté ; (2) un seul calcul : 1092 (copie épinglée de
  `calcul-social.ts` recommandée) ; (3) mois partiel : prorata des jours calendaires, modifiable (D-1091-11), plancher du
  SMIG avec 1092 ; (4) `personnesACharge` gardé en nombre seul (D-1091-6) ; (5) numéro, PDF et livre : 1092. Contrat :
  routes sous `/api/v1/paie`, celles d'un salarié ou d'une période sous le dossier (D-1091-5) ; refus nommés dans la fiche.
- **← A (30/11, AP-50 → AP-53) point 3** — **servie en partie par 1091 (02/12)** : la paie lit le référentiel par un port
  (`ReferentielSocial`), aujourd'hui le paquet fiscal (empreinte rendue avec chaque lecture, D-1091-16), aucun taux dans le
  code ; `social-tg` et le nom gardé au bulletin clôturé : avec 1092 et AP-53.
- **← A (29/11, FE-144, STORY-1089 et 1090)** — **servie en partie par 1089 (02/12)** : (1) règles publiées : TVA par ligne
  au franc, demi supérieur (`(HT × taux + 50) div 100`), résumé des honoraires par cadence (D-1089-7, 19) ; le reste
  (imputations, échéance d'abonnement, lot) avec 1090 ; (2) le fait `missions.mission.signee@1` (D-1089-15 ; consommation
  par dossier-service demandée à D) ; (3) la lettre en PDF figé (octets et SHA-256) rendue par cabinet-service (D-1089-11) ;
  la facture avec 1090. Contrat : routes sous `/api/v1/cabinet`, celles d'une mission **sous le dossier** (D-1089-6), refus
  nommés dans la fiche (D-1089-12).
- **← A (30/11, AP-50 → AP-53) point 2** — **servie par 1089 (02/12)** : cabinet-service lit la version de base (2026.1,
  copie datée par un port que la console alimentera), garde la version de base et celle du modèle du cabinet dans chaque
  lettre figée, sert la liste des vingt informations (`GET /cabinet/modele-lettre/informations`) et refuse une
  information inconnue (D-1089-9).
- **← B (2026-12-02) : l'unité des montants de la liasse** (question de C, STORY-1086) — B : ce sont des **unités
  mineures** (× 10², `EXPOSANT_APPLIQUE` = 2 dans balance-service, `EXPOSANT_RENDU` = 2 dans bilan, D-490-5).
  ✅ **Appliquée par STORY-1107 (D-1107-13)** : le module `financement` convertit une seule fois, aux ports qui lisent le
  Bilan.
- **← A (2026-11-30, bloc console AP-50 → AP-53, point 1) : publier la version 1 des exigences bancaires et la lire** —
  ✅ **servie par STORY-1085** (bilan #205, `174d6bb`) : la 1.0 « banque générique UEMOA » est une donnée datée de bilan
  (`exigences/referentiel-v1.ts`), lue par le port `SourceDesExigencesBancaires` ; un dossier garde la version lue à
  l'ajout de la banque. Conditions confirmées : `SI_MATERIEL`, `SI_CA_A_JUSTIFIER` ; `SI_JEUNE_SOCIETE` devient
  `SI_DISPONIBLE` (D-1085-4). Libellés « exercice N-1 » rendus avec l'année. Restent à la console (A, B) : le référentiel
  éditable au catalogue et l'adaptateur qui remplacera `ExigencesPublieesParBilan`.
- **← B (2026-12-01, STORY-1147, catalogue #94, journal de B « Demandes » #1110) : le manifeste `declarations` 1.1.0
  refusé par C7** (`MANIFESTE_INVALIDE`, « droit hors du module » : ses droits `fiscalite:declaration:*`, D-979-47) —
  ✅ **servie par B** (ordre « c » de son lot 8, suite de STORY-979 : catalogue **#96**, `dev` `19b9763` ; annonce
  stories #1116, `main` `6b1c198`, livraison `a0fa211`) : C7 accepte le préfixe rattaché au module par
  `MODULES_DU_PREFIXE`, `declarations` 1.1.0 recopié, divergence retirée. Texte d'origine :
  **décision de la session de groupe de C : voie (b)**, amender C7 chez B. Le manifeste **garde**
  `fiscalite:declaration:*` : ce sont les codes que la garde du fiscal vérifie et qu'auth attribue (auth #52) ; revenir à
  `declarations:*` (voie a) casserait la garde ou demanderait un second jeu de droits. Forme proposée : C7 accepte un
  droit dont le **préfixe est rattaché au module** par une table fermée `MODULES_DU_PREFIXE` (`fiscalite` →
  `declarations`, `fiscalite`) ; tout autre préfixe étranger reste refusé. En attendant, la 1.0.0 reste au catalogue avec
  la divergence déclarée (`divergences.json`). **B l'a acceptée et placée lui-même** (D-L8B-2 : suite de STORY-979, ordre
  « c » de son lot 8, avant STORY-1148), puis recopie de `declarations` 1.1.0 au catalogue ; **B prévient C à la fusion**.
  Rien à faire chez C d'ici là (le fiscal ne lit pas le catalogue pour ses droits).

> Entrées d'avant le lot 8 : archivées le 2026-12-01 dans `coordination/journal-groupe-C-archives.md`
> (§ « Réponses aux demandes reçues »).

## ⚠ Communs

> Lot 7, D-L7-2 : un fichier commun de `prospera-fiscal-service` (`app.module.ts`, manifeste `declarations`, contrat
> OpenAPI, `package.json`, migrations, `read-models/`, copies du paquet, et tout fichier d'un dossier de D) ne change que
> dans une PR qui le dit, rebasée sur `origin/dev` juste avant la fusion, et annoncée ici **avant** la fusion. Une seule
> migration en vol sur le service.
>
> Lot 8, D-L8-1 : même règle dans `prospera-bilan-service`, partagé par dossier avec B (C : `modules/financement`, le
> moteur du prévisionnel `modules/bilan/projection/`, les paquets de la zone franche ; B : la copie du plan de comptes
> de 1142, la part « résultat fiscal » du jeu d'états de 1163). Commun : le socle, `app.module.ts`, le manifeste,
> l'OpenAPI, `package.json`, les migrations, `read-models/`, les copies de référentiels, le générateur et le registre
> des paquets ; message à B (`moneyvibes-apps-39`) à chaque annonce.

- **2026-12-07 (STORY-1211), ANNONCÉ avant le code et la fusion** — `prospera-paiement-service` (à B ; C y tient `modules/parrainage` et `domain/parrainage`, D-L8-13) : **sept fichiers communs** (le septième, `src/modules/abonnements/schemas/prolongation.schema.ts`, ajouté le 07/12 pour la condition 2 de B, D-1211-14), la prolongation d'un contrat (D-L8-13, D-1211-1, D-1211-2) : **`src/domain/abonnement/prolongation.ts`** (neuf, pur : n mois ajoutés à une échéance, quantième rabattu, bornes 1 → 24, origines fermées `PARRAINAGE_PARRAIN`, `PARRAINAGE_FILLEUL`) ; **`src/application/abonnements/prolonger-le-contrat.usecase.ts`** (neuf, et sa spec : lit le contrat actif, prolonge par une mise à jour conditionnelle dans une `EcritureDArgent`, avec l'écriture de l'appelant dans la même transaction) ; **`src/application/abonnements/contrats-d-abonnement.service.ts`** (méthode `prolonger`, filtre `statut: ACTIF` + échéance lue, patron d'`avancerLEcheance`) ; **`src/application/abonnements/traces-d-abonnement.ts`** (acte `ABONNEMENT_PROLONGE` sur la chaîne `ABONNEMENT`, topic `paiement.abonnement.prolonge`, `faitsDeProlongation`) ; **`src/modules/abonnements/abonnements.module.ts`** (le cas d'usage fourni et exporté ; `ParrainageModule` importe `AbonnementsModule`) ; **`contrat/schemas/paiement.abonnement.prolonge.json`** (neuf : schéma fermé du fait @1, registre de STORY-965). B accepte (07/12) sous quatre conditions, D-1211-13 → 16 : manifeste `paiement` 1.6.0 (`publie` + `paiement.abonnement.prolonge@1`) ; une prolongation par (origine, référence), index unique dans la transaction ; course avec `avancerLEcheance` relue et réessayée, trois essais au plus, jamais perdue en silence ; créances déjà émises inchangées. `app.module.ts`, la configuration et les listes des gardes (minuteries, consommateurs supervisés, surfaces, gate) ne bougent pas : l'application des crédits est une étape de plus de la veille des validations de 1210. PR rebasée sur `origin/dev` juste avant la fusion ; message à B (`moneyvibes-apps-62`) avant le code, SHA à la fusion.
- **FUSIONNÉ (2026-12-07, prospera-paiement-service#133, `dev` `010c0e5`)**, conforme à l'annonce (sept fichiers communs), plus un huitième annoncé à B par message avant la fusion, sans opposition : `src/audit/piste-opposable.invariant.spec.ts` (l'inventaire fermé `ECRITURES_DARGENT` gagne `prolonger-le-contrat.usecase.ts`, D-1211-19). B prévenu avec le SHA ; ses quatre conditions tenues (D-1211-13 → 16) ; signalé : l'index unique partiel « un contrat ACTIF » de `abonnement.schema.ts` n'est jamais posé (même nom généré que l'index simple du champ, D-1211-17) ; B le corrige après la fusion, puis C retire la tolérance.
- **FUSIONNÉ (2026-12-07, prospera-paiement-service#132, `dev` `a9b95fc`)**, conforme à l'annonce (deux fichiers communs). B prévenu avec le SHA ; sa condition (consommateur idempotent au rejeu complet) est tenue par D-1210-14.
- **2026-12-06 (STORY-1210), ANNONCÉ avant le code et la fusion** — `prospera-paiement-service` (à B ; C y tient `modules/parrainage` et `domain/parrainage`, D-L8-13) : **deux fichiers communs**, tous deux des inventaires fermés des gardes de B : **`src/application/ecriture-argent/ecriture-argent.invariant.spec.ts`** (la liste `PORTEURS_DE_MINUTERIE` gagne `modules/parrainage/veille-des-validations.service.ts` — la minuterie qui choisit les parrainages échus à J+30 et délègue la décision ; l'échéance vit en base, rien en mémoire, aucun fait d'argent ; D-1210-11) et **`src/kafka/consommateurs-supervises.invariant.spec.ts`** (la liste des consommateurs gagne `modules/parrainage/premiers-paiements-consumer.bootstrap.ts` — groupe `paiement-parrainage`, qui lit le fait `paiement.abonnement.echeance.encaissee` du service lui-même pour dater le premier paiement d'un cabinet, D-1210-2 ; il hérite de `ConsommateurReadModel`). `app.module.ts`, `configuration.ts` et `env.validation.ts` ne bougent pas. Créances et soldes lus par `CreancesProjetees` et `SoldesDeCreances` (aucun fichier de B modifié pour cela). Aucun fait, aucun manifeste : rien à recopier. PR rebasée sur `origin/dev` juste avant la fusion ; message à B (`moneyvibes-apps-62`).
- **FUSIONNÉ (2026-12-06, prospera-paiement-service#131, `dev` `ca06a94`)**, conforme à l'annonce (deux fichiers communs). B prévenu avec le SHA.
- **2026-12-02 (STORY-1209), ANNONCÉ avant le code et la fusion** — `prospera-paiement-service` (à B ; C y tient `modules/parrainage` et `domain/parrainage`, D-L8-13) : **deux fichiers communs**, tous deux des inventaires fermés des gardes de B : **`src/modules/read-models/guards/acces-paiement.invariant.spec.ts`** (l'invariant de STORY-239 « aucun contrôleur métier sans `@RequiresPaiementAccess()` » gagne une liste fermée d'exceptions, un seul fichier : `modules/parrainage/rattachement.controller.ts`, les routes du filleul, avec sa raison — un cabinet qui vient de naître n'a ni KYC approuvé ni module `paiement` ; jeton et e-mail vérifié restent exigés ; D-1209-3) et **`src/modules/surfaces-plateforme.invariant.spec.ts`** (l'inventaire des surfaces de la plateforme gagne `parrainage/console-de-parrainage.controller.ts`). `app.module.ts` ne bouge pas. Le module lit aussi, en lecture seule, les contrats d'abonnement, les créances d'échéance et leur solde (`SoldesDeCreances`, import d'`EncaissementsModule`) pour savoir si le premier paiement est fait (D-1209-4) : aucun fichier de B modifié pour cela. PR rebasée sur `origin/dev` juste avant la fusion ; message à B (`moneyvibes-apps-62`).
- **FUSIONNÉ (2026-12-02, prospera-paiement-service#130, `dev` `d20459e`)**, conforme à l'annonce complétée (trois
  fichiers communs). B prévenu avec le SHA.
- **2026-12-02 (STORY-1208), ANNONCÉ avant la fusion** — `prospera-paiement-service` (à B ; C y tient `modules/parrainage` et `domain/parrainage`, D-L8-13) : deux fichiers communs touchés : **`src/app.module.ts`** (import de `ParrainageModule`, une ligne au tableau `imports`) et **`src/modules/surfaces-plateforme.invariant.spec.ts`** (l'inventaire fermé des surfaces de la plateforme gagne `parrainage/programmes-de-parrainage.controller.ts`, complété le 02/12 avant la fusion) ; puis, avant la fusion, un troisième : **`src/application/ecriture-argent/ecriture-argent.invariant.spec.ts`** (la liste fermée `PORTEURS_DE_MINUTERIE` gagne `modules/parrainage/veille-des-codes.service.ts`, avec sa justification : elle ne date aucun fait). PR rebasée sur `origin/dev` juste avant la fusion ; message à B (`moneyvibes-apps-62`).
- **FUSIONNÉ (2026-12-02, prospera-cabinet-service#2, `dev` `3730fcd`)**, conforme à l'annonce, plus
  `DOSSIERS_SOUS_GARDE` (`modules-heberges.ts`) et l'invariant des dossiers (`invariants.spec.ts`). D prévenu avec le SHA.
- **2026-12-02 (STORY-1090), ANNONCÉ avant la fusion** — `prospera-cabinet-service` (D-L8-2 : C tient le socle, D entre
  par dossier) : le socle gagne `RegistreDesDossiers.portefeuille(membre, organisation)` (les dossiers du portefeuille,
  même règle que `dansLaPortee`) ; `app.module.ts` importe `HonorairesModule` ; configuration et validation de
  `PAIEMENT_SERVICE_URL` (facultative) et `HONORAIRES_VEILLE_MINUTES` ; `topics.ts` (trois faits) ; copie du manifeste
  0.2.0 et `ORIGINE.json` ; README (le contrat de facture pour D). Aucune dépendance neuve. PR rebasée sur `origin/dev`
  juste avant la fusion ; D prévenu avec le SHA.
- **FUSIONNÉ (2026-12-02, prospera-bilan-service#209, `dev` `6e58956`, rebasé sur `origin/dev` `d3ffbde`, qui
  n'avait pas bougé)**, conforme à l'annonce : `export/modele-analyse.ts` (neuf), `export.service.ts`, et leurs specs ;
  `montant.ts` inchangé. B prévenu avec le SHA.
- **2026-12-02 (STORY-1086, AC-3), ANNONCÉ avant la fusion** — bilan : **`modules/bilan/export`** (commun, accord de
  B du 02/12), PR séparée, rebasée sur `origin/dev` juste avant la fusion. **Ajout seul** : un fichier neuf
  `export/modele-analyse.ts`, et dans `export.service.ts` l'analyse du même jeu (`AnalyseService.analyserJeu`, la
  version exportée ou le brouillon) ajoutée **après** les sections de `modeleLiasse`, qui ne changent pas. Deux
  sections : ratios et délais en texte, puis montants en colonne `MONTANT`. `montant.ts` reste le seul diviseur : les
  montants de l'analyse y entrent en unités mineures, sans seconde division. Une analyse en échec ne fait pas échouer
  l'export : sa section le dit. `AnalyseService` est injecté en `@Optional` (déjà fourni par `BilanModule`). Aucune
  route, aucun contrat, aucune dépendance, aucune migration ; le prévisionnel ne change pas. B prévenu.
- **FUSIONNÉ (2026-12-02, prospera-bilan-service#208, `dev` `d3ffbde`, sur `origin/dev` `fdda198`, qui n'avait pas
  bougé)**, conforme à l'annonce : copie du manifeste 0.12.0 et `ORIGINE.json`. B prévenu.
- **2026-12-02 (STORY-1108), ANNONCÉ avant la fusion** — bilan : la **copie du manifeste** `financement` 0.12.0
  (`src/vendor/manifestes/financement.manifest.ts` et `ORIGINE.json`, recopiés à l'octet de `prospera-stories`). Aucun
  contrôleur neuf (les routes rejoignent `FinancementSuiviController`), aucune dépendance, aucune migration (les
  conditions vivent dans `suiviBanques`, lues depuis l'offre si elles manquent), aucune collection neuve,
  `audit.enums.ts` inchangé (D-1108-15). B prévenu.
- **FUSIONNÉ (2026-12-02, prospera-bilan-service#207, `dev` `fdda198`, sur `origin/dev` `599f723`, qui n'avait pas
  bougé)**, conforme à l'annonce : copie du manifeste 0.11.0 et `ORIGINE.json`, comptes de contrôleurs 35 et 23, 40 et
  35 nichés. `montant.ts` importé, pas modifié. B prévenu.
- **2026-12-02 (STORY-1107), ANNONCÉ avant la fusion** — bilan : la **copie du manifeste** `financement` 0.11.0
  (`src/vendor/manifestes/financement.manifest.ts` et `ORIGINE.json`, recopiés à l'octet de `prospera-stories`) ; les
  **comptes de contrôleurs** gardés (contrôleur neuf `FinancementSuiviController`, les nombres seulement). L'unité des
  montants (D-1107-13) **importe** `EXPOSANT_RENDU` de `modules/bilan/export/montant.ts` sans le modifier (seul diviseur
  côté export). Aucune dépendance neuve, aucune migration (`suiviBanques` et `revisionSuivi` du dossier, lus vides s'ils
  manquent), aucune collection neuve, `audit.enums.ts` inchangé (D-1107-17). B prévenu.

- **FUSIONNÉ (2026-12-02, prospera-bilan-service#206, `dev` `599f723`, rebasé sur `origin/dev` `174d6bb`)**, conforme
  à l'annonce ; comptes de contrôleurs 34 et 22, 39 et 34 nichés. B prévenu.
- **2026-12-01 (STORY-1086), ANNONCÉ avant la fusion** — bilan : la **copie du manifeste** `financement` 0.10.0
  (`src/vendor/manifestes/financement.manifest.ts` et `ORIGINE.json`, recopiés à l'octet de `prospera-stories`) ;
  `modules/bilan/bilan.module.ts` **exporte `AnalyseService`** (une ligne, lu par le port `AnalyseDuDossier`, D-1086-12) ;
  les **comptes de contrôleurs** gardés (contrôleur neuf `FinancementDossierBanqueController`, les nombres seulement).
  Aucune dépendance neuve, aucune migration (champs `dossiersBanque` et `revisionDossiersBanque` du dossier, lus vides
  s'ils manquent), aucune collection neuve. B prévenu.
- **FUSIONNÉ (2026-12-01, prospera-bilan-service#205, `dev` `174d6bb`, rebasé sur `origin/dev` `487d70c`)**, conforme
  à l'annonce ; les comptes de contrôleurs sont quatre nombres d'un même fait (33 et 21 ; 38 et 33 nichés, D-1085-15). B prévenu.
- **2026-12-01 (STORY-1085), ANNONCÉ avant la fusion** — bilan : la **copie du manifeste** `financement` 0.9.0
  (`src/vendor/manifestes/financement.manifest.ts` et `ORIGINE.json`, recopiés à l'octet de `prospera-stories`) ; les
  deux **comptes de contrôleurs** gardés passent à 33 et 38 (contrôleur neuf `FinancementExigencesController`, les deux
  nombres seulement). Aucune dépendance neuve, aucune migration (champs `exigences` et `revisionExigences` du dossier,
  `dateDocument` d'un document : lus vides s'ils manquent), aucune collection neuve. B prévenu.
- **FUSIONNÉ (2026-12-01, prospera-bilan-service#204, `dev` `487d70c`, rebasé sur `origin/dev` `4ae9150`)**, conforme à
  l'annonce et à son complément (copie du manifeste 0.8.0, deux comptes de contrôleurs). B prévenu.
- **2026-12-01 (STORY-1109), ANNONCÉ avant la fusion** — bilan : la **copie du manifeste** `financement` 0.8.0
  (`src/vendor/manifestes/financement.manifest.ts` et `ORIGINE.json`, recopiés à l'octet de `prospera-stories`). Aucune
  dépendance neuve (`package.json` et lockfile inchangés : Word écrit par le module, PDF par `pdfkit`), aucune migration
  (champ `redaction` du dossier, lu vide s'il manque), aucune collection neuve. B prévenu.
  **Complément (01/12, avant la fusion)** : les deux comptes de contrôleurs gardés passent à 32 et 37
  (`test/bilan-dossier-portee-collaborateur.e2e-spec.ts`, `src/modules/read-models/guards/dossier-scope.invariant.spec.ts`),
  pour le contrôleur neuf `FinancementRedactionController` — les deux nombres seulement.
- **FUSIONNÉ (2026-12-01, prospera-bilan-service#203, `dev` `4ae9150`, sur `origin/dev` `afcc941`, qui n'a pas bougé)**,
  conforme à l'annonce (migration au démarrage `RepriseDesFichiersFinancement`, OpenAPI, quatre e2e du financement,
  `test/utils/faux-document-service.ts`). B prévenu.
- **2026-12-01 (STORY-1104 bis), ANNONCÉ avant la fusion** — bilan : une **migration au démarrage** dans
  `modules/financement` (`RepriseDesFichiersFinancement`, D-1104-28 : reprise des octets de `fichiers_financement` vers
  `document-service`, rejouable ; écrit `documents_financement.stockage`, retire les morceaux repris) — **B consulté le
  01/12 : aucune autre migration en vol** ; l'OpenAPI (paramètre `forme`, deux réponses `503`) ; les quatre e2e du
  financement dont l'entrepôt en mémoire publie son `fournisseur`. PR rebasée sur `origin/dev` juste avant la fusion.
- **FUSIONNÉ (2026-12-01, prospera-bilan-service#202, `dev` `afcc941`, sur `origin/dev` `88bad83`, qui n'a pas bougé
  pendant les preuves ; head `8a08ed8`, arbre identique)**, conforme aux annonces (communs : `bilan.module.ts`, gardes de
  compte 36/31 et 31/19, `openapi-schemas-uniques.invariant.spec.ts`, copie du manifeste 0.7.0 et `ORIGINE.json`). Aucune
  migration. B prévenu avec le SHA ;
- **COMPLÉTÉ (2026-12-01, STORY-1111), avant la fusion** — un commun de plus : `src/openapi-schemas-uniques.invariant.spec.ts`
  (la forme de `ValeurIndicateurDetteDto` gagne `verdict`, D-1111-21). PR de code : bilan #202, sur `origin/dev` `88bad83`. B prévenu ;
  **ANNONCÉ (2026-12-01, STORY-1111), avant le code** — branche `MNV-1111` de `prospera-bilan-service` (départ
  `origin/dev` `88bad83`), rebasée sur `origin/dev` juste avant la fusion. **Aucune migration** (champs neufs du dossier
  absents ⇒ `null`), aucune dépendance. Communs touchés : **`src/modules/bilan/bilan.module.ts`** (exporte
  `JeuHypothesesService` : la projection construite et le prudent créent un jeu du prévisionnel ; une ligne) ; les
  **gardes de compte** des contrôleurs nichés (`read-models/guards/dossier-scope.invariant.spec.ts`,
  `test/bilan-dossier-portee-collaborateur.e2e-spec.ts` : `FinancementAidesController`) ; **`src/vendor/manifestes/
  financement.manifest.ts`** et **`ORIGINE.json`** (copie à l'octet de 0.7.0). Le moteur du prévisionnel
  (`modules/bilan/projection/projection.service.ts`, dossier de C) gagne le simulateur, `projeterAvecEmprunts` inchangé au
  franc. B prévenu.

- **FUSIONNÉ (2026-12-01, prospera-bilan-service#201, `dev` `88bad83`, sur `origin/dev` `90491ad`, qui n'a pas bougé
  pendant les preuves ; head `9214287`, arbre identique)**, conforme à l'annonce (communs : gardes de compte 35/30 et 30/18,
  copie du manifeste 0.6.0 et `ORIGINE.json`). Aucune migration. B prévenu avec le SHA ;
  **ANNONCÉ (2026-12-01, STORY-1110), avant le code** — branche `MNV-1110` de `prospera-bilan-service` (départ
  `origin/dev` `90491ad`), rebasée sur `origin/dev` juste avant la fusion. **Aucune migration**, aucune dépendance (exceljs
  est déjà au service). Communs touchés : `src/modules/financement/financement.module.ts` est à C, mais les **gardes de
  compte** des contrôleurs nichés le sont (`read-models/guards/dossier-scope.invariant.spec.ts` 35 et nichés 30 ;
  `test/bilan-dossier-portee-collaborateur.e2e-spec.ts` 30, hors consolidation 18 : `FinancementTresorerieController`) ;
  **`src/vendor/manifestes/financement.manifest.ts`** et **`ORIGINE.json`** (copie à l'octet de 0.6.0). Le dossier
  `modules/bilan/projection/` n'est que lu. B prévenu.

- **FUSIONNÉ (2026-12-01, prospera-bilan-service#200, `dev` `90491ad`, sur `origin/dev` `5969124`, qui n'a pas bougé
  pendant les preuves ; head `40d41aa`, arbre identique)**, conforme aux annonces (communs : gardes de compte 34/29 et 29/17,
  copie du manifeste 0.5.0 et `ORIGINE.json`, `config/configuration.ts`). Aucune migration. B prévenu avec le SHA ;
  **ANNONCÉ (2026-12-01, STORY-1106), avant le code** — branche `MNV-1106` de `prospera-bilan-service` (départ
  `origin/dev` `5969124`), rebasée sur `origin/dev` juste avant la fusion. **Aucune migration** (le texte `garanties` reste
  en place, lu ; les garanties structurées sont un champ neuf, absent ⇒ liste vide), aucune dépendance, aucun module Nest
  neuf. Communs touchés : les **gardes de compte** des contrôleurs nichés (`read-models/guards/dossier-scope.invariant.spec.ts`
  34 et nichés 29 ; `test/bilan-dossier-portee-collaborateur.e2e-spec.ts` 29, hors consolidation 17 :
  `FinancementGarantiesController`) ; **`src/vendor/manifestes/financement.manifest.ts`** et **`ORIGINE.json`** (copie à
  l'octet de 0.5.0). Le module `financement` lit la raison sociale dans le read-model `dossiers_dossier` (déjà enregistré
  en lecture par 1105), sans toucher à `read-models/`. B prévenu. **Complément (01/12, avant la fusion, D-1106-23)** :
  **`src/config/configuration.ts`** (clé `comptabiliteService`, ajout seul : `COMPTABILITE_SERVICE_URL`, défaut
  `http://comptabilite-service:3420/api/v1`, `COMPTABILITE_SERVICE_DELAI_MS`) — l'adaptateur HTTP réel des mois
  mouvementés des comptes 52 (STORY-1144 de B) remplace « aucune source » derrière le port de 1105. B prévenu.

- **FUSIONNÉ (2026-12-01, prospera-bilan-service#199, `dev` `5969124`)**, conforme à l'annonce. Migration éprouvée
  sur un vrai Mongo (deux démarrages, même résultat). B prévenu avec le SHA ;
  **ANNONCÉ (2026-12-01, STORY-1105), avant le code** — branche `MNV-1105` de `prospera-bilan-service` (départ
  `origin/dev` `7835d04`), rebasée sur `origin/dev` juste avant la fusion. **Une migration de données** (la seule en vol
  sur bilan : B n'en a pas annoncé) : `MigrationBanquesMultiples`, dans le dossier de C (`modules/financement`), lancée au
  démarrage, idempotente, `banque` → `banques[0]` sur `dossiers_financement` et `versions_dossier_financement` (D-1105-17).
  Communs touchés : **`read-models/`** (`schemas/dossier-dossier.schema.ts`, `dossier-payload.util.ts` et leurs specs :
  `dateCreation` projetée, ajout seul, absente ⇒ `null`) et **`kafka/events/dossier-events.ts`** (le champ typé) ;
  **`src/vendor/manifestes/financement.manifest.ts`** et **`ORIGINE.json`** (copie à l'octet de 0.4.0) ; les **gardes de
  compte** des contrôleurs nichés (`read-models/guards/dossier-scope.invariant.spec.ts`,
  `test/bilan-dossier-portee-collaborateur.e2e-spec.ts` : un contrôleur de plus, `FinancementBanquesController`). Le
  module `financement` enregistre en lecture le modèle `JeuEtats` (compter les exercices validés), sans toucher au module
  `bilan`. Aucune dépendance. B prévenu.

- **FUSIONNÉ (2026-12-01, prospera-bilan-service#198, `dev` `7835d04`, sur `origin/dev` `a64223b`, qui n'a pas bougé
  pendant les preuves)**, conforme à l'annonce, **plus deux gardes de compte** (un contrôleur niché de plus,
  `FinancementProjetController`) : `read-models/guards/dossier-scope.invariant.spec.ts` (32, nichés 27) et
  `test/bilan-dossier-portee-collaborateur.e2e-spec.ts` (27, hors consolidation 15), rouges à la première passe Node 24,
  corrigées avant la fusion. B prévenu avec le SHA ;
  **ANNONCÉ (2026-12-01, STORY-1104), avant le code** — branche `MNV-1104` de `prospera-bilan-service` (départ
  `origin/dev` `a64223b`), rebasée sur `origin/dev` juste avant la fusion. **Aucune migration**, aucune dépendance, aucun
  module Nest neuf (le module `financement` déclare ses deux collections). Communs touchés :
  **`src/modules/instance-c13/plan-d-effacement.ts`** (deux étapes `tenantId` : `documents_financement`,
  `fichiers_financement`) et **`plan-d-export.ts`** (les deux, écartées avec la raison du module : export par sa route) ;
  **`src/vendor/manifestes/financement.manifest.ts`** et **`ORIGINE.json`** (copie à l'octet de 0.3.0). B prévenu.

- **FUSIONNÉ (2026-12-01, prospera-bilan-service#197, `dev` `cdb0f08`, `a64223b`, sur `origin/dev` `e9d89db`, qui n'a
  pas bougé pendant les preuves ; head `201c84b`)**, conforme à l'annonce, **plus un commun** :
  `gardes-nomenclature.spec.ts` passe ses cas au processus fils par l'entrée standard (D-1168-7 : `E2BIG` sous Linux avec
  le plan complet). Suite complète Node 24 verte (unitaires et e2e, specs de B comprises). B prévenu avec le SHA ;
  ANNONCÉ (2026-12-01, STORY-1168), avant le code — branche `MNV-1168` de `prospera-bilan-service` (départ
  `origin/dev` `e9d89db`), rebasée sur `origin/dev` juste avant la fusion. **Aucune migration**, aucune collection, aucun
  module, aucune dépendance. Communs touchés : **`scripts/referentiels/build.mjs`** (une entrée `zone-franche-togo@1.1`,
  aucune règle du générateur ne change ; les sources de `@2.4` de B — plan, table — et de `@2.2` — postes, notes — sont
  **lues**, jamais écrites) ; **`referentiel-registry.ts`** (une entrée, empreinte épinglée `83413c4a…`) ;
  **`regles-consolidation-registry.ts`** (le pont : `zone-franche-togo@1.1`) ; les specs qui énumèrent les paquets
  (catalogue, méta, cohérence et empreintes, consolidation, marqueurs, gardes, prévisionnel) et
  `test/referentiels-catalogue.e2e-spec.ts` (dix-sept paquets). Fichiers de C : l'artefact neuf et sa spec. Aucun fichier
  de B ; aucun artefact existant ne change d'un octet (le générateur réécrit les seize autres à l'identique). Si B
  ajoute un paquet entre-temps, le rebase recompte les paquets.

> Entrées d'avant le lot 8 : archivées le 2026-12-01 dans `coordination/journal-groupe-C-archives.md`
> (§ « ⚠ Communs »).

## ⚠ Contrats

- **2026-12-07 (STORY-1211), PUBLIÉ** (paiement #133, `dev` `010c0e5`) — conforme à l'annonce et aux conditions de B (D-1211-13 → 16) : manifeste `paiement` 1.6.0 (`publie` + `paiement.abonnement.prolonge@1`), recopie au catalogue par B ; D prévenu pour la notification.
- **2026-12-07 (STORY-1211), ANNONCÉ avant le code** — **l'abonnement du parrain se prolonge seul** (`prospera-paiement-service`, dossiers `parrainage` de C, prolongation dans `application/abonnements`, commun). Fiche : `stories/STORY-1211.md` (D-1211-1 → 12). **Fait publié neuf : `paiement.abonnement.prolonge@1`** (outbox, clé de la plateforme) `{ abonnementId, organisationAbonnee, mois, echeanceAvant, echeanceApres, statut, origine (PARRAINAGE_PARRAIN | PARRAINAGE_FILLEUL), reference (le parrainage), autreOrganisationId, moisPrevus }`, schéma `contrat/schemas/paiement.abonnement.prolonge.json` — **→ B** (licence d'une instance sur site, EPIC-150) et **→ D** (notification au parrain et au filleul). Deux routes neuves du cabinet (gate d'AD-16, tout membre) : `GET /api/v1/parrainage/mes-filleuls` (`{ filleuls }` : nom du filleul, statut, dates, annulation, crédit) et `GET /api/v1/parrainage/mes-mois` (`{ annee, moisGagnes, plafond, plafondAtteint, enAttente { parrainages, mois }, prochaineEcheanceLe }`). Additif : la liste de la console accepte `plafondAtteint=true`, ses lignes gagnent `creditDuParrain` et `poseDuFilleul`, ses compteurs `PLAFOND_ATTEINT` ; la vue du filleul gagne `moisOffertAuFilleul.poseLe` et `.echeanceApres`. Une collection neuve (`parrainage_mois_gagnes`) ; aucune route retirée, aucun manifeste, aucun changement d'`auth`.
- **2026-12-07 (STORY-1210), PUBLIÉ** (paiement #132, `dev` `a9b95fc`) — conforme à l'annonce ; une ligne de la liste est la vue de la console du parrainage, plus `id`, l'annulation entière et `filleul { organisationId, denomination }` (D-1210-15) ; la réponse de l'annulation est cette ligne.
- **2026-12-06 (STORY-1210), ANNONCÉ avant le code** — **le parrainage validé : premier versement payé et 30 jours sans remboursement** (`prospera-paiement-service`, dossiers `parrainage` de C). Fiche : `stories/STORY-1210.md` (D-1210-1 → 13). Deux routes neuves de la console (surface plateforme, `parrainage:gerer`) : `GET /api/v1/parrainage/parrainages?statut=&q=&limite=&depuis=` (`{ parrainages, nombreTotal, compteurs }`, 422 `FILTRE_INVALIDE`) et `POST /api/v1/parrainage/parrainages/{id}/annulation { motif }` (200 ; 409 `PARRAINAGE_DEJA_VALIDE`, 409 `PARRAINAGE_DEJA_ANNULE`, 404 `PARRAINAGE_INTROUVABLE`, 422 `ANNULATION_INVALIDE`). Additif : la vue du parrainage de `GET mon-parrain` gagne `premierPaiementLe`, `validationPrevueLe`, `valideLe`, `annulation { le, motif }`, `moisOffertAuFilleul` ; la piste des gestes gagne `PARRAINAGE_ANNULE`. Statuts `VALIDE` et `ANNULE` ouverts, motifs nommés `RATTACHE_APRES_LE_PREMIER_PAIEMENT`, `CONTRAT_RESILIE`, `PREMIERE_FACTURE_ANNULEE_PAR_AVOIR`, `PREMIER_PAIEMENT_CONTRE_PASSE`, `ANNULE_PAR_L_EQUIPE`. Consommé : `paiement.abonnement.echeance.encaissee` (producteur `paiement`, STORY-278, schéma inchangé) ; `facturation.avoir.emis@1` n'est **pas** consommé par le parrainage (il ne vise que les Créances `FACTURE`, lues par le solde décomposé). Une collection neuve (`parrainage_premiers_paiements`) ; aucun fait publié, aucun schéma d'événement, aucun manifeste.
- **2026-12-06 (STORY-1209), PUBLIÉ** (paiement #131, `dev` `ca06a94`) — conforme à l'annonce, à un ordre près : l'état du filleul (déjà rattaché, trop tard) est dit avant le code (condition de B, D-1209-14) ; `POST rattachement` borné à dix essais par adresse et par dix minutes (429).
- **2026-12-02 (STORY-1209), ANNONCÉ avant le code** — **le code saisi à la création du compte, ou ajouté jusqu'au premier paiement** (`prospera-paiement-service`, dossiers `parrainage` de C). Fiche : `stories/STORY-1209.md` (D-1209-1 → 13). Quatre routes neuves sous `/api/v1/parrainage` : `GET mon-parrain` et `POST rattachement { code }` (le filleul : jeton et e-mail vérifié, **hors du gate d'AD-16** par une exception énumérée, tout membre ; réponse `{ parrainage, ajoutPossible, raison }`) ; `POST rattachements { organisationId, code, motif }` et `GET gestes` (console : surface plateforme, `parrainage:gerer`). Refus : 422 `PARRAINAGE_CODE_INCONNU`, 422 `AUTO_PARRAINAGE`, 409 `PARRAINAGE_DEJA_RATTACHE`, 409 `PARRAINAGE_TROP_TARD`, 422 `RATTACHEMENT_INVALIDE`, 404 `CABINET_INTROUVABLE`. Le code ne passe pas par `POST /auth/register` (D-L8-14) : l'écran le garde et le dépose à la première session du compte (D-1209-2). Le parrainage naît `EN_ATTENTE`, programme figé ; « premier paiement » = première échéance d'abonnement soldée (D-1209-4). Une collection neuve (`parrainage_parrainages`) ; aucun fait, aucun schéma d'événement, aucun manifeste, aucun changement d'`auth`.
- **2026-12-02 (STORY-1208), PUBLIÉ** (paiement #130, `dev` `d20459e`) — conforme à l'annonce, avec le champ
  `delaiAvantValidationJours` (D-1208-13) ; `mon-code` rend `{ code, lien, attribueLe, programme }` ; la console
  `{ enVigueur, programmee, versions[] }` et 201 la version publiée (trace : `origine`, `publiePar`, `publieLe`,
  `motif`). Refus : 422 `PROGRAMME_INVALIDE` (`details.champs`), 422 `DATE_D_EFFET_TROP_TOT` (`details.auPlusTot`),
  409 `PROGRAMME_DEJA_PROGRAMME`, 409 `PUBLICATION_CONCURRENTE`, 409 `ATTRIBUTION_CONCURRENTE`, 403 `PERMISSION_DENIED`
  (`details.droit: parrainage:gerer`), 404 hors plateforme.
- **2026-12-02 (STORY-1208), ANNONCÉ avant le code** — **le code de parrainage de chaque cabinet, et son lien** (`prospera-paiement-service`, dossiers `modules/parrainage` et `domain/parrainage` de C). Fiche : `stories/STORY-1208.md` (D-1208-1 → 12). Champ du programme renommé avant la fusion : le délai avant validation s'appelle **`delaiAvantValidationJours`** (invariant AC-4 de B : aucun identifiant `rembours`/`refund` dans le code de production). Trois routes neuves sous `/api/v1/parrainage` : `GET mon-code` (gate d'AD-16, tout membre) `{ code, lien, attribueLe, programme }` ; `GET programmes` et `POST programmes` (surface plateforme, droit **`parrainage:gerer`**, → D) — publication d'une version datée (date d'effet à partir du lendemain, une seule programmée, motif ; 422 `PROGRAMME_INVALIDE`, 422 `DATE_D_EFFET_TROP_TOT`, 409 `PROGRAMME_DEJA_PROGRAMME`, 409 `PUBLICATION_CONCURRENTE`). Code `PRÉFIXE-SOUCHE[-n]` (`FONDATEUR-DIALLO`), stable une fois attribué ; lien = `PARRAINAGE_URL_INSCRIPTION` + `?parrainage=<code>` (`null` sans réglage). Deux collections neuves (`parrainage_codes`, `parrainage_programmes`, en ajout seul). Aucun fait, aucun schéma d'événement, aucun manifeste ; lecture seule du read-model `OrgIdentite` (B), aucun changement d'`auth`.
- **2026-12-02 (STORY-1170), PUBLIÉ** (paie-service #3, `dev` `86f1c7d`) — conforme à l'annonce ; manifeste `paie` 0.3.0
  inchangé (sha256 `f8a2c0675f2ee6a95a1c9f6317c3aa257e4acdeed1cca59f5b33ae326af661fb`). Précisions : l'aperçu porte en plus
  `aCompleter` `{ nombre, total, lignes }` (D-1170-13) ; une version renomme tous ses fichiers `-v<N>` (D-1170-14) ; la
  production rend la vue de l'aperçu et `nouvelleVersion`. **B** prévenu (recopie) ; **A** : formes dans la fiche.

- **2026-12-02 (STORY-1170), ANNONCÉ avant le code** — **les ordres de virement des salaires, produits et jamais
  exécutés** (`prospera-paie-service`, module `paie`). Fiche : `stories/STORY-1170.md` (D-1170-1 → 12). Manifeste **`paie`
  0.3.0** (`manifestes/paie.manifest.ts`, sha256 sur les octets LF
  `f8a2c0675f2ee6a95a1c9f6317c3aa257e4acdeed1cca59f5b33ae326af661fb`) : trois routes de lecture neuves, **aucun fait,
  aucun droit neuf**.
  - **Routes neuves** (sous `/api/v1/paie/dossiers/{dossierId}/periodes/{periode}`) : `GET /ordres-de-virement` (aperçu,
    coordonnées masquées, `paie:dossier:consulter`), `POST /ordres-de-virement` (produire ou rendre la version courante,
    `paie:periode:cloturer`), `GET /ordres-de-virement/banque` et `/mobile-money` (CSV figé, `X-Empreinte-Sha256`,
    `paie:salarie:gerer`, tracé). Refus : `PERIODE_NON_CLOTUREE` (409), `COORDONNEES_DE_PAIEMENT_MANQUANTES` (422, `{ manques:
    [{ salarieId, matricule, champs }] }`), `RIEN_A_VIRER` (422), `ORDRES_NON_PRODUITS` (404), `PRODUCTION_CONCURRENTE`
    (409), `DOCUMENT_INTROUVABLE`, `DOCUMENT_ALTERE` (502).
  - Formats (D-1170-7) : CSV `;`, UTF-8 avec BOM, CRLF ; banque `rang;matricule;nom;prenoms;banque;compte;montant;devise;
    libelle;reference`, mobile money `rang;matricule;nom;prenoms;numero;montant;devise;libelle;reference` ; montant = net à
    payer du bulletin figé ; référence = numéro du bulletin. **Jamais exécutés** : garde structurelle (doctrine de 341).
  - **→ B** : recopie de `paie` 0.3.0 au catalogue (regroupée). **A** : formes pour l'écran à venir dans la fiche.

- **2026-12-02 (STORY-1092), PUBLIÉ** (paie-service #2, `dev` `a4e8346` ; fiscal-service #101, `dev` `98fe039`) — conforme à
  l'annonce ; manifeste `paie` 0.2.0 inchangé (sha256 `8593d74ea69708911714042a185e2c7d5777b204816b993ab8c2301e18ea5c22`).
  Précisions : `BULLETIN_INTROUVABLE`, `DOCUMENT_INTROUVABLE`, `DOCUMENT_ALTERE` (502), en-tête `X-Empreinte-Sha256` ; la
  route de clôture est servie par `BulletinsController` (même chemin, même droit) ; côté fiscal, un champ en trop dans le
  corps est refusé (400). **B** prévenu (forme du fait) ; **A** (FE-145) : formes dans la fiche.

- **2026-12-02 (STORY-1092), ANNONCÉ avant le code** — **le bulletin du mois, et la fiscalité qui le reprend**
  (`prospera-paie-service`, module `paie` ; `prospera-fiscal-service`, module `remuneration`). Fiche :
  `stories/STORY-1092.md` (D-1092-1 → 22). Manifeste **`paie` 0.2.0** (`manifestes/paie.manifest.ts`, sha256 sur les
  octets LF `8593d74ea69708911714042a185e2c7d5777b204816b993ab8c2301e18ea5c22`) : **premier fait publié**
  `paie.periode.cloturee@1` (clé `dossierId` ; `{ dossierId, periode, clotureeLe, nombreDeBulletins, referentiel,
  totaux }`, totaux par rubrique du livre : composantes du brut, cotisations par organisme et branche (CNSS, AMU), parts
  salariale et patronale, retenue sur salaires, avances, retenues, net, coût employeur ; **aucun nom, aucun identifiant
  de salarié** ; D-1092-12) — **lu par STORY-1145 de B** ; quatre routes de lecture neuves.
  - **Routes neuves** (paie, sous `/api/v1/paie/dossiers/{dossierId}/periodes/{periode}`) : `GET /bulletins` (aperçu ou
    figés, manques nommés, livre), `GET /bulletins/{salarieId}/pdf` (`paie:salarie:gerer`, tracé), `GET
    /livre-de-paie/pdf` et `/xlsx`, `POST /envoi-fiscal` (`paie:periode:cloturer`) ; `POST /cloture` complétée (422
    `REFERENTIEL_SOCIAL_INCOMPLET` `{ element, salarieIds }` si un bulletin attend ; numéros `BUL-AAAA-MM-<code
    client>-NNNN` ; documents figés chiffrés ; fait ; envoi au fiscal).
  - **Fiscal** (C titulaire) : `PUT /api/v1/service/organisations/{orgId}/dossiers/{dossierId}/remuneration/{periode}/paie`,
    jeton de service `paie-service` (`PAIE_JETON_DE_SERVICE`), provenance `IMPORT`, même chemin d'écriture que la saisie
    (AD-20), base complète de la période ; corps sans nom, matricule, numéro CNSS ni contrat. La liste des appelants de
    `DepotsModule` (D) et le constructeur de `RemunerationService` ne changent pas.
  - **Un seul calcul** : copie épinglée de `calcul-social.ts` du fiscal (STORY-348) et de sa fermeture (17 fichiers,
    `dev` `9ab5245`) dans la paie (D-1092-1). Écart dit à **A** (FE-145 AC-6) : l'avantage en nature entre au brut et
    sort du net à payer (D-1092-5).
  - **→ B** : schéma du fait et recopie de `paie` 0.2.0 au catalogue (à la fusion).

- **2026-12-02 (STORY-1091), PUBLIÉ** (paie-service #1, `dev` `c3d1f3a`) — conforme à l'annonce ; manifeste `paie` 0.1.0
  inchangé (sha256 `e60d5505ff924e71ccdf3efa74c606d55e642a1b5e51b374503e1e9e850bc948`). Précisions : 422 `DATE_INVALIDE`
  `{ champs }`, `DATE_D_ENTREE_INVALIDE`, `ELEMENT_INVALIDE` `{ erreurs: [{ code, champ }] }` (D-1091-24) ; corps JSON
  borné à 3 Mo (D-1091-22). **B** prévenu (recopie) ; **D** : droits servis (auth #64) ; **A** (FE-145, AP-53) : formes dans
  la fiche.
- **2026-12-02 (STORY-1091), ANNONCÉ avant le code** — **le socle de `prospera-paie-service` (neuf), les salariés d'un
  client et les éléments du mois** (module `paie`, M41). Fiche : `stories/STORY-1091.md` (D-1091-1 → 20). Manifeste
  **`paie` 0.1.0, neuf** (`manifestes/paie.manifest.ts`, sha256 sur les octets LF
  `e60d5505ff924e71ccdf3efa74c606d55e642a1b5e51b374503e1e9e850bc948`) : quatre droits `paie:salarie:gerer`,
  `paie:periode:preparer`, `paie:periode:cloturer`, `paie:dossier:consulter` (trois segments, C7 : le `paie:consulter`
  de l'épic ne passe pas le format d'auth) ; **aucun fait publié** en 0.1.0 (la clôture de 1092 en publiera un) ;
  consomme l'état publié et `dossier.created`, `dossier.updated` ; profil compose `cabinet`.
  - **Routes neuves** sous `/api/v1/paie` : référentiel social (`GET /referentiel-social?periode=`), gabarit d'import
    (`GET /gabarit-elements`, CSV) ; sous le dossier (`/dossiers/{dossierId}/…`) : salariés (liste, fiche, entrée,
    modification, sortie, numéro CNSS affiché et tracé), périodes `AAAA-MM` (liste, lecture, ouverture qui reprend la
    précédente, éléments, salaire du mois, import avec erreurs ligne par ligne, clôture, rappel). Garde
    `PAIE_NOT_ENTITLED`, droits par `GET /moi/droits`, portée du dossier (404). Refus nommés dans la fiche.
  - **Référentiel (D-L8-4)** : copie à l'octet de l'artefact du paquet fiscal du Togo 2026 (balance `1bc539d`, sha256
    `8da471cc…`), bloc `cnss` seul ; majorations des heures supplémentaires et durée légale : `A_COMPLETER`, nommées ;
    un élément exigé et manquant : `422 REFERENTIEL_SOCIAL_INCOMPLET`.
  - **Port 3422.** Premier commit `d2ff8ba` sur `main`, `dev` tiré de `main`, la story en PR vers `dev` ; aucun réglage
    GitHub touché.
  - **Pour A** (FE-145, AP-53) : contrat dans la fiche (routes, refus, réponse aux cinq points : D-1091-19) ; **B** :
    recopie du manifeste à la fusion ; **D** : droits `paie:*` (auth).
- **2026-12-02 (STORY-1090), PUBLIÉ** (cabinet-service #2, `dev` `3730fcd`) — conforme à l'annonce et à son amendement ;
  manifeste `missions` 0.2.0 (sha256 LF `e379f93f…`). Précisions : refus `FACTURE_DEJA_EMISE` (409, lot tout ou rien),
  `FACTURE_NON_EMISE` (409), `FACTURE_SOLDEE` (409), `AVOIR_INVALIDE` (422), `FACTURE_SANS_LIGNE`,
  `LIGNE_DE_MISSION_INCONNUE`, `LIGNE_INVALIDE` (422). **B** prévenu (recopie des trois schémas et du manifeste) ; **D**
  prévenu (contrat de facture de 1182 au README) ; **A** (FE-144) : routes et refus dans la fiche.
- **2026-12-02 (STORY-1090), ANNONCÉ avant le code** — **les factures d'honoraires et leur encaissement**
  (`prospera-cabinet-service`, dossier `src/modules/honoraires/`, sous la garde et le manifeste `missions`). Fiche :
  `stories/STORY-1090.md` (D-1090-1 → 18). Manifeste **`missions` 0.2.0** (sha256 LF
  `6e7cf8593e0d437d98017e1120f1c71bdf2b9bc66ed0ccad4b194221564aed27` ; amendé avant le code le même jour, docs
  #1249 bis : la lecture `GET /reglages-facturation/comptes` en lecture seule, sha256 LF
  `e379f93fbd1cba7149728bb676d80351ad5fd3a57d72e06e82b7bcffbf9d6279`) : **trois droits** `missions:facture:preparer`,
  `missions:facture:emettre`, `missions:paiement:saisir` ; **trois faits publiés** `missions.facture.emise@1`,
  `missions.avoir.emis@1`, `missions.encaissement.saisi@1` (clé `dossierId`, schémas dans `contrat/schemas/`) ; **un fait
  consommé** `paiement.encaissement.affecte@1` (source `HONORAIRE` seulement) ; `enrichiPar: ['notification', 'paiement']` ;
  six routes de lecture seule de plus.
  - **Routes neuves** sous `/api/v1/cabinet` : `/dossiers/{d}/factures` (liste, brouillon, lecture, modification,
    suppression, émission, PDF, avoirs, lien de paiement), `/dossiers/{d}/avoirs/{a}/pdf`, `/dossiers/{d}/paiements`,
    `/factures` (liste du portefeuille), `/factures/emissions` (lot atomique), `/factures/echeances`,
    `/facturation/synthese`, `/reglages-facturation/comptes` ; les réglages gagnent `compteEncaissementId` et
    `abonnementEmission`. Refus nommés : `MISSION_NON_SIGNEE`, `FACTURE_EMISE_IMMUABLE`, `AVOIR_SUPERIEUR_A_LA_FACTURE`,
    `PAIEMENT_SUPERIEUR_AU_RESTE_DU`, `COMPTE_ENCAISSEMENT_ABSENT`, `COMPTE_NON_AUTORISE`,
    `COMPTES_D_ENCAISSEMENT_INDISPONIBLES`, `LIEN_DE_PAIEMENT_INDISPONIBLE`, `PRESTATION_DEJA_FACTUREE`.
  - **Pour B** : demande « → B (02/12, STORY-1090) » ci-dessus ; recopie de `missions` 0.2.0 au catalogue, groupée.
    **Pour D** : les trois droits ; le contrat de facture de 1182 (`FacturesService.preparerBrouillon`, même série) ; le
    socle gagne `RegistreDesDossiers.portefeuille` (« ⚠ Communs »). **Pour A** (FE-144) : routes et refus de la fiche ;
    le lien de paiement est un `POST …/lien-de-paiement` ; le paiement se saisit **sur le dossier** (un seul montant).
- **2026-12-02 (STORY-1089), PUBLIÉ** (cabinet-service #1, `dev` `2ddbaa0`) — conforme à l'annonce ; manifeste `missions`
  0.1.0 inchangé (sha256 `f96979a443b82637322270ef5c44def4f88fb22d90f7e7092650768b7097cb59`). Précisions : refus
  `CODES_EPUISES` (429, cinq codes par lien) et `CODE_DEJA_DEMANDE` (409) ; `AVENANT_EN_COURS` (409) ;
  `TELEPHONE_INVALIDE` (422) (D-1089-24, 25). **B** prévenu (recopie) ; **D** prévenu (entrée dans le dépôt, trois
  demandes) ; **A** (FE-144, AP-52) : formes dans la fiche.
- **2026-12-02 (STORY-1089), ANNONCÉ avant le code** — **le socle de `prospera-cabinet-service` (neuf), le catalogue du
  cabinet et la lettre de mission** (module `missions`, M39). Fiche : `stories/STORY-1089.md` (D-1089-1 → 20). Manifeste
  **`missions` 0.1.0, neuf** (`manifestes/missions.manifest.ts`, sha256 sur les octets LF
  `f96979a443b82637322270ef5c44def4f88fb22d90f7e7092650768b7097cb59`) : quatre droits `missions:catalogue:gerer`,
  `missions:mission:consulter`, `missions:mission:preparer`, `missions:mission:envoyer` ; **un fait publié
  `missions.mission.signee@1`** ; consomme l'état publié et `dossier.created`, `dossier.updated` ; profil compose `cabinet`.
  - **Routes neuves** sous `/api/v1/cabinet` : catalogue, réglages de facturation, modèle de lettre du cabinet et
    informations connues ; missions sous le dossier (`/dossiers/{dossierId}/missions/…` : composer, modifier, supprimer
    un brouillon, avenant, envoi, lien, annulation du lien, dépôt du scan, fin, lettre, scan) ; page d'acceptation
    **publique** `/acceptation/{jeton}` (lecture, lettre, code, acceptation). Garde `MISSIONS_NOT_ENTITLED`, droits par
    `GET /moi/droits`, portée du dossier (404).
  - **Port 3421.** Premier commit sur `main`, `dev` tiré de `main`, la story en PR vers `dev` ; aucun réglage GitHub touché.
  - **Pour A** (FE-144, AP-52) : contrat dans la fiche (routes sous le dossier, D-1089-6 ; refus nommés, D-1089-12) ;
    **B** : recopie du manifeste à la fusion ; **D** : droits `missions:*` (auth), appelant de service et deux modèles
    (notification), consommation de `missions.mission.signee@1` (dossier-service), entrée dans le dépôt après la fusion.
- **2026-12-02 (STORY-1108), PUBLIÉ** (bilan #208, `dev` `d3ffbde`) — conforme à l'annonce ; manifeste 0.12.0 sha256
  `401977879b4f092a0cfe35903707fb6bfe3df611e3b10e505588912bfb3ab789`. Précisions : les identifiants des conditions
  nées avec l'offre ont 24 hexadécimaux (D-1108-19) ; ajouter, lever et rouvrir rendent les conditions de la banque, le
  décaissement rend le suivi (D-1108-20) ; la première échéance porte aussi intérêts, capital et différé (D-1108-21).
  **B** prévenu avec le SHA (recopie) ; **A** (FE-155) : formes dans la fiche.
- **2026-12-02 (STORY-1108), ANNONCÉ avant le code** — **les conditions préalables et le décaissement**
  (`prospera-bilan-service`, dossier de C `modules/financement`). Fiche : `stories/STORY-1108.md` (D-1108-1 → 6, recalées
  par D-1108-7 → 18). Manifeste M49 **0.12.0** (sha256
  `401977879b4f092a0cfe35903707fb6bfe3df611e3b10e505588912bfb3ab789`) : une lecture dans `routesLectureSeule`, **aucun
  droit neuf, aucun fait**.
  - **Routes neuves** (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes et portée que
    1083) : `GET /suivi/{banqueId}/conditions` (consulter) ; `POST /suivi/{banqueId}/conditions` (201),
    `DELETE /suivi/{banqueId}/conditions/{conditionId}/lever` (motif), `POST /suivi/{banqueId}/decaissement` (valider) ;
    `POST /suivi/{banqueId}/conditions/{conditionId}/lever` (préparer ; `{ leveeLe, documentId?, sansPieceMotif? }`).
  - **Changements** : `GET /suivi` rend par banque `conditions` et `decaissement`, et quatre gestes permis de plus ; la
    cible `CONDITION` des documents est résolue (condition d'une banque retenue) ; annuler le choix répond
    `CHOIX_VERROUILLE` dès qu'une condition est levée ; le décaissement fait passer la banque et le dossier `DECAISSE`
    (effet, `effetDeBanque`) et publie `premiereEcheance` (échéancier de 1084).
  - **Refus neufs** : 404 `CONDITION_INTROUVABLE` ; 409 `CONDITIONS_OUVERTES` (`details.conditions`),
    `DECAISSEMENT_FAIT` ; 422 `PIECE_OU_MOTIF_REQUIS`, `MONTANT_DECAISSE_SUPERIEUR` (`details.accorde`),
    `CONDITIONS_TROP_NOMBREUSES`. Piste : `FINANCEMENT_MODIFIE`, `projet: 'SUIVI_BANQUE'`, gestes `CONDITION_AJOUTEE`,
    `CONDITION_LEVEE`, `CONDITION_ROUVERTE`, `DECAISSEMENT`.
  - **À B** : recopie de 0.12.0 au catalogue (groupée, SHA de bilan à la fusion). **À A** (FE-155) : les formes de
    D-1108-9 et D-1108-16. **À D** : rien de neuf (pièces `CONDITION` par l'adaptateur de 1104 bis).

- **2026-12-02 (STORY-1107), PUBLIÉ** (bilan #207, `dev` `fdda198`) — conforme à l'annonce ; manifeste 0.11.0 sha256
  `e7835d417f1a1beb4dddfc1231ccf7038da5a2ab393e636010c4794c7902d128`. Précisions : le schéma de la comparaison
  s'appelle `ComparatifOffresDto` (D-1107-25) ; les routes dont les montants passent en francs sont listées dans la
  fiche (D-1107-13). **B** prévenu avec le SHA (recopie) ; **A** : les montants des états sont désormais en francs.
- **2026-12-02 (STORY-1107), ANNONCÉ avant le code** — **le suivi banque par banque** (`prospera-bilan-service`, dossier
  de C `modules/financement`). Fiche : `stories/STORY-1107.md` (D-1107-1 → 11, recalées par D-1107-12 → 24). Manifeste
  M49 **0.11.0** (sha256 `e7835d417f1a1beb4dddfc1231ccf7038da5a2ab393e636010c4794c7902d128`) : deux lectures dans
  `routesLectureSeule`, **aucun droit neuf, aucun fait**.
  - **Routes neuves** (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes et portée que
    1083) : `GET /suivi`, `GET /suivi/comparatif` (consulter) ; `POST /suivi/{banqueId}/remise`, `…/complements` (201),
    `…/comite`, `…/reponse`, `…/contre-proposition/accepter`, `…/contre-proposition/decliner`, `POST /suivi/choix`,
    `DELETE /suivi/choix` (valider) ; `POST /suivi/{banqueId}/complements/{complementId}/fourni` (préparer).
  - **Changements** : `EtatFinancement` gagne `DECAISSE` ; `POST …/transitions` vers `REMIS`, `ACCORDE`, `REFUSE`,
    `DECAISSE` : `409 TRANSITION_PAR_BANQUE` (ce sont des effets du suivi) ; la remise exige la version figée à jour **de
    la banque** (D-1107-15) ; générer et figer restent permis en `REMIS` pour une banque `A_REMETTRE` ; la cible
    `REPONSE_BANQUE` des documents est résolue (la banque, remise faite).
  - **Unités (D-1107-13)** : les montants tirés des états du Bilan (historique, analyse `MONTANT`, prévisionnel, aides,
    dossier pour la banque, documents générés, trésorerie mensuelle) sont désormais rendus en **francs** (ils sortaient
    en unités mineures, × 100) ; les saisies du cabinet ne changent pas. Liste des routes à la livraison.
  - **Refus neufs** : 404 `SUIVI_BANQUE_INTROUVABLE`, `COMPLEMENT_INTROUVABLE` ; 409 `ETAT_BANQUE_INTERDIT`,
    `DOSSIER_NON_PRET`, `DOSSIER_NON_MODIFIABLE_SUIVI`, `AUCUNE_OFFRE_A_CHOISIR`, `CHOIX_DEJA_FAIT`, `CHOIX_VERROUILLE`,
    `TRANSITION_PAR_BANQUE`, `AUCUN_CHOIX` ; 422 `OFFRE_INCOMPLETE`, `DATE_INCOHERENTE`. Piste : `FINANCEMENT_MODIFIE`,
    `projet: 'SUIVI_BANQUE'` ; effets : `FINANCEMENT_ETAT_CHANGE` avec `effetDeBanque`.
  - **À B** : recopie de 0.11.0 au catalogue (groupée, SHA de bilan à la fusion) ; réponse sur l'unité appliquée. **À
    A** (FE-155, FE-142 et tous les écrans qui montrent des chiffres des états) : les formes de D-1107-22, les montants
    désormais en francs. **À D** : rien de neuf (dépôts `REPONSE_BANQUE` par l'adaptateur de 1104 bis).

- **2026-12-02 (STORY-1086), PUBLIÉ** (bilan #206, `dev` `599f723`) — conforme à l'annonce ; manifeste 0.10.0 sha256
  `00a70ca222ae96ec905b814cbf90e17699fbaa611efa2da621804a734eab04f6`. Précisions : nom de fichier tiré de l'objet saisi
  (D-1086-17) ; `details.banques[]` des refus de la remise : `banqueId`, `libelle`, `etat`, `perimee`. **B** prévenu
  avec le SHA (recopie).
- **2026-12-01 (STORY-1086), ANNONCÉ avant le code** — **le dossier pour la banque, assemblé et figé, un par banque**
  (`prospera-bilan-service`, dossier de C `modules/financement`). Fiche : `stories/STORY-1086.md` (D-1086-1 → 16).
  Manifeste M49 **0.10.0** (sha256 `00a70ca222ae96ec905b814cbf90e17699fbaa611efa2da621804a734eab04f6`) : trois lectures
  dans `routesLectureSeule`, **aucun droit neuf, aucun fait**.
  - **Routes neuves** (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes et portée que 1083) :
    `GET /banques/{banqueId}/dossier`, `GET /banques/{banqueId}/dossier/pdf?version=`, `GET
    /banques/{banqueId}/dossier/xlsx?version=` (consulter) ; `POST /banques/{banqueId}/dossier/generer` (préparer,
    `BROUILLON` ou `PRET`) ; `POST /banques/{banqueId}/dossier/figer` (**valider**). États `A_GENERER`, `GENERE`, `FIGE`,
    `perimee` (empreinte des données, D-1086-7). Le PDF et l'Excel sont des documents du dossier (cible `DOSSIER_BANQUE`,
    rangés chez document-service) : leur aperçu passe par `…/documents/{id}/apercu`.
  - **Changement** : `PRET` → `REMIS` exige au moins une banque dont la dernière version figée est à jour (409
    `VERSION_FIGEE_ABSENTE`, `VERSION_FIGEE_PERIMEE`, `details.banques[]`) ; STORY-1107 le passera banque par banque.
  - **Refus neufs** : 404 `DOSSIER_BANQUE_INTROUVABLE` ; 409 `DOSSIER_BANQUE_A_GENERER`, `DOSSIER_BANQUE_PERIME`,
    `PROFORMA_EXPIRE`, `VERSION_FIGEE_PERIMEE`. Piste : `FINANCEMENT_MODIFIE`, `projet: 'DOSSIER_BANQUE'`, gestes
    `GENERATION`, `FIGEMENT`.
  - **À B** : recopie de 0.10.0 au catalogue (groupée, SHA de bilan à la fusion). **À A** (FE-142) : les formes de
    D-1086-3 → 16 ; « Remis » se montre quand une banque a une version figée à jour (D-140-4). **À D** : rien de neuf
    (`ranger`, `lire` et l'aperçu de 1104 bis ; aucune fusion de PDF demandée, D-1086-2).
- **2026-12-01 (STORY-1085), PUBLIÉ** (bilan #205, `dev` `174d6bb`) — conforme à l'annonce ; manifeste 0.9.0 sha256
  `1eb2b44184352c5af7d64fa28687c634c8dfdc19c2af4bad62b78f97473bf911`. Précisions : `MOTIF_REQUIS` existait déjà (1105) ;
  avant la date d'effet de la 1.0, la source rend la première version (D-1085-14). **B** prévenu avec le SHA (recopie).
- **2026-12-01 (STORY-1085), ANNONCÉ avant le code** — **ce que la banque exige, et ce qu'il manque**
  (`prospera-bilan-service`, dossier de C `modules/financement`). Fiche : `stories/STORY-1085.md` (D-1085-1 → 13).
  Manifeste M49 **0.9.0** (sha256 `1eb2b44184352c5af7d64fa28687c634c8dfdc19c2af4bad62b78f97473bf911`) : deux lectures
  dans `routesLectureSeule`, **aucun droit neuf, aucun fait**.
  - **Référentiel (D-L8-3)** : version **1.0** « banque générique UEMOA » de `exigences-bancaires-uemoa`, publiée dans
    bilan comme donnée datée (effet 2026-12-01, `[ASSUMPTION]` « à relire par une banque »), 32 exigences, banques
    `UEMOA_GENERIQUE`, `BOA-TG`, `ORABANK-TG`, `ECOBANK-TG` ; lue par le port `SourceDesExigencesBancaires`, que la
    console (AP-50) alimentera.
  - **Routes neuves** (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes et portée que 1083) :
    `GET /exigences?banqueId=`, `GET /demandes-pieces/message?canal=WHATSAPP|EMAIL` (consulter) ; `PUT` et `DELETE
    /exigences/{code}/sans-objet`, `POST /demandes-pieces` (préparer, brouillon seul).
  - **Changements** : `POST …/documents` sert la cible `PIECE_EXIGENCE` (`cibleId` = le code, ou `CODE:<banqueId>` pour
    la lettre de demande et l'engagement de domiciliation ; champ facultatif `dateDocument`) ; une banque ajoutée sans
    `versionReferentiel` garde la version en vigueur (une banque d'avant 1085 se lit en 1.0) ; `BROUILLON` → `PRET`
    refusé `409 EXIGENCES_BANCAIRES_INCOMPLETES` (`details.banques[]`) ; les pièces jointes de la lettre de demande sont
    celles que sa banque exige (remplace D-1109-24).
  - **Refus neufs** : 404 `EXIGENCE_INTROUVABLE`, `BANQUE_INTROUVABLE` (déjà connu) ; 409 `EXIGENCES_BANCAIRES_INCOMPLETES` ;
    422 `MOTIF_REQUIS`, `SANS_OBJET_INTERDIT`, `REFERENTIEL_INTROUVABLE`, `AUCUNE_PIECE_A_DEMANDER`. Piste :
    `FINANCEMENT_MODIFIE`, `projet: 'EXIGENCES'`, gestes `SANS_OBJET`, `SANS_OBJET_RETIRE`, `DEMANDE_PIECES`.
  - **À B** : recopie de 0.9.0 au catalogue, à l'annonce de la fusion (SHA de bilan). **À A** (FE-153, AP-50) : les
    formes de D-1085-4 → 13 ; conditions confirmées, `SI_JEUNE_SOCIETE` devient `SI_DISPONIBLE` (D-1085-4) ; aucun
    envoi par le serveur (D-1085-9). **À D** : lecture de `GET /api/v1/dossiers/{id}/pieces` de document-service avec le
    jeton du membre (types `STATUTS`, `CARTE_CFE`) ; aucune route neuve demandée.
- **2026-12-01 (STORY-1109), PUBLIÉ** (bilan #204, `dev` `487d70c`) — conforme à l'annonce ; manifeste 0.8.0 sha256
  `64813613766fa66d00d1951d183cf1957cd9d05de5e2c6d6877a43cfdb907144`. Précision (D-1109-27) : l'historique publie
  `pdfDocumentId`, le PDF rendu avec chaque version `GENERE`. **B** prévenu avec le SHA (recopie au catalogue).
- **2026-12-01 (STORY-1109), ANNONCÉ avant le code** — **les documents générés du dossier de financement**
  (`prospera-bilan-service`, dossier de C `modules/financement`). Fiche : `stories/STORY-1109.md` (D-1109-1 → 11 de A,
  D-1109-12 → 26 du 01/12). Manifeste M49 **0.8.0** : cinq lectures dans `routesLectureSeule`, **aucun droit neuf, aucun
  fait**.
  - **Routes neuves** (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes et portée que 1083) :
    `GET /documents-generes` (les documents et les types disponibles), `GET /documents-generes/{docId}`, `GET
    /documents-generes/{docId}/historique`, `GET /questionnaire`, `GET /identite-entreprise` (consulter) ; `POST
    /documents-generes/{type}` (201), `PUT /documents-generes/{docId}/blocs/{blocId}`, `POST /documents-generes/{docId}/valider`,
    `POST /documents-generes/{docId}/rendus` (201, Word et PDF rangés), `PUT /questionnaire`, `PUT /identite-entreprise`
    (préparer, brouillon seul).
  - **Changements** : `POST …/documents` accepte la cible `DOCUMENT_GENERE` (origine `MODIFIE`, DOCX et PDF seulement) ;
    l'aperçu d'un Word généré est son PDF compagnon (`mode: 'PDF'`, url du PDF) ; le dossier porte `redaction` (lu par
    les routes neuves, pas publié dans `GET …/{financementId}`).
  - **Refus neufs** : 404 `DOCUMENT_GENERE_INTROUVABLE`, `BLOC_INTROUVABLE` ; 409 `BLOCS_A_COMPLETER`,
    `VERSION_MODIFIEE_EXISTE` ; 422 `TYPE_DOCUMENT_INCONNU`, `PROFIL_NON_CONCERNE`, `BANQUE_REQUISE`, `BANQUE_NON_CONCERNEE`,
    `DONNEES_MANQUANTES`, `RENDU_INDISPONIBLE`, `QUESTIONNAIRE_INCOMPLET`, `BLOC_NON_MODIFIABLE` ; 400
    `SAISIE_DU_BLOC_INVALIDE`. Piste : `FINANCEMENT_MODIFIE`, `projet: 'DOCUMENT_GENERE'`, gestes `GENERATION`,
    `EDITION_BLOC`, `VALIDATION`, `RENDU`, `DEPOT_MODIFIE`, `IDENTITE`, `QUESTIONNAIRE`.
  - **À B** : recopie de 0.8.0 au catalogue, à l'annonce de la fusion (SHA de bilan). **À A** (FE-156) : les formes de
    D-1109-14 → 25 ; l'identité de l'entreprise à saisir (NIF, RCCM, régime, activité, ville, dirigeant) ; la projection
    d'une jeune société depuis le questionnaire n'est pas créée (D-1109-23, question au PO). **À D** : aucun appel neuf à
    document-service (le rendu est dans bilan, D-1109-13).
- **2026-12-01 (STORY-1104 bis), PUBLIÉ** (bilan #203, `dev` `4ae9150`) — conforme à l'annonce ; manifeste inchangé
  (0.7.0, aucune recopie au catalogue). Précision : le nom d'un fichier déposé se lit désormais en UTF-8 (D-1104-30).
- **2026-12-01 (STORY-1104 bis), ANNONCÉ avant le code** — **le rangement des documents du dossier de financement passe
  à `document-service`** (`prospera-bilan-service`, dossier de C `modules/financement` ; suite de 1104, D-L8C-2, sur la
  STORY-1213 de D). Fiche : `stories/STORY-1104.md`, « Suite 1104 bis », D-1104-23 → 29. **Manifeste inchangé (0.7.0)**,
  aucune route, aucun droit, aucun fait.
  - **Ajouts** : paramètre facultatif `?forme=apercu` sur `GET …/documents/{documentId}/fichier` (le PDF converti,
    relayé) ; l'aperçu d'un DOCX ou d'un XLSX déposé rend `200 { mode: 'PDF', url: '…/fichier?forme=apercu', pages: null }`
    au lieu de `422` quand il est rangé chez D ; refus neufs `503 CONVERSION_OCCUPEE` (`details.reessayerDansSecondes`,
    `Retry-After`) et `503 STOCKAGE_INDISPONIBLE` ; raison neuve `CONVERSION_ECHOUEE` de `422 APERCU_INDISPONIBLE`.
  - **Configuration** : `DOCUMENT_SERVICE_URL` + `DOCUMENT_SERVICE_JETON` (32 caractères au moins), sinon l'entrepôt
    provisoire ; une adresse sans jeton valable refuse le démarrage.
  - **À A** (FE-140, FE-152) : l'aperçu des DOCX et XLSX déposés est servi ; `503 CONVERSION_OCCUPEE` se réessaie après
    `reessayerDansSecondes`. **À D** : branchement sur `95a9466`, clé de reprise `bilan-fichier:<fichierId>`.
- **2026-12-01 (STORY-1111), PUBLIÉ** (bilan #202, `dev` `afcc941`) — conforme à l'annonce ; manifeste 0.7.0 sha256
  `ac02bb8ecd81616e11e7ea4070288205f5b60e8e3bc5f2849bcbe7603a6173f2`. Précision : la simulation du différé est marquée
  `SansEcritureFinancement` (la garde la traite en lecture). **B** prévenu avec le SHA (recopie au catalogue). Annonce :
- **2026-12-01 (STORY-1111), ANNONCÉ avant le code** — **les aides à la décision du dossier de financement**
  (`prospera-bilan-service`, dossiers de C `modules/financement` et `modules/bilan/projection/`). Fiche :
  `stories/STORY-1111.md` (D-1111-1 → 9 de A, D-1111-10 → 23 du 01/12). Manifeste M49 **0.7.0** : quatre lectures et la
  simulation (qui n'écrit rien) dans `routesLectureSeule`, **aucun droit neuf, aucun fait**.
  - **Routes neuves** (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes et portée que 1083) :
    `GET /hypotheses/suggestions`, `GET /hypotheses/credibilite`, `GET /montant-soutenable`, `POST /simulations/differe`
    (200), `GET /scenarios/comparaison` (consulter) ; `POST /projection/depuis-historique` (201), `POST
    /montant-soutenable/appliquer` (200) et `DELETE` (200), `POST /projection/prudent` (201) (préparer, brouillon seul).
  - **Champs** : `scenarioPrudent` (`{ hypothesesId }`, `PATCH`, création, correction d'un `REMIS`) ; `verdict: { mot,
    seuil }` sur chaque valeur de `…/indicateurs` (ajouté) ; `ventilationExploitation: PROJET_DES_L_ACQUISITION` servi
    par `…/tresorerie-mensuelle` quand le jeu retenu est celui de la projection construite (D-1111-20).
  - **Refus neufs** : 409 `PROJECTION_DEJA_RETENUE`, `AUCUN_AJUSTEMENT` ; 422 `HISTORIQUE_INSUFFISANT`,
    `AUCUN_MONTANT_SOUTENABLE`, `PRET_DU_PROJET_ABSENT`, `PROJECTION_NON_CONSTRUITE` ; 400 `DIFFERE_INVALIDE` (code de
    1084). Piste : `FINANCEMENT_MODIFIE`, gestes `PROJECTION_CREEE`, `PRUDENT_CREE`, `MONTANT_AJUSTE`, `MONTANT_RETABLI`.
  - **À B** : recopie de 0.7.0 au catalogue, à l'annonce de la fusion (SHA de bilan). **À A** (FE-157) : les formes de
    D-1111-12 → 19, les valeurs de référence recalculées (D-1111-23), `MAINTENANCE_NON_SAISIE` (les investissements de
    maintenance de la maquette sont des valeurs de démonstration).
- **2026-12-01 (STORY-1110), PUBLIÉ** (bilan #201, `dev` `88bad83`) — conforme à l'annonce ; manifeste 0.6.0 sha256
  `86b6d8e8993fb21be1ebb17dd4dc405be718226bd50ec95b69c9b97b14f9faa3`. **B** prévenu avec le SHA (recopie au catalogue),
  **D** informé (mode `TABLEAU`). Annonce :
- **2026-12-01 (STORY-1110), ANNONCÉ avant le code** — **la trésorerie mensuelle de la première année du projet**
  (`prospera-bilan-service`, dossier de C `modules/financement`). Fiche : `stories/STORY-1110.md` (D-1110-1 → 9 de A,
  D-1110-10 → 21 du 01/12). Manifeste M49 **0.6.0** : une lecture de plus dans `routesLectureSeule`, **aucun droit neuf,
  aucun fait**.
  - **Routes neuves** (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes et portée que 1083) :
    `GET /tresorerie-mensuelle` (consulter) ; `POST /tresorerie-mensuelle/export` (préparer, brouillon seul, 201 : le
    document généré, forme de `POST …/documents`).
  - **Forme** : D-1110-15 (`statut` `CALCULE` | `INCALCULABLE`, `motif`, `ouverture`, `mois[]`, `moisNegatifs[]`,
    `controle.decembre` et `controle.exercices[]`, `ventilationExploitation`, `avertissements[]`). Motif neuf
    **`ACQUISITION_HORS_HORIZON`** ; avertissements neufs `INVESTISSEMENT_DU_PROJET_HORS_PROJECTION`,
    `APPORT_DU_PROJET_HORS_PROJECTION`.
  - **Refus** : `422 ECART_AVEC_LE_PLAN_ANNUEL` (`details.exercices`, jamais servi) ; à l'export, `422` avec le motif
    d'un plan incalculable pour code, `409` hors brouillon (comme 1083).
  - **Documents** (contrat de 1104) : `origine: GENERE`, `cible: PIECE_EXIGENCE`, `cibleId: PLAN_TRESORERIE_MENSUEL` ;
    l'aperçu d'un tableur généré sert `mode: 'TABLEAU'` et `tableau: { feuille, lignes }` (valeur neuve de `mode`) ; un
    tableur déposé reste `422 APERCU_INDISPONIBLE`.
  - **À B** : recopie de 0.6.0 au catalogue, à l'annonce de la fusion (SHA de bilan). **À A** (FE-157) : D-1110-15 et
    D-1110-18 ; la part d'exploitation du projet arrive avec 1111 (D-1110-12). **À D** (1213) : le mode `TABLEAU`.
- **2026-12-01 (STORY-1106), PUBLIÉ** (bilan #200, `dev` `90491ad`) — conforme aux annonces ; manifeste 0.5.0 sha256
  `e33ddb027250a3cdc38d3a9770b5071d1598da66e029ce785bbf615682d767b7`. **B** prévenu avec le SHA (recopie au catalogue). Annonce :
- **2026-12-01 (STORY-1106), ANNONCÉ avant le code** — **les garanties saisies par le cabinet, leur décote et la
  couverture retenue** (`prospera-bilan-service`, dossier de C `modules/financement`). Fiche : `stories/STORY-1106.md`
  (D-1106-1 → 9 de A, D-1106-10 → 22 du 01/12). Manifeste M49 **0.5.0** : trois lectures de plus dans
  `routesLectureSeule`, **aucun droit neuf, aucun fait**.
  - **Routes neuves** (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes et portée que 1083) :
    `GET /garanties`, `GET /garanties/types`, `GET /garanties/suggestions` (consulter) ; `POST /garanties` (201),
    `PUT /garanties/{garantieId}`, `DELETE /garanties/{garantieId}` (204) (préparer, brouillon seul, 20 au plus).
  - **Champs** : dans le contenu de chaque version, `garantiesSaisies[]` ; sur le dossier, `garantiesTexteHerite`
    (le texte de 1083, lu) ; `garanties` (texte) reste lu, **déprécié**, et toute écriture qui le porte est refusée
    `400 CHAMP_REMPLACE` (`details.parGaranties`).
  - **Refus** : `404 GARANTIE_INTROUVABLE`, `422 GARANTIES_TROP_NOMBREUSES`, `GARANTIE_TYPE_INCONNU`,
    `VALEUR_OU_POURCENTAGE_REQUIS`, `POURCENTAGE_HORS_TYPE`, `PATRIMOINE_HORS_TYPE`, **`VALEUR_HORS_TYPE` (neuf,
    D-1106-12)**, `DECOTE_INVALIDE` ; `404 PROFORMA_INTROUVABLE` (suggestion retenue) ; `409` comme 1083.
    Avertissements non bloquants : `COUVERTURE_SOUS_REPERE`, `GARANTIE_SANS_PIECE`.
  - **Documents** : la cible `GARANTIE` de `POST …/documents` (contrat D-1104-9) se résout désormais (la garantie doit
    exister dans le dossier).
  - **À B** : recopie de 0.5.0 au catalogue, à l'annonce de la fusion (SHA de bilan). **À A** (FE-154) : la forme de
    D-1106-18.
  - **Complément annoncé avant la fusion (01/12, D-1106-23, D-1106-24)** : les mois mouvementés des comptes 52 de 1105
    se lisent désormais chez la comptabilité (STORY-1144 de B) ; la `raison` d'une suggestion de banque gagne la valeur
    **`MOUVEMENTS_NON_AUTORISES`** (403 de la comptabilité : même repli `NOUVEAU_CLIENT`, `PAR_DEFAUT`). **À A** (FE-152) :
    un texte d'écran pour cette raison (« la comptabilité de ce dossier ne vous est pas ouverte »).
- **2026-12-01 (STORY-1105), PUBLIÉ** (bilan #199, `dev` `5969124`) — conforme à l'annonce ; manifeste 0.4.0 sha256
  `9a7a951963252453c60db0eeb3e90841cdeab1dc835fbeaa42534b3a1ed8c5af`. **B** et **D** prévenus avec le SHA. Annonce :
- **2026-12-01 (STORY-1105), ANNONCÉ avant le code** — **plusieurs banques par demande, la relation du client avec
  chacune, le profil de l'entreprise** (`prospera-bilan-service`, dossier de C `modules/financement`). Fiche :
  `stories/STORY-1105.md` (D-1105-1 → 8 de A, D-1105-9 → 20 du 01/12). Manifeste M49 **0.4.0**
  (`manifestes/financement.manifest.ts`) : deux lectures de plus dans `routesLectureSeule`, **aucun droit neuf, aucun
  fait**.
  - **Routes neuves** (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes et portée que 1083) :
    `GET /banques`, `GET /profil` (consulter) ; `PUT /banques`, `PUT /profil`, `DELETE /profil/surcharge` (préparer,
    brouillon seul).
  - **Champs** : sur le dossier et dans le contenu de chaque version, `banques[]` (`id`, `code`, `libelle`,
    `versionReferentiel`, `relation`, `relationSource`, `note`) et `profil` (`valeur`, `source`, `valeurDeduite`,
    `dateCreation`, `dateCreationSource`, `ageMois`, `exercicesValides`, `motif`, `fige`, `figeLe`).
  - **Comportement qui change (cassant, annoncé par D-1105-6)** : `POST /` exige `banques` (1 à 3) ; **`banque` envoyé au
    `POST`, au `PATCH` ou à `POST …/versions` ⇒ `400 CHAMP_REMPLACE`** (`details.parBanques`) ; `banque` reste **lu**
    (= `banques[0]`, déprécié) pendant 0.4.0. Le profil est figé au passage `PRET`, qui exige au moins une banque. Le repère
    d'apport passe à 30 % pour une jeune société (D-1105-15). Migration des dossiers existants au démarrage (D-1105-17).
  - **Refus neufs** : `BANQUES_TROP_NOMBREUSES`, `AUCUNE_BANQUE`, `RELATION_INVALIDE`, `MOTIF_REQUIS` (422),
    `BANQUE_EN_DOUBLE`, `BANQUE_DEJA_SUIVIE` (409), `BANQUE_INTROUVABLE` (404), `CHAMP_REMPLACE` (400).
  - **Ouvert** : la relation se déduit par le port `MouvementsBancairesDuDossier`, sans source réelle aujourd'hui
    (`NOUVEAU_CLIENT` par défaut) → **B** (comptabilité : les mois mouvementés des comptes 52). **→ B** : recopier
    `financement` 0.4.0 au catalogue (depuis 0.3.0, #99 `16c9995`). **→ A** (information) : FE-152 peut coder sur ce contrat.

- **2026-12-01 (STORY-1104), PUBLIÉ** (bilan #198, `dev` `7835d04`) — conforme à l'annonce, plus deux refus de la même
  famille : `PROFORMA_DATES_INCOHERENTES` (422, validité avant l'émission) et `FRAIS_ANNEXES_TROP_NOMBREUX` (422, 20 au
  plus). `GET /projet` publie aussi `manques`, `proformasExpires`, `proformasSansPiece`, `avertissements` ; le fichier
  est servi `inline` avec `X-Content-Type-Options: nosniff`. **B** et **D** prévenus avec le SHA. Annonce :
- **2026-12-01 (STORY-1104), ANNONCÉ avant le code** — **le projet financé et le contrat des documents du dossier**
  (`prospera-bilan-service`, dossier de C `modules/financement`). Fiche : `stories/STORY-1104.md` (D-1104-1 → 11 de A,
  D-1104-12 → 22 du 01/12). Manifeste M49 **0.3.0** (`manifestes/financement.manifest.ts`, sha256 LF `b8246f2f…`) :
  quatre lectures de plus dans `routesLectureSeule`, **aucun droit neuf, aucun fait, aucune migration**.
  - **Routes neuves** (sous `/api/v1/dossiers/{dossierId}/financements/{financementId}`, mêmes gardes et portée que 1083) :
    `GET /projet` (consulter) ; `PUT /projet`, `POST /projet/proformas`, `PUT` et `DELETE /projet/proformas/{id}`, `POST
    /projet/frais-annexes`, `PUT` et `DELETE /projet/frais-annexes/{id}`, `POST /emprunts/depuis-projet` (préparer,
    brouillon seul) ; `POST /documents` (multipart `fichier`, `cible`, `cibleId` ; préparer), `GET /documents?cible=&cibleId=`,
    `GET /documents/{documentId}/apercu`, `GET /documents/{documentId}/fichier` (consulter).
  - **Champs ajoutés** (ajout seul) : sur le dossier et dans le contenu de chaque version, `projet` (pro forma avec HT, TVA,
    statut `VALIDE`/`EXPIRE` calculé, `documentId` ; frais annexes ; `dateAcquisition`, `dateAcquisitionParDefaut` ; apport ;
    `besoinTresorerie` ; `cout`, `montantCalcule`) et `montantSource` (`CALCULE`/`SAISI`) ; sur l'emprunt, `lieAuProjet`.
    `montant` devient **facultatif** au `POST` du dossier (absent ⇒ calculé, D-1104-12).
  - **Comportement qui change** : `BROUILLON → PRET` refusé `409 PROJET_INCOMPLET` (`details.manques`) quand le projet
    manque (D-1104-6, D-1104-13) — un dossier d'investissement sans pro forma valide avec sa pièce ne passe plus `PRET`.
  - **Refus neufs** : `PROJET_INCOMPLET`, `PROFORMA_INTROUVABLE`, `FRAIS_ANNEXE_INTROUVABLE`, `PROFORMAS_TROP_NOMBREUX`,
    `PROFORMA_MONTANTS_INCOHERENTS`, `PROFORMA_SANS_OBJET`, `APPORT_SUPERIEUR_AU_COUT`, `MONTANT_DEMANDE_NUL`,
    `FORMAT_NON_ACCEPTE` (415), `FICHIER_TROP_VOLUMINEUX` (413), `FICHIER_ILLISIBLE`, `FICHIER_ABSENT`, `CIBLE_INTROUVABLE`,
    `DOCUMENT_INTROUVABLE`, `APERCU_INDISPONIBLE`.
  - **Rangement provisoire dans bilan** (D-1104-14) : `document-service` (à D) ne range pas encore ce contrat ; les octets
    vont dans `fichiers_financement` derrière un port, jusqu'à la demande **→ D** ci-dessous. Aperçu : PDF et images
    servis ; DOCX/XLSX `422 APERCU_INDISPONIBLE` jusqu'à la conversion de D (D-1104-15).
  - **→ B** : recopier `financement` 0.3.0 au catalogue. **→ A** (information) : FE-152 peut coder sur ce contrat ; seule
    la cible `PROFORMA` est servie (D-1104-16).

- **2026-12-01 (STORY-1168), PUBLIÉ** (bilan #197, `dev` `cdb0f08`, `a64223b`) — conforme à l'annonce : sha256
  `83413c4a77bfd3928ffb5956c0882772ca279496889ef8401a37f932820d4e50` confirmé ; dix-sept paquets au catalogue ; aucune
  route, aucun champ, aucun événement. **B** (`moneyvibes-apps-f3`) et **D** prévenus avec le SHA. Annonce :
- **2026-12-01 (STORY-1168), ANNONCÉ avant le code** — **`zone-franche-togo@1.1`, un référentiel packagé de plus**
  (`prospera-bilan-service`, dossier de C : les paquets de la zone franche). Fiche : `stories/STORY-1168.md`
  (D-1168-1 → 5). **Aucune route, aucun champ, aucun code de refus, aucun événement, aucune migration ne change.**
  - **Le paquet** : la présentation de `syscohada-revise@2.4` (cascade corrigée en `@2.2` : `AD`/`AI`/`AQ` en
    sous-totaux ; 185/188 de `@2.3` ; plan officiel complet et 404/413/415 de `@2.4`) et le paquet fiscal dérogatoire de
    `@1.0`, inchangé ; sha256 annoncé `83413c4a77bfd3928ffb5956c0882772ca279496889ef8401a37f932820d4e50` (confirmé à la
    publication). Une entité en zone franche obtient enfin une liasse `valide: true` (constat de 1118).
  - **`zone-franche-togo@1.0` reste servi à l'octet** (`58e5bc99…`) ; aucun autre artefact ne bouge. `GET
    /api/v1/referentiels` publie **dix-sept** paquets. Rien ne bascule seul : une organisation reçoit `@1.1` par son
    octroi (entitlement), jamais « la dernière version ».
  - **Pas de recopie dans `balance-service`** (la zone franche n'y est pas packagée, comme `@1.0`).
  - **→ D** (`dossier-service`, prêté à D) : le miroir des paquets ; **→ B** (catalogue) : la transcription des couples
    packagés et le dépôt de la version (« Demandes aux autres groupes »).

- **2026-12-01 (STORY-1167), PUBLIÉ** (fiscal #100, `dev` `9ab5245`) — conforme à l'annonce, sans écart de contrat.
  Précisions : le fait est écrit à l'outbox sous la session de la transition **avant** ses actes (une panne du journal
  l'efface aussi) ; un registre sans outbox qui reçoit un fait refuse la transition dans la transaction ;
  `gedPieceId` part en minuscules. **D prévenu** (SendMessage, forme exacte ; rien à étendre dans `ged.fiscal`).
  Annonce :
- **2026-12-01 (STORY-1167), ANNONCÉ avant le code** — **la validation du client devient une pièce de la GED**
  (`prospera-fiscal-service`, dossier `obligations` ; Kafka produit). Fiche : `stories/STORY-1167.md` (D-1167-1 → 8).
  **Aucun contrat existant ne change** : aucune route, aucun champ, aucun code de refus, aucun schéma (l'octet
  `51838a86…3493` de `fiscal.depot.piece-archivee` v1 reste celui de la GED), aucune collection ni migration, aucun droit.
  - **Une nature de plus émise : `VALIDATION_CLIENT`**, avec `pieceGed { pieceId: gedPieceId, version: gedVersion,
    sha256: l'empreinte de la pièce sans préfixe }`, sans `piece`. **Au dépôt** (`A_DEPOSER → DEPOSEE`, `POST
    /api/v1/obligations/{id}/transition`), dans la transaction de l'état et de la version scellée, pas à la consignation
    (D-1167-1) : un fait par obligation déposée dont la pièce courante désigne une pièce de la GED (`^[0-9a-f]{24}$`) et
    valide le déclaré déposé ; `numero` = la version scellée, `depotId` = son dépôt engagé, `date` = `recueLe` (le jour de
    l'accord), `occurredAt` = l'instant du dépôt. Rien ne part sans pièce, sur une pièce périmée, une référence libre, une
    mention, ou **sans dépôt engagé** pour la version (le schéma exige `depotId` : nommé au journal du service, D-1167-2).
  - **Précision** : quand le fait part, la pièce lue entre dans la comparaison-échange du dépôt même si le dossier
    n'exige pas l'accord (`TRANSITION_CONCURRENTE` si elle a bougé) ; les refus de 324 et 325 ne changent pas.
  - **Classes partagées** : `RegistreObligations.transitionner` gagne `faits` (facultatif) ; `MongoRegistreObligations`
    reçoit `OutboxService` en dernier paramètre facultatif ; `CycleObligationsService` reçoit `RegistreEngagementsDepot`
    (port de D, lu) ; `ObligationsModule` fournit **en lecture** l'adaptateur de D `MongoRegistreEngagementsDepot` et le
    modèle `DepotDeclarationEnBase` (**D annonce à C tout changement de leur constructeur**). `RegistreValidationsClient`
    et `MongoRegistreValidationsClient`, instanciés par `DepotsModule` : **inchangés**. Aucun fichier de `depots`.
  - **→ D** (`document-service`, groupe `ged.fiscal`) : **information, rien à étendre** — `rattacher` lit déjà
    `VALIDATION_CLIENT` ; elle arrive au dépôt (une par `(obligation, numero)`, la clé de la GED).

- **2026-12-01 (STORY-1166), PUBLIÉ** (notification #94, `dev` `ee1a931`) — conforme à l'annonce, une précision : la garde
  « aucun secret sur le bus » ne nomme plus `numero` seul (il trouvait `fondsNumero`), `numeroMobile` est nommé (D-1166-14).
  Annonce :
- **2026-12-01 (STORY-1166), ANNONCÉ avant le code** — **les alertes de l'archiviste arrivent au cabinet**
  (`prospera-notification-service`, prêté par D ; Kafka consommé). Fiche : `stories/STORY-1166.md` (D-1166-1 → 13).
  **Aucun contrat existant ne change** : les cinq faits `ged.*` de STORY-1123 sont lus tels que la GED les publie
  (`schemaVersion` 1 seulement) ; aucune route, aucun topic produit, aucun schéma de `contracts/`.
  - **Consommateur neuf** : groupe `notification-alertes-archives` (variable facultative `KAFKA_ALERTES_ARCHIVES_GROUP_ID`),
    un membre abonné à `ged.original.retour-en-retard`, `ged.conservation.echeance-proche`, `ged.quota.depasse`,
    `ged.integrite.ecart`, `ged.destruction.changed` ; supervisé (`/health`) ; un fait lu plus de 72 h après son
    `occurredAt` ne part pas.
  - **Onze modèles système neufs** (`in-app` et `email`, `fr` et `en`), dans `CLES_ADRESSEES_A_UN_MEMBRE` :
    `archives-original-en-retard`, `archives-echeance-conservation`, `archives-quota-depasse`, `archives-integrite-ecart`,
    `archives-integrite-journal-rompu`, `archives-destruction-proposee`, `-visee`, `-refusee`, `-accordee`, `-abandonnee`,
    `-executee` (variables dans la fiche ; ni lien, ni montant, ni identifiant interne).
  - **Destinataires** : ceux du fait encore membres actifs ; sinon les associés actifs (`TENANT_ADMIN`) ; jamais `par`
    d'une destruction. Clé d'idempotence `archives:<eventId>`, module appelant `notification-service`.
  - **Socle** : `ConsommateurReadModel.lire` reçoit le topic en troisième paramètre facultatif (ajout ; les sept
    consommateurs existants l'ignorent).
  - **→ D** (titulaire) : information ; la cloche montre ces messages sans changer de forme. **→ B** : la demande « → D
    (26/11, STORY-1123) » est servie par C dans le dépôt prêté (aucun changement de la GED demandé).

- **2026-12-01 (STORY-1165), PUBLIÉ** (notification #93, `dev` `45fb9e9`) — conforme à l'annonce, une précision : le
  module appelant inscrit sur les envois est **`notification-service`** (celui de la porte interne, STORY-651), pas
  `notification`. Annonce :
- **2026-12-01 (STORY-1165), ANNONCÉ avant le code** — **l'alerte d'échéance fiscale arrive au cabinet**
  (`prospera-notification-service`, prêté par D ; Kafka consommé). Fiche : `stories/STORY-1165.md` (D-1165-1 → 13).
  **Aucun contrat existant ne change** : `fiscal.obligation.alerte-echeance` v1 est lu tel que le fiscal le publie
  (`schemaVersion` 1 seulement) ; aucune route, aucun topic produit, aucun schéma de `contracts/`.
  - **Consommateur neuf** : groupe `notification-echeances-fiscales` (variable facultative
    `KAFKA_ECHEANCES_FISCALES_GROUP_ID`), supervisé (`/health`). Un fait lu plus de 72 h après son `occurredAt` ne part
    pas (D-1165-8).
  - **Deux modèles système neufs** (`in-app` et `email`, `fr` et `en`) : `echeance-fiscale-a-preparer` (`obligation`,
    `periode`, `dateEcheance`, `joursRestants`) et `echeance-fiscale-depassee` (`obligation`, `periode`, `dateEcheance`,
    `joursDeRetard`), dans `CLES_ADRESSEES_A_UN_MEMBRE` : seule la porte interne les fait partir (route d'un utilisateur :
    `422 CHEMIN_D_ENTREE_INADAPTE`).
  - **Destinataires** : le `responsable` s'il est membre actif, sinon les `TENANT_ADMIN` actifs (les associés) ; cloche et
    e-mail à chacun ; clé d'idempotence `echeance-fiscale:<eventId>`, module appelant `notification-service`.
  - **→ D** (titulaire) : information ; la cloche (`GET /api/v1/cloche`) montre ces messages sans rien changer à sa forme.

> Entrées d'avant le lot 8 : archivées le 2026-12-01 dans `coordination/journal-groupe-C-archives.md`
> (§ « ⚠ Contrats »).

## Questions à l'utilisateur ou au PO

- **❓ 2026-12-06 — STORY-1210 : un avoir partiel sur la première échéance du filleul annule-t-il le parrainage ?** **Choix par défaut appliqué : non** — seul un avoir qui annule toute la première échéance l'annule (D-L8-15, « un avoir qui annule la première facture ») ; un avoir partiel est un geste commercial. L'autre choix : tout avoir annule. (Aujourd'hui aucun avoir ne vise une échéance d'abonnement : la règle est prête pour le jour où il y en aura.)
- **❓ 2026-12-02 — STORY-1209 : le bandeau « Vous venez de la part du Cabinet Diallo & Associés » s'affiche-t-il avant la création du compte ?** Il demande une route publique qui résout un code en nom de cabinet (surface non authentifiée de plus, liste énumérée de STORY-253 tenue par B ; elle dit à qui devine un code qu'un cabinet est client). **Choix par défaut appliqué : pas de route publique** ; l'écran montre le code reçu par le lien, et la confirmation après la première connexion dit le nom du parrain et si le code est retenu. L'autre choix : une route publique en lecture, bornée, décidée avec B.
- **❓ 2026-12-02 — STORY-1208 : un cabinet sans le module `paiement` actif (ou au KYC non approuvé) voit-il son
  code de parrainage ?** Le gate d'AD-16 couvre toute route métier de `paiement` (invariant de STORY-239, tenu par B).
  **Choix par défaut appliqué : le gate s'applique** ; l'équipe commerciale lit tout code par la console (1209).
  L'autre choix : une exception nommée pour `modules/parrainage` (authentifié, sans KYC ni module), décidée avec B.
- ✅ **Répondue par B le 02/12 (unités mineures), appliquée par STORY-1107 (D-1107-13).** **❓ 2026-12-02 — STORY-1086 : l'unité des montants de la liasse lus par le module `financement`.** Les exports des
  états divisent les montants de la liasse par 10² (unités mineures, `montant.ts`) ; l'historique et l'analyse lus par
  `financement` (1109, 1111, 1086) les prennent tels quels, en FCFA. Les tests de référence sont cohérents (montants
  semés en FCFA) ; un vrai jeu d'états, s'il porte des centimes, sortirait cent fois trop grand dans le dossier pour la
  banque. **Faut-il convertir à la lecture ?** Choix par défaut : rien ne change tant qu'une liasse réelle validée n'a
  pas été vérifiée de bout en bout (à faire avec B, qui tient le jeu d'états).
- **❓ 2026-12-02 — STORY-1086 (D-1086-14) : l'analyse dans les exports existants des états (AC-3)** — hors du dossier de
  C ; choix par défaut : une story à placer au prochain plan, avec B.
- **❓ 2026-12-01 — STORY-1109 (D-1109-23) : la projection d'une jeune société depuis le questionnaire.** Le moteur du
  prévisionnel projette par taux de croissance depuis les produits d'une base validée ; une jeune société sans exercice
  complet n'en a pas (produits nuls). Le questionnaire alimente donc le plan d'affaires (CA visé, marge brute, charges
  fixes, excédent estimé) mais ne crée pas de jeu du prévisionnel. **Faut-il ouvrir une story pour un levier « produits
  par exercice » dans le moteur ?** Choix par défaut : plus tard, sans fiche ; le plan d'affaires montre les trois années
  du questionnaire.
- **❓ 2026-11-27 — STORY-566 (D-566-5) : le dirigeant SALARIÉ face au gérant majoritaire.** Une ligne de rémunération ne
  désigne un redevable que si elle est `DIRIGEANT` ou `ASSOCIE` (563), et le calcul social range ces types sous
  `REMUNERATION_GERANT` (CGI Art. 28 : 20 %, « sans abattement d'aucune sorte ») ; leurs cotisations attendent une
  affiliation que le paquet ne déclare pas (`cnss.affiliation`, 364). Or un dirigeant **salarié** (directeur général de SA,
  gérant minoritaire de SARL) relève de l'Art. 26 (le forfait de 28 %), comme un salarié. **Faut-il distinguer, sur la ligne
  ou sur le redevable, le dirigeant salarié du gérant majoritaire, et sourcer l'affiliation CNSS des dirigeants ?**
  **Choix par défaut** : non au lot 7 ; l'explication d'un dirigeant sort `BLOQUEE`, nommée mois par mois (jamais chiffrée
  comme un salarié) ; elle se chiffre dès que le calcul social chiffre la ligne. À trancher avec un fiscaliste togolais.

- **❓ 2026-11-27 — STORY-350 (D-350-5) : les comptes et la tolérance du rapprochement social.** Le paquet Togo 2026 rapproche
  les cotisations dues du **crédit de 431** « Sécurité sociale », la part patronale du **débit de 664** (le compte que le
  paquet range déjà à `CNSS_PATRONALE`), les retenues d'IRPP du **crédit de 447** « État, impôts retenus à la source » (447
  peut porter d'autres retenues : l'écart le montre), avec une tolérance de travail de 1 000 F. **Choix par défaut** : ces
  trois couples, à confirmer par un expert-comptable togolais ; une autre valeur entre au paquet, sans livraison du fiscal.

- **❓ 2026-11-27 — FE-097 de A (D-FE097-4, D-FE097-5) : le terrain et les durées usuelles.** (a) Le registre des
  immobilisations doit-il tenir les biens **non amortissables** (terrains, sauf gisements et terrains agricoles, que le plan
  amortit en 282) ? STORY-526 (M9) les a exclus ; les admettre change le plan (527), la publication des dotations et la
  note 3 (528) — une story à placer. **Choix par défaut** : non au lot 7 ; l'écran de A garde le terrain hors du registre.
  (b) Une **table de durées usuelles** par catégorie de bien : le CGI (Art. 100) renvoie aux « usages de chaque nature
  d'industrie, de commerce ou d'exploitation », sans table, et aucun référentiel du dépôt n'en porte. **Choix par défaut** :
  aucune table ; la durée proposée est celle du dernier bien du même compte au registre (servie), comme la maquette validée
  le 27/11 (« sans table d'usages pour l'instant ») ; une table sourcée (texte ou décision du PO) entrerait au référentiel.

- **2026-11-27 — STORY-342 (D-342-12) : réponse trouvée au texte pour la question du dessous.** LPF Art. 460 : « Les
  impôts et taxes visés par la législation fiscale sont payables à la caisse de l'Office » — règle générale de toutes les
  impositions ; 342 l'inscrit au paquet pour la TVA et le solde de TPU (« caisse de l'Office », cité), et l'ordre ne porte
  plus la réserve `ORGANISME_A_CONFIRMER` pour elles. Reste à valider par un fiscaliste, comme tout le paquet ; le
  télé-paiement, lui, est nommé par le même article (délai supplémentaire de trois jours), sans portail décrit.
- **❓ 2026-11-27 — STORY-341 (D-341-5) : où se paient la TVA et le solde de TPU ?** Le corpus OTR 2025 nomme la caisse des
  acomptes d'IS et de TPU (« caisse du receveur des impôts », LPF Art. 55 et 57), de la RSH (« caisse du receveur chargé du
  recouvrement », Art. 99) et de la retenue d'IRPP (« caisse du service des impôts », Art. 27) ; il ne la nomme ni pour la
  TVA (Art. 60 : la déclaration se souscrit « auprès du service des impôts ») ni pour le solde de TPU (Art. 57 : « acquitté
  spontanément, au moment du dépôt des états financiers »). **Choix par défaut** : `aConfirmer` au paquet ; l'ordre est
  produit avec la réserve `ORGANISME_A_CONFIRMER`, jamais un organisme supposé ; à confirmer par un fiscaliste togolais (et,
  s'il y a lieu, le télé-paiement de l'OTR, qu'aucun texte du corpus ne décrit).

- **❓ 2026-11-27 — STORY-340 (D-340-11, D-340-12) : le solde d'IS et ses crédits d'impôt.** LPF Art. 55 : le solde d'IS est
  « acquitté spontanément, au moment du dépôt de la déclaration de résultat » ; au catalogue du paquet, la DSF est déclarative
  (sans montant) et aucune obligation ne porte ce solde. Le moteur de balance-service le liquide déjà (`GET …/fiscal/liquidation` :
  max(IS ; MFP) − acomptes − crédits d'impôt), sur ses propres enregistrements d'acomptes et de crédits, distincts des payés des
  `IS_ACOMPTE` du fiscal. Faut-il une obligation `IS_SOLDE` (avec la DSF au réel), chiffrée par cette liquidation, ses acomptes
  pris des payés du fiscal ? **Choix par défaut** : nommé, non codé au lot 7 ; à placer. De même pour les retenues subies
  attestées (LPF Art. 99) et l'IRPP de la personne (déclaratif ; l'imputation des retenues de l'employeur est le calcul de 564,
  que 566 expliquera).

- **❓ 2026-11-18 — STORY-1016, décisions contestables (D-1016-1 → 10, fiche).** Les quatre qui comptent : D-1016-4 (rien
  ne part sans provision ouverte : un corporel jamais ouvert à la main n'est pas aligné), D-1016-6 (le corporel propose
  aussi : le montant est celui du gestionnaire), D-1016-7 (`GREC` propose comme `GEST`, le seuil glissant s'applique à lui),
  D-1016-10 (`sinistres` ne lit pas la réponse d'`assurance` : l'écran ne dit pas encore si l'alignement est retenu ou attend
  le `RESP`).
- **❓ 2026-11-17 — STORY-1002, question au PO : qui porte `sinistres.declaration.enregistree@1` ?** La spine (AD-16)
  le fait consommer par `liaison-assureur` ; aucune story ne le crée. Proposition de C : une story de C dans son lot 3
  (schéma dans `prospera-plateforme`, publication par `sinistres` à la déclaration, consommation par
  `liaison-assureur` qui enfile la ligne C-13), avec `sinistres.garantie.decidee@1` (différé par D-1001-5). En
  attendant, la déclaration ne part pas seule au LC.

Retenu par défaut le 2026-11-15, selon la règle de l'utilisateur (« appliquer ce que je recommande, contestable après
coup ») ; détail dans `stories/STORY-980.md`, « Décisions retenues par défaut » :

- **D-980-1** : le plan dit « gate `assurance` » pour STORY-980 ; la spine (AD-3) et le manifeste disent **un gate par
  module**. Retenu : `SINISTRES_NOT_ENTITLED` et `EXPERTISES_NOT_ENTITLED`. Le code `assurance` reste celui de
  `prospera-assurance-service`.
- **D-981-1 / D-981-2** : en attendant l'état publié, la position de `compta-cima` se lit dans la configuration du droit
  `assurance` (même forme que le contrat figé), **éteint par défaut** ; refus nommé `COMPTA_CIMA_ETEINTE`, après le droit
  et avant la lecture seule. Si le PO veut la comptabilité CIMA **allumée par défaut** pour les cabinets, c'est un
  changement d'une ligne, mais il contredit « un nom absent se lit éteint ».
- **D-983-8** : la liste des champs et pièces de santé du registre est un **défaut** tiré de FR-9, FR-70 et R5 ; le
  médecin-conseil et le juriste la relisent (J-02).
- **D-992-1 → D-992-6** (`stories/STORY-992.md`) : natures non reçues en paramètre ; correspondance des natures ;
  police « à relire » jugée sur l'objet `police` de l'organisation ; garde par une table `2026.2` ; alerte « sans
  numéro » avec 999 ; `numeroOfficiel` facultatif dans `dossier.changed`.
- ~~**D-991-2 — question au PO**~~ **TRANCHÉE le 2026-11-16 par l'utilisateur** (« oui il faut l'y autoriser ») :
  `liaison-assureur` consomme `sinistres.dossier.changed@1` (source de C-17). AD-16 et le manifeste `liaison-assureur`
  amendés (PR « amendement AD-16 ») ; la consommation se code avec la story qui envoie C-17.
- **D-993-1, D-993-2 — amendements d'AD-16 retenus par défaut, contestables** (même PR) : les faits `.recu` des objets
  du contrat portent leurs champs métier non personnels ; `assurance` consomme `liaison-assureur.fraicheur.changed@1`.
- **D-1014-1 → D-1014-10** (`stories/STORY-1014.md`) : un référentiel, un champ `genre` (garages et assureurs adverses
  hors story) ; externe sans agrément daté = non désignable (échec fermé) ; la date de fin est le dernier jour valide ;
  un agrément qui échoit après la désignation ne touche pas la mission ; règles de fiche (interne = `SALARIE`, domaines
  paramétrés) ; « non désignable » prouvé par `exigerDesignable` + route de contrôle (409) + `designation` de chaque
  ligne ; le gestionnaire ne voit que les désignables ; prolongation = pièce obligatoire, date qui suit l'actuelle ;
  paramètre figé `experts-2026.1.json` ; manifeste amendé pour la fiche en lecture seule. ⚠️ Écart : aucun
  `docker compose up` du service pour cette story (plan : « Docker : non ») ; droits fins `expertises:*` toujours à poser.

- **D-1010-1 → D-1010-10** (`stories/STORY-1010.md`) : pas de commande « arrêter l'évaluation » (c'est 1013) ; table
  `decompte-2026.1` datée, jugée à la survenance ; lignes entières de francs, demi vers le haut, arithmétique entière ;
  **le PRD se contredit sur 702 000** : indemnité calculée au franc (702 000) et repère arrondi (700 000), question au PO ;
  adaptateur du formulaire ; franchise après le plafond ; corporel renvoyé au barème ; matériel automobile renvoyé à 1012
  (point d'insertion : variante `PAR_AGE_SUR_PIECES` de `Vetuste`, table `2026.2`) ; alertes du décompte seulement.
  **→ PO** : l'écran affiche-t-il 702 000 ou 700 000 comme repère ? (défaut : 702 000, repère arrondi à côté).
- **D-1012-1 → D-1012-12** (`stories/STORY-1012.md`) : **table de vétusté distincte** (`vetuste-automobile-2026.1`) et non
  `decompte-2026.2` comme le pensait D-1010-9 (pas de rétroactivité, `decompte-2026.1` intacte, le décompte rend
  `tableVersion` et `tableDeVetusteVersion`) ; quatre catégories de pièces portant toutes la grille indicative de la
  démo (H-059) ; âge = année de survenance − année de mise en circulation, bornes comprises ; vétusté sur pièces seulement ;
  épave si la remise en état dépasse **strictement** la valeur vénale, sans vétusté, décision validée prioritaire, sans
  valeur vénale `A_DECIDER` ; RC seule fautif = zéro et `BLOQUANT`, franchise nulle en RC ; **« 775 000 » non reproduit**
  (entrées absentes de tout extrait) ; contexte en 5e paramètre de l'adaptateur ; alertes d'instruction (H-046) hors
  story. **→ PO** : la grille de vétusté de la compagnie (A-5, H-059) est à obtenir ; les quatre catégories attendent
  ses valeurs.
- **D-1018-1 → D-1018-3** (`stories/STORY-1018.md`) : deux montants « conformes » à l'arrêt (décompte au franc et
  indemnité proposée), tout autre se motive ; le nom d'écran est « indemnité proposée », le champ garde `reperePropose` ;
  le pas reste le paramètre `arrondi_indemnite_fcfa` (5 000, H-060). Contestables ; aucune question ouverte.
- **D-1017-1 → D-1017-9** (`stories/STORY-1017.md`) : brouillon dans la ligne du registre (jamais un dossier) ; une ligne
  du registre par usage, écrite par `sinistres` ; mots-clés et confiances en paramètre figé, formats dans le code ; police
  lue par son numéro seul (pas de recherche par plaque ou téléphone chez `assurance`) ; vocal refusé sans trace ; dates en
  jours ; « pas de blessé » = gravité légère ; lecture du registre et fait `sinistres.ia.decision.enregistree@1` renvoyés
  (manifeste) ; extracteur derrière un port pour l'IA commune. Contestables ; aucune question ouverte.
- **D-1013-1 → D-1013-12** (`stories/STORY-1013.md`) : commande à part avant la transition 7 ; montant obligatoire, au
  franc, jamais écrit d'office ; décompte calculé une fois et copié ; les DEUX tables jugées à la survenance ; ajout seul,
  motif dès la version 2, permis en instruction et en évalué ; rôles de la transition 7 et partie « évaluer » ; motif
  comparé au décompte (le chiffrage de l'expertise viendra avec FR-61) ; **la provision n'est pas réalignée** (motif
  absent de la liste fermée et du schéma : contrat) ; pas de fait `evaluation.arretee@1` ; alerte bloquante = refus
  (lever : à écrire) ; sans formulaire, pas d'évaluation ; corporel sans décompte. **→ PO** : veut-il que l'arrêt de
  l'évaluation propose la provision à `assurance` (motif `EVALUATION`, FR-76) dans une story de plus ? (défaut : oui,
  plus tard, avec l'ajout facultatif du motif au fait.)
- **D-1011-1 → D-1011-9** (`stories/STORY-1011.md`) : six familles de formulaires, AT et décès renvoyés au barème
  corporel ; champs seulement, ni calcul ni alerte (1010, 1012) ; version figée à l'entrée en instruction (à défaut au
  premier enregistrement) ; tout ou rien, défauts pour les facultatifs ; écriture en `EN_INSTRUCTION` par GEST, GREC, RESP ;
  enregistrer = acte `INSTRUIRE` ; aucune valeur dans la piste ni dans un fait ; lecture réservée (liste à confirmer avec
  l'annexe B) ; aucun champ de santé (le corporel aura son canal, FR-70).
- **D-1009-1 → D-1009-11** (`stories/STORY-1009.md`) : la demande se joint à la transition (pas de route) ; pièces
  demandées obligatoires ; catalogue de `pieces-2026.1`, pas de pièce libre ; motif de la pièce ou de la transition
  (10 caractères) ; pièce déjà attendue refusée, déjà reçue redemandable ; attente toujours celle de l'assuré ;
  suspension FR-85 non posée (date conservée) ; la piste nomme les pièces ; paramètre figé `demande-de-pieces-2026.1` ;
  constat `RELANCES_EPUISEES` levé avec les relances ; pièce rejetée gardant son motif. ⚠️ Écart : aucun
  `docker compose up` du service pour cette story (plan : « Docker : non »).
- **D-1008-1 → D-1008-7** (`stories/STORY-1008.md`) : l'ouverture = transitions 1 et 2 (3 en rattrapage), listes en
  paramètre figé ; corporel et recours exclus (FR-49 contre « grille par volet » du plan) ; rôle du fait `RESP` ou
  `GEST` ; estimation avant gravité, jamais d'erreur ; devise `XOF` du paramètre ; identifiant de proposition dérivé du
  dossier ; pas de ligne d'audit propre. ⚠️ Écart à connaître : le plan dit « grille par volet et gravité » alors que
  FR-49 réserve le corporel à la saisie humaine — C a suivi le PRD.
- **D-1007-1 → D-1007-5** (`stories/STORY-1007.md`) : dossier complet = passage de « il manque » à « aucune pièce
  obligatoire ne manque » sur un contrôle validé ; date du contrôle ; événement `ACCUSE_POSE` ajouté à l'arrêt (sans
  émettre `DOSSIER_COMPLET`, qui ouvre l'offre) et `DOSSIER_OUVERT` conservé ; l'accusé est un courrier du dossier ;
  posé une seule fois. ⚠️ Écart de lecture avec FR-48 (« s'arrête à l'envoi ») jusqu'à EPIC-220.

- **D-1006-1 → D-1006-8** (`stories/STORY-1006.md`) : l'interrupteur est `module.interrupteurs[]` du module
  `assurance` ; mêmes règles de droit que 1005 ; entrée illisible = éteinte ; un module fermé n'allume rien ;
  référentiels toujours lus dans `entitlement.changed` ; ordre de la garde inchangé ; collection
  `org_assurance_etat_publie` ; `src/vendor` hors lint.
- **D-1005-1 → D-1005-7** (`stories/STORY-1005.md`) : l'état publié décide seul, sans double lecture ; `LECTURE_SEULE`
  traduit en `ACTIVE` à échéance d'époque 0 ; espace = `INSTANCE_ESPACE`, l'autre est ignoré ; idempotence par
  `(epoque, numero)`, plus de registre d'`eventId` ; `reseau` reste un voisin suivi dans `sinistres` ; collection
  orpheline laissée ; erreur de lint de `document-service` corrigée ici.
- **D-1004-1 → D-1004-7** (`stories/STORY-1004.md`) : deux couches fail-closed ; `reseau` installé lu dans l'état
  des modules (voisin suivi) ; volet du GEST lu au registre ; périmètres de MED et CPT ; `noeudId` au dossier ; jamais
  la portée dans le jeton ; commandes du système hors portée.
- **D-1003-1 → D-1003-8** (`stories/STORY-1003.md`) : actes lus dans l'historique ; évaluer compte comme instruire ;
  affecter puis valider permis ; émettre n'est plus interdit à l'instructeur (FR-7) ; niveau 1 signé par RESP, DT ou
  DG ; cumul = montant évalué ; au-delà du niveau 1, aucun signataire seul ; le contrôle pose `CONTROLE_ABSENT`.
- **D-1015-1 → D-1015-10** (`stories/STORY-1015.md`) : le fait ne porte que des clés, la ligne C-13 chiffrée ; le
  déclarant est l'assuré saisi ; seule une déclaration créée publie (ni rattachement, ni recours) ; sans trousseau elle ne
  part pas seule (config `SINISTRES_TROUSSEAU` = `LIAISON_TROUSSEAU`) ; incomplète = écart `DECLARATION_INCOMPLETE` ;
  relevé déclenché après l'enfilage ; module en service requis (sinon écarté) ; garantie gardée par version sans envoi ;
  `LIAISON_ATTRIBUTEUR` ; garantie de la preuve jouée par `RESP`.
- **D-1002-1 → D-1002-8** (`stories/STORY-1002.md`) : registre tenu par `sinistres` ; poids de type à 1, poids de
  dossier non arrondi ; capacité de 20 points ; affecter est une commande hors transition ; cible surchargée ou absente
  = motif ; `RESP` seul ; fait du dossier inchangé ; envoi de la déclaration à la main dans la preuve.
- **D-1001-1 → D-1001-8** (`stories/STORY-1001.md`) : `assurance` calcule, `sinistres` lit par un port (jeton
  transmis) ; recevabilité ajoutée et datée ; pièce reçue = validée au contrôle ; délai de la garantie en jours
  calendaires, jamais sous le plancher ; différés nommés ; pièce de santé = première pièce médicale attendue ; un seul
  consommateur supervisé ; rôles du circuit du jeton chez `assurance`.
- **D-1000-1 → D-1000-7** (`stories/STORY-1000.md`) : déclaration rangée au dossier, jamais dans un fait ; doublon
  par empreinte HMAC à clé d'instance partagée ; le choix de l'agent dans la même commande ; délais de déclaration en
  paramètre (planchers légaux), celui de la garantie avec 1001 ; pas d'envoi de l'accusé ici ; formulaire facultatif
  pour cette version ; l'urgence trie les files.
- **D-996-1 → D-996-10**, **D-997-1 → D-997-7**, **D-999-1 → D-999-6** (fiches) : lecture par version et file
  BullMQ ; moteur du service hors des modules (`ocr` admis par l'invariant) ; seuils de lecture en paramètre `2026.2` ;
  contrôle par NUM, l'agent récepteur, GEST/GREC/RESP ; lots par NUM/RESP ; numéro `ARC-` par compteur, jamais rendu ;
  valeur des pièces en paramètre `2026.3` ; scellé sur les fichiers ; `/Cn` lié au précédent ; relances « à confirmer »
  (pas d'envoi) ; l'attente d'un tiers comme état du dossier, pas une échéance ; seuils du silence en paramètre.
- **D-998-1 → D-998-4** (`stories/STORY-998.md`) : volet en paramètre jusqu'à la portée (1004) ; files des autres
  modules lues par statut ; `prochainTermeLe` dérivé stocké ; dossiers muets et « à surveiller » en STORY-999.
- **D-995-1 → D-995-7** (`stories/STORY-995.md`) : dossier connu par `sinistres.dossier.changed` ; noms de routes et
  bucket proposés ; rôles lus dans le jeton ; types de la démo reliés aux classes du registre ; AES-256-GCM sans clé par
  défaut ; antivirus absent ⇒ « à scanner » ; `recue` au dépôt.
- **D-994-1 → D-994-6** (`stories/STORY-994.md`) : périmètre (lecture par `sinistres` et ouverture par la commande
  avec 1001) ; clé `DEC-` ; seuil glissant depuis la dernière validation du `RESP` ; grille chez `assurance` ; décision
  chez `assurance` ; propositions rejetées gardées sans fait.
- **D-993-3 → D-993-9** (`stories/STORY-993.md`) : version de la table choisie à l'ouverture du dossier ; gardes
  comptables par route ; `NON_INSTALLE` chez l'appelant ; `JAMAIS_LUE` sans fraîcheur reçue ; groupe
  `assurance.liaison-assureur` ; routes portées par l'organisation, pas par un dossier ; droits fins `assurance:*` pas
  encore posés (rôles tenant).
- **D-991-1 → D-991-6** (`stories/STORY-991.md`) : liste « à saisir » reportée à 992 ; graphie des sujets ;
  transactions de `liaison-assureur` par le stockage local asynchrone de Mongoose ; fraîcheur des fichiers 24 h ;
  `rang` = version de l'objet.
- **D-989-1 → D-989-8** (`stories/STORY-989.md`) : tâche différée à identifiant stable ; époque par la configuration ;
  constater sans envoyer (STORY-999) ; `survenuLe` à la création ; heures ouvrées = heures des jours ouvrés ; une
  échéance plus courte que sa fenêtre d'alerte est sous alerte dès son départ.
- **D-988-1 → D-988-7** (`stories/STORY-988.md`) : conditions lues dans les constats du dossier en échec fermé ; rôle
  exercé lu dans le jeton ; création minimale ; `COMITE` est une instance ; la version lue se contrôle avant la
  transition ; seule une commande acceptée consomme sa clé d'idempotence.
- **D-980-3** : **pas de KYC** dans le gate de `sinistres-service` (C2 ne demande que le droit du module). Si le PO veut
  le KYC de la compagnie à chaque requête, comme dans `assurance-service`, il le dit.

## Pièges rencontrés

- **(STORY-1089, 02/12) En `lean()`, un champ `Buffer` revient en `Binary` BSON** : `Buffer.from(binary)` rend un tampon
  **vide** sans erreur (lettre et scan servis à 0 octet, l'en-tête d'empreinte restait juste). Lire `binary.buffer`
  (borné à `length()`), ou ne pas passer par `lean()` pour des octets.
- **(STORY-1089)** L'outil d'écriture rend `\u2212`, `\u00A0`, `\b` d'un source TypeScript en caractères réels (ESLint
  `no-irregular-whitespace`, `\b` devenu un retour arrière) : écrire `String.fromCharCode(0x2212)` ou vérifier les octets.
- **(STORY-1089)** `docker compose run` ne donne pas au conteneur l'alias de son service : `--use-aliases` pour qu'un banc
  (`gate`) soit joignable par son nom. Et `createPublicKey(cléPublique)` lève sous Node 24 : exporter la clé publique
  directement.
- **(STORY-1168, 01/12) Une variable d'environnement est bornée à 128 Kio sous Linux** (`E2BIG`) : une spec qui passe un
  gros JSON à un processus fils par `env` (la garde de nomenclature, avec le plan complet de 1 410 comptes) est verte
  sous Windows et tombe dans l'image Node 24 en « Converting circular structure to JSON » (l'erreur du fils ne passe pas
  le canal du worker). Passer les données par l'entrée standard (`execFileSync(…, { input })`, `readFileSync(0)`).
- **(STORY-1168)** La suite unitaire complète de `bilan-service` dépasse 25 min sous la charge du poste (B, C, D) :
  la couper en deux par `--shard=1/2` et `--shard=2/2`, une prise du verrou chacune (≈ 15 min) ; l'e2e (≈ 2 min) à part.
- **(STORY-1168)** Dans `_wt-c-bilan`, les artefacts `assets/*.json` sortent en CRLF (pas de `.gitattributes` sur eux) :
  les supprimer et les réextraire avec `git -c core.autocrlf=false checkout` avant de lancer `build.mjs` ou de comparer
  une empreinte. Les sources (`scripts/referentiels/sources/`) aussi.
- **(STORY-1168)** Un script Python qui réécrit un autre script Python : `'\\r\\n'` dans une chaîne non brute y entre en
  vrais sauts de ligne, et le script réécrit ne compile plus. Écrire le code avec l'outil d'écriture, ou `repr()`.

- **(STORY-1167, 01/12) Git Bash réécrit `/provisionnement/…` et `/app/src` dans un `docker run`** : `bash:
  C:/Program Files/Git/provisionnement/…: No such file`, le MongoDB de conformité ne démarre pas et la suite tombe en
  « cannot join network namespace ». `MSYS_NO_PATHCONV=1` **devant chaque `docker run`**, jamais en `export` : exporté, il
  casse aussi les chemins passés à `python` et à `docker compose -f` (`C:\c\Users\…`).
- **(STORY-1167)** une méthode non `async` qui lève **avant** de rendre sa promesse (`if (…) throw` puis `return
  executerEnTransaction(…)`) lève de façon synchrone : `expect(f()).rejects` ne l'attrape pas. Lever dans le rappel.
- **(STORY-1167)** le push forcé d'une branche de travail (réunir ses commits WIP) est refusé par le classifieur : ouvrir
  la PR depuis une branche neuve, `git merge --squash` de la branche de travail, arbre vérifié identique.
- **(STORY-1167)** `python -I` ignore `PYTHONIOENCODING` : un script qui imprime `⛔` meurt en `cp1252` ; `python -I -X
  utf8`. Et une jonction `node_modules` dans un worktree se retire par `cmd /c rmdir` **avant** `git worktree remove`.

- **(STORY-1166, 01/12) une mutation qui rend un import ou une variable inutile ne compile pas** (`noUnusedLocals`,
  `noUnusedParameters` de notification) : 8 sur 32 au premier tour, comptées « COMPILATION » par le script. Écrire la
  variante qui garde le symbole (`cond && false`, `cond || true`, un `return` à la place d'un `throw` qui narrow), puis la
  rejouer.
- **(STORY-1166)** la garde « aucun secret sur le bus » de notification encadre le mot dans l'identifiant entier :
  `numero` y trouvait `fondsNumero`. Un contrat lu neuf peut la faire rougir sur un champ innocent : nommer le mot non
  ambigu, jamais une exception (D-1166-14).
- **(STORY-1166)** une commande d'attente au premier plan passe en arrière-plan après 180 s : borner les boucles à
  170 s, ou lancer en arrière-plan et attendre la notification.

- **(STORY-350, 27/11) `eslint --fix` retire un `as unknown as string` qu'il juge inutile**
  (`no-unnecessary-type-assertion`), puis `no-unsafe-assignment` refuse le `expect.stringContaining(…)` laissé nu dans un
  `toMatchObject` : passer par une variable `const x: unknown = expect.stringContaining(…)`.
- **(STORY-350)** un `cat > fichier` sans heredoc dans une commande composée attend l'entrée standard : la commande se fige
  jusqu'au délai de l'outil (elle est passée en arrière-plan, rien n'a été créé). Écrire les fichiers par l'outil d'écriture.
- **(FE-158, 27/11)** une deuxième campagne de mutations a été lancée sur le même checkout avant la fin de la première (sur
  d'autres fichiers, sans dommage : vérifié par `git status`, propre). Le piège de 339 vaut toujours : attendre le `FIN` du
  fichier `.txt` de la campagne, pas la fin apparente de son journal.
- **(STORY-350)** balance-service sert la balance de référence **sans lignes** (`GET …/balances/reference`, 1117) : les
  lignes se lisent par `GET …/balances/{id}`, en vérifiant que la balance relue est la balance désignée.

- **(FE-097 de A, 27/11) une propriété `@ApiPropertyOptional({ type: XDto, description })` se publie en `allOf: [{ $ref }]`**,
  pas en `$ref` direct : un test du contrat qui lit `.$ref` reçoit `undefined`. Lire `p.$ref ?? p.allOf?.[0].$ref` (le patron
  `refDe` de `openapi-contract.e2e-spec.ts`).

- **(STORY-340, 27/11) `git reset --soft origin/dev` pour réunir ses commits, après un `fetch` qui a avancé `dev`** : le commit
  « réuni » contenait l'**inverse** des commits de D fusionnés entre-temps (335 : 38 fichiers, 3 055 suppressions). Réunir sur
  **sa base d'origine** (`git reset --soft <base>`, puis `rebase origin/dev`), et lire `git show --stat` avant de pousser.
- **(STORY-340)** un `python - <<'EOF'` qui remplace une regex (`\b`, `\.`) avale les antislashs : `AssertionError: 0`. L'outil
  d'édition pour les motifs à antislash.
- **(STORY-340)** une attente `timeout 590 … until grep -q ^FIN` qui expire rend la main **avec le code 0** : la notification
  ne dit pas que la campagne est finie. Relire `^FIN` dans le fichier avant de conclure.
- **(STORY-340)** une mutation qui retire un rétrécissement de type (`estNature`, `texte`) ne compile plus (7 sur 49 au premier
  jet) : garder le garde et ajouter une condition (`&& x !== 'AVOIR'`), puis `as Type` au point d'usage (`avant2`).

- **(STORY-338, 27/11) un banc de conformité qui réemploie une taxe déjà déposée par un autre cas** : `obligation('TVA')` du banc
  des versions retrouve l'obligation que le premier cas a déjà scellée en version 1 ; un dépôt de plus rejoue le numéro 1
  (`E11000 version_de_l_obligation`). Prendre une taxe qu'aucun autre cas n'emploie (`IRCM`).
- **(STORY-338)** comptabilité : `src/module.manifest.spec.ts` compare la copie au checkout PARTAGÉ `prospera-stories` (379
  commits de retard sur ce poste) : il rougit sous Node 25 en local ; dans l'image (sans `prospera-stories`), il est ignoré.
  Vérifier la copie par `git show origin/main:manifestes/… | cmp` depuis le worktree `_wt-c-stories`.
- **(STORY-338)** la suite du socle de la comptabilité sous la charge : la course « une clôture au milieu de dix lettrages »
  (`cloture.socle-spec.ts`, STORY-970) a rendu 409 au lieu de 201 dans la suite entière ; jouée seule, elle passe (29/29, deux fois) : une course sensible à la charge, pas une régression ; la rejouer seule avant de conclure.
- **(STORY-338)** une mutation qui retire une ligne rend un paramètre inutilisé (`TS6133`) ou laisse un type nullable : la
  réécrire en condition fausse (`numero < 0`, `dossierId === ''`) plutôt que de supprimer la ligne.

- **(STORY-339, 26/11) un `… &` lancé par l'outil Bash survit à l'appel, et une deuxième campagne de mutations sur le même
  checkout lit comme « original » le fichier que la première a muté** : à la restauration, la mutation serait réécrite pour de
  bon. Une seule campagne à la fois, lancée par `run_in_background` (jamais `&`) ; avant d'en relancer une, vérifier qu'aucun
  `mut.py` ne tourne (`Win32_Process`) et `git checkout -- src test`. Les motifs multi-lignes s'écrivent en CRLF après le lint.
- **(STORY-339)** une PR d'un autre groupe peut fusionner pendant la story : ce qui « passe à la suivante » se reprend en tête,
  PR à part partie d'`origin/dev` à jour, après un commit WIP de la story en cours ; la story se rebase ensuite.

- **(STORY-329, 26/11) une méthode ajoutée à un port abstrait casse le double d'un autre groupe** : `JournalAudit` gagnait
  `textes()` ; `audit-depots.service.spec.ts` (D) passe un objet `{ chaine }` typé `JournalAudit`, et `tsc` l'a refusé. Un
  besoin neuf de lecture se range dans **un port à part** (`TextesAudit`), que l'adaptateur implante aussi.
- **(STORY-329)** `eslint --fix` retire des `as unknown as X` qu'il juge inutiles et laisse les imports de type orphelins
  (`TS6133`) : relancer `tsc` après le lint, et reprendre les motifs des mutations sur le fichier **lint passé** (une mutation
  écrite avant le lint se lit « MOTIF INTROUVABLE »).
- **(STORY-329)** une réécriture de mutations faite par un heredoc Python dans la MÊME commande que leur relance en arrière-plan
  n'a rien écrit (le script est reparti sur les anciennes : 8 « COMPILATION » de nouveau) : écrire le script de mutations avec
  l'outil d'écriture, puis le lancer.

- **(STORY-327, 26/11) une obligation DÉCLARATIVE n'a pas de montant déclaré** : la DSF (`famille: DECLARATIVE`) refuse
  `…/montant-declare` (`MONTANT_NON_SAISISSABLE`) ; une donnée annoncée « dans le déclaré » lui est inaccessible. Lire la
  famille au catalogue du paquet avant d'y ranger un champ (amendement #983 avant la fusion).
- **(STORY-327)** un contrôle qui s'ajoute à `POST …/coherence` rougit les tests de 326 qui figent toute la liste
  (`toEqual([…])`) : filtrer par code dans les tests anciens, et la continuité se déclenche sur le **vrai** paquet de l'e2e
  (`TOGO`) dès qu'il porte le bloc.
- **(STORY-327)** une mutation qui retire un `&& o.active` ne rougit qu'avec un double qui RENVOIE les écartées
  (`duDossier` réel les filtre) ; une mutation « suivante close » survit si le calendrier du test ne contient pas la
  précédente : le contrôle n'avait rien à dire de toute façon. Construire le cas où la garde est la seule défense.
- **(STORY-327)** `python - <<'EOF'` sous Git Bash : un `\\n` d'un script qui ÉCRIT un autre script Python redevient un vrai saut
  de ligne ; et `print` d'un `→` lève `UnicodeEncodeError` (cp1252) : `PYTHONIOENCODING=utf-8`, et l'outil d'écriture pour
  les scripts de mutation.

- **(STORY-325, 26/11) un schéma rendu immuable fait rougir le nettoyage des bancs** : `afterAll` de la conformité de 324
  supprimait les pièces par `modele.deleteMany` ; les crochets de `rendreImmuable` le refusent (`ReecritureInterdite`).
  Nettoyer par `modele.collection.deleteMany` (le banc n'est pas un chemin applicatif).
- **(STORY-325)** un constructeur d'adaptateur qui gagne un paramètre casse tous les bancs qui l'instancient (15 fichiers,
  dont un de D) : le rendre facultatif et le prendre de la connexion par défaut, plutôt que de toucher les bancs des autres.
- **(STORY-325)** le fixture `base()` de `cycle-obligations.service.spec.ts` n'avait ni `annee` ni `taxe` : l'empreinte
  canonique refuse une valeur indéfinie. Un fixture partiel `as Obligation` cache ce que le code neuf lit.
- **(STORY-325)** un e2e qui fait confier une obligation (`/obligations/affectation`) signe un jeton dont le `sub` est un
  `ObjectId`, et le dossier de la réplique doit avoir un `responsableUserId` en `ObjectId` (sinon `400 IDENTIFIANT_MALFORME`).

- **(STORY-324, 26/11) la garde `aucune-date-en-dur` (316) lit aussi les exemples Swagger des DTO** : un `example: 'Courriel
  du 20/11/2026…'` l'a rougie (seule la suite entière l'a vu). Écrire les exemples sans date `JJ/MM`.
- **(STORY-324)** une mutation « l'acte écrit hors de la session » survit à un test de panne qui ne relit que l'état :
  relire aussi la **chaîne** après la panne (l'acte écrit avant l'échec doit disparaître avec la transaction).
- **(STORY-324)** un e2e qui fait voir un dossier à un **collaborateur** doit signer un jeton dont le `sub` est un
  `ObjectId` responsable du dossier : `sub: 'u1'` ne voit rien (filtre de portée, fail-closed) et la route rend 404.
- **(STORY-324)** une PR de D fusionnée pendant la preuve Docker (349) : arrêter le script par `kill` du `bash` puis du
  `docker run` (le `trap` rend le verrou), rebaser, relancer — jamais `kill -9`.

- **(STORY-321, 26/11) une spec qui fige la forme d'une écriture rougit quand un champ change de nature** :
  `mongo-registre-obligations.spec.ts` liste les champs dérivés (`$set`) et humains (`$setOnInsert`) ; passer
  `montantAttendu` d'un côté à l'autre la rougit, et seul le Node 24 complet l'a vu (les specs ciblées ne la jouaient
  pas). Jouer la suite entière avant de lancer la preuve Docker, pas pendant.
- **(STORY-321)** les mutations jouées en local pendant une suite Docker chargent le poste : une spec chronométrée de D
  (`libelle-imprime.spec.ts`, borne de 500 ms) rougit, verte seule. Ne pas lancer les deux ensemble ; une mutation qui laisse
  un symbole inutilisé ou rétrécit un type rougit par `TS` (6 sur 28 au premier jet) : la réécrire.

- **(STORY-319, 26/11) un test qui règle l'horizon par la configuration ne prouve pas l'horizon du cabinet** : la mutation
  « `horizon(null)` » (le défaut au lieu de celui de l'organisation) a survécu tant que le test passait l'horizon par le
  `ConfigService` ; il faut le régler par `changerHorizon` sur l'organisation, défaut différent. De même, un acte testé avec
  `avant: null` ne prouve pas que `avant` est recopié.
- **(STORY-319)** le script de mutations s'écrit avec des motifs d'une ligne : un `\n` dans une chaîne Python passée par heredoc
  devient un vrai saut de ligne et casse le script.

- **(STORY-318, 26/11) un `tsc` vert avant la dernière retouche ne prouve rien** : un `delete` sur une propriété `readonly`,
  écrit après le dernier `tsc --noEmit` pour satisfaire le lint, a cassé la compilation de deux specs ; les mutations (qui
  rougissaient « COMPILATION ») l'ont vu, après que l'image de preuve était lancée sur le commit fautif. Rejouer `tsc` juste
  avant le commit, et une mutation qui rougit « COMPILATION » partout désigne le code, pas la mutation.
- **(STORY-318)** une mutation qui rend un paramètre inutilisé rougit par `TS6133` (`noUnusedParameters`) : garder le symbole
  lu (`limite !== ''`, `etat.slice(0, 0)`).
- **(STORY-318)** sous Node 25, `npm install` échoue sur le binding natif de Confluent : `npm install --ignore-scripts` pour
  ajouter une dépendance (le verrou s'écrit, l'image Node 24 construit le binding).
- **(STORY-318)** deux répliques du fiscal sur la pile : un service `fiscal-service-b` dans la surcouche (même contexte, cible
  `runtime`, sans port, `depends_on: fiscal-service: service_healthy`) ; sa santé se lit par `docker exec … node -e fetch`.
  Obligations semées par `mongosh --eval` (scripts `s318/semer.js`, `compter.js` du bloc-notes de la session).

- **(STORY-317, 26/11) un fichier qui lit le paquet se cherche dans `*.e2e-spec.ts` et `*.conformite-spec.ts` aussi** : le
  repérage des tests de D qui attendaient `NON_DECLAREE` par `grep … --include=*.spec.ts` a manqué
  `test/remuneration-import.e2e-spec.ts` ; l'e2e Node 24 l'a vu. Chercher dans `src` **et** `test`, tous suffixes.
- **(STORY-317)** un script Python passé par heredoc à `bash` échoue au-delà d'environ 180 lignes (« unexpected EOF ») et
  `runpy` ne lit pas `/dev/stdin` sous Windows : écrire les scripts et leurs paires de remplacement avec l'outil d'écriture.
- **(STORY-317)** `git stash` puis `stash pop` réécrit en CRLF une copie du paquet suivie sans `-text` (`test/fixtures/…`) :
  son empreinte change dans la copie de travail. Recopier l'artefact après un `stash` (l'index et l'archive restent en LF).

- **(STORY-1023, 26/11) l'entrée standard de Python sous Windows est en cp1252** : un script de remplacement qui lit
  ses paires par `json.load(sys.stdin)` depuis un heredoc écrit des accents en mojibake (`âš¡`, `Ã©`). Lire
  `sys.stdin.buffer.read().decode('utf-8')`, ou écrire le script avec l'outil d'écriture ; réparer une ligne par
  `ligne.encode('cp1252').decode('utf-8')`.
- **(STORY-1023)** un DTO Swagger qui HÉRITE d'un autre et y redéclare une propriété (`declare dossierId` sous
  `@ApiProperty`) modifie les métadonnées du parent : le schéma parent est devenu `required: [dossierId]`. Passer par
  `OmitType(Parent, ['champ'])`, qui copie les métadonnées.
- **(STORY-1023)** Ajv sur des corps réels d'e2e : les suites qui doublent leurs services par des objets partiels
  rougissent à bon droit sur le schéma complet ; n'exiger le schéma complet que là où le service est réel, et le seul
  champ visé ailleurs. Ajv a trouvé deux écarts véritables (agrégation, rapprochement) et deux codes que le contrat
  taisait (200 / 201).
- **(STORY-1023)** dans une pile semée à la main, `GET …/cahiers/categories` rend une liste vide : le service ne sème
  ses catégories par défaut que depuis le référentiel du dossier ; semer une catégorie en base pour une preuve.

- **(STORY-1022, 25/11) une mutation `x && false ? {…}` rougit par compilation** : TypeScript réduit la branche à
  `never` et l'accès `x.champ` ne compile plus. Écrire `x && Date.now() < 0` pour une mutation qui doit rougir sur
  l'assertion.
- **(STORY-1022)** sur une pile `grp-c` semée à la main (état publié, KYC, dossier), le **rejet** d'une balance passe
  mais la **validation** rend `403 BALANCE_NOT_ENTITLED` : l'écriture de validation exige aussi le read-model
  d'abonnement. Le semer si une preuve doit valider.

- **(STORY-564, 25/11) le paquet du 24/11 n'était pas dans la source** : la PR du plan du lot 7 a écrit le SMIG, la CNSS et
  `irpp.traitementsSalaires` dans `prospera-stories/referentiels/paquet-fiscal-togo-2026.json`, l'**amorce** (23 Ko), qui
  n'est la copie de personne : rien n'était entré dans `balance-service/scripts/referentiels/sources/` ni dans les
  artefacts. Avant de dire « le paquet porte … », comparer à la **source** de balance, pas à la copie de référence.
- **(STORY-564)** la source du paquet est mise en forme à la main (objets courts sur une ligne) : un `json.dump` la
  reformate entière (3 500 lignes de diff). L'éditer par remplacements textuels ancrés (une occurrence exactement), puis
  `build.mjs`, qui produit l'artefact.
- **(STORY-564)** la garde R4 se contente d'une `source` sur un ancêtre : `irpp.source` couvrait les huit tranches d'un coup.
  Une exigence « élément par élément » demande sa propre règle (R11).

- **(STORY-1021, 25/11) `fetch().text()` retire le BOM UTF-8** : un script de preuve qui vérifie le BOM d'un CSV doit lire
  `arrayBuffer()` et comparer les trois premiers octets (`ef bb bf`) ; sinon il croit le BOM absent.
- **(STORY-1021)** un enregistrement exporté (`_id`, enveloppes Extended JSON) est refusé par `import-c13-demande@1` au
  schéma (`SCHEMA_NON_CONFORME`), avant le contrôle de l'objet : pour éprouver `OBJET_INCONNU`, n'envoyer que des champs
  `^[a-z]…`.
- **(STORY-1021)** la garde STORY-529 (`profil-societe/lecture-profil-par-dossier.spec.ts`) tient une **liste fermée et
  comptée** des fichiers qui nomment `profils_societe` : un plan C13 neuf (export) doit y entrer. Elle n'est pas dans
  `instance-c13/` : jouer **toute** la suite unitaire avant de prendre le verrou pour les e2e, pas seulement les dossiers
  touchés.
- **(STORY-1021)** l'outil d'écriture transforme `\uFEFF` en vrai caractère BOM dans le fichier écrit (un test qui compare un
  CSV porte alors un BOM littéral) : réécrire l'échappement par `chr(92) + 'uFEFF'` en Python, puis vérifier par `grep -c`
  des octets `ef bb bf`.
- **(STORY-1021)** EJSON relaxed rend un `Long` en nombre JS (au-delà de 2^53, la précision se perd) : un test qui attend
  `$numberLong` en relaxed rougit ; seul le mode canonique le garde.

- **(STORY-1019, 25/11) un tour de verrou perdu sur un script de preuve jamais joué** : `createPublicKey(publicKey)` sur
  une clé déjà publique (`generateKeyPairSync` sans encodage rend des `KeyObject`) lève `ERR_CRYPTO_INVALID_KEY_OBJECT_TYPE`
  — `publicKey.export({ format: 'jwk' })` suffit. `node --check` ne le voit pas : jouer le script de preuve (sa partie
  IdP) en local **avant** de prendre le verrou. Le verrou rendu, B et D l'ont repris dans la minute : le tour suivant a
  coûté 27 minutes.
- **(STORY-1019)** une mutation qui retire un décorateur ou un appel laisse un import inutilisé : `ts-jest` rougit par
  compilation (`Tests: 0 total`), ce qui ne prouve rien ; retirer aussi l'import (ou garder le symbole lu, `void x`).
- **(STORY-1019)** un `jest.mock('@confluentinc/kafka-javascript', () => ({ KafkaJS: {} }))` en tête d'un spec permet
  d'éprouver un consommateur sous Node 25 (il n'en lit que le type) ; `EtatConsommateursService` se double par un `Proxy`.

- **(STORY-1020, 25/11) un PDF de pdfkit se relit en WinAnsi, pas en latin1** : le tiret cadratin et l'apostrophe
  typographique y sont `0x97` et `0x92` ; décodés en latin1 (ou par `TextDecoder('windows-1252')` de Node, qui fait
  pareil) ils deviennent des caractères de contrôle et un test croit le texte perdu. Table à la main dans le test.
- **(STORY-1020)** le classeur neutralise toute cellule de texte qui commence par `=`, `+`, `-`, `@` : un libellé de
  rubrique « = Solde… » s'y lit « '= Solde… ». Écrire les rubriques sans ce premier caractère.
- **(STORY-1020)** recopier un paquet SYSCOHADA de bilan-service change aussi ce que des gardes de balance comptent
  (taille du plan dans `referentiel.e2e-spec`, canevas d'inventaire, comptes du poste `BI`) : jouer **toute** la suite
  e2e en Node 24 après une recopie, pas seulement `src/modules/referentiel`.
- **(STORY-1020)** coupure réseau en tenant le verrou : lancer la preuve Docker par **un script autonome** (`nohup`) qui
  prend le verrou par `noclobber`, construit (`npm ci` réessayé : il échoue sur une coupure, `ENOTFOUND`), joue
  unitaires, e2e et build, puis rend le verrou par un `trap EXIT` — une session coupée ne laisse ainsi aucun verrou
  orphelin.

- **(STORY-1101, 25/11) la VM Docker sans DNS** (`lookup registry-1.docker.io: no such host`) : un Dockerfile qui
  commence par `# syntax=docker/dockerfile:1` (le fiscal) ne se construit plus. Retirer la ligne **dans la copie
  archivée** (jamais dans le dépôt) : les couches npm en cache suffisent tant que `package.json` n'a pas changé.
  Démonter d'abord une pile qui monte le dossier archivé (`mongo-fiscal`) avant de le recréer.

- **(STORY-326, 25/11) gate du fiscal** : pas de compose dans son dépôt ; `docker compose -p grp-c -f docker-compose.yml
  -f prospera-recette/docker-compose.fiscal.yml -f <surcouche> --profile fiscal up -d --build balance-service
  fiscal-service`, la surcouche pointant les deux `build.context` sur l'archive de la branche et
  `mongo-fiscal.volumes: !override` sur son dossier `mongo/` ; `BALANCE_SERVICE_URL` à poser. Le paquet fiscal se
  modifie dans **sa source** (`balance-service/scripts/referentiels/sources/`), puis `node
  scripts/referentiels/build.mjs` et l'empreinte au registre : jamais l'artefact à la main. Les suites lentes
  (`export-balance.cout`, `livrable-notes`, `plan-amortissement`) échouent sous la charge d'une suite entière et passent
  seules.

- **(STORY-1100, 24/11) document-service : jouer TOUS les e2e**, pas seulement `test/ged*` : le recensement de
  STORY-695 (`dossier-portee-collaborateur.e2e-spec.ts`) exige que chaque route de `src/` soit classée ; il rougissait
  depuis 1087 sans qu'on le voie. Une route neuve du cabinet s'inscrit dans `PORTEE_DU_CABINET`.
- **(STORY-1100)** comptabilité, `test:socle` dans Docker : les 16 suites passent en ≈ 200 s, puis Jest **ne sort pas**
  (poignées du client Kafka de Confluent) ; lire `docker logs`, puis `docker rm -f`. Le conteneur « tourne » sinon des
  heures en tenant le verrou.
- **(STORY-1100)** document-service, au démarrage d'une pile neuve : 7 consommateurs déjà là journalisent
  « Unknown topic or partition » (leurs topics n'existent pas) et réessaient ; bruit connu, pas une panne. Avertissement
  Swagger « Duplicate DTO `ReceptionDto` » (1088 et un autre module) : à renommer avant de générer les types de FE-143.

- **(STORY-1087, 24/11) document-service au gate** : le port hôte 9001 (console MinIO) est pris sur ce poste par autre
  chose que Docker : surcouche `minio: ports: !reset []`. Sans `kyc-service`, un MinIO neuf n'a pas `kyc-documents` et
  la santé tombe : `mc mb` avec `cgr.dev/chainguard/minio-client:latest-dev` sur le réseau de la pile.
- **(STORY-1087)** L'épingle du manifeste (`src/socle/manifestes/sources-des-manifestes.ts`) se calcule sur les octets
  LF : sur le poste (CRLF), le test d'empreinte rougit ; dans l'image construite depuis `git archive`, il passe.

- **(STORY-1099, 24/11) balance-service** : ses sources sont en CRLF dans le checkout ; un script de remplacement doit
  normaliser `\r\n` en `\n` avant de chercher son motif (sinon « 0 occurrence »), et `eslint --fix` réécrit en LF tout
  un dossier : ne commiter que les fichiers dont `git diff --ignore-cr-at-eol` montre un vrai changement, **par leur nom**.
- **(STORY-1099)** L'invariant STORY-694 (`portee-cabinet.invariant.spec.ts`) tient une **liste fermée** des contrôleurs
  hors `/dossiers/:dossierId` : un contrôleur neuf au niveau du cabinet doit porter `@PorteeDuCabinet()` ET y être
  inscrit.
- **(STORY-1099)** Pas de banc sur vrai MongoDB dans balance : un test `*.mongo.spec.ts` sauté sans `MONGODB_URI_TEST`,
  joué contre un `mongo:7` jetable (`docker run --rm -p 127.0.0.1:27031:27017 mongo:7`), suffit pour l'étanchéité.
- **(STORY-1099)** Poste saturé (≈ 1 Go libre) : une seule construction d'image à la fois ; Mongo jetable, puis image de
  vérification, puis gate, l'un après l'autre.

- **Un schéma de fait avec `required` dans un `then`/`else` sans `properties` est refusé par Ajv strict**
  (`strictRequired`) côté service, pas côté plateforme si son test valide en non strict (vu en 1015) : déclarer les
  propriétés (et les interdire par `false`), et valider le schéma en `strict: true` dans la plateforme.
- **La projection de l'état publié vit dans `socle_etat_publie`** (`etatPublie`), plus dans `socle_etat_des_modules` : une
  boucle d'attente sur l'ancienne collection ne sort jamais ; une pile de preuve doit publier
  `etat-publie.changed.reel` (`module: {code, etat: EN_SERVICE}`, `versionMatrice`, `espace`, `epoque`, `numero`).
- **Un `GEST` sans registre de gestionnaire n'a aucun dossier** (STORY-1004) : dans une preuve, la garantie se décide par
  `RESP` ; un 404 `DOSSIER_INTROUVABLE` n'est pas un défaut de route.
- **`pkill` n'existe pas dans Git Bash** : tuer un script par `ps -ef | grep … | awk '{print $2}'` puis `kill` ; son `trap`
  rend le verrou, mais la pile reste à descendre.

- **La suite complète de `sinistres` en parallèle rougit sur MongoDB quand le poste est chargé** (1010 : 8 puis 29 échecs,
  jamais les mêmes, sur des suites sans rapport avec le code ; les mêmes suites passent seules, 210/210, et la suite
  entière passe en `npx jest -w 2`, 1139/1139). Dans l'étage de vérification, jouer `npx jest -w 2`.

- **Un test d'absence d'argument passe par le défaut du paramètre** (vu en 1012) : `refus(e, undefined)` d'un assistant de test
  à valeur par défaut rend la grille par défaut ; pour éprouver « sans grille », appeler la fonction sans le troisième argument.
- **Une mutation qui rend une variable inutile ne compile plus** (vu en 1012, M2) : `Tests: 0 total` ne prouve rien ; écrire la
  mutation de façon que la variable reste lue (`(c ?? 0) + 3000`).
- **Le manifeste copié a une empreinte notée dans le service** (vu en 1011) : amender le manifeste dans
  `prospera-stories` puis recopier ne suffit pas, `src/socle/manifestes/sources-des-manifestes.ts` porte le commit et le
  sha256 de la source, et `pile-du-moteur.invariant.spec.ts` rougit (Node 24 seulement dans l'étage de vérification) tant
  qu'ils ne suivent pas. Les mettre à jour dans le même commit que la copie.
- **Une suite « sinistres » peut rougir une fois sous charge sans que le code soit en cause** (1011 : la suite du service
  a échoué sur l'export de `dev` pendant que A chargeait le poste, puis passé 190/190 seule ; la même branche avait passé
  deux fois). Relancer le dossier, lire le nom du test avec `●.*›`, ne pas conclure sur le décompte.
- **Les tests qui publient une version de paramètre de plus** modifient l'objet du registre (`FORMULAIRES_D_INSTRUCTION`) :
  toujours dans un `try … finally { delete … }`, sinon la version reste pour les tests suivants.

- **Un constat dérivé d'une liste doit suivre la liste** (vu en 1009) : 999 levait les relances à la sortie de l'attente
  mais laissait `RELANCES_EPUISEES` à vrai ; invisible tant que rien ne ramenait le dossier en attente, il ouvrait le
  classement sans suite dès la première demande de pièces suivante. Recalculer le constat là où la liste change.
- **Un objet reconstruit « champ par champ » perd les champs ajoutés plus tard** : `rejeterLaPiece` ne recopiait que
  trois champs ; le motif de la demande a failli s'y perdre. Retirer ce qui s'efface (`pieceId`, `recueLe`) plutôt que
  recopier ce qu'on garde.
- **Un `e2e` qui charge `gardesGlobalesDeclarees()` lit `AppModule`, donc le client de Confluent : il ne se joue
  qu'en Node 24** (« Could not locate the bindings file » sous Node 25 local). Les unitaires sans Kafka passent en local ;
  le `e2e` se joue dans l'étage `verification`. Une mutation de test se joue en local sur les unitaires.
- **Une mutation qui compare un littéral hors de l'union (`=== 'JAMAIS'`) ne compile pas** (TS2367) : rougir par une
  condition toujours fausse (`Date.now() < 0 && …`) pour que la suite échoue sur l'assertion.

- **Un fait relu sur le banc MongoDB porte son enveloppe d'outbox** (`eventId`, `schemaVersion`…) que le banc mémoire
  n'a pas : comparer un fait publié par `toMatchObject`, jamais par `toEqual` (vu en 1008).
- **Deux passages de la vérification sur `origin/dev` ont rougi sur des tests MongoDB sans rapport** (portée,
  idempotence de 1002, création de 988 : un test différent à chaque fois) pendant que le groupe A chargeait le poste
  (suites à 120–136 s au lieu de 87 s) ; le troisième passage, identique, était vert. Relancer avant de chercher une
  régression, et lire le nom des tests tombés : s'ils changent d'un passage à l'autre, c'est la charge.
- **La garde de portée du dossier précède la garde d'accès d'`assurance`** : sur pile, une route `dossiers/:id/…` d'un
  dossier inconnu rend 404 `DOSSIER_INTROUVABLE`, jamais le refus du gate. Publier un `dossier.created` avant de
  prouver un refus de gate. Et le graphe d'injection (`app.module.injection.spec.ts`) sert une config doublée : tout
  nouveau consommateur qui lit `kafka.*` à la construction doit y être servi.
- **Un fichier copié à l'octet (`src/vendor`) échoue au lint de prettier** : l'ignorer dans eslint, jamais le reformater.
- **Un script de preuve interrompu ne doit pas rendre le verrou d'un autre** : le `trap` ne s'arme qu'après la prise.

- **Un e2e peut rougir une fois sous charge et se montrer vert ensuite** (`liaison-assureur`, `echange.e2e-spec.ts`,
  12 échecs dans l'étage de vérification, jamais reproduits ni en isolé ni en suite). Avant de chercher une
  régression, rejouer le fichier seul, puis la suite, puis la séquence complète de la preuve.
- **`fetch` réutilise une connexion que le serveur a fermée** (`SocketError: other side closed`) après une pause de
  12 s entre deux appels de la preuve : demander `connection: close` et réessayer ; ce n'est pas un défaut du service.
- **Le lint d'un dépôt peut être rouge sur `dev` depuis avant ta story** (`document-service`) : l'exporter et le
  vérifier avant de croire à une régression.
- **L'étiquette d'image Docker doit être en minuscules** (`grp-c-…-doc-MNV` refusée) ; un shell qui dépasse 180 s
  passe en arrière-plan, la sortie se lit alors dans son fichier.

- **`git archive` applique `core.autocrlf`** : l'export d'un dépôt Windows sort en CRLF (65 354 erreurs de lint, et
  les empreintes des référentiels embarqués fausses). Toujours `git -c core.autocrlf=false archive`.
- **`prettier --write` sur tout `src/` réécrit les fins de ligne de tous les fichiers** du dépôt `assurance` (CRLF de
  la copie de travail → LF) : sans changement de contenu, `git add` ne les retient pas, mais `git status` les montre
  tous ; ne formater que les fichiers touchés.
- **Trois images construites en parallèle par `docker compose up --build`** : BuildKit tombe (« frontend grpc server
  closed unexpectedly »). Construire service par service, puis `up`.

- **`prettier --write src` reformate aussi les `.json`** : il a cassé les copies à l'octet du contrat d'échange. Ne le
  passer que sur `"src/**/*.ts"`.
- **Le générateur de barrels de l'éditeur modifie aussi des `index.ts` SUIVIS** (dans `prospera-plateforme` : ceux de
  B, `bibliotheques/kit-cible/`, `paquets/point-de-decision/`) : vérifier `git status` avant chaque commit et restaurer
  ce qui n'est pas à soi.
- **Un dossier neuf à la racine d'un service (`contrat/`, `scripts/`) doit entrer dans l'étage `verification` du
  Dockerfile**, sinon ses tests ne s'y jouent pas (« suite failed to run » noyé dans un total vert).
- **L'IdP de test réécrit son jeton à chaque démarrage** : le lire APRÈS avoir levé la pile.

- **BullMQ 6.7 ne joint pas Redis si `ioredis` n'est pas déclaré** dans `package.json` (« could not load the optional
  'ioredis' package ») : les tests en mémoire passent, le service ne joint jamais Redis. Seul un banc sur un vrai Redis
  le voit.

- **`docker exec … /opt/kafka/bin/…` depuis Git Bash** : le chemin est réécrit en `C:/Program Files/Git/opt/…`.
  Préfixer `MSYS_NO_PATHCONV=1`.
- **Sur une pile neuve, le consommateur journalise « Unknown topic or partition » une fois**, juste après avoir créé
  `entitlement.changed` : c'est sa relance, pas une panne ; le droit est projeté quelques secondes plus tard
  (STORY-990). Une preuve qui publie un droit doit **attendre la projection** avant d'appeler une route gardée.

- **Un renommage en masse touche aussi les copies à l'octet.** Un `sed` `assurance-service` → `sinistres-service` sur
  `src/` a modifié la copie d'un manifeste ; le test d'empreinte l'a vu. Recopier depuis le blob :
  `git -c core.autocrlf=false show origin/main:manifestes/<code>.manifest.ts > src/modules/<code>/module.manifest.ts`.
- **Le générateur de « barrels » de l'éditeur** recrée des `index.ts` dans le dépôt neuf à chaque passage (huit à la
  fois) : les supprimer avant chaque `tsc`, chaque build d'image et chaque commit.
- **Un heredoc mange les antislashs** d'un `package.json` (`".*\\.spec\\.ts$"` devient invalide) : écrire ces fichiers
  avec l'outil d'écriture, pas en shell.
- **Le client de Confluent sur ce poste** : `npm install --ignore-scripts` suffit au typage, au lint et au build ; les
  tests se jouent dans le stage `verification` (Node 24), en montant `src/` et `test/` pour éviter de reconstruire.
- **Un consommateur sur une pile neuve** : le topic `entitlement.changed` n'existe qu'au premier message, et le groupe
  ne le découvre qu'à la relecture des métadonnées (environ 4 minutes mesurées). Attendre avant de conclure.
- **Une route absente rend 404 avant toute garde** : le refus d'écriture en lecture seule ne se prouve en e2e qu'avec
  une vraie route d'écriture ; en attendant, il est prouvé sur la garde.
- **`git archive` sous `core.autocrlf=true` sort les fichiers en CRLF**, même quand l'index est en LF (`git ls-files
  --eol` : `i/lf`). Pour construire une image de vérification fidèle : `git -c core.autocrlf=false archive HEAD | tar -x`.
  Sinon les empreintes des artefacts JSON sont fausses et le lint compte des dizaines de milliers d'erreurs.
- **`git checkout -- <fichier>` ne réécrit pas un fichier qu'il croit intact** : pour ramener les artefacts en LF dans
  le checkout, les SUPPRIMER puis `git -c core.autocrlf=false checkout -- <dossier>`.
- **Une mutation qui rend un import ou une variable inutilisés rougit par erreur de compilation** (`noUnusedLocals`),
  ce qui ne prouve rien : retirer aussi l'import, ou garder la variable lue.
- **⛔ Le client de Confluent ne crée pas un topic en s'y abonnant** (`kafkajs` le faisait ; `allowAutoTopicCreation`
  vaut pourtant `true` par défaut dans sa couche KafkaJS, et le broker l'autorise). Un topic créé ensuite par son
  producteur n'est vu qu'au rafraîchissement des métadonnées : **5 minutes**. Sur une pile neuve, un read-model rate
  donc les premiers faits : la recette de l'Atelier a rendu 502 (404 « Dossier introuvable »). Les « environ 4
  minutes » relevés en STORY-980 étaient ce même défaut, à tort rangé en simple attente.
  **⛔ Créer le topic ne suffit pas** (STORY-990) : abonné à un topic à peine créé, sans leader encore, le client
  prend « Unknown topic or partition » et attend encore 5 minutes. Mesuré : **291 s** avec `createTopics` seul,
  **6,9 s** en ajoutant `metadataMaxAge: 10_000` au consommateur. Il faut les deux. **Pour B** : même correctif pour
  le catalogue, paiement et notification.
- **Une recette verte ne mesure pas une latence** : la mise en place de la recette dure plus de 5 minutes, donc elle
  passe APRÈS le rafraîchissement des métadonnées et masque ce défaut. Mesurer la latence à part, chronomètre en main,
  sur pile neuve.
- **Une recette sur pile neuve se joue d'un bout à l'autre** : la même recette sur une pile déjà servie passait (les
  topics existaient). Ne conclure qu'avec des volumes neufs.
- **Karapace, juste après son démarrage**, répond 500 « Error while forwarding the request to the master » le temps
  d'élire son maître, même `healthy` : relancer quelques secondes.
- **Docker sous Git Bash** : `docker exec … /opt/kafka/bin/…` est réécrit en `C:/Program Files/Git/opt/…` ; préfixer
  `MSYS_NO_PATHCONV=1`.
- **Le client de Confluent ne crashe pas sur un `eachMessage` qui lève** : il journalise et relit le même message
  (`lib/kafkajs/_consumer.js`). La santé d'un consommateur bloqué se mesure donc aux échecs consécutifs par partition.
- **Un e2e qui pose un dossier directement dans le dépôt doit lui donner une déclaration COMPLÈTE** (STORY-1013) : `vueDeLaDeclaration` fait `new Date(recueLe).toISOString()`, qui lève sur une date absente ; la route rend 500 alors que le service a écrit. Poser `canal`, `typeSinistre`, `recueLe` et `saisieLe`, pas seulement le type.
- **Un motif de test de « 10 caractères au moins » : compter** (STORY-1013) : `trop court` en fait dix et passe ; écrire `trop bref` pour un refus.
- **La suite unitaire de `sinistres` sur MongoDB réel rougit au hasard quand elle tourne en parallèle sur un poste chargé** (STORY-1018 : 5 échecs sur `dossiers.service.spec` en `-w 2`, tests sans rapport ; la même suite seule, `-w 1`, passe 214/214). Rejouer le fichier rouge seul avant de chercher un défaut.
- **Un script de vérification Docker lancé avant une pause de verrou se tue en `kill -9`** : son `trap` supprimerait le verrou d'un autre groupe (STORY-1018).
- **Une regex JS avec `\b` ne voit pas « à »** (STORY-1017) : `\b` est ASCII même avec `u`. Pour une préposition accentuée, `(?<![\p{L}\d])`.
- **Une espace insécable littérale dans une regex fait rougir `no-irregular-whitespace`** (STORY-1017) : écrire `\u00a0\u202f` ; vérifier par `cat -A` (un `\u00a0` dans une chaîne Python non brute remet le caractère).
- **Le checkout `prospera-sinistres-service` porte une autre branche : ne pas y lancer `docker compose up`** (STORY-1017) : exporter la branche par `git archive` et lancer le compose depuis l'export (`COMPOSE_PROJECT_NAME=grp-c-<n>`).
- **Les deux invariants `app.module` / `app-cablage` ne tournent qu'en Node 24** (client Kafka natif) : 5 échecs attendus sous Node 25, verts dans l'image `verification`.
- **Git Bash convertit `-w /w` en `W:/`** (STORY-1016) : `export MSYS_NO_PATHCONV=1` avant un `docker run -v … -w /w`.
- **Un test du banc MongoDB peut rougir au hasard dans la suite complète** (STORY-1003, « réaffecté reste partie », 1016) : le
  fichier rejoué seul en `-w 1` passe (238/238) ; ne pas corriger le code d'une autre story sur ce seul signal.
- **L'outil coupe à 180 s et passe la commande en arrière-plan** (1016) : lancer les scripts de vérification avec
  `run_in_background`, redirigés dans un fichier, et attendre leur notification ; ne jamais enchaîner des `sleep`.
