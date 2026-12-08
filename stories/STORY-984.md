# STORY-984 : l'échange avec la compagnie, par fichier — le contrat de l'annexe C et le transport Excel/JSON

Status: done

**Complexité :** grande (un service neuf, dix-neuf schémas, un transport, l'intégration idempotente des lots)

**Épic :** EPIC-203 (l'échange avec le logiciel de la compagnie)
**Dépôts :** `MoneyVibesGroup/prospera-liaison-assureur-service` (**neuf**, vide : `main` et `dev` posées par cette story),
`MoneyVibesGroup/prospera-plateforme` (dossiers de C : `contrats/assurance/`, `classification-sante/`)
**Plage :** groupe C, n° 5 du lot (`coordination/PLAN-4-SESSIONS-2026-11-14.md` §5).

---

## Pourquoi

Le logiciel de la compagnie (LC) fait foi pour les contrats et le numéro de sinistre ; Prospera n'en tient que des
**projections datées** (spine assurance AD-1). `liaison-assureur` est le **seul écrivain** de ces projections brutes
(AD-2) et le seul point d'échange avec le LC, par un port `TransportLC` et deux transports, l'API et les fichiers ;
**Prospera tire**, rien n'est poussé (AD-13). Le contrat est l'**annexe C** du PRD (C-1 → C-19), sans nom de produit.

Cette story pose le contrat, le service et le **transport par fichiers** : c'est le seul que tout LC sait faire, et le
LC fictif (STORY-986) le parlera d'abord.

**Source** : `prds/prd-assurance-2026-11-13/prd.md`, annexe C (l. 5263 et suivantes, **corrigée** : C-13 sans gravité ni
nom de victime pour un dossier corporel, motifs codés en C-14 et C-17) et D.3.3 (motifs codés). Pas `annexe-c-w4.md`,
antérieure aux corrections.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | **Le contrat** : `prospera-plateforme/contrats/assurance/echange-lc/` porte l'enveloppe de lot et les **19 objets** C-1 → C-19 en JSON Schema draft-07, fermés, versionnés `@1`, plus les codes de rejet (C.4) et les motifs codés (D.3.3) ; un exemple valide par objet | tests du dossier |
| AC-2 | **Aucune donnée de santé vers le LC** : la garde `classification-sante` passe sur les 19 schémas ; C-13 refuse gravité, type de sinistre et nom de la victime pour un dossier **corporel** ; tout motif vers le LC est un code de la liste fermée | tests (un exemple corporel avec gravité est refusé) |
| AC-3 | **Le service** `prospera-liaison-assureur-service` : pile du moteur (Node 24, Confluent avec les correctifs de STORY-990, MongoDB 8), module `liaison-assureur` (manifeste copié à l'octet), gate `LIAISON_ASSUREUR_NOT_ENTITLED`, port 3410, profil de démarrage, garde de câblage ; `main` et `dev` posées, « Rebase and merge » seul | tests ; `docker compose up` healthy |
| AC-4 | **Le transport par fichiers** : répertoire d'échange par organisation (`<racine>/<organisationId>/entree` en lecture, `sortie` en écriture), noms `<objet>_<lotId>_<version>.(json\|xlsx)`, fichier déposé visible seulement après **renommage atomique** ; JSON et Excel donnent le **même lot** | tests du transport (vrai disque) |
| AC-5 | **Le lot** : une version inconnue refuse le lot entier (`VERSION_CONTRAT_INCONNUE`) ; un lot déjà intégré n'est pas réintégré (`LOT_DEJA_INTEGRE`) ; un décompte ou une empreinte faux refuse le lot ; un lot partiel intègre ses lignes valides et refuse les autres **ligne par ligne**, code et motif ; rien n'est ignoré en silence | unitaires ; e2e |
| AC-6 | **Les lignes C-1 → C-9 deviennent des projections** (`valeur`, `lueLe`, `cleOrigineLC`, `versionObjet`, empreinte), dans l'ordre de dépendance ; **un fait rejoué ne crée aucun doublon** (même clé, même version, même contenu) ; même clé et même version avec un contenu différent : refus `DOUBLON` gardé pour la file des écarts, jamais d'écrasement ; version plus récente : le LC gagne ; plus ancienne : ignorée et comptée ; parent inconnu : `IDENTIFIANT_INCONNU`, ligne **rejouée** quand le parent arrive | unitaires ; e2e ; vrai Mongo |
| AC-7 | **Le journal des échanges** : un enregistrement par lot (fichier, objet, version, empreinte, état, décomptes) et par ligne refusée ; lisible par une route gardée | e2e |
| AC-8 | Lint 0, build, suites vertes sous Node 24 ; la pile démarre ; un dépôt de fichiers réel sur la pile est intégré | sorties ; pile `grp-c` |

## Décisions retenues par défaut (contestables)

- **D-984-1 — Découpage avec STORY-985.** Ici : le contrat complet (C-1 → C-19), le service, le transport par fichiers
  dans les deux sens (relever, déposer) et l'intégration **des objets de contrat** C-1 → C-9. Avec **985** : la file
  d'envoi acquittée (C-13 → C-17), les accusés (C-12), le numéro officiel (C-11, AD-6), la liste « à saisir » (C-18),
  la file des écarts et sa résolution, l'API, la fraîcheur, et la **publication des faits** `liaison-assureur.*@1`
  (tous ensemble, pour qu'un seul jeu de contrats arrive sur le fil). Les lots C-10 → C-12 reçus ici sont **journalisés
  et refusés** `OBJET_NON_PRIS_EN_CHARGE` (rien d'ignoré en silence), jusqu'à 985.
- **D-984-2 — Une ligne porte son enveloppe** : `cleOrigine`, `versionObjet` (entier ≥ 1) et `dateValeur` (AD-13), en
  plus des champs minimaux de l'objet. Le `messageId` déterministe se calcule chez Prospera (objet, clé, version) : un
  LC n'a pas à le produire.
- **D-984-3 — L'empreinte d'un lot** est le SHA-256 du JSON canonique (clés triées, sans espace) du tableau de ses
  lignes ; celle d'une ligne, le SHA-256 de son JSON canonique. Le même calcul vaut pour JSON et Excel.
- **D-984-4 — Le gabarit Excel** : un onglet `lot` (en-têtes `versionContrat`, `lotId`, `objet`, `genereLe`,
  `nombreLignes`, `empreinte`, puis une ligne de valeurs), un onglet par objet (première ligne = noms des champs). Un
  champ composé (liste des parts de coassurance, liste des codes de garantie) s'écrit en JSON dans sa cellule. CSV
  (« accepté », AD-13) viendra avec le premier LC qui le demande.
- **D-984-5 — Un répertoire d'échange par organisation** sous une racine configurée (`LIAISON_ECHANGE_RACINE`) ; seules
  les organisations dont le module `liaison-assureur` est actif sont relevées. Le relevé tourne à la fréquence des
  fichiers (une heure par défaut, `LIAISON_RELEVE_FICHIERS_MS`) et se déclenche aussi par une route gardée.
- **D-984-6 — Les contrats de l'échange ne sont pas des faits.** La garde `classification-sante` y refuse la santé,
  mais pas les données personnelles : l'annexe C échange légitimement téléphone, date de naissance ou pièce d'identité
  avec le LC (C-1, C-13), qui en est la source. Le dossier `contrats/assurance/echange-lc/` est de nature `ECHANGE` ;
  les autres sous-dossiers de `contrats/assurance/` restent des faits de module (D-983-6).
- **D-984-7 — Les schémas sont copiés dans le service**, à l'octet, depuis `prospera-plateforme` (épinglés au build,
  AD-13) ; un test compare leurs empreintes à une liste figée, comme pour le manifeste.

## Contexte pour le développeur

- **Patron du service** : `prospera-sinistres-service` sur `dev` (STORY-980 + correctifs de STORY-990 : création des
  topics et `metadataMaxAge`).
- **Excel** : `exceljs` ^4.4.0, comme `balance-service`.
- **Ordre de dépendance à la lecture** (C.1) : assurés et produits, puis polices, puis garanties, primes,
  intermédiaires, coassureurs, traités, puis sinistres existants.
- **Codes de rejet** (C.4) : `CHAMP_MINIMAL_ABSENT`, `FORMAT_INVALIDE`, `IDENTIFIANT_INCONNU`, `DOUBLON`,
  `ETAT_INCOMPATIBLE`, `MONTANT_INCOHERENT`, `VERSION_CONTRAT_INCONNUE`, `LOT_DEJA_INTEGRE`.

## Ce qui a été livré

**2026-11-15** — deux PR fusionnées en « Rebase and merge » :

- `prospera-plateforme` **#4** (`dev` `65ea9e7`) : `contrats/assurance/echange-lc/` (lot + C-1 → C-19, codes de rejet,
  motifs codés, exemples ; générés, comparés à l'octet), nature `ECHANGE` dans `classification-sante`. Node 24 :
  contrat 79/79, `classification-sante` 29/29, `champs-sensibles` 40/40, suite racine de B inchangée (36, 0 échec).
- `prospera-liaison-assureur-service` **#1** (`dev` `fae6ab6` ; `main` `e039a7a` et `dev` posées par cette story,
  « Rebase and merge » seul) : le service, le contrat copié à l'octet, le transport par fichiers, l'intégration, le
  journal, le relevé, les routes. Node 24 (export LF) : **367 unitaires, 17 e2e**, lint 0, build ; image reconstruite
  depuis `dev` : `docker compose up` healthy (MongoDB et Kafka « up »).
- **Pile réelle** `grp-c` (relevé toutes les 5 s, vrai `entitlement.changed`, fichiers déposés dans le volume
  d'échange) : droit projeté en 2 s ; cinq fichiers déposés dans le désordre (dont une police **Excel**) intégrés
  dans l'ordre de dépendance (assuré, produit, police, garantie) ; lot partiel (`CHAMP_MINIMAL_ABSENT : ville`) ;
  version 7 refusée en entier (`VERSION_CONTRAT_INCONNUE`) ; puis le même fait dans un autre lot compté
  **identique** (aucun doublon), la version 2 du produit appliquée, la police changée sous la même version refusée
  `DOUBLON` sans écrasement ; huit fichiers, huit entrées au journal, aucun relu.

**Reste, pour STORY-985** (D-984-1) : la file d'envoi acquittée (C-13 → C-17) et le dépôt des lots sortants, les
accusés (C-12), le numéro officiel (C-11), la liste « à saisir » (C-18), la file des écarts et sa résolution, le
transport par API, la fraîcheur, et la publication des faits `liaison-assureur.*@1`.

## Suites (2026-12-07) — groupe C, unité U3 du relevé des demandes : santé bornée, codes des domaines, passation à D

Le relevé des demandes « → C » du 07/12 (lot 8 de C fini, 23/23) a laissé trois points ouverts sur ce dépôt : A:567
(STORY-908, défauts de supervision Kafka), B:1730 (codes des domaines du manifeste) et la question de son propriétaire
(D:1450, D:1550). Décisions de la session de groupe de C (`moneyvibes-apps-5b`), écrites ici.

- **D-984-11 — Numérotation : des suites de STORY-984, pas une story neuve.** Le changement de code tient en un fichier
  (et son test), la réponse à B est un amendement de spine, la passation n'a pas de code : une petite unité de demandes
  voisines (REGLES-DES-GROUPES §1.10, point 2), sur le dépôt que 984 a posé. Aucun identifiant n'est réservé : la marque
  haute (`STORY-1225`) ne bouge pas, et rien ne croise l'unité U1 de C (cabinet) qui tourne en même temps.
- **D-984-8 — `/health` borne son contrôle Kafka à 5 s (A:567, défaut 2).** `kafka.health.ts` attendait
  `admin.connect()` sans borne : broker absent, le client de Confluent ne rejette qu'au bout de ~30 s, au-delà du délai
  de la sonde. Patron des services du moteur (STORY-908, `DELAI_SANTE_KAFKA_MS` du fiscal) : la vérification (connexion
  admin puis `listTopics`) court contre une minuterie de 5 s ; à l'échéance, `down` avec « broker muet après 5000 ms
  (connexion ou métadonnées) » ; l'issue tardive est absorbée (jamais d'`unhandledRejection`), la minuterie est levée
  quand le broker répond, la déconnexion n'est plus attendue. Tests : broker muet ⇒ encore en cours à 4 999 ms, `down`
  à 5 000 ms ; broker qui répond ⇒ aucune minuterie restante.
  **Défaut 1 (« une relance ne peut pas réussir ») : absent de ce dépôt.** Les deux consommateurs prennent un
  consommateur **neuf** à chaque tentative (`demarrer()` appelle `this.kafka.consumer(…)` à chaque fois :
  `consommateur-sinistres.service.ts`, `consommateur-etat-publie.service.ts`) ; la preuve « Kafka coupé, puis relancé »
  ci-dessous le confirme.
- **D-984-9 — Les codes des domaines restent ceux des modules servis (B:1730) ; AD-2 est amendé.** Le manifeste garde
  `assurance.contrats`, `sinistres.dossiers` et `ged.documents-sinistres`. Un module **pont** (point d'échange unique
  d'un métier tenu par d'autres modules) déclare ses domaines sous le code du module qu'il sert ; ses objets restent les
  siens (`liaison-assureur.<objet>@<majeure>`, D-954-3). Amendement en ligne dans la spine de Connecteurs (AD-2, puce
  « Amendement (2026-12-07…) ») et renvoi dans le contrat de module (`domainesEchange`, `code`) : l'usage des spines est
  l'amendement daté dans l'AD, pas un ADR séparé. Conséquence : pas de 1.0.1 du manifeste, pas de recopie au catalogue.
  Rejeté : `liaison-assureur.<domaine>` (un code qui nomme le transport et non la donnée ; manifeste et catalogue à
  refaire pour rien).
- **D-984-10 — `prospera-liaison-assureur-service` et le dossier `contrats/assurance/` de `prospera-plateforme` passent
  à D.** Le domaine assurance est à D depuis le lot 6 (D-L6-3) ; C pouvait céder sur simple demande. La passation
  (journal de C, « Passations », → D du 2026-12-08) emporte D:1450 (le C-14 depuis `sinistres.evaluation.arretee@1`) et
  D:1550 (annexe E : C-10 sans documents, noms du jeu, garantie de `SIN-2026-9002`, générateur
  `contrats/assurance/demo/`). Aucune écriture dans `prospera-plateforme` : le dossier passe sans code.

### Livraison des suites (2026-12-08)

- `prospera-liaison-assureur-service` **#9** (`dev` **`5ba3256`**, fusion en rebase, arbre identique au SHA poussé
  `bd5c1f1`) : `kafka.health.ts` et son test (D-984-8).
- Unitaires (Node 24, `npx jest -w 2`) : **44 suites, 498 verts, 4 sautés, 0 rouge** ; e2e : **2 suites, 21 verts** ;
  lint 0 ; `tsc --noEmit` 0 ; build OK. Tests neufs : broker muet ⇒ encore en cours à 4 999 ms, `down` à 5 000 ms
  avec « broker muet après 5000 ms » ; broker qui répond ⇒ aucune minuterie restante.
- Pile `grp-c` (image runtime, `compose up`) : `healthy`, `/health` 200 en 0,18 s. **Kafka coupé** : 503 en 3,9 s
  (trois fois ; `kafka down`, `mongodb up`). **Kafka relancé** : `/health` 200 au bout de **9 s**, les deux groupes
  réabonnés (`liaison-assureur-service.sinistres`, `…etat-publie`) — la relance réussit, le défaut 1 est bien absent.
  Sur cette pile, le conteneur arrêté fait échouer le client vite (« Broker transport failure ») ; la borne de 5 s
  (broker muet) est prouvée par le test.
- Verrou Docker tenu 10 min (23:57 → 00:08), rendu par `trap` ; aucun conteneur `grp-c` restant.
- Docs : amendement d'AD-2 (spine de Connecteurs) et renvoi du contrat de module (D-984-9) ; journal de C
  (« État », « Dépôts tenus », « Passations » → D, « Réponses aux demandes reçues » : A:567, B:1730, D:1450, D:1550).
- Messages : à D (`moneyvibes-apps-e2`), la passation et son SHA ; à B (`moneyvibes-apps-62`), la réponse à 1730.
