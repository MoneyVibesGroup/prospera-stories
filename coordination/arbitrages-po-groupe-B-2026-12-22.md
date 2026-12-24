# Arbitrages du PO, groupe B : troisième lot (22/12, sous-agent Fable, consigne de l'utilisateur du 16/12)

40 points lus sur `origin/main` (`dbd4b19`), `docs-1273-integ` (`9ae21af`), `docs-1269-passe` (`348baf4`), `docs-1270-fin`
(`31915ba`) et le dossier `_wt-b-stories-1272` (non commité). Aucun dépôt modifié.

Trois natures :
- **[T]** tranché ;
- **[P]** tranché mais PROVISOIRE : un expert-comptable ou un juriste doit confirmer (question en fin de fichier) ;
  **[P-mesure]** : valeur provisoire qu'une mesure lève, pas un avis ;
- **[U]** réservé à l'utilisateur (dépense, achat, engagement juridique) : non tranché, recommandation seulement.

Bilan : 38 points tranchés (27 [T], 9 [P], 2 [P-mesure]), tous CONFIRMÉS, dont 9 avec un ajout ; aucun CHANGE ;
2 points [U] ; 1 point neuf nommé (D-au-6) ; 1 identifiant sans texte propre (D-1272-18).

## STORY-1271 (lecture d'une pièce par un modèle de vision)
1. **D-1271-14** (le vrai modèle de vision n'a pas pu être prouvé : `moondream`, HTTP 500 après 105 s) — **[U] pour la
   machine, [T] pour le reste.** CONFIRME : la story se clôt avec le repli prouvé (`RIEN_A_PROPOSER` /
   `MODELE_INDISPONIBLE`, image jamais au registre). Ajout : `piece/lecture@1` n'est servie à aucun cabinet tant qu'une
   vraie lecture n'a pas tourné sur un vrai modèle (ligne de pack en `BIENTOT`, à vérifier par B). Raison : un repli
   prouvé ne dit rien de la qualité de la lecture. Même règle que celle de l'utilisateur pour le langage (17/12) : un
   modèle plus petit mais réel suffit à la preuve mécanique ; B la retente au lot 11 (Ollama ≥ 0.6, petit modèle de
   vision, délai relevé en développement). Si le poste ne le tient pas, louer ou acheter une machine avec carte graphique
   est une dépense : **à l'utilisateur**. Recommandation : une location à l'heure, le temps de la preuve et de la mesure
   des seuils, pas un achat.
2. **D-1271-15** (délai du port 10 s, non relevé) — **[T]** CONFIRME : le défaut reste 10 s, l'exploitant relève la borne
   avec le modèle, `DELAI_DEPASSE` reste un état nommé. Raison : la lecture part d'un lot de pièces, hors du chemin de
   l'utilisateur ; relever le défaut ralentirait tout le service. Ajout à la fiche 1207 (D) : `DELAI_DEPASSE` se rejoue
   plus tard, il n'arrête pas le lot.
3. **Q-PO-1271-1** (qui relit la liste des champs et les phrases) — **[P]** CONFIRME le défaut : un expert-comptable ; le
   fichier reste une amorce, sa version est dite dans chaque lecture.
4. **Q-PO-1271-2** (autres types de pièce) — **[T]** CONFIRME : non, deux types en 1.0. Raison : un type de plus sans
   mesure sur de vraies pièces ajoute des erreurs, pas un service.
5. **Q-PO-1271-3** (envoi des pièces au modèle hébergé : pour tous ou cabinet par cabinet) — **[P]** CONFIRME le défaut :
   rien n'est déclaré, la lecture n'est servie qu'avec un modèle sur l'instance. Raison : une image ne se masque pas et
   une pièce porte des données de tiers. L'ouverture, quand elle viendra, se fera cabinet par cabinet, avec un accord
   écrit : c'est un engagement juridique, **à l'utilisateur**, après l'avis du juriste.
6. **Q-PO-1271-4** (limite de 2,5 Mo pour tout le service) — **[T]** CONFIRME : oui, la route est derrière le jeton. À
   relire en revue de sécurité, comme la fiche le dit.
7. **Q-PO-1271-5** (seuils 0,8 et 0,5) — **[P-mesure]** CONFIRME les valeurs de FE-172. Raison : aucun seuil n'ouvre une
   écriture automatique (`aConfirmer: true` toujours) ; la première mesure sur de vraies pièces les fixe (liée au point 1).

## STORY-1272 (rédaction sourcée)
8. **D-1272-14** (crochet `verifier` du gabarit, refus ⇒ gabarit, motif `REPONSE_INVALIDE`) — **[T]** CONFIRME. Raison :
   au moindre doute le cabinet lit le gabarit ; les phrases et leurs sources font foi. Ce n'est pas un contrôle du sens,
   et la fiche le dit.
9. **D-1272-15** (santé implicite ⇒ gabarit, `SANTE_IMPLICITE`) — **[T]** CONFIRME : c'est l'arbitrage du 17/12, point 3,
   appliqué tel quel ; le champ classé santé reste `422 SANTE_HORS_INSTANCE`.
10. **D-1272-17** (module consommateur `missions`) — **[T]** CONFIRME. Raison : une capacité, une ligne de pack, un module ;
    scinder plus tard est une capacité neuve.
11. **D-1272-18** — **identifiant sans texte propre.** Il n'est cité qu'une fois (`_wt-b-stories-1272`, ligne « Vrai modèle
    de langage (`qwen2.5:3b`, mécanique seulement, D-1272-18) : ⟨MODELE⟩ », gabarit non rempli) ; absent de `origin/main`.
    Sur ce que la ligne dit — **[T]** CONFIRME : c'est la décision de l'utilisateur du 17/12 (modèle plus petit mais
    réel). Ajout : B écrit le paragraphe de la décision ; il y dit que `qwen2.5:3b` (licence non commerciale, D-1269-2)
    ne sert qu'en développement, jamais sur une instance, et que la preuve est mécanique, pas une mesure de qualité.
12. **Q-PO-1272-1** (qui relit les formules) — **[P]** CONFIRME le défaut : un expert-comptable. Ajout : les formules de
    la note à l'OTR sont relues par un fiscaliste (ou l'expert-comptable qui signe les notes fiscales).
13. **Q-PO-1272-2** (taux d'intérêt ou clause pénale dans une relance) — **[T]** CONFIRME : non, sauf fait sourcé fourni
    par l'appelant (`mission`). Raison : la capacité n'invente aucun nombre et ne menace personne.
14. **Q-PO-1272-3** (la note à l'OTR peut-elle conclure) — **[T]** CONFIRME : non, jamais de verdict. Raison : la
    conclusion engage le cabinet ; elle est celle du fiscaliste.
15. **Q-PO-1272-4** (un seul module) — **[T]** CONFIRME : `missions` (même décision que le point 10).
16. **Q-PO-1272-5** (montrer un texte de modèle) — **[T]** CONFIRME : oui, avec les phrases et leurs sources à côté et la
    mention « rédigé par un modèle ». Raison : le crochet du point 8 existe maintenant, le document reste un brouillon
    `A_RELIRE`, et en hébergé la capacité rend son gabarit (point 28).

## STORY-1273 (score de santé du dossier)
17. **D-1273-12** (portée `DOSSIER`, `422 DOSSIER_REQUIS`) — **[T]** CONFIRME. Ajout sur l'écart nommé : le port passe
    `dossierId` à la règle, ou refuse quand `contenu.dossier.id` en diffère ; à faire avant que `dossier/sante@1` soit
    servie à un cabinet (AC de la prochaine story de B qui touche le port, lot 11). Raison : sans ce contrôle, une note
    peut être rangée sous un autre dossier que celui dont le droit a été vérifié.
18. **Q-PO-1273-1** (score « sur une personne » ?) — **[P]** CONFIRME le défaut : non (`touchePersonne` absent). Raison :
    cinq faits de tenue, montrés au cabinet seul, qui ne décident de rien. Le cas de l'entreprise individuelle est à
    confirmer par le juriste ; s'il dit oui, la bascule est une ligne et la revue datée.
19. **Q-PO-1273-2** (qui relit le barème) — **[P]** CONFIRME le défaut : un expert-comptable ; version dite à l'écran.
20. **Q-PO-1273-3** (score montré au dirigeant) — **[T]** CONFIRME : non (D-182-6).
21. **Q-PO-1273-4** (poids égaux, 20 points) — **[P]** CONFIRME : oui (maquette validée) ; relu avec le barème (point 19).

## STORY-1269 (paliers et modèle sur l'instance)
22. **D-1269-1** (seuils P1 et P2, latences) — **[P-mesure]** CONFIRME les valeurs, drapeau provisoire gardé. Ajout :
    aucun devis ne cite un palier avant la mesure (même règle que Q-B-L8-3, 16/12).
23. **D-1269-2** (modèles par défaut : P1 `qwen2.5-7b`, P2 `qwen2.5-32b`, Apache-2.0 ; `3b` non commercial, développement
    seul ; `0.5b` pour la preuve) — **[T]** CONFIRME. Raison : seules des licences qui admettent l'usage commercial sont
    servies sur une instance.
24. **D-1269-3** (`condensat: null` ⇒ `MODELE_NON_EMPREINT`, l'agent ne sert pas) — **[T]** CONFIRME. Raison : un fichier
    de modèle sans empreinte n'est pas servi à un client. Inscrire l'empreinte reste un geste de l'utilisateur ou de 1270.
25. **D-1269-4** (palier du contrat, défaut `P0`) — **[T]** CONFIRME. Raison : sans contrat dit, rien n'est promis. Le
    palier vendu à un client est une ligne de son contrat : il vient du dossier d'installation, jamais du code.
26. **D-1269-7** (`IA_ENVIRONNEMENT`, défaut `PRODUCTION`) — **[T]** CONFIRME : défaut fermé, l'essai ne monte pas sans le
    dire (arbitrages du 16/12, point 3, et du 17/12, point 10).

## STORY-1270 (modèle hébergé)
27. **D-1270-1** (modèle hébergé par défaut : `glm-5`, MIT, 8 cartes de 141 Go ; ou `qwen2.5-72b-instruct`, licence sous
    conditions, 2 cartes de 80 Go) — **[U], non tranché.** Le choix est d'abord celui d'un serveur : une dépense.
    Recommandation :
    - ne pas dimensionner le premier serveur pour `glm-5` : huit cartes de cette classe pour les premiers cabinets, c'est
      disproportionné ;
    - démarrer sur deux cartes de 80 Go, comparer sur de vrais cas (français, raisonnement fiscal, citation), décider
      ensuite ;
    - faire lire la « Qwen License Agreement » par le juriste avant toute mise en service (point J-3) ; s'il la refuse,
      prendre un modèle Apache-2.0 qui tient sur deux cartes ;
    - la fiche garde `glm-5` comme candidat de l'architecture, le défaut effectif reste de la configuration ; amender
      l'architecture et le plan revient à l'utilisateur.
    D'ici là : rien n'est acheté, rien n'est mis en service, aucun code ne change.
28. **D-1270-5** (seul l'essai est déclaré ; `cabinet/redaction-sourcee@1` hébergée rend son gabarit) — **[T]** CONFIRME.
    Raison : aucun texte libre d'un client ne sort de l'instance sans déclaration explicite (17/12, point 7). Déclarer
    une capacité réelle est un engagement envers les clients : geste de l'utilisateur, après le juriste (point J-1).

## Demande « av » (auth, FE-167)
29. **D-av-2** (collaborateur = `TENANT_USER` actif, ni `CLIENT_*` ni `CAB_ARCHIVISTE`) — **[T]** CONFIRME. Raison :
    l'archiviste n'a rien à faire dans les accès des clients (moindre privilège, comme D-am-k).
30. **D-av-5** (`GET /users` ouvert au collaborateur : nom et e-mail de ses collègues, ni téléphone, ni dernière
    connexion, ni comptes clients) — **[T]** CONFIRME. Raison : l'e-mail professionnel distingue deux homonymes d'un même
    cabinet ; le reste ne sert pas à l'écran. À prouver à la passe Docker : aucun compte client dans la réponse.

## Demande « au » (comptabilité, « ce qui manque au dossier »)
31. **D-au-1** (lecture par mois) — **[T]** CONFIRME. Raison : c'est le mois que le cabinet clôt, à côté des anomalies et
    des contrôles du même mois ; les factures illisibles couvrent l'exercice parce qu'un lot n'a pas de mois.
32. **D-au-5** (libellés pour le dirigeant) — **[T]** CONFIRME les trois phrases. Raison : elles disent quoi fournir, sans
    numéro de compte ni mot de métier. A vérifie sur l'écran qu'aucune ne dépasse à 360.
33. **D-au-6 (point neuf)** — une ligne gardée volontairement au 471 (`attenteAssumee`, comptabilité #77 de D) compte-t-elle
    encore dans « ce qui manque au dossier » ? — **[T] OUI.** Elle reste dans la liste tant que le compte d'attente
    n'est pas soldé ou que le point du contrôle `COMPTE_D_ATTENTE_NON_SOLDE` n'est pas expliqué. Raison :
    `attenteAssumee` permet de valider l'écriture, pas de savoir d'où vient l'argent ; un compte d'attente doit être
    soldé à la clôture, et seul le dirigeant peut répondre. Le cabinet garde la main : la liste de FE-167 est
    pré-cochée et modifiable, et un point expliqué ne manque plus. À faire par B (comptabilité #74) :
    - aucun changement de règle : `manques.service.ts` lit le contrôle et ne connaît pas `attenteAssumee` (lu dans
      `_wt-b-comptabilite-au`) ;
    - un test qui le prouve (471 gardé, non soldé ⇒ la ligne reste ; point expliqué ⇒ elle sort), à rejouer après #77 ;
    - une phrase au contrat (« ⚠ Contrats » du 22/12) et dans le manifeste, et un mot à A pour FE-167.

## FE-161 (dépréciations, piste des travaux d'inventaire)
34. **D-fe161-1** (piste lue avec `comptabilite:dossier:consulter`) — **[T]** CONFIRME. Raison : cette piste est
    l'historique de déclarations métier (barème, procédures, registre) que ce droit lit déjà au manifeste ; la chaîne
    d'audit reste sous `piste:consulter` (D-fe163-2). À prouver à la passe : la route n'est pas servie à un rôle `CLIENT_*`.
35. **D-fe161-2** (historique entier, daté) — **[T]** CONFIRME. Raison : un barème ou une procédure ne dépend pas d'un
    exercice ; le couper par exercice cacherait le changement qui explique un calcul.

## FE-163 (anomalies, aperçu de l'export)
36. **D-fe163-4** (`SANS_PIECE` : libellé « importée », règle inchangée) — **[T]** CONFIRME. Raison : une écriture saisie
    porte toujours sa pièce ; étendre la règle créerait des alertes qui ne peuvent pas arriver.
37. **D-fe163-5** (`PAIEMENT_PORTEFEUILLE_NEUF` en `A_VERIFIER`) — **[P]** CONFIRME. Raison : une règle dont le sens n'est
    pas validé ne passe pas « en premier » ; son détail dit ce qu'elle regarde. La fraude au bénéficiaire n'est pas
    couverte en 1.0 (la comptabilité ne tient pas le compte du tiers payé) : à dire dans la fiche, sans promesse.

## FE-162 (relevé de l'opérateur, manquant de caisse)
38. **D-fe162-1** (seul 831 s'ouvre en classe 8 pour un manquant) — **[P]** CONFIRME. Raison : un vol de caisse est une
    charge hors activités ordinaires ; ouvrir un seul compte garde le reste de la classe 8 fermé.
39. **D-fe162-3** (doublon probable refusé sans confirmation) — **[T]** CONFIRME : `ECRITURE_PROCHE_EXISTANTE` tant que
    `confirmees` ne cite pas la ligne. Raison : une écriture en double est plus coûteuse à retrouver qu'un clic de plus,
    et un blocage sec empêcherait deux opérations vraiment identiques le même jour.
40. **D-fe162-6** (frais en entier au 6317, sans taxe ventilée) — **[P]** CONFIRME. Raison : sans facture de l'opérateur,
    aucune taxe n'est déduite ; passer le total en charge ne crée aucun droit à déduction indu.

## Questions à poser

À l'expert-comptable :
- **EC-1** (Q-PO-1271-1) : la liste des champs lus sur une facture et un reçu, et les phrases de la lecture, sont-elles
  justes et complètes ?
- **EC-2** (Q-PO-1272-1) : les formules de la lettre de mission, du courrier au client, de la relance et de la note à
  l'OTR peuvent-elles être montrées telles quelles par un cabinet ? (note à l'OTR : avis d'un fiscaliste)
- **EC-3** (Q-PO-1273-2 et 4) : le barème du score (cinq variables à 20 points, seuils, minimum de trois variables,
  note ramenée à cent sur les variables évaluées) est-il défendable devant un associé ?
- **EC-4** (D-fe163-5) : l'anomalie « paiement depuis un portefeuille neuf » a-t-elle un sens quand elle regarde le compte
  du dossier qui paie ? Faut-il la garder, la reformuler ou la retirer ?
- **EC-5** (D-fe162-1) : un manquant de caisse par vol se passe-t-il au 831 en SYSCOHADA révisé (système normal et SMT),
  ou dans un compte de classe 6 selon le montant ou la répétition ? D'autres comptes de classe 8 sont-ils à ouvrir ?
- **EC-6** (D-fe162-6) : les frais d'un opérateur de monnaie électronique au Togo vont-ils en entier au 6317, ou une taxe
  (TAF, TVA) doit-elle être ventilée, et sur quelle pièce ?

Au juriste :
- **J-1** (Q-PO-1271-3, D-1270-5) : à quelles conditions (accord du cabinet, information de ses clients, accord de
  traitement, lieu d'hébergement) une pièce ou un texte libre peut-il partir vers un modèle hébergé par Money Vibes ?
- **J-2** (Q-PO-1273-1) : le score de santé du dossier d'une entreprise individuelle est-il un traitement « sur une
  personne » (profilage) au sens de la loi togolaise sur les données personnelles ?
- **J-3** (D-1270-1) : la « Qwen License Agreement » permet-elle de servir `qwen2.5-72b-instruct` à des cabinets payants,
  et quelles mentions impose-t-elle ?

À lever par une mesure : seuils 0,8 et 0,5 de la lecture (Q-PO-1271-5) ; seuils et latences des paliers (D-1269-1).

## Pour l'utilisateur
- **D-1270-1** : serveur et modèle hébergés (point 27). Recommandation : deux cartes de 80 Go d'abord, pas huit de 141 Go.
- **D-1271-14** : machine pour la preuve de vision si le poste ne la tient pas (point 1). Recommandation : location à l'heure.
- Gestes liés, non ouverts aujourd'hui : déclarer l'envoi hors instance d'une capacité réelle (points 5 et 28) ; inscrire
  l'empreinte d'un modèle (point 24) ; le palier inscrit au contrat de chaque client (point 25).

## Ajouts à reporter par B (aucun CHANGE)
1. `piece/lecture@1` non servie avant une vraie lecture ; preuve à retenter au lot 11 (point 1).
2. Fiche 1207 (D) : `DELAI_DEPASSE` se rejoue, il n'arrête pas le lot (point 2).
3. Paragraphe D-1272-18 à écrire dans la fiche 1272 (point 11).
4. Note à l'OTR relue par un fiscaliste (point 12).
5. Contrôle croisé du `dossierId` au port avant de servir `dossier/sante@1` (point 17).
6. Aucun devis ne cite un palier avant la mesure (point 22).
7. D-au-6 : test, phrase au contrat et au manifeste, mot à A (point 33).
8. Passe Docker : aucun compte client dans `GET /users` du collaborateur (point 30) ; piste des travaux non servie à
   un rôle client (point 34).
9. Fiche FE-163 : la fraude au bénéficiaire n'est pas couverte en 1.0 (point 37).

## Vérifications de B après lecture (22/12, session « Lot 10 du groupe B »)
- **Point 1 (D-1271-14)** : la ligne `piece/lecture@1` du pack cabinet est `EN_SERVICE` depuis `contrats-ia-v10` (plateforme
  `ce5ba64`, demande « at » de C). Elle est donc contraire à cet arbitrage : à remettre en `BIENTOT` par B, avec un mot à C
  (clause C11 de `comptabilite`). Ouvert.
- Les autres ajouts sont ouverts eux aussi ; ils entrent dans la story « reports des arbitrages » de B et dans les passes Docker.
