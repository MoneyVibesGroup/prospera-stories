# STORY-1396 : la déclaration complète et les pièces demandées

Status: code (poste 2, 2026-12-25) — à intégrer par le poste 1.

**Complexité :** moyenne. **Épic :** EPIC-212 — **Dépôt :** `prospera-sinistres-service`.
**Lot :** poste 2 (demandes nées de PRA-104). **Dépend de :** 1000, 1001, 1368, 1392 (tête de pile `MNV-1392`).
**Ancrage :** FR-34, FR-44, FR-46, FR-268 ; AD-8, AD-12, AD-26.
**Hors story :** `paiement`, `ged` (sources `TELEPHONE`, `COURTIER`), la lecture d'une police par numéro, correction des circonstances après la déclaration, référentiel des unités de police, tout écran, tout fichier Docker. `machine/` intacte.

## Pourquoi

L'écran « Déclarer » écrit le délit de fuite et l'état du constat dans le texte libre, et recopie la liste des pièces : il exige un rapport de police quand aucun n'est nécessaire.

## Critères d'acceptation

| # | Critère | Preuve |
|:--:|---|---|
| AC-1 | La déclaration porte `delitDeFuite`, `constat` (`ABSENT`, `UN_COTE`, `DEUX_COTES`), `constatConteste`, `quiDeclare` (`ASSURE`, `CONDUCTEUR`, `VICTIME`, `AYANT_DROIT`, `COURTIER`, `TIERS`, `AUTRE`), `uniteDuPv` (`type` `POLICE` ou `GENDARMERIE`, `nom`), tous facultatifs ; valeur hors liste refusée | tests, e2e |
| AC-2 | Délit de fuite et constat des deux côtés : `CONSTAT_INCOHERENT_AVEC_LA_FUITE`, avec sa phrase ; rien n'est écrit | tests, mutations |
| AC-3 | Le rapport de police des accidents de la route n'est exigé que si : blessé ou décès, délit de fuite, constat absent, constat contesté, ou carte brune (paramètre) | tests, mutations |
| AC-4 | Constat absent : le constat amiable n'est pas exigé | tests, mutations |
| AC-5 | Pas de suivi du procès-verbal quand aucune pièce de police n'est exigée ; au corporel automobile il l'est toujours, et l'échéance `PROCES_VERBAL_ACCIDENT` reste cohérente | tests |
| AC-6 | La carte brune saisie après la déclaration ajoute le rapport de police ; retirée, elle enlève la pièce qu'elle seule justifiait, si elle n'est pas reçue | tests, mutations |
| AC-7 | `GET /sinistres/pieces-demandees` (avant le dossier) et `GET /sinistres/dossiers/{id}/pieces-demandees` rendent les pièces avec libellé, destinataire, obligation et raisons en phrases ; droit par `peut()`, portée respectée | tests, e2e, mutations |
| AC-8 | L'unité saisie à la déclaration sert à la relance du procès-verbal quand aucune autre n'est connue | tests, mutations |

## Décisions retenues (contestables)

- **D-1396-1** : « blessé ou décès » = type `AUTO_CORPOREL`, volet `CORPOREL`, ou gravité `GRAVE` / `MORTEL`. Une gravité `LEGER` ou `MODERE` sur un dossier matériel ne suffit pas (elle peut dire l'ampleur des dégâts).
- **D-1396-2** : la condition porte sur les accidents de la route (`AUTO_CORPOREL`, `AUTO_MATERIEL`, `AUTO_COLLISION`). Le vol garde le rapport de police obligatoire ; les procès-verbaux des autres types (`PROCES_VERBAL`) sont inchangés.
- **D-1396-3** : paramètre `pieces-2026.2` (empreinte) ; `2026.1` reste publié. La liste d'un dossier déjà déclaré est figée : aucune reprise.
- **D-1396-4** : constat absent ⇒ le constat amiable sort de la liste (il retiendrait le dossier pour toujours). « Contesté » est un booléen à part : un constat contesté existe.
- **D-1396-5** : constat non renseigné ≠ constat absent : il n'exige rien.
- **D-1396-6** : pas de référentiel des unités : l'unité est un type et un nom, la même forme que celle du procès-verbal (1368).
- **D-1396-7** : une pièce conditionnelle porte `exigeePour` (codes) au dossier ; seules celles-là peuvent être retirées.

## Questions au PO (défaut appliqué)

- **Q-PO-1396-1 — La carte brune exige-t-elle le rapport de police ?** Défaut : oui (paramètre `carteBrune`).
- **Q-PO-1396-2 — Un vol sans blessé exige-t-il le rapport de police ?** Défaut : oui, inchangé.
- **Q-PO-1396-3 — Les circonstances doivent-elles être obligatoires à la déclaration automobile ?** Défaut : non (les canaux WhatsApp et courrier ne les donnent pas toujours).

## Contrat

- `POST /api/v1/sinistres/dossiers` : `declaration.{delitDeFuite, constat, constatConteste, quiDeclare, uniteDuPv}`.
- `GET /api/v1/sinistres/pieces-demandees?typeSinistre&volet&gravite&delitDeFuite&constat&constatConteste&carteBrune` et `GET /api/v1/sinistres/dossiers/{id}/pieces-demandees` : `{versionDesPieces, typeSinistre, pieces:[{code, libelle, obligatoire, demandeA, demandeALibelle, exigeePour?, etat?, recueLe?, motif?}], rapportDePolice:{exige, raisons}}`. Droit `sinistres:declaration:saisir` ou `sinistres:dossier:consulter`.
- Refus neufs : `CONSTAT_INCOHERENT_AVEC_LA_FUITE` (400).
- Aucune collection, aucun index, aucun fait neuf.

## Livraison (poste 2)

- **Code :** `prospera-sinistres-service` PR #65, branche `MNV-1396` (tête `30c919e`), base `MNV-1392`. Non fusionnée.
- **Remplace le défaut de Q-PO-1368-1** : le rapport de police n'est plus exigé à toute collision automobile.
- **Corrigé à la source :** un booléen reçu en texte (`"false"`, `"oui"`) valait `true` (conversion implicite) ; décorateur `BooleenStrict` sur les booléens des corps de `dossiers` et des gestionnaires.
- **Preuves :** référence sur la base 3 261 verts et 1 sauté ; après : `tsc` 0, lint 0, build, unitaires 3 281 verts et 1 sauté (mongod local, doublure Kafka), e2e 110/110, 26 mutations rouges.
- **Reste au poste 1 :** `docker compose up`, MongoDB et Kafka réels, suites de câblage, rebase de la pile.
