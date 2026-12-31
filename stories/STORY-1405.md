# STORY-1405 : sur site, le dirigeant changé par l'état voulu signé arrive aussi dans auth

Status: in-progress. Codée le 2026-12-31 dans les quatre dépôts, PR en brouillon ; types, lint, suites entières et MongoDB pas encore joués. Fiche écrite le 2026-12-31 par A en relais de B, d'après la réponse de B (`reponse-B-1405-1406.md`) et l'arbitrage de Fable du 26/12 (`arbitrage-1405-1406.md`, points 3 et 3 bis). Chaque fait ci-dessous est lu dans le code des têtes de la chaîne d'installation.

**Complexité :** forte (quatre dépôts)

**Épic :** EPIC-148. **Dépôts :** `prospera-plateforme` (contrat, règle), `agent-instance`, `platform-catalog-service`, `prospera-auth-service`.
**Dépend de :** 1379 (l'ordre de naissance et la remise au réel), 1399 (l'administrateur de l'installation), 1402 (l'assistance), 1466 (le dirigeant enregistré à la centrale).
**Demande à un autre groupe :** cinq modèles de courrier dans `prospera-notification-service` (D), à fusionner avant auth. **Hors de cette story :** le geste à deux personnes à la centrale et les écrans (section « Ce qui manque encore »).
**Ancrage :** spine du moteur, AD-7, AD-9, AD-13, AD-28.

---

## Pourquoi

L'état voulu signé porte le dirigeant enregistré (`dgEnregistre.utilisateurId`). L'agent s'en sert pour les consentements. Mais après la naissance de l'organisation, **rien ne le porte à auth** : si l'état nomme un autre dirigeant, l'agent suit le nouveau et auth garde l'ancien. L'installation a deux dirigeants ; celui que l'entreprise a remplacé garde les avis, les gestes réservés et le pouvoir de fermer l'accès de Money Vibes.

## Le parcours

1. L'état voulu signé arrive avec un autre `dgEnregistre` et une `revision` plus haute. L'agent le vérifie, comme aujourd'hui.
2. **Tout de suite, chez l'agent**, les personnes que l'ancien dirigeant avait désignées pour consentir sont suspendues, sauf celles que l'état signé nomme.
3. L'agent remet l'état signé, tel quel, au catalogue du **réel**, par le chemin de l'ordre de naissance.
4. Le catalogue **revérifie la signature lui-même**, puis dit à auth : cette personne, à cette révision.
5. auth juge :
   - la personne a un compte actif ici ⇒ elle est posée, l'ancienne est retirée ;
   - sinon ⇒ **dirigeant attendu** : plus personne n'est dirigeant, et le changement s'applique seul à sa première connexion.
6. L'ancien, le nouveau et les administrateurs de l'installation sont avisés.
7. L'agent dit où il en est à la centrale (`supervision.dirigeant`) : des codes, une révision, aucun nom.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Un état voulu signé qui nomme un autre dirigeant, **compte actif et membre de l'organisation** : il devient dirigeant dans auth, l'ancien ne l'est plus, dans une seule transaction (désignation, version des droits des deux, journal, avis) | essai ; une écriture qui échoue ne laisse rien |
| AC-2 | **Le nouveau n'a pas de compte actif** : état « dirigeant attendu » (personne, révision, date). `dirigeantDe()` rend `undefined`, **sans repli sur le fondateur**. L'ancien perd le droit tout de suite | un essai par endroit qui lit le dirigeant ; mutation du repli |
| AC-3 | ⛔ `dirigeantId` n'est **jamais vidé** par cette voie : l'ancien y reste, l'attente le masque. Vidé, le fondateur redeviendrait dirigeant partout où le repli joue | essai, mutation |
| AC-4 | **Première connexion de l'attendu** : il est posé une fois, l'attente s'efface dans la même transaction, il reçoit son avis. Deux connexions en même temps ne le posent qu'une fois | essai, connexions simultanées |
| AC-5 | Le compte créé est rattaché à la personne **par ce que l'état signé porte d'elle**, jamais par son nom : une invitation à l'adresse dont l'état porte l'empreinte crée le compte sous l'identifiant signé | essai : bonne adresse, autre adresse, même nom |
| AC-5 bis | **Attendu, invité, supprimé avant d'entrer, puis réinvité** à la même adresse : son compte se rouvre sous le même identifiant (lien, rôle et appartenance neufs), et il devient dirigeant en entrant. Un compte qui a servi ne se rouvre pas : `409 DIRIGEANT_ATTENDU_COMPTE_SUPPRIME`. Déjà là sous une autre adresse : `409`, selon l'état de son compte, `DIRIGEANT_ATTENDU_AUTRE_ADRESSE`, `_DEJA_INVITE` ou `_DESACTIVE`. Ces quatre refus n'écrivent et n'envoient rien. Une autre adresse ne rouvre rien | essais sur la suppression d'aujourd'hui et sur l'annulation de 1472 ; mutations |
| AC-6 | **Une révision plus ancienne ne fait rien.** La même, reçue deux fois, ne pose, ne journalise et n'avise qu'une fois. Une plus récente remplace l'attente ; si elle renomme l'ancien, il est remis | un essai par cas ; ordres dans le désordre |
| AC-7 | auth ne change que sur une charge **signée et revérifiée par le catalogue** : fausse signature, autre instance, clé révoquée, autre organisation ⇒ refus, auth n'est pas appelé | un essai par refus ; mutations |
| AC-8 | **auth injoignable** : l'agent garde le changement et le représente, sans rien perdre, redémarrage compris | essai de l'agent et du catalogue |
| AC-9 | L'ancien dirigeant ne peut plus fermer l'accès de Money Vibes pendant l'attente ; les administrateurs gardent ce geste. Les avis du dirigeant vont aux administrateurs | essai |
| AC-10 | **Personnes désignées pour consentir** : suspendues dès l'état appliqué, sauf celles que `designesMaintenus` nomme. Suspendue, une personne ne peut ni consentir ni approuver un export. Le nouveau dirigeant confirme ou retire, **une par une** | essai par geste ; mutation de chaque lecteur |
| AC-11 | Une désignation suspendue n'est pas effacée : le journal garde qui l'avait donnée, quand, et qui l'a confirmée | essai |
| AC-12 | Les trois avis partent : l'ancien tout de suite, même si son compte n'est plus actif ; le nouveau quand il est posé ; les administrateurs dans les deux cas. Aucun lien dans le courrier. Dus dès la transaction, ils repartent à la remise suivante si l'envoi rate, sans doublon | essai |
| AC-12 bis | `/moi/droits` pendant l'attente : `dirigeant.etat` vaut `INCONNU` (aucune valeur neuve) et `dirigeant.attendu` dit depuis quand et si la personne était le dirigeant | essai |
| AC-13 | **Hébergé : rien ne change.** Les routes neuves n'existent pas hors du réel sur site | essai sur chaque route |
| AC-14 | **Naissance** : le premier dirigeant est posé comme aujourd'hui ; personne n'est avisé d'un « changement » | essai |
| AC-15 | Une fois un état signé reçu, l'ancienne route de la naissance ne peut plus poser quelqu'un d'autre (`409 DIRIGEANT_PAR_ORDRE_SIGNE`) | essai |
| AC-16 | Un agent plus ancien refuse un état qui porte les champs neufs : la centrale ne les émet qu'à un agent ≥ 0.25.0. Le contact neuf suppose la centrale à jour d'abord | essai de contrat ; consigne à la mise en service |

## Le contrat (`contrats-agent-v1.30`, à étiqueter par B)

- `etat-voulu`, `dgEnregistre` : deux champs facultatifs.
  - `empreinteAdresse` : SHA-256 de l'organisation et de l'adresse. ⛔ Ni le nom ni l'adresse en clair.
  - `designesMaintenus` : les identifiants des personnes qui gardent leur droit de consentir.
- `paquets/point-de-decision` : `dirigeant-recu`, la règle qui lit le dirigeant d'un état signé, la même partout.
- Consentements : commande `DESIGNATION_CONFIRMER`, refus `DESIGNATION_SUSPENDUE`, événements `DESIGNATION_CONFIRMEE` et `DESIGNATIONS_SUSPENDUES`.
- Contact : `supervision.dirigeant`, facultatif.
- `moi-droits` d'auth : 1.4.0, champ facultatif `dirigeant.attendu {depuis, vousLEtiez}` (1.3.0 est à 1451).
- Après l'étiquette : recopier la plateforme chez l'agent et le catalogue (`ORIGINE`).

## Les textes (Fable, 26/12, au mot près ; noms et dates sont des exemples)

**Avis**

- À l'ancien : « Depuis le 12 janvier 2027 à 14 h 30, vous n'êtes plus enregistré comme dirigeant de [nom de l'entreprise] dans Prospera. Le dirigeant enregistré est maintenant Kossi Adjo. Ce changement a été demandé à Money Vibes au nom de l'entreprise. Si vous le contestez, dites-le à Money Vibes aux coordonnées de votre contrat. »
- Au nouveau : « Depuis le 12 janvier 2027 à 14 h 30, vous êtes enregistré comme dirigeant de [nom de l'entreprise] dans Prospera. Vous recevrez les avis destinés au dirigeant, et certaines décisions ne peuvent être prises que par vous. Si c'est une erreur, dites-le à Money Vibes aux coordonnées de votre contrat. »
- Aux administrateurs, par courrier et à l'écran : « Le dirigeant enregistré a changé : Kossi Adjo remplace Afi Mensah depuis le 12 janvier 2027 à 14 h 30. »

**Écrans**

- Administrateurs, nouveau dirigeant pas encore entré : « Le nouveau dirigeant, Kossi Adjo, n'a pas de compte actif ici. Invitez cette personne avec le rôle « Administrateur », à l'adresse e-mail que votre entreprise a donnée à Money Vibes. Tant qu'elle n'est pas entrée dans Prospera, ce qui est réservé au dirigeant attend. » puis « Peuvent consentir à sa place, comme l'entreprise l'a demandé : Akouvi Lawson, Yao Agbeko. » ou « Personne ne peut consentir à sa place pour le moment. »
- Ancien dirigeant qui se connecte : « Vous n'êtes plus enregistré comme dirigeant depuis le 12 janvier 2027. Le nouveau dirigeant n'est pas encore entré dans Prospera. »
- Personne suspendue qui tente de consentir : « Vous consentiez à la place d'Afi Mensah, qui n'est plus le dirigeant enregistré. Votre droit est suspendu jusqu'à ce que Kossi Adjo le confirme. »
- Sous la liste des personnes suspendues : « Ces personnes consentaient à la place d'Afi Mensah. Leur droit est suspendu depuis le changement de dirigeant : Kossi Adjo le confirmera ou le retirera. »
- Nouveau dirigeant, à sa première connexion : « Ces personnes consentaient à la place de l'ancien dirigeant. Pour chacune, confirmez ou retirez ce droit : Akouvi Lawson, Yao Agbeko. Tant que vous n'avez rien choisi, elles ne peuvent pas consentir. » Boutons par personne : « Confirmer » / « Retirer ». ⛔ Aucun bouton « Tout confirmer ».

**Refus d'inviter le dirigeant attendu** (Fable, 31/12 ; « déjà invitée » et « désactivé » ajoutés à la relecture de B). Tous commencent par « Aucune invitation n'est partie. Money Vibes a désigné cette personne comme dirigeant, »

- `DIRIGEANT_ATTENDU_AUTRE_ADRESSE` : « et elle a déjà un compte ici, sous une autre adresse e-mail. Demandez-lui de se connecter avec ce compte : elle sera alors reconnue comme dirigeant. »
- `DIRIGEANT_ATTENDU_DEJA_INVITE` : « et elle a déjà été invitée ici, sous une autre adresse e-mail. Renvoyez-lui cette invitation : une fois entrée, elle sera reconnue comme dirigeant. »
- `DIRIGEANT_ATTENDU_DESACTIVE` : « mais son compte, sous une autre adresse e-mail, est désactivé. Réactivez-le : une fois entrée, elle sera reconnue comme dirigeant. »
- `DIRIGEANT_ATTENDU_COMPTE_SUPPRIME` : « mais son compte ici a été supprimé et ne se rouvre pas. Prévenez Money Vibes{joindre} : cette personne doit être désignée de nouveau, avec une autre adresse e-mail. » auth n'a pas le numéro de Money Vibes : il écrit « , aux coordonnées de votre contrat ». La coque met le numéro réglé.

⚠ Un dirigeant attendu n'a pas de compte : auth ne connaît pas son nom. L'avis à l'ancien et celui aux administrateurs partent alors avec une phrase sans nom : deux textes de plus, d'où cinq modèles (Fable, 31/12 : `demande-D-modeles.md`).

## Repères, lus dans le code

- **Qui tient les désignations : l'agent.** Son registre les garde avec qui les a données (`par`). auth ne tient que le droit `instance:consentement:donner`, nécessaire mais pas suffisant. La suspension se calcule donc chez l'agent : une désignation vaut si le dirigeant en place l'a donnée ou confirmée, ou si l'état signé la maintient.
- **Le repli.** `dirigeantDe()` (auth) rend `dirigeantId`, sinon le fondateur (`createdBy`). D'autres endroits lisent `dirigeantId` directement (l'assistance, la garde de l'installation) : ils ont chacun leur essai.
- **Une personne invitée a une appartenance `ACTIVE` avant d'avoir un compte actif.** Le critère « entré » se lit sur le compte, pas sur l'appartenance.
- **Transport.** La remise au catalogue du réel existe (1379) : synchrone, et l'agent la représente. Pas de sujet de bus de plus.
- **Route neuve dans auth** (`PUT /interne/organisations/:id/dirigeant/etat-signe`), à côté de celle de la naissance : une auth plus ancienne ignorerait la révision sans le dire.
- **Réel seulement.** L'essai garde le dirigeant de sa naissance.
- **À la rencontre de 1465** (`STORY-1465-auth`, champ `suspenduLe` du compte) : `rouvrirUnInvite` (`users.service.ts`) devra remettre `suspenduLe` à `null`, sinon un compte rouvert garde la date de sa suppression.
- **À la rencontre de 1472 :** garder `libererUnInvite` ET `rouvrirUnInvite` dans `users.service.ts`.
- **Mise en service, dans cet ordre :** modèles de courrier et centrale (elle lit le contact v1.30), puis auth et catalogue, puis agent 0.25.0.

## Ce qui manque encore, hors de cette story

1. ⛔ **À la centrale, aucun geste ne nomme un autre dirigeant après la naissance.** Un nouvel ordre de naissance renomme toujours le premier administrateur, et `PUT …/contrat-client` refuse un second dirigeant (`409 DIRIGEANT_DEJA_ENREGISTRE`). Sans ce geste, préparé par une personne et approuvé par une autre, cette story n'a rien à recevoir. À faire avec 1406 : même écran, mêmes deux personnes. La fiche de 1406 devra dire aussi :
   - quand le successeur a déjà un compte dans l'organisation (un associé), le geste demande **l'identifiant de ce compte** ; un identifiant neuf le laisserait attendu alors qu'il est déjà là ;
   - avec `ATTENDU`, auth rend un **motif** quand une adresse de l'organisation a l'empreinte signée sous un autre identifiant, et `supervision.dirigeant` le relaie à la centrale. ⛔ Cette personne n'est jamais posée d'office.
2. **Les écrans** : bandeau des administrateurs, message à l'ancien dirigeant, confirmation une par une.
3. **Cinq modèles de courrier** (D) : `dirigeant-signe-ancien`, `-ancien-attendu`, `-nouveau`, `-administrateur`, `-administrateur-attendu`.

## Points à arbitrer

| Point | Choix pris dans le code |
|---|---|
| L'état signé porte-t-il le nom du nouveau dirigeant ? | Non : une empreinte de son adresse. Le nom n'apparaît qu'une fois la personne entrée |
| Avis envoyés pendant l'attente, sans nom connu | Deux textes à part, écrits par Fable le 31/12 : « Le nouveau dirigeant n'est pas entré dans Prospera : son nom n'y est pas connu. » Un ancien dont le compte n'existe plus est dit « l'ancien dirigeant » |
| L'ancien est remis pendant l'attente : qui est avisé ? | Lui seul |
| L'heure des avis | Celle du pays de l'entreprise : UTC+1 pour huit pays, sinon l'heure de Lomé |
| L'essai suit-il ? | Non, le réel seul |
| L'attendu a déjà eu un compte qui a servi, puis a été supprimé | Refus dit à l'administrateur : le compte ne se rouvre pas, et son adresse reste prise. Money Vibes désigne la personne de nouveau, avec une autre adresse |
| « Invitez-le » ne dit pas avec quel rôle. Invité comme « Collaborateur » dans un cabinet, il est posé dirigeant sans ses droits | Tranché par Fable le 31/12 : la phrase nomme le rôle « Administrateur », le mot de la fenêtre « Inviter un membre » dans les deux applications |
| Une désignation survit-elle au dirigeant qui l'a donnée ? | Suspendue par prudence ; **à un juriste** |
