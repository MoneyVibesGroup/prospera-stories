# STORY-1399 : sur site, répondre à un retour en arrière proposé

Status: proposed. Fiche écrite le 2026-12-25 par A en relais, relue par B le même jour : d'accord pour coder, après 1398 et 1379. Conception acceptée par B le 2026-12-26. Code en cours.

**Complexité :** forte (huit dépôts, un écran)

**Épic :** EPIC-151. **Dépôts :** `agent-instance`, `prospera-plateforme` (contrats), `platform-catalog-service`, `auth-service` (les administrateurs de l'installation), `notification-service` (les deux modèles, écrits par D), `centrale-service` (elle recopie les contrats), `prospera-app` (la coque : l'Administration, `/m/instance`), `prospera-stories` (la spine).
**Dépend de :** 1391, 1398, 1379. **Avant :** STORY-1402, STORY-1421 (la restauration qui repose aussi la version d'avant), et le premier client installé sur site (`arbitrage-1391.md`). La limite technique est la première **mise à jour** livrée ; si la story glissait après la première installation, repasser par Fable.
**Ancrage :** AD-11, AD-22, AD-37, FR-17, FR-18, FR-35.

---

## Pourquoi

Quand la version visée est plus ancienne que celle en service, l'agent dit `RETOUR_PROPOSE` et attend. **Personne ne peut répondre** : ni route, ni commande, ni écran. Les retours automatiques, après une mise à jour ratée, marchent déjà, mais personne n'en est averti.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | **La voie principale est l'écran** (AD-37) : `POST /api/instance/v1/commandes` de la partie A, droit `instance:mise-a-jour:revenir` (rôle « Administrateur de l'installation », voir « Qui peut répondre »), commande idempotente. Le catalogue du réel la remet à l'exécuteur avec le jeton, dans l'en-tête `Authorization`. L'agent rejuge ce jeton (AC-14) ; il ne le garde ni ne le journalise | essais : jeton faux, expiré, sans droit, administrateur nommé ; commande rejouée |
| AC-2 | **Le secours est sur la machine** : `agent-montage revenir --version <version>+<niveau>`, sur le modèle de `agent-montage reprendre` (demande marquée par la clé des sauvegardes, une seule fois). Il montre le même avertissement et exige la même confirmation. Il sert quand l'écran ne répond plus, donc **sans auth ni catalogue** : il ne lit que le magasin de l'agent. Une première exécution montre l'avertissement et un code ; la seconde le confirme (`--par "<nom>" --confirmer <code>`). Ce qui prouve la demande est l'accès à la machine (la clé des sauvegardes la marque) ; le nom est déclaré, pas prouvé. Il fait 80 caractères au plus, sans retour à la ligne ni caractère de contrôle, car il part dans un courrier. Les deux vont au journal scellé, voie `MACHINE` | essais : auth et catalogue **arrêtés** ; code périmé ; demande non marquée ; rejouée |
| AC-3 | **La réponse vaut pour un couple exact** : version en service, version visée. Si l'une change, elle tombe et l'agent repropose. Elle porte aussi l'empreinte de ce que l'écran a montré (codes fermés, `AVEC_PERTE`, date limite) : l'état a changé, 409, et l'écran relit | essais : chaque champ qui change |
| AC-4 | **« Rester sur cette version »** se garde au journal, se dit à la centrale, et ne se redemande pas pour le même couple | essai |
| AC-5 | ⛔ **Rien n'est contourné** : `RESTAURER_D_ABORD`, l'état de confiance et le verrou de composition passent d'abord. Une sauvegarde est tentée après l'essai, juste avant la bascule. **Amendé le 2026-12-26** par B (ajout 4) : « si cette sauvegarde échoue, le retour continue avec une ligne au journal, comme une `SANS_PERTE` aujourd'hui. Bloquer enfermerait le client dans la version qui lui pose problème. » `GET /retour` garde l'issue de cette sauvegarde, même une fois le retour fini, et la date de la dernière réussie | un essai par cas ; sauvegarde ratée : le retour se fait, et le dit |
| AC-6 | ⛔ **Un « oui » ne suffit pas**, trois refus, qui renvoient à la restauration : `RETOUR_AVEC_PERTE` quand la version qu'on **quitte** est `AVEC_PERTE` (c'est elle qui a transformé les données, pas la version visée) ; `RETOUR_TROP_TARD` après `retourArriereJusquau` ; `RETOUR_D_UN_SEUL_PAS` si la version visée n'est pas `versionPrecedente`, au niveau de correctif courant au moins : un retour ne retire jamais un correctif (D-1194-7). Un correctif `SANS_PERTE` posé sur une version `AVEC_PERTE` n'efface pas ce qu'elle a transformé | un essai par refus, dont une version quittée `SANS_PERTE` et une visée `AVEC_PERTE` : admis |
| AC-7 | **L'avertissement compare les deux manifestes signés** : ce que la version en service sait servir et que la version visée ne sait pas, limité aux codes du droit de l'espace. ⛔ Pas les versions octroyées : un exercice commencé en 2.7 garde 2.7 quand le droit passe à 2.8, et serait oublié. Code et version nommés, jamais un nombre deviné | essai : droit en 2.8, version visée jusqu'à 2.6, l'avertissement nomme 2.7 et 2.8 |
| AC-8 | ⛔ Liste absente d'un manifeste : l'écran dit qu'on ne sait pas. Jamais « rien ne ferme » | essai |
| AC-9 | **Essai d'abord, réel ensuite**, par le même plan qu'une mise à jour. À `PROMUE`, 1391 ramène les droits toute seule. Un échec dans l'essai laisse le réel intact | essai du plan |
| AC-10 | **L'avis à l'administrateur part après tout retour**, demandé ou automatique, une fois par retour, même si le catalogue redémarre. ⛔ **Le retour automatique surtout** : personne ne l'a demandé, et STORY-1391 ne fait que l'écrire au journal (`RETOUR_FAIT`, `automatique`, `alerte`). Le même avis (« Après », plus bas) est ENVOYÉ ici | essais : une mise à jour ratée dans le réel, un avis envoyé, un seul ; ratée dans l'essai seulement, aucun avis de fermeture du réel ; catalogue relancé, quatrième avis du jour |
| AC-11 | L'écran marche au clavier et à 360 pixels ; le bouton du retour n'a jamais le focus à l'ouverture | captures à 1280 et 360 |
| AC-12 | **La route des commandes sert plusieurs types.** `POST /api/instance/v1/commandes` prend une liste FERMÉE de types, chacun avec **son** droit : la réponse à un retour (`instance:mise-a-jour:revenir`), l'assistance de Money Vibes (`commande-support@1`, `instance:support:ouvrir`, écran en STORY-1402). ⛔ Le droit de l'un n'ouvre pas l'autre ; un type inconnu est refusé avant tout dépôt | essais : chaque type avec son droit, avec le droit de l'autre, sans droit ; un type inconnu |
| AC-13 | **L'agent peut vérifier un jeton.** Le gabarit d'installation renseigne `AGENT_AUTH_JWKS`, l'adresse des clés de l'`auth-service` du réel. Il est vide par défaut aujourd'hui (`gabarits/instance/agent.compose.json`) : l'agent refuserait toutes les commandes, `DROIT_INVERIFIABLE`. ⛔ Une installation sans cette adresse ne démarre pas en silence | essai du gabarit ; essai de l'agent, sur l'adresse composée, avec un jeton du réel admis et un jeton de l'essai refusé |
| AC-14 | **Le jeton est jugé en entier, pour toutes les commandes** (retour, support, consentements) : signature RS256, échéance, émetteur, audience, organisation de l'instance, droit. Sans `org`, ou d'une autre organisation : refusé. L'audience est `platform-catalog-service` ; l'accord d'un client garde `espace-client` | un essai par champ, sur chacun des vérificateurs |
| AC-15 | **Les clés se lisent dans le conteneur d'auth** (`docker compose exec`), après une première lecture du jeton **sans le croire** : ce qui est refusable l'est avant tout `exec`. Un `exec` à la fois, 10 secondes et 64 Ko au plus ; tout champ de clé privée refusé. Pendant une promotion ou une restauration : refus avant l'`exec`. Clés illisibles : `DROIT_INVERIFIABLE`, jamais une acceptation | essais : aucun `exec` pour un jeton refusable ; clé tournée, admise ; clé révoquée, refusée ; sortie trop longue, champ privé, délai |
| AC-16 | ⛔ **`GET /heure` est servi quoi qu'il arrive.** Une commande à la fois, 429 au-delà ; la lecture du corps est bornée en taille et en temps. `POST /commandes` et `GET /retour` ne répondent qu'à l'adresse `heure-reel` : 404 à `heure-essai` | essais sur les deux écoutes ; l'heure lue pendant un flot de commandes et un corps qui n'arrive pas |
| AC-17 | **Un identifiant vaut un contenu.** Même identifiant, même contenu : même réponse. Autre contenu : 409. Le jeton est jugé avant de regarder l'identifiant. La décision est au magasin avant la réponse, qui dit « noté », jamais « fait » | essais, dont une coupure entre les deux |
| AC-18 | ⛔ **Aucun jeton dans un journal ou une erreur**, ni chez l'agent, ni chez le catalogue | essais à valeur témoin, des deux côtés |
| AC-19 | **La sauvegarde d'avant la mise à jour se retrouve.** La purge l'épargne avec toute sa chaîne jusqu'à `retourArriereJusquau` : c'est souvent un incrément, illisible seul. `GET /retour` en donne la date, ou rien s'il n'existe pas : l'écran dit alors « n'arrive pas à dire » | essais : après la promotion, après un correctif, après la purge, délai passé, capture ratée |
| AC-20 | ⛔ **Un jeu ne se rejoue que sous la version qui l'a écrit.** Chaque jeu porte la version en service à la capture, sous sa marque. Une décision écrite du DSI ne lève pas ce refus (`VERSION_DIFFERENTE`). Deux cas admis : le réel interrompu, dont la version d'avant est reposée juste après ; après un retour, un jeu de la version quittée, si toutes les versions quittées sont `SANS_PERTE`. Un correctif ne migre rien : seul `x.y.z` compte | essais : un tableau des cas, dont une version `AVEC_PERTE` au milieu ; la décision du DSI |
| AC-21 | **Une sauvegarde est forcée juste après une mise à jour réussie.** Sans elle, AC-20 laisserait le client sans jeu restaurable jusqu'à l'échéance suivante. En échec : journal, nouvel essai toutes les cinq minutes ; la mise à jour reste acquise | essais |
| AC-22 | ⛔ **Aucune version `AVEC_PERTE` ne se publie** tant que STORY-1421 n'est pas livrée : `construireVersion` la refuse | essai de la publication |
| AC-23 | **La réponse se garde pendant deux empêchements** : `MISE_A_JOUR_FERMEE` et `EXECUTANT_ABSENT`. Elle s'applique à leur levée, rejugée en entier. Les autres empêchements refusent toujours (409), `MANIFESTE_ABSENT` compris : sans le manifeste, ce qui se ferme ne se sait pas, et la réponse tomberait à son arrivée | essais : gardée puis levée avant la date, elle part ; agent redémarré entre la réponse et la levée |
| AC-24 | ⛔ **Aucun geste dans le réel ne commence après la date limite.** Elle ne se suspend pas. Rejugée à chaque tour, et juste avant le premier geste dans le réel : dépassée, l'essai revient à la version du réel et la réponse tombe. Un geste déjà commencé dans le réel va au bout | essais : levée à l'instant exact de la date, rien ne part ; plan ouvert à temps et date passée avant la bascule, ou pendant la sauvegarde, le réel n'est pas touché ; bascule commencée puis coupée, elle finit |
| AC-25 | **On peut changer d'avis** tant qu'aucun plan n'est ouvert : « Rester » remplace un « revenir » gardé, à l'écran ou sur la machine (`agent-montage rester`, qui montre d'abord la réponse gardée et un code tiré d'elle, puis `rester --par "<nom>" --confirmer <code>` : si la réponse a changé entre les deux, elle tient, et la demande est refusée). Une restauration fait aussi tomber la réponse | essais, par les deux voies |
| AC-26 | **Une réponse tombée dit pourquoi**, dans une liste fermée : `DELAI_PASSE`, `PROPOSITION_CHANGEE`, `RESTAURATION`, `REMPLACEE`. La cause est dans `GET /retour` et au contact : Money Vibes sait qu'un client voulait revenir et n'a pas pu. Pour les deux premières, chaque administrateur reçoit le courrier `retour-non-fait`, une fois par réponse ; pour les deux autres, personne : quelqu'un d'ici vient d'agir | un essai par cause ; courrier : une fois, même après un redémarrage ; un texte trop long se coupe et ne retient rien |
| AC-27 | **Une centrale d'avant v1.23 ne coupe pas le contact** : la licence et les faits de paiement arrivent, sans `retour` ; à jour, elle le reçoit au contact d'essai suivant | essais : elle refuse `retour` ; un autre refus (aucun second envoi) ; second envoi refusé ; mise à jour ensuite ; mêmes faits de paiement dans les deux corps |
| AC-28 | ⛔ **Une sauvegarde restaurée ne laisse dire à personne que les données sont gardées.** `dernierRetour` de `GET /retour` porte `restaureAu` (la sauvegarde) et `restaureLe` (quand on l'a restaurée), ensemble ou pas du tout, ni au bus ni au contact. `restaureLe` au plus tard à la date du retour : la restauration l'a précédé. Après : elle est postérieure, le même retour le dit, et aucun courrier ne part. Une restauration sans aucun retour noté n'annonce rien | essais : avant, au même instant, après ; retour demandé ou automatique ; restauration arrivée avant l'envoi du courrier |
| AC-29 | ⛔ **L'agent muet, ou qui parle d'un autre retour, ne veut jamais dire « pas de restauration ».** Muet un jour entier (288 tours du minuteur du catalogue, comptés en base : l'heure, elle, vient de l'agent et s'arrête avec lui) : un courrier neutre, d'après l'annonce, un par jour au plus pour l'installation, et aucun second quand il reparle. Un autre identifiant un jour entier : aucun courrier, une ligne au journal, `NON_ENVOYE` dans l'accusé et à l'écran | essais : muet puis revenu ; muet un jour ; coupure au milieu ; deux retours le même jour ; autre identifiant |
| AC-30 | ⛔ **Un plan qui attend ne prive personne de sauvegarde.** Tant qu'il n'a pas touché le réel, un plan qui attend sa date (ou la fin du gel) ne retient ni les sauvegardes programmées, ni une restauration. À son heure il se rejuge : réel remis à une autre version par la restauration, il est abandonné et un plan neuf repart, essai compris ; restauration entamée sans aller au bout, rien ne part et rien du réel ne se sauvegarde avant une restauration réussie | essais : attente de date, gel, plan au travail ; restauré à la même version, à une autre, à moitié ; sauvegarde après une restauration coupée |
| AC-31 | **Le courrier d'un retour ne repart pas quand la base du catalogue est restaurée.** L'agent garde, par retour, les vingt derniers accusés ; `ENVOYE` est définitif, et ce retour ne s'annonce plus. Jamais accusé : il s'annonce encore, un doublon rare vaut mieux qu'un silence | essais : accusé reçu puis base restaurée ; aucun accusé ; deux retours du même message |
| AC-32 | ⛔ **Des données à moitié restaurées ne se servent pas.** Dès qu'une restauration a vidé quelque chose et tant qu'aucune n'a réussi, les applications du réel restent ARRÊTÉES, même si l'agent redémarre ou veut compléter l'espace. Une restauration réussie relance tout. Un échec avant de rien vider relance tout aussi : les données sont intactes. La commande `agent-montage restaurer` marche applications arrêtées, et prend une autre sauvegarde si la première est abîmée | essais : échec au milieu, coupure à chacun des onze gestes, premier jeu abîmé puis un autre, MinIO laissé arrêté par la restauration d'avant |

## Les textes

Arbitré par Fable le 2026-12-25, par délégation de l'utilisateur. Ils remplacent les phrases correspondantes de l'arbitrage de 1391.

« S'il y en a » reste dans chaque texte : l'agent connaît les versions, pas les exercices.

| Cas | Avant le retour | Après |
|---|---|---|
| Des versions se ferment | « Cette version de Prospera ne sait pas lire le plan comptable 2027.1. Les exercices commencés avec lui, s'il y en a, seront fermés tant qu'une version qui sait le lire n'est pas installée : ni saisie, ni calcul, ni dépôt. Les données sont gardées. Prévenez les personnes qui s'en servent avant de continuer, surtout si un dépôt est proche. » | « Retour fait. Fermés tant qu'une version qui sait le lire n'est pas installée : les exercices commencés avec le plan comptable 2027.1, s'il y en a. » |
| Des règles fiscales se ferment | « Cette version de Prospera ne sait pas lire les règles fiscales 2027.1. Les déclarations préparées avec elles, s'il y en a, seront fermées tant qu'une version qui sait les lire n'est pas installée : ni saisie, ni calcul, ni dépôt. Les données sont gardées. Prévenez les personnes qui s'en servent avant de continuer, surtout si un dépôt est proche. » | « Retour fait. Fermées tant qu'une version qui sait les lire n'est pas installée : les déclarations préparées avec les règles fiscales 2027.1, s'il y en a. » |
| L'ancienne version ne connaît que des règles retirées | « Cette version de Prospera ne connaît que des règles fiscales retirées depuis. Les déclarations de cette année, s'il y en a, seront fermées tant qu'une version de Prospera qui connaît les règles en vigueur n'est pas installée. » | comme ci-dessus, la version nommée |
| On ne sait pas | « Prospera ne sait pas si cette version sait lire toutes les règles et tous les plans comptables utilisés ici. Des exercices pourraient être fermés tant qu'une version de Prospera qui sait les lire n'est pas installée : ni saisie, ni calcul, ni dépôt. Les données sont gardées. Prévenez les personnes qui s'en servent avant de continuer, surtout si un dépôt est proche. » | « Retour fait. Prospera ne sait pas si des exercices sont fermés : ouvrez ceux en cours pour le vérifier. » |
| Rien ne se ferme | « Cette version de Prospera sait lire toutes les règles et tous les plans comptables ouverts ici. Aucun exercice ne sera fermé. » | « Retour fait. Aucun exercice n'est fermé. » |

⛔ « Aucun exercice » ne s'affiche que sur preuve : les deux manifestes portent leur liste, et la différence d'AC-7 est vide. Une liste absente : on ne sait pas.

**Boutons :** « Revenir à la version d'avant » / « Rester sur cette version ».

**Refus (AC-6)**, avec un seul bouton, « Voir la restauration », jamais « Revenir quand même » :

- `RETOUR_AVEC_PERTE` : « La version en service a transformé vos données : la version d'avant ne saurait plus les lire. Prospera ne revient donc pas en arrière d'ici. Pour revenir quand même, il faut restaurer une sauvegarde faite avant cette mise à jour : tout ce qui a été saisi depuis sera perdu. »
- `RETOUR_TROP_TARD` : « Le délai pour revenir à cette version est passé depuis le 12 janvier 2027. Prospera ne le fait plus d'ici. Pour revenir quand même, il faut restaurer une sauvegarde : tout ce qui a été saisi après elle sera perdu. »
- `RETOUR_D_UN_SEUL_PAS`, avec le nom de la seule version possible : « Prospera ne revient que d'une version à la fois, vers celle juste avant (2027.3). Pour revenir à une version plus ancienne, il faut restaurer une sauvegarde : tout ce qui a été saisi après elle sera perdu. »

**Sans le droit :** « Seul un administrateur de l'installation peut revenir à la version d'avant. »

## Les textes de l'écran et du courrier

Arbitrés par Fable le 2026-12-26, par délégation de l'utilisateur.

**[Prévenez Money Vibes]** : « Prévenez Money Vibes au 22 00 00 00. » quand `SUPPORT_TELEPHONE` est réglé ; sinon « Prévenez Money Vibes, aux coordonnées de votre contrat. »

| Endroit | Texte final |
|---|---|
| Onglet et titre | « Mises à jour » |
| Version en service | « Version en service : 2027.4, depuis le 5 janvier 2027. » |
| Rien à décider | « Aucune décision à prendre. » |
| Proposition, titre | « Revenir à la version d'avant ? » |
| Proposition, introduction | « Money Vibes propose de revenir de la version 2027.4 à la version 2027.3. Rien ne change tant que vous n'avez pas répondu. » |
| Date limite | « Vous pouvez revenir à cette version jusqu'au 12 janvier 2027. Après, il faudra restaurer une sauvegarde. » |
| Ce qui se passera | « Prospera essaie d'abord l'ancienne version dans l'espace d'essai. Si l'essai échoue, rien ne change. S'il réussit, Prospera tente une sauvegarde, puis s'arrête le temps d'installer l'ancienne version, et revient. Si la sauvegarde échoue, le retour se fait quand même et cette page le dit. » |
| Case à cocher | « J'ai lu ce qui sera fermé. » / « J'ai lu que des exercices pourraient être fermés. » |
| Réponse reçue, retour demandé | « C'est noté. Prospera prépare le retour à la version 2027.3. Suivez-le sur cette page. » |
| Réponse reçue, on reste | « C'est noté. Prospera reste en version 2027.4 et ne vous reposera pas la question pour ce retour. » |
| En cours, dans l'essai | « Retour en cours : l'ancienne version est essayée dans l'espace d'essai. Vous pouvez continuer à travailler ; Prospera s'arrêtera ensuite. » |
| En cours, dans le réel | « Retour en cours : Prospera s'arrête le temps d'installer l'ancienne version, puis revient. » |
| En cours, dans le réel, sauvegarde échouée | « La sauvegarde d'avant le retour n'a pas réussi ; le retour continue. Dernière sauvegarde réussie : le 5 janvier 2027 à 1 h 30. Si le retour échoue, ce qui a été saisi depuis pourrait être perdu. » |
| Même cas, date illisible | « La sauvegarde d'avant le retour n'a pas réussi ; le retour continue. Prospera n'arrive pas à dire de quand date la dernière sauvegarde réussie. » |
| Fait | la phrase « Après » du 25/12 |
| Fait, après une sauvegarde échouée | après la phrase « Après » : « La sauvegarde d'avant ce retour n'avait pas réussi. » |
| Échoué dans l'essai | « Le retour n'a pas eu lieu : l'ancienne version n'a pas marché dans l'espace d'essai. Prospera est toujours en version 2027.4, rien n'a changé. [Prévenez Money Vibes] » |
| Échoué dans le réel | « Le retour n'a pas abouti. Ne saisissez rien pour le moment. [Prévenez Money Vibes] » |
| Échoué dans le réel, après une sauvegarde échouée | après ce texte : « La sauvegarde d'avant ce retour n'avait pas réussi. Dernière sauvegarde réussie : le 5 janvier 2027 à 1 h 30. » |
| Retour fait tout seul | « La mise à jour vers la version 2027.4 n'a pas marché le 12 janvier 2027 à 2 h 10. Prospera est revenu tout seul à la version 2027.3. » puis la phrase « Après », puis la phrase `donnees` du courrier |
| Retour fait après une restauration | « La mise à jour vers la version 2027.4 n'a pas marché le 12 janvier 2027 à 2 h 10. Une sauvegarde a été restaurée sur la machine où Prospera est installé, et Prospera est revenu à la version 2027.3. » puis la phrase « Après », puis la phrase `donnees` du courrier, en alerte. ⛔ Ni « tout seul », ni « gardées » |
| Une sauvegarde restaurée après un retour | la phrase du retour, puis : « Une sauvegarde a été restaurée depuis, le 13 janvier 2027. Les données sont celles de la sauvegarde du 11 janvier 2027 à 23 h 40 : ce qui a été saisi entre cette sauvegarde et la restauration est perdu. Prévenez les personnes qui travaillent dans Prospera : il faudra le saisir de nouveau. » à la place de la phrase `donnees`. L'alerte reste jusqu'à ce qu'un administrateur l'ait vue |
| Le courrier n'est pas parti | « Le courrier qui annonce ce retour n'est pas parti. Prévenez vous-même les autres administrateurs de l'installation. » |
| Proposition changée (409) | « Ce retour a changé depuis que vous avez ouvert cette page. Relisez-le avant de répondre. » |
| Mise à jour ou restauration en cours | « Une mise à jour ou une restauration est en cours. Répondez quand elle sera finie. » |
| Autre réponse au même moment (429) | « Une autre réponse est en cours. Réessayez dans un instant. » |
| `DROIT_INVERIFIABLE` | « Prospera n'arrive pas à vérifier que vous avez le droit de répondre. Rien n'a changé. Réessayez dans quelques minutes. » |
| Session trop ancienne | « Votre connexion est trop ancienne pour ce geste. Reconnectez-vous, puis répondez de nouveau. » |
| Compte Money Vibes | « Seul un administrateur de l'installation peut répondre. Money Vibes ne répond pas à sa place. » |
| L'agent ne répond pas | « Prospera n'arrive pas à lire l'état des mises à jour. On ne sait pas s'il y a une décision à prendre. Réessayez dans un instant. » |
| Un réel à restaurer d'abord | « La dernière mise à jour s'est arrêtée en cours de route. Il faut d'abord restaurer une sauvegarde. [Prévenez Money Vibes] » avec « Voir la restauration » |
| `MISE_A_JOUR_FERMEE`, sans contact | « Les mises à jour et les retours sont fermés : cette installation n'a pas eu de contact avec Money Vibes depuis plus de 30 jours. Votre travail de tous les jours n'est pas touché. Le contact se rétablit par internet, ou par un fichier que Money Vibes vous remet. [Prévenez Money Vibes] » Le nombre est le seuil réglé pour l'installation (`miseAJourFermee.jours`), pas les jours écoulés |
| `MISE_A_JOUR_FERMEE`, anomalie au démarrage | « Les mises à jour et les retours sont fermés : Prospera a relevé une anomalie au démarrage de cette installation, et Money Vibes doit la vérifier. Votre travail de tous les jours n'est pas touché. [Prévenez Money Vibes] » |
| `EXECUTANT_ABSENT` | « La partie de Prospera qui installe les versions ne répond pas sur la machine. Le retour attend ; rien n'a changé. Prévenez la personne qui s'occupe de la machine dans votre entreprise, ou Money Vibes. » |
| `MANIFESTE_ABSENT`, sans bouton | « Prospera n'a pas reçu la description de la version 2027.3. Le retour attend ; rien n'a changé. Si ce message est encore là demain, prévenez Money Vibes. » puis « Vous ne pouvez pas répondre pour le moment. Attention : ce retour n'est possible que jusqu'au 12 janvier 2027, même si cet empêchement dure. Après cette date, il faudra restaurer une sauvegarde, et ce qui aura été saisi depuis sera perdu. Prévenez Money Vibes sans attendre. » |
| Sous le bouton, pendant `MISE_A_JOUR_FERMEE` ou `EXECUTANT_ABSENT` | après le texte de l'empêchement : « Vous pouvez répondre maintenant : votre réponse sera gardée. Le retour commencera quand l'empêchement sera levé, s'il l'est avant le 12 janvier 2027. Prospera s'arrêtera alors le temps du retour, peut-être pendant vos heures de travail. Si l'empêchement dure au-delà de cette date, le retour n'aura pas lieu : il faudra restaurer une sauvegarde, et ce qui aura été saisi depuis sera perdu. Prévenez Money Vibes sans attendre. » |
| Réponse gardée | « Réponse gardée : revenir à la version 2027.3. Demandé le 8 janvier 2027 par Afi Mensah. Le retour commencera quand l'empêchement sera levé, s'il l'est avant le 12 janvier 2027. Prospera s'arrêtera alors le temps du retour, peut-être pendant vos heures de travail. » Dessous, le texte de l'empêchement et le bouton « Finalement, rester sur cette version », pour tout administrateur de l'installation |
| Annuler, avant de confirmer | « Le retour demandé le 8 janvier 2027 sera annulé. Prospera restera en version 2027.4 et ne reposera pas la question pour ce retour. » |
| Annuler, après | « C'est noté. Le retour demandé est annulé ; Prospera reste en version 2027.4. » |
| Tombée, `DELAI_PASSE` | « Le retour demandé le 8 janvier 2027 n'a pas eu lieu : il n'a pas pu commencer avant le 12 janvier 2027, date limite de ce retour. Prospera est toujours en version 2027.4, rien n'a changé. Pour revenir quand même, il faut restaurer une sauvegarde. Prévenez Money Vibes. » avec « Voir la restauration » |
| Tombée, `PROPOSITION_CHANGEE` | « Le retour demandé le 8 janvier 2027 n'a pas eu lieu : ce que ce retour fermerait a changé depuis la réponse. Prospera est toujours en version 2027.4, rien n'a changé. Relisez la proposition ci-dessous et répondez de nouveau. » |
| Tombée, `RESTAURATION` | « Le retour demandé le 8 janvier 2027 n'a pas eu lieu : une sauvegarde a été restaurée depuis. S'il reste un retour à décider, il est proposé ci-dessous. » |
| Tombée, `REMPLACEE` | « Le retour demandé le 8 janvier 2027 par Afi Mensah a été annulé le 9 janvier 2027 par Kossi Adjo, qui a choisi de rester en version 2027.4. » Sans alerte ni bouton |

Les trois premières causes s'affichent en alerte jusqu'à ce qu'un administrateur les ait vues. Sans nom lisible chez auth, la phrase ne nomme personne ; un nom tapé sur la machine se met entre guillemets.

La case à cocher n'existe que si des versions se ferment, ou si on ne sait pas. Tant que l'agent ne répond pas, « Aucune décision à prendre » ne s'affiche jamais.

**« Voir la restauration »** ouvre un panneau, sans action :

> **Restaurer une sauvegarde**
> Prospera ne restaure pas depuis cet écran. La restauration se fait sur la machine où Prospera est installé, par la
> personne qui s'en occupe dans votre entreprise, ou par Money Vibes si vous le demandez.
> Sauvegarde qui serait reprise : celle du 5 janvier 2027 à 1 h 30. Tout ce qui a été saisi après elle sera perdu.
> Avant de la demander : prévenez les personnes qui travaillent dans Prospera, et faites la liste de ce qui a été
> saisi depuis cette date. Il faudra le saisir de nouveau.

Date illisible : « Prospera n'arrive pas à dire quelle sauvegarde serait reprise. La personne qui s'occupe de
la machine le verra. »

**Le secours sur la machine** :

> Retour de 2027.4+0 à 2027.3+2, sans l'écran.
> (l'avertissement déjà arbitré, le même qu'à l'écran)
> Le nom donné avec --par sera écrit au journal et dans le courrier aux administrateurs.
> Pour confirmer, relancez avec : --par "<votre nom>" --confirmer 7f3a-91c2

« L'état a changé : relisez l'avertissement, le code de confirmation est neuf. »

Pendant `MISE_A_JOUR_FERMEE`, la commande montre aussi le texte de l'empêchement et « Vous pouvez répondre maintenant… », les mêmes qu'à l'écran. L'exécutant ne se voit pas de cette commande : s'il manque, la réponse se garde sans que la commande l'ait dit.

**Le courrier `retour-de-version`** : e-mail seulement, `fr` et `en`, un envoi par administrateur actif de l'installation, par le catalogue seul (`POST /api/v1/service/envois`). Clé d'idempotence : `retour-de-version:<id du retour>:<identifiant de la personne>`. Ni lien, ni code. D écrit le modèle ; les valeurs de `circonstance`, `fermetures` et `donnees`, en français et en anglais, sont dans le catalogue.

**Variables** : toutes des textes, obligatoires, mis en forme par le catalogue.

| Nom | Exemple | Longueur au plus |
|---|---|---|
| `versionQuittee` | `2027.4` | 32 |
| `versionRevenue` | `2027.3` | 32 |
| `dateRetour` | `12 janvier 2027 à 2 h 10` | 40 |
| `circonstance` | une des quatre phrases ci-dessous | 300 |
| `fermetures` | une des trois phrases ci-dessous | 600 |
| `donnees` | une des deux phrases ci-dessous | 300 |

**Objet (fr)** : « Prospera est revenu à la version {{versionRevenue}} »

**Corps (fr)** :
> Bonjour,
>
> Prospera est revenu de la version {{versionQuittee}} à la version {{versionRevenue}} le {{dateRetour}}. {{circonstance}}
>
> {{fermetures}}
>
> {{donnees}}
>
> Pour en savoir plus, ouvrez Prospera : Administration, puis Mises à jour. Ce message ne contient aucun lien.

**Objet (en)** : « Prospera went back to version {{versionRevenue}} »

**Corps (en)** :
> Hello,
>
> Prospera went back from version {{versionQuittee}} to version {{versionRevenue}} on {{dateRetour}}. {{circonstance}}
>
> {{fermetures}}
>
> {{donnees}}
>
> To learn more, open Prospera: Administration, then Updates. This message contains no link.

**Valeurs de `circonstance`** (choisies par le catalogue) :
- demandé à l'écran, nom lu : « Afi Mensah, administrateur de l'installation, l'a demandé. »
- demandé à l'écran, nom illisible : « Un administrateur de l'installation l'a demandé. »
- lancé sur la machine : « Il a été lancé sur la machine où Prospera est installé, par une personne qui a donné le
  nom « K. Adjo ». »
- automatique : « La mise à jour n'a pas marché ; Prospera est revenu tout seul à la version d'avant. »
- après une restauration : « La mise à jour n'a pas marché. Une sauvegarde a été restaurée sur la machine où Prospera est installé, et Prospera est revenu à la version d'avant. »
- courrier neutre (AC-29) : « Ce courrier ne peut pas dire pourquoi : Prospera n'a pas pu le lire. »

**Valeurs de `fermetures`** :
- des versions se ferment : « Fermés tant qu'une version qui sait le lire n'est pas installée, sans saisie, calcul ni
  dépôt : les exercices commencés avec le plan comptable 2027.1, s'il y en a. Prévenez les personnes qui s'en servent,
  surtout si un dépôt est proche. » Des règles fiscales : « Fermées tant qu'une version qui sait les lire… : les
  déclarations préparées avec les règles fiscales 2027.1, s'il y en a. » Les deux : reliés par « et », dans la même phrase.
- la liste dépasse la place : les premières versions, puis « et une autre version » ou « et 3 autres versions », et « La
  liste entière est dans Prospera : Administration, puis Mises à jour. » avant « Prévenez les personnes… ». Chaque famille
  fermée garde au moins une version nommée ; une seule de reste se nomme si elle tient. L'écran montre toujours tout.
- on ne sait pas : « Prospera ne sait pas si des exercices sont fermés : ouvrez ceux en cours pour le vérifier. »
- rien ne se ferme, sur preuve seulement : « Aucun exercice n'est fermé. »

**Valeurs de `donnees`** :
- retour demandé (écran ou machine) : « Les données sont gardées. »
- retour automatique, tant que B n'a pas prouvé qu'aucune saisie ne peut manquer : « Les données d'avant la mise à
  jour sont gardées. Si une saisie récente manque, prévenez Money Vibes. » Si B le prouve : la première phrase.
- après une restauration : « Les données sont celles de la sauvegarde du 11 janvier 2027 à 23 h 40 (heure de Lomé) : ce qui a été saisi après elle est perdu. Prévenez les personnes qui travaillent dans Prospera : il faudra le saisir de nouveau. »
- sauvegarde restaurée après le retour, avant l'envoi de son courrier : la phrase de l'écran, « Une sauvegarde a été restaurée depuis, le 13 janvier 2027. … »
- courrier neutre : « Prospera ne sait pas dire ici si des saisies ont été perdues. Vérifiez vos dernières saisies ; s'il en manque, prévenez Money Vibes. » ; `fermetures` y dit « Prospera ne sait pas si des exercices sont fermés… »

Toute heure écrite dans un courrier dit « (heure de Lomé) » : le catalogue ne connaît pas le pays de l'installation, et le Bénin et le Niger ont une heure de plus.

**En anglais**, traduit par D (`notification-service`, 5a215c2). D ne contrôle pas les longueurs : le catalogue les tient, surtout le nom tapé sur la machine et la liste des plans.

- `circonstance` : « Afi Mensah, administrator of the installation, requested it. » ; « An administrator of the installation requested it. » ; « It was started on the machine where Prospera is installed, by a person who gave the name “K. Adjo”. » ; « The update did not work; Prospera went back to the previous version on its own. » ; « The update did not work. A backup was restored on the machine where Prospera is installed, and Prospera went back to the previous version. » ; « This message cannot say why: Prospera could not read the reason. »
- `fermetures` : « Closed until a version that can read it is installed, with no entry, calculation or filing: fiscal years started with chart of accounts 2027.1, if any. Tell the people who use them, especially if a filing is due soon. » ; « returns prepared with tax rules 2027.1 » ; « and 1 more version », « and 3 more versions », « The full list is in Prospera: Administration, then Updates. » ; « Prospera does not know whether any fiscal years are closed: open the ones in progress to check. » ; « No fiscal year is closed. »
- `donnees` : « The data is kept. » ; « The data from before the update is kept. If a recent entry is missing, tell Money Vibes. » ; « The data is that of the backup of 11 January 2027 at 23:40: anything entered after it is lost. Tell the people who work in Prospera: it will have to be entered again. » ; « A backup has been restored since, on 13 January 2027. The data is that of the backup of 11 January 2027 at 23:40: anything entered between that backup and the restoration is lost. Tell the people who work in Prospera: it will have to be entered again. » ; « Prospera cannot tell here whether any entries were lost. Check your latest entries; if any are missing, contact Money Vibes. »

**Le courrier `retour-non-fait`** : mêmes règles d'envoi et mêmes destinataires, pour `DELAI_PASSE` et `PROPOSITION_CHANGEE` seulement. Clé d'idempotence : `retour-non-fait:<id de la réponse>:<identifiant de la personne>`. D écrit le modèle (cc0788a).

Variables, toutes obligatoires, avec leur longueur au plus : `versionVisee` 32, `versionEnService` 32, `dateDemande` 40, `raison` 300, `suite` 300. Le catalogue les tient : un texte trop long se coupe en fin de mot (« … »), le courrier part, et la réponse est de toute façon tombée et affichée.

**Objet** : « Le retour à la version {{versionVisee}} n'a pas eu lieu » / « The return to version {{versionVisee}} did not take place »

**Corps (fr)** :
> Bonjour,
>
> Le retour à la version {{versionVisee}}, demandé le {{dateDemande}}, n'a pas eu lieu. {{raison}}
>
> Prospera est toujours en version {{versionEnService}} ; rien n'a changé. {{suite}}
>
> Pour en savoir plus, ouvrez Prospera : Administration, puis Mises à jour. Ce message ne contient aucun lien.

**Corps (en)** :
> Hello,
>
> The return to version {{versionVisee}}, requested on {{dateDemande}}, did not take place. {{raison}}
>
> Prospera is still on version {{versionEnService}}; nothing has changed. {{suite}}
>
> To learn more, open Prospera: Administration, then Updates. This message contains no link.

| Cause | `raison` | `suite` |
|---|---|---|
| `DELAI_PASSE` | « Il n'a pas pu commencer avant le 12 janvier 2027, date limite de ce retour. » / « It could not start before 12 January 2027, the deadline for this return. » | « Pour revenir quand même, il faut restaurer une sauvegarde : prévenez Money Vibes. » / « To go back anyway, a backup must be restored: contact Money Vibes. » |
| `PROPOSITION_CHANGEE` | « Ce que ce retour fermerait a changé depuis la réponse. » / « What this return would close has changed since the answer was given. » | « Relisez la proposition dans Prospera et répondez de nouveau. » / « Read the proposal again in Prospera and answer once more. » |

## Qui peut répondre

Arbitré par Fable le 2026-12-25, par délégation de l'utilisateur : **les administrateurs de l'instance seuls**, le premier (1379) et ceux qu'il nomme. Jamais un comptable, un collaborateur, ni un associé par son seul rôle de cabinet. Money Vibes ne répond pas à leur place par l'écran ; le secours sur la machine (AC-2) reste pour une intervention.

Ils portent le rôle système **« Administrateur de l'installation »**, posé par STORY-1379 à la naissance de l'instance, sur site seulement, avec ses gardes et ses textes. Aujourd'hui aucun rôle ne porte `instance:mise-a-jour:revenir` (vérifié sur auth d163ab4) : sans 1379, l'écran serait fermé à tous.

## L'avis à l'administrateur

| Question | Proposition |
|---|---|
| Qui l'envoie | Le catalogue de l'espace **réel**. L'agent ne peut écrire à personne ; le catalogue connaît les versions octroyées et celles qui sont dépréciées |
| Par où | `notification-service`, par la route directe qui sert déjà aux avis d'essai (`EnvoiDAvis`), avec un modèle système neuf, `retour-de-version` |
| À qui | Les porteurs du rôle « Administrateur de l'installation », lus chez auth au moment de l'envoi |
| Ce qui le déclenche | L'agent dit à chaque espace qu'un retour a eu lieu, et lequel. Un retour automatique dans le réel se fait **avant** l'annonce de la version ratée : l'annonce de 1391 ne change pas, le catalogue ne le verrait donc pas. Un champ de plus, facultatif (accepté par B), dans `instance.version.en-service@1` : `dernierRetour { id, de, vers, automatique, le }` |
| Le message n'est pas signé | Seul l'espace réel envoie l'avis. Il ne reprend du message que `de` et `vers`, contrôlés par motif |
| Une seule fois | Clé d'idempotence : l'identifiant du retour. Gardé en base avec l'issue. Trois avis au plus par jour ; au-delà, l'écran et la supervision seulement |
| L'envoi échoue | Le retour n'est jamais bloqué ni défait. L'envoi se rejoue ; après un jour d'essais (288 tours, service en marche), l'issue est `NON_ENVOYE`, l'écran de l'Administration montre l'avis à la prochaine connexion, et la supervision le dit à la centrale. Jamais d'adresse dans un journal |
| Courrier non configuré | Même chose, tout de suite : l'écran et la supervision |

## Où en est le code

Déjà écrit pour 1391, dans une PR à part : la comparaison des deux manifestes, les versions nommées dans `RETOUR_PROPOSE`, et l'avis au journal de l'agent et dans `GET /promotion`. Cette story les emploie, et ajoute la réponse, l'écran et l'envoi.

⚠ La comparaison écrite pour 1391 n'est pas limitée aux codes du droit : l'agent ne les connaît pas. Elle peut nommer un code que ce client n'a pas ; l'écran, servi par le catalogue, applique la limite d'AC-7.

**Part avec l'écran** (`prospera-app`, maquette d'abord) : l'issue du courrier `retour-non-fait`. `GET /api/v1/mises-a-jour/retour` ne donne à ce jour que celle du dernier retour FAIT ; l'écran doit aussi pouvoir dire « le courrier n'est pas parti, prévenez-les » pour une réponse tombée.

## Le chemin d'une réponse

Écran → catalogue du réel → `POST /commandes` de l'exécuteur (`agent-instance`), port 3404, à la seule adresse `heure-reel`. **L'exécuteur juge tout, puis range** ; le catalogue a jugé avant lui, mais l'exécuteur ne s'y fie pas. `prospera-plateforme` ne porte que les contrats et le gabarit. `GET /retour`, au même endroit, rend la proposition, la décision et l'issue.

Le bus a été écarté : le jeton d'un administrateur y serait lisible par tout service de l'espace. AD-37 et AD-17 sont amendés dans la spine. `instance.commande.deposee` et `instance.commande.executee` sont retirés. Cherché le 2026-12-26 dans les 40 dépôts de l'organisation (branche par défaut, recette, gabarits et infrastructure compris), dans les têtes de la seconde chaîne d'installation et dans les compose de la racine : **aucun producteur, aucun consommateur, aucun topic créé d'avance**. Le manifeste du catalogue les déclare (`src/module.manifest.ts`, repris dans `copies.json`) : cette story les en ôte, sa version monte, et ses copies suivent. `prospera-plateforme` cite `instance.commande.deposee` dans trois descriptions de schémas (support, consentements, exports), corrigées ici.

**Une réponse gardée.** `GET /retour` porte la réponse, sa date limite (`decision.jusqua`, telle qu'on l'a montrée, dite même une fois passée), la cause de sa chute (`suivi.cause`) et, pour un « rester » qui annule, la réponse annulée avec sa personne et sa date (`decision.remplace`). L'agent ne connaît que des identifiants : le catalogue lit les noms chez auth. Quand une réponse tombe sous `DELAI_PASSE` ou `PROPOSITION_CHANGEE`, un second champ facultatif de `instance.version.en-service@1`, `retourNonFait { id, cause, le }`, réveille le courrier ; ce qu'il dit se relit à `GET /retour`.

**La sauvegarde** d'un retour se prend après l'essai, et la bascule la suit aussitôt : ce qui est saisi pendant l'essai est dans la sauvegarde et dans la base. Un retour, demandé ou automatique, relance l'ancienne version et ne restaure rien.

**Ce que les sauvegardes ne couvraient pas.** Après toute mise à jour réussie, `AVEC_PERTE` ou non, l'agent n'avait plus aucun jeu à restaurer jusqu'à la sauvegarde suivante, et une décision du DSI suffisait à remettre d'anciennes données sous la version neuve. B a tranché le 2026-12-26 : AC-19 à AC-22 ici ; la restauration qui repose aussi la version d'avant est **STORY-1421**, avant la première version `AVEC_PERTE` ; la preuve réelle qu'une version `SANS_PERTE` l'est, monter puis revenir et relire, est **STORY-1420**, avant la première version qui suit la 1.0. Jusque-là, `SANS_PERTE` n'est que déclaré, et tout retour repose dessus.

**Les applications restent arrêtées sur des données à moitié restaurées** (B, 2026-12-26 ; **change D-1197-4** de STORY-1197, « toujours `docker start` »). Rien du réel ne se sauvegarde pendant ce temps (AC-30), et la restauration suivante vide tout : un client qui continuerait à saisir perdrait ce travail sans le savoir. La condition est la marque `restaurationEntamee` seule, posée juste avant le premier geste qui vide. Une migration arrêtée, dont la restauration échoue sans rien vider, redevient comme avant.

⚠ **L'alerte ne sort pas encore de la machine.** Constaté en lisant le code le 2026-12-26 : `RESTAURATION_EN_ECHEC` et `RESTAURER_D_ABORD` s'écrivent au journal de l'agent et dans `resultat-<id>.json`, que seule lit la personne qui a lancé la commande. Le contact part une fois par jour et ne porte que « services dégradés » : la console passe à l'orange, sans alerte ni courrier. Le chemin, lui, ne dépend d'aucune application du client (contact, puis centrale, puis `notification-service` de Money Vibes). ⛔ Avant de livrer l'agent 0.22.0 : un champ au contact, une alerte de la centrale avec un courrier au DSI et à Money Vibes, et un contact qui part tout de suite.

**La nature du plan reste `MISE_A_JOUR`**, avec un champ `retour` de plus (la réponse, la voie, l'issue de la sauvegarde). La nature part au contact dans une liste fermée : une valeur neuve ferait refuser tout le contact par une centrale qui n'est pas encore à jour, donc la licence et la supervision avec lui.

Après un retour lancé sur la machine, la centrale vise encore la version quittée. L'agent ne la réinstalle pas seul : elle reste écartée jusqu'à une autre version visée, ou `agent-montage reprendre`.

**L'ordre de mise à jour : la centrale, puis l'agent, puis la partie A.** `centrale-service` recopie `contrats-agent-v1.23` avant que l'agent n'envoie `miseAJour.retour` : une centrale plus ancienne refuse tout le contact, licence comprise, et l'agent n'a aucun moyen de savoir d'avance ce qu'elle connaît. **À vérifier avant de publier l'agent 0.22.0 : la centrale DÉPLOYÉE a v1.23.** À la fusion, elle recopie aussi `commande-support.schema.json` et `commande-export.schema.json`, dont une description a changé. L'agent passe avant le catalogue : un agent plus ancien refuserait tout l'accusé qui porte `avisDeRetour`, alors qu'un catalogue plus ancien oublie `dernierRetour` et `retourNonFait` sans rien refuser.

**Si l'ordre est manqué quand même**, le contact ne se perd pas (B, 2026-12-26). Sur `400 CONTACT_INVALIDE` seulement, et si le corps portait `miseAJour.retour`, l'agent le renvoie une fois sans ce champ, avec la même clé d'idempotence. `retour` est un état redit à chaque contact : l'omettre ne perd rien ; ⛔ la règle ne s'étend pas à un champ qui porte un fait dit une seule fois. L'agent écrit `CENTRALE_EN_RETARD` à son journal et le dit à `GET /etat` (`centraleEnRetard`), puis réessaie avec `retour` une fois par jour et au démarrage. De son côté, la centrale journalise chaque contact hors contrat (`contact-refuse`) : l'instance du certificat, le chemin des champs en faute, la règle manquée ; ⛔ jamais une valeur, ni le nom d'un champ inconnu.

⚠ **1399 est dans la toute première version livrée à un client.** Après un retour, c'est le catalogue de la version d'AVANT qui tourne, donc lui qui envoie le courrier et sert l'écran. Une version livrée sans 1399 ne préviendrait personne le jour où l'on y revient.

## Reste ouvert

1. **À l'utilisateur, le jour où un client sur site existe** : qui, chez Money Vibes, est prévenu d'un retour ; sous quel délai la mise à jour suivante est due ; qui intervient sur la machine du client quand l'écran ne répond plus (AC-2), et à quel prix ; la procédure écrite pour remplacer un administrateur quand plus personne ne peut le nommer (qui la reçoit, délai, prix).
2. **À un juriste** : l'engagement envers le client si un retour ferme des exercices et qu'un dépôt est manqué (ces textes ne promettent rien) ; la preuve à exiger d'un nouveau représentant légal avant d'émettre un ordre qui donne tout pouvoir sur l'installation, et la forme de l'avenant.
