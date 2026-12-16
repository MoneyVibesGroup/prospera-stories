#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lot 9 de A : les chiffres des maquettes (données de #lot9aData), dans la vue « Espace applicatif ».

Paquet 1 :
  - FE-181 (P4) : la file « à valider aujourd'hui » servie par STORY-1246 (forme de `proposition.schema.json` @1) ;
  - FE-182 (P6, P3) : la trésorerie à 13 semaines et les dossiers fragiles (STORY-1252), l'impact d'une mesure avec ses
    courriers prêts (STORY-1253), le bilan en langage clair, sourcé (STORY-1254) ;
  - FE-183 (P8, R6) : le code NAEMA facultatif et le consentement aux repères (STORY-1239, STORY-1255) ;
  - FE-102 (P7, R2) : le statut du paquet fiscal, section par section, et le texte de la garantie (STORY-1243).

Paquet 2 :
  - FE-094 (R1) : le calendrier de dépôt du portefeuille, trié par urgence, INDETERMINABLE avec son motif (STORY-539) ;
  - FE-078 : CR ↔ résultat comptable du dossier fiscal, CA ↔ CA de la liquidation ;
  - FE-092 : les notes annexes PUBLIÉES (gabarit de bilan-service, --notes=chemin), regroupées par masse ;
  - FE-113, FE-114 : implantations, redevables, mandats ; base de rémunération versionnée (STORY-362, 563, 567, 569, 345) ;
  - FE-115 (R7) : les rôles du cabinet (STORY-166, 167, 365, 902 ; rôle effectif : STORY-1278) ;
  - FE-190 : « Rédiger avec l'assistant » (STORY-1268, 1272) ; FE-193 (R2) : le contrôle fiscal (STORY-1276) ;
  - FE-052 (R2) : l'optimisation légale, bornée par le minimum forfaitaire (STORY-096, 097, 1277) ;
  - FE-182 : le score de santé du dossier, liste fermée de variables (STORY-1273).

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
     "contenu": {"paires": [["411 Supérette Bè · FV-2026-311 du 28/11/2026", 236000], ["Flooz · encaissement du 10/12/2026, réf. FV311", 236000]]},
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
     "titre": "Le compte 6226 « Honoraires » a doublé : 1 840 000 F contre 910 000 F en 2025",
     "contenu": {"pistes": ["deux écritures du 30/09/2026 de 465 000 F portent la même pièce (HON-0412) : doublon possible", "honoraires d'un avocat pour un litige client (pièce HON-0398)", "une facture de 2025 reçue en 2026 (pièce HON-0377)"]},
     "regle": {"code": "C-14", "libelle": "un compte de charges qui varie de plus de 50 % et de plus de 500 000 F est expliqué"},
     "sources": ["balance 2026 au 30/11/2026", "grand livre du 6226"], "version": "controles@2", "calculeLe": "2026-12-15T07:13", "expireLe": "2026-12-29",
     "effetTexte": "Accepter garde le contrôle dans le dossier de révision, avec vos pistes."},
    {"id": "p-7f66", "dossier": "Ets Kossi Distribution", "dossierId": "kossi", "charge": "kofi", "module": "Atelier › Rapprochement",
     "type": "Imputation proposée", "capacite": "comptabilite/imputation@1", "origine": "MODELE", "effet": "JURIDIQUE_OU_FINANCIER", "confiance": 0.91,
     "titre": "Orabank, virement reçu le 12/12/2026 « VIR PHARMA GOLFE » : 185 000 F",
     "contenu": ecriture([["521", "Orabank", 185000, 0], ["411", "Client Pharmacie du Golfe", 0, 185000]]),
     "facteurs": ["libellé du virement : nom du client", "une facture ouverte de 185 000 F (FV-2026-298)", "ce client paie par virement Orabank depuis 2024"],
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
     "titre": "Relance d'honoraires : facture HON-2026-000013 de 141 600 F, échue le 31/10/2026",
     "contenu": {"phrases": [["Madame, nous n'avons pas encore reçu le règlement de notre facture HON-2026-000013 du 01/10/2026 (suivi fiscal du 4e trimestre), de 141 600 F, échue le 31/10/2026.", "facture HON-2026-000013"], ["Nos honoraires sont payables à 30 jours, comme le prévoit la lettre de mission signée le 12/03/2026.", "lettre de mission signée le 12/03/2026"], ["Nous vous remercions de procéder au règlement, ou de nous dire si un point de la facture vous pose question.", None]]},
     "sources": ["facture HON-2026-000013", "lettre de mission signée le 12/03/2026"], "version": "redaction@1 · modèle qwen2.5:3b", "calculeLe": "2026-12-15T07:20", "expireLe": "2026-12-20",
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
    serie("Ets Kossi Distribution", "kossi", "kofi", 845 * M,
          [420 * M, 390 * M, 210 * M, 360 * M, 400 * M, 440 * M, 380 * M, 410 * M, 430 * M, 390 * M, 400 * M, 420 * M, 450 * M],
          [310 * M, 580 * M, 240 * M, 490 * M, 330 * M, 360 * M, 520 * M, 340 * M, 460 * M, 320 * M, 350 * M, 510 * M, 330 * M],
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
CONCERNES = [["Ets Kossi Distribution", "kossi", 40 * M], ["Menuiserie Togblé", "togble", 65 * M]]  # le quart de l'IS 2025 (160 000 et 260 000 F), Art. 114 CGI
MESURE = {"id": "m-2027-01", "titre": "Report de l'acompte d'impôt sur les sociétés du 31/01/2027 au 30/04/2027",
          "exemple": True, "texte": "mesure d'exemple, pour la démonstration (à remplacer par le texte publié)", "regle": "MES-01 : dossiers au réel qui doivent un acompte d'IS le 31/01/2027 (Art. 114 CGI)",
          "concernes": [{"dossier": c[0], "dossierId": c[1], "montant": c[2], "avant": "2027-01-31", "apres": "2027-04-30"} for c in CONCERNES],
          "nonConcernes": [["Boulangerie Tokoin", "premier exercice : pas d'acompte, faute d'IS de l'année d'avant"], ["Pharmacie du Golfe", "TPU : pas d'acompte d'IS"], ["Boutique Adjo", "TPU : pas d'acompte d'IS"], ["Mutuelle d'Épargne Bè", "SFD : hors du champ de la mesure"]],
          "total": sum(c[2] for c in CONCERNES), "calculeLe": "2026-12-15T06:45", "version": "fiscal tg-2026.4"}
if MESURE["total"] != 105 * M:
    stop("total de la mesure")
COURRIER = [["Madame, Monsieur,", None],
            ["Une mesure publiée le 14/12/2026 permet de reporter le paiement de l'acompte d'impôt sur les sociétés dû le 31/01/2027.", "mesure m-2027-01 (exemple)"],
            ["Pour votre entreprise, cet acompte est de {montant} F : vous pouvez le payer le 30/04/2027 au lieu du 31/01/2027.", "liquidation de l'IS 2025 du dossier"],
            ["Nous vous proposons de garder cette somme pour vos échéances de février et de mars ; nous en parlerons à notre prochain point.", None]]

# ───────────────────────── FE-182 : bilan en langage clair (STORY-1254) ─────────────────────────
K = {"ca25": 16000 * M, "ca24": 16780 * M, "rn25": 200 * M, "rn24": 800 * M, "clients": 430 * M, "treso": 850 * M, "df": 700 * M, "cp": 4350 * M}


def pct(a, b):
    return round((a - b) * 100 / b)


p_ca, p_rn = pct(K["ca25"], K["ca24"]), pct(K["rn25"], K["rn24"])
jours = round(K["clients"] * 360 / K["ca25"])
endet = round(K["df"] * 100 / K["cp"])
if (p_ca, p_rn, jours, endet) != (-5, -75, 10, 16):
    stop("bilan en clair : un pourcentage ne retombe pas (%s)" % [p_ca, p_rn, jours, endet])


def mf(n):
    return ("%.1f" % (n / 1e6)).replace(".", ",")


def mk(n):
    return ("%.0f" % (n / 1e3))


CLAIR = {"dossier": "Ets Kossi Distribution", "dossierId": "kossi", "exercice": 2025, "liasse": "liasse 2025 validée le 24/04/2026 par Kofi Santos (version 2), déposée le 28/04/2026",
         "gabarit": "bilan-clair@1", "calculeLe": "2026-12-15T07:30",
         "phrases": [
             ["Vos ventes ont un peu baissé : %s millions de francs en 2025, %d %% de moins qu'en 2024 (%s millions)." % (mf(K["ca25"]), -p_ca, mf(K["ca24"])), "Compte de résultat 2025 et 2024, chiffre d'affaires (XB)", "REGLE"],
             ["Votre entreprise a gagné %s 000 francs, quatre fois moins que l'année d'avant (%s 000)." % (mk(K["rn25"]), mk(K["rn24"])), "Compte de résultat, résultat net (XI)", "REGLE"],
             ["Vos clients vous paient en %d jours en moyenne : c'est rapide, la plupart paient comptant." % jours, "Bilan 2025, clients (BI) ; chiffre d'affaires (XB)", "LANGAGE", "Délai moyen de paiement des clients : %d jours." % jours],
             ["Vous aviez %s 000 francs en banque et en caisse au 31 décembre." % mk(K["treso"]), "Bilan 2025, trésorerie-actif (BT)", "REGLE"],
             ["Vos emprunts représentent %d %% de ce qui vous appartient en propre : votre entreprise peut encore emprunter si un projet le justifie." % endet, "Bilan 2025, dettes financières (DD) et capitaux propres (CP)", "LANGAGE", "Dettes financières : %d %% des capitaux propres." % endet]],
         "chiffres": K}
for ph in CLAIR["phrases"]:
    if not ph[1]:
        stop("phrase du bilan en clair sans source")

# ───────────────────────── FE-183 : NAEMA facultatif, consentement (1239, 1255) ─────────────────────────
REPERES = {"dossier": "Ets Kossi Distribution", "naema": {"code": "4711", "libelle": "Commerce de détail en magasin non spécialisé, à prédominance alimentaire", "nomenclature": "NAEMA rév. 1 (publiée par la console)", "saisiPar": "Kofi Santos", "saisiLe": "2026-11-12"},
           "consentement": {"etat": "DONNE", "par": "Komlan Kossi", "le": "2026-12-12", "ou": "depuis son espace, sur son téléphone", "version": "finalité « repères sectoriels », texte v1"},
           "retire": {"par": "Komlan Kossi", "le": "2026-12-14"},
           "cabinet": {"clause": "contrat d'abonnement, clause « repères sectoriels » acceptée le 01/12/2026 par Awa Diallo"},
           "indicateurs": [{"exercice": 2026, "balance": "balance au 30/11/2026 validée le 08/12/2026 par Kofi Santos", "gardes": 14}],
           "seuil": "≈ 300 dossiers consentants"}

# ───────────────────────── FE-102 : statut du paquet et garantie (1243) ─────────────────────────
PAQUET = {"nom": "Paquet fiscal Togo 2026", "version": "tg-2026.4", "condensat": "9c41e2d07a1b", "valideur": "Me Afi Mensah, fiscaliste (exemple)",
          "sections": [["Impôt sur les sociétés : taux, minimum forfaitaire", "VALIDE", "2026-12-10"], ["TVA : taux, prorata, crédit", "VALIDE", "2026-12-10"],
                       ["Calendrier des échéances", "VALIDE", "2026-12-10"], ["Taxe professionnelle unique : barème", "A_VALIDER", None], ["Retenues à la source", "A_VALIDER", None]],
          "garantie": {"version": "garantie v1 (texte à arrêter par l'utilisateur)", "plafond": None,
                       "texte": "Si une pénalité de l'OTR vient d'une erreur d'un élément validé de ce paquet (taux, barème, date), Prospera la rembourse, jusqu'au plafond de votre contrat.",
                       "exclus": ["les erreurs de saisie et les choix du cabinet", "les éléments du paquet encore « à valider par un fiscaliste »", "les paquets d'une version antérieure à celle validée"]}}

# ═════════════════════════ Paquet 2 ═════════════════════════
J = dt.date.fromisoformat


def jours(a, b):
    return (J(b) - J(a)).days


JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
JABR = ["lun.", "mar.", "mer.", "jeu.", "ven.", "sam.", "dim."]
# Jours fériés du Togo publiés par la console pour 2026 et 2027 (exemple). Sans liste publiée, seuls les week-ends
# sont reportés (arbitrage de Fable du 16/12/2026) ; le samedi est non ouvrable, à confirmer par le fiscaliste.
FERIES = {"2026-11-01", "2026-12-25", "2027-01-01", "2027-01-13", "2027-04-27", "2027-05-01"}


def ouvrable(iso):
    x = J(iso)
    while x.weekday() >= 5 or x.isoformat() in FERIES:
        x += dt.timedelta(days=1)
    return x.isoformat()

# ───────────────────────── FE-094 : le calendrier de dépôt du portefeuille (STORY-539) ─────────────────────────
# Dates du paquet (referentiels/procedures-fiscales-togo.json) : DSF société 30-04, états SMT 31-03 (LPF Art. 56),
# acomptes 31-01 / 31-05 / 31-07 / 31-10 (Art. 114-116 CGI), retenues sur prestations le 15 du mois suivant (LPF Art. 99 ;
# le référentiel écrit « Art. 99 CGI », le corpus range la retenue au LPF : écart signalé dans la fiche).
# Pénalité chiffrée : la seule que le paquet publie pour un défaut de déclaration est la majoration de taxation d'office,
# 30 % puis 40 % des droits (LPF Art. 121). Le retard d'un acompte n'a pas de pénalité publiée : elle n'est pas chiffrée.
TPU_ADJO = 96 * M
ECH = [
    {"dossier": "Boutique Adjo", "dossierId": "adjo", "etat": "États financiers SMT", "periode": "exercice 2025", "periodicite": "annuelle",
     "date": "2026-03-31", "base": "LPF Art. 56", "statut": "EN_RETARD",
     "penalite": {"montant": TPU_ADJO * 30 // 100, "apres": TPU_ADJO * 40 // 100, "base": "LPF Art. 121",
                  "texte": "30 % des droits si la déclaration est régularisée dans les 15 jours d'une mise en demeure, 40 % ensuite",
                  "droits": "TPU 2025 du dossier : %s F" % f(TPU_ADJO)}},
    {"dossier": "Menuiserie Togblé", "dossierId": "togble", "etat": "Acompte d'IS n° 4", "periode": "2026", "periodicite": "4 par an",
     "date": "2026-10-31", "base": "Art. 114 CGI", "statut": "EN_RETARD", "montant": 65 * M, "penalite115": True},
    {"dossier": "Pharmacie du Golfe", "dossierId": "golfe", "etat": "États financiers SMT", "periode": "exercice 2025", "periodicite": "annuelle",
     "date": "2026-03-31", "base": "LPF Art. 56", "statut": "REJETEE", "acte": "déposés le 27/03/2026 par Fatou Adjovi ; rejetés le 11/12/2026 (avis de rejet de l'OTR)"},
    {"dossier": "Ets Kossi Distribution", "dossierId": "kossi", "etat": "Retenues à la source sur prestations", "periode": "novembre 2026", "periodicite": "mensuelle",
     "date": "2026-12-15", "base": "LPF Art. 99", "statut": "A_DEPOSER"},
    {"dossier": "Ets Kossi Distribution", "dossierId": "kossi", "etat": "TVA", "periode": "novembre 2026", "periodicite": "mensuelle",
     "date": "2026-12-15", "base": "LPF Art. 60", "statut": "A_DEPOSER"},
    {"dossier": "Boulangerie Tokoin", "dossierId": "tokoin", "etat": "Déclaration statistique et fiscale", "periode": "exercice 2026", "periodicite": "annuelle",
     "date": None, "statut": "INDETERMINABLE", "motif": "les bornes de l'exercice 2026 ne sont pas saisies : c'est le premier exercice, et sa date d'ouverture manque (Bilan › Exercices)"},
    {"dossier": "Ets Kossi Distribution", "dossierId": "kossi", "etat": "Acompte d'IS n° 1", "periode": "2027", "periodicite": "4 par an",
     "date": "2027-01-31", "base": "Art. 114 CGI", "statut": "A_VENIR", "montant": 40 * M},
    {"dossier": "Menuiserie Togblé", "dossierId": "togble", "etat": "Acompte d'IS n° 1", "periode": "2027", "periodicite": "4 par an",
     "date": "2027-01-31", "base": "Art. 114 CGI", "statut": "A_VENIR", "montant": 65 * M},
    {"dossier": "Ets Kossi Distribution", "dossierId": "kossi", "etat": "Déclaration statistique et fiscale", "periode": "exercice 2026", "periodicite": "annuelle",
     "date": "2027-04-30", "base": "procédures fiscales du Togo, société : 30-04", "statut": "A_VENIR"},
    {"dossier": "Ets Kossi Distribution", "dossierId": "kossi", "etat": "Déclaration statistique et fiscale", "periode": "exercice 2025", "periodicite": "annuelle",
     "date": "2026-04-30", "base": "procédures fiscales du Togo, société : 30-04", "statut": "DEPOSEE", "acte": "déposée le 28/04/2026 par Kofi Santos ; accusé de réception de l'OTR"},
]
RANG = {"EN_RETARD": 0, "REJETEE": 1, "A_DEPOSER": 2, "INDETERMINABLE": 3, "A_VENIR": 4, "DEPOSEE": 5}
for e in ECH:
    if e["statut"] == "INDETERMINABLE" and (e["date"] or not e.get("motif")):
        stop("INDETERMINABLE sans motif, ou avec une date : " + e["etat"])
    if e["date"]:
        e["dateLegale"] = e["date"]
        e["date"] = ouvrable(e["dateLegale"])          # date effective : retard, pénalité et tri en partent
        e["jour"] = JABR[J(e["date"]).weekday()]
        if e["date"] != e["dateLegale"]:
            e["report"] = {"du": e["dateLegale"], "jourDu": JABR[J(e["dateLegale"]).weekday()], "motif": "jour non ouvrable", "base": "LPF Art. 5 et 19"}
    if e["statut"] == "EN_RETARD":
        e["retard"] = jours(e["date"], AUJ.isoformat())
        if e.pop("penalite115", False):
            # LPF Art. 115 : 10 % le premier mois, + 1 % par mois de retard commencé ; 1 000 F au moins.
            debut = J(e["date"]) + dt.timedelta(days=1)
            def mois(n):
                y, m = debut.year + (debut.month - 1 + n) // 12, (debut.month - 1 + n) % 12 + 1
                return dt.date(y, m, debut.day)
            n = 1
            while mois(n) <= AUJ:
                n += 1
            taux, suivant = 10 + (n - 1), mois(n)
            e["penalite"] = {"montant": max(e["montant"] * taux // 100, 1000), "apres": max(e["montant"] * (taux + 1) // 100, 1000), "base": "LPF Art. 115",
                             "texte": "%d %% de l'acompte dû (10 %% le premier mois, puis 1 %% par mois de retard commencé), %d %% à partir du %s" % (taux, taux + 1, suivant.strftime("%d/%m/%Y")),
                             "droits": "acompte de %s F" % f(e["montant"])}
        if not (e.get("penalite") or e.get("sansPenalite")):
            stop("retard sans pénalité ni motif : " + e["etat"])
    if e["statut"] == "A_VENIR" and e["date"] <= AUJ.isoformat():
        stop("« à venir » déjà passé : " + e["etat"])
    if e["statut"] == "A_DEPOSER" and e["date"] != AUJ.isoformat():
        stop("« à déposer » hors du jour")
if [RANG[e["statut"]] for e in ECH] != sorted(RANG[e["statut"]] for e in ECH):
    stop("le calendrier n'est pas trié par urgence")
if ECH[0]["retard"] != 259 or ECH[1]["retard"] != 43 or ECH[1]["date"] != "2026-11-02" or ECH[6]["date"] != "2027-02-01" or ECH[6]["report"]["jourDu"] != "dim.":
    stop("retards ou reports du 31/10/2026 et du 31/01/2027")
if ECH[1]["penalite"]["montant"] != 7150 or ECH[1]["penalite"]["apres"] != 7800 or "03/01/2027" not in ECH[1]["penalite"]["texte"]:
    stop("pénalité de l'acompte de Togblé (LPF Art. 115 : 11 % au 15/12/2026, 12 % dès le 03/01/2027)")
if ECH[0]["penalite"]["montant"] != 28800 or ECH[0]["penalite"]["apres"] != 38400:
    stop("pénalité de taxation d'office")
ECHEANCES = {"calculeLe": "2026-12-15T06:00", "paquet": "tg-2026.4", "feries": "jours fériés du Togo publiés par la console pour 2026 et 2027",
             "calendrier": "section « Calendrier des échéances » du paquet, validée le 10/12/2026 par Me Afi Mensah, fiscaliste (exemple)", "lignes": ECH}

# ───────────────────────── FE-078 : CR ↔ résultat comptable, CA ↔ liquidation ─────────────────────────
ARTIC = {"dossier": "Ets Kossi Distribution", "exercice": 2025, "cr": {"xi": 200 * M, "xb": 16000 * M},
         "ok": {"rc": 200 * M, "ca": 16000 * M, "source": "dossier fiscal 2025, calculé le 24/04/2026 sur la liasse validée (version 2) ; résultat fiscal 360 000 F"},
         "ecart": {"rc": 350 * M, "ca": 15400 * M, "source": "dossier fiscal 2025, calculé le 20/04/2026 sur la version 1 de la liasse, revalidée depuis le 24/04/2026 (version 2)"}}
# L'écart et le verdict sont servis par bilan-service (écart de backend de FE-078) : l'écran n'en calcule aucun.
for _k in ("ok", "ecart"):
    _f = ARTIC[_k]
    _f["e3"] = ARTIC["cr"]["xi"] - _f["rc"]
    _f["e5"] = ARTIC["cr"]["xb"] - _f["ca"]
    _f["v3"] = "OK" if _f["e3"] == 0 else "ECART"
    _f["v5"] = "OK" if _f["e5"] == 0 else "ECART"
assert ARTIC["ecart"]["e3"] == -150 * M and ARTIC["ecart"]["e5"] == 600 * M

# ───────────────────────── FE-092 : les notes annexes publiées (STORY-559) ─────────────────────────
import os
from collections import Counter
NOTES_SRC = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--notes=")), None) or os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "bilan-service", "scripts", "referentiels", "sources", "notes-syscohada-2.2.json")
with open(NOTES_SRC, encoding="utf-8") as fh:
    BRUT = json.load(fh)
MASSES = [["actif", "Actif", ["3A", "3B", "3C", "3D", "3E", "4", "5", "6", "7", "8", "8A", "9", "10", "11", "12"]],
          ["passif", "Passif", ["13", "14", "15A", "15B", "16A", "17", "18", "19", "20"]],
          ["resultat", "Résultat", ["21", "22", "23", "24", "25", "26", "27A", "27B", "28", "29", "30", "32", "33"]],
          ["engagements", "Engagements", ["1", "16B", "16Bbis", "16C"]],
          ["synthese", "Fiscal et synthèse", ["31", "34", "35"]]]
NOTES = []
for n in BRUT:
    m = re.search(r"feuille « ([^»]+) »", n.get("source", ""))
    NOTES.append({"code": n["note"], "titre": n["libelle"].split(" : ", 1)[1], "mode": n["mode"], "colonnes": n["colonnes"],
                  "feuille": m.group(1).strip() if m else "NOTE " + n["note"]})
NOTES.append({"code": "35", "titre": None, "mode": "NON_MODELISEE", "colonnes": [], "feuille": "NOTE 35"})
if sorted(n["code"] for n in NOTES) != sorted(c for m in MASSES for c in m[2]) or len(NOTES) != 44:
    stop("les masses ne couvrent pas exactement les 43 notes publiées et la 35")
if Counter(n["mode"] for n in NOTES) != Counter({"VENTILATION": 16, "MIXTE": 14, "TRAME": 13, "NON_MODELISEE": 1}):
    stop("décompte des notes")


def var(a, b):
    if not b:
        return None
    x = (a - b) * 1000 / b                      # arrondi au dixième, la moitié vers le haut (6,25 -> 6,3)
    return (1 if x >= 0 else -1) * int(abs(x) + 0.5) / 10


DETAIL = {
    "11": {"lignes": [["Banques (521)", 610 * M, 560 * M], ["Caisse (571)", 240 * M, 240 * M]], "poste": ["BS", "Banques, chèques postaux, caisse et assimilés", 850 * M]},
    "7": {"lignes": [["Clients (411)", 410 * M, 690 * M], ["Clients, factures à établir (4181)", 20 * M, 0]], "poste": ["BI", "Clients", 430 * M],
          "aCompleter": "l'antériorité des créances (à un an au plus, de un à deux ans, à plus de deux ans) : aucune balance ne la connaît",
          "ecart": {"texte": "le compte 4181 « Clients, factures à établir » (20 000 F) n'est ventilé dans aucune ligne de la note"}},
}
for k, v in DETAIL.items():
    tn = sum(l[1] for l in v["lignes"])
    tn1 = sum(l[2] for l in v["lignes"])
    v["total"] = [tn, tn1, var(tn, tn1)]
    v["lignes"] = [l + [var(l[1], l[2])] for l in v["lignes"]]
    if tn != v["poste"][2]:
        stop("la note %s ne rejoint pas son poste" % k)
E7 = DETAIL["7"]["ecart"]
E7["lignes"] = DETAIL["7"]["lignes"][:1]
E7["total"] = [E7["lignes"][0][1], E7["lignes"][0][2], var(E7["lignes"][0][1], E7["lignes"][0][2])]
E7["ecart"] = DETAIL["7"]["poste"][2] - E7["total"][0]
if E7["ecart"] != 20 * M:
    stop("écart de la note 7")
NOTESD = {"paquet": "syscohada-revise-2.4", "masses": MASSES, "notes": NOTES, "detail": DETAIL}

# ───────────────────────── FE-113 : implantations, redevables, mandats (362, 563, 567, 569) ─────────────────────────
IMPL = {"dossier": "Ets Kossi Distribution",
        "implantations": [{"pays": "Togo", "role": "siège", "identifiant": "NIF 1000745307", "depuis": "2016-03-01", "etat": "ACTIVE"},
                          {"pays": "Bénin", "role": "dépôt de Cotonou", "identifiant": "IFU 3201910456782", "depuis": "2024-02-01", "etat": "CLOTUREE", "cloture": ["2025-06-30", "Awa Diallo"]}],
        "redevables": [{"id": "ent", "nom": "Ets Kossi Distribution", "qualite": "l'entreprise", "entreprise": True},
                       {"id": "komlan", "nom": "Komlan Kossi", "qualite": "gérant", "mandat": ["2026-11-12", "Awa Diallo"],
                        "rattachement": {"etat": "ACTIF", "propose": ["2026-11-13", "Awa Diallo"], "accepte": ["2026-11-14", "Komlan Kossi"]}},
                       {"id": "kodjo", "nom": "Kodjo Kossi", "qualite": "associé", "mandat": ["2026-11-12", "Awa Diallo"], "rattachement": None},
                       {"id": "afi", "nom": "Afi Kossi", "qualite": "associée", "mandat": None, "constitue": ["2026-12-05", "Kofi Santos"], "rattachement": None}],
        "invitations": [{"nom": "Komlan Kossi", "etat": "COMPTE_OUVERT", "invite": ["2026-11-13", "Awa Diallo"], "rappel": None},
                        {"nom": "Afi Kossi", "etat": "INVITE", "invite": ["2026-12-05", "Kofi Santos"], "rappel": ["2026-12-12", "Kofi Santos"]},
                        {"nom": "Kodjo Kossi", "etat": "NON_ABOUTIE", "invite": ["2026-11-02", "Awa Diallo"], "rappel": ["2026-11-09", "Awa Diallo"]}]}

# ───────────────────────── FE-114 : la base de rémunération d'une période (STORY-345) ─────────────────────────
BASE_V3 = [["Komlan Kossi", "Dirigeant", 400 * M], ["Afi Kossi", "Associée", 150 * M], ["Yawo Amegee", "Salarié", 120 * M]]
BASE_V4 = [["Komlan Kossi", "Dirigeant", 400 * M], ["Afi Kossi", "Associée", 180 * M], ["Yawo Amegee", "Salarié", 120 * M]]
MIENNE = [["Komlan Kossi", "Dirigeant", 400 * M], ["Afi Kossi", "Associée", 150 * M], ["Yawo Amegee", "Salarié", 125 * M]]


def totaux(b):
    t = {}
    for l in b:
        t[l[1]] = t.get(l[1], 0) + l[2]
    return {"total": sum(l[2] for l in b), "parType": [[k, v] for k, v in t.items()]}


REMU = {"dossier": "Ets Kossi Distribution", "periode": "novembre 2026",
        "proposes": [["Komlan Kossi", "gérant, mandat attesté"], ["Kodjo Kossi", "associé, mandat attesté"], ["Afi Kossi", "associée, mandat à attester"]],
        "versions": [[1, "2026-11-05", "Kofi Santos"], [2, "2026-11-20", "Kofi Santos"], [3, "2026-12-05", "Kofi Santos"]],
        "base": BASE_V3, "totaux": totaux(BASE_V3), "mienne": MIENNE, "totauxMienne": totaux(MIENNE),
        "concurrente": {"version": 4, "le": "2026-12-15T10:32", "par": "Awa Diallo", "base": BASE_V4, "totaux": totaux(BASE_V4)}}
if REMU["totaux"]["total"] != 670 * M or REMU["concurrente"]["totaux"]["total"] != 700 * M:
    stop("totaux de la base de rémunération")

# ───────────────────────── FE-115 : les rôles du cabinet (166, 167, 365, 902 ; 1278) ─────────────────────────
PERMS = [["fiscalite:declaration:preparer", "Préparer une déclaration", "Fiscalité"], ["fiscalite:declaration:valider", "Valider une déclaration", "Fiscalité"],
         ["fiscalite:declaration:deposer", "Déposer une déclaration", "Fiscalité"], ["comptabilite:ecriture:saisir", "Saisir des écritures", "Comptabilité"],
         ["comptabilite:ecriture:valider", "Valider des écritures", "Comptabilité"], ["comptabilite:periode:cloturer", "Clôturer une période", "Comptabilité"],
         ["missions:mission:preparer", "Préparer une mission", "Missions"], ["missions:facture:emettre", "Émettre une facture d'honoraires", "Missions"],
         ["facturation:facture:emettre", "Émettre une facture client", "Facturation"]]
NON_SOUSCRITS = {"Facturation": "le cabinet n'a pas souscrit le module Facturation"}
ROLES = [{"id": "CAB_ASSOCIE", "nom": "Associé", "publie": True, "perms": [p[0] for p in PERMS if p[2] != "Facturation"],
          "cumul": "prépare, valide et dépose la même déclaration"},
         {"id": "CAB_COLLABORATEUR", "nom": "Collaborateur", "publie": True, "perms": ["fiscalite:declaration:preparer", "comptabilite:ecriture:saisir", "missions:mission:preparer"],
          "surcharge": {"ajouts": ["comptabilite:ecriture:valider"], "retraits": [], "le": "2026-12-02", "par": "Awa Diallo"}},
         {"id": "chef-mission", "nom": "Chef de mission", "publie": False, "compose": ["2026-12-02", "Awa Diallo"],
          "perms": ["fiscalite:declaration:preparer", "fiscalite:declaration:valider", "comptabilite:ecriture:saisir", "comptabilite:ecriture:valider", "comptabilite:periode:cloturer", "missions:mission:preparer"],
          "cumul": "saisit et valide les mêmes écritures"}]
MEMBRES = [{"nom": "Awa Diallo", "acces": "admin", "role": "CAB_ASSOCIE", "source": "par défaut : administrateur sans rôle métier"},
           {"nom": "Kofi Santos", "acces": "user", "role": "chef-mission", "source": "attribué le 02/12/2026 par Awa Diallo"},
           {"nom": "Mariam Bello", "acces": "user", "role": "CAB_COLLABORATEUR", "source": "par défaut : invitée"},
           {"nom": "Emmanuel Koffi", "acces": "admin", "role": "CAB_ASSOCIE", "source": "attribué le 20/11/2026 par Awa Diallo"},
           {"nom": "Fatou Adjovi", "acces": "user", "role": "CAB_COLLABORATEUR", "source": "par défaut"}]
for r in ROLES:
    r["porteurs"] = [m["nom"] for m in MEMBRES if m["role"] == r["id"]]
    if len(r["perms"]) > 44:
        stop("borne du jeton")
RLS = {"perms": PERMS, "nonSouscrits": NON_SOUSCRITS, "roles": ROLES, "membres": MEMBRES, "borne": 44}

# ───────────────────────── FE-190 : « Rédiger avec l'assistant » (STORY-1268, STORY-1272) ─────────────────────────
REDAC = {
    "relance": {"titre": "Relance d'honoraires", "dossier": "Ets Kossi Distribution", "pour": "Komlan Kossi, gérant",
                "phrases": [["Monsieur, trois factures d'honoraires restent à régler à ce jour, pour un total de 250 900 F.", "factures HON-2026-000011, 000012 et 000014 ; reste dû servi par Mission et factures"],
                            ["La facture HON-2026-000011 (suivi de septembre, 100 300 F) est échue depuis le 01/10/2026, et il reste 50 300 F sur la facture HON-2026-000012, échue le 31/10/2026.", "factures HON-2026-000011 et HON-2026-000012"],
                            ["Nos honoraires sont payables à 30 jours, comme le prévoit la lettre de mission signée le 09/02/2026.", "lettre de mission M-KOSSI, signée le 09/02/2026"],
                            ["Nous savons que la fin d'année est chargée pour un distributeur.", None],
                            ["Vous pouvez régler par PI-SPI ou Mobile Money, depuis le lien de la facture.", "réglages de facturation du cabinet"]],
                "repli": [["Monsieur, les factures suivantes restent à régler : HON-2026-000011 (100 300 F), HON-2026-000012 (reste 50 300 F), HON-2026-000014 (100 300 F).", "factures du dossier"],
                          ["Total restant dû : 250 900 F.", "reste dû servi par Mission et factures"],
                          ["Conditions de paiement : 30 jours (lettre de mission signée le 09/02/2026).", "lettre de mission M-KOSSI"]],
                "range": "Mission et factures › Relances",
                "phraseMontant": ["Des frais de relance de 5 000 F s'ajouteront au solde si le règlement n'arrive pas avant le 31/12/2026.", None, "un montant"]},
    "lettre": {"titre": "Lettre de mission (renouvellement)", "dossier": "Ets Kossi Distribution", "pour": "Komlan Kossi, gérant",
               "phrases": [["Notre mission couvre la tenue de votre comptabilité, vos déclarations fiscales de la période et les états financiers de l'exercice.", "mission M-KOSSI, périmètre"],
                           ["Elle est renouvelée pour douze mois à compter du 01/03/2027.", "mission M-KOSSI : effet le 01/03/2026, durée 12 mois"],
                           ["Le suivi comptable mensuel est facturé 85 000 F hors taxes par mois.", "catalogue du cabinet, prestation P02"],
                           ["Nous serons aussi à vos côtés pour développer votre entreprise.", None]],
               "repli": [["Périmètre : tenue de la comptabilité, déclarations fiscales de la période, états financiers de l'exercice.", "mission M-KOSSI"],
                         ["Durée : 12 mois à compter du 01/03/2027.", "mission M-KOSSI"],
                         ["Honoraires : suivi comptable mensuel, 85 000 F HT par mois.", "catalogue, P02"]],
               "range": "Mission et factures › Lettre de mission (brouillon)"},
    "otr": {"titre": "Réponse à la notification de redressement", "dossier": "Ets Kossi Distribution", "pour": "le service de vérification de l'OTR",
            "phrases": [["Nous accusons réception de la notification de redressement du 27/11/2026 et y répondons dans le délai de 45 jours.", "LPF Art. 205"],
                        ["Le chef n° 2 porte sur l'exercice 2022 : le droit de reprise de l'administration est prescrit depuis le 31/12/2025.", "LPF Art. 316"],
                        ["La majoration de 80 % suppose une dissimulation, que la notification n'établit pas.", "LPF Art. 120"],
                        ["La rémunération du gérant correspond à un travail effectif et n'est pas excessive au regard du service rendu.", "CGI Art. 99 c) ; PV de l'assemblée du 30/06/2024"],
                        ["Notre client a toujours fait preuve de bonne foi.", None]],
            "repli": [["Objet : réponse à la notification de redressement du 27/11/2026 (délai : LPF Art. 205).", "LPF Art. 205"],
                      ["Chef n° 2, exercice 2022 : prescrit (LPF Art. 316).", "LPF Art. 316"],
                      ["Majoration de 80 % : dissimulation non établie (LPF Art. 120).", "LPF Art. 120"]],
            "range": "Atelier › Impôts et taxes › Contrôle fiscal"}}
import copy
REDAC["otr22"] = copy.deepcopy(REDAC["otr"])
REDAC["otr22"]["phrases"][0] = ["Nous accusons réception de la notification de redressement du 27/11/2026 et y répondons dans le délai de 22 jours prévu pour un contrôle ponctuel.", "LPF Art. 205"]
REDAC["otrX"] = copy.deepcopy(REDAC["otr"])
REDAC["otrX"]["phrases"][0] = ["Nous accusons réception de la notification de redressement du 27/11/2026 et y répondons dans le délai légal.", None]
for k, v in REDAC.items():
    for ph in v["repli"]:
        if not ph[1]:
            stop("le repli sans modèle de langage n'écrit que des phrases sourcées : " + k)

# ───────────────────────── FE-193 : préparer un contrôle fiscal (STORY-1276) ─────────────────────────
# Délais : referentiels/procedure-controle-fiscal-togo.json (LPF Art. 205, 227, 233, 316).
NOTIF = "2026-11-27"
REPONSE = (J(NOTIF) + dt.timedelta(days=45)).isoformat()
if REPONSE != "2027-01-11":
    stop("délai de réponse de 45 jours")
CH = [{"n": 1, "exercice": 2024, "objet": "Rémunération du gérant jugée excessive : réintégration de 1 800 000 F", "droits": 486 * M},
      {"n": 2, "exercice": 2022, "objet": "Charges non justifiées : réintégration de 650 000 F", "droits": 175500}]
for c in CH:
    c["majoration"] = c["droits"] * 80 // 100
TOTAL = sum(c["droits"] + c["majoration"] for c in CH)
if TOTAL != 1190700:
    stop("total de la notification")
PONCT_LEG = (J(NOTIF) + dt.timedelta(days=22)).isoformat()
PONCT = ouvrable(PONCT_LEG)
if PONCT_LEG != "2026-12-19" or PONCT != "2026-12-21" or ouvrable(REPONSE) != REPONSE:
    stop("délai de 22 jours reporté au lundi, ou 45 jours tombant un jour ouvrable")
CONTROLE = {"dossier": "Ets Kossi Distribution", "forme": "vérification de comptabilité", "regime": "système normal",
            "exercices": "2023, 2024 et 2025", "impots": "IS, TVA, retenues à la source",
            "etapes": [["Avis de vérification reçu", "2026-06-15", "déposé au dossier par Awa Diallo", "LPF Art. 227"],
                       ["Intervention sur place", "2026-06-22", "7 jours au moins après l'avis : respecté", "LPF Art. 227"],
                       ["Fin de l'intervention", "2026-10-30", "6 mois au plus au système normal : respecté", "LPF Art. 233"],
                       ["Notification de redressement reçue", NOTIF, "saisie le 28/11/2026 par Awa Diallo", "LPF Art. 205"]],
            "reponse": REPONSE, "restant": jours(AUJ.isoformat(), REPONSE),
            "type": {"libelle": "vérification générale de comptabilité, sur place", "delai": 45, "lu": "lu sur l'avis du 15/06/2026"},
            "ponctuel": {"libelle": "contrôle ponctuel", "delai": 22, "legale": PONCT_LEG, "reponse": PONCT, "jourLegal": JABR[J(PONCT_LEG).weekday()],
                         "jour": JABR[J(PONCT).weekday()], "restant": jours(AUJ.isoformat(), PONCT)},
            "types": [["generale", "Générale : 45 jours"], ["ponctuelle", "Ponctuel, partiel, sur pièces : 22 jours"]],
            "chefs": CH, "total": TOTAL,
            "reperes": [{"chef": 2, "texte": "Le chef n° 2 porte sur 2022. Le droit de reprise de l'IS 2022 s'est éteint le 31/12/2025, fin de la troisième année qui suit.", "base": "LPF Art. 316",
                         "montant": CH[1]["droits"] + CH[1]["majoration"], "origine": "REGLE", "regle": "CF-03"},
                        {"chef": 1, "texte": "La majoration de 80 % est celle de la dissimulation ; la notification ne qualifie aucun fait de dissimulation pour le chef n° 1.", "base": "LPF Art. 120",
                         "montant": CH[0]["majoration"], "origine": "REGLE", "regle": "CF-07"}],
            "justif": [{"chef": 1, "point": "Travail effectif et rémunération non excessive du gérant", "base": "CGI Art. 99 c)",
                        "pieces": [["PV de l'assemblée du 30/06/2024 fixant la rémunération", True], ["bulletins de 2024 et déclarations des retenues", True], ["contrat de gérance et fiche de fonctions", False]],
                        "origine": "MODELE", "confiance": 0.82},
                       {"chef": 2, "point": "Prescription du droit de reprise pour 2022", "base": "LPF Art. 316", "pieces": [["notification du 27/11/2026", True]], "origine": "REGLE", "regle": "CF-03"},
                       {"chef": None, "point": "Charges déductibles : les conditions générales", "base": "CGI Art. 98", "pieces": [["grand livre 2024", True], ["factures des charges retenues", True]], "origine": "REGLE", "regle": "CF-01"}],
            "avis": {"recu": "2026-06-15", "intervention": "2026-06-22", "enregistre": ["2026-06-16", "Awa Diallo"], "delaiJours": 7, "prorogation": None,
                     "checklist": [["Exercices et impôts vérifiés mentionnés", True, "LPF Art. 227"], ["Mention du droit de se faire assister d'un conseil", True, "LPF Art. 227 : nullité si elle manque"],
                                   ["Charte du contribuable vérifié jointe", False, "LPF Art. 227 ; absente de l'avis déposé : à soulever dans la réponse"]]}}
if CONTROLE["restant"] != 27:
    stop("jours restants avant la réponse")

# ───────────────────────── FE-052 : optimisation fiscale légale (096, 097, 1277) ─────────────────────────
IS_TAUX, MFP_TAUX = 27, 1


def impot(resultat, ca_n1):
    r = resultat // 1000 * 1000                    # Art. 113 CGI : la fraction inférieure à 1 000 F est négligée
    is_ = r * IS_TAUX // 100
    mfp = max(ca_n1 * MFP_TAUX // 100, 20 * M)     # Art. 120 CGI : 1 % du CA HT du dernier exercice clos, 20 000 F au moins
    return {"is": is_, "mfp": mfp, "du": max(is_, mfp), "plancher": is_ < mfp}


PREVU, CA25 = 1400 * M, 16000 * M
LEVIERS = [{"id": "L1", "court": "provision", "titre": "Provision pour la créance de la Boulangerie du Port (310 000 F, impayée depuis le 30/04/2026, deux relances)", "deduction": 310 * M,
            "base": "CGI Art. 102", "condition": "perte nettement précisée, constatée en comptabilité en 2026, portée au relevé des provisions", "origine": "MODELE", "confiance": 0.78},
           {"id": "L2", "court": "étagères", "titre": "Six étagères de magasin à 85 000 F HT l'unité, passées en charge plutôt qu'amorties", "deduction": 408 * M,
            "brut": 510 * M, "dotation": 102 * M, "dureeAns": 5,
            "base": "CGI Art. 100", "condition": "valeur unitaire hors taxes de 100 000 F au plus", "origine": "REGLE", "regle": "O-02"},
           {"id": "L3", "court": "amortissement dégressif du camion", "titre": "Amortissement dégressif du camion neuf acheté le 01/07/2026", "deduction": 420 * M,
            "cout": 4200 * M, "duree": 5, "coef": 2, "dotDeg": 840 * M, "dotLin": 420 * M,
            "base": "CGI Art. 100", "condition": "matériel neuf d'une société à l'IS", "origine": "REGLE", "regle": "O-03"}]
_c = LEVIERS[2]
if _c["cout"] * 100 // _c["duree"] * _c["coef"] // 100 // 2 != _c["dotDeg"] or _c["cout"] // _c["duree"] // 2 != _c["dotLin"] or _c["dotDeg"] - _c["dotLin"] != _c["deduction"]:
    stop("camion : 4 200 000 F sur 5 ans, coefficient 2, six mois en 2026")
if LEVIERS[1]["brut"] != 6 * 85 * M or LEVIERS[1]["brut"] - LEVIERS[1]["dotation"] != LEVIERS[1]["deduction"] or LEVIERS[1]["brut"] // LEVIERS[1]["dureeAns"] != LEVIERS[1]["dotation"]:
    stop("étagères : 510 000 F passés en charge moins la dotation de 102 000 F")
SANS_LEVIER = impot(PREVU, CA25)
for l in LEVIERS:
    l["impact"] = SANS_LEVIER["du"] - impot(PREVU - l["deduction"], CA25)["du"]
SCEN = [{"id": "S1", "nom": "Provision et étagères", "leviers": ["L1", "L2"], "par": ["2026-12-14", "Awa Diallo"]},
        {"id": "S2", "nom": "Les trois leviers", "leviers": ["L1", "L2", "L3"], "par": ["2026-12-14", "Awa Diallo"]}]
for sc in SCEN:
    ded = sum(l["deduction"] for l in LEVIERS if l["id"] in sc["leviers"])
    sc["deduction"] = ded
    sc["resultat"] = PREVU - ded
    sc.update(impot(PREVU - ded, CA25))
    sc["gain"] = SANS_LEVIER["du"] - sc["du"]
    sc["leviersNoms"] = [l["court"] for l in LEVIERS if l["id"] in sc["leviers"]]
if [l["impact"] for l in LEVIERS] != [83700, 110160, 113400] or SCEN[0]["du"] != 184140 or SCEN[1]["du"] != 160 * M or not SCEN[1]["plancher"]:
    stop("impacts des leviers ou plancher du minimum forfaitaire")
OPTIM = {"dossier": "Ets Kossi Distribution", "exercice": 2026, "prevu": PREVU, "sans": SANS_LEVIER, "ca25": CA25, "leviers": LEVIERS, "scenarios": SCEN,
         "depose2025": {"resultatComptable": 200 * M, "resultat": 360 * M, "is": 97200, "mfp": 160 * M, "du": 160 * M,
                        "source": "dossier fiscal 2025, calculé le 24/04/2026 sur la liasse validée (version 2)"},
         "calcul": "fiscal-service, paquet tg-2026.4", "calculeLe": "2026-12-15T09:10",
         "coefficients": "1,5 (3 ou 4 ans), 2 (5 ou 6 ans), 2,5 (plus de 6 ans)"}
if impot(360 * M, CA25)["is"] != OPTIM["depose2025"]["is"]:
    stop("IS 2025 de Kossi")

# ───────────────────────── FE-168 : l'engagement « Jamais sans vous » (texte validé par l'utilisateur, 16/12) ─────────────────────────
ENGAGEMENT = "Prospera ne contacte jamais vos clients sans vous et ne leur vend rien en direct."

# ───────────────────────── FE-118 compléments 1.0 : zone d'implantation et conditions de maintien ─────────────────────────
# Loi n° 2011-18 du 24/06/2011 (décision de l'utilisateur du 16/12/2026) : art. 21 (zone I) : IS à 0 % pendant 5 ans, 8 % de
# la 6e à la 10e année, 10 % de la 11e à la 20e, 20 % ensuite ; art. 22 : exonération de 10 ans en zones II et III, 15 ans en
# zones IV et V (la suite, 10 % puis 20 %, est celle de l'art. 21 : à confirmer par le fiscaliste). Année 1 = l'exercice de
# l'agrément (arbitrage de Fable, loi art. 21). Paliers servis par le paquet zone franche (STORY-1284), jamais écrits au front.
def paliers(exo):
    if exo == 5:
        return [[1, 5, 0, "loi 2011-18, art. 21"], [6, 10, 8, "loi 2011-18, art. 21"], [11, 20, 10, "loi 2011-18, art. 21"], [21, None, 20, "loi 2011-18, art. 21"]]
    return [[1, exo, 0, "loi 2011-18, art. 22"], [exo + 1, 20, 10, "loi 2011-18, art. 21"], [21, None, 20, "loi 2011-18, art. 21"]]


AGR, EXZ = "2021-03-15", 2025
ANNEE = EXZ - int(AGR[:4]) + 1
ZONES = {}
for z, exo in (("I", 5), ("II", 10), ("III", 10), ("IV", 15), ("V", 15)):
    P = paliers(exo)
    cur = [p for p in P if p[0] <= ANNEE and (p[1] is None or ANNEE <= p[1])][0]
    nxt = P[P.index(cur) + 1]
    ZONES[z] = {"paliers": P, "taux": cur[2], "base": cur[3],
                "suivant": {"taux": nxt[2], "annee": nxt[0], "exercice": EXZ + nxt[0] - ANNEE, "base": nxt[3]}}
if ANNEE != 5 or ZONES["I"]["taux"] != 0 or ZONES["I"]["suivant"]["taux"] != 8 or ZONES["I"]["suivant"]["exercice"] != 2026 \
        or ZONES["II"]["suivant"]["exercice"] != 2031 or ZONES["IV"]["suivant"]["exercice"] != 2036:
    stop("paliers de la loi 2011-18 (zone I : 8 % dès 2026 ; zone II : 2031 ; zone IV : 2036)")
AUTO = {"le": "2025-02-10", "ref": "autorisation n° 2025-017 de l'autorité de la zone franche", "enregistre": ["2025-02-14", "Awa Diallo"]}
COND = {
    "respecte": {"part": 12, "partDeclaree": ["2026-01-20", "Kofi Santos"], "auto": AUTO, "etats": ["RESPECTE", "RESPECTE", "AUCUNE"]},
    "surveiller": {"part": 27, "partDeclaree": ["2026-01-20", "Kofi Santos"], "auto": AUTO, "etats": ["RESPECTE", "A_SURVEILLER", "AUCUNE"]},
    "sansautorisation": {"part": 8, "partDeclaree": ["2026-01-20", "Kofi Santos"], "auto": None, "etats": ["RESPECTE", "AUTORISATION_MANQUANTE", "AUCUNE"]},
    "miseendemeure": {"part": 34, "partDeclaree": ["2026-01-20", "Kofi Santos"], "auto": AUTO, "etats": ["NON_RESPECTE", "DEPASSE", "MISE_EN_DEMEURE"],
                      "md": {"recue": "2026-12-02", "enregistre": ["2026-12-03", "Awa Diallo"], "motif": "vente locale de 34 % de la production 2025, au-delà des 30 % autorisés", "ref": "lettre n° ZF/MD/2026-118"}},
    "retrait": {"part": 34, "partDeclaree": ["2026-01-20", "Kofi Santos"], "auto": AUTO, "etats": ["NON_RESPECTE", "DEPASSE", "RETRAIT"],
                "md": {"recue": "2026-12-02", "enregistre": ["2026-12-03", "Awa Diallo"], "motif": "vente locale de 34 % de la production 2025, au-delà des 30 % autorisés", "ref": "lettre n° ZF/MD/2026-118"},
                "retrait": {"notifie": "2026-12-11", "enregistre": ["2026-12-12", "Awa Diallo"], "ref": "décision n° ZF/R/2026-031"}},
}
for k, c in COND.items():
    c["export"] = 100 - c["part"]
    if (c["part"] > 30) != (c["etats"][1] == "DEPASSE") or (c["etats"][1] == "A_SURVEILLER") != (25 <= c["part"] <= 30 and c["auto"] is not None):
        stop("état de la vente locale : " + k)
ZF = {"dossier": "Agro-export Kpalimé", "agrement": AGR, "numero": "ZF/2021/0042", "exercice": EXZ, "annee": ANNEE, "zoneDeclaree": None,
      "zones": ZONES, "seuil": 30, "alerte": 25, "paquet": "togo-zonefranche@2026 (à valider par un fiscaliste)", "cond": COND}

# ───────────────────────── FE-182 : score de santé du dossier (STORY-1273) ─────────────────────────
VARS = [["depots", "Dépôts et paiements à l'heure (12 derniers mois)"], ["pieces", "Pièces reçues avant la clôture du mois"], ["treso", "Trésorerie prévue à 13 semaines"],
        ["creances", "Créances clients de plus de 90 jours"], ["rappro", "Rapprochement bancaire à jour"]]
SANTE = [{"dossier": "Ets Kossi Distribution", "dossierId": "kossi", "points": {"depots": [20, "tous à l'heure"], "pieces": [14, "3 mois sur 12 en retard"], "treso": [20, "jamais sous zéro"], "creances": [16, "aucune de plus de 90 jours ; une de plus de 60"], "rappro": [8, "Orabank non rapproché depuis octobre"]}},
         {"dossier": "Pharmacie du Golfe", "dossierId": "golfe", "points": {"depots": [12, "états SMT 2025 rejetés le 11/12/2026"], "pieces": [16, "2 mois sur 12 en retard"], "treso": [12, "à surveiller (T-03)"], "creances": [14, "2 créances de plus de 90 jours"], "rappro": [10, "Ecobank rapproché jusqu'à septembre"]}},
         {"dossier": "Menuiserie Togblé", "dossierId": "togble", "points": {"depots": [10, "acompte du 31/10/2026 non payé"], "pieces": [12, "4 mois sur 12 en retard"], "treso": [0, "passe sous zéro le 18/01/2027 (T-02)"], "creances": [4, "2 140 000 F sur trois clients (C-05)"], "rappro": [15, "à jour à fin octobre"]}},
         {"dossier": "Boutique Adjo", "dossierId": "adjo", "points": {"depots": [0, "états SMT 2025 non déposés"], "pieces": [10, "5 mois sur 12 en retard"], "treso": [0, "passe sous zéro le 28/12/2026 (T-02)"], "creances": [15, "1 créance de plus de 90 jours"], "rappro": [10, "Moov Money rapproché jusqu'à septembre"]}}]
for s_ in SANTE:
    if set(s_["points"]) != set(v[0] for v in VARS):
        stop("variables hors de la liste fermée : " + s_["dossier"])
    s_["score"] = sum(p[0] for p in s_["points"].values())
if [s_["score"] for s_ in SANTE] != [78, 64, 41, 35]:
    stop("scores de santé")
SANTED = {"regle": "sante-dossier@0 (règle v0 ; un modèle viendra sous le même contrat)", "max": 20, "vars": VARS, "dossiers": SANTE,
          "sans": [["Boulangerie Tokoin", "moins de 12 mois d'historique : le score se calcule après le premier exercice"], ["Mutuelle d'Épargne Bè", "système financier décentralisé : hors du champ de ce score"]],
          "calculeLe": "2026-12-15T06:40"}


DATA = {"auj": AUJ.isoformat(), "cabinet": CAB, "avalider": {"total": len(PROPS), "items": PROPS, "motifs": MOTIFS},
        "treso": TRESO, "sansPrevision": SANS, "mesure": MESURE, "courrier": COURRIER, "clair": CLAIR, "reperes": REPERES, "paquet": PAQUET,
        "echeances": ECHEANCES, "artic": ARTIC, "notes": NOTESD, "impl": IMPL, "remu": REMU, "roles": RLS, "redac": REDAC,
        "controle": CONTROLE, "optim": OPTIM, "sante": SANTED,
        "reglesAValider": ["O-02", "O-03", "CF-01", "CF-02", "CF-03", "CF-07"], "zf": ZF, "engagement": ENGAGEMENT}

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
