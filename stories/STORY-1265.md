# STORY-1265 : Les exigences des banques publiées par la console — la route que `bilan-service` sert à AP-50

Status: done — fiche écrite le 2026-12-09 par une sous-session du groupe C, **avant le code** ; livrée le 2026-12-09
(`bilan-service` PR #219, fusionnée en rebase sur `dev` → `c7d6d1d`).

**Épic :** EPIC-266 (`epics-services-cabinet-2026-11-18.md`, lot F1, AP-50). **Points :** 3. **Rempart :** R4. **Lot :** 9
(plan §5.3, n° 7).
**Dépôt :** `bilan-service` (module `financement`, dossier `exigences`).
**Débloque :** AP-50 (A : l'écran de la console, « après 1265 » au plan §3.2), par le relais du BFF `admin-panel` (B).

**Sources :** `frontend-stories/AP-50.md` (maquette validée le 30/11, routes proposées, refus nommés, écarts 1 → 9) ;
EPIC-266, AP-50 AC-1 → AC-10 (amendement du 21/11) ; STORY-1085 (le port `SourceDesExigencesBancaires`, D-1085-1 → 4,
la version 1.0 publiée par bilan, D-L8-3) ; STORY-1105 (un dossier garde la version lue à l'ajout de la banque).

## Pourquoi

Le cabinet lit ce que chaque banque exige dans la version 1.0 que `bilan-service` porte dans son code depuis STORY-1085.
Money Vibes ne peut rien y changer sans une livraison : une validité, une décote, une banque de plus. AP-50 donne à la
console l'écran qui modifie et publie ces exigences ; il lui faut une route. Le plan (§5.3) la met là où la donnée est
lue : `bilan-service` sert le brouillon, la publication datée et sourcée, les différences et la relecture, et le dossier
de financement lit la version en vigueur sans changer d'appel.

## Décisions retenues par défaut (contestables)

- **D-1265-1 — `bilan-service` sert la route, pas le catalogue.** AP-50 (écart 1) demandait au catalogue (B) un type de
  référentiel « données » ; le plan §5.3 confie la route à C, dans le service qui lit la donnée. Le catalogue n'est pas
  touché ; le BFF `admin-panel` relaie (**→ B**).
- **D-1265-2 — Les routes**, sous `/api/v1/admin/referentiels/exigences-bancaires-uemoa` :
  `GET` (en vigueur, programmée, brouillon et son nombre de changements, liste des versions) ; `GET /versions/{version}`
  (le contenu d'une version) ; `PUT /brouillon` (le contenu entier : exigences, banques, garanties, seuils, avec la
  `revision` lue) ; `DELETE /brouillon` ; `POST /versions` (`source`, `dateEffet` : publie le brouillon) ;
  `GET /versions/{version}/differences` (avec la précédente) ; `POST /versions/{version}/relecture` (`banque`, `date`).
- **D-1265-3 — Les droits de la plateforme, lus dans `perms[]` du jeton** (patron de `parrainage:gerer`, STORY-1208) :
  lire = `catalog:read` ou `exigences-bancaires:publier` ; écrire = `exigences-bancaires:publier`. Sans le droit : 403
  `DROIT_INSUFFISANT` (le droit nommé dans `details`). Ces droits ne sont donnés qu'aux rôles de la plateforme : pas de
  porte d'organisation en plus. **→ D** : ajouter `exigences-bancaires:publier` aux droits de la plateforme d'auth
  (administrateur plateforme et opérateur catalogue). **→ B** : recopie de `permission.enum.ts`, relais du BFF.
- **D-1265-4 — La 1.0 reste dans le code** (publiée le 01/12, D-L8-3) ; les versions suivantes vont en base
  (`exigences_bancaires_versions`), **figées** : aucune route ne réécrit une version publiée.
- **D-1265-5 — Le numéro** : la dernière version publiée, mineur + 1 (1.0 → 1.1 → 1.2). Index unique sur le numéro :
  deux publications simultanées ⇒ une seule passe, l'autre 409 `CONFLIT_CONCURRENT`.
- **D-1265-6 — Publier** : date d'effet **au plus tôt demain** (horloge de référence), une seule version programmée à la
  fois, une source de 3 à 500 caractères pour toute la publication (AP-50, questions 3 et 5). Refus :
  `EXIGENCES_RIEN_A_PUBLIER` (aucun brouillon, ou identique à la version en vigueur ou programmée),
  `EXIGENCES_SANS_SOURCE`, `EXIGENCES_DATE_PASSEE`, `EXIGENCES_VERSION_DEJA_PROGRAMMEE`. La publication efface le
  brouillon.
- **D-1265-7 — Un seul brouillon**, partagé par les opérateurs ; il part de la version la plus récente (programmée,
  sinon en vigueur) que l'écran envoie modifiée. `revision` : 0 pour le créer, puis celle lue ; une autre ⇒ 409
  `CONFLIT_CONCURRENT` (deux opérateurs n'écrasent pas l'un l'autre).
- **D-1265-8 — Le contenu se vérifie entier** (au `PUT` et à la publication) : codes uniques, groupes, profils, règles
  par relation et conditions de STORY-1085 ; libellé de 3 à 300 caractères ; `validiteMois` nul ou de 1 à 60 ; banques
  aux codes uniques, chacune avec des exigences connues ; garanties aux types uniques, décote de 0 à 100 ou formule
  `PATRIMOINE` ; seuils : les 13 de la 1.0, nombres de 0 à 1 000. La banque générique `UEMOA_GENERIQUE` reste,
  générique, seule de son espèce : sinon `EXIGENCES_BANQUE_GENERIQUE`. Toute autre faute : `EXIGENCES_VALEUR_HORS_LIMITES`
  avec le chemin de la valeur. **Seuils propres à une banque** (AP-50 §5, « Fixer pour cette banque ») : un champ
  facultatif `seuils` par banque, des clés de la générique ; absent, la banque reprend la générique.
- **D-1265-9 — Les différences, en phrases** (AP-50 §1) : banque ajoutée ou retirée, pièce ajoutée ou retirée d'une
  banque, exigence ajoutée, retirée ou changée (libellé, bloquante, profils, règle d'une relation, condition, validité),
  décote d'une garantie, seuil de la générique ou d'une banque. Chaque ligne : `chemin`, `phrase`, `avant`, `apres`.
- **D-1265-10 — La relecture** (AP-50 §6, question 4) : une banque (2 à 120 caractères) et une date (pas dans le futur),
  une seule fois par version (`EXIGENCES_DEJA_RELUE`), qui la note et quand. La 1.0 se relit aussi. Une version relue
  perd la mention « à relire par une banque » ; une nouvelle version naît « à relire ». *Remplacée par l'amendement 2 du 24/12 :
  une relecture par banque.*
- **D-1265-11 — La lecture par le dossier ne change pas d'appel** : le port `SourceDesExigencesBancaires` (`enVigueur`,
  `lire`) lit la 1.0 du code et les versions en base ; la version programmée n'est jamais en vigueur avant sa date ; un
  dossier garde la version lue à l'ajout de la banque (STORY-1105, inchangé).
- **D-1265-12 — La trace** : la version porte qui l'a publiée et quand, sa source ; le brouillon, qui l'a modifié et
  quand ; la relecture, qui l'a saisie et quand.

## Amendement du 2026-12-24 (AP-50, `bilan-service` #248, non fusionnée au moment d'écrire)

- **D-1265-3, précisé** : le droit est porté par l'administrateur plateforme seul (Q-B-L8-6 ; il n'y a pas d'« opérateur catalogue »).
- **D-1265-8, étendu** : une banque peut avoir ses réglages d'une pièce de sa liste (`propres`) et ses décotes (`decotes`), comme ses `seuils` ;
  absents, elle reprend la générique, qui n'en porte jamais. Une valeur propre sur une pièce qu'elle ne demande pas :
  `EXIGENCES_PIECE_NON_DEMANDEE`. Chaque seuil a ses bornes (plus « 0 à 1 000 »), « de » reste sous « à » pour les apports, et le
  refus rend `details: {chemin, min, max}`. Tant que le nom d'une pièce contient « de moins de N mois », sa validité ne change pas :
  `EXIGENCES_LIBELLE_PORTE_LA_DUREE`.
- **D-1265-9, étendu** : l'état rend `brouillon.differences`, avec des libellés au lieu des codes ; une différence de la générique porte
  `touche` et `garde` (les banques qui la reprennent, celles qui ont la leur).
- **D-1265-6 et D-1265-7, étendus** : `POST /versions` accepte la `revision` relue (autre : 409 `CONFLIT_CONCURRENT`) ; une révision ne
  ressert jamais, même après un abandon ou une publication.
- **D-1265-10, étendu** : la relecture rend qui l'a saisie et quand.

## Amendement 2 du 2026-12-24 (AP-50, arbitrage e du PO, contrat de C ; code posé sur `bilan-service` #249, non fusionné au moment d'écrire)

- **D-1265-10, remplacée : une relecture par banque.** Elle ne couvre que la liste de la banque qui a relu, dans la version relue.
  `POST /versions/{version}/relecture` : `{banque, date, origine}`. `banque` est le **code** d'une banque de la version, jamais la
  générique, qui ne se relit pas ; `origine` dit qui a confirmé et comment (3 à 500 caractères, obligatoire). Valeur fautive ou
  absente : 422 `EXIGENCES_VALEUR_HORS_LIMITES`, `details.chemin` = `banque`, `date` ou `origine`. La même banque une seconde fois : 409
  `EXIGENCES_DEJA_RELUE`, `details` = `{version, banque}`.
- **La console** rend par version `relectures[]` (`banque`, `nom`, `date`, `origine`, `saisiePar`, `saisieLe`) et `banquesARelire[]`
  (`code`, `nom`, sans la générique). `relecture`, `aRelire` et `mention` n'y sont plus.
- **Le dossier du cabinet** (`GET …/exigences`) : `banques[]` reçoit `generique`, `aRelire` et `relueLe` (la date de la banque, ou
  `null`). `referentiel.versions[].aRelire` reste, vrai si une banque rendue garde cette version sans l'avoir relue (la générique compte
  comme non relue) ; `mention` disparaît. Ni l'origine ni l'opérateur n'y sortent.
- **Rangement** : collection neuve `exigences_bancaires_relectures_par_banque`, index unique `{version, banque}`. L'ancienne garde en base
  un index unique sur `version` ; ses relectures, sans origine, ne se lisent plus. Rien à migrer.
- **D-1265-2, D-1265-6 et D-1265-7 : la révision est obligatoire.** `DELETE /brouillon?revision=N` et `POST /versions` (`revision`) :
  absente, vide, répétée ou non numérique, 400. Brouillon réécrit, publié ou abandonné entre-temps : 409 `CONFLIT_CONCURRENT`, rien
  n'est effacé ni publié. À l'abandon, le 409 vient de l'écriture elle-même. Publier sans brouillon rend donc `CONFLIT_CONCURRENT` ;
  `EXIGENCES_RIEN_A_PUBLIER` reste pour un brouillon identique à la version en vigueur.

## Amendement 3 du 2026-12-25 (STORY-1356, contrat approuvé par C et B ; code posé sur `bilan-service` #252, non fusionné au moment d'écrire)

- **D-1265-10, complétée : une relecture notée par erreur s'annule.** `POST /versions/{version}/relecture/annulation` :
  `{banque, saisieLe, motif}`, droit `exigences-bancaires:publier`, 201 = la version. `saisieLe` est la valeur lue dans `relectures[]`, telle
  quelle : seule la relecture vue s'annule. La banque redevient « à relire » dans cette version, en vigueur, programmée ou remplacée, et
  peut être relue ; contenu, numéro, dates, statut et brouillon ne bougent pas.
- **Refus**, dans l'ordre : 403 `DROIT_INSUFFISANT` ; 404 `VERSION_INTROUVABLE` ; 422 `EXIGENCES_VALEUR_HORS_LIMITES`
  (`details.chemin` = `banque`, `saisieLe` ou `motif`, 3 à 500 caractères) ; 409 `EXIGENCES_RELECTURE_ABSENTE` (plus de relecture en cours,
  ou aucune n'a jamais été notée) ; 409 `EXIGENCES_RELECTURE_CHANGEE` (annulée, puis notée de nouveau). `annuleePar` ou `annuleeLe` dans le
  corps : 400 ; l'auteur vient du jeton, la date du service.
- **La console** reçoit en plus, par version, `relecturesAnnulees[]` : les champs de la relecture, puis `motif`, `annuleePar`, `annuleeLe` ; la plus
  récemment annulée d'abord. Le dossier du cabinet n'en dit rien : il relit ce qu'il lisait avant la relecture.
- **Rangement** : collection neuve `exigences_bancaires_relectures_annulees`, où l'on ajoute sans modifier ni effacer, index unique
  `{version, banque, le}`. Le retrait et la trace s'écrivent dans une seule transaction.

## Critères d'acceptation

1. **Étant donné** un porteur de `catalog:read` **quand** il lit la route **alors** il voit la 1.0 en vigueur (« à relire
   par une banque »), aucune programmée, aucun brouillon ; sans aucun des deux droits : 403 `DROIT_INSUFFISANT`.
2. **Étant donné** un porteur de `catalog:read` seul **quand** il écrit le brouillon, publie ou relit **alors** 403.
3. **Brouillon** : `PUT` avec `revision` 0 le crée (revision 1) ; une seconde écriture avec la revision 0 ⇒ 409 ; la
   lecture donne son nombre de changements avec la version de départ.
4. **Contenu** : retirer la banque générique, lui ôter `generique`, ou en déclarer une seconde ⇒
   `EXIGENCES_BANQUE_GENERIQUE` ; une validité de 0 ou 61 mois, une décote de 101 %, une exigence de banque inconnue, un
   code en double, un seuil manquant ou négatif ⇒ `EXIGENCES_VALEUR_HORS_LIMITES` avec le chemin.
5. **Publier** : la validité de l'attestation CNSS passée de 3 à 6 mois, source donnée, effet demain ⇒ la version 1.1,
   programmée, « à relire » ; le brouillon a disparu ; une seconde publication avant son effet ⇒
   `EXIGENCES_VERSION_DEJA_PROGRAMMEE` ; sans source, date du jour, brouillon absent ou identique ⇒ les refus nommés.
6. **En vigueur** : la veille de sa date d'effet, le dossier lit la 1.0 ; le jour même, la 1.1 (`enVigueur`) ; `lire('1.0')`
   et `lire('1.1')` rendent chacune la sienne ; une version inconnue ⇒ `null` (rien ne change pour STORY-1085).
7. **Différences** : celles de la 1.1 avec la 1.0 = une ligne, « La validité de « Attestation CNSS » passe de 3 mois à
   6 mois. » ; une banque ajoutée, une décote et un seuil changés en donnent chacun une.
8. **Relecture** : « BOA Togo », hier ⇒ la version n'est plus « à relire » ; une seconde ⇒ `EXIGENCES_DEJA_RELUE` ; une
   date future ⇒ `EXIGENCES_VALEUR_HORS_LIMITES` ; une version inconnue ⇒ 404 `VERSION_INTROUVABLE`. *(Remplacé par 10.)*
9. **Figée** : aucune route ne réécrit le contenu d'une version publiée (balayage des routes du contrôleur).
10. **Relecture par banque** (amendement 2) : BOA Togo relit la 1.0 ⇒ BOA n'est plus « à relire », Orabank et Ecobank le restent ;
    Orabank relit ensuite la même version ; BOA une seconde fois ⇒ `EXIGENCES_DEJA_RELUE` ; un nom au lieu du code, la générique, une date
    future, une origine absente ou trop courte ⇒ 422 avec le chemin.
11. **Le dossier** (amendement 2) : une demande chez Orabank (relue) et Ecobank (non relue) rend la date pour la première, `null` pour la
    seconde, et la version « à relire » ; l'origine et l'opérateur n'apparaissent nulle part dans la réponse.
12. **Abandon** (amendement 2) : à la révision lue ⇒ effacé ; réécrit par un autre, déjà publié ou déjà abandonné ⇒ 409, rien n'est
    effacé ; sans révision valable ⇒ 400.
13. **Annulation** (amendement 3) : BOA annulée ⇒ de nouveau « à relire », sa relecture entière dans `relecturesAnnulees`, les autres banques
    inchangées ; relue puis annulée encore ⇒ deux annulations lisibles ; deux annulations à la fois ⇒ une 201, une 409, une seule trace ;
    la trace ne s'écrit pas ⇒ la relecture reste.

## Contrat (annoncé avant le code, journal de C « ⚠ Contrats »)

Sept routes neuves sous `/api/v1/admin/referentiels/exigences-bancaires-uemoa` (D-1265-2), leurs DTO et leurs refus,
au snapshot OpenAPI de `bilan-service`. Le port de lecture et les routes du dossier ne changent pas. Aucun topic.
**→ D** : le droit `exigences-bancaires:publier` dans auth (D-1265-3). **→ B** : relais du BFF `admin-panel` et recopie
du droit dans `permission.enum.ts` du catalogue.

## Hors périmètre

L'écran (AP-50, A), le relais du BFF (B), le droit dans auth (D) ; la notification des cabinets quand une exigence
change ; l'import d'un fichier ; l'historique des relectures (une seule en cours par banque et par version) ; les règles de
crédibilité des hypothèses (STORY-1111, non éditables).

## Preuves attendues

Specs du domaine (vérification du contenu, différences, numéro, dates), du magasin (schéma réel, index unique), du
service (brouillon, publication, relecture, en vigueur) et du port ; e2e de la route (Supertest, vrais gardes, modèles
doublés) : droits, refus, parcours « modifier, publier, relire » ; snapshot OpenAPI régénéré ; lint, typecheck, build,
suites unitaires et e2e entières ; mutations à la main sur les règles. Sans pile Docker : aucune dépendance, aucun
module de démarrage ni Dockerfile ne change (§1.5).

## Preuves (2026-12-09, sans CI GitHub)

`bilan-service` PR #219, rebasée sur `dev` après STORY-1230 (`f0b21da`), SHA testé `37f37c3`, fusionnée → `c7d6d1d`.
Étapes du workflow `ci.yml` jouées sur le poste (Node 25, `npm ci --ignore-scripts`, Kafka doublé dans Jest), voisins
`PROSPERA_STORIES` et `PROSPERA_PLATEFORME` (étiquette `garde-etat-publie-v1`) fournis ; commentaire « Preuves locales
(sans CI GitHub) » sur la PR.
- `npm run openapi:snapshot` : `openapi.json` régénéré. Lint (`--max-warnings 0`, tas de 6 Go) : 0 problème. `tsc` : 0
  erreur. `nest build` : OK.
- Unitaires : 418 suites, 15 519 réussis, 6 sautés. Au premier passage, 415 suites étaient vertes. Les 3 autres
  (bornes de temps, chargement) étaient rouges à cause de la charge du poste ; elles sont vertes au rejeu (165/165).
- E2e : 54 suites. 46 étaient vertes au premier passage ; les 8 autres sont vertes au rejeu (1 757/1 757). La
  suite `exigences-console` est verte (5/5).
- Job « vrai MongoDB » (`test/mongo/*.mongo-spec.ts`) non joué : pas de MongoDB local, Docker non pris. La PR ne touche
  pas `test/mongo`.
- Un premier essai a été fait sur un arbre en CRLF (autocrlf du poste). Il a cassé des comparaisons de texte. L'arbre a
  été normalisé en LF, comme sur le runner.
- Écarts à la fiche : invariant dossier-scope porté à 41 contrôleurs (le nouveau, hors `modules/bilan`, n'est pas
  niché) ; `seuils` propres facultatifs par banque ; `perms` projeté dans l'utilisateur courant s'il est porté. Docker
  non utilisé.
