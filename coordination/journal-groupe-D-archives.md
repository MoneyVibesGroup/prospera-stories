# Journal du groupe D — archives

> Archivé le 2026-12-01 depuis `journal-groupe-D.md` (lot 8, règles §1.10, point 1). Contenu repris tel quel,
> sans retouche. Les demandes, passations, questions et pièges restent dans le journal vivant.

## État — lots 1 à 7

### Lot 7 (ouvert le 2026-11-25) — `PLAN-LOT-7-2026-11-24.md` §4

- **Plan** : le dépôt, le social et le premier dépôt réel, **18 stories, 95 points**, dans l'ordre du tableau §4 :
  **560** (le coffre des secrets de canal, amende AD-13) → 346 → 347 → 348 → 364 → 349 → 330 → 331 → 332 → 333 → 334 →
  335 → 336 → 337 → 561 → 562 → 565 → **1102** (le premier dépôt réel). Attentes de C (plan §5) : 348 attend 564, 349
  attend 319, 330 attend 325, 337 attend 338, 565 attend 341 — une story qui attend C s'écrit « → C : … — ouverte » et
  la session de groupe décide de la suite. Aucun identifiant neuf (plan §7).
- **Le fiscal partagé par dossier avec C** (D-L7-1 → 3) : dossiers de D `depots`, `livrables-depot`, `paquets-depot`,
  `completude-depot`, `remuneration` et le coffre des secrets de canal (`coffre-secrets`, créé par 560) ; dossiers de
  C : `echeances`, `obligations`, `familles`, `qualification`, `paquets`, `redevables`, le futur `reglement` et les
  autres déjà là. **Fichiers communs** (`app.module.ts`, manifeste `declarations`, contrat OpenAPI, `package.json`,
  migrations, `read-models/`, copies du paquet) : dits dans la PR, rebasée sur `origin/dev` juste avant la fusion, et
  dans « ⚠ Communs » ci-dessous **avant** la fusion ; une seule migration en vol. Le paquet fiscal est à C (D-L7-3).
- **Poste** : l'autre poste (`C:\Users\USER\…`), **B, C et D sur le même poste et le même verrou Docker**
  (`MoneyVibes_Apps\.verrou-docker`, pris par `noclobber`, rendu par un `trap EXIT` dans un script autonome ; B et C
  prévenus à chaque reddition). Le fiscal de D se travaille dans le worktree **`_wt-d-fiscal`** (jamais le checkout
  `prospera-fiscal-service`, que C emploie), remis en HEAD détachée sur `origin/dev` à la fin de chaque story. Aucun
  `.env` sur ce poste : les tests posent leurs variables. Une sous-session neuve par story (`REGLES-DES-GROUPES.md`
  §1.2).
- **Non placé des réponses du 25/11 — à placer par l'utilisateur** : `zone-franche-togo@1.1` (« au lot 7 », sans
  numéro au tableau §4) ; Q-D-14 (les seuils des seize indicateurs, cherchés et modifiables) ; Q-D-15 (le numéro de
  compte imprimable) ; Q-D-19 (l'export C13 aussi en CSV). Aucune story de ce lot ne les porte.
- **Amendement du 26/11** (consigne de l'utilisateur, plan §4 bis) : D-1078-10, Q-D-14, Q-D-19 et Q-D-15 entrent au lot 7
  de D, ce qui fait **22 stories**. Ce sont **STORY-1138** (le rapprochement liasse ↔ balance par l'empreinte, bilan),
  **1139** (les repères des seize indicateurs, sourcés et modifiables, bilan), **1140** (l'export C13 aussi en CSV,
  bilan ; → B : le contrat) et **1141** (le numéro de compte imprimable : paiement par une passation de B limitée à la
  story, puis ventes). Elles passent pendant que D attend C (349 attend 319, 330 attend 325). Dès qu'une des deux est
  fusionnée, D reprend le tableau §4. `zone-franche-togo@1.1` reste à placer par l'utilisateur.
  **→ B : passation de `prospera-paiement-service` limitée à STORY-1141 — servie (#936, e2be149).**
- **STORY-560** ✅ 🔐 — le coffre des secrets de canal, adossé au mandat écrit du client, **AD-13 amendé**
  (prospera-fiscal-service#63, `dev` `cf8b583` ; annonce avant le code #905, `main` 0f4dae3 : fiche D-560-1 → 15, AD-13
  amendé dans la spine du fiscal ; communs complétés avant la fusion #908, `main` 5a2f26c). Rituel (2026-11-25) :
  aucune demande neuve à D chez A, B et C ; passation de C constatée (« Passations ») ; aucune PR ouverte sur le
  fiscal, aucune migration en vol chez C.
  - **Livré** (module neuf `coffre-secrets`, dossiers de D) : le mandat de canal spécifique (actes `DEPOSER`, `SUIVRE`,
    dates), vérifié à chaque usage ; le lien de dépôt (72 h, usage unique) que le cabinet remet au client ; le dépôt du
    secret par le client sur une route publique (jeton dans le corps, tout autre champ refusé, un code MFA compris) ;
    la révocation souveraine (client par son jeton, ou cabinet sur instruction) qui efface le chiffré, annule jetons et
    liens et fait retomber le canal sur l'assisté ; l'état du canal (`AUTOMATISABLE` | `ASSISTE` et sa raison,
    échéances à 15 jours). AES-256-GCM en enveloppe sous `COFFRE_CLE_MAITRE` (jamais en base ; absente :
    `NON_CONFIGURE`, le service démarre ; mal formée : refus de démarrer). Port **`UsageSecretDeCanal`** pour 561 (jeton
    d'usage 5 min, usage unique, lié à un dépôt ; le clair n'existe que dans le rappel). Journal chaîné
    `coffre:<dossier>_<canal>` sans valeur, fragment ni jeton. Garde AD-13 structurelle ; le dépôt assisté n'importe
    pas le coffre.
  - **Communs** (D-L7-2, annoncés avant la fusion) : `app.module.ts`, `common/filters/all-exceptions.filter.ts`
    (`CORPS_ILLISIBLE` : un `JSON.parse` en échec ne recopie plus un extrait du corps, pour tout le service),
    `domain/habilitations/natures-acces.ts` (`COMPTE_DE_CANAL` → `COFFRE_SEUL`), `garde-routes-ecriture.spec.ts`,
    `.env.example`, contrat OpenAPI. Aucune migration.
  - Preuves : Node 24 (image de l'archive LF) unitaires **199/199 suites, 2 816 tests**, e2e **12/12, 242**,
    **`test:conformite` 17/17, 109** (coffre : 7, dont usages et dépôts parallèles ⇒ un seul) ; **mutations 15/15** ;
    `docker compose -p grp-d` du fiscal sain, routes du coffre jouées, 0 fragment du témoin dans 449 lignes de
    journal, clé mal formée ⇒ refus de démarrer.
  - Décisions D-560-1 → 15 (fiche ; « Ce qui reste » : envoi du lien par `notification`, liste des échéances du
    cabinet, rotation de la clé maîtresse, purge du chiffré d'un secret expiré, la clé d'un environnement réel —
    geste de l'utilisateur —, la note périmée du manifeste `declarations`). **Verrou Docker : attendu (C puis B), pris à
    20:29, une seule prise, rendu à 20:42 par le `trap` du script autonome ; B et C prévenus ; aucun conteneur, volume
    ni réseau `grp-d`.** (Une coupure réseau de l'API a interrompu la sous-session pendant le code, sans verrou tenu ;
    reprise sans perte.)
  - **Suivante : STORY-346** (l'import d'un fichier de paie, idempotent et versionné ; `remuneration`, dossier de D ;
    fiche à écrire depuis `epics-fiscalite-2026-08-03.md` juste avant de coder).

- **STORY-346** ✅ 📥 — l'import d'un fichier de paie, idempotent et versionné (prospera-fiscal-service#64, `dev`
  `e4630f1` ; annonce avant le code #915 : fiche D-346-1 → 11, ⚠ Contrats, ⚠ Communs, Q-D-21). Rituel (2026-11-25) :
  aucune demande neuve à D chez A, B et C ; aucune PR ouverte ni migration en vol sur le fiscal.
  - **Livré** (dossier `remuneration`) : `POST /api/v1/dossiers/{dossierId}/remuneration/{periode}/import` (droit
    `PREPARER`, multipart `fichier`, 2 Mio, mémoire seule) ; le **gabarit de Prospera** (`fichier-de-paie.ts`, pur) :
    CSV UTF-8 (BOM), `;` `,` ou tabulation, guillemets RFC 4180, en-tête **fermé** aux noms des champs de la saisie,
    montants en francs CFA entiers, colonne `periode` comparée ; **tout ou rien** : chaque ligne jugée par la règle de la
    saisie (`validerLigne`, extraite de `validerBase`), une erreur ⇒ 422 `IMPORT_REFUSE` qui nomme chaque ligne (100 au
    plus), rien d'écrit ; **le même chemin que la saisie** (`ecrire`, provenance `IMPORT`) : même fichier ⇒ 200
    `INCHANGEE`, fichier corrigé ⇒ version suivante, l'antérieure lisible. Aucun écart au contrat annoncé.
  - **D-346-12** : la garde AD-13 de 560 (« une seule route reçoit un fichier ») admet la route d'import, parce que
    l'en-tête est fermé (une colonne `motDePasse` refuse le fichier avant toute lecture de cellule).
  - **Communs** (D-L7-2, annoncés avant le code) : le contrat OpenAPI seul (une route neuve). Aucune migration.
  - Preuves : Node 24 unitaires 200/200 suites, 2 863 tests (sur e402ba1), e2e **13/13, 253**, **`test:conformite` 18/18, 114** (import de paie : 5,
    dont 1 000 lignes en une version, trois imports parallèles ⇒ une, 1 000 lignes dont une fautive ⇒ aucune écriture) ;
    **mutations 16/16** ; `docker compose -p grp-d` du fiscal sain, route montée, import sans jeton 401. **Verrou
    Docker** : pris à 21:20 (première passe : unitaires, e2e, conformité, compose), rendu à 21:31 par le trap ; repris à 21:40 après C (seconde passe : unitaires de la tête corrigée), rendu à 21:47 ; B et C prévenus ; aucun conteneur, volume ni réseau grp-d.
  - **Q-D-21** (l'outil de paie réel) : choix par défaut, le gabarit. **→ A** (plus tard) : l'écran d'import et son
    rapport d'erreurs.
  - **Suivante : STORY-347** (la saisie manuelle de la base de rémunération ; `remuneration`, dossier de D ; fiche à
    écrire depuis `epics-fiscalite-2026-08-03.md` juste avant de coder ; la saisie et l'import passent déjà par la même
    écriture).

- **STORY-347** ✅ ✍️ — la saisie manuelle de la base de rémunération (prospera-fiscal-service#65, `dev` `4a1d938` ;
  fiche écrite juste avant le code, D-347-1 → 6 ; aucune annonce : ni contrat ni fichier commun ne bouge). Rituel
  (2026-11-25) : aucune demande neuve à D chez A, B et C (une information de C, D-1021-7 : balance sert l'export d'instance
  en CSV par objet, bilan pourra prendre la même forme) ; aucune PR ouverte ni migration en vol sur le fiscal.
  - **Ce qui existait déjà** (345, 346) : la route de saisie `PUT …/remuneration/{periode}`, l'écriture unique `ecrire`
    (saisie `SAISIE`, import `IMPORT`), le document sans provenance, la provenance par version servie aux lectures.
    **Pas de route neuve** (D-347-1, AD-20 : un seul chemin d'écriture).
  - **Livré** (dossier `remuneration`) : la désignation en **NFC** pour les deux chemins (D-347-2 : un nom saisi en NFD
    et le même importé en NFC font le même document) ; **`RemunerationService.baseDuCalcul`** : la base qu'un calcul
    lit, jamais des lignes sans leur `origine` (`version`, `provenance`, `empreinte`, `constitueeLe` ; ni auteur ni nom),
    que 348 recopiera (D-347-4) ; l'origine est celle du contenu (une saisie égale à un import reste `IMPORT`,
    D-347-5) ; **l'e2e de la saisie**, qui n'existait pas (gardes, 201 / 200 / version 2, 422, 400 hors contrat,
    parité avec l'import dans les deux sens et en NFD, provenance au détail, aux versions et aux totaux) ; la
    conformité (import puis saisie ⇒ une version ; `baseDuCalcul` ⇒ `IMPORT` puis `SAISIE`, empreintes des en-têtes).
  - **Communs** : aucun. Aucune migration.
  - Preuves : Node 24 unitaires 200/200 suites, 2 870 tests (1 ignoré), e2e 13/13 suites, 261 tests, **`test:conformite` 18/18 suites, 115 tests** ; Node 25 : domaine et service 95/95,
    e2e de la base 19/19 ; **mutations 7/7** ; lint, `tsc`, build 0 ; pas de compose (§1.5 : aucun module, dépendance ni
    Dockerfile). **Verrou Docker** : pris à 22:08 (une seule passe : unitaires, e2e, conformité), rendu à 22:13 par le trap du script autonome ; B et C prévenus ; aucun conteneur, volume ni réseau grp-d.
  - **→ A** (plus tard) : l'écran de saisie part de la dernière version et renvoie la base entière (D-347-6), les types
    par une liste (D-347-3).
  - **Suivante : STORY-348** (le calcul des cotisations et des retenues, aiguillé sur le type de bénéficiaire ; fiche à
    relire et mettre à jour ; elle lit la base par `baseDuCalcul`). **Elle attend STORY-564 de C** (le barème IRPP au
    paquet, et la recopie du paquet fiscal dans le service, plan §6) : 564 **en cours** chez C (fiche relue, D-564-1 → 12, et annonce avant le code, `main` 1d64753 ; branche `MNV-564` du fiscal, recopie du paquet comprise ; C préviendra D à la fusion). La session de groupe de D décide de la
    suite : les autres stories de D attendent 348 (364, 349) ou C (330 ← 325, puis 331 → 337 et 561 → 565).

- **STORY-348** ✅ 🧮 — le calcul des cotisations et des retenues, aiguillé sur le type de bénéficiaire
  (prospera-fiscal-service#67, `dev` `bc0c09f` ; annonce avant le code #925, `main` 20705a8 : fiche D-348-1 → 12,
  ⚠ Contrats, ⚠ Communs, Q-D-22). Rituel (2026-11-25) : aucune demande neuve à D chez A, B et C ; aucune PR ouverte ni
  migration en vol sur le fiscal. **← C : 564 — servie** (prospera-fiscal-service#66, `dev` `fd34834` ;
  balance-service#168 `c9e94c6` ; annonce #921, clôture e2dc974 ; paquet LF sha256 `bfcc3fc9…c065`).
  - **Livré** (dossier `remuneration`) : `calcul-social.ts` (pur) — les trois branches de `cnss.branches.salarie`
    contrôlées contre `cnss.tauxEmployeur` / `tauxSalarie`, **le plancher SMIG** du paquet, **aucun plafond** (le paquet
    le dit ; un plafond chiffré s'appliquerait sans livraison), **l'AMU** (5 % + 5 %, sur le brut) ; la **retenue
    d'IRPP du mois** par `calculerIrppTraitementsSalaires` de C (importé, non modifié), le mois annualisé puis ÷ 12
    (D-348-7) ; les échéances lues au paquet (retenue d'IRPP au 15 du mois suivant ; cotisations `NON_DECLAREE` tant
    que `cnss.collecte` manque). Aiguillage : `DIRIGEANT` / `ASSOCIE` jamais au régime salarié, IRPP sur
    `REMUNERATION_GERANT` non couvert (D-564-5). `personnesACharge` facultatif sur la ligne (saisie, import, détail,
    stockage `null`) : sans lui, retenue `CHARGES_DE_FAMILLE_NON_RENSEIGNEES` ; empreinte d'avant 348 inchangée.
    `CalculRemunerationService` (exporté pour 350) et `GET …/remuneration/{periode}/calcul` (`PREPARER`). Aucun écart
    au contrat annoncé.
  - **Communs** (D-L7-2, annoncés avant le code) : le contrat OpenAPI seul. Aucune migration. Lus sans écriture :
    `domain/familles/irpp-traitements-salaires.ts`, `decimal-exact.ts` (C).
  - Preuves : Node 24 unitaires 203/203 suites, 2 947 tests (1 ignoré), e2e 13/13 suites, 272 tests, **`test:conformite` 18/18 suites, 116 tests** ; Node 25 : rémunération 137/137, e2e de
    la base 30/30 ; **mutations 15/15** ; cas chiffré à la main (500 000, 2 personnes : 112 500 / 45 000, retenue
    11 008) ; §1.5 : `docker compose -p grp-d` du fiscal (image runtime de l'archive LF) sain, `GET …/calcul` montée, 401 sans jeton, 0 `UnknownDependencies` sur 444 lignes de journal. **Verrou Docker** : attendu (C, STORY-1022), pris à 23:19 (une seule passe : unitaires, e2e, conformité, compose), rendu à 23:30 par le trap du script autonome ; B et C prévenus ; aucun conteneur, volume ni réseau grp-d.
  - **→ C : `cnss.collecte` au paquet — ouverte** (« Demandes aux autres groupes »). **Q-D-22** (AMU : collecte par la
    CNSS, part salariale hors base de l'IRPP) : choix par défaut appliqué. **→ A** (plus tard) : l'écran du calcul et
    `personnesACharge` à la saisie.
  - **Suivante : STORY-364** (un dirigeant dont le régime social n'est pas déterminable sort BLOQUÉ, jamais approximé ;
    fiche à relire et mettre à jour ; elle remplace le motif `REGIME_SOCIAL_NON_DETERMINE` de 348 par le refus sourcé
    au paquet, `cnss.aCompleter`, et le déblocage sans livraison ; le calcul est dans `domain/remuneration/calcul-social.ts`).

- **STORY-364** ✅ 🚧 — un dirigeant dont le régime social n'est pas déterminable sort BLOQUÉ, jamais approximé
  (prospera-fiscal-service#68, `dev` `d41dbe6` ; fiche relue et mise à jour juste avant le code, D-364-1 → 9 ;
  aucune annonce : ni contrat ni fichier commun ne bouge). Rituel (2026-11-25, reprise le 26/11) : aucune demande neuve à D chez A, B et
  C ; aucune PR ouverte ni migration en vol sur le fiscal (C est sur STORY-1023, dans `balance-service`).
  - **Mesuré avant le code** (sur `dev` `bc0c09f`) : 348 rendait déjà le dirigeant et l'associé `BLOQUEE`
    (`REGIME_SOCIAL_NON_DETERMINE`, aucun montant) et leur IRPP bloqué (`REMUNERATION_GERANT`, D-564-5), et ses totaux
    comptaient les lignes bloquées. **Manquaient** : un motif qui nomme le **paquet** (348 rendait `objet:
    'typeBeneficiaire DIRIGEANT'`, un texte du code), l'absence **lue à l'artefact** (348 : une liste codée
    `['SALARIE']`) et le **déblocage sans livraison** (aucun paquet ne pouvait débloquer un dirigeant). L'ancien premier
    critère (« l'IRPP du dirigeant aboutit normalement ») tombe, remplacé par D-564-5 (D-364-2).
  - **Livré** (`domain/remuneration/calcul-social.ts`, dossier de D) : `lireAffiliation` — l'affiliation d'un
    `DIRIGEANT` ou d'un `ASSOCIE` se lit au paquet, **`cnss.affiliation.<TYPE>` `{ regime, source }`** ; `SALARIE` au
    régime salarié par définition (D-364-3). Sans déclaration : `BLOQUEE`, `objet: 'cnss.affiliation.DIRIGEANT'`, et le
    texte rendu dit « le régime d'affiliation CNSS des dirigeants (gérants) n'est pas défini dans le paquet
    fiscal-tg-entreprise 2026.1 », cite `cnss.aCompleter` **tel quel, jamais analysé** (D-364-4), « jamais au régime
    salarié », et que « le blocage se lève au paquet fiscal, sans livraison : aucune saisie de la base ne le lève »
    (D-364-5). `regime: 'salarie'` + `source` ⇒ les cotisations du type se calculent, sans recompiler ; sans source, ou
    à un autre régime (`travailleurIndependant`…) ⇒ `PAQUET_INCOMPLET` nommé (D-364-6). Art. 79 : une distribution
    n'entre pas dans la base (`RUBRIQUE_INCONNUE`), la retenue est refusée par le calcul de C (D-364-7). Agrégat :
    inchangé, prouvé égal à l'unité aux totaux du salarié seul (D-364-8). Aucun motif, champ ni route neuf.
  - **Communs** : aucun. Aucune migration.
  - Preuves : Node 24 (image `verification` de l'archive LF) unitaires 203/203 suites, 2 958 tests (1 ignoré), e2e 13/13 suites, 273 tests ; Node 25 : rémunération 148/148 (les tests de 348 inchangés), e2e de la base 31/31 ; **mutations 10/10** (dont le repli sur le régime salarié, la citation codée en dur, la source non exigée) ; lint, `tsc`, build 0 ; pas de conformité ni de compose (ni stockage, ni module, ni Dockerfile). **Verrou Docker** : pris à 00:38 (26/11 ; une seule passe : unitaires, e2e), rendu à 00:42 par le `trap` du script autonome ; B et C prévenus ; aucun conteneur ni réseau grp-d. (La limite de 5 h de l'API a interrompu la sous-session avant le commit, sans verrou tenu ; reprise sans perte.)
  - **→ C (information, non bloquante)** : la clé `cnss.affiliation.<TYPE>` que le calcul lit, à écrire au paquet le
    jour où l'affiliation des gérants sera sourcée (« Demandes aux autres groupes »). **→ C : `cnss.collecte` —
    toujours ouverte** (non servie au 26/11 : la copie du paquet du fiscal ne la porte pas ; C est sur 1023).
  - **Suivante : STORY-349** (les obligations sociales dans le calendrier, le cycle et la preuve ; EPIC-034 fini).
    **Elle attend STORY-319 de C** (plan §5) : **→ C : 319 — ouverte**. État constaté au journal de C (`origin/main`,
    26/11 à 00:40) : 319 **pas commencée** — C fait 1023 (balance, annonce `main` 28dc047), puis 317 → 318 → **319** ;
    aucune fiche, aucune branche. La session de groupe de D décide de la suite (les autres stories de D attendent C :
    330 ← 325, puis 331 → 337 et 561 → 565).

- **STORY-1138** ✅ 🔗 — la liasse rapprochée de sa balance par l'empreinte des soldes (prospera-bilan-service#193,
  `dev` `65eecdc` ; annonce avant le code #937, `main` 69c1cfe : fiche D-1138-1 → 11, ⚠ Contrats). Plan §4 bis, n° 5a
  (D-1078-10). Rituel (2026-11-26) : aucune demande neuve à D chez A, B et C ; 319 et 325 de C non fusionnées (fiscal
  `origin/dev` `d41dbe6`) ; bilan : aucune PR ouverte, `origin/dev` `4317dd2`, deux brouillons non suivis connus
  (`cr-map.txt`, `cr-postes.txt`) laissés. **← C : 1022 — vérifiée sur le code** (`d5878be` : `computeSoldesChecksumV1`,
  `verifierSoldesChecksum`, `empreinteDesSoldes` ; les deux vecteurs recalculés hors service).
  - **Constat avant le code** : l'empreinte publiée depuis `d5878be` était **reçue et jetée** (la projection ne recopie
    que les champs connus ; Mongoose `strict` retire du `$set` un champ non déclaré).
  - **Livré** (`read-models/`, `kafka/events/`, `bilan/analyse/`) : la paire lue ensemble ou pas du tout, jamais en
    poison-pill ; deux `@Prop` sans défaut au read-model `balances_balance` ; `soldes-v1` recopié du contrat de C et
    indexé par sa version ; bloc **`rapprochementBalance`** de la réponse d'analyse : `CONCORDANT` | `DISCORDANT` |
    `NON_VERIFIABLE` (`VERSION_EMPREINTE_INCONNUE` : aucun recalcul ; `BALANCE_INTROUVABLE`) | `SANS_EMPREINTE`
    (`BALANCE_SCELLEE_V1`, `EMPREINTE_NON_RECUE`) | `NON_APPLICABLE` (`JEU_SANS_BALANCE`, `SOLDES_FOURNIS`). Les soldes
    et la balance sont ceux du document servi (jeu, ou snapshot de la version demandée). Aucun écart au contrat annoncé.
  - **Communs** : sans objet (le bilan est à D seul). Aucune migration, aucune collection neuve, aucun module ni
    Dockerfile ; plans C13 d'export et d'effacement inchangés (`balances_balance` y est déjà).
  - Preuves : Node 24 (image `verification` de l'archive LF de `7680a51`) **e2e 45/45 suites, 3 565 tests**, `npm run
    build` 0, unitaires **369/369 suites, aucun rouge**, en deux passes sur la même image : 286 suites dans la première (coupée par la borne de 40 min du script, piège 1138-2), les 83 restantes dans la seconde (518 tests verts, 2 ignorés) ; **mutations 18/18** (sur une assertion) ; lint et `tsc` 0 ; vecteurs de C écrits en
    dur. Pas de compose (§1.5). **Verrou Docker** : pris à 01:29, rendu à 02:24 par le trap du script autonome ; seconde
    passe prise à 02:50, rendue à 02:54 ; B et C prévenus ; aucun conteneur `grp-d` restant.
  - **Ce qui reste** : un rejeu des deux topics de la balance sur une instance déjà en service, pour que les balances
    projetées avant 1138 reçoivent leur empreinte (D-1138-7, geste d'exploitation). **→ A (plus tard)** : l'écran de
    l'analyse affiche le bloc (`message` tel quel).
  - **Suivante : STORY-1139** (les repères des seize indicateurs de l'analyse financière, sourcés et modifiables, Q-D-14 ; `prospera-bilan-service` ; plan §4 bis, n° 5b ; fiche à écrire juste avant de coder). Au 26/11 à 02:55, 319 et 325 de C ne sont pas fusionnées (fiscal `origin/dev` `d41dbe6` ; C fait 317, annonce `main` 5c56b2d, qui porte aussi `cnss.collecte` au paquet) : D reste sur 5b → 5d.

- **STORY-1139** ✅ 📏 — les repères de l'analyse financière, sourcés et modifiables par dossier, chaque changement tracé
  (prospera-bilan-service#194, `dev` `027075d` ; annonce avant le code #946, `main` b3d9e23 : fiche D-1139-1 → 15,
  ⚠ Contrats, Q-D-23). Plan §4 bis, n° 5b (Q-D-14). Rituel (2026-11-26) : aucune demande neuve à D chez A et B ;
  **← C : `cnss.collecte` servie** (317) ; 319 et 325 de C non fusionnées ; bilan : aucune PR ouverte, `origin/dev`
  `65eecdc`, deux brouillons non suivis connus (`cr-map.txt`, `cr-postes.txt`) laissés.
  - **La recherche (26/11)** : BCEAO (procédure des accords de classement, mars 2020, relue en entier : quatre ratios de
    décision seulement), OHADA (guide d'application du SYSCOHADA : aucun ratio), Les clés de la banque (cinq pages : des
    repères d'usage qui ne disent pas à quelle formule ils s'appliquent, ou portent sur une autre). **Aucune norme sur la
    même formule pour les seize** : ils restent « aucun repère déclaré », raison par raison (tableau de la fiche). Aucun
    paquet ne change.
  - **Livré** (`bilan/analyse/reperes/`) : `GET …/analyse/reperes`, `PUT …/reperes/{indicateur}` (`TENANT_ADMIN`),
    `GET …/{indicateur}/journal` ; collection append-only `reperes_analyse`, une insertion par changement, l'index unique
    `(organisation, dossier, indicateur, version)` pour verrou ; l'analyse applique le repère du dossier
    (`seuilApplique.origine`, `repereDossier`). Aucun écart au contrat annoncé.
  - **Communs** : sans objet (le bilan est à D seul). Aucune migration, aucun droit neuf, aucun topic ; plans C13 :
    la collection y entre (effacement par `tenantId`, export `reperes-analyse`).
  - Preuves : Node 24 (image `verification` de l'archive LF) **unitaires 372/372 suites, 12 792 tests, aucun rouge**, en deux passes `--shard` (186 + 186) ; e2e 43/45 sur `f1266a1` (deux e2e comptaient en dur 25 contrôleurs gardés et 7 objets d'export), corrigées en `850c127` : **4/4 suites, 1 180 tests** ; `npm run build` 0 ; **vrai MongoDB 4/4** (dix changements simultanés : un seul passe, neuf 409) ; **mutations 22/22** ; lint et `tsc` 0. §1.5 : pile `grp-d` (mongo, kafka, image runtime) saine, trois routes montées, 401 sans jeton, 0 `UnknownDependencies`, l'index unique posé par l'application. **Verrou Docker** : pris à 04:26, rendu à 05:01 ; seconde passe 05:01 → 05:03 ; B et C prévenus ; aucun conteneur, volume ni réseau `grp-d`.
  - **Ce qui reste** : → A (plus tard) l'écran (origine, source, modification et journal) ; Q-D-23 au PO.
  - **Suivante : STORY-1140** (l'export C13 aussi en CSV, Q-D-19 ; `prospera-bilan-service` ; plan §4 bis, n° 5c ; → B : le
    contrat dans `prospera-plateforme/contrats/instance/`). Au 26/11 vers 04:40, 319 et 325 de C ne sont pas fusionnées
    (fiscal `origin/dev` `cefbe20`, 318) : D reste sur 5c → 5d.

- **STORY-1140** ✅ 📤 — l'export C13 du bilan aussi en CSV, à la forme par objet de balance (prospera-bilan-service#195,
  `dev` `c29fcc2`, `7f96163` ; annonce avant le code #953, `main` 67efaf9 : fiche D-1140-1 → 8, ⚠ Contrats, → B). Plan
  §4 bis, n° 5c (Q-D-19). Rituel (2026-11-26, 05:10) : aucune demande neuve à D chez A, B et C ; 319 et 325 de C non
  fusionnées ; bilan : aucune PR ouverte, `origin/dev` `027075d`, deux brouillons non suivis connus laissés.
  - **Livré** (`instance-c13/`) : `?format=json|csv` et `?objet=` sur `GET …/instance/bilan/{organisationId}/export` ; un
    objet par fichier CSV (`export-bilan-<objet>-<organisationId>.csv`), les règles et l'aplatissement de balance
    recopiés (`export-csv.ts`, ses six vecteurs repris à la lettre) ; refus avant toute lecture 400 `FORMAT_NON_SERVI`,
    400 `OBJET_REQUIS`, 422 `OBJET_INCONNU`, puis l'état publié ; `Cache-Control: no-store` sur le JSON et le CSV.
    **← B : le contrat servi pendant la story** (plateforme #41, `contrats-instance-v1.1`, d68a468) : recopié à l'octet
    dans la même PR (D-1140-9), la réponse JSON relue par Ajv, les huit cas du CSV rejoués à l'octet. Aucun écart à
    l'annonce.
  - **Communs** : sans objet (le bilan est à D seul). Aucun module Nest, aucune dépendance, aucun Dockerfile, aucune
    collection, aucune migration ; plans C13 inchangés.
  - Preuves : Node 24 (image `verification` de l'archive LF de `e13d874`) **unitaires 373/373 suites, 12 817 tests, aucun
    rouge** (deux passes `--shard`, 187 + 186), **e2e 45/45, 3 592**, `npm run build` 0 ; sur `f2186c9` : suites touchées
    52/52, e2e `instance-c13` et `openapi-contract` 2/2 (608) ; **mutations 32/32** (sept réécrites : leur première forme
    ne compilait pas) ; lint et `tsc` 0. **Pile `grp-d`** (mongo, kafka, IdP de test RS256, image runtime) : **15/15 cas**
    (JSON, CSV et ses octets, refus, état publié, identité, santé). **Verrou Docker** : pris à 07:26, rendu à 08:10 ;
    repris à 08:23, rendu à 08:28 ; B et C prévenus ; aucun conteneur, volume ni réseau `grp-d`.
  - **Ce qui reste** : → C (information) : `balance-service` peut se ranger au même contrat (copie et cas) ; → A : rien.
  - **Suivante : STORY-349** (le calendrier reçoit les obligations sociales ; plan §4, D reprend le tableau). **319 de C
    est fusionnée** (fiscal `origin/dev` `0cc79a7`, docs `main` 5b54ed7) : 349 est débloquée ; 325 ne l'est pas encore.
    Après 349 et la suite du tableau, D finit **STORY-1141** (5d, la passation de paiement de B est servie, #936).

- **STORY-349** ✅ 🗓️ — les obligations sociales dans le calendrier, le cycle et la preuve (prospera-fiscal-service#73,
  `dev` `a7d42cc`, `a145468`, `136efdf` ; annonce avant le code #962, `main` 9a83ce8 : fiche D-349-1 → 8, ⚠ Contrats,
  ⚠ Communs, Q-D-24, Q-D-25). Rituel (2026-11-26) : aucune demande neuve à D chez A, B et C (les demandes de
  notification de C et de B restent hors lot 7) ; **← C : 319 — servie** (fiscal #71, `0cc79a7`) ; 321 de C fusionnée
  pendant la story (#72, `493a817`) : 349 rebasée dessus.
  - **Mesuré avant le code** (sur `0cc79a7`) : le calendrier, le cycle, l'affectation, la charge et les alertes reçoivent
    toute obligation écrite par `RegistreObligations.enregistrer` ; le catalogue Togo 2026 ne porte aucune obligation
    sociale ; rien ne les dérivait.
  - **Livré** (dossier `remuneration`) : `deriverObligationsSociales` (pur) — une base de `AAAA-MM` ⇒
    `COTISATIONS_SOCIALES` et `RETENUE_IRPP` de l'employeur (redevable `entreprise`, implantation `principale`),
    datées par `echeancesDe` de 348 (le 15 du mois suivant au paquet 2026 ; non datées et nommées
    `ECHEANCE_ABSENTE_DU_PAQUET` sinon) ; familles `PROPORTIONNELLE` / `BAREME_TRANCHES` ; canal = l'organisme du paquet
    (« CNSS Togo »), `NON_DECLARE` pour la retenue ; le catalogue fait foi s'il porte le code (`CATALOGUE_LA_PORTE`).
    `ObligationsSocialesService` les écrit par l'écriture unique des obligations (AD-17) ; la saisie et l'import
    dérivent après la base, `CREEE` comme `INCHANGEE` ; paquet inaccessible : base écrite, `NON_DERIVEES` dit. Aucun
    écart au contrat annoncé.
  - **Communs** (D-L7-2, annoncés avant le code) : le contrat OpenAPI seul. Aucune migration, aucun fichier de C ;
    `remuneration.module.ts` importe `ObligationsModule`. Plus `libelle-imprime.spec.ts` (D, borne 500 → 2000 ms,
    demande de C, commit séparé).
  - Preuves : Node 24 (image `verification` de l'archive LF) unitaires 216/216 suites, 3 148 tests, e2e 13/13, 299 ;
    **`test:conformite` 23/23, 144** (seconde passe, sur `713295a` : la première avait rougi de deux attentes de test) ;
    Node 25 : rémunération 172/172, e2e de la base 38/38 ; **mutations 14/14** ; lint, `tsc` 0 ; §1.5 : pile `grp-d`
    du fiscal **avec Redis** saine, deux routes en 401 sans jeton, 0 `UnknownDependencies`. **Verrou Docker** : pris à
    09:41 (après le redémarrage du poste à 09:29 ; la première prise de 09:2x n'avait rien fait), rendu à 09:55 par
    le trap ; repris à 09:55 (seconde conformité), rendu à 09:59 ; aucun conteneur, volume ni réseau `grp-d`. B et C
    n'ont pas pu être prévenus par SendMessage (sessions renommées après le redémarrage) : dit dans le rapport.
  - 🏁 **La part de D d'EPIC-034 est finie** (345, 346, 347, 348, 364, 349) ; l'épic se ferme avec **STORY-350 de C**
    (le rapprochement des charges sociales, n° 17 du tableau de C).
  - **Suivante : STORY-1141** (le numéro de compte imprimable, Q-D-15 : paiement par la passation de B limitée à la
    story, #936, `e2be149`, puis ventes ; plan §4 bis, n° 5d). Au 26/11 à 10:00, 325 de C n'est pas fusionnée (fiscal
    `origin/dev` `136efdf` ; C fait 324) : 330 et sa chaîne attendent.

- **STORY-1141** ✅ 🧾 — le numéro de compte imprimable sur la facture (prospera-paiement-service#126, `dev`
  `f6a4800`, `64b5838` ; prospera-ventes-service#17, `dev` `dcb5d3b` ; annonce avant le code #967, `main` 6a5d3ab :
  fiche D-1141-1 → 12, ⚠ Contrats, manifeste `paiement` 1.2.0, Q-D-26). Plan §4 bis, n° 5d (Q-D-15). Rituel
  (2026-11-26, vers 10:30) : aucune demande neuve à D chez A, B et C ; **← B : passation de `prospera-paiement-service`
  pour 1141 — servie** (#936, `e2be149`, aucune PR ouverte, checkout propre) ; 325 de C non fusionnée ; ventes : aucune
  PR ouverte, `origin/dev` `bc0f85c`.
  - **Livré** (paiement) :
    - `numeroImprimable` se déclare avec le compte, pour `BANCAIRE` et `MOBILE_MONEY`.
    - Il se pose, se remplace ou se retire par `PUT …/comptes-encaissement/{compteId}/numero-imprimable` et par sa route
      déléguée.
    - Il est rangé normalisé et doit finir comme l'identifiant scellé. Le contrôle lit l'empreinte visible, jamais le
      coffre.
    - Chaque changement est un acte `COMPTE_ENCAISSEMENT_NUMERO_IMPRIMABLE_DECLARE` du journal chaîné du compte : les
      empreintes SHA-256 de l'avant et de l'après, jamais le clair, que le tamis refuserait pour un numéro de téléphone.
      L'acte part dans la transaction de l'écriture et de son fait.
    - Reposer le même numéro n'écrit rien ; un changement concurrent rend 409.
    - `paiement.compte.changed@1` gagne `numeroImprimable`, facultatif.
  - **Livré** (ventes) : la facture imprime le numéro déclaré en entier (`origineDuNumero`). À défaut, elle imprime la
    destination PI-SPI ou l'empreinte (D-1073-6). Aucun écart au contrat annoncé.
  - **Communs** : sans objet (paiement prêté, ventes à D). Aucune migration.
  - **Preuves** :
    - Node 24, paiement : unitaires **351/351 suites, 4 776 tests** ; e2e 28/30. Les deux suites rouges, `health` et
      `notifications-webhook`, sont rouges aussi sur `e2be149` (rejouées dans la même image) ; la seconde ne compilait
      même plus depuis 1073 et est recompilée. `test:schemas` **14/14** sur le Karapace de la pile.
    - Node 24, ventes : unitaires **66/66, 720** ; e2e 2/2 ; intégration sur MongoDB réel **18/18, 206**.
    - **Mutations 19/19** (paiement) et **8/8** (ventes) ; lint et `tsc` 0.
    - **Pile `grp-d`** (paiement, ventes, dossier, Kafka, Karapace) : **38/38**. Le registre porte 1073 puis 1141 en
      BACKWARD. Trois factures : le numéro, le nouveau numéro, puis l'empreinte après le retrait. Le PDF de la première
      ne change pas d'un octet. L'identifiant scellé n'apparaît nulle part.
    - **Verrou Docker** : pris à 10:51 (une seule prise) et rendu à 11:22 par le trap du script autonome. B l'a repris
      aussitôt (1125). B et C ont été prévenus, sous les noms `-be` et `-f7`. Aucun conteneur, volume ni réseau `grp-d`.
  - **→ B : recopie du manifeste `paiement` 1.2.0 au catalogue — ouverte** (« Demandes aux autres groupes ») ;
    servie (catalogue #83, dev `ce8cbc0` ; journal de B `main` 1206297).
    **`prospera-paiement-service` est rendu à B** (« Passations »). **→ A (plus tard)** : l'écran des comptes (le
    numéro à imprimer). **Q-D-26** au PO.
  - 🏁 **Les quatre stories de l'amendement du 26/11 sont faites** (1138, 1139, 1140, 1141).
  - **Suivante : D attend STORY-325 de C**, qui débloque 330 → 337. Au 26/11 à 11:25, 325 n'est pas fusionnée :
    fiscal `origin/dev` `060c85c`, C vient de fusionner 324. **→ C : 325 — ouverte** (servie : fiscal #75, `7e2bff8` ; voir STORY-330).
    - 561 attend 331 (donc 330 et 325), et 562 attend 561 : **aucune des deux n'est libre**.
    - Il en va de même de 565 (562, 341 de C) et de 1102 (332, 333).
    - Toute la suite du lot 7 de D attend 325. La session de groupe de D décide.

- **STORY-330** ✅ 📨 — le port de canal asynchrone et la production du livrable : le fichier exact, estampillé de la
  version qu'il emballe, et un dépôt engagé qui rend un identifiant, jamais un accusé (prospera-fiscal-service#76, `dev`
  `7d48fd9` ; annonce avant le code #978, `main` 6f6b797 : fiche D-330-1 → 16, ⚠ Contrats, ⚠ Communs, Q-D-27). Plan §4,
  n° 7 ; **la première story de D dans EPIC-032**. Rituel (2026-11-26) : aucune demande neuve à D chez A, B et C ;
  **← C : 325 — servie (fiscal #75, 7e2bff8)** ; aucune PR ouverte ni migration en vol sur le fiscal.
  **→ B : recopie du manifeste `paiement` 1.2.0 au catalogue — servie (catalogue #83, dev ce8cbc0 ; journal de B main
  1206297).**
  - **Livré** (dossiers `depots` et `livrables-depot` de D) :
    - `POST /api/v1/livrables-declaration/{obligationId}` (droit `preparer`) : le classeur de 537, produit depuis une
      déclaration `VALIDEE` ou au-delà ; le format est celui que le `gabarit` de la déclaration nomme, jamais la
      requête ; le dossier est celui de la déclaration ; la liasse vient de `bilan-service` par le producteur de 537,
      inchangé (AC-2). L'estampille `{ numero, empreinte }` (la version scellée si elle l'est, sinon le contenu
      courant, D-325-11) part dans trois propriétés du fichier et dans `X-Declaration-Version` /
      `X-Declaration-Empreinte`.
    - Le port **`CanalDeDepot`** et le **dépôt assisté** : engager rend `{ depotId, mode, statut, engageLe, rejoue }`,
      sans aucun champ d'accusé (AC-3).
    - `POST /api/v1/depots-declaration` (droit `deposer`) et `GET /api/v1/depots-declaration/{depotId}` : l'obligation
      reste `A_DEPOSER` (D-330-7, Q-D-27) ; `409 LIVRABLE_PERIME` ; un seul engagement en vol par version (index unique
      partiel de `engagements_depot`) ; rejeu ⇒ 200, même identifiant ; un contenu nouveau ⇒ l'ancien `REMPLACE`, en une
      transaction avec ses deux actes au journal chaîné (`depot-declaration:<id>`) ; la lecture dit `perime`.
    - La **garde d'AD-12** (AC-4) : aucun nom de pays, de portail ni de guichet, commentaires compris, dans le domaine,
      le port, l'adaptateur et les cas d'usage du dépôt ; éprouvée sur des témoins.
    - Aucun écart au contrat annoncé. **D-330-17** : la garde d'AD-13 de 560 admet la route du livrable d'une
      déclaration (le même classeur que 537).
  - **Communs** (D-L7-2, annoncés avant le code) : le contrat OpenAPI (trois routes neuves) et `src/main.ts` (deux
    en-têtes exposés au CORS). Aucune migration, aucun fichier de C ; `DepotsModule` et `LivrablesDepotModule` importent
    `ObligationsModule`.
  - **Preuves** :
    - Node 24 (image `verification` de l'archive LF de `fb518ba`) : unitaires **231/231 suites, 3 341 tests** (1 suite
      ignorée : BullMQ sans Redis), e2e **14/14, 325**, **`test:conformite` 26/26, 167** (dont `engagements-depot`, 7 :
      dix engagements parallèles ⇒ un seul, remplacement tout ou rien, chaînes intactes).
    - Node 25 : les 35 suites du dépôt, du livrable, des paquets, de la complétude et du coffre, 578 tests ; lint et
      `tsc` 0 ; **mutations 25/25**.
    - §1.5 : pile `grp-d` du fiscal **avec Redis** saine, les trois routes montées et en 401 sans jeton,
      0 `UnknownDependencies`, l'index posé par l'application.
    - **Verrou Docker** : pris à 12:39 (une seule prise), rendu à 12:48 par le trap du script autonome ; B l'a repris
      aussitôt (1126) ; B et C prévenus (`-be`, `-f7`) ; aucun conteneur, volume ni réseau `grp-d`.
  - **Ce qui reste** :
    - → A (plus tard) : l'écran du livrable d'une déclaration et de son engagement (FE-081).
    - 331 (les formulaires des déclarations du mois comme donnée du paquet), 332 (le guidage, et la vérification de
      l'exercice de la liasse, D-330-5), 333 (l'accusé d'un dépôt engagé et sa jonction avec la chaîne de 538,
      D-330-15), 561 (le connecteur ; l'accord du client avant d'agir, D-330-13). Q-D-27 au PO.
    - la note « paiement 1.1.0 » de `paiement.compte.changed@1` dans
      `prospera-plateforme/contrats/distributeur/catalogue-faits.json` est à passer à 1.2.0 (numeroImprimable, 1141) :
      une étiquette `contrats-distributeur-v3` et sa recopie à l'octet dans
      `prospera-ventes-service/src/socle/contrats-distributeur/` (source.ts, empreinte) ; non urgent.
  - **Suivante : STORY-331** (le format de canal décrit comme une donnée du paquet ; dossiers de D ; fiche à écrire depuis
    `epics-fiscalite-2026-08-03.md` juste avant de coder ; le paquet fiscal est à C, D-L7-3).
- **STORY-331** ✅ 📨 — le format de canal décrit comme une donnée du paquet : le classeur à téléverser et le formulaire à
  saisir, deux natures d'une même description, derrière le même port. Code : prospera-fiscal-service#78, `dev`
  `6e9fbbe`. Annonce avant le code : #986, `main` 756fc0f (fiche D-331-1 → 12, ⚠ Contrats, ⚠ Communs, Q-D-28). Plan
  §4, n° 8.
  - **← C : 327 reçue, rebasé (fiscal #77, 9db1653)** : la branche, partie de `7d48fd9`, a été rebasée sur `9db1653`
    avant les preuves sous Node 24 ; `origin/dev` n'a plus bougé jusqu'à la fusion. Aucune migration en vol sur le
    fiscal.
  - **Livré** (dossiers `paquets-depot`, `livrables-depot` et `depots` de D) :
    - **Une seconde nature de format, décrite comme donnée** : le formulaire à saisir (`SAISIE_FORMULAIRE`), à côté du
      classeur à téléverser (`TELEVERSEMENT_FICHIER`). Son contrat est strict et pur. Il porte les déclarations servies
      (`canal`, `taxe`), le canal, et les champs dans l'ordre du formulaire (`code`, `libelle`, `valeur` du contenu
      déclaré, contraintes `MONTANT` | `PERIODE`, `source`). Il vit dans un second manifeste, vérifié par sha256, que
      `etatsActifs` ne voit jamais.
    - **Les deux formats du « fini quand »** : dimana, avec `TG × TVA` 1.0 (`statut: 'amorce'`, Q-D-28 : la période, la
      base imposable, la TVA due) ; le GUDEF, avec `TG × DSF` 1.3, dont aucun octet n'a changé.
    - **Un seul résolveur** du format : le gabarit du paquet fiscal prime (330 inchangé) ; sinon, le formulaire qui sert
      le couple `(canal, taxe)` ; sinon, `FORMAT_DE_CANAL_NON_DECLARE`. Deux formulaires pour un même couple sont
      refusés au build (`PAQUET_DEPOT_AMBIGU`).
    - `GET /api/v1/livrables-declaration/{obligationId}/formulaire` (droit `preparer`) : les valeurs sont lues dans le
      contenu de l'estampille (la version scellée si elle l'est), prêtes à recopier. Rien n'est écrit. La route du
      classeur rend `422 FORMAT_DE_CANAL_AUTRE_NATURE` sur une déclaration que seul un formulaire décrit.
    - **AC-2** : une description incomplète est refusée en nommant le champ, au build (`verifierFormulaires`) et à la
      demande (`422 FORMAT_DE_CANAL_INCOMPLET`, `details.champ`).
    - **AC-3** : une TVA s'engage avec la référence de son format. `nature` est déduite de la référence et n'est jamais
      stockée. Les deux natures passent par le même `CanalDeDepot`.
    - Aucun écart au contrat annoncé.
  - **Communs** (D-L7-2, annoncés avant le code) : le contrat OpenAPI seulement. Aucune migration, aucun stockage,
    aucun fichier de C ; `contenuDeclareDe` est lu sans écriture.
  - **Preuves** :
    - **Node 24** (image `verification` de l'archive LF de `914cd8a`) : unitaires **235/235 suites, 3 484 tests** (une
      suite ignorée : BullMQ sans Redis), e2e **14/14, 339**, **`test:conformite` 27/27, 173**.
    - **Node 25** : 47/47 suites, 890 tests (dépôt, livrable, paquets, complétude, coffre, échéances, garde d'AD-12) ;
      e2e `depots-declaration` 27/27 ; lint et `tsc` 0 ; **mutations 19/19**.
    - §1.5 : pile `grp-d` du fiscal **avec Redis** saine. Les quatre routes sont montées et répondent 401 sans jeton,
      avec 0 erreur au journal et les index posés.
    - **Verrou Docker** : pris à 13:35:35 (une seule prise), rendu à 13:43:48 par le `trap` du script autonome. B et C
      ont été prévenus (`-be`, `-f7`). Il ne reste aucun conteneur, volume ni réseau `grp-d`.
  - **Ce qui reste** :
    - **→ C : nommer le canal du reversement de la retenue d'IRPP au paquet fiscal — ouverte** (non bloquante ;
      « Demandes aux autres groupes »). D ajoutera ensuite `TG × RETENUE-IRPP` par donnée seule.
    - Q-D-28 au PO.
    - → A (plus tard) : FE-081 lit `nature`.
    - 332 (le guidage, dans l'ordre du formulaire) ; 561 (le bloc `automatisation`, adressé par `code`).
  - **Suivante : STORY-332** : le guidage de dépôt pas à pas, dans les dossiers de D. Sa fiche est à écrire depuis
    `epics-fiscalite-2026-08-03.md` juste avant de coder. Elle lit le livrable d'un formulaire de 331 (D-331-12) et le
    dépôt engagé de 330 (D-330-5).
- **STORY-332** ✅ 📨 — le dépôt guidé pas à pas : les étapes viennent du paquet, les valeurs suivent l'ordre du
  formulaire, chacune prête à copier, et rien de ce que le produit connaît n'est demandé en saisie. Code :
  prospera-fiscal-service#79, `dev` `8d85c10`. Annonce avant le code : #991, `main` 72e9915 (fiche D-332-1 → 12, ⚠
  Contrats, ⚠ Communs, Q-D-29). Plan §4, n° 9 (« fini quand » : salle des cabinets V3).
  - **Livré** (dossiers `depots` et `paquets-depot` de D) :
    - **Le guidage, un paquet de dépôt à part.** Il est publié par un troisième manifeste, `manifeste-guidages.json`,
      et vérifié par sha256. Les formats et leurs deux manifestes restent intacts d'un octet. Son contrat est strict et
      pur : le format guidé (sa nature, ses versions), la source, puis les étapes (`code`, `libelle`, `geste`,
      `consigne`, et `champs` pour une saisie). Les gestes forment une liste fermée, et **aucun ne demande une valeur**
      (AC-3).
    - **Les règles du parcours**, tenues au build et à la lecture (`GUIDAGE_INCOMPLET`, `details.champ`) :
      - un fichier : une seule étape de téléversement, aucune saisie (AC-4, « un seul fichier ») ;
      - un formulaire : aucun téléversement, et les champs reportés sont exactement ceux du formulaire, dans son
        ordre (AC-5) ;
      - l'accusé : relevé une seule fois, en dernier.
    - **Les deux guidages du « fini quand »**, en `amorce` (Q-D-29) :
      - `TG × TVA`, pour dimana : six étapes, et les trois valeurs dans l'ordre du formulaire ;
      - `TG × DSF`, pour le GUDEF : un seul fichier, désigné par son estampille.
    - **`GET /api/v1/depots-declaration/{depotId}/guidage`** (droit `deposer`) :
      - les valeurs viennent de `valeursDuFormulaire` (331), sur la version engagée et le contenu de l'estampille (la
        version scellée si elle l'est) ; chacune est une chaîne prête à copier (AC-2) ;
      - le redevable est nommé : l'entreprise et le dirigeant ont chacun leur dépôt et leur guidage (AC-5) ;
      - refus : `DEPOT_REMPLACE`, `OBLIGATION_DESACTIVEE`, `LIVRABLE_PERIME`, `FORMAT_DE_CANAL_NON_DECLARE`,
        `GUIDAGE_NON_DECLARE` ;
      - rien n'est écrit.
    - **332 ne dépose pas** : « Déposée » reste `CycleObligationsService.transitionner` (C).
    - **Un écart, sans effet sur le contrat** : la garde de build ne compte plus elle-même les guidages actifs. C'était
      du code mort : l'analyse du manifeste refuse déjà deux guidages actifs d'un même couple (536). Il a été retiré.
  - **Communs** (D-L7-2, annoncés avant le code) : le contrat OpenAPI seulement. Aucune migration, aucun stockage,
    aucun fichier de C.
  - **Preuves** :
    - **Node 24** : sur `da293d6`, unitaires **239/239 suites, 3 549 tests** (une suite ignorée : BullMQ sans Redis), e2e
      **14/14, 345**, **`test:conformite` 27/27, 173** ; sur `891574b`, les mêmes nombres (unitaires 239/239 suites, 3 549 tests ; e2e 14/14, 345 ; `test:conformite` 27/27, 173), et la pile `grp-d` avec Redis saine, la route du guidage en `401` sans jeton.
    - **Node 25** : contrat, domaine, registre, service et OpenAPI (70 tests), e2e `depots-declaration` 33/33 ; lint et
      `tsc` 0 ; **mutations 25/25**.
    - §1.5 : pile `grp-d` du fiscal **avec Redis** saine. La route du guidage est montée et répond `401` sans jeton,
      avec 0 erreur au journal.
    - **Verrou Docker** : deux prises, chacune par le script autonome et rendue par son `trap` : de 14:15:43 à 14:28:57 (sur `da293d6`), puis de 14:44:36 à 14:51:21 (sur `891574b`). B et C ont été prévenus à chaque reddition (`-be`, `-f7`). Il ne reste aucun conteneur, volume ni réseau `grp-d`.
  - **Ce qui reste** :
    - Q-D-29 au PO ;
    - → A (plus tard) : FE-081 affiche les étapes, avec un bouton « copier » par valeur ;
    - D-332-9 : l'exercice de la liasse, vérifié automatiquement, avec 1102 ;
    - les déclarations propres du dirigeant attendent leur format (→ C : canal de la retenue d'IRPP, ouverte).
  - **Suivante : STORY-333** (la capture de l'accusé et la qualification du retard ; dossiers de D). Il faut **d'abord
    la réaligner** avec 537 → 539 et 688 → 691, qui la couvrent en partie (plan §4, n° 10). Sa fiche est à écrire depuis
    `epics-fiscalite-2026-08-03.md` juste avant de coder. Elle prend la suite de l'étape `RELEVER_ACCUSE` du guidage
    et du dépôt engagé de 330 (D-330-15).
- **STORY-333** ✅ 📨 — l'accusé d'un dépôt engagé : un document ou une simple référence, consigné une fois par
  version, horodaté, rattaché à la version déposée ; le retard qualifié à la date réelle du dépôt. Code :
  prospera-fiscal-service#81, `dev` `fc317a1`. Annonce avant le code : #998, `main` 572be5d (fiche D-333-1 → 13, ⚠
  Contrats, ⚠ Communs, → C, Q-D-30). Plan §4, n° 10.
  - **Réalignement** (fiche, avant le code) : 333 n'était **pas** couverte. 538 et 691 couvrent l'accusé du **dépôt de
    liasse** (l'ancien modèle, que `bilan-service` consomme) ; manquaient l'accusé de la **déclaration** (le dépôt engagé
    de 330, la version scellée de 325), la garde `ACCUSE_REQUIS` (le cycle de C passait `DEPOSEE → ACCUSE_RECU` sans
    garde) et le retard à la date réelle. 688 et 690 sont sans rapport. 333 complète sans réécrire 538.
  - **Livré** (dossier `depots` de D) :
    - **`POST /api/v1/depots-declaration/{depotId}/accuse`** (droit `deposer`, multipart : `piece`, `reference`,
      `deposeLe`) :
      - un document (PDF, PNG, JPEG ou XML lu dans ses octets, archivé dans le bucket privé de 682, empreinte calculée),
        une référence (gardée à l'octet), ou les deux (AC-1, AC-2) ; aucun ⇒ `422 ACCUSE_REQUIS` ;
      - sur une déclaration « Déposée » ou au-delà, dont la version déposée est celle du dépôt engagé
        (`ACCUSE_NON_CONSIGNABLE`, `LIVRABLE_PERIME`, `DEPOT_REMPLACE`, `OBLIGATION_DESACTIVEE`) ;
      - une fois par version (`409 ACCUSE_DEJA_CONSIGNE`, index unique `un_accuse_par_version`) ; la pièce d'une
        écriture perdue est supprimée ;
      - `deposeLe` entre le jour de l'engagement et aujourd'hui (`DATE_DEPOT_HORS_BORNES`) ;
      - **le retard** (AC-4) : `qualifierRetard` de C sur l'échéance applicable (le report compris) à la date réelle ;
        `DANS_LES_DELAIS`, `EN_RETARD` ou `ECHEANCE_INCONNUE` ; les pénalités du paquet de dépôt du format, ouvertes par
        le retard seul, jamais chiffrées ; `source: null` pour un formulaire du mois (Q-D-30) ; figé à la consignation ;
      - acte `DEPOT_DECLARATION_ACCUSE` au journal chaîné, dans la transaction de l'accusé (la référence par son
        empreinte seule).
    - **`GET …/{depotId}/accuse`** et **`GET /api/v1/depots-declaration/accuses?obligationId=`** (AC-5, V2 : dossier →
      déclaration → accusés, deux gestes).
    - **Pour la porte de C** (D-333-3) : `AccusesDepotModule` (sans `ObligationsModule`), le port `PreuvesDAccuse`, la
      règle `verifierAccuseAuRecu` (`409 ACCUSE_REQUIS`).
    - **333 ne fait pas avancer le cycle** : ni « Déposée » ni « Accusé reçu » (`CycleObligationsService` n'est pas
      exporté ; la porte reste à C).
  - **Communs** (D-L7-2, annoncés avant le code) : le contrat OpenAPI seulement. Aucune migration, aucun fichier de C.
  - **Preuves** :
    - Node 24 : unitaires **246/246 suites, 3 681 tests** (1 suite et 3 tests ignorés : la spec BullMQ sans Redis) ; e2e **14/14 suites, 354 tests** (dont `depots-declaration`) ; **`test:conformite` 29/29 suites, 183 tests** (dont `accuses-depot.conformite-spec.ts` : l'index unique, dix consignations parallèles ⇒ une seule et un seul acte, une rectificative a le sien, tout ou rien sur une panne du journal, la relecture et l'isolement, le schéma strict). Le dernier commit (`f232d9d`, trois assertions de test, aucun code de production) a été rejoué sous Node 25 : service 18/18, e2e `depots-declaration` 39/39 ;
    - mutations 26/26 ; lint des fichiers touchés et `tsc` 0 ;
    - §1.5 : pile `grp-d` du fiscal **avec Redis** (image runtime de l'archive de `7df3823`) : santé `ok` (mongodb, audit, kafka, redis) ; les trois routes neuves montées et en `401` sans jeton ; `AccusesDepotModule` initialisé ; 0 `UnknownDependencies` sur 491 lignes de journal ; les index `un_accuse_par_version` et `accuse_par_depot` posés par l'application.
    - **Verrou Docker** : une prise, par le script autonome, de 16:31:49 à 16:46:34, rendue par son `trap`. B et C ont été prévenus (`-be`, `-f7`), après coup : une coupure réseau a interrompu la sous-session pendant la passe. Il ne reste aucun conteneur, volume ni réseau `grp-d`.
  - **Ce qui reste** :
    - → C : la garde `ACCUSE_REQUIS` dans `transitionner` — acceptée, placée en tête de 339 (après la fusion de 333) ;
      SHA de la fusion envoyé à C ;
    - Q-D-30 au PO ;
    - → A (plus tard) : FE-081 consigne l'accusé à l'étape `RELEVER_ACCUSE` du guidage ;
    - `prospera-assurance-service` : le consommateur `entitlement.changed` (D-1006-5, palier ④) peut être remplacé par
      `module.referentiels` de l'état publié (B, 1127, catalogue #84 efedd3e, contrat-etat-publie-v1.1) — optionnel,
      hors lot 7.
  - **Suivante : STORY-334** (le rejet administratif, `DEPOSEE → A_DEPOSER`, D-325-9 ; dossiers de D). Même
    réalignement que 333 (plan §4, n° 11) : 538 porte déjà le rejet du dépôt de liasse. Garder la version scellée, en
    sceller une de plus à la retransmission ; l'accusé de 333 est par version.

- **STORY-334** ✅ 📨 — le rejet administratif d'un dépôt engagé : consigné une fois par version, avec son motif à
  l'octet, sa cause en clair et la correction proposée ; la reprise dans le produit ; la version déposée intacte. Code :
  prospera-fiscal-service#82, `dev` `69d7e65`. Annonce avant le code : #1004, `main` 9bcdf01 (fiche D-334-1 → 15, ⚠
  Contrats, ⚠ Communs, → C, Q-D-31, Q-D-32). Plan §4, n° 11.
  - **Réalignement** (fiche, avant le code) : 334 n'était **pas** couverte. 538 couvre le rejet du **dépôt de liasse**
    (l'ancien modèle, qui reste) ; manquaient le rejet de la **déclaration** (le dépôt engagé de 330, la version scellée
    de 325), sa cause en clair et sa reprise, et le retour de l'obligation à « À déposer » (dans un fichier de C, D-325-9).
    537, 539, 688, 690 et 691 sont sans rapport. 334 complète sans réécrire 538.
  - **Livré** (dossier `depots` de D) :
    - **`POST /api/v1/depots-declaration/{depotId}/rejet`** (droit `preparer`, D-538-8 ; JSON : `rejeteLe`, `motif`,
      `reference?`, `cause?: { feuille?, cellule?, regle? }`, `correctionProposee?`) :
      - sur une déclaration exactement « Déposée », dont la version déposée est celle du dépôt engagé
        (`REJET_NON_CONSIGNABLE`, `LIVRABLE_PERIME`, `DEPOT_REMPLACE`, `OBLIGATION_DESACTIVEE`) ;
      - le motif par la règle de 538 (`MOTIF_INVALIDE`) ; les autres textes à l'octet (`TEXTE_REJET_INVALIDE`, `{ champ
        }`) ; `rejeteLe` entre le jour de l'engagement et aujourd'hui (`DATE_REJET_HORS_BORNES`) ;
      - une fois par version (`REJET_DEJA_CONSIGNE`, index `un_rejet_par_version`) ; accusé et rejet s'excluent
        (`ACCUSE_DEJA_CONSIGNE` ici, **`409 DEPOT_REJETE`** sur la route de l'accusé de 333) ;
      - `reprise` (la version rejetée, le retour à `A_DEPOSER`, six étapes dans le produit) ; `retard` à la date du rejet
        (l'échéance court toujours, les pénalités du paquet de dépôt jamais chiffrées) ;
      - acte `DEPOT_DECLARATION_REJET` au journal chaîné (empreintes seules), textes en clair dans `textes_audit` (329),
        dans la même transaction.
    - **`GET …/{depotId}/rejet`** et **`GET /api/v1/depots-declaration/rejets?obligationId=`** (AC-2 : chaque rejet et
      `retransmission`, la première version scellée après lui).
    - **Pour la porte de C** (D-334-8) : `AccusesDepotModule` exporte aussi `PreuvesDeRejet` ; la règle
      `verifierRejetAuRetour` (`409 REJET_REQUIS`).
    - **334 ne fait pas revenir le cycle** et n'écrit aucune version (le retour est dans `CycleObligationsService`).
  - **Communs** (D-L7-2, annoncés avant le code) : le contrat OpenAPI seulement. Aucune migration, aucun fichier de C.
  - **Preuves** :
    - Node 24 (image `verification` de l'archive LF de `8959a3a`, avant le rebase) : unitaires **248/249 suites, 3 708
      tests** (1 suite et 3 tests ignorés : la spec BullMQ sans Redis) ; e2e **14/14 suites, 360 tests** ; **`test:conformite`
      30/30 suites, 189 tests** (dont `rejets-depot.conformite-spec.ts` : l'index unique, dix consignations parallèles ⇒ un
      seul rejet et un seul acte, les textes en clair hors du journal sous leur empreinte, tout ou rien sur une panne du
      journal — ni rejet ni texte —, la relecture et l'isolement, le schéma strict). Après le rebase sur `c459960` (339 de C, au-dessus
      de `74b33ec` : la garde `ACCUSE_REQUIS`, qui fait importer `AccusesDepotModule` par `ObligationsModule`), archive LF
      de `b44eae6` : e2e **14/14 suites, 361 tests**.
    - Node 25 (local) : domaine 12/12, service 13/13, accusé 19/19, OpenAPI et gardes du module `depots` (9 suites, 125
      tests), e2e `depots-declaration` 44/44.
    - **Mutations 29/29**, chacune rouge sur une assertion : la porte du retour sans rejet ; « Accusé reçu » puis « À
      déposer » consignables ; un texte blanc, trop long, porteur d'un contrôle, rogné ; le motif non vérifié ; la
      correction sans ses sauts de ligne ; le nom du champ de la cause perdu ; une cause vide admise ; chaque borne de date
      retirée ; les étapes de la reprise perdues ; le motif en clair au journal ; la cellule perdue à l'acte ; les textes
      absents gardés ; le périmé non vérifié ; « consignable » non vérifié ; l'accusé de la version ignoré ; le rejet déjà
      consigné ignoré ; la date de l'engagement ignorée ; la retransmission qui prend la version rejetée, puis la plus
      récente ; les versions lues sans rejet ; l'accusé admis sur une version rejetée ; le droit `preparer` retiré ; la
      règle de la cause et la correction perdues dans la réponse. Quatre mutants qui rougissaient en compilation (un
      import devenu inutile) ont été réécrits en gardant l'intention ; deux restés verts au premier passage (la règle de la
      cause dans la réponse, le rejet déjà consigné vu avant l'écriture) ont reçu leur assertion, puis ont été rejoués.
    - lint des fichiers touchés et `tsc` 0.
    - §1.5 : pile `grp-d` du fiscal **avec Redis** (image runtime de l'archive de `8959a3a`) : santé `ok` (mongodb, audit,
      kafka, redis) ; les trois routes neuves montées et en `401` sans jeton ; `AccusesDepotModule` initialisé ; 0
      `UnknownDependencies` sur 497 lignes de journal ; les index `un_rejet_par_version` et `rejet_par_depot` posés par
      l'application. Rejouée sur l'arbre rebasé (archive de `b44eae6`) : santé `ok`, les trois routes en `401`, `AccusesDepotModule` initialisé (importé par `DepotsModule` et par `ObligationsModule`), 0 erreur sur 497 lignes, les index posés.
    - **Verrou Docker** : deux prises par les scripts autonomes, de 21:24:18 à 21:43:47 (la passe complète) et de 22:20:23 à 22:22:51 (la passe courte après le rebase), rendues par leur `trap`. B et C prévenus à chaque reddition. Il ne reste aucun conteneur, volume ni réseau
      `grp-d`.

  - **Ce qui reste** :
    - → C : ouvrir `DEPOSEE → A_DEPOSER` sur un rejet consigné (D-334-8) — ouverte. Jusque-là, la reprise passe par la
      rectificative de 325 (n + 1 nommée `RECTIFICATIVE`, la version n intacte) ;
    - Q-D-31, Q-D-32 au PO ;
    - → A (plus tard) : FE-081 consigne le rejet et affiche la reprise ; → 336 : le dossier de contrôle lit le rejet, son
      motif et la retransmission ;
    - bilan, assurance et notification ne lisent pas encore l'état publié (préalable un jour au retrait
      d'`entitlement.changed`, non demandé ; B 1128, contrat-etat-publie-v1.1 figé à 1.1.0) ;
    - assurance, liaison-assureur et sinistres : aucun test ne vérifie leur copie de `garde-etat-publie` (relevé par B,
      1128) — un test d'empreinte à ajouter ;
    - ← C : canal de la retenue d'IRPP — servie (339, fiscal #84 c459960 ; balance #173 61997fd ; organisme « service
      des impôts », LPF Art. 27) ; le format `TG × RETENUE-IRPP` (D-331-9) est à écrire par D, par donnée du paquet de
      dépôt ; non urgent ;
    - → C : garde `ACCUSE_REQUIS` — servie (fiscal #83, 74b33ec) ;
    - pour 336 : `GET /obligations/{id}/chemin` porte désormais `detail.basesLegales` (339 de C).
  - **Suivante : STORY-335** (l'archivage des livrables et des accusés, l'URL présignée ; dossiers de D). Même
    réalignement, en partie (plan §4, n° 12) : 682 archive déjà le fichier transmis d'une liasse, 333 la pièce d'un
    accusé (sous `accuses/`, sans URL).

- **STORY-335** ✅ 📨 — l'archive d'une déclaration déposée : le livrable déposé, archivé une fois par version et
  rattaché ; le livrable et la pièce de l'accusé relus par URL présignée après re-hachage ; l'archive par version. Code :
  prospera-fiscal-service#85, `dev` `108221e`. Annonce avant le code : #1009, `main` af552d3 (fiche D-335-1 → 10, ⚠
  Contrats, ⚠ Communs, → B, Q-D-31). Plan §4, n° 12.
  - **Réalignement** (fiche, avant le code) : 335 n'était couverte **qu'en partie**. 682 archive le fichier transmis
    d'une **liasse** (bucket privé `fiscal-depots`, URL présignée re-vérifiée) ; 333 archive la pièce d'un accusé sans
    la relire. Manquaient le livrable **déposé** d'une déclaration (330 le produit sans état), la relecture de la pièce
    de l'accusé, et l'archive par version. La copie dans `document-service` (AC-1, V9) n'est pas dans les dossiers de D :
    elle est demandée à B. 335 complète sans réécrire 538, 682, 333 ni 334.
  - **Livré** (dossier `depots` de D) :
    - **`POST /api/v1/depots-declaration/{depotId}/livrable`** (droit `deposer` ; multipart, un seul champ `fichier`) :
      - sur une déclaration « Déposée » ou au-delà (`LIVRABLE_NON_ARCHIVABLE`), par la règle du guidage
        (`DEPOT_REMPLACE`, `OBLIGATION_DESACTIVEE`, `LIVRABLE_PERIME`) ;
      - un format à fichier : le fichier réellement déposé, dont les trois propriétés d'estampille de 330 doivent être
        celles de la version déposée (`LIVRABLE_REQUIS`, `LIVRABLE_NON_CONFORME` `{ attendu, lu }`) ;
      - un formulaire : aucun fichier (`FICHIER_NON_ATTENDU`) ; le produit archive les valeurs de la version déposée
        (331) en JSON ;
      - une fois par version (`LIVRABLE_DEJA_ARCHIVE`, index `un_livrable_par_version`) ; l'objet sous
        `livrables/<orgId>/<archiveId>` avant l'écriture, supprimé si elle échoue ; rattaché au dossier, à
        l'implantation, au redevable, à la taxe et à la période ;
      - acte `DEPOT_DECLARATION_LIVRABLE_ARCHIVE` au journal chaîné (empreintes seules), dans la même transaction.
    - **`GET …/{depotId}/livrable`** et **`GET …/{depotId}/accuse/piece`** (AC-2, NFR-F07) : l'objet relu et re-haché
      (`FICHIER_ARCHIVE_ALTERE`, jamais une URL), puis une URL signée par l'endpoint public, `expireLe`, throttle 20/min ;
      `LIVRABLE_NON_ARCHIVE`, `PIECE_ACCUSE_ABSENTE`.
    - **`GET /api/v1/depots-declaration/archives?obligationId=`** : les rattachements de la déclaration et, par version
      (la plus récente d'abord), le livrable, l'accusé et le rejet. **C'est ce que 336 lira**
      (`ArchivesDepotService.deLaDeclaration`).
    - **La copie au fonds du client** passe par le port `CopieAuFondsDArchives`, branché sur un adaptateur **inerte** :
      rien ne sort tant que B n'a pas choisi la forme du lien (D-335-9, demande « h »). Si la copie échoue, l'archivage
      n'échoue pas.
  - **Communs** (D-L7-2, annoncés avant le code) : le contrat OpenAPI seulement. Aucune migration, aucun fichier de C ;
    `AccusesDepotModule` porte aussi le registre des livrables archivés, sans importer `ObligationsModule`.
  - **Preuves** :
    - Node 24 (image `verification` de l'archive LF de `91d7069`) : unitaires **252/253 suites, 3 798 tests** (1 suite et 3
      tests ignorés : la spec BullMQ sans Redis) ; **`test:conformite` 31/31 suites, 195 tests** (dont
      `livrables-archives.conformite-spec.ts` : les deux index, dix archivages parallèles ⇒ un seul livrable et un seul acte,
      ni la clé ni le nom du fichier au journal, une rectificative a le sien, tout ou rien sur une panne du journal, la
      relecture par version, par dépôt et par déclaration avec les rattachements, l'isolement, le schéma strict) ; e2e
      **13/14 suites, 368/369** : le seul rouge est un délai, `CLASSEUR_TROP_COUTEUX` sur la production du classeur (le fil
      isolé de 537 dépasse sa durée de 30 s) sous la charge du poste (les mutations tournaient en même temps). Une seconde
      passe, sur `f645baf`, a montré cinq rouges de la même cause : chaque cas de 335 produisait son classeur. L'e2e le
      produit désormais une seule fois (`418a22d`). Tout a été rejoué
      sur l'archive LF de `e55baa5` (rebasée sur `ffd6f2a`, C #86 ; l'e2e produit désormais le classeur une seule fois) : unitaires **252/253 suites, 3 807 tests** ; e2e **14/14 suites, 369 tests** ; `test:conformite` **31/31 suites, 196 tests** ; la pile `grp-d` rejouée elle aussi (santé `ok`, les quatre routes en `401`, 0 erreur sur 505 lignes, les index posés).
    - Node 25 (local) : les 21 suites du dépôt et du coffre, **450 tests** (domaine de l'archive 26, service 21, OpenAPI 9,
      gardes d'AD-12 et d'AD-13) ; e2e `depots-declaration` **52/52** (huit cas de 335).
    - **Mutations 33/33**, chacune rouge sur une assertion :
      - le domaine : « À déposer » archivable, puis « Déposée » refusée ; un format à fichier sans fichier admis ; un
        formulaire avec fichier admis ; l'obligation, la version, puis l'empreinte de l'estampille non comparées ; la version
        comparée après `trim` ; une propriété absente lue comme une chaîne vide ; l'estampille, puis les valeurs perdues dans
        le formulaire sérialisé ; la taille perdue dans l'acte ; l'archive triée en ordre croissant, puis lexical ; le rejet
        perdu ; les versions sans livrable ignorées ;
      - le service : le périmé non vérifié ; « archivable » non vérifié ; l'estampille du fichier non lue ; un livrable déjà
        archivé vu après l'archive ; l'orphelin non supprimé ; l'implantation perdue ; l'empreinte calculée sur d'autres
        octets ; une URL sans re-hachage ; une pièce absente dite autrement ; une copie au fonds dont l'échec fait échouer
        l'archivage ; une copie jamais demandée ; une relecture hors de la portée ; l'archive par version sans les accusés ;
      - la route et le stockage : le droit `deposer` retiré ; un fichier vide pris pour un fichier ; la clé publiée dans la
        réponse ; le doublon d'un autre index pris pour celui de la version (MongoDB réel, sous Docker) : rouge sur une assertion (1 échec sur 6) ; une première écriture, qui retirait le test du doublon, rougissait en compilation (un import devenu inutile).
      - Six mutants rougissaient d'abord en compilation (un membre privé ou un import devenus inutiles, un `null`, du code
        inatteignable) : ils ont été réécrits en gardant l'intention, puis rejoués. Un seul est resté vert au premier
        passage (le fichier vide) : il a reçu son assertion (e2e) et a été rejoué.
    - lint des fichiers touchés et `tsc` : 0.
    - §1.5 : pile `grp-d` du fiscal **avec Redis** (image runtime de l'archive de `91d7069`) :
      - santé `ok` (mongodb, audit, kafka, redis) ;
      - les quatre routes neuves montées et en `401` sans jeton (celles de 330 → 334 aussi) ;
      - `DepotsModule`, `AccusesDepotModule` et `ObligationsModule` initialisés ; 0 `UnknownDependencies` sur 511 lignes de journal ;
      - les index `un_livrable_par_version` et `livrable_par_depot` posés par l'application.
    - **Verrou Docker** : trois prises par des scripts autonomes, chacune rendue par son `trap` : 00:30:18 → 00:48:05 (passe 1, `91d7069`), 00:48:27 → 00:56:44 (l'e2e rejoué et la mutation du registre), 01:18:16 → 01:25:48 (passe finale sur `e55baa5`). Un quatrième script, lancé puis arrêté avant toute prise, quand C a fusionné #86. B et C prévenus à chaque reddition. Il ne reste aucun conteneur, volume ni réseau
      `grp-d`.

  - **Ce qui reste** :
    - → B : la copie dans le fonds d'archives du client — ouverte, placée par B (« h », après 1129, avant 1130). D
      branchera l'adaptateur (un fait ou un appel) dès la réponse de B ; jusque-là AC-1 est tenu dans le fiscal (Q-D-31) ;
    - → 336 : le dossier de contrôle lit l'archive par version, `detail.basesLegales` (339 de C) et la validation du
      client (port de C) ;
    - → A (plus tard) : FE-081 archive le livrable déposé et ouvre les pièces ;
    - → C : `DEPOSEE → A_DEPOSER` sur un rejet consigné (D-334-8) — servie (C, fiscal #86, `ffd6f2a`) ;
    - Q-D-30, Q-D-31 au PO.
  - **Suivante : STORY-336** (le dossier de contrôle à la demande ; dossiers de D). Il lit l'archive par obligation et
    par version (`GET /api/v1/depots-declaration/archives`, ou `ArchivesDepotService.deLaDeclaration`).

- **STORY-336** ✅ 📨 — le dossier de contrôle à la demande : sur un périmètre (dossier, année, redevable, taxe,
  période), en une action, tout ce qu'un contrôleur peut demander, et l'intégrité des chaînes d'audit couvertes
  attestée. Code : prospera-fiscal-service#87, `dev` `a991963`. Annonce avant le code : #1020, `main` e75e593 (fiche
  D-336-1 → 12, ⚠ Contrats, ⚠ Communs, → C information, Q-D-33). Plan §4, n° 13.
  - **Diagnostic** (fiche, avant le code) : aucun dossier de contrôle n'existait (le seul `dossierDeControle` du code
    est une variable de l'e2e de 328). Tout ce qu'il rend existait **par obligation** : versions (325), visa (323), pièces
    du client (324), archive par version (335), triplet (322), anomalies motivées (328), chemin et bases légales (329,
    339), `verifierChaine` (299). 336 **assemble** sur un périmètre, atteste et signe ; une seule méthode neuve hors du
    dossier, `RegistreEngagementsDepot.deLObligation` (lecture).
  - **Livré** (dossier `depots` de D) :
    - **`GET /api/v1/dossiers-controle?dossierId=…&annee=…[&redevableId=…][&taxe=…][&periode=…]`** (accès fiscal, 10/min) :
      - le dossier lu d'abord chez `dossier-service` (hors portée : `404 DOSSIER_INTROUVABLE`, rien d'autre n'est lu) ;
        désactivées comprises, avec leur motif ; au-delà de 100 obligations, `422 PERIMETRE_TROP_LARGE` ;
      - pour chaque obligation : l'article qui la fonde, la version courante, les versions scellées, le visa et les
        pièces du client, les dépôts engagés, l'archive par version (livrable, accusé, rejet et son motif), le triplet
        (le règlement constaté), les anomalies levées avec leur motif, le chemin du montant (`detail.basesLegales`,
        les pièces) ; `rapprochementPieces: null`, la place de 337 ;
      - `integrite` : la chaîne de chaque obligation et de chacun de ses dépôts, vérifiée (première rupture nommée,
        empreinte de tête, entrées rendues pour un recalcul hors du produit), l'empreinte de chaque version scellée
        recalculée ; `ATTESTEE`, `ROMPUE` (toujours en 200) ou `RIEN_A_ATTESTER` ;
      - `empreinte` : le SHA-256 de la forme canonique de la réponse, ce champ retiré.
    - Aucune écriture, aucune collection, aucun acte, aucun fait (D-336-3, Q-D-33).
  - **Communs** (D-L7-2, annoncés avant le code) : le contrat OpenAPI seulement. Aucune migration, aucun fichier de C ;
    le chemin et les pièces du client sont fournis en lecture dans `DepotsModule` (D-336-4, accord de C ci-dessous).
  - **Preuves** :
    - Node 24 (image `verification` de l'archive LF de `7cf09cd`) : unitaires **255/256 suites, 3 841 tests (1 suite et 3 tests ignorés : la spec BullMQ sans Redis)** ; e2e **15/15 suites, 378 tests** (dont
      `test/dossier-controle.e2e-spec.ts`, 9 cas : 401, les 400, 404 hors portée avant toute lecture, AC-1 en une action,
      AC-2 attestée, rompue sur une entrée réécrite, rompue sur une version au contenu changé, périmètre vide, 422) ;
      `test:conformite` **31/31 suites, 197 tests** (dont `deLObligation` : ordre, `ENGAGE` et `REMPLACE`, cloisonnement par organisation,
      plan sur l'index `depots_par_obligation`).
    - Node 25 (local) : règles pures 18, service 9, OpenAPI 7, e2e du dossier 9/9 ; les suites du dépôt, du coffre et
      des gardes (24 suites, 484 tests) vertes une fois les copies du paquet réécrites en LF (piège connu des fins de
      ligne : 65 rouges avant, tous sur l'empreinte du paquet de dépôt ; `application/depots` rejoué 8/8, 163).
    - **Mutations 43/43**, chacune rouge sur une assertion :
      - le domaine : le redevable par défaut ; une chaîne vide gardée ; la taxe, puis la période ignorées ; la taxe sans
        casse ; la borne à 100 ; les nombres du refus ; des lots de trois ; le dernier lot perdu ; la rupture toujours
        nulle ; la tête prise à la première entrée ; une chaîne vide sans genèse ; le journal non rendu ; le dépôt perdu ;
        une version toujours intacte ; les chaînes, puis les versions ignorées au statut ; un périmètre vide attesté ; le
        champ `empreinte` compté dans l'empreinte ; une forme non canonique ;
      - le service : la portée du dossier non lue ; les désactivées exclues ; le redevable non transmis ; la borne
        contournée ; le périmètre non filtré ; les chaînes des dépôts ignorées ; la chaîne d'un dépôt lue sous
        l'obligation ; les versions non attestées ; l'auteur perdu ; le chemin d'une autre obligation ; un lot lu en partie ;
        le double mémoire qui rend les dépôts de toutes les obligations ;
      - la route et la réponse : l'empreinte calculée sur autre chose ; le rejet, la désactivation, la levée, le visa, la
        rupture perdus ; une période sans format ; une année sans borne basse ; la taxe non transmise ;
      - le stockage (MongoDB réel, sous Docker) : `deLObligation` trié du plus récent ; sans l'organisation.
      - Quatre mutants rougissaient d'abord en compilation (un import, un paramètre devenus inutiles) : ils ont été
        réécrits en gardant l'intention, puis rejoués. Un seul est resté vert au premier passage (le double mémoire qui
        rend les dépôts de toutes les obligations) : il a reçu son assertion (service, `1e6ec93`, une spec unitaire seule,
        jouée sous Node 25) et a été rejoué rouge.
    - lint des fichiers touchés et `tsc` : 0.
    - §1.5 : pile `grp-d` du fiscal **avec Redis** (image runtime de l'archive de `7cf09cd`) : santé `ok` (mongodb, audit, kafka, redis) ; `GET /api/v1/dossiers-controle` montée et en `401` sans jeton (les
      archives de 335 et le chemin de 329 aussi) ; `DepotsModule`, `ObligationsModule`, `AccusesDepotModule`, `PaquetsModule`
      initialisés, 0 `UnknownDependencies` ni `OverwriteModelError` sur 526 lignes de journal (les fournisseurs de C en
      lecture dans `DepotsModule` se résolvent) ; l'index `depots_par_obligation` posé.
    - **Verrou Docker** : deux prises par des scripts autonomes, chacune rendue par son `trap` : 01:53:24 → 02:12:29 (passe 1 sur `7cf09cd` : unitaires, e2e, conformité, deux mutations MongoDB, pile) et 02:12:50 → 02:16:18 (la mutation MongoDB réécrite). B et C prévenus. Il ne reste aucun conteneur, volume ni réseau `grp-d`.
  - **Ce qui reste** :
    - → 337 : `rapprochementPieces` (la route de 338 de C) ;
    - → C (plus tard) : le montant à régler (340), l'ordre (341) et le rapprochement du règlement (342) rejoindront la
      section du règlement quand C les aura livrés ;
    - → A (plus tard) : l'écran et l'export du dossier de contrôle (`DossierDeControleDto`) ;
    - la suite de 335 (le fait `fiscal.depot.piece-archivee` et la route de service, « h » servie par B) : sous-session
      dédiée ; la lecture de la GED (`…/pieces-fiscales?obligationId=…`) n'est qu'une référence facultative du dossier ;
    - Q-D-33 au PO.
  - **Suivante : STORY-337** (le rapprochement des pièces justificatives, à la granularité annoncée ; il lit la route de
    338 de C, servie : comptabilite #21, `dev` 58803f5, et remplit `rapprochementPieces`).

- **STORY-335, suite du 2026-11-27** ✅ 📨 — la copie des pièces du dépôt au fonds d'archives du client (« h » servie par
  B, forme (1)). Code : prospera-fiscal-service#89, `dev` `dae6a10`. Annonce avant le code : #1023, `main` ed59786 (fiche
  « Suite du 2026-11-27 », D-335-11 → 19, ⚠ Contrats, ⚠ Communs, Q-D-34).
  - **Diagnostic** (fiche, avant le code) : 335 tenait AC-1 et V9 dans le fiscal seulement ; le lien vers la GED passait
    par un port inerte, appelé **après** la transaction. B a choisi la forme (1) : un fait du fiscal, la GED tire les
    octets par une route de service du fiscal.
  - **Livré** (dossier `depots` de D, et un contrat neuf dans `kafka/events/`) :
    - **le fait `fiscal.depot.piece-archivee` v1**, construit par le cas d'usage et écrit par le registre dans l'outbox
      **sous la session** du livrable (`LIVRABLE_DEPOSE`, `piece.id` = `archiveId`, `date` = le jour du dépôt engagé) et de
      l'accusé avec pièce (`ACCUSE_DEPOT`, `piece.id` = `accuseId`, `date` = `deposeLe`) ; rien sur un refus ni pour un
      accusé par référence seule ; schéma de B recopié à l'octet (`51838a86…3493`, gardé par un test) ; `CopieAuFondsInerte`
      et son port retirés ;
    - **la route `GET /api/v1/service/organisations/{orgId}/pieces-depot/{nature}/{pieceId}`**, `@Public()` pour la chaîne
      des jetons d'utilisateur et gardée par `JetonDeServiceGuard` (`JETONS_DE_SERVICE=document-service:<jeton>`, patron de
      589 : analysé au démarrage par un fournisseur de `DepotsModule`, empreinte seule, comparaison à temps constant) :
      200 octets relus en entier et re-hachés (`ArchiveLivrables.lire`, le parcours de `mesurer`) + `X-Empreinte-Sha256`,
      `401 JETON_DE_SERVICE_REQUIS`, `404 PIECE_INTROUVABLE` (un seul), `502 FICHIER_ARCHIVE_ALTERE`.
  - **Communs** (D-L7-2, annoncés avant le code) : le contrat OpenAPI, `src/garde-acces-client.spec.ts` (une ligne),
    `.env.example`. Aucune migration, aucun fichier de C, ni `app.module.ts`, ni `config/`, ni `package.json`.
  - **Preuves** :
    - Node 24 (archive LF de `63b08fd`) : unitaires 262/263 suites, 3 926 tests ; e2e **15/15 suites, 387 tests**
      (`dossier-controle` de 336 compris) ; `test:conformite` 31/31 suites, 204 tests.
    - Mutations **46/46** rouges sur une assertion (42 sous Node 25, 4 sur MongoDB réel) ; cinq réécrites après une
      compilation ; aucun survivant.
    - §1.5, pile `grp-d` avec Redis : deux faits écrits à l'outbox, passés `SENT` par le relais du service, lus sur Kafka
      (clé `orgId`, en-têtes, payload identique) ; la route 200 (empreinte et octets justes), 401, 404, 502 ; 0 erreur
      sur 592 lignes. L'aller-retour avec la GED de B n'est pas joué (sa pile et un fonds ouvert par un membre : trop
      lourd ici) : la GED a prouvé sa part sur `grp-b` avec une doublure de cette route.
    - Verrou : 03:10:20 → 03:24:43, rendu par le `trap` ; B et C prévenus ; aucun conteneur `grp-d` restant.
  - **Ce qui reste** :
    - → C (plus tard, à placer par l'utilisateur) — **servie par C 1167 (fiscal #100, `dev` `9ab5245`)** : `VALIDATION_CLIENT` avec `pieceGed { pieceId, version, sha256 }` —
      la consignation est dans le dossier `obligations` de C, et la référence gardée n'a pas l'empreinte de la pièce de la
      GED (D-335-14) ;
    - Q-D-34 : le manifeste `declarations` (C5 `publie`) ne porte ni ce fait ni celui de 318.
  - **Suivante : STORY-337** (le rapprochement des pièces justificatives, à la granularité annoncée ; il lit la route de
    338 de C, servie : comptabilite #21, `dev` 58803f5, et remplit `rapprochementPieces`).

- **STORY-337** ✅ 📨 — le rapprochement des pièces justificatives, à la granularité annoncée : `rapprochementPieces` de
  chaque obligation du dossier de contrôle (336) n'est plus `null`. Code : prospera-fiscal-service#90, `dev` `680164e`.
  Annonce avant le code : #1029, `main` 5d45088 (fiche D-337-1 → 11, ⚠ Contrats, ⚠ Communs, → C information, Q-D-35).
  Plan §4, n° 14.
  - **Livré** (dossier `depots` de D) : les comptes que le chemin nomme (329 : `443`, `445` pour la TVA, des préfixes),
    la période de l'obligation (mois, trimestre, année), l'exercice qui la couvre (read-model `exercices_dossier`, lu),
    la justification de la comptabilité (338 de C, jeton du membre, délai et corps bornés, aucune redirection suivie) ;
    `PIECE` (documenté, à-nouveaux à part, non documenté, pièces, par compte) ou `COMPTE_PERIODE` et sa raison (dix
    raisons, `codeAmont`), **jamais d'échec** ; le repli chiffré depuis le journal complet du chemin
    (`PROVENANCE_DE_LA_BALANCE`), `NON_CHIFFRE` sinon ; `AUCUNE_ECRITURE` n'est jamais « documenté ».
  - **Communs** : le contrat OpenAPI, `.env.example`. Aucune migration, aucun fichier de C ; `config/` non touché
    (`COMPTABILITE_SERVICE_URL` lue par l'adaptateur).
  - **Preuves** : Node 24 e2e 15/15 suites, 403 tests ; `test:conformite` 32/32, 209 ; unitaires 267/269
    suites, 3 980 tests (`livrable-ac7.spec.ts`, non touchée, rouge sur `CLASSEUR_TROP_COUTEUX` sous la charge des
    mutations locales, verte seule) ; mutations 63/63 rouges (58 sous Node 25, 5 sur MongoDB réel ; huit réécrites après
    une compilation, deux survivantes armées de leur assertion) ; pile `grp-d` avec Redis saine, la route en 401,
    l'adaptateur réel dans le conteneur rend un repli nommé ; verrou 04:05 → 04:25, rendu, B et C prévenus.
  - **Ce qui reste** :
    - Q-D-35 au PO (les comptes des obligations que le moteur ne chiffre pas) ; → C information (« Demandes »).
    - L'aller-retour avec la vraie comptabilité n'est pas joué sur `grp-d` (sa pile, un dossier ouvert au journal et un
      membre aux droits de la comptabilité : trop lourd ici) ; la route est doublée en HTTP dans l'e2e, l'adaptateur réel
      joué dans le conteneur du fiscal contre une comptabilité absente (repli nommé).
    - → A (plus tard) : l'écran du dossier de contrôle lit `rapprochementPieces`.
  - **Suivante : STORY-561**.
  - **Diagnostic** (fiche) : aucun rapprochement des pièces n'existait ; les comptes de la TVA sont déjà nommés par le
    chemin (329 : l'étape `balance`, depuis `tva.declaration.comptes` du paquet : `443`, `445`), la route de 338 existe
    côté comptabilité, le journal du chemin porte la pièce de chaque ligne des cahiers ; personne ne les assemblait ni ne
    chiffrait la part non documentée.

### Lot 6 (ouvert le 2026-11-24)

- **STORY-561** ✅ 📨 — le connecteur de dépôt automatisé, un adaptateur de plus derrière le port AD-12, déclaré par pays,
  qui retombe sur l'assisté quand il n'est pas déclaré. Code : prospera-fiscal-service#92, `dev` `997e29a`. Fiche
  réalignée et annonce avant le code : #1033, `main` b8a30d5 (D-561-1 → 13, table du repli, contrat du bloc, ⚠ Contrats,
  ⚠ Communs, → C, Q-D-36). Plan §4, n° 15. **Dette de 337 levée** : `livrable-ac7.spec.ts` rejouée seule sous Node 24
  (`680164e`), 83/83.
  - **Livré** (dossiers neufs de D `connecteur-depot`, plus `adapters/canal-depot`) : l'aiguillage `CanalAiguille`
    derrière `CanalDeDepot` (l'assisté, raison nommée dans `chemin`, avant tout geste : `AUCUN_CONNECTEUR`,
    `AUTOMATISATION_INCOMPLETE`, `CONDITIONS_NON_ACCEPTEES`, les raisons du coffre, `VERSION_DEJA_ENGAGEE`,
    `CONNECTEUR_INDISPONIBLE`) ; le connecteur HTTP (D-561-1) qui joue le parcours déclaré au bloc `automatisation` du
    paquet fiscal du pays (D-561-2) : marqueurs, dérive, reprise humaine sur l'étape exacte (second facteur, anti-robot,
    point déclaré, envoi incertain), envoi jamais rejoué, une tentative par version, rythme et durée bornés ; le coffre
    de 560 consommé (jeton d'usage, `repliPourDeposer`) ; les collections `parcours_connecteur` et
    `conditions_connecteur`, chaque écriture avec son acte au journal chaîné, sans valeur ; les conditions d'utilisation
    acceptées par empreinte ; la santé (taux de repli). Mode `AUTOMATISE`. Le paquet Togo n'a pas de bloc : assisté
    partout.
  - **Communs** : le contrat OpenAPI (ajouts seuls) ; `src/garde-minuteries.spec.ts` (une ligne : l'attente bornée).
    Aucune migration, aucun fichier de C, ni `app.module.ts`, ni `package.json`, ni copie du paquet.
  - **Preuves** : toutes sur l'arbre rebasé sur `57c7504`, identique à celui de `dev` `997e29a`. Sous Node 24 : unitaires 279/280 suites, 4334 tests ; e2e 16/16, 421 ; conformité 34/34, 230. La première passe a trouvé deux rouges, corrigés avant la fusion : `HabilitationsModule` manquait au module du connecteur, et les attentes de 330 ne lisaient pas `chemin`. Mutations : 71/71 rouges sous Node 25 (83 écritures, douze réécrites après une compilation, cinq survivantes armées), plus M1, M2b, M3b et M4b sur MongoDB. Pile `grp-d` avec Redis saine ; porte `gate561.js` 28/28 contre le portail simulé (un dépôt, le rejeu, le journal, chaque repli et chaque reprise). Verrou pris à 14:11, 14:25 et 14:40, rendu à chaque fois (le dernier à 14:41) ; B et C prévenus.
  - **Ce qui reste** :
    - → C : déclarer la rubrique `automatisation` au schéma du paquet (« Demandes », ouverte, non bloquante).
    - Q-D-36 au PO (un pilote de navigateur, si le relevé de 1102 l'exige).
    - Le relevé réel de dimana et du GUDEF (adresse, écrans, marqueurs, point de reprise) : un geste de 1102 ; aucun
      portail réel n'a été appelé.
    - → A (plus tard) : l'écran du dépôt lit `chemin` ; l'écran du connecteur affiche les conditions avant l'activation.
  - **Suivante : STORY-562** (suivre le parcours d'une déclaration déposée et rapporter l'accusé ; elle lit
    `parcours_connecteur` — issue `DEPOSE`, `referencePortail`, connecteur et version —, la clé réservée `suivi` du bloc
    et l'acte `SUIVRE` du mandat ; son suivi récurrent passe par BullMQ, AD-18).

- **STORY-562** ✅ 📨 — suivre le parcours d'une déclaration déposée et rapporter l'accusé. Code :
  prospera-fiscal-service#96, `dev` `81e7605`. Annonce avant le code : #1050, `main` 5c2e983 (fiche D-562-1 → 12,
  ⚠ Contrats, ⚠ Communs, → C, Q-D-37). Plan §4, n° 16.
  - **Livré** (dossiers `connecteur-depot` et `depots` de D) : le suivi récurrent BullMQ (`fiscal-suivi-depot`, AD-18,
    aucune minuterie), quatre issues par lecture, l'accusé et le rejet relevés consignés par **le noyau de 333 et de
    334** (même enregistrement, même acte, même fait `piece-archivee`), `source` / `releve` sur l'accusé et le rejet,
    la saisie du cabinet qui gagne, l'arrêt à l'échéance, l'attente de « Déposée », l'acte `SUIVRE` du coffre sans jeton
    d'utilisateur, deux routes du cabinet.
  - **Communs** : le contrat OpenAPI seul. Aucune migration (collection neuve `suivis_connecteur`, deux champs à
    défaut). Ni `app.module.ts`, ni `package.json`, ni `redis/files.ts`, ni `config/`, ni copie du paquet, ni fichier de
    C ; la garde des minuteries de 318 inchangée.
  - **Concordance avec C (344, balance #177)**, en commit à part : D accepte une `source` facultative (R4) et `champs`
    facultatif ; `attend` reste exigé par D, et C le rendra requis.
  - **Deux demandes de B** (après « j »), en commits à part : `@SkipThrottle()` sur la route de service de la GED (aucun
    429 au-delà de 100 appels, les routes des membres restent limitées) ; « → B (h) » passée à « servie ».
  - **Preuves** : toutes sur l'arbre rebasé sur `535e190`, identique à celui de `dev` `81e7605`. Sous Node 24 : unitaires 286/287 suites, 4 442 tests ; e2e 16/16, 426 ; conformité 35/35, 237. Mutations : 56/56 rouges sous Node 25 (63 écritures ; cinq réécrites après une compilation, quatre survivantes armées), plus M1 → M5 sur MongoDB. Pile `grp-d` avec Redis saine, le planificateur posé dans Redis ; porte `gate562.js` 17/17 contre le portail simulé et la vraie file BullMQ (la première passe a échoué sur une course de la porte elle-même, corrigée et rejouée seule). Verrou pris à 15:58 et 18:46, rendu par le `trap` à 16:10 et 18:48 ; B et C prévenus.
  - **Ce qui reste** :
    - → C (suivi) — servie (C 350, balance #179 ; fiscal #98, `dev` `261217b`) ;
    - Q-D-37 au PO (un fait pour un suivi arrêté ou indéterminé) ;
    - le relevé réel des écrans de suivi est un geste de 1102 ; le paquet Togo reste sans bloc.
  - **Suivante : STORY-565** (le dépôt automatisé sert les deux redevables, et le règlement reste produit, jamais
    exécuté ; 341 de C servie).

- **STORY-565** ✅ 📨 — le dépôt automatisé sert les deux redevables, et le règlement reste produit, jamais exécuté.
  Code : prospera-fiscal-service#97, `dev` `eff2afe`. Annonce avant le code : #1068, `main` b65d15a (fiche
  D-565-1 → 10, ⚠ Contrats, ⚠ Communs — une migration en vol, Q-D-38). Plan §4, n° 17. **EPIC-032 fini.**
  - **Livré** (dossiers `coffre-secrets`, `connecteur-depot` et `depots` de D) : le coffre par redevable (portée,
    `?redevable=`, migration `migrate:portee-coffre-redevable`) ; le connecteur qui passe le redevable de la déclaration
    au coffre sans branche par nature et envoie son NIF (`REDEVABLE|identifiantFiscal`) ; l'ordre de 341 (C) transporté
    tel quel au parcours ; le motif de dispense au refus d'une déclaration non due ; la section du règlement du dossier
    de contrôle (342, 343 de C, annulés compris, sans dupliquer le triplet de 322), en commit à part ; une garde de D.
  - **Communs** : une migration (`src/migrate-portee-coffre-redevable.ts`, script dans `package.json`) et le contrat
    OpenAPI. Lus sans écriture : `RedevablesModule`, `ReglementModule` (C). Aucun fichier de C ; la garde FR-F47 de C
    verte sans modification. Aucune migration n'est plus en vol.
  - **← C : 350 — servie** (fiscal #98, `dev` `261217b`, paquet `72d2d6ed…56af`) : `suivi` déclaré au schéma ⇒
    « → C (suivi) » passée à « servie » ; MNV-565 rebasée dessus localement (`-verif`), sans conflit, sans push forcé.
    `CalculRemunerationService` (lu par `RapprochementSocialModule` de C) n'est pas touché par 565.
  - **Preuves** : Node 24 unitaires 294/295 suites, 4 552 tests ; e2e 17/17, 431 ; conformité 36/36, 240 ; mutations 20/20 ; pile `grp-d` saine avec Redis, migration jouée deux fois, porte 18/18 (deux redevables, l'ordre remis, la section du règlement) ; arbre de `dev` identique à l'arbre éprouvé (`32204c9`).
  - **Ce qui reste** :
    - Q-D-38 au PO (un verdict « doit déclarer » stocké avant le dépôt du dirigeant ? défaut : non) ;
    - la migration se joue une fois par environnement, après le déploiement (avant : le coffre de l'entreprise ne se lit
      plus, le dépôt reste assisté — jamais un dépôt sans mandat) ;
    - le relevé réel des écrans (dimana pour les déclarations, GUDEF pour la liasse) reste un geste de 1102.
  - **Suivante : STORY-1102** (geste de l'utilisateur : un cabinet pilote et ses accès).

- **Plan** : `PLAN-LOT-6-2026-11-23.md` §6 : **STORY-1065 → 1071** (le reste de la plage 1030 → 1079 de D), quatre stories
  d'assurance et trois de distributeur, au backend, les deux verticaux alternés : 1065 (la facture juste (3)), 1066
  (l'avoir), 1067 (la commande (3)), puis 1068 → 1071 (l'assurance : `sinistres` lit `provision.changed@1`,
  `sinistres.evaluation.arretee@1`, l'alerte bloquante, la mission d'expertise). Une sous-session neuve par story
  (`REGLES-DES-GROUPES.md` §1.2). **Dépôts** : ceux du distributeur (comme au lot 4), **plus `prospera-sinistres-service`
  et `prospera-assurance-service`** (D-L6-3 : repris de C, qui écrit sa passation avant 1068 ; la première story
  d'assurance de D la constate). **Même poste que B** (BFF de la console, recette, catalogue, auth, kyc, bilan, balance,
  dossier ; quatre stories sur sept avec une pile complète) : **même verrou Docker**. Avant le 04/12 : la passation à
  Dev A mise à jour (D-L3-6), par 1071 — **faite le 2026-11-24 ; le lot 6 de D est fini (7/7)**.
- **STORY-1065** ✅ 🚚 — la facture juste (3) : les mentions légales, le PDF figé, le lien public d'envoi
  (prospera-ventes-service#13, `dev` 3242844, ca44566, 5929438 ; annonce « ⚠ Contrats » #763 avant le code, manifeste
  `facturation` amendé, C7). Rituel (2026-11-24) : aucune demande neuve à D pour le distributeur dans les journaux de A,
  B et C (la passation de C, D-L6-3, vise 1068).
  - **Les mentions légales** (FR-44, liste de travail jusqu'à A-1) : `facturation_parametres` versionnés (`GET|PUT
    /api/v1/facturation/parametres`, droit neuf `facturation:parametres:modifier`, servi par B : STORY-979) — la fiche de
    l'émetteur saisie par le DAF faute de propriétaire (Q-D-12), quatorze codes de mention (toutes exigées par défaut),
    pénalités, escompte, durée du lien (7 j), conservation (10 ans) ; client et articles lus dans
    `facturation_clients_lus` et `facturation_articles_lus` (futures projections de `pdv` et `catalogue`, remplies par
    personne) ; **`MENTION_OBLIGATOIRE_MANQUANTE` jugée dans la transaction du numéro, aucun numéro consommé** ; mentions
    figées sur la facture (`mentions`, `parametresVersion`).
  - **Le PDF figé** (FR-46, AD-6) : pdfkit 0.19.1 épinglé, Liberation Sans embarquée (OFL, empreintes figées),
    déterministe (dates du document = émission) ; `pdf.etat` `EN_ATTENTE` → `PRODUIT` (`ECHEC` après cinq essais),
    produit après la réponse et par un balayage (2 s) ; octets dans `facturation_pdfs` (écriture majoritaire) avant
    `PRODUIT` ; empreinte vérifiée à chaque lecture (`PDF_ALTERE`) ; `GET …/factures/{id}/pdf`.
  - **Le lien public** (AD-33) : jeton de 128 bits haché, adresse rendue une fois, expiration figée, révocation ; `GET
    /api/v1/facturation/liens-publics/{jeton}` sans compte (statut « route publique » neuf dans l'invariant des routes),
    30 ouvertures par minute et par adresse, chaque ouverture tracée dans la piste.
  - Node 24 : 634 unitaires (63/63 suites), 24 e2e, 171 d'intégration (21 neufs) ; mutations 11/11 (pures) et 9/9
    (MongoDB réel). Pile `grp-d` : `docker compose up` sain, pilote 27/27 (texte du PDF servi lu par `pdfjs-dist`), rejoué
    sur les images reconstruites depuis `origin/dev` (`--no-cache`, volumes neufs).
  - Décisions D-1065-1 → 15 (fiche ; D-1065-15 : la version du manifeste `facturation` monte avec 1066) ; recette
    versionnée `scripts/recette/1065/` ; Q-D-12 au PO. **Verrou Docker tenu par B (1080) de 02:00 à 03:27 ; attendu par
    boucles bornées, pris à 03:27, une seule prise, rendu à 04:09** ; aucun conteneur, volume ni réseau `grp-d` ne reste.
  - **Suivante : STORY-1066** 🚚 (l'avoir, `ventes` : `AV-`, `AVOIR_SUPERIEUR_A_LA_FACTURE`, `facturation.avoir.emis@1`, son
    PDF « Avoir » ; **monter le manifeste `facturation` à la source**, D-1065-15).
- **STORY-1066** ✅ 🚚 — l'avoir (prospera-ventes-service#14, `dev` d9f4264, 2937af8, e9f77dd, adaa2bb ; annonce
  « ⚠ Contrats » #782 avant le code, `main` 24049e4 : **manifeste `facturation` 1.1.0 à la source**, C7 : +
  `facturation:avoir:valider` ; D-1065-15). Rituel (2026-11-24) : aucune demande neuve à D pour le distributeur dans les
  journaux de A, B et C (la réponse de B à 1065, D-979-7, est celle que D-1065-15 sert ici).
  - **L'avoir** (`POST /api/v1/facturation/factures/{factureId}/avoirs`, `facturation:avoir:emettre`) : `TOTAL`, `LIGNES`,
    `MONTANT`, motif de FR-48 ; jamais plus que le reste à créditer, ligne par ligne et taux par taux
    (`AVOIR_SUPERIEUR_A_LA_FACTURE`, jugé dans la transaction du numéro sur le crédit de la facture,
    `facturation_credits_des_factures` : aucun numéro consommé ; deux avoirs simultanés, un seul passe) ; la TVA d'un
    taux soldé est son reste exact (le cumul égale la facture au franc).
  - **La numérotation suivie** : série `avoirs`, `AV-AAAA-NNNNNN`, tête sur `facturation.serie.changed@1` (énumération de
    `serie` retirée, BACKWARD) ; suite reprenable de Sage (`PUT /numerotation/avoirs`, FR-217).
  - **Le fait** `facturation.avoir.emis@1` (neuf ; clé `<org>:<factureId>`, `cumulTtcMineur`, `soldeLaFacture`) ; **le PDF
    « Avoir »** figé (`facturation_pdfs_avoirs`) ; **la facture lue** gagne `statut` (`ANNULEE_PAR_AVOIR`) et `avoirs`, son
    document n'est pas modifié (AD-6).
  - **Le seuil du DAF** : `seuilValidationAvoirMineur` (500 000, facultatif au `PUT`, repris de la version lue), droit
    neuf `facturation:avoir:valider` (→ B), 403 `VALIDATION_DU_DAF_REQUISE` sans numéro.
  - Node 24 : 654 unitaires (64/64 suites), 24 e2e, 181 d'intégration (10 neufs) ; mutations 10/10 (pures) et 6/6
    (MongoDB réel) ; Karapace : avoir neuf, série BACKWARD (témoin INCOMPATIBLE). Pile `grp-d` : `docker compose up` sain,
    pilote 25/25 (texte du PDF lu par `pdfjs-dist`), rejoué sur les images reconstruites depuis `origin/dev`.
  - Décisions D-1066-1 → 14 (fiche) ; recette versionnée `scripts/recette/1066/` ; → B (le droit, la recopie du
    manifeste 1.1.0 à `24049e4`, le consommateur de `paiement`). **Verrou Docker libre ; pris à 09:20, rendu à 09:58, une seule
    prise** ; aucun conteneur, volume ni réseau `grp-d` ne reste.
  - **Suivante : STORY-1067** 🚚 (la commande (3) : modifier une commande transmise, `ventes` ; ordre de D-1062-12).
- **STORY-1067** ✅ 🚚 — la commande (3) : modifier une commande `BROUILLON`, `TRANSMISE` ou `VALIDEE` non commencée
  (prospera-ventes-service#15, `dev` cd5fc87, dab9b3e, f9f2d37, da44015, 52971b5 ; annonce « ⚠ Contrats » #792 avant le code,
  `main` 6f939fa ; aucun schéma ni manifeste ne change). **Dernière story du distributeur de ce lot.** Rituel
  (2026-11-24) : aucune demande neuve à D pour le distributeur ; B a servi les points (1) et (2) de la demande de 1066
  (voir « Réponses aux demandes reçues »). « Fini quand » fixé par la fiche (D-1067-1 : le plan ne le fixait pas).
  - **La modification** (`POST /api/v1/commande/commandes/{id}/modifications`, `commande:commande:saisir`) à la révision
    lue (`REVISION_PERIMEE`), par l'auteur ou le bureau (`commande:reseau:consulter`) ; une `VALIDEE` demande aussi
    `commande:commande:valider` (`ROLE_NON_AUTORISE`) ; lignes gardées au prix figé, neuves au prix de la grille ;
    `COMMANDE_NON_MODIFIABLE`, `VALIDATION_EN_COURS`, `COMMANDE_FACTUREE` (un avoir, 1066).
  - **L'historique** champ par champ (`commande_modifications`, `GET …/modifications`), en lecture seule ; piste
    `MODIFICATION`.
  - **Une `VALIDEE`** rejugée sur la différence (FR-33 : la commande non comptée deux fois), réservation remplacée en un
    seul appel au port `stock.remplacer` (AD-8 ; `STOCK_INSUFFISANT` : tout comme avant ; `RESERVATION_INDISPONIBLE` :
    la modification attend son rejeu, `MODIFICATION_EN_COURS` entre-temps), bons qui gardent leur numéro,
    `validee@1` et `chiffree@1` au rang neuf (`facturation` facture la commande modifiée) ; points de stock inchangés
    (`POINT_DE_STOCK_CHANGE`, D-1067-12).
  - **La fenêtre avec `facturation`** : la baisse d'engagement d'une facture attend une modification en cours ; la facture
    d'une commande modifiée après elle baisse l'engagement du TTC de la commande (`FACTURE_D_UNE_COMMANDE_MODIFIEE`).
  - Node 24 : 667 unitaires (65/65 suites), 24 e2e, 199 d'intégration (17/17 suites ; `commande-3.int-spec.ts` 16, 2 HTTP) ;
    mutations 11/11 (pures) et 12/12 (MongoDB réel). Pile `grp-d` : `docker compose up` sain, pilote 23/23, rejoué sur les
    images reconstruites depuis `origin/dev` (volumes neufs).
  - Décisions D-1067-1 → 16 (fiche ; D-1067-16 : ce qui reste) ; recette versionnée `scripts/recette/1067/`. **Verrou
    Docker libre au rituel (B l'avait rendu) ; pris à 10:33, une seule prise, rendu à 11:04** ; aucun conteneur, volume ni réseau
    `grp-d` ne reste.
  - **Suivante : STORY-1068** 🛡️ (assurance : `sinistres` lit `provision.changed@1` ; première story d'assurance de D :
    constater la passation de C, D-L6-3, et noter `prospera-liaison-assureur-service` resté à C).

- **STORY-1068** ✅ 🛡️ — `sinistres` lit `assurance.provision.changed@1` : le dossier montre la provision en vigueur
  (prospera-sinistres-service#29, `dev` 2a8f9f1, ddcf52a ; annonce « ⚠ Contrats » #796 avant le code, `main` 53f9e2a ;
  aucun schéma ni manifeste ne change ; `assurance` non touché). **Première story d'assurance de D** : passation de C
  constatée (« Passations » : sinistres `ea1a111`, assurance `8dc3285`, les SHA de C ; `prospera-liaison-assureur-service`
  reste à C). Rituel (2026-11-24) : aucune demande neuve à D dans les journaux de A, B et C. « Fini quand » fixé par la
  fiche (D-1068-1 : le plan ne le fixait pas).
  - **Le consommateur** `sinistres-service.provision` (topic créé avant l'abonnement, métadonnées à 10 s) ; un fait
    illisible ou hors contrat écarté entier ; **le read-model** `sinistres_provisions_en_vigueur` (plus haute séquence
    par dossier : rejeu, doublon, retard et course sans effet ; le dossier ne gagne ni version, ni piste, ni fait).
  - **La vue** : `provision` au dossier lu, `montants.provision` aux évaluations : `EN_VIGUEUR` (montant, devise,
    séquence, avant, motif, origine, date d'effet), `SANS_MOUVEMENT`, `NON_INSTALLE` (`assurance` voisin suivi, C4),
    `NON_LISIBLE` (hors DG, DT, RESP, GEST, AUD : annexe B, ligne 12). « En attente du `RESP` » n'est pas lu (D-1068-6).
  - Node 24 : 1328 unitaires (67 suites) sur MongoDB et Redis réels, 33 e2e, lint, build ; mutations 12/12 (Node 25) et
    4/4 (MongoDB réel). Pile `grp-d` (sinistres + assurance, même Kafka) : `docker compose up` sain, pilote 27/27
    (latence du premier mouvement 1,3 s), rejoué sur l'image reconstruite depuis `origin/dev`.
  - Décisions D-1068-1 → 11 (fiche ; D-1068-11 : ce qui reste) ; recette versionnée `scripts/recette/1068/`. **Verrou
    Docker libre au moment des preuves (B l'avait rendu après 1113) ; pris à 11:29, une seule prise, rendu à 11:48** ;
    aucun conteneur, volume ni réseau `grp-d` ne reste.
  - **Suivante : STORY-1069** 🛡️ (`sinistres.evaluation.arretee@1` publié, D-1013-9 ; `sinistres`).

- **STORY-1069** ✅ 🛡️ — `sinistres.evaluation.arretee@1` publié : l'arrêt de l'évaluation publie le fait au contrat, dans
  sa transaction (prospera-plateforme#38, `dev` 9560b44 ; prospera-sinistres-service#30, `dev` a2671c6, a5fae87 ; annonce
  « ⚠ Contrats » #800 avant le code, `main` 4aabfd2 ; aucun manifeste ne change : le fait était déjà en C5). Rituel
  (2026-11-24) : aucune demande neuve à D dans les journaux de A, B et C. « Fini quand » fixé par la fiche (D-1069-1 :
  le plan ne le fixait pas).
  - **Le schéma** (`contrats/assurance/sinistres/evaluation.arretee.schema.json`, fermé, Ajv strict) : `versionObjet` (la
    version du `dossier.changed@1` de la transaction), `rang`, `montant` au franc, `devise`, auteur et rôle, dates ;
    avec un décompte : tables et `franchiseRetenue`. Jamais le motif écrit, le décompte détaillé, la nature corporelle,
    la provision. Cinq champs classés au registre `classification-sante`.
  - **La publication** : à chaque arrêt accepté (premier ou correction, tout volet), dans le crochet `faits` de
    l'écriture : `dossier.changed` → `evaluation.arretee` → `provision.revisee` (1016) ; rien pour un refus ou un rejeu.
  - **Le consommateur** nommé par la spine (AD-16) : `liaison-assureur`, à C (envoi C-14) — demande d'information
    écrite (« Demandes aux autres groupes ») ; `expertises` n'en est pas (spine), à revoir avec 1071.
  - Node 24 : plateforme 121 + 29 tests, `tsc` ; sinistres lint 0, **1336 unitaires (67 suites) sur MongoDB et Redis
    réels** (8 délais de crochet de 5 s sous charge au premier passage, jamais sur 1069 : rejoués, verts ; piège 1069-1),
    33 e2e, build ; mutations 10/10 (Node 25) et 3/3 (MongoDB réel), mutation du registre rouge. Pile `grp-d`
    (sinistres + assurance + Karapace) : `docker compose up` sain, **pilote 28/28** (sujet neuf BACKWARD, témoins,
    garde `classification-sante` 0 refus, faits valides au schéma relu du registre, ordre de l'outbox, provision alignée
    à 558 000), rejoué sur l’image reconstruite depuis `origin/dev` (28/28).
  - Décisions D-1069-1 → 11 (fiche ; D-1069-11 : ce qui reste) ; recette versionnée `scripts/recette/1069/`. **Verrou
    Docker libre au rituel ; pris à 12:13, une seule prise, rendu à 13:09** ; aucun conteneur, volume ni réseau
    `grp-d` ne reste.
  - **Suivante : STORY-1070** 🛡️ (lever une alerte bloquante avec motif, D-1013-10 ; `sinistres`).

- **STORY-1070** ✅ 🛡️ — lever une alerte bloquante : le gestionnaire lève avec un motif l'alerte `BLOQUANT` du
  décompte, et l'évaluation s'arrête (prospera-sinistres-service#31, `dev` 6a0c28d ; #32, le banc MongoDB, `dev` 6002aac ; annonce « ⚠ Contrats » #803 avant le
  code, `main` 36d4acf ; aucun schéma de fait ni manifeste ne change). Rituel (2026-11-24) : aucune demande neuve à D
  dans les journaux de A, B et C. « Fini quand » fixé par la fiche (D-1070-1 : le plan ne le fixait pas).
  - **La levée** (`POST …/dossiers/{id}/instruction/levees`, GEST, GREC, RESP ; `EN_INSTRUCTION` ou `EVALUE`) : motif
    ≥ 10 caractères (`MOTIF_ECRIT`) ; seulement une alerte `BLOQUANT` présente au décompte du **dernier** enregistrement
    (`ALERTE_ABSENTE`), une fois par enregistrement (`ALERTE_DEJA_LEVEE`) ; hors fenêtre `LEVEE_IMPOSSIBLE`. Rangée dans
    `instruction.levees` (ajout seul), piste `LEVER_ALERTE`, `dossier.changed@1` seul.
  - **L'arrêt** : levée sur l'enregistrement en vigueur, l'alerte ne bloque plus ; l'évaluation copie `alertesLevees` ;
    un nouvel enregistrement qui garde l'alerte la rebloque (D-1070-3). **Lever, c'est évaluer** (partie `EVALUER`).
  - **La raison s'affiche** : `GET …/instruction` gagne `alertes` (et leur levée) et `levees`.
  - **Les délais de crochet de 1069 sont revenus** au rejeu sur `origin/dev` (7 échecs, après un premier passage vert) :
    cause mesurée (une base, six collections et leurs index créés puis supprimés **par test**, sérialisés dans `mongod`)
    et corrigée dans le banc (#32 : base créée une fois, collections vidées entre deux tests ; aucun délai relevé ;
    D-1070-10, piège 1070-1).
  - Node 24 : lint 0, **suite unitaire complète d'un trait 1366/1366 (68 suites) au délai de 5 s, 85 s** (168 s avant),
    34 e2e, build ; mutations 11/11 et 3/3 (MongoDB réel) ; rejoué sur l'export d'`origin/dev`.
  - Décisions D-1070-1 → 11 (fiche ; D-1070-11 : ce qui reste) ; recette versionnée `scripts/recette/1070/`. Pas de pile
    `grp-d` (D-1070-9). **Verrou Docker libre au rituel ; pris à 13:40, une seule prise, rendu à 14:34** ; aucun
    conteneur, volume ni réseau `grp-d` ne reste.
  - **Suivante : STORY-1071** 🛡️ (la mission d'expertise, FR-61 ; `sinistres` ; dernière du lot 6 : « Le lot 6 de D est
    fini » et la passation à Dev A, D-L3-6).

- **STORY-1071** ✅ 🛡️ — la mission d'expertise et sa machine unique (FR-61), et l'évaluation qui l'attend
  (prospera-plateforme#39, `dev` 2c96703 ; prospera-sinistres-service#33, `dev` 9c9a997, 1c7b49a, b327f18, 095e577 ;
  annonce « ⚠ Contrats » #809 avant le code, `main` 77bd6c4 ; aucun manifeste ne change). Rituel (2026-11-24) : une
  demande neuve de B à D (STORY-1103 : prévenir le cabinet d'un renvoi KYC), **placée en STORY-1072** (« Réponses aux
  demandes reçues ») ; rien d'autre pour D dans les journaux de A et C. « Fini quand » fixé par la fiche (D-1071-1 : le
  plan ne le fixait pas).
  - **La mission** (`expertises`, `src/modules/expertises/missions/`) : la machine en données
    (`machine-des-missions-2026.1.json` : treize états, treize actes, rôles, motifs, délais de rapport par domaine) ;
    `POST /api/v1/expertises/missions` (GEST, RESP ; `A_DESIGNER`) et `POST …/missions/{id}/actes` ; `GET …/missions` et
    `/{id}` (déjà déclarées). Désignation jugée par `exigerDesignable` (1014) après le rôle et le graphe ; l'expert qui a
    décliné n'est plus désignable (`EXPERT_NON_ELIGIBLE`) ; externe imposé (contre-expertise, contradictoire) ;
    `TRANSMISE` pour un externe ; actes de l'expert par son compte, ou « saisis pour le cabinet » sans compte ; rapport =
    `pieceId` + `versionPiece` (+ chiffrage) ; `COMPLEMENT_EXPERT_RECU` ; arbitrage RESP, DG, DT. Mission médicale non
    servie (D-1071-5).
  - **Le fait** `expertises.mission.changed@1` (schéma fermé, neuf champs classés ; ni domaine, ni texte, ni expert
    nommé), publié par l'outbox du service (code commun : `topics.ts` gagne `ExpertisesTopic`, l'invariant vérifie chaque
    topic au manifeste de son module).
  - **`sinistres`** : consommateur `sinistres-service.missions` ; mission rangée au dossier (commande du système, piste
    `MISSION_CHANGEE`) ; **`EXPERTISE_VALIDEE` devient une condition calculée** (elle n'était posée par personne : la
    transition 7 refusait tout dossier) — un dossier sans mission passe, une mission ouverte est nommée, à la transition
    et à l'arrêt ; **le chiffrage validé est le repère du montant arrêté** (D-1070-11 : motif s'il diffère,
    `chiffrageDExpertise` copié).
  - Node 24 : lint 0, **suite unitaire complète d'un trait 1437/1437 (73 suites) sur MongoDB et Redis réels, 140 s**, 37
    e2e, build ; mutations 22/22 (Node 25) et 5/5 (MongoDB réel) ; plateforme 657 tests (0 échec), `typecheck`. Pile
    `grp-d` (sinistres + Karapace) : `docker compose up` sain, **pilote 27/27** (mission lue en 0,3 s, arrêt refusé puis
    repéré sur le chiffrage, transition 7 sans constat, huit faits valides au schéma du registre).
    Rejoué sur l'export d'`origin/dev` (`095e577`, images `--no-cache`, volumes neufs) : lint 0, unitaires 1437/1437 d'un
    trait (73 s), 37 e2e, build 0, pilote 27/27.
  - Décisions D-1071-1 → 12 (fiche ; D-1071-12 : ce qui reste) ; recette versionnée `scripts/recette/1071/`. **Verrou
    Docker libre au rituel ; pris à 15:19, une seule prise, rendu à 15:46** ; aucun conteneur, volume ni réseau `grp-d`
    ne reste.
  - **Suivante** : aucune dans le lot 6. Hors du lot : **STORY-1072** (la demande de B : le cabinet prévenu par e-mail
    d'un renvoi KYC), placée ici, fiche à écrire juste avant de coder ; puis **STORY-1073** (la facture lit sa fiche
    légale chez `dossier-service` et ses comptes chez `paiement`, Q-D-12 répondue le 2026-11-24 ; dépend de B).

- **Le lot 6 de D est fini : 7 stories sur 7 (1065 → 1071), le 2026-11-24.** Trois de distributeur (1065 la facture
  juste (3), 1066 l'avoir, 1067 la commande (3)), quatre d'assurance (1068 → 1071) ; la passation à Dev A est mise à
  jour (« Passations », D-L3-6, avant le 04/12).
- **Le lot 6 de D est rouvert le 2026-11-24 (soir)** par l'amendement du plan (`PLAN-LOT-6-2026-11-23.md` §2 D-L6-5,
  §6) : consigne de l'utilisateur, les manques de l'Atelier, de la balance et du bilan entrent au lot 6, répartis par
  dépôt. **D prend `prospera-bilan-service`** (repris de B, passation demandée ci-dessous) et cinq stories :
  **STORY-1076** (les seuils de l'analyse financière) → **1077** (capitaux propres < ½ capital) → **1078** (les quatre
  contrôles d'intégrité, et la liasse rapprochée de sa balance par l'empreinte de 1022, C) → **1074** (la consolidation
  s'installe à part) → **1075** (les routes d'instance du bilan). **D'abord STORY-1072** (demande de B, 1103), le temps de
  la passation du bilan ; **STORY-1073** juste après 1076 : D y fait aussi les deux côtés producteurs
  (`dossier-service`, `paiement`), sur consigne de l'utilisateur du 24/11 (soir) : « gère tout cela dans la story 1073 sans attendre la livraison de B », après la passation de B limitée à
  1073. Les douze identifiants (1019 → 1023 de C, 1072 → 1078 de D)
  sont réservés au tracker ; la marque haute ne bouge pas. **Ordre de D mis à jour le 2026-11-25 (STORY-1118)** :
  1072 ✅ → 1076 ✅ → 1073 ✅ → 1077 ✅ → 1078 ✅ → 1118 ✅ (les amortissements rattachés aux postes) → 1079 ✅ (la garde
  de bilan dans l'essai, demande de B, Q-D-17) → **1074** → 1075.

- **STORY-1072** ✅ 📨 — le cabinet prévenu par e-mail du renvoi de son dossier KYC (demande de B, STORY-1103)
  (prospera-notification-service#92, `dev` 7a11331, 749b3cd ; prospera-expert-comptable#11, `dev` 4154038, b540904 ;
  annonce « ⚠ Contrats » #816 avant le code, `main` af601d7, et complément D-1072-12 #832 avant la fusion de #92, `main`
  a61893c). **`prospera-expert-comptable` porté par D le temps de la story** (Q-D-13, choix par défaut ; le dépôt garde
  « aucun titulaire »). Rituel (2026-11-24) : la demande de B (#805) est celle-ci ; rien d'autre pour D chez A et C ; B a
  écrit sa passation de `prospera-bilan-service` (« Passations » de B, dernier commit `7b53ff5`). « Fini quand » fixé par
  la fiche (D-1072-1).
  - **`notification`** : modèle système `kyc-dossier-renvoi-correction` (e-mail, `fr`/`en`), variables `texte` (recopié
    tel quel, D-1103-5) et **`lienEspace`** (pas `lien`, nom réservé aux secrets, D-1072-2) ; `CLES_MESSAGES_KYC` à
    quatre clés, seul `expert-comptable` le fait partir.
  - **`expert-comptable`** : le groupe `expert-comptable-kyc` lit aussi `kyc.correction.requested` (aiguillage par
    topic) ; enveloppe jugée par une fonction pure ; la file d'abord, le marqueur ensuite (D-1072-7) ; une demande par
    administrateur actif ; `ESPACE_KYC_URL` facultative (absente : pas d'e-mail du renvoi, D-1072-9) ; schéma de kyc
    copié à l'octet et confronté aux champs lus (D-1072-10).
  - **Relevé sur la pile et corrigé à la cause (D-1072-12)** : le premier administrateur recevait l'e-mail deux fois — le
    journal d'une remise déjà acceptée perdait sa transaction sur un conflit d'écriture transitoire avec la préparation
    du second envoi (même compteur de période), BullMQ rejouait la remise. Le journal rejoue désormais sa transaction
    (cinq essais) ; vaut pour tous les appelants de `notification`.
  - Preuves : expert-comptable 390 tests (Node 25, kafkajs), notification **288/288 suites, 4233 tests sous Node 24** ;
    mutations 18/18, 4/4 et 5/5. Pile `grp-d` (kyc d'`origin/dev`, notification, expert-comptable, Kafka, mailhog, faux
    JWKS) : **AC-5 de STORY-1103 vu dans mailhog, pilote 35/35** (renvoi par les vraies routes de kyc, deux e-mails mot
    pour mot 2,2 s après, rejeu muet, fait hors contrat écarté) ; arbres fusionnés identiques aux images testées.
  - Décisions D-1072-1 → 12 (fiche) ; recette versionnée `expert-comptable/scripts/recette/1072/`. **Verrou Docker : pris
    à 18:24 (image de kyc), rendu à 18:25 pendant les mutations ; repris à 18:38, rendu à 19:35 ; repris à 19:36, rendu à
    20:06** (un passage du pilote perdu : Kafka `unhealthy` sous la charge de la suite Node 24 lancée en même temps,
    piège 1072-2) ; aucun conteneur, volume ni réseau `grp-d` ne reste.
  - **Suivante : STORY-1076** (les seuils de l'analyse financière, `prospera-bilan-service` ; première story de bilan de
    D : constater la passation de B, `7b53ff5`, dans « Passations »).

- **STORY-1076** ✅ 📊 — les seuils de l'analyse financière, sourcés et versionnés dans le paquet : FE-141 reçoit ses
  verdicts (prospera-bilan-service#186, `dev` e4cee3e ; annonce « ⚠ Contrats » #835 avant le code, `main` cb0c2da).
  **Première story de bilan de D** : passation de B constatée au rituel (`origin/dev` = `7b53ff5`, aucune PR ouverte ;
  « Passations »). Rituel (2026-11-24) : rien d'autre pour D chez A, B et C (l'écart FE-141 du journal de A est cette
  story).
  - **La recherche des sources** (fiche) : aucune source citable dans `prospera-stories` (pack de 25 livres, référentiels,
    rapports, PRD : les « couverture 1,20, autonomie 33 % » du PRD sont des [ASSUMPTION]) ; une source publique
    officielle : **BCEAO, procédure révisée du dispositif des accords de classement des entreprises non financières (mars
    2020)**, quatre ratios de décision en codes de la liasse SYSCOHADA révisé. Trois ont **la même formule** qu'un
    indicateur publié : autonomie financière CP / DZ ≥ 20 % (`POIDS_CAPITAUX_PROPRES`), liquidité générale (BK + BT) /
    (DP + DT) ≥ 1, marge nette XI / XB positive. La quatrième (capacité de remboursement ≤ 4) divise par la **CAFG**,
    l'indicateur par l'EBE : non appliquée (D-1076-8).
  - **Livré** : le bloc `seuils` de `syscohada-revise@2.1`, `@2.2`, `@2.3` et `zone-franche-togo@1.0` (même bloc,
    `TOUS` secteurs, deux niveaux `RISQUE` / `BON`, source citée avec paragraphe, phrase et URL), **révision en place**
    (D-1076-2 : additif, liasse inchangée, prouvé bloc retiré) ; empreintes à jour ; les **seize autres** indicateurs
    restent sans repère (**Q-D-14**, défaut appliqué). Le contrat d'analyse ne change pas, son contenu si.
  - Preuves : Node 25, suite complète : 333 suites vertes sur 349, 11 973 tests verts (les 16 rouges connues : 13
    binding de Confluent, deux chemins Windows, `homogeneisation.regles` sous la charge — vert seul) ; spec neuve
    `analyse.seuils-livres` 22/22 (quatre paquets par le vrai chargeur, liasse saine « BON », fragile « RISQUE », seize
    sans repère) ; e2e `bilan-analyse` + `openapi-contract` 583/583 (dry-run réel : trois verdicts « BON ») ; **mutations
    9/9 tuées sur l'assertion** ; lint 0, build OK ; arbre fusionné identique au commit testé.
  - Décisions D-1076-1 → 8 (fiche) ; Q-D-14 au PO ; → C : recopie à l'octet des trois `syscohada-revise` dans
    `balance-service` (ticket). **Sans Docker** (aucun module, dépendance ni Dockerfile ne change ; précédent de B
    pour 483/065/1084) : verrou non pris (tenu par B, 1112, au moment de la story).
  - **Suivante : STORY-1073** (plan amendé, `main` a39f250 : ordre 1072 ✅ → 1076 ✅ → **1073** → 1077 → 1078 → 1074 →
    1075) — la facture lit sa fiche légale, D faisant aussi les côtés producteurs (`dossier-service`, `paiement`) ; B
    a écrit leur passation limitée à 1073 (journal de B, `main` dde8f19 : dossier `2bf9dbd`, paiement `4684d22`) : la
    sous-session de 1073 la constate. Puis STORY-1077 (capitaux propres < ½ capital, `bilan-service`).

- **STORY-1073** ✅ 🧾 — la facture lit sa fiche légale de ses deux sources, et D fait aussi les côtés producteurs
  (consigne de l'utilisateur, 24/11 soir) : prospera-dossier-service#58 (`dev` **4352ac3**), prospera-paiement-service#125
  (`dev` **e2be149**), prospera-ventes-service#16 (`dev` **bc0f85c**), prospera-plateforme#40 (`dev` **de8f0d3**, étiquette
  **`contrats-distributeur-v2`**) ; annonce « ⚠ Contrats » #845 avant le code (`main` bd9340e : manifestes `facturation`
  1.2.0 et `paiement` 1.1.0 à la source). **Passation de B constatée** au rituel (dossier `2bf9dbd`, paiement `4684d22`,
  aucune PR ouverte) ; **dossier et paiement rendus à B** (« Passations »). « Fini quand » fixé par la fiche (D-1073-1).
  - **`dossier-service`** : `DossierEtatV1` + neuf champs facultatifs (sigle, forme, NIF saisi, RCCM, CNSS, capital,
    adresse, téléphone, e-mail) **sur le seul dossier propre** ; un dossier client inchangé ; ni le régime fiscal (axes
    datés, D-1073-3). Le rejeu : `npm run republier:dossiers` (STORY-696) suffit (D-1073-10). **Un distributeur reçoit
    son dossier propre à sa naissance** : prouvé (test du service sur un vrai document, et sur la pile : organisation née
    par `identity.org.created`, dossier propre `AUTRE` projeté par `facturation` en 3,5 à 4,5 s).
  - **`paiement`** : `paiement.compte.changed@1` (sans tiret : convention de `paiement`), état imprimable d'un compte,
    **jamais un secret du coffre**, dans la transaction de la déclaration et de chaque vérification ; révision = rang de
    l'acte au journal chaîné du compte (`EcritureDArgent` passe l'entrée consignée à `publier`) ; schéma fermé au registre
    (BACKWARD). Le numéro complet ne s'imprime pas : **Q-D-15** au PO.
  - **`ventes` (`facturation`)** : groupe `ventes-service.emetteur` ; mentions tirées des deux projections, figées ; le DAF
    ne choisit plus que `comptesImprimes` et garde le régime fiscal (D-1073-4) ; `emetteur` facultatif au `PUT` ; forme
    `AUTRE` non imprimée ; PDF : sigle, contacts, CNSS, un compte par ligne ; manifeste `facturation` 1.2.0 ; catalogue des
    faits v2.
  - Preuves : Node 24 — dossier 116/116 suites (1896 tests), e2e 395 ; paiement 348/348 suites (4719 tests, 2 ignorés),
    Karapace 11/11 ; ventes 66/66 suites (708), intégration 18/18 suites (204, `fiche-legale.int-spec.ts` neuf), e2e
    24/24 ; plateforme 657 (0 échec), `tsc` ; lint et build partout. Mutations 7/7 (dossier), 7/7 (paiement), 13/13
    (ventes). **Pile `grp-d` (dossier, paiement, ventes, Kafka, Karapace) : pilote 29/29**, rejoué **29/29 sur les images
    reconstruites depuis `origin/dev`** (volumes neufs) : un dossier propre mis à jour par `PATCH /dossiers/{id}` et un
    compte déclaré par `POST /comptes-encaissement` apparaissent sur la facture émise et dans son PDF (texte lu par
    pdfjs) ; ni l'identifiant en clair ni la saisie du DAF.
  - Décisions D-1073-1 → 12 (fiche) ; Q-D-15 au PO ; → B (recopies des manifestes au catalogue, information sur le rejeu
    des comptes) ; recette versionnée `prospera-ventes-service/scripts/recette/1073/`. **Verrou Docker : tenu par B
    (1112) au rituel ; libre à 21:58, pris à 21:58, une seule prise, rendu le 25/11 à 00:31** — dont ≈ 1 h 50 perdues à une
    coupure du réseau pendant les `docker build` (piège 1073-1) ; aucun conteneur, volume ni réseau `grp-d` ne reste.
  - **Suivante : STORY-1077** (capitaux propres < ½ capital, `prospera-bilan-service` ; la forme juridique et le capital
    d'un dossier client ne sont pas publiés par `dossier-service` : D-1073-2, à demander à B ou lire par route).

- **STORY-1077** ✅ ⚖️ — l'alerte « capitaux propres < ½ capital » (AUSCGIE révisé 2014 : 371-373 SARL et SUARL, 664-669 SA
  et SAS par 853-3) et ses échéances légales, dans la réponse d'analyse (prospera-bilan-service#187, `dev` **9fed378** ;
  annonce « ⚠ Contrats » #853 avant le code, `main` 4222321, complément #859, `main` 9be68d5). Rituel (2026-11-25) :
  aucune demande neuve à D pour le bilan chez A et C ; chez B, le ticket `TICKET-BACKEND-modules-ouverts-dans-l-essai.md`
  (1116) nomme D pour la garde de bilan dans l'espace d'essai — **à placer par la session de groupe**, hors de cette story.
  « Fini quand » fixé par la fiche (D-1077-1).
  - **Les articles relus au texte officiel** (édition intégrale d'ohada.com, adoptée le 30/01/2014, JO OHADA du
    04/02/2014) : 140, 309, 334, 348, 371-373, 548, 664-669, 853-3. Écart relevé dans `controles-balance-ohada.json` : le
    renvoi de la SAS aux règles de la SA est l'article **853-3** (le référentiel disait « 853-1 et suivants ») ; SUARL →
    SARL (309, 334) et SAS → SA confirmés.
  - **La règle en données sourcées du paquet** (révision en place, D-1077-3, doctrine de D-1076-2) : marqueur
    `capitauxPropresStricts` (`CAPITAL` sur le capital, `COMPOSANTE` sur les sept autres postes des capitaux propres
    stricts ; ni subventions d'investissement ni provisions réglementées) et bloc `alerteCapitauxPropres` (fraction ½,
    approbation 6 mois, deux régimes, délais, citations verbatim, URL) dans `syscohada-revise@2.1`, `@2.2`, `@2.3` et
    `zone-franche-togo@1.0` ; garde de packaging `gardes-alerte-capitaux-propres.mjs` ; hors ajouts, chaque artefact
    identique à l'octet. SMT, SFD, CIMA : `NON_APPLICABLE`.
  - **L'alerte** (`alerteCapitauxPropres`, toujours présente) : colonne N, comparaison exacte en entiers (la moitié
    atteinte ne déclenche pas), lecture large publiée à côté (**Q-D-16**) ; trois échéances : approbation (clôture + 6
    mois), décision (approbation + 4 mois, datée par **`dateApprobation`** facultative, sinon « si approbation au terme
    légal »), régularisation (SARL : clôture + 2 ans ; SA : non datable, art. 665) ; `400 APPROBATION_AVANT_CLOTURE`.
  - **La forme juridique** projetée de `dossier.*` dans `dossiers_dossier` (D-1077-2 ; mal typée ⇒ `null`, message
    gardé) ; publiée aujourd'hui pour le seul dossier propre : un dossier client rend le constat chiffré **sans échéance**
    (`FORME_JURIDIQUE_INCONNUE`) jusqu'à la demande à B (reçue par B, à placer).
  - **Dette de preuve de 1076 soldée** : suite unitaire complète de `bilan-service` sous Node 24 sur `origin/dev` `e4cee3e` (étage `verification`, image depuis `git -c core.autocrlf=false archive`, sous le verrou) **349/349 suites, 12 212 tests verts (5 ignorés), 641 s** en `-w 4 --workerIdleMemoryLimit=700MB` ; aucun rouge, rien à corriger dans les paquets de 1076 (un premier passage à 8 workers avait saturé la VM : quatre workers tués, piège 1077-2).
  - Preuves de la story : Node 24, branche : **351/351 suites, 12 294 tests** ; Node 25 : 12 056 tests (15 suites rouges connues) ; specs neuves `alerte-capitaux-propres` (43 tests, dont `ajouterMois`, les quatre paquets, les bornes 499 999 / 500 000, les formes, les échéances) et garde de packaging (25 : 23 refus) ; e2e `bilan-analyse` + `openapi-contract` **591/591** (une alerte ATTEINTE d'une SA décrite exactement par le contrat) ; **mutations 22/22** ; lint 0, build OK ; arbre fusionné identique au commit testé. Sans `docker compose up` (aucun module, dépendance ni Dockerfile ne change).
  - Décisions D-1077-1 → 13 (fiche) ; Q-D-16 au PO ; → B (forme des dossiers clients) ; → C (recopie, ticket de 1076 mis
    à jour). **Verrou Docker : tenu par B (1116) de 00:31 à 01:42 ; attendu par boucles bornées, pris à 01:42, une seule prise, rendu à 02:51 (suites Node 24 de la dette et de la branche, conteneurs supprimés) ; aucun conteneur, volume ni réseau `grp-d` ne reste.**
  - **Suivante : STORY-1078** (les quatre contrôles d'intégrité de la liasse et le rapprochement par l'empreinte de
    1022, `prospera-bilan-service`).


- **STORY-1078** ✅ 🧮 — les quatre contrôles d'intégrité de la liasse dans la réponse d'analyse : FRNG = besoin de
  financement global + trésorerie nette, écarts de conversion éliminés (Note 34 du SYSCOHADA révisé), caisse créditrice,
  amortissements et dépréciations au-delà du brut (AUDCIF 45-47), perte de change latente sans provision (AUDCIF 54)
  (prospera-bilan-service#188, `dev` **d2c65c6** ; annonce « ⚠ Contrats » #865 avant le code, `main` d206f38). Rituel
  (2026-11-25) : aucune demande neuve à D chez A et C ; chez B, le ticket « modules ouverts dans l'essai » (point 3,
  bilan) — **placé en STORY-1079** (ci-dessous). **STORY-1022 (C) non livrée** : le rapprochement par l'empreinte de la
  balance est **reporté** (D-1078-10), la demande à C reste ouverte. « Fini quand » fixé par la fiche (D-1078-1).
  - **Les sources** : les livres du pack (11, 12) cités par `controles-balance-ohada.json` sont remplacés par les textes
    officiels relus le 25/11 — AUDCIF 2017 (art. 45-48, 54, 56, 57) et le Guide d'application du SYSCOHADA révisé
    (ohada.com : Note 34 p. 393, Bilan p. 329, caisse p. 46, amortissements p. 78, dépréciations p. 81, provisions
    p. 84-85, devises p. 207-210). La Note 34 dit le contrôle exact : « TRESORERIE NETTE (5) = (1) - (4) », écarts de
    conversion éliminés — sans quoi l'identité rougirait sur toute liasse saine portant un écart (prouvé : 30 000 sur la
    liasse témoin).
  - **Livré** : liste `controlesIntegrite` (quatre entrées, termes, comptes ou groupes en cause, message, sources du
    paquet) ; identité exacte en entiers, `INDETERMINE` (`BILAN_DESEQUILIBRE`) sur un bilan déséquilibré ; caisse
    compte par compte (racine `57`) ; amortissements **sur les soldes**, sept groupes `21`…`27` face à `281`…`284` et
    `291`…`297` (les tables de passage SYSCOHADA ne rattachent aucun compte `28`/`29` à un poste : relevé au code,
    D-1078-5) ; perte de change : `478` hors `4788` (couverture), provisions `194`, `499`, `599`, provision partielle non
    jugée (art. 56, 57). Bloc `controlesIntegrite` des quatre paquets SYSCOHADA révisé (révision en place, hors bloc
    chaque artefact identique à l'octet), garde de packaging `gardes-controles-integrite.mjs`. Des signaux : ni `valide`
    ni la liasse ne changent.
  - Preuves : Node 24, branche `8bebeb5` : **353/353 suites, 12 344 tests verts (5 ignorés), 722 s** (étage `verification`, `-w 4`) ; specs neuves `controles-integrite` 25/25, garde de packaging 21/21, service d'analyse 25/25 ; e2e `bilan-analyse` + `openapi-contract` **594/594** (trois `ANOMALIE` décrites exactement par le contrat) ; **mutations 22/22** ; lint 0, build OK ; paquets en LF, empreintes du registre ; arbre fusionné identique au commit testé. Sans `docker compose up` (aucun module, dépendance ni Dockerfile ne change).
  - **⛔ Constat vérifié, ticket ouvert (non corrigé ici)** : les tables de passage de `syscohada-revise@2.1`, `@2.2`, `@2.3`, `zone-franche-togo@1.0` et `smt-togo@1.0` ne rattachent **aucun** compte `28`/`29`/`39` (ni `49`/`59` hors `499`, `599`) — la règle `NET_ACTIF` du paquet les nomme, la table ne les câble pas. Cas chiffré (moteur réel) : matériel 1 000 000, amortissements 400 000, capital 800 000, caisse 200 000 ⇒ `AM` net 1 000 000, actif 1 200 000, passif 800 000, écart **400 000**, `EQUILIBRE_BILAN` et `COMPTES_NON_AFFECTES` bloquants ⇒ `valide: false` ; FRNG publié −200 000 au lieu de +200 000. Une surcharge `RACINE 2844 → BILAN_ACTIF|AM` le rétablit. Toute balance réelle amortie est touchée : `tickets/TICKET-BACKEND-bilan-amortissements-non-rattaches.md` (Must avant un client réel ; une story de `bilan-service` à placer).
  - Décisions D-1078-1 → 11 (fiche) ; → C (recopie, ticket de 1076 mis à jour ; 1022 : l'empreinte avec son algorithme
    et sa version). **Verrou Docker : pris à 03:54 (libre, aucun conteneur `grp-d`), une seule prise, rendu à 04:07 (image de vérification construite depuis l'archive, suite Node 24 ; conteneur et image supprimés) ; aucun conteneur, volume ni réseau `grp-d` ne reste.**
  - **Suivante : STORY-1079** (dans l'espace d'essai, la garde de bilan ne lit pas le KYC ; Q-D-17) — **ordre de D mis à
    jour : 1078 ✅ → 1079 → 1074 → 1075** ; **mis à jour le 2026-11-25 : 1078 ✅ → STORY-1118** (les amortissements rattachés aux postes, ticket `TICKET-BACKEND-bilan-amortissements-non-rattaches.md`, Must avant toute liasse réelle : toute entité qui amortit a aujourd'hui une liasse déséquilibrée) **→ 1079 → 1074 → 1075**.
- **STORY-1118** ✅ 📉 — les comptes d'amortissement et de dépréciation (28, 29, 39, 49 hors 499, 59 hors 599) rattachés
  au poste de leur actif : la liasse d'une entité qui amortit sort équilibrée et validable (prospera-bilan-service#189,
  `dev` **b6f2d49**, **5055933** ; annonce « ⚠ Contrats » #872 avant le code, `main` 651d4d6). Ticket
  `TICKET-BACKEND-bilan-amortissements-non-rattaches.md` (constat de D-1078-5) **corrigé**. Rituel (2026-11-25) : aucune
  demande neuve à D chez A, B et C. Identifiant réservé au tracker par la session de groupe (marque haute inchangée).
  - **La règle** : la subdivision « à l'image » (Guide d'application du SYSCOHADA révisé, p. 68 : « Le compte principal 28
    est subdivisé à l'image des comptes 21 à 24. Ses soldes créditeurs figureront à l'actif du Bilan, en soustraction » ;
    p. 81, p. 329 ; AUDCIF art. 47) : `28xy`/`29xy` au poste de `2xy`, `39x` à celui de `3x`, `49x` à `4x`, `59x` à `5x` ;
    490 → `BH`, 491 → `BI`, 492 → 497 → `BJ`, 498 → `BA`, 590 → `BQ`, 591 → `BR`, 592 → 594 → `BS` ; en-cours non
    subdivisés (2919, 2939, 2949) au résidu de leur rubrique ; SMT : `AC1`, `AC2`, `AC3`, `AC5`. `499` et `599` vérifiés :
    au passif, une fois. Dans les données des cinq paquets, jamais dans le moteur (P7) ; +117 comptes officiels aux plans.
  - **Révision en place, sciemment** (D-1118-5) : seules changent les liasses qui portent un solde sur ces comptes, toutes
    `valide: false` jusqu'ici (jamais figées ni déposées) ; une surcharge qui les rattachait l'emporte toujours. Les
    liasses figées restent figées (tampon complet, ancienne empreinte) ; les brouillons se recalculent. `MOTEUR_VERSION`
    inchangée.
  - **Garde de packaging** `gardes-nomenclature.mjs` (tout paquet bâti sur `plan-comptable-syscohada*`) : aucun compte de
    bilan de la nomenclature sans poste, chaque contrepartie à l'actif et au poste de son actif, 499/599 au passif ; les
    tables d'avant la rougissent.
  - Preuves : Node 24 **355/355 suites, 12 554 tests verts (5 ignorés), 883 s** ; e2e 3 486/3 488 (deux rouges **déjà sur
    `dev` d2c65c6**, constat ci-dessous) ; e2e liasse et analyse **776/776** ; spec neuve 196/196, garde 14/14 ;
    **mutations 18/18** ; lint 0. Cas du ticket : `AM` 1 000 000 / 400 000 / 600 000, équilibré, FRNG **+200 000**,
    identité `OK` ; `valide: true` sous `@2.2`, `@2.3`, SMT (sous `@2.1` et la zone franche, seul reste
    `CASCADE_SOUS_TOTAUX`, défaut connu de STORY-678). Tests mis à jour : fiche (« Preuves »).
  - **Constat (non corrigé ici)** : deux e2e de `bilan-service` sont rouges sur `dev` depuis avant 1118 —
    `ecoute-stable` (`instance-c13.e2e-spec.ts` importe `ecouterPourSupertest` sous l'alias `ecouter`, l'invariant cherche
    le texte `ecouterPourSupertest(app)`) et `bilan-dossier-portee-collaborateur` (25 contrôleurs gardés, 24 attendus).
    Vérifié dans une image de `dev` `d2c65c6`. À reprendre par une story de bilan de D (1079 peut les solder en commit
    séparé avant son code).
  - Décisions D-1118-1 → 10 (fiche) ; → C (recopie de **quatre** artefacts, `smt-togo-1.0.json` compris ; ticket de 1076
    mis à jour). **Verrou Docker : pris à 04:51 (libre), une seule prise, rendu à 05:14 ; aucun conteneur, volume, réseau
    ni image `grp-d` ne reste.**
  - **Suivante : STORY-1079** (dans l'espace d'essai, la garde de bilan ne lit pas le KYC ; Q-D-17) — **ordre de D : 1118 ✅
    → 1079 → 1074 → 1075**.
- **STORY-1079** 📌 placée le 2026-11-25 (par STORY-1078) — le point 3 du ticket de B
  `tickets/TICKET-BACKEND-modules-ouverts-dans-l-essai.md` (STORY-1116, D-1116-1) : dans l'espace d'essai, la garde de
  `bilan-service` (`requires-bilan-access`) ne lit pas le KYC, l'état publié décide seul. Dernier numéro de la plage
  1030 → 1079 de D ; Must de la démo du 15/01 ; fiche à écrire juste avant de coder ; choix par défaut en **Q-D-17**
  (décision d'architecture, AD-15). **Livrée ci-dessous.**
- **STORY-1079** ✅ 🧪 — dans l'espace d'essai, la garde de bilan ne lit pas le KYC : l'état publié décide seul
  (prospera-bilan-service#190, `dev` `7ed3335`, `2d186b9` ; annonce « ⚠ Contrats » #877 avant le code, `main` 36ccec7).
  Ticket `TICKET-BACKEND-modules-ouverts-dans-l-essai.md`, point 3 (bilan) **fait** ; Q-D-17 : choix par défaut
  appliqué, à confirmer. Rituel (2026-11-25) : aucune demande neuve à D chez A, B et C.
  - **Avant la story (commit séparé)** : les deux e2e rouges sur `dev` — `ecoute-stable` (alias `ecouter` de
    `instance-c13.e2e-spec.ts`, STORY-928) et `bilan-dossier-portee-collaborateur` (25ᵉ contrôleur niché de STORY-1083,
    `FinancementController`, compte resté à 24 ; la batterie reçoit `FinancementAccessGuard` à sa place d'`AppModule`) —
    causes dans `bilan-service`, corrigées sans délai relevé.
  - **Livré** : sur une instance `INSTANCE_ESPACE=ESSAI`, `@RequiresBilanAccess` saute le palier KYC sans lire le
    read-model ; e-mail vérifié, organisation du jeton et état publié (garde partagée) restent exigés, même ordre. Même
    règle pour `@RequiresFinancementAccess` (D-1079-4). Espace de l'instance par `EspaceDeLInstance` (STORY-928),
    fourni par `AppModule` ; dépendance facultative : seul un `EspaceDeLInstance` fait l'essai, absent ou `{}` ⇒ réel
    (fail-closed). Réel : rien ne change.
  - Preuves : Node 24 **357/357 suites, 12 578 tests verts (5 ignorés), 1 073 s** ; e2e **45/45 suites, 3 497/3 497** (les deux anciennes rouges comprises), 250 s ; specs neuves 16/16 et 9/9, e2e `bilan-access-espace` 8/8 ; **mutations
    12/12** ; pile `grp-d` (deux instances, essai et réel, mêmes faits Kafka, aucun KYC) : essai **200** (gate et liasses
    du dossier), réel **403 `KYC_NOT_APPROVED`** (y compris avec en-tête et paramètre « essai »), témoin réel 200 après
    `kyc.status.changed` `APPROVED`.
  - Décisions D-1079-1 → 6 (fiche). **→ B et → C** : la même règle dans `dossier-service` et `balance-service`
    (« Demandes aux autres groupes »). **Pour la recette (B)** : `INSTANCE_ESPACE=ESSAI` sur le bilan de l'essai.
    **Verrou Docker : pris à 07:14 (libre, aucun conteneur `grp-b`), une seule prise, rendu à 08:02 ; aucun
    conteneur, volume ni réseau `grp-d` ne reste.**
  - **Suivante : STORY-1074** (la consolidation s'installe à part) — **ordre de D : 1079 ✅ → 1074 → 1075**.
- **STORY-1074** ✅ 🧩 — la consolidation s'installe à part : sa garde propre et ses trois vérifications
  (prospera-bilan-service#191, `dev` `130f8a5`, `c0dc720` ; annonce « ⚠ Contrats » #883 avant le code, `main` bd83fda).
  Rituel (2026-11-25) : aucune demande neuve à D chez A, B et C. (Reprise après un gel de la première sous-session,
  constaté à 08:32 : rien n'était engagé.)
  - **Livré** : `ConsolidationAccessGuard`, garde globale opt-in (`@RequiresConsolidationAccess()` sur les douze
    contrôleurs), après la garde de bilan et avant la portée : une organisation qui a `bilan` sans `consolidation` reçoit
    **403 `CONSOLIDATION_NOT_ENTITLED`** sur chacune des 50 routes ; `LECTURE_SEULE` ⇒ `ABONNEMENT_EXPIRE` en
    écriture ; essai : KYC non lu (règle de 1079). L'état publié de `consolidation` projeté
    (`etats_publies_consolidation`, plan C13). `POST /api/v1/instance/consolidation/{org}/verifications/{code}` :
    `perimetre-arrete` (🟠), `ecritures-equilibrees` (🔴), `gate-consolidation` (🔴, chaîne réelle lue par
    `DiscoveryService`). Manifeste M45 copié à l'octet, **inchangé à la source** (aucune recopie au catalogue).
  - Preuves : Node 24 **362/363 suites, 12 648 tests** (la rouge : le compte de l'invariant de portée, corrigé en
    `c0dc720` et rejoué vert) ; e2e **45/45, 3 554** ; batterie de portée **550/550** (chaque route de consolidation
    refusée, route par route ; les 13 autres contrôleurs inchangés) ; **mutations 19/19** ; pile `grp-d` (réel et
    essai) : B et Q refusés `CONSOLIDATION_NOT_ENTITLED`, A et P 200, les trois vérifications par la route d'instance
    (ORANGE 1 → VERT, ROUGE 1 → VERT, VERT sur 50 routes).
  - Décisions D-1074-1 → 11 (fiche). Reste (fiche, « Ce qui reste ») : droits C7 `consolidation:*` (auth, B) ; autres
    routes d'instance de `consolidation` ; `consolidation` dans `INSTALLATION_SERVICES` de la recette (B).
    **Verrou Docker : pris à 08:51 (libre), une seule prise, rendu à 09:15 ; aucun conteneur, volume ni réseau `grp-d`.**
  - **Suivante : STORY-1075** (les routes d'instance `export`, `sante` et `migrer` du bilan) — **ordre de D : 1074 ✅ →
    1075 (la dernière)**.
- **STORY-1075** ✅ 🛰️ — les routes d'instance `export`, `sante` et `migrer` du bilan (prospera-bilan-service#192,
  `dev` `993b78f`, `4317dd2` ; annonce « ⚠ Contrats » #885 avant le code, `main` b2eadd0). Rituel (2026-11-25) : aucune
  demande neuve à D chez A, B et C. Aucun service ne les servait encore : pas de patron à copier ; contrat de la santé
  publié (`sante@1`), ceux de l'export et de `migrer` non (**Q-D-18 → 20**, défauts appliqués).
  - **Livré** (contrôleur `instance/bilan`, identité `MOTEUR` seule, deux espaces) : `GET …/{org}/export` (JSON, plan
    d'export qui couvre le plan d'effacement, objets au motif C13, Extended JSON relaxed ; matrice : `NON_INSTALLE` ou
    absent ⇒ 403 `BILAN_NOT_ENTITLED`, `SUSPENDU` ⇒ 200) ; `GET …/{org}/sante` (`sante@1` copié à l'octet : MongoDB et la
    sonde Kafka de `/health`) ; `POST /api/v1/instance/bilan/migrer` (`dossiers-d8`, idempotente ; orphelins ⇒ 409
    `MIGRATION_INCOMPLETE`). Utilisateur ⇒ 403 `IDENTITE_DE_SERVICE_REQUISE`.
  - Preuves : Node 24 **367/367 suites, 12 678 tests** ; e2e **45/45, 3 560** ; après le second commit, 42/42 suites
    ciblées et e2e 45/45 suites, 3 560/3 560 ; **mutations 19/19 + 6/6** ; pile `grp-d` (réel et essai) : export de A 200 (ses seuls
    documents, ni financement ni copie de voisin), B 403, `SUSPENDU` 200, `NON_INSTALLE` 403 ; santé OK puis DEGRADE
    Kafka arrêté ; `migrer` 409 puis 200 puis rejouée sans effet ; export → effacement → export 403 → import 422
    `OBJET_INCONNU` (l'aller-retour n'est pas possible pour bilan : aucun objet importable, D-928-5).
  - Décisions D-1075-1 → 13 (fiche). **Verrou Docker : pris à 09:46 (libre), tenu pendant la suite Node 24, les mutations et une première pile ; la sous-session coupée par une erreur réseau vers 11:15, le verrou rendu orphelin par la session principale ; repris à 13:06, pile rejouée sur les images de `d28630b`, rendu à 13:09 après `down -v` ; aucun conteneur, volume ni réseau `grp-d`.**
  - **Suivante** : aucune — **dernière story du lot 6 amendé de D**.

- **Le lot 6 amendé de D est fini, le 2026-11-25 : seize stories.** Le lot 6 (1065 → 1071, sept, fini le 24/11), puis
  l'amendement : **1072** (le cabinet prévenu d'un renvoi KYC), **1073** (la facture lit sa fiche légale, avec les deux
  côtés producteurs), **1076** (les seuils de l'analyse financière), **1077** (capitaux propres < ½ capital), **1078**
  (les quatre contrôles d'intégrité), **1118** (les amortissements rattachés aux postes), **1079** (la garde de bilan
  dans l'essai), **1074** (la consolidation s'installe à part), **1075** (les routes d'instance du bilan). La passation à
  Dev A est mise à jour (« Passations », D-L3-6, avant le 04/12).
- **À placer (en attente de la décision de l'utilisateur)** : `zone-franche-togo@1.0` garde le défaut de cascade des
  sous-totaux (STORY-678, corrigé en `@2.2` seulement) : une entité en zone franche n'a pas de liasse `valide: true`.
  Proposé : une story `zone-franche-togo@1.1` qui reprend la correction de `@2.2`.


### Lot 4 (ouvert le 2026-11-18)

- **Plan** : `PLAN-4-SESSIONS-LOT-4-2026-11-18.md` §4 : **STORY-1060 → 1064**, le distributeur au backend (cinq stories ;
  aucune pile prévue, §1.5 reste) ; une sous-session neuve par story (`REGLES-DES-GROUPES.md` §1.2). Même poste que B, qui
  tient ce lot aussi le backend du cabinet (dix stories, cinq avec pile) : même verrou Docker. **Lot 4 constaté au rituel
  de 1060** (le 2026-11-18) : aucune demande neuve à D dans les journaux de B et C ; celle de A (réponses de
  l'utilisateur à Q-D-1 → 10) est lue (« Réponses aux demandes reçues »).
- **STORY-1060** ✅ 🚚 — un calendrier propre à chaque organisation (prospera-plateforme#32, `dev` 8c61c48, étiquette
  **`calendrier-distributeur-v1`** ; prospera-terrain-service#4, `dev` fd5f4ee, d9b524f, 17bdba7 ; annonce « ⚠ Contrats »
  #681 avant le code, manifeste `terrain` amendé). **Q-D-9 renversée par l'utilisateur, appliquée.**
  - **La règle** (plateforme, `contrats/distributeur/src/calendrier.ts`, copiée à l'octet par `terrain`) : jours
    travaillés ; jours fériés `FIXE` (MM-JJ), `PAQUES` (décalage : lundi de Pâques, Ascension, Pentecôte) et `DATE` ;
    jour ouvré, n-ième jour ouvré (rang 0 = le jour même), jours ouvrés d'une période (pour FR-85). Défaut : lundi →
    samedi, dix jours fériés du Togo (Q-D-11).
  - **Le paramètre** : `terrain_parametres` (AD-12, patron de `commande_parametres`), `GET|PUT /api/v1/terrain/parametres`
    (droit propre `terrain:parametres:modifier`, « → B »), versions immuables, changement tracé.
  - **La résolution à l'import** : chaque plan de journée est daté par le calendrier de l'organisation, lu dans la
    transaction du lot, et garde `parametresVersion` (figé) ; `terrain_parametres` effacé par la route C13.
  - Node 24 : plateforme 634 tests (633 pass, 0 fail) ; `terrain` 348 unitaires, 29 e2e, 23 d'intégration sur MongoDB
    réel ; mutations 16/16 (règle) et 13/13 (`terrain`). Pile `grp-d` : `docker compose up` sain, **21/21** sur appels
    réels (deux organisations, deux calendriers, deux plans différents ; plan figé ; effacement ; témoin intact) ;
    rejouée sur les images reconstruites depuis `origin/dev` (`--no-cache`, volumes neufs) : 349 unitaires, 29 e2e, 23 d'intégration, pilote 21/21.
  - Décisions D-1060-1 → 11 (fiche) ; Q-D-11 au PO ; → B (le droit). **Verrou Docker pris à 12:57 sans attente (libre au rituel), une seule prise, rendu à 13:18** ; aucun conteneur, volume ni réseau `grp-d` ne reste.
  - **Suivante : STORY-1061** 🚚 (la facture juste (2), `ventes`).
- **STORY-1061** ✅ 🚚 — la facture juste (2) (prospera-ventes-service#10, `dev` 33bd0e7, 29b55a7, 88d50d6, e1d370c,
  68b293c ; annonce « ⚠ Contrats » #689 avant le code). **Q-D-10 répondue, appliquée.** Rituel : aucune demande neuve à D
  dans les journaux de A, B et C.
  - **La suite de Sage, une fois, avant la première facture** : `PUT /api/v1/facturation/numerotation/factures`
    (`facturation:numerotation:administrer`, le DAF ; corps = champs de l'objet de Reprise `facturation.suite-numerotation@1`) ;
    amorçage du compteur, suite, tête `facturation.serie.changed@1` et piste dans une transaction `majority` ; plancher dans
    l'ancre après l'acquittement ; `SUITE_INVALIDE`, `SUITE_DEJA_REPRISE`, `NUMEROTATION_DEJA_ENGAGEE` ;
    `GET /api/v1/facturation/numerotation`.
  - **Le format du numéro** (préfixe, année, séparateur, largeur), lu dans la transaction de l'émission : `FAC-2026-8821`
    ⇒ `FAC-2026-8822` ; `FAC-2026-0412` émise le 01/02/2027 ⇒ `FAC-2027-0413` ; sans suite, rien ne change.
  - **Le règlement lu chez `paiement`** : `paiement.creance.changed@1` projeté (`facturation_creances_lues`, groupe
    `ventes-service.reglements`) ; `reglement` (`INCONNU`, `EMISE`, `PARTIELLE`, `PAYEE`, `CLOTUREE`, en retard) sur chaque
    facture rendue ; la facture ne tient toujours aucun solde.
  - **Deux défauts trouvés par la preuve, corrigés** (D-1061-13) : deux classes `@Schema` `CreanceLue` (commande,
    facturation) sur la même connexion ; la plus haute révision perdue sous concurrence (clé dupliquée de l'upsert).
    Invariant neuf : un nom de modèle par service.
  - Node 24 : 569 unitaires (55/55 suites), 24 e2e, 123 d'intégration ; 19/19 mutations ; Karapace : les deux schémas
    relâchés compatibles BACKWARD (témoin : un motif changé est refusé). Pile `grp-d` : `docker compose up` sain, pilote
    22/22, rejoué sur les images reconstruites depuis `origin/dev` (`--no-cache`, volumes neufs).
  - Décisions D-1061-1 → 13 (fiche) ; recette versionnée `scripts/recette/1061/`. **Verrou Docker pris à 13:47 sans attente (libre au rituel), une seule prise, rendu à 15:07** ; aucun conteneur, volume ni réseau `grp-d` ne reste.
  - **Suivante : STORY-1062** 🚚 (la commande (2), `ventes`).
- **STORY-1062** ✅ 🚚 — la commande (2) (prospera-ventes-service#11, `dev` 339a1ad → f49f3a6 ; annonce « ⚠ Contrats »
  #698 avant le code, manifeste `facturation` amendé). Rituel : aucune demande neuve à D dans les journaux de A, B et C.
  - **Le défaut de D-1061-13** (décision du groupe) : prouvé **rouge** sur MongoDB réel au commit du test (339a1ad, avant
    la correction), puis corrigé dans `ProjectionDuCredit.plusHauteRevision` et `CommandesChiffrees.appliquer` comme
    1061 (clé dupliquée rejouée, la révision tenue décide) ; deux tests déterministes le gardent.
  - **`CMD-AAAA-NNNNNN`** tiré dans la transaction de la commande (série `commandes`, tête sur `commande.serie.changed`).
  - **La commande terrain** : canal `TERRAIN` ⇒ `TRANSMISE` ; `PRIX_CHANGE` à la transmission et à la validation,
    confirmé par `prixConfirmes.revision` ; `COMMANDE_PROBABLEMENT_DOUBLE` (paramètre `fenetreCommandeDoubleMinutes`).
  - **L'annulation** : `POST /commande/commandes/{id}/annulation` ; bons `ANNULE` qui gardent leur `BL-` ; engagement
    rendu ; réservations rendues (port `liberer`) ; `commande.commande.annulee@1` ; `facturation` refuse
    `COMMANDE_ANNULEE`.
  - Node 24 : 599 unitaires, 24 e2e, 150 d'intégration ; mutations 5/5 (pures) et 17/17 (MongoDB réel) ; Karapace
    BACKWARD. Pile `grp-d` : `docker compose up` sain, pilote 24/24, rejoué sur les images reconstruites depuis
    `origin/dev` (`--no-cache`, volumes neufs).
  - Décisions D-1062-1 → 13 (fiche) ; recette versionnée `scripts/recette/1062/`. **Verrou Docker pris à 20:39 sans
    attente (libre au rituel), une seule prise, rendu à 21:43** ; aucun conteneur, volume ni réseau `grp-d` ne reste.
  - **Suivante : STORY-1063** 🚚 (les référentiels du distributeur côté réseau, `reseau`).
- **STORY-1063** ✅ 🚚 — les référentiels du distributeur côté réseau : le gabarit à zones à plat, les zones et les lieux
  rattachés du jeu « Grossiste du Golfe » (reseau-service#16, `dev` 25de958, c11d990, 4b55ac1 ; prospera-plateforme#36,
  `dev` 26977ca, étiquette **`jeu-grossiste-golfe-v1.1`** ; annonce « ⚠ Contrats » #712 avant le code). Rituel : aucune
  demande neuve à D dans les journaux de A, B et C (l'information de B sur 976, D-976-7, est lue).
  - **Le gabarit** (FR-180) : une donnée de la part du jeu (`hierarchie` : un niveau, libellé « Zone »), appliquée par la
    règle de `PUT /hierarchie/configuration` ; sous lui, une zone sous une zone est refusée `PROFONDEUR_MAX_ATTEINTE`, par
    la route **et par la Reprise** ; un réseau déjà plus profond refuse le gabarit.
  - **Les zones** par le moteur des zones, **sous l'identifiant du jeu** (celui que `commande` et `terrain` portent en
    `noeudId`) : la portée de `reseau` cadre désormais les points de vente du jeu chez `commande`, sans traduction.
  - **Les lieux rattachés** en nombre : chaque point de vente et chaque point de stock (Lomé Port ; Kara dans la taille de
    la démo), sous les identifiants de `commande` ; la résolution et la couverture les lisent ; le client comptoir ne l'est
    pas (FR-241). Rejouer ne double rien ; un lieu rattaché ailleurs voit l'ancien rattachement terminé.
  - **Les routes C13 de `reseau`** (import, effacement de fin d'essai), en essai seulement (`KAFKA_ESPACE=ESSAI`) ; le socle
    C13 copié de `ventes` (Ajv 8 : seul écart) ; un invariant rougit sur toute collection oubliée par le plan.
  - Node 24 : 50/50 suites unitaires (523 tests), e2e 17/17, intégration 16/16 suites (177 tests, 22 neufs) ; plateforme
    647 tests (646 pass, 0 fail), générateur 31/31, `jeu:verifier` 3/3 ; mutations 12/12 (`reseau`) et 6/6 (générateur).
    Pile `grp-d` : `docker compose up` sain, pilote 11/11 (essai) et 2/2 (réel), rejoué sur les images reconstruites
    depuis `origin/dev` (`--no-cache`, volumes neufs).
  - Décisions D-1063-1 → 12 (fiche) ; recette versionnée `scripts/recette/1063/` ; → B (information : `INSTALLATION_SERVICES`
    nommera `reseau` au passage à `v1.1`). **Verrou Docker pris à 22:10 sans attente (libéré par B au rituel), une seule
    prise, rendu à 22:55** ; aucun conteneur, volume ni réseau `grp-d` ne reste.
  - **Suivante : STORY-1064** 🚚 (les comptes du bureau dans le jeu « Grossiste du Golfe », plateforme et `ventes` ; le jeu
    est désormais en 1.1.0 : la version suivante sera 1.2.0, ses empreintes à refiger dans `generer.test.mjs`).
- **STORY-1064** ✅ 🚚 — les comptes du bureau dans le jeu « Grossiste du Golfe » (prospera-plateforme#37, `dev`
  50c12a6, étiquette **`jeu-grossiste-golfe-v1.2`** ; prospera-ventes-service#12, `dev` edb3f8f ; annonce « ⚠ Contrats »
  #715 avant le code). Rituel : aucune demande neuve à D dans les journaux de A, B et C (la réponse de l'utilisateur sur
  D-972-9, relayée par A, est celle que cette story sert).
  - **Le fichier des comptes** (`comptes.json`, dans chaque taille : 8, 16, 44 comptes) : le bureau (`compte` :
    `AKOSSIWA` Akossiwa ATTISSO `DIST_COMPTABLE`, `MENSAH` Mensah KPOGO `DIST_RECOUVREMENT`, `YAWA` Yawa AMEDOME
    `DIST_SUPERVISEUR`, `AYITE` Ayité GBADOE `DIST_DG`), puis un compte par agent (`commercial`, `COM-nn`, prénom et nom de
    `terrain`, `DIST_COMMERCIAL` | `DIST_FREELANCE` | `DIST_PROSPECTION`) ; chaque compte est **exactement** le corps de la
    pose d'auth (`{ objet, cle, prenom, nom, roleMetier }`).
  - **Hors des parts, pas encore déclaré** : `jeu-demonstration@1` est fermé, `comptes` est à B (D-1064-4) ; `jeu.json`
    1.2.0 en porte le nombre (`generateur.parametres.comptes`). Les neuf fichiers de données de 1.1.0 inchangés à l'octet.
  - **Une identité** : le compte d'un agent est son commercial de `terrain` (`identifiantDuJeu(org, 'commercial',
    COM-nn)`), dans une zone de `reseau` ; vecteurs figés dans le générateur et dans `ventes` (Kodjo
    `c6e2275ff50ddb28e5cf12c2`, celui d'auth).
  - Node 24 : plateforme `typecheck`, `npm test` **647 tests (646 pass, 1 sauté, 0 fail)**, `generer.test.mjs` **48/48**, `jeu:verifier` 3/3 ; `ventes`
    unitaires **58/58 suites, 602 tests** ; mutations 11/11 (générateur) et 3/3 (règle). Aucune pile (rien qui démarre ne change).
  - Décisions D-1064-1 → 9 (fiche) ; → B (`comptes` dans `jeu-demonstration@1`, la pose par le catalogue). **Verrou
    Docker attendu de 23:20 (B, 975) à 23:27, une seule prise, rendu à 23:32** ; aucun conteneur, volume ni
    réseau `grp-d` ne reste.
- **Le lot 4 de D est fini : 5 stories sur 5 (1060 → 1064)**, le 2026-11-18. Passation à Dev A mise à jour (« Passations »,
  « Ce qui reste », dans l'ordre conseillé). Aucune story de D n'est réservée au-delà ; la suivante viendra du plan
  suivant.

### Lot 3 (ouvert le 2026-11-17)

- **Plan** : `PLAN-4-SESSIONS-LOT-3-2026-11-17.md` §4 : **STORY-1045 → 1059**, distributeur 🚚 et assurance 🛡 en
  alternance ; une sous-session neuve par story (`REGLES-DES-GROUPES.md` §1.2). Même poste que B, même verrou Docker.
- **STORY-1045** ✅ — `vocabulaires/` et `contrats/distributeur/` dans la plateforme (PR prospera-plateforme#21, `dev`
  baa38dd ; étiquettes `vocabulaires-v1` et `contrats-distributeur-v1`). **Solde D-1042-3.** Aucun fichier de B
  touché : le `test` et le `typecheck` racines lisaient déjà ces dossiers (STORY-941).
- **STORY-1046** ✅ 🛡 — la compagnie de démonstration (PR prospera-assureur-fictif#3, `dev` 626b93e et e265b0a ;
  PR prospera-plateforme#23, `dev` a938c38, étiquette `jeu-assurance-v1`). Le jeu de l'assurance au format
  `jeu-demonstration@1` : `assurance-compagnie-demo` (205 915 enregistrements, produit par `npm run jeu:ecrire`, non
  versionné) et `assurance-compagnie-demo-reduite` (5 180, dans `prospera-plateforme/jeux-demonstration/`) ;
  `jeu:verifier` conforme pour les deux (Node 24). Routes C13 d'import et d'effacement du LC fictif, sous l'identité
  `MOTEUR` seule ; effacement idempotent. Pile `grp-d` : jeu complet importé en 136 s, puis effacé.
  **Passation de `prospera-assureur-fictif` constatée** (voir « Passations »).
- **STORY-1047** ✅ 🚚 — la bibliothèque d'encours (PR prospera-plateforme#24, `dev` b061cec, étiquette
  `encours-v1`). Une seule règle (AD-9, FR-52) : `encours = créances ouvertes + engagement non facturé − crédit du
  tiers`, par `(tiers, périmètre)`, en deux lectures (certain, qui juge ; affiché, déclarés en moins) ; même résultat
  pour la même entrée (720 ordres d'arrivée prouvés) ; `ABSENTE` dite ; plafond jugé strictement. 38 tests, 10 vecteurs
  d'or, 16/16 mutations ; Node 24 : typecheck racine vert, `npm test` racine 550 pass, 0 fail. Contrat `encours@1`
  **annoncé avant la fusion du code** (prospera-stories #589). Aucun fichier de B touché. Décisions D-1047-1 → 12
  (fiche) ; Q-D-4 au PO. Verrou Docker attendu ~44 min (B, STORY-957), puis pris et rendu.
- **STORY-1048** ✅ 🛡 — le LC fictif refuse l'espace réel (PR prospera-assureur-fictif#4, `dev` 4f4aa89 ; annonce
  « ⚠ Contrats » #597 avant le code). L'espace de l'instance fait foi (`INSTANCE_ESPACE`, STORY-934) : `ESSAI` démarre,
  `REEL` ou toute autre valeur refusent même avec `FICTIF_ESPACE=essai`, qui seule démarre comme avant (piles de C).
  Refus avant le chargement des modules : une ligne `ASSUREUR_FICTIF_INTERDIT` (motif nommé), sortie 78. **Défaut
  corrigé** : la remise à zéro laissait relire la sortie de Prospera (anciennes clôtures rejouées, déclarations
  renumérotées) ; elle l'écarte et efface l'entrée. La partie des quatre scénarios `SIN-2026` rejouée après la remise à
  zéro rend les mêmes réponses, par fichiers et par l'API (pile `grp-d`, témoin d'`origin/dev`, rejouée depuis `dev`).
  Node 24 : 419 unitaires + 23 e2e ; 10/10 mutations. Décisions D-1048-1 → 7 (fiche). Verrou Docker pris sans attente,
  rendu.
- **STORY-1049** ✅ 🚚 — les garde-fous de la commande (PR prospera-ventes-service#3, `dev` c8f5fd2 ; annonce
  « ⚠ Contrats » #605 avant le code). **Premier consommateur d'`encours-v1`** : `src/socle/encours/` copié à l'octet
  (empreintes figées par un test, dix vecteurs d'or rejoués). Paramètres de `commande` versionnés par organisation
  (`commande_parametres`, AD-12), l'acte garde sa `parametresVersion` ; plafond jugé sur l'encours certain sous verrou
  par tiers (AD-9) ; échec fermé tant que la Créance n'est pas branchée (`ENCOURS_NON_INSTALLE`) ; squelette de la saga
  (AD-34 : transaction locale, puis `stock` par ligne de bon, reprise sans double réservation). Node 24 : 339
  unitaires, 11 e2e, 32 d'intégration sur MongoDB réel ; 12/12 mutations. Pile `grp-d` (puis rejouée depuis `dev`) :
  `PLAFOND_CREDIT_DEPASSE` sur appel réel, l'acte relu garde sa version 1 après le passage à la version 2. Décisions
  D-1049-1 → 11 (fiche). Verrou Docker pris sans attente (B l'avait rendu), rendu.
- **STORY-1050** ✅ 🚚 — les dettes de `reseau-service` (PR reseau-service#13, `dev` a3d2f59 ; PR #14, `dev` 49c4d01 ;
  annonce « ⚠ Contrats » #613 avant le code). **Soldées : D-1030-2, D-1032-2, D-1034-5.** La garde lit l'état publié
  seul (`etat-publie.changed.<espace>@1`, `garde-etat-publie-v1` copiée à l'octet) ; les droits viennent de
  `GET /moi/droits` (`droits ∪ droitsHorsJeton`, cache 60 s, 503 `DROITS_INDISPONIBLES`) ; la table rôle → droits est
  retirée ; `reseau.commercial.changed@1` est republié quand seul l'état du compte change, dans la transaction du fait
  `identity.*`. Node 24 : 463 unitaires, 17 e2e, 118 d'intégration sur MongoDB réel ; 17/17 mutations. Pile `grp-d`
  (rejouée depuis `dev`, témoin d'`origin/dev`) : refus sur appels réels, droits lus de `/moi/droits`, trois faits du
  commercial lus sur Kafka. Décisions D-1050-1 → 10 (fiche). Verrou Docker pris sans attente (B l'avait rendu), rendu.
  ⚠️ En réel, les routes de `reseau` qui exigent un droit répondent 403 jusqu'à B-960 (« → B »).
- **STORY-1051** ✅ 🛡 — prévenir l'assuré (1) (PR prospera-notification-service#90, `dev` 7d4b24d, cdbcd8a, b3d4388 ;
  annonce « ⚠ Contrats » #620 avant le code). **Premier travail de D dans `notification`** (passation de B constatée).
  Neuf modèles système de l'assurance (`assurance-*`, SMS et e-mail, `fr`/`en`, variables `reference` et
  `numeroOfficiel` seules). Le test des interdits parcourt les 36 textes et rougit sur une variable de santé (registre
  `classification-sante` copié à l'octet), un montant d'indemnité ou « fraude », casse et accents comprises ; une
  surcharge fautive est refusée `CONTENU_INTERDIT_A_L_ASSURE`. Déclenchement par `sinistres.dossier.changed@1` (matrice
  fermée, jamais la fraude), destinataire enregistré par `sinistres-service` (route de service ; sans lui
  `CANAL_ABSENT`). Relances de pièces : file BullMQ, J+5 de la demande puis J+5 de la relance envoyée, trois au plus,
  horloge de référence, identifiants déterministes. Node 24 : 281/281 suites unitaires, intégration Mongo+Redis 9/9,
  15/15 mutations ; e2e : 4 suites rouges **héritées** (identiques sur `dev` avant 1051, voir « Pièges »). Pile `grp-d`
  (rejouée depuis `dev`) : `/health` 200, deux messages sans interdit, relance trop tôt replacée, puis envoyée à J+5
  avec la suivante à J+10. Décisions D-1051-1 → 11 (fiche). Verrou Docker attendu ~1 min (B, STORY-961), rendu.
- **STORY-1052** ✅ 🚚 — les séries hébergées (PR prospera-plateforme#27, `dev` bb6d96c → 1fe8c5e, étiquette
  **`series-v1.1`** ; PR prospera-ventes-service#4, `dev` 32d8b5f, 4782467, dbe3fa6, e4a27c7 ; annonce « ⚠ Contrats »
  #632 avant le code). `series-v1.1` (compatible ; `series-v1` ne bouge pas) : écriture `majority` + `j`, lecture
  `linearizable` ; **ancre en écriture anticipée** hors de la base qu'on restaure (chaque numéro réservé avant d'être
  rendu, confirmé après l'acquittement) ; une base derrière l'ancre a été restaurée : relève au maximum connu, nouvelle
  époque, **trou déclaré** (série, piste d'audit, `SERIE_DERIVE` au journal), jamais comblé ni réémis — à l'émission
  et au démarrage. `ventes` : `NumerotationDesSeries` (émission dans une transaction `majority` avec sa pièce), jeu de
  répliques exigé au démarrage, `GET /api/v1/commande/series`, `docker-compose.heberge.yml` (trois membres porteurs,
  ancre à part). Node 24 : plateforme 574 pass / 0 fail, 12/12 mutations ; ventes 348 unitaires, 11 e2e, 44
  d'intégration sur MongoDB réel, 11/11 mutations. **Pile `grp-d` réelle** (rejouée depuis `dev`) : `mongodump`,
  émissions, `mongorestore --drop` service en marche puis service arrêté : **56 numéros rendus, 56 distincts, aucun
  réémis**, trous 21 → 35 et 41 → 45 déclarés et tracés ; un membre sur trois arrêté : émissions continues ; sans
  majorité : aucun numéro rendu. Décisions D-1052-1 → 14 (fiche). Verrou Docker pris sans attente (B l'avait rendu),
  rendu.
- **STORY-1053** ✅ 🚚 — les 15 rôles appliqués par le serveur, dans les cinq services (PR prospera-plateforme#28,
  `dev` e3727f8, étiquette **`acces-distributeur-v1`** ; ventes #5, `dev` 9e626fa ; terrain #2, `dev` 5b701a8 ;
  recouvrement #2, `dev` 2879924 ; pilotage #2, `dev` faa553a ; croissance #2, `dev` a035e61 ; annonce « ⚠ Contrats »
  #638 avant le code). La règle est une bibliothèque de D dans `contrats/distributeur/src/acces.ts` (dossier déjà lu
  par les scripts racines : **aucun fichier de B touché**), copiée à l'octet dans `src/socle/acces/`, dossier
  identique dans les cinq services. Chaque route d'un module exige un droit de la table d'accès, lu de
  `GET /moi/droits` (`droits ∪ droitsHorsJeton`, cache 60 s, `dv`, `identity.droits.changed@1`) : 403
  `DROIT_INSUFFISANT`, 503 `DROITS_INDISPONIBLES` ; `AUTH_SERVICE_URL` requise. Les cinq services projettent
  `reseau.portee.changed@1` (`socle_portees_reseau`, plus haute révision, échec fermé) et passent
  `conformite-portee-reseau-v1` sur MongoDB réel ; **inscrits au registre de `reseau`** pour leurs treize modules (sur
  la pile). `commande` lit et écrit ses actes dans la portée (`GET /commande/validations`, 404 hors lecture,
  `HORS_PORTEE`), et la marge est **absente** sans `catalogue:marge:consulter`. Paramètres : droit neuf
  `commande:parametres:modifier` (D-1053-7, **→ B**, Q-D-5). Node 24 : tout vert dans les cinq ; mutations 16/16
  (bibliothèque) et 14/14 (`ventes`). Pile `grp-d` (rejouée depuis `dev`, droits dérivés de la table d'auth) : 34/34
  appels conformes ; témoin d'`origin/dev` : `TENANT_ADMIN` sans rôle ouvrait tout. Décisions D-1053-1 → 12 (fiche).
  Verrou Docker pris à 11:05 sans attente (B l'avait rendu), rendu.
- **STORY-1054** ✅ 🛡 — prévenir l'assuré (2) (PR prospera-notification-service#91, `dev` d9de737, e0a50c0 ; annonce
  « ⚠ Contrats » #647 avant le code). **L'accusé de réception est l'accusé de transmission rendu au dossier**
  (D-1054-1 : les accusés que l'assuré reçoit, FR-36 et FR-48, partent depuis 1051) : `GET
  …/service/assurance/dossiers/{id}/messages` rend, par message, la voie, l'état (`EN_COURS`, `TRANSMIS`, `REMIS`, `LU`,
  `NON_REMIS`, `EN_CLOCHE`) et ses dates, jamais l'adresse. **Repli dans la cloche de l'assuré** (boîte du dossier
  tenue par `notification`) : consentement absent ou retiré, pas de destinataire, canal refusé, envoi en échec sans
  maillon restant (signalé par l'`Envoi` via `FinsDeChaine`, à la remise et à l'accusé « échoué ») ; texte SMS passé
  au contrôle des interdits de 1051 ; un dépôt par message. **Consentements par finalité** : `SUIVI_DU_SINISTRE`
  (obligatoire, sans décision possible) et `INFORMATION_DU_DOSSIER` (facultative, le numéro officiel, échec fermé),
  en ajout seul, tracés (qui, quand, version du texte, appelant). Une relance déposée compte comme donnée. Node 24 :
  287/287 suites unitaires ; e2e : les 4 suites rouges héritées identiques au témoin ; intégration Mongo+Redis 15/15 ;
  18/18 mutations. Pile `grp-d` (rejouée depuis `dev`) : `/health` 200, accusé `TRANSMIS`, numéro officiel en cloche
  sans accord et après retrait, SMS en échec déposé `ECHEC_DU_CANAL`, rejeu sans envoi ni dépôt de plus. Décisions
  D-1054-1 → 12 (fiche) ; Q-D-6 au PO ; → C. Verrou Docker pris à 12:38 sans attente, rendu à 13:35.
- **STORY-1055** ✅ 🚚 — l'import réseau par la Reprise (reseau-service#15, `dev` c62f586, 25d236c, 2d3db2a,
  d31f744 ; prospera-plateforme#29, `dev` a458b26, étiquette **`objets-reseau-v1`** ; annonce « ⚠ Contrats » #650 avant
  le code). **Solde D-1041-3.**
  - `reseau` reçoit `reseau.zone@1.0` (zones et hiérarchie par `parent`) et `reseau.commercial@1.0` (la personne à
    inviter, sa zone courante datée), par `kit-cible` 1.0.1 copié à l'octet. Ni agence, ni portée, ni responsable.
  - Routes `reprise/reseau/{org}/objets|controles/{objet}`. Jetons de service `REPRISE`, `CONNECTEURS` et `MOTEUR`,
    admis là seulement ; la garde est celle du kit (état publié, matrice).
  - **Un seul moteur des zones** pour l'import par fichier de 1041 et la Reprise : mêmes règles, mêmes codes, même
    écriture ; portées republiées une fois par transaction ; zone `HISTORIQUE` fermée en fin de transaction.
  - Node 24 : 502 unitaires, 17 e2e, 155 d'intégration sur MongoDB réel ; plateforme 615 pass, 0 fail.
  - **La suite de conformité du kit, telle que publiée : 16/16** (6 cas sans objet, nommés) ; 15/15 mutations.
  - Pile `grp-d`, rejouée depuis `dev` : `SIMULER` n'écrit rien ; un lot fautif est refusé nommé (422) sans trace ;
    `APPLIQUER` importe tout ; un second `APPLIQUER` est identique à l'octet ; le témoin reste intact ; les faits sont
    lus sur Kafka.
  - Décisions D-1055-1 → 13 (fiche) ; → B pour information (D6, la chaîne).
  - **Verrou Docker attendu 69 min** (B, STORY-965, de 13:47 à 14:56), puis pris et rendu à 15:21.
- **STORY-1056** ✅ 🚚 — la commande (1) (PR prospera-ventes-service#6, `dev` 10b8ba5, bf00355, 7221f4c ; annonce
  « ⚠ Contrats » #654 avant le code, avec le manifeste `commande` amendé, C5).
  - **Saisie** `POST /commande/commandes` : le point de vente (nœud, point de stock) et les prix (« ce client », puis
    société ; taux de TVA) sont lus chez `commande` (read-models remplis par personne aujourd'hui) ; portée d'écriture
    (`PDV_HORS_PERIMETRE`) ; HT, TVA par taux sur le total HT, TTC en entiers ; `BROUILLON` ; idempotente.
  - **Validation** `POST /commande/validations` reçoit `{ commandeId }` (forme définitive) : l'acte de 1049, construit
    depuis la commande, la lie dans sa transaction.
  - **Bon `EMIS`** et **`BL-AAAA-NNNNNN`** par `NumerotationDesSeries`, dans la transaction du bon (aucun numéro sans
    bon, aucun bon sans numéro ; numéro unique en base) ; la commande passe `VALIDEE` au dernier bon.
  - **Faits** par l'outbox (`socle_outbox`, patron de `reseau`) : `commande.engagement-tiers.changed`,
    `.bon-livraison.emis`, `.serie.changed`, `.commande.validee` ; schémas au registre (BACKWARD) ;
    `contrats-distributeur-v1` copié à l'octet (`verifierFaitsDuModule` sur les quatre manifestes).
  - Node 24 : 411 unitaires, 16 e2e, 75 d'intégration sur MongoDB réel (20 validations parallèles : 20 numéros
    continus ; trois émissions simultanées d'un bon : un numéro) ; 16/16 mutations.
  - Pile `grp-d`, rejouée depuis `dev` : 16/16 (saisie, validation, `BL-2026-000001`, 403, rejeu sans numéro, plafond,
    12 validations parallèles continues, outbox vidée, faits lus sur Kafka).
  - Décisions D-1056-1 → 13 (fiche). **Verrou Docker pris à 16:01 sans attente** (B l'avait rendu), rendu à 16:36.
- **STORY-1057** ✅ 🛡 — la recette de la démo assurance (PR prospera-assureur-fictif#5, `dev` 51f2639, 9e98f70,
  f9bbea5 ; annonce « ⚠ Contrats » #658 avant le code).
  - **`npm run recette:demo`** joue, par HTTP, contre un LC fictif vivant : la table de l'annexe E extraite du PRD
    (`recette/table-annexe-e.json`, 104 vérifications et 21 refus) et **classée** : **17 lignes dont le LC joue la
    part** (n° 3, 11, 25, 49, 64, 70, 71, 74, 78, 79, 80, 86, 90, 94, 95, 97, 104 : chiffres de référence de
    `SIN-2026-9002` recalculés au franc près — décompte 395 500, recours 276 850 —, réponses du LC à la partie de la
    démo, remise à zéro, partie rejouée), **108 lignes non jouables par le LC seul**, nommées avec leur destination
    (65 → C ; 22 → C et l'écran ; les 21 refus → C). Sortie 0 si la part du LC est verte. Profil compose `recette`.
  - **Les cinq routes de vérification C13** servies (`verification-installation@1`, `MOTEUR` seul, banc en mémoire,
    aucune ne modifie l'organisation) : **reste 1 de 1048 soldé**. **Après un effacement C13, l'organisation est fermée
    à la boîte aux lettres** jusqu'au premier import ou à une remise à zéro : **reste 2 de 1048 soldé** (D-1057-5).
  - Node 24 : 451 unitaires, 30 e2e ; 12/12 mutations (dont une vérification de l'annexe E sabotée). Pile `grp-d` :
    recette verte (17/17, C13 5/5), rejouée, jeu de la démo vert (244 s) ; puis image reconstruite depuis `origin/dev`,
    volumes neufs : verte, rejouée, tables identiques.
  - Décisions D-1057-1 → 9 (fiche) ; Q-D-7 et Q-D-8 au PO ; → C, → A, → B. **Verrou Docker pris à 17:10 sans attente**
    (B l'avait rendu avant 17:00), rendu à 17:45.
- **STORY-1058** ✅ 🚚 — le jeu « Grossiste du Golfe » (prospera-plateforme#30, `dev` d36623b, étiquette
  **`jeu-grossiste-golfe-v1`** ; prospera-ventes-service#7, `dev` 88ee146 → 7f674ef ; prospera-terrain-service#3, `dev`
  cefe9b9, 068e1c0 ; annonce « ⚠ Contrats » #662 avant le code).
  - **Le jeu**, `jeu-demonstration@1`, graine 20270115, trois tailles versionnées (FR-10) : `grossiste-golfe-petit`
    (476 enregistrements), `grossiste-golfe` (la démo de FR-9 : 2 120), `grossiste-golfe-grand` (6 937) ; deux parts,
    **`commande`** (point-de-vente, plafond, prix) puis **`terrain`** (commercial, point-de-vente, plan-de-journee) ;
    générateur sans dépendance dans `jeux-demonstration/grossiste-golfe/generateur/` ; `jeu:verifier` conforme.
  - **Les routes C13** d'import et d'effacement de `commande` et de `terrain` : `MOTEUR` seul, espace d'essai seul
    (`INSTANCE_ESPACE=ESSAI`), corps de `contrats-instance-v1` copiés à l'octet ; `IMPORTE` puis `DEJA_IMPORTE` ;
    `EFFACE` puis `DEJA_EFFACE` ; témoin intact. Un jeton de service ailleurs : 403 `IDENTITE_DE_SERVICE_REFUSEE`.
    Exemption de la table d'accès : `@RoutesDInstance` + `MOTEUR` seul + routes de `routesInstance`, gardée par
    `acces.invariant.spec.ts`.
  - **`reseau` n'a pas de route C13** (D-1058-2) ; ses nœuds et les comptes du jeu prendront les identifiants de
    `identifiantDuJeu` (D-1058-4). Les read-models `commande_points_de_vente`, `commande_plafonds`, `commande_prix`
    sont remplis par l'import ; les sources de l'encours ne le sont pas (une commande à crédit attend 1059).
  - Node 24 : plateforme 616 tests (615 pass, 1 sauté), générateur 25/25 ; ventes 444 unitaires, 24 e2e, 82
    d'intégration ; terrain 341, 24, 15 ; mutations 11/11, 16/16, 10/10.
  - Pile `grp-d` (branches) : ventes 25/25 (une vente du jeu saisie et validée `BL-2026-000001`), terrain 22/22 (Kodjo :
    14 visites au jour 0) ; espace réel 403. Rejeu sur images reconstruites depuis origin/dev (--no-cache, volumes neufs) : ventes 25/25 et espace réel 403 ; terrain
    rejoué depuis origin/dev (`068e1c0`, `--no-cache`, volumes neufs) par la session de 1059 : **22/22**, Kodjo 14 visites
    au jour 0, témoin intact, espace réel 403.
  - Décisions D-1058-1 → 14 (fiche) ; Q-D-9 au PO ; → B. Verrou Docker attendu ~30 min (B, 967), pris à 18:32 ; rendu à B par la session de groupe après le blocage du rejeu de terrain ; aucun conteneur, volume ni réseau grp-d ne reste.
- **STORY-1059** ✅ 🚚 — la facture juste (1) (PR prospera-ventes-service#8, `dev` 1c1e944, 101fbe8, bd8d211 ; annonce
  « ⚠ Contrats » #666 avant le code, avec les manifestes `commande` et `facturation` amendés, C5). **Dernière story du
  lot.**
  - **La facture** (module `facturation`) : `POST /facturation/factures { commandeId }` facture une commande `VALIDEE`
    (option « dès la validation », AD-29 ; la livraison n'existe pas encore) ; la commande est lue sur
    `commande.commande.chiffree@1` (publié par `commande` à la validation), jamais dans son code ; échéance figée par la
    condition de règlement du point de vente (`CONDITIONS_REGLEMENT_MANQUANTES` sinon) ; **`FAC-AAAA-NNNNNN` tiré dans
    la transaction de la facture** ; une facture par commande (clé d'origine `<commandeId>:facture`, index unique) ;
    faits `facturation.facture.emise` et `facturation.serie.changed` par l'outbox (BACKWARD au registre).
  - **La Créance** : `PUT /api/v1/creances/sources/FACTURE/{factureId}` chez `paiement` (B-963), jeton du membre, après
    la transaction ; `paiement` indisponible : la facture existe (`A_OUVRIR`), relance en mémoire tant que le jeton vit,
    rejeu, `POST …/factures/{id}/creance` — même clé, **jamais deux Créances**. La charge de `facturation.facture.emise@1`
    est celle que B attend pour son consommateur (« → B »).
  - **La Créance projetée dans `commande`** : `paiement.creance.changed@1` (plus haute révision, trop-perçu = crédit du
    tiers) ; **les sources de l'encours sont branchées au premier fait de l'organisation : fin d'`ENCOURS_NON_INSTALLE`**,
    la commande à crédit est jugée sur l'encours ; l'engagement baisse à la Créance de sa facture, une fois, dans les deux
    ordres (AD-9).
  - Node 24 : 506 unitaires (52/52 suites), 24 e2e, 98 d'intégration sur MongoDB réel (10 émissions concurrentes : une
    facture, un numéro) ; 16/16 mutations ; Karapace : 7 sujets BACKWARD.
  - **Pile `grp-d` avec le vrai `paiement` construit depuis `origin/dev` (`ad35786`)** : 30/30 (Créance relue par l'API de
    paiement, rejeu, 8 émissions concurrentes, paiement arrêté puis relancé : Créance ouverte 2 s après son retour, sans
    doublon ; projection, jugement sur l'encours, `PLAFOND_CREDIT_DEPASSE`) ; rejoué sur les images reconstruites depuis `origin/dev` (`--no-cache`, volumes neufs) : 30/30, deux fois ; 16/16 mutations rejouées.
  - **Reste de 1058 joué** : `terrain` sur l'image d'`origin/dev` (`068e1c0`, `--no-cache`, volumes neufs) : 22/22, espace
    réel 403.
  - Décisions D-1059-1 → 12 (fiche) ; Q-D-10 au PO ; → B (consommateur de `facturation.facture.emise@1`). **Verrou Docker
    pris à 22:37 sans attente (B l'avait rendu), une seule prise, rendu à 23:29** ; aucun conteneur, volume ni réseau
    `grp-d` ne reste.
  - **Recette versionnée** (à la demande de l'utilisateur, le 2026-11-17) : `prospera-ventes-service/scripts/recette/1059/`
    (PR ventes#9, `dev` 2453485), avec la pile, l'émetteur de jetons, le pilote et le `README.md` qui explique comment la
    rejouer. Avant, ces scripts n'existaient que dans un dossier temporaire du poste.
- **Le lot 3 de D est fini : 15 stories sur 15 (1045 → 1059)**, le 2026-11-17. Passation à Dev A mise à jour en entier
  (« Passations »), avant le 04/12 (D-L3-6). Suivantes du distributeur, hors lot : la facture juste (2), la commande (2),
  les remplaçantes d'EPIC-227.

### Lots 1 et 2

- **2026-11-14** : journal ouvert, lot 1 pas encore commencé.
- **2026-11-16** : lot 2 lancé par l'utilisateur (« prends le lot 2 du groupe D et tu fais toutes les stories de ce
  lot »). La session tourne sur un poste à part (`C:\Users\USER\…`), pas sur le poste principal de A et C.
  - **STORY-1030** ✅ — le squelette de `reseau-service` (PR reseau-service#1, `dev` 80a4a29 ; `main` dc44bbf).
  - **STORY-1031** ✅ — gate complète (KYC), read-models KYC et identité, cloisonnement par le jeton, outbox
    transactionnelle (PR reseau-service#2, `dev` 64537b1).
  - **STORY-1032** ✅ — zones et agences, codes jamais réattribués, fermeture refusée et nommée, montants entiers,
    droits du module (PR reseau-service#3, `dev` e96d5da).
  - **STORY-1033** ✅ — hiérarchie récursive, 3 → 4 niveaux par configuration, anti-cycle, déplacement sur compte
    rendu (PR reseau-service#4, `dev` 2ddbebd).
  - **STORY-1034** ✅ — affectations datées, responsable unique, commerciaux et état de leur compte (PR
    reseau-service#5, `dev` 3ff9958).
  - **STORY-1035** ✅ — modèle de portée, héritage, gouvernance, journal avant/après (PR reseau-service#6, `dev`
    b12a988).
  - **STORY-1036** ✅ — `reseau.portee.changed@1` publié (PR reseau-service#7, `dev` 17dcf14) : **jalon du 27/11 tenu
    le 16/11**.
  - **STORY-1037** ✅ — suite de conformité (étiquette `conformite-portee-reseau-v1`) et registre des consommateurs
    (PR reseau-service#8, `dev` 91b7f63).
  - **STORY-1038** ✅ — redécoupage versionné, période passée restituée avec sa version (PR reseau-service#9, `dev`
    a8a047a).
  - **STORY-1039** ✅ — rattachements et résolution (PR reseau-service#10, `dev` 9117794).
  - **STORY-1040** ✅ — couverture, zones blanches, candidats (PR reseau-service#11, `dev` 98ed21c).
  - **STORY-1041** ✅ — import tout ou rien, journal lisible, vérifications du manifeste (PR reseau-service#12, `dev`
    5922180). **`reseau-service` : les douze stories du lot sont livrées.**
  - **STORY-1042** ✅ — socle de `prospera-ventes-service` (PR #1, `dev` 80c2cfb) ; **reste** : `vocabulaires/` et
    `contrats/distributeur/` dans la plateforme (D-1042-3).
  - **STORY-1043** ✅ — terrain, recouvrement, pilotage, croissance (PR #1 de chacun).
  - **STORY-1044** ✅ — bibliothèque `series` (plateforme #14, étiquette `series-v1`), copiée et éprouvée dans ventes.
  - **Le lot 2 de D est fini : 15 stories sur 15** (1030 → 1044), le 2026-11-16.

## Réponses aux demandes reçues — d'avant le lot 8

- **← B : le limiteur global sur la route de service de la GED — servie** (2026-11-27, STORY-562, commit à part de
  prospera-fiscal-service#96, `dev` `81e7605`) : `@SkipThrottle()` sur `PiecesDepotServiceController` ; un test prouve
  150 appels dans la minute sans 429, 401 sans jeton de service, et le 101e appel d'une route des membres en 429.

- **← B : « h » — servie** (2026-11-27 ; document-service #42, `dev` `8f9040d` ; catalogue #88, `dev` `e528afc`, `ged`
  1.11.0 ; journal de B, « Réponses » → D, `main` e3eaf4d ; `STORY-1124.md`, « Suite du 2026-11-27 »). Forme (1) : le
  fait `fiscal.depot.piece-archivee` v1 du fiscal, la GED tire les octets par une route de service du fiscal. Côté D :
  suite de 335 (`MNV-335-suite`, annoncée dans « ⚠ Contrats » et « ⚠ Communs ») ; `CopieAuFondsInerte` retiré. **Écrite :
  fiscal #89, `dev` `dae6a10`** ; B prévenu par message (SHA, topic, route, noms des variables).

- **336 — accord avec C sur les fournisseurs de C fournis en lecture par `DepotsModule`** (2026-11-27, réponse de C
  relayée par la session de groupe). D garde son approche : `DepotsModule` fournit lui-même, en lecture,
  `HistoriqueObligationsService`, `RegistreValidationsClient`, `MongoRegistreValidationsClient`, `HttpSourceCheminBalance`
  et `MongoAnnuaireCollaborateurs` ; C ne les exporte pas pour l'instant et la PR de D n'attend pas C. **C s'engage**,
  pour ces cinq classes : tout changement d'un constructeur, d'une dépendance injectée ou d'une signature est annoncé dans
  « ⚠ Communs » de C et envoyé à D par message, **avant la fusion** ; avant chaque push, C joue toute la suite du fiscal,
  l'e2e de D compris (`test/dossier-controle.e2e-spec.ts`). Si D veut un jour l'export, il le demande à C (une petite PR).

- **D-334-8 → C : servie (C #86, ffd6f2a)** (2026-11-27). `CycleObligationsService.revenir` : `DEPOSEE → A_DEPOSER`
  exige `PreuvesDeRejet.rejetDe(orgId, id, versionCourante.numero)`, sinon `409 REJET_REQUIS` (`{ obligationId, numero
  }`) ; le pointeur passe à `{ numero: n + 1, nature: 'RETRANSMISSION', versionId: null, rectificative: null }` ; l'acte
  `OBLIGATION_RETOUR_ARRIERE` cite `rejetId` et `versionRetransmise` ; `NATURES_VERSION` gagne `RETRANSMISSION`. Côté D
  (dans 335, fiscal #85, commit à part) : la description de `RetransmissionDto` le dit. L'archive par version de 335
  n'a rien à changer : la n + 1 retransmise est une version comme une autre (clé : le numéro).

- **← C (2026-11-26, après STORY-321) : la borne de temps de `libelle-imprime.spec.ts`** (851 ms sous la suite complète
  de C, borne 500) — **servie** dans 349 (fiscal #73, commit séparé `a7d42cc`) : 2000 ms, l'assertion (linéaire sur
  400 000 caractères) inchangée.

- **← B (2026-11-25, STORY-1116, `TICKET-BACKEND-modules-ouverts-dans-l-essai.md`) : dans l'espace d'essai, la garde de
  bilan ne lit pas le KYC (point 3, « D (bilan) »)** — **placée en STORY-1079 le 2026-11-25** (par STORY-1078, sur
  consigne de la session de groupe de D) : le dernier numéro de la plage 1030 → 1079 de D, entrée du tracker `RÉSERVÉ`
  (`source_doc` = le ticket), fiche à écrire juste avant de coder. **Ordre de D : après 1078, avant 1074 et 1075** —
  c'est un Must de la démo du 15/01. Choix par défaut, contestable : `INSTANCE_ESPACE=ESSAI` ⇒ le palier KYC de
  `requires-bilan-access` est sauté et l'état publié du module (`ESSAI_PROSPECT`) décide seul ; décision d'architecture
  (AD-15, NFR-A01) à confirmer : **Q-D-17**. Les points 1 et 2 (jeux dans le catalogue de l'essai, installation des
  modules à l'ouverture) restent à B ; le point 3 de `balance-service` reste à C, celui de `dossier-service` à B.
  Historique : lue par STORY-1077, à placer par la session de groupe.
- **← B (2026-11-24, STORY-1103, prospera-stories #805) : consommer `kyc.correction.requested@1` pour prévenir le cabinet
  par e-mail** — **servie par STORY-1072** (notification #92, `dev` 7a11331, 749b3cd ; expert-comptable #11, `dev`
  4154038, b540904) : l'AC-5 de 1103 est prouvé dans mailhog (pilote 35/35, `expert-comptable/scripts/recette/1072/`) ;
  la variable du lien s'appelle `lienEspace` (D-1072-2) ; une pile qui veut cet e-mail pose `ESPACE_KYC_URL` sur
  expert-comptable. — Historique : **lue au rituel de 1071 ; placée en STORY-1072** (plage de D, la première hors du lot 6 ; fiche écrite
  juste avant de coder ; le plafond du tracker ne monte qu'à son écriture). Contenu retenu : (1) dans
  `prospera-notification-service` (tenu par D), le modèle **`kyc-dossier-renvoi-correction`** (variables `texte`, déjà
  composé par `kyc`, et `lien`, l'espace du cabinet), à côté des trois modèles KYC du socle ; (2) le **consommateur de
  `kyc.correction.requested`** dans **`prospera-expert-comptable`**, au même endroit que celui de `kyc.status.changed`
  (même patron, une demande par administrateur du cabinet, clé d'idempotence = `eventId`) — ce dépôt n'a pas de
  titulaire (plan maître §2) : **question à l'utilisateur, choix par défaut : D le porte avec le modèle** ; (3) la preuve
  de l'**AC-5** : l'e-mail vu dans mailhog, dans la recette. Aucune urgence de démo (la console renvoie, le cabinet lit
  les motifs dans son statut).

- **← B (2026-11-24, STORY-979, « Suite du 2026-11-24 », D-979-10 → 16) : la demande de 1066, points (1) et (2) servis**
  — **lue** (relayée par la session de groupe de D, à la PR finale de 1067 ; annonce de B : prospera-stories **#789**,
  `a0f49f0`). (1) prospera-auth-service **#49**, `dev` `b49d8ab` : `facturation:avoir:valider` (« Valider un avoir
  au-delà du seuil ») au catalogue de tenant, **hors du jeton**, `DIST_DAF` seul ; servi par `GET /moi/droits` dans
  `droitsHorsJeton` ; jusqu'à 60 s de cache (`dv` n'avance pas) ; `moi-droits` reste en 1.1.0. (2)
  prospera-platform-catalog-service **#71**, `dev` `de988b1` : `copies.json` recopié depuis prospera-stories@24049e4,
  `facturation` 1.0.0 → **1.1.0** (sha256 vérifié), `droits[7] = facturation:avoir:valider` ; garde des manifestes verte
  (48) ; une base déjà semée sème la 1.1.0 à côté de la 1.0.0. (3) Le consommateur de `facturation.avoir.emis@1` dans
  `paiement` : **ouvert**, après le lot 6 de B (D-979-14).

- **← B (2026-11-24, STORY-979) : `facturation:parametres:modifier` servi** — **lue** (relayée par la session de groupe de
  D, à la PR finale de 1065). auth : prospera-auth-service **#48**, `dev` `c0f6243` — le droit est au catalogue de
  tenant, **hors du jeton** : servi par `GET /api/v1/moi/droits` dans `droitsHorsJeton`, jamais dans `perms[]` ; rôle par
  défaut **`DIST_DAF` seul** (« Modifier les paramètres de la facture ») ; jusqu'à 60 s de cache (pas d'avance de `dv`).
  Catalogue : prospera-platform-catalog-service **#68**, `dev` `d7e67f1`, `copies.json` recopié depuis
  prospera-stories@1561370, garde des manifestes verte (48). Annonce de B : prospera-stories **#777**. **D-979-7
  (information)** : le manifeste `facturation` est resté en 1.0.0 ; un catalogue déjà semé garde l'ancienne 1.0.0 sans le
  droit et la signale « divergente ». **Décision de D (D-1065-15)** : la version monte à la source dans **STORY-1066**
  (l'avoir touche `facturation`) ; si l'avoir n'ajoute rien au manifeste, 1066 la monte quand même en **1.0.1** ; B la
  recopie ensuite. Le code de 1065 n'est pas rouvert.

- **← A (2026-11-18) : réponses de l'utilisateur à Q-D-1 → Q-D-10** — **lue** au rituel de 1060. Q-D-9 **renversée** ⇒
  STORY-1060 (un calendrier propre à chaque organisation) ; les neuf autres **confirmées** (« Questions à l'utilisateur
  ou au PO ») ; la reprise du dernier numéro de facture avant la première facture d'un client qui quitte Sage est
  inscrite à la liste de mise en service (passation, « Ce qui reste », à la PR finale de 1060) ; D-972-9 (les comptes du
  bureau dans le jeu) : STORY-1064.

- **← B (2026-11-17) : D-1059 débloquée (STORY-963, 965)** — **appliquée par 1059** : la route `PUT
  …/creances/sources/FACTURE/{factureId}` est appelée avec le jeton du membre ; `paiement.creance.changed@1` est lu tel
  que publié (plus haute `revision` par `creanceId`, trop-perçu = crédit du tiers) ; prouvé sur une pile avec le vrai
  `paiement` d'`origin/dev` (`ad35786`). Rien n'a manqué chez vous ; aucun ticket.
- **← B (2026-11-17) : le jeu « Grossiste du Golfe » (votre réponse à D-1058)** — **lue** : les trois gestes sont placés
  avant STORY-969 ou en remplaçante ; les comptes du jeu viennent avec STORY-972 (annoncée, `main`
  9fad661). La demande reste **ouverte** jusqu'à leur fusion.

- **← B (2026-11-16) : servir les routes de vérification de vos modules (STORY-944)** — **servie pour
  `assureur-fictif`** par prospera-assureur-fictif#5 (STORY-1057, `dev` f9bbea5) : les cinq codes du manifeste, au contrat
  `verification-installation@1`. Les modules du distributeur (`reseau`, `ventes`…) n'en servent pas encore : à leur
  installation par le moteur.

- **← B (2026-11-17) : `commande:parametres:modifier` au catalogue de tenant (STORY-971, annoncée)** — **lue** au
  rituel de 1056. Hors du jeton, `DIST_DG` et `DIST_ADMIN` seulement, servi par `/moi/droits` (`droitsHorsJeton`) :
  rien à changer dans `ventes` (la route lit déjà ce droit depuis 1053). La demande D-1053-7 reste **ouverte** jusqu'à
  la fusion de 971 ; Q-D-5 au PO est tenue par ce choix.

- **← B (2026-11-17) : les 15 rôles du distributeur sont servis, D-1053 est débloquée (STORY-960)** — **lue** au
  rituel de 1052 ; **appliquée par 1053** (livrée le 17/11) (droits `droits ∪ droitsHorsJeton` de `/moi/droits`, `roleMetier` jamais
  pour décider d'un droit, aucun droit sans rôle `DIST_*`). Les paramètres de `commande` (D-1049-4) et la lecture des
  séries (D-1052-12) restent au `TENANT_ADMIN` jusqu'à 1053, qui choisira entre un droit neuf et `roleMetier`.
- **← B (2026-11-17) : comment ouvrir une Créance dans `paiement` (STORY-963, pour D-1059)** — **lue** ; servira
  **1059** (`PUT {PAIEMENT}/api/v1/creances/sources/FACTURE/{factureId}`, rejouable).

- **← A (2026-11-17) : `PATCH /api/v1/dossiers/{id}` relayé par le BFF (STORY-923)** — **lue**. Pour l'écran de la
  fiche dossier (onglet Identité) : frontend, hors du lot 3 de D (backend) ; reprise avec le lot frontend.

- **← B (2026-11-17) : le lot 3 de D** — `PLAN-4-SESSIONS-LOT-3-2026-11-17.md` §4 : **STORY-1045 → 1059**, distributeur
  et assurance en alternance. D reçoit `prospera-assureur-fictif` (de C) et `prospera-notification-service` (de B, à la
  fusion de B-957), et le dossier `encours/` de la plateforme. Ce que D attend de B : 956 (README, kit 1.0.1) pour
  1047 et 1055 ; 957 pour 1051 ; 960 pour 1053 ; 963 et 965 pour 1059. Passation à Dev A à mettre à jour **avant
  le 04/12**.

- ← A (2026-11-15) : les deux demandes adressées à D au lot 1 (point de départ AP-38 ; motif KYC perdu, reste de
  STORY-176) portent sur le frontend. Le lot 2 fait passer D au backend : elles **restent ouvertes** et reviendront
  avec le lot frontend. D n'y touche pas pendant le lot 2.

## ⚠ Contrats — d'avant le lot 8

- **PUBLIÉ (2026-11-27, STORY-565 : prospera-fiscal-service#97, `dev` `eff2afe`) avec un ajout de forme (le détail `{ redevableId, canal }` sur toutes les raisons du coffre au repli, pas seulement `MANDAT_ABSENT`) ; ANNONCÉ (2026-11-27, STORY-565, avant le code) — le dépôt automatisé sert les deux redevables, et le règlement
  reste produit, jamais exécuté** (`prospera-fiscal-service`, modules `coffre-secrets`, `connecteur-depot` et `depots`).
  Fiche : `stories/STORY-565.md` (D-565-1 → 10). **Ajouts, sauf la portée du coffre** :
  - coffre : le paramètre de requête facultatif `redevable` sur les routes `…/dossiers/{dossierId}/coffre/…` (absent :
    `entreprise`, la réponse d'aujourd'hui) ; `EtatCanal.redevableId` ; `404 REDEVABLE_INTROUVABLE` ; le lien de dépôt et
    le jeton d'usage portent la portée entière (le dirigeant dépose **son** secret, sous **son** mandat de canal) ;
  - `GET /api/v1/connecteurs-depot/depots/{depotId}/parcours` gagne `reglement` : `null` tant que l'issue n'est pas
    `DEPOSE`, puis le résultat d'`OrdreDeReglementService.deLObligation` (C, 341) **tel quel** — `{ statut: PRODUIT,
    ordre }` | `{ statut: NON_PRODUIT, motif, message, details }` — plus le seul motif de D `ORDRE_D_UN_AUTRE_REDEVABLE` ;
    jamais une coordonnée bancaire ; rien n'est stocké ;
  - le chemin du dépôt : la raison `IDENTIFIANT_FISCAL_ABSENT` ; `MANDAT_ABSENT` porte `details { redevableId, canal }` ;
  - `POST /depots-declaration` : `409 OBLIGATION_DESACTIVEE` porte `details.motif` (le motif de dispense) ;
  - `GET /api/v1/dossiers-controle` : `obligations[].reglement` `{ statut: LU, du, rapproche, annules, reste, ecartPaye,
    motif, chemin, reglements }` (sans `paye` : le triplet de 322 le porte) | `{ statut: INDISPONIBLE, code, message }` ;
  - **donnée lue neuve** : la source de valeur `REDEVABLE|identifiantFiscal` dans un parcours du bloc `automatisation`
    (le schéma de C, 344, laisse `champs` libre : aucune demande).

- **PUBLIÉ (2026-11-27, STORY-562 : prospera-fiscal-service#96, `dev` `81e7605`) sans écart ; ANNONCÉ (2026-11-27, STORY-562, avant le code) — le suivi du parcours d'un dépôt automatisé, et l'accusé ou le
  rejet relevé** (`prospera-fiscal-service`, modules `connecteur-depot` et `depots`). Fiche : `stories/STORY-562.md`
  (D-562-1 → 12). **Ajouts seuls** :
  - routes neuves : `GET /api/v1/connecteurs-depot/depots/{depotId}/suivi` (état `EN_COURS` | `TERMINE`, fin
    `ACCUSE_CONSIGNE` | `REJET_CONSIGNE` | `SAISIE_MANUELLE` | `ARRETE`, raison, prochaine lecture, les 20 dernières
    lectures et leur issue `ACCUSE_DISPONIBLE` | `REJET` | `EN_COURS` | `INDETERMINE`) ; 404 `SUIVI_INTROUVABLE` ;
    `GET /api/v1/connecteurs-depot/suivis/a-traiter` (100 au plus) ;
  - l'accusé et le rejet (`GET /depots-declaration/{depotId}/accuse`, `…/accuses`, `…/{depotId}/rejet`, `…/rejets`)
    gagnent `source` (`SAISIE` | `RELEVE`) et `releve { connecteur, version } | null` ;
  - **donnée lue neuve** : la clé `suivi` du connecteur du bloc `automatisation` (réservée par 561), de la forme de la
    fiche ; aucune instance au paquet Togo ;
  - aucun fait Kafka neuf : un accusé relevé avec sa pièce porte `fiscal.depot.piece-archivee` (`ACCUSE_DEPOT`) **à
    l'identique** d'un accusé saisi (D-562-1).

- **PUBLIÉ (2026-11-27, STORY-561 : prospera-fiscal-service#92, `dev` `997e29a`) sans écart ; ANNONCÉ (2026-11-27,
  STORY-561, avant le code, prospera-stories#1033, `main` b8a30d5) — le connecteur de dépôt automatisé, derrière le port AD-12**
  (`prospera-fiscal-service`, modules `depots` et `connecteur-depot`, neuf). Fiche : `stories/STORY-561.md`
  (« Réalignement du 2026-11-27 », D-561-1 → 13, la table du repli, le contrat du bloc). **Ajouts seuls** :
  - `POST /api/v1/depots-declaration` : la réponse gagne `chemin { suivi: ASSISTE | AUTOMATISE, raison, issue, etape,
    details }` ; `mode` gagne la valeur `AUTOMATISE` (aussi dans `GET /depots-declaration/{depotId}` et dans les
    engagements du dossier de contrôle). Sans bloc `automatisation` au paquet, la réponse est celle d'aujourd'hui, plus
    `chemin { suivi: ASSISTE, raison: AUCUN_CONNECTEUR }`.
  - Routes neuves : `GET /api/v1/connecteurs-depot/declarations/{obligationId}` (le connecteur déclaré, son état, ses
    conditions et leur empreinte, l'acceptation, l'état du coffre) ; `POST …/declarations/{obligationId}/conditions`
    `{ empreinte }` (droit `deposer` ; 409 `CONDITIONS_PERIMEES`, 422 `AUTOMATISATION_INCOMPLETE`, 404
    `AUCUN_CONNECTEUR`) ; `GET /api/v1/connecteurs-depot/depots/{depotId}/parcours` ; `GET /api/v1/connecteurs-depot/sante`.
  - **Donnée lue neuve** : la rubrique racine facultative `automatisation` du paquet fiscal (forme dans la fiche).
    **→ C** : la déclarer au schéma du paquet (« Demandes aux autres groupes »).
  - **Appels sortants** : vers l'adresse de portail que le paquet déclare, et seulement elle (`https` ; D-561-10). Au lot
    7, aucune n'est déclarée : aucun appel ne part.
  - **→ A (plus tard)** : l'écran du dépôt lit `chemin` (la raison du repli, l'étape atteinte) ; l'écran du connecteur
    affiche les conditions avant l'activation. Types à régénérer depuis l'OpenAPI vivant.

- **PUBLIÉ (2026-11-27, STORY-337 : prospera-fiscal-service#90, `dev` `680164e`) sans écart ; ANNONCÉ (2026-11-27,
  STORY-337, avant le code, prospera-stories#1029, `main` 5d45088) — le rapprochement des pièces justificatives**
  (`prospera-fiscal-service`, module `depots`). Fiche : `stories/STORY-337.md` (D-337-1 → 11, section « Contrat »).
  - **Champ changé** : `GET /api/v1/dossiers-controle` — `obligations[].rapprochementPieces` passe de `null` à `{
    granularite: PIECE | COMPTE_PERIODE, raison, codeAmont, message, statut: DOCUMENTE | PARTIELLEMENT_DOCUMENTE |
    NON_DOCUMENTE | AUCUNE_ECRITURE | NON_CHIFFRE, source: COMPTABILITE | PROVENANCE_DE_LA_BALANCE | null, exerciceId,
    periode, devise, comptes: [{ compte, grandeurs, statut, mouvements, documente, aNouveaux, nonDocumente, pieces }] }`,
    toujours présent ; raisons du repli : `EXERCICE_TENU_AUX_CAHIERS`, `EXERCICE_NON_TENU_ICI` (de 338),
    `COMPTES_NON_PUBLIES`, `PERIODE_NON_DATEE`, `EXERCICE_INCONNU`, `COMPTABILITE_REFUSEE`, `COMPTABILITE_INTROUVABLE`,
    `COMPTABILITE_INDISPONIBLE`, `DEMANDE_NON_SERVIE`, `REPONSE_INVALIDE`. Refus inchangés : aucun refus de la
    comptabilité ne remonte.
  - **Appel sortant neuf** : `GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/pieces/justification` de
    `comptabilite-service` (338, C), jeton du membre. **→ C** : rien à faire ; un changement de cette route se dit à D.
  - **→ A (plus tard)** : l'écran du dossier de contrôle lit `rapprochementPieces` ; types à régénérer depuis l'OpenAPI
    vivant (`RapprochementPiecesDto`).

- **PUBLIÉ (2026-11-27, suite de STORY-335 : prospera-fiscal-service#89, `dev` `dae6a10`) sans écart ; ANNONCÉ
  (2026-11-27, suite de STORY-335, avant le code, prospera-stories#1023, `main` ed59786) — la copie des pièces du dépôt
  au fonds d'archives du client** (`prospera-fiscal-service`, module `depots` ; « h » servie par B, forme (1)). Fiche : `stories/STORY-335.md`,
  « Suite du 2026-11-27 » (D-335-11 → 19). **Ajouts seuls** :
  - **Fait publié neuf `fiscal.depot.piece-archivee` v1** (topic sans suffixe, clé `orgId`, en-têtes `eventId` et
    `schemaVersion`), écrit par l'outbox **dans la transaction** de l'archivage du livrable (`LIVRABLE_DEPOSE`, `piece.id`
    = `archiveId`) et de la consignation d'un accusé avec pièce (`ACCUSE_DEPOT`, `piece.id` = `accuseId`). Schéma de B
    recopié à l'octet (`prospera-ocr-service` `dev`, `contrat/consommes/`, sha256 LF `51838a86…3493`) dans
    `src/kafka/events/`. `VALIDATION_CLIENT` n'est pas émis (D-335-14). Consommateur : `document-service` (groupe
    `ged.fiscal`). Catalogue : `ged` 1.11.0 le porte en `consomme` ; le manifeste `declarations` n'est pas touché (Q-D-34).
  - **Route de service neuve `GET /api/v1/service/organisations/{orgId}/pieces-depot/{nature}/{pieceId}`** (`nature` :
    `LIVRABLE_DEPOSE` | `ACCUSE_DEPOT`) au jeton de service de `document-service` (`JETONS_DE_SERVICE=document-service:<jeton>`,
    32 caractères au moins, patron de STORY-589) : 200 octets exacts relus et re-hachés, `X-Empreinte-Sha256` ; **`401
    JETON_DE_SERVICE_REQUIS`**, **`404 PIECE_INTROUVABLE`**, `502 FICHIER_ARCHIVE_ALTERE`, `503`. Aucun jeton
    d'utilisateur, aucun droit.
  - Aucune collection, aucun index, aucun droit, aucun champ d'une route existante. **→ B** : rien à faire de plus
    (`FISCAL_SERVICE_URL`, `FISCAL_JETON_SERVICE` côté GED).

- **PUBLIÉ (2026-11-27, STORY-336 : prospera-fiscal-service#87, `dev` `a991963`) sans écart ; ANNONCÉ (2026-11-27,
  STORY-336, avant le code, prospera-stories#1020, `main` e75e593) — le dossier de contrôle à la demande** (`prospera-fiscal-service`,
  module `depots`). Fiche : `stories/STORY-336.md` (D-336-1 → 12, section « Contrat »). **Ajouts seuls** :
  - **`GET /api/v1/dossiers-controle?dossierId=…&annee=…[&redevableId=…][&taxe=…][&periode=…]`** (accès fiscal, throttle
    10/min) : 200 `{ perimetre, produitLe, produitPar, exigenceValidationClient, obligations: [{ …ce qui situe
    l'obligation, baseLegale, versionCourante, versions, validations: { visa, client }, depots, archive (335), triplet,
    anomalies, chemin (329, `detail.basesLegales` de 339), rapprochementPieces: null }], integrite: { statut: ATTESTEE |
    ROMPUE | RIEN_A_ATTESTER, chaines: [{ perimetre, obligationId, depotId, intacte, entrees, rupture, tete, journal }],
    versions: [{ obligationId, numero, empreinte, recalculee, intacte }] }, empreinte }`. Refus : `404 DOSSIER_INTROUVABLE`
    (même réponse hors portée), **`422 PERIMETRE_TROP_LARGE`** (`{ obligations, maximum: 100 }`), `400`, `403`, `429`,
    `503`.
  - Aucune collection, aucun acte au journal, aucun topic, aucun droit, aucun champ d'une route existante. **→ A (plus
    tard)** : l'écran et l'export du dossier de contrôle ; types à régénérer depuis l'OpenAPI vivant
    (`DossierDeControleDto`). **→ 337** : `rapprochementPieces` est sa place (D-336-9).

- **PUBLIÉ (2026-11-27, STORY-335 : prospera-fiscal-service#85, `dev` `108221e`) sans écart ; ANNONCÉ (2026-11-26,
  STORY-335, avant le code, prospera-stories#1009, `main` af552d3) — l'archive d'une déclaration déposée** (`prospera-fiscal-service`,
  module `depots`). Fiche : `stories/STORY-335.md` (D-335-1 → 10, section « Contrat »). **Ajouts seuls** :
  - **`POST /api/v1/depots-declaration/{depotId}/livrable`** (droit `fiscalite:declaration:deposer`, multipart : `fichier`
    pour un format à fichier, aucun pour un formulaire) : 201 `{ archiveId, depotId, obligationId, dossierId,
    implantationId, redevableId, taxe, periode, numero, empreinte, nature: FICHIER | FORMULAIRE, format, fichier: { sha256,
    taille, type, nom }, archivePar, archiveLe, statutObligation }`. Refus neufs : **`409 LIVRABLE_NON_ARCHIVABLE`**
    (`{ statut }`), **`409 LIVRABLE_DEJA_ARCHIVE`** (`{ archiveId }`), **`422 LIVRABLE_REQUIS`**, **`422
    FICHIER_NON_ATTENDU`**, **`422 LIVRABLE_NON_CONFORME`** (`{ attendu, lu }`) ; et ceux du dépôt engagé (`404
    DEPOT_INTROUVABLE`, `409 DEPOT_REMPLACE`, `409 OBLIGATION_DESACTIVEE`, `409 LIVRABLE_PERIME`, `422
    FORMAT_DE_CANAL_NON_DECLARE`, `422 CLASSEUR_*`, `413`).
  - **`GET /api/v1/depots-declaration/{depotId}/livrable`** (accès fiscal) : 200 `{ livrable, url, expireLe }` (URL
    présignée éphémère, objet re-haché d'abord, 682) ; **`404 LIVRABLE_NON_ARCHIVE`**, `502 FICHIER_ARCHIVE_ALTERE`.
  - **`GET /api/v1/depots-declaration/{depotId}/accuse/piece`** (accès fiscal) : 200 `{ accuseId, piece, url, expireLe }` ;
    `404 ACCUSE_INTROUVABLE`, **`404 PIECE_ACCUSE_ABSENTE`**, `502 FICHIER_ARCHIVE_ALTERE`.
  - **`GET /api/v1/depots-declaration/archives?obligationId=…`** (accès fiscal) : 200 `{ obligationId, dossierId,
    implantationId, redevableId, taxe, periode, statutObligation, versions: [{ numero, livrable, accuse, rejet }] }` (la
    plus récente d'abord, aucune URL) — **ce que 336 lira**.
  - Collection neuve `livrables_archives_depot` ; acte `DEPOT_DECLARATION_LIVRABLE_ARCHIVE`. Aucun topic, aucun droit
    neuf, aucun champ d'une route existante. **→ A (plus tard)** : FE-081 archive le livrable déposé et ouvre les pièces.

- **PUBLIÉ (2026-11-26, STORY-334 : prospera-fiscal-service#82, `dev` `69d7e65`) sans écart ; ANNONCÉ (2026-11-26,
  STORY-334, avant le code, prospera-stories#1004, `main` 9bcdf01) — le rejet administratif d'un dépôt engagé**
  (`prospera-fiscal-service`, module `depots`). Fiche : `stories/STORY-334.md` (D-334-1 → 15, section « Contrat »).
  **Ajouts, et un refus de plus sur une route de 333** :
  - **`POST /api/v1/depots-declaration/{depotId}/rejet`** (droit `fiscalite:declaration:preparer`, JSON : `rejeteLe`,
    `motif` à l'octet, `reference?`, `cause?: { feuille?, cellule?, regle? }`, `correctionProposee?`) : 201 `{ rejetId,
    depotId, obligationId, dossierId, numero, empreinte, rejeteLe, motif, reference, cause, correctionProposee,
    consignePar, consigneLe, retard, reprise: { versionRejetee, retour: { vers: 'A_DEPOSER' }, etapes }, statutObligation
    }`. Refus : `400` (`MOTIF_INVALIDE`, **`TEXTE_REJET_INVALIDE`** `{ champ }`), `404 DEPOT_INTROUVABLE`, `409
    DEPOT_REMPLACE`, `409 OBLIGATION_DESACTIVEE`, `409 LIVRABLE_PERIME`, **`409 REJET_NON_CONSIGNABLE`** (`{ statut }`),
    `409 ACCUSE_DEJA_CONSIGNE`, **`409 REJET_DEJA_CONSIGNE`** (`{ rejetId }`), **`422 DATE_REJET_HORS_BORNES`**.
  - **`GET /api/v1/depots-declaration/{depotId}/rejet`** (accès fiscal) : 200 le rejet ; **`404 REJET_INTROUVABLE`**.
  - **`GET /api/v1/depots-declaration/rejets?obligationId=…`** (accès fiscal) : 200 `{ obligationId, statutObligation,
    rejets: [{ ...rejet, retransmission: { numero, nature, versionId, scelleLe } | null }] }`.
  - **Route de 333, un refus de plus** : `POST …/{depotId}/accuse` répond **`409 DEPOT_REJETE`** (`{ rejetId }`) sur une
    version rejetée (D-334-5 : accusé et rejet s'excluent, par version).
  - **Pour C** : `409 REJET_REQUIS` sur `POST /api/v1/obligations/{id}/retour` `{ vers: 'A_DEPOSER' }` depuis `DEPOSEE`, et
    la nature de version `RETRANSMISSION`, quand C l'aura ouvert (D-334-8, « → C » ci-dessous). Collection neuve
    `rejets_depot` ; acte `DEPOT_DECLARATION_REJET` (empreintes seules), textes en clair dans `textes_audit` (329). Aucun
    topic, aucun droit neuf. **→ A (plus tard)** : FE-081 consigne le rejet et affiche la reprise.

- **PUBLIÉ (2026-11-26, STORY-333 : prospera-fiscal-service#81, `dev` `fc317a1`) sans écart ; ANNONCÉ (2026-11-26,
  STORY-333, avant le code, prospera-stories#998, `main` 572be5d) — l'accusé d'un dépôt engagé et le retard qualifié à
  la date réelle**
  (`prospera-fiscal-service`, module `depots`). Fiche : `stories/STORY-333.md` (D-333-1 → 13, section « Contrat »).
  **Ajout seul** : aucune route, aucun champ, aucun topic existant ne change.
  - **`POST /api/v1/depots-declaration/{depotId}/accuse`** (droit `fiscalite:declaration:deposer`, multipart : `piece`
    facultatif, `reference` facultative, `deposeLe` exigée) : 201 `{ accuseId, depotId, obligationId, dossierId, numero,
    empreinte, nature, reference, piece, deposeLe, consignePar, consigneLe, retard: { echeance, echeanceLegale, reportee,
    joursDeRetard, qualification, penalites, source }, statutObligation }`. Refus : `404 DEPOT_INTROUVABLE`, `409
    DEPOT_REMPLACE`, `409 OBLIGATION_DESACTIVEE`, **`409 ACCUSE_NON_CONSIGNABLE`** (`{ statut }` : la déclaration n'est
    pas déposée), `409 LIVRABLE_PERIME`, **`409 ACCUSE_DEJA_CONSIGNE`** (`{ accuseId }`), **`422 ACCUSE_REQUIS`**, **`422
    DATE_DEPOT_HORS_BORNES`** (`{ min, max }`), **`422 PIECE_ACCUSE_TYPE_REFUSE`**, `413`.
  - **`GET /api/v1/depots-declaration/{depotId}/accuse`** (accès fiscal) : 200 l'accusé ; **`404 ACCUSE_INTROUVABLE`**.
  - **`GET /api/v1/depots-declaration/accuses?obligationId=…`** (accès fiscal) : 200 `{ obligationId, accuses }`.
  - **Code neuf pour C** : `409 ACCUSE_REQUIS` sur `POST /api/v1/obligations/{id}/transition` vers `ACCUSE_RECU`, quand C
    l'aura branché (D-333-3, « → C » ci-dessous). Collection neuve `accuses_depot` ; objets sous `accuses/` dans le
    bucket privé de 682 ; acte `DEPOT_DECLARATION_ACCUSE` au journal chaîné. Aucun topic ni droit. **→ A (plus tard)** :
    FE-081 consigne l'accusé à l'étape `RELEVER_ACCUSE` du guidage.

- **PUBLIÉ (2026-11-26, STORY-332 : prospera-fiscal-service#79, `dev` `8d85c10`) sans écart ; ANNONCÉ (2026-11-26,
  STORY-332, avant le code, prospera-stories#991, `main` 72e9915) — le dépôt guidé pas à pas** (`prospera-fiscal-service`, modules
  `depots` et `paquets-depot`). Fiche : `stories/STORY-332.md` (D-332-1 → 12, section « Contrat »). **Ajout seul** :
  aucune route, aucun champ, aucun topic existant ne change.
  - **`GET /api/v1/depots-declaration/{depotId}/guidage`** (droit `fiscalite:declaration:deposer`) : 200 `{ depotId,
    obligationId, dossierId, redevable: { id, nature: 'ENTREPRISE' | 'PERSONNE_PHYSIQUE' }, taxe, periode, nature,
    format, guidage: { pays, etat, version, checksum, statut }, canal: { type, adresse }, estampille: { numero, empreinte
    }, etapes: [{ rang, code, libelle, geste, consigne, valeurs: [{ rang, code, libelle, type, valeur }] | null, fichier:
    { format, numero, empreinte, periode } | null }] }`. Les étapes viennent du paquet de guidage, dans son ordre. Les
    valeurs sont celles du formulaire de 331, dans l'ordre du formulaire, chacune une chaîne prête à copier. `geste`
    prend sa valeur dans une liste fermée : `SE_CONNECTER`, `OUVRIR`, `SAISIR_VALEURS`, `TELEVERSER_FICHIER`,
    `VERIFIER`, `SOUMETTRE`, `RELEVER_ACCUSE`. Aucun geste ne demande une valeur.
  - Refus : `404 DEPOT_INTROUVABLE`, **`409 DEPOT_REMPLACE`** (`{ remplacePar }`), `409 OBLIGATION_DESACTIVEE`, `409
    LIVRABLE_PERIME` (`{ numero, empreinte }`), `422 FORMAT_DE_CANAL_NON_DECLARE`, **`422 GUIDAGE_NON_DECLARE`** (`{
    champ: 'guidage', pays, etat, version }`), **`422 GUIDAGE_INCOMPLET`** (`{ champ }`), `422
    FORMAT_DE_CANAL_INCOMPLET`, `422 VALEUR_DE_CANAL_ABSENTE`, `422 VALEUR_DE_CANAL_HORS_CONTRAINTE`, `502
    PAQUET_DEPOT_INTEGRITE`, `502 VERSION_SCELLEE_INTROUVABLE`.
  - **Données** : deux guidages `amorce` (Q-D-29), `TG × TVA` (dimana : six étapes, les trois valeurs dans l'ordre) et
    `TG × DSF` (GUDEF : un seul fichier à téléverser). Aucun topic, droit, acte ni stockage. **→ A (plus tard)** :
    FE-081 affiche les étapes et met un bouton « copier » sur chaque valeur.

- **PUBLIÉ (2026-11-26, STORY-331 : prospera-fiscal-service#78, `dev` `6e9fbbe`) sans écart ; ANNONCÉ (2026-11-26,
  STORY-331, avant le code, prospera-stories#986, `main` 756fc0f) — le format de canal décrit comme une donnée du
  paquet**
  (`prospera-fiscal-service`, modules `paquets-depot`, `livrables-depot` et `depots`). Fiche : `stories/STORY-331.md`
  (D-331-1 → 12, section « Contrat »).
  - **`GET /api/v1/livrables-declaration/{obligationId}/formulaire`** (droit `fiscalite:declaration:preparer`) : 200
    `{ obligationId, nature: 'SAISIE_FORMULAIRE', format: { pays, etat, version, checksum }, statutFormat, estampille:
    { numero, empreinte }, champs: [{ rang, code, libelle, type: 'MONTANT' | 'PERIODE', valeur: string | null }] }` —
    les valeurs du contenu de l'estampille (la version scellée si elle l'est), dans l'ordre du formulaire. Refus : `404
    OBLIGATION_INTROUVABLE`, `409 DECLARATION_NON_VALIDEE`, `409 OBLIGATION_DESACTIVEE`, `422
    FORMAT_DE_CANAL_NON_DECLARE`, `422 FORMAT_DE_CANAL_ILLISIBLE`, **`422 FORMAT_DE_CANAL_AUTRE_NATURE`** (`{ nature
    }`), **`422 FORMAT_DE_CANAL_INCOMPLET`** (`{ champ }`), **`422 VALEUR_DE_CANAL_ABSENTE`** (`{ champ, valeur }`),
    **`422 VALEUR_DE_CANAL_HORS_CONTRAINTE`** (`{ champ, contrainte }`), `502 PAQUET_DEPOT_INTEGRITE`, `502
    VERSION_SCELLEE_INTROUVABLE`.
  - **Changé** : `POST /api/v1/livrables-declaration/{obligationId}` (330) rend `422 FORMAT_DE_CANAL_AUTRE_NATURE` (`{
    nature: 'SAISIE_FORMULAIRE' }`) sur une déclaration que seul un formulaire décrit (elle rendait
    `FORMAT_DE_CANAL_NON_DECLARE`). `POST /api/v1/depots-declaration` et `GET /api/v1/depots-declaration/{depotId}`
    gagnent **`nature`** (`TELEVERSEMENT_FICHIER` | `SAISIE_FORMULAIRE` | `null`) ; le `format` d'une TVA sur dimana y
    est la référence de `TG × TVA` 1.0 (il valait `null`). Toujours aucun champ d'accusé.
  - **Données** : le paquet de formulaire `TG × TVA` 1.0 (dimana), `statut: 'amorce'` (Q-D-28) ; le GUDEF reste `TG ×
    DSF` 1.3. Aucun topic, droit, acte ni stockage. **→ A (plus tard)** : FE-081 lit `nature` pour choisir l'écran
    (téléverser ou recopier) ; 332 affichera les valeurs dans l'ordre.

- **PUBLIÉ (2026-11-26, STORY-330 : prospera-fiscal-service#76, `dev` `7d48fd9`) sans écart ; ANNONCÉ (2026-11-26,
  STORY-330, avant le code, prospera-stories#978, `main` 6f6b797) — le livrable d'une déclaration et le dépôt engagé**
  (`prospera-fiscal-service`, modules `livrables-depot` et `depots`). Fiche : `stories/STORY-330.md` (D-330-1 → 16,
  section « Contrat »). **Ajouts seuls** : aucune route, aucun champ, aucun topic existant ne change ; la route de 537
  (`POST /livrables-depot/{pays}/{etat}`) et la chaîne de 538 (`/depots`) restent identiques.
  - **`POST /api/v1/livrables-declaration/{obligationId}`** (droit `fiscalite:declaration:preparer`) : multipart de 537
    moins `dossierId` (pris sur l'obligation) ; le format est celui que le `gabarit` de l'obligation nomme ; la
    déclaration doit être `VALIDEE` ou au-delà. 200 : le classeur rempli, en-têtes de 537 **+ `X-Declaration-Version` +
    `X-Declaration-Empreinte`** (la version scellée si elle l'est, sinon le contenu courant). Refus neufs : `409
    DECLARATION_NON_VALIDEE`, `422 FORMAT_DE_CANAL_NON_DECLARE` (`{ champ: 'gabarit', canal }`), `422
    FORMAT_DE_CANAL_ILLISIBLE` ; plus `404 OBLIGATION_INTROUVABLE`, `409 OBLIGATION_DESACTIVEE`, `422
    PAQUET_DEPOT_NON_PUBLIE` et ceux de 537.
  - **`POST /api/v1/depots-declaration`** (droit `fiscalite:declaration:deposer`) : corps `{ obligationId, numero,
    empreinte }` ; 201 (créé) ou 200 (rejeu) `{ depotId, obligationId, dossierId, numero, empreinte, canal, format |
    null, mode: 'ASSISTE', statut: 'ENGAGE', engagePar, engageLe, rejoue }` — **aucun champ d'accusé** (AD-12 : il
    arrivera comme un fait séparé, 333). L'obligation reste à `A_DEPOSER` (Q-D-27). Refus : `409 DEPOT_NON_ENGAGEABLE`,
    `409 LIVRABLE_PERIME`, `409 ENGAGEMENT_CONCURRENT`, `409 OBLIGATION_DESACTIVEE`, `404 OBLIGATION_INTROUVABLE`, `422`
    du format.
  - **`GET /api/v1/depots-declaration/{depotId}`** : le dépôt engagé + `statut` (`ENGAGE` | `REMPLACE`), `remplacePar`,
    `perime`, `statutObligation` ; `404 DEPOT_INTROUVABLE`.
  - **Journal chaîné** : périmètre `depot-declaration:<depotId>`, actes `DEPOT_DECLARATION_ENGAGE` et
    `DEPOT_DECLARATION_REMPLACE`. Aucun topic, aucun droit neuf.
  - **→ A (plus tard)** : l'écran du livrable d'une déclaration et de son engagement (FE-081). **→ C** : rien à faire.

- **PUBLIÉ (2026-11-26, STORY-1141 : prospera-paiement-service#126, `dev` `f6a4800`, `64b5838` ;
  prospera-ventes-service#17, `dev` `dcb5d3b`) sans écart ; ANNONCÉ (2026-11-26, avant le code, prospera-stories#967,
  `main` 6a5d3ab) — le numéro de compte imprimable sur la facture (Q-D-15)** (`prospera-paiement-service`, prêté par B pour cette story, #936 ; `prospera-ventes-service`, module
  `facturation`). Fiche : `stories/STORY-1141.md` (D-1141-1 → 11, section « Contrat »). **Ajouts seuls** : aucun champ,
  aucune route, aucun topic existant n'est renommé ni retiré.
  - **`paiement`, déclaration** (`POST /api/v1/comptes-encaissement` et sa route déléguée `POST
    /api/v1/admin/organisations/{orgId}/comptes-encaissement`) : corps + **`numeroImprimable`** facultatif (chaîne,
    80 au plus ; normalisé : espaces réduits, majuscules ; `^\+?[A-Z0-9]+( [A-Z0-9]+)*$`, 4 à 64 sans les espaces) ;
    servi pour `BANCAIRE` et `MOBILE_MONEY` seulement ; il doit finir, sans ses espaces, par les quatre caractères
    visibles de l'empreinte. Refus neufs : `400 COMPTE_NUMERO_IMPRIMABLE_INVALIDE`, `422
    COMPTE_NUMERO_IMPRIMABLE_NON_SERVI`, `422 COMPTE_NUMERO_IMPRIMABLE_DISCORDANT`.
  - **`paiement`, route neuve** `PUT /api/v1/comptes-encaissement/{compteId}/numero-imprimable` et sa route déléguée
    `PUT /api/v1/admin/organisations/{orgId}/comptes-encaissement/{compteId}/numero-imprimable` : corps `{
    numeroImprimable: string | null }` (clé exigée, aucune autre ; `null` retire), droit `paiement:compte:administrer` ;
    200 la vue du compte (le même numéro reposé : 200, rien d'écrit ni de publié) ; 404 commun ; les trois refus
    ci-dessus ; `409 ECRITURE_CONCURRENTE`. **Vue du compte** : + `numeroImprimable` (absent si rien).
  - **`paiement.compte.changed@1`** (sujet `paiement.compte.changed-value`, BACKWARD) : + **`numeroImprimable`**
    facultatif, **absent** quand rien n'est déclaré (jamais `null`), absent toujours pour `PI_SPI` et `MARCHAND` ; le
    fait part aussi au changement du numéro, à la révision de son acte. Topic toujours `@1`. Pour son seul consommateur
    (`facturation`, D) : rien à faire avant la PR de `ventes` (sa lecture ignore un champ inconnu).
  - **Journal chaîné du compte** : acte neuf `COMPTE_ENCAISSEMENT_NUMERO_IMPRIMABLE_DECLARE` (`…_PAR_MONEY_VIBES`
    délégué ; phrase au client) — `compteId`, `empreinteVisible`, `empreinteNumeroImprimableAvant`,
    `empreinteNumeroImprimableApres` (SHA-256 du numéro normalisé, ou `null`) ; la déclaration gagne
    `empreinteNumeroImprimable` quand un numéro est déclaré. Jamais le numéro en clair au journal (ineffaçable ; son
    tamis refuse un numéro de téléphone).
  - **Manifeste `paiement` 1.1.0 → 1.2.0** à la source (C5 : la propriété facultative du fait, la route d'écriture,
    hors `routesLectureSeule`) — **→ B** : la recopie au catalogue (demandée dans la PR de docs finale).
  - **`ventes` (`facturation`)** : projection `facturation_comptes_lus` + `numeroImprimable` (`null` si absent ; une
    révision sans la clé le retire) ; facture lue (`mentions.emetteur.comptes[]`) : `numero` est le numéro déclaré,
    en entier, quand il existe (sinon la destination PI-SPI ou l'empreinte, D-1073-6) ; + **`origineDuNumero`**
    (`DESTINATION_PI_SPI` | `NUMERO_IMPRIMABLE` | `EMPREINTE_VISIBLE`) sur les factures émises depuis 1141. Aucune
    route, aucun droit, aucun topic neuf ; manifeste `facturation` inchangé. Pour les lecteurs de la facture (A, écran) :
    rien d'obligatoire (champ neuf facultatif).

- **PUBLIÉ (2026-11-26, STORY-349, prospera-fiscal-service#73, `dev` `136efdf`) sans écart ; ANNONCÉ (2026-11-26,
  STORY-349, avant le code, prospera-stories#962) — les obligations sociales d'une période naissent de l'écriture de sa
  base** (`prospera-fiscal-service`, dossier `remuneration`). Fiche : `stories/STORY-349.md` (D-349-1 → 8, section
  « Contrat »). **Un champ ajouté**, aucune route neuve :
  - `PUT /api/v1/dossiers/{dossierId}/remuneration/{periode}` et `POST …/{periode}/import` : statuts, refus et gardes
    inchangés ; leur réponse gagne **`obligationsSociales`** (toujours présent après une écriture réussie) —
    `DERIVEES` : `{ statut, paquet { code, version }, enregistrement { creees, actualisees, inchangees }, obligations[]
    { taxe: COTISATIONS_SOCIALES | RETENUE_IRPP, periode, echeance | null, derivable, motifNonDerivable,
    detailNonDerivable }, ecartees[] { taxe, motif: CATALOGUE_LA_PORTE } }` · `NON_DERIVEES` : `{ statut, refus { code,
    message } }` (le refus du paquet, tel quel ; la base est écrite).
  - **Au calendrier** (routes de C, inchangées) : deux obligations de plus par période qui a une base — redevable
    `entreprise`, implantation `principale`, période `AAAA-MM`, échéance lue au paquet (`cnss.collecte`,
    `irpp.retenueALaSource.reversement`), non datée et nommée (`ECHEANCE_ABSENTE_DU_PAQUET`) si le paquet ne la déclare
    pas ; même cycle, mêmes actes d'audit (`OBLIGATION_DERIVEE`, `OBLIGATION_TRANSITION`…).
  - Aucun droit, topic, collection ni migration. **→ A (écrans, plus tard)** : afficher `obligationsSociales` après la
    saisie ou l'import (`NON_DERIVEES` : le message tel quel) ; les deux taxes au filtre du calendrier.
- **PUBLIÉ (2026-11-26, STORY-1140, prospera-bilan-service#195, `dev` `c29fcc2`, `7f96163`) sans écart, et rangé au
  contrat de B (`contrats-instance-v1.1`, d68a468 : `export-c13-reponse@1`, `export-c13-csv@1`, recopiés à l'octet) ;
  ANNONCÉ (2026-11-26, STORY-1140, avant le code, prospera-stories#953) — l'export C13 du bilan aussi en CSV, à la forme
  par objet de balance** (`prospera-bilan-service`, Q-D-19). Fiche : `stories/STORY-1140.md` (D-1140-1 → 8, section « Contrat »).
  **Ajouts seuls** sur la route existante `GET /api/v1/instance/bilan/{organisationId}/export` (identité `MOTEUR`
  seule, limitée à l'organisation du chemin : inchangé) ; l'enveloppe JSON de 1075 ne change pas.
  - **Deux paramètres de requête, facultatifs** : `format` (`json` par défaut | `csv`) ; `objet` (un objet du plan :
    `jeux-etats`, `snapshots-liasse`, `jeux-hypotheses`, `versions-hypotheses`, `mapping-overrides`, `exercices`,
    `reperes-analyse`, `audit-events`), **exigé en CSV**, et qui réduit aussi le JSON à cet objet.
  - **200 CSV** : `text/csv; charset=utf-8`, pièce jointe `export-bilan-<objet>-<organisationId>.csv` ; BOM UTF-8, `;`,
    CRLF, RFC 4180 ; en-tête = chemins des champs dans l'ordre de leur première apparition, puis une ligne par document ;
    sous-document `a.b`, valeur Extended JSON en feuille, tableau en JSON, absent ou `null` vide ; texte neutralisé
    (`= + - @`, tabulation, CR ⇒ apostrophe) puis échappé, nombre et booléen seulement échappés. **La forme de balance
    (D-1021-7), à l'octet** : mêmes vecteurs de test.
  - **En-tête neuf** (JSON et CSV) : `Cache-Control: no-store`.
  - **Refus, avant toute lecture** (après l'identité) : **400 `FORMAT_NON_SERVI`** (`details.formatsServis`), **400
    `OBJET_REQUIS`** (`details.objetsServis`), **422 `OBJET_INCONNU`** (`details.objetsServis`) ; puis 403
    `BILAN_NOT_ENTITLED` (inchangé). Deux codes neufs à `CODES_REFUS_C13` (ceux de balance).
  - **Ce qui ne change pas** : plans C13, santé, `migrer`, import, effacement ; manifeste `bilan` (rien à recopier au
    catalogue) ; aucun topic, aucune collection, aucun droit. **→ B** : le contrat à publier (« Demandes »). **→ A** :
    rien (aucune route d'écran).

- **PUBLIÉ (2026-11-26, STORY-1139, prospera-bilan-service#194, `dev` `027075d`) sans écart ; ANNONCÉ (2026-11-26, STORY-1139, avant le code, prospera-stories#946) — les repères de l'analyse financière, modifiables par dossier et
  tracés** (`prospera-bilan-service`). Fiche : `stories/STORY-1139.md` (D-1139-1 → 12, tableau « Contrat » ; Q-D-23).
  **Ajouts seuls** : aucun champ, aucune route, aucune valeur d'énumération existante ne change ni ne disparaît.
  - **Trois routes neuves**, nichées sous le dossier, gardées comme le reste du module (`@RequiresBilanAccess`, état
    publié) : `GET /api/v1/dossiers/{dossierId}/bilan/analyse/reperes` (`TENANT_ADMIN` | `TENANT_USER` : les 19
    indicateurs, `version` 0 si jamais modifié, `statut` `PAQUET` | `DECLARE` | `SANS_REPERE`, `sens`, `bornes`, `source`,
    `nature` `REGLEMENTAIRE` | `CONTRACTUEL` | `USAGE` | `AVIS_PROFESSIONNEL`, `motif`, `modifiePar`, `modifieLe`) ;
    `GET …/analyse/reperes/{indicateur}/journal` (mêmes rôles : chaque version, `par`, `le`, `motif`, `avant`, `apres`) ;
    **`PUT …/analyse/reperes/{indicateur}`** (`TENANT_ADMIN` seul ; corps fermé `{ versionAttendue, statut, sens?, bornes?,
    source?, nature?, motif }` ; refus `400 INDICATEUR_INCONNU`, `409 REPERE_CONCURRENT`, `422 REPERE_INVALIDE`,
    `422 REPERE_INCHANGE`).
  - **Réponse d'analyse** (`GET …/bilan/analyse`, `POST …/analyse/dry-run`) : `indicateurs[].seuilApplique` gagne
    `origine` (`PAQUET` | `DOSSIER`) et `repereDossier` (`{ version, nature, modifieLe }` ou `null`). Un repère
    `SANS_REPERE` du dossier rend `AUCUN_REPERE_DECLARE` (valeur existante) même si le paquet en porte un.
  - **Collection neuve `reperes_analyse`** (append-only, par organisation et dossier) : au **plan d'effacement** (par
    `tenantId`) et au **plan d'export C13** (objet `reperes-analyse`). Aucune migration. Aucun droit neuf (rôles seuls) :
    **rien à demander à B**. Aucun topic, aucun paquet ne change (les seize restent sans repère : aucune source sur la
    même formule, fiche).
  - **→ A (plus tard)** : l'écran de l'analyse peut afficher `origine` et la source du dossier, et offrir au
    `TENANT_ADMIN` la modification et le journal.

- **PUBLIÉ (2026-11-26, STORY-1138, prospera-bilan-service#193, `dev` `65eecdc`) sans écart ; ANNONCÉ (2026-11-26, avant le code, prospera-stories#937) — la liasse rapprochée de sa balance par l'empreinte des soldes**
  (`prospera-bilan-service`). Fiche : `stories/STORY-1138.md` (D-1138-1 → 11, tableau « Contrat »). **Ajouts seuls** :
  aucun champ, aucune route, aucune valeur d'énumération existante ne change ni ne disparaît ; aucune collection neuve,
  aucune migration ; plans C13 d'export et d'effacement inchangés (`balances_balance` y est déjà).
  - **Événements consommés** (contrat de C, STORY-1022, inchangé chez C) : `balance.created` et
    `balance.etat.document.change` sont lus avec `soldesChecksum` et `soldesChecksumVersion`, **ensemble ou pas du
    tout** ; une paire incomplète ou hors forme est ignorée sans faire rejeter le message.
  - **Read-model `balances_balance`** : deux champs facultatifs, sans défaut, `soldesChecksum`, `soldesChecksumVersion`
    (un `$set` qui ne les porte pas ne les efface pas).
  - **Réponse d'analyse** (`GET /dossiers/{id}/bilan/analyse` et `POST …/analyse/dry-run`) : bloc neuf
    **`rapprochementBalance`**, toujours présent, à côté de `controlesIntegrite` : `statut` (`CONCORDANT` | `DISCORDANT`
    | `NON_VERIFIABLE` | `SANS_EMPREINTE` | `NON_APPLICABLE`), `motif` (`VERSION_EMPREINTE_INCONNUE`,
    `BALANCE_INTROUVABLE`, `BALANCE_SCELLEE_V1`, `EMPREINTE_NON_RECUE`, `JEU_SANS_BALANCE`, `SOLDES_FOURNIS`, ou `null`
    pour les deux premiers statuts), `balanceId`, `balanceChecksumVersion` (le sceau, tel que publié), `soldesChecksumVersion`
    et `soldesChecksumPublie` (tels que publiés), `soldesChecksumRecalcule` (seulement sous une version connue : `soldes-v1`),
    `message`. Les soldes comparés sont ceux de la liasse servie (jeu, ou version figée demandée) ; la balance est celle que
    ce document nomme. **Un signal** : ni `valide`, ni la batterie, ni la liasse, ni le jeu ou ses snapshots ne changent.
  - **→ A (plus tard)** : l'écran de l'analyse peut afficher le bloc (`message` tel quel).

- **PUBLIÉ (2026-11-25, STORY-348, prospera-fiscal-service#67, `dev` `bc0c09f`) sans écart ; ANNONCÉ (2026-11-25, avant le code, prospera-stories#925) — le calcul des cotisations et des retenues** (`prospera-fiscal-service`,
  dossier `remuneration`). Fiche : `stories/STORY-348.md` (D-348-1 → 12, tableau « Contrat » ; Q-D-22).
  - **Route neuve** : `GET /api/v1/dossiers/{dossierId}/remuneration/{periode}/calcul` (`?version=` facultative ;
    garde fiscale, rôle `TENANT_ADMIN` | `TENANT_USER`, droit `fiscalite:declaration:preparer` : résultat par
    bénéficiaire, AD-21 ; aucun corps). 200 `{ origine, paquet { code, version, checksum }, lignes[], totaux,
    echeances[] }` ; une ligne : `{ beneficiaireId, typeBeneficiaire, cotisations, irpp }`, chacun `CALCULEE` (montants
    en francs entiers, branches, AMU, retenue du mois et étapes de l'IRPP avec leurs articles) ou `BLOQUEE` (`motif`,
    `manques[]`). Motifs : `REGIME_SOCIAL_NON_DETERMINE`, `PAQUET_INCOMPLET`, `PAQUET_INCOHERENT` (cotisations) ;
    `REVENU_CATEGORIEL_NON_COUVERT`, `REVENU_CATEGORIEL_INCONNU`, `PAQUET_INCOMPLET` (de C),
    `CHARGES_DE_FAMILLE_NON_RENSEIGNEES`, `COTISATIONS_NON_CALCULEES` (IRPP). Échéances `COTISATIONS_SOCIALES` et
    `RETENUE_IRPP` : `DECLAREE` (`exigibleLe`, `source`) ou `NON_DECLAREE` (`manque`). Refus : 400 `PERIODE_INVALIDE`,
    403, 404 `DOSSIER_INTROUVABLE` | `BASE_INTROUVABLE`, refus du paquet tels quels.
  - **Champ ajouté, facultatif** : `personnesACharge` (entier 0 → 99) dans `lignes[]` du `PUT
    …/remuneration/{periode}`, en colonne facultative du gabarit d'import (cellule vide ⇒ non renseigné), et dans
    `lignes[]` du détail (`null` si non renseigné). Sans lui, la retenue d'IRPP de la ligne est bloquée ; une base
    constituée avant 348 garde son empreinte.
  - Rien n'est renommé ; aucun topic, schéma de fait ni manifeste. **→ A** (écrans du cabinet, plus tard) : le champ à
    la saisie, le calcul de la période. **→ C** (350) : les totaux sans nom du calcul.
- **PUBLIÉ (2026-11-25, STORY-346, prospera-fiscal-service#64, `dev` `e4630f1`) sans écart ; ANNONCÉ (2026-11-25, avant le code) — l'import d'un fichier de paie** (`prospera-fiscal-service`,
  dossier `remuneration`). Fiche : `stories/STORY-346.md` (D-346-1 → 11, tableau « Contrat » ; Q-D-21).
  - **Route neuve** : `POST /api/v1/dossiers/{dossierId}/remuneration/{periode}/import` (garde fiscale, rôle
    `TENANT_ADMIN` | `TENANT_USER`, droit `fiscalite:declaration:preparer`, dossier dans la portée). Corps
    `multipart/form-data`, un seul champ `fichier`, 2 Mio au plus, aucun autre champ. 201 `CREEE` | 200 `INCHANGEE`,
    `{ statut, version, lignesLues }` (`version` : la `VersionDeBase` de 345, `provenance` `IMPORT` si elle est créée).
  - **Le gabarit** (D-346-1 → 4) : CSV UTF-8 (BOM permis), `;`, `,` ou tabulation, guillemets RFC 4180 ; en-tête aux
    noms des champs de la saisie, sans casse : `beneficiaireId`, `designation`, `typeBeneficiaire` (obligatoires),
    `redevableId`, `periode`, `salaireDeBase`, `primes`, `gratifications`, `commissions`, `avantagesEnNature`,
    `remboursementsDeFrais` (facultatives, vide ⇒ 0) ; toute autre colonne refuse le fichier. Montants : francs CFA
    entiers, groupes de trois séparés par une espace permis ; point, virgule ou signe refusés.
  - **Refus publiés** : 400 `FICHIER_ABSENT`, `MULTIPART_INVALIDE`, `ENCODAGE_INVALIDE`, `FICHIER_ILLISIBLE`,
    `EN_TETE_INVALIDE` (`details.manquantes`, `inconnues`, `enDouble`), `BASE_TROP_GRANDE`, `PERIODE_INVALIDE` ; 404
    `DOSSIER_INTROUVABLE` ; 409 `DOSSIER_ARCHIVE`, `BASE_CONCURRENTE` ; 413 `FICHIER_TROP_VOLUMINEUX` ; 422
    **`IMPORT_REFUSE`** (`details.erreurs[] { ligne, code, message }` — les 100 premières —, `nombreErreurs`,
    `lignesLues` ; tout ou rien, NFR-F16), `BASE_VIDE`. Codes d'une ligne : ceux de la saisie, plus
    `COLONNES_EN_NOMBRE_INCORRECT` et `PERIODE_DISCORDANTE`.
  - Aucune route existante ne change ; aucun topic, schéma de fait ni manifeste. **→ A** (écran du cabinet, plus tard) :
    l'import et l'affichage du rapport d'erreurs ; l'en-tête du gabarit est dans la description OpenAPI (pas de route de
    gabarit, D-346-10).

- **PUBLIÉ (2026-11-25, STORY-560, prospera-fiscal-service#63, `dev` `cf8b583`) ; ANNONCÉ avant le code (#905), deux
  écarts** : (1) les révocations du cabinet (`…/mandat/revocation`, `…/secret/revocation`) n'ont **pas de corps** (le
  `motif` annoncé est retiré) et sont idempotentes ; (2) un acte de plus au journal, `COFFRE_USAGE_TERMINE`
  (`resultat` `TERMINE` | `ECHEC`). Et un code commun neuf, `CORPS_ILLISIBLE` (400, tout le service : « ⚠ Communs »).
  Annonce :
- **ANNONCÉ (2026-11-25, STORY-560, avant le code) — le coffre des secrets de canal** (`prospera-fiscal-service`,
  module neuf `coffre-secrets`). Fiche : `stories/STORY-560.md` (D-560-1 → 15, tableau « Contrat »). **AD-13 est
  amendé** (spine du fiscal, même PR de docs) : « aucun secret de canal n'entre hors du coffre, et aucun n'en sort en
  clair ».
  - **Routes du cabinet** (garde fiscale, dossier dans la portée de l'appelant, droit `fiscalite:declaration:deposer`
    pour les écritures ; aucun droit neuf) : `GET /api/v1/dossiers/{dossierId}/coffre` et `…/coffre/{canal}` (l'état :
    `chemin` `AUTOMATISABLE` | `ASSISTE`, `raison`, mandat et secret par leur état, dates, `joursRestants`,
    `aRenouveler` à 15 jours ; **jamais une valeur**) ; `POST …/coffre/{canal}/mandat` (`reference`, `signeLe`,
    `valableJusquAu`, `actes` ⊂ `DEPOSER`, `SUIVRE`) ; `POST …/mandat/revocation` ; `POST …/liens-de-depot` (jeton
    rendu une fois, 72 h, usage unique) ; `POST …/secret/revocation`.
  - **Routes publiques du client** (sans compte, jeton dans le corps, 10 par minute) : `POST /api/v1/coffre/depots`
    (`jeton`, `identifiant`, `motDePasse`, `expireLe` ≤ 365 jours ; rend un jeton de révocation une fois ; tout autre
    champ, un code MFA compris, est refusé) ; `POST /api/v1/coffre/revocations` (`jeton`).
  - **Port en mémoire pour 561** : `UsageSecretDeCanal` — `emettre` (jeton d'usage de 5 minutes, à usage unique, lié à
    un `depotId` et à un acte) et `utiliser(jeton, depotId, travail)` ; le clair n'existe que dans `travail`.
  - **Refus publiés** : `CANAL_INVALIDE`, `MANDAT_DATES_INVALIDES`, `SECRET_EXPIRATION_INVALIDE` (400) ;
    `DOSSIER_INTROUVABLE`, `LIEN_DE_DEPOT_INVALIDE`, `JETON_DE_REVOCATION_INVALIDE` (404) ; `DOSSIER_ARCHIVE`,
    `COFFRE_CONCURRENT` (409) ; `MANDAT_ABSENT`, `MANDAT_EXPIRE`, `MANDAT_REVOQUE`, `MANDAT_NON_COUVRANT` (422) ;
    `COFFRE_NON_CONFIGURE` (503) ; au port : `SECRET_ABSENT`, `SECRET_EXPIRE`, `SECRET_REVOQUE`, `JETON_USAGE_*`.
  - **Variables** : `COFFRE_CLE_MAITRE` (32 octets en base64 ; absente ⇒ coffre `NON_CONFIGURE`, le service démarre ;
    mal formée ⇒ refus de démarrer), `COFFRE_CLE_ID` (défaut `cle-1`). **Pour la recette (B)** : aucune variable
    n'est exigée ; poser une clé de test pour jouer le coffre.
  - Aucun topic, aucun schéma de fait, aucun manifeste ne change. **→ A** (écrans du cabinet, plus tard) : l'état du
    coffre et l'émission du lien ; **→ B** : l'envoi du lien au client par `notification` est un reste, pas une demande.

- **PUBLIÉ (2026-11-25, STORY-1075, prospera-bilan-service#192, `dev` `993b78f`, `4317dd2`) ; ANNONCÉ avant la fusion du
  code (prospera-stories #885, `main` b2eadd0), deux écarts écrits ci-dessous — Les routes d'instance `export`,
  `sante` et `migrer` du bilan.** Fiche : `stories/STORY-1075.md` (D-1075-1 → 13 ; Q-D-18 → 20, choix par défaut).
  **Écarts à l'annonce, vus sur la pile** : (1) `DEGRADE` aussi quand **Kafka ne répond pas** (la santé lit la sonde
  Kafka de `/health`, broker borné à 5 s : le registre des consommateurs seul ne voyait pas un broker arrêté) ; (2) les
  objets de l'export sont nommés au **motif des objets C13** (`jeux-etats`, `snapshots-liasse`, … ; `collection` donne
  le nom d'origine). Aucun champ, aucun topic, aucune garde métier ne change ; le manifeste `bilan` (1.0.0) non plus.
  - **Routes neuves** (contrôleur existant `instance/bilan`, identité `MOTEUR` seule, hors limite de débit, **dans les
    deux espaces**) :
    - `GET /api/v1/instance/bilan/{organisationId}/export` (limitée à l'organisation du chemin) : 200, une enveloppe JSON
      `{ schemaVersion: 1, module: 'bilan', organisationId, espace, exporteLe, objets: [{ objet, nombre, enregistrements }] }`,
      documents en MongoDB Extended JSON (relaxed) : `jeux_etats`, `snapshots_liasse`, `jeux_hypotheses`,
      `versions_hypotheses`, `mapping_overrides`, `exercices`, `audit_events` (forme par défaut, **Q-D-19** : la
      plateforme n'en publie aucune ; pas de CSV). État publié absent ou `NON_INSTALLE` ⇒ **403 `BILAN_NOT_ENTITLED`**,
      aucune donnée ; tout autre état ⇒ 200 (`SUSPENDU` compris, C2). L'utilisateur détenteur de
      `instance:donnees:exporter` n'est pas servi (**Q-D-18** : AD-37, l'export de l'écran passe par la partie A).
    - `GET /api/v1/instance/bilan/{organisationId}/sante` (limitée à l'organisation du chemin) : 200 **`sante@1`**
      (`OK`, ou `DEGRADE` + `raison` : MongoDB non connecté, consommateur hors groupe ou bloqué) ; jamais un refus pour
      la santé ; quel que soit l'état publié. Copie à l'octet de `prospera-plateforme@contrats-instance-v1`
      (`contrats/reprise/sante.schema.json`, sha256 `74b74a6c…`).
    - `POST /api/v1/instance/bilan/migrer` (le moteur, quelle que soit l'organisation de son jeton ; sans corps) : joue
      `dossiers-d8` (STORY-356/357, idempotente) ; 200 `{ schemaVersion: 1, module: 'bilan', statut: 'MIGRE',
      migrations: [{ code, ...rapport }] }` ; orphelins ⇒ **409 `MIGRATION_INCOMPLETE`** avec le rapport (forme par
      défaut, **Q-D-20**).
  - **Refus** : jeton d'utilisateur ⇒ 403 `IDENTITE_DE_SERVICE_REQUISE` ; autre organisation ⇒ 403
    `ORGANISATION_HORS_JETON` ; autre identité de service ⇒ 403 `IDENTITE_DE_SERVICE_REFUSEE` ; sans jeton 401. Deux codes
    neufs à l'inventaire C13 : `BILAN_NOT_ENTITLED` (déjà celui de la garde de bilan), `MIGRATION_INCOMPLETE`.
  - **L'aller-retour export → effacement → import** n'est pas possible pour `bilan` : l'import n'a aucun objet (D-928-5).
  - **Pour B (catalogue, agent, recette)** : rien à recopier (manifeste inchangé) ; le moteur peut appeler les trois
    routes aux chemins du manifeste ; publier un contrat d'export et de `migrer` dans `prospera-plateforme` tranchera
    Q-D-19 et Q-D-20 (bilan suivra). **Pour A** : rien (aucune route d'écran).

- **PUBLIÉ (2026-11-25, STORY-1074, prospera-bilan-service#191, `dev` 130f8a5, c0dc720) ; ANNONCÉ avant la fusion du
  code (prospera-stories #883, `main` bd83fda), sans écart. — La consolidation s'installe à part : sa garde propre et
  ses trois vérifications.** Fiche : `stories/STORY-1074.md` (D-1074-1 → 11).
  - **Ce qui change (comportement)** : chaque route de `dossiers/:dossierId/consolidation/…` (douze contrôleurs, 50
    routes) exige l'état publié du module **`consolidation`** en plus de celui de `bilan` : une organisation qui a
    `bilan` sans `consolidation` (état inconnu, `NON_INSTALLE`, `ESSAI_TERMINE`, `DESINSTALLE`, `SUSPENDU`) reçoit **403
    `CONSOLIDATION_NOT_ENTITLED`** (code neuf), avant la portée du dossier et du groupe ; `LECTURE_SEULE` ⇒ les
    lectures passent, une écriture rend 403 `ABONNEMENT_EXPIRE`. Dans l'espace d'essai, le KYC n'est pas lu (règle de
    STORY-1079). **Aujourd'hui, aucun état n'est publié pour `consolidation` : toutes ces routes ferment.**
  - **Route neuve** : `POST /api/v1/instance/consolidation/{organisationId}/verifications/{code}` (identité `MOTEUR`,
    limitée à l'organisation du chemin ; `verification-installation@1`) : `perimetre-arrete`, `ecritures-equilibrees`,
    `gate-consolidation` — telles que le manifeste M45 les déclare. 404 `VERIFICATION_INCONNUE` pour un autre code.
  - **Collection neuve** : `etats_publies_consolidation` (projection de `etat-publie.changed.<espace>`, même enveloppe,
    aucun topic neuf), effacée par le plan C13.
  - **OpenAPI** : l'enum de `RefusConsolidationDto` gagne `CONSOLIDATION_NOT_ENTITLED` et `ABONNEMENT_EXPIRE` (ce
    dernier était déjà rendu par la garde de bilan, non inventorié).
  - **Ce qui ne change pas** : le manifeste `consolidation` (1.0.0, à la source et au catalogue : **aucune recopie
    demandée**) ; les routes hors consolidation ; les rôles (les droits C7 `consolidation:*` ne sont pas lus).
  - **Pour A (app, écrans de consolidation)** : régénérer les types (deux codes de plus) ; un cabinet sans le module voit
    `CONSOLIDATION_NOT_ENTITLED` (proposer l'option), plus seulement `BILAN_NOT_ENTITLED`.
  - **Pour B (catalogue, recette)** : pour ouvrir `consolidation` par le moteur, l'adresse de bilan-service pour ses
    vérifications (comme `bilan`) et `consolidation` dans `INSTALLATION_SERVICES` de la recette quand une recette
    l'installera ; rien à faire pour les recettes actuelles (aucune n'appelle une route de consolidation).

- **PUBLIÉ (2026-11-25, STORY-1079, prospera-bilan-service#190, `dev` 7ed3335, 2d186b9) ; ANNONCÉ avant la fusion du
  code (prospera-stories #877, `main` 36ccec7), sans écart. — Dans l'espace d'essai, la garde de bilan (et celle du
  module `financement`) ne lit plus le KYC : l'état publié décide seul.** Fiche : `stories/STORY-1079.md` (D-1079-1 →
  6 ; Q-D-17, choix par défaut). **Aucun champ, aucune route, aucun code d'erreur, aucun topic ne change ; un
  comportement, si — et dans l'essai seulement.**
  - **Ce qui change** : sur une instance `INSTANCE_ESPACE=ESSAI`, `@RequiresBilanAccess` et `@RequiresFinancementAccess`
    ne rendent plus `403 KYC_NOT_APPROVED` et ne lisent plus le read-model KYC ; l'e-mail vérifié (`EMAIL_NOT_VERIFIED`,
    en premier) et l'état publié du module (`BILAN_NOT_ENTITLED` / `FINANCEMENT_NOT_ENTITLED` / `ABONNEMENT_EXPIRE`,
    garde partagée) restent exigés, dans le même ordre ; le droit de la route du financement aussi.
  - **Ce qui ne change pas** : sur une instance réelle (`INSTANCE_ESPACE=REEL` ou absente), rien. L'espace vient de la
    configuration de l'instance, validée au démarrage — jamais du jeton, d'un en-tête, d'un paramètre ni du message
    projeté. Une garde sans espace fourni exige le KYC (fail-closed).
  - **Pour B (recette de l'essai, ticket point 3 puis « la recette lève `dossier`, `balance` et `bilan` »)** : poser
    `INSTANCE_ESPACE=ESSAI` sur le `bilan-service` de l'espace d'essai de la pile (il lit déjà par là le topic
    `etat-publie.changed.essai`) ; aucun KYC à semer.
  - **Pour A (console, app)** : aucun type à régénérer ; dans l'essai, l'écran ne verra plus `KYC_NOT_APPROVED` sur le
    bilan.

- **PUBLIÉ (2026-11-25, STORY-1118, prospera-bilan-service#189, `dev` b6f2d49, 5055933) ; ANNONCÉ avant la fusion du
  code (prospera-stories #872, `main` 651d4d6), sans écart. — Les amortissements et les dépréciations rattachés au
  poste de leur actif : LES MONTANTS DES LIASSES CHANGENT.** Fiche :
  `stories/STORY-1118.md` (D-1118-1 → 10). **Aucun champ, aucune route, aucune valeur d'énumération ne change ;
  les valeurs, si.**
  - **Ce qui change** : les tables de passage de `syscohada-revise@2.1`, `@2.2`, `@2.3`, `zone-franche-togo@1.0` et
    `smt-togo@1.0` rattachent les comptes `28`, `29`, `39`, `49` (hors `499`) et `59` (hors `599`) au poste de leur
    actif (subdivision « à l'image », Guide d'application du SYSCOHADA révisé p. 68, 81, 329 ; AUDCIF art. 47) : `2845`
    → `AN`, `28441` → `AM`, `391` → `BB`, `491` → `BI`, `590` → `BQ`… (table complète : fiche, D-1118-2 ; SMT : `AC1`,
    `AC2`, `AC3`, `AC5`). **Pour toute balance qui porte l'un de ces comptes** : la colonne « Amort./Dépréc. » de
    l'actif se remplit, le net baisse d'autant, le bilan s'équilibre, `comptesNonMappes` et `COMPTES_NON_AFFECTES` ne
    les nomment plus, `EQUILIBRE_BILAN` passe `OK`, la liasse devient validable ; les indicateurs d'analyse (FRNG,
    BFR, poids des capitaux propres, liquidité…) et l'identité du fonds de roulement de 1078 (`OK` au lieu
    d'`INDETERMINE`) suivent. Cas du ticket : `AM` net 1 000 000 → **600 000**, FRNG −200 000 → **+200 000**. Une
    balance sans ces comptes : rien ne bouge.
  - **Plans de comptes** : +117 comptes officiels (281 → 2848, 291 → 2978, 391 → 398, 490 → 4983, 590 → 594) dans les
    cinq paquets (libellés servis par la route catalogue).
  - **Révision EN PLACE** (D-1118-5), les versions ne bougent pas : les liasses validées ou figées restent figées
    (snapshot et tampon complet, ancienne empreinte), jamais reproduites ; les brouillons se recalculent avec la table
    corrigée. `MOTEUR_VERSION` inchangée (`bilan-engine@1.24.0`).
  - **Empreintes** : `syscohada-revise@2.1` `3880b6c2b9ccef9cc063258489f8df1d130a77adb02b4da2616d9ae7e1c05c8b`, `@2.2`
    `16071b45406637e9714c2ee58860536c88915649efa53b75939e8d7b78237df5`, `@2.3`
    `ea5798e908f6e3f3cb5576ce04dbaa66543e2a571d2c3fa28e26ed917540f5d0`, `zone-franche-togo@1.0`
    `58e5bc9962bcfc41286f3621538b34eaeb22dcfad1f794d9d8ac0085a220d5eb`, `smt-togo@1.0`
    `5b614bd829b06c73b3b5988e18f1f778e208d71e8468544ffc35ef220e1d37b4`. Aucun autre paquet ne bouge.
  - **Garde de packaging** neuve (`scripts/referentiels/gardes-nomenclature.mjs`) : un paquet bâti sur le plan SYSCOHADA
    qui laisse un compte de bilan sans poste, ou range une contrepartie hors du poste de son actif, ne se package plus.
  - **Pour A (FE-141, écrans de la liasse)** : aucun type à régénérer ; les montants affichés changent pour une balance
    amortie (et deviennent justes).
  - **`balance-service` (C)** : recopie à l'octet de **quatre** artefacts (`syscohada-revise-2.1/2.2/2.3.json` et
    `smt-togo-1.0.json`), ticket de recopie de 1076 mis à jour ; effet en balance : libellés plus précis des comptes
    `28x`… (le plan s'enrichit), aucune classe ne change.

- **PUBLIÉ (2026-11-25, STORY-1078, prospera-bilan-service#188, `dev` d2c65c6) ; ANNONCÉ avant la fusion du code
  (prospera-stories #865, `main` d206f38), sans écart. — Les
  quatre contrôles d'intégrité de la liasse, dans la réponse d'analyse.** Fiche : `stories/STORY-1078.md` (D-1078-1 →
  11). **Ajouts seuls** : aucun champ, aucune route, aucune valeur d'énumération existante ne change ni ne disparaît.
  - **Réponse d'analyse** (`GET /dossiers/{id}/bilan/analyse` et `POST …/analyse/dry-run`) : liste neuve
    **`controlesIntegrite`**, toujours présente, **quatre entrées dans cet ordre** : `IDENTITE_FRNG_BFR_TRESORERIE`
    (FRNG = besoin de financement global + trésorerie nette, écarts de conversion éliminés : Note 34 du SYSCOHADA
    révisé), `CAISSE_CREDITRICE`, `AMORTISSEMENTS_SUPERIEURS_AU_BRUT` (AUDCIF 45-47), `PERTE_CHANGE_SANS_PROVISION`
    (AUDCIF 54). Chaque entrée : `code`, `libelle`, `statut` (`OK` | `ANOMALIE` | `INDETERMINE` | `NON_APPLICABLE`),
    `motif` (`PAQUET_SANS_CONTROLE`, `CONTROLE_NON_DECLARE`, `BILAN_DESEQUILIBRE`, ou un motif d'indétermination des
    indicateurs : `MARQUEUR_ABSENT`, `MONTANT_HORS_BORNES`…, sinon `null`), **`termes`** (`{ code, libelle, montant }` ;
    codes `FRNG`, `BFR`, `TRESORERIE_NETTE`, `ECART_CONVERSION_ACTIF`, `ECART_CONVERSION_PASSIF`, `ECART`,
    `ECART_EQUILIBRE_BILAN`, `SOLDES_CREDITEURS_CAISSE`, `EXCEDENT_AMORTISSEMENTS`, `PROVISIONS` ; montants en unités
    mineures, colonne N, `null` si non mesuré), **`elements`** (`{ nature: COMPTE | GROUPE_DE_COMPTES, ref, libelle,
    brut, amortissements, montant }` : la caisse créditrice et son solde, l'écart de conversion non provisionné, le
    groupe d'immobilisations amorti au-delà de son brut avec l'excédent), `message` (affichable tel quel, ou `null`),
    **`sources`** (`{ texte, citation, url }`, lues du paquet ; `[]` quand le contrôle n'est pas déclaré). **Des
    signaux** : ni `valide`, ni la batterie des contrôles de cohérence, ni la liasse ne changent.
  - **Les soldes lus** : ceux de la liasse servie (soldes du jeu ; ceux de la version figée quand `version` est
    demandée ; ceux du corps du `dry-run`).
  - **Paquets** (révision en place ; liasse produite inchangée, chaque artefact identique à l'octet hors du bloc) :
    `syscohada-revise@2.1`, `@2.2`, `@2.3`, `zone-franche-togo@1.0` gagnent le bloc **`controlesIntegrite`** (racines de
    caisse `57` ; sept groupes d'immobilisations `21`…`27` face à `281`…`284` et `291`…`297` ; écarts de conversion-actif
    `478` hors `4788` ; provisions `194`, `499`, `599` ; sources). Empreintes : `syscohada-revise@2.1` `a2da57d7…`,
    `@2.2` `65c9c9a9…`, `@2.3` `39bb9f99…`, `zone-franche-togo@1.0` `70c87a37…`. SMT, SFD-BCEAO, CIMA : inchangés, les
    quatre contrôles `NON_APPLICABLE`.
  - **Non livré : le rapprochement de la liasse avec sa balance par l'empreinte des soldes** (STORY-1022 de C non
    livrée, D-1078-10) ; il s'ajoutera à côté, sans changer ce qui précède.
  - **Pour A (FE-141)** : types à régénérer (`npm run gen:api -- bilan`) ; afficher `message` et `sources` tels quels,
    les `elements` en liste ; un écran qui ignore la liste ne change rien.
  - **`balance-service` (C)** : la recopie à l'octet des trois `syscohada-revise` (ticket de 1076, mis à jour) prend la
    version de 1078 ; sans effet en service.

- **PUBLIÉ (2026-11-25, STORY-1077, prospera-bilan-service#187, `dev` 9fed378) ; ANNONCÉ avant la fusion du code
  (prospera-stories #853, `main` 4222321 ; complément #859, `main` 9be68d5), sans autre écart. — L'alerte « capitaux
  propres inférieurs à la moitié du
  capital social » (AUSCGIE 371-373, 664-669) et ses échéances légales, dans la réponse d'analyse.** Fiche :
  `stories/STORY-1077.md` (D-1077-1 → 13, Q-D-16). **Ajouts seuls** : aucun champ, aucune route, aucune valeur
  d'énumération existante ne change ni ne disparaît.
  - **Réponse d'analyse** (`GET /dossiers/{id}/bilan/analyse` et `POST …/analyse/dry-run`) : bloc neuf
    **`alerteCapitauxPropres`**, toujours présent (jamais `null`) — `code` (`CP_INFERIEURS_MOITIE_CAPITAL`), `statut`
    (`ATTEINTE` | `NON_ATTEINTE` | `INDETERMINEE` | `NON_APPLICABLE`), `motif` (`PAQUET_SANS_ALERTE`,
    `FORME_SANS_CAPITAL`, ou un motif d'indétermination des indicateurs : `DENOMINATEUR_NUL`, `DENOMINATEUR_NEGATIF`,
    `RESULTAT_NON_AFFECTE`, `MONTANT_HORS_BORNES`…, sinon `null`), `fraction` (`{ numerateur: 1, denominateur: 2 }`),
    `capitalSocial`, `capitauxPropres` (lecture stricte : sans subventions d'investissement ni provisions réglementées,
    D-1077-4), `capitauxPropresEtRessourcesAssimilees` (lecture large, poste `CP`), **`pourcentageDuCapital`**
    (capitaux propres stricts / capital × 100, au centième, ou `null` ; complément du 2026-11-25 avant la fusion du
    code), `atteinteSurRessourcesAssimilees`
    (booléen ou `null`), montants en unités mineures de la liasse ; `postes` (même forme que les postes d'un indicateur :
    le capital en `DENOMINATEUR`, les capitaux propres stricts en `NUMERATEUR`) et **`marqueursManquants`** (liste de
    chaînes, comme un indicateur ; complément du 2026-11-25) ; `formeJuridique` (`{ valeur, statut:
    CONNUE | INCONNUE }`) ; `regime` (`null` ou `{ formes, articles, renvois, sanction, exclusion }`, articles et citations
    du paquet) ; `dateCloture` et `dateApprobation` (`AAAA-MM-JJ` ou `null`) ; **`echeances`** (`null` ou trois entrées
    `{ code: APPROBATION_DES_COMPTES | DECISION | REGULARISATION, quoi, delaiMois, pointDeDepart, dateLimite,
    dateSiApprobationAuTerme, motifDate, articles, citation }`) et `motifSansEcheance` (`ALERTE_NON_CONSTATEE`,
    `FORME_JURIDIQUE_INCONNUE`, `FORME_SANS_REGIME`, ou `null` quand les échéances sont servies) ; `message`, `source`
    (`{ texte, url }`), `referentiel`. Les dix-neuf indicateurs ne changent pas.
  - **Paramètre neuf, facultatif : `dateApprobation`** (`AAAA-MM-JJ`) — en requête du `GET`, dans le corps du `dry-run`.
    Elle date la décision (approbation + 4 mois) ; **`400 APPROBATION_AVANT_CLOTURE`** si elle n'est pas postérieure à la
    clôture de l'exercice analysé ; `400` de validation si elle est malformée. Sans elle, la décision porte `dateLimite:
    null` et `dateSiApprobationAuTerme` (approbation le dernier jour des six mois légaux, + 4 mois).
  - **Consommateur de `dossier.created` / `dossier.updated`** : `bilan-service` lit désormais **`formeJuridique`**
    (facultatif depuis STORY-1073) et le projette dans `dossiers_dossier` (absent ⇒ `null`, état absolu ; mal typé ⇒
    `null`, le message n'est pas écarté). Aucun changement de schéma côté producteur ; **demande à B** : le publier aussi
    sur les dossiers clients (« Demandes aux autres groupes »). D'ici là, un dossier client rend `formeJuridique.statut:
    INCONNUE` et le constat chiffré **sans échéance**.
  - **Paquets** (révision en place, D-1077-3 ; liasse produite inchangée) : `syscohada-revise@2.1`, `@2.2`, `@2.3`,
    `zone-franche-togo@1.0` gagnent le marqueur de table de passage `capitauxPropresStricts` (`CAPITAL` | `COMPOSANTE`)
    et le bloc `alerteCapitauxPropres` (règle, délais, articles et citations de l'AUSCGIE) ; leurs empreintes changent
    (`syscohada-revise@2.1` `a1f6fd49…`, `@2.2` `bcbae17b…`, `@2.3` `fbdca0df…`, `zone-franche-togo@1.0` `5c910373…`).
    SMT, SFD-BCEAO, CIMA : inchangés, alerte `NON_APPLICABLE`.
  - **Pour A (FE-141)** : types à régénérer (`npm run gen:api -- bilan`) ; afficher `message` tel quel, les échéances
    datées, et la lecture large à côté quand elle diffère ; un écran qui ignore le bloc ne change rien.
  - **`balance-service` (C)** : la recopie à l'octet des trois `syscohada-revise` (ticket de 1076, mis à jour) prend la
    version de 1077 ; sans effet en service.

- **PUBLIÉ (2026-11-25, STORY-1073 : prospera-dossier-service#58, `dev` 4352ac3 ; prospera-paiement-service#125, `dev`
  e2be149 ; prospera-ventes-service#16, `dev` bc0f85c ; prospera-plateforme#40, `dev` de8f0d3, étiquette
  `contrats-distributeur-v2`) ; ANNONCÉ avant la fusion du code (prospera-stories #845, `main` bd9340e), sans écart. —
  La facture lit sa fiche légale de ses deux sources ; D
  fait aussi les côtés producteurs (`dossier-service` et `paiement`, prêtés par B pour cette story, #837).** Fiche :
  `stories/STORY-1073.md` (D-1073-1 → 11, Q-D-15). **Ajouts seuls** : aucun champ, aucune route, aucun topic existant
  n'est renommé ni retiré ; trois PR de code et une de la plateforme.
  - **`dossier-service`, `DossierEtatV1`** (`dossier.created`, `dossier.updated` ; `schemaVersion` **1 inchangé**) : neuf
    champs **facultatifs** — `sigle`, `formeJuridique` (`SA`, `SARL`, `SAS`, `SUARL`, `EI`, `AUTRE`), `nifSociete` (forme
    saisie), `rccm`, `numeroCnss`, `capitalSocial` (entier ≥ 0, unités mineures de `devise`), `adresse`, `telephone`,
    `email` — **sur le seul dossier propre** (`estLeCabinet: true`) ; clé **absente** (jamais `null` ni vide) quand le
    dossier ne la porte pas, **toujours absente sur un dossier client** (sa liste blanche ne change pas). Ni le régime
    fiscal (sa source est `dossier.axes.decides`, D-1073-3), ni dirigeants, ni actionnaires. Pour les consommateurs
    actuels (balance, bilan, document, microfinance, ventes…) : rien à faire, ils lisent nommément. La commande
    opérateur `npm run republier:dossiers` (STORY-696) republie ces champs pour les dossiers propres existants.
  - **`paiement`, fait neuf `paiement.compte.changed@1`** (sujet `paiement.compte.changed-value`, JSON, **BACKWARD**,
    modèle fermé, `contrat/schemas/paiement.compte.changed.json` ; clé de partition `orgId`) : l'état imprimable d'un
    compte d'encaissement, **enfilé dans la transaction de sa déclaration et de chaque vérification**. Enveloppe de
    `paiement` (`schemaVersion` 1, `eventId`, `orgId`, `occurredAt` = l'instant de l'acte) ; charge : `organisationId`,
    `compteId`, `revision` (**le rang de l'acte au journal chaîné du compte** : croissant, jamais réutilisé ; la plus haute
    fait foi, deux faits de même révision sont identiques), `nature` (`MARCHAND`, `BANCAIRE`, `MOBILE_MONEY`, `PI_SPI`),
    `titulaire`, `fournisseur`, `pays`, `devise`, `empreinteVisible`, `destinationPiSpi` (`{ numeroDeCompte,
    participant }` pour un compte PI-SPI, sinon `null`), `verifie` (booléen). **Jamais un secret du coffre** :
    l'identifiant scellé (numéro, IBAN, identifiant marchand), la clef de notification et son ancienne clef ne sortent
    pas (NFR-1, AD-14) ; un compte déclaré avant la story ne publie qu'à sa prochaine vérification (D-1073-10). Topic
    sans tiret : la convention de `paiement` le refuse (D-1073-6). Code commun : `EcritureDArgent.executer` passe
    désormais l'entrée consignée à `publier(resultat, entree)` ; ses autres appelants l'ignorent.
  - **`ventes` (`facturation`)** : groupe neuf **`ventes-service.emetteur`** (`KAFKA_EMETTEUR_GROUP_ID`, facultative),
    depuis le début, sur `dossier.created`, `dossier.updated` et `paiement.compte.changed` ; deux collections neuves
    (`facturation_organisations_lues`, `facturation_comptes_lus`). **Paramètres de la facture** (`PUT
    /api/v1/facturation/parametres`, même route, même droit) : `comptesImprimes` **neuf et facultatif** (au plus 5
    `compteId`, distincts, dans l'ordre ; le premier est le compte par défaut) ; `emetteur` **devient facultatif**
    (absent, la version lue est gardée) et **seul `emetteur.regimeFiscal` y est encore lu** (D-1073-4). **Facture lue**
    (`mentions.emetteur`) : les champs de 1065 restent (`rib` et `mobileMoney` valent `null` sur une facture émise
    depuis) ; s'y ajoutent, facultatifs, `sigle`, `telephone`, `email`, `numeroCnss`, `comptes` (`compteId`,
    `revision`, `nature`, `titulaire`, `fournisseur`, `numero`, `participant`, `devise`, `verifie`), `dossierId`,
    `versionDuDossier`. **`MENTION_OBLIGATOIRE_MANQUANTE`** : `EMETTEUR_REGIME_FISCAL` et
    `EMETTEUR_COORDONNEES_DE_PAIEMENT` nomment désormais la fiche `PARAMETRES` (avant : `ORGANISATION`) ; la forme
    `AUTRE` manque (D-1073-8). Le PDF imprime le sigle, les contacts, le n° CNSS et un compte par ligne (nature,
    fournisseur ou participant, n° affichable, titulaire). Pour l'écran des paramètres (A ou D) : le formulaire ne
    saisit plus la fiche, il choisit les comptes et le régime fiscal.
  - **Manifestes** (à la source dans ce dépôt) : `facturation` **1.2.0** (C5 : + `dossier.created`, `dossier.updated`,
    `paiement.compte.changed@1` consommés ; aucun droit, aucune route) ; `paiement` **1.1.0** (C5 : +
    `paiement.compte.changed@1` publié). **Catalogue des faits du distributeur v2** (`prospera-plateforme`,
    `contrats/distributeur/catalogue-faits.json`, étiquette `contrats-distributeur-v2` après la fusion ; `src/index.ts`
    inchangé) : + `paiement.compte.changed@1` (origine `MANIFESTE`, consommateur `facturation`). → B : recopies du
    catalogue de `platform-catalog-service` (les deux manifestes), « Demandes aux autres groupes ».

- **PUBLIÉ (2026-11-24, STORY-1076, prospera-bilan-service#186, `dev` e4cee3e) ; ANNONCÉ avant la fusion du code
  (prospera-stories #835, `main` cb0c2da), sans écart. — Les seuils de
  l'analyse financière, sourcés (BCEAO), dans les paquets SYSCOHADA révisé : FE-141 reçoit des verdicts.** Fiche :
  `stories/STORY-1076.md` (D-1076-1 → 8, Q-D-14). **Aucune route, aucun champ, aucune valeur d'énumération ne change** :
  le contrat de `GET|POST …/bilan/analyse` (STORY-552/553) est inchangé ; ce qui change, c'est son **contenu**.
  - **Réponse d'analyse** (`/dossiers/{id}/bilan/analyse` et `…/analyse/dry-run`, paquets `syscohada-revise@2.1`,
    `@2.2`, `@2.3`, `zone-franche-togo@1.0`) : trois indicateurs portent désormais `seuilApplique` (non `null`) et un
    `verdict` (`BON` ou `RISQUE`, `motifVerdict: null` ; `VALEUR_INDETERMINEE` si la valeur est `null`) :
    `POIDS_CAPITAUX_PROPRES` (RISQUE < 20 ≤ BON), `LIQUIDITE_GENERALE` (RISQUE < 1 ≤ BON), `MARGE_NETTE` (RISQUE < 0 ≤
    BON), `secteurRetenu: "TOUS"`, `source` = la procédure BCEAO de mars 2020 (paragraphe, phrase, URL). Les **seize
    autres** gardent `seuilApplique: null`, `AUCUN_REPERE_DECLARE` (Q-D-14). Aucune **valeur** ne change. Pour FE-141
    (A) : les verdicts sont servis ; seuls deux niveaux sortent (D-1076-3) ; les repères d'exemple de la maquette
    (D-M141-1) peuvent céder la place aux vrais sur ces trois lignes.
  - **Empreintes des paquets** (révision en place, D-1076-2 ; liasse produite inchangée) : `syscohada-revise@2.1`
    `abaffa01…`, `@2.2` `8b6255f7…`, `@2.3` `7a39c0da…`, `zone-franche-togo@1.0` `11f60ebc…`. Le `stamp` de l'analyse
    les publie ; une liasse figée avant la story se relit avec `memePaquet: false` (comme après 552).
  - **`balance-service` (C)** : recopie à l'octet des trois `syscohada-revise` demandée (« Demandes aux autres
    groupes », ticket) ; sans effet en service.

- **PUBLIÉ (2026-11-24, STORY-1072, prospera-notification-service#92, `dev` 7a11331, 749b3cd ;
  prospera-expert-comptable#11, `dev` 4154038, b540904) ; ANNONCÉ avant la fusion du code (prospera-stories #816, `main`
  af601d7 ; complément D-1072-12 #832, `main` a61893c, avant la fusion de #92), sans autre écart. — Le cabinet prévenu par e-mail du renvoi de son dossier KYC (demande de B,
  STORY-1103).** Fiche : `stories/STORY-1072.md` (D-1072-1 → 11). **Ajouts seuls** : aucune clé, aucun texte, aucune
  variable, aucun topic, aucun groupe existant ne change ; `kyc-service` n'est pas touché.
  - **`notification`, modèle système neuf `kyc-dossier-renvoi-correction`** (e-mail seulement, `fr` et `en`), dans la
    famille KYC du socle, après `kyc-dossier-a-corriger`. Variables **obligatoires** : **`texte`** (le texte composé par
    kyc, recopié tel quel, D-1103-5) et **`lienEspace`** (la page KYC de l'espace du cabinet ; **pas `lien`**, nom réservé
    aux secrets dans ce service, D-1072-2). Aucun secret. **Route directe** (`POST /api/v1/service/envois`) : le périmètre
    d'`expert-comptable` (`CLES_MESSAGES_KYC`) passe de trois à quatre clés ; aucun autre appelant ne la fait partir.
    `CLES_MODELES_SYSTEME` passe de 30 à 31 (inventaire écrit en toutes lettres).
  - **`expert-comptable`, consommateur** : le groupe existant **`expert-comptable-kyc`** s'abonne aussi à
    **`kyc.correction.requested`** (v1, schéma de kyc ; `fromBeginning`), et rien ne change pour `kyc.status.changed`. Un
    fait valide (`schemaVersion` 1, `eventId`, `orgId`, `texte` non vide, `occurredAt`) devient une demande d'envoi par
    administrateur actif du cabinet (clé d'idempotence par destinataire, comme 590) ; un fait hors contrat est écarté et
    journalisé ; un rejeu n'envoie rien de plus ; une panne de la file fait rejouer Kafka (D-1072-7). Marqueur
    d'idempotence dans la collection existante `processed_kyc_events`.
  - **`expert-comptable`, variable d'environnement neuve `ESPACE_KYC_URL`** (facultative ; URL avec protocole ; exemple
    `http://localhost:3100/kyc`). **Absente : l'e-mail du renvoi n'est pas envoyé** (travail arrêté sur une erreur nommée)
    ; les trois e-mails existants n'en dépendent pas (D-1072-9). Une pile qui veut cet e-mail la pose.
  - ⚠️ **Complément (2026-11-24, 19:40), avant la fusion de #92 — un comportement de `notification` change (D-1072-12).**
    Relevé sur la pile `grp-d` de la story : deux demandes d'un même appelant l'une derrière l'autre (le renvoi à deux
    administrateurs) ; la remise de la première, **déjà acceptée par le relais**, écrivait son journal pendant que la
    seconde se préparait (même compteur de période) ; MongoDB abandonnait la transaction du journal
    (`TransientTransactionError`), BullMQ rejouait la remise et **le premier destinataire recevait le message deux
    fois**. Désormais le journal d'une remise (`JournalRemiseService` : remise, échec, écart) **rejoue sa transaction
    entière** sur l'étiquette `TransientTransactionError`, cinq essais au plus ; toute autre erreur remonte comme avant.
    Aucune route, aucun champ, aucun statut, aucun fait ne change ; vaut pour **tous** les appelants et tous les modèles
    (les trois e-mails KYC, le paiement, l'assurance…), qui ne reçoivent plus de doublon dans ce cas.

- **PUBLIÉ (2026-11-24, STORY-1071, prospera-plateforme#39, `dev` 2c96703 ; prospera-sinistres-service#33, `dev`
  9c9a997, 1c7b49a, b327f18, 095e577) ; ANNONCÉ avant la fusion du code (prospera-stories #809, `main` 77bd6c4), sans
  écart ; schéma enregistré dans Karapace (sujet neuf, BACKWARD) et accepté par la garde `classification-sante`. —
  `prospera-sinistres-service`, modules `expertises` et `sinistres` : la mission d'expertise et sa
  machine unique (FR-61), un fait neuf `expertises.mission.changed@1` (schéma dans `prospera-plateforme`,
  `contrats/assurance/expertises/`), et l'évaluation qui l'attend.** Fiche : `stories/STORY-1071.md` (D-1071-1 → 11).
  **Ajouts seuls**, sauf un comportement qui change (⚠ plus bas) ; **aucun manifeste ne change** (les deux lectures
  étaient déjà déclarées en lecture seule ; le fait est déjà en C5 `publie` d'`expertises` et `consomme` de `sinistres`).
  - **Routes neuves** (module `expertises`, garde `EXPERTISES_NOT_ENTITLED`) : `POST /api/v1/expertises/missions` (201 ;
    `{ dossierId, domaine, type, priorite?, objet, pointsATraiter?, elementsAExaminer?, roleExerce, cleIdempotence }` ;
    GEST, RESP ; une mission `A_DESIGNER`) et `POST /api/v1/expertises/missions/{id}/actes` (200 ; `{ acte, versionLue,
    roleExerce, cleIdempotence, motif?, expertId?, voie?, rapport?: { pieceId, versionPiece, chiffrage? }, decision?,
    chiffrage? }` ; treize actes : `CONFIRMER`, `DESIGNER`, `ACCEPTER`, `DECLINER`, `TRANSMETTRE`, `COMMENCER`,
    `EXAMINER`, `DEPOSER_RAPPORT`, `DEMANDER_COMPLEMENT`, `VALIDER`, `CONTESTER`, `ARBITRER`, `ANNULER`). Lectures
    servies : `GET /api/v1/expertises/missions?roleExerce=&dossierId=` et `GET …/missions/{id}?roleExerce=` (GEST,
    GREC, RESP, DG, DT, AUD ; EXPI et EXPE : leurs missions seulement). Refus : 400 `MISSION_INVALIDE`, `MOTIF_ECRIT`,
    `EXPERT_REQUIS`, `PIECE_JOINTE_OBLIGATOIRE`, `CHIFFRAGE_INVALIDE` ; 403 `DROIT_INSUFFISANT`, `HORS_MISSION` ; 404
    `MISSION_INTROUVABLE`, `EXPERT_INTROUVABLE` ; 409 `TRANSITION_MISSION_INTERDITE` (détails : `etat`, `actesPermis`),
    `COMPLEMENT_EXPERT_RECU`, `EXPERT_NON_ELIGIBLE`, `EXPERTISE_EXTERNE_IMPOSEE`, `MISSION_MEDICALE_NON_SERVIE`, ceux du
    référentiel (`AGREMENT_ECHU`, `AGREMENT_ABSENT`, `EXPERT_INACTIF`, `DOMAINE_NON_COUVERT`), `ETAT_PERIME`,
    `CLE_REUTILISEE`.
  - **Le fait** (topic `expertises.mission.changed`, sujet `expertises.mission.changed-value`, JSON Schema draft-07
    fermé, BACKWARD, clé = organisation ; publié par l'outbox du service dans la transaction de chaque acte accepté et
    de la création) : `missionId`, `dossierId`, `versionObjet` (la version de la mission : la plus haute fait foi),
    `etat` (les treize), `type`, `bloquante` (ni `VALIDEE`, ni `ARBITREE`, ni `ANNULEE`), `chiffrage` et `devise`
    (ensemble, seulement validée ou arbitrée avec un chiffrage), `changeeLe`. ⛔ Ni le domaine, ni l'objet, ni les points,
    ni un motif, ni l'expert nommé. Neuf champs classés au registre `classification-sante` (module `expertises`).
    **Consommateur** : `sinistres` (groupe `sinistres-service.missions`, spine AD-16).
  - **`sinistres`** : le fait est rangé au dossier par une commande du système (version + 1, piste `MISSION_CHANGEE`,
    `sinistres.dossier.changed@1`, sans contenu) ; `GET …/dossiers/{id}` gagne **`missions`** (`missionId`, `version`,
    `etat`, `type`, `bloquante`, `chiffrage?`, `devise?`, `changeeLe`) ; `POST …/evaluations` gagne le refus **409
    `EXPERTISE_VALIDEE`** (détails : `missions`, celles en attente et leur état) ; avec un chiffrage validé, c'est lui le
    repère : un montant qui en diffère exige un motif (`MOTIF_ECRIT`, détails : `chiffrageDExpertise`), et l'évaluation
    arrêtée porte **`chiffrageDExpertise`**.
  - ⚠️ **Un comportement change : `EXPERTISE_VALIDEE` devient une condition calculée** par la machine du dossier
    (transitions 7 et 22), sur les missions rangées au dossier. Le constat du même nom n'était posé par personne : la
    transition 7 était refusée à tout dossier (échec fermé). Désormais **un dossier sans mission passe** (FR-61), un
    dossier dont une mission est ouverte est refusé, la mission nommée (`details.missions`). Un constat
    `EXPERTISE_VALIDEE` posé à la main n'est plus lu.
  - ⚠️ **Pour un consommateur de `sinistres.dossier.changed@1`** (`liaison-assureur`, `notification`, `ged`) : chaque
    mission lue fait avancer `versionEtat` d'un rang sans changer le statut (comme une pièce contrôlée, 1001).

- **PUBLIÉ (2026-11-24, STORY-1070, prospera-sinistres-service#31, `dev` 6a0c28d) ; ANNONCÉ avant la fusion du code
  (prospera-stories #803, `main` 36d4acf), sans écart. — `prospera-sinistres-service`, module `sinistres` :
  lever une alerte bloquante du décompte (FR-55, D-1013-10).** Fiche : `stories/STORY-1070.md` (D-1070-1 → 11).
  **Ajouts seuls** ; **aucun schéma de fait ne change** (ni `dossier.changed@1`, ni `evaluation.arretee@1`) ; **aucun
  manifeste ne change** (une route d'écriture n'est pas déclarée ; la lecture reste `GET …/instruction`) ; aucune
  collection ne change (la levée est rangée dans `instruction`, déjà persisté).
  - **Route neuve** : `POST /api/v1/sinistres/dossiers/{id}/instruction/levees` (200, rend la lecture du formulaire),
    corps `{ code, motif, roleExerce, versionLue, cleIdempotence }` ; rôles GEST, GREC, RESP ; dossier `EN_INSTRUCTION`
    ou `EVALUE`. Refus : 400 `MOTIF_ECRIT` (motif < 10 caractères) ; 403 `DROIT_INSUFFISANT` ; 404 ; 409
    **`ALERTE_ABSENTE`** (neuf : pas d'alerte `BLOQUANT` de ce code au décompte du dernier enregistrement ; détails :
    `bloquantes`), **`ALERTE_DEJA_LEVEE`** (neuf), **`LEVEE_IMPOSSIBLE`** (neuf : hors fenêtre), `INSTRUCTION_NON_ENREGISTREE`,
    `TYPE_DE_SINISTRE_ABSENT`, `DECOMPTE_IMPOSSIBLE`, `DECOMPTE_INVALIDE`, `SEPARATION_DES_TACHES`, `ETAT_PERIME`,
    `CLE_REUTILISEE`.
  - **Lectures changées** (ajouts) : `GET …/dossiers/{id}/instruction` gagne **`alertes`** (les alertes du décompte du
    dernier enregistrement : `code`, `niveau`, `message` ; pour un `BLOQUANT`, `levee` ou `null`) et **`levees`**
    (l'historique : `code`, `enregistrement`, `motif`, `par`, `roleExerce`, `le`) ; `GET …/evaluations` : une évaluation
    arrêtée après une levée porte **`alertesLevees`** (les levées qui ont servi, copiées).
  - ⚠️ **Pour un écran ou un client de `POST …/evaluations`** : `ALERTE_BLOQUANTE_NON_LEVEE` ne change pas de forme
    (`details.alertes` : les codes **non levés** sur l'enregistrement en vigueur) ; une levée vaut pour l'enregistrement
    du formulaire sur lequel elle est faite (D-1070-3) : un nouvel enregistrement qui garde l'alerte la rebloque.
  - ⚠️ **Séparation des tâches** : l'auteur d'une levée devient partie (`EVALUER`, D-1070-5) : il ne valide, ne contrôle
    ni n'enregistre l'accord ensuite.

- **PUBLIÉ (2026-11-24, STORY-1069, prospera-plateforme#38, `dev` 9560b44 ; prospera-sinistres-service#30, `dev`
  a2671c6, a5fae87) ; ANNONCÉ avant la fusion du code (prospera-stories #800, `main` 4aabfd2), sans écart ; schéma
  enregistré dans Karapace (sujet neuf, BACKWARD) et accepté par la garde `classification-sante`. — un fait neuf : `sinistres.evaluation.arretee@1`
  (`prospera-sinistres-service`, module `sinistres` ; schéma dans `prospera-plateforme`, `contrats/assurance/sinistres/`).**
  Fiche : `stories/STORY-1069.md` (D-1069-1 → 11). **Ajouts seuls** ; aucune route, aucun manifeste (le fait est déjà en
  C5 `publie`), aucune collection ne change ; `prospera-assurance-service` et `prospera-liaison-assureur-service` ne
  changent pas.
  - **Le fait** (topic `sinistres.evaluation.arretee`, sujet `sinistres.evaluation.arretee-value`, JSON Schema draft-07
    fermé, BACKWARD, clé = organisation) : `dossierId`, `reference` (`DEC-`), `numeroOfficiel?`, **`versionObjet`** (= le
    `versionEtat` du `sinistres.dossier.changed@1` de la même transaction), **`rang`** (version de l'évaluation : la plus
    haute fait foi), **`montant`** (entier ≥ 1, au franc), `devise` (`XOF`), `auteurId`, `roleExerce` (`GEST`, `GREC`,
    `RESP`), `arreteeLe`, `survenuLe` ; avec un décompte : `tableVersion`, `tableDeVetusteVersion?`, `franchiseRetenue`.
    ⛔ Jamais le motif écrit, le décompte détaillé, le formulaire, la nature corporelle ni la provision (elle est à
    `assurance`, AD-11). Cinq champs classés au registre `classification-sante` (`sinistres`).
  - **Quand** : à chaque arrêt accepté (`POST …/dossiers/{id}/evaluations`, premier ou correction), tout volet ; rien pour
    un arrêt refusé ou rejoué. **Ordre dans la transaction** : `sinistres.dossier.changed@1` → `sinistres.evaluation.arretee@1`
    → `sinistres.provision.revisee@1` (motif `EVALUATION`, s'il y a une provision ouverte, 1016).
  - ⚠️ **Pour un consommateur des faits de `sinistres`** : un topic de plus (créé par le relais de l'outbox au démarrage) ;
    `sinistres.dossier.changed@1` et `provision.revisee@1` ne changent pas.
  - **Consommateur nommé par la spine (AD-16)** : **`liaison-assureur`** (C), pour l'envoi **C-14** (avec la provision
    avant et après d'`assurance.provision.changed@1`) — à écrire par C, hors de cette story (D-1069-8). `expertises` n'est
    pas consommateur (spine) : à revoir avec la mission d'expertise (1071) par un amendement si besoin.

- **PUBLIÉ (2026-11-24, STORY-1068, prospera-sinistres-service#29, `dev` 2a8f9f1, ddcf52a) ; ANNONCÉ avant la fusion
  du code (prospera-stories #796, `main` 53f9e2a), sans écart. —
  `prospera-sinistres-service`, module `sinistres` : le dossier montre la provision en vigueur, lue dans
  `assurance.provision.changed@1` (AD-11, D-1016-10).**
  Fiche : `stories/STORY-1068.md` (D-1068-1 → 11). **Ajouts seuls** ; **aucun schéma de fait ne change** ; **aucun
  manifeste ne change** (la consommation est déjà déclarée en C5) ; `prospera-assurance-service` **ne change pas**.
  - **Routes changées** (ajouts) : `GET /api/v1/sinistres/dossiers/{id}` gagne **`provision`** ; `GET …/dossiers/{id}/evaluations`
    : **`montants.provision`** prend la même forme. Forme : `{ etat, montant, tenueParAssurance: true }` avec `etat`
    `EN_VIGUEUR` (et `devise`, `sequence`, `montantAvant`, `motif`, `origine`, `effectiveLe`, `propositionId?`, `pieceId?` :
    le dernier mouvement effectif, plus haute séquence), `SANS_MOUVEMENT`, `NON_INSTALLE` (`assurance` absent ou retiré :
    « provision non tenue », C4) ou `NON_LISIBLE` (rôles hors DG, DT, RESP, GEST, AUD : annexe B, ligne 12) ; hors
    `EN_VIGUEUR`, `montant` vaut `null`, jamais 0. ⚠️ **Pour un lecteur de `montants.provision`** : la valeur d'avant
    (`{ montant: null, tenueParAssurance: true }`) gagne `etat` ; un `GREC` ou le comité y lisent `NON_LISIBLE`.
  - **Consommateur neuf** : groupe `sinistres-service.provision` sur `assurance.provision.changed` (topic créé avant
    l'abonnement ; un fait hors contrat est écarté, journalisé). « En attente du `RESP` » (`a-valider`) n'est pas lu
    (D-1068-6) : il se lit chez `assurance`.
  - **État publié** : `sinistres` projette désormais l'état du module **`assurance`** (voisin suivi, comme `reseau`) depuis
    `etat-publie.changed.<espace>` ; rien à publier de plus pour le moteur (l'état d'`assurance` y est déjà).
  - **Collection neuve** : `sinistres_provisions_en_vigueur` (une ligne par dossier provisionné, copie dérivée) ; copie
    du contrat consommé `contrat/consommes/assurance.provision.changed.json` (`prospera-plateforme@8ce4325`).

- **PUBLIÉ (2026-11-24, STORY-1067, prospera-ventes-service#15, `dev` cd5fc87 → 52971b5) ; ANNONCÉ avant la fusion du
  code (prospera-stories #792, `main` 6f939fa), sans écart. —
  `prospera-ventes-service`, module `commande` : modifier une commande (FR-35).**
  Fiche : `stories/STORY-1067.md` (D-1067-1 → 16). **Ajouts seuls** ; **aucun schéma de fait ne change** ; **aucun
  manifeste ne change** (`commande:commande:saisir` couvre déjà « modifier »).
  - **Route neuve** `POST /api/v1/commande/commandes/{commandeId}/modifications` (`commande:commande:saisir` ;
    `Idempotency-Key`) corps `{ revision, lignes?, dateLivraisonSouhaitee?, messageClient? }` (`revision` : celle de la
    commande lue ; `lignes` absent : inchangées, présent : la liste neuve entière ; date et message absents : inchangés,
    `null` : effacés) ⇒ 201 `{ …la commande, modification: { version, statut: APPLIQUEE | EN_ATTENTE_DE_STOCK | REFUSEE,
    statutDeLaCommande, demandeePar, demandeeLe, appliqueeLe, revisionAvant, revisionApres, changements: [{ champ, avant,
    apres }], montantTtcAvantMineur, montantTtcApresMineur, jugement, remplacements, refus }, rejeu }`. Qui : l'auteur de
    la commande, ou un membre qui a aussi `commande:reseau:consulter` ; une `VALIDEE` demande en plus
    `commande:commande:valider` ; sinon 403 `ROLE_NON_AUTORISE` (`details.droitRequis`). Refus : 400
    `CLE_D_IDEMPOTENCE_MANQUANTE`, `COMMANDE_SANS_LIGNE`, `MONTANT_HORS_BORNES`, `MODIFICATION_SANS_EFFET` ; 403
    `HORS_PORTEE` ; 404 `COMMANDE_INCONNUE` ; 409 `REVISION_PERIMEE` (`details` : `revisionLue`, `revision`),
    `COMMANDE_NON_MODIFIABLE`, `VALIDATION_EN_COURS`, `COMMANDE_FACTUREE` (`factureId`, `numero` : un avoir),
    `MODIFICATION_EN_COURS`, `POINT_DE_STOCK_CHANGE` (`ajoutes`, `vides`), `ARTICLE_SANS_PRIX`, `UNITE_NON_VENDUE`,
    `CREDIT_BLOQUE`, `PLAFOND_INCONNU`, `STOCK_NON_INSTALLE`, `ENCOURS_NON_INSTALLE`, `PLAFOND_CREDIT_DEPASSE`,
    `STOCK_INSUFFISANT`, `CLE_REUTILISEE_AVEC_AUTRE_CHARGE` ; 503 `RESERVATION_INDISPONIBLE` (la modification attend :
    rejouer la même demande).
  - **Route neuve** `GET /api/v1/commande/commandes/{commandeId}/modifications` (`commande:reseau:consulter` ou
    `commande:portefeuille:consulter`, portée de lecture ; 404 `COMMANDE_INCONNUE`) ⇒ `{ modifications: [...] }` par
    version.
  - **Routes changées** (ajouts) : la commande lue gagne `modifications` (nombre appliqué) et `modificationEnCours`
    (`{ version, depuis }` ou `null`) ; `POST /commandes/{commandeId}/annulation` peut refuser 409 `MODIFICATION_EN_COURS`.
  - **Faits** (schémas inchangés) : après la modification d'une commande `VALIDEE`, **`commande.commande.validee@1` et
    `commande.commande.chiffree@1` repartent pour la même commande à un rang plus haut** (états absolus : garder le plus
    haut rang ; `facturation` le fait déjà) ; `commande.engagement-tiers.changed@1` suit la différence (relevé à la
    transaction 1 si le TTC monte, rendu si `stock` refuse). `commande.bon-livraison.emis@1` n'est pas republié : un bon
    garde son identité et son numéro, ses lignes suivent la commande.
  - **Port `stock`** (AD-8, pour l'API de réservation de `stock` quand elle existera) : `remplacer({ organisationId, cle:
    <commandeId>:<version>, lignes: [{ cle: <commandeId>:<version>:<rang du bon>.<ligne>, reservation: <bonId>:<ligne>,
    bonId, ligne, pointDeStockId, articleId, quantite }] })` : toutes ou aucune, idempotent par `cle`, 0 = rendue ;
    réponses `REMPLACEE`, `REFUSEE` (`STOCK_INSUFFISANT`, `lignes`), `INDISPONIBLE`.
  - **Collection neuve** : `commande_modifications` (au plan d'effacement C13). **Champ neuf** sur `commande_bons` :
    `derniereLigne` (facultatif).

- **PUBLIÉ (2026-11-24, STORY-1066, prospera-ventes-service#14, `dev` d9f4264 → adaa2bb) ; ANNONCÉ avant la fusion du
  code (prospera-stories #782, `main` 24049e4), sans écart ; schémas vérifiés au registre (Karapace, contre les versions
  d'`origin/dev`). — `prospera-ventes-service`, module `facturation` : l'avoir.**
  Fiche : `stories/STORY-1066.md` (D-1066-1 → 14). **Ajouts seuls** ; un fait neuf publié (déjà déclaré au manifeste) ;
  un schéma relâché ; **manifeste `facturation` 1.1.0** (C7 : + `facturation:avoir:valider` ; D-1065-15).
  - **Routes neuves** (préfixe `/api/v1/facturation`) : `POST /factures/{factureId}/avoirs` (`facturation:avoir:emettre`
    ; au-delà du seuil, + `facturation:avoir:valider` ; `Idempotency-Key`) corps `{ motif: RETOUR_DE_MARCHANDISE |
    ERREUR_DE_PRIX | REMISE_COMMERCIALE | LITIGE_DE_LIVRAISON | ERREUR_DE_FACTURATION, texte?, nature: TOTAL | LIGNES |
    MONTANT, lignes?: [{ ligne, quantite, prixUnitaireHtMineur? }], montant?: { montantHtMineur, tauxTvaPourDixMille } }`
    ⇒ 201 l'avoir (`avoirId`, `numero` `AV-…`, `factureId`, `factureNumero`, `motif`, `texte`, `nature`, `lignes`, `tva`,
    HT, TVA, TTC, `ordre`, `cumulTtcMineur`, `resteACrediterTtcMineur`, `soldeLaFacture`, `statut: EMIS`, `emisLe`,
    `emisPar`, `pdf`, `rejeu`), 200 au rejeu ; 400 `AVOIR_INVALIDE` (`details.erreurs`), `CLE_D_IDEMPOTENCE_MANQUANTE` ; 403
    `VALIDATION_DU_DAF_REQUISE` (`details` : `seuilMineur`, `montantTtcMineur`), `HORS_PORTEE` ; 404 `FACTURE_INCONNUE` ;
    409 `AVOIR_SUPERIEUR_A_LA_FACTURE` (`details` : ce qui dépasse, le reste à créditer ; aucun numéro consommé),
    `CLE_REUTILISEE_AVEC_AUTRE_CHARGE`. `GET /factures/{factureId}/avoirs`, `GET /avoirs/{avoirId}` (404 `AVOIR_INCONNU`),
    `GET /avoirs/{avoirId}/pdf` (`application/pdf`, `ETag`, `X-Empreinte-Sha256` ; 409 `PDF_EN_ATTENTE`,
    `PDF_INDISPONIBLE` ; 500 `PDF_ALTERE`) : `facturation:facture:consulter`.
  - **Routes changées** (ajouts) : `PUT /numerotation/{serie}` accepte `avoirs` (la suite de Sage des avoirs, une fois) ;
    `GET /numerotation` rend aussi la série `avoirs` ; la facture rendue gagne `statut` (`EMISE | PARTIELLE | PAYEE |
    CLOTUREE | ANNULEE_PAR_AVOIR`) et `avoirs { nombre, montantHtMineur, montantTvaMineur, montantTtcMineur,
    resteACrediterTtcMineur }` ; les paramètres de la facture gagnent `seuilValidationAvoirMineur` (500 000 par défaut, de
    0 à 10¹², **facultatif au `PUT`**, rendu par toute version lue).
  - **Fait neuf publié** : `facturation.avoir.emis@1` (topic `facturation.avoir.emis`, clé `<organisationId>:<factureId>`,
    schéma fermé `facturation.avoir.emis-value` en BACKWARD) : `avoirId`, `numero`, `factureId`, `factureNumero`,
    `commandeId`, `livraisonId` (`null`), `tiersId`, `perimetre`, `devise`, `motif`, `nature`, `lignes` (`ligne`,
    `articleId`, `quantite`, `prixUnitaireHtMineur`, `tauxTvaPourDixMille`, `montantHtMineur` ; vide pour un montant libre),
    `tva` (par taux), `montantHtMineur`, `montantTvaMineur`, `montantTtcMineur`, `ordre`, `cumulTtcMineur`,
    `resteACrediterTtcMineur`, `soldeLaFacture`, `emisLe`, `rang` (1). Ni désignation, ni nom, ni texte libre.
  - **Fait relâché** : `facturation.serie.changed@1` — l'énumération `["factures"]` de `serie` est **retirée**
    (BACKWARD, vérifié au registre avant la fusion) ; la série `avoirs` (`prefixe` `AV-`) y paraît. Un consommateur qui
    ne gardait que la tête des factures filtre `serie = factures`.
  - **Collections neuves** : `facturation_avoirs`, `facturation_credits_des_factures`, `facturation_pdfs_avoirs`.
  - **Pour B** : voir « Demandes aux autres groupes » (le droit, le manifeste 1.1.0, le consommateur de `paiement`).

- **PUBLIÉ (2026-11-24, STORY-1065, prospera-ventes-service#13, `dev` 3242844, ca44566, 5929438) ; ANNONCÉ avant la
  fusion du code (prospera-stories #763), sans écart. — `prospera-ventes-service`, module `facturation` : les
  mentions légales, le PDF figé, le lien public d'envoi.** Fiche : `stories/STORY-1065.md` (D-1065-1 → 15 ; la version
  du manifeste, restée en 1.0.0, monte avec 1066 : D-1065-15). **Ajouts
  seuls** ; **aucun fait ne change** (`facturation.facture.emise@1` ne porte ni mention ni PDF) ; **manifeste
  `facturation` amendé** (C7 : + `facturation:parametres:modifier`, recopié à l'octet dans `ventes`).
  - **Routes neuves** (préfixe `/api/v1/facturation`) : `GET /parametres` (un droit du module) et `PUT /parametres`
    (`facturation:parametres:modifier` ; corps `{ versionAttendue, valeurs, motif }` ; 400 `PARAMETRES_INVALIDES`
    `details.erreurs`, 409 `PARAMETRES_VERSION_PERIMEE`) : `valeurs = { emetteur: { raisonSociale, formeJuridique,
    capital, adresseDuSiege, nif, rccm, regimeFiscal, rib, mobileMoney }, mentionsExigees: [codes], penalitesDeRetard,
    escompte, dureeDuLienJours (7), conservationAnnees (10) }` ; `GET /factures/{factureId}/pdf`
    (`facturation:facture:consulter` ; `application/pdf`, `ETag`, `X-Empreinte-Sha256` ; 409 `PDF_EN_ATTENTE`,
    `PDF_INDISPONIBLE` ; 404 `FACTURE_INCONNUE` ; 500 `PDF_ALTERE`) ; `POST /factures/{factureId}/liens`
    (`facturation:facture:emettre`, `Idempotency-Key` ; 201 `{ lienId, factureId, numero, url, creeLe, expireLe, etat,
    ouvertures, rejeu }`, l'`url` rendue une seule fois, `null` au rejeu) ; `GET /factures/{factureId}/liens`
    (consulter ; jamais le jeton) ; `POST /factures/{factureId}/liens/{lienId}/revocation` (émettre ; 404 `LIEN_INCONNU`) ;
    **`GET /liens-publics/{jeton}`, publique** (sans compte : le PDF `inline` ; 404 `LIEN_INCONNU`, 410 `LIEN_EXPIRE`,
    `LIEN_REVOQUE`, 503 `PDF_EN_ATTENTE`, 429 au-delà de 30 ouvertures par minute et par adresse).
  - **Routes changées** (ajouts) : `POST /factures` peut refuser **409 `MENTION_OBLIGATOIRE_MANQUANTE`** (`details.manquantes
    : [{ code, fiche: ORGANISATION | POINT_DE_VENTE | ARTICLE | PARAMETRES, id }]`, aucun numéro consommé) ; la facture
    rendue gagne `parametresVersion`, `mentions` (émetteur, client, désignations, pénalités, escompte, conservation) et
    `pdf { etat: EN_ATTENTE | PRODUIT | ECHEC, empreinteSha256, octets, produitLe }`.
  - **Collections neuves** : `facturation_parametres`, `facturation_clients_lus` et `facturation_articles_lus` (futures
    projections de `pdv` et de `catalogue`, remplies par personne aujourd'hui), `facturation_pdfs`,
    `facturation_liens_publics`. **Configuration** : `FACTURATION_LIENS_BASE_URL`, `FACTURATION_PDF_INTERVALLE_MS`.
    **Dépendance** : `pdfkit` 0.19.1 (épinglée) ; polices Liberation Sans (SIL OFL 1.1) dans le dépôt.
  - **Pour B** : voir « Demandes aux autres groupes » (le droit au catalogue de tenant d'`auth`).

- **PUBLIÉ (2026-11-18, STORY-1064, prospera-plateforme#37, `dev` 50c12a6, étiquette `jeu-grossiste-golfe-v1.2` ;
  prospera-ventes-service#12, `dev` edb3f8f) ; ANNONCÉ avant la fusion du code (prospera-stories #715), sans écart. —
  `prospera-plateforme`, jeu « Grossiste du Golfe » 1.2.0 : le fichier des comptes.** Fiche : `stories/STORY-1064.md`
  (D-1064-1 → 9). Aucun manifeste, aucun fait, aucune route, aucun droit ne change ; `jeu-demonstration@1` n'est pas
  touché (il est à B).
  - **Fichier neuf** `comptes.json` à la racine de `grossiste-golfe-petit/`, `grossiste-golfe/`, `grossiste-golfe-grand/`
    (8, 16, 44 comptes) : `{ objet, cle, prenom, nom, roleMetier }`, le corps de la pose d'auth (STORY-972). Le bureau
    (`compte` : Akossiwa ATTISSO, Mensah KPOGO, Yawa AMEDOME, Ayité GBADOE), puis un compte par agent (`commercial`,
    `COM-nn`, prénom et nom de `terrain/commercial.json`).
  - **Le jeu 1.2.0** (étiquette `jeu-grossiste-golfe-v1.2` après la fusion) : les neuf fichiers de données de 1.1.0
    inchangés à l'octet ; `jeu.json` change de version, de `generateur.source` et ajoute `generateur.parametres.comptes`.
  - **Identités** : un compte a l'identifiant `identifiantDuJeu(org, objet, cle)` ; celui d'un agent est son commercial de
    `terrain` (et son `saisiePar` chez `commande`). Vecteurs (organisation `665f1c2a9b1e8a0012345678`), figés dans le
    générateur et dans `ventes` : `COM-01` `c6e2275ff50ddb28e5cf12c2`, `AKOSSIWA` `a4408f644e46aee756455091`, `MENSAH`
    `e47c3a156183ff30ed0ffc1a`, `YAWA` `df4829148668086cc8a39a72`, `AYITE` `d2d106c1f6f43af99764ba0c`.
  - **Pour B** : voir « Demandes aux autres groupes » (`comptes` dans `jeu-demonstration@1`, la pose par le catalogue).

- **PUBLIÉ (2026-11-18, STORY-1063, reseau-service#16, `dev` 25de958 → 4b55ac1 ; prospera-plateforme#36, `dev` 26977ca,
  étiquette `jeu-grossiste-golfe-v1.1`) ; ANNONCÉ avant la fusion du code (prospera-stories #712), sans écart. —
  `reseau-service`, routes C13 du module ; `prospera-plateforme`, jeu « Grossiste du Golfe » 1.1.0.** Fiche :
  `stories/STORY-1063.md` (D-1063-1 → 12). **Aucun manifeste amendé** (les routes sont déjà déclarées à
  `routesInstance`), aucun fait neuf, aucun droit neuf.
  - **Routes servies** (au moteur seul, limitées à son organisation, en essai seulement : `KAFKA_ESPACE=ESSAI`) : `POST
    /api/v1/instance/reseau/{organisationId}/import` (`import-c13-demande@1` → `import-c13-reponse@1`), objets
    **`hierarchie`** (`{ profondeurMax, libellesDeNiveaux }` : le gabarit), **`zone`** (`{ cle, nom, type, localites }`,
    sans parent), **`rattachement`** (`{ lieu: POINT_DE_VENTE|ENTREPOT, cle, zone, role: PRINCIPAL|SECOURS }`) ; `POST
    /api/v1/instance/reseau/{organisationId}/effacement` (`FIN_ESSAI` ; `effacement-c13-accuse@1`, `module: reseau`).
    Refus du socle C13 de 1058 (`ESPACE_REEL_REFUSE`, `ENREGISTREMENT_INVALIDE` avec le rang, `REFERENCE_INCONNUE`,
    `IDEMPOTENCE_REUTILISEE`, `IDENTITE_DE_SERVICE_REQUISE`, `ORGANISATION_HORS_JETON`…).
  - **Le jeu 1.1.0** (`jeux-demonstration/grossiste-golfe*/`, étiquette `jeu-grossiste-golfe-v1.1` après la fusion) :
    une part **`reseau`, la première**, avant `commande` et `terrain` ; leurs fichiers de 1.0.0 inchangés à l'octet.
  - **Identifiants** : une zone du jeu a l'identifiant `identifiantDuJeu(org, 'zone', clé)` (celui que `commande` et
    `terrain` portent déjà en `noeudId`) ; un lieu rattaché porte l'identifiant de `commande` (`point-de-vente`,
    `point-de-stock`). La zone d'un point de vente ou d'un point de stock se lit par `GET
    /api/v1/resolution?lieuType=POINT_DE_VENTE|ENTREPOT&lieuId=…` (route existante).
  - **Pour B** : voir « Demandes aux autres groupes » (le passage du catalogue à `v1.1`).

- **PUBLIÉ (2026-11-18, STORY-1062, prospera-ventes-service#11, `dev` 339a1ad → f49f3a6) ; ANNONCÉ avant la fusion du
  code (prospera-stories #698), sans écart ; schémas enregistrés en BACKWARD (Karapace, contre les versions
  d'`origin/dev`). — `prospera-ventes-service`, modules `commande` et `facturation` : le numéro `CMD-`, la commande
  transmise du terrain, l'annulation.** Fiche : `stories/STORY-1062.md`
  (D-1062-1 → 13). **Manifeste `facturation` amendé** (C5) : + consommé `commande.commande.annulee@1` (recopié à l'octet
  dans `ventes`). Le manifeste `commande` ne change pas (`commande.commande.annulee@1` et `commande:commande:annuler` y
  sont déjà).
  - **Fait neuf publié** : `commande.commande.annulee@1` (topic `commande.commande.annulee`, clé
    `<organisationId>:<commandeId>`, schéma `commande.commande.annulee-value` en BACKWARD) : `commandeId`, `numero`
    (`CMD-…` ou `null`), `pointDeVenteId`, `noeudId`, `canal`, `statutAvant`, `motif` (`CLIENT_ANNULE`,
    `ERREUR_DE_SAISIE`, `RUPTURE`, `PLAFOND_DE_CREDIT`, `AUTRE`), `bons` (`bonId`, `numero` `BL-` ou `null`,
    `pointDeStockId`), `annuleeLe`, `rang`. Ni prix, ni montant, ni texte libre. Consommé par `facturation` (même
    groupe `ventes-service.commandes-chiffrees`).
  - **Fait relâché** : `commande.serie.changed@1` porte aussi la série `commandes` (préfixe `CMD-`) : les
    énumérations de `serie` et de `prefixe` sont **retirées** (BACKWARD, vérifié au registre). Un consommateur qui
    gardait la tête des seuls bons filtre `serie = bons-livraison`.
  - **Routes** : `POST /api/v1/commande/commandes` sert le canal `TERRAIN` (la commande naît `TRANSMISE` ; corps
    `+ visiteId?`, `+ lignes[].grilleVersion`, exigée sur ce canal : 400 `GRILLE_VERSION_MANQUANTE` ; 409
    `COMMANDE_PROBABLEMENT_DOUBLE`) ; `CANAL_NON_SERVI` n'est plus rendu. **Neuve** : `POST
    /api/v1/commande/commandes/{commandeId}/annulation` (`commande:commande:annuler`, `Idempotency-Key`, corps `{ motif,
    texte? }`) ⇒ 201 la commande (+ `rejeu`, `liberations`) ; 400 `MOTIF_A_PRECISER` ; 404 ; 403 `HORS_PORTEE` ; 409
    `TRANSITION_INTERDITE`, `COMMANDE_FACTUREE`, `COMMANDE_DEJA_ANNULEE`, `CLE_REUTILISEE_AVEC_AUTRE_CHARGE`. `POST
    /api/v1/commande/validations` : `+ prixConfirmes?: { revision }` ; 409 `PRIX_CHANGE` (`details` : `revision`,
    `montantTtcMineur`, `lignes` avant et après). `POST /api/v1/facturation/factures` : 409 `COMMANDE_ANNULEE`.
  - **Lectures** (ajouts) : la commande rend `numero`, `revision`, `visiteId`, `ecartDePrix`, `annulation`, `lignes[]
    .grilleVersionAffichee`, `bons[].annuleLe` ; un bon peut être `ANNULE`. Les paramètres de `commande` gagnent
    `fenetreCommandeDoubleMinutes` (30 par défaut, de 1 à 1 440), **facultatif au `PUT`** (la forme de 1049 reste
    valide) et rendu par toute version lue.
  - **Aucun droit neuf** ; `commande:commande:annuler` est déjà dans la table d'accès d'`auth` (DC, RESP_VENTES,
    COMPTABLE). Rien n'est demandé aux autres groupes.

- **PUBLIÉ (2026-11-18, STORY-1061, prospera-ventes-service#10, `dev` 33bd0e7 → 68b293c) ; ANNONCÉ avant la fusion du
  code (prospera-stories #689), sans écart ; schémas enregistrés en BACKWARD (Karapace, contre les versions d'`origin/dev`).
  — `prospera-ventes-service`, module `facturation` : la suite de Sage posée avant la première facture, le format du
  numéro, le règlement de la facture lu chez `paiement`.** Fiche : `stories/STORY-1061.md` (D-1061-1 → 13). Aucun manifeste amendé : le droit (`facturation:numerotation:administrer`), le
  fait publié (`facturation.serie.changed@1`) et le fait lu (`paiement.creance.changed@1`) y sont déjà.
  - **Routes neuves** (garde `FACTURATION_NOT_ENTITLED`, table d'accès) :
    - `PUT /api/v1/facturation/numerotation/factures` (**`facturation:numerotation:administrer`**, le `DAF`) corps
      `{ format: { prefixe, annee, separateur, largeur }, dernierNumero, gelLe }` ⇒ 201 `{ serie, format, reprise:
      { dernierNumero, rang, annee, gelLe, poseeLe, posePar }, dernier, epoque, prochainNumero, rejeu }` ; la même suite
      rejouée : 200 (`rejeu: true`). Refus : 400 `SUITE_INVALIDE` (`details.erreurs`) ; 409 `SUITE_DEJA_REPRISE`, 409
      `NUMEROTATION_DEJA_ENGAGEE` (une facture a déjà été émise par Prospera).
    - `GET /api/v1/facturation/numerotation` (`facturation:numerotation:administrer` ou `facturation:facture:consulter`)
      ⇒ `{ series: [{ serie, format, reprise | null, dernier, epoque, trous, prochainNumero }] }`.
  - **Champ neuf** dans toute facture rendue (`POST /facturation/factures`, `GET …/factures/{id}`, `POST …/creance`) :
    `reglement: { statut: INCONNU|EMISE|PARTIELLE|PAYEE|CLOTUREE, enRetard, joursDeRetard, resteDuMineur,
    resteDuAfficheMineur, encaisseMineur, declareMineur, tropPercuMineur, revision, lueLe }` (montants `null` tant que
    `INCONNU`) : lu de `paiement`, jamais tenu par `facturation`.
  - **Comportement qui change** : une organisation dont la suite est posée numérote ses factures dans le format de la
    suite, à partir du rang repris + 1 (`FAC-2026-8821` ⇒ `FAC-2026-8822`). **Sans suite, rien ne change** (`FAC-AAAA-NNNNNN`
    depuis 1, Q-D-10).
  - **Schémas relâchés (ajout de liberté, rien de renommé ; compatibilité BACKWARD vérifiée au registre avant la
    fusion)** : `facturation.facture.emise-value`, champ `numero` : le motif `^FAC-[0-9]{4}-[0-9]{6,}$` est retiré (le
    numéro suit le format de la série) ; `facturation.serie.changed-value`, champ `prefixe` : l'énumération `["FAC-"]` est
    retirée. **Pour B** (consommateur à venir de `facturation.facture.emise@1`) : ne pas valider le numéro sur `FAC-` ;
    c'est un libellé, la clé reste `factureId`.
  - **Fait publié de plus** : `facturation.serie.changed@1` part aussi à la pose de la suite (`dernier` = le rang repris).
  - **Fait lu de plus** : `paiement.creance.changed` par un groupe neuf, `ventes-service.reglements` (depuis le début),
    variable facultative `KAFKA_REGLEMENTS_GROUP_ID`. **Pour B** : rien à faire ; si la charge change, le dire ici.
  - **Collections neuves** : `facturation_suites_numerotation`, `facturation_creances_lues`.

- **PUBLIÉ (2026-11-18, STORY-1060, prospera-plateforme#32, `dev` 8c61c48, étiquette `calendrier-distributeur-v1` ;
  prospera-terrain-service#4, `dev` fd5f4ee → 17bdba7) ; ANNONCÉ avant la fusion du code (prospera-stories #681), sans
  écart. — `prospera-plateforme` (`contrats/distributeur/`) et
  `prospera-terrain-service` (module `terrain`) : le calendrier de l'organisation, paramètre versionné, lu à l'import.**
  Fiche : `stories/STORY-1060.md` (D-1060-1 → 11). Tout est AJOUT ; un comportement change (la date des plans importés).
  - **Bibliothèque neuve** : `contrats/distributeur/src/calendrier.ts`, étiquette **`calendrier-distributeur-v1`**
    (1.0.0), copiée à l'octet par `terrain` (puis `pilotage`, FR-85). Aucun fichier de B touché (dossier de D déjà lu par
    les scripts racines) ; `contrats/distributeur/package.json` exporte `./calendrier`.
  - **Routes neuves** de `terrain` (garde `TERRAIN_NOT_ENTITLED`, table d'accès) : `GET /api/v1/terrain/parametres`
    (l'un des droits du module) ; `GET /api/v1/terrain/parametres/versions/{version}` (idem ; 404
    `PARAMETRES_VERSION_INCONNUE`) ; `PUT /api/v1/terrain/parametres` (**`terrain:parametres:modifier`**) corps
    `{ versionAttendue, valeurs: { calendrier: { joursTravailles, joursFeries } }, motif }` ⇒ la version suivante ; 400
    `PARAMETRES_INVALIDES` (`details.erreurs`), 409 `PARAMETRES_VERSION_PERIMEE` (`details.versionCourante`). Réponse :
    `{ version, valeurs, effetLe, auteur, motif }`.
  - **Droit neuf** au manifeste `terrain` (amendé dans cette PR, C7) : `terrain:parametres:modifier` ⇒ **→ B** (catalogue
    des droits de tenant). Jusqu'à lui, `PUT` répond 403 `DROIT_INSUFFISANT` à tous (échec fermé).
  - **Comportement qui change** : la route C13 d'import de `terrain` (contrat inchangé) date les plans de journée par le
    calendrier de l'organisation, et non plus « hors dimanche » : un jour férié du calendrier par défaut (25 décembre,
    1er janvier…) est sauté. Chaque plan porte `parametresVersion` (champ neuf de `terrain_plans_de_journee`).
  - **Collection neuve** : `terrain_parametres` (une version par changement, la première posée à la première lecture ou
    au premier import), effacée par la route C13 d'effacement (plan de 1058). Aucun fait publié (D-1060-10).

- **PUBLIÉ (2026-11-17, STORY-1059, prospera-ventes-service#8, `dev` 1c1e944 → bd8d211) ; ANNONCÉ avant la fusion du
  code (prospera-stories #666). Un écart : `COMMANDE_INCONNUE` n'est pas émis (un `commandeId` mal formé rend la 400 de
  validation, une commande inconnue de `facturation` 409 `COMMANDE_NON_FACTURABLE`). Schémas enregistrés en BACKWARD
  (`commande.commande.chiffree-value`, `facturation.facture.emise-value`, `facturation.serie.changed-value`). —
  `prospera-ventes-service`, modules `facturation` et `commande` : la facture émise, sa Créance ouverte dans
  `paiement`, trois faits neufs publiés, la Créance projetée.**
  Fiche : `stories/STORY-1059.md` (D-1059-1 → 12). Tout est AJOUT : aucune route, aucun topic, aucun champ existants ne
  changent. Manifestes amendés dans cette PR (C5) : `commande` publie `commande.commande.chiffree@1` et consomme
  `facturation.facture.emise@1` ; `facturation` publie `facturation.serie.changed@1` et consomme
  `commande.commande.chiffree@1` (les trois noms sont au catalogue `contrats-distributeur-v1`).
  - **Routes neuves** (garde `FACTURATION_NOT_ENTITLED`, droits de la table d'accès, portée du nœud de la commande) :
    - `POST /api/v1/facturation/factures` (`facturation:facture:emettre` ; `Idempotency-Key` exigée) : corps
      `{ commandeId }` (une commande `VALIDEE`) ; 201 la facture `{ factureId, numero (FAC-AAAA-NNNNNN), commandeId,
      mode: DES_LA_VALIDATION, tiersId, perimetre, devise, lignes, montantHtMineur, tva, montantTvaMineur,
      montantTtcMineur, echeanceLe, emiseLe, bons, ouvertureDeLaCreance: { etat: OUVERTE|A_OUVRIR|REFUSEE, motif?,
      tentatives, ouverteLe?, cleRegistre? }, rejeu }`. Rejeu (même clé, ou même commande) : la même facture, aucun
      numéro de plus.
    - `GET /api/v1/facturation/factures/{factureId}` (`facturation:facture:consulter`) ; hors portée ou inconnue : 404
      `FACTURE_INCONNUE`.
    - `POST /api/v1/facturation/factures/{factureId}/creance` (`facturation:facture:emettre`) : relance l'ouverture de
      la Créance (même clé chez `paiement`) ; rend la facture.
  - **Codes neufs** : `CLE_D_IDEMPOTENCE_MANQUANTE`, `COMMANDE_INCONNUE` (400/404), `COMMANDE_NON_FACTURABLE`,
    `CONDITIONS_REGLEMENT_MANQUANTES`, `CLE_REUTILISEE_AVEC_AUTRE_CHARGE` (409), `HORS_PORTEE` (403),
    `FACTURE_INCONNUE` (404).
  - **Appel sortant** : `PUT {PAIEMENT_SERVICE_URL}/api/v1/creances/sources/FACTURE/{factureId}` (B-963), jeton du
    membre qui émet, corps `{ tiersId, perimetre, montantOrigineMineur, devise, echeanceLe, libelle }`. **Pour B** :
    aucune action ; la route est rejouée sur la même clé (relance, rejeu), comme votre fiche le permet.
  - **Faits neufs** (outbox `socle_outbox`, topic sans `@1`, `schemaVersion: 1`, enveloppe `eventId`, `schemaVersion`,
    `occurredAt`, `organisationId` ; schémas dans `contrat/schemas/`, au registre en **BACKWARD**) :
    - `commande.commande.chiffree` (clé `<organisationId>:<commandeId>`), dans la transaction où la commande passe
      `VALIDEE` : `commandeId`, `pointDeVenteId`, `noeudId`, `canal`, `perimetre`, `devise`, `lignes[{ ligne,
      articleId, pointDeStockId, quantite, prixUnitaireHtMineur, tauxTvaPourDixMille, montantHtMineur }]`, `tva[]`,
      `montantHtMineur`, `montantTvaMineur`, `montantTtcMineur`, `bons[{ bonId, numero, pointDeStockId }]`,
      `valideeLe`, `rang` — **jamais la marge** (donnée privée) ;
    - `facturation.facture.emise` (clé `<organisationId>:<factureId>`) : `factureId` (le `sourceId` de la Créance),
      `numero`, `commandeId`, `livraisonId` (`null`), `tiersId`, `perimetre`, `devise`, `montantHtMineur`,
      `montantTvaMineur`, `montantTtcMineur`, `echeanceLe`, `emiseLe`, `rang` — **la charge que B attend pour son
      consommateur** (D-965-9 ; écart à la proposition : `montantTtcMineur`) ;
    - `facturation.serie.changed` (clé `<organisationId>:factures`) : `serie`, `prefixe`, `dernier`, `epoque`.
  - **Faits lus** (groupes neufs, depuis le début, §1.9) : `ventes-service.creances` (`paiement.creance.changed`,
    `facturation.facture.emise`) ; `ventes-service.commandes-chiffrees` (`commande.commande.chiffree`).
  - **Comportement qui change pour `commande`** : dès que la Créance d'une organisation est projetée, une commande à
    crédit n'est plus refusée `ENCOURS_NON_INSTALLE` : elle est jugée sur l'encours (`PLAFOND_CREDIT_DEPASSE` au-delà) ;
    l'engagement baisse du TTC d'une facture à la réception de sa Créance (et publie son état absolu).
  - **Collections neuves** : `facturation_factures`, `facturation_commandes_chiffrees`,
    `facturation_conditions_reglement` (projection future de `pdv.point-de-vente.changed@1`, remplie par personne
    aujourd'hui), `facturation_series`, `commande_factures`. **Variables** (facultatives) : `PAIEMENT_SERVICE_URL`
    (absente : `A_OUVRIR`, motif `PAIEMENT_NON_CONFIGURE`), `PAIEMENT_DELAI_MS`, `FACTURATION_RELANCE_CREANCE_MS`,
    `KAFKA_CREANCES_GROUP_ID`, `KAFKA_COMMANDES_CHIFFREES_GROUP_ID`.

- **PUBLIÉ (2026-11-17, STORY-1058 ; prospera-ventes-service#7 `dev` 88ee146 → 7f674ef, prospera-terrain-service#3
  `dev` cefe9b9, 068e1c0, prospera-plateforme#30 `dev` d36623b) ; ANNONCÉ avant la fusion du code (prospera-stories
  #662). Aucun écart avec l'annonce ; le `commercial` du jeu porte aussi sa `commune`. — `prospera-ventes-service` (module `commande`),
  `prospera-terrain-service` (module `terrain`) : les routes C13 d'import et d'effacement ; `prospera-plateforme` : le
  jeu « Grossiste du Golfe ».** Fiche : `stories/STORY-1058.md` (D-1058-1 → 14). Tout est AJOUT : aucune route, aucun
  topic, aucun champ existants ne changent.
  - **Routes neuves** (déjà déclarées aux manifestes, `routesInstance`), aux corps exacts de `contrats-instance-v1`
    (copies à l'octet) : `POST /api/v1/instance/commande/{organisationId}/import` et `…/effacement`,
    `POST /api/v1/instance/terrain/{organisationId}/import` et `…/effacement`. Import : `IMPORTE`, puis `DEJA_IMPORTE` ;
    effacement : `EFFACE`, puis `DEJA_EFFACE`. **Seul le jeton de service du moteur** (`identite: MOTEUR`, limité à
    l'organisation du chemin) ; **seulement dans un espace d'essai** (`INSTANCE_ESPACE=ESSAI`, variable neuve des deux
    services, absente ⇒ réel). Refus : 401 `JETON_DE_SERVICE_INVALIDE` ; 403 `IDENTITE_DE_SERVICE_REQUISE`,
    `ORGANISATION_HORS_JETON`, `ESPACE_REEL_REFUSE` ; 400 `IMPORT_HORS_CONTRAT`, `EFFACEMENT_HORS_CONTRAT`,
    `ORGANISATION_INCOHERENTE` ; 409 `IDEMPOTENCE_REUTILISEE` ; 422 `SOURCE_NON_SERVIE` (`DOSSIER_INSTALLATION`),
    `MOTIF_NON_SERVI` (`FIN_CONTRAT`), `OBJET_NON_IMPORTABLE`, `ENREGISTREMENT_INVALIDE`, `REFERENCE_INCONNUE`.
  - **Un jeton de service sur toute autre route** de `ventes` ou de `terrain` : 403 **`IDENTITE_DE_SERVICE_REFUSEE`**
    (code de garde neuf dans les deux services, celui du catalogue et du LC fictif).
  - **Objets importés** : `commande` ← `point-de-vente`, `plafond`, `prix` (ils remplissent `commande_points_de_vente`,
    `commande_plafonds`, `commande_prix`) ; `terrain` ← `commercial`, `point-de-vente`, `plan-de-journee`. Les références
    sont des clefs du jeu, traduites par `identifiantDuJeu(organisationId, objet, clef)` (24 hex de
    `sha256("jeu-demonstration|<org>|<objet>|<clef>")`, D-1058-4) : **pour B** (comptes du jeu, `objet = commercial`), et
    pour les parts futures de `reseau`, `pdv`, `catalogue`, `stock`.
  - **Jeux** : `jeux-demonstration/grossiste-golfe-petit/`, `grossiste-golfe/`, `grossiste-golfe-grand/` (deux parts,
    `commande` puis `terrain`), étiquette `jeu-grossiste-golfe-v1`. **Pour B** : `INSTALLATION_SERVICES` doit nommer
    `commande` (ventes) et `terrain` ; une ligne du tableau du README de la plateforme (dossiers de D).

- **PUBLIÉ (2026-11-17, STORY-1057, prospera-assureur-fictif#5, `dev` 51f2639 → f9bbea5) ; ANNONCÉ avant la fusion
  du code (prospera-stories #658). Aucun écart avec l'annonce. — `prospera-assureur-fictif` : les cinq routes de
  vérification C13, la recette de la démo, la boîte aux lettres fermée après un effacement.** Ajouts au cycle
  d'administration (`POST /assureur-fictif/cycle`) : `fermee: true` quand l'organisation est effacée. Fiche :
  `stories/STORY-1057.md` (D-1057-1 → 9). Rien d'existant ne change de forme : ni l'API du LC (`/lc/echange`), ni le fil
  (lots, accusés, numéros), ni l'import et l'effacement C13, ni l'administration.
  - **Routes neuves** (déjà déclarées au manifeste, C13 points 2 et 8), sous le seul jeton de service du **moteur**
    (`identite: MOTEUR`, limité à l'organisation du chemin ; sinon 403 `IDENTITE_DE_SERVICE_REQUISE`,
    `ORGANISATION_HORS_JETON`), hors de la garde du module :
    `POST /api/v1/instance/assureur-fictif/{organisationId}/verifications/<code>`, corps ignoré, `Idempotency-Key`
    acceptée (aucune ne modifie l'organisation). Réponse 200 au contrat **`verification-installation@1`**
    (`{ schemaVersion: 1, code, voyant: VERT|ORANGE|ROUGE, mesure, detail, action? }`, copie à l'octet de
    `platform-catalog-service/contrat/verification-installation.schema.json`). Codes : `assureur-fictif-absent-du-reel`,
    `objets-de-l-annexe-c`, `numero-sans-trou`, `jeu-sans-personne-reelle`, `remise-a-zero` ; tout autre : 404
    `VERIFICATION_INCONNUE`. **Pour B** : `INSTALLATION_SERVICES=assureur-fictif=<url>` suffit ; le LC fictif devient
    installable par un plan dans un espace d'essai. **Dans un espace réel**, le service ne démarre pas (STORY-1048) : la
    vérification `assureur-fictif-absent-du-reel` y est `NON_EXECUTEE` chez le moteur, jamais `VERT`.
  - **Boîte aux lettres** : après un **effacement C13**, le LC ne relève plus la `sortie` de l'organisation ni ne dépose
    rien dans son `entree`, jusqu'au **premier import C13 suivant** ou à une **remise à zéro**, qui écartent alors ce que
    Prospera y avait déposé avant (journal des reçus : `IGNORE`, code neuf **`ANTERIEUR_A_L_EFFACEMENT`**, ou
    `ANTERIEUR_A_LA_REMISE_A_ZERO`). Pour C : rejouer un parcours après un effacement demande des lots neufs, comme
    après une remise à zéro.
  - **La recette** : `npm run recette:demo` (dans l'image : `node dist/modules/assureur-fictif/recette/recette-demo.js`),
    variables `RECETTE_LC_URL`, `RECETTE_ORGANISATION`, `RECETTE_JETON_LC`, `RECETTE_JETON_ADMIN`,
    `RECETTE_JETON_MOTEUR` (ou `RECETTE_EMETTEUR_URL`, qui les fournit), `RECETTE_TAILLE` (`REDUITE` par défaut,
    `DEMO`) ; sortie 0 si la part du LC est verte, 1 sinon. Profil compose **`recette`** (neuf) :
    `emetteur-de-recette` (JWKS et jetons d'essai), `droit-de-recette` (le droit du module sur `entitlement.changed`),
    `recette-demo`. Aucun port publié de plus.

- **PUBLIÉ (2026-11-17, STORY-1056, prospera-ventes-service#6, `dev` 10b8ba5 → 7221f4c) ; ANNONCÉ avant la fusion
  du code (prospera-stories #654). Aucun écart avec l'annonce, sauf un code de plus : `MONTANT_HORS_BORNES` (400, une
  saisie dont un montant dépasse les entiers sûrs). — `prospera-ventes-service`, module `commande` : la saisie, la
  validation branchée sur elle, le bon `EMIS` et son numéro `BL-`, quatre faits publiés.** Fiche :
  `stories/STORY-1056.md` (D-1056-1 → 13). Aucun topic, aucune route existants ne sont renommés. Schémas enregistrés
  sur `commande.*-value` en BACKWARD (`npm run schemas:enregistrer`).
  - **Routes neuves** (garde `COMMANDE_NOT_ENTITLED`, droits de la table d'accès) :
    - `POST /api/v1/commande/commandes` (`commande:commande:saisir` ; `Idempotency-Key` exigée) : corps
      `{ commandeId (UUID né chez l'appelant), pointDeVenteId, canal: BUREAU|TELEPHONE|WHATSAPP|COMPTOIR,
      devise? (XOF), pointDeStockId?, dateLivraisonSouhaitee? (AAAA-MM-JJ), messageClient?, lignes: [{ articleId,
      quantite: { valeur, unite }, pointDeStockId? }] }` ; 201 la commande `BROUILLON` (lignes au prix figé, origine
      et version de grille, totaux HT, TVA par taux, TTC) ; rejeu : la même commande.
    - `GET /api/v1/commande/commandes?limite=` et `GET /api/v1/commande/commandes/{commandeId}`
      (`commande:reseau:consulter` ou `commande:portefeuille:consulter`) : la commande avec son acte et ses bons
      (numéros), dans la portée de lecture ; hors portée, 404 `COMMANDE_INCONNUE`. La marge reste une donnée privée
      (`catalogue:marge:consulter`), `null` tant que le coût de `stock` n'est pas branché.
  - **Route qui prend sa forme définitive** (annoncée « squelette » par 1049, D-1049-9 ; aucun consommateur) :
    `POST /api/v1/commande/validations` reçoit **`{ commandeId }`**, la commande saisie ; les champs du squelette
    (`tiersId`, `perimetre`, `devise`, `montantTtcMineur`, `noeudId`, `margeMineur`, `bons`) sont **refusés** (400).
    L'acte rendu gagne, par bon, `etat: EMIS`, `numero` (`BL-AAAA-NNNNNN`), `rangDansLaSerie`, `epoque`, `emisLe` ; et
    `commande: { statut }`. `POST …/validations/{commandeId}/reservations` (reprise) émet en plus les bons devenus
    complets.
  - **Codes neufs** : `COMMANDE_INCONNUE` (404), `COMMANDE_DEJA_SAISIE`, `POINT_DE_VENTE_INCONNU`,
    `ARTICLE_SANS_PRIX`, `UNITE_NON_VENDUE`, `TRANSITION_INTERDITE` (409), `PDV_HORS_PERIMETRE` (403),
    `COMMANDE_SANS_LIGNE`, `CANAL_NON_SERVI` (400).
  - **Faits publiés** (outbox transactionnelle `socle_outbox`, un seul relais ; topic sans `@1`, `schemaVersion: 1`,
    en-têtes `eventId` et `schemaVersion` ; enveloppe `eventId`, `schemaVersion`, `occurredAt`, `organisationId` ; un
    `rang` par objet ; schémas dans `contrat/schemas/` de `ventes`, au registre sur `<topic>-value` en **BACKWARD**) :
    - `commande.engagement-tiers.changed` (clé `<organisationId>:<tiersId>:<perimetre>`) : `revision`, `tiersId`,
      `perimetre`, `devise`, `restantAFacturerMineur`, `versionEncours` — la forme de l'entrée `engagement`
      d'`encours@1` ; écrit dans la transaction de l'acte ; pour `pdv` et `recouvrement` ;
    - `commande.bon-livraison.emis` (clé `<organisationId>:<commandeId>`) : `bonId`, `commandeId`, `numero`,
      `rangDansLaSerie`, `epoque`, `pointDeStockId`, `pointDeVenteId`, `lignes[{ ligne, articleId, quantite }]`,
      `emisLe` — **sans prix** ;
    - `commande.serie.changed` (clé `<organisationId>:bons-livraison`) : `serie`, `prefixe`, `dernier`, `epoque` ;
    - `commande.commande.validee` (clé `<organisationId>:<commandeId>`) : `commandeId`, `pointDeVenteId`, `noeudId`,
      `canal`, `bons[{ bonId, numero, pointDeStockId, lignes }]`, `valideeLe` — **sans prix ni identité de
      freelance**.
  - **Manifeste `commande`** (prospera-stories, C5) : `publie` gagne `commande.engagement-tiers.changed@1` et
    `commande.serie.changed@1` (faits « nouveaux » d'AD-20) ; recopié à l'octet dans `ventes`.
  - **Collections neuves** : `commande_commandes`, `commande_points_de_vente` et `commande_prix` (read-models,
    projections futures de `pdv.point-de-vente.changed@1` et `catalogue.grille.publiee@1`, **remplis par personne
    aujourd'hui** : sans document, `POINT_DE_VENTE_INCONNU` ou `ARTICLE_SANS_PRIX`), `commande_reservations_de_recette`,
    `socle_outbox`, `socle_verrous`. `commande_bons` gagne `numero`, `rangDansLaSerie`, `epoque`, `emisLe` ; l'état
    `EMIS`.
  - **Variables** (facultatives) : `COMMANDE_RESERVATION_STOCK` (`non-branchee` par défaut ; `recette` **refusée en
    production**), `OUTBOX_RELAIS_INTERVALLE_MS`, `OUTBOX_TAILLE_PAQUET`, `OUTBOX_VERROU_TTL_MS`.
  - **Copie neuve** : `contrats/distributeur/src/index.ts` et `catalogue-faits.json` à `contrats-distributeur-v1`, dans
    `src/socle/contrats-distributeur/` (la copie d'`acces.ts` ne change pas).

- **PUBLIÉ (2026-11-17, STORY-1055, reseau-service#15, `dev` c62f586 → d31f744 ; prospera-plateforme#29, `dev`
  a458b26, étiquette `objets-reseau-v1`) ; ANNONCÉ avant la fusion du code (prospera-stories #650). Aucun écart avec
  l'annonce.** `reseau-service` reçoit la Reprise : `reseau.zone@1.0` et
  `reseau.commercial@1.0`, par `kit-cible` 1.0.1.** Rien d'existant ne change de forme. Ce sont des **ajouts** :
  - **Deux routes neuves** (contrat `reprise-cible.openapi.json` de la plateforme, servi par `traiterRequete` du kit) :
    `POST /api/v1/reprise/reseau/{organisationId}/objets/{zone|commercial}` (`SIMULER`, `APPLIQUER`) et
    `POST /api/v1/reprise/reseau/{organisationId}/controles/{zone|commercial}`. Corps et refus : `enveloppe-reprise@1`,
    `reponse-reprise@1`, `refus-reprise@1`, `controles-*@1`.
    - L'organisation du chemin est celle du jeton (403 `ORGANISATION_HORS_JETON`).
    - L'état publié du module et la matrice décident seuls : 403 `RESEAU_NOT_ENTITLED` ou `ABONNEMENT_EXPIRE`.
    - Ni KYC ni droit de tenant sur ces routes.
  - **Jetons de service** (patron de STORY-948 et de STORY-1046) : `identite` `REPRISE`, `CONNECTEURS` ou `MOTEUR`,
    avec `organisationId`. Ils sont admis sur ces deux routes seulement ; ailleurs, 403
    `IDENTITE_DE_SERVICE_REFUSEE`. Un jeton d'utilisateur n'est jamais ouvert par la matrice sur ces routes.
  - **Deux schémas d'objets** écrits par D dans `prospera-plateforme/contrats/objets/reseau/` (`zone@1.0.json`,
    `commercial@1.0.json`, étiquette `objets-reseau-v1`) :
    - **zone** : `code`, `nom`, `type`, `parent` (référence vers une zone), `localites`, `statut` (`OUVERT`, `FERME`) ;
    - **commercial** : `prenom`, `nom`, `email`, `telephone`, `statutEmploi`, `etat` (`EN_POSTE`, `PARTI`), `zone`
      (référence vers une zone), `affecteDepuis`, `partiLe`.
    - Les deux admettent `VIVANT` et `HISTORIQUE`. Valeurs de contrôle : `statut` et `etat`, lues sur l'objet vivant.
  - **Manifeste `reseau`** : `objetsDeReprise` ne change pas (`reseau.zone@1`, `reseau.commercial@1`). Son
    commentaire dit ce qui est servi (prospera-stories `manifestes/reseau.manifest.ts`, recopié à l'octet dans le
    service).
  - **Faits** : aucun topic neuf, aucun champ neuf. Une reprise appliquée publie les faits existants, par l'outbox,
    dans sa transaction : `reseau.noeud.created@1`, `reseau.noeud.closed@1` (zone `HISTORIQUE`),
    `reseau.commercial.changed@1` et `reseau.portee.changed@1` quand la hiérarchie change une portée résolue. `SIMULER`
    ne publie rien.
  - **Collections neuves** : `reprise_fiches`, `reprise_cles`, `reprise_resultats`, `reprise_lots`, `reprise_traces`.
    Les collections métier ne gagnent aucun champ.
  - **Exploitation** : l'analyseur JSON du service passe de 100 Kio à 2 Mio (le kit répond 413 au-delà de 1 Mio) ;
    `ajv` passe en dépendance d'exécution.
  - **L'import par fichier de 1041** (`POST /api/v1/import/compte-rendu`, `POST /api/v1/import`) ne change pas de forme.
    Il juge et écrit par le même moteur des zones (D-1055-2).
  - Fiche : `stories/STORY-1055.md` (D-1055-1 → 13).

- **PUBLIÉ (2026-11-17, STORY-1054, prospera-notification-service#91, `dev` d9de737 → e0a50c0) ; ANNONCÉ avant la
  fusion du code (prospera-stories #647) — `prospera-notification-service` : prévenir l'assuré (2).** Écarts avec
  l'annonce : `DOSSIER_INVALIDE` répond 400 (comme 1051) ; le dépôt ne garde `code` que s'il est un code nommé ;
  `voie` est absente tant qu'un message est en cours de remise. Rien d'existant ne change de forme ; **ajouts** et **deux comportements** qui changent. Fiche :
  `stories/STORY-1054.md` (D-1054-1 → 12).
  - **Routes neuves, appel de service** (même porte que le destinataire, `sinistres-service` seul ; 401
    `JETON_DE_SERVICE_INVALIDE`, 403 `APPELANT_HORS_PERIMETRE`) :
    - `POST /api/v1/service/assurance/dossiers/{dossierId}/consentements`, corps `{ organisationId, finalite,
      decision: "ACCORDE"|"RETIRE", versionTexte? (exigée pour ACCORDE), recueilliLe (ISO), recueilliPar }` ;
      200 `{ dossierId, finalite, obligatoire, etat, decision? }` ; 422 `FINALITE_INCONNUE`, `FINALITE_OBLIGATOIRE`,
      `VERSION_DU_TEXTE_REQUISE`, `DATE_DE_DECISION_FUTURE`, `DOSSIER_INVALIDE`. En ajout seul ; le même acte rejoué
      n'ajoute rien.
    - `GET /api/v1/service/assurance/dossiers/{dossierId}/consentements?organisationId=` : par finalité,
      `{ finalite, obligatoire, etat: ACCORDE|RETIRE|INCONNU, historique[] }`.
    - `GET /api/v1/service/assurance/dossiers/{dossierId}/messages?organisationId=` : par message, `{ evenement, cle,
      finalite, demandeLe, voie: EXTERNE|CLOCHE, canal?, etat: EN_COURS|TRANSMIS|REMIS|LU|NON_REMIS|EN_CLOCHE,
      transmisLe?, remisLe?, luLe?, cloche?: { motif, deposeLe, objet?, corps } }` ; jamais l'adresse.
  - **Finalités** : `SUIVI_DU_SINISTRE` (obligatoire : huit messages, dont les relances) et `INFORMATION_DU_DOSSIER`
    (facultative : `assurance-numero-officiel`).
  - **Comportements qui changent** : (1) le numéro officiel **ne part plus par SMS ou e-mail sans `ACCORDE`** sur
    `INFORMATION_DU_DOSSIER` (échec fermé) : il tombe dans la cloche de l'assuré ; (2) un message qui ne peut pas
    partir (pas de destinataire, canal refusé, envoi en échec sans maillon restant) **tombe dans la cloche** au lieu
    de se perdre au journal, et une relance déposée compte comme donnée (la chaîne ne s'arrête plus faute de
    destinataire).
  - **Collections neuves** (effacées avec l'organisation) : `assurance_messages`, `assurance_consentements`.
  - **Aucun** topic, aucun consommateur, aucune variable d'environnement neufs.
  - **→ C** : voir « Demandes aux autres groupes » (consentements à la déclaration, lecture de l'accusé).
- **PUBLIÉ (2026-11-17, STORY-1053 : prospera-plateforme#28, `dev` e3727f8, étiquette `acces-distributeur-v1` ;
  ventes #5 `dev` 9e626fa ; terrain #2 5b701a8 ; recouvrement #2 2879924 ; pilotage #2 faa553a ; croissance #2
  a035e61) ; ANNONCÉ avant la fusion du code (prospera-stories #638) — les 15 rôles appliqués par les cinq services du
  distributeur** (`prospera-ventes-service`, `-terrain-`, `-recouvrement-`, `-pilotage-`, `-croissance-service`) et
  la bibliothèque `acces-distributeur` (`prospera-plateforme/contrats/distributeur/src/acces.ts`, étiquette
  `acces-distributeur-v1`, rien d'existant n'y change). Aucun topic, aucun champ n'est renommé ni retiré ; **ce qui
  change, ce sont des refus et une variable requise.** Fiche : `stories/STORY-1053.md` (D-1053-1 → 9).
  - **Écart avec l'annonce** : les deux réglages facultatifs s'appellent `DROITS_DELAI_MS` et `DROITS_CACHE_TTL_MS`,
    comme dans `reseau` (D-1053-10), au lieu des `AUTH_DROITS_*` annoncés. Rien d'autre.
  - **Variable neuve, REQUISE dans les cinq services** : `AUTH_SERVICE_URL` (auth-service, pour
    `GET /api/v1/moi/droits`) ; facultatives : `DROITS_DELAI_MS` (2 000), `DROITS_CACHE_TTL_MS` (60 000, 60 s
    au plus), `KAFKA_DROITS_MEMBRES_GROUP_ID`, `KAFKA_PORTEES_GROUP_ID`. Une pile sans `AUTH_SERVICE_URL` ne démarre
    plus.
  - **Refus neufs sur toute route d'un module** (après la garde du module) : **403 `DROIT_INSUFFISANT`** (le membre n'a
    pas le droit que la route déclare) et **503 `DROITS_INDISPONIBLES`** (auth injoignable, plus de 2 s, réponse
    illisible). ⚠ **Un membre sans rôle `DIST_*` n'a plus accès à aucun module des cinq services** (D-960-12), y compris
    `TENANT_ADMIN` : `GET /<module>/module` et `GET /<module>/piste` exigent l'un des droits du module (manifeste, C7).
    Le module `support-client` est fermé à tous tant que ses droits ne sont pas au catalogue.
  - **Faits consommés en plus par les cinq services** : `reseau.portee.changed@1` (groupe `<service>.portee-reseau`,
    projection `socle_portees_reseau`) et `identity.droits.changed@1` (groupe `<service>.droits-membres`, invalidation
    du cache). Chaque service passe `conformite-portee-reseau-v1` et s'inscrit au registre de `reseau` pour ses
    modules.
  - **`commande` (`ventes`)** : `PUT /api/v1/commande/parametres` exige le droit **neuf**
    `commande:parametres:modifier` (au lieu de `TENANT_ADMIN`) — **403 pour tous jusqu'à ce qu'auth l'attribue** (→ B
    plus bas) ; `GET /api/v1/commande/series` et les émissions de recette exigent `commande:bon-livraison:emettre` ;
    valider et reprendre la saga exigent `commande:commande:valider` ; lire un acte, `commande:reseau:consulter` ou
    `commande:portefeuille:consulter`. **Route neuve** : `GET /api/v1/commande/validations?limite=` (les actes du
    périmètre). **Corps de `POST /commande/validations`** : deux champs AJOUTÉS, facultatifs, `noeudId` (ObjectId hex)
    et `margeMineur` (entier). **Lecture filtrée par la portée** : un acte hors du périmètre rend 404
    `VALIDATION_INCONNUE` ; un acte sans nœud n'est visible que d'une portée totale. **Code neuf** : 403 `HORS_PORTEE`
    (créer ou reprendre hors de l'écriture). **Donnée privée** : `margeMineur` est **absent** de l'acte rendu à qui n'a
    pas `catalogue:marge:consulter`.
  - **Manifeste `commande`** (prospera-stories) : droit AJOUTÉ `commande:parametres:modifier` (D-1053-7, Q-D-5) ; copié
    à l'octet dans `ventes`.

- **PUBLIÉ (2026-11-17, STORY-1052, prospera-plateforme#27, `dev` 1fe8c5e, étiquette `series-v1.1` ;
  prospera-ventes-service#4, `dev` 32d8b5f → e4a27c7) ; ANNONCÉ avant la fusion du code (prospera-stories #632) —
  `series-v1.1` (plateforme) et les séries hébergées de `prospera-ventes-service`.** Rien d'existant ne change de
  forme ; `series-v1` ne bouge pas. Écart avec l'annonce : une variable de plus, `LOG_PRETTY` (facultative ; par
  défaut rien ne change), pour qu'une pile de recette démarre sur l'image runtime. sha256 de `series/src/index.ts` à
  `series-v1.1` : `68833b1af555ab70f50054f11f9bfddf37316d692082d11bd62b8a42f37a13a4`.
  - **`series-v1.1`** (`prospera-plateforme/series/src/index.ts`, version `1.1.0`, majeur 1, compatible avec
    `series-v1`) : ajouts seulement — `new Series(depot, prefixes, { ancre, horloge })` (sans ancre : comme v1),
    `confirmer`, `reconcilier`, `reconcilierTout`, `etat`, `lister`, `ancreMongo`, `ancreEnMemoire`, types
    `TrouDeclare`, `EtatDAncre`, `AncreDesSeries`, `Reconciliation`, `NiveauxMongo` ; méthodes **facultatives** du
    dépôt (`sauter`, `lister`, `enTransaction`, `assurer`, `lireEngage`) ; refus neufs `ANCRE_INDISPONIBLE`,
    `DEPOT_INCOMPLET`, `SERIE_INSTABLE` ; `NumeroEmis.trou` n'apparaît que lors d'un saut. `emettre`, `amorcer`,
    `tete`, `reprendreApresRestauration` gardent leur forme (la reprise déclare désormais son trou dans la série).
    **Changements de comportement de `depotMongo`** (plus stricts) : hors transaction, `w: majority`, `j: true`,
    `wtimeoutMS` 10 s et lecture `linearizable` (`maxTimeMS` 10 s) ; `lire` passe la session ; en transaction, la
    série est créée **hors** de la transaction avant l'incrément (`assurer`). Étiquette `series-v1.1` posée à la
    fusion ; empreinte dans la fiche.
  - **`ventes`** : variables neuves, facultatives — `SERIES_ANCRE_URI` (l'ancre, base à part ; absente :
    `SERIES_SANS_ANCRE` au journal), `MONGODB_MEMBRES_PORTEURS_MIN` (1 par défaut ; 3 en hébergé : sinon le service
    **ne démarre pas**, `JEU_DE_REPLIQUES_INSUFFISANT`), `SERIES_EMISSIONS_DE_RECETTE` (`actif` refusé en
    production). Collections neuves : `commande_series` (une série par organisation, `<organisationId>:bons-livraison`),
    `commande_numeros_de_recette` ; dans la base de l'ancre, `series_ancre`. Routes neuves (garde
    `COMMANDE_NOT_ENTITLED`, `TENANT_ADMIN` jusqu'à 1053) : `GET /api/v1/commande/series` (têtes, époques, trous
    déclarés) ; `POST /api/v1/commande/series/{serie}/emissions-de-recette` (fermée sauf recette). Codes neufs de
    `commande` : `SERIE_INCONNUE`, `ROUTE_DE_RECETTE_FERMEE`. Journal : `SERIE_DERIVE` (erreur, l'alerte d'AD-32) quand
    une restauration est constatée. Compose neuf : `docker-compose.heberge.yml` (trois membres, ancre). Aucun fait
    publié, aucun topic.
  - **→ B** : voir « Demandes aux autres groupes » (information).

- **PUBLIÉ (2026-11-17, STORY-1051, prospera-notification-service#90, `dev` 7d4b24d → b3d4388) ; ANNONCÉ avant la
  fusion du code (prospera-stories #620) — `prospera-notification-service` : prévenir l'assuré (1).** Rien d'existant
  ne change de forme ; ajouts seulement. Écart avec l'annonce : aucun.
  - **Fait consommé** : `sinistres.dossier.changed@1` (contrat de C, inchangé), groupe neuf `notification-assurance`
    (`KAFKA_ASSURANCE_GROUP_ID`). Un message part au **changement** d'état du dossier, côté assuré seulement
    (D-1051-3) ; `FRAUDE_SUSPECTEE`, `LITIGE`, `REJETE`, `SANS_SUITE` et les états internes ne produisent rien.
  - **Route neuve, appel de service** : `PUT /api/v1/service/assurance/dossiers/{dossierId}/destinataire` (jeton de
    service, appelant **`sinistres-service`** seul ; corps `{ organisationId, canal: "sms"|"email", destinataire,
    langue? }` ; 200 `{ dossierId, canal, langue, enregistreLe }`, l'adresse n'est jamais rendue ; 403
    `APPELANT_HORS_PERIMETRE`, 422 `IDENTIFIANT_NON_NORMALISABLE`, `CANAL_NON_SERVI_A_L_ASSURE`). Sans destinataire
    enregistré, aucun message ne part (`CANAL_ABSENT`, journalisé).
  - **Appelant de service neuf** : `sinistres-service` entre à `JETONS_DE_SERVICE` ; son périmètre sur
    `POST /api/v1/service/envois` (AD-27) est limité aux neuf modèles `assurance-*`.
  - **Neuf modèles système** (SMS et e-mail, `fr`/`en`) : `assurance-declaration-enregistree`,
    `assurance-pieces-attendues`, `assurance-relance-pieces`, `assurance-dossier-ouvert`, `assurance-numero-officiel`,
    `assurance-offre-envoyee`, `assurance-cheque-a-retirer`, `assurance-reglement-effectue`, `assurance-dossier-clos`.
    Variables : `reference` (et `numeroOfficiel` pour le numéro officiel), rien d'autre.
  - **Refus neuf** : `CONTENU_INTERDIT_A_L_ASSURE` (422) à la création ou à la nouvelle version d'une surcharge d'un
    modèle `assurance-*` qui porte une donnée de santé, un montant d'indemnité, le mot « fraude » ou une variable hors
    liste.
  - **Relances de pièces** : file BullMQ `notification:relances-pieces` (Redis déjà requis), trois au plus, espacées de
    5 jours sur l'horloge de référence (`RECETTE_HORLOGE_AVANCE_JOURS` en recette).
  - **→ C** : voir « Demandes aux autres groupes ».

- **PUBLIÉ (2026-11-17, STORY-1050, reseau-service#13, `dev` a3d2f59, et #14, `dev` 49c4d01) ; ANNONCÉ avant la
  fusion du code (prospera-stories #613) — `reseau-service` : la garde lit l'état publié, les
  droits viennent de `/moi/droits`, le commercial est republié quand son compte change.** Aucun topic, aucune route,
  aucun champ n'est renommé ni retiré du fil ; ce qui change, ce sont **trois comportements**.
  - **La garde du module** lit `etat-publie.changed.<espace>@1` (contrat figé `contrat-etat-publie-v1`, groupe neuf
    `reseau-service.etat-publie`, espace par `KAFKA_ESPACE`, `REEL` par défaut) et décide par la garde partagée
    `garde-etat-publie-v1` copiée à l'octet. **`entitlement.changed` n'est plus lu** (groupe `reseau-service.droits`
    arrêté). Mêmes codes : `RESEAU_NOT_ENTITLED` (aucun état reçu, état inconnu, `NON_INSTALLE`, `SUSPENDU`,
    `ESSAI_TERMINE`, `DESINSTALLE`, `EN_INSTALLATION`), `ABONNEMENT_EXPIRE` (écriture en `LECTURE_SEULE`).
    **Pour B (catalogue)** : une organisation dont le droit `reseau` date d'avant le moteur se lit `NON_INSTALLE` tant
    que `migrate:reamorcage-moteur` n'a pas été joué ; la couverture lit `pdv`, `stock`, `freelance` de la même façon
    (installé = lecture ouverte à l'utilisateur).
  - **Les droits du module** (`reseau:noeud:consulter`, `reseau:noeud:modifier`, `reseau:decoupage:modifier`,
    `reseau:affectation:modifier`, `reseau:portee:attribuer`) sont lus par `GET {AUTH_SERVICE_URL}/api/v1/moi/droits`
    (B-949), avec le jeton de l'appelant ; seuls les `droits` de tenant comptent. La table rôle → droits du service est
    retirée. Cache 60 s au plus, relu sur un `dv` plus récent, invalidé par `identity.droits.changed@1` (groupe
    `reseau-service.droits-membres`). Depuis #14 : les droits effectifs sont `droits ∪ droitsHorsJeton` (`/moi/droits`
    1.1.0 de B-960 ; absent = `[]`). **Code neuf** : 503 `DROITS_INDISPONIBLES` (auth injoignable, délai de 2 s,
    réponse illisible). **Variable neuve, requise** : `AUTH_SERVICE_URL`. ⚠️ **En réel, toute route du module qui exige
    un droit répond 403 `DROIT_INSUFFISANT` jusqu'à ce qu'auth-service attribue les droits `reseau:*`** (B-960 ; voir
    « → B » plus haut), comme la comptabilité (D-959-4).
  - **`reseau.commercial.changed@1`** est désormais **republié quand seul l'état du compte change** (`etatDuCompte` :
    invitation, acceptation, suspension, appartenance) **ou le compte lié** (`userId`), à la réception du fait
    `identity.*`. Même topic, même clé (`organisationId`), même charge, même `rang` (il suit les écritures du commercial,
    comme pour une affectation). Un consommateur reçoit donc des faits de plus, en état absolu ; il garde le plus
    récent par `commercialId` (`occurredAt`). Consommateur aujourd'hui : aucun (pdv, demain) ; **→ C pour
    information** : `sinistres` ne lit que `reseau.portee.changed@1`, qui ne change pas (la suite
    `conformite-portee-reseau-v1` passe toujours).

- **PUBLIÉ (2026-11-17, STORY-1049, prospera-ventes-service#3, `dev` c8f5fd2) ; ANNONCÉ avant la fusion du code
  (prospera-stories #605) — `prospera-ventes-service`, module `commande` : les garde-fous.** Aucun fait publié, aucun topic, aucun contrat existant ne change. Ajouts seulement, **sans consommateur
  aujourd'hui** (ni écran, ni service).
  - **Routes** (garde `COMMANDE_NOT_ENTITLED`) : `GET /api/v1/commande/parametres` (version courante),
    `GET /api/v1/commande/parametres/versions/{version}`, `PUT /api/v1/commande/parametres` (`TENANT_ADMIN` jusqu'à
    D-1053 ; corps `{ versionAttendue, valeurs, motif }`), `GET /api/v1/commande/tiers/{tiersId}/credit` (le
    disponible à crédit, FR-187), `POST /api/v1/commande/validations` (l'acte, `Idempotency-Key` exigée ; **squelette** :
    sa forme définitive vient avec la saisie, STORY-1056), `GET /api/v1/commande/validations/{commandeId}`,
    `POST /api/v1/commande/validations/{commandeId}/reservations` (reprise de la saga).
  - **Codes de refus neufs** : `PARAMETRES_INVALIDES`, `PARAMETRES_VERSION_PERIMEE`, `PARAMETRES_VERSION_INCONNUE`,
    `CLE_D_IDEMPOTENCE_MANQUANTE`, `CLE_REUTILISEE_AVEC_AUTRE_CHARGE`, `COMMANDE_DEJA_VALIDEE`, `VALIDATION_INCONNUE`,
    `PLAFOND_INCONNU`, `CREDIT_BLOQUE`, `STOCK_NON_INSTALLE`, `ENCOURS_NON_INSTALLE`, `ENCOURS_INCALCULABLE`,
    `PLAFOND_CREDIT_DEPASSE` (ceux de la spine gardent son sens).
  - **Échec fermé, pour information de B et de qui construira `pdv`** : tant que la Créance (B-963, B-965) n'est pas
    projetée dans `commande`, ses sources sont `ABSENTE` et **toute commande à crédit est refusée**
    `ENCOURS_NON_INSTALLE` ; sans plafond connu du tiers, `PLAFOND_INCONNU`. Ce que `commande` attend de
    `pdv.plafond.changed@1` (fait du catalogue, schéma non fixé) : par `(tiersId, perimetre)`, un état absolu avec une
    `revision` croissante, `devise`, `statut` `FIXE` (avec le montant en unité mineure) ou `SANS_OBJET`, et `suspendu`
    (le crédit bloqué, FR-189). De la Créance : rien de neuf (voir « → B, ce que la bibliothèque d'encours lit »).

- **PUBLIÉ (2026-11-17, STORY-1048, prospera-assureur-fictif#4, `dev` 4f4aa89) ; ANNONCÉ avant la fusion du code
  (prospera-stories #597) — `prospera-assureur-fictif` : le démarrage et la remise à zéro.** Rien ne change sur le fil ni dans l'API du LC (`/lc/echange`).
  - **Démarrage** : le LC fictif lit désormais l'espace de l'instance, **`INSTANCE_ESPACE`** (STORY-934, `ESSAI` |
    `REEL`). `ESSAI` démarre ; `REEL`, toute autre valeur ou une chaîne vide **refusent**, même avec
    `FICTIF_ESPACE=essai`. `FICTIF_ESPACE=essai` seule (piles de C, STORY-986) **démarre comme avant** ; posées toutes
    deux, elles doivent s'accorder. Le refus arrête le processus avant tout chargement (aucune connexion, aucun port) :
    une ligne JSON sur la sortie d'erreur (`"code":"ASSUREUR_FICTIF_INTERDIT"`, `motif` parmi `ESPACE_REEL`,
    `ESPACE_INCONNU`, `ESPACES_EN_DESACCORD`, `AUCUNE_PREUVE_D_ESSAI`), puis le **code de sortie 78**. Le compose du
    dépôt pose `INSTANCE_ESPACE=ESSAI` et `FICTIF_ESPACE=essai`.
  - **Remise à zéro** (`POST /api/v1/assureur-fictif/remise-a-zero`) : elle efface aussi l'**entrée** que le LC a écrite
    et **écarte** ce que Prospera avait déposé dans `sortie` avant elle (inscrit au journal des reçus, `IGNORE`, code
    `ANTERIEUR_A_LA_REMISE_A_ZERO`, jamais relu ; rien n'est supprimé de `sortie`). Réponse : `{ lots }` devient
    `{ lots, sortieEcartee, entreeEffacee }` (ajouts). Ce que Prospera dépose après la remise à zéro est reçu
    normalement.

- **PUBLIÉ (2026-11-17, STORY-1047, prospera-plateforme#24, `dev` b061cec, étiquette `encours-v1`) ; ANNONCÉ avant la
  fusion du code (prospera-stories #589) — `encours@1`, bibliothèque neuve** (`prospera-plateforme/encours/` ; rien
  d'existant ne change). sha256 : `src/index.ts` `4b5c9bff…`, `vecteurs-or.json` `23e3c260…` (complets dans la fiche). Consommateurs : `commande`
  (STORY-1049, qui juge), `pdv` (le disponible à crédit), `recouvrement` (l'évaluation du blocage), chacun par **copie à
  l'octet** de `encours/src/index.ts` et de `encours/vecteurs-or.json`, vecteurs d'or rejoués dans ses tests (AD-2).
  - **La règle** (AD-9, FR-52), par `(tiers, périmètre)` : `encoursCertain = Σ restantCertain des Créances OUVERTE +
    restantAFacturer de l'engagement − Σ solde des crédits du tiers` ; `encoursAffiche`, la même avec `restantAffiche`
    (encaissements déclarés en moins). L'encours **certain** juge, dit « dépassé » et sert au blocage ; l'affiché se
    montre (D-1047-2, Q-D-4). Pas de champ `encours` nu (comme `restant` chez `paiement`).
  - **API** : `calculerEncours(entree, le)` (date `AAAA-MM-JJ` en paramètre, aucune horloge) ;
    `disponibleACredit(plafond, resultat)` (`CALCULE` | `NON_INSTALLE` | `SANS_OBJET`) ;
    `jugerPlafond(plafond, resultat, supplementMineur)` (`ACCEPTEE` | `REFUSEE` `PLAFOND_CREDIT_DEPASSE`, strict |
    `NON_INSTALLE` | `SANS_OBJET`) ; `VERSION_ENCOURS = '1.0.0'`, `MAJEUR_ENCOURS = 1`.
  - **Entrée** : trois sources `{ statut: 'ABSENTE' }` ou `{ statut: 'PRESENTE', faits }` — `creances` (états absolus de
    `paiement.creance.changed@1` : `creanceId` = `<source>:<sourceId>`, `revision`, `tiersId`, `perimetre`, `devise`,
    `statut` `OUVERTE`|`CLOTUREE`, `restantCertainMineur`, `restantAfficheMineur`, `echeanceLe`), `creditsTiers`
    (`paiement.credit-tiers.changed@1` : `creditId`, `revision`, …, `soldeMineur`), `engagement`
    (`commande.engagement-tiers.changed@1` : `revision`, …, `restantAFacturerMineur`, `versionEncours`). Par clé, la plus
    haute `revision` l'emporte, quel que soit l'ordre d'arrivée.
  - **Refus nommés** (`RefusEncours.code`) : `ENTREE_INVALIDE`, `DATE_INVALIDE`, `HORS_TIERS`, `HORS_PERIMETRE` (AD-31 :
    jamais filtré en silence), `DEVISE_DIFFERENTE`, `REVISION_INCOHERENTE`, `VERSION_ENCOURS_DIFFERENTE` (l'engagement
    porte la version de la fonction ; un autre majeur est refusé), `MONTANT_HORS_BORNES`.
  - **Hors de l'encours** (D-1047-3) : Créance `CLOTUREE` ; autre tiers, périmètre ou devise (refusés) ; commandes non
    validées ; le montant d'une dérogation **reste** dans l'encours (c'est `recouvrement` qui l'exclut de son évaluation,
    en `1.x` avec sa story).

- **PUBLIÉ (2026-11-17, STORY-1046, prospera-assureur-fictif#3, `dev` 626b93e ; plateforme #23, `jeu-assurance-v1`) —
  ajouts seulement** (annoncés ici avec la PR de docs, juste après la fusion du code : rien d'existant ne change de
  forme).
  - `POST /api/v1/instance/assureur-fictif/{organisationId}/import` et `…/effacement` (déjà déclarées au manifeste),
    aux corps exacts de `contrats/instance/` (`contrats-instance-v1`) ; refus 400 `IMPORT_HORS_CONTRAT`,
    `EFFACEMENT_HORS_CONTRAT`, `ORGANISATION_INCOHERENTE` ; 403 `IDENTITE_DE_SERVICE_REQUISE`,
    `ORGANISATION_HORS_JETON` ; 409 `IDEMPOTENCE_REUTILISEE` ; 422 `OBJET_NON_IMPORTABLE`, `ENREGISTREMENT_INVALIDE`.
  - Le LC fictif lit les jetons de service (STORY-948) : 403 `IDENTITE_DE_SERVICE_REFUSEE` hors des routes C13 ; 401
    `JETON_DE_SERVICE_INVALIDE` pour une identité inconnue.
  - Les jeux `assurance-compagnie-demo@1.0.0` (`jeu.json` sha256 `f58ddf1a…`) et
    `assurance-compagnie-demo-reduite@1.0.0` (`23602877…`) : une version publiée ne change plus.

- **PUBLIÉ (2026-11-17, STORY-1045, prospera-plateforme#21, `dev` baa38dd) — deux contrats neufs** (rien d'existant ne
  change ; aucun fichier hors des dossiers de D).
  - **`catalogue-faits@1`** (`contrats/distributeur/`, étiquette `contrats-distributeur-v1`) : le catalogue des faits
    d'AD-20 (129 noms) et la garde `verifierFaitsDuModule`. **Pour B** : les 18 faits déjà codés de `paiement` y sont,
    sans `@1`, avec les trois faits de l'amendement du 2026-11-13 ; un fait **neuf** de `paiement` (Créance, B-963 et
    B-965 : `paiement.creance.changed@1`, `.credit-tiers.changed@1` y sont déjà) qu'un module du distributeur lit doit
    y entrer avant d'être consommé : le demander ici. **Pour C et la microfinance** : les faits que vos spines ou PRD
    ajoutent aux modules du noyau (`recouvrement`, `equipe`, `dashboard`…) y entrent de la même façon, avec leur source.
  - **`vocabulaire@1`** (`vocabulaires/`, étiquette `vocabulaires-v1`) : un tableau par verticale (`distributeur`,
    `imf`, `assurance`), clés neutres, `null` = sans objet. Les colonnes IMF et assurance sont celles du PRD
    distributeur (propositions) : **une correction se demande à D** (écart connu : le PRD microfinance §3 met
    « client » avant « membre »).

- **PUBLIÉ (2026-11-16, STORY-1036, reseau-service#7, `dev` 17dcf14) — `reseau.portee.changed@1`, contrat neuf** (rien d'existant ne change). Producteur
  unique : `reseau-service`. Consommateurs attendus : **C-1004** (sinistres), puis pdv, stock et le distributeur.
  - **Topic** `reseau.portee.changed` (le `@1` est la version du contrat, pas du nom) ; **clé** `<organisationId>:<userId>` ;
    schéma `reseau-service/contrat/schemas/reseau.portee.changed.json`, enregistré dans Karapace sur
    `reseau.portee.changed-value` en **BACKWARD** (modèle fermé : ajouts facultatifs seulement, sinon un `@2`).
  - **Corps** : `schemaVersion: 1`, `eventId`, `occurredAt`, `organisationId`, `userId`, `statut` (`ATTRIBUEE` |
    `RETIREE`), `lecture` et `ecriture` (`{ totale: true }` **ou** `{ totale: false, noeuds: [ObjectId…] }`), `version`
    (portée déclarée), `revision` (publication, croissante par clé), `versionDecoupage`.
  - **État absolu et RÉSOLU** : la liste des nœuds est déjà calculée (héritage, exclusions) ; le consommateur n'a pas
    l'arbre. Il se republie quand l'arbre change la résolution (nœud créé sous un nœud hérité, déplacement).
  - ⛔ **Fail-closed, à appliquer chez le consommateur** (AD-6) : aucun fait pour l'utilisateur, un fait `RETIREE`, ou
    `noeuds: []` ⇒ **zéro** enregistrement. Seul `totale: true` ouvre tout. Garder par clé le fait de plus haute
    `revision`. L'écriture est toujours contenue dans la lecture.
  - Client de Confluent : créer le topic avant de s'abonner et `metadataMaxAge: 10_000` (règles §1.9).
  - La suite de conformité (six cas) et le registre des consommateurs arrivent avec **STORY-1037**, avec un ticket à C.

## Lot 8 (archivé le 16/12)

#### Lot 8 (lancé par l'utilisateur le 2026-12-01) — `PLAN-LOT-8-2026-11-27.md` §4

- **Plan** : l'espace de la PME, la sécurité, la gestion du cabinet, la facturation des PME et l'automatisation de la
  saisie, **26 stories, 158 points** (EPIC-277 → 281, et STORY-1212 de l'amendement du 01/12 : l'alerte de quota
  d'archives à Money Vibes, D-1166-11 ; STORY-1213 du second amendement du 01/12 : le rangement des documents du
  dossier de financement, demande de C). Ordre du §4.1 : 1171 → 1172 → 1174 → 1175 → 1176 → 1213 → 1177 → 1212 → 1178 →
  1179 → 1180 → 1173 (attend **1158 de B**), puis 1181 → 1184 (attendent **1089 et 1090 de C** ; sinon 1185 → 1189
  d'abord), puis 1203 → 1207 (1207 attend **EPIC-250 et 255 de Dev A**, sinon « ⏸ socle IA », après le lot 8).
  1189 attend 1143 de B pour sa preuve de bout en bout. Une story qui attend un autre groupe s'écrit « → X : … —
  ouverte » et D passe à la suivante.
- **Dépôts** (plan §1) : `document-service` (titulaire D, passation de B du 01/12), `prospera-ventes-service`,
  `prospera-notification-service` (prêté à C pour 1165 et 1166), dans `prospera-cabinet-service` les dossiers `temps`,
  `rentabilite`, `prospects` (après la fusion de 1089, D-L8-2), dans `prospera-comptabilite-service` les dossiers
  `import-ecritures` et `automatisation`, le dossier `src/espace-client/` du BFF, le parcours `espace-client` de
  `prospera-recette`. **Prêtés par B** : `auth-service` (1171, 1172, 1174 ; D sert pendant ce temps les droits que B et
  C demandent) et `dossier-service` (1174, module `acces`). Règle des fichiers communs : D-L8-1.
- **Rendus par D à l'ouverture** (« Passations ») : `prospera-fiscal-service` à C, en entier (seul le dossier `depots`
  revient à D pour 1102, sur geste de l'utilisateur) ; `bilan-service` à C et à B, par dossier.
- **Lot 7 de D, à la clôture** : 21 stories sur 22 livrées (dernière : 565, fiscal `eff2afe`). **STORY-1102** (le
  premier dépôt réel) attend toujours un cabinet pilote et ses accès GUDEF et dimana (geste de l'utilisateur, plan du
  lot 8 §7.6). Elle se fera dans le lot où le pilote arrivera ; la passation à Dev A (D-L3-6) sera écrite à ce moment.
- **Poste** : B, C et D sur le même poste et le même verrou Docker (plan §1.4). Sessions au 01/12 : B =
  `moneyvibes-apps-39`, C = `moneyvibes-apps-d5`, D = `moneyvibes-apps-d2` (les sessions `-b2` et `-66` sont les
  anciennes sessions de B et de C, inactives). Une sous-session neuve par story.

- **🏁 Le lot 8 de D est fini (2026-12-09, 20:45).** 25 stories sur 26 sont fusionnées et marquées done au tracker :
  1171 → 1189, 1203 → 1206, 1212 et 1213. La dernière est STORY-1184 partie 2 (cabinet #13, `dev` `442cfa8` ; docs
  #1403, `main` `e7e73a1`). **STORY-1207 n'est pas faite au lot 8.** Le plan du lot 9 (`PLAN-LOT-9-2026-12-08.md`,
  ligne CH-P3) la place au **lot 10**, après 1271 de B (EPIC-250). EPIC-255 devient 1268 de B.
  - **Demandes servies pendant le lot, hors plan** :
    - de B : 1191, puis 1193 et 1195 (notification #106, puis #107 `a24249e` / `f25bee2`) ;
    - de C : 1089 demande 3, 1208 et 1211.
  - **Encore ouvertes à la clôture** :
    - → B : recopie missions 0.7.0 (demandée au SHA `442cfa8`) — **servie** (catalogue #141, `dev` `c8c9c91`, 09/12) ;
    - → C : `vueMission` expose l'état du dernier lien — **servie** (09/12, cabinet #14, `dev` `d8776e8`) ;
    - → A : information FE-172.
  - **Reste du lot 7** : STORY-1102 attend toujours le cabinet pilote (geste de l'utilisateur).
  - **Non joué au lot 8** : la recette SMS réelle de 1188, empêchée par l'environnement (DNS, Kafka).
  - **Règle en vigueur depuis le 09/12, décision de l'utilisateur** : sans CI GitHub (facturation), une PR se fusionne
    sur preuves locales. Les étapes du workflow passent au vert sur le poste, puis on poste le commentaire « Preuves
    locales (sans CI GitHub) » et on fusionne avec `gh pr merge --rebase --delete-branch`.
  - **Passation** : les worktrees de D sont en HEAD détachée, aucune branche locale ne reste, le verrou Docker est
    libre et aucun conteneur `grp-d` ne tourne. Le brief de reprise est
    `.reprise-groupe-D/brief-commun-groupe-D-lot8.md`, hors dépôt, sur le poste. D attend que l'utilisateur lance le
    lot 9 (D : 1279 → 1282 et les écrans de ses services, `PLAN-LOT-9-2026-12-08.md`).

- **Demande A FE-151 (1)** ✅ 🔒 — les deux fuites de la mémoire de classement (`document-service`, module `ged`) :
  prospera-ocr-service **#44**, `dev` **`e6ce40a`** ; annonce avant le code **#1095** (`main` `ab74704` : fiche
  `stories/STORY-1100.md`, « Correctif FE-151 (D, 01/12) », D-FE151-1 → 5 ; « ⚠ Contrats »). Demande de A (journal
  de A, « → B (29/11, FE-151, … STORY-1100) », points 2 et 3 ; `frontend-stories/FE-151.md`, écarts 2 et 3), transmise
  à D par B le 01/12 (journal de B, « → D (01/12, ouverture du lot 8 de B) », point (1)). Aucun identifiant neuf.
  - **Rituel (01/12)** : première unité de D dans `document-service` depuis la passation de B. **Passation constatée** :
    `origin/dev` = **`f6c00d6`** (MNV-1124, #43), exactement le SHA écrit par B ; `gh pr list --state open` : aucune
    PR ; checkout du poste sur `dev`, à jour, propre (`git status` vide), un seul worktree. Aucune autre demande neuve
    à D chez A, B et C. Les points (2) → (5) de la même demande : « Réponses aux demandes reçues », reçus, à suivre.
  - **Livré** : (D-FE151-1) seul l'étage `FONDS` retient la boîte de l'original ; une suggestion `MEMOIRE_CABINET` et
    les lignes `CABINET` de la liste du cabinet ne rendent jamais `boiteId` ni `cote`, même retenus avant le correctif ;
    (D-FE151-2) une nature sensible (ou inconnue du plan) n'est plus apprise ; (D-FE151-3) une mémoire ou un oubli de
    nature sensible (ou hors du plan servi) n'est rendu qu'avec `ged:sensible:consulter` (listes du fonds et du
    cabinet, oublis, suggestion ; l'oubli répond `404 MEMOIRE_INTROUVABLE`) ; (D-FE151-4) sur Mongo, l'apprentissage
    efface les champs facultatifs absents du dernier choix. Aucune forme de contrat ne change ; manifeste inchangé.
  - **Communs** : aucun (`document-service` est à D seul au lot 8) ; aucune migration, aucun module, dépendance ni
    Dockerfile (§1.5 : pas de `compose up` exigé).
  - **Preuves** (Node 25, sans Docker) : `memoire.service.spec` **22/22** (lecture croisée entre deux clients du même
    cabinet, données retenues avant le correctif, droits, `$unset` de Mongo) ; e2e **17/17 suites, 225 tests**, dont un
    test neuf par HTTP (`ged-cabinet.e2e-spec` : la suggestion du client B et la liste du cabinet ne contiennent ni
    l'identifiant ni la cote de la boîte du client A ; un bulletin de paie n'apprend rien) ; unitaires **118/121
    suites, 1 452 tests** — les 3 rouges sont les rouges connues du poste sous Node 25 (`ged.service.spec`,
    `piece-conservation.spec`, `sources-des-manifestes.spec` : CRLF et chemins `\`), sans rapport ; **mutations 13/13**
    rouges sur leur assertion ; lint des fichiers touchés, `tsc` du build. Arbre fusionné = arbre éprouvé (`dev` n'avait
    pas bougé). **Verrou Docker : jamais pris** ; aucun conteneur `grp-d`.
  - **→ A** : prévenu ici seulement (A n'a pas de session sur ce poste) : rien à changer à l'écran de FE-151 ; ce
    qu'il masquait n'arrive plus. **→ B** : prévenu par message à la fusion.
  - **Suivante : STORY-1171** (la double authentification ; `auth-service` prêté par B, worktree `_wt-d-auth` ; fiche à
    écrire juste avant de coder). Restent ouverts chez D de la même demande : (2) → (5) (« Réponses »).

- **Demande A GED (2, 3, 5)** ✅ 🔒 — l'origine du classement gardée sur la pièce, les lots d'un fonds, les bordereaux
  scellés et le nom du cabinet (`document-service`, module `ged`) : prospera-ocr-service **#45**, `dev` **`cc5ad5a`**
  (commits `MNV-FE151(ged)` `23e381f`, `MNV-FE143(ged)` `0dcb053` et `cc5ad5a`, `MNV-AP51(ged)` `14b2e19`) ; annonce
  avant le code **#1098** (`main` `dc85eb1` : fiches `STORY-1100.md`, `STORY-1087.md`, `STORY-1125.md`, « Suite D
  (01/12) », D-FE151-6 → 10, D-FE143-1 → 6, D-AP51-1 → 5 ; « ⚠ Contrats », « ⚠ Communs »). Demande de A (journal de A,
  « → B (29/11, FE-151 …) » point 1, « → B (29/11, FE-143 …) », « → B (30/11, bloc console AP-50 → AP-53) » point (3)),
  transmise à D par B le 01/12 (journal de B, « → D (01/12, …) », points (2), (3), (5)). Aucun identifiant neuf.
  - **Rituel** : `origin/dev` = `e6ce40a` (la demande (1)), aucune PR ouverte, checkout propre ; aucune demande neuve à
    D chez A, B, C depuis l'entrée précédente.
  - **Livré** : (2) `source` (`MEMOIRE_FONDS` | `MEMOIRE_CABINET` | `LECTURE` | `SAISIE`) et `memoireId` à
    l'indexation, rendus dans `indexation` ; `400 SOURCE_D_INDEXATION_INVALIDE`, `422 MEMOIRE_INTROUVABLE` ; sans source,
    la précédente s'efface ; nature corrigée au contrôle ⇒ `SAISIE`. (3) `fondsNumero` à `POST …/lots`, `fondsNumero` et
    `dossierId` au suivi, route `GET …/ged/cabinet/lots?fonds=` (rattachés + non rattachés dont une pièce est au fonds,
    `rattache`, `piecesAuFonds`, 500 au plus) ; `409 LOT_D_UN_AUTRE_FONDS` ; lot rattaché hors portée ⇒ `404
    LOT_INCONNU`. (5) `bordereauxScelles` (total, mois), `nom` et `pays` du cabinet depuis le read-model d'identité ;
    `posePar` confirmé (identifiant d'utilisateur).
  - **Communs** : manifeste `ged` **1.12.0** (stories `dc85eb1`, copie à l'octet, empreinte notée) ; `ged.module.ts` ;
    schémas Mongo `ged_lots` et pièces (aucune migration) ; ouverture AD-3 nommée `org-identity.schema` ; liste fermée de
    la portée du cabinet. `document-service` est à D seul : aucun co-titulaire.
  - **Preuves** : Node 25 — unitaires 118/121 (les 3 rouges connues), e2e **17/17, 228** ; Node 24 (étage
    `verification`) — **121/121, 1 475** ; e2e **228/228** ; `tsc` ; **mutations 32/32** ; pile `grp-d` : `document-service`
    **healthy**, MongoDB réel (index et agrégations). Arbre fusionné = arbre éprouvé (`dev` n'avait pas bougé).
    **Verrou Docker** : 01:28 → 01:38 (vérification Node 24, première pile), 01:57 → 01:58 (pile saine) ; B et C prévenus ;
    aucun conteneur `grp-d`.
  - **→ A** : prévenu ici seulement (pas de session sur ce poste) : FE-143, FE-151, AP-51 peuvent générer leurs types
    depuis l'OpenAPI vivant (`LotsDuFondsDto`, `LotDuFondsDto`, `CreationLotCabinetDto.fondsNumero`,
    `IndexationDto.source` / `memoireId`, `bordereauxScelles`, `nom`, `pays`). AP-51 n'aura les ajouts qu'après la
    recopie du BFF par B. **→ B** : prévenu par message à la fusion ; deux demandes ouvertes (BFF, catalogue).
  - **Suivante** : STORY-1171, comme nommé ci-dessus. Reste de la même demande : (4) (FE-166 → 172), avec 1175 et 1176.

- **Demande B STORY-1147 (auth)** ✅ — `comptabilite:periode:cloturer` au catalogue de tenant, hors du jeton, au seul
  `CAB_ASSOCIE` (comme `comptabilite:exercice:cloturer`) : prospera-auth-service **#54**, `dev` **`3d382dd`** (branche
  `cd2ae11`, arbre identique). Demande de B (journal de B, « → D (01/12, STORY-1147) »), servie en tête de 1171, en PR à
  part. Libellé « Clôturer et rouvrir un mois » ; catalogue 169 codes ; `moi-droits` 1.1.0 et
  `identity.droits.changed@1` inchangés. Preuves (Node 25) : rbac, droits, rôles 23 suites 410/410 ; lint, `tsc` ;
  mutations 2/2. Aucun commun. **→ B** : prévenu par message à la fusion.

- **STORY-1171** ✅ 🔐 — la double authentification : s'inscrire, se connecter, codes de secours (`auth-service`, prêté
  par B ; worktree `_wt-d-auth`) : prospera-auth-service **#55**, `dev` **`bcd9a68`** (branche `b4a3e3f`, arbre
  identique) ; annonce avant le code **#1108** (`main` `dfcbcaa` : fiche `stories/STORY-1171.md`, D-1171-1 → 12 ;
  « ⚠ Contrats » ; Q-D-39). **Rituel (01/12)** : prêt constaté (« Passations ») ; la demande 1147 de B servie juste
  avant ; aucune autre demande neuve à D chez A, B, C ; demande de A « → D (30/11, bloc FE-166 → FE-172) », point (1)
  (vrai TOTP, 5 essais puis 15 min, jeton de défi) : servie ; l'e-mail au membre réinitialisé est de 1172.
  - **Livré** : module `second-facteur` (TOTP/HOTP sur `node:crypto`, graine AES-256-GCM sous `SECOND_FACTEUR_CLE`, dix
    codes de secours par HMAC, défi à usage unique de 5 min, cinq essais par compte puis 15 min, piste sans secret) ;
    `POST /auth/login` rend le défi quand le second facteur est actif ; `POST /auth/login/second-facteur` ouvre la
    session ; cinq routes `/users/me/second-facteur`. Aucun fait Kafka, aucun droit, aucun manifeste.
  - **Communs** (dépôt prêté, dits dans la PR et dans « Passations ») : `auth.module.ts`, `auth.service.ts`,
    `auth.controller.ts`, `all-exceptions.filter.ts`, `logger.config.ts`, `env.validation.ts`, `.env.example` ; aucun
    `package.json`, Dockerfile ni migration.
  - **Preuves** : Node 24 — unitaires **106/106 suites, 1 576** ; e2e **18/20, 278/280** (deux rouges connues sur `dev`) ;
    `tsc`, lint. Node 25 — unitaires 102/106 (4 rouges connues). **Mutations 23/23**. Pile `grp-d` : `auth-service`
    **healthy**, preuve HTTP sur MongoDB réel 29/31 (les deux écarts sont des attentes du script, fiche « Preuves ») :
    concurrence (code de secours, code TOTP : une seule session), blocage, jeton de service ; **0 secret sur 27** dans
    les journaux du conteneur. **Verrou Docker** : attendu 02:57 → 03:20 (C puis B), tenu 03:20 → 03:32, rendu ; B et C
    prévenus ; aucun conteneur `grp-d`.
  - **→ B (information)** : « Demandes aux autres groupes ». **→ A** : prévenu ici (pas de session sur ce poste) : FE-166
    et FE-168 génèrent leurs types depuis l'OpenAPI vivant d'`auth-service` (`DefiSecondFacteurDto`,
    `ConnexionSecondFacteurReponseDto`, `EtatSecondFacteurDto`, `EnrolementDto`, `ActivationDto`).
  - **Suivante : STORY-1172** (le cabinet impose la double authentification, l'associé la réinitialise, la piste la
    trace ; `auth-service`, toujours prêté par B).

- **STORY-1172** ✅ 🔐 — le cabinet impose la double authentification, l'associé la réinitialise, la piste la trace
  (`auth-service`, prêté par B ; worktree `_wt-d-auth`) : prospera-auth-service **#56**, `dev` **`fc2d8df`** (branche
  `590e2cf`, arbre identique) ; prospera-notification-service **#96**, `dev` **`2d5bd6a`** (le modèle d'e-mail) ; annonce
  avant le code **#1120** (`main` `5fd645d` : fiche `stories/STORY-1172.md`, D-1172-1 → 12 ; « ⚠ Contrats » ; Q-D-40).
  **Rituel (01/12)** : aucune demande neuve à D chez A, B, C dans `auth-service` ; prêt toujours en cours ; demande de A
  « → D (30/11, bloc FE-166 → FE-172) », point (1), l'e-mail au membre réinitialisé : servi ici.
  - **Livré** : règle par organisation (`FACULTATIVE`, `ASSOCIES`, `TOUS` ; `GET` et `PUT /organizations/me/second-facteur`,
    une ligne par membre), conduite à l'enrôlement sans session (login et acceptation d'invitation :
    `enrolementRequis` ; `POST /auth/login/enrolement` et `…/confirmation`), rafraîchissement refusé au membre visé,
    retrait refusé quand il est imposé, réinitialisation motivée par un associé (`POST /users/{id}/second-facteur/
    reinitialisation` : sessions fermées, e-mail), piste de l'organisation (`GET …/second-facteur/piste`). Gardé
    `TENANT_ADMIN`, organisation du jeton ; aucun droit, aucun manifeste, aucun fait.
  - **Communs** (dépôt prêté, dits dans la PR et dans « Passations ») : `auth.service.ts`, `auth.controller.ts`, motifs de
    session, file de notification (`mail.constants.ts`, `messages-de-compte.ts`, `mail.processor.ts`) ; aucun
    `package.json`, Dockerfile, migration ni `app.module.ts`. `notification-service` est à D seul.
  - **Preuves** : Node 24 — unitaires **107/107, 1 614** (à la reprise : `password.service.spec` a rougi une fois sous la
    charge) ; e2e **19/21** (deux rouges connues) ; `tsc`, lint. **Mutations 28/28**. Pile `grp-d` : `auth-service`
    **healthy**, preuve HTTP **37/37** sur MongoDB réel : **lecture croisée** entre deux organisations, **deux
    réinitialisations simultanées : une seule passe**, jeton de service sous une règle « tous » ; **0 secret sur 24** dans
    les journaux. **Verrou Docker** : attendu 04:21 → 04:51 (C), tenu 04:51 → 05:07, rendu ; B et C prévenus ; aucun
    conteneur `grp-d`.
  - **→ B (information)** : « Demandes aux autres groupes ». **→ A** : prévenu ici (pas de session sur ce poste) : FE-166
    et FE-168 génèrent leurs types depuis l'OpenAPI vivant (`EnrolementRequisDto`, `ActivationConnexionDto`,
    `VueSecondFacteurOrganisationDto`, `PisteSecondFacteurDto`, `ReinitialisationDto`) ; les Route Handlers Next
    reportent le `User-Agent` sur la confirmation de l'enrôlement (elle ouvre la session).
  - **Suivante : STORY-1174** (l'entreprise cliente a ses comptes : le cabinet invite le dirigeant et ses salariés ;
    `auth-service` et `dossier-service`, prêtés par B).

- **STORY-1174** ✅ 👥 — l'entreprise cliente a ses comptes : le cabinet invite le dirigeant et ses salariés
  (`auth-service` et `dossier-service` module `acces`, prêtés par B ; worktrees `_wt-d-auth`, `_wt-d-dossier` ; le modèle
  de l'invitation dans `prospera-notification-service`) : prospera-auth-service **#57**, `dev` **`3e80e3b`** ;
  prospera-dossier-service **#66**, `dev` **`bd23670`** ; prospera-notification-service **#97**, `dev` **`db5f1f5`** ;
  annonce avant le code **#1136** (`main` `0e52b2b` : fiche `stories/STORY-1174.md`, D-1174-1 → 13, Q-D-41 ;
  « ⚠ Contrats », « ⚠ Communs »). **Rituel (01/12)** : aucune demande neuve
  à D chez A, B, C dans ces dépôts ; prêts toujours en cours ; aucune PR ouverte (auth `fc2d8df`, dossier `ba10363`,
  notification `2d5bd6a`). Sert la demande de A « → D (30/11, bloc FE-166 → FE-172) », point (2), pour le nom du rôle
  salarié (`CLIENT_MEMBRE`, le nom du plan) et le SMS de l'invitation, et la part « rôles `CLIENT_*` » de « → B » du
  même bloc (`auth-service` est prêté à D).
  - **Livré** : accès client par dossier (`/organizations/me/acces-client` : inviter, lister, renvoyer, retirer ;
    associé) ; lien de 7 jours, empreinte seule, e-mail ou SMS ; renvoi (lien neuf, trois au plus) ; retrait (compte
    supprimé, sessions fermées) ; un dirigeant par dossier ; rôles `CLIENT_DIRIGEANT`, `CLIENT_MEMBRE` sans droit,
    attribués par l'invitation seule ; jeton du client à audience `espace-client` + `dossiersClient` (tout service qui
    ne l'a pas ouverte le refuse) ; dans `dossier-service`, `GET /dossiers` et `GET /dossiers/{id}` bornés au dossier
    de son entreprise, toute autre route `403 ESPACE_CLIENT_HORS_PORTEE` ; double authentification exigée du dirigeant.
    **Trouvé en route** : la recherche du portefeuille écrasait le `$and` de la portée (corrigé, mutation rouge).
  - **Communs** (dépôts prêtés, dits dans les PR et dans « Passations ») : voir « ⚠ Communs » ; aucun `package.json`,
    Dockerfile, migration ni variable d'environnement ; collection neuve `acces_client`.
  - **Preuves** : Node 24 — auth unitaires **110/110, 1 659**, e2e 19/21 (deux rouges connues) ; dossier **121/121,
    1 973**, e2e **12/12, 425** ; `tsc`. **Mutations 30/30**. Pile `grp-d` : auth et dossier healthy, preuve HTTP 44/44 (lecture croisée, concurrence, 0 secret dans les logs). Lecture croisée : e2e
    `espace-client` (17) et pile (fiche, « Preuves »).
  - **Verrou Docker** : Node 24 tenu 06:32 → 06:43 (attendu depuis 06:10, C), pile tenue 06:58 → 07:02 (attendu, B) ; rendu les deux fois, B et C prévenus ; aucun conteneur `grp-d`.
  - **→ A** : prévenu ici (pas de session sur ce poste) — le salarié s'appelle `CLIENT_MEMBRE` ; FE-167 et FE-168
    génèrent leurs types depuis l'OpenAPI vivant d'`auth-service` (`InviterClientDto`, `AccesClientVueDto`) ; les listes
    des membres contiennent les clients (rôle métier lisible) : à séparer à l'écran. **→ B** : information (« Demandes »).
  - **Suivante : STORY-1175** (la PME téléverse ses factures elle-même ; `document-service` : ouvrir l'audience
    `espace-client` à la route de dépôt, patron de `dossier-service`).

- **STORY-1175** ✅ 📎 — la PME téléverse ses factures elle-même (`document-service`, titulaire D ; worktree
  `_wt-d-document`, départ `cc5ad5a`) : prospera-ocr-service **#46**, `dev` **`6c25e1a`** ; annonce avant le code
  **#1145** (`main` `226a622` : fiche `stories/STORY-1175.md`, D-1175-1 → 11, Q-D-42 ; « ⚠ Contrats », « ⚠ Communs »).
  **Rituel (01/12)** : aucune demande neuve à D chez A, B, C dans ce dépôt (la « → D (01/12, STORY-1104) » de C est
  connue ; placée le 01/12 par l'utilisateur : STORY-1213, après 1176) ; aucune PR ouverte. Sert le point (4) de la demande de A (« Réponses ») pour l'empreinte SHA-256
  et le HEIC ; le lien pièce ↔ ligne de demande reste à 1176.
  - **Livré** : audience `espace-client` acceptée et gardée (toute route non ouverte : `403 ESPACE_CLIENT_HORS_PORTEE`) ;
    `POST` et `GET /espace-client/pieces` (photo, PDF, HEIC ; 10 Mo `413`, type réel `415`, doublon par empreinte
    SHA-256 jugé par dossier `409`, dossier hors du jeton `404`) ; la pièce entre au circuit existant (`origine:
    CLIENT`, `pieceId` = empreinte, lecture en file) ; `origine` et `empreinteSha256` dans `GET /dossiers/{d}/pieces`.
    **Trouvé en route** : réserver la ligne puis la retirer si l'objet échoue enfreignait la garde de conservation
    (aucune suppression de pièce) — l'objet d'abord, la ligne ensuite (D-1175-6 révisée).
  - **Communs** : voir « ⚠ Communs » (fusionné) ; aucun manifeste, `package.json`, Dockerfile, migration ni variable.
  - **Preuves** : Node 24 (étage `verification`, archive `d47fa8a`) : unitaires 124/125 suites (1 529 tests), e2e 17/18 (248) — les deux rouges étaient des régressions de 1175, corrigées dans `3ac09ba` (une suppression dans le dépôt des pièces, refusée par la garde de conservation ; deux routes neuves à classer au recensement de la portée par collaborateur) et revérifiées ; `tsc` du build. Node 25 : unitaires espace-client 48, specs touchées 239, e2e espace-client et portée 81/81 ; mutations 18/18 rouges (4 réécrites pour compiler) ; lint. Pile `grp-d` (auth `3e80e3b`, document `3ac09ba`) : auth et document healthy (§1.5), Kafka healthy après une surcouche plus patiente ; preuve HTTP **26/26** sur MongoDB réel — jetons réels du dirigeant (double authentification), d'une salariée et d'un second dirigeant, dépôt au circuit existant (ligne, objet, lecture tournée), vue du cabinet (origine CLIENT, `?pieceId=` = empreinte), doublon, doublon d'un lot du cabinet, 413, 415, HEIC, **deux envois simultanés : une seule ligne**, **lecture croisée** (D2, dossier du cabinet, autre cabinet, dossier archivé hors jeton : 404, rien d'écrit), listes du dirigeant et de la salariée, routes du cabinet et de la GED fermées au client (403), routes du client fermées à l'associé, index ; **0 secret sur 33** dans les journaux des deux conteneurs.
  - **→ A** : prévenu ici — FE-168 lit `origine` (« déposée par le client »), les refus 413, 415, 409 nommés ; le HEIC
    est accepté sans lecture automatique ; types à régénérer depuis l'OpenAPI vivant. **→ B** : « Demandes » (lot de
    factures, non bloquante), prévenu par message.
  - **Suivante : STORY-1176** (le cabinet demande des pièces au client ; `document-service`), puis **STORY-1213**.

- **STORY-1176** ✅ 📎 — le cabinet demande des pièces au client, et suit la demande (`document-service`, titulaire D ;
  worktree `_wt-d-document`, départ `6c25e1a`) : prospera-ocr-service **#47**, `dev` **`613cda0`** ; annonce avant le code
  **#1152** (`main` `e940b6e` : fiche `stories/STORY-1176.md`, D-1176-1 → 12, Q-D-43 ; « ⚠ Contrats », « ⚠ Communs »).
  **Rituel (01/12)** : aucune demande neuve à D chez A, B, C dans ce dépôt (celle de C, STORY-1104, est STORY-1213,
  placée juste après) ; aucune PR ouverte. Sert le reste du point (4) de la demande de A (« Réponses ») : le lien
  pièce ↔ ligne de demande. Notifications d'une demande : aucune ici, nommées pour 1177 (D-1176-9).
  - **Livré** : demandes (motif, échéance, lignes ; états calculés, `CLOSE` avec motif), vue par dossier (avec les
    pièces du client à ranger) et par portefeuille ; le client voit les demandes de son dossier et y pose ses pièces (à
    l'envoi ou après), les déplace ou les retire tant que le cabinet ne les a pas rangées. **Trouvé en route** : le
    cabinet doit pouvoir confirmer une pièce posée sur une demande déjà satisfaite (D-1176-5 révisée).
  - **Preuves** : Node 24 (étage `verification`, archive `900974d`) : unitaires 128/128 suites (1 598 tests), e2e 19/19 (265), `tsc` du build. Node 25 : unitaires demandes 62, e2e demandes, portée et espace-client 98/98 ; lint. **Mutations 31/31** rouges (une seconde passe de 27 sur une base verte : la première avait été faussée par une édition pendant le run, « Pièges »). Pile `grp-d` (auth `3e80e3b`, document `900974d`) : auth et document healthy (§1.5) ; preuve HTTP **38/38** sur MongoDB réel — vrais jetons (associée, collaborateur, associé d'un autre cabinet, dirigeant à double authentification, salariée, dirigeante d'un autre dossier), **lecture croisée** (hors portefeuille, dossier du cabinet, autre cabinet : 404 au corps identique, rien d'écrit ; client d'un autre dossier : 404), dépôt avec ligne vérifiée avant d'écrire, **deux pièces simultanées sur une ligne : 200 et 409**, **la même pièce sur deux demandes simultanées : jamais sur deux** (index unique réel), confirmation sur demande satisfaite, refus au client d'une pièce rangée, portefeuille par portée, clôture, 403 croisés ; **0 secret sur 36** dans les journaux des deux conteneurs, aucun motif journalisé. Verrou Docker : 11:18 → 11:33 (deux prises par le script, rendues par `trap`), B et C prévenus ; aucun conteneur `grp-d`. Arbre de `dev` identique à l'arbre éprouvé (`dev` n'avait pas bougé).
  - **→ A** : prévenu ici — FE-167 et FE-168 lisent ces routes au travers du BFF (1179) ; aucune ligne n'est devinée
    par le serveur (l'application envoie `ligneId`). **→ 1177** : faits ou lecture planifiée (D-1176-9).
  - **Suivante : STORY-1213** (le rangement des documents du dossier de financement ; `document-service`, hors `ged`) — ✅ livrée (ci-dessous).

- **STORY-1213** ✅ 📎 — le rangement des documents du dossier de financement (`document-service`, hors de `ged`,
  titulaire D ; worktree `_wt-d-document`, départ `613cda0` ; demande de C, D-1104-14 et 15) : prospera-ocr-service
  **#48**, `dev` **`95a9466`** ; annonce avant le code **#1161** (`main` `6dbc542` : fiche `stories/STORY-1213.md`,
  D-1213-1 → 13 ; « ⚠ Contrats », « ⚠ Communs ») et amendement après la relecture de C **#1164** (`main` `aa5549a`,
  D-1213-14 → 17). **Rituel (01/12)** : aucune demande neuve à D chez A, B, C dans ce dépôt ; deux informations de C
  intégrées (STORY-1106 : la cible `GARANTIE` ; STORY-1110, bilan #201, `dev` `88bad83` : origine `GENERE` et le mode
  `TABLEAU`, qui reste à bilan, D-1213-13).
  - **Livré** : six opérations de service (ranger en flux, la référence, les octets à l'identique, l'aperçu signé, les
    octets de l'aperçu, le retrait) ; jeton de service seulement (`JETONS_DE_SERVICE=bilan-service:…`, patron de 589) ;
    portée (organisation, dossier, appelant) ; DOCX et XLSX convertis par LibreOffice dans l'image (+575 Mo).
  - **Preuves** : Node 24 (étage `verification`, archive `5e157fc`) : unitaires 132/132 suites (1 673 tests), e2e 20/20 (287), `tsc` du build. Node 25 : unitaires du rangement 75, e2e du rangement 22/22 (dont 401 pour le jeton d'un membre et d'un client, 20 Mio passent, 20 Mio + 1 refusés annoncés ou par morceaux, envoi coupé en plein flux sur une vraie socket, lecture croisée, OpenAPI), recensement de la portée ; lint des fichiers touchés. **Mutations 45/45** rouges (quatre qui cassaient la compilation, `noUnusedLocals`, réécrites ; la seule survivante, les bornes du répertoire ZIP, tuée par un test de plus, `95a9466`). Pile `grp-d` (auth `3e80e3b`, document `5e157fc`, image runtime avec LibreOffice) : auth et document healthy (§1.5) ; preuve HTTP **42/42** sur MongoDB et MinIO réels — vrais jetons (associée, client d'audience `espace-client`) refusés `401` comme l'absence de jeton, lecture croisée (autre organisation, autre dossier : 404 au corps identique, retrait refusé, fichier intact), 20 Mio tout juste relus à l'identique, 20 Mio + 1 annoncés (413, connexion fermée) et par morceaux (413), envoi coupé à 3 Mio sur 8 (aucune référence), macros et JSON refusés (415), URL signée qui rend l'original et refusée si la signature change, **DOCX et XLSX convertis par LibreOffice en vrais PDF** (trois aperçus simultanés, dont deux du même DOCX : une seule conversion, 17 s), aperçu gardé, téléchargement d'origine intact, idempotence (201, 200, 409 ; deux envois simultanés de la même clé : une seule référence, index unique réel), retrait (204, 410, objet converti effacé, trace `RETIRE`), clé rejouée sur une référence retirée (409), dossier archivé puis absent du read-model (lire servi, ranger 404) ; **objets dans le bucket : 8 pour 8 attendus** (rien à moitié rangé) ; **0 secret sur 17** dans les journaux des deux conteneurs, aucun nom ni contenu journalisé. Image : 1,63 Go (1,05 avant : **+575 Mo**, plus que les 350 estimés en D-1213-10). Verrou Docker : 12:20 → 12:23 (Node 24) et 12:23 → 12:39 (pile), rendus par `trap`, B et C prévenus ; aucun conteneur `grp-d`.
  - **→ C** : prévenue (PR, SHA, mode d'emploi de l'adaptateur et de la reprise : fiche, « Livré » ; D-1213-12).
  - **Suivante : STORY-1177** (les relances de la demande, et les notifications du client ; `prospera-notification-service`), puis 1212.
- **STORY-1177** ✅ — les relances de la demande de pièces, et les notifications du client (`document-service`,
  `prospera-notification-service`, `auth-service` prêté) : prospera-ocr-service **#49** (`dev` **`844450c`**),
  prospera-notification-service **#98** (`dev` **`6ed0c01`**), prospera-auth-service **#58** (`dev` **`776b295`**) ;
  fiche `stories/STORY-1177.md` (D-1177-1 → 16, Q-D-44, 45), annoncée avant le code (#1170, `main` `bb69d4d`). Voie (a) : faits `document.demande-de-pieces.creee` et `.relancee` publiés
  par l'outbox de `document-service` (schémas sources dans le dépôt, patron `ged.*` : rien dans `prospera-plateforme`),
  planificateur chez l'émetteur (arrêt structurel sur satisfaite ou close), destinataires lus à `auth-service` au moment
  du fait (route interne neuve), cloche, e-mail et SMS. La cloche du client sous son jeton : nommée pour 1179 (D-1177-14).
  - **Preuves** : Node 24 document 134/134 + e2e 20/20, notification 303/303 + e2e 20/20 ; mutations 66/66 ; pile `grp-d` 42/44 (deux KO du décodage des sujets dans le script, pas du produit) : création → fait → cloche, e-mail, SMS ; lecture croisée ; relance manuelle et automatique, idempotence (trois passages, reprise, rejeu Kafka), arrêt sur close et satisfaite ; 0 secret sur 51. Verrou rendu (18:55), B et C prévenus.
  - **→ B** : recopie du manifeste `notification` 1.2.0 au catalogue (« Demandes »).
  - **Suivante : STORY-1212** (Money Vibes est prévenu du quota d'archives dépassé ; `prospera-notification-service`).
- **STORY-1212** ✅ — Money Vibes est prévenu quand un cabinet dépasse son quota d'archives (`prospera-notification-service`) :
  prospera-notification-service **#99** (`dev` **`0dccd0f`**, **`e6e68c4`**) ; fiche `stories/STORY-1212.md` (D-1212-1 → 7),
  annoncée avant le code (#1180, `main` `4dad6ff`). Sur `ged.quota.depasse`, cloche et e-mail aux `TENANT_ADMIN` actifs de
  `ORGANISATION_PLATEFORME_ID` (read-model `org_membres`, aucune adresse en configuration, aucun appel à auth-service),
  modèle `archives-quota-depasse-plateforme` (nom et pays du cabinet, volume, quota), clé `archives:<eventId>:plateforme` ;
  le nom vient d'`org_profils` (champ `nom` projeté d'`identity.org.*`) ; garde du passage entre organisations.
  - **Preuves** : Node 24 unitaires 307/307 (4 937), e2e 20/20 (297), `tsc` ; mutations 25/25 ; pile `grp-d` 29/31 (deux
    KO du pilote : `destinataireRef` d'un envoi e-mail = l'adresse résolue ; corrigé `e6e68c4`) ; 0 secret. Verrou
    19:44 → 20:02, B et C prévenus ; aucun conteneur `grp-d`.
  - **Suivante : STORY-1178** (les commentaires ; `document-service`).
- **STORY-1178** ✅ — les commentaires sur une pièce, une demande ou une écriture (`document-service`, module `echanges` ;
  `notification`) : prospera-ocr-service **#51** (`dev` **`16af99a`**), prospera-notification-service **#100**
  (`dev` **`78f9bef`**) ; fiche `stories/STORY-1178.md` (D-1178-1 → 15, Q-D-46, 47), annoncée avant le code (#1192,
  `main` `ee1826e`). Un fil par objet, rang atomique, lu ou non lu par lecteur ; l'écriture lue chez la comptabilité avec
  le jeton du membre ; mentions prévenues par `notification` au seul membre qui a accès (associé, collaborateur affecté,
  client de l'objet) ; client borné, jamais un fil d'écriture ; aucun effacement.
  - **Preuves** : Node 24 : document 139/139 suites (garde des contrats corrigée), e2e 21/21 (308), tsc ; notification 311/311 (5 009), e2e 20/20 (297), tsc. Mutations 54/54 (document 33, notification 21 ; 17 réécrites qui ne compilaient pas, une équivalente écartée). Pile grp-d 53/53 + rejeu 1/1 (relancée après correction d'un contrôle du script), 0 secret sur 37.
  - **→ B** : recopie du manifeste `notification` 1.3.0 au catalogue (« Demandes ») ; la lecture de l'écriture par la
    route de la comptabilité : pour information, rien ne change chez B.
  - **Suivante : STORY-1179** (le BFF de l'espace client ; relais des fils de 1178) — ✅ livrée (ci-dessous).
- **STORY-1179** ✅ — l'API mobile de la PME (BFF `admin-panel`, dossier `src/espace-client/` ; `notification`) :
  admin-panel **#49** (`dev` **`6025df8`**), prospera-notification-service **#101** (`dev` **`f02de57`**) ; fiche `stories/STORY-1179.md` (D-1179-1 → 12, Q-D-48), annoncée avant le code (#1204, `main`
  `b937153`). Quatorze opérations sous `/api/v1/espace-client/…` sous le seul jeton du membre client (stratégie propre,
  audience `espace-client`) ; dossiers projetés ; relais du jeton, codes traversants, 503 ; téléversement en flux (20 Mio
  de transport) ; limite 120 / min par membre, 20 téléversements / min, 600 / min par IP ; `X-Forwarded-For` relayé
  (D-1179-12) ; contrat OpenAPI dédié (D-L8-7) ; cloche de `notification` ouverte au client (D-1177-14).
  - **Preuves** : Node 24 BFF 52/52 (831), e2e 19/19 (346), tsc ; notification 312/312 (5 031), e2e 21/21 (308), tsc ;
    `document-service` (vérification restée de 1178, `295f721`) 139/139 (1 809). Mutations 37/37. Pile `grp-d` à travers
    le BFF 40/40 + 3/3 (seconde passe ; la première, 38/40, a fait trouver D-1179-12), 0 secret sur 50. Verrou rendu
    (01:44), B et C prévenus ; aucun conteneur `grp-d`.
  - **Au déploiement** : `TRUSTED_PROXIES` de `dossier-service`, `document-service`, `notification` = l'adresse du BFF.
  - **→ A** (information, « Réponses ») : FE-168 génère ses types depuis `/api/docs/espace-client-json`.
  - **Suivante : STORY-1180** (la recette de l'espace client ; `prospera-recette`).
- **STORY-1180** ✅ — la recette de l'espace client de bout en bout (`prospera-recette`, parcours de D
  `espace-client`) : prospera-recette **#40** (`dev` **`88f3794`**) ; fiche `stories/STORY-1180.md` (D-1180-1 → 7),
  annoncée avant le code (#1217, `main` `d12a659`). Sur pile `grp-d` neuve, images à leur `origin/dev` : invitation
  (dirigeant par e-mail, salarié par SMS), activation et double authentification (TOTP), demande de deux pièces,
  téléversement par l'API mobile (BFF), écriture proposée par la comptabilité (lot `pieces-du-dossier`, OCR), commentaire,
  relance (« Relancer maintenant », D-1180-3), demande satisfaite ; lecture croisée ; objets RFC 2047.
  - **Preuves** : 9/9 tests, `BILAN-1180 58/58`, 0 secret sur 39 dans six journaux ; `npm test` 219/219. Premier passage
    rouge (`TRUSTED_PROXIES=uniquelocal` refusé en production) ; corrigé en CIDR, second passage vert. Verrou rendu (03:07),
    B et C prévenus ; aucun conteneur `grp-d`.
  - **SMS** : prouvé jusqu'à l'envoi routé seulement (D-1180-4 révisée : l'associé n'administre pas les canaux, aucune
    passerelle) ; la remise d'un SMS de demande ou de relance est nommée pour plus tard.
  - **Suivante : STORY-1173** (l'import d'écritures ; débloquée, 1158 de B fusionnée).

- **STORY-1173** ✅ — l'import d'écritures depuis un fichier d'échange (`prospera-comptabilite-service`, dossier de D
  `src/import-ecritures` ; `auth-service` prêté pour le droit) : comptabilité **#40** (`dev` **`f3db4eb`**), auth **#60**
  (`dev` **`f47e33d`**) ; fiche `stories/STORY-1173.md` (D-1173-1 → 16), annoncée avant le code (#1225, `main` `5a525fa`).
  Le fichier des écritures de 1158 et le CSV documenté `prospera-ecritures-a-importer` 1.0.0 ; aperçu sans écriture ;
  tout ou rien au brouillard par `BrouillardService.saisir`, `origine: 'IMPORT'` (1151 de B) ; équilibre par pièce,
  comptes au plan du dossier sans repli (décision `remplacer`), mois clos refusés ou reportés d'un geste ; empreinte
  SHA-256 unique par dossier ; fichier exporté par ce dossier refusé (409) ; droit `comptabilite:ecritures:importer`.
  - **Preuves** : Node 25 module 63/63, auth 422/422 ; mutations 38/38 (+ 2/2 auth) ; pile `grp-d` saine, HTTP (santé,
    routes, OpenAPI) ; Node 24 unitaires 112/112 suites (1 720) ; socle `import-ecritures` 13/13, `fichier-des-ecritures`
    12/12, `ecritures` 19/19, `periodes` 15/15, `instance` 12/12 ; 0 secret. Verrou rendu, B et C prévenus ; aucun
    conteneur `grp-d`.
  - **Manifeste `comptabilite` 0.18.0** (après 0.17.0 de 1151) : recopie au catalogue → B (ouverte, regroupée).
  - **Suivante : STORY-1185** (1089 de C n'est pas fusionnée : 1181 → 1184 attendent).

- **STORY-1185** ✅ — l'offre « facturation » de la PME cliente s'installe par le moteur (`prospera-ventes-service`,
  worktree `_wt-d-ventes` gardé pour 1186 → 1189 ; `auth-service` prêté pour les droits) : ventes **#18** (`dev`
  **`62e77ef`**), auth **#61** (`dev` **`61a3437`**, rebasée après #62 de C) ; fiche `stories/STORY-1185.md`
  (D-1185-1 → 12), annoncée avant le code (#1235, `main` `48d0968`). Manifeste `facturation` 1.3.0 sans dépendance
  dure (recopié par B, catalogue #120, `dev` `5d51cf6`) ; la PME est un dossier client du cabinet (Q-D-49) : le moteur
  installe `facturation` seule dans l'organisation du cabinet, l'associé l'ouvre par PME (dernier numéro repris), le
  dirigeant (jeton `espace-client`) émet des factures à lignes libres, une série par PME, TVA du barème du pays,
  fiche légale lue chez `dossier-service` à l'émission (D-1185-11) ; trois vérifications C13 servies au moteur.
  - **Preuves** : Node 24 unitaires 71/71 suites (789 tests), e2e 2/2 suites (32 tests ; l'offre seule : `commande`, `approvisionnement`, `entrepot` en 403 `<MODULE>_NOT_ENTITLED`, le jeton du client hors portée en 403 `ESPACE_CLIENT_HORS_PORTEE`, un jeton de client sans dossiers lisibles en 401), intégration 19/19 suites (212 tests ; le banc de la PME rejoué vert après ses deux correctifs, 6/6) (50 émissions
    concurrentes consécutives, lecture croisée, vérifications) ; mutations 37/38 (1 équivalente) + auth 3/3 ;
    pile `grp-d` (catalogue et moteur réels) : recette verte 6/6, BILAN-1185 31/31 (installation seule par le moteur, garde, facture FAC-2026-000143 de la PME, 20 émissions concurrentes sans trou, lecture croisée, 0 secret sur 18).
  - **Verrou Docker** : sessions 07:18 → 07:42 (Node 24), 07:55 → 08:12 (Node 24, images), 08:26 → 08:42, 08:42 → 08:56, 08:57 → 09:22 (**38 min : dépassement dû au démarrage à froid de la pile, B et C prévenus**), 09:47 → 10:10, 10:26 → 10:37 ; rendu à chaque fois par `trap EXIT` ; aucun conteneur `grp-d`.
  - **Demandes** : → B recopie 1.3.0 **servie** (#120) ; → B (neuve, non bloquante) la famille de référentiels de
    `facturation` (D-1185-12). → A (information) : types de FE-176 depuis l'OpenAPI vivant de `ventes`.
  - **Suivante : STORY-1186** (le devis et la proforma acceptés en ligne, convertis en facture ; `_wt-d-ventes`).

- **Demandes de C sur `prospera-notification-service` (fin de STORY-1166)** ✅ — le dépôt revient à D à `ee1a931`
  (« Passations », constaté). Demandes : journal de C, « Demandes », « → D (01/12, STORY-1165) » et « → D (01/12,
  STORY-1166) » ; fiche `stories/STORY-1166.md` (« Nommé, non fait », D-1166-11). Aucun identifiant neuf. Sous-session à
  part, en parallèle de STORY-1171 (worktree de docs `_wt-d-stories-notif`).
  - **(1) Le ticket des quatre e2e rouges — servi** : prospera-notification-service **#95**, `dev` **`38fe4ea`**
    (`MNV-TICKET(notification)`). `envois`, `appel-de-service`, `rail-notification` : le module de test fournit le
    read-model `Utilisateur` qu'`EnvoisService` injecte depuis STORY-651 ; `health` : le faux client Kafka répond à
    `admin().listTopics` (ce que lit `/health` depuis 937 et 957) au lieu de `describeCluster`. Aucune assertion ne
    change, aucun fichier de `src/`. Ticket `tickets/TICKET-BACKEND-notification-e2e-rouges.md` : **fermé**.
  - **(2) Le manifeste `notification` 1.1.0 — servi** (cette PR de docs) : `consomme` rattrapé sur le code —
    `fiscal.obligation.alerte-echeance` (1165), les cinq `ged.*@1` (1166), et, trouvé en plus, `sinistres.dossier.changed@1`
    (STORY-1051) ; l'état publié est noté branché (950). `publie` inchangé (`notification.envoi_de_masse.termine` est
    déclaré dans le code mais publié nulle part : il reste hors du manifeste). **→ B** : recopie au catalogue
    (« Demandes aux autres groupes »).
  - **(3) « Money Vibes en est prévenu » du quota dépassé (AP-51, D-1166-11) — évalué, non codé : à placer par
    l'utilisateur** (recommandation et estimation dans « Réponses aux demandes reçues »).
  - **Communs** : le manifeste `notification` (« ⚠ Communs ») ; la PR de code n'en touche aucun.
  - **Preuves** : Node 25 — les quatre suites **4/4, 75 tests** ; mutation du faux Kafka (un `listTopics` qui rejette)
    ⇒ 3 tests de `health` rouges ; Node 24 (étage `verification`, archive LF) — e2e **20/20 suites, 297/297 tests** (avant :
    16/20, 229/297) ; lint des fichiers touchés, `tsc --noEmit` 0. §1.5 : sans objet (tests seulement). Arbre fusionné
    = arbre éprouvé (`dev` n'avait pas bougé). **Verrou Docker** : 02:21 → 02:24 (script autonome, rendu par son
    `trap`) ; B et C prévenus ; image jetable supprimée, aucun conteneur `grp-d`.
  - **Servies au passage** (par 1165 et 1166 de C, dans le dépôt prêté) : « ← A (29/11, FE-143) » (le rappel d'un
    original rendu en retard), le quota de « ← A (30/11, AP-50 → AP-53) » pour le cabinet, « ← B (26/11, STORY-1123) »
    et « ← C (26/11, STORY-318) » (« Réponses » et « Demandes » ci-dessous).
  - **Suivante** : celle de la session de groupe (STORY-1171 est en cours dans une autre sous-session).

- **Demandes de B (STORY-1142) et de C (STORY-1168) sur `dossier-service` — le miroir des paquets** ✅ B · ✅ C —
  `src/modules/pays/paquets-packages.miroir.ts` (`dossier-service`, prêté par B ; worktree `_wt-d-dossier`). Sous-session
  à part, en parallèle de STORY-1172 (worktree de docs `_wt-d-stories-dossier`). Aucun identifiant neuf.
  - **Rituel (01/12)** : première unité de D dans ce dépôt au lot 8 ; **prêt constaté** (« Passations ») à `origin/dev`
    `45e5d6f`, le SHA écrit par B dans ses « Passations », aucune PR ouverte.
  - **← B 1142 — servie** : prospera-dossier-service **#64**, `dev` **`f73ebaf`** (branche `53c1896`, arbre identique ;
    `dev` n'avait pas bougé) ; annonce dans « ⚠ Communs » avant la fusion (**#1118**, `main` `d80fd5b`).
    `syscohada-revise@2.4` et `smt-togo@1.1`, `packageDans` balance + bilan, relevés sur bilan `e9d89db` et balance
    `d4c4620` ; specs du registre alignées (le Togo à quatorze référentiels de bout en bout, `@2.4` pour les dix-sept
    pays OHADA) ; aucun statut de pays ne change. **→ B** prévenu par message à la fusion (`moneyvibes-apps-f3`).
  - **← C 1168 — servie** : prospera-dossier-service **#65**, `dev` **`ba10363`** (`zone-franche-togo@1.1`,
    `packageDans: ['bilan-service']`, après `@1.0`, relevé sur bilan `a64223b`, PR #197 de C) ; aucune spec du registre
    à réaligner (bilan seul). **→ C** prévenu par message (`moneyvibes-apps-d5`).
  - **Communs** : la copie de référentiel (« ⚠ Communs ») et les deux specs du registre ; aucune migration, aucun module,
    aucune dépendance, aucun Dockerfile (§1.5 : pas de `compose up` exigé).
  - **Preuves** (Node 25, sans Docker) : `src/modules/pays` **115/116** (sur `origin/dev` : 113/116 — les deux
    confrontations « ni plus, ni moins » à bilan et balance que #64 verdit, et une rouge du poste, « Pièges ») ;
    unitaires 113/120 suites, 1 939 tests verts (6 suites du client Kafka natif, connues sous Node 25, et la même
    rouge) ; **mutations 3/3** ; lint des fichiers touchés 0 ; `nest build` 0. **Verrou Docker : jamais pris** ; aucun
    conteneur `grp-d`. `_wt-d-dossier` remis en HEAD détachée sur `f73ebaf` (gardé pour 1174).
  - **Suivante** : STORY-1172 (en cours dans l'autre sous-session), puis 1174 (`dossier-service`, module `acces`).

- **Demande 3 de C (STORY-1089) sur `dossier-service` — la mission signée, une preuve de mandat de plus** ✅ C —
  (AC-5 de 1089, FE-144 point 2 de A ; `dossier-service` prêté par B ; worktree `_wt-d-dossier`, branche
  `MNV-1089-dossier` ; docs `_wt-d-stories-2`, en parallèle de STORY-1186). Aucun identifiant neuf, pas de fiche.
  - **Servie** : prospera-dossier-service **#68**, `dev` **`b9156e3`** (branche `9e55f55`, arbre identique, `dev` n'avait
    pas bougé) ; annonce « ⚠ Communs » et « ⚠ Contrats » avant la fusion **#1266** (`main` `ea7713d`).
  - **Livré** : module `src/modules/mandats/`, consommateur supervisé de `missions.mission.signee@1` (groupe
    `dossier-missions`, `fromBeginning`) ; entrée **`MISSION_SIGNEE`** (« Lettre de mission signée ») au journal du
    dossier ; `MANDAT_ATTESTE` inchangé. Décisions (sans fiche, notées ici) : **(1)** un type d'entrée neuf plutôt qu'un
    second `MANDAT_ATTESTE` (l'attestation de création reste seule de son type) ; **(2)** auteur `SYSTEME`, `le` = heure
    d'enregistrement (règle du journal), date de signature dans `details.signeeLe` ; **(3)** une preuve par mission :
    marque `missions_signees_recues`, `missionId` unique, **sans TTL** (le journal est append-only : un rejeu tardif ou
    un fait réémis sous un autre `eventId` ne doit rien réécrire), dans la transaction de l'entrée ; **(4)** dossier
    inconnu ou d'une autre organisation que celle du fait : rien d'écrit, message passé, trace sans le nom du
    signataire ; dossier archivé : la preuve est écrite ; **(5)** lecture stricte des champs exigés, tolérante aux
    champs en plus, signataire réduit à nom et fonction, `schemaVersion` ≠ 1 refusée.
  - **Communs** (dépôt prêté, dits dans la PR et dans « Passations ») : voir « ⚠ Communs ». Aucune dépendance,
    Dockerfile ni migration ; pas de manifeste de module pour `dossier-service` : **aucune recopie → B**.
  - **Preuves** : Node 25, `src/modules/mandats` 40/40 ; lint des fichiers touchés 0 ; `tsc` 0 ; **mutations 12/12**
    rouges sur leur assertion (trois réécrites pour compiler). **Node 24** (étage `verification`, archive `9e55f55`) :
    unitaires **123/123 suites, 2 015 tests** ; e2e **12/12, 425** ; `tsc` du build. **Pile `grp-d`** (mongo, kafka,
    `dossier-service` runtime, **healthy**, `/health` kafka up ; §1.5) — **consommateur réel sur Kafka**, neuf messages
    clés par `dossierId` (topic à 3 partitions), groupe à lag 0 : D1 reçoit **2** `MISSION_SIGNEE` (lettre v1 SCAN,
    avenant v2 LIEN), le dossier archivé D3 **1**, le dossier de l'autre cabinet D2 **0** (fait de l'organisation A qui
    vise D2 : refusé) ; rejeu exact et même mission sous un autre `eventId` : rien de plus ; `schemaVersion` 2, corps
    illisible, dossier inconnu : ignorés et tracés (4 lignes) sans bloquer la partition ; `MANDAT_ATTESTE` 1/1/1
    inchangés ; 3 marques, index unique présent ; entrée relue (auteur `SYSTEME`, organisation A, détails complets) ;
    **nom du signataire dans les journaux du conteneur : 0**. Relecture depuis le début non jouée (piège ci-dessous) :
    l'idempotence est prouvée par les deux rejeux.
  - **Verrou Docker** : tenu 12:10 → 12:18 (pris libre), rendu par le `trap` ; aucun conteneur `grp-d`.
  - **→ C** prévenu par message à la fusion. **Suivante** : celle de la session de groupe (STORY-1186 en cours ailleurs).

- **STORY-1186** ✅ — le devis et la proforma de la PME, acceptés en ligne, puis convertis en facture
  (`prospera-ventes-service`, worktree `_wt-d-ventes` gardé pour 1187 → 1189 ; `notification` et `auth` (prêté) par un
  sous-agent) : ventes **#19** (`dev` **`bfec2c2`**), notification **#103** (`dev` **`9aa4b43`**), auth **#65** (`dev`
  **`ac39c83`**) ; fiche `stories/STORY-1186.md` (D-1186-1 → 12, Q-D-51), annoncée avant le code (#1261, `main`
  `234af75`). Brouillon sans numéro ; envoi `DEV-`/`PRO-` dans la série de la PME (émetteur lu chez `dossier-service`,
  mentions de la future facture jugées, empreinte SHA-256, lien de 7 jours, SMS par `notification`) ; page publique au
  patron de 1089 (code SMS, trois essais, cinq codes, usage unique) ; acceptation tracée (nom, instant, canal,
  téléphone masqué, deux empreintes) ; conversion sans ressaisie, un devis une facture, dans la transaction du numéro.
  - **Preuves** : Node 24 unitaires 72/72 (826), e2e 2/2 (32), intégration 20/20 (219) dont `devis-pme-http` 7/7
    (10 conversions concurrentes ⇒ une facture ; 20 envois ⇒ 20 numéros consécutifs) ; mutations 12/12 + 8/8 (+2/2
    notification, 1/1 auth) ; compose `grp-d` sain (§1.5). Recette de bout en bout avec SMS réel : nommée, avec 1188.
  - **Verrou Docker** : sept sessions de 12:41 à 13:27 (la plus longue 6 min), rendu par `trap EXIT`, 90 s avant toute
    reprise ; aucun conteneur `grp-d`.
  - **Demandes** : → A (information) : types de « Mes ventes » et de la page publique depuis l'OpenAPI vivant de
    `ventes` ; l'adresse du lien est `FACTURATION_DEVIS_LIENS_BASE_URL` + jeton (la page de A au déploiement).
  - **Suivante : STORY-1187** (les factures récurrentes ; `_wt-d-ventes`).

- **Demande de C (STORY-1208, 02/12) sur `auth-service` — le droit de plateforme `parrainage:gerer`** ✅ C — (AP-63,
  fiche `stories/STORY-1208.md` D-1208-9 de C ; `auth-service` prêté par B ; worktree `_wt-d-auth`, branche
  `MNV-1208-auth` ; docs `_wt-d-stories-2`). Aucun identifiant neuf, pas de fiche de D.
  - **Servie** : prospera-auth-service **#66**, `dev` **`5173e39`**.
  - **Livré** : `parrainage:gerer` entre au **catalogue des permissions de la plateforme** (STORY-103 : 18 codes, avec
    son libellé pour les cases à cocher de la console) ; **rôle système neuf `PLATFORM_SALES`** (« Équipe commerciale »,
    `parrainage:gerer` seul, seedé et réaligné au démarrage, non supprimable) ; `PLATFORM_ADMIN` le porte par
    construction (catalogue entier). Droit de plateforme ⇒ dans `perms[]` du jeton d'un membre de Money Vibes doté du
    rôle (perms = droitsPlateforme ∪ droits), jamais hors du jeton.
  - **Décisions** : **D-1208-auth-1** — le rôle « Équipe commerciale » n'existait pas : rôle **système** (code) plutôt
    que rôle composé à la console (donnée), parce qu'AP-63 le place dans le sélecteur de profils de toute installation,
    avec `parrainage:gerer` **seul** (« il ne voit que cette page ») ; nom anglais au patron des sept autres
    (`PLATFORM_SALES`), libellé français dans sa description. Ni `org:read` ni `catalog:read` : la page n'en a pas
    besoin. **D-1208-auth-2** — porteurs : l'équipe commerciale et l'administrateur plateforme (défaut de la question 1
    d'AP-63) ; agent KYC, support, auditeur, comptable, marketing, direction : non. **D-1208-auth-3** — borne du jeton :
    catalogue plateforme + droits du jeton = **43 sur 44** (`borne-du-jeton.spec`) : **une seule place reste** ; le
    prochain droit dans le jeton devra passer hors du jeton ou relever la borne (mesurée).
  - **Preuves** : Node 25, `src/common/rbac`, `src/modules/rbac`, `src/modules/droits`, `src/modules/admin`,
    `src/modules/auth` : 38/38 suites, 612 tests (rôle par rôle : `PLATFORM_SALES` et `PLATFORM_ADMIN` l'ont dans
    `droitsPlateforme` et `perms[]`, les six autres rôles plateforme et tous les rôles de tenant non) ; **mutations 4/4**
    rouges ; lint des fichiers touchés 0 ; `nest build` 0. Deux e2e ne changent que leur compteur (17 → 18). **Verrou
    Docker : jamais pris.**
  - **→ B** (recopie à l'octet de `permission.enum.ts`, voir « Demandes ») ; **→ C** prévenu par message à la fusion.

- **STORY-1187** ✅ — les factures récurrentes de la PME (`prospera-ventes-service`, worktree `_wt-d-ventes` gardé
  pour 1188 → 1189) : ventes **#21** (`dev` **`99beb36`**), et en tête ventes **#20** (`dev` `7261d5e` : recette de 1185
  sans `zone-franche-togo@1.1`, D-1185-12, demande de B) ; fiche `stories/STORY-1187.md` (D-1187-1 → 12, Q-D-52),
  annoncée avant le code (#1274, `main` `37ec96e`). Modèle (depuis une facture ou des lignes), périodicité mensuelle,
  trimestrielle, annuelle, date de fin ; planificateur horaire : brouillon sans numéro ou facture émise à l'échéance,
  une échéance traitée une fois (clé unique dans la transaction) ; pause sautée, panne rattrapée, arrêt définitif ;
  repli en brouillon nommé ; offre coupée ⇒ rien ne se crée.
  - **Preuves** : Node 24 intégration 21/21 (224) dont `recurrentes-pme-http` 5/5 (4 répliques concurrentes ⇒ une
    facture), unitaires 73/73 (838), e2e 2/2 (32), build ; mutations service 13/13 + pures 10/10 ; pile `grp-d` : recette de 1185
    rejouée sans référentiel 6/6 (BILAN 31/31), `ventes` sain (§1.5).
  - **Verrou Docker** : cinq sessions de 14:38 à 16:20 (la plus longue 28 min, images de la pile, coupée avant 30 min),
    rendu par `trap EXIT`, 90 s avant toute reprise ; aucun conteneur `grp-d`.
  - **Demandes** : → B D-1185-12 **servie** (ventes #20) ; → A (information) : types de « Factures qui reviennent » et
    « Facture à relire » depuis l'OpenAPI vivant de `ventes`.
  - **Suivante : STORY-1188** (le lien de paiement et les relances de la PME ; `_wt-d-ventes`).

- **STORY-1188** ✅ — les relances automatiques des factures impayées de la PME (`prospera-ventes-service`, worktree
  `_wt-d-ventes` gardé pour 1189 ; `notification`) : ventes **#22** (`dev` **`0432d8c`**), notification **#104** (`dev`
  **`6a3be8b`**) ; fiche `stories/STORY-1188.md` (D-1188-1 → 13, Q-D-53), annoncée avant le code (#1285). Envoi de la
  facture par SMS et e-mail avec le lien de la facture (dérivé, un pour sa vie) ; page sans compte (reste dû,
  modalités) ; paiements saisis et reste dû (hausse conditionnelle, jamais plus que le TTC) ; calendrier par PME
  (−3, 0, +7, +15, +30), client coupé ; planificateur (une ligne par facture et par étape, la plus récente seule après
  une panne, coupures sans rattrapage) ; « Relancer maintenant » une fois par jour ; « Qui me doit de l'argent ».
  Correctif de 1186 trouvé par la recette : canal de la route directe en minuscules (400 sinon).
  - **Preuves** : Node 24 intégration 22/22 (230) dont `relances-pme-http` 6/6 (quatre répliques ⇒ une relance ;
    dix « Il a payé » concurrents ⇒ un ; rattrapage : la plus récente seule), unitaires 74/74 (867), e2e 2/2 (32),
    build ; mutations service 18/18 + pures 12/12. Pile `grp-d` : ventes et notification healthy (§1.5) ; la recette
    de bout en bout avec SMS réel (`scripts/recette/1188/`) a trouvé le défaut du canal de 1186 (400), puis **non
    jouée jusqu'au bout, cause environnement** (poste surchargé le 07/12 au soir ; nommée : la rejouer).
  - **Verrou Docker** : dix sessions du 07/12 18:17 au 08/12 00:50 ; **une de 40 min** (recette, 22:19 → 22:59 :
    amorçage lent, `down -v` expiré, douze conteneurs retirés par la session de groupe) — au-delà des 30 min ; le
    trap vérifie désormais zéro conteneur `grp-d` avant de rendre ; aucun conteneur `grp-d`.
  - **Demandes** : → C (07/12) : `cabinet-service` envoyait le canal en majuscules à `notification` (400) — **servie**
    (prospera-cabinet-service #3, `dev` `e459ba2` : `email` pour le lien, `sms` pour le code ; D-1089-27 ; docs `d25c57f`) ;
    → A (information) : types de « Qui me doit de l'argent », du calendrier et de la page de la facture depuis
    l'OpenAPI vivant de `ventes` ; adresse du lien = `FACTURATION_FACTURES_LIENS_BASE_URL` + jeton.
  - **Suivante : STORY-1189** (les faits de la facture et de ses paiements portant le dossier) ; sa preuve attendait
    1143 de B : **fusionnée** (comptabilité #26, `dev` `7278bd2`).

- **Demandes 1193 et 1195 de B servies (09/12) sur `prospera-notification-service` — les modèles `correctif-securite` (1193) et `fin-de-maintenance` (1195) au périmètre de `centrale-service`, dans la même PR** ✅ B — (journal de B « → D (09/12, STORY-1193) » et « → D (09/12, STORY-1195) », fiches `stories/STORY-1193.md` et `STORY-1195.md` de B ; worktree `_wt-d-notif`, branche `MNV-1193-notification` ; docs `_wt-d-stories-2`). Aucun identifiant neuf, pas de fiche de D ; chemin de 1191.
  - **Servie** : prospera-notification-service **#107**, `dev` **`f25bee2`** (1193 = `a24249e`, 1195 = `f25bee2`). Périmètre de `centrale-service` : `['instance-silence', 'correctif-securite', 'fin-de-maintenance']` ; modèle système `correctif-securite` (1193 ; e-mail, `fr` et `en` ; variables, toutes des chaînes : `instanceId`, `version`, `niveauCorrectif`, `avis`, `critique`, `cvss`, `exploitee`, `annonceLe`) ; modèle système `fin-de-maintenance` (1195 ; e-mail, `fr` et `en` ; `instanceId`, `version`, `majeure`, `finMaintenance`, `joursRestants`, `miseAJour`) ; ni lien, ni secret, ni organisation ; inventaire des modèles 61 → 63. Appel inchangé (route directe `POST /api/v1/service/envois`, même jeton, `canal: 'email'`). Preuves (SHA testé `dde7091`, arbre identique à `f25bee2`) : Node 24 Docker (verrou 19:15 → 19:31, rendu à zéro conteneur) lint complet 0, tsc 0, unitaires 322 suites / 5 361 tests (5 360 verts, 1 ignoré), e2e 21 suites / 308 tests, build 0 ; Node 25 tsc 0, lint 0, 69 suites / 2 030 tests ; mutations 14/14 tuées (7 par modèle). Un premier passage Docker (17:21) n'avait rien prouvé (npm ci en échec réseau, `nest: not found`) : rejoué en entier. Manifeste notification inchangé (ni modèles ni appelants) : aucune recopie → B. Aucun fichier commun (D-L8-1). Fusion sans CI GitHub (règle du 09/12 : preuves locales en commentaire de la PR).

- **Demande de B (STORY-1191, 08/12) sur `prospera-notification-service` — `centrale-service` appelant de la route directe et modèle `instance-silence`** ✅ B — (journal de B « → D (08/12, STORY-1191) » ; worktree `_wt-d-notif`, branche `MNV-1191-notification` ; docs `_wt-d-stories-2`). Aucun identifiant neuf, pas de fiche de D. Reprise après le redémarrage du poste du 08/12.
  - **Servie** : prospera-notification-service **#106**, `dev` **`087ac2a`**. Appelant `centrale-service` (périmètre : `instance-silence` seule) ; modèle système `instance-silence` (e-mail, `fr` et `en` ; `instanceId`, `dernierContactLe`, `joursDeSilence` ; ni lien ni secret) ; inventaire des modèles 60 → 61 ; jeton : entrée `centrale-service:<jeton ≥ 32 caractères>` de `JETONS_DE_SERVICE` (côté centrale : `CENTRALE_NOTIFICATION_JETON`). Preuves : Node 25, 1669 tests, tsc, lint, mutations rouges ; pas de Docker (aucun module Nest ni dépendance). Manifeste notification inchangé (ni modèles ni appelants).

- **Demande de C (STORY-1211, plan §6, 07/12) sur `prospera-notification-service` — l'abonnement prolongé par un
  parrainage, prévenu au parrain et au filleul** ✅ C — (fiche `stories/STORY-1211.md` D-1211-9 de C ; producteur
  paiement #133, `dev` `010c0e5` ; worktree `_wt-d-notif`, branche `MNV-1211-notification` ; docs `_wt-d-stories-2`).
  Aucun identifiant neuf, pas de fiche de D.
  - **Servie** : prospera-notification-service **#105**, `dev` **`f983527`** ; annonce #1311 (`main` `2d52d3c`).
  - **Livré** : consommateur de `paiement.abonnement.prolonge@1` (module `parrainage`, groupe `notification-parrainage`,
    `KAFKA_PARRAINAGE_GROUP_ID`) ; cloche et e-mail, `fr`, par la porte interne, aux associés (`TENANT_ADMIN`) actifs
    du cabinet abonné ; trois modèles système (`fr`, `en`) : `parrainage-parrain-prolonge` (filleul, mois, echeance),
    `parrainage-parrain-plafond-atteint` (« plafond annuel atteint » quand `mois < moisPrevus`),
    `parrainage-filleul-prolonge` (echeance) ; pile de preuve `scripts/recette/1211`.
  - **Décisions** : **D-1211-notif-1** — trois modèles plutôt qu'une variable de texte (aucune conditionnelle, AD-8 ;
    le texte du plafond reste traduit) ; cloche et e-mail comme les autres alertes d'un cabinet ; le plafond ne vaut que
    pour le parrain (D-1211-7). **D-1211-notif-2** — le cabinet prévenu est `organisationAbonnee` : l'`Envoi` s'écrit
    dans ce cabinet, l'`orgId` du fait (la plateforme) n'est que la clé de partition ; aucun passage entre
    organisations (la garde de 1212 nomme ce service) ; aucun contrôle de l'`orgId` contre `ORGANISATION_PLATEFORME_ID`
    (topic à producteur unique, schéma fermé ; la garde de 1212 réserve ce réglage). Hors contrat (statut autre
    qu'`ACTIF`, origine inconnue, échéance non repoussée…) : ignoré, l'offset avance. **D-1211-notif-3** — l'autre
    cabinet nommé par l'annuaire local `org_profils` (projeté d'`identity.org.*` depuis 1212), seulement dans le message
    au parrain ; inconnu ou sans nom : « nom non connu » (patron de D-1212-3), jamais un identifiant ; le message au
    filleul ne nomme pas le parrain (texte de C). **D-1211-notif-4** — clé `prolongation:<origine>:<reference>` (la clé
    de rejeu du producteur, pas l'`eventId`) ; une référence hors des caractères d'une clé passe par son empreinte
    SHA-256. **D-1211-notif-5** — péremption 72 h (D-1165-8 : groupe neuf en `fromBeginning`). **D-1211-notif-6** —
    destinataires : les `TENANT_ADMIN` actifs (D-1165-2) ; aucun : rien ne part, journalisé.
  - **Preuves** : Node 25 : 51 + 8 tests neufs, gardes vertes, tsc et lint 0 ; mutations 27/27 rouges sur assertion. Node 24 (archive de `aa63656`) : unitaires 5295 verts, 2 gardes rouges (`purete-du-domaine` : le domaine importait `kafka/` ; `aucun-appel-au-paiement` : un chemin d’import nommant le paiement) corrigées par `058b44c` (le domaine porte `OrigineProlongation`, le contrat entrant devient `kafka/evenements-entrants/abonnement-events.ts` ; aucune logique changée, tsc 0) ; e2e 21/21 (308 tests) ; build ok. Image `runtime`, pile `grp-d` saine (health/live 200, UnknownDependencies 0) ; pilote `scripts/recette/1211` 28/28 (parrain, filleul, rejeu, hors contrat, plafond, nom non connu, aucune adresse au journal).
  - **→ B** : recopie du manifeste `notification` 1.4.0 au catalogue (« Demandes ») ; **→ C** prévenu par message.

- **STORY-1181** ✅ — le temps passé, par collaborateur, par dossier et par mission, et le budget d'heures
  (`prospera-cabinet-service`, dossier `src/modules/temps/` sous la garde de `missions` ; worktree `_wt-d-cabinet` gardé
  pour 1182 → 1184 ; `auth-service` prêté) : cabinet **#5** (`dev` **`b55f5ed`**), auth **#68** (`dev` **`96c37f5`**) ;
  fiche `stories/STORY-1181.md` (D-1181-1 → 13, Q-D-54), annoncée avant le code (#1320, manifeste `missions` 0.3.0).
  Saisie par pas de 15 min sur mission signée ou en interne ; chrono tenu par le serveur (un par membre, plafonné) ;
  habitudes et reprise de semaine ; envoi dès le vendredi, réouverture ; validation de l'associé en lot (verrou) ;
  corrections avec motif ; vues de la semaine, de l'équipe et du budget (consommé, non validé, restant, dépassement,
  pourcentage au plus proche — D-1181-10 amendé —, alerte à 80 %). Aucun fait publié : 1182 et 1183 lisent `TempsService`.
  - **Preuves** : Node 24 e2e 3/3 suites (29) dont `temps` 9/9 (saisies concurrentes : jamais plus de 24 h par jour ;
    lecture croisée entre organisations), unitaires 29/29 (371) ; mutations 14/14 (service) + 28/28 (pures) + 2/2
    (auth) ; Node 25 domaine 21/21, invariants 7/7, `tsc` et lint 0 ; `cabinet-service` healthy dans `grp-d` (§1.5).
  - **Verrou Docker** : une session, 08/12 12:16 → 12:24, rendu par `trap EXIT` après zéro conteneur `grp-d`. Deux
    lancements antérieurs n'ont jamais pris le verrou (poste saturé, puis redémarrage de 11:13) : relancés.
  - **Demandes** : → B (ordre « aa ») **servie** (catalogue #132) ; → C prévenu de la fusion (communs du socle) ;
    → A (information) : types de FE-173 depuis l'OpenAPI vivant de `cabinet-service`.
  - **Suivante : STORY-1182** (la facture au temps passé ; `_wt-d-cabinet`).

- **STORY-1189** ✅ — les ventes de la PME arrivent dans la comptabilité de son dossier (`prospera-ventes-service`,
  worktree `_wt-d-ventes`) : ventes **#23** (`dev` **`41351fa`**) ; fiche `stories/STORY-1189.md` (D-1189-1 → 7, Q-D-55),
  annoncée avant le code (#1321). Chaque facture émise de la PME publie `facturation.facture.emise@1` dans la
  transaction de son numéro (dossier, client, lignes et nature, TVA par taux, `tiersId` `pme:<clientCle>`) ;
  `natureDesVentes` réglée par l'associé à l'ouverture ; `commande` écarte un fait qui porte `dossierId`.
  - **Preuves** : Node 25 unitaires 97/97, mutations pures 11/11 ; **Node 24** (Docker, image `base`, MongoDB 7 en jeu de répliques) : unitaires 887/887, e2e 32/32, build ok (6cfde2a) ; intégration 230/231, le rouge (`devis-pme-http`, attente pas à jour : nature `null` sur les lignes d'un devis sans `natureDesVentes`) corrigé par 058084d, puis les 4 suites PME 25/25 ; mutations du service 5/5 rouges sur assertion (S1 aucun fait, réécrite pour compiler ; S3 nature non figée ; S4 nature non réglée ; S5 changement de nature jugé inchangé ; S6 vue sans nature).
    Bout en bout : le vrai consommateur de 1143 de la comptabilité (`dev` `8d0e769`, image de vérification de B, Kafka KRaft et MongoDB 8 réels) lit les faits produits par `ventes` : **4/4** — AC-6 écriture FLUX proposée, complète, au brouillard VE (411 = TTC 997 100, 7011 845 000, **4431** 152 100) et client au tiers ; AC-3 sans nature : incomplète (`IMPUTATION_A_CHOISIR`) ; rejeu : aucune seconde écriture ; AC-5 autre dossier : rien ici. (Premier passage 3/4 : la spec attendait 4432, erreur de la spec corrigée ; B ne change rien.)
  - **Verrou Docker** : trois passages par script autonome (12:05 final, 12:11 int, 12:26 mut), chacun sous 30 min ; rendu par le `trap` à zéro conteneur `grp-d` (dernier rendu 12:28).
  - **Demandes** : → B ordre « z » partie 1 **servie** (paiement #135, `dev` `950544e`) ; partie 2 (recopie des deux
    schémas dans `contrat/consommes/` de la comptabilité) **ouverte**, SHA de ventes `41351fa` donné à B.
  - **Suivante : STORY-1203** (l'automatisation de la saisie, `_wt-d-compta`).

- **STORY-1203** ✅ — les règles d'affectation du cabinet (`prospera-comptabilite-service`, dossier de D
  `src/automatisation`, worktree `_wt-d-compta`) : comptabilité **#55** (`dev` **`1750ad6`**) et auth **#69** (`dev`
  `3dd7995`) ; fiche `stories/STORY-1203.md` (D-1203-1 → 13), annoncée avant le code (#1343). Une règle est une donnée
  (tiers, mots du libellé, fourchette HT → compte, TVA, compte de TVA, axe), portée cabinet ou dossier, rang unique et
  contigu, versions en ajout seul, compte au plan à l'enregistrement et à l'activation ; moteur pur pour 1204.
  - **Preuves** : Node 25 61 tests, mutations 37/37 rouges sur assertion (7 réécrites pour compiler) ; **Node 24** unitaires
    1986, socle des règles 8/8, `instance`, `plan-propre`, `memoire` verts ; compose `grp-d` sain, routes 401.
  - **Rouge transitoire** : `module.manifest.spec` de la comptabilité, tant que B n'a pas recopié le manifeste 0.23.0.
  - **Demandes** : → B recopie du manifeste `comptabilite` 0.23.0 (ouverte, SHA `1750ad6`).
  - **Suivante : STORY-1204** (l'application des règles aux écritures proposées, `_wt-d-compta`).

- **STORY-1204** ✅ — les règles s'appliquent aux écritures proposées (`prospera-comptabilite-service`, dossiers de D
  `src/automatisation` et `src/import-ecritures`, worktree `_wt-d-compta`) : comptabilité **#56** (`dev` **`7112f0a`**) ;
  fiche `stories/STORY-1204.md` (D-1204-1 → 11), annoncée avant le code (#1353). `AffectationParLesReglesService.proposer`
  (la règle active qui l'emporte, au plan du dossier ; source `REGLE_DOSSIER` / `REGLE_CABINET`), essai sur six mois
  (`POST …/{numero}/essai`, trace `dernierEssai`), `ESSAI_REQUIS` à l'activation, `comptesAbsents[].regles` (aperçu).
  - **Preuves** : Node 25 82 + 68 tests, mutations 40 (37 rouges sur assertion, 3 équivalentes) ; Docker : fiche.
  - **Demandes** : → B lot de factures avant la mémoire (ouverte, non bloquante, SHA donné) ; → B recopie 0.23.0 servie.
  - **Suivante : STORY-1205** (les actions en masse dans le brouillard, `_wt-d-compta`).

- **STORY-1205** ✅ — les actions en masse dans le brouillard (`prospera-comptabilite-service`, dossier de D
  `src/automatisation`, worktree `_wt-d-compta`) : comptabilité **#59** (`dev` **`6eb2eb3`**) ; fiche
  `stories/STORY-1205.md` (D-1205-1 → 12), annoncée avant le code (#1363). `POST …/exercices/{e}/actions-en-masse/
  validation | reimputation | suppression` : chaque écriture par le service unitaire de B, une issue par écriture, un
  bilan qui dit `complete` ; la ligne de piste du geste cite l'action (`donnees.actionEnMasse`, demande « ag » de B).
  - **Preuves** : voir la fiche (Node 25, mutations, Node 24 et socle, compose).
  - **Demandes** : → B « ag » servie (#57, `82fbbb2`) ; → B « af » (1204, lot de factures) servie (#58, `b88ed6d`).
  - **Suivante : STORY-1206** (les écritures récurrentes du dossier, `_wt-d-compta`).

- **STORY-1206** ✅ — les écritures récurrentes du dossier (`prospera-comptabilite-service`, dossier de D
  `src/automatisation`, worktree `_wt-d-compta`) : comptabilité **#60** (`dev` **`ec80295`**) ; fiche
  `stories/STORY-1206.md` (D-1206-1 → 12), annoncée avant le code (#1379) ; manifeste 0.24.0 recopié dans
  prospera-stories (#1381). Modèles `FIXE` ou `EMPRUNT` au dossier ; passage du planificateur à l'exercice (une
  proposition par modèle et par mois, réservée avant la saisie de B, reprise sans doublon) ; `PERIODE_CLOSE` refusée
  puis reportée d'un geste.
  - **Preuves** : voir la fiche (Node 25, mutations 88/88, Node 24 et socle, compose) ; sans CI GitHub (facturation).
  - **Demandes** : → B recopie du manifeste `comptabilite` 0.24.0 — ouverte ; → A information FE-172 — ouverte.
  - **Suivante : STORY-1207** (la lecture d'une pièce par le modèle de langage, `document-service`).

- **STORY-1182** ✅ — la facture au temps passé (`prospera-cabinet-service`, sous-dossier `src/modules/temps/facturation/`
  sous la garde de `missions` ; worktree `_wt-d-cabinet` gardé pour 1183 → 1184) : cabinet **#6** (`dev` **`a95f129`**) ;
  fiche `stories/STORY-1182.md` (D-1182-1 → 11), annoncée avant le code (#1339, manifeste `missions` 0.4.0). Le temps
  validé du mois d'une mission marquée devient un brouillon de facture d'honoraires de 1090 (`preparerBrouillon`,
  origine `TEMPS`, série `HON-` unique ; une ligne par collaborateur, heures × taux = HT au franc) ; un temps n'entre que
  dans une facture (lot + marque `factureLot` en transaction, 409 `TEMPS_DEJA_FACTURE`) ; le lot suit sa facture
  (brouillon supprimé : libéré ; émise : jamais) ; taux par membre (facturé, coût) et missions facturables. Aucun droit
  neuf, aucun fait publié.
  - **Preuves** : Node 25 : unitaires 14/14, tsc/lint 0, mutations pures 23/23 ; Node 24 (Docker) : e2e 4 suites 36/36, unitaires 30 suites 382/382, `cabinet-service` sain (§1.5) ; mutations du service 16/16 (11/16 puis cinq cas e2e de plus, D-1182-11 ; e2e facture-temps 6/6) ; arbre fusionné = arbre prouvé (`ae3eeda`).
  - **Verrou Docker** : pris par scripts autonomes (trap : rendu à zéro conteneur `grp-d`), rendu à 14:29 et 15:15 ; aucun message de verrou.
  - **Demandes** : → B (recopie 0.4.0) **servie** (catalogue #134) ; → C (lignes au temps non modifiables) **servie**
    (cabinet #7 `137bbbd`) ; C prévenu de la fusion (communs du socle).
  - **Suivante : STORY-1183** (la rentabilité par dossier et par collaborateur ; `_wt-d-cabinet`).

- **STORY-1183** ✅ — la rentabilité par dossier et par collaborateur (`prospera-cabinet-service`, dossier
  `src/modules/rentabilite/` sous la garde de `missions` ; worktree `_wt-d-cabinet` gardé pour 1184) : cabinet **#8**
  (`dev` **`685ec41`**) ; fiche `stories/STORY-1183.md` (D-1183-1 → 12), annoncée avant le code (#1356, manifeste
  `missions` 0.5.0). `GET /cabinet/rentabilite?du&au` (`missions:catalogue:gerer`, lecture seule) : facturé HT (émis −
  avoirs, `FacturesService`), encaissé HT (`EncaissementsHtService`, D-1226-4), temps valorisé au coût de l'heure
  (1182), marge ; par dossier et mission, par collaborateur (part au taux facturé, plus fort reste), par mois (« pas
  encore facturé ») ; constats de FE-174 ; mêmes totaux sur les trois regards. Aucun droit neuf, aucun fait publié.
  - **Preuves** : Node 25 : unitaires 24/24, tsc/lint 0, mutations pures 55/55 ; Node 24 (Docker) : e2e rentabilite 8/8, toutes les e2e 5 suites 44/44, unitaires 31 suites 406/406, `cabinet-service` sain (§1.5) ; mutations du service 21/21 ; arbre fusionné = arbre prouvé (`3341028`).
  - **Verrou Docker** : pris par script autonome (trap : rendu à zéro conteneur `grp-d`) ; aucun message de verrou.
  - **Demandes** : → B recopie du manifeste `missions` 0.5.0 (ouverte, SHA `685ec41`) ; C prévenu de la fusion (communs du socle).
  - **Suivante : STORY-1184** (les prospects du cabinet ; `_wt-d-cabinet`).

- **STORY-1184** ✅ **partie 2 fusionnée** (2026-12-09) — la proposition est la mission de 1089 du prospect, « gagné »
  rattache la mission signée : cabinet **#13** (`dev` **`442cfa8`**) ; fiche « Livré — partie 2 » (D-1184-14 → 21,
  AC-8 → 12) ; annonce #1398 (manifeste `missions` 0.7.0). Rien dans `src/modules/missions/`.
  - **Preuves** : Node 25 : lint 0, tsc 0, unitaires 40 suites 488/488 (5 ignorés), build 0, mutations pures 58/58 (50 au premier passage ; 7 qui ne compilaient pas réécrites, une survivante tuée par un test) ; Node 24 (Docker) : unitaires 40 suites 493/493, e2e prospects 20/20 (la neuve `prospects-propositions` 7/7, la partie 1 13/13), toutes les e2e 8 suites 71/71, tsc 0, build 0, `cabinet-service` sain (§1.5 : runtime + compose grp-d, /health 200, 401 sans jeton, 0 secret aux journaux) ; mutations du service 46/46 (base verte ; 7 réécrites pour compiler avant la passe) ; arbre fusionné = arbre prouvé (`e0c12be`).
  - **Verrou Docker** : pris par scripts autonomes (trap : rendu à zéro conteneur `grp-d`) ; aucun message de verrou.
  - **Demandes** : → B recopie missions 0.7.0 — **servie** (catalogue #141, `dev` `c8c9c91`) ; → C état du dernier lien dans `vueMission` — **servie** (09/12, cabinet #14, `d8776e8`), non
    bloquante.
  - **Suivante** : aucune au lot 8 (1207 placée au lot 10 par le plan du lot 9) ; le lot 8 de D est fini.
- **STORY-1184** 🔧 **partie 1 fusionnée** (2026-12-09 ; sans C, décision de la session de groupe du 08/12) — les
  prospects du cabinet : cabinet **#12** (`dev` **`c11a004`** ; remplace #9, conflit sur `invariants.spec.ts` après 1266),
  auth **#70** (`dev` `2a026ab`) ; fiche `stories/STORY-1184.md` (D-1184-1 → 13 ; AC-1 → 7 livrés). Cycle du prospect
  (ajout, fiche, rendez-vous, relance, prochaine action, perdu, reprise, page et actions du jour) et ouverture du dossier
  par `POST /api/v1/dossiers` de `dossier-service` ; manifeste `missions` 0.6.0 (`missions:prospect:gerer|superviser`).
  - **Preuves** : Node 25 : unitaires prospects + invariants 40/40, lint 0, tsc 0, mutations pures 55/55 ; Node 24 (Docker) : unitaires 39 suites 478/478, e2e prospects 12/12, toutes les e2e 7 suites 63/63, tsc 0, build 0, `cabinet-service` sain (§1.5 : runtime + compose grp-d, /health 200, 401 sans jeton, 0 secret aux journaux) ; mutations du service 45/45 (43/46, deux cas e2e de plus, une équivalente nommée) ; arbre fusionné = arbre prouvé (`d76904d`).
  - **Verrou Docker** : pris par scripts autonomes (trap : rendu à zéro conteneur `grp-d`) ; aucun message de verrou.
  - **Demandes** : → B recopie du manifeste `missions` 0.6.0 **servie** (catalogue #139, `dev` `38ebe58`) ; C prévenu (manifeste, droits).
  - **Partie 2 attend une session neuve** : la suite de 1089 de C est fusionnée (cabinet #10, `dev` `a66b7a9`) ; la
    proposition devient une mission de prospect, « gagné » appelle `rattacherAuDossier` (AC-8 → 12).
  - **Partie 2 en cours (2026-12-09)** : contrat et décisions D-1184-14 → 21 annoncés (« ⚠ Contrats », « ⚠ Communs »),
    manifeste `missions` 0.7.0 ; code sur la branche `MNV-1184-p2` (`_wt-d-cabinet`).
- **STORY-1184** ⏸ (avant) — les prospects du cabinet, jusqu'au dossier ouvert (`prospera-cabinet-service`, `prospects`, FE-175) :
  **attend C** (« → C (08/12, STORY-1184) », « Demandes ») — une proposition devient une mission de 1089, et une mission
  n'existe aujourd'hui que sous un dossier (`dev` `685ec41`). Rien de codé, aucune fiche, aucune branche de code ;
  verrou Docker jamais pris. La session de groupe décide de la suite (voir la demande : ce qui peut avancer sans C).
