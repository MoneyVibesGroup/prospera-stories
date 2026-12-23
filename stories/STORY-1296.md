# STORY-1296 : l'ordre de règlement né de l'accord : stable, immuable une fois libéré, plusieurs par dossier, rejet par la comptabilité

Status: code — fiche écrite le 2026-12-22 **avant le code** ; codée **sans Docker** sur le poste 1 (ordre de l'utilisateur du 22/12) : `prospera-sinistres-service` **#40** (`MNV-1296`, tête `d827081`, base `MNV-1295`), non fusionnée, à intégrer sous Docker.

**Complexité :** forte (l'ordre est la seule porte vers l'argent : il naît d'un accord complet, porte une identité et une empreinte qui ne bougent plus, se libère seulement quand toutes ses gardes sont vraies, et se rejette sans toucher aux autres règlements)

**Épic :** EPIC-210 (payer : de l'ordre de règlement à la remise) — **Dépôt :** `prospera-sinistres-service` (module `sinistres` : `reglement/` neuf, `dossiers/`, `machine/`) ; **lecture seule** de `prospera-paiement-service` (`origin/dev` `2de87a2`).
**Lot :** assurance, groupe C, poste 1, stories backend codées sans Docker l'une après l'autre (1296 → 1297 → 1298 → 1299). PR empilée sur la pile #34 → #39 (base `MNV-1295`). **Dépend de :** 1295 (l'accord complet rangé sur l'offre : `offre.accord`, `eligibleLe`, `enregistrements[].par`), 1291 (le montant validé de la décision), 1293 (l'offre, son bénéficiaire, sa nature, son empreinte), 992 (la fraîcheur de la police, garde `POLICE_A_RELIRE`), 1003 (la séparation des tâches) ; **préalable côté `paiement`** : le reste d'EPIC-231 et l'amendement « règlements de sinistres » du 2026-11-13 (groupe D, voir « Ce qui manque côté `paiement` »).
**Débloque :** 1297 (la quittance et le chèque lisent l'ordre : `ordreId`, bénéficiaire, montant, moyen), 1298 (espèces, LBC/FT, 72 heures : les gardes d'émission sur l'ordre libéré), 1299 (clore : le reste à payer à zéro).
**Ancrage :** FR-90 (l'ordre naît de l'accord enregistré, jamais sans), FR-91 (plusieurs règlements par dossier, trois montants), FR-92 (états du règlement, statut du dossier dérivé par sa table de vérité), FR-99 (la comptabilité rejette l'ordre), FR-220 (`sinistres` ordonne, `paiement` exécute ; un seul moyen par ordre), FR-223 (Mobile Money sortant « bientôt », rien de simulé) ; spine AD-4 (une seule route écrit le statut), AD-5 (`sinistres` seul écrivain de l'ordre, marque « libéré », un seul chemin vers `paiement`), AD-7 (séparation), AD-16 (faits publiés, liste fermée), AD-22 (identité, immuabilité, suspension, validité de la libération) ; amendement `paiement` « règlements de sinistres » du 2026-11-13.
**Hors 1296 :** l'émission (transitions 17, 18), la quittance et ses états, le chèque et sa remise (20, 21) — **1297** ; les espèces plafonnées, les contrôles LBC/FT, le paiement sous 72 heures, l'export — **1298** ; la clôture — **1299** ; la dénonciation de la transaction (transition 42, qui annule les ordres `A_PAYER`) ; les honoraires d'expert (`HONORAIRES`, nés de `expertises.honoraires.vises@1`) ; l'acompte (offre d'acompte, H-070) ; le registre des ayants droit (`AYANT_DROIT_NON_VERIFIE`, FR-70a) et l'avis au juge des tutelles (`AVIS_TUTELLE`) ; l'application au dossier des faits de `paiement` (`paiement.reglement.changed@1` n'existe pas encore) ; les écrans.

---

## Pourquoi

L'accord est enregistré (1295) et le dossier attend en `OFFRE_ENVOYEE`. La transition 14 existe dans la table mais n'écrit rien : elle passe sur un constat posé à la main, et aucun ordre n'existe. Sans ordre, `paiement` n'a rien à exécuter ; avec un ordre mal tenu, l'argent part deux fois (un ordre recréé sous une autre clé), part trop tôt (délai de dénonciation au corporel), part vers un autre bénéficiaire (un ordre modifié après libération) ou part alors qu'un litige l'arrête (aucune suspension). Cette story fait naître l'ordre de l'accord, lui donne une identité stable et une empreinte, le libère quand ses gardes sont vraies, le suspend, et laisse la comptabilité le rejeter.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation | Preuve attendue |
|:--:|---|---|
| AC-1 | ⛔ **La transition 14 crée l'ordre, et seulement elle** (`ACC`, route unique `POST …/transitions`, champ `ordre`) : `OFFRE_ENVOYEE → ORDRE_EMIS` et les ordres sont écrits dans la même écriture, avec leur ligne de piste ; aucune autre route ne crée un ordre | test de service ; invariant de route |
| AC-2 | ⛔ **Aucun ordre sans accord complet** : `ACCORD_ENREGISTRE` est **calculé** sur l'offre en vigueur (`ACCEPTEE`, accord complet, empreinte de l'offre signée égale à celle de l'offre), plus jamais lu d'un constat posé à la main ; un accord encore à doubler (au-dessus du seuil, un seul enregistrement) est refusé ; un accord déjà ordonné aussi | tests purs et de service, mutation |
| AC-3 | ⛔ **Le montant** : la somme des lignes de l'ordre est **égale au montant accepté** (`MONTANT_ACCEPTE`) ; la somme des règlements d'indemnité non annulés du dossier ne dépasse jamais le **montant validé** (`MONTANT_VALIDE`, calculé) | tests purs, mutation |
| AC-4 | ⛔ **Plusieurs règlements par dossier** (FR-91) : un accord peut être réparti entre plusieurs bénéficiaires (une ligne, un ordre, un seul moyen chacun) ; sans lignes, un seul ordre au bénéficiaire de l'offre ; chaque ordre a sa nature (`INDEMNITE`, `PROVISIONNEL`, `COMMERCIAL`), son bénéficiaire, son montant, son moyen, son état | tests purs et de service |
| AC-5 | ⛔ **Saisie** : bénéficiaire, qualité, montant et moyen obligatoires (`ORDRE_INCOMPLET`, le champ nommé) ; moyen inconnu (`MOYEN_INCONNU`) ; **Mobile Money « bientôt »** (`MOYEN_BIENTOT` : aucun adaptateur sortant, rien de simulé, FR-223) ; **au corporel**, le bénéficiaire est la victime ou un ayant droit (`BENEFICIAIRE_CONFORME`, art. 232) | tests purs |
| AC-6 | ⛔ **Identité stable** : `ordreId` = `REG-AAAA-NNNNN-RR` (la référence `DEC-` du dossier, le rang de l'ordre dans le dossier), déterministe, jamais réattribué ; rejouer la commande rend le même ordre ; **empreinte** `empreinteOrdre` (SHA-256 du contenu immuable : bénéficiaire, montant, devise, moyen, nature, dossier, offre) ; un ordre de même identité et d'autre empreinte est refusé (`ORDRE_MODIFIE_REFUSE`) | tests purs, mutation |
| AC-7 | ⛔ **Immuable** : aucune route ne modifie un ordre ; tout changement passe par l'annulation (rejet, `A_PAYER` ou `ECHEC` seulement) puis un nouvel ordre, sous une nouvelle identité | invariant de route ; test de service |
| AC-8 | ⛔ **La marque « libéré »** est posée par `sinistres` seul quand toutes ses gardes sont vraies : `DELAI_DENONCIATION_ECOULE` (au corporel, maintenant ≥ `eligibleLe` de l'accord, calculée par 1295, non modifiable), `POLICE_A_RELIRE` (police fraîche), `ORDRE_NON_SUSPENDU`, `SEPARATION_DES_TACHES` ; à la création si elles le sont déjà (sinon l'ordre naît **différé**, `libere: false`) ; ensuite par `POST …/reglements/{ordreId}/liberation` (`CPT`) ; la libération vaut **24 heures** (`valideJusqua`, paramètre `reglement.validite_liberation`) ; au jour 14 de la dénonciation le refus, au jour 16 l'acceptation | tests purs et de service, mutation |
| AC-9 | ⛔ **La suspension** : `POST …/reglements/{ordreId}/suspension` (`RESP`, `DG`, `DT`, `AUD`) suspend ou lève, motif codé (litige, dénonciation, fraude, police invalide, restauration) et motif écrit ; un ordre suspendu perd sa libération et ne se libère plus (`ORDRE_NON_SUSPENDU`) ; lever la suspension ne le relibère pas | tests purs et de service |
| AC-10 | ⛔ **Le rejet par la comptabilité** (transition 19, `CPT`, champ `rejet.ordreId`) : motif d'au moins 10 caractères (`MOTIF_ECRIT`) ; seulement sur un règlement `A_PAYER` ou `ECHEC` (`ETAT_REGLEMENT`) ; il annule le règlement visé seul (`ANNULE`, cause, motif, auteur, date), sans toucher aux autres ; le dossier repasse `EN_VALIDATION` ; l'accord de l'assuré reste rangé | tests purs et de service |
| AC-11 | ⛔ **États et statut dérivé** (FR-92) : les états du règlement sont la liste fermée `A_PAYER`, `EN_COURS`, `INCONNU`, `PARTIEL`, `PAYE`, `ECHEC` (+ `ANNULE`) ; le statut du dossier se **dérive** de la table de vérité du PRD, donnée versionnée (honoraires et annulés exclus), testée **ligne par ligne et sur toutes les combinaisons** générées ; les trois montants (validé, payé, reste à payer = accepté − payé, jamais négatif) se lisent | tests purs générés |
| AC-12 | ⛔ **Les faits vers `paiement`** (AD-5, AD-16 ; noms déjà au manifeste) : `sinistres.reglement.ordonne@1` (un par ordre, `empreinteOrdre`, `libere`), `sinistres.reglement.libere@1`, `sinistres.reglement.annule@1`, `sinistres.ordre.suspendu@1` (absolu), publiés dans la transaction de l'écriture, valides contre leur schéma ; **jamais** de champ de santé, de motif écrit ni de date d'éligibilité | invariant des faits au contrat |
| AC-13 | **Lecture** : la vue du dossier (`GET …/dossiers/{id}` et la réponse de chaque écriture) porte `reglements` : les ordres, leur libération en cours ou non, la suspension, l'annulation, les trois montants, le statut dérivé ; **aucune route de lecture neuve**, manifeste inchangé | test de service |

## Décisions retenues par défaut (contestables)

- **D-1296-1 — La 14 est une commande explicite de l'accueil**, après l'accord complet (l'écran l'enchaîne), par la route unique : une seule route écrit le statut (AD-4), et 1295 a fait de l'accord une commande qui n'écrit que l'offre. Le PRD dit « l'enregistrement déclenche la 14 » : voir Q-PO-1296-1.
- **D-1296-2 — `ACCORD_ENREGISTRE` et `MONTANT_VALIDE` deviennent des conditions calculées** de la machine (comme la preuve d'envoi en 1293 et la réponse en 1295) : la table `2026.2` ne change pas (mêmes conditions, même empreinte) ; le refus dit pourquoi (`details.raison`).
- **D-1296-3 — L'identité est déterministe** : `REG-` + l'année et le rang de la référence `DEC-` + le rang de l'ordre dans le dossier. Une restauration qui recréerait un ordre retomberait sur la même identité : `paiement` le reconnaît (même clé), et une autre empreinte est refusée (`ORDRE_MODIFIE_REFUSE`), au lieu d'un second paiement sous une clé neuve (AD-22).
- **D-1296-4 — L'empreinte couvre le contenu immuable** (dossier, offre, nature, bénéficiaire, montant, devise, moyen), jamais la libération, la suspension ni l'état : libérer ou suspendre ne change pas l'ordre.
- **D-1296-5 — Le montant de l'ordre est le montant accepté**, réparti exactement entre ses lignes ; le plafond est le montant validé de la décision dont l'offre est née, sur le cumul des règlements d'indemnité non annulés (`INDEMNITE`, `PROVISIONNEL`, `COMMERCIAL`).
- **D-1296-6 — La nature vient de l'offre et de la décision** : offre définitive ou partielle → `INDEMNITE`, provisionnelle → `PROVISIONNEL`, décision `COMMERCIAL` → `COMMERCIAL`. `ACOMPTE` et `HONORAIRES` sont déclarés mais aucune voie ne les crée ici.
- **D-1296-7 — Un ordre naît libéré quand ses gardes sont vraies** (hors corporel, police fraîche) ; sinon différé. La libération vaut 24 heures ; au-delà, `CPT` la redemande (`paiement` n'exécute pas un ordre périmé, AD-22).
- **D-1296-8 — Libérer se juge comme émettre** pour la séparation : celui qui a validé ne libère pas (cumul 2 de la table de séparation `2026.1`, inchangée). Libérer n'est pas un acte de partie.
- **D-1296-9 — La suspension est absolue** (`suspendu: oui|non`, motif codé) et ôte la libération ; la lever ne relibère pas.
- **D-1296-10 — Le rejet porte l'ordre visé dans la transition 19** (`rejet.ordreId`) : un acte, une écriture, une ligne de piste ; le motif écrit est celui de la ligne (10 caractères, `MOTIF_ECRIT`) et ne voyage pas (`sinistres.reglement.annule@1` porte une cause codée).
- **D-1296-11 — L'état du règlement tenu par `sinistres` est une copie** : `A_PAYER` à la naissance, `ANNULE` au rejet ; les autres états viendront de `paiement.reglement.changed@1` (le registre des règlements est `paiement`, AD-5). Le statut dérivé est calculé et exposé, il n'est pas encore appliqué au dossier (aucun fait de `paiement` à lire).
- **D-1296-12 — Pas de route de lecture neuve** : la vue du dossier porte `reglements` ; le manifeste `sinistres` ne change pas (les quatre faits y sont déjà déclarés).
- **D-1296-13 — Les schémas des quatre faits sont écrits dans le dépôt du service** (`contrat/schemas/`) en attendant leur publication dans `prospera-plateforme` (`contrats/assurance/sinistres/`, auteur : groupe C) : la sous-session ne touche pas à la plateforme ; l'intégration les y porte puis les recopie à l'octet.

## Questions au PO (défaut appliqué)

- **Q-PO-1296-1 — La 14 se déclenche-t-elle d'office à l'accord complet ?** Défaut appliqué : non, commande explicite de l'accueil juste après (D-1296-1) ; une seule route écrit le statut.
- **Q-PO-1296-2 — Un ordre naît-il libéré quand ses gardes sont vraies ?** Défaut appliqué : oui, pour 24 heures (D-1296-7).
- **Q-PO-1296-3 — Un accord réparti entre plusieurs bénéficiaires doit-il l'être exactement ?** Défaut appliqué : oui (`MONTANT_ACCEPTE`) ; pas de « reste à ordonner » depuis la 14.
- **Q-PO-1296-4 — Après un rejet (19), faut-il une nouvelle offre ?** Le PRD (FR-99) dit non si le nouveau montant validé ne dépasse pas l'accepté (10a sans 10b) ; la table `2026.2` n'a aucune ligne `EN_VALIDATION → ORDRE_EMIS`. Défaut appliqué : la reprise passe par 10a → 10b → accord → 14, jusqu'à un amendement de la table (`2026.3`).
- **Q-PO-1296-5 — Qui suspend un ordre ?** Défaut appliqué : `RESP`, `DG`, `DT`, `AUD`.
- **Q-PO-1296-6 — Les espèces sont-elles acceptées à la création de l'ordre ?** Défaut appliqué : oui, le plafond et l'anti-fractionnement se jugent à l'émission (1298).

## Contrat

**Transitions existantes (route unique), champs neufs.** 14 : `ordre?: { moyen?, lignes?: [{ beneficiaire: { nom, qualite, telephone? }, montant, moyen }] }` ; 19 : `rejet: { ordreId }`.
**Écritures neuves.** `POST /api/v1/sinistres/dossiers/{id}/reglements/{ordreId}/liberation` (`CPT`) : `{ roleExerce, versionLue, cleIdempotence }` ; `POST …/reglements/{ordreId}/suspension` (`RESP`, `DG`, `DT`, `AUD`) : `{ roleExerce, versionLue, cleIdempotence, suspendu, motifCode, motif }`.
**Lecture.** Vue du dossier : champ neuf `reglements { ordres[], montants { valide, accepte, paye, resteAPayer }, statutDerive? }`.
**Données.** Sur le dossier (Mixed, ajout seul) : `reglements[]` (`ordreId`, `rang`, `nature`, `beneficiaire`, `montant`, `devise`, `moyen`, `offreRang`, `empreinteOrdre`, `etat`, `ordonnePar`, `ordonneLe`, `accordEnregistrePar[]`, `valideePar`, `eligibleLe?`, `liberation?`, `suspension?`, `annulation?`). Paramètre versionné `reglement/reglement-2026.1.json` (moyens et leur état, natures, qualités au corporel, validité de la libération, motifs de suspension, états, table de vérité), empreinte testée.
**Faits (neufs à la publication, déjà au manifeste).** `sinistres.reglement.ordonne@1`, `sinistres.reglement.libere@1`, `sinistres.reglement.annule@1`, `sinistres.ordre.suspendu@1` ; schémas dans `contrat/schemas/` (D-1296-13). **Table :** inchangée (`2026.2`). **Manifeste :** inchangé.

## Ce qui manque côté `paiement` (lu sur `prospera-paiement-service` `origin/dev` `2de87a2`, sans y toucher)

Existe : la Créance et ses faits (963, 965, 976, 1136, 1090, 1144), les **ordres de paiement sortants génériques** de STORY-668 (FR-P65 → P69 : préparé, validé par un autre, transmis par PI-SPI ; identifiant = l'`ObjectId` de `paiement` ; états `PREPARE`, `EN_TRANSMISSION`, `TRANSMIS`, `EXECUTE`, `REJETE`, `ANNULE`), le rapprochement. N'existe pas (**→ D**, amendement « règlements de sinistres » du 2026-11-13, après le reste d'EPIC-231) :
1. les consommateurs de `sinistres.reglement.ordonne@1`, `.libere@1`, `.annule@1` et `sinistres.ordre.suspendu@1` ;
2. le **registre des règlements sortants** tenu par l'`ordreId` de `sinistres` (clé d'idempotence gardée à chaque tentative ; `ORDRE_MODIFIE_REFUSE` sur une autre empreinte ; états `A_PAYER`, `EN_COURS`, `INCONNU`, `PARTIEL`, `PAYE`, `ECHEC`, `ANNULE`) ;
3. le **refus d'exécuter** un ordre non libéré, suspendu ou dont `valideJusqua` est passé ;
4. le chèque enregistré (banque, numéro, `CHEQUE_EN_OPPOSITION`, `OPPOSITION_NON_ENREGISTREE`) ;
5. le fait **`paiement.reglement.changed@1`** (état absolu : `ordreId`, état, moyen, état du chèque, référence ; Q-6 de la spine) et son schéma ;
6. le second contrôle des ordres de sinistres (SEP-04, seuil `reglement.second_controle_seuil`) et le doublon sur 30 jours (bénéficiaire et sinistre, jamais le montant).

## Plan de preuves (sans Docker)

`npm ci` ; tests purs de `reglement/ordre.ts` (identité, empreinte, jugement de l'ordre, gardes de libération, suspension, rejet, montants, table de vérité générée, empreinte du paramètre) ; tests de service sur le dépôt mémoire (14, libération, suspension, 19, vue) ; machine et invariants (route, faits au contrat, topics publiés) ; suite `src/modules/sinistres` puis suite complète ; lint et prettier des fichiers touchés, `tsc --noEmit`, `npm run build` ; **mutation de chaque règle neuve**.

## Livraison (sans Docker, poste 1)

**2026-12-22** — `prospera-sinistres-service` **#40** (`MNV-1296`, tête `d827081`, base `MNV-1295`, non fusionnée, empilée sur #34 → #39) :

- `reglement/ordre.ts` (pur) + `reglement-2026.1.json` (empreinte `5e38b9a4…` testée) : identité `REG-AAAA-NNNNN-RR` et empreinte (`ORDRE_MODIFIE_REFUSE`), un ordre par ligne (somme exacte de l'accepté), cumul au plus le validé, moyens (`MOBILE_MONEY` « bientôt »), bénéficiaire conforme au corporel, gardes de la marque « libéré » (24 heures), suspension, rejet, montants et statut dérivé par la table de vérité du paramètre.
- La machine reçoit `ordreDeLAccord` : `ACCORD_ENREGISTRE` et `MONTANT_VALIDE` sont calculés par le service (un constat posé à la main ne suffit plus) ; table `2026.2` inchangée. Le service juge l'ordre après la machine (14), rejette l'ordre visé (19, `rejet.ordreId`), libère (`POST …/reglements/:ordreId/liberation`, CPT) et suspend (`POST …/suspension`, RESP, DG, DT, AUD) ; vue `reglements` dans `GET /dossiers/:id` ; champ Mongo `reglements` (Mixed). **Manifeste inchangé** (les quatre faits y étaient déjà, aucune route de lecture neuve).
- Quatre faits et leurs schémas locaux (`contrat/schemas/`, clé `aPublier` dans `ORIGINE-DES-SCHEMAS.json`) : ni motif écrit, ni date d'éligibilité, ni téléphone (testé par `faits-au-contrat`).
- **Prouvé sans Docker** (Node 24) : `npm ci` ; `tsc --noEmit` 0 erreur ; `npm run build` vert ; eslint + prettier propres sur les fichiers touchés ; 22 tests purs (dont 312 combinaisons générées de la table de vérité), 9 de service (dépôt mémoire), machine 355 (+2), faits au contrat +1 ; suite complète `--maxWorkers=3` : **89 suites vertes sur 90 (1 ignorée), 1527 tests verts, 6 ignorés** ; e2e sans pile : 5 suites, 38 tests verts ; **24 mutations : 22 rouges sur l'assertion**, 2 équivalentes (`tousPayes`, que les lignes 1 → 3 rendent toujours vrai ; la séparation à l'émission, que le cumul 14 de la machine refuse déjà sur le même VALIDER). Une mutation survivante (la borne de `MONTANT_VALIDE` à la saisie) a fait ajouter un test au franc près.
- **Q-PO** : les six défauts de la fiche sont appliqués tels quels.

**Reste à prouver sous Docker (poste 1, à l'intégration)**
- `docker compose up`, `/health` ; câblage du contrôleur, des DTO et des deux POST.
- Banc MongoDB réel : `reglements` en Mixed, dates relues en `Date`.
- Suites Kafka des quatre topics ; e2e sans stub ; parcours HTTP 10b → accord → 14 → libération → 19.
- Publier les quatre schémas dans `prospera-plateforme` (`contrats/assurance/sinistres/`), puis les recopier à l'octet et retirer la clé `aPublier`.
- Rebase de la pile #34 → #40 dans l'ordre ; rien à recopier du manifeste.
- Côté `paiement` (**→ D**) : les six points de « Ce qui manque côté `paiement` ».
