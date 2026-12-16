# STORY-1267 : Le référentiel social du Togo publié par la console, chaque valeur sourcée — la route que `prospera-paie-service` sert à AP-53

Status: done — fiche écrite le 2026-12-15 par une sous-session du groupe C, **avant le code** (prospera-stories #1441) ;
livrée le 2026-12-15 (`prospera-paie-service` PR #4, fusionnée en rebase sur `dev` → `5f66f52`).

**Épic :** EPIC-269 (`epics-services-cabinet-2026-11-18.md`, lot P1, AP-53). **Points :** 5. **Rempart :** R1. **Lot :** 9
(plan §5.3, n° 9).
**Dépôt :** `prospera-paie-service` (dossier `modules/paie/social-tg`, module Nest neuf `SocialTgModule`).
**Débloque :** AP-53 (A : l'écran de la console, « après 1267 » au plan §3.2) ; le cas « cadre avec heures
supplémentaires » de STORY-1092 (AC-3), dès que la durée légale et les majorations sont publiées avec leur texte ;
STORY-1169 (DRC) et FE-145 lisent le même référentiel.

**Sources :** `frontend-stories/AP-53.md` (maquette validée le 30/11, routes proposées, refus nommés, écarts 1 → 6,
questions 1 → 5) ; EPIC-269, AP-53 AC-1 → AC-4 ; STORY-1091 (D-1091-16 : le port `ReferentielSocial`, « `social-tg`
remplacera la source derrière le même port ») ; STORY-1092 (D-1092-2 → 4 : le calcul lit le paquet et les éléments ;
les majorations et la durée légale `A_COMPLETER`, 422) ; STORY-1265 et STORY-1266 (même forme : brouillon, version
datée et figée, différences, droits de la plateforme dans `perms[]`).

## Pourquoi

La paie lit ses taux dans le paquet fiscal du Togo 2026, copié à l'octet dans `prospera-paie-service` (D-L8-4). Money
Vibes ne peut rien y changer sans une livraison, et deux valeurs manquent : la durée légale du travail et les
majorations des heures supplémentaires. Tant qu'elles manquent, tout bulletin qui porte des heures supplémentaires
attend (`REFERENTIEL_SOCIAL_INCOMPLET`). AP-53 donne à la console l'écran qui complète et publie le référentiel social,
valeur par valeur, chaque valeur avec le texte qui la fonde. Le service qui lit la donnée sert la route ; la paie lit la
version en vigueur pour chaque mois, sans changer d'appel.

## Décisions retenues par défaut (contestables)

- **D-1267-1 — `prospera-paie-service` sert la route, pas le catalogue** (même choix que D-1265-1 et D-1266-1, plan
  §5.3). Le BFF `admin-panel` relaie (**→ B**).
- **D-1267-2 — Six routes**, sous `/api/v1/admin/referentiels/social-tg` : `GET` (en vigueur, programmée, brouillon et
  son nombre de changements, versions, les quatorze éléments connus) ; `GET /versions/{version}` ; `PUT /brouillon`
  (les quatorze valeurs, avec la `revision` lue) ; `DELETE /brouillon` ; `POST /versions` (`dateEffet`, `motif`
  facultatif) ; `GET /versions/{version}/differences`. **Pas de route de relecture** : « à confirmer » se lève valeur par
  valeur, dans une nouvelle version, après relecture sur le texte (AP-53, question 5, défaut).
- **D-1267-3 — Les droits de la plateforme, lus dans `perms[]`** (patron de 1265 et 1266) : lire = `catalog:read` ou
  `referentiel-social:publier` ; écrire = `referentiel-social:publier` (AP-53 AC-6) ; sans : 403 `DROIT_INSUFFISANT`.
  La stratégie JWT projette `perms` s'il est porté. Les routes de la console ne sont pas des routes du module `paie` :
  ni `@ExigeModule`, ni droit du manifeste, ni état publié ; un invariant le vérifie. **→ B** : le droit dans auth
  (comme auth #72 : `PLATFORM_ADMIN`), la recopie de `permission.enum.ts`, le relais du BFF.
- **D-1267-4 — La 2026.1 est le paquet embarqué** (paquet fiscal du Togo 2026, sha256 `8da471cc…`, D-L8-4) : elle reste
  dans le code, en vigueur depuis le 2026-01-01, son empreinte est celle du paquet. Les versions suivantes vont en base
  (`social_tg_versions`), **figées** : aucune route ne réécrit une version publiée.
- **D-1267-5 — Le numéro** : `AAAA.n`, l'année de la date d'effet, `n` = 1 + le plus grand de cette année (2026.1 →
  2026.2 ; la première de 2027 : 2027.1). Index unique : deux publications simultanées ⇒ 409 `CONFLIT_CONCURRENT`.
- **D-1267-6 — Quatorze éléments**, ceux que la paie lit déjà (STORY-1091, 1092), en cinq sections : cotisations
  (prestations familiales, risques professionnels, pensions, plafond, AMU), SMIG, temps de travail (majorations, durée
  légale), versement (date limite), retenue sur salaires (barème, arrondis, déductions du brut, abattement forfaitaire,
  charges de famille). La « méthode du mois » d'AP-53 est une règle du service, non éditable (AP-53, écart 5).
- **D-1267-7 — Une valeur, sa source, son statut.** Chaque élément porte `valeur` (la forme que la paie lit), `source`
  (`texte` de 3 à 1 000 caractères, `article` jusqu'à 120, `date` du texte `AAAA-MM-JJ` pas dans le futur, `lien` en
  https, `enVigueurDepuis` facultatif) et `aConfirmer` (ce qui reste à vérifier, ou rien). Statut : sans valeur ⇒
  `A_COMPLETER` (ni source ni « à confirmer » gardés) ; avec « à confirmer » ⇒ `A_CONFIRMER` ; sinon `PUBLIE`. Refus
  (422), chacun nommant l'élément : `SOCIAL_VALEUR_SANS_SOURCE` (une valeur sans texte) ; `SOCIAL_SOURCE_INCHANGEE` (la
  valeur change, la source non, par rapport à la version de départ) ; `SOCIAL_LIEN_NON_HTTPS` ;
  `SOCIAL_VALEUR_IMPOSSIBLE` (forme, bornes, barème non contigu, ou valeur que le calcul de la paie ne sait pas lire) ;
  `SOCIAL_SMIG_INCOHERENT` (AP-53 AC-9 : durée légale renseignée et SMIG mensuel et horaire écartés de plus de
  1,50 FCFA, base `heures × 52 / 12`) ; `SOCIAL_VALEUR_HORS_LIMITES` (textes, dates, la liste des quatorze codes).
- **D-1267-8 — Les formes**, celles des règles de lecture de 1091-1092 : branches CNSS `{employeur, salarie}` (taux de 0
  à 1) ; plafond `{plafond: entier > 0, deplafonnee: false}` ou `{plafond: null, deplafonnee: true}` ; AMU
  `{employeur, salarie, assiette?}` ; SMIG `{mensuel: entier, horaire, devise: "XOF"}` ; majorations `{JOUR, NUIT,
  DIMANCHE_OU_FERIE}`, chacune des tranches `[{heures, taux}]`, la dernière à `heures: null` ; durée
  `{heuresParSemaine}` (de 1 à 168) ; versement `{jourLimite: 1 à 31, moisSuivant}` ; barème `{tranches: [{de, a,
  taux}]}` contiguës depuis 0, la dernière à `a: null` ; arrondis `{assiette, produit}` (`INFERIEUR`, pas entier) ;
  déductions du brut `{deductions: [{code, limite}]}` (les codes de la 2026.1, dans le même ordre) ; abattement `{taux,
  fractionAnnuelleMax}` ; charges de famille `{montantParPersonneParMois, personnesMax}`.
- **D-1267-9 — Publier** : date d'effet au plus tôt demain, une seule version programmée à la fois, `motif` facultatif
  jusqu'à 500 caractères. Refus : `SOCIAL_RIEN_A_PUBLIER` (409 : aucun brouillon, ou identique à la version de
  départ), `SOCIAL_DATE_PASSEE` (422), `SOCIAL_VERSION_DEJA_PROGRAMMEE` (409). Un seul brouillon, partagé, `revision`
  comme D-1265-7 ; la publication l'efface.
- **D-1267-10 — Ce que lit la paie** : le port `ReferentielSocial` (D-1091-16) devient asynchrone ; pour un mois, la
  version dont la date d'effet est la plus récente **au plus tard le dernier jour du mois** (la règle de
  `enVigueurDepuis`, D-1091). La 2026.1 se lit comme aujourd'hui (rien ne change avant la première publication). Une
  version publiée donne ses éléments, et le contenu du calcul = le paquet de l'année du mois, ses valeurs écrites aux
  chemins que lit le calcul (totaux des branches recalculés). Un mois dont l'année n'a pas de paquet reste refusé
  (`REFERENTIEL_DE_L_ANNEE`). La source lue : `nature` `SOCIAL_TG`, `version`, empreinte sha256 de la version,
  `origine` `social-tg@<version>` ; le bulletin dit « le référentiel social TG 2026.2 ». Une période clôturée garde le
  référentiel qu'elle a lu (AP-53, question 4).
- **D-1267-11 — Ce que la paie en fait** (AP-53 §4) : chaque version détaillée et le brouillon portent les trois
  bulletins de référence de FE-145, calculés par le vrai calcul de la paie : SMIG ; cadre à 650 000 et 50 000 de prime,
  deux personnes à charge ; le même avec 10 heures supplémentaires de jour. Chacun `CALCULE` (net, retenue, coût) ou
  `EN_ATTENTE` (l'élément qui manque). Un bulletin en attente sur un élément **qui a une valeur** ⇒
  `SOCIAL_VALEUR_IMPOSSIBLE` : la paie ne saurait pas s'en servir.
- **D-1267-12 — Les différences, en phrases** : par élément, valeur complétée, changée ou retirée, source changée,
  « à confirmer » levé ou posé ; le barème tranche par tranche. Chaque ligne : `code`, `chemin`, `phrase`, `avant`,
  `apres`. La trace : qui a publié et quand, qui a écrit le brouillon et quand.

## Questions au PO (défauts appliqués, journal de C)

- **Q-PO-1267-1** — La durée légale et les majorations ne sont pas inventées : elles restent à compléter jusqu'à ce que
  l'opérateur les saisisse avec leur texte. Défaut : rien dans le code, aucune valeur d'essai en production (AP-53,
  question 3).
  **Changée le 16/12/2026** (demande de l'utilisateur, valeurs fixées par Fable) : valeurs de départ en `A_CONFIRMER`
  au lieu de « à compléter », livrées dans la version embarquée 2026.2 (section « Valeurs de départ » ci-dessous).
- **Q-PO-1267-2** — Une version qui prend effet en cours de mois vaut pour tout le mois (le dernier jour fait foi,
  comme `enVigueurDepuis`). L'autre choix : le premier jour du mois. Défaut : le dernier jour.

## Critères d'acceptation

1. **Étant donné** un porteur de `catalog:read` **quand** il lit la route **alors** il voit la 2026.1 en vigueur
   (empreinte du paquet), ses quatorze éléments (6 publiés, 6 à confirmer, 2 à compléter : majorations et durée légale)
   et les trois bulletins de référence (SMIG : net 47 775 ; cadre : retenue 24 108, net 612 892 ; cadre avec heures :
   en attente de la durée légale) ; sans droit : 403 `DROIT_INSUFFISANT` ; avec `catalog:read` seul, toute écriture :
   403.
2. **Brouillon** : `PUT` revision 0 le crée ; une seconde avec 0 ⇒ 409 `CONFLIT_CONCURRENT` ; la lecture donne son
   nombre de changements avec la version de départ.
3. **Contenu** : une durée de 40 heures sans texte ⇒ `SOCIAL_VALEUR_SANS_SOURCE` ; le SMIG passé à 55 000 avec la
   source de la 2026.1 ⇒ `SOCIAL_SOURCE_INCHANGEE` ; un lien `http://` ⇒ `SOCIAL_LIEN_NON_HTTPS` ; un taux de 1,5 ou
   un barème à trou ⇒ `SOCIAL_VALEUR_IMPOSSIBLE` ; une durée de 40 heures avec un SMIG horaire de 317,31 ⇒
   `SOCIAL_SMIG_INCOHERENT` ; un code en double ou manquant ⇒ `SOCIAL_VALEUR_HORS_LIMITES`.
4. **Publier** : la durée légale et les majorations saisies avec leur texte, effet demain ⇒ 2026.2 programmée, le
   brouillon a disparu, le cadre avec heures `CALCULE` ; une seconde avant son effet ⇒ `SOCIAL_VERSION_DEJA_PROGRAMMEE` ;
   date du jour ⇒ `SOCIAL_DATE_PASSEE` ; rien à publier ⇒ `SOCIAL_RIEN_A_PUBLIER`.
5. **Ce que lit la paie** : un mois qui finit avant la date d'effet lit la 2026.1 (le bulletin avec heures attend) ; le
   mois de la date d'effet lit la 2026.2 (`nature` `SOCIAL_TG`, version, empreinte) et le bulletin avec heures se
   calcule ; sans publication, `GET /api/v1/paie/referentiel-social` et les bulletins sont identiques à aujourd'hui.
6. **Comparaison** (AP-53 AC-5) : les quatorze valeurs de la 2026.1 réécrites dans le paquet donnent le même calcul que
   le paquet lui-même (mêmes bulletins de référence), et les éléments lus sont ceux du paquet (test qui compare).
7. **Différences** de la 2026.2 avec la 2026.1 : une ligne par élément complété ; une tranche du barème changée en
   donne une.
8. **Invariants** : six routes, toutes sous `admin/referentiels/social-tg`, gardées par le droit de la plateforme, hors
   du module `paie` ; aucune ne réécrit une version publiée ; les routes du module `paie` restent celles du manifeste.

## Contrat (annoncé avant le code, journal de C « ⚠ Contrats »)

Six routes neuves sous `/api/v1/admin/referentiels/social-tg` (D-1267-2), refus `SOCIAL_*`, `CONFLIT_CONCURRENT`,
`DROIT_INSUFFISANT`. `GET /api/v1/paie/referentiel-social` garde sa forme ; additif : `source.nature` peut valoir
`SOCIAL_TG` avec `source.version`, la source d'un élément peut porter `article`, `date`, `lien`, et `manque` peut valoir
`NON_PUBLIE`. Fait `paie.periode.cloturee@1` : schéma inchangé, `referentiel.nature` peut valoir `SOCIAL_TG`
(l'empreinte est alors celle de la version). Manifeste `paie` inchangé ; aucun topic. **→ B** : le droit
`referentiel-social:publier` dans auth, la recopie de `permission.enum.ts`, le relais du BFF `admin-panel`.

## Hors périmètre

L'écran (AP-53, A), le relais et le droit (B) ; prévenir les cabinets d'une nouvelle version (D) ; les taux par
convention collective ou par secteur ; un paquet fiscal 2027 ; les textes eux-mêmes (utilisateur ou fiscaliste).

## Preuves attendues

Specs du domaine (formes, sources, différences, numéro, écriture dans le paquet, comparaison avec la 2026.1), du
service (brouillon, publication, lecture par mois), du port (2026.1 inchangée, 2026.2 à sa date) ; e2e HTTP de la
console (vrais jetons, vraies gardes, magasin en mémoire) ; invariants du socle étendus ; lint, `tsc`, build, suites
unitaires et e2e entières ; e2e MongoDB réel de la paie (Docker, verrou) puisque le port lu par la clôture change.

## Preuves (2026-12-15, sans CI GitHub)

`prospera-paie-service` PR #4, SHA testé `2b8d288`, fusionné sur `dev` → `5f66f52`. Le dépôt n'a pas de workflow :
scripts de `package.json` joués sur le poste (Node 25, `npm ci --ignore-scripts`), commentaire « Preuves locales (sans
CI GitHub) » sur la PR.
- `prettier --check` conforme ; `eslint --max-warnings 0` 0 ; `tsc --noEmit` 0 erreur ; `nest build` OK.
- Unitaires : 31 suites, 342 réussis, 5 sautés. Au premier passage (poste chargé), 3 rouges : la garde « aucun taux dans
  le code » (D-1092-20) a trouvé la borne `1.5` de l'AC-9, réécrite `3 / 2` (`2b8d288`) ; deux bornes de temps de 5 s
  (livre XLSX, clôtures simultanées) vertes au rejeu.
- E2e : `social-tg-console` 5/5 (HTTP, vrais jetons et gardes, magasin en mémoire) ; `paie.e2e-spec` sur vrai MongoDB en
  jeu de répliques (Docker, verrou, pile `grp-c-1267`) : 16/16 (mongo:7 replSet, --testTimeout=30000).
- Mutations à la main, toutes tuées : source inchangée, totaux CNSS non recalculés, borne du SMIG (AC-9), mois lu au
  premier jour au lieu du dernier.
- Écarts à la fiche : aucun refus `SOCIAL_VERSION_PUBLIEE` (aucune route n'écrit une version) ; la 2026.1 montre le
  barème sans l'article par tranche (la source de l'élément le porte) ; la forme des limites des déductions du brut :
  `tauxDuBrut` ou `montantAnnuel`.

## Valeurs de départ (Fable, 16/12/2026, demande de l'utilisateur)

L'utilisateur a demandé le 16/12 de « fixer quelque chose pour débuter » afin de commencer les tests réels ; les
valeurs se corrigent ensuite par la console (une version suivante). Fable a fixé les valeurs ; aucune nouvelle story.

- **Q-PO-1267-1 changée** : la durée légale et les majorations ne restent plus « à compléter ». Elles reçoivent des
  **valeurs de départ en `A_CONFIRMER`** (source écrite « Non sourcé, valeur de départ », « à confirmer » rempli),
  jamais `PUBLIE`. Q-PO-1267-2 inchangée.
- **D-1267-13 — Une version embarquée, la 2026.2.** Le service n'avait ni seed ni migration : la 2026.1 est le paquet
  embarqué, les suivantes viennent de la console, en base. Les valeurs de départ sont donc une **version livrée avec le
  service**, comme la 2026.1 : `src/modules/paie/social-tg/versions/social-tg-2026.2.json` (asset de `nest build`),
  chargée au démarrage par `chargerVersionsEmbarquees` et **vérifiée comme une publication de la console** (formes,
  sources, liens, SMIG, calculable par la paie ; un fichier refusé arrête le service). Elle existe dans tout
  environnement neuf sans saisie, n'est jamais réécrite ; la console numérote à la suite (2026.3). Le fichier n'écrit
  que les éléments changés depuis la 2026.1 ; les dix autres sont repris à l'identique (test qui compare).
- **D-1267-14 — Date d'effet 2026-01-01** : les valeurs manquaient, elles ne changent pas la loi ; tout mois de 2026 lit
  la 2026.2 (à égalité de date, le plus grand numéro), une période clôturée garde le référentiel qu'elle a lu. Les dix
  valeurs reprises sont identiques : un bulletin sans heures supplémentaires ne change pas de montant.
- **D-1267-15 — `source.statut` de la paie** : `valeurs-de-depart-a-confirmer` pour la 2026.2 (au lieu de
  `publie-par-la-console`) : l'aperçu des bulletins et `GET /api/v1/paie/referentiel-social` le montrent, et chaque
  élément garde `statut: A_CONFIRMER` et son `aConfirmer`.

| Élément | Valeur de départ | Source | Statut |
| --- | --- | --- | --- |
| `DUREE_LEGALE_DU_TRAVAIL` | 40 h par semaine (173,33 h par mois, 40 × 52 / 12) | non sourcé, valeur de départ (Code du travail, loi n° 2021-012, article à relever) | `A_CONFIRMER` |
| `MAJORATIONS_HEURES_SUPPLEMENTAIRES` | JOUR 20 % pour les 34,67 premières heures du mois (8 × 52 / 12, de la 41e à la 48e heure de la semaine), puis 40 % ; NUIT 65 % ; DIMANCHE_OU_FERIE 65 % | non sourcé, valeur de départ (convention collective interprofessionnelle de 2011, loi n° 2021-012) | `A_CONFIRMER` |
| `SMIG` | 52 500 F par mois, 302,89 F l'heure (déjà dans la 2026.1, `PUBLIE`) | arrêté n° 3790/MFPTDS/DGT du 31/12/2022 | `A_CONFIRMER` |
| `AMU` | employeur 5 %, salarié 5 %, brut déplafonné, depuis le 2024-01-01 (déjà dans la 2026.1, cohérent) | décret n° 2023-096/PR, art. 14 (lu par extrait) | `A_CONFIRMER` |

La première tranche JOUR vaut **34,67 h** : le schéma accepte deux décimales (D-1267-8). Limites dites dans
« à confirmer » : la nuit des dimanches et jours fériés (100 % d'usage) n'a pas de case et se paie à 65 % ; SMIG
horaire au centime le plus proche (le calcul exact donne 302,88, sous la tolérance de 1,50 F), montant au franc le plus
proche ; AMU versée à la CNSS au plus tard le 15 du mois suivant. Restent à l'expert : les articles de la durée légale et
des majorations, le décret AMU intégral.

**Effet** : la 2026.2 est en vigueur (2026.1 remplacée), compte 4 publiées, 10 à confirmer, 0 à compléter ; les trois
bulletins de référence sont `CALCULE` ; un bulletin avec heures supplémentaires **n'attend plus** (10 h de jour pour un
cadre à 650 000 : 45 000 F ; 6 h de nuit : 37 125 F).

**Livré le 16/12/2026, sans CI GitHub** : `prospera-paie-service` PR #5, SHA testé `74d51a8`, fusionné en rebase sur
`dev` → `0c5a96c`. Preuves (commentaire « Preuves locales (sans CI GitHub) ») : prettier, eslint 0, `tsc` 0, `nest
build` (asset `versions/social-tg-2026.2.json` dans `dist`) ; unitaires 32 suites, 349 réussis, 5 sautés
(`social-tg.embarquees.spec` 7/7 : les quatre valeurs `A_CONFIRMER`, les dix autres identiques à la 2026.1, bulletins
de référence calculés, heures supplémentaires 45 000 / 183 998 / 37 125 F, 2026.3 après la 2026.2, fichiers refusés) ;
e2e console 5/5 ; e2e MongoDB réel (verrou, pile `grp-c-vdep`) 16/16 : la période 2026-11 lit la 2026.2 sans saisie,
`complet: true`, le salarié avec 6 h de nuit `CALCULE` au lieu de `EN_ATTENTE`.
