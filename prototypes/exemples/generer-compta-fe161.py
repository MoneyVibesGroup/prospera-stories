#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-161 : dépréciations, provisions et travaux d'inventaire (données de #fxeData du prototype).

Rien n'est écrit à la main côté montants qui puisse se calculer. Le script LIT :
  - les factures d'honoraires, leurs encaissements et l'avoir du cabinet (generer-honoraires-fe144.py, FE-144) : la balance
    âgée de « notre propre comptabilité » est calculée dessus, puis recoupée avec le compte 411 des écritures de FE-159 ;
  - les libellés des comptes (plan SYCEBNL du dépôt pour 6594, 7594, 651, 6911, 7911, 191, 1981, 1988 ; plan du prototype pour
    411, 416, 491, 443) ;
et il CALCULE : l'ancienneté de chaque créance depuis son échéance, la tranche, le besoin de dépréciation sur la base HORS TAXE
(STORY-1150 AC-2), la différence avec l'existant (AC-3), les écritures de dotation, de reprise et de reclassement en client
douteux (AC-4), puis le besoin de chaque provision pour risque (les trois conditions, STORY-1151 AC-2).
Il s'arrête si :
  - une écriture ne balance pas ; dotation - reprise ≠ besoin - existant ;
  - une facture a HT + TVA ≠ TTC, ou une tranche ne reçoit pas la facture que son ancienneté lui donne ;
  - le barème de départ n'est pas croissant de 0 à 100 ;
  - la balance âgée du cabinet, moins ses avoirs, n'est pas le solde du compte 411 des écritures de FE-159 ;
  - une provision est proposée sans ses trois conditions, ou un compte n'est pas porté par un plan du dépôt.
Le barème (0 / 25 / 50 / 75 / 100 %) est celui de STORY-1150 AC-1 : « proposé, à valider par l'expert ». Le jour 30 n'est dans
aucune tranche du document : la maquette le range avec « moins de 30 jours » (0 %), à confirmer par C.
Les clients et factures d'Ets Kossi Distribution sont des DONNÉES DE DÉMONSTRATION (aucun fichier de contribuable).

Usage : python generer-compta-fe161.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import datetime
import importlib.util
import io
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
AUJ = '2026-11-29'
PAR_DEF = 'Awa Diallo'
TX_TVA = 18

BAREME = [  # STORY-1150 AC-1 : valeurs proposées, a-valider-par-expert
    {'code': 'T0', 'lib': "Moins de 30 jours (ou pas encore dû)", 'court': 'Moins de 30 j', 'de': None, 'a': 30, 'taux': 0},
    {'code': 'T1', 'lib': 'De 31 à 90 jours', 'court': '31 à 90 j', 'de': 31, 'a': 90, 'taux': 25},
    {'code': 'T2', 'lib': 'De 91 à 180 jours', 'court': '91 à 180 j', 'de': 91, 'a': 180, 'taux': 50},
    {'code': 'T3', 'lib': 'De 181 jours à 1 an', 'court': '181 j à 1 an', 'de': 181, 'a': 365, 'taux': 75},
    {'code': 'T4', 'lib': "Plus d'un an", 'court': "Plus d'un an", 'de': 366, 'a': None, 'taux': 100},
]

# nature du risque -> comptes (table d'imputation : une DONNÉE, à confirmer sur le plan 2.4, STORY-1142)
IMPUTATION = {
    'LITIGE': {'lib': 'Un litige', 'prov': '191', 'dot': '6911', 'rep': '7911'},
    'GARANTIE': {'lib': 'Une garantie donnée', 'prov': '1988', 'dot': '6911', 'rep': '7911'},
    'AMENDE': {'lib': 'Une amende ou une pénalité', 'prov': '1981', 'dot': '6911', 'rep': '7911'},
    'RESTRUCTURATION': {'lib': 'Une restructuration', 'prov': '1988', 'dot': '6911', 'rep': '7911'},
    'AUTRE': {'lib': 'Un autre risque', 'prov': '1988', 'dot': '6911', 'rep': '7911'},
}

PLAN_PROTO = {'411': 'Clients', '416': 'Clients douteux ou litigieux', '491': 'Dépréciations des comptes clients', '443': 'État, TVA facturée'}
COMPTES_SYCEBNL = ['6594', '7594', '651', '6911', '7911', '191', '1981', '1988']


def plan_du_dossier(H):
    """Le plan UNIQUE (generer-plan-dossier.py), lu dans #planDossierData du prototype : aucun écran n'en garde de copie."""
    m = re.search(r'id="planDossierData"[^>]*>(.*?)</script>', H, re.S)
    assert m, '#planDossierData introuvable : poser d\'abord generer-plan-dossier.py'
    return json.loads(m.group(1))


def plan_a_plat(H):
    """Les deux plans à plat (Ets Kossi prime), pour les écrans qui lisent un compte sans connaître la comptabilité."""
    P = plan_du_dossier(H)['plan']
    out = dict(P['cabinet'])
    out.update(P['kossi'])
    return out


def charger(nom, chemin):
    s = importlib.util.spec_from_file_location(nom, os.path.join(ICI, chemin))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def jours(a, b):
    return (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days


def tranche(j):
    if j <= 30:
        return 0
    if j <= 90:
        return 1
    if j <= 180:
        return 2
    if j <= 365:
        return 3
    return 4


def ht_de(ttc):
    """règle écrite : HT = TTC / 1,18, arrondi à l'entier le plus proche (moitié vers le haut) ; TVA = TTC - HT"""
    return int(ttc * 100.0 / (100 + TX_TVA) + 0.5)


def facture(num, ech, ttc, lib=''):
    ht = ht_de(ttc)
    j = jours(ech, AUJ)
    f = {'num': num, 'ech': ech, 'ttc': ttc, 'ht': ht, 'tva': ttc - ht, 'jours': j, 'tr': tranche(j), 'lib': lib}
    assert f['ht'] + f['tva'] == f['ttc']
    return f


def besoin(cl, bareme):
    """besoin d'un client : taux de la tranche de chaque créance, ou taux fixé au cas par cas (client en procédure)"""
    tot = 0
    for f in cl['factures']:
        t = cl['procedure']['taux'] if cl.get('procedure') else bareme[f['tr']]['taux']
        tot += int(f['ht'] * t / 100.0 + 0.5)
    return tot


def ecritures(compta, clients, bareme):
    dot = rep = 0
    L_dot, L_rep, L_rec = [], [], []
    for cl in clients:
        b = besoin(cl, bareme)
        d = b - cl['existant']
        if d > 0:
            dot += d
            L_dot.append({'compte': '491', 'aux': cl['nom'], 'debit': 0, 'credit': d})
        elif d < 0:
            rep += -d
            L_rep.append({'compte': '491', 'aux': cl['nom'], 'debit': -d, 'credit': 0})
        ttc = sum(f['ttc'] for f in cl['factures'] if (cl['procedure']['taux'] if cl.get('procedure') else bareme[f['tr']]['taux']) > 0)
        if ttc:
            L_rec.append({'compte': '416', 'aux': cl['nom'], 'debit': ttc, 'credit': 0})
            L_rec.append({'compte': '411', 'aux': cl['nom'], 'debit': 0, 'credit': ttc})
    out = []
    if dot:
        out.append({'id': 'DEP-DOT', 'total': dot, 'lignes': [{'compte': '6594', 'debit': dot, 'credit': 0}] + L_dot})
    if rep:
        out.append({'id': 'DEP-REP', 'total': rep, 'lignes': L_rep + [{'compte': '7594', 'debit': 0, 'credit': rep}]})
    if L_rec:
        t = sum(l['debit'] for l in L_rec)
        out.append({'id': 'DEP-REC', 'total': t, 'lignes': L_rec})
    for e in out:
        d = sum(l['debit'] for l in e['lignes'])
        c = sum(l['credit'] for l in e['lignes'])
        assert d == c == e['total'] and d > 0, 'écriture déséquilibrée %s %s : %s / %s' % (compta, e['id'], d, c)
    return out, dot, rep


def construire(chemin):
    hon = charger('hon', 'generer-honoraires-fe144.py').construire(chemin)
    e159 = charger('e159', 'generer-compta-fe159.py').construire(chemin)

    # plan : celui d'Ets Kossi, lu dans le plan unique (#planDossierData), jamais recopié ici
    plan = plan_du_dossier(io.open(chemin, encoding='utf-8', newline='').read())['plan']['kossi']
    for c in list(PLAN_PROTO) + COMPTES_SYCEBNL:
        assert c in plan, 'compte absent du plan d’Ets Kossi : ' + c

    # barème de départ
    taux = [b['taux'] for b in BAREME]
    assert taux == sorted(taux) and taux[0] == 0 and taux[-1] == 100

    # ── Notre propre comptabilité : la balance âgée se CALCULE sur les factures d'honoraires ─────────
    cl_hon = {c['id']: c for c in hon['clients']}
    ouvertes = {}
    for f in hon['factures']:
        if f['etat'] != 'EMISE':
            continue
        reste = f['ttc'] - sum(p['montant'] for p in f['paiements'])
        assert reste >= 0
        if reste > 0:
            ouvertes.setdefault(f['client'], []).append(facture(f['numero'], f['echeance'], reste, f['objet']))
    cab_clients, avoirs_cab = [], []
    for cid in ('kossi', 'golfe'):
        if cid in ouvertes:
            cab_clients.append({'id': 'cab-' + cid, 'nom': cl_hon[cid]['nom'], 'existant': 0, 'procedure': None, 'factures': ouvertes[cid]})
    for a in hon['avoirs']:
        fa = [f for f in hon['factures'] if f['id'] == a['facture']][0]
        avoirs_cab.append({'num': a['numero'], 'client': cl_hon[fa['client']]['nom'], 'ttc': a['ttc'], 'date': a['date']})
    ouvert_ttc = sum(f['ttc'] for c in cab_clients for f in c['factures'])
    # le recoupement : la balance âgée moins les avoirs = solde du compte 411 des écritures de FE-159
    net411 = 0
    for e in e159['ecritures']:
        if e['compta'] != 'cabinet':
            continue
        for l in e['lignes']:
            if l['compte'] == '411':
                net411 += l['debit'] - l['credit']
    assert ouvert_ttc - sum(a['ttc'] for a in avoirs_cab) == net411, 'balance âgée du cabinet %s - avoirs ≠ compte 411 de FE-159 %s' % (ouvert_ttc, net411)

    # ── Ets Kossi Distribution : DONNÉES DE DÉMONSTRATION (clients du prototype + trois fictifs) ─────
    kossi_clients = [
        {'id': 'k-kara', 'nom': 'Mairie de Kara', 'existant': 200000, 'procedure': None,
         'factures': [facture('FV-0052', '2026-09-30', 1180000), facture('FV-0038', '2026-07-15', 590000)]},
        {'id': 'k-kodjo', 'nom': 'Kodjo', 'existant': 80000, 'procedure': None,
         'factures': [facture('FV-0071', '2026-11-14', 354000)]},
        {'id': 'k-sodigaz', 'nom': 'SODIGAZ (vente)', 'existant': 250000, 'procedure': None,
         'factures': [facture('FV-0021', '2026-05-31', 826000), facture('FV-0066', '2026-11-20', 472000)]},
        {'id': 'k-tchalim', 'nom': 'Épicerie Tchalim', 'existant': 300000, 'procedure': None,
         'factures': [facture('FV-0009', '2025-09-15', 413000)]},
        {'id': 'k-awoyo', 'nom': 'Transports Awoyo', 'existant': 0,
         'procedure': {'taux': 50, 'motif': 'Procédure de redressement ouverte : créance déclarée au mandataire',
                       'piece': 'Déclaration de créance Awoyo.pdf', 'par': PAR_DEF, 'le': '2026-11-20'},
         'factures': [facture('FV-0044', '2026-06-20', 944000)]},
    ]

    b0 = [dict(b) for b in BAREME]
    attendu = {}
    for c, cls in (('kossi', kossi_clients), ('cabinet', cab_clients)):
        ec, dot, rep = ecritures(c, cls, b0)
        bes = sum(besoin(x, b0) for x in cls)
        exi = sum(x['existant'] for x in cls)
        assert dot - rep == bes - exi, 'dotation - reprise ≠ besoin - existant (%s)' % c
        attendu[c] = {'besoin': bes, 'existant': exi, 'dotation': dot, 'reprise': rep, 'ecritures': [(e['id'], e['total']) for e in ec],
                      'ttc': sum(f['ttc'] for x in cls for f in x['factures']), 'ht': sum(f['ht'] for x in cls for f in x['factures'])}
    ak = attendu['kossi']
    assert (ak['besoin'], ak['existant'], ak['dotation'], ak['reprise']) == (1775000, 830000, 1025000, 80000), ak
    assert ak['ecritures'] == [('DEP-DOT', 1025000), ('DEP-REP', 80000), ('DEP-REC', 3953000)], ak
    assert attendu['cabinet']['dotation'] == 21250 and attendu['cabinet']['reprise'] == 0, attendu['cabinet']

    # ── Les risques et charges de Ets Kossi Distribution (démonstration) ──────────────────────────────
    prov = [
        {'id': 'P-1', 'nature': 'LITIGE', 'lib': "Un ancien employé demande des indemnités devant le tribunal du travail", 'piece': 'Assignation du 12-06-2026.pdf',
         'montant': 1800000, 'proba': 'PROBABLE', 'c1': True, 'c2': True, 'c3': True, 'existant': 1200000, 'statut': 'OUVERT', 'date': '2026-06-12'},
        {'id': 'P-2', 'nature': 'GARANTIE', 'lib': "Reprise des marchandises invendues garantie à un grossiste", 'piece': 'Contrat grossiste Lomé-Nord.pdf',
         'montant': 350000, 'proba': 'PROBABLE', 'c1': True, 'c2': True, 'c3': True, 'existant': 0, 'statut': 'OUVERT', 'date': '2026-09-01'},
        {'id': 'P-3', 'nature': 'AMENDE', 'lib': "Redressement notifié par l'administration, contesté", 'piece': 'Notification de redressement.pdf',
         'montant': 900000, 'proba': 'POSSIBLE', 'c1': True, 'c2': False, 'c3': True, 'existant': 0, 'statut': 'OUVERT', 'date': '2026-10-05'},
        {'id': 'P-4', 'nature': 'LITIGE', 'lib': "Litige avec un transporteur : jugement favorable reçu", 'piece': 'Jugement du 03-11-2026.pdf',
         'montant': 400000, 'proba': 'QUASI_NULLE', 'c1': True, 'c2': False, 'c3': True, 'existant': 400000, 'statut': 'A_REPRENDRE', 'date': '2025-12-31',
         'fin': {'motif': 'Le risque a disparu : jugement favorable', 'piece': 'Jugement du 03-11-2026.pdf', 'par': 'Kofi Santos', 'le': '2026-11-10'}},
    ]
    att_p = {'dot': 0, 'rep': 0}
    for p in prov:
        assert p['nature'] in IMPUTATION
        b = p['montant'] if (p['statut'] == 'OUVERT' and p['c1'] and p['c2'] and p['c3']) else 0
        d = b - p['existant']
        att_p['dot'] += max(d, 0)
        att_p['rep'] += max(-d, 0)
        for k in ('prov', 'dot', 'rep'):
            assert IMPUTATION[p['nature']][k] in plan, 'compte de provision absent du plan : ' + IMPUTATION[p['nature']][k]
    assert att_p == {'dot': 950000, 'rep': 400000}, att_p

    etapes = [
        {'id': 'regul', 'titre': 'Rattacher à chaque mois ses charges et ses produits', 'court': 'les régularisations', 'tab': 'cloture', 'ref': 'FE-160 · STORY-1149'},
        {'id': 'amort', 'titre': 'Constater ce que le matériel a perdu de sa valeur', 'court': 'les amortissements', 'tab': 'immobilisations', 'ref': 'FE-098 · STORY-1146'},
        {'id': 'stocks', 'titre': 'Compter le stock à la fin de l’année', 'court': 'le stock final', 'tab': 'inventaire', 'ref': 'FE-084 · STORY-534'},
        {'id': 'creances', 'titre': 'Tenir compte des clients qui ne paient pas', 'court': 'les créances douteuses', 'tab': None, 'ref': 'FE-161 · STORY-1150'},
        {'id': 'provisions', 'titre': 'Mettre de côté ce que les risques connus peuvent coûter', 'court': 'les risques et charges', 'tab': None, 'ref': 'FE-161 · STORY-1151'},
        {'id': 'resultat', 'titre': 'Lire le résultat avant impôt', 'court': 'le résultat avant impôt', 'tab': None, 'ref': 'balance-service'},
        {'id': 'impot', 'titre': 'Passer l’impôt de l’année', 'court': 'l’impôt de l’exercice', 'tab': 'fiscal', 'ref': 'FE-051 · STORY-092'},
        {'id': 'net', 'titre': 'Lire le résultat net', 'court': 'le résultat net', 'tab': None, 'ref': 'balance-service'},
    ]
    prealables = [
        {'id': 'rapprochement', 'titre': 'Rapprochement bancaire de décembre', 'tab': 'rapprochement', 'ref': 'FE-049'},
    ]

    return {
        'auj': AUJ, 'arrete': AUJ, 'annee': 2026, 'txTva': TX_TVA, 'par': PAR_DEF,
        'comptas': [{'id': 'kossi', 'nom': 'Ets Kossi Distribution', 'court': 'Ets Kossi Distribution'},
                    {'id': 'cabinet', 'nom': 'Cabinet Diallo & Associés', 'court': 'Notre propre comptabilité'}],
        'bareme': BAREME, 'imputation': IMPUTATION, 'etapes': etapes, 'prealables': prealables,
        'creances': {'kossi': kossi_clients, 'cabinet': cab_clients},
        'avoirs': {'kossi': [], 'cabinet': avoirs_cab},
        'provisions': {'kossi': prov, 'cabinet': []},
        'attendu': attendu, 'attenduProv': att_p,
        'sansObjet': {
            'cabinet': {'amort': "Le cabinet n'a aucune immobilisation au registre (donnée de démonstration)", 'stocks': "Un cabinet de services n'a pas de stock"},
            'kossi': {},
        },
        'motifsPerte': ['Jugement de clôture pour insuffisance d’actif', 'Procès-verbal de carence de l’huissier', 'Client disparu, introuvable (constat écrit)', 'Autre motif (à écrire)'],
        'motifsFin': ['Le risque a disparu : jugement ou accord en notre faveur', 'Le risque s’est réalisé : la dépense a été payée', 'Le client ou l’administration a renoncé', 'Autre motif (à écrire)'],
        'motifsProcedure': ['Procédure de redressement ouverte : créance déclarée au mandataire', 'Procédure de liquidation ouverte', 'Autre motif (à écrire)'],
        'probas': {'QUASI_NULLE': 'Quasi nulle', 'POSSIBLE': 'Possible', 'PROBABLE': 'Probable', 'QUASI_CERTAINE': 'Quasi certaine'},
    }


if __name__ == '__main__':
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    sys.stdout.buffer.write(json.dumps(construire(chemin), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))
