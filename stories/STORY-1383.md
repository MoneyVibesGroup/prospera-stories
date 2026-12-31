# STORY-1383 : la mise en service sur site par un ordre signé

Status: in-progress. Codée le 2026-12-31 dans quatre dépôts par A en relais de B, PR en brouillon. Le lot n'est pas joué, rien n'est joué en Docker. ⛔ Deux écrans manquent (voir « Les écrans »).

**Complexité :** forte (quatre dépôts)

**Épic :** EPIC-148. **Dépôts :** `prospera-plateforme`, `centrale-service`, `agent-instance`, `platform-catalog-service`. `prospera-auth-service` ne change pas.
**Dépend de :** 1379 (l'ordre de naissance), 1382 (la licence ouvre ses modules), 1405 (le dirigeant signé), 951 et 974 (la mise en service et l'invitation au réel). **Avant :** la première donnée réelle d'une instance chez un client.
**Ancrage :** AD-7, AD-15, AD-28, AD-36 ; FR-8, FR-42 ; EPIC-148.

---

## Pourquoi

Le geste qui ouvre l'espace réel existe (STORY-951, STORY-1113), mais il demande un compte de plateforme. Chez un client, personne n'en a. L'essai tourne donc, et le réel ne s'ouvre jamais.

## Le parcours

1. À Money Vibes, une personne **prépare** l'ordre : les modules à ouvrir, choisis parmi ceux de la licence. La personne à inviter n'est pas saisie : c'est celle de la naissance, une fois entrée dans l'essai.
2. Une **autre** l'approuve. La centrale signe. Le contact, ou le dépôt de fichiers sur un site coupé, apporte l'ordre à l'agent.
3. L'agent vérifie l'ordre et le remet au catalogue de l'**essai** : tout ce qui va s'ouvrir y est-il installé ?
4. Puis au catalogue du **réel**, qui revérifie l'ordre et fait, dans cet ordre : inviter le premier administrateur sous l'identifiant qu'il a dans l'essai ; attendre **deux personnes différentes** ; installer les modules ; les mettre en service, la Reprise d'abord et seule.
5. Ce qui manque se dit à la centrale et à l'écran. Le même ordre finit seul dès que c'est levé, pendant trente jours au plus.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | L'ordre signé est vérifié **deux fois**, par l'agent et par le catalogue : signature, type, instance, numéro, date, schéma. Un ordre de naissance ne passe pas pour lui, ni l'inverse | mêmes suites signées des deux côtés, mutation |
| AC-2 | La personne qui prépare n'est **jamais** celle qui approuve ; ce qui est signé est exactement ce qu'elle a lu | essai et mutation |
| AC-3 | Aucun module hors de la licence, retiré, ou sans celui dont il dépend ; le refus nomme le module. Rien ne se prépare pour un agent qui ne saurait pas lire l'ordre. Aucun module hors de l'ordre ne s'ouvre au réel | essai à la centrale et au catalogue, mutation |
| AC-4 | Rien ne s'ouvre au réel tant que **deux personnes différentes** n'y sont pas entrées : deux administrateurs de l'installation, ou un administrateur et le dirigeant enregistré. Une même personne ne compte qu'une fois. Auth muette : on attend | un essai par cas, mutation |
| AC-5 | Le premier administrateur est invité au réel sous l'identifiant qu'il a dans l'essai, une seule fois ; déjà entré, rien ne lui est renvoyé | essai, mutation |
| AC-6 | L'ordre se rejoue sans rien refaire, même expiré s'il est fini ; après une coupure, il finit | essai de coupure, mutation |
| AC-7 | Périmé, d'une autre instance, d'une autre organisation, d'un numéro plus bas : refusé, dit à la centrale, sans rien écrire de plus | essais, mutation |
| AC-8 | L'issue revient à la centrale : `EN_SERVICE`, `REFUSE`, ou `A_REPRENDRE` avec ce qui manque | essai |
| AC-9 | Aucune adresse, aucun nom dans un journal, une base du catalogue ou une réponse à l'agent. L'agent efface le document à l'issue ou à l'échéance | essai à valeur témoin |
| AC-10 | L'écran du client dit chaque état de l'ouverture, nomme la personne déjà entrée et le dirigeant sans compte actif. La console compte les personnes, elle ne les nomme pas | un essai par état et par cause d'attente, mutation ; **écrans à dessiner** |
| AC-11 | **Rien ne change sur l'hébergé** : la route de l'ordre y répond 404, la mise en service par la console reste la même | essai |
| AC-12 | La voie d'une personne seule n'est ni montrée ni acceptée (elle vient avec STORY-1406) | schéma fermé, essai |

## Les choix faits

Tous gardés par l'arbitrage du 31/12/2026 (h), qui a aussi fixé les phrases des deux écrans.

- **D-1383-1. Les deux personnes se comptent au réel**, pas dans l'essai. Le retour, l'assistance et les mises à jour n'existent qu'au réel : c'est là que la seconde personne protège. L'invitation part donc avant, sinon personne n'entrerait.
- **D-1383-2.** Une seule route interne, la même dans les deux espaces : `POST /interne/ordres-de-mise-en-service`.
- **D-1383-3.** Ce qu'une personne ou le temps lève n'est pas un refus : le même ordre attend et finit.
- **D-1383-4.** La personne vient de la fiche de la centrale, jamais d'une nouvelle saisie. Un ordre suivant, pour des modules de plus, ne la porte plus.
- **D-1383-5.** La centrale refuse l'ordre tant que cette personne n'est pas entrée dans l'essai (`ADMINISTRATEUR_PAS_ENTRE`) : son adresse est alors prouvée.
- **D-1383-6.** Les deux droits sont ceux de la naissance (`centrale:naissance:preparer`, `centrale:naissance:approuver`).
- **D-1383-7.** Contrat `contrats-agent-v1.32` (contact 1.25.0, exécuteur 1.26.0, opérateurs 1.3.0), agent `agent-0.27.0`. La centrale ne donne l'ordre qu'à un agent qui sait le lire.
- **D-1383-8.** L'agent garde le document jusqu'à l'issue et le redonne toutes les cinq minutes si quelqu'un doit agir, à chaque tour si une installation est en cours.
- **D-1383-9.** La règle des deux personnes est jugée à chaque ordre, aussi pour des modules de plus.
- **D-1383-10.** La Reprise se met en service seule et d'abord : les autres modules attendent le feu vert de ses données. La fin du contrat arrête les ordres des deux types.
- **D-1383-11.** Les phrases de l'écran du client viennent du catalogue, chacune avec une clé : l'écran les montre telles quelles, et ne lit que la clé pour ses boutons.
- **D-1383-12.** Le catalogue garde la date de fin de l'ordre, sans rien d'une personne. L'agent efface l'ordre à cette date sans le remettre : sans elle, l'écran dirait « en attente » pour toujours.
- **D-1383-13.** Un agent trop ancien arrête la préparation, pas l'approbation : un ordre déjà préparé attend que l'agent soit remplacé.

## Les écrans

- **Côté client, l'attente** (coque, bilan d'installation) : maquette à faire. `GET /api/v1/mises-en-service/{organisationId}/ordre` rend l'ordre, son code, les personnes entrées et les phrases arbitrées. Le catalogue ne sait pas qui est invité : ces deux phrases-là viennent de la coque, qui le lit déjà chez auth (`organizations/me/installation/administrateurs`).
- **Côté Money Vibes, l'ordre** (console, fiche du client) : maquette à faire. L'étape de la naissance s'y appelle déjà « Mise en service ». Nom proposé pour celle-ci : « Ouverture de l'espace réel ». Il faut aussi trois routes dans le BFF de la console : lire, préparer, approuver.
- **Au réel sans module ouvert, le premier administrateur peut inviter et donner le rôle** : lu dans le code, et les 85 essais d'`installation.spec.ts` d'auth sont verts. `POST /users` ne demande que `TENANT_ADMIN` (`users.controller.ts` l. 98), puis `exigerPourInviter` accepte un administrateur de l'installation en place. `PUT …/installation/administrateurs/{userId}` accepte aussi une personne invitée. Aucune garde ne lit un module. Dans la coque, le module `instance` est toujours en service.
- ⚠ Les deux fenêtres sont sur deux branches de la coque pas encore réunies : « Inviter une personne » (STORY-1476, #43 et #45) et « Nommer » (STORY-1379, #28). Le bouton de l'écran demande les deux.

## Limites connues

- Une étape d'installation en échec au réel repart à l'annonce quotidienne de la licence, pas à la remise de l'ordre.
- Un second administrateur nommé dans l'essai n'est pas reporté au réel : le premier l'invite une fois entré.
- Auth dit d'un dirigeant qu'il est en place ou non, sans dire pourquoi : l'écran dit seulement qu'il n'a pas de compte actif.
- À la console, la date d'une attente est celle du dernier changement de cause, pas celle de la réception.
- Les données de la Reprise se valident avec un droit que le dirigeant seul donne : l'écran du client dit où, pas « validez-les ».

## Ce qui reste à jouer

- Le lot des quatre dépôts : types, eslint, suites entières, fautes volontaires, cliché OpenAPI.
- En Docker : le parcours entier, de l'ordre approuvé au premier module ouvert au réel, avec un vrai auth et un vrai MongoDB.
- Au réel sans aucun module ouvert, jouer à l'écran ce qui est prouvé par le code : le premier administrateur invite une personne et lui donne le rôle.

## Ordre de fusion et de mise en service

1. `prospera-plateforme`, puis l'étiquette `contrats-agent-v1.32`.
2. `platform-catalog-service`, puis `agent-instance`, puis `centrale-service`. Dans un autre ordre rien ne casse : la centrale attend un agent 0.27.0, et l'agent réessaie tant que le catalogue ne connaît pas la route.
3. Les écrans, après leurs maquettes.
