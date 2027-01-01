# STORY-1483 : changer le dirigeant d'une installation en service

Status: ready-for-dev (groupe A) — fiche écrite le 2027-01-01 **avant le code**, arbitrée le même jour par Fable (« Arbitrage », plus bas).

**Nature :** manque, et une faille à fermer. **Complexité :** moyenne.
**Dépôts :** `prospera-plateforme` (contrats), `centrale-service`, `admin-panel` (BFF) et la console. `prospera-auth-service` pour la retenue de 7 jours et le bandeau, la coque pour les montrer. Un relais dans `platform-catalog-service` et `agent-instance` (AC-13, la marque de l'AC-21), sans aucune retenue chez eux.
**Propriétaire :** A. **À lire après STORY-1406**, dont elle reprend la table des ordres, les deux personnes, les courriers au contrat et le second appel.
**Dépend de :** 1405 (auth et l'agent appliquent le dirigeant signé), 1406, 1434 (les adresses du contrat). **Avant le premier client.**
**Demandes à un autre groupe (D) :** un modèle de courrier dans `prospera-notification-service` ; dans `prospera-ia-service`, refuser de relever le plafond d'un associé pendant la retenue, et laisser le baisser (`_passation-groupe-A/1483/demande-D-plafonds.md`). Cette seconde demande ne bloque pas la story ; elle se fait avant le premier client.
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
| AC-17 | Une installation en service dont le dirigeant n'a jamais été enregistré en reçoit un par le même geste, à deux personnes, **avec la même retenue** (confirmé par Fable) | essai |
| AC-18 | ⛔ **La retenue, dans auth seul.** Pendant 7 jours, un dirigeant posé par ce geste ne nomme ni ne retire un administrateur de l'installation, et ne donne par aucun rôle un droit réservé (O1 à O10) ; il ne lit ni les personnes à qui donner ce rôle (O18), ni la liste nommée des associés (O19) | un essai et une faute volontaire **par geste** : O1 à O10, O18, O19 |
| AC-19 | Pendant la retenue, il **coupe l'assistance** (F1 à F3) et lit qui administre (F10) ; sa connexion arrête une nomination de 1406 (F9). **Ce qu'il tient d'un autre rôle, il le fait encore** : déjà administrateur de l'installation, il nomme et retire comme avant | un essai par geste permis dans auth ; un essai par geste de l'AC-18 pour une personne qui avait déjà ce pouvoir |
| AC-20 | **Les 7 jours partent du moment où l'installation applique le changement et envoie ses avis**, pas de la première connexion du nouveau dirigeant : auth garde cette date à part, et l'entrée du dirigeant attendu ne la change pas. Un état signé plus récent qui nomme la même personne ne les fait pas repartir. Personne ne les raccourcit, Money Vibes non plus | essai : un dirigeant attendu qui entre au huitième jour n'attend pas |
| AC-21 | ⛔ **Le premier dirigeant, posé à la naissance, n'est jamais retenu.** La retenue suit une marque, « changé en service », que la centrale écrit dans l'état signé pour ce geste seul. Sans marque (naissance, état d'une centrale antérieure) : aucune retenue | essai à la naissance, et avec un état sans marque ; faute volontaire |
| AC-22 | Le refus dit les deux dates (« Textes »), et seulement pour un geste vraiment refusé | essai |
| AC-23 | **Le bandeau** pendant ces 7 jours, pour toute personne connectée de l'organisation, servi par auth comme celui de 1406, sans bouton ni lien. Jamais pour un client du cabinet | essai |

## Choix faits par A

- **Pas d'ordre signé de plus.** L'état voulu signé porte déjà le dirigeant, et 1405 sait l'appliquer. Ce geste écrit donc dans le registre de la centrale ; l'agent, le catalogue et auth ne reçoivent aucun document neuf.
- **Les droits existants suffisent** : `centrale:naissance:preparer` prépare et retire, `centrale:naissance:approuver` approuve et refuse, comme 1406.
- **Pas de délai pour écarter l'ancien** (arbitrage du 26/12, 1405, point 3) : un délai lui laisserait ses pouvoirs. **Mais 7 jours de retenue pour le nouveau** (arbitrage du 01/01, point 1).
- **Une erreur se corrige par un nouveau changement** : rien à arrêter, puisqu'il n'y a pas d'attente. Remettre l'ancien suit le même chemin. Le bandeau et le courrier disent comment contester.

## Arbitrage (Fable, 01/01/2027, par délégation de l'utilisateur)

Texte entier : `_passation-groupe-A/arbitrage-1483.md`.

**1. Sept jours de retenue sur le nouveau dirigeant.** Le dirigeant enregistré nomme les administrateurs de l'installation : sans retenue, une fausse demande ferait tout de suite ce que 1406 fait attendre 7 jours. La règle est « il peut fermer, pas ouvrir » (AC-18 à AC-22). Le complément du même jour la ramène à auth (plus bas).

- L'ancien dirigeant perd ses pouvoirs aussitôt. Les personnes qu'il avait désignées sont suspendues, sauf celles que Money Vibes maintient une par une (AC-4).
- **Ce que la retenue ne ferme pas** : un faux changement écarte quand même le vrai dirigeant. Ce qui le protège : deux personnes de Money Vibes, deux rappels au numéro du contrat, le courrier aux adresses du contrat, l'avis de 1405 à son compte, le bandeau. Il se répare par un nouveau changement.

**2. Le courrier aux adresses du contrat dit le nom, pas l'adresse**, sans lien (« Textes »). L'AC-7 est confirmé.

**3. L'identifiant d'un compte qui existe déjà.** Money Vibes prépare sans lui. Si l'installation répond que l'adresse a déjà un compte, elle rend son identifiant, et la console le préremplit dans un **nouveau** changement, qui garde toute la règle : deux personnes, le second appel (AC-8), ses propres 7 jours. Jamais posé d'office (AC-13).

### Les gestes du dirigeant, lus dans le code

Liste complète, avec fichier et ligne (O1 à O19 ouvrent, F1 à F10 ferment) : `_passation-groupe-A/1483/gestes-du-dirigeant.md`. Arbitrée geste par geste (complément d'`arbitrage-1483.md`).

**Dans cette story, la retenue se juge dans auth, et seulement là** : O1 à O10, O18, O19. Cela ferme le contournement de 1406 : nommer, retirer, et tous les chemins par les rôles.

**Ce qui sort de cette story :**

| Gestes | Pourquoi, et où cela va |
|---|---|
| O11 à O15, F4 à F6 : consentements, personnes désignées, sorties de données (agent) | Aucune route ni aucun écran ne les dépose aujourd'hui. Voir la condition ci-dessous |
| O17 : compter parmi les deux personnes d'une ouverture de l'espace réel (catalogue) | Retiré : deux personnes de Money Vibes gardent déjà chaque ouverture |
| O16 : fixer ou relever le plafond des agents d'un associé (ia) | Demande à part au groupe D, avant le premier client. Baisser (F7, F8) reste permis |

⛔ **Condition laissée à la story qui ouvrira les routes de l'agent** (consentements, désignations, sorties de données). Elle devra, avant d'ouvrir la première :
1. **porter la retenue** : pendant les 7 jours, refuser O11 à O15 à un dirigeant changé en service, d'après la date d'auth et non une date à elle ; O12, redonner un consentement plus bas, ouvre aussi ;
2. **admettre le dirigeant enregistré sans le droit `instance:consentement:donner` pour retirer ou refuser** (F4 à F6), comme l'agent le fait déjà pour couper l'assistance. Sans cela « il peut fermer » serait faux : aucun rôle publié ne porte ce droit, et il ne peut pas se le donner pendant la retenue ;
3. laisser agir une personne **déjà désignée** avant le changement.

Ce que la lecture impose au code :

- **Une date à part dans auth.** `dirigeantSigne.depuis` repart à la première connexion d'un dirigeant attendu (`dirigeant-signe.service.ts`) : il ne peut pas porter les 7 jours. Avec une date gardée, auth connaît les deux dates de la phrase du refus.
- **La marque « changé en service » dans l'état signé.** auth reçoit le même état signé à la naissance et lors d'un changement : sans elle, le premier dirigeant serait retenu (AC-21). Le catalogue et l'agent la relaient à auth, sans s'en servir. Elle reste dans les états suivants tant que le dirigeant est le même.
- **La retenue ne porte que sur ce qu'il tient du titre de dirigeant.** `peutNommer` répond oui à un administrateur de l'installation comme au dirigeant : la retenue n'ôte que la seconde raison (AC-19). Même règle pour les rôles.
- **Suspendre un compte** reste un pouvoir de l'administrateur de l'organisation, tenu avant le changement : rien à changer.
- **auth rend la retenue dans `GET /moi/droits`**, pour ia : le champ est décrit dans la demande à D.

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
- Un agent ou un catalogue plus ancien accepte-t-il un état signé qui porte la marque ? Sinon, la version minimale de l'AC-12 monte.
- Un changement approuvé pendant qu'un contact est en cours : l'état suivant doit le porter.

## Ordre

Après la fusion de 1405 et de 1406. Maquettes (console, et le bandeau et le refus dans la coque), puis plateforme, centrale, auth, catalogue et agent (relais seulement), BFF, console, coque. ia suit à part, chez D.
