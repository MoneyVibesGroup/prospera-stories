# STORY-1451 : droits du service balance et du module conseil

Status: proposed — réservée par A le 2026-12-29, **rédigée par C**. Ce qui suit n’est que le relevé des routes.

**Dépôts :** `auth-service`, `prospera-frontend-expert-comptable`, puis `balance-service`.
**Ordre décidé par C :** auth sert les codes, puis les écrans les lisent, puis le service pose ses gardes.
**Origine :** FE-052, relevé du 29/12/2026.

---

## Relevé (lu à `balance-service` `origin/dev` 836a23c et sur `STORY-1439-balance`, rien d’exécuté)

Aucune route fiscale de `balance-service` ne vérifie un droit. Toutes demandent un rôle (`TENANT_ADMIN` ou `TENANT_USER`), l’accès au
module et la portée du dossier (organisation du jeton et portefeuille, `DossierScopeGuard`) : pas de fuite entre cabinets ni entre
portefeuilles trouvée à la lecture. `JwtStrategy` ne garde pas les droits du jeton, et le service ne lit pas `/moi/droits`.

Toutes les routes sont sous `/api/v1/dossiers/{dossierId}/fiscal`.

| Contrôleur | Lectures | Écritures |
|---|---|---|
| `fiscal` | `GET resultat-fiscal`, `resultat-fiscal/export`, `retraitements`, `deficits` | `POST` et `DELETE retraitements`, `POST` et `DELETE deficits`, `PUT` et `DELETE deficits/bornage` |
| `liquidation` | `GET liquidation`, `acomptes`, `credits` | `POST` et `DELETE acomptes`, `POST` et `DELETE credits` |
| `taxes` | `GET taxes` | `POST taxes`, `POST taxes/autres`, `DELETE taxes/{id}` |
| `tva` | `GET tva` | `POST` et `DELETE tva/credit-anterieur` |
| `tpu` | `GET tpu`, `tpu/nature-proposee`, `tpu/parametrage`, `tpu/versements` | `PUT tpu/parametrage`, `POST` et `DELETE tpu/versements` |
| `actes-fiscaux` | `GET actes` | `POST actes` |
| `provisions` | | `POST provisions/appliquer` (simulation comprise) |
| `regime-derogatoire`, `moteur-fiscal` | `GET regime-derogatoire`, `GET moteur` | |
| `scenarios` (module `conseil`) | `GET scenarios`, `scenarios/{id}` | `POST scenarios`, `PATCH` et `DELETE scenarios/{id}`, `POST scenarios/{id}/simuler` |
| `justification` (module `conseil`) | `GET scenarios/{id}/comparatif`, `dossier-justification` (JSON et PDF) | |

## Appels d’un service à l’autre

Tous portent le jeton de la personne : une garde neuve s’appliquerait donc aussi à elle à travers ces services.

- `bilan-service`, au figement de la liasse : `resultat-fiscal` et `liquidation`.
- `prospera-fiscal-service` : `tva`, `acomptes`, `tpu` et `resultat-fiscal`.

Les jetons de service, sans personne, n’ouvrent aucune route fiscale : seules les routes d’instance les admettent.

## Ce que l’écran FE-052 a besoin de savoir

`GET /moi/droits` ne rend que les droits de la personne : un code absent peut être inconnu d’auth, ou refusé. Le catalogue
(`organizations/me/tenant-roles/permissions`) est réservé à l’administrateur. L’écran tient donc `conseil:scenario:simuler` pour refusé
seulement si la personne a un autre droit `conseil:*`. Il faut que les trois codes de `conseil` arrivent ensemble, et que la personne
qui ne simule pas garde `conseil:scenario:consulter`.
