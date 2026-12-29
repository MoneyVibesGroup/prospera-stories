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
  paiement reçu par lien et l'arrêt d'un chrono déjà lancé.
- AC-2 : pour chacune des autres, archivage et écriture lancés ensemble (MongoDB) : si l'archivage gagne, rien n'est écrit et la réponse est
  celle de la garde.
- AC-3 : même essai avec le retrait du portefeuille.
- AC-4 : deux écritures ordinaires en même temps sous le même dossier réussissent toutes les deux.
- AC-5 : une faute volontaire (la retenue retirée) fait échouer l'essai.
- AC-6 : dossier archivé, sans concurrence : le lien public refuse le code (aucun SMS ne part) et la signature ; modifier ou retirer une
  ligne de temps rend `409` avec sa phrase.
- AC-7 : la mission d'un prospect gagné, reprise plus tard alors que son dossier a été archivé : rien n'est rattaché, la réponse dit pourquoi,
  et la reprise ne se relance pas toute seule.
