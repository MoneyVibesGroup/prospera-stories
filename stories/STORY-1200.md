# STORY-1200 : Les indicateurs de niveau 0 (FR-26)

Status: done — livrée le 2026-12-10 (plateforme #56 (dev d15b4d7, contrats-agent-v1.11), agent #15 (dev 87ba902, agent-0.13.0), centrale #16 (dev 79eec47)) ; fiche écrite juste avant de coder (lot 8, n° 34 de B ; `coordination/PLAN-LOT-8-2026-11-27.md` §2.2,
ligne 34 ; identifiant réservé par le plan).

**Épic :** EPIC-157 (consentements et indicateurs de niveau 0) · FR-26 · AD-9 (un seul protocole sortant ; le signal au schéma
fermé), AD-14 (le niveau 0 passe par le signal ; chaque module avec IA remet ses indicateurs à l'agent sur
`instance.indicateurs`, C11), AD-13 (le registre des consentements dit ce qui sort aux niveaux 1 à 3), amendements de
Connecteurs (AD-17, AD-30 : les compteurs par domaine, dont `niveau` et santé) et de l'IA commune (AD-9 : `ia.indicateurs`,
sans champ libre)
**Dépôts :** `prospera-plateforme` (part « moteur » : `contrats/agent/` ; étiquette neuve `contrats-agent-v1.11`, ajouts
seuls), `agent-instance` (0.13.0, dossier `src/indicateurs/`), `centrale-service`
**Points :** 5 · **Dépend de :** STORY-1199 (n° 33 : le registre des consentements ; livrée), STORY-1191 (la supervision portée
par le contact ; livrée), STORY-1133 (le consommateur du bus de l'exécuteur ; livrée)
**Sources :** plan du lot 8 §2.2 (n° 34) ; `epics-moteur-installation-2026-11-11.md` (EPIC-157, « Niveau 0 » et son
amendement) ; PRD moteur FR-26 ; spine du moteur AD-9, AD-14, AD-13 ; spine de Connecteurs (compteurs sur site) ; spine de
l'IA commune (`ia.indicateurs`). Code relu sur `origin/dev` : agent `fdd23f3` (`src/executeur/main.ts`, `kafka.ts`,
`relais.ts`, `depot.ts`, `http.ts`, `src/contact/contact.ts`, `src/consentements/*`), plateforme `02fa2a0`
(`scripts/contrats-agent.ts`, `contrats/agent/*`, `gabarits/instance/*`), centrale `47b5ebd` (`src/http.ts`,
`consentements.ts`, `supervision.ts`).

---

## Pourquoi

FR-26 : ce qui sort d'une instance sans consentement, c'est la version, la santé, la licence, l'empreinte de l'état de
confiance **et des indicateurs agrégés** (taux d'erreur par modèle, corrections, dérive ; les compteurs de Connecteurs par
domaine). Rien de plus : un schéma fermé et publié, et un test qui échoue si un champ non déclaré, un numéro, un montant ou
un nom en sort.

## Ce qui existait déjà (relu avant la fiche)

- **agent** : le contact porte déjà `supervision` (santé du réel, sonde, liaison, sauvegardes : 1191, 1197) ; l'exécuteur a
  un consommateur du bus (`kafka.ts`), seulement sur l'agent qui relaie (`AGENT_RELAIS_KAFKA`, la plateforme) ; aucun
  `instance.indicateurs`, aucun signal de niveau 0.
- **plateforme** : `contact-requete@1` est fermé ; aucun schéma d'indicateurs ; le générateur `scripts/contrats-agent.ts`
  nomme encore « le signal hebdomadaire » parmi ce qui n'est pas publié faute de lecteur.
- **gabarit d'instance** : l'exécuteur est sur les deux raccords (`raccord-essai`, `raccord-reel`), mais les deux Kafka
  s'annoncent `kafka:9092` : le nom est ambigu depuis l'agent.
- **centrale** : rien des indicateurs.
- **producteurs** : aucun (Connecteurs « n'existe qu'au premier contrat qui garde un logiciel du client » ; le service de
  l'IA n'est pas encore là).

## Contrat annoncé avant le code (2026-12-10, « ⚠ Contrats » du journal de B)

- **prospera-plateforme**, étiquette **`contrats-agent-v1.11`**, ajouts seuls :
  - `contrats/agent/instance-indicateurs.schema.json` (neuf, `instance-indicateurs@1`) : le message d'un producteur sur
    `instance.indicateurs` — `{ eventId, schemaVersion: 1, source, mesureLe, domaines? , modeles? }`, fermé ; `source` ∈
    `connecteurs`, `ia` (liste fermée, élargie par ajout) ; un domaine : `{ domaine, niveau, sante, envoyes, refuses,
    ecartsOuverts, fileEnvoi, dernierEchangeLe }` ; un modèle : `{ capacite, versionModele, tauxErreur, corrections,
    indiceDerive }`.
  - `contrats/agent/indicateurs.json` (neuf) : le niveau 0, le topic, les sources et leur famille, les plafonds, les motifs
    d'écart, la règle du registre et les **cas** (dont un numéro, un montant, un nom, un champ non déclaré, un sous-groupe).
  - `contrats/agent/contact-requete.schema.json` : **`indicateurs`** facultatif et fermé (le signal de niveau 0) ;
    `contact.cas.json` : ses cas.
  - `contrats/agent/contact.openapi.json` **1.9.0** : route d'opérateur `GET …/instances/{instanceId}/indicateurs` ;
    `contrats/agent/agent-executeur.openapi.json` **1.9.0** : `GET /indicateurs`.
- **agent-instance 0.13.0** : copie `v1.11` ; `src/indicateurs/` ; le consommateur lit aussi `instance.indicateurs`
  (`AGENT_RELAIS_KAFKA` ou, sans relais, `AGENT_BUS_KAFKA`) ; `indicateurs` dans la charge du contact ; journal
  `indicateurs-ecartes`.
- **centrale-service** : copie `v1.11` ; `src/indicateurs.ts` (le signal gardé) ; la route d'opérateur.
- **Aucun fait Kafka neuf publié par B**, aucun manifeste de module : `instance.indicateurs` est un flux (AD-17) dont le
  producteur déclarera le topic à son manifeste (Connecteurs, IA). **A** : rien à générer (la console lira
  `GET …/indicateurs`, la coque `GET /indicateurs`). **C**, **D** : rien.

## Ce qui doit être vrai à la fin

1. Un producteur publie sur `instance.indicateurs` un **instantané complet** de sa famille (`instance-indicateurs@1`) ;
   l'agent le **garde** s'il tient le schéma fermé et la cohérence source ↔ famille, sinon il l'**écarte** (motif compté,
   journalisé sans contenu), jamais levé.
2. Le contact porte **`indicateurs`** : le dernier instantané de chaque source, au schéma fermé de `contact-requete@1`, et le
   nombre de messages écartés ; **rien d'autre**. Avant de l'écrire dans la charge, l'agent le revalide contre le schéma du
   contact : un signal non conforme ne part pas (`INDICATEURS_RETENUS`).
3. **Un test échoue si un champ non déclaré, un numéro, un montant ou un nom sort** : les cas publiés (plateforme) sont
   rejoués par l'agent (garde et signal) et par la centrale (le contact les refuse) ; le texte du signal ne contient aucune
   des valeurs témoins.
4. Le niveau 0 **respecte le registre des consentements** (D-1200-4) : il ne porte rien de ce que le registre réserve aux
   niveaux 1 à 3 (échantillon, accès, écart, contribution, comptage de sous-groupe), ni organisation, personne ou dossier ;
   il est le même registre vide, donné ou retiré.
5. La centrale **garde** chaque signal distinct reçu (le dernier fait foi) et le sert à l'opérateur ; un agent ≤ 0.12.0 ne
   l'envoie pas et n'est pas jugé.
6. Le DSI voit ce qui sort : `GET /indicateurs` de l'exécuteur rend le signal tel qu'il partira et les écarts.

## Décisions retenues par défaut (contestables)

- **D-1200-1 — Où** : agent `src/indicateurs/indicateurs.ts` (pur : la garde d'un message, l'instantané gardé, le signal) ;
  la charge du contact le lit au magasin (`depot.ts`) ; centrale `src/indicateurs.ts` ; contrats générés par
  `scripts/contrats-agent.ts`.
- **D-1200-2 — Un instantané par source** : chaque message porte TOUTE sa famille (Connecteurs : tous ses domaines ; IA :
  tous ses modèles) ; le plus récent par `mesureLe` remplace le précédent ; un message plus ancien (`PERIME`) ou déjà vu
  (`DEJA_VU`) est ignoré. Aucune table : deux clés du magasin.
- **D-1200-3 — La garde** : le schéma fermé fait l'essentiel. Les codes (`domaine`, `capacite`) sont `<module>.<code>` en
  **lettres minuscules ASCII et tirets, sans chiffre** (aucun numéro, aucun nom propre en majuscules, accentué ou avec
  espace) ; les comptes sont des **entiers de 0 à 99 999 999** (un numéro de téléphone à dix chiffres n'y tient pas, un montant
  décimal non plus) ; les taux et l'indice de dérive sont dans **[0, 1]** (aucun montant n'y tient) ; les dates sont des
  instants UTC ; la version d'un modèle est `x.y.z` (trois chiffres au plus par partie). En plus du schéma : la famille doit
  être celle de la source (`FAMILLE_HORS_SOURCE`), un code ne se répète pas (`DOUBLON`). Reste nommé : un nom écrit comme un
  code (`clients.konan`) tient le motif ; la liste fermée des domaines déclarés (`domainesEchange` des manifestes) sera
  lue quand Connecteurs existera.
- **D-1200-4 — Le registre** : le niveau 0 sort sans consentement (FR-26 : « sortent automatiquement ») ; le registre (1199)
  régit les niveaux 1 à 3 par finalité. Le respecter, c'est que le niveau 0 ne soit jamais un détour : le schéma ne connaît
  ni sous-groupe (`agregats-de-mesure`, niveau 3, effectif k), ni échantillon (`correction-des-erreurs`, 1), ni écart
  (`apprentissage-commun`, 3), ni organisation ; l'agent ne lit jamais `<echange>/exports/` pour le niveau 0. Le contrat
  (`indicateurs.json`, `registre`) le dit ; un test prouve que le signal ne change pas quand le registre change, et qu'un
  message qui porte un sous-groupe est écarté.
- **D-1200-5 — Le canal** : le contact (la vérification quotidienne) porte `indicateurs` à chaque fois, comme `supervision` :
  AD-9 n'a qu'un protocole sortant ; le « signal hebdomadaire » n'est pas une seconde requête. Toujours présent dès
  l'agent 0.13.0 (`{ niveau: 0, ecartes: 0 }` sans producteur).
- **D-1200-6 — Le bus** : l'exécuteur s'abonne à `instance.indicateurs` partout où un Kafka lui est donné :
  `AGENT_RELAIS_KAFKA` (la plateforme, qui relaie aussi) ou **`AGENT_BUS_KAFKA`** (sur site, sans relais). Le gabarit n'est
  pas touché : les deux raccords annoncent `kafka:9092` (ambigu) ; le branchement du Kafka du réel au gabarit est nommé pour
  plus tard, avec le premier producteur.
- **D-1200-7 — Les écarts** : un message écarté est compté par motif et journalisé (`indicateurs-ecartes` : source si lisible,
  motif ; jamais le contenu) ; le signal porte le **nombre** d'écartés : Money Vibes voit qu'un producteur fuit sans voir la
  fuite.
- **D-1200-8 — La centrale** : le contact est jugé par le schéma copié (un `indicateurs` non conforme rend
  `400 CONTACT_INVALIDE`, comme tout champ du contrat fermé) ; elle garde chaque signal distinct (empreinte JCS), le dernier
  reçu fait foi ; `GET /api/centrale/v1/instances/{instanceId}/indicateurs` (opérateur de simulation : le dernier et
  l'historique, 52 au plus).
- **D-1200-9 — La preuve** : tests des trois dépôts, mutation sur la logique neuve, et un bout à bout réel **sans Docker** :
  l'exécuteur garde les messages reçus par son consommateur (client du bus simulé, comme 1133), le vrai contact porte le
  signal en mTLS, le vrai serveur de la centrale le garde. Aucun module Nest, aucune dépendance, aucun Dockerfile ne change :
  pas de pile ; la passe Confluent sous Node 24 et Karapace (paiement, auth) restent à la prochaine pile `grp-b`.

## Nommé pour plus tard

- Les producteurs : Connecteurs (compteurs par domaine) et le service de l'IA (`ia.indicateurs`), qui déclareront
  `instance.indicateurs` à leur manifeste ; le Kafka du réel branché à l'agent dans le gabarit (nom non ambigu).
- La liste fermée des domaines et des capacités lue aux manifestes des modules.
- Les écrans : console (le niveau 0 par instance), coque (ce qui sort).

## Livraison (2026-12-10)

- **plateforme #56** (`dev` **`d15b4d7`**, `headRefOid` `03c81c4`, étiquette **`contrats-agent-v1.11`** posée sur le SHA
  fusionné) : `instance-indicateurs@1` (message fermé : `eventId`, `schemaVersion`, `source`, `mesureLe`, `domaines` ou
  `modeles`), `indicateurs.json` (motif des codes, plafonds, motifs d'écart, 22 cas avec témoins), `indicateurs` au contact,
  contact et exécuteur 1.9.0 (`GET …/instances/{instanceId}/indicateurs`, `GET /indicateurs`), 7 cas « niveau 0 » au contact.
- **agent #15** (`dev` **`87ba902`**, `headRefOid` `3c0d35e`, **`agent-0.13.0`**) : copie `v1.11` ; `src/indicateurs/`
  (garde du message : schéma fermé, famille de la source, unicité des codes ; le dernier instantané par source ; écarts
  comptés et journalisés sans contenu, 50 derniers motifs) ; le signal revalidé porté par chaque contact ; `GET /indicateurs` ;
  `AGENT_BUS_KAFKA` (le consommateur lit `instance.indicateurs`, avec ou sans relais).
- **centrale #16** (`dev` **`79eec47`**, `headRefOid` `18f5dd7`) : copie `v1.11` ; `src/indicateurs.ts` (chaque signal
  distinct gardé par son empreinte JCS, le dernier reçu fait foi, un rejeu n'est pas noté) ;
  `GET …/instances/{instanceId}/indicateurs` (le dernier et l'historique, 52 au plus ; 503 sans le module).

### Preuves

- Node 25 : plateforme **939/939** ; agent **327/327** ; centrale **211/211** ; `tsc --noEmit` vert dans les trois dépôts
  (la CI de ces dépôts est l'étage `verification` du Dockerfile : typecheck et tests).
- **Mutations une à une** : agent **19/19** ; centrale **11/11**.
- **Aucune fuite** : chaque cas témoin du contrat (champ non déclaré, numéro, montant, nom, nombre hors plafond) est écarté ;
  le témoin n'apparaît ni dans le signal, ni dans la charge du contact, ni au journal, ni à la centrale.
- **Bout à bout réel, sans Docker** (D-1200-9) : les 22 cas arrivent à l'agent, le vrai contact porte le signal en mTLS
  (instance enrôlée par la vraie AC de test), la centrale le garde à l'identique : `BOUT_A_BOUT_OK`. Trois processus réels
  (centrale, exécuteur, contact) : la charge porte `agent-0.13.0` et `{niveau:0,ecartes:0}`, gardé par la centrale.
- Fusion sur preuves locales (commentaire sur chaque PR). **Verrou Docker : jamais pris.**

### Écarts à la fiche

- Aucun écart de fond. La réécriture de la charge du contact ne dépend plus du relais : un agent sans relais mais avec
  `AGENT_BUS_KAFKA` la réécrit aussi quand le signal change.

### Nommé pour plus tard (ajouts)

- La passe Confluent sous Node 24 (étage `verification`) de paiement et d'auth, et Karapace : toujours à la prochaine pile
  `grp-b` (aucune pile levée pour 1200).
