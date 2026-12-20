#!/usr/bin/env python3
"""Test the island 1 story scenes (js/story.js): every speaker and picture exists, a zone's scenes replay from the map sheet in
home.html, a new fight shows the zone's opening and auto waits for it, the queen's boss moments queue and play.
Run from the repo: python3 tools/test_story.py  (needs Playwright + Chrome)."""
import http.server, os, socketserver, sys, threading
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def skip_all(pg, fails, what):
    """tap the skip button of every scene that comes up (up to 6)"""
    n = 0
    for _ in range(6):
        if not pg.evaluate("!!document.querySelector('#story:not([hidden]) .ssk')"):
            pg.wait_for_timeout(700)
            if not pg.evaluate("!!document.querySelector('#story:not([hidden]) .ssk')"):
                break
        pg.click('#story .ssk'); n += 1; pg.wait_for_timeout(250)
    return n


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
        pg.goto(base + 'home.html'); pg.evaluate('localStorage.clear()')
        pg.evaluate("localStorage.setItem('bugsquad_story_v1', JSON.stringify({v:1, seen:{}, force:true}))"); pg.reload()
        pg.wait_for_function('window.__home && window.STORY')
        # every line has a known speaker, every picture loads
        bad = pg.evaluate("""async () => { const out = [], urls = new Set();
          for (const [z, sc] of Object.entries(STORY.SC)) for (const p of STORY.ORDER) for (const [k, t] of (sc[p] || [])) {
            if (!STORY.WHO[k]) out.push(z + ' ' + p + ': no speaker ' + k); else if (STORY.WHO[k][2] && !STORY.WHO[k][2].startsWith('data:')) urls.add(STORY.WHO[k][2]);
            if (!t || t.length > 90) out.push(z + ' ' + p + ': line length ' + (t || '').length); }
          for (const u of urls) { const r = await fetch(u); if (!r.ok) out.push('missing picture ' + u); }
          for (const z of ['1-1', '1-2', '1-3', '1-4', '1-5', '1-6']) for (const p of ['pre', 'post']) if (!STORY.has(z, p)) out.push(z + ' has no ' + p);
          for (const p of ['boss', 'ph2', 'free', 'ph3']) if (!STORY.has('1-6', p)) out.push('1-6 has no ' + p);
          return out; }""")
        fails += bad
        # replay from the map: the book button on the zone sheet plays 1-1's opening; tap through every line
        pg.evaluate("location.hash='#stages'"); pg.wait_for_timeout(300)
        pg.click('[data-act=zone][data-v="1-1"]'); pg.wait_for_timeout(250)
        pg.click('[data-act=storyPlay][data-v="1-1"]'); pg.wait_for_timeout(300)
        ok(pg.evaluate("!!document.querySelector('#story:not([hidden])')"), 'replay shows the scene')
        taps = 0
        while pg.evaluate("!!document.querySelector('#story:not([hidden])')") and taps < 40:
            pg.click('#story .sb'); taps += 1; pg.wait_for_timeout(120)
        ok(not pg.evaluate("!!document.querySelector('#story:not([hidden])')") and taps >= 7, f'1-1 opening taps through ({taps} taps)')
        pg.screenshot(path='/tmp/story_home.png')
        # battle: a new fight in 1-2 shows its opening and auto waits
        pg.goto(base + 'index.html?team=owl_witch,white_tiger&zone=1-2&new=1'); pg.wait_for_timeout(2500)
        pg.evaluate("document.getElementById('bAuto').classList.contains('on')||document.getElementById('bAuto').click()")
        on = pg.evaluate("!!document.querySelector('#story:not([hidden])')")
        ok(on, '1-2 opening shows at the start of the fight')
        pg.wait_for_timeout(2500)
        ok(pg.evaluate('__dbg().round') == 1 and pg.evaluate('__dbg().phase') == 'plan', 'auto waits while the scene shows')
        pg.screenshot(path='/tmp/story_battle.png')
        skip_all(pg, fails, '1-2')
        ok(pg.evaluate("JSON.parse(localStorage.getItem('bugsquad_story_v1')).seen['1-2:pre']") == 1, 'seen flag after skip')
        pg.evaluate('__B.BT.spd=8')
        pg.wait_for_function('__dbg().round > 1', timeout=30000)
        # the boss room: opening + the queen, then phase 2 queues ph2
        pg.goto(base + 'index.html?team=owl_witch,white_tiger&boss=1&new=1'); pg.wait_for_timeout(2500)
        n = skip_all(pg, fails, 'boss')
        ok(n == 2, f'boss room: opening and the queen ({n} scenes)')
        pg.evaluate("(()=>{const q=__G.foes()[0];q.hp=.59;__G.hitFoe0(0,.0001,0);})()"); pg.wait_for_timeout(200)
        ok('ph2' in pg.evaluate('__story.q()'), 'queen phase 2 queues its scene')
        pg.evaluate('void __story.run()'); pg.wait_for_timeout(400)
        ok(pg.evaluate("!!document.querySelector('#story:not([hidden])')"), 'phase 2 scene shows')
        pg.screenshot(path='/tmp/story_ph2.png')
        skip_all(pg, fails, 'ph2')
        if errs:
            fails.append(f'page errors: {errs[:3]}')
        br.close()
    srv.shutdown()
    print(f'story scenes: speakers, pictures, replay, opening + auto wait, boss moments: {len(fails)} problems')
    for f in fails:
        print(' -', f)
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
