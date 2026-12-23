# STORY-1104 : Le projet financé — pro forma, frais annexes, apport, montant demandé calculé, et le contrat des documents du dossier

Status: done — **livrée le 2026-12-01** (bilan #198, `dev` `7835d04`). Créée le 2026-11-21 à la demande de l'utilisateur, après validation de la maquette de FE-140
(PR #741). **Placée au lot 8, groupe C, n° 5** (`PLAN-LOT-8-2026-11-27.md` §3.1) ; mise à jour le 2026-12-01 avant le code
(D-1104-12 → 22, plus bas).

**Service :** `prospera-bilan-service`, module `financement` (dossier `src/modules/financement`, à C au lot 8) ·
`document-service` est **à D** au lot 8 : ce que 1104 lui demande s'écrit « → D » (D-1104-14) · **Points :** 5
**Dépend de :** STORY-1083 et STORY-1084 (livrées).
**Débloque :** STORY-1105, 1106, 1110, 1111 (le coût, l'apport et la date d'acquisition), STORY-1085 (la pièce « pro forma »,
le contrat des documents), FE-152.
**Écran :** FE-152 (étape 1 « Le projet » de l'onglet Financement).
**Suite :** STORY-1105.

---

## Pourquoi

Aujourd'hui le dossier de financement porte un `objet` et un `montant` saisis à la main (STORY-1083). Dans la vraie vie, un
expert-comptable monte le projet à partir d'une **facture pro forma** du fournisseur : le matériel, le prix, la date, la
durée de validité. La banque finance le **TTC** et refuse un pro forma périmé. Le client met un **apport** ; la banque
prête le reste.

**Décisions de l'utilisateur (20-21/11), reprises telles quelles :**
- le pro forma est **obligatoire et bloquant** pour un achat de matériel (investissement, crédit-bail) ; sans objet pour un
  crédit de trésorerie ;
- le montant est **TTC**, retenu partout (coût, montant demandé, gage, investissement du plan) ;
- **partout où c'est déposer, ce sont des boutons d'upload** (sélecteur de fichier et glisser-déposer) ; **tout ce qui est
  généré, et tout fichier déposé, se voit dans l'application avant tout téléchargement** (« Voir »).

Cette story pose donc le projet, **et le contrat des documents du dossier** (dépôt, aperçu, historique) que toutes les
autres stories du parcours réutilisent : il n'existe qu'un seul chemin de dépôt et un seul « Voir ».

## Ce qui est attendu

1. **Les pro forma** du dossier (liste de 10 au plus) : matériel, fournisseur, numéro, date d'émission, date de validité,
   montants, pièce jointe (un fichier déposé).
2. **Les frais annexes** facultatifs (carte grise, assurance de la 1re année, mise en route), cochés ou non.
3. **La date d'acquisition prévue** et **l'apport** du client (montant ou pourcentage du coût).
4. **Le coût du projet** et **le montant demandé**, calculés ; le montant demandé reste modifiable.
5. **Le prêt demandé proposé d'office comme premier emprunt** (STORY-1084), relié au projet.
6. **Le contrat des documents du dossier** : un fichier déposé ou généré se téléverse, se liste, se **voit** et se télécharge
   par les mêmes routes, quelle que soit la pièce à laquelle il se rattache.

## Décisions retenues par défaut (contestables)

- **D-1104-1 — Le projet est un sous-objet du dossier**, archivé avec sa version (D-1083-10). Champs, mêmes conventions que
  1083/1084 (entiers FCFA, aucun flottant, NFR-3) :
  `projet: { proformas[], fraisAnnexes[], dateAcquisition, apport: { montant, pourcentage, saisie }, besoinTresorerie,
  cout, montantCalcule, montantSource }`. Le champ existant `montant` (1083, D-1083-14) **reste le montant demandé** : il
  prend `montantCalcule` tant que `montantSource = CALCULE`, et la valeur envoyée quand le cabinet le modifie
  (`montantSource = SAISI`, `PATCH /{id}` existant). `montantCalcule` est toujours publié, pour montrer l'écart.
  Un dossier créé avant cette story garde son `montant` en `SAISI` et un `projet` vide.
- **D-1104-2 — Un pro forma** : `id` (24 hexadécimaux), `materiel` (3 à 200), `fournisseur` (2 à 200), `numero` (1 à 60),
  `dateEmission`, `dateValidite` (AAAA-MM-JJ, `dateValidite` ≥ `dateEmission`), `tauxTvaPct` (défaut 18), `montantTtc`
  (entier FCFA, 1 → 10¹²), `montantHt`, `montantTva`, `document` (référence D-1104-9, obligatoire).
  **Le TTC est le montant lu sur la pièce ; HT et TVA se déduisent** : HT = TTC × 100 ÷ (100 + taux), arrondi au franc
  (demi vers le haut) ; TVA = TTC − HT. Si le cabinet envoie aussi le HT, l'écart avec le HT calculé ne dépasse pas
  1 FCFA, sinon 422 `PROFORMA_MONTANTS_INCOHERENTS`.
  **Valeur de référence** : PF-2026-0142, CFAO Motors Togo, camion de livraison Toyota Dyna, émis le 05/02/2026, valable
  jusqu'au 06/04/2026 : TTC **31 250 000** ⇒ HT **26 483 051**, TVA **4 766 949** (26 483 051 + 4 766 949 = 31 250 000).
- **D-1104-3 — La validité d'un pro forma.** Il est `EXPIRE` quand `dateValidite` est antérieure à la date du jour, sinon
  `VALIDE` ; le statut est calculé à la lecture, jamais rangé. Un pro forma expiré **bloque** : refus `PROFORMA_EXPIRE`
  au passage `PRET` et à la remise d'une banque (STORY-1107), avec le numéro du pro forma en `details`. Référence : PF-2025-0987
  du 05/11/2025, valable jusqu'au 05/01/2026, est `EXPIRE` le 21/11/2026. L'écran propose « Demander un pro forma à jour »
  (message prêt, STORY-1085).
- **D-1104-4 — Frais annexes** : `id`, `libelle` (3 à 200), `montant` (entier FCFA), `inclus` (booléen, **faux par
  défaut** pour garder le cas de référence). Valeurs de la maquette : carte grise et immatriculation 625 000, assurance
  de la 1re année 1 100 000, mise en route (carburant, formation du chauffeur) 400 000. Les trois cochés ajoutent
  2 125 000 au coût.
- **D-1104-5 — Le coût, l'apport, le montant demandé.**
  - `cout` = somme des `montantTtc` des pro forma (expirés compris : ils bloquent, ils ne changent pas le chiffre) + somme
    des frais `inclus`. Pour un crédit de **trésorerie**, `cout` = `besoinTresorerie` (entier saisi) et la liste des pro forma
    reste vide.
  - `apport.saisie` vaut `MONTANT` ou `POURCENTAGE`, selon ce que le cabinet a saisi en dernier ; l'autre valeur se
    déduit (pourcentage à une décimale, demi vers le haut). **Défaut : 20 %.** Si la saisie est un pourcentage, le montant
    suit le coût ; si c'est un montant, il reste.
  - `montantCalcule` = `cout` − `apport.montant`. Apport supérieur ou égal au coût : 422 `APPORT_SUPERIEUR_AU_COUT`.
  - **Valeur de référence** : coût **31 250 000** TTC − apport **6 250 000** (20 %) = **25 000 000** demandés. Avec les trois
    frais cochés : coût 33 375 000, apport 20 % = 6 675 000, demandés 26 700 000. Avec un second pro forma « Bâche et
    hayon », Carrosserie Moderne, PF-2026-0031, 1 180 000 TTC : coût 32 430 000, apport 6 486 000, demandés 25 944 000.
  - **Repères d'apport, non bloquants** (avertissement `APPORT_SOUS_REPERE` dans la réponse) : 20 à 30 % du coût pour une
    société établie, 30 à 40 % pour une jeune société (le profil vient de STORY-1105). Valeurs par défaut ; le référentiel
    AP-50 les porte ensuite.
- **D-1104-6 — Obligation du pro forma selon le type** (`type` de 1083) :
  `INVESTISSEMENT` et `CREDIT_BAIL` : au moins un pro forma `VALIDE` avec sa pièce, sinon `PRET` est refusé
  `409 PROJET_INCOMPLET` (`details.manques` : `PROFORMA_ABSENT`, `PROFORMA_EXPIRE`, `PROFORMA_SANS_PIECE`, `DATE_ACQUISITION_ABSENTE`) ;
  `TRESORERIE` : pro forma sans objet (un pro forma envoyé est refusé 422 `PROFORMA_SANS_OBJET`) et `besoinTresorerie`
  obligatoire. Le contrôle s'ajoute à la ligne `BROUILLON` → `PRET` de 1083, avec celui de STORY-1085.
- **D-1104-7 — La date d'acquisition** : `dateAcquisition` (AAAA-MM-JJ). Par défaut, le 1er du mois qui suit la création
  (`dateAcquisitionParDefaut: true` tant que le cabinet ne l'a pas posée). Elle donne la date de début de l'emprunt
  `DEMANDE`, et le premier des 12 mois de la trésorerie mensuelle (STORY-1110). Référence : **01/04/2026**.
- **D-1104-8 — Le prêt demandé, premier emprunt.** `POST /{id}/emprunts/depuis-projet` (préparer, brouillon) crée, ou met à
  jour, l'unique emprunt `nature = DEMANDE` : `capital` = `montant`, `dureeMois` et `differeMois` du dossier, `dateDebut` =
  `dateAcquisition`, `periodicite = MENSUELLE`, `mode = ECHEANCES_CONSTANTES`, `tauxAnnuelPct` = taux indicatif **12 %** (valeur
  de la maquette ; le référentiel AP-50 la porte ensuite en `parametres.tauxIndicatifPct`, à confirmer avec les banques).
  Champ neuf de l'emprunt (ajout seul à 1084) : `lieAuProjet` (vrai à la création). Tant qu'il est vrai, un changement du
  projet met l'emprunt à jour ; dès que le cabinet le modifie par `PUT …/emprunts/{id}`, il passe à faux et le projet n'y
  touche plus. **Référence** : 25 000 000, 12 %, 48 mois ⇒ mensualité 658 346, dernière 658 339, intérêts 6 600 601, total
  31 600 601 (STORY-1084, inchangé).
- **D-1104-9 — Le contrat des documents du dossier (commun à tout le parcours).** Un *document* est un fichier rangé par
  `document-service`, rattaché au dossier client et à sa cible. Objet publié :
  `{ id, cible, cibleId, origine, nom, mime, taille, version, deposePar, deposeLe, remplaceId, statut }` où `cible` ∈
  `PROFORMA`, `GARANTIE`, `PIECE_EXIGENCE`, `CONDITION`, `REPONSE_BANQUE`, `DOCUMENT_GENERE`, `DOSSIER_BANQUE` ;
  `origine` ∈ `DEPOSE`, `GENERE`, `MODIFIE` ; `statut` ∈ `COURANT`, `REMPLACE`. Routes, sous `/{financementId}` :

  | Route | Droit | Effet |
  |---|---|---|
  | `POST /documents` (multipart : `fichier`, `cible`, `cibleId`) | préparer | téléverse ; l'ancien document de la même cible passe `REMPLACE` (jamais effacé) |
  | `GET /documents?cible=&cibleId=` | consulter | la liste, historique compris, du plus récent au plus ancien |
  | `GET /documents/{documentId}/apercu` | consulter | de quoi afficher le document dans l'application : `{ mode, url, pages }`, `url` signée à courte durée |
  | `GET /documents/{documentId}/fichier` | consulter | le fichier tel qu'il a été déposé ou généré (octets identiques) |

  **Téléversement réel** (exigence de l'utilisateur) : un sélecteur de fichier **et** le glisser-déposer côté écran ; le
  serveur reçoit le fichier en flux et le range dans `document-service` (route de dépôt rattachée au dossier client :
  `POST /dossiers/{dossierId}/pieces`, à prolonger si besoin, **demande à C** inscrite au journal). Types acceptés : PDF,
  JPG, PNG, DOCX, XLSX (**à confirmer**). Taille maximale : **20 Mo** par fichier (**à confirmer**). Un envoi interrompu
  (annulation, coupure) ne laisse **aucun fichier à moitié rangé** : la pièce ne passe « Fournie » qu'à la fin complète.
  Refus nommés : 415 `FORMAT_NON_ACCEPTE` (`details.acceptes`), 413 `FICHIER_TROP_VOLUMINEUX` (`details.maxOctets`), 422
  `FICHIER_ILLISIBLE` (vide, PDF ou Office corrompu), 404 `CIBLE_INTROUVABLE`, 409 `DOSSIER_FINANCEMENT_NON_MODIFIABLE`
  (le dépôt ne s'ouvre qu'en `BROUILLON`, sauf les cibles de suivi `REPONSE_BANQUE`, `CONDITION`, STORY-1107/1108).
  **L'aperçu** : PDF et images sont rendus tels quels ; DOCX et XLSX sont convertis en PDF par `document-service` (le fichier
  d'origine reste celui du téléchargement). Un fichier que l'aperçu ne sait pas rendre : 422 `APERCU_INDISPONIBLE`, et
  l'écran propose le téléchargement. **Tout document généré par une story du parcours est un document de ce contrat**
  (`origine = GENERE`) : il a donc un aperçu avant tout téléchargement.
  Pas de nouveau droit : déposer = `preparer`, voir et télécharger = `consulter`.
- **D-1104-10 — Les routes du projet** (même contrôleur, mêmes gardes et même portée que 1083, `FINANCEMENT_NOT_ENTITLED` si
  le module n'est pas ouvert), `BROUILLON` seulement pour l'écriture (sinon 409 `DOSSIER_FINANCEMENT_NON_MODIFIABLE`) :

  | Route | Droit | Effet |
  |---|---|---|
  | `GET /projet` | consulter | le projet, ses calculs et ses avertissements |
  | `PUT /projet` | préparer | `dateAcquisition`, `apport`, `besoinTresorerie`, cases des frais annexes |
  | `POST /projet/proformas` | préparer | ajoute un pro forma (201) ; 11e : 422 `PROFORMAS_TROP_NOMBREUX` |
  | `PUT /projet/proformas/{proformaId}` | préparer | remplace un pro forma |
  | `DELETE /projet/proformas/{proformaId}` | préparer | retire un pro forma (204) |
  | `POST /projet/frais-annexes`, `PUT` et `DELETE …/{id}` | préparer | idem pour les frais |
  | `POST /emprunts/depuis-projet` | préparer | D-1104-8 |

  Refus : 404 `PROFORMA_INTROUVABLE`, `FRAIS_ANNEXE_INTROUVABLE`, 422 `PROFORMA_MONTANTS_INCOHERENTS`,
  `APPORT_SUPERIEUR_AU_COUT`, `PROFORMA_SANS_OBJET`, 409 `CONFLIT_CONCURRENT`. Piste d'audit : `FINANCEMENT_MODIFIE` avec
  `projet` et `geste` (D-1084-14). Le manifeste M49 passe en 0.3.0 : `GET /projet`, `GET /documents`, `GET …/apercu` et
  `GET …/fichier` entrent dans `routesLectureSeule`.
- **D-1104-11 — Effacement C13 :** les documents rangés par `document-service` suivent le plan d'effacement de ce service ;
  la collection des références de documents du dossier (`documents_financement`, champ `tenantId`) entre dans le plan de
  bilan (l'invariant 928 l'exige).

## Critères d'acceptation

- **AC-1** : valeur de référence au franc : PF-2026-0142 ⇒ HT 26 483 051, TVA 4 766 949, TTC 31 250 000 ; coût 31 250 000,
  apport 6 250 000 (20 %), demandé 25 000 000 ; les trois variantes de D-1104-5 (frais cochés, deux pro forma). Les valeurs
  sont écrites en dur dans le test.
- **AC-2** : un pro forma expiré refuse `PRET` avec `PROFORMA_EXPIRE` ; un dossier de trésorerie n'exige aucun pro forma ;
  un dossier d'investissement sans pro forma refuse `PRET` avec `PROFORMA_ABSENT` ; mutation sur chaque cas.
- **AC-3** : `montantSource` : tant qu'il est `CALCULE`, changer un pro forma ou l'apport change `montant` ; une fois `SAISI`,
  `montant` ne bouge plus et `montantCalcule` montre l'écart.
- **AC-4 (upload)** : le dépôt est un vrai téléversement multipart rangé par `document-service`, rattaché au dossier client
  et à sa cible ; les trois refus (`FORMAT_NON_ACCEPTE`, `FICHIER_TROP_VOLUMINEUX`, `FICHIER_ILLISIBLE`) sont éprouvés avec un
  vrai fichier ; un envoi coupé en cours de route ne laisse rien ; remplacer garde l'ancien document dans l'historique.
- **AC-5 (voir)** : `…/apercu` répond pour un PDF, une image, un DOCX et un XLSX (les deux derniers par conversion) ;
  `…/fichier` rend les octets déposés ; un document hors du dossier client demandé : 404.
- **AC-6** : le prêt demandé est proposé d'office : `POST …/emprunts/depuis-projet` rend l'emprunt de référence (658 346 /
  658 339 / 6 600 601), idempotent (deux appels, un seul emprunt) ; modifié à la main, il n'est plus touché par le projet.
- **AC-7** : droits et portée comme 1083 (un collaborateur prépare et consulte) ; contrat publié, typé dans l'OpenAPI, annoncé
  dans « ⚠ Contrats » du journal du groupe qui tient le service, **avant** le code.

## Mise à jour du 2026-12-01 (groupe C, lot 8) — ce que le code fait, décidé avant le code

Lu avant d'écrire : la « → C (21/11) `document-service` pour le dossier de financement » et les cinq « Questions » du 21/11
(journal de A) ; FE-140 (portée amendée), FE-152 ; la « → C (30/11, AP-50 → AP-53) » point 1 (exigences bancaires :
STORY-1085 et 1105, rien pour 1104). Les choix par défaut des questions 1 et 4 sont repris (types, 20 Mo, taux indicatif
12 %, repères d'apport) ; 2, 3 et 5 ne touchent pas 1104.

**Constat** : `document-service` (à D au lot 8) ne range pas encore ce contrat. Sa GED du cabinet (`POST
/ged/cabinet/pieces`, STORY-1087) exige le module `ged` ouvert et un fonds d'archives, n'accepte que PDF, JPEG, PNG et WEBP
jusqu'à 8 Mio, et ne convertit rien ; `GET /dossiers/{dossierId}/pieces` (STORY-358) ne fait que lister. Le dossier de
financement ne peut pas dépendre du module `ged` (C4 : `enrichiPar` vide). D'où D-1104-14 et 15.

- **D-1104-12 — Le montant à la création.** `montant` devient **facultatif** au `POST` (ajout seul) : absent ⇒
  `montantSource = CALCULE` et `montant` = `montantCalcule` ; présent ⇒ `SAISI` (comportement de 1083 inchangé). Un `PATCH`
  qui porte `montant` ⇒ `SAISI`. `PUT /projet` accepte `montantSource: 'CALCULE'` pour revenir au calcul (l'écran « reprendre
  le montant calculé »). Le projet d'un dossier neuf naît vide, apport 20 % (`POURCENTAGE`), date d'acquisition par défaut.
  Un dossier écrit avant 1104 se lit `SAISI`, projet vide, **sans** date d'acquisition (`null`).
- **D-1104-13 — Un seul refus au passage `PRET`** : `409 PROJET_INCOMPLET`, `details.manques` (dans cet ordre) parmi
  `PROFORMA_ABSENT`, `PROFORMA_EXPIRE`, `PROFORMA_SANS_PIECE`, `DATE_ACQUISITION_ABSENTE` (investissement, crédit-bail),
  `BESOIN_TRESORERIE_ABSENT` (trésorerie), et `details.proformasExpires` / `details.proformasSansPiece` (les numéros).
  « Refus `PROFORMA_EXPIRE` » de D-1104-3 se lit donc comme un manque de ce refus. Le contrôle vient après la table de FR-1
  et `TRANSITION_INCOMPLETE` (ordre de D-1083-7). `GET /projet` publie les mêmes `manques` avant le geste. Un dossier
  d'investissement écrit avant 1104 n'a pas de pro forma : il ne passe plus `PRET` sans en recevoir un (voulu, décision
  du 20/11). Un dossier de trésorerie qui porte un pro forma (type changé après coup) : manque `PROFORMA_SANS_OBJET`.
- **D-1104-14 — Le rangement des fichiers.** Le contrat D-1104-9 est servi **par bilan** (routes, objets, refus, historique),
  derrière un port `EntrepotDeFichiers` (`ranger`, `lire`, `retirer`). L'adaptateur de 1104 range les octets **dans la
  base de bilan** (collection `fichiers_financement`, morceaux de 1 Mio, `tenantId`, `dossierId`), provisoirement ; la
  référence du document garde `stockage { fournisseur: 'bilan', ref }`. **→ D** (« Demandes aux autres groupes » du
  journal de C) : un rangement interne de `document-service` rattaché au dossier client **hors du module `ged`** (types et
  taille de D-1104-9, flux, aucun fichier à moitié rangé), la conversion DOCX/XLSX → PDF pour l'aperçu, une URL signée de
  courte durée. Quand D l'a servi, un adaptateur `document-service` remplace celui-ci sans toucher au contrat ; la reprise
  des octets déjà rangés est une étape nommée de ce changement. AC-4 « rangé par `document-service` » reste **ouvert** sur
  cette demande ; tout le reste d'AC-4 est prouvé par 1104.
- **D-1104-15 — L'aperçu servi par 1104.** PDF ⇒ `{ mode: 'PDF', url, pages: null }` ; JPEG, PNG ⇒ `{ mode: 'IMAGE', url,
  pages: null }` ; `url` = le chemin de `…/documents/{documentId}/fichier` (même garde ; le BFF le relaie avec la session :
  aucune URL non authentifiée dans bilan). DOCX et XLSX ⇒ `422 APERCU_INDISPONIBLE` (`details.raison: CONVERSION_NON_SERVIE`)
  jusqu'à la conversion de D ; l'écran propose le téléchargement (déjà prévu par D-1104-9). AC-5 « DOCX et XLSX par
  conversion » reste **ouvert** sur la demande à D.
- **D-1104-16 — Les cibles servies.** Les sept valeurs de `cible` sont au contrat ; 1104 n'en résout qu'une : `PROFORMA`
  (`cibleId` = l'`id` d'un pro forma du projet courant). Les six autres rendent `404 CIBLE_INTROUVABLE` jusqu'à la story
  qui crée leur objet (1106 garanties, 1085 exigences, 1107 et 1108 suivi, 1109 et 1086 documents générés). Un dépôt sur un
  pro forma pose `proformas[].documentId` (le document courant) ; retirer un pro forma garde ses documents (historique).
  Le pro forma naît donc sans pièce (`documentId: null`) : « pièce obligatoire » de D-1104-2 se contrôle au passage `PRET`
  (`PROFORMA_SANS_PIECE`).
- **D-1104-17 — Les contrôles du fichier, sur les octets.** Formats acceptés : PDF, JPEG, PNG, DOCX, XLSX (Question 1,
  défaut). L'extension du nom hors de ces formats ⇒ `415 FORMAT_NON_ACCEPTE` (`details.acceptes`) ; plus de 20 Mio
  (20 971 520 octets) ⇒ `413 FICHIER_TROP_VOLUMINEUX` (`details.maxOctets`) ; vide, octets qui ne disent pas le format de
  l'extension, ou fichier tronqué (PDF sans `%%EOF`, ZIP Office sans répertoire central ou sans `word/` / `xl/`, PNG sans
  `IEND`, JPEG sans fin d'image) ⇒ `422 FICHIER_ILLISIBLE`. Le `mime` publié est celui que disent les octets, jamais celui
  déclaré. Un champ `fichier` absent ⇒ `400 FICHIER_ABSENT`. Le fichier est lu en entier avant tout rangement : un envoi
  coupé n'atteint jamais le service (rien n'est rangé) ; une panne entre les octets et la référence retire les octets.
- **D-1104-18 — L'apport.** `pourcentage` de 0 à 99,9 (une décimale), `montant` entier ≥ 0. **Toute écriture** qui laisse
  `apport.montant ≥ cout` quand `apport.montant > 0` est refusée `422 APPORT_SUPERIEUR_AU_COUT` (retirer un pro forma
  compris) ; un coût nul avec un apport nul est accepté (`montantCalcule` 0). Repère : `APPORT_SOUS_REPERE` sous 20 %
  (société établie, défaut tant que le profil de STORY-1105 n'existe pas), avertissement seul.
- **D-1104-19 — Le prêt demandé.** `POST /emprunts/depuis-projet` prend **le premier emprunt `DEMANDE`** du dossier (lié ou
  non), le réécrit depuis le projet et le relie (`lieAuProjet: true`) ; sans emprunt `DEMANDE`, il le crée (21ᵉ :
  `EMPRUNTS_TROP_NOMBREUX`). Libellé : « Prêt demandé — {objet} » (200 caractères au plus). Montant demandé nul ⇒
  `422 MONTANT_DEMANDE_NUL` ; sans date d'acquisition ⇒ `409 PROJET_INCOMPLET` (`DATE_ACQUISITION_ABSENTE`). Tant qu'il est
  lié, toute écriture du projet et tout `PATCH` du dossier (montant, durée, différé) le réécrivent dans la même écriture ;
  `PUT …/emprunts/{id}` le délie. Un emprunt de 1084 n'a pas le champ : il se lit `false`.
- **D-1104-20 — Le projet est dans la version.** `projet` et `montantSource` entrent dans `ContenuFinancement` : archivés
  avec la version (D-1083-10), publiés dans `GET …/versions/{n}` et sur le dossier. Les documents ne sont pas versionnés
  avec lui : ils appartiennent au dossier de financement, leur historique est leur statut (`COURANT`, `REMPLACE`).
- **D-1104-21 — Le manifeste M49 passe en 0.3.0** : quatre lectures de plus dans `routesLectureSeule` (`GET …/projet`,
  `GET …/documents`, `GET …/documents/{documentId}/apercu`, `GET …/documents/{documentId}/fichier`) ; aucun droit, aucun fait.
  Source dans `prospera-stories/manifestes/`, copie à l'octet dans bilan (fichier commun, D-L8-1), recopie au catalogue
  **→ B**.
- **D-1104-22 — La date du jour** est celle de l'horloge du service, en UTC (Lomé est en UTC) ; le statut d'un pro forma se
  calcule à chaque lecture et à chaque contrôle, jamais rangé (D-1104-3).

Fichiers communs (D-L8-1) touchés : `src/modules/instance-c13/plan-d-effacement.ts` et `plan-d-export.ts` (les deux
collections neuves : effacées par l'organisation, exportées par la route du module), `src/vendor/manifestes/
financement.manifest.ts` et `ORIGINE.json`. Aucune migration (champs ajoutés, lus avec leur défaut), aucune dépendance (le
`multer` d'Express est déjà là), aucun module Nest neuf.

## Livraison (2026-12-01) — groupe C, lot 8, n° 5

- **Code** : `prospera-bilan-service` **#198** (`dev` **7835d04**, départ `a64223b`), dossier de C `src/modules/financement`
  plus les communs annoncés (« ⚠ Communs ») : `instance-c13/plan-d-effacement.ts`, `plan-d-export.ts`, la copie à l'octet
  du manifeste 0.3.0 (`b8246f2f…`) et son `ORIGINE.json` ; **plus deux gardes de compte** (un contrôleur niché de
  plus, `FinancementProjetController`) : `read-models/guards/dossier-scope.invariant.spec.ts` (32, nichés 27) et
  `test/bilan-dossier-portee-collaborateur.e2e-spec.ts` (27, hors consolidation 15), vues rouges par la première passe
  Node 24, corrigées avant la fusion (B prévenu). Annonce avant le code : `prospera-stories` #1131 (`main` `6a24415`).
- **Ce qui est livré** : le projet (`GET`/`PUT …/projet`, pro forma et frais annexes, `POST …/emprunts/depuis-projet`), le
  passage `PRET` gardé (`409 PROJET_INCOMPLET`), le montant demandé calculé ou saisi, le prêt lié, le contrat des documents
  (`POST`/`GET …/documents`, `…/apercu`, `…/fichier`) avec un rangement provisoire des octets dans bilan (D-1104-14).
  Champs ajoutés seulement ; aucune migration, aucun droit, aucun fait.
- **Refus ajoutés après l'annonce** (même famille, annoncés à la publication) : `PROFORMA_DATES_INCOHERENTES` (validité avant
  l'émission) et `FRAIS_ANNEXES_TROP_NOMBREUX` (20 au plus).
- **Preuves** :
  - unitaires (Node 25, par chemin) : `projet.spec.ts` (AC-1 au franc, AC-2, AC-3, AC-6), `controle-fichier.spec.ts` (cinq
    formats sur leurs octets, 413/415/422), `documents-financement.service.spec.ts` (rien à moitié rangé : retrait des octets,
    rétablissement de l'ancien courant), `financement.repositories.spec.ts` (révision du projet, `arrayFilters`, pièce d'un pro
    forma), `financement.service.spec.ts` (fixture au projet complet) ;
  - e2e `test/financement-projet.e2e-spec.ts` **45/45** (vraies gardes, vrais services, vrais fichiers en multipart : 413 à
    20 Mio + 1, envoi coupé par une vraie socket, historique, aperçus, octets identiques, 404 hors dossier, prêt de référence
    658 346 / 658 339 / 6 600 601, conflit de révision) ; `financement.e2e-spec.ts` mis à jour (un dossier semé porte un
    projet complet) ;
  - Node 24 (image `verification` depuis l'archive LF de HEAD) : unitaires 379 suites (13 027 réussis, 9 sautés ; première passe : les deux gardes de compte rouges, corrigées, rejouées vertes), e2e 46 suites (3 683 ; seconde passe des gardes : 726/726) ;
  - mutations : 27/27 tuées ;
  - `docker compose -p grp-c up` de bilan depuis l'image de HEAD (§1.5, le module Nest change) : sain (healthy, /health mongodb et kafka up, routes neuves 401 sans jeton, publiées dans l'OpenAPI) ;
  - lint des fichiers touchés, `tsc` vert.
- **Ouvert** : AC-4 « rangé par `document-service` » et AC-5 « DOCX et XLSX par conversion » → **D** (« Demandes aux autres
  groupes » du journal de C, D-1104-14, D-1104-15) — **en attente côté D** : D la classe non bloquante et propose d'en faire
  sa **STORY-1213** (id provisoire, juste après 1176, environ 8 points), **hors plan, à trancher par l'utilisateur** ; le
  contrat de bilan et le port `EntrepotDeFichiers` restent tels quels jusque-là ; recopie du manifeste 0.3.0 au catalogue → **B**.

## Suite 1104 bis (01/12) — le rangement passe à `document-service` (groupe C, lot 8, décision D-L8C-2)

Pas d'identifiant neuf : c'est la suite de 1104 que D-1104-14 nommait (« un adaptateur `document-service` remplace
celui-ci sans toucher au contrat ; la reprise des octets déjà rangés est une étape nommée de ce changement »). Elle se
fait entre 1111 et 1109, puisque 1109 range des documents générés. Source : STORY-1213 de D (prospera-ocr-service #48,
`dev` `95a9466` ; contrat D-1213-1 → 17, mode d'emploi « Livré »). Annoncée avant le code ; le contrat de bilan
(D-1104-9) garde ses routes, ses objets et son manifeste (**M49 reste en 0.7.0**). Il gagne un paramètre facultatif,
un refus et une raison (D-1104-26, D-1104-27).

- **D-1104-23 — Le port, étendu sans changer le contrat.** `EntrepotDeFichiers` publie son `fournisseur` (`bilan` ou
  `document-service`) et range avec ce qu'il sait du document : `ranger(octets, { cible, cibleId, origine, nom })`.
  `lire` et `retirer` ne changent pas. Le document garde `stockage { fournisseur, ref }`, où `fournisseur` est celui de
  l'entrepôt qui a rangé les octets. Deux adaptateurs :
  - `EntrepotDeFichiersMongo`, le provisoire de 1104, qui ignore les étiquettes ;
  - `EntrepotDocumentService`, l'adaptateur HTTP de STORY-1213, qui appelle
    `/api/v1/service/organisations/{org}/dossiers/{dossierId}/fichiers…`, avec `org` = l'organisation du contexte (la
    claim `org` du membre) et `dossierId` = le dossier client gardé.
- **D-1104-24 — Le fournisseur se choisit par configuration, lue dans le module `financement`** (aucun fichier commun de
  configuration ne change) :
  - `DOCUMENT_SERVICE_URL` et `DOCUMENT_SERVICE_JETON` posées ensemble ⇒ `document-service` range tout dépôt neuf ;
  - aucune des deux ⇒ l'entrepôt provisoire, comme avant (rétrocompatibilité, tests) ;
  - une adresse sans jeton, ou un jeton de moins de 32 caractères ⇒ **le service refuse de démarrer**, avec un message
    qui nomme la variable. Raison : un repli muet rangerait dans bilan des fichiers qu'on croit chez D.

  Côté `document-service` : `JETONS_DE_SERVICE=bilan-service:<le même jeton>`.
- **D-1104-25 — Les appels et leurs refus.**
  - **`ranger`** : `POST …/fichiers?cible=&cibleId=&origine=`, `application/octet-stream`, `X-Nom-Fichier` encodé, et
    `Idempotency-Key: bilan-document:<identifiant neuf>` tirée une fois par dépôt, la même à chaque réessai.
    - `404 DOSSIER_INTROUVABLE` (dossier pas encore projeté chez D, D-1213-16) : rejoué avec la même clé après 1 s,
      2 s puis 4 s, sans doublon possible.
    - L'empreinte et la taille rendues sont comparées aux octets envoyés ; un écart ⇒ la référence est retirée et le
      dépôt échoue.
    - Les refus sont traduits vers les codes de bilan : `413` ⇒ `413 FICHIER_TROP_VOLUMINEUX`, `415` ⇒
      `415 FORMAT_NON_ACCEPTE`, `400 FICHIER_VIDE` ⇒ `422 FICHIER_ILLISIBLE`. Bilan contrôle d'abord les octets
      (D-1104-17) : ces trois refus ne se voient qu'en cas de désaccord entre les deux contrôles.
  - **`lire`** : `GET …/{ref}/contenu`. `404` et `410` ⇒ `null`, donc `404 DOCUMENT_INTROUVABLE`. `X-Empreinte-Sha256`
    est relue sur les octets reçus.
  - **`retirer`** : `DELETE …/{ref}`. `204` ou `404` ⇒ fait (idempotent). Le retrait ne sert qu'à défaire un rangement
    dont la référence n'a pas pu être écrite.
  - **Panne** : réseau, délai dépassé, `401` ou tout autre statut ⇒ **`503 STOCKAGE_INDISPONIBLE`** (refus neuf). Il ne
    porte ni jeton ni contenu ; la cause est journalisée.
  - **Délais** : 60 s par appel, **130 s** pour l'aperçu (D-1213-15 : 120 s au pire).
- **D-1104-26 — L'aperçu des DOCX et XLSX déposés est servi, relayé par bilan.**
  - `GET …/documents/{id}/apercu` d'un DOCX, ou d'un XLSX non généré, rangé chez `document-service` : bilan demande
    `GET …/{ref}/apercu` à D. La conversion est faite et gardée chez D ; son URL signée n'est pas reprise (D-1213-14).
    Bilan répond `{ mode: 'PDF', url: '…/documents/{id}/fichier?forme=apercu', pages: null }`.
  - `GET …/fichier?forme=apercu` (paramètre neuf, facultatif, mêmes gardes) relaie `GET …/{ref}/apercu/contenu` :
    `Content-Type: application/pdf`, `inline`, sous la session du membre. Il n'y a donc toujours aucune URL non
    authentifiée (D-1104-15). Sans `forme`, ou pour un PDF ou une image, la route rend le fichier tel quel.
  - Refus traduits :
    - `422` de D ⇒ `422 APERCU_INDISPONIBLE` avec la `raison` de D (`CONVERSION_NON_SERVIE`, ou **`CONVERSION_ECHOUEE`**,
      raison neuve) ;
    - `503 CONVERSION_OCCUPEE` ⇒ **`503 CONVERSION_OCCUPEE`** (refus neuf), avec `details.reessayerDansSecondes` (le
      `Retry-After` de D, 30) et l'en-tête `Retry-After` ;
    - `404` ou `410` ⇒ `404 DOCUMENT_INTROUVABLE`.
  - Inchangé :
    - un DOCX ou un XLSX encore rangé dans bilan, ou un service sans `document-service`, rend
      `422 APERCU_INDISPONIBLE` (`CONVERSION_NON_SERVIE`), comme en 1104 ;
    - le mode `TABLEAU` d'un tableur **généré** reste chez bilan (D-1110-18, D-1213-13) : il relit les octets par
      `lire`.
- **D-1104-27 — Lire selon le fournisseur.** Chaque lecture (fichier, aperçu `TABLEAU`) passe par l'entrepôt du
  `stockage.fournisseur` du document, et non par l'entrepôt configuré :
  - un document `bilan` se lit dans les morceaux tant qu'ils existent ;
  - un document `document-service` se lit par HTTP.

  Un document `document-service` sur un service sans configuration rend `503 STOCKAGE_INDISPONIBLE` : il n'est jamais
  cherché dans les morceaux.
- **D-1104-28 — La reprise des octets déjà rangés : une migration au démarrage**, `RepriseDesFichiersFinancement`, dans
  `modules/financement`. B a confirmé le 01/12 qu'aucune autre migration n'est en vol sur bilan.
  - **Déclencheur et raisons** :
    - patron de `MigrationBanquesMultiples` (1105) ;
    - rejouable sans geste humain, donc impossible à oublier dans un environnement ;
    - aucune route, aucun droit, aucun manifeste.

    Écartés :
    - une **commande**, à lancer à la main dans chaque environnement avec l'environnement de bilan ;
    - une **route d'administration**, qui aurait demandé un contrat, un droit et le manifeste.
  - **Quand** : seulement si `document-service` est configuré ; **sans bloquer** le démarrage (la santé n'attend pas).
    Une passe démarre au lancement, puis une toutes les 60 s, 10 au plus, tant qu'il reste un échec passager (dossier
    pas encore projeté, réseau).
  - **Pour chaque document `stockage.fournisseur: 'bilan'`** (toutes organisations, `COURANT` et `REMPLACE`) :
    1. relire ses morceaux et vérifier leur SHA-256 contre `sha256` du document (un écart ⇒ non repris, journalisé) ;
    2. `POST` avec **`Idempotency-Key: bilan-fichier:<fichierId>`**, avec la cible, `cibleId`, l'origine et le nom du
       document ;
    3. vérifier l'**empreinte** et la taille rendues ;
    4. écrire `stockage { fournisseur: 'document-service', ref }`, sous condition que `stockage` soit toujours
       l'ancien ;
    5. **alors seulement**, retirer les morceaux de ce fichier.

    Une coupure entre deux étapes se rejoue : même clé ⇒ même référence (`200`), et aucun doublon.
  - `409 CLE_DEJA_EMPLOYEE` (référence retirée chez D) : non repris, journalisé ; les octets restent dans bilan.
  - **Les morceaux orphelins** (d'aucun document `bilan`, écrits il y a plus d'une heure : les restes d'un rangement
    défait dont le retrait a échoué) sont purgés quand la passe ne laisse aucun échec. Aucun dépôt neuf n'en écrit tant
    que `document-service` est configuré.
  - La piste : un journal par passe (repris, déjà faits, en attente, refusés). Aucun nom de fichier ni contenu n'est
    journalisé.
- **D-1104-29 — C13 inchangé.** `fichiers_financement` reste dans les plans d'effacement et d'export : la collection se
  vide au fil de la reprise. Les fichiers rangés chez D suivent le plan d'effacement de `document-service` (D-1104-11).
  AC-4 « rangé par `document-service` » et AC-5 « DOCX et XLSX par conversion » se ferment par cette suite.

- **D-1104-30 — Le nom d'un fichier se lit en UTF-8** (constaté par l'e2e de la suite) : `multer` décodait le nom du
  formulaire en latin1 (« Lettre dâ€™offre.docx ») ; `defParamCharset: 'utf8'` sur le dépôt. Le nom publié et celui
  passé à `document-service` (`X-Nom-Fichier`) sont ceux du poste.

### Livraison de la suite (2026-12-01) — groupe C, lot 8, n° 10

- **Code** : `prospera-bilan-service` **#203** (`dev` **4ae9150**, départ `afcc941` ; commits `de3a02a`, `4ae9150`), dossier de
  C `src/modules/financement/documents`.
  - Fichiers neufs : `entrepot-document-service.ts`, `reprise-des-fichiers.ts` et leurs specs ;
  - modifiés : le port, le service, le contrôleur (`?forme=apercu`, `Retry-After`), le module, deux refus neufs ;
  - fichiers communs annoncés (« ⚠ Communs ») : la migration au démarrage, l'OpenAPI, les quatre e2e du financement,
    `test/utils/faux-document-service.ts`.

  Manifeste **inchangé (0.7.0)**, aucune route, aucun droit, aucun fait. Annonce avant le code : prospera-stories #1175
  (`main` `2be1103`).
- **Preuves** :
  - unitaires, Node 25 par chemin :
    - `entrepot-document-service.spec.ts` (52) : configuration, POST, rejeu de la clé, traductions, empreintes, lire,
      retirer, aperçu, délais ;
    - `reprise-des-fichiers.spec.ts` (20) : reprise, rejeu, refus et attentes, orphelins, boucle bornée, arrêt ;
    - `documents-financement.service.spec.ts` (+12) : aiguillage par fournisseur, aperçu converti, `forme=apercu`.
  - e2e : `financement-projet.e2e-spec.ts` **50/50**, dont 13 de la suite. Ils passent par le **vrai adaptateur HTTP**,
    face à un faux `document-service` sur une vraie socket : jeton, octets, nom, étiquettes, clé ; relecture à
    l'identique ; aperçu PDF relayé ; `503` avec `Retry-After` ; `422 CONVERSION_ECHOUEE` ; forme inconnue `400` ; clé
    rejouée pour un dossier pas encore projeté ; `413`, panne et empreinte fausse traduites ; service injoignable `503`
    sans jeton ; bascule. Les quatre e2e du financement : 224/224.
  - Node 24, image `verification` de HEAD : unitaires 393 suites (13 332 réussis, 9 sautés) ; e2e 50 suites (3 858).
  - Mutations : **58/58** tuées. Trois survivantes à la première passe (clé rejouée sans fin, retrait déjà fait
    journalisé, référence mal formée à l'empreinte juste), tuées par des tests ajoutés (`7c73fe6`).
  - **Pile `compose -p grp-c`, bilan et `document-service` réels** : image de prospera-ocr-service `95a9466`, avec
    LibreOffice, 1,63 Go ; MongoDB, MinIO, Kafka et Redis réels ; un faux auth-service pour le JWKS et les droits, donc
    les vraies gardes de bilan. Surcouche de C : jeton de service des deux côtés. Résultat **25/25** :
    - **A**, sans configuration : dépôt d'un PDF puis d'un DOCX sur le même pro forma (le PDF passe `REMPLACE`), rangés
      dans bilan (2 morceaux) ; aperçu du DOCX `422 CONVERSION_NON_SERVIE`.
    - **B**, document-service branché, bilan recréé : la reprise au démarrage journalise « 2 repris, 0 en attente » ;
      0 document `bilan` et 0 morceau restants. Chez D, 2 références `bilan-fichier:<fichierId>`, `cible` et `origine`
      gardées. Les deux fichiers repris se relisent **à l'identique** (SHA-256) et le DOCX repris a un aperçu **PDF
      converti par LibreOffice** (11 339 octets, `offre-0142.pdf`). Un DOCX neuf au nom accentué et un XLSX neuf sont
      rangés chez D, relus à l'identique, avec aperçu PDF converti (2 à 3 s) ; un PDF neuf a son aperçu sur le fichier
      lui-même ; l'historique du pro forma repris donne `COURANT`, `REMPLACE`.
    - **C**, bilan redémarré : la reprise rejouée n'ajoute rien (5 références chez D, aucun doublon), relectures
      identiques, `401` sans jeton.
    - Aucun jeton de service dans les journaux des deux conteneurs ; aucune erreur dans bilan.
  - Lint des fichiers touchés et `tsc` verts.
- **Verrou** :
  - 14:40 → 15:17 pour la pile : la première construction de l'image de D, avec LibreOffice, a porté la prise au-delà des
    30 min ;
  - 18:44 → 18:48 et 19:06 → 19:11 pour Node 24 ;
  - rendu par `trap` ; aucun conteneur `grp-c` ne reste.
- **Fermés** :
  - AC-4 « rangé par `document-service` » et AC-5 « DOCX et XLSX par conversion » ;
  - la demande « → D » de D-1104-14 et 15, servie par STORY-1213.

  **Restent nommés** pour la mise en service : l'isolation de la conversion (Gotenberg ou bac à sable, D-1213-10) et une
  passe de reprise sur la base réelle (le journal de la reprise en donne les comptes).

## Correctif du 2026-12-23 (trouvé en codant FE-152) — l'apport d'un crédit de trésorerie et le repère servi

Codé dans `prospera-bilan-service`, branche `c-financement-fe152` (contrat annoncé dans « ⚠ Contrats » du journal de C).

- **D-1104-31 — L'apport d'un crédit de trésorerie est nul par défaut, sans repère** (amende D-1104-5, D-1104-12 et
  D-1104-18, comme la maquette validée : besoin 25 000 000 = demandé 25 000 000). Un projet `TRESORERIE` naît avec un apport
  de 0 % ; `APPORT_SOUS_REPERE` ne s'y applique jamais, la crédibilité rend l'apport sans repère, et le dossier pour la banque
  n'en fait ni un point fort ni un point de vigilance. `INVESTISSEMENT` et `CREDIT_BAIL` gardent 20 %.
  - Un apport **jamais saisi** suit le type quand il change (20 % ou 0) : le projet range `apportParDefaut` (interne, non publié).
    Un apport **saisi** ne change jamais.
  - Un dossier écrit avant se lit « jamais saisi » seulement si son projet n'a jamais été enregistré (`revision` 0). Un dossier de
    trésorerie déjà enregistré à 20 % garde ses 20 % : rien ne dit s'ils ont été saisis.
- **D-1104-32 — Le repère d'apport est servi avec le projet** : `repereApport { minPct, maxPct }`, 20 à 30 % pour une société
  établie, 30 à 40 % pour une jeune société, `null` pour un crédit de trésorerie ; présent même sans avertissement.
  L'avertissement ne change pas de forme.
- **AC-8** : trésorerie, besoin 25 000 000 ⇒ apport 0, demandé 25 000 000, aucun avertissement, `repereApport: null` ; un apport
  saisi reste après un changement de type, un apport par défaut suit le type.

## Correctif du 2026-12-23 (trouvé en codant FE-153) — plusieurs fichiers pour une pièce, retirer un fichier

Codé dans `prospera-bilan-service`, branche `c-financement-fe153` (contrat annoncé dans « ⚠ Contrats » du journal de C).

- **D-1104-33 — Deux pièces gardent plusieurs fichiers en vigueur** (amende D-1104-9, « un seul document courant par cible ») :
  `RELEVES_BANCAIRES` et `CONTRATS_CLIENTS`. Un dépôt y **ajoute** ; le champ facultatif `remplace: <documentId>` ne fait passer `REMPLACE` que
  ce fichier (`404 DOCUMENT_INTROUVABLE`, `409 CONFLIT_CONCURRENT` s'il n'est plus courant). Toute autre cible garde un seul courant, et `remplace`
  y dit quel fichier le membre a vu.
  - Le document range `emplacement` (interne) : `null` pour une cible ordinaire, un identifiant propre à chaque fichier ajouté, repris par
    celui qui le remplace. L'index unique des documents courants le compte : deux dépôts simultanés d'une cible ordinaire ne
    laissent toujours qu'un courant.
  - **Au démarrage** : le nouvel index se crée, puis l'ancien se retire, lui seul et par son nom. Rejouable ; aucun document n'est
    réécrit. Une panne n'arrête pas le service : jusqu'au démarrage suivant, un ajout répond `409`, rien n'est perdu.
- **D-1104-34 — Retirer un fichier** : `DELETE …/documents/{documentId}` (droit `preparer`, brouillon), pour ces deux pièces seulement
  (`422 RETRAIT_NON_ADMIS` ailleurs : on remplace). Le document passe `RETIRE` ; ses octets et sa ligne d'historique restent. Rejouable.
- **AC-9** : après la mise à jour, l'ancien index n'existe plus et deux courants d'une même cible ordinaire restent impossibles.

## Correctif du 2026-12-23 (trouvé en codant FE-155) — la cible des accusés de dépôt

Codé dans `prospera-bilan-service`, branche `c-financement-fe155` (contrat annoncé dans « ⚠ Contrats » du journal de C).

- **D-1104-35 — `ACCUSE_DEPOT`**, `cibleId` = une banque de la demande : plusieurs fichiers en vigueur, ajout, `remplace` et retrait comme
  en D-1104-33 et 34. Dépôt et retrait ouverts en `BROUILLON`, `PRET` et `REMIS`, les états où l'associé vise (1241, AC-7) ;
  `409 DOSSIER_FINANCEMENT_NON_MODIFIABLE` après. Ces fichiers n'entrent pas dans l'empreinte du dossier pour la banque : en déposer un ne périme rien.
  Cible `COMPLEMENT` : STORY-1107, D-1107-27.

## Hors périmètre

- La lecture automatique (OCR) du pro forma : nommée, sans fiche (journal de A).
- Le lien de dépôt envoyé au client pour qu'il téléverse lui-même ses pièces : nommé, sans fiche.
- Les alertes d'expiration (pro forma, attestations) envoyées avant l'échéance : nommées, sans fiche.
- Les banques (STORY-1105), les garanties (1106), les pièces exigées (1085).
- Le seuil d'apport par banque (AP-50).
