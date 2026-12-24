# STORY-1326 : les réclamations des assurés

Status: code (poste 2). Fiche et contrat écrits le 2026-12-24, avant le premier commit de code (docs #1886) ; code rendu le 2026-12-24 : sinistres PR **#47** (`MNV-1326`, base `MNV-1325`), non fusionnée, à intégrer par le poste 1 après #46.

**Complexité :** forte (un objet neuf à côté du dossier, des délais, des alertes et une donnée de santé possible dans le texte libre)

**Épic :** EPIC-213 (retrouver un dossier). **Dépôt :** `prospera-sinistres-service` (dossier neuf `reclamations/`). Aucune modification du paiement, de Docker ni de la table des transitions.
**Lot :** lot 7 du poste 2, n° 5 et dernier (1322 → 1326), PR empilée sur `MNV-1325`. **Dépend de :** 1324 (journal), 1325 (masquage), 989 (échéancier), 1004 (portée), 1002 (registre des gestionnaires).
**Ancrage :** FR-156, H-125, annexe D (`reclamation.*`) ; AD-8, AD-17, AD-26, AD-27.

---

## Pourquoi

Un assuré ou une victime se plaint. La compagnie doit dire qu'elle a reçu, répondre, et ne pas laisser dormir. La réclamation se juge contre le dossier sans jamais le changer, et les motifs qui reviennent nourrissent le plan d'action de la qualité.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Une réclamation porte canal, date de réception, motif codé, exposé, réclamant, dossier, agent traitant, auteur et heure de saisie | tests |
| AC-2 | Réception et saisie de jours différents : motif exigé ; réception future ou antérieure à la survenance : refus | tests |
| AC-3 | La saisie est idempotente (même clé, même réponse ; même clé, autre corps : refus) | tests |
| AC-4 | Accusé J+5, réponse J+30, escalade J+60 : termes figés à la saisie, depuis la réception, paramètres versionnés | tests |
| AC-5 | L'échéancier existant pose et constate un jalon par terme, une seule fois par époque ; une étape faite arrête le sien | tests, BullMQ simulé |
| AC-6 | `RESP` voit les trois alertes ; `DG` voit celles de J+60 ; aucune pour une étape faite | tests, e2e |
| AC-7 | La réponse porte un verdict (fondée / non fondée), un texte et au moins une preuve qui existe au dossier | tests |
| AC-8 | La clôture est un geste distinct, qui exige la réponse | tests |
| AC-9 | Le plan d'action ouvre une ligne à 3 réclamations d'un motif dans 365 jours ; lu par `RESP`, `DG`, `AUD` | tests, e2e |
| AC-10 | **Rien au dossier ne change** : ni le document, ni sa piste d'audit, ni ses jalons, ni l'index | tests, e2e |
| AC-11 | Santé (AD-8) : d'un dossier corporel, qui ne lit pas la santé ne reçoit ni exposé, ni réponse, ni commentaire, ni nom de victime, ni pièce médicale citée | tests, e2e |
| AC-12 | Toute lecture des réclamations d'un dossier écrit sa ligne au journal ; les listes et les écritures tracent leur refus | invariant, e2e |
| AC-13 | Hors portée : `DOSSIER_INTROUVABLE` ; rôle insuffisant : `DROIT_INSUFFISANT` | tests, e2e |

## Décisions retenues par défaut (contestables)

- **D-1326-1 : un agrégat à part**, collection `sinistres_reclamations`. Rien n'est écrit au dossier, pas même une ligne d'audit (la chaîne d'audit est portée par le document du dossier). L'histoire de la réclamation est tenue dans son propre objet, en ajout.
- **D-1326-2 : référence** `<DEC>/R<n>`, unique par dossier.
- **D-1326-3 : les délais** sont en jours calendaires depuis la **réception**, figés à la saisie avec la version des paramètres (`reclamations-2026.1.json`).
- **D-1326-4 : les canaux** : guichet, courrier, appel, e-mail, SMS, WhatsApp. **Les motifs** : liste codée (délai, montant, refus, règlement non reçu, accueil et information, expertise, autre) ; le compte de récurrence porte sur ce code.
- **D-1326-5 : une réponse envoyée sans accusé préalable vaut accusé** pour l'alerte J+5 ; l'absence d'accusé reste lisible.
- **D-1326-6 : clôture explicite** après la réponse ; « encore ouverte à J+60 » veut dire non close.
- **D-1326-7 : la preuve citée** désigne un élément du dossier (pièce, échéance, courrier, relance, offre, ligne d'audit). Le serveur vérifie qu'il existe et compose lui-même son libellé et sa date ; l'agent n'écrit qu'un commentaire.
- **D-1326-8 : les alertes** sont les jalons de l'échéancier existant (même file BullMQ, même époque, constat unique), rangés sur la réclamation. La liste des alertes se calcule à la lecture depuis les termes : elle est juste même si Redis a manqué.
- **D-1326-9 : le plan d'action est calculé** à partir des réclamations (jamais supprimées) : une ligne par motif et par série où 3 réclamations tiennent dans 365 jours, fondées ou non.
- **D-1326-10 : l'envoi est constaté, pas fait** : l'agent enregistre le canal et la date d'envoi de l'accusé et de la réponse. L'envoi physique est à `notification` (demande au groupe B).
- **D-1326-11 : les rôles** : saisir et accuser `ACC`, `GEST`, `GREC`, `RESP` ; répondre et clore `GEST`, `GREC`, `RESP` ; changer l'agent traitant `RESP` ; lire les réclamations d'un dossier qui le voit (portée).
- **D-1326-12 : agent traitant** par défaut : le gestionnaire du dossier, sinon l'auteur de la saisie.
- **D-1326-13 : aucun fait publié.** `sinistres.reclamation.changed@1` est déclaré au manifeste, mais aucun consommateur ne l'attend : son schéma viendra avec l'envoi (groupe B).

## Questions au PO (défaut appliqué)

- **Q-PO-1326-1 (H-125) : l'escalade à J+60 monte-t-elle au `DG` ?** Défaut : oui.
- **Q-PO-1326-2 : la réponse clôt-elle la réclamation ?** Défaut : non, clôture explicite.
- **Q-PO-1326-3 : l'agent qui a instruit le dossier peut-il répondre à la réclamation qui le vise ?** Défaut : oui, son nom est tracé.
- **Q-PO-1326-4 : délais en jours calendaires ou ouvrés ?** Défaut : calendaires (annexe D dit « jours »).
- **Q-PO-1326-5 : le plan d'action compte-t-il les seules réclamations fondées ?** Défaut : toutes.

## Contrat

Sous `/api/v1/sinistres`, rôles lus du jeton, portée de STORY-1004 :

| Route | Rôles | Objet |
|---|---|---|
| `POST dossiers/{id}/reclamations` | `ACC`, `GEST`, `GREC`, `RESP` | saisir (`cleIdempotence`, `canal`, `recueLe`, `motifDeSaisieTardive?`, `motif`, `expose`, `reclamant {qualite, nom?}`) |
| `GET dossiers/{id}/reclamations` et `…/{reclamationId}` | qui voit le dossier | lire (journal : `RECLAMATIONS`, `RECLAMATION`) |
| `POST …/{reclamationId}/accuse` | `ACC`, `GEST`, `GREC`, `RESP` | `canal`, `envoyeLe?` |
| `POST …/{reclamationId}/reponse` | `GEST`, `GREC`, `RESP` | `verdict` (`FONDEE`, `NON_FONDEE`), `texte`, `preuves [{type, ref, commentaire?}]`, `canal`, `envoyeLe?` |
| `POST …/{reclamationId}/cloture` | `GEST`, `GREC`, `RESP` | `commentaire?` |
| `POST …/{reclamationId}/traitant` | `RESP` | `traitantId`, `nom?` |
| `GET reclamations?etat&enRetard` | qui voit les dossiers | le registre, sans texte libre |
| `GET reclamations/alertes` | `RESP`, `DG` | les termes dépassés |
| `GET reclamations/plan-action` | `RESP`, `DG`, `AUD` | les motifs récurrents |

**Refus** : `DOSSIER_INTROUVABLE`, `RECLAMATION_INTROUVABLE`, `DROIT_INSUFFISANT`, `DATE_DE_RECEPTION_INVALIDE`, `MOTIF_DE_SAISIE_TARDIVE_EXIGE`, `DATE_D_ENVOI_INVALIDE`, `RECLAMATION_DEJA_ACCUSEE`, `RECLAMATION_DEJA_REPONDUE`, `RECLAMATION_CLOSE`, `REPONSE_ABSENTE`, `PREUVE_EXIGEE`, `PREUVE_INTROUVABLE`, `CLE_IDEMPOTENCE_REUTILISEE`, `RECLAMATION_MODIFIEE_ENTRETEMPS`.
**Données** : `sinistres_reclamations` ; index uniques `(organisation, reclamationId)`, `(organisation, dossierId, numero)`, `(organisation, cleIdempotence)` ; index `(organisation, motif, recueLe)`.
**Journal** : écrans `RECLAMATIONS`, `RECLAMATION`, `RECLAMATIONS_REGISTRE` ; donnée `SANTE_RECLAMATION`.
**Manifeste** : cinq lectures en lecture seule ; les écritures restent fermées en lecture seule.
**Faits** : aucun.

## Reste (hors 1326)

Projet de réponse par l'IA (FR-157, EPIC-217), envoi des courriers (`notification`), paramètres modifiables par la compagnie, réclamations hors dossier, les réclamations sur la fiche de 1325, tout écran.

---

## Livraison (poste 2)

**2026-12-24** : `prospera-sinistres-service` **#47** (`MNV-1326`, tête `f69c41a`, base `MNV-1325`, non fusionnée, empilée sur #46) :

- `reclamations/` (neuf) : `reclamation.ts` (règles pures : dates, termes, preuves, masquage, plan d'action), `parametres.ts` et `reclamations-2026.1.json` (empreinte testée), dépôts mémoire et MongoDB, `reclamations.service.ts`, `echeances-des-reclamations.ts`, DTO et deux contrôleurs.
- `echeances/` : port `SourceDeJalons` ; la tâche porte un `objetId` ; même file BullMQ, même balayage, même époque.
- `journal/` : écrans `RECLAMATIONS`, `RECLAMATION`, `RECLAMATIONS_REGISTRE`, donnée `SANTE_RECLAMATION`.
- Manifeste : cinq lectures neuves, source au commit `8412a4a0` (prospera-stories #1886), copie à l'octet.
- En plus : cinq assertions inutiles laissées par la pile (1295, 1322) faisaient rougir eslint sur le dépôt ; corrigées ici.
- **Prouvé sans Docker** : suite complète avec un `mongod` 7.0.14 local en jeu de répliques (hors dépôt, arrêté ensuite) : 2053 tests verts, 5 rouges, 1 ignoré, 100 suites vertes sur 104. Les suites `app.module.invariant` et `app-cablage.invariant` (prébuild Kafka absent sous win32) passent 5/5 avec une doublure **hors dépôt** ; `declaration-rapide.service`, rouge sous charge, passe 12/12 seule. E2e avec la même doublure : 51/51. `nest build`, `tsc`, eslint (tout le dépôt) et prettier propres. **28 règles mutées : 27 rouges à la première passe ; la survivante (un terme arrêté reposé au balayage) a reçu son test.**

**Précisions après le code**
- Le plan d'action porte sur toute l'organisation, sans personne nommée ; le registre et les alertes suivent la portée.
- Un rôle sans portée d'écriture sur le dossier (`CPT`, `ADMIN`) reçoit `DOSSIER_INTROUVABLE`, comme partout.
- Une réception antérieure à l'époque de l'échéancier est notée `NON_REJOUE` ; l'alerte reste dans la liste, calculée des termes.
- Le registre rend au plus 500 lignes et dit le total ; le plan et le registre lisent toutes les réclamations de l'organisation (à paginer si le volume l'exige).

**Reste à prouver sur le poste 1**
- `docker compose up` du service (câblage Nest : `ReclamationsService`, `EcheancesDesReclamations`, `SourceDeJalons`) ; suites de câblage et Kafka sans doublure.
- Un jalon réel sur Redis (terme échu, constat unique) ; `echeancier.redis.spec` sur la pile.
- Les index de `sinistres_reclamations` créés au démarrage.
- Rebase de la pile #34 → #39, #43 → #46, puis #47 (l'empreinte du manifeste change).

**Demande au groupe B (`notification`)** : envoyer l'accusé et la réponse d'une réclamation avec preuve de remise, et pousser au `RESP` puis au `DG` les termes dépassés. `sinistres.reclamation.changed@1` sera publié avec son schéma quand B le prendra.
