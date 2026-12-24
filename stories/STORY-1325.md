# STORY-1325 : la fiche « répondre pendant l'appel »

Status: code (poste 2). Fiche écrite le 2026-12-24, après le premier commit de code et avant la PR (écart au rituel, dit ici) ; code rendu le 2026-12-24 : sinistres PR **#46** (`MNV-1325`, base `MNV-1324`), non fusionnée, à intégrer par le poste 1 après #45.

**Complexité :** forte (un écran qui répond à l'assuré sans montrer ce que le lecteur n'a pas le droit de voir)

**Épic :** EPIC-213 (retrouver un dossier). **Dépôt :** `prospera-sinistres-service` (dossier neuf `fiche/`). Aucun fait, aucune modification du paiement, de Docker ni de la table des transitions.
**Lot :** lot 7 du poste 2, n° 4 (1322 → 1326), PR empilée sur `MNV-1324`. **Dépend de :** 1324 (journal), 1068 (provision lue), 1001 (recevabilité), 999 (relances), 1293/1295 (offres).
**Débloque :** 1326 (réclamations).
**Ancrage :** FR-152, FR-153, FR-201, H-122 ; AD-8, AD-26.

---

## Pourquoi

L'assuré appelle et pose quatre questions : où en est mon dossier, avez-vous reçu mon document, quel est le montant, pourquoi n'est-il pas réglé. L'agent y répond en un écran, sans lire à voix haute ce qu'il n'a pas le droit de lire.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | La fiche donne identité, étape (statut et phase), pièces reçues et manquantes (x sur y, avec la liste), gestionnaire, origine, échanges et relances ; elle est recalculée à chaque ouverture | tests purs et de service |
| AC-2 | Cinq montants distincts (évalué, proposé, validé, payé, reste à payer), jamais additionnés ; un montant inconnu n'est jamais 0 | tests |
| AC-3 | La raison d'un règlement non émis vient de l'état du dossier ; sinon « non disponible » | tests |
| AC-4 | La dernière action, et la prochaine avec un rôle et une échéance ; sans échéance sur un dossier vivant, alerte rouge | tests |
| AC-5 | La fraîcheur du LC : « périmée » quand aucun transport n'est frais ; la date de lecture connue | tests, consommateur, MongoDB réel |
| AC-6 | La provision n'est servie qu'à `GEST`, `RESP`, `DG`, `DT`, `CPT`, `AUD` | tests |
| AC-7 | Le téléphone n'est jamais servi en clair par la fiche ni par une vue du dossier : deux chiffres visibles | tests, e2e |
| AC-8 | Le révéler est un appel distinct, réservé aux rôles qui rappellent l'assuré, tracé au journal (refus compris) | e2e |
| AC-9 | Santé (AD-8) : d'un dossier corporel, qui ne lit pas la santé ne reçoit ni circonstances, ni gravité, ni victime, ni préjudice ; d'une pièce médicale, ni fichier ni motif | tests, e2e |
| AC-10 | Version imprimable avec l'heure (serveur) et l'auteur | tests, e2e |
| AC-11 | Chaque lecture (fiche, impression, téléphone) écrit sa ligne au journal ; elle reste ouverte en lecture seule | invariant, e2e |

## Décisions retenues par défaut (contestables)

- **D-1325-1 : le masquage est au serveur, sur toute vue du dossier**, pas seulement sur la fiche. `declaration.telephone` devient `declaration.telephoneMasque` dans toutes les vues (`GET …/dossiers/{id}` et réponses des commandes). Sans lecteur connu, tout est masqué.
- **D-1325-2 : santé** : lisent `RESP`, `MED` et le `GEST` corporel affecté. `DG` et `DT` sont masqués tant que l'accès par dossier (AD-26) n'existe pas.
- **D-1325-3 : révèlent le téléphone** `ACC`, `GEST`, `GREC`, `RESP`, `CPT`. Un `GET` distinct, `Cache-Control: no-store`, donc encore possible en lecture seule.
- **D-1325-4 : les montants** : évalué = `montantEvalue` ; proposé = dernière offre **envoyée** ; validé = décision de validation en cours, à défaut engagée ; payé = « non disponible » ; reste à payer = « non disponible », sauf le zéro que le dossier porte après un refus de prise en charge (transition 13).
- **D-1325-5 : la prochaine action** est déduite du statut (paramètres versionnés) ; son échéance est la relance due, sinon le terme ouvert le plus proche (délai de réponse à l'offre compris).
- **D-1325-6 : les échanges** montrent date, canal, auteur, destinataire et objet, jamais le texte libre. Un courrier produit par le système a pour auteur `AUTOMATIQUE`.
- **D-1325-7 : la fraîcheur** vient des états publiés par `liaison-assureur` pour l'objet `police` (`PERIMEE` = plus vieille que le double). `sinistres` garde désormais `derniereLectureLe` ; la date montrée est la plus récente **connue** (fait ou recevabilité du dossier).
- **D-1325-8 : la provision de la fiche suit FR-152** (`CPT` compris) ; la vue du dossier garde sa liste (D-1068-4).
- **D-1325-9 : l'auteur de l'impression** est l'identifiant et les rôles du jeton, le nom du registre quand l'agent y est ; l'écran résout « Prénom Nom ».

## Dépendance à la chaîne paiement (groupe C, poste 1)

`payé`, `reste à payer` et le motif détaillé d'un règlement non émis après l'accord ne sont **pas au dossier** sur cette base. La fiche les dit « non disponibles ». Ils viendront de la chaîne de STORY-1296, 1297 et 1311 : quand elle range ces valeurs au dossier, `fiche/fiche.ts` (`montantsDe`, `raisonSansReglement`) les lit.

## Questions au PO (défaut appliqué)

- **Q-PO-1325-1 : `DG` et `DT` lisent-ils la santé sans accès par dossier ?** Défaut : non.
- **Q-PO-1325-2 : l'urgence corporelle (un drapeau) est-elle une donnée de santé à masquer ?** Défaut : non, elle range les files ; le journal la compte comme lecture de santé.
- **Q-PO-1325-3 : quelles coordonnées pour « le gestionnaire et son contact » ?** Le registre n'en porte aucune. Défaut : `contact: null`.
- **Q-PO-1325-4 : la vue de l'offre montre le téléphone du bénéficiaire et le numéro de la pièce d'identité en clair** (FR-153). Défaut : inchangée en 1325 ; à traiter par une story sur l'offre, avec sa révélation tracée.
- **Q-PO-1325-5 : les textes libres d'un dossier corporel (relances, motifs) doivent-ils être masqués sur la vue du dossier ?** Défaut : non ; la fiche n'en montre aucun.

## Contrat

**Lecture** : `GET /api/v1/sinistres/dossiers/{id}/fiche` ; `…/fiche/impression` ; `…/telephone`. Portée de STORY-1004 (hors portée : `DOSSIER_INTROUVABLE`).
**Refus** : `DOSSIER_INTROUVABLE`, `TELEPHONE_ABSENT` (404), `DROIT_INSUFFISANT` (403), `JOURNAL_INDISPONIBLE` (503).
**Changement de contrat** : `declaration.telephone` disparaît des vues du dossier (`telephoneMasque`), `santeMasquee` apparaît.
**Journal** : écrans `FICHE`, `FICHE_IMPRESSION`, `TELEPHONE`.
**Données** : `sinistres_fraicheur_lc.derniereLectureLe` (facultatif). **Faits** : aucun publié, aucun consommateur ajouté. **Manifeste** : trois lectures en lecture seule.

## Reste (hors 1325)

Numéro d'archivage (EPIC-219), dossiers repris, accès santé par dossier (AD-26), coordonnées du gestionnaire, réclamations (1326), tout écran.

---

## Livraison (poste 2)

**2026-12-24** : `prospera-sinistres-service` **#46** (`MNV-1325`, tête `6886da8`, base `MNV-1324`, non fusionnée, empilée sur #45) :

- `fiche/` (neuf) : `fiche.ts` (composition pure), `masquage.ts` (ce que chaque lecteur reçoit), `parametres.ts` et `fiche-2026.1.json` (empreinte testée), `fiche.service.ts`, `fiche.controller.ts`.
- **Q-PO-1324-4 traitée** : d'un dossier corporel, `ACC` ne reçoit plus ni circonstances, ni gravité, ni victime, ni préjudice, ni motif de pièce médicale, dans la fiche comme dans les vues du dossier.
- `liaison/` : `derniereLectureLe` du fait de fraîcheur est gardée, et les états se relisent par objet.
- Manifeste : trois lectures neuves, source au commit `09dac4a9` (prospera-stories #1882), copie à l'octet.
- **Prouvé sans Docker** : suite complète 2041 tests verts, 5 rouges, 1 ignoré (98 suites vertes) avec un `mongod` 7.0.14 local en jeu de répliques, hors dépôt, arrêté ensuite ; les 2 suites rouges (`app.module.invariant`, `app-cablage.invariant`, prébuild Kafka absent sous win32) passent 5/5 avec une doublure **hors dépôt** ; e2e avec la même doublure 47/47 ; `nest build`, `tsc`, eslint, prettier propres ; **26 règles mutées, 26 rouges** (deux survivaient à la première passe, les tests manquants ont été ajoutés).

**Reste à prouver sur le poste 1**
- `docker compose up` du service (câblage Nest : `FicheController`, `FicheService`) ; suites de câblage et Kafka sans doublure.
- Un vrai fait `liaison-assureur.fraicheur.changed@1` range sa date de lecture.
- Rebase de la pile #34 → #39, #43, #44, #45, puis #46 (l'empreinte du manifeste change).

**Limite nommée** : `liaison-assureur` ne publie la fraîcheur qu'au changement d'état ; tant que la donnée est fraîche, la date montrée est la dernière **connue**, pas forcément la dernière lecture.
