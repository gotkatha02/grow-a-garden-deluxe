#!/usr/bin/env python3
"""skills.html must judge builds exactly like tools/check_build.py.

Serves the repo, opens skills.html in headless Chrome and compares, for the 35 recommended builds and 400 random ones:
which sockets break a rule, skill cost, basic attack energy, ult team points and energy, the 'skill needs more than
3 basics' warning, and keystones of the recommended tree that stop working. Run after changing either file.
Usage: python3 tools/test_skills_page.py
"""
import contextlib, io, os, random, socket, subprocess, sys, time, types
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_p = os.path.join(ROOT, 'tools', 'check_build.py'); _ns = {'__file__': _p, '__name__': 'cb'}
with contextlib.redirect_stdout(io.StringIO()):
    try: exec(compile(open(_p, encoding='utf-8').read(), _p, 'exec'), _ns)   # runs the checker once; reuse its functions
    except SystemExit: pass
C = types.SimpleNamespace(**_ns)
D, SL = C.D, ['basic', 'skill', 'ult']

def py_check(hid, b, tree):
    h, seen, bad = C.heroes[hid], set(), set()
    for slot in SL:
        names, reshape = [n for n in b['gems'][slot] if n], 0
        for i, n in enumerate(b['gems'][slot]):
            if not n: continue
            g, err = C.gems[n], False
            if g['kind'] == 'reshape':
                reshape += 1; err |= reshape > 1
            err |= n in seen; seen.add(n)
            err |= any(not C.need_ok(nd, h, slot, h['moves'][slot], names) for nd in g['needs'])
            if err: bad.add(f'{slot}:{i}')
    full = {'gems': {s: [n for n in b['gems'][s] if n] for s in SL}, 'unique': b['unique'], 'tree': D['builds'][hid].get('tree')}
    ts, tg = C.tree_energy(h, full) if tree else (0, 0)
    c = C.costs(full, tg); c['skill_cost'] = max(10, c['skill_cost'] + ts)
    keys_bad = [k for k in (full['tree'] or {}).get('keys', []) if tree and not C.key_ok(C.NODE[k]['needs'], h, full)]
    low = -(-c['skill_cost'] // (c['basic_gain'] + C.HIT_ENERGY)) > 3 and not D['builds'][hid].get('skill_rare')
    return (sorted(bad), c['skill_cost'], c['basic_gain'], c['ult_tp'], c['ult_energy'], len(keys_bad), low)

def main():
    random.seed(7)
    gn, un = [g['name'] for g in D['gems']], [None] + [u['name'] for u in D['uniques']]
    cases = []
    for hid, r in D['builds'].items():
        cases.append((hid, {'gems': {s: (r['gems'].get(s, []) + [None] * 3)[:D['sockets'][s]] for s in SL}, 'unique': r.get('unique')}, True))
    for _ in range(400):
        cases.append((random.choice(list(D['builds'])), {'gems': {s: [random.choice(gn + [None, None]) for _ in range(D['sockets'][s])] for s in SL},
                      'unique': random.choice(un)}, random.random() < .7))
    with socket.socket() as so: so.bind(('127.0.0.1', 0)); port = so.getsockname()[1]
    srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1'], cwd=ROOT,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        time.sleep(1)
        with sync_playwright() as p:
            br = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
            pg, errs = br.new_page(), []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(f'http://127.0.0.1:{port}/skills.html'); pg.wait_for_function('window.__skills')
            res = pg.evaluate('cs => cs.map(([h,b,t]) => window.__skills.check(h,b,t))', [list(c) for c in cases])
            br.close()
    finally:
        srv.terminate()
    bad = 0
    for (hid, b, t), r in zip(cases, res):
        page = (sorted(r['sock']), r['skill'], r['gain'], r['tp'], r['ue'], sum(x.startswith('จุดหลัก') for x in r['list']),
                any(x.startswith('พลังงานไม่พอ') for x in r['list']))
        py = py_check(hid, b, t)
        if page != py:
            bad += 1
            if bad <= 5: print('MISMATCH', hid, b, 'tree' if t else 'no tree', '\n  page', page, '\n  check_build', py)
    print(f'{len(cases)} builds, {bad} mismatches, page errors: {errs or "none"}')
    sys.exit(1 if bad or errs else 0)

if __name__ == '__main__':
    main()
