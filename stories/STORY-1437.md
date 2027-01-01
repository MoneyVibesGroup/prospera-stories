# STORY-1437 : corriger les dates d'un exercice, puis refuser ceux qui se chevauchent

Status: in-progress — partie serveur, poste 2, 2027-01-01 : les six services sont codés, PR non fusionnées (dossier repris par C, balance #246, bilan #278, fiscal #149, comptabilité #104, document #77, manifestes #2291). ✅ **Les points de C et de B sont corrigés, à relire par C et B (« Corrections livrées », en fin de fiche).** AC-8 et AC-11 codés partout. Restent l'intégration et l'écran (A). Fiche écrite le 2026-12-26 par C, relue par A. ⛔ **À livrer avant le premier client : aujourd'hui, une date fausse à l'ouverture ne se corrige pas.**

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

## Relecture de C (2027-01-01) : rien ne s'intègre avant les sept défauts bloquants

Les cinq PR ont été lues dans le code, aucun essai n'a été lancé. L'accord, le verrou du figement, les droits et le cloisonnement entre cabinets sont bons. **Sept défauts bloquent** : B1 à B4
(balance), F1 à F3 (fiscal). C les a vérifiés un par un dans le code. Les corrections sont au poste 2, sur les mêmes branches ; C relit puis intègre.

**Preuves attendues avec les corrections :** un essai rouge avant et vert après pour chaque bloquant ; les faits `ouvert`, `dates-corrigees` et `clos` lus **dans les deux ordres**, dans chaque service ; un dossier avec deux
exercices finissant la même année (30/06 et 31/12/2026), de la balance à la DSF.

**Décisions.** D-1437-14 est acceptée par C, une fois D1 corrigé. D-1437-12 et D-1437-13 sont acceptées par B (relecture en fin de fiche), D-1437-11 reste à relire par le fiscaliste.
**Non vérifié :** Kafka réel, états consolidés figés, connecteurs, contrats `openapi` et paquets copiés.

#### Balance #246 (`4cfca01`) : quatre défauts bloquants (chemins sous `src/modules/`)
- **B1 (K-2, K-3, K-4).** `read-models/exercice.projection.service.ts:159` n'accueille que dans l'exercice du message, et une version plus ancienne sort ligne 121. Si `ouvert` (01/07 au 31/12) est lu avant `dates-corrigees` (2026 au 30/06, « garder »), les lignes de juillet à décembre n'entrent jamais dans le nouvel exercice. Même perte si `clos` v3 passe avant `dates-corrigees` v2. À faire : après chaque fait, accueillir dans tous les exercices ouverts du dossier ; traiter `correction.accordId` une fois, même si la version est plus ancienne. Essai dans les deux ordres.
- **B2 (AC-12).** `balance/balance.repository.ts:92` ne compte plus comme « quittées » des dates qu'un autre exercice porte, et `trouverDerniereValidee`, `existeBalanceValidee`, `socleAux` ne lisent que les dates. « 2026 » ouvert par erreur pour les comptes de 2025, balance validée, dates corrigées en 2025, puis le vrai 2026 ouvert : la balance de 2025 devient celle de 2026 et nourrit les à-nouveaux de 2027. À faire : écarter toute balance dont l'`exerciceId` est celui d'un autre exercice.
- **B3.** `balance/balance.service.ts:995` (`marquerEtat`) ne regarde ni l'accord ni les dates : un brouillon du 31/12 se valide après la correction au 30/06, et `fiscal/constat-imputation.service.ts` inscrit une imputation de déficit sur 12 mois, que la bonne balance ne remplace plus (`aDejaConstate`). À faire : dans la transaction, relire l'accord et refuser `EXERCICE_DATES_CORRIGEES`.
- **B4 (K-9).** Seules la saisie des recettes et des dépenses, les règlements et le gel de la tenue relisent l'accord dans leur transaction. Ne le font pas : suppression d'une recette ou d'une dépense, import et retrait de relevé, rapprochement, taxes, TPU, TVA, acomptes, retraitements, déficits, créances en devises, immobilisations, dépôt, validation et rejet d'une balance, révision. Un relevé de juillet importé entre l'accord et le fait passe « en attente » sans l'accord d'un administrateur.

#### Balance : à corriger aussi
- **C1.** `gel-des-cahiers.service.ts:208` relit l'accord, pas les dates : une saisie en vol quand le fait arrive s'écrit sous les anciennes dates, invisible partout. Relire dans la transaction que ces dates sont celles d'un exercice actuel.
- **C2.** Corriger au 30/06 puis revenir au 31/12 : l'ancienne balance redevient valable sans réinscrire le déficit qu'elle imputait ; il est déduit une seconde fois en 2027.
- **C3.** Deux exercices finissant la même année (30/06 et 31/12/2026) : le constat d'imputation est rangé par année, le second est sauté. À ranger par `exerciceId`.
- **C4.** `suivi-des-dates:101` : recette du 30/06 rapprochée d'un relevé du 02/07, l'appariement part dans le second exercice, la recette reste dans le premier et redevient « à rapprocher » ; l'index unique fait ensuite échouer tout le lancement.
- **C5.** `reprise.service.ts:181` : des à-nouveaux se reprennent encore depuis une balance aux dates quittées.
- **C6 (K-11).** Des à-nouveaux déjà repris dans l'exercice suivant ne sont pas dits dans `ELEMENTS_A_REVOIR`.
- **C7.** `accords-de-dates.service.ts:358` compte les mouvements d'immobilisation annulés : refus `SAISIES_AVANT_LE_DEBUT` sans issue.
- **C8 (K-1).** `exercice-a-jour.ts:35` accepte une copie plus récente que la version reçue ; si le `DELETE` se perd, l'accord reste à vie. À faire : 503, et lever l'accord quand la copie a déjà la version relue.
- **Mineurs.** L'ingestion Kafka accepte une balance aux dates quittées ; `accords-echus:44`, `limit(20)` sans tri ni filtre sur le dossier.

#### Document #77 (`2e76274`) : D-1437-14 acceptée, un défaut
- **D1 (K-2).** `exercices-des-pieces.service.ts:41` sort avant de lire `avant`. Exercice pas encore connu ici : `clos` v3 lu d'abord, `dates-corrigees` v2 est ignoré et les pièces restent aux anciennes dates. Sur un message plus ancien, retenir quand même `avant`, puis ranger.
- **Mineurs.** Une pièce qui attend n'est comptée nulle part après la correction ; le jeton de `dossier-service` ouvre aussi les routes de rangement.

#### Fiscal #149 (`790e099`) : trois défauts bloquants (chemins sous `src/`, noms de fichiers uniques)
F1 et F2 tiennent à des règles plus anciennes que la story ; elle les rend courants, puisqu'une correction au 30/06 fait finir deux exercices la même année.
- **F1. Deux exercices clos la même année partagent leurs déclarations.** `mongo-registre-obligations.ts:249-278` range par taxe et période, sans l'exercice ; `derivation.ts:212` rend une échéance `null` hors d'une clôture au 31/12. Exercices du 01/01 au 30/06/2026 et du 01/07 au 31/12/2026 : une seule DSF 2026, et l'échéance du second est effacée. Si la DSF du premier est déposée (`:261`), le second n'en a plus. `verifierExerciceDeLaDeclaration` ne compare que l'année. À faire : `exerciceId` dans la clé (index unique compris) des périodes `AAAA` et `AAAA-En`, dans `constats_derivation` et dans la lecture des liasses.
- **F2. La balance au 30/06 n'est jamais trouvée.** `bases-obligations.service.ts:54` passe par `dateDeReference` (`bases-fiscales.ts:95-110`), qui rend toujours le 31/12 : `BALANCE_ABSENTE`, ou les chiffres du second exercice. À faire : chercher à la fin réelle de l'exercice.
- **F3. Une liasse déjà transmise n'empêche pas la correction.** `accords-de-dates.service.ts:168` ne lit que `obligations`, et `mongo-registre-depots.ts:87` et `:171` ne relisent pas l'accord. Une liasse `TRANSMISE` ou `ACCEPTEE` est ignorée : l'accord est donné alors que l'administration a déjà reçu les anciennes dates. À faire : compter ces dépôts (par `cle.jeuEtatsId`) et relire l'accord dans `inserer` et `transitionner`.

#### Fiscal : à corriger aussi
- **F4 (K-9).** `mongo-registre-obligations.ts:688`, `constaterBases` (`:911`), `constaterCalcul` (`:943`) : une prise en charge ou un calcul en vol se réécrit sur l'ancienne balance. Relire l'accord dans la transaction, comparer `source.exercice` à la copie, et revérifier au visa puis au dépôt.
- **F5 (K-10).** `dates-de-l-exercice.ts:59-85` : un acompte déposé sans échéance est sauté ; un semestre `AAAA-Pn` est jugé à sa date limite. Prendre les bornes de la période ; sans date connue, refuser.
- **Mineur.** `suivi-des-dates.ts:192-199` : un autre exercice clos n'est jamais recalculé.

#### Bilan #278 (`5779f8e`) : rien de bloquant, cinq points à corriger
- **E1 (K-4).** `suivi-des-dates.service.ts:65` n'accueille que dans l'exercice du message : même perte que B1 de la balance si `ouvert` arrive avant `dates-corrigees`. Accueillir dans tous les exercices ouverts du dossier.
- **E2 (K-3).** `suivi-des-dates.service.ts:56-60`, `:84`, `:202`, `:229-238` : budgets, hypothèses, engagements, contributions et `exercices` se filtrent par le nom seul. Deux exercices « 2026 » se mélangent. Départager par la date, et poser `exerciceId` sur les documents qui n'en ont pas.
- **E3.** `accords-de-dates.service.ts:166-188`, `suivi-des-dates.service.ts:166`, `jeu-etats.service.ts:1349` : la liasse de l'exercice suivant peut se figer avec une colonne N-1 aux anciennes dates. L'annoncer à l'accord, comparer `bornesN1` au figement, et verrouiller N-1.
- **E4 (K-7, K-9).** Ne relisent pas l'accord dans leur écriture : `jeu-etats.service.ts:659` (`creerBrouillon`), `:886-891` (`recalculer`, qui doit aussi comparer `updatedAt`), contributions (`:229`, `:280`), engagements (`:252`, `:281`), ainsi que reprise, compléments, réouverture, suppression, dépôt et accusé, budgets.
- **E5.** `accords-de-dates.service.ts:190-205` refuse pour des saisies que la correction ne fait pas sortir de l'exercice.
- **Mineur.** Aucune route ne lit les saisies en attente.

#### Bilan et fiscal ensemble
- **(K-1)** `accords-echus.service.ts:51` : l'accord reste si la copie a déjà la version relue (même point que C8 de la balance).
- La première création simultanée du verrou lève `E11000` : rejouer.

#### Comptabilité #104 (`6195ce6`) : rien de bloquant
Les réponses sont conformes au client de `dossier-service` ; K-2, K-3, K-5, K-8, K-9 et K-11 sont tenus. K-1 l'est autrement : chaque geste relit les dates chez `dossier-service`.
- **G1 (K-7), à corriger.** `accords-de-dates.service.ts`, `accorder()` : si l'exercice n'est pas encore ouvert ici, l'`updateOne` ne trouve pas de chaîne, 300 s sont rendues et rien n'est posé. `tenue.service.ts`, `ouvrir()`, lit le dossier avant sa transaction. Ouverture commencée à 10:00:00 sur 2026 entier, correction au 30/06 à 10:00:01, fait reçu à 10:00:02 (pas de chaîne, ignoré), tenue créée à 10:00:03 avec le 31/12 : plus rien ne la corrige. Proposé : garder l'accord et la dernière version des dates hors de la chaîne, par `exerciceId` ; l'ouverture les relit dans sa transaction.
- **G2 (K-4), à corriger.** `accueillir()` rend 0 si l'exercice d'accueil est lui-même en correction ; si celle-ci est abandonnée, rien ne replace les brouillards. Même chose pour `JOURNAL_INCONNU` quand le journal est ajouté ensuite. Proposé : `placer()` aussi à l'abandon, et à chaque fait `ouvert`, `rouvert` ou `clos`.
- **Mineurs.** `propositions_recurrentes` ne suit pas l'écriture déplacée (à ajouter à `SUIVENT_L_ECRITURE`) ; `abandonner()` cherche `_id` par une expression non ancrée et parcourt toute la collection.

## Relecture de B (2027-01-01) : D-1437-12 et D-1437-13 acceptées, trois points à corriger dans la comptabilité

Lu dans le code de #104 (`6195ce6`), aucun essai lancé. À corriger sur la même branche, avec G1 et G2, avant l'intégration.

- **D-1437-12 : acceptée.** Une écriture validée porte un numéro définitif : elle ne change pas d'exercice. La contre-passer est la bonne issue, et une paire annulée hors des dates ne bloque plus.
  Cette dernière règle demande G3.
- **D-1437-13 : acceptée, à la place de K-5.** L'index unique `une_tenue_par_exercice` interdit une seconde tenue pour le même exercice : l'ajout à la suite n'est pas possible. La piste chaînée garde les
  anciennes dates. À ajouter aux données de `EXERCICE_DATES_CORRIGEES` : `accordId` et `version`, pour relier la trace à la correction de `dossier-service`. À corriger aussi :
  le commentaire de `tenue-exercice.schema.ts`, qui dit encore que le début « ne bouge pas une fois l'exercice ouvert » et que STORY-1470 est la seule exception.

**À corriger :**

- **G3. Une paire annulée hors des dates disparaît d'une partie des livres.** Exemple : facture validée le 10/07, contre-passée le 12/07, fin avancée au 30/06. Les deux écritures restent dans 2026 avec leurs numéros
  définitifs. La centralisation (`groupesDeCentralisation`) les compte, car elle lit par exercice. Le grand livre, la balance (`agregerParCompte`) et le fichier des écritures (`ecrituresValidees`) ne les
  lisent pas, car ils bornent par date. Les soldes sont justes, mais les mouvements ne concordent plus et le fichier saute deux numéros. Proposé : quand la période est l'exercice entier, lire toutes les
  écritures validées de l'exercice, sans borne de date. Essai attendu : mêmes totaux dans la centralisation, le grand livre, la balance et le fichier, et aucun numéro absent. Vérifier aussi que
  l'import de STORY-1173 accepte ce fichier.
- **G4. Un encaissement annulé pendant l'attente laisse sa trace nulle part.** `annulerLEncaissement()` prend l'exercice de l'écriture, donc `000…0` pour un brouillard en attente ; `retirer()` ouvre alors une chaîne
  de piste sous cet identifiant, que personne ne peut lire ni vérifier. Proposé : consigner dans l'exercice quitté (`attendUnExercice.depuis`). S'il est clôturé, le refus laisse le fait en attente, ce qui convient.
- **G5. Les arrêtés de caisse datés après la nouvelle fin restent sur l'exercice, sans être dits.** Un arrêté encore à signer ne pourra plus l'être : `consigner` refuse sa date. Proposé : les annoncer
  dans `ELEMENTS_A_REVOIR` (« Arrêtés de caisse »). Ne pas les déplacer : le procès-verbal signé nomme l'exercice. Une caisse pas encore signée se recompte dans l'exercice suivant.

**Intégration.** La base `MNV-1452` est déjà réunie dans la suite de la comptabilité de B (`MNV-suite-comptabilite`, manifeste 0.37.0). Après sa fusion, #104 se repose sur `dev`, et son manifeste prend la version
suivante. B pose `JETONS_DE_SERVICE` et le topic au déploiement.

## Dernier morceau : ouvrir sans chevaucher, supprimer un exercice vide (poste 2, 2027-01-01)

Branche `MNV-1437-fin` de `dossier-service` (PR #94), posée sur `c-1437-dossier` (reprise de C). **À intégrer en dernier**, quand les cinq services répondent aux deux contrats (D-1437-9).

### AC-8 : le chevauchement à l'ouverture

Jugé dans la transaction, après le tour du dossier, contre tous les exercices : ouverts, clos et repris. Refus `409 EXERCICES_QUI_SE_CHEVAUCHENT`, avec `details.exercices[]`. Un trou reste permis, sauf entre deux exercices
ouverts (STORY-1439).

### AC-11 : le contrat de la suppression, à écrire dans chaque service

Mêmes règles que l'accord des dates (jeton de service, K-1, K-6, K-7, K-8, K-9), sur trois routes à part. Un service qui ne les connaît pas encore répond 404 : il vaut un muet, rien n'est supprimé.

| Route, sous `/api/v1` | Rôle |
|---|---|
| `POST /service/exercices/{exerciceId}/suppression/examen` | dit ce que le service garde, n'écrit rien |
| `PUT /service/exercices/{exerciceId}/suppression/accords/{accordId}` | le même examen ; si tout est vide, plus rien ne se crée sur cet exercice |
| `DELETE /service/exercices/{exerciceId}/suppression/accords/{accordId}` | la suppression n'a pas eu lieu : `204`, même si l'accord n'existe plus |

Corps : `{ orgId, dossierId, version }`. Réponse `200` : `{ contenu[], dureeSecondes }` (60 au moins, pour un accord donné). Lignes de `contenu` : `SAISIES`, `PIECES`, `ECRITURES`, `BALANCES`, `LIASSES`, `DECLARATIONS`
avec `nombre` (1 au moins) ; `ELEMENTS` avec `nombre` et `elements[]` en clair ; `CORRECTION_EN_COURS` seul, si un accord de dates ou de suppression tient déjà.

**Fait neuf `dossier.exercice.supprime` v1**, clé `dossierId` : le dernier état de l'exercice, `version` augmentée de un, et `suppression { accordId, par, le }`. Chaque service retire sa copie et **retient l'`exerciceId`** : un `ouvert`
lu après, sur un autre topic, ne doit pas le recréer. Assurance et microfinance aussi (K-12).

### Pour l'écran (A)

- `GET dossiers/{dossierId}/exercices/{exId}/suppression` : `{ possible, version, contenu[] }`. À appeler à l'ouverture du menu d'un exercice, pas sur toute la liste.
- `POST` sur la même adresse, avec `{ version }` : `204`. Refus : `EXERCICE_NON_VIDE` (`details.contenu[]`), `EXERCICE_CLOS_NON_SUPPRIMABLE`, `CONFLIT_CONCURRENT`, `EXERCICES_NON_VERIFIES`.

### Décisions

- **D-1437-15.** Tout membre affecté au dossier peut supprimer un exercice vide : il peut déjà l'ouvrir. Un exercice clos, repris compris, ne se supprime pas.
- **D-1437-16.** La réouverture ne juge pas le chevauchement : deux anciens exercices qui se touchent doivent pouvoir se rouvrir pour être corrigés.
- **D-1437-17.** La phrase du chevauchement dit « une fin avant le … » quand l'exercice demandé est plus ancien que l'autre (exercice repris), au lieu de « un début après le … ».
- **D-1437-18.** La décision d'axes n'est pas un contenu, et elle reste au dossier : elle est datée, elle ne dépend pas de l'exercice.
- **D-1437-19.** Ce sont les services qui disent « vide », pas les états du portefeuille, qui peuvent être en retard. Ces états partent avec l'exercice.

**Reste :** l'écran, et les essais des six services ensemble. Les cinq services sont livrés ci-dessous.

## Corrections livrées après les relectures de C et B, et suppression (poste 2, 2027-01-01)

Mêmes branches, mêmes PR. Chaque service a les trois routes `…/suppression/…` et lit `dossier.exercice.supprime`.

| Service | Points corrigés | À savoir |
|---|---|---|
| balance #246 | B1 à B4, C1 et suivants | une règle automatique refuse tout dépôt qui écrirait sans relire l'accord. Refus neuf : `409 VERSION_PRISE_PAR_UN_AUTRE_EXERCICE` |
| fiscal #149 | F1 à F3 et les suivants | `migrate:exercice-des-declarations` à jouer **une fois** au déploiement. Un acompte sans date connue bloque la correction |
| bilan #278 | E1 et suivants, points communs | écriture partie sur les anciennes dates : `409 EXERCICE_REDATE` |
| comptabilité #104 | G1 à G5 et les deux mineurs | `EXERCICE_DATES_CORRIGEES` porte `accordId` et `version`, comme demandé par B |
| document #77 | D1, jeton réservé à `dossier-service` | 503 `EXERCICE_PAS_A_JOUR` si la copie de l'exercice manque ou diffère |
| manifestes #2291 | la comptabilité lit cinq faits des exercices | à fusionner avec le code |

### Décisions

- **D-1437-20 (comptabilité, à relire par B).** La seule ouverture de l'exercice n'est pas un contenu. À la suppression, la tenue est gardée et marquée supprimée : la garde de D-975-6 réserve l'effacement
  au module d'effacement, et la piste reste vérifiable. Elle n'apparaît plus nulle part.
- **D-1437-21 (bilan, à relire par C).** Une écriture de consolidation annulée compte comme contenu et empêche la suppression. Un budget retiré, non.
- **D-1437-22 (balance, à relire par C).** Le déficit du premier exercice d'une année ne s'impute pas sur le second de la même année : il est rangé par année d'origine.

### Limites connues

- **Import de STORY-1173 (à C).** G3 remet dans le fichier des écritures les paires annulées hors des dates. L'import refuse ces lignes (`DATE_HORS_EXERCICE`) : ce fichier ne se réimporte pas tel quel
  dans un exercice aux dates corrigées.
- **Comptabilité.** Si une correction expire sans être abandonnée par `dossier-service`, les brouillards en attente n'entrent dans leur exercice qu'au prochain fait ou à la prochaine ouverture.
- **D-1437-11** attend toujours le fiscaliste.

### Pour l'écran (A)

- Nouvelle route de `document-service` : `GET /dossiers/{dossierId}/exercices/dates/suites`, réponse `{ piecesEnAttente: { pieces, premiereDate, derniereDate } | null }`.
- Refus à traduire : `EXERCICE_DATES_CORRIGEES`, `EXERCICE_REDATE`, `VERSION_PRISE_PAR_UN_AUTRE_EXERCICE`, `LIASSE_A_REVOIR`, `BALANCE_AUX_ANCIENNES_DATES`.

### Au déploiement (B, poste 1)

- Topic `dossier.exercice.supprime` à créer et à ouvrir aux cinq services.
- Groupe de la comptabilité `comptabilite-dates-des-exercices` : il lit maintenant `ouvert`, `dates-corrigees`, `clos`, `rouvert` et `supprime`.
- Comptabilité #104 : après la suite de B (`MNV-suite-comptabilite`, manifeste 0.37.0).

### Preuves

Vrai MongoDB, saisies et accords simultanés compris. Les faits `ouvert`, `dates-corrigees` et `clos` sont joués dans tous les ordres. Dans chaque service, des règles retirées exprès font rougir les essais.
Aucun rouge ne vient d'un défaut connu de la story.

| Service | Verts | Rouges |
|---|---|---|
| balance | unitaire 7 341, HTTP 2 782 | 1 et 3, identiques sans la story |
| fiscal | unitaire 5 800, HTTP 521, dates 43 | 14 en conformité MongoDB, identiques sans la story |
| bilan | unitaire 17 517, HTTP 4 358 | 4 : trois identiques sans la story, le quatrième compare le manifeste `financement`, non touché |
| comptabilité | unitaire 3 073, socle 208 (parties touchées seulement) | 1, jusqu'à la fusion de #2291 |
| document | unitaire 2 404, HTTP 347 (deux rejoués à part) | 4 identiques sans la story ; 3 dans `ged`, qui attendent un numéro « 2026 » |

**Pas prouvé ici.** Docker, un vrai Kafka, les six services ensemble. GitHub n'a lancé aucune vérification sur ces PR.
