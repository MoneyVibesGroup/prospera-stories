# STORY-1449 : dire ce qui reste ouvert avant d'archiver un dossier

Status: review (groupe A) — fiche écrite le 2026-12-29 **avant le code**, complétée le 2026-12-30 (contrat, droits, choix).

**Nature :** avertissement à l'écran, avec la lecture qui le nourrit. **Complexité :** moyenne.
**Dépôts :** `prospera-cabinet-service` (la lecture) et `prospera-frontend-expert-comptable` (la confirmation d'archivage).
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
2 factures à payer. Après l'archivage, la lettre ne pourra plus être signée ; seuls les paiements reçus par lien s'inscriront encore. »

(La fin disait « les paiements reçus s'inscriront toujours ». C'est faux depuis STORY-1448 : un paiement **saisi à la main** est refusé
sous un dossier archivé. Seul celui qui arrive par le lien de paiement s'inscrit encore.)

## Critères d'acceptation

- AC-1 : les trois listes, justes au singulier et au pluriel, et chacune absente quand elle est vide.
- AC-2 : archiver reste possible avec des éléments ouverts.
- AC-3 : lecture en panne : phrase dédiée, archivage encore possible.
- AC-4 : un membre sans droit sur les factures n'en voit ni le nombre ni l'existence, et l'écran dit que sa vue est partielle.
- AC-5 : captures à 1280 et 360, relues avant la fusion.

## Contrat

`GET /api/v1/cabinet/dossiers/:dossierId/reste-ouvert`, dans `prospera-cabinet-service`. Les trois objets y vivent déjà : aucun autre
service n'est appelé pour les compter. Module `missions`, droit `missions:mission:consulter`, dossier vérifié comme sur les autres routes.

```json
{
  "chronos": [{ "membreId": "…" }],
  "lettresNonSignees": 1,
  "facturesAPayer": 2,
  "nonVisibles": []
}
```

- `chronos` : un élément par chrono en marche, le plus ancien d'abord. L'écran met les noms ; le service ne rend que l'identifiant.
- `lettresNonSignees` : lettres dans l'état `ENVOYEE`, même si leur lien a expiré ou a été annulé.
- `facturesAPayer` : factures `EMISE` ou `PARTIELLEMENT_PAYEE`.
- `nonVisibles` : `["CHRONOS_DES_AUTRES"]` sans le droit `missions:temps:valider`. La personne ne reçoit alors que son propre chrono.
  La mention est là **qu'il en reste ou non** : la mettre seulement quand il en reste le trahirait.
- Une des trois lectures en panne fait échouer la réponse entière : jamais un zéro qui n'a pas été lu.

La route entre au manifeste du module `missions`, version 0.15.0.

## Ce que l'écran affiche

| Situation | Écran |
| --- | --- |
| Il reste quelque chose | La phrase ci-dessus, chaque partie absente quand elle est vide |
| Rien, et vue entière | Rien |
| Première lecture en cours | « Nous regardons ce qui reste ouvert sur ce dossier… » ; le bouton attend, 8 secondes au plus |
| Panne | Phrase dédiée, « Réessayer », archivage possible |
| Sans `missions:temps:valider` | La phrase, puis « Votre vue est partielle : vos droits ne montrent pas les chronos des autres… » |
| Sans `missions:mission:consulter` | « Votre vue est partielle : … ni les chronos, ni les lettres de mission, ni les factures… Il peut en rester. » |
| Module `missions` fermé | L'écran dit qu'il ne peut pas le savoir |

Un nom qui ne se lit pas devient « un ancien membre du cabinet » ou « une autre personne », jamais un identifiant.
Maquette : `prototypes/prospera-prototype.html`, un dossier ouvert, « Archiver » (neuf variantes, visibles avec les notes de conception).

## Choix faits au nom du PO, à confirmer

1. **Les factures suivent `missions:mission:consulter`.** Il n'existe pas de droit de lecture propre aux factures, et cette fiche n'en
   crée pas. AC-4 se lit donc ainsi : sans ce droit, ni nombre ni existence, pour les factures comme pour le reste.
2. **Les chronos des autres** demandent `missions:temps:valider`, comme la vue de l'équipe.
3. **Le bouton attend la première lecture**, bornée à 8 secondes : confirmer avant ferait manquer l'avertissement.
4. **Une lettre au lien expiré ou annulé compte** : elle est envoyée et pas signée.

## Question ouverte

Au juriste : une lettre de mission envoyée puis fermée avant signature laisse-t-elle une obligation au cabinet envers le client ?

Arbitré par Fable le 29/12/2026, par délégation de l'utilisateur.
