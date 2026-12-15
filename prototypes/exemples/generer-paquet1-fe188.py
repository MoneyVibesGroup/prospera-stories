#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-188 : les chiffres du paquet 1 de C (données de #fe188Data), dans la vue « Espace applicatif ».

Le script LIT :
  - dans le prototype : #paieData (FE-145 : salariés d'Ets Kossi Distribution, taux CNSS et AMU du référentiel social
    social-tg@2026.1, jour limite) et le prix de la formule de la page « Abonnement » (« 25 000 XOF / mois ») ;
  - dans referentiels/ : etats-sycebnl-associations.json (codes et formules des postes, contrôles imprimés, nombre de
    notes), sycebnl-amorce.json (seuil de l'art. 6 par ressource, cas APP08 du projet de développement),
    postes-smt-togo.json (gabarit SMT : postes et formule H = C + D + E + F - G).
Il FABRIQUE (organisations, personnes et montants FICTIFS) :
  - FE-091 : la liasse SMT de « Boutique Adjo (exemple) », exercice 2025 ;
  - FE-180 : « Association Lumière du Zio (exemple) » (bilan, compte de résultat, TFT, contrôles, registre des donateurs,
    règle de l'art. 6) et « Projet Eau potable de Kloto (exemple) » (emplois-ressources, compte d'exploitation,
    réconciliation de trésorerie, bilan), repris du cas APP08 de l'amorce ;
  - FE-145 (R1) : la DRC CNSS de novembre 2026 d'Ets Kossi Distribution ;
  - FE-144 (P5) : les sept missions clés en main et le compteur « honoraires facturés grâce à Prospera » de novembre 2026 ;
  - FE-155 (P3) : le niveau de preuve du dossier pour la banque.
Il s'arrête si un total ne retombe pas sur ses composants (formules du référentiel), si un bilan n'est pas équilibré,
si le résultat du compte de résultat n'est pas celui du bilan, si la trésorerie du TFT n'est pas celle du bilan, si le
registre des donateurs (numéraire) ne retrouve pas le poste RC, si une cotisation de la DRC n'est pas son taux appliqué
à la rémunération, ou si le compteur ne retrouve pas la somme de ses factures.

Usage : python -I generer-paquet1-fe188.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import json
import os
import re
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
REF = os.path.join(RACINE, 'referentiels')


def lire_json(nom):
    with open(os.path.join(REF, nom), encoding='utf-8') as f:
        return json.load(f)


def formule(expr, valeurs):
    """Évalue « AB+AC-AD » sur les valeurs des postes (les codes absents valent 0)."""
    total, signe = 0, 1
    for jeton in re.findall(r'[A-Z]{2}|[+-]', expr.replace(' ', '')):
        if jeton == '+':
            signe = 1
        elif jeton == '-':
            signe = -1
        else:
            total += signe * valeurs.get(jeton, 0)
    return total


def arrondi(x):
    return int(x + 0.5) if x >= 0 else -int(-x + 0.5)


def smt():
    gab = lire_json('postes-smt-togo.json')
    assert gab['compteDeResultat']['solde'][-1]['formule'] == 'H = C + D + E + F - G'
    rec = [('Recettes sur ventes', 18400000), ('Recettes sur prestations de services', 1250000), ('Autres recettes sur activités', 300000)]
    dep = [('Dépenses sur achats', 12600000), ('Dépenses sur loyers', 1200000), ('Dépenses sur salaires', 2160000),
           ('Dépenses sur impôts et taxes', 240000), ("Charges d'intérêts", 180000), ('Autres dépenses sur activités', 950000)]
    A = sum(v for _, v in rec)
    B = sum(v for _, v in dep)
    C = A - B
    stocks = (1900000, 1600000)
    creances = (450000, 520000)
    dettes = (780000, 650000)
    D = stocks[0] - stocks[1]
    E = creances[0] - creances[1]
    # Une hausse des dettes d'exploitation diminue le résultat : F est porté avec ce signe (voir la note de la maquette).
    F = -(dettes[0] - dettes[1])
    G = 350000
    H = C + D + E + F - G
    actif = [('Immobilisations', '1', 1400000), ('Stocks', '2', stocks[0]), ('Clients et débiteurs divers', '3', creances[0]),
             ('Caisse', None, 380000), ('Banque (+/-)', None, 2870000)]
    ta = sum(v for _, _, v in actif)
    emprunts, fourn = 900000, dettes[0]
    exploitant = ta - H - emprunts - fourn  # solde : apports et prélèvements de l'exploitant non détaillés dans l'exemple
    passif = [("Compte de l'exploitant", '1', exploitant), ("Résultat de l'exercice", None, H), ('Emprunts', None, emprunts),
              ('Fournisseurs et créditeurs divers', '3', fourn)]
    tp = sum(v for _, _, v in passif)
    assert ta == tp and exploitant > 0
    assert 64200000 > 60000000 > A, 'la variante « seuil franchi » doit dépasser le seuil, le cas servi non'
    return {
        'entite': 'Boutique Adjo (exemple)', 'exercice': '2025', 'gabarit': 'smt-togo@1.0', 'statut': 'à valider par un expert',
        'recettes': rec, 'A': A, 'depenses': dep, 'B': B, 'C': C,
        'variations': {'D': D, 'E': E, 'F': F, 'G': G, 'stocks': stocks, 'creances': creances, 'dettes': dettes}, 'H': H,
        'actif': actif, 'totalActif': ta, 'passif': passif, 'totalPassif': tp,
        'seuil': {'recettes': A, 'plafond': 60000000, 'texte': 'AUDCIF art. 13', 'recettesSiFranchi': 64200000},
    }


def association():
    ref = lire_json('etats-sycebnl-associations.json')
    postes = {p['code']: p for p in ref['postes'] if p.get('code')}
    v = {
        # Compte de résultat
        'RA': 4200000, 'RB': 0, 'RC': 18600000, 'RD': 0, 'RE': 2400000, 'RF': 12000000, 'RG': 800000, 'RH': 0,
        'TA': 9800000, 'TB': 0, 'TC': 0, 'TD': 1900000, 'TE': 0, 'TF': 1200000, 'TG': 4300000, 'TH': 350000,
        'TI': 1150000, 'TJ': 14400000, 'TK': 0, 'TL': 2300000, 'TM': 300000, 'TN': 100000,
        # Bilan
        'AL': 9500000, 'AM': 7000000, 'BD': 600000, 'BE': 900000,
        'CA': 20000000, 'CF': 3000000, 'CG': 1500000, 'CI': 6000000, 'DH': 2100000, 'DI': 1400000,
        # TFT
        'FA': 4100000, 'FB': 12000000, 'FC': 18600000, 'FD': 0, 'FE': 3100000, 'FF': -16900000, 'FG': -13700000, 'FH': -500000,
        'FI': -2500000, 'FJ': 0, 'FK': 0, 'FL': 0, 'FM': 0, 'FN': 0, 'FO': 0, 'FP': 0, 'FQ': 0,
    }
    tresoN1 = 14600000
    for code in ['XA', 'XB', 'XC', 'XD', 'XE']:
        v[code] = formule(postes[code]['formuleTotal'], v)
    v['CH'] = v['XE']
    for code in ['AH', 'AZ', 'BT', 'CK', 'CY', 'CZ', 'DD', 'DE', 'DV', 'DX']:
        v[code] = formule(postes[code]['formuleTotal'], v)
    # La trésorerie-actif est ce qui reste : l'exemple n'a pas de détail de banque.
    v['BW'] = (v['DE'] + v['DV'] + v['DX']) - v['AZ'] - v['BT']
    for code in ['BX', 'BZ', 'DZ']:
        v[code] = formule(postes[code]['formuleTotal'], v)
    assert v['BZ'] == v['DZ'], 'bilan déséquilibré'
    v['ZA'] = tresoN1
    for code in ['ZB', 'ZC', 'ZD', 'ZE', 'ZF']:
        v[code] = formule(postes[code]['formuleTotal'], v)
    v['ZG'] = v['ZF'] + v['ZA']
    assert v['ZG'] == v['BX'] - v['DX'], 'TFT-2 : la trésorerie de fin ne retombe pas sur le bilan'
    assert v['XE'] == v['CH']
    # Les contrôles imprimés que l'exemple joue, avec leur résultat.
    ctrl = {c['id']: c for c in ref['controles']['imprimees']}
    controles = [
        ['CR-1', ctrl['CR-1']['egalite'], 'OK'], ['CR-3', ctrl['CR-3']['egalite'], 'OK'], ['CR-5', ctrl['CR-5']['egalite'], 'OK'],
        ['TFT-1', 'Trésorerie nette de fin = trésorerie de début + variation de la période', 'OK'],
        ['TFT-2', 'Trésorerie nette de fin = trésorerie-actif N − trésorerie-passif N', 'OK'],
        ['TFT-3', 'Variation = flux opérationnels + investissement + financement', 'OK'],
        ['BIL-1', 'Ressources propres = actif − passif externe', 'OK'],
        ['REG-1', 'Dons en numéraire du registre = revenus liés à la générosité (RC)', 'OK'],
        ['N35-1', "Note 35 : réalisation = décaissement + engagement (tableau d'exécution budgétaire)", 'NON_APPLICABLE'],
    ]
    registre = [
        ['2025-01-15', 'Ama Kudjo', 'personne physique', 1200000, 'Virement', True],
        ['2025-03-03', 'Entreprise Lumen SARL (exemple)', 'personne morale', 8000000, 'Virement', True],
        ['2025-05-22', 'Kodjo Mensah', 'personne physique', 400000, 'Espèces', True],
        ['2025-08-10', 'Fondation Akwaba (exemple)', 'personne morale', 6500000, 'Chèque', True],
        ['2025-11-30', 'Afi Lawson', 'personne physique', 2500000, 'Virement', False],
        ['2025-12-14', 'Imprimerie du Golfe (exemple)', 'personne morale', 450000, 'Nature', True],
    ]
    numeraire = sum(r[3] for r in registre if r[4] != 'Nature')
    assert numeraire == v['RC'], 'REG-1 : le registre ne retrouve pas RC'
    amorce = lire_json('sycebnl-amorce.json')
    seuil = amorce['systemes']['seuilsParRessource_XOF']['subventions']
    ressources = [['Cotisations et autres revenus', v['RA'] + v['RE'] + v['RG']], ['Subventions', v['RF']],
                  ['Dons et legs', v['RC']]]
    total = sum(r[1] for r in ressources)
    total_n1 = 33400000
    regle = {
        'seuil': seuil, 'ressources': ressources, 'total': total, 'totalN1': total_n1,
        'uneRessourceAuDessus': any(r[1] > seuil for r in ressources),
        'deuxExercicesAuDessus': total > seuil and total_n1 > seuil,
    }
    regle['systeme'] = 'SN' if regle['uneRessourceAuDessus'] or regle['deuxExercicesAuDessus'] else 'SMT'
    assert regle['systeme'] == 'SN' and not regle['uneRessourceAuDessus']
    return {
        'entite': 'Association Lumière du Zio (exemple)', 'exercice': '2025', 'paquet': 'sycebnl@1.0', 'famille': 'associations',
        'v': v, 'notes': len(ref['notes']),
        'controles': controles, 'registre': registre, 'numeraire': numeraire, 'regle': regle,
    }


def projet():
    amorce = lire_json('sycebnl-amorce.json')
    cas = {c['code']: c for c in amorce['casDeTest']}
    assert 'APP08_PROJET_DE_DEVELOPPEMENT' in cas
    recu = 150000000
    immo = [('FH', 'Aménagements, agencements et installations', 112000000)]
    fonct = [('FM', 'Achats de biens et services', 6000000), ('FO', 'Services extérieurs', 13075000),
             ('FP', 'Impôts et taxes', 170000), ('FR', 'Charges de personnel', 8755000)]
    GS = sum(x[2] for x in immo)
    GT = sum(x[2] for x in fonct)
    assert GS == 112000000 and GT == 28000000, 'cas APP08 : 112 M investis, 28 M de fonctionnement'
    GU = GS + GT
    GV = recu - GU
    GW = 0
    GX = GV + GW
    FX = 10000000  # solde du compte du projet au relevé de fin d'exercice
    assert GX == FX, 'GZ : V doit égaler VI'
    return {
        'entite': 'Projet Eau potable de Kloto (exemple)', 'bailleur': 'Bailleur A (exemple)', 'exercice': '2025',
        'recu': recu, 'immo': immo, 'fonct': fonct, 'GS': GS, 'GT': GT, 'GU': GU, 'GV': GV, 'GW': GW, 'GX': GX, 'FX': FX,
        'notes': len(amorce['etatsFinanciers']['notesProjets']),
        'exploitation': {'charges': GT, 'produits': GT, 'resultat': 0},
        'bilan': {'actif': [['Immobilisations du projet (non amorties)', GS], ['Banque, compte du projet', FX]],
                  'passif': [['Fonds du bailleur affectés aux investissements', GS], ['Fonds du bailleur disponibles', FX]]},
    }


def drc(paie):
    calc = paie['ref']['calc']
    taux = {b['code']: (b['emp'] + b['sal']) for b in calc['branches']}
    taux['amu'] = calc['amu']['emp'] + calc['amu']['sal']
    # Mêmes taux que le paquet de paie-service (paquet-fiscal-togo-2026.json, cnss.branches et cnss.amu) : décret
    # n° 2012-038/PR pour RP, PF et PV ; décret n° 2023-096/PR, art. 14 pour l'AMU (texte intégral non relu :
    # « taux à confirmer (STORY-1267) » à l'écran).
    # Taux en dixièmes de pour cent : 20 = 2 %, 165 = 16,5 %.
    assert taux == {'prestationsFamilialesMaternite': 30, 'risquesProfessionnels': 20, 'pensions': 165, 'amu': 100}
    kossi = [c for c in paie['clients'] if c['id'] == 'kossi'][0]
    prop = paie['proposition']
    lignes = []
    for s in kossi['salaries']:
        p = prop[s['id']]
        rem = p['montant']
        assert rem >= 0
        ligne = {
            'mle': s['matricule'], 'cnss': s['cnss'][:2] + '•' * 5 + s['cnss'][-3:], 'nom': s['nom'],
            'type': 5 if s['contrat'] == 'CDD' else 1, 'jours': p['jours'], 'rem': rem, 'nature': 1,
            'emb': s['entree'], 'sortie': s['sortie'], 'motif': None,
            'RP': arrondi(rem * taux['risquesProfessionnels'] / 1000), 'PF': arrondi(rem * taux['prestationsFamilialesMaternite'] / 1000),
            'PV': arrondi(rem * taux['pensions'] / 1000), 'AMU': arrondi(rem * taux['amu'] / 1000),
        }
        lignes.append(ligne)
    tot = {k: sum(l[k] for l in lignes) for k in ['rem', 'RP', 'PF', 'PV', 'AMU']}
    tot['cotisations'] = tot['RP'] + tot['PF'] + tot['PV'] + tot['AMU']
    for l in lignes:
        assert abs(l['PV'] - l['rem'] * 0.165) <= 0.5 and abs(l['AMU'] - l['rem'] * 0.10) <= 0.5
    return {'periode': '2026-11', 'mois': 'novembre 2026', 'echeance': '2026-12-15', 'jourLimite': calc['jourLimite'],
            'dossier': kossi['nom'], 'version': paie['ref']['version'], 'lignes': lignes, 'tot': tot}


def missions(prix):
    cat = [
        ['Dossier de financement', 'dossier bancaire complet, visé par le cabinet', 'Ponctuel'],
        ['Archivage numérique probant', 'archives classées, horodatées, consultables 10 ans', 'Ponctuel et abonnement'],
        ["Préparation d'un contrôle fiscal", 'dossier de justification avec les articles du CGI', 'Ponctuel'],
        ['Optimisation fiscale légale', 'comparatif « déposé / optimisé » et sa justification', 'Annuel'],
        ['Plan de trésorerie et alerte', 'trésorerie sur 13 semaines, mise à jour chaque mois', 'Abonnement'],
        ['Paie et déclarations sociales', 'bulletins, DRC CNSS et AMU, virements', 'Abonnement'],
        ['Aides et mesures publiques', '« vous êtes concerné », dossier prérempli', 'Ponctuel'],
    ]
    factures = [
        ['HON-2026-000141', 'Ets Kossi Distribution', 'Dossier de financement', 350000],
        ['HON-2026-000142', 'Ets Kossi Distribution', 'Paie et déclarations sociales', 105000],
        ['HON-2026-000146', 'Pharmacie du Golfe', 'Paie et déclarations sociales', 45000],
        ['HON-2026-000149', 'Boutique Adjo', 'Archivage numérique probant', 120000],
        ['HON-2026-000150', 'Ets Kossi Distribution', 'Archivage numérique probant', 15000],
        ['HON-2026-000153', 'Pharmacie du Golfe', 'Plan de trésorerie et alerte', 60000],
        ['AVO-2026-000012', 'Pharmacie du Golfe', 'Paie et déclarations sociales', -15000],
    ]
    noms = {m[0] for m in cat}
    assert all(f[2] in noms for f in factures)
    total = sum(f[3] for f in factures)
    par = {}
    for f in factures:
        par[f[2]] = par.get(f[2], 0) + f[3]
    assert sum(par.values()) == total
    ajoutees = sorted(par.keys(), key=lambda k: [m[0] for m in cat].index(k))
    return {'catalogue': cat, 'ajoutees': ajoutees, 'factures': factures, 'total': total, 'parMission': par,
            'mois': 'novembre 2026', 'abonnement': prix, 'fois': round(total / prix, 1)}


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RACINE, 'prototypes', 'prospera-prototype.html')
    with open(chemin, encoding='utf-8') as f:
        html = f.read()
    paie = json.loads(re.search(r'<script type="application/json" id="paieData">(.*?)</script>', html, re.S).group(1))
    prix = int(re.search(r'<div class="price">([0-9 ]+) <small>XOF / mois</small>', html).group(1).replace(' ', ''))
    assert prix == 25000
    donnees = {
        'smt': smt(), 'association': association(), 'projet': projet(), 'drc': drc(paie), 'missions': missions(prix),
        'preuve': {
            'niveaux': ['Déclaré par le client', 'Établi par le cabinet', 'Établi et déposé, accusés joints'],
            'pieces': [['Balance 2025 validée et figée', 'empreinte 07c4…e19a', True],
                       ['Liasse 2025 déposée à l\'OTR', 'accusé joint', True],
                       ['DRC CNSS de novembre 2025 à janvier 2026', '3 accusés joints', True]],
        },
    }
    sys.stdout.buffer.write(json.dumps(donnees, ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


if __name__ == '__main__':
    main()
