# STORY-1420 : prouver, pour chaque version publiée, qu’on peut vraiment revenir à celle d’avant

Status: proposed (groupe B, écrite par A en relais) — réservée le 2026-12-26, **avant le code**.

**Nature :** preuve automatique avant publication. **Complexité :** forte.
**Dépôts :** `prospera-plateforme` (publication, recette), avec les images de tous les services livrés.
**Ancrage :** STORY-1389, 1391, 1398, 1399.
**Accords :** demandée par B le 26/12, pendant la relecture de 1399.
**Quand :** ⛔ **avant la première version publiée après la 1.0.**

---

## Pourquoi

Une version `SANS_PERTE` promet qu’on peut revenir à la précédente sans rien perdre. Tout le retour en arrière repose là-dessus :
l’agent relance l’ancienne version sur les données que la neuve a déjà écrites. Aujourd’hui, cette promesse est seulement **déclarée**
au manifeste. Les essais existants portent sur des doublures ou sur la forme du manifeste ; aucun ne monte deux versions.

Le retour automatique rend la question concrète : la version neuve est ouverte aux utilisateurs pendant ses contrôles de santé. Une
saisie faite à ce moment-là est ensuite lue par l’ancienne version.

## La règle

**Une version ne se publie `SANS_PERTE` que si le retour a été joué, pas déclaré.**

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation |
|:--:|---|
| AC-1 | Pour chaque version à publier, la recette monte N, y écrit, passe à N+1, écrit dans **chaque** service livré, revient à N, puis relit **et modifie** ces écritures |
| AC-2 | Un service sans écriture d’essai fait échouer la recette en le nommant : un service neuf ne passe pas inaperçu |
| AC-3 | Les messages déjà partis dans Kafka et les travaux en attente sous N+1 sont relus par N sans blocage ni perte |
| AC-4 | La publication refuse `SANS_PERTE` sans la preuve jouée sur les empreintes exactes des images publiées ; une preuve d’autres images ne vaut rien |
| AC-5 | Un retour qui échoue désigne le service et l’écriture en cause, et la version ne peut être publiée que corrigée, ou `AVEC_PERTE` si STORY-1421 est livrée |

## Preuves attendues

- Une version fabriquée pour l’essai, dont un service écrit un champ que l’ancienne version refuse : la publication est refusée.
- Durée et mémoire de la recette mesurées sur le poste, et écrites dans la livraison.

## Ouvert

- Revenir de plusieurs versions d’un coup : aujourd’hui, l’agent ne garde que la précédente. Hors de cette story.
