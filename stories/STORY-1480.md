# STORY-1480 : prévenir les cabinets qui ont envoyé une lettre pendant qu'une relecture était annoncée à tort

**Statut :** écrite le 31/12/2026, à prouver (types, suites entières, MongoDB et Kafka réels). **V1**, avant le lancement.
**Branches :** cabinet-service `a-1480-cabinet` (sur `a-1358-cabinet`), notification-service `MNV-1480-avis-relecture-2`, manifestes `STORY-1480-manifeste-missions` (missions 0.16.0) et `STORY-1480-ecrite` (notification 1.6.0).
**Arbitrage :** Fable, 31/12/2026, par délégation de l'utilisateur (`_passation-groupe-A/arbitrage-31-12-d.md`, point 1358 a). Story à part : avis de B, pour ne pas retarder le retrait de la phrase fausse.

## Pourquoi
STORY-1358 permet d'annuler la relecture d'une version du modèle de lettre de mission. Un cabinet qui a envoyé une lettre pendant que son écran disait « relu par un professionnel » à tort n'en apprend rien aujourd'hui. La lettre reçue par le client, elle, n'a jamais porté cette mention.

## Ce qui est voulu
1. L'avis va aux seuls cabinets dont une lettre a été ENVOYÉE entre `le` et `annuleeLe` et dont le texte vient de cette version, copie propre du cabinet comprise. Un brouillon, ou un envoi hors de la période : pas d'avis.
2. Un seul avis par cabinet et par annulation, même avec dix lettres ou une remise rejouée. Il nomme les lettres de CE cabinet ; jamais un autre cabinet, ni le motif, ni l'auteur de l'annulation.
3. L'intention d'avis s'écrit dans la transaction de l'annulation : l'annulation réussit même si la messagerie est en panne.
4. Les annulations faites entre la mise en service de STORY-1358 et celle de cette story sont rattrapées une fois.
5. Textes : arbitrés, voir plus bas. Texte de travail d'origine, remplacé : « Du {date} au {date}, Prospera a indiqué par erreur que le modèle de lettre de mission {version} avait été relu par un professionnel. Ce n'était pas le cas. Vous avez envoyé {n} lettres pendant cette période : relisez-les. »

## À qui le demander
- Au juriste : faut-il prévenir les cabinets autrement que dans l'application, et les mots de l'avis.
- À l'expert-comptable : qui est « un professionnel » qui relit, et ce que sa relecture couvre.

## Dépend de
STORY-1358 (les deux instants `le` et `annuleeLe` gardés) ; un modèle de message dans l'application (notification, groupe D).

## Ce qui est écrit
- **L'intention** : la relecture annulée elle-même, écrite dans la transaction de l'annulation. Champ neuf `avisPreparesLe`, nul tant que l'avis n'est pas préparé. Aucun appel à une messagerie pendant l'annulation.
- **La préparation** (cabinet-service, `AvisDeRelecture`) : chaque minute, une minute au moins après l'annulation, une transaction marque `avisPreparesLe` et range un fait `missions.lettre.relecture-annulee@1` par cabinet. Deux instances ne préparent pas deux fois.
- **Le rattrapage** : une annulation d'avant la story n'a pas le champ ; elle suit le même chemin, une fois. Le fait est daté de l'avis, car notification abandonne un fait de plus de 30 jours.
- **L'avis** (notification-service) : modèle `missions-relecture-annulee`, cloche seule, en français et en anglais, aux administrateurs actifs du cabinet. Une remise rejouée ne sonne pas deux fois. Le lien ouvre le dossier si toutes les lettres portent sur un seul dossier ; sinon, pas de lien.
- **Les lettres** : 20 au plus sont nommées, par leur client ; les autres sont comptées.
- Aucune route ni aucun écran neufs.

## Ordre de fusion
1. Les deux manifestes, puis leur copie au catalogue (groupe B).
2. notification-service.
3. cabinet-service : les PR 21 à 35, puis 36 (AP-52), 37 (STORY-1358) et 38 (cette story). Un seul lot juge 36, 37 et 38, à la tête de `a-1480-cabinet`. La PR 37 seule a deux essais rouges, corrigés par 960844d dans la 38 : ne pas publier d'image entre les deux.

## Arbitré par Fable, 31/12/2026
Source : `_passation-groupe-A/arbitrage-31-12-g.md`, points 1 à 3. L'auteur de l'erreur est « Prospera », le nom que le cabinet a lu.

**Titre** : « Modèle de lettre de mission : une relecture annoncée à tort »

**Première partie**
- Sur plusieurs jours : « Du {date} au {date}, Prospera a indiqué par erreur que le modèle de lettre de mission {version} avait été relu par un professionnel. Ce n'était pas le cas. »
- Tout en un jour : « Le {date}, Prospera a indiqué par erreur que… », la suite sans changement.

**Seconde partie** ({n} est toujours le vrai total ; un client est nommé une fois)
- Une lettre : « Vous avez envoyé une lettre pendant cette période : relisez-la. Client concerné : {nom}. »
- Plusieurs lettres : « Vous avez envoyé {n} lettres pendant cette période : relisez-les. Clients concernés : {nom}, {nom} et {nom}. »
- Au-delà de la limite (20 lettres, 900 caractères de noms) : « Vous avez envoyé {n} lettres pendant cette période : relisez-les. Clients concernés, pour les {nommées} premières : {nom}, {nom}, {nom}. Les {reste} autres lettres ne sont pas nommées ici. »

**Accords ajoutés par A**, que l'arbitrage n'écrit pas :
- un seul client pour plusieurs lettres : « Client concerné : » ;
- une seule lettre nommée : « pour la première » ; une seule qui reste : « L'autre lettre n'est pas nommée ici. » ;
- un client inconnu au milieu des lettres : « pour les … premières » serait faux, ces mots sont ôtés ;
- aucun client connu : l'avis s'arrête à « relisez-les. ».

**Limite dite** : l'avis va aux administrateurs actifs du cabinet. L'expéditeur non administrateur ne reçoit rien.

**Retirés pour la V1**
- Le bouton « J'ai lu ». Il reviendra si le juriste demande une preuve que le cabinet a été informé.
- Le lien vers toutes les lettres.
- Le nombre de cabinets dans la fenêtre d'annulation de la console.

## À poser après, dans la console
Dans la fenêtre d'annulation d'une relecture (STORY-1358), **une fois 1480 en service, pas avant** :

> Les cabinets qui ont envoyé une lettre pendant que cette relecture était affichée en seront avertis dans leur application.
