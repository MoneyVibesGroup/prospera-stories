# STORY-1399 : sur site, répondre à un retour en arrière proposé

Status: proposed. Fiche écrite le 2026-12-25 par A en relais, à relire par B avant le code. Rien n'est joué.

**Complexité :** forte (quatre dépôts, un écran)

**Épic :** EPIC-151. **Dépôts :** `agent-instance`, `prospera-plateforme` (contrats), `platform-catalog-service`, le front de l'Administration.
**Dépend de :** 1391, 1398, 1379. **Avant :** le premier client installé sur site (`arbitrage-1391.md`). La limite technique est la première **mise à jour** livrée ; si la story glissait après la première installation, repasser par Fable.
**Ancrage :** AD-11, AD-22, AD-37, FR-17, FR-18, FR-35.

---

## Pourquoi

Quand la version visée est plus ancienne que celle en service, l'agent dit `RETOUR_PROPOSE` et attend. **Personne ne peut répondre** : ni route, ni commande, ni écran. Les retours automatiques, après une mise à jour ratée, marchent déjà, mais personne n'en est averti.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | **La voie principale est l'écran** (AD-37) : `POST /api/instance/v1/commandes` de la partie A, droit `instance:mise-a-jour:revenir` (à donner à un rôle, voir « Qui peut répondre »), commande idempotente qui porte le jeton. L'agent revérifie ce jeton (signature, durée, droit), comme pour le support (1198) | essais : jeton faux, expiré, sans droit, administrateur nommé ; commande rejouée |
| AC-2 | **Le secours est sur la machine** : `agent-montage revenir --version <version>+<niveau>`, sur le modèle de `agent-montage reprendre` (demande marquée par la clé des sauvegardes, une seule fois). Il montre le même avertissement et exige la même confirmation. Il sert quand l'écran ne répond plus | essais |
| AC-3 | **La réponse vaut pour un couple exact** : version en service, version visée. Si l'une change, elle tombe et l'agent repropose | essai |
| AC-4 | **« Rester sur cette version »** se garde au journal, se dit à la centrale, et ne se redemande pas pour le même couple | essai |
| AC-5 | ⛔ **Rien n'est contourné** : `RESTAURER_D_ABORD`, l'état de confiance et le verrou de composition passent d'abord. Une sauvegarde est forcée avant le retour ; si elle échoue, le retour attend | un essai par cas |
| AC-6 | ⛔ **Un « oui » ne suffit pas** pour une version `AVEC_PERTE`, ni après `retourArriereJusquau` : refus `RETOUR_AVEC_PERTE` ou `RETOUR_TROP_TARD`, et renvoi à la restauration | essais |
| AC-7 | **L'avertissement compare** ce que la version visée sait servir (son manifeste signé) aux versions **octroyées** dans l'espace : code et version nommés, aucune oubliée, jamais un nombre deviné | essai |
| AC-8 | ⛔ Liste absente d'un manifeste : l'écran dit qu'on ne sait pas. Jamais « rien ne ferme » | essai |
| AC-9 | **Essai d'abord, réel ensuite**, par le même plan qu'une mise à jour. À `PROMUE`, 1391 ramène les droits toute seule. Un échec dans l'essai laisse le réel intact | essai du plan |
| AC-10 | **L'avis à l'administrateur part après tout retour**, demandé ou automatique, une fois par retour, même si le catalogue redémarre | essais : retour automatique, catalogue relancé |
| AC-11 | L'écran marche au clavier et à 360 pixels ; le bouton du retour n'a jamais le focus à l'ouverture | captures à 1280 et 360 |

## Les textes

Arbitré par Fable le 2026-12-25, par délégation de l'utilisateur. Ils remplacent les phrases correspondantes de l'arbitrage de 1391.

« S'il y en a » reste dans chaque texte : l'agent connaît les versions, pas les exercices.

| Cas | Avant le retour | Après |
|---|---|---|
| Des versions se ferment | « Cette version de Prospera ne sait pas lire le plan comptable 2027.1. Les exercices commencés avec lui, s'il y en a, seront fermés jusqu'à la prochaine mise à jour : ni saisie, ni calcul, ni dépôt. Les données sont gardées. Prévenez les personnes qui s'en servent avant de continuer, surtout si un dépôt est proche. » | « Retour fait. Fermés jusqu'à la mise à jour : les exercices commencés avec le plan comptable 2027.1, s'il y en a. » |
| L'ancienne version ne connaît que des règles retirées | « Cette version de Prospera ne connaît que des règles fiscales retirées depuis. Les déclarations de cette année, s'il y en a, seront fermées jusqu'à la prochaine mise à jour. » | comme ci-dessus, la version nommée |
| On ne sait pas | « Prospera ne sait pas si cette version sait lire toutes les règles et tous les plans comptables utilisés ici. Des exercices pourraient être fermés jusqu'à la prochaine mise à jour : ni saisie, ni calcul, ni dépôt. Les données sont gardées. Prévenez les personnes qui s'en servent avant de continuer, surtout si un dépôt est proche. » | « Retour fait. Prospera ne sait pas si des exercices sont fermés : ouvrez ceux en cours pour le vérifier. » |
| Rien ne se ferme | « Cette version de Prospera sait lire toutes les règles et tous les plans comptables ouverts ici. Aucun exercice ne sera fermé. » | « Retour fait. Aucun exercice n'est fermé. » |

⛔ « Aucun exercice » ne s'affiche que sur preuve : les deux manifestes portent leur liste, et toutes les versions octroyées y sont.

**Boutons :** « Revenir à la version d'avant » / « Rester sur cette version ».

**Refus (AC-6)**, avec un seul bouton, « Voir la restauration », jamais « Revenir quand même » :

- `RETOUR_AVEC_PERTE` : « Revenir à cette version ferait perdre des données saisies depuis. Prospera ne le fait pas d'ici. Pour revenir quand même, il faut restaurer une sauvegarde : tout ce qui a été saisi après elle sera perdu. »
- `RETOUR_TROP_TARD` : « Le délai pour revenir à cette version est passé depuis le 12 janvier 2027. Prospera ne le fait plus d'ici. Pour revenir quand même, il faut restaurer une sauvegarde : tout ce qui a été saisi après elle sera perdu. »

**Sans le droit :** « Seul un administrateur de l'installation peut revenir à la version d'avant. »

## Qui peut répondre

Arbitré par Fable le 2026-12-25, par délégation de l'utilisateur : **les administrateurs de l'instance seuls**, le premier (1379) et ceux qu'il nomme. Jamais un comptable, un collaborateur, ni un associé par son seul rôle de cabinet. Money Vibes ne répond pas à leur place par l'écran ; le secours sur la machine (AC-2) reste pour une intervention.

⚠ `instance:mise-a-jour:revenir` existe dans l'enum d'auth (STORY-938), mais **aucun rôle ne le porte** (vérifié sur d163ab4). Tant qu'un rôle ne le donne pas, l'écran est fermé à tous et l'avis n'a que son repli.

## L'avis à l'administrateur

| Question | Proposition |
|---|---|
| Qui l'envoie | Le catalogue de l'espace **réel**. L'agent ne peut écrire à personne ; le catalogue connaît les versions octroyées et celles qui sont dépréciées |
| Par où | `notification-service`, par la route directe qui sert déjà aux avis d'essai (`EnvoiDAvis`), avec un modèle système neuf, `retour-de-version` |
| À qui | Les membres qui portent `instance:mise-a-jour:revenir` dans l'organisation de l'instance, lus chez auth au moment de l'envoi ; à défaut, le premier administrateur (1379) |
| Ce qui le déclenche | L'agent dit à chaque espace qu'un retour a eu lieu, et lequel. Un retour automatique dans le réel se fait **avant** l'annonce de la version ratée : l'annonce de 1391 ne change pas, le catalogue ne le verrait donc pas. Il faut un champ de plus, facultatif, dans `instance.version.en-service@1` : `dernierRetour { id, de, vers, automatique, le }` |
| Une seule fois | Clé d'idempotence : l'identifiant du retour. Gardé en base avec l'issue |
| L'envoi échoue | Le retour n'est jamais bloqué ni défait. L'envoi se rejoue ; après 24 heures, l'issue est `NON_ENVOYE`, l'écran de l'Administration montre l'avis à la prochaine connexion, et la supervision le dit à la centrale. Jamais d'adresse dans un journal |
| Courrier non configuré | Même chose, tout de suite : l'écran et la supervision |

## Où en est le code

Déjà écrit pour 1391, dans une PR à part : la comparaison des deux manifestes, les versions nommées dans `RETOUR_PROPOSE`, et l'avis au journal de l'agent et dans `GET /promotion`. Cette story les emploie, et ajoute la réponse, l'écran et l'envoi.

⚠ L'agent compare ce que **la version en service** sait servir ; il ne voit pas ce qui est octroyé (AC-7). Le catalogue connaît les versions **octroyées**, pas les exercices. L'avertissement nommera donc les versions octroyées que la version visée ne sait pas servir : il peut nommer une version qu'aucun exercice n'emploie, jamais en oublier une octroyée.

## À trancher

1. **B** : le champ `dernierRetour` dans `instance.version.en-service@1` (proposé), ou un message à part.
2. **B** : quel rôle d'auth donne `instance:mise-a-jour:revenir` au premier administrateur et à ceux qu'il nomme, et dans quelle story (question posée le 2026-12-25).
3. **À l'utilisateur, le jour où un client sur site existe** : qui, chez Money Vibes, est prévenu d'un retour ; sous quel délai la mise à jour suivante est due ; qui intervient sur la machine du client quand l'écran ne répond plus (AC-2), et à quel prix.
4. **À un juriste** : l'engagement envers le client si un retour ferme des exercices et qu'un dépôt est manqué. Ces textes ne promettent rien.
