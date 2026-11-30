#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-160 : la clôture du mois (données de #clmData du prototype).

Rien n'est écrit à la main côté montants qui puisse se calculer. Le script LIT :
  - les écritures proposées et passées de FE-159 (#ecrData du prototype) : ce qui reste au brouillard, la TVA du journal
    des ventes du cabinet, les cotisations de la paie de septembre, la clôture de juillet ;
  - les factures de la CEET déjà lues par FE-149 (le prototype) : la moyenne des quatre sert d'estimation à la
    facture non parvenue d'août.
et il CALCULE : la charge constatée d'avance au prorata des jours, la facture non parvenue, la contrepassation, la caisse
jour après jour, les virements internes, le rapport TVA facturée / chiffre d'affaires taxable. Il s'arrête si :
  - une écriture de régularisation ou sa contrepassation ne balance pas, ou si la contrepassation n'est pas l'inverse exact ;
  - la part d'avance + la part consommée ne font pas le montant payé, ou si les jours ne se recoupent pas ;
  - le solde de clôture de la caisse d'un mois n'est pas l'ouverture du mois suivant ;
  - un mois clos ne l'est pas dans l'ordre, ou une écriture proposée de FE-159 est datée d'un mois clos de 2026 ;
  - la TVA du cabinet, recalculée sur ses écritures, ne tombe pas à 18 % au centime près.
Aucun numéro de compte n'est inventé : ceux du plan SYSCOHADA révisé du dépôt (referentiels/) ou déjà portés par le prototype.

Usage : python generer-compta-fe160.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import io
import json
import os
import re
import sys
import datetime

ICI = os.path.dirname(os.path.abspath(__file__))
AUJ = '2026-11-29'
ANNEE = 2026
CLOS_JUSQUA_MOIS = 7           # janvier à juillet : clos (comme dans FE-159)
PAR_DEF = 'Awa Diallo'
TX_TVA = 18
TOLERANCE_TVA = 0.5            # points de pourcentage, par dossier (paramétrable, STORY-1148 AC-3)

PLAN = {}    # rempli par construire() depuis le plan unique (#planDossierData) : jamais recopié ici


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


def lire(chemin):
    return io.open(chemin, encoding='utf-8', newline='').read()


def fin_de_mois(m):
    d = datetime.date(ANNEE + (m == 12), (m % 12) + 1, 1) - datetime.timedelta(days=1)
    return d.isoformat()


def jours(a, b):
    """nombre de jours entre a et b, les deux inclus"""
    da, db = datetime.date.fromisoformat(a), datetime.date.fromisoformat(b)
    return (db - da).days + 1


def mois_initiaux():
    out = []
    for m in range(1, 13):
        if m <= CLOS_JUSQUA_MOIS:
            suivant = datetime.date(ANNEE, m + 1, 10).isoformat()
            out.append({'m': m, 'statut': 'CLOS', 'cloLe': suivant, 'cloPar': PAR_DEF})
        else:
            out.append({'m': m, 'statut': 'OUVERT'})
    return out


def ligne(compte, lib, debit=0, credit=0):
    assert compte in PLAN, 'compte non porté par le plan du dépôt ou du prototype : ' + str(compte)
    return {'compte': compte, 'lib': lib, 'debit': debit, 'credit': credit}


def equilibre(L, quoi):
    d, c = sum(l['debit'] for l in L), sum(l['credit'] for l in L)
    assert d == c and d > 0, 'écriture déséquilibrée %s : %s / %s' % (quoi, d, c)
    return d


def inverse(L):
    return [{'compte': l['compte'], 'lib': l['lib'], 'debit': l['credit'], 'credit': l['debit']} for l in L]


def regul_avance(rid, lib, source, base, du, au, compte_charge, mois):
    """charge constatée d'avance : montant HORS TAXES, au prorata des jours (STORY-1149 AC-1, AC-2)"""
    total = jours(du, au)
    fin = fin_de_mois(mois)
    ecoules = jours(du, fin)
    restants = total - ecoules
    assert total == ecoules + restants and restants > 0
    avance = int(round(base * restants / float(total)))
    conso = base - avance
    L = [ligne('476', PLAN['476'], debit=avance), ligne(compte_charge, PLAN[compte_charge], credit=avance)]
    t = equilibre(L, rid)
    assert avance + conso == base, 'avance + consommé <> prime'
    j1 = (datetime.date.fromisoformat(fin) + datetime.timedelta(days=1)).isoformat()
    C = inverse(L)
    assert equilibre(C, rid + ' contrepassation') == t
    assert all(a['debit'] == b['credit'] and a['credit'] == b['debit'] for a, b in zip(L, C)), 'contrepassation pas inverse'
    return {'id': rid, 'compta': 'kossi', 'mois': mois, 'nature': 'CHARGE_AVANCE', 'libelle': lib, 'source': source,
            'base': base, 'du': du, 'au': au, 'joursTotal': total, 'joursEcoules': ecoules, 'joursRestants': restants,
            'consomme': conso, 'montant': avance, 'compteCharge': compte_charge, 'date': fin, 'lignes': L, 'total': t,
            'contre': {'date': j1, 'lignes': C, 'statut': None}, 'statut': 'PROPOSEE'}


def regul_fnp(rid, lib, source, ht, compte_charge, mois, estime):
    """facture non parvenue : charge + TVA récupérable contre 408 (STORY-1149 AC-1)"""
    tva = int(round(ht * TX_TVA / 100.0))
    ttc = ht + tva
    fin = fin_de_mois(mois)
    L = [ligne(compte_charge, PLAN[compte_charge], debit=ht), ligne('4452', PLAN['4452'], debit=tva), ligne('408', PLAN['408'], credit=ttc)]
    t = equilibre(L, rid)
    j1 = (datetime.date.fromisoformat(fin) + datetime.timedelta(days=1)).isoformat()
    C = inverse(L)
    assert equilibre(C, rid + ' contrepassation') == t
    assert ttc == estime, 'estimation %s <> HT + TVA %s' % (estime, ttc)
    return {'id': rid, 'compta': 'kossi', 'mois': mois, 'nature': 'FACTURE_NON_PARVENUE', 'libelle': lib, 'source': source,
            'ht': ht, 'tva': tva, 'ttc': ttc, 'compteCharge': compte_charge, 'date': fin, 'lignes': L, 'total': t,
            'contre': {'date': j1, 'lignes': C, 'statut': None}, 'statut': 'PROPOSEE'}


def construire(chemin):
    H = lire(chemin)
    PLAN.clear()
    PLAN.update(plan_a_plat(H))
    E = json.loads(re.search(r'<script type="application/json" id="ecrData">(.*?)</script>', H, re.S).group(1))
    ecr = E['ecritures']
    assert E['clos'] == '2026-07-31', 'FE-159 : les mois jusqu\'à juillet sont clos'

    # ── 1. Rien de proposé de 2026 ne peut dater d'un mois clos ─────────────────────────────────────
    for e in ecr:
        if e['statut'] == 'PROPOSEE' and e['date'][:4] == str(ANNEE):
            assert int(e['date'][5:7]) > CLOS_JUSQUA_MOIS, 'écriture proposée dans un mois clos : ' + e['id']

    # ── 2. TVA du journal des ventes du cabinet, recalculée sur les écritures de FE-159 ───────────────
    tva_cab = {}
    for m in range(8, 12):
        ht = tva = 0
        for e in ecr:
            if e['compta'] != 'cabinet' or e['origine'] != 'FACTURE_EMISE' or not e['date'].startswith('%d-%02d' % (ANNEE, m)):
                continue
            for l in e['lignes']:
                if l['compte'] == '443':
                    tva += l['credit'] - l['debit']
                elif l['compte'] != '411':
                    ht += l['credit'] - l['debit']
        tva_cab[m] = {'ca': ht, 'tva': tva}
        assert tva == int(round(ht * TX_TVA / 100.0)), 'TVA du cabinet %d : %s <> 18 %% de %s' % (m, tva, ht)

    # ── 3. Cotisations de la paie de septembre (dettes sociales à payer avant le 15/10) ───────────────
    paie9 = [e for e in ecr if e['id'] == 'E-PAIE-2026-09'][0]
    soc9 = sum(l['credit'] for l in paie9['lignes'] if l['compte'] in ('431', '433', '447'))
    assert soc9 == 257463 + 119750 + 25095, 'cotisations de septembre'

    # ── 4. Régularisations d'août chez Ets Kossi Distribution ────────────────────────────────────────
    ceet = [int(x) for x in re.findall(r'"tiers":"CEET","reference":"FA-\d+","montant":(\d+)', H)]
    assert len(ceet) >= 4, 'les factures de la CEET de FE-149 sont introuvables'
    derniers = ceet[:4]
    estime = int(round(sum(derniers) / 4.0))
    assert estime == 83295, 'estimation de la facture CEET : %s' % estime
    ht_ceet = int(round(estime / (1 + TX_TVA / 100.0)))
    regul = [
        regul_avance('R-ASS-2026-08', "Assurance multirisque, du 15/08/2026 au 14/08/2027",
                     {'texte': "De la facture d'assurance du 15/08/2026", 'type': 'facture'},
                     1200000, '2026-08-15', '2027-08-14', '616', 8),
        regul_fnp('R-CEET-2026-08', "Électricité d'août (CEET), facture pas encore reçue",
                  {'texte': "De la moyenne des quatre factures de la CEET rangées aux archives (%s FCFA)" % ('{:,}'.format(estime).replace(',', ' ')), 'type': 'facture'},
                  ht_ceet, '6052', 8, estime),
    ]
    assert regul[0]['joursTotal'] == 365 and regul[0]['joursEcoules'] == 17 and regul[0]['montant'] == 1144110
    assert regul[0]['consomme'] == 55890

    # ── 5. La caisse, jour après jour, et les virements internes ─────────────────────────────────────
    caisse = {
        'kossi': {
            8: {'ouverture': 420000, 'lignes': [
                {'date': '2026-08-05', 'lib': 'Ventes encaissées en espèces', 'montant': 1150000},
                {'date': '2026-08-14', 'lib': 'Dépenses courantes payées en espèces', 'montant': -380000},
                {'date': '2026-08-28', 'lib': "Remise d'espèces en banque", 'montant': -800000, 'v585': True}]},
            9: {'ouverture': 390000, 'lignes': [
                {'date': '2026-09-02', 'lib': 'Achat payé en espèces', 'montant': -520000},
                {'date': '2026-09-10', 'lib': 'Ventes encaissées en espèces', 'montant': 1020000},
                {'date': '2026-09-28', 'lib': "Remise d'espèces en banque", 'montant': -700000, 'v585': True}]},
            10: {'ouverture': 190000, 'lignes': [
                {'date': '2026-10-06', 'lib': 'Ventes encaissées en espèces', 'montant': 980000},
                {'date': '2026-10-17', 'lib': 'Dépenses courantes payées en espèces', 'montant': -420000},
                {'date': '2026-10-30', 'lib': "Remise d'espèces en banque", 'montant': -500000, 'v585': True}]},
        },
        'cabinet': {
            10: {'ouverture': 0, 'lignes': [{'date': '2026-10-20', 'lib': 'Encaissement en espèces de HON-2026-000012', 'montant': 50000}]},
        },
    }
    virements = {
        'kossi': {
            8: [{'date': '2026-08-28', 'lib': "Sortie de caisse (remise en banque)", 'debit': 800000, 'credit': 0},
                {'date': '2026-08-29', 'lib': 'Entrée en banque', 'debit': 0, 'credit': 800000}],
            9: [{'date': '2026-09-28', 'lib': "Sortie de caisse (remise en banque)", 'debit': 700000, 'credit': 0},
                {'date': '2026-09-29', 'lib': 'Entrée en banque', 'debit': 0, 'credit': 700000}],
            10: [{'date': '2026-10-30', 'lib': "Sortie de caisse (remise en banque)", 'debit': 500000, 'credit': 0}],
        },
    }
    for c, par_mois in caisse.items():
        prev = None
        for m in sorted(par_mois):
            f = par_mois[m]
            if prev is not None and m == prev[0] + 1:
                assert f['ouverture'] == prev[1], 'caisse %s : l\'ouverture de %d n\'est pas la clôture de %d' % (c, m, m - 1)
            f['cloture'] = f['ouverture'] + sum(x['montant'] for x in f['lignes'])
            solde, mini, jour = f['ouverture'], f['ouverture'], None
            for x in sorted(f['lignes'], key=lambda z: z['date']):
                solde += x['montant']
                if solde < mini:
                    mini, jour = solde, x['date']
            f['mini'] = mini
            f['jourMini'] = jour if mini < 0 else None
            prev = (m, f['cloture'])
    for c, par_mois in virements.items():
        for m, L in par_mois.items():
            for v in L:
                assert v['date'].startswith('%d-%02d' % (ANNEE, m))
            # les remises de la caisse sont les remises du virement interne
            sortie = sum(x['debit'] for x in L)
            remise = -sum(x['montant'] for x in caisse[c][m]['lignes'] if x.get('v585'))
            assert sortie == remise, 'virement interne %s %d : %s <> remise de la caisse %s' % (c, m, sortie, remise)

    # ── 6. Le reste des contrôles de STORY-1148 ─────────────────────────────────────────────────────
    tva_kossi = {8: {'ca': 24500000, 'tva': 4410000}, 9: {'ca': 23100000, 'tva': 3927000}, 10: {'ca': 26800000, 'tva': 4824000}}
    for m, t in tva_kossi.items():
        t['taux'] = round(100.0 * t['tva'] / t['ca'], 1)
    assert tva_kossi[8]['taux'] == 18.0 and tva_kossi[10]['taux'] == 18.0
    assert abs(tva_kossi[9]['taux'] - TX_TVA) > TOLERANCE_TVA, 'septembre doit sortir de la tolérance'
    attente471 = {'kossi': {8: {'solde': 35000, 'date': '2026-08-12', 'lib': 'Versement par mobile money dont le client n\'est pas identifié'}}}
    dettes = {'kossi': {10: {'montant': soc9, 'lib': 'Cotisations de la paie de septembre (CNSS, AMU, impôt retenu), à payer avant le 15/10', 'echeance': '2026-10-15'}}}
    banque = {'kossi': {8: {'etat': 'FAIT', 'ecart': 0}, 9: {'etat': 'A_FAIRE', 'ecart': None}, 10: {'etat': 'FAIT', 'ecart': 0}},
              'cabinet': {8: {'etat': 'FAIT', 'ecart': 0}, 9: {'etat': 'FAIT', 'ecart': 0}, 10: {'etat': 'FAIT', 'ecart': 0}}}

    return {
        'auj': AUJ, 'annee': ANNEE, 'txTva': TX_TVA, 'tolTva': TOLERANCE_TVA, 'clos': E['clos'],
        'comptas': [{'id': 'kossi', 'nom': 'Ets Kossi Distribution', 'court': 'Ets Kossi Distribution'},
                    {'id': 'cabinet', 'nom': 'Cabinet Diallo & Associés', 'court': 'Notre propre comptabilité'}],
        'mois': {'kossi': mois_initiaux(), 'cabinet': mois_initiaux()},
        'regul': {'kossi': regul, 'cabinet': []},
        'choixCharge': ['616', '6052', '605'], 'choixProduit': ['706', '707'],
        'caisse': {c: {str(m): f for m, f in v.items()} for c, v in caisse.items()},
        'virements': {c: {str(m): v for m, v in d.items()} for c, d in virements.items()},
        'tvaKossi': {str(m): t for m, t in tva_kossi.items()},
        'tvaCabinet': {str(m): t for m, t in tva_cab.items()},
        'attente471': {c: {str(m): v for m, v in d.items()} for c, d in attente471.items()},
        'dettes': {c: {str(m): v for m, v in d.items()} for c, d in dettes.items()},
        'banque': {c: {str(m): v for m, v in d.items()} for c, d in banque.items()},
        'ceet': {'derniers': derniers, 'moyenne': estime},
        'ecr': [{'id': e['id'], 'compta': e['compta'], 'date': e['date'], 'statut': e['statut'], 'origine': e['origine'],
                 'libelle': e['libelle'], 'exercice': e.get('exercice'),
                 'manque': any(not l['compte'] for l in e['lignes']),
                 'tiers': [(l.get('aux'), l['debit'] - l['credit']) for l in e['lignes'] if l['compte'] == '411']} for e in ecr],
        'motifsLevee': {
            'attente': ["Versement de client en cours d'identification : le client a été prévenu", "Erreur de la banque ou de l'opérateur, en attente de sa correction", "Autre motif (à écrire)"],
            'banque': ["Le relevé du mois n'est pas encore arrivé", "Écart expliqué : opérations en transit", "Autre motif (à écrire)"],
            'dettes': ["Paiement prévu avec accord de l'organisme", "Paiement fait après la clôture, en cours de saisie", "Autre motif (à écrire)"],
            'tva': ["Ventes à taux réduit ou exonérées dans le mois", "Facture d'un autre mois rattachée par erreur, à corriger", "Autre motif (à écrire)"],
            'client': ["Avance reçue du client, à imputer à sa prochaine facture", "Remboursement en cours", "Autre motif (à écrire)"],
            'rouvrir': ["Facture arrivée après la clôture", "Erreur de saisie à corriger", "Demande du client ou de l'administration", "Autre motif (à écrire)"],
        },
    }


if __name__ == '__main__':
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    sys.stdout.buffer.write(json.dumps(construire(chemin), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))
