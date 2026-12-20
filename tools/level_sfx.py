"""Levels the recorded sounds against the synthesised ones (serve the repo on :8765 first).
Renders every sound both ways, measures the loudest 50 ms (recorded: average of 4 renders, the variants differ) in the 350 Hz–9 kHz band (what a phone speaker plays), and updates
tools/sfx_trim.json so the recorded sound is 2 dB above the synthesised one (never above -11 dB). Then rebuilds with
tools/make_sfx_samples.py. Run it twice; the second run should move nothing by more than 1 dB."""
import asyncio, json, os, subprocess, sys
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TP = os.path.join(ROOT, 'tools/sfx_trim.json')
JS = """async()=>{
 const band=(buf)=>{const sr=buf.sampleRate,d=buf.getChannelData(0),e=buf.getChannelData(1);
  let hp=0,px=0,lp=0;const aH=Math.exp(-2*Math.PI*350/sr),aL=Math.exp(-2*Math.PI*9000/sr);const y=new Float32Array(d.length);
  for(let i=0;i<d.length;i++){const x=(d[i]+e[i])/2;hp=aH*(hp+x-px);px=x;lp=(1-aL)*hp+aL*lp;y[i]=lp;}
  const w=Math.floor(sr*.05);let s=0,m=0;for(let i=0;i<y.length;i++){s+=y[i]*y[i];if(i>=w)s-=y[i-w]*y[i-w];if(i>=w&&s>m)m=s;}
  return 20*Math.log10(Math.sqrt(m/w)+1e-9);};
 const out={};for(const n of SFX.names()){if(!SFX.recorded(n))continue;let a=0;for(let k=0;k<4;k++)a+=band(await SFX.render(n,{}))/4;out[n]=[band(await SFX.render(n,{synth:true})),a];}return out;}"""

async def measure():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); pg = await b.new_page()
        await pg.goto('http://localhost:8765/home.html#options?v=' + str(os.getpid())); await pg.wait_for_timeout(1500)
        r = await pg.evaluate(JS); await b.close(); return r

r = asyncio.run(measure())
trim = json.load(open(TP)) if os.path.exists(TP) else {}
moved = 0
for n, (syn, real) in sorted(r.items()):
    want = min(syn + 2, -11); d = want - real
    trim[n] = round(trim.get(n, 1) * 10 ** (d / 20), 3); moved = max(moved, abs(d))
    print(f'{n:12s} synth {syn:6.1f} real {real:6.1f} → {d:+5.1f} dB')
json.dump(dict(sorted(trim.items())), open(TP, 'w'), indent=0)
print(f'largest change {moved:.1f} dB')
subprocess.run([sys.executable, os.path.join(ROOT, 'tools/make_sfx_samples.py')] + sys.argv[1:], check=True)
