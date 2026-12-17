# STORY-1247 : Les garde-fous de l'IA : autonomie interdite, aucun chiffre inventé, santé hors instance, provenance obligatoire

Status: done (2026-12-16) — lot 9 de B, n° 4 (`coordination/PLAN-LOT-9-2026-12-08.md` §4.2, ligne 4 ; identifiant
réservé par le plan).

**Épic :** EPIC-247 (garde-fous ★) · FR-14, FR-16, FR-19, FR-20, FR-26, FR-28, FR-36, FR-143, FR-179 · spine de l'IA
commune AD-6, AD-26, AD-27, AD-46 ; PRD de l'IA commune, annexe B (`sources[]`, état `NON_SOURCEE`, codes).
**Dépôts :** `prospera-plateforme` (`contrats/ia/`, étiquette `contrats-ia-v4`), `prospera-ia-service` (module `ia`,
dossier neuf `garde-fous/`)
**Points :** 8 · **Rempart :** R7 · **Dépend de :** STORY-1246, STORY-1268
**Attendue par :** STORY-1281 (D, agents sous mandat : la liste des objets interdits), 1279 et 1280 (D), FE-181
(A : « une carte sans provenance n'est pas rendue », AC-3), FE-182 et FE-190 (A, par 1252 → 1254 et 1272), 1248 → 1254
(B : aucune capacité `ANALYSE` avant 1247, arbitrage du PO du 16/12, point 8).
**Sources :** plan du lot 9 §2.3 (R7), §4.2, §4.4 ; `epics-ia-commune-2026-11-13.md` (EPIC-247, « Fini quand ») ;
spine de l'IA commune (AD-6, AD-26, AD-27, AD-46) ; PRD de l'IA commune, annexe B ; fiches 1246 (D-1246-13, D-1246-14)
et 1268 (D-1268-11, « Nommé pour plus tard ») ; journal de B, « Arbitrages du PO du 16/12 » (points 7 et 8). Code relu
avant la fiche : `prospera-ia-service` `a7bad9f` (`capacites/`, `propositions/port.service.ts`,
`decisions.service.ts`, `passerelle/`, `registre/chaine.ts`, `test/ia/`), `prospera-plateforme` `057c4b8`
(`contrats/ia/`, `classification-sante/`), branche `MNV-1279` de D (`comptabilite/imputation@1`).

---

## Pourquoi

Avant la première capacité métier (1248 → 1254) et les agents de D (1281), l'IA doit porter ce qu'elle ne fait
jamais : agir seule sur un crédit, une garantie, un sinistre, un paiement, un refus, un blocage ou une résiliation ;
écrire un chiffre que personne ne lui a donné ; envoyer de la santé hors de l'instance ; rendre une proposition dont
on ne peut pas dire d'où elle vient. Ces quatre garde-fous sont posés au port et à la passerelle, une fois pour
toutes les capacités.

## Ce qui existait déjà (relu avant la fiche)

- 1246 : `AUTO` et `AUTO_SOUS_MANDAT` refusés sur une capacité déclarée `JURIDIQUE_OU_FINANCIER`
  (`TYPE_NON_AUTONOMISABLE`) ; `REGLE` et `MANDAT` refusés à la décision (`DECIDEUR_NON_PERMIS`). Rien ne relie une
  capacité aux objets interdits : la catégorie déclarée faisait foi.
- 1268 : la passerelle masque, journalise avant l'envoi et ferme en cas d'échec ; `SANTE_HORS_INSTANCE` est dans la
  table des codes (v1) mais rien ne le lève ; aucun contrôle des nombres du texte rendu.
- Le contrat a `sources[]` et `explication`, mais une proposition sans provenance est rendue et stockée.
- `prospera-plateforme/classification-sante/` (STORY-983, C) : le registre unique des champs et pièces classés santé.
- D (`MNV-1279`) : `comptabilite/imputation@1`, `REGLE`, `RECOMMANDATION`, `JURIDIQUE_OU_FINANCIER`, sans `effets` ;
  son explication cite des numéros de compte (le contrôle des chiffres ne vise que le texte d'un modèle).

## Contrat annoncé avant la fusion (« ⚠ Contrats » du journal de B, 16/12)

`prospera-plateforme/contrats/ia/` (branche `MNV-1247`, étiquette `contrats-ia-v4` après la fusion), par ajout :
- `codes-ia.json` **v4** : `NON_SOURCEE` (`200`, `ETAT`, AD-26). Les 29 codes v3 inchangés.
- `reponse-proposition.schema.json` (`@1`, par ajout) : l'état `NON_SOURCEE` (sans proposition).
- `redaction.schema.json` (`@1`, par ajout) : le motif de repli `CHIFFRE_NON_SOURCE`.
- `objets-interdits.json` (neuf, avec `objets-interdits.schema.json`) : version `2026.1`, sept objets
  (`credit`, `garantie`, `sinistre`, `paiement`, `refus`, `blocage`, `resiliation`). **Pour D (1281)** : à copier à
  l'octet pour le chargeur du catalogue des types d'action ; **pour tout consommateur** : la seconde garde.

`prospera-ia-service` (aucune route neuve, aucun fait Kafka, aucun manifeste) : la réponse du port peut être
`200 { etat: 'NON_SOURCEE', motif }` ; une capacité de langage peut rendre `422 SANTE_HORS_INSTANCE` ; la fiche de
capacité gagne `effets[]`, `touchePersonne` et `revueJuridique` (facultatifs) ; le registre gagne
`PROPOSITION_NON_SOURCEE` (catégorie `INVOCATION`) et emploie `REFUS_PASSERELLE` (catégorie `PASSERELLE`). Cliché
`openapi.json` régénéré (énumération de `etat`) : **A** régénère ses types.

## Ce qui doit être vrai à la fin

1. **Autonomie interdite** (AD-6, AD-46) : une capacité dont les `effets` rencontrent la liste, ou qui ne les déclare
   pas, est servie `JURIDIQUE_OU_FINANCIER` quelle que soit sa déclaration ; `AUTO` et `AUTO_SOUS_MANDAT` y sont
   refusés (`TYPE_NON_AUTONOMISABLE`), une décision `REGLE` ou `MANDAT` aussi (`DECIDEUR_NON_PERMIS`) ; `AUTO` reste
   admis sur une capacité non engageante sans effet interdit.
2. **Revue juridique** (FR-28) : une capacité qui touche une personne n'est pas servie sans revue juridique datée
   (`CAPACITE_NON_DECLAREE`).
3. **Provenance obligatoire** (annexe B) : `REGLE` sans règle citée, `MODELE` sans facteurs, `LANGAGE` sans source,
   `ANALYSE` sans source ⇒ `200 { etat: 'NON_SOURCEE' }`, rien de stocké, rien dans la file, une ligne
   `PROPOSITION_NON_SOURCEE` au registre (chaîne intègre, `registre-complet` vrai).
4. **Santé hors instance** (AD-27) : vers un modèle hors de l'instance, une demande d'une capacité de langage qui porte
   un champ classé au registre `classification-sante` (par son nom, ou une valeur de type de pièce médicale) ou un
   texte médical (détecteur implicite, corpus d'essai à fuite 0) ⇒ `422 SANTE_HORS_INSTANCE`, une ligne
   `REFUS_PASSERELLE` (noms des champs seulement), **aucun octet** au modèle. En profil `LOCAL`, la même demande part
   au modèle de l'instance ; sans modèle, le gabarit est rendu sur le service.
5. **Aucun chiffre inventé** (AD-26) : un texte du modèle dont un nombre ne se retrouve ni dans les données ni dans le
   calcul de la règle est jeté : gabarit, mention, motif `CHIFFRE_NON_SOURCE`, statut au registre.
6. **Mutation** : retirer une classification du registre épinglé, ou un objet de la liste, fait échouer un test ;
   les copies sont gardées par leur empreinte (`ORIGINE.json`).
7. **Dette Docker de B** (consigne de la session mère, 16/12) : passe Docker **exclusive** : image `verification`,
   `test/mongo` et `test/pile` (1246, 1268, et ces garde-fous sur MongoDB réel), contrat par HTTP, passerelle sous
   Ollama `qwen2.5:3b` (profil `langage`).

## Décisions retenues par défaut (contestables)

- **D-1247-1** — La liste des objets interdits est la donnée unique `contrats/ia/objets-interdits.json` de la
  plateforme : les sept objets d'AD-6 ; `paiement` couvre le décaissement et la suspension (la suspension pour fraude
  est une mise en attente humaine). Elle ne se réduit que par une décision du PO et un amendement de la spine.
- **D-1247-2** — Une capacité déclare ses `effets` ; un effet non déclaré vaut engageant (comme un type d'action non
  déclaré, AD-46). Le chargeur **force** la catégorie et le dit au journal du démarrage, il ne refuse pas de monter.
  La réversibilité (`reversible`) et le mandat sont des propriétés des types d'action : 1281 (D).
- **D-1247-3** — Provenance : `REGLE` ⇒ `regleAppliquee` ; `MODELE` ⇒ `facteurs` ; `LANGAGE` ⇒ `sources` ;
  `ANALYSE` ⇒ `sources`. `NON_SOURCEE` est un **état de la réponse** (`200`), la proposition n'est ni stockée ni dans
  la file ; elle reste « visible » au registre (ligne `PROPOSITION_NON_SOURCEE`, empreinte du résultat, ce qui manque).
  L'annexe B dit « non affichée » et le PRD « visible mais inacceptable » : retenu, non rendue, visible au registre.
  Arbitrage du PO (17/12) : NON_SOURCEE : CONFIRME. Pour une affirmation légale, l'écran affiche la mention « réponse non sourcée », jamais le texte (ajout aux fiches 1249 et 1272).
- **D-1247-4** — « Hors de l'instance » : un modèle configuré, sauf en profil `LOCAL` (le modèle de l'instance, hôte
  interne seulement). En `EN_LIGNE`, même le modèle ouvert hébergé par Money Vibes est tenu pour hors de l'instance
  (AD-27 l'admet comme issue : à trancher, défaut fermé).
  Arbitrage du PO (17/12) : CONFIRME, PROVISOIRE : l'ouverture passera par un champ du pack du pays et une revue juridique (assurance, lot 11).
- **D-1247-5** — Les champs classés se cherchent dans **toute** la demande (le texte d'AD-27 : « une demande dont un
  champ est classé santé »), pas seulement dans les champs que le gabarit envoie ; le registre `classification-sante`
  est copié à l'octet à l'étiquette `contrats-ia-v4`.
- **D-1247-6** — Le détecteur de santé implicite est un **lexique fermé** de racines, passé sur ce qui partirait en
  clair (les champs masqués ne partent pas tels quels) ; il préfère un refus de trop à une fuite (« santé » seule,
  « analyse », « scanner », « pharmacie », « décès » n'y sont pas). Une détection implicite rend aussi `422`.
  Arbitrage du PO (17/12) : CHANGE : une détection implicite fait revenir au gabarit (mention « Rédigé sans modèle de langage », motifRepli SANTE_IMPLICITE, ligne REFUS_PASSERELLE au registre, aucun octet ne part) ; le 422 SANTE_HORS_INSTANCE reste pour un champ classé santé (AD-27) ; lexique fermé confirmé ; AC bloquant de 1272.
- **D-1247-7** — Le contrôle des chiffres ne vise que le **texte d'un modèle** (une règle N0 est déterministe, elle
  peut citer un compte) ; les sources sont les données de la demande et le contenu calculé par la règle ; un nombre
  arrondi au nombre de décimales écrites compte ; un texte fautif est **remplacé par le gabarit** (jamais bloquant),
  pas refusé en `422` comme le dit l'annexe B pour `CHIFFRE_NON_SOURCE`.
  Arbitrage du PO (17/12) : CONFIRME quand la capacité a un gabarit ; une capacité sans gabarit (Copilot, FR-132) rend 422 CHIFFRE_NON_SOURCE (fiche 1272) ; l'amendement de l'annexe B revient à l'utilisateur.
- **D-1247-8** — La revue juridique est une donnée de la fiche (`touchePersonne`, `revueJuridique {le, reference}`),
  pas encore un registre de revues : l'interrupteur et sa trace viennent avec la première capacité qui touche une
  personne (1273, puis l'assurance au lot 11).
- **D-1247-9** — Renvoyés : `MONTANT_INTERDIT` (interdiction de sortie d'un montant sur un objet : la première
  capacité qui le déclare, assurance au lot 11) ; `PHRASE_SANS_SOURCE` par phrase (1254, 1272 : le contrat de la
  rédaction sourcée) ; équité et `VARIABLE_NON_AUTORISEE` (1273, lot 11) ; observation et opposition de la personne
  (FR-22) ; échantillon d'audit (FR-27) ; jeu d'attaques d'injection daté (1272) ; balayage CI des étiquettes `ia:*`
  chez les modules qui changent un état (1281, D).

## Écarts aux fiches qui attendent 1247

- **FE-181 (A), AC-3** : « une carte sans provenance n'est pas rendue » est tenu par le serveur (`NON_SOURCEE`, la
  file ne la porte jamais). Pour l'écran : l'état `NON_SOURCEE` d'une demande se traite comme les autres états (rien
  à afficher).
- **1281 (D)** : `objets-interdits.json` (contrats-ia-v4) est la liste à copier ; la fiche de capacité porte `effets`.
- **1279 (D)** : `comptabilite/imputation@1` reste `JURIDIQUE_OU_FINANCIER` (sans `effets`, elle l'est de toute façon).

## Livraison (16/12)

- **PR** : plateforme **#62** (dev `4bd87ba`, étiquette annotée `contrats-ia-v4`) ; prospera-ia-service **#6** (dev
  `90b6f5b`) ; fiche et annonce : stories #1496 ; clôture : branche `docs-1247-fin`.
- **Preuves locales** (sans CI GitHub) : plateforme 985/985 (`contrats-ia` 22/22), typecheck 0 ; ia-service, étage
  `verification` (lint, typecheck, jest) 298/298, 69 sautés hors pile ; jest ciblé sur l'hôte 228/228 (garde-fous 82,
  dont le corpus de santé implicite à fuite 0) ; `openapi.json` régénéré ; **mutation 16/16** (objets interdits, chargeur,
  provenance, chiffres, santé, passerelle, port).
- **Passe Docker exclusive** (consigne de l'utilisateur ; verrou de 21:58 à 22:18, puis de 22:21 à 22:22) :
  - image `verification` construite en 126 s ; pile `en-ligne` et `local` saine, `ia-local` sans port publié ;
  - contrat par HTTP contre les deux profils : 23/23 ;
  - `test/mongo` 65/65 : 1246, 1268 et ces garde-fous sur MongoDB réel ;
  - `test/pile` (décision par Kafka) : 1/1, rejoué sur un service neuf (cache JWKS, voir « Pièges » du journal) ;
  - Ollama `qwen2.5:3b` (profil `langage`) : `langage.spec` 3/3. Le modèle rédige en `LANGAGE` et passe le contrôle
    des chiffres ; une note médicale en `EN_LIGNE` rend `422 SANTE_HORS_INSTANCE`.
  - La dette Docker de 1245, 1246 et 1268 est payée.
- **Au PO** : D-1247-3, D-1247-4, D-1247-6, D-1247-7 (journal de B, « Questions »).

## Nommé pour plus tard

- **1248** : la garde `IA_NOT_ENTITLED` et le catalogue lisent les fiches gardées (catégorie forcée, revue juridique).
- **1254, 1272** : `PHRASE_SANS_SOURCE` par phrase, et le contrat de la rédaction sourcée.
- **1273** : l'équité, `VARIABLE_NON_AUTORISEE`, l'interrupteur de revue juridique tracé.
- **1281 (D)** : le chargeur des types d'action lit `objets-interdits.json` ; le balayage CI des étiquettes `ia:*`.
- **Lot 11 (assurance)** : `MONTANT_INTERDIT` et ses `interdictions[]`.
- **Plus tard** : l'observation et l'opposition de la personne concernée (FR-22), l'échantillon d'audit (FR-27).
