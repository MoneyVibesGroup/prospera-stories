# STORY-1406 : remplacer l'administrateur d'une installation en service

Status: in-progress. Fiche écrite le 2027-01-01 par A, d'après la réponse de B (`reponse-B-1405-1406.md`) et l'arbitrage de Fable du 26/12 (`arbitrage-1405-1406.md`, §2). Chaque fait est lu dans le code des têtes de la chaîne d'installation.

**Complexité :** forte (six dépôts)

**Épic :** EPIC-148. **Dépôts :** `prospera-plateforme` (contrat, règle), `prospera-centrale`, `agent-instance`, `platform-catalog-service`, `prospera-auth-service`, `admin-panel` (BFF de la console).
**Dépend de :** 1379 (ordres signés, rôle « Administrateur de l'installation »), 1383 (mise en service), 1403 (deux personnes à la centrale), 1405 (dirigeant signé), 1434 (refuser, retirer une demande).
**Demande à un autre groupe :** six modèles de courrier dans `prospera-notification-service` (D), à fusionner avant auth.
**Hors de cette story :** les écrans (console, bandeau de la coque) et la voie de la personne seule de 1383, qui attendent cette story.
**Ancrage :** spine du moteur, AD-7, AD-9, AD-13, AD-15, AD-28.

---

## Pourquoi

Sur une installation chez le client, seul un administrateur de l'installation en place, ou le dirigeant, peut en nommer un autre. Si l'unique administrateur est parti et que le dirigeant n'a pas de compte, **plus personne ne peut nommer personne**. Il faut une voie par Money Vibes. C'est aussi la voie qu'un fraudeur essaierait : elle est donc lente, annoncée, et facile à arrêter.

## Le parcours

1. L'entreprise écrit à Money Vibes. Une personne de Money Vibes rappelle au numéro du contrat, puis **prépare** la nomination à la console : qui est nommé, qui l'a demandée, la référence de la demande écrite.
2. Une **autre** personne la compare au contrat et l'**approuve**. La centrale signe l'ordre.
3. L'agent le reçoit au contact suivant, le vérifie et le remet au catalogue du **réel**, qui le revérifie et le dit à auth.
4. auth juge la personne nommée, puis **avise** le dirigeant, les administrateurs connus même partis, et la personne nommée. **Les 7 jours partent du premier avis parti.** Un bandeau le dit à tous les comptes connectés.
5. La veille, un rappel part.
6. Pendant ces 7 jours :
   - une **seule** personne de Money Vibes arrête la nomination, avec un motif ; elle ne repart pas ;
   - un administrateur ou le dirigeant **se connecte** : la nomination est refusée toute seule.
7. À l'échéance, auth juge de nouveau et nomme. La personne reçoit le rôle ; sans compte, elle est invitée. Un dernier avis part.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | **Deux personnes pour ordonner.** Qui a préparé n'approuve pas ; l'approbation porte l'empreinte de ce qui a été lu. Préparer, approuver, refuser, retirer : chacun a son droit | un essai par refus, mutations |
| AC-2 | La préparation exige qui a demandé, la référence de la demande écrite et le rappel fait au numéro du contrat | essai par champ |
| AC-3 | **Une seule personne arrête, avec un motif.** Le geste est au journal ; le motif reste à la centrale. Un ordre arrêté ne repart pas, même redonné, même après un redémarrage | essais centrale, agent et auth |
| AC-4 | **7 jours pleins, comptés depuis le premier avis parti.** Ni l'ordre, ni la centrale, ni l'horloge de la machine du client ne les raccourcit | essais, mutations |
| AC-5 | Aucun avis n'a pu partir : le délai ne commence pas, et la centrale le lit (`AVIS_PAS_PARTI`) | essai |
| AC-6 | **auth rejuge, à chaque remise et au moment d'écrire** : un administrateur ou le dirigeant qui s'est connecté depuis l'ordre ⇒ `ADMINISTRATEUR_ACTIF` ou `DIRIGEANT_ACTIF`, rien ne change, tous sont avisés | essais, mutations, essai d'une connexion pendant l'écriture |
| AC-7 | L'effet attend un contact réussi avec la centrale **après** l'échéance : un arrêt signé à temps arrive toujours avant. Centrale injoignable : l'effet attend | essais agent et auth |
| AC-8 | L'ordre nomme **une** personne et ne touche à aucun autre compte : ni rôle retiré, ni compte désactivé, `dirigeantId` inchangé | essai sur toutes les écritures |
| AC-9 | La personne est reconnue **par son adresse** : membre actif ou invité ⇒ il reçoit le rôle ; adresse inconnue ⇒ un compte est créé et invité à l'échéance, pas avant | un essai par cas |
| AC-10 | Refusés dès la réception, sans avis : compte désactivé, compte supprimé, compte d'une autre organisation ou de la plateforme, client du cabinet, compte du jeu, déjà administrateur en place | un essai par cas |
| AC-11 | Trois avis (ordre, veille, effet), plus un si la nomination est arrêtée ou refusée. Chacun part une fois ; un envoi manqué repart. **Aucun lien** | essais |
| AC-12 | Le bandeau se lit par tout membre connecté, pendant l'attente seulement ; un client du cabinet ne le lit pas | essai |
| AC-13 | auth n'agit que sur un ordre **signé et revérifié par le catalogue** ; une fausse signature, une autre instance, une clé révoquée, un numéro plus ancien ne font rien | vecteurs, un essai par refus |
| AC-14 | Hébergé, ou dans l'essai : rien de tout cela n'existe (404) | essai par route |
| AC-15 | Ni nom, ni adresse au journal de l'agent, de la centrale ou du catalogue ; après la fin, auth oublie l'adresse de l'ordre | essais |
| AC-16 | La centrale ne donne l'ordre qu'à un agent ≥ 0.28.0 | essai |

## Les choix faits

- **D-1406-1. Un seul type d'ordre, `ordre-de-remplacement`**, qui nomme (`administrateur`) ou arrête (`arrete` : un numéro). Un arrêt est donc un ordre plus haut du même type : la règle du numéro croissant suffit à empêcher l'ordre arrêté de revenir, partout.
- **D-1406-2. Le délai vit dans auth, sans minuteur.** L'agent remet le même ordre toutes les cinq minutes, puis une fois par heure pendant l'attente ; chaque remise fait avancer. L'heure est l'heure scellée du catalogue, pas celle de la machine, que le client peut avancer. La remise est refusée (`DELAI_TROP_COURT`) si l'ordre expire avant les 7 jours.
- **D-1406-3. « Actif » veut dire : s'est connecté depuis l'ordre.** L'état du compte ne suffit pas : auth interdit de désactiver ou de supprimer le dernier administrateur (`garderUnPorteur`), donc **un administrateur parti garde un compte actif** et la voie serait toujours refusée. La règle lit `derniereActiviteAt` (FE-166). Se connecter suffit donc à arrêter. ⚠ Point du PO.
- **D-1406-4. La personne nommée ne compte pas** parmi celles dont la connexion arrête : le dirigeant, seul restant, peut être nommé.
- **D-1406-5. Le premier avis part directement**, pas par la file : auth doit savoir que notification l'a accepté pour dater l'effet, que le texte annonce. Il compte s'il va à une **autre** personne que celle qui est nommée ; s'il n'y a personne d'autre à prévenir, le sien compte, sinon rien n'avancerait jamais. ⚠ Point du PO. Les suivants passent par la file.
- **D-1406-6. Un contact par heure pendant l'attente**, et un dès l'échéance. Le contact ordinaire est quotidien : un arrêt mettrait un jour à se voir. L'effet vient donc quelques minutes après l'heure annoncée, jamais avant.
- **D-1406-7. Le rôle du compte créé.** « Membre » (`TENANT_USER`) s'il reste à l'organisation un administrateur qui n'administre pas l'installation ; sinon « Administrateur » (`TENANT_ADMIN`), sans quoi personne ne pourrait inviter. Un membre déjà là garde son rôle. ⚠ Point du PO : dans un cabinet, « Administrateur » ouvre les dossiers.
- **D-1406-8. Les droits existants de la centrale suffisent** : `centrale:naissance:preparer` prépare et retire, `centrale:naissance:approuver` approuve, refuse et **arrête**. Aucun droit neuf dans auth.
- **D-1406-9. Une nomination à la fois.** Tant qu'un ordre signé n'est pas fini, aucun autre ne se prépare (`ORDRE_EN_COURS`).
- **D-1406-10. Après la mise en service seulement** (`PAS_EN_SERVICE`) : avant, l'ordre de naissance corrige déjà la personne.
- **D-1406-11. Un refus est définitif**, même si sa cause disparaît : il faut un nouvel ordre. La personne annoncée par les avis est celle qui est nommée.
- **D-1406-12. Le dirigeant attendu (1405) qui a déjà un compte sous une autre adresse est refusé** (`COMPTE_SOUS_UNE_AUTRE_ADRESSE`) : deux comptes pour lui seraient pires.
- **D-1406-13. Préparé depuis trente jours, un ordre finit avant toute lecture et tout geste** (règle de 1434). Il s'approuvait encore tant que le tour de purge n'était pas passé ; corrigé aussi pour la naissance (1379) et la mise en service (1383), dont la table est commune.

## Et pour un autre dirigeant ?

**L'ordre de 1406 ne change pas le dirigeant enregistré.** Il peut nommer le dirigeant *administrateur* ; s'il était attendu (1405), son compte naît sous l'identifiant signé, et il devient dirigeant en entrant.

Changer le dirigeant suit une autre route, déjà écrite par 1405 : l'état voulu signé. Il n'y manque que le **geste à la centrale** : aujourd'hui `PUT …/contrat-client` refuse un second dirigeant (`409 DIRIGEANT_DEJA_ENREGISTRE`). Ce geste ressemble à celui-ci (préparer, approuver, refuser, retirer, rappel au numéro du contrat), et se posera sur le même écran, mais il diffère sur trois points : aucun délai de 7 jours n'a été décidé, l'effet passe par l'état voulu et non par un ordre, et il demande l'identifiant du compte quand le successeur en a déjà un, plus `designesMaintenus`. **Proposé : une story à part**, petite, sur la centrale et la console.

## Les textes (Fable, 26/12, au mot près ; noms et dates sont des exemples)

- **Objet** : « Un nouvel administrateur va être nommé sur l'installation Prospera de [nom de l'entreprise] »
- **À l'ordre** : « Money Vibes a reçu, au nom de [entreprise], la demande de nommer Kossi Adjo administrateur de son installation Prospera. Cette nomination prendra effet le 19 janvier 2027 à 14 h 30. Si cette demande ne vient pas de l'entreprise, ou si vous avez un doute, dites-le à Money Vibes avant cette date : la nomination sera arrêtée. Ce message ne contient aucun lien ; joignez Money Vibes aux coordonnées de votre contrat. »
- **La veille** : le même corps, commençant par « Rappel : demain, le 19 janvier 2027 à 14 h 30, Kossi Adjo deviendra administrateur de l'installation Prospera de [entreprise]. »
- **À l'effet** : « Kossi Adjo est administrateur de l'installation Prospera de [entreprise] depuis le 19 janvier 2027 à 14 h 30. Si vous contestez cette nomination, dites-le à Money Vibes aux coordonnées de votre contrat. »
- **Arrêtée** : « La nomination de Kossi Adjo comme administrateur de l'installation Prospera de [entreprise] a été arrêtée le 15 janvier 2027. Rien n'a changé sur l'installation. »
- **Refusée, une personne est redevenue active** : « La nomination de Kossi Adjo n'a pas eu lieu : une personne qui administre déjà l'installation a de nouveau un compte actif. Rien n'a changé. »
- **Refusée pour une autre raison** (⚠ proposé par A, à confirmer) : « La nomination de Kossi Adjo comme administrateur de l'installation Prospera de [entreprise] n'a pas eu lieu. Rien n'a changé sur l'installation. »
- **Bandeau** : « À la demande de votre entreprise auprès de Money Vibes, Kossi Adjo deviendra administrateur de cette installation le 19 janvier 2027. Si cela vous surprend, prévenez votre dirigeant. »

## Points à arbitrer

| Point | Choix pris dans le code |
|---|---|
| Que veut dire « redevenu actif » ? | S'être connecté depuis l'ordre (D-1406-3) |
| Le rôle du compte créé | D-1406-7 ; le courrier ne dit pas que ce rôle peut ouvrir les dossiers du cabinet |
| Personne d'autre à prévenir que la personne nommée | Son avis fait courir les 7 jours (D-1406-5) ; il reste le bandeau et le rappel au numéro du contrat |
| Une personne désactivée ou supprimée peut-elle être nommée ? | Non : l'ordre rouvrirait un compte que l'entreprise a fermé |
| Qui arrête : l'administrateur de la plateforme seul ? | Lui et la Direction (D-1406-8) : arrêter ne fait courir aucun risque |
| Le texte d'un refus pour une autre raison | La phrase proposée ci-dessus |
| Changer le dirigeant à la centrale | Une story à part |
| ⚠ À l'utilisateur et à un juriste | accepter les 7 jours ; Money Vibes appelle-t-il l'entreprise une seconde fois avant l'effet ; la clause du contrat |

## Limites connues

- **Une session restée ouverte compte comme une connexion** : le navigateur d'un ancien administrateur qui renouvelle sa session fait refuser la nomination. Il faut alors fermer ses sessions, ou nommer par le dirigeant.
- Un administrateur absent 7 jours, qui ne lit ni ses courriers ni le bandeau, n'arrête rien ; une fois revenu, il garde son compte et son rôle.
- Une adresse de dirigeant ou d'administrateur volée ne protège plus : les avis y partent. Money Vibes rappelle au numéro du contrat, jamais à une adresse.
- La veille ne part pas si la machine du client est éteinte ce jour-là ; l'effet n'en dépend pas.
- Une session restée ouverte ne se note qu'une fois par 24 h : elle peut ne se voir que le lendemain. Une connexion se voit tout de suite.
- **La fin du contrat pendant l'attente n'arrête pas** une nomination déjà livrée : il faut l'arrêter.
- Une auth restaurée à une date antérieure à un arrêt peut montrer le bandeau jusqu'à l'expiration de l'ordre ; le catalogue, lui, n'applique plus rien.
- L'ordre expire après 30 jours : si la centrale ou auth restent injoignables jusque-là, rien n'est nommé et il faut recommencer. Aucun avis ne le dit.

## Ordre de fusion et de mise en service

1. Modèles de courrier (D). 2. Plateforme, étiquette `contrats-agent-v1.34`. 3. Centrale. 4. auth et catalogue. 5. Agent 0.28.0. 6. BFF, puis les écrans. 7. La voie de la personne seule de 1383, **seulement ensuite**.
