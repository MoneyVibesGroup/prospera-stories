#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AP-53 : la console publie le référentiel social du Togo, chaque valeur sourcée (données de #ap53Data, prototype de la console).

La RÉFÉRENCE est la paie du cabinet (FE-145). Le script ne tape AUCUN taux : il LIT
  - `generer-paie-fe145.py` (`construire_ref`, `calcul`) et `referentiel-social-extrait-fe145.json` (extrait du paquet fiscal Togo 2026 de
    `prospera-fiscal-service`, commit 31dd81f, empreinte du fichier d'origine consignée) : les taux, le barème, le SMIG, les 15 éléments
    que la paie affiche (« Les taux utilisés ») avec leur source et leur date ;
  - le prototype du cabinet (`#paieData`) : la version `social-tg@2026.1`, l'empreinte, les 15 éléments, les deux manques (« à compléter »).
Il FABRIQUE la version 2026.1 du référentiel `social-tg` telle que la console la publie : 15 valeurs structurées (taux en millièmes entiers,
barème en tableau), chacune avec sa source (texte, article, date d'effet du texte, lien), son état (publiée ou « à compléter ») et sa mention
« à confirmer » quand la paie la donne pour provisoire ; et, par le calcul de la paie, les bulletins de référence que l'écran de la console
doit retrouver au franc près en recalculant avec les valeurs qu'il affiche.
Il s'arrête si :
  - le référentiel de la paie du cabinet (version, empreinte, calcul, 15 éléments) diffère de celui que ce script reconstruit : dire laquelle
    des deux bouge ;
  - un taux ou le barème du paquet fiscal diffère de celui que la console publie (test qui compare : AP-53 AC-4) ;
  - la somme des branches ne fait pas 17,5 % employeur et 4 % salarié, ou le barème n'est pas contigu et croissant ;
  - une valeur publiée n'a pas de texte source, ou une valeur « à compléter » en a une ;
  - le texte ou l'article de la source ne se retrouve pas dans la source que la paie affiche ;
  - une valeur que la paie donne « à confirmer » ne l'est pas dans la console (ou l'inverse), sauf le barème (paquet « à valider par expert ») ;
  - le texte de chaque valeur, reconstruit à partir de sa structure, diffère de celui de la paie ;
  - les bulletins de référence ne tiennent pas (SMIG : net 47 775, coût 64 313 ; cadre : retenue du mois 24 108, net 612 892, coût 857 500) ou le cas
    « cadre avec heures supplémentaires » n'est plus refusé pour les deux éléments manquants.
Aucune donnée de contribuable : les bulletins de référence sont ceux de la paie (deux cas anonymes).

Usage : python -I generer-referentiel-social-ap53.py [chemin du prototype du cabinet]  -> JSON sur la sortie standard
"""
import importlib.util
import io
import json
import os
import re
import sys
import unicodedata

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
DEFAUT = os.path.join(ICI, '..', 'prospera-prototype.html')
AUJ = '2026-11-30'


def stop(msg):
    sys.stderr.write('ARRÊT : %s\n' % msg)
    sys.exit(1)


def charger_paie():
    spec = importlib.util.spec_from_file_location('paie_fe145', os.path.join(ICI, 'generer-paie-fe145.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def norm(s):
    s = re.sub(r'(\d\d)/(\d\d)/(\d{4})', r'\3-\2-\1', s or '')
    s = unicodedata.normalize('NFKD', s.replace('’', "'"))
    return ''.join(c for c in s if not unicodedata.combining(c)).lower()


def fr(n):
    return format(n, ',').replace(',', ' ')


def pc(m):
    """millièmes -> « 12,5 » (même mise en forme que la paie)"""
    return ('%g' % (m / 10.0)).replace('.', ',')


GROUPES = [
    {'k': 'cotis', 'lib': 'Cotisations sociales', 'aide': 'CNSS par branche, plafond, assurance maladie universelle (AMU).'},
    {'k': 'smig', 'lib': 'Salaire minimum', 'aide': 'Le plancher sur lequel les cotisations se calculent.'},
    {'k': 'impot', 'lib': 'Retenue d’impôt sur les salaires', 'aide': 'Le barème, les abattements et déductions, la méthode du mois.'},
    {'k': 'temps', 'lib': 'Temps de travail', 'aide': 'Ce qu’il faut pour payer les heures supplémentaires.'},
    {'k': 'verse', 'lib': 'Versement', 'aide': 'Quand ce que la paie retient doit être versé.'},
]
# code -> (groupe, type, texte de la source, article, date d'effet du texte, note, motif « à confirmer »)
CNSS_TXT = 'décret n° 2012-038/PR'
CNSS_ART = 'taux et ventilation par branche'
CNSS_MOTIF = 'Les textes sont à relire par un fiscaliste ou un spécialiste de la paie.'
CGI_TXT = 'CGI OTR 2025, loi de finances 2023'
FICHE = {
    'cnss-pf': ('cotis', 'paire', CNSS_TXT, CNSS_ART, None, None, CNSS_MOTIF),
    'cnss-rp': ('cotis', 'paire', CNSS_TXT, CNSS_ART, None, None, CNSS_MOTIF),
    'cnss-pensions': ('cotis', 'paire', CNSS_TXT, CNSS_ART, None, None, CNSS_MOTIF),
    'plafond': ('cotis', 'plafond', "communiqué par l'utilisateur le 24/11/2026", None, None, None, "Communiqué sans aucun texte : il faut le texte qui dit qu'il n'y a pas de plafond."),
    'amu': ('cotis', 'paire', 'décret n° 2023-096/PR', None, '2024-01-01', None, None),
    'smig': ('smig', 'smig', 'arrêté n° 3790/MFPTDS/DGT du 31 décembre 2022', None, '2023-01-01', "abroge l'arrêté n° 009/2012, 35 000 FCFA ; vaut aussi pour le SMAG", None),
    'bareme': ('impot', 'bareme', CGI_TXT, 'Art. 74', None, None, 'Le paquet fiscal porte « à valider par un expert » : le barème est à confirmer par le fiscaliste de Money Vibes.'),
    'forfait': ('impot', 'forfait', CGI_TXT, 'Art. 26, dernier alinéa', None, None, None),
    'retraite': ('impot', 'retraite', CGI_TXT, 'Art. 26, 1°', None, None, None),
    'amu-deduction': ('impot', 'regle', CGI_TXT, 'Art. 26, 2°', None, None, None),
    'famille': ('impot', 'famille', CGI_TXT, 'Art. 72 et 73', None, None, None),
    'retenue-mois': ('impot', 'regle', 'décision D-348-7 de prospera-fiscal-service', 'LPF Art. 26 (retenue à chaque paiement)', None, None, 'Méthode du service fiscal, sans texte propre : à confirmer par le fiscaliste.'),
    'echeance': ('verse', 'jour', 'décret n° 2023-097/PR (AMU)', "LPF Art. 27 (retenue d'impôt)", None, 'même date retenue pour les trois branches', 'La même date pour les trois branches de la CNSS n’a pas de texte : à confirmer.'),
    'hs': ('temps', 'hs', None, None, None, None, None),
    'duree': ('temps', 'duree', None, None, None, None, None),
}
A_CONFIRMER_PAR_LA_PAIE = re.compile(r'relire|confirmer|aucun texte')


def texte_valeur(it):
    """la phrase d'une valeur, reconstruite à partir de sa structure : doit être celle de la paie"""
    t, v = it['type'], it['v']
    if v is None:
        return 'à compléter'
    if t == 'paire':
        return '%s %% employeur · %s %% salarié%s' % (pc(v['emp']), pc(v['sal']), it.get('suf') or '')
    if t == 'plafond':
        return 'aucun plafond : les cotisations portent sur toute la rémunération' if v['plafond'] is None else '%s FCFA par mois au plus' % fr(v['plafond'])
    if t == 'smig':
        return '%s FCFA par mois (%s FCFA l’heure)' % (fr(v['mensuel']), str(v['horaire'] / 100.0).replace('.', ','))
    if t == 'bareme':
        tr = v['tranches']
        mil = ', '.join('%s %%' % pc(x['taux']) for x in tr[1:-1])
        return '%d tranches par an : %s %% jusqu’à %s, puis %s et %s %% au-delà de %s' % (len(tr), pc(tr[0]['taux']), fr(tr[0]['a']), mil, pc(tr[-1]['taux']), fr(tr[-1]['de'] - 1))
    if t == 'forfait':
        return '%s %% du revenu, sur %s par an au plus' % (pc(v['taux']), fr(v['max']))
    if t == 'retraite':
        return 'la part salariale des pensions se déduit, dans la limite de %s %% du brut' % pc(v['limite'])
    if t == 'famille':
        return '%s FCFA par personne à charge et par mois, %d personnes au plus' % (fr(v['montant']), v['max'])
    if t == 'jour':
        return 'avant le %d du mois suivant, pour les cotisations comme pour la retenue d’impôt' % v['jour']
    if t == 'regle':
        return v['texte']
    stop('type inconnu : %s' % t)


def construire(chemin_proto):
    paie = charger_paie()
    P = paie.charger()
    ref = paie.construire_ref(P)

    # 1. la paie du cabinet : ce script reconstruit exactement ce qu'elle affiche
    t = io.open(chemin_proto, encoding='utf-8', newline='').read()
    m = re.search(r'<script type="application/json" id="paieData">(.*?)</script>', t, re.S)
    if not m:
        stop('#paieData introuvable dans le prototype du cabinet')
    cab = json.loads(m.group(1))
    if cab['ref'] != ref:
        for k in ref:
            if cab['ref'].get(k) != ref[k]:
                stop('le référentiel de la paie du cabinet diffère de celui du paquet fiscal : « %s » (dire lequel des deux bouge)' % k)
        stop('le référentiel de la paie du cabinet diffère de celui du paquet fiscal')
    if ref['version'] != 'social-tg@2026.1' or len(ref['items']) != 15:
        stop('version ou nombre d’éléments du référentiel de la paie changés : %s, %d' % (ref['version'], len(ref['items'])))
    K = ref['calc']

    # 2. test qui compare au paquet fiscal (AP-53 AC-4) : taux et barème « sans divergence »
    c = P['cnss']
    if sum(b['emp'] for b in K['branches']) != round(c['tauxEmployeur'] * 1000) or sum(b['sal'] for b in K['branches']) != round(c['tauxSalarie'] * 1000):
        stop('la somme des branches ne fait pas %s / %s' % (c['tauxEmployeur'], c['tauxSalarie']))
    if round(c['tauxEmployeur'] * 1000) != 175 or round(c['tauxSalarie'] * 1000) != 40:
        stop('CNSS : 17,5 % employeur et 4 % salarié attendus')
    tr = P['irpp']['tranches']
    if len(tr) != len(K['bareme']):
        stop('le barème du paquet n’a plus %d tranches' % len(K['bareme']))
    for i, x in enumerate(tr):
        b = K['bareme'][i]
        if x['de'] != b['de'] or x['a'] != b['a'] or round(x['taux'] * 1000) != b['taux']:
            stop('tranche %d du barème : le paquet et la console divergent' % (i + 1))
        if i and b['de'] != K['bareme'][i - 1]['a'] + 1:
            stop('le barème n’est pas contigu à la tranche %d' % (i + 1))
    if K['bareme'][-1]['a'] is not None:
        stop('la dernière tranche doit être ouverte')
    if K['smig'] != c['assiette']['smig']['mensuel'] or K['smig'] != 52500:
        stop('SMIG : 52 500 FCFA par mois attendus')
    horaire = int(round(c['assiette']['smig']['horaire'] * 100))

    # 3. les valeurs, structurées, avec leur source
    par_code = dict((i['code'], i) for i in ref['items'])
    br = dict((b['code'], b) for b in K['branches'])
    structure = {
        'cnss-pf': {'emp': br['prestationsFamilialesMaternite']['emp'], 'sal': br['prestationsFamilialesMaternite']['sal']},
        'cnss-rp': {'emp': br['risquesProfessionnels']['emp'], 'sal': br['risquesProfessionnels']['sal']},
        'cnss-pensions': {'emp': br['pensions']['emp'], 'sal': br['pensions']['sal']},
        'plafond': {'plafond': K['plafond']},
        'amu': {'emp': K['amu']['emp'], 'sal': K['amu']['sal']},
        'smig': {'mensuel': K['smig'], 'horaire': horaire},
        'bareme': {'tranches': [dict(x) for x in K['bareme']]},
        'forfait': {'taux': K['forfait']['taux'], 'max': K['forfait']['max']},
        'retraite': {'limite': K['retraiteLimite']},
        'amu-deduction': {'texte': par_code['amu-deduction']['valeur']},
        'famille': {'montant': K['famille']['montant'], 'max': K['famille']['max']},
        'retenue-mois': {'texte': par_code['retenue-mois']['valeur']},
        'echeance': {'jour': K['jourLimite']},
        'hs': None,
        'duree': None,
    }
    valeurs = []
    for it in ref['items']:
        k = it['code']
        grp, typ, texte, article, effet, note, motif = FICHE[k]
        v = structure[k]
        publiee = it['etat'] == 'PUBLIE'
        val = {
            'k': k, 'grp': grp, 'lib': it['lib'], 'nom': it['nom'], 'genre': it['genre'], 'type': typ, 'v': v,
            'src': ({'texte': texte, 'article': article, 'effet': effet, 'lien': None, 'note': note} if publiee else None),
            'quand': it['date'] if publiee else None,
            'confirmer': False, 'motif': None,
        }
        if k == 'amu':
            val['suf'] = ', sur le brut'
        # --- la source tient avec celle que la paie affiche ---
        if publiee:
            if not texte:
                stop('une valeur publiée sans texte source : ' + k)
            for champ in [texte, article] + (note.split(' ; ') if note else []):
                if champ and norm(champ) not in norm(it['source']):
                    stop('la source de « %s » (« %s ») ne se retrouve pas dans celle de la paie : « %s »' % (k, champ, it['source']))
            # --- « à confirmer » : ce que la paie donne pour provisoire (et le barème, que le paquet marque « à valider par expert ») ---
            aconf = bool(A_CONFIRMER_PAR_LA_PAIE.search(norm(it['date'])))
            if k == 'bareme':
                if aconf:
                    stop('le barème est « relu dans le texte » côté paie : la règle du barème « à confirmer » n’a plus lieu d’être')
                if P['statut'] != 'a-valider-par-expert':
                    stop('le paquet fiscal n’est plus « à valider par expert » : le barème n’est plus à confirmer')
                aconf = True
            if aconf != bool(motif):
                stop('« à confirmer » : la console et la paie divergent pour ' + k)
            val['confirmer'] = aconf
            val['motif'] = motif
        else:
            if texte or v is not None:
                stop('une valeur « à compléter » ne porte ni valeur ni source : ' + k)
            if it['valeur'] != 'à compléter' or it['source'] or it['date']:
                stop('la paie donne une valeur ou une source pour ' + k)
        # --- le texte reconstruit est celui de la paie ---
        if texte_valeur(val) != it['valeur']:
            stop('le texte de « %s » reconstruit (« %s ») diffère de celui de la paie (« %s »)' % (k, texte_valeur(val), it['valeur']))
        valeurs.append(val)
    nb_pub = sum(1 for x in valeurs if x['v'] is not None)
    nb_conf = sum(1 for x in valeurs if x['confirmer'])
    if nb_pub != 13 or len(valeurs) - nb_pub != 2:
        stop('13 valeurs publiées et 2 à compléter attendues')
    manquants = [x['k'] for x in valeurs if x['v'] is None]
    if manquants != ['hs', 'duree'] or manquants != ref['besoinsHs']:
        stop('les deux manques de la paie ne sont plus « hs » et « duree »')
    pub = set(k for k in structure if structure[k] is not None)
    if not set(ref['besoinsParDefaut']) <= pub or pub - set(ref['besoinsParDefaut']) != {'echeance'}:
        stop('les valeurs publiées ne sont plus celles dont la paie a besoin par défaut')

    # 4. bulletins de référence, par le calcul de la paie
    def ligne(base, primes, personnes, hs=False):
        return {'base': base, 'absence': 0, 'primes': primes, 'rappels': 0, 'avantage': 0, 'avance': 0, 'retenue': 0, 'personnes': personnes, 'hs': hs}
    cas = {'smig': ligne(52500, 0, 0), 'cadre': ligne(650000, 50000, 2)}
    out = {}
    for nom, l in cas.items():
        b = paie.calcul(l, ref)
        if 'refus' in b:
            stop('le cas %s est refusé : %s' % (nom, b['refus']))
        out[nom] = {'ligne': l, 'brut': b['brut'], 'totSal': b['totSal'], 'totEmp': b['totEmp'], 'retenue': b['irpp']['retenue'], 'net': b['net'], 'cout': b['cout']}
    s, d = out['smig'], out['cadre']
    if (s['net'], s['cout'], s['retenue']) != (47775, 64313, 0):
        stop('cas SMIG : net %d, coût %d, retenue %d' % (s['net'], s['cout'], s['retenue']))
    if (d['brut'], d['totSal'], d['totEmp'], d['retenue'], d['net'], d['cout']) != (700000, 63000, 157500, 24108, 612892, 857500):
        stop('cas cadre : %s' % d)
    hs = paie.calcul(ligne(650000, 50000, 2, True), ref)
    if hs != {'refus': ['hs', 'duree']}:
        stop('le cadre avec heures supplémentaires doit être refusé pour hs et duree : %s' % hs)
    for cible, attendu in ((cab['cas']['smig'], s), (cab['cas']['cadre'], d)):
        if (cible['net'], cible['cout'], cible['irpp']['retenue']) != (attendu['net'], attendu['cout'], attendu['retenue']):
            stop('les bulletins de référence du cabinet ne sont plus ceux de la console')
    if cab['cas']['hsRefuse']['refus'] != ['hs', 'duree']:
        stop('le cas « heures supplémentaires » du cabinet n’est plus refusé pour hs et duree')

    v1 = {
        'v': '2026.1', 'effet': '2026-11-24', 'publieLe': '2026-11-24', 'publiePar': 'ops.catalogue@moneyvibes.io',
        'source': 'Paquet fiscal Togo 2026 de prospera-fiscal-service (commit %s, empreinte %s), complété le 24/11/2026 : CNSS par branche, AMU, SMIG, barème et déductions de la retenue.' % (P['provenance']['commit'], P['provenance']['sha256'][:12]),
        'empreinte': ref['empreinte'], 'paquet': {'commit': P['provenance']['commit'], 'sha': ref['paquetSha'], 'statut': P['statut']},
        'contenu': {'valeurs': valeurs},
    }
    return {
        'auj': AUJ, 'famille': 'social-tg', 'version': ref['version'], 'groupes': GROUPES, 'v1': v1,
        'trace': [{'le': '2026-11-24', 'par': 'ops.catalogue@moneyvibes.io', 'geste': 'VERSION_PUBLIEE', 'cible': 'Référentiel social du Togo, version 2026.1',
                   'motif': 'Repris du paquet fiscal Togo 2026 (commit %s). Prend effet le 24/11/2026.' % P['provenance']['commit']}],
        'attendu': {
            'nbValeurs': len(valeurs), 'nbPubliees': nb_pub, 'nbACompleter': len(valeurs) - nb_pub, 'nbAConfirmer': nb_conf,
            'aConfirmer': [x['k'] for x in valeurs if x['confirmer']],
            'textes': dict((x['k'], par_code[x['k']]['valeur']) for x in valeurs),
            'totEmp': sum(b['emp'] for b in K['branches']), 'totSal': sum(b['sal'] for b in K['branches']),
            'empreinte': ref['empreinte'], 'cas': out, 'hsRefus': ['hs', 'duree'],
            'besoinsParDefaut': ref['besoinsParDefaut'], 'besoinsHs': ref['besoinsHs'],
        },
    }


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else DEFAUT
    d = construire(chemin)
    b = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/').encode('utf-8')
    sys.stdout.buffer.write(b + b'\n')


if __name__ == '__main__':
    main()
