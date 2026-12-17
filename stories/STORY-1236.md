# STORY-1236 : Les obligations fiscales des EBNL au Togo, et le report des échéances au premier jour ouvrable

Status: done — fiche écrite le 2026-12-16 **avant le code** (docs #1468) ; livrée le 2026-12-16 : fiscal-service #109, `dev` `e4ad9c4`.

**Épic :** EPIC-285 (`epics-sycebnl-2026-12-09.md`). **Points :** 5. **Lot :** 9 (plan §5.3, n° 14). **Rempart :** R1.
**Dépôt :** `prospera-fiscal-service` seul. **Dépend de :** STORY-1235 (le registre des donateurs, pièce jointe à la
déclaration), STORY-1231 (type `EBNL` au read-model des dossiers). **Débloque :** FE-094 (A : la date légale, la date
effective et le motif du report, à l'écran), FE-180 (onglet fiscal du dossier EBNL), l'écran de la console qui publie
les jours fériés (→ A).

**Sources lues** (corpus `src/domain/obligations/assets/corpus-complet-cgi-lpf-togo.json` de fiscal-service, CGI et LPF,
édition OTR 2025) : **LPF Art. 5** dernier alinéa (p. 213), **LPF Art. 19** (p. 221), **LPF Art. 22** et **23** (p. 222),
**LPF Art. 26** et **27** (p. 223), **LPF Art. 49** et **50** (p. 230), **LPF Art. 99** (p. 252) ; pour les sujets « à
confirmer » (Q-PO-1236-2, sources corrigées le 17/12) : **CGI Art. 92** 2-k (p. 47), **CGI Art. 93** (p. 48), **CGI
Art. 112** (p. 67), **CGI Art. 180** IV-1 (p. 89), **CGI Art. 251** (p. 125). Arbitrage de Fable du 16/12 (point 1,
`_passation-groupe-A/arbitrages-fable-2026-12-16.md`), écart 1 de FE-094.

## Pourquoi

1. **Les EBNL ont des obligations fiscales que Prospera ne connaît pas.** Le LPF les nomme : déclarer le résultat fiscal
   au plus tard le 31 mars (SMT, Art. 22 dernier alinéa) ou le 30 avril (système normal, Art. 49 dernier alinéa) ;
   joindre les états et **le registre des donateurs** (Art. 23 pour le SMT, Art. 50 pour le système normal, « conformément
   à l'article 17 » de l'Acte SYCEBNL) ; reverser au plus tard le 15 du mois suivant l'impôt retenu sur les salaires
   (Art. 26 et 27) et la retenue sur les prestations de services, dont les ONG et les projets sont débiteurs (Art. 99).
2. **Les échéances qui tombent un jour non ouvrable sont mal datées.** « Si le dernier jour du délai prescrit par la
   législation fiscale pour l'exécution d'une obligation est un jour non ouvrable, la date de l'exécution de l'obligation
   est reportée au premier jour ouvrable » (LPF Art. 5) ; les dates limites « sont reportées au premier jour ouvrable
   suivant lorsqu'elles coïncident avec un jour férié ou réputé férié à l'égard des caisses des comptables publics »
   (LPF Art. 19). Aujourd'hui le calendrier compte un retard dès le lundi pour une échéance du samedi. Fable a tranché
   (16/12) : fiscal-service calcule le report **dans le calcul commun des échéances**, pour les dépôts et les paiements,
   pour toutes les entités, pas seulement les EBNL.

## Décisions retenues par défaut (contestables)

- **D-1236-1 — Un calcul commun, pur : `reporterAuPremierJourOuvrable`** (`src/domain/jours-ouvrables/`). Il prend la
  date légale, le pays et les jours fériés publiés, et rend la **date effective** et le motif. Règle connue pour le Togo
  seul (LPF Art. 5 et 19) : un pays sans règle rend la date légale, sans report ni mention (Q-PO-1236-6). Non ouvrables :
  le dimanche, **le samedi** (traité comme non ouvrable, `samediAConfirmer: true` dans le motif : « à confirmer par le
  fiscaliste »), et les jours fériés publiés pour l'année. Le report enchaîne (samedi, dimanche, lundi férié ⇒ mardi) et
  peut passer d'une année à l'autre (chaque année lit sa propre liste).
- **D-1236-2 — Les jours fériés du Togo, publiés par année par la console, avec leur source.** Collection
  `jours_feries_publies` (référentiel de la plateforme, sans organisation) : `pays`, `annee`, `version` (1, 2, …, index
  unique), `jours[]` (`date` `AAAA-MM-JJ` dans l'année, `libelle`), `source` (`document`, `reference`), `motif`
  facultatif, `publieLe`, `publiePar`. Une version publiée ne se réécrit jamais ; la plus haute est en vigueur. Deux
  routes, sous `/api/v1/admin/referentiels/jours-feries/{pays}/{annee}` :
  - `GET` : la version en vigueur (ou `null`), la liste des versions, la règle (articles, samedi « à confirmer ») ;
  - `POST …/versions` : publie la version suivante (`jours`, `source`, `motif`).
  Droits de la plateforme lus dans `perms[]` (patron de 1265 à 1267) : lire = `catalog:read` ou `jours-feries:publier` ;
  publier = `jours-feries:publier`. Refus : `403 DROIT_INSUFFISANT` ; `422 PAYS_SANS_REGLE_DE_REPORT` (pays autre que
  `TG`) ; `422 JOURS_FERIES_INVALIDES` (date hors de l'année, doublon, libellé vide, source absente ; la raison dans
  `details`) ; `409 CONFLIT_CONCURRENT` (deux publications simultanées). **Sans liste publiée pour une année, seuls les
  week-ends sont reportés, et la réponse le dit** (`joursFeries[].publies: false`).
- **D-1236-3 — Le contrat du report : l'objet `echeanceOuvrable`**, le même partout :
  `{ dateLegale, dateEffective, reportee, motif, joursFeries }`, où `motif` vaut `null` sans report, sinon
  `{ code: 'JOUR_NON_OUVRABLE', joursNonOuvrables: [{ date, raison: 'SAMEDI' | 'DIMANCHE' | 'JOUR_FERIE', libelle }],
  articles: ['LPF Art. 5', 'LPF Art. 19'], samediAConfirmer }`, et `joursFeries` liste les années lues
  (`{ annee, publies, version }`). L'écran de FE-094 en tire « lun. 01/02/2027 » et, dessous, « reportée du
  dim. 31/01/2027, jour non ouvrable (LPF Art. 5 et 19) ».
- **D-1236-4 — Le calendrier de dépôt (`GET /api/v1/echeances`, FE-094)** : chaque ligne `CALCULEE` porte
  `echeanceOuvrable` ; **`date` devient la date effective**, et `resteEnJours`, les pénalités ouvertes et le tri par
  urgence partent d'elle. La date légale est celle de la règle du paquet de dépôt (inchangée) ; le report de l'art. 5
  s'ajoute quand le paquet n'en déclare pas lui-même (`ajustementJourOuvre: AUCUN`, le cas du Togo). Une ligne
  `INDETERMINABLE` porte `echeanceOuvrable: null`.
- **D-1236-5 — Les obligations du catalogue (dépôts et paiements : TVA, acomptes, retenues…)** : la dérivation applique
  le report et écrit `echeanceOuvrable` sur l'obligation. `echeanceLegale` (STORY-317) devient la date **après** le
  report de l'art. 5, celle que la loi fait courir ; la date du texte est `echeanceOuvrable.dateLegale`. Le report
  humain de STORY-317 se pose par-dessus, comme avant (jamais avant la date effective). Retard, pénalités, alertes, tri
  et pagination lisent donc la date effective sans autre changement. Le calendrier du portefeuille
  (`GET /api/v1/obligations/calendrier`) et la liste d'un exercice (`GET /api/v1/exercices/{id}/obligations`) servent
  `echeanceOuvrable` (additif). **À la publication des jours fériés d'une année**, les obligations du Togo dont la date
  du texte tombe dans cette année (ou dans les derniers jours de la précédente) sont recalculées ; une obligation close
  ne se récrit pas (D-325-7) ; chaque date changée passe au journal (`OBLIGATION_REDERIVEE`). Les obligations dérivées
  avant 1236 reçoivent le report à leur prochaine dérivation ou à cette publication (Q-PO-1236-5).
- **D-1236-6 — Les obligations des EBNL : une route de lecture, un référentiel sourcé.**
  `GET /api/v1/dossiers/{dossierId}/ebnl/obligations-fiscales?exerciceId=` (gardée comme `GET /echeances` : rôle
  `TENANT_ADMIN` ou `TENANT_USER`, accès fiscal, portée du dossier). Le dossier doit être `EBNL` au read-model
  `dossiers_fiscal`, sinon `409 OBLIGATIONS_HORS_EBNL` ; inconnu ou hors portée : `404 DOSSIER_INTROUVABLE`. Pays autre
  que `TG` : `409 OBLIGATIONS_EBNL_PAYS_NON_COUVERT`. Le référentiel `obligations-ebnl-tg.json` (fiscal-service) porte,
  pour chaque obligation, l'article, la page et **l'extrait mot pour mot** du corpus (un test vérifie que chaque
  extrait figure dans le corpus) et le statut « à valider par un fiscaliste ». Obligations servies, par exercice
  répliqué (ou celui demandé) :
  1. `EBNL_DECLARATION_RESULTAT` (dépôt, annuel) : système normal ⇒ 30 avril de l'année qui suit la clôture
     (LPF Art. 49) ; SMT ⇒ 31 mars (LPF Art. 22). Pièces jointes nommées : la liasse SYCEBNL du système normal et le
     registre des donateurs (LPF Art. 50), ou le bilan, le compte de résultat, le tableau des flux de trésorerie, les
     notes annexes et le registre des donateurs (LPF Art. 23). Le registre renvoie à la route d'export de STORY-1235
     (bilan-service), sans l'appeler.
  2. `EBNL_RETENUE_IRPP_SALAIRES` (paiement, mensuel, **si l'entité verse des salaires**) : le 15 du mois suivant
     (LPF Art. 26 et 27).
  3. `EBNL_RETENUE_PRESTATIONS_SERVICES` (paiement, mensuel, **si l'entité rémunère des prestations de services visées
     à l'Art. 99**) : le 15 du mois suivant (LPF Art. 99, qui nomme les ONG et les projets parmi les débiteurs).
  Chaque échéance passe par le calcul commun (`echeanceOuvrable`). Le système (normal ou SMT) est celui que
  `dossier-service` a décidé pour l'exercice (`GET /dossiers/{id}/axes`, champ `systemeComptable`, lu de façon
  additive) ; sans décision : la déclaration est `INDETERMINABLE`, motif `SYSTEME_COMPTABLE_NON_DECIDE`. Un exercice
  qui ne clôt pas au 31 décembre : `INDETERMINABLE`, motif `EXERCICE_NON_CLOS_AU_31_DECEMBRE` (Q-PO-1236-4). La
  réponse liste aussi, sans les servir comme obligations, les sujets **à confirmer** (IS, TVA, taxe professionnelle)
  avec les articles lus (Q-PO-1236-2).

## Questions au PO (défaut appliqué)

- **Q-PO-1236-1** — Les obligations des EBNL vivent-elles dans un paquet fiscal `fiscal-tg-ebnl` (catalogue publié par
  balance-service, obligations stockées, alertes) ? **Défaut :** pas en 1.0 ; une route de lecture et un référentiel
  sourcé dans fiscal-service (D-1236-6). Le paquet suivra la LF par paquet (STORY-1284) ou après la 1.0.
- **Q-PO-1236-2** — IS, TVA et taxe professionnelle des EBNL : le corpus lu (CGI Art. 92, 93, 112) ne tranche pas le
  cas général d'une association. **Défaut :** rien n'est servi comme obligation ; la réponse les liste « à confirmer
  par le fiscaliste », avec les articles lus.
  **CHANGÉE par Fable (17/12)** : toujours non servis et « à confirmer », mais les sources étaient fausses, le corpus
  traite ces cas. IS : CGI Art. 92 2-k (personnes morales à opérations lucratives) et Art. 93 (exonération des
  organismes sans but lucratif à gestion désintéressée, pour les services rendus à leurs membres) ; TVA : CGI Art. 180
  IV-1 (services bénévoles ou au prix de revient exonérés ; hébergement, restauration, bars et buvettes taxés) ;
  patente : CGI Art. 251. Note servie : « dépend du caractère lucratif des activités, que Prospera ne connaît pas ».
  Livré : fiscal-service #112, `dev` `06b62ab`.
- **Q-PO-1236-3** — Le système qui fixe la date de déclaration : celui que dossier-service a décidé, ou celui que
  bilan-service applique après la règle de taille de l'art. 6 (STORY-1233) ? **Défaut :** le système décidé.
- **Q-PO-1236-4** — Un exercice d'EBNL qui ne clôt pas au 31 décembre : les Art. 22 et 49 datent au 31 mars et au
  30 avril « de chaque année » pour l'exercice précédent (Art. 49 : « clos au 31 décembre »). **Défaut :**
  `INDETERMINABLE` avec son motif, jamais une date devinée.
- **Q-PO-1236-5** — Les obligations déjà dérivées. **Défaut :** pas de migration ; le report s'applique à leur
  prochaine dérivation, ou à la publication des jours fériés de leur année.
- **Q-PO-1236-6** — Les pays autres que le Togo. **Défaut :** aucune règle de report (le LPF est togolais) ; la règle
  du paquet de dépôt reste seule.

## Arbitrages de Fable (17/12)

- **Q-PO-1236-1 confirmée** : pas de paquet `fiscal-tg-ebnl` en 1.0 ; une route de lecture et un référentiel sourcé.
- **Q-PO-1236-2 CHANGÉE** : voir ci-dessus ; extraits copiés mot pour mot du corpus, vérifiés par le spec « extrait
  présent dans le corpus ». La forme de la réponse ne change pas (ni contrat, ni OpenAPI).
- **Q-PO-1236-3 confirmée** (le système décidé par dossier-service), **avec une limite** : si bilan-service applique un
  autre système après la règle de taille de l'art. 6 (STORY-1233), la date de déclaration servie peut ne pas être la
  bonne. À traiter dans **FE-180** : avertir quand `systemeEbnl.applique ≠ declare`.
- **Q-PO-1236-4 confirmée** : exercice qui ne clôt pas au 31/12 ⇒ `INDETERMINABLE` avec son motif.
- **Q-PO-1236-5 confirmée**, **condition d'exploitation** : publier les jours fériés du Togo **2026 et 2027** dans la
  console avant le premier cabinet réel (sans liste publiée, seuls les week-ends sont reportés).
- **Q-PO-1236-6 confirmée** : aucune règle de report hors du Togo.

## Critères d'acceptation

1. **Report** : le dim. 31/01/2027 ⇒ lun. 01/02/2027, motif `JOUR_NON_OUVRABLE` (`DIMANCHE`), articles LPF Art. 5 et
   19 ; le sam. 31/10/2026 ⇒ lun. 02/11/2026, `samediAConfirmer: true` ; un vendredi férié publié suivi du week-end ⇒
   lundi ; un mardi ouvrable ⇒ inchangé, `reportee: false`, `motif: null` ; une date du 31/12 reportée en janvier lit
   la liste de l'année suivante. Sans liste publiée : seuls les week-ends, `joursFeries[].publies: false`.
2. **Console** : sans droit ⇒ 403 ; `catalog:read` lit, ne publie pas ; `jours-feries:publier` publie la version 1, puis
   la 2 ; la 1 reste lisible et inchangée ; date hors de l'année, doublon ou source absente ⇒ 422 nommé ; pays `BJ` ⇒
   `422 PAYS_SANS_REGLE_DE_REPORT`.
3. **Calendrier de dépôt** (`GET /echeances`) : une échéance légale un dimanche sert `date` = le lundi,
   `echeanceOuvrable` complet, `resteEnJours` compté du lundi ; un retard ne commence que le lendemain de la date
   effective.
4. **Obligations** : la dérivation d'une obligation due un samedi l'écrit due le lundi (`echeance`, `echeanceLegale`),
   avec `echeanceOuvrable.dateLegale` au samedi ; un report humain plus tardif reste appliqué ; la publication d'un jour
   férié tombant sur une échéance la recalcule et le journal le dit.
5. **EBNL** : un dossier `ENTREPRISE` ⇒ `409 OBLIGATIONS_HORS_EBNL` ; un EBNL au système normal, exercice 2026 ⇒
   déclaration au 30/04/2027 (LPF Art. 49) avec ses pièces (LPF Art. 50, registre des donateurs), et deux retenues
   mensuelles conditionnelles au 15 du mois suivant ; au SMT ⇒ 31/03/2027 (LPF Art. 22, pièces de l'Art. 23) ; sans
   système décidé ⇒ `INDETERMINABLE` et son motif ; chaque extrait du référentiel figure mot pour mot dans le corpus.
6. **Non-régression** : lint, build, suites unitaires et e2e de la CI vertes ; `openapi.json` régénéré.

## Contrat (annoncé avant le code, journal de C « ⚠ Contrats »)

`prospera-fiscal-service` :
- **additif** : `echeanceOuvrable` (D-1236-3) sur les lignes de `GET /api/v1/echeances`, de
  `GET /api/v1/obligations/calendrier` et de `GET /api/v1/exercices/{id}/obligations` ;
- **sens changé** : `date` de `GET /echeances` et `echeanceLegale` des obligations sont désormais la date **effective**
  (report de l'art. 5 compris) ; la date du texte est `echeanceOuvrable.dateLegale` ;
- **routes neuves** : `GET` et `POST …/versions` sous `/api/v1/admin/referentiels/jours-feries/{pays}/{annee}` ;
  `GET /api/v1/dossiers/{dossierId}/ebnl/obligations-fiscales` ;
- **refus neufs** : `422 PAYS_SANS_REGLE_DE_REPORT`, `422 JOURS_FERIES_INVALIDES`, `409 CONFLIT_CONCURRENT`,
  `409 OBLIGATIONS_HORS_EBNL`, `409 OBLIGATIONS_EBNL_PAYS_NON_COUVERT` ; `403 DROIT_INSUFFISANT` ;
- une collection neuve, `jours_feries_publies` (référentiel de la plateforme, hors données d'organisation).
Aucun topic, aucun paquet publié ne change.

**→ B** : le droit de la plateforme `jours-feries:publier` dans auth-service (donné à `PLATFORM_ADMIN`, comme
`referentiel-social:publier`), sa recopie dans `permission.enum.ts` du catalogue, le relais du BFF `admin-panel`.
**→ A** : FE-094 lit `echeanceOuvrable` (date légale, date effective, motif, « Jours fériés non publiés ») ; l'écran de
la console qui publie les jours fériés par année, avec leur source (une story AP à créer par A). **→ C (FE-180)** :
l'onglet fiscal du dossier EBNL lit la route des obligations des EBNL.

## Preuves attendues

Specs pures (report : week-end, fériés, enchaînement, passage d'année, sans liste ; validation d'une publication ;
obligations EBNL : dates, systèmes, conditions, extraits présents dans le corpus) ; specs des services (calendrier de
dépôt, dérivation, publication et recalcul, route EBNL) ; specs des contrôleurs (droits) ; e2e des routes neuves et de
`GET /echeances` (vrais jetons et gardes, données doublées) ; invariants du dépôt ; lint, `nest build`, suites unitaires
et e2e de la CI ; OpenAPI régénéré. Aucune pile Docker : la CI de fiscal-service n'en lève pas.

## Livraison (2026-12-16)

**prospera-fiscal-service #109, `dev` `e4ad9c4`** (deux commits, `35fc554` puis `e4ad9c4` ; sans CI GitHub, sur preuves locales, Node 24 : commentaire « Preuves
locales » de la PR).

- Report pur `src/domain/jours-ouvrables/` (samedi à confirmer, dimanche, jours fériés publiés ; jusqu'à 31 jours
  sautés ; chaque année consultée nommée) ; `avecEcheanceOuvrable` appliqué à la dérivation des obligations et au
  calendrier de dépôt (`GET /echeances`, `date` et `resteEnJours` sur la date effective ; ligne `INDETERMINABLE` :
  `echeanceOuvrable: null`). Un pays sans règle (tout autre que `TG`) : `echeanceOuvrable: null`, aucun report.
- Module `jours-feries` : collection `jours_feries_publies` (index unique `jours_feries_par_version`), registre Mongo,
  recalcul des obligations non clôturées du pays dont la date du texte tombe dans l'année publiée (transaction, journal
  `OBLIGATION_REDERIVEE`, motif `JOURS_FERIES_PUBLIES`). `DROIT_INSUFFISANT` ajouté aux codes de la garde ; la
  publication est exemptée de `@ExigeDroitFiscal` (droit de la plateforme, invariant des routes d'écriture à jour).
- Module `obligations-ebnl` : référentiel `obligations-ebnl-tg.json` (`A_VALIDER_PAR_UN_FISCALISTE`), domaine pur,
  service (type d'entité du read-model, système de `GET /dossiers/:id/axes` de dossier-service, désormais lu :
  `systemeComptable`), route `GET /dossiers/:dossierId/ebnl/obligations-fiscales?exerciceId=`. Le registre des donateurs
  est nommé comme pièce, avec la route d'export de bilan-service (STORY-1235).
- `openapi.json` régénéré (trois routes neuves, `echeanceOuvrable` sur les échéances, les obligations et le calendrier).

**Écarts au contrat annoncé** (dits au journal de C, « ⚠ Contrats ») : (1) la « taxe professionnelle » de la fiche est
la **patente** du CGI (Art. 251), toujours à confirmer ; (2) trois refus de plus sur la route des EBNL :
`404 DOSSIER_INTROUVABLE`, `404 EXERCICE_INTROUVABLE`, `404 CABINET_INTROUVABLE` (jeton sans organisation) ; (3) la route
des EBNL est bornée à l'organisation (comme `GET /echeances`), pas au portefeuille du collaborateur.

**Preuves** : lint complet 0 ; `nest build` (prebuild compris) 0 ; unitaires 306/316 suites puis les 10 tombées rejouées seules, vertes (deux corrigées pour le nouveau contrat : `calendrier-portefeuille.service`, `echeances.controller` ; quatre délais du fil xlsx sous charge ; quatre suites Kafka avec la lib doublée par `moduleNameMapper`, le binaire natif ne se chargeant pas sur le poste) ; e2e 16/20 puis les 4 rejouées seules, vertes (`obligations.e2e` mis au nouveau contrat : samedi et dimanche reportés au lundi) ; OpenAPI régénéré ; **MongoDB réel** sous verrou (`mongo:7` en replica set) : `jours-feries.conformite` neuve 3/3 (versions immuables, publications simultanées, recalcul au journal chaîné, rejoué sans effet) et non-régression `obligations` 8/8, `calendrier-portefeuille` 10/10, `reports-echeance` 5/5, `alertes-echeance` 5/5. SHA testé `34c3531` ; commentaire « Preuves locales » de la PR. L'étape CI « binaire Kafka natif » n'est pas reproductible sur le poste.
