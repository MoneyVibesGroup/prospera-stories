# STORY-1379 : le premier administrateur d'une instance neuve

Status: in-progress. Contrat accepté par B le 2026-12-25, points de produit tranchés le même jour. Code écrit par A en relais, relu par B. Rien n'est joué en Docker ni en lot.

**Complexité :** forte (cinq dépôts)

**Épic :** EPIC-148. **Dépôts :** `prospera-plateforme`, `centrale-service`, `agent-instance`, `platform-catalog-service`, `prospera-auth-service`.
**Dépend de :** 1382, 1391, AP-60 (gardes du dernier administrateur). **Avant :** la première instance chez un client. **Après elle :** STORY-1403, sans quoi aucun ordre ne se signe chez un vrai client.

---

## Pourquoi

Une instance neuve n'a aucun compte. La naissance et l'invitation existent, mais il faut déjà un compte pour les demander : personne ne peut commencer. Et il n'y a jamais de mot de passe par défaut.

## Le parcours

1. À Money Vibes, une personne **prépare** l'ordre de naissance, une autre l'**approuve**, et la centrale le signe.
2. Le contact de l'agent le ramène, ou le dépôt de fichiers sur un site sans internet. L'agent le vérifie.
3. Dans chaque espace, un petit conteneur remet l'ordre signé au catalogue, qui le **vérifie à son tour**, puis fait naître l'organisation.
4. L'agent essaie le relais de courrier, puis le catalogue de l'essai invite la personne. Elle choisit son mot de passe par le lien.
5. Elle reçoit le rôle « Administrateur de l'installation ». Au réel, elle est invitée à la mise en service (STORY-1383).

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | L'ordre signé est vérifié **deux fois**, par l'agent et par le catalogue : signature, type, instance, numéro, date, schéma. Le secret du moteur ne suffit pas | essai et mutation de chaque côté |
| AC-2 | Numéro **croissant**, par instance et par type. Un numéro plus bas, ou le même sous un autre contenu, est refusé. Deux ordres au même instant : le plus haut reste | essai, vrai MongoDB, mutation |
| AC-3 | Un ordre **rejoué** rend la même issue et ne refait rien, même expiré ; une coupure à chaque geste se reprend | essai de coupure à chaque geste |
| AC-4 | L'ordre d'une autre instance ou d'une autre organisation est refusé, noté, dit à la centrale ; rien ne naît | essai et mutation |
| AC-5 | La personne qui prépare n'est **jamais** celle qui approuve ; l'approbateur compare instance, organisation et adresse au contrat | essai et mutation. ⚠ Voir « Ce qui n'est pas prouvé » |
| AC-6 | Aucune adresse, aucun nom, lien ni jeton dans un journal, un bilan, un argument, une variable ou une réponse. Rien par Kafka | essai à valeur témoin |
| AC-7 | L'agent n'écrit jamais dans une base : il porte l'ordre au catalogue, et lit seulement chez auth le statut du membre et du dernier envoi | essai |
| AC-8 | Les données de la personne s'effacent aux dates du contrat (§3) ; un ordre supérieur efface aussitôt l'ancienne personne | un essai par durée, fichier de la base compris |
| AC-9 | Dans l'essai, **un seul** conteneur sort, le relais de courrier, et il ne joint que le serveur du client | juge du gabarit, essai ; puis Docker |
| AC-10 | Sur site seulement, le premier administrateur reçoit le rôle « Administrateur de l'installation » : bilan, dépôt de fichiers, assistance, consulter, planifier et ramener une mise à jour. Ni le consentement, ni l'export des données. **Ce rôle seul n'ouvre aucun dossier** | essais |
| AC-11 | Seul un porteur, ou le dirigeant **enregistré**, donne ce rôle ou un rôle qui contient l'un de ces six droits, sur **toute** route d'auth qui pose ou change un rôle, y compris pour un compte Money Vibes | un essai et une mutation par route |
| AC-12 | Personne ne change son propre rôle, dirigeant compris. Le dernier porteur **actif** n'est ni retiré, ni suspendu, ni supprimé, même sous concurrence. Une personne invitée ou suspendue peut perdre le rôle, et son invitation ne le lui rend pas | essais ; parcours entier du dirigeant seul porteur |
| AC-13 | **Sur site, l'inscription publique est fermée**, dans l'essai comme dans le réel : 403 `INSCRIPTION_FERMEE`, sans rien écrire, et la même réponse que l'adresse existe ou non. Invitation, mot de passe oublié, vérification et changement d'adresse, second facteur et renouvellement restent ouverts | un essai par chemin, mutation |
| AC-14 | Sur site, seul un ordre signé change le dirigeant : 403 `DIRIGEANT_PAR_ORDRE_SIGNE` | essai, mutation |
| AC-15 | `INSTANCE_HEBERGEMENT=SITE` est imposé à auth et au catalogue par la plateforme : absent ou différent, le gabarit est refusé | essai rouge sans lui |
| AC-16 | **Rien ne change sur l'hébergé** | les mêmes gestes, joués en `PLATEFORME` |

## Ce qui n'est pas prouvé

- **La règle des deux personnes est déclarée, pas prouvée, tant que STORY-1403 n'est pas livrée.** La centrale ne reconnaît encore personne : en simulation, l'auteur vient du corps de la demande ; hors simulation, elle répond 503. Une seule fonction, `quiAgit` (`src/operateur.ts`), lit l'auteur : 1403 la remplacera par le jeton de la console.
- Le relais de courrier (deux conteneurs, deux réseaux) et le parcours entier, de l'ordre à la première connexion, demandent Docker.

## Les écrans

- **« Créer un compte » n'est plus proposé sur site**, et `/register` y ramène à la connexion. Le lien est dans le front du cabinet (`src/features/auth/components/login-form.tsx`, page `src/app/(auth)/register`). La coque et la console n'en ont pas.
- Aujourd'hui, un écran n'a rien à lire avant la connexion pour se savoir sur site. **Proposé** : le serveur du front lit `INSTANCE_HEBERGEMENT`, le même réglage qu'auth et le catalogue, au moment de rendre la page (pas une variable `NEXT_PUBLIC_*`, figée à la construction : l'image est la même pour tous). Aucune route publique de plus.
- **Aucun écran n'a encore de raccordement** : ni le front du cabinet, ni la coque (STORY-1374, AC-6) ne sont posés par l'agent. Le raccordement qui en posera un déclare `INSTANCE_HEBERGEMENT`, et ajoute son nom aux `lecteurs` de `HEBERGEMENT` (`scripts/raccordements.ts`). Le juge le contrôle alors comme pour auth et le catalogue ; dès qu'un raccordement déclare ce réglage, toute autre valeur que `SITE` est déjà refusée.
- En attendant, le formulaire montre son message général. Il doit reconnaître `INSCRIPTION_FERMEE` et dire : « Ici, on ne crée pas son compte soi-même. Demandez une invitation à la personne qui gère les comptes de Prospera dans votre entreprise. » (texte de Fable, `arbitrage-1405-1406.md`, point 4 ; auth porte encore le texte d'avant)
- L'écran des rôles : le rôle et sa phrase, le rappel tant qu'il n'y a qu'un porteur, les refus. Maquette d'abord, PR à part.

## Limites connues

- **Remplacer tous les administrateurs n'est pas couvert ici.** Si le premier administrateur est déjà entré (puis parti, ou si un tiers a ouvert le compte), un nouvel ordre répond 409 `MEMBRE_DEJA_ENTRE` et ne change rien. L'arbitrage prévoit un ordre signé pour ce cas, mais il donne tout pouvoir sur une installation en service : il attend l'identité prouvée de STORY-1403. C'est **STORY-1406**.
- **Changer le dirigeant après la naissance n'a plus de chemin jusqu'à auth** : l'état voulu signé le donne à l'agent, mais rien ne le porte à auth, et la route du support est fermée ici (AC-14). C'est **STORY-1405**, avant le premier client sur site.
- L'essai n'a pas de fin sur site : l'adresse reste dans sa liste blanche.
- Un second porteur nommé dans l'essai n'est pas reporté au réel.
- Les sauvegardes chiffrées de la centrale gardent la personne jusqu'à leur propre fin.
