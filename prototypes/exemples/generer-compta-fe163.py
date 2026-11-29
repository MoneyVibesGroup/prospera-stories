#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-163 : les anomalies du journal et l'export des écritures (données de #anoData du prototype).

Rien n'est écrit à la main côté montants qui puisse se calculer. Le script LIT, dans le prototype :
  - les écritures de FE-159 (#ecrData) : toutes celles du cabinet, avec leur pièce, leur statut et leur validation ;
  - les contrôles de FE-160 (#clmData) : le compte d'attente d'Ets Kossi (35 000 FCFA depuis le 12/08) et les mois clos ;
  - la caisse d'Ets Kossi (#caiData, FE-162) : les dépenses en espèces et les portefeuilles de mobile money ;
  - les factures d'achat de FE-149 (#facData) : les brouillards d'achat d'Ets Kossi (CEET, SODIGAZ, M. AMEGAN) et la pièce
    SG-5521 que FE-149 signale comme doublon probable.
et il CALCULE :
  - les anomalies, en appliquant UNE FOIS CHAQUE règle du premier lot de STORY-1157 (AC-1) au journal ainsi formé ;
  - le fichier des écritures de chaque comptabilité (STORY-1158 AC-1) : écritures validées des mois clos, dans l'ordre des
    numéros, une ligne par mouvement, avec le nombre de lignes, le total des débits et des crédits et l'empreinte SHA-256 ;
  - la chaîne de la piste d'audit (STORY-1158 AC-3, AC-4) : la tête, calculée comme le fait l'écran.
Il s'arrête si :
  - une écriture ne balance pas, ou si le total des débits du fichier n'est pas celui des crédits ;
  - une des règles ne trouve rien dans le journal de démonstration alors qu'elle devait trouver quelque chose (doublon de
    facture, pièce manquante, compte d'attente) ou trouve quelque chose là où le cas négatif le refuse (même montant à 25 jours,
    portefeuille ouvert depuis longtemps, compte de client ou de fournisseur) ;
  - une écriture exportée n'est pas validée, ou n'est pas dans un mois clos, ou le fichier n'est pas dans l'ordre des numéros ;
  - la chaîne de la piste ne se recalcule pas.
Les règles et les seuils (8 jours, 7 jours) sont ceux de STORY-1157 ; chacun est un PARAMÈTRE, valeur proposée « à valider par
l'expert ». Le plafond de dépense en espèces n'a AUCUNE valeur par défaut (FE-162) : la règle attend qu'un associé en fixe un.
Les noms de code des règles ne sont pas dans la story : ils sont une PROPOSITION de la maquette (« contrat à confirmer »).
Aucun fichier de contribuable n'est lu. Aucun numéro de compte n'est inventé : ceux du prototype ou du dépôt.

Usage : python -I generer-compta-fe163.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import hashlib
import io
import json
import os
import re
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
AUJ = '2026-11-29'
ANNEE = 2026
PAR_DEF = 'Awa Diallo'
JOURS_ATTENTE = 8       # un compte d'attente ancien de plus de huit jours (STORY-1157 AC-1)
JOURS_MEME_MONTANT = 7  # même montant au même fournisseur en sept jours
CLOS_JUSQUA_MOIS = 7    # janvier à juillet clos (FE-159, FE-160)

COLONNES = ['journal', 'numero', 'date', 'piece', 'compte', 'auxiliaire', 'libelle', 'debit', 'credit', 'lettrage',
            'date_validation', 'auteur', 'origine']

# Le catalogue du premier lot (STORY-1157 AC-1). Gravité : S = sérieuse, V = à vérifier (proposition, à valider par l'expert).
REGLES = [
    {'code': 'FACTURE_EN_DOUBLE', 'g': 'S', 'nom': 'La même facture d’un fournisseur est inscrite deux fois',
     'detail': 'Même fournisseur et même numéro de facture dans deux écritures.'},
    {'code': 'MEME_MONTANT_7J', 'g': 'V', 'nom': 'Deux paiements du même montant au même fournisseur en une semaine',
     'detail': 'Même fournisseur, même montant, à sept jours d’écart au plus, avec deux numéros de facture différents.'},
    {'code': 'FOURNISSEUR_DEBITEUR', 'g': 'V', 'nom': 'Un fournisseur vous doit de l’argent',
     'detail': 'Le compte d’un fournisseur est débiteur : on lui a payé plus que ce qu’on lui devait.'},
    {'code': 'CLIENT_CREDITEUR', 'g': 'V', 'nom': 'Un client a payé plus que ce qu’il doit',
     'detail': 'Le compte d’un client est créditeur : rendez-lui l’argent ou gardez-le pour sa prochaine facture.'},
    {'code': 'ATTENTE_ANCIEN', 'g': 'V', 'nom': 'Une somme attend depuis plus de huit jours dans le compte d’attente',
     'detail': 'Un mouvement non identifié reste au compte d’attente (471) plus de huit jours.'},
    {'code': 'SANS_PIECE', 'g': 'S', 'nom': 'Une écriture n’a aucune pièce rattachée',
     'detail': 'Ni facture, ni reçu, ni relevé n’est attaché à l’écriture.'},
    {'code': 'ESPECES_AU_DELA_DU_PLAFOND', 'g': 'S', 'nom': 'Une dépense en espèces dépasse le plafond du dossier',
     'detail': 'Le plafond est fixé dans la caisse (FE-162) ; sans plafond, cette règle attend.'},
    {'code': 'PAIEMENT_PORTEFEUILLE_NEUF', 'g': 'S', 'nom': 'Un paiement part vers un portefeuille ou un compte ouvert ce mois-ci',
     'detail': 'Le paiement à un fournisseur passe par un portefeuille de mobile money ou un compte bancaire ouvert dans le mois.'},
    {'code': 'COMPENSATION_SANS_CONVENTION', 'g': 'S', 'nom': 'Un client et un fournisseur se compensent sans convention',
     'detail': 'Une même écriture solde un compte de client contre un compte de fournisseur, sans convention écrite.'},
    {'code': 'CONTREPASSATION_DOUBLE', 'g': 'S', 'nom': 'Une écriture déjà contrepassée l’est une seconde fois',
     'detail': 'Deux contre-passations pour la même écriture.'},
]
MOTIFS = {
    'FACTURE_EN_DOUBLE': ['Deux factures différentes qui portent le même numéro chez le fournisseur', 'Facture réémise par le fournisseur, l’ancienne est annulée', 'Autre motif (à écrire)'],
    'MEME_MONTANT_7J': ['Deux achats réels du même montant', 'Autre motif (à écrire)'],
    'FOURNISSEUR_DEBITEUR': ['Avance versée au fournisseur, facture à venir', 'Remboursement attendu du fournisseur', 'Autre motif (à écrire)'],
    'CLIENT_CREDITEUR': ['Avance reçue du client, à imputer à sa prochaine facture', 'Remboursement en cours', 'Autre motif (à écrire)'],
    'ATTENTE_ANCIEN': ['Versement en cours d’identification : le client a été prévenu', 'Erreur de la banque ou de l’opérateur, en attente de sa correction', 'Autre motif (à écrire)'],
    'SANS_PIECE': ['Pièce perdue : une attestation du fournisseur est demandée', 'Petite dépense sans facture, reçue du gérant', 'Autre motif (à écrire)'],
    'ESPECES_AU_DELA_DU_PLAFOND': ['Dépense urgente, accord du gérant écrit', 'Autre motif (à écrire)'],
    'PAIEMENT_PORTEFEUILLE_NEUF': ['Le fournisseur a changé de numéro, confirmé par téléphone', 'Autre motif (à écrire)'],
    'COMPENSATION_SANS_CONVENTION': ['Convention de compensation signée, classée aux archives', 'Autre motif (à écrire)'],
    'CONTREPASSATION_DOUBLE': ['Erreur de manipulation, la seconde est annulée', 'Autre motif (à écrire)'],
}


def lire(chemin):
    return io.open(chemin, encoding='utf-8', newline='').read()


def json_de(H, ident):
    m = re.search(r'<script type="application/json" id="' + ident + r'">(.*?)</script>', H, re.S)
    assert m, 'bloc ' + ident + ' introuvable dans le prototype'
    return json.loads(m.group(1))


def jours_entre(a, b):
    import datetime
    return (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days


def fin_de_mois(m):
    import datetime
    d = datetime.date(ANNEE + (m == 12), (m % 12) + 1, 1) - datetime.timedelta(days=1)
    return d.isoformat()


def equilibre(e):
    d = sum(l['debit'] for l in e['lignes'])
    c = sum(l['credit'] for l in e['lignes'])
    assert d == c and d > 0, 'écriture déséquilibrée %s : %s / %s' % (e['id'], d, c)
    return d


# ─────────────────────────────────────────────────────────────────────────────────────────────
#  Le journal, sous une seule forme (celle que lit aussi l'écran)
# ─────────────────────────────────────────────────────────────────────────────────────────────
def journal_cabinet(E):
    out = []
    for e in E['ecritures']:
        if e['compta'] != 'cabinet':
            continue
        out.append({'id': e['id'], 'date': e['date'], 'journal': e['journal'], 'statut': e['statut'], 'lib': e['libelle'],
                    'tiers': None, 'ref': None, 'sens': None, 'piece': e.get('piece') or None, 'mode': None,
                    'lignes': [{'compte': l['compte'], 'aux': l.get('aux'), 'debit': l['debit'], 'credit': l['credit']} for l in e['lignes']],
                    'origine': e['origine'], 'validePar': e.get('validePar'), 'valideLe': e.get('valideLe'),
                    'lettrage': (e.get('lettrage') or {}).get('avec'), 'contreDe': None, 'num': None})
    return out


def journal_kossi(F, C, CLM):
    """Les achats de FE-149, le versement non identifié de FE-160, les dépenses en espèces de FE-162."""
    out = []
    pieces = {p.get('num'): p for p in F['pieces']}
    achats = [
        ('ACH-000041', 'VALIDEE', '2026-02-27', 'CEET', 'FA-0139', 94400, '6052', 80000, 14400),
        ('ACH-BR-000209', 'BROUILLARD', '2026-03-03', 'SODIGAZ', 'SG-5498', 94400, '6053', 80000, 14400),
        ('ACH-BR-000210', 'BROUILLARD', '2026-03-12', 'CEET', 'FA-0142', 118000, '6052', 100000, 18000),
        ('ACH-BR-000211', 'BROUILLARD', '2026-03-02', 'M. AMEGAN', 'LOY-03', 75000, '622300', 75000, 0),
        ('ACH-BR-000212', 'BROUILLARD', '2026-03-28', 'SODIGAZ', 'SG-5521', 94400, '6053', 80000, 14400),
        # ce que ferait « Inscrire quand même » sur la pièce p5 de FE-149 (FE-149 : DOUBLON_PROBABLE, lot déposé le 15/04)
        ('ACH-BR-000213', 'BROUILLARD', '2026-04-15', 'SODIGAZ', 'SG-5521', 94400, '6053', 80000, 14400),
    ]
    bro = {b['num']: b for b in F['brouillards']}
    for num, st, d, tiers, ref, ttc, cpt, ht, tva in achats:
        if num in bro:                                   # la source reste FE-149 : date, référence, montant
            b = bro[num]
            assert (b['date'], b['ref'], b['debit']) == (d, ref, ttc), 'FE-149 ne dit plus ' + num
        assert ht + tva == ttc
        L = [{'compte': cpt, 'aux': None, 'debit': ht, 'credit': 0}]
        if tva:
            L.append({'compte': '4452', 'aux': None, 'debit': tva, 'credit': 0})
        L.append({'compte': '401', 'aux': tiers, 'debit': 0, 'credit': ttc})
        out.append({'id': num, 'num': num if st == 'VALIDEE' else None, 'date': d, 'journal': 'ACH', 'statut': st, 'lib': tiers + ' — ' + ref,
                    'tiers': tiers, 'ref': ref, 'sens': 'ACHAT', 'piece': ref, 'mode': None, 'lignes': L, 'origine': 'FACTURE_RECUE',
                    'validePar': PAR_DEF if st == 'VALIDEE' else None, 'valideLe': d if st == 'VALIDEE' else None,
                    'lettrage': None, 'contreDe': None})
    assert 'SG-5521' in pieces and any(s['code'] == 'DOUBLON_PROBABLE' for s in pieces['SG-5521']['signaux']), 'FE-149 ne signale plus le doublon SG-5521'
    att = CLM['attente471']['kossi']['8']
    out.append({'id': 'ATT-2026-08-12', 'num': None, 'date': att['date'], 'journal': 'MM', 'statut': 'BROUILLARD', 'lib': att['lib'], 'tiers': None,
                'ref': None, 'sens': None, 'piece': 'Relevé de l’opérateur', 'mode': None,
                'lignes': [{'compte': '552', 'aux': None, 'debit': att['solde'], 'credit': 0}, {'compte': '471', 'aux': None, 'debit': 0, 'credit': att['solde']}],
                'origine': 'RAPPROCHEMENT', 'validePar': None, 'valideLe': None, 'lettrage': None, 'contreDe': None})
    for l in C['caisse']['kossi']['lignes']:
        if l['montant'] < 0 and not l['v585']:
            out.append({'id': l['id'], 'num': None, 'date': l['date'], 'journal': 'CA', 'statut': 'BROUILLARD', 'lib': l['lib'], 'tiers': None, 'ref': None,
                        'sens': None, 'piece': None, 'mode': 'ESPECES', 'montant': -l['montant'],
                        'lignes': [{'compte': '571', 'aux': None, 'debit': 0, 'credit': -l['montant']}], 'origine': 'CAISSE',
                        'validePar': None, 'valideLe': None, 'lettrage': None, 'contreDe': None, 'caisse': True})
    for e in out:
        if not e.get('caisse'):
            equilibre(e)
    return out


# ─────────────────────────────────────────────────────────────────────────────────────────────
#  Les règles (les mêmes que celles du JS de l'écran)
# ─────────────────────────────────────────────────────────────────────────────────────────────
def regle_anomalies(J, portefeuilles, plafond):
    """-> liste de {regle, cle, ids} ; une anomalie liste TOUJOURS les écritures concernées (AC-2)."""
    A = []
    ach = [e for e in J if e['sens'] == 'ACHAT']
    # 1 · même numéro de facture, même fournisseur
    vus = {}
    for e in ach:
        vus.setdefault((e['tiers'], e['ref']), []).append(e['id'])
    for (t, r), ids in sorted(vus.items()):
        if len(ids) > 1:
            A.append({'regle': 'FACTURE_EN_DOUBLE', 'cle': t + '|' + r, 'ids': ids})
    # 2 · même montant, même fournisseur, ≤ 7 jours, numéros différents
    for i, a in enumerate(ach):
        for b in ach[i + 1:]:
            if a['tiers'] == b['tiers'] and a['ref'] != b['ref'] and sum(l['credit'] for l in a['lignes']) == sum(l['credit'] for l in b['lignes']) \
                    and abs(jours_entre(a['date'], b['date'])) <= JOURS_MEME_MONTANT:
                A.append({'regle': 'MEME_MONTANT_7J', 'cle': a['id'] + '|' + b['id'], 'ids': [a['id'], b['id']]})
    # 3 · fournisseur débiteur, 4 · client créditeur : solde des comptes de tiers
    for cpt, regle, signe in (('401', 'FOURNISSEUR_DEBITEUR', 1), ('411', 'CLIENT_CREDITEUR', -1)):
        so, ids = {}, {}
        for e in J:
            for l in e['lignes']:
                if l['compte'] == cpt and l['aux']:
                    so[l['aux']] = so.get(l['aux'], 0) + l['debit'] - l['credit']
                    ids.setdefault(l['aux'], []).append(e['id'])
        for t in sorted(so):
            if (signe == 1 and so[t] > 0) or (signe == -1 and so[t] < 0):
                A.append({'regle': regle, 'cle': t, 'ids': sorted(set(ids[t])), 'montant': abs(so[t])})
    # 5 · compte d'attente ancien de plus de huit jours
    for e in J:
        for l in e['lignes']:
            if l['compte'] == '471' and l['credit'] > l['debit'] and jours_entre(e['date'], AUJ) > JOURS_ATTENTE:
                A.append({'regle': 'ATTENTE_ANCIEN', 'cle': e['id'], 'ids': [e['id']], 'montant': l['credit'] - l['debit']})
    # 6 · écriture sans pièce rattachée (regroupées : une seule anomalie, toutes les écritures)
    sp = [e['id'] for e in J if not e['piece']]
    if sp:
        A.append({'regle': 'SANS_PIECE', 'cle': 'toutes', 'ids': sp})
    # 7 · dépense en espèces au-delà du plafond (sans plafond fixé, la règle attend)
    if plafond is not None:
        ids = [e['id'] for e in J if e['mode'] == 'ESPECES' and e['montant'] > plafond]
        if ids:
            A.append({'regle': 'ESPECES_AU_DELA_DU_PLAFOND', 'cle': 'toutes', 'ids': ids})
    # 8 · paiement à un portefeuille ouvert dans le mois
    for p in portefeuilles:
        for l in p['lignes']:
            if l.get('contre') == '401' and l['montant'] < 0 and l['date'][:7] == p['ouvertLe'][:7]:
                A.append({'regle': 'PAIEMENT_PORTEFEUILLE_NEUF', 'cle': l['id'], 'ids': [l['id']]})
    # 9 · compensation client / fournisseur dans une même écriture
    for e in J:
        cp = {l['compte'] for l in e['lignes']}
        if '411' in cp and '401' in cp:
            A.append({'regle': 'COMPENSATION_SANS_CONVENTION', 'cle': e['id'], 'ids': [e['id']]})
    # 10 · contre-passation d'une écriture déjà contrepassée
    cnt = {}
    for e in J:
        if e.get('contreDe'):
            cnt.setdefault(e['contreDe'], []).append(e['id'])
    for o, ids in sorted(cnt.items()):
        if len(ids) > 1:
            A.append({'regle': 'CONTREPASSATION_DOUBLE', 'cle': o, 'ids': ids})
    return A


# ─────────────────────────────────────────────────────────────────────────────────────────────
#  Le fichier des écritures et la piste
# ─────────────────────────────────────────────────────────────────────────────────────────────
def champ(v):
    s = '' if v is None else str(v)
    return '"' + s.replace('"', '""') + '"' if (';' in s or '"' in s or '\n' in s) else s


def numeroter(J):
    """les numéros des écritures validées : journal + rang dans le journal, dans l'ordre des dates (puis de l'identifiant)"""
    par = {}
    for e in sorted([x for x in J if x['statut'] == 'PASSEE' or x['statut'] == 'VALIDEE'], key=lambda x: (x['date'], x['id'])):
        if e['num']:
            continue
        par[e['journal']] = par.get(e['journal'], 0) + 1
        e['num'] = '%s-%06d' % (e['journal'], par[e['journal']])


def fichier(J, mois_clos):
    fin = fin_de_mois(mois_clos)
    ecr = sorted([e for e in J if e['statut'] in ('PASSEE', 'VALIDEE') and e['date'] <= fin], key=lambda x: (x['num'], x['id']))
    rows, d, c, ids = [';'.join(COLONNES)], 0, 0, []
    for e in ecr:
        assert e['valideLe'] and e['validePar'], 'écriture exportée sans validation : ' + e['id']
        assert int(e['date'][5:7]) <= mois_clos, 'écriture hors des mois clos : ' + e['id']
        ids.append(e['id'])
        equilibre(e)
        for l in e['lignes']:
            assert l['compte'], 'écriture sans compte exportée : ' + e['id']
            lettre = ('L-' + e['lettrage']) if (e['lettrage'] and l['compte'] == '411') else ''
            rows.append(';'.join(champ(x) for x in [e['journal'], e['num'], e['date'], e['piece'] or '', l['compte'], l['aux'] or '', e['lib'],
                                                    l['debit'], l['credit'], lettre, e['valideLe'], e['validePar'], e['origine']]))
            d += l['debit']
            c += l['credit']
    assert d == c, 'le fichier n’est pas équilibré : %s / %s' % (d, c)
    nums = [e['num'] for e in ecr]
    assert nums == sorted(nums), 'le fichier n’est pas dans l’ordre des numéros'
    texte = '\n'.join(rows) + '\n'
    return {'texte': texte, 'lignes': len(rows) - 1, 'ecritures': len(ecr), 'debit': d, 'credit': c, 'ids': ids,
            'sha': hashlib.sha256(texte.encode('utf-8')).hexdigest(), 'jusquau': fin}


ORIGINE = '0' * 64


def maillon(rang, prec, acte, objet, auteur, le):
    return json.dumps([1, rang, prec, acte, objet, auteur, le], ensure_ascii=False, separators=(',', ':'))


def piste_de(J, ouverture):
    """la piste de base : l'ouverture de l'exercice, puis chaque écriture validée, dans l'ordre de sa validation"""
    ent = [('EXERCICE_OUVERT', 'exercice-2026', PAR_DEF, ouverture)]
    for e in sorted([x for x in J if x['statut'] in ('PASSEE', 'VALIDEE')], key=lambda x: (x['valideLe'], x['id'])):
        ent.append(('ECRITURE_VALIDEE', e['id'], e['validePar'], e['valideLe']))
    ch, prec = [], ORIGINE
    for i, (a, o, p, d) in enumerate(ent):
        h = hashlib.sha256(maillon(i + 1, prec, a, o, p, d).encode('utf-8')).hexdigest()
        ch.append({'rang': i + 1, 'acte': a, 'objet': o, 'par': p, 'le': d, 'prec': prec, 'h': h})
        prec = h
    return ch


def construire(chemin):
    H = lire(chemin)
    E = json_de(H, 'ecrData')
    CLM = json_de(H, 'clmData')
    C = json_de(H, 'caiData')
    F = json_de(H, 'facData')
    assert E['clos'] == '2026-07-31'

    J = {'cabinet': journal_cabinet(E), 'kossi': journal_kossi(F, C, CLM)}
    numeroter(J['cabinet'])
    numeroter(J['kossi'])
    pf = {c: [dict(p, lignes=[dict(l, type=None) for l in p['lignes']]) for p in C['portefeuilles'][c]] for c in C['portefeuilles']}

    # ── 1 · les anomalies : chaque règle, une fois, sur le journal de démonstration ──────────────────
    att = {c: regle_anomalies(J[c], pf[c], None) for c in J}
    codes_k = sorted(a['regle'] for a in att['kossi'])
    assert codes_k == ['ATTENTE_ANCIEN', 'FACTURE_EN_DOUBLE', 'SANS_PIECE'], 'anomalies d’Ets Kossi : %s' % codes_k
    assert att['cabinet'] == [], 'le cabinet n’a aucune anomalie au départ : %s' % att['cabinet']
    doublon = [a for a in att['kossi'] if a['regle'] == 'FACTURE_EN_DOUBLE'][0]
    assert doublon['ids'] == ['ACH-BR-000212', 'ACH-BR-000213']
    # cas négatifs : même montant à 25 jours (SG-5498 et SG-5521) ; portefeuille ouvert depuis longtemps ; aucun compte de tiers à l'envers
    a, b = [e for e in J['kossi'] if e['ref'] in ('SG-5498',)][0], [e for e in J['kossi'] if e['id'] == 'ACH-BR-000212'][0]
    assert jours_entre(a['date'], b['date']) == 25 > JOURS_MEME_MONTANT, 'le cas négatif des sept jours n’est plus négatif'
    for p in pf['kossi']:
        assert p['ouvertLe'][:7] != AUJ[:7]
    sp = [a for a in att['kossi'] if a['regle'] == 'SANS_PIECE'][0]
    assert sp['ids'] == ['K-CA-02', 'K-CA-04', 'K-CA-08', 'K-CA-12'], sp['ids']
    montant_sp = sum(e['montant'] for e in J['kossi'] if e['id'] in sp['ids'])
    assert montant_sp == 380000 + 520000 + 420000 + 290000
    # cas positif du plafond : à 400 000, deux dépenses le dépassent (520 000 et 420 000)
    a7 = regle_anomalies(J['kossi'], pf['kossi'], 400000)
    p7 = [x for x in a7 if x['regle'] == 'ESPECES_AU_DELA_DU_PLAFOND'][0]
    assert p7['ids'] == ['K-CA-04', 'K-CA-08'], p7['ids']
    # cas positif du client créditeur : l'avoir de FE-159 sur une facture déjà payée le rend créditeur de 59 000
    bis = [dict(e, lignes=[dict(l) for l in e['lignes']]) for e in J['cabinet']]
    bis.append({'id': 'TEST', 'date': AUJ, 'journal': 'VE', 'statut': 'PROPOSEE', 'lib': 'essai', 'tiers': None, 'ref': None, 'sens': None, 'piece': 'X', 'mode': None,
                'lignes': [{'compte': '411', 'aux': 'Pharmacie du Golfe', 'debit': 0, 'credit': 700000}, {'compte': '706', 'aux': None, 'debit': 700000, 'credit': 0}],
                'origine': 'X', 'validePar': None, 'valideLe': None, 'lettrage': None, 'contreDe': None})
    assert [x['regle'] for x in regle_anomalies(bis, [], None)] == ['CLIENT_CREDITEUR']

    # ── 2 · le fichier des écritures, par comptabilité, jusqu'au dernier mois clos ───────────────────
    export = {c: fichier(J[c], CLOS_JUSQUA_MOIS) for c in J}
    assert export['kossi']['ecritures'] == 1 and export['kossi']['lignes'] == 3
    n_passees = len([e for e in E['ecritures'] if e['compta'] == 'cabinet' and e['statut'] == 'PASSEE' and e['date'] <= E['clos']])
    assert export['cabinet']['ecritures'] == n_passees == 18, (export['cabinet']['ecritures'], n_passees)
    assert export['cabinet']['debit'] == export['cabinet']['credit']

    # ── 3 · la piste d'audit, comme l'écran la chaîne ───────────────────────────────────────────────
    piste = {c: piste_de(J[c], '2026-01-02') for c in J}
    for c in piste:
        prec = ORIGINE
        for m in piste[c]:
            assert m['prec'] == prec and m['h'] == hashlib.sha256(maillon(m['rang'], prec, m['acte'], m['objet'], m['par'], m['le']).encode('utf-8')).hexdigest()
            prec = m['h']

    return {
        'auj': AUJ, 'annee': ANNEE, 'par': PAR_DEF, 'joursAttente': JOURS_ATTENTE, 'joursMemeMontant': JOURS_MEME_MONTANT, 'closJusquaMois': CLOS_JUSQUA_MOIS,
        'comptas': [{'id': 'kossi', 'nom': 'Ets Kossi Distribution', 'court': 'Ets Kossi Distribution'},
                    {'id': 'cabinet', 'nom': 'Cabinet Diallo & Associés', 'court': 'Notre propre comptabilité'}],
        'personnes': {'kossi': ['Awa Diallo', 'Kofi Santos'], 'cabinet': ['Awa Diallo', 'Kofi Santos']},
        'regles': REGLES, 'motifs': MOTIFS, 'colonnes': COLONNES,
        'plan': {'401': 'Fournisseurs', '4452': 'État, TVA récupérable sur achats', '6052': 'Fournitures non stockables (eau, énergie)',
                 '6053': 'Fournitures non stockables (gaz)', '622300': 'Loyer boutique Bè', '571': 'Caisse siège social',
                 '552': 'Monnaie électronique (mobile money)', '471': 'Débiteurs et créditeurs divers', '411': 'Clients', '443': 'État, TVA facturée',
                 '706': 'Services vendus', '521': 'Banques locales'},
        'achats': [e for e in J['kossi'] if e['id'].startswith('ACH-')],
        'versement': [e for e in J['kossi'] if e['id'].startswith('ATT-')],
        'attendu': {
            'anomalies': {c: [{'regle': a['regle'], 'ids': a['ids']} for a in att[c]] for c in att},
            'sansPiece': {'ids': sp['ids'], 'montant': montant_sp},
            'export': {c: {k: v for k, v in export[c].items() if k != 'texte'} for c in export},
            'pisteN': {c: len(piste[c]) for c in piste},
            'pisteTete': {c: {'rang': piste[c][-1]['rang'], 'h': piste[c][-1]['h']} for c in piste},
            'plafondEssai': {'montant': 400000, 'ids': p7['ids']},
        },
    }


if __name__ == '__main__':
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    sys.stdout.buffer.write(json.dumps(construire(chemin), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))
