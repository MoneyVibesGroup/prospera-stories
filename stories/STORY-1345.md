# STORY-1345 : le cockpit des sinistres par rôle et par portée

Status: in-progress (poste 2). Fiche et contrat écrits le 2026-12-24, avant le premier commit de code.

**Complexité :** forte (dix-sept indicateurs, une seule source pour le nombre et pour sa liste, des droits différents par rôle)

**Épic :** EPIC-216 (le pilotage et le contrôle interne). **Dépôt :** `prospera-sinistres-service` (dossier neuf `pilotage/`). Aucune modification du paiement, de Docker, de la table des transitions ni de `dossiers/`.
**Lot :** lot 9 du poste 2, n° 1 (1345 → 1350), PR empilée sur `MNV-1326`. **Dépend de :** 998 (files), 999 (silence), 989 (échéances), 1002 (registre des gestionnaires), 1003 et 1291 (délégation), 1004 (portée), 1324 (journal).
**Ancrage :** FR-206, FR-207, FR-212, FR-213, FR-228, AD-8, AD-27, H-167, H-168, H-184.

---

## Pourquoi

La direction ne doit plus « ne pas voir ce qui se passe réellement ». Chaque rôle a son cockpit ; chaque nombre vient des dossiers, se recalcule à la demande et mène à la liste de ce qu'il compte.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Chaque rôle (`DG`, `DT`, `RESP`, `GEST`, `GREC`, `AUD`, `ACC`, `CPT`) reçoit sa vue et sa portée ; un rôle qu'il n'a pas, `ADMIN` ou un autre rôle : refus, sans aucune donnée | tests, e2e |
| AC-2 | Dossiers par statut, branche et volet ; `GEST` ne compte que ses dossiers, `GREC` les recours | tests |
| AC-3 | « Bloqués » donne la cause : pièce attendue, expertise non rendue, garantie à décider, non affecté, validation attendue, signal non écarté | tests, mutations |
| AC-4 | « Sans action » : 30 jours sans écriture (paramètre du silence), par gestionnaire et étape, `REGLE` compris | tests, mutations |
| AC-5 | Charge par gestionnaire : dossiers, points pondérés, montants évalué et validé ; payé et reste « non disponible » | tests |
| AC-6 | Pièces attendues par canal de relance et ancienneté ; bloquante depuis plus de 30 jours signalée ; aucun code de pièce médicale | tests, mutations |
| AC-7 | Validations en attente avec le niveau, le valideur attendu et l'ancienneté, au cumul anti-fractionnement | tests, mutations |
| AC-8 | Délais qui expirent, légaux et internes, avec départ, terme et jours restants | tests |
| AC-9 | Délais déclaration → ouverture → évaluation (une étape sans horodatage comptée à part), stock par tranche, taux des accusés, des offres, des délais légaux et de traitement tenus, numérisation | tests, mutations |
| AC-10 | Le total d'une liste égale le nombre du cockpit, pour chaque indicateur et chaque répartition | test qui parcourt tout |
| AC-11 | Changer un dossier de test change l'indicateur sans autre geste | un test par indicateur |
| AC-12 | Chaque indicateur porte sa définition (ce qu'il compte, départ, arrêt, périmètre), sa source, son propriétaire et l'heure du calcul | tests |
| AC-13 | Export tableur d'un indicateur : mêmes lignes que la liste, sans formule injectée ; tracé au journal | tests, e2e |
| AC-14 | Rien n'est écrit au dossier ; les trois routes sont en lecture seule au manifeste | invariant |

## Décisions retenues par défaut (contestables)

- **D-1345-1** : le calcul se fait dans `sinistres`, à chaque lecture, sans cache ni fait Kafka. `actualisation` vaut 0 à 5 minutes (H-167) sans rien tenir à jour. `dashboard-service` lira ces routes (hors story).
- **D-1345-2** : le rôle choisit la vue. Aucun paramètre ne demande la vue d'un autre rôle (FR-228).
- **D-1345-3** : `GEST` voit sa corbeille (volet du registre ET gestionnaire = lui) ; `GREC` les recours ; `CPT` sa portée (`ORDRE_EMIS`, `CHEQUE_A_REMETTRE`, `REGLE`) ; les autres la portée de FR-6, réseau compris.
- **D-1345-4** : « ouvert » = non terminal, donc `REGLE` compris (le dossier attend sa clôture). Défaut corrigé à la source : les files « à surveiller », « à relancer » et « muets » (FR-144, « non terminal ») oubliaient `REGLE`.
- **D-1345-5** : défaut corrigé à la source : les gestes de la file « à valider » jugeaient la délégation sur le montant évalué seul, sans le cumul anti-fractionnement que la validation applique.
- **D-1345-6** : un dossier bloqué compte une fois ; la répartition par cause peut dépasser le total (plusieurs causes).
- **D-1345-7** : le signal s'affiche « dossier suspendu » (`DOSSIER_SUSPENDU`) à `GEST`, `GREC`, `ACC` et `CPT` (FR-133) ; « signal non écarté » aux autres.
- **D-1345-8** : un code de pièce médicale s'affiche `DOCUMENT_MEDICAL` pour tous ; aucune gravité ni donnée de santé dans une liste. La charge pondérée se liste par gestionnaire, jamais par dossier (les points d'un dossier disent sa gravité).
- **D-1345-9** : « validé » = le montant de la dernière décision de validation qui n'est pas sans effet. Payé, reste à payer et tout ce qui vient d'un règlement, d'une quittance, d'un chèque ou d'un rapprochement : **non disponible**, jamais 0.
- **D-1345-10** : « délai cible par volet » = l'échéance interne `DELAI_DE_TRAITEMENT` du référentiel (45, 21, 30, 90 jours). Aucune cible n'est inventée pour déclaration → ouverture ni ouverture → évaluation : leur moyenne seule est donnée.
- **D-1345-11** : un dossier sorti du circuit (`REJETE`, `SANS_SUITE`) dont une échéance n'est pas arrêtée n'entre pas dans le taux (ni tenue, ni manquée).
- **D-1345-12** : la lecture est bornée à 50 000 dossiers ; au-delà, la réponse dit `plafonne: true` (les chiffres sont alors partiels).

## Questions au PO (défaut appliqué)

- **Q-PO-1345-1** : un dossier `REGLE` doit-il aussi rester dans la corbeille du gestionnaire jusqu'à sa clôture ? *Défaut : la corbeille n'est pas changée ; le cockpit et les files de silence le comptent.*
- **Q-PO-1345-2** : `AUD` voit-il la charge et les montants par gestionnaire ? *Défaut : oui (FR-6 : tout en lecture).*
- **Q-PO-1345-3** : quelles cibles pour déclaration → ouverture et ouverture → évaluation ? *Défaut : aucune, moyennes seules.*
- **Q-PO-1345-4** : H-168 (délais d'accusé et d'offre du mémoire, à transposer au Togo). *Défaut : mesurés sur les échéances internes du référentiel.*

## Contrat

Trois routes `GET`, sous `/api/v1/sinistres/pilotage`, en lecture seule, `Cache-Control: no-store`. `roleExerce` obligatoire et présent dans le jeton.

| Route | Rend |
|---|---|
| `cockpit?roleExerce` | `roleExerce`, `vue`, `calculeLe`, `actualisationMinutes`, `dossiers`, `plafonne`, `onglets[{code, libelle, indicateurs[]}]`, `indicateurs[]`, `nonDisponibles[{code, libelle, raison, attenduDe}]`, `gestionnaires{id: nom}` |
| `indicateurs/{code}/lignes?roleExerce&<dimensions>&limite&page` | le même résumé de l'indicateur, filtré, puis `lignes[{dossierId, numero, dimensions, valeur?, detail?}]` |
| `indicateurs/{code}/export?roleExerce&<dimensions>` | CSV `;`, toutes les lignes |

**Un indicateur** : `code`, `libelle`, `definition{compte, depart, arret, perimetre}`, `source`, `proprietaire`, `mesure` (`NOMBRE`, `SOMME`, `MOYENNE_JOURS`, `TAUX`), `total`, `n`, selon la mesure `nonMesurables` ou `oui`/`non`/`enCours`, `repartitions{dimension: [{valeur, n, total}]}`. `total` et `taux` valent `null` quand rien ne se mesure.

**Indicateurs :** `DOSSIERS_PAR_STATUT`, `DOSSIERS_OUVERTS`, `DOSSIERS_BLOQUES`, `DOSSIERS_SANS_ACTION`, `CHARGE_DOSSIERS`, `CHARGE_PONDEREE`, `MONTANT_EVALUE`, `MONTANT_VALIDE`, `PIECES_ATTENDUES`, `VALIDATIONS_EN_ATTENTE`, `DELAIS_QUI_EXPIRENT`, `DELAI_DECLARATION_OUVERTURE`, `DELAI_OUVERTURE_EVALUATION`, `STOCK_PAR_TRANCHE`, `ACCUSES_DANS_LE_DELAI`, `OFFRES_DANS_LE_DELAI`, `DELAIS_LEGAUX_TENUS`, `TRAITEMENT_DANS_LE_DELAI`, `NUMERISATION`.

**Dimensions filtrables :** communes `statut`, `branche`, `volet`, `gestionnaireId` ; propres à l'indicateur (`cause`, `canal`, `tranche`, `demandeA`, `bloquante`, `alerte`, `niveau`, `etape`, `valideur`, `nature`, `code`, `etat`, `tenu`, `mesurable`, `numerisee`). Une dimension inconnue de l'indicateur : `FILTRE_INCONNU`.

**Refus :** `DROIT_INSUFFISANT` (403), `INDICATEUR_INCONNU` (404, y compris un indicateur hors de la vue du rôle), `FILTRE_INCONNU` (400).

**Paramètres :** `pilotage/pilotage-2026.1.json` (empreinte testée) : actualisation 5 minutes, alerte d'une pièce bloquante à 30 jours, tranches 7 / 30 / 90, plafond 50 000. Le silence (30 jours), la délégation et les échéances viennent de leurs paramètres existants.

**Journal :** écrans `PILOTAGE` (cockpit et listes : le refus seul est tracé, D-1324-7) et `PILOTAGE_EXPORT` (tracé). **Manifeste :** les trois routes en lecture seule. **Collections et index :** aucun neuf.

## Reste (hors 1345)

Affichage (`dashboard-service`, `prospera-app`) ; état hebdomadaire des déclarations avec visa (FR-206) et des recours ; vue finance et exploitation (FR-229) ; le brief (FR-208) ; honoraires à viser et experts surchargés (module `expertises`) ; alertes poussées (`notification`).
