# STORY-1449 : dire ce qui reste ouvert avant d'archiver un dossier

Status: ready-for-dev (groupe A) — fiche écrite le 2026-12-29 **avant le code**.

**Nature :** avertissement à l'écran, avec la lecture qui le nourrit. **Complexité :** moyenne.
**Dépôts :** `prospera-cabinet-service` (la lecture) et `prospera-frontend` (la confirmation d'archivage).
**Ancrage :** STORY-1448, arbitrage du 29/12, point 4. **Relecture :** C. **À livrer avant le premier client**, après STORY-1448.

---

## Pourquoi

Avec STORY-1448, archiver un dossier ferme le lien de signature envoyé au client. Le cabinet doit le savoir avant, pas après.
De même s'il reste un chrono en marche ou une facture à payer.

## La règle

1. Avant de confirmer l'archivage, l'écran dit ce qui reste sur ce dossier : chronos en marche (avec le nom des personnes), lettres de
   mission envoyées et pas encore signées, factures à payer.
2. C'est un avertissement, jamais un blocage : la personne peut archiver quand même.
3. S'il ne reste rien, rien de plus ne s'affiche. Si la lecture échoue, l'écran le dit et ne laisse pas croire qu'il ne reste rien.
4. La lecture suit les droits de la personne : ce qu'elle ne peut pas voir n'est ni compté en silence, ni nommé.

Texte de travail : « Il reste sur ce dossier : 1 chrono en marche (Afi Mensah), 1 lettre de mission envoyée et pas encore signée,
2 factures à payer. Après l'archivage, la lettre ne pourra plus être signée ; les paiements reçus s'inscriront toujours. »

## Critères d'acceptation

- AC-1 : les trois listes, justes au singulier et au pluriel, et chacune absente quand elle est vide.
- AC-2 : archiver reste possible avec des éléments ouverts.
- AC-3 : lecture en panne : phrase dédiée, archivage encore possible.
- AC-4 : un membre sans droit sur les factures n'en voit ni le nombre ni l'existence, et l'écran dit que sa vue est partielle.
- AC-5 : captures à 1280 et 360, relues avant la fusion.

## Question ouverte

Au juriste : une lettre de mission envoyée puis fermée avant signature laisse-t-elle une obligation au cabinet envers le client ?

Arbitré par Fable le 29/12/2026, par délégation de l'utilisateur.
