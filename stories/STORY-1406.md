# STORY-1406 : remplacer l'administrateur d'une installation en service

Status: in-progress. Fiche écrite le 2027-01-01 par A, d'après la réponse de B (`reponse-B-1405-1406.md`) et l'arbitrage de Fable du 26/12 (`arbitrage-1405-1406.md`, §2). Chaque fait est lu dans le code des têtes de la chaîne d'installation.

**Complexité :** forte (six dépôts)

**Épic :** EPIC-148. **Dépôts :** `prospera-plateforme` (contrat, règle), `prospera-centrale`, `agent-instance`, `platform-catalog-service`, `prospera-auth-service`, `admin-panel` (BFF de la console).
**Dépend de :** 1379 (ordres signés, rôle « Administrateur de l'installation »), 1383 (mise en service), 1403 (deux personnes à la centrale), 1405 (dirigeant signé), 1434 (refuser, retirer une demande).
**Demande à un autre groupe :** neuf modèles de courrier dans `prospera-notification-service` (D), à fusionner avant auth et la centrale.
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
| AC-12 | Le bandeau se lit par tout membre connecté, pendant l'attente, puis **7 jours encore pour dire l'issue** : faite, arrêtée, sans effet. Rien si la nomination n'avait jamais été annoncée ; un client du cabinet ne le lit pas | essais |
| AC-13 | auth n'agit que sur un ordre **signé et revérifié par le catalogue** ; une fausse signature, une autre instance, une clé révoquée, un numéro plus ancien ne font rien | vecteurs, un essai par refus |
| AC-14 | Hébergé, ou dans l'essai : rien de tout cela n'existe (404) | essai par route |
| AC-15 | Ni nom, ni adresse au journal de l'agent, de la centrale ou du catalogue ; après la fin, **même par expiration**, auth oublie l'adresse de l'ordre | essais |
| AC-16 | La centrale ne donne l'ordre qu'à un agent ≥ 0.28.0 | essai |
| AC-17 | **Nomination maintenue** : permise seulement si la dernière nomination signée a été refusée pour `ADMINISTRATEUR_ACTIF` ; deux personnes, un motif, 7 jours. La connexion d'un administrateur ne l'arrête plus, celle du dirigeant toujours | essais centrale et auth, mutations |
| AC-18 | À l'approbation, la centrale écrit aux adresses du contrat ; un envoi manqué repart ; une nomination arrêtée ne s'annonce plus | essais |
| AC-19 | Sans adresse d'une autre personne au contrat, l'approbation exige l'attestation d'un second appel, **jugée par la centrale** au moment d'approuver | essais, mutations |
| AC-20 | Une nomination livrée s'arrête encore après la fin du contrat, même quand la fiche du client est effacée | essai |

## Les choix faits

- **D-1406-1. Un seul type d'ordre, `ordre-de-remplacement`**, qui nomme (`administrateur`) ou arrête (`arrete` : un numéro). Un arrêt est donc un ordre plus haut du même type : la règle du numéro croissant suffit à empêcher l'ordre arrêté de revenir, partout.
- **D-1406-2. Le délai vit dans auth, sans minuteur** (un passage ne sert qu'à finir un ordre expiré : D-1406-20). L'agent remet le même ordre toutes les cinq minutes, puis une fois par heure pendant l'attente ; chaque remise fait avancer. L'heure est l'heure scellée du catalogue, pas celle de la machine, que le client peut avancer. La remise est refusée (`DELAI_TROP_COURT`) si l'ordre expire avant les 7 jours.
- **D-1406-3. « Actif » veut dire : s'est connecté depuis l'ordre.** L'état du compte ne suffit pas : auth interdit de désactiver ou de supprimer le dernier administrateur (`garderUnPorteur`), donc **un administrateur parti garde un compte actif** et la voie serait toujours refusée. La règle lit `derniereActiviteAt` (FE-166). Se connecter suffit donc à arrêter (sauf D-1406-14).
- **D-1406-4. La personne nommée ne compte pas** parmi celles dont la connexion arrête : le dirigeant, seul restant, peut être nommé.
- **D-1406-5. Le premier avis part directement**, pas par la file : auth doit savoir que notification l'a accepté pour dater l'effet, que le texte annonce. Il compte s'il va à une **autre** personne que celle qui est nommée ; s'il n'y a personne d'autre à prévenir, le sien compte, sinon rien n'avancerait jamais (D-1406-15 et 16 protègent ce cas). Les suivants passent par la file.
- **D-1406-6. Un contact par heure pendant l'attente**, et un dès l'échéance. Le contact ordinaire est quotidien : un arrêt mettrait un jour à se voir. L'effet vient donc quelques minutes après l'heure annoncée, jamais avant.
- **D-1406-7. Le rôle du compte créé.** « Membre » (`TENANT_USER`) s'il reste à l'organisation un administrateur qui n'administre pas l'installation ; sinon « Administrateur » (`TENANT_ADMIN`), sans quoi personne ne pourrait inviter. Un membre déjà là garde son rôle. La console le dit avant d'approuver.
- **D-1406-8. Les droits existants de la centrale suffisent** : `centrale:naissance:preparer` prépare et retire, `centrale:naissance:approuver` approuve, refuse et **arrête**. Aucun droit neuf dans auth.
- **D-1406-9. Une nomination à la fois.** Tant qu'un ordre signé n'est pas fini, aucun autre ne se prépare (`ORDRE_EN_COURS`).
- **D-1406-10. Après la mise en service seulement** (`PAS_EN_SERVICE`) : avant, l'ordre de naissance corrige déjà la personne.
- **D-1406-11. Un refus est définitif**, même si sa cause disparaît : il faut un nouvel ordre. La personne annoncée par les avis est celle qui est nommée.
- **D-1406-12. Le dirigeant attendu (1405) qui a déjà un compte sous une autre adresse est refusé** (`COMPTE_SOUS_UNE_AUTRE_ADRESSE`) : deux comptes pour lui seraient pires.
- **D-1406-13. Préparé depuis trente jours, un ordre finit avant toute lecture et tout geste** (règle de 1434). Il s'approuvait encore tant que le tour de purge n'était pas passé ; corrigé aussi pour la naissance (1379) et la mise en service (1383), dont la table est commune.
- **D-1406-14. La nomination maintenue** est un champ facultatif de l'ordre signé (`maintenue`), jamais avec `arrete`. Le motif reste à la centrale. Un refus dû au dirigeant, un arrêt ou toute autre fin referme la voie. **auth juge le dirigeant d'abord** : un dirigeant qui administre aussi aurait été dit « administrateur », et la suivante aurait pu passer outre.
- **D-1406-15. Les courriers au contrat** partent de la centrale, aussitôt après l'approbation, un seul si les deux adresses sont la même. La personne nommée y est aussi prévenue si c'est son adresse. La console lit s'ils sont partis, jamais à quelle adresse.
- **D-1406-16. Le second appel** est exigé dès que le contrat n'a aucune adresse d'une autre personne : la centrale ne sait pas qui l'installation préviendra. Refus `RAPPEL_A_CONFIRMER`.
- **D-1406-17. Un seul code neuf que Fable n'a pas vu**, `MAINTIEN_NON_PERMIS` : maintenir quand la voie n'est pas ouverte. Phrase proposée dans le contrat.
- **D-1406-18. Après la fin du contrat.** Trente jours après, l'effacement de la fiche vidait aussi la nomination qui courait encore, et plus rien ne pouvait l'arrêter : corrigé. La personne est oubliée, l'ordre reste ; un arrêt pas encore parti part encore. La phrase « Cette nomination continue » ne vaut que pour une nomination déjà livrée : pas encore livrée, elle ne part plus.
- **D-1406-19. La centrale sait si un ordre est parti** (`remisLe`, 01/01). Avant, « jamais remise » et « remise, sans réponse » se lisaient pareil (`issue` `null`), et une nomination partie sans réponse passait pour abandonnée à l'effacement de la fiche : corrigé. La console ne dit « pas reçue » ou « rien n'a changé » que si c'est su.
- **D-1406-20. auth finit elle-même un ordre expiré** (01/01). L'agent, puis le catalogue, refusent un ordre expiré sans rien dire à auth : elle gardait l'adresse de la personne pour toujours (400 jours à l'essai), et ceux qu'elle avait avisés n'apprenaient rien. Toutes les heures, sur site seulement, auth finit un ordre expiré depuis un jour (`ORDRE_EXPIRE`) : courrier « n'a pas eu lieu » à ceux qui avaient été avisés, et à eux seuls ; puis l'adresse est oubliée. Même chose pour un ordre fini dont le dernier courrier n'était jamais parti, et pour un ordre expiré quand le suivant arrive. Un jour de marge : l'horloge de la machine n'est pas l'heure scellée. Ce passage ne sait que fermer, jamais nommer.

## Et pour un autre dirigeant ?

**L'ordre de 1406 ne change pas le dirigeant enregistré.** Il peut nommer le dirigeant *administrateur* ; s'il était attendu (1405), son compte naît sous l'identifiant signé, et il devient dirigeant en entrant.

L'arbitrage (§8) supposait que le dirigeant d'une installation en service se change déjà par le contrat du client. **Prouvé faux** (essai sur la centrale, 01/01) :

- auth sait appliquer un autre dirigeant quand l'état voulu signé en nomme un (1405) ;
- mais la centrale n'a aucun geste pour en dire un autre : `PUT …/contrat-client` répond `409 DIRIGEANT_DEJA_ENREGISTRE`, et un ordre de naissance au nom du nouveau dirigeant garde l'identifiant du premier administrateur, donc le même compte ;
- il reste un détour, qui n'est pas une solution : un ordre de naissance « n'est pas le dirigeant », puis le contrat enregistré de nouveau. ⚠ Le second geste ne demande qu'**une** personne, pour n'importe quel compte : à fermer dans la même story.

**Décision, celle que l'arbitrage prévoit dans ce cas : une petite story, avant le premier client**, à la centrale et à la console (préparer, approuver, refuser, retirer, rappel au numéro du contrat). Restent à dire : un délai ou non, et comment Money Vibes connaît le compte du successeur quand il en a déjà un.

## Les textes (Fable, 26/12, au mot près ; noms et dates sont des exemples)

- **Objet** : « Un nouvel administrateur va être nommé sur l'installation Prospera de [nom de l'entreprise] »
- **À l'ordre** : « Money Vibes a reçu, au nom de [entreprise], la demande de nommer Kossi Adjo administrateur de son installation Prospera. Cette nomination prendra effet le 19 janvier 2027 à 14 h 30. Si cette demande ne vient pas de l'entreprise, ou si vous avez un doute, dites-le à Money Vibes avant cette date : la nomination sera arrêtée. Ce message ne contient aucun lien ; joignez Money Vibes aux coordonnées de votre contrat. »
- **La veille** : le même corps, commençant par « Rappel : demain, le 19 janvier 2027 à 14 h 30, Kossi Adjo deviendra administrateur de l'installation Prospera de [entreprise]. »
- **À l'effet** : « Kossi Adjo est administrateur de l'installation Prospera de [entreprise] depuis le 19 janvier 2027 à 14 h 30. Si vous contestez cette nomination, dites-le à Money Vibes aux coordonnées de votre contrat. »
- **Arrêtée** : « La nomination de Kossi Adjo comme administrateur de l'installation Prospera de [entreprise] a été arrêtée le 15 janvier 2027. Rien n'a changé sur l'installation. »
- **Refusée, quelqu'un s'est connecté** : « La nomination de Kossi Adjo n'a pas eu lieu : le dirigeant ou une personne qui administre déjà l'installation s'y est connecté depuis la demande. Rien n'a changé. Si ce n'est pas vous, ou si cela vous surprend, dites-le à Money Vibes aux coordonnées de votre contrat. »
- **Refusée pour une autre raison** : « La nomination de Kossi Adjo comme administrateur de l'installation Prospera de [entreprise] n'a pas eu lieu. Rien n'a changé sur l'installation. Pour une question, joignez Money Vibes aux coordonnées de votre contrat. »
- **À l'ordre, maintenue** : le même texte, avec « Cette nomination ne s'arrêtera pas si un administrateur se connecte : pour la contester, joignez Money Vibes. »
- **Aux adresses du contrat** (centrale, à l'approbation) : le texte à l'ordre, sans date : « Cette nomination prendra effet 7 jours après son premier avis. »
- **Objets, versions anglaises et clés** : `_passation-groupe-A/1406/demande-D-modeles.md`. Phrases de la console : `contrat-1406.md`, G.
- **Bandeau** : « À la demande de votre entreprise auprès de Money Vibes, Kossi Adjo deviendra administrateur de cette installation le 19 janvier 2027. Si cela vous surprend, prévenez votre dirigeant. »
- **Bandeau, l'issue, pendant 7 jours** (Fable, `arbitrage-1406-3.md` et son complément) : « La nomination de Kossi Adjo comme administrateur de cette installation a eu lieu le 19 janvier 2027. Elle a été demandée par votre entreprise auprès de Money Vibes. » (la même phrase, que la personne soit entrée ou seulement invitée) · « La nomination de Kossi Adjo comme administrateur de cette installation a été arrêtée le 15 janvier 2027. Rien n'a changé. » · « La nomination de Kossi Adjo comme administrateur de cette installation n'a pas eu lieu. Rien n'a changé. »

## Points arbitrés (Fable, 01/01, `arbitrage-1406-2.md`)

| Point | Décision |
|---|---|
| Que veut dire « redevenu actif » ? | S'être connecté depuis l'ordre (D-1406-3) ; et une seconde voie, la nomination maintenue (D-1406-14) |
| Le rôle du compte créé | Gardé (D-1406-7) ; la console le dit avant d'approuver |
| Une personne désactivée ou supprimée | Refusée |
| Qui arrête | L'administrateur de la plateforme ou la Direction, une seule personne |
| Personne d'autre à prévenir | La centrale écrit au contrat (D-1406-15) ; sinon second appel (D-1406-16) |
| Changer le dirigeant | Une petite story avant le premier client (ci-dessus) |
| La fin du contrat | Une nomination déjà livrée continue ; elle s'arrête à la main (D-1406-18) |

**À l'utilisateur** : une personne qui peut arrêter doit être joignable aux heures d'ouverture pendant les 7 jours de chaque nomination ; le second appel et la nomination maintenue prennent du temps à deux personnes ; une nomination continue après la fin du contrat, sauf s'il préfère l'arrêt automatique.

**Au juriste** : qui, dans l'entreprise, peut demander de remplacer un administrateur en place qui s'y oppose (phrase de travail : « Le remplacement d'un administrateur est demandé par le dirigeant ou par la personne désignée au contrat, et confirmé par un rappel de Money Vibes au numéro qui y figure. ») ; Money Vibes peut-il laisser aboutir une nomination après la fin du contrat ; la clause du contrat (nomination sur demande, 7 jours, avis, opposition).

## Limites connues

- **Une session restée ouverte compte comme une connexion** : le navigateur d'un ancien administrateur qui renouvelle sa session fait refuser la nomination. Il faut alors fermer ses sessions, maintenir la nomination suivante, ou nommer par le dirigeant.
- Un administrateur absent 7 jours, qui ne lit ni ses courriers ni le bandeau, n'arrête rien ; une fois revenu, il garde son compte et son rôle.
- Une adresse de dirigeant ou d'administrateur volée ne protège plus : les avis y partent. Money Vibes rappelle au numéro du contrat, jamais à une adresse.
- La veille ne part pas si la machine du client est éteinte ce jour-là ; l'effet n'en dépend pas.
- Une session restée ouverte ne se note qu'une fois par 24 h : elle peut ne se voir que le lendemain. Une connexion se voit tout de suite.
- **La fin du contrat pendant l'attente n'arrête pas** une nomination déjà livrée : il faut l'arrêter (AC-20).
- Une auth restaurée à une date antérieure à un arrêt peut montrer le bandeau jusqu'à l'expiration de l'ordre ; le catalogue, lui, n'applique plus rien.
- L'ordre expire après 30 jours : si la centrale ou auth restent injoignables jusque-là, rien n'est nommé et il faut recommencer. Le bandeau le dit dès l'expiration ; le courrier part un jour plus tard (D-1406-20).

## Ordre de fusion et de mise en service

1. Modèles de courrier (D). 2. Plateforme, étiquette `contrats-agent-v1.34`. 3. Centrale. 4. auth et catalogue. 5. Agent 0.28.0. 6. BFF, puis les écrans. 7. La voie de la personne seule de 1383, **seulement ensuite**.
