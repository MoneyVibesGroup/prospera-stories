# STORY-1318 : Le reporting mensuel, corrigé pour le dirigeant

Status: in-progress — contrat publié le 2026-12-24, points au PO tranchés le même jour (§ 14). **Code écrit le 24/12**
(relais de A pour B). Côté auth : **fusionné le 26/12** (prospera-auth-service#109, dev `30d0308`). Côté comptabilité : dans la
chaîne `MNV-chaine-comptabilite-25-12`, lot de tests en file. Décisions du
code : § 17. Rien n'est joué sur une vraie base ni un vrai Kafka.

**Épic :** EPIC-276 · **Points :** 8 · **Dépôts :** `prospera-comptabilite-service` ; `prospera-auth-service` (une petite
lecture, § 7) ; `prospera-stories`. **Corrige :** STORY-1164 (livrée), à la demande de A pour FE-165.
**Code relu** : comptabilité `origin/dev` `2501492`, auth `origin/dev` ; maquette validée `prototypes/prospera-prototype.html`
(écran du reporting mensuel). La lecture de fiscal-service (§ 4) a été lue par C, rien n'a été exécuté.

---

## 1. Ce qui est constaté dans le code

| Demande de A | Constat |
|---|---|
| Le PDF montre des identifiants | Confirmé : `rapport.ts` écrit `Dossier <id> — exercice <id>`, une empreinte sous le titre, et le nom de la table de formules en pied. Aucun nom n'est lu. |
| Échéances sans la TVA | Confirmé : la lecture est `GET fiscal/echeances` (paquets de dépôt). Liste vide → le PDF écrit « Aucune échéance fiscale calculée ce mois-là. » |
| Champs de la maquette absents | Confirmé : le DTO n'a ni charges, ni série, ni trésorerie par nature, ni échéancier. |
| Pas d'aperçu | Confirmé : le PDF n'existe qu'après l'envoi (404 `REPORTING_NON_ENVOYE`). |
| Signe perdu | Confirmé : `montantCourt` rend la valeur absolue. Touche la marge, les ventes et le disponible. |
| Titres vides | Confirmé : le mot accepte deux textes vides ; « Faits marquants » et « Décisions attendues » sortent alors sans texte. |
| Envoi sans compte client | Confirmé : aucun contrôle des destinataires avant de figer. |

## 2. Les noms (bloquant)

| Nom | D'où il vient | S'il manque |
|---|---|---|
| L'entreprise | `raisonSociale` du dossier, dans la réponse de `GET {dossier}/dossiers/{id}` que la comptabilité **lit déjà** à chaque demande (jeton du membre). `DossierLu` la garde. | Dossier muet : 503 `DOSSIER_SERVICE_INDISPONIBLE`, comme aujourd'hui (rien n'est lisible). Réponse sans `raisonSociale` : même 503, « hors contrat ». |
| Le cabinet | `name` de `GET {auth}/organizations/me` (jeton du membre ; tout utilisateur du cabinet). | Lecture : `entete.cabinet.nom: null`. Aperçu : « votre cabinet ». **Envoi : refusé, 503 `REPORTING_NOM_INDISPONIBLE`**, « Réessayez dans un instant. » Rien n'est figé. |

Jamais un identifiant à la place d'un nom : ni dans le PDF, ni dans `messages[]`, ni dans un refus. `dossierId` et
`exerciceId` restent dans le JSON pour l'écran. Quand le dossier est la comptabilité du cabinet lui-même (les deux noms
égaux), le nom n'est écrit qu'une fois.

## 3. Champs ajoutés (ajouts seuls ; entiers signés en francs)

Tout se calcule dans le **même instantané** que le reste, sur les **écritures validées** datées au plus tard au dernier
jour du mois. Les brouillards n'entrent nulle part. Les « chiffres du mois précédent » ne sont **pas** ajoutés : l'écran
relit la route pour le mois d'avant.

### 3.1 Charges

`chiffres.{mois,cumul,moisN1,cumulN1}.charges` : la somme des postes de charge `RC` → `RS` du compte de résultat
(`compteDeResultat`, table de passage déjà embarquée), c'est-à-dire tout sauf `RA` et `RB`, déjà retirés de la marge.

`charges.total` = `chiffres.mois.charges`. `charges.totalPrecedent` = le même total sur le mois d'avant du même exercice ;
`null` au premier mois de l'exercice (on ne remonte pas en N-1). `charges.lignes[]` = `{code, libelle, montant,
precedent}`, triées par montant décroissant ; une ligne à 0 ce mois et le mois d'avant est omise ; un montant peut être
négatif (reprise, variation de stock) ; `precedent: null` au premier mois, `0` si le mois d'avant n'avait rien.

| `code` | `libelle` | Postes |
|---|---|---|
| `PERSONNEL` | Les salaires et cotisations | `RK` |
| `SERVICES` | Loyers, énergie, assurances et services | `RE`, `RF`, `RH` |
| `MATIERES` | Les matières et fournitures | `RC`, `RD` |
| `TRANSPORTS` | Les transports | `RG` |
| `IMPOTS` | Impôts et taxes | `RI`, `RS` |
| `FINANCIERS` | Intérêts et frais bancaires | `RM`, `RN` |
| `AMORTISSEMENTS` | Le matériel qui s'use (amortissements) | `RL` |
| `AUTRES` | Autres charges | `RJ`, `RO`, `RP`, `RQ` |

Le total des lignes égale `charges.total`. Le résultat n'égale pas « marge − charges » quand il y a d'autres produits
(`TC` et suivants) : l'écran ne doit pas l'écrire comme une soustraction.

### 3.2 Série du chiffre d'affaires

`serieChiffreAffaires[]` : une entrée par mois de l'exercice, dans l'ordre : `{periode, montant, periodeN1, montantN1}`.
`montant` suit la règle de `chiffres.mois.chiffreAffaires` ; `null` après le mois demandé. `montantN1` : le même mois de
l'exercice précédent **s'il est tenu ici et clos** (règle de `leMemeMoisDeN1`, D-1164-4) ; sinon `null`. Un mois clos sans
vente vaut `0` ; `null` veut dire « pas de chiffre », jamais zéro. Un mois dont `montantN1` est `null` laisse un trou dans la
courbe de l'an dernier ; il n'est ni tracé à zéro, ni relié à ses voisins.

### 3.3 Trésorerie par nature

`tresorerie.repartition` = `{banque, caisse, mobileMoney, autres}`, soldes au dernier jour (débit − crédit) :
`banque` = comptes `52` et `53` (négatif = découvert) ; `caisse` = `57` ; `mobileMoney` = `552` (les portefeuilles sont
des `5520…`) ; `autres` = `tresorerie.disponible` − les trois (titres, valeurs à encaisser, crédits de trésorerie, autre
monnaie électronique). La somme des quatre égale donc toujours `disponible` : on ne recalcule pas la trésorerie.

### 3.4 Clients et fournisseurs par échéance

`echeancier.{clients,fournisseurs}` = `{total, echu, echuPlusDe30Jours, sous30Jours, plusTard}`, depuis les lignes de
`auxiliaires.lignesAAger` (les mêmes que la balance âgée et la prévision), en restes non lettrés (`resteSigne`).
Échéance = `echeance`, sinon la date de l'écriture (une ligne sans échéance est donc échue dès le lendemain). Avec `au` le
dernier jour du mois : `echu` : échéance < `au` (même règle que `delais.creancesEchues`) ; `echuPlusDe30Jours` : partie de
`echu` d'échéance < `au` − 30 ; `sous30Jours` : `au` ≤ échéance ≤ `au` + 30 ; `plusTard` : au-delà.
`total` = `echu` + `sous30Jours` + `plusTard`. Clients : débit positif. Fournisseurs : crédit positif (montants à payer).
Un reste de sens contraire (avance, avoir non lettré) se retranche dans sa case. `salariés` hors champ. Ce total vient des
lignes de tiers ; `delais.creancesClients` vient du bilan : ils peuvent différer (écriture sans tiers), l'écran affiche
celui de `echeancier` dans ce tableau.

### 3.5 Solde à 30 jours sans les clients en retard

`tresorerie.a30JoursSansRetards` = `{au, encaissements, decaissements, solde}`, calculé par le serveur :
`solde` = `disponible` + `encaissements` − `decaissements`.

- **Ce qui entre** : pour chaque client, `A` = ses restes à encaisser d'échéance entre `au` et `au` + 30 ; `R` = ses restes
  en retard (échéance < `au`) ; `C` = ses avances et avoirs non lettrés, en valeur absolue. Sa part =
  max(0, `A` − max(0, `C` − `R`)). **Aucune créance en retard n'entre** ; un paiement reçu non lettré éponge d'abord le
  retard, le surplus diminue ce qui reste à venir (l'argent est déjà dans le disponible).
- **Ce qui sort** : les restes dus aux fournisseurs d'échéance ≤ `au` + 30, **dettes en retard comprises**, comme la
  prévision à 30 jours.
- **N'entrent pas** (comme les horizons 30 et 60) : salaires, cotisations, impôts, emprunts.

## 4. Les échéances du mois suivant (bloquant)

**Notre sortie ne dépend pas de la source.** `obligations` garde `statut`, `mois`, `raison`, `echeances[]` et gagne
`fiscal`, `social`, `complet`, `sansDate[]`.

- `fiscal.etat` et `social.etat` : `DISPONIBLE` (calendrier établi et lu en entier), `NON_ETABLI` (pas de calendrier /
  cotisations non suivies), `INCONNU` (on ne peut pas le savoir), `INDISPONIBLE` (source muette ou refus).
- `complet` : vrai seulement si `fiscal` et `social` sont `DISPONIBLE` et qu'aucun plafond n'a été atteint.
- `statut` (conservé) : `INDISPONIBLE` si les deux le sont, `DISPONIBLE` sinon.
- `echeances[]` : `{taxe, libelle, etat, periode, date, statut, deposee, payee, aRappeler, mention}` (`etat` = le libellé, gardé ; `statut` =
  l'état de la déclaration chez fiscal-service, `A_PREPARER` … `CLOTUREE`, et non plus la constante `CALCULEE` ; `periode` =
  `{debut, fin}`, ou `null` pour un acompte) ;
  `sansDate[]` : les mêmes sans `date`, « date à confirmer ».

**Règle : jamais « aucune échéance » tant que `complet` n'est pas vrai.** Phrases du PDF et de l'écran :

| Cas | Phrase (après les lignes connues, s'il y en a) |
|---|---|
| `complet` et aucune ligne `aRappeler` | « Rien de particulier à payer en {mois} pour ce dossier. » |
| `fiscal` `NON_ETABLI` | « Calendrier fiscal non établi : échéances fiscales non disponibles. » |
| `social` `NON_ETABLI` | « Cotisations non suivies ici : voyez-les avec votre cabinet. » |
| `INCONNU`, `INDISPONIBLE`, ou `complet: false` sans autre phrase ; **aucune ligne écrite** | « Échéances non disponibles : voyez-les avec votre cabinet. » |
| Le même cas, **après au moins une ligne écrite** | « D'autres échéances sont possibles : voyez-les avec votre cabinet. » |

**`aRappeler` et `mention`**, servis sur chaque ligne d'`echeances[]` et de `sansDate[]`. L'écran et le PDF ne listent que
les lignes `aRappeler`, et écrivent « {libelle} ({période}) : au plus tard le {date} ({mention}) », ou « : date à confirmer
({mention}) » ; `mention: null` : pas de parenthèse. Ils viennent de `reglement` (fiscal-service, STORY-1319) ; sans lui, rien
n'est affirmé sur le paiement.

| `reglement.etat` | `aRappeler` | `mention` |
|---|---|---|
| `NON_DEPOSEE` | `true` | `null` |
| `REGLEMENT_PARTIEL` | `true` | « déclarée ; reste {montant} FCFA à payer » (« 150 000 ») ; `reste` absent : « déclarée ; reste un montant à payer » |
| `DEPOSEE_SANS_REGLEMENT` | `true` | « déclarée ; aucun règlement enregistré » |
| `RESTE_A_RELIRE` | `true` | « déclarée ; règlement à vérifier » |
| `RIEN_A_REGLER`, `SANS_MONTANT`, `REGLEE_A_CONFIRMER`, `PAYEE`, ou `payee: true` | `false` | `null` |
| absent ou inconnu, `deposee: true` | `true` | « déclarée ; à payer s'il reste un montant dû » |
| absent ou inconnu, `deposee: false` | `true` | `null` |

**La source** : le code lit la lecture unique de C, `GET {fiscal}/dossiers/{id}/obligations/echeances?echeanceDu=&echeanceAu=`
(STORY-1319, fiscal-service #116), et elle seule. Tant qu'elle n'est pas déployée, fiscal-service répond 404 :
« Échéances non disponibles : voyez-les avec votre cabinet. » Correspondance des états : `ETABLI` → `DISPONIBLE`,
`A_CONFIRMER` → `INCONNU`, `NON_ETABLI` → `NON_ETABLI`. Ce qui suit, écrit avant elle, n'est **pas codé**.

**La source, avant cette lecture** (réponse de C) : `GET {fiscal}/obligations/calendrier?dossierId=` au jeton du membre ; on ne la
cumule **pas** avec `GET /echeances` (la DSF y serait en double), qui n'est plus lu.
1. `annee` est l'année de l'obligation, pas de l'échéance : pour un mois de l'année N, lire N et N-1, puis filtrer sur la date.
2. Date = `echeance` si `reportee` ; sinon `echeanceOuvrable.dateEffective` s'il y en a une ; sinon `echeance`. Le mois se
   filtre sur cette date. `echeance: null` → `sansDate[]`.
3. Pages : suivre `suivant` avec `apres` jusqu'à `null` (200 par défaut, 500 au plus) ; plafond propre atteint : `complet: false`.
4. Aucune ligne de l'année, relue sans filtre de mois → `fiscal` `NON_ETABLI` ; aucune ligne `COTISATIONS_SOCIALES` →
   `social` `NON_ETABLI`. Un dossier hors de la portée fiscale du membre rend aussi une liste vide : le texte reste « non
   disponibles ».
5. 403, 404, délai, réponse hors contrat → `INDISPONIBLE`.

**La source, ensuite** : C a accepté une lecture unique (`echeanceDu`, `echeanceAu`, `etabli {fiscal, social}` à trois
états, dont « on ne peut pas le savoir » → `INCONNU` ; `complet: false` à un plafond ; 404 hors portée, inconnu ou archivé
→ `INDISPONIBLE`). Elle se branchera sans changer ce contrat.

## 5. Aperçu avant l'envoi

`GET /api/v1/dossiers/{dossierId}/exercices/{exerciceId}/reporting/mois/{periode}/apercu` →
`200 application/pdf`, droit `comptabilite:dossier:consulter`. Le PDF de ce que l'envoi figerait maintenant, marqué en
tête « APERÇU — non envoyé ». **Rien n'est écrit, figé, numéroté, rangé ni publié.** Mêmes refus que la lecture
(`PERIODE_NON_CLOSE`…). Après un envoi, l'aperçu reste le calcul du moment ; le PDF envoyé reste
`…/pdf?version=`.

## 6. Ce qui est figé, et quand

**Aujourd'hui, l'envoi recalcule tout et fige les chiffres du moment de l'envoi, pas ceux de la clôture.** En pratique :
- les écritures d'un mois clos ne changent pas (`PERIODE_CLOSE`), **sauf les à-nouveaux** de l'exercice précédent passés
  après la clôture de janvier (D-1147-8, D-1164-5) ; `balance.concordeAvecLaCloture` le signale ;
- un **lettrage** saisi après la clôture entre des lignes du mois change le retard et la prévision, sans toucher la balance ;
- échéances, mot et N-1 sont lus au moment de l'envoi ; un mois rouvert n'est plus envoyable avant d'être reclos.

On garde ce comportement (PO 1, tranché) et on le **dit** : champ `arrete`, servi à la lecture et calculé de même pour l'aperçu et l'envoi, = `{calculeLe, ecrituresDepuisLaCloture,
lettragesDepuisLaCloture}` — `ecritures…` = `!concordeAvecLaCloture` ; `lettrages…` = un lettrage ou un délettrage créé
après `cloture.clotureLe` et daté au plus tard `au`. Le PDF (aperçu compris) écrit « Chiffres arrêtés le {date} » et, si l'un des deux est
vrai, « Depuis la clôture du mois, des écritures ou des paiements rattachés à leurs factures sont arrivés : ce document
en tient compte. » L'écran, lui, avertit avant l'envoi : « Des écritures sont arrivées depuis la clôture de ce mois.
Vérifiez les chiffres avant d'envoyer. » L'envoi garde ces trois valeurs
(`envoi.arrete`, `null` sur les envois d'avant). `GET /mois` continue de recalculer : après un envoi, seul le PDF figé
dit ce que le dirigeant a reçu.

## 7. Envoi refusé sans dirigeant actif

Ordre de `POST …/envoi` : canal → mois clos → envoi déjà fait pour cette clôture (rendu tel quel, comme aujourd'hui) →
**comptes clients** → noms → figement.

- `dirigeantsActifs` = 0, même s'il y a des salariés actifs : **422 `REPORTING_SANS_DIRIGEANT`**, « Aucun dirigeant de cette
  entreprise n'a encore activé son accès : invitez-le, puis envoyez. » ;
- auth muet ou hors contrat : **503 `DESTINATAIRES_INDISPONIBLES`**, « Réessayez dans un instant. » Jamais un envoi.

Aucune voie existante ne convient : `interne/acces-client/destinataires` est réservée à notification, et
`GET organizations/me/acces-client` au `TENANT_ADMIN` (un rôle composé peut porter `periode:cloturer` sans l'être).

**Demande à auth** : `GET /organizations/me/acces-client/actifs?dossierId=` → `200 {"actifs": 3, "dirigeantsActifs": 1}`.
- **Qui lit** : tout membre du cabinet, sans rôle ni droit exigé, pour que quiconque peut envoyer puisse le lire. Un jeton
  client (audience `espace-client`) est refusé ; un test le prouve.
- L'organisation est celle du jeton ; ni nom, ni adresse ; dossier inconnu → deux zéros.
- **Une seule fonction** pour les deux routes, celle de `interne/acces-client/destinataires`
  (`DestinatairesDuDossierService`) : accès `INVITE`, compte `ACTIVE` ; `dirigeantsActifs` = ceux de rôle
  `CLIENT_DIRIGEANT`. Son plafond (50, par date d'invitation) ne doit jamais écarter le dirigeant.

## 8. Les mots du PDF (liste unique)

En-tête : « Reporting de {mois} {année} » · entreprise · « Préparé par {cabinet} » · « Du … au …, en {devise} »
(`XOF` s'écrit « FCFA », tout autre code tel quel ; de même dans les phrases de `messages[]`, « 830 000 FCFA » ; le champ
`devise` du JSON garde `XOF`).
Titres et lignes, ceux de la maquette validée, dans cet ordre :

| Titre | Lignes et colonnes |
|---|---|
| À retenir ce mois-ci | `messages[]` (une à trois phrases) |
| Vos chiffres de {mois} | « Ce que vous avez vendu », « Ce qu'il reste après les achats », « Vos charges », « Le résultat » ; colonnes : {mois}, {mois d'avant} (omise au premier mois), {mois} {N-1}, « Depuis janvier », « Depuis janvier {N-1} » (« Depuis le début de l'exercice » si l'exercice ne commence pas en janvier) |
| Où part l'argent | les libellés du § 3.1, « Total » ; sans aucune ligne : « Aucune charge enregistrée en {mois}. », le mois sans l'année, ni ligne ni « Total » |
| L'argent dont vous disposez | « En tout », « À la banque », « Dans la caisse », « Sur le mobile money », « Autres » ; « Dans 30 jours » (« si les clients paient ce qui est échu »), « Dans 60 jours », « Dans 30 jours, sans les clients en retard » ; Sous les lignes, la même à l'écran et dans le PDF : « Prévision faite avec ce que vos clients doivent et ce que vous devez à vos fournisseurs. Elle ne compte ni les salaires, ni les cotisations, ni les impôts, ni les remboursements d'emprunt. » |
| Ce que les clients vous doivent, ce que vous devez | « Les clients vous doivent », « Vous devez aux fournisseurs » ; « Au total », « Déjà dû », « Dans 30 jours », « Plus tard » ; « En moyenne, vos clients vous paient en {n} jours et vous payez vos fournisseurs en {n} jours. » (la moitié sans valeur est omise) |
| Ce qui vous attend en {mois} | § 4 |
| Le mot de votre cabinet | « Faits marquants », « Décisions attendues » ; **un sous-titre sans texte (après suppression des blancs) n'est pas écrit** ; les deux vides = « Aucun mot ce mois-ci. » |

Sans N-1 : les colonnes N-1 sont omises, avec « Pas de comparaison avec l'an dernier : l'exercice précédent n'est pas
tenu ici. » ou « … ce mois de l'an dernier n'est pas clos. » La valeur ajoutée et l'excédent brut d'exploitation restent
dans le JSON, pas dans le PDF. Pas de graphique (moteur texte).

**Pied de page**, les preuves, petit : « Mois clos, clôture n° {n} · balance au {date}, empreinte {16} · formules,
empreinte {16}, version reporting-du-mois@2. » Le nom de la table n'apparaît plus.

## 9. Le signe des montants dans les messages (bloquant)

Le choix des trois messages ne change pas, seuls les mots. Un pourcentage (« a augmenté / baissé de {p} % ») n'est écrit
que si la valeur **et** sa référence sont positives. Sinon :

| Message | Phrase |
|---|---|
| Ventes | « Vos ventes du mois : {x}, contre {y} ({ref}). » ; une valeur négative s'écrit « moins {montant} » |
| Marge, x < 0 | « Après les achats, il manque {abs x} ce mois-ci ({ref} : {il restait y | il manquait abs y}). » |
| Marge, y < 0 ≤ x | « Après les achats, il reste {x} ce mois-ci ; en {ref}, il manquait {abs y}. » |
| Disponible | « Au dernier jour, {vous disposez de x | vous êtes à découvert de abs x} ; au début du mois, {vous disposiez de y | vous étiez à découvert de abs y}. » |

La marge s'appelle « Ce qu'il reste après les achats » aussi dans la phrase en pourcentage. Le message du résultat dit
déjà « perte » ou « bénéfice » : inchangé.

## 10. Reportings déjà figés

Ils restent lisibles **tels quels** : le PDF est stocké en octets et resservi sans recalcul, son empreinte tient. Aucune
version de contenu n'est nécessaire pour les lire ; la mention `reporting-du-mois@2` distingue les nouveaux. Les anciens
gardent leurs identifiants internes (arbitrage 35).

## 11. Exemple complet — `GET …/reporting/mois/2026-10`

```json
{
  "dossierId": "665f1c2e9b1d4a0012345678",
  "exerciceId": "665f1c2e9b1d4a0012345999",
  "entete": {"entreprise": {"nom": "Ets Kossi et Fils"}, "cabinet": {"nom": "Cabinet Akouavi Conseil"}},
  "referentiel": "SYSCOHADA_REVISE",
  "periode": "2026-10", "du": "2026-10-01", "au": "2026-10-31", "devise": "XOF",
  "cloture": {"id": "6720aa0e9b1d4a0012340001", "numero": 10, "clotureLe": "2026-11-05T09:12:00.000Z", "empreinte": "9f2c4b7a1d5e8c30aa11bb22cc33dd44ee55ff66aa77bb88cc99dd00ee11ff22"},
  "balance": {"au": "2026-10-31", "empreinte": "9f2c4b7a1d5e8c30aa11bb22cc33dd44ee55ff66aa77bb88cc99dd00ee11ff22", "concordeAvecLaCloture": true},
  "arrete": {"calculeLe": "2026-11-06T08:30:00.000Z", "ecrituresDepuisLaCloture": false, "lettragesDepuisLaCloture": true},
  "formules": {"table": "syscohada-revise@2.5", "sha256": "5aa1c0de5aa1c0de5aa1c0de5aa1c0de5aa1c0de5aa1c0de5aa1c0de5aa1c0de", "contrat": "reporting-du-mois@2"},
  "chiffres": {
    "mois":   {"chiffreAffaires": 12000000, "margeCommerciale": 4200000, "valeurAjoutee": 2900000, "excedentBrutExploitation": 1550000, "resultatNet": 1250000, "charges": 3100000},
    "cumul":  {"chiffreAffaires": 104000000, "margeCommerciale": 36000000, "valeurAjoutee": 25000000, "excedentBrutExploitation": 12400000, "resultatNet": 9800000, "charges": 27500000},
    "moisN1": {"chiffreAffaires": 10500000, "margeCommerciale": 3900000, "valeurAjoutee": 2600000, "excedentBrutExploitation": 1300000, "resultatNet": 1000000, "charges": 2950000},
    "cumulN1": {"chiffreAffaires": 92800000, "margeCommerciale": 31500000, "valeurAjoutee": 21800000, "excedentBrutExploitation": 10600000, "resultatNet": 8100000, "charges": 25200000},
    "comparaisonN1": {"statut": "DISPONIBLE", "periode": "2025-10"}
  },
  "charges": {
    "total": 3100000, "totalPrecedent": 3010000,
    "lignes": [
      {"code": "PERSONNEL", "libelle": "Les salaires et cotisations", "montant": 1400000, "precedent": 1400000},
      {"code": "SERVICES", "libelle": "Loyers, énergie, assurances et services", "montant": 850000, "precedent": 800000},
      {"code": "TRANSPORTS", "libelle": "Les transports", "montant": 350000, "precedent": 300000},
      {"code": "IMPOTS", "libelle": "Impôts et taxes", "montant": 200000, "precedent": 200000},
      {"code": "AMORTISSEMENTS", "libelle": "Le matériel qui s'use (amortissements)", "montant": 180000, "precedent": 180000},
      {"code": "FINANCIERS", "libelle": "Intérêts et frais bancaires", "montant": 120000, "precedent": 130000}
    ]
  },
  "serieChiffreAffaires": [
    {"periode": "2026-01", "montant": 9000000, "periodeN1": "2025-01", "montantN1": 8000000},
    {"periode": "2026-02", "montant": 9500000, "periodeN1": "2025-02", "montantN1": 8300000},
    {"periode": "2026-03", "montant": 10000000, "periodeN1": "2025-03", "montantN1": 8800000},
    {"periode": "2026-04", "montant": 10000000, "periodeN1": "2025-04", "montantN1": 9100000},
    {"periode": "2026-05", "montant": 10500000, "periodeN1": "2025-05", "montantN1": 9400000},
    {"periode": "2026-06", "montant": 10500000, "periodeN1": "2025-06", "montantN1": 9600000},
    {"periode": "2026-07", "montant": 10000000, "periodeN1": "2025-07", "montantN1": 9200000},
    {"periode": "2026-08", "montant": 11000000, "periodeN1": "2025-08", "montantN1": 9800000},
    {"periode": "2026-09", "montant": 11500000, "periodeN1": "2025-09", "montantN1": 10100000},
    {"periode": "2026-10", "montant": 12000000, "periodeN1": "2025-10", "montantN1": 10500000},
    {"periode": "2026-11", "montant": null, "periodeN1": "2025-11", "montantN1": 11200000},
    {"periode": "2026-12", "montant": null, "periodeN1": "2025-12", "montantN1": 14000000}
  ],
  "tresorerie": {
    "disponible": 6400000, "actif": 7400000, "passif": 1000000, "disponibleAuDebut": 5800000,
    "repartition": {"banque": 5600000, "caisse": 900000, "mobileMoney": 900000, "autres": -1000000},
    "prevision": [
      {"horizonJours": 30, "au": "2026-11-30", "encaissements": 5000000, "decaissements": 4000000, "solde": 7400000},
      {"horizonJours": 60, "au": "2026-12-30", "encaissements": 6500000, "decaissements": 4800000, "solde": 8100000}
    ],
    "a30JoursSansRetards": {"au": "2026-11-30", "encaissements": 3000000, "decaissements": 4000000, "solde": 5400000}
  },
  "echeancier": {
    "clients": {"total": 6500000, "echu": 2000000, "echuPlusDe30Jours": 500000, "sous30Jours": 3000000, "plusTard": 1500000},
    "fournisseurs": {"total": 4800000, "echu": 1000000, "echuPlusDe30Jours": 0, "sous30Jours": 3000000, "plusTard": 800000}
  },
  "delais": {"creancesClients": 6500000, "creancesEchues": 2000000, "dettesFournisseurs": 4800000, "clientsJours": 17, "fournisseursJours": 22, "assiettes": {"chiffreAffairesTtc": 122720000, "achatsTtc": 80240000, "jours": 300}},
  "obligations": {
    "statut": "DISPONIBLE", "mois": "2026-11", "raison": null, "complet": false,
    "fiscal": {"etat": "DISPONIBLE"}, "social": {"etat": "NON_ETABLI"},
    "echeances": [{"taxe": "TVA", "libelle": "TVA d'octobre 2026", "etat": "TVA", "periode": {"debut": "2026-10-01", "fin": "2026-10-31"}, "date": "2026-11-16", "statut": "DEPOSEE", "deposee": true, "payee": false, "aRappeler": true, "mention": "déclarée ; reste 150 000 FCFA à payer"}],
    "sansDate": []
  },
  "mot": {"faitsMarquants": "Nouveau client grossiste à Kara.", "decisionsAttendues": "", "ecritPar": "665f1c2e9b1d4a0012340009", "ecritLe": "2026-11-06T08:10:00.000Z"},
  "messages": [
    "Vos ventes ont augmenté de 14 % : elles passent de 10,5 millions (octobre 2025) à 12 millions.",
    "Vos clients vous doivent 6,5 millions, dont 2 millions déjà en retard.",
    "Le mois dégage un bénéfice de 1,3 million (bénéfice de 1 million en octobre 2025)."
  ],
  "envoi": null
}
```

(Les valeurs sont illustratives ; `entete`, `arrete`, `charges`, `serieChiffreAffaires`, `echeancier`,
`repartition`, `a30JoursSansRetards`, `chiffres.*.charges` et les champs neufs d'`obligations` sont les ajouts.)

## 12. Refus ajoutés

`REPORTING_SANS_DIRIGEANT` 422 · `DESTINATAIRES_INDISPONIBLES` 503 · `REPORTING_NOM_INDISPONIBLE` 503. Route
interne (§ 16) : `JETON_DE_SERVICE_INVALIDE` 401, `IDENTIFIANT_INVALIDE` 400, `REPORTING_ENVOI_INTROUVABLE` 404. Le fait
`comptabilite.reporting.envoye@1` ne change pas. Aucun droit neuf.

## 13. Critères d'acceptation

- AC-1 : ni identifiant ni nom de table dans un PDF ou un aperçu ; les deux noms y sont.
- AC-2 : avec une TVA due au mois suivant, elle est dans le PDF ; source muette, partielle ou vide → jamais « aucune » ni « rien à payer ».
- AC-3 : les champs du § 3, avec un test de chaque égalité (lignes = total ; répartition = disponible).
- AC-4 : l'aperçu n'écrit rien.
- AC-5 : envoi refusé sans dirigeant actif (même avec des salariés actifs) ou sans réponse d'auth, sans rien figer.
- AC-7 : la remise (§ 15) : doublon sans effet, fait de `rang` plus petit ignoré, autre cabinet ignoré et journalisé ; sans fait, « Remise inconnue ».
- AC-8 : la route interne (§ 16) ne rend que le PDF figé de l'envoi demandé, au seul secret de notification.
- AC-6 : une marge, un disponible ou des ventes négatifs gardent leur signe ; aucun sous-titre vide.

## 14. Arbitrages du PO (24/12 ; `coordination/arbitrages-po-groupe-B-2026-12-23.md`, points 31 à 35)

| Point | Décision |
|---|---|
| 31 (PO 1) | Figer les chiffres **de l'envoi**, avec `arrete` (§ 6). |
| 32 (PO 2) | Nom du cabinet illisible à l'envoi : **refus 503**, rien n'est figé (§ 2). |
| 33 (PO 3) | Calcul gardé, sans salaires, cotisations, impôts ni emprunts ; la phrase du § 8 le dit, à l'écran et dans le PDF. **Provisoire** : question à l'expert-comptable. La prévision complète est une story du lot suivant. |
| 34 (PO 4) | Quatre lignes, sans graphique ; « Intérêts et frais bancaires », « Les matières et fournitures » ; titre « À retenir ce mois-ci ». |
| 35 (arbitrage 35) | Les PDF déjà figés sont laissés tels quels (§ 10). |

Non repris de la maquette, non demandés : montants des cotisations et de la TVA dans « Ce qui vous attend », encart « À
savoir avant d'envoyer », état du rapprochement bancaire.

## 15. La remise, dans l'historique des envois

Comptabilité consomme **`notification.reporting.remise@1`** (contrat écrit par D) : `{eventId, schemaVersion, rang, occurredAt,
organisationId, dossierId, envoiId, etat, destinataires, confies, echecs}`.

- Idempotent. Par envoi, on garde le fait du **plus grand `rang`** ; un `rang` égal ou plus petit, arrivé après, est sans
  effet. `occurredAt` ne sert qu'à l'affichage : il ne départage rien. `eventId` n'est pas un UUID
  (`reporting-remise:<envoiId>:<rang>`). Un `envoiId` inconnu, ou dont le cabinet ou le dossier ne correspondent pas, est **ignoré et journalisé**.
- La remise se garde à côté de l'envoi : le PDF, l'empreinte et le reste de l'envoi figé ne changent pas.
- `GET …/reporting/envois` et `envoi` de `GET …/mois/{periode}` gagnent `remise` :
  `{etat, constateLe, destinataires, confies, echecs}` (`constateLe` = `occurredAt`), ou **`null`**.

| `remise.etat` | Ce que l'écran dit |
|---|---|
| `null` | « Remise inconnue » |
| `CONFIE_AU_SERVEUR` | « Confié au serveur de messagerie » |
| `PARTIEL` | « Confié au serveur pour {confies} sur {destinataires} » |
| `ECHEC` | « L'e-mail n'est pas parti » |
| `SANS_DIRIGEANT` | « Aucun dirigeant à qui l'envoyer » |
| `TROP_TARD` | « Non parti par e-mail : demande traitée trop tard » |
| `DOCUMENT_ILLISIBLE` | « Aucun e-mail parti : le document n'a pas pu être lu » (notification prévient par une cloche le membre qui a envoyé) |

**Jamais « envoyé » sur la seule foi de la demande d'envoi**, ni sans fait. « Confié au serveur » ne veut dire **ni remis
ni lu** : aucune phrase ne le laisse entendre.

## 16. Le PDF figé, lu par notification

La maquette validée prévoit l'envoi « par e-mail, en pièce jointe ». Notification n'a pas de jeton de membre.

`GET /api/v1/interne/reporting/envois/{envoiId}/pdf?organisationId=&dossierId=`

- **Secret propre à notification**, valable pour cette seule route : `REPORTING_JETON_NOTIFICATION`, en `Authorization:
  Bearer`, 32 caractères au moins, comparé par empreinte en temps constant ; absent ou trop court : la route est fermée
  (patron de `JetonNotificationGuard` d'auth). Aucun jeton d'utilisateur ne passe.
- `200`, `Content-Type: application/pdf`, `Content-Length`, `X-Empreinte-Sha256`, `Cache-Control: private, no-store` ;
  le corps = **les octets figés de cet envoi**, sans recalcul, et aucun autre PDF.
- `404 REPORTING_ENVOI_INTROUVABLE` si l'envoi est inconnu, ou n'est pas de ce cabinet **et** de ce dossier.
- La route n'est pas exposée hors du réseau des services (à vérifier à la passerelle au code).
- **Taille : 5 Mo (5 × 1 024 × 1 024 octets) au plus**, la borne d'une pièce jointe de notification (10 Mo pour le message
  entier). Un PDF en texte reste très en dessous ; un test tient la borne au mot et aux échéances les plus longs.
- Le fait `comptabilite.reporting.envoye@1` porte déjà `envoiId` et `document {sha256, octets}` (vérifié dans le schéma) :
  notification contrôle l'empreinte et la taille reçues. **Aucun changement du fait.**

**Lot suivant** : le dirigeant ouvre ce PDF dans son espace client (route chez B, page chez A).

## 17. Décisions du code (24/12, relais de A pour B)

| N° | Décision |
|---|---|
| D-1318-1 | Les périodes de fiscal-service (`2026-12`, `2026-T4`, `2026`) deviennent `{debut, fin}` ; un acompte (`2026-E1`) rend `null`. |
| D-1318-2 | Seules les lignes de l'entreprise (`redevableId` = `entreprise`) entrent : pas l'impôt personnel d'un gérant. **Confirmée** (arbitrage du 24/12). Question à C : où fiscal-service range l'impôt d'une entreprise individuelle. |
| D-1318-3 | « Déposée sans rien à payer » se lit dans `reglement` : voir D-1318-13. La demande à C est servie (fiscal-service #116) ; sans ce champ, une déclaration déposée s'écrit « (déclarée ; à payer s'il reste un montant dû) ». |
| D-1318-4 | La série de N-1 est servie pour chaque mois clos, même si le mois comparé ne l'est pas. **Confirmée** (arbitrage du 24/12) ; le trou de la courbe : § 3.2. |
| D-1318-5 | Le cumul de N-1 s'intitule « Depuis le début de l'exercice précédent » si cet exercice ne commence pas en janvier. |
| D-1318-6 | « Reporting d'août 2026 », « d'avril » : l'élision est faite. La devise s'écrit « FCFA » dans le document et dans les messages ; le JSON garde `XOF` (arbitrage du 24/12). |
| D-1318-7 | Sans aucune ligne de charge, « Où part l'argent » écrit « Aucune charge enregistrée en {mois}. » ; des lignes dont le total vaut 0 gardent lignes et « Total » (arbitrage du 24/12). |
| D-1318-8 | Ventes et disponible : pourcentage seulement si les deux valeurs sont strictement positives. Marge : valeur ≥ 0 et référence > 0. |
| D-1318-9 | Le PDF montre le mois d'avant ; le JSON ne le porte pas (§ 3). |
| D-1318-10 | « œ » s'écrit désormais. Une lettre hors de l'alphabet du PDF perd son accent ; un autre signe devient « ? ». |
| D-1318-11 | La remise est gardée dans le document de l'envoi : aucune migration, les anciens envois rendent `remise: null` et `arrete: null`. |
| D-1318-12 | Une remise illisible (état inconnu, nombres incohérents) est ignorée et journalisée ; la consommation continue. |
| D-1318-13 | Chaque échéance porte `aRappeler` et `mention` (§ 4), pour que l'écran et le PDF disent les mêmes mots sans recalcul. `DEPOSEE_SANS_REGLEMENT` n'est pas la preuve d'un dû : jamais « à payer » dessus. Une DSF déposée (`SANS_MONTANT`) n'a rien à payer : elle n'est pas rappelée. `reste` est en unités mineures, le franc pour les devises tenues (XOF, XAF). |

Le manifeste passe à 0.34.0 : la lecture `…/apercu` et le fait consommé `notification.reporting.remise@1`. **À déployer
dans cet ordre** : auth-service, puis comptabilité (sans la route d'auth, tout envoi est refusé, 503
`DESTINATAIRES_INDISPONIBLES`).
