# STORY-1352 : un message accepté puis perdu ne laisse ni la relance ni la facture « envoyées »

Status: done — fusionnée le 2026-12-30 dans la chaîne ventes #35 (dev `cf424db`), catalogue des faits par plateforme #99. Fiche et code écrits le 2026-12-24 par la session A en relais du groupe D. Code : ventes, branche `MNV-suivi-ventes-echec`, empilée sur `MNV-suivi-ventes` (PR #28), PR **#30**, puis l'étage `MNV-suivi-ventes-refaire` (PR **#31**, D-1352-10) ; catalogue des faits, prospera-plateforme, branche `MNV-1352-facture-non-remise`. Annoncée d'abord sous un autre numéro, pris depuis par les sinistres.

**Dépôt :** `prospera-ventes-service` (module `facturation`, factures de la PME). **Dépend de :** 1186 (port d'envoi), 1188 (envoi, relances), 1185 (manifeste). **Lit :** `notification.envoi.echoue` (`prospera-notification-service`). **Publie :** `facturation.facture.non-remise`.

---

## Pourquoi

`notification` répond « accepté » avant que l'opérateur n'ait livré quoi que ce soit. Si l'envoi échoue ensuite pour de bon, la relance et la facture restaient affichées « envoyées » : le dirigeant attendait un paiement d'un client qui n'avait rien reçu.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve |
|:--:|---|---|
| AC-1 | Le schéma du fait est copié à l'octet, son origine et son empreinte sont déclarées ; une copie changée ou non déclarée rougit | spec |
| AC-2 | ⛔ Une relance passe à `ECHEC` seulement quand aucun de ses canaux n'est parti ; le canal perdu, lui, se dit `ECHEC` tout de suite | spec, mutation |
| AC-3 | ⛔ Un fait rejoué, ou reçu après une relance refaite, ne change rien | spec, mutation |
| AC-4 | ⛔ Un fait arrivé avant l'écriture de la ligne n'est pas perdu | spec, mutation |
| AC-5 | ⛔ Un fait d'une autre organisation, ou d'un envoi qui n'est pas de `facturation`, ne touche rien | spec, mutation |
| AC-6 | Une facture dont tous les messages sont perdus redevient non envoyée, avec sa trace (D-1352-4) | spec, mutation |
| AC-7 | Un message illisible est écarté avec son motif, sans son contenu ; une panne de base lève, et Kafka rejoue | spec, mutation |
| AC-8 | Chaque ligne de `GET /impayes` dit `joignable`, au même calcul que « Je l'ai transmise » (D-1352-6) | spec, mutation |
| AC-9 | Une facture, **payée ou non**, et la réponse de l'annulation d'un paiement disent `relancesClientActives` et `joignable` | spec (facture payée, client coupé, puis annulation), mutation |
| AC-10 | ⛔ Une étape de relance acceptée puis perdue n'est jamais renvoyée par le planificateur ; une étape que rien n'a acceptée se réessaie chaque jour (D-1352-7) | spec, mutation |
| AC-11 | ⛔ La facture qui redevient non envoyée publie un fait, un seul : ni au premier canal perdu, ni au rejeu ; renvoyée puis perdue de nouveau, un autre (D-1352-8) | spec, mutation |
| AC-12 | ⛔ La facture, sa trace et son fait s'écrivent dans une transaction : le fait manqué, rien n'est écrit, et le rejeu rattrape tout | spec, mutation |
| AC-13 | ⛔ Le dirigeant renvoie une facture, ou refait la relance du jour, dont le message s'est perdu : un nouveau message part, avec toutes ses variables, et l'état suit ce nouvel envoi ; le planificateur ne le demande jamais (D-1352-10) | spec, mutation |
| AC-14 | ⛔ Un message déjà en route ou arrivé n'est ni renvoyé, ni présenté comme reparti ; un renvoi refusé se dit comme une première demande refusée | spec, mutation |

## Décisions (contestables)

- **D-1352-1 — L'envoi se reconnaît à `envoiId`, pas à la clé d'idempotence.** Le fait publié ne porte pas `cleIdempotence` (schéma lu à `262bf1d`). `envoiId` est l'`id` que `notification` rend quand elle accepte le message. Il distingue aussi deux messages successifs d'une même relance.
- **D-1352-2 — L'ordre ne compte pas.** `facturation_envois_pme` tient une ligne par message (`organisationId`, `envoiId`, unique). Celui qui envoie écrit la relance ou la facture, puis cette ligne ; le fait écrit la même ligne ; le second des deux voit le premier. Un message suivi s'oublie au bout de 90 jours.
- **D-1352-3 — Un fait inconnu attend un jour**, et seulement si l'organisation facture pour une PME : le topic porte les échecs de toute la plateforme. Plus ancien, ou d'une autre organisation, il est ignoré.
- **D-1352-4 — Une facture dont tous les messages sont perdus redevient non envoyée** (arbitré le 2026-12-24 par Fable, par délégation de l'utilisateur : choix gardé, avec ses trois exceptions, plus un avis au dirigeant dans la cloche, sans SMS ni e-mail)**.** `envoyeeLe` est la date du premier message parti (D-1188-1) ; s'il n'y en a aucun, elle redevient `null`, avec une trace `ENVOI_DE_LA_FACTURE_ECHOUE`. Donc : plus aucune relance pour une facture que le client n'a pas reçue ; elle ne repart pas seule ; le dirigeant la renvoie ou la transmet à la main. Elle ne change pas si elle a été transmise à la main, si une relance est partie (même lien), si un autre canal est parti, ou si son premier envoi date d'avant ce suivi. La règle tient dans une fonction, `envoyeeLeApresEchec`.
- **D-1352-5 — Les devis sont hors périmètre** : le lien et le code d'un devis ne sont pas suivis.
- **D-1352-6 — `joignable` et `relancesClientActives`, une seule règle chacun** (`relances-du-client.ts`, où passe aussi `RelancesDesFacturesPme.joignable`). Sur chaque impayé : sans lui, l'écran laisse activer des rappels pour un client sans téléphone ni e-mail utilisable, ou dont les canaux sont coupés dans les réglages. Sur la facture et l'annulation d'un paiement : `GET /impayes` ne liste pas une facture payée, l'écran ne pouvait donc pas savoir que « les relances reprendront » est faux.
- **D-1352-7 — Le planificateur ne refait jamais une étape que `notification` a acceptée**, même perdue ensuite : elle a pu être payée. La ligne garde `envois` ; l'étape compte comme traitée, et la suivante part à sa date. Une étape que rien n'a acceptée reste due et se réessaie une fois par jour (D-1188-7). Seul un geste du dirigeant (« Envoyer », « Réessayer le rappel ») refait un message perdu. Voir D-1352-10.
- **D-1352-8 — `ventes` publie un fait, `notification` prévient.** `facturation.facture.non-remise` part dans la transaction qui remet `envoyeeLe` à `null` : avant, la facture s'écrivait sans transaction, et un arrêt aurait perdu l'avis. Un fait **par envoi perdu**, pas par canal ni par facture : un second envoi perdu est une nouvelle à dire. `eventId` est dérivé de `factureId` et de l'`envoiId` du dernier message de la facture, perdu comme les autres : stable au rejeu. Le choix du dirigeant et le texte de la cloche appartiennent à `notification`.
- **D-1352-9 — La cloche part sans lien vers la facture pour la 1.0** (arbitré le 2026-12-24 par Fable) ; le lien est une story d'après la 1.0. Le fait porte déjà `dossierId` et `factureId`, de quoi le construire.
- **D-1352-10 — Un message perdu repart sous la même clé, à la seule demande du dirigeant** (étage à part, ventes `MNV-suivi-ventes-refaire`). « Envoyer » et « Relancer maintenant » posent `refaireSiEchoue: true` ; les relances manuelles suivent la même règle, puisque c'est un geste humain. `notification` ne crée un envoi que si le dernier est `echoue` ; sinon elle rend l'envoi existant (`rejeu: true`). `ventes` traduit ce `rejeu` par canal dans `partisMaintenant` : l'écran ne dit « reparti » que s'il vaut `true`. Le client d'une facture émise ne change pas, donc une clé désigne toujours la même personne.

## Contrat

- **Consommé** : `notification.envoi.echoue`, version 1 (en-tête `schemaVersion`), groupe `ventes-service.envois-echoues` (`KAFKA_ENVOIS_ECHOUES_GROUP_ID`), depuis le début. Manifeste `facturation` 1.3.0 → **1.4.0** (C5).
- **Publié** : `facturation.facture.non-remise`, version 1, clé de partition l'organisation, par l'outbox. Schéma : `contrat/schemas/facturation.facture.non-remise.json` de `ventes`, sha256 `60481bf19a7b643e2a44e9c127baeae5bb2781c1c9d7be83ff9d9d0815cfccf9`. Champs, tous requis, modèle fermé : `eventId`, `schemaVersion` (1), `occurredAt`, `organisationId`, `dossierId`, `factureId`, `numero`, `clientNom`. Ni téléphone, ni e-mail, ni adresse du lien public. Au catalogue des faits v3 (`contrats-distributeur-v3`, étiquette à poser à la fusion).
- **Facture de la PME** (lecture et liste) : `+ envoiEchoueLe` (date ou `null`) — non `null` seulement quand `envoyeeLe` est `null` parce que les messages sont perdus.
- **`GET /impayes`**, chaque ligne : `+ envoiEchoueLe`, `+ joignable` (booléen).
- **`GET /factures/{factureId}`**, payée ou non : `+ relancesClientActives`, `+ joignable` (booléens). La liste `GET /factures` et l'émission ne les portent pas.
- **`POST /factures/{factureId}/paiements/{paiementId}/annulation`** : `facture` porte aussi `relancesClientActives` et `joignable`.
- **`POST /factures/{factureId}/envoi`** et **`POST /factures/{factureId}/relances`** : `+ partisMaintenant: { sms, email }` (booléens). `true` : un message est parti par ce canal à cette demande. `canaux.sms` à `ENVOYE` et `partisMaintenant.sms` à `false` : le message d'avant est toujours en route ou arrivé. `GET …/relances` ne le porte pas.
- **« N choses à faire »** : rien de neuf à servir. `envoiEchoueLe` non `null` marque chaque facture à renvoyer, dans `GET /impayes` (200 lignes au plus) et `GET /factures` (100 au plus).
- `relancesClientActives` ne dit que la coupure de ce client ; l'arrêt de toutes les relances de la PME reste `actives` de `GET /relances`.
- **`GET /factures/{factureId}/relances`** : pas de champ neuf ; `issue` et `canaux` peuvent passer d'`ENVOYEE` / `ENVOYE` à `ECHEC` après coup.

## Demandes

- **→ A (FE-177)** : quand `envoiEchoueLe` est renseigné, dire « Le message n'est pas arrivé » et proposer de nouveau « Envoyer » et « Je l'ai transmise », et la compter dans « N choses à faire » ; quand `joignable` est `false`, ne pas proposer d'activer les rappels ; après l'annulation d'un paiement, n'écrire « et les relances reprendront » que si `relancesClientActives`, `joignable` et `actives` de `GET /relances` sont vrais.
- **→ B** : recopier le manifeste `facturation` 1.4.0 au catalogue.
- **→ D (`notification`)** : consommer `facturation.facture.non-remise` (depuis le début, `eventId` pour ne prévenir qu'une fois), choisir le dirigeant de la PME et écrire la cloche.
- **→ D (`plateforme`)** : poser l'étiquette `contrats-distributeur-v3` sur le commit fusionné, puis aligner `src/socle/contrats-distributeur/source.ts` de `ventes` sur ce commit.
- **→ D (`notification`)** : déployer `MNV-pile-10-demandes-ventes` (`refaireSiEchoue`, `rejeu`) **avant** l'étage `MNV-suivi-ventes-refaire` de `ventes`. Une version plus ancienne refuse un champ inconnu (400) : chaque envoi du dirigeant serait en `ECHEC`.
- **→ A (FE-177)** : après « Envoyer » ou « Relancer maintenant », ne dire « reparti » que pour un canal à `true` dans `partisMaintenant`.
- **→ D (ventes #25)** : `CLIENTS_KAFKA` passe de 10 à **11** quand les deux branches se rencontrent (un consommateur de plus).

## Ce qui n'est pas prouvé

- L'essai sur MongoDB réel (`relances-pme-http.int-spec.ts`, scénario STORY-1352) est écrit, pas joué : il demande Docker.
- Aucun essai avec un vrai broker, ni avec un vrai fait publié par `notification`, ni avec sa route `refaireSiEchoue` (doublée d'après `dfaf084`).
