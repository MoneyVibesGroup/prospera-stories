#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lot 9 de A : les chiffres des maquettes (données de #lot9aData), dans la vue « Espace applicatif ».

Paquet 1 :
  - FE-181 (P4) : la file « à valider aujourd'hui » servie par STORY-1246 (forme de `proposition.schema.json` @1) ;
  - FE-182 (P6, P3) : la trésorerie à 13 semaines et les dossiers fragiles (STORY-1252), l'impact d'une mesure avec ses
    courriers prêts (STORY-1253), le bilan en langage clair, sourcé (STORY-1254) ;
  - FE-183 (P8, R6) : le code NAEMA facultatif et le consentement aux repères (STORY-1239, STORY-1255) ;
  - FE-102 (P7, R2) : le statut du paquet fiscal, section par section, et le texte de la garantie (STORY-1243).

Organisations, personnes, montants et mesures sont FICTIFS (démonstration). Le script s'arrête si :
  - une écriture proposée n'est pas équilibrée, ou si sa TVA n'est pas son taux appliqué à la base ;
  - un lettrage proposé n'apparie pas deux montants égaux ;
  - un solde de trésorerie n'est pas le solde précédent + encaissements - décaissements ; si « plus bas » ou « passe
    sous zéro » ne sont pas ceux de la série ; si un dossier dit « fragile » ne porte aucune raison ;
  - l'impact d'une mesure ne retrouve pas la somme des dossiers concernés ;
  - une phrase du bilan en langage clair cite un chiffre qui n'est pas celui de sa source, ou un pourcentage mal arrondi ;
  - une proposition n'a pas de provenance, ou une proposition « Règle » n'a pas de règle citée.

Usage : python -I generer-lot9-a.py [--ecrire chemin-du-prototype]  -> JSON sur la sortie standard, ou réécrit
le contenu de <script type="application/json" id="lot9aData"> dans le prototype.
"""
import datetime as dt
import json
import re
import sys

sys.dont_write_bytecode = True
AUJ = dt.date(2026, 12, 15)
CAB = "Cabinet Diallo & Associés"


def stop(msg):
    sys.stderr.write("ARRÊT : " + msg + "\n")
    sys.exit(1)


def f(n):
    s = "{:,}".format(abs(int(n))).replace(",", " ")
    return ("−" if n < 0 else "") + s


# ───────────────────────── FE-181 : la file « à valider » ─────────────────────────
def ecriture(lignes):
    d = sum(l[2] for l in lignes)
    c = sum(l[3] for l in lignes)
    if d != c:
        stop("écriture non équilibrée : %s / %s" % (d, c))
    return {"lignes": [{"compte": l[0], "libelle": l[1], "debit": l[2], "credit": l[3]} for l in lignes], "total": d}


HT, TVA = 1250000, 18
if HT * TVA // 100 != 225000:
    stop("TVA de la facture SOTOCO")
PROPS = [
    {"id": "p-7f3a", "dossier": "Ets Kossi Distribution", "dossierId": "kossi", "charge": "kofi", "module": "Atelier › Écritures proposées",
     "type": "Écriture proposée", "capacite": "comptabilite/ecriture-depuis-piece@1", "origine": "REGLE", "effet": "JURIDIQUE_OU_FINANCIER",
     "titre": "Facture SOTOCO n° 2219 du 08/12/2026 : achats de marchandises",
     "contenu": ecriture([["601", "Achats de marchandises", HT, 0], ["4452", "TVA récupérable sur achats", HT * TVA // 100, 0], ["401", "Fournisseur SOTOCO", 0, HT + HT * TVA // 100]]),
     "regle": {"code": "R-07", "libelle": "fournisseur SOTOCO → 601 (règle d'affectation du dossier, posée le 02/11/2026 par Kofi Santos)"},
     "sources": ["pièce lue : IMG_0612.jpg (déposée par le client le 12/12/2026)"], "version": "regles-affectation@3", "calculeLe": "2026-12-15T07:12", "expireLe": "2026-12-18",
     "effetTexte": "Accepter inscrit l'écriture au brouillard du dossier. Elle n'est validée qu'à la clôture du mois, par un humain."},
    {"id": "p-7f41", "dossier": "Ets Kossi Distribution", "dossierId": "kossi", "charge": "kofi", "module": "Atelier › Rapprochement",
     "type": "Lettrage proposé", "capacite": "comptabilite/lettrage@1", "origine": "REGLE", "effet": "NON_ENGAGEANT",
     "titre": "Facture FV-2026-311 (Supérette Bè) et encaissement Flooz du 10/12/2026",
     "contenu": {"paires": [["411 Supérette Bè · FV-2026-311 du 28/11/2026", 2360000], ["Flooz · encaissement du 10/12/2026, réf. FV311", 2360000]]},
     "regle": {"code": "L-01", "libelle": "même montant et référence de la facture dans le libellé du paiement"},
     "sources": ["relevé Flooz du 14/12/2026", "facture FV-2026-311"], "version": "lettrage@1", "calculeLe": "2026-12-15T07:12", "expireLe": "2026-12-22",
     "effetTexte": "Accepter lettre la facture : elle sort des impayés du client."},
    {"id": "p-7f52", "dossier": "Pharmacie du Golfe", "dossierId": "golfe", "charge": "fatou", "module": "Atelier › Rattachement",
     "type": "Rattachement d'un compte", "capacite": "balance/rattachement-compte@1", "origine": "MODELE", "effet": "JURIDIQUE_OU_FINANCIER", "confiance": 0.86,
     "titre": "Compte 6058 « Achats divers officine », inconnu de la table de passage",
     "contenu": {"compte": "6058", "poste": "RA · Achats de marchandises", "autres": ["RC · Achats de matières premières", "RE · Autres achats"]},
     "facteurs": ["libellé proche des comptes 601 du dossier", "contrepartie : fournisseurs de médicaments (401)", "montants comparables à ceux du 601 en 2024"],
     "sources": ["balance 2025 importée le 11/12/2026", "balance 2024 validée"], "version": "rattachement@1.2", "calculeLe": "2026-12-14T22:40", "expireLe": "2026-12-19",
     "effetTexte": "Accepter range le compte sur ce poste de la liasse, pour ce dossier."},
    {"id": "p-7f60", "dossier": "Menuiserie Togblé", "dossierId": "togble", "charge": "kofi", "module": "Atelier › Contrôle de la balance",
     "type": "Contrôle de balance", "capacite": "balance/controle-explique@1", "origine": "REGLE", "effet": "NON_ENGAGEANT",
     "titre": "Le compte 6226 « Honoraires » a doublé : 1 840 000 F contre 910 000 F en 2024",
     "contenu": {"pistes": ["deux écritures du 30/09/2026 de 465 000 F portent la même pièce (HON-0412) : doublon possible", "honoraires d'un avocat pour un litige client (pièce HON-0398)", "une facture de 2024 reçue en 2025 (pièce HON-0377)"]},
     "regle": {"code": "C-14", "libelle": "un compte de charges qui varie de plus de 50 % et de plus de 500 000 F est expliqué"},
     "sources": ["balance 2025 au 30/11/2026", "grand livre du 6226"], "version": "controles@2", "calculeLe": "2026-12-15T07:13", "expireLe": "2026-12-29",
     "effetTexte": "Accepter garde le contrôle dans le dossier de révision, avec vos pistes."},
    {"id": "p-7f66", "dossier": "Ets Kossi Distribution", "dossierId": "kossi", "charge": "kofi", "module": "Atelier › Rapprochement",
     "type": "Imputation proposée", "capacite": "comptabilite/imputation@1", "origine": "MODELE", "effet": "JURIDIQUE_OU_FINANCIER", "confiance": 0.91,
     "titre": "Orabank, virement reçu le 12/12/2026 « VIR PHARMA GOLFE » : 850 000 F",
     "contenu": ecriture([["521", "Orabank", 850000, 0], ["411", "Client Pharmacie du Golfe", 0, 850000]]),
     "facteurs": ["libellé du virement : nom du client", "une facture ouverte de 850 000 F (FV-2026-298)", "ce client paie par virement Orabank depuis 2024"],
     "sources": ["relevé Orabank du 14/12/2026"], "version": "imputation@1.0", "calculeLe": "2026-12-15T07:12", "expireLe": "2026-12-18",
     "effetTexte": "Accepter inscrit l'écriture au brouillard du dossier."},
    {"id": "p-7f70", "dossier": "Boulangerie Tokoin", "dossierId": "tokoin", "charge": "kofi", "module": "Atelier › Écritures récurrentes",
     "type": "Écriture récurrente", "capacite": "comptabilite/recurrente@1", "origine": "REGLE", "effet": "JURIDIQUE_OU_FINANCIER",
     "titre": "Loyer du fournil, décembre 2026",
     "contenu": ecriture([["6222", "Locations de bâtiments", 350000, 0], ["401", "Bailleur M. Agbeko", 0, 350000]]),
     "regle": {"code": "REC-03", "libelle": "écriture récurrente « Loyer du fournil », chaque 1er du mois, posée le 04/09/2026 par Kofi Santos"},
     "sources": ["bail du 01/03/2024 (archives du client)"], "version": "recurrentes@1", "calculeLe": "2026-12-01T06:00", "expireLe": "2026-12-31",
     "effetTexte": "Accepter inscrit l'écriture au brouillard du dossier."},
    {"id": "p-7f7c", "dossier": "Pharmacie du Golfe", "dossierId": "golfe", "charge": "fatou", "module": "Mission et factures",
     "type": "Courrier à relire", "capacite": "cabinet/redaction-relance@1", "origine": "LANGAGE", "effet": "NON_ENGAGEANT",
     "titre": "Relance d'honoraires : facture HON-2026-118 de 450 000 F, échue le 30/11/2026",
     "contenu": {"phrases": [["Madame, nous n'avons pas encore reçu le règlement de notre facture HON-2026-118 du 31/10/2026, de 450 000 F, échue le 30/11/2026.", "facture HON-2026-118"], ["Conformément à l'article 4 de notre lettre de mission, nos honoraires sont payables à 30 jours.", "lettre de mission du 02/01/2026, art. 4"], ["Nous vous remercions de procéder au règlement, ou de nous dire si un point de la facture vous pose question.", None]]},
     "sources": ["facture HON-2026-118", "lettre de mission du 02/01/2026"], "version": "redaction@1 · modèle qwen2.5:3b", "calculeLe": "2026-12-15T07:20", "expireLe": "2026-12-20",
     "effetTexte": "Accepter range le brouillon dans « Mission et factures ». Rien ne part sans votre envoi."},
    {"id": "p-7f88", "dossier": "Boutique Adjo", "dossierId": "adjo", "charge": "fatou", "module": "Veille du portefeuille",
     "type": "Dossier fragile", "capacite": "cabinet/tresorerie-13-semaines@1", "origine": "REGLE", "effet": "NON_ENGAGEANT",
     "titre": "La trésorerie prévue passe sous zéro la semaine du 28/12/2026",
     "contenu": {"pistes": ["prévenir la dirigeante et proposer un plan de trésorerie", "relancer les deux clients en retard (310 000 F)"]},
     "regle": {"code": "T-02", "libelle": "solde prévu négatif dans les 13 semaines"},
     "sources": ["relevés Moov Money des 12 dernières semaines", "échéances connues du dossier"], "version": "tresorerie@1", "calculeLe": "2026-12-15T06:30", "expireLe": "2026-12-22",
     "effetTexte": "Accepter prépare un courrier à la dirigeante, à relire. Rien ne part sans votre envoi."},
]
for p in PROPS:
    if p["origine"] == "REGLE" and not p.get("regle"):
        stop("proposition « Règle » sans règle citée : " + p["id"])
    if p["origine"] == "MODELE" and not (p.get("facteurs") and p.get("confiance")):
        stop("proposition « IA » sans facteurs ni confiance : " + p["id"])
    if p["origine"] == "LANGAGE" and not p.get("sources"):
        stop("brouillon sans source : " + p["id"])
    if p["type"] == "Lettrage proposé":
        a, b = p["contenu"]["paires"]
        if a[1] != b[1]:
            stop("lettrage de montants différents")
PROPS.sort(key=lambda p: (p["expireLe"], p["id"]))
MOTIFS = ["Mauvais compte ou mauvais poste", "Pièce mal lue", "Doublon", "Déjà traité autrement", "Autre raison (dite au fil du dossier)"]

# ───────────────────────── FE-182 : trésorerie à 13 semaines (STORY-1252) ─────────────────────────
LUNDIS = [dt.date(2026, 12, 14) + dt.timedelta(weeks=i) for i in range(13)]


def serie(nom, ident, charge, depart, enc, dec, niveau, raisons, donnees):
    if len(enc) != 13 or len(dec) != 13:
        stop("13 semaines : " + nom)
    s, sem = depart, []
    for i in range(13):
        s = s + enc[i] - dec[i]
        sem.append({"lundi": LUNDIS[i].isoformat(), "enc": enc[i], "dec": dec[i], "solde": s})
    bas = min(sem, key=lambda w: w["solde"])
    neg = next((i + 1 for i, w in enumerate(sem) if w["solde"] < 0), None)
    if niveau == "fragile" and not raisons:
        stop("dossier fragile sans raison : " + nom)
    if neg and niveau != "fragile":
        stop("solde négatif sans le verdict « fragile » : " + nom)
    return {"dossier": nom, "dossierId": ident, "charge": charge, "aujourdhui": depart, "semaines": sem, "plusBas": {"lundi": bas["lundi"], "solde": bas["solde"]},
            "sousZero": ({"semaine": neg, "lundi": sem[neg - 1]["lundi"]} if neg else None), "niveau": niveau, "raisons": raisons,
            "provenance": {"regle": "T-01", "libelle": "encaissements et décaissements des 12 dernières semaines, plus les échéances connues (factures ouvertes, paie, CNSS, TVA, loyers, emprunts)", "version": "tresorerie@1", "calculeLe": "2026-12-15T06:30", "donnees": donnees}}


M = 1000
TRESO = [
    serie("Ets Kossi Distribution", "kossi", "kofi", 8450 * M,
          [4200 * M, 3900 * M, 2100 * M, 3600 * M, 4000 * M, 4400 * M, 3800 * M, 4100 * M, 4300 * M, 3900 * M, 4000 * M, 4200 * M, 4500 * M],
          [3100 * M, 5800 * M, 2400 * M, 4900 * M, 3300 * M, 3600 * M, 5200 * M, 3400 * M, 4600 * M, 3200 * M, 3500 * M, 5100 * M, 3300 * M],
          "sain", [], ["relevés Orabank et Flooz au 14/12/2026", "14 factures clients ouvertes", "paie, CNSS, TVA, loyer"]),
    serie("Pharmacie du Golfe", "golfe", "fatou", 3120 * M,
          [2500 * M, 2600 * M, 2100 * M, 2400 * M, 2500 * M, 2600 * M, 2500 * M, 2400 * M, 2600 * M, 2500 * M, 2500 * M, 2600 * M, 2500 * M],
          [2300 * M, 2900 * M, 2000 * M, 2500 * M, 3900 * M, 2300 * M, 2600 * M, 2400 * M, 2500 * M, 2300 * M, 2600 * M, 2700 * M, 2400 * M],
          "surveiller", [["T-03", "le plus bas niveau prévu (semaine du 11/01/2027) couvre moins d'un mois de charges fixes"]], ["relevés Ecobank au 14/12/2026", "commandes grossiste", "paie, CNSS, loyer"]),
    serie("Menuiserie Togblé", "togble", "kofi", 1260 * M,
          [600 * M, 400 * M, 200 * M, 500 * M, 600 * M, 300 * M, 500 * M, 600 * M, 400 * M, 700 * M, 500 * M, 600 * M, 600 * M],
          [500 * M, 900 * M, 300 * M, 600 * M, 500 * M, 1400 * M, 500 * M, 600 * M, 900 * M, 500 * M, 600 * M, 1000 * M, 500 * M],
          "fragile", [["T-02", "la trésorerie prévue passe sous zéro la semaine du 18/01/2027 (paie, TVA et bois de janvier la même semaine)"], ["C-05", "créances clients de plus de 90 jours : 2 140 000 F, sur trois clients"]],
          ["relevés UTB au 14/12/2026", "6 factures clients ouvertes", "paie, CNSS, TVA, fournisseur de bois"]),
    serie("Boutique Adjo", "adjo", "fatou", 410 * M,
          [350 * M, 300 * M, 200 * M, 300 * M, 350 * M, 300 * M, 300 * M, 350 * M, 300 * M, 300 * M, 350 * M, 300 * M, 350 * M],
          [300 * M, 450 * M, 600 * M, 300 * M, 300 * M, 350 * M, 300 * M, 300 * M, 400 * M, 300 * M, 300 * M, 300 * M, 300 * M],
          "fragile", [["T-02", "la trésorerie prévue passe sous zéro la semaine du 28/12/2026 (réassort des fêtes)"], ["S-01", "ventes de novembre en baisse de 31 % sur novembre 2025 (balances mensuelles)"]],
          ["relevés Moov Money au 14/12/2026", "loyer, réassort"]),
]
SANS = [["Boulangerie Tokoin", "4 semaines de relevés seulement : la prévision en demande 8 au moins. Importez les relevés d'octobre et de novembre."],
        ["Mutuelle d'Épargne Bè", "Système financier décentralisé : la trésorerie à 13 semaines ne s'applique pas à ce référentiel."]]
if TRESO[2]["sousZero"]["lundi"] != "2027-01-18" or TRESO[3]["sousZero"]["lundi"] != "2026-12-28":
    stop("les dates « sous zéro » des raisons T-02 ne sont plus celles des séries")

# ───────────────────────── FE-182 : impact d'une mesure (STORY-1253) ─────────────────────────
CONCERNES = [["Ets Kossi Distribution", "kossi", 1140 * M], ["Menuiserie Togblé", "togble", 260 * M], ["Boulangerie Tokoin", "tokoin", 380 * M]]
MESURE = {"id": "m-2027-01", "titre": "Report de l'acompte d'impôt sur les sociétés de mars 2027 au 15/06/2027",
          "exemple": True, "texte": "mesure d'exemple, pour la démonstration (à remplacer par le texte publié)", "regle": "MES-01 : dossiers au réel, acompte d'IS dû le 15/03/2027",
          "concernes": [{"dossier": c[0], "dossierId": c[1], "montant": c[2], "avant": "2027-03-15", "apres": "2027-06-15"} for c in CONCERNES],
          "nonConcernes": [["Pharmacie du Golfe", "TPU : pas d'acompte d'IS"], ["Boutique Adjo", "TPU : pas d'acompte d'IS"], ["Mutuelle d'Épargne Bè", "SFD : hors du champ de la mesure"]],
          "total": sum(c[2] for c in CONCERNES), "calculeLe": "2026-12-15T06:45", "version": "fiscal tg-2026.4"}
if MESURE["total"] != 1780 * M:
    stop("total de la mesure")
COURRIER = [["Madame, Monsieur,", None],
            ["Une mesure publiée le 14/12/2026 permet de reporter le paiement de l'acompte d'impôt sur les sociétés dû le 15/03/2027.", "mesure m-2027-01 (exemple)"],
            ["Pour votre entreprise, cet acompte est de {montant} F : vous pouvez le payer le 15/06/2027 au lieu du 15/03/2027.", "liquidation de l'IS 2025 du dossier"],
            ["Nous vous proposons de garder cette somme pour vos échéances du premier trimestre ; nous en parlerons à notre prochain point.", None]]

# ───────────────────────── FE-182 : bilan en langage clair (STORY-1254) ─────────────────────────
K = {"ca24": 184200 * M, "ca23": 164500 * M, "rn24": 9870 * M, "rn23": 7420 * M, "clients": 15650 * M, "treso": 6950 * M, "df": 12000 * M, "cp": 41300 * M}


def pct(a, b):
    return round((a - b) * 100 / b)


p_ca, p_rn = pct(K["ca24"], K["ca23"]), pct(K["rn24"], K["rn23"])
jours = round(K["clients"] * 360 / K["ca24"])
endet = round(K["df"] * 100 / K["cp"])
if (p_ca, p_rn, jours, endet) != (12, 33, 31, 29):
    stop("bilan en clair : un pourcentage ne retombe pas (%s)" % [p_ca, p_rn, jours, endet])


def mf(n):
    return ("%.1f" % (n / 1e6)).replace(".", ",")


CLAIR = {"dossier": "Ets Kossi Distribution", "dossierId": "kossi", "exercice": 2024, "liasse": "liasse 2024 validée le 03/12/2026 par Kofi Santos (version 2)",
         "gabarit": "bilan-clair@1", "calculeLe": "2026-12-15T07:30",
         "phrases": [
             ["L'activité a progressé : vous avez vendu pour %s millions de francs en 2024, %d %% de plus qu'en 2023 (%s millions)." % (mf(K["ca24"]), p_ca, mf(K["ca23"])), "Compte de résultat 2024 et 2023, chiffre d'affaires (XB)", "REGLE"],
             ["Votre entreprise a gagné %s millions de francs, un tiers de plus que l'année d'avant (%s millions)." % (mf(K["rn24"]), mf(K["rn23"])), "Compte de résultat, résultat net (XI)", "REGLE"],
             ["Vos clients vous paient en %d jours en moyenne : c'est raisonnable pour un distributeur." % jours, "Bilan 2024, clients ; chiffre d'affaires (XB)", "LANGAGE", "Délai moyen de paiement des clients : %d jours." % jours],
             ["Vous aviez %s millions de francs en banque et en caisse au 31 décembre." % mf(K["treso"]), "Bilan 2024, trésorerie-actif", "REGLE"],
             ["Vos emprunts représentent %d %% de ce qui vous appartient en propre : votre entreprise peut encore emprunter si un projet le justifie." % endet, "Bilan 2024, dettes financières et capitaux propres", "LANGAGE", "Dettes financières : %d %% des capitaux propres." % endet]],
         "chiffres": K}
for ph in CLAIR["phrases"]:
    if not ph[1]:
        stop("phrase du bilan en clair sans source")

# ───────────────────────── FE-183 : NAEMA facultatif, consentement (1239, 1255) ─────────────────────────
REPERES = {"dossier": "Ets Kossi Distribution", "naema": {"code": "4711", "libelle": "Commerce de détail en magasin non spécialisé, à prédominance alimentaire", "nomenclature": "NAEMA rév. 1 (publiée par la console)", "saisiPar": "Kofi Santos", "saisiLe": "2026-11-12"},
           "consentement": {"etat": "DONNE", "par": "Komlan Kossi", "le": "2026-12-12", "ou": "depuis son espace, sur son téléphone", "version": "finalité « repères sectoriels », texte v1"},
           "retire": {"par": "Komlan Kossi", "le": "2026-12-14"},
           "cabinet": {"clause": "contrat d'abonnement, clause « repères sectoriels » acceptée le 01/12/2026 par Awa Diallo"},
           "indicateurs": [{"exercice": 2024, "balance": "balance 2024 validée le 03/12/2026 par Kofi Santos", "gardes": 14}],
           "seuil": "≈ 300 dossiers consentants"}

# ───────────────────────── FE-102 : statut du paquet et garantie (1243) ─────────────────────────
PAQUET = {"nom": "Paquet fiscal Togo 2026", "version": "tg-2026.4", "condensat": "9c41e2d07a1b", "valideur": "Me Afi Mensah, fiscaliste (exemple)",
          "sections": [["Impôt sur les sociétés : taux, minimum forfaitaire", "VALIDE", "2026-12-10"], ["TVA : taux, prorata, crédit", "VALIDE", "2026-12-10"],
                       ["Calendrier des échéances", "VALIDE", "2026-12-10"], ["Taxe professionnelle unique : barème", "A_VALIDER", None], ["Retenues à la source", "A_VALIDER", None]],
          "garantie": {"version": "garantie v1 (texte à arrêter par l'utilisateur)", "plafond": None,
                       "texte": "Si une pénalité de l'OTR vient d'une erreur d'un élément validé de ce paquet (taux, barème, date), Prospera la rembourse, jusqu'au plafond de votre contrat.",
                       "exclus": ["les erreurs de saisie et les choix du cabinet", "les éléments du paquet encore « à valider par un fiscaliste »", "les paquets d'une version antérieure à celle validée"]}}

DATA = {"auj": AUJ.isoformat(), "cabinet": CAB, "avalider": {"total": len(PROPS), "items": PROPS, "motifs": MOTIFS},
        "treso": TRESO, "sansPrevision": SANS, "mesure": MESURE, "courrier": COURRIER, "clair": CLAIR, "reperes": REPERES, "paquet": PAQUET}

out = json.dumps(DATA, ensure_ascii=False, separators=(",", ":"))
if "--ecrire" in sys.argv:
    chemin = sys.argv[sys.argv.index("--ecrire") + 1]
    with open(chemin, encoding="utf-8", newline="") as fh:
        html = fh.read()
    motif = re.compile(r'(<script type="application/json" id="lot9aData">)(.*?)(</script>)', re.S)
    if not motif.search(html):
        stop("#lot9aData absent du prototype")
    html = motif.sub(lambda m: m.group(1) + out + m.group(3), html, count=1)
    with open(chemin, "w", encoding="utf-8", newline="") as fh:
        fh.write(html)
    sys.stderr.write("lot9aData écrit (%d octets)\n" % len(out))
else:
    sys.stdout.buffer.write(out.encode("utf-8"))
