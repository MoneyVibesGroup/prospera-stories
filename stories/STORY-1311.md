# STORY-1311 : l'amendement `2026.3` de la table — l'accord rangé repris après le rejet d'un ordre, sans nouvelle offre (14b) ; la quittance d'un ordre électronique séparée de sa libération, dans les deux sens

Status: in-progress — fiche écrite le 2026-12-23 **avant le code** ; codée **sans Docker** sur le poste 1 (ordre de l'utilisateur du 22/12), à intégrer sous Docker.

**Complexité :** moyenne (une ligne de plus dans une donnée versionnée, mais elle ouvre une seconde porte vers l'ordre de règlement : elle doit garder toutes les gardes de la première, ne jamais ordonner au-delà du validé, et laisser intacts les dossiers ouverts sous `2026.2`)

**Épic :** EPIC-210 (payer : de l'ordre de règlement à la remise) — **Dépôt :** `prospera-sinistres-service` (module `sinistres` : `machine/` — `table-des-transitions-2026.3.json` neuf —, `partie/` — `separation-2026.2.json` neuf —, `reglement/`, `delegation/`, `echeances/`, `dossiers/`).
**Lot :** assurance, groupe C, poste 1, stories backend codées sans Docker l'une après l'autre. Story **neuve**, née des arbitrages de Fable du 22/12 (Q-PO-1296-4) et du 23/12 (Q-PO-1297-3). PR empilée sur la pile #34 → #41 (base `MNV-1297`) ; 1298 s'empilera sur elle.
**Dépend de :** 1296 (l'ordre, le rejet 19, `ACCORD_ENREGISTRE` et `MONTANT_VALIDE` calculés), 1297 (la quittance, sa signature, la libération d'un ordre électronique après la signature), 1295 (l'accord rangé sur l'offre), 1291 (le registre des décisions et la décision en cours), 1003 (la séparation des tâches), 992 (la règle du versionnement de la table).
**Ancrage :** FR-99 (« l'accord de l'assuré n'est pas perdu : un montant validé inférieur au montant accepté reste valable sans nouvelle offre ; la transition 10 est alors dispensée de l'envoi »), FR-90, FR-91, FR-92 ; FR-96, FR-7 ligne 15 (émettre le règlement et faire signer la quittance), D-1296-8 ; spine AD-4 (la table est une donnée versionnée, un dossier garde la version de son ouverture), AD-7.
**Arbitrages appliqués :** **Q-PO-1296-4, changé par Fable le 22/12** (la reprise sans nouvelle offre) ; **Q-PO-1297-3, complétée par Fable le 23/12** (la séparation de la quittance d'un ordre électronique).
**Hors 1311 :** les espèces, LBC/FT, 72 heures, export (1298) ; la clôture (1299) ; la dénonciation (42) ; les dossiers déjà ouverts sous `2026.1` ou `2026.2` (ils gardent leur table) ; les écrans.

---

## Pourquoi

Quand la comptabilité rejette un ordre (19), le dossier repasse `EN_VALIDATION`. La table `2026.2` n'a aucune ligne `EN_VALIDATION → ORDRE_EMIS` : pour payer, il faut revalider (10a), renvoyer une offre (10b), refaire signer l'assuré, puis la 14. Le PRD (FR-99) dit l'inverse : l'accord rangé reste valable tant que le nouveau montant validé ne dépasse pas l'accepté. Fable a tranché pour le PRD (Q-PO-1296-4). Par ailleurs, 1297 sépare la signature de la quittance de l'émission du **chèque**, mais un ordre électronique n'a pas de chèque : la personne qui marque la quittance signée peut aussi poser la marque « libéré », donc faire partir l'argent seule. Fable a complété Q-PO-1297-3 : la séparation vaut dans les deux sens, sur le même règlement.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | ⛔ **La table `2026.3`** est un fichier neuf, copie de `2026.2` plus **une ligne `14b`** : `EN_VALIDATION → ORDRE_EMIS`, « Reprendre l'accord enregistré et créer le nouvel ordre (après un rejet, sans nouvelle offre) », `ACC`, conditions `VALIDATION_ACQUISE`, `ACCORD_ENREGISTRE`, `MONTANT_VALIDE`, `SEPARATION_DES_TACHES`, `AUCUN_SIGNAL_BLOQUANT`, motif non. La 14 s'écrit sur deux lignes comme la 10 : 42 transitions, 44 lignes. Tout nouveau dossier s'ouvre sous `2026.3` ; `2026.1` et `2026.2` restent connues, inchangées (empreintes des deux fichiers testées) | test de la table ; test de l'amendement (seule différence : la ligne 14b) |
| AC-2 | ⛔ **Un dossier garde sa table** : sous `2026.2`, la 14b est inconnue (`TRANSITION_INCONNUE`), et la reprise passe par 10a → 10b → accord → 14 | test de service |
| AC-3 | ⛔ **L'accord repris** (`ACCORD_ENREGISTRE` calculé à la 14b) : la dernière offre `ACCEPTEE`, son accord complet, l'empreinte signée égale à celle de l'offre, **au moins un de ses ordres annulé par un rejet** (`REJET_COMPTABLE`), une décision en cours, et un **nouveau validé au plus égal à l'accepté**. Sinon, refus `ACCORD_ENREGISTRE` avec sa raison : `AUCUNE_OFFRE_ACCEPTEE`, `ACCORD_A_DOUBLER`, `OFFRE_SIGNEE_DIFFERENTE`, `AUCUN_ORDRE_REJETE`, `NOUVELLE_OFFRE_REQUISE` (validé > accepté : la 10b est exigée) | tests purs et de service, mutation |
| AC-4 | ⛔ **Le montant du nouvel ordre** : à ordonner = min(nouveau validé, accepté) − les ordres non annulés de la même offre ; la somme des lignes lui est égale au franc près (`MONTANT_ACCEPTE`, `montantAOrdonner` dans le refus) ; `MONTANT_VALIDE` : à ordonner ≥ 1 et le cumul d'indemnité non annulé plus l'ordre ne dépasse pas le **nouveau** validé. Validé < accepté : l'écart reste dans le reste à payer (Q-PO-1311-1) | tests purs, mutation |
| AC-5 | ⛔ **Le nouvel ordre** a une nouvelle identité (rang suivant : `REG-…-RR`, jamais celle de l'ordre rejeté), une nouvelle empreinte et une quittance neuve. Sa nature et `valideePar` viennent de la **nouvelle** décision. Il garde `eligibleLe` de l'accord (le délai de dénonciation ne se rouvre pas). Il se libère selon les gardes de 1296 et 1297 et porte `reprise { decisionRang, montantValide, ordresRejetes[] }` hors empreinte. Le fait `sinistres.reglement.ordonne@1` est inchangé | tests purs et de service |
| AC-6 | ⛔ **La séparation à la 14b** : l'acte est `ENREGISTRER_ACCORD` (paramètre de séparation `2026.2`, `14b` ajoutée ; `2026.1` intacte). Celui qui a instruit, évalué ou validé, y compris la nouvelle validation, ne crée pas l'ordre | tests de la machine générés ; test de service |
| AC-7 | **Les décisions** : la 14b **engage** la décision en cours et rend **sans effet** la décision engagée d'avant pour cette offre (`REPRISE_APRES_REJET`) ; le cumul anti-fractionnement ne compte plus que la nouvelle | tests purs |
| AC-8 | **Échéances et vue** : la 14b ne produit aucun événement d'échéance (l'accord n'est pas réenregistré) ; `reglements.montants.valide` montre le validé de la reprise | tests purs et de service |
| AC-9 | ⛔ **Q-PO-1297-3 complétée** : pour un ordre `VIREMENT`, `PI_SPI` ou `MOBILE_MONEY`, celui qui a marqué la quittance `SIGNEE` ne libère pas cet ordre ; celui qui l'a libéré ne marque pas sa quittance `SIGNEE` (`SEPARATION_DES_TACHES`, cumul 15, sur le règlement). Un ordre `CHEQUE` garde la règle de 1297 (l'émetteur du chèque ne fait pas signer) | tests purs et de service, mutation |

## Décisions retenues par défaut (contestables)

- **D-1311-1 — Un fichier neuf, une version neuve** : comme `2026.1 → 2026.2` (STORY-992, D-992-4), `table-des-transitions-2026.3.json` s'ajoute à `TABLES` et `VERSION_COURANTE` passe à `2026.3`. Les fichiers `2026.1` et `2026.2` ne changent pas d'un octet, et leurs empreintes sont testées. Un dossier ouvert sous `2026.2` y reste (AD-4).
- **D-1311-2 — La ligne s'appelle `14b`** : c'est la 14 depuis un autre départ, écrite sur une seconde ligne comme la 10 (10a, 10b). Le circuit garde ses 42 transitions, sur 44 lignes.
- **D-1311-3 — Les gardes de la 14 en plus des trois de Fable** : `SEPARATION_DES_TACHES` et `AUCUN_SIGNAL_BLOQUANT` s'ajoutent à `VALIDATION_ACQUISE`, `ACCORD_ENREGISTRE` et `MONTANT_VALIDE`. La seconde porte vers l'ordre ne doit pas être plus large que la première (Q-PO-1311-2).
- **D-1311-4 — L'accord repris se juge sur l'offre et sur le rejet** (`accordAReprendre`, pur) : sans ordre rejeté de cette offre, la 14b n'a pas lieu d'être (`AUCUN_ORDRE_REJETE`). Un validé au-dessus de l'accepté exige une nouvelle offre (`NOUVELLE_OFFRE_REQUISE`), donc la 10b.
- **D-1311-5 — Le montant à ordonner** est min(validé, accepté) moins les ordres encore vivants de l'offre. Un accord réparti entre trois bénéficiaires dont un seul ordre est rejeté se reprend pour la part rejetée. Validé < accepté : l'ordre porte le validé, et l'écart reste dans le reste à payer (ligne 5 de la table de vérité : `ORDRE_EMIS`, « reste à ordonner »). L'accord signé n'est jamais réduit sans décision (Q-PO-1311-1).
- **D-1311-6 — `reprise` est rangée sur l'ordre, hors empreinte** (D-1296-4 inchangée) et hors fait publié : `paiement` voit un ordre comme un autre.
- **D-1311-7 — Les décisions** : la 14b engage la décision en cours et rend sans effet l'ancienne décision engagée de l'offre (`REPRISE_APRES_REJET`). À la revalidation (10a) qui précède, l'ancienne décision compte encore dans le cumul. Le niveau de délégation est donc au plus haut (prudent), voir Q-PO-1311-3.
- **D-1311-8 — Le paramètre de séparation `2026.2`** : copie de `2026.1` plus `14b → ENREGISTRER_ACCORD`. Sans lui, l'auteur de la 14b ne serait partie à rien.
- **D-1311-9 — La quittance électronique séparée de la libération, dans les deux sens** (Q-PO-1297-3 complétée par Fable). L'« émetteur » d'un ordre électronique est celui qui pose la marque « libéré ». Le refus `SEPARATION_DES_TACHES` (cumul 15) se juge sur le règlement : la quittance en cours signée par l'acteur bloque sa libération, et la dernière libération posée par l'acteur bloque sa signature. Un chèque garde la règle de 1297. Éditer la quittance n'est pas la marquer signée : non concerné (Q-PO-1311-4).

## Questions au PO (défaut appliqué)

- **Q-PO-1311-1 — Le montant du nouvel ordre quand le validé est inférieur à l'accepté** (laissé ouvert par Fable ; il heurte `MONTANT_ACCEPTE`). Défaut appliqué : l'ordre porte le validé, moins les ordres vivants de l'offre. L'écart reste dans le reste à payer : le dossier reste `ORDRE_EMIS` (« reste à ordonner ») et ne passe pas `REGLE` sans une décision. Autres voies : effacer l'écart, ce qui réduit l'accord signé sans l'assuré ; ou exiger une nouvelle offre, ce qui contredit Fable.
- **Q-PO-1311-2 — La 14b porte-t-elle aussi `SEPARATION_DES_TACHES` et `AUCUN_SIGNAL_BLOQUANT` ?** Défaut appliqué : oui (D-1311-3).
- **Q-PO-1311-3 — La revalidation après un rejet compte-t-elle l'ancienne décision engagée dans le cumul de délégation ?** Défaut appliqué : oui jusqu'à la 14b, qui la rend sans effet (D-1311-7). Le niveau exigé est donc au plus haut.
- **Q-PO-1311-4 — La séparation de la quittance électronique : la dernière libération posée, ou toute libération passée ?** Défaut appliqué : la dernière posée (seule gardée sur l'ordre) et la quittance en cours ; l'édition n'est pas concernée.
- **Q-PO-1311-5 — Les dossiers ouverts sous `2026.2` passent-ils à `2026.3` ?** Défaut appliqué : non, ils gardent leur table (AD-4, D-992-4).

## Contrat

**Transition neuve (route unique, même champ).** `14b` : `{ transition: '14b', roleExerce: 'ACC', versionLue, cleIdempotence, ordre?: { moyen?, lignes? } }` (le champ `ordre` de la 14). Un écran lit `transitionsPossibles` : la 14b y apparaît pour `ACC` en `EN_VALIDATION` sous `2026.3`.
**Refus neufs (raisons de `ACCORD_ENREGISTRE`).** `AUCUN_ORDRE_REJETE`, `NOUVELLE_OFFRE_REQUISE` ; `MONTANT_ACCEPTE` gagne `montantAOrdonner`. **Séparation :** `POST …/reglements/{ordreId}/liberation` et `POST …/quittance` (geste `SIGNER`) gagnent le refus `SEPARATION_DES_TACHES` (cumul 15) sur un ordre électronique.
**Lecture.** `reglements.ordres[].reprise?` ; `reglements.montants.valide` = le validé de la reprise s'il y en a une.
**Données.** Table `machine/table-des-transitions-2026.3.json`, paramètre `partie/separation-2026.2.json` (empreintes testées) ; sur l'ordre (Mixed, ajout seul, hors empreinte) : `reprise?` ; registre des décisions : raison `REPRISE_APRES_REJET`. **Faits :** inchangés. **Manifeste :** inchangé.

## Plan de preuves (sans Docker)

`npm ci` ; tests de la table (`2026.3` courante, amendement = la seule ligne 14b, empreintes des trois versions) ; machine (tests générés de `2026.3`, 44 lignes) ; tests purs de `reglement/ordre.ts` (accord repris et ses raisons, montant à ordonner, validé < accepté, accord réparti, identité suivante, `reprise`), de `quittance.ts` (signature refusée au libérateur) et de `decisions.ts` (14b) ; tests de service (19 → 10a → 14b → ordre neuf, refus sous `2026.2`, `NOUVELLE_OFFRE_REQUISE`, séparation à la libération et à la signature) ; suite `src/modules/sinistres` puis suite complète une fois ; lint et prettier des fichiers touchés, `tsc --noEmit`, `npm run build` ; **mutation de chaque règle neuve**.
