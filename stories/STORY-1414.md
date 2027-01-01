# STORY-1414 : un seul calendrier fiscal pour tous les dossiers du cabinet

Status: in-progress (groupe A) — fiche écrite le 2026-12-26 **avant le code**.

**Nature :** correction de dates fausses, puis contrat pour l’écran FE-094.
**Complexité :** forte.
**Épic :** FE-EPIC-005 côté écran ; fiscal côté serveur — **Dépôt :** `prospera-fiscal-service`, branche
`STORY-1412-calendrier-unique`, ancien numéro de cette story (base : chaîne fiscale `5040f56` + `c-report-social` `7cda4e0`).
**Ancrage :** STORY-305, 315, 318, 324, 539, 1165, 1236, 1319, 1320, 1391 ; NFR-F04, FR-F10, AD-17, AD-18.
**Accords :** C (26/12) a accepté a à f, corrigé, et relit avant tout dépôt ; choix de produit arbitrés par Fable le 26/12 par
délégation de l’utilisateur. En désaccord sur un fait du serveur, C fait foi.
**Hors story :** `dossier-service`, l’écran (FE-094), les éditions de paquet fiscal déjà publiées.

---

## Pourquoi

Le fiscal rend aujourd’hui **deux calendriers** pour les mêmes déclarations, avec des dates différentes :

- `GET /echeances` (STORY-539) : clôture + 4 mois pour tout le monde, un seul état (la DSF), sans savoir ce qui est déposé ;
- `GET /obligations/calendrier` (STORY-315) : les obligations dérivées du catalogue du paquet, avec le régime, le report au
  jour ouvrable, le dépôt et les alertes.

Le second est le bon. Il lui manque de quoi être cru : il suppose une clôture au 31 décembre, il n’a rien pour un dossier que
personne n’a calculé et ne le dit pas, et une date peut encore changer sous une déclaration déjà déposée.

## La règle

**Une échéance absente a toujours sa raison. Une date que Prospera ne sait pas prouver n’est pas rendue.**

## Ce qui doit être vrai à la fin

| # | Critère d’acceptation |
|:--:|---|
| **a — ce qui est déposé ne bouge plus** | |
| AC-1 | À partir de `DEPOSEE` (déposée, payée, clôturée), une nouvelle dérivation ne change aucun champ calculé : date, date légale, report, paquet, adresse, paramètres, assiette, base légale. Elle compte « inchangée » et n’écrit rien au journal |
| AC-2 | Même garde pour la publication des jours fériés et pour tout autre recalcul de date |
| **b — clôture hors du 31 décembre** | |
| AC-3 | DSF, solde et acomptes d’un exercice qui ne se clôt pas le 31/12 : aucune date, `motifNonDerivable: CLOTURE_NON_CALENDAIRE` |
| AC-4 | Les déclarations mensuelles du même exercice gardent leur date |
| AC-5 | Une obligation non déposée qui portait une date supposée la perd à la dérivation suivante, avec sa trace |
| **c — dépôt rejeté** | |
| AC-6 | Une obligation dont la version courante est rejetée est rendue « rejetée, à redéposer », jamais « déposée » ; en retard si sa date est passée |
| AC-7 | Elle reste dans les alertes, aux mêmes seuils qu’une obligation à déposer |
| AC-8 | Le geste humain reste : consigner un rejet ne change pas l’obligation d’étape à lui seul |
| **d — le calendrier dit ce qui lui manque** | |
| AC-9 | `GET /obligations/calendrier` rend `dossiersIncomplets[]` : dossier, motif (`AUCUN_EXERCICE`, `JAMAIS_CALCULE`, `CALCUL_ECHOUE`, `PAYS_SANS_REGLES`, `ANNEE_SANS_REGLES`, `REGIME_INCONNU`, `CALCUL_INCOMPLET`), depuis le constat de STORY-1319, dans la portée de l’appelant, hors pagination et hors filtres d’affichage |
| AC-10 | Chaque ligne sans date porte `motifNonDerivable` et son détail |
| AC-10 bis | Une échéance passée AVANT l’arrivée du dossier dans Prospera, sans dépôt consigné, le dit (`depotNonConsigne`) : l’écran écrit « Dépôt non consigné », jamais « en retard » |
| AC-11 | Un filtre (`aDeposer=true`) rend tout ce qui n’est pas déposé, toutes années confondues ; une déclaration rejetée, à redéposer, y est |
| **e — le taux de 80 %** | |
| AC-12 | L’édition `tg-dsf-1.6` ne porte plus le 80 %. `tg-dsf-1.5` garde ses octets |
| AC-13 | Une déclaration restée en 1.5 ne le voit plus non plus : il est retiré à la lecture |
| **f — le calcul part seul** | |
| AC-14 | Ouverture d’un exercice, changement de régime, nouvelle version des règles : la dérivation part sans geste, sans jeton d’utilisateur, sans droit demandé à personne. Le bouton garde le droit de préparer |
| AC-15 | Un autre service en panne : `CALCUL_ECHOUE` au constat, aucune obligation écrite, aucune date effacée, nouvel essai plus tard |
| AC-16 | Après un changement de régime, les obligations de l’ancien régime non déposées sont écartées avec leur raison ; les déposées restent |
| **g — un seul calendrier** | |
| AC-17 | `GET /echeances` n’existe plus, ni au manifeste des droits |

## Un essai par danger

| Danger relevé par C | Essai |
|---|---|
| Un recalcul change la date d’une déclaration déposée | dériver, déposer, changer le paquet, le régime et les jours fériés, dériver : la ligne est identique |
| La clôture hors 31/12 efface aussi les mensuelles | exercice clos le 30/06 : TVA datée, DSF, solde et acomptes sans date |
| Un rejet se lit « déposée » et sort des alertes | déposer, rejeter : la ligne le dit, l’alerte part |
| Le calcul automatique n’a pas de jeton | la dérivation automatique ne lit aucun service avec un jeton d’utilisateur |
| `dossier-service` en panne donne une forme « inconnue », la date connue s’efface | panne pendant un calcul automatique : la date est toujours là, le constat dit `CALCUL_ECHOUE` |
| Rien n’enlève les obligations de l’ancien régime | réel → synthétique : les non déposées écartées avec raison, la déposée intacte |

## Décisions

- **D-1414-1** — aucune date de remplacement pour une clôture hors du 31/12 : le corpus ne donne pas la règle, et
  balance-service refuse déjà ce cas sous le même code.
- **D-1414-2** — la garde de AC-1 est dans l’écriture (`MongoRegistreObligations.enregistrer`), dans sa transaction, pas chez les
  appelants : tout futur déclencheur en profite.
- **D-1414-3** — les alertes portent sur les échéances datées, non déposées, non écartées, dépassées de 31 jours au plus. Phrase
  de l’écran : « Les alertes du cabinet portent sur les échéances qui ont une date. Elles s’arrêtent 31 jours après cette date. »
- **D-1414-4** — les éditions 2024.2, 2025.2 et 2026.3 du paquet fiscal sont publiées et figées par leur empreinte dans balance,
  dossier et le catalogue : elles ne sont **pas** reconstruites. Sans la règle `reportJourNonOuvrable`, une échéance de la paie
  n’est pas reportée, et l’obligation le dit (`NON_DECLARE`).
- **D-1414-5** — un rejet consigné se recopie sur l’obligation dans la même transaction, sans changer son étape. Il vaut pour la
  version courante d’une déclaration « Déposée », et cesse de valoir dès que la suivante est ouverte. Un rejet consigné avant cette
  story n’est pas repris : aucun client n’a encore utilisé le service.
- **D-1414-6** — une échéance de la paie suit la seule règle de report recopiée de son paquet sur l’obligation. Le code de la taxe
  ne sert qu’à reconnaître une obligation de la paie qui n’a pas cette copie : elle garde la date du texte, et le dit
  (`NON_DECLARE`).
- **D-1414-7** — un dépôt rejeté n’est plus lu comme le premier dépôt : le montant à régler et le risque de pénalités sont dits
  « non calculables », avec leur raison (`DECLARATION_REJETEE`, `DEPOT_REJETE`), jamais un montant.
- **D-1414-8** — `CALCUL_INCOMPLET` : le calcul a abouti, mais une partie n’a pas pu être établie (une implantation, un associé, une
  entrée du catalogue illisible, un type d’entité changé depuis). Ce n’est ni un calcul jamais fait, ni un échec : sans ce
  sixième motif, le dossier passerait pour complet.
- **D-1414-9** — le format `tg-dsf-1.6` est le 1.5 sans la majoration de 80 %, qui vise une dissimulation (LPF Art. 121, 3e phrase).
  Elle s’écarte aussi à la lecture des accusés et des rejets déjà consignés ; rien n’est récrit en base.
- **D-1414-10** — la réponse du risque porte `regleConfirmee` : vrai seulement si **toutes** les règles utilisées par le calcul ont,
  dans le paquet, le statut `CONFIRME`. Absent ou autre statut : faux. Aucune édition publiée ne porte ce statut : aujourd’hui
  l’écran n’affiche donc aucun montant.
- **D-1414-11** — une file en base (`calculs_echeances`, une ligne par exercice) retient ce qui est à calculer. Elle s’écrit dans la
  transaction de l’événement reçu : exercice, dossier, régime décidé, droit fiscal. Une demande arrivée pendant un calcul n’est
  pas perdue.
- **D-1414-12** — le calcul automatique lit seulement la base du service : `dossier.axes.decides` et la forme juridique y sont
  recopiés. Ni jeton, ni appel à un autre service. Un fait qui n’est pas encore arrivé (dossier, forme juridique) est un échec à
  rejouer, jamais « inconnu » : rien n’est écrit.
- **D-1414-13** — nouvel essai après 1 minute, puis en doublant jusqu’à 6 heures. Règles pas encore publiées : un essai par jour,
  parce que l’écran promet que le calcul se fera. Droit fiscal absent : aucun essai, un nouvel événement relance.
- **D-1414-14** — AC-16 : l’écart se fait dans la même écriture que la dérivation. Une obligation que le cabinet a remise lui-même
  n’est plus écartée par le service. Celle que le service a écartée redevient active si elle est de nouveau due.
- **D-1414-15** — `GET /echeances` part avec son service et son calcul. Le manifeste `declarations` passe en 1.3.0 : la route n’y est
  plus, `dossier.axes.decides` y est. Le `calendrier` d’un paquet de **dépôt** reste déclaré et vérifié, mais aucune date n’en vient.

- **D-1414-16** — « des règles manquent » est deux motifs. `PAYS_SANS_REGLES` : le pays n’en a aucune pour ce type d’entité.
  `ANNEE_SANS_REGLES` : il en a pour une autre année, pas encore pour celle-ci. Les deux portent l’année et les pays.
- **D-1414-17** — le jour d’arrivée d’un dossier est celui de `dossier.created` (`occurredAt`), et de lui seul : ni une mise à jour,
  ni un message rejoué ne le posent ou ne le changent. Il se lit dans le fuseau du pays du dossier. « Avant l’arrivée » veut dire
  strictement avant ce jour. Jour inconnu : on ne dit pas « en retard ». Un dépôt rejeté a été consigné ici : il reste en retard.
- **D-1414-18** — chaque ligne déposée porte `depot` : le jour, et le **nom** de la personne qui l’a noté, jamais son identifiant ;
  `null` si le nom n’est pas connu.
- **D-1414-19** — chaque année incomplète porte ses exercices (`exerciceIds`) : l’écran recalcule sur place, sans les chercher.
- **D-1414-20** — chaque ligne porte `paquet { code, version }`, la version des règles qui l’a datée : l’écran cite sa source,
  comme l’arbitrage le demande (« version 1.5 »). L’empreinte ne sort pas. C’est la version sur laquelle l’obligation a été dérivée,
  jamais celle servie ce jour : une édition publiée ensuite ne change ni la date ni la version citée. Une nouvelle dérivation change
  les deux ensemble, sauf si la déclaration est déposée. `null` : l’obligation enregistrée ne porte pas de version ; la réponse ne
  met pas l’édition du jour à la place.
- **D-1414-21** — le classeur d’un dépôt se télécharge sous son extension (`.xlsx`). Elle vient du format qui a produit le fichier,
  jamais du nom donné par le client. Un dépôt déjà noté garde sa clé sans extension et se relit comme avant.
  Un livrable archivé (`.xlsx`, ou `.json` pour un formulaire) et la pièce d’un accusé (`.pdf`, `.png`, `.jpg`, `.xml`, d’après
  le type lu dans ses octets) suivent la même règle.
- **D-1414-22** — entre `dossier.created` et `dossier.updated`, la `version` du dossier décide, jamais l’ordre d’arrivée : ce sont
  deux topics, et rien ne garantit leur ordre. Un message plus ancien que l’état en place n’écrit rien et ne relance aucun calcul.
  À version égale (une republication) ou inconnue, la date du message départage. Une création reçue en retard pose seulement le jour
  d’arrivée du dossier. C’est la règle de cabinet, paie, ventes et ia.
  L’exercice suit la même règle (`ouvert`, `clos`, `rouvert` : trois topics) : un « clos » reçu après un « rouvert » ne le referme pas.
- **D-1414-23** — le calendrier rend `jour`, le jour auquel il compte les retards et les jours restants. L’écran affiche ce jour, et
  propose les années à partir de lui : l’horloge du poste ne sert plus.

## Limite connue, et le geste

Un dossier copié dans fiscal avant cette version n’a pas de jour d’arrivée : ses échéances passées se disent « Dépôt non
consigné ». Aucun client réel n’est dans ce cas. Pour poser ce jour, relire les topics `dossier.created` et `dossier.updated`
depuis le début : arrêter le service, effacer de `processed_events` les marques de ces deux topics, remettre à zéro leur groupe de
consommateurs, redémarrer. Seul `dossier.created` pose la date.

## Suites

- **La règle `reportJourNonOuvrable`** (encore `A_CONFIRMER`) entrera dans les prochaines éditions de toutes les années, 2027
  comprise, avec les réponses de l’expert-comptable et la loi de finances 2027. D’ici là, la retenue d’IRPP garde la date du texte.
- **Une troisième date** : `dossier-service` calcule `prochaineEcheance` (`src/modules/portefeuille/echeance`, acomptes d’IS),
  montrée dans la liste des dossiers. À remplacer par ce calendrier.
- **Une taxe d’année civile (patente, taxe foncière) ajoutée plus tard devra le dire au catalogue** : sinon la règle de clôture de
  AC-3 lui retirerait sa date à tort, pour un exercice clos hors du 31 décembre.
- **Le risque estimé lit encore les paliers 30, 40 et 80 %** du paquet fiscal, publié et figé. À la prochaine édition : un statut par
  règle dans `penalites` (lu par `regleConfirmee`), et le palier `DISSIMULATION` sorti de `retardDeDeclaration`. Les taux de 30 et
  40 % supposent une taxation d’office notifiée : ce n’est pas le cas d’un simple retard.
- **Une implantation déclarée ou fermée ne relance pas encore le calcul seule** : le bouton « Recalculer » le fait.
- **Les exercices reçus avant la mise en service** ne se calculent qu’au prochain événement de leur dossier, ou par le bouton.
- **FE-094** : l’écran, réécrit sur ce contrat.

## Pour l’expert-comptable (rien n’est tranché ici)

1. La date de dépôt d’un exercice clos hors du 31 décembre.
2. La date de dépôt d’une entreprise individuelle au régime réel, et la liste des formes juridiques du paquet.
3. Le 31 mars lié au régime synthétique (LPF Art. 56), et non à la forme juridique.
4. Le samedi compté comme non ouvrable.
5. Le taux d’un simple retard et sa base, pour estimer le risque.
6. (Voir D-1414-7.) Un dépôt fait dans les délais puis rejeté par l’administration : le nouveau dépôt, fait après l’échéance, est-il en retard ?
