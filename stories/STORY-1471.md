# STORY-1471 : La console sait jusqu'à quand un client refuse un changement de version

Status: proposed — demandée par A le 30/12/2026 en écrivant AP-64 ; contrat proposé par B le même jour. **Entre dans la V1**, avant le premier changement de version chez un client (pas avant la première installation).

**Dépôts, dans l'ordre :** `prospera-plateforme` (contrat), `centrale-service` EN SERVICE, puis `agent-instance` (B) ; ensuite `bff-admin` et `frontend-admin-panel` (A).
**Après :** 1374, 1403 et 1466 fusionnées. B l'écrit avec 1460 et 1467, mêmes dépôts.

## Le problème, lu dans l'agent 8d4b745
L'espace réel refuse un changement de version moins de sept jours après le précédent (`PROMOTION_TROP_PROCHE`). L'agent connaît la date exacte (`retourArriereJusquau`) mais ne l'envoie pas : `rapportDeMiseAJour` n'envoie que `enService`, `plan` et `retour`. La console peut donc fixer une plage que l'agent refusera, et le client est prévenu pour rien.

## Le contrat
Champ `refusJusquau`, le même dans `miseAJour` du contact et dans `GET /api/centrale/v1/instances/{instanceId}/mise-a-jour` :

| Valeur | Sens |
|---|---|
| une date | l'espace réel refuse un changement jusque-là |
| `null` | l'agent dit qu'il ne refuse rien |
| champ ABSENT | on ne sait pas : agent d'avant, ou aucun contact encore |

⛔ Absent n'est pas `null` : « inconnu » lu comme « rien ne s'y oppose » ferait fixer la plage que l'agent refusera.

## Ce qui doit être vrai à la fin
| # | Critère |
|:--:|---|
| AC-1 | L'agent envoie la date à chaque contact ; après un retour arrière elle vaut `null`. La centrale la garde et la rend, avec l'heure du contact dont elle vient |
| AC-2 | La centrale est servie AVANT l'agent : une centrale d'avant refuse tout le contact qui porte un champ inconnu. Essai des deux sens (agent neuf et centrale neuve ; agent ancien et centrale neuve) |
| AC-3 | La console distingue les trois valeurs. Absent : elle garde la phrase générale d'AP-64 |
| AC-4 | L'agent compare l'heure du moment, pas le début de la plage. La console ne refuse donc que si la FIN de la plage est avant ou égale à la date. Si la plage commence avant et finit après, elle dit l'heure réelle à partir de laquelle le changement pourra commencer |
| AC-5 | Un correctif n'attend pas : même version x.y.z, niveau de correctif plus haut que celui en service (`estCorrectif`). Toute autre version attend |
| AC-6 | L'écran dit de quand date l'information (dernier contact) |
| AC-7 | Le BFF et la console jugent avec la même règle ; le refus de l'agent reste la vraie garde |
| AC-8 | Maquette dans le prototype cumulatif, images vues à 1280 et 360 |

## Liens
AP-64, STORY-1433, 1460, 1466, 1467.
