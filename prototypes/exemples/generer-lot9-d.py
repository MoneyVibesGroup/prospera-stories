#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lot 9 de D : les chiffres des maquettes FE-191 et FE-192 (données de #lot9dData), dans la vue « Espace applicatif ».

  - FE-191 (EPIC-117, STORY-1279 et 1280) : l'imputation proposée à chaque écriture du brouillard d'Ets Kossi Distribution
    qui attend son compte au 471 (compte, TVA, axe ; provenance « Règle n° k » de FE-170, ou « IA » : le lexique N0 de
    `comptabilite/imputation@1`, sa phrase, son article, confiance 0,6) et le lettrage proposé (règles du lettrage
    automatique, puis `comptabilite/lettrage@1` : somme de lignes, seule ligne, partiel) ; forme servie par #69 ;
  - FE-192 (EPIC-254, STORY-1281 et 1282) : les types d'action, les mandats bornés (périmètre, plafond du mois, plafond par
    action, échéance), l'interrupteur, le journal des exécutions, la file d'arbitrage bornée, les automatisations planifiées.

Lit dans le prototype, sans rien recopier : le plan UNIQUE d'Ets Kossi (#planDossierData) et les règles d'affectation de
FE-170 (#rgData). Organisations, personnes et montants sont FICTIFS (démonstration). Le script s'arrête si :
  - un compte proposé n'est pas au plan d'Ets Kossi, une écriture n'est pas équilibrée ou n'a pas une seule ligne au 471 ;
  - une TVA récupérable n'a pas sa ligne 4452 (ou l'inverse), ou les écritures ne sont pas dans l'ordre des dates ;
  - une proposition « Règle n° k » cite une règle inactive (elle prend compte, TVA et axe de la règle k de FE-170) ; une
    proposition « IA » n'a pas sa confiance, son explication ou son article, ou son mot n'est pas dans le libellé ;
  - la règle n° 9 (à l'essai) a changé, ou le carburant de TOTAL TOGO n'est pas « à relire » ;
  - un lettrage n'est pas équilibré sur les montants proposés, ou sa confiance n'est pas celle de sa règle (0,8 ; 0,6) ;
  - le lot « prêtes » n'est pas exactement l'ensemble des propositions sans réserve, dans l'ordre de l'écran ;
  - en rejouant les exécutions dans l'ordre (réservation, confirmation, libération à l'annulation), un résultat annoncé
    (faite, refusée pour le plafond du mois, pour le plafond par action, hors du périmètre) n'est pas celui du rejeu, ou la
    consommation affichée d'un mandat n'est pas celle du rejeu ;
  - un type « jamais seul » est sous mandat, ou une règle neuve n'est pas en « suggestion » ou « à valider » ;
  - la file d'arbitrage ne compte pas les éléments que les règles y ont mis, ou dépasse sa borne.

Usage : python -I generer-lot9-d.py chemin-du-prototype [--ecrire]  -> JSON sur la sortie standard, ou réécrit le contenu de
<script type="application/json" id="lot9dData"> dans le prototype.
"""
import io
import json
import re
import sys

sys.dont_write_bytecode = True
AUJ = "2026-12-16"
CAB = "Cabinet Diallo & Associés"
TAUX = 18


def stop(msg):
    sys.stderr.write("ARRÊT : " + msg + "\n")
    sys.exit(1)


if len(sys.argv) < 2:
    stop("chemin du prototype attendu")
CHEMIN = sys.argv[1]
H = io.open(CHEMIN, encoding="utf-8", newline="").read()


def json_de(ident):
    m = re.search(r'<script type="application/json" id="' + ident + r'">(.*?)</script>', H, re.S)
    if not m:
        stop("#" + ident + " absent du prototype")
    return json.loads(m.group(1))


PLAN = json_de("planDossierData")["plan"]["kossi"]
RG = json_de("rgData")
REGLES = dict((r["n"], r) for r in RG["regles"])
AXES = RG["axes"]


def lib(c):
    if c not in PLAN:
        stop("compte absent du plan d'Ets Kossi : " + c)
    return PLAN[c]


# ───────────────────────── FE-191 : l'imputation proposée ─────────────────────────
# Alignée sur ce que servent STORY-1279 et 1280 (comptabilité #69, ia #26) : une proposition par LIGNE en attente (au
# 471), d'une règle d'affectation (FE-170) ou du lexique de l'assistant (`comptabilite/imputation@1`, règle N0 : jamais
# un modèle de langage). L'explication de l'IA est la phrase du lexique (« Le libellé contient « mot » : intitulé
# (compte N) ; motif de TVA (compte 4452). »), l'article « SYSCOHADA révisé, compte N », la confiance 0,6. Un compte
# hors du plan du dossier n'est jamais proposé : seuls des comptes du plan d'Ets Kossi figurent ici.
CONF_LEXIQUE = 0.6
CALC = "2026-12-16T07:05"
EXP = "2026-12-23"
LEXIQUE = {
    "fournitures de bureau": ("6055", "Fournitures de bureau non stockables", "RECUPERABLE", "TVA à 18 % récupérable sur achats"),
    "carburant": ("6053", "Fournitures non stockables, autres énergies", "NON_RECUPERABLE",
                  "TVA à 18 % non déductible : les produits pétroliers sont exclus du droit à déduction (CGI Togo, art. 197, 7°)"),
    "loyer": ("622300", "Loyer boutique Bè", "RECUPERABLE", "TVA à 18 % récupérable sur achats"),
    "gasoil": ("6053", "Fournitures non stockables, autres énergies", "NON_RECUPERABLE",
               "TVA à 18 % non déductible : les produits pétroliers sont exclus du droit à déduction (CGI Togo, art. 197, 7°)"),
}
TVA_REGLE = {"RECUPERABLE": "RECUPERABLE", "NON_RECUPERABLE": "NON_RECUPERABLE", "AUCUNE": "SANS_TVA"}

ECR = []


def ecriture(id_, date, libelle, arrivee, journal, cles, prop, lignes):
    """`lignes` : l'écriture telle qu'elle est au brouillard, la ligne en attente au 471 ; `prop` : la proposition pour cette ligne."""
    for l in lignes:
        lib(l[0])
    if sum(l[2] for l in lignes) != sum(l[3] for l in lignes):
        stop("écriture non équilibrée : " + id_)
    if sum(1 for l in lignes if l[0] == "471") != 1:
        stop("une seule ligne en attente au 471 : " + id_)
    ECR.append({"id": id_, "date": date, "lib": libelle, "arrivee": arrivee, "journal": journal, "cles": cles, "actuel": "471",
                "prop": prop, "attente": lignes, "montant": sum(l[2] for l in lignes)})


def achat(ht, tva, tiers):
    """Une facture d'achat au brouillard : la charge en attente au 471, la TVA récupérable à part (4452), le fournisseur."""
    t = ht * TAUX // 100
    if ht * TAUX % 100:
        stop("TVA non entière")
    if tva == "RECUPERABLE":
        return [["471", lib("471"), ht, 0], ["4452", lib("4452"), t, 0], ["401", "Fournisseur " + tiers, 0, ht + t]]
    return [["471", lib("471"), ht + t, 0], ["401", "Fournisseur " + tiers, 0, ht + t]]


def regle(n, pid, axe_attendu=None):
    r = REGLES.get(n)
    if not r:
        stop("règle %d inconnue de FE-170" % n)
    if r["statut"] != "active":
        stop("proposition par une règle inactive : %d" % n)
    a = r["alors"]
    qui = r["si"]["tiers"][0] if r["si"]["tiers"] else "libellé : " + " ou ".join(r["si"]["libelle"])  # comme titreDeRegle du front
    return {"id": pid, "origine": "REGLE", "compte": a["compte"], "tva": TVA_REGLE[a["tva"]], "axe": a["axe"],
            "regle": {"n": n, "texte": qui + " → " + a["compte"], "portee": "du dossier" if r["portee"] == "dossier" else "du cabinet",
                      "par": r["versions"][-1]["par"], "le": r["versions"][-1]["le"]}}


def ia(pid, mot, libelle, **k):
    if mot not in libelle.lower():
        stop("le mot « %s » n'est pas dans le libellé « %s »" % (mot, libelle))
    compte, intitule, tva, motif = LEXIQUE[mot]
    d = {"id": pid, "origine": "MODELE", "compte": compte, "tva": tva, "axe": None, "confiance": CONF_LEXIQUE,
         "explication": "Le libellé contient « %s » : %s (compte %s) ; %s%s." % (mot, intitule, compte, motif, " (compte %s)" % k.get("compteDeTva", "4452") if tva == "RECUPERABLE" else ""),
         "article": "SYSCOHADA révisé, compte " + compte + (" ; CGI Togo, art. 197, 7°" if mot in ("carburant", "gasoil") else ""),
         "calculeLe": CALC, "expireLe": EXP}
    if tva == "RECUPERABLE":
        d["compteDeTva"] = "4452"
    d.update(k)
    return d


L01 = "SODIGAZ : gaz du mois 12, facture G-1212"
L02 = "CEET : facture 12/2026"
L04 = "TOTAL TOGO : carburant, bon 4471"
L05 = "STATION CAP : gasoil du groupe électrogène, bon 812"
L06 = "LIBRAIRIE DU GOLFE : fournitures de bureau, facture LG-5521"
L09 = "M. AMEGAN : loyer boutique de Bè, janvier 2027"
ecriture("e-02", "2026-12-05", L02, "Facture déposée", "ACH", ["FAC:CEET-2026-12"], regle(1, "p-9102"), achat(90000, "RECUPERABLE", "CEET"))
ecriture("e-01", "2026-12-10", L01, "Facture déposée", "ACH", ["FAC:SODIGAZ-G-1212"], regle(5, "p-9101"), achat(80000, "RECUPERABLE", "SODIGAZ"))
ecriture("e-06", "2026-12-11", L06, "Facture déposée", "ACH", ["FAC:LIBGOLFE-LG-5521"],
         ia("p-9106", "fournitures de bureau", L06, compteDeTva="4454"), achat(40000, "RECUPERABLE", "LIBRAIRIE DU GOLFE"))
ecriture("e-04", "2026-12-12", L04, "Facture déposée", "ACH", ["FAC:TOTAL-4471"],
         ia("p-9104", "carburant", L04), achat(45000, "NON_RECUPERABLE", "TOTAL TOGO"))
ecriture("e-08", "2026-12-12", "T-Money : paiement marchand « TMONEY 228 90 12 34 56 »", "Import du 14/12/2026", "MM",
         ["MM:TMONEY-2026-12-12"], None, [["471", lib("471"), 35000, 0], ["552", lib("552"), 0, 35000]])
ecriture("e-05", "2026-12-14", L05, "Facture déposée", "ACH", ["FAC:STATIONCAP-812"],
         ia("p-9105", "gasoil", L05), achat(30000, "NON_RECUPERABLE", "STATION CAP"))
ecriture("e-07", "2026-12-15", "Orabank : « FRAIS TENUE CPTE NOV »", "Import du 15/12/2026", "BQ", ["BQ:ORA-2026-12-15-FRAIS"],
         regle(3, "p-9107"), [["471", lib("471"), 7500, 0], ["521200", lib("521200"), 0, 7500]])
# D-191-14 : une TVA récupérable annoncée, aucune ligne de TVA sur l'écriture (le loyer) : « à relire » par le serveur.
ecriture("e-09", "2026-12-15", L09, "Facture déposée", "ACH", ["FAC:AMEGAN-LOYER-2027-01"],
         ia("p-9108", "loyer", L09, axe="Boutique de Bè"), achat(75000, "NON_RECUPERABLE", "M. AMEGAN"))
TVA_ABSENTE = "L’assistant attend une TVA récupérable, mais l’écriture n’en porte pas. Accepter n’ajoute aucune TVA : vérifiez la facture."

# L'ordre de l'écran : par date d'écriture (le tri reste stable pour une même date).
if [e["date"] for e in ECR] != sorted(e["date"] for e in ECR):
    stop("écritures hors de l'ordre des dates")
for e in ECR:
    p = e["prop"]
    if not p:
        continue
    lib(p["compte"])
    if p["axe"] is not None and p["axe"] not in AXES:
        stop("axe inconnu : " + str(p["axe"]))
    if p["origine"] == "MODELE" and not (p.get("confiance") and p.get("explication") and p.get("article")):
        stop("proposition IA sans confiance, explication ou article : " + e["id"])
    a_tva = any(l[0] == "4452" for l in e["attente"])
    if p["tva"] == "RECUPERABLE" and not a_tva:
        p["aRelire"] = [TVA_ABSENTE]  # D-191-14 : la réserve TVA_ABSENTE_DE_L_ECRITURE du serveur
    elif p["tva"] != "RECUPERABLE" and a_tva:
        stop("ligne 4452 sans TVA récupérable proposée : " + e["id"])
    # la proposition remplace 471 par son compte : l'écriture sort du compte d'attente, équilibrée
    e["lignes"] = [[p["compte"], lib(p["compte"])] + l[2:] if l[0] == "471" else list(l) for l in e["attente"]]
    p["total"] = e["montant"]

# règle n° 9 en essai (TOTAL TOGO → 6053, TVA récupérable) : le carburant de TOTAL TOGO est « à relire »
R9 = REGLES[9]
if R9["statut"] != "essai" or R9["alors"]["tva"] != "RECUPERABLE" or R9["si"]["tiers"] != ["TOTAL TOGO"]:
    stop("la règle n° 9 de FE-170 a changé : revoir e-04")
for e in ECR:
    p = e["prop"]
    if p and p["origine"] == "MODELE" and any(t in e["lib"] for t in R9["si"]["tiers"]):
        p["aRelire"] = "La règle n° 9 du dossier, à l’essai, dit autre chose : compte %s, TVA récupérable. Relisez avant d’accepter." % R9["alors"]["compte"]
if not ECR[3]["prop"].get("aRelire") or ECR[3]["id"] != "e-04":
    stop("e-04 doit être « à relire »")

PRETES = [e["prop"]["id"] for e in ECR if e["prop"] and not e["prop"].get("aRelire")]
if PRETES != ["p-9102", "p-9101", "p-9106", "p-9105", "p-9107"]:
    stop("lot « prêtes » : " + ",".join(PRETES))

# ───────────────────────── FE-191 : le lettrage proposé ─────────────────────────
# Les règles du lettrage automatique (même référence ; même montant à moins de 90 jours), puis, là où elles n'ont rien
# trouvé, l'assistant (`comptabilite/lettrage@1`, N0) : la somme de 2 ou 3 lignes (confiance 0,8), la seule ligne de
# chaque sens (0,6, partielle si les montants diffèrent). Lignes : [libellé, date, montant proposé].
REF = "Même référence de pièce au débit et au crédit (règle du lettrage automatique)."
MONTANT = "Même montant au débit et au crédit, à moins de 90 jours (règle du lettrage automatique)."


def fr_(n):
    return re.sub(r"\B(?=(\d{3})+(?!\d))", "\u00a0", str(n))


LETT = [
    {"id": "p-9111", "compte": "411", "tiers": "Supérette Bè", "origine": "REGLE", "explication": REF,
     "gauche": [["Facture FV-2026-311", "2026-11-28", 236000]], "droite": [["Flooz, encaissement réf. FV-2026-311", "2026-12-10", 236000]]},
    {"id": "p-9112", "compte": "411", "tiers": "Hôtel du 2 Février", "origine": "MODELE", "confiance": 0.8,
     "gauche": [["Facture FV-2026-301", "2026-11-20", 240000], ["Facture FV-2026-305", "2026-11-27", 160000]],
     "droite": [["Orabank, virement reçu", "2026-12-15", 400000]]},
    {"id": "p-9113", "compte": "401", "tiers": "TOGOCOM", "origine": "REGLE", "explication": MONTANT,
     "gauche": [["Facture TOGOCOM 11/2026", "2026-11-08", 29500]], "droite": [["T-Money, paiement TOGOCOM", "2026-12-04", 29500]]},
    {"id": "p-9114", "compte": "401", "tiers": "M. AMEGAN", "origine": "REGLE", "explication": MONTANT,
     "gauche": [["Loyer boutique de Bè, décembre 2026", "2026-12-01", 75000]], "droite": [["Caisse boutique Bè, sortie", "2026-12-02", 75000]]},
    {"id": "p-9115", "compte": "411", "tiers": "Supermarché Champion Kara", "origine": "MODELE", "confiance": 0.6,
     "gauche": [["Facture FV-2026-290", "2026-11-10", 450000, 500000]], "droite": [["BOA, virement reçu", "2026-12-11", 450000]], "reste": 50000},
]
LCLES = {"p-9111": ["FAC:FV-2026-311", "MM:FLOOZ-2026-12-10"], "p-9112": ["FAC:FV-2026-301", "FAC:FV-2026-305", "BQ:ORA-2026-12-15-HOTEL"],
         "p-9113": ["FAC:TOGOCOM-2026-11", "MM:TMONEY-2026-12-04"], "p-9114": ["FAC:AMEGAN-LOYER-2026-12", "CA:BE-2026-12-02"],
         "p-9115": ["FAC:FV-2026-290", "BQ:BOA-2026-12-11"]}
for L in LETT:
    L["cles"] = LCLES[L["id"]]
    lib(L["compte"])
    g = sum(x[2] for x in L["gauche"])
    dr = sum(x[2] for x in L["droite"])
    if g != dr:
        stop("lettrage déséquilibré (montants proposés) : " + L["id"])
    L["total"] = g
    if L["origine"] == "MODELE":
        if len(L["gauche"]) > 1:
            if L["confiance"] != 0.8:
                stop("somme de lignes : confiance 0,8")
            L["explication"] = "La somme de %d lignes ouvertes (%s) égale la ligne de %s de l’autre sens, à moins de 90 jours." % (
                len(L["gauche"]), " + ".join(fr_(x[2]) for x in L["gauche"]), fr_(dr))
        else:
            if L["confiance"] != 0.6:
                stop("seule ligne : confiance 0,6")
            L["explication"] = "Seule ligne ouverte de chaque sens sur ce compte, à moins de 90 jours : lettrage partiel de %s ; %s restent à lettrer." % (
                fr_(g), fr_(L["reste"]))
            L["aRelire"] = "Lettrage partiel : %s FCFA restent à lettrer après celui-ci. À relire." % fr_(L["reste"])
        L["calculeLe"] = CALC
        L["expireLe"] = EXP
    for x in L["gauche"] + L["droite"]:
        if not (x[1] <= AUJ):
            stop("ligne de lettrage datée après aujourd'hui : " + L["id"])
LETT.sort(key=lambda L: L["tiers"].lower())
LPRETS = [L["id"] for L in LETT if not L.get("aRelire")]
if LPRETS != ["p-9112", "p-9114", "p-9111", "p-9113"]:
    stop("lot de lettrages prêts : " + ",".join(LPRETS))

MOTIFS = ["Mauvais compte, mauvaise TVA ou mauvais axe", "Proposition sans rapport avec cette écriture"]
MOTIFS_L = ["Ces lignes ne vont pas ensemble", "À ne pas lettrer pour l’instant"]
F191 = {"dossier": "Ets Kossi Distribution", "compta": "kossi", "taux": TAUX, "axes": AXES, "ecritures": ECR, "pretes": PRETES,
        "lettrages": LETT, "lprets": LPRETS, "motifs": MOTIFS, "motifsL": MOTIFS_L,
        "comptesPlan": sorted([c for c in PLAN if re.match(r"^[67]", c)]), "libs": PLAN,
        # le lot « Refus nommés » : deux prêtes que des collègues ont rendues sans objet avant le geste
        "refus": {"p-9102": {"cpt": "6052", "par": "Kofi Santos", "le": "2026-12-16T10:12"},
                  "p-9107": {"retiree": True, "par": "Fatou Adjovi", "le": "2026-12-16T10:05"}}}
for k, r_ in F191["refus"].items():
    if k not in PRETES:
        stop("refus hors du lot")
    if r_.get("cpt"):
        lib(r_["cpt"])
    if not (CALC < r_["le"] and r_["le"][:10] == AUJ) or bool(r_.get("cpt")) == bool(r_.get("retiree")):
        stop("refus incohérent avec la date du jour : " + k)

# ───────────────────────── FE-192 : types d'action, mandats, exécutions ─────────────────────────
TYPES = [
    {"id": "lettrer", "nom": "Lettrer un rapprochement sûr", "engage": False, "defait": "oui, en délettrant", "max": "MANDAT"},
    {"id": "recurrente", "nom": "Inscrire au brouillard une écriture récurrente", "engage": False, "defait": "oui, en la retirant du brouillard", "max": "MANDAT"},
    {"id": "frais", "nom": "Inscrire au brouillard les frais bancaires d'un relevé", "engage": False, "defait": "oui, en la retirant du brouillard", "max": "MANDAT"},
    {"id": "rappel", "nom": "Envoyer au client un rappel des pièces du mois", "engage": False, "defait": "non : un message parti ne se reprend pas", "max": "VALIDATION"},
    {"id": "relance", "nom": "Relancer un client pour une facture impayée", "engage": False, "defait": "non : un message parti ne se reprend pas", "max": "VALIDATION"},
    {"id": "valider", "nom": "Valider une écriture", "engage": True, "defait": "non : elle se contre-passe", "max": "JAMAIS"},
    {"id": "deposer", "nom": "Déposer une déclaration ou une liasse", "engage": True, "defait": "non", "max": "JAMAIS"},
    {"id": "payer", "nom": "Payer, rembourser, accorder une remise", "engage": True, "defait": "non", "max": "JAMAIS"},
]
TYP = dict((t["id"], t) for t in TYPES)
for t in TYPES:
    if t["engage"] and t["max"] != "JAMAIS":
        stop("type engageant autonomisable : " + t["id"])
    if t["defait"].startswith("non") and t["max"] == "MANDAT":
        stop("type irréversible sous mandat : " + t["id"])

MANDATS = [
    {"id": "m-1", "nom": "Lettrages sûrs", "type": "lettrer", "perimetre": ["Ets Kossi Distribution", "Pharmacie du Golfe"],
     "plafondMois": 1500000, "plafondUnite": 500000, "jusquau": "2027-03-31", "delivrePar": "Awa Diallo", "delivreLe": "2026-12-01", "statut": "ACTIF"},
    {"id": "m-2", "nom": "Écritures récurrentes", "type": "recurrente", "perimetre": ["Ets Kossi Distribution", "Pharmacie du Golfe", "Menuiserie Togblé"],
     "plafondMois": 2000000, "plafondUnite": None, "jusquau": "2027-06-30", "delivrePar": "Awa Diallo", "delivreLe": "2026-11-28", "statut": "ACTIF"},
    {"id": "m-3", "nom": "Frais bancaires des relevés", "type": "frais", "perimetre": ["Pharmacie du Golfe"],
     "plafondMois": 100000, "plafondUnite": 25000, "jusquau": "2026-11-30", "delivrePar": "Awa Diallo", "delivreLe": "2026-09-01", "statut": "EXPIRE",
     "retombee": {"le": "2026-11-30", "prevenu": "Awa Diallo"}},
]
MAN = dict((m["id"], m) for m in MANDATS)
for m in MANDATS:
    if TYP[m["type"]]["max"] != "MANDAT":
        stop("mandat sur un type non délégable : " + m["id"])
    if m["statut"] == "ACTIF" and m["jusquau"] < AUJ:
        stop("mandat actif échu : " + m["id"])

# Le journal : (quand, mandat, dossier, libellé, montant, résultat annoncé, annulation)
EXEC = [
    ["2026-12-01T06:00", "m-2", "Ets Kossi Distribution", "Loyer boutique de Bè, décembre 2026, inscrit au brouillard", 75000, "FAITE", None],
    ["2026-12-01T06:00", "m-2", "Pharmacie du Golfe", "Loyer de l'officine, décembre 2026, inscrit au brouillard", 250000, "FAITE", None],
    ["2026-12-01T06:00", "m-2", "Menuiserie Togblé", "Échéance d'emprunt Ecobank, décembre 2026, inscrite au brouillard", 180000, "FAITE", None],
    ["2026-12-01T06:00", "m-2", "Boulangerie Tokoin", "Loyer du fournil, décembre 2026", 350000, "HORS_PERIMETRE", None],
    ["2026-12-03T07:02", "m-1", "Ets Kossi Distribution", "Lettrage : facture CEET 11/2026 et prélèvement du 03/12/2026", 100300, "FAITE", None],
    ["2026-12-05T07:02", "m-1", "Pharmacie du Golfe", "Lettrage : facture Laborex LB-8812 et virement Ecobank du 04/12/2026", 312000, "FAITE", None],
    ["2026-12-09T07:02", "m-1", "Pharmacie du Golfe", "Lettrage : facture FP-2026-140 (Clinique Biasa) et virement du 08/12/2026", 450000, "FAITE",
     {"par": "Kofi Santos", "le": "2026-12-09T11:20", "pourquoi": "la clinique a payé une autre facture ; lettrage défait"}],
    ["2026-12-11T07:02", "m-1", "Ets Kossi Distribution", "Lettrage : facture SODIGAZ G-1111 et prélèvement Orabank du 10/12/2026", 94400, "FAITE", None],
    ["2026-12-12T07:02", "m-1", "Ets Kossi Distribution", "Lettrage : facture FV-2026-287 (Hôtel Sarakawa) et virement du 11/12/2026", 620000, "PLAFOND_UNITE", None],
    ["2026-12-15T07:02", "m-1", "Ets Kossi Distribution", "Lettrage : facture FV-2026-294 (Station Total Bè) et virement Orabank du 11/12/2026", 212400, "FAITE", None],
    ["2026-12-15T07:02", "m-1", "Pharmacie du Golfe", "Lettrage : facture Ubipharm UB-3307 et virement du 14/12/2026", 410000, "FAITE", None],
    ["2026-12-16T07:02", "m-1", "Ets Kossi Distribution", "Lettrage : facture FV-2026-302 (Clinique Autel d'Elie) et virement du 15/12/2026", 480000, "PLAFOND_MOIS", None],
]
conso = dict((m["id"], 0) for m in MANDATS)
EXECS = []
for i, (le, mid, dos, libelle, mt, attendu, ann) in enumerate(EXEC):
    m = MAN[mid]
    if dos not in m["perimetre"]:
        res = "HORS_PERIMETRE"
    elif m["plafondUnite"] and mt > m["plafondUnite"]:
        res = "PLAFOND_UNITE"
    elif conso[mid] + mt > m["plafondMois"]:
        res = "PLAFOND_MOIS"
    else:
        res = "FAITE"
        conso[mid] += mt
    if res != attendu:
        stop("exécution %d : %s annoncée, %s au rejeu" % (i + 1, attendu, res))
    avant = conso[mid] - (mt if res == "FAITE" else 0)
    if ann:
        conso[mid] -= mt   # compensation : la réservation est libérée
    EXECS.append({"id": "x-%02d" % (i + 1), "le": le, "mandat": mid, "dossier": dos, "lib": libelle, "montant": mt, "resultat": res, "annulee": ann,
                  "consoAvant": avant})
for m in MANDATS:
    m["consomme"] = conso[m["id"]] if m["statut"] == "ACTIF" else 0
    m["reste"] = m["plafondMois"] - m["consomme"]
    m["pct"] = (m["consomme"] * 100 + m["plafondMois"] // 2) // m["plafondMois"]
for e in EXECS:
    if e["resultat"] == "PLAFOND_MOIS":
        e["depasse"] = e["consoAvant"] + e["montant"]
        if e["depasse"] <= MAN[e["mandat"]]["plafondMois"]:
            stop("refus de plafond sans dépassement")
if (conso["m-1"], conso["m-2"]) != (1129100, 505000) or (MAN["m-1"]["pct"], MAN["m-2"]["pct"]) != (75, 25):
    stop("consommation des mandats : %s" % conso)
XCLES = [["REC:AMEGAN-LOYER-2026-12"], ["REC:OFFICINE-2026-12"], ["REC:ECOBANK-EMPRUNT-2026-12"], ["REC:FOURNIL-2026-12"],
         ["FAC:CEET-2026-11", "BQ:ORA-2026-12-03"], ["FAC:LB-8812", "BQ:ECO-2026-12-04"], ["FAC:FP-2026-140", "BQ:PG-2026-12-08"],
         ["FAC:SODIGAZ-G-1111", "BQ:ORA-2026-12-10"], ["FAC:FV-2026-287", "BQ:ORA-2026-12-11-SARA"], ["FAC:FV-2026-294", "BQ:ORA-2026-12-11"],
         ["FAC:UB-3307", "BQ:ECO-2026-12-14"], ["FAC:FV-2026-302", "BQ:ORA-2026-12-15-ELIE"]]
for e, k in zip(EXECS, XCLES):
    e["cles"] = k
EXECS.reverse()   # le journal se lit du plus récent au plus ancien

REGLES192 = [
    {"id": "r-1", "nom": "Lettrer les rapprochements sûrs", "quand": "chaque jour à 7 h 00", "si": "virement ou prélèvement bancaire de même montant, avec la référence de la facture ou le même tiers",
     "type": "lettrer", "mode": "AUTO_SOUS_MANDAT", "mandat": "m-1", "creeePar": "Awa Diallo", "creeeLe": "2026-12-01",
     "passage": {"le": "2026-12-16T07:02", "faites": 0, "file": 1}},
    {"id": "r-2", "nom": "Inscrire les écritures récurrentes du mois", "quand": "le 1er de chaque mois à 6 h 00", "si": "une écriture récurrente du dossier arrive à son mois",
     "type": "recurrente", "mode": "AUTO_SOUS_MANDAT", "mandat": "m-2", "creeePar": "Awa Diallo", "creeeLe": "2026-11-28",
     "passage": {"le": "2026-12-01T06:00", "faites": 3, "file": 1}},
    {"id": "r-3", "nom": "Les frais bancaires des relevés", "quand": "à chaque relevé importé", "si": "libellé « frais », « agios » ou « commission » (règle n° 3)",
     "type": "frais", "mode": "VALIDATION", "mandat": "m-3", "creeePar": "Awa Diallo", "creeeLe": "2026-09-01", "retombee": True,
     "passage": {"le": "2026-12-15T09:14", "faites": 0, "file": 2}},
    {"id": "r-4", "nom": "Rappeler les pièces du mois aux clients", "quand": "le 15 de chaque mois à 8 h 00", "si": "des pièces du mois manquent au dossier",
     "type": "rappel", "mode": "VALIDATION", "mandat": None, "quota": "un message par client et par semaine au plus", "creeePar": "Fatou Adjovi", "creeeLe": "2026-10-02",
     "passage": {"le": "2026-12-15T08:00", "faites": 0, "file": 4}},
    {"id": "r-5", "nom": "Relance préventive des factures de plus de 30 jours", "quand": "chaque lundi à 8 h 00", "si": "facture du client impayée depuis plus de 30 jours",
     "type": "relance", "mode": "SUGGESTION", "mandat": None, "quota": "une relance par client tous les 15 jours au plus", "creeePar": "Kofi Santos", "creeeLe": "2026-12-14",
     "neuve": True, "passage": None},
]
for r in REGLES192:
    t = TYP[r["type"]]
    if r["mode"] == "AUTO_SOUS_MANDAT" and (t["max"] != "MANDAT" or not r["mandat"] or MAN[r["mandat"]]["statut"] != "ACTIF"):
        stop("règle seule sans mandat actif : " + r["id"])
    if r["mandat"] and MAN[r["mandat"]]["statut"] != "ACTIF" and r["mode"] != "VALIDATION":
        stop("règle d'un mandat échu non retombée : " + r["id"])
    if r.get("neuve") and r["mode"] not in ("SUGGESTION", "VALIDATION"):
        stop("règle neuve hors de suggestion ou validation")
    if t["id"] in ("rappel", "relance") and not r.get("quota"):
        stop("règle qui contacte une personne sans quota : " + r["id"])
# r-1 : le passage du 16/12 a mis en file la paire refusée pour le plafond du mois ; r-2 : le loyer hors périmètre
if [e["resultat"] for e in EXECS if e["le"].startswith("2026-12-16")] != ["PLAFOND_MOIS"]:
    stop("passage du 16/12 de r-1")

ARB = [
    {"id": "a-1", "regle": "r-1", "dossier": "Ets Kossi Distribution", "lib": "Lettrer la facture FV-2026-302 (Clinique Autel d'Elie) et le virement du 15/12/2026", "montant": 480000, "cles": ["FAC:FV-2026-302"],
     "pourquoi": "Le plafond de décembre du mandat « Lettrages sûrs » serait dépassé : rien n'a été fait seul.", "le": "2026-12-16T07:02"},
    {"id": "a-2", "regle": "r-1", "dossier": "Ets Kossi Distribution", "lib": "Lettrer la facture FV-2026-287 (Hôtel Sarakawa) et le virement du 11/12/2026", "montant": 620000, "cles": ["FAC:FV-2026-287"],
     "pourquoi": "Le montant dépasse le plafond par action du mandat (500 000 F) : rien n'a été fait seul.", "le": "2026-12-12T07:02"},
    {"id": "a-3", "regle": "r-2", "proposition": True, "cles": ["REC:FOURNIL-2026-12"], "dossier": "Boulangerie Tokoin", "lib": "Inscrire au brouillard le loyer du fournil, décembre 2026", "montant": 350000,
     "pourquoi": "L'assistant le propose (ce loyer revient chaque mois), mais ce dossier n'est pas dans le périmètre du mandat « Écritures récurrentes ».", "le": "2026-12-01T06:00"},
    {"id": "a-4", "regle": "r-3", "dossier": "Pharmacie du Golfe", "lib": "Inscrire au brouillard « FRAIS TENUE CPTE NOV » d'Ecobank sur 631", "montant": 6000, "cles": ["BQ:ECO-2026-12-15-FRAIS"],
     "pourquoi": "Le mandat « Frais bancaires des relevés » a expiré le 30/11/2026 : la règle attend votre accord.", "le": "2026-12-15T09:14"},
    {"id": "a-5", "regle": "r-3", "dossier": "Pharmacie du Golfe", "lib": "Inscrire au brouillard « COMMISSION VIREMENT » d'Ecobank sur 631", "montant": 2500, "cles": ["BQ:ECO-2026-12-15-COMM"],
     "pourquoi": "Le mandat « Frais bancaires des relevés » a expiré le 30/11/2026 : la règle attend votre accord.", "le": "2026-12-15T09:14"},
] + [{"id": "a-%d" % (6 + i), "regle": "r-4", "dossier": d_, "lib": "Envoyer le rappel des pièces de décembre (" + n_ + ")", "montant": None,
      "pourquoi": "Un message à une personne n'est jamais envoyé seul.", "le": "2026-12-15T08:00"}
     for i, (d_, n_) in enumerate([["Pharmacie du Golfe", "3 pièces manquent"], ["Menuiserie Togblé", "5 pièces manquent"], ["Boutique Adjo", "relevé Moov Money"], ["Boulangerie Tokoin", "2 pièces manquent"]])]
for r in REGLES192:
    n = len([a for a in ARB if a["regle"] == r["id"]])
    attendu = {"r-1": 2, "r-2": 1, "r-3": 2, "r-4": 4, "r-5": 0}[r["id"]]
    if n != attendu:
        stop("file d'arbitrage de %s : %d au lieu de %d" % (r["id"], n, attendu))
BORNE = {"defaut": 25, "max": 100, "garde": 30}
if len(ARB) > BORNE["defaut"]:
    stop("file au-delà de la décision groupée par défaut")

DELEGUE = sum(m["plafondMois"] for m in MANDATS if m["statut"] == "ACTIF" and m["delivrePar"] == "Awa Diallo")
if DELEGUE != 3500000:
    stop("cumul délégué par Awa Diallo : %d" % DELEGUE)

# ── Une seule histoire entre FE-191 et FE-192 : ce que l'agent a lettré, ou ce qui attend l'arbitrage, n'est plus proposé ni au brouillard ──
K191 = set(k for e in ECR for k in e["cles"]) | set(k for L in LETT for k in L["cles"])
KLET = set(k for e in EXECS if e["resultat"] == "FAITE" and not e["annulee"] and MAN[e["mandat"]]["type"] == "lettrer" for k in e["cles"])
KARB = set(k for a in ARB for k in a.get("cles", []))
if K191 & KLET:
    stop("FE-191 propose ce que l'agent a déjà lettré : " + ", ".join(sorted(K191 & KLET)))
if K191 & KARB:
    stop("FE-191 et la file d'arbitrage de FE-192 portent la même pièce : " + ", ".join(sorted(K191 & KARB)))
for m in MANDATS:
    if m["id"] == "m-3" and "Ets Kossi Distribution" in m["perimetre"]:
        stop("frais bancaires d'Ets Kossi : FE-191 les propose déjà (règle n° 3)")

# STORY-1310, « Qui fixe l'autorité » : les phrases des cinq états de `dirigeant`, mot pour mot, et celle du champ absent.
DIRIGEANT = {"nom": "Awa Diallo", "phrases": {
    "ENREGISTRE": "Seul le dirigeant du cabinet, {nom}, fixe jusqu'où chaque associé peut déléguer à l'automatisation. Demandez-lui.",
    "FONDATEUR": "Seul {nom}, qui a ouvert le compte du cabinet, fixe jusqu'où chaque associé peut déléguer à l'automatisation. Demandez-lui.",
    "INCONNU": "Aucun dirigeant n'est enregistré pour ce cabinet. Demandez au support de Prospera de l'enregistrer.",
    "HORS_DU_CABINET": "Le dirigeant du cabinet n'a plus accès à Prospera. Un administrateur du cabinet peut lui rendre son accès. S'il est parti, demandez au support de Prospera d'enregistrer le nouveau.",
    "SANS_LE_ROLE": "{nom}, dirigeant du cabinet, n'est plus associé. Un administrateur du cabinet peut lui rendre ce rôle. Si le dirigeant a changé, demandez au support de Prospera d'enregistrer le nouveau.",
    "ABSENT": "Seul le dirigeant du cabinet fixe jusqu'où chaque associé peut déléguer à l'automatisation.",
}}
for etat_, phrase_ in DIRIGEANT["phrases"].items():
    if ("{nom}" in phrase_) != (etat_ in ("ENREGISTRE", "FONDATEUR", "SANS_LE_ROLE")):
        stop("dirigeant : le nom n'est servi que pour ENREGISTRE, FONDATEUR et SANS_LE_ROLE (" + etat_ + ")")

F192 = {"types": TYPES, "mandats": MANDATS, "executions": EXECS, "regles": REGLES192, "arbitrage": ARB, "borne": BORNE,
        "interrupteur": {"coupePar": "Awa Diallo", "coupeLe": "2026-12-16T10:52"}, "acceptation30j": 96,
        "dossiers": ["Ets Kossi Distribution", "Pharmacie du Golfe", "Menuiserie Togblé", "Boutique Adjo", "Boulangerie Tokoin"],
        "autorite": {"Awa Diallo": {"plafond": 5000000, "fixePar": "Awa Diallo", "fixeLe": "2026-11-20"}},
        "delegue": DELEGUE, "resteDelegable": 5000000 - DELEGUE,
        "charges": {"Kofi Santos": ["Ets Kossi Distribution", "Menuiserie Togblé", "Boulangerie Tokoin"]},
        "dirigeant": DIRIGEANT}

DATA = {"auj": AUJ, "cabinet": CAB, "f191": F191, "f192": F192}
out = json.dumps(DATA, ensure_ascii=False, separators=(",", ":"))
if "--ecrire" in sys.argv:
    motif = re.compile(r'(<script type="application/json" id="lot9dData">)(.*?)(</script>)', re.S)
    if not motif.search(H):
        stop("#lot9dData absent du prototype")
    H2 = motif.sub(lambda m: m.group(1) + out + m.group(3), H, count=1)
    with io.open(CHEMIN, "w", encoding="utf-8", newline="") as fh:
        fh.write(H2)
    sys.stderr.write("lot9dData écrit (%d octets)\n" % len(out))
else:
    sys.stdout.buffer.write(out.encode("utf-8"))
