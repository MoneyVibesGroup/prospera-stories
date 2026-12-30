# STORY-1468 : Clore la comptabilité d'un exercice à l'écran : centraliser, passer les à-nouveaux, rouvrir

Status: proposed — fiche et maquette écrites le 30/12/2026 par A ; aucun code avant l'arbitrage des points du § « À arbitrer ».

**Epic :** EPIC-272 · **Points :** 8 · **App :** `prospera-frontend-expert-comptable` (écran seul) · **Pour :** v1.0
**Service :** `prospera-comptabilite-service`, STORY-970 (clôture, réouverture, centralisation), déjà livré. Aucun code de service dans cette story.
**Suit :** STORY-1443 (écran « Fin d'exercice »), FE-160 (clôture du mois), FE-161 (travaux de fin d'exercice). **Dépend de :** STORY-1439, pas 3 (deux exercices ouverts), voir « Le nœud d'aujourd'hui ».

## Pourquoi

Le service sait clore un exercice depuis STORY-970, mais aucun écran ne l'appelle. Dans « Fin d'exercice », le bouton « Centraliser l'exercice » est gris pour toujours. Un cabinet peut faire tous les travaux de l'année et ne peut pas la terminer : les soldes ne passent pas à l'année suivante.

« Je vois ce qui manque, je clos en sachant ce qui va s'écrire, et si je me suis trompé je rouvre, avec un motif. »

## Deux clôtures, deux gestes

| | Clore la comptabilité (cette story) | Clore l'exercice au dossier (existe déjà) |
|---|---|---|
| Où | Atelier, « Fin d'exercice » | Fiche du dossier, « Exercices » |
| Service | comptabilité, `POST …/exercices/{e}/cloture` | dossier, `POST …/exercices/{e}/clore` |
| Qui | le droit `comptabilite:exercice:cloturer` (l'associé par défaut) | toute personne affectée au dossier |
| Contrôle | tous ceux du tableau plus bas | aucun contrôle comptable |
| Écrit | la balance définitive, les à-nouveaux, le sceau | le statut de l'exercice |
| Ferme | la comptabilité de l'exercice | tout le reste : cahiers, relevés, immobilisations, dépôt de balance, **validation des états financiers** |
| Rouvrir | même droit, avec un motif | un administrateur, avec un motif |

**Les deux gestes restent séparés.** Entre les deux il y a un travail : faire valider la balance, valider les états financiers, déposer. Un exercice clos au dossier refuse la validation des états financiers (`EXERCICE_CLOS`, `bilan-service`). Un seul geste rendrait donc le dépôt impossible. L'ordre est celui de STORY-1439, AC-16 : comptabilité, états financiers, dépôt, puis dossier.

L'écran le dit deux fois : après la clôture (« Ensuite, dans l'ordre »), et dans la fenêtre du dossier quand la comptabilité n'est pas close.

## Le nœud d'aujourd'hui

- La clôture comptable exige que l'exercice suivant soit ouvert au dossier **et** à la comptabilité, car elle y écrit les à-nouveaux.
- Le dossier n'accepte aujourd'hui qu'un seul exercice ouvert (`EXERCICE_DEJA_OUVERT`).
- Il faut donc clore 2026 au dossier avant d'ouvrir 2027, et 2026 clos au dossier refuse la validation des états financiers.

Le bon ordre n'existe qu'après le pas 3 de STORY-1439. **Cet écran s'écrit avant et se livre avec lui ou après lui.**

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | « Centraliser l'exercice » devient « Clore la comptabilité ». Le bouton est gris tant qu'il manque quelque chose, et tout ce qui manque se lit d'un coup, chaque ligne avec le lien qui y mène |
| AC-2 | Avant de clore, on lit : l'exercice et ses dates, ce qui va s'écrire, ce qui ne sera plus possible, et que la réouverture laisse une trace. Les étapes déclarées malgré un élément connu (STORY-1443) y sont redites |
| AC-3 | Après : le résultat et son compte, l'écriture d'à-nouveaux (numéro, date, lignes, total, pièces reportées une par une), la balance définitive et ce qu'elle attend, la centralisation par journal et par mois, qui et quand |
| AC-4 | Un exercice clos le dit dans l'Atelier. Les gestes que le service refuserait n'y sont plus offerts ; la lecture reste ouverte |
| AC-5 | Rouvrir demande un motif (500 caractères au plus, pas que des espaces). La fenêtre dit : les à-nouveaux sont annulés par l'écriture contraire, rien ne s'efface, **les mois restent clos**, l'exercice clos au dossier le reste |
| AC-6 | Un exercice rouvert dit qui, quand et pourquoi, et propose de rouvrir le dernier mois |
| AC-7 | L'historique garde chaque clôture et chaque réouverture |
| AC-8 | Réponse perdue : l'écran relit l'état avant de parler. Il dit « c'est fait », « rien n'est écrit », ou « on ne sait pas encore », et n'invite jamais à recommencer sans avoir relu |
| AC-9 | Chaque refus du tableau a sa phrase et son geste. Aucun code à l'écran |
| AC-10 | Sans le droit : tout se lit, le bouton n'est pas offert, une phrase dit qui peut clore |
| AC-11 | La fenêtre « Clore l'exercice » du dossier avertit quand la comptabilité n'est pas close ou que les états financiers ne sont pas validés. Elle avertit, elle n'interdit pas |
| AC-12 | L'exercice est toujours nommé, dans le titre, la fenêtre et le bouton de confirmation (STORY-1439, AC-6) |
| AC-13 | 1280 et 360, clavier, annonces lues par un lecteur d'écran |

## Contrat vérifié dans le code (comptabilité `21fb67d`, `src/cloture`)

Sous `/api/v1/dossiers/{d}/exercices/{e}` ; les types sont déjà dans le front.

- `GET …/cloture` : `{ etat: NON_CLOTURE | CLOTURE | ROUVERT, derniere, historique[] }`.
- `POST …/cloture`, sans corps : 201, ou **200 si l'exercice est déjà clos, sans rien écrire**. Rejouer est donc sans danger.
- `POST …/cloture/reouverture { motif }` : 201 ; rejouée, 409 `EXERCICE_NON_CLOTURE`.
- `GET …/centralisation` : `{ figee, clotureId, centralisation: { lignes, journaux, totaux } }`, lisible avant la clôture.
- **Droits** : écrire, `comptabilite:exercice:cloturer` ; lire, `comptabilite:dossier:consulter`.

### Ce que la clôture écrit, en une fois

1. La centralisation par journal et par mois, figée.
2. **Les à-nouveaux** : une écriture déjà validée dans l'exercice suivant, datée de son premier jour (`AN-000001`). Les comptes de bilan y sont reportés, les clients et fournisseurs **pièce par pièce** pour ce qui n'est pas lettré, les charges et produits soldés dans le résultat (131 ou 139). Elle passe même si le premier mois suivant est clos.
3. **La balance définitive**, envoyée à `balance-service`. Si la même est déjà publiée et n'a pas été rejetée, elle est reprise (`publieeParLaCloture: false`).
4. Le sceau dans la piste d'audit.

Exercice sans écriture : ni à-nouveaux ni balance.

### Ce qui devient impossible ensuite

Dans l'exercice clos : saisir, corriger, valider, contre-passer, lettrer, délettrer, publier une balance, clore ou rouvrir un mois, déclarer un travail (409 `EXERCICE_CLOS`, `details.statut: CLOTURE`), même si le dossier rouvre l'exercice de son côté. Dans l'exercice suivant : contre-passer les à-nouveaux à la main (409 `A_NOUVEAUX_DE_CLOTURE`).

### Balance et états financiers

- La balance envoyée est reçue même si l'exercice est clos au dossier : la voie des événements ne lit pas ce statut. Elle arrive **à valider**.
- Des états financiers se créent sur une balance validée. Ceux déjà validés sur une version antérieure ne changent pas ; si la clôture a envoyé une version neuve, il faut les reprendre sur elle.
- La clôture comptable ne bloque pas les états financiers. La clôture au dossier, si.

### Ce que la réouverture fait, et ne fait pas

Elle contre-passe les à-nouveaux dans l'exercice suivant, à la même date, et retire le sceau. Rien ne s'efface. **Elle ne rouvre pas les mois** : pour écrire en décembre il faut encore rouvrir décembre (`comptabilite:periode:cloturer`). **Elle ne rouvre pas l'exercice au dossier.** La balance envoyée reste ; la clôture suivante en envoie une neuve si les chiffres ont changé.

## Ce qui manque, avant de clore

Le service ne rend **qu'un refus à la fois**, et n'a pas de route « ce qui manque ». L'écran compose la liste avec les lectures qui existent.

| Ligne | Lue dans | Refus du service |
|---|---|---|
| L'exercice est fini et ses mois sont clos | `periodes` | `PERIODES_NON_CLOSES` (`premiere`, `ouvertes`) |
| Les huit travaux sont faits | `travaux-inventaire` | `TRAVAUX_INVENTAIRE_INCOMPLETS` |
| Chaque risque ouvert est revu | `provisions` | `REVUE_DES_PROVISIONS_MANQUANTE` (`risques`) |
| Aucune écriture au brouillard | `ecritures` | `BROUILLARDS_A_VALIDER` (`brouillards`, `au`) |
| L'exercice suivant est ouvert, au dossier et à la comptabilité | exercices du dossier, `tenues` | `EXERCICE_SUIVANT_NON_OUVERT`, `EXERCICE_SUIVANT_TENU_AUX_CAHIERS`, `EXERCICE_SUIVANT_CLOS`, `EXERCICE_SUIVANT_CLOTURE`, `EXERCICES_NON_CONTIGUS` |

Une lecture en échec se dit (« Pas lu pour le moment ») et ne passe jamais pour « fait ». Le service reste le juge.

Refus qui ne se voient qu'en essayant : `PISTE_ROMPUE`, `BALANCE_DESEQUILIBREE`, `DEVISE_A_PRECISER`, `COMPTES_HORS_CLOTURE` (`comptes`), `REFERENTIELS_DIFFERENTS`, `JOURNAL_DES_A_NOUVEAUX_ABSENT`, `A_NOUVEAUX_TROP_VOLUMINEUX`, `MONTANT_HORS_BORNE`, 503 `DOSSIER_SERVICE_INDISPONIBLE` et `DROITS_INDISPONIBLES`, 403 du module, de l'abonnement ou du droit. Tous disent d'abord : « La comptabilité n'a pas été close. Rien n'a été écrit. »

Refus de rouvrir : `A_NOUVEAUX_LETTRES` (`numero`, `codes` : défaire d'abord ces lettrages dans l'exercice suivant), `EXERCICE_SUIVANT_CLOS`, `EXERCICE_SUIVANT_CLOTURE` (rouvrir d'abord le suivant), `EXERCICE_NON_CLOTURE` (déjà rouvert : relire).

Ce qui n'est pas lettré ne bloque pas.

## À arbitrer

| # | Question | Recommandation de A |
|:--:|---|---|
| 1 | Un geste ou deux ? | **Deux**, montrés dans l'ordre. Les réunir empêcherait de valider les états financiers |
| 2 | Quels mots ? | « **Clore la comptabilité** » ici, « **Clore l'exercice au dossier** » dans la fiche du dossier. « Centraliser » disparaît des boutons, et des phrases de STORY-1443 au passage du code |
| 3 | Où ? | Dans « Fin d'exercice », sous la liste des travaux. Pas d'onglet de plus |
| 4 | Attendre STORY-1439 ? | Écrire le code maintenant, **le livrer avec le pas 3 ou après** |
| 5 | Case à cocher ou nom à retaper avant de clore ? | **Non.** Le geste se défait ; une fenêtre qui dit tout et un bouton qui nomme l'exercice suffisent |
| 6 | Demander au service une route « ce qui manque » ? | **Pas pour la v1.0.** Cinq lectures existent. À reprendre si la liste et le refus se contredisent à l'usage |
| 7 | Le dossier interdit-il de se clore avant la comptabilité ? | **Non, il avertit.** Des dossiers n'ont pas de comptabilité tenue ici |
| 8 | Rouvrir décembre avec l'exercice ? | **Non**, le proposer juste après. Ce sont deux droits et deux traces |
| 9 | Qui clôt ? | L'associé seul par défaut, comme le service. Le cabinet peut donner le droit à un autre rôle |

## Maquette

`prototypes/prospera-prototype.html`, onglet « Fin d'exercice », à la suite de celle de STORY-1443, avec son banc d'essai. Son contrôle, `verifier()`, rend `[]`.

## Preuves attendues

Essais purs des phrases et de la liste ; essais de composants par état ; fautes volontaires ; images à 1280 et 360 ; parcours sur la vraie pile : clore, relire, rouvrir, rouvrir décembre, corriger, clore de nouveau, avec l'exercice suivant ouvert.
