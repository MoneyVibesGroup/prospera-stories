# STORY-1254 : Le bilan en langage clair, sourcé — chaque phrase reliée à son poste, son montant, son état, son exercice

Status: done (2026-12-21, ia-service #30, dev `f47296f`) — **poste 2** (règle §1.11) ; lot 9 de B, n° 11 (`coordination/PLAN-LOT-9-2026-12-08.md`
§4.2, ligne 11). Sera marquée `code` (PR non fusionnée, base `dev`) et intégrée par le poste 1 **après 1248**.

**Épic :** EPIC-251 (« prévoir, rédiger, expliquer » : règles N0 des capacités du cabinet) · FR-107 (l'IA ne calcule aucun
chiffre officiel), FR-112, FR-120 · rempart **P3** (le dossier signé : « le bilan en langage clair » accompagne le dossier
pour la banque, plan §2.3) · spines AD-14, AD-15 de l'assistant, AD-24, AD-25, AD-26 de l'IA commune.
**Dépôt :** `prospera-ia-service` (module propre `src/modules/ia/bilan-clair/`, copie épinglée dans `src/vendor/bilan-clair/`).
**Points :** 5 · **Dépend de :** STORY-1246, 1247, 1268 (fusionnées). **Attendue par :** FE-182 (A, onglet « Bilan en langage
clair », paquets 1 et 2) ; STORY-1241 (le dossier pour la banque, bilan PR #226) pourra y joindre le texte plus tard.
**Sources :** plan du lot 9 §2.1 ligne 11, §2.3 P3, §4.2 ligne 11, §4.4 (« en règles N0 et en gabarits (1250 → 1254) ») ;
`frontend-stories/FE-182.md` (« cinq à huit phrases pour le dirigeant, chacune avec sa ligne de la liasse », « sur une liasse
validée seulement », repli « Rédigé sans modèle de langage », « Relire et viser ») ; fiches 1246, 1247, 1268 (mention de
rédaction, `origine`, `versionLangage`), 1248 (code relu sur `origin/MNV-1248`, non modifié) ; patron 1276 / 1277 ; routes de
`bilan-service` relues sur `origin/dev` (jeu d'états, `…/versions/{n}/contenu`, `…/bilan/analyse`).

---

## Pourquoi

Un dirigeant lit mal un bilan ; un banquier n'a pas le temps de le lire. Pour le dossier signé, l'IA écrit **cinq à six
phrases claires** — ce que disent les ventes, le résultat, la marge, la trésorerie, le délai des clients, l'endettement, et
comment cela a évolué depuis l'an dernier — **chacune reliée à ce qui la prouve** : le poste de la liasse (état, code,
libellé), l'exercice, le montant, la version figée du jeu d'états. Règles N0 et gabarits, **aucun modèle de langage**. Elle
**propose** un texte ; le cabinet le relit et le vise ; rien n'est envoyé ni remis au dirigeant par ce service.

## Ce qui existait déjà (relu avant la fiche)

- `bilan-service` sert la liasse figée : `GET …/bilan/etats/{id}/versions/{n}/contenu` → `etats` (`etat` → code de poste →
  montants : `netN`/`netN1` à l'actif, `montantN`/`montantN1` au passif et au compte de résultat), des montants **recopiés,
  jamais dérivés** (STORY-556) ; `GET …/bilan/analyse` → `indicateurs[]` (19 codes : `MARGE_NETTE`, `DSO`, `ENDETTEMENT`, …)
  avec `n` / `n1` (`valeur`, `verdict` parmi `TRES_BON`, `BON`, `ACCEPTABLE`, `RISQUE`, `motifVerdict`), `unite`, `postes`
  (composition) et `referentiel` : **le verdict ne vient que d'un seuil déclaré par le paquet** (STORY-553, jamais d'une
  constante de code).
- Une liasse **validée** est celle d'un jeu d'états au statut validé (`POST …/etats/{id}/valider`) : sa version figée est
  citable.
- 1246/1247 : une proposition `ANALYSE` sans source devient `NON_SOURCEE` (le port le fait) ; AD-26 : un nombre rendu se
  retrouve dans les entrées ou dans le calcul déterministe de la règle. 1268 : `contenu.redaction` (`redaction.schema.json`
  @1) porte `mode: GABARIT`, la mention « Rédigé sans modèle de langage : version simplifiée » et `motifRepli`.
- 1276 / 1277 : le patron **règle pure + service + fiche fabriquée + référentiel daté épinglé** (échec fermé).
- 1248 (non fusionnée) : le catalogue et `packs/cabinet.pack.json` ; les lignes `EN_SERVICE` d'un pack sont déclarées par la
  clause C11 du manifeste du module consommateur.

## Contrat annoncé avant le code (« ⚠ Contrats » du journal de B, 17/12)

**Aucun contrat de plateforme, aucune route, aucun fait Kafka, aucun manifeste, aucun code neuf** (`codes-ia.json` reste v4,
`contrats-ia-v4`). La capacité est **`bilan/langage-clair@1`** (famille `explication`, origine `REGLE`, niveau `ANALYSE`,
maturité `N0`, `NON_ENGAGEANT`, `effets: []`, droit `ia:capacite:consulter`). Elle passe par le **port unique** quand 1248
l'inscrira ; rien n'est servi avant (`capacitesServies` non touché).

- **Entrée** (`donnees`, champs déclarés : `liasse`, `etats`, `indicateurs`) :
  - `liasse` : `{ jeuEtatsId, version, exercice, exposant, exerciceN1?, referentiel` (`SYSCOHADA`)`, devise` (`XOF`)`, statut` (`VALIDEE` seul
    ouvre le texte)`, valideePar?, valideeLe? }` — ce que le jeu d'états et sa version figée disent d'eux-mêmes.
  - `etats` : `contenu.etats` de la liasse figée, tel que `bilan-service` le sert (`{ COMPTE_RESULTAT: { XB: { montantN, montantN1 } },
    BILAN_PASSIF: { CJ: … }, BILAN: { BT: { valeurN, valeurN1 } } }`). Seuls les postes que le gabarit nomme sont lus.
  - `indicateurs[]` (≤ 19) : les indicateurs de `…/bilan/analyse`, tels que servis (`code`, `unite`, `n`, `n1`, `referentiel`).
- **Sortie** (`contenu`) : `gabarit` (`bilan-clair@1`), `versionGabarit`, `statutGabarit` (« AMORCE »), `avertissement`, `liasse`
  (reprise des champs lus), `phrases[]` `{ rang, code, variante, texte, chiffres[] (`{ valeur, nature: RECOPIE | EVOLUTION_ARRONDIE,
  source }`), sources[] (`{ ref, type: poste | indicateur, etat?, poste?, libelle, exercice, montant | valeur, verdict? }`) }`, `texte`
  (les phrases à la suite), **`redaction`** (`{ texte, mode: GABARIT, versionGabarit, mention: « Rédigé sans modèle de langage :
  version simplifiée », motifRepli: PASSERELLE_INACTIVE }`, conforme à `redaction.schema.json`), `omises[]` (`{ code, raison }` :
  `POSTE_ABSENT`, `INDICATEUR_ABSENT`, `VALEUR_INDETERMINEE`, `UNITE_INATTENDUE`, `VARIANTE_ABSENTE`, `CHIFFRE_NON_SOURCE`),
  `indisponibles[]` (`{ code, raison }` : `LIASSE_NON_VALIDEE`, `REFERENTIEL_NON_COUVERT`, `DEVISE_NON_COUVERTE`, `LIASSE_ILLISIBLE`),
  `sourcage` (`SOURCEE` | `NON_SOURCEE`), `statutTexte: "PROPOSE"`. `explication.regleAppliquee` = « Règle » + code `bilan-clair` ;
  `sources[]` de la proposition = `{ type: "etat-financier" | "indicateur-bilan", ref, extrait }` (un par poste ou indicateur cité).
- **Pour A (FE-182)** : afficher `phrases[]` avec, sous chacune, ses `sources` (« Compte de résultat 2025, chiffre d'affaires (XB) ») ;
  afficher `contenu.redaction.mention` près du texte (toujours là aujourd'hui, la rédaction par modèle viendra avec 1272, même
  forme) ; « IA » seulement si `origine: LANGAGE` (jamais ici) ; `LIASSE_NON_VALIDEE` ⇒ la variante « liasse non validée » ;
  « Relire et viser » reste un geste de l'écran (rien n'est envoyé par ce service).

## Ce qui doit être vrai à la fin

1. **Aucune phrase sans source** : une phrase n'est produite que si chaque nombre qu'elle contient se retrouve, tel quel, dans une
   de ses sources ; une phrase dont un nombre n'est pas sourcé est écartée (`CHIFFRE_NON_SOURCE`), jamais rendue. Sans aucune
   phrase, la proposition n'a pas de source et le port la refuse (`NON_SOURCEE`).
2. **Montant recopié, pas recalculé** : tout montant d'une phrase est la valeur du poste, recopiée (valeur absolue pour un résultat
   dont le signe est dit par le mot : gagné / perdu) ; seule **l'évolution N / N-1 en pour cent** est calculée, en entiers, arrondie
   à l'entier, et dite `EVOLUTION_ARRONDIE` avec ses deux opérandes ; elle n'existe que si N-1 est strictement positif.
3. **Aucun verdict inventé** : le seul jugement d'une phrase est celui que `bilan-service` a rendu pour l'indicateur (`verdict`), dit
   avec le mot de la table du gabarit ; sans verdict servi, aucune appréciation ; aucun conseil.
4. **Évolution juste** : hausse, baisse ou stable (seuil du fichier) d'après les deux montants ; N-1 absent ou nul ⇒ phrase sans
   comparaison, jamais une évolution fabriquée.
5. **Liasse validée seulement** : `statut ≠ VALIDEE` ⇒ aucune phrase (`LIASSE_NON_VALIDEE`) ; un référentiel ou une devise que le
   fichier ne couvre pas ⇒ aucune phrase (`REFERENTIEL_NON_COUVERT`, `DEVISE_NON_COUVERTE`) ; inconnu n'est pas faux.
6. **Mention de rédaction** : `contenu.redaction` conforme au schéma, `mode: GABARIT`, mention présente ; `origine: REGLE`, `versionLangage: null`.
7. **Rien n'est envoyé** : `effets: []`, aucun client HTTP, Kafka ni dépôt dans le module ; le texte est une proposition que le
   cabinet accepte, modifie ou rejette ; la remise au dirigeant et le dossier pour la banque sont des gestes hors de ce service.
8. **Gabarits au fichier** : aucune phrase, aucun mot de verdict, aucun poste n'est écrit dans le code ; un gabarit qui contient un
   chiffre, une variable inconnue ou un poste absent de sa table est refusé au chargement (`REFERENTIEL_ALTERE`, échec fermé).

## Décisions retenues par défaut (contestables)

- **D-1254-1** — **Module propre, fiche fabriquée** : `src/modules/ia/bilan-clair/` (règles pures, service, fiche, module) ;
  `ficheBilanEnLangageClair()` rend la fiche que 1248 inscrira. `capacites/**`, `capacitesServies`, les modules `ancrage`,
  `controle-fiscal`, `optimisation-fiscale` et les packs ne sont pas touchés ; `ia.module.ts` ne reçoit que l'import du module.
- **D-1254-2** — **Les gabarits sont un fichier daté** : `referentiels/gabarits-bilan-clair-togo.json` (de `prospera-stories`,
  amorce « à relire par un expert-comptable »), copié à l'octet dans `src/vendor/bilan-clair/` avec `ORIGINE.json` (sha256 et
  empreinte du contenu, vérifiées au démarrage). Ni phrase, ni code de poste, ni mot de verdict dans le code.
- **D-1254-3** — **Identité `bilan/langage-clair@1`**, famille `explication` : le secteur est le module qui possède la liasse (`bilan`,
  l'un des six modules du pack cabinet) ; la famille dit que l'IA explique, ne recommande pas.
- **D-1254-4** — **Les chiffres sont des données de l'appelant** : la règle d'une fiche est pure et synchrone (AD-26) ; l'appelant
  (la passerelle de l'écran) lit la liasse validée (`…/contenu`) et l'analyse, et les met dans la demande. L'IA ne lit rien dans
  `bilan-service`.
- **D-1254-5** — **Le résultat net se lit au passif (`CJ`)**, dont le signe est celui du formulaire (« bénéfice + ou perte − ») ;
  le poste `XI` du compte de résultat est un solde de cascade dont le signe dépend de la présentation des charges.
- **D-1254-6** — **Seule l'évolution est calculée** (entiers, `BigInt`, arrondi à l'entier, moitié loin de zéro) ; les ratios, délais
  et marges sont **ceux de `bilan-service`** (valeur recopiée, arrondie à l'affichage selon la table `arrondis` du fichier, la valeur
  exacte restant dans `sources`) ; l'IA ne recalcule pas un indicateur à partir des postes.
- **D-1254-7** — **Montants exacts, jamais en « millions »** : « 16 000 000 francs » et non « 16 millions » : un arrondi de montant
  serait un calcul. Les groupes de milliers sont séparés par une espace insécable.
- **D-1254-8** — **Repli permanent** : tant que 1272 n'a pas déclaré de gabarit de langage, la capacité met elle-même
  `contenu.redaction` (`mode: GABARIT`, `motifRepli: PASSERELLE_INACTIVE`, mention). Elle ne déclare pas `langage` : aucun modèle n'est
  appelé. Quand 1272 le déclarera, le port remplacera la rédaction par la sienne (même forme).
- **D-1254-9** — **SYSCOHADA seul** : la table `referentiels` du fichier est prête à recevoir SYCEBNL (autres codes de postes), mais le
  fichier n'en porte pas encore (postes de l'état de gestion à confirmer, Q-PO-1254-2) ; un dossier SYCEBNL reçoit
  `REFERENTIEL_NON_COUVERT`.
- **D-1254-10** — **Phrases omises, jamais devinées** : un poste absent, un indicateur indéterminé (`valeur: null`) ou d'une autre unité
  que celle du gabarit omet sa phrase avec sa raison ; le texte compte alors moins de phrases (5 à 6 quand tout est servi). Un texte
  vide n'est pas rendu (`NON_SOURCEE`).
- **D-1254-11** — **Confiance** : 1 si rien n'est omis ni indisponible, 0,7 sinon ; déterministe.
- **D-1254-12** — **Pas de route** : l'écran passe par le port, comme toute capacité.

## Questions au PO (avec leur défaut)

- **Q-PO-1254-1** — Qui relit les gabarits (formulations, mots de verdict) avant qu'un cabinet les montre à un client ? **Défaut** : un
  expert-comptable ; le fichier reste une amorce.
- **Q-PO-1254-2** — SYCEBNL (associations, ONG) : quels postes pour « activité », « résultat », « trésorerie » ? **Défaut** : pas de
  texte tant que le fichier ne les porte pas (`REFERENTIEL_NON_COUVERT`).
- **Q-PO-1254-3** — Le bilan en clair se joint-il au dossier pour la banque (STORY-1241) ? **Défaut** : oui, mais par un geste de l'écran
  après le visa du cabinet ; ni cette story ni 1241 ne le joignent aujourd'hui.
- **Q-PO-1254-4** — Montants en « millions » dans le texte du dirigeant ? **Défaut** : non, montants exacts (D-1254-7).

## Demandes

- **→ B (1248)** : après la fusion de 1248, ajouter à `packs/cabinet.pack.json` la ligne `{ "capacite": "bilan/langage-clair@1",
  "module": "bilan", "statut": "EN_SERVICE", "libelle": "Bilan en langage clair, sourcé", "depuis": "<date de fusion>" }`, et inscrire
  `ficheBilanEnLangageClair()` au catalogue (état publié requis, garde `IA_NOT_ENTITLED`) ; le service s'obtient par injection
  (`ServiceBilanClair`, `ModuleBilanClair`). **Clause C11** du manifeste du module `bilan` (consommateur) : à ajouter par le
  groupe qui tient ce manifeste (C).
- **→ A (FE-182)** : voir « Pour A ».
- **→ C** : aucune route nouvelle ; l'appelant lit `GET …/etats/{id}/versions/{n}/contenu` et `GET …/bilan/analyse?version=`.

## Rempart : P3

Aucun rempart du cabinet n'est fermé par cette story seule : elle fournit le texte du « dossier signé » (P3) ; la signature, le visa
et la remise restent à 1241 et à FE-155.

## Hors périmètre

L'écran (FE-182, A) ; le visa et la jonction au dossier pour la banque (1241, FE-155) ; la rédaction par modèle (1272, même forme
`contenu.redaction`) ; SYCEBNL ; le calcul des états et des indicateurs (`bilan-service`) ; l'envoi ou la remise au dirigeant ; la
lecture de la liasse (l'appelant) ; tout conseil ou verdict.

## Fusion après 1248

La PR de code est sur `dev`, en `code`, **non fusionnée** : à rebaser sur `dev` après 1248 (garde `IA_NOT_ENTITLED`). Le module est
inerte tant que le catalogue ne l'inscrit pas.

## Livraison (poste 2, 17/12)

- **PR** : prospera-ia-service **#13** (`MNV-1254`, tête `18328ca`, base `dev`, **non fusionnée**, à fusionner après 1248). Fiche, gabarits et annonce : stories #1542.
- **Prouvé sans Docker** : eslint 0, tsc 0, build (gabarits dans `dist/`), jest complet 19 suites, 385 verts / 69 sautés (dont 58 de 1254) ; **mutations 16/16 tuées** (phrase au nombre non sourcé produite, montant recalculé, verdict inventé, évolution inversée / tronquée / sur base nulle, seuil de stabilité, mention absente, liasse non validée rédigée, effet d'envoi, sourçage affirmé sans phrase, unité ignorée, résultat nul dit bénéfice, devise sans gabarit, gabarit à chiffre accepté, montant négatif sans signe) ; la capacité passe par le port (proposition conforme, `redaction` conforme au schéma, `NON_SOURCEE` sans phrase).
- **Reste à prouver sur le poste 1** : `docker compose up` (câblage de `ModuleBilanClair`), `test/mongo`, `test/pile`, suites Kafka (Node 24), lecture d'une vraie liasse validée (champs `montantN` / `netN` de `…/versions/{n}/contenu`), inscription de `ficheBilanEnLangageClair(service)` et ligne `bilan/langage-clair@1` (module `bilan`) au pack cabinet après 1248, clause C11 du manifeste `bilan` (C), rebase sur `dev`.
- **Écarts** : SYCEBNL non couvert (`REFERENTIEL_NON_COUVERT`, Q-PO-1254-2) ; le résultat se lit au passif `CJ` (D-1254-5) ; les phrases sans leur poste sont omises avec leur raison.
- **→ A (FE-182)** : lire `contenu.phrases[]` (`texte`, `sources[]`, `chiffres[]`), `contenu.redaction.mention` (toujours là), `omises[]`, `indisponibles[]` (`LIASSE_NON_VALIDEE`) ; types générés depuis l'OpenAPI du port.

## Intégration par le poste 1 (2026-12-21)

- **PR** : ia-service #30 (dev `f47296f`), qui remplace la PR #13 du poste 2 (rebasée, commit d'origine gardé).
- **Inscription** : `bilan/langage-clair@1` au montage et au pack cabinet, module `bilan`, **`BIENTOT` jusqu'à la clause C11** de ce module ; portée `DOSSIER` (contrats-ia-v7).
- La lecture d'une vraie liasse validée se prouve avec l'appelant (module `bilan`), à sa clause C11.
- **Preuves** (sans CI GitHub ; une seule passe pour toute la pile, sommet `3f30cd8`) : étage `verification` vert (779 réussis, 76 sautés), contrat HTTP 30/30 contre les deux profils, MongoDB et décision Kafka de bout en bout 74 réussis (0 échec) ; ia-service #35 (dev `204646f`) passe aussi `PILE_KAFKA` à l'étape du contrat dans `ci.yml`.

## Correction du 2026-12-29 (trouvée par A en écrivant FE-182)

- **Montants cent fois trop grands.** `bilan-service` et `balance-service` servent des unités mineures avec un `exposant`
  (2 pour le franc CFA de Prospera, STORY-489) ; la capacité les écrivait comme des francs. Rien n'était livré à un client.
- `exposant` (entier de 0 à 6) est désormais **obligatoire** : `donnees.liasse.exposant`, repris de `devise.exposant`. Absent ou illisible, la réponse est `LIASSE_ILLISIBLE`. Les phrases disent la valeur
  réelle ; les montants du contenu restent en unités mineures, à côté de l'`exposant` rendu.
- **La phrase sur la trésorerie n'était jamais écrite** : le gabarit cherchait `BILAN_ACTIF | BT | netN`, le total est servi en
  `BILAN | BT | valeurN`. Gabarit `2026-12-29`.
- `NON_SOURCEE` rend maintenant `indisponibles[]` (référentiel, devise, liasse) avec son motif.
- Une analyse sans effet (`ANALYSE`, `NON_ENGAGEANT`, `effets: []`) n'entre plus dans la file « à valider » : personne ne la
  décide. Vaut pour toutes les capacités d'ia de cette forme.
