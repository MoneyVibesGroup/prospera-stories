# STORY-1313 : la zone d'implantation d'un dossier en zone franche

Status: in-progress (2026-12-23) — hors du plan du lot 10. Contrat annoncé avant le code (journal de B, « ⚠ Contrats »).

**Points :** 3 · **Dépôt :** `prospera-dossier-service` (branche `MNV-zone`)
**Source :** demande de A du 2026-12-23 (FE-118, FE-102), acceptée par B et C.
**Dépend de :** STORY-496 (axe dérogatoire et agrément), STORY-1284 (paquets de la zone franche, C).

## Pourquoi

La loi n° 2011-018 (art. 21 et 22) fait dépendre la durée de l'exonération de la zone d'implantation : 5 ans en zone I,
10 ans en zones II et III, 15 ans en zones IV et V. La zone n'est enregistrée nulle part. `balance-service` retient donc la
zone I et avertit (décision de l'utilisateur du 16/12). L'impôt affiché n'est trop élevé qu'en zones II à V, à partir de la
6e année d'agrément.

## Ce qui doit être vrai à la fin

1. **AC-1** — Une décision d'axes porte, si on la donne, la zone d'implantation, à côté de la date et du numéro d'agrément.
2. **AC-2** — La zone n'est admise qu'avec un régime dérogatoire, et seulement si le paquet du pays publie ce code pour ce
   régime. Aucune liste de zones n'est écrite dans la règle.
3. **AC-3** — La zone est datée par `effetADater`. Le journal du dossier garde l'ancienne et la nouvelle.
4. **AC-4** — Changer la zone seule est un changement : motif exigé, décision écrite, événement publié.
5. **AC-5** — Taire une zone en vigueur est refusé, et le refus dit laquelle. Elle se retire en envoyant `null`, avec un motif.
   Revenir à `AUCUN` la fait tomber avec l'agrément.
6. **AC-6** — « Non renseignée » (champ absent) ne se confond jamais avec « zone I » (`"I"`).
7. **AC-7** — Les décisions d'avant se lisent sans zone et ne changent pas ; reposter la même reste sans effet.
8. **AC-8** — Les zones viennent des paquets de `balance-service`, et un test les confronte à la source.

## Décisions

- **D-1313-1 — Deux refus en 422, un en 400.** `ZONE_IMPLANTATION_SANS_REGIME` et `ZONE_IMPLANTATION_INCONNUE` jugent la
  valeur : 422, comme convenu avec A. `ZONE_IMPLANTATION_REQUISE` est le jumeau de `REGIME_DEROGATOIRE_REQUIS` (D-496-1) :
  400, comme lui.
- **D-1313-2 — `null` retire la zone.** C'est le seul champ de ce corps où `null` a un sens. Il dit un retrait voulu ; l'absence
  du champ dit un oubli ou un client ancien, et elle est refusée si une zone est en vigueur.
- **D-1313-3 — Le retour à `AUCUN` n'exige pas `null`.** Le régime se retire déjà en le disant, avec un motif, et la zone n'a
  pas de sens sans lui.
- **D-1313-4 — Les zones viennent du paquet qui sert le régime.** C'est celui de la loi de finances la plus récente, que
  `paquetDerogatoire` retient déjà pour accepter le régime. Le miroir recopie `code` et `region`, lus par le renvoi
  `is.zonesImplantation` du paquet. `GET /pays` les publie : l'écran ne propose que ce que la décision accepte.
- **D-1313-5 — Événement en version 1.** Le champ est un ajout facultatif, comme l'agrément l'a été (STORY-496).

## Ordre des livraisons

`balance-service` ignore un champ qu'il ne connaît pas, et une décision déjà projetée ne se rejoue pas. C lit donc le champ
avant que A n'ouvre la saisie. La PR de B peut être fusionnée avant ou après celle de C : sans écran, personne ne saisit de zone.

## Au PO

- **D-1313-6 — Une entreprise qui change de zone pendant l'exonération.** Par défaut, la nouvelle zone vaut à partir de
  l'exercice de sa date d'effet, avec un motif, sans autre contrôle. La durée d'exonération peut donc s'allonger après un
  déménagement. À confirmer avec un fiscaliste.
