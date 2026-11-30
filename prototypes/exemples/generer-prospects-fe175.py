#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FE-175 : les prospects du cabinet, jusqu'au dossier ouvert (données de #prsData du prototype).

Ce que le script LIT (jamais recopié) : le catalogue de prestations, le taux de TVA, les clients, les missions (et leurs signatures) dans #misData
(FE-144) ; la date du jour et les membres de l'équipe dans #tpsData (FE-173). Ce qu'il FABRIQUE : huit prospects fictifs répartis dans les cinq
étapes (à contacter, rendez-vous, proposition, gagné, perdu), leurs origines, leurs prochaines actions et leurs dates, les deux propositions
déjà composées (missions de FE-144 sans dossier : un brouillon et une lettre envoyée) et les chiffres ATTENDUS que le JS recalculera à l'écran.

Règles (les mêmes que le JS, qui les relit dans window.__lot8e175.verifier()) :
  - un prospect a UNE étape parmi A_CONTACTER, RDV, PROPOSITION, GAGNE, PERDU ; la somme des compteurs par étape est le nombre de prospects ;
  - une étape ouverte (A_CONTACTER, RDV) porte une prochaine action (une phrase) et sa date ; une PROPOSITION a une mission de FE-144, et son action se
    DÉDUIT de l'état de cette mission (brouillon : l'envoyer ; lettre envoyée : relancer 3 jours après l'envoi ; signée : ouvrir le dossier) ;
  - un prospect GAGNÉ a un dossier client (et une mission signée de FE-144) ; un prospect PERDU garde son motif ;
  - le prix d'une proposition = les lignes de la mission, TVA par ligne arrondie au franc (la règle de FE-144), jamais saisi à la main ;
  - « à faire aujourd'hui » = prochaines actions datées d'aujourd'hui ou avant, des étapes ouvertes.
Il S'ARRÊTE si : une identité ne tient pas (compteurs, TVA, totaux de proposition) ; un prospect gagné n'a pas de mission signée ; une proposition n'a pas
sa mission ; un perdu n'a pas de motif ; la démonstration ne tient plus (trois actions aujourd'hui, les cinq étapes remplies, au moins un prospect
de chaque associé et de Kofi). Aucune donnée de contribuable : noms, téléphones et e-mails fictifs.

Usage : python -I generer-prospects-fe175.py [chemin du prototype]  -> JSON sur la sortie standard
"""
import io
import json
import os
import re
import sys
from datetime import date, timedelta

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))

ETAPES = [['A_CONTACTER', 'À contacter'], ['RDV', 'Rendez-vous'], ['PROPOSITION', 'Proposition'], ['GAGNE', 'Gagné'], ['PERDU', 'Perdu']]
ORIGINES = [
    ['RECO_CLIENT', 'Recommandé par un client'],
    ['CONFRERE', 'Adressé par un confrère'],
    ['APPEL', 'Appel ou visite au cabinet'],
    ['RESEAUX', 'Site ou réseaux sociaux'],
    ['SALON', 'Salon ou rencontre'],
    ['AUTRE', 'Autre ou pas précisé'],
]
MOTIFS = [
    ['PRIX', 'Le prix'],
    ['AUTRE_CABINET', 'Il a choisi un autre cabinet'],
    ['PAS_PRET', 'Il n’est pas prêt maintenant'],
    ['SANS_REPONSE', 'Il ne répond plus'],
    ['AUTRE', 'Autre raison'],
]
PERIMETRE = 'Tenue de la comptabilité, déclarations fiscales de la période et états financiers de l’exercice.'

# Les prospects. « mission » : prestations de FE-144 déjà composées (sans dossier : le prospect n'est pas encore un client).
PROSPECTS = [
    dict(id='PR-01', nom='Pharmacie Nouvelle Aurore', contact='Dr Mawuli Kpodar', tel='+228 90 •• •• 12', email='', adresse='Avenue de la Libération, Lomé',
         activite='Pharmacie', origine='RECO_CLIENT', origineDe='Pharmacie du Golfe', resp='awa', etape='A_CONTACTER',
         action=dict(txt='Appeler le Dr Kpodar pour fixer un rendez-vous', date='2026-11-30'), creeLe='2026-11-24'),
    dict(id='PR-02', nom='Quincaillerie Adjanohoun', contact='M. Koffi Adjanohoun', tel='+228 91 •• •• 38', email='k.adjanohoun@quincaillerie-adjanohoun.example',
         adresse='Marché de Hanoukopé, Lomé', activite='Quincaillerie', origine='APPEL', origineDe='', resp='kofi', etape='RDV',
         action=dict(txt='Rendez-vous avec M. Adjanohoun au cabinet, mercredi à 10 h', date='2026-12-02'), creeLe='2026-11-20'),
    dict(id='PR-03', nom='Garage Amétépé', contact='M. Yaovi Amétépé', tel='+228 92 •• •• 77', email='y.ametepe@garage-ametepe.example',
         adresse='Route de Kpalimé, Agoè', activite='Garage automobile', origine='CONFRERE', origineDe='Cabinet Agbodjan', resp='kofi', etape='PROPOSITION',
         mission=dict(prest=['P01', 'P02'], etat='ENVOYEE', envoyeLe='2026-11-27', code='604217', responsable='Kofi Santos'), creeLe='2026-11-13'),
    dict(id='PR-04', nom='Cabinet dentaire Gbédé', contact='Dr Sénam Gbédé', tel='+228 93 •• •• 50', email='s.gbede@dentaire-gbede.example',
         adresse='Rue des Cocotiers, Tokoin, Lomé', activite='Cabinet dentaire', origine='SALON', origineDe='', resp='awa', etape='PROPOSITION',
         mission=dict(prest=['P01', 'P02', 'P03'], etat='BROUILLON', responsable='Awa Diallo'), creeLe='2026-11-18'),
    dict(id='PR-05', nom='Restaurant Chez Dédé', contact='', tel='+228 98 •• •• 04', email='', adresse='', activite='',
         origine='RESEAUX', origineDe='', resp='kofi', etape='A_CONTACTER',
         action=dict(txt='Envoyer un message pour proposer un rendez-vous', date='2026-12-04'), creeLe='2026-11-28'),
    dict(id='PR-06', nom='Ets Kossi Distribution', contact='Komlan Kossi', tel='+228 90 •• •• 41', email='k.kossi@kossi-distribution.example',
         adresse='Boulevard du 13 Janvier, Lomé', activite='Distribution de produits alimentaires', origine='APPEL', origineDe='', resp='kofi',
         etape='GAGNE', client='kossi', creeLe='2026-01-19'),
    dict(id='PR-07', nom='Pharmacie du Golfe', contact='Dr Yawa Agbeko', tel='+228 91 •• •• 07', email='y.agbeko@pharmacie-golfe.example',
         adresse='Route de Aného, Baguida', activite='Pharmacie', origine='RECO_CLIENT', origineDe='Ets Kossi Distribution', resp='awa',
         etape='GAGNE', client='golfe', creeLe='2026-02-23'),
    dict(id='PR-08', nom='Hôtel Bon Séjour', contact='Mme Adjoa Mensah', tel='+228 99 •• •• 63', email='', adresse='Boulevard de la Marina, Lomé', activite='Hôtellerie',
         origine='RESEAUX', origineDe='', resp='awa', etape='PERDU', creeLe='2026-10-26',
         motif=dict(code='PRIX', texte='Elle a trouvé un cabinet moins cher pour la tenue mensuelle.', le='2026-11-12')),
]


def lire(chemin):
    return io.open(chemin, encoding='utf-8', newline='').read()


def json_de(H, ident):
    m = re.search(r'<script type="application/json" id="' + ident + r'">(.*?)</script>', H, re.S)
    assert m, 'bloc ' + ident + ' introuvable dans le prototype'
    return json.loads(m.group(1))


def tva_ligne(l):
    ht = l['qte'] * l['pu']
    t = (ht * l['tva'] + 50) // 100                 # arrondi au franc, demi vers le haut (la règle de FE-144)
    return ht, t, ht + t


def prix_mission(lignes):
    """Ce que le client lit : TTC une fois, par mois, par trimestre, par an (volume : au réel, jamais compté)."""
    p = {'unique': 0, 'MENSUELLE': 0, 'TRIMESTRIELLE': 0, 'ANNUELLE': 0}
    for l in lignes:
        ttc = tva_ligne(l)[2]
        if l['type'] == 'FORFAIT':
            p['unique'] += ttc
        elif l['type'] == 'ABONNEMENT':
            p[l['periodicite']] += ttc
    return p


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', 'prospera-prototype.html')
    H = lire(chemin)
    MIS, TPS = json_de(H, 'misData'), json_de(H, 'tpsData')
    auj = TPS['auj']
    date.fromisoformat(auj)
    prest = {p['id']: p for p in MIS['prestations']}
    clients = {c['id']: c for c in MIS['clients']}
    missions = {m['client']: m for m in MIS['missions']}
    membres = {m['id']: m for m in TPS['membres']}
    tva_def = MIS['tvaDefaut']
    assert tva_def == 18, 'la TVA du cabinet n’est plus 18 %'
    lib_etape = dict(ETAPES)
    codes_orig = {c for c, _ in ORIGINES}
    codes_motif = {c for c, _ in MOTIFS}

    ids = set()
    out, missions_prop, clients_prop = [], [], []
    for p in PROSPECTS:
        assert p['id'] not in ids, ('identifiant en double', p['id'])
        ids.add(p['id'])
        assert p['etape'] in lib_etape, ('étape inconnue', p['id'])
        assert p['origine'] in codes_orig, ('origine inconnue', p['id'])
        assert p['nom'].strip() and p['tel'].strip(), ('un prospect sans nom ou sans téléphone', p['id'])
        assert p['resp'] in membres and membres[p['resp']]['statut'] == 'active', ('responsable absent ou parti', p['id'])
        assert not p['email'] or p['email'].endswith('.example'), ('e-mail non fictif', p['id'])
        assert p['origine'] != 'RECO_CLIENT' or p['origineDe'], ('recommandé par qui ?', p['id'])
        date.fromisoformat(p['creeLe'])
        q = dict(p)
        if p['etape'] in ('A_CONTACTER', 'RDV'):
            assert p.get('action') and p['action']['txt'].strip(), ('une étape ouverte sans prochaine action', p['id'])
            date.fromisoformat(p['action']['date'])
            assert not p.get('mission') and not p.get('client'), ('une étape ouverte avec mission', p['id'])
        if p['etape'] == 'PROPOSITION':
            ms = p['mission']
            assert ms['etat'] in ('BROUILLON', 'ENVOYEE'), ('une proposition déjà signée n’a plus à être semée', p['id'])
            lignes = []
            for pid in ms['prest']:
                x = prest[pid]
                assert x['etat'] == 'ACTIVE', ('prestation retirée', pid)
                lignes.append(dict(prest=pid, lib=x['libelle'], type=x['type'], periodicite=x['periodicite'], unite=x['unite'], qte=1, pu=x['pu'], tva=x['tva']))
            cid = 'pr-' + p['id'][3:]
            sg = dict(nom=p['contact'], fonction='Dirigeant', email=p['email'], tel=p['tel'])
            assert sg['nom'], ('proposition sans signataire', p['id'])
            courante = dict(n=1, etat=ms['etat'], envoyeLe=ms.get('envoyeLe'), signataire=sg, lien=None, signeLe=None, mode=None, canalCode=None, empreinte=None, fichier=None)
            if ms['etat'] == 'ENVOYEE':
                date.fromisoformat(ms['envoyeLe'])
                assert (date.fromisoformat(auj) - date.fromisoformat(ms['envoyeLe'])).days <= 7, 'le lien semé a déjà expiré'
                courante['lien'] = dict(etat='ACTIF', code=ms['code'], essais=0)
            clients_prop.append(dict(id=cid, nom=p['nom'], nif='', adresse=p['adresse'], signataire=sg, responsable=ms['responsable'], prospect=True))
            mission = dict(id='M-' + p['id'].replace('-', ''), client=cid, responsable=ms['responsable'], lignes=lignes, effet='2026-12-01', duree=12,
                           perimetre=PERIMETRE, prepareePar=ms['responsable'], courante=courante, historique=[])
            missions_prop.append(mission)
            q['client'] = cid
            q['mission'] = mission['id']
            q['prixAttendu'] = prix_mission(lignes)
            for l in lignes:
                ht, t, ttc = tva_ligne(l)
                assert ttc == ht + t and l['tva'] == tva_def
        if p['etape'] == 'GAGNE':
            assert p['client'] in clients, ('prospect gagné sans dossier', p['id'])
            m = missions.get(p['client'])
            assert m and m['courante']['etat'] == 'SIGNEE' and m['courante']['signeLe'], ('prospect gagné sans mission signée', p['id'])
            assert clients[p['client']]['nom'] == p['nom'], ('le nom du prospect gagné n’est pas celui du dossier', p['id'])
            q['gagneLe'] = m['courante']['signeLe'][:10]
            q['dossierOuvert'] = True
            q['prixAttendu'] = prix_mission(m['lignes'])
        if p['etape'] == 'PERDU':
            assert p.get('motif') and p['motif']['code'] in codes_motif and p['motif']['texte'].strip(), ('un perdu sans motif', p['id'])
            date.fromisoformat(p['motif']['le'])
            assert p['motif']['le'] <= auj
        out.append(q)

    # --- identités ---------------------------------------------------------------------------------------------------
    par = {c: sum(1 for p in out if p['etape'] == c) for c, _ in ETAPES}
    assert sum(par.values()) == len(out), 'les compteurs par étape ne font pas le total'
    assert all(v >= 1 for v in par.values()), 'les cinq étapes doivent avoir au moins un prospect'

    def action_date(p):
        if p['etape'] in ('A_CONTACTER', 'RDV'):
            return p['action']['date']
        if p['etape'] == 'PROPOSITION':
            m = [x for x in missions_prop if x['id'] == p['mission']][0]['courante']
            if m['etat'] == 'BROUILLON':
                return auj                                                     # il faut l'envoyer
            return (date.fromisoformat(m['envoyeLe']) + timedelta(days=3)).isoformat()   # relancer 3 jours après l'envoi
        return None

    dues = sorted([p['id'] for p in out if action_date(p) and action_date(p) <= auj])
    assert len(dues) == 3, ('la démonstration veut trois actions aujourd’hui', dues)
    assert {p['resp'] for p in out} >= {'awa', 'kofi'}, 'chaque rôle doit avoir des prospects'
    assert any(p['resp'] == 'kofi' and action_date(p) and action_date(p) <= auj for p in out), 'Kofi doit avoir une action aujourd’hui'
    noms = [p['nom'] for p in out]
    assert len(set(noms)) == len(noms), 'deux prospects du même nom'
    for p in out:
        if p['etape'] != 'GAGNE':
            assert p['nom'] not in [c['nom'] for c in MIS['clients']], ('un prospect déjà client', p['id'])

    sortie = {
        'auj': auj, 'etapes': ETAPES, 'origines': ORIGINES, 'motifs': MOTIFS, 'perimetre': PERIMETRE,
        'prospects': out, 'clients': clients_prop, 'missions': missions_prop,
        'attendus': {'parEtape': par, 'total': len(out), 'dues': dues,
                     'prix': {p['id']: p['prixAttendu'] for p in out if p.get('prixAttendu')}},
    }
    sys.stdout.buffer.write(json.dumps(sortie, ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


if __name__ == '__main__':
    main()
