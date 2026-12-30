# STORY-1473 : Consulter le grand livre, les comptes de tiers et la balance âgée

Status: proposed — trouvée le 30/12/2026 par A en écrivant les écrans de 1439. **Entre dans la V1, avant le test de l'expert-comptable.**

**Dépôt :** prospera-frontend (A). Les services existent déjà (comptabilité). C relit l'usage du contrat.

## Le problème, lu le 30/12/2026
Un cabinet saisit, valide et clôture dans Prospera, mais ne peut pas relire ses comptes : aucune page ne montre le grand livre, le détail d'un compte, le compte d'un client ou d'un fournisseur, ni la balance âgée. La maquette (FE-073) les avait écartés parce que le service de comptabilité n'existait pas encore. Il existe, et aucune story n'a repris les écrans.

## Le contrat déjà servi (types de comptabilité, tête 26899225)
Sous `/dossiers/{dossierId}/exercices/{exerciceId}` :
- `grand-livre` : la liste des comptes et leurs totaux ; `grand-livre/comptes/{compte}` : les mouvements d'un compte
- `tiers/{tiersId}/grand-livre` : le compte d'un tiers ; `tiers/balance-agee` : ce qui est dû, par ancienneté
- `soldesDOuverture` : dit si l'ouverture est définitive, provisoire ou illisible (1439)

## Ce qui doit être vrai à la fin
| # | Critère |
|:--:|---|
| AC-1 | Depuis le dossier, la personne ouvre le grand livre de l'exercice de travail, filtre par compte et par période, et voit les totaux au débit, au crédit et le solde |
| AC-2 | Elle ouvre un compte : solde d'ouverture de la période, mouvements datés, solde progressif, et de chaque ligne elle ouvre l'écriture et sa pièce |
| AC-3 | Elle ouvre le compte d'un client ou d'un fournisseur, avec les lignes lettrées et non lettrées |
| AC-4 | La balance âgée montre qui doit quoi et depuis quand ; un tiers ouvre son compte. Chargement visible (2,8 s mesurées pour 10 000 écritures) |
| AC-5 | L'exercice est toujours dit ; des soldes d'ouverture provisoires ou illisibles sont dits avec les mots de 1439. Un exercice tenu aux cahiers dit pourquoi il n'y a pas de grand livre |
| AC-6 | Seules les écritures validées comptent, et l'écran le dit. Aucun total n'est calculé par l'écran quand le service le rend ; une page partielle ne se présente jamais comme un total |
| AC-7 | Sans le droit de consulter : refus clair. Dossier archivé ou exercice clos : tout se lit |
| AC-8 | Lisible à 1280 et à 360, montants en « F CFA », sans débordement |

## À arbitrer
- Où placer l'entrée, et les noms (« Grand livre », « Comptes clients et fournisseurs », « Balance âgée »).
- Imprimer ou exporter : dans cette story ou dans une suivante. À dire : ce que le service sait déjà produire.

## Liens
STORY-1439 (exercice de travail, soldes provisoires), FE-073, STORY-1300 (recouvrement).
