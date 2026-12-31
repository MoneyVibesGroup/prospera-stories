# STORY-1354 : notification s'installe, et l'espace d'essai n'envoie rien

Status: in-progress (2026-12-30) — groupe D, hors lot. **Code fusionné** : `prospera-notification-service` #123, dev `2d8e1ea`.
Reste à prouver sur un vrai MongoDB et un vrai Redis, et par un appel réel du moteur (voir « Preuves »).

**Points :** 8 · **Dépôt :** `prospera-notification-service` (branche `MNV-pile-11-installation`, au-dessus de l'étage 10).
**Sources :** contrat de module `CONTRAT-DE-MODULE-2026-11-09.md` (C2, C12, C13), manifeste `notification` 1.4.0, PRD de
notification §9 (conservation), D-1129-11 et D-972-6 (le catalogue n'admet dans l'essai qu'un module qui sert `import` ET
`effacement`).

## Pourquoi

Le manifeste 1.4.0 déclare huit routes d'installation ; le service n'en sert aucune. Et une instance d'essai
(`INSTANCE_ESPACE=ESSAI`) envoie pour de vrai : le SMS d'une démonstration arrive chez une vraie personne.

## Ce qui doit être vrai à la fin

1. **AC-1** — En essai, aucun message n'atteint une passerelle, sur aucun canal et par aucun chemin (appel direct, essai de
   canal ou de modèle, masse, programmé, repli, reprise, faits remis à l'adresse d'un client). **Une seule exception** : les
   trois messages d'identité envoyés par auth (`invitation`, `verification-email`, `reinitialisation-mot-de-passe`), en e-mail
   seulement, marqués au journal (D-1354-5). La cloche dans l'application marche.
2. **AC-2** — Un canal ajouté plus tard est fermé en essai sans rien faire. Un espace inconnu ou absent du câblage ferme.
3. **AC-3** — Un envoi intercepté se lit au journal comme intercepté, jamais comme envoyé, délivré ou en panne. Il n'est pas
   rejoué, ne déclenche aucun repli et ne met aucune passerelle en quarantaine.
4. **AC-4** — Les huit routes du manifeste sont servies à l'identité `MOTEUR` seule, pour l'organisation de son jeton.
5. **AC-5** — L'export ne porte aucun secret. L'effacement ne touche que l'organisation demandée, garde ce que la loi impose,
   et se rejoue.
6. **AC-6** — Les trois vérifications suivent les critères du manifeste, mesure à l'appui.
7. **AC-7** — Un essai compare les routes servies à celles du manifeste.
8. **AC-8** — `INSTANCE_ESPACE` : toute autre valeur que `ESSAI` ou `REEL` empêche le démarrage.

## Contrat des routes

Toutes sous `/api/v1/instance/notification`, jeton de service `MOTEUR`, sans limite de débit.

| Route | Réponse 200 | Refus propres à la route |
|---|---|---|
| `GET /{organisationId}/export?format=json\|csv&objet=` | `export-c13-reponse@1`, ou un objet en CSV (`export-c13-csv@1`) | 400 `FORMAT_NON_SERVI`, 400 `OBJET_REQUIS`, 422 `OBJET_INCONNU`, 403 `NOTIFICATION_NOT_ENTITLED` |
| `POST /{organisationId}/import` | jamais (aucun objet) | 403 `ESPACE_REEL_REFUSE`, 422 `SCHEMA_NON_CONFORME`, 400 `ORGANISATION_INCOHERENTE`, 422 `SOURCE_NON_SERVIE`, 422 `OBJET_INCONNU` |
| `POST /{organisationId}/effacement` | `effacement-c13-accuse@1` | 403 `ESPACE_REEL_REFUSE`, 422 `SCHEMA_NON_CONFORME`, 400 `ORGANISATION_INCOHERENTE`, 422 `MOTIF_NON_SERVI`, 409 `ENVOIS_EN_COURS` |
| `POST /{organisationId}/verifications/{code}` | `verification-installation@1` | 404 `VERIFICATION_INCONNUE` |
| `GET /{organisationId}/sante` | `sante@1` | — |
| `POST /migrer` | `{schemaVersion: 1, module, statut: 'MIGRE', migrations}` | 409 `MIGRATION_INCOMPLETE` |

Communs : 401 (jeton absent, ou `JETON_DE_SERVICE_INVALIDE`), 403 `IDENTITE_DE_SERVICE_REQUISE` (un utilisateur), 403
`IDENTITE_DE_SERVICE_REFUSEE` (une autre identité, ou `MOTEUR` ailleurs qu'ici), 403 `ORGANISATION_HORS_JETON`.

## Décisions

### L'interception

- **D-1354-1 — La barrière est dans le registre des canaux**, juste avant l'adaptateur : tout message y passe, quel que soit
  l'appelant. Elle est fermée par défaut et ne s'ouvre que si l'espace vaut exactement `REEL`, si l'adaptateur se déclare
  interne (la cloche, seule), ou sur la marque de D-1354-5. Un essai d'invariant tient la liste des fichiers qui ouvrent une
  connexion et de ceux qui touchent un adaptateur.
- **D-1354-2 — Le refus est `ECRITURE_REELLE_DEPUIS_ESSAI`, en 422.** Il n'est pas rejouable et ne compte pas vers la
  quarantaine. Dans ce service, un 403 vient d'une garde, pas d'une règle du domaine.
- **D-1354-3 — Au journal : statut `ecarte`, motif `ECRITURE_REELLE_DEPUIS_ESSAI`, et `intercepte: true` dans la réponse.**
  Pas de statut neuf : `ecarte` veut déjà dire « n'est pas parti et ne devait pas partir », et chaque écran le connaît.
- **D-1354-4 — Ce que voit l'appelant.** Un envoi accepté puis remis par la file répond comme d'habitude (« un message
  intercepté vaut réussite », PRD du moteur) ; le journal dit la suite. Un essai de canal ou de modèle, remis sur-le-champ,
  répond 422.
- **D-1354-5 — Trois messages d'identité partent pour de vrai** (arbitrage du 25/12, FR-9 et FR-33 du PRD du moteur ;
  la première version interceptait tout). Sans eux, un prospect en essai ne peut ni entrer, ni rentrer après un oubli.
  - **Liste fermée**, en dur dans `src/domain/envoi/interception.ts` : `invitation`, `verification-email`,
    `reinitialisation-mot-de-passe`. Tous les autres messages d'auth sont interceptés : treize à ce jour, dont
    `invitation-espace-client`, qui va à un tiers. Une clé nouvelle l'est aussi. Demandé par le groupe B : un essai joue
    chaque clé absente de la liste et la voit interceptée.
  - **Qui l'ouvre** : auth, reconnue au jeton de service de `POST /service/envois` (`JETONS_DE_SERVICE` : un jeton par
    appelant). Le service pose la marque lui-même. Ni le corps de la requête, ni `moduleAppelant`, ni la clé seule ne la
    donnent. Le code distinguait déjà auth : rien n'a changé dans l'authentification.
  - **E-mail seulement.** La barrière reste au registre des canaux, fermée par défaut : elle revoit l'espace et le canal, même
    devant une marque.
  - **La marque suit le message en file**, avec ses nouveaux essais. Un envoi refait par auth (`refaireSiEchoue`) la reçoit de
    nouveau. Un repli ne la reçoit pas. **Après une coupure qui a vidé la file, ces trois messages ne repartent pas**, en essai
    comme en réel : leur lien secret n'est pas gardé (`SECRET_NON_CONSERVE`, règle d'avant cette story) ; auth en renvoie un.
  - **Au journal** : le statut habituel d'un message parti, plus `exceptionEssai: "MESSAGE_D_IDENTITE"` dans la réponse. Rien en
    espace réel.
  - **Le texte est celui de la plateforme. CONTESTABLE.** Une organisation peut réécrire ces trois modèles. En essai, sa version
    est ignorée pour eux : sinon un prospect ferait partir pour de vrai un texte de son choix vers toute adresse qu'il invite.
    Il ne verra donc pas son texte dans ces trois messages. En espace réel, rien ne change.
  - **Reste ouvert, accepté** : un membre de l'essai peut inviter n'importe quelle adresse ; les noms (organisation, invitant,
    personne) et la marque visuelle restent les siens ; si l'organisation a sa propre passerelle d'e-mail, c'est elle qui sert.
- **D-1354-6 — Les faits remis à l'adresse d'un client (webhooks) sont aussi interceptés.** Le fait est marqué
  `intercepteLe`, sans échec compté. Déclarer une adresse en essai répond 422, car sa vérification est un appel réel.
- **D-1354-7 — Interroger une passerelle reste permis en essai** (identifiants, approbation d'un modèle, disponibilité) :
  rien n'est envoyé à personne, et `canal-utilisable` en a besoin.
- **D-1354-8 — `INSTANCE_ESPACE` absent vaut toujours `REEL`** : les piles locales et les gates en dépendent. **Risque** : un
  espace d'essai déployé sans la variable se croit réel ; il envoie pour de vrai, et `sorties-interceptees-en-essai` répond
  « sans objet », en vert. Le service ne peut pas le voir seul. Au démarrage il écrit son espace au journal ; le déploiement
  doit poser la variable et le contrôler. **L'agent ne la pose pas encore (STORY-1344, groupe A)** : ne pas mettre notification
  dans un essai avant.

### Les routes

- **D-1354-9 — La route entière est réservée au moteur**, dans la garde et non dans le contrôleur : un utilisateur, même
  administrateur de la plateforme, est refusé.
- **D-1354-10 — L'import est servi sans aucun objet**, comme bilan (D-928-5) : le manifeste déclare `objetsDeReprise: []` et
  aucun jeu de démonstration n'a de part `notification`. Le groupe B confirme que ce refus en 422 suffit au catalogue.
  Répondre `IMPORTE` à zéro dirait un import qui n'a pas eu lieu.
- **D-1354-11 — L'effacement est servi en essai, pour `FIN_ESSAI` seulement**, comme les autres modules. Il suit
  l'inventaire de la rétention (`COLLECTIONS_A_SUPPRIMER`). **Gardés** : la base de preuves (consentements, audit des envois,
  actes de droits, attestations : le compte du service ne peut pas y supprimer), les interventions de la plateforme, les
  rapports de purge, l'habilitation et l'état publié. L'accusé ne compte que ce qui est parti.
- **D-1354-12 — Les personnes** (copie de l'IdP) partent si elles n'appartiennent à aucune autre organisation.
- **D-1354-13 — Les messages encore en file sont retirés avant l'effacement.** Sans cela une cloche programmée réécrirait dans
  l'organisation effacée. Un message déjà en cours de remise ne se retire pas : 409 `ENVOIS_EN_COURS`, rien n'est effacé, et le
  moteur rejoue une minute plus tard. Redis muet fait échouer l'appel. Le reste se fait en une seule transaction.
- **D-1354-14 — L'export suit l'état publié** (absent ou `NON_INSTALLE` : 403). Les autres routes ne le lisent pas, comme
  dans les autres services : l'effacement doit passer dans tout état.
- **D-1354-15 — Aucun secret à l'export.** Retirés : secrets de passerelle et de signature, jetons de webhook, de
  désabonnement et de domaine, charge brute des accusés, variables d'envoi (elles portent des liens et des codes). En plus,
  toute valeur chiffrée et toute variable nommée comme un lien ou un code est retirée où qu'elle soit. **Deux choses sortent
  telles quelles** : l'adresse des webhooks du client (un jeton écrit dans l'adresse sortirait avec elle) et le texte des
  messages de la cloche. L'export est monté en mémoire. `nonExportes` n'existe pas dans le contrat : la liste et ses
  raisons sont dans le code, gardées par un essai.
- **D-1354-16 — `migrer` construit les index de la base métier.** Le service n'a pas d'autre migration. Mongoose les demande
  déjà au démarrage, mais un échec y reste muet : ici il rend 409 avec le nom des collections. `un_seul_renvoi` (étage 10) est
  le premier qui peut échouer sur des données en double. Le travail est dans `MigrerC13.migrer()`, appelable sans HTTP : la
  commande `migrer` de l'image viendra avec STORY-1376 (modèle écrit par B), et la route HTTP reste.
- **D-1354-17 — La santé reprend les sondes de `/health`.** Le groupe B aurait voulu y lire l'espace : `sante@1` n'a que `etat` et
  `raison` et n'admet rien d'autre. Rien n'est ajouté ; l'espace se lit au journal du démarrage.
- **D-1354-18 — Corps reçus validés à la main.** `ajv` n'est pas une dépendance du service et la story n'en ajoute pas ; un
  essai rejoue les mêmes corps contre les schémas copiés à l'octet. Plus strict en un point : une date qui n'existe pas
  (30 février) est refusée.

### Les vérifications

- **D-1354-19 — `canal-utilisable`** compte les canaux qui ont une passerelle : celle de l'organisation, saine, ou à défaut
  celle de Money Vibes. La cloche ne compte pas. Une passerelle refusée, à vérifier ou en quarantaine ne compte pas, ni une
  passerelle saine que la remise refuserait : les deux règles doivent dire oui.
- **D-1354-20 — `sorties-interceptees-en-essai`** pousse une épreuve par chaque canal sortant et par la remise des faits, à
  travers la vraie barrière. Le manifeste dit « vers un destinataire réel » : l'épreuve vise une adresse réservée
  (`.invalid`) et une passerelle sans réglage, pour qu'une barrière cassée soit vue **sans** écrire à quelqu'un. Seule
  l'interception vaut vert. Une ligne de journal par canal, à clef fixe : rejouée, rien de plus. Une épreuve ratée garde sa
  ligne en échec et la suivante prend le rang d'après, sinon la vérification resterait rouge une fois la barrière réparée. Elle
  vérifie aussi, sans rien envoyer, que la marque de D-1354-5 n'ouvre aucun autre canal que l'e-mail.
- **D-1354-21 — `purge-a-jour`** : le critère est « rien d'échu depuis plus de 24 heures » (confirmé le 25/12). La purge passe
  une fois par jour : compter à la seconde rendrait orange chaque après-midi.
- **D-1354-22 — « Sans objet »** n'existe pas dans `verification-installation@1` : on répond `VERT` avec `Sans objet` en
  détail et sans mesure.

### Le manifeste

- **D-1354-23 — Le manifeste reste en 1.4.0** : le service sert maintenant ce qu'il déclare. `etatPublie` est servi par la
  partie A, pas par ce service. La copie du manifeste est à l'octet dans `src/vendor/manifeste/` ; `openapi.spec.ts` compare les
  routes dans les deux sens, `verifications.spec.ts` les codes des vérifications, et `app-cablage.invariant.spec.ts` exige
  que chaque contrôleur écrit soit servi par l'application.

## Deux défauts trouvés en route

- **Tout message d'essai (essai de canal, essai de modèle) répondait 500** depuis l'étage 9 ou 10 : la ligne du journal était
  créée sans `expireLe`, que le schéma exige. Corrigé : elle expire à la durée du journal de l'organisation.
- **Une garde de l'étage 10 était rouge** (`modeles.service.spec.ts`, STORY-1352, `550a5bc`) : elle prenait le mot « client »
  d'une variable pour un lien. Corrigée sur l'étage 10 lui-même (`d0fef0e`).

## Preuves

- **Joué** (specs ciblées, une à la fois) : interception, messages d'identité, identité, routes, export, effacement,
  vérifications, câblage de l'application entière, contrat OpenAPI ; types et eslint des fichiers touchés. 74 mutants écrits
  pour le lot, tous vus tués hors de la file, seuls ou à plusieurs dans un même passage. Presque tout le module
  `instance-c13` a été vert dès son premier essai : ce sont ces mutants, et non un rouge d'avant le code, qui prouvent que ses
  essais mordent. Pour D-1354-5, « les trois messages partent », la marque et le texte de la plateforme ont été rouges avant le
  code ; « le reste est intercepté » était vert d'avance (tout était fermé), et ne tient que par les mutants.
- **À la fusion (30/12/2026)** : types, build et suite unitaire entière verts (7 493 essais) à `ab096a7` ; bout en bout 360 / 360 et
  essais natifs 12 / 12 à `df44ab8`, quatre commits plus tôt.
- **Pas joué** : `schemas:verifier`, mutations dans la file, image Docker.
- **Pas prouvé** : l'effacement, sa transaction, les index et la file sur un vrai MongoDB et un vrai Redis (doublures
  seulement) ; un appel réel par le moteur ou le catalogue ; un des trois messages parti pour de vrai d'un essai, avec le vrai
  jeton d'auth.

## À signaler aux autres

- **`migrer`** : l'agent joue `docker compose run <service> migrer`, commande que l'image n'a pas encore. Elle viendra avec
  STORY-1376 ; d'ici là, seule la route HTTP marche.
- **Catalogue** : D-1354-5 et l'import sont tranchés, il peut nommer notification dans l'essai, une fois `INSTANCE_ESPACE` posé
  par l'agent (STORY-1344).
- **STORY-1112** : la limite « les autres messages de compte de l'auth d'essai » est tranchée ici (D-1354-5) ; à fermer là-bas en
  renvoyant à cette fiche. La liste blanche du catalogue ne change pas.
- Une facture envoyée depuis l'essai est interceptée ; son document est suivi comme un échec d'envoi.
- Un travail déjà terminé garde son contenu dans Redis jusqu'à la fin de sa conservation : l'effacement ne l'y retire pas.
