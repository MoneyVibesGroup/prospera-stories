# STORY-1356 : Annuler la relecture d'une banque notée par erreur, avec trace

Status: in-progress — approuvée par C (bilan) et B (BFF) le 25/12/2026. Au 25/12 : BFF (`prospera-admin-panel-service` #63) et écran avec sa maquette (`frontend-admin-panel` #45) écrits, en brouillon, tests non joués.

**Épic :** AP-EPIC-005 (suite d'AP-50). **Points :** 3 (proposition). **Exigée avant la 1.0** (arbitrage AP-50, f).
**Dépôts :** `bilan-service` (C relit), `prospera-admin-panel-service` (B relit), `frontend-admin-panel` (A).
**Pourquoi :** une relecture notée par erreur fait une promesse fausse au nom d'une banque, et aucune route ne la retire.

## Règle
- **R1.** L'index unique {version, banque} de `exigences_bancaires_relectures_par_banque` ne change pas.
- **R2.** Une seule transaction : retirer la relecture {version, banque, `le` = `saisieLe` vu}, puis la copier entière dans `exigences_bancaires_relectures_annulees` (neuve) avec `motif`, `annuleePar`, `annuleeLe`. Ajout seul : ni modification ni suppression dans le magasin.
- **R3.** La banque redevient « à relire » dans cette version et peut être relue. Les autres banques ne bougent pas.
- **R4.** Le 409 vient du retrait lui-même (rien retiré) ; une lecture après coup choisit seulement le code.
- **R5.** Vaut pour toute version publiée : en vigueur, programmée, remplacée (des dossiers gardent les anciennes).

## Contrat
`POST /api/v1/admin/referentiels/exigences-bancaires-uemoa/versions/{version}/relecture/annulation`
```json
{ "banque": "BOA-TG", "saisieLe": "2027-01-12T09:31:04.512Z", "motif": "Notée sur la mauvaise banque" }
```
`saisieLe` : la valeur lue dans `relectures[]`, telle quelle. **201** : la version, comme `POST …/relecture`. Partout où une version est rendue, un champ s'ajoute (vide par défaut, la plus récente d'abord) ; `relectures[]` ne contient plus la relecture annulée :
```json
"relecturesAnnulees": [{ "banque", "nom", "date", "origine", "saisiePar", "saisieLe", "motif", "annuleePar", "annuleeLe" }]
```

| Refus, dans l'ordre | Cas | Phrase à l'écran |
| --- | --- | --- |
| 403 `DROIT_INSUFFISANT` | sans le droit | `refus.interdit` (AP-50) |
| 404 `VERSION_INTROUVABLE` | version inconnue | « Cette version n'existe pas. » |
| tout autre 404, avec ou sans `code` | relecture non trouvée, ou service sans la route | « Cette relecture n'a pas été retrouvée. La page a été relue. » |
| 422 `EXIGENCES_VALEUR_HORS_LIMITES` (`details.chemin`) | `banque` inconnue ou générique ; `saisieLe` absent ou illisible, **jamais** pris pour « sans contrôle » | `refus.inconnu` (l'écran ne peut pas les produire) |
| | `motif` hors de 3 à 500 caractères | « Dites pourquoi vous annulez cette relecture, en 3 à 500 caractères. » |
| 409 `EXIGENCES_RELECTURE_ABSENTE` (neuf) | plus de relecture en cours | « Cette relecture n'est plus en cours : la banque est à relire. » |
| 409 `EXIGENCES_RELECTURE_CHANGEE` (neuf) | annulée, puis notée de nouveau | « Cette relecture a été remplacée par une autre entre-temps. Rien n'a été annulé. » |
| 503, sans réponse | l'écriture a pu passer | `refus.sansReponse` (AP-50) |

**Droit :** l'existant, `exigences-bancaires:publier` (administrateur plateforme seul), au BFF et au service ; il permet d'annuler la relecture notée par un autre. `catalog:read` seul : l'historique se lit, sans bouton.

## Effets
- **Version déjà publiée :** contenu, numéro, dates et statut intacts ; brouillon et `revision` aussi.
- **Dossier ouvert du cabinet :** la relecture s'y lit à chaque fois, elle n'y est pas copiée. À la lecture suivante : `aRelire: true`, `relueLe: null`. Ni motif, ni auteur, ni mot sur l'annulation.
- **Dossier de banque déjà généré :** rien. Il cite le numéro de version, pas la relecture : ni refait, ni périmé.
- **Double clic :** la fenêtre bloque pendant l'envoi ; si deux demandes partent, une 201, une 409 `ABSENTE`, une seule trace.
- **Deux personnes annulent :** pareil. MongoDB peut rendre un conflit d'écriture (`isWriteConflictError`) : rejouer la transaction, jamais un 500.
- **L'un annule ce qu'un autre a annulé et renoté :** 409 `CHANGEE`, la nouvelle relecture reste.

## Console (`/catalogue/exigences-bancaires`)
- **Où :** « La piste des gestes », seul endroit qui montre la date et l'origine d'une relecture. Bouton « Annuler cette relecture » sous chaque relecture en cours, même quand toutes les banques ont relu.
- **Fenêtre :** titre « Annuler la relecture de BOA Togo ? ». Texte : « Les cabinets ne liront plus « Liste confirmée par BOA Togo ». Ils liront de nouveau « pas encore confirmée ». La relecture reste dans la piste des gestes, marquée annulée. » Rappel : « Version 1.1 · confirmée le 12 janvier 2027 · Directeur du crédit, courriel du 10 janvier 2027 ». Champ « Pourquoi l'annuler » (exemple : « Notée sur la mauvaise banque »), note « Gardé dans la console : le cabinet ne le voit pas. » Boutons « Garder la relecture » et « Annuler cette relecture » (rouge).
- **Où se lit le résultat** (arbitré par Fable le 25/12/2026) **:** sur la ligne de la banque, dans la piste, sans remonter en haut de la page. Région annoncée aux lecteurs d'écran ; la ligne prend le focus, car le bouton a pu disparaître. Le message s'efface au geste suivant.
- **Réussite :** « Relecture annulée : BOA Togo est de nouveau à relire. »
- **Dans la piste des gestes :** la ligne reste à sa date, pastille « Annulée », puis « Annulée le 14 janvier 2027 par A. Kossi. Motif : « Notée sur la mauvaise banque ». » (motif tel que tapé, entre guillemets ; nom inconnu : sans « par … », jamais l'identifiant).
- **Fenêtre où l'on note une relecture :** « et ne se retire pas » devient « Une relecture notée par erreur peut être annulée ; elle reste dans la piste des gestes. »
- **409 :** la fenêtre se ferme, la page se relit seule, et la phrase se lit sur la ligne de la banque. Page non relue : la ligne propose « Relire la page ».
- **503 ou sans réponse** (arbitré par Fable le 25/12/2026) **:** la fenêtre reste ouverte avec le motif tapé, la phrase `refus.sansReponse` et le bouton « Réessayer ». L'annulation a pu être faite : « Réessayer » RELIT d'abord la version, jamais un second envoi sans relecture.
  - La relecture vue (`banque` et `saisieLe`) est déjà annulée : la fenêtre se ferme, la ligne le montre comme une réussite. Notée de nouveau depuis : la ligne montre l'annulation, sans dire la banque « à relire ».
  - Elle est encore en cours avec le même `saisieLe` : la demande repart.
  - Ni l'un ni l'autre : cas du 409.
  - Page impossible à relire : la fenêtre reste, même phrase, rien ne repart.
  - L'autre bouton dit alors « Fermer » : « Garder la relecture » promettrait ce qu'on ne sait plus. Fermer relit la page ; si elle ne se relit pas, aucun geste ne part avant « Relire la page ».
- **404** (arbitré par Fable le 25/12/2026) **:** avec ou sans `code`, la fenêtre se ferme, la page se relit seule et la ligne dit « Cette relecture n'a pas été retrouvée. La page a été relue. » Pas de « Réessayer ». `VERSION_INTROUVABLE` se ferme de même et garde sa phrase. Page impossible à relire après un 404 autre que `VERSION_INTROUVABLE` : ne jamais la dire relue, c'est le cas du 503.
- **Annulée puis notée de nouveau :** deux lignes, l'annulée avec sa pastille, la nouvelle avec son bouton.
- **Service pas à jour** (`relecturesAnnulees` absent) **:** ni bouton, ni phrase ; la piste reste celle d'AP-50.
- **À 1280 :** fenêtre centrée, deux boutons côte à côte. **À 360 :** boutons l'un sous l'autre, fenêtre qui défile, motif et origine longs coupés, aucun défilement de côté.
- **Pièges dans #42 :** la clé d'une ligne (`version-relecture-nom`) serait en double : prendre `saisieLe` ; `Relecture` perd le code de la banque : le garder ; ajouter `annuleePar` aux auteurs de `useNoms`.

## Maquette : oui, avant l'écran
Dans celle de la console, `frontend-admin-panel/docs/mockups/ap-02-organisations.html` (`#panel-exigences`), même Artifact, à partir de la tête de #42 qui la modifie déjà. Pas dans `prospera-prototype.html` : c'est le cabinet, rien n'y change. À ajouter : bouton, fenêtre, ligne annulée, phrase changée, un état « relecture annulée », les deux 409 au banc d'essai, contrôles de `__ap50.verifier()`. Captures ouvertes à 1280 et 360 avant validation.

## Critères d'acceptation
- **AC-1** : le retrait et la trace s'écrivent ensemble, ou pas du tout.
- **AC-2** : après annulation, la banque peut être relue puis annulée encore ; chaque annulation reste lisible.
- **AC-3** : seule la relecture vue s'annule ; sans elle, sans motif ou sans le droit, rien n'est écrit.
- **AC-4** : le cabinet revoit « à relire » et rien d'autre ; un dossier généré ne bouge pas.
- **AC-5** : chaque refus se dit en phrase, jamais par un code ; l'écran se lit à 1280 et à 360.

## Tests attendus
- **Bilan :** chaque refus ; les trois statuts de version ; annuler, relire, annuler ; lecture du dossier avant et après ; OpenAPI.
- **Bilan, MongoDB réel :** seconde écriture en échec, la relecture reste ; deux annulations simultanées ; annulation et relecture simultanées.
- **BFF :** URL et corps exacts, 409 et 422 relayés avec `code` et `details`, 403 sans le droit.
- **Console :** unitaires, parcours simulé avec captures, gate réel (noter, annuler, revoir « à relire »).

## Ordre de fusion
Après #250 → #61 → #42 : bilan, puis BFF, puis écran. Bilan #252 (garanties) passe avant : se rebaser et régénérer `openapi.json`. Fiches à amender : AP-50 (D-AP50-9 et 10), STORY-1265 (D-1265-10).

## Questions
1. **(C) Route :** Fable proposait `/relectures/{banque}/annulation`. Recommandé : la banque dans le corps, comme `POST …/relecture`.
2. **(C) Trace rendue :** Fable la gardait dans `relectures[]`, marquée. Recommandé : la liste à part `relecturesAnnulees`, fidèle au stockage ; « 1 banque sur 3 » reste juste.
3. **(C) Deux codes 409 ou un ?** Recommandé : deux. Pas `CONFLIT_CONCURRENT` : l'écran peut le traduire par « Ce brouillon n'existe plus ».
4. **(B, tranché : les exigences seules)** **Relais** pour les exigences seules ou les trois consoles ? Recommandé : les exigences seules, les autres services n'ont pas la route.
5. à 7. **Arbitrés par Fable le 25/12/2026, par délégation de l'utilisateur :** « Garder la relecture » ; « la piste des gestes » partout ; lettre de mission = story à part qui reprend cette mécanique, exigée avant la 1.0 si le cabinet lit une mention qui dépend de la relecture (à vérifier dans AP-52).

## Précisions de B (BFF approuvé le 25/12)
- **Où :** route dans `AdminExigencesBancairesController`, méthode dans `ExigencesBancairesProxyService`, appel dans `BilanServiceClient`, jamais dans les trois classes de base. `relayer` de `ConsoleReferentielProxy` passe en `protected`.
- **403 :** la garde du BFF refuse la première, SANS `code` : l'écran se fie au statut 403.
- **404 :** « Cette version n'existe pas. » seulement si `code` = `VERSION_INTROUVABLE` ; sinon la phrase du 404 de la partie Console (remplace la phrase générale, 25/12).
- **503 :** corriger le commentaire faux de `relais-console.ts` (« rien n'a été écrit »). L'écran relit la page avant de proposer de recommencer.
- **Auteur :** `annuleePar` vient du jeton ; `annuleePar` ou `annuleeLe` dans le corps n'est jamais pris en compte (test bilan).
- **Tests BFF en plus :** même URL sur `modele-lettre-mission` et `social-tg` = 404 sans appel ; `saisieLe` absent ou vide relayé tel quel (422 du bilan) ; délai dépassé = 503 et un seul appel ; route dans l'OpenAPI ; 201.

## Précisions de C (fiche approuvée le 25/12, questions 1 à 3 : les recommandations)
1. **Branche sur la tête de #252** (garanties), pas de #250 ; `openapi.json` régénéré une seule fois.
2. **Transaction :** `session.withTransaction` rejoue seul un conflit (comme `registre-c13.mongo.ts`) ; `annuleeLe` fixé AVANT, hors de la fonction rejouée. Au second essai rien n'est retiré : 409, bonne réponse.
3. **Index unique {version, banque, le}** sur la collection neuve.
4. **`rangees()` lit les collections séparément :** lire les relectures d'abord, les annulées ensuite, puis retirer des premières celles de même {version, banque, le}.
5. `EXIGENCES_RELECTURE_ABSENTE` sort aussi si rien n'a jamais été noté (d'où la phrase du tableau).
6. `MagasinExigencesEnMemoire` suit les mêmes règles ; la 1.0 du code (pas en base) s'annule comme les autres, un essai pour elle.
C relit la PR bilan avant fusion.
