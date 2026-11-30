#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-167 : travailler avec l'entreprise cliente, côté cabinet (données de #avcData du prototype).

Le script LIT, dans le prototype :
  - #caiData (FE-162) : les dépenses d'Ets Kossi payées en espèces (celles que FE-163 range « sans pièce ») ;
  - #facData (FE-149) : les factures que le cabinet ne peut pas encore passer (photo mal lue, fournisseur à créer, photo illisible)
    et les écritures au brouillard (le loyer LOY-03) ;
  - #anoData (FE-163) : le versement de mobile money de 35 000 F du 12/08 dont le client n'est pas identifié ;
  - #paieData (FE-145) : les salariés d'Ets Kossi (noms, postes, téléphones masqués, sortie).
Il FABRIQUE : les accès (le dirigeant, les salariés invités), une demande déjà envoyée, une pièce reçue non rattachée, trois fils de
commentaires, la règle de relance du cabinet. Les « jetons » d'invitation sont des chaînes de DÉMONSTRATION : seule leur empreinte
SHA-256 est rangée, comme le fera le serveur.
Il s'arrête si :
  - les dépenses en espèces ne sont pas au nombre de quatre, ou leur somme n'est pas 1 610 000 F ;
  - une ligne de demande cite une source absente du prototype (facture, versement, dépense), ou deux lignes ont le même identifiant ;
  - une demande a plus de lignes reçues que de lignes, une ligne reçue sans fichier ou sans date, une ligne attendue avec un fichier ;
  - l'échéance d'une demande précède son envoi, ou une relance précède l'envoi ou suit la date du jour ;
  - une invitation n'expire pas sept jours après son envoi, ou son empreinte n'est pas le SHA-256 de son jeton ;
  - il n'y a pas exactement un dirigeant actif, ou un salarié invité ne figure pas dans la paie, ou un salarié sorti est actif ;
  - un commentaire a un auteur inconnu, une mention inconnue, un objet inexistant ;
  - les compteurs de départ ne sont pas les sommes des lignes.
Aucune donnée de contribuable n'est lue ; les adresses sont en .example ; aucun jeton n'est un vrai jeton.

Usage : python -I generer-client-fe167.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import hashlib
import json
import os
import re
import sys
from datetime import date, timedelta

ICI = os.path.dirname(os.path.abspath(__file__))
AUJ = '2026-11-30'
DELAI_DEMANDE = 7        # jours proposés entre l'envoi d'une demande et son échéance (paramètre du cabinet)
VALIDITE_INVITATION = 7  # jours
REGLE = {'avantJours': 3, 'apresJours': 2, 'pasJours': 7, 'maxApres': 3, 'canal': 'email'}


def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def plus(iso, n):
    y, m, d = [int(x) for x in iso.split('-')]
    return (date(y, m, d) + timedelta(days=n)).isoformat()


def lire_json(texte, ident):
    m = re.search(r'<script type="application/json" id="%s">(.*?)</script>' % ident, texte, re.S)
    assert m, 'le prototype ne contient pas #%s' % ident
    return json.loads(m.group(1))


def construire(chemin):
    with open(chemin, encoding='utf-8', newline='') as f:
        t = f.read()
    cai, fac, ano, pai = lire_json(t, 'caiData'), lire_json(t, 'facData'), lire_json(t, 'anoData'), lire_json(t, 'paieData')

    # ── ce que le cabinet sait déjà manquer ─────────────────────────────────────────────────────────────
    esp = [l for l in cai['caisse']['kossi']['lignes'] if l['montant'] < 0 and 'espèces' in l['lib'] and 'Remise' not in l['lib']]
    assert len(esp) == 4, 'les dépenses en espèces d\'Ets Kossi doivent être au nombre de quatre : %d' % len(esp)
    assert sum(-l['montant'] for l in esp) == 1610000, 'les quatre dépenses en espèces doivent faire 1 610 000 F'
    pieces = {p['id']: p for p in fac['pieces']}
    p6, p7, p8 = pieces['p6'], pieces['p7'], pieces['p8']
    assert p6['num'] == 'TE-77' and p7['num'] == 'Q-209' and p8['statut'] == 'ILLISIBLE', 'les factures de FE-149 ne sont plus celles attendues'
    vers = ano['versement'][0]
    assert vers['lignes'][0]['debit'] == 35000 and vers['date'] == '2026-08-12', 'le versement non identifié a changé'
    loy = [b for b in fac['brouillards'] if b['ref'] == 'LOY-03'][0]
    assert loy['num'] == 'ACH-BR-000211' and loy['debit'] == 75000, 'le brouillard du loyer a changé'

    sources = []
    for l in esp:
        sources.append({'id': l['id'], 'type': 'depense', 'lib': 'Le reçu de la dépense du %s (%s F, payée en espèces)' % (l['date'][8:] + '/' + l['date'][5:7], '{:,}'.format(-l['montant']).replace(',', ' ')),
                        'montant': -l['montant'], 'date': l['date'], 'motif': 'dépense en espèces sans pièce', 'de': 'FE-163'})
    sources.append({'id': 'IMG_0537', 'type': 'facture', 'lib': 'Une nouvelle photo de la facture IMG_0537 (la première est illisible)', 'montant': None, 'date': None, 'motif': 'facture illisible', 'de': 'FE-149'})
    sources.append({'id': 'Q-209', 'type': 'facture', 'lib': 'Une photo plus nette de la facture Quincaillerie Adjovi Q-209 (%s F)' % '{:,}'.format(p7['ttc']).replace(',', ' '),
                    'montant': p7['ttc'], 'date': p7['date'], 'motif': 'montants mal lus', 'de': 'FE-149'})
    sources.append({'id': 'TE-77', 'type': 'fournisseur', 'lib': 'Le numéro d’identification (NIF) de Transit Express', 'montant': None, 'date': p6['date'], 'motif': 'fournisseur à créer', 'de': 'FE-149'})
    sources.append({'id': 'V-0812', 'type': 'versement', 'lib': 'Le nom du client qui a payé 35 000 F le 12/08', 'montant': 35000, 'date': vers['date'], 'motif': 'versement non identifié', 'de': 'FE-163'})

    # ── les salariés d'Ets Kossi (FE-145) ───────────────────────────────────────────────────────────────
    sal = {s['id']: s for s in [c for c in pai['clients'] if c['id'] == 'kossi'][0]['salaries']}
    assert len(sal) == 7, 'Ets Kossi doit avoir sept salariés'
    salaries = []
    for sid in ('K1', 'K2', 'K3', 'K4', 'K5', 'K6', 'K7'):
        s = sal[sid]
        salaries.append({'id': sid, 'nom': s['nom'], 'poste': s['poste'], 'tel': s['tel'], 'sortie': s['sortie']})

    # ── les accès ───────────────────────────────────────────────────────────────────────────────────────
    def jeton(i):
        return 'JETON-DEMO-%s' % i

    def inv(i, perso, role, canal, contact, envoye, statut, par, active=None, revoque=None, rappels=0, a2f=None):
        return {'id': i, 'perso': perso, 'role': role, 'canal': canal, 'contact': contact, 'envoyeLe': envoye,
                'expireLe': plus(envoye, VALIDITE_INVITATION), 'emp': sha(jeton(i)), 'statut': statut, 'par': par,
                'activeLe': active, 'revoqueLe': revoque, 'rappels': rappels, 'a2f': a2f}
    acces = [
        inv('I1', 'komlan', 'CLIENT_DIRIGEANT', 'email', 'komlan.kossi@kossi-distribution.example', '2026-11-10', 'active', 'awa', active='2026-11-12', a2f='2026-11-12'),
        inv('I2', 'K1', 'CLIENT_SALARIE', 'sms', sal['K1']['tel'], '2026-11-16', 'active', 'awa', active='2026-11-18'),
        inv('I3', 'K3', 'CLIENT_SALARIE', 'sms', sal['K3']['tel'], '2026-11-25', 'invitee', 'kofi'),
        inv('I4', 'K4', 'CLIENT_SALARIE', 'sms', sal['K4']['tel'], '2026-11-02', 'revoquee', 'awa', active='2026-11-04', revoque='2026-11-21'),
    ]
    personnes = [{'id': 'komlan', 'nom': 'Komlan Kossi', 'poste': 'Gérant', 'prenom': 'Komlan', 'email': 'komlan.kossi@kossi-distribution.example', 'sortie': None}]
    for s in salaries:
        personnes.append({'id': s['id'], 'nom': s['nom'], 'poste': s['poste'], 'prenom': s['nom'].split(' ')[0], 'tel': s['tel'], 'sortie': s['sortie']})

    # ── la demande déjà envoyée (D1) : les factures d'avril que FE-149 ne peut pas passer ───────────────
    D1 = {'id': 'D1', 'titre': 'Pièces pour passer les factures d’avril', 'motif': 'Ces factures ne peuvent pas encore être passées en comptabilité.',
          'envoyeLe': '2026-11-24', 'par': 'awa', 'a': 'komlan', 'canal': 'email', 'echeance': '2026-12-08', 'close': None, 'relances': [],
          'lignes': [
              {'id': 'D1-l1', 'src': 'TE-77', 'lib': sources[6]['lib'], 'recue': {'fichier': 'NIF-Transit-Express.jpg', 'le': '2026-11-27', 'par': 'komlan'}},
              {'id': 'D1-l2', 'src': 'Q-209', 'lib': sources[5]['lib'], 'recue': {'fichier': 'Q-209-photo-nette.jpg', 'le': '2026-11-28', 'par': 'komlan'}},
              {'id': 'D1-l3', 'src': 'IMG_0537', 'lib': sources[4]['lib'], 'recue': None},
              {'id': 'D1-l4', 'src': 'V-0812', 'lib': sources[7]['lib'], 'recue': None}]}
    tray = [{'id': 'F1', 'fichier': 'IMG_0611.jpg', 'le': '2026-11-29', 'par': 'komlan', 'taille': '1,4 Mo'}]

    # ── les fils de commentaires ────────────────────────────────────────────────────────────────────────
    threads = [
        {'id': 't1', 'objet': {'type': 'ligne', 'ref': 'D1-l3'}, 'visible': True, 'msgs': [
            {'id': 'c1', 'par': 'awa', 'le': '2026-11-26T09:12', 'texte': 'Pouvez-vous refaire la photo bien à plat, avec la date visible ?', 'mentions': [], 'lus': ['awa', 'kofi']},
            {'id': 'c2', 'par': 'komlan', 'le': '2026-11-29T18:40', 'texte': 'D’accord, je la refais demain à la boutique.', 'mentions': [], 'lus': ['komlan']}]},
        {'id': 't2', 'objet': {'type': 'ecriture', 'ref': 'ACH-BR-000211'}, 'visible': False, 'msgs': [
            {'id': 'c3', 'par': 'kofi', 'le': '2026-11-28T15:05', 'texte': '@Awa le bail dit bien 75 000 F par mois ? Je n’ai pas la quittance de mars.', 'mentions': ['awa'], 'lus': ['kofi']}]},
        {'id': 't3', 'objet': {'type': 'demande', 'ref': 'D1'}, 'visible': True, 'msgs': [
            {'id': 'c4', 'par': 'komlan', 'le': '2026-11-27T11:20', 'texte': 'Je vous envoie le reste avant vendredi.', 'mentions': [], 'lus': ['awa', 'kofi', 'komlan']}]},
    ]
    ecritures = [{'id': b['num'], 'lib': b['libelle'], 'montant': b['debit']} for b in fac['brouillards'] if b['statut'] == 'BROUILLARD']

    # ── les vérifications ───────────────────────────────────────────────────────────────────────────────
    ids_src = set(s['id'] for s in sources)
    vus = set()
    for d in [D1]:
        assert d['echeance'] >= d['envoyeLe'], 'l\'échéance précède l\'envoi'
        assert len(d['lignes']) >= 1
        n_rec = 0
        for l in d['lignes']:
            assert l['id'] not in vus, 'ligne en double : ' + l['id']
            vus.add(l['id'])
            assert l['src'] in ids_src, 'source inconnue : ' + l['src']
            if l['recue']:
                n_rec += 1
                assert l['recue']['fichier'] and l['recue']['le'] and l['recue']['le'] <= AUJ, 'ligne reçue sans fichier ou sans date'
        assert n_rec <= len(d['lignes'])
        for r in d['relances']:
            assert d['envoyeLe'] <= r['le'] <= AUJ, 'relance hors de la période'
    for a in acces:
        assert a['expireLe'] == plus(a['envoyeLe'], VALIDITE_INVITATION), 'une invitation doit expirer sept jours après son envoi'
        assert a['emp'] == sha(jeton(a['id'])), 'empreinte fausse'
        assert a['statut'] in ('invitee', 'active', 'revoquee'), a['statut']
        if a['perso'] != 'komlan':
            s = sal[a['perso']]
            if a['statut'] == 'active':
                assert not s['sortie'] or s['sortie'] > AUJ, 'un salarié sorti ne peut pas être actif'
    actifs_dir = [a for a in acces if a['role'] == 'CLIENT_DIRIGEANT' and a['statut'] == 'active']
    assert len(actifs_dir) == 1, 'un seul dirigeant actif attendu'
    users = {'awa', 'kofi', 'komlan'}
    refs = {'ligne': set(l['id'] for l in D1['lignes']), 'demande': {'D1'}, 'ecriture': set(e['id'] for e in ecritures)}
    for th in threads:
        assert th['objet']['ref'] in refs[th['objet']['type']], 'objet de fil inexistant : %s' % th['objet']
        assert th['visible'] == (th['objet']['type'] != 'ecriture'), 'un fil sur une écriture reste interne au cabinet'
        for m in th['msgs']:
            assert m['par'] in users and all(x in users for x in m['mentions']) and all(x in users for x in m['lus']), 'auteur ou mention inconnu'
    n_att = sum(1 for l in D1['lignes'] if not l['recue'])
    assert n_att == 2

    return {
        'auj': AUJ, 'dossier': {'nom': 'Ets Kossi Distribution', 'gerant': 'Komlan Kossi', 'nif': '1000745307'},
        'cabinet': 'Cabinet Diallo & Associés', 'delaiDemande': DELAI_DEMANDE, 'validiteInvitation': VALIDITE_INVITATION, 'regle': REGLE,
        'utilisateurs': {'awa': {'nom': 'Awa Diallo', 'cote': 'cabinet', 'role': 'admin'}, 'kofi': {'nom': 'Kofi Santos', 'cote': 'cabinet', 'role': 'user'},
                         'komlan': {'nom': 'Komlan Kossi', 'cote': 'client', 'role': 'CLIENT_DIRIGEANT'}},
        'personnes': personnes, 'sources': sources, 'acces': acces, 'demandes': [D1], 'tray': tray, 'threads': threads, 'ecritures': ecritures,
        'exigerA2f': 'dirigeant',
        'motifsClose': ['Le client n’a pas la pièce : une attestation est établie', 'Petite dépense sans pièce, assumée par le gérant', 'Cette pièce n’est plus utile', 'Autre motif (à écrire)'],
        'attendu': {'depensesEspeces': len(esp), 'sommeEspeces': 1610000, 'lignesD1': 4, 'recuesD1': 2, 'relanceD1': plus(D1['echeance'], -REGLE['avantJours']),
                    'invites': len(acces), 'salaries': len(salaries), 'nonInvites': len([s for s in salaries if s['id'] not in set(a['perso'] for a in acces)])},
    }


if __name__ == '__main__':
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    sys.stdout.buffer.write(json.dumps(construire(chemin), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))
