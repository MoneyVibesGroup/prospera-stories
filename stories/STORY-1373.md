# STORY-1373 : les clés de données dans chaque sauvegarde, et leur restauration

Status: proposed. Fiche écrite le 2026-12-25 par A en relais, à relire par B. Aucun code.

**Complexité :** forte (sauvegarde, restauration et secrets, dans le même geste)

**Épic :** EPIC-153. **Dépôts :** `agent-instance`, `prospera-plateforme`.
**Dépend de :** 1344 (poseur, liste des clés nées), 1196, 1197. **Avant :** toute donnée réelle sur une instance installée.
**Ancrage :** NFR-7 ; AD-16 (amendée le 2026-12-25), AD-7.

---

## Pourquoi

Des champs et des pièces sont chiffrés en base par des clés nées sur la machine. Aucune sauvegarde ne les contient : si le disque est perdu, la base se restaure, mais ces données restent illisibles pour toujours.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Chaque jeu du réel, **incrément horaire compris**, porte une pièce `cles` chiffrée, prise au même instant que la base | essai : une clé née entre deux jeux est dans le suivant |
| AC-2 | Un jeu sans cette pièce, ou dont la pièce ne s'ouvre pas, n'est pas restaurable et le dit ; il n'est jamais proposé comme point de restauration | essai par faute |
| AC-3 | Une clé neuve du réel est sur le second support **avant** que son service démarre avec elle ; second support absent : **refus, pour le réel seulement**, l'essai n'attend pas | essai : coupure entre les deux gestes, support absent |
| AC-3 bis | Le second support est un prérequis **vérifié avant de commencer** l'installation (monté, inscriptible, distinct du disque), avec les autres motifs du montage | essai du montage |
| AC-4 | Restaurer remet les clés du jeu, services arrêtés, avant tout redémarrage, et réécrit la liste des clés nées ; une coupure au milieu se rejoue | essai, coupure à chaque geste |
| AC-5 | Le test mensuel relit au moins une valeur chiffrée avec la clé restaurée, dans le projet jetable ; aucune clé n'en sort | essai, vraie passe |
| AC-6 | Les comptes et les jetons entre services ne sont pas dans la pièce : ils se recréent. Aucune clé du réel n'entre dans l'essai | essai |
| AC-7 | Un secret renouvelé sous le même nom relance les services qui le lisent, eux seuls | essai (aujourd'hui `prospera.recette` ne voit que les noms) |
| AC-8 | Les parties d'un jeu et sa copie hors machine sont sur le disque (`fsync`) avant d'être dites faites | essai du port d'écriture |
| AC-9 | La clé de secours se remet contre un écrit signé, et une vérification prouve une fois que le client la détient, sans l'afficher de nouveau | essai de la commande |
| AC-10 | Aucune clé dans un argument, un journal, le signal ou le bilan | valeur témoin cherchée partout |
| AC-11 | L'autorité de certificats de l'instance (STORY-1374) est dans la même pièce ; à la restauration, remise seulement si l'instance n'en a plus | essai des deux cas |

## Repères

- Le poseur (`src/coffre/poseur.ts`) est le seul à lire et écrire les clés : la pièce se fait par lui, dans un conteneur sans réseau.
- `reel.cles.json` ne garde que des **noms**. Abîmé, il vaut « aucune liste » : refus prudent, puis réécriture.
- Écritures d'état : `src/ecriture.ts` (STORY-1344) ; les gros fichiers et la copie hors machine n'y passent pas encore (AC-8).
- Un réel interrompu ne redémarre qu'une fois la version d'avant reposée (STORY-1344) : les clés se remettent avant ce geste.

## Hors de la story

La rotation d'une clé de données (rechiffrer la base). Le chiffrement du disque.

## Reste à trancher

- **Au juriste** : le texte de l'écrit signé à la remise de la clé de secours. Le principe est arbitré (fiche 1344).
- Tranché par B : sans second support, on refuse, pour le réel seulement (AC-3).
