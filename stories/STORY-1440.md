# STORY-1440 : Money Vibes ajoute les banques, les microfinances et les pièces qu'elles demandent

Status: proposed — écrite le 2026-12-29 par C, relue et approuvée par A le même jour. **Demande de l'utilisateur (29/12/2026)** : « une personne de Money Vibes va ajouter les microfinances, les banques ainsi que les dossiers demandés pour faciliter la tâche ».

**Dépôts :** `bilan-service` (serveur), console de Money Vibes (écran), `prospera-frontend-expert-comptable` (rien, sauf un texte). **Complexité :** moyenne.
**Remplace** les décisions D1 (contrepartie) et D2 de STORY-1378 : « pas d'écran de console en 1.0 ».

---

## L'état réel (lu dans le code le 29/12/2026, chaîne bilan `b8e4521`, pas encore fusionnée)

- 1 129 institutions des huit pays de l'UEMOA sont déjà livrées avec le service (`preteurs-uemoa.json`), chacune avec sa source. Corriger ou ajouter un nom demande une nouvelle version du logiciel.
- Les pièces demandées se changent déjà dans la console (STORY-1265, AP-50, 1357), banque par banque. Mais cette console ne connaît ni le type (banque ou microfinance), ni l'annuaire : une banque s'y retape à la main, et le lien se fait par le nom.
- Une version des exigences tient 50 prêteurs au plus.
- Une liste de plus de 13 mois se signale dans le journal du service seulement : personne ne le voit.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Dans la console, une personne de Money Vibes voit les prêteurs par pays, banques et microfinances, avec une recherche, la date et la source de chaque liste |
| AC-2 | Elle ajoute un prêteur : nom, type, pays, et la source officielle (adresse ou titre du document, et sa date). Sans source : refusé. Même nom, même pays, même type : refusé, en montrant celui qui existe. Nom presque identique (casse, accents, sigle) : elle est avertie, l'existant est montré, et elle peut continuer |
| AC-3 | Elle corrige un nom, un sigle, un numéro d'agrément ; elle retire un prêteur avec la date, la raison et la source ; elle annule un retrait fait par erreur. Rien ne s'efface : l'historique dit qui, quand, avant, après |
| AC-4 | Le changement est visible tout de suite par les cabinets, sans nouvelle version du logiciel. Aucun document déjà produit ne se périme |
| AC-5 | Un prêteur retiré n'est plus proposé. Déjà choisi dans une demande en cours, il n'en disparaît jamais : il y reste avec ses pièces et la phrase actuelle (essai à l'appui, sur une vraie base) |
| AC-6 | Depuis la fiche d'un prêteur : « Pièces demandées ». S'il n'a pas de liste à lui, elle part de la liste commune, puis se modifie dans l'éditeur existant et se publie comme aujourd'hui (datée, sourcée, relue). Le lien se fait par l'identifiant du prêteur, jamais par le nom |
| AC-7 | La fiche dit clairement si le prêteur a ses propres pièces ou suit la liste commune |
| AC-8 | Elle déclare « Liste vérifiée le … » avec la source, même si rien n'a changé. Une liste de plus de 13 mois, ou sans date, se signale sur l'accueil de la console, pas seulement au journal |
| AC-9 | Une nouvelle version du logiciel peut encore livrer un fichier neuf : elle n'écrase jamais une correction faite dans la console. Les deux se contredisent : les deux valeurs sont montrées, la personne tranche. Tant qu'elle n'a pas tranché, le cabinet voit la correction de la console. Fichier et console disent la même chose (cas normal après un export) : rien n'est demandé |
| AC-10 | Deux personnes en même temps : une seule écriture passe, l'autre relit |
| AC-11 | Droit demandé : celui qui publie déjà les exigences (`exigences-bancaires:publier`). Une seule personne fait donc tout, sans second accès |
| AC-12 | La limite de 50 prêteurs avec leurs propres pièces est relevée à 300, taille du document et temps de lecture mesurés |
| AC-13 | **Export.** Une commande, côté Money Vibes, relit ce que la console a ajouté, corrigé, retiré et publié (annuaire et exigences, avec sources et dates) et réécrit les fichiers livrés du service bilan. Même contenu : mêmes octets |
| AC-14 | **Contrôle à la fabrication d'une version** : rouge si la console tient un changement absent des fichiers livrés, en le nommant. Console injoignable : rouge aussi, jamais « rien à signaler » |
| AC-15 | **Installation chez un client** : les prêteurs et les exigences arrivent avec la version signée de Prospera, avec ou sans Internet. La collection de la console y reste vide ; un essai montre que les listes livrées s'y affichent seules et qu'AC-9 ne s'y présente jamais |

## Choix faits par C

- **Une seule voie vers une installation chez un client, pour l'annuaire et les exigences : la version signée de Prospera**, avec les fichiers dans l'image du service bilan (confirmé par B le 29/12/2026). Jamais une console sur place, rien de neuf dans le catalogue : ce qu'il livre est lié à un droit de la licence, et ces listes n'en sont pas un.
- **Limite connue** : entre deux versions de Prospera, un client sur place ne voit pas un prêteur ajouté. Si c'est pressé, une version corrective est publiée.
- **Le fichier livré reste le point de départ**, avec ses 1 129 noms vérifiés : la personne n'a pas à les ressaisir. La base ne garde que ce qu'elle ajoute ou change, dans une collection neuve.
- **Aucune pièce inventée pour une microfinance** : tant que personne ne les a saisies, elle suit la liste commune, et l'écran du cabinet le dit déjà.
- Un ajout par fichier (plusieurs prêteurs d'un coup) : plus tard, si la saisie un par un se révèle trop longue.

## À trancher

- Textes de l'écran de console : à arbitrer avant le code de l'écran.

## Ordre

Après la fusion de la chaîne bilan (#257 et #259 portent l'annuaire). Serveur par C, écran de console par A. Avant le premier client si possible ; sinon les listes livrées, à jour en 2026, suffisent au départ.
