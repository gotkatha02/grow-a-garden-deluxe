#!/usr/bin/env python3
"""Check data/build_th.json against the socket rules in BUILD_TH.md.

Checks every recommended build: sockets per move, at most 1 reshape gem per move, no gem twice on one hero,
every gem's tag needs met by the move, unique items exist, and the skill is affordable at least every 4 rounds
(basic gain + 10 for being hit per round, counting the talent tree). Talent tree (ผังพรสวรรค์แบบใย, made by
tools/make_tree.py): every build spends exactly 40 points on nodes joined to its own role start, never through another
role's start, at most 2 keystones, each keystone only on heroes it can work for. Then counts how many heroes use each
gem, item, keystone and notable.
Usage: python3 tools/check_build.py [--md]   (--md prints the build list as markdown)
"""
import json, sys, os
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, 'data', 'build_th.json'), encoding='utf-8'))
heroes = {h['id']: h for h in D['heroes']}
gems = {g['name']: g for g in D['gems']}
uniques = {u['name']: u for u in D['uniques']}
SLOT_TH = {'basic': 'ตีธรรมดา', 'skill': 'สกิล', 'ult': 'อัลติ'}
SQUAD_ONLY = {g['name'] for g in D['gems'] if 'สมาชิกขบวนการ' in g['needs']}

def need_ok(need, hero, slot, move, slot_gems):
    t, tg, fl = set(move['types']), set(move['targets']), set(move['flags'])
    multi = {'ข้าง', 'ทุกตัว', 'เด้ง'}
    return {
        'ตี': 'ตี' in t,
        'เป้าเดี่ยวหรือข้าง': bool(tg & {'เดี่ยว', 'ข้าง'}) and not tg & {'ทุกตัว', 'เด้ง'},
        'เป้าข้างหรือทุกตัว': bool(tg & {'ข้าง', 'ทุกตัว'}),
        'เป้าเดี่ยว': 'เดี่ยว' in tg and not tg & multi,
        'ช่วยเพื่อน': bool(t & {'ฮีล', 'โล่', 'บัฟ'}),
        'เป้าเพื่อน': 'เพื่อน' in tg,
        'ฮีล': 'ฮีล' in t,
        'โล่': 'โล่' in t,
        'โล่หรือฮีล': bool(t & {'โล่', 'ฮีล'}),
        'โล่หรือยั่ว': bool(t & {'โล่', 'ยั่ว'}) or 'ล่อเป้า' in slot_gems,
        'ฝังแผล': 'ฝังแผล' in fl or 'ฝังแผล' in slot_gems,
        'เก็บเกี่ยว': 'เก็บเกี่ยว' in fl or 'เก็บเกี่ยว' in slot_gems,
        'สกิล': slot == 'skill',
        'อัลติ': slot == 'ult',
        'ตีธรรมดา': slot == 'basic',
        'สกิลหรืออัลติ': slot in ('skill', 'ult'),
        'มีเกจความแค้น': hero['grudge'],
        'สมาชิกขบวนการ': hero['squad'],
    }[need]

ITEM_SKILL = {'เงาตามติด': 20}     # unique items that change energy: skill cost +X
ITEM_BASIC_CAP = {'กลองสัญญาณ': 10}  # basic attack gives at most X energy

def costs(build, tree_gain=0):
    e = lambda names: sum(gems[n]['load'] for n in names if isinstance(gems[n]['load'], int))
    tp = lambda names: sum(int(gems[n]['load'][2:]) for n in names if isinstance(gems[n]['load'], str))
    g, item = build['gems'], build.get('unique')
    gain = max(0, 20 - e(g.get('basic', []))) + tree_gain
    if item in ITEM_BASIC_CAP: gain = min(gain, ITEM_BASIC_CAP[item])
    return {'basic_gain': gain, 'skill_cost': 30 + e(g.get('skill', [])) + ITEM_SKILL.get(item, 0),
            'ult_tp': 3 + tp(g.get('ult', [])), 'ult_energy': e(g.get('ult', []))}

TREE = D['talent_tree']
NODE = {n['id']: n for n in TREE['nodes']}
ADJ = {i: set() for i in NODE}
for a, b in TREE['edges']: ADJ[a].add(b); ADJ[b].add(a)
START = {s['role']: s['node'] for s in TREE['starts']}
REGION_TH = {r['id']: r['name'] for r in TREE['regions']}

def ally_support(h):
    return any(set(m['types']) & {'ฮีล', 'โล่', 'บัฟ'} and set(m['targets']) & {'เพื่อน', 'ทีม'} for m in h['moves'].values())

def applies_wounds(h, b):
    return any('ฝังแผล' in m['flags'] for m in h['moves'].values()) or any('ฝังแผล' in g for g in b['gems'].values())

# tree.html copies these rules in keyWhy() for the tree viewer: change both together.
def key_ok(needs, h, b):
    gems_all = {n for g in b['gems'].values() for n in g}
    item, mv = b.get('unique'), h['moves'].values()
    return {
        'hit': any('ตี' in m['types'] for m in mv),
        'wound': applies_wounds(h, b) and item != 'แผลไม่ปิด',
        'follow': h.get('followup') or bool(gems_all & {'รับไม้', 'ตีรัว'}) or item == 'เงาตามติด',
        'single': any('ตี' in m['types'] and 'เดี่ยว' in m['targets'] for m in mv),
        'ult': bool(set(h['moves']['ult']['types']) & {'ตี', 'ฮีล', 'โล่', 'บัฟ'}),
        'basic_hit': 'ตี' in h['moves']['basic']['types'] and item != 'กลองสัญญาณ',
        'ally': ally_support(h) and item != 'นาฬิกาเดินกลับ',
        'ally_any': ally_support(h),
        'no_taunt_item': item != 'ตราล่อเป้า',
        'none': True,
    }[needs]

def stat_sum(ids, label):
    """Sum of '<label> +N' / '<label> −N' over the given nodes."""
    tot = 0
    for i in ids:
        for st in NODE[i].get('stats', []):
            if st.startswith(label + ' '):
                v = st[len(label) + 1:].rstrip('%')
                tot += int(v[1:]) * (-1 if v[0] in '−-' else 1)
    return tot

def tree_energy(h, b):
    """(skill cost change, basic attack energy change) from the talent tree."""
    t = b.get('tree') or {}
    ids = t.get('nodes', [])
    names = {NODE[k]['name'] for k in t.get('keys', [])}
    skill = 10 if 'ตามไม่ลดละ' in names else 0
    if set(h['moves']['skill']['targets']) & {'เพื่อน', 'ทีม'}: skill += stat_sum(ids, 'ท่าที่ใส่เพื่อนใช้พลังงาน')
    gain = stat_sum(ids, 'ตีธรรมดาได้พลังงาน') + (15 if 'เก็บแรง' in names else 0)
    return skill, gain

def check_tree(hid, h, b, errors):
    t = b.get('tree')
    if not t: errors.append(f'{hid}: no talent tree'); return
    start = START.get(h.get('start'))
    if not start: errors.append(f'{hid}: no role start for {h.get("start")}'); return
    ids = t['nodes']
    bad = [i for i in ids if i not in NODE]
    if bad: errors.append(f'{hid}: unknown nodes {bad}'); return
    if len(set(ids)) != len(ids): errors.append(f'{hid}: a node twice')
    if len(ids) != TREE['points']: errors.append(f'{hid}: tree spends {len(ids)} of {TREE["points"]} points')
    if any(NODE[i]['kind'] == 'start' for i in ids): errors.append(f'{hid}: passes through a role start')
    seen, q = {start}, [start]
    while q:
        u = q.pop()
        for v in ADJ[u]:
            if v in ids and v not in seen: seen.add(v); q.append(v)
    cut = [i for i in ids if i not in seen]
    if cut: errors.append(f'{hid}: nodes not joined to the start: {cut[:4]}')
    keys = [i for i in ids if NODE[i]['kind'] == 'key']
    if sorted(keys) != sorted(t.get('keys', [])): errors.append(f'{hid}: keys list does not match the nodes')
    if len(keys) > TREE['max_keys']: errors.append(f'{hid}: {len(keys)} keystones')
    for k in keys:
        if not key_ok(NODE[k]['needs'], h, b): errors.append(f'{hid}: keystone {NODE[k]["name"]} cannot work for this build')

HIT_ENERGY = 5   # a hero is hit about once a round; +5 energy per hit (owner 2026-12-20)

def basics_between_skills(c):
    return -(-c['skill_cost'] // (c['basic_gain'] + HIT_ENERGY))

errors, use_g, use_u, use_key, use_not = [], Counter(), Counter(), Counter(), Counter()
for hid, b in D['builds'].items():
    if hid not in heroes:
        errors.append(f'{hid}: no such hero'); continue
    h, seen = heroes[hid], set()
    for slot, names in b['gems'].items():
        if len(names) > D['sockets'][slot]:
            errors.append(f'{hid} {slot}: {len(names)} gems, sockets {D["sockets"][slot]}')
        if sum(1 for n in names if gems.get(n, {}).get('kind') == 'reshape') > 1:
            errors.append(f'{hid} {slot}: more than 1 reshape gem')
        for n in names:
            if n not in gems:
                errors.append(f'{hid} {slot}: unknown gem {n}'); continue
            if n in seen:
                errors.append(f'{hid}: gem {n} used twice')
            seen.add(n); use_g[n] += 1
            for need in gems[n]['needs']:
                if not need_ok(need, h, slot, h['moves'][slot], names):
                    errors.append(f'{hid} {slot}: {n} needs {need}')
    t_skill, t_gain = tree_energy(h, b)
    c = costs(b, t_gain)
    c['skill_cost'] = max(10, c['skill_cost'] + t_skill)
    if not b.get('skill_rare') and basics_between_skills(c) > 3:
        errors.append(f'{hid}: skill {c["skill_cost"]} needs {basics_between_skills(c)} basics in between (gain {c["basic_gain"]})')
    u = b.get('unique')
    if u:
        if u not in uniques: errors.append(f'{hid}: unknown unique {u}')
        else: use_u[u] += 1
    check_tree(hid, h, b, errors)
    for i in (b.get('tree') or {}).get('nodes', []):
        if i in NODE and NODE[i]['kind'] == 'key': use_key[i] += 1
        if i in NODE and NODE[i]['kind'] == 'notable': use_not[i] += 1
missing = [h for h in heroes if h not in D['builds']]

if '--md' in sys.argv:
    order = ['ขบวนการ', 'แผล', 'ส่งไม้', 'ทุบเกราะ', 'มงกุฎ', 'รับแทน']
    for line in order:
        print(f'### สาย{line}\n')
        for hid, b in D['builds'].items():
            h = heroes[hid]
            if h['lines'][0] != line: continue
            delta, t_gain = tree_energy(h, b)
            c, parts = costs(b, t_gain), []
            c['skill_cost'] = max(10, c['skill_cost'] + delta)
            for slot in ('basic', 'skill', 'ult'):
                names = b['gems'].get(slot, [])
                if not names: continue
                txt = ' + '.join(n + (' ★' if gems[n]['line'] in h['lines'] and gems[n]['line'] != 'ขบวนการ' else '') for n in names)
                if slot == 'skill':
                    incl = [w for w, on in (('ไอเทม', b.get('unique') in ITEM_SKILL), ('ผัง', delta != 0)) if on]
                    txt += f' (สกิลใช้ {c["skill_cost"]}' + (' รวม' + 'และ'.join(incl) if incl else '') + ')'
                if slot == 'basic' and c['basic_gain'] != 20: txt += f' (ตีธรรมดาได้พลังงาน {c["basic_gain"]}' + (' รวมผัง' if t_gain else '') + ')'
                if slot == 'ult' and (c['ult_tp'] != 3 or c['ult_energy']):
                    extra = [f'แต้มทีม {c["ult_tp"]}'] if c['ult_tp'] != 3 else []
                    if c['ult_energy']: extra.append(f'พลังงาน {c["ult_energy"]}')
                    txt += f' ({" ".join(extra)})'
                parts.append(f'{SLOT_TH[slot]}: {txt}')
            if b.get('unique'): parts.append(f'ไอเทม: {b["unique"]}')
            t = b.get('tree')
            if t:
                ks = [NODE[k]['name'] for k in t['keys']]
                ns = [NODE[i]['name'] for i in t['nodes'] if NODE[i]['kind'] == 'notable']
                reg = Counter(NODE[i].get('region') or 'ทางเชื่อม' for i in t['nodes'])
                where = ' '.join(f'{REGION_TH.get(r, r)} {n}' for r, n in reg.most_common())
                parts.append(f'ผัง (เริ่ม{h["start"]}): ' + ('จุดหลัก ' + ' + '.join(ks) if ks else 'ไม่ลงจุดหลัก')
                             + f' · จุดเด่น {len(ns)} อัน: ' + ' '.join(ns) + f' · แต้มอยู่ที่ {where}')
            print(f'**{h["name"]}** · ' + ' · '.join(parts) + '\n')
            print(f'- เล่น: {b["play"]}\n')
    sys.exit(0)

print('builds:', len(D['builds']), 'of', len(heroes), 'heroes', '| missing:', missing or 'none')
print('rule errors:', len(errors))
for e in errors: print('  ', e)
low = sorted((use_g[n], n) for n in gems if use_g[n] < 2)
print('gems used by fewer than 2 heroes:', [f'{n} ({c})' + (' squad-only' if n in SQUAD_ONLY else '') for c, n in low] or 'none')
print('unused unique items:', [u for u in uniques if not use_u[u]] or 'none')
KEYS = [i for i in NODE if NODE[i]['kind'] == 'key']
print('keystones:', ' · '.join(f'{NODE[k]["name"]} {use_key[k]}' for k in KEYS), '| no keystone:', sum(1 for b in D['builds'].values() if b.get('tree') and not b['tree'].get('keys')))
print('keystones used by fewer than 2 heroes:', [NODE[k]['name'] for k in KEYS if use_key[k] < 2] or 'none',
      '| notables nobody takes:', [NODE[i]['name'] for i in NODE if NODE[i]['kind'] == 'notable' and not use_not[i]] or 'none')
print('gem uses:', ' · '.join(f'{n} {use_g[n]}' for n in gems))
print('item uses:', ' · '.join(f'{n} {use_u[n]}' for n in uniques))
sys.exit(1 if errors or missing else 0)
