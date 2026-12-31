# STORY-1251 : Le contrôle de balance qui explique — chaque écart dit pourquoi, sa gravité, quoi faire, et d'où il vient

Status: done (2026-12-21, ia-service #31, dev `16730b5`) — **poste 2** (règle §1.11) ; lot 9 de B, n° 8 (`coordination/PLAN-LOT-9-2026-12-08.md`
§4.2, ligne 8), reprise par le poste 2 (décision de l'utilisateur du 19/12). Sera marquée `code` (PR non fusionnée, base
`dev`) et intégrée par le poste 1.

**Épic :** EPIC-250 (« lire, classer, contrôler : les capacités de la lecture et du contrôle ») · FR-101 (le contrôle de
cohérence d'un dossier signale, avec gravité et action, et ne bloque pas), FR-103 (un signal n'est pas une accusation) ·
spines AD-6, AD-7, AD-15, AD-26 de l'IA commune.
**Dépôt :** `prospera-ia-service` (module propre `src/modules/ia/controle-balance/`, copie épinglée du fichier
d'explications dans `src/vendor/controle-balance/`). **Points :** 5 · **Dépend de :** STORY-1246, 1247, 1248 (fusionnées).
**Attendue par :** FE-181 (A, file « à valider » : « les capacités qui alimentent la file : 1250, 1251, 1252… ») et l'écran
des contrôles de la balance (Atelier Balance).
**Sources :** `epics-ia-commune-2026-11-13.md` (EPIC-250, FR-101, FR-103) ; plan du lot 9 §4.2 ligne 8 ;
`coordination/analyse-ia-maquette-2026-12-17.md` ; `frontend-stories/FE-181.md` ; `balance-service` relu sur `origin/dev`
(`controles.regles.ts`, `controles-balance.service.ts`, `dto/rapport-controles.dto.ts`) ; patrons 1273, 1276, 1254
(règle pure + service + fiche fabriquée + référentiel daté épinglé, échec fermé) ; 1248 (`rienAProposer`).

---

## Pourquoi

Le contrôle de balance existe déjà et il est **déterministe** : `balance-service` rend, pour une balance, un rapport de
contrôles (intégrité, cohérence, statut de preuve) avec un code, une sévérité et un écart. Un collaborateur de cabinet lit
« `EQUILIBRE_ACTIF_PASSIF` : échec » et ne sait pas **pourquoi** ce contrôle existe, **ce que l'écart veut dire**, ni **par
où commencer**. L'IA **explique** : pour chaque contrôle en échec ou non vérifiable, elle dit pourquoi on le fait, ce que
signifie l'écart constaté (avec ses chiffres, recopiés), sa gravité, l'action à mener, et le contrôle et la source dont
elle part. Règle N0 et phrases d'un fichier daté, **aucun modèle de langage**. Elle **ne refait aucun contrôle** et ne change
aucune sévérité : un contrôle qui bloque la validation dans `balance-service` continue de le faire là-bas ; **l'IA ne
bloque rien**.

## Ce qui existait déjà (relu avant la fiche)

- `balance-service` : `GET /api/v1/dossiers/{dossierId}/balances/{id}/controles` (rôles `TENANT_ADMIN`, `TENANT_USER`) rend
  `RapportControlesResponseDto` : `balance { id, version, source, etat }`, `integrite[]`, `coherence[]`, `statutPreuve
  { statut, statutEnregistre, base, repartition, annotationRisque?, controle }`, `aVerifierEnAval[]`, `bloquants`,
  `avertissements`, `pretPourDepot`. Un **contrôle** : `{ code, severite (BLOQUANT | AVERTISSEMENT), resultat (OK | ECHEC |
  NON_APPLICABLE), libelle, detail?, ecart?, comptes? (≤ 100), nbComptes?, motif? }`. Onze codes : `EQUILIBRE_MOUVEMENTS`,
  `EQUILIBRE_SOLDES`, `DOUBLON_COMPTE`, `MONTANT_NEGATIF`, `COMPTE_HORS_PLAN`, `EQUILIBRE_ACTIF_PASSIF`,
  `ARTICULATION_RESULTAT`, `ARTICULATION_RESULTAT_TABLEAU_FISCAL`, `ARTICULATION_CA`, `ARTICULATION_TVA`,
  `STATUT_PREUVE_PERIME`. `bloquants` = contrôles `BLOQUANT` en `ECHEC` (la porte de validation, D-098-1) ; `avertissements`
  = `AVERTISSEMENT` en `ECHEC` ; `pretPourDepot` = `bloquants === 0`.
- Le pack des 25 livres (« contrôles balance ») et la porte de validation restent à `balance-service` : **rien n'est refait
  ici** (D-098-9 : « listés, jamais dupliqués »).
- 1246 : un niveau `ANALYSE` sans source devient `NON_SOURCEE` ; `explication.regleAppliquee` seule pour l'origine `REGLE` ;
  1248 : `rienAProposer(motif)` ⇒ état `RIEN_A_PROPOSER`, rien de stocké. 1247 : `effets: []` + `NON_ENGAGEANT` ⇒ jamais
  engageante ; AD-26 : tout nombre rendu se retrouve dans les entrées ou le calcul de la règle.
- `balance` est l'un des six modules du pack cabinet (`packs/cabinet.pack.json`).

## Contrat annoncé avant le code (« ⚠ Contrats » du journal de B, 19/12)

**Aucun contrat de plateforme, aucune route, aucun fait Kafka, aucun manifeste, aucun code neuf** (`codes-ia.json` reste v4/v5/v6,
`contrats-ia-v6`). La capacité est **`balance/controle-explique@1`** (famille `controle-coherence`, origine `REGLE`, niveau
`ANALYSE`, maturité `N0`, `NON_ENGAGEANT`, `effets: []`, droit `ia:capacite:consulter`). Elle passe par le **port unique** quand
1248 l'inscrira (ligne au pack cabinet, module `balance`) ; rien n'est servi avant.

- **Entrée** (`donnees`, champs déclarés : `rapport` et `exposant`, l'échelle de la balance) : le rapport de `balance-service`, **tel qu'il est servi** :
  `{ dossierId?, balance { id, version, source, etat }, integrite[], coherence[], statutPreuve { statut, statutEnregistre,
  base?, repartition?, annotationRisque?, controle }, aVerifierEnAval[] { code, libelle, service }, bloquants?, avertissements?,
  pretPourDepot? }`. Toute clé de plus (au rapport, à la balance, à un contrôle) ⇒ **aucune explication**, motif
  `ENTREE_HORS_LISTE`. Les totaux servis (`bloquants`, `avertissements`, `pretPourDepot`), s'ils sont présents, doivent
  s'accorder avec les contrôles : sinon `RAPPORT_INCOHERENT` (l'IA n'explique pas un rapport qui se contredit).
- **Sortie** (`contenu`) : `explications` (`explications-controle-balance@0`), `versionExplications`, `statutExplications`
  (« AMORCE »), `avertissement`, `portee: "INFORMATION"`, `balance` (reprise), `synthese` `{ controles, conformes, ecarts,
  nonVerifiables, graviteMax, bloquantsServis, avertissementsServis, pretPourDepotServi }`, `constats[]` — triés par gravité
  puis par ordre du fichier : `{ rang, code, famille (INTEGRITE | COHERENCE | PREUVE), libelle, resultat (ECHEC | NON_APPLICABLE),
  severiteBalance, gravite (ELEVEE | MOYENNE | INFORMATION), graviteLibelle, empecheLeDepot (booléen : ce que la porte de
  `balance-service` fait déjà, jamais l'IA), pourquoi, constat?, consequence?, action, ecart?, ecartAbsolu?, sens?, nbComptes?,
  comptes?, detail? (recopié), motif? (recopié), source { service: "balance-service", objet, code, groupe } }`, `conformes[]`
  (codes), `nonExpliques[]` `{ code, raison: CODE_INCONNU }`, `preuve` (`statut`, `statutEnregistre`, `base`, `repartition`
  recopiés, `phrase` du fichier, `annotationRisque` recopiée), `enAval[]` `{ code, libelle, service, phrase }`.
  `explication.regleAppliquee` = « Règle » + code `controle-balance` ; `sources[]` de la proposition = un `{ type:
  "controle-balance", ref: "<balance.id>:<code>", extrait }` par constat ; `confiance` : 1 si aucun contrôle n'est « non
  expliqué », 0,7 sinon.
- **Sans explication** : la règle rend `rienAProposer("<CODE> : <raison>")`, donc l'état `RIEN_A_PROPOSER` avec `motif` (codes :
  `ENTREE_HORS_LISTE`, `RAPPORT_ILLISIBLE`, `RAPPORT_INCOHERENT`, `AUCUN_CONTROLE`, `AUCUN_ECART`, `AUCUN_CODE_CONNU` : des écarts dont aucun code n'est connu du fichier).
- **Pour A (FE-181, écran des contrôles de balance)** : afficher `constats[]` dans l'ordre servi, chacun avec sa gravité
  (`graviteLibelle`), `pourquoi`, `constat`, `action` et sa source ; `empecheLeDepot` dit seulement que `balance-service`
  retient la validation ; pour `RIEN_A_PROPOSER` + `AUCUN_ECART`, dire « tous les contrôles sont conformes ». **Aucun geste
  d'écriture** : l'IA ne corrige rien, l'action est une piste.

## Le fichier d'explications (amorce : `referentiels/explications-controle-balance-togo.json`, `explications-controle-balance@0`, 2026-12-19)

Une entrée par code de contrôle (`pourquoi`, `constat` à variables, `consequence`, `action`, et `sens` — propre à chaque contrôle, car `balance-service` définit le signe de son écart contrôle par contrôle : débit moins crédit, balance moins base fiscale…), la table des **gravités**
(déduite du couple `(résultat, sévérité)` servi : `ECHEC`+`BLOQUANT` ⇒ `ELEVEE` ; `ECHEC`+`AVERTISSEMENT` ⇒ `MOYENNE` ;
`NON_APPLICABLE` ⇒ `INFORMATION`), les phrases par **motif** de non-application, la phrase par statut de preuve, la phrase
par contrôle laissé à `bilan-service` (`aVerifierEnAval`) et les motifs sans explication. **Aucun chiffre** dans le fichier :
un nombre vient de l'entrée (`ecart`, `nbComptes`, `comptes`).

## Ce qui doit être vrai à la fin

1. **Chaque explication est reliée à son contrôle et à sa source** : un constat porte le code, le libellé, le résultat et la
   sévérité tels que servis, et `source` (service, objet, code) ; la proposition a une source par constat ; sans constat,
   pas de proposition.
2. **Gravité correcte, jamais jugée par l'IA** : la gravité se déduit **uniquement** du couple `(résultat, sévérité)` servi,
   par la table du fichier ; `ECHEC` d'un contrôle `BLOQUANT` ⇒ `ELEVEE`, d'un `AVERTISSEMENT` ⇒ `MOYENNE`, `NON_APPLICABLE` ⇒
   `INFORMATION` ; un contrôle `OK` n'a pas de constat ; un couple hors table est refusé (jamais deviné).
3. **Jamais bloquant** : `effets: []`, `NON_ENGAGEANT`, `portee: "INFORMATION"` ; aucune sévérité n'est modifiée ; le seul
   « blocage » dit est celui que `balance-service` applique déjà (`empecheLeDepot`) ; aucun écrit, aucun client réseau, Kafka
   ni base dans le module.
4. **Rien sans donnée** : un nombre n'est rendu que s'il vient de l'entrée ; un modèle de `constat` dont une variable n'est pas
   servie n'est pas rendu ; un code de contrôle inconnu du fichier n'est pas expliqué (`nonExpliques`, `CODE_INCONNU`), jamais
   inventé ; un motif de non-application inconnu reçoit la phrase générique avec le motif recopié.
5. **Aucun nombre inventé (AD-26)** : l'écart est recopié (valeur absolue, le sens dit par un mot : « le débit dépasse le crédit »),
   le nombre de comptes et les comptes sont ceux de l'entrée ; **aucun calcul** de balance n'est refait.
6. **Entrée fermée** : toute clé hors liste (au rapport, à la balance, à un contrôle, à `statutPreuve`) ⇒ `ENTREE_HORS_LISTE` ;
   un code, une sévérité ou un résultat hors liste ⇒ `RAPPORT_ILLISIBLE` ; des totaux qui se contredisent ⇒ `RAPPORT_INCOHERENT` ;
   tout `OK` ⇒ `AUCUN_ECART` ; aucun contrôle ⇒ `AUCUN_CONTROLE` : un état nommé, jamais une explication par défaut.
7. **Fichier épinglé, échec fermé** : copie à l'octet, empreinte vérifiée au démarrage (`REFERENTIEL_ALTERE`) ; un fichier dont
   un texte contient un chiffre, une variable inconnue, ou qui n'a pas les onze codes, est refusé au chargement.
8. **Isolation par organisation** : la proposition est rendue et lue dans l'organisation de l'appelant (port, 1246) ; le module
   ne garde aucun état entre deux appels.
9. **Déterminisme** : mêmes entrées ⇒ mêmes phrases, même ordre ; aucune horloge.

## Décisions retenues par défaut (contestables)

- **D-1251-1** — **Module propre, fiche fabriquée** : `src/modules/ia/controle-balance/` (règles pures, service, fiche, module) ;
  `ficheControleDeBalance(service)` rend la fiche que 1248 inscrira. `capacites/**`, `capacitesServies` et les packs ne sont pas
  touchés ; `ia.module.ts` ne reçoit que l'import du module (une ligne, ⚠ Commun : même ligne que les PR #13 et #19).
- **D-1251-2** — **Les explications sont un fichier daté** (`referentiels/explications-controle-balance-togo.json` de
  `prospera-stories`, amorce « à relire par un expert-comptable »), copié à l'octet dans `src/vendor/controle-balance/` avec
  `ORIGINE.json`. Ni phrase, ni code de contrôle, ni gravité dans le code.
- **D-1251-3** — **Identité `balance/controle-explique@1`**, famille `controle-coherence` (FR-101 : « signale, avec gravité et
  action »), module consommateur `balance` (déjà au pack cabinet) ; à confirmer par B à l'inscription.
- **D-1251-4** — **L'IA ne refait aucun contrôle** : les chiffres sont des données de l'appelant (la passerelle de l'écran lit le
  rapport de `balance-service` et le met dans la demande), la règle est pure et synchrone (AD-26) ; aucune lecture de
  `balance-service` depuis ce service.
- **D-1251-5** — **La gravité est celle du contrôle, pas un nouveau jugement** : elle reprend la sévérité servie ; l'IA n'ajoute
  ni ne retire de gravité selon l'écart (un grand écart n'est pas « plus grave » : le montant est dit, le cabinet juge).
- **D-1251-6** — **Un contrôle `OK` n'est pas expliqué**, seulement compté et listé (`conformes[]`) ; `NON_APPLICABLE` l'est
  (gravité `INFORMATION`) car « pas vérifiable » est une information utile au cabinet (motif nommé, action dite).
- **D-1251-7** — **Le statut de preuve n'est pas un contrôle de plus** : `STATUT_PREUVE_PERIME` est expliqué comme les autres ;
  le statut lui-même (justifiée, partiellement ou majoritairement estimée) est repris dans `preuve` avec sa phrase, sans être
  rangé en constat (balance-service ne le sert pas en échec : une balance estimée reste livrable).
- **D-1251-8** — **Entrée fermée mais lisible** : seules les clés du rapport servi sont admises ; les totaux servis, s'ils sont là,
  sont vérifiés contre les contrôles (`RAPPORT_INCOHERENT`) pour qu'une demande mal construite ne reçoive pas une explication
  qui contredit le rapport.
- **D-1251-9** — **Rien à expliquer = `rienAProposer`** (1248, D-1248-6) : `AUCUN_ECART` n'est pas une erreur ni une proposition
  vide ; l'écran dit « tous les contrôles sont conformes ».
- **D-1251-10** — **Pas de route** : l'écran passe par le port, comme toute capacité.
- **D-1251-11** — **Pas de modèle de langage** : aucune rédaction par modèle ; une rédaction plus fluide viendra avec 1272, sous la
  même forme `contenu.redaction`, si le PO la veut (Q-PO-1251-3).

## Questions au PO (avec leur défaut)

- **Q-PO-1251-1** — Qui relit les explications (pourquoi, conséquence, action) avant qu'un cabinet les montre ? **Défaut** : un
  expert-comptable ; le fichier reste une amorce et sa version est dite dans chaque explication.
- **Q-PO-1251-2** — La gravité d'un écart doit-elle dépendre de son montant (seuil de matérialité) ? **Défaut** : non (D-1251-5) ;
  la gravité est celle de `balance-service`, le montant est dit.
- **Q-PO-1251-3** — Une phrase de synthèse rédigée par le modèle (même forme `redaction`) pour le dirigeant ? **Défaut** : non ;
  cabinet seulement, sans modèle.
- **Q-PO-1251-4** — Faut-il, un jour, un lien « proposer une correction » (ex. rattacher un compte hors plan, 1250) ? **Défaut** :
  non ; l'action est un texte, aucune écriture ; le rattachement reste à 1250 sur demande du cabinet.

## Demandes

- **→ B (1248)** : après la fusion de 1251, ajouter à `packs/cabinet.pack.json` la ligne `{ "capacite": "balance/controle-explique@1",
  "module": "balance", "statut": "EN_SERVICE", "libelle": "Contrôle de balance expliqué", "depuis": "<date de fusion>" }` et inscrire
  `ficheControleDeBalance(service)` au catalogue ; le service s'obtient par injection (`ServiceControleBalance`,
  `ModuleControleBalance`). **Clause C11** du manifeste du module `balance` : à ajouter par le groupe qui le tient (C).
- **→ A (FE-181)** : voir « Pour A ».
- **→ C** : aucune route nouvelle ; l'appelant lit `GET …/balances/{id}/controles` et met le rapport dans `donnees.rapport`.

## Rempart

Aucun rempart du cabinet n'est fermé par cette story seule : elle rend le contrôle de balance lisible et actionnable ; la
validation et le dépôt restent à `balance-service`.

## Hors périmètre

L'écran (FE-181, A) ; le calcul des contrôles et leur sévérité (`balance-service`) ; la lecture du rapport (l'appelant) ; la
correction d'une balance ou d'un compte (1250, le cabinet) ; les contrôles de `bilan-service` (TFT, notes) ; un seuil de
matérialité ; la rédaction par modèle (1272) ; tout blocage, refus ou écriture.

## Fusion après 1248

La PR de code est sur `dev`, en `code`, **non fusionnée** : à rebaser sur `dev` après 1248 (garde `IA_NOT_ENTITLED`). Le module est
inerte tant que le catalogue ne l'inscrit pas. `ia.module.ts` reçoit `imports: [ModuleControleBalance]` : conflit trivial possible
avec les PR #13 (1254) et #19 (1273), même ligne.

## Livraison (poste 2, 19/12)

- **PR** : prospera-ia-service **#20** (`MNV-1251`, tête `1945bf4`, base `dev`, **non fusionnée**, à fusionner après 1248). Fiche, fichier d'explications et annonce : stories #1597, #1599, #1600.
- **Prouvé sans Docker** : eslint 0, tsc 0, build (fichier dans `dist/vendor/`), jest complet 23 suites passées / 2 sautées, 430 verts / 74 sautés (dont 49 de 1251), balayage 52/52 ; **mutations 47/47 tuées** sur l'assertion (gravité sans la sévérité ou selon le montant, tri, contrôle conforme non listé, écart signé, sens inversé, variable non servie rendue, nombre de comptes plafonné, code inconnu tu, totaux (bloquants, avertissements, prêt pour dépôt) et entrées fermées (demande, rapport, balance, contrôle) non vérifiés, sévérité hors liste admise, motif inconnu deviné, `empecheLeDepot` d'un contrôle non applicable, phrase de preuve, confiance, source, portée, fiche engageante ou à effet, empreinte, chiffre ou variable inconnue dans le fichier, couple de gravité manquant) ; la capacité passe par le port (proposition conforme au contrat, `RIEN_A_PROPOSER` avec motif, champ non déclaré refusé, isolation par organisation).
- **Reste à prouver sur le poste 1** : `docker compose up` (câblage de `ModuleControleBalance`), `test/mongo`, `test/pile`, suites Kafka (Node 24), lecture d'un vrai rapport `GET …/balances/{id}/controles` (champs `integrite`, `coherence`, `statutPreuve.controle`), inscription de `ficheControleDeBalance(service)` et ligne `balance/controle-explique@1` (module `balance`) au pack cabinet après 1248, clause C11 du manifeste `balance` (C), rebase sur `dev` (conflit trivial possible sur `ia.module.ts`).
- **Écarts** : le fichier est une amorce (Q-PO-1251-1) ; seul le sens de l'écart est dit, jamais son importance (Q-PO-1251-2) ; le statut de preuve est repris à part, pas rangé en constat (D-1251-7) ; deux ajouts au fichier avant le code (sens propre à chaque contrôle, #1599 ; motif `AUCUN_CODE_CONNU`, #1600).
- **→ A (FE-181)** : lire `contenu.constats[]` (`gravite`, `graviteLibelle`, `pourquoi`, `constat`, `action`, `source`, `empecheLeDepot`), `contenu.synthese`, `contenu.preuve`, `contenu.conformes[]` ; pour `RIEN_A_PROPOSER`, son `motif` (`AUCUN_ECART` : « tous les contrôles sont conformes ») ; types générés depuis l'OpenAPI du port.

## Intégration par le poste 1 (2026-12-21)

- **PR** : ia-service #31 (dev `16730b5`), qui remplace la PR #20 du poste 2 (rebasée, commit d'origine gardé).
- **Inscription** : `balance/controle-explique@1` au montage et au pack cabinet, module `balance`, **`BIENTOT` jusqu'à la clause C11** de ce module ; portée `DOSSIER` (contrats-ia-v7).
- Le contrat d'entrée est celui du rapport réel de `balance-service` (relu sur `origin/dev` : 11 codes de contrôle et champs identiques) ; l'appel de bout en bout vient avec la clause C11.
- **Preuves** (sans CI GitHub ; une seule passe pour toute la pile, sommet `3f30cd8`) : étage `verification` vert (779 réussis, 76 sautés), contrat HTTP 30/30 contre les deux profils, MongoDB et décision Kafka de bout en bout 74 réussis (0 échec) ; ia-service #35 (dev `204646f`) passe aussi `PILE_KAFKA` à l'étape du contrat dans `ci.yml`.

## Correction du 2026-12-29 (trouvée par A en écrivant FE-182)

- **Montants cent fois trop grands.** `bilan-service` et `balance-service` servent des unités mineures avec un `exposant`
  (2 pour le franc CFA de Prospera, STORY-489) ; la capacité les écrivait comme des francs. Rien n'était livré à un client.
- `exposant` (entier de 0 à 6) est désormais **obligatoire** : au premier niveau de `donnees`. Absent ou illisible, aucune explication (`RAPPORT_ILLISIBLE`). Les phrases disent la valeur
  réelle ; les montants du contenu restent en unités mineures, à côté de l'`exposant` rendu.
- Le `detail` d'un contrôle est une phrase écrite par `balance-service`, recopiée : ses montants bruts sont à corriger là-bas.
