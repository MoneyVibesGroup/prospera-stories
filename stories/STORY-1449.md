# STORY-1449 : dire ce qui reste ouvert avant d'archiver un dossier

Status: review (groupe A) — fiche écrite le 2026-12-29 **avant le code**, complétée le 2026-12-30 (contrat, droits, choix).

**Nature :** avertissement à l'écran, avec la lecture qui le nourrit. **Complexité :** moyenne.
**Dépôts :** `prospera-cabinet-service` (la lecture) et `prospera-frontend-expert-comptable` (la confirmation d'archivage).
**Ancrage :** STORY-1448, arbitrage du 29/12, point 4. **Relecture :** C. **À livrer avant le premier client**, après STORY-1448.

---

## Pourquoi

Avec STORY-1448, archiver un dossier ferme le lien de signature envoyé au client. Le cabinet doit le savoir avant, pas après.
De même s'il reste un chrono en marche ou une facture non réglée.

## La règle

1. Avant de confirmer l'archivage, l'écran dit ce qui reste sur ce dossier : chronos en marche (avec le nom des personnes), lettres de
   mission envoyées et non signées, factures non réglées.
2. C'est un avertissement, jamais un blocage : la personne peut archiver quand même.
3. S'il ne reste rien, rien de plus ne s'affiche. Si la lecture échoue, l'écran le dit et ne laisse pas croire qu'il ne reste rien.
4. La lecture suit les droits de la personne : ce qu'elle ne peut pas voir n'est ni compté en silence, ni nommé.

Texte arbitré le 30/12, sur deux lignes à l'écran :

> Il reste sur ce dossier : 1 chrono en marche (Afi Mensah), 1 lettre de mission envoyée et non signée, 2 factures non réglées.
>
> Après l'archivage : le chrono pourra être arrêté, mais plus relancé ; la lettre ne pourra plus être signée ; vous ne pourrez plus
> saisir de paiement sur ces factures ; seul un paiement fait par le lien de paiement envoyé au client s'inscrira. Vous pourrez rouvrir
> le dossier pour les saisir.

| Morceau, absent quand sa liste est vide | Singulier | Pluriel |
| --- | --- | --- |
| Liste, chrono | 1 chrono en marche | 2 chronos en marche |
| Liste, lettre | 1 lettre de mission envoyée et non signée | 2 lettres de mission envoyées et non signées |
| Liste, facture | 1 facture non réglée | 2 factures non réglées |
| Suite, chrono | le chrono pourra être arrêté, mais plus relancé | les chronos pourront être arrêtés, mais plus relancés |
| Suite, lettre | la lettre ne pourra plus être signée | les lettres ne pourront plus être signées |
| Suite, facture | vous ne pourrez plus saisir de paiement sur cette facture ; … | … sur ces factures ; … |

« Facture à payer » se lisait, pour un comptable, comme une facture due à un fournisseur. La dernière phrase ne vient qu'avec une
facture : la personne qui archive peut aussi réactiver le dossier.

Prouvé dans le service par `ecritures-sous-dossier.spec.ts` (STORY-1448), sous un dossier archivé : arrêter un chrono passe, en démarrer
un est refusé, saisir un paiement est refusé, un paiement reçu par le lien s'inscrit.

## Critères d'acceptation

- AC-1 : les trois listes, justes au singulier et au pluriel, et chacune absente quand elle est vide.
- AC-2 : archiver reste possible avec des éléments ouverts.
- AC-3 : lecture en panne : phrase dédiée, archivage encore possible.
- AC-4 : un membre sans droit sur les factures n'en voit ni le nombre ni l'existence, et l'écran dit ce qu'il ne voit pas.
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
| Première lecture en cours | « Lecture de ce qui reste ouvert sur ce dossier… » ; le bouton attend, 8 secondes au plus |
| Panne, ou 8 secondes passées | « Prospera n'a pas pu lire ce qui reste ouvert sur ce dossier. Il reste peut-être un chrono en marche, une lettre de mission non signée ou une facture non réglée. Réessayez, ou archivez quand même. » et « Réessayer » |
| Sans `missions:temps:valider` | La phrase, puis « Vous ne voyez que votre propre chrono. D'autres personnes du cabinet ont peut-être un chrono en marche sur ce dossier. » |
| Sans `missions:mission:consulter` | « Vous ne voyez ni les chronos, ni les lettres de mission, ni les factures de ce dossier. Il en reste peut-être. » |
| Module `missions` fermé, mais le cabinet l'a eu, ou état publié pas lu | « Votre cabinet n'a pas le module des missions. Prospera ne peut pas dire s'il reste un chrono, une lettre de mission ou une facture sur ce dossier. » |
| Le cabinet n'a jamais eu le module `missions` | Rien : il ne peut rien y rester (relecture de C, 30/12) |

Le service refuse les deux cas du module par le même 403 `MISSIONS_NOT_ENTITLED`. L'écran les sépare par l'état publié : `NON_INSTALLE`, ou
absent de la lecture, veut dire jamais eu ; `DESINSTALLE`, `SUSPENDU`, `ESSAI_TERMINE` et `EN_INSTALLATION` gardent la phrase.

Un nom qui ne se lit pas devient « un ancien membre du cabinet » ou « une autre personne », jamais un identifiant.
Maquette : `prototypes/prospera-prototype.html`, un dossier ouvert, « Archiver » (dix variantes, visibles avec les notes de conception).

## Choix gardés par l'arbitrage du 30/12

1. **Les factures suivent `missions:mission:consulter`.** Il n'existe pas de droit de lecture propre aux factures, et cette fiche n'en
   crée pas. AC-4 se lit donc ainsi : sans ce droit, ni nombre ni existence, pour les factures comme pour le reste.
2. **Les chronos des autres** demandent `missions:temps:valider`, comme la vue de l'équipe.
3. **Le bouton attend la première lecture**, bornée à 8 secondes : confirmer avant ferait manquer l'avertissement.
4. **Une lettre au lien expiré ou annulé compte** : elle est envoyée et non signée.

## Question ouverte

Au juriste : une lettre de mission envoyée puis fermée avant signature laisse-t-elle une obligation au cabinet envers le client ?

Arbitré par Fable le 29/12/2026, textes relus le 30/12/2026, par délégation de l'utilisateur.
