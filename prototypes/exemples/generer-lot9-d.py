#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lot 9 de D : les chiffres des maquettes FE-191 et FE-192 (données de #lot9dData), dans la vue « Espace applicatif ».

  - FE-191 (EPIC-117, STORY-1279 et 1280) : l'imputation proposée à chaque écriture du brouillard d'Ets Kossi Distribution
    (compte, TVA, axe ; provenance « Règle n° k » de FE-170, « IA » avec sa confiance, article cité) et le lettrage proposé
    (paires et groupes de rapprochement) ; forme de `proposition.schema.json` (contrats-ia-v2) ;
  - FE-192 (EPIC-254, STORY-1281 et 1282) : les types d'action, les mandats bornés (périmètre, plafond du mois, plafond par
    action, échéance), l'interrupteur, le journal des exécutions, la file d'arbitrage bornée, les automatisations planifiées.

Lit dans le prototype, sans rien recopier : le plan UNIQUE d'Ets Kossi (#planDossierData) et les règles d'affectation de
FE-170 (#rgData). Organisations, personnes et montants sont FICTIFS (démonstration). Le script s'arrête si :
  - un compte proposé n'est pas au plan d'Ets Kossi, ou une écriture n'est pas équilibrée ;
  - une TVA récupérable n'est pas 18 % de la base, ou une TVA non récupérable n'est pas comprise dans la charge ;
  - une proposition « Règle n° k » ne donne pas le compte, la TVA et l'axe de la règle k de FE-170, ou cite une règle
    inactive ; une proposition « IA » n'a ni confiance ni facteurs ; un article cité n'a pas son texte ;
  - un lettrage « prêt » n'est pas équilibré, ou un écart annoncé n'est pas la différence des deux côtés ;
  - le lot « prêtes » n'est pas exactement l'ensemble des propositions complètes et sans réserve ;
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
def achat(ht, tva_regime):
    """Lignes d'une facture d'achat : charge, TVA, fournisseur. Rend (lignes sans la charge, tva, ttc)."""
    tva = ht * TAUX // 100
    if ht * TAUX % 100:
        stop("TVA non entière")
    return tva, ht + tva


ECR = []


def ecriture(id_, date, libelle, arrivee, tiers, prop, compte_attente, montant=None):
    lib(compte_attente)
    ECR.append({"id": id_, "date": date, "lib": libelle, "arrivee": arrivee, "tiers": tiers, "actuel": compte_attente, "prop": prop,
                "montant": prop["total"] if prop else montant})


def p_achat(pid, ht, compte, tva, axe, tiers_compte, tiers_lib, **k):
    t, ttc = achat(ht, tva)
    if tva == "RECUPERABLE":
        lignes = [[compte, lib(compte), ht, 0], ["4452", lib("4452"), t, 0], [tiers_compte, tiers_lib, 0, ttc]]
    elif tva == "NON_RECUPERABLE":
        lignes = [[compte, lib(compte), ttc, 0], [tiers_compte, tiers_lib, 0, ttc]]
    else:
        stop("régime de TVA inconnu")
    d = {"id": pid, "compte": compte, "compteLib": lib(compte), "tva": tva, "tvaMontant": t, "base": ht, "axe": axe, "lignes": lignes, "total": ttc}
    d.update(k)
    return d


def p_simple(pid, compte, montant, contre, contre_lib, sens, axe=None, **k):
    lignes = [[compte, lib(compte), montant, 0], [contre, contre_lib, 0, montant]] if sens == "D" else [[contre, contre_lib, montant, 0], [compte, lib(compte), 0, montant]]
    d = {"id": pid, "compte": compte, "compteLib": lib(compte), "tva": "AUCUNE", "tvaMontant": 0, "base": montant, "axe": axe, "lignes": lignes, "total": montant}
    d.update(k)
    return d


def regle(n):
    r = REGLES.get(n)
    if not r:
        stop("règle %d inconnue de FE-170" % n)
    a = r["alors"]
    qui = r["si"]["tiers"][0] if r["si"]["tiers"] else " ou ".join(r["si"]["libelle"])
    return {"n": n, "texte": qui + " → " + a["compte"], "portee": "du dossier" if r["portee"] == "dossier" else "du cabinet",
            "par": r["versions"][-1]["par"], "le": r["versions"][-1]["le"], "statut": r["statut"]}


CALC = "2026-12-16T07:05"
EXP = "2026-12-23"


ecriture("e-01", "2026-12-10", "SODIGAZ : gaz du mois 12, facture G-1212", "Facture déposée par le client le 11/12/2026", "SODIGAZ",
         p_achat("p-9101", 80000, "6053", "RECUPERABLE", "Dépôt de Kara", "401", "Fournisseur SODIGAZ", origine="REGLE", regle=regle(5),
                 calculeLe=CALC, expireLe=EXP), "471")
ecriture("e-02", "2026-12-05", "CEET : facture 12/2026", "Facture déposée par le client le 06/12/2026", "CEET",
         p_achat("p-9102", 90000, "6052", "RECUPERABLE", None, "401", "Fournisseur CEET", origine="REGLE", regle=regle(1),
                 calculeLe=CALC, expireLe=EXP), "471")
ecriture("e-03", "2026-12-08", "TOGOCOM : abonnement internet, décembre", "Facture déposée par le client le 09/12/2026", "TOGOCOM",
         p_achat("p-9103", 25000, "628", "RECUPERABLE", None, "401", "Fournisseur TOGOCOM", origine="MODELE", confiance=0.93,
                 facteurs=["six factures TOGOCOM passées en 628 depuis mai 2026", "libellé : « abonnement internet »", "TVA de 18 % lue sur la facture"],
                 calculeLe=CALC, expireLe=EXP), "471")
ecriture("e-04", "2026-12-12", "TOTAL TOGO : carburant, bon 4471", "Facture déposée par le client le 13/12/2026", "TOTAL TOGO",
         p_achat("p-9104", 45000, "6041", "NON_RECUPERABLE", "Dépôt de Kara", "401", "Fournisseur TOTAL TOGO", origine="MODELE", confiance=0.81,
                 facteurs=["huit bons TOTAL TOGO passés en 6041 depuis juin 2026", "le camion de livraison est rattaché au dépôt de Kara"],
                 article={"ref": "CGI art. 197, 7°", "texte": "les frais de carburant pour véhicules sont exclus du droit à déduction"},
                 aRelire="La règle n° 9 (en essai, pas encore activée) dit « TVA récupérable » ; l'article 197 l'exclut pour le carburant. Relisez avant d'accepter.",
                 calculeLe=CALC, expireLe=EXP), "471")
ecriture("e-05", "2026-12-14", "NSIA Assurances : multirisque boutique, 2027", "Facture déposée par le client le 14/12/2026", "NSIA ASSURANCES",
         p_simple("p-9105", "616", 120000, "401", "Fournisseur NSIA Assurances", "D", "Boutique de Bè", origine="MODELE", confiance=0.88,
                  facteurs=["libellé : « multirisque boutique »", "la police couvre la boutique de Bè", "les primes d'assurance d'Ets Kossi vont en 616"],
                  ecartee="La règle n° 4 du cabinet (assurance → 625) ne s'applique pas : 625 n'est pas au plan d'Ets Kossi Distribution.",
                  calculeLe=CALC, expireLe=EXP), "471")
ecriture("e-06", "2026-12-12", "Orabank : virement reçu « VIR PHARMA GOLFE »", "Import du relevé Orabank du 14/12/2026", "PHARMACIE DU GOLFE",
         p_simple("p-9106", "411", 185000, "521200", lib("521200"), "C", origine="MODELE", confiance=0.91,
                  facteurs=["libellé du virement : nom du client", "une facture ouverte de 185 000 F (FV-2026-298)", "ce client paie par virement Orabank depuis 2024"],
                  aussi="avalider", calculeLe=CALC, expireLe=EXP), "471")
ecriture("e-07", "2026-12-15", "Orabank : « FRAIS TENUE CPTE NOV »", "Import du relevé Orabank du 15/12/2026", "ORABANK",
         p_simple("p-9107", "631", 7500, "521200", lib("521200"), "D", origine="REGLE", regle=regle(3), calculeLe=CALC, expireLe=EXP), "471")
ecriture("e-08", "2026-12-12", "T-Money : paiement marchand « TMONEY 228 90 12 34 56 »", "Import du relevé T-Money du 14/12/2026", None, None, "471", 35000)

for e in ECR:
    p = e["prop"]
    if not p:
        continue
    d = sum(l[2] for l in p["lignes"])
    c = sum(l[3] for l in p["lignes"])
    if d != c or d != p["total"]:
        stop("écriture non équilibrée : " + e["id"])
    for l in p["lignes"]:
        lib(l[0])
    if p["tva"] == "RECUPERABLE" and p["tvaMontant"] != p["base"] * TAUX // 100:
        stop("TVA récupérable fausse : " + e["id"])
    if p["tva"] == "NON_RECUPERABLE" and p["lignes"][0][2] != p["base"] + p["tvaMontant"]:
        stop("TVA non récupérable hors de la charge : " + e["id"])
    if p["axe"] is not None and p["axe"] not in AXES:
        stop("axe inconnu : " + str(p["axe"]))
    if p["origine"] == "REGLE":
        r = REGLES[p["regle"]["n"]]
        if r["statut"] != "active":
            stop("proposition par une règle inactive : " + e["id"])
        a = r["alors"]
        if (a["compte"], a["tva"], a["axe"]) != (p["compte"], p["tva"], p["axe"]):
            stop("la proposition ne suit pas la règle %d : %s" % (p["regle"]["n"], e["id"]))
    elif p["origine"] == "MODELE":
        if not (p.get("confiance") and p.get("facteurs")):
            stop("proposition IA sans confiance ni facteurs : " + e["id"])
    if p.get("article") and not p["article"].get("texte"):
        stop("article sans texte")
# règle n° 9 en essai : elle n'a rien proposé, et le carburant la contredit (TVA)
if REGLES[9]["statut"] != "essai" or REGLES[9]["alors"]["tva"] != "RECUPERABLE":
    stop("la règle n° 9 de FE-170 a changé : revoir e-04")
if "625" in PLAN:
    stop("625 est au plan d'Ets Kossi : revoir e-05")

PRETES = [e["prop"]["id"] for e in ECR if e["prop"] and not e["prop"].get("aRelire")]
if PRETES != ["p-9101", "p-9102", "p-9103", "p-9105", "p-9106", "p-9107"]:
    stop("lot « prêtes » : " + ",".join(PRETES))

# ───────────────────────── FE-191 : le lettrage proposé ─────────────────────────
LETT = [
    {"id": "p-9111", "compte": "411", "tiers": "Supérette Bè", "origine": "REGLE",
     "regle": {"texte": "même montant, référence de la facture dans le libellé du paiement"},
     "gauche": [["Facture FV-2026-311 du 28/11/2026", 236000]], "droite": [["Flooz · encaissement du 10/12/2026, réf. FV311", 236000]], "aussi": "avalider"},
    {"id": "p-9112", "compte": "411", "tiers": "Hôtel du 2 Février", "origine": "MODELE", "confiance": 0.84,
     "facteurs": ["la somme de deux factures ouvertes égale le virement", "ce client règle souvent deux factures ensemble (4 fois en 2026)"],
     "gauche": [["Facture FV-2026-301 du 20/11/2026", 240000], ["Facture FV-2026-305 du 27/11/2026", 160000]], "droite": [["Orabank · virement du 15/12/2026", 400000]]},
    {"id": "p-9113", "compte": "401", "tiers": "CEET", "origine": "REGLE",
     "regle": {"texte": "même tiers, même montant, à moins de 30 jours"},
     "gauche": [["Facture CEET 11/2026 du 05/11/2026", 100300]], "droite": [["Orabank · prélèvement CEET du 03/12/2026", 100300]]},
    {"id": "p-9114", "compte": "401", "tiers": "M. AMEGAN", "origine": "REGLE",
     "regle": {"texte": "même tiers, même montant, à moins de 30 jours"},
     "gauche": [["Loyer boutique de Bè, décembre 2026", 75000]], "droite": [["Caisse boutique Bè · sortie du 02/12/2026", 75000]]},
    {"id": "p-9115", "compte": "411", "tiers": "Supermarché Champion Kara", "origine": "MODELE", "confiance": 0.62,
     "facteurs": ["même client, encaissement cinq jours après l'échéance", "aucune autre facture ouverte de ce client"],
     "gauche": [["Facture FV-2026-290 du 10/11/2026", 500000]], "droite": [["BOA · virement du 11/12/2026", 450000]],
     "ecart": 50000, "aRelire": "Il manque 50 000 F : escompte accordé, avoir oublié ou reste dû ? Accepter lettre en partiel ; les 50 000 F restent dus."},
]
for L in LETT:
    lib(L["compte"])
    g = sum(x[1] for x in L["gauche"])
    dr = sum(x[1] for x in L["droite"])
    L["total"] = g
    if L.get("ecart", 0) != g - dr:
        stop("écart de lettrage faux : " + L["id"])
    if not L.get("ecart") and g != dr:
        stop("lettrage déséquilibré : " + L["id"])
    if L["origine"] == "MODELE" and not (L.get("confiance") and L.get("facteurs")):
        stop("lettrage IA sans confiance : " + L["id"])
    L["calculeLe"] = CALC
    L["expireLe"] = EXP
LPRETS = [L["id"] for L in LETT if not L.get("aRelire")]
if LPRETS != ["p-9111", "p-9112", "p-9113", "p-9114"]:
    stop("lot de lettrages prêts")

MOTIFS = ["Mauvais compte, mauvaise TVA ou mauvais axe", "Pièce mal lue", "Doublon", "Déjà traité autrement", "Autre raison (dite au fil du dossier)"]
F191 = {"dossier": "Ets Kossi Distribution", "compta": "kossi", "taux": TAUX, "axes": AXES, "ecritures": ECR, "pretes": PRETES,
        "lettrages": LETT, "lprets": LPRETS, "motifs": MOTIFS,
        "comptesPlan": sorted([c for c in PLAN if re.match(r"^6", c)]), "libs": PLAN,
        "refus": {"p-9102": "Kofi Santos a déjà changé le compte de cette écriture, le 16/12/2026 à 10 h 12 : la proposition n'a pas été appliquée.",
                  "p-9107": "Cette proposition a expiré le 15/12/2026 à 18 h 00 : rien n'a été changé. Elle sera refaite au prochain import du relevé."}}
for k in F191["refus"]:
    if k not in PRETES:
        stop("refus hors du lot")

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
    {"id": "m-3", "nom": "Frais bancaires des relevés", "type": "frais", "perimetre": ["Ets Kossi Distribution"],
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
    ["2026-12-11T07:02", "m-1", "Ets Kossi Distribution", "Lettrage : loyer de Bè de décembre et sortie de caisse du 02/12/2026", 75000, "FAITE", None],
    ["2026-12-12T07:02", "m-1", "Ets Kossi Distribution", "Lettrage : facture FV-2026-287 (Hôtel Sarakawa) et virement du 11/12/2026", 620000, "PLAFOND_UNITE", None],
    ["2026-12-15T07:02", "m-1", "Ets Kossi Distribution", "Lettrage : facture FV-2026-298 et virement Orabank du 12/12/2026", 185000, "FAITE", None],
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
if (conso["m-1"], conso["m-2"]) != (1082300, 505000) or (MAN["m-1"]["pct"], MAN["m-2"]["pct"]) != (72, 25):
    stop("consommation des mandats : %s" % conso)
EXECS.reverse()   # le journal se lit du plus récent au plus ancien

REGLES192 = [
    {"id": "r-1", "nom": "Lettrer les rapprochements sûrs", "quand": "chaque jour à 7 h 00", "si": "même montant et même tiers, ou référence de la facture dans le libellé",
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
    {"id": "a-1", "regle": "r-1", "dossier": "Ets Kossi Distribution", "lib": "Lettrer la facture FV-2026-302 (Clinique Autel d'Elie) et le virement du 15/12/2026", "montant": 480000,
     "pourquoi": "Le plafond de décembre du mandat « Lettrages sûrs » serait dépassé : rien n'a été fait seul.", "le": "2026-12-16T07:02"},
    {"id": "a-2", "regle": "r-1", "dossier": "Ets Kossi Distribution", "lib": "Lettrer la facture FV-2026-287 (Hôtel Sarakawa) et le virement du 11/12/2026", "montant": 620000,
     "pourquoi": "Le montant dépasse le plafond par action du mandat (500 000 F) : rien n'a été fait seul.", "le": "2026-12-12T07:02"},
    {"id": "a-3", "regle": "r-2", "dossier": "Boulangerie Tokoin", "lib": "Inscrire au brouillard le loyer du fournil, décembre 2026", "montant": 350000,
     "pourquoi": "Ce dossier n'est pas dans le périmètre du mandat « Écritures récurrentes ».", "le": "2026-12-01T06:00"},
    {"id": "a-4", "regle": "r-3", "dossier": "Ets Kossi Distribution", "lib": "Inscrire au brouillard « FRAIS TENUE CPTE NOV » sur 631", "montant": 7500,
     "pourquoi": "Le mandat « Frais bancaires des relevés » a expiré le 30/11/2026 : la règle attend votre accord.", "le": "2026-12-15T09:14"},
    {"id": "a-5", "regle": "r-3", "dossier": "Ets Kossi Distribution", "lib": "Inscrire au brouillard « COMMISSION VIREMENT » sur 631", "montant": 2500,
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

F192 = {"types": TYPES, "mandats": MANDATS, "executions": EXECS, "regles": REGLES192, "arbitrage": ARB, "borne": BORNE,
        "interrupteur": {"coupePar": "Awa Diallo", "coupeLe": "2026-12-16T10:52"}, "acceptation30j": 96,
        "dossiers": ["Ets Kossi Distribution", "Pharmacie du Golfe", "Menuiserie Togblé", "Boutique Adjo", "Boulangerie Tokoin"],
        "autorite": {"Awa Diallo": 5000000}}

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
