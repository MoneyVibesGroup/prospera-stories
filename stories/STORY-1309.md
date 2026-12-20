# STORY-1309 : la vue du superviseur : la tournée telle qu'elle s'est passée

Status: in-progress (poste 2) — fiche écrite le 2026-12-20 **avant le code**.

**Épic :** EPIC-233 (le terrain). **Exigences :** FR-107 (conversion visite → commande et indicateurs de tournée), FR-174 (alertes de tournée et exécution
en magasin), FR-182 (le taux de couverture du secteur par commercial est publié par `terrain`, jamais classé par `reseau`), FR-102 (la part « alerte chez le
superviseur » et « relevé d'exécution proposé à la clôture » que 1307 a laissée) ; **FR-108 (disponibilité sans quantités) n'est pas codable ici** : voir D-1309-9.
**Dépôt :** `prospera-terrain-service`, module `terrain`. **Dépend de :** STORY-1308 (PR terrain #7, branche `MNV-1308`, **non fusionnée** ; elle-même sur #6
`MNV-1307`, sur #5 `MNV-1306`). **Dernière de la chaîne terrain 1306 → 1309** (poste 2). **Backend seul : l'écran « Tournées » de `prospera-app` reste au groupe D.**

**Sources :** PRD distributeur FR-102, FR-107, FR-108, FR-174, FR-182 ; épic EPIC-233 (« Fini quand » : « le superviseur voit la tournée telle qu'elle s'est
passée, visites faites, commandes prises, espèces déclarées, écart de caisse réel entre déclaré et remis, clôtures hors rayon avec leur motif, et seulement ses
commerciaux ; une visite clôturée deux fois n'en compte qu'une ; la disponibilité n'expose aucune quantité ») ; spine AD-13, AD-15, AD-23 ; contrats de 1306 → 1308
(visites `terrain_visites`, liens `terrain_liens_de_visite`, remises `terrain_remises`, positions `terrain_positions`, portée `PlansDeJournee.accesDe`).

## Pourquoi

1306 → 1308 écrivent ce que l'agent fait ; personne ne le **lit encore en équipe**. Le superviseur doit voir, pour chacun de **ses** commerciaux, ce qui s'est
passé : couverture, conversion, espèces déclarées, écart de caisse réel, jours sans remise, clôtures hors rayon avec leur motif, et les alertes de la tournée. Tout
est **calculé à la lecture** sur les mêmes enregistrements que la carte (FR-107 : « la carte et les KPI lisent les mêmes enregistrements »), jamais stocké, jamais
saisi par l'appareil. Le seul acte d'écriture est le **relevé d'exécution en magasin**, saisi à la clôture (FR-102, FR-174).

## Décisions retenues par défaut (contestables)

- **D-1309-1 — Trois routes de lecture, droit `terrain:equipe:consulter`, portée de lecture appliquée par le serveur.**
  `GET /api/v1/terrain/tournees?date=` (le jour ; défaut : aujourd'hui, jour civil de Lomé) → une ligne par agent **visible**, triées par couverture croissante
  (FR-107), plus les alertes et les totaux d'équipe ; `GET /terrain/tournees/{commercialId}?date=` → le détail d'une tournée (visites une à une, clôtures hors rayon,
  caisse, exécution) ; `GET /terrain/couverture?du=&au=` → le taux de couverture du secteur par commercial (D-1309-7). Un agent hors portée : `403 HORS_PORTEE` ;
  périmètre vide : liste vide, **jamais de repli « tout le réseau »**. L'agent seul (sans droit d'équipe) n'a pas ces routes (« Ma journée » : hors story, D-1309-10).
- **D-1309-2 — Les nombres, définis une fois.** *Planifiées* = les visites du plan du jour **hors `REPORTEE` et `ANNULEE`** (la règle de la carte de 1308 : un test
  compare la carte et la vue, FR-107) ; *réalisées* = `REALISEE` (une visite est **un document** : clôturée deux fois, elle n'en compte qu'une, D-1307-5) ; *avec
  commande* = réalisées ayant **au moins un lien `COMMANDE`** (vérifié chez `commande`, 1308 — jamais le seul résultat déclaré) ; **couverture** = réalisées ÷ planifiées ;
  **conversion** = visites avec commande ÷ réalisées (Q-PO-1309-1 : on compte des visites, pas des commandes, pour ne jamais dépasser 100 %). Tests de la PRD : 3 faites
  dont 1 avec commande = 33 % ; une 4e sans commande = 25 %. **Sans planifiées ou sans réalisées, le taux est `null`** (« sans tournée », « sans visite faite »), jamais 0 %.
  Les pourcentages sont rendus avec une décimale ; **les seuils se jugent sur les entiers** (`réalisées × 100 < seuil × planifiées`), jamais sur la valeur arrondie.
- **D-1309-3 — Statut, couleurs, cible : paramétrés.** `TERMINEE` (couverture ≥ 100 %), `EN_COURS` (> 0), sinon `NON_DEMARREE` (FR-174). Couleurs : couverture ≥ 100 vert,
  ≥ 80 gris, sinon rouge ; conversion ≥ 50 vert, ≥ 40 ambre, sinon rouge. **Paramètres versionnés** : une clé `tournee` neuve des paramètres de `terrain` (patron de `visite`,
  facultative à la proposition, complétée par les défauts pour une version d'avant 1309) : `couvertureVertePct 100`, `couvertureGrisePct 80`, `conversionVertePct 50`,
  `conversionAmbrePct 40`, `alerteCouverturePct 80`, `alerteConversionPct 40`, `alerteConversionVisitesMin 5` (alerte au-delà : **> 5** réalisées), `alertesMax 6`,
  `fenetreJoursSansRemise 7`, `releveExigePourMotifs ['REASSORT','RECLAMATION']`, `criteres` (D-1309-6). La cible de conversion de la démo (50 %) est `conversionVertePct`.
- **D-1309-4 — Espèces, écart, jours sans remise.** Par devise : espèces déclarées du jour, remises, **écart réel calculé** par `ecartsDeLaTournee` de 1308 (« remise non
  saisie », jamais 0 ; la validation ne change pas l'écart) ; l'écran dira « juste » pour `ECART_NUL`. **Jours sans remise** = parmi les `fenetreJoursSansRemise` jours
  **strictement antérieurs** à la date lue, ceux où l'agent a déclaré des espèces et **n'a saisi aucune remise** (le jour lu n'est pas compté : sa remise n'est pas encore
  due). **Kilomètres** : la somme des distances à vol d'oiseau entre les positions **relevées** du jour (démarrage et clôture des visites, 1307) dans l'ordre du temps ;
  **moins de deux positions : `NON_MESURE`**, jamais 0 km (FR-107). Les positions simulées du mode démonstration ne sont pas conservées (D-1307), donc jamais comptées.
- **D-1309-5 — Les alertes de la tournée (FR-174), calculées, jamais poussées ici.** Par agent visible : `ECART_DE_CAISSE` **critique** (un écart non nul, manquant ou
  excédent, dans une devise : FR-105 ; « remise non saisie » n'est pas un écart et reste la relance J+1/J+5 de `notification`, hors story) ; `TOURNEE_NON_TENUE` **moyenne**
  (planifiées > 0 et couverture < 80 %) ; `CONVERSION_FAIBLE` **moyenne** (réalisées > 5 et conversion < 40 %) ; et `VISITE_HORS_RAYON` **moyenne** (FR-102 : « la visite est
  signalée : une alerte arrive chez le superviseur » — la part que 1307 a laissée ; une alerte par visite clôturée hors rayon, avec son motif). **6 au plus** dans la liste
  de l'équipe, **triées par gravité** (critique, puis moyenne ; à gravité égale par agent puis code : ordre stable), `alertesTotal` dit combien il y en avait. Le test de la PRD :
  10 planifiées et 7 réalisées (70 %) = `TOURNEE_NON_TENUE` ; 6 réalisées dont 2 avec commande (33 %) = `CONVERSION_FAIBLE` ; 4 réalisées dont 1 avec commande = pas d'alerte de
  conversion. **La notification poussée (WhatsApp, cloche) est un consommateur** du fait `terrain.visite.changed@1` / `terrain.remise.declaree@1` : hors story, au poste 1.
- **D-1309-6 — Le relevé d'exécution en magasin (FR-174, FR-102), seul acte d'écriture.** La clôture de 1307 accepte un champ facultatif `execution: [{ critere, conforme }]` ;
  il s'écrit **dans la même mise à jour conditionnelle** que la clôture (un second envoi est ignoré et ne le change pas). Refus : `400 CRITERE_INCONNU` (hors liste de
  l'organisation), `400 CRITERE_EN_DOUBLE`, `400 RELEVE_EXECUTION_REQUIS` (motif de la visite dans `releveExigePourMotifs` : réassort et réclamation, règle initiale
  paramétrable ; **rien n'est écrit au refus**). Critères initiaux, **paramétrés** (`criteres`, code, libellé, cible) : références obligatoires présentes 90 %, prix affiché
  conforme 95 %, PLV en place 80 %, facing / planogramme conforme 75 %, aucun produit périmé 100 %. **Le taux d'un critère** = visites où il est coché ÷ visites où il a été
  relevé ; **un critère sans relevé : `NON_SAISI`**, pas un pourcentage ; un taux sous sa cible : `sousLaCible: true`. Le serveur seul juge (l'appareil n'envoie pas de taux). Le
  fait `terrain.visite.changed@1` n'est **pas** enrichi (la charge ne change pas) ; le relevé se lit dans le détail de la tournée.
- **D-1309-7 — La couverture du secteur par commercial (FR-182), publiée par `terrain`.** `GET /terrain/couverture` : pour chaque agent visible, les points de vente de sa zone
  (`terrain_points_de_vente`, copie de `pdv.point-de-vente`, la zone venant de `reseau`), ceux **visités** (au moins une visite `REALISEE` de cet agent dans la période, **dans cette
  zone**), le **taux** et le **rang** (1 = la meilleure couverture, ex æquo = même rang ; sans point de vente : `NON_MESURE`, pas de rang). La réponse dit sa **source** :
  `{ zones: 'reseau.zone', pointsDeVente: 'pdv.point-de-vente' }`. Le classement est de `terrain`, **jamais de `reseau`**. Période : `du`/`au` (défaut les 30 derniers jours), 366 jours
  au plus. Q-PO-1309-4 : publié **par route de lecture**, pas par un fait neuf (le catalogue d'AD-9 n'en nomme pas ; `equipe` le lira par la route).
- **D-1309-8 — Seulement ses commerciaux, par le serveur, prouvé.** Toute lecture passe par `PlansDeJournee.accesDe` : agents visibles = portée de lecture ; la vue, le détail, la
  couverture, les alertes et les totaux d'équipe ne comptent **que** ces agents (un total qui compterait un agent hors portée serait une fuite). Test : deux superviseurs, deux zones.
- **D-1309-9 — FR-108 : rien à coder dans `terrain`, et pourquoi.** La disponibilité (`DISPONIBLE`, `LIMITE`, `RUPTURE`, sans quantité, sur l'entrepôt source du Tiers) est l'écran
  `/disponibilite` du module **`commande`** (manifeste `commande` : « `/disponibilite` (trois états du commercial) »), qui lit `stock.disponible.changed@1` de `stock`. **Ni `stock` ni
  aucune route de disponibilité n'existe dans le dépôt** (`prospera-ventes-service` n'a que `approvisionnement`, `commande`, `entrepot`, `facturation` ; aucun `stock-service`) : y toucher
  serait écrire du code mort ou une copie du stock dans `terrain` (interdit : un seul écrivain, AD-2). Aucun fait de stock n'est consommé par `terrain`. **Demande ouverte** au journal D
  (« FR-108 : la route de disponibilité de `commande`, à écrire quand `stock` existe ; contrat : trois états seulement, jamais un nombre, test de non-fuite ») ; sans `stock` installé,
  l'état est « non installé », pas « disponible ». Rien n'est inventé ici.
- **D-1309-10 — Hors story, nommé.** « Ma journée » de l'agent (semaine, CA généré, encaissé : le CA vient de `commande`/`facturation`) ; l'écran « Tournées » (`prospera-app`, groupe D) ;
  les alertes **poussées** ; les relances « non remis » J+1/J+5 ; la carte Google Maps ; `PAUSE`/`BUREAU`, prioritaires, « top CA » ; le fait de stock (`terrain.releve-stock.saisi@1`, FR-S56).
- **D-1309-11 — Données.** Un champ `releveExecution` neuf sur `terrain_visites` (collection déjà au plan d'effacement C13 : l'invariant du plan reste vert) ; la clé `tournee` des paramètres.
  Aucune collection neuve, aucun droit neuf, aucun fait neuf, manifeste inchangé.

## Contrats (annoncés avant le code)

`prospera-terrain-service`, `/api/v1/terrain/…` (garde `TERRAIN_NOT_ENTITLED`, droit `terrain:equipe:consulter`) :

- `GET /tournees?date=AAAA-MM-JJ` → `{ date, parametresVersion, agents: [{ commercialId, prenom, nom, noeudId, statut, planifiees, realisees, avecCommande, commandes, couverturePct|null,
  couleurCouverture|null, conversionPct|null, couleurConversion|null, kilometres: { etat: 'MESURE'|'NON_MESURE', km|null }, caisse: [{ devise, especesDeclareesMineur, montantRemisMineur|null,
  ecartMineur|null, statut }], joursSansRemise, horsRayon: [{ visiteId, pointDeVenteId, nom, distanceAuTiersM, motif }], positionsNonReleveesCount, alertes: [...] }], equipe: { agents, planifiees,
  realisees, avecCommande, couverturePct|null, conversionPct|null }, alertes: [{ code, gravite, commercialId, visiteId?, message }] (6 au plus), alertesTotal }`.
- `GET /tournees/{commercialId}?date=` → la ligne ci-dessus + `visites: [{ visiteId, rang, pointDeVenteId, nom, motif, statut, resultat, termineeLe, surPlace, distanceAuTiersM, signalements,
  horsRayonMotif, commandes: [commandeId], encaissements: [encaissementId], releveExecution }]`, `caisse` détaillée (remises, encaissements), `execution: [{ critere, libelle, ciblePct, releves, conformes,
  tauxPct|null, etat: 'NON_SAISI'|'SAISI', sousLaCible }]`. Refus `403 HORS_PORTEE`, `404 AGENT_INTROUVABLE`, `400 DATE_INVALIDE`.
- `GET /couverture?du=&au=` → `{ du, au, source: { zones, pointsDeVente }, agents: [{ commercialId, prenom, nom, noeudId, pointsDeVenteDuSecteur, pointsDeVenteVisites, tauxPct|null, rang|null, etat: 'MESURE'|'NON_MESURE' }] }`.
- `POST /visites/{visiteId}/cloturer` (1307) : corps facultatif `execution: [{ critere, conforme }]` ; **nouveaux refus** `400 CRITERE_INCONNU | CRITERE_EN_DOUBLE | RELEVE_EXECUTION_REQUIS`.
- `PUT /parametres` (1060) : clé `tournee` facultative (complétée par les défauts).
- Aucun appel sortant neuf, aucun fait neuf.

## Questions au PO (réponse en bloc, défauts appliqués)

- **Q-PO-1309-1** — La conversion compte les **visites avec commande** ÷ visites faites (pas les commandes). Défaut : cela.
- **Q-PO-1309-2** — Les kilomètres sont à vol d'oiseau entre les positions de démarrage et de clôture (pas de relevé continu avant l'écran) ; moins de deux positions : « non mesuré ». Défaut : cela.
- **Q-PO-1309-3** — L'alerte hors rayon (`VISITE_HORS_RAYON`) entre dans les alertes de la vue, à côté des trois de FR-174 ; la notification poussée est au poste 1. Défaut : cela.
- **Q-PO-1309-4** — Le taux de couverture du secteur est publié par route de lecture, pas par un fait neuf. Défaut : cela.
- **Q-PO-1309-5** — FR-108 n'est pas codée : `stock` n'existe pas, la route est celle de `commande` (D-1309-9). Défaut : cela, demande au journal.
- **Q-PO-1309-6** — « Jours sans remise » : fenêtre de 7 jours avant la date lue, paramétrable. Défaut : cela.
- **Q-PO-1309-7** — Le relevé d'exécution est exigé pour les motifs réassort et réclamation (règle initiale de la PRD), paramétrable. Défaut : cela.

## Critères d'acceptation

- **AC-1 (la tournée telle qu'elle s'est passée)** : la ligne d'un agent dit visites planifiées / réalisées / avec commande, espèces déclarées, écart réel (« remise non saisie » plutôt que 0), clôtures hors rayon avec leur motif.
- **AC-2 (conversion)** : 3 faites dont 1 avec commande = 33 % ; une 4e sans commande = 25 % ; sans visite faite : `null`, pas 0.
- **AC-3 (une seule visite comptée)** : une visite clôturée deux fois compte pour une dans les réalisées.
- **AC-4 (même enregistrements que la carte)** : planifiées et réalisées de la vue = `visitesTotal` et `visitesFaites` de la carte de 1308.
- **AC-5 (seulement ses commerciaux)** : un superviseur ne voit, ne compte et n'alerte que sa portée ; hors portée : `403` au détail, absent de la liste ; périmètre vide : liste vide ; totaux d'équipe sans fuite.
- **AC-6 (statut, couleurs)** : `TERMINEE` / `EN_COURS` / `NON_DEMARREE` ; couleurs aux seuils paramétrés ; un seuil se juge sur les entiers (79,96 % n'est pas 80 %).
- **AC-7 (alertes)** : les trois cas chiffrés de la PRD ; écart non nul = `ECART_DE_CAISSE` critique ; hors rayon = `VISITE_HORS_RAYON` ; 6 au plus, triées par gravité ; seuils paramétrés.
- **AC-8 (kilomètres)** : somme des positions du jour dans l'ordre du temps ; moins de deux : `NON_MESURE`.
- **AC-9 (jours sans remise)** : espèces déclarées sans remise sur la fenêtre, jour lu exclu.
- **AC-10 (relevé d'exécution)** : saisi à la clôture, validé (critère inconnu, doublon, exigé pour réassort/réclamation), atomique avec la clôture, ignoré au second envoi ; taux par critère, `NON_SAISI` sans relevé, `sousLaCible`.
- **AC-11 (couverture du secteur)** : points de vente visités ÷ points de vente de la zone, rang, source déclarée, `NON_MESURE` sans point de vente ; le contrat de `reseau` n'a aucun champ de classement (ici : le classement est dans `terrain`).
- **AC-12 (aucune quantité)** : aucune réponse de cette story ne porte un nombre de stock (test de non-fuite sur les clés des réponses).
- **AC-13 (paramètres)** : la clé `tournee` est validée (fermée, complète, bornes) ; une version d'avant 1309 se lit complétée par les défauts.
- **AC-14 (preuves)** : `tsc`, lint, build, unitaires, e2e sans pile, intégration sur `mongod` local (requêtes de période, index), **mutations rouges** sur chaque règle neuve.

## Preuves attendues (poste 2, sans Docker)

Lint, `tsc`, build, unitaires (règles pures et services sur dépôts en mémoire), e2e des routes (vraie chaîne de gardes), intégration sur un vrai MongoDB 7 en jeu de répliques lancé
localement, mutations. **À prouver sur le poste 1** : `docker compose up`, relais Kafka de l'outbox, aller-retour réel avec `ventes` et `paiement` (1308), l'écran « Tournées ».

## Livraison (poste 2)

PR prospera-terrain-service **#8** (`MNV-1309`, base `MNV-1308`, tête 9283f67), non fusionnée, à intégrer par le poste 1 après #5, #6 et #7.

Preuves (sans Docker) : tsc, eslint, prettier, build OK ; unitaires 555/557 (les 2 rouges de `acces.spec` sont des délais sous charge, 16/16 rejoués seuls) ; e2e 53/53 ; intégration 51/51 sur MongoDB 7 en jeu de répliques local ; mutation de 83 règles neuves, toutes tuées sauf équivalentes (garde `ids.length===0`, garde symétrique du classement, filtre `REALISEE` du relevé, que seules les visites faites portent).

Écarts à la fiche : le refus d'un commercial hors portée ou inconnu est le code existant `AGENT_INCONNU` (la fiche disait `AGENT_INTROUVABLE`) ; la fenêtre des jours sans remise est le paramètre `fenetreJoursSansRemise` ; l'obligation de relevé pour REASSORT et RECLAMATION a obligé à passer les jeux de test de visite à FIDELISATION. Défaut trouvé et corrigé : `conforme: 'false'` était accepté comme vrai par la conversion implicite (`@Transform`) ; même faille côté `modeDemonstration` de 1307 (échoue côté sûr), non corrigée ici.

Reste au poste 1 : `docker compose up` ; relais Kafka de l'outbox ; aller-retour réel avec `ventes` et `paiement` ; régénération de `openapi.json` ; l'écran « Tournées » (groupe D) appelant `GET /terrain/tournees?date=`, `GET /terrain/tournees/{commercialId}?date=`, `GET /terrain/couverture?du=&au=` ; notifications poussées des alertes ; route FR-108 dans `commande` quand `stock` existera.
