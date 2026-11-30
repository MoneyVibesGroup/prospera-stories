#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-171 : les actions en masse dans le brouillard (données de #broData du prototype).

Le brouillard n'a PAS de liste commune dans le prototype : les écritures y arrivent de quatre écrans qui gardent chacun leurs
écritures (FE-149 factures déposées, FE-159 écritures proposées par les flux, FE-160 régularisations, FE-169 import). L'écran
« Brouillard » les LIT EN DIRECT (une seule source par fait) ; ce script ne fabrique donc aucune écriture. Il fabrique seulement
ce que les sources ne portent pas :
  - le plan de chaque comptabilité (union des plans que les écrans voisins montrent pour elle), pour refuser un compte absent ;
  - les lignes des quatre brouillards de factures d'Ets Kossi (FE-149 ne garde que leurs totaux) : HT, TVA récupérable, tiers.
Il s'ARRÊTE si : un libellé de compte manque ; un compte d'une écriture proposée, d'une régularisation ou d'une facture n'est pas au
plan de sa comptabilité ; les lignes d'une facture ne retrouvent pas son total (débit = crédit = total de FE-149) ; un mois clos de
FE-160 n'est pas celui de FE-159 ; le plan d'une comptabilité n'a pas de compte de charge ou de produit à proposer.
Aucun fichier de contribuable lu ; montants et tiers sont ceux des écrans voisins (CEET, SODIGAZ, M. AMEGAN : factices).

Usage : python -I generer-brouillard-fe171.py [chemin du prototype]  -> JSON sur la sortie standard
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


def referentiel():
    src = lire(os.path.join(ICI, 'generer-plan-sage-fe148.py'))
    bloc = src[src.index('REFS = ['):src.index('refs = [')]
    out = {}
    for n, l in re.findall(r'\("(\d{3})","([^"]+)"\)', bloc):
        out[n] = l
    assert len(out) > 50, 'le référentiel de FE-148 n’est plus lisible'
    return out


# lignes des brouillards de factures d'Ets Kossi : (référence, tiers, compte de charge, HT, TVA récupérable, compte de tiers)
FACT = [
    ('SG-5498', 'SODIGAZ', '6053', 80000, 14400, '401'),
    ('FA-0142', 'CEET', '6052', 100000, 18000, '401'),
    ('LOY-03', 'M. AMEGAN', '622300', 75000, 0, '401'),
    ('SG-5521', 'SODIGAZ', '6053', 80000, 14400, '401'),
]


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    H = lire(chemin)
    ECR, CLM, FAC, IME = json_de(H, 'ecrData'), json_de(H, 'clmData'), json_de(H, 'facData'), json_de(H, 'imeData')
    assert CLM['clos'] == ECR['clos'], 'les mois clos de FE-160 ne sont pas ceux de FE-159'
    # le plan de chaque comptabilité : ce que les écrans voisins en montrent
    plan = {'kossi': dict(IME['plan']['kossi']), 'cabinet': dict(IME['plan']['cabinet'])}
    for n, l in CLM['plan'].items():
        plan['kossi'].setdefault(n, l)
    for e in ECR['ecritures']:
        for l in e['lignes']:
            if l['compte'] and l['compte'] not in plan[e['compta']]:
                assert l['compte'] in ECR['plan'], 'compte ' + l['compte'] + ' sans libellé (FE-159)'
                plan[e['compta']][l['compte']] = ECR['plan'][l['compte']]
    for r in CLM['regul']['kossi'] + CLM['regul']['cabinet']:
        for l in r['lignes'] + r['contre']['lignes']:
            assert l['compte'] in plan[r['compta']], 'régularisation ' + r['id'] + ' : compte ' + l['compte'] + ' hors plan'
    # les comptes que FE-149 propose pour les factures d'achat sont au plan du dossier (libellé de FE-149, sinon celui du référentiel de FE-148)
    REF = referentiel()
    for c in FAC['comptes']:
        if c.get('actif') is False:
            continue
        lib = c['l'] or REF.get(c['n'][:3])
        assert lib, 'compte ' + c['n'] + ' de FE-149 sans libellé'
        plan['kossi'].setdefault(c['n'], lib)
    tva = FAC['tva']['compte']
    assert tva in plan['kossi'], 'le compte de TVA récupérable n\'est pas au plan d\'Ets Kossi'
    br = {b['ref']: b for b in FAC['brouillards']}
    lignes = {}
    for ref, tiers, ch, ht, tv, cpt in FACT:
        b = br[ref]
        ttc = ht + tv
        assert b['debit'] == b['credit'] == ttc, ref + ' : ' + str(ttc) + ' ne retrouve pas le total de FE-149 (' + str(b['debit']) + ')'
        for c in (ch, cpt):
            assert c in plan['kossi'], ref + ' : compte ' + c + ' hors plan d\'Ets Kossi'
        L = [{'compte': ch, 'lib': 'Charge', 'debit': ht, 'credit': 0}]
        if tv:
            L.append({'compte': tva, 'lib': 'TVA récupérable', 'debit': tv, 'credit': 0})
        L.append({'compte': cpt, 'lib': tiers, 'debit': 0, 'credit': ttc})
        lignes[ref] = L
    for c in plan:
        for n, l in plan[c].items():
            assert l, 'compte sans libellé : ' + c + ' ' + n
        assert any(n[0] in '67' for n in plan[c]), c + ' : aucun compte de charge ou de produit'
    out = {
        'auj': ECR['auj'], 'annee': CLM['annee'], 'tva': tva,
        'comptas': [{'id': 'kossi', 'nom': 'Ets Kossi Distribution', 'court': 'Ets Kossi Distribution'},
                    {'id': 'cabinet', 'nom': 'Cabinet Diallo & Associés', 'court': 'Notre propre comptabilité'}],
        'plan': plan, 'facLignes': lignes,
        'attendu': {'plan': {c: len(plan[c]) for c in plan}, 'facturesKossi': len(FACT)},
    }
    sys.stdout.buffer.write(json.dumps(out, ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


if __name__ == '__main__':
    main()
