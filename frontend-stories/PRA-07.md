# Story PRA-07 : Les bandeaux, `<Ecriture>`, les actions hors garde, `<ProtectionObjet>` et la marque d'essai

Status: done — 🏁 **2026-12-08** : `MoneyVibesGroup/prospera-app` **#7** (`dev` `fb6525e`) ; maquette « Coque · bandeaux et essai » **validée par l'utilisateur le 2026-12-08** (ruban « Mode démo » sous PROSPERA, préfixe « Mode démo · » du titre sur téléphone, bandeaux rouge, ambre et orange ; Artifact https://claude.ai/artifact/FEn4wbM4pYPJYJ3uqLoBgp, version `1796747456-0e80`). tsc 0, lint 0, Vitest 29 fichiers / 362 tests, e2e 20/20 (Chrome + axe), build vert, budget tenu, CI verte ; 24 mutations rouges. **AC-5 : le ruban attend la barre latérale de PRA-08** (e2e en `fixme`). Voir « Livraison » en bas de fiche. *(Créée le 2026-11-24, plan `coordination/PLAN-COQUE-EPIC-265-2026-11-24.md`.)*

**Epic :** EPIC-265 — Coque `prospera-app` · **Groupe :** C · **Semaine visée :** S5 · **Points :** 5
**Dépôt :** `prospera-app` (dossiers `src/coque/bandeaux/`, `src/coque/espace/`)
**Spine :** AD-7, AD-12, AD-15 (copie de `seuils-fraicheur@1`), AD-25
**Dépend de :** PRA-05 ; maquette des bandeaux validée en PRA-03. **Débloque :** PRA-09, PRA-10.

---

## User Story

**En tant qu'**utilisateur (ou administrateur, ou DG),
**je veux** voir le bon avertissement au bon moment (essai qui se termine, préavis, lecture seule, module suspendu…)
et ne jamais me voir offrir une écriture que l'état refuse,
**afin de** savoir ce qui se passe sans le deviner, et sans tomber sur un refus après avoir saisi.

## Périmètre

**DANS le périmètre :**

1. **Les bandeaux, rendus par la coque seule** (un module n'en rend jamais), selon la table d'AD-7 : compte à
   rebours de l'essai, essai terminé, préavis, lecture seule, module suspendu, installation en cours, santé dégradée,
   instance gelée, version figée, changement à venir, mise à jour annoncée (avec l'avertissement `AVEC_PERTE`),
   retour arrière en cours. Destinataires : « administrateurs » = détenteurs de `instance:bilan:consulter` ; « DG » =
   `utilisateur.estDG`. Dates au fuseau de l'organisation, « maintenant » de `useMaintenant()` (PRA-05).
2. **`<Ecriture code>`** : masque ou désactive l'action quand `peutEcrire` est faux. Toute action d'écriture porte en
   plus son droit nommé (`useDroit`).
3. **Les actions hors garde** : `actionsHorsGarde` du descripteur (export, état réglementaire) rendues par la coque,
   **jamais** sous `<Ecriture>`, dans le module quand il est ouvert (l'Administration les reprend en PRA-09).
4. **`<ProtectionObjet>`** (AD-25) : retire les actions d'écriture d'un objet `historique`, signale un
   `montantASaisir`, et, pour `autoriteExterieure` ou `mouvementsEnAttente`, retire la modification directe et
   affiche « en attente ». Le lien de `provenance` ouvre la ligne de la source tant que le lot existe.
5. **La marque d'essai** (AD-12) : en `ESSAI`, bandeau permanent, couleur de bordure, titre d'onglet `[ESSAI]`, sur
   chaque écran. Aucun écran, aucun habillage ne peut la retirer. Seul `src/coque/espace/` construit le lien vers
   l'autre espace (sa racine seulement, si `autreEspaceUrl` existe).
6. **La fraîcheur** : copie épinglée de `seuils-fraicheur@1` (`prospera-plateforme/contrats/seuils-fraicheur.json`)
   avec son test de comparaison, table de seuils **générée** depuis elle, et `<Fraicheur domaine>` qui ne rend rien
   tant que le module `connecteurs` n'est pas ouvert (Connecteurs est hors février).

**HORS périmètre :** l'Administration (PRA-09) ; la file d'envoi des connecteurs (après février).

## Critères d'acceptation

| # | Critère | Preuve |
|:--:|---|---|
| AC-1 | Pour chacun des neuf jeux de lecture (PRA-05), les bandeaux rendus et leurs destinataires sont ceux de la table d'AD-7 | Vitest (table jouée) |
| AC-2 | Un préavis n'est pas montré à un utilisateur qui n'est ni administrateur ni DG | Vitest |
| AC-3 | En `LECTURE_SEULE`, une action sous `<Ecriture>` est masquée ou désactivée ; l'export reste atteignable | Vitest + Playwright |
| AC-4 | Un objet `historique` n'offre aucune action d'écriture ; un `montantASaisir` est signalé | Testing Library |
| AC-5 | En `ESSAI`, la marque est présente sur la connexion, l'accueil et une page de module ; un habillage qui tente de la masquer échoue | Playwright |
| AC-6 | Le lien vers l'autre espace n'existe que si `autreEspaceUrl` est présent, et ne mène qu'à la racine | Vitest |
| AC-7 | Le test de copie de `seuils-fraicheur@1` rougit si la source change | Vitest |
| AC-8 | Les bandeaux sont conformes à la maquette et passent `axe` | Playwright + axe |

## Fini quand

AC-1 → AC-8 prouvés, PR fusionnée, fiche à `done`, journal de C à jour ; prévenir A (PRA-10 peut employer
`<Ecriture>`).

---

## Livraison (2026-12-08)

**Code :** `MoneyVibesGroup/prospera-app` **#7**, fusionnée en Rebase and merge (`headRefOid` `14e9f00`) ; `dev` = `fb6525e`. CI verte (lint, tsc, Vitest, build, budget).

**Maquette :** vue « Coque · bandeaux et essai » de `prototypes/prospera-prototype.html`, **validée par l'utilisateur le 08/12** après une correction : la marque d'essai (bandeau violet `#6d28d9`, bordure, titre `[ESSAI]`) a été **refusée** et remplacée par un **ruban « Mode démo »** contre le logo PROSPERA, sous le mot (sur la même ligne, il dépasse la barre de 248 px de 39 px), aux couleurs des pastilles du prototype. À 360 px, tiroir fermé, le titre de la page commence par « Mode démo · ».

**Posé.**
- `src/coque/bandeaux/` : `calcul.ts` (`bandeauxDe`, pure : table d'AD-7, destinataires, regroupement, tri par ton ; `instance`, le moteur, ne porte aucun bandeau d'état), `zone.tsx` (`<ZoneBandeaux>`, montée une fois dans le layout racine ; style de la maquette), `ecriture.tsx` (`<Ecriture code droit quandRefuse nature>`), `actions-hors-garde.tsx` (montée dans `m/layout.tsx`, jamais sous `<Ecriture>`), `protection-objet.tsx` (AD-25), `fraicheur/` (table générée depuis la copie de `seuils-fraicheur@1`, `<Fraicheur>` muette tant que `connecteurs` est fermé).
- `src/coque/espace/` : `ruban-demo.tsx` (`<FournisseurEspace>` dans le layout racine, `<RubanDemo>`, `<PrefixeModeDemo>`), `lien-autre-espace.tsx` (le seul constructeur du lien, racine seulement), `configuration-serveur.ts`.
- `contrat/plateforme/seuils-fraicheur.json` + `ORIGINE.json`, `outils/fraicheur/seuils.mjs` (`npm run seuils-fraicheur`). `src/modules/instance/ecran.ts` : l'action hors garde « Exporter les données » (`instance:donnees:exporter`).
- **Fichiers de A touchés, dits dans la PR** : `src/app/layout.tsx`, `src/app/(app)/m/layout.tsx`, `src/coque/i18n/messages/fr.json`, `package.json`, `playwright.config.ts`.

### Preuves

| AC | Preuve |
|:--:|---|
| AC-1 | `calcul.test.ts` + `composants.test.tsx` : les neuf jeux de PRA-05 joués, bandeaux et destinataires de la table d'AD-7 (transverses compris). |
| AC-2 | Vitest : un préavis n'est montré ni à un membre, ni à un DG non administrateur ; montré à un administrateur. |
| AC-3 | Vitest (`<Ecriture>` masque ou désactive ; actions hors garde hors de `<Ecriture>`) ; e2e : bandeau `LECTURE_SEULE`, export offert et téléchargé, sans droit pas d'action. |
| AC-4 | Testing Library : `historique` sans action d'écriture (même imbriqué), `montantASaisir` signalé, `en attente`, lien vers la ligne de la source. |
| AC-5 | Vitest : ruban en ESSAI (lien vers la racine du réel s'il existe), rien en REEL, couleurs en valeurs (pas de variable du thème), préfixe du titre. e2e : ni bordure, ni `[ESSAI]` au titre. **Le ruban sur la connexion, l'accueil et une page de module, et l'habillage qui tente de l'éteindre : 4 e2e en `fixme` jusqu'à la barre latérale de PRA-08** (`<RubanDemo />` à côté du logo, `<PrefixeModeDemo className="lg:hidden" />` dans le titre de la barre haute). |
| AC-6 | Vitest : pas de lien sans `autreEspaceUrl`, racine seulement, `javascript:` et relatif refusés ; aucun fichier de `src/` hors `espace/` (et configuration, layout) ne lit `autreEspaceUrl`. |
| AC-7 | `outils/fraicheur/seuils.test.ts` : la copie rougit si la source change ; la table générée rougit si elle n'est pas régénérée. |
| AC-8 | e2e + axe (WCAG 2a → 22aa) : tous les bandeaux d'un administrateur à la fois, sans violation ; conformes à la maquette validée. |

**Mutations** (violation posée, rouge constaté, retirée) : **24 rouges** : destinataires (DG, administrateurs, inconnu), moteur exclu, `AVEC_PERTE`, tri par ton, jours arrondis, version figée ; `<Ecriture>` (préfixe du droit, `peutEcrire`, nature) ; `<ProtectionObjet>` (historique, en attente, autorité extérieure) ; route d'export ; fraîcheur (niveau inconnu, seuil du message, nuit arrivée) ; lien de l'autre espace (racine, protocole) ; ruban (REEL, lien, préfixe, couleur en variable).

### Écarts

- **AD-12 s'écarte du spine par décision de l'utilisateur (08/12)** : ni bandeau, ni bordure, ni `[ESSAI]` au titre d'onglet ; un ruban « Mode démo ». Le spine est à relever.
- **Le ruban n'est monté nulle part ici** : c'est la barre latérale de l'habillage (PRA-08). Aucune page de connexion n'existe (`(auth)`, PRA-03).
- **Contraste** : le texte des bandeaux est en `--brand-neutral-600` (et non `muted-foreground`, 4,3:1 sur les fonds teintés) ; l'avertissement `AVEC_PERTE` en rouge 700.
- Budget de `/accueil` tenu de peu (≈ 174 600 / 175 316 octets gzip).
- Sans Docker : session et état publié servis par `page.route` ; la pile réelle est à PRA-11.

### Ce que PRA-08, PRA-09 et PRA-10 doivent savoir

- PRA-08 : monter `<RubanDemo />` contre `LogoProspera` et `<PrefixeModeDemo className="lg:hidden" />` dans le `<h1>` de la barre haute ; puis passer `COQUILLE_MONTEE` à `true` dans `e2e/bandeaux.spec.ts`.
- PRA-09 / PRA-10 : une écriture se pose sous `<Ecriture code droit>` ; un objet protégé sous `<ProtectionObjet marqueurs provenance>` ; une action d'export se déclare dans `actionsHorsGarde` du descripteur, la coque la rend.
