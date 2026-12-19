# STORY-1169 : La déclaration CNSS mensuelle (DRC), au format du guide de la CNSS, produite et jamais déposée

Status: done (2026-12-19 ; codée le 16/12 par le **poste 2**, intégrée par le poste 1 : prospera-paie-service **#6** → `dev` `4ff8690` ; groupe C, lot 9 n° 21) — fiche écrite juste avant le code, d'après le plan du
lot 9 (D-L9-1 : « STORY-1169 revient en 1.0 »), la recherche du 27/11 (`coordination/recherche-cnss-mobile-money-2026-11-27.md`,
sujet 1), le plan du lot 8 (§3.2 : ce qui reste ouvert), FE-188 (D-188-4 : l'amendement R1 de FE-145 « la DRC CNSS du mois »)
et les fiches de STORY-1091 (salarié), 1092 (bulletins figés, D-1092-20 aucun taux dans le code), 1170 (fichier produit,
figé, chiffré, versionné ; même patron) et 1267 (référentiel social publié, lu par mois).

**Service :** `prospera-paie-service` (module `paie`, M41) · **Points :** 8 · **Epic :** EPIC-269 · **Rempart :** R1
(« déclarations CNSS et AMU ») · **Lot :** 9, n° 21.
**Dépend de :** STORY-1092 (fait), 1170 (fait : patron du fichier produit), 1267 (fait : le référentiel lu par mois).
**Débloque :** FE-145 amendée R1 (l'écran « DRC du mois », fait par C plus tard : cette fiche ne le fait pas).

---

## Pourquoi

Depuis décembre 2023 l'employeur dépose chaque mois, sur `compte.cnss.tg`, **une DRC** (Déclaration des Rémunérations et
des Cotisations) qui remplace l'appel de cotisations mensuel et la déclaration nominative trimestrielle. Au-delà de vingt
assurés, la CNSS recommande l'import d'un fichier Excel. « Le mois est clôturé : je télécharge le fichier de la DRC, je le
dépose moi-même sur le portail, je note la référence. » Prospera **prépare** ; il ne se connecte pas à la CNSS, ne dépose
rien et ne paie rien (le dépôt sur le portail et l'AMU en ligne restent après la 1.0, plan du lot 9, D-L9-1).

## Ce qui est attendu (AC-1 → AC-8)

| AC | Critère |
|---|---|
| AC-1 | Une période **clôturée** produit un fichier **`.xlsx` au format du guide de la CNSS** (v1.0, décembre 2023) : un onglet, les **15 colonnes A → O** dans l'ordre, une ligne par salarié du livre de paie, types respectés (texte, entier, nombre ; dates `AAAA-MM-JJ` en texte). |
| AC-2 | **Les chiffres sont ceux des bulletins figés** : rémunération = assiette cotisable du bulletin (plancher SMIG compris) ; colonnes L → O = part salariale + part patronale de la branche (RP, PF, PV, AMU) ; jamais un recalcul. La somme des quatre colonnes de toutes les lignes égale les cotisations CNSS du livre de paie (salariale + patronale). |
| AC-3 | **Aucun taux, aucun montant de référence dans le code** (D-1092-20) : les libellés d'en-tête portant un taux (« RP (2%) »…) se lisent au référentiel social du mois ; l'échéance se lit à l'élément `DATE_DE_VERSEMENT`. Le garde `contrat-1092.spec.ts` couvre les fichiers neufs. |
| AC-4 | **Jamais une déclaration fausse** : avant la clôture, 409 ; un numéro d'assuré CNSS manquant, un contrat de type `AUTRE` (aucun code d'assuré), un salarié sorti sans motif connu : **422 nommé** (salarié et champ, jamais une valeur), aucun fichier ; l'aperçu nomme les mêmes manques avant la production. |
| AC-5 | **Données sensibles** : le fichier est chiffré au repos (`champs-sensibles` v1, champ `paie.documents`) ; l'aperçu masque le numéro d'assuré ; le fichier en clair exige `paie:salarie:gerer` et son téléchargement est tracé ; aucune donnée personnelle dans les journaux, les erreurs ni la base en clair. |
| AC-6 | **Figé, versionné** : SHA-256 sur les octets, servi re-haché (502 `DOCUMENT_ALTERE` s'il est altéré) ; les mêmes données (même contenu, D-1169-13) rendent la même version ; une fiche corrigée donne la version suivante ; deux productions concurrentes : l'une passe, l'autre 409. |
| AC-7 | **Le dépôt reste au client** : aucune route ne transmet à la CNSS, aucun client HTTP vers `cnss.tg` ; « J'ai déposé la DRC » **note** la référence du portail et le jour du dépôt, tracés, sans rien envoyer (garde structurelle). |
| AC-8 | **L'échéance est dite** : le 15 du mois suivant (lue au référentiel), avec ses réserves (report d'un jour non ouvré non appliqué, majorations non calculées) ; le récapitulatif donne masse salariale, nombre de salariés, cotisations par branche (parts salariale et patronale) et cotisations dues, au format de l'en-tête de la grille du portail. |

## Décisions du groupe C avant le code (2026-12-16) — D-1169-1 → 12

- **D-1169-1 — Le patron de 1170, transposé.** `DeclarationCnssService` (module `paie`, dossier `declaration-cnss/`) sur la
  période clôturée : un domaine pur (`domaine/drc.ts` : lignes, codes, manques, échéance, nom), un rendu `.xlsx`
  (`documents/rendu-drc.ts`), un service et un contrôleur. La clôture de 1092 et les ordres de 1170 ne sont pas touchés.
- **D-1169-2 — Le fichier, colonne par colonne** (guide, p. 4). A `No. Mle` = matricule ; B `No. Assurance` = numéro CNSS de
  la fiche (déchiffré) ; C `Nom`, D `Prénoms` ; E `Code Type Ass.` = 1 (CDI), 5 (CDD), 12 (stagiaire), 4 (apprenti),
  les autres types de contrat n'ont pas de code : refus (AC-4) ; F `Nbr. Jr` = jours présents du mois, **figés à la
  clôture** (`lignesFigees`, entier) ; G `Rémunération` = l'assiette cotisable du bulletin, entier en FCFA ; H `Nature
  Rémun.` = 1 (ordinaire) ; I `Date Emb.` = la date d'entrée de la fiche ; J `Date Sortie` et K `Code Motif Sortie` : la
  date et le motif de la fiche **si la sortie tombe au plus tard le dernier jour du mois** (sinon vides) ; L `RP`, M `PF`,
  N `PV`, O `AMU` : parts salariale + patronale de la branche au bulletin. Mapping des motifs : démission 102,
  licenciement 103, décès 104, retraite 108, fin de contrat 204 ; le motif `AUTRE` n'a pas de code : refus.
- **D-1169-3 — La rémunération déclarée est l'assiette cotisable.** C'est l'assiette sur laquelle le bulletin a calculé les
  cotisations (le plancher au SMIG s'y applique, aucun plafond) : la colonne ne contredit donc jamais les colonnes L → O
  (l'exemple du guide : 100 000 de rémunération, cotisations à 2 %, 3 %, 16,5 % et 10 % de cette valeur).
- **D-1169-4 — Une ligne par salarié, une seule nature.** Le bulletin fond le salaire, les heures supplémentaires, les
  primes et rappels : la DRC de Prospera porte **une ligne par salarié, nature 1 « ordinaire »** (Q-PO-1169-2).
- **D-1169-5 — Les montants des cotisations sont ceux des bulletins** (entiers) : la colonne d'une branche est la somme de
  deux entiers déjà arrondis par le calcul de la paie ; aucune règle d'arrondi n'est ajoutée ici (Q-PO-1169-3).
- **D-1169-6 — Le modèle du fichier** (ce que le guide ne dit pas, `[ASSUMPTION]`, Q-PO-1169-1) : un onglet `DRC`, la ligne 1
  est l'en-tête des 15 libellés du guide (`No. Mle`, `No. Assurance`, `Nom`, `Prénoms`, `Code Type Ass.`, `Nbr. Jr`,
  `Rémunération`, `Nature Rémun.`, `Date Emb.`, `Date Sortie`, `Code Motif Sortie`, `RP (x%)`, `PF (x%)`, `PV (x%)`,
  `AMU (x%)`), les données dès la ligne 2, aucune ligne d'employeur. Le `x` se lit au référentiel du mois (taux salarié +
  taux employeur de la branche) ; si le référentiel lu aujourd'hui n'est plus celui de la clôture, le libellé perd son
  taux (`RP`, `PF`, `PV`, `AMU`) et l'aperçu le dit. Premier fichier réel obtenu du portail : le comparer et corriger.
- **D-1169-7 — Produite sur demande, figée, chiffrée, versionnée** (comme D-1170-6) : `POST …/declaration-cnss`
  (`paie:periode:cloturer`) range le `.xlsx` dans `paie_documents` (nature `DRC_CNSS`) dans une transaction ; mêmes octets
  ⇒ version courante (200) ; autres octets (fiche corrigée) ⇒ version suivante ; l'historique garde les empreintes. Le
  classeur est écrit avec des horodatages fixes (la date de clôture) pour que les mêmes données donnent les mêmes octets.
- **D-1169-8 — Les lectures.** `GET …/declaration-cnss` (`paie:dossier:consulter`) : l'aperçu — récapitulatif, lignes
  (numéro d'assuré **masqué**), échéance, manques, version produite et ses empreintes, `depot`, `avertissement`,
  `reserves`. `GET …/declaration-cnss/fichier` (`paie:salarie:gerer`) : le `.xlsx` figé, déchiffré et re-haché, en-tête
  `X-Empreinte-Sha256`, téléchargement tracé ; 404 `DRC_NON_PRODUITE` avant la première production.
- **D-1169-9 — Le dépôt est noté, jamais fait.** `POST …/declaration-cnss/depot` (`paie:periode:cloturer`) `{ reference,
  deposeLe? }` : la référence du portail (3 à 60 caractères : lettres, chiffres, `/ . _ -`) et le jour du dépôt (par défaut
  aujourd'hui, jamais dans le futur) s'ajoutent à la liste des dépôts de la version produite (D-188-4). Refus : 404
  `DRC_NON_PRODUITE` si rien n'est produit. Aucun appel sortant. Une **garde structurelle** (AST de `src/` et `package.json`,
  patron de `garde-aucune-execution-de-paiement.spec.ts`) interdit toute route qui dépose, transmet ou soumet à la CNSS et
  tout client ou adresse du portail ; chaque motif mord sur un exemple.
- **D-1169-10 — L'échéance et ce qu'elle ne dit pas.** Date = jour limite de l'élément `DATE_DE_VERSEMENT` du référentiel du
  mois, au mois suivant si l'élément le dit. Si l'élément est à compléter : `echeance: null` et le manque nommé (la DRC se
  produit quand même). **Le report d'un jour non ouvré n'est pas appliqué** (aucune règle trouvée, Q-PO-1169-4) et **les
  majorations de retard ne sont pas calculées** (5 % puis 1 % par mois après trois mois : aucune valeur au référentiel
  publié ; hors périmètre) : l'aperçu les nomme dans `reserves`.
- **D-1169-11 — Manifeste `paie` 0.4.0** : deux routes de lecture neuves (`routesLectureSeule`) ; aucun droit neuf, aucun
  fait ni topic (rien n'est publié : la DRC est un document, pas un fait). **→ B** : recopie au catalogue (regroupée avec 0.3.0).
- **D-1169-12 — Les preuves.** Unitaires du domaine (lignes, codes, manques, somme = livre, échéance, nom, libellés sans
  taux), du rendu (15 colonnes, types, horodatages fixes, mêmes données ⇒ mêmes octets), du service (refus, versions,
  dépôt) avec stockage simulé ; garde structurelle (motifs qui mordent) ; invariants du socle ; e2e sur vrai MongoDB écrit
  (poste 1) ; mutations des règles neuves.

- **D-1169-13 — Pris au code : la version se décide sur le contenu, pas sur les octets.** Une archive Excel porte l'heure
  d'écriture de ses entrées : deux écritures des mêmes données n'ont pas les mêmes octets (vérifié). La production compare
  donc l'**empreinte du contenu** (libellés + lignes, `fichier.empreinteContenu`) à celle de la version courante : égale ⇒
  même version, rien n'est réécrit ; différente ⇒ version suivante. Le SHA-256 des octets (`fichier.empreinte`) reste celui
  du fichier figé, servi re-haché. (Amende D-1169-7 : « mêmes octets ».)
- **D-1169-14 — Pris au code : la DRC se produit même sans référentiel lisible.** Si aucune source ne couvre le mois, les
  libellés n'ont pas de taux (comme D-1169-6) et l'échéance est `null` ; la DRC ne dépend que des bulletins figés.

## Routes (paie, sous `/api/v1/paie/dossiers/{dossierId}/periodes/{periode}`)

| Route | Droit |
|---|---|
| `GET /declaration-cnss` (aperçu, numéros d'assuré masqués) | `paie:dossier:consulter` |
| `POST /declaration-cnss` (produire ou rendre la version courante) | `paie:periode:cloturer` |
| `GET /declaration-cnss/fichier` (`.xlsx` figé, tracé, `X-Empreinte-Sha256`) | `paie:salarie:gerer` |
| `POST /declaration-cnss/depot` (`{ reference, deposeLe? }` : noter le dépôt fait par le client) | `paie:periode:cloturer` |

Refus nommés ajoutés : `DONNEES_DRC_MANQUANTES` (422, `{ manques: [{ salarieId, matricule, champs }] }`),
`DRC_NON_PRODUITE` (404), `PRODUCTION_CONCURRENTE` (409, repris) ; repris : `PERIODE_NON_CLOTUREE`, `DOCUMENT_ALTERE`.
Document `paie_documents` : nature `DRC_CNSS`. Sous-document de la période : `drc` = `{ version, produiteLe, produitePar,
fichier: { nomFichier, empreinte, nombre, total }, historique, depots }`, aucun nom ni numéro d'assuré. Gestes de la
période : `PRODUCTION_DRC_CNSS`, `TELECHARGEMENT_DRC_CNSS`, `DEPOT_DRC_CNSS_NOTE` (sans valeur).

## Questions au PO (défauts appliqués, journal de C)

- **Q-PO-1169-1** — Le modèle `.xlsx` de la CNSS (nom de l'onglet, ligne d'en-tête, lignes d'employeur) ne se télécharge
  qu'une fois connecté à `compte.cnss.tg`. Défaut : un onglet `DRC`, en-tête des 15 libellés du guide en ligne 1. À lever sur
  le premier fichier réel (avec le cabinet pilote).
- **Q-PO-1169-2** — Plusieurs lignes par salarié selon la nature de rémunération (ordinaire, treizième mois, heures
  supplémentaires…) ? Défaut : une ligne, nature 1.
- **Q-PO-1169-3** — Arrondi des cotisations (colonnes L → O « NOMBRE ») : Défaut : la somme des entiers des bulletins.
- **Q-PO-1169-4** — Échéance si le 15 n'est pas un jour ouvré : Défaut : le 15, sans report (à lire plus tard au calcul
  commun de `fiscal-service`, STORY-1236).
- **Q-PO-1169-5** — Le code du motif de sortie : le guide donne l'exemple « 2 » mais ses codes vont de 101 à 206. Défaut : les
  codes à trois chiffres du tableau 3. Les colonnes « complément AMU » de la grille en ligne ne sont pas dans l'import et ne
  sont pas produites.

## Hors périmètre

Le dépôt sur le portail de la CNSS et tout accès à `compte.cnss.tg` (après la 1.0) ; l'AMU en ligne ; le calcul des
majorations de retard et le report d'un jour non ouvré ; la ventilation par nature de rémunération ; les colonnes
« complément AMU » ; le numéro d'employeur CNSS (pas tenu) ; l'écran (FE-145 amendée R1, C) ; l'écriture comptable (B).

## Livraison (poste 2) — 2026-12-16

**Code :** `prospera-paie-service` **#6** (`[poste 2]`, base `dev`, **non fusionnée**), branche `MNV-1169`, SHA de tête
`86069303d7ba1705676cfe3b81d678bbd0f4089d`. Manifeste `paie` 0.4.0 recopié à l'octet (docs #1480, `main` `3d110d0`, sha256
LF `48f42b9f…`).

**Ce qui est livré** (conforme à l'annonce) : `DeclarationCnssService` et son contrôleur (`modules/paie/declaration-cnss/`),
le domaine pur (`domaine/drc.ts`), le rendu Excel (`documents/rendu-drc.ts`), la nature de document `DRC_CNSS`, le
sous-document `drc` de la période, la garde structurelle `src/socle/garde-aucun-depot-cnss.spec.ts`, le script de mutations
`scripts/recette/1169/mutations-1169.mjs`. La clôture de 1092 et les ordres de 1170 ne sont pas touchés ; aucune dépendance
ajoutée (`exceljs` y était).

**Prouvé sur le poste 2** (Node 25, `npm ci --ignore-scripts`, sans Docker, sans CI GitHub) :
- `prettier --check`, `eslint --max-warnings 0`, `tsc --noEmit`, `nest build` : verts.
- Unitaires : **36 suites, 386 réussis, 5 sautés** (les specs MongoDB), 0 rouge. Neufs : domaine 14, rendu Excel 3, service
  sur faux modèles 16 (409 avant la clôture, 422 nommé sans valeur, version 1 chiffrée, rejeu même version, fiche corrigée ⇒
  version 2, course ⇒ 409, 502 sur un fichier altéré, dépôt noté, jour futur refusé, taux lus au référentiel, plancher du
  SMIG, échéance non lisible), garde structurelle 4, invariants du socle et garde « aucun taux dans le code » verts.
- **Mutations 49/49 tuées** (45 au premier passage ; quatre survivantes — jours travaillés, assiette cotisable, taux des
  libellés, état « à compléter » de l'échéance — tuées par des tests ajoutés).

**À prouver sur le poste 1** (rien de ceci n'a pu être joué sans Docker) :
1. `docker compose up` du service (câblage Nest de `DeclarationCnssController` et du service : aucune
   `UnknownDependenciesException`).
2. L'**e2e sur vrai MongoDB** en jeu de répliques (`test/paie.e2e-spec.ts`, test « STORY-1169 », écrit, **jamais joué**,
   17 tests sautés ici faute de `MONGODB_URI_TEST`) ; le test final « aucune donnée personnelle en clair » couvre les trois
   numéros d'assuré. Point à vérifier : un `PUT` de la fiche conserve la sortie de Yao (motif 102 attendu au fichier).
3. Le contrat OpenAPI (`/api/docs-json`) des quatre routes, le scénario `grp-c` sur le vrai service (un
   `gate-1169.mjs` n'a pas été écrit : pas de pile ici), le fichier ouvert dans Excel.
4. La comparaison du fichier au premier **modèle réel** téléchargé sur `compte.cnss.tg` (Q-PO-1169-1).

**Demandes** : **→ B** — recopie de `paie` 0.4.0 au catalogue (regroupée avec 0.3.0), aucun droit neuf. **→ A/C** — FE-145
amendée R1 lit les quatre routes. **Ouvert** : Q-PO-1169-1 → 5 (défauts appliqués) ; le numéro d'employeur CNSS n'est pas
tenu (le portail le demande) ; majorations de retard et report d'un jour non ouvré non calculés.

## Intégration (poste 1) — 2026-12-19

**Fusion :** `prospera-paie-service` **#6** en « Rebase and merge » → `dev` **`4ff8690`** (tête de branche testée `07d1e36`).
La branche partait déjà de `dev` `0c5a96c` (valeurs de départ 2026.2, STORY-1267) : rebase sans changement.

**Défauts corrigés à la source dans la PR :**
- **Les valeurs de départ ne se voyaient pas sur la DRC.** La 2026.2 embarquée porte **toutes** ses valeurs `A_CONFIRMER`
  (taux, plafond, SMIG, échéance) ; la DRC les lit (taux des libellés, échéance) et les bulletins figés s'en servent
  (assiette, plancher). Les éléments dont dépend la DRC encore `A_CONFIRMER` au référentiel du mois sont désormais nommés
  dans les réserves de l'aperçu (« Valeurs du référentiel social encore à confirmer par l'expert (…) ») ; unitaire, e2e et
  scénario. Champ `reserves[]` existant : aucun contrat ne bouge.
- **L'e2e écrit sur le poste 2 n'avait jamais tourné** : il supposait la ligne 2 du fichier = S0001, alors que les lignes
  suivent le rang des bulletins figés. Chaque ligne est retrouvée par son matricule (le code était juste).
- La pile `scripts/recette/1169/pile-1169.yml` et le scénario `gate-1169.mjs`, que le poste 2 n'avait pas pu écrire.

**Prouvé sur le poste 1** (commentaire « Preuves locales (sans CI GitHub) » de la PR) : prettier, eslint, tsc, build : 0 ;
unitaires 36 suites, **387** réussis, 5 sautés ; **mutations 49/49** ; **e2e sur vrai MongoDB en jeu de répliques 22/22**
(dont « STORY-1169 » : la sortie de Yao, motif 102, conservée après un `PUT` de la fiche ; « aucune donnée personnelle en
clair ») ; spec MongoDB du socle 9/9 ; images `verification` et `runtime` (Node 24) ; **`docker compose up`** du service
(MongoDB rs, Kafka KRaft) : démarré, aucune `UnknownDependenciesException` ; **scénario `gate-1169` 20/20** sur le vrai
service : 409, manque nommé, 422, 403, 404, version 1 (cotisations de la DRC = livre), empreinte, rejeu, dépôt noté,
**OpenAPI 4/4 routes**, DRC chiffrée, aucun numéro ni nom en clair, trace ; journaux du service sans donnée personnelle.

**Le modèle réel de la CNSS : ce qui se prouve, ce qui reste.** Le scénario compare le fichier au guide **public** de la
CNSS (« Guide de préparation du fichier Excel de chargement », v1.0, décembre 2023,
`cnss.tg/cnss-media/2024/01/GUIDE-EXCEL_DRC.pdf`) : les **15 libellés A → O à l'identique**, taux compris
(`RP (2%)`, `PF (3%)`, `PV (16.5%)`, `AMU (10%)`, lus au référentiel), le formatage TEXTE (A-D, I, J) / NOMBRE (les autres),
les codes du tableau 1 (CDI 1, apprenti 4, CDD 5) et du tableau 3 (démission 102) : **conformes**. **Non prouvable ici** :
le gabarit `.xlsx` qui ne se télécharge qu'une fois connecté à `compte.cnss.tg` (nom d'onglet, ligne d'en-tête,
éventuelles lignes d'employeur) : Q-PO-1169-1 reste ouverte, à lever sur le premier fichier réel du cabinet pilote.
