# STORY-1402 : sur site, ouvrir l'assistance de Money Vibes depuis l'écran, et prévenir le dirigeant

Status: proposed. Fiche écrite le 2026-12-26 par A en relais ; B relit avant le code. Aucun code.

**Complexité :** forte (cinq dépôts, un écran)

**Épic :** EPIC-154. **Dépôts :** `agent-instance`, `prospera-plateforme` (contrats), `platform-catalog-service`, `auth-service`, le front de l'Administration.
**Dépend de :** 1198 (les ouvertures), 1379 (le rôle et le premier administrateur), 1399 (la route des commandes, `AGENT_AUTH_JWKS`). **Avant :** la première ouverture chez un client.
**Ancrage :** AD-9, AD-20, AD-37, FR-23, FR-35.

---

## Pourquoi

STORY-1198 a livré les deux ouvertures que tient l'agent : le **tunnel** et les **comptes Money Vibes**, bornés dans le temps et écrits au journal chaîné. Trois choses manquent avant de s'en servir chez un client. Constats relus dans le code le 2026-12-26 :

| Constat | Où |
|---|---|
| **Personne n'est prévenu.** Ouvrir, prolonger et fermer s'écrivent au journal et se lisent dans `GET /support` ; rien ne part vers quelqu'un | agent `src/support/support.ts` (`tour()`, `jouer()`), 1f541f2 |
| **Aucun écran ne peut ouvrir.** Une commande n'entre que par un fichier déposé dans `<echange>/commandes/support-*.json` | même fichier, `deposees()` ; la route d'AD-37 est nommée pour plus tard par D-1198-2 |
| **Fermer les comptes ne ferme rien.** L'agent tient l'ouverture, mais `auth-service` ne la lit pas : un compte `PLATFORM_*` se connecte et renouvelle sa session sur une instance de client, à toute heure. D-1198-5 le demandait à D ; rien n'est commencé (confirmé par D) | auth 1f93bb8 : ni `login`, ni `renouveler`, ni les autres ouvertures de session de `auth.service.ts` ne regardent l'ouverture |

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | **L'écran ouvre, prolonge et ferme**, séparément pour le tunnel et pour les comptes Money Vibes. Chaque geste passe par `POST /api/instance/v1/commandes` (1399), type `commande-support@1`, droit `instance:support:ouvrir` ; l'agent revérifie le jeton comme aujourd'hui | essais : chaque geste, sur chaque ouverture ; l'autre ne bouge pas ; sans le droit, refusé |
| AC-2 | L'écran montre l'état des deux ouvertures (qui, depuis quand, jusqu'à quand) et **le journal** : ouvertures, prolongations, fermetures, refus, et chaque session d'un opérateur avec sa durée | essai ; captures |
| AC-3 | **Un avis au dirigeant à chaque ouverture et à chaque prolongation**, même s'il a ouvert lui-même : qui, quand, jusqu'à quand, laquelle des deux. Même voie que `dernierRetour` (1399). Une fois par événement, même si le catalogue ou l'agent redémarre | essais : ouverture, deux prolongations, redémarrages |
| AC-4 | **Dirigeant inconnu, ou sans compte actif** : l'avis va aux autres porteurs du rôle « Administrateur de l'installation », et l'écran le dit | essais des deux cas, et du cas où personne ne peut le recevoir |
| AC-5 | ⛔ **Un envoi raté ne bloque ni ne ferme l'ouverture.** Il se rejoue ; puis l'écran et la supervision le montrent. Jamais d'adresse dans un journal | essais : courrier en panne, puis revenu ; courrier jamais configuré |
| AC-6 | ⛔ **Fermer est toujours possible**, y compris par le dirigeant : en gel, avis en échec, catalogue sans courrier, session de support en cours | un essai par cas |
| AC-7 | ⛔ **Auth, sur site : la connexion d'un compte `PLATFORM_*` est refusée** si l'ouverture des comptes est fermée, échue ou illisible. Fermé par défaut : l'agent injoignable, c'est fermé. Toutes les façons d'ouvrir une session sont tenues, second facteur compris | un essai par façon et par état, dont l'agent injoignable et une réponse hors contrat |
| AC-8 | ⛔ **Son renouvellement aussi** : à la fermeture ou à l'échéance, la session ne se prolonge plus. Le jeton d'accès déjà émis vit au plus 15 minutes (`JWT_ACCESS_TTL`) ; l'écran ne promet donc pas une coupure immédiate | essai : ouvert, connecté, fermé, renouvellement refusé |
| AC-9 | ⛔ **Rien ne change sur l'hébergé**, ni pour les comptes du client sur site : pas un appel de plus | essai, mêmes gestes en `PLATEFORME`, et d'un compte du client en `SITE` |
| AC-10 | Le refus d'un compte `PLATFORM_*` ne dit pas à un inconnu que le compte existe : il ne se lit qu'après un mot de passe juste | essai : mauvais mot de passe, même réponse qu'aujourd'hui |
| AC-11 | L'écran marche au clavier et à 360 pixels ; « Ouvrir » n'a jamais le focus à l'ouverture | captures à 1280 et 360 |

## Comment

**L'avis.** L'agent ne peut écrire à personne ; il dit l'événement au catalogue de l'espace réel, qui envoie. Un champ facultatif de plus dans `instance.version.en-service@1`, à côté de `dernierRetour` : `derniersAccesDuSupport`, une liste bornée de `{ id, ouverture, geste, par, le, jusqua }`. Une liste, et pas le seul dernier : une ouverture et sa prolongation peuvent tomber entre deux messages, et chacune a droit à son avis. Clé d'idempotence : l'identifiant de l'événement.

**Le nom de la personne.** Le journal de l'agent ne tient que le `sub` du jeton. Le catalogue demande le nom à auth au moment d'écrire l'avis ; s'il ne l'a pas, l'avis dit « un administrateur de l'installation ».

**Ce qu'auth lit.** L'agent sert déjà une adresse réservée aux services de l'espace, celle de l'heure (1389). Elle rend une chose de plus, `GET /comptes-money-vibes` : `{ ouvert, jusqua }`, et rien du tunnel ni du journal. Auth la lit à chaque connexion et à chaque renouvellement d'un compte `PLATFORM_*`, avec un délai court et sans garder la réponse.

## Les textes proposés

À arbitrer par Fable.

| Endroit | Texte |
|---|---|
| Titre de l'écran | « Assistance de Money Vibes » |
| Tunnel, fermé | « Fermé. Money Vibes ne peut pas atteindre votre installation. » |
| Tunnel, ouvert | « Ouvert jusqu'à 16 h 30 par Afi Mensah. Money Vibes peut atteindre votre installation à distance. » |
| Comptes, fermés | « Fermés. Aucun compte de Money Vibes ne peut se connecter à Prospera ici. » |
| Comptes, ouverts | « Ouverts jusqu'à 16 h 30 par Afi Mensah. Les personnes de Money Vibes qui vous aident peuvent se connecter à Prospera ici. » |
| Avant d'ouvrir le tunnel | « Money Vibes pourra atteindre votre installation pendant 2 heures. Chaque passage est noté ici, avec le nom de la personne et la durée. Vous pouvez fermer à tout moment. » |
| Avant d'ouvrir les comptes | « Les personnes de Money Vibes pourront se connecter à Prospera ici pendant 2 heures. Vous pouvez fermer à tout moment. » |
| Boutons | « Ouvrir pour 2 heures » / « Prolonger de 2 heures » / « Fermer maintenant » |
| Après la fermeture des comptes | « Fermés. Une personne déjà connectée peut encore lire ou agir pendant 15 minutes au plus. » |
| Avis, objet | « Assistance ouverte sur votre installation Prospera » / « Assistance prolongée sur votre installation Prospera » |
| Avis, corps | « Afi Mensah a ouvert l'accès à distance de Money Vibes le 12 janvier 2027 à 14 h 30, jusqu'à 16 h 30. Si vous ne l'attendiez pas, fermez-le dans Administration, Assistance de Money Vibes. » |
| Dirigeant inconnu | « Nous ne savons pas qui prévenir comme dirigeant. L'avis est allé aux autres administrateurs de l'installation. » |
| Dirigeant sans compte actif | « Le compte du dirigeant n'est pas actif. L'avis est allé aux autres administrateurs de l'installation. » |
| Avis pas parti | « L'avis n'a pas pu partir. Prévenez vous-même le dirigeant. L'assistance reste ouverte jusqu'à 16 h 30. » |
| Compte Money Vibes refusé | « L'accès de Money Vibes est fermé sur cette installation. Un administrateur de l'installation peut l'ouvrir. » |
| Sans le droit | « Seul un administrateur de l'installation peut ouvrir l'assistance de Money Vibes. » |

## À trancher par B

1. **La voie qu'auth lit.** Proposée : l'adresse de l'agent réservée aux services. L'autre voie, un message du bus, n'est pas signée ; quiconque écrit sur le bus ouvrirait les comptes. ⚠ Avec la voie proposée, l'agent arrêté ferme les comptes Money Vibes, donc aussi le dépannage par l'écran d'un agent en panne : le secours reste la machine.
2. **Le nombre d'avis.** 1399 en limite trois par jour. Ici, aucun plafond : chaque ouverture se dit. Une ouverture dure au plus 8 heures devant soi, mais on peut la prolonger souvent.
3. **Qui est « le dirigeant ».** La personne nommée à la naissance (1379), tant qu'un changement signé ne l'a pas remplacée. À confirmer.

## Hors de cette story

- Le bout Money Vibes du tunnel, et la liste des opérateurs : centrale, STORY-1198.
- L'engagement de Money Vibes sur ce que ses personnes font une fois entrées : au contrat, à un juriste.
