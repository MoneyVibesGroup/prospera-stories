# STORY-1403 : la centrale reconnaît les personnes de Money Vibes

Status: proposed. Fiche écrite le 2026-12-26 par A en relais, à relire par B avant tout code.

**Complexité :** forte (quatre dépôts)

**Épic :** EPIC-148. **Dépôts :** `centrale-service`, `prospera-auth-service` (les droits, et leurs trois autres copies), `prospera-plateforme` (contrats), `agent-instance`.
**Dépend de :** 1379. **Avant :** la première installation chez un client. **Après elle :** AP-64, les écrans de la console.

---

## Pourquoi

Lu dans `centrale-service` (`src/http.ts`, `src/operateur.ts`, `src/support.ts`) :

- hors simulation, **toutes** les routes d'opérateur répondent `503 OPERATEUR_NON_LIVRE` : ni jeton d'enrôlement, ni version cible, ni ordre de naissance, ni accès au tunnel. Aucune installation chez un vrai client ne peut commencer ;
- en simulation, l'auteur d'un geste vient du **corps** de la demande. « Deux personnes » (STORY-1379) est donc déclaré, pas prouvé ;
- le journal du client montre un identifiant d'opérateur que personne n'a vérifié.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | La centrale vérifie le jeton de la console : RS256 seulement, signé par une clé de l'auth **de Money Vibes**, émetteur, audience et `exp`. Un jeton de client, d'une instance ou d'une autre audience est refusé (401) | un essai par refus, mutations |
| AC-2 | Les clés de l'auth sont illisibles, ou l'identifiant de clé est inconnu : **refus**, jamais un passage. Une clé neuve est relue une fois, avec une borne : un flot de jetons à clé inconnue ne ferme pas la porte aux bons (paquet `cles-idp`, MNV-1341) | essais |
| AC-3 | Un droit par geste (tableau plus bas), lu dans le jeton. Absent : 403, et rien n'est fait | un essai par route, tenu par une liste fermée : une route neuve sans droit fait échouer l'essai |
| AC-4 | **Préparer et approuver sont deux droits.** Qui porte les deux n'approuve jamais ce qu'il a préparé : la comparaison porte sur l'identifiant du compte, pas sur un nom ni une adresse | essai et mutation |
| AC-5 | L'auteur vient **toujours** du jeton. Un auteur écrit dans le corps est refusé (400 `AUTEUR_DANS_LE_CORPS`) hors simulation, pas ignoré | essai par geste ; l'essai de 1379 « un seul endroit dit qui agit » tient toujours |
| AC-6 | Un geste **qui signe ou qui ouvre** relit, auprès de l'auth, que le compte est actif et porte encore ce droit : un jeton vit après une suspension. Auth ne répond pas : refus | essai : suspendu il y a une minute, jeton encore bon |
| AC-7 | La simulation est refusée hors de l'environnement `test` : la centrale ne démarre pas | essai de démarrage, pour chaque réglage de simulation |
| AC-8 | Chaque geste, accepté ou refusé, est au journal de la centrale : qui (identifiant), quoi, quelle instance, quand. Ni jeton, ni adresse, ni nom du client | essai à valeur témoin |
| AC-9 | Le tunnel transmet l'identifiant **et le nom** de la personne à l'installation. Champ facultatif : un agent plus ancien l'ignore et montre l'identifiant seul | cas de contrat dans les deux sens |
| AC-10 | Chez le client, le journal dit « avec le nom de la personne, l'heure et la durée », le nom suivi de l'identifiant (textes : `arbitrage-1402.md`, C1). Sans nom reçu, le texte d'avant reste | essai des deux cas |
| AC-11 | **Couper et refuser** une instance : le tunnel et ses accès tombent, et toute nouvelle liaison est refusée jusqu'à ce qu'une personne lève le refus. Gardé en base : il tient après un redémarrage | essai, redémarrage compris |
| AC-12 | Couper est un droit large ; lever le refus est réservé à un administrateur | essai |
| AC-13 | Un accès au tunnel tombe avec la suspension du compte ou à la fin de la session, pas seulement à l'échéance de l'ouverture | essai |

## Un droit par geste (proposé)

| Droit | Gestes | Signe ou ouvre ? |
|---|---|---|
| `centrale:parc:consulter` | parc, alertes, correctifs, maintenance, montage, mise à jour, modules, support, consentements, indicateurs, repères | non |
| `centrale:instance:enroler` | donner un jeton d'enrôlement | **oui** |
| `centrale:contrat:tenir` | contrat du client, modules et avenant d'une licence | **oui** |
| `centrale:version:publier` | publier une version | **oui** |
| `centrale:version:viser` | version cible et fenêtre d'une instance, report d'un correctif | **oui** |
| `centrale:naissance:preparer` | préparer un ordre de naissance, l'effacer | non |
| `centrale:naissance:approuver` | approuver, donc faire signer | **oui** |
| `centrale:export:approuver` | approuver un manifeste d'export (responsable des données) | **oui** |
| `centrale:support:acceder` | ouvrir un accès par le tunnel | **oui** |
| `centrale:support:couper` | couper et refuser | non, il ferme |
| `centrale:support:retablir` | lever le refus | **oui** |

Les « tours » (supervision, correctifs, maintenance) prennent un instant dans le corps : ils servent aux essais et **restent fermés hors `test`**, sans droit.

## Points d'attention, lus dans le code

- **Le catalogue des droits existe en quatre copies**, à l'octet près : auth, kyc, catalogue, admin-panel. En oublier une fait refuser en 400 un rôle qu'auth accepte.
- **La taille du jeton est bornée**, et auth refuse de démarrer si le membre le plus chargé dépasse la limite. Une audience de plus pèse sur **tous** les jetons : mesurer avant, avec les onze droits. Si cela ne tient pas, un jeton à part pour la centrale, demandé par la console.
- **L'accès au tunnel est un port sur la boucle locale de la centrale.** Le jeton prouve qui l'a fait ouvrir, pas qui s'y connecte : toute personne ayant un accès à cette machine passerait sous le nom d'une autre. Chaque connexion doit donc être rattachée à la personne (point 1).
- `quiAgit` (`src/operateur.ts`) est la seule fonction à remplacer. Elle devient asynchrone, et rend un refus au lieu d'un texte vide.

## Reste à trancher par B

1. **Le tunnel** : comment prouver qui utilise l'accès. Proposé : la connexion passe par la console, avec un secret à usage unique lié à la session, et le port local disparaît.
2. **La relecture du compte (AC-6)** : auth n'a pas de route qui dise à un autre programme « ce compte est actif et porte encore ce droit ». Proposé : une route interne étroite, une seule question, deux réponses, pour la centrale seule.
3. **L'audience** : une audience `centrale` dans tous les jetons, ou un jeton à part. À décider sur la mesure.
4. **Les rôles de la console** : qui reçoit quel droit le premier jour. Ils se composent sans code ; au moins deux personnes doivent pouvoir signer un ordre de naissance, sinon aucune installation ne part.

## Ce que cette story rend possible ailleurs

- **Écran de l'assistance (STORY-1402)** : la phrase « demandez que l'accès soit coupé de leur côté » en a été retirée, parce que c'était impossible. Elle redevient vraie avec AC-11 : à redemander à Fable, avec le moyen de joindre Money Vibes.
- **STORY-1406** (remplacer l'administrateur) : il faudra deux personnes pour ordonner et **une seule pour arrêter**. Son droit d'arrêter se crée avec elle, pas ici ; `quiAgit` et la règle des deux personnes se réemploient tels quels.

## Pas ici

- **Les écrans de la console** pour ces gestes : AP-64. Sans elle, ces gestes se feraient par des appels à la main.
- Remplacer **tous** les administrateurs d'une installation en service : STORY-1406, qui s'appuie sur celle-ci.
- Porter à auth le dirigeant changé par l'état voulu signé : STORY-1405.
- Ouvrir l'assistance côté client, et prévenir le dirigeant : STORY-1402.
