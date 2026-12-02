# STORY-1158 : Le fichier des écritures, et la preuve qu'il est entier

Status: done — **livrée le 2026-12-02** : comptabilité **#36** (`dev` `4052d8c`), catalogue **#114** (`dev` `44df58a`) ; fiche et contrat annoncés avant le code (stories **#1209**). Lot 8 de B, n° 11,
`coordination/PLAN-LOT-8-2026-11-27.md` §2.1 ligne 11 (**avancée** : sa forme est celle que lit l'import de D,
STORY-1173, plan §3 ligne 14 et §6) ; identifiant réservé le 26/11, D-L8B-1.

**Épic :** EPIC-120 · **Points :** 5 · **Dépôt :** `prospera-comptabilite-service` (module neuf
`src/fichier-des-ecritures`, et `src/piste` pour la vérification). **Dépend de :** STORY-1147 (mois clos, tête de la
chaîne), 964 (piste chaînée, validation inaltérable), 970 (sceau de la clôture), 1143 (origine des écritures), 968 et
969 (tiers, lettrage). **Sources :** `epics-comptabilite-complements-2026-11-26.md` (STORY-1158, AC-1 → AC-5) ;
`frontend-stories/FE-163.md` (attendu 4 et 5, AC-3, AC-4, routes « à confirmer », « Écarts » 3, 4, 5, 6, questions 1, 3,
5) ; `frontend-stories/FE-169.md` (l'import de D relit le fichier exporté) ; code relu sur `origin/dev` de la
comptabilité **`e1f68a4`**.

---

## Pourquoi

L'associé remet au contrôleur fiscal le journal général de l'exercice, et le contrôleur peut vérifier qu'aucune écriture
n'a été retirée. La piste est chaînée depuis 964, mais rien ne sort le journal ni ne prouve à un tiers que le fichier
remis est entier.

## Ce qui existait (relu avant d'écrire)

- `GET …/exercices/{e}/piste/verification` (964, `comptabilite:piste:consulter`) : relit la chaîne, rend `intacte`,
  `entrees`, `tete`, `rupture { rang, motif, entreeId? }`. Elle prouve la **piste**, pas les **écritures** : une écriture
  validée effacée de `ecritures` laisse la chaîne intacte.
- Chaque écriture validée naît avec son entrée de piste (`objet.type = 'ecriture'`, `donnees.statut = 'VALIDEE'`,
  `journal`, `numero`, `dateEcriture`, `totalDebit`, `totalCredit`) : validation et contre-passation (964), à-nouveaux et
  leur contre-passation (970), écart de règlement du lettrage (969). C'est l'invariant que la story rapproche.
- Mois clos : `periodesCloses.jusquAu` sur la tête de la chaîne (1147) ; sceau de clôture (970) : une chaîne scellée ne
  reçoit plus d'entrée, sauf la réouverture.
- Lettrage à côté des écritures (`lettrages`, `delettrages`, ligne citée par `<ecritureId>:<rang>`) ; tiers figés
  (`code`, `nom`) ; `origine` absente = `SAISIE` (D-1143-14). Devises de tenue : XOF, XAF (sans décimales).
- `exceljs` est déjà une dépendance (import du plan Sage) ; aucun export, aucun manifeste de format.
- La CORS du service n'expose aucun en-tête : un `X-Empreinte-Sha256` n'est pas lisible par l'écran (d'où une vue JSON).

## Contrat annoncé avant le code (2026-12-01)

Routes neuves sous `/api/v1/dossiers/{d}` (comptabilité, OpenAPI vivant) :

| Route | Droit | Réponse |
|---|---|---|
| `POST …/exercices/{e}/fichiers-des-ecritures` `{ format: CSV \| XLSX, periode?: AAAA-MM }` | **`comptabilite:ecritures:exporter`** (neuf) | 201 vue de l'export |
| `GET …/exercices/{e}/fichiers-des-ecritures` | `comptabilite:piste:consulter` | `{ fichiers: [vue] }`, le plus récent d'abord |
| `GET …/exercices/{e}/fichiers-des-ecritures/{id}` | `comptabilite:piste:consulter` | vue |
| `GET …/exercices/{e}/fichiers-des-ecritures/{id}/contenu` | `comptabilite:ecritures:exporter` | le fichier, à l'octet (`text/csv; charset=utf-8` ou XLSX), `X-Empreinte-Sha256` |
| `GET …/exercices/{e}/fichiers-des-ecritures/{id}/preuve` | `comptabilite:piste:consulter` | `text/plain` : la preuve, avec le format (manifeste joint) |
| `GET …/fichiers-des-ecritures/format` | `comptabilite:dossier:consulter` | le format (nom, version, encodage, séparateur, colonnes) |

**Vue de l'export** : `{ id, dossierId, exerciceId, format, formatDuFichier { nom, version }, perimetre (EXERCICE |
MOIS_CLOS | PERIODE), periode?, du, au, exerciceClos, ecritures, lignes, totalDebit, totalCredit, devises[], sha256,
taille, nom, tete { rang, empreinte } | null, entree { rang, empreinte }, exportePar, exporteLe }` — `tete` : la tête de
la piste que le fichier reflète ; `entree` : l'entrée `FICHIER_DES_ECRITURES_EXPORTE` de l'export, qui porte le SHA-256
du fichier dans la chaîne.

Refus neufs : 409 `AUCUNE_PERIODE_CLOSE` (ni exercice clôturé ni mois clos : rien à exporter), 409 `PERIODE_NON_CLOSE`
(`periode` demandée encore ouverte) ; 422 `FICHIER_TROP_VOLUMINEUX` ; 404 `FICHIER_DES_ECRITURES_INTROUVABLE`.
Existants repris : 400 `PERIODE_MALFORMEE`, 404 `PERIODE_INCONNUE`.

**`GET …/piste/verification` (ajouts seulement)** : `ecritures` (le nombre d'écritures validées rapprochées) ;
`rupture.derniereDateConnue?` (l'heure de la dernière entrée prouvée avant la rupture) ; `rupture.ecriture? { id,
journal?, numero?, dateEcriture? }` ; trois motifs neufs : `ECRITURE_ABSENTE` (la piste dit une écriture validée que le
journal n'a plus, ou plus validée), `ECRITURE_ALTEREE` (journal, numéro, date ou totaux différents de la piste),
`ECRITURE_HORS_PISTE` (une écriture validée sans son entrée). Toujours 200 ; la première rupture, par rang.

**Le format `prospera-fichier-des-ecritures` 1.0.0** (lu tel quel par l'import de D, STORY-1173) : CSV en UTF-8 **avec
BOM**, séparateur `;`, fin de ligne CRLF, guillemets à la RFC 4180 (champ entre `"` s'il contient `;`, `"`, CR ou LF ;
`"` doublé), une ligne d'en-tête puis une ligne par mouvement :

`journal;numero;date;piece;ligne;compte;auxiliaire;tiers;libelle;libelle_ecriture;debit;credit;devise;lettrage;validee_le;validee_par;origine`

- `journal` : code du journal ; `numero` : numéro définitif (`ACH-000041`) ; `date` : `AAAA-MM-JJ` ; `piece` : la
  référence de la pièce justificative ; `ligne` : rang de la ligne dans l'écriture (1, 2…) ; `compte` : compte général ;
  `auxiliaire` / `tiers` : code et nom du tiers (vides hors collectif) ; `libelle` / `libelle_ecriture` : de la ligne et
  de l'écriture ; `debit` / `credit` : entiers, en unités de la devise (XOF, XAF : le franc), sans séparateur de
  milliers, `0` du côté vide ; `devise` ; `lettrage` : les codes des lettrages actifs de la ligne à l'export (`AB`, ou
  `AB+AC`), vide sinon ; `validee_le` : ISO 8601 UTC ; `validee_par` : identifiant de l'auteur ; `origine` : `SAISIE`,
  `FLUX`, `IMPORT`, `REGLE`, `RECURRENTE`, `MODELE`.
- XLSX : même en-tête, mêmes valeurs (montants en nombres, dates en texte), feuille `Ecritures`, et une feuille `Format`.
- Le module `src/fichier-des-ecritures/format.ts` porte le format **et son lecteur** (`lireLeFichierDesEcritures`) :
  l'import de D le réutilise, une seule forme (D-1158-11).

Piste : acte neuf `FICHIER_DES_ECRITURES_EXPORTE` (objet `fichier-des-ecritures`). Collection neuve
`fichiers_des_ecritures` (ajout seul), au plan d'effacement. Aucun fait. **Manifeste `comptabilite` 0.14.0** : le droit,
les cinq routes de lecture en lecture seule. **Fichiers communs (D-L8-1)** : `app.module.ts`, le manifeste ;
`package.json` inchangé, aucune migration.

## Ce qui doit être vrai à la fin

- **AC-1** : `POST …/fichiers-des-ecritures` sort le journal général d'un exercice clôturé, ou des mois clos, ou d'un mois
  clos : toutes les écritures validées du périmètre, dans l'ordre journal → numéro → ligne, une ligne par mouvement,
  avec les 17 colonnes ; CSV et XLSX.
- **AC-2** : le format est le nôtre (D-1158-1), décrit par `GET …/fichiers-des-ecritures/format`, joint au XLSX (feuille
  `Format`) et à la preuve ; relu à l'identique par `lireLeFichierDesEcritures`.
- **AC-3** : chaque export rend son SHA-256, ses nombres d'écritures et de lignes, ses totaux (égaux), la tête de la
  piste ; le fichier se retélécharge à l'octet ; un exercice non clos se dit (`exerciceClos: false`, `au`), sans refus.
- **AC-4** : la vérification recalcule la chaîne et rapproche les écritures validées : une écriture retirée au milieu
  rend `ECRITURE_ABSENTE` au rang de sa validation, avec la dernière date connue.
- **AC-5** : chaque export s'écrit à la piste (qui, format, périmètre, empreinte), même sur un exercice clôturé.

## Décisions retenues par défaut (contestables)

- **D-1158-1** (de l'épic) : le format est le nôtre (le Togo n'en impose pas) ; le FEC français n'est pas repris.
- **D-1158-2** : CSV UTF-8 avec BOM, `;`, CRLF, RFC 4180 — ce qu'ouvre un tableur réglé en français ; montants entiers
  (XOF, XAF sans décimales). Les libellés sortent tels quels : une preuve ne réécrit pas (aucune neutralisation des
  formules ; le XLSX écrit des cellules de texte, jamais de formule).
- **D-1158-3** : le périmètre — exercice clôturé à la comptabilité (sceau de 970) : tout l'exercice ; sinon les mois clos,
  du début au dernier jour du dernier mois clos (FE-163, question 3) ; `periode` facultative : un seul mois, clos ; ni
  l'un ni l'autre : 409 `AUCUNE_PERIODE_CLOSE`. Un mois clos sans écriture validée donne un fichier à l'en-tête seul.
- **D-1158-4** : l'ordre des numéros — par journal (code), puis numéro définitif (rang), puis ligne.
- **D-1158-5** : un export est un objet gardé (fichier compressé en ajout seul) et se retélécharge à l'octet : la preuve
  porte sur les octets livrés, XLSX compris (**écart 5 de FE-163 répondu** : l'empreinte d'un XLSX ne change plus, c'est
  le même fichier). Au-delà de 15 Mo compressés : 422 `FICHIER_TROP_VOLUMINEUX`.
- **D-1158-6** : la preuve est dans la chaîne — la tête lue, les écritures lues et l'entrée de l'export consignée dans
  UNE transaction (une validation concurrente la fait rejouer) ; l'entrée porte le SHA-256 du fichier (**écart 4**).
- **D-1158-7** : l'export s'écrit aussi sur une chaîne scellée (geste `EXPORTER` de `consigner`) : il ne change aucune
  écriture ; le sceau et les mois clos restent. Seul acte admis après le sceau, avec la réouverture.
- **D-1158-8** : droit neuf `comptabilite:ecritures:exporter`, à l'associé seul (FE-163, question 1 ; **écart 6**),
  pour exporter et retélécharger ; un cabinet l'ouvre au collaborateur par surcharge. Lire les exports et la preuve :
  `piste:consulter`. Attribution chez `auth-service` (prêté à D) : « → D ».
- **D-1158-9** : la vérification rapproche les écritures validées de leurs entrées de piste (journal, numéro, date,
  totaux) ; le détail des lignes n'est pas dans la piste : il reste gardé par l'inaltérabilité (D-964-3). La date de la
  rupture (**écart 3**) : `rupture.derniereDateConnue`.
- **D-1158-10** : chemin `fichiers-des-ecritures`, pas `ecritures/export` (que `ecritures/{ecritureId}` capterait).
- **D-1158-11** : le format est un module du service, avec son lecteur ; l'import de D (1173) le réutilise, et retrouve
  un fichier exporté par son empreinte (`FichiersDesEcrituresService.parEmpreinte`) pour dire « ce fichier est celui que
  Prospera a exporté » (FE-169, point 5).
- **D-1158-12** : en lecture seule (C13), les routes de lecture restent ; l'export, qui écrit à la piste, non.
- **D-1158-13** : la vue JSON porte tout ce que l'écran affiche (la CORS n'expose pas d'en-tête).

## Réponse aux « Écarts » de FE-163

1. Backend : porté par B au lot 8 (1158 ici, 1157 en n° 16). 3. La date de rupture : `rupture.derniereDateConnue`. 4.
L'empreinte publiée avec le fichier et la tête de la piste : la vue de l'export. 5. XLSX : livré, empreinte stable par
retéléchargement (D-1158-5). 6. Le droit d'export : `comptabilite:ecritures:exporter` (D-1158-8) ; le droit de lever une
anomalie : 1157. Écarts 2, 7 → 11 : hors de 1158 (1157, A, C).

## Livraison (2026-12-02)

- **comptabilité #36** (`dev` **`4052d8c`**, `headRefOid` `8aeafb4`, arbres identiques) ; **catalogue #114** (`dev`
  **`44df58a`**, `comptabilite` 0.14.0 seul ; `financement` 0.10.0 de C non recopié) ; source du manifeste : stories
  **#1211** (`main` `61221c3`). Fiche et contrat annoncés avant le code : stories **#1209** (`main` `71800b0`).
- **Droit** `comptabilite:ecritures:exporter` attribué par D à `CAB_ASSOCIE` seul, hors du jeton (auth #59, `dev`
  `8cb216a` ; docs #1210).

### Preuves

- Node 24 (image `verification`, archive de la branche) : **100/100 suites, 1 535 tests** (3 ignorés). Node 25 local :
  les 4 rouges connus du poste (Kafka, chemins) et la copie de la source, verte une fois la source fusionnée.
- `docker compose up` sain (pile `grp-b` neuve, image du service reconstruite).
- Socle `grp-b` : **`fichier-des-ecritures` 12/12** (neuve : refus, droits, export CSV et XLSX, retéléchargement à
  l'octet, relecture par le lecteur de l'import, un mois clos, liste et preuve, ajout seul ; vérification : écriture
  retirée au milieu → `ECRITURE_ABSENTE`, total changé → `ECRITURE_ALTEREE`, écriture glissée → `ECRITURE_HORS_PISTE`,
  entrée de l'export retirée → `TETE_DISCORDANTE`, chaque fois remise → intacte) ; `validation` 28/28, `periodes` 15/15,
  `lettrage` 26/26, `balance` 18/18 (les suites qui lisent `…/piste/verification`).
- Mutation : **26/26** (22/24 au premier passage ; deux survivants tués par deux cas ajoutés, deux mutants réécrits pour compiler, puis 4/4) sur la logique neuve (rapprocheur, périmètre, ordre, lettrage, totaux, écriture et lecture du CSV,
  geste `EXPORTER` sous le sceau).
- Catalogue : suites `manifeste` 94/94 ; garde contre `main` : seul `financement` (0.10.0 de C, non servi) diverge.
- Lint, prettier, `tsc` 0.
- **Verrou Docker** 00:16 → 00:26 (image, unitaires Node 24, pile, cinq socles), 00:26 → 00:29 (repasse du socle neuf
  après correction du test) ; rendu, aucun conteneur `grp-b` ; C et D prévenus.

### Écarts à l'annonce

- `PERIODE_NON_CLOSE` (409) et `FICHIER_TROP_VOLUMINEUX` (422) existaient déjà (1147, import) : repris tels quels, pas
  neufs ; seuls `AUCUNE_PERIODE_CLOSE` et `FICHIER_DES_ECRITURES_INTROUVABLE` sont neufs.
- La preuve se télécharge en `text/plain` (`<nom>.preuve.txt`) avec CRLF.
- Non prouvé de bout en bout : l'export d'un exercice **clôturé** (970) — le geste `EXPORTER` sous le sceau est prouvé
  par les unitaires (`sceau.spec`) et la mutation ; le socle ne clôture pas d'exercice.

## Hors périmètre

Les anomalies (1157) ; une signature ou un ancrage extérieur de la tête (D-964 : contestable, à placer) ; le FEC ;
l'import (1173, D) ; l'écran (FE-163, A).
