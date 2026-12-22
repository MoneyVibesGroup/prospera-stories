# STORY-1271 : La lecture d'une pièce que l'OCR ne lit pas — un modèle de vision, une confiance par champ, rien sans confirmation

Status: done (2026-12-21, ia-service #36, dev `98d666e` ; plateforme #67, `contrats-ia-v9`) — **poste 2** (règle §1.11) ; lot 10 de B, n° 15 (`coordination/PLAN-LOT-9-2026-12-08.md`
§4, ligne 15), prise par le poste 2 (décision de l'utilisateur du 19/12). PR de code **`prospera-ia-service` #24** (base `dev`,
tête `4c46ae8`, NON fusionnée), à intégrer par le poste 1. Suivie par **STORY-1207** (D, `document-service`), codée juste après.

**Épic :** EPIC-250 (« lire, classer, contrôler ») · FR-99 (la lecture d'une pièce extrait, classe et pré-remplit, sans jamais
valider ni rejeter), FR-145 (un modèle de vision sous le même contrat) · spines AD-24, AD-25, AD-26, AD-27, AD-31, AD-41.
**Dépôt :** `prospera-ia-service` (module propre `src/modules/ia/lecture-piece/`, copie épinglée du fichier daté dans
`src/vendor/lecture-piece/`, **ajouts** à la passerelle : voir « Ce que la passerelle gagne »). **Points :** 8.
**Dépend de :** STORY-1246, 1247, 1248, 1268 (fusionnées). **Attendue par :** STORY-1207 (D, `document-service`) puis FE-172,
partie « assistant » (D) : « Faire lire par l'assistant ».
**Sources :** `epics-ia-commune-2026-11-13.md` (EPIC-250, FR-99, FR-145, AD-31) ; plan du lot 9 §4 lignes 15 et 451, CH-P3 ;
`coordination/analyse-ia-maquette-2026-12-17.md` (ligne « pièce que l'OCR ne lit pas ») ; `frontend-stories/FE-172.md`
(point 6, AC-3) ; arbitrages du PO du 17/12 (points 6 et 7 : modèle par capacité, images hors instance seulement sur
déclaration explicite) ; `document-service` relu sur `origin/dev` (`piece-extraction`, `PieceDocumentType`, parseurs
`facture` et `capture-transaction`) ; STORY-1268 (passerelle), 1247 (garde-fous), 1248 (`rienAProposer`).

---

## Pourquoi

`document-service` lit une pièce avec Tesseract : il ne lit pas un PDF, il lit mal une photo de travers, une écriture
manuscrite ou un ticket froissé. Aujourd'hui la pièce que l'OCR ne lit pas reste **à saisir à la main**, et le contrat de
saisie (FE-149) ne sait même pas la nommer. Un modèle de vision (un modèle de langage qui regarde l'image) peut lire une
partie de ces pièces. Mais le risque est connu : **un chiffre inventé** sur un montant. La story fait donc la lecture
**sous le contrat commun de l'IA** : une proposition, des champs d'une liste fermée, une confiance par champ, la citation
de l'endroit lu, et jamais une écriture : l'humain confirme (fait `ia.proposition.decidee@1`, AD-41). Un champ que le
modèle n'a pas lu n'est pas deviné ; sans modèle de vision, la capacité le dit (état nommé), elle ne plante pas.

## Ce qui existait déjà (relu avant la fiche)

- **`document-service`** (`modules/piece-extraction`) : OCR Tesseract ; deux types, `FACTURE` (champs `date`, `montantHT`,
  `montantTVA`, `montantTTC`, `fournisseur`, `numeroFacture`, `nifEmetteur`) et `CAPTURE_TRANSACTION` (`date`, `montant`,
  `sens`, `tiers`, `reference`) ; chaque champ `{ valeur (chaîne normalisée), confiance 0..1, zone?, brut }` ; dates
  `AAAA-MM-JJ`, montants en XOF nominal sans espace (`"12500"`, `"12500.50"`), sens `ENTREE` | `SORTIE` ; statuts de la
  pièce `EN_COURS` / `PRETE` / `ECHEC` sous 0,3 de confiance globale. **Les clés et les formats sont repris tels quels.**
- **La passerelle de langage** (1268, 1247) : `client.ts` (`fetch` natif, seul fichier qui ouvre une connexion vers un
  modèle), `PasserelleDeLangage.rediger` (masquage, ligne `ENVOI_PASSERELLE` acquittée AVANT l'appel, `RESULTAT_PASSERELLE`
  liée, échec fermé, santé implicite, `chiffresNonSources`). Texte seulement : **aucune forme d'appel « image »**, un seul
  modèle par service (`LLM_MODEL`).
- **Le port** (1246, 1248) : la règle `fiche.regle(donnees)` est **pure et synchrone** ; `fiche.langage` demande une
  rédaction **après** la règle. Une lecture d'image doit venir **avant** la règle (la règle valide ce que le modèle a lu).
- **Les arbitrages du 17/12** : point 6 (`ia.passerelle.modele.<capacite>` devient un AC de 1271) ; point 7 (un champ de
  texte libre et une image de pièce ne sortent de l'instance que sur **déclaration explicite**, sinon repli).

## Contrat annoncé avant le code (« ⚠ Contrats » du journal de B, 19/12)

**Aucun contrat de plateforme, aucune route, aucun fait Kafka, aucun manifeste, aucun code neuf** (`codes-ia.json` reste
v4/v5/v6, `contrats-ia-v6`). La capacité est **`piece/lecture@1`** (famille `lecture-pieces`, origine `LANGAGE`, niveau
`EXTRACTION`, maturité `N0`, `NON_ENGAGEANT`, `effets: []`, droit `ia:capacite:consulter`). Elle passe par le **port
unique** quand 1248 l'inscrira (ligne au pack cabinet, module consommateur `comptabilite`, à confirmer par B) ; rien n'est
servi avant. **Capacité sur le chemin du port, par `POST /api/v1/ia/{organisationId}/propositions`** (aucune route neuve).

- **Entrée** (`donnees`, trois champs déclarés, tous facultatifs sauf qu'il faut au moins `texte` ou `images`) :
  - `typePiece` : `FACTURE` | `CAPTURE_TRANSACTION`. Absent : l'assistant **classe** la pièce (FR-99) ; type reconnu hors
    liste ⇒ `TYPE_INCONNU`.
  - `texte` : le texte que l'OCR a lu (même partiel, même mauvais), **fourni par `document-service`**, ≤ 20 000 caractères.
  - `images` : de 1 à 3 pages `{ mime: "image/png" | "image/jpeg" | "image/webp", base64: "<sans préfixe data:>" }`,
    **chacune ≤ 500 000 octets décodés** (≈ 667 000 caractères), fournies par `document-service` (un PDF sans couche texte
    est rendu en images **par `document-service`**, le service d'IA ne lit jamais un PDF ni ne va chercher un fichier).
  - Toute clé de plus ⇒ `422 ENTREE_NON_DECLAREE` (le port, 1246). Texte et images absents ⇒ `RIEN_A_PROPOSER` /
    `PIECE_SANS_CONTENU`. Valeur hors forme ⇒ `RIEN_A_PROPOSER` / `ENTREE_INVALIDE` (jamais une lecture par défaut).
  - **Le corps de la demande** dépasse la limite de 100 Ko de Nest : le service la porte à **2,5 Mo** (voir D-1271-9).
- **Sortie** (`contenu`) : `lecture` (`lecture-piece@0`), `versionReferentiel`, `statutReferentiel` (« AMORCE »),
  `avertissement`, `portee: "PRE_REMPLISSAGE"`, `aConfirmer: true` (**aucun champ n'est validé**, la valeur n'est jamais
  écrite par l'IA), `typePiece` `{ code, libelle, origine: "DEMANDE" | "ASSISTANT" }`, `entree` `{ images: n, texte: bool }`
  (jamais le contenu), `seuils` `{ sur: 0.8, aRelire: 0.5 }`, `champs[]` **un élément par champ de la liste fermée du
  type, dans l'ordre du fichier**, `{ code, libelle, statut: SUR | A_RELIRE | NON_LU, valeur: <chaîne normalisée> | null,
  confiance: 0..1, brut?, citation?, motif? (ABSENT | CONFIANCE_BASSE | SANS_CITATION | FORMAT_INVALIDE |
  ECART_ARITHMETIQUE), phrase }`, `synthese` `{ champs, lus, surs, aRelire, nonLus, confiance }`, `controles[]` `{ code:
  "HT_TVA_TTC", resultat: COHERENT | ECART | NON_VERIFIABLE, ecart? (calculé par la règle, valeur absolue), phrase }`,
  `ecartes` `{ champsHorsListe: n }` (le nombre de clés écartées, jamais leur nom).
  `explication.regleAppliquee` = « Règle » + code `lecture-piece` ; `sources[]` = un `{ type: "piece", ref: "<champ>",
  extrait: <citation> }` **par champ lu** ; `provenance.versionLangage` = le **modèle** qui a lu (jamais `null` quand une
  proposition est rendue) ; `confiance` = moyenne des champs lus, arrondie à 0,01.
- **Sans lecture** : la règle rend `rienAProposer("<CODE> : <phrase>")`, donc l'état `RIEN_A_PROPOSER` (200) avec `motif`,
  rien de stocké, **aucune erreur**. Codes : `PASSERELLE_INACTIVE`, `MODELE_DE_VISION_ABSENT`, `TRANSFERT_NON_DECLARE`,
  `SANTE_IMPLICITE`, `MODELE_INDISPONIBLE`, `DELAI_DEPASSE`, `REPONSE_INVALIDE`, `JOURNAL_INDISPONIBLE`,
  `PIECE_SANS_CONTENU`, `ENTREE_INVALIDE`, `TYPE_INCONNU`, `PIECE_ILLISIBLE` (aucun champ lu avec assez de sûreté : la
  pièce est mise de côté, le lot continue).
- **Pour STORY-1207 (D)** : voir la section « Ce que 1207 doit savoir ».

## Ce que la passerelle gagne (ajouts au plus petit, à signaler à B)

Rien n'est renommé ni retiré ; tout est en ajout :

1. `passerelle/client.ts` : `MessageDeLangage.content` accepte aussi une liste de parties (`text`, `image_url`) ;
   `pourLeModele(modele, delaiMs)` rend le même client pour **un autre modèle** du même serveur (même adresse, même clé).
2. `passerelle/configuration.ts` : un champ facultatif `parCapacite` lu de **`LLM_MODELES_CAPACITES`** (JSON fermé) :
   `{ "piece/lecture@1": { "modele": "…", "region"?: "…", "delaiMs"?: n, "vision": true, "horsInstanceDeclare"?: bool } }`
   (D-1268-2 : le modèle **par capacité**). Même serveur et même clé que `LLM_BASE_URL` ; aucune clé d'API dans le JSON.
3. `passerelle/passerelle.service.ts` (et `passerelle/lecture.ts`, les formes) : `PasserelleDeLangage.lire(demande)` (ne lève jamais) : modèle de la capacité,
   déclaration de transfert, santé implicite sur le texte, masquage du texte, ligne `ENVOI_PASSERELLE` acquittée AVANT
   l'appel (taille, empreinte, nombre d'images : **jamais le contenu**), appel, ligne `RESULTAT_PASSERELLE` liée.
4. `capacites/fiche.ts` : champ facultatif `vision` de la fiche (la lecture, appelée **avant** la règle) ;
   `propositions/port.service.ts` : si la fiche a `vision`, la règle reçoit ce que la lecture a rendu et la proposition
   garde le modèle dans `provenance.versionLangage`. Une fiche sans `vision` passe exactement comme avant.
5. `main.ts` : la limite du corps JSON à 2,5 Mo.

## Le fichier daté (amorce : `referentiels/lecture-piece-togo.json`, `lecture-piece@0`, 2026-12-19)

Les types de pièce et **la liste fermée de leurs champs** (code, libellé, genre : `DATE`, `MONTANT`, `TEXTE`, `REFERENCE`,
`IDENTIFIANT_FISCAL`, `ENUM`), les seuils de confiance (0,8 et 0,5), les limites d'entrée, les phrases par statut, par motif
de champ, par cohérence et par motif de non-lecture. **Aucun chiffre dans un texte.** Le code ne connaît que le format de
chaque genre.

## Ce qui doit être vrai à la fin

1. **Champs fermés** : le modèle rend un champ qui n'est pas dans la liste du type ⇒ il est **écarté** (compté, jamais
   rendu) ; la sortie a toujours **exactement** les champs de la liste, dans l'ordre du fichier.
2. **Une confiance par champ, bornée** : chaque champ porte `confiance` dans [0 ; 1] ; une confiance hors borne ou non
   numérique ⇒ champ `NON_LU` ; le statut se déduit **seulement** des seuils du fichier (≥ 0,8 `SUR`, ≥ 0,5 `A_RELIRE`,
   en dessous `NON_LU`).
3. **Illisible = non lu, jamais inventé** : un champ `null`, absent, sous le seuil, sans citation ou au mauvais format est
   `NON_LU` avec `valeur: null` et son motif ; la valeur d'un champ `NON_LU` n'est **jamais** rendue ni stockée.
4. **Aucun champ n'est validé seul** : `portee: "PRE_REMPLISSAGE"`, `aConfirmer: true`, `NON_ENGAGEANT`, `effets: []` ;
   la proposition naît `PROPOSEE` et ne change de statut que par `ia.proposition.decidee@1` ; aucune route n'écrit un statut ;
   l'IA ne valide ni ne rejette la pièce (FR-99).
5. **La citation est obligatoire** : sans citation de l'endroit lu, le champ est `NON_LU` ; une source par champ lu.
6. **Aucune valeur recalculée** : la cohérence `HT + TVA = TTC` **signale** un écart (`ECART`, valeur absolue de
   l'écart) et **plafonne** à `A_RELIRE` les trois montants ; elle ne corrige ni ne complète aucun montant.
7. **Pas de modèle de vision = un état nommé** : sans passerelle (`PASSERELLE_INACTIVE`) ou sans entrée de la capacité
   (`MODELE_DE_VISION_ABSENT`) : `RIEN_A_PROPOSER` avec le motif, **aucune connexion ouverte**, aucune erreur.
8. **L'image ne sort de l'instance que sur déclaration explicite** : modèle hors de l'instance sans
   `horsInstanceDeclare` ⇒ `TRANSFERT_NON_DECLARE`, ligne `REFUS_PASSERELLE` au registre, **aucun octet n'est parti** ; texte
   de santé implicite vers un modèle hors de l'instance ⇒ `SANTE_IMPLICITE`.
9. **Journal avant l'envoi, rétention zéro** : la ligne d'envoi est acquittée avant l'appel (sinon rien ne part,
   `JOURNAL_INDISPONIBLE`) ; ni l'image, ni le texte, ni les valeurs lues ne sont journalisés ni gardés (taille, empreinte,
   nombre d'images seulement) ; la proposition ne garde que les champs lus.
10. **Entrée fermée** : clé hors liste (port), type inconnu, image au mauvais format ou trop grosse, plus de trois pages,
    texte trop long ⇒ `ENTREE_INVALIDE` ; ni texte ni image ⇒ `PIECE_SANS_CONTENU` ; un état nommé, jamais une lecture.
11. **Isolation par organisation** : la proposition est rendue et lue dans l'organisation de l'appelant (port, 1246) ; le
    journal de la passerelle est celui de l'organisation ; le module ne garde aucun état entre deux appels.
12. **Fichier épinglé, échec fermé** : copie à l'octet, empreinte vérifiée au démarrage (`REFERENTIEL_ALTERE`) ; un fichier
    dont un texte contient un chiffre, une variable ou un genre inconnu, ou dont les types ne portent pas les champs de
    `document-service`, est refusé au chargement.

## Décisions retenues par défaut (contestables)

- **D-1271-1** — **Une seule capacité, `piece/lecture@1`**, qui lit le texte ET les images (le texte seul marche : un
  modèle de vision lit aussi du texte). Le type de pièce est **fourni** ou **classé** par l'assistant (FR-99). Famille
  `lecture-pieces`, module consommateur `comptabilite` (le dossier et ses pièces), à confirmer par B à l'inscription.
- **D-1271-2** — **Champs, clés et formats = ceux de `document-service`** (`date`, `montantHT`…, chaîne normalisée) : D
  écrit les valeurs lues là où il écrit déjà celles de Tesseract, sans table de correspondance.
- **D-1271-3** — **Modèle par capacité** (AC du point 6 du PO) : variable `LLM_MODELES_CAPACITES` (JSON fermé), même serveur
  et même clé que la passerelle. Une capacité sans entrée n'a **pas** de modèle de vision : le modèle de langage du service
  n'est pas supposé voir. Le registre des paramètres (lot 11) reprendra la clé `ia.passerelle.modele.<capacite>`.
- **D-1271-4** — **Déclaration de transfert** (point 7 du PO) : une image n'est envoyée à un modèle **hors de l'instance**
  que si l'entrée de la capacité porte `horsInstanceDeclare: true` (geste explicite de l'exploitant, jamais par défaut) ; en
  local (modèle de l'instance), aucune déclaration n'est nécessaire. Provisoire : la déclaration viendra du pack au lot 11.
- **D-1271-5** — **Le texte part masqué** (`TEXTE_LIBRE` : courriels, téléphones) ; l'**image ne peut pas être masquée** :
  c'est la raison de D-1271-4. La santé n'est vérifiable que sur le texte (`SANTE_IMPLICITE`) ; une pièce médicale sans
  texte lisible ne se détecte pas : en EN_LIGNE, la déclaration est donc le garde-fou (Q-PO-1271-3).
- **D-1271-6** — **Pas de `chiffresNonSources`** sur la lecture : le nombre vient de l'image, que la passerelle ne peut pas
  comparer. Les gardes sont : format du genre, citation obligatoire, cohérence arithmétique qui plafonne, seuils, champs
  fermés, et la confirmation humaine (AD-26 appliqué par la règle, pas par le contrôle de la passerelle).
- **D-1271-7** — **Une confiance du modèle n'est pas une probabilité** : le statut est dit « À relire » dès 0,5, jamais
  « validé » ; le seuil `sur` n'ouvre aucune écriture automatique (`aConfirmer: true` toujours).
- **D-1271-8** — **Pièce illisible = état, pas erreur** : aucun champ lu ⇒ `PIECE_ILLISIBLE` (200) ; le lot de `document-service`
  continue (FR-99, « sans arrêter le lot »).
- **D-1271-9** — **Corps JSON à 2,5 Mo** (`main.ts` ; un corps plus gros rend `413`, et non `ERREUR_INTERNE` : `contrats/filtre-des-codes.ts`) : trois images de 500 Ko en base64 ; la limite par défaut de Nest
  (100 Ko) refuserait toute image. Elle vaut pour tout le service (la route est gardée par jeton ; une limite par route
  demanderait de sortir du cadre de Nest) ; à relire en revue de sécurité (Q-PO-1271-4).
- **D-1271-10** — **Une page par image, trois au plus** : `document-service` réduit chaque page (grand côté ≤ 1 600 px, JPEG,
  ≤ 500 Ko). L'IA ne redimensionne rien et ne lit aucun PDF (AD-31).
- **D-1271-11** — **Pas de route REST de lecture** : l'écran et `document-service` passent par le port (AD-4).
- **D-1271-12** — **Aucune base d'apprentissage** : la correction humaine d'un champ reste celle de STORY-1288 (D) ; ici, la
  décision (`CORRECTE`, `INCORRECTE`, `VALEUR_CORRIGEE`) est seulement celle de tout le catalogue.
- **D-1271-13** (intégration, poste 1) — **Portée `DOSSIER`** (champ obligatoire des fiches depuis `contrats-ia-v7`) : la pièce est
  celle d'un dossier ; sans `dossierId`, `422 DOSSIER_REQUIS`, et rien ne part vers le modèle (test par le port, mutation rouge).
- **D-1271-14** (intégration) — **Le vrai modèle de vision reste une preuve à faire** : tenté dans la passe exclusive (Ollama 0.5.7 de
  la pile, `moondream` 1,7 Go, sur processeur, une facture JPEG de 41 Ko) par la passerelle du service ; l'image est partie (ligne
  `ENVOI_PASSERELLE` acquittée avant l'appel), le modèle a rendu HTTP 500 après 105 s ⇒ `RIEN_A_PROPOSER` / `MODELE_INDISPONIBLE`,
  ligne `RESULTAT_PASSERELLE` liée, image jamais au registre. Le repli nommé est prouvé ; la lecture réelle et la mesure des seuils
  (Q-PO-1271-5) attendent un modèle plus fort (`qwen2.5vl` ou `gemma3`, Ollama ≥ 0.6) sur une machine qui le tient.
- **D-1271-15** (intégration) — **Délai** : `LLM_MODELES_CAPACITES[…].delaiMs` doit rester sous `IA_REPONSE_DELAI_MAX_MS` (10 s par
  défaut) ; un modèle de vision sur processeur en demande plus de 100. Pas de changement ici : l'exploitant relève la borne du port
  avec le modèle, et 1207 appelle hors du chemin de l'utilisateur (lot de pièces) ; `DELAI_DEPASSE` reste un état nommé.

## Questions au PO (avec leur défaut)

- **Q-PO-1271-1** — Qui relit la liste des champs et les phrases de la lecture avant qu'un cabinet les montre ? **Défaut** :
  un expert-comptable ; le fichier reste une amorce, sa version est dite dans chaque lecture.
- **Q-PO-1271-2** — D'autres types de pièce (bon de commande, relevé bancaire, bulletin de paie, pièce d'identité d'une
  société) ? **Défaut** : non ; deux types, ceux que `document-service` sait déjà lire. Un type de plus = une ligne du fichier
  daté et ses champs, sans code.
- **Q-PO-1271-3** — Le modèle de vision, hébergé chez Money Vibes pour les cabinets en ligne : l'envoi des pièces est-il
  déclaré pour tous, ou cabinet par cabinet (accord du client) ? **Défaut** : non déclaré (`horsInstanceDeclare` absent) :
  la lecture n'est servie qu'avec un modèle sur l'instance, jusqu'à la décision du PO et de la revue juridique.
- **Q-PO-1271-4** — La limite de 2,5 Mo vaut-elle pour tout le service ? **Défaut** : oui, la route est derrière le jeton.
- **Q-PO-1271-5** — Le seuil « sûr » à 0,8 et « à relire » à 0,5 (FE-172) : à confirmer après la première mesure sur de vraies
  pièces (la preuve avec un vrai modèle est celle du poste 1). **Défaut** : ceux de FE-172, fichier daté modifiable.

## Ce que 1207 doit savoir (STORY-1207, D, `document-service`)

- **Contrat d'appel** : quand Tesseract rend `ECHEC` (ou sous 0,3), `document-service` appelle le port avec un jeton de
  l'utilisateur : `POST /api/v1/ia/{organisationId}/propositions`, `module: "comptabilite"`, `capacite: { secteur: "piece",
  code: "lecture", majeure: 1 }`, `vocabulaire`, `objetRef: { type: "piece", id }`, `dossierId`, `cleIdempotence` ≥ 8
  caractères (une par pièce et tentative), `versionParametres: "lecture-piece@0/2026-12-19"`, `donnees` = `{ typePiece?, texte?
  (ce que l'OCR a lu), images? (≤ 3 pages JPEG ≤ 500 Ko, base64) }`. Le PDF est rendu en images **par `document-service`**.
- **Forme de la réponse** : `200 { proposition }` (champs de `contenu.champs[]` : `valeur` normalisée au format de
  `piece-extraction`, `statut`, `confiance`, `citation`) à écrire comme champs **proposés**, jamais validés ; `200 { etat:
  "RIEN_A_PROPOSER", motif: "<CODE> : …" }` ⇒ la pièce reste à saisir (`PIECE_ILLISIBLE` : mise de côté, le lot continue ;
  `MODELE_DE_VISION_ABSENT` ou `PASSERELLE_INACTIVE` : « La lecture par l'assistant n'est pas encore disponible ») ;
  `200 { etat: "CAPACITE_BIENTOT" | "NON_INSTALLE" }` ; `422 ENTREE_NON_DECLAREE` ; `403 IA_NOT_ENTITLED`. La décision
  de l'humain se dit par le fait `ia.proposition.decidee@1` (consommé par `document-service` ou le front).

## Ce que 1271 ne fait pas

- **Aucun écran** (FE-172, partie « assistant », est à D) ; aucune route REST ; aucun fait ; aucune écriture comptable ;
  aucun entraînement ; aucune lecture d'un PDF ni d'un fichier ; aucune correction apprise (STORY-1288).
- **Aucune preuve avec un vrai modèle** : la preuve avec un vrai modèle (Docker Model Runner) est celle du poste 1 ; ici un
  faux serveur compatible OpenAI.

## Livraison (poste 2)

**PR de code** : `prospera-ia-service` **#24** (`MNV-1271`, tête `4c46ae8`, base `dev`, **NON fusionnée**). Aucun Docker, aucun vrai
modèle : un faux serveur compatible OpenAI (`test/ia/faux-vision.ts`).

**Livré**
- Module propre `src/modules/ia/lecture-piece/` : `referentiels.ts` (chargeur du fichier daté, échec fermé), `regles.ts` (entrée
  fermée, consigne, formats, validation champ par champ), `lecture-piece.service.ts` (`lireLaPiece` avant la règle, `proposer`
  la règle pure), `fiche.ts` (`ficheLectureDePiece`), `lecture-piece.module.ts`. Fichier daté `lecture-piece@0` copié à l'octet
  dans `src/vendor/lecture-piece/` (`ORIGINE.json`, commit `9c4cee75`).
- Ajouts à la passerelle et au port, tous en ajout : `client.ts` (`content` en parties, `pourLeModele`), `configuration.ts`
  (`LLM_MODELES_CAPACITES`), `passerelle/lecture.ts` + `PasserelleDeLangage.lire`, `capacites/fiche.ts` (`vision`),
  `port.service.ts` (lecture avant la règle), `main.ts` (corps 2,5 Mo), `contrats/filtre-des-codes.ts` (413). `ia.module.ts` :
  `imports: [ModuleLecturePiece]`.
- **Écart de contrat constaté au code** : la famille du catalogue est **`lecture-pieces`** (liste fermée de
  `proposition.schema.json`), non `lecture-piece` : le port refusait la proposition (`proposition hors contrat`) ; corrigé.

**Preuves** (Node 25 local ; la CI et le poste 1 jouent Node 24)
- eslint `{src,test,scripts}` 0, `tsc --noEmit` 0, `nest build` 0.
- jest : 25 suites passées (2 sautées), **431 verts / 74 sautés** ; **50 tests de 1271** (47 dans `lecture-piece/` : 36 unitaires et
  11 par le port, plus 3 sur la limite du corps JSON dans `test/contrat/corps-json.spec.ts`), balayage de la CI sans faute.
- Mutations : **19/19 rouges** (`_wt-p2-mut1271.py`) : champ hors liste compté et rendu, confiance non bornée, seuil d'écart, champ
  sans citation, plafond d'écart arithmétique, entrée vide, signature d'image, `aConfirmer`, modèle de vision absent, transfert non
  déclaré, santé implicite, isolation par organisation, modèle de la capacité, image non envoyée, texte non masqué, échec ouvert du
  journal, clé inconnue de `LLM_MODELES_CAPACITES`, limite du corps JSON.
- Montré par les tests : image et texte jamais au registre ni dans la proposition (rétention zéro) ; aucune connexion sans modèle
  de vision ; rien ne part sans déclaration vers un modèle hors de l'instance ; ligne d'envoi acquittée avant l'appel ;
  `HT + TVA ≠ TTC` signalé et jamais corrigé ; une fiche sans `vision` passe comme avant.

**Reste au poste 1** : `docker compose up` (câblage de `ModuleLecturePiece`) ; `test/mongo` et `test/pile` ; suites Kafka ;
**un vrai modèle de vision** (Docker Model Runner : poser `LLM_MODELES_CAPACITES={"piece/lecture@1":{"modele":"…","vision":true}}`,
mesurer les seuils 0,8 et 0,5 sur de vraies pièces, Q-PO-1271-5) ; inscription de `ficheLectureDePiece(service)` et de la ligne
`piece/lecture@1` (module `comptabilite` à confirmer) au pack cabinet après 1248 ; clause C11 du manifeste `comptabilite` (C) ;
rebase (`ia.module.ts` : même ligne que #13, #19, #20, #21, #22).

## Intégration par le poste 1 (2026-12-21)

- **PR** : ia-service #36 (dev `98d666e`), qui remplace #24 du poste 2 (rebasée sur `dev` 204646f, commit d'origine gardé `b2239a6`,
  #24 fermée) ; plateforme #67 (dev `0927753`, étiquette `contrats-ia-v9`), annoncée avant la fusion (stories #1690).
- **Câblage** : conflit `ia.module.ts` résolu en passant par `capacites-fabriquees.ts` (ligne `ModuleLecturePiece`, `ServiceLecturePiece`,
  `ficheLectureDePiece`) ; `ia.module.ts` inchangé. Pack cabinet 2026.4 : `piece/lecture@1`, module `comptabilite` (D-1271-1 confirmé),
  **`BIENTOT` jusqu'à la clause C11** de ce module (→ C) ; copies épinglées `contrats-ia-v9` ; `LLM_MODELES_CAPACITES` passé aux deux
  profils de `docker-compose.yml`. Tests suivis : catalogue, démarrage, port (ligne BIENTOT : `CAPACITE_BIENTOT`, rien ne part ;
  `DOSSIER_REQUIS`), suite de contrat (pack 2026.4).
- **Preuves** (sans CI GitHub ; passe Docker exclusive, deux prises : 23:12 → 23:23, 23:27 → 23:30) : étage `verification` = la CI
  (binaire Kafka, lint, typecheck, build, jest) **830 réussis, 76 sautés, 0 échec** ; deux profils sains, `ia-local` sans port ;
  contrat HTTP **33/33** contre les deux conteneurs ; `test/mongo` + `test/pile` **74 réussis, 0 échec** ; plateforme 990/990.
  Local (Node 24) : jest ciblé 71/71, port 16/16, contrat en processus 30/30. Vrai modèle de vision : D-1271-14.
- **Pour 1207 (D)** : rien ne change dans ce qui est lu ; `dossierId` obligatoire, `CAPACITE_BIENTOT` jusqu'à la clause C11, délai
  (D-1271-15). Ligne « → D » dans le journal de B.
- **1272** (ia #25) peut s'intégrer : le crochet `verifier` de la passerelle s'ajoute sur ce `dev`.
- **Arbitrage du PO du 22/12 (point 1, D-1271-14)** : la ligne `piece/lecture@1`, passée `EN_SERVICE` au pack 2026.5, repasse `BIENTOT` au pack 2026.10 (`contrats-ia-v17`) : elle n'est servie à aucun cabinet avant une vraie lecture sur un vrai modèle de vision, à retenter au lot 11.
