#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-162 : la caisse et le mobile money de l'entreprise (données de #caiData du prototype).

Rien n'est écrit à la main côté montants qui puisse se calculer. Le script LIT :
  - la caisse d'Ets Kossi Distribution, d'août à octobre, telle que FE-160 la montre (generer-compta-fe160.py) : c'est
    ce même fil que FE-162 prolonge en novembre, et c'est donc FE-162 qui est la SOURCE de la « caisse négative de
    130 000 FCFA le 02/09 » que FE-160 signale ;
  - les encaissements en espèces et par mobile money du cabinet (écritures de FE-159, generer-compta-fe159.py) ;
  - les libellés des comptes (plan SYCEBNL du dépôt pour 552, 571, 471, 631, 401 ; plan du prototype pour 411, 521, 585).
et il CALCULE : le solde jour après jour de chaque caisse et de chaque portefeuille, les frais d'un retrait Moov Money d'après
la grille PUBLIÉE (retraits jusqu'à 100 000 FCFA seulement : au-delà, la page de l'opérateur ne donne que des fourchettes),
le billetage d'un comptage de démonstration, le rapprochement du relevé de l'opérateur avec le journal et les écritures
qui en naissent.
Il s'arrête si :
  - un compte de caisse (57x) ou de monnaie électronique (552) est créditeur un jour NOUVEAU (hors le seul solde hérité
    de septembre chez Ets Kossi, que STORY-1153 AC-4 laisse tel quel et que STORY-1148 signale) ;
  - la caisse d'août à octobre ne redonne pas ce que FE-160 montre (soldes, plus bas, jour du plus bas) ;
  - un frais calculé ne retombe pas sur la grille ; un virement interne (585) n'a pas ses deux côtés au même montant ;
  - le relevé n'a pas un solde qui suit (ouverture + mouvements + frais = solde de clôture) ;
  - journal + écritures du relevé ne redonnent pas le solde du relevé, aux suspens près ;
  - une écriture ne balance pas ; le billetage ne fait pas le total compté ; une coupure est absente de la table.
Les relevés sont des EXEMPLES DE DÉMONSTRATION : aucun relevé réel de Mixx by Yas ni de Moov Money n'est connu (D-L8-12),
les noms de colonnes sont ceux d'un PROFIL DÉCLARÉ par le cabinet, pas ceux d'un opérateur. Les numéros marchands sont fictifs.
Table des coupures en francs CFA : À CONFIRMER sur le site de la BCEAO (rien dans le dépôt ne la donne).
Aucun fichier de contribuable n'est lu.

Usage : python -I generer-compta-fe162.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import importlib.util
import io
import json
import os
import re
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
AUJ = '2026-11-29'
PAR_DEF = 'Awa Diallo'

BILLETS = [10000, 5000, 2000, 1000, 500]
PIECES = [500, 250, 200, 100, 50, 25, 10, 5, 1]

# Grille PUBLIÉE des retraits Moov Money Flooz (page de l'opérateur, copyright 2022) : tranche haute incluse -> frais.
# Au-delà de 100 000 FCFA la page ne donne que des fourchettes : rien n'est calculé.
GRILLE_FLOOZ_RETRAIT = [(500, 50), (1000, 75), (5000, 100), (15000, 280), (20000, 320), (50000, 600), (100000, 1000)]
FLOOZ_RETRAIT_MAX_CALCULE = 100000
MIXX_TRANSFERTS_GRATUITS_PAR_JOUR = 6
FLOOZ_TRANSFERTS_GRATUITS = 3

PLAN_PROTO = {'411': 'Clients', '521': 'Banques locales', '585': 'Virements internes'}
COMPTES_DEPOT = ['552', '571', '471', '631', '401']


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


def frais_flooz_retrait(montant):
    if montant > FLOOZ_RETRAIT_MAX_CALCULE:
        return None
    for haut, f in GRILLE_FLOOZ_RETRAIT:
        if montant <= haut:
            return f
    return None


def soldes_jour(ouverture, lignes):
    """solde en FIN de journée, pour chaque date ; renvoie (liste ordonnée [(date, solde)], plus bas, jour du plus bas)"""
    par = {}
    for x in lignes:
        par[x['date']] = par.get(x['date'], 0) + x['montant'] - x.get('frais', 0)
    s, out, mini, jour = ouverture, [], ouverture, None
    for d in sorted(par):
        s += par[d]
        out.append((d, s))
        if s < mini:
            mini, jour = s, d
    return out, mini, jour


def equilibre(L, quoi):
    d, c = sum(l['debit'] for l in L), sum(l['credit'] for l in L)
    assert d == c and d > 0, 'écriture déséquilibrée %s : %s / %s' % (quoi, d, c)
    return d


def billetage(total):
    """un comptage de démonstration : de grosses coupures d'abord (quantités plafonnées), puis le reste en pièces"""
    reste, out = total, {}
    for c, n in [(10000, 40), (5000, 30), (2000, 40), (1000, 15), (500, 10)]:
        k = min(n, reste // c)
        if k:
            out[str(c)] = k
            reste -= k * c
    for c in (250, 100, 50):
        k = reste // c
        if k:
            out['p' + str(c)] = k
            reste -= k * c
    assert reste == 0, 'billetage : il reste %d' % reste
    return out


def construire(chemin):
    e159 = charger('e159', 'generer-compta-fe159.py').construire(chemin)
    e160 = charger('e160', 'generer-compta-fe160.py').construire(chemin)

    # plan : celui d'Ets Kossi, lu dans le plan unique (#planDossierData), jamais recopié ici
    plan = plan_du_dossier(io.open(chemin, encoding='utf-8', newline='').read())['plan']['kossi']
    for c in list(PLAN_PROTO) + COMPTES_DEPOT:
        assert c in plan, 'compte absent du plan d’Ets Kossi : ' + c

    # ── 1. La caisse d'Ets Kossi : août à octobre = FE-160 ; novembre = FE-162 ─────────────────────────
    lignes_k, seq = [], 0
    for m in (8, 9, 10):
        for x in e160['caisse']['kossi'][str(m)]['lignes']:
            seq += 1
            lignes_k.append({'id': 'K-CA-%02d' % seq, 'date': x['date'], 'lib': x['lib'], 'montant': x['montant'],
                             'v585': bool(x.get('v585')), 'src': 'FE-160'})
    nov = [
        ('2026-11-03', 'Ventes encaissées en espèces', 860000, None),
        ('2026-11-09', 'Retrait Moov Money en agence (espèces reçues)', 60000, 'retrait'),
        ('2026-11-12', 'Dépenses courantes payées en espèces', -290000, None),
        ('2026-11-20', 'Ventes encaissées en espèces', 740000, None),
        ('2026-11-21', 'Retrait Moov Money en agence (espèces reçues)', 20000, 'retrait'),
        ('2026-11-27', "Remise d'espèces en banque", -900000, 'remise'),
    ]
    ids_nov = {}
    for d, l, mt, t in nov:
        seq += 1
        i = 'K-CA-%02d' % seq
        ids_nov[(d, t)] = i
        lignes_k.append({'id': i, 'date': d, 'lib': l, 'montant': mt, 'v585': t in ('retrait', 'remise'), 'src': 'FE-162'})
    ouv_k = e160['caisse']['kossi']['8']['ouverture']
    assert ouv_k == 420000
    jours_k, mini_k, jour_k = soldes_jour(ouv_k, lignes_k)
    # ce que FE-160 montre d'août à octobre doit être identique
    for m, fin in ((8, '2026-08-31'), (9, '2026-09-30'), (10, '2026-10-31')):
        f = e160['caisse']['kossi'][str(m)]
        sm = [s for d, s in jours_k if d <= fin][-1]
        assert sm == f['cloture'], 'caisse Kossi %d : FE-162 %s <> FE-160 %s' % (m, sm, f['cloture'])
    f9 = e160['caisse']['kossi']['9']
    assert f9['mini'] == -130000 and f9['jourMini'] == '2026-09-02', 'FE-160 ne signale plus la caisse négative de septembre'
    negatifs = [(d, s) for d, s in jours_k if s < 0]
    assert negatifs == [('2026-09-02', -130000)], 'la caisse de Kossi doit être négative UN seul jour (hérité) : %s' % negatifs
    solde_k = jours_k[-1][1]
    assert solde_k == 740000, solde_k
    caisse = {
        'kossi': {'compte': '571', 'lib': 'Caisse siège social', 'ouverture': {'date': '2026-08-01', 'solde': ouv_k}, 'lignes': lignes_k},
    }

    # ── 2. La caisse du cabinet : l'encaissement en espèces de FE-159 (proposé, pas encore passé) ─────
    esp = [e for e in e159['ecritures'] if e['compta'] == 'cabinet' and any(l['compte'] == '571' for l in e['lignes'])]
    assert len(esp) == 1 and esp[0]['date'] == '2026-10-20'
    mt = [l['debit'] for l in esp[0]['lignes'] if l['compte'] == '571'][0]
    assert mt == 50000
    assert e160['caisse']['cabinet']['10']['lignes'][0]['montant'] == mt, 'FE-160 ne voit pas le même encaissement en espèces'
    caisse['cabinet'] = {'compte': '571', 'lib': 'Caisse du cabinet', 'ouverture': {'date': '2026-01-01', 'solde': 0},
                         'lignes': [{'id': 'C-CA-01', 'date': esp[0]['date'], 'lib': esp[0]['libelle'], 'montant': mt, 'v585': False,
                                     'src': 'FE-159', 'fe159': esp[0]['id'], 'statutInitial': esp[0]['statut']}]}

    # ── 3. Les portefeuilles de mobile money ───────────────────────────────────────────────────────────
    def lg(i, date, lb, mt_, contre, ref, frais=0, **kw):
        d = {'id': i, 'date': date, 'lib': lb, 'montant': mt_, 'frais': frais, 'contre': contre, 'ref': ref}
        d.update(kw)
        return d

    mixx_k = [
        lg('MX-01', '2026-11-02', "Paiement d'un client", 180000, '411', 'MXY-DEMO-0001'),
        lg('MX-02', '2026-11-08', "Paiement d'un client", 75000, '411', 'MXY-DEMO-0002'),
        lg('MX-03', '2026-11-13', 'Paiement à un fournisseur', -210000, '401', 'MXY-DEMO-0003'),
        lg('MX-04', '2026-11-18', 'Remise en banque (virement vers le compte bancaire)', -300000, '585', 'MXY-DEMO-0004', v585=True),
        lg('MX-05', '2026-11-20', "Paiement d'un client noté par le boutiquier", 35000, '411', 'MXY-DEMO-0005'),
    ]
    moov_k = []
    for i, (d, lb, mt_, contre, ref, typ) in enumerate([
        ('2026-11-05', "Paiement d'un client", 95000, '411', 'MOV-DEMO-0001', 'recu'),
        ('2026-11-09', 'Retrait en agence (espèces versées en caisse)', -60000, '585', 'MOV-DEMO-0002', 'retrait'),
        ('2026-11-15', 'Paiement à un fournisseur (transfert)', -45000, '401', 'MOV-DEMO-0003', 'transfert'),
        ('2026-11-21', 'Retrait en agence (espèces versées en caisse)', -20000, '585', 'MOV-DEMO-0004', 'retrait'),
        ('2026-11-26', "Paiement d'un client", 130000, '411', 'MOV-DEMO-0005', 'recu'),
    ]):
        f = frais_flooz_retrait(-mt_) if typ == 'retrait' else 0
        assert f is not None
        moov_k.append(lg('MV-%02d' % (i + 1), d, lb, mt_, contre, ref, f, v585=(contre == '585'), type=typ))
    assert [x['frais'] for x in moov_k] == [0, 1000, 0, 320, 0], 'frais Moov Money : la grille publiée ne retombe pas'

    # le cabinet : les trois encaissements par mobile money de FE-159
    mm = [e for e in e159['ecritures'] if e['compta'] == 'cabinet' and any(l['compte'] == '552' for l in e['lignes'])]
    assert len(mm) == 3
    mixx_c = [lg('C-MX-%02d' % (i + 1), e['date'], e['libelle'], [l['debit'] for l in e['lignes'] if l['compte'] == '552'][0], '411',
                 'FEDA-DEMO-%04d' % (i + 1), 0, fe159=e['id'], statutInitial=e['statut']) for i, e in enumerate(mm)]

    portefeuilles = {
        'kossi': [
            {'id': 'pf-mixx-k', 'operateur': 'Mixx by Yas', 'numero': '+228 90 00 00 01', 'titulaire': 'Ets Kossi Distribution',
             'statut': 'OUVERT', 'ouvertLe': '2026-07-01', 'sous': '552-01', 'journal': 'MM',
             'ouverture': {'date': '2026-11-01', 'solde': 420000}, 'lignes': mixx_k},
            {'id': 'pf-moov-k', 'operateur': 'Moov Money', 'numero': '+228 99 00 00 02', 'titulaire': 'Ets Kossi Distribution',
             'statut': 'OUVERT', 'ouvertLe': '2026-03-15', 'sous': '552-02', 'journal': 'MM',
             'ouverture': {'date': '2026-11-01', 'solde': 150000}, 'lignes': moov_k},
            {'id': 'pf-mixx-k0', 'operateur': 'Mixx by Yas', 'numero': '+228 90 00 00 00', 'titulaire': 'Ets Kossi Distribution',
             'statut': 'FERME', 'ouvertLe': '2025-02-01', 'fermeLe': '2026-06-30', 'sous': '552-00', 'journal': 'MM',
             'motifFermeture': 'Le numéro a changé : un nouveau portefeuille a été ouvert le 01/07 (un numéro ne se modifie pas).',
             'ouverture': {'date': '2026-11-01', 'solde': 0}, 'lignes': []},
        ],
        'cabinet': [
            {'id': 'pf-mixx-c', 'operateur': 'Mixx by Yas', 'numero': '+228 90 00 00 03', 'titulaire': 'Cabinet Diallo & Associés',
             'statut': 'OUVERT', 'ouvertLe': '2026-01-05', 'sous': '552-01', 'journal': 'MM',
             'ouverture': {'date': '2026-01-01', 'solde': 0}, 'lignes': mixx_c},
        ],
    }
    for c, L in portefeuilles.items():
        for p in L:
            if p['statut'] == 'OUVERT':
                sj, mini, _ = soldes_jour(p['ouverture']['solde'], p['lignes'])
                assert mini >= 0, 'portefeuille créditeur : ' + p['id']
                p['soldeCloture'] = sj[-1][1] if sj else p['ouverture']['solde']
    assert portefeuilles['kossi'][0]['soldeCloture'] == 200000
    assert portefeuilles['kossi'][1]['soldeCloture'] == 248680

    # virements internes (585) : chaque côté a son pendant au même montant (Mixx -> banque ; Moov -> caisse ; caisse -> banque)
    v585 = [
        {'id': 'V1', 'lib': 'Remise en banque depuis Mixx by Yas', 'de': 'MX-04', 'montant': 300000, 'debit': '2026-11-18', 'credit': '2026-11-19', 'versBanque': True},
        {'id': 'V2', 'lib': 'Retrait Moov Money versé en caisse', 'de': 'MV-02', 'montant': 60000, 'debit': '2026-11-09', 'credit': '2026-11-09', 'vers': ids_nov[('2026-11-09', 'retrait')]},
        {'id': 'V3', 'lib': 'Retrait Moov Money versé en caisse', 'de': 'MV-04', 'montant': 20000, 'debit': '2026-11-21', 'credit': '2026-11-21', 'vers': ids_nov[('2026-11-21', 'retrait')]},
        {'id': 'V4', 'lib': "Remise d'espèces en banque", 'de': ids_nov[('2026-11-27', 'remise')], 'montant': 900000, 'debit': '2026-11-27', 'credit': '2026-11-28', 'versBanque': True},
    ]
    par_id = {x['id']: x for p in portefeuilles['kossi'] for x in p['lignes']}
    par_id.update({x['id']: x for x in lignes_k})
    for v in v585:
        assert abs(par_id[v['de']]['montant']) == v['montant'], 'virement interne %s : côté sortie différent' % v['id']
        assert par_id[v['de']]['date'] == v['debit'], 'virement interne %s : date de sortie' % v['id']
        if 'vers' in v:
            assert par_id[v['vers']]['montant'] == v['montant'] and par_id[v['vers']]['date'] == v['credit'], 'virement interne %s : pas de pendant' % v['id']
        else:
            assert v.get('versBanque')

    # ── 4. Le relevé de l'opérateur (Mixx by Yas, novembre) : EXEMPLE DE DÉMONSTRATION ─────────────────
    rel = [
        {'date': '2026-11-02', 'ref': 'MXY-DEMO-0001', 'lib': 'Paiement reçu', 'montant': 180000, 'frais': 0},
        {'date': '2026-11-08', 'ref': 'MXY-DEMO-0002', 'lib': 'Paiement reçu', 'montant': 75000, 'frais': 0},
        {'date': '2026-11-13', 'ref': 'MXY-DEMO-0003', 'lib': 'Transfert émis', 'montant': -210000, 'frais': 0},
        {'date': '2026-11-18', 'ref': 'MXY-DEMO-0004', 'lib': 'Transfert vers la banque', 'montant': -300000, 'frais': 1500},
        {'date': '2026-11-24', 'ref': 'MXY-DEMO-0006', 'lib': 'Paiement reçu', 'montant': 60000, 'frais': 0},
    ]
    s = 420000
    for x in rel:
        s += x['montant'] - x['frais']
        x['solde'] = s
    releve = {'kossi': {'pf-mixx-k': {
        'operateur': 'Mixx by Yas', 'fichier': 'releve-mixx-by-yas-novembre-2026.csv', 'type': 'CSV',
        'profil': {'source': 'déclaré par le cabinet (aucun format d’opérateur n’est connu)', 'separateur': ';', 'formatDate': 'JJ/MM/AAAA',
                   'colonnes': [['date', 'Date'], ['ref', 'Référence'], ['lib', 'Libellé'], ['montant', 'Montant'], ['frais', 'Frais'], ['solde', 'Solde']]},
        'ouverture': 420000, 'lignes': rel, 'cloture': s}}}
    assert s == 223500
    j = {x['ref']: x for x in mixx_k}
    suspens_rel, ok = [], 0
    for x in rel:
        y = j.get(x['ref'])
        if y is None:
            suspens_rel.append(x['ref'])
        else:
            assert y['montant'] == x['montant'] and y['date'] == x['date'], 'rapprochement : %s' % x['ref']
            ok += 1
    refs_rel = set(x['ref'] for x in rel)
    suspens_jrn = [x['ref'] for x in mixx_k if x['ref'] not in refs_rel]
    assert ok == 4 and suspens_rel == ['MXY-DEMO-0006'] and suspens_jrn == ['MXY-DEMO-0005']
    # écritures qui naissent du relevé : l'opération du relevé seule, puis les frais, en lignes distinctes
    ecr_rel = [
        {'id': 'REL-1', 'ref': 'MXY-DEMO-0006', 'lib': "Paiement reçu le 24/11, absent du journal (le client n'est pas identifié)",
         'date': '2026-11-24', 'lignes': [{'compte': '552', 'debit': 60000, 'credit': 0}, {'compte': '471', 'debit': 0, 'credit': 60000}]},
        {'id': 'REL-2', 'ref': 'MXY-DEMO-0004', 'lib': "Frais de l'opérateur sur le transfert du 18/11",
         'date': '2026-11-18', 'lignes': [{'compte': '631', 'debit': 1500, 'credit': 0}, {'compte': '552', 'debit': 0, 'credit': 1500}]},
    ]
    for e in ecr_rel:
        equilibre(e['lignes'], e['id'])
    solde_apres = portefeuilles['kossi'][0]['soldeCloture'] + 60000 - 1500
    assert solde_apres == 258500
    # journal après import + suspens (journal seul) = relevé : 258 500 = 223 500 + 35 000
    assert solde_apres == s + 35000

    # ── 5. L'arrêté de caisse : un comptage de démonstration ───────────────────────────────────────────
    compte_demo = solde_k - 5000
    bil = billetage(compte_demo)
    tot_b = sum((int(k[1:]) if k.startswith('p') else int(k)) * n for k, n in bil.items())
    assert tot_b == compte_demo, 'billetage : %d <> %d' % (tot_b, compte_demo)
    for k in bil:
        c = int(k[1:]) if k.startswith('p') else int(k)
        assert (c in BILLETS and not k.startswith('p')) or (c in PIECES and k.startswith('p')), 'coupure absente de la table : ' + k
    ecart = compte_demo - solde_k
    assert ecart == -5000
    ecr_ecart = [{'compte': '471', 'debit': -ecart, 'credit': 0}, {'compte': '571', 'debit': 0, 'credit': -ecart}]
    equilibre(ecr_ecart, 'écart de caisse')

    return {
        'auj': AUJ, 'annee': 2026, 'par': PAR_DEF,
        'comptas': [{'id': 'kossi', 'nom': 'Ets Kossi Distribution', 'court': 'Ets Kossi Distribution'},
                    {'id': 'cabinet', 'nom': 'Cabinet Diallo & Associés', 'court': 'Notre propre comptabilité'}],
        'personnes': {'kossi': ['Komlan Kossi (gérant)', 'Awa Diallo', 'Kofi Santos'], 'cabinet': ['Awa Diallo', 'Kofi Santos']},
        'coupures': {'statut': 'À confirmer sur le site de la BCEAO : aucune table n’est dans le dépôt', 'billets': BILLETS, 'pieces': PIECES},
        'caisse': caisse,
        'portefeuilles': portefeuilles,
        'v585': v585,
        'releve': releve,
        'attendu': {'ecrRel': ecr_rel, 'soldeApresImport': solde_apres, 'suspensJournal': suspens_jrn,
                    'caisseKossi': solde_k, 'caisseNegative': {'date': '2026-09-02', 'solde': -130000}},
        'demo': {'compte': compte_demo, 'ecart': ecart, 'billetage': bil, 'ecriture': ecr_ecart},
        'grilles': {
            'floozRetrait': GRILLE_FLOOZ_RETRAIT, 'floozRetraitMax': FLOOZ_RETRAIT_MAX_CALCULE,
            'floozGratuits': FLOOZ_TRANSFERTS_GRATUITS, 'mixxGratuits': MIXX_TRANSFERTS_GRATUITS_PAR_JOUR,
            'source': 'Pages publiques des opérateurs (recherche du 27/11) : à confirmer sur un relevé réel',
        },
        'operateurs': ['Mixx by Yas', 'Moov Money', 'Autre opérateur (à déclarer)'],
        'motifsApurement': ['Manquant imputé au caissier, à rembourser', 'Manquant passé en perte : erreur de rendu de monnaie', 'Excédent : vente non enregistrée, retrouvée', 'Autre motif (à écrire)'],
    }


if __name__ == '__main__':
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    sys.stdout.buffer.write(json.dumps(construire(chemin), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))
