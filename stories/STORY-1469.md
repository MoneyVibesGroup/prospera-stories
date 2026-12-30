# STORY-1469 : Clore l'exercice même si le suivant change de système ou est tenu aux cahiers

Status: proposed — demandée par A et B le 30/12/2026, trouvée par D en relisant l'écran de STORY-1468. **Entre dans la V1.**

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
