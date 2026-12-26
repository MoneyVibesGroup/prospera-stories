# STORY-1417 : des listes par métier, sans ouvrir les dossiers un par un

Status: code (poste 2, 2026-12-26).

**Complexité :** moyenne. **Épic :** EPIC-214 / 216 — **Dépôt :** `prospera-sinistres-service`.
**Lot :** poste 2 (demande prioritaire de PRA-112). **Dépend de :** 1293, 1365, 1397, 1401 (tête de pile `MNV-1401`).
**Ancrage :** FR-9, FR-84, FR-147 ; D-1324-7 ; AD-8, AD-26.
**Hors story :** `paiement`, `machine/table.ts`, tout écran, les honoraires d'experts à viser (`expertises`), la mission médicale (non servie par `expertises`).

## Pourquoi

L'écran des gestionnaires lit jusqu'à 40 dossiers un par un pour construire ses listes, et chaque lecture s'inscrit au
journal des consultations comme si le dossier avait été ouvert.

## Critères d'acceptation

| # | Critère | Preuve |
|:--:|---|---|
| AC-1 | Quatre listes paginées (`page`, `limite`, `total`), sans trou ni doublon : victimes, réparations, sinistres majeurs, offres à envoyer | tests, e2e |
| AC-2 | Aucune liste n'écrit de ligne de consultation ; un refus en écrit une (la règle des files) | e2e |
| AC-3 | Chaque liste se limite à la portée de l'agent (volet du registre compris) ; sans portée : vide ; « mes dossiers » : les siens seuls | tests, e2e |
| AC-4 | Victimes : victime, qualité, dossier, échéance de l'offre, certificat (attendu ou reçu, date). Aucun contenu médical ; sans droit santé, ni nom de victime ni nature du certificat | tests, e2e |
| AC-5 | Réparations : devis (montant, date), garage, chiffrage de l'expert, écart ; ce que rien ne porte est `null` | tests |
| AC-6 | Sinistres majeurs : capital déclaré, poids, classés par poids décroissant ; seuil réglable par la compagnie | tests |
| AC-7 | Offres à envoyer : assuré ou victime (nom masqué selon le droit santé), échéance, montant validé | tests, e2e |
| AC-8 | Schémas de réponse publiés à l'OpenAPI et respectés par les réponses réelles | e2e |

## Contrat

- `GET /api/v1/sinistres/listes/victimes`, `…/listes/reparations`, `…/listes/sinistres-majeurs` :
  `?roleExerce&perimetre=MES_DOSSIERS|VOLET&page&limite` → `{roleExerce, perimetre, total, page, limite, lignes}`.
- Ligne commune : `dossierId, numero, reference, statut, assure?, gestionnaireId?, gestionnaireNom?, suspendu?,
  libelleDeSuspension?`.
- Victimes (volet corporel) : `+victimes[] {rang|null, qualite|null, nom?}, santeMasquee?, termeDeLOffre?,
  certificatsMedicaux[] {etat: ATTENDU|RECU, le?, type?}, avisDuMedecinConseil: null`.
- Réparations (volet matériel, types automobiles) : `+immatriculation?, devis {montant, le}|null, garage|null,
  auGarage: null, expert {etat, montant}, ecart {etat, montant}`.
- Sinistres majeurs (volet risques divers) : `+capitalDeclare|null, poids {montant, source: PROVISION|EVALUATION}|null` ;
  en tête : `seuil|null, sansPoids, plafonne`.
- `GET /api/v1/sinistres/offres/a-envoyer?page&limite` : `+page, limite` ; par ligne `+numero, volet, assure?,
  victimes? {qualite|null, nom?}, santeMasquee?, montantValide, gestionnaireId?, gestionnaireNom?`.
- Configuration neuve : `SINISTRES_SEUIL_SINISTRE_MAJEUR` (entier, FCFA), absente par défaut.
- Aucun droit, aucune collection, aucun fait Kafka neuf.

## Décisions retenues (contestables)

- **D-1417-1** : aucun droit neuf : les listes s'ouvrent avec les droits des files. `MES_DOSSIERS` demande
  `sinistres:file:corbeille`, `VOLET` demande `file:service` ou `file:responsable` ; défaut : les siens si l'agent a une
  corbeille, sinon le volet.
- **D-1417-2** : le volet de l'agent est porté par sa portée (`sinistres:portee:registre` + volet du registre) ; la
  requête l'applique. Aucune représentation neuve.
- **D-1417-3** : une liste n'est pas une ouverture (D-1324-7) : seul le refus est tracé, comme pour les files.
- **D-1417-4** : une ligne par dossier (la page compte des dossiers), les victimes à l'intérieur ; une victime non
  qualifiée paraît avec `rang` et `qualite` à `null`.
- **D-1417-5** : sans droit santé, le certificat garde son état et sa date, jamais sa nature (initial, final, décès).
- **D-1417-6** : `avisDuMedecinConseil` est `null` : la mission médicale (convocation, avis) n'est servie par aucun
  module (`expertises` le dit). `auGarage` est `null` : le formulaire nomme un garage, rien ne dit que le véhicule y est.
- **D-1417-7** : le devis est celui de l'instruction (pièces + main-d'œuvre), daté du premier enregistrement qui porte
  ce montant ; l'écart est devis moins chiffrage de l'expert.
- **D-1417-8** : capital déclaré = `capitalAssure`, `valeurAssuree` ou `plafondGarantie` de l'instruction, sinon `null`.
  Poids = la provision en vigueur pour qui la lit, sinon le montant évalué ; un poids inconnu se classe en dernier.
- **D-1417-9** : le seuil porte sur le poids ; avec un seuil, les dossiers sans poids sortent de la liste et sont
  comptés (`sansPoids`). La liste lit au plus `dossiersMax` dossiers (`plafonne`).
- **D-1417-10** : les offres à envoyer gardent leur route ; la page par défaut reste large (200).

## Questions au PO

- **Q-PO-1417-1** : quel seuil pour les sinistres « majeurs » ? *Défaut appliqué : aucun, tous les risques divers sont
  classés par poids.*
- **Q-PO-1417-2** : une liste qui nomme des victimes à qui lit la santé doit-elle écrire une ligne au journal ?
  *Défaut appliqué : non, comme les files et le registre des réclamations (Q-PO-1401-1).*

## Livraison (poste 2)

- `prospera-sinistres-service` PR #69, branche `MNV-1417`, tête `f753a89`, base `MNV-1401`, non fusionnée.
- Manifeste : `manifestes/sinistres.manifest.ts` (PR stories #2089, `b4d06232`) : les trois lectures de liste.
- **Prouvé :** `tsc` 0, lint 0, build ; référence sur la base : 3 409 verts, 1 sauté ; après : 155 suites + 1 sautée,
  3 422 verts + 1 sauté (MongoDB en jeu de répliques hors dépôt) ; e2e 22 suites, 124/124 ; 17 mutations rouges.
  Sans Docker, Kafka doublé.
- **Reste au poste 1 :** `docker compose up`, e2e sur la pile, rebase ; `SINISTRES_SEUIL_SINISTRE_MAJEUR` au compose si
  la compagnie fixe un seuil ; `prospera-app` régénère ses types et remplace ses lectures dossier par dossier.
