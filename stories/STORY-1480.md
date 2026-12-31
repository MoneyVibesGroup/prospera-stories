# STORY-1480 : prévenir les cabinets qui ont envoyé une lettre pendant qu'une relecture était annoncée à tort

**Statut :** à écrire, juste après STORY-1358. **V1**, avant le lancement.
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
