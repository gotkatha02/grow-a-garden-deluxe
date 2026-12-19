#!/usr/bin/env python3
"""Check data/build_th.json against the socket rules in BUILD_TH.md.

Checks every recommended build: sockets per move, at most 1 reshape gem per move, no gem twice on one hero,
every gem's tag needs met by the move, unique items exist, and the skill is affordable at least every 4 rounds
(basic gain + 10 for being hit per round). Talent tree (ผังพรสวรรค์): 10 points, branch nodes in order, at most one heart,
and each heart only on heroes it can work for. Then counts how many heroes use each gem, item and heart.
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

def costs(build):
    e = lambda names: sum(gems[n]['load'] for n in names if isinstance(gems[n]['load'], int))
    tp = lambda names: sum(int(gems[n]['load'][2:]) for n in names if isinstance(gems[n]['load'], str))
    g, item = build['gems'], build.get('unique')
    gain = max(0, 20 - e(g.get('basic', [])))
    if item in ITEM_BASIC_CAP: gain = min(gain, ITEM_BASIC_CAP[item])
    return {'basic_gain': gain, 'skill_cost': 30 + e(g.get('skill', [])) + ITEM_SKILL.get(item, 0),
            'ult_tp': 3 + tp(g.get('ult', [])), 'ult_energy': e(g.get('ult', []))}

TREE = D['talent_tree']
BRANCH = {b['name']: b for b in TREE['branches']}

def ally_support(h):
    return any(set(m['types']) & {'ฮีล', 'โล่', 'บัฟ'} and set(m['targets']) & {'เพื่อน', 'ทีม'} for m in h['moves'].values())

def applies_wounds(h, b):
    return any('ฝังแผล' in m['flags'] for m in h['moves'].values()) or any('ฝังแผล' in g for g in b['gems'].values())

# tree.html copies these rules in heartWhy() for the tree viewer: change both together.
def heart_ok(heart, h, b):
    gems_all = {n for g in b['gems'].values() for n in g}
    item = b.get('unique')
    return {
        'เขี้ยว': any('ตี' in m['types'] for m in h['moves'].values()),
        'พิษ': applies_wounds(h, b) and item != 'แผลไม่ปิด',
        'ไล่ล่า': h.get('followup') or bool(gems_all & {'รับไม้', 'ตีรัว'}) or item == 'เงาตามติด',
        'ไม้ตาย': bool(set(h['moves']['ult']['types']) & {'ตี', 'ฮีล', 'โล่', 'บัฟ'}),
        'ผู้ช่วย': ally_support(h) and item != 'นาฬิกาเดินกลับ',
        'ภูผา': item != 'ตราล่อเป้า',
    }[heart]

def tree_skill_delta(h, b):
    t = b.get('tree') or {}
    d = 10 if t.get('heart') == 'ไล่ล่า' else 0
    s = h['moves']['skill']
    if t.get('nodes', {}).get('ผู้ช่วย', 0) >= 4 and set(s['targets']) & {'เพื่อน', 'ทีม'}: d -= 5
    return d

HIT_ENERGY = 10  # a hero is hit about once a round

def basics_between_skills(c):
    return -(-c['skill_cost'] // (c['basic_gain'] + HIT_ENERGY))

errors, use_g, use_u, use_heart, use_branch = [], Counter(), Counter(), Counter(), Counter()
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
    c = costs(b)
    c['skill_cost'] = max(10, c['skill_cost'] + tree_skill_delta(h, b))
    if not b.get('skill_rare') and basics_between_skills(c) > 3:
        errors.append(f'{hid}: skill {c["skill_cost"]} needs {basics_between_skills(c)} basics in between (gain {c["basic_gain"]})')
    u = b.get('unique')
    if u:
        if u not in uniques: errors.append(f'{hid}: unknown unique {u}')
        else: use_u[u] += 1
    t = b.get('tree')
    if not t:
        errors.append(f'{hid}: no talent tree')
    else:
        nodes, heart = t['nodes'], t.get('heart')
        for br, n in nodes.items():
            if br not in BRANCH: errors.append(f'{hid}: unknown branch {br}')
            elif not 0 < n <= len(BRANCH[br]['nodes']): errors.append(f'{hid}: {br} has {n} nodes')
            else: use_branch[br] += 1
        spent = sum(nodes.values()) * TREE['node_cost'] + (TREE['heart_cost'] if heart else 0)
        if spent != TREE['points']: errors.append(f'{hid}: tree spends {spent} of {TREE["points"]} points')
        if heart:
            if heart not in BRANCH: errors.append(f'{hid}: unknown heart branch {heart}')
            elif nodes.get(heart, 0) != len(BRANCH[heart]['nodes']): errors.append(f'{hid}: heart {heart} without nodes 1-4')
            elif not heart_ok(heart, h, b): errors.append(f'{hid}: heart {BRANCH[heart]["heart"]["name"]} cannot work for this build')
            else: use_heart[heart] += 1
missing = [h for h in heroes if h not in D['builds']]

if '--md' in sys.argv:
    order = ['ขบวนการ', 'แผล', 'ส่งไม้', 'ทุบเกราะ', 'มงกุฎ', 'รับแทน']
    for line in order:
        print(f'### สาย{line}\n')
        for hid, b in D['builds'].items():
            h = heroes[hid]
            if h['lines'][0] != line: continue
            c, parts = costs(b), []
            delta = tree_skill_delta(h, b)
            c['skill_cost'] = max(10, c['skill_cost'] + delta)
            for slot in ('basic', 'skill', 'ult'):
                names = b['gems'].get(slot, [])
                if not names: continue
                txt = ' + '.join(n + (' ★' if gems[n]['line'] in h['lines'] and gems[n]['line'] != 'ขบวนการ' else '') for n in names)
                if slot == 'skill':
                    incl = [w for w, on in (('ไอเทม', b.get('unique') in ITEM_SKILL), ('ผัง', delta != 0)) if on]
                    txt += f' (สกิลใช้ {c["skill_cost"]}' + (' รวม' + 'และ'.join(incl) if incl else '') + ')'
                if slot == 'basic' and c['basic_gain'] != 20: txt += f' (ตีธรรมดาได้พลังงาน {c["basic_gain"]})'
                if slot == 'ult' and (c['ult_tp'] != 3 or c['ult_energy']):
                    extra = [f'แต้มทีม {c["ult_tp"]}'] if c['ult_tp'] != 3 else []
                    if c['ult_energy']: extra.append(f'พลังงาน {c["ult_energy"]}')
                    txt += f' ({" ".join(extra)})'
                parts.append(f'{SLOT_TH[slot]}: {txt}')
            if b.get('unique'): parts.append(f'ไอเทม: {b["unique"]}')
            t = b.get('tree')
            if t:
                heart = t.get('heart')
                bits = [f'{heart} (หัวใจ {BRANCH[heart]["heart"]["name"]})'] if heart else []
                bits += [f'{br} 1–{n}' if n > 1 else f'{br} 1' for br, n in t['nodes'].items() if br != heart]
                parts.append('ผัง: ' + ' + '.join(bits) + ('' if heart else ' (ไม่เปิดหัวใจ)'))
            print(f'**{h["name"]}** · ' + ' · '.join(parts) + '\n')
            print(f'- เล่น: {b["play"]}\n')
    sys.exit(0)

print('builds:', len(D['builds']), 'of', len(heroes), 'heroes', '| missing:', missing or 'none')
print('rule errors:', len(errors))
for e in errors: print('  ', e)
low = sorted((use_g[n], n) for n in gems if use_g[n] < 2)
print('gems used by fewer than 2 heroes:', [f'{n} ({c})' + (' squad-only' if n in SQUAD_ONLY else '') for c, n in low] or 'none')
print('unused unique items:', [u for u in uniques if not use_u[u]] or 'none')
print('hearts:', ' · '.join(f'{BRANCH[b]["heart"]["name"]} {use_heart[b]}' for b in BRANCH), '| no heart:', sum(1 for b in D['builds'].values() if b.get('tree') and not b['tree'].get('heart')))
low_h = [BRANCH[b]['heart']['name'] for b in BRANCH if use_heart[b] < 2]
print('hearts used by fewer than 2 heroes:', low_h or 'none', '| branches nobody takes:', [b for b in BRANCH if not use_branch[b]] or 'none')
print('gem uses:', ' · '.join(f'{n} {use_g[n]}' for n in gems))
print('item uses:', ' · '.join(f'{n} {use_u[n]}' for n in uniques))
sys.exit(1 if errors or missing else 0)
