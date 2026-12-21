# STORY-1276 : L'aide au contrôle fiscal — dossier de justification, articles cités, redressement gonflé repéré

Status: done (2026-12-21, ia-service #28, dev `eac061e`) — **poste 2** (règle §1.11) ; lot 10 de B, n° 21, prise en avance
(`coordination/PLAN-LOT-9-2026-12-08.md` §4.2, ligne 21 ; identifiant réservé par le plan). Sera marquée `code` (PR non
fusionnée, empilée sur la PR #5 de 1249) et intégrée par le poste 1 **après 1248**.

**Épic :** EPIC-251 (« prévoir, rédiger, expliquer » : règles N0 des capacités du cabinet) · FR-112, FR-120 (« toute
proposition s'explique, et la règle fait foi ») · fonction 10 de la note (aide au contrôle fiscal) · spines AD-14, AD-15
de l'assistant, AD-26 de l'IA commune.
**Dépôt :** `prospera-ia-service` (module propre `src/modules/ia/controle-fiscal/`, copies épinglées dans
`src/vendor/procedure-controle-fiscal/`).
**Points :** 8 · **Rempart :** R2 (l'IA ne cite que ce qui existe) · **Dépend de :** STORY-1246, 1247 (fusionnée),
**1249** (PR #5, non fusionnée : la base de cette PR). **Attendue par :** FE-193 (A, maquette validée le 16/12, paquet 2),
STORY-1277 (optimisation fiscale légale, même base).
**Sources :** plan du lot 9 §2.1, §4.1 (fonction 10), §4.2 ligne 21, §4.4 ; `frontend-stories/FE-193.md` (ce que l'écran
attend, dont l'« écart de backend » du type de contrôle) ; fiches 1246, 1247, 1249 ; `referentiels/procedure-controle-fiscal-togo.json`
(amorce, LPF titres IV et VI), `referentiels/procedures-fiscales-togo.json` (sanctions, pénalité d'acompte, LPF Art. 115,
120, 121), `referentiels/paquet-fiscal-togo-2026.json` (taux de TVA et d'IS) ; arbitrages du PO du 16/12 (points 1 et 8).
Code relu avant la fiche : `prospera-ia-service` `MNV-1249` rebasée sur `dev` (`capacites/fiche.ts`, `ancrage/`,
`garde-fous/provenance.ts`, `propositions/port.service.ts`).

---

## Pourquoi

Quand un client du cabinet reçoit une notification de redressement ou prépare un contrôle, le cabinet doit répondre dans
un délai court, avec des pièces et des articles. L'IA prépare le **dossier de justification** : pour chaque chef, les
écritures et pièces du dossier, l'article cité **et résolu dans le corpus** (1249), ce qui manque ; elle **repère ce qui
paraît gonflé** (un chef prescrit, une majoration que le texte ne permet pas, une pénalité mal calculée, un taux ou un
calcul inexact) ; elle dit les **échéances**. Règles N0, aucun modèle de langage. Elle **propose** ; le cabinet décide ;
elle ne dépose, n'envoie et ne signe rien.

## Ce qui existait déjà (relu avant la fiche)

- 1249 : `AncrageLegal.resoudre(ref, { versionCorpus })` rend `RESOLUE` (texte, version, empreinte, statut du corpus,
  avertissement tant que `A_VALIDER`) ou `NON_RESOLUE` (motif fermé). `qualifierSourcage` ; `extrait` relu du corpus.
- 1247 : une proposition de niveau `ANALYSE` sans source, ou d'origine `REGLE` sans règle citée, devient `NON_SOURCEE`
  (le port le fait, pas la capacité).
- La fiche d'une capacité (`FicheDeCapacite`) a une règle **pure** `regle(donnees)` : ni horloge, ni réseau. Elle ne
  reçoit pas l'ancrage : la fiche de 1276 est donc **fabriquée** avec le service de contrôle (qui détient `AncrageLegal`).
- Les référentiels de procédure et de sanctions sont des **amorces « à valider par un expert »** (`_meta.statut`) ; le
  corpus est `corpus-legal-tg@2025.1`, `A_VALIDER`. Le référentiel ne dit pas : jours calendaires ou ouvrables (alerte 6),
  la nullité du délai de 7 jours (alerte 5), le point de départ de la durée de l'art. 233, ni l'activité occulte (alerte 7).

## Contrat annoncé avant le code (« ⚠ Contrats » du journal de B, 17/12)

**Aucun contrat de plateforme, aucune route, aucun fait Kafka, aucun manifeste, aucun code neuf** (`codes-ia.json` reste
v4). La capacité est `fiscal/controle-fiscal@1` (famille `controle-coherence`, origine `REGLE`, niveau `ANALYSE`, maturité `N0`,
`NON_ENGAGEANT`, `effets: []`, droit `ia:capacite:consulter`). Elle passe par le **port unique** (`POST …/propositions`)
quand 1248 l'inscrira ; rien n'est servi avant (`capacitesServies` non touché).

- **Entrée** (`donnees`, champs déclarés : `controle`, `chefs`, `versionCorpus`, `dateDeReference`) :
  - `controle` : `forme` (code du référentiel : `VERIF_COMPTABILITE`, `VERIF_PONCTUELLE`, `VERIF_SITUATION_FISCALE_ENSEMBLE`,
    `CONTROLE_BUREAU`, …), `partiel` (booléen : contrôle partiel, cité à l'art. 205 sans code de forme), `regime`
    (`SMT` | `NORMAL` | `DGE`), `dateAvis`, `dateIntervention`, `dateFinIntervention`, `dateNotification` (réception de la
    notification de redressement), `agissementsFrauduleuxNotifies` (booléen). Dates `AAAA-MM-JJ`.
  - `chefs[]` (≤ 50) : `id`, `libelle`, `impot` (`IS` | `IR` | `TVA` | `ENREGISTREMENT` | `AUTRE_DROIT`), `exercice` (année),
    `baseRedressee`, `tauxApplique` (0,27 = 27 %), `droitsRedresses`, `majoration` `{ fondement` (`DISSIMULATION` |
    `TAXATION_OFFICE`), `taux`, `montant`, `dissimulationQualifiee` (booléen), `regulariseeSous15Jours` (booléen) `}`,
    `penaliteRetard` `{ montantDiffere, moisDeRetard, montant }`, `articlesCites[]` (références libres : « CGI art. 98 »),
    `ecritures[]` `{ id, compte, libelle, montant, date }`, `pieces[]` `{ id, type, libelle }`, `piecesAttendues[]` (types).
  - `versionCorpus` (facultatif ; absent ⇒ la version courante sert et le résultat le dit, D-1276-7) ; `dateDeReference`
    (`AAAA-MM-JJ`, pour les jours restants : la règle n'a pas d'horloge).
- **Sortie** (`contenu`) : `versionCorpus`, `statutCorpus`, `avertissement?` ; `controle` `{ forme, formeLibelle,
  delaiReponseJours }` ; `echeances[]` `{ code` (`REPONSE_NOTIFICATION` | `INTERVENTION_MINIMALE` | `FIN_INTERVENTION_MAXIMALE`),
  `libelle`, `dateLimite`, `joursRestants`, `respectee?`, `article` `{ ref, extrait }`, `effetDuSilence? }` ; `points[]`
  `{ id, libelle, impot, exercice, articles[]` (`{ ref, statut: RESOLUE | NON_RESOLUE, motif?, extrait? }`), `ecritures[]`,
  `pieces[]`, `piecesManquantes[]`, `sourcage` (`SOURCEE` | `NON_SOURCEE`)`, constats[]` (codes) `}` ; `constats[]` `{ code,
  famille` (`MONTANT` | `PROCEDURE`), `pointId?`, `phrase`, `montantEnCause?`, `montantAdmissible?`, `articles[]`
  (`{ ref, extrait }`), `reserve? }` ; `indisponibles[]` `{ code, raison }` (ce qui n'a pas pu être contrôlé, dit en clair) ;
  `totaux` `{ droitsReclames, montantEnCauseRepere }`. `explication.regleAppliquee` = « Règle » + code `controle-fiscal`,
  `article` = les références résolues ; `sources[]` = `{ type: "corpus-legal", ref, extrait }` (articles résolus seulement) et
  `{ type: "donnee-dossier", ref }` pour un constat de pur calcul ; `provenance.versionParametres` est celle de la demande.
- **Pour A (FE-193)** : le type et le délai qui en découle sont servis (`controle.delaiReponseJours`, `echeances[0]`) ;
  jamais de date tant que le type n'est pas précisé (`indisponibles` : `TYPE_DE_CONTROLE_A_PRECISER`) ; aucun montant ni jour
  n'est à calculer à l'écran ; un article non résolu n'est jamais une source (`articles[].statut`). Types générés depuis
  l'OpenAPI du **port** (1246/1247), la forme de `contenu` étant propre à la capacité (cette fiche).

## Ce qui doit être vrai à la fin

1. **Citation résolue ou rien** : chaque article affiché comme source a été résolu par l'ancrage dans la version figée ;
   un article cité par le cabinet qui ne résout pas est rendu `NON_RESOLUE` avec son motif, jamais comme une source ; un
   constat dont l'article ne résout pas **n'est pas produit** (`indisponibles`, jamais un repli sur un article voisin).
2. **Délai de reprise** : un chef dont la notification de redressement (acte interruptif, LPF Art. 336) tombe après la fin
   du délai de reprise de son impôt est repéré `REPRISE_PRESCRITE` (délais du référentiel, jamais du code) ; le délai est
   prolongé de 3 ans seulement si le cabinet déclare des agissements frauduleux notifiés (LPF Art. 334).
3. **Majoration** : 80 % sans dissimulation qualifiée (`MAJORATION_SANS_QUALIFICATION`) ; un taux hors de ceux que le texte
   permet pour son fondement (30 % ou 40 % en taxation d'office, 80 % en dissimulation ; 40 % si la situation a été
   régularisée sous 15 jours) (`MAJORATION_HORS_TEXTE`) ; un montant supérieur au taux × droits (`MAJORATION_MAL_CALCULEE`).
4. **Pénalité de retard** recalculée (LPF Art. 115 : 10 % le premier mois, + 1 % par mois suivant, tout mois commencé
   compté, minimum 1 000 FCFA) ; l'excédent est repéré (`PENALITE_RETARD_MAL_CALCULEE`) ; jamais en dessous.
5. **Base et taux** : taux de TVA ou d'IS supérieur à celui du paquet fiscal (`TAUX_HORS_TEXTE`) ; droits supérieurs à base ×
   taux (`CALCUL_DES_DROITS_INCOHERENT`, sourcé par la donnée du dossier).
6. **Échéances** (FE-193) : délai de réponse 45 jours, ou 22 jours (contrôle ponctuel, sur pièces, partiel) à compter du
   lendemain de la réception (LPF Art. 205), reporté au premier jour ouvrable (LPF Art. 5) ; intervention au plus tôt 7 jours
   après l'avis (Art. 227) ; fin de l'intervention au plus tard à la durée de l'art. 233 par régime ; `joursRestants` depuis
   `dateDeReference`. Dépassement de la durée de l'art. 233 : `DUREE_VERIFICATION_DEPASSEE` (famille `PROCEDURE`, avec ses
   réserves : prorogations, manœuvres frauduleuses).
7. **Dossier** : pour chaque chef, ses écritures, ses pièces, les pièces attendues **absentes** (« demander au client »),
   ses articles ; `sourcage` du chef `NON_SOURCEE` si aucun de ses articles ne résout.
8. **Rien n'est envoyé** : la capacité n'a aucun effet (`effets: []`), le module n'importe aucun client HTTP, Kafka ni de
   dépôt ; la sortie est une proposition que le cabinet accepte, modifie ou rejette (décideur `HUMAIN`).
9. **`NON_SOURCEE` tenu par le port** : sans aucun article résolu, la proposition (niveau `ANALYSE`) n'a pas de source ; le
   port la refuse (`NON_SOURCEE`, 1247). Aucun montant ni délai n'est écrit en dur : tout vient des référentiels épinglés.

## Décisions retenues par défaut (contestables)

- **D-1276-1** — **Module propre, fiche fabriquée** : `src/modules/ia/controle-fiscal/` (règles pures, service, fiche,
  module) ; `ficheControleFiscal(service)` rend la fiche, que 1248 inscrira. `capacites/index.ts`, `capacitesServies` et
  `capacites/fiche.ts` ne sont pas touchés ; `ia.module.ts` ne reçoit que l'import de `ModuleControleFiscal`.
- **D-1276-2** — **Les référentiels sont épinglés, à l'octet** : `procedure-controle-fiscal-togo.json`,
  `procedures-fiscales-togo.json`, `paquet-fiscal-togo-2026.json` copiés de `prospera-stories` dans
  `src/vendor/procedure-controle-fiscal/`, avec `ORIGINE.json` (sha256 des octets, vérifié au test, et du contenu chargé,
  vérifié au démarrage : `REFERENTIEL_ALTERE`, échec fermé comme `CORPUS_ALTERE`). Aucun taux, délai ni numéro d'article n'est
  écrit dans le code : le chargeur les lit (les numéros d'article des sanctions et du taux sont lus de leurs champs `source`).
- **D-1276-3** — **Un constat n'est produit que sourcé** : son article est résolu à chaque appel ; non résolu ⇒ pas de
  constat, une ligne `indisponibles` (`ARTICLE_NON_RESOLU`), et le constat n'est jamais remplacé par un autre. Le sourçage
  d'un chef se juge sur les articles que **le cabinet** cite ; celui des constats, sur les articles **de la règle**.
- **D-1276-4** — **Inconnu n'est pas faux** : une donnée absente ne produit jamais un constat (`dissimulationQualifiee`
  absent ⇒ pas de constat, `indisponibles` : `QUALIFICATION_A_PRECISER`) ; le type de contrôle absent ⇒ aucune date de
  réponse (`TYPE_DE_CONTROLE_A_PRECISER`), comme FE-193 l'exige.
- **D-1276-5** — **Pénalité** (amendée au code) : le texte de l'art. 115 se lit d'une seule façon : 10 % le premier mois, puis
  + 1 % par mois commencé suivant ; permis = max(1 000 FCFA, montant différé × (10 % + 1 % × (mois − 1))), arrondi au franc ;
  le constat vaut au-delà d'un franc de tolérance (Q-PO-1276-1 : lecture à confirmer). La fiche d'origine parlait de deux
  lectures : retirée, la seconde contredisait « 10 % le premier mois ».
- **D-1276-6** — **Jours calendaires, jours ouvrables = hors samedi et dimanche** (Art. 5 : report au premier jour
  ouvrable) ; les jours fériés ne sont pas connus du référentiel (Q-PO-1276-2). Le délai court du lendemain de la réception.
- **D-1276-7** — **La version du corpus** est un champ de la demande (`versionCorpus`), parce que la règle pure ne voit pas
  `provenance.versionParametres` ; absente, la version courante sert et `contenu.versionCorpus` la nomme. Un `versionCorpus`
  inconnu ⇒ aucun article ne résout ⇒ `NON_SOURCEE` par le port, jamais une réponse sans source.
- **D-1276-8** — **Délai de reprise** : `31 décembre de (exercice + valeur du délai)` pour les quatre familles (le texte :
  « fin de la troisième année qui suit… », « expiration de la 1re année suivant… ») ; la comparaison porte sur la date de
  notification (Art. 336 : seule la notification d'une proposition de redressement interrompt ; l'avis de vérification non).
  Sans `dateNotification`, pas de constat (`DATE_DE_NOTIFICATION_ABSENTE`). L'activité occulte n'est pas un cas de
  prolongation du référentiel (alerte 7) : jamais déduite.
- **D-1276-9** — **Les constats sont des repères** (D-193-2, D-193-3) : chaque phrase dit « à valider par un fiscaliste »
  par le champ `avertissement` du corpus (`A_VALIDER`) ; l'IA ne conclut jamais à la nullité ni au dégrèvement.
- **D-1276-10** — **Confiance** : 1 si rien n'est `indisponible`, 0,7 sinon (un contrôle n'a pas pu être fait) ; la règle
  est déterministe, la confiance ne mesure pas une probabilité mais la complétude.
- **D-1276-11** — **Pas de route** : l'écran passe par le port, comme toute capacité (D-1249-9). Aucune lecture d'un
  contrôle par identifiant : le contrôle n'est pas une entité de ce service (il vit chez `fiscal`, l'appelant le met dans la
  demande).

## Questions au PO (avec leur défaut)

- **Q-PO-1276-1** — La pénalité de l'art. 115 se lit-elle 10 % + 1 % × (mois − 1), tout mois commencé compté (lecture
  retenue) ? **Défaut** : oui (D-1276-5).
- **Q-PO-1276-2** — Les délais en jours sont-ils calendaires, et les jours fériés togolais reportent-ils l'échéance ?
  **Défaut** : calendaires, report au prochain jour hors samedi et dimanche (alerte 6 du référentiel), fériés ignorés, dit
  dans `echeances[].libelle` (« hors jours fériés, à confirmer »).
- **Q-PO-1276-3** — Qui valide les règles de contrôle fiscal avant qu'un cabinet les oppose à l'OTR ? **Défaut** : des
  repères « à valider par un fiscaliste » (D-193-3) ; le référentiel et le corpus restent des amorces (Q-PO-1249-1).
- **Q-PO-1276-4** — Le point de départ de la durée de l'art. 233 n'est pas écrit : la date d'intervention sur place ?
  **Défaut** : oui, et le constat de dépassement porte la réserve (prorogations, manœuvres frauduleuses).
- **Q-PO-1276-5** — Le contrôle « partiel » et « sur pièces » n'ont pas de code de forme au référentiel : **défaut** :
  `CONTROLE_BUREAU` pour le contrôle sur pièces, et le booléen `controle.partiel` pour le contrôle partiel (22 jours, Art. 205).

## Demandes → B (1247, 1248)

- **→ B (1248)** : inscrire `ficheControleFiscal(service)` au catalogue du pack cabinet (secteur `fiscal`, code
  `controle-fiscal`, majeure 1, droit `ia:capacite:consulter`, **état publié** requis par la garde `IA_NOT_ENTITLED`) ; le
  service s'obtient par injection (`ServiceControleFiscal`, `ModuleControleFiscal`) ; la fiche se construit au montage, pas à
  l'import. Si la forme d'inscription change, seule la ligne d'inscription suit.
- **→ B (1247, contrat)** : rien. `sources[]` porte `type: "corpus-legal"` et `type: "donnee-dossier"` (codes kebab, déjà admis).

## Rempart : R2

Aucune citation, aucun délai, aucun taux sans article existant dans une version nommée du corpus ou du référentiel
épinglé ; le refus est porté par le domaine, pas par l'écran.

## Hors périmètre

L'écran (FE-193, A), l'export PDF, la réponse à l'OTR rédigée (FE-190, 1272), l'optimisation fiscale légale (1277), la
lecture d'une notification (extraction par OCR ou modèle : le cabinet saisit les chefs, ou l'appelant les extrait),
le dépôt ou l'envoi d'une réponse, la route et le catalogue (1248), la nullité et le dégrèvement (décision du cabinet).

## Fusion après 1248 et #5

La PR de code est **empilée sur la PR #5** (base `MNV-1249`), en `code`, **non fusionnée** : à rebaser sur `dev` après la
fusion de #5, elle-même après 1248 (garde `IA_NOT_ENTITLED`, arbitrage du PO du 16/12 point 1). Le module est inerte tant
que le catalogue ne l'inscrit pas.

## Ce que 1277 (optimisation fiscale légale) doit savoir

- La base est la même : `ModuleAncrage` (`AncrageLegal`), puis `ModuleControleFiscal` qu'elle peut importer pour réutiliser
  `referentiels` (le chargeur épinglé : taux de TVA et d'IS du paquet, sanctions, délais) et `calendrier` (jour ouvrable, ajout
  de jours et de mois, dates `AAAA-MM-JJ`) sans les recopier.
- Le schéma est celui-ci : **règle pure + service qui détient l'ancrage + fiche fabriquée** (`ficheControleFiscal`), constat
  non produit si son article ne résout pas, `indisponibles` pour ce qui n'a pas pu être fait, `sources[]` des seuls articles
  résolus, confiance = complétude. Copier le patron, pas le code.
- Les montants viennent de l'appelant ; l'IA ne calcule jamais un impôt officiel (FR-107) : un scénario est un écart
  entre deux calculs fournis, avec l'article qui l'autorise.
- Les référentiels épinglés sont des amorces : toute valeur nouvelle se lit dans un fichier daté, jamais dans le code.
- Le port est `ANALYSE` : sans source, `NON_SOURCEE`. Une optimisation sans article résolu ne sort pas.

- **D-1276-12** — **Famille** : `controle-coherence` (énumération du contrat, annexe A.1 : `controle` seul est refusé par le schéma).

## Livraison (poste 2, 17/12)

- **PR** : prospera-ia-service **#10** (`MNV-1276`, tête `68768f1`, base **`MNV-1249`**, empilée sur #5, **non fusionnée**) ;
  #5 rebasée sur `dev` après 1247 sans conflit (tête `e8c2315`, 38/38 de l'ancrage). Fiche et annonce : stories #1525.
- **Prouvé sans Docker** : tsc 0, eslint 0, build (référentiels dans `dist/`), jest complet 382 verts / 69 sautés (dont 46 de 1276) ;
  **mutations 14/14 tuées** (citation non résolue, délai de reprise, pénalité, minimum, qualification, fraude, source non
  résolue, jour ouvrable, effets, taux, empreinte, totaux, délai abrégé, partiel) ; la capacité passe par le port (proposition
  conforme au contrat, `NON_SOURCEE` sans article résolu).
- **Reste à prouver sur le poste 1** : `docker compose up` (câblage de `ModuleControleFiscal`), `test/mongo`, `test/pile`, suites
  Kafka (Node 24), inscription au catalogue de 1248, rebase sur `dev` après #5.
- **Écart connu** : `.gitattributes` (`vendor/** -text`) ne couvre pas `src/vendor/` (`text: auto`) ; les copies sont en LF et
  `eol=lf` s'applique : sans risque, à durcir par B.
- **→ A (FE-193)** : le maquette de l'étape « avis » donne l'avis du 16/06 et l'intervention du 22/06 comme « délai de 7 jours
  tenu » : 6 jours seulement ; la règle (LPF Art. 227) rend `respectee: false` pour ces dates.

## Intégration par le poste 1 (2026-12-21)

- **PR** : ia-service #28 (dev `eac061e`), qui remplace la PR #10 du poste 2 (rebasée, commit d'origine gardé).
- **Inscription** : `fiscal/controle-fiscal@1` au montage et au pack cabinet, module `declarations`, **`BIENTOT` jusqu'à la clause C11** de ce module ; portée `DOSSIER` (contrats-ia-v7).
- **Preuves** (sans CI GitHub ; une seule passe pour toute la pile, sommet `3f30cd8`) : étage `verification` vert (779 réussis, 76 sautés), contrat HTTP 30/30 contre les deux profils, MongoDB et décision Kafka de bout en bout 74 réussis (0 échec) ; ia-service #35 (dev `204646f`) passe aussi `PILE_KAFKA` à l'étape du contrat dans `ci.yml`.
