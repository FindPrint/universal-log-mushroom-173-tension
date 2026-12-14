#!/usr/bin/env python3
"""Analyse lecture gelée — bras 2 champignons 173 espèces (8 déc. 2026).
Descriptif seulement, aucun claim FWER. Deux loupes class/family jamais fusionnées
(sauf totaux explicitement nommés). Lit results/*.csv, écrit analyse_resultats.json.
"""
import csv, json, collections, hashlib, pathlib
ROOT = pathlib.Path(__file__).parent

def load(p):
    with open(ROOT/p, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))
def sha(p): return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def rate(ch, n): return {'changes': ch, 'n': n, 'taux': ch/n if n else None}

m1 = load('results/moteur1_rotations_signatures.csv')
pairs = load('results/moteur1_paires_top5.csv')
ch = load('results/champion_signatures.csv')
mapping = json.loads((ROOT/'data/mapping_encodage.json').read_text())
blocs = mapping['blocs_trait_vers_flux']
flux_to_bloc = {f: b for b, fs in blocs.items() for f in fs}

out = {'comptes': {'moteur1': len(m1), 'paires': len(pairs), 'champion': len(ch),
                   'total': len(m1)+len(pairs)+len(ch)},
       'comptes_geles': {'moteur1': 47424, 'paires': 3040, 'champion': 7600, 'total': 58064},
       'sha256': {p: sha(p) for p in ['results/moteur1_rotations_signatures.csv',
                  'results/moteur1_paires_top5.csv','results/champion_signatures.csv',
                  'data/mushrooms_173_encoded.csv','data/mapping_encodage.json','campaign.log']},
       'checkpoints': {d: len(list((ROOT/'results'/d).glob('*.csv'))) for d in ['moteur1','paires','champion']}}

CONTROLS = ['class', 'family']

def analyse_moteur(rows, verdict_key, removed_prefix):
    full = {(r['control'], r['target']): r[verdict_key] for r in rows if r['context'] == 'FULL'}
    res = {'full_n': len(full),
           'full_verdicts': dict(collections.Counter(full.values())),
           'all_verdicts': dict(collections.Counter(r[verdict_key] for r in rows)),
           'par_loupe': {}}
    for ctrl in CONTROLS:
        fsub = {t: v for (c, t), v in full.items() if c == ctrl}
        rem = [r for r in rows if r['control'] == ctrl and r['context'].startswith(removed_prefix)]
        chg = [r for r in rem if r[verdict_key] != full[(ctrl, r['target'])]]
        add = [r for r in rows if r['control'] == ctrl and r['context'].startswith('ADD_')]
        loupe = {'full_n': len(fsub), 'full_verdicts': dict(collections.Counter(fsub.values())),
                 'ablation': rate(len(chg), len(rem)),
                 'transitions_ablation': dict(collections.Counter(
                     f"{full[(ctrl,r['target'])]} -> {r[verdict_key]}" for r in chg).most_common()),
                 'add': {}, 'pivots': {}, 'cibles_sensibles': {}}
        for ctx in sorted(set(r['context'] for r in add)):
            rr = [r for r in add if r['context'] == ctx]
            loupe['add'][ctx] = rate(sum(1 for r in rr if r[verdict_key] != full[(ctrl, r['target'])]), len(rr))
        loupe['add']['TOUS'] = rate(sum(1 for r in add if r[verdict_key] != full[(ctrl, r['target'])]), len(add))
        for name, key in [('pivots', lambda r: r['context'][len(removed_prefix):]),
                          ('cibles_sensibles', lambda r: r['target'])]:
            agg = {}
            for r in rem:
                k = key(r); a = agg.setdefault(k, [0, 0]); a[1] += 1
                if r[verdict_key] != full[(ctrl, r['target'])]: a[0] += 1
            loupe[name] = {k: rate(a[0], a[1]) for k, a in
                           sorted(agg.items(), key=lambda kv: (-kv[1][0]/kv[1][1], kv[0]))}
        res['par_loupe'][ctrl] = loupe
    # total nommé (deux loupes additionnées, jamais moyennées en silence)
    rem = [r for r in rows if r['context'].startswith(removed_prefix)]
    res['ablation_total_deux_loupes'] = rate(
        sum(1 for r in rem if r[verdict_key] != full[(r['control'], r['target'])]), len(rem))
    add = [r for r in rows if r['context'].startswith('ADD_')]
    res['add_total_deux_loupes'] = {}
    for ctx in sorted(set(r['context'] for r in add)) + ['TOUS']:
        rr = add if ctx == 'TOUS' else [r for r in add if r['context'] == ctx]
        res['add_total_deux_loupes'][ctx] = rate(
            sum(1 for r in rr if r[verdict_key] != full[(r['control'], r['target'])]), len(rr))
    return res, full

out['moteur1'], m1full = analyse_moteur(m1, 'verdict', 'REMOVED_')
out['champion'], chfull = analyse_moteur(ch, 'regime_signature', 'REMOVED_BLOCK_')

# Pivots moteur1 agrégés par bloc-trait (retraits de flux du même trait)
for ctrl in CONTROLS:
    agg = {}
    for flux, d in out['moteur1']['par_loupe'][ctrl]['pivots'].items():
        b = flux_to_bloc.get(flux, flux); a = agg.setdefault(b, [0, 0])
        a[0] += d['changes']; a[1] += d['n']
    out['moteur1']['par_loupe'][ctrl]['pivots_par_bloc'] = {
        k: rate(a[0], a[1]) for k, a in sorted(agg.items(), key=lambda kv: -kv[1][0]/kv[1][1])}

# Paires + interactions vs retraits simples, par loupe
single = {(r['control'], r['target'], r['context'][len('REMOVED_'):]):
          (r['verdict'] != m1full[(r['control'], r['target'])])
          for r in m1 if r['context'].startswith('REMOVED_')}
out['paires'] = {}
for ctrl in CONTROLS + ['total_deux_loupes']:
    rr = pairs if ctrl == 'total_deux_loupes' else [r for r in pairs if r['control'] == ctrl]
    cats = collections.Counter()
    for r in rr:
        s1 = single.get((r['control'], r['target'], r['flux1']), False)
        s2 = single.get((r['control'], r['target'], r['flux2']), False)
        p = r['changed_pair'] == 'True'
        cats['synergie_pure' if p and not s1 and not s2 else
             'annulation' if not p and (s1 or s2) else
             'flip_partage' if p else 'invariant'] += 1
    out['paires'][ctrl] = {**rate(sum(1 for r in rr if r['changed_pair'] == 'True'), len(rr)),
                           'interactions': dict(cats)}

# Katz pilote + significatifs alpha 0.03, par loupe et total
def pf(r, col): return float(r[col]) if r[col] != '' else None
out['katz'] = {}
for ctrl in CONTROLS + ['total_deux_loupes']:
    rr = ch if ctrl == 'total_deux_loupes' else [r for r in ch if r['control'] == ctrl]
    valid = [r for r in rr if pf(r, 'p_maxT_agents28') is not None]
    sig28 = {id(r) for r in valid if pf(r, 'p_maxT_agents28') <= 0.03}
    sig27 = {id(r) for r in valid if pf(r, 'p_maxT_katz27') is not None and pf(r, 'p_maxT_katz27') <= 0.03}
    kp = [r for r in rr if r['driver_agents28'] == 'Katz']
    out['katz'][ctrl] = {
        'n': len(rr), 'valides': len(valid), 'p_manquants': len(rr)-len(valid),
        'pilote_agents28': rate(len(kp), len(rr)),
        'drivers_agents28': dict(collections.Counter(r['driver_agents28'] for r in rr).most_common()),
        'drivers_katz27': dict(collections.Counter(r['driver_katz27'] for r in rr).most_common()),
        'significatifs_alpha003': {'agents28': len(sig28), 'katz27': len(sig27),
            'perdus': len(sig28-sig27), 'gagnes': len(sig27-sig28)},
        'p_moyen_agents28': sum(pf(r, 'p_maxT_agents28') for r in valid)/len(valid) if valid else None,
        'p_moyen_katz27': sum(pf(r, 'p_maxT_katz27') for r in valid if pf(r, 'p_maxT_katz27') is not None) /
                          max(1, sum(1 for r in valid if pf(r, 'p_maxT_katz27') is not None)),
        'retention_min': min((pf(r, 'retention_katz27') for r in rr if pf(r, 'retention_katz27') is not None), default=None)}
    full_rr = [r for r in rr if r['context'] == 'FULL']
    out['katz'][ctrl]['significatifs_full'] = {
        'agents28': [r['target'] for r in full_rr if pf(r, 'p_maxT_agents28') is not None and pf(r, 'p_maxT_agents28') <= 0.03],
        'katz27': [r['target'] for r in full_rr if pf(r, 'p_maxT_katz27') is not None and pf(r, 'p_maxT_katz27') <= 0.03]}

# Concordance moteurs par loupe (FULL) : nul M1 = NULL_CONTRADICTED,
# nul champion = LINEAR_OR_STOCHASTIC_NULL, INSUFFICIENT = indéterminé nommé.
out['concordance'] = {}
for ctrl in CONTROLS:
    agree = dis = indet = 0; detail = {}
    for (c, t), cv in sorted(chfull.items()):
        if c != ctrl: continue
        m1v = m1full[(ctrl, t)]
        if cv == 'INSUFFICIENT_VALID_SURROGATES':
            lecture = 'INDETERMINE'; indet += 1
        else:
            lecture = 'ACCORD' if (m1v != 'NULL_CONTRADICTED') == (cv != 'LINEAR_OR_STOCHASTIC_NULL') else 'DESACCORD'
            agree += lecture == 'ACCORD'; dis += lecture == 'DESACCORD'
        detail[t] = {'moteur1_FULL': m1v, 'champion_FULL': cv, 'lecture': lecture}
    out['concordance'][ctrl] = {'accord': agree, 'desaccord': dis, 'indetermine': indet,
        'taux_hors_indetermine': agree/(agree+dis) if agree+dis else None,
        'desaccords': {t: d for t, d in detail.items() if d['lecture'] == 'DESACCORD'},
        'indetermines': [t for t, d in detail.items() if d['lecture'] == 'INDETERMINE']}

# Focus gelé : métriques R1 + season (pivots, cibles FULL, significatifs FULL)
focus_blocs = ['cap-diameter', 'stem-height', 'stem-width', 'season']
focus_flux = [f for b in focus_blocs for f in blocs[b]]
out['focus_metriques_season'] = {'flux': focus_flux, 'par_loupe': {}}
ch_full_rows = {(r['control'], r['target']): r for r in ch if r['context'] == 'FULL'}
for ctrl in CONTROLS:
    piv = out['moteur1']['par_loupe'][ctrl]['pivots']
    ranked = list(piv.keys())
    out['focus_metriques_season']['par_loupe'][ctrl] = {
        'pivots_moteur1': {f: {**piv[f], 'rang_sur_153': ranked.index(f)+1} for f in focus_flux if f in piv},
        'pivots_bloc_champion': {b: out['champion']['par_loupe'][ctrl]['pivots'][b]
                                 for b in focus_blocs if b in out['champion']['par_loupe'][ctrl]['pivots']},
        'cibles_full_moteur1': {f: m1full[(ctrl, f)] for f in focus_flux if (ctrl, f) in m1full},
        'cibles_full_champion': {f: {'verdict': chfull[(ctrl, f)],
            'p_katz27': pf(ch_full_rows[(ctrl, f)], 'p_maxT_katz27'),
            'p_agents28': pf(ch_full_rows[(ctrl, f)], 'p_maxT_agents28')}
            for f in focus_flux if (ctrl, f) in chfull}}

# Cibles FULL non nulles / significatives, par loupe (listes nommées)
out['full_non_nuls'] = {}
for ctrl in CONTROLS:
    out['full_non_nuls'][ctrl] = {
        'moteur1': {t: v for (c, t), v in sorted(m1full.items()) if c == ctrl and v != 'NULL_CONTRADICTED'},
        'champion': {t: v for (c, t), v in sorted(chfull.items()) if c == ctrl and v != 'LINEAR_OR_STOCHASTIC_NULL'}}

(ROOT/'analyse_resultats.json').write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8')
def pct(d): return f"{d['changes']}/{d['n']} = {100*d['taux']:.1f} %"
print('comptes', out['comptes'], 'checkpoints', out['checkpoints'])
for ctrl in CONTROLS:
    m, c = out['moteur1']['par_loupe'][ctrl], out['champion']['par_loupe'][ctrl]
    print(f"\n== loupe {ctrl} ==")
    print(' M1 FULL', m['full_verdicts'], '| ablation', pct(m['ablation']),
          '| ADD_ALL', pct(m['add']['ADD_ALL']), '| add tous', pct(m['add']['TOUS']))
    print(' M1 transitions', m['transitions_ablation'])
    print(' M1 top pivots flux', [(k, pct(v)) for k, v in list(m['pivots'].items())[:8]])
    print(' M1 top pivots bloc', [(k, pct(v)) for k, v in list(m['pivots_par_bloc'].items())[:8]])
    print(' M1 cibles sensibles top', [(k, pct(v)) for k, v in list(m['cibles_sensibles'].items())[:5]],
          'bas', [(k, pct(v)) for k, v in list(m['cibles_sensibles'].items())[-3:]])
    print(' CH FULL', c['full_verdicts'], '| ablation bloc', pct(c['ablation']),
          '| ADD_ALL', pct(c['add']['ADD_ALL']), '| add tous', pct(c['add']['TOUS']))
    print(' CH transitions', c['transitions_ablation'])
    print(' CH top pivots bloc', [(k, pct(v)) for k, v in list(c['pivots'].items())[:8]])
    print(' paires', pct(out['paires'][ctrl]), out['paires'][ctrl]['interactions'])
    k = out['katz'][ctrl]
    print(' Katz pilote', pct(k['pilote_agents28']), 'valides', k['valides'], 'manquants', k['p_manquants'],
          'sig', k['significatifs_alpha003'], 'sigFULL', k['significatifs_full'],
          'p moy', round(k['p_moyen_agents28'],3), round(k['p_moyen_katz27'],3))
    cc = out['concordance'][ctrl]
    print(' concordance', cc['accord'], cc['desaccord'], cc['indetermine'],
          f"{100*cc['taux_hors_indetermine']:.1f} %" if cc['taux_hors_indetermine'] else None)
print('\ntotaux deux loupes M1 ablation', pct(out['moteur1']['ablation_total_deux_loupes']),
      'CH ablation', pct(out['champion']['ablation_total_deux_loupes']),
      'paires', pct(out['paires']['total_deux_loupes']))
print('focus pivots class', {k: (pct(v), v['rang_sur_153']) for k,v in out['focus_metriques_season']['par_loupe']['class']['pivots_moteur1'].items()})
print('focus cibles FULL M1 class', out['focus_metriques_season']['par_loupe']['class']['cibles_full_moteur1'])
print('focus cibles FULL CH class', out['focus_metriques_season']['par_loupe']['class']['cibles_full_champion'])
print('focus bloc champion class', {k: pct(v) for k,v in out['focus_metriques_season']['par_loupe']['class']['pivots_bloc_champion'].items()})
print('focus bloc champion family', {k: pct(v) for k,v in out['focus_metriques_season']['par_loupe']['family']['pivots_bloc_champion'].items()})
