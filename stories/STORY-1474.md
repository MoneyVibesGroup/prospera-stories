# STORY-1474 : Imprimer et exporter le grand livre, le compte d'un tiers et la balance âgée

Status: proposed — demandée le 30/12/2026 par A en écrivant les écrans du grand livre ; prise par C. **Entre dans la V1.**

**Dépôts :** comptabilité (C écrit, contrat envoyé à A avant le code), prospera-frontend (A, le bouton « Exporter »).

## Le problème
Le grand livre, le compte d'un tiers et la balance âgée se lisent par page, mais aucune route ne les produit en fichier. Un cabinet doit pouvoir les imprimer et les remettre au client. Existent déjà : le compte rendu mensuel en PDF et l'export des écritures en CSV ou XLSX (STORY-1158).

## Ce qui doit être vrai à la fin
| # | Critère |
|:--:|---|
| AC-1 | Les trois documents se produisent en PDF et en XLSX, avec les mêmes filtres que la lecture (période, catégorie, date d'arrêté) |
| AC-2 | Le fichier dit le dossier, l'exercice, la période, la date de production, et si les soldes d'ouverture sont provisoires |
| AC-3 | Le fichier contient tout ce que le filtre retient, jamais une seule page ; trop grand : refus clair, qui dit comment réduire |
| AC-4 | Les totaux du fichier sont ceux de l'écran, au franc près |
| AC-5 | Mêmes droits que la lecture ; dossier archivé ou exercice clos : le fichier se produit |
| AC-6 | Dans l'XLSX, un texte venu d'une saisie ne s'exécute jamais comme une formule |
| AC-7 | Le bouton « Exporter » n'apparaît que quand le service est livré ; pendant la production, l'écran le dit |

## Liens
La story des écrans du grand livre (30/12/2026), STORY-1158, STORY-1439.
