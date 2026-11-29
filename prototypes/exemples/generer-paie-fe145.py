#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-145 : les données de l'écran « Paie du mois » (Cabinet Diallo & Associés, clients de démonstration).

Produit le JSON de #paieData du prototype. Aucun taux n'est écrit ici : tout vient de
`referentiel-social-extrait-fe145.json`, extrait du paquet fiscal Togo 2026 de `prospera-fiscal-service` (origin/dev), avec sa
provenance et l'empreinte du fichier d'origine (mode `--extraire`). Ce qui n'a AUCUNE source dans le dépôt reste « à compléter »
(majoration des heures supplémentaires, durée légale du travail) : le calcul qui en dépend est refusé, jamais approché.

Le calcul suit `calcul-social.ts` (STORY-348) : cotisations par branche arrondies au franc le plus proche (demi vers le haut)
sur l'assiette portée au SMIG si elle est plus basse, AMU sur le brut ; retenue d'impôt du mois = impôt de l'année sur le
brut x 12 (déductions de l'Art. 26, forfait, charges de famille, arrondis de l'Art. 74), divisé par 12, franc inférieur (D-348-7).
Une seconde implémentation, en fractions exactes (module `fractions`), recalcule chaque retenue : le script s'arrête au premier écart.

Le script s'arrête si une identité ne tient pas :
  - brut = base du mois - absence + primes + rappels + avantages ; net = brut - retenues salariales - impôt - avances - retenues ;
  - coût employeur = brut + charges patronales ; somme des bulletins = livre de paie, par colonne ;
  - numéros BUL-AAAA-MM-<code client>-NNNN consécutifs sans trou, par client et par période ;
  - cas de référence : un salarié au SMIG (net 47 775, coût 64 313), un cadre (retenue du mois 24 108) ;
  - un cadre avec heures supplémentaires : REFUSÉ, avec les deux éléments manquants nommés (aucune source dans le dépôt) ;
  - le corps envoyé à la fiscalité ne porte ni nom, ni matricule, ni numéro CNSS, ni téléphone, ni contrat ;
  - les taux du référentiel sont ceux du paquet (test qui compare : AP-53 AC-4).
Aucune donnée de contribuable réelle : salariés, numéros CNSS et téléphones sont fictifs.

Usage : python generer-paie-fe145.py                        -> JSON sur la sortie standard
        python generer-paie-fe145.py --extraire paquet.json -> écrit referentiel-social-extrait-fe145.json
"""
import hashlib
import io
import json
import os
import sys
from fractions import Fraction

ICI = os.path.dirname(os.path.abspath(__file__))
EXTRAIT = os.path.join(ICI, 'referentiel-social-extrait-fe145.json')
AUJ = '2026-11-29'


# ───────────────────────── extraction du paquet fiscal (source de tout taux) ─────────────────────────
def extraire(chemin):
    octets = open(chemin, 'rb').read()
    d = json.loads(octets.decode('utf-8'))
    ts = d['irpp']['traitementsSalaires']
    out = {
        'provenance': {
            'depot': 'prospera-fiscal-service', 'branche': 'origin/dev', 'commit': '31dd81f',
            'fichier': 'test/fixtures/paquet-fiscal/paquet-fiscal-togo-2026.json',
            'sha256': hashlib.sha256(octets).hexdigest(), 'extraitLe': AUJ,
        },
        'statut': d['_meta']['statut'],
        'cnss': d['cnss'],
        'irpp': {
            'source': d['irpp']['source'], 'tranches': d['irpp']['tranches'],
            'arrondiAssiette': d['irpp']['arrondiAssiette'], 'arrondiProduit': d['irpp']['arrondiProduit'],
            'traitementsSalaires': {k: ts[k] for k in ('source', 'deductionsDuBrut', 'deductionForfaitaire', 'chargesDeFamille', 'arrondiBase', 'ordreDeCalcul')},
            'retenueALaSource': {k: d['irpp']['retenueALaSource'][k] for k in ('article', 'millesime', 'source', 'reversement')},
        },
    }
    b = json.dumps(out, ensure_ascii=False, indent=1).encode('utf-8')
    f = open(EXTRAIT, 'wb')
    f.write(b + b'\n')
    f.close()
    sys.stderr.write('extrait : %s (%d octets)\n' % (EXTRAIT, len(b)))


def pm(x):
    """un taux du paquet (0.175) -> millièmes entiers (175), exactement ; échoue s'il n'est pas un nombre entier de millièmes"""
    v = Fraction(str(x)) * 1000
    assert v.denominator == 1, 'taux non exprimable en millièmes : %s' % x
    return int(v)


def charger():
    return json.load(io.open(EXTRAIT, encoding='utf-8'))


def fr(n):
    return format(n, ',').replace(',', ' ')


# ───────────────────────── le référentiel social (affichage + calcul) ─────────────────────────
def construire_ref(P):
    c = P['cnss']
    br = c['branches']['salarie']
    ts = P['irpp']['traitementsSalaires']
    smig = c['assiette']['smig']
    assert c['assiette']['plafond'] is None and c['assiette']['deplafonnee'] is True
    calc = {
        'smig': smig['mensuel'],
        'plafond': None,
        'branches': [
            {'code': k, 'emp': pm(br[k]['employeur']), 'sal': pm(br[k]['salarie'])}
            for k in ('prestationsFamilialesMaternite', 'risquesProfessionnels', 'pensions')
        ],
        'amu': {'emp': pm(c['amu']['tauxEmployeur']), 'sal': pm(c['amu']['tauxSalarie'])},
        'retraiteLimite': pm(ts['deductionsDuBrut'][0]['limite']['tauxDuBrut']),
        'forfait': {'taux': pm(ts['deductionForfaitaire']['taux']), 'max': ts['deductionForfaitaire']['fractionAnnuelleMax']},
        'famille': {'montant': ts['chargesDeFamille']['montantParPersonneParMois'], 'max': ts['chargesDeFamille']['personnesMax']},
        'bareme': [{'de': t['de'], 'a': t['a'], 'taux': pm(t['taux'])} for t in P['irpp']['tranches']],
        'jourLimite': c['collecte']['jourLimite'],
    }
    # test qui compare (AP-53 AC-4) : le paquet porte les mêmes totaux que la somme des branches, et le même barème
    assert sum(b['emp'] for b in calc['branches']) + 0 == pm(c['tauxEmployeur'])
    assert sum(b['sal'] for b in calc['branches']) == pm(c['tauxSalarie'])
    assert len(calc['bareme']) == 8 and calc['bareme'][0]['taux'] == 0 and calc['bareme'][-1]['taux'] == 350
    for i in range(1, 8):
        assert calc['bareme'][i]['de'] == calc['bareme'][i - 1]['a'] + 1, 'barème : tranches non contiguës'
    s_cnss = 'décret n° 2012-038/PR (taux et ventilation par branche)'
    d_cnss = 'taux communiqués le 19/07/2026, textes le 24/11/2026 ; à relire sur les textes'
    art74 = 'CGI Art. 74 (CGI OTR 2025, loi de finances 2023)'
    d_cgi = 'relu dans le texte le 24/11/2026'

    def pc(x):
        return ('%g' % (x * 100)).replace('.', ',')

    items = [
        {'code': 'cnss-pf', 'nom': 'le taux des prestations familiales et de maternité', 'genre': 'm', 'lib': 'CNSS — prestations familiales et maternité',
         'valeur': '%s %% employeur · %s %% salarié' % (pc(br['prestationsFamilialesMaternite']['employeur']), pc(br['prestationsFamilialesMaternite']['salarie'])),
         'source': s_cnss, 'date': d_cnss, 'etat': 'PUBLIE'},
        {'code': 'cnss-rp', 'nom': 'le taux des risques professionnels', 'genre': 'm', 'lib': 'CNSS — risques professionnels',
         'valeur': '%s %% employeur · %s %% salarié' % (pc(br['risquesProfessionnels']['employeur']), pc(br['risquesProfessionnels']['salarie'])),
         'source': s_cnss, 'date': d_cnss, 'etat': 'PUBLIE'},
        {'code': 'cnss-pensions', 'nom': 'le taux des pensions (retraite)', 'genre': 'm', 'lib': 'CNSS — pensions (retraite)',
         'valeur': '%s %% employeur · %s %% salarié' % (pc(br['pensions']['employeur']), pc(br['pensions']['salarie'])),
         'source': s_cnss, 'date': d_cnss, 'etat': 'PUBLIE'},
        {'code': 'plafond', 'nom': 'le plafond des cotisations', 'genre': 'm', 'lib': 'CNSS — plafond',
         'valeur': 'aucun plafond : les cotisations portent sur toute la rémunération', 'source': c['assiette']['plafondSource'],
         'date': 'communiqué le 24/11/2026 ; aucun texte cité', 'etat': 'PUBLIE'},
        {'code': 'amu', 'nom': 'le taux de l’assurance maladie universelle (AMU)', 'genre': 'm', 'lib': 'AMU — assurance maladie universelle',
         'valeur': '%s %% employeur · %s %% salarié, sur le brut' % (pc(c['amu']['tauxEmployeur']), pc(c['amu']['tauxSalarie'])),
         'source': c['amu']['source'], 'date': 'en vigueur depuis le 01/01/2024', 'etat': 'PUBLIE'},
        {'code': 'smig', 'nom': 'le SMIG', 'genre': 'm', 'lib': 'SMIG',
         'valeur': '%s FCFA par mois (%s FCFA l’heure)' % (fr(smig['mensuel']), str(smig['horaire']).replace('.', ',')),
         'source': smig['source'], 'date': 'en vigueur depuis le 01/01/2023', 'etat': 'PUBLIE'},
        {'code': 'bareme', 'nom': 'le barème de la retenue d’impôt sur les salaires', 'genre': 'm', 'lib': 'Barème de l’impôt sur les salaires',
         'valeur': '8 tranches par an : 0 % jusqu’à 900 000, puis 3 %, 10 %, 15 %, 20 %, 25 %, 30 % et 35 % au-delà de 20 000 000',
         'source': art74, 'date': d_cgi, 'etat': 'PUBLIE'},
        {'code': 'forfait', 'nom': 'l’abattement de 28 %', 'genre': 'm', 'lib': 'Abattement forfaitaire',
         'valeur': '28 % du revenu, sur 10 000 000 par an au plus', 'source': 'CGI Art. 26, dernier alinéa (CGI OTR 2025, loi de finances 2023)',
         'date': d_cgi, 'etat': 'PUBLIE'},
        {'code': 'retraite', 'nom': 'la déduction de la retraite obligatoire', 'genre': 'f', 'lib': 'Déduction de la retraite obligatoire',
         'valeur': 'la part salariale des pensions se déduit, dans la limite de 6 % du brut', 'source': 'CGI Art. 26, 1° (CGI OTR 2025, loi de finances 2023)',
         'date': d_cgi, 'etat': 'PUBLIE'},
        {'code': 'amu-deduction', 'nom': 'la déduction des cotisations sociales et maladie', 'genre': 'f', 'lib': 'Déduction des cotisations sociales et maladie',
         'valeur': 'la part salariale de l’AMU se déduit du brut avant l’impôt', 'source': 'CGI Art. 26, 2° (CGI OTR 2025, loi de finances 2023)',
         'date': d_cgi, 'etat': 'PUBLIE'},
        {'code': 'famille', 'nom': 'la déduction des charges de famille', 'genre': 'f', 'lib': 'Charges de famille',
         'valeur': '10 000 FCFA par personne à charge et par mois, 6 personnes au plus', 'source': 'CGI Art. 72 et 73 (CGI OTR 2025, loi de finances 2023)',
         'date': d_cgi, 'etat': 'PUBLIE'},
        {'code': 'retenue-mois', 'nom': 'la méthode de la retenue du mois', 'genre': 'f', 'lib': 'Retenue d’impôt du mois (méthode)',
         'valeur': 'l’impôt de l’année sur douze mois de ce salaire, divisé par 12, arrondi au franc inférieur',
         'source': 'décision D-348-7 de prospera-fiscal-service ; LPF Art. 26 (retenue à chaque paiement)', 'date': 'méthode du service fiscal, à confirmer par le fiscaliste', 'etat': 'PUBLIE'},
        {'code': 'echeance', 'nom': 'la date de versement', 'genre': 'f', 'lib': 'Date de versement',
         'valeur': 'avant le %d du mois suivant, pour les cotisations comme pour la retenue d’impôt' % c['collecte']['jourLimite'],
         'source': 'décret n° 2023-097/PR (AMU) ; LPF Art. 27 (retenue d’impôt) ; même date retenue pour les trois branches', 'date': 'à confirmer pour les trois branches', 'etat': 'PUBLIE'},
        {'code': 'hs', 'nom': 'le taux de majoration des heures supplémentaires', 'genre': 'm', 'lib': 'Majorations des heures supplémentaires',
         'valeur': 'à compléter', 'source': None, 'date': None, 'etat': 'A_COMPLETER'},
        {'code': 'duree', 'nom': 'la durée légale du travail', 'genre': 'f', 'lib': 'Durée légale du travail',
         'valeur': 'à compléter', 'source': None, 'date': None, 'etat': 'A_COMPLETER'},
    ]
    for it in items:
        assert (it['etat'] == 'PUBLIE') == bool(it['source']), 'une valeur sans source doit être « à compléter » : ' + it['code']
    corps = json.dumps({'calc': calc, 'items': items}, sort_keys=True, ensure_ascii=False).encode('utf-8')
    return {
        'version': 'social-tg@2026.1', 'provisoire': True,
        'statutPaquet': P['statut'], 'paquetSha': P['provenance']['sha256'][:12], 'paquetCommit': P['provenance']['commit'],
        'empreinte': hashlib.sha256(corps).hexdigest()[:16],
        'calc': calc, 'items': items,
        'besoinsParDefaut': ['cnss-pf', 'cnss-rp', 'cnss-pensions', 'plafond', 'amu', 'smig', 'bareme', 'forfait', 'retraite', 'amu-deduction', 'famille', 'retenue-mois'],
        'besoinsHs': ['hs', 'duree'],
    }


# ───────────────────────── le calcul (même logique que le JS ; entiers) ─────────────────────────
def part(m, t):
    return (m * t + 500) // 1000          # franc le plus proche, demi vers le haut (D-348-5)


def irpp_mois(brut, retraite_sal, sociales_sal, personnes, K):
    """retenue du mois, en entiers (unité : 1/100 000 de franc) : la même arithmétique que le JS"""
    U = 100000
    B = brut * 12
    lim = B * K['retraiteLimite'] * (U // 1000)         # 6 % du brut annuel
    d1 = min(retraite_sal * 12 * U, lim)
    r2 = max(0, B * U - d1 - sociales_sal * 12 * U)
    fraction = min(r2, K['forfait']['max'] * U)
    assert fraction * K['forfait']['taux'] % 1000 == 0
    r3 = r2 - fraction * K['forfait']['taux'] // 1000
    r4 = max(0, r3 - min(personnes, K['famille']['max']) * K['famille']['montant'] * 12 * U)
    base = (r4 // U) // 1000 * 1000                 # arrondi au millier inférieur (Art. 74)
    tot = 0
    for t in K['bareme']:
        haut = base if t['a'] is None else min(base, t['a'])
        tot += max(0, haut - (t['de'] - 1)) * t['taux']
    impot = tot // 1000 // 10 * 10                  # dizaine inférieure
    return {'brutAnnualise': B, 'revenuNetImposable': base, 'impotAnnuel': impot, 'retenue': impot // 12}


def irpp_fractions(brut, retraite_sal, sociales_sal, personnes, K):
    """seconde implémentation, en fractions exactes : recoupe irpp_mois"""
    B = Fraction(brut * 12)
    d1 = min(Fraction(retraite_sal * 12), B * Fraction(K['retraiteLimite'], 1000))
    r2 = max(Fraction(0), B - d1 - sociales_sal * 12)
    forfait = min(r2, Fraction(K['forfait']['max'])) * Fraction(K['forfait']['taux'], 1000)
    r4 = max(Fraction(0), r2 - forfait - min(personnes, K['famille']['max']) * K['famille']['montant'] * 12)
    base = (int(r4) // 1000) * 1000
    impot = Fraction(0)
    for t in K['bareme']:
        haut = base if t['a'] is None else min(base, t['a'])
        impot += max(0, haut - (t['de'] - 1)) * Fraction(t['taux'], 1000)
    return (int(impot) // 10) * 10 // 12


def manques_de(ligne, ref):
    codes = list(ref['besoinsParDefaut']) + (list(ref['besoinsHs']) if ligne.get('hs') else [])
    out = []
    for code in codes:
        it = [i for i in ref['items'] if i['code'] == code][0]
        if it['etat'] != 'PUBLIE':
            out.append(code)
    return out


def calcul(ligne, ref):
    """ligne : {base, absence, primes, rappels, avantage, hs (heures), avance, retenue, personnes} -> bulletin, ou {'refus': [éléments]}"""
    K = ref['calc']
    manques = manques_de(ligne, ref)
    if manques:
        return {'refus': manques}
    brut = ligne['base'] - ligne['absence'] + ligne['primes'] + ligne['rappels'] + ligne['avantage']
    assert brut >= 0
    plancher = 0 < brut < K['smig']
    cotisable = K['smig'] if plancher else brut
    cot = [{'code': b['code'], 'emp': part(cotisable, b['emp']), 'sal': part(cotisable, b['sal'])} for b in K['branches']]
    amu = {'emp': part(brut, K['amu']['emp']), 'sal': part(brut, K['amu']['sal'])}
    retraite = sum(c['sal'] for c in cot if c['code'] == 'pensions')
    sociales = sum(c['sal'] for c in cot if c['code'] != 'pensions') + amu['sal']
    ir = irpp_mois(brut, retraite, sociales, ligne['personnes'], K)
    assert ir['retenue'] == irpp_fractions(brut, retraite, sociales, ligne['personnes'], K), 'les deux implémentations divergent'
    tot_sal = sum(c['sal'] for c in cot) + amu['sal']
    tot_emp = sum(c['emp'] for c in cot) + amu['emp']
    net = brut - tot_sal - ir['retenue'] - ligne['avance'] - ligne['retenue']
    return {
        'base': ligne['base'], 'absence': ligne['absence'], 'primes': ligne['primes'], 'rappels': ligne['rappels'], 'avantage': ligne['avantage'],
        'brut': brut, 'cotisable': cotisable, 'plancher': plancher, 'cot': cot, 'amu': amu,
        'totSal': tot_sal, 'totEmp': tot_emp, 'irpp': ir, 'avance': ligne['avance'], 'retenue': ligne['retenue'],
        'net': net, 'cout': brut + tot_emp,
    }


# ───────────────────────── les clients, les salariés, les périodes ─────────────────────────
def hx(txt):
    return hashlib.sha256(txt.encode('utf-8')).hexdigest()


def jours_du_mois(ym):
    y, m = int(ym[:4]), int(ym[5:7])
    bis = y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)
    return [31, 29 if bis else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]


def base_du_mois(s, ym):
    """salaire du mois : plein, ou au prorata des jours calendaires pour une entrée ou une sortie ce mois-là (proposition, modifiable)"""
    n = jours_du_mois(ym)
    deb, fin = ym + '-01', ym + '-%02d' % n
    if s['entree'] > fin or (s['sortie'] and s['sortie'] < deb):
        return None
    d1 = int(s['entree'][8:]) if s['entree'] >= deb else 1
    d2 = int(s['sortie'][8:]) if (s['sortie'] and s['sortie'] <= fin) else n
    jours = d2 - d1 + 1
    if jours >= n:
        return {'montant': s['base'], 'jours': n, 'sur': n}
    return {'montant': (s['base'] * jours * 2 + n) // (2 * n), 'jours': jours, 'sur': n}


def ligne_de(s, ym, elements):
    b = base_du_mois(s, ym)
    if b is None:
        return None
    L = {'base': b['montant'], 'absence': 0, 'primes': 0, 'rappels': 0, 'avantage': 0, 'hs': 0, 'avance': 0, 'retenue': 0, 'personnes': s['charges']}
    cle = {'prime': 'primes', 'rappel': 'rappels', 'avantage': 'avantage', 'absence': 'absence', 'avance': 'avance', 'retenue': 'retenue'}
    for e in elements:
        if e['sal'] != s['id']:
            continue
        if e['type'] == 'salaireMois':
            L['base'] = e['montant']
        elif e['type'] == 'hs':
            L['hs'] += e['heures']
        else:
            L[cle[e['type']]] += e['montant']
    return L, b


def totaux_livre(bs):
    t = {'brut': 0, 'cotSal': 0, 'impot': 0, 'retenues': 0, 'net': 0, 'cotEmp': 0, 'cout': 0, 'nb': len(bs)}
    for r in bs:
        t['brut'] += r['brut']
        t['cotSal'] += r['totSal']
        t['impot'] += r['irpp']['retenue']
        t['retenues'] += r['avance'] + r['retenue']
        t['net'] += r['net']
        t['cotEmp'] += r['totEmp']
        t['cout'] += r['cout']
    return t


def echeance(ym, ref):
    y, m = int(ym[:4]), int(ym[5:7]) + 1
    if m > 12:
        y, m = y + 1, 1
    return '%04d-%02d-%02d' % (y, m, ref['calc']['jourLimite'])


def corps_fiscal(client, ym, bs):
    """ce qui part dans fiscal-service à la clôture (STORY-345, source IMPORT) : ni nom, ni matricule, ni numéro CNSS, ni contrat"""
    out = []
    for r in bs:
        s = next(s for s in client['salaries'] if s['id'] == r['sal'])
        out.append({
            'beneficiaireId': 'BEN-' + hx(client['code'] + '|' + r['matricule'])[:12],
            'type': 'SALARIE', 'periode': ym, 'source': 'IMPORT', 'referencePaie': 'PAIE-%s-%s' % (client['code'], ym),
            'montants': {'salaireDeBase': r['base'] - r['absence'], 'primes': r['primes'] + r['rappels'], 'gratifications': 0, 'commissions': 0,
                         'avantagesEnNature': r['avantage'], 'remboursementsDeFrais': 0},
            'personnesACharge': s['charges'],
        })
    return out


def cloturer(client, ym, elements, ref, par, le):
    """calcule et fige une période : bulletins numérotés, livre de paie, corps envoyés à la fiscalité"""
    bulletins = []
    for s in client['salaries']:
        x = ligne_de(s, ym, elements)
        if x is None:
            continue
        L, b = x
        r = calcul(L, ref)
        assert 'refus' not in r, 'période de démonstration clôturée avec un refus : %s' % s['id']
        r.update({'sal': s['id'], 'matricule': s['matricule'], 'nom': s['nom'], 'jours': b['jours'], 'sur': b['sur'], 'personnes': s['charges']})
        bulletins.append(r)
    bulletins.sort(key=lambda r: r['matricule'])
    for i, r in enumerate(bulletins):
        r['num'] = 'BUL-%s-%s-%04d' % (ym, client['code'], i + 1)
        r['empreinte'] = hx(json.dumps(r, sort_keys=True, ensure_ascii=False))[:16]
    return {'etat': 'CLOTUREE', 'cloturePar': par, 'clotureLe': le, 'elements': elements, 'bulletins': bulletins,
            'livre': totaux_livre(bulletins), 'fiscal': corps_fiscal(client, ym, bulletins), 'ref': ref['version'], 'echeance': echeance(ym, ref)}


def construire():
    P = charger()
    ref = construire_ref(P)
    K = ref['calc']

    def sal(i, mat, nom, poste, cat, contrat, entree, sortie, base, charges, mode, tel, cnss):
        return {'id': i, 'matricule': mat, 'nom': nom, 'poste': poste, 'categorie': cat, 'contrat': contrat, 'entree': entree, 'sortie': sortie,
                'base': base, 'charges': charges, 'mode': mode, 'tel': tel, 'cnss': cnss}

    kossi = {'id': 'kossi', 'nom': 'Ets Kossi Distribution', 'code': 'KOSSI', 'salaries': [
        sal('K1', 'K-001', 'Yao Dossou', 'Vendeur', 'Employé', 'CDI', '2023-02-01', None, 85000, 1, 'VIREMENT', '+228 90 •• •• 12', '1180234791'),
        sal('K2', 'K-002', 'Mawuli Agbéko', 'Responsable des ventes', 'Cadre', 'CDI', '2021-09-01', None, 650000, 2, 'VIREMENT', '+228 91 •• •• 38', '1170965402'),
        sal('K3', 'K-003', 'Ablavi Tchalla', 'Comptable', 'Employé', 'CDI', '2022-06-15', None, 180000, 1, 'VIREMENT', '+228 92 •• •• 74', '1180551936'),
        sal('K4', 'K-004', 'Kodjo Amegah', 'Chauffeur-livreur', 'Employé', 'CDI', '2020-01-06', '2026-11-20', 95000, 3, 'MOBILE_MONEY', '+228 93 •• •• 05', '1160310288'),
        sal('K5', 'K-005', 'Essi Kpodar', 'Caissière', 'Employé', 'CDD', '2026-03-02', None, 70000, 0, 'MOBILE_MONEY', '+228 98 •• •• 51', '1190742655'),
        sal('K6', 'K-006', 'Afi Lawson', 'Aide-magasinier', 'Employé', 'CDI', '2024-03-01', None, 52500, 0, 'ESPECES', '+228 99 •• •• 26', '1190128843'),
        sal('K7', 'K-007', 'Dovi Mensah', 'Vendeur', 'Employé', 'CDI', '2026-11-16', None, 120000, 1, 'VIREMENT', '+228 90 •• •• 69', '1190877320'),
    ]}
    golfe = {'id': 'golfe', 'nom': 'Pharmacie du Golfe', 'code': 'GOLFE', 'salaries': [
        sal('G1', 'G-001', 'Séna Dagadzi', 'Pharmacien adjoint', 'Cadre', 'CDI', '2024-08-01', None, 450000, 1, 'VIREMENT', '+228 91 •• •• 17', '1190456128'),
        sal('G2', 'G-002', 'Efua Ayivi', 'Préparatrice en pharmacie', 'Employé', 'CDI', '2025-02-03', None, 120000, 2, 'VIREMENT', '+228 92 •• •• 83', '1190662374'),
        sal('G3', 'G-003', 'Yawo Adzaho', 'Agent d’entretien', 'Employé', 'CDI', '2025-09-01', None, 52500, 0, 'ESPECES', '+228 99 •• •• 40', '1190921057'),
    ]}
    eid = [0]

    def el(sal_id, type_, montant=0, libelle='', chaque=False, heures=0, origine='SAISI'):
        eid[0] += 1
        return {'id': 'E%03d' % eid[0], 'sal': sal_id, 'type': type_, 'libelle': libelle, 'montant': montant, 'heures': heures, 'chaqueMois': chaque, 'origine': origine}

    def rec():
        return [el('K1', 'prime', 15000, 'Prime de transport', True), el('K2', 'prime', 50000, 'Prime de responsabilité', True)]

    kossi['periodes'] = {
        '2026-09': cloturer(kossi, '2026-09', rec(), ref, 'Awa Diallo', '2026-10-02T16:40'),
        '2026-10': cloturer(kossi, '2026-10', rec() + [el('K5', 'prime', 20000, 'Prime de rendement'), el('K6', 'avance', 10000, 'Avance à retenir')], ref, 'Awa Diallo', '2026-11-03T11:15'),
    }
    golfe['periodes'] = {
        '2026-09': cloturer(golfe, '2026-09', [el('G1', 'prime', 30000, 'Prime de garde', True)], ref, 'Awa Diallo', '2026-10-03T10:05'),
        '2026-10': cloturer(golfe, '2026-10', [el('G1', 'prime', 30000, 'Prime de garde', True), el('G2', 'prime', 10000, 'Prime de caisse')], ref, 'Awa Diallo', '2026-11-04T09:30'),
    }
    clients = [kossi, golfe]

    # ── identités ──
    for c in clients:
        for ym, p in c['periodes'].items():
            nums = []
            for r in p['bulletins']:
                assert r['brut'] == r['base'] - r['absence'] + r['primes'] + r['rappels'] + r['avantage'], 'brut ' + r['num']
                assert r['net'] == r['brut'] - r['totSal'] - r['irpp']['retenue'] - r['avance'] - r['retenue'], 'net ' + r['num']
                assert r['cout'] == r['brut'] + r['totEmp'], 'coût ' + r['num']
                assert r['totSal'] == sum(x['sal'] for x in r['cot']) + r['amu']['sal']
                assert r['totEmp'] == sum(x['emp'] for x in r['cot']) + r['amu']['emp']
                assert r['num'].startswith('BUL-%s-%s-' % (ym, c['code']))
                nums.append(int(r['num'][-4:]))
            assert nums == list(range(1, len(nums) + 1)), 'numéros non consécutifs %s %s' % (c['id'], ym)
            lv = totaux_livre(p['bulletins'])
            assert lv == p['livre']
            assert lv['net'] == lv['brut'] - lv['cotSal'] - lv['impot'] - lv['retenues'], 'livre : net'
            assert lv['cout'] == lv['brut'] + lv['cotEmp'], 'livre : coût'
            for f in p['fiscal']:
                txt = json.dumps(f, ensure_ascii=False)
                for s in c['salaries']:
                    for secret in (s['nom'], s['matricule'], s['cnss'], s['tel'], '"' + s['contrat'] + '"'):
                        assert secret not in txt, 'le corps fiscal porte une donnée de la fiche : %s' % secret
            assert sum(sum(f['montants'].values()) for f in p['fiscal']) == sum(r['brut'] for r in p['bulletins'])

    # ── cas de référence (AC-3 de STORY-1092) ──
    z = {'absence': 0, 'primes': 0, 'rappels': 0, 'avantage': 0, 'hs': 0, 'avance': 0, 'retenue': 0}
    smig = calcul(dict(z, base=52500, personnes=0), ref)
    assert (smig['brut'], smig['net'], smig['cout'], smig['irpp']['retenue'], smig['plancher']) == (52500, 47775, 64313, 0, False), smig
    cadre = calcul(dict(z, base=650000, primes=50000, personnes=2), ref)
    assert (cadre['brut'], cadre['totSal'], cadre['totEmp'], cadre['irpp']['retenue'], cadre['net'], cadre['cout']) == (700000, 63000, 157500, 24108, 612892, 857500), cadre
    hs = calcul(dict(z, base=650000, primes=50000, hs=8, personnes=2), ref)
    assert hs == {'refus': ['hs', 'duree']}, 'un cadre avec heures supplémentaires doit être refusé : aucune source de majoration dans le dépôt'
    bas = calcul(dict(z, base=40000, personnes=0), ref)
    assert bas['plancher'] and bas['cotisable'] == 52500 and bas['amu']['sal'] == part(40000, K['amu']['sal'])
    cas = {'smig': smig, 'cadre': cadre, 'hsRefuse': hs}

    # ── novembre : entrée et sortie en cours de mois (proposition du JS) ──
    prop = {s['id']: base_du_mois(s, '2026-11') for s in kossi['salaries']}
    assert prop['K7'] == {'montant': 60000, 'jours': 15, 'sur': 30}
    assert prop['K4'] == {'montant': 63333, 'jours': 20, 'sur': 30}
    assert prop['K1'] == {'montant': 85000, 'jours': 30, 'sur': 30}

    # ── gabarit et fichier d'exemple (erreurs ligne par ligne ; l'en-tête est la ligne 1) ──
    colonnes = ['Matricule', 'Nom', 'Prime', 'Avantage en nature', 'Heures supplémentaires', 'Absence (montant retenu)', 'Avance à rembourser', 'Autre retenue']
    exemple = '\n'.join([
        ';'.join(colonnes),
        'K-001;Yao Dossou;20000;;;;;',
        'K-003;Ablavi Tchalla;;;;;25000;',
        'K-009;Nadia Test;10000;;;;;',
        'K-005;Essi Kpodar;15000,5;;;;;',
        'K-006;Afi Lawson;;;;;;-5000',
        'K-001;Yao Dossou;5000;;;;;',
        'K-007;Dovi Mensah;30000;;;;;',
        'K-002;Mawuli Agbéko;abc;;;;;',
    ])
    return {
        'auj': AUJ, 'cabinet': 'Cabinet Diallo & Associés', 'ref': ref, 'clients': clients, 'cas': cas, 'proposition': prop,
        'gabarit': {'colonnes': colonnes, 'exemple': exemple, 'attendu': {'valides': 3, 'erreurs': [4, 5, 6, 7, 9]}},
        'moisEnPrep': '2026-11',
    }


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == '--extraire':
        extraire(sys.argv[2])
        sys.exit(0)
    sys.stdout.buffer.write(json.dumps(construire(), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))
