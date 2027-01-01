# STORY-1483 : changer le dirigeant d'une installation en service

Status: ready-for-dev (groupe A) — fiche écrite le 2027-01-01 **avant le code**, arbitrée le même jour par Fable (« Arbitrage », plus bas).

**Nature :** manque, et une faille à fermer. **Complexité :** moyenne.
**Dépôts :** `prospera-plateforme` (contrats), `centrale-service`, `admin-panel` (BFF) et la console. Un ajout dans `prospera-auth-service`, `platform-catalog-service`, `agent-instance` et la coque (AC-13, la retenue de 7 jours, le bandeau).
**Propriétaire :** A. **À lire après STORY-1406**, dont elle reprend la table des ordres, les deux personnes, les courriers au contrat et le second appel.
**Dépend de :** 1405 (auth et l'agent appliquent le dirigeant signé), 1406, 1434 (les adresses du contrat). **Avant le premier client.**
**Demandes à un autre groupe (D) :** un modèle de courrier dans `prospera-notification-service` ; dans `prospera-ia-service`, refuser de relever le plafond d'un associé pendant la retenue, et laisser le baisser.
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
4. Sur place, 1405 fait le reste, avis à l'ancien dirigeant compris. L'ancien perd ses pouvoirs aussitôt. **Pendant 7 jours, le nouveau peut fermer, pas ouvrir**, et un bandeau le dit à toutes les personnes connectées.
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
| AC-17 | Une installation dont le dirigeant n'a jamais été enregistré en reçoit un par le même geste, à deux personnes, avec la même retenue | essai |
| AC-18 | ⛔ **La retenue.** Pendant 7 jours, un dirigeant posé par ce geste ne nomme ni ne retire un administrateur de l'installation, ne désigne personne, ne lève aucune suspension, ne donne aucun accord réservé au dirigeant qui ouvre un accès ou un droit, et ne compte pas parmi les deux personnes d'une ouverture de l'espace réel | un essai et une faute volontaire **par geste refusé** de la liste |
| AC-19 | Pendant la retenue, il **coupe l'assistance, refuse, arrête, retire** ; sa connexion arrête une nomination de 1406 | un essai **par geste permis** de la liste |
| AC-20 | **Les 7 jours partent du moment où l'installation applique le changement et envoie ses avis**, pas de la première connexion du nouveau dirigeant. Un état signé plus récent qui nomme la même personne ne les fait pas repartir. Personne ne les raccourcit, Money Vibes non plus | essai : un dirigeant attendu qui entre au huitième jour n'attend pas |
| AC-21 | Le **premier** dirigeant d'une installation, enregistré à sa naissance, n'est pas retenu : il compte à l'ouverture de l'espace réel | essai |
| AC-22 | Le refus dit les deux dates (« Textes ») | essai |
| AC-23 | **Le bandeau** pendant ces 7 jours, pour toute personne connectée de l'organisation, servi par auth comme celui de 1406, sans bouton ni lien. Jamais pour un client du cabinet | essai |

## Choix faits par A

- **Pas d'ordre signé de plus.** L'état voulu signé porte déjà le dirigeant, et 1405 sait l'appliquer. Ce geste écrit donc dans le registre de la centrale ; l'agent, le catalogue et auth ne reçoivent aucun document neuf.
- **Les droits existants suffisent** : `centrale:naissance:preparer` prépare et retire, `centrale:naissance:approuver` approuve et refuse, comme 1406.
- **Pas de délai pour écarter l'ancien** (arbitrage du 26/12, 1405, point 3) : un délai lui laisserait ses pouvoirs. **Mais 7 jours de retenue pour le nouveau** (arbitrage du 01/01, point 1).
- **Une erreur se corrige par un nouveau changement** : rien à arrêter, puisqu'il n'y a pas d'attente. Remettre l'ancien suit le même chemin. Le bandeau et le courrier disent comment contester.

## Arbitrage (Fable, 01/01/2027, par délégation de l'utilisateur)

Texte entier : `_passation-groupe-A/arbitrage-1483.md`.

**1. Sept jours de retenue sur le nouveau dirigeant.** Le dirigeant enregistré nomme les administrateurs de l'installation : sans retenue, une fausse demande ferait tout de suite ce que 1406 fait attendre 7 jours. La règle est « il peut fermer, pas ouvrir » (AC-18 à AC-22). Un geste que l'arbitrage n'a pas nommé suit la même règle.

- L'ancien dirigeant perd ses pouvoirs aussitôt. Les personnes qu'il avait désignées sont suspendues, sauf celles que Money Vibes maintient une par une (AC-4).
- **Ce que la retenue ne ferme pas** : un faux changement écarte quand même le vrai dirigeant. Ce qui le protège : deux personnes de Money Vibes, deux rappels au numéro du contrat, le courrier aux adresses du contrat, l'avis de 1405 à son compte, le bandeau. Il se répare par un nouveau changement.

**2. Le courrier aux adresses du contrat dit le nom, pas l'adresse**, sans lien (« Textes »). L'AC-7 est confirmé.

**3. L'identifiant d'un compte qui existe déjà.** Money Vibes prépare sans lui. Si l'installation répond que l'adresse a déjà un compte, elle rend son identifiant, et la console le préremplit dans un **nouveau** changement, qui garde toute la règle : deux personnes, le second appel (AC-8), ses propres 7 jours. Jamais posé d'office (AC-13).

### Les gestes du dirigeant, lus dans le code

Liste complète, avec fichier et ligne : `_passation-groupe-A/1483/gestes-du-dirigeant.md`. Trois services les jugent : auth, l'agent et ia ; le catalogue compte les personnes de l'ouverture. Aucun dans cabinet ni dossier. Ce que la lecture impose au code :

- **Une date à part dans auth.** `dirigeantSigne.depuis` repart à la première connexion d'un dirigeant attendu (`dirigeant-signe.service.ts`) : il ne peut pas porter les 7 jours. Avec une date gardée, auth connaît les deux dates de la phrase du refus.
- **Savoir que le changement a eu lieu en service.** auth reçoit le même état signé à la naissance et lors d'un changement : sans un signe de plus, le premier dirigeant serait retenu (AC-21).
- **L'agent doit recevoir cette date.** Il juge les consentements, les désignations et les sorties de données d'après l'état signé seul. Tant qu'il ne l'a pas, il refuse d'ouvrir.
- **Retirer un consentement demande aujourd'hui un droit que le nouveau dirigeant n'a pas**, et qu'il ne peut pas se donner pendant la retenue. Pour retirer et refuser, l'agent doit admettre le dirigeant enregistré sans ce droit, comme pour couper l'assistance. Recommandation de A, à confirmer.
- **Relever et baisser le plafond des agents d'un associé** passent par la même route d'ia : seule la montée est refusée.

À confirmer par Fable avant le code : la fin de cette liste (« À montrer à Fable »).

### Textes, au mot près

**Le refus**, dans l'application du client :
> Vous êtes enregistré comme dirigeant depuis le {date}. Ce geste vous sera ouvert le {date}.

**Le bandeau** :
> À la demande de votre entreprise auprès de Money Vibes, le compte de {personne} est enregistré comme celui du dirigeant depuis le {date}. Si cela vous surprend, prévenez un administrateur de votre organisation.

**La console**, quand l'adresse a déjà un compte :
> Le dirigeant attendu a déjà un compte à cette adresse. Préparez un nouveau changement : ce compte y est déjà indiqué.

**Le courrier aux adresses du contrat.** Objet : « Le dirigeant enregistré dans Prospera change pour {client} »
> Bonjour,
>
> Le {date}, à la demande de {client}, Money Vibes a enregistré {personne} comme dirigeant dans Prospera.
>
> Le compte du dirigeant d'avant ne donne plus les accords réservés au dirigeant. Pendant 7 jours, le nouveau dirigeant ne peut ni nommer ni retirer un administrateur de l'installation, ni donner de nouveaux droits.
>
> Si cette demande ne vient pas de l'entreprise, ou si vous avez un doute, dites-le à Money Vibes aux coordonnées de votre contrat.
>
> Ce message ne contient aucun lien.

En anglais. Objet : « The registered director in Prospera is changing for {client} »
> Hello,
>
> On {date}, at the request of {client}, Money Vibes registered {personne} as director in Prospera.
>
> The previous director's account no longer gives the approvals reserved for the director. For 7 days, the new director can neither appoint nor remove an administrator of the installation, nor grant new rights.
>
> If this request does not come from the company, or if you have any doubt, tell Money Vibes using the details in your contract.
>
> This message contains no link.

- Sans dirigeant d'avant (AC-17) : la première phrase du deuxième paragraphe est ôtée.
- Nom du client non lu : « de votre entreprise », « pour votre installation ».

### À rendre à l'utilisateur

- Un nouveau dirigeant légitime attend 7 jours avant de nommer un administrateur ou de donner un accord qui ouvre. S'il n'y a plus aucun administrateur, l'installation continue de servir, mais ses gestes d'administration attendent. C'est le prix de la sûreté ; à lui de dire s'il le refuse.
- Chaque changement prend deux personnes de Money Vibes et deux rappels.

### Au juriste

- Qui, dans l'entreprise, peut demander de changer le dirigeant enregistré, et avec quelle pièce (déjà posé par 1405 et 1406).
- Phrase de travail, à valider, pour le contrat : « Le changement du dirigeant enregistré est demandé par écrit par l'entreprise et confirmé par deux rappels de Money Vibes au numéro du contrat. Pendant sept jours, le nouveau dirigeant ne peut pas nommer d'administrateur ni donner de nouveaux droits. »

## À vérifier en écrivant

- Qui se sert encore de `dgEnregistre` dans `PUT …/contrat-client` : semis de démarrage, scripts d'installation, essais.
- `dirigeantsQuittes` sert à empêcher qu'un changement d'organisation ouvre le même détour. Une fois l'AC-9 tenu, voir s'il sert encore.
- Un changement approuvé pendant qu'un contact est en cours : l'état suivant doit le porter.

## Ordre

Après la fusion de 1405 et de 1406. Confirmation de la liste des gestes, maquettes (console, et le bandeau et le refus dans la coque), puis plateforme, centrale, auth, catalogue et agent, ia, BFF, console, coque.
