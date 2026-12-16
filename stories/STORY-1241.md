# STORY-1241 : Le dossier pour la banque signé par le cabinet (le visa, le niveau de preuve, les accusés joints)

Status: code — **prise par le poste 2 le 2026-12-16** (`REGLES-DES-GROUPES.md` §1.11), codée sans Docker et rendue
en `code` (PR non fusionnée) pour intégration par le poste 1 ; fiche écrite juste avant le code, contrat annoncé dans
« ⚠ Contrats » du journal de C.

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

## Contrat

`POST /api/v1/dossiers/{dossierId}/financements/{financementId}/banques/{banqueId}/dossier/viser`, corps
`{ version?: number, accuses?: [{ documentId, source: 'OTR'|'CNSS'|'AUTRE', libelle?: string }] }` ; réponse **200** :
le dossier de la banque (`DossierBanqueDto`) dont la génération visée porte
`visa: { viseLe, visePar, cabinet, version, empreinteDonnees, niveau, accuses[{ documentId, nom, sha256, source, libelle }], mention, caduc }`.
Refus : `DOSSIER_FINANCEMENT_NON_MODIFIABLE`, `DOSSIER_BANQUE_NON_FIGE`, `DOSSIER_BANQUE_PERIME`,
`DOSSIER_BANQUE_DEJA_VISE` (409), `ACCUSE_INTROUVABLE` (422), 400 de validation, `BANQUE_INTROUVABLE` (404), refus de
droit `DROIT_INSUFFISANT` (`financement:dossier:valider`). Lecture : `GET …/dossier` (ajout de `visa` sur `derniere` et
`figees[]`). OpenAPI typée.

## Hors périmètre

L'écran (FE-155 amendée P3, par C) ; le lien avec les accusés OTR et CNSS de `fiscal-service` et `paie-service` (ici, un
accusé est un document déposé au dossier de financement) ; les banques partenaires (utilisateur) ; la page de visa dans
le PDF ; le retrait d'un visa.

## Remparts et propositions

**Rempart : R4** (chaîne de preuve) · **P3** « le dossier signé ». Le dépôt est public : cette fiche ne reprend que la
règle, rien de la note privée.
