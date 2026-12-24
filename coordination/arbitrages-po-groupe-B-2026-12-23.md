# Arbitrages du PO, groupe B : quatrième lot (23/12, sous-agent Fable, consigne de l'utilisateur du 16/12)

21 points (1 à 12, 14 à 20, 24 et 25) lus sur `origin/main` (`f498274`) : `stories/STORY-1255.md`, `coordination/journal-groupe-B.md` (lignes 202,
203, 915, 916, contrats du 22/12), `frontend-stories/FE-183.md` (arbitrages de A, commit `c3868d8`), et le code de
`_wt-b-auth-fe166` (`aefe90b`, PR auth #83 en brouillon). Aucun dépôt modifié, Docker non lancé.

Les points 31 à 35 (STORY-1318) ont été ajoutés le 24/12, après le bilan ci-dessous, qui ne les compte pas.

Trois natures :
- **[T]** tranché ;
- **[P]** tranché mais PROVISOIRE : un juriste ou un expert-comptable doit confirmer (question en fin de fichier) ;
- **[U]** réservé à l'utilisateur (dépense, engagement juridique) : non tranché, recommandation seulement.

Bilan : 21 points tranchés (17 [T], 2 [P], 2 mixtes [T]/[P] aux points 7 et 19) ; 15 CONFIRMÉS, dont 9 avec un ajout (2, 3, 6,
8, 11, 14, 18, 20, 25) ; **6 CHANGÉS** (points 7 et 10, FE-166 ; 12, STORY-1282 ; 16, STORY-1310 ; 19, STORY-1316 ; 24, FE-143 ;
points 12, 14 à 20, 24 et 25 ajoutés le 23/12 à la demande de A, B et D), tous à faire avant l'ouverture ; 2 suites [U] nommées (points 3 et 5) ;
aucun arbitrage de A pour FE-183 n'est contredit. Le point 13 (moteur d'installation) sera publié avec
sa propre story. Les points 21 à 23 (STORY-1274), tranchés le 23/12, ont été ajoutés le 24/12, après ce bilan, qui ne les compte pas.

## STORY-1255 (apprentissage des modèles sous accord du client)

1. **D-1255-2** (le dirigeant de l'entreprise seul donne et retire l'accord ; ni le cabinet, ni `CLIENT_MEMBRE`) — **[P]**
   CONFIRME. Raison : le cabinet a intérêt à l'accord et ne peut pas en être le témoin ; un accord saisi par lui ne
   prouverait rien. Cohérent avec D-183-2 (jamais déduit d'un autre consentement) et avec l'arbitrage 4 de A (pas de
   bouton « Le demander à … »). Reste au juriste : la case de la lettre de mission (D-183-2) vaut-elle accord ? Tant
   qu'il n'a pas répondu, une lettre signée n'ouvre rien : seule la commande `ACCORD_DONNER` au jeton du dirigeant compte.
2. **D-1255-4** (le détail des accords reste sur l'instance ; la copie ne porte que nombre et empreinte) — **[T]** CONFIRME.
   Raison : Money Vibes n'a besoin d'aucun nom de dossier ni de dirigeant pour refuser une sortie ; moins il en reçoit,
   moins il en doit. Ajout : B fait écrire l'écart dans AD-13 (« copie complète, sauf le détail des accords ») ; la
   preuve d'un accord est donc sur l'instance seule, son registre doit être dans la sauvegarde de l'instance (à vérifier
   à la passe Docker, pas un code neuf).
3. **D-1255-5** (texte `PROVISOIRE` = sortie fermée ; à la version `VALIDE`, les anciens accords passent `A_RENOUVELER`)
   — **[T]** CONFIRME. Raison : un accord donné sur un texte non relu ne peut pas porter une sortie. Ajout, dans le sens
   de l'arbitrage 9 de A (« provisoire, pas encore relu par un juriste ») : le geste du dirigeant n'est ouvert à aucun
   vrai client tant que le texte est `PROVISOIRE`, pour ne pas demander deux fois. **[U]** : publier la version `VALIDE`
   est un engagement juridique de Money Vibes ; à l'utilisateur, après l'avis écrit du juriste. Recommandation : une
   seule relecture pour le texte de l'accord et la clause du cabinet.
4. **D-1255-7** (seuils 10 entreprises, 3 cabinets, 30 % ; plancher k = 5 en dur ; effectif arrondi à 5, trois chiffres
   significatifs, une sortie par 30 jours) — **[P]** CONFIRME. C'est D-183-3, déjà tranché le 16/12 (seuils de départ,
   juriste plus tard) : rien n'y est contredit. Les trois garde-fous ajoutés par B sont gardés ; le plancher reste en
   dur, aucun paramètre de console ne descend sous 5.
5. **D-1255-8** (sur site, rien ne sort ; pas d'agrégat partiel) — **[T]** CONFIRME. Raison : avec un seul cabinet, tout
   agrégat désigne ce cabinet. L'écran de A le dit déjà par `contribue: false`. **[U]**, hors de cette story : faire
   contribuer un cabinet sur site demanderait d'envoyer ses valeurs non agrégées à Money Vibes, donc un autre texte et
   une autre clause. Recommandation : non en 1.0.
6. **Demande de l'accord : « à placer, aucune route »** (journal, ligne 203, réponse à A) — **[T]** CONFIRME qu'elle n'est
   pas dans 1255. Placement : avec la page du dirigeant, dans le lot qui suit la relecture juridique, pas avant
   (point 3). `completude` et `codeNaema` (« ouverte ») ne sont pas un point du PO : B et C les règlent entre eux.

## FE-166 (réinitialisation du second facteur d'un membre par le support)

Le risque pesé : le geste ne donne aucun accès à lui seul, mais il retire la seule défense contre quelqu'un qui tient déjà
le mot de passe, ou la boîte e-mail du membre (« mot de passe oublié » passe par l'e-mail). L'e-mail qui prévient le
membre part vers cette même boîte. Le compte visé est celui d'un associé : tous les dossiers du cabinet.

7. **La preuve d'identité que le support exige** (sans défaut) — **[T] pour la règle, [P] pour la pièce.** CHANGE (rien
   n'était fixé). Règle : jamais sur la foi d'un e-mail ou d'un appel entrant. Deux preuves, toutes deux hors de la boîte
   e-mail : (a) le support **rappelle** le numéro inscrit au dossier du cabinet, jamais un numéro donné dans la demande ;
   (b) en visio ou sur place, le demandeur montre la pièce d'identité **déjà au dossier KYC** du cabinet, comparée à
   celle-ci. Si le numéro du dossier est celui du téléphone perdu, (a) attend la carte SIM refaite ; à défaut, (b) et un
   délai de 24 h après un e-mail d'annonce à l'adresse du compte. Un demandeur qui n'est pas au dossier KYC est refusé.
   `precision` dit les preuves vues (« rappel au numéro du dossier, CNI vue en visio »), jamais un numéro de pièce.
   Aucune copie neuve de la pièce n'est gardée. Code : aucun changement de contrat ; B écrit la procédure du support
   (fiche d'exploitation), D en reprend la phrase d'aide sous le champ « précision » de la console. **Avant
   l'ouverture** : oui, le geste ne se fait pas sans la procédure écrite.
8. **Validation par un second opérateur** (défaut : non) — **[T]** CONFIRME. Raison : la plateforme compte un ou deux
   `PLATFORM_ADMIN` ; exiger deux personnes fermerait l'issue aux cabinets d'un seul associé. Compensé par le code de
   l'opérateur à chaque geste, le journal d'administration et les points 7 et 10. Ajout, d'abord prévu au
   lot 11, **avancé à #83 le 23/12 (avant sa fusion)** : un e-mail aux autres `PLATFORM_ADMIN` à chaque `MEMBER_SECOND_FACTOR_RESET`. À rouvrir dès trois opérateurs.
9. **Ouvrir le geste à `PLATFORM_SUPPORT`** (défaut : non) — **[T]** CONFIRME (D-fe166-1). Raison : le rôle ne porte que
   `org:read`, et sa dette (pièces d'identité visibles, STORY-105) n'est pas levée ; le geste le plus sensible de la
   console ne va pas au rôle le moins contrôlé.
10. **Limiter au cas où aucun autre associé ne peut agir** (défaut : non) — **[T]** **CHANGE : oui, avec une issue
    nommée quand tous sont bloqués** (complété le 23/12 sur la remarque du coordinateur). Raison : quand un associé peut
    le faire, il connaît la personne et le support non ; mais deux associés bloqués ensemble (vol au bureau) ne doivent
    pas fermer le cabinet. Code, dans `prospera-auth-service` (#83, avant fusion), après la porte de l'opérateur :
    - **« Peut agir »** = un autre membre `TENANT_ADMIN` de l'organisation, actif, non suspendu, non supprimé, différent
      de la cible, **dont `lastLoginAt` a moins de 30 jours** (`lastLoginAt` n'est posé qu'à l'émission d'une session,
      donc après le second facteur : `auth.service.ts`, trois appels à `touchLastLogin`). Un associé jamais connecté ou
      absent depuis 30 jours ne compte pas : aucune dérogation à demander, la réponse le cite dans `associesIgnores[]`
      et la trace le garde.
      **Précisé par B le 23/12** (`lastLoginAt` seul manquait un associé actif : le rafraîchissement d'une session et
      l'acceptation d'une invitation ne le posent pas). Ce qui compte est la **dernière activité** : la plus récente entre
      `lastLoginAt` et le dernier usage de l'une des sessions du compte, fermée ou expirée comprise. Elle se nomme
      `derniereActiviteAt`, et remplace `lastLoginAt` dans tout ce point : refus, réponse, trace. `lastLoginAt` ne change pas.
      **Corrigé à la source le 23/12** (une session est purgée 7 jours après son dernier usage, et la preuve partait avec
      elle) : `derniereActiviteAt` est gardée sur l'**appartenance**, donc par membre et par organisation, posée à
      l'ouverture d'une session et au rafraîchissement (une fois par jour au plus). La règle ci-dessus ne sert plus qu'à
      la reprise des appartenances d'avant.
    - **S'il en reste un** : `409 UN_ASSOCIE_PEUT_AGIR`, détail `associes[] { userId, nom, lastLoginAt }`. La console
      affiche leurs noms et « Ce cabinet a un associé qui peut le faire. Le support n'agit que si chacun d'eux vous a
      dit lui-même qu'il est bloqué. »
    - **Issue** : le même appel avec `associesEmpeches[] { userId, preuve }`, une entrée **par associé cité, ni plus ni
      moins** (sinon `422 ASSOCIES_EMPECHES_INCOMPLETS`) ; `preuve` : 20 à 200 caractères, écrite pour chacun, deux
      textes identiques refusés. Pas de case à cocher : l'opérateur désigne chaque personne et écrit ce qu'il a vu.
      Règle de la procédure (point 7) : chaque associé cité a passé lui-même les deux preuves et a dit qu'il ne peut
      plus se connecter. Un associé absent, injoignable ou en conflit n'est **pas** empêché : refus, jusqu'aux 30 jours.
    - **Une seule fois** : le support réinitialise un associé, qui réinitialise les autres par sa route. Un second
      geste avec `associesEmpeches` sur la même organisation dans les 30 jours : `409 DEROGATION_DEJA_UTILISEE`.
    - **Trace**, dans la transaction : la piste du cabinet et `MEMBER_SECOND_FACTOR_RESET` portent `derogation: true`,
      `associesEmpeches[]` (qui, preuve) et `associesIgnores[]` (qui, `lastLoginAt`). E-mail à la cible **et à chaque
      associé cité ou ignoré** (« le support a réinitialisé la double authentification de … ; si vous n'êtes pas
      bloqué, appelez-nous ») : variante du modèle demandé à D, sans les mots de l'opérateur.
    - Tests e2e (les deux associés bloqués, l'associé dormant, liste incomplète, second geste), mutants, cliché
      `openapi.json`, ligne de contrat (→ A et D). Un associé décédé ou parti se traite par le changement de
      représentant du cabinet (dossier KYC). **Avant l'ouverture** : oui.
11. **Qui réinitialise un opérateur de la plateforme** (défaut : personne par cette route) — **[T]** CONFIRME (D-fe166-4,
    `COMPTE_DE_LA_PLATEFORME`). Raison : une route où un opérateur désarme un autre opérateur est une montée de
    privilège toute prête. L'opérateur se sert de ses codes de secours ; sinon, intervention de l'exploitant en base,
    tracée, décidée par l'utilisateur. Ajout : deux comptes `PLATFORM_ADMIN` au moins, codes de secours gardés hors
    ligne, avant qu'un opérateur active la sienne ; et la console lit `secondFacteurRequis` d'abord (demande à D, déjà
    ouverte).

## STORY-1282 (file d'arbitrage des automatisations), commun à B et D

12. **D-1282-11** (« aucune route de décision », correction du 17/12) — **[T]** **CHANGE : une route de décision, une
    seule, dans le module `automatisations`** (proposition de B, acceptée par D). Origine vérifiée : la correction du
    17/12 vient de la sous-session du poste 2 (commit `ef339fc`, lecture d'AD-41 et de la règle de CI), pas de
    l'utilisateur ; le fichier d'arbitrages du 17/12 ne la cite pas. Si l'utilisateur l'a dite ailleurs, le point
    devient [U] avec la même recommandation. Raison : AD-41 dit que la décision humaine est « prise et gardée par le
    module consommateur, qui la remet à `ia` » ; pour cette file, le consommateur est `automatisations`, et aucun autre
    module ne peut la prendre. Une file que personne ne peut décider n'est pas livrable : elle se remplit, expire à
    30 jours et fausse le signal des 90 %. La règle `route-ecriture-statut` protège l'écriture du statut, que la route
    ne touche pas. Conditions, toutes dans la PR de la route :
    - elle n'écrit aucun statut et n'appelle pas `EcrivainDesStatuts` ; elle garde la décision et son auteur, et pose
      le fait `ia.proposition.decidee@1` dans la même transaction (boîte d'envoi) ; réponse `202`, l'élément reste
      « décision transmise » ; **l'effet et l'état décidé de l'élément ne viennent qu'au `statut.change`** (D-1282-11 (b)
      est corrigé en ce sens : une décision refusée par `ia`, expirée ou déjà prise, ne produit rien et se lit) ;
    - décideur `HUMAIN` seul, identité et nom tirés du jeton, jamais du corps ; droit neuf
      `automatisations:arbitrage:decider` (D-1282-10 change : un droit de plus, donné au collaborateur, D-192-6) ; la
      portée du dossier est vérifiée élément par élément, un élément hors portée refuse tout le lot ;
    - un élément sans proposition (`CAPACITE_NON_DECLAREE`, `INDISPONIBLE`) n'est pas décidable : `409` ; rejeu sans
      double fait (clé : élément et décision) ; un fait par élément ;
    - **les bornes sont tenues par cette route**, puisqu'elle est désormais « le module qui prend la décision humaine »
      (D-1282-11 (c), D-1282-7) : 25 éléments au plus sans motif, motif obligatoire de 26 à 100, `422` au-delà de 100 ;
      un élément issu d'une proposition de l'assistant se décide seul (D-192-3), lot refusé sinon. `GET arbitrage`
      continue de les dire ;
    - exception de `route-ecriture-statut` nommée et exacte (fichier, méthode, chemin), avec le test : toute autre
      route de ce genre reste une faute, dans `ia` comme ailleurs dans `automatisations`, et la même route déplacée ou
      renommée aussi ; AD-41 (lignes 118 et 168 de la spine) et Q-1282-5 reçoivent la phrase : pour `automatisations`,
      c'est ce module qui émet le fait.
    Avant l'ouverture : oui, avant les gestes Accepter / Écarter de FE-192. L'autre voie (attendre le module `assistant`)
    est écartée : elle livre une file morte, et ce module n'a pas de date.

## STORY-1310 (droits des agents sous mandat ; `automatisations:autorite:fixer`)

Lu : `stories/STORY-1310.md` (`origin/main` `02989d3`, D-1310-1 à -3) et `_wt-b-auth-1281-droits` (`d88979f`, auth #85).

14. **D-1310-2** (ni dirigeant enregistré ni fondateur connu : personne n'a le droit, pas même un associé unique) —
    **[T]** CONFIRME, avec un ajout à coder. Raison : ce droit fixe ce que l'automatisation peut faire ; le donner au
    « seul associé présent » serait deviner le dirigeant, et un compte associé pris suffirait. L'issue existe déjà et
    n'est pas dans auth : le dirigeant s'enregistre par le contrat du client (son signataire devient le DG enregistré,
    STORY-1199, D-1199-12), que le moteur pose par `PUT /interne/organisations/{id}/dirigeant` ; un cabinet né d'une
    inscription a son fondateur (`createdBy`). Le cas vide est donc celui d'un cabinet né du moteur sans contrat posé,
    ou d'un dirigeant parti. Ce qui manque : l'écran ne peut pas le dire, `GET /moi/droits` ne rend que des listes de
    droits. **À coder par B (auth #85)** : `GET /moi/droits` rend `dirigeant { etat, nom? }`, `etat` ∈ `ENREGISTRE`,
    `FONDATEUR`, `INCONNU`, `HORS_DU_CABINET` (désigné mais plus membre actif), `SANS_LE_ROLE` (désigné, ramené à
    collaborateur) ; tiré de `dirigeantDe`, sans seconde définition ; cliché `openapi.json`, test par état. L'écran
    (FE-192, → D et A) dit alors « Seul le dirigeant du cabinet, Prénom Nom, fixe ce que l'automatisation peut
    faire » ou « Aucun dirigeant n'est enregistré pour ce cabinet : demandez-le au support de Prospera ». Avant
    l'ouverture de l'écran de l'autorité : oui.
    **Précisé par B le 23/12** : aucun service n'appelle encore la route interne (STORY-1199, « Nommé pour plus tard »),
    et la console n'a pas de geste. « Demandez-le au support » suppose donc la route du support, story suivante de B,
    livrée avant l'ouverture de l'écran de l'autorité.
15. **Un dirigeant ramené à collaborateur perd le droit** (D-1310-1) — **[T]** CONFIRME. Raison : un collaborateur qui
    fixerait l'autorité des agents aurait plus de pouvoir que son rôle ; le droit revient seul s'il redevient associé,
    et personne ne le reçoit à sa place (un autre associé ne se l'attribue pas en le rétrogradant). Rien à coder de
    plus : l'état `SANS_LE_ROLE` du point 14 suffit à le dire. Pas de refus de la rétrogradation du dirigeant : le
    cabinet reste maître de ses rôles, et le coût ne vaut pas le cas.
16. **D-1310-3** (après un changement de dirigeant, l'ancien garde le droit jusqu'à la fin de son jeton, 15 minutes) —
    **[T]** **CHANGE : le délai n'est pas accepté pour ce droit, mais fermer les sessions n'est pas le remède.**
    Raison : fermer les sessions empêche de rafraîchir, pas d'user d'un jeton d'accès déjà émis (c'est la limite
    écrite pour FE-166 : « un jeton déjà émis vit jusqu'à 15 minutes ») ; ce serait une déconnexion sans effet sur le
    risque. Le dirigeant change le plus souvent à un départ ou à un conflit : c'est le moment où l'ancien ne doit plus
    pouvoir élargir l'autorité des agents. Correction à la source, pour ce seul droit : la garde qui protège
    « fixer l'autorité » dans `prospera-ia-service` ne se fie pas à `perms[]` ; elle lit `GET /moi/droits` (résolution
    à l'instant, déjà lue par `financement` et `ged`) avec le jeton de l'appelant, et refuse si le droit n'y est pas
    ou si auth ne répond pas (fermé). Coût : un appel sur un geste rare. Les autres droits gardent le délai de 15
    minutes, comme partout. **À faire** : B corrige D-1310-3 dans la fiche et l'annonce au contrat (→ D, STORY-1281 /
    ia #41 : la garde et son test, ancien dirigeant refusé avec un jeton encore valide) ; rien à changer dans auth
    #85 (`dv` avance déjà dans la transaction). Avant l'ouverture du geste : oui.

## STORY-1315 (import d'écritures, reconnu pièce par pièce)

Lu : `stories/STORY-1315.md` (`origin/main` `300bfaa`), D-1173-4, demande de A (journal du groupe A, `import-ecritures`,
point 10). Code non lu : les deux points sont des règles de contrat.

17. **D-1315-7** (même journal et même numéro, date ou montant changé : l'import est bloqué, sauf retrait de l'ancienne
    ou « à importer quand même ») — **[T]** CONFIRME. Raison : c'est le fichier corrigé, le cas même où le doublon
    naît ; laisser entrer la nouvelle à côté de l'ancienne fausserait le journal sans que personne l'ait décidé.
    Cohérent avec « tout ou rien » (D-1173-4) : un problème nommé, réglé à l'écran par une décision, sans retoucher
    le fichier. Deux conditions déjà tenues par le contrat, à ne pas perdre : `nouvelles` nomme chaque écriture
    (aucun « tout importer quand même »), et les détails donnent l'ancienne valeur. Rien à changer chez B, sauf le
    détail du point 18. À l'écran (→ A, FE-169) : l'issue proposée d'abord est « Retirer l'import d'alors, puis
    redéposer » quand l'ancienne est au brouillard ; quand elle est validée, la phrase dit que les deux compteront
    tant que l'ancienne n'est pas contre-passée.
18. **D-1315-8** (une écriture contre-passée compte encore comme « déjà là » ; elle se réimporte par `nouvelles`) —
    **[T]** CONFIRME, avec un ajout à coder. Raison : la règle laisse au comptable les deux choix sans retoucher le
    fichier (la laisser, ou la réimporter par `nouvelles`), alors que la tenir pour absente ferait revenir seule,
    à chaque fichier redéposé, une écriture qu'il a annulée exprès. Le risque de la règle est l'inverse du doublon :
    une écriture annulée par erreur, laissée de côté sans bruit, manque au journal. D'où :
    - **à coder par B** : `contrePassee` dit l'écriture de contre-passation et son statut (`{ ecritureId, statut }`,
      si ce n'est aujourd'hui qu'un booléen), parce que réimporter pendant que la contre-passation n'est qu'au
      brouillard, puis l'abandonner, laisse deux écritures ; le même champ entre dans les détails de
      `ECRITURE_DEJA_IMPORTEE_AUTREMENT` (point 17), où « contre-passée puis redéposée corrigée » est la correction
      attendue d'une écriture validée, pas un doublon ; l'aperçu compte à part les contre-passées (`dejaPresentes[]`
      les porte déjà) ; un test par cas (contre-passation validée, au brouillard, abandonnée ensuite) ;
    - **à l'écran** (→ A) : les contre-passées ne sont pas mêlées aux « déjà là » ; une section « Contre-passées :
      elles ne seront pas réimportées », avec « Réimporter » ligne par ligne, et un avertissement si la
      contre-passation n'est pas validée.
    Avant l'ouverture : oui, dans la PR de 1315.

## STORY-1316 (changer le dirigeant d'un cabinet par le support)

Lu : `stories/STORY-1316.md` et `coordination/procedure-support-second-facteur-2026-12-23.md`, section « Changer le
dirigeant d'un cabinet » (`origin/main` `46f7efc`). Code non lu : les deux points sont de procédure et de périmètre.

19. **Les preuves du changement de dirigeant** (proposition de B : rappel, pièce, extrait du RCCM de moins de trois
    mois, 72 heures si l'ancien refuse ou ne répond pas) — **[T] pour la règle, [P] pour la liste des actes.**
    CONFIRME les trois preuves, **CHANGE quatre choses**. Raison : la proposition prouve bien la fonction, mais elle
    laisse passer sans délai le cas qu'un associé en conflit peut fabriquer lui-même.
    - **« Parti ou suspendu » ne dispense plus du délai.** Un administrateur peut suspendre ou retirer le dirigeant,
      puis demander sa place. Le délai et l'appel valent dès que l'ancien dirigeant est vivant, qu'il soit encore
      membre ou non. Sans délai seulement : son accord écrit, ou son décès prouvé par l'acte de décès.
    - **Délais** : il refuse, 72 heures après l'e-mail d'annonce (il sait, il peut produire un acte contraire) ; il ne
      répond pas, **7 jours** et deux appels à deux jours différents. Attendre ne coûte rien au cabinet : il travaille,
      seule l'autorité de l'automatisation reste figée. Dans ces deux cas, seul l'extrait du RCCM compte, pas le
      procès-verbal.
    - **Ce qu'un cabinet togolais peut fournir** : la modification du RCCM après une nomination peut prendre des
      semaines. Hors conflit (accord de l'ancien, ou décès), le procès-verbal de nomination avec le récépissé de dépôt
      suffit, et l'extrait à jour est versé au dossier KYC dans les trois mois. S'y ajoute, pour un cabinet,
      l'attestation d'inscription au tableau de l'ONECCA-Togo au nom du nouveau dirigeant. Une copie de l'acte est
      gardée au dossier KYC (document public) ; « précision » cite sa date et sa nature, jamais un numéro de pièce.
    - **Cas que le support ne règle pas seul** : l'associé unique décédé (personne à désigner : AC-2 exige un membre
      associé ou administrateur, et personne ne peut en inviter un) ; le cabinet en nom propre dont l'expert-comptable
      est décédé ou radié ; le litige porté devant la justice ou devant l'Ordre. Le support s'arrête et prévient
      l'utilisateur ; il n'agit que sur une décision de justice ou une désignation de l'Ordre (administrateur
      provisoire). Ce n'est pas un changement de dirigeant, c'est une reprise de cabinet.
    Gardés tels quels : le rappel au numéro du dossier, le dossier KYC mis à jour avant le geste, l'alerte si l'ancien
    conteste. **B change** la procédure seulement (quatre retouches ci-dessus) ; rien dans le code de 1316. [P] : la
    liste des actes (question au juriste ci-dessous).
20. **D-1316-3** (route réservée aux cabinets ; l'ouvrir aux distributeurs maintenant ?) — **[T]** CONFIRME : non
    maintenant. Raison : la règle « qui peut être désigné » d'un distributeur n'est pas écrite, et l'écrire sans
    distributeur en service serait deviner ; ouvrir la route sans elle laisserait désigner n'importe quel membre
    actif. Le distributeur n'est pas sans issue : la route interne du moteur reste ouverte à toute organisation
    (D-1316-1, D-1316-7), donc le changement passe par le contrat du client, dont le signataire devient le DG
    enregistré (STORY-1199). Pour que ce ne soit pas une limite empilée : **B change** le message du refus nommé, qui
    dit cette issue, et ajoute une ligne à la procédure (« distributeur : mettre le contrat à jour ») ; la règle et
    l'ouverture de la route deviennent un AC de la story qui met le premier distributeur en service, pas une note.
    Non vérifié : que le chemin par le contrat aboutit de bout en bout pour un distributeur ; à prouver par un test
    avant de l'écrire dans la procédure.
    **Réserve du coordinateur (23/12), qui l'emporte sur ce point** : le chemin par le contrat n'existe pas aujourd'hui. B a
    vérifié que la route interne du moteur n'a aucun appelant (STORY-1199, « Nommé pour plus tard »). Ni le message du refus
    ni la procédure ne le citent : le refus dit que ce geste ne vaut que pour un cabinet, et la procédure que le support
    s'arrête. La règle « qui peut être désigné chez un distributeur » et l'appel manquant (partie A du moteur,
    `platform-catalog-service`, **groupe B**) sont des critères de la story du premier distributeur en service, écrits dans
    `stories/STORY-1316.md`.

## FE-143 (archives du client), demandes de A à B

Lu : `_wt-b-auth-1316/src/modules/rbac/table-d-acces-cabinet.ts` (lignes 98 à 111), `stories/STORY-1087.md` (§4, ligne
72), PRD des services du cabinet (FR-10, définition de la cote), journal du groupe A (ligne 507), D-am-k (17/12) et
D-av-2 (22/12). Précisions de A reçues par le coordinateur.

24. **L'associé d'un petit cabinet qui range lui-même les archives** — **[T]** **CHANGE la table (option a)** :
    `ged:lot:numeriser`, `ged:piece:indexer`, `ged:versement:verser` et `ged:physique:gerer` vont par défaut à
    `CAB_ASSOCIE`, en plus de `CAB_ARCHIVISTE` ; A est d'accord. Raison : l'associé gère déjà les fonds, lit les
    pièces sensibles et vise les destructions ; lui refuser de numériser ou de coter une boîte ne protège rien, et la
    seule séparation utile (proposer et viser une destruction) est tenue par personne dans `document-service`, pas
    par rôle. Deux rôles par membre ou une surcharge par membre seraient un mécanisme neuf pour un seul cas.
    **B code** : les quatre lignes de la table, le test qui compare la liste exacte des rôles porteurs, le PRD §2.3
    corrigé dans la même PR docs ; à vérifier par le test de la borne que ces droits restent hors du jeton (la fiche
    1310 range `ged` parmi les droits lus par `GET /moi/droits`). **Pour un collaborateur** : pas par défaut. Le
    cabinet lui compose un rôle (collaborateur et ces quatre droits) plutôt que de surcharger `CAB_COLLABORATEUR`,
    qui les donnerait à tous ; l'écran propose ce geste. Condition, non vérifiée dans `document-service` : ces droits
    y restent bornés au portefeuille du collaborateur, et `ged:sensible:consulter` n'en fait pas partie.
25. **Ce que l'archiviste lit d'un dossier** — **[T]** CONFIRME la recommandation de B, **en plus étroit** : tous les
    dossiers du cabinet, sans être contributeur, mais par une lecture à part qui ne rend que **cinq champs** : `id`,
    `raisonSociale`, `statut`, `archiveLe`, `estLeCabinet`, les mêmes dans la liste et dans la fiche. Raison : c'est
    tout ce que l'écran de A emploie, et l'archiviste range des boîtes, il ne tient pas le dossier (D-am-k, D-av-2).
    **Ni NIF ni RCCM** : la cote est une adresse physique (local, travée, tablette, boîte, rang, PRD FR-10), elle ne
    dépend d'aucun identifiant du client, et le NIF d'une entreprise individuelle est celui d'une personne. Sigle,
    forme juridique et exercices ne sont pas servis non plus : un champ s'ajoute le jour où un écran le demande.
    Le choix rendu chez A (« identité du client et onglet des archives ») n'est pas contredit, il est précisé :
    l'identité, pour ce rôle, est le nom et l'état du dossier. **B code**, dans `dossier-service` : une liste et une
    fiche réduites, ouvertes par `ged:fonds:gerer` (aucun droit neuf), dossiers archivés compris ; une projection
    écrite à part, pas le DTO complet filtré ; un test qui compare la liste exacte des clés rendues ; la fiche
    complète reste fermée à l'archiviste (404), « Mon cabinet » reste à l'administrateur. B corrige la phrase de
    STORY-1087 §4 : « ne lit du dossier que son nom, son état et ses archives ». Avant la fusion de FE-143 : oui.

## Réglages appliqués par défaut (STORY-1317)

27. **`LLM_DELAI_MS` de 8 s à 90 s** (STORY-1317) — **[T]** CONFIRME 90 s, **un seul délai par machine**, avec trois
    conditions. Raison : sans carte graphique une demande complète prend 75 s ; un délai court « pour l'écran »
    ferait échouer toutes les demandes d'écran sur ces instances et gaspillerait le calcul déjà fait. Le délai suit
    donc la machine (9 s sur un serveur à carte graphique), pas l'usage. Conditions :
    - dès 3 secondes, l'écran dit « L'assistant rédige. Sur cette installation, cela peut prendre jusqu'à une minute
      et demie. » et offre **« Continuer sans l'assistant »**, qui rend le gabarit aussitôt ;
    - ce geste **arrête vraiment la demande** : l'abandon du client va jusqu'au serveur du modèle, sinon la machine
      calcule 75 s pour rien et la demande suivante attend. **B code** et prouve cette propagation dans `ia` (elle
      n'est pas établie par la fiche) ; un modèle `PRET` n'est pas déchargé par une coupure ;
    - l'attente ne bloque ni l'enregistrement ni le reste de l'écran : aucun geste de validation n'attend l'IA.
    Non mesuré, à mesurer à la passe : deux personnes qui demandent en même temps sur une machine sans carte
    graphique (la seconde peut dépasser 90 s et recevoir `DELAI_DEPASSE`). Écrans : → A, C, D.
28. **D-1317-4** (une demande d'un jeton après 4 minutes sans appel, pour garder le modèle chargé) — **[T]** CONFIRME :
    oui, réglable, 0 = jamais. Raison : un jeton toutes les quatre minutes ne pèse rien, et sans lui la première
    personne de la matinée attend un rechargement de plusieurs minutes ; le vrai coût est la mémoire que le modèle
    occupe en permanence, et il est voulu (c'est déjà la règle du serveur). Le texte est fixe, sans donnée de
    client, hors du registre (D-1317-3). Ajout : la vérification ne vise que le modèle de l'instance. Vers un
    modèle hébergé et facturé à l'usage, elle serait un appel payant toutes les quatre minutes, pour rien :
    **B vérifie** que `ia-service.heberge.env.exemple` pose `LLM_VERIFICATION_MS=0`, ou que le code ne vérifie pas
    un fournisseur distant, et l'écrit dans la fiche (non vérifié de mon côté).

## STORY-1274 (boucle locale : écarts, « qui avait raison », calibration de nuit) — ajouté le 24/12

21. **Qui peut changer la confiance affichée** (architecture muette ; règle prudente de B) — **[T]** CONFIRME la règle, et
    tranche le rôle : **l'associé du cabinet**. Raison : au-dessus de 0,80, balance coche d'avance ; une hausse change donc ce
    que le collaborateur valide sans le lire, et c'est l'associé qui répond des comptes. Une baisse ne fait que rendre l'outil
    plus prudent : elle s'active seule. Ni le dirigeant seul (ce n'est pas l'autorité des agents, point 14), ni un opérateur
    de la plateforme (rien ne sort de l'instance). Les quatre droits de la story vont à `CAB_ASSOCIE`, hors du jeton et lus
    par `GET /moi/droits` ; la calibration qui attend montre de quoi décider : effectif, score avant et après sur la part de
    validation, et combien de propositions de plus auraient été cochées d'avance.
22. **Délai avant de tenir une proposition non corrigée pour bonne** (90 / 90 / 365 jours) — **[P]** **CHANGE.** Raison : dans un
    cabinet de l'espace OHADA, beaucoup de dossiers sont révisés une fois l'an, entre janvier et avril ; une imputation de
    février est corrigée treize mois plus tard. Quatre-vingt-dix jours de silence y disent « pas encore relu », pas « juste ».
    - une **correction compte dès qu'elle a lieu** ;
    - le **silence** ne vaut confirmation qu'au plus tard des deux : l'horizon de la capacité (gardé comme minimum), et la
      clôture de la période qui porte l'objet (mois clos, sinon exercice clos ; sans clôture, six mois après la fin de
      l'exercice) ; d'ici là, « en attente » ;
    - une correction tardive refait le classement.
    Conséquence assumée : pour un dossier annuel, la première calibration attend la première clôture.
23. **Quantité minimale avant la première calibration** (200 écarts et 60 jours) — **[T]**, valeur à revoir à la première mesure
    sur un vrai cabinet. CONFIRME 200, sans seuil réduit pour les petits cabinets : en dessous, la calibration suivrait le
    hasard. Ils se comptent par capacité et par version, sans fenêtre de douze mois ; les 60 jours sont absorbés par le point
    22. Un cabinet qui n'y arrive pas garde la confiance brute, et l'écran le dit : « 64 corrections jugées sur 200 : pas
    encore de calibration ».

## STORY-1318 (reporting mensuel envoyé au dirigeant, corrections pour FE-165) — ajouté le 24/12

Lu : `stories/STORY-1318.md` (contrat, aucun code écrit) et l'arbitrage rendu chez A le 24/12,
`_passation-groupe-A/arbitrage-FE-165.md` (questions 1 à 7, « oublis » 1 à 11), que ces cinq points suivent. La
maquette n'a pas été relue : la recherche de « et aux organismes » dans le prototype n'a rien rendu.

31. **Chiffres du PDF : ceux de l'envoi ou ceux de la clôture** — **[T]** CONFIRME : ceux de l'envoi, avec le champ
    `arrete`. Raison : un paiement rattaché après la clôture est vrai, et annoncer en retard un client qui a payé
    décrédibilise tout le document ; le PDF figé reste la preuve de ce que le dirigeant a reçu. C'est la réponse à la
    question que l'« oubli » 7 de A posait à B (ce que le serveur fige pour un mois pas encore envoyé) : `arrete`, servi
    à la lecture et à l'aperçu, permet à l'écran d'afficher sa phrase « Des écritures sont arrivées depuis la clôture
    de ce mois. Vérifiez les chiffres avant d'envoyer. » sans rien calculer. Effet sur le contrat (§ 6) : la phrase du
    PDF parle au dirigeant, avec les mots de A : « Depuis la clôture du mois, des écritures ou des paiements rattachés
    à leurs factures sont arrivés : ce document en tient compte. » (« rapprochements » n'est pas un mot de dirigeant).
32. **Nom du cabinet illisible à l'envoi** — **[T]** CONFIRME : refuser (503 `REPORTING_NOM_INDISPONIBLE`), rien n'est
    figé. Raison : un envoi est définitif et part chez le client du cabinet ; un document sans le nom de celui qui le
    signe ne se rattrape pas, un nouvel essai coûte quelques secondes. Cohérent avec A (question 5 : « on n'envoie pas
    à l'aveugle un envoi définitif » ; question 6, phrase du refus). Contrat inchangé.
33. **Le solde prévu à 30 jours sans salaires, cotisations ni impôts** — **[P]** CONFIRME la recommandation (le garder
    et le dire), **avec le texte arbitré chez A**. Raison : oui, un dirigeant peut être trompé par un solde trop beau
    (dans l'exemple de la fiche, 7,4 millions « dans 30 jours » oublient 1,4 million de salaires et la TVA) ; le
    retirer supprimerait la seule ligne qui parle des clients en retard, et y ajouter une estimation des salaires et
    des impôts présenterait un calcul peu sûr comme un fait. La protection est donc la phrase, sous les lignes, la
    même à l'écran et dans le PDF (« oubli » 3 de A) :
    « Prévision faite avec ce que vos clients doivent et ce que vous devez à vos fournisseurs. Elle ne compte ni les
    salaires, ni les cotisations, ni les impôts, ni les remboursements d'emprunt. »
    C'est la phrase de A, version de ce jour (avec « ni les salaires »). **Seul écart, et sa raison** : j'ajoute « ni
    les remboursements d'emprunt », parce que le contrat (§ 3.5) les laisse dehors aussi et que la phrase doit dire
    tout ce qui manque. Je renonce à renommer les lignes et à chiffrer les salaires dans la phrase : la maquette
    validée garde ses mots, et le bloc « Où part l'argent » montre déjà ce montant. Effet sur le contrat : § 8, la
    phrase « Ce sont des prévisions, pas des faits : … n'y sont pas. » est remplacée par celle-ci ; « et aux
    organismes » sort de la maquette (→ C). La prévision complète (salaires, cotisations, impôts, emprunts sur des
    montants sûrs) est une story nommée du lot suivant, pas une note. [P] : question à l'expert-comptable ci-dessous.
34. **PDF limité aux quatre lignes de la maquette, sans graphique, deux libellés retouchés** — **[T]** CONFIRME.
    Raison : `RM` et `RN` portent plus que les intérêts d'un emprunt, donc « Intérêts et frais bancaires » est le
    libellé vrai ; sans la ligne « matières et fournitures », les lignes ne feraient pas le total, que le contrat
    exige. L'« oubli » 3 de A (mêmes mots à l'écran et dans le document) est tenu, puisque l'écran affiche les
    `libelle` servis ; la maquette s'aligne (→ C). **Un effet sur le contrat, tiré de l'arbitrage de A (« oubli » 8)** :
    le premier titre du § 8, « Les trois choses à retenir », devient « À retenir ce mois-ci », sans chiffre (il peut
    y avoir une, deux ou trois phrases).
35. **Anciens PDF déjà envoyés avec des identifiants internes** — **[T]** CONFIRME : les laisser. Raison : un envoi figé
    est une preuve, son empreinte ne tient que s'il n'est jamais réécrit ; les identifiants qu'il montre ne donnent
    accès à rien. Cohérent avec A (question 1, condition 2 : le PDF est corrigé avant le premier vrai envoi ;
    « oubli » 6 : une nouvelle clôture donne une « version 2 »). Contrat inchangé. Non vérifié : qu'aucun de ces PDF
    n'est parti chez un vrai client.

## Ce qui change dans le code

| Point | Dépôt | Changement | Avant l'ouverture |
|---|---|---|---|
| 10 | `prospera-auth-service` (#83) | « peut agir » = autre `TENANT_ADMIN` connecté depuis moins de 30 jours ; `409 UN_ASSOCIE_PEUT_AGIR` (détail `associes[]`) ; issue `associesEmpeches[]` (une preuve par associé, `422 ASSOCIES_EMPECHES_INCOMPLETS`, une fois par 30 jours : `409 DEROGATION_DEJA_UTILISEE`) ; trace `derogation`, `associesEmpeches`, `associesIgnores` ; tests, cliché, contrat | oui |
| 10 | notification (D), console (D) | e-mail aux associés cités ou ignorés ; noms des associés et saisie d'une preuve par associé | oui |
| 7 | docs (B), console (D) | procédure du support ; phrase d'aide sous « précision » | oui (procédure) |
| 8 | `prospera-auth-service`, notification (D) | e-mail aux autres opérateurs (`second-facteur-reinitialise-support-operateur`) | oui (avancé du lot 11, #83) |
| 12 | `prospera-ia-service` (module `automatisations`, balayage) | route de décision unique, droit `automatisations:arbitrage:decider`, bornes 25 / 100, effet au `statut.change`, exception exacte de `route-ecriture-statut` et son test ; AD-41, D-1282-7, -10, -11, Q-1282-5 corrigés | oui (avant FE-192) |
| 14 | `prospera-auth-service` (#85), écran FE-192 | `GET /moi/droits` rend `dirigeant { etat, nom? }` ; l'écran dit qui fixe l'autorité, ou qu'aucun dirigeant n'est enregistré | oui (avant l'écran) |
| 16 | `prospera-ia-service` (1281, ia #41), fiche 1310 | la garde de « fixer l'autorité » lit `GET /moi/droits` à l'instant, fermée si auth se tait ; D-1310-3 corrigé | oui |
| 18 | `prospera-comptabilite-service` (1315), écran FE-169 | `contrePassee { ecritureId, statut }`, aussi dans les détails de `ECRITURE_DEJA_IMPORTEE_AUTREMENT` ; compte à part à l'aperçu ; section « Contre-passées » à l'écran | oui |
| 19 | docs (procédure du support) | délai et appel même si l'ancien dirigeant est parti ou suspendu ; 72 h (refus) ou 7 jours (silence) ; procès-verbal et récépissé hors conflit, attestation de l'ONECCA ; cas rendus à l'utilisateur | oui (avant le geste) |
| 20 | `prospera-auth-service` (1316), docs | le refus nommé dit que le geste ne vaut que pour un cabinet, sans citer le contrat (réserve du coordinateur) ; critères de la story du premier distributeur | oui (message) |
| 24 | `prospera-auth-service` (table d'accès), PRD §2.3 | quatre droits `ged:*` de rangement à `CAB_ASSOCIE` ; test de la liste des rôles porteurs ; rôle composé proposé pour un collaborateur | oui (avant FE-143) |
| 25 | `prospera-dossier-service`, STORY-1087 §4 | liste et fiche réduites à cinq champs pour l'archiviste (`ged:fonds:gerer`), test des clés exactes ; fiche complète toujours fermée | oui (avant FE-143) |
| 27 | `prospera-ia-service` (1317), écrans A, C, D | message dès 3 s, « Continuer sans l'assistant », abandon propagé jusqu'au serveur du modèle, test | oui |
| 28 | `prospera-ia-service` (1317) | pas de vérification vers un modèle hébergé (`LLM_VERIFICATION_MS=0` dans l'exemple hébergé, ou garde dans le code) | oui |
| 2 | docs | écart écrit dans AD-13 | non |
| 21 | `prospera-auth-service`, `prospera-ia-service` (1274) | quatre droits `ia:*` à `CAB_ASSOCIE`, hors du jeton ; une hausse attend l'associé | oui |
| 22 | pack cabinet, `ia` (1274) ; comptabilité (B), balance (C) | `attendLaCloture` ; `realite.constatee` publiée à la correction et à la clôture | non |
| 23 | `prospera-ia-service` (1274) | 200 cas jugés par capacité et par version, compte affiché en dessous | oui |
| 31 | fiche 1318 § 6, `prospera-comptabilite-service` | phrase du PDF réécrite pour le dirigeant | oui |
| 33 | fiche 1318 § 8, maquette (C), FE-165 (A) | phrase de A sous la prévision, avec « ni les remboursements d'emprunt », la même à l'écran et dans le PDF ; « et aux organismes » retiré ; story de la prévision complète au lot suivant | oui |
| 34 | fiche 1318 § 8, maquette (C) | titre « À retenir ce mois-ci » ; deux libellés alignés | oui (titre) |

## Questions pour le juriste et l'expert-comptable ([P])

- Point 1 : l'accord aux repères de secteur doit-il venir du représentant légal seul ? Une case de la lettre de mission
  signée peut-elle en tenir lieu, et qui l'enregistre alors ? Le secret professionnel de l'expert-comptable (ONECCA
  Togo) demande-t-il une forme particulière pour être levé ?
- Point 4 : 10 entreprises, 3 cabinets, 30 %, plancher 5, arrondis et une sortie par 30 jours suffisent-ils pour qu'un
  agrégat ne soit ni une donnée personnelle (entreprise individuelle, loi 2019-014) ni une information couverte par le
  secret ?
- Point 7 : le support peut-il consulter la pièce du dossier KYC pour cette vérification (finalité annoncée à la
  collecte) ? Faut-il le dire dans les conditions du service ?
- Point 3 (avec [U]) : relecture du texte de l'accord et de la clause du cabinet avant toute version `VALIDE`.
- Point 19 : au Togo, quels actes prouvent qu'une personne dirige un cabinet d'expertise comptable (extrait du RCCM,
  procès-verbal et récépissé de dépôt, inscription au tableau de l'ONECCA) ? Pour un cabinet en nom propre ? Qui
  représente le cabinet après le décès de son dirigeant, et sur quel acte ? Peut-on garder une copie de l'acte ?

- Point 33 (expert-comptable) : un cabinet peut-il envoyer à son client, sous son nom, une prévision de trésorerie
  qui ne compte ni salaires, ni cotisations, ni impôts, ni emprunts, si le document le dit sous le chiffre ? La phrase
  retenue suffit-elle au regard de son devoir de conseil ?

## Réservé à l'utilisateur ([U])

- Point 3 : publier le texte `VALIDE` (engagement juridique). Recommandation : après l'avis écrit du juriste.
- Point 5 : contribution des cabinets sur site. Recommandation : non en 1.0.
- Point 27 : vendre les capacités de langage sur une instance sans carte graphique (75 s par texte, mesuré). C'est un
  choix de matériel et d'offre, donc une dépense. Recommandation : ne pas les présenter comme immédiates sur ce
  palier, et ne citer aucun délai dans un devis avant la mesure sur la machine vendue (même règle que D-1269-1).
