"""Save test: fresh start, play a round, reload = same state, map switch keeps the fight, new fight (two taps),
a crafted save near the end -> win -> records survive a reload, boss room persists.
Run from anywhere: python3 tools/test_save.py   (serves the repo on a free port itself; needs playwright + google-chrome)
Screenshots go to /tmp/save_*.jpg"""
import asyncio, json, os, sys, threading, functools, http.server, socketserver
from playwright.async_api import async_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=socketserver.TCPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT))
threading.Thread(target=srv.serve_forever,daemon=True).start()
URL='http://127.0.0.1:%d/index.html'%srv.server_address[1]
OUT='/tmp/save_'
async def dbg(pg): return await pg.evaluate('window.__dbg()')
async def wait_plan(pg, rnd, tmax=30):
    for _ in range(tmax*4):
        d=await dbg(pg)
        if d['phase']=='plan' and d['round']>=rnd: return d
        await pg.wait_for_timeout(250)
    raise SystemExit('timeout waiting round %d: %s'%(rnd,d))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1280,'height':720})
        pg=await ctx.new_page()
        errs=[]
        pg.on('pageerror',lambda e: errs.append('pageerror '+str(e)))
        pg.on('console',lambda m: errs.append(m.text) if m.type=='error' and 'fonts.g' not in m.text and 'net::' not in m.text else None)
        await pg.goto(URL); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(1500)
        d=await dbg(pg); print('fresh', d['round'], d['phase'], 'saved', bool(d['saved']))
        # round 1: squad = s1, s1, b (4th defends) · solo starter (owl witch) = b · then ACTION
        for i,k in enumerate(['s1','s1','b'] if len(d['hp'])>1 else ['b']):
            await pg.click(f'#cards .hm:nth-child({i+1}) [data-k="{k}"]'); await pg.wait_for_timeout(200)
        await pg.click('#bSpeed'); await pg.click('#bAction')
        d=await wait_plan(pg,2)
        print('after r1', json.dumps({k:d[k] for k in ['round','pts','wave','hp','en','lamps','foes','intents']},ensure_ascii=False))
        await pg.reload(); await pg.wait_for_timeout(1500)
        e=await dbg(pg)
        same=all(d[k]==e[k] for k in ['round','pts','wave','hp','en','lamps','foes','intents'])
        print('reload same:', same, '| speed btn:', await pg.inner_text('#bSpeed'))
        if not same: print(' after reload', json.dumps(e,ensure_ascii=False))
        await pg.screenshot(path=OUT+'r_resume.jpg',type='jpeg',quality=80)
        # map switch to iso, reload -> map kept, then back to clearing -> battle kept
        await pg.click('#bDev'); await pg.click('#bMap'); await pg.wait_for_timeout(500)
        await pg.reload(); await pg.wait_for_timeout(1500)
        e2=await dbg(pg); print('map after reload:', e2['map'], '| hud display:', await pg.evaluate("getComputedStyle(document.getElementById('hud')).display"), 'round', e2['round'])
        await pg.click('#bDev'); await pg.click('#bMap'); await pg.wait_for_timeout(300)
        for _ in range(3): await pg.click('#bMap'); await pg.wait_for_timeout(200)
        e3=await dbg(pg); print('back to', e3['map'], 'round', e3['round'], 'hp same', e3['hp']==d['hp'])
        await pg.screenshot(path=OUT+'r_menu.jpg',type='jpeg',quality=80)
        # new fight: two taps
        await pg.click('#bNew'); txt=await pg.inner_text('#bNew'); await pg.click('#bNew'); await pg.wait_for_timeout(300)
        e4=await dbg(pg); print('new fight:', txt, '->', e4['round'], e4['wave'], e4['hp'])
        # crafted save: wave 3, one weak foe left -> win -> records
        s=json.loads(await pg.evaluate("localStorage.getItem('bugsquad_save_v1')"))
        bt=s['bt']; bt['wave']=3; bt['round']=7
        for i,f in enumerate(bt['foes']):
            f['alive']= (i==1); f['hp']=0.001
        s['bt']=bt
        await pg.evaluate("s=>localStorage.setItem('bugsquad_save_v1',s)", json.dumps(s))
        await pg.reload(); await pg.wait_for_timeout(1500)
        e5=await dbg(pg); print('crafted load', e5['round'], e5['wave'], e5['foes'])
        await pg.click('#cards .hm:nth-child(1) [data-k="b"]'); await pg.click('#bAction')
        for _ in range(60):
            await pg.wait_for_timeout(250)
            e6=await dbg(pg)
            if e6['rec'].get('win'): break
        print('records', e6['rec'])
        # the result screen waits for the player (wings, stars, damage share); "เล่นอีกครั้ง" starts a new fight
        await pg.wait_for_selector('#resv:not([hidden])', timeout=8000)
        print('result screen:', (await pg.inner_text('#resv .big')), '| stars lit:', await pg.evaluate("document.querySelectorAll('#resv .st:not(.off)').length"))
        await pg.screenshot(path=OUT+'r_result.jpg',type='jpeg',quality=80)
        await pg.click('#rvAgain'); await pg.wait_for_timeout(600)
        e7=await dbg(pg); print('after win', e7['round'], e7['wave'], e7['phase'])
        await pg.reload(); await pg.wait_for_timeout(1500)
        e8=await dbg(pg); print('records after reload', e8['rec'], 'round', e8['round'])
        await pg.click('#bDev'); await pg.wait_for_timeout(300)
        await pg.screenshot(path=OUT+'r_rec.jpg',type='jpeg',quality=80)
        # boss mode persists
        await pg.click('#bBoss'); await pg.wait_for_timeout(500)
        await pg.reload(); await pg.wait_for_timeout(1500)
        e9=await dbg(pg); print('boss after reload', e9['boss'], e9['foes'])
        await pg.click('#bDev'); await pg.click('#bBoss'); await pg.wait_for_timeout(300)
        # phone size
        await pg.set_viewport_size({'width':844,'height':390}); await pg.wait_for_timeout(800)
        await pg.click('#bDev'); await pg.wait_for_timeout(300)
        await pg.screenshot(path=OUT+'r_phone.jpg',type='jpeg',quality=80)
        print('errors:', errs)
        await b.close()
asyncio.run(main())
