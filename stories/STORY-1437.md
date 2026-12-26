# STORY-1437 : corriger les dates d'un exercice, puis refuser ceux qui se chevauchent

Status: proposed — fiche écrite le 2026-12-26 par C, relue par A, choix et textes arbitrés le même jour. ⛔ **À livrer avant le premier client : aujourd'hui, une date fausse à l'ouverture ne se corrige pas.**

**Nature :** manque trouvé en écrivant STORY-1436. **Complexité :** grande (plusieurs services lisent ces dates).
**Dépôts :** `dossier-service`, les services qui gardent les exercices (`balance-service`, `bilan-service`, `document-service`, `prospera-comptabilite-service`, `prospera-fiscal-service`… liste à établir), `prospera-frontend-expert-comptable`.

---

## L'état réel (lu dans le code le 26/12/2026)

- `dossier-service` sait lister, ouvrir, clore et rouvrir un exercice. Aucune route ne change ses dates ni ne le supprime.
- Deux situations courantes restent donc sans issue :
  - une faute de frappe à l'ouverture ;
  - une société qui avance sa date de clôture en cours d'année : l'exercice ouvert va jusqu'au 31/12, et doit finir le 30/06.
- Le seul chemin est de clore l'exercice faux et d'en ouvrir un autre, qui le CHEVAUCHE. Le service l'accepte. Le dossier garde alors deux exercices sur la même période, et une écriture datée peut appartenir aux deux.
- Refuser les chevauchements seul enfermerait le cabinet : il faut d'abord pouvoir corriger les dates.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Les dates d'un exercice OUVERT se corrigent, avec un motif écrit ; qui, quand, avant et après restent au journal du dossier. Un exercice clos se rouvre d'abord ; un exercice repris, qui ne se rouvre jamais, se corrige clos, par l'administrateur |
| AC-2 | Refusé, avec la vraie raison et le geste suivant, si un document s'appuie sur ces dates : liasse figée, mois comptable clôturé hors des nouvelles dates. Une liasse ou une déclaration DÉPOSÉE ne se rouvre pas : les dates ne se corrigent plus, et la phrase renvoie à l'exercice suivant. Une balance validée ne bloque pas : voir AC-12 |
| AC-3 | Le nom de l'exercice suit ses nouvelles dates (STORY-1436), partout où il sert de clé |
| AC-4 | `dossier-service` demande l'accord de chaque service concerné AVANT d'écrire ; l'accord tient jusqu'à la correction (le service ne fige rien sur cet exercice entre-temps). Un service muet vaut un refus passager : rien n'est changé nulle part, aucun passage en force |
| AC-5 | Chaque copie de l'exercice prend les nouvelles dates, même si les messages arrivent dans le désordre (STORY-1432). Dates limites des déclarations, paquet fiscal choisi par l'exercice, amortissements au prorata : recalculés, ou marqués « à revoir » s'ils ont déjà servi |
| AC-6 | Des saisies ou des pièces datées avant le nouveau début : refus, avec leur nombre et la première date. Datées après la nouvelle fin : refus par défaut, et l'administrateur seul peut choisir « Les garder pour l'exercice suivant ». Elles ne sont ni supprimées ni modifiées, restent comptées à l'écran, et entrent dans l'exercice ouvert ensuite sur leurs dates |
| AC-7 | Deux corrections en même temps : une seule passe, l'autre relit |
| AC-8 | Un exercice qui empiète sur un autre du même dossier est refusé, à l'ouverture comme à la correction, même si deux demandes arrivent ensemble ; la phrase nomme l'autre exercice et ses dates. Un trou entre deux exercices reste permis |
| AC-9 | Droits : tout membre affecté au dossier pour la correction simple d'un exercice ouvert ; l'administrateur seul pour AC-6 (« exercice suivant »), pour l'exercice repris et pour la réouverture |
| AC-10 | L'écran travaille en deux temps : dates et motif, puis « Ce qui va changer », calculé par le serveur sans rien écrire, avec TOUS les refus d'un coup. La confirmation revérifie tout |
| AC-11 | Un exercice ouvert par erreur et resté vide se supprime : même contrôle « rien ne s'appuie dessus », sans motif, tracé au journal. Livré en dernier ; c'est le morceau qui glisse si la story déborde |
| AC-12 | La balance validée reste dans l'historique, sur ses anciennes dates, et une nouvelle est à valider. Dès la correction, plus aucun lecteur ne la choisit : nouvelle liasse, à-nouveaux de l'exercice suivant, fiscal, colonne N-1. Partout, les dates de la balance se comparent à celles de l'exercice ; un essai par lecteur |
| AC-13 | Une liasse en brouillon montée sur cette balance passe « à revoir ». `bilan-service` refuse de la figer tant qu'elle n'est pas sur une balance validée aux nouvelles dates. Jamais figée : elle se supprime puis se refait. Déjà figée une fois, puis rouverte : elle reprend la nouvelle balance, geste livré par la story « une liasse rouverte reprend la balance corrigée » (fiche de C du 26/12), qui passe AVANT celle-ci |
| AC-14 | Tant qu'aucune balance n'est validée sur les nouvelles dates, un rappel reste sur l'écran des exercices et sur celui des balances |

## Lu dans le code après l'arbitrage (26/12/2026)

- **La validation d'une balance ne s'annule pas, et c'est voulu** (NFR-A04, `already-validated-balance.exception.ts`) : une correction passe par une nouvelle version. Dans `balance.repository.ts`, `trouverDerniereValidee` compare déjà les dates exactes : l'ancienne n'y sort plus. `trouverReference` (balance de référence à une date) retient toute balance dont les dates contiennent le jour : sans AC-12, l'ancienne serait encore reprise. Les autres lecteurs, dans chaque service, restent à lister.
- **La comptabilité rattache ses écritures par `exerciceId`**, pas par la date : « garder pour l'exercice suivant » demande donc un vrai déplacement dans ce service. C'est le gros du travail de AC-6.
- La route de réouverture d'un mois comptable existe (`POST :periode/reouverture`), celle d'une liasse figée aussi, avec son écran. Restent à vérifier à l'écran : rouvrir un mois, corriger la date d'une saisie ou d'une pièce, désarchiver un dossier.

## Balance validée : tranché le 26/12/2026 par A et C

La balance validée reste dans l'historique, on en demande une nouvelle (AC-12 et AC-13). Pas d'annulation de validation.

## En attente de l'utilisateur

- **Un seul exercice ouvert par dossier (Q8, déjà tranchée).** Après la correction au 30/06, le cabinet doit clore le premier semestre avant de saisir la suite, et un exercice clos n'accepte plus ni écriture ni figement de liasse. Même gêne à chaque début d'année. Hors de cette story, remontée à l'utilisateur.

## Ordre

Après la fusion des chaînes de balance, de bilan et de fiscal, après STORY-1432, STORY-1436 et la reprise d'une balance corrigée dans une liasse rouverte. AC-1 à AC-7 avant AC-8 : jamais le refus des chevauchements sans la correction. AC-11 en dernier.

---

## Textes de l'écran (arbitrés)

Entre accolades : ce que l'écran remplace. Les dates s'écrivent en toutes lettres, comme ailleurs.

### Bouton, sur la ligne de l'exercice

- **Corriger les dates**
- Exercice clos, pour un administrateur, à la place du bouton : « Exercice clos. Rouvrez-le pour corriger ses dates. »
- Exercice clos, pour un autre membre : « Exercice clos. Un administrateur du cabinet peut le rouvrir pour corriger ses dates. »

### Fenêtre, temps 1

- Titre : **Corriger les dates de l'exercice {nom}**
- Corps : « Dates actuelles : {début} → {fin}. Indiquez les bonnes dates. Vous verrez ce qui change avant de confirmer. »
- Champs : **Début de l'exercice** · **Fin de l'exercice**
- Champ du motif
  - Libellé : **Motif de la correction**
  - Aide : « Une phrase suffit. Elle reste au journal du dossier. »
  - Exemple dans le champ : « La société clôture désormais au 30 juin. »
  - Champ vide : « Écrivez le motif pour continuer. »
  - Compteur : « {n} / 500 »
- Boutons : **Voir ce qui change** · **Annuler**
- Dates inchangées : « Ces dates sont déjà celles de l'exercice. Changez le début ou la fin. »

### Fenêtre, temps 2 (confirmation)

- Titre : **Ce qui va changer**
- Lignes :
  - « Dates : {début} → {fin} devient {nouveau début} → {nouvelle fin}. »
  - « Durée : {n} jours devient {m} jours. »
  - « Nom : l'exercice {nom} devient l'exercice {nouveau nom}. »
  - « {n} dates limites de déclaration seront recalculées. »
  - « Les règles fiscales appliquées seront celles de {année}. »
  - « Les amortissements au prorata seront recalculés. »
  - « {n} éléments déjà utilisés seront marqués “à revoir” : {liste courte}. »
  - « La balance validée de cet exercice reste dans l'historique, sur ses anciennes dates. Elle ne servira plus à aucun calcul. Il faudra valider une nouvelle balance, sur les nouvelles dates. »
  - Plusieurs balances validées : « Les {n} balances validées de cet exercice restent dans l'historique, sur leurs anciennes dates. Elles ne serviront plus à aucun calcul. Il faudra valider une nouvelle balance, sur les nouvelles dates. »
  - « La liasse en brouillon passe “à revoir” : elle est préparée sur l'ancienne balance. Elle ne pourra pas être figée telle quelle. »
  - Si rien d'autre ne change : « Rien d'autre ne change. »
- Bloc des saisies après la nouvelle fin (administrateur) :
  - « {n} saisies et {p} pièces sont datées après le {nouvelle fin}, du {première date} au {dernière date}. »
  - Case à cocher : **Les garder pour l'exercice suivant**
  - Sous la case : « Elles sortent de l'exercice {nouveau nom}. Elles ne sont ni supprimées ni modifiées. Ensuite, clôturez cet exercice, puis ouvrez celui qui commence le {lendemain de la nouvelle fin}. Elles y entreront toutes seules. »
  - Case non cochée, le bouton de confirmation reste éteint : « Cochez la case pour continuer, ou choisissez une fin au plus tôt le {dernière date}. »
- Phrase au-dessus des boutons : « Votre motif sera inscrit au journal du dossier, avec votre nom et la date. »
- Boutons : **Corriger les dates** · **Modifier** · **Annuler**

### Réussite

- Cas simple : « Les dates sont corrigées. L'exercice s'appelle maintenant {nouveau nom}. Les autres écrans se mettent à jour dans quelques instants. »
- Avec saisies gardées : « Les dates sont corrigées. {n} saisies et {p} pièces attendent l'exercice suivant. Clôturez l'exercice {nouveau nom}, puis ouvrez celui qui commence le {date}. »
- Bandeau qui reste sur l'écran des exercices tant qu'il y a des saisies en attente : « {n} saisies et {p} pièces, du {première date} au {dernière date}, attendent un exercice. Ouvrez l'exercice qui couvre ces dates. »
- À l'ouverture de l'exercice qui les couvre : « {n} saisies et {p} pièces en attente sont entrées dans cet exercice. »

### Quand une balance est à refaire

- Réussite, cas simple : « Les dates sont corrigées. L'exercice s'appelle maintenant {nouveau nom}. Une nouvelle balance est à valider sur ces dates : l'ancienne ne sert plus aux calculs. Les autres écrans se mettent à jour dans quelques instants. »
  - Avec une liasse en brouillon, ajouter après « …aux calculs. » : « La liasse en brouillon est “à revoir”. »
- Réussite, avec saisies gardées : « Les dates sont corrigées. {n} saisies et {p} pièces attendent l'exercice suivant. Validez d'abord la nouvelle balance et figez la liasse de l'exercice {nouveau nom}. Clôturez-le ensuite, puis ouvrez celui qui commence le {date}. »
- Sous la case « Les garder pour l'exercice suivant », le même ordre : valider la balance, figer la liasse, puis clôturer.
- Rappel qui reste : « L'exercice {nom} n'a pas de balance validée sur ses dates actuelles. Validez-en une : l'ancienne reste dans l'historique et ne sert plus aux calculs. »
- Dans l'historique, sur l'ancienne balance : « Validée sur les anciennes dates de l'exercice ({début} → {fin}). Ne sert plus aux calculs. »

### Refus au moment de figer la liasse

- Titre : **Cette liasse est préparée sur une balance aux anciennes dates**
- Raison : « Les dates de l'exercice ont été corrigées le {date}. La balance de cette liasse est restée sur les anciennes dates. La liasse n'a pas été figée. »

| État | Geste suivant |
|---|---|
| Aucune balance validée sur les nouvelles dates | « Validez d'abord une balance sur les nouvelles dates ({début} → {fin}). » |
| Balance validée, liasse jamais figée, administrateur du cabinet | « Une balance est validée sur les nouvelles dates. Supprimez ce brouillon, puis préparez la liasse sur cette balance, dans l'onglet « Validation ». » |
| Balance validée, liasse jamais figée, autre personne | « Une balance est validée sur les nouvelles dates. Demandez à l'administrateur du cabinet de supprimer ce brouillon, puis préparez la liasse sur cette balance. » |
| Balance validée, liasse déjà figée une fois | « Une balance est validée sur les nouvelles dates. Reprenez-la dans cette liasse, puis figez. » |

### Suppression d'un exercice vide

- Bouton (montré seulement si l'exercice est ouvert et vide) : **Supprimer cet exercice**
- Titre : **Supprimer l'exercice {nom} ?**
- Corps : « Cet exercice est vide : aucune saisie, aucune pièce, aucun document. Il disparaîtra de la liste. Le journal du dossier gardera la trace de son ouverture et de sa suppression. »
- Boutons : **Supprimer l'exercice** · **Annuler**
- Réussite : « L'exercice {nom} est supprimé. Vous pouvez ouvrir un exercice sur les bonnes dates. »
- Refus, exercice non vide : « Cet exercice n'est plus vide : il contient {ce qui a été trouvé, avec le nombre}. Il ne peut pas être supprimé. Corrigez ses dates, ou clôturez-le. »

---

## Refus (textes arbitrés)

Chacun s'affiche dans la fenêtre, rien n'est changé, et la dernière phrase dit le geste suivant.

| Refus | Texte |
|---|---|
| Liasse figée | « La liasse de cet exercice est figée sur les dates actuelles. Rouvrez la liasse, puis corrigez les dates. » |
| Liasse déposée | « La liasse de cet exercice est déposée. Ses dates ne se corrigent plus. Si la société change sa date de clôture, donnez les nouvelles dates à l'exercice suivant. » |
| Déclaration déposée | « {n} déclarations de cet exercice sont déposées. La première : {nom de la déclaration}, {période}. Ses dates ne se corrigent plus. Si la société change sa date de clôture, donnez les nouvelles dates à l'exercice suivant. » |
| Mois clôturé, un seul | « Le mois de {mois année} est clôturé et sort des nouvelles dates. Rouvrez ce mois, puis recommencez. » |
| Mois clôturés, plusieurs | « {n} mois clôturés sortent des nouvelles dates, de {premier mois} à {dernier mois}. Rouvrez ces mois, puis recommencez. » |
| Saisies avant le nouveau début | « {n} saisies et {p} pièces sont datées avant le {nouveau début}. La première est du {première date}. Corrigez leur date, ou choisissez un début au plus tard le {première date}. » |
| Saisies après la nouvelle fin, membre non administrateur | « {n} saisies et {p} pièces sont datées après le {nouvelle fin}. La première est du {première date}. Un administrateur du cabinet peut les garder pour l'exercice suivant : demandez-lui de faire cette correction. » |
| Chevauchement, à la correction | « Ces dates empiètent sur l'exercice {nom de l'autre} ({son début} → {sa fin}). Choisissez des dates qui ne le touchent pas, ou corrigez d'abord les dates de cet autre exercice. » |
| Chevauchement, à l'ouverture | « Ces dates empiètent sur l'exercice {nom de l'autre} ({son début} → {sa fin}). Choisissez un début après le {sa fin}, ou corrigez d'abord les dates de cet autre exercice. » |
| Service muet | « La vérification n'a pas pu aller jusqu'au bout. Rien n'a été changé. Réessayez dans quelques minutes. » |
| Quelqu'un d'autre a changé l'exercice | « Quelqu'un a modifié cet exercice pendant votre correction. Rien n'a été changé. Rechargez la page, puis recommencez. » |
| L'aperçu a vieilli | « La situation a changé depuis l'aperçu. Rien n'a été changé. Relisez ce qui va changer, puis confirmez. » (l'aperçu se recharge) |
| Droit manquant | « Cette correction est réservée aux administrateurs du cabinet. Demandez à l'un d'eux de la faire. » |
| Exercice clos | « Cet exercice est clos. Rouvrez-le, puis corrigez ses dates. » |
| Fin avant le début | « La fin ne peut pas précéder le début. Corrigez l'une des deux dates. » |
| Dossier archivé | « Ce dossier est archivé. Ses exercices restent consultables, mais leurs dates ne se corrigent plus. Désarchivez le dossier pour les corriger. » |

Si plusieurs refus tombent ensemble, l'aperçu les montre tous, sous le titre : **Cette correction n'est pas possible pour le moment** et la phrase « Voici ce qui la bloque, et quoi faire pour chaque point. »
