# STORY-1462 : débloquer un membre qui a perdu sa double authentification

Status: in-progress. Fiche écrite le 2026-12-30 par A, relevée en écrivant STORY-1455. Arbitrée par Fable le même jour, par délégation
de l'utilisateur (`arbitrage-1455-1408.md`, point a), puis `arbitrage-1462.md`, qui remplace les textes du premier.
**Complexité :** petite. **Dépôts :** `prospera-app` (l'écran de la coque), `auth-service` (il manque des contrôles),
`prospera-frontend-expert-comptable` (l'écran existe déjà, à compléter).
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
| AC-2 | Il redonne son propre code avant le geste. À prouver que la route l'exige ; sinon, auth est corrigé |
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

L'écran de la coque est écrit (prospera-app#37), sa maquette aussi (prospera-stories#2211). Les deux sont en brouillon. **Rien ne se
fusionne avant qu'auth accepte le code de l'administrateur** : aujourd'hui, l'envoyer est refusé (400).

« Lu » veut dire vérifié dans le code, pas joué. Pour la coque, seules les règles pures ont été jouées (31 essais avec ceux du module) : les essais des
composants, les types, eslint, le build et le navigateur restent à jouer.

| # | auth | Coque (#37) | Cabinet (FE-166, #181) |
|:--:|---|---|---|
| AC-1 | Lu : administrateur seulement, soi-même refusé | Écrit | Lu : fait |
| AC-2 | **Manque** : aucun code n'est demandé | Écrit, attend auth | **Manque** : aucun champ |
| AC-3 | Lu : motif obligatoire, gardé avec l'auteur et la date. Mais l'effacement et la trace ne sont pas dans une même transaction | Écrit, trois raisons | Lu : fait, avec « Départ », à retirer |
| AC-4 | Lu : sessions fermées, codes effacés. **Manque** : si la règle est facultative, elle n'est pas redemandée | Écrit ; le dit après coup dans ce cas | **Manque** : l'effet n'est pas dit avant de confirmer |
| AC-5 | Lu : la personne est prévenue, sans lien. **Manque** : les autres administrateurs | Écrit : prévient quand il n'y en a pas d'autre, et dit si le courriel est parti | **Manque** |
| AC-6 | Sans objet | Écrit : bas de la liste, et écran « Un code de secours » | **Manque** |
| AC-7 | Sans objet | Écrit | **Manque** : dit « Connexion impossible », sans proposer de relire |
| AC-8 | Sans objet | Écrit | Sans objet |
| AC-9 | **Manque** : 409 `SECOND_FACTEUR_DE_L_ASSOCIE_REQUIS` | Écrit : renvoie à Money Vibes, tant que « Mon profil » ne permet pas de l'activer | **Manque** |
| AC-10 | Lu : ni la route ni ses gardes ne regardent l'état d'un module | Écrit | Non regardé |

### À faire dans auth (D)

1. Demander `code` et le vérifier avant de lire le membre visé, comme le fait la route du support. Si celle de l'administrateur n'est
   pas active, répondre `SECOND_FACTEUR_DE_L_ASSOCIE_REQUIS`, pas `SECOND_FACTEUR_INACTIF`, qui parle du membre. Limiter les
   essais rapprochés, comme la route du support. L'écran du cabinet doit envoyer le code au même moment, sinon il casse.
2. Redemander la double authentification à la prochaine connexion, même quand la règle est facultative.
3. Prévenir les autres administrateurs par courriel (texte : arbitrage, point h). **Avant la première installation** : le journal ne se
   lit pas dans la coque, ce courriel est le seul témoin.
4. Mettre l'effacement, la fermeture des sessions et la trace dans une même transaction.
5. Dire dans la réponse si le courriel de la personne est parti en file (`membrePrevenu`, comme la route du support).
6. Reprendre le courriel au membre (texte : arbitrage, point i). Il dit « associé de votre cabinet » : faux pour les autres métiers.

### À faire dans le cabinet (D)

Le champ du code, l'effet dit avant de confirmer, la phrase pour le seul administrateur, et la réponse perdue. Retirer « Départ » des raisons.

### Choix de la coque

- « Si cette personne a quitté l'entreprise, désactivez plutôt son compte. » n'est **pas** affiché : ce geste n'existe pas dans la coque
  (seul le rôle d'un membre s'y change). auth a la route (`PATCH /users/:id`, `status`).
- Le numéro et les heures viennent du réglage de STORY-1402. Sans réglage, la phrase renvoie au contrat.
- La clé est hors de la garde d'écriture des modules (AD-7) : seule exception, écrite dans `src/coque/bandeaux/README.md`.

## Hors périmètre

- Activer soi-même sa double authentification dans la coque : autre story, avant la première installation servie par la coque.
- La liste des appareils connectés : après la première installation.
