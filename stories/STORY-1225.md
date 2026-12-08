# STORY-1225 : Le livrable de la DSF remplit « Résultat fiscal » et « Liquidation IS_IR_MP » depuis la liasse figée

Status: done (2026-12-08, groupe C, hors plan : demande de B « → C (02/12, STORY-1163) », confiée par
l'utilisateur après la fin du lot 8 de C ; `prospera-fiscal-service` #107, `dev` `786e0d4`). Fiche écrite juste avant le
code (annonce « ⚠ Contrats » : stories #1308 ; « ⚠ Communs » : #1315).

**Service :** `prospera-fiscal-service` (à C en entier ; dossier `depots` à D, non touché) · **Points :** 5
**Dépend de :** STORY-1163 de B (bilan #212, `dev` `cb4f08a` : `liasse.etatsFiscaux` scellé au figement,
`etats.RESULTAT_FISCAL` / `etats.LIQUIDATION_IS` et `etatsFiscaux` dans `…/versions/{v}/contenu`) ; STORY-537, 556, 680,
690, 701 (le paquet `TG` × `DSF`, sa correspondance de complétude, le livrable).
**Débloque :** la demande de B (« les feuilles « Résultat fiscal » et « Liquidation IS_IR_MP » peuvent quitter
`NON_MODELISEE` ») ; les contrôles E18 et E21 du classeur couverts.

---

## Pourquoi

Depuis 1163, la liasse figée porte le résultat fiscal (cases 10 → 170) et la liquidation de l'IS (A → L). Le livrable de
la DSF laissait pourtant ces deux feuilles au cabinet (`NON_MODELISEE`) et les contrôles E18 (résultat comptable du compte
de résultat = case 10) et E21 (case 170 = case E) sans couverture. Le cabinet ressaisissait ce que le produit sait déjà.

## Ce qui est attendu (AC-1 → AC-6)

| AC | Critère |
|---|---|
| AC-1 | **Un paquet `TG` × `DSF` v1.4** (la v1.3 entière, plus les cases de saisie des deux feuilles fiscales), construit par le script depuis le gabarit, jamais à la main ; la v1.3 archivée, servie quand on la nomme. |
| AC-2 | **Le livrable écrit chaque case depuis `liasse.etatsFiscaux`** de la version figée qu'il lit déjà (`GET …/versions/:version`) : `RESULTAT_FISCAL|<case>|montantN`, `LIQUIDATION_IS|<lettre>|montantN`, et le paiement (total des acomptes, solde à verser ou crédit) depuis la synthèse. Aucun taux, aucun calcul d'impôt. |
| AC-3 | **Un `montantN` à `null` laisse la case vierge** (`NON_PRODUIT`), avec son motif ; jamais un zéro inventé. |
| AC-4 | **États fiscaux `NON_PRODUITS`, ou absents** (version figée avant 1163, référentiel qui ne les déclare pas) : toutes les cases fiscales `NON_PRODUIT`, motif de `bilan-service` relayé ; la complétude range les deux feuilles dans `nonModelisees` avec ce motif. |
| AC-5 | **Contrôles E18 et E21 repris tels que `bilan-service` les donne** (`RESULTAT_FISCAL_ARTICULE`, `RESULTAT_FISCAL_LIQUIDE`) : la correspondance 1.4 les désigne, la complétude relaie leur verdict ; un contrôle fiscal bloquant non satisfait refuse le livrable. Jamais recalculés. |
| AC-6 | **Le contrat consommé est recopié de `bilan-service`** (extrait de son `openapi.json`, origine et empreinte épinglées) et la lecture le suit strictement (`502` sur une forme hors contrat). |

## Décisions

- **D-1225-1 — Numéro.** Plafond lu sur toutes les branches de `prospera-stories` : STORY-1224 (CORRECTIFS-6, groupe A ;
  la marque du tracker était restée à 1218). STORY-1225 réservée dans la plage STORY-1200 → 1499 (B, C, D) par cette
  fiche ; `story_id_high_water_mark` porté à STORY-1225. Story neuve plutôt qu'une suite : 556/701 sont closes, et la
  demande touche un contrat (le paquet actif).
- **D-1225-2 — Paquet v1.4, pas une réécriture de la v1.3.** Un paquet est scellé par empreinte et un livrable garde le
  format qui l'a produit (AC-5 de 680) : la v1.4 ajoute les cases, la v1.3 passe `actif: false`. La correspondance de
  complétude 1.4 classe les deux feuilles `ETAT` (« un état que la liasse produit ») et désigne les contrôles 3 et 4.
- **D-1225-3 — Aucun appel neuf.** Le livrable lit déjà `GET …/versions/:version` ; `liasse.etatsFiscaux` y est scellé
  (`LiasseProduiteDto`). La complétude lit déjà `…/contenu` : elle y prend `etatsFiscaux` et les `null` de
  `etats.RESULTAT_FISCAL` / `etats.LIQUIDATION_IS`.
- **D-1225-4 — Le paiement.** H28 = `synthese.totalAcomptes` ; H29 (solde à verser) et H30 (crédit) selon `synthese.sens`
  (`A_PAYER` / `CREDIT`) sur `|solde|` — `balance-service` sort le solde en valeur absolue avec son sens
  (`liquidation.regles.ts`), alors que la description de `bilan` dit « signé » : la valeur absolue lit les deux. Un autre
  `sens` ⇒ les deux cases `NON_PRODUIT`. H24 → H27 (acomptes par échéance) : la liasse ne les porte pas, hors gabarit.
- **D-1225-5 — Hors gabarit, dit au motif.** Les lignes libres des autres réintégrations (B20:D31) et déductions
  (B40:D47) : leur détail relève de « Détail Autres réintég. », toujours `NON_MODELISEE` ; les cases 80 et 125 portent
  les totaux que `balance-service` produit.
- **D-1225-6 — La transcription des postes fiscaux** (« aucun montant perdu sans bruit », revue C1 de 537) ne se juge
  que sous un paquet qui modélise les états fiscaux : sous la v1.0 → 1.3, ces feuilles restent au cabinet.
- **D-1225-8 — Preuve de bout en bout par les e2e, sans gate `grp-c`.** Aucun appel, aucun module, aucune dépendance,
  aucun Dockerfile neufs : le comportement neuf est pur (lecture d'un document déjà lu, plan du livrable, décompte). Les
  e2e Node 24 du livrable, de la complétude, des échéances et du dépôt (le format actif y est observé) en tiennent lieu.
- **D-1225-9 — Écart de description signalé à B, pas contourné.** `SyntheseFiscaleLiasseDto.solde` est décrit « signé »
  par `bilan-service`, alors que `balance-service` le publie en valeur absolue avec `sens` : la lecture prend `|solde|`
  et `sens`, juste dans les deux cas ; B est prévenu.
- **D-1225-7 — Le guidage DSF 1.1** = le 1.0 qui guide aussi la v1.4 (un seul guidage actif par couple) ; le 1.0 archivé.

## Contrats

Annoncés dans « ⚠ Contrats » du journal de C avant le code : paquet `TG` × `DSF` **1.4 actif** (1.3 archivée), guidage
DSF **1.1** actif, complétude (deux feuilles en `produites`, ou en `nonModelisees` avec le motif de `bilan`), trace du
livrable (cases fiscales). Aucun fait, aucun droit, manifeste `declarations` inchangé, aucune migration.

## Livraison

**Code** (`prospera-fiscal-service` **#107**, un commit `39866f5`, rejoué sur `dev` en **`786e0d4`**, arbre identique) :
- `contrat-bilan/` — **copie du contrat consommé** : extrait de `openapi.json` de `bilan-service@1e3c7f4` (dev, après
  CORRECTIFS-6 ; contrat de 1163, bilan #212 `cb4f08a`) — `EtatsFiscauxLiasseDto`, `PosteFiscalLiasseDto`,
  `ControleFiscalLiasseDto`, `SyntheseFiscaleLiasseDto`, `SourceFiscaleLiasseDto`, `PaquetFiscalLiasseDto`,
  `ContenuEtatsFiscauxDto` et les propriétés `etats` / `etatsFiscaux` / `controles` qui les portent, objets recopiés
  tels quels ; `ORIGINE.json` épingle le commit, le sha256 de la source (`a942396c…`) et celui de la copie (octets LF,
  `.gitattributes` `-text`). Un test garde l'empreinte et confronte le vocabulaire lu à celui de la copie.
- **Lecture stricte** de `liasse.etatsFiscaux` (`GET …/versions/:version`) et de `etatsFiscaux` + `etats.RESULTAT_FISCAL` /
  `LIQUIDATION_IS` (`…/contenu`) : statut, état, catégorie, verdict hors vocabulaire, case mal formée ou en double,
  montant non entier, écart non fini ⇒ `502 LIASSE_AMONT_INVALIDE`. Absent ⇒ `null` (version figée avant 1163).
- **Grammaire des postes** : `RESULTAT_FISCAL|<case>|montantN` (case `10` → `170`), `LIQUIDATION_IS|<lettre>|montantN`,
  `PAIEMENT_IS|totalAcomptes|soldeAVerser|creditImpot`.
- **Livrable** (`etats-fiscaux-livrable.ts`, pur) : valeur lue telle quelle, ou `NON_PRODUIT` avec motif (`null`, case
  absente, états `NON_PRODUITS` avec le motif de bilan, états absents, synthèse absente, sens hors vocabulaire) ;
  contrôle fiscal bloquant non satisfait ⇒ `LIASSE_EN_ANOMALIE` ; poste fiscal non nul sans case ⇒
  `LIASSE_NON_TRANSCRIPTIBLE` — les deux seulement sous un paquet qui modélise les états fiscaux (D-1225-6).
- **Paquet `TG` × `DSF` 1.4** (`sha256:dc4bf5b1…`), construit par le script : la 1.3 à l'octet, plus 38 cases
  (23 « Résultat fiscal » D6 → D56, 12 « Liquidation IS_IR_MP » H9 → H20, 3 de paiement H28 → H30), ancres de code et de
  libellé ; le script échoue si une case codée n'est pas de saisie ou si le compte n'est pas 23 / 12. La 1.3 archivée.
  Correspondance de complétude 1.4 : deux feuilles `ETAT`, contrôles 3 (`RESULTAT_FISCAL_ARTICULE`) et 4
  (`RESULTAT_FISCAL_LIQUIDE`), motifs 5 et 6 réécrits. **Guidage DSF 1.1** (`sha256:e36ce44a…`, guide 1.3 et 1.4), 1.0
  archivé.
- **Complétude** : feuille fiscale `produites` si `PRODUITS` (cases `null` nommées au motif), sinon `nonModelisees` avec
  le motif de `bilan-service`. OpenAPI : deux descriptions (cliché régénéré).
- Attentes des specs et e2e qui observent le format actif passées à 1.4 / guidage 1.1, dont trois fichiers de test du
  dépôt (`depots-declaration.e2e-spec.ts`, `rejets-depot.service.spec.ts` ; annoncé à D).

**Preuves** :
- Le classeur réel rempli depuis une liasse à états fiscaux, **formules évaluées** : `'Contôle de Cohérence'!E18` et `E21`
  rendent `VRAI` ; cases `null` vierges ; lignes libres et acomptes par échéance non touchés ; `NON_PRODUITS` ⇒ 38 cases
  vierges, motif relayé, le reste du classeur identique ; contrôle bloquant en anomalie ⇒ refus.
- Paquet 1.4 régénéré à l'octet (spec), correspondance vérifiée contre lui ; AC-7 ré-épinglé (`e43c304e…` : liasse sans
  états fiscaux, seules les propriétés de format changent ; chaque case non produite relue vierge).
- **Node 24 (Docker, verrou 00:08 → 00:16)** : 311 suites, 4 744 tests passés, 4 attentes à mettre à jour (manifeste à
  cinq DSF, cases fiscales motivées dans les cas de revue), corrigées puis rejouées seules ; **e2e Node 24** (verrou 00:50 → 00:54 et 01:04 → 01:12) : échéances, complétude,
  dépôt, livrable — 4 suites, 172 tests, une attente d'en-tête (`TG/DSF@1.4`) corrigée entre les deux passes.
- **Mutations 39/39 tuées** (lecteur, livrable, décompte, grammaire, branchement du planificateur ;
  `mutations-1225.mjs`) : deux survivantes au premier passage (paquet mixte, écart infini), tests ajoutés, rejouées.
- tsc, lint des fichiers touchés et build : verts.

**Hors périmètre, dit** : acomptes par échéance (H24 → H27) ; lignes libres des autres réintégrations et déductions ;
la sévérité des contrôles fiscaux n'est pas relue (catégorie et verdict suffisent).
