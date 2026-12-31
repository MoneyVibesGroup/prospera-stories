# STORY-1266 : Le modèle de lettre de mission publié par la console — la route que `prospera-cabinet-service` sert à AP-52

Status: done — fiche écrite le 2026-12-09 par une sous-session du groupe C, **avant le code** ; livrée le 2026-12-09
(`prospera-cabinet-service` PR #11, fusionnée en rebase sur `dev` → `3d840cb`).

**Épic :** EPIC-268 (`epics-services-cabinet-2026-11-18.md`, lot M1, AP-52). **Points :** 3. **Rempart :** P5. **Lot :** 9
(plan §5.3, n° 8).
**Dépôt :** `prospera-cabinet-service` (dossier `modules/missions`, module Nest neuf `modele-de-base`).
**Débloque :** AP-52 (A : l'écran de la console, « après 1266 » au plan §3.2), STORY-1240 (missions clés en main, P5),
FE-144 amendée (le composeur lit les clauses du modèle).

**Sources :** `frontend-stories/AP-52.md` (maquette validée le 30/11, routes proposées, refus nommés, écarts 1 → 8) ;
EPIC-268, AP-52 AC-1 → AC-3 ; STORY-1089 (D-1089-9 : le modèle de base 2026.1 dans le code, la copie du cabinet, le port
`SourceDuModeleDeBase` « la console (AP-52) demain ») ; `prototypes/exemples/generer-modele-lettre-ap52.py`.

## Pourquoi

Le modèle de base de la lettre de mission (2026.1, dix clauses, vingt informations) est écrit dans le code de
`prospera-cabinet-service` depuis STORY-1089. Money Vibes ne peut ni le corriger ni le faire relire sans une
livraison, et la mention Q-SC-2 (« Aucun modèle de l'Ordre n'a été trouvé ») ne peut pas tomber. AP-52 donne à la
console l'écran qui modifie et publie ce modèle ; le service qui le lit sert la route, et chaque cabinet qui n'a pas
adapté sa copie reçoit la version en vigueur, sans rien changer aux lettres déjà envoyées ou signées.

## Décisions retenues par défaut (contestables)

- **D-1266-1 — `prospera-cabinet-service` sert la route, pas le catalogue** (même choix que D-1265-1, plan §5.3). Le
  BFF `admin-panel` relaie (**→ B**).
- **D-1266-2 — Les routes**, sous `/api/v1/admin/referentiels/modele-lettre-mission` : `GET` (en vigueur, programmée,
  brouillon et son nombre de changements, versions, les vingt informations connues et les sept obligatoires) ;
  `GET /versions/{version}` ; `PUT /brouillon` (les clauses, avec la `revision` lue) ; `DELETE /brouillon` ;
  `POST /versions` (`source`, `dateEffet`) ; `GET /versions/{version}/differences` ;
  `POST /versions/{version}/relecture` (`par`, `date`).
- **D-1266-3 — Les droits de la plateforme, lus dans `perms[]`** : lire = `catalog:read` ou `modele-lettre:publier` ;
  écrire = `modele-lettre:publier` ; sans : 403 `DROIT_INSUFFISANT`. La stratégie JWT projette désormais `perms`
  (elle ne le faisait pas : « aucune route plateforme ici »). Les routes de la console ne sont pas des routes du module
  `missions` : ni `@ExigeModule`, ni droit du manifeste, ni état publié ; un invariant dit lesquelles. **→ D** : le droit
  dans auth. **→ B** : recopie du droit au catalogue, relais du BFF.
- **D-1266-4 — La 2026.1 reste dans le code** ; les versions suivantes vont en base (`modele_lettre_versions`),
  **figées**.
- **D-1266-5 — Le numéro** : `AAAA.n`, l'année de la date d'effet, `n` = 1 + le plus grand de cette année (2026.1 →
  2026.2 ; la première de 2027 : 2027.1). Index unique : deux publications simultanées ⇒ 409 `CONFLIT_CONCURRENT`.
- **D-1266-6 — Publier** : date d'effet au plus tôt demain, une seule programmée à la fois, une source de 3 à 500
  caractères. Refus : `LETTRE_RIEN_A_PUBLIER`, `LETTRE_SANS_SOURCE`, `LETTRE_DATE_PASSEE`,
  `LETTRE_VERSION_DEJA_PROGRAMMEE`.
- **D-1266-7 — Un seul brouillon**, partagé, `revision` comme D-1265-7.
- **D-1266-8 — Les clauses se vérifient avec la règle du cabinet** (`verifierModeleDuCabinet`, STORY-1089) contre la
  version la plus récente : informations connues (`LETTRE_VARIABLE_INCONNUE`, qui la nomme), les sept obligatoires
  présentes (`LETTRE_VARIABLE_MANQUANTE`), clauses obligatoires ni retirées ni vides (`LETTRE_CLAUSE_OBLIGATOIRE`), pied
  de page inchangé et dernier (`LETTRE_PIED_VERROUILLE`), clés uniques, 1 à 30 clauses (`LETTRE_CLAUSE_INVALIDE`).
  Une clause gardée garde ce que la base dit d'elle (obligatoire, verrouillée, aide) ; une clause ajoutée est facultative.
  Intitulé (`nom`) de 1 à 80 caractères, titre de 0 à 80.
- **D-1266-9 — Les différences, en phrases** : clause ajoutée, retirée, déplacée ; intitulé, titre ou texte changé
  (le texte lu avec les informations entre accolades, « {client.nom} »). Chaque ligne : `chemin`, `phrase`, `avant`,
  `apres`.
- **D-1266-10 — La relecture (Q-SC-2)** : qui a relu (2 à 120 caractères) et quand (pas dans le futur), une fois par
  version (`LETTRE_DEJA_RELUE`) ; la 2026.1 se relit aussi. Relue, la version perd la note Q-SC-2 ; une nouvelle
  version naît « à relire » (AP-52, question 4).
- **D-1266-11 — Ce que lit le cabinet** : `SourceDuModeleDeBase.enVigueur()` devient une lecture (asynchrone) de la
  version dont la date d'effet est la plus récente au plus tard aujourd'hui. Un cabinet qui n'a pas adapté son modèle
  écrit ses lettres sur la base en vigueur ; celui qui l'a adapté garde sa copie et la version de base qu'elle cite
  (alerte et différences avec sa copie : hors périmètre, AP-52 écart 7). Une lettre fige la version de base à son envoi
  (STORY-1089, inchangé) : les lettres envoyées ou signées gardent la leur, un brouillon prend la version en vigueur à
  son envoi (AP-52, question 3).

> **Changé depuis, par AP-52** (points du PO tranchés le 25/12) : une révision est demandée à l'abandon et à la
> publication ; la relecture demande aussi `origine` (« Qui a relu, et comment ») ; l'état rend les différences du
> brouillon et le nombre de lettres par version ; les différences disent les libellés, plus les codes ; 49 informations
> au lieu de 20 (STORY-1286). Le pied de page se reformule, ses informations restent. La note Q-SC-2 est remplacée par la
> mention « Ce texte a été préparé par Prospera… », rendue avec les clauses d'un brouillon, relu ou non. L'écran :
> `frontend-stories/AP-52.md`.

## Critères d'acceptation

1. **Étant donné** un porteur de `catalog:read` **quand** il lit la route **alors** il voit la 2026.1 en vigueur, « à
   relire » avec la note Q-SC-2, les vingt informations et les sept obligatoires ; sans droit : 403
   `DROIT_INSUFFISANT` ; avec `catalog:read` seul, toute écriture : 403.
2. **Brouillon** : `PUT` revision 0 le crée ; une seconde avec 0 ⇒ 409 ; une information `{client.telephone}` inconnue ⇒
   422 `LETTRE_VARIABLE_INCONNUE` qui la nomme ; « Les honoraires (résumé) » retirée ⇒ `LETTRE_VARIABLE_MANQUANTE` ; la
   clause « Responsabilités » retirée ⇒ `LETTRE_CLAUSE_OBLIGATOIRE` ; le pied changé ⇒ `LETTRE_PIED_VERROUILLE`.
3. **Publier** : la clause « Durée » réécrite, source donnée, effet demain ⇒ 2026.2 programmée, « à relire » ; une seconde
   avant son effet ⇒ `LETTRE_VERSION_DEJA_PROGRAMMEE` ; sans source, date du jour, rien à publier ⇒ les refus nommés.
4. **Ce que lit le cabinet** : la veille, `GET /api/v1/cabinet/modele-lettre` d'un cabinet sans copie adaptée donne la
   2026.1 ; le jour de l'effet, la 2026.2 et ses clauses ; un cabinet qui a adapté sa copie garde ses clauses et sa
   version de base ; une lettre déjà figée garde `versionModeleDeBase` 2026.1.
5. **Différences** de la 2026.2 avec la 2026.1 : une ligne pour la clause « Durée » ; une clause ajoutée, une retirée,
   une déplacée en donnent chacune une.
6. **Relecture** : relue hier par « Expert-comptable relecteur » ⇒ plus de note Q-SC-2 pour cette version ; une seconde
   ⇒ `LETTRE_DEJA_RELUE` ; date future ⇒ refus ; version inconnue ⇒ 404 `LETTRE_VERSION_INTROUVABLE`.
7. **Invariants** : les routes de la console sont toutes sous `admin/referentiels/modele-lettre-mission`, gardées par le
   droit de la plateforme, et aucune ne réécrit une version publiée ; les routes du module `missions` restent celles du
   manifeste.

## Contrat (annoncé avant le code, journal de C « ⚠ Contrats »)

Sept routes neuves sous `/api/v1/admin/referentiels/modele-lettre-mission` (D-1266-2). Les routes du cabinet
(`/api/v1/cabinet/modele-lettre`, `…/informations`) gardent leur forme ; `base.version` y suit la version en vigueur.
Le manifeste `missions` ne change pas. Aucun topic. **→ D** : le droit `modele-lettre:publier` dans auth. **→ B** : relais
du BFF `admin-panel`, recopie du droit au catalogue.

## Hors périmètre

L'écran (AP-52, A), le relais (B), le droit (D) ; l'alerte d'un cabinet dont la copie adaptée cite une base plus
ancienne (AP-52, écart 7) ; le décompte des lettres par version de base (AP-52 §4, que l'écran affiche) ; la
notification des cabinets (D) ; l'import d'un texte Word ; FE-144 qui lit les clauses (A, avec C).

## Preuves attendues

Specs du domaine (vérification, différences, numéro, dates), du magasin (schéma réel, index unique), du service, du
contrôleur (vrais gardes, magasin doublé) et de la lecture par le cabinet (`ReglagesService` sur la base en vigueur) ;
invariants du socle étendus ; lint, `tsc`, build, suites unitaires entières. L'e2e sur MongoDB réel (Docker) n'est pas
rejoué : aucune dépendance, aucun Dockerfile ne change (§1.5).

## Preuves (2026-12-09, sans CI GitHub)

`prospera-cabinet-service` PR #11, SHA testé `6c6c979`, fusionné sur `dev` → `3d840cb`. Le dépôt n'a pas de workflow :
scripts de `package.json` joués sur le poste (Node 25, `npm ci --ignore-scripts`, Kafka doublé dans Jest), commentaire
« Preuves locales (sans CI GitHub) » sur la PR.
- `tsc --noEmit` 0 erreur ; `eslint --max-warnings 0` 0 ; `prettier --check` conforme ; `nest build` OK.
- Unitaires : 34 suites, 433 réussis, 5 sautés. E2e : `modele-de-base-console` 4/4 ; suites Mongo sautées sans
  `MONGODB_URI_TEST` (comme sur `dev`). Mutations à la main (date d'effet, version en vigueur) : rougissent.
- Écarts à la fiche : refus ajouté `LETTRE_VALEUR_HORS_LIMITES` (422, tailles des intitulés, titres et morceaux) ;
  `perms` projeté dans l'utilisateur courant du cabinet s'il est porté par le jeton ; module Nest à part
  (`ModeleDeBaseModule`), le manifeste du module missions ne change pas ; `SourceDuModeleDeBase.enVigueur()` devient
  asynchrone. Docker non utilisé.
