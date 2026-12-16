# Story FE-118-complements : Compléments 1.0 du régime dérogatoire — la zone d'implantation et les conditions de maintien

Status: ready-for-dev côté écran — maquette validée par Claude (groupe A) par délégation de l'utilisateur, le 16/12/2026 (paquet 2 de A). Backend : à faire
(C : paquet zone franche STORY-1284, régime dérogatoire de balance-service).
Fiche écrite le 16/12/2026 par le groupe A, sur les décisions de l'utilisateur du 16/12/2026
(`_passation-groupe-A/arbitrages-fable-2026-12-16.md`, « Décisions de l'utilisateur »), en complément de FE-118 (done).

**Epic :** FE-EPIC-008 (dossiers clients) · **Points :** 5 · **Lot :** 10 · **App :** `prospera-frontend-expert-comptable`
**Rempart :** 2 (référentiel tenu) · **Pennylane :** aucun
**Backend d'appui :** STORY-1284 (C : paquet zone franche, paliers de la loi 2011-18 par zone, seuils des conditions) ;
régime dérogatoire de `balance-service` (C : `GET …/fiscal/regime-derogatoire`, livré avec FE-118, à étendre) ;
`dossier-service` (axes datés, STORY-496 : la zone devient un attribut du régime déclaré).

## Ce qui change
1. **Zone d'implantation** (I à V), attribut du régime, **zone I par défaut** (aucune zone déclarée). Elle fixe les
   paliers servis par le paquet : art. 21 (zone I) : IS à 0 % pendant 5 ans, 8 % de la 6e à la 10e année, 10 % de la
   11e à la 20e, 20 % ensuite ; art. 22 : exonération de 10 ans en zones II et III, 15 ans en zones IV et V. Remplace
   D-901-6 du 14/11 (10 ans à 0 %, puis 15 %).
2. **Année d'exploitation** : l'exercice de l'agrément compte comme l'année 1 (arbitrage de Fable, loi 2011-18 art. 21).
3. **Conditions de maintien**, suivies dès la 1.0 (décision de l'utilisateur, contre l'avis de Fable) : export de
   toute la production (art. 8) ; vente locale jusqu'à 30 % sur autorisation (art. 28), avec la part déclarée et
   l'autorisation datées « par Prénom Nom » ; mise en demeure puis retrait (art. 35). C'est une **information pour le
   cabinet** : rien n'est retiré automatiquement, le retrait reste un acte humain daté.

## Critères d'acceptation
- AC-1 : la zone se choisit (I à V) et s'enregistre « le … par Prénom Nom » ; sans zone déclarée, l'écran dit « zone I
  par défaut ».
- AC-2 : l'écran montre l'année d'exploitation, le taux de l'année et le palier suivant (taux, exercice, année), chacun
  avec son article ; la frise des paliers marque « vous êtes ici ». Aucun palier n'est écrit au front.
- AC-3 : les conditions portent un état servi : respecté, à surveiller (part locale qui approche 30 % : seuil d'alerte
  du paquet, 25 % dans l'exemple), autorisation manquante, au-delà de 30 %, mise en demeure reçue, agrément retiré.
- AC-4 : la part locale, l'autorisation, la mise en demeure et le retrait s'enregistrent par un administrateur, datés
  et signés ; le collaborateur lit tout (lecture seule dite en phrase).
- AC-5 : une mise en demeure ne retire rien ; le retrait n'est enregistré que par un humain, avec la référence de la
  décision ; son effet sur l'impôt (date d'effet, reprise éventuelle) se saisit avec elle, Prospera ne le déduit pas.
- AC-6 : à 360 px, la frise passe sur deux colonnes et les conditions en cartes (`table.tbl.ins-pile`).

## Maquette (paquet 2 du lot 9 de A, 16/12/2026)
`prototypes/prospera-prototype.html`, vue « Espace applicatif » : Atelier › Impôts et taxes › « Régime dérogatoire »,
sous le panneau du lot 7, bloc `[data-a9="zf118"]`, dossier Agro-export Kpalimé (agrément n° ZF/2021/0042 du
15/03/2021, exercice 2025 = année 5). Zone I : 0 % (art. 21), 8 % dès l'exercice 2026 (année 6) ; zone II : 10 %
dès 2031 ; zone IV : 10 % dès 2036. Variantes : respectées (part locale 12 %), à surveiller (27 %), autorisation
manquante (8 % sans autorisation), mise en demeure reçue (34 %, le 02/12/2026), retrait (notifié le 11/12/2026,
enregistré le 12/12/2026 par Awa Diallo), chargement, erreur ; collaborateur en lecture seule. Données
`#lot9aData.zf` (`prototypes/exemples/generer-lot9-a.py`, paliers et états vérifiés par assertions).

**Maquette validée :** maquette validée par Claude (groupe A) par délégation de l'utilisateur, le 16/12/2026 (paquet 2).

## Écarts de backend, à corriger à la source dans cette story
1. **Paquet zone franche (STORY-1284, C)** : publier les paliers par zone (art. 21 et 22), la suite des paliers après
   l'exonération de l'art. 22 (10 % puis 20 % dans la maquette : à valider par un fiscaliste), le seuil de 30 % et le
   seuil d'alerte ; revoir le « 80 % exporté » du paquet (art. 8, 28 et 35).
2. **Régime dérogatoire de balance-service (C)** : servir la zone, l'année d'exploitation (corriger
   `calculerAnneeExploitation` : l'exercice de l'agrément est l'année 1), le palier de l'année et le suivant ; servir
   l'état des conditions de maintien et les actes datés (part déclarée, autorisation, mise en demeure, retrait).
3. **dossier-service** : la zone, attribut du régime déclaré sur l'axe (STORY-496) ; un retrait daté distinct de la
   décision `AUCUN`.
4. **FE-116 et FE-118** : leurs chiffres (frise du lot 7, impôts d'Agro-export Kpalimé et de Brasserie Sika Lomé) sont
   repris aux paliers de la loi à la livraison (A).
