# STORY-1358 : Annuler une relecture du modèle de lettre de mission notée par erreur, avec trace

Status: approuvée par B le 31/12/2026, code en cours

**Épic :** AP-EPIC-005 (suite d'AP-52). **Points :** 3 (proposition). **Exigée avant la 1.0** (arbitrage AP-50, f).
**Dépôts :** `prospera-cabinet-service` (B relit), `prospera-admin-panel-service` (B relit), `frontend-admin-panel` (A).
**Modèle :** STORY-1356, la même mécanique pour les banques. Ce qui n'est pas dit ici est comme dans STORY-1356.
**Pourquoi :** une relecture notée par erreur fait dire au cabinet, sous ses lettres en brouillon, « relu par un professionnel le … ». C'est faux, et aucune route ne la retire.

## Règle
- **R1.** Une version a au plus une relecture en cours : l'index unique `{version}` de `modele_lettre_relectures` ne change pas. Il n'y a pas de « banque » : la version suffit, avec l'instant de la saisie.
- **R2.** Une seule transaction : retirer la relecture `{version, le = saisieLe}` que l'opérateur a vue, puis la copier entière dans `modele_lettre_relectures_annulees` (collection neuve, index unique `{version, le}`) avec `motif`, `annuleePar`, `annuleeLe`. Le service ne modifie ni n'efface jamais une ligne de cette collection.
- **R3.** La version redevient « à relire » et peut être relue. Les autres versions ne bougent pas.
- **R4.** Le 409 vient du retrait lui-même (rien n'a été retiré). Une lecture faite après choisit seulement le code.
- **R5.** Vaut pour toute version publiée : en vigueur, programmée, remplacée (des cabinets gardent une copie qui cite une ancienne version), et pour la 2026.1, qui est dans le code et pas en base.
- **R6.** Les relectures se lisent d'abord, les annulées ensuite ; une relecture présente dans les deux est annulée.

## Ce que lit le cabinet après une annulation
La relecture n'est copiée nulle part chez le cabinet : elle se lit à chaque affichage. Rien n'est donc à réécrire.

| Chez le cabinet | Après l'annulation |
| --- | --- |
| **Nouvelle lettre** | Elle part de la version en vigueur, dont le texte ne change pas. La mention dit de nouveau : « Ce texte a été préparé par Prospera, sans modèle de l'Ordre. Relisez-le et adaptez-le avant de l'envoyer. » |
| **Brouillon déjà commencé** | Ses clauses, ses adaptations et son numéro de version ne bougent pas. À la lecture suivante, la même mention revient, sous la lettre et dans la confirmation d'envoi. `modeleAChange` ne passe pas à vrai : le texte n'a pas changé. |
| **Brouillon d'un cabinet qui a sa propre copie** | C'est la version que sa copie cite qui compte. Annuler la relecture d'une autre version ne lui change rien. |
| **Lettre envoyée** | Rien. Elle ne porte aucune mention, ni avant ni après ; son texte et son PDF sont figés. |
| **Lettre signée, avenant signé** | Rien, jamais. |
| **PDF** | Rien : la mention n'y a jamais été. |

**De quoi retrouver les cabinets qui ont lu une mention fausse :** `modele_lettre_relectures_annulees` garde `le` et `annuleeLe`, et une lettre envoyée garde sa version (`lettre.versionModeleDeBase`) et sa date d'envoi (`lettre.figeeLe`), même signée. L'avis qui s'en servira est une **story à part, juste après celle-ci** : rien n'en est écrit ici.

Le cabinet ne lit ni le motif, ni l'auteur, ni qu'une relecture a été annulée. Une page déjà ouverte garde l'ancienne mention jusqu'à sa prochaine lecture.

## Contrat
`POST /api/v1/admin/referentiels/modele-lettre-mission/versions/{version}/relecture/annulation`
```json
{ "saisieLe": "2027-01-12T09:31:04.512Z", "motif": "Notée sur la mauvaise version" }
```
`saisieLe` : la valeur lue dans `relecture`, telle quelle. **201** : la version entière, comme `POST …/relecture`, avec `aRelire: true` et `relecture: null`. Partout où une version est rendue à la console, un champ s'ajoute (vide par défaut, la plus récemment annulée d'abord) :
```json
"relecturesAnnulees": [{ "par", "date", "origine", "saisiePar", "saisieLe", "motif", "annuleePar", "annuleeLe" }]
```

| Refus, dans l'ordre | Cas | Phrase à l'écran |
| --- | --- | --- |
| 403 `DROIT_INSUFFISANT` | sans le droit | `refus.interdit` (AP-52) |
| 404 `LETTRE_VERSION_INTROUVABLE` | version inconnue | « Cette version n'existe pas. » |
| tout autre 404 | service sans la route | « Cette relecture n'a pas été retrouvée. La page a été relue. » |
| 422 `LETTRE_VALEUR_HORS_LIMITES`, `details.champ` = `saisieLe` | absent ou illisible, **jamais** pris pour « sans contrôle » | `refus.inconnu` (l'écran ne peut pas le produire) |
| 422 `LETTRE_VALEUR_HORS_LIMITES`, `details.champ` = `motif` | hors de 3 à 500 caractères | « Dites pourquoi vous annulez cette relecture, en 3 à 500 caractères. » |
| 409 `LETTRE_RELECTURE_ABSENTE` (neuf) | plus de relecture en cours, ou jamais notée | « Cette relecture n'est plus en cours : la version est à relire. » |
| 409 `LETTRE_RELECTURE_CHANGEE` (neuf) | annulée, puis notée de nouveau | « Cette relecture a été remplacée par une autre entre-temps. Rien n'a été annulé. » |
| 503, sans réponse | l'écriture a pu passer | `refus.sansReponse` (AP-52) |

`details.champ`, et non `details.chemin` comme au bilan : c'est le nom que ce service emploie déjà pour la relecture.
**Droit :** l'existant, `modele-lettre:publier`, au BFF et au service. Il permet d'annuler la relecture notée par un autre. `catalog:read` seul : l'historique se lit, sans bouton.
**Auteur :** `annuleePar` vient du jeton. Un `annuleePar` ou un `annuleeLe` dans le corps n'est jamais pris en compte.

## BFF
- La route existe déjà pour les exigences des banques. La méthode qui la relaie sert aux **deux** consoles : les exigences et la lettre. **Jamais au référentiel social** ni aux jours fériés, qui n'ont pas de relecture à annuler : `social-tg/…/annulation` reste un 404, sans appel.
- Corps opaque : `saisieLe` absent ou vide part tel quel, et c'est le service qui refuse. Délai dépassé : 503, et un seul appel.
- `noms` porte aussi les auteurs de `relecturesAnnulees` (`saisiePar`, `annuleePar`). `par`, la personne qui a relu, reste un nom tapé.

## Console (`/catalogue/modele-lettre-mission`)
- **Où :** « La piste des gestes », bouton « Annuler cette relecture » sous la relecture en cours de chaque version. Le résultat se lit sur la même ligne, qui prend le focus.
- **Fenêtre :** titre « Annuler la relecture de la version 2026.1 ? ». Texte : « Les cabinets qui emploient cette version ne liront plus « relu par un professionnel ». Ils liront de nouveau que le texte est sans modèle de l'Ordre, à relire et à adapter avant l'envoi. Une lettre déjà envoyée ou signée ne change pas. La relecture reste dans la piste des gestes, marquée annulée. » Rappel : « Relue par {nom} le 12 janvier 2027 · {origine} ». Champ « Pourquoi l'annuler » (exemple : « Notée sur la mauvaise version »), note « Gardé dans la console : le cabinet ne le voit pas. » Boutons « Garder la relecture » et « Annuler cette relecture ».
- **Réussite :** « Relecture annulée : la version 2026.1 est de nouveau à relire. »
- **Fenêtre où l'on note une relecture :** « Vérifiez avant de noter : une relecture notée ne s'annule pas encore. » devient « Une relecture notée par erreur peut être annulée ; elle reste dans la piste des gestes. »
- **Sans réponse, 409, 404, page impossible à relire, service pas à jour :** exactement comme STORY-1356, avec les mêmes composants. « Réessayer » relit d'abord.
- **Code commun :** `RelectureAnnulable` n'exige plus un `code` de relecteur : la lettre n'en a pas. `saisieLe` désigne la relecture ; le `code` ne sert que si la famille nomme ses relecteurs.

## Maquette
Dans celle de la console, `docs/mockups/ap-02-organisations.html` (`#panel-lettre`), même Artifact. À ajouter : le bouton, la fenêtre, la ligne annulée, la phrase changée, un état « relecture annulée », les deux 409. Rien au prototype du cabinet : la mention y existe déjà.

## Critères d'acceptation
- **AC-1** : le retrait et la trace s'écrivent ensemble, ou pas du tout.
- **AC-2** : après annulation, la version peut être relue puis annulée encore ; chaque annulation reste lisible.
- **AC-3** : seule la relecture vue s'annule ; sans elle, sans motif ou sans le droit, rien n'est écrit.
- **AC-4** : un brouillon qui emploie cette version revoit la mention « sans modèle de l'Ordre » ; une lettre envoyée ou signée ne bouge pas.
- **AC-5** : chaque refus se dit en phrase, jamais par un code ; l'écran se lit à 1280 et à 360.
- **AC-6** : le référentiel social n'a pas la route.
- **AC-7** : après une annulation, on peut encore retrouver les lettres parties entre la saisie et l'annulation : les deux instants, la version et la date d'envoi de chaque lettre sont gardés.

## Tests attendus
- **Cabinet :** chaque refus ; les trois statuts de version et la 2026.1 ; annuler, relire, annuler ; `GET …/lettre/clauses` d'un brouillon avant et après, et d'une lettre envoyée ; après l'envoi puis la signature, la lettre garde sa version et sa date d'envoi, et la trace garde les deux instants ; OpenAPI.
- **Cabinet, MongoDB réel :** seconde écriture en échec, la relecture reste ; huit annulations simultanées, une seule trace ; annuler et relire au même instant.
- **BFF :** adresse et corps exacts, 409 et 422 relayés avec `code` et `details`, 403 sans le droit et sans appel, 404 sur `social-tg` sans appel, noms des auteurs.
- **Console :** unitaires, parcours simulé avec captures, gate réel (noter, annuler, revoir « à relire »).

## Livré avec, pour AP-52 (arbitrages du 31/12)
Les deux premiers commits de la branche du cabinet, avant le code de cette story :
- `GET /cabinet/modele-lettre` ne rend plus `base.source` : la source d'une version se lit dans la console seulement. Un essai prouve qu'elle n'est ni dans le modèle du cabinet, ni dans sa lettre, ni dans le PDF.
- Le pied de la 2026.1 devient « Modèle de base {version} · version {lettre} » : ni l'éditeur, ni l'outil, ni l'empreinte (elle est sur la page d'acceptation). La 2026.1 change sur place, sans version nouvelle.

## Ordre de fusion
Après AP-52 et STORY-1356 : cabinet, puis BFF, puis écran. Un écran en avance ne montre ni bouton ni phrase.

## Arbitrages (Fable, 31/12/2026, par délégation de l'utilisateur)
1. **Prévenir les cabinets** qui ont envoyé une lettre pendant que la mention disait « relu » : **oui**, dans une story à part, à la suite de celle-ci. La lettre reçue par le client n'a jamais porté la mention ; seul l'écran du cabinet la disait.
2. **Limiter l'annulation dans le temps** : **non**. Une promesse fausse se retire à tout moment.
3. **Au juriste** : quand une mention « relu par un professionnel » a été affichée à tort, faut-il prévenir les cabinets autrement que dans l'application, et que doit dire l'avis ?

## Réponses de B (31/12/2026)
1. `details.champ`, et non `details.chemin` : d'accord.
2. BFF : une classe entre `ConsoleAvecNoms` et les deux consoles à relecture (exigences, lettre) porte `annulerRelecture` ; `SocialTgProxyService` reste sur `ConsoleAvecNoms` : d'accord.
