# STORY-1287 : PaddleOCR dans document-service

Status: done — livré le 2026-12-19 (prospera-ocr-service #57, `dev` `b97c613`, preuves locales sans CI GitHub) ;
fiche écrite avant le code le 2026-12-17 (demande de l'utilisateur du 17/12)

**Demande :** l'utilisateur, 17/12 : « Intègre PaddleOCR, et intègre-le pour l'analyse des images et tout le processus.
Ajoute Qwen-VL et olmOCR comme note. » Étape 2 du socle « documents et lots »
(`coordination/socle-documents-et-lots-2026-12-17.md`).
**Épic :** EPIC-281 (CH-P3, automatisation de la saisie) · **Points :** 8 · **Groupe :** D (titulaire de
`document-service`, dépôt `prospera-ocr-service`).
**Dépôt :** `prospera-ocr-service`, worktree `_wt-d-document`, branche `MNV-1287` depuis `origin/dev` `66d38b3`.
**Dépend de :** rien. **Débloque :** les citations des étapes 3 et 4 du socle (extraction par règles, champs ambigus
lus par le modèle de langage), qui s'appuient sur les boîtes.

## Ce qui existait déjà

- `src/ocr/ocr-provider.ts` : l'abstraction (`extract`, `extractDetailed`, `verifierDisponibilite`), prévue pour
  changer de moteur « sans modifier aucun code métier, seule la liaison `{ provide: OcrProvider, … }` ».
- `tesseract-ocr.provider.ts` : Tesseract (`tesseract.js`, WASM, `fra` embarqué), couche texte d'un PDF lue sans OCR,
  PDF rendu page par page (`pdf-page-renderer.ts`), mots avec confiance 0..1, zone et page (`OcrDetailedResult`).
- Consommateurs : KYC (`extraction`, `extract`, confiance 0–100, seuil `OCR_MIN_CONFIDENCE` 40), pièces du dossier
  et pièces profil (`piece-extraction`, `profil-extraction`, `extractDetailed`, provenance par mot), lecteur de la GED
  (`ged/lectures/lecteur.ts`, `extract` page par page, `moteur` écrit en dur à `tesseract`).
- Aucun contrat publié (`contrat/schemas`, `contrat/consommes`) ne porte un résultat d'OCR : `provider` et `moteur`
  sont des chaînes libres en base et dans les réponses.

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Le sidecar** : `ocr-paddle/` dans le même dépôt : PaddleOCR (PP-OCR, modèle latin, langue `fr`, sur
  processeur) servi par une petite API HTTP interne (`GET /sante`, `POST /lire`), versions épinglées
  (`requirements.txt`), modèles téléchargés **à la construction de l'image** (aucun réseau au démarrage), utilisateur
  non root, son `Dockerfile` et son compose à part (profil `ocr-paddle`, `restart: "no"`, borne mémoire).
- **AC-2 — Le choix du moteur** : `OCR_PROVIDER=tesseract|paddle|auto` ; **Tesseract reste le défaut** de la story.
  `auto` (Q-D-59) : les images (photos, tickets) vont à Paddle, les PDF et les pages de PDF rendues par l'appelant
  (`source: 'page-pdf'`, lecteur de la GED) vont à Tesseract ; le repli de AC-3 ne change pas. Seule la liaison de
  `OcrModule` change ; aucun code métier ne connaît Paddle.
- **AC-3 — Le repli** : sidecar absent, en échec, hors délai ou pas prêt ⇒ la pièce est lue par Tesseract, le résultat
  porte `repli { de: 'paddle', cause }` et le journal le dit ; une image que Paddle juge illisible n'est **pas**
  rejouée (c'est la pièce, pas le service). Après un échec, Paddle n'est plus appelé pendant une pause courte.
- **AC-4 — Les boîtes** : le résultat porte le texte, la confiance, le provider **et les lignes** (texte, confiance,
  zone, page) ; `extractDetailed` rend aussi les **mots** (zone de chaque mot estimée dans sa ligne), pour que la
  provenance des champs (`provenance()`) marche à l'identique. Ajout compatible à `ocr-result.interface.ts` (champs
  facultatifs).
- **AC-5 — Les images** : JPEG, PNG, photos de téléphone : orientation EXIF appliquée, orientation de la page
  (0/90/180/270) et des lignes (classifieur d'angle) corrigées ; les zones rendues dans le repère de l'image **telle
  qu'affichée** ; grandes photos réduites avant lecture, zones remises à l'échelle d'origine.
- **AC-6 — Mesures** : mémoire du sidecar (au repos, en pointe) et temps par page mesurés ; mesure comparative
  Tesseract contre PaddleOCR (taux d'erreur par caractère, temps, confiance) sur les scans de test du dépôt
  (`scan-fixture.ts`, `assets/sample.png`), un ticket photographié de travers et une facture photographiée à 90°,
  fabriqués sans donnée réelle. Le tableau va dans cette fiche.
- **AC-7 — La GED dit le vrai moteur** : `moteur` d'une lecture = le provider réellement utilisé (`paddle`,
  `tesseract`, ou les deux joints si un repli survient en cours de document).

## Décisions retenues par défaut (contestables)

- **D-1287-1 — Un sidecar Python, pas un portage** : PaddleOCR n'a pas de binding Node maintenu ; un processus Python
  à part garde le service Node léger et laisse le moteur se remplacer sans toucher à Nest. API en bibliothèque
  standard (`http.server`), **une lecture à la fois** (mémoire bornée, file côté Nest par BullMQ), port interne 8866.
- **D-1287-2 — Versions** : le **trio** `paddleocr==3.2.0`, `paddlex[ocr-core]==3.2.1`, `paddlepaddle==3.2.0` (roues CPU
  de PyPI), Python 3.11, `numpy==1.26.4`, `pillow==11.3.0` ; la liste complète figée (`pip freeze`) est écrite dans
  l'image (`/app/versions.txt`). La paire 3.1.0 d'abord épinglée a échoué au premier build (18/12) : paddleocr 3.1.0 ne
  bornait pas paddlex, pip prenait paddlex 3.8.0 (`PaddlePredictorOption.__init__()` au préchauffage) ; paddleocr 3.2.0
  borne paddlex à 3.2.x.
- **D-1287-3 — Modèles** : PP-OCRv5 *mobile* (détection) et modèle de reconnaissance latin (`lang=fr`), téléchargés au
  build par un préchauffage ; le *server* (plus juste, 3 à 5 fois plus lent sur processeur) reste une variable
  (`PADDLE_DETECTION`, `PADDLE_RECONNAISSANCE`). Redressement de la page déformée (`UVDoc`) coupé par défaut
  (`PADDLE_DEPLIAGE=0`) : coûteux, à mesurer avant de l'ouvrir.
- **D-1287-4 — Le PDF reste rendu par Nest** : `PdfPageRenderer` rend chaque page, le sidecar ne reçoit que des
  images. La couche texte exploitable est lue sans OCR (provider `couche-texte`), comme Tesseract le fait déjà
  (étape 1 du socle).
- **D-1287-5 — Repli par document** : un échec du sidecar au milieu d'un PDF relit **tout** le document par
  Tesseract (un seul moteur par résultat, confiance homogène). 422 du sidecar (image illisible) ⇒ rejet, sans repli.
  Pause après échec : `OCR_PADDLE_PAUSE_MS` (60 s) ; délai par page : `OCR_PADDLE_DELAI_MS` (60 s).
- **D-1287-6 — Confiance** : Paddle rend 0..1 par ligne ; la confiance d'une page est la moyenne pondérée par le
  nombre de caractères, celle d'un document pondérée par le nombre de mots (comme Tesseract). `extract()` la rend à
  l'échelle 0–100 (chemin KYC inchangé). Paddle est souvent très sûr de lui, même faux : son seuil `unreadable` est
  une variable à part, `OCR_PADDLE_MIN_CONFIDENCE` (défaut : `OCR_MIN_CONFIDENCE`, 40), appliquée au moteur qui a
  réellement lu la pièce (Q-D-60). Les seuils des pièces du dossier (0,3) et des pages de la GED ne changent pas.
- **D-1287-7 — Mots dans une ligne** : la zone d'un mot est la part de la ligne au prorata de ses caractères (espaces
  compris). Approximation honnête pour une ligne horizontale ; elle sert à surligner et à citer, pas à mesurer.
- **D-1287-8 — Langue** : un modèle chargé au démarrage du sidecar (`PADDLE_LANGUE=fr`, le modèle latin lit aussi
  l'anglais) ; l'option `lang` d'un appel (code Tesseract) ne change pas le modèle Paddle et reste passée au repli.
- **D-1287-9 — Santé** : `verifierDisponibilite()` de Paddle vérifie la chaîne de repli (Tesseract et le rendu PDF) :
  le service sait lire tant que Tesseract le peut. L'état du sidecar se lit dans les journaux et dans `repli`.
- **D-1287-10 — Lancement** : compose à part (`ocr-paddle/docker-compose.yml`, profil `ocr-paddle`), jamais dans la
  pile par défaut ; `restart: "no"` ; `mem_limit` 2 Go (VM Docker de 7,6 Go sur ce poste).

## Questions au PO

- **Q-D-59 — choix du PO (Fable), 17/12, modifié** — Bascule par défaut sur Paddle en 1.0 ? Tesseract reste le défaut
  de la story. `OCR_PROVIDER` accepte `tesseract` (défaut), `paddle` et `auto` : en `auto`, les images (photos, tickets)
  vont à Paddle, les PDF rendus à Tesseract ; le repli de D-1287-5 ne change pas. **`auto` deviendra le défaut de la
  1.0** si, sur un échantillon réel de photos, Paddle fait **nettement moins d'erreurs** que Tesseract, en **10 s par
  page au plus** sur processeur et avec **2 Go au plus** pour le sidecar (chiffres à ajuster à la mesure) ; sinon
  `auto` reste optionnel.
- **Q-D-60 — choix du PO (Fable), 17/12, confirmé** — Seuil de confiance de Paddle : 40/100 jusqu'à la mesure, mais
  dans sa **variable à part**, `OCR_PADDLE_MIN_CONFIDENCE` (passer à 70 sans toucher au code). La valeur finale sort
  de la mesure par moteur de STORY-1288.
- **Q-D-61 — choix du PO (Fable), 17/12, confirmé** — Langues : français seul, `PADDLE_LANGUE=fr`, aucune autre langue
  en 1.0.
- **Q-D-62 — tranchée par l'utilisateur, 17/12** — Modèles qui lisent l'image directement (Qwen2.5-VL, Qwen3-VL,
  olmOCR) : le plan du lot 9 (§4.4) les citait pour la lecture des pièces. **Décision : une simple note, hors 1.0**
  (plusieurs minutes par page sur ce poste, sans carte graphique) ; à reconsidérer avec une carte graphique. Fable ne
  s'y prononce pas.

## Livraison du 2026-12-19

prospera-ocr-service #57 fusionnée en rebase (`dev` `b97c613`, arbre identique à la branche testée). Preuves sous le
verrou (`.reprise-groupe-D/travail-paddle.sh`, pile `grp-d-1287`) :
- **Construire** : tests Python dans l'image 28/28 ; image du sidecar 792 s, 2,33 Go ; préchauffage lu.
- **CI sur Node 24** : Kafka natif, lint, build 0 ; e2e 21/21 suites (308) ; unitaires 1863/1864. Le seul rouge,
  `src/openapi.spec.ts` (cliché), vient de l'étage `verification` du Dockerfile qui ne copie pas `openapi.json`
  (défaut déjà sur `dev`) ; la même spec passe sur le poste au SHA testé (7/7).
- **Mesurer** : sidecar prêt en 25 s (moteur en 20 s) ; mémoire 375 Mio au repos, pointe 1,35 Gio (`docker stats`),
  RSS de pointe 1,59 Go, sous la borne de 2 Go ; specs sur Node 24 104 passés ; repli réel (sidecar arrêté) vert :
  Tesseract lit, cause « délai dépassé » (le nom ne se résout plus). Avant : Python 28/28, mutations 11/11 (TypeScript)
  et 4/4 (Python).

**Mesure comparative (AC-6)**, pièces fabriquées sans donnée réelle, erreur par caractère (texte normalisé) :

| Pièce | Tesseract : erreur / ms / confiance | PaddleOCR : erreur / ms / confiance / lignes |
|---|---|---|
| scan de constat (PDF, JPEG 85) | 0,000 / 2674 / 0,92 | 0,000 / 7637 / 0,96 / 9 |
| sample.png (scan de livre) | 0,003 / 1250 / 0,90 | 0,006 / 3080 / 0,96 / 8 |
| ticket de travers (4°, JPEG 60) | 0,018 / 1114 / 0,89 | 0,083 / 4282 / 0,98 / 16 |
| facture tournée à 90° (JPEG 75) | **0,824** / 2077 / 0,25 | **0,048** / 3948 / 0,97 / 16 |

Lecture : sur un scan droit, Tesseract fait aussi bien, deux à trois fois plus vite ; PaddleOCR l'emporte nettement sur
la photo tournée (angle 90 détecté ; zones rendues dans le repère de la photo, titre à droite, AC-5 vert). Paddle se dit
sûr de lui même quand il se trompe (0,98 sur le ticket à 8 % d'erreur) : le seuil à part de Q-D-60 est justifié. Critères
de Q-D-59 pour faire d'`auto` le défaut : temps (≤ 10 s par page, 3 à 8 s ici) et mémoire (≤ 2 Go) tenus ; l'avantage en
erreurs reste à prouver sur un **échantillon réel** de photos (STORY-1288).

## Preuves attendues

- Sans Docker : tests unitaires du provider contre un sidecar simulé (serveur HTTP local : réponse, 422, 503, refus de
  connexion, délai), du découpage en mots et de la configuration ; tests Python des fonctions pures du sidecar
  (rotation, échelle, lignes) ; `tsc`, lint des fichiers touchés ; mutations sur la logique neuve.
- Sous le verrou (`.reprise-groupe-D/travail-paddle.sh`, pile `grp-d-1287`) : construction de l'image du sidecar,
  `GET /sante`, mesure comparative par le provider réel (Node 24, étage `verification`), mémoire par `docker stats`,
  repli prouvé sidecar arrêté, `down -v`.
