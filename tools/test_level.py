#!/usr/bin/env python3
"""Test hero levels (js/level.js): the EXP curve and caps, the level sheet in home.html (EXP books, ascension), locked gem
sockets and tree points by level, a battle win giving EXP to the team and a reward to the inbox, and home.html taking the
inbox into its bag. Run from the repo: python3 tools/test_level.py  (needs Playwright + Chrome)."""
import http.server, os, socketserver, sys, threading
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def main():
    os.chdir(ROOT)
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.TCPServer(('127.0.0.1', 0), QuietHandler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{srv.server_address[1]}/'
    fails = []
    def ok(cond, what):
        if not cond:
            fails.append(what)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = br.new_page(viewport={'width': 844, 'height': 390})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(base + 'home.html'); pg.evaluate('localStorage.clear()'); pg.reload()
        pg.wait_for_function('window.__home && window.BC && BC.H && window.LV')
        # the curve: Lv 1 needs 61, the cap stops levels, the bar keeps at most one level's EXP, ascension levels up the rest
        m = pg.evaluate("""() => { const r = {}; r.need1 = LV.need(1); r.cap0 = LV.cap(0); r.cap6 = LV.cap(6);
          const g = LV.gain('tester', 1e6); r.lv = g.lv; r.lost = g.lost > 0; r.exp = LV.get('tester').exp; r.full = LV.need(20);
          r.room = LV.room('tester'); r.asc = LV.ascend('tester'); r.after = LV.get('tester'); r.pts = LV.pts('tester'); r.keys = LV.keys('tester');
          r.socks = LV.socks('tester'); r.mul = +LV.mul('tester').toFixed(3); return r; }""")
        ok(m['need1'] == 61, f"need(1) = {m['need1']}, wanted 61")
        ok(m['cap0'] == 20 and m['cap6'] == 80, 'caps 20 … 80')
        ok(m['lv'] == 20 and m['lost'] and m['exp'] == m['full'], f"a huge gain stops at Lv 20 with a full bar: {m}")
        ok(m['room'] == 0 and m['asc'] and m['after']['asc'] == 1 and m['after']['lv'] == 21, f"ascension 1 levels the stored EXP up: {m['after']}")
        ok(m['pts'] == 10 and m['keys'] == 0 and m['socks'] == {'basic': 1, 'skill': 1, 'ult': 0}, f"Lv 21 asc 1: 10 points, no keystone, basic socket: {m}")
        ok(abs(m['mul'] - (1 + .025 * 20) * 1.04) < 1e-3, f"stat multiplier {m['mul']}")
        # daily stages: 3 paid wins a day per kind, the 4th gives EXP only; the inbox gets the 3 rewards
        d = pg.evaluate("""() => { const r = []; for (let k = 0; k < 4; k++) { const w = LV.win(['tester'], 'd-stone-1', false); r.push([w.capped, w.left, Object.keys(w.rw).length]); }
          const inbox = JSON.parse(localStorage.getItem('bugsquad_lv_v1')).inbox.filter(x => x.zone === 'd-stone-1').length, got = LV.takeInbox();
          return { r, left: LV.dailyLeft('stone'), exp: LV.dailyLeft('exp'), inbox, stone: got && got.stone }; }""")
        ok(d['r'][2] == [False, 0, 2] and d['r'][3] == [True, 0, 0] and d['left'] == 0 and d['exp'] == 3 and d['inbox'] == 3 and d['stone'] == 3,
           f'daily limit: {d}')
        # home: a fresh hero is Lv 1, its basic socket is locked, the tree has no points
        pg.evaluate("location.hash='#hero-scorpion'"); pg.wait_for_timeout(250)
        ok('Lv. 1/20' in pg.inner_text('.lvbtn'), 'hero page shows Lv. 1/20')
        pg.click('[data-act=heroTab][data-v=gems]'); pg.wait_for_timeout(150)
        ok(pg.query_selector('.sk2.lk') is not None, 'locked gem socket shown')
        ok(pg.query_selector('[data-act=gemPick][data-v="scorpion|basic|0"]') is None or 'lk' in (pg.get_attribute('[data-act=gemPick][data-v="scorpion|basic|0"]', 'class') or ''), 'basic socket not open at ascension 0')
        why = pg.evaluate("""() => { const h = BC.H.scorpion, b = { gems: { basic: [], skill: [], ult: [] }, unique: null, tree: [] };
          const n = BC.ADJ[BC.startOf(h)][0]; return BC.planNode(h, b, [], n).why; }""")
        ok('แต้มไม่พอ' in why, f'Lv 1 cannot take a tree point: "{why}"')
        # the level sheet: books up to the cap, then ascension opens the basic socket
        pg.click('.lvbtn'); pg.wait_for_timeout(150)
        ok(pg.query_selector('#hlp:not([hidden]) .lvs') is not None, 'level sheet opens')
        mat0 = pg.evaluate('__home().mat')
        pg.click('[data-act=lvBook][data-v="scorpion|exp1"]'); pg.wait_for_timeout(100)
        ok(pg.evaluate("LV.get('scorpion').lv") > 1 and pg.evaluate('__home().mat').get('exp1') == mat0['exp1'] - 1, 'a small EXP book levels up and is used up')
        pg.click('[data-act=lvFill]'); pg.wait_for_timeout(150)
        ok(pg.evaluate("LV.get('scorpion').lv") == 20, 'fill takes the hero to the cap')
        pg.click('[data-act=lvAsc]'); pg.wait_for_timeout(150)
        r = pg.evaluate("LV.get('scorpion')")
        ok(r['asc'] == 1, f'ascension 1 done: {r}')
        pg.click('[data-act=hlpClose]'); pg.wait_for_timeout(100)
        pg.click('[data-act=heroTab][data-v=gems]'); pg.wait_for_timeout(150)
        cls = pg.get_attribute('[data-act=gemPick][data-v="scorpion|basic|0"]', 'class') or ''
        ok('lk' not in cls, 'basic socket open after ascension 1')
        # battle: owl witch alone wins 1-1 at Lv 1 → EXP + an inbox reward; the battle build is cut to the level
        mat1, coin1 = pg.evaluate('__home().mat'), pg.evaluate('__home().player.coin')
        pg.goto(base + 'index.html?team=owl_witch&zone=1-1&new=1'); pg.wait_for_timeout(2500)
        bld = pg.evaluate("({tree: __BLD.owl_witch.tree.length, pts: LV.pts('owl_witch'), basic: __BLD.owl_witch.list.basic.length, ult: __BLD.owl_witch.list.ult.length})")
        ok(bld['tree'] == bld['pts'] == 0 and bld['basic'] == 0 and bld['ult'] == 0, f'Lv 1 battle build has no tree, basic or ult gems: {bld}')
        pg.evaluate("document.getElementById('bFast').classList.contains('on')||document.getElementById('bFast').click()")
        pg.evaluate("document.getElementById('bAuto').classList.contains('on')||document.getElementById('bAuto').click()")
        pg.evaluate('__B.BT.spd=8')
        res = ''
        for _ in range(900):
            pg.wait_for_timeout(150)
            res = pg.evaluate("document.getElementById('resv')&&!document.getElementById('resv').hidden?document.querySelector('#resv .big').textContent:''")
            if res:
                break
        ok(res == 'ชนะ!', f'owl witch wins 1-1 at Lv 1 (got "{res}")')
        if res:
            ow = pg.evaluate("LV.get('owl_witch')")
            ok(ow['lv'] >= 5, f'400 EXP takes Lv 1 to Lv 5: {ow}')
            ok(pg.query_selector('#resv .lvb.up') is not None and pg.query_selector('#resv .rwd') is not None, 'result shows the level-up and the reward')
            inbox = pg.evaluate("JSON.parse(localStorage.getItem('bugsquad_lv_v1')).inbox")
            ok(len(inbox) == 1 and inbox[0].get('first') and inbox[0].get('coin') == 2000, f'first-win reward in the inbox: {inbox}')
            pg.goto(base + 'home.html'); pg.wait_for_function('window.__home && window.LV'); pg.wait_for_timeout(300)
            m2, coin2 = pg.evaluate('__home().mat'), pg.evaluate('__home().player.coin')
            ok(m2.get('exp1') == mat1.get('exp1', 0) + 5 and coin2 == coin1 + 2000, f'home got 5 small EXP books and 2,000 coins: {mat1} → {m2}, {coin1} → {coin2}')
            left = pg.evaluate("JSON.parse(localStorage.getItem('bugsquad_lv_v1')).inbox.length")
            ok(left == 0, 'home took the inbox')
        if errs:
            fails.append(f'page errors: {errs[:3]}')
        br.close()
    srv.shutdown()
    print(f'hero levels: curve, daily limit, level sheet, sockets, tree points, battle EXP and reward, inbox: {len(fails)} problems')
    for f in fails:
        print(' -', f)
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
