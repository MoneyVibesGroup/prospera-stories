#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-169 : importer des écritures depuis un fichier (données de #imeData du prototype).

Le script LIT, dans le prototype :
  - #planDossierData (generer-plan-dossier.py) : le plan UNIQUE d'Ets Kossi et celui du cabinet (jamais recopiés ici) ; les comptes de l'exemple que
    les gestes ajoutent (625, 632, 658 ; 604, 622, 625, 631 pour le cabinet) doivent en être ABSENTS au départ ;
  - #anoData (FE-163) : les colonnes du fichier des écritures, les mois clos (janvier à juillet), les écritures de ses achats (pour vérifier que
    le fichier d'exemple n'en reprend aucune) ;
  - #ecrData (FE-159) : les écritures du cabinet (idem) ;
  - le générateur de FE-148 (generer-plan-sage-fe148.py) : le référentiel des comptes SYSCOHADA que Prospera propose, d'où viennent
    les libellés des comptes qu'on « crée » à l'import (aucun numéro de compte n'est inventé).
Il FABRIQUE deux fichiers d'exemple au format documenté de l'import (un par comptabilité) : celui d'Ets Kossi sort « d'un autre
logiciel » (Sage), au format JJ/MM/AAAA, fins de ligne Windows, avec les cas que l'écran doit dire en phrases : des pièces en mois
clos, des comptes absents du plan qu'on peut créer (625, 632), un compte que le référentiel ne connaît pas (658), une pièce non
équilibrée, une ligne sans compte, une date qui n'existe pas, un montant à centimes. Il FABRIQUE aussi le modèle à télécharger.
Il REFAIT le calcul de l'écran (lecture, regroupement par pièce, contrôle d'équilibre, comptes, mois clos) et s'arrête si :
  - une pièce du fichier d'exemple n'est pas dans la catégorie voulue, ou un compteur n'est pas la somme de ses parties ;
  - un compte du fichier est dans le plan ET dans la liste des absents, ou un compte « à créer » n'est pas au référentiel ;
  - un compte du plan d'exemple n'a pas de libellé, ou un compte du référentiel n'est pas celui de FE-148 ;
  - une pièce d'exemple reprend une pièce déjà au journal de la comptabilité (doublon avec les voisins) ;
  - le fichier n'est pas relu à l'identique par l'analyse (nombre de pièces, de lignes, totaux, dates extrêmes).
Aucun fichier de contribuable n'est lu ; les tiers (CEET, SODIGAZ, M. AMEGAN) sont ceux d'Ets Kossi ailleurs dans le prototype, les montants
sont factices.

Usage : python -I generer-import-fe169.py [chemin du prototype]  -> JSON sur la sortie standard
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
JOURNAUX = {'ACH': 'Journal des achats', 'VE': 'Journal des ventes', 'BQ': 'Journal de banque', 'MM': 'Journal du mobile money',
            'CA': 'Journal de caisse', 'OD': 'Journal des opérations diverses'}
MODELE_ENTETE = 'journal;date;piece;compte;auxiliaire;libelle;debit;credit'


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


# ───────────── Les pièces d'exemple : (journal, jj/mm/aaaa, pièce, libellé, [(compte, débit, crédit, auxiliaire)]) ─────────────
KOSSI = [
    ('ACH', '26/06/2026', 'FA-0188', 'CEET — facture de juin', [('6052', 80000, 0, ''), ('4452', 14400, 0, ''), ('401', 0, 94400, 'CEET')]),
    ('ACH', '03/07/2026', 'LOY-07', 'Loyer boutique, juillet', [('622300', 75000, 0, ''), ('401', 0, 75000, 'M. AMEGAN')]),
    ('ACH', '04/08/2026', 'LOY-08', 'Loyer boutique, août', [('622300', 75000, 0, ''), ('401', 0, 75000, 'M. AMEGAN')]),
    ('ACH', '11/08/2026', 'FA-0201', 'CEET — facture d’août', [('6052', 92000, 0, ''), ('4452', 16560, 0, ''), ('401', 0, 108560, 'CEET')]),
    ('ACH', '19/08/2026', 'SG-5603', 'SODIGAZ — gaz d’août', [('6053', 80000, 0, ''), ('4452', 14400, 0, ''), ('401', 0, 94400, 'SODIGAZ')]),
    ('BQ', '22/08/2026', 'ASS-Q3', 'Prime d’assurance, 3e trimestre', [('625', 135000, 0, ''), ('521', 0, 135000, '')]),
    ('BQ', '25/08/2026', 'VIR-0825', 'Paiement CEET FA-0201', [('401', 108560, 0, 'CEET'), ('521', 0, 108560, '')]),
    ('BQ', '31/08/2026', 'FRAIS-08', 'Frais bancaires, août', [('631', 6500, 0, ''), ('521', 0, 6500, '')]),
    ('ACH', '02/09/2026', 'LOY-09', 'Loyer boutique, septembre', [('622300', 75000, 0, ''), ('401', 0, 75000, 'M. AMEGAN')]),
    ('ACH', '10/09/2026', 'FA-0224', 'CEET — facture de septembre', [('6052', 85000, 0, ''), ('4452', 15300, 0, ''), ('401', 0, 100300, 'CEET')]),
    ('ACH', '16/09/2026', 'SG-5640', 'SODIGAZ — gaz de septembre', [('6053', 80000, 0, ''), ('4452', 14400, 0, ''), ('401', 0, 94400, 'SODIGAZ')]),
    ('BQ', '20/09/2026', 'VIR-0920', 'Paiement SODIGAZ SG-5603', [('401', 94400, 0, 'SODIGAZ'), ('521', 0, 94400, '')]),
    ('ACH', '23/09/2026', 'FA-0231', 'Transport de marchandises', [('6015', 100000, 0, ''), ('4452', 18000, 0, ''), ('401', 0, 100000, 'Transports Agbodjan')]),
    ('BQ', '28/09/2026', 'ASS-VEH', 'Assurance du véhicule de livraison', [('625', 48000, 0, ''), ('521', 0, 48000, '')]),
    ('BQ', '30/09/2026', 'FRAIS-09', 'Frais bancaires, septembre', [('631', 6500, 0, ''), ('521', 0, 6500, '')]),
    ('BQ', '31/09/2026', 'VIR-0931', 'Paiement du fournisseur de septembre', [('401', 50000, 0, 'CEET'), ('521', 0, 50000, '')]),
    ('ACH', '02/10/2026', 'LOY-10', 'Loyer boutique, octobre', [('622300', 75000, 0, ''), ('401', 0, 75000, 'M. AMEGAN')]),
    ('ACH', '09/10/2026', 'FA-0247', 'CEET — facture d’octobre', [('6052', 90000, 0, ''), ('4452', 16200, 0, ''), ('401', 0, 106200, 'CEET')]),
    ('CA', '12/10/2026', 'CAI-1012', 'Timbres et enveloppes', [('', 5000, 0, ''), ('571', 0, 5000, '')]),
    ('BQ', '15/10/2026', 'VIR-1015', 'Paiement CEET FA-0224', [('401', 100300, 0, 'CEET'), ('521', 0, 100300, '')]),
    ('CA', '17/10/2026', 'CAI-1017', 'Sacs d’emballage', [('601', 25000, 0, ''), ('571', 0, 25000, '')]),
    ('ACH', '20/10/2026', 'SG-5671', 'SODIGAZ — gaz d’octobre', [('6053', 80000, 0, ''), ('4452', 14400, 0, ''), ('401', 0, 94400, 'SODIGAZ')]),
    ('CA', '22/10/2026', 'CAI-1022', 'Cotisation de l’association des commerçants', [('658', 15000, 0, ''), ('571', 0, 15000, '')]),
    ('BQ', '24/10/2026', 'ASS-INC', 'Assurance incendie du dépôt', [('625', 72000, 0, ''), ('521', 0, 72000, '')]),
    ('BQ', '28/10/2026', 'HON-ANC', 'Honoraires de l’ancien comptable', [('632', 150000, 0, ''), ('521', 0, 150000, '')]),
    ('BQ', '29/10/2026', 'AGIOS-10', 'Agios du trimestre', [('631', '12500,5', 0, ''), ('521', 0, '12500,5', '')]),
    ('BQ', '30/10/2026', 'VIR-1030', 'Paiement SODIGAZ SG-5640', [('401', 94400, 0, 'SODIGAZ'), ('521', 0, 94400, '')]),
]
# FA-0231 : la TVA récupérable a été oubliée côté crédit → l'écart de 18 000 FCFA est voulu (pièce non équilibrée)
CABINET = [
    ('BQ', '05/09/2026', 'FRAIS-09', 'Frais bancaires, septembre', [('631', 4500, 0, ''), ('521', 0, 4500, '')]),
    ('BQ', '12/09/2026', 'LOY-CAB-09', 'Loyer du cabinet, septembre', [('622', 250000, 0, ''), ('521', 0, 250000, '')]),
    ('CA', '14/10/2026', 'CAI-1014', 'Café et fournitures du bureau', [('604', 18000, 0, ''), ('571', 0, 18000, '')]),
    ('BQ', '12/10/2026', 'LOY-CAB-10', 'Loyer du cabinet, octobre', [('622', 250000, 0, ''), ('521', 0, 250000, '')]),
    ('BQ', '20/10/2026', 'ASS-CAB', 'Prime d’assurance du cabinet', [('625', 96000, 0, ''), ('521', 0, 96000, '')]),
    ('BQ', '30/10/2026', 'FRAIS-10', 'Frais bancaires, octobre', [('631', 4500, 0, ''), ('521', 0, 4500, '')]),
]
MODELE = [('BQ', '15/10/2026', 'VIR-0001', 'Frais bancaires d’octobre', [('631', 6500, 0, ''), ('521', 0, 6500, '')])]


def champ(v):
    s = str(v)
    return '"' + s.replace('"', '""') + '"' if re.search(r'[;"\n]', s) else s


def fabriquer(pieces, eol='\r\n'):
    rows = [MODELE_ENTETE]
    for j, d, p, lib, lignes in pieces:
        for cpt, db, cr, aux in lignes:
            rows.append(';'.join(champ(x) for x in [j, d, p, cpt, aux, lib, db, cr]))
    return eol.join(rows) + eol


# ───────────── Le calcul de l'écran, refait ici ─────────────
def iso(d):
    m = re.fullmatch(r'(\d{2})/(\d{2})/(\d{4})', d)
    if m:
        a, mo, j = int(m.group(3)), int(m.group(2)), int(m.group(1))
    else:
        m = re.fullmatch(r'(\d{4})-(\d{2})-(\d{2})', d)
        if not m:
            return None
        a, mo, j = int(m.group(1)), int(m.group(2)), int(m.group(3))
    import calendar
    if not (1 <= mo <= 12 and 1 <= j <= calendar.monthrange(a, mo)[1]):
        return None
    return '%04d-%02d-%02d' % (a, mo, j)


def montant(s):
    """(valeur, refus) : entier de FCFA ; centimes, négatif ou illisible refusés."""
    t = str(s).replace(' ', '').replace(' ', '')
    if t == '':
        return 0, None
    if re.fullmatch(r'\d+', t):
        return int(t), None
    m = re.fullmatch(r'(\d+)[.,](\d+)', t)
    if m and set(m.group(2)) == {'0'}:
        return int(m.group(1)), None
    if m:
        return None, 'centimes'
    if t.startswith('-'):
        return None, 'negatif'
    return None, 'illisible'


def analyser(texte, plan, ref, clos, annee=ANNEE):
    lignes = [l for l in texte.replace('\r\n', '\n').split('\n') if l.strip() != '']
    ent = lignes[0].split(';')
    assert ent == MODELE_ENTETE.split(';'), 'en-tête inattendu'
    groupes, ordre = {}, []
    for k, l in enumerate(lignes[1:]):
        cols = []
        cur, q, i = '', False, 0
        while i < len(l):
            ch = l[i]
            if q:
                if ch == '"' and i + 1 < len(l) and l[i + 1] == '"':
                    cur += '"'
                    i += 1
                elif ch == '"':
                    q = False
                else:
                    cur += ch
            elif ch == '"':
                q = True
            elif ch == ';':
                cols.append(cur)
                cur = ''
            else:
                cur += ch
            i += 1
        cols.append(cur)
        r = dict(zip(ent, cols))
        cle = r['journal'] + '|' + r['date'] + '|' + r['piece']
        if cle not in groupes:
            groupes[cle] = {'journal': r['journal'], 'date': r['date'], 'piece': r['piece'], 'lib': r['libelle'], 'lignes': [], 'prob': set()}
            ordre.append(cle)
        g = groupes[cle]
        db, e1 = montant(r['debit'])
        cr, e2 = montant(r['credit'])
        g['lignes'].append({'n': k + 2, 'compte': r['compte'], 'debit': db, 'credit': cr})
        if e1 or e2:
            g['prob'].add('montant')
        elif db and cr:
            g['prob'].add('montant')
        elif not db and not cr:
            g['prob'].add('montant')
        if r['compte'].strip() == '':
            g['prob'].add('sans_compte')
    res = {'ecritures': [], 'comptes_absents': {}, 'lignes': len(lignes) - 1}
    dates = []
    for cle in ordre:
        g = groupes[cle]
        d = iso(g['date'])
        g['iso'] = d
        if d is None:
            g['prob'].add('date')
        else:
            dates.append(d)
            if int(d[:4]) != annee:
                g['prob'].add('exercice')
            elif int(d[5:7]) <= clos:
                g['prob'].add('clos')
        if g['journal'] not in JOURNAUX:
            g['prob'].add('journal')
        deb = sum(l['debit'] or 0 for l in g['lignes'])
        cre = sum(l['credit'] or 0 for l in g['lignes'])
        g['debit'], g['credit'] = deb, cre
        if 'montant' not in g['prob'] and deb != cre:
            g['prob'].add('equilibre')
        for l in g['lignes']:
            c = l['compte'].strip()
            if c and c not in plan:
                ab = res['comptes_absents'].setdefault(c, {'lignes': 0, 'ecritures': set(), 'creable': c[:3] in ref})
                ab['lignes'] += 1
                ab['ecritures'].add(cle)
                g['prob'].add('compte_creable' if c[:3] in ref else 'compte_inconnu')
        res['ecritures'].append(g)
    res['du'], res['au'] = min(dates), max(dates)
    return res


def resume(res):
    E = res['ecritures']
    cat = {}
    for g in E:
        for p in g['prob']:
            cat[p] = cat.get(p, 0) + 1
    return {
        'ecritures': len(E), 'lignes': res['lignes'], 'du': res['du'], 'au': res['au'],
        'equilibrees': sum(1 for g in E if g['debit'] == g['credit'] and 'montant' not in g['prob']),
        'debit': sum(g['debit'] for g in E), 'credit': sum(g['credit'] for g in E),
        'sansProbleme': sum(1 for g in E if not g['prob']),
        'categories': dict(sorted(cat.items())),
        'comptesAbsents': [{'compte': c, 'lignes': a['lignes'], 'ecritures': len(a['ecritures']), 'creable': a['creable']}
                           for c, a in sorted(res['comptes_absents'].items())],
        'prets': sum(1 for g in E if not g['prob'] or g['prob'] <= {'compte_creable'}),
    }


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    H = lire(chemin)
    ANO = json_de(H, 'anoData')
    ECR = json_de(H, 'ecrData')
    REF = referentiel()
    clos = ANO['closJusquaMois']
    assert clos == 7 and ANO['annee'] == ANNEE and ANO['auj'] == AUJ, 'FE-163 a changé de calendrier'

    plan = json_de(H, 'planDossierData')['plan']    # le plan UNIQUE de chaque comptabilité : lu, jamais recopié
    for c in plan['kossi']:
        assert plan['kossi'][c], 'compte sans libellé : ' + c
    # les comptes que FE-163 range dans le journal d'Ets Kossi sont tous au plan d'Ets Kossi
    for e in ANO['achats'] + ANO['versement']:
        for l in e['lignes']:
            assert l['compte'] in plan['kossi'], 'FE-163 utilise un compte absent du plan d’Ets Kossi : ' + l['compte']

    fichiers = {
        'kossi': {'nom': 'ancien-logiciel-kossi-2026-06-a-10.csv', 'texte': fabriquer(KOSSI, '\r\n'),
                  'lib': 'Écritures d’Ets Kossi Distribution tenues jusqu’ici dans l’ancien logiciel (Sage), de fin juin à fin octobre'},
        'cabinet': {'nom': 'cabinet-2026-09-a-10.csv', 'texte': fabriquer(CABINET, '\n'),
                    'lib': 'Charges du cabinet de septembre et d’octobre, tenues dans un tableur'},
    }
    modele = {'nom': 'modele-import-ecritures.csv', 'texte': fabriquer(MODELE, '\r\n')}

    # aucune pièce d'exemple ne reprend une pièce déjà au journal de la comptabilité
    deja = {'kossi': set(), 'cabinet': set()}
    for e in ANO['achats'] + ANO['versement']:
        deja['kossi'].add((e['journal'], e.get('piece'), e['date'], max(sum(l['debit'] for l in e['lignes']), sum(l['credit'] for l in e['lignes']))))
    for e in ECR['ecritures']:
        if e['compta'] == 'cabinet':
            deja['cabinet'].add((e['journal'], e.get('piece'), e['date'], max(sum(l['debit'] for l in e['lignes']), sum(l['credit'] for l in e['lignes']))))

    attendu = {}
    for c, P in (('kossi', KOSSI), ('cabinet', CABINET)):
        res = analyser(fichiers[c]['texte'], plan[c], REF, clos)
        for g in res['ecritures']:
            k = (g['journal'], g['piece'], g['iso'], max(g['debit'], g['credit']))
            assert k not in deja[c], 'une pièce d’exemple est déjà au journal : ' + str(k)
        r = resume(res)
        assert r['ecritures'] == len(P) and r['lignes'] == sum(len(p[4]) for p in P), 'le fichier n’est pas relu à l’identique'
        assert r['sansProbleme'] + sum(1 for g in res['ecritures'] if g['prob']) == r['ecritures']
        for a in r['comptesAbsents']:
            assert a['compte'] not in plan[c], 'compte absent… et présent : ' + a['compte']
            if a['creable']:
                assert a['compte'][:3] in REF, 'compte à créer absent du référentiel : ' + a['compte']
        r['sha'] = hashlib.sha256(fichiers[c]['texte'].encode('utf-8')).hexdigest()
        r['octets'] = len(fichiers[c]['texte'].encode('utf-8'))
        r['pieces'] = {g['piece']: sorted(g['prob']) for g in res['ecritures']}
        attendu[c] = r

    k = attendu['kossi']
    # la photographie voulue : 27 pièces ; 16 sans problème ; 4 pièces à comptes créables (625 ×3, 632) ; 1 compte inconnu ; 2 en mois clos ;
    # 1 non équilibrée ; 1 ligne sans compte ; 1 date inexistante ; 1 montant à centimes
    want = {'clos': 2, 'compte_creable': 4, 'compte_inconnu': 1, 'equilibre': 1, 'sans_compte': 1, 'date': 1, 'montant': 1}
    assert k['categories'] == want, 'catégories d’Ets Kossi : ' + str(k['categories'])
    assert k['ecritures'] == 27 and k['sansProbleme'] == 16, (k['ecritures'], k['sansProbleme'])
    assert k['prets'] == k['sansProbleme'] + 4, 'prêtes après création des comptes'
    assert [(a['compte'], a['creable']) for a in k['comptesAbsents']] == [('625', True), ('632', True), ('658', False)], k['comptesAbsents']
    assert [(a['compte'], a['lignes'], a['ecritures']) for a in k['comptesAbsents']] == [('625', 3, 3), ('632', 1, 1), ('658', 1, 1)]
    assert k['du'] == '2026-06-26' and k['au'] == '2026-10-30', (k['du'], k['au'])
    c_ = attendu['cabinet']
    assert c_['categories'] == {'compte_creable': 6}, c_['categories']
    assert [a['compte'] for a in c_['comptesAbsents']] == ['604', '622', '625', '631']
    assert c_['sansProbleme'] == 0 and c_['prets'] == 6

    out = {
        'auj': AUJ, 'annee': ANNEE, 'par': PAR_DEF, 'closJusquaMois': clos, 'colonnes': ANO['colonnes'],
        'comptas': ANO['comptas'], 'ref': REF, 'journaux': JOURNAUX,
        'exemples': fichiers, 'modele': modele, 'entete': MODELE_ENTETE.split(';'), 'attendu': attendu,
    }
    sys.stdout.write(json.dumps(out, ensure_ascii=False, separators=(',', ':')))


if __name__ == '__main__':
    main()
