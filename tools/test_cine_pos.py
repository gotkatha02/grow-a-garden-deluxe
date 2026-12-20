"""Effect positions test (effects/cine.html in live mode). Serve the repo on :8765 first.
Plays basic / skill / ult of every hero effect engine with the battle's own positions and checks, for the first 1.6 s:
the enemies start exactly where the battle draws them, never drop more than 45 px below their spot (an engine putting them back
on its own practice ground line, the bug the owner saw on 2026-12-20), and the hero keeps the battle's size.
Prints "... 0 problems" when all is well. Optional argument: hero ids, comma separated."""
import asyncio, glob, os, sys
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLOTS = ['basic', 'skill', 'ult']
FOES = [{'img': '../assets/enemies/fruit_ant.webp', 'h': 110, 'x': 540, 'y': 120}, {'img': '../assets/enemies/cabbage_slug.webp', 'h': 110, 'x': 640, 'y': 230},
        {'img': '../assets/enemies/scout_ant.webp', 'h': 100, 'x': 740, 'y': 160}, {'img': '../assets/enemies/aphid_trio.webp', 'h': 100, 'x': 600, 'y': 300},
        {'img': '../assets/enemies/garden_snail.webp', 'h': 100, 'x': 700, 'y': 290}]
HERO = {'x': 170, 'y': 250, 'h': 150}
ALLIES = [{'x': 90, 'y': 200, 'h': 150}, {'x': 250, 'y': 320, 'h': 150}, {'x': 320, 'y': 210, 'h': 150}]
JS = """async([slot,foes,hero,allies])=>{
  if(typeof enemies==='undefined'||!CHAR.moves||!CHAR.moves[slot])return null;
  const n=enemies.length,F=foes.slice(0,n),k=view.s/view.dpr,W2=(x,y)=>[(x*view.dpr-view.ox)/view.s,(y*view.dpr-view.oy)/view.s];
  window.postMessage({cmd:'play',slot,foes:F,speed:1,live:true,hero,allies},'*');
  await new Promise(r=>setTimeout(r,120));
  const want=F.map(f=>W2(f.x,f.y)),sc0=HERO0.sc,S=[],sc=[];
  for(let t=0;t<16;t++){S.push(enemies.slice(0,want.length).map((e,i)=>[(e.x-want[i][0])*k,(e.y-want[i][1])*k]));sc.push(HERO.sc/sc0);await new Promise(r=>setTimeout(r,100));}
  window.postMessage({cmd:'stop'},'*');await new Promise(r=>setTimeout(r,250));
  return {first:Math.round(Math.max(...S[0].map(d=>Math.hypot(d[0],d[1])))),down:Math.round(Math.max(0,...S.flat().map(d=>d[1]))),
          sc:[Math.min(...sc),Math.max(...sc)]};}"""


async def main():
    ids = sys.argv[1].split(',') if len(sys.argv) > 1 else sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(ROOT, 'effects/*/hero.js')))
    bad, tried = [], 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for hid in ids:
            pg = await b.new_page(viewport={'width': 844, 'height': 390}); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:100]))
            await pg.goto(f'http://localhost:8765/effects/cine.html?id={hid}'); await pg.wait_for_timeout(2500)
            for slot in SLOTS:
                r = await pg.evaluate(JS, [slot, FOES, HERO, ALLIES])
                if not r: continue
                tried += 1
                if r['first'] > 15: bad.append(f'{hid} {slot}: enemies start {r["first"]} px away from the battle\'s spot')
                if r['down'] > 45: bad.append(f'{hid} {slot}: an enemy drops {r["down"]} px below its spot')
                if r['sc'][0] < .8 or r['sc'][1] > 1.6: bad.append(f'{hid} {slot}: hero size ×{r["sc"][0]:.2f}–{r["sc"][1]:.2f}')
            if errs: bad.append(f'{hid}: {errs[0]}')
            await pg.close()
        await b.close()
    for x in bad: print('PROBLEM', x)
    print(f'effect positions: {len(ids)} heroes, {tried} moves: {len(bad)} problems')

asyncio.run(main())
