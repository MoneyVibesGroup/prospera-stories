# Amendement du 2026-12-25 — l'IA conseille à partir de l'historique, elle ne décide jamais

**Statut : ✅ VALIDÉ par le PO le 2026-12-25** (« c'est possible en analysant l'historique et en regroupant avec les mêmes cas dans le passé » ; « même chose pour les factures et tout ça, où avec l'historique il peut conseiller mais pas prendre de décision »). Il s'applique à `prd.md` : en cas d'écart, **cet amendement fait foi**. Le reste du PRD n'est pas réécrit.

**Modifie :** FR-11 (garde-fou corporel), FR-10 (usage « comparaison au portefeuille »), §5.5 et §5.6. **Moteur :** PRD IA commune, FR-20 (capacité interdite de proposer un montant), sa boucle locale et sa boucle commune.

---

## 1. Corporel : un contrôle de cohérence après le calcul humain — modifie FR-11 et §5.6

- **Avant le calcul humain : rien.** Ni montant, ni fourchette, ni médiane, ni comparable, ni écart en pourcentage. La règle de FR-11 reste entière à ce stade : le barème est un calcul poste par poste fait par un humain (loi n° 2019-014, art. 27).
- **Après le calcul humain** (tous les postes saisis par le gestionnaire ; avis du médecin-conseil quand la mission en prévoit un), Prospera compare le total aux **cas semblables du passé de la compagnie** : même tranche d'âge, taux d'IPP proche, mêmes postes, même situation familiale et professionnelle.
- Il affiche le **nombre de cas**, leur période, l'**écart du total à leur médiane**, les **postes en écart**, et la **liste anonymisée** (numéro de dossier, année, IPP, postes, total).
- **L'écart n'est jamais une consigne.** Aucun champ n'est pré-rempli ni modifié. Le gestionnaire garde son montant ou le corrige. Un **écart fort** (paramètre ; défaut **25 %**) demande un motif. Le motif et l'écart sont tracés et servent à l'apprentissage (FR-12).
- **Moins de 5 cas semblables** : « pas assez de cas comparables », aucun chiffre.
- **Destinataires :** gestionnaire corporel, responsable, directeur technique, comité. **Jamais** l'accueil, la numérisation ni le comptable.
- **Médecin-conseil :** aucun montant. Il peut voir les **taux d'IPP** de cas aux lésions semblables, à titre de repère (**J-49**).
- **J-49 (à confirmer par un juriste)** : licéité de la comparaison a posteriori au regard de l'art. 27 de la loi n° 2019-014, des art. 258 à 266 du Code CIMA et de l'égalité entre victimes ; affichage d'un repère d'IPP au médecin-conseil. Défaut appliqué : la comparaison est **paramétrable et désactivable** par la compagnie.

**Testable :** sur un dossier corporel sans calcul complet, chaque usage de l'IA est appelé et aucun ne rend de montant, de fourchette ni de médiane ; le serveur refuse la demande de comparaison. Après le calcul, la réponse porte le nombre de cas et leur liste ; avec 4 cas, elle ne porte aucun chiffre ; un profil non destinataire reçoit un refus.

## 2. Tout montant présenté à la compagnie reçoit un conseil — modifie FR-10, §5.5 et §5.6

| Montant présenté | Comparé à | Destinataires |
|---|---|---|
| Facture du garage après réparation | devis accepté (lignes ajoutées ou augmentées) ; prix habituels de ce garage et des autres | gestionnaire, responsable |
| Facture d'hôpital, de clinique ou de pharmacie | mêmes actes dans les factures passées ; doublon d'une facture déjà réglée ; aucun diagnostic hors des personnes autorisées | gestionnaire corporel ; médecin-conseil (les actes, sans montant) ; jamais l'accueil ni la numérisation |
| Note d'honoraires d'expert ou de cabinet | barème convenu ; notes passées pour des missions semblables ; note déjà reçue pour la même mission | responsable, gestionnaire, comptable (lecture) |
| Facture d'avocat, d'huissier ou de dépanneur | montant habituel pour le même acte | gestionnaire, recours |
| Provision d'ouverture et révisions | charge finale des dossiers semblables clos | gestionnaire, directeur technique ; en corporel, seulement après saisie humaine (§1) |
| Offre de l'assureur adverse | taux obtenus dans les recours semblables contre cette compagnie | gestionnaire recours |
| Délais d'un prestataire | délai habituel de ce garage, de cet expert ou de cet hôpital | responsable |

- **Un conseil n'est ni un refus ni un blocage.** Le paiement reste hors de l'IA ; le module Paiement peut être éteint.
- **Seuil minimal de 5 cas** ; en dessous, « pas assez de cas comparables ».
- **Chaque conseil cite ses cas**, avec la liste anonymisée.
- **Le motif d'écart n'est demandé que pour un conseil marqué « écart fort »** (seuil paramétrable).
- La règle FR-11 « aucune proposition de montant » reste entière pour le **préjudice corporel** (postes du barème, offre). Comparer une **facture reçue** ou une **note d'honoraires** d'un dossier corporel n'est pas évaluer le préjudice.

**Testable :** une facture dont deux lignes manquent au devis les nomme ; une note déjà reçue pour la même mission est signalée ; aucune de ces alertes ne change un statut ni n'empêche un acte.

## 3. L'apprentissage se voit — précise FR-12

- Accepter, **modifier** ou **rejeter** une proposition est enregistré ; l'écran dit « écart noté ».
- Une page « Ce que l'IA a appris », pour l'administrateur et le contrôle : par usage, parts acceptée, modifiée et rejetée sur trois mois, corrections les plus fréquentes, rapport mensuel, **version candidate** promue ou retirée par l'administrateur. Elle n'est promue que si elle bat la version en place sans régresser sur l'équité.
- **Rien ne se met à jour seul.** L'envoi d'écarts anonymisés demande le consentement de la compagnie ; aucune donnée nominative ni médicale ne sort.

## 4. Ce qui ne change pas

Aucune décision automatique ; chaque information sourcée ; l'IA n'est jamais bloquante ; un signal n'est pas une accusation ; module IA décoché, chaque emplacement le dit et chaque parcours reste faisable à la main (FR-20) ; rien sur la voix.

**Stories :** à écrire avec l'EPIC de l'IA de l'assurance ; aucune à ce jour. **Maquette :** `prototypes/prospera-assurance-prototype.html` montre ces règles sur des données fictives.
