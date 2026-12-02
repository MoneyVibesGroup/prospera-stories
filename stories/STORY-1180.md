# STORY-1180 : la recette de l'espace client de bout en bout

Status: done — livré le 2026-12-02 (prospera-recette #40, `dev` `88f3794`) ; fiche et communs annoncés avant le code
(prospera-stories #1217, `main` `d12a659`) — lot 8 de D, n° 9

**Plan :** `coordination/PLAN-LOT-8-2026-11-27.md` §4.1, ligne n° 9. « Fini quand » : sur pile neuve, le cabinet invite,
le dirigeant active son compte et sa double authentification, le cabinet demande deux pièces, le dirigeant en téléverse
une par l'API mobile, l'écriture est proposée, un commentaire s'échange, la relance part, la seconde pièce satisfait la
demande.
**Épic :** EPIC-278 · **Points :** 5 · **Dépend de :** STORY-1174 → 1179 ✅ (et 1212, 1213) ; la reprise d'une pièce du
dossier dans un lot de factures (B, STORY-1097 « Suite du lot 8 », comptabilité `a59e0ba`).
**Dépôt :** `prospera-recette` (worktree `_wt-d-recette`, branche `MNV-1180`), parcours de D `espace-client` (plan §1.2 :
B tient tout le reste du dépôt). Aucun service ne change, sauf si la recette trouve une faute du produit.

## Ce qui doit être vrai à la fin (critères)

- **AC-1 — Une seule recette, sur pile neuve** (`npm run recette -- espace-client`) : volumes vidés, images des services à
  leur `origin/dev`, rien écrit en base (garde `recettes-sans-base.spec.ts`), un bilan contrôle par contrôle.
- **AC-2 — Les huit étapes, dans l'ordre du plan**, chacune par les vraies routes :
  1. le cabinet (inscrit, KYC approuvé) invite le dirigeant d'un dossier client (`POST /organizations/me/acces-client`),
     par e-mail, et un salarié par SMS (D-1180-4) ;
  2. le dirigeant active son compte par le lien reçu et s'enrôle à la double authentification (exigée du dirigeant),
     puis se reconnecte avec un code de l'application ; son jeton : audience `espace-client`, son seul dossier ;
  3. le cabinet demande deux pièces (`POST /dossiers/{d}/demandes-de-pieces`) ; le dirigeant en est prévenu (cloche,
     e-mail) ;
  4. le dirigeant téléverse la première **par l'API mobile** (`POST /api/v1/espace-client/pieces` du BFF), sur la ligne 1 ;
     le cabinet la voit (`origine: CLIENT`) ;
  5. la comptabilité reprend la pièce du dossier dans un lot de factures et **propose l'écriture** (lue par l'OCR) ;
  6. un commentaire s'échange sur la pièce (le dirigeant par le BFF, le cabinet par `document-service`, mention) ;
  7. la relance part ; le dirigeant en est prévenu ;
  8. la seconde pièce, sur la ligne 2, **satisfait** la demande ; une relance n'y est plus possible.
- **AC-3 — Lecture croisée** : un second client (autre dossier du même cabinet) ne lit ni la demande, ni les pièces, ni
  le fil du premier, et ne reçoit aucun de ses messages.
- **AC-4 — Les messages** : e-mails reçus par Mailhog, objets décodés (RFC 2047) ; SMS jusqu'à l'envoi routé (D-1180-4) ; aucun motif, libellé, nom de fichier ni secret dans un message.

## Décisions retenues par défaut (contestables)

- **D-1180-1 — Une recette jest du paquet** (`recette/espace-client.recette.ts`, aides pures dans `src/espace-client.ts`
  et leur spec), au patron des recettes de B (`archives`, `comptabilite`) : la pile de recette et son amorçage, puis
  `dossier-service`, `document-service`, `admin-panel`, `balance-service` et `comptabilite-service` levés à la demande.
- **D-1180-2 — Les images à leur `origin/dev`** par une surcouche hors du dépôt (`RECETTE_SURCOUCHES`, contextes de
  construction sur des archives `git archive origin/dev`), projet Compose `grp-d` ; les checkouts partagés ne sont pas
  touchés. Le BFF se construit depuis une archive du dépôt (aucun worktree de plus).
- **D-1180-3 — La relance** : document-service n'a **aucune horloge de recette** (`HorlogeSysteme` seule ; une date de
  relance n'est due qu'après le jour de création, D-1177-4) ; la recette n'en ajoute pas (aucune porte dérobée). La
  relance qui part est « Relancer maintenant » (D-1177-7, le geste du cabinet) ; la règle du cabinet est réglée par
  l'associée (`PUT …/regle-de-relance`) et la vue de la demande annonce la prochaine relance planifiée. Le passage du
  planificateur d'un jour à l'autre reste prouvé par 1177 (specs, mutations), nommé ici.
- **D-1180-4 — Le SMS jusqu'à l'envoi routé** (révisée au code ; l'annonce prévoyait la passerelle du cabinet vers le
  faux agrégateur de la recette) : le rôle d'associé (`CAB_ASSOCIE`) n'a pas `notification:canal:administrer`, le
  cabinet ne peut donc pas armer de passerelle SMS, et la recette n'élargit pas son rôle. La pile n'a aucune passerelle
  SMS : le dirigeant est invité par e-mail ; un salarié (Kodjo, `CLIENT_MEMBRE`) est invité par SMS, et son invitation
  est **routée** au canal `sms` (journal de `notification` : « envoi échoué », canal `sms`, « Le canal SMS n'est pas
  configuré »), son téléphone jamais en clair dans un journal. Kodjo n'activant pas son compte, ni la demande ni la
  relance ne lui envoient de SMS (destinataires : les comptes actifs, D-1177-10), et la recette le vérifie. La remise
  d'un SMS de demande ou de relance n'est pas prouvée ici (nommé).
- **D-1180-5 — L'écriture proposée** : le vrai `comptabilite-service` (B, `origin/dev`, construit sans rien y écrire) ;
  la pièce du dirigeant est un PDF de facture généré par la recette, lu par l'OCR de `document-service` ; le lot
  `POST …/factures/lots/pieces-du-dossier` la reprend par son empreinte ; la vue du lot rend la proposition (montants,
  lignes équilibrées). Rien n'est inscrit au brouillard (hors du « Fini quand »).
- **D-1180-6 — Les réglages ajoutés au profil de recette** (communs de B, ci-dessous) : le secret partagé auth ↔
  notification des destinataires (D-1177-10), tiré par le paquet dans `.recette/` et interpolé (jamais dans le dépôt,
  D-1126-2) ; l'adresse d'auth de `notification` ; `TRUSTED_PROXIES` de `dossier-service`, `document-service` et
  `notification` (« À faire au déploiement » de D-1179-12 : sans lui, un seul client fait tomber la limite par IP), **en
  CIDR** (`172.16.0.0/12,192.168.0.0/16`, `RECETTE_TRUSTED_PROXIES`) : un sous-réseau nommé (`uniquelocal`) est refusé
  au démarrage sous `NODE_ENV=production` (D-133-5), constaté au premier passage.
- **D-1180-7 — Le bucket `kyc-documents`** : sur un MinIO neuf, le script de la pile le crée à la main avant la recette
  (`kyc-service` le crée aussi à son démarrage) ; nommé : sa création au démarrage de `document-service`.

## Communs annoncés avant le code (D-L8-1 ; fichiers de B dans `prospera-recette`)

`docker-compose.recette.yml` (réglages seulement : `ACCES_CLIENT_JETON_NOTIFICATION` sur `auth-service`,
`AUTH_BASE_URL` et `AUTH_JETON_ACCES_CLIENT` sur `notification-service`, `TRUSTED_PROXIES` sur `dossier-service`,
`document-service`, `notification-service`) ; `src/compose.ts` (le secret tiré avec les autres clés de la pile) ;
`src/profil-de-recette.spec.ts` (la garde reconnaît ces réglages) ; `README.md` (section STORY-1180). Aucun service,
aucun contrat, aucun manifeste.

## Livré

- **`prospera-recette`** (#40, `dev` `88f3794`) : `recette/espace-client.recette.ts` (neuf étapes, 58 contrôles, bilan
  `BILAN-1180` au journal de la suite) ; `src/espace-client.ts` (TOTP RFC 6238, objet d'en-tête RFC 2047, facture PDF lue
  par l'OCR, secret des destinataires tiré dans `.recette/jeton-acces-client.txt`, recherche des secrets) et sa spec (12
  tests) ; communs de B conformes à l'annonce : profil (secret interpolé sur auth et notification, `AUTH_BASE_URL`,
  `TRUSTED_PROXIES` en CIDR sur dossier, document, notification), `src/compose.ts`, garde du profil (+1 test),
  `src/archives.spec.ts`, README (section STORY-1180). Aucun service, contrat ni manifeste.

## Preuves

- **Pile `grp-d` neuve** (volumes vidés, bucket `kyc-documents` créé à la main, images à leur `origin/dev` : auth
  `8cb216a`, kyc `9cef9cb`, catalogue `d944b06`, dossier `bd23670`, document `295f721`, notification `f02de57`, BFF
  `6025df8`, comptabilité `4c97605` ; paiement et balance aux checkouts du poste, égaux à `origin/dev`) : **9/9 tests,
  `BILAN-1180 58/58 contrôles verts`** (242 s). L'écriture proposée : 100 000 HT, 18 000 TVA, 118 000 TTC, lignes
  équilibrées, pièce `LUE` par l'OCR. Objets décodés : « … vous ouvre votre espace client », « Pièces à déposer avant le
  07/12/2026 », « Rappel : 1 pièce(s) à déposer avant le 07/12/2026 ». **0 secret sur 39** (mots de passe, jetons,
  clé et codes de secours du second facteur, liens, défis, secret des destinataires, téléphone) dans les journaux
  d'auth, notification, document, dossier, BFF et comptabilité.
- Premier passage (02:40) : 9/9 rouges dans le `beforeAll` — `dossier-service` et `document-service` refusaient
  `TRUSTED_PROXIES=uniquelocal,loopback` au démarrage ; corrigé (CIDR), second passage vert.
- `npm test` du paquet 219/219, `tsc`, prettier. Verrou Docker : construction 02:15 → 02:39, recettes 02:39 → 02:55 et
  02:57 → 03:07 ; rendu à chaque fois, B et C prévenus ; aucun conteneur `grp-d`.

## Pièges

- **`TRUSTED_PROXIES` : un sous-réseau nommé est refusé en production** (`trusted-proxies.util.ts`, D-133-5) : en
  déploiement comme en pile, l'adresse (ou le CIDR) du BFF, jamais `uniquelocal`.
- **L'appartenance du client arrive à `notification` par Kafka** et aucune route ne la montre : une demande créée juste
  après l'activation pourrait ne prévenir personne (refus métier journalisé, D-1177-11). La recette attend 20 s.
- **Le lecteur de factures prend la première occurrence** de chaque motif : le numéro (« FACTURE NO … ») avant tout autre
  « FACTURE », la date en « EMISE LE », aucun « HT » hors du total.

## Nommé pour plus tard

- La remise réelle d'un SMS de demande ou de relance (passerelle du cabinet : droit `notification:canal:administrer`
  pour l'associé, ou délégation du support) ; la relance planifiée d'un jour à l'autre dans une pile (horloge de
  recette de `document-service`, si un besoin se montre).
- La création du bucket `kyc-documents` au démarrage de `document-service` (aujourd'hui `kyc-service` la fait, et une
  pile sans lui la fait à la main).
- Une route ou un fait qui montre l'appartenance du client projetée chez `notification` (lever l'attente de 20 s).
- Les valeurs de la limite de débit de l'API mobile (Q-D-48) : la recette ne les a pas mises en tension.

## Suivante

STORY-1173 (l'import d'écritures depuis un fichier d'échange ; débloquée : 1158 de B fusionnée, comptabilité `4052d8c`).
