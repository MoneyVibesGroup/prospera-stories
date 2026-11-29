#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-159 : les écritures proposées par les flux de l'entreprise (données de #ecrData du prototype).

Rien n'est écrit à la main côté montants. Le script LIT :
  - les factures, avoirs et encaissements d'honoraires (generer-honoraires-fe144.py, FE-144) ;
  - la paie clôturée de Ets Kossi Distribution (#paieData du prototype, FE-145) ;
  - le registre des immobilisations (registre-immobilisations-extrait-fe159.json, relevé de FE-097/098),
et en tire les écritures. Il s'arrête si une identité ne tient pas :
  - chaque écriture : total des débits = total des crédits ;
  - facture : TTC de l'écriture = TTC de la facture ; produits = HT ; TVA = TVA ; avoir : <= TTC d'origine ;
  - encaissement : montant = montant du paiement source ; lettrage <= reste de la facture ;
  - paie : total des charges de l'écriture = coût employeur du livre de paie ; totaux = ceux du livre ;
  - dotations : 685 000 + dotation de la cession (90 000) = dotation 2025 du registre (775 000) ;
  - cession : prix 300 000, valeur nette 45 000, plus-value 255 000 (les chiffres de FE-098).
Aucun numéro de compte n'est inventé : ceux du plan SYSCOHADA révisé du dépôt ou déjà portés par le prototype.

Usage : python generer-compta-fe159.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import importlib.util
import io
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
AUJ = '2026-11-29'
CLOS_JUSQUA = '2026-07-31'      # les mois jusqu'à juillet 2026 sont clos : leurs écritures sont déjà passées
PAR_DEF = 'Awa Diallo'
NATURE_SANS_COMPTE = 'Suivi fiscal trimestriel'

PLAN = {
    '411': 'Clients', '443': 'État, TVA facturée', '706': 'Services vendus', '707': 'Produits accessoires',
    '521': 'Banques locales', '571': 'Caisse siège social', '552': 'Monnaie électronique (mobile money)',
    '661': 'Rémunérations directes du personnel national', '664': 'Charges sociales',
    '422': 'Personnel, rémunérations dues', '421': 'Personnel, avances et acomptes', '431': 'Sécurité sociale',
    '433': 'Organismes sociaux (AMU)', '447': 'État, impôts retenus à la source',
    '681': "Dotations aux amortissements d'exploitation", '812': "Valeurs comptables des cessions d'immobilisations",
    '822': "Produits des cessions d'immobilisations", '485': "Créances sur cessions d'immobilisations",
    '2813': 'Amortissements des logiciels', '2831': 'Amortissements des bâtiments',
    '2835': 'Amortissements des aménagements', '2841': 'Amortissements du matériel',
    '2844': 'Amortissements du mobilier et du matériel de bureau', '2845': 'Amortissements du matériel de transport',
    '245': 'Matériel de transport',
}
CANAL = {'VIREMENT': ('521', 'BQ', 'par virement'), 'MOBILE_MONEY': ('552', 'MM', 'par mobile money'), 'ESPECES': ('571', 'CA', 'en espèces')}


def charger(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, os.path.join(ICI, chemin))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def verifier(e):
    d = sum(l['debit'] for l in e['lignes'])
    c = sum(l['credit'] for l in e['lignes'])
    assert d == c and d > 0, 'écriture déséquilibrée %s : %s / %s' % (e['id'], d, c)
    e['total'] = d
    return e


def ligne(compte, lib, debit=0, credit=0, **kw):
    assert compte is None or compte in PLAN, 'compte non porté par le plan ou le prototype : ' + str(compte)
    r = {'compte': compte, 'lib': lib, 'debit': debit, 'credit': credit}
    r.update(kw)
    return r


def passee(e, date):
    if date <= CLOS_JUSQUA:
        e['statut'] = 'PASSEE'
        e['validePar'] = PAR_DEF
        e['valideLe'] = date
    else:
        e['statut'] = 'PROPOSEE'
    return e


def construire(chemin):
    hon = charger('hon', 'generer-honoraires-fe144.py').construire(chemin)
    H = io.open(chemin, encoding='utf-8', newline='').read()
    paie = json.loads(re.search(r'<script type="application/json" id="paieData">(.*?)</script>', H, re.S).group(1))
    reg = json.load(io.open(os.path.join(ICI, 'registre-immobilisations-extrait-fe159.json'), encoding='utf-8'))
    cl = {c['id']: c for c in hon['clients']}
    fac = {f['id']: f for f in hon['factures']}
    E = []

    # ── 1. Honoraires du cabinet : factures émises, avoirs, encaissements ─────────────────────────────
    cab = {'id': 'cabinet', 'nom': hon['cabinet']['nom'], 'court': 'Notre propre comptabilité', 'exercice': 2026}
    for f in hon['factures']:
        if f['etat'] != 'EMISE':
            continue
        c = cl[f['client']]
        sans = NATURE_SANS_COMPTE in f['objet'] and f['emiseLe'] > CLOS_JUSQUA
        L = [ligne('411', c['nom'], debit=f['ttc'], aux=c['nom'], nif=c['nif']),
             ligne(None if sans else '706', f['objet'], credit=f['ht'], nature=f['objet'], aChoisir=sans),
             ligne('443', 'TVA facturée à 18 %', credit=f['tva'])]
        e = passee({'id': 'E-' + f['numero'], 'compta': 'cabinet', 'origine': 'FACTURE_EMISE', 'journal': 'VE', 'date': f['emiseLe'],
                    'piece': f['numero'], 'libelle': 'Facture ' + f['numero'] + ' · ' + c['nom'],
                    'source': {'type': 'facture', 'ref': f['numero'], 'id': f['id'], 'texte': 'De la facture ' + f['numero'], 'montant': f['ttc']},
                    'lignes': L}, f['emiseLe'])
        verifier(e)
        assert e['total'] == f['ttc'] and f['ht'] + f['tva'] == f['ttc'], 'TTC != TTC de la facture ' + f['numero']
        E.append(e)
        reste = f['ttc']
        for p in f['paiements']:
            cpt, jr, lib = CANAL[p['mode']]
            reste -= p['montant']
            assert reste >= 0, 'encaissement au-delà de la facture ' + f['numero']
            ep = passee({'id': 'E-ENC-%s-%s' % (f['numero'], p['date']), 'compta': 'cabinet', 'origine': 'ENCAISSEMENT', 'journal': jr, 'date': p['date'],
                         'piece': f['numero'], 'libelle': 'Encaissement ' + lib + ' · ' + c['nom'],
                         'source': {'type': 'facture', 'ref': f['numero'], 'id': f['id'], 'texte': 'De l\'encaissement affecté à la facture ' + f['numero'], 'montant': p['montant']},
                         'lignes': [ligne(cpt, 'Encaissement ' + lib, debit=p['montant']), ligne('411', c['nom'], credit=p['montant'], aux=c['nom'], nif=c['nif'])],
                         'lettrage': {'avec': f['numero'], 'mode': 'TOTAL' if reste == 0 else 'PARTIEL', 'reste': reste}}, p['date'])
            verifier(ep)
            assert ep['total'] == p['montant']
            E.append(ep)
    for a in hon['avoirs']:
        f = fac[a['facture']]
        c = cl[f['client']]
        assert a['ttc'] <= f['ttc']
        e = passee({'id': 'E-' + a['numero'], 'compta': 'cabinet', 'origine': 'FACTURE_EMISE', 'journal': 'VE', 'date': a['date'],
                    'piece': a['numero'], 'libelle': 'Avoir ' + a['numero'] + ' · ' + c['nom'],
                    'source': {'type': 'facture', 'ref': a['numero'], 'id': f['id'], 'texte': 'De l\'avoir ' + a['numero'] + ' (sur la facture ' + f['numero'] + ')', 'montant': a['ttc']},
                    'lignes': [ligne('706', 'Remise accordée', debit=a['ht']), ligne('443', 'TVA facturée à 18 %', debit=a['tva']),
                               ligne('411', c['nom'], credit=a['ttc'], aux=c['nom'], nif=c['nif'])],
                    'liee': f['numero'], 'partiel': a['ttc'] < f['ttc']}, a['date'])
        verifier(e)
        assert e['total'] == a['ttc']
        E.append(e)

    # ── 2. Paie clôturée : écriture du mois, tirée du livre de paie ───────────────────────────────────
    kos = [c for c in paie['clients'] if c['id'] == 'kossi'][0]
    kos_c = {'id': 'kossi', 'nom': kos['nom'], 'court': kos['nom'], 'exercice': 2026}
    MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']
    for ym in sorted(kos['periodes']):
        p = kos['periodes'][ym]
        if p['etat'] != 'CLOTUREE':
            continue
        B = p['bulletins']
        brut = sum(b['brut'] for b in B)
        sal_cnss = sum(c['sal'] for b in B for c in b['cot'])
        emp_cnss = sum(c['emp'] for b in B for c in b['cot'])
        amu_sal = sum(b['amu']['sal'] for b in B)
        amu_emp = sum(b['amu']['emp'] for b in B)
        impot = sum(b['irpp']['retenue'] for b in B)
        ret = sum(b['avance'] + b['retenue'] for b in B)
        net = sum(b['net'] for b in B)
        cout = sum(b['cout'] for b in B)
        liv = p['livre']
        assert (brut, impot, ret, net, cout) == (liv['brut'], liv['impot'], liv['retenues'], liv['net'], liv['cout']), 'écart avec le livre de paie ' + ym
        assert sal_cnss + amu_sal == liv['cotSal'] and emp_cnss + amu_emp == liv['cotEmp']
        L = [ligne('661', 'Salaires bruts du mois', debit=brut), ligne('664', 'Cotisations patronales (CNSS et AMU)', debit=emp_cnss + amu_emp),
             ligne('422', 'Net à payer au personnel', credit=net)]
        if ret:
            L.append(ligne('421', 'Avances et retenues reprises sur le net', credit=ret))
        L += [ligne('431', 'À verser à la CNSS (part salarié et part employeur)', credit=sal_cnss + emp_cnss),
              ligne('433', 'À verser pour l\'AMU (part salarié et part employeur)', credit=amu_sal + amu_emp),
              ligne('447', 'Impôt retenu sur les salaires, à reverser', credit=impot)]
        y, m = int(ym[:4]), int(ym[5:])
        dernier = [31, 29 if y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
        e = {'id': 'E-PAIE-' + ym, 'compta': 'kossi', 'origine': 'PAIE', 'journal': 'OD', 'date': '%s-%02d' % (ym, dernier),
             'piece': 'PAIE-' + ym, 'libelle': 'Paie de %s %d · %d bulletins' % (MOIS[m - 1], y, len(B)),
             'source': {'type': 'paie', 'ref': ym, 'texte': 'De la paie de %s %d, clôturée le %s/%s' % (MOIS[m - 1], y, p['clotureLe'][8:10], p['clotureLe'][5:7]), 'montant': cout},
             'lignes': L, 'statut': 'PROPOSEE', 'livre': {'cout': cout, 'brut': brut, 'net': net}}
        verifier(e)
        assert sum(l['debit'] for l in L if l['compte'] in ('661', '664')) == cout, 'PAIE_ECART_LIVRE ' + ym
        E.append(e)

    # ── 3. Immobilisations : dotations de l'exercice 2025 et cession de la camionnette ─────────────────
    biens = [b for b in reg['biens'] if not b[8]]
    dot_tot = sum(b[5] for b in biens)
    assert dot_tot == 775000, 'dotation 2025 du registre attendue : 775 000'
    ces = reg['cession']
    cb = [b for b in biens if b[0] == ces['bien']][0]
    dot_ces = cb[5]
    ordinaires = {}
    for b in biens:
        if b[0] != ces['bien'] and b[5]:
            ordinaires[b[3]] = ordinaires.get(b[3], 0) + b[5]
    ordinaires = dict(sorted(ordinaires.items()))
    tot_ord = sum(ordinaires.values())
    assert tot_ord + dot_ces == dot_tot
    L = [ligne('681', 'Dotations de l\'exercice 2025', debit=tot_ord)] + [ligne(k, PLAN[k], credit=v) for k, v in ordinaires.items()]
    E.append(verifier({'id': 'E-DOT-2025', 'compta': 'kossi', 'origine': 'AMORTISSEMENT', 'journal': 'OD', 'date': '2025-12-31', 'piece': 'DOT-2025',
                       'libelle': 'Dotations aux amortissements 2025',
                       'source': {'type': 'plan', 'ref': 'registre 2025', 'id': None, 'texte': 'Du plan d\'amortissement du registre (exercice 2025)', 'montant': tot_ord},
                       'lignes': L, 'statut': 'PROPOSEE', 'exercice': 2025}))
    brut, cumul, prix = cb[4], cb[6], ces['prix']
    vnc = brut - cumul
    pv = prix - vnc
    assert (prix, vnc, pv) == (300000, 45000, 255000), 'cession : chiffres de FE-098'

    def mk(i, lib, L2, mt, txt):
        return verifier({'id': 'E-CES-%d' % i, 'compta': 'kossi', 'origine': 'AMORTISSEMENT', 'journal': 'OD', 'date': ces['date'], 'piece': 'CESSION-' + cb[0],
                         'libelle': lib, 'source': {'type': 'plan', 'ref': cb[1], 'id': cb[0], 'texte': txt, 'montant': mt},
                         'lignes': L2, 'statut': 'PROPOSEE', 'exercice': 2025, 'cession': i})
    E.append(mk(1, 'Cession de la camionnette · dotation jusqu\'à la sortie',
                [ligne('681', 'Dotation du 01/01 au 30/06/2025 (180 jours)', debit=dot_ces), ligne('2845', PLAN['2845'], credit=dot_ces)], dot_ces,
                'De la cession de la camionnette (30/06/2025), dotation jusqu\'à la sortie'))
    E.append(mk(2, 'Cession de la camionnette · sortie du bien',
                [ligne('2845', PLAN['2845'], debit=cumul), ligne('812', PLAN['812'], debit=vnc), ligne('245', PLAN['245'], credit=brut)], brut,
                'De la cession de la camionnette (30/06/2025), sortie du bien'))
    E.append(mk(3, 'Cession de la camionnette · prix de vente',
                [ligne('485', PLAN['485'], debit=prix), ligne('822', PLAN['822'], credit=prix)], prix,
                'De la cession de la camionnette (30/06/2025), prix de vente'))

    E.sort(key=lambda e: (e['compta'], e['date'], e['id']))
    return {'auj': AUJ, 'clos': CLOS_JUSQUA, 'comptas': [kos_c, cab], 'plan': PLAN, 'choixProduit': ['706', '707'], 'ecritures': E,
            'registre': {'dotation2025': dot_tot, 'ordinaires': tot_ord, 'cession': dot_ces, 'prix': prix, 'vnc': vnc, 'plusValue': pv}}


if __name__ == '__main__':
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    sys.stdout.buffer.write(json.dumps(construire(chemin), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))
