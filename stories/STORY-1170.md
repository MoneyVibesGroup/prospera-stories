# STORY-1170 : Les ordres de virement des salaires, produits et jamais exécutés

Status: in-progress (2026-12-02, groupe C, lot 8, n° 19 du plan) — fiche écrite juste avant le code (story neuve du plan),
d'après le plan du lot 8 (§3, ligne 19 : « les ordres de virement des salaires, produits et jamais exécutés (doctrine de
STORY-341) : fichier pour la banque et liste Mobile Money du mois »), le PRD des services du cabinet (FR-25, lot P2 ; §6 :
« aucune transmission électronique à une banque, aucun accès banque », « aucun virement des salaires » ; NFR-4, NFR-6),
la doctrine de STORY-341 (D-341-1 → 12 : l'ordre est produit, jamais exécuté ; jamais un ordre faux ; aucune capacité
d'exécution, prouvée par la structure), et les fiches de STORY-1091 (coordonnées de paiement chiffrées, D-1091-7, 8) et
STORY-1092 (bulletins figés, net à payer, documents chiffrés, D-1092-9 → 11). FE-145 la nomme « bientôt, rien de promis »
(point 8) : aucune demande de A ne fixe encore l'écran.

**Service :** `prospera-paie-service` (module `paie`, M41) · **Points :** 5 · **Epic :** EPIC-269
**Dépend de :** STORY-1092 (fait, `dev` `a4e8346`).
**Débloque :** l'écran des ordres de la paie (FE à venir, A) ; STORY-1169 (déclaration CNSS, après le lot 8) n'en dépend pas.

---

## Pourquoi

« Le mois est clôturé : je télécharge le fichier des virements pour la banque de mon client et la liste Mobile Money, je
les dépose moi-même, et rien ne part sans moi. » Prospera prépare, rapproche et prouve ; il n'exécute pas (PRD fiscalité
§3.3, repris par 341). Les ordres reprennent le **net à payer des bulletins figés** et les coordonnées tenues à la fiche du
salarié ; le compte à débiter, l'accès à la banque et l'envoi restent chez le client.

## Ce qui est attendu (AC-1 → AC-6)

| AC | Critère |
|---|---|
| AC-1 | Une période clôturée produit **le fichier des virements pour la banque** (salariés payés par virement) et **la liste Mobile Money** (salariés payés par mobile money) : une ligne par salarié, le net à payer de son bulletin figé, sa référence (numéro du bulletin). Espèces et chèque : hors ordres, nommés. |
| AC-2 | **Aucune capacité d'exécution**, sous aucune forme (doctrine de 341, AC-2) : aucune route qui paie, vire ou transmet à une banque ; aucune dépendance de paiement ; aucun client de `prospera-paiement-service` ni sujet `paiement.*` ; aucun accès bancaire de l'employeur (compte à débiter, carte, code, identifiant de banque en ligne). Garde structurelle dont chaque motif mord. |
| AC-3 | **Jamais un ordre faux** : avant la clôture, 409 ; une coordonnée manquante, 422 nommé (salarié et champ, jamais une valeur), aucun fichier ; rien à virer, 422. |
| AC-4 | **Données sensibles** : les fichiers sont chiffrés au repos ; l'aperçu masque les coordonnées ; le fichier en clair exige `paie:salarie:gerer` et son téléchargement est tracé ; aucune coordonnée dans les journaux, les erreurs, un fait ou la base en clair. |
| AC-5 | **Figés** : SHA-256 sur les octets, servis re-hachés (502 si altérés) et identiques au retéléchargement ; une nouvelle production aux mêmes octets rend la même version ; une coordonnée corrigée donne la version suivante. |
| AC-6 | **La somme tient** : virements + mobile money + hors ordres + nets nuls = net à payer du livre de paie de la période. |

## Décisions du groupe C avant le code (2026-12-02) — D-1170-1 → 12

- **D-1170-1 — La doctrine de 341, transposée aux salaires.** Prospera **produit** les ordres ; le client les dépose et
  les exécute (`execution: PAR_LE_CLIENT` dans l'aperçu, avec un avertissement en phrase). Aucune route ne paie, ne vire,
  ne transmet ni n'« envoie à la banque ». Une **garde structurelle** de la paie (AST de tout `src/` et `package.json`,
  patron de `garde-aucune-execution-de-paiement.spec.ts` du fiscal) : (1) toute route dont le chemin ou le nom porte
  `virement`, `payer`, `debit`, `prelev`, `transfert`, `encaiss`, `execut`… est refusée, sauf la **liste fermée** des
  routes qui **produisent ou servent** un ordre, chacune avec sa raison ; (2) aucune dépendance de paiement ; (3) aucun
  client de `prospera-paiement-service` (adresse, variable, sujet `paiement.*`) ; (4) aucun champ d'accès bancaire de
  l'employeur (compte à débiter, donneur d'ordre, carte, CVV, code PIN, mot de passe ou identifiant de banque en ligne).
  Chaque motif mord sur un exemple.
- **D-1170-2 — Ce que l'ordre porte, et ce qui le distingue de 341.** L'ordre fiscal de 341 ne porte aucune coordonnée
  bancaire : le Trésor est le bénéficiaire et le redevable paie à sa caisse. Ici, **le bénéficiaire est le salarié** : sa
  banque et son compte, ou son numéro de mobile money, sont la **destination** du virement, une donnée métier déjà tenue
  à sa fiche (D-1091-7, chiffrée au repos). Ils entrent donc dans le fichier. **L'accès bancaire du payeur** (le compte à
  débiter, les moyens d'accès) n'y entre jamais : le client le choisit à sa banque, au dépôt du fichier.
- **D-1170-3 — Sur la période clôturée, au net figé.** Les ordres ne se lisent et ne se produisent que sur une période
  `CLOTUREE` (409 `PERIODE_NON_CLOTUREE` sinon) : le montant d'une ligne est le **net à payer du bulletin figé** (entier
  en FCFA, D-1092-11), jamais un recalcul. Lignes rangées comme les bulletins (par matricule), référence = numéro du
  bulletin `BUL-…`.
- **D-1170-4 — Les modes de paiement de la fiche.** `VIREMENT` → fichier pour la banque ; `MOBILE_MONEY` → liste Mobile
  Money ; `ESPECES` et `CHEQUE` → **hors ordres**, nommés dans l'aperçu (lignes, nombre, total) ; un net à payer nul →
  `sansMontant`, hors fichiers. Le mode et les coordonnées sont lus **à la fiche au moment de la production** (une
  coordonnée corrigée après la clôture est prise : la période clôturée, elle, ne change pas).
- **D-1170-5 — Jamais un ordre faux.** Un salarié payé par virement sans banque ou sans compte, ou par mobile money sans
  numéro ⇒ **422 `COORDONNEES_DE_PAIEMENT_MANQUANTES`** `{ manques: [{ salarieId, matricule, champs }] }` (des noms de
  champs, jamais une valeur), aucun fichier ; l'aperçu nomme les mêmes manques avant la production. Aucune ligne par
  virement ni par mobile money à produire ⇒ **422 `RIEN_A_VIRER`**. Un ordre partiel n'est jamais produit : payer sur une
  liste incomplète, c'est oublier quelqu'un.
- **D-1170-6 — Produits sur demande, figés, versionnés.** `POST …/ordres-de-virement` (`paie:periode:cloturer` :
  l'associé, comme la clôture — l'ordre engage l'argent du client) rend les fichiers, calcule leur SHA-256 sur les octets
  et les range **chiffrés au repos** (`champs-sensibles` v1, champ `paie.documents`, natures `ORDRES_BANQUE` et
  `ORDRES_MOBILE_MONEY` de `paie_documents`), dans une transaction. Une production aux **mêmes octets** rend la version
  courante (200, rien n'est réécrit) ; des octets différents (une coordonnée corrigée) font la **version suivante**, qui
  remplace les fichiers ; les empreintes des versions précédentes restent dans l'historique des ordres. Deux productions
  concurrentes : l'une passe, l'autre reçoit 409 `PRODUCTION_CONCURRENTE`. Pourquoi pas à la clôture : la clôture de 1092
  reste un seul geste qui ne dépend pas des coordonnées, et une coordonnée fausse doit pouvoir se corriger après elle.
- **D-1170-7 — Les formats.** CSV, séparateur `;`, UTF-8 avec BOM, fins de ligne CRLF, une ligne d'en-tête, montants
  entiers sans séparateur de milliers, devise `XOF`, libellé `SALAIRE AAAA-MM`, référence = numéro du bulletin.
  Banque : `rang;matricule;nom;prenoms;banque;compte;montant;devise;libelle;reference`. Mobile Money :
  `rang;matricule;nom;prenoms;numero;montant;devise;libelle;reference`. Valeurs libres nettoyées (`;`, guillemets et
  retours à la ligne remplacés par une espace) ; une valeur libre qui commence par `=`, `+`, `-` ou `@` est préfixée d'une
  apostrophe (injection de formule à l'ouverture dans un tableur). Noms : `VIREMENTS-AAAA-MM-<code client>-v<N>.csv` et
  `MOBILE-MONEY-AAAA-MM-<code client>-v<N>.csv` (code client de D-1092-8). Le format propre à une banque ou à un
  opérateur n'est pas tenu (ouvert) ; l'opérateur d'un numéro n'est pas tenu à la fiche : la liste est une seule, nommée
  dans `reserves`.
- **D-1170-8 — Les lectures.** `GET …/ordres-de-virement` (`paie:dossier:consulter`) : l'aperçu — lignes (salarié, nom et
  prénoms comme au livre, mode, banque, compte ou numéro **masqués**, montant, référence), totaux par mode, hors ordres,
  nets nuls, manques, la version produite et ses empreintes, `execution`, `avertissement`, `reserves`. `GET
  …/ordres-de-virement/banque` et `GET …/ordres-de-virement/mobile-money` (`paie:salarie:gerer` : les coordonnées en
  entier) : le fichier figé de la version courante, déchiffré et **re-haché** (502 `DOCUMENT_ALTERE`), en-tête
  `X-Empreinte-Sha256` ; 404 `ORDRES_NON_PRODUITS` avant la première production ; 404 `DOCUMENT_INTROUVABLE` si la
  version n'a aucune ligne de ce mode.
- **D-1170-9 — Ce qui est stocké en clair, et la trace.** Sur la période, `ordres` = `{ version, produitLe, produitPar,
  fichiers: { banque?, mobileMoney? : { nomFichier, empreinte, nombre, total } }, horsOrdres: { nombre, total },
  historique: [{ version, produitLe, par, empreintes }] }` : aucun nom, aucune coordonnée. La production et chaque
  téléchargement se tracent dans l'historique de la période (`PRODUCTION_ORDRES_VIREMENT`,
  `TELECHARGEMENT_ORDRES_BANQUE`, `TELECHARGEMENT_ORDRES_MOBILE_MONEY`, sans valeur).
- **D-1170-10 — Aucun fait, aucun droit neuf.** Le paiement se fait hors de Prospera : rien n'est publié (l'écriture du
  règlement des salaires viendra avec le relevé, chez B). Les quatre droits de 1091 suffisent (D : rien à servir).
  Manifeste **`paie` 0.3.0** : trois routes de lecture neuves (`routesLectureSeule`) ; **→ B** recopie au catalogue
  (regroupée).
- **D-1170-11 — La somme tient** (AC-6) : un test d'invariant du domaine et l'e2e vérifient virements + mobile money +
  hors ordres + nets nuls = `totaux.netAPayer` du livre figé.
- **D-1170-12 — Les preuves.** Unitaires du domaine (répartition, somme, CSV et nettoyage, manques, rien à virer, noms,
  empreinte stable) ; garde structurelle (motifs qui mordent) ; e2e sur vrai MongoDB en jeu de répliques sous Node 24
  (409 avant la clôture, 422 nommé, production, fichiers servis avec leur empreinte, rejeu même version, correction ⇒
  version 2, téléchargement tracé, fichiers chiffrés en base, droits) ; scénario `grp-c` sur le vrai service ; journaux
  sans coordonnée ; mutations sur la logique neuve.

## Routes (paie, sous `/api/v1/paie/dossiers/{dossierId}/periodes/{periode}`)

| Route | Droit |
|---|---|
| `GET /ordres-de-virement` (aperçu, coordonnées masquées) | `paie:dossier:consulter` |
| `POST /ordres-de-virement` (produire ou rendre la version courante) | `paie:periode:cloturer` |
| `GET /ordres-de-virement/banque` · `GET /ordres-de-virement/mobile-money` (CSV figé, tracé) | `paie:salarie:gerer` |

Refus nommés ajoutés : `COORDONNEES_DE_PAIEMENT_MANQUANTES` (422, `{ manques }`), `RIEN_A_VIRER` (422),
`ORDRES_NON_PRODUITS` (404), `PRODUCTION_CONCURRENTE` (409) ; repris : `PERIODE_NON_CLOTUREE`, `DOCUMENT_INTROUVABLE`,
`DOCUMENT_ALTERE`.

## Hors périmètre

Toute exécution, transmission à une banque ou à un opérateur, accès bancaire (PRD §6) ; formats propres à une banque
(Ecobank, Orabank…) ou à un opérateur (Flooz, Mixx by Yas) ; l'opérateur du numéro à la fiche ; l'écriture comptable du
règlement des salaires (B) ; le rapprochement avec le relevé ; la déclaration CNSS (STORY-1169) ; l'écran (A).
