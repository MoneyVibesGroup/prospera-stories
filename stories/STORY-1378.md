# STORY-1378 : Choisir ses prêteurs parmi les banques et les microfinances du pays

Status: approuvée par C le 25/12/2026, points du PO arbitrés par Fable ; maquette à valider par C sur les captures ; partie service en cours

**Épic :** AP-EPIC-005 (suite de FE-140 et d'AP-50). **Points :** 8 (proposition).
**Dépôts :** `bilan-service` (C relit), `prospera-frontend-expert-comptable` (C relit), `prospera-stories` (manifeste `financement`). `frontend-admin-panel`, `comptabilite-service`, BFF : rien.
**Demande :** l'utilisateur, le 25/12, transmise par C (`_passation-groupe-C/demande-preteurs-par-pays.md`).
**Pourquoi :** l'écran propose trois banques, toutes du Togo, quel que soit le pays, et aucune microfinance. Une société du Bénin ne trouve aucun de ses prêteurs.

## Ce que fait le code aujourd'hui (bilan #255 à f416319, front #178 à 35ea649)
| Fait | Où |
| --- | --- |
| `GET …/banques/connues` rend toutes les banques de la version en vigueur, sans filtre de pays | `ExigencesFinancementService.banquesConnues` |
| Une version d'exigences tient 50 banques au plus, chacune avec sa liste de pièces : un annuaire n'y tient pas | `console-exigences.domaine.ts`, `LIMITES.banques` |
| Le serveur garde le `code` envoyé sans vérifier qu'il existe ; un code absent de la version suit la liste générale | `construireBanques`, `exigencesDeLaBanque` |
| Un champ ajouté à une banque est **perdu à la lecture** s'il n'est pas ajouté à `banqueLue` | `banques/banques.ts` |
| Doublon : même code, ou même nom sans regarder le pays. Deux sociétés homonymes de deux pays seraient refusées | `banques/banques.ts` |
| Le pays du dossier client est lu ailleurs dans le service (`paysDuDossierCourant`, `null` = inconnu), pas par le financement | `read-models/dossiers-dossier.repository.ts` |
| « Déjà client » se propose d'après les comptes **52** seuls. Une microfinance peut être tenue en **538 « Autres organismes financiers »** : la phrase « la comptabilité du client n'a aucun compte au nom de cette banque » peut alors être fausse | comptabilité, `mois-mouvementes.service.ts` ; plan SYSCOHADA |
| Le nom du compte doit porter tous les mots du nom de la banque, sauf des mots courants, où seul « Togo » figure comme pays : « BOA Bénin » ne reconnaît pas un compte « BOA Cotonou » | `MOTS_GENERIQUES` |
| L'écran ne montre pas `versionsIntrouvables` | `financement-banques.tsx` |

Aucun de ces faits ne s'oppose aux choix de C (§3 de sa demande) : ils sont tous repris.

## Règles
- **R1.** Un nom proposé vient d'une liste officielle, avec sa source et sa date. Rien d'inventé, rien de complété de mémoire.
- **R2.** Une liste est complète, partielle **et dite**, ou absente. « Partielle » se déclare dans le fichier, avec la liste ; elle ne se déduit jamais du nombre. Si le nombre chargé diffère du nombre écrit dans la source, la liste n'est pas servie, et l'écran dit qu'elle manque.
- **R3.** Pays inconnu : aucune liste avant le choix. Jamais le Togo par défaut.
- **R4.** Changer de pays change ce qui est proposé, jamais ce qui est choisi.
- **R5.** Un prêteur choisi garde son nom, son type et son pays, même si l'annuaire change ensuite.
- **R6.** Sans exigences publiées, un prêteur suit la liste et les repères communs, et l'écran le dit. Aucune valeur propre inventée.
- **R7.** Trois prêteurs au plus, tous types confondus (`BANQUES_MAX`, inchangé).
- **R8.** Un type inconnu (ancienne demande) se lit « banque » à l'écran, sans être écrit en base.

## Décisions (recommandations de A, à confirmer par C)
| N° | Question | Choix et raison |
| --- | --- | --- |
| D1 | Où vit l'annuaire ? | Dans `bilan-service`, un fichier de données livré avec le service (`src/modules/financement/preteurs/preteurs-uemoa.json`, à ajouter aux `assets` de `nest-cli.json`), comme les plans comptables. Il a sa propre version. Le mettre à jour = une PR qui ne touche que ce fichier : aucune version d'exigences n'est réécrite, aucun document ne se périme. Contrepartie : il faut livrer le service. Acceptable, la liste des banques étant annuelle |
| D2 | Un écran de console en 1.0 ? | Non. Un écran permettrait de taper un nom sans source, et le rythme ne le justifie pas. À revoir si les microfinances changent chaque trimestre |
| D3 | Où se garde le pays de l'emprunt ? | Dans la demande : `paysEmprunt`, facultatif, versionné et archivé avec elle. Absent = le pays du dossier client, relu à chaque fois **tant que la demande est un brouillon** ; figé ensuite (D15). Aucune migration |
| D4 | Lien avec les exigences | L'institution porte `codeExigences`, facultatif. Le **serveur** pose alors le code et la version en vigueur ; sans lien, ou si ce code n'est pas dans la version en vigueur : `UEMOA_GENERIQUE` |
| D5 | Une banque publiée par la console, mais pas encore reliée à l'annuaire | Elle reste proposée dans son pays, comme aujourd'hui : sinon cette story la ferait disparaître. Même nom et même pays qu'une institution de l'annuaire : une seule ligne, le type de l'annuaire et ses exigences. Sinon `type: null`, rangée dans « Banques et établissements financiers ». **Limite assumée** : la console ne demande pas le type, donc une microfinance publiée là et absente de l'annuaire serait dite « banque ». Le type entrera dans la console avec la première microfinance publiée |
| D6 | Dossier existant sans pays | Lu tel quel. Ses banques gardent tout ; type et pays se déduisent de l'annuaire par leur code, à la lecture. Banque écrite à la main : pas de pays affiché |
| D7 | Prêteur d'un autre pays que celui affiché | Il reste, son pays écrit à côté de son nom. Pas d'alerte : emprunter dans deux pays est permis |
| D8 | Institution qui perd son agrément | Elle reste dans le fichier avec `retrait`, n'est plus proposée, ne s'ajoute plus depuis l'annuaire. Déjà choisie, ou écrite à la main sous le même nom dans le même pays : elle reste, avec une phrase. Rien ne bloque la suite |
| D16 | Fonds de garantie et de refinancement | Dans le fichier avec `exclusion` et sa raison, comptés dans leur liste, jamais proposés : une mise à jour ne les remettra pas. Nom écrit à la main : une phrase, sans bloquer |
| D9 | Nom écrit à la main | Permis partout. Le type est obligatoire à l'écran (rien de coché d'avance), le pays est celui affiché. Même nom ou même sigle qu'une institution de la liste : l'écran propose de la prendre |
| D10 | Établissements financiers (crédit-bail, affacturage…) | Dans le même groupe que les banques, titré « Banques et établissements financiers », avec la mention « établissement financier » sur la ligne (P1) |
| D11 | Recherche | Dans l'écran, sur la liste du pays déjà lue. Sans accents ni majuscules, mots dans tout ordre, début de mot suffisant, sur le nom et le sigle ; « B.O.A. » trouve « BOA » |
| D12 | Doublon | Même institution (`id` d'annuaire), ou même code propre. Le **nom** ne se compare que si l'un des deux est écrit à la main, dans le même pays (ou pays inconnu d'un côté) : deux institutions différentes au même nom dans un même pays s'ajoutent toutes les deux |
| D13 | « Déjà client » pour une microfinance | La recherche dans les comptes 52 reste. Si rien n'est trouvé, la phrase dit ce que Prospera n'a pas regardé. Lire les comptes 538 demande une route de la comptabilité : à part |
| D14 | Mots courants du nom | Le nom du pays s'ignore seulement si le prêteur est du pays du dossier client. « Caisse », « mutuelle », « crédit » restent distinctifs : mieux vaut ne rien proposer que reconnaître le mauvais compte |
| D15 | Quand le pays se fige-t-il ? | Au passage à `PRET`, comme `profil.fige` (D-1105-14) : le pays **résolu** est écrit dans la demande avec sa source. Le retour en brouillon le défige, sans perdre un `paysEmprunt` choisi. La version archivée garde le pays figé. Le pays du dossier client peut alors changer : la demande prête ne bouge pas |

## Contrat (`bilan-service`, ajouts seuls)
**1. Route neuve** : `GET /dossiers/{dossierId}/financements/{financementId}/preteurs?pays=TG`, droit `financement:dossier:consulter`. `banques/connues` ne change pas.
```json
{
  "pays": "TG", "versionExigences": "1.0", "versionAnnuaire": "2026-12",
  "listes": [
    { "groupe": "BANQUES", "etat": "COMPLETE", "nombre": 17, "source": "de la BCEAO", "url": "https://…", "dateListe": "AAAA-MM-JJ", "dateConsultation": "AAAA-MM-JJ", "ancienne": false },
    { "groupe": "MICROFINANCE", "etat": "ABSENTE", "nombre": null, "source": null, "url": null, "dateListe": null, "dateConsultation": null, "ancienne": null }
  ],
  "preteurs": [
    { "institutionId": "tg-…", "nom": "…", "sigle": "BOA", "type": "BANQUE", "pays": "TG", "numeroAgrement": null, "reseau": null, "code": "BOA-TG", "exigencesPubliees": true }
  ],
  "nonProposes": [
    { "nom": "…", "sigle": null, "type": "ETABLISSEMENT_FINANCIER", "retrait": null, "exclusion": { "motif": "GARANTIE", "raison": "…" } }
  ]
}
```
- `type` : `BANQUE`, `ETABLISSEMENT_FINANCIER`, `MICROFINANCE`. `pays` : obligatoire, un des huit codes de l'UEMOA, sinon 400.
- Une banque de la console non reliée (D5) a `institutionId: null` et reste rendue même si la liste de son pays est absente ; elle ne compte pas dans `nombre`.
- `exclusion.motif` : `GARANTIE` ou `REFINANCEMENT`.
- Tout le pays en une réponse, trié par nom ; les institutions retirées ou exclues sont dans `nonProposes`, jamais dans `preteurs` : l'écran y cherche un nom écrit à la main pour dire la bonne phrase.
- `dateListe` peut être `null` (registre sans date) : `ancienne` vaut alors `null`, et `dateConsultation` est toujours là. `reseau` : facultatif, le réseau ou la faîtière d'une caisse.

**2. La demande.** `paysEmprunt` (code ou `null`), facultatif, dans `POST`, `PATCH`, `POST …/versions` et la lecture de la demande. Le pays figé (`paysFige: { code, source }`, `null` en brouillon) est écrit par le serveur seul, au passage à `PRET`, et entre dans `contenuDe`, donc dans l'archive. Une demande passée à `PRET` avant la story n'en a pas : son pays se résout comme en brouillon, rien n'est réécrit.

**3. `GET` et `PUT …/banques`.**
- La liste rend en plus `pays: { "code": "TG", "source": "DEMANDE" | "DOSSIER" | "INCONNU", "paysDossier": "TG" }`. Hors UEMOA : `code: null`, `INCONNU`, et `paysDossier` garde le code lu. Pays figé : `code` et `source` sont ceux du passage à `PRET`, `paysDossier` reste celui du jour.
- Chaque banque rendue porte en plus `institutionId`, `type`, `pays`, `retrait` (`{ "cas": "RETIRE" | "ABSENTE_DE_LA_LISTE", "le", "source" }`), `exclusion`, `reseau`, tous à `null` si inconnus.
- À l'ajout, le client envoie `institutionId` **ou** (`type`, `pays`) avec le nom. Avec `institutionId`, le serveur pose nom, type, pays, code et version ; ceux du client sont ignorés. Un corps d'aujourd'hui (`code`, `libelle`, `versionReferentiel`) reste accepté.
- Une banque gardée (`id`) garde ses champs neufs, même si le client ne les renvoie pas : un ancien écran n'efface rien.
- Champs neufs à écrire dans `BanqueDuDossier`, `banqueLue`, `construireBanques`, le schéma, les DTO et `contenuDe`.

**4. Deux refus neufs (422)** : `PRETEUR_INTROUVABLE` (institution absente de l'annuaire), `PRETEUR_RETIRE` (retrait, quel que soit le cas, ou exclusion ; à l'ajout par `institutionId` seulement).

**5. Manifeste** `financement` : une route de lecture de plus, dans `prospera-stories/manifestes/`, et sa copie à l'octet dans le service. Aucun droit neuf, aucun fait neuf.

## L'annuaire
```json
{ "version": "2026-12",
  "listes": [{ "pays": "TG", "groupe": "BANQUES", "source": "…", "url": "…", "etat": "COMPLETE", "dateListe": "…", "dateConsultation": "…", "nombreAnnonce": 17, "numerotation": null, "doublons": [] }],
  "institutions": [{ "id": "tg-…", "pays": "TG", "type": "BANQUE", "nom": "…", "sigle": null, "numeroAgrement": null, "reseau": null, "codeExigences": null, "ajout": null, "retrait": null, "exclusion": null }] }
```
- `id` est écrit dans le fichier, gardé d'une publication à l'autre même si le nom change, et ne resert jamais. Ni le numéro d'agrément (absent au Niger, partagé à Nyèsigiso) ni le sigle (CPEC-CMS : huit caisses) n'identifient personne. Une institution livrée n'est jamais supprimée : elle reçoit `retrait`.
- Deux cas de `retrait`. `RETIRE` : une décision publiée, `le` est sa date, `source` la nomme. `ABSENTE_DE_LA_LISTE` : aucune décision trouvée, `le` est la date de la nouvelle liste, `source` son éditeur.
- `source` d'une liste = son éditeur, tel qu'il suit « Liste » : « de la BCEAO », « du ministère… ». L'écran n'accorde rien. De même pour `retrait.source` dans le cas `ABSENTE_DE_LA_LISTE` ; dans le cas `RETIRE`, c'est le nom de la décision.
- Mise à jour : `scripts/preteurs/annuaire.mjs` écrit, liste par liste, les noms arrivés et disparus. Absente d'une liste complète, une institution reçoit `ABSENTE_DE_LA_LISTE` ; absente d'une liste **partielle**, le script s'arrête et la réponse (garder, retirer, renommée) s'écrit dans `scripts/preteurs/decisions.json`.
- Chaque liste du fichier déclare son `etat` : `COMPLETE` ou `PARTIELLE`. `ABSENTE` est rendu pour un pays et un groupe sans liste, jamais `COMPLETE` avec `nombre: 0`. L'état est une énumération : l'écran traite une valeur inconnue comme `ABSENTE`.
- `PARTIELLE` et `ancienne` sont indépendants : au Niger, les deux sont vrais.
- Livré rempli le 25/12, sources vérifiées, par `scripts/preteurs/annuaire.mjs` (dans bilan-service) à partir du relevé ; les PDF restent hors du dépôt, chaque source garde son adresse, sa date, sa date de consultation et son empreinte.
- `ancienne` : la liste a plus de 13 mois le jour de la lecture (13 mois juste : non ; le lendemain : oui). Avertissement au journal du service au démarrage (pays, groupe, date). Aucune date : `null`.
- `nombreAnnonce: null` (la source n'écrit aucun total) : `numerotation` porte alors le dernier numéro de chaque série de la source (`[72, 43, 8, …]`), et le nombre chargé doit être leur somme.
- `doublons` nomme ce que la source répète : `{ "nom", "rangs": [83, 100] }`. Chargés + répétitions = nombre annoncé.
- `ajout` (`{ "le", "source" }`) : institution agréée par une décision hors de la liste. Elle est proposée, mais ne compte pas dans le nombre annoncé.
- Une liste en faute n'est pas servie : elle devient `ABSENTE`, avec une erreur au journal ; le service démarre.
- Contrôle au démarrage et en test : nombre chargé, **exclusions et retraits postérieurs à la liste compris**, = `nombreAnnonce`, par liste ; `id` uniques ; chaque `codeExigences` existe dans la version livrée.
- Reliées dès la livraison : BOA Togo, Orabank Togo, Ecobank Togo, à leur nom officiel.

## Listes trouvées, pays par pays
Relevé du 25/12/2026. Détail, adresses et doutes : `_passation-groupe-A/preteurs/LISEZ-MOI.md` ; données : `preteurs/annuaire.json`. Sources vérifiées le 25/12 (certificats, empreintes, seconde lecture du Burkina) : l'annuaire est livré rempli.

Banques et établissements financiers : listes de la BCEAO et de la Commission bancaire au 29/06/2026, une par pays, toutes complètes.

| Pays | Banques + établ. financiers | Microfinances trouvées / annoncées | Date de la liste | État de la microfinance |
| --- | --- | --- | --- | --- |
| Bénin | 14 + 1 | 103 / 103 | 31/12/2025 | complète |
| Burkina Faso | 17 + 3 | 120 / 120 | 31/03/2026 | complète |
| Côte d'Ivoire | 29 + 3 | 46 / 46 | 30/06/2026 | complète |
| Guinée-Bissau | 6 + 0 | 0 / aucune liste (2 selon la BCEAO) | — | **absente** |
| Mali | 14 + 3 | 245 / 246, « ASSOCIATION SABUYUMA » y est deux fois (n° 83 et 100) | 31/12/2024 | complète, ancienne |
| Niger | 14 + 1 | 4 grandes seulement (37 selon la BCEAO) | 31/12/2024 | **partielle, et ancienne** (choix de C) |
| Sénégal | 29 + 3, dont LOCAFRIQUE retirée | 298 / 298, plus 2 arrêtés hors registre | sans date | complète, sans date |
| Togo | 14 + 3 | 157 / aucun total, numérotation sans trou | 09/01/2025 | complète, ancienne |

**Guinée-Bissau : aucune liste officielle de microfinances. Niger : une liste partielle.** L'écran le dit et laisse écrire le nom.
- **LOCAFRIQUE** (Sénégal, K 0029 W) : retrait confirmé au 01/07/2026 par la 154e session de la Commission bancaire. Premier `retrait` du fichier ; il compte dans les 3 annoncés.
- **Homonymes** (Mali) : « UNION NYESIGISO » et « Caisse Nyèsigiso de Segou » portent le même numéro 4/I.04.0563 dans la source. Le numéro d'agrément n'identifie donc rien : seul `id` compte (D12).
- **Huit organismes exclus** (garantie ou refinancement, sources vérifiées, raison gardée dans le fichier) : SOFIGIB (BF), SGPME (CI), FGHM et FGSP (ML), SAHFI (NE), LA FINAO (SN), African Guarantee Fund et CRRH-UEMOA (TG). AFGC (BJ), Fidelis, Alios et African Lease prêtent ou font du crédit-bail : proposés.
- **Noms longs** : quinze noms officiels dépassent 100 caractères (169 au plus). La borne du nom d'un prêteur passe donc de 100 à 200.

## Ce que lit le cabinet (étape Banques)
Le titre de l'étape devient « Banques et microfinances ».

| Cas | Texte |
| --- | --- |
| Pays, connu | « Pays de l'emprunt » : liste des huit pays. Aide : « C'est le pays du dossier client. Changez-le si la société emprunte ailleurs. » |
| Pays, changé | « Le dossier client est au Togo. » et le bouton « Revenir au Togo » |
| Pays inconnu | « Dans quel pays la société veut-elle emprunter ? » ; première ligne « Choisir un pays… » ; rien d'autre à l'écran d'ajout |
| Pays hors UEMOA | la même question, puis : « Prospera propose des prêteurs dans les huit pays de l'UEMOA. » |
| Recherche | « Chercher par le nom ou le sigle » |
| Groupes | « Banques et établissements financiers (17) », « Microfinance (42) » ; mention « établissement financier » près du nom concerné |
| Source, sous chaque groupe | « Liste de la BCEAO du 31/12/2025. », ou l'éditeur réel de la liste. Jamais « agréé » sans cette date (P2, P3) |
| Liste de plus de 13 mois (`ancienne`) | sous la source : « Cette liste a plus d'un an : vérifiez l'agrément auprès du prêteur. » |
| Liste partielle (`PARTIELLE`) | sous la source : « Cette liste ne contient que les 4 plus grandes microfinances du Niger, au 31 décembre 2024. Si la vôtre n'y est pas, écrivez son nom. » Nombre et date viennent des données ; le nombre ne suit pas la recherche. La phrase d'une liste ancienne s'ajoute si elle vaut aussi |
| Nom et sigle | le nom entier, toujours (la ville est dans le nom), jamais le sigle seul |
| Numéro d'agrément | affiché seulement s'il existe : ni « null », ni tiret |
| Liste sans date (`dateListe` nulle) | à la place de la source (texte de C) : « Registre officiel du Sénégal, consulté le 25/12/2026. Il ne porte pas de date et peut être incomplet : vérifiez l'agrément auprès du prêteur. » |
| Réseau | après le nom, quand il existe, sur la ligne et sous le prêteur choisi |
| Longue liste | huit noms par groupe, puis « Afficher les 28 autres » ; une recherche filtre toute la liste ; le nombre de résultats se lit : « 3 résultats. » |
| Déjà choisi | le nom reste dans la liste, inactif, « déjà dans la demande » : les nombres restent ceux de la liste |
| Liste absente | « Prospera n'a pas encore la liste officielle des microfinances du Togo. Écrivez le nom de celle que vous cherchez. » (de même : « des banques et établissements financiers du Togo. Écrivez le nom de celui que vous cherchez. ») |
| Sans résultat | « Aucun prêteur du Togo ne correspond à « … ». » et le bouton « Écrire son nom » |
| Saisie à la main | « Nom du prêteur », puis « C'est… » : « une banque », « un établissement financier », « une microfinance ». Aide : « Prospera demandera au client les pièces communes à toutes les banques. » |
| Nom déjà dans la liste | « … est dans la liste du Togo. » et le bouton « Choisir dans la liste » |
| Nom écrit d'une institution retirée | la phrase d'agrément ci-dessous, dès la saisie ; « Ajouter » reste possible, la phrase suit le prêteur |
| Nom écrit d'un fonds de garantie | « Cet organisme garantit ou refinance des prêts. Il ne prête pas directement aux entreprises. » ; de même sans bloquer |
| Bouton | « Ajouter cette banque », « Ajouter cet établissement » ou « Ajouter cette microfinance » ; rien de choisi : « Ajouter », inactif |
| Microfinance sans exigences | « Prospera n'a pas encore les exigences de cette microfinance : les repères affichés sont ceux des banques. » (texte de C) |
| Banque sans exigences | « Prospera n'a pas encore les exigences de cette banque : elle suit les pièces et les repères communs à toutes les banques. » |
| Prêteur choisi | type et pays sous le nom : « Microfinance, Bénin » ; ancienne demande sans pays : rien |
| Agrément retiré (`RETIRE`) | « Cet établissement a perdu son agrément le {date} (source : {source}). Vérifiez auprès de lui avant d'aller plus loin. » |
| Plus sur la liste (`ABSENTE_DE_LA_LISTE`) | « Cet établissement n'est plus sur la liste {source} du {date}. Vérifiez son agrément auprès de lui avant d'aller plus loin. » |
| Exigences introuvables | « Les exigences de cette microfinance n'ont pas pu être retrouvées. Retirez-la, puis ajoutez-la de nouveau. » |
| Trois choisis | « Trois prêteurs au plus, banques et microfinances ensemble. Pour en choisir un autre, retirez-en un. » |
| Panne | « La liste des prêteurs n'a pas pu être lue. Réessayez, ou écrivez le nom. » et le bouton « Réessayer » ; les prêteurs choisis restent affichés |
| Pays non enregistré | « Le pays n'a pas été enregistré. » et le bouton « Réessayer » ; l'ancien pays revient |
| Demande prête, lecture seule | « Pays de l'emprunt : Togo » et « Le pays ne change plus tant que la demande n'est pas revenue au brouillon. » Si le dossier client a changé de pays depuis : « Le dossier client est maintenant au Bénin : cette demande garde le Togo. » |
| Relation, microfinance sans compte trouvé | « Proposé par défaut : aucun compte de banque n'est à son nom. Prospera ne cherche pas encore dans les autres comptes : vérifiez si la société y est déjà cliente. » |
| Relation, effet | « Cette microfinance voit déjà les mouvements du compte… », « Cette microfinance demandera… » ; pour une banque, texte d'aujourd'hui |
| Messages | « Microfinance ajoutée », « Microfinance retirée », « Retirer la microfinance » ; de même pour une banque |

Accord avec le pays, à écrire une seule fois : au et du Bénin, Burkina Faso, Mali, Niger, Sénégal, Togo ; en et de Côte d'Ivoire, Guinée-Bissau.

## Le reste du dossier
- **Écrans.** 112 lignes du module citent « la banque » ou « cette banque ». Cette story ne change que celles qui parlent d'**un** prêteur dont on connaît le type à l'étape Banques. Ailleurs, « vos banques » reste en 1.0.
- **Document remis.** Il dit « la banque » à son lecteur (« Relation avec la banque », « Déjà à la banque », délégation « au profit de la banque »). Pour une microfinance, il doit dire « le prêteur ». Le type entre donc dans le contenu du document **seulement s'il vaut `MICROFINANCE`** : l'empreinte des documents de banque ne bouge pas, aucun ne se périme.
- **Noms du code** (`banque…`, `BANQUES_MAX`, routes) : inchangés.

## Maquette
Une seule, au cabinet, étape 2 de l'onglet Financement (moments 61 à 87 du banc d'essai, contrôle `window.__fin1378.verifier()`), dans `prototypes/prospera-prototype.html`, 1280 et 360. États : pays du dossier ; pays changé ; pays inconnu ; pays sans liste officielle ; recherche sans résultat ; saisie à la main ; microfinance sans exigences ; prêteur d'un autre pays gardé ; agrément retiré ; plus sur la liste ; liste de plus de 13 mois ; liste sans date ; liste partielle et ancienne ; nom écrit d'un fonds de garantie, d'une institution retirée ; trois prêteurs choisis ; panne de lecture ; pays non enregistré ; demande d'avant, sans pays ; demande prête en lecture seule, pays figé ; longue liste (36 microfinances). Noms : institutions officielles seulement ; d'ici là, les trois banques du Togo et des noms visiblement fictifs.

## Critères d'acceptation
1. Togo : seulement des institutions du Togo ; Bénin : seulement celles du Bénin.
2. Pays inconnu ou hors UEMOA : aucune liste avant le choix. Le choix se garde après rechargement.
3. Liste absente : la phrase et la saisie. Liste partielle : ses noms, la phrase qui le dit et la saisie ; jamais une liste partielle sans le dire.
4. Microfinance sans exigences : liste et repères communs, phrase affichée. Avec exigences reliées : les siennes.
5. Changer de pays : les prêteurs choisis gardent id, relation, note, pays et exigences.
6. Demande d'avant la story : lue sans écriture ni migration, mêmes banques, mêmes pièces, aucun document périmé.
7. Une demande archivée garde le pays et les prêteurs de sa version.
8. Agrément retiré, fonds de garantie : jamais proposés, refusés à l'ajout par l'annuaire ; gardés, avec la phrase, si déjà choisis ou écrits à la main.
9. Deux institutions homonymes s'ajoutent, de deux pays comme du même pays ; deux fois la même institution : `BANQUE_EN_DOUBLE`.
10. Un corps envoyé par l'écran d'aujourd'hui passe et n'efface aucun champ neuf.
11. Une banque publiée dans la console, non reliée, reste proposée dans son pays.
12. Aucune microfinance n'est appelée « banque » à l'étape Banques ni dans son document.
13. Pays du dossier client modifié après le passage à `PRET` : la demande garde son pays, dans la demande comme dans l'archive. Retour en brouillon : il suit de nouveau le dossier, ou le pays choisi.
14. La liste se parcourt au clavier ; le nombre de résultats est annoncé ; rien ne déborde à 360.

## Tests attendus
- Service : annuaire (nombres, `id`, codes, aucun `id` perdu d'une version à l'autre) ; route par pays, 400, 401, 403, 404 ; ajout par institution, à la main, ancien corps ; doublons ; retrait ; archive ; pays figé à `PRET`, défigé au retour en brouillon.
- **Empreinte et visa** : une demande `PRET` d'avant la story, avec documents **et** visa, relue avec les champs neufs à `null` : ni l'empreinte ni le visa ne changent, aucun document n'est périmé.
- Vrai Mongo : `paysEmprunt` et champs neufs relus après écriture (piège de `banqueLue`) ; demande ancienne lue sans écriture.
- Écran : chaque ligne du tableau des textes ; recherche (accents, sigles, ordre des mots) ; parcours Togo puis Bénin ; captures 1280 et 360.

## Ordre
1. bilan #255, puis cette story côté service (base : tête de #255), avec le manifeste. 2. Contrat régénéré, puis écran du cabinet, base front #178. 3. Écrans du cabinet de STORY-1357 ensuite : ils touchent aussi l'étape Banques.
Deux lots de code : (a) annuaire, route, champs ; (b) document d'une microfinance.

## Réponses de C (25/12)
Oui aux quatre questions : annuaire livré avec le service, sans écran de console (D1, D2) ; la banque de la console non reliée reste proposée (D5) ; le document d'une microfinance dit « le prêteur », dans cette story ; la lecture des comptes 538 se demandera à la comptabilité après la 1.0 (D13).
Trois corrections portées : le pays se fige (D15), le type d'une banque de la console (D5), l'essai de l'empreinte et du visa.

## Points du PO : arbitrés par Fable le 25/12/2026, par délégation de l'utilisateur
- **P1.** Oui, dans le même groupe, dont le titre devient « **Banques et établissements financiers** ». La mention « établissement financier » reste sur la ligne (D10).
- **P2.** Oui, prévenir sans bloquer : « D'après la liste de la BCEAO du {date de la liste}, cet établissement n'a plus son agrément. Vérifiez auprès de lui avant d'aller plus loin. » L'écran ne dit jamais « agréé » sans la date de la liste. *Précisé par C le 25/12 : deux phrases, selon qu'une décision est publiée ou non.*
- **P3.** Relecture à chaque liste annuelle de la BCEAO et à chaque retrait connu, par une personne nommée (à désigner par l'utilisateur). L'écran montre la date : « Liste de la BCEAO du … » (ou l'éditeur réel de la liste, pour une microfinance). Signal à la console quand la liste a plus de 13 mois : la 1.0 n'a pas d'écran de console (D2), C dit où le poser.

## Choix de la maquette, acceptés par C sous réserve des captures
- **M1.** Des boutons ronds, pas une liste déroulante : 36 noms ne se cherchent pas dans une liste déroulante, et la mention « établissement financier » doit se lire. Le prêteur coché reste visible, même si la recherche ou le repli le cacherait.
- **M2.** Les prêteurs choisis se retirent par « Retirer », comme dans l'écran livré ; les cases à cocher de l'ancienne maquette partent.
- **M3.** « Écrire son nom » est toujours là, sous les listes ; il s'ouvre seul si aucune liste n'existe ou si la lecture échoue.
- **M4.** Un nom écrit qui est déjà dans la liste ne s'ajoute pas : « Choisir dans la liste ».
- **M5.** Limite : seules les trois banques du Togo alimentent les étapes suivantes de la maquette.
- **M6.** L'étape s'appelle « Banques et microfinances » partout dans l'onglet ; ailleurs, « vos banques » reste.
