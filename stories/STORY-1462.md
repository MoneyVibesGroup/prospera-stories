# STORY-1462 : débloquer un membre qui a perdu sa double authentification

Status: in-progress. Fiche écrite le 2026-12-30 par A, relevée en écrivant STORY-1455. Arbitrée par Fable le même jour, par délégation
de l'utilisateur (`arbitrage-1455-1408.md`, point a), puis `arbitrage-1462.md`, qui remplace les textes du premier.
**Complexité :** petite. **Dépôts :** `prospera-app` (l'écran de la coque), `auth-service` (la route),
`prospera-frontend-expert-comptable` (écran de FE-166, complété), `notification-service` (les courriels).
**Pour :** avant la première installation chez un client. Pas obligatoire pour le test de la v1.0.

---

## Pourquoi

Une personne qui a perdu son téléphone et ses codes de secours reste dehors. Le service sait réinitialiser sa double authentification
(`POST /users/:id/second-facteur/reinitialisation`, et une route pour le support).

**Corrigé le 2026-12-30.** La fiche disait qu'aucun écran n'appelait cette route. C'est faux pour le cabinet : FE-166 l'a fait
(prospera-frontend-expert-comptable#181, en brouillon, non fusionnée). Rien n'existait dans la coque ni dans la console.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Dans la liste des membres, un administrateur peut réinitialiser la double authentification d'un autre membre. Jamais la sienne |
| AC-2 | Il redonne son propre code avant le geste ; la route l'exige |
| AC-3 | Un motif est obligatoire : téléphone perdu ou volé, téléphone changé, autre raison (quelques mots). Il reste au journal, avec le nom et la date |
| AC-4 | La fenêtre dit l'effet avant de confirmer : sessions fermées, mot de passe puis double authentification à configurer de nouveau (même si l'organisation la laisse facultative), anciens codes sans valeur, personne prévenue par courriel |
| AC-5 | La personne et les autres administrateurs reçoivent un courriel, sans lien. S'il n'y a pas d'autre administrateur, l'écran le dit avant de confirmer |
| AC-6 | Le seul administrateur ne peut pas se débloquer seul : l'écran dit de prévenir Money Vibes, avec le numéro |
| AC-7 | Réponse perdue : l'écran ne dit ni « fait » ni « refusé », et propose de relire |
| AC-8 | Le même écran existe dans la coque, pour les autres métiers |
| AC-9 | Un administrateur sans double authentification active ne peut pas faire ce geste, même avec son mot de passe : l'écran dit quoi faire |
| AC-10 | Le geste reste ouvert quand le module Administration est en lecture seule |

Textes de la fenêtre et des courriels : dans `arbitrage-1462.md`. Le mot est « double authentification », partout ; aucun genre deviné.

## Le seul administrateur

La route du support existe. Il faut un écran dans la console, ou une marche à suivre écrite pour Money Vibes : question posée à
l'utilisateur. B prouve que cette route se joint dans une installation chez un client.

## État au 2026-12-30

Tout est écrit, rien n'est fusionné, et aucun geste n'a encore été joué sur une vraie installation. « Écrit » veut dire dans le code ; pour
auth, vérifié en lisant le code et son contrat.

| Part | Où | État |
|---|---|---|
| notification | prospera-notification-service#123, `420e079` | brouillon |
| auth | `1ef82c4`, dans la branche `MNV-auth-1451-1456` (prospera-auth-service#113) | pas de PR à part |
| Coque | prospera-app#37 | brouillon |
| Cabinet | prospera-frontend-expert-comptable#239, posée sur #181 (FE-166) | brouillon |
| Maquette | prospera-stories#2211 | brouillon |

Joué pour les écrans : les règles pures seulement (14 essais pour la coque, 47 pour le cabinet). Restent à jouer : essais des composants,
types, eslint, images, build, navigateur, et le geste sur une pile avec le nouvel auth.

| # | auth | Coque (#37) | Cabinet (#239) |
|:--:|---|---|---|
| AC-1 | Écrit : administrateur seulement, soi-même refusé | Écrit | Écrit |
| AC-2 | Écrit : le code est vérifié avant de lire le membre visé ; cinq demandes par minute | Écrit | Écrit : champ du code, effacé après chaque essai |
| AC-3 | Écrit : motif, auteur et date, dans la même transaction que l'effacement (prouvé par D sur MongoDB, 3 essais sur 3) | Écrit, trois raisons | Écrit, trois raisons, sans « Départ » |
| AC-4 | Écrit : redemandée à la connexion suivante, même facultative | Écrit | Écrit : dit avant de confirmer |
| AC-5 | Écrit : la réponse dit si la personne et les autres administrateurs sont prévenus ; la vue des membres dit combien de personnes administrent | Écrit | Écrit |
| AC-6 | Sans objet | Écrit : bas de la liste, et écran « Un code de secours » | Écrit, sans le numéro : il viendra avec prospera-frontend-expert-comptable#238 |
| AC-7 | Sans objet | Écrit | Écrit |
| AC-8 | Sans objet | Écrit | Sans objet |
| AC-9 | Écrit : 409 `SECOND_FACTEUR_DE_L_ASSOCIE_REQUIS` | Écrit : renvoie à Money Vibes, tant que « Mon profil » ne permet pas de l'activer | Écrit : mène à « Mon profil » |
| AC-10 | Lu : ni la route ni ses gardes ne regardent l'état d'un module | Écrit ; lu : le serveur de la coque ne la ferme pas non plus | Lu : aucun module ne ferme la page des utilisateurs |

## Livraison

**notification (`420e079`, sa PR #123), auth, l'écran du cabinet et la coque partent dans la même livraison.** Le modèle du courriel au membre
exige maintenant `date`, que l'ancien auth n'envoie pas, et l'ordre inverse échoue aussi. Le nouvel auth exige `code` : l'ancien écran du
cabinet ne marche plus avec lui. Il n'y a aucun client réel, donc pas de version de transition.

## Limite connue

Un compte membre de deux organisations peut être réinitialisé par un administrateur de l'une ; les administrateurs de l'autre ne le sauront
pas. Le nouvel enrôlement forcé et le courriel au membre limitent le risque.

### Choix du cabinet

- Les mêmes mots que la coque, sauf « piste » (là-bas « journal ») et « cabinet » (là-bas « organisation »), les mots de cet écran.

### Qui d'autre administre (les deux écrans)

- Le compte vient d'auth (`administrateursActifs`, sur toute l'organisation) : ni la liste des utilisateurs, ni une liste coupée n'y changent rien.
- Une seule personne administre : « Vous êtes la seule personne à administrer : personne d'autre ne sera prévenu. »
- Deux personnes, et l'on réinitialise l'autre : « {nom} et vous êtes les deux seules personnes à administrer : personne d'autre ne sera prévenu. »
- La lecture échoue, ou le compte manque : l'écran n'affirme rien.

### Choix de la coque

- « Si cette personne a quitté l'entreprise, désactivez plutôt son compte. » n'est **pas** affiché : ce geste n'existe pas dans la coque
  (seul le rôle d'un membre s'y change). auth a la route (`PATCH /users/:id`, `status`).
- Le numéro et les heures viennent du réglage de STORY-1402. Sans réglage, la phrase renvoie au contrat.
- La clé est hors de la garde d'écriture des modules (AD-7) : seule exception, écrite dans `src/coque/bandeaux/README.md`.

## Hors périmètre

- Activer soi-même sa double authentification dans la coque : autre story, avant la première installation servie par la coque.
- La liste des appareils connectés : après la première installation.
