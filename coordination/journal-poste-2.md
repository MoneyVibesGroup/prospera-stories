# Journal du poste 2

> Écrit par le poste 2 seulement. Règle : `REGLES-DES-GROUPES.md` §1.11 (décision de l'utilisateur du 2026-12-16).
> Le poste 2 code sans Docker des stories de C et de B prises en fin de liste, les rend en `code` (PR non fusionnée) ;
> le groupe titulaire les intègre sur le poste 1.

## État

| # | Story | Groupe | Dépôt | État | PR |
|:-:|---|:-:|---|---|---|
| 1 | STORY-1169 déclaration CNSS mensuelle (DRC) | C | `prospera-paie-service` | **code** (16/12) : à intégrer par le poste 1 | paie #6 |
| 2 | STORY-1278 rôle métier dans la réponse des membres | B | `prospera-auth-service` | **code** (16/12) : à intégrer par le poste 1 | auth #77 |
| 3 | STORY-1240 sept missions clés en main et compteur | C | `prospera-cabinet-service` | **code** (16/12) : à intégrer par le poste 1 | cabinet #15 |
| 4 | STORY-1241 dossier pour la banque signé par le cabinet | C | `bilan-service` (module `financement`, hors des branches ouvertes de 1234 et de A) | **code** (16/12) : à intégrer par le poste 1 | bilan #226 |
| 5 | STORY-1249 ancrage légal | B | `prospera-ia-service` | **code** (16/12) : à intégrer par le poste 1 (après 1248) | ia #5 (rebasée sur dev le 17/12, tête e8c2315) |
| 6 | STORY-1243 statut du paquet fiscal et texte de la garantie (lot 2) | C | `prospera-fiscal-service` (module `paquets`) | **code** (16/12) : à intégrer par le poste 1 | fiscal #110 |
| 7 | STORY-1284 un paquet fiscal Togo par loi de finances (lot 2) | C | `prospera-fiscal-service` (module `paquets`, après 1243) | **code** (16/12) : à intégrer par le poste 1 (après #110) | fiscal #111 |
| 8 | STORY-1239 NAEMA facultatif, indicateurs gardés (lot 2) | C | `balance-service`, `bilan-service` (hors modules de 1234 et de A) | **code** (16/12) : à intégrer par le poste 1 | balance #215, bilan #227 |
| 9 | STORY-1276 aide au contrôle fiscal (lot 2) | B | `prospera-ia-service` (sur 1249, après 1248) | **code** (17/12) : à intégrer par le poste 1 (après 1248 et #5) | ia #10 |
| 10 | STORY-1277 optimisation fiscale légale (lot 2) | B | `prospera-ia-service` (sur 1249, après 1248) | **code** (17/12) : à intégrer par le poste 1 (après 1248, #5 et #10) | ia #11 |

Une story « prévue » n'est **pas** réservée : seule la ligne « en cours » d'un journal de groupe et l'entrée du tracker
la réservent. Si le poste 1 en a besoin avant, il la prend et l'écrit ici.

## Demandes reçues du poste 1

(aucune)

## Pièges du poste 2

- Le checkout `prospera-frontend-expert-comptable` du poste 2 porte 21 fichiers modifiés du 27/11 et 118 commits de
  retard : ne jamais y travailler, partir d'un worktree sur `origin/dev`.
