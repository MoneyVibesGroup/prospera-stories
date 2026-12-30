# STORY-1443 : une étape déclarée sans objet se relit

Status: in-progress — écrite le 2026-12-29 par A. Arbitrage de produit : Fable, 29/12/2026, par délégation de l'utilisateur.

**Dépôt :** `prospera-comptabilite-service` (`src/travaux-inventaire`, lectures de `src/depreciations` et `src/provisions`). **Complexité :** moyenne. **Au-dessus de** la comptabilité `760c6bc` (#94). **Corrige** STORY-1152. **Suite :** l'écran FE-161, par son agent.

---

## Défaut

Vu sur la vraie pile. Dans les travaux de fin d'exercice, une étape déclarée « sans objet » le reste quand une créance ou un risque arrive ensuite. L'exercice se centralise alors sans la dépréciation que le service calcule lui-même. D-1152-4 relit la preuve d'une étape `FAIT` à chaque lecture ; rien ne relit `SANS_OBJET`.

## Ce qui doit être vrai à la fin

| # | Critère d'acceptation |
|:--:|---|
| AC-1 | **Créances** (`DEPRECIATIONS`) : si le calcul de STORY-1150, au barème du cabinet et à la fin de l'exercice, laisse une dotation, une reprise ou un reclassement, l'étape déclarée redevient `A_FAIRE`, raison `DEPRECIATION_A_CONSTATER`. Vaut pour `SANS_OBJET`, `FAIT` sans opération et `FAIT` avec écritures. Une créance ouverte sans montant à constater ne rouvre rien |
| AC-2 | **Provisions** : un risque ouvert au registre à la fin de l'exercice rouvre une étape `SANS_OBJET`, raison `RISQUE_OUVERT`. `FAIT` garde sa règle, la revue de chaque risque |
| AC-3 | Régularisations, amortissements et stocks : inchangés |
| AC-4 | La personne peut déclarer de nouveau malgré le fait : elle envoie ce qu'elle a vu (`vu`), avec un motif. L'étape tient, et porte `malgreUnFait` |
| AC-5 | Le fait change après elle (un autre montant, un risque de plus, une autre version d'un risque vu) : l'étape se rouvre. Un risque en moins ou un calcul revenu à zéro ne rouvre rien |
| AC-6 | La centralisation refuse tant qu'une étape est rouverte ; le refus dit pourquoi et combien |
| AC-7 | Un exercice centralisé garde l'état de ce jour-là. Les faits ne s'y relisent pas ; la relecture reprend s'il est rouvert |
| AC-8 | Une déclaration d'avant cette story se lit sans erreur |
| AC-9 | Les créances et les risques se lisent une seule fois par affichage, une seule fois par déclaration |

## Contrat (champs en plus seulement)

`GET …/travaux-inventaire` :

- `fige` (booléen) : l'exercice est centralisé.
- par étape, `raison` : deux valeurs de plus, `DEPRECIATION_A_CONSTATER` et `RISQUE_OUVERT`.
- par étape, `faits?` : `{ depreciations?: { au, dotation, reprise, aReclasser }, risques?: [{ risqueId, version, description }] }`. Présent dès que le service sait quelque chose, étape déclarée ou non.
- par étape, `malgreUnFait?: true` : l'étape tient contre un fait que la personne avait vu.
- `declaration.vu?` : `{ depreciations?: { au, dotation, reprise, aReclasser }, risques?: [{ risqueId, version }] }`.

`PUT …/travaux-inventaire/{etape}` : `vu?` : `{ depreciations?: { dotation, reprise, aReclasser }, risques?: [{ risqueId, version }] }`, recopié de `faits`. Le motif est exigé avec `vu`. **Aucun refus neuf** : sans `vu`, ou avec un `vu` périmé, la déclaration est gardée et la réponse rend l'étape `A_FAIRE`, avec sa raison et ses faits. Le client compare donc le `statut` rendu à celui qu'il a envoyé.

Clôture, 409 `TRAVAUX_INVENTAIRE_INCOMPLETS`, `details` : `etapes` (inchangé), et selon le cas `raisons` (`ETAPE:RAISON`, séparées par des virgules), `dotation`, `reprise`, `aReclasser`, `risques` (identifiants séparés par des virgules).

Piste des travaux : `travail.vu`, de la même forme. Piste d'audit : `donnees.vu`, en texte.

## Écarts à STORY-1152

- **D-1152-4** : la preuve se relit aussi pour `SANS_OBJET`, et pour `FAIT` sur les créances.
- **D-1152-3** : la déclaration garde ce que la personne a vu, en plus du statut, du motif et des écritures.
- **Raisons** : deux de plus. `RISQUE_OUVERT` est neuve plutôt que de reprendre `REVUE_DES_PROVISIONS_A_REFAIRE` : « sans objet » n'a jamais exigé de revue, et l'écran n'a pas la même phrase à dire.
- **Essai existant retourné** : `SANS_OBJET` ne gagne plus quand un risque est ouvert.
- D-1152-6, D-1152-8 et D-1152-9 tiennent. Aucun droit neuf.

## Choix faits

1. **Trois montants, jamais une somme.** L'arbitrage écrit « 300 000 à constater ». Le calcul rend une dotation (hors taxe), une reprise et un reclassement (toutes taxes comprises), et la même créance peut être dans deux. L'écran les nomme séparément.
2. **`vu` vaut aussi pour `FAIT` sur les créances.** Le calcul ne compte que ce que le service a proposé : une dépréciation passée à la main en 491 ne le ramène pas à zéro. Sans `vu`, ce dossier ne se centraliserait jamais.
3. **Une ancienne déclaration, sans `vu`, n'a rien vu** : un fait connu aujourd'hui la rouvre, comme si elle datait de ce matin. Sans fait, elle tient. Ni erreur, ni migration.
4. **Exercice centralisé** : `malgreUnFait` y vient de la déclaration. Limite : il peut rester alors que le fait avait disparu juste avant la centralisation.
5. **« Sans objet » malgré un risque jamais revu** : l'étape tient, mais la clôture demande toujours la revue de chaque risque ouvert (`REVUE_DES_PROVISIONS_MANQUANTE`, STORY-1151), avant même de lire les travaux. Règle inchangée.
6. **Une seule lecture** : la revue des provisions et les risques ouverts viennent de la même lecture ; déclarer ne change ni une créance ni un risque, donc les faits lus avant l'écriture servent à la réponse.

## L'écran (FE-161)

`prospera-frontend-expert-comptable` #241, au-dessus de FE-162 (`src/features/fin-d-exercice`). Maquette : `prototypes/prospera-prototype.html`, « Fin d'exercice », banc d'essai STORY-1443. Textes : ceux de l'arbitrage, §5 (`_passation-groupe-A/arbitrage-1152-sans-objet.md`).

- L'écran compare le `statut` rendu à celui demandé : une déclaration gardée mais rouverte ne se dit jamais faite, ni après avoir passé les écritures.
- `vu` part tel que la fenêtre l'a montré, sans `au` ni `description` (le service les refuse). Si le fait a changé pendant l'écriture, la fenêtre reste ouverte avec le nouveau montant et le motif gardé.
- Service d'avant cette story : rien de neuf à l'écran, aucune erreur. Une lecture en échec n'affirme rien.

Choix de l'écran, arbitrés le 30/12 (`arbitrage-1152-sans-objet.md`, « Suite du 30/12 ») :

1. **Unité « FCFA »** pour le moment, celle de la fonction commune. La règle est « F CFA » pour toute l'application, corrigée en une seule passe, dans une story à part.
2. **Créances** : « Déclarer malgré ce calcul » s'offre dès que le calcul laisse un montant, même si l'étape n'a jamais été déclarée. Avec des écritures liées, l'étape se dit « faite » ; sinon « sans objet ».
3. **Risques** : « Déclarer de nouveau sans objet » seulement sur une étape rouverte. La fenêtre prévient que la centralisation demandera quand même la revue.
4. **La liste « malgré un fait » se lit sur cet écran**, sous les travaux : aucun écran ne centralise encore l'exercice (STORY-970). La phrase du refus de centraliser est prête, sans bouton.
5. **Textes ajoutés à l'arbitrage** : « Le calcul a changé depuis : il laissait alors… », « Le registre des risques a changé depuis. », « Votre déclaration est gardée, mais l'étape reste à faire. », « 2 écritures sont passées, mais l'étape reste à faire. », le fait changé pendant l'écriture, l'exercice centralisé (« Centralisé », « Non déclaré »), les mois clos qui ne se lisent pas.
6. **« 4 travaux restent, dont 3 qui dépendent du premier »** : les deux résultats, et l'impôt déjà déclaré que l'étape rouverte entraîne (`RESULTAT_AVANT_IMPOT_NON_ARRETE`), se comptent à part. « Des autres » dès que deux travaux se font pour eux-mêmes ; rien de rouvert, la phrase ordinaire. Un impôt jamais déclaré est un travail à faire.

## Questions

- **À un expert-comptable** : existe-t-il un fait sûr pour les amortissements ou le stock ? « Sans objet malgré un calcul » doit-il être réservé au signataire ?
- **À A** : l'unité, « FCFA » sur cet écran, « F CFA » dans le bilan ; un bouton qui propose la dépréciation depuis l'étape.

## Preuves

Unitaires et une mutation par règle dans le tour léger. Les essais MongoDB (`travaux-inventaire`, `cloture`) sont écrits, à jouer au passage du socle. Le jeu de la clôture a deux créances en retard : ses étapes se déclarent désormais avec `vu`.
