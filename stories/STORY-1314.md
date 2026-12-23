# STORY-1314 : le complément du service d'IA pour la file d'arbitrage

Status: in-progress (2026-12-23) — lot 10, groupe B. Contrat annoncé avant le code (journal de B, « ⚠ Contrats »).

**Points :** 3 · **Dépôts :** `prospera-plateforme` (`contrats-ia-v18`), `prospera-ia-service` (branche `MNV-ia-v18`, empilée sur #42), `platform-catalog-service`
**Source :** demandes de D des 2026-12-17 et 2026-12-23 (STORY-1282, STORY-1207) ; `coordination/arbitrages-po-groupe-B-2026-12-23.md`, point 12.
**Dépend de :** ia #42 (portée de celui qui demande), STORY-1248 (pack et catalogue), STORY-1271 (lecture d'image).

## Pourquoi

STORY-1282 (D) met en file les actions qu'une règle ou un mandat n'a pas le droit de faire seul. Chaque élément attend une
décision humaine, et cette décision passe par une proposition d'`ia` (AD-41). Trois choses manquaient : la capacité qui porte
la proposition, un fait quand `ia` refuse une décision (l'élément restait bloqué jusqu'à son expiration), et l'expiration de
l'élément sur sa proposition. S'y ajoutent des défauts trouvés à la relecture du service.

## Ce qui doit être vrai à la fin

1. **AC-1** — `cabinet/arbitrage@1` rend une proposition de portée `DOSSIER` à partir de l'élément ; seule l'entrée interne du
   port la demande ; la route HTTP la refuse à tout membre, `TENANT_ADMIN` compris.
2. **AC-2** — Ses dix motifs de décision sont fermés ; aucun nom de personne n'est au contrat.
3. **AC-3** — Une décision refusée publie `ia.proposition.decision.refusee@1`, écrit dans la transaction de l'entrée du
   registre. La même décision relivrée ne refait ni entrée ni fait.
4. **AC-4** — L'entrée interne accepte une expiration, future et à 30 jours au plus ; hors borne, la demande est refusée.
5. **AC-5** — `LOT_HORS_BORNES` (`422`) et `DROITS_INDISPONIBLES` (`503`, demande de STORY-1281) sont dans la table des codes ; `PERSONNE_NON_ASSOCIEE` (`422`) aussi,
   et le schéma de `automatisations.mandat.suspendu@1` est au contrat (STORY-1281 ; le code qui l'écrit est à D).
6. **AC-6** — L'image et le texte d'une pièce lue ne sont gardés nulle part : le contexte brut n'en a que l'empreinte et la taille.
7. **AC-7** — Le délai du port suit celui du modèle de vision pour une lecture d'image, sans relever celui des autres capacités.
8. **AC-8** — Une affectation reçue sans responsable ni contributeurs se complète à version égale ; elle ne se vide jamais ainsi.
9. **AC-9** — Quand une rédaction revient au gabarit avec `REPONSE_INVALIDE`, le journal du service dit la cause, sans aucun texte
   du client ni du modèle.

## Contrat annoncé avant le code

### La capacité `cabinet/arbitrage@1`

Module `automatisations`, forme `SYNC`, portée `DOSSIER`, droit `automatisations:mandat:consulter`, famille `automatisation`,
origine `REGLE`, niveau `RECOMMANDATION`, effet `JURIDIQUE_OU_FINANCIER` (seul un humain décide). `objetRef.type` : `regle` ou
`execution`. `donnees`, recopiées dans `contenu` après contrôle :

| Champ | Forme | Présence |
| --- | --- | --- |
| `origine` | `REGLE` ou `EXECUTION` | obligatoire |
| `typeAction` | code du catalogue des types d'action (`comptabilite/lettrer`) | obligatoire |
| `montantPlafond` | entier positif ou nul, en francs CFA | obligatoire |
| `motif` | code fermé de mise en file, en majuscules | obligatoire |
| `echeance` | date et heure ISO 8601 en UTC | avec l'origine `REGLE` seulement, facultatif |
| `expireLe` | date et heure ISO 8601 en UTC | obligatoire |
| `source` | `{ type: REGLE, id, nom, modifieLe }` ou `{ type: EXECUTION, id, mandatId? }` ; `type` égal à `origine` | facultatif |

Le dossier est celui de la proposition (`dossierId`), dit à part à l'entrée interne. Une donnée hors de cette forme rend
`RIEN_A_PROPOSER` avec le nom du champ, jamais sa valeur.

Motifs d'une décision : `DEJA_FAIT`, `PAS_MAINTENANT`, `HORS_SUJET`, `MONTANT_A_REVOIR`, `REGLE_A_CORRIGER`, `AUTRE`,
`LOT_VERIFIE`, `FIN_DE_PERIODE`, `RATTRAPAGE`, `NON_PRECISE`. `ia` ne vérifie pas quel motif va avec quel sens : c'est la
route de décision d'`automatisations` qui le tient.

### L'entrée interne du port

`DemandesInternes.demander(organisationId, dossierId, demande, options?)`, avec `options.expireLe` facultatif : une date
ISO 8601, future, à 30 jours au plus de la demande. Hors borne ou illisible : `400 DEMANDE_INVALIDE`. Absent : le réglage du
service (`IA_PROPOSITION_EXPIRATION_JOURS`). Le rejeu d'une clé rend la proposition gardée, avec **sa** première expiration.

### Le fait `ia.proposition.decision.refusee@1`

`eventId`, `schemaVersion`, `organisationId`, `propositionId`, `module`, `cleIdempotence`, `statutDemande`, `code`, `refuseLe`.
`code` : `INTROUVABLE`, `TRANSITION_REFUSEE`, `DECISION_TARDIVE`, `DECIDEUR_NON_PERMIS`, `MOTIF_HORS_LISTE`. Topic
`ia.proposition.decision.refusee`, clé de partition `organisationId`.

## Décisions

- **D-1314-1 — Un refus est définitif pour sa clé.** Une décision relivrée après son refus ne se rejuge pas, même si l'état a
  changé : celui qui décide a déjà lu le refus et repart avec une clé neuve. L'unicité `(organisation, proposition, clé)` est
  tenue par la base, dans le registre.
- **D-1314-2 — Un fait par refus, pour tout module.** Le fait porte le `module` de la décision. `comptabilite` peut le lire
  aussi, sans y être obligé.
- **D-1314-3 — Un fait `decidee@1` illisible n'a pas de refus.** Ses champs ne sont pas fiables : il est journalisé, comme avant.
- **D-1314-4 — Trente jours, dans la liste des capacités internes.** La borne va avec la capacité, pas avec le réglage du
  service : une instance réglée à dix jours doit pouvoir lier un élément qui en vit trente.
- **D-1314-5 — La confiance vaut 1 et ne se montre pas.** Le contrat de proposition l'exige ; une recopie contrôlée n'a rien
  d'incertain.
- **D-1314-6 — `EN_SERVICE` dès le pack 2026.11.** La clause C11 est au manifeste, et la règle n'appelle aucun modèle.
- **D-1314-7 — Le texte de l'OCR suit l'image.** STORY-1271 (point 9) promet que ni l'un ni l'autre n'est gardé.
- **D-1314-8 — L'entrée interne vient du code de D.** Deux commits de STORY-1282, propres au module `ia`, sont repris tels
  quels ici après relecture ; D les retire de sa branche en se rebasant.
- **D-1314-9 — La cause va au registre et au journal, pas au contrat.** `REPONSE_INVALIDE` reste le seul motif rendu
  (D-1272-14). `RESULTAT_PASSERELLE.details.cause` et le journal disent `REPONSE_ILLISIBLE`, `JETON_INCONNU`,
  `TEXTE_TROP_LONG`, `REFUSEE_PAR_LE_GABARIT` ou `CONTROLE_EN_ECHEC`, avec l'identifiant de l'envoi.
- **D-1314-10 — Le délai de vision est dit par l'exploitant, 280 s au plus.** Un `delaiMs` écrit pour un modèle de vision peut
  dépasser le délai du port, qui attend alors cette lecture (2 s de marge) et elle seule ; la portée garde le délai du port.

## Hors périmètre

La route de décision et ses bornes, la file, l'effet au `statut.change` (STORY-1282, D). Ouvrir `piece/lecture@1` (lot 11).
