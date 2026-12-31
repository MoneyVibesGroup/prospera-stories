# STORY-1439 : Deux exercices ouverts en même temps pour un dossier

Status: proposed — numéro réservé le 2026-12-29 par A pour C ; fiche complète écrite par C le même jour, après l'inventaire de tous les services et du front (lecture de `origin/dev`). Relue et approuvée par A le même jour, ses précisions comprises.

**Demande de l'utilisateur (29/12/2026)** : « nous sommes en décembre 2026, si je dois déposer le bilan en avril 2027 je dois avoir accès à l'année 2026 en cours tout en enregistrant chaque mois ce qui est lié à 2027 ».

**Remplace** Q8 / AD-6 (« un seul exercice ouvert par dossier », 10/08/2026, STORY-355) et D-970-1.
**Dépôts :** dossier-service, comptabilité, balance, front du cabinet. **Complexité :** grande, livrée en quatre pas.

---

## L'état réel

**La règle actuelle se contredit.**
- dossier-service interdit d'ouvrir 2027 tant que 2026 n'est pas clos (index unique `unicite_exercice_ouvert`, refus `409 EXERCICE_DEJA_OUVERT`).
- La comptabilité ne clôture 2026 que si 2027 est déjà ouvert, tenu au journal, le lendemain de la fin de 2026 (`cloture.service.ts`, `exigerExerciceSuivant`).
- Il faut donc clore 2026 au dossier avant sa clôture comptable, et les écritures d'inventaire de 2026 sont refusées.

**Ce qui choisit « l'exercice ouvert » au singulier :**

| # | Où | Avec 2026 et 2027 ouverts |
|:--:|---|---|
| 1 | Front, `dossier-presentation.ts` (`exerciceOuvert`), servi à tout le dossier par `dossier-scope-provider.tsx` | 2027 gagne toujours. 2026 devient inaccessible : factures, brouillard, récurrentes, clôture du mois, obligations, dépôt de la liasse |
| 2 | dossier-service, `axes.repository.ts` (`trouverExerciceOuvert`, sans tri) et `axes.service.ts` | Exercice pris au hasard : régime fiscal possiblement faux, correction de 2026 refusée |
| 3 | dossier-service, `portefeuille.repository.ts` (le premier des ouverts) | Une seule année affichée, dans un ordre non garanti |
| 4 | Comptabilité : `exercice-ouvert.service.ts`, `ecritures-recurrentes.service.ts`, `regles-d-affectation.service.ts` | Axes lus sans l'exercice : hérite du n° 2 |
| 5 | Balance, `reprise.service.ts` (`…/ouvrir`) | Ouvrir 2027 clôt 2026 dans la balance, alors qu'il reste ouvert au dossier |
| 6 | Balance, `reprise.service.ts` (socle) | Demande une balance 2026 validée, puis ne se refait jamais |
| 7 | Front : cahiers, immobilisations, inventaire, rapprochement, carte de tenue, plan comptable, financement | 2027 par défaut, avec ou sans sélecteur |

**Déjà bon, rien à changer** : écritures (exercice dans l'adresse, contrôlé un par un), ventes et encaissements (exercice choisi par la date), factures (signal `AUTRE_EXERCICE`), bilan, calendrier fiscal, documents. Aucune notion d'exercice ouvert trouvée en paie ni au cabinet.

## Ce qui doit être vrai à la fin

### Règle d'ouverture

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Un dossier a **deux exercices ouverts au plus, et ils se suivent** : le second commence le lendemain de la fin du premier. Un troisième, un trou ou un chevauchement est refusé, en nommant les exercices en cause et leurs dates |
| AC-2 | Deux personnes ouvrent ou rouvrent en même temps : jamais trois exercices ouverts, jamais deux qui ne se suivent pas. Garanti par la base, prouvé sur un vrai MongoDB en retirant la garde |
| AC-3 | Rouvrir un exercice suit la même règle. L'ancien index est retiré par une migration, rejouable sans effet ; les exercices déjà ouverts le restent |

### Choisir l'année

| # | Critère d'acceptation |
|:--:|---|
| AC-4 | Le bandeau du dossier montre l'exercice de travail (libellé et dates) et permet d'en changer. Le choix est dans l'adresse de la page : un lien partagé ou une page rechargée garde la même année |
| AC-5 | Sans choix dans l'adresse : le dernier exercice utilisé par cette personne sur ce dossier ; la première fois, **le plus ancien ouvert**, celui qui a l'échéance la plus proche. Jamais d'après la date du jour |
| AC-6 | Tous les écrans du dossier suivent ce choix. Chaque confirmation (valider, clore, déposer) redit l'exercice. **Précisé par l'arbitre le 30/12** : même avec un seul exercice ouvert pour valider une balance, figer une liasse, déposer, clore ou rouvrir un mois, la comptabilité ou un exercice ; seulement avec deux ouverts pour le reste |
| AC-7 | Une pièce datée de l'autre exercice ouvert ne passe pas en silence : l'écran le dit et propose de changer d'exercice. Même règle pour un import à cheval sur deux années (relevé, fichier d'écritures) : chaque ligne va à son exercice, ou est refusée en le disant ; jamais toutes sur l'exercice affiché |
| AC-8 | Aucun service ne prend plus « le premier ouvert ». Là où un exercice est nécessaire et n'est pas donné, avec deux ouverts : refus clair qui les nomme. Avec un seul ouvert, rien ne change pour les appelants actuels |
| AC-9 | Le portefeuille montre l'avancement du plus ancien exercice ouvert, et indique que le suivant l'est aussi. Ouvrir 2027 ne fait jamais repasser un dossier à « à configurer » |

### Soldes d'ouverture de 2027

| # | Critère d'acceptation |
|:--:|---|
| AC-10 | Tant que 2026 n'est pas clôturé en comptabilité, les soldes d'ouverture de 2027 sont **provisoires : calculés à la lecture** depuis les écritures validées de 2026, par la même fonction que la clôture (`deriver`). Aucune écriture n'est passée : si 2026 change, ils changent aussi, sans geste ni reste |
| AC-11 | Grand livre, balance et trésorerie de 2027 les montrent à part, avec « Soldes d'ouverture provisoires : l'exercice 2026 n'est pas clôturé ». L'écran dit combien d'écritures de 2026 sont encore au brouillard, donc absentes de ces soldes. S'ils ne peuvent être calculés, il dit pourquoi ; il n'affiche jamais zéro |
| AC-12 | La clôture comptable de 2026 passe les vrais à-nouveaux, comme aujourd'hui, et les provisoires disparaissent dans la même transaction : jamais les deux additionnés, jamais aucun des deux |
| AC-13 | Un règlement de 2027 pour une facture de 2026 s'enregistre tout de suite. Le lettrage se fait après les à-nouveaux définitifs ; d'ici là, la facture n'est ni affichée impayée ni relancée. Un règlement partiel laisse le reste dû, affiché et relançable. Seul le règlement **rattaché à la facture** la retire des impayés, jamais un simple crédit au compte du client : un acompte ne doit pas faire taire une vraie relance |
| AC-14 | Dossier tenu aux cahiers : le socle de 2027 garde la version de la balance 2026 dont il vient. Si 2026 est corrigé, l'écran le signale et propose de le refaire ; l'ancien reste dans l'historique |

### Clôtures

| # | Critère d'acceptation |
|:--:|---|
| AC-15 | Les mois de 2027 se clôturent pendant que 2026 est ouvert. L'état du mois porte la mention « soldes d'ouverture provisoires » et la date de leur calcul ; si 2026 est corrigé ensuite, il garde ce qu'il montrait. Une clôture ultérieure de 2026 ne rouvre ni ne modifie aucun mois déjà clos ; les vrais à-nouveaux apparaissent à l'ouverture de l'exercice |
| AC-16 | Ordre montré à l'écran pour 2026 : clôture comptable, liasse validée, dépôt, puis clôture au dossier. Clore au dossier trop tôt : l'écran dit ce qui manque avant de confirmer |
| AC-17 | `POST …/exercices/:exercice/ouvrir` de la balance ne clôt plus l'exercice précédent |
| AC-18 | Clore ou rouvrir 2026 ne modifie aucune écriture saisie en 2027, à la seule exception de l'écriture d'à-nouveaux. Essai : empreinte des écritures de 2027 avant et après |

### Preuve d'ensemble

| # | Critère d'acceptation |
|:--:|---|
| AC-19 | Un parcours réel joue le cas de l'utilisateur : 2026 ouvert, 2027 ouvert, janvier à mars 2027 saisis et clos, corrections d'inventaire sur 2026, liasse 2026 validée, clôture de 2026, à-nouveaux définitifs. À chaque étape, les soldes sont vérifiés par un calcul indépendant |

## Les quatre pas, dans cet ordre

1. **Rendre l'année explicite** (AC-4 à AC-9, AC-17) : services et écrans, l'ancienne règle encore en place. Sans effet visible avec un seul exercice ouvert.
2. **Soldes provisoires** (AC-10 à AC-14).
3. **Lever la règle** (AC-1 à AC-3, AC-15, AC-16, AC-18) : seulement quand 1 et 2 sont en service. Avant, tous les écrans basculeraient sur 2027 dès son ouverture.
4. **Parcours complet** (AC-19).

**Avant le pas 3 : STORY-1437** (dates corrigées, chevauchements refusés), car AC-1 s'appuie sur des dates sûres. Le pas 1 peut commencer avant elle.

**Répartition** : C pour dossier-service, balance et comptabilité (relecture de D pour cette dernière), A pour les écrans, après la seconde chaîne du front (#210 à #215).

## Choix faits par C

- **Provisoires calculés, pas écrits.** Des écritures provisoires seraient à annuler et à refaire à chaque correction de 2026, avec un numéro et une trace dans un journal légal pour rien.
- **Deux exercices, pas plus.** C'est le besoin exprimé ; un retard plus long se règle en clôturant l'exercice le plus ancien.
- **Le plus ancien par défaut**, parce qu'une saisie dans 2026 est signalée par la date de la pièce (AC-7), alors qu'un dépôt oublié ne l'est pas.

## Pas 1, les écrans (A, 30/12)

Front #245, en brouillon, empilé sur `a-chf-200-textes-fiscaux`. Maquette : prototype cumulatif, page Atelier, « Banc d'essai (STORY-1439) ». Rien n'est livré.

| AC | Où en est l'écran |
|:--:|---|
| AC-4, AC-5 | Écrit. L'adresse porte l'exercice seulement quand deux sont ouverts |
| AC-6 | Écrit pour les écrans déjà sur la base : valider une balance, figer ou rouvrir une liasse, clore ou rouvrir un mois redisent toujours l'exercice. Restent, après les fusions : dépôt, export et classeur (#211, #213), caisse, comptabilité et clôture de l'exercice (STORY-1468), échéances (#240), à valider (#215) |
| AC-7 | Écrit pour les factures, les photos de cahier, la recette et la dépense saisies à la main, le relevé bancaire, l'import Sage et la saisie directe. Restent l'import d'écritures (FE-169) et le relevé d'opérateur : leurs écrans sont dans d'autres piles |
| AC-8, AC-9 | Affichage écrit : l'exercice accompagne les axes et les règles d'affectation, les refus sont dits en clair, le portefeuille nomme le second exercice |

**Choix confirmés par l'arbitre le 30/12**
1. Exercice clos dans l'adresse : refusé en comptabilité, consultable dans le Bilan, signalé au-dessus de la fiche du dossier.
2. Chaque onglet garde son exercice, même si un autre onglet en change.
3. Changer d'exercice ou de dossier remet l'écran à neuf. Si une saisie n'est pas enregistrée, une fenêtre le demande d'abord ; rester est le premier bouton.
4. Une règle du cabinet essayée sur un dossier qui a deux exercices ouverts l'est sur le plus ancien, et le résultat le dit.
5. Choisir au Bilan la balance de l'autre exercice change l'exercice de travail, et l'écran le dit.
6. Si les exercices ne se lisent pas, l'écran s'arrête et propose de réessayer.
7. Import Sage et saisie directe proposent les dates de l'exercice de travail, plus l'année civile, même avec un seul exercice ouvert.

**Défaut trouvé et corrigé au passage** : la suggestion de régime de la balance attend les dates d'un exercice. L'écran ne les envoyait pas, le service refusait toujours, et l'écran n'en disait rien. Elle est maintenant demandée pour l'exercice de travail ; un échec se dit, et le régime réel appliqué faute de balance n'est plus montré comme un avis.

**Limites connues** : le bouton « Précédent » du navigateur et les liens du menu qui changent de page ne posent pas la question de la saisie perdue.

## Pas 2, les écrans (A, 30/12)

Front #246 (au-dessus de #245) et #247 (caisse, au-dessus de #246 et de #232), en brouillon. Contrats : comptabilité #98, balance #239. Maquette : même banc d'essai, boutons « Pas 2 ». Rien n'est livré, et les essais d'écran restent à jouer.

| AC | Où en est l'écran |
|:--:|---|
| AC-11 | Écrit pour la clôture du mois (#246), la caisse et le mobile money (#247). La part reprise se montre à part ; des soldes impossibles à calculer ne sont jamais montrés comme nuls. Le grand livre, les comptes de tiers et la balance âgée les disent dans leurs écrans (STORY-1473, #248) |
| AC-12 | Rien à faire à l'écran : l'avis disparaît quand le service rend des soldes définitifs |
| AC-13 | Les lettrages proposés disent que les factures de 2026 se lettreront après sa clôture. Reste le reporting du dirigeant (#150) |
| AC-14 | Écrit : « Balances » et « À-nouveaux » signalent que 2026 a changé ; « À-nouveaux » montre les comptes et refait la reprise, aperçu d'abord |
| AC-15 | Un mois clos redit les soldes qu'il montrait. Reste le mois clos du reporting (#150) |

**Choix arbitrés le 31/12**
1. L'écran « À-nouveaux » surveille tous les exercices ouverts, pas seulement celui où l'on travaille : la personne qui corrige 2026 voit que 2027 est à reprendre. Gardé.
2. « Refaire la reprise » lance l'aperçu ; l'enregistrement reste un second geste. Gardé ; avant d'enregistrer, l'écran nomme l'exercice et dit que rien n'est fait sans confirmation.
3. Une lecture en échec se dit partout. **Changé** : le rappel de la liste des balances ne se tait plus, il dit qu'il n'a pas pu vérifier, avec « Réessayer ».
4. Le tableau montre huit comptes, puis les autres à la demande. Gardé. Ce tableau n'a pas de ligne de total : le service n'en rend pas.

**Défaut évité dans la caisse** : l'aperçu « jamais négatif » partait du seul solde d'ouverture. Avec une reprise provisoire, il aurait refusé à tort les sorties d'une caisse pleine.

## À vérifier avant le code

- Ce que lisent la relance et l'âge des créances pour dire « impayé » (AC-13).
- Acomptes d'impôt et déficits de 2027 calculés depuis un impôt 2026 pas encore validé : comment les services fiscal et bilan le disent aujourd'hui.
- Balances mensuelles de 2027 publiées vers la balance : soldes d'ouverture provisoires joints et signalés, ou mouvements seuls (AC-15).
- Contrôles d'installation (balance et fiscal, `instance-c13`) : ils signaleront un paquet fiscal 2027 absent dès l'ouverture de 2027 ; le message doit rester un avertissement.
- La démonstration clôt l'exercice ouvert avant d'en ouvrir un autre : à changer pour montrer deux années.

## Liens

STORY-355, 970, 1147 (règles remplacées ou complétées) ; 1435, 1436 (exercices nommés par leur identifiant et leurs dates) ; 1437 ; 1438 ; 1391 (`GET /dossiers/:id/exercices`).
