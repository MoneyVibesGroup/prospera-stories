# Story PRA-09 : L'Administration, première partie : bilan d'installation, rôles, données, essai

Status: done — 🏁 **2026-12-09** : `MoneyVibesGroup/prospera-app` **#9** (`dev` `9f9b9a5`) ; l'Administration (bilan d'installation, rôles et droits, données, essai) rendue comme la vue « Espace applicatif » du prototype cumulatif ; **maquette validée par l'utilisateur le 08/12/2026** (Artifact https://claude.ai/artifact/FEn4wbM4pYPJYJ3uqLoBgp, version `1796753280-d9f9`). tsc 0, lint 0, Vitest 35 fichiers / 441 tests, e2e Chrome 44 passés, 7 sautés, CI verte. Voir « Livraison » en bas de fiche. *(Créée le 2026-11-24, plan `coordination/PLAN-COQUE-EPIC-265-2026-11-24.md`.)*

**Epic :** EPIC-265 — Coque `prospera-app` · **Groupe :** C · **Semaine visée :** S5-S6 · **Points :** 5
**Dépôt :** `prospera-app` (dossier `src/modules/instance/`, pages `src/app/(app)/m/instance/`)
**API :** `platform-catalog-service` (`/api/instance/v1/…` : état publié, `essais/{organisationId}`,
`mises-en-service/{organisationId}`) ; `auth-service` (`/api/auth/v1/…` : rôles et droits de l'organisation) ; les
`actionsHorsGarde` des modules ouverts
**Spine :** AD-3, AD-6, AD-7, AD-14
**Dépend de :** PRA-06, PRA-07. **Débloque :** l'Administration, deuxième partie (PRA-15, nommée, sans fiche).

---

## User Story

**En tant qu'**administrateur ou DG d'une organisation cliente (ou prospect en essai),
**je veux** voir ce qui est installé et dans quel état, donner les rôles, et récupérer les données de chaque module
même quand il est suspendu,
**afin de** gérer mon instance sans appeler Money Vibes.

## Périmètre

**DANS le périmètre** (l'inventaire d'AD-14, sans ce qui attend l'agent et la centrale) :

0. **Maquette d'abord** : les quatre écrans ci-dessous ajoutés au prototype de la coque, republiés et **validés par
   l'utilisateur**. Critère « parcours facile » : un geste principal par écran.
1. **Le module d'écran `instance`** : dossier, `ecran.ts`, inscription au registre ; `instance` est toujours
   `EN_SERVICE` ; chaque entrée exige son droit `instance:*` (hors intersection).
2. **Bilan d'installation** : modules, état publié, santé, date de passage de chaque état, depuis la lecture et
   `mises-en-service/{organisationId}`.
3. **Rôles et droits** : les membres de l'organisation, leurs rôles, et l'attribution d'un droit. L'écran ne propose
   **que** les droits que la lecture déclare (`modules[].droits` des modules ouverts, et `instance:*`). Le refus
   `CONSENTEMENT_RESERVE_AU_DG` s'affiche par son message traduit.
4. **Données** : l'export et les états réglementaires **de chaque module** (ses `actionsHorsGarde`), dans tous les
   états que FR-43 ouvre (tous sauf `NON_INSTALLE`), `SUSPENDU` et `DESINSTALLE` compris.
5. **Pour le prospect** : le compte à rebours de l'essai et l'export pendant `ESSAI_TERMINE` (`essais/{organisationId}`).
6. **Renvoi vers la Reprise** : une entrée qui mène au module d'écran `reprise` (`/m/reprise/…`) par `lienVers`,
   absente tant que `reprise` n'est pas ouvert.
7. Les entrées sans objet sur la plateforme (planifier, revenir, fichier, support) **n'apparaissent pas** quand
   `instance.hebergement` vaut `PLATEFORME`.

**HORS périmètre** (PRA-15, quand l'agent et la centrale servent leurs routes) : mises à jour, dépôt de fichier,
tunnel de support, consentement, interrupteurs.

## Avant de coder

- Relever dans `auth-service` (`origin/dev`) les routes de rôles et de droits de tenant réellement servies et leur
  OpenAPI ; générer les types. Si l'attribution d'un droit `<code>:…` de tenant n'est pas servie, **ticket backend**
  au groupe qui tient `auth` (B), et l'écran rend l'attribution « bientôt » sans la simuler.

## Critères d'acceptation

| # | Critère | Preuve |
|:--:|---|---|
| AC-0 | Maquette publiée et validée | lien + journal |
| AC-1 | Un utilisateur sans droit `instance:*` ne voit pas l'Administration au menu, et `/m/instance` rend « accès non accordé » | Playwright |
| AC-2 | Le bilan d'installation montre l'état de chaque module tel que la lecture le rend | Playwright sur la vraie pile |
| AC-3 | L'écran des rôles ne propose aucun droit d'un module fermé | Vitest |
| AC-4 | L'export d'un module `SUSPENDU` reste atteignable depuis l'Administration ; celui d'un module `NON_INSTALLE` non | Vitest + Playwright |
| AC-5 | En `ESSAI_TERMINE`, le prospect voit la date d'effacement et peut exporter | Playwright |
| AC-6 | Sur la plateforme (`PLATEFORME`), les entrées planifier, revenir, fichier, support sont absentes | Vitest |
| AC-7 | `axe` sans erreur sur chaque entrée ; Integration Gate sur le vrai backend, sans mock | Playwright + axe |

## Fini quand

AC-0 → AC-7 prouvés, PR fusionnée, fiche à `done`, journal de C à jour (tickets ouverts nommés).

## Livraison (2026-12-09)

**Code :** `MoneyVibesGroup/prospera-app` **#9**, fusionnée en Rebase and merge ; `dev` = `9f9b9a5`. CI verte (lint, tsc, Vitest, build, budget).

**Maquette (AC-0) :** validée par l'utilisateur le **08/12/2026** : vue « Espace applicatif », entrée « Administration » sous « Réglages », quatre onglets (Bilan d'installation, Rôles et droits, Données, Essai) et le renvoi « Reprise des données ↗ ». Artifact https://claude.ai/artifact/FEn4wbM4pYPJYJ3uqLoBgp, version `1796753280-d9f9` ; reportée au prototype cumulatif de `main` à côté de la vue de PRA-08.

**Posé.**
- `src/modules/instance/` : `ecran.ts` (entrées `bilan` et `roles` avec `instance:bilan:consulter`, `donnees` et `essai` avec `instance:donnees:exporter`), `modele.ts` (pur : droits déclarés, montrés et proposés ; modules exportables ; onglets, sorties du site absentes sur `PLATEFORME`, essai en tête pour le prospect ; jours civils au fuseau de l'organisation ; plan d'ajout d'un droit, `PUT …/surcharge` pour un rôle système, `PATCH` pour un rôle composé ; refus connus), `api.ts` (auth-service par `creerClient("auth")`, export par le relais du moteur), `composants.tsx`, `icones.tsx`, `ecrans/` (cadre d'onglets, bilan, rôles et fenêtres, données, essai).
- Routes fines `src/app/(app)/m/instance/{page,bilan,roles,donnees,essai}` (sans layout : un seul layout sous `/m/`).
- Coque : `inventaireDe` / `useInventaire()`, `telecharger()` sorti d'`actions-hors-garde.tsx` (la barre d'actions ne se rend plus dans l'Administration : l'écran « Données » les rend), `toast` exporté du kit.
- Écritures (« Donner un droit », « Changer de rôle ») sous `<Ecriture code="instance" droit="instance:bilan:consulter">` ; exports jamais sous `<Ecriture>` (AD-7).
- Contrat : copie de l'OpenAPI d'auth-service → `contrat/auth/auth-service.openapi.json`, types `src/coque/api/types/auth-organisation.ts`.
- `e2e/ressemblance-administration.spec.ts` : l'Administration et la vue `app` du prototype dans le même état, côte à côte, à 1280 et 360 px ; se joue avec `PROTOTYPE_ADMINISTRATION=<chemin du prototype>`. Captures : `frontend-stories/captures/PRA-09/`.
- **Fichiers de A touchés, dits dans la PR** : `src/coque/i18n/messages/fr.json` (`modules.instance`), `outils/contrats/generer.mjs`, `contrat/README.md`, `src/coque/api/types/auth-organisation.ts` (généré), `src/coque/ui/sonner.tsx`.

### Preuves

| AC | Preuve |
|:--:|---|
| AC-0 | Maquette validée le 08/12/2026 (version `1796753280-d9f9`) ; journal de C. |
| AC-1 | `modele.test.ts` (menu) ; e2e : sans droit `instance:*`, `/m/instance` et `/m/instance/donnees` rendent « Accès non accordé », sans onglet. |
| AC-2 | e2e : chaque module installé avec son état (en service, préavis, suspendu, en installation, désinstallé), les 41 non installés derrière « Afficher ». **Sur la vraie pile : reporté à PRA-11**, comme PRA-07. |
| AC-3 | `modele.test.ts` + `ecrans.test.tsx` : aucun droit d'un module fermé montré ni proposé ; e2e : aucune puce `paiement:*`, la fenêtre n'en propose aucun, le refus `CONSENTEMENT_RESERVE_AU_DG` s'affiche traduit. |
| AC-4 | `modele.test.ts` + e2e : l'export de Paiement (`SUSPENDU`) télécharge par `/api/instance/v1/administration/{org}/exports/paiement?format=json` ; aucun pour un module `NON_INSTALLE`. |
| AC-5 | e2e : en `ESSAI_TERMINE`, « Vos données seront effacées le lundi 28 décembre 2026. » et l'export de chaque module. |
| AC-6 | `modele.test.ts` : planifier, revenir, fichier, support absents sur `PLATEFORME`, présents sur `SITE`. |
| AC-7 | e2e (Chrome) + axe WCAG 2.2 AA sur chaque écran, à 360 px aussi, fenêtre et refus compris. **Integration Gate sur le vrai backend : reportée à PRA-11.** |

**Chiffres :** tsc 0, lint 0, Vitest 35 fichiers / 441 tests, e2e Chrome 44 passés, 7 sautés, ressemblance 10/10, build vert, budget tenu.

### Écarts (dits dans la PR, aucun autre visible)

1. « Mis en service le … » absent du bilan : `mises-en-service/{org}` n'est lisible qu'avec `org:read` de plateforme → demande à B. **Servie le 10/12** (catalogue #144, `dev` `122485a`) : lisible par le membre qui détient `instance:bilan:consulter` ; à brancher.
2. Essai : ni date de début ni jauge (« Jusqu'au {date} ») : `essais/{org}` n'est pas lisible par le membre → demande à B. **Servie le 10/12** (catalogue #144, `dev` `122485a`) : lisible par le membre qui détient `instance:bilan:consulter` ; à brancher. Un essai prolongé dure jusqu'à 60 jours : le début ne se déduit pas.
3. Onglet « Reprise des données ↗ » absent tant que `reprise` n'est pas au registre (`lienVers` ne le résout pas).
4. Pas de « Grand livre », « Balance générale » ni « Déclarations déposées » : aucun descripteur ne déclare encore d'état réglementaire.
5. Texte des badges un cran plus sombre (contraste AA exigé par axe).
6. Notifications par le kit (sonner), et non le `.toast` du prototype.
7. Espacements verticaux à quelques pixels près (haut des cartes, environ 4 px).
- Q-PO, défaut appliqué : pas de droit `instance:roles:*` ; « Rôles et droits » et ses deux écritures exigent `instance:bilan:consulter`.

### Ce que PRA-10, PRA-11 et PRA-15 doivent savoir

- `useInventaire()` donne tous les modules (non installés compris) : réservé à l'Administration ; le menu reste sur la lecture filtrée.
- Un module qui déclare un état réglementaire (`actionsHorsGarde`, `sorte: "reglementaire"`) paraît seul dans « Données ».
- PRA-11 : jouer AC-2 et l'Integration Gate d'AC-7 sur la vraie pile.
