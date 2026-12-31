# STORY-1480 : prévenir les cabinets qui ont envoyé une lettre pendant qu'une relecture était annoncée à tort

**Statut :** écrite le 31/12/2026, à prouver (types, suites entières, MongoDB et Kafka réels). **V1**, avant le lancement.
**Branches :** cabinet-service `a-1480-cabinet` (sur `a-1358-cabinet`), notification-service `MNV-1480-avis-relecture`, manifestes `STORY-1480-manifeste-missions` (missions 0.16.0) et `STORY-1480-fiche-et-manifeste` (notification 1.6.0).
**Arbitrage :** Fable, 31/12/2026, par délégation de l'utilisateur (`_passation-groupe-A/arbitrage-31-12-d.md`, point 1358 a). Story à part : avis de B, pour ne pas retarder le retrait de la phrase fausse.

## Pourquoi
STORY-1358 permet d'annuler la relecture d'une version du modèle de lettre de mission. Un cabinet qui a envoyé une lettre pendant que son écran disait « relu par un professionnel » à tort n'en apprend rien aujourd'hui. La lettre reçue par le client, elle, n'a jamais porté cette mention.

## Ce qui est voulu
1. L'avis va aux seuls cabinets dont une lettre a été ENVOYÉE entre `le` et `annuleeLe` et dont le texte vient de cette version, copie propre du cabinet comprise. Un brouillon, ou un envoi hors de la période : pas d'avis.
2. Un seul avis par cabinet et par annulation, même avec dix lettres ou une remise rejouée. Il nomme les lettres de CE cabinet ; jamais un autre cabinet, ni le motif, ni l'auteur de l'annulation.
3. L'intention d'avis s'écrit dans la transaction de l'annulation : l'annulation réussit même si la messagerie est en panne.
4. Les annulations faites entre la mise en service de STORY-1358 et celle de cette story sont rattrapées une fois.
5. Textes : à faire écrire par Fable. Texte de travail : « Du {date} au {date}, Prospera a indiqué par erreur que le modèle de lettre de mission {version} avait été relu par un professionnel. Ce n'était pas le cas. Vous avez envoyé {n} lettres pendant cette période : relisez-les. »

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
3. cabinet-service : STORY-1358 (PR 37), puis cette story. Le commit 960844d corrige l'inventaire des routes de la console, rouge depuis STORY-1358 : il peut être repris sur la PR 37.

## À arbitrer
- Le texte et le titre de l'avis : le texte de travail est posé.
- « Prospera » ou « Money Vibes » comme auteur de l'erreur.
- L'arbitrage du 31/12 parlait aussi d'un bouton « J'ai lu » avec nom et date, d'un lien vers toutes les lettres et du nombre de cabinets dans la fenêtre d'annulation de la console. La fiche ne les reprend pas : ils ne sont pas faits.
