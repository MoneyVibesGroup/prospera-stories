# STORY-1483 : changer le dirigeant d'une installation en service

Status: ready-for-dev (groupe A) — fiche écrite le 2027-01-01 **avant le code**.

**Nature :** manque, et une faille à fermer. **Complexité :** moyenne.
**Dépôts :** `prospera-plateforme` (contrats), `centrale-service`, `admin-panel` (BFF) et la console. Un ajout court dans `prospera-auth-service`, `platform-catalog-service` et `agent-instance` (AC-13, et le point 1 « À arbitrer »).
**Propriétaire :** A. **À lire après STORY-1406**, dont elle reprend la table des ordres, les deux personnes, les courriers au contrat et le second appel.
**Dépend de :** 1405 (auth et l'agent appliquent le dirigeant signé), 1406, 1434 (les adresses du contrat). **Avant le premier client.**
**Demande à un autre groupe :** un modèle de courrier dans `prospera-notification-service` (D).
**Ancrage :** AD-7, AD-9, AD-13, AD-22 ; EPIC-148.

---

## Pourquoi

Le dirigeant d'une entreprise part ou change. Sur une installation chez le client, Prospera doit suivre : c'est lui qui donne les accords réservés au dirigeant et qui peut nommer un administrateur de l'installation. Aujourd'hui, **aucun geste de Money Vibes ne peut en enregistrer un autre**. Une entreprise dont le dirigeant est parti n'a pas d'issue.

## L'état réel (lu dans le code le 01/01/2027, têtes de STORY-1406 ; preuve : `_passation-groupe-A/1406/preuve-dirigeant.test.ts`)

**Le geste n'existe pas**

- `PUT …/contrat-client` avec un autre dirigeant répond `409 DIRIGEANT_DEJA_ENREGISTRE` (`poserLeContratClient`, `src/ordres.ts`).
- Un nouvel ordre de naissance au nom du successeur n'y change rien : `noterLeDirigeant` réécrit toujours l'identifiant du **premier** administrateur, donc le même compte.

**Un détour existe, et c'est une faille**

1. Un ordre de naissance « cette personne n'est pas le dirigeant », approuvé à deux, **efface** le dirigeant enregistré, dès l'approbation, même si le client refuse ensuite l'ordre.
2. Plus personne n'est enregistré : `PUT …/contrat-client` accepte alors **n'importe quel compte**, et **une seule personne** suffit.
3. L'état signé suivant le porte à l'installation : auth et l'agent l'appliquent.

Le second geste ne demande ni rappel, ni demande écrite. Il n'a pas d'écran : le BFF n'a aucune route vers lui. Le droit `centrale:contrat:tenir` suffit.

**Le README de la centrale dit faux** : « le suivant vient d'un ordre de naissance, approuvé par une seconde personne ». Le même commentaire est dans `src/ordres.ts`.

## Ce que 1405 et 1383 font déjà (à ne pas refaire)

| Story | Fait déjà | Ne fait pas |
|---|---|---|
| **1405** | L'état voulu signé qui nomme un autre dirigeant arrive dans auth, revérifié par le catalogue. Compte actif : posé, l'ancien retiré, en une fois. Pas encore de compte : **dirigeant attendu**, plus personne n'est dirigeant, et il est posé à sa première connexion. L'ancien, le nouveau et les administrateurs reçoivent un avis. Les personnes désignées par l'ancien sont suspendues, sauf celles que l'état nomme. L'agent dit où il en est (`supervision.dirigeant`) | Aucun geste à la centrale. Aucun écran. La centrale et le BFF ne lisent pas `supervision.dirigeant`. ⚠ Le motif annoncé par sa fiche (« cette adresse a déjà un compte ») **n'est pas écrit** : auth répond `ATTENDU` tout court |
| **1383** | L'ouverture de l'espace réel exige deux personnes entrées ; le dirigeant enregistré peut être l'une des deux. L'écran du client dit quand il n'a pas de compte actif | Ne nomme ni ne change le dirigeant |
| **1434** | Change les **adresses** du contrat, dont celle du dirigeant, à deux personnes | Une adresse n'est pas un compte : changer l'une ne change pas l'autre |
| **1406** | Nomme un administrateur, après 7 jours | Ne change pas le dirigeant |

## Le parcours

1. L'entreprise écrit à Money Vibes. Une personne **rappelle au numéro du contrat signé**, puis prépare le changement à la console : le nouveau dirigeant, son compte s'il en a déjà un, qui garde le droit de consentir, qui l'a demandé, la référence de la demande écrite.
2. Une **autre** personne compare au contrat, rappelle elle aussi, et approuve.
3. La centrale enregistre le nouveau dirigeant et écrit aussitôt aux adresses du contrat. L'état signé suivant part à l'installation.
4. Sur place, 1405 fait le reste, avis à l'ancien dirigeant compris.
5. La console dit où en est l'installation : enregistré, attendu, refusé.
6. La console rappelle de corriger l'adresse du dirigeant au contrat, si elle est encore celle de l'ancien (1434).

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Un geste à la centrale nomme un autre dirigeant pour une installation en service : **préparer, approuver, refuser, retirer**. Qui a préparé n'approuve pas et ne refuse pas ; seule cette personne retire ; l'approbation porte l'empreinte de ce qui a été lu | un essai par refus, fautes volontaires |
| AC-2 | La préparation exige : nom, prénom et adresse du nouveau dirigeant ; qui l'a demandé ; la référence de la demande écrite ; le rappel fait **au numéro du contrat signé**, jamais à celui de la demande | un essai par champ |
| AC-3 | **Le nouveau dirigeant a déjà un compte** dans l'organisation : on donne l'identifiant de ce compte. Sinon la centrale en crée un neuf. Dans les deux cas l'état porte l'empreinte de son adresse, ⛔ jamais son nom ni son adresse | essais ; état signé relu |
| AC-4 | Les personnes qui gardent le droit de consentir (`designesMaintenus`) se disent une par une. Aucune par défaut | essai |
| AC-5 | À l'approbation, le changement est écrit en une fois, avec qui, quand, l'ancien et le nouveau compte. Deux approbations en même temps : une seule passe | essai |
| AC-6 | **L'ancien dirigeant est avisé** : par 1405 sur son compte, et par la centrale à l'adresse du contrat **telle qu'elle est au moment d'approuver**. Le responsable informatique reçoit le même courrier. Un seul si les adresses sont la même ; un envoi manqué repart à chaque tour | essais |
| AC-7 | Le courrier `compte-du-dirigeant` (1434) ne part pas en plus pour ce changement : il dirait la même chose, à la même adresse | essai |
| AC-8 | **Le second appel est toujours exigé** de la personne qui approuve, et jugé par la centrale : `409 RAPPEL_A_CONFIRMER` sinon | essai, faute volontaire |
| AC-9 | ⛔ **Le détour est fermé.** `PUT …/contrat-client` n'enregistre ni ne change plus aucun dirigeant, même s'il n'y en a aucun : `409`. Un dirigeant ne vient que d'un ordre de naissance, ou de ce geste. Relire les essais de 1199, 1434 et 1466 qui s'en servaient | le détour de la preuve, rejoué, est refusé à chaque étape |
| AC-10 | ⛔ Sur une installation en service, **un ordre de naissance ne touche plus au dirigeant** : ni effacé, ni remplacé | essai |
| AC-11 | Un changement à la fois. Préparé depuis trente jours, il finit avant toute lecture et tout geste (règle de 1434) | essai |
| AC-12 | Refusé, en le disant : contrat fini, contrat absent, espace réel pas ouvert (l'ordre de naissance corrige encore), agent antérieur à 0.25.0, même dirigeant que l'actuel | un essai par refus |
| AC-13 | La centrale garde et montre `supervision.dirigeant`. **Le dirigeant attendu a déjà un compte à cette adresse, sous un autre identifiant** : sans rien dire, il resterait attendu pour toujours. auth le dit, le catalogue et l'agent le relaient, et la console propose de préparer un nouveau changement avec le bon compte. ⛔ Jamais posé d'office | essai par état, d'un bout à l'autre |
| AC-14 | Après la fin, la centrale oublie le nom et l'adresse du nouveau dirigeant ; il reste les comptes, les dates et la référence de la demande. Ni nom ni adresse au journal | essai |
| AC-15 | L'Assistance lit où en est le changement, sans la personne ni son adresse | essai |
| AC-16 | Le README de la centrale et les commentaires de `src/ordres.ts` disent la vraie règle | relecture |
| AC-17 | Une installation dont le dirigeant n'a jamais été enregistré en reçoit un par le même geste, à deux personnes | essai |

## Choix faits par A

- **Pas d'ordre signé de plus.** L'état voulu signé porte déjà le dirigeant, et 1405 sait l'appliquer. Ce geste écrit donc dans le registre de la centrale ; l'agent, le catalogue et auth ne reçoivent aucun document neuf.
- **Les droits existants suffisent** : `centrale:naissance:preparer` prépare et retire, `centrale:naissance:approuver` approuve et refuse, comme 1406.
- **Pas de délai avant l'effet** : arbitrage de Fable du 26/12 (1405, point 3). Un délai laisserait ses pouvoirs à un dirigeant écarté.
- **Une erreur se corrige par un nouveau changement** : rien à arrêter, puisqu'il n'y a pas d'attente. Remettre l'ancien suit le même chemin.

## À arbitrer, avant le code

1. ⚠ **Ce geste contourne les 7 jours de 1406.** Le dirigeant enregistré peut donner le rôle d'administrateur de l'installation à une autre personne (`garde-de-l-installation.service.ts`, `peutNommer`). Une fausse demande qui change le dirigeant ferait donc tout de suite ce que 1406 fait attendre 7 jours. Recommandation : pas de délai sur le changement, mais **pendant 7 jours, un dirigeant posé par ce geste ne nomme pas d'administrateur de l'installation**. L'ancien perd ses pouvoirs aussitôt, et la fraude n'a plus d'intérêt. C'est un ajout dans auth.
2. Le texte du courrier aux adresses du contrat. Il part à une adresse que d'autres peuvent lire : dit-il le nom du nouveau dirigeant ? Recommandation : oui, comme 1406.
3. Comment Money Vibes connaît l'identifiant d'un compte qui existe déjà : aucun écran ne le montre. Recommandation : préparer sans lui ; si l'installation répond que l'adresse a déjà un compte (AC-13), elle donne aussi son identifiant, et la console le préremplit. C'est un identifiant de compte, sans nom ni adresse.

**À un juriste** (déjà posé par 1405 et 1406) : qui, dans l'entreprise, peut demander de changer le dirigeant enregistré, et avec quelle pièce.

## À vérifier en écrivant

- Qui se sert encore de `dgEnregistre` dans `PUT …/contrat-client` : semis de démarrage, scripts d'installation, essais.
- `dirigeantsQuittes` sert à empêcher qu'un changement d'organisation ouvre le même détour. Une fois l'AC-9 tenu, voir s'il sert encore.
- Un changement approuvé pendant qu'un contact est en cours : l'état suivant doit le porter.

## Ordre

Après la fusion de 1405 et de 1406. Arbitrage, maquette, puis plateforme, centrale, BFF, console.
