# STORY-1473 : Consulter le grand livre, les comptes de tiers et la balance âgée

Status: in-progress — écrans et maquette écrits le 31/12/2026 (front #248, brouillon), essais d’écran, images et parcours à jouer. Story trouvée le 30/12/2026 par A en écrivant les écrans de 1439. **Entre dans la V1, avant le test de l'expert-comptable.**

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

## Ce qui est écrit (31/12/2026)
- Un onglet « Grand livre » dans l'Atelier, avec trois vues : « Comptes », « Clients et fournisseurs », « Balance âgée ». Adresses sous `/atelier/grand-livre`.
- Maquette : prototype cumulatif, Atelier › Grand livre (22 états au banc d'essai).
- Les totaux viennent du service et comptent tous les comptes, même quand la liste n'en affiche que 500 : l'écran le dit.
- Au téléphone, chaque ligne de tableau devient une carte.
- Un dossier archivé s'ouvre au grand livre seulement, depuis sa fiche (« Lire le grand livre »).

## Limites dites à l'écran, demandes à C
1. Filtrer `grand-livre` par compte ou par début de compte : aujourd'hui la recherche ne porte que sur les comptes affichés, et un numéro exact s'ouvre directement.
2. Rendre le lettrage (code, reste) sur chaque mouvement du compte d'un tiers : aujourd'hui il est croisé avec les lignes à lettrer et les lettrages ; ce qui manque s'affiche « Lettrage non connu ».
3. Rendre le nom du compte dans le grand livre : aujourd'hui il est lu dans le plan de comptes.
4. Rendre le nombre total de tiers dans la liste par pages.
5. Déclarer la catégorie du tiers dans le type `TiersCiteDto` : elle est rendue, pas déclarée.

## Arbitré le 31/12/2026
- Un seul onglet « Grand livre », trois vues : « Comptes », « Clients et fournisseurs », « Balance âgée ».
- La balance âgée garde les signes du service (débit moins crédit) : ce qui est dû à un fournisseur est négatif. Une phrase toujours visible, au-dessus du tableau, l'explique.
- Un dossier archivé n'ouvre que le grand livre, depuis sa fiche.
- Imprimer et exporter : STORY-1474. La place du menu est gardée à droite du titre, rien n'est affiché.
- Sans date choisie, la balance âgée est au jour même, ou au dernier jour d'un exercice fini. Vérifié dans comptabilité (`dateDArrete`, tête 26899225 et ses essais). Un exercice qui n'a pas commencé prend son premier jour : l'écran le dit aussi.

## À demander à l'expert-comptable
- Une dette envers un fournisseur montrée en négatif est-elle lisible pour un cabinet ?
- « Clients et fournisseurs » montre aussi les salariés : garder ce nom, ou dire « Comptes de tiers » ?

## Liens
STORY-1439 (exercice de travail, soldes provisoires), FE-073, STORY-1300 (recouvrement), STORY-1474 (fichiers du grand livre).
