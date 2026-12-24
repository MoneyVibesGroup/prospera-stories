# STORY-1324 : le journal des consultations (qui a lu quoi, et quand)

Status: code (poste 2) — fiche écrite le 2026-12-24 **avant le code** ; code rendu le 2026-12-24 : sinistres PR **#45** (`MNV-1324`, base `MNV-1323`), non fusionnée, à intégrer par le poste 1 après #44.

**Complexité :** forte (une trace que rien ne doit modifier, branchée sur les lectures sans les réécrire)

**Épic :** EPIC-213 (retrouver un dossier) — **Dépôt :** `prospera-sinistres-service` (module `sinistres`, dossier neuf `journal/`) ; aucun fait, aucune modification du paiement, de Docker ni de la table des transitions.
**Lot :** lot 7 du poste 2, n° 3 (1322 → 1326), PR empilée sur `MNV-1323`. **Dépend de :** 988 (l'audit chaîné, patron), 1004 (la portée), 1322/1323 (la recherche et le résultat ouvert).
**Débloque :** 1325 (la fiche et la révélation tracée du téléphone), EPIC-218 et le dossier de contrôle (FR-211).
**Ancrage :** FR-158 (chaque consultation tracée, refus compris, lecture par `AUD` seul, « mon historique », export, 10 ans), FR-153 (chaque lecture de santé écrit une ligne distincte), FR-13 (chaîne, immuabilité, tentative tracée) ; AD-17 (journal distinct de la piste d'audit, chaîné, horodatage serveur croissant), AD-8 (aucune donnée de santé dans une ligne) ; point juridique J-19 (10 ans).
**Hors 1324 :** la fiche et la révélation du téléphone (1325) ; la consultation des pièces (servies par `ged`, qui tient son journal) ; le journal d'`expertises` (autre module) ; la remise quotidienne des têtes de chaîne hors du serveur ; tout écran.

---

## Pourquoi

Un auditeur doit pouvoir répondre, des mois après : « qui a ouvert ce dossier ? qui a lu la santé de cette victime ? qu'a consulté cet agent ? ». La piste d'audit dit qui a **changé** quoi ; elle ne dit rien des **lectures**. Ce journal le dit, sans que personne, `ADMIN` compris, puisse l'arranger.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | ⛔ **Chaque lecture d'un dossier écrit une ligne** (`GET …/dossiers/{id}` et ses lectures : échéances, instruction, évaluations, décision, offre, délais légaux, séparation, piste d'audit, candidats à l'affectation) : qui (identifiant, rôles du jeton), quand (heure **serveur**), dossier (identifiant et référence), écran, données sensibles lues | e2e HTTP ; invariant : toute route `GET` portant `{id}` de dossier est tracée |
| AC-2 | ⛔ **Dix dossiers ouverts par un agent donnent dix lignes à son nom, dans l'ordre**, à heure non décroissante | test de service |
| AC-3 | ⛔ **Un résultat de recherche ouvert** porte l'écran `RECHERCHE_RESULTAT` (`?depuis=RECHERCHE`) ; la ligne existe même sans ce paramètre | e2e |
| AC-4 | ⛔ **Une lecture de santé donne une ligne distincte, marquée santé** ; aucune ligne ne porte une **valeur** (nom, téléphone, circonstances, gravité, montant) : seulement des codes de catégories | tests purs ; test qui cherche les valeurs dans les lignes sérialisées |
| AC-5 | ⛔ **Un refus d'accès écrit aussi une ligne** (`REFUS`, avec le code) : dossier hors portée ou inexistant, rôle sans droit, recherche, files et offres à envoyer refusées, journal refusé | e2e |
| AC-6 | ⛔ **Aucune lecture sans trace** : si la ligne ne s'écrit pas, la réponse est `JOURNAL_INDISPONIBLE` (503) et aucune donnée ne sort | test ; mutation |
| AC-7 | ⛔ **Ajout seul** : aucune route ne modifie ni ne supprime ; `PUT`, `PATCH`, `DELETE` sur le journal sont refusés à **tous** (`JOURNAL_IMMUABLE`) **et tracés** ; le modèle Mongo refuse toute mise à jour et toute suppression ; aucun index à expiration | e2e, invariant, test sur vrai MongoDB |
| AC-8 | ⛔ **Chaîné** : chaque ligne scelle la précédente (une chaîne par organisation et par agent) ; une ligne modifiée ou retirée en base est **détectée** (`GET …/journal/integrite`) ; deux écritures concurrentes ne bifurquent pas | tests ; vrai MongoDB |
| AC-9 | ⛔ **`AUD` seul lit le journal** (par dossier, agent, période), l'exporte et le vérifie ; `ADMIN`, `RESP`, `DG` sont refusés ; la lecture du journal est elle-même tracée | e2e |
| AC-10 | ⛔ **« Mon historique »** : chaque agent lit **ses** lignes et seulement elles, quel que soit le paramètre passé | e2e |
| AC-11 | ⛔ **Export** (JSON ou CSV) : un critère au moins (dossier, agent ou période complète) ; au-delà de 10 000 lignes, refusé, **jamais tronqué en silence** | tests |
| AC-12 | Routes de lecture déclarées au manifeste en lecture seule ; la copie `manifestes/` à l'octet | invariant ; `diff` |

## Décisions retenues par défaut (contestables)

- **D-1324-1 — Journal distinct de la piste d'audit** (AD-17) : collection `sinistres_journal`, jamais `sinistres_audit` ; lire un dossier n'écrit rien au dossier.
- **D-1324-2 — Une chaîne par agent** (AD-17 « chaîne par dossier ou partition fixe ») : toute ligne a un agent, pas forcément un dossier (refus de recherche) ; la contention reste propre à un agent. Unicité `(organisation, agent, rang)` ; les écritures parallèles d'un même écran sont mises en file dans le processus et rejouées sur collision.
- **D-1324-3 — Le branchement est déclaratif** (`@Consultation({ ecran })` + un intercepteur sur les contrôleurs) : les services de lecture ne changent pas ; un invariant refuse une lecture de dossier non déclarée.
- **D-1324-4 — Échec fermé** : pas de trace, pas de donnée (503). Sur un refus, le refus d'origine est rendu même si la trace échoue (rien ne sort de toute façon), l'échec est journalisé au serveur.
- **D-1324-5 — Les données lues sont déduites de la réponse réellement servie** (catégories `IDENTITE`, `TELEPHONE`, `MONTANTS`, `PROVISION`, `SANTE_DECLARATION`, `SANTE_INSTRUCTION`, `SANTE_EVALUATION`). La santé : dossier du volet `CORPOREL` et champs médicaux servis, ou champ `dommageCorporel` à l'instruction. Le registre `classification-sante` (AD-23) n'existe pas encore : la liste vit dans `journal/journal.ts`, à remplacer le jour venu.
- **D-1324-6 — Les lectures de santé s'ajoutent à la ligne d'ouverture** (FR-153 « une ligne distincte ») : dix dossiers corporels donnent dix ouvertures **et** dix lignes de santé.
- **D-1324-7 — Ce qui n'est pas une consultation** : une liste (résultats de recherche, files) n'écrit rien, seuls ses refus sont tracés ; une commande (`POST`) est déjà à la piste d'audit ; « mon historique » ne se trace pas lui-même.
- **D-1324-8 — L'agent est un identifiant et ses rôles** (le jeton ne porte pas de nom) ; l'écran résout « Prénom Nom », comme pour la piste d'audit.
- **D-1324-9 — Aucune purge** : 10 ans au moins (J-19), aucun index à expiration, aucune route ; la sortie après 10 ans est un geste d'exploitation à définir.
- **D-1324-10 — Export borné à 10 000 lignes** par appel ; au-delà, resserrer la période.

## Questions au PO (défaut appliqué)

- **Q-PO-1324-1 — La séance de comité (`GET …/comite/seances/{id}`) montre des décisions sur plusieurs dossiers : une ligne par dossier ?** Défaut : non tracée en 1324 (ce n'est pas l'ouverture d'un dossier) ; à trancher.
- **Q-PO-1324-2 — Les refus des commandes (`POST`) et des autres écrans de liste (registre des gestionnaires, suppléances, comité) vont-ils au journal ?** Défaut : non ; les refus de commande sur un dossier sont déjà à sa piste.
- **Q-PO-1324-3 — Les refus prononcés avant le contrôleur (jeton invalide, module non installé) vont-ils au journal ?** Défaut : non ; ils sont au journal technique du service.
- **Q-PO-1324-4 — La fiche corporelle montre aujourd'hui circonstances et victime à tout rôle qui lit le dossier (`ACC` compris) : AD-8 veut-il les retirer ?** Défaut : 1324 les trace (ligne santé) sans changer la vue ; le masquage par rôle est à 1325.

## Contrat

**Lecture** (module `sinistres`, `AUD` sauf mention) : `GET /api/v1/sinistres/journal?dossierId&acteurId&du&au&page&limite` ; `GET …/journal/mon-historique?du&au&page&limite` (tout agent, ses lignes) ; `GET …/journal/export?dossierId&acteurId&du&au&format=json|csv` ; `GET …/journal/integrite?acteurId`. `GET …/dossiers/{id}` accepte `?depuis=RECHERCHE`.
**Refusés à tous et tracés :** `PUT|PATCH|DELETE …/journal/{ligneId}` → 403 `JOURNAL_IMMUABLE`.
**Refus :** `DROIT_INSUFFISANT` (403), `CRITERE_EXIGE`, `PERIODE_INVALIDE` (400), `EXPORT_TROP_VOLUMINEUX` (409), `JOURNAL_INDISPONIBLE` (503).
**Ligne :** `acteurId, roles[], rang (sequence), le, ecran, nature (OUVERTURE|SANTE|REFUS), dossierId?, reference?, donnees[], sante, code?, precedente, empreinte`.
**Données :** `sinistres_journal`, index unique `(organisationId, acteurId, sequence)`, index `(organisationId, dossierId, le)` et `(organisationId, le, acteurId, sequence)`.
**Faits :** aucun. **Table :** inchangée. **Manifeste :** trois lectures neuves (`mon-historique`, `export`, `integrite`) ; `GET …/journal` y était déjà en proposition.

## Reste (hors 1324)

1325 (fiche, révélation du téléphone par `JournalDesConsultations`), 1326 (réclamations) ; la remise quotidienne des têtes de chaîne hors du serveur (AD-17, moteur) : sans elle, la suppression des **dernières** lignes d'une chaîne directement en base ne se voit pas.

---

## Livraison (poste 2)

**2026-12-24** — `prospera-sinistres-service` **#45** (`MNV-1324`, tête `7fe5319`, base `MNV-1323`, non fusionnée, empilée sur #44) :

- `journal/` (neuf) : `journal.ts` (scellement, vérification de chaîne, données lues, CSV), port et dépôts mémoire et Mongo, `schema-journal.ts`, `journal.service.ts`, `journal.interceptor.ts`, `consultation.decorator.ts`, `journal.controller.ts` ; `@Consultation` posé sur les lectures existantes (dossiers, candidats à l'affectation, recherche, files, offres à envoyer) ; aucun service de lecture modifié.
- Manifeste : trois lectures neuves, source `manifestes/sinistres.manifest.ts` au commit `205e3213` (prospera-stories #1878), copie à l'octet.
- **Prouvé sans Docker** : suite complète 2014 tests verts, 5 rouges, 1 ignoré (95 suites vertes ; les 2 rouges, `app.module.invariant` et `app-cablage.invariant`, viennent du prébuild `@confluentinc/kafka-javascript` absent sous win32 : rejouées avec une doublure Kafka **hors dépôt**, 5/5) ; e2e avec la même doublure 46/46, dont 8 du journal par HTTP avec la vraie chaîne de gardes ; journal sur un `mongod` 7.0.14 local en jeu de répliques, hors dépôt, arrêté ensuite (relecture à l'octet, deux écrivains, altération et suppression détectées, mises à jour et suppressions refusées) ; `nest build`, `tsc`, eslint, prettier propres ; **19 règles mutées, 19 rouges, 0 survivante** (quatre refaites : leur première forme ne compilait pas).
- **Limites nommées** : le refus des files et des offres à envoyer n'est prouvé que par l'invariant de branchement (le refus de la recherche l'est par HTTP) ; la suppression des **dernières** lignes d'une chaîne directement en base ne se voit pas sans la remise de la tête hors du serveur (AD-17, non codée) ; le registre `classification-sante` (AD-23) n'existe pas.

**Reste à prouver sur le poste 1**
- `docker compose up` du service (câblage Nest : `JournalController`, `JournalInterceptor`, `JournalDesConsultations`, `DepotJournalMongo`, modèle `SinistresJournal`) ; suites de câblage et Kafka sans doublure.
- Index de `sinistres_journal` sur le replica set de la pile ; une lecture réelle donne sa ligne, `GET …/journal/integrite` la dit intacte.
- Rebase de la pile #34 → #39, #43, #44, puis #45 (l'empreinte du manifeste change : `socle/manifestes/sources-des-manifestes.ts`).
