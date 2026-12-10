# STORY-1201 : L'apprentissage, niveau 1 — l'échantillon préparé sur l'instance et l'export approuvé (FR-28)

Status: done — livrée le 2026-12-10 (lot 8, n° 35 de B ; `coordination/PLAN-LOT-8-2026-11-27.md` §2.2, ligne 35 ;
identifiant réservé par le plan). Voir « Livraison ».

**Épic :** EPIC-158 (apprentissage : échantillons, contributions, modèle commun) · FR-28 · AD-14 (la partie C : un service à
part, des données qui ne sortent que préparées ; jeton d'export ; envoi par morceaux repris), AD-13 (le registre des
consentements dit ce qui sort ; chaque échantillon porte la tête du registre), AD-37 (l'approbation du DG est une commande
revérifiée par l'agent), AD-22 (`approbationsExport` dans l'état voulu), AD-7 (le jeton vérifié hors ligne par la chaîne de
clés), AD-29 (même identité mTLS que le contact)
**Dépôts :** `prospera-apprentissage-service` (**neuf**, créé par l'utilisateur le 08/12 ; le plan l'appelle
`apprentissage-service`), `prospera-plateforme` (part « moteur » : `contrats/agent/`, `contrats/etat-voulu.schema.json`,
`paquets/signature` ; étiquette neuve `contrats-agent-v1.12`, ajouts seuls), `agent-instance` (0.14.0, dossier neuf
`src/apprentissage/`), `centrale-service` (le jeton d'export, l'approbation du responsable des données)
**Points :** 13 · **Dépend de :** STORY-1200 (n° 34 ; livrée), STORY-1199 (le registre des consentements, la file d'export,
le vérificateur de commande ; livrée), STORY-1190 (l'identité mTLS de l'instance ; livrée), STORY-1134 (le témoin de
confiance : recul et bifurcation ; livrée)
**Sources :** plan du lot 8 §2.2 (n° 35) ; `epics-moteur-installation-2026-11-11.md` (EPIC-158, « Niveau 1 ») ; spine du
moteur AD-13, AD-14 (et l'amendement de l'IA commune : le niveau « apprentissage » est à part, hors de ce service), AD-37,
« Ports de dev » (3402) ; PRD moteur FR-28, A-10. Code relu sur `origin/dev` : agent `87ba902` (`src/consentements/*`,
`src/contact/contact.ts`, `src/executeur/main.ts`, `http.ts`, `magasin.ts`, `src/support/jeton.ts`), centrale `79eec47`
(`src/http.ts`, `emetteur.ts`, `consentements.ts`, `enrolement.ts`, `main.ts`), plateforme `d15b4d7`
(`scripts/contrats-agent.ts`, `contrats/etat-voulu.schema.json`, `paquets/signature/src/index.ts`).

---

## Pourquoi

FR-28 : avec le consentement de niveau 1, une instance envoie à Money Vibes un **échantillon** des erreurs de son IA pour
la corriger. Rien ne sort qui ne soit **préparé sur l'instance** : identifiants remplacés par un pseudonyme salé propre à
chaque export, groupes de moins de 5 retirés (A-10), et la table de correspondance **ne quitte jamais l'instance**. Un
manifeste d'export (champs, nombre de lignes, finalité) est approuvé par le DG **et** par le responsable des données de
Money Vibes ; l'envoi porte un jeton d'export court, que la centrale refuse d'émettre après un recul ou une bifurcation.

## Ce qui existait déjà (relu avant la fiche)

- **agent** : la file d'export `<echange>/exports/<org>/<finalite>/` existe (1199, D-1199-6) et un retrait la vide avant
  d'être écrit ; rien ne la remplit ni ne la lit. Le vérificateur de commande (1198) et la règle du DG enregistré (1199)
  existent. Le contact signe déjà par l'identité de l'instance (copie du registre, ES256).
- **centrale** : `approbationsExport: []` en dur dans l'état voulu ; aucun jeton d'export ; le témoin (1134) rend
  `409 CONFIANCE_EN_ANOMALIE` après un recul ou une bifurcation.
- **plateforme** : `approbationsExport` est au schéma de l'état voulu (`{ id, finalite, expireLe }`), sans lien au manifeste ;
  aucun type de jeton d'export dans `SIGNATAIRE_DE`.
- **`prospera-apprentissage-service`** : dépôt vide, sans branche.

## Contrat annoncé avant le code (2026-12-10, « ⚠ Contrats » du journal de B)

- **prospera-plateforme**, étiquette **`contrats-agent-v1.12`**, ajouts seuls :
  - `contrats/agent/apprentissage.json` (neuf) : le niveau 1 — `k` = 5, le pseudonyme (HMAC-SHA256, sel de 32 octets tiré
    par export), les morceaux (JSONL, 256 Kio au plus, 1 024 au plus), les finalités qui ont le niveau 1, le droit, les
    `typ` signés, les refus de l'agent et du service, le journal, et les **cas** de préparation (rejoués par l'agent).
  - `contrats/agent/lot-export.schema.json` (neuf, `lot-export@1`) : ce qu'un module dépose dans la file d'export.
  - `contrats/agent/manifeste-export.schema.json` (neuf, `manifeste-export@1`) : champs, lignes, groupes retirés, `k`,
    morceaux (condensat de chacun), condensat de l'échantillon, rang et tête du registre ; signé par l'identité de
    l'instance (ES256, `prospera-manifeste-export+jws`).
  - `contrats/agent/approbation-export.schema.json` (neuf, `approbation-export@1`) : l'approbation du DG, signée par
    l'identité de l'instance (ES256, `prospera-approbation-export+jws`), liée au condensat du manifeste.
  - `contrats/agent/commande-export.schema.json` (neuf, `commande-export@1`) : `EXPORT_APPROUVER | EXPORT_REFUSER`.
  - `contrats/agent/jeton-export.schema.json` (neuf, `jeton-export@1`) : la charge du jeton (Ed25519 par la clé `centrale`,
    `prospera-jeton-export+jws`, audience `apprentissage`, 24 h, les approbations en vigueur).
  - `contrats/agent/apprentissage.openapi.json` (neuf, 1.0.0) : les routes de `prospera-apprentissage-service`.
  - `contrats/agent/contact-requete.schema.json` : **`manifestesExport`** facultatif (JWS, 4 au plus) ;
    `contact-reponse.schema.json` : **`jetonExport`** facultatif ; `contact.cas.json` : leurs cas.
  - `contrats/agent/contact.openapi.json` **1.10.0** : routes d'opérateur `GET …/instances/{instanceId}/exports` et
    `POST …/instances/{instanceId}/exports/{exportId}/approbation` ; `agent-executeur.openapi.json` **1.10.0** :
    `GET /exports`.
  - `contrats/etat-voulu.schema.json` : chaque `approbationsExport` gagne `condensatManifeste`, `approuvePar`,
    `approuveLe` (facultatifs) ; `paquets/signature` : `prospera-jeton-export+jws` signé par la clé `centrale`.
- **agent-instance 0.14.0** : copie `v1.12` ; `src/apprentissage/` ; `manifestesExport` au contact ; `GET /exports`.
- **centrale-service** : copie `v1.12` ; les manifestes reçus, l'approbation du responsable des données, l'état voulu qui
  la porte, le jeton dans la réponse.
- **prospera-apprentissage-service 0.1.0** (neuf) : sa base, le mTLS, la vérification hors ligne, la réception par morceaux.
- **⚠ Communs** : aucun fait Kafka, aucun manifeste de module, aucun droit neuf. **A** : `GET /exports` de l'exécuteur et
  la commande `commande-export@1` (à déposer par la partie A, comme 1198/1199) ; les deux routes d'opérateur pour la
  console de Money Vibes (nommées pour plus tard). **C**, **D** : rien.

## Ce qui doit être vrai à la fin

1. **L'échantillon est préparé sur l'instance** : un lot `lot-export@1` déposé dans la file d'export d'une organisation et
   d'une finalité **de niveau 1 consentie au registre** devient un export : chaque champ `IDENTIFIANT` est remplacé par
   HMAC-SHA256(sel, valeur) (32 caractères hexadécimaux), **sel neuf à chaque export** ; les lignes sont groupées par
   leurs champs `QUASI_IDENTIFIANT` et **tout groupe de moins de 5 lignes est retiré** (compté au manifeste).
2. ⛔ **La table de correspondance et le sel ne quittent jamais l'instance** : ils sont rangés hors du volume d'échange
   (dossier privé de l'exécuteur) ; aucun fichier de l'échange ne porte une valeur d'identifiant ni le sel (test).
3. **Le manifeste d'export** (champs, lignes, finalité, groupes retirés, morceaux et leurs condensats, condensat de
   l'échantillon, rang et tête du registre) est signé par l'identité de l'instance et porté à la centrale au contact.
4. **Deux approbations, sinon pas d'export** : le DG enregistré (ou son désigné) par une commande `EXPORT_APPROUVER`
   revérifiée (jeton RS256, droit, identité ; liée au condensat du manifeste) **et** le responsable des données de Money
   Vibes (route d'opérateur de la centrale ; l'approbation part dans l'état voulu, liée au condensat, avec une échéance).
   Sans l'une des deux, l'agent ne prépare pas l'envoi et le service refuse.
5. **Le jeton d'export** (24 h, signé par la clé `centrale`, audience `apprentissage`) n'est rendu qu'à un contact dont la
   confiance est jugée saine : **après un recul ou une bifurcation, aucun jeton** (409 du témoin). Il porte les
   approbations du responsable des données en vigueur ; `prospera-apprentissage-service` le vérifie **hors ligne** (la
   racine et les certificats de clé) et refuse sans jeton valide, expiré, d'une autre instance ou sans l'approbation.
6. **Envoi par morceaux repris** : en mTLS avec le certificat de l'instance ; l'ouverture est idempotente (même manifeste ⇒
   même export ; un autre manifeste sous le même identifiant ⇒ 409) ; chaque morceau est vérifié contre son condensat ;
   une coupure reprend aux morceaux manquants (`GET`) ; l'export est `RECU` quand le condensat de l'ensemble concorde.
7. **Un retrait du consentement** vide la file, échantillons préparés compris (1199) : l'export en cours est abandonné et
   sa table supprimée.

## Décisions retenues par défaut (contestables)

- **D-1201-1 — Le dépôt** (patron D-1089-18 / D-1091-1) : commit initial minimal `e634ba7` (README, `.gitignore`,
  `.gitattributes`) poussé sur `main`, `dev` tiré au même commit, puis le socle et la story par PR vers `dev`. **Aucun
  réglage GitHub touché** (branche par défaut, protection, « Rebase and merge » seul, Actions : geste de l'utilisateur).
- **D-1201-2 — Le socle du service** est celui de `centrale-service` : Node 24, TypeScript exécuté nativement,
  `node:sqlite`, `node --test`, copie épinglée de la plateforme (`vendor/`, `ORIGINE.json`, `test/vendor.test.ts`), deux
  étages Docker (`verification`, `runtime`), port 3402. Pas de NestJS : c'est un service du moteur, comme la centrale.
- **D-1201-3 — La file d'export** (1199) reçoit des lots `lot-export@1` (`lot-<id>.json`) ; les échantillons préparés
  vivent **dans la même file** (`prepares/<exportId>/`) pour qu'un retrait les emporte sans code de plus. Le chemin d'un
  module jusqu'à la file (le service de l'IA, sur l'instance) est nommé pour plus tard ; le format est publié.
- **D-1201-4 — Le consentement à la préparation** : une ligne du registre pour l'organisation et la finalité, au niveau 1
  au moins, et une finalité qui a le niveau 1 dans le vocabulaire (aujourd'hui `correction-des-erreurs`). Un lot sans
  consentement est **supprimé** et journalisé (`LOT_SANS_CONSENTEMENT`, sans contenu), jamais préparé. La garde de la
  copie la plus récente côté service (14 jours, quarantaine) est la 1202.
- **D-1201-5 — Le pseudonyme** : HMAC-SHA256(sel, valeur en texte), 32 premiers caractères hexadécimaux ; une même valeur a
  le même pseudonyme dans un export (deux colonnes comprises), jamais d'un export à l'autre. `null` reste `null`.
- **D-1201-6 — Les groupes** : la clé d'un groupe est le tuple des champs `QUASI_IDENTIFIANT` ; sans champ quasi
  identifiant, l'export entier est un groupe. `k` = 5 (A-10). Un export qui n'a plus de ligne n'est pas créé
  (`EXPORT_VIDE`).
- **D-1201-7 — Un export à la fois** par organisation et finalité : les lots arrivés pendant qu'un export attend restent
  dans la file pour le suivant. Un export non approuvé 30 jours après sa préparation est abandonné (`EXPIRE`) et sa table
  supprimée.
- **D-1201-8 — L'approbation du DG** : `commande-export@1` dans `<echange>/commandes/export-<id>.json` (comme 1199), droit
  `instance:consentement:donner` (celui que seul le DG attribue ; **aucun droit neuf**, auth non touché), auteur = DG
  enregistré de l'organisation ou son désigné au registre (`EXPORT_RESERVE_AU_DG`), même organisation que l'export,
  condensat du manifeste exact (`MANIFESTE_DIFFERENT`). `EXPORT_REFUSER` abandonne l'export (table supprimée).
- **D-1201-9 — L'approbation du responsable des données** : route d'opérateur de simulation de la centrale (comme les
  autres routes d'opérateur), corps `{ approuvePar, condensatManifeste, expireLe? }` ; refusée si le manifeste n'a pas
  été reçu de l'instance (`MANIFESTE_INCONNU`) ou si le condensat diffère. Échéance par défaut : 30 jours. L'approbation part
  dans `approbationsExport` de l'état voulu (`id` = l'export) et dans le jeton.
- **D-1201-10 — Le jeton d'export** n'est émis qu'à un contact qui porte `confiance` **et** `manifestesExport` (un agent
  ≥ 0.14.0 le porte toujours, vide au besoin) : un contact sans `manifestesExport` reçoit la réponse de 1200 à l'octet.
  Charge : les cinq champs d'AD-26 (`audience: apprentissage`), `emisLe`, `valableJusquA` (+24 h), `approbations`.
- **D-1201-11 — Le service vérifie hors ligne** : le certificat client (chaîne vers l'AC d'enrôlement par TLS, validité, sujet
  = instance) ; le manifeste et l'approbation du DG par la clé de ce certificat ; le jeton par la racine et les
  certificats de clé (`verifierArtefact`, l'horloge du service), son instance = celle du certificat, `valableJusquA` non
  passé, l'approbation de l'export (même condensat, échéance non passée). Il ne se connecte à rien d'autre (AD-14). La
  révocation d'un certificat n'est pas lue : une instance révoquée ne reçoit plus de jeton (nommé).
- **D-1201-12 — Les morceaux** : `PUT …/exports/{exportId}/morceaux/{numero}`, octets bruts (`application/octet-stream`),
  jeton dans l'en-tête `x-prospera-jeton-export` ; un morceau déjà reçu à l'identique ⇒ 200 sans rien réécrire, un autre
  contenu ⇒ 422 `MORCEAU_ALTERE` ; chaque ligne du morceau est un tableau JSON du nombre de champs du manifeste
  (`MORCEAU_ILLISIBLE`). Le contact envoie après chaque contact abouti ; une erreur se rejoue au tour suivant.
- **D-1201-13 — Après l'envoi** : l'agent note `ENVOYE`, efface l'échantillon de l'échange et **garde la table** (sa purge
  et la garde de 30 jours des contributions sont la 1202).
- **D-1201-14 — L'agent 0.14.0** : `manifestesExport` au contact (le contact signe, comme la copie du registre ; sans
  identité, rien ne part), le jeton reçu rangé dans l'échange, `AGENT_APPRENTISSAGE` (l'URL du service) au contact ; sans
  elle, rien n'est envoyé.

## Livraison (2026-12-10)

- **prospera-plateforme #57** (`dev` **`9b373b3`**, `headRefOid` `cdec6df`) : étiquette **`contrats-agent-v1.12`** posée
  sur le SHA fusionné.
- **agent-instance #16** (`dev` **`091eb1f`**, `headRefOid` `71744d3`) : **agent-0.14.0**.
- **centrale-service #17** (`dev` **`f29df3e`**, `headRefOid` `7bd2682`).
- **prospera-apprentissage-service #1** (`dev` **`9cb6231`**, `headRefOid` `26c1a1b`) : le socle et la réception du
  niveau 1.
- **Preuves locales** (sans CI GitHub, Node 25.2.1, sans Docker ; commentaire « Preuves locales » sur chaque PR) :
  - `tsc` vert ;
  - tests : plateforme 958/958, agent 340/340 (dont `apprentissage.test.ts` 12/12), centrale 218/218, apprentissage 10/10
    (serveur HTTPS réel, certificats clients de l'AC des vecteurs) ;
  - mutations : 7/7 (agent), 4/4 (centrale), 7/7 (service).
- **Verrou Docker** : jamais pris.
- **Écarts à la fiche** :
  - Les variables d'environnement s'appellent `CONTACT_APPRENTISSAGE` (contact : l'adresse https du service, absente :
    rien ne part) et `CONTACT_AC_APPRENTISSAGE` (l'AC du certificat TLS du service), pas `AGENT_APPRENTISSAGE`.
    L'exécuteur range les tables dans `AGENT_APPRENTISSAGE_PRIVE` (défaut : `<dossier du magasin>/apprentissage`, mode
    0600).
  - Les cas du contact (`contact.cas.json`) portent un JWS compact littéral pour `manifestesExport` : la marque
    `<vecteurs/etat-voulu-valide.jws>` n'est pas remplacée dans les requêtes rejouées par la centrale.
  - Le service garde les morceaux dans SQLite (BLOB, table `morceaux`), avec `exports` et `journal`.
  - Aucune étiquette git `agent-0.14.0` : le dépôt de l'agent n'en pose pas ; la version est `VERSION_AGENT`.
- **Réglages GitHub du dépôt neuf** : c'est à l'utilisateur de les faire. Fusion par rebase seule : déjà en place. La
  protection de branche n'est pas disponible sur ce plan (HTTP 403 « Upgrade to GitHub Pro »), comme pour les autres
  dépôts privés. Pas d'Actions.

## Nommé pour plus tard

- Le chemin d'un module (le service de l'IA) jusqu'à la file d'export ; la purge des tables et la garde de 30 jours (1202) ;
  la garde du registre côté service (1202) ; le compte de service de l'IA qui lira les échantillons reçus (C11).
- L'authentification du responsable des données à la console de Money Vibes (les routes d'opérateur restent de
  simulation) ; les écrans (console `AP-`, Dev B / A).
- La liste de révocation des certificats d'instance au service ; le niveau 2 (fermé) ; le niveau 3 (1202).
