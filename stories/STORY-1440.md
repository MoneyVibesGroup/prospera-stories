# STORY-1440 : Money Vibes ajoute les banques, les microfinances et les pièces qu'elles demandent

Status: code — partie serveur, poste 2, 2026-12-31, bilan #277 (`MNV-1440`), non fusionnée, à intégrer par le poste 1. Écran à A. Écrite le 2026-12-29 par C, relue et approuvée par A le même jour. **Demande de l'utilisateur (29/12/2026)** : « une personne de Money Vibes va ajouter les microfinances, les banques ainsi que les dossiers demandés pour faciliter la tâche ».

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

## Comment (poste 2, 2026-12-31, avant le code)

Partie serveur seule, dans `bilan-service`, sur la pointe de la chaîne (`STORY-1475-sur-la-chaine`). L'écran reste à A.

### Contrat, `admin/referentiels/preteurs`

Lire : `catalog:read` ou `exigences-bancaires:publier`. Écrire : `exigences-bancaires:publier`. Chaque écriture porte la `revision` lue (0 si personne n'y a touché) ; une autre : 409 `CONFLIT_CONCURRENT`.

| Route | Rôle |
|---|---|
| `GET /accueil` | Les seize listes (pays, groupe), leur date, leur vérification, `aSignaler` (plus de 13 mois, ou sans date) ; les contradictions à trancher |
| `GET /?pays&groupe&recherche` | Les prêteurs d'un pays, retirés compris, et leurs listes |
| `GET /:id` | La fiche : pièces (`PROPRES` ou `COMMUNES`), contradictions, historique |
| `POST /` | Ajouter : `pays, type, nom, sigle?, numeroAgrement?, reseau?, source {titre, url?, date}, confirme?` |
| `PUT /:id` | Corriger : `revision, nom, sigle, numeroAgrement, reseau, source?, confirme?` |
| `POST /:id/retrait`, `POST /:id/retrait/annulation` | Retirer (`cas, le, raison, source`) ; annuler le retrait (`motif`) |
| `POST /:id/ajout/annulation` | Annuler un ajout fait par erreur (`motif`), tant que le fichier livré ne le porte pas |
| `POST /:id/contradiction` | Trancher : `champ`, `choix` `CONSOLE` ou `FICHIER` |
| `POST /:id/pieces` | Ouvrir ses pièces : ajoute le prêteur au brouillon des exigences, avec la liste commune (`revisionBrouillon`) |
| `POST /listes/:pays/:groupe/verification` | « Liste vérifiée le … » : `revision, le, source` |
| `GET /export` | Ce que la console tient, pour la commande d'export |

Refus : `PRETEUR_SANS_SOURCE` 422, `PRETEUR_VALEUR_HORS_LIMITES` 422 (`details.chemin`), `PRETEUR_EXISTE` 409 et `PRETEUR_RESSEMBLANT` 409 (`details.existants` ; le second passe avec `confirme: true`), `PRETEUR_GESTE_IMPOSSIBLE` 409 (déjà retiré, pas retiré, rien à trancher…), `PRETEUR_INTROUVABLE` 422.

### Décisions

- **D-1440-1.** Le fichier livré reste le départ. La console range par prêteur les seules valeurs changées, chacune avec la valeur du fichier vue ce jour-là. Il y a contradiction quand le fichier livre une troisième valeur (AC-9). D'ici là, le cabinet voit celle de la console.
- **D-1440-2.** Un numéro unique avance à chaque écriture, dans la même transaction : les contrôles de doublon tiennent face à deux personnes, et chaque instance du service sait en une petite lecture si son annuaire est à jour (AC-4).
- **D-1440-3.** Le contrôle du nombre d'une liste porte sur le fichier seul : un ajout de la console ne ferme jamais une liste officielle. Un pays sans liste, où la console ajoute un prêteur, rend `PARTIELLE`, `source: null`.
- **D-1440-4.** Une vérification avance `dateConsultation` et remet `ancienne` à jour ; `dateListe` ne bouge pas. Le contrat du cabinet ne change pas.
- **D-1440-5.** Une banque des exigences porte `institutionId`. Les banques publiées avant, sans cet identifiant, gardent leur lien d'aujourd'hui ; ouvrir leurs pièces depuis la fiche y écrit l'identifiant. Un brouillon renvoyé sans ce champ ne le perd pas.
- **D-1440-6.** Un ajout fait par erreur s'annule au lieu de se retirer : dire « n'a plus son agrément » d'un prêteur mal saisi serait faux.
- **D-1440-7.** L'export refuse d'écrire tant qu'une contradiction n'est pas tranchée. Les versions des exigences publiées par la console sont livrées dans un fichier neuf, `exigences-livrees.json`, sans identifiant d'opérateur ni origine de relecture.
- **D-1440-8.** Les brouillons ne sont jamais exportés.
- **D-1440-9.** « Liste vérifiée » est refusé pour un pays sans liste officielle : il n'y a rien à vérifier.
- **D-1440-10.** Le type (banque ou microfinance) ne se corrige pas : l'ajout s'annule, puis se refait.
- **D-1440-11.** Un ajout garde le nom saisi au départ. Si une nouvelle version le livre sous un autre identifiant, il reste un seul prêteur, même renommé entre-temps.
- **D-1440-12.** Une demande de financement qui ne connaît un prêteur que par son nom le retrouve encore après une correction du nom.

## Livraison (poste 2, 2026-12-31)

| PR | Base | Rôle |
|---|---|---|
| bilan #277 | `STORY-1475-sur-la-chaine`, pointe de la chaîne | toute la partie serveur, les deux commandes d'export et de contrôle |

**Prouvé ici.**
- Sur un vrai MongoDB : deux personnes en même temps (AC-10), un prêteur retiré qui reste dans la demande où il est choisi (AC-5), et la mesure d'AC-12 :
  300 prêteurs de 32 pièces font 249 Ko, écrits en 267 ms et lus en 30 ms.
- Unitaires et essais HTTP du financement rejoués sur la branche rebasée. La suite complète du service a été jouée avant le rebase.
- Trois suites sont rouges ici, à l'identique sans ce code : `annee-fermee` (deux PDF), `dossier-scope.invariant` (fins de ligne), `financement.manifest`
  (copie épinglée).

**Pas prouvé ici.** Docker, et l'export contre une vraie console : les commandes sont essayées contre un serveur HTTP local.

**À savoir.**
- **AC-14 n'est pas encore actif.** `npm run preteurs:verifier` existe, mais la CI n'a pas été touchée : B l'appelle à la fabrication d'une version, avec
  `PROSPERA_CONSOLE_URL` (`https://…/api/v1`) et `PROSPERA_CONSOLE_JETON` (droit `catalog:read`).
- Avant chaque version : `npm run preteurs:exporter`, relire le diff, commiter. Il refuse tant qu'une contradiction attend.
- AC-8 : le serveur dit quelles listes sont à signaler ; l'accueil de la console reste à faire.

**Contrat, pour l'écran (A).** Les routes et refus sont ceux de « Comment ». En plus :
- Prêteur : `id, pays, type, nom, sigle, numeroAgrement, reseau, retrait, exclusion, revision, ajouteParLaConsole, aTrancher`.
- Fiche, en plus : `pieces { etat: PROPRES | COMMUNES, code, programmees, auBrouillon }`, `contradictions[] { champ, console, fichier }`,
  `historique[] { geste, par, le, avant, apres, motif, source }`. `par` est l'identifiant de l'opérateur : l'écran le traduit en Prénom Nom.
- Accueil : `aujourdhui`, `listes[]` (`aSignaler`, `verification`, `revision`), `aTrancher[] { id, nom, pays }`.
- Doublon : `details.existants`. `PRETEUR_RESSEMBLANT` passe en renvoyant la même demande avec `confirme: true` ; `PRETEUR_EXISTE`, jamais.
- Une banque du brouillon des exigences porte `institutionId` : le renvoyer. Le BFF de la console doit laisser passer 2 Mo sur le `PUT` du brouillon.

## Reprise par C (2026-12-31)

Branche `STORY-1440-sur-la-chaine` (655e558), posée sur la version unique de `bilan-service` avec 1447, 1475 et le texte de 1438. Elle remplace #277 à l'intégration.

**Corrigé.**
- Un ajout homonyme d'un prêteur du fichier ne modifie plus ce dernier, même après un changement de nom.
- Un ajout annulé après un export quitte aussi le fichier livré, et n'est plus servi.
- La commande de contrôle est rouge si la console interrogée ignore ce que les fichiers tiennent d'elle.
- La `revision` se compare avant tout autre contrôle ; la vérification dite dans la console l'emporte sur celle du fichier.
- Un retrait `RETIRE` exige le titre de la décision ; la raison d'un retrait et le nom de l'opérateur ne partent pas chez les clients.

**Contrat, ce qui s'ajoute (demandes de A).**
- `GET /:id` rend aussi un ajout annulé, avec son historique : `ajoutAnnule: true`. `GET ?pays=` les liste dans `ajoutsAnnules`. Aucun geste dessus : l'ajouter de nouveau
  (même nom, pays, type et réseau, quel que soit le numéro d'agrément) lui rend son identifiant et la suite de son historique.
- `verification.par` : l'identifiant de l'opérateur.
- Changer ou ôter un numéro d'agrément exige sa source : sinon 422 `PRETEUR_SANS_SOURCE`, même si l'écran l'oublie.
- `historique[].ressemblants { id, nom }` : les prêteurs vus et dits différents quand la personne a passé outre `PRETEUR_RESSEMBLANT`. Absent sinon.
- `source.sansDate: true`, à l'envoi et en réponse : le document ne porte aucune date, `date` est le jour de sa lecture. Absent sinon.
- `enFaute` sur chaque liste : le fichier livré se contredit, la liste est fermée. `ABSENTE` avec `enFaute: false` : pas de liste, ou tous ses prêteurs retirés.
- Un pays sans liste officielle, où la console a ajouté un prêteur, se lit `PARTIELLE` avec `source: null` : l'écran du cabinet ne doit plus y dire que la liste manque sans
  montrer les prêteurs proposés.

Essais légers verts. Contrôles complets et essais sur un vrai MongoDB : en file.
