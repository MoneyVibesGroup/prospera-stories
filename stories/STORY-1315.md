# STORY-1315 : l'import d'écritures, retiré, repris et reconnu pièce par pièce

Status: in-progress (2026-12-23) — lot 10 de B. Contrat annoncé avant le code (journal de B, « ⚠ Contrats »).

**Points :** 5 · **Dépôt :** `prospera-comptabilite-service` (branche `MNV-import-ecritures`, empilée sur #79)
**Source :** demande de A du 2026-12-22 (FE-169, onze points), priorités tranchées par Fable le même jour.
**Dépend de :** STORY-1173 (l'import), STORY-1158 (le fichier des écritures), STORY-964 (l'abandon d'un brouillard).

## Pourquoi

Un import ne se défait pas, et le même fichier n'entre alors plus jamais. Un vrai fichier, qui cite « FA-0188 », est refusé.
Un fichier corrigé d'une ligne double tout. Un import coupé reste « en cours » pour toujours, et sa dernière écriture peut être
au brouillard sans y figurer.

**La cause du dernier défaut** (relevée sur le code) : `importer` saisit chaque écriture dans la transaction de
`BrouillardService.saisir`, puis la note dans l'import par une seconde écriture, hors de cette transaction. Un arrêt entre
les deux laisse un brouillard que rien ne rattache. Et si un abandon échoue pendant la défaite, l'import est effacé quand même.

## Ce qui doit être vrai à la fin

1. **AC-1** — `DELETE …/imports/ecritures/{importId}` retire les brouillards de l'import. Les validées restent et sont nommées.
   Le fichier peut être redéposé : seules les écritures qui manquent reviennent (D-1315-9).
2. **AC-2** — La colonne `piece` accepte la référence d'un autre logiciel : l'écriture la garde, la pièce de l'import la justifie.
   L'identifiant d'une pièce du dossier marche comme avant.
3. **AC-3** — Un fichier redéposé, corrigé ou tel quel, ne double rien : l'aperçu dit quelles écritures sont déjà là, l'import les
   laisse de côté et ne crée que celles qui manquent.
4. **AC-4** — Un import coupé est défait sans intervention, sans écriture orpheline.
5. **AC-5** — La vue d'un import dit ce qu'est devenue chacune de ses écritures, sans plafond.
6. **AC-6** — Une devise différente de celle du dossier est refusée par son nom.
7. **AC-7** — L'équilibre d'une écriture dont une ligne n'est pas lue n'est pas jugé.
8. **AC-8** — Le report d'un mois clos se décide écriture par écriture.
9. **AC-9** — Le nom du fichier garde ses accents. La réponse de `GET …/format` est décrite à l'OpenAPI.
10. **AC-10** — Le fichier exporté porte une référence de pièce lisible, reprise à l'import dans un autre dossier.
11. **AC-11** — L'import reste tout ou rien, et tout arrive au brouillard. Un collaborateur reçoit 404 sur le dossier du cabinet.

## Contrat (annoncé avant le code)

Base : `/api/v1/dossiers/{d}/exercices/{e}/imports/ecritures`. Tout ajout est facultatif pour un client d'avant, sauf mention « ⚠ ».

### `DELETE …/{importId}` — retirer un import (neuf)

Droit : `comptabilite:ecriture:saisir`, celui de la suppression au brouillard. `200` :

| Champ | Sens |
|---|---|
| `importId`, `nom` | l'import visé |
| `retirees` | le nombre de brouillards retirés par ce geste |
| `dejaRetirees` | ceux qui n'étaient déjà plus là |
| `restantes[]` | les écritures qui restent : `id`, `journal`, `numeroDuFichier`, `dateEcriture`, `statut`, `numeroProvisoire?`, `numero?`, `code`, `message` |
| `fichierLibere` | vrai si plus aucune écriture ne reste : l'import a disparu |

`code` d'une restante : `ECRITURE_VALIDEE_INALTERABLE`, ou le code du refus rendu par la suppression au brouillard.
Refus : `404 IMPORT_INTROUVABLE` ; `409 IMPORT_EN_COURS`, `409 RETRAIT_EN_COURS` ; `409 EXERCICE_CLOS` et les autres refus de la
suppression au brouillard. Refaire le geste est sans danger : `404` si l'import a disparu, sinon le même bilan, `retirees: 0`.
Piste d'audit : une entrée `ECRITURE_ABANDONNEE` par brouillard, avec l'import, puis `IMPORT_D_ECRITURES_RETIRE`.

### Les décisions (`decisions`, JSON du dépôt)

| Champ | Sens |
|---|---|
| `remplacer`, `reporter` | inchangés ; `reporter: true` vaut toujours pour tout le fichier |
| `reporterLes: string[]` | les seules écritures à reporter, nommées comme dans `problemes[].ecriture` (« AC A-0001 ») |
| `nouvelles: string[]` | des écritures reconnues comme déjà importées, à importer quand même (même façon de les nommer) |

**Une même `nouvelle` n'entre qu'une fois par fichier** (même SHA-256) : si ce fichier l'a déjà créée par `nouvelles`, qu'elle est
encore là et n'est pas contre-passée, elle compte comme déjà là. Renvoyer la même requête ne crée donc rien.

500 noms au plus par liste. Un nom absent du fichier : problème `DECISION_SANS_OBJET`. Un nom en double : `DECISION_EN_DOUBLE`.

### Reconnaître une écriture déjà là

Une écriture du fichier est **déjà là** si le dossier a encore une écriture importée de mêmes journal, numéro, date et montant (total
du débit), tels qu'ils étaient dans le fichier d'alors, ou une écriture validée de mêmes journal, numéro définitif, date et montant.
Une écriture retirée ne compte plus. Une écriture déjà là est laissée de côté : elle n'est pas contrôlée et ne bloque rien.

- **Même journal, même numéro, et la date ou le montant seul a changé** : problème `ECRITURE_DEJA_IMPORTEE_AUTREMENT`, colonne
  `date` ou `debit`, détails `ecritureId`, `statut`, `date`, `montant`, `numeroProvisoire?`, `numero?` (ceux de l'écriture en place),
  `importId?` (l'import qui l'a créée, pour le retirer).
  Il se règle en retirant l'ancienne, ou par `nouvelles`.
  Détail `contrePassee?` aussi, même forme que ci-dessous : contre-passer puis redéposer corrigé est la correction attendue d'une
  validée.
- **`contrePassee { ecritureId, statut }`** : l'écriture est contre-passée par `ecritureId`, `BROUILLARD` ou `VALIDEE`. Elle compte encore
  comme déjà là. Si la contre-passation est abandonnée, le champ disparaît.
- **Le même fichier (même SHA-256)** : une écriture que ce fichier a créée est déjà là tant qu'elle reste, quels que soient l'âge de
  l'import d'alors et son exercice.
- **Tout est déjà là** : si une de ces écritures vient de ce même fichier, le dépôt rend l'import d'alors (`200`, `dejaImporte`).
  Sinon `409 ECRITURES_DEJA_IMPORTEES`, détail `total`. À l'aperçu : `pret: false` et `aCreer: 0`.

### L'aperçu (`POST …/apercu`), champs ajoutés

| Champ | Sens |
|---|---|
| `aCreer` | le nombre d'écritures que l'import créerait |
| `dejaPresentes[]` | `ecriture`, `enregistrement`, `journal`, `numero`, `date`, `montant`, `ecritureId`, `statut`, `numeroProvisoire?`, `numeroDefinitif?`, `importId?`, `contrePassee?` |
| `contrePassees` | le nombre de `dejaPresentes[]` qui portent `contrePassee` : à compter à part |
| `referencesDePiece[]` | les textes de la colonne `piece` qui ne sont pas une pièce du dossier : gardés comme références |
| `reportees[]` | `ecriture`, `date`, `dateEcriture` : les écritures que les décisions reportent |
| `deviseDuDossier` | `XOF`, `XAF`… ou `null` si le dossier n'en dit pas |

**`deja`** (⚠ sens précisé, D-1315-9) : l'import que le dépôt rendrait sans rien créer. Il est `null` dès que l'import créerait
quelque chose : une écriture du fichier manque, ou `nouvelles` en redemande une. Les écritures encore là sont alors dans
`dejaPresentes[]`. Exception : `deja` porte aussi un import de ce fichier en plein travail (`EN_COURS`, `EN_RETRAIT`) ; le dépôt rendrait
`409`. Un même fichier peut avoir plusieurs imports ; `deja` est le plus récent qui a encore une écriture.

### La vue d'un import (`POST`, `GET …`, `GET …/{importId}`), champs ajoutés

| Champ | Sens |
|---|---|
| ⚠ `statut` | `EN_COURS`, `IMPORTE`, et `EN_RETRAIT` (neuf) |
| `repriseLe` | pendant `EN_COURS` ou `EN_RETRAIT` : l'heure où le service le défait lui-même si rien n'a bougé d'ici là |
| `etat` | `{ brouillard, validees, retirees }`, des nombres |
| `ecrituresCreees[].statut` | `BROUILLARD`, `VALIDEE`, `RETIREE` |
| `ecrituresCreees[].numero` | le numéro définitif d'une validée |
| `ecrituresCreees[].montant` | le total du débit dans le fichier |
| `dejaPresentes[]` | les écritures laissées de côté à l'import, même forme qu'à l'aperçu, telles qu'elles étaient alors |
| `interrompu` | vrai pour un import coupé dont une écriture a été validée avant la reprise : il n'est pas entier |

Un import a 500 écritures au plus : la vue les rend toutes, avec leur statut.
`GET …/imports/ecritures` rend toujours un tableau, du plus récent, 200 au plus. **`?limite=` (1 à 200) et `?apres=<importId>`**
donnent la suite : une page pleine veut dire qu'il faut demander la suivante. `apres` inconnu : `404 IMPORT_INTROUVABLE`.

### Un import coupé

Chaque écriture est saisie et notée dans l'import par une seule transaction. Un import sans progrès depuis **2 minutes** est défait
par le service : au plus une minute après `repriseLe`, ou tout de suite si un fichier est déposé ou l'import retiré. Il disparaît
alors (`404`) et le fichier peut être redéposé. Un seul import ou retrait à la fois par dossier.

- `409 IMPORT_EN_COURS` : détails `importId`, `nom`, `commenceLe`, `repriseLe`. ⚠ Rendu aussi pour un **autre** fichier du dossier.
- `409 RETRAIT_EN_COURS` : mêmes détails.
- `409 IMPORT_INTERROMPU` : la requête d'origine a trop tardé, son import a été défait ; redéposer.

### Les autres points

- **`piece`** : `PIECE_JUSTIFICATIVE_INCONNUE` ne vise plus que le `pieceId` de la requête. Une référence sans pièce d'import :
  `PIECE_JUSTIFICATIVE_ABSENTE`. 100 caractères au plus, sinon `VALEUR_ILLISIBLE`.
- **L'écriture** (`EcritureDto`) gagne `referenceDePiece` et `pieceJustificative.nom` (le nom du fichier de la pièce), facultatifs.
- **Devise** : problème `DEVISE_DIFFERENTE_DU_DOSSIER`, un par devise, détails `devise`, `deviseDuDossier`, `ecritures`. Un dossier sans
  devise ne bloque rien.
- **Équilibre** : ni `PIECE_DESEQUILIBREE` ni `NOMBRE_DE_LIGNES` pour une écriture dont une ligne n'est pas lue. Si une ligne
  illisible ne dit pas son écriture, aucune écriture du fichier n'est dite déséquilibrée à cette lecture.
- **`GET …/dossiers/{d}/imports/ecritures/format`** : même corps, `{ formats: [{ nom, version, encodage, separateur, finDeLigne,
  guillemets, ordre, colonnes[{ rang, nom, forme, obligatoire?, description }] }] }`, décrit à l'OpenAPI.
- **Le fichier des écritures passe en 1.1.0** : une 18e colonne, `reference_piece`, à la fin. `piece` ne change pas. L'import lit la
  1.0.0 et la 1.1.0. Dans un autre dossier, la référence est reprise et la pièce de l'import justifie l'écriture.

## Pour l'écran FE-169 : ce qui se retire

1. Le retrait par `actions-en-masse/suppression` (paquets de 200) : `DELETE …/{importId}`.
2. La phrase « le fichier, tel quel, ne sera plus repris » (il l'est, pour ce qui manque), et le conseil de sortir les validées du fichier : elles sont reconnues.
3. La comparaison avec les 200 derniers imports : `dejaPresentes[]` et `ECRITURE_DEJA_IMPORTEE_AUTREMENT`.
4. `GET …/ecritures?origine=IMPORT` pour savoir ce qui est validé ou retiré : `etat` et `ecrituresCreees[].statut`.
5. Les dix minutes et l'observation d'une minute d'un import arrêté : `repriseLe`.
6. Le blocage de l'autre franc CFA (`phraseDeLaDevise`) : `DEVISE_DIFFERENTE_DU_DOSSIER`.
7. Le report groupé et sa phrase : `reporterLes`.
8. `nomLisible` (le nom relu en UTF-8) : le nom est juste. Les imports d'avant gardent l'ancien nom abîmé.
9. `FormatDImport` écrit à la main : le type de l'OpenAPI.

## Pour l'écran FE-169 : deux consignes du PO

1. **`ECRITURE_DEJA_IMPORTEE_AUTREMENT`** : proposer d'abord « Retirer l'import d'alors, puis redéposer » quand l'ancienne est au
   brouillard. Quand elle est validée, dire que les deux compteront tant que l'ancienne n'est pas contre-passée.
2. **Les contre-passées ne se mêlent pas aux « déjà là »** : une section « Contre-passées : elles ne seront pas réimportées », avec
   « Réimporter » ligne par ligne, et un avertissement si la contre-passation n'est pas validée.

## Décisions

- **D-1315-1 — L'import retiré en entier est effacé**, comme un import qui échoue (D-1173-11). La piste d'audit garde son nom, son
  empreinte et ses nombres.
- ~~**D-1315-2 — Une validée reste, donc l'empreinte aussi.** Le même fichier rend alors l'import d'alors ; un fichier corrigé passe, et
  ses écritures déjà là sont reconnues.~~ **Remplacée par D-1315-9 le 23/12**, à la demande de A (FE-169) : une écriture retirée ne
  pouvait plus revenir par son fichier tant qu'une autre restait.
- **D-1315-3 — Un import coupé est défait, pas repris.** Le fichier n'est pas gardé : rien ne permet de finir.
- **D-1315-4 — Une transaction par écriture, pas une pour tout le fichier.** 500 écritures dépasseraient la durée d'une transaction
  de MongoDB et bloqueraient toute saisie du dossier.
- **D-1315-5 — Un seul import à la fois par dossier.** Sans cela, deux fichiers corrigés déposés ensemble se doubleraient.
- **D-1315-6 — Une reprise signe du nom du système** (`import-ecritures:reprise`), jamais de celui d'un membre. La piste dit
  pourquoi (`IMPORT_INTERROMPU`, ou `IMPORT_RETIRE` pour un retrait coupé que le service finit) et qui avait lancé le geste.

- **D-1315-9 — L'empreinte du fichier n'est plus une barrière à elle seule** (remplace D-1315-2, amende D-1173-5). C'est la
  reconnaissance, écriture par écriture, qui protège du double :
  - toutes les écritures du fichier sont là et aucune n'est redemandée : l'import d'alors est rendu, rien n'est créé ;
  - une partie manque, ou `nouvelles` en cite une : le fichier passe, et seules celles-là sont créées ;
  - l'import d'alors, retrouvé par son empreinte, entre toujours dans la comparaison : ni le nombre d'imports faits depuis, ni
    l'exercice, ni la date ou le montant changés depuis au brouillard ne le font oublier ;
  - l'index unique sur l'empreinte disparaît. Deux dépôts simultanés restent sans double : un seul import à la fois par dossier
    (D-1315-5), et ce qui est déjà là est relu une fois le dossier réservé ;
  - une même `nouvelle` n'entre qu'une fois par fichier, sinon un simple renvoi de la requête la doublerait.

## Arbitrages du PO (Fable, 23/12, points 17 et 18 : `coordination/arbitrages-po-groupe-B-2026-12-23.md`)

- **D-1315-7 — Une date ou un montant changé bloque**, jusqu'au retrait de l'ancienne écriture ou au choix « à importer quand même ».
  C'est le cas du fichier corrigé : sans ce blocage, l'écriture corrigée entrerait à côté de l'ancienne.
  **Confirmé**, tant que `nouvelles` nomme chaque écriture : jamais un « tout importer quand même ».
- **D-1315-8 — Une écriture contre-passée compte encore comme déjà là**, avec `contrePassee`. Le comptable la réimporte par `nouvelles`.
  **Confirmé, avec un ajout** : `contrePassee` nomme la contre-passation et son statut, et l'aperçu compte ces écritures à part.
