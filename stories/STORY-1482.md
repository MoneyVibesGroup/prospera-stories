# STORY-1482 : une alerte de l'installation prévient quelqu'un

Status: in-progress (groupe A). Centrale, courriers, BFF et console écrits le 2027-01-01, cinq PR en brouillon ; types, suites entières et vraie pile pas encore joués. Arbitrée par Fable le 2027-01-01, par délégation de l'utilisateur.

⚠ **Tant que les PR ne sont pas fusionnées, ces alertes ne partent à personne** : ni au client, ni à Money Vibes. Elles se voient seulement dans la console, si quelqu'un l'ouvre.

**Nature :** manque. **Complexité :** moyenne. **Dépôts :** centrale-service, prospera-notification-service, admin-panel (BFF) et console pour AC-6. prospera-plateforme : rien à changer.
**À livrer avant la première installation, dans la V1** (Fable, 31/12, `arbitrage-1434.md`).
**Suite de :** STORY-1374 (les adresses d'une instance), STORY-1434 (les deux adresses du client), STORY-1433 (les courriers d'alerte).

---

## Constat, dans le code de la centrale (`MNV-1434-contacts-du-client`)

- `src/adresses.ts`, `noterLesAdresses` : l'alerte s'ouvre avec `envois: []`. Aucune ligne n'est écrite dans `envois_d_alerte`.
- `src/registre.ts`, `envoisAFaire` : seules ces lignes partent. Et aucun de ses trois appels (`supervision.ts`, `maintenance.ts`, `reel-ferme.ts`) ne nomme une alerte d'adresse.
- notification-service n'a aucun modèle de courrier pour elles.
- STORY-1374 renvoyait ce courrier à STORY-1434, dont la fiche n'en dit rien.

| Code | Ce qui se passe | Aujourd'hui |
|---|---|---|
| `CERTIFICAT_NON_RENOUVELE` | le certificat finit dans moins de 21 jours, l'agent n'a pas pu le refaire | alerte à la console, aucun courrier |
| `CERTIFICAT_DU_CLIENT_REFUSE` | celui du client est fini ou ne va plus ; celui de l'instance reprend | pareil |
| `CERTIFICAT_ABSENT` | aucun certificat servi | pareil |
| `AUTORITE_ILLISIBLE` | l'autorité de l'instance ne se lit plus | pareil |
| `ROUTES_REFUSEES`, `ROUTES_NON_CONFIRMEES` (au deuxième contact) | les adresses ne sont plus servies comme prévu | pareil |
| `CERTIFICAT_DU_CLIENT_FINIT` | celui du client finit dans moins de 30 jours | avertissement à la console, aucun courrier |
| `AUTORITE_A_INSTALLER` | une nouvelle autorité est à installer sur les postes | avertissement à la console, aucun courrier |

`ECART_SONDE` et `CENTRALE_MUETTE` (`src/supervision.ts`) s'ouvrent aussi avec `envois: []` : même défaut, même correction, dans cette story.

## Risque

- Le certificat du client finit un jour connu d'avance. Ce jour-là, chaque poste affiche un avertissement du navigateur, et personne n'a été prévenu.
- Un certificat qui ne se refait pas laisse 21 jours pour agir. Ils passent sans que personne le sache si la console n'est pas ouverte.
- Après un avertissement, les personnes prennent l'habitude de passer outre : c'est ce qu'attend une fausse page de connexion.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Chaque alerte écrit ses envois à l'ouverture, aux destinataires du tableau « Qui est prévenu ». Le client : le responsable informatique ; sans adresse, le dirigeant (règle de STORY-1434). Money Vibes : le destinataire interne des alertes de STORY-1433 |
| AC-2 | `CERTIFICAT_DU_CLIENT_FINIT` prévient aussi, 30 jours avant ; `AUTORITE_A_INSTALLER` aussi, avec ce qu'il y a à installer |
| AC-3 | Un épisode, un courrier par personne : redit à chaque contact, il ne repart pas. Un seul rappel à 7 jours de la fin, pour `CERTIFICAT_DU_CLIENT_FINIT` et `CERTIFICAT_NON_RENOUVELE`, si l'alerte est encore ouverte |
| AC-4 | L'adresse se lit au moment de l'envoi. Sans adresse ce jour-là, le courrier part quand il y en a une, si l'alerte est encore ouverte |
| AC-5 | Le courrier dit ce qui se passe, la date, qui doit agir et quoi faire ; ni lien, ni nom d'hôte, ni code. Français et anglais |
| AC-6 | La console dit, par destinataire, parti, non parti ou pas su ; jamais « reçu ». Les alertes dont un courrier n'est pas parti passent en tête (règle de 1433) |
| AC-7 | Alerte levée avant l'envoi : aucun courrier. Une alerte déjà ouverte le jour de la mise en service envoie le sien une fois |
| AC-8 | Aucune adresse dans un journal, un message d'erreur ou un événement |
| AC-9 | Le commentaire de `src/adresses.ts` et le README de la centrale disent la nouvelle règle |
| AC-10 | Un essai échoue si un code d'alerte s'ouvre sans envoi et sans raison écrite |

## Qui est prévenu

| Code | À l'ouverture | Au rappel, 7 jours avant la fin |
|---|---|---|
| `CERTIFICAT_DU_CLIENT_FINIT` | le client et Money Vibes | les mêmes |
| `CERTIFICAT_DU_CLIENT_REFUSE`, `AUTORITE_A_INSTALLER` | le client et Money Vibes | aucun |
| `CERTIFICAT_NON_RENOUVELE` | Money Vibes | le client et Money Vibes ; si rien n'est parti au client avant la fin, un seul courrier « a fini le » |
| `CERTIFICAT_ABSENT`, `AUTORITE_ILLISIBLE`, `ROUTES_REFUSEES`, `ROUTES_NON_CONFIRMEES`, `ECART_SONDE` | Money Vibes | aucun |
| `JAMAIS_VUE` (nature ajoutée, voir « Le silence ») | Money Vibes | aucun |
| `CENTRALE_MUETTE` | personne : ouverte et levée au même contact, elle dirait une panne passée | aucun |

Les textes français sont arrêtés : `_passation-groupe-A/arbitrage-1434.md`, second complément du 01/01/2027, partie B, corrigé par le troisième complément, partie A, le quatrième et le cinquième. L'anglais au client est confirmé par Fable.

## Ce que le code a prouvé (01/01/2027)

Lignes de code et phrases : `_passation-groupe-A/1482/a-confirmer.md`.

- **Autorité** : elle se prend par une commande de l'agent, sur la machine. Aucun écran ne la donne, aucune pièce ne peut être jointe.
- **Empreinte de l'autorité** : Money Vibes ne peut pas la lire de son côté. La comparer à voix haute ne s'écrit donc pas dans le guide.
- **`AUTORITE_ILLISIBLE`** : les certificats de l'installation ne se renouvellent plus. La phrase est juste.
- **`ROUTES_*`** : après un refus, les adresses d'avant servent encore ; sans réponse, on ne sait pas. Les deux titres et les deux corps le disent maintenant.
- **`FIN_DE_MAINTENANCE`** (STORY-1195) : la centrale la date d'un jour, sans heure. La console lisait alors toute la liste des alertes comme illisible. Corrigé au BFF ; le dernier jour compte en entier.

### Le silence

- Sans adresse de responsable informatique, le courrier du silence va déjà au dirigeant : rien à corriger, un essai le garde.
- Une installation jamais vue n'ouvrait aucune alerte. Corrigé : `JAMAIS_VUE`, sept jours après l'approbation de sa première naissance, à Money Vibes seule. Elle se lève au premier contact. Une installation sans naissance approuvée n'alerte pas.

## Ce qui est écrit

| Dépôt | PR (brouillon) | Contenu |
|---|---|---|
| centrale-service | #34, sur #33 | AC-1 à AC-4, AC-7 à AC-10, `JAMAIS_VUE`. Les envois passent par ceux de 1433, au tour horaire |
| prospera-notification-service | #131, sur #129 | AC-5 : dix modèles, français et anglais |
| prospera-admin-panel-service | #90, sur #89 | AC-6 : le nom de chaque alerte, l'ordre, la fin du certificat, à qui va le courrier |
| frontend-admin-panel | #89, sur #88 | AC-6 : les phrases. Aucune vue ne change de forme |

Le contrat de la plateforme ne change pas : `GET /api/centrale/v1/alertes` rend déjà les envois par destinataire.

**Ordre de mise en service** : la centrale peut passer avant les courriers, un courrier inconnu est rejoué. La console passe avant le BFF, ou en même temps : une console d'avant montrerait des clés brutes.

## Choix tranchés par Fable

- Certificat du client refusé, et celui de l'installation n'a pas repris : un texte à part.
- Le certificat du client ne convient pas, sans être forcément fini : « ne peut pas servir : il est fini, pas encore valable, ou il ne couvre pas les deux adresses ». « N'est plus valable depuis le » ne part que pour une date de fin connue et passée (prouvé).
- Alerte ouverte à moins de sept jours de la fin : un seul courrier, pas de rappel.
- `ADRESSE_HORS_AUTORITE` n'écrit à personne. Raison écrite dans le code : « Un avertissement de la ligne du parc (STORY-1374) : aucune alerte ne s'ouvre. Hors du tableau arbitré des personnes prévenues. »
- `CERTIFICAT_NON_RENOUVELE` : l'écran et le courrier interne disent quand celui du client partira, ou qu'aucun ne part sans date de fin connue. La date se dit d'une seule façon, avant et après : « Fin de validité le ».
- `FIN_DE_MAINTENANCE` a sa phrase. Son courrier est dit « au client » : la console ne sait pas si l'adresse du dirigeant manque.

## Reste à trancher

Rien sur les textes. Les cas rares notés : `_passation-groupe-A/1482/a-confirmer.md`.

## Ce qui reste à d'autres

- A : le guide d'installation dit comment l'autorité se prend sur la machine.
- L'utilisateur : qui, chez Money Vibes, remet l'autorité par téléphone ; qui lit la boîte de Money Vibes qui reçoit ces alertes, et en combien de temps quelqu'un intervient. Aucun délai n'est promis dans un courrier.
- Le juriste : « Le client qui fournit son propre certificat en assure le renouvellement. »

## Preuves

Joué le 01/01/2027, à l'outil léger, sur les têtes réunies avec STORY-1406 :

| Dépôt | Essais, sans échec | Fautes volontaires, toutes vues |
|---|---|---|
| centrale | 16 fichiers, 454 essais, dont 66 de cette story | 77, et les 48 de STORY-1406 |
| notification | 1604, sur les quatre fichiers touchés | 20 |
| BFF | 189, 138 des routes du parc et 54 du contrat publié | 39, les 36 de STORY-1406 et 23 de STORY-1434 |
| console | 69 des phrases, 16 de la liste | 29 |

Après la dernière reprise de STORY-1406 (`remisLe`), seules les fautes de STORY-1406 et les deux d’`ordres.ts` ont été rejouées : elle ne touche pas les fichiers des autres.
Un contrôle compare les dépôts : 16 natures de la centrale, chacune a son nom au BFF et sa phrase à la console.
Pas joué : les types, eslint, Jest et Vitest réels, les suites entières, les images, la vraie pile.

## Preuves attendues

Essais de la centrale et des modèles, fautes volontaires (un envoi oublié par code, un doublon au deuxième contact, une adresse au journal), et sur la vraie pile : un certificat du client fini, le courrier lu dans la boîte d'essai.
