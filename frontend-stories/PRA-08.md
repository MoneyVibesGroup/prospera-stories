# Story PRA-08 : L'habillage, l'accueil et le contrat des emplacements

Status: done — 🏁 **2026-12-08** : `MoneyVibesGroup/prospera-app` **#8** (`dev` `7ca78d8`) ; la coque reprend l'« Espace applicatif » du prototype cumulatif (barre latérale et barre du haut de l'app du cabinet), ruban « Mode démo » de PRA-07 monté ; Artifact https://claude.ai/artifact/FEn4wbM4pYPJYJ3uqLoBgp, version `1796773353-f176`. tsc 0, lint 0, Vitest 33 fichiers / 410 tests, e2e 29 passés (Chrome + axe), 12 mutations rouges, CI verte ; **budget de `/accueil` rebasé, à confirmer**. Voir « Livraison » en bas de fiche. *(Créée le 2026-11-24, plan `coordination/PLAN-COQUE-EPIC-265-2026-11-24.md`.)*

**Epic :** EPIC-265 — Coque `prospera-app` · **Groupe :** C · **Semaine visée :** S5 · **Points :** 3
**Dépôt :** `prospera-app` (dossiers `src/coque/habillage/`, `src/coque/emplacements/`, `src/app/(app)/accueil/`)
**Spine :** AD-13, AD-16
**Dépend de :** PRA-06. **Débloque :** les tuiles d'accueil de PRA-10 et des modules suivants.

---

## User Story

**En tant qu'**organisation cliente,
**je veux** retrouver ma marque (nom, logo, couleurs, langue) et un tableau de bord où chaque module installé dépose
ses tuiles,
**afin que** la coque soit la mienne sans qu'une ligne de code ne dépende de ma verticale.

## Périmètre

**DANS le périmètre :**

0. **Maquette d'abord** : l'accueil (vide, puis avec deux tuiles fictives de tailles S et M) ajouté au prototype de
   la coque (`prototypes/prospera-app-prototype.html`, créé en PRA-03), republié et **validé par l'utilisateur**.
1. **L'habillage** depuis `accueil` de la lecture : `marque`, `logoUrl` (même origine seulement), `couleurs`
   (`primaire`, `secondaire`, validées par un schéma zod hexadécimal), `langue`. Les couleurs ne se posent **que** sur
   les jetons sémantiques du design system. Avant la connexion : marque Prospera (et marque d'essai si `ESSAI`).
2. **Le contrat d'emplacement** (AD-16) : l'hôte déclare l'emplacement et le type de ses props (des identifiants
   seulement) ; la coque rend chaque contribution dans une frontière d'erreur et un `Suspense`, triée par `ordre`,
   filtrée par son droit et par l'ouverture de son module ; sans contribution ouverte, `<EmplacementVide raison>`,
   distinct de tout « 0 ».
3. **L'accueil** `/accueil` = l'emplacement `accueil`, où chaque module ouvert dépose ses tuiles (`taille` S, M ou
   L), sur une grille qui tient dès 360 px.

**HORS périmètre :** les tuiles métier elles-mêmes (chaque module les apporte).

## Critères d'acceptation

| # | Critère | Preuve |
|:--:|---|---|
| AC-1 | Une couleur invalide (`red`, `#12`, `url(...)`) est ignorée, la couleur Prospera reste | Vitest |
| AC-2 | Un `logoUrl` d'une autre origine n'est pas chargé | Vitest |
| AC-3 | Une contribution qui lève une erreur n'empêche pas les autres tuiles de s'afficher | Testing Library |
| AC-4 | Une contribution d'un module fermé, ou sans le droit de l'utilisateur, n'est pas rendue | Vitest |
| AC-5 | Sans aucune contribution ouverte, l'accueil rend `<EmplacementVide>` avec sa raison | Testing Library |
| AC-6 | L'accueil tient à 360 px sans défilement horizontal, conforme à la maquette, `axe` sans erreur | Playwright + axe |
| AC-7 | Le test anti-verticale de PRA-01 reste vert | CI |

## Fini quand

AC-0 → AC-7 prouvés, PR fusionnée, fiche à `done`, journal de C à jour.

## Livraison (2026-12-08)

**Code :** `MoneyVibesGroup/prospera-app` **#8**, fusionnée en Rebase and merge ; `dev` = `7ca78d8`. CI verte (lint, tsc, Vitest, build, budget, e2e).

**Maquette :** validée par l'utilisateur le 08/12, sous condition de continuité : la coque reprend l'« Espace applicatif » du prototype cumulatif (vue `app`), donc la barre latérale et la barre du haut de l'app du cabinet. L'accueil de PRA-08 y est mis à sa place (bonjour, puis « Tableau de bord » et ses tuiles ; ruban « Mode démo » sous PROSPERA quand la démo est active ; au téléphone, titre sur une ligne sans sous-titre). La planche « Coque · accueil et habillage » garde les variantes. Artifact https://claude.ai/artifact/FEn4wbM4pYPJYJ3uqLoBgp, version `1796773353-f176` (onglets de PRA-07, de FE-179 et de PRA-09 intacts).

**Posé.**
- `src/coque/habillage/` : `habillage.ts` (pur : couleurs `#RRGGBB` par un schéma `zod/mini`, logo de la même origine seulement, jetons), `crochets.ts` (`useHabillage`, `useAppliquerJetons` : `--primary`, `--primary-foreground`, `--ring`, `--secondary`, `--secondary-foreground` de `<html>`, jamais `--sidebar-*`), `coquille.tsx` (structure et classes d'`app-sidebar.tsx`, `app-shell.tsx`, `app-header.tsx` et `user-menu.tsx` du cabinet : logo PROSPERA, ruban de PRA-07, carte de l'organisation, sections Organisation / Modules / Réglages, entrée active brun foncé à bordure et icône orange, pied « Organisation active » + version ; barre du haut avec tiroir < 1024 px, `<PrefixeModeDemo className="lg:hidden" />`, cloche, menu du compte léger sans Radix).
- `src/coque/emplacements/` : `contributions.ts` (pur : modules ouverts, droit présent, tri), `emplacement.tsx` (`<Emplacement nom props disposition>`, une frontière d'erreur et un `Suspense` par tuile, `<EmplacementVide raison>`), `tuiles.tsx` (`TuileEnErreur` avec « Réessayer » qui recharge le code de la seule tuile en panne, `TuileIndicateur`, `EnteteTuile`).
- `src/app/(app)/accueil/` : le bonjour (date au fuseau de l'organisation, nom de la marque) puis l'emplacement `accueil`.
- `e2e/ressemblance.spec.ts` : la coque et la vue `app` du prototype dans le même état, côte à côte, à 1280 et 360 px (tiroir fermé puis ouvert) ; se joue avec `PROTOTYPE_COQUE=<chemin du prototype>`. Captures : `frontend-stories/captures/PRA-08/`.
- **Fichiers de A touchés, dits dans la PR** : `src/coque/menu/menu.tsx` (ne garde que `useMenu()`), `src/coque/garde/matrice.test.tsx`, `src/coque/ui/icones.ts` (neuf) et `src/coque/ui/index.ts`, `src/coque/i18n/messages/fr.json`, `src/app/layout.tsx` (`<ZoneBandeaux />` passe dans la coquille). De PRA-07 : `e2e/bandeaux.spec.ts` (4 `fixme` levés).

### Preuves

| AC | Preuve |
|:--:|---|
| AC-1 | `habillage.test.ts` : `red`, `#12`, `url(...)` ignorées, la couleur Prospera reste ; les jetons ne touchent jamais `--sidebar-*`. |
| AC-2 | `habillage.test.ts` + `coquille.test.tsx` : logo d'une autre origine, `//hôte`, `data:`, `javascript:` jamais chargés. |
| AC-3 | `emplacement.test.tsx` : une tuile qui lève n'empêche pas les autres ; « Réessayer » recharge le code de la tuile en panne. |
| AC-4 | `contributions.test.ts` : module fermé ou droit absent, rien de rendu. |
| AC-5 | `emplacement.test.tsx` : `aucun-module`, `aucun-droit`, `lecture-indisponible`, jamais un « 0 ». |
| AC-6 | e2e (Chrome) + axe : `/accueil` à 360 px sans défilement horizontal, sans violation ; ressemblance avec la vue `app` du prototype à 1280 et 360 px. |
| AC-7 | Le test anti-verticale de PRA-01 reste vert (CI). |

**Chiffres :** tsc 0, lint 0, Vitest 33 fichiers / 410 tests, e2e 29 passés / 4 sautés (pile seulement), build vert. **AC-5 de PRA-07** : ruban monté, ses 4 e2e verts.

**Mutations** (violation posée, rouge constaté, retirée) : **12 rouges** : couleur courte acceptée, logo d'une autre origine chargé, module fermé rendu, droit ignoré, ordre ignoré, raison toujours `aucun-module`, pas de frontière par tuile, « Réessayer » qui ne recharge pas, jetons jamais retirés, couleur du client sur la barre latérale, Administration parmi les modules, pastille à la couleur du client.

### Écarts

- **Budget de `/accueil` rebasé, à confirmer** : 195 140 octets gzip mesurés (14 fichiers), budget 214 655 (mesure + 10 %) ; `dev` était à 174 626. Déjà repris : `zod` → `zod/mini` (−9 Ko), menu Radix → menu léger (−30 Ko), plus de `Button` du kit.
- Écarts de contenu avec la vue `app` (aucun de mise en page) : menu de l'organisation (Accueil, Administration) et non celui du cabinet ; ni nom ni initiales de l'utilisateur (« Bonjour », « Mon compte ») tant que la lecture ne les porte pas ; pas de chiffres au bonjour ; la cloche sans pastille (aucune notification n'existe encore). Police : la coque suit le design system (Inter), le prototype retombe sur `system-ui`.
- Q-PO, défauts appliqués : la navigation garde l'orange Prospera (FE-023) ; `instance` devient « Administration » sous « Réglages » ; « Bonjour » sans nom ; icône générique pour un module ; `<ZoneBandeaux />` rendue par la coquille, en tête du `<main>` (focusable, `tabIndex=0`, pour axe).

### Ce que PRA-10 et les modules doivent savoir

- Une tuile d'accueil se déclare dans les `contributions` du descripteur (`emplacement: "accueil"`, `droit`, `ordre`, `taille`) ; ses props ne portent que des identifiants. `TuileIndicateur` et `EnteteTuile` sont offerts.
- Les icônes lucide passent par `@/coque/ui` (`icones.ts`).
