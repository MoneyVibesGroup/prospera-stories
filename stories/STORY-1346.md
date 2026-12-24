# STORY-1346 : un message accepté puis perdu ne laisse ni la relance ni la facture « envoyées »

Status: code — fiche et code écrits le 2026-12-24 par la session A en relais du groupe D ; non fusionnés. Code : ventes, branche `MNV-suivi-ventes-echec`, empilée sur `MNV-suivi-ventes` (PR #28), PR **#30** (tête `879bf7b`).

**Dépôt :** `prospera-ventes-service` (module `facturation`, factures de la PME). **Dépend de :** 1186 (port d'envoi), 1188 (envoi, relances), 1185 (manifeste). **Lit :** `notification.envoi.echoue` (`prospera-notification-service`).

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
| AC-6 | Une facture dont tous les messages sont perdus redevient non envoyée, avec sa trace (D-1346-4) | spec, mutation |
| AC-7 | Un message illisible est écarté avec son motif, sans son contenu ; une panne de base lève, et Kafka rejoue | spec, mutation |
| AC-8 | Chaque ligne de `GET /impayes` dit `joignable`, au même calcul que « Je l'ai transmise » (D-1346-6) | spec, mutation |
| AC-9 | Une facture, **payée ou non**, et la réponse de l'annulation d'un paiement disent `relancesClientActives` et `joignable` | spec (facture payée, client coupé, puis annulation), mutation |

## Décisions (contestables)

- **D-1346-1 — L'envoi se reconnaît à `envoiId`, pas à la clé d'idempotence.** Le fait publié ne porte pas `cleIdempotence` (schéma lu à `262bf1d`). `envoiId` est l'`id` que `notification` rend quand elle accepte le message. Il distingue aussi deux messages successifs d'une même relance.
- **D-1346-2 — L'ordre ne compte pas.** `facturation_envois_pme` tient une ligne par message (`organisationId`, `envoiId`, unique). Celui qui envoie écrit la relance ou la facture, puis cette ligne ; le fait écrit la même ligne ; le second des deux voit le premier. Un message suivi s'oublie au bout de 90 jours.
- **D-1346-3 — Un fait inconnu attend un jour**, et seulement si l'organisation facture pour une PME : le topic porte les échecs de toute la plateforme. Plus ancien, ou d'une autre organisation, il est ignoré.
- **D-1346-4 — ⚠ PO : une facture dont tous les messages sont perdus redevient non envoyée.** `envoyeeLe` est la date du premier message parti (D-1188-1) ; s'il n'y en a aucun, elle redevient `null`, avec une trace `ENVOI_DE_LA_FACTURE_ECHOUE`. Donc : plus aucune relance pour une facture que le client n'a pas reçue ; elle ne repart pas seule ; le dirigeant la renvoie ou la transmet à la main. Elle ne change pas si elle a été transmise à la main, si une relance est partie (même lien), si un autre canal est parti, ou si son premier envoi date d'avant ce suivi. **L'autre choix** : la laisser « envoyée » et ne signaler que l'échec ; les relances partiraient alors pour une facture jamais reçue. La règle tient dans une fonction, `envoyeeLeApresEchec`.
- **D-1346-5 — Les devis sont hors périmètre** : le lien et le code d'un devis ne sont pas suivis.
- **D-1346-6 — `joignable` et `relancesClientActives`, une seule règle chacun** (`relances-du-client.ts`, où passe aussi `RelancesDesFacturesPme.joignable`). Sur chaque impayé : sans lui, l'écran laisse activer des rappels pour un client sans téléphone ni e-mail utilisable, ou dont les canaux sont coupés dans les réglages. Sur la facture et l'annulation d'un paiement : `GET /impayes` ne liste pas une facture payée, l'écran ne pouvait donc pas savoir que « les relances reprendront » est faux.

## Contrat

- **Consommé** : `notification.envoi.echoue`, version 1 (en-tête `schemaVersion`), groupe `ventes-service.envois-echoues` (`KAFKA_ENVOIS_ECHOUES_GROUP_ID`), depuis le début. Manifeste `facturation` 1.3.0 → **1.4.0** (C5).
- **Facture de la PME** (lecture et liste) : `+ envoiEchoueLe` (date ou `null`) — non `null` seulement quand `envoyeeLe` est `null` parce que les messages sont perdus.
- **`GET /impayes`**, chaque ligne : `+ envoiEchoueLe`, `+ joignable` (booléen).
- **`GET /factures/{factureId}`**, payée ou non : `+ relancesClientActives`, `+ joignable` (booléens). La liste `GET /factures` et l'émission ne les portent pas.
- **`POST /factures/{factureId}/paiements/{paiementId}/annulation`** : `facture` porte aussi `relancesClientActives` et `joignable`.
- `relancesClientActives` ne dit que la coupure de ce client ; l'arrêt de toutes les relances de la PME reste `actives` de `GET /relances`.
- **`GET /factures/{factureId}/relances`** : pas de champ neuf ; `issue` et `canaux` peuvent passer d'`ENVOYEE` / `ENVOYE` à `ECHEC` après coup.

## Demandes

- **→ A (FE-177)** : quand `envoiEchoueLe` est renseigné, dire « Le message n'est pas arrivé » et proposer de nouveau « Envoyer » et « Je l'ai transmise » ; quand `joignable` est `false`, ne pas proposer d'activer les rappels ; après l'annulation d'un paiement, n'écrire « et les relances reprendront » que si `relancesClientActives`, `joignable` et `actives` de `GET /relances` sont vrais.
- **→ B** : recopier le manifeste `facturation` 1.4.0 au catalogue.
- **→ D (`notification`)** : le champ qui refait un envoi `echoue` sous la même clé. Son nom n'est pas connu : rien n'est inventé ici. D'ici là, renvoyer la facture le même jour, ou refaire une relance, rend l'échec déjà connu ; la facture repart le lendemain, sous une clé neuve.
- **→ D (ventes #25)** : `CLIENTS_KAFKA` passe de 10 à **11** quand les deux branches se rencontrent (un consommateur de plus).

## Ce qui n'est pas prouvé

- L'essai sur MongoDB réel (`relances-pme-http.int-spec.ts`, scénario STORY-1346) est écrit, pas joué : il demande Docker.
- Aucun essai avec un vrai broker, ni avec un vrai fait publié par `notification`.
