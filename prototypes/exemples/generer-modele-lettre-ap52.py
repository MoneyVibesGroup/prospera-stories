#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AP-52 : la console publie le modèle de base de la lettre de mission (données de #ap52Data, prototype de la console).

Le script LIT, dans le prototype du cabinet (FE-144, `#misData` et la fonction `docLettre`) : la version du modèle de base (2026.1), sa date de publication
(20/11/2026), sa note (« aucun modèle de l'Ordre n'a été trouvé », Q-SC-2) et l'état des quatre lettres de la démonstration (deux signées, une envoyée, un
brouillon). Il contrôle que CHAQUE phrase du composeur (`docLettre`) est bien dans le prototype du cabinet : la console ne réinvente RIEN, elle publie les
clauses que le composeur écrit déjà.
Il FABRIQUE : la version 2026.1 du référentiel `modele-lettre-mission` (dix clauses, découpées en texte et en variables), la liste des variables que le composeur sait
remplir, un exemple de valeurs GÉNÉRIQUES (aucun contribuable, aucun NIF réel) et, par un second calcul indépendant (la lettre écrite phrase par phrase, comme
`docLettre`), le texte attendu de la lettre d'exemple que l'écran de la console doit retrouver à l'identique.
Il s'arrête si :
  - une phrase du composeur n'est plus dans le prototype du cabinet (le modèle et le composeur ne disent plus la même chose : dire lequel des deux bouge) ;
  - la version, la date ou la note du modèle du cabinet ne sont pas celles publiées ici ;
  - les quatre lettres de la démonstration ne se répartissent plus en 2 signées, 1 envoyée, 1 brouillon, ou une lettre ne cite pas le modèle 2026.1 ;
  - une variable utilisée dans une clause n'est pas dans la liste, ou une variable de la liste n'est utilisée par aucune clause ;
  - le texte de la lettre d'exemple, reconstruit à partir des clauses, diffère du texte écrit phrase par phrase.
Aucune donnée de contribuable n'est lue ni écrite.

Usage : python -I generer-modele-lettre-ap52.py [chemin du prototype du cabinet]  -> JSON sur la sortie standard
"""
import io
import json
import os
import re
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
DEFAUT = os.path.join(ICI, '..', 'prospera-prototype.html')


def lire(chemin):
    with io.open(chemin, encoding='utf-8', newline='') as f:
        return f.read()


def stop(msg):
    sys.stderr.write('ARRÊT : %s\n' % msg)
    sys.exit(1)


def json_de(t, ident):
    m = re.search(r'<script type="application/json" id="%s">(.*?)</script>' % ident, t, re.S)
    if not m:
        stop('#%s introuvable dans le prototype du cabinet' % ident)
    return json.loads(m.group(1))


# Les variables que le composeur de FE-144 sait remplir (chaque clé = une information lue dans `docLettre`).
VARIABLES = [
    ('cabinet.nom', 'Nom du cabinet', 'La fiche du cabinet'),
    ('cabinet.adresse', 'Adresse du cabinet', 'La fiche du cabinet'),
    ('cabinet.nif', 'NIF du cabinet', 'La fiche du cabinet'),
    ('cabinet.rccm', 'RCCM du cabinet', 'La fiche du cabinet'),
    ('client.nom', 'Nom du client', 'La fiche du client'),
    ('client.nif', 'NIF du client', 'La fiche du client'),
    ('signataire.nom', 'Nom du signataire', 'Le signataire déclaré à l’envoi'),
    ('signataire.fonction', 'Fonction du signataire', 'Le signataire déclaré à l’envoi'),
    ('mission.perimetre', 'Ce que couvre la mission', 'La mission du dossier'),
    ('prestations', 'Les prestations et leur prix (tableau)', 'La mission du dossier'),
    ('mission.duree', 'Durée de la mission (en mois)', 'La mission du dossier'),
    ('mission.effet', 'Date de début de la mission', 'La mission du dossier'),
    ('honoraires', 'Les honoraires (résumé)', 'Calculé depuis les prestations'),
    ('tva', 'Taux de TVA', 'Les réglages de facturation du cabinet'),
    ('delai', 'Délai de paiement (en jours)', 'Les réglages de facturation du cabinet'),
    ('mission.responsable', 'Responsable du dossier', 'La mission du dossier'),
    ('lettre.signature', 'Mention de signature', 'Ajoutée à la signature'),
    ('lettre.version', 'Numéro de la lettre (avenant)', 'Ajouté par le composeur'),
    ('lettre.empreinte', 'Empreinte de la lettre signée', 'Ajoutée à la signature'),
    ('modele.version', 'Version du modèle de base', 'Ajoutée par Money Vibes'),
]
LIBV = dict((k, l) for k, l, _ in VARIABLES)

T = lambda s: {'t': s}
V = lambda k: {'v': k}

# Les clauses : exactement les phrases de `docLettre` (FE-144). `titre` = l'intitulé en gras ; `segs` = texte et variables.
CLAUSES = [
    {'k': 'entete', 'nom': 'En-tête du cabinet', 'titre': '', 'oblig': True,
     'segs': [V('cabinet.nom'), T('\n'), V('cabinet.adresse'), T(' · NIF '), V('cabinet.nif'), T(' · RCCM '), V('cabinet.rccm')]},
    {'k': 'titre', 'nom': 'Titre', 'titre': '', 'oblig': True, 'segs': [T('Lettre de mission')],
     'aide': 'Pour un avenant, le composeur ajoute tout seul « — avenant n° 2 », « n° 3 »…'},
    {'k': 'destinataire', 'nom': 'Destinataire', 'titre': '', 'oblig': True,
     'segs': [T('À l’attention de '), V('signataire.nom'), T(', '), V('signataire.fonction'), T(' de '), V('client.nom'), T(' (NIF '), V('client.nif'), T(').')],
     'aide': 'Le NIF du client est omis quand le client n’en a pas.'},
    {'k': 'objet', 'nom': 'Objet', 'titre': 'Objet.', 'oblig': True, 'segs': [V('mission.perimetre')]},
    {'k': 'prestations', 'nom': 'Les prestations', 'titre': '', 'oblig': True, 'segs': [V('prestations')]},
    {'k': 'duree', 'nom': 'Durée', 'titre': 'Durée.', 'oblig': False, 'segs': [V('mission.duree'), T(' mois à compter du '), V('mission.effet'), T('.')]},
    {'k': 'honoraires', 'nom': 'Honoraires', 'titre': 'Honoraires.', 'oblig': True,
     'segs': [V('honoraires'), T(', TVA de '), V('tva'), T(' % comprise. Facturation à la signature pour les forfaits, à chaque échéance pour les abonnements ; paiement sous '), V('delai'), T(' jours.')]},
    {'k': 'responsabilites', 'nom': 'Responsabilités', 'titre': 'Responsabilités.', 'oblig': True,
     'segs': [T('Le cabinet tient la mission avec diligence et la confie à '), V('mission.responsable'),
              T('. Le client remet ses pièces dans les délais convenus et répond de l’exactitude de ses déclarations.')]},
    {'k': 'accord', 'nom': 'Bon pour accord', 'titre': '', 'oblig': True, 'segs': [T('Bon pour accord, '), V('signataire.nom'), T(' — '), V('lettre.signature')]},
    {'k': 'pied', 'nom': 'Pied de page', 'titre': '', 'oblig': True, 'verrou': True,
     'segs': [T('Modèle de base '), V('modele.version'), T(' de Money Vibes · version '), V('lettre.version'), T(' · empreinte '), V('lettre.empreinte')],
     'aide': 'Ajoutée par Money Vibes : elle permet de retrouver la version du modèle d’une lettre signée. L’empreinte n’apparaît qu’une fois la lettre signée.'},
]

# Les phrases du composeur, telles qu'elles sont écrites dans `docLettre` : chacune doit être dans le prototype du cabinet.
PHRASES_DOCLETTRE = [
    ' · NIF ', ' · RCCM ', 'Lettre de mission', 'À l’attention de ', ' de <b>',
    '<b>Objet.</b> ', '<b>Durée.</b> ', ' mois à compter du ', '<b>Honoraires.</b> ', ', TVA de ', ' % comprise. Facturation à la signature pour les forfaits, à chaque échéance pour les abonnements ; paiement sous ',
    ' jours.', '<b>Responsabilités.</b> Le cabinet tient la mission avec diligence et la confie à ',
    '. Le client remet ses pièces dans les délais convenus et répond de l’exactitude de ses déclarations.', 'Bon pour accord, ', 'Modèle de base ', ' de Money Vibes · version ', ' · empreinte ',
    ' (NIF ', 'avenant n° ',
]

PRESTA = [
    {'lib': 'Mise en place de la comptabilité', 'pu': 250000, 'tva': 18, 'cad': 'forfait'},
    {'lib': 'Suivi comptable mensuel', 'pu': 85000, 'tva': 18, 'cad': 'par mois'},
]


def milliers(n):
    return '{:,}'.format(n).replace(',', ' ')


def ttc(p):
    t = (p['pu'] * p['tva'] + 50) // 100
    return p['pu'] + t


def main():
    chemin = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.abspath(DEFAUT)
    t = lire(chemin)
    mis = json_de(t, 'misData')
    for ph in PHRASES_DOCLETTRE:
        if ph not in t:
            stop('une phrase du composeur de lettre n’est plus dans le prototype du cabinet : « %s ». Le modèle et le composeur ne disent plus la même chose : dire lequel des deux bouge.' % ph)
    mo = mis['modele']
    if mo.get('version') != '2026.1' or mo.get('publieLe') != '2026-11-20':
        stop('le modèle du cabinet n’est plus la version 2026.1 du 20/11/2026 : %r' % mo)
    if "Aucun modèle de l'Ordre n'a été trouvé" not in mo.get('note', ''):
        stop('la note Q-SC-2 du modèle du cabinet a changé : %r' % mo.get('note'))
    etats = {}
    for m in mis['missions']:
        etats[m['courante']['etat']] = etats.get(m['courante']['etat'], 0) + 1
    if etats != {'SIGNEE': 2, 'ENVOYEE': 1, 'BROUILLON': 1}:
        stop('les lettres de la démonstration ne sont plus 2 signées, 1 envoyée, 1 brouillon : %r' % etats)
    if mis['tvaDefaut'] != 18 or mis['delai'] != 30:
        stop('TVA par défaut ou délai de paiement changés : %r %r' % (mis['tvaDefaut'], mis['delai']))
    # les variables : chaque variable utilisée est connue, chaque variable connue est utilisée
    utilisees = set(s['v'] for c in CLAUSES for s in c['segs'] if 'v' in s)
    if utilisees != set(LIBV):
        stop('variables utilisées et variables connues diffèrent : %r' % sorted(utilisees ^ set(LIBV)))
    # l'exemple : valeurs génériques
    ex = {
        'cabinet.nom': 'Cabinet Exemple & Associés', 'cabinet.adresse': '1 rue de l’Exemple, Lomé', 'cabinet.nif': '1000000001', 'cabinet.rccm': 'TG-LOM-0000-B-0000',
        'client.nom': 'Entreprise Exemple SARL', 'client.nif': '1000000002',
        'signataire.nom': 'Prénom Nom', 'signataire.fonction': 'gérant',
        'mission.perimetre': 'Tenue de la comptabilité, déclarations fiscales de la période et états financiers de l’exercice.',
        'mission.duree': '12', 'mission.effet': '01/03/2027', 'tva': '18', 'delai': '30', 'mission.responsable': 'Prénom Responsable',
        'lettre.signature': 'signature', 'lettre.version': '1', 'lettre.empreinte': '', 'modele.version': '2026.1',
    }
    ht_fixe = PRESTA[0]['pu']
    ex['honoraires'] = '%s FCFA une fois · %s FCFA par mois' % (milliers(ttc(PRESTA[0])), milliers(ttc(PRESTA[1])))
    ex['prestations'] = '\n'.join('%s — %s F HT (%s TTC)' % (p['lib'], milliers(p['pu']), milliers(ttc(p))) for p in PRESTA)
    assert ht_fixe == 250000 and ttc(PRESTA[0]) == 295000 and ttc(PRESTA[1]) == 100300
    # second calcul, indépendant : la lettre écrite phrase par phrase, comme `docLettre` (la lettre d'exemple n'est pas signée : pas d'empreinte)
    ecrit = [
        ex['cabinet.nom'] + '\n' + ex['cabinet.adresse'] + ' · NIF ' + ex['cabinet.nif'] + ' · RCCM ' + ex['cabinet.rccm'],
        'Lettre de mission',
        'À l’attention de ' + ex['signataire.nom'] + ', ' + ex['signataire.fonction'] + ' de ' + ex['client.nom'] + ' (NIF ' + ex['client.nif'] + ').',
        'Objet. ' + ex['mission.perimetre'],
        ex['prestations'],
        'Durée. 12 mois à compter du ' + ex['mission.effet'] + '.',
        'Honoraires. ' + ex['honoraires'] + ', TVA de 18 % comprise. Facturation à la signature pour les forfaits, à chaque échéance pour les abonnements ; paiement sous 30 jours.',
        'Responsabilités. Le cabinet tient la mission avec diligence et la confie à ' + ex['mission.responsable'] + '. Le client remet ses pièces dans les délais convenus et répond de l’exactitude de ses déclarations.',
        'Bon pour accord, ' + ex['signataire.nom'] + ' — signature',
        'Modèle de base 2026.1 de Money Vibes · version 1',
    ]
    # le rendu à partir des clauses (même règle que l'écran : l'empreinte absente retire son bout de phrase)
    def rendre(c):
        p = []
        for s in c['segs']:
            p.append(s['t'] if 't' in s else ex[s['v']])
        txt = ''.join(p)
        if c['k'] == 'pied':
            txt = txt.replace(' · empreinte ', '')
        return ((c['titre'] + ' ') if c['titre'] else '') + txt
    depuis_clauses = [rendre(c) for c in CLAUSES]
    if depuis_clauses != ecrit:
        for a, b in zip(depuis_clauses, ecrit):
            if a != b:
                sys.stderr.write('  clauses : %r\n  écrit   : %r\n' % (a, b))
        stop('la lettre d’exemple reconstruite à partir des clauses diffère de la lettre écrite phrase par phrase')
    note = mo['note']
    source = 'Texte rédigé par Money Vibes d’après la lettre de mission que le composeur du cabinet écrit déjà (FE-144, maquette validée). Aucun modèle de l’Ordre n’a été trouvé (Q-SC-2) : à faire relire par un juriste.'
    donnees = {
        'auj': '2026-11-30',
        'famille': 'modele-lettre-mission',
        'variables': [{'k': k, 'lib': l, 'src': s} for k, l, s in VARIABLES],
        'exemple': ex,
        'exemplePrestations': [{'lib': p['lib'], 'cad': p['cad'], 'pu': p['pu'], 'ttc': ttc(p)} for p in PRESTA],
        'v1': {
            'v': '2026.1', 'effet': '2026-11-20', 'publieLe': '2026-11-20',
            'publiePar': 'ops.catalogue@moneyvibes.io', 'source': source, 'note': note,
            'contenu': {'clauses': CLAUSES},
        },
        'lettres': {'2026.1': {'signees': etats['SIGNEE'], 'envoyees': etats['ENVOYEE'], 'brouillons': etats['BROUILLON']}},
        'trace': [{'le': '2026-11-20', 'par': 'ops.catalogue@moneyvibes.io', 'geste': 'VERSION_PUBLIEE', 'cible': 'Modèle de lettre de mission, version 2026.1', 'motif': source}],
        'attendu': {'nbClauses': len(CLAUSES), 'rendu': ecrit, 'nbVariables': len(VARIABLES), 'note': note, 'lettres': 4},
    }
    sys.stderr.write('ok : %d clauses, %d variables ; lettres %r ; lettre d’exemple identique au composeur\n' % (len(CLAUSES), len(VARIABLES), etats))
    sys.stdout.buffer.write(json.dumps(donnees, ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


if __name__ == '__main__':
    main()
