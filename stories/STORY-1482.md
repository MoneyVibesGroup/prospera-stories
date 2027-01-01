# STORY-1482 : une alerte de l'installation prévient quelqu'un

Status: in-progress (groupe A). Centrale et courriers écrits le 2027-01-01, PR en brouillon ; **AC-6 pas tenu : la suite BFF et console reste à écrire**. Arbitrée par Fable le 2027-01-01, par délégation de l'utilisateur.

⚠ **Aujourd'hui, ces alertes ne partent à personne** : ni au client, ni à Money Vibes. Elles se voient seulement dans la console, si quelqu'un l'ouvre.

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
| `CERTIFICAT_NON_RENOUVELE` | Money Vibes | le client et Money Vibes |
| `CERTIFICAT_ABSENT`, `AUTORITE_ILLISIBLE`, `ROUTES_REFUSEES`, `ROUTES_NON_CONFIRMEES`, `ECART_SONDE` | Money Vibes | aucun |
| `CENTRALE_MUETTE` | personne : la raison s'écrit dans le code (voir plus bas) | aucun |

Les textes français sont arrêtés : `_passation-groupe-A/arbitrage-1434.md`, second complément du 01/01/2027, partie B. L'anglais suit la règle du service des courriers.

## Ce que le code a prouvé (01/01/2027)

Lignes de code et phrases : `_passation-groupe-A/1482/a-confirmer.md`.

- **Autorité** : aucun écran trouvé ne la donne ; elle se prend par une commande de l'agent, sur la machine. Aucune pièce ne peut être jointe. Le texte de repli est codé. Reste à dire par quelle voie Money Vibes la remet au client.
- **`CENTRALE_MUETTE`** : ouverte et levée au même contact, prouvé par un essai. Codé sans courrier, raison dans le code. **À confirmer par Fable**, qui avait dit « Money Vibes seule ».
- **`ECART_SONDE`** : la sonde compare les programmes en marche du réel à ceux de la version signée. Phrase codée, **à valider** : « Sur l'installation de {client}, au moins un programme en marche n'est pas celui de la version signée par Money Vibes. »

## Ce qui est écrit

| Dépôt | PR (brouillon) | Contenu |
|---|---|---|
| centrale-service | #34, sur #33 | AC-1 à AC-4, AC-7 à AC-10. Les envois passent par ceux de 1433, au tour horaire |
| prospera-notification-service | #131, sur #129 | AC-5 : sept modèles, français et anglais |

Le contrat ne change pas : `GET /api/centrale/v1/alertes` rend déjà les envois par destinataire.

## Ce qui reste à écrire

- **BFF** : ces alertes sortent en « Une alerte que la console ne connaît pas », et ne passent pas en tête quand un courrier n'est pas parti.
- **Console** : pour une alerte écrite à Money Vibes seule, l'écran dirait « On ne sait pas si le courrier au responsable informatique du client est parti. Appelez le client. » C'est faux.

## Choix faits en codant, à confirmer

- Certificat du client refusé, et celui de l'installation n'a pas repris : un second texte, qui ne dit pas le contraire.
- Date déjà passée : aucun courrier « finit le » ne part au client. Pour `CERTIFICAT_NON_RENOUVELE`, si rien n'a pu partir dans les sept derniers jours, **le client n'est jamais prévenu**.
- Alerte ouverte à moins de sept jours de la fin : un seul courrier, pas de rappel.
- `ADRESSE_HORS_AUTORITE` : absent du tableau, aucune alerte, raison dans le code.

## Ce qui reste à d'autres

- L'utilisateur : qui lit la boîte de Money Vibes qui reçoit ces alertes, et en combien de temps quelqu'un intervient. Aucun délai n'est promis dans un courrier.
- Le juriste : « Le client qui fournit son propre certificat en assure le renouvellement. »

## Preuves

Joué le 01/01/2027, à l'outil léger : centrale, 53 essais neufs et 209 des fichiers touchés ou voisins, sans échec ; fautes volontaires vues (42 côté centrale, sans rejeu final d'un bloc ; 11 côté courriers).
Pas joué : les types, eslint, les suites entières, la vraie pile.

## Preuves attendues

Essais de la centrale et des modèles, fautes volontaires (un envoi oublié par code, un doublon au deuxième contact, une adresse au journal), et sur la vraie pile : un certificat du client fini, le courrier lu dans la boîte d'essai.
