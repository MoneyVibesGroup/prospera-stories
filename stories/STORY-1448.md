# STORY-1448 : rien ne s'écrit sous un dossier qui vient d'être archivé

Status: ready-for-dev (groupe A) — fiche écrite le 2026-12-29 **avant le code**.

**Nature :** défaut (deux gestes en même temps), trouvé en écrivant STORY-1445. **Complexité :** moyenne.
**Dépôt :** `prospera-cabinet-service`, sur la branche de STORY-1445 (#32).
**Relecture :** C.

---

## Pourquoi

Les missions et les factures vérifient l'archivage du dossier, et la portée du membre, dans la garde, avant l'écriture. Si le dossier est
archivé (ou retiré du portefeuille) entre la garde et l'écriture, celle-ci passe quand même. STORY-1445 l'a corrigé pour les brouillons ;
les autres écritures ont le même trou.

## La règle

Toute écriture sous un dossier relit ce dossier et le retient dans sa propre transaction (`RegistreDesDossiers.retenir`). Relire seul ne
suffit pas : l'archivage peut passer entre la lecture et la fin. Les réponses et les codes d'erreur ne changent pas, sauf pour les trois
refus nouveaux ci-dessous.

## Ce qui reste permis sur un dossier archivé, et ce qui est refusé

Arbitré par Fable le 29/12/2026, par délégation de l'utilisateur.

| Geste | Décision | Raison |
|---|---|---|
| Inscrire un paiement reçu par lien | **Permis** (exception à STORY-1089) | L'argent est reçu : le refuser ferait relancer un client qui a payé |
| Arrêter un chrono déjà lancé | **Permis** (exception à STORY-1089) | Le temps a été fait quand c'était permis |
| Abandonner un chrono déjà lancé | **Permis** | Le chrono est au membre ; rien ne s'écrit sous le dossier |
| Demander le code et signer par le lien public | **Refusé**, avant tout envoi de SMS | Signer est une écriture ; plus personne ne suit la mission |
| Modifier ou retirer une ligne de temps | **Refusé**, `409 DOSSIER_ARCHIVE` | Écriture ordinaire |
| Toutes les autres écritures sous un dossier | **Refusé**, comme aujourd'hui | STORY-1089 |

Phrases (l'écran dit « Réactiver ce dossier », geste d'un administrateur : les phrases reprennent ce mot) :

- Page du client : « Cette lettre de mission ne peut plus être signée ici. Rien n'a été enregistré. Pour la suite, adressez-vous à votre
  cabinet, Cabinet Kossi. » Le nom vient de `RegistreDesDossiers.nomDuCabinet` ; s'il manque : « …adressez-vous à votre cabinet. »
- « Ce dossier est archivé : cette ligne de temps ne se modifie plus. Rien n'a été enregistré. Pour la corriger, le dossier doit d'abord
  être réactivé. »
- « Ce dossier est archivé : cette ligne de temps ne se retire plus. Rien n'a été enregistré. Pour la retirer, le dossier doit d'abord être
  réactivé. »

Prévenir au moment de l'archivage (chrono en marche, lettre pas encore signée, factures à payer) : une autre story.

## Critères d'acceptation

- AC-1 : liste de toutes les écritures sous un dossier. Deux seulement restent permises sur un dossier archivé, nommées ci-dessus : le
  paiement reçu par lien et l'arrêt d'un chrono déjà lancé. Hors de cette liste, parce que rien ne s'écrit sous le dossier :
  - l'abandon d'un chrono (`abandonnerChrono`) reste permis sur un dossier archivé (arbitrage de Fable) : il efface le chrono du membre ;
  - l'empreinte du code et le compte des codes faux s'écrivent sur le lien de signature **sans relire le dossier**. C'est voulu : ces
    écritures ne touchent que le lien. Le dossier est relu et retenu avant l'envoi du SMS, puis à la signature.
- AC-2 : pour chacune des autres, archivage et écriture lancés ensemble (MongoDB) : si l'archivage gagne, rien n'est écrit et la réponse est
  celle de la garde.
- AC-3 : même essai avec le retrait du portefeuille.
- AC-4 : deux écritures ordinaires en même temps sous le même dossier réussissent toutes les deux.
- AC-5 : une faute volontaire (la retenue retirée) fait échouer l'essai.
- AC-6 : dossier archivé, sans concurrence : le lien public refuse le code (aucun SMS ne part) et la signature ; modifier ou retirer une
  ligne de temps rend `409` avec sa phrase.
- AC-7 : la mission d'un prospect gagné, reprise plus tard alors que son dossier a été archivé : rien n'est rattaché, la réponse dit pourquoi,
  et la reprise ne se relance pas toute seule.

## Les écrans (livrés AVANT le service)

- **La page du client et les temps** (front #227) : `SIGNATURE_FERMEE` et le refus d'un dossier archivé se lisent dans les phrases ci-dessus.
- **Défaut trouvé et corrigé dans la même branche, « Tout reprendre »** (`ma-semaine.tsx`) : la page annonçait que les habitudes étaient
  reprises sans lire la réponse, même quand le service en avait écarté. Elle dit maintenant ce qui a été repris, ce qui ne l'a pas été et
  pourquoi.
- **Les prospects** (front #228) : la page annonçait que la lettre signée était dans le dossier sans lire la réponse. Voir ci-dessous.

## Les prospects gagnés : ce que l'ouverture du dossier a laissé à refaire

Ouvrir le dossier d'un prospect fait trois choses : créer le dossier, y ranger la mission signée, l'attribuer au responsable du prospect. Les
deux dernières peuvent manquer sans que l'ouverture échoue.

**Le service** (branche `STORY-1448-prospects-gagnes`, posée sur cabinet #33)

- Chaque prospect gagné, dans la liste comme seul, porte `ouverture: { rattachement, affectation }`, avec les mots de la réponse du geste ;
  `null` aux autres étapes.
  - `rattachement` : `FAIT`, `A_REFAIRE`, ou `DOSSIER_ARCHIVE` si la lettre manque et que le dossier est archivé.
  - `affectation` : `FAITE`, `A_REFAIRE`, ou `DOSSIER_ARCHIVE` de même.
- La liste fait deux lectures en tout pour tous les prospects gagnés (les missions signées sans dossier, les dossiers), jamais une par carte ;
  aucune s'il n'y a pas de prospect gagné.
- Un collaborateur ne lit que ses prospects. Un dossier hors de son portefeuille n'est jamais dit archivé.
- Une attribution manquée est retenue sur le prospect. Elle ne compte plus si le dossier est passé au responsable, ou à un autre membre choisi
  à la main.
- **Rappeler l'ouverture refait aussi l'attribution**, avec le jeton de l'associé. Avant, le second appel répondait « faite » sans rien faire.

**L'écran** (front #228)

| Le service dit | La carte | Le geste |
|---|---|---|
| La lettre manque | « La lettre signée n'est pas encore dans le dossier. » | « Ranger la lettre dans le dossier » |
| Le responsable n'a pas le dossier | « Le dossier n'a pas encore été attribué à Kofi Santos. » | « Attribuer le dossier » |
| Les deux | les deux phrases | « Terminer l'ouverture du dossier » |
| Il manque quelque chose, dossier archivé | « Ce dossier est archivé : … Ouvrez-le et choisissez « Réactiver ce dossier », puis revenez ici. » | aucun bouton |
| Rien ne manque | rien | aucun |
| Rien (service d'avant) | aucune affirmation | un lien discret, « Ranger la lettre dans le dossier » |

Seul l'associé a ces gestes. À la main, le responsable se choisit sur la page du dossier, « Affecter ».

- AC-8 : la liste dit ce qui manque, sans rien d'un autre cabinet, avec deux lectures quel que soit le nombre de prospects gagnés.
- AC-9 : rappeler l'ouverture attribue le dossier au responsable du prospect, une seule fois, et garde un choix fait à la main.
- AC-10 : la carte n'affirme que ce que le service dit.

## Ordre de livraison

1. Front #227 (page du client, temps) et front #228 (prospects), dans l'ordre que l'on veut : ils marchent avec le service d'aujourd'hui.
2. Cabinet #32 (STORY-1445), puis #33, puis la branche des prospects gagnés. #33 et la suite ne se livrent pas avant #227 et #228 :
   `SIGNATURE_FERMEE` et `DOSSIER_ARCHIVE` n'auraient pas de phrase.
