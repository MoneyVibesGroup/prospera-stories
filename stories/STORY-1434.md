# STORY-1434 : changer le nom et les adresses d'un client dans la centrale

Status: proposed — fiche écrite le 2026-12-26 par A, à relire par B. ⛔ **À livrer avant le premier client : aujourd'hui, une adresse fausse ne se corrige pas.**

**Nature :** manque trouvé en écrivant STORY-1433. **Complexité :** petite à moyenne.
**Dépôts :** `centrale-service`, BFF et console (`frontend-admin-panel`).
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
| AC-6 | Un courrier en attente ou en nouvel essai part à la nouvelle adresse ; un courrier déjà parti ne repart pas |
| AC-7 | Le semis de démarrage ne réécrit jamais une valeur changée par la console |

## À trancher avant le code

- Faut-il vérifier la nouvelle adresse par un courrier avant de s’en servir ? Aujourd’hui, rien ne la vérifie.
- Qui, chez le client, peut demander ce changement à Money Vibes, et comment on s’assure de son identité (à relier à la reprise d’accès, STORY-1379).

## Ordre

Contrat d’administration, relu par B, puis centrale, puis BFF et console. Textes de l’écran à faire arbitrer avant le code.
