# STORY-1347 : le dossier prêt pour la CRCA en un geste

Status: code (poste 2). Fiche et contrat écrits le 2026-12-24, avant le premier commit de code.

**Complexité :** forte (rassembler sans reconstituer, dire ce qui manque, ne rien laisser sortir de santé)

**Épic :** EPIC-216 (le pilotage et le contrôle interne). **Dépôt :** `prospera-sinistres-service` (dossier neuf `crca/`). Aucune modification du paiement, de Docker, ni de la table des transitions.
**Lot :** lot 9 du poste 2, n° 3, PR empilée sur `MNV-1346`. **Dépend de :** 1325 (fiche), 1324 (journal), 1346 (piste d'audit rendue), 1068 (provision lue), 1004 (portée), 1290 à 1295 (décisions, offres, accords, délais).
**Ancrage :** FR-211, FR-9, FR-153, FR-158, FR-138, AD-8, AD-17, H-164, H-165.

---

## Pourquoi

La CRCA contrôle sur pièces et sur place (art. 310 du Code CIMA). La compagnie doit lui remettre le dossier de chaque sinistre demandé sans le reconstituer à la main, et savoir avant elle ce qui y manque.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | `AUD` ou `DT` demande par numéro (`DEC-` ou numéro officiel) ou par lot (exercice, branche, période) ; personne d'autre | tests, e2e, mutations |
| AC-2 | Un seul export : une archive avec le document (HTML imprimable), le tableur (CSV) et l'empreinte de chaque fichier ; horodatage, auteur et critères de la demande dedans | tests, e2e |
| AC-3 | Le contrôle de complétude liste ce qui manque et ce qui ne peut pas être vérifié ; il se lit seul avant l'export et part avec lui ; un dossier n'est `COMPLET` que sans aucune des deux listes | tests, mutations |
| AC-4 | Fiche, pièces, décisions avec auteur et motif, délégation appliquée, offres et accords, délais, provision connue, piste d'audit, journal des consultations | tests |
| AC-5 | Version, empreinte et cote papier d'une pièce, numéro d'archivage, sorties d'archive, règlements, quittances et chèques : « non disponible », jamais vide, jamais conforme | tests, mutations |
| AC-6 | Santé : une pièce médicale ne figure que par son type et son existence ; sur un dossier corporel aucun texte libre ne sort | tests, mutations |
| AC-7 | Une piste d'audit ou une ligne de journal altérée est un manque nommé | tests, mutations |
| AC-8 | Chaque dossier demandé écrit une ligne au journal des consultations ; un refus aussi ; sans trace, rien ne sort | tests, e2e, mutations |
| AC-9 | Un lot n'est jamais tronqué en silence ; un lot de 100 dossiers est produit et mesuré | tests, mesure sur `mongod` |
| AC-10 | Aucune formule dans le tableur, aucun balisage injecté dans le document | tests, mutations |

## Décisions retenues par défaut (contestables)

- **D-1347-1** : « exercice » = année de **survenance** ; « période » = date de **déclaration** (`du` et `au` ensemble, journées entières) ; les critères de lot se cumulent. Un numéro ne se combine pas avec un lot.
- **D-1347-2** : « un seul export » = une archive ZIP (document HTML, tableurs CSV, `empreintes.txt`). Aucune bibliothèque neuve ; le PDF s'obtient à l'impression du document.
- **D-1347-3** : le **journal des consultations** n'est remis qu'à `AUD` (AD-17 : lisible par `AUD` seul). L'export demandé par `DT` le dit « réservé à l'auditeur » et la complétude le signale. La piste d'audit est remise aux deux.
- **D-1347-4** : santé, pour tous les demandeurs de cette route, même cumulant un rôle de FR-9 : type et existence de la pièce médicale, rien d'autre ; sur un dossier **corporel**, tout texte libre (motif, préjudice, avis, poste d'offre) est remplacé par `MASQUE`. La remise du contenu médical reste hors de cet export.
- **D-1347-5** : complétude. `MANQUANT` : pièce obligatoire attendue, pièces non établies, décision sans motif (garantie, validation, correction d'évaluation, renvoi, sortie du circuit), délégation absente sur une offre, provision inconnue, piste ou journal altéré. `NON_VERIFIABLE` : version, empreinte et cote des pièces, numéro d'archivage et sorties, historique de la provision, règlements et quittances (dossier passé par un ordre), journal réservé. L'export n'est jamais bloqué : la complétude informe la compagnie.
- **D-1347-6** : lot borné à 500 dossiers (paramètre) ; au-delà, refus `LOT_TROP_VASTE`. Cible H-164 (100 dossiers en moins de 30 minutes) en paramètre.
- **D-1347-7** : aucune collection neuve. La trace de la demande est le journal des consultations (une ligne par dossier, écran `CRCA_EXPORT` ou `CRCA_COMPLETUDE`) ; la ligne de la demande est écrite avant la lecture du journal, qui la contient donc.
- **D-1347-8** : les réclamations, les signaux de fraude et les constats du contrôle interne ne sont pas dans la liste de FR-211 : hors export.

## Questions au PO (défaut appliqué)

- **Q-PO-1347-1** : `DT` doit-il recevoir le journal des consultations dans le dossier CRCA (FR-211) malgré AD-17 ? *Défaut : non (D-1347-3).*
- **Q-PO-1347-2** : « exercice » est-il celui de survenance ? *Défaut : oui (D-1347-1).*
- **Q-PO-1347-3** : une validation sans motif écrit est-elle un manque ? *Défaut : oui (AD-17 : une décision porte pièces, règle, motif et auteur).*

## Contrat

Routes sous `/api/v1/sinistres/crca`, rôles `AUD` et `DT`, `roleExerce` obligatoire et présent dans le jeton, portée réseau appliquée, `Cache-Control: no-store`, en lecture seule au manifeste.

Critères communs : `numero` **ou** au moins un de `exercice` (AAAA), `branche`, `du` + `au` (AAAA-MM-JJ).

| Route | Rend |
|---|---|
| `GET completude` | `demande {reference, le, par {id, nom, role}, criteres}`, `total`, `complets`, `dossiers[{dossierId, reference, numero?, verdict: COMPLET\|A_VERIFIER\|INCOMPLET, points[{code, etat: MANQUANT\|NON_VERIFIABLE, libelle, detail?}]}]` |
| `GET export` | `application/zip` : `dossier-de-controle.html`, `tableur/{dossiers,completude,pieces,decisions,echanges,provision,piste-audit}.csv`, `tableur/journal.csv` (`AUD` seul), `empreintes.txt` (SHA-256 de chaque fichier) ; en-tête `X-Empreinte-SHA256` (l'archive) |

**Refus :** `DROIT_INSUFFISANT` (403), `DOSSIER_INTROUVABLE`, `AUCUN_DOSSIER` (404), `SELECTION_EXIGEE`, `SELECTION_AMBIGUE`, `PERIODE_INVALIDE` (400), `LOT_TROP_VASTE`, `PERIMETRE_TROP_VASTE` (409), `JOURNAL_INDISPONIBLE` (503).

**Journal des consultations :** écrans `CRCA_COMPLETUDE` et `CRCA_EXPORT`, une ligne par dossier. **Aucune collection, aucun index, aucun fait Kafka.**

**Paramètres :** `crca/crca-2026.1.json` (empreinte testée).

## Ce qui est « non disponible » et à qui on le demande

| Donnée de FR-211 | Demande à |
|---|---|
| version, empreinte, cote papier d'une pièce ; numéro d'archivage ; sorties d'archive (FR-171) | `ged` (EPIC-219) |
| règlements, quittances, chèques | groupe C, chaîne paiement |
| historique des mouvements de provision (seul le dernier est lu) | `assurance` |

## Reste (hors 1347)

Écran (`prospera-app`) ; contenu des pièces (les fichiers restent dans `ged`) ; contenu médical par accès par dossier (AD-26) ; production en file pour un lot au-delà de la borne.

## Livraison (poste 2)

**Statut : `code`** (2026-12-25). Sinistres PR #50 (`MNV-1347`, tête `929f7ce`, base `MNV-1346`), non fusionnée.

**Ce qui est livré** (`src/modules/sinistres/crca/`) : les deux lectures `completude` et `export` ; l'archive (document
HTML, tableurs, `empreintes.txt`) ; deux écrans au journal des consultations ; aucune collection ni fait neuf. La
période de la piste d'audit et celle du dossier de contrôle se lisent par la même fonction (`lirePeriode`).

**Preuves** (sans Docker, `mongod` 7.0.14 local en jeu de répliques, arrêté ensuite) :

- suite complète après le dernier changement : 2 380 passés, 5 en échec, 1 sauté sur 2 386 (99 s) ; les 5 échecs sont les
  2 suites de câblage, faute du module Kafka natif sous win32 (avec une doublure hors dépôt : 5/5) ;
- e2e avec la même doublure : 57/57, dont 2 du dossier CRCA avec la vraie chaîne de gardes ;
- sur MongoDB réel, l'archive est identique à l'octet à celle produite en mémoire, aucune empreinte en faute ; lot de
  100 dossiers : export en 1,7 s seul, 4,5 s pendant la suite complète (cible H-164 : 30 minutes ; dossiers de banc
  à cinq lignes d'audit, sans la charge d'une pile) ;
- 57 règles mutées, 57 rouges (deux survivaient à la première passe, leurs tests sont ajoutés) ;
- l'archive s'ouvre avec `unzip` et avec .NET ; `tsc`, eslint, prettier et `nest build` propres.

**Suite de 1346 relancée avant le code** (`MNV-1346`, tête `9350b58`, poste peu chargé) : 2 280 passés, 5 en échec
(les 2 mêmes suites Kafka), 1 sauté sur 2 286, en 149 s. **Aucun délai dépassé** : les 35 échecs notés en 1346 venaient
de la charge du poste ; rien à corriger.

**Reste au poste 1** : `docker compose up` (câblage `CrcaController`, `CrcaService`) ; suites de câblage et Kafka sans
doublure ; un export sur la pile avec des dossiers créés par les vraies commandes, ouvert dans un tableur et un
navigateur ; mesure à volume réel ; rebase de la pile jusqu'à #49 puis #50 (l'empreinte du manifeste change).

**Limites**

- Le document est en HTML (PDF par impression) ; les fichiers des pièces restent dans `ged`.
- Le journal est vérifié ligne par ligne : une ligne supprimée en base ne se voit pas ici (voir `journal/…/integrite`).
- L'archive est construite en mémoire et rendue dans la requête : au volume réel, un lot de 500 reste à mesurer.
- Les noms des acteurs ne sont connus que des gestionnaires du registre : le reste est désigné par son identifiant.
