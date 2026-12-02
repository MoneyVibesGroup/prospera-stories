# STORY-1162 : Les recommandations au client et l'évaluation du contrôle interne

Status: done — **livrée le 2026-12-02** : balance **#191** (`dev` `694091e`), catalogue **#127** (`dev`
`85db8a8`, `balance` 1.5.0) ; fiche, contrat et source du manifeste annoncés avant le code (stories **#1270**). Lot 8 de B, n° 20,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 20 ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-274 (la clôt côté backend) · **Points :** 5 · **Dépôts :** `balance-service` (module `revision` de 1159,
D-1159-1 ; aucun module Nest neuf, `app.module.ts` intact), `platform-catalog-service` (recopie du manifeste `balance`
1.5.0). **Dépend de :** 1157 (les anomalies du journal, comptabilité), 1161 (module, patrons). **Lit :** les anomalies
d'un mois de la comptabilité (`GET …/exercices/{exerciceId}/periodes/{AAAA-MM}/anomalies`, 1157, jeton du membre).
**Écrit :** une pièce au fonds d'archives du dossier (`POST /api/v1/ged/cabinet/pieces`, `document-service`, route de
1087, jeton du membre). **Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1162, AC-1 → AC-4) ;
`frontend-stories/FE-164.md` (attendu 4 « Pour le client », « Routes », « Écarts » 1, 8, 9, 10, 11) ; le livre (hors
dépôt) : `49_Grille_autoevaluation_controle_interne.xlsx` (douze questions, cinq principes, chapitre 14),
`48_Matrice_des_risques_de_fraude.xlsx` ; code relu sur `origin/dev` de balance **`e1b9ff7`**, de la comptabilité
(anomalies, 1157) et de `document-service` (dépôt d'une pièce, fonds du dossier, plan de classement `ged-cabinet-2026.3`).

---

## Pourquoi

L'associé remet au dirigeant la liste de ce qu'il doit corriger, et vérifie l'année suivante que c'est fait. Aujourd'hui,
c'est une grille Excel (modèle 49) dont le taux de conformité compte un « Oui » à « la même personne saisit et paie ? »
comme conforme, et une lettre écrite à la main. C'est la quatrième partie du dossier de révision (FE-164, « Pour le
client ») ; elle clôt EPIC-274 côté backend.

## Ce qui existait (relu avant d'écrire)

- Le module `revision` (1159 → 1161) : empreinte canonique (`empreinteDeLaRevue`), adaptateurs au jeton du membre
  (`SourceGedHttp` en lecture, `SourceControlesHttp` vers la comptabilité, `AppelHttp`), garde `rev` (D-1160-5), portée.
- La comptabilité sert `GET /api/v1/dossiers/{d}/exercices/{exerciceId}/periodes/{AAAA-MM}/anomalies` (1157,
  `comptabilite:dossier:consulter`) : les anomalies **du début de l'exercice au dernier jour du mois**, chacune `{ id
  (code + hachage, stable), code, gravite, compteRevelateur, compte?, phrase, empreinte, etat: OUVERTE | LEVEE }`.
  `balance-service` ne l'appelait pas.
- `document-service` reçoit une pièce par `POST /api/v1/ged/cabinet/pieces` (multipart : `fichier`, `fondsNumero`,
  `nature`, `exercice`…, droit `ged:lot:numeriser`, fonds ouvert) et liste les fonds d'un dossier (`GET
  /api/v1/ged/cabinet/dossiers/{d}/fonds`). Son plan de classement n'a pas de nature « lettre de recommandations » ; la
  plus proche est `NOTE_DE_SYNTHESE` (dossier annuel, « Travaux du cabinet »). Aucun service ne range encore de pièce par
  cette route.
- `pdfkit` est déjà une dépendance (rendu des exports, 555 et 1020).
- Aucune grille, aucune observation, aucune lettre : **rien n'était livré**.

## Contrat annoncé avant le code (2026-12-02)

Routes neuves de `balance-service` (gate `balance`, rôles `TENANT_ADMIN` | `TENANT_USER`, portée du dossier ; `{e}` =
année civile, clôture au 31/12 comme 1159 → 1161) :

- `GET /api/v1/controle-interne/grille` — le référentiel publié (`controle-interne@1` : `questions[] { code, principe,
  question, reponseAttendue: OUI | NON, observation { constat, risque, recommandation } }`, `anomalies[] { code, risque,
  recommandation }`).
- `GET /api/v1/dossiers/{d}/exercices/{e}/controle-interne` — n'écrit rien : `{ dossierId, exercice, referentiel {
  contrat, version }, questions[] { code, principe, question, reponseAttendue, reponse?: OUI | NON | PARTIEL,
  commentaire?, conforme: boolean | null, observationId?, geste? }, conformite { questions, repondues, conformes,
  nonConformes, taux } }`.
- `PUT …/controle-interne/{code}` `{ reponse, commentaire? }` — les deux rôles. Non conforme ⇒ l'observation de la
  question s'ouvre (ou se rouvre) avec son texte ; redevenue conforme ⇒ son observation encore `OUVERTE` passe `RETIREE`.
- `GET /api/v1/dossiers/{d}/exercices/{e}/observations` — n'écrit rien : `{ dossierId, exercice, observations[],
  precedentes[] (celles de e-1, hors RETIREE, statut courant), compteurs }`. Une observation : `{ id, origine { type:
  QUESTION | ANOMALIE | CABINET, code?, anomalieId?, empreinte?, gravite? }, constat, risque, recommandation,
  responsableClient?, echeance? (AAAA-MM-JJ), statut: OUVERTE | CORRIGEE | SANS_SUITE | RETIREE, motif?, verification? {
  texte, par, le }, ouverte { par, le }, geste? }`.
- `POST …/observations` `{ constat, risque, recommandation, responsableClient?, echeance? }` — une observation du cabinet.
- `PUT …/observations/{id}` `{ constat?, risque?, recommandation?, responsableClient?, echeance?, statut?, motif?,
  verification? }` — `CORRIGEE` exige la vérification, `SANS_SUITE` un motif, `OUVERTE` rouvre (efface l'un et l'autre).
- `POST …/observations/anomalies` `{ exerciceId }` — reprend les anomalies **ouvertes** de l'exercice (mois `{e}-12`) lues
  à la comptabilité ; une observation par anomalie, une seule fois.
- `GET …/exercices/{e}/lettre` — `{ dossierId, exercice, perimee, versions[] { version, empreinte, octets, generee { par,
  le }, observations, precedentes, ged { statut: RANGEE | NON_RANGEE, pieceId?, version?, fondsNumero?, motif?, le } } }`.
- `POST …/lettre` `{ fondsNumero? }` — l'associé : PDF figé (version n + 1, SHA-256 des octets, gardé), puis rangé à la GED.
- `GET …/lettre/{version}/pdf` — le PDF (`application/pdf`, en-tête `X-Empreinte-Sha256`).
- `POST …/lettre/{version}/ranger` `{ fondsNumero? }` — l'associé : range une version non rangée.

Refus neufs : 404 `QUESTION_INCONNUE`, `OBSERVATION_INCONNUE`, `LETTRE_INCONNUE` ; 409 `CONTROLE_INTERNE_MODIFIE`,
`LETTRE_A_JOUR`, `LETTRE_DEJA_RANGEE`, `OBSERVATION_RETIREE` ; 422 `MOTIF_EXIGE`, `VERIFICATION_EXIGEE`,
`ANOMALIES_INTROUVABLES`, `ANOMALIES_NON_CONSULTABLES`, `ANOMALIES_NON_EVALUABLES` ; 503 `COMPTABILITE_INDISPONIBLE`. Le
rangement à la GED ne refuse jamais la lettre : son échec se lit dans `ged.motif`.

**Manifeste `balance` 1.5.0** (D-1162-12) : `routesLectureSeule` reçoit les lectures du programme de travail (1161,
D-1161-12) et celles de cette story ; aucun droit, aucun fait ; recopie au catalogue dans cette story. **Appels sortants
neufs** : la comptabilité (anomalies, 1157), la GED (dépôt d'une pièce, 1087), **jeton du membre** réémis ; aucune
variable neuve (`COMPTABILITE_SERVICE_URL`, `DOCUMENT_SERVICE_URL` existent).

## Ce qui doit être vrai à la fin

- AC-1 : une grille versionnée (`controle-interne@1`) dont chaque question porte sa réponse attendue ; « la même personne
  saisit et paie ? » attend **Non** — un cas de test prouve qu'un « Oui » y est non conforme (défaut du modèle 49).
- AC-2 : une réponse non conforme, ou une anomalie de 1157, ouvre une observation (constat, risque, recommandation,
  responsable chez le client, échéance, statut, vérification).
- AC-3 : la lettre se génère (PDF figé, SHA-256, rangé à la GED) et reprend les observations de l'exercice précédent avec
  leur statut.
- AC-4 : la matrice des risques de fraude n'est pas reprise (D-1162-10).

## Décisions retenues par défaut (contestables)

- **D-1162-1 — dans le module `revision`**, deux collections neuves : `controles_internes` (une par dossier et exercice :
  réponses, observations, `rev`) et `lettres_de_recommandations` (une par version : contenu figé, PDF, empreinte, état du
  rangement) ; au plan d'effacement et d'export (38 objets).
- **D-1162-2 — la grille est une donnée versionnée livrée avec le service** (`controle-interne.json`, contrat
  `controle-interne@1`, version 1.0.0, vérifiée au chargement, patron de 1161), publiée par une route. **Relecture du
  modèle 49** : ses **douze** questions (cinq principes) sont reprises, chacune avec sa réponse attendue ; seule la
  première (« la même personne saisit-elle les factures fournisseurs et autorise-t-elle leur paiement ? ») attend
  **Non** : le taux du modèle (`NB.SI(…;"Oui")`) la compte conforme sur un « Oui » — défaut non repris. Chaque question
  porte une observation toute écrite (constat, risque, recommandation) ; les dix codes d'`anomalies-du-journal@1` y ont
  leur risque et leur recommandation. Textes à valider par un expert.
- **D-1162-3 — réponses `OUI` | `NON` | `PARTIEL`** (les trois du modèle) ; conforme si la réponse est l'attendue,
  `PARTIEL` jamais ; taux = conformes / répondues, en % à deux décimales (`null` sans réponse).
- **D-1162-4 — une question non conforme ouvre son observation** (`QUESTION:<code>`, texte du référentiel, modifiable) ;
  rouverte si elle était `RETIREE`. Redevenue conforme, son observation encore `OUVERTE` passe `RETIREE` ; une
  observation que le cabinet a déjà dite `CORRIGEE` ou `SANS_SUITE` garde sa parole.
- **D-1162-5 — les anomalies de 1157** : `POST …/observations/anomalies { exerciceId }` lit le mois `{e}-12` (qui couvre
  l'exercice depuis son début) au jeton du membre ; chaque anomalie `OUVERTE` devient une observation
  `ANOMALIE:<id>` (une seule fois : un rejeu ne double rien) ; constat = la phrase de la comptabilité, risque et
  recommandation du référentiel par code, gravité et empreinte gardées. Aucun montant repris (la phrase les dit). Une
  anomalie levée ensuite ne ferme rien : le cabinet décide. 404 ⇒ `ANOMALIES_INTROUVABLES`, 403 ⇒
  `ANOMALIES_NON_CONSULTABLES`, 409 (exercice aux cahiers, plan absent…) ⇒ `ANOMALIES_NON_EVALUABLES` (`details.code`),
  délai ou réponse hors contrat ⇒ 503 `COMPTABILITE_INDISPONIBLE`.
- **D-1162-6 — une observation** : constat, risque, recommandation (exigés), responsable chez le client (texte libre : nom
  et fonction, ce n'est pas un utilisateur), échéance (date), statut `OUVERTE` | `CORRIGEE` (exige la **vérification** :
  ce que le cabinet a constaté, 422 `VERIFICATION_EXIGEE`) | `SANS_SUITE` (exige un motif, 422 `MOTIF_EXIGE`) ; `RETIREE`
  n'est posé que par la grille (D-1162-4) et ne se modifie pas (409 `OBSERVATION_RETIREE`).
- **D-1162-7 — le suivi l'année suivante** : la vue de l'exercice e porte `precedentes` (les observations de e-1 hors
  `RETIREE`, statut courant) ; la vérification se pose sur l'exercice e-1 (`PUT …/exercices/{e-1}/observations/{id}`).
- **D-1162-8 — la lettre** : l'associé ; PDF A4 (pdfkit) : les observations de e `OUVERTE` ou `CORRIGEE`, puis le suivi
  de celles de e-1 avec leur statut ; contenu figé, empreinte SHA-256 **des octets** ; versions numérotées ; `perimee`
  quand l'empreinte canonique du contenu courant diffère de celle de la dernière version ; 409 `LETTRE_A_JOUR` si la
  dernière n'est pas périmée. Téléchargeable (le texte est dans le PDF).
- **D-1162-9 — rangée à la GED** au jeton de l'associé : `POST /api/v1/ged/cabinet/pieces`, nature `NOTE_DE_SYNTHESE`,
  exercice e ; fonds : celui donné, sinon le fonds `OUVERT` du dossier dont la période couvre la clôture, sinon le plus
  récent ouvert. Un échec (aucun fonds, droit, fonds fermé, GED injoignable) **ne refuse pas** la lettre : `ged {
  statut: NON_RANGEE, motif }`, et `POST …/lettre/{version}/ranger` réessaie. Une nature dédiée au plan de classement :
  demande à D, pour plus tard (non bloquante).
- **D-1162-10 — la matrice des risques de fraude n'est pas faite** (FE-164, écart 11) : son échelle (modèle 48 :
  `brut × (1 − efficacité / 5)`, une efficacité « aucune » = 1 retire 20 %) n'est pas reprise ; quand elle le sera :
  résiduel = brut × (1 − (efficacité − 1) / 4), avec un cas de test (AC-4).
- **D-1162-11 — les `GET` n'écrivent rien** (D-1159-14) ; le premier geste crée le document ; concurrence par `rev`
  (409 `CONTROLE_INTERNE_MODIFIE`).
- **D-1162-12 — manifeste `balance` 1.5.0** : `routesLectureSeule` reçoit `GET …/exercices/{exercice}/programme`, `GET
  /programme-de-travail/referentiel`, `GET /programme-de-travail/portefeuille` (D-1161-12), `GET …/controle-interne`,
  `GET …/observations`, `GET …/lettre`, `GET …/lettre/{version}/pdf`, `GET /controle-interne/grille` ; aucun droit
  (D-1160-13), aucun fait. Recopie au catalogue dans cette story.
- **D-1162-13 — droits** : aucun neuf ; la lettre (générer, ranger) à l'associé (`TENANT_ADMIN`, maquette FE-164, écart
  8) ; la grille et les observations aux deux rôles.

## Réponse aux « Écarts » de FE-164 (part de 1162)

- **1** (backend) : 1162 servi — EPIC-274 est servie en entier côté B.
- **8** (droits) : aucun droit ; la lettre à l'associé, le reste aux deux rôles.
- **9** (points du journal versés dans la lettre) : les anomalies de 1157 deviennent des observations (D-1162-5).
- **10** (lettre en PDF figé rangé à la GED) : servi (D-1162-8, D-1162-9).
- **11** (matrice non reprise) : confirmé (D-1162-10).
- Écart neuf : la maquette montre dix questions ; la grille en tient douze (le modèle 49 relu, D-1162-2).

## Livraison (2026-12-02)

- **balance #191** (`dev` **`694091e`**, `headRefOid` `704c17c`, arbres identiques) : conforme au contrat
  annoncé. Module `revision` : `controle-interne.json` (grille `controle-interne@1` 1.0.0 : 12 questions, 10 anomalies,
  un texte par défaut), `recommandations.regles.ts` (lecture vérifiée de la grille, conformité, taux, refus d'un statut,
  choix du fonds, texte WinAnsi), `lettre-pdf.ts` (pdfkit), `source-anomalies.ts` (comptabilité), `depot-ged.ts` (fonds
  et dépôt à la GED), `recommandations.service.ts`, deux contrôleurs, collections `controles_internes` et
  `lettres_de_recommandations` (plan d'effacement et d'export : 38 objets). **catalogue #127** (`dev` `85db8a8`) :
  `balance` 1.5.0 seul (`paie` 0.2.0 de C non recopié).
- **Preuves** : Node 24 (étage `verification`, sur `704c17c`) 320/322 suites (2 sautées), 6 522 tests — les invariants de câblage et de portée compris ; e2e (Node 25) 42 suites, 2 569 tests ; unitaires de 1162 : grille et règles 28, service en mémoire 24, adaptateurs de la comptabilité et de la GED et PDF 43, e2e des routes 15 ; `compose up` sain (image `runtime`, sans la surcharge de développement dont la compilation en « watch » a dépassé 5 min sur le poste chargé), routes neuves montées (401) ; mutation : 51 mutants, 51 tués (4 survivants au premier tour : 3 tués par 3 cas, 1 mutant mal visé — un commentaire — revisé et tué) ; catalogue `manifeste` 108/108, garde contre main : aucune divergence sur `balance` (rouge sur `paie` seul, 0.2.0 de C non recopié) ; lint, `tsc`, `nest build` 0 ; CI GitHub verte.
- **Verrou Docker** : 13:40 → 13:59, 14:16 → 14:21 ; rendu, aucun conteneur `grp-b`.
- **Écart à la fiche annoncée** : aucun sur le contrat. Le PDF est servi en `application/pdf` (`@ApiProduces`) : la garde
  OpenAPI « tout JSON 2xx déclare `dossierId` » ne s'applique pas au binaire.

## Nommé pour plus tard

- La matrice des risques de fraude (D-1162-10), avec la formule corrigée et son cas de test.
- Une nature « lettre de recommandations » au plan de classement de la GED (→ D, non bloquant) ; d'ici là
  `NOTE_DE_SYNTHESE`.
- La lettre comme preuve automatique d'une tâche du programme de travail (aucune tâche de `programme-de-travail@1` ne
  l'attend : une version 1.1.0 du référentiel la poserait).
- L'app de l'entreprise (le dirigeant lit sa lettre et répond) : non maquettée.
