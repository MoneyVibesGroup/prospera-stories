# STORY-1434 : changer le nom et les adresses d'un client dans la centrale

Status: proposed — fiche écrite le 2026-12-26 par A, relue par B. ⛔ **À livrer avant le premier client : aujourd'hui, une adresse fausse ne se corrige pas.**

**Nature :** manque trouvé en écrivant STORY-1433. **Complexité :** moyenne.
**Dépôts :** `centrale-service`, `prospera-notification-service` (modèles, groupe D), BFF et console (`frontend-admin-panel`).
**Origine :** STORY-1433, lecture du code de la centrale le 26/12/2026.

---

## L’état réel (lu dans la centrale le 26/12/2026)

- Les adresses du dirigeant et du responsable informatique d’un client ne se saisissent que dans le fichier `CENTRALE_SEMIS`, lu au démarrage.
- Une installation déjà enregistrée n’y est **jamais** réécrite, et aucune route ne change ces champs.
- Une adresse fausse, ou une personne qui part, ne se corrige donc pas. Les courriers (correctif, fin de maintenance, silence, installation arrêtée) partent au mauvais
  endroit, sans que personne ne le voie.
- STORY-1433 ajoute le nom du client (`client.nom`) à ce même fichier : même limite.

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation |
|:--:|---|
| AC-1 | Une route d’administration de la centrale change le nom du client et ses deux adresses, sans redémarrage ; les autres champs du contrat signé ne bougent pas |
| AC-2 | Réservée aux administrateurs de Money Vibes ; chaque changement est tracé : qui, quand, avant et après |
| AC-3 | Adresse mal formée, nom trop long, retour à la ligne ou lien dans le nom : refusés, avec une phrase par champ |
| AC-4 | Deux changements en même temps : le second est refusé et l’écran se relit |
| AC-5 | La console montre et change ces trois champs sur la fiche de l’installation, et dit « aucune adresse » quand il en manque une |
| AC-6 | L’adresse se **relit au registre au moment de l’envoi** : un nouvel essai part à la nouvelle. L’annonce garde l’adresse qui a vraiment servi ; un courrier déjà parti ne repart pas. À changer : `correctifs.ts`, `supervision.ts`, `maintenance.ts`, qui la copient à la création (les courriers de STORY-1433 la lisent déjà à l’envoi) |
| AC-7 | Le semis de démarrage ne réécrit jamais une valeur changée par la console |
| AC-8 | Une adresse peut être vidée, jamais les deux : « Gardez au moins une adresse : sans elle, plus personne chez ce client ne recevrait les alertes. » Une adresse vide : ses alertes vont à l’autre contact (aujourd’hui, à Money Vibes seul). Deux adresses égales : un seul courrier |
| AC-9 | La nouvelle adresse sert tout de suite, sans lien à cliquer. Trois courriers : à la nouvelle ; à l’ancienne, **sans lui donner la nouvelle** ; à l’autre contact du client, qui la reçoit |
| AC-10 | La console montre le résultat du dernier envoi à chaque adresse : « parti le » ou « non parti le », jamais « reçu » |
| AC-11 | Le formulaire demande « Demandé par » et la case « J’ai rappelé le client au numéro du contrat signé. », tracés tous les deux, même quand Money Vibes corrige de lui-même |
| AC-12 | Une personne de Money Vibes suffit dans deux cas seulement : le nom change et aucune adresse ; ou l’adresse du responsable informatique change (posée, changée ou vidée) alors que celle du dirigeant existe et ne change pas. Tout le reste attend une **seconde personne**, y compris la première adresse d’un client. Elle approuve ou refuse ; qui a demandé peut seulement retirer. Règle du 2026-12-31 (Fable) |

## Décisions

- Qui peut demander : le dirigeant, ou la personne désignée au contrat. Le rappel se fait au numéro du contrat signé, jamais à celui donné dans la demande.
- Détourner ces adresses fait taire les alertes de sécurité : d’où la seconde personne, dès maintenant. Elle vaudra pour tout changement si STORY-1406 s’appuie un jour
  sur ces adresses pour rendre un accès.
- STORY-1379, AC-5 : l’approbateur compare au **contrat signé**, pas au champ de la centrale, qui peut avoir changé.

Arbitré par Fable le 2026-12-26, par délégation de l’utilisateur ; textes des courriers et des refus dans `arbitrage-1434.md`. Relu par B le même jour. À faire relire
par le juriste : la clause du contrat qui dit qui peut demander.

## Ordre

Contrat d’administration, relu par B, puis centrale, modèles de courrier (groupe D), BFF et console.
