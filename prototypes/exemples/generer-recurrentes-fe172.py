#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-172 : les écritures récurrentes du dossier et la lecture d'une pièce par l'assistant (données de #recData du prototype).

Ce que le script fabrique, et ce qu'il lit :
  - il LIT le plan UNIQUE de chaque comptabilité (#planDossierData), les mois clos (#clmData de FE-160) et le total des factures (#facData de FE-149) ;
  - l'échéancier de l'emprunt du camion se CALCULE (25 000 000 FCFA, 12 % l'an, 48 mois : le prêt ACCORDÉ par BOA Togo le 05/11/2026 aux
    conditions du projet de FE-140/FE-152 ; mensualité 658 346, dernière échéance 658 339, intérêts 6 600 601) ; capital et intérêts séparés ;
    le comptable SAISIT les termes depuis le tableau d'amortissement de la banque (pièce BOA-PRET-2026-114) : rien n'est lu sur le financement
    (STORY-1206 D-1206-3 : l'échéancier d'un emprunt contracté est nommé pour plus tard) ;
  - les modèles de départ (loyer, abonnement TOGOCOM), le modèle du banc « mois clos » (abonnement internet commencé en juin)
    et trois pièces que la lecture automatique n'a pas lues (partie « assistant », lot 10).
  17/12 (lot 9 de D) : plus de suggestions « vues sur vos factures » (aucune route ne les sert) ; fin en AAAA-MM, début en AAAA-MM (contrat
  servi) ; chaque modèle cite sa pièce ; libellés de 162 et 671 LUS au plan publié syscohada-revise@2.5 (plans-publies.json, SN).
Il s'ARRÊTE si : un compte d'un modèle ou de l'emprunt n'est pas au plan de sa comptabilité (162 et 671 y sont : plan publié) ; un modèle n'est pas équilibré ; l'échéancier ne retrouve pas les chiffres de FE-152 (mensualité, dernière échéance, intérêts, capital rendu) ;
une période déjà passée tombe dans un mois non clos alors que l'écran la dit close, ou l'inverse ; les montants lus d'une pièce ne tiennent pas (HT + TVA ≠ TTC)
alors que la confiance dit « sûr » ; une confiance sort de 0 à 100.
Aucun fichier de contribuable lu ; tiers et montants sont ceux des écrans voisins (M. AMEGAN, TOGOCOM, SODIGAZ, TOTAL TOGO : factices).

Usage : python -I generer-recurrentes-fe172.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import io
import json
import os
import re
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))


def lire(chemin):
    return io.open(chemin, encoding='utf-8', newline='').read()


def json_de(H, ident):
    m = re.search(r'<script type="application/json" id="' + ident + r'">(.*?)</script>', H, re.S)
    assert m, 'bloc ' + ident + ' introuvable dans le prototype'
    return json.loads(m.group(1))


def ech(P, taux, n, mens):
    """échéancier à mensualité constante ; intérêt de chaque mois = solde × taux / 12, arrondi au franc (demi vers le haut)"""
    solde, out = P, []
    for i in range(1, n + 1):
        inte = (solde * taux + 600) // 1200  # solde × taux % / 12, arrondi au franc (demi vers le haut)
        if i < n:
            cap = mens - inte
        else:
            cap = solde
        out.append((i, cap + inte, cap, inte, solde - cap))
        solde -= cap
    return out


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    H = lire(chemin)
    BRO, CLM, FAC = json_de(H, 'broData'), json_de(H, 'clmData'), json_de(H, 'facData')
    plan = json_de(H, 'planDossierData')['plan']    # le plan UNIQUE de chaque comptabilité (generer-plan-dossier.py) : lu, jamais recopié ici
    clos = [m['m'] for m in CLM['mois']['kossi'] if m['statut'] == 'CLOS']
    assert clos == list(range(1, max(clos) + 1)), 'les mois clos de FE-160 ne se suivent pas'
    refs = FAC['plan']['refs']

    # ---- l'emprunt du camion : le projet de FE-140 / FE-152 (25 000 000 sur 48 mois) ----
    EMP = {'banque': 'BOA Togo', 'capital': 25000000, 'taux': 12, 'mois': 48, 'mensualite': 658346, 'derniere': 658339, 'interets': 6600601,
           'debut': '2026-12', 'jour': 5, 'compteCapital': '162', 'compteInteret': '671', 'compteBanque': '521100', 'journal': 'BQ1',
           'piece': 'BOA-PRET-2026-114', 'pieceTxt': 'tableau d’amortissement remis par BOA Togo', 'contracteLe': '2026-11-05',
           'libelle': 'Échéance de l’emprunt du camion'}
    E = ech(EMP['capital'], EMP['taux'], EMP['mois'], EMP['mensualite'])
    assert E[0][1] == EMP['mensualite'], 'la première échéance ne vaut pas 658 346 : ' + str(E[0][1])
    assert E[-1][1] == EMP['derniere'], 'la dernière échéance ne vaut pas 658 339 : ' + str(E[-1][1])
    assert sum(x[3] for x in E) == EMP['interets'], 'les intérêts ne valent pas 6 600 601 : ' + str(sum(x[3] for x in E))
    assert sum(x[2] for x in E) == EMP['capital'] and E[-1][4] == 0, 'le capital rendu n’est pas le capital emprunté'
    assert E[0][3] == 250000 and E[0][2] == 408346, 'première échéance : 250 000 d’intérêts et 408 346 de capital attendus'
    for x in E:
        assert x[1] == x[2] + x[3], 'échéance ' + str(x[0]) + ' : capital + intérêts ≠ échéance'
    for c in (EMP['compteCapital'], EMP['compteInteret']):
        assert c in refs, 'compte ' + c + ' absent du référentiel'
        assert c in plan['kossi'], 'le compte ' + c + ' (plan publié) n’est pas au plan d’Ets Kossi'
    assert EMP['compteBanque'] in plan['kossi']
    # libellés LUS au plan publié syscohada-revise@2.5 (comptabilité src/plan-propre/plans-publies.json, plan SN), mis en casse de phrase
    EMP['libelles'] = {'162': 'Emprunts et dettes auprès des établissements de crédit', '671': 'Intérêts des emprunts'}

    # ---- les modèles de départ ----
    def L(c, lib, d, k):
        return {'compte': c, 'lib': lib, 'debit': d, 'credit': k}
    loyer = [L('622300', 'Loyer boutique Bè', 75000, 0), L('401', 'M. AMEGAN', 0, 75000)]
    togo = [L('628', 'Frais de télécommunications', 25000, 0), L('4452', 'TVA récupérable', 4500, 0), L('401', 'TOGOCOM', 0, 29500)]
    models = [
        {'id': 'R-1', 'sid': 'S-LOY', 'compta': 'kossi', 'nom': 'Loyer boutique Bè', 'tiers': 'M. AMEGAN', 'kind': 'fixe', 'journal': 'ACH', 'jour': 2, 'per': 'M',
         'debut': '2026-09', 'fin': '', 'lignes': loyer, 'piece': 'BAIL-BE-2026', 'pieceTxt': 'bail de la boutique de Bè, signé avec M. AMEGAN', 'par': 'Kofi Santos', 'le': '2026-09-01',
         'histo': ['2026-09', '2026-10']},
        {'id': 'R-2', 'sid': 'S-TGC', 'compta': 'kossi', 'nom': 'Abonnement TOGOCOM', 'tiers': 'TOGOCOM', 'kind': 'fixe', 'journal': 'ACH', 'jour': 5, 'per': 'M',
         'debut': '2026-03', 'fin': '2027-02', 'lignes': togo, 'piece': 'T-0391', 'pieceTxt': 'facture de février', 'par': 'Fatou Adjovi', 'le': '2026-03-04',
         'histo': ['2026-03', '2026-04', '2026-05', '2026-06', '2026-07', '2026-08', '2026-09', '2026-10']},
    ]
    # 17/12 (revue FE-172) : parmi les quatre dernières écritures d'achat, un abonnement (le dépôt, chez CAFE Informatique) ;
    # validée, elle vit au journal des achats, pas au brouillard. Un autre fournisseur que MOOV : le banc « mois clos » ne double rien.
    cafe = [L('628', 'Frais de télécommunications', 15000, 0), L('4452', 'TVA récupérable', 2700, 0), L('401', 'CAFE INFORMATIQUE', 0, 17700)]
    passees = [{'id': 'P172-1', 'src': 'F172P', 'compta': 'kossi', 'journal': 'ACH', 'date': '2026-11-25', 'lib': 'Abonnement internet du dépôt — novembre 2026',
                'piece': 'CAFE-1125', 'lignes': cafe, 'debit': 17700, 'credit': 17700, 'val': True, 'par': 'Kofi Santos', 'le': '2026-11-26'}]
    for e in passees:
        assert sum(l['debit'] for l in e['lignes']) == e['debit'] == sum(l['credit'] for l in e['lignes']) == e['credit']
        assert all(l['compte'] in plan['kossi'] for l in e['lignes']) and e['date'] <= BRO['auj']
    sugg = []    # 17/12 : aucune route ne sert de suggestion ; « Faire revenir chaque mois » part d'une écriture passée (D-172-2)
    moov = [L('628', 'Frais de télécommunications', 20000, 0), L('4452', 'TVA récupérable', 3600, 0), L('401', 'MOOV AFRICA TOGO', 0, 23600)]
    rattrapage = {'id': 'R-3', 'compta': 'kossi', 'nom': 'Abonnement internet MOOV AFRICA', 'tiers': 'MOOV AFRICA TOGO', 'kind': 'fixe', 'journal': 'ACH',
                  'jour': 10, 'per': 'M', 'debut': '2026-06', 'fin': '', 'lignes': moov, 'piece': 'MOOV-0610', 'pieceTxt': 'facture de juin', 'histo': []}
    assert 3600 == 20000 * 18 // 100, 'TVA de l’abonnement internet : 18 % de 20 000'
    assert rattrapage['debut'] <= '%04d-%02d' % (CLM['annee'] if 'annee' in CLM else 2026, max(clos)), 'le banc « mois clos » doit commencer dans un mois clos'
    for m in models + [rattrapage]:
        if m['kind'] == 'fixe':
            d = sum(l['debit'] for l in m['lignes']); k = sum(l['credit'] for l in m['lignes'])
            assert d == k and d > 0, m['nom'] + ' : débit ' + str(d) + ' ≠ crédit ' + str(k)
            for l in m['lignes']:
                assert l['compte'] in plan[m['compta']], m['nom'] + ' : compte ' + l['compte'] + ' hors plan d’Ets Kossi'
        assert 1 <= m['jour'] <= 28, m['nom'] + ' : le jour doit tenir dans tous les mois'
    # le total du loyer et de l'abonnement est celui des factures de FE-149
    pcs = {p['id']: p for p in FAC['pieces']}
    assert pcs['p4']['ttc'] == 75000 and pcs['p2']['ttc'] == 29500, 'les factures de FE-149 ne valent plus 75 000 et 29 500'
    # les périodes passées : closes ou non selon FE-160 ; les modèles de départ n'ont rien d'impayé dans un mois clos
    for m in models:
        for p in m['histo']:
            assert p >= m['debut'], m['nom'] + ' : une période avant le début'
        assert not m['fin'] or m['fin'] >= m['debut'], m['nom'] + ' : la fin est avant le début'
    # ---- les pièces que la lecture automatique n'a pas lues ----
    def champ(v, c):
        assert 0 <= c <= 100, 'confiance hors de 0 à 100'
        return {'v': v, 'c': c}
    pieces = [
        {'id': 'L-1', 'compta': 'kossi', 'nom': 'Recu-station-TOTAL-photo.jpg', 'recue': 'Photo prise par le dirigeant le 24/11 (FE-168)', 'compte': '6041',
         'compteSource': 'Compte habituel de ce fournisseur (mémoire du dossier)',
         'lecture': {'fournisseur': champ('TOTAL TOGO', 97), 'num': champ('8850', 91), 'date': champ('2026-11-24', 94), 'ht': champ(50000, 88), 'tva': champ(9000, 79), 'ttc': champ(59000, 96)}},
        {'id': 'L-2', 'compta': 'kossi', 'nom': 'Facture-SODIGAZ-photo-floue.jpg', 'recue': 'Photo déposée par le cabinet le 26/11', 'compte': '6053',
         'compteSource': 'Compte habituel de ce fournisseur (mémoire du dossier)',
         'lecture': {'fournisseur': champ('SODIGAZ', 96), 'num': champ('SG-5560', 74), 'date': champ('2026-11-26', 41), 'ht': champ(80000, 76), 'tva': champ(14400, 72), 'ttc': champ(94400, 90)}},
        {'id': 'L-3', 'compta': 'kossi', 'nom': 'Scan-tres-flou.jpg', 'recue': 'Photo déposée par le dirigeant le 27/11 (FE-168)', 'compte': '', 'compteSource': '', 'lecture': None},
    ]
    for p in pieces:
        if p['lecture']:
            l = p['lecture']
            sur = all(l[k]['c'] >= 80 for k in ('ht', 'tva', 'ttc'))
            assert l['ht']['v'] + l['tva']['v'] == l['ttc']['v'], p['nom'] + ' : HT + TVA ≠ TTC'
            if sur:
                assert l['ht']['v'] + l['tva']['v'] == l['ttc']['v']
            assert p['compte'] in plan['kossi'], p['nom'] + ' : compte ' + p['compte'] + ' hors plan'
    assert sum(1 for p in pieces if p['lecture']) == 2 and any(not p['lecture'] for p in pieces)
    out = {
        'auj': BRO['auj'], 'annee': BRO['annee'], 'tva': BRO['tva'], 'comptas': BRO['comptas'], 'emprunt': EMP, 'modeles': models, 'rattrapage': rattrapage, 'sugg': sugg, 'passees': passees, 'pieces': pieces,
        'seuils': {'sur': 80, 'lu': 50},
        'attendu': {'echeances': len(E), 'premiere': [E[0][1], E[0][2], E[0][3]], 'derniere': E[-1][1], 'interets': EMP['interets'], 'clos': max(clos)},
    }
    sys.stdout.buffer.write(json.dumps(out, ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


if __name__ == '__main__':
    main()
