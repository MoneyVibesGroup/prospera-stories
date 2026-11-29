#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-165 : le reporting mensuel du dirigeant (données de #mdrData du prototype).

Le script LIT :
  - le chiffre d'affaires et la TVA facturée d'Ets Kossi d'août à octobre, la caisse de fin de mois, l'état du
    rapprochement bancaire, les cotisations de la paie (FE-160, generer-compta-fe160.py) ;
  - les écritures de paie de septembre et d'octobre et les honoraires, encaissements et avoir du cabinet (FE-159) ;
  - les factures de clients en retard (FE-161, generer-compta-fe161.py) ;
et il CALCULE, mois par mois (janvier à octobre 2026, avec le même mois de 2025 pour Ets Kossi) : chiffre d'affaires,
coût des marchandises vendues, marge, charges, résultat du mois et cumulé, trésorerie, ce que les clients doivent et ce
qu'on doit, délais constatés, trésorerie à 30 et 60 jours.
Il s'arrête si :
  - le chiffre d'affaires d'août à octobre n'est pas celui de FE-160, ou si le CA du cabinet n'est pas celui de FE-159 ;
  - les charges de septembre ou d'octobre ne retombent pas sur la paie de FE-159 ; la caisse de fin de mois n'est pas
    celle de FE-160 (ou 420 000 au 31/07, ouverture de FE-162) ;
  - un total n'est pas la somme de ses parties (CA, charges, trésorerie, clients, fournisseurs), si le résultat n'est pas
    marge moins charges, si un cumul n'est pas la somme des mois ;
  - les clients en retard d'Ets Kossi ne retombent pas sur les factures de FE-161, ou ce que doit le cabinet au 29/11
    ne retombe pas sur FE-161 ;
  - la trésorerie à 30 ou 60 jours n'est pas celle de la formule.
Les séries de janvier à juillet, de 2025, de la banque et des fournisseurs sont des EXEMPLES DE DÉMONSTRATION (aucune
balance réelle). Aucun fichier de contribuable n'est lu.

Usage : python -I generer-compta-fe165.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import importlib.util
import json
import os
import sys
from datetime import date, timedelta

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
AUJ = '2026-11-29'
ANNEE = 2026
NMOIS = 10   # janvier à octobre : les mois que l'on peut clore avant le 29/11
PAR = 'Awa Diallo'


def charger(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, os.path.join(ICI, chemin))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def fin_de_mois(a, m):
    return (date(a, m + 1, 1) - timedelta(days=1)).isoformat() if m < 12 else '%d-12-31' % a


def r1000(x):
    return int(round(x / 1000.0)) * 1000


# ── Ets Kossi : séries de démonstration ──────────────────────────────────────────────────────────────
CA26 = [21800000, 20900000, 23200000, 22600000, 24000000, 25100000, 24800000, 24500000, 23100000, 26800000]
CA25 = [20400000, 19700000, 21900000, 21000000, 22300000, 23000000, 23600000, 27800000, 21500000, 24900000, 25600000, 28400000]
TAUX26 = [15.0, 14.8, 15.2, 14.9, 15.1, 14.7, 15.0, 15.1, 13.2, 15.4]       # marge sur les marchandises, en %
PERS26 = [1380000, 1380000, 1395000, 1395000, 1410000, 1410000, 1425000, 1440000, None, None]  # sept. et oct. : la paie de FE-159
LOY26 = [1130000, 1120000, 1150000, 1140000, 1160000, 1155000, 1170000, 1185000, 1190000, 1205000]
BANQUE26 = [5200000, 5650000, 6100000, 6020000, 6640000, 7010000, 7350000, 7910000, 7480000, 8330000]
CAISSE26_AVANT_AOUT = [310000, 350000, 280000, 395000, 360000, 440000, 420000]   # le 31/07 : 420 000 (ouverture de FE-162)
DOTATION_ANNUELLE = 685000   # FE-159 : dotations aux amortissements « ordinaires » de 2025, reprises pour 2026

# ── Le cabinet : ses propres charges ─────────────────────────────────────────────────────────────────
CAB_CHARGES = {'personnel': 25000, 'loyers': 30000, 'autres': 20000}
CAB_BANQUE_OUV = 2400000


def charges_kossi(ca, loy, pers, annee):
    return {'personnel': pers, 'loyers': loy, 'transports': r1000(ca * 0.021), 'impots': 130000 if annee == 2026 else 120000,
            'autres': 45000 if annee == 2026 else 40000, 'financiers': 40000 if annee == 2026 else 45000,
            'amort': DOTATION_ANNUELLE // 12 if annee == 2026 else 70000}


def mois_kossi(ca, taux, ch):
    serv, acc = r1000(ca * 0.03), r1000(ca * 0.01)
    march = ca - serv - acc
    marge_march = r1000(march * taux / 100.0)
    cout = march - marge_march
    marge = ca - cout
    tot = sum(ch.values())
    assert serv + acc + march == ca
    return {'ca': ca, 'caMarch': march, 'caServ': serv, 'caAcc': acc, 'cout': cout, 'marge': marge, 'charges': ch, 'chargesTot': tot,
            'resultat': marge - tot}


def construire(chemin):
    e159 = charger('e159', 'generer-compta-fe159.py').construire(chemin)
    e160 = charger('e160', 'generer-compta-fe160.py').construire(chemin)
    e161 = charger('e161', 'generer-compta-fe161.py').construire(chemin)
    ecr = e159['ecritures']

    # ── la paie de FE-159 : charges de personnel (661 + 664) et cotisations à payer (431 + 433 + 447) ──
    paie = {}
    for e in ecr:
        if e['compta'] == 'kossi' and e['origine'] == 'PAIE':
            m = int(e['date'][5:7])
            L = {l['compte']: (l['debit'] or 0, l['credit'] or 0) for l in e['lignes']}
            paie[m] = {'pers': L['661'][0] + L['664'][0], 'soc': sum(L[c][1] for c in ('431', '433', '447') if c in L)}
    assert set(paie) == {9, 10}, 'FE-159 : la paie de septembre et d\'octobre'
    assert paie[9]['soc'] == e160['dettes']['kossi']['10']['montant'], 'les cotisations de septembre ne sont pas celles de FE-160'
    ratio_soc = paie[9]['soc'] / float(paie[9]['pers'])

    # ── Ets Kossi 2026 ──
    K = []
    tva160 = e160['tvaKossi']
    for i in range(NMOIS):
        m = i + 1
        pers = PERS26[i] if PERS26[i] is not None else paie[m]['pers']
        ch = charges_kossi(CA26[i], LOY26[i], pers, 2026)
        x = mois_kossi(CA26[i], TAUX26[i], ch)
        x['m'] = m
        if str(m) in tva160:
            assert x['ca'] == tva160[str(m)]['ca'], 'le CA du mois %d n\'est pas celui de FE-160' % m
            x['tva'] = tva160[str(m)]['tva']
            x['tvaTaux'] = tva160[str(m)]['taux']
        else:
            x['tva'] = int(round(x['ca'] * 0.18))
            x['tvaTaux'] = 18.0
        assert x['tva'] == int(round(x['ca'] * x['tvaTaux'] / 100.0)), 'TVA du mois %d' % m
        if m in paie:
            assert x['charges']['personnel'] == paie[m]['pers']
        x['sociales'] = paie[m]['soc'] if m in paie else r1000(pers * ratio_soc)
        x['sociales_estime'] = m not in paie
        K.append(x)
    assert DOTATION_ANNUELLE == e159['registre']['ordinaires']

    # ── Ets Kossi 2025 (même mois) ──
    K25 = []
    for i in range(12):
        m = i + 1
        taux = 14.5 if m == 8 else 14.8
        ch = charges_kossi(CA25[i], 1050000 + 8000 * m, 1300000 + 5000 * m, 2025)
        x = mois_kossi(CA25[i], taux, ch)
        x['m'] = m
        K25.append(x)

    # ── trésorerie d'Ets Kossi ──
    caisse160 = e160['caisse']['kossi']
    banque160 = e160['banque']['kossi']
    for i in range(NMOIS):
        m = i + 1
        if m <= 7:
            caisse = CAISSE26_AVANT_AOUT[i]
            etat = 'FAIT'
        else:
            caisse = caisse160[str(m)]['cloture']
            etat = banque160[str(m)]['etat']
        if m == 7:
            assert caisse == 420000 == caisse160['8']['ouverture'], 'la caisse du 31/07 n\'est pas l\'ouverture de FE-162'
        K[i]['tresorerie'] = {'banque': BANQUE26[i], 'caisse': caisse, 'mm': 0, 'banqueEtat': etat}
        K[i]['tresorerie']['total'] = BANQUE26[i] + caisse
    assert K[7]['tresorerie']['caisse'] == 390000 and K[9]['tresorerie']['caisse'] == 250000
    # le mobile money d'Ets Kossi n'existe qu'à partir du 01/11 (ouverture des portefeuilles, FE-162) : rien avant

    # ── clients et fournisseurs d'Ets Kossi ──
    fact = [(f['num'], f['ech'], f['ttc'], cl['nom']) for cl in e161['creances']['kossi'] for f in cl['factures']]
    for i in range(NMOIS):
        m = i + 1
        fin = fin_de_mois(ANNEE, m)
        d0 = date.fromisoformat(fin)
        # une facture existe à la fin du mois si elle a été émise (échéance moins 30 jours) ; en retard de plus de 30 jours
        # si son échéance + 30 jours est passée ; échue (retard de 30 jours ou moins) sinon si l'échéance est passée
        emises = [f for f in fact if date.fromisoformat(f[1]) - timedelta(days=30) <= d0]
        tard = sum(f[2] for f in emises if date.fromisoformat(f[1]) + timedelta(days=30) < d0)
        recent = sum(f[2] for f in emises if date.fromisoformat(f[1]) <= d0 <= date.fromisoformat(f[1]) + timedelta(days=30))
        a_venir = sum(f[2] for f in emises if date.fromisoformat(f[1]) > d0)
        courant = r1000(K[i]['ca'] * 1.18 * 0.80)
        c30 = r1000(courant * 0.7)
        cli = {'tard': tard, 'recent': recent, 'courant': courant, 'c30': c30, 'c60': courant - c30, 'aVenir': a_venir,
               'total': tard + recent + a_venir + courant}
        ach = int(round((K[i]['cout'] + K[i]['charges']['transports'] + K[i]['charges']['loyers']) * 1.18))
        ftot = r1000(ach * 0.55)
        fech = r1000(ftot * 0.12)
        f30 = r1000((ftot - fech) * 0.6)
        fou = {'total': ftot, 'echus': fech, 'f30': f30, 'f60': ftot - fech - f30, 'achatsTtc': ach}
        assert fou['echus'] + fou['f30'] + fou['f60'] == fou['total']
        K[i]['clients'], K[i]['fournisseurs'] = cli, fou
        caTtc = K[i]['ca'] * 1.18
        K[i]['delaiClients'] = int(round(cli['total'] / caTtc * 30))
        K[i]['delaiFournisseurs'] = int(round(ftot / float(ach) * 30))
        K[i]['recoit'] = cli['tard'] + cli['recent']
    assert K[9]['clients']['tard'] > 0
    # ce que FE-161 appelle « en retard » au 29/11 se retrouve en additionnant ses factures
    aujd = date.fromisoformat(AUJ)
    assert sum(f[2] for f in fact if date.fromisoformat(f[1]) <= aujd) == sum(
        f['ttc'] for cl in e161['creances']['kossi'] for f in cl['factures'] if f['jours'] >= 0), 'FE-161 : les factures échues'

    # ── le cabinet ──
    cab = [e for e in ecr if e['compta'] == 'cabinet']
    C = []
    banque = CAB_BANQUE_OUV
    for i in range(NMOIS):
        m = i + 1
        fin = fin_de_mois(ANNEE, m)
        ds = '%d-%02d' % (ANNEE, m)
        ca = sum((l['credit'] or 0) - (l['debit'] or 0) for e in cab if e['date'].startswith(ds) and e['origine'] == 'FACTURE_EMISE' for l in e['lignes'] if l['compte'] not in ('411', '443'))
        if m in (8, 9, 10):
            assert ca == e160['tvaCabinet'][str(m)]['ca'], 'le CA du cabinet de %d n\'est pas celui de FE-160' % m
        ch = dict(CAB_CHARGES)
        tot = sum(ch.values())
        sold = {c: sum((l['debit'] or 0) - (l['credit'] or 0) for e in cab if e['date'] <= fin for l in e['lignes'] if l['compte'] == c)
                for c in ('521', '571', '552', '411')}
        banque_m = CAB_BANQUE_OUV + sold['521'] - sum(sum(CAB_CHARGES.values()) for _ in range(m))
        ca_m = ca
        x = {'m': m, 'ca': ca_m, 'caMarch': 0, 'caServ': ca_m, 'caAcc': 0, 'cout': 0, 'marge': ca_m, 'charges': ch, 'chargesTot': tot,
             'resultat': ca_m - tot, 'tva': 0, 'tvaTaux': 18.0, 'sociales': 0, 'sociales_estime': False}
        x['tresorerie'] = {'banque': banque_m, 'caisse': sold['571'], 'mm': sold['552'], 'banqueEtat': 'FAIT', 'total': banque_m + sold['571'] + sold['552']}
        # clients : factures émises, moins encaissements, avoirs ; en retard de plus de 30 jours selon l'échéance (date + 30 jours)
        emises = [e for e in cab if e['origine'] == 'FACTURE_EMISE' and e['date'] <= fin and (e['lignes'][0]['debit'] or 0) > 0]
        paye = {}
        for e in cab:
            if e['origine'] == 'ENCAISSEMENT' and e['date'] <= fin:
                num = e['id'].split('-')[2] + '-' + e['id'].split('-')[3] + '-' + e['id'].split('-')[4]
                paye[num] = paye.get(num, 0) + (e['lignes'][1]['credit'] or 0)
        tard = recent = avenir = 0
        for e in emises:
            num = e['id'][2:]
            reste = e['lignes'][0]['debit'] - paye.get(num, 0)
            if reste <= 0:
                continue
            ech = date.fromisoformat(e['date']) + timedelta(days=30)
            d0 = date.fromisoformat(fin)
            if ech + timedelta(days=30) < d0:
                tard += reste
            elif ech <= d0:
                recent += reste
            else:
                avenir += reste
        avoirs = sum((e['lignes'][2]['credit'] or 0) for e in cab if e['id'].startswith('E-AVO') and e['date'] <= fin)
        total = tard + recent + avenir - avoirs
        assert total == sold['411'], 'les clients du cabinet à fin %d ne retombent pas sur le compte 411 de FE-159 (%d / %d)' % (m, total, sold['411'])
        cli = {'tard': tard, 'recent': recent, 'courant': avenir - avoirs, 'c30': avenir - avoirs, 'c60': 0, 'aVenir': 0, 'total': total}
        x['clients'] = cli
        x['fournisseurs'] = {'total': CAB_CHARGES['loyers'], 'echus': 0, 'f30': CAB_CHARGES['loyers'], 'f60': 0, 'achatsTtc': sum(CAB_CHARGES.values())}
        x['delaiClients'] = int(round(total / (max(ca_m, 1) * 1.18) * 30)) if ca_m else 0
        x['delaiFournisseurs'] = 30
        x['recoit'] = tard + recent
        C.append(x)
    # le 29/11, ce que doit le cabinet à ses clients retombe sur FE-161 (factures de honoraires non payées, avoir inclus au 10/11)
    tot_cab_161 = sum(f['ttc'] for cl in e161['creances']['cabinet'] for f in cl['factures'])
    assert tot_cab_161 == e161['attendu']['cabinet']['ttc'], 'FE-161 : total du cabinet'
    sold_auj = sum((l['debit'] or 0) - (l['credit'] or 0) for e in cab for l in e['lignes'] if l['compte'] == '411')
    avoirs161 = sum(a['ttc'] for a in e161['avoirs']['cabinet'])
    assert sold_auj == tot_cab_161 - avoirs161, "ce que doit le cabinet au 29/11 : factures de FE-161 moins l'avoir"
    ecart_cab_161 = sold_auj - tot_cab_161

    # ── identités ──
    for nom, S in (('kossi', K), ('cabinet', C), ('kossi2025', K25)):
        cumul = 0
        for x in S:
            ch = x['charges']
            assert x['chargesTot'] == sum(ch.values()), nom
            assert x['marge'] == x['ca'] - x['cout'], nom
            assert x['resultat'] == x['marge'] - x['chargesTot'], nom
            assert x['caMarch'] + x['caServ'] + x['caAcc'] == x['ca'], nom
            cumul += x['resultat']
            x['cumulResultat'] = cumul
        c2 = 0
        for x in S:
            c2 += x['ca']
            x['cumulCa'] = c2
        assert S[-1]['cumulCa'] == sum(x['ca'] for x in S)
        assert S[-1]['cumulResultat'] == sum(x['resultat'] for x in S)
    for S in (K, C):
        for x in S:
            t = x['tresorerie']
            assert t['total'] == t['banque'] + t['caisse'] + t['mm']
            cl, fo = x['clients'], x['fournisseurs']
            assert cl['total'] == cl['tard'] + cl['recent'] + cl['aVenir'] + cl['courant'] if S is K else True
            # trésorerie à 30 et 60 jours : ce qui est échu et à échéance sous 30 jours, moins ce qu'on doit
            t30 = t['total'] + cl['tard'] + cl['recent'] + cl['c30'] - (fo['echus'] + fo['f30'] + x['sociales'])
            t60 = t30 + cl['c60'] + cl['aVenir'] * 0 - fo['f60']
            x['tresoA30'] = t30
            x['tresoA60'] = t60
            x['tresoA30Prudent'] = t30 - cl['tard']
            x['tresoA60Prudent'] = t60 - cl['tard']
            assert t60 - t30 == cl['c60'] - fo['f60']

    # l'état du rapprochement bancaire vient de FE-160 pour août à octobre
    assert [K[i]['tresorerie']['banqueEtat'] for i in (7, 8, 9)] == ['FAIT', 'A_FAIRE', 'FAIT']

    # ── chaque mois sait s'il a un point d'attention venant de FE-160 ──
    attente = e160['attente471']['kossi']
    for i in range(NMOIS):
        m = i + 1
        pts = []
        if str(m) in attente:
            pts.append({'k': 'attente', 'montant': attente[str(m)]['solde']})
        if str(m) in tva160 and tva160[str(m)]['taux'] != 18.0:
            pts.append({'k': 'tva', 'taux': tva160[str(m)]['taux']})
        if str(m) in caisse160 and caisse160[str(m)]['mini'] < 0:
            pts.append({'k': 'caisse', 'montant': caisse160[str(m)]['mini'], 'le': caisse160[str(m)]['jourMini']})
        if K[i]['tresorerie']['banqueEtat'] == 'A_FAIRE':
            pts.append({'k': 'banque'})
        K[i]['points'] = pts
    for x in C:
        x['points'] = []

    # ── l'envoi : mois déjà envoyés au départ (janvier à juin pour Ets Kossi, janvier à mars pour le cabinet) ──
    envois = {'kossi': [], 'cabinet': []}
    for m in range(1, 7):
        envois['kossi'].append({'m': m, 'le': '%d-%02d-12' % (ANNEE, m + 1), 'par': PAR, 'canal': 'email', 'a': 'au dirigeant d’Ets Kossi Distribution'})
    for m in range(1, 4):
        envois['cabinet'].append({'m': m, 'le': '%d-%02d-12' % (ANNEE, m + 1), 'par': PAR, 'canal': 'email', 'a': 'aux associés du cabinet'})

    oblig = {'cnssJour': 15, 'cnssSource': 'paquet fiscal : au plus tard le 15 du mois suivant', 'tvaDateAConfirmer': True}
    clm = e160['mois']
    return {
        'auj': AUJ, 'annee': ANNEE, 'par': PAR, 'nMois': NMOIS,
        'comptas': [{'id': 'kossi', 'nom': 'Ets Kossi Distribution', 'court': 'Ets Kossi Distribution', 'dirigeant': 'le dirigeant d’Ets Kossi Distribution', 'a': 'au dirigeant d’Ets Kossi Distribution', 'canal': 'email'},
                    {'id': 'cabinet', 'nom': 'Cabinet Diallo & Associés', 'court': 'Notre propre comptabilité', 'dirigeant': 'les associés du cabinet', 'a': 'aux associés du cabinet', 'canal': 'email'}],
        'closJusquaMois': 7,
        'mois': {'kossi': K, 'cabinet': C}, 'n1': {'kossi': K25, 'cabinet': None},
        'premierMoisCabinet': 2,
        'envois': envois, 'oblig': oblig,
        'libelles': {'personnel': 'Les salaires et cotisations', 'loyers': 'Loyers, énergie, assurances et services', 'transports': 'Les transports',
                     'impots': 'Impôts et taxes', 'autres': 'Autres charges', 'financiers': 'Intérêts de l\'emprunt', 'amort': 'Le matériel qui s\'use (amortissements)'},
        'attendu': {'tvaKossi': {k: v['ca'] for k, v in tva160.items()}, 'paie': {str(m): paie[m]['pers'] for m in paie},
                    'caisseKossi': {str(m): K[m - 1]['tresorerie']['caisse'] for m in (8, 9, 10)}, 'ecartCabinet161': ecart_cab_161,
                    'caCabinet': {str(x['m']): x['ca'] for x in C}, 'clients161': tot_cab_161},
    }


if __name__ == '__main__':
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    sys.stdout.buffer.write(json.dumps(construire(chemin), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))
