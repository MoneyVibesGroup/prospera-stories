# STORY-1272 : La rédaction sourcée — lettre de mission, courrier au client, note à l'OTR, relance d'honoraires : chaque phrase de fait reliée à sa source, jamais envoyée seule

Status: done (2026-12-23) — intégrée par le poste 1 (section « Intégration par le poste 1 ») ; code (2026-12-19) — **poste 2** (règle §1.11) ; lot 10 de B, n° 16 (`coordination/PLAN-LOT-9-2026-12-08.md`
l. 269), reprise par le poste 2 (décision de l'utilisateur du 19/12). Marquée `code` (PR non fusionnée, base `dev`) ; à intégrer par le poste 1.

**Épic :** EPIC-251 (« les capacités de langage et de calcul : prévoir, rédiger… ») · FR-112 (un brouillon n'est jamais envoyé seul ;
gabarit ou modèle de langage, il le dit), FR-113 (un résumé dit d'où vient chaque phrase), FR-120 (la règle fait foi) · spines AD-6,
AD-15 (une référence qui ne résout pas vaut absence de citation), AD-24, AD-25, AD-26 (aucun chiffre inventé), AD-27, AD-41 de l'IA commune.
**Rempart :** **R2** (aucun article cité hors du corpus légal versionné).
**Dépôt :** `prospera-ia-service` (module propre `src/modules/ia/redaction/`, copie épinglée du fichier daté dans `src/vendor/redaction/`).
**Points :** 8 · **Dépend de :** STORY-1246, 1247, 1248, 1268 (fusionnées). **Convergences non fusionnées** : STORY-1249 (ancrage légal,
`corpus-legal-tg@2025.1`, ia #5) et STORY-1253 (forme du courrier, ia #23) : **aucune dépendance de code**, les formes sont recopiées (D-1272-2, D-1272-3).
**Attendue par :** FE-190 (A, « Rédiger avec l'assistant », composant commun), `missions` (C, reçoit la proposition de reformulation).
**Sources :** `coordination/PLAN-LOT-9-2026-12-08.md` (l. 214, l. 269, §4) ; `epics-ia-commune-2026-11-13.md` (EPIC-251, FR-112, FR-113) ;
`coordination/analyse-ia-maquette-2026-12-17.md` ; `frontend-stories/FE-190.md` (D-190 : brouillon jamais envoyé seul, phrase non sourcée
marquée ; l'écran n'est pas dans cette story) ; `stories/STORY-1253.md` (« Ce que 1272 doit savoir » : la forme `phrases[]`, `redaction`, `A_RELIRE`) ;
`stories/STORY-1285.md` (D-1285-3, segment verrouillé) et `STORY-1286.md` ; `stories/STORY-1268.md` (la passerelle) ; `stories/STORY-1250.md` →
`STORY-1252.md` (module propre, fichier daté épinglé) ; `coordination/journal-groupe-B.md` (arbitrages du 17/12, point 1 : mention « réponse non sourcée »).

---

## Pourquoi

Le cabinet écrit tous les jours les mêmes quatre documents : le mot qui accompagne une lettre de mission, un courrier à un client, une note
à l'administration fiscale, une relance d'honoraires. L'assistant **prépare le brouillon** : il choisit les phrases d'un **gabarit fermé**, y
met les faits que le cabinet lui fournit **chacun avec sa source**, calcule ce qui se calcule (le retard d'une facture, le total dû),
marque **toute phrase qui n'a pas de source**, et ne cite **aucun article** qui ne soit dans le corpus légal versionné. Un modèle de langage peut
ensuite rendre le texte plus fluide, **mais seulement par la passerelle de 1268** : masqué, journalisé, fermé en cas de doute, retombant sur le
gabarit avec la mention « Rédigé sans modèle de langage ». Le brouillon est `A_RELIRE` ; **il n'est jamais envoyé** : l'envoi est le geste du cabinet.

## Ce qui existait déjà (relu avant la fiche)

- **Le port et la passerelle** (1246, 1268) : une fiche qui déclare `langage` (gabarit : version, consigne, `champs` typés, `repli(donnees)`)
  reçoit, **après** sa règle, `contenu.redaction` (`mode: LANGAGE | GABARIT`, `mention`, `motifRepli`) ; la passerelle n'envoie que les champs **de premier
  niveau** typés par le gabarit, masqués (`NOM`, `TELEPHONE`… en jetons restaurés ensuite), journalise avant l'envoi, jette un texte qui porte un nombre absent
  des données et du calcul (`CHIFFRE_NON_SOURCE`, AD-26) et refuse la santé hors de l'instance (AD-27). `origine` devient `LANGAGE` seulement si le modèle a écrit.
  Le `repli(donnees)` ne voit que **la demande** : il doit refaire le texte du gabarit à partir d'elle (D-1272-6).
- **STORY-1253** (non fusionnée) : la forme d'un brouillon sourcé : `phrases[]` (`type` FORMULE | FAIT, `texte`, `sources[]`), `redaction`, `etat: A_RELIRE`.
  1272 la reprend et y ajoute le type `NON_SOURCEE` (D-1272-2).
- **STORY-1254** : `sourcage`, `omises`, `statutTexte`. **STORY-1249** (non fusionnée) : `AncrageLegal.resoudre(reference, { versionCorpus? })` rend
  `RESOLUE` (`ref`, `texte`, `versionCorpus`, `empreinteArticle`, `statutCorpus`, `avertissement?`) ou `NON_RESOLUE` (`motif`).
- **STORY-1285 / 1286** (`prospera-cabinet-service`, module `missions`) : la lettre de mission a un modèle du cabinet, des clauses à `segments[]` dont certains
  portent `verrou` (D-1285-3 : toute réécriture qui change un segment verrouillé est refusée `LETTRE_PIED_VERROUILLE`). **La capacité ne réécrit pas la lettre.**
- **Aucune route, aucun fait** : l'écran (FE-190) passe par le port ; la décision (« Marquer relu », « Envoyer ») est celle de la proposition
  (`ia.proposition.decidee@1`, AD-41), un geste d'écriture d'A, pas une route d'ici.

## Contrat annoncé avant le code (« ⚠ Contrats » du journal de B, 19/12)

**Aucun contrat de plateforme, aucune route, aucun fait Kafka, aucun manifeste, aucun code neuf** (`codes-ia.json` reste v4/v5/v6,
`contrats-ia-v6`) ; **aucun fichier partagé de B touché** (ni `passerelle/`, ni `fiche.ts`, ni `port.service.ts` : 1271 les modifie). La capacité est
**`cabinet/redaction-sourcee@1`** (famille `redaction`, origine `REGLE` — `LANGAGE` seulement si le modèle a écrit —, niveau `ANALYSE`, maturité `N0`,
`NON_ENGAGEANT`, `effets: []`, droit `ia:capacite:consulter`, `langage` déclaré). Elle passe par le **port unique** quand 1248 l'inscrira ; rien n'est servi avant.

- **Entrée** (`donnees`, champs déclarés ; une clé hors de la liste du `type` et de l'`objet` ⇒ `ENTREE_HORS_LISTE`) :
  - `type` (`LETTRE_DE_MISSION | COURRIER_CLIENT | NOTE_OTR | RELANCE_HONORAIRES`) et `objet` (liste fermée par type, fichier daté) : requis. Hors liste ⇒ `TYPE_HORS_LISTE` / `OBJET_HORS_LISTE`.
  - `destinataire`, `expediteur` (texte ≤ 120, facultatifs : « À l'attention de … », signature) ; `date` (AAAA-MM-JJ, **relance seulement**, requise).
  - `faits[]` (1 à 12, `{ id, texte ≤ 300, source? { type, ref, extrait? } }`) : le fait vient de l'appelant. `source.type` dans la liste fermée du fichier
    (`facture`, `mission`, `piece`, `echeance`, `releve-bancaire`, `courrier-recu`, `declaration`, `bilan`, `balance`, `clause-modele`, `dossier`). Un fait **sans source** devient
    une phrase **`NON_SOURCEE`**, écrite et marquée ; un type de source hors liste ⇒ `ENTREE_ILLISIBLE`.
  - `factures[]` (relance, 1 à 20, `{ id, numero?, dateFacture, echeance, montant }`, montant = reste dû, **entier** FCFA) : **la facture est sa propre source** (`{ type: "facture", ref: id }`).
  - `articles[]` (note à l'OTR, 0 à 8 références : « CGI art. 221 »), **résolues par l'ancrage légal** ; non résolue, non disponible ⇒ **écartée et dite** (`articlesRefuses[]`), jamais citée.
  - `clause { code, segments[] { id, texte, verrou? } }`, `segmentId`, `segmentTexte` (lettre de mission, objet `REFORMULATION_CLAUSE`) : `segmentTexte` doit être le texte du segment
    `segmentId` ; **un segment verrouillé n'est jamais reformulé** (`SEGMENT_VERROUILLE`) et `clause` n'est **pas** un champ du gabarit de langage : le texte des segments verrouillés ne part pas.
- **Sortie** (`contenu`) : `regle` (`redaction-sourcee@0`), `versionRegle`, `statutRegle`, `avertissement`, `portee: "BROUILLON"`, `etat: "A_RELIRE"`, `typeDeDocument`, `objet`,
  `phrases[]` `{ code, type: "FORMULE" | "FAIT" | "NON_SOURCEE", texte, sources[] { type, ref, extrait? } }` (**une phrase `FAIT` a au moins une source** ; une `FORMULE` vient du fichier et n'affirme rien ; une
  `NON_SOURCEE` n'en a aucune et le dit), `sourcage` (`SOURCEE` | `PARTIELLE`), `texte`, `mentions[]` (brouillon à relire, phrases non sourcées, corpus à valider, reformulation),
  `articles[]` (cités : `reference`, `versionCorpus`, `empreinteArticle`, `statutCorpus`), `articlesRefuses[]` (`reference`, `motif`, `phrase`), `reformulation?` `{ clause, segmentId, avant }`, `synthese?` (relance : `factures`, `echues`, `nonEchues[]`, `total`), puis,
  ajouté **par le port**, `redaction { texte, mode, versionGabarit, … }`. `explication.regleAppliquee` = « Règle » + code `redaction-sourcee` ; `sources[]` = celles des phrases, une fois chacune ; `confiance` 1 si toutes les phrases de fait sont sourcées et aucun article écarté, 0,7 sinon.
- **Ce que l'écran lit** : les **phrases** (`phrases[]`, `sources[]` en infobulle, `NON_SOURCEE` marquée) font foi ; **`redaction.texte`** est le texte proposé :
  `mode: GABARIT` ⇒ les phrases, mises à la suite, avec la mention « Rédigé sans modèle de langage » ; `mode: LANGAGE` ⇒ un texte rédigé par un modèle **à partir de ces mêmes faits**, à afficher **avec** les phrases. Pour `REFORMULATION_CLAUSE`,
  `redaction.texte` est le **nouveau texte du passage libre** si `mode: LANGAGE` ; en `GABARIT` il est identique à `reformulation.avant` : **aucune reformulation proposée**.
- **Sans proposition** : `rienAProposer("<CODE> : <raison>")` ⇒ `RIEN_A_PROPOSER` + `motif` : `ENTREE_HORS_LISTE`, `ENTREE_ILLISIBLE`, `TYPE_HORS_LISTE`, `OBJET_HORS_LISTE`, `SEGMENT_VERROUILLE`, `AUCUN_FAIT_SOURCE`, `AUCUNE_FACTURE_ECHUE`.
- **Pour `missions` (C)** : la reformulation est une **proposition** que le module reçoit ; il la rejoue contre sa règle commune (`verifierModeleDuCabinet`, segment verrouillé, variables `LETTRE_VARIABLE_MANQUANTE`) avant de l'appliquer — **jamais appliquée seule**.

## Le fichier daté (amorce : `referentiels/redaction-sourcee-togo.json`, `redaction-sourcee@0`, 2026-12-19)

Il porte : les paramètres de taille, la devise (XOF → « FCFA »), la liste fermée des types de source, **la liste fermée des types de document et de leurs objets** (avec
`requis` et `permis`, l'introduction et la clôture de chacun), les formules (adresse, salutation, politesse, signature), les phrases de fait (article, facture, retard, total, passage de clause), les
mentions, les motifs d'un article écarté, la consigne du modèle (version `redaction-sourcee/2026-12-19`) et les motifs « sans proposition ». **Aucun chiffre dans un gabarit** : un nombre vient de l'entrée ou du calcul. Le code ne porte ni phrase,
ni type de document, ni type de source connu du fichier seul : le fichier est copié à l'octet dans `src/vendor/redaction/` avec `ORIGINE.json`, son empreinte est vérifiée au démarrage (`REFERENTIEL_ALTERE`).

## Ce qui doit être vrai à la fin

1. **Chaque phrase de fait est reliée à sa source** : toute phrase `FAIT` a au moins une source (le fait de l'appelant, la facture, l'article résolu, le segment de clause) ; une `FORMULE` vient du fichier ; une phrase sans source est **marquée `NON_SOURCEE`**, jamais déguisée en fait ; sans aucun fait sourcé, rien n'est proposé (`AUCUN_FAIT_SOURCE`).
2. **Un document hors liste est refusé** : un `type` ou un `objet` qui n'est pas dans le fichier daté ne rend rien (`TYPE_HORS_LISTE`, `OBJET_HORS_LISTE`) ; une clé qui n'appartient pas à ce document (`ENTREE_HORS_LISTE`) aussi.
3. **Un article n'est cité que s'il est dans le corpus** : seule une référence que l'ancrage résout est citée (avec sa version de corpus et son extrait relu du corpus) ; sinon elle est écartée et dite ; sans ancrage disponible, aucune référence n'est citée. **Aucun verdict fiscal** n'est écrit : les formules ne concluent rien.
4. **Un segment verrouillé n'est jamais reformulé ni envoyé** : demander la reformulation d'un segment verrouillé est refusé ; le texte des segments verrouillés n'est dans aucun champ du gabarit de langage ; la lettre de mission n'est jamais réécrite.
5. **Le brouillon n'est jamais envoyé seul** : `etat: A_RELIRE`, `portee: BROUILLON`, mention du brouillon, aucun effet, aucune route, aucun client réseau ni Kafka dans le module ; la décision est celle de la proposition.
6. **Repli sur le gabarit** au moindre doute : sans modèle, modèle en panne, délai dépassé, réponse invalide, journal indisponible, nombre qui n'est dans aucune source (`CHIFFRE_NON_SOURCE`) : le texte est celui du gabarit, avec la mention de la passerelle ; `origine` `LANGAGE` seulement si le modèle a écrit.
7. **La relance ne calcule que ce qui se calcule** : retard en jours entre l'échéance et la date du courrier, total des restes dus ; **aucune pénalité, aucun intérêt, aucune menace** ; une facture non échue est écartée et dite ; aucune facture échue ⇒ `AUCUNE_FACTURE_ECHUE`.
8. **Aucun nombre inventé (AD-26)** ; **isolation par organisation** (le port) ; **déterminisme** (mêmes entrées, mêmes phrases, même ordre) ; **le fichier est vérifié** (empreinte, aucun chiffre dans un gabarit, listes fermées).

## Décisions retenues par défaut (contestables)

- **D-1272-1** — **Module propre, fiche fabriquée** : `src/modules/ia/redaction/` (règles pures, service, fiche, module) ; `ficheRedactionSourcee(service)` rend la fiche que 1248 inscrira. `capacites/**`, `passerelle/**`, `port.service.ts` et les packs ne sont pas touchés ; `ia.module.ts` ne reçoit que `imports: [ModuleRedaction]` (⚠ Commun : même ligne que #13, #19 → #23).
- **D-1272-2** — **La forme de 1253, recopiée, plus un type** : `phrases[]` `{ type, texte, sources[] }` avec `FORMULE | FAIT` **et `NON_SOURCEE`** (FE-190 : « phrase non sourcée marquée »). Pas de dépendance au code de 1253 : à la convergence, le type `NON_SOURCEE` est à ajouter à son courrier, ou 1253 à reprendre le type de ce module.
- **D-1272-3** — **L'ancrage légal par un port structurel** : `AncrageDeReference` (`resoudre(reference, options?)` → `RESOLUE` | `NON_RESOLUE`), jeton d'injection facultatif ; **sans lui** (aujourd'hui : 1249 n'est pas fusionnée), toute référence est écartée (`ANCRAGE_INDISPONIBLE`) et la note se fait sans article. `AncrageLegal` de 1249 satisfait ce port tel quel : à l'intégration, le poste 1 lie le jeton à `AncrageLegal` (demande). Éprouvé ici sur un faux corpus ; **à prouver au poste 1 avec le vrai corpus** (liste des tests dans la livraison).
- **D-1272-4** — **Un fait vient de l'appelant avec sa source** : la capacité ne lit rien (ni `missions`, ni `honoraires`, ni `comptabilite`) ; elle ne vérifie pas qu'une pièce existe, elle dit d'où l'appelant dit tenir le fait. Un fait **sans source est écrit mais marqué** ; un brouillon sans aucun fait sourcé n'est pas proposé (`AUCUN_FAIT_SOURCE`). Une facture est sa propre source.
- **D-1272-5** — **La lettre de mission n'est pas réécrite** : deux objets seulement : `ACCOMPAGNEMENT` (le mot d'envoi, avec des faits sourcés, ex. la mission et sa date) et `REFORMULATION_CLAUSE` (un seul passage libre). La reformulation est une **proposition à `missions`**, qui la rejoue contre sa règle commune ; sans modèle, le passage reste **inchangé** (le gabarit n'invente pas de reformulation).
- **D-1272-6** — **Segment verrouillé : par construction.** La passerelle n'envoie que des champs de premier niveau déclarés par le gabarit, et un champ ne se dérive pas : l'appelant passe donc `clause` (tous les segments, **hors du gabarit**, jamais envoyé), `segmentId` et `segmentTexte` (le seul passage libre, **dans** le gabarit). La règle vérifie que `segmentTexte` est le texte du segment `segmentId`, que ce segment n'est pas verrouillé, et que `segmentTexte` ne contient aucun segment verrouillé. Le texte d'un segment verrouillé ne part donc jamais ; la vérification finale (variables, pied) reste celle de `missions`. `repli` recalcule le texte du gabarit **à partir de la demande seule** (la règle est pure).
- **D-1272-7** — **Les phrases font foi, le texte du modèle les présente** : la passerelle remplace un texte entier ; elle ne peut pas ranger une source par phrase dans un texte de modèle. Les `phrases[]` (et leurs sources) restent donc **ce que la règle a établi**, et le texte du modèle est une rédaction **à partir de ces mêmes faits** : les nombres d'un texte de modèle sont vérifiés contre la demande et le contenu (AD-26), les articles ne sont pas envoyés (`articles` n'est pas un champ du gabarit : seuls les articles résolus, dans `phrases[]`, sont cités), et le moindre doute rend le gabarit. **Reste** (demande à B) : un contrôle « phrase par phrase » du texte du modèle contre les phrases (un crochet `verifier(texte, donnees)` du gabarit) quand 1271 aura fini de modifier la passerelle ; non fait ici pour ne pas toucher aux mêmes fichiers.
- **D-1272-8** — **Aucun verdict, aucune conclusion** : les formules d'un courrier, d'une note à l'OTR, d'une relance ne concluent pas (pas de « vous devez », pas de pénalité, pas de menace, pas de base légale affirmée sans article résolu). Une note à l'OTR ne dit que les faits fournis et les articles résolus ; aucune lecture de droit fiscal n'est faite ici (le moteur fiscal et le paquet fiscal font foi).
- **D-1272-9** — **Relance : la date est celle de l'appelant** : la règle est pure et sans horloge ; `date` est la date du courrier. Retard = jours entiers entre l'échéance et `date` (UTC) ; échue seulement si `échéance < date`. Montants : entiers (FCFA, devise du fichier) ; total = somme des restes dus des factures échues.
- **D-1272-10** — **Identité `cabinet/redaction-sourcee@1`**, module consommateur **`missions`** (lettre de mission et honoraires y vivent ; les courriers « Avec le client » s'ouvrent depuis le dossier) ; à confirmer par B à l'inscription (une capacité = une ligne de pack = un module, le port refuse un autre). Clause C11 à ajouter par C au manifeste `missions`.
- **D-1272-11** — **Pas de route, pas de nouveau champ de contrat** : FE-190 passe par le port ; l'envoi (`Avec le client`, FE-167) est un geste du cabinet ; « Marquer relu » est la décision de la proposition (A).
- **D-1272-12** — **La santé n'est pas un cas à part ici** : un texte libre (`faits`, `segmentTexte`, `factures`) est sensible par défaut (AD-27) : vers un modèle hors de l'instance, la demande est refusée par la passerelle (`SANTE_HORS_INSTANCE`) si elle porte de la santé ; sinon `TEXTE_LIBRE` est masqué (noms, téléphones, courriels).

## Questions au PO (avec leur défaut)

- **Q-PO-1272-1** — Qui relit les formules (introductions, clôtures, retard, total) avant qu'un cabinet les montre ? **Défaut** : un expert-comptable ; le fichier est une amorce, versionné, modifiable. **Arbitrage du 22/12 (point 12, provisoire)** : confirmé ; les formules de la note à l'OTR sont relues par un fiscaliste, ou par l'expert-comptable qui signe les notes fiscales.
- **Q-PO-1272-2** — Une relance peut-elle citer un taux d'intérêt de retard ou une clause pénale ? **Défaut** : non (aucun nombre venu d'ailleurs que de l'entrée) ; si le contrat du cabinet en prévoit, l'appelant le fournit comme un fait sourcé (`mission`).
- **Q-PO-1272-3** — La note à l'OTR peut-elle conclure (« la pénalité est donc indue ») ? **Défaut** : non, jamais de verdict ; elle expose les faits et cite les articles résolus ; la conclusion est celle du fiscaliste.
- **Q-PO-1272-4** — Un seul module consommateur (`missions`) pour les quatre documents, ou une capacité par module (`comptabilite` pour le courrier, `declarations` pour l'OTR) ? **Défaut** : un seul, `missions` ; scinder plus tard est une nouvelle capacité.
- **Q-PO-1272-5** — Un texte rédigé par un modèle peut-il être montré avant la décision de la passerelle sur le contrôle phrase par phrase (D-1272-7) ? **Défaut** : oui, avec les phrases et leurs sources à côté et la mention « rédigé par un modèle » ; sans modèle (P0 : aujourd'hui), le texte est celui du gabarit.

## Demandes

- **→ B (1248)** : après la fusion, ligne `{ "capacite": "cabinet/redaction-sourcee@1", "module": "missions", "statut": "EN_SERVICE", "libelle": "Rédiger avec l'assistant", "depuis": "<date>" }` au pack cabinet et `ficheRedactionSourcee(service)` au catalogue (`ServiceRedaction`, `ModuleRedaction`). **→ B (après 1249)** : lier le jeton `ANCRAGE_REDACTION` à `AncrageLegal` (`useExisting`). **→ B (après 1271)** : un crochet `verifier` facultatif sur `GabaritDeRedaction` (D-1272-7). **Clause C11** du manifeste `missions` : à ajouter par C.
- **→ A (FE-190)** : voir « Ce que l'écran lit ».
- **→ C (`missions`)** : consommer la proposition de reformulation comme une **proposition**, jamais l'appliquer seule, et la rejouer contre la règle commune.

## Hors périmètre

L'écran (FE-190, A) ; l'envoi (le cabinet) ; la lecture des missions, honoraires, factures et pièces (l'appelant) ; la réécriture d'une lettre de mission (module `missions`) ; tout verdict fiscal (le moteur fiscal) ; un taux de pénalité ou d'intérêt ; le vrai modèle de langage (poste 1) ; l'ancrage légal lui-même (1249).

## Fusion

La PR de code est en base `dev`, `code`, **non fusionnée** : inerte tant que le catalogue ne l'inscrit pas. `ia.module.ts` reçoit `imports: [ModuleRedaction]` : conflit trivial possible avec #13, #19 → #23, même ligne.

## Livraison (poste 2, 19/12)

- **PR** : prospera-ia-service **#25** (`MNV-1272`, tête `77e9cc5`, base `dev`, **non fusionnée**). Fiche, fichier daté (deux versions : ouverture #1615, marque « non sourcé » #1616) et annonce : prospera-stories.
- **Prouvé sans Docker** : eslint 0, tsc 0, build (fichier dans `dist/vendor/redaction/`), jest complet 23 suites passées / 2 sautées, 439 verts / 74 sautés (58 de 1272), balayage de la CI à 0 faute ; **mutations 38/38 tuées** sur l'assertion (fait sans source, phrase non sourcée déguisée en fait ou sans marque, aucun fait sourcé admis, segment verrouillé reformulé ou recopié, texte du segment non vérifié, article non résolu cité, extrait du corpus perdu, article en double, facture du jour tenue pour échue, total faux ou absent, un jour de retard, échéance avant la facture, montant non entier, clé hors liste, type hérité de `Object`, type de source libre, fait en double, brouillon « envoyé », portée, confiance, sourçage, clause ou articles envoyés au modèle, destinataire non masqué, repli vide, mention non sourcée, effet, fiche engageante, langage non déclaré, empreinte, chiffre dans un gabarit, types libres). Par le port avec un faux serveur compatible OpenAI : modèle honnête (`LANGAGE`), montant inventé (repli `CHIFFRE_NON_SOURCE`), panne et réponse illisible (repli), octets envoyés (nom masqué ; jamais la clause, un segment verrouillé ni les articles), segment verrouillé sans appel au modèle, isolation par organisation, décision par `decidee`.
- **Reste à prouver sur le poste 1** : `docker compose up` (câblage de `ModuleRedaction`), `test/mongo`, `test/pile`, suites Kafka (Node 24), vrai modèle de langage, inscription au pack cabinet (ligne `cabinet/redaction-sourcee@1`, module `missions` à confirmer) après 1248, lien du jeton `ANCRAGE_REDACTION` à `AncrageLegal` après 1249 (sans lui, aucun article n'est cité) et test de contrat contre le vrai corpus, crochet `verifier` de la passerelle après 1271 (D-1272-7), clause C11 du manifeste `missions` (C), rebase (`ia.module.ts` : même ligne que #13, #19 → #23).
- **Écarts** : aucun fichier de B touché (1271 modifie `passerelle/`, `fiche.ts`, `port.service.ts`) ; le texte d'un modèle n'est pas vérifié phrase par phrase (D-1272-7, demande à B) ; sans ancrage lié, la note à l'OTR ne cite aucun article ; la passerelle remplace tout le texte, donc la reformulation d'une clause se lit dans `redaction.texte` (`mode: LANGAGE`), identique à l'avant sinon ; `npm ci` sur ce poste : `--ignore-scripts` ; le `node_modules` partagé par jonction avec le worktree de 1271 a disparu avec lui (réinstallé).
- **→ A (FE-190)** : « Ce que l'écran lit ». **→ C (`missions`)** : la reformulation est une proposition, jamais appliquée seule.

## Intégration par le poste 1 (2026-12-22 → 23)

- **PR** : ia-service #44 (dev `7aa2e7b`), qui remplace #25 du poste 2 (rebasée sur `dev`, commit d'origine gardé, #25 fermée) ;
  plateforme #69 (dev `3fd3a2c`, étiquette `contrats-ia-v11`, rebasée sur la v10 de la demande « at »), annoncée avant la fusion (stories #1700) ;
  plateforme #70 (dev `5f99e06`, étiquette `contrats-ia-v12`, pack 2026.7 : la ligne passe `EN_SERVICE` après la clause C11 de `missions` 0.11.0, stories #1701 de C),
  annoncée avant la fusion (stories #1702) ; catalogue #156 (dev `9a78748`, recopie de `missions` 0.11.0 depuis `222ae7a`, `missions` seul).
- **Câblage** : conflit `ia.module.ts` résolu par `capacites-fabriquees.ts` (ligne `ModuleRedaction`, `ServiceRedaction`, `ficheRedactionSourcee`) ;
  `ia.module.ts` inchangé. Pack cabinet 2026.6 : `cabinet/redaction-sourcee@1`, module `missions`, `BIENTOT` ; 2026.7 : **`EN_SERVICE`** depuis le 22/12
  (clause C11 de `missions` 0.11.0, finalité `redaction-sourcee`, choisie par C : convention finalité = code). Copies épinglées `contrats-ia-v12` et
  `missions` 0.11.0 dans `src/vendor/` ; le croisement C11 du catalogue lit `missions`.
- **D-1272-13** (intégration) — **Portée `DOSSIER`** (champ obligatoire des fiches depuis `contrats-ia-v7`) : un brouillon est celui d'un client,
  donc d'un dossier ; sans `dossierId`, `422 DOSSIER_REQUIS` et rien ne part vers le modèle (test par le port, mutation rouge).
- **D-1272-14** (intégration) — **Le crochet `verifier` du gabarit (D-1272-7, fait)** : `GabaritDeRedaction.verifier?(texte, donnees)`, appelé par la
  passerelle sur le texte restauré, après le contrôle des nombres (AD-26). Pour la rédaction sourcée, `ecartsDuTexte` (pur) écarte un texte qui : cite
  un article ni résolu par l'ancrage ni présent dans un fait fourni (R2) ; perd ou invente un élément entre accolades (`{client}`, la consigne dit
  de les garder) ; reprend le texte d'un segment verrouillé ; ou vient d'une demande sans brouillon. Refus ⇒ gabarit, motif **`REPONSE_INVALIDE`**
  (aucun motif neuf au contrat) ; une exception du crochet vaut refus et ne déclare pas la passerelle dégradée. Ce n'est pas un rapprochement
  « phrase par phrase » sémantique : les phrases et leurs sources restent ce qui fait foi (Q-PO-1272-5).
- **D-1272-15** (intégration, **AC bloquant** de l'arbitrage du PO du 17/12, point 3 ; remplace D-1272-12 pour la santé implicite) — **Santé implicite ⇒
  gabarit** : vers un modèle hors de l'instance, un texte libre médical (lexique fermé) ne rend plus `422` ; la passerelle rend le gabarit, mention
  « Rédigé sans modèle de langage », motif **`SANTE_IMPLICITE`** (ajouté à `redaction@1`, `contrats-ia-v11`), une ligne `REFUS_PASSERELLE`
  (noms des champs seulement), aucun octet envoyé. Un champ **classé** santé reste `422 SANTE_HORS_INSTANCE` (AD-27), au port et en seconde garde
  dans la passerelle. Vaut pour toute capacité de langage du service (1253, 1254, l'essai) : tests de 1247 et de la pile mis à jour.
- **D-1272-16** (intégration) — **Ancrage légal réel** : `ModuleRedaction` importe `ModuleAncrage` et lie `ANCRAGE_REDACTION` à `AncrageLegal`
  (`useExisting`). Test de contrat contre le vrai corpus (`corpus-legal-tg@2025.1`) : `CGI art. 1` et `LPF art. 22` cités avec version, empreinte
  et extrait relus du corpus ; `CGI art. 9999` (`ARTICLE_INCONNU`), `LPF art. 356` (`ARTICLE_ABROGE_OU_ABSENT`), `xyz` (`REFERENCE_ILLISIBLE`) écartés et dits.
- **D-1272-17** (intégration) — **Module `missions` confirmé** (D-1272-10, Q-PO-1272-4) : une ligne de pack, un module ; scinder plus tard est une capacité neuve.
- **Arbitrages du 17/12** : point 1 (« réponse non sourcée » pour une affirmation légale) — aucune affirmation légale non sourcée n'est rendue : un
  article non résolu est écarté et dit, jamais cité, et le crochet jette un texte de modèle qui en cite un ; une phrase sans source est marquée
  `NON_SOURCEE` avec sa mention. Point 4 (422 `CHIFFRE_NON_SOURCE` sans gabarit) : sans objet ici, la capacité a un gabarit (repli).
- **Preuves** : passe Docker groupée « at » + 1272 du 23/12, verrou pris à 14:36, pile descendue à 15:25, sur `9c2e1e3` (arbre identique à dev `7aa2e7b`) : étage `verification` (Node 24, Kafka natif) lint, tsc et build 0, jest 900 réussis / 80 sautés / 0 échec ; deux profils sains, aucun port publié en local ; contrat HTTP 33/33 ; `test/mongo` + `test/pile` 76 réussis / 0 échec.
- **D-1272-18** (intégration, arbitrage du PO du 22/12, point 11) — **La preuve sur un vrai modèle de langage se fait avec un modèle
  plus petit mais réel** (décision de l'utilisateur du 17/12) : `qwen2.5:3b`. Sa licence est non commerciale (D-1269-2) : il ne sert
  qu'en développement, jamais sur une instance. La preuve est **mécanique** : la demande part, la réponse
  revient, le crochet `verifier` la juge, le gabarit reprend la main au moindre doute, la provenance dit quel modèle a écrit. Ce
  n'est **pas une mesure de qualité** : un modèle de cette taille invente des citations. La qualité se mesurera sur le modèle retenu
  pour les instances.
- **Vrai modèle de langage** (`qwen2.5:3b`, mécanique seulement, D-1272-18) : 5/5 en 294 s (Ollama 0.5.7, processeur) ; le courrier est écrit par le modèle (`LANGAGE`), la reformulation de clause revient au gabarit (`REPONSE_INVALIDE`).
- **Demandes** : → C (clause C11 de `missions`) servie le 22/12 (#1701) ; → A (FE-190 : `motifRepli` peut valoir `SANTE_IMPLICITE`, afficher `mention`).
