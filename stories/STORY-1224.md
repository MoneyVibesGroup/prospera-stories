# STORY-1224 : l'OpenAPI des services dit ce que les réponses contiennent ; le front n'a plus de lecteur dédié, et la CI refuse un type périmé

Status: done — **livrée le 2026-12-07**. Identifiant pris dans la plage STORY-1200 → 1499 (plafond lu sur `origin/main` : STORY-1223 ; **1224 libre**). Nom de travail : CORRECTIFS-6. Suite du « reste » de STORY-1223 (`TICKET-BACKEND-objets-imbriques-non-types-dans-l-openapi`, ~150 propriétés) et de son « à ouvrir » (garde-fou « types périmés »). Règle de l'utilisateur : « corriger, pas contourner ».

## 1. Typer à la source (10 services)
Chaque service décrit ses objets imbriqués par des classes (`@ApiProperty({ type: … })`), versionne son `openapi.json` et le garde par un test OpenAPI (cliché à jour, aucun `type: object` sans propriétés, aucune classe `…Dto` homonyme). Mesure : `Record<string, never>` RÉELS (hors les deux déclarations vides `webhooks` et `$defs` que le générateur écrit toujours) dans les types du front avant (`7641acb`) et après la régénération.

| Service | PR (fusion) | Objets non typés avant → après |
|---|---|---|
| bilan-service | #213 (`e49e595`) | **82 → 0** |
| fiscal-service | #105 (`52f1059`) | **19 → 0** |
| dossier-service | #71 (`50751bf`) | **14 → 0** |
| platform-catalog-service | #129 (`099bdc3`) | **10 → 0** |
| auth-service | #67 (`21e568d`) | **5 → 0** |
| comptabilite-service | #44 (`3357715`), #45 (`62c803b`) | **5 → 0** |
| document-service (ocr) | #55 (`ca2271e`), #56 (`66d38b3`) | **4 → 0** |
| kyc-service | #32 (`f1083cf`) | **3 → 0** |
| balance-service | #196 (`959c605`), #197 (`d8d4496`) | 0 → 0 (déjà typé ; cliché, test OpenAPI et garde des homonymes ajoutés) |
| expert-comptable (backend) | #12 (`81e6971`) | 0 → 0 (cliché versionné et test du document ajoutés) |
| **Total** | | **142 → 0** |

## 2. Lecteurs dédiés supprimés du front (PR #85, `3c8dea1` après rebase)
- `bilan/api/lecture-contrat.ts` (537 lignes), `lecture-contrat.test.ts` (156) et `lecture-contrat-bilan.test.ts` (282) : plus de validation à la main d'un contrat que le serveur ne décrivait pas ; les formes sont nommées dans `bilan/api/contrat.ts` depuis les types générés ; `lecture-validation.ts` ne fait plus que PROJETER les DTO typés (plus d'erreur « contrat inattendu »).
- atelier : `lireMappingBalance` n'est plus qu'un filtre de cible sur `MappingColonnesDto` ; `valeurProposee` rétrécit l'énuméré typé.
- Le badge de référentiel, le journal des surcharges et l'écran de passage lisent les champs du contrat ; les clés i18n devenues sans objet sont retirées.
- Deux tests e2e qui jouaient un contrat cassé (« réponse 200 de forme inattendue » et « un contrat cassé s'affiche SANS proposer de réessayer ») sont retirés avec le lecteur qu'ils gardaient : c'est le garde-fou CI (§3) qui tient désormais cette promesse, au bon endroit (à la source).

## 3. Le garde-fou, et sa preuve rouge
`scripts/gen-api.mjs` : `gen:api:verifier` (types = clichés), `--verifier-services <dossier>` (clichés copiés = `openapi.json` de la branche `dev` de chaque service), `--verifier-pile` (clichés = ce que la pile réelle sert). La CI clone les dix voisins dans `$RUNNER_TEMP` (jamais dans le dépôt) par dix clés de déploiement EN LECTURE SEULE (secrets `VOISIN_CLE_*`) ; sans elles l'étape est dite non jouée (annotation), jamais verte en silence. Le run joue l'étape (les dix services lus, « ✓ … cliché = openapi.json du service »).
- Run vert, étape jouée : https://github.com/MoneyVibesGroup/prospera-frontend-expert-comptable/actions/runs/47859713432
- **Preuve rouge** : un cliché copié (`kyc.json`) privé d'une propriété du service ⇒ `✗ kyc le cliché copié diffère de l'openapi.json du service en dev (… /schemas/AdminKycDecisionDto/properties/auteurUserId (pile seule))` : https://github.com/MoneyVibesGroup/prospera-frontend-expert-comptable/actions/runs/47865237775 . Annulé par de NOUVEAUX commits (sans push forcé), CI reverte au vert : https://github.com/MoneyVibesGroup/prospera-frontend-expert-comptable/actions/runs/47869106229
- Une première mutation (`info.version`) n'a PAS rougi : le comparatif ne regarde que `paths` et `components.schemas`, par conception (titre et version sont cosmétiques pour les types). Dit ici pour qu'on ne la rejoue pas.

## 4. Défauts trouvés par le garde-fou et par la CI, corrigés à la source
1. **fiscal-service : deux classes `FichierArchiveDto`** de formes différentes se partageaient UN schéma Swagger (rangé par nom) : le front perdait le champ `url` des fichiers archivés. Renommées ; garde `classesHomonymes` posée dans fiscal, balance, document et comptabilité.
2. **Le document servi dépendait de l'ordre de chargement** (balance #198, dossier #72, bilan #214, comptabilité #49, fiscal #106) : Swagger range une énumération nommée UNE fois et y recopie la `description` de la propriété qui la déclare ; avec plusieurs propriétés, la dernière rencontrée gagne, et le cliché (construit par le test, dans l'ordre alphabétique des fichiers) ne disait plus ce que la pile sert. Trouvé par `--verifier-pile` sur la pile neuve (18 écarts). Correction : `retirerDescriptionsDesEnumerationsPartagees`, appliquée dans `main.ts` ET dans le test ; le test OpenAPI construit le document dans les DEUX ordres et exige l'identité (rouge avant correction : 27 écarts relevés dans les cinq services). `PeriodeDto`/`BornesDto` (comptabilité) et `SourceReglementaireDto` (fiscal) étaient déclarées deux fois avec des exemples différents : une seule déclaration.
3. **comptabilite-service n'avait aucune CI GitHub** : ajoutée (#46, `f54a831`), Node 24 : lint, typecheck, build, tests unitaires, puis le socle du README (MongoDB jeu de répliques, Kafka, Karapace, étage `verification`, compatibilité des schémas). Elle a révélé des défauts préexistants, corrigés : lint de `cloture.socle-spec.ts` (`no-unsafe-assignment`) ; **sept tests du socle périmés** depuis le plan officiel complet (STORY-1142 : `521100` a pour racine `5211`, la classe 9 est au plan, `COMPTE_SANS_RACINE` n'est plus atteignable par la vraie donnée — il reste joué en unitaire sur un plan injecté) ; un huitième qui comptait la collection partagée entre suites au lieu des fichiers de SON dossier. Socle : 32 suites, 499 tests verts en local et en CI.
4. bilan-service : deux specs du financement ne passaient pas le lint (préexistant sur `dev`), remises d'aplomb. bilan-service n'a toujours AUCUNE CI GitHub (non traité ici, à ouvrir).

## 5. Gates : passe unique, pile neuve depuis `dev` fusionné
Images reconstruites depuis `origin/dev` (`git -c core.autocrlf=false archive`) ; `npm run gen:api -- --verifier-pile` : **10/10 « cliché = pile »** (`expert-comptable` démarré en `NODE_ENV=production`). **18/18 gates verts** (`--output` propre à chaque gate, `GATE_CLASSEUR*` synthétiques, une seule passe sans correction entre deux gates) : analyse 85 s, auteur-kyc 81 s, depot 211 s, etats-affecter 34 s, export 98 s, factures 171 s, financement 123 s, lecture-statuts 314 s, memoire 225 s, obligations 178 s, octroi-moteur 81 s, parametres-url 173 s, parcours-cabinet-dossier 144 s, plan-comptable 130 s, profil-rattrapage 166 s, profil-societe 269 s, rejet 190 s, tenue 109 s. Total 46 min 22 s.

## Non prouvé
- bilan-service n'a pas de CI GitHub : ses PR (#213, #214) sont prouvées par les suites locales (le test OpenAPI, lint, tsc, jest complet ; les 3 échecs locaux — 2 délais sous charge, 1 comparaison au dépôt `prospera-stories` du poste — rejoués seuls ou propres au poste).
- `module.manifest.spec` (comptabilité), `financement.manifest.spec` (bilan) et `referentiel-assets-coherence.spec` (balance) comparent à un dépôt voisin du poste (`prospera-stories`, `bilan-service`) qui n'est pas à jour sur cette machine : verts en CI (dépôt absent ⇒ test sauté), non rejoués ici.
- La suite vitest complète du front n'a pas été rejouée localement sous charge Docker (délais dépassés sur des fichiers sans rapport) : la CI GitHub (#85, #86 : lint, typecheck, vitest, build, e2e) fait foi.
