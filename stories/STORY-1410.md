# STORY-1410 : sur site, le contrôle d'identité du cabinet est porté par l'ordre de naissance signé

Status: code. Fiche écrite le 2026-12-26 par A en relais, d'après l'avis de B et l'arbitrage de Fable (`arbitrage-1408.md`, point 1). Approuvée par B le même jour, ses ajouts compris. **Code écrit le 2026-12-30, rien de fusionné** ; textes arbitrés par Fable le même jour (`arbitrage-1410-1465.md`). Relu et approuvé par B : plateforme, centrale, agent et catalogue. Pas encore : le BFF et la console.

| Dépôt | PR (brouillon) |
|---|---|
| `prospera-plateforme` | #110, après #107, #108 et #109 |
| `platform-catalog-service` | #182, après #179. ⛔ Pas de fusion avant l'essai MongoDB (« Pas vérifié ») |
| `agent-instance` | #38, qui porte toute la suite |
| `centrale-service` | #28, après #26 et #27 |
| BFF de la console | #80, après #79 |
| `frontend-admin-panel` | #76, après #75 |

**Complexité :** forte (six dépôts, plus une correction à part dans `prospera-notification-service`)

**Épic :** EPIC-148. **Dépôts :** `prospera-plateforme` (contrat, règle), `centrale-service`, `frontend-admin-panel` et son BFF, `agent-instance` (la règle), `platform-catalog-service`.
**Dépend de :** 1379 (l'ordre de naissance), 1403 (les personnes de Money Vibes prouvées ; sans elle, « qui a contrôlé » est déclaré), et la **correction de notification** décrite plus bas, que cette story suppose faite. L'écran prend place dans AP-64. **Avant :** le premier cabinet installé. **Bloque :** l'AC-15 de 1408.
**Ancrage :** spine du moteur, AD-7, AD-17, AD-28.

---

## Pourquoi

Dans l'espace réel, dossier, balance, bilan, fiscal, paiement et notification refusent tout tant que le dossier KYC n'est pas approuvé (`403 KYC_NOT_APPROVED`). Seul kyc-service l'approuve, et il n'est pas livré sur site. Un cabinet installé resterait fermé.

Retirer le verrou serait plus simple, mais « le contrat est signé et deux personnes ont approuvé » ne dit pas que quelqu'un a vu une pièce. **Le verrou reste donc, et il s'ouvre sur une attestation de contrôle portée par l'ordre de naissance signé.**

## Le parcours

1. Une personne de Money Vibes contrôle l'identité du cabinet et remplit l'**attestation**, gardée à la centrale.
2. L'ordre de naissance se prépare. Sans attestation complète, il ne part pas. Les deux personnes qui l'approuvent la voient.
3. L'ordre signé n'en porte que **quatre valeurs**. L'agent le vérifie, puis le catalogue de chaque espace le revérifie (1379).
4. Ordre accepté, attestation présente : le catalogue publie lui-même `kyc.status.changed`, `APPROVED`. Les services s'ouvrent, **leurs gardes et leurs projections inchangées**.

| À la centrale seulement | Dans l'ordre, donc chez le client |
|---|---|
| le compte qui atteste le contrôle, et le moment où il l'a fait ; le jour du contrôle. Aucun nom à saisir | la date du contrôle |
| les pièces vues : nature et référence de chacune, **jamais leur copie** ; la même liste que sur l'hébergé (`RCCM` et `CFE` aujourd'hui) | |
| où le dossier est gardé chez Money Vibes | la référence de ce dossier |
| la date de signature du contrat | cette date |
| | l'empreinte SHA-256 de l'attestation complète |

L'ordre part **en entier** chez le client : tout ce qu'on y mettrait de plus, il le lirait.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | L'ordre est **refusé sans attestation complète**, ou si le contrôle est **daté après l'ordre**, à trois endroits, par une règle nommée : à la préparation (centrale), chez l'agent, au catalogue. Un ordre signé sans ces champs reste lisible au schéma ; c'est la règle qui le refuse | un essai et une mutation par endroit ; chaque champ retiré tour à tour |
| AC-2 | Contrôle daté **après la signature du contrat** : les deux approbateurs voient l'avertissement, et l'ordre **peut** partir | essai des deux dates ; l'avertissement ne bloque pas |
| AC-3 | L'ordre ne porte que les quatre valeurs du tableau. Ni le nom de qui a contrôlé, ni une pièce, ni sa référence ne sortent de la centrale : ni ordre, ni journal, ni bilan, ni réponse à l'agent. **Le nombre tiré au hasard de l'attestation y reste aussi** : parti avec l'ordre, il ne protégerait plus rien | essai à valeur témoin, de la centrale au catalogue |
| AC-4 | Les deux approbateurs voient l'attestation entière. L'empreinte qu'ils approuvent la couvre : une attestation changée entre-temps fait refuser l'approbation (`ORDRE_DIFFERENT`). Qui a contrôlé peut être l'un des deux ; la règle des deux personnes ne bouge pas | essai, mutation |
| AC-5 | Le catalogue publie `kyc.status.changed` v1, `APPROVED`, **par son outbox, dans la même transaction que l'issue de l'ordre**, dans l'essai comme dans le réel. Pas d'attestation signée : **pas d'événement, tout reste fermé** | essai ; coupure entre les deux gestes |
| AC-6 | `eventId` tiré de l'instance et du numéro d'ordre, `occurredAt` = la date de l'ordre signé (`emisLe`). ⛔ **Une répétition garde les deux, ceux d'origine**, jamais la date du jour ni un identifiant neuf : sinon chaque répétition passerait pour un vrai changement, et les règles d'envoi partiraient à chaque fois. Aucun nom dans l'événement (`reviewedBy` absent) | essai : **deux passes de répétition**, à des jours différents, un redémarrage entre les deux : mêmes `eventId` et `occurredAt`, octets identiques ; une mutation par champ |
| AC-7 | Le fait est **redit** au démarrage du catalogue et avec l'annonce régulière de l'agent (toutes les 24 h) | essai ; un module posé six mois plus tard s'ouvre |
| AC-8 | Une répétition est sans effet pour les six services : marqueur d'`eventId` présent, ou oublié après 30 jours. **Une base recréée la relit** et s'ouvre : le marqueur est dans la même base que le statut | essai sur chaque projection : avant l'oubli, après l'oubli, puis base vidée avec un groupe déjà avancé sur le bus |
| AC-9 | ⛔ **Passé 72 heures, une répétition n'envoie aucun message.** Vrai seulement une fois notification corrigée (section plus bas). Avant, une personne ajoutée pendant ces 72 heures peut recevoir le message : accepté par B | essai : une règle sur `kyc.status.changed`, une personne ajoutée après 72 heures, puis une répétition : rien ne part |
| AC-10 | **Hébergé : le catalogue ne publie jamais ce sujet**, et kyc-service reste le seul à le faire. Le réglage est `INSTANCE_HEBERGEMENT`, imposé par la plateforme (1379) | essai en `PLATEFORME`, attestation présente : rien ne sort |
| AC-11 | **Réel sur site, avec attestation : le cabinet travaille**, d'un dossier à un bilan. Sans elle, l'ordre est refusé | parcours entier, vrai Docker |
| AC-12 | **Dans l'essai aussi**, fiscal, paiement et notification s'ouvrent : leur garde exige le KYC sans lire l'espace. De même pour le bilan prévenu d'une déclaration déposée et pour les balances reçues par le bus | un essai par service, espace d'essai |
| AC-13 | Un ordre supérieur, pour la même organisation, redit le fait sous son propre numéro, avec ses propres dates | essai |
| AC-14 | Aucun code à l'écran si l'espace réel est encore fermé : le texte ci-dessous | essai d'écran, avec 1408 |

## Qui fait quoi

L'administrateur de la plateforme remplit le contrôle, la Direction approuve la mise en service. Le compte vient du jeton de la personne connectée, jamais d'un champ : **aucun nom ne se saisit**. Le journal dit le compte, jamais un nom ni une pièce. Qui n'a pas le droit de voir le contrôle lit qu'il est caché, **jamais « pas fait »**.

## Les textes (Fable, au mot près ; les dates sont des exemples)

Textes du 2026-12-30 ; ils remplacent les deux premiers de cette fiche, dont celui qui demandait « qui l'a fait ».

- Fenêtre du contrôle : « Vous attestez ce contrôle avec votre compte. Votre compte reste noté. »
- Sans le droit de le remplir : « Seul un administrateur de la plateforme peut remplir le contrôle d'identité. »
- Pas fait : « Contrôle d'identité : pas fait. »
- Caché : « Contrôle d'identité : votre rôle ne permet pas de voir cette information. »
- Illisible : « Contrôle d'identité : n'a pas pu être lu. »
- Contrôle daté après la signature, pour la personne qui prépare et celle qui approuve : « Le contrôle d'identité a été fait le 14 janvier 2027, après la signature du contrat, le 10 janvier 2027. »
- Référence d'une pièce donnée pour celle du dossier : « Cette référence est celle d'une pièce d'identité. Donnez la référence du dossier de contrôle. Rien n'a été enregistré. »
- Contrôle daté dans l'avenir : « Le contrôle ne peut pas être daté après aujourd'hui, 30 décembre 2026. »
- Contrat changé depuis : « Le contrat a changé depuis ce contrôle. Refaites le contrôle avant de préparer la mise en service. »
- Contrôle absent au moment de préparer : « Le contrôle d'identité n'est pas rempli. Rien n'a été préparé. Remplissez-le d'abord. »
- Contrôle refusé sans raison précise : « Le contrôle d'identité n'a pas été accepté. Rien n'a été enregistré. Vérifiez chaque champ. »

Les autres textes de la fenêtre sont arbitrés le 2026-12-31 (`arbitrage-31-12.md`) ; ils sont dans le `fr.json` de la console.
- Chez le client, espace réel encore fermé (ne devrait pas arriver, mais jamais un code) : « L'espace réel n'est pas encore ouvert : la vérification de votre cabinet par Money Vibes n'est pas terminée. Joignez Money Vibes aux coordonnées de votre contrat. »

## Repères, lus dans le code

- **Contrat.** `ordre-de-naissance@1` est un modèle fermé, qui n'admet que des ajouts facultatifs : un objet facultatif `controle`, de quatre champs. ⚠ Un agent ou un catalogue **plus ancien refuse** un ordre qui le porte (`ORDRE_INVALIDE`, `SCHEMA_INVALIDE`) au lieu de l'ignorer. L'agent et le catalogue passent donc **avant** la centrale, et la centrale ne donne l'ordre qu'à un agent qui sait le lire : `AGENT_LECTEUR_DES_ORDRES` (`src/ordres.ts`) monte de 0.21.0 à la version qui porte la règle. Aucun ordre réel n'existe : rien à migrer.
- **La règle nommée** est une fonction de plus à côté de `recevoirOrdre` (`paquets/point-de-decision`), la même aux trois endroits. `recevoirOrdre` sert à tous les types d'ordre : elle n'y a pas sa place.
- **La date du contrat existe déjà** à la centrale (`contratClient.signeLe`) : la reprendre, ne pas la faire ressaisir.
- **L'empreinte** couvre des noms et des références faciles à deviner : l'attestation porte donc un nombre tiré au hasard, sans quoi un client pourrait retrouver un nom en essayant. ⛔ Ce nombre reste à la centrale, avec l'attestation : l'ordre porte l'empreinte seule.
- **Le catalogue ne garde aujourd'hui de l'ordre que numéro, empreinte et état** (`ordres_traites`). Pour redire le fait, il garde aussi `emisLe` et les quatre valeurs : aucune n'est le nom d'une personne. Son outbox exige une transaction ; `finir` écrit aujourd'hui sans : à changer. ⚠ L'`eventId` y est **unique** et les lignes envoyées y restent : une répétition ne s'insère pas une seconde fois, elle remet la même ligne à envoyer.
- **`previousStatus`** est obligatoire au contrat v1 : `PENDING_DOCUMENTS`, le même à chaque répétition. **`eventId`** y est dit « UUID v4 » : lui donner la forme d'un UUID ; aucune des six lectures n'en vérifie la version.
- **Pourquoi redire (AC-7).** Les six services lisent déjà ce sujet depuis le début (`fromBeginning: true`, écrit à chaque abonnement ; le `false` par défaut de la supervision commune n'est donc pas la cause). Mais le bus de l'espace n'a **aucune durée réglée** : celle de Kafka par défaut, sept jours. Un module posé plus tard ne trouverait plus rien.
- **Un `eventId` déjà vu ne gêne aucun des six services** (dossier, balance, bilan, fiscal, paiement, notification). Chacun écrit le marqueur et le statut dans **une seule transaction** : déjà vu, il l'ignore sans erreur et passe au message suivant ; base recréée, les deux manquent ensemble, et le fait s'applique. Dans ce dernier cas, le groupe a déjà avancé sur le bus : c'est la répétition qui rouvre, pas la relecture.
- **`emisLe`, et non le jour où l'ordre est appliqué** : cette date est dans le document signé, la même dans les deux espaces. Le jour d'application, lui, changerait si le catalogue réappliquait l'ordre après une base perdue.
- **L'annonce régulière existe** : l'agent redit la licence toutes les 24 h (`republicationHeures`), et le catalogue la reçoit. S'y accrocher, sans horloge de plus.
- **Bus sans mot de passe** : confirmé (`PLAINTEXT`), et l'état publié y passe déjà sans signature. Qui pourrait forger ce fait pourrait déjà ouvrir un module : **pas un trou de plus**. Le catalogue, lui, ne croit que l'ordre signé.
- **AD-17** : `kyc.status.changed` **n'est pas** dans le tableau des contrats nommés. C'est une ligne à ajouter, pas à changer : producteur kyc-service sur l'hébergé, le catalogue de chaque espace sur site, **jamais les deux au même endroit**. Écrite dans la spine le 2026-12-30.

## Limite connue : la même organisation effacée, puis rouverte

Si l'on efface puis rouvre **la même organisation** sur site avec **le même ordre**, dossier et balance ignorent la répétition pendant 30 jours au plus : l'`eventId` est déjà traité chez eux. Tout reste fermé pendant ce temps. **Remède : un ordre de numéro supérieur** (AC-13), qui porte un autre `eventId`. B n'a trouvé cet effacement que dans l'essai d'un prospect. Aucun code pour cela.

## Ordre de mise en service

Plateforme → catalogue → agent 0.24.0 → centrale → BFF → console. Le catalogue et l'agent d'avant **refusent** un ordre qui porte le contrôle : ils passent donc avant la centrale. À la pose de l'étiquette `contrats-agent-v1.29`, recopier les contrats chez l'agent et au catalogue.

## La correction de notification, à part

⚠ **Le défaut existait déjà, sur l'hébergé aussi.** Ce n'est pas le travail de 1410 : 1410 la **suppose faite**. **Faite par D** (`DECLENCHEUR_PERIME`, sur `dev` de notification).

**Le défaut.** Le lecteur qui déclenche les règles n'a aucun marqueur d'`eventId` (`declenchement-consumer.bootstrap.ts` le dit). Seule l'unicité de l'envoi protège, par règle et par destinataire. Un fait relu envoie donc le message à qui ne l'avait pas eu : une personne ajoutée depuis, une règle créée depuis, et tout le monde une fois le journal des envois purgé. Sur l'hébergé, il suffit d'un groupe recréé, qui relit le bus depuis le début ; sur site, la répétition de 1410 le ferait chaque jour.

**La règle.** Un fait de **plus de 72 heures** (`occurredAt`, horloge du système) ne déclenche **aucune règle**, sur **tous** les sujets déclencheurs, pas seulement le KYC. Ils sont **cinq** dans `EVENEMENTS_DECLENCHEURS` : `identity.org.created`, `identity.org.updated`, `identity.membership.changed`, `kyc.status.changed`, `entitlement.changed`. C'est la règle de D-1165-8 et D-1166-9.

| # | Critère | Preuve attendue |
|:--:|---|---|
| N-1 | 72 heures pile : le message part. **Une milliseconde de plus : non** | essai aux deux bornes, mutation |
| N-2 | La règle vaut pour chaque sujet de la liste, et pour tout sujet qu'on y ajoutera | essai tiré de la liste, pas recopié |
| N-3 | Le fait ignoré s'écrit au journal, avec le **sujet et l'`eventId`** ; jamais une adresse, ni la charge | essai à valeur témoin |
| N-4 | Une panne d'un week-end ne perd rien : arrêté le vendredi soir, repris le lundi matin, tout part | essai |
| N-5 | Les projections, elles, lisent toujours tout : un vieux fait ouvre encore un droit | essai |

**Repère.** Réemployer la règle des 72 heures qui existe, pas en écrire une de plus. La date arrive du bus en texte, déjà jugée valide par la lecture de l'enveloppe.

## Reste à l'utilisateur, ou à un juriste

- **À l'utilisateur** : qui, à Money Vibes, fait le contrôle d'identité d'un client, et qui l'atteste dans la console.
- **À un juriste** : Money Vibes doit-il vérifier l'identité de ses clients, et comment ; combien de temps garder les pièces et l'attestation (1379 efface la fiche du premier administrateur trente jours après la fin du contrat : l'attestation ne suit pas forcément) ; un contrôle fait sur pièces, hors du programme, vaut-il celui de l'hébergé ; faut-il le refaire au bout d'un temps ; peut-on signer le contrat avant le contrôle (aujourd'hui : un avertissement, rien de bloqué) ; la phrase « Vous attestez ce contrôle avec votre compte. Votre compte reste noté. », phrase de travail ; quelles pièces contrôler selon le pays du client (la carte CFE est une pièce du Togo). Rien n'efface aujourd'hui les attestations de la centrale.

## Pas ici

- **Un contrôle reconnu faux après coup.** Rien ne le retire par cet ordre : le levier est la **licence**. Aucun `REJECTED` n'est publié sur site.
- La correction de notification elle-même : décrite plus haut, livrée à part.
- Livrer kyc-service sur site ; changer une garde, une projection ou l'hébergé.
- Le dépôt des pièces dans la console : elles restent où Money Vibes les garde.
- Les écrans du cabinet : 1408.

## Pas vérifié

- ⛔ **L'essai MongoDB du catalogue**, `test/ordre-de-naissance.integration-spec.ts`, doit être vert sur un **jeu de réplicas** avant la fusion de #182 : `MONGODB_URI_TEST=… npm run test:socle -- ordre-de-naissance`. Il couvre la coupure entre l'issue de l'ordre et le fait, les répétitions et deux ordres simultanés. Pas joué au 2026-12-30.
- AC-8 (essai sur chaque projection), AC-11 (parcours entier, vrai Docker) et AC-12 (un essai par service) : pas joués.
- Les suites entières, les types et les images de la console : en file au 2026-12-30.

À l'écriture de la fiche, rien n'avait été lancé. Lu le 2026-12-26 dans les branches de 1379 (plateforme `d110884`, centrale `26728ad`, agent `dea3160`, catalogue `e14229b`) et dans dossier `bd481c6`, fiscal `5040f56`, paiement `21c10b7`, notification `16dde00`, balance `694091e`, bilan `c7d6d1d`. Les deux derniers datent de début décembre : leur garde est à relire sur leur branche du jour. La durée de sept jours est la valeur par défaut connue de Kafka, pas mesurée sur l'image.
