# STORY-1342 : qui ouvre les pièces d'un dossier KYC

Status: code (écrite par le groupe A en relais de B). Contrat approuvé par B le 2026-12-24, avant le code ; fiche écrite le même jour.

**Complexité :** moyenne (une route, un droit, une trace qui ne se perd pas, trois dépôts à fusionner dans l'ordre)

**Dépôts :** `prospera-kyc-service` (deux PR), `prospera-admin-panel-service`, `frontend-admin-panel` (relu par D).
**Source :** point 30 des arbitrages du groupe B (2026-12-23). **Dépend de :** STORY-013 (liens signés), STORY-045 (lecture automatique), STORY-103 (droits de plateforme).

---

## Pourquoi

Le support et l'auditeur doivent lire la fiche d'une organisation sans voir ses pièces. Or le droit `org:read` suffisait
pour recevoir les liens du RCCM et de la carte CFE, avec ce que la lecture automatique y a lu. Et la console affichait
« Consultation tracée » alors qu'aucune lecture n'était enregistrée.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | Une pièce s'ouvre par sa propre route, une à la fois, réservée à qui porte `kyc:approve` ou `kyc:reject` ; la réponse n'est jamais mise en cache | e2e, mutation |
| AC-2 | Chaque ouverture est enregistrée **avant** que le lien parte : qui, quand, quelle pièce, `DONNEE`. Trace en échec : 503, aucun lien | tests, mutation |
| AC-3 | Un porteur de `org:read` sans droit de décision reçoit 403 et laisse une trace `REFUSEE` ; ni le dossier ni la pièce ne sont lus, et la réponse ne dit rien de plus | e2e, mutation |
| AC-4 | Un compte de cabinet, ou sans `org:read`, reçoit 403 sans trace | e2e, mutation |
| AC-5 | Trace d'un refus en échec : le 403 reste un 403, avec une ligne de journal. Les journaux ne portent ni l'URL ni une valeur lue | tests |
| AC-6 | Une pièce d'une autre organisation : 404 ; une pièce remplacée : 409 `PIECE_REMPLACEE` | e2e, mutation |
| AC-7 | Le détail du dossier et la fiche du BFF ne portent plus ni lien ni valeur lue, seulement `signaux {illisible, expiree, ecart}` ; `ocrSummary` et l'ETag ne changent pas | tests, e2e, mutation |
| AC-8 | Le BFF relaie avec sa garde `org:read` ; le 403 de kyc revient tel quel ; aucune nouvelle tentative automatique | e2e, mutation |
| AC-9 | La console n'ouvre une pièce qu'au clic ; « Consultation tracée » n'apparaît qu'une fois la pièce ouverte ; un lien expiré se redemande au clic | tests d'écran, parcours simulé, mutation |
| AC-10 | La console marche avant et après le retrait du lien dans le détail de kyc | tests |
| AC-11 | Une pièce que la lecture automatique n'a pas su lire s'ouvre et se trace comme les autres, avec un avertissement avant le bouton | tests d'écran, parcours simulé, mutation |
| AC-12 | Qui a déposé une pièce ne l'approuve pas. Dossier : 403 `KYC_DEPOSANT_NE_PEUT_PAS_APPROUVER` si le décideur a déposé une des pièces courantes ; pièce : même refus pour la sienne. Rien n'est écrit ni émis. Rejeter, renvoyer pour correction, ou approuver sans avoir rien déposé restent permis. Les 404 et 409 existants ne changent pas | tests, e2e, vrai MongoDB, mutation |

## Décisions

Arbitrées le 2026-12-24 (B, et Fable par délégation de l'utilisateur) : pas de droit `kyc:read` en 1.0 ; les valeurs lues
sortent de la fiche ; la trace n'a pas de route de lecture ; l'ouverture est un `GET` au clic ; deux PR kyc.

Retenues par défaut (contestables) :

- **D-1342-1** : la trace s'écrit avant la signature du lien. Si la signature échoue ensuite, la trace dit une ouverture qui n'a pas eu lieu : elle peut dire trop, jamais trop peu.
- **D-1342-2** : la trace garde l'organisation, la pièce, le lecteur, l'issue et l'instant. Ni le type de la pièce, ni sa version, ni l'URL, ni une valeur lue.
- **D-1342-3** : un refus dont les identifiants n'ont pas la bonne forme (24 caractères hexadécimaux) n'est pas tracé : le texte reçu ne serait pas un identifiant.
- **D-1342-4** : 404 et 409 opposés à qui a le droit d'ouvrir ne sont pas tracés : rien n'a été montré.
- **D-1342-5** : le BFF relaie 403, 409 et 503 par leur code, et rend un 404 neutre, pour qu'une adresse interne ne sorte pas.
- **D-1342-6** : dans la console, choisir une pièce ne l'ouvre pas : un bouton le fait. Charger le document à l'arrivée sur l'écran enregistrerait des lectures que personne n'a faites.
- **D-1342-7** : revenir sur une pièce dont le lien vit encore la remontre sans nouvelle ouverture. Passé l'expiration, elle se referme quand on la quitte ; le document déjà affiché reste lisible. Il reste aussi quand le nouveau lien ne vient pas (panne), avec l'échec à côté du bouton ; il se ferme sur 403, 404 ou 409.
- **D-1342-8** : si une pièce est remplacée pendant la revue, le dossier se recharge d'un clic et la marque posée sur l'ancienne n'est pas envoyée.
- **D-1342-9** (arbitrée par Fable le 2026-12-25, par délégation de l'utilisateur) : une pièce que la lecture automatique n'a pas su lire s'ouvre au clic, avec la même trace que les autres. Avant le bouton, l'écran dit : « Prospera n'a pas su lire cette pièce. Ouvrez-la et vérifiez-la vous-même. » `unreadable` veut dire « confiance sous le seuil ou aucun champ lu », pas « fichier abîmé » : la console seule la fermait, avec une phrase fausse (« en-tête invalide »). L'état « fichier abîmé » de l'écran est retiré, rien ne le produit. Une pièce absente ou remplacée reste fermée.
- **D-1342-10** (tranchée par B le 2026-12-26) : une pièce courante est une pièce `SUBMITTED`, quelle que soit sa marque de revue (approuvée ou rejetée seule, elle fait toujours partie du dossier). Une pièce remplacée par un autre déposant ne compte plus.

**Défaut corrigé à la source (console)** : un écart de lecture est un objet `{field, declared, read, kind}` ; l'écran le
lisait comme un nom de champ. La comparaison « déclaré / lu » disparaissait donc justement quand il y avait un écart.

## Contrat

`GET /api/v1/admin/kyc/:orgId/documents/:documentId/consultation` (kyc), relayée par
`GET /api/v1/admin/orgs/:orgId/kyc/documents/:documentId/consultation` (BFF).

| Réponse | Quand |
|---|---|
| 200 `{documentId, type, version, mimeType, url, expireLe, extraction?}`, `Cache-Control: no-store` | la pièce s'ouvre |
| 403 | sans `kyc:approve` ni `kyc:reject` |
| 404 | pièce inconnue, d'une autre organisation, ou identifiant malformé (pour qui décide) |
| 409 `PIECE_REMPLACEE` | un dépôt plus récent l'a remplacée |
| 503 `CONSULTATION_INDISPONIBLE` | trace ou stockage en panne |

Collection neuve `kyc_consultations`, en ajout seul : `tenantId, documentId, lecteurUserId, issue, survenueLe`. Aucune
migration, aucune purge. Droits et catalogue inchangés.

## Livraison

| Ordre | PR (brouillon) | Contenu |
|:--:|---|---|
| 1 | kyc #38, `090cc07` | la route, le droit, la trace |
| 2 | BFF #62, `e86a421` | le relais ; la fiche sans contenu |
| 3 | console #44, `5a20306` | l'écran de revue ouvre par le BFF |
| 4 | kyc #39, `c75452e` | le détail sans lien ni valeur lue |

⛔ **#39 avant la console** : l'écran de revue ne montrerait plus aucune pièce. #39 est à rebaser sur `dev` après #38.

**Preuves au moment de l'écriture** (outil léger, sans Docker) : kyc #38 : 107 essais, 5 mutations tuées ; kyc #39 : 145 essais, 2 mutations ; BFF : 160 essais, 4 mutations ; console : 115 essais d'écran et de client, 11 mutations. Toutes les mutations sont tuées.

**Pas encore prouvé** : types, eslint, suites complètes et build (lots déposés), parcours simulé et captures de la console,
et tout ce qui demande la pile.

## Passe Docker (B), avec un vrai MinIO

À jouer sur kyc #38, le BFF et la console ; les étapes 1 à 6 se rejouent après #39.

1. `npm run test:chain` du BFF (`kyc-chain`) : les deux pièces s'ouvrent par la route et leur lien est servi.
2. Dans la console, avec un compte qui décide : ouvrir le RCCM. Il s'affiche depuis `localhost:9000`, « Ouvrir dans un onglet » marche. Le cadre est en `sandbox` strict depuis AP-INT-1 : vérifier qu'un vrai PDF s'y affiche, pas seulement une image.
3. Attendre l'expiration (`MINIO_PRESIGNED_TTL`, 300 s ; la baisser pour l'essai). Recharger le même lien dans un onglet : MinIO le refuse (403). « Demander un nouveau lien » en rend un qui marche.
4. Base `kyc_service` : `db.kyc_consultations.find().sort({survenueLe: 1})` montre une ligne `DONNEE` par ouverture, avec le bon lecteur, et rien d'autre que les cinq champs.
5. Avec un compte au rôle SUPPORT : l'appel au BFF rend 403, une ligne `REFUSEE` s'ajoute, et le corps ne dit rien de plus. Avec un compte de cabinet : 403, aucune ligne.
6. Redéposer le RCCM pendant que la revue est ouverte : « Pièce remplacée », puis « Recharger le dossier » montre la v2.
7. Arrêter MinIO : 503 et « Ouverture impossible pour le moment ». Le relancer : « Réessayer » ouvre la pièce.
8. Journaux de kyc et du BFF pendant la passe : chercher `X-Amz` et la dénomination lue ; aucune occurrence.
9. Déposer une photo floue ou un PDF sans texte : l'avertissement s'affiche, la pièce s'ouvre et une ligne `DONNEE` s'ajoute.
10. Après #39 seulement : avec le compte SUPPORT, le détail de kyc et la fiche du BFF ne contiennent ni `X-Amz` ni valeur lue.
11. AC-12 : `MONGODB_URI_TEST=<réplica set> npm run test:mongo` dans kyc (`test/kyc-deposant.integration-spec.ts`).

## Points du PO

1. Combien de temps garder la trace des ouvertures ? À poser au juriste. *Défaut : aucune purge.*
2. Tranché le 2026-12-25 : une pièce que la lecture automatique n'a pas su lire s'ouvre, avec un avertissement (D-1342-9).
3. Pour information : dans un cabinet, tout membre ouvre les pièces KYC de son cabinet, anciennes versions comprises. *Défaut : inchangé.*

## Reste (hors 1342)

- Ouvrir la console aux rôles qui ne portent que `org:read`, et inviter le support et l'auditeur : **seulement après #39**.
- Un écran pour relire les ouvertures, réservé à un administrateur de la plateforme.
