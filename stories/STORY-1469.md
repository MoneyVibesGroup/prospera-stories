# STORY-1469 : Clore l'exercice même si le suivant change de système ou est tenu aux cahiers

Status: code (poste 2, 2026-12-31) — PR balance #243 puis comptabilité #100, à intégrer par le poste 1 — demandée par A et B le 30/12/2026, trouvée par D en relisant l'écran de STORY-1468. **Entre dans la V1.**

**Dépôts :** comptabilité, et selon la vérification balance-service ; textes de l'écran 1468 (A). **Proposé :** C écrit, B relit.

## Le problème, lu dans comptabilité f56c907
- L'entreprise passe du système minimal (SMT) au système normal (SN), ou l'inverse, d'un exercice à l'autre : la clôture répond `REFERENTIELS_DIFFERENTS`. Le cabinet ne peut rien faire ; la seule sortie serait une fausse décision de système. La contrepassation des régularisations porte le même refus.
- L'exercice suivant est tenu aux cahiers : `EXERCICE_SUIVANT_TENU_AUX_CAHIERS`, même si aucun cahier n'est saisi. Les deux se cumulent : pour un exercice en SMT, Prospera propose elle-même « aux cahiers ».

Hors sujet : un exercice lui-même tenu aux cahiers ne se clôt pas par cette route.

## Ce qui doit être vrai à la fin
| # | Critère |
|:--:|---|
| AC-1 | De SMT à SN ou de SN à SMT, l'exercice se clôt et les soldes se reportent. Aucune table à écrire : les deux plans publiés ont les mêmes comptes et libellés ; le SMT a seulement le 687 en plus, un compte de charge qui ne se reporte pas. Prouvé sur les plans publiés, pas supposé |
| AC-2 | Le refus ne reste qu'entre familles différentes (SYSCOHADA, SFD, CIMA) |
| AC-3 | La contrepassation des régularisations suit la même règle |
| AC-4 | En sortie de SMT, l'écran prévient : des créances et des dettes peuvent ne pas être en écritures ; le cabinet les ajoute au premier jour de l'exercice en SN |
| AC-5 | Suivant aux cahiers : la clôture passe, sans écriture d'à-nouveaux. Les soldes, calculés comme aujourd'hui, sont gardés avec la clôture et marqués « non passés en écritures ». La balance définitive part comme aujourd'hui |
| AC-6 | Rouvrir puis reclore donne le même résultat, dans les deux cas ; deux clôtures simultanées n'en font qu'une (vrai MongoDB) |
| AC-7 | Les soldes provisoires suivent la même règle que la clôture : tant que l'exercice en SMT n'est pas clôturé, le suivant en SN montre déjà ses soldes d'ouverture provisoires, au lieu de les dire indisponibles (`REFERENTIELS_DIFFERENTS`). Entre deux familles, ils restent indisponibles |

## À vérifier avant le code
- D'où balance-service tire les soldes d'ouverture des cahiers. Lu par C le 30/12 : d'une balance **validée** de l'exercice précédent (`POST …/balance/a-nouveaux`, comptes 1 à 5), jamais de la comptabilité. Reste à prouver que la balance définitive publiée à la clôture suffit.
- Comment l'année d'après repart si le dossier revient au journal.
- L'accord avec les soldes provisoires de STORY-1439 (pas 2), qui touchent les mêmes fichiers.

## Liens
STORY-970, 1149, 1439, 1468.

## Comment (poste 2, 2026-12-31, partie serveur)

Branches `MNV-1469`, posées sur `MNV-1470`, elle-même sur les branches de STORY-1439.

### Ce que la vérification a donné

- **Plans publiés :** SN (`syscohada-revise@2.5`) et SMT (`smt-togo@1.1`) ont les mêmes 1 409 comptes et les mêmes libellés ; le SMT a le 687 en
  plus. Mêmes comptes de clôture (bilan, gestion, résultat 131 / 139) et mêmes collectifs. Aucune table à écrire.
- **La balance définitive ne suffit PAS à `balance-service`.** Elle part avec ses comptes 6, 7 et 8 encore ouverts (la clôture ne passe
  aucune écriture de détermination). `POST …/balance/a-nouveaux` la refuse donc (`RESULTAT_NON_DETERMINE`, « soldez les classes 6 et 7 »), un
  geste impossible sur un exercice scellé. Sans correction, l'exercice aux cahiers n'aurait jamais ses soldes d'ouverture.
- **Retour au journal l'année d'après :** 2026 au journal, 2027 aux cahiers, 2028 au journal. Rien à changer : 2028 dit que ses soldes sont
  indisponibles (`EXERCICE_PRECEDENT_AUX_CAHIERS`) jusqu'à ce que le cabinet les reprenne en écritures, comme aujourd'hui.

### Comptabilité

| Où | Ce qui change |
|---|---|
| `POST …/cloture`, suivant en SN / SMT | passe ; `REFERENTIELS_DIFFERENTS` ne reste qu'entre familles |
| `POST …/cloture`, suivant aux cahiers | 201, sans écriture. `aNouveaux.passesEnEcritures: false`, `journal: null`, et `aNouveaux.soldes` : les lignes calculées (compte, libellé, débit, crédit, tiers, échéance, référence) |
| `aNouveaux` de toutes les clôtures | champs neufs `passesEnEcritures`, `soldes` (vide si passés), `referentiel` (celui de l'exercice suivant) ; `journal` devient nullable |
| Soldes provisoires | même règle de famille |
| Contrepassation d'une régularisation | même règle de famille |
| `POST …/tenue/correction` (1470) | refus neuf 409 `EXERCICE_PRECEDENT_CLOTURE` : l'exercice d'avant a été clos en gardant des soldes pour celui-ci. On le rouvre, on corrige, on reclôt |

### balance-service

`POST …/balance/a-nouveaux` et la lecture de la reprise déterminent elles-mêmes le résultat d'une balance **venue de la comptabilité, arrêtée au
dernier jour de l'exercice**, en SN ou en SMT : le net des classes 6, 7 et 8 va au 131 ou au 139, comme à la clôture. L'aperçu le dit
(`AVERTISSEMENT`). Toute autre balance aux comptes de gestion ouverts reste refusée. La date d'arrêté vient de `metadata.periode`, déjà envoyée ;
elle est désormais gardée sur la balance (`arreteeAu`). Une balance reçue avant ce changement reste refusée : la republier suffit.

### Décisions

- **D-1469-1 :** la clôture vers un exercice aux cahiers laisse une entrée dans la piste de cet exercice (`A_NOUVEAUX_NON_PASSES`). Elle sert aussi à
  départager une clôture et une correction de tenue simultanées.
- **D-1469-2 :** l'exercice suivant aux cahiers doit être ouvert et contigu, comme un exercice au journal.
- **D-1469-3 :** suivant aux cahiers, la contrepassation d'une régularisation reste refusée : elle n'a pas où s'écrire. **Tranché par B :** non, voir plus bas.
- **D-1469-4 :** du SN vers le SMT, la contrepassation reste refusée par `JOURNAL_DES_OPERATIONS_DIVERSES_ABSENT` : le plan SMT n'a que le journal de
  trésorerie et celui des à-nouveaux. Aucun des deux ne convient. **Tranché par B :** journal de trésorerie, voir plus bas.

- **D-1469-5 (poste 2, à relire par B) :** `nonPassee` n'est **pas retiré** quand l'exercice suivant passe au journal. La régularisation est validée, et
  une écriture validée ne se réécrit jamais (STORY-964). Le fait reste donc sur elle ; la liste en lit l'effet : la contrepassation si elle
  existe, `NON_PASSEE` tant que le suivant est aux cahiers, `ABANDONNEE` si elle a été créée puis abandonnée. Même résultat pour le cabinet.

**AC-4 et les textes de l'écran** restent à A.

## Réponses de B (2026-12-31)

Lues sur `MNV-1470` et sur les branches de C, `STORY-1469-clore-autre-systeme` (`d1bc843`) et `STORY-1469-reprise-autre-systeme` (`db31ab2`).

### D-1469-3 : la régularisation se valide, sans contrepassation

Proposition de C retenue. Refuser empêcherait de clore, alors que la régularisation est juste pour l'exercice qui se ferme.

1. **La régularisation garde pourquoi** (`contrepassation.nonPassee`), la piste aussi, et la liste dit `NON_PASSEE`, jamais `ABANDONNEE`.
2. **La tenue du suivant se décide dans la transaction de la validation**, pas avant. Chez C, `preparer` la lit hors transaction : une
   correction de tenue (1470) passée entre-temps laisserait un exercice au journal sans sa contrepassation, sans que rien le dise. Quand la
   contrepassation s'écrit, le cas est déjà couvert (la numérotation relit la tenue). Quand elle ne s'écrit pas, laisser une entrée dans la
   piste de l'exercice suivant, comme D-1469-1, et relire la tenue.
3. **Si l'exercice suivant repasse ensuite au journal (1470)**, avant la clôture : la correction crée au brouillard, dans sa transaction, les
   contrepassations non passées de l'exercice d'avant, et retire `nonPassee`. Sans cela, la charge compterait deux fois. Une régularisation
   elle-même contre-passée n'est pas reprise.
4. **Le cabinet est prévenu.** La clôture rend la liste des contrepassations non passées (numéro, libellé, montant, comptes), et l'aperçu de la
   reprise dans `balance-service` avertit. Une dépense de cahier ne s'impute que sur la classe 6 (`COMPTE_HORS_CLASSE_6`) : la facture payée
   aux cahiers compte donc la charge une seconde fois, et la dette 408 reste ouverte.

Le point 4 prévient, il ne corrige pas : **les cahiers n'ont aujourd'hui aucun moyen de solder cette dette.** C'est une story à part, à réserver
par C. Elle ne bloque pas 1469.

### D-1469-4 : vers le SMT, elle va au journal de trésorerie

Proposition de C retenue.

- **Il l'accepte déjà.** Ce journal n'impose pas de compte de trésorerie (D-973-6), et c'est là que se saisit toute écriture d'un exercice en SMT.
- **Elle est nécessaire.** Les recettes et les dépenses de l'état SMT viennent des comptes, qui comprennent déjà les charges non payées. Sans
  contrepassation, la charge compterait deux fois.
- **Le journal des à-nouveaux ne convient pas :** la reprise de l'ouverture n'y met que des soldes.

Règle : d'abord le journal d'opérations diverses s'il existe (un exercice en SMT ouvert avec l'ancien plan en a un), sinon celui de nature `TRESORERIE`,
sinon le refus d'aujourd'hui. Ce repli vaut pour la contrepassation seulement. Aucun code de journal ni nom de référentiel en dur.

### Essais attendus sur un vrai MongoDB

- Validation d'une régularisation et correction de tenue au même instant, dans les deux sens : jamais un exercice au journal sans sa contrepassation,
  jamais une écriture dans un exercice aux cahiers.
- Suivant aux cahiers, régularisation validée, puis tenue corrigée vers le journal : la contrepassation est au brouillard, une seule fois.
- SN vers SMT : la contrepassation est dans `TR` ; une fois validée, le compte 408 est soldé et la charge de l'exercice suivant est nette.

À garder aussi du travail de C : le socle prend le référentiel de l'exercice qu'il **ouvre**.

## Livraison (poste 2, 2026-12-31)

| Dépôt | PR | Base réelle |
|---|---|---|
| `prospera-balance-service` | #243 | `MNV-1470` (#242), sur 1439 (#239) |
| `prospera-comptabilite-service` | #100 | `MNV-1470` (#99), sur 1439 (#98) |

Les réponses de B sont codées :

| Réponse | Dans le code |
|---|---|
| D-1469-3, point 2 | la validation relit la tenue du suivant dans sa transaction et consigne `CONTREPASSATION_NON_PASSEE` dans la piste de cet exercice. Croisée avec une correction, elle répond au pire `CHANGEMENT_DE_TENUE_EN_COURS` : il suffit de recommencer |
| D-1469-3, point 3 | la correction vers le journal crée les contrepassations manquantes au brouillard, une seule fois, sauf celles d'une régularisation contre-passée (voir D-1469-5) |
| D-1469-3, point 4 | `aNouveaux.contrepassationsNonPassees` (écriture, numéro, libellé, montant, comptes, et depuis le 01/01 les `lignes` : compte, débit, crédit, TVA comprise) à la clôture ; un avertissement à la reprise si le 408, le 418, le 476 ou le 477 porte un solde |
| D-1469-4 | journal d'opérations diverses, sinon journal de trésorerie, sinon le refus d'aujourd'hui |

**Prouvé ici.** Les trois essais demandés par B, dont la validation et la correction de tenue au même moment dans les deux ordres, sur un vrai MongoDB
et un Kafka simulé en mémoire : `test/socle/cloture` 38 sur 38 et `regularisations` 13 sur 13. Suites unitaires et mutations : dans les PR.

**Trouvé et corrigé en passant (balance).** `adaptateur` (STORY-926) et `saisieInventaire` (FE-084) n'étaient **jamais enregistrés** : la liste
blanche du dépôt les oubliait. Une balance issue des cahiers n'était donc pas reconnue comme telle, et la saisie d'un inventaire ne se relisait pas.
Les balances déjà en base ne se réparent pas seules.

**Contrat, pour l'écran (A).** `aNouveaux.journal` peut être `null` ; `passesEnEcritures`, `soldes`, `referentiel` et `contrepassationsNonPassees` sont
neufs. Le refus `EXERCICE_SUIVANT_TENU_AUX_CAHIERS` n'existe plus. `NON_PASSEE` s'ajoute aux statuts de contrepassation. `EXERCICE_PRECEDENT_CLOTURE`
est neuf à la correction de tenue.

**Reste au poste 1.** Intégrer après 1470, balance avant comptabilité ; `test:socle` sur un vrai Kafka ; e2e ; démarrage sous Docker ; un essai entre les
deux services : clore, puis reprendre dans les cahiers. Le commentaire du manifeste `comptabilite` (prospera-stories, copié dans le service) dit encore
« même référentiel » : à mettre à jour des deux côtés ensemble. **B** relit, D-1469-5 d'abord. **C** réserve la story des cahiers qui ne savent pas solder
une dette de l'année précédente (demande de B).
