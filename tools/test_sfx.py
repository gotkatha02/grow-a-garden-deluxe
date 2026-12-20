"""Sound test (js/sfx.js, js/sfx_battle.js, the sound part of js/home.js). Serve the repo on :8765 first.
1. every sound renders offline: not silent, no NaN, peak below 1.0, recorded files used; every test-board entry names a sound;
   every recorded file loads in the live page
2. battle: commands, cancel, ACTION, a round of moves and enemy attacks ask for the right kinds of sound; a win plays the jingle
3. menus: page / back / open / close / settings (volume and mute are saved in bugsquad_audio_v1)
Prints "... 0 problems" when all is well."""
import asyncio, json
from playwright.async_api import async_playwright

URL = 'http://localhost:8765/'
LOG = "()=>{window.__sl=[];const p=SFX.play;SFX.play=(n,o)=>{__sl.push(n);return p(n,o);};}"


async def main():
    bad = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])

        # 1. offline renders
        pg = await b.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL + 'home.html#options'); await pg.wait_for_timeout(1500)
        r = await pg.evaluate("""async()=>{const out={};for(const n of SFX.names()){const buf=await SFX.render(n,{});let pk=0,nan=0;
            for(let ch=0;ch<2;ch++){const d=buf.getChannelData(ch);for(let i=0;i<d.length;i++){const v=d[i];if(v!==v)nan++;else if(Math.abs(v)>pk)pk=Math.abs(v);}}
            out[n]=[pk,nan,SFX.recorded(n)&&!buf.recorded];}
          const miss=SFX.BOARD.flatMap(g=>g[1]).filter(x=>!SFX.names().includes(x[0])).map(x=>x[0]);return {out,miss};}""")
        for n, (pk, nan, nofile) in r['out'].items():
            if nan or pk < .01 or pk >= 1: bad.append(f'sound {n}: peak {pk:.3f} nan {nan}')
            if nofile: bad.append(f'sound {n}: its recorded files did not load')
        # every recorded file loads and decodes in the live page after the first tap
        await pg.mouse.click(5, 5); await pg.wait_for_timeout(4000)
        ld = await pg.evaluate("[SFX.loaded(), Object.keys(SFX_SMP.keys).length]")
        if ld[0] != ld[1]: bad.append(f'recorded sounds loaded {ld[0]} of {ld[1]} kinds')
        if r['miss']: bad.append('board names missing sounds: ' + ', '.join(r['miss']))
        await pg.close()

        # 2. battle
        pg = await b.new_page(viewport={'width': 844, 'height': 390}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL + 'index.html?team=red,owl_witch,scorpion,lion&zone=1-1&new=1'); await pg.wait_for_timeout(2500)
        await pg.evaluate(LOG)
        sel = '#cards .hm:nth-child({}) [data-k="{}"]'
        await pg.click(sel.format(1, 'b')); await pg.wait_for_timeout(120)
        await pg.click(sel.format(1, 'b')); await pg.wait_for_timeout(120)
        for n in (1, 2, 3, 4):
            await pg.click(sel.format(n, 'b')); await pg.wait_for_timeout(120)
        await pg.click('#bAction')
        for _ in range(60):
            await pg.wait_for_timeout(500)
            if await pg.evaluate("__dbg().phase==='plan'&&__dbg().round>1"): break
        log = await pg.evaluate('__sl')
        need = {'cmd_b': 'cmd_b' in log, 'cancel': 'cancel' in log, 'action': 'action' in log, 'swing or cast': any(x in log for x in ('swing', 'cast')),
                'hit': any(x.startswith('hit_') for x in log), 'enemy wind-up': any(x.startswith('en_') for x in log),
                'hero hurt': any(x.startswith('hurt') or x == 'block' for x in log)}
        for k, ok in need.items():
            if not ok: bad.append('battle: no ' + k + ' sound · log ' + ','.join(log[:40]))
        # a win: the last enemy of the last wave at almost no HP
        d = await pg.evaluate("JSON.parse(localStorage.getItem('bugsquad_save_v1'))")
        bt = d.get('bt')
        if bt:
            bt['wave'] = 3
            for k, f in enumerate(bt.get('foes', [])):
                f['hp'] = .001 if k == 1 else 0; f['alive'] = k == 1
            d['bt'] = bt
            await pg.evaluate("d=>localStorage.setItem('bugsquad_save_v1',JSON.stringify(d))", d)
            await pg.goto(URL + 'index.html'); await pg.wait_for_timeout(2500); await pg.evaluate(LOG)
            await pg.click(sel.format(1, 'b')); await pg.click('#bAction')
            for _ in range(40):
                await pg.wait_for_timeout(500)
                if await pg.evaluate("!!document.querySelector('#resv:not([hidden])')"): break
            log = await pg.evaluate('__sl')
            if 'win' not in log: bad.append('battle: no win jingle · ' + ','.join(log[-12:]))
        else: bad.append('battle: no save to make a win from')
        if errs: bad.append('battle errors: ' + '; '.join(errs[:3]))
        await pg.close()

        # 3. menus
        pg = await b.new_page(viewport={'width': 844, 'height': 390}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL + 'home.html#home'); await pg.wait_for_timeout(2500); await pg.evaluate(LOG)
        for s in ('[data-go="heroes"]', '[data-go="home"]', '[data-go="options"]', '[data-act="sndBoard"]', '.sbb >> nth=0', '#hlp [data-act="hlpClose"]'):
            await pg.click(s); await pg.wait_for_timeout(350)
        await pg.fill('#vSfx', '40'); await pg.click('[data-act="sndMute"]'); await pg.wait_for_timeout(200)
        cfg = await pg.evaluate("JSON.parse(localStorage.getItem('bugsquad_audio_v1')||'null')")
        if not cfg or abs(cfg.get('sfx', 0) - .4) > .001 or cfg.get('mute') is not True: bad.append(f'settings not saved: {cfg}')
        await pg.click('[data-act="sndMute"]'); await pg.fill('#vSfx', '80')
        log = await pg.evaluate('__sl')
        for k in ('page', 'back', 'open', 'close', 'tap'):
            if k not in log: bad.append(f'menus: no {k} sound · {log}')
        if errs: bad.append('menu errors: ' + '; '.join(errs[:3]))
        await b.close()
    for x in bad: print('PROBLEM', x)
    print(f'sound: {len(r["out"])} sounds rendered, battle round + win, menus + settings: {len(bad)} problems')

asyncio.run(main())
