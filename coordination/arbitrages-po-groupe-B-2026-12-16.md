# Arbitrages du PO, groupe B : premier lot (16/12, sous-agent Fable, consigne de l'utilisateur du 16/12)

Points écartés comme purement techniques (16) : D-1245-2, 3, 5, 6, 7, 8 ; D-1246-1, 2, 3, 10, 11, 12 ; D-1113-2 ;
D-955-2 ; ADR 938 ; demande → D de STORY-1198.

## STORY-1245 et 1246
1. **D-1245-1 et D-1246-4** (garde de l'état publié reportée à 1248) — CONFIRME, sous condition. À écrire dans la fiche
   1248 : la garde `IA_NOT_ENTITLED` est un AC bloquant. Aucune capacité métier (1249 et suivantes) ne fusionne avant elle.
2. **D-1245-4** (`INTROUVABLE` 404 identique pour « autre organisation » et « rien ici ») — CONFIRME.
3. **D-1246-5** (capacité d'essai sous `IA_CAPACITE_ESSAI`) — CONFIRME, avec un ajout à la fiche 1269 : refuser le montage
   si la valeur est `ACTIVE` hors développement et recette.
4. **D-1246-6** (droits par `droitRequis`, refus rendu 404) — CONFIRME, avec deux ajouts :
   - `ia:registre:lire` va à l'associé du cabinet et au DG du distributeur (règle de D-1131-5), pas à `DIST_ADMIN` ;
   - FE-181 AC-6 attend que le serveur limite la file aux dossiers du collaborateur. Si le code ne le fait pas, c'est un
     AC de 1248, à livrer avant la gate e2e de FE-181.
5. **D-1246-7** (chiffrement par champ et clé par organisation reportés) — CONFIRME, sous condition. Aucune donnée
   personnelle n'entre au registre sans chiffrement : la première capacité qui en porte l'a en AC bloquant. La
   protection par rôle MongoDB reste en 1269.
6. **D-1246-8 et 9** (contexte brut 7 j, expiration 30 j, grâce 300 s, plafond 10 s) — CONFIRME, valeurs provisoires
   (calibrage, validation juridique de la durée de conservation). CHANGE : la fiche cite les noms canoniques de
   `prd.md` (`ia.proposition.expiration_jours`, `ia.reponse.delai_max_s`, `ia.registre.contexte_brut_jours`), les autres
   noms en alias. La purge de tout contexte brut à 7 jours est gardée.
7. **D-1246-13** (`AUTO`, `AUTO_SOUS_MANDAT` refusés sur `JURIDIQUE_OU_FINANCIER` ; une catégorie non déclarée vaut
   `JURIDIQUE_OU_FINANCIER`) — CONFIRME.
8. **D-1246-14** (`NON_SOURCEE` reportée à 1247) — CONFIRME, sous condition : aucune capacité de famille `ANALYSE` n'est
   servie avant 1247.
9. **D-1246-15** (file triée par `expireLe` puis `id`, 50 par défaut, 100 au plus, `total`, aucune route de décision
   dans `ia`) — CONFIRME. Aucun tri par montant ou par dossier en 1.0.

## Journal de B, « Questions à l'utilisateur ou au PO »
10. **Q-B-L8-6** — CONFIRME : les deux droits `…:publier` restent à `PLATFORM_ADMIN` seul. Question à clore. (Note de
    la session de groupe : depuis « aj », auth #75, il y a trois droits `…:publier` et la borne du jeton est à 46.)
11. **Q-B-L8-5** — CONFIRME : la version `1` garde trois finalités ; « Repères sectoriels » fera la version `2` avec
    1255. PROVISOIRE : le texte des clauses attend la validation juridique.
12. **Q-B-L8-4** — CHANGE : une période payée suit le module. L'échéance soldée le note « acquis » sans le rouvrir, et
    la réinstallation reprend le terme payé. Story de B à nommer au lot 10 (catalogue) ; le défaut reste en place d'ici
    là. PROVISOIRE tant que les conditions commerciales ne sont pas signées.
13. **Q-B-L8-3** — valeur PROVISOIRE maintenue : 4 processeurs, 16 Gio, 200 Gio, `provisoire: true`. Un test au volume
    avant S10 (29/01) lève seul le drapeau.
14. **Q-B-L8-2** (`zone-franche-togo@1.1`) — geste réservé à l'utilisateur. PROVISOIRE : rien n'est octroyé, `@1.0`
    reste servie. La question reste ouverte.
15. **Q-B-L8-1** — tranchée par le plan du lot 9 (AP-50, 52, 53 après 1265 → 1267). 1267 est servie côté B (« aj »).
    Question à clore.
16. **D-1131-5** — CONFIRME : l'export revient à l'associé et au DG, pas à `DIST_ADMIN`. À clore.
17. **D-1137-3** — CONFIRME la voie (a), un seul geste. La voie (b) est hors 1.0.
18. **D-1128-11** — geste réservé à l'utilisateur (§6 des règles). La ligne reste, PROVISOIRE.
19. **D-1103-1** — CONFIRME D (modèle et consommateur dans `prospera-expert-comptable`). À clore.
20. **D-960-10** — CONFIRME : l'annexe B du PRD fait foi ; le manifeste se réaligne avec la story du module.
21. **D-960-12** — CONFIRME : aucun rôle par défaut au distributeur (moindre privilège).
22. **D-973-2, 5, 6** (SMT) — CONFIRME les trois.
23. **D-974-8** — CONFIRME jusqu'au rejeu du dossier d'installation (FR-8).
24. **Passation d'auth, « sans rôle métier »** — CHANGE : l'API d'administration rend le rôle effectif. Petite story
    de B au lot 10. (Note de la session de groupe : c'est l'objet de STORY-1278, déjà au plan, lot 10, n° 12.)
25. **Réglages GitHub** (« Rebase and merge » seul) — geste réservé à l'utilisateur. PROVISOIRE : fusion en rebase par
    discipline.

## « Demandes aux autres groupes », décision attendue
26. **→ C, STORY-1142, D-1142-8** (table de passage de la liasse) — CHANGE : le texte de l'Acte uniforme prime.
    Correction de C, accusé de réception du 16/12 : `syscohada-revise@2.5` est déjà publiée (STORY-1227, `e6a01d5`,
    08/12 ; 2393, 2394, 2395 en `AL`, 233 en `AK`). Le changement ira donc dans une **@2.6**, portée par C dans
    `bilan-service` (assets du référentiel), après la fusion de 1233 et 1234.
    - 2393 passe en `AK`, avec 233, dans la `@2.6` ; rien de ce qui est déjà produit ne bouge.
    - 2394 et 2395 : Fable les cite de mémoire, sans vérification (`AL` et non `AK`). Ils restent en `AL` si le tableau
      de correspondance du texte le confirme ; C vérifie avant de publier la `@2.6`.
    - 687 reste « hors texte » et en `RN`.
