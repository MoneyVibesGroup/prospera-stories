# STORY-1241 : Le dossier pour la banque signé par le cabinet (le visa, le niveau de preuve, les accusés joints)

Status: done (2026-12-19 ; **prise par le poste 2 le 2026-12-16** (`REGLES-DES-GROUPES.md` §1.11), fiche écrite juste
avant le code, contrat annoncé dans « ⚠ Contrats » du journal de C ; intégrée par le poste 1 :
`prospera-bilan-service` **#226** → `dev` `b780f85`).

**Service :** `prospera-bilan-service`, module `financement` (dossier de C) · **Points :** 3 · **Épic :** EPIC-286 ·
**Plan :** `coordination/PLAN-LOT-9-2026-12-08.md` §2.1 (ligne 9), §2.3 (P3), §5.3 (ligne 19) · **Proposition :** P3 « le
dossier signé » · **Rempart : R4** (la chaîne de preuve).
**Dépend de :** STORY-1086 (le dossier d'une banque, figé et empreinte), STORY-1104 (documents du dossier), STORY-1107
(le suivi banque par banque).
**Débloque :** FE-155 amendée P3 (« suivi banque par banque ; visa du cabinet » ; maquette FE-188), faite plus tard par C.
**Hors du module `bilan` et de `scripts/referentiels` :** deux branches ouvertes (1234 de C, `a-ecarts-lot9` de A) les
modifient ; cette story n'y touche pas.

---

## Livraison (poste 2)

`prospera-bilan-service` PR #226 (`[poste 2]`, base `dev`, SHA `f2820277`, non fusionnée) ; fiche et contrat #1492.
Code : `dossier-banque/visa.ts` (pur), `viser` dans `DossiersBanqueService`, route et DTO, refus
`DOSSIER_BANQUE_NON_FIGE`, `DOSSIER_BANQUE_DEJA_VISE`, `ACCUSE_INTROUVABLE`. Preuves : tsc, eslint, build, unitaires
financement + openapi 2 530 tests (23 neufs ; 2 suites de tableur rouges en charge, vertes seules), mutations 7/7 rouges,
`openapi.json` régénéré. **À prouver sur le poste 1** : `docker compose up`, e2e sur vrai MongoDB, régénération
d'`openapi.json` après rebase sur 1234 et `a-ecarts-lot9`, tests du binding Kafka.

## Pourquoi

*En tant qu'associé du cabinet, je vise le dossier que je remets à la banque : la banque lit que le cabinet X l'a
établi, sur quel niveau de preuve, avec quels accusés de dépôt joints, et que rien n'a changé depuis.* La banque veut
un professionnel qui engage sa signature (P3) ; Prospera ne signe pas à sa place et le visa **n'est pas** une
certification des comptes.

## Ce qui existe déjà (1086)

Par banque : des générations (PDF + Excel rangés, empreinte des données), dont la dernière peut être **figée**
(`figeeLe`, `figeePar`). Une génération est **périmée** quand le dossier a changé depuis (D-1086-7). Le droit
`financement:dossier:valider` est « la validation de l'associé ». Ce que 1241 ajoute : un **visa** posé sur une version
figée, à jour.

## Critères d'acceptation

- **AC-1** : `POST …/banques/{banqueId}/dossier/viser` vise la version figée de la banque (la plus récente, ou
  `version` du corps). Le visa garde : qui (`visePar`, le `sub` du jeton), quand (`viseLe`), le cabinet, la version
  visée, l'empreinte des données de cette version, le **niveau de preuve**, les accusés joints, la mention fixe.
- **AC-2** : le niveau de preuve est **calculé**, jamais déclaré : `DECLARE` (aucun exercice validé : les chiffres sont
  ceux du client), `ETABLI` (au moins un exercice validé, établi par le cabinet), `ETABLI_ET_DEPOSE` (établi **et** au
  moins un accusé joint).
- **AC-3** : un accusé joint est un document courant de ce dossier de financement (déposé par le cabinet, 1104) ; le
  visa en garde l'identifiant, le nom, le SHA-256 et la source (`OTR`, `CNSS`, `AUTRE`), jamais les octets. Un document
  inconnu, remplacé, ou du dossier pour la banque lui-même : `422 ACCUSE_INTROUVABLE`.
- **AC-4** : seule une version **figée et à jour** se vise : sinon `409 DOSSIER_BANQUE_NON_FIGE` ou
  `409 DOSSIER_BANQUE_PERIME` ; une version déjà visée : `409 DOSSIER_BANQUE_DEJA_VISE` (le visa ne se défait pas ni ne
  se réécrit).
- **AC-5** : lire le dossier d'une banque rend `visa` sur chaque génération (ajout seul) ; quand la génération est
  périmée, le visa est `caduc: true` : une modification après le visa exige une nouvelle génération, un nouveau figement
  et un **nouveau visa**.
- **AC-6** : la mention du visa est fixe : « Visé par <cabinet> sur la base des informations fournies par le client. Ne
  constitue pas une certification des comptes. » ; les octets du PDF et de l'Excel figés ne changent pas.
- **AC-7** : droit `financement:dossier:valider` (comme figer) ; états du dossier de financement : `BROUILLON`, `PRET`,
  `REMIS` ; l'acte est tracé à la piste d'audit (`geste: VISA`).

## Décisions retenues par défaut (contestables)

- **D-1241-1 — Le visa est un acte de l'associé, sous un droit existant** : `financement:dossier:valider`, celui qui fige.
  **Aucun droit neuf, donc aucune demande à B.** L'auteur est le `sub` du jeton ; le backend ne calcule aucun nom
  (règle « par Prénom Nom partout » : l'écran affiche le nom à partir de cet identifiant).
- **D-1241-2 — Le niveau de preuve se calcule** (AC-2) à partir du contenu réassemblé au moment du visa (nombre
  d'exercices validés de l'historique) et du nombre d'accusés ; le cabinet ne choisit pas son niveau, ce qui évite un
  niveau « établi » sans exercice validé. Il reste gelé dans le visa.
- **D-1241-3 — Le visa vit dans la génération figée** (champ `visa`, `null` avant), donc dans `dossiersBanque` : aucune
  migration, aucun nouveau compteur, même écriture gardée que le figement. Une nouvelle génération n'a pas de visa.
- **D-1241-4 — Un dossier visé est figé, et le reste** : la version visée est déjà figée (D-1086-5) ; toute
  modification du dossier la rend périmée et le visa caduc (AC-5) ; on ne retire pas un visa, on en pose un neuf sur la
  version suivante. Le refus de viser une version périmée est `DOSSIER_BANQUE_PERIME`.
- **D-1241-5 — Les accusés se joignent au visa, pas après** : au plus 10, un par document, avec leur source. Les joindre
  après le visa reviendrait à réécrire un acte signé ; un accusé tardif passe par une nouvelle version et un nouveau visa
  (Q-PO-1241-2).
- **D-1241-6 — La remise n'exige pas le visa** : `PRET` → `REMIS` exige toujours une version figée à jour (1086) ;
  le visa est un plus que l'écran montre (Q-PO-1241-1, défaut : facultatif).
- **D-1241-7 — Aucun fichier ni topic neuf, aucune dépendance** ; le PDF figé n'est pas rendu de nouveau (pas de page
  de visa dans le PDF : le visa se lit à l'écran et par l'API, comme le suivi).

## Questions au PO (avec défaut, on avance)

- **Q-PO-1241-1** : la remise à une banque doit-elle **exiger** le visa du cabinet ? *Défaut : non, facultatif.*
- **Q-PO-1241-2** : joindre un accusé **après** le visa (sans nouvelle version) ? *Défaut : non (D-1241-5).*
- **Q-PO-1241-3** : un visa doit-il être **réservé aux associés** par un droit propre (`financement:dossier:viser`) ?
  *Défaut : non, `valider` suffit ; un droit neuf demanderait B (auth, catalogue).*

## Intégration (poste 1) — 2026-12-19

**Fusion :** `prospera-bilan-service` **#226** en « Rebase and merge » → `dev` **`b780f85`** (tête testée `61ba6b0`, arbre
identique). Rebase de `f282027` sur `dev` `30fe7d8` (après 1234, 1237 et son correctif, #229, #232, #234, #235) sans
conflit, avec `core.autocrlf=false` ; `openapi:snapshot` rejoué : `openapi.json` **inchangé**. Contrat inchangé (forme
annoncée le 16/12). **Aucun défaut trouvé** ; aucun changement de `src/` à l'intégration.

**Ajouté dans la PR (commit `61ba6b0`) :** `test/mongo/visa-dossier-banque.mongo-spec.ts` (le visa sur un vrai MongoDB :
rangé par l'écriture conditionnelle et relu tel quel, `caduc` jamais rangé, un visa ne se réécrit pas, **cinq visas
simultanés n'en laissent qu'un**, isolation du dossier client, caduc à la relecture) ; la pile
`scripts/recette/1241/pile-1241.yml` et le scénario `gate-1241.mjs`, que le poste 2 ne pouvait pas écrire.

**Prouvé sur le poste 1** (commentaire « Preuves locales (sans CI GitHub) » de la PR) : eslint, tsc, build : 0 ;
unitaires 424 suites, 15 625 réussis, 7 sautés, et les 13 suites qui chargent le binaire Kafka natif (absent du
`node_modules` Windows) rejouées dans l'image `verification` : 13/13, 238/238 ; **e2e 54 suites, 4 109/4 109** (dont le cas
STORY-1241 écrit sur le poste 2, vert au premier passage) ; **repères sur vrai MongoDB 5 suites, 23/23** (dont
`visa-dossier-banque` 5/5) ; binaire Kafka natif chargé et `src/kafka` 13 suites 65/65 dans l'image `verification` ;
**`docker compose up`** (MongoDB rs, Kafka KRaft) : Nest démarré, aucune erreur de dépendance, route mappée ;
**`gate-1241` 18/18** : OpenAPI servie (route, `ViserDossierBanqueDto`, `VisaDossierBanqueDto`, `AccuseJointDto`), 401,
KYC, état publié et dossier lus sur Kafka, 403 `DROIT_INSUFFISANT`, 400 ×2, 404 `BANQUE_INTROUVABLE`, 409
`DOSSIER_BANQUE_NON_FIGE` ×2, `DOSSIER_BANQUE_DEJA_VISE`, `DOSSIER_BANQUE_PERIME`, aucun refus n'écrit, visa relu sur
`GET …/dossier` et **caduc** quand le dossier a changé. Le visa accepté (200) se prouve sur vrai MongoDB par la spec (la
chaîne de données d'un dossier complet n'existe pas sur la pile).

**Reste ouvert :** **→ C** : FE-155 amendée P3 lit `visa` sur `GET …/dossier` (`niveau`, `accuses`, `caduc`, `visePar`).

## Contrat

`POST /api/v1/dossiers/{dossierId}/financements/{financementId}/banques/{banqueId}/dossier/viser`, corps
`{ version?: number, accuses?: [{ documentId, source: 'OTR'|'CNSS'|'AUTRE', libelle?: string }] }` ; réponse **200** :
le dossier de la banque (`DossierBanqueDto`) dont la génération visée porte
`visa: { viseLe, visePar, cabinet, version, empreinteDonnees, niveau, accuses[{ documentId, nom, sha256, source, libelle }], mention, caduc }`.
Refus : `DOSSIER_FINANCEMENT_NON_MODIFIABLE`, `DOSSIER_BANQUE_NON_FIGE`, `DOSSIER_BANQUE_PERIME`,
`DOSSIER_BANQUE_DEJA_VISE` (409), `ACCUSE_INTROUVABLE` (422), 400 de validation, `BANQUE_INTROUVABLE` (404), refus de
droit `DROIT_INSUFFISANT` (`financement:dossier:valider`). Lecture : `GET …/dossier` (ajout de `visa` sur `derniere` et
`figees[]`). OpenAPI typée.

## Correctif du 2026-12-23 (trouvé en codant FE-155) — le niveau de preuve lu avant le visa

Codé dans `prospera-bilan-service`, branche `c-financement-fe155` (contrat annoncé dans « ⚠ Contrats » du journal de C).

- **D-1241-8 — `preuves` sur chaque génération** : `{ niveauSansAccuse, exercicesValides[], pieces[{ libelle, detail, etat: JOINT | MANQUE }] }`. Le
  niveau sort de la même fonction, sur les mêmes exercices, que celui du visa (AC-2). `pieces` : les exercices validés ; ce que
  cette banque demande parmi accusés de DSF, attestation CNSS et régularité fiscale ; les fichiers `ACCUSE_DEPOT` de la banque. Un
  accusé présent ne compte que joint au visa. **`null` sur une génération périmée** : elle ne se vise plus, et ses données ne se
  relisent pas ; le visa garde son niveau gelé.
- Les accusés neufs se déposent sous `ACCUSE_DEPOT` (STORY-1104, D-1104-35) ; les autres documents courants se joignent toujours (AC-3).
- Un visa ferme la correction des saisies du suivi faites avant lui, pas de celles qui le suivent : STORY-1107, D-1107-31.

## Hors périmètre

L'écran (FE-155 amendée P3, par C) ; le lien avec les accusés OTR et CNSS de `fiscal-service` et `paie-service` (ici, un
accusé est un document déposé au dossier de financement) ; les banques partenaires (utilisateur) ; la page de visa dans
le PDF ; le retrait d'un visa.

## Remparts et propositions

**Rempart : R4** (chaîne de preuve) · **P3** « le dossier signé ». Le dépôt est public : cette fiche ne reprend que la
règle, rien de la note privée.
