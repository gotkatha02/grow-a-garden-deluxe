#!/usr/bin/env python3
"""Test home.html (the game shell): every screen opens with no page errors, the tree tools in js/build_core.js
replay every hero's recommended tree one point at a time, a gem goes into a socket, and a stage starts the battle
(index.html) with the chosen team. Run from the repo: python3 tools/test_home.py  (needs Playwright + Chrome)."""
import http.server, os, socketserver, sys, threading
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROUTES = ['home', 'heroes', 'hero-owl-witch', 'tree-owl-witch', 'team', 'stages', 'summon', 'bag', 'missions', 'shop', 'mail', 'options', 'guide']

REPLAY = r"""(() => {
  const out = [];
  for (const id of Object.keys(BC.H)) {
    const h = BC.H[id], st = BC.startOf(h), b = window.__recOf(id), rec = b.tree, R = new Set(rec), order = [], seen = new Set([st]), q = [st];
    if (BC.refund(h, rec, '').length !== rec.length) out.push(id + ': recommended tree is not connected');
    while (q.length) { const x = q.shift(); for (const y of BC.ADJ[x] || []) if (R.has(y) && !seen.has(y)) { seen.add(y); order.push(y); q.push(y); } }
    let ids = []; const set = { gems: b.gems, unique: b.unique, tree: ids };
    for (const n of order) { const p = BC.planNode(h, set, ids, n); if (p.why || p.path.length !== 1) { out.push(id + ' ' + n + ': ' + (p.why || p.path.length + ' points')); break; } ids = ids.concat(p.path); set.tree = ids; }
    if (ids.length !== rec.length) out.push(id + ': replay took ' + ids.length + ' of ' + rec.length);
  }
  return out;
})()"""


def main():
    os.chdir(ROOT)
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.TCPServer(('127.0.0.1', 0), QuietHandler)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{port}/'
    fails = []
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for vw, vh in [(844, 390), (390, 844), (1280, 720)]:
            pg = br.new_page(viewport={'width': vw, 'height': vh})
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(base + 'home.html')
            pg.wait_for_function('window.__home && window.BC && BC.H')
            for r in ROUTES:
                pg.evaluate(f"location.hash='#{r}'")
                pg.wait_for_timeout(150)
                if not pg.evaluate("document.querySelector('#app section')"):
                    fails.append(f'{vw}x{vh} #{r}: nothing drawn')
            if errs:
                fails.append(f'{vw}x{vh} page errors: {errs[:3]}')
            pg.close()
        pg = br.new_page(viewport={'width': 844, 'height': 390})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(base + 'home.html')
        # hero levels (js/level.js): the test switch makes every hero Lv 80 / ascension 6, so the whole tree and all 4 sockets are open
        # for the replay and the gem flow below; tools/test_level.py tests the level limits themselves
        pg.evaluate("localStorage.setItem('bugsquad_lv_v1', JSON.stringify({v:1,h:{},inbox:[],max:true}))"); pg.reload()
        pg.wait_for_function('window.__home && window.BC && BC.H')
        pg.evaluate("""() => { window.__recOf = id => { const r = JSON.parse(JSON.stringify(window.__D.builds[id])); return { gems: r.gems, unique: r.unique, tree: r.tree.nodes }; }; }""")
        bad = pg.evaluate(REPLAY)
        fails += ['tree ' + x for x in bad]
        # put a gem through the drawer
        pg.evaluate("location.hash='#hero-scorpion'"); pg.wait_for_timeout(200)
        pg.click('[data-act=heroTab][data-v=gems]')
        pg.click('[data-act=gemClear][data-v=scorpion]')
        pg.click('[data-act=gemPick][data-v="scorpion|basic|0"]')
        name = pg.eval_on_selector('.gr:not(.no) [data-act=dwOpen]', 'e => e.dataset.v')
        pg.click(f'[data-act=dwOpen][data-v="{name}"]')
        pg.click(f'[data-act=gPut][data-v="{name}"]')
        if name not in pg.inner_text('.hd-body'):
            fails.append('gem did not go into the socket')
        # pick the main hero (★) on the team screen
        pg.evaluate("location.hash='#team'"); pg.wait_for_timeout(200)
        main = pg.eval_on_selector('[data-act=setMain]', 'e => e.dataset.v')
        pg.click(f'[data-act=setMain][data-v="{main}"]'); pg.wait_for_timeout(150)
        if not pg.query_selector('.slot2 .mrib'):
            fails.append('no main-hero ribbon after tapping the star')
        # start stage 1-1 with a 2-hero team
        pg.evaluate("location.hash='#stages'"); pg.wait_for_timeout(200)
        pg.click('[data-act=zone][data-v="1-1"]')
        team = pg.evaluate('__home().team')
        pg.click('[data-act=fight][data-v="1-1"]')
        pg.wait_for_function('window.__dbg && window.__dbg().phase', timeout=20000)
        st = pg.evaluate("JSON.parse(localStorage.getItem('bugsquad_save_v1')).opt")
        if st.get('main') != main:
            fails.append(f'battle main hero {st.get("main")}, wanted {main}')
        if pg.evaluate('document.querySelector("#cards .hm .mst") ? 1 : 0') != 1:
            fails.append('no ★ on the main hero card in battle')
        if st.get('team') != team or st.get('boss'):
            fails.append(f'battle opened with team {st.get("team")} boss {st.get("boss")}, wanted {team} and no boss')
        if pg.evaluate('location.search'):
            fails.append('battle kept the link options in the address')
        pg.click('#bHome')
        pg.wait_for_url('**/home.html')
        if errs:
            fails.append(f'flow page errors: {errs[:3]}')
        br.close()
    srv.shutdown()
    print(f'{len(ROUTES)} screens × 3 sizes, 35 trees, gem drawer, main hero, stage start: {len(fails)} problems')
    for f in fails:
        print(' -', f)
    sys.exit(1 if fails else 0)


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a):
        super().__init__(*a, directory=ROOT)

    def log_message(self, *a):
        pass


if __name__ == '__main__':
    main()
