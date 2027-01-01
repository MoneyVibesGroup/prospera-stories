# STORY-1359 : toute personne de Money Vibes se connecte avec un second code

Status: proposed  <!-- fiche écrite le 2027-01-01 par le groupe B ; numéro réservé le 2026-12-25 ; aucun code -->

**Épic :** EPIC-277 (CH-P6, la sécurité des comptes) · **Groupe :** B · **Complexité :** moyenne
**Dépôts :** `prospera-auth-service` ; `prospera-recette` et le compose commun pour l'amorçage
**Décision :** arbitrage du PO n° 29 du 2026-12-23 (imposé, sans interrupteur ; une commande d'exploitation pour l'opérateur seul)
**S'appuie sur :** STORY-1171 et STORY-1172 (second facteur, enrôlement conduit à la connexion), FE-166 (la console sait enrôler),
AP-60 (l'équipe Money Vibes et ses rôles)

## Le constat

Lu dans `prospera-auth-service` (5391f82, chaîne de D pas encore fusionnée) et dans la console (`a-console-suite-3`, PR #88).

- Un compte qui porte un rôle de plateforme entre aujourd'hui avec son seul mot de passe. `RegleSecondFacteurService.vise()` ne
  regarde que la règle de l'organisation de la personne, `FACULTATIVE` par défaut.
- Ces comptes changent le dirigeant d'un cabinet et réinitialisent le second facteur d'un membre. Certains gestes exigent déjà un
  second facteur (`PorteDuSupportService`, `acces-a-la-centrale.service.ts`) : la personne l'apprend à la fin du geste.
- Quand un second facteur s'active, la piste garde une ligne mais **le titulaire n'est pas prévenu**. Qui vole un mot de passe
  d'opérateur peut enrôler son propre téléphone sans que personne le sache.
- Un administrateur seul qui perd son téléphone et ses codes de secours n'a aucune issue, sauf une retouche en base.

## Ce que la story fait

### 1. Imposer, à la connexion et au renouvellement

- `enrolementImpose(userId)` est vrai dès que `platformRole` n'est pas nul : les sept rôles d'aujourd'hui, et tout rôle futur.
  Aucune liste de rôles dans le code.
- Le défi d'enrôlement de STORY-1172 sert tel quel : aucun jeton et aucune session avant le premier code.
- Une session ouverte sans second facteur actif ne se renouvelle pas : elle se ferme, `SECOND_FACTEUR_A_ACTIVER`. Elle dure donc
  au plus le temps d'un jeton d'accès. Le chemin existe ; il ne visait pas ces comptes.
- Un rôle de plateforme donné à une personne déjà connectée a le même effet à son prochain renouvellement.
- Un rôle retiré lève l'exigence, sauf si le cabinet de la personne l'impose ou si une réinitialisation l'exige encore.
- **Aucune variable d'environnement ne coupe cette règle.**

### 2. Dire la bonne raison

- `GET …/second-facteur` : `imposeParLeCabinet` garde son sens. Un champ **ajouté**, `imposeParLaPlateforme`, dit l'autre raison.
  Les deux peuvent être vrais.
- `retirer()` refuse avec le code connu des écrans, 409 `SECOND_FACTEUR_IMPOSE`. Pour un opérateur, le message ne parle ni de
  cabinet ni d'associé : « Votre accès à Money Vibes exige la double authentification. Elle ne peut pas être retirée. »

### 3. Prévenir le titulaire

- Chaque activation envoie un e-mail au titulaire, pour **tous** les comptes, membres d'un cabinet compris. Il dit la date, et quoi
  faire si ce n'est pas lui. Il ne contient ni code, ni secret, ni lien qui agit.
- Il part après l'écriture de l'activation. Un envoi impossible est journalisé et n'annule pas l'activation.

### 4. La commande d'exploitation

Pour l'administrateur qui a perdu son téléphone **et** ses dix codes de secours.

```
node dist/seeds/rearmer-un-operateur.js --compte <adresse> --motif "<motif>"
```

- Même forme que `creer-la-plateforme` : lancée à la main dans l'image livrée, jamais au démarrage. **Aucune route.**
- Elle refuse, sans rien écrire : un compte inconnu, supprimé ou sans rôle de plateforme ; un compte sans second facteur actif ;
  un motif vide. Chaque refus dit quoi faire.
- Dans une transaction : le second facteur et ses codes de secours effacés, les sessions et les défis ouverts fermés, une ligne
  d'audit avec le motif et l'origine « commande d'exploitation ». Le mot de passe ne change pas.
- Puis un e-mail au titulaire et à tous les `PLATFORM_ADMIN` actifs. La commande dit combien sont partis.
- Elle n'affiche et ne journalise ni adresse ni secret. À la prochaine connexion, la personne enrôle un nouveau téléphone.
- La ligne d'audit : `AdminAuditLog` exige aujourd'hui un `actorId` et une organisation. Une commande n'a pas d'acteur connu : on
  n'écrit pas la cible à sa place. Pour cette seule action, `actorId` devient facultatif. L'organisation est `plateforme` ; elle
  est absente là où `plateforme` n'existe pas (chez un client, ou avant `creer-la-plateforme`), comme pour
  `MEMBER_OLD_EMAIL_CHECKED`. Les lecteurs du journal acceptent une ligne sans acteur. Jamais de réarmement sans ligne.
- Section « Un opérateur a perdu son téléphone » dans la procédure d'exploitation : codes de secours d'abord, puis vérifier de vive
  voix qui demande, puis la commande.

### 5. Ce qui casserait sinon

- **La recette croisée** : `jetonDePlateforme()` (`paquets/recette-croisee/src/amorcage.ts`) lit `accessToken` après un simple mot
  de passe. Elle doit s'enrôler, garder le secret de recette et passer le code. Chercher de même tout essai d'écran ou amorçage
  qui se connecte en `PLATFORM_ADMIN` : la liste des lieux trouvés entre dans la PR.
- **Le compose commun** ne pose pas `SECOND_FACTEUR_CLE`. Sans elle, l'enrôlement répond 503 et personne de Money Vibes n'entre.
  Une valeur de développement est à poser avant l'image. Chez un client, `raccordements/auth.json` l'exige déjà.

## Critères d'acceptation

1. Pour **chaque** rôle de plateforme, un compte sans second facteur reçoit le défi d'enrôlement à la connexion, sans jeton ni
   session. Un rôle inconnu du code, ajouté en base, a le même effet.
2. Après le premier code, la session s'ouvre ; à la connexion suivante, le code est demandé.
3. Une session d'opérateur ouverte avant la livraison, sans second facteur, est refusée au renouvellement et fermée.
4. Un opérateur ne peut pas retirer son second facteur ; le texte ne parle pas de cabinet. Rôle retiré : il le peut.
5. Un membre de cabinet sans rôle de plateforme garde exactement le comportement de STORY-1172.
6. Un compte sans mot de passe et les jetons de service ne sont pas visés.
7. Une activation envoie un e-mail au titulaire ; l'envoi en panne n'annule rien et se voit au journal.
8. La commande : chaque refus laisse la base identique ; un succès écrit tout, ou rien si la transaction échoue.
9. Ni l'écran de la commande, ni le journal, ni l'e-mail ne contiennent un secret ; l'adresse ne paraît ni à l'écran ni au journal.
10. Sans `SECOND_FACTEUR_CLE`, la connexion d'un opérateur répond 503 `SECOND_FACTEUR_NON_CONFIGURE`. Elle n'ouvre **jamais** une
    session sans code.
11. Fautes volontaires vues par les essais : la règle oubliée au renouvellement, un rôle exclu, l'e-mail oublié, les sessions non
    fermées par la commande.
12. Sur site : accès fermé, un opérateur sans second facteur est refusé sans défi ; accès ouvert, il est conduit à l'enrôlement.
13. La recette croisée va au bout avec la règle en place. Une personne se connecte à la console réelle et s'y enrôle.

## Chez un client

Les comptes de Money Vibes y portent aussi un `platformRole` (`AccesMoneyVibesService`, STORY-1402) : la règle les vise.

- L'ordre ne change pas : l'accès ouvert par le client d'abord, le second facteur ensuite. Un accès fermé refuse avant tout
  enrôlement, et un enrôlement commencé ne survit pas à une fermeture.
- La commande y marche aussi. S'il n'y a pas d'autre `PLATFORM_ADMIN` à prévenir, elle le dit et réussit quand même.

## À vérifier en ouvrant la story

- Le BFF de la console rend le défi d'enrôlement sans l'appauvrir (à lire sur la tête qui sera en service).

## Ordre de livraison

1. La chaîne auth de D, puis la console qui enrôle (PR #88), **en service**.
2. Deux comptes `PLATFORM_ADMIN` au moins.
3. L'utilisateur est **prévenu, avec la date** : il devra enrôler un téléphone et garder ses codes de secours hors ligne.
4. L'image d'auth qui porte cette story.

À faire avant la première installation chez un client, et avant d'inviter un commercial (`PLATFORM_SALES`).

## Hors périmètre

- Les clés de sécurité physiques et le SMS (D-L8-6).
- Qu'un opérateur réinitialise le second facteur d'un autre par l'application : refusé par l'arbitrage n° 11.
