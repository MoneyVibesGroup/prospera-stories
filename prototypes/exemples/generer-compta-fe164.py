#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-164 : le dossier de révision du cabinet (données de #revData du prototype).

Rien n'est écrit à la main côté montants qui puisse se calculer. Le script :
  - LIT, dans le prototype, le Bilan et le compte de résultat 2025 / 2024 d'Ets Kossi Distribution (lignes AF, AK, BB, CJ, XB, XI...)
    et les masses de l'analyse (#anaData) ;
  - LIT, dans le dépôt, le plan SYSCOHADA (referentiels/plan-comptable-syscohada.json) et les échéances du paquet fiscal
    (referentiels/procedures-fiscales-togo.json : dépôt « société », jour-mois) ;
  - CONSTRUIT la balance par compte (2025 et 2024), puis CALCULE : variations, comptes signalés par le double seuil de STORY-1159
    (15 % ET 0,5 % du chiffre d'affaires), comptes nouveaux ou disparus, solde de chaque feuille de justification (STORY-1160),
    échéances du programme de travail (STORY-1161), empreintes (SHA-256) de la balance et des feuilles déjà revues.
Il s'arrête si :
  - la balance n'est pas équilibrée (total des soldes débiteurs ≠ total des soldes créditeurs), pour 2025 comme pour 2024 ;
  - un compte n'est pas au plan comptable du dépôt ou du prototype ;
  - un poste du Bilan ou du compte de résultat lu dans le prototype ne se retrouve pas en additionnant les comptes (immobilisations
    nettes, stocks, clients, fournisseurs, trésorerie, capitaux propres, dettes financières, chiffre d'affaires, charges de personnel,
    dotations, résultat net...) ;
  - le résultat des comptes de gestion n'est pas celui du Bilan (CJ) ; le report à nouveau de 2025 n'est pas celui de 2024 plus le
    résultat de 2024 ; les dotations de 2025 ne sont pas la somme des variations d'amortissements corrigées de la cession ;
  - une feuille de justification dont le total des éléments devait égaler le solde ne l'égale pas ;
  - le cas limite de l'AC-2 (un compte à 15,4 % mais exactement au seuil en montant) est signalé, ou un compte à 15 % sans le montant l'est ;
  - la date de dépôt ne se lit pas au paquet fiscal.
Les seuils (15 %, 0,5 %), la grille de contrôle interne et les délais du cabinet sont des PARAMÈTRES, valeurs proposées « à valider par
l'expert ». Aucun fichier de contribuable n'est lu. Aucun compte n'est inventé : tous sont au plan du dépôt ou du prototype.

Usage : python -I -X utf8 generer-compta-fe164.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import hashlib
import io
import json
import os
import re
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
DEPOT = os.path.abspath(os.path.join(ICI, '..', '..'))
AUJ = '2026-11-29'
EXERCICE = 2025
CLOTURE = '2025-12-31'
SEUIL_PCT = 15.0           # STORY-1159 AC-2, proposé
SEUIL_CA_PCT = 0.5         # idem : 0,5 % du chiffre d'affaires, proposé
CLIENT = 'Ets Kossi Distribution'
GERANT = 'Komlan Kossi'
PERSONNES = ['Awa Diallo', 'Kofi Santos']

# ── La balance : (compte, sens naturel D/C, solde 2025, solde 2024, explication proposée) ───────────────────────────
# Le solde est le montant du côté naturel du compte ; seul 6031 peut être négatif (stock en hausse = un crédit de 250 000).
BALANCE = [
    ('101', 'C', 3000000, 3000000, None),
    ('12', 'C', 1000000, 200000, 'Le bénéfice de 2024 (800 000 F) a été mis en report à nouveau.'),
    ('14', 'C', 150000, 180000, None),
    ('16', 'C', 700000, 900000, 'Une partie de l’emprunt a été remboursée dans l’année (200 000 F).'),
    ('22', 'D', 1500000, 1500000, None),
    ('213', 'D', 900000, 900000, None),
    ('231', 'D', 3400000, 3400000, None),
    ('244', 'D', 1025000, 500000, 'Du matériel et du mobilier ont été achetés en 2025 (525 000 F).'),
    ('245', 'D', 400000, 700000, 'Un véhicule a été vendu en 2025 : il sort du matériel de transport.'),
    ('27', 'D', 250000, 250000, None),
    ('2813', 'C', 600000, 520000, None),
    ('2831', 'C', 2200000, 1860000, 'Amortissement de l’année sur le bâtiment (10 % de 3 400 000 F).'),
    ('2844', 'C', 700000, 450000, 'Amortissement du matériel acheté en 2025 et du matériel déjà là.'),
    ('2845', 'C', 225000, 290000, None),
    ('31', 'D', 620000, 370000, 'Le stock compté au 31/12/2025 est plus élevé (inventaire de clôture).'),
    ('401', 'C', 420000, 600000, 'Les fournisseurs ont été payés plus vite : la dette est passée de 600 000 F à 420 000 F.'),
    ('411', 'D', 430000, 690000, 'Des clients ont payé : 260 000 F encaissés de plus que ce qui a été facturé en fin d’année.'),
    ('421', 'D', 20000, 25000, None),
    ('431', 'C', 110000, 130000, None),
    ('444', 'C', 80000, 90000, None),
    ('447', 'C', 40000, 50000, None),
    ('471', 'D', 30000, 35000, None),
    ('521', 'D', 780000, 740000, None),
    ('56', 'C', 0, 100000, 'Le découvert bancaire de 100 000 F a été remboursé : le compte n’existe plus.'),
    ('571', 'D', 70000, 60000, None),
    ('601', 'D', 8100000, 8600000, None),
    ('6031', 'D', -250000, 120000, 'Même raison que le stock : il a augmenté de 250 000 F, ce qui diminue les achats.'),
    ('605', 'D', 1180000, 1050000, None),
    ('61', 'D', 420000, 380000, None),
    ('62', 'D', 1150000, 1020000, None),
    ('63', 'D', 810000, 680000, 'Honoraires et assurance en hausse (à confirmer avec le gérant).'),
    ('64', 'D', 385000, 366000, None),
    ('65', 'D', 145000, 70000, None),
    ('66', 'D', 2980000, 2720000, None),
    ('67', 'D', 190000, 148000, None),
    ('681', 'D', 860000, 640000, 'Les dotations de l’année : logiciels 80 000 + bâtiment 340 000 + matériel 250 000 + véhicule 190 000 F.'),
    ('81', 'D', 45000, 0, None),
    ('89', 'D', 160000, 234000, None),
    ('701', 'C', 12200000, 13500000, None),
    ('706', 'C', 3560000, 3100000, None),
    ('707', 'C', 240000, 180000, None),
    ('75', 'C', 60000, 40000, None),
    ('77', 'C', 15000, 8000, None),
    ('82', 'C', 300000, 0, 'Vente du véhicule : 300 000 F encaissés.'),
]
# Comptes déjà expliqués au départ (par Kofi Santos, le 27/11) ; les autres signalés attendent une explication.
EXPLIQUES_AU_DEPART = ['245', '82', '244', '2844', '2831', '681', '12', '16']
LIBELLES_PROTO = {  # repli : comptes du prototype absents du plan du dépôt (le plan d'Ets Kossi, lu dans #planDossierData, prime)
    '2813': 'Amortissements des logiciels', '2831': 'Amortissements des bâtiments', '2844': 'Amortissements du mobilier et du matériel de bureau',
    '2845': 'Amortissements du matériel de transport', '471': 'Débiteurs et créditeurs divers', '521': 'Banques locales', '571': 'Caisse siège social',
}


def lire_json(html, ident):
    m = re.search(r'<script type="application/json" id="%s">(.*?)</script>' % ident, html, re.S)
    assert m, 'le prototype n’a pas #%s' % ident
    return json.loads(m.group(1))


def nombre(s):
    s = s.replace('&nbsp;', '').replace('&minus;', '-').replace('−', '-').replace(' ', '').replace(' ', '').replace('\xa0', '')
    return int(s)


def poste(html, ref):
    """Le premier couple (N, N-1) de la ligne `ref` du Bilan ou du compte de résultat."""
    m = re.search(r'<td class="crs-ref">%s(?:<sup[^>]*>[^<]*</sup>)?</td>[^\n]*?<td class="crs-n">([^<]*)</td><td class="crs-n n1">([^<]*)</td>' % ref, html)
    assert m, 'ligne %s introuvable dans le Bilan ou le compte de résultat du prototype' % ref
    return nombre(m.group(1)), nombre(m.group(2))


def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def construire(chemin):
    html = io.open(chemin, encoding='utf-8', newline='').read()
    plan = {x['numero']: x['libelle'] for x in json.load(io.open(os.path.join(DEPOT, 'referentiels', 'plan-comptable-syscohada.json'), encoding='utf-8'))}
    plan_kossi = lire_json(html, 'planDossierData')['plan']['kossi']    # le plan unique d'Ets Kossi (generer-plan-dossier.py), jamais recopié ici
    ana = lire_json(html, 'anaData')['masses']
    lib = {}
    for c, _s, _n, _n1, _x in BALANCE:
        l = plan_kossi.get(c) or LIBELLES_PROTO.get(c) or plan.get(c)
        assert l, 'compte %s inconnu du plan du dépôt et du prototype' % c
        lib[c] = l

    # ── 1 · la balance s'équilibre, pour chaque exercice ────────────────────────────────────────────────────────────
    def signe(s, v):
        return v if s == 'D' else -v
    for i, nom in ((2, '2025'), (3, '2024')):
        tot = sum(signe(l[1], l[i]) for l in BALANCE)
        assert tot == 0, 'la balance %s n’est pas équilibrée : %d' % (nom, tot)
    deb = sum(l[2] for l in BALANCE if l[1] == 'D' and l[2] > 0) + sum(-l[2] for l in BALANCE if l[1] == 'C' and l[2] < 0)
    cre = sum(l[2] for l in BALANCE if l[1] == 'C' and l[2] > 0) + sum(-l[2] for l in BALANCE if l[1] == 'D' and l[2] < 0)
    assert deb == cre

    B = {c: (s, n, n1) for c, s, n, n1, _x in BALANCE}

    def somme(comptes, k, poids=None):
        return sum((poids or {}).get(c, 1) * B[c][k] for c in comptes)

    # ── 2 · les comptes de la balance retrouvent le Bilan et le compte de résultat lus dans le prototype ───────────
    for k, nom in ((1, 'N'), (2, 'N-1')):
        pas = {'2813': -1, '2831': -1, '2844': -1, '2845': -1}
        immo = somme(['22', '213', '231', '244', '245', '27', '2813', '2831', '2844', '2845'], k, pas)
        assert immo == ana['ACTIF_IMMOBILISE'][k - 1] == poste(html, 'AZ')[k - 1], 'immobilisations %s' % nom
        assert B['31'][k] == poste(html, 'BB')[k - 1] == ana['STOCKS'][k - 1]
        assert B['411'][k] == poste(html, 'BI')[k - 1] == ana['CLIENTS'][k - 1]
        assert B['421'][k] + B['471'][k] == poste(html, 'BJ')[k - 1]
        assert B['521'][k] + B['571'][k] == poste(html, 'BS')[k - 1] == ana['TRESO_ACTIF'][k - 1]
        assert B['401'][k] == poste(html, 'DJ')[k - 1] == ana['FOURNISSEURS'][k - 1]
        assert B['431'][k] + B['444'][k] + B['447'][k] == poste(html, 'DK')[k - 1]
        assert B['56'][k] == poste(html, 'DR')[k - 1] == ana['TRESO_PASSIF'][k - 1]
        assert B['16'][k] == poste(html, 'DD')[k - 1] == ana['DETTES_FIN'][k - 1]
        assert B['101'][k] == poste(html, 'CA')[k - 1]
        assert B['12'][k] == poste(html, 'CH')[k - 1]
        assert B['14'][k] == poste(html, 'CL')[k - 1]
        assert B['101'][k] + B['12'][k] + B['14'][k] == ana['CP_MASSE'][k - 1]
        assert B['701'][k] == poste(html, 'TA')[k - 1] == ana['VENTES_MARCH'][k - 1]
        assert B['601'][k] == -poste(html, 'RA')[k - 1] == ana['ACHATS'][k - 1]
        assert -B['6031'][k] == poste(html, 'RB')[k - 1]
        assert B['701'][k] + B['706'][k] + B['707'][k] == poste(html, 'XB')[k - 1] == ana['CA'][k - 1]
        assert B['605'][k] == -poste(html, 'RE')[k - 1]
        assert B['61'][k] == -poste(html, 'RG')[k - 1]
        assert B['62'][k] + B['63'][k] == -poste(html, 'RH')[k - 1]
        assert B['64'][k] == -poste(html, 'RI')[k - 1]
        assert B['65'][k] == -poste(html, 'RJ')[k - 1]
        assert B['66'][k] == -poste(html, 'RK')[k - 1]
        assert B['681'][k] == -poste(html, 'RL')[k - 1]
        assert B['67'][k] == -poste(html, 'RM')[k - 1]
        assert B['89'][k] == -poste(html, 'RS')[k - 1]
        assert B['75'][k] == poste(html, 'TH')[k - 1] and B['77'][k] == poste(html, 'TK')[k - 1]
        assert B['82'][k] == poste(html, 'TN')[k - 1] and B['81'][k] == -poste(html, 'RO')[k - 1]
        assert B['707'][k] == poste(html, 'TD')[k - 1] and B['706'][k] == poste(html, 'TC')[k - 1]
        produits = sum(B[c][k] for c in ('701', '706', '707', '75', '77', '82'))
        charges = sum(B[c][k] for c in ('601', '6031', '605', '61', '62', '63', '64', '65', '66', '67', '681', '81', '89'))
        res = produits - charges
        assert res == poste(html, 'XI')[k - 1] == poste(html, 'CJ')[k - 1] == ana['RESULTAT'][k - 1], 'résultat %s : %d' % (nom, res)
        assert produits == poste(html, 'XB')[0 if False else k - 1] + poste(html, 'TH')[k - 1] + poste(html, 'TK')[k - 1] + poste(html, 'TN')[k - 1]
    # identités qui portent les explications proposées
    assert B['12'][0 + 1] == B['12'][2] + poste(html, 'CJ')[1], 'le report à nouveau 2025 n’est pas celui de 2024 plus le résultat de 2024'
    assert B['16'][2] - B['16'][1] == 200000
    assert B['31'][1] - B['31'][2] == 250000 == -B['6031'][1]
    dot = {'2813': 80000, '2831': 340000, '2844': 250000}
    for c, v in dot.items():
        assert B[c][1] - B[c][2] == v, 'dotation %s' % c
    cession_brut, cession_amort = 300000, 255000
    assert B['245'][2] - B['245'][1] == cession_brut
    assert cession_brut - cession_amort == B['81'][1] == 45000
    assert B['2845'][1] - (B['2845'][2] - cession_amort) == 190000
    assert sum(dot.values()) + 190000 == B['681'][1], 'les dotations ne s’expliquent pas'
    assert B['82'][1] == 300000 and B['244'][1] - B['244'][2] == 525000
    assert B['411'][2] - B['411'][1] == 260000 and B['401'][2] - B['401'][1] == 180000

    # ── 3 · le double seuil de la revue analytique (STORY-1159 AC-2, AC-3) ─────────────────────────────────────────
    ca = ana['CA'][0]
    seuil_montant = round(ca * SEUIL_CA_PCT / 100)
    assert seuil_montant == 80000

    def signale(n, n1, pct=SEUIL_PCT, mt=seuil_montant):
        var = n - n1
        if abs(var) <= mt:
            return False
        if n1 == 0 or n == 0:
            return True          # compte nouveau ou disparu au-delà du seuil en montant (AC-3)
        return abs(var) * 100.0 / abs(n1) > pct
    sign = [c for c, s, n, n1, x in BALANCE if signale(n, n1)]
    # cas qui doivent tomber du bon côté
    assert signale(*B['245'][1:]) and signale(*B['82'][1:]) and signale(*B['56'][1:]), 'nouveau ou disparu au-delà du seuil'
    assert not signale(*B['81'][1:]), 'un compte nouveau sous le seuil en montant n’est pas signalé'
    assert B['2813'][1] - B['2813'][2] == seuil_montant and not signale(*B['2813'][1:]), 'exactement au seuil en montant : pas signalé'
    assert (B['2813'][1] - B['2813'][2]) * 100.0 / B['2813'][2] > SEUIL_PCT
    assert not signale(*B['65'][1:]) and (B['65'][1] - B['65'][2]) * 100.0 / B['65'][2] > SEUIL_PCT and (B['65'][1] - B['65'][2]) < seuil_montant, 'un grand pourcentage sur peu d’argent'
    assert not signale(*B['605'][1:]) and (B['605'][1] - B['605'][2]) > seuil_montant, 'beaucoup d’argent, peu de pourcentage'
    assert not signale(*B['706'][1:]) and 14.8 < (B['706'][1] - B['706'][2]) * 100.0 / B['706'][2] < 15.0
    assert not signale(*B['431'][1:])
    attendu_signales = ['12', '16', '244', '245', '2831', '2844', '31', '401', '411', '56', '6031', '63', '681', '82']
    assert sorted(sign) == sorted(attendu_signales), sorted(sign)
    for c in sign:
        assert BALANCE[[x[0] for x in BALANCE].index(c)][4], 'pas d’explication proposée pour %s' % c
    assert all(c in sign for c in EXPLIQUES_AU_DEPART)
    a_expliquer = [c for c in sign if c not in EXPLIQUES_AU_DEPART]

    # empreinte de la balance (version figée de la revue)
    canon = '\n'.join('%s|%d|%d' % (c, n, n1) for c, _s, n, n1, _x in sorted(BALANCE, key=lambda z: z[0]))
    empreinte_balance = sha(canon)

    # ── 4 · les feuilles de justification (STORY-1160) ─────────────────────────────────────────────────────────────
    def feu(i, cycle, titre, terme, comptes, elements, statut, prep=None, prep_le=None, rev=None, rev_le=None, ecart_motif=None, phrase=''):
        return {'id': i, 'cycle': cycle, 'titre': titre, 'terme': terme, 'comptes': comptes, 'elements': elements, 'statut': statut,
                'prepPar': prep, 'prepLe': prep_le, 'revuPar': rev, 'revuLe': rev_le, 'ecartMotif': ecart_motif, 'phrase': phrase}
    el = lambda i, k, l, m, lien=None: {'id': i, 'k': k, 'lib': l, 'm': m, 'lien': lien}
    FEUILLES = [
        feu('tres', 'Trésorerie', 'L’argent en banque et en caisse', 'trésorerie', [['521', 1], ['571', 1]], [
            el('tres1', 'releve', 'Relevé de la banque BOA au 31/12/2025', 790000, {'t': 'ajouter', 'txt': 'Le relevé de décembre n’est pas encore aux archives du client'}),
            el('tres2', 'rapprochement', 'Chèques émis et pas encore débités par la banque (état de rapprochement au 31/12/2025)', -10000, {'t': 'tab', 'tab': 'rapprochement', 'txt': 'Voir le rapprochement'}),
            el('tres3', 'piece', 'Procès-verbal de caisse du 31/12/2025, signé', 70000, None)],
            'PREPAREE', 'Awa Diallo', '2026-11-26'),
        feu('cli', 'Clients', 'Ce que les clients vous doivent', 'clients', [['411', 1]], [
            el('cli1', 'detail', 'Mairie de Kara : factures non payées', 250000, None),
            el('cli2', 'detail', 'Pharmacie du Golfe : factures non payées', 90000, None),
            el('cli3', 'detail', 'Boulangerie Tokoin : factures non payées', 60000, None),
            el('cli4', 'detail', 'Autres clients : quatre factures de moins de 20 000 F', 30000, None)],
            'PREPAREE', 'Kofi Santos', '2026-11-27'),
        feu('fou', 'Fournisseurs', 'Ce que vous devez aux fournisseurs', 'fournisseurs', [['401', 1]], [
            el('fou1', 'piece', 'CEET : facture FA-0127', 106200, {'t': 'arc', 'arc': 'pc17', 'txt': 'Voir aux archives'}),
            el('fou2', 'piece', 'SODIGAZ : facture SG-4100', 56640, {'t': 'arc', 'arc': 'pc18', 'txt': 'Voir aux archives'}),
            el('fou3', 'detail', 'Autres factures de décembre non payées (détail du compte, non lettré)', 257160, None)],
            'A_PREPARER'),
        feu('per', 'Personnel', 'Les avances faites aux employés', 'personnel', [['421', 1]], [
            el('per1', 'piece', 'Avance sur salaire du 12/12/2025, reçu signé', 20000, None)],
            'A_PREPARER'),
        feu('etat', 'État et organismes sociaux', 'Ce que vous devez à l’État et à la CNSS', 'État et organismes sociaux', [['431', 1], ['447', 1], ['444', 1]], [
            el('etat1', 'piece', 'CNSS : cotisations de décembre', 110000, None),
            el('etat2', 'piece', 'Impôts retenus sur les salaires et les honoraires de décembre', 40000, None),
            el('etat3', 'piece', 'TVA de décembre due, déclaration déposée', 80000, {'t': 'arc', 'arc': 'pc21', 'txt': 'Voir aux archives'})],
            'A_PREPARER'),
        feu('immo', 'Immobilisations', 'Ce que l’entreprise possède (terrains, bâtiments, matériel)', 'immobilisations, valeur nette', [['22', 1], ['213', 1], ['231', 1], ['244', 1], ['245', 1], ['27', 1], ['2813', -1], ['2831', -1], ['2844', -1], ['2845', -1]], [
            el('immo1', 'registre', 'Terrains', 1500000, {'t': 'tab', 'tab': 'immobilisations', 'txt': 'Voir le registre'}),
            el('immo2', 'registre', 'Bâtiments, après amortissement', 1200000, {'t': 'tab', 'tab': 'immobilisations', 'txt': 'Voir le registre'}),
            el('immo3', 'registre', 'Logiciels, après amortissement', 300000, {'t': 'tab', 'tab': 'immobilisations', 'txt': 'Voir le registre'}),
            el('immo4', 'registre', 'Matériel et mobilier, après amortissement', 325000, {'t': 'tab', 'tab': 'immobilisations', 'txt': 'Voir le registre'}),
            el('immo5', 'registre', 'Matériel de transport, après amortissement', 175000, {'t': 'tab', 'tab': 'immobilisations', 'txt': 'Voir le registre'}),
            el('immo6', 'registre', 'Dépôts et prêts', 250000, {'t': 'tab', 'tab': 'immobilisations', 'txt': 'Voir le registre'})],
            'REVUE', 'Kofi Santos', '2026-11-20', 'Awa Diallo', '2026-11-22'),
        feu('stk', 'Stocks', 'Le stock de marchandises', 'stocks', [['31', 1]], [
            el('stk1', 'piece', 'Inventaire de clôture du 31/12/2025, valeur retenue', 620000, {'t': 'tab', 'tab': 'inventaire', 'txt': 'Voir l’inventaire'})],
            'REVUE', 'Kofi Santos', '2026-11-20', 'Awa Diallo', '2026-11-22'),
        feu('cp', 'Capitaux propres', 'Ce que le patron a mis dans l’entreprise', 'capitaux propres', [['101', 1], ['12', 1], ['14', 1]], [
            el('cp1', 'piece', 'Capital : statuts à jour', 3000000, None),
            el('cp2', 'piece', 'Report à nouveau : décision d’affecter le bénéfice de 2024 (800 000 F) + report antérieur (200 000 F)', 1000000, None),
            el('cp3', 'tableau', 'Subvention d’investissement : tableau de reprise', 150000, None)],
            'REVUE', 'Awa Diallo', '2026-11-18', 'Kofi Santos', '2026-11-19'),
        feu('det', 'Dettes financières', 'Ce qui reste à rembourser à la banque', 'dettes financières', [['16', 1]], [
            el('det1', 'tableau', 'Tableau de remboursement de l’emprunt : capital restant dû au 31/12/2025', 700000, None)],
            'REVUE', 'Kofi Santos', '2026-11-21', 'Awa Diallo', '2026-11-22'),
        feu('att', 'Compte d’attente', 'Les sommes qui attendent d’être classées', 'compte d’attente', [['471', 1]], [
            el('att1', 'releve', 'Versement du 19/12/2025 sur le relevé de la banque, client non identifié', 20000, None)],
            'A_PREPARER', None, None, None, None, None,
            phrase='Il reste 10 000 F que rien n’explique.'),
    ]
    soldes_feuilles = {}
    for f in FEUILLES:
        s = sum(w * B[c][1] for c, w in f['comptes'])
        soldes_feuilles[f['id']] = s
        tot = sum(e['m'] for e in f['elements'])
        if f['id'] == 'att':
            assert s - tot == 10000, 'la feuille du compte d’attente doit montrer un écart de 10 000 F'
        else:
            assert s == tot, 'feuille %s : solde %d ≠ éléments %d' % (f['id'], s, tot)
        for c, w in f['comptes']:
            assert c in B
        if f['statut'] == 'REVUE':
            assert f['revuPar'] != f['prepPar'], 'une feuille revue par son préparateur'
        if f['statut'] == 'PREPAREE':
            assert s - tot == 0
    total_soldes = sum(soldes_feuilles.values())
    revu = sum(soldes_feuilles[f['id']] for f in FEUILLES if f['statut'] == 'REVUE')

    def canon_feuille(f):
        return json.dumps([f['id'], soldes_feuilles[f['id']], [[e['k'], e['lib'], e['m']] for e in f['elements']], f['ecartMotif'], f['prepPar'], f['revuPar']], ensure_ascii=False, separators=(',', ':'))
    empreintes_feuilles = {f['id']: sha(canon_feuille(f)) for f in FEUILLES if f['statut'] == 'REVUE'}

    # ── 5 · le programme de travail (STORY-1161) : les échéances se calculent ──────────────────────────────────────
    proc = json.load(io.open(os.path.join(DEPOT, 'referentiels', 'procedures-fiscales-togo.json'), encoding='utf-8'))
    ech = None

    def cherche(x):
        nonlocal ech
        if isinstance(x, dict):
            if x.get('typeContribuable') == 'societe' and 'dateLimite' in x:
                ech = x
            for v in x.values():
                cherche(v)
        elif isinstance(x, list):
            for v in x:
                cherche(v)
    cherche(proc)
    assert ech and ech['dateLimite'] == '30-04', 'la date de dépôt ne se lit pas au paquet fiscal'
    jj, mm = ech['dateLimite'].split('-')[1], ech['dateLimite'].split('-')[0]
    # le fichier écrit « jour-mois » : 30-04 = 30 avril
    jour, mois = int(ech['dateLimite'].split('-')[0]), int(ech['dateLimite'].split('-')[1])
    depot = '%d-%02d-%02d' % (EXERCICE + 1, mois, jour)
    assert depot == '2026-04-30'

    def T(i, cycle, lib, preuve, resp, off, auto=None, statut='A_FAIRE', par=None, le=None, motif=None):
        return {'id': i, 'cycle': cycle, 'lib': lib, 'preuve': preuve, 'resp': resp, 'off': off, 'auto': auto, 'statut': statut, 'par': par, 'le': le, 'motif': motif}
    TACHES = [
        T('t01', 'Pour commencer', 'Vérifier que la balance d’ouverture est celle de la clôture de l’an dernier', {'t': 'texte', 'txt': 'Balance 2024 de référence'}, 'Kofi Santos', 15, statut='FAIT', par='Kofi Santos', le='2026-02-10'),
        T('t02', 'Pour commencer', 'Passer les contrôles de la balance : aucune anomalie bloquante', {'t': 'texte', 'txt': 'Contrôles de la balance 2025'}, 'Kofi Santos', 20, statut='FAIT', par='Kofi Santos', le='2026-02-12'),
        T('t03', 'Ce qui a bougé', 'Expliquer les comptes qui ont bougé de plus de 15 % (revue analytique)', {'t': 'vue', 'vue': 'revue', 'txt': 'La revue ci-dessus'}, 'Kofi Santos', 45, auto='revue'),
        T('t04', 'Les soldes', 'Rapprocher la banque au 31/12/2025', {'t': 'tab', 'tab': 'rapprochement', 'txt': 'État de rapprochement'}, 'Kofi Santos', 45),
        T('t05', 'Les soldes', 'Compter le stock et signer l’inventaire de clôture', {'t': 'tab', 'tab': 'inventaire', 'txt': 'Inventaire de clôture'}, 'Awa Diallo', 40, statut='FAIT', par='Awa Diallo', le='2026-02-08'),
        T('t06', 'Les soldes', 'Passer les amortissements et la vente du véhicule', {'t': 'tab', 'tab': 'immobilisations', 'txt': 'Registre des immobilisations'}, 'Kofi Santos', 40, statut='FAIT', par='Kofi Santos', le='2026-02-09'),
        T('t07', 'Les soldes', 'Justifier chaque solde : une feuille par poste, revue par une autre personne', {'t': 'vue', 'vue': 'soldes', 'txt': 'Les feuilles ci-dessus'}, 'Kofi Santos', 75, auto='feuilles'),
        T('t08', 'Les soldes', 'Contrôler la paie de décembre et les dettes sociales', {'t': 'dossier', 'tab': 'paie', 'txt': 'La paie du client'}, 'Kofi Santos', 50),
        T('t09', 'Les soldes', 'Vérifier que la TVA de décembre est déclarée', {'t': 'arc', 'arc': 'pc21', 'txt': 'Déclaration aux archives'}, 'Awa Diallo', 45),
        T('t10', 'Les soldes', 'Estimer ce que les clients ne paieront pas (dépréciations)', {'t': 'tab', 'tab': 'finexo', 'txt': 'Fin d’exercice'}, 'Awa Diallo', 60, statut='SANS_OBJET', par='Awa Diallo', le='2026-02-11', motif='Aucun client en retard de plus de six mois au 31/12/2025.'),
        T('t11', 'Les états', 'Relire le Bilan et le compte de résultat avec la balance', {'t': 'texte', 'txt': 'Bilan et compte de résultat 2025'}, 'Awa Diallo', 80, statut='FAIT', par='Awa Diallo', le='2026-02-13'),
        T('t12', 'Les états', 'Calculer l’impôt sur les bénéfices et les acomptes', {'t': 'tab', 'tab': 'fiscal', 'txt': 'Impôts et taxes'}, 'Awa Diallo', 85),
        T('t13', 'Les états', 'Remettre la lettre de recommandations au client', {'t': 'vue', 'vue': 'client', 'txt': 'La lettre ci-dessous'}, 'Awa Diallo', 100, auto='lettre'),
    ]
    from datetime import date, timedelta
    d0 = date.fromisoformat(CLOTURE)
    echeances = {t['id']: (d0 + timedelta(days=t['off'])).isoformat() for t in TACHES}
    assert max(echeances.values()) < depot, 'une échéance du cabinet tombe après le dépôt'

    # ── 6 · la grille de contrôle interne (STORY-1162 AC-1) : chaque question porte sa réponse attendue ────────────
    QUESTIONS = [
        {'id': 'q1', 'q': 'La même personne saisit les factures et les paie ?', 'att': 'Non', 'risque': 'Une erreur ou un détournement ne serait vu par personne.',
         'reco': 'Faire saisir les factures par une personne et valider les paiements par une autre (le gérant ou son adjoint).'},
        {'id': 'q2', 'q': 'Chaque vente donne-t-elle une facture numérotée ?', 'att': 'Oui', 'risque': 'Des ventes pourraient ne pas être enregistrées.',
         'reco': 'Numéroter les factures de vente sans trou, et garder le carnet.'},
        {'id': 'q3', 'q': 'La caisse est-elle comptée chaque semaine et signée ?', 'att': 'Oui', 'risque': 'Un manque de caisse n’est vu qu’à la fin de l’année.',
         'reco': 'Compter la caisse une fois par semaine et signer le procès-verbal.'},
        {'id': 'q4', 'q': 'Garde-t-on un reçu pour chaque dépense payée en espèces ?', 'att': 'Oui', 'risque': 'Des dépenses sans pièce peuvent être refusées en cas de contrôle fiscal.',
         'reco': 'Exiger un reçu ou une facture pour toute dépense, et le ranger avec le journal de caisse.'},
        {'id': 'q5', 'q': 'Le stock est-il compté au moins une fois par an ?', 'att': 'Oui', 'risque': 'Le stock et la marge seraient faux.',
         'reco': 'Faire l’inventaire au 31 décembre, compté par deux personnes.'},
        {'id': 'q6', 'q': 'Les relevés de la banque sont-ils rapprochés chaque mois ?', 'att': 'Oui', 'risque': 'Une erreur de la banque ou un paiement oublié resterait longtemps.',
         'reco': 'Rapprocher la banque à la fin de chaque mois.'},
        {'id': 'q7', 'q': 'Le gérant mélange-t-il ses dépenses personnelles et celles de l’entreprise ?', 'att': 'Non', 'risque': 'Les charges de l’entreprise sont faussées et l’impôt aussi.',
         'reco': 'Séparer les comptes et payer ses dépenses personnelles de son propre compte.'},
        {'id': 'q8', 'q': 'Chaque salaire est-il payé sur la base d’un bulletin écrit ?', 'att': 'Oui', 'risque': 'Litige possible avec un employé ou la CNSS.',
         'reco': 'Établir un bulletin pour chaque paie et le faire signer.'},
        {'id': 'q9', 'q': 'Les factures des fournisseurs sont-elles classées et gardées ?', 'att': 'Oui', 'risque': 'Des charges sans facture ne sont pas déductibles.',
         'reco': 'Classer les factures par mois et les remettre au cabinet chaque semaine.'},
        {'id': 'q10', 'q': 'Un seul mot de passe est-il partagé par tous pour le logiciel de caisse ?', 'att': 'Non', 'risque': 'On ne sait plus qui a fait quoi.',
         'reco': 'Un accès par personne, et changer le mot de passe quand quelqu’un part.'},
    ]
    REPONSES = {'q1': 'Oui', 'q2': 'Oui', 'q3': 'Non', 'q4': 'Non', 'q5': None, 'q6': 'Oui', 'q7': 'Non', 'q8': 'Oui', 'q9': 'Oui', 'q10': None}
    non_conformes = [q['id'] for q in QUESTIONS if REPONSES[q['id']] and REPONSES[q['id']] != q['att']]
    assert non_conformes == ['q1', 'q3', 'q4'], non_conformes
    # le cas de test de l'AC-1 : « la même personne saisit et paie ? » répondu Oui n'est PAS conforme
    assert [q for q in QUESTIONS if q['id'] == 'q1'][0]['att'] == 'Non'
    PRECEDENTES = [
        {'id': 'p1', 'constat': 'Les factures d’achat n’étaient pas classées par mois.', 'reco': 'Classer les factures par mois dans le classeur.', 'statut': 'VERIFIEE', 'verifLe': '2026-02-14',
         'verifTxt': 'Corrigé : le classeur est tenu à jour.'},
        {'id': 'p2', 'constat': 'Le stock n’était pas compté en fin d’année.', 'reco': 'Faire l’inventaire au 31 décembre.', 'statut': 'VERIFIEE', 'verifLe': '2026-02-14',
         'verifTxt': 'Corrigé : l’inventaire du 31/12/2025 est signé.'},
        {'id': 'p3', 'constat': 'Le registre des immobilisations n’était pas tenu à jour.', 'reco': 'Inscrire chaque achat de matériel au registre le jour de l’achat.', 'statut': 'OUVERTE', 'verifLe': '2026-02-14',
         'verifTxt': 'Pas corrigé : deux achats de 2025 n’y étaient pas.'},
    ]

    return {
        'auj': AUJ, 'exercice': EXERCICE, 'n1': EXERCICE - 1, 'cloture': CLOTURE, 'depot': depot, 'depotJourMois': ech['dateLimite'],
        'client': {'nom': CLIENT, 'gerant': GERANT, 'nif': '1000745307'},
        'balance': {'version': 2, 'source': 'Sage 100', 'valideeLe': '2026-02-04', 'refN1': 'Balance 2024 de référence', 'empreinte': empreinte_balance},
        'ca': ca, 'seuilPct': SEUIL_PCT, 'seuilCaPct': SEUIL_CA_PCT, 'seuilMontant': seuil_montant,
        'personnes': PERSONNES,
        'comptes': [{'n': c, 'l': lib[c], 's': s, 'N': n, 'N1': n1, 'sugg': x} for c, s, n, n1, x in BALANCE],
        'expliquesAuDepart': {c: {'motif': B_X, 'par': 'Kofi Santos', 'le': '2026-11-27'} for c, B_X in ((c, [x for cc, s, n, n1, x in BALANCE if cc == c][0]) for c in EXPLIQUES_AU_DEPART)},
        'feuilles': FEUILLES,
        'motifsEcart': ['Erreur de saisie, corrigée par une écriture en janvier 2026', 'Le client a été prévenu, la somme sera classée à son prochain paiement', 'Autre motif (à écrire)'],
        'taches': TACHES, 'echeances': echeances,
        'grille': {'version': '2026.1', 'statut': 'proposée, à valider par l’expert du cabinet', 'questions': QUESTIONS, 'reponses': REPONSES},
        'precedentes': PRECEDENTES,
        'attendu': {
            'signales': sorted(sign), 'aExpliquer': sorted(a_expliquer), 'empreinteBalance': empreinte_balance,
            'debit': deb, 'credit': cre, 'totalSoldes': total_soldes, 'revu': revu,
            'soldesFeuilles': soldes_feuilles, 'empreintesFeuilles': empreintes_feuilles,
            'nonConformes': non_conformes, 'resultat': [ana['RESULTAT'][0], ana['RESULTAT'][1]],
            'signalesSeuilsLarges': sorted(c for c, s, n, n1, x in BALANCE if signale(n, n1, 10.0, 40000)),
            'signalesSeuilsSerres': sorted(c for c, s, n, n1, x in BALANCE if signale(n, n1, 30.0, 200000)),
        },
    }


if __name__ == '__main__':
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    sys.stdout.buffer.write(json.dumps(construire(chemin), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))
