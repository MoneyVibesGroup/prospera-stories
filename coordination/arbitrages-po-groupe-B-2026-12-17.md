# Arbitrages du PO, groupe B : second lot (17/12, sous-agent Fable, consigne de l'utilisateur du 16/12)

Écartés comme techniques : D-1248-3 ; D-ak-2 sur le fond (voir le point 14).

## STORY-1247
1. D-1247-3 (NON_SOURCEE : état 200, rien de stocké, visible au registre) — CONFIRME. Ajout aux fiches 1249 et 1272 : pour une affirmation légale, l'écran affiche la mention « réponse non sourcée », jamais le texte.
2. D-1247-4 (en ligne, même le modèle hébergé par Money Vibes est « hors instance » pour la santé) — CONFIRME, PROVISOIRE. L'ouverture passera par un champ du pack du pays et une revue juridique (assurance, lot 11).
3. D-1247-6 (santé implicite ⇒ 422) — CHANGE.
   - Une détection implicite fait revenir au gabarit : mention « Rédigé sans modèle de langage », motifRepli SANTE_IMPLICITE, ligne REFUS_PASSERELLE au registre ; aucun octet ne part.
   - Le 422 SANTE_HORS_INSTANCE reste pour un champ classé santé (AD-27).
   - Le lexique fermé est confirmé.
   - Où : AC bloquant de 1272 ; plus tôt si B corrige 1247.
4. D-1247-7 (chiffre non sourcé ⇒ gabarit) — CONFIRME quand la capacité a un gabarit. CHANGE à la marge : une capacité sans gabarit (Copilot, FR-132) rend 422 CHIFFRE_NON_SOURCE (fiche 1272). Amender l'annexe B (« ou repli sur le gabarit ») revient à l'utilisateur.

## STORY-1268
5. D-1268-1 (fetch natif, sans le paquet openai nommé par AD-24) — CONFIRME. Écart de spine : AD-24 devrait dire « un client compatible OpenAI » ; l'amendement revient à l'utilisateur.
6. D-1268-2 (un modèle par service) — CONFIRME pour le lot 9. Le réglage `ia.passerelle.modele.<capacite>` devient un AC de 1271 (modèle de vision).
7. D-1268-4 (masquage dans la passerelle, seul TEXTE_LIBRE balayé) — CONFIRME pour le lot 9. CHANGE avant toute mise en ligne :
   - AC bloquant de 1270 : un champ TEXTE_LIBRE ne sort de l'instance que sur déclaration explicite du gabarit ou du pack ; sinon, repli sur le gabarit.
   - AC de 1271 : même règle pour les images de pièces.
   - La bibliothèque de plateforme reste au lot 11.
8. D-1268-7 (un gabarit est une « Règle », LANGAGE seulement si le modèle a écrit) — CONFIRME.

## STORY-1248
9. D-1248-4 (règles N0 dans les fiches) — CONFIRME pour la 1.0, PROVISOIRE. Aucune valeur réglementaire ni aucun seuil modifiable dans une fiche : ils viennent du module consommateur. Le passage en données de pack est une story de B, à nommer au lot 11.
10. D-1248-5 (capacités d'essai au catalogue) — CONFIRME, avec le refus de montage hors développement et recette (fiche 1269). Un client ne voit jamais une ligne essai/*.
11. D-1248-6 (RIEN_A_PROPOSER, rien au registre) — CONFIRME pour une règle N0. Fiche 1274 : dès qu'un modèle sert la capacité, cet état fait une ligne INVOCATION.
12. D-1248-7 (sans dossierId, proposition visible par droit seul) — CHANGE.
    - La fiche de capacité déclare sa portée, DOSSIER ou ORGANISATION.
    - Portée DOSSIER sans dossierId : 422.
    - Portée ORGANISATION : visible seulement par qui voit tout le portefeuille (CAB_ASSOCIE).
    - Où : correctif de 1248 (contrats ia et ia-service), avant la gate e2e de FE-181. D passe déjà dossierId.
13. D-1248-8 (le pack s'applique dès qu'un de ses modules est en service ; lignes « bientôt ») — CONFIRME. Libellé PROVISOIRE : « Bientôt » seul, sans date ni promesse. A le vérifie sur le bouton.

## Journal de B
14. D-ak-2 (borne du jeton = union des catalogues + 4, aujourd'hui 54) — CONFIRME pour le lot 9. Le vrai rempart est MAX_JETON_OCTETS (3584). Story de B au lot 10 : regrouper par famille ou lire /moi/droits.
15. D-am-k (ia:capacite:consulter à CAB_ASSOCIE et CAB_COLLABORATEUR) — CONFIRME. L'archiviste n'a rien. DIST_DG et DIST_ADMIN n'ont rien jusqu'à la story qui sert l'IA du distributeur ; elle l'ouvrira au DG.

Pour l'utilisateur : deux amendements de documents validés (annexe B, point 4 ; AD-24, point 5).
