# STORY-1468 : Clore la comptabilité d'un exercice à l'écran : arrêter les comptes, passer les à-nouveaux, rouvrir

Status: proposed — fiche et maquette du 30/12/2026 par A, arbitrées le même jour (§ « Arbitré le 30/12/2026 »). Le code s'écrit ; **il ne se livre jamais avant le pas 3 de STORY-1439**.

**Epic :** EPIC-272 · **Points :** 8 · **App :** `prospera-frontend-expert-comptable` (écran seul) · **Pour :** v1.0
**Service :** `prospera-comptabilite-service`, STORY-970 (clôture, réouverture, centralisation), déjà livré. Aucun code de service dans cette story.
**Suit :** STORY-1443 (écran « Fin d'exercice »), FE-160 (clôture du mois), FE-161 (travaux de fin d'exercice). **Dépend de :** STORY-1439, pas 3 (deux exercices ouverts), voir « Le nœud d'aujourd'hui ».

## Pourquoi

Le service sait clore un exercice depuis STORY-970, mais aucun écran ne l'appelle. Dans « Fin d'exercice », le bouton de fin d'exercice est gris pour toujours. Un cabinet peut faire tous les travaux de l'année et ne peut pas la terminer : les soldes ne passent pas à l'année suivante.

« Je vois ce qui manque, je clos en sachant ce qui va s'écrire, et si je me suis trompé je rouvre, avec un motif. »

## Deux clôtures, deux gestes

| | Clore la comptabilité (cette story) | Clore l'exercice au dossier (existe déjà) |
|---|---|---|
| Où | Atelier, « Fin d'exercice » | Fiche du dossier, « Exercices » |
| Service | comptabilité, `POST …/exercices/{e}/cloture` | dossier, `POST …/exercices/{e}/clore` |
| Qui | le droit `comptabilite:exercice:cloturer` (l'associé par défaut) | toute personne affectée au dossier |
| Contrôle | tous ceux du tableau plus bas | aucun contrôle comptable |
| Écrit | la balance définitive, les à-nouveaux, le sceau | le statut de l'exercice |
| Ferme | la comptabilité de l'exercice | tout le reste : cahiers, relevés, immobilisations, dépôt de balance, **la liasse, qui ne peut plus être figée** |
| Rouvrir | même droit, avec un motif | un administrateur, avec un motif |

**Les deux gestes restent séparés.** Entre les deux il y a un travail : faire valider la balance, figer la liasse, la déposer. Un exercice clos au dossier refuse de figer la liasse (`EXERCICE_CLOS`, `bilan-service`). Un seul geste rendrait donc le dépôt impossible. L'ordre est celui de STORY-1439, AC-16 : comptabilité, liasse, dépôt, puis dossier.

L'écran le dit deux fois : après la clôture (« Ensuite, dans cet ordre »), et dans la fenêtre du dossier quand la comptabilité n'est pas close.

## Le nœud d'aujourd'hui

- La clôture comptable exige que l'exercice suivant soit ouvert au dossier **et** à la comptabilité, car elle y écrit les à-nouveaux.
- Le dossier n'accepte aujourd'hui qu'un seul exercice ouvert (`EXERCICE_DEJA_OUVERT`).
- Il faut donc clore 2026 au dossier avant d'ouvrir 2027, et 2026 clos au dossier refuse de figer la liasse.

Le bon ordre n'existe qu'après le pas 3 de STORY-1439. **Cet écran s'écrit avant et se livre avec lui ou après lui, jamais avant.** Le pas 3 remplace le refus `EXERCICE_DEJA_OUVERT` par `DEUX_EXERCICES_DEJA_OUVERTS` et `EXERCICES_QUI_NE_SE_SUIVENT_PAS` (exercices en cause dans `details`) : l'écran connaît les trois.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | Le bouton « Clore la comptabilité de {exercice} » remplace l'ancien mot, qui disparaît de tous les écrans. Il est gris tant qu'il manque quelque chose, et tout ce qui manque se lit d'un coup, chaque ligne avec le lien qui y mène. Une lecture en échec ne donne ni vert, ni « rien ne manque », ni « prête » |
| AC-2 | Avant de clore, on lit : l'exercice et ses dates, ce qui va s'écrire, ce qui ne sera plus possible, et que la réouverture laisse une trace. Les étapes déclarées malgré un élément connu (STORY-1443) y sont redites |
| AC-3 | Après : le résultat et son compte, l'écriture d'à-nouveaux (date, lignes, total, pièces reportées une par une, et son numéro si le service le rend) avec l'endroit où la lire : « à lire dans le journal des à-nouveaux de 2027 » ; la balance définitive et ce qu'elle attend, les totaux par journal, qui et quand. Aucune phrase sur l'affectation du résultat. Ni « Voir l'écriture », ni tableau des soldes reportés dans la V1 : le service ne rend pas de quoi ouvrir l'écriture (demandé à D, non bloquant) |
| AC-4 | Un exercice clos le dit sur tous les écrans de l'Atelier. Les boutons qui **ouvrent une saisie** (facture, écriture, caisse, import, lettrage) y sont gris, avec « La comptabilité de l'exercice 2026 est close. » dessous. Un geste resté vif et refusé dit « La comptabilité de l'exercice 2026 est close. Rien n'a été enregistré. » et laisse la saisie à l'écran. La lecture reste ouverte. Sur les cahiers, le rapprochement, les immobilisations et l'inventaire, dont le service accepte encore d'écrire, le bandeau dit : « La comptabilité de l'exercice 2026 est close. Ce que vous changez ici n'entre plus dans les comptes de 2026. » Sur les autres écrans où l'on écrit encore (fiscal, reprise, balances, saisie d'une balance, import Sage, profils, factures, caisse, écritures récurrentes), il dit seulement : « La comptabilité de l'exercice 2026 est close. » « Plus rien ne s'y écrit » ne se lit que là où c'est vrai : sources, brouillard, écritures proposées, clôture du mois et « Fin d'exercice » |
| AC-5 | Rouvrir demande un motif (500 caractères au plus, pas que des espaces). La fenêtre dit : les à-nouveaux sont annulés par l'écriture contraire, rien ne s'efface, **les mois restent clos**, l'exercice clos au dossier le reste |
| AC-6 | Un exercice rouvert dit qui, quand et pourquoi, et propose de rouvrir le dernier mois |
| AC-7 | L'historique garde chaque clôture et chaque réouverture |
| AC-8 | Réponse perdue : l'écran relit l'état avant de parler. Il dit « c'est clos », « ce n'est pas clos à la relecture », ou « on ne sait pas », et n'invite jamais à recommencer sans avoir relu dans un moment : une clôture peut être en cours |
| AC-9 | Chaque refus du tableau a sa phrase et son geste. Aucun code à l'écran |
| AC-10 | Sans le droit : tout se lit, le bouton n'est pas offert, une phrase renvoie à un administrateur du cabinet : l'écran ne sait pas qui a le droit |
| AC-11 | La fenêtre « Clore l'exercice » du dossier avertit quand la comptabilité n'est pas close ou que la liasse n'est pas figée, et le dit quand l'une des deux n'a pas pu être lue. Son bouton principal ramène à « Fin d'exercice ». Elle avertit, elle n'interdit pas |
| AC-12 | L'exercice est toujours nommé, dans le titre, la fenêtre et le bouton de confirmation (STORY-1439, AC-6). Sous le titre des fenêtres qui closent ou rouvrent, toujours, même avec un seul exercice ouvert : « Exercice 2026, du 1er janvier au 31 décembre 2026 » (`<ExerciceDuGeste toujours>` de STORY-1439, branché quand elle est fusionnée) |
| AC-14 | Un exercice tenu aux cahiers n'a pas de comptabilité à clore : « L'exercice 2026 est tenu aux cahiers : il n'a pas de comptabilité à clore. », sans bouton ni bandeau |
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

Exercice **tenu aux cahiers** : `clore` lit d'abord le plan de journaux et refuse (409 `EXERCICE_TENU_AUX_CAHIERS`, `cloture.service.ts`, `plans-de-journaux.service.ts`) avant toute écriture. La tenue ne change plus. Il n'est donc jamais scellé : ses lectures rendent `fige: false` et `NON_CLOTURE`, et le bandeau ne s'y montre pas.

### Ce qui devient impossible ensuite

Dans l'exercice clos : saisir, corriger, valider, contre-passer, lettrer, délettrer, publier une balance, clore ou rouvrir un mois, déclarer un travail (409 `EXERCICE_CLOS`, `details.statut: CLOTURE`), même si le dossier rouvre l'exercice de son côté. Dans l'exercice suivant : contre-passer les à-nouveaux à la main (409 `A_NOUVEAUX_DE_CLOTURE`).

### Balance et états financiers

- La balance envoyée est reçue même si l'exercice est clos au dossier : la voie des événements ne lit pas ce statut. Elle arrive **à valider**.
- Des états financiers se créent sur une balance validée. Ceux déjà validés sur une version antérieure ne changent pas ; si la clôture a envoyé une version neuve, il faut les reprendre sur elle.
- La clôture comptable ne bloque pas la liasse. La clôture au dossier, si.

### Ce que la réouverture fait, et ne fait pas

Elle contre-passe les à-nouveaux dans l'exercice suivant, à la même date, et retire le sceau. Rien ne s'efface. **Elle ne rouvre pas les mois** : pour écrire en décembre il faut encore rouvrir décembre (`comptabilite:periode:cloturer`). **Elle ne rouvre pas l'exercice au dossier.** La balance envoyée reste ; la clôture suivante en envoie une neuve si les chiffres ont changé.

## Ce qui manque, avant de clore

Le service ne rend **qu'un refus à la fois**, et n'a pas de route « ce qui manque ». L'écran compose la liste avec les lectures qui existent.

| Ligne | Lue dans | Refus du service |
|---|---|---|
| L'exercice est fini et ses mois sont clos | `periodes` | `PERIODES_NON_CLOSES` (`premiere`, `ouvertes`) |
| Les huit travaux sont faits | `travaux-inventaire` | `TRAVAUX_INVENTAIRE_INCOMPLETS` |
| Chaque risque ouvert est revu | `provisions` | `REVUE_DES_PROVISIONS_MANQUANTE` (`risques`) |
| Aucune écriture au brouillard | `ecritures` | `BROUILLARDS_A_VALIDER` (`brouillards`, `au`). La liste rend 200 écritures au plus : on la demande par `?statut=BROUILLARD`, jamais en comptant la liste entière |
| L'exercice suivant est ouvert, au dossier et à la comptabilité | exercices du dossier, `tenues` | `EXERCICE_SUIVANT_NON_OUVERT`, `EXERCICE_SUIVANT_TENU_AUX_CAHIERS`, `EXERCICE_SUIVANT_CLOS`, `EXERCICE_SUIVANT_CLOTURE`, `EXERCICES_NON_CONTIGUS` |

Une lecture en échec se dit (« Pas lu pour le moment ») et ne passe jamais pour « fait ». Le service reste le juge.

Refus qui ne se voient qu'en essayant : `PISTE_ROMPUE`, `BALANCE_DESEQUILIBREE`, `DEVISE_A_PRECISER`, `COMPTES_HORS_CLOTURE` (`comptes`), `REFERENTIELS_DIFFERENTS`, `JOURNAL_DES_A_NOUVEAUX_ABSENT`, `A_NOUVEAUX_TROP_VOLUMINEUX`, `MONTANT_HORS_BORNE`, 503 `DOSSIER_SERVICE_INDISPONIBLE` et `DROITS_INDISPONIBLES`, 403 du module, de l'abonnement ou du droit. Tous disent d'abord : « La comptabilité n'a pas été close. Rien n'a été écrit. »

Refus de rouvrir : `A_NOUVEAUX_LETTRES` (`numero`, `codes` : délettrer d'abord dans l'exercice suivant), `EXERCICE_SUIVANT_CLOS`, `EXERCICE_SUIVANT_CLOTURE` (rouvrir d'abord le suivant), `EXERCICE_NON_CLOTURE` (déjà rouvert : relire).

Ce qui n'est pas lettré ne bloque pas.

### Les textes des refus de clore (arbitrés le 30/12 au soir)

Tous après « La comptabilité n'a pas été close. Rien n'a été écrit. » « {joindre} » : « aux coordonnées de votre contrat ». Money Vibes ne promet ni délai ni résultat.

| Refus | Texte |
|---|---|
| `EXERCICE_SUIVANT_NON_OUVERT`, pas ouvert du tout | « L'exercice 2027 n'est pas ouvert. La clôture y reporte les soldes de 2026. Ouvrez-le au dossier, puis à la comptabilité, au journal : ce dernier choix est définitif. » |
| Ouvert au dossier, pas à la comptabilité (dans la liste) | « L'exercice 2027 n'est pas ouvert à la comptabilité. Ouvrez-le au journal, pas aux cahiers : ce choix est définitif, et seul un exercice tenu au journal reçoit les soldes de 2026. » |
| `EXERCICE_SUIVANT_TENU_AUX_CAHIERS` | « L'exercice 2027 est tenu aux cahiers : il ne peut pas recevoir les soldes de 2026, et ce choix ne se change pas. Prévenez Money Vibes {joindre}. » |
| `REFERENTIELS_DIFFERENTS` | « L'exercice 2026 et l'exercice 2027 ne suivent pas le même système comptable : les soldes ne peuvent pas être reportés. Prévenez Money Vibes {joindre}. » |
| `DEVISE_A_PRECISER` | « Cet exercice a des écritures dans deux monnaies : les soldes ne peuvent pas être reportés. Prévenez Money Vibes {joindre}. » |
| `JOURNAL_DES_A_NOUVEAUX_ABSENT` | « Le journal des à-nouveaux manque dans l'exercice 2027. Prévenez Money Vibes {joindre}. » |
| `MONTANT_HORS_BORNE` | « Un solde à reporter est trop grand pour être écrit. Prévenez Money Vibes {joindre}. » |
| `A_NOUVEAUX_TROP_VOLUMINEUX` | « Il y a trop de factures non réglées à reporter une par une. Lettrez d'abord les factures déjà réglées, puis recommencez. Si le refus revient, prévenez Money Vibes {joindre}. » |
| `EXERCICES_NON_CONTIGUS` | « L'exercice 2027 ne commence pas le lendemain de la fin de 2026. Voyez la fiche du dossier. » Les dates d'un exercice ne se corrigent pas aujourd'hui (STORY-1437) |
| `DOSSIER_SERVICE_INDISPONIBLE`, clore et rouvrir | « Les exercices du dossier n'ont pas pu être lus. Réessayez dans un moment. » |

**Deux impasses, à retirer.** B confirme que `REFERENTIELS_DIFFERENTS` n'a aucune sortie au cabinet : aucun texte ne conseille de changer le système, et avant l'ouverture à la comptabilité le refus est `EXERCICE_SUIVANT_NON_OUVERT`. Un suivant ouvert aux cahiers est refusé même si rien n'y est saisi. STORY-1469 (système différent, suivant aux cahiers) et STORY-1470 (corriger la tenue) supprimeront ces refus : leurs phrases sont seules dans `src/features/cloture-exercice/impasses.ts`, qui dit quoi retirer avec chacune. Leurs numéros ne s'écrivent jamais à l'écran.

### Rouvrir au dossier

| Où | Texte |
|---|---|
| Réussite, dans la fiche du dossier | « L'exercice 2026 est rouvert au dossier. La comptabilité de 2026, si elle est close, le reste. » Dit seulement une fois l'exercice relu ouvert |
| `DEUX_EXERCICES_DEJA_OUVERTS` | « Ce dossier a déjà deux exercices ouverts : il ne peut pas en avoir un troisième. L'exercice 2026 n'a pas été rouvert. Closez d'abord l'un des deux au dossier. » Un bouton par exercice : le choix est au cabinet |
| `EXERCICE_MIGRATION_NON_REOUVRABLE` | « Cet exercice a été repris d'avant Prospera : il ne se rouvre pas et reste en lecture seule. Rien n'a été changé. » |
| Liasse refusée, exercice clos au dossier | « Cet exercice est clos au dossier. Demandez à un administrateur du cabinet de le rouvrir. S'il vient d'être rouvert, attendez un instant, puis réessayez. » avec « Réessayer » |

## Arbitré le 30/12/2026 (Fable, par délégation de l'utilisateur)

| # | Décision |
|:--:|---|
| 1 | Deux gestes, montrés dans l'ordre |
| 2 | « Centraliser » disparaît de tous les écrans. « Clore la comptabilité » ici, « Clore l'exercice au dossier » là-bas |
| 3 | Dans « Fin d'exercice », sous les huit travaux |
| 4 | Livré avec le pas 3 de STORY-1439 ou après, **jamais avant** |
| 5 | Ni case à cocher, ni nom à retaper |
| 6 | Pas de route « ce qui manque » pour la v1.0. Dès qu'une lecture a échoué, le titre est « Une vérification n'a pas pu être lue » ; le bouton reste offert, le service contrôle |
| 7 | La fenêtre du dossier avertit sans interdire, à quatre conditions : le fait, la conséquence et la sortie ; le bouton principal ramène au travail ; une lecture en échec se dit ; l'écran de la liasse dit quoi faire quand l'exercice est clos au dossier |
| 8 | « Rouvrir décembre 2026 » proposé, jamais fait d'office |
| 9 | L'associé seul par défaut, pour clore comme pour rouvrir. À confirmer par un expert-comptable |

Les mots : « F CFA » ; dates entières ; pas de « pas encore » ; aucune durée promise ; pas de « nous » ; le nombre de mois vient de l'exercice, jamais « 12 » en dur.

| Avant | Après |
|---|---|
| « Centraliser l'exercice » | « Clore la comptabilité de 2026 » |
| « Centralisé » | « Comptabilité close » |
| « la personne qui centralise » | « la personne qui clôt la comptabilité » |
| « L'exercice n'a pas été centralisé : il reste 1 étape à faire. » | « La comptabilité n'a pas été close. Rien n'a été écrit. Il reste 1 étape à faire. » |
| « Dans la fenêtre de centralisation » | « Dans la fenêtre de clôture » |
| le tableau par journal | « Les totaux des journaux, arrêtés pour les 12 mois » |

**À confirmer par un expert-comptable** : les mots « clore la comptabilité » et « Comptabilité close » ; l'associé seul ; la phrase et le conseil sur les comptes qui ne se reportent pas ; les comptes 131 et 139 à l'écran ; « au journal » et « aux cahiers » pour la tenue, « système comptable » pour le référentiel ; l'ordre balance, liasse, dépôt, dossier.

## Maquette

`prototypes/prospera-prototype.html`, onglet « Fin d'exercice », à la suite de celle de STORY-1443, avec son banc d'essai. Son contrôle, `verifier()`, rend `[]`.

## Preuves attendues

Essais purs des phrases et de la liste ; essais de composants par état ; fautes volontaires ; images à 1280 et 360 ; parcours sur la vraie pile : clore, relire, rouvrir, rouvrir décembre, corriger, clore de nouveau, avec l'exercice suivant ouvert.
