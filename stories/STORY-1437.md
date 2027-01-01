# STORY-1437 : corriger les dates d'un exercice, puis refuser ceux qui se chevauchent

Status: code — partie serveur, poste 2, 2027-01-01 : les six services sont codés, PR non fusionnées (dossier repris par C, balance #246, bilan #278, fiscal #149, comptabilité #104, document #77, manifestes #2291). Restent l'intégration, l'écran (A), puis AC-8 et AC-11 dans une PR à part. Fiche écrite le 2026-12-26 par C, relue par A. ⛔ **À livrer avant le premier client : aujourd'hui, une date fausse à l'ouverture ne se corrige pas.**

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
| AC-2 | Refusé, avec la vraie raison et le geste suivant, si un document s'appuie sur ces dates : liasse figée, mois comptable clôturé hors des nouvelles dates. Une liasse ou une déclaration ANNUELLE DÉPOSÉE ne se rouvre pas : les dates ne se corrigent plus, et la phrase renvoie à l'exercice suivant. Une déclaration mensuelle ou trimestrielle déposée ne bloque que si sa période sort des nouvelles dates (K-10). Une balance validée ne bloque pas : voir AC-12 |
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
| AC-13 | Une liasse en brouillon montée sur cette balance passe « à revoir ». `bilan-service` refuse de la figer tant qu'elle n'est pas sur une balance validée aux nouvelles dates. En brouillon, jamais figée ou rouverte : elle reprend la nouvelle balance, geste livré par STORY-1438, qui passe AVANT celle-ci |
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
| Balance validée sur les nouvelles dates (tout le monde, liasse jamais figée ou rouverte) | « Une balance est validée sur les nouvelles dates. Choisissez-la dans « Balance source », puis reprenez-la dans cette liasse. » |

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
| Déclaration annuelle déposée (les autres : K-10) | « {n} déclarations de cet exercice sont déposées. La première : {nom de la déclaration}, {période}. Ses dates ne se corrigent plus. Si la société change sa date de clôture, donnez les nouvelles dates à l'exercice suivant. » |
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

---

## Contrat commun (poste 2, 2026-12-31, avant le code)

Partie serveur seule. Lu dans les branches les plus avancées de chaque dépôt.

### Qui lit les dates d'un exercice

| Service | Ce qu'il garde | Ce qu'il devra faire |
|---|---|---|
| `dossier-service` | l'exercice lui-même ; l'état des balances et des liasses et la décision d'axes, rangés par nom ou par date de début | orchestrer ; faire suivre les deux (D-1437-6, D-1437-7) |
| `balance-service` | une copie de l'exercice ; balances, cahiers, retraitements et suivis fiscaux rangés par dates ou par année | refuser ou garder les lignes hors dates (AC-6), ne plus choisir l'ancienne balance (AC-12) |
| `bilan-service` | une copie ; liasses, budget, hypothèses et consolidation rangés par nom | refuser si figée ou déposée (AC-2), suivre le nouveau nom, brouillon « à revoir » (AC-13) |
| `prospera-comptabilite-service` | aucune copie, il relit le dossier à chaque geste ; écritures, mois clos, tenue par `exerciceId` | refuser les mois clos hors dates, compter et garder les écritures (AC-6) |
| `prospera-fiscal-service` | une copie ; échéances, dépôts, paquet choisi par l'année | refuser si une déclaration est déposée, recalculer les échéances |
| `document-service` | aucune copie de l'exercice | compter les pièces hors dates (AC-6) |
| assurance, microfinance | une copie | s'abonner au nouveau fait ; à faire par leur groupe |

### L'accord, demandé à chaque service

Routes de service, jamais ouvertes à un membre : `Authorization: Bearer <jeton>`, reconnu par `JETONS_DE_SERVICE=dossier-service:<jeton>`
(patron de STORY-1213). `dossier-service` a déjà jugé la portée du dossier et le droit du membre.

| Route, sous `/api/v1` | Rôle |
|---|---|
| `POST /service/exercices/{exerciceId}/dates/examen` | dit les refus et les effets, n'écrit rien |
| `PUT /service/exercices/{exerciceId}/dates/accords/{accordId}` | le même examen ; sans refus, plus rien ne se fige ni ne se saisit sur cet exercice. Rejouable avec le même `accordId` |
| `DELETE /service/exercices/{exerciceId}/dates/accords/{accordId}` | la correction n'a pas eu lieu : l'accord tombe. `204`, même s'il n'existe plus |

Corps des deux premières : `{ orgId, dossierId, version, avant, apres, garderPourLeSuivant }`, où `avant` et `apres` sont `{ libelle, debut, fin }`,
dates `AAAA-MM-JJ`. Réponse `200` : `{ refus[], effets[], dureeSecondes }` (`dureeSecondes` pour l'accord seulement, 60 au moins). Avec un refus, aucun accord
n'est posé. Un service qui ne tient rien sur cet exercice répond deux listes vides.

| `refus[].code` | Champs |
|---|---|
| `LIASSE_FIGEE`, `LIASSE_DEPOSEE` | aucun |
| `DECLARATION_DEPOSEE` | `nombre`, `premiere { nom, periode }` |
| `MOIS_CLOTURES` | `nombre`, `premier`, `dernier` (`AAAA-MM`) |
| `SAISIES_AVANT_LE_DEBUT`, `SAISIES_APRES_LA_FIN` | `saisies`, `pieces`, `premiereDate`, `derniereDate` |
| `CORRECTION_EN_COURS` | aucun : un autre accord tient déjà |

| `effets[].code` | Champs |
|---|---|
| `ECHEANCES_RECALCULEES` | `nombre` |
| `REGLES_FISCALES` | `annee` |
| `AMORTISSEMENTS_RECALCULES` | aucun |
| `ELEMENTS_A_REVOIR` | `nombre`, `elements[]` (textes courts) |
| `BALANCES_A_REFAIRE` | `nombre` |
| `LIASSE_BROUILLON_A_REVOIR` | aucun |
| `SAISIES_GARDEES` | `saisies`, `pieces`, `premiereDate`, `derniereDate` |

`dossier-service` additionne les saisies et les pièces de plusieurs services. Une réponse hors de ces listes vaut un service muet.

### Le fait publié

Topic neuf **`dossier.exercice.dates-corrigees`**, v1, clé `dossierId` : l'état complet de l'exercice, comme les trois autres, plus
`correction { accordId, avant { libelle, debut, fin }, garderPourLeSuivant, par, le }`. C'est ce fait, jamais une réponse HTTP, qui fait appliquer les nouvelles dates et
lève l'accord. Il suit la règle de STORY-1432 : une `version` plus ancienne ne change rien.

### Compléments du contrat (C, 31/12, relecture de #93) : à lire avant d'écrire un service

Écrits parce qu'aucun des cinq autres services n'est encore codé. Ils l'emportent sur ce qui précède.

- **K-1. Un accord n'expire pas tout seul.** Sa durée borne l'écriture de `dossier-service`, pas l'arrivée du fait : Kafka arrêté une minute, et la liasse se
  figerait sur les anciennes dates. À la fin de la durée, le service relit l'exercice (`GET /dossiers/{dossierId}/exercices`, avec le jeton du membre qui agit).
  Même `version` que dans l'accord : la correction n'a pas eu lieu, l'accord tombe. `version` plus grande : il reste jusqu'au fait. Pas de réponse : il reste.
- **K-2. Une correction se traite une fois par `accordId`, quelle que soit la `version`.** Les faits du dossier arrivent par plusieurs topics : `clos` (version 3) peut être lu
  avant `dates-corrigees` (version 2). Seule la **copie des dates** ignore une version plus ancienne. Le nouveau nom, « à revoir », les saisies gardées et la levée de
  l'accord s'appliquent toujours, une seule fois. Aujourd'hui la projection de balance, de bilan et de fiscal sort tout de suite : à changer.
- **K-3. Renommer par `exerciceId`, jamais par le nom seul.** « 2026 » peut devenir « 2026 au 30-06 », puis servir de nouveau à l'exercice du 01/07 au 31/12. Ce qui n'est rangé que
  par nom se reconnaît au nom ET aux dates. Dans `bilan-service`, l'index unique (`tenantId`, `dossierId`, `exercice`) refuserait la nouvelle liasse si `ouvert` arrive
  avant `dates-corrigees` : essai exigé dans les deux ordres.
- **K-4. Les saisies gardées entrent dans l'exercice qui couvre leurs dates, à chaque fait** (`ouvert`, `rouvert`, `dates-corrigees`), pas seulement à l'ouverture. Deux
  exercices ouverts : 2027 existe déjà, et c'est l'avancée de son début au 01/07 qui les couvre. Vaut aussi quand on rallonge l'exercice d'origine.
- **K-5. La comptabilité garde bien des dates** : `debutExercice` et `finExercice` de la tenue (en ajout seul) et de la clôture ; elles ordonnent les tenues et placent les ventes
  reçues sans jeton. Elle n'écoute aucun fait du dossier. À abonner aux quatre faits, avec une tenue corrigée ajoutée à la suite, jamais réécrite.
- **K-6. « Rien sur cet exercice » se prouve.** Copie de l'exercice absente alors que le service en tient une, ou plus vieille que la `version` reçue : `503`, pas deux listes vides.
- **K-7. Un service sans données pose quand même l'accord** : le `PUT` rend `{ refus: [], effets: [], dureeSecondes: 60 }` au moins, et rien ne se crée sur cet exercice avant
  la levée. `200` exact aussi pour l'examen (Nest rend `201` par défaut sur un POST), `204` pour le `DELETE`.
- **K-8. Un `DELETE` peut arriver avant le `PUT` qu'il annule** (`dossier-service` coupe après 5 s). Le service retient l'`accordId` abandonné : le `PUT` en retard ne pose rien.
- **K-9. L'ordre dans le service** : poser l'accord, puis compter. Et chaque écriture (saisie, figement, dépôt, validation) relit l'accord dans sa propre transaction.
- **K-10. Déclarations déposées (arbitré le 31/12).** Chaque déclaration se juge sur sa période, pas toutes ensemble : une société dont la TVA de janvier à mai est déposée peut avancer sa
  clôture au 30/06, c'est le cas de cette fiche. Une rectifiée compte une fois (la dernière déposée), une annulée ne compte pas. Les acomptes suivent la même règle, sur leur période.

  | Déclaration déposée | Réponse du service |
  |---|---|
  | Mensuelle ou trimestrielle, toute sa période dans les nouvelles dates | rien : elle ne bloque pas |
  | Annuelle (résultat, liasse, taxe annuelle) | refus `DECLARATION_DEPOSEE` : `nombre`, `premiere { nom, periode }` |
  | À cheval sur une nouvelle borne, ou avant le nouveau début | refus neuf `DECLARATIONS_HORS_DATES` : `nombre`, `premiere` |
  | Après la nouvelle fin | refus neuf `DECLARATIONS_APRES_LA_FIN` : `nombre`, `premiere`, `derniereDate`. Avec `garderPourLeSuivant` : effet neuf `DECLARATIONS_GARDEES` (`nombre`, `premiere`), et elle suit ses saisies sans être modifiée |

  Textes : annuelle, « {nom} de cet exercice est déposée. Ses dates ne se corrigent plus. Si la société change sa date de clôture, donnez les nouvelles dates à l'exercice suivant. »
  Hors dates, « {n} déclarations déposées sortent des nouvelles dates. La première : {nom}, {période}. Choisissez des dates qui couvrent toute cette période. » Après la fin,
  administrateur : « {n} déclarations déposées portent sur une période après le {nouvelle fin}. La première : {nom}, {période}. Cochez “Les garder pour l'exercice suivant”, ou choisissez une fin
  au plus tôt le {dernière date}. » Autre membre : « … Un administrateur du cabinet peut les garder pour l'exercice suivant : demandez-lui de faire cette correction. »

  **À faire confirmer par un fiscaliste, sans attendre** : l'acompte déposé reste-t-il imputable sur l'exercice raccourci ; un changement de date de clôture demande-t-il un accord de
  l'administration ; une déclaration déposée après la nouvelle fin passe-t-elle à l'exercice suivant sans rectification.
- **K-11. Précisions.** Mois clos à cheval sur la nouvelle borne : il en sort, donc refus. Pièce sans date d'opération (`document-service`) : elle ne se compte pas et reste sur son exercice.
  `document-service` recopie aussi les dates sur ses pièces : à suivre. À-nouveaux déjà repris dans l'exercice suivant : `ELEMENTS_A_REVOIR`. Dans le fait, `debut` et
  `fin` sont des instants ISO ; dans `correction.avant`, des jours `AAAA-MM-JJ`.
- **K-12. Assurance et microfinance** gardent une copie : tant qu'elles n'écoutent pas le fait, elles restent sur les anciennes dates. À leur demander avant la mise en ligne.

**Textes manquants, pour l'écran (A).** `CORRECTION_EN_COURS` : « Une autre correction des dates de cet exercice est en cours. Réessayez dans quelques minutes. »
`EXERCICES_NON_CONTIGUS` : « Entre {fin du premier} et {début du suivant}, aucun exercice ne couvrira ces dates. Corrigez ensuite l'exercice {nom du suivant}. »

C corrige dans #93 ce que la relecture a trouvé dans `dossier-service` : liste des services incomplète acceptée, états du portefeuille recréés sous l'ancien nom, délai et conflit passager
dits « quelqu'un a modifié », ordre des éléments, tour de l'ouverture d'un exercice repris, dossier archivé pendant la correction, dates inexistantes (31 juin).

### Routes pour l'écran, `dossiers/{dossierId}/exercices/{exId}`

| Route | Rôle |
|---|---|
| `POST …/dates/apercu` : `{ version, debut, fin, garderPourLeSuivant? }` | « Ce qui va changer », avec tous les refus ; n'écrit rien |
| `POST …/dates/correction` : les mêmes, plus `motif` et `empreinte` (rendue par l'aperçu) | revérifie tout, puis corrige |

Aperçu : `{ possible, empreinte, avant, apres (avec dureeEnJours), refus[], effets[] }`. Correction : l'exercice corrigé.

| Refus de la correction | Statut |
|---|---|
| `CORRECTION_DES_DATES_REFUSEE`, tous les refus dans `details.refus[]` | 409 |
| `APERCU_PERIME`, le nouvel aperçu dans `details.apercu` | 409 |
| `CONFLIT_CONCURRENT` : l'exercice a changé | 409 |
| `EXERCICES_NON_VERIFIES` : un service ne répond pas, rien n'est changé | 503 |
| `BORNES_EXERCICE_INVALIDES`, `DOSSIER_ARCHIVE` | comme aujourd'hui |

Refus ajoutés par `dossier-service` dans la même liste : `EXERCICE_CLOS`, `DROIT_ADMINISTRATEUR_REQUIS`, `DATES_INCHANGEES`, `CHEVAUCHEMENT` (`exercice { exerciceId, libelle,
debut, fin }`). Effet ajouté : `EXERCICES_NON_CONTIGUS`.

### Décisions

- **D-1437-1.** La liste des services à consulter est une configuration, `SERVICES_DES_EXERCICES=<nom>=<adresse>,…`, ou `<nom>=ABSENT` pour un
  service qui n'est pas installé. Cinq sont attendus : `balance-service`, `bilan-service`, `comptabilite-service`, `fiscal-service`, `document-service`. Il en
  manque un : la correction répond `EXERCICES_NON_VERIFIES` et le journal le nomme (révisée par C le 2026-12-31 ; `AUCUN` n'existe plus).
- **D-1437-2.** Le jeton de service, pas celui du membre : un cabinet dont un module n'est plus au contrat y a encore des données, et un refus de droit ne
  doit pas se lire « rien sur cet exercice ».
- **D-1437-3.** La correction s'écrit avant la moitié de la durée du plus court accord. Au-delà, elle s'annule.
- **D-1437-4.** L'accord tombe de trois façons : le fait reçu, l'abandon dit par `dossier-service`, ou sa durée. Un service qui relit le dossier à chaque geste
  s'appuie sur la `version` de l'exercice.
- **D-1437-5.** Deux exercices ouverts se suivent (STORY-1439), sauf juste après une correction : sinon, avancer la fin de 2026 quand 2027 est ouvert serait
  impossible, dans un ordre comme dans l'autre. Le trou est montré (`EXERCICES_NON_CONTIGUS`), et se ferme en corrigeant le suivant. Un chevauchement
  reste toujours refusé.
- **D-1437-6.** La décision d'axes qui vaut au début de l'exercice le suit : une décision identique est écrite à la nouvelle date de début, avec le motif. Sans
  elle, un exercice commençant plus tôt n'aurait plus de régime fiscal.
- **D-1437-7.** L'état de l'ancienne balance quitte la ligne du portefeuille. Celui de la liasse en brouillon suit le nouveau nom.
- **D-1437-8.** Un exercice repris se corrige clos, par l'administrateur, avec les mêmes accords.
- **D-1437-9.** Le refus des chevauchements **à l'ouverture** (AC-8) et la suppression d'un exercice vide (AC-11) viennent dans une PR à part, à intégrer quand tous les
  services répondent. Avant, ils enfermeraient le cabinet.

## Livraison de `dossier-service` (poste 2, 2026-12-31)

| PR | Base | Rôle |
|---|---|---|
| dossier #93 | `STORY-1439-pas3-dossier` (#89), avec #86 et #87 réunies dedans | l'aperçu, la correction, l'accord demandé aux services, le fait publié |

**Prouvé ici.** Sur un vrai MongoDB : tout s'écrit ou rien, deux corrections en même temps (une seule passe), un exercice ouvert pendant les accords, un service
muet, lent ou hors contrat, une réponse de la base perdue. Suites unitaire et HTTP complètes. Un seul essai rouge, `source-des-droits`, déjà corrigé sur `dev` (`4d8b2a2`).

**Pas prouvé ici.** Docker, Kafka réel, et les vrais services : ils sont remplacés par des serveurs HTTP locaux.

**À savoir.**
- Tant que les cinq services ne sont pas nommés, la correction répond 503. **Ne pas écrire `ABSENT` pour un service installé qui ne répond pas encore** : ses dates
  ne suivraient pas.
- Topic à créer : `dossier.exercice.dates-corrigees`. `JETON_DES_EXERCICES` : 32 caractères au moins.
- Si la base ne dit pas si la correction est écrite, l'accord n'est pas rendu : il expire seul.
- Réunir #86 et #89 faisait perdre ses zones au paquet zone franche 2027 (`paquets-packages.miroir.ts`) : corrigé dans #93, à garder en réglant les conflits.
- La collection de verrous de STORY-1439 (`verrous_ouverture_exercice`) manquait au plan d'effacement : ajoutée dans #93.
- `dev` a avancé : #93 a 16 fichiers en conflit avec lui, dont 13 viennent déjà de #86, #87 et #89.

## Reprise par C (2026-12-31)

Branche `c-1437-dossier` (e10ba4b), posée sur la version unique de `dossier-service` (#86 à #91). Elle remplace #93 à l'intégration.

- Les cinq services attendus sont nommés dans le code (D-1437-1).
- Refus `DECLARATIONS_HORS_DATES` et `DECLARATIONS_APRES_LA_FIN`, effet `DECLARATIONS_GARDEES` (compléments K du contrat).
- Un conflit passager à l'écriture se rejoue ; un dossier archivé pendant les accords refuse la correction.
- Un exercice repris prend son tour : une correction faite au même moment le voit.
- Un fait de balance ou de liasse parti avant la correction ne garde plus l'ancien état au portefeuille.
- Une date qui n'existe pas (31 juin) est refusée.

Essais légers verts. Contrôles complets et essais sur un vrai MongoDB : en file.

## Livraison des cinq autres services (poste 2, 2027-01-01)

Partie serveur, non fusionnée. Les compléments K-1 à K-11 de C sont suivis ; K-12 reste à l'assurance et à la microfinance.

| PR | Base | Rôle |
|---|---|---|
| balance #246 | `STORY-1477-solder-l-ouverture` (#245), avec #238 réunie dedans | juge les cahiers et les balances, garde les lignes tardives, marque les balances à refaire |
| bilan #278 | `MNV-1440` (#277) | refuse si la liasse est figée ou déposée, suit le nouveau nom, brouillon à revoir |
| fiscal #149 | `story-1461-depot-rectificatif` (#146) | juge les déclarations sur leur période, recalcule les échéances |
| comptabilité #104 | `MNV-1452` (#101) | juge les mois clos et les écritures, garde les brouillards tardifs, tenue et nouvelles dates |
| document #77 | `story-1432-ordre-des-messages` (#74) | les pièces suivent les dates, compte les pièces gardées |
| stories #2291 | `main` | manifestes : **à fusionner avec le code**, après ceux de STORY-1446 |

**Prouvé ici**, sur un vrai MongoDB, accord et saisie au même instant compris : balance 20 essais, bilan 24, fiscal 26, comptabilité 23, document 9. Suites unitaires
complètes : les rouges restants sont dits dans chaque PR. Mutations jouées sauf sur `fiscal`.

**Pas prouvé ici.** Docker, un vrai Kafka, et les six services ensemble.

### Décisions

- **D-1437-10 (K-1).** À la fin de la durée, le premier geste sur l'exercice est encore refusé ; le service relit alors le dossier avec le jeton du membre, et le geste suivant passe si la
  correction n'a pas eu lieu.
- **D-1437-11 (fiscal, à confirmer par le fiscaliste).** Un acompte se juge à sa date limite. Déposer une déclaration mensuelle ou trimestrielle attend aussi pendant une correction.
- **D-1437-12 (comptabilité, à relire par B).** Seuls les brouillards peuvent attendre l'exercice suivant ; ils y prennent un numéro à lui. Une écriture validée hors des dates bloque, même avec
  « garder » : elle ne bouge jamais, il faut la contre-passer. Un brouillard d'inventaire, une contrepassation ou des à-nouveaux bloquent aussi.
- **D-1437-13 (comptabilité, à relire par B).** Les dates de la tenue sont mises à jour sur place, par l'exception déjà admise par STORY-1470 ; l'historique est dans la piste. K-5
  demandait une tenue ajoutée à la suite : c'est un écart.
- **D-1437-14 (document, à relire par C).** Ce service ne refuse jamais. Une pièce n'a de date que par la ligne de cahier qu'elle justifie, et `balance-service` refuse déjà cette
  ligne. Refuser ici aussi laisserait le cabinet sans issue quand la ligne a été corrigée ou supprimée.

### Pour l'écran (A)

- Ce qui attend l'exercice suivant : `GET /dossiers/{dossierId}/exercices/dates/suites` dans la comptabilité **et** dans `balance-service`, qui y ajoute `aRevoir`.
- Refus neufs à traduire, pendant une correction ou juste après : `CORRECTION_DES_DATES_EN_COURS` et, en 503, `EXERCICE_PAS_A_JOUR` (« réessayez dans un instant »).
- L'écran ne s'ouvre aux cabinets qu'une fois les six services intégrés.

### Au déploiement (B, poste 1)

- `JETONS_DE_SERVICE` : ajouter `dossier-service:<jeton>` dans **les cinq services**, le même que `JETON_DES_EXERCICES`.
- `DOSSIER_SERVICE_URL` : neuve dans `bilan-service`, et lue aussi par `balance-service` pour relire l'exercice. Vérifier qu'elle est au compose des deux.
- Topic `dossier.exercice.dates-corrigees`. Groupes neufs : `document-exercice`, `comptabilite-dates-des-exercices`.

**Reste de la story :** le refus des chevauchements à l'ouverture (AC-8) et la suppression d'un exercice vide (AC-11), D-1437-9 ; l'écran ; les essais des six services ensemble.
