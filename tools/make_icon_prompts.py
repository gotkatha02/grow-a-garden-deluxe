"""Skill icon prompts: one 2x2 sheet per hero (basic, skill, ultimate, talent). Owner 2026-12-19: he generates them,
Claude cuts each sheet into 4 icons (assets/icons/<id>/<slot>.webp) and adds the frames. Writes prompts/skill_icons.md and
docs/skill_icon_prompts.html (copy page)."""
import json, html
E = json.load(open('effects/effects.json'))
EL = {'ไฟ': ('Fire', 'flame orange and crimson'), 'น้ำ': ('Water', 'ocean blue and aqua'), 'น้ำแข็ง': ('Ice', 'icy cyan and white'),
      'ลม': ('Wind', 'fresh jade green and white'), 'พิษ': ('Poison', 'toxic purple and acid green'), 'ดิน': ('Earth', 'amber, ochre and stone brown'),
      'สายฟ้า': ('Lightning', 'electric yellow and violet'), 'แสง': ('Light', 'radiant gold and warm white'), 'มืด': ('Dark', 'deep violet and black with magenta glints')}
SLOT = [('basic', 'top-left', 'basic attack'), ('skill', 'top-right', 'skill'), ('ult', 'bottom-left', 'ultimate, the most dramatic icon with a golden burst'),
        ('talent', 'bottom-right', 'passive talent, calm and symbolic')]
out = []
for h in E:
    mv = {}
    for x in h['effects']:
        mv.setdefault(x['slot'], x['name'])
    if h['id'] == 'squad_finisher':
        names = {'basic': 'Light the five lamps', 'skill': 'Squad Finisher combo strike', 'ult': 'Five-Color Combine into a giant mecha', 'talent': 'Five colour team bond'}
        el = ('Five colours', 'red, blue, green, yellow and pink together')
    else:
        names = {k: mv.get(k, '') for k, _, _ in SLOT}
        el = EL.get(h.get('element') or '', ('', 'bright game colours'))
    if h['id'] in ('red','blue','green','yellow','pink','squad_finisher'):
        names = {k: v for k, v in names.items()}
        wings = ' The insect squad heroes have NO wings: never draw wings, show light, energy or the beetle armour instead.'
    else:
        wings = ''
    parts = [f"{pos}: {desc} \"{names[k]}\"" for k, pos, desc in SLOT]
    p = (f"Square image 1:1, 1024x1024, a 2x2 grid of four separate square skill icons for a mobile turn-based gacha game, "
         f"divided by straight thin pure black gutters, each icon filling its quarter edge to edge, no text, no letters, no numbers, no frames or borders. "
         f"All four icons belong to the same hero, {h['name_en']}, element {el[0]}, colour theme {el[1]}. "
         f"Style: clean 2D chibi game icon art like modern anime gacha game skill icons, thin outline, flat cel shading, matte colours, "
         f"one bold readable symbol per icon on a soft glowing background in the element colours, readable at small size. "
         f"Icons in order: " + "; ".join(parts) + ". "
         f"Show the hero's weapon, pose or the move's effect as the symbol, not a full body portrait, keep the four icons clearly different from each other." + wings)
    out.append((h['id'], h['name_th'], h['name_en'], p))
md = ["# พรอมต์ไอคอนสกิล (2026-12-19)\n", "เจ้าของสั่ง 2026-12-19: ไอคอนสกิลของทุกตัว เจนเอง (ตัวละ 1 รูป 4 ไอคอน 2×2: ซ้ายบนตีธรรมดา ขวาบนสกิล ซ้ายล่างอัลติ ขวาล่างพรสวรรค์)",
      "ส่งรูปในแชทแมพ/ฉากต่อสู้ Claude ตัดเป็น assets/icons/<id>/<basic|skill|ult|talent>.webp แล้วใส่กรอบตามธาตุ · สร้างด้วย tools/make_icon_prompts.py\n"]
for i, (hid, th, en, p) in enumerate(out, 1):
    md += [f"## {i}. {th} · {hid}", "```", p, "```", ""]
open('prompts/skill_icons.md', 'w', encoding='utf-8').write("\n".join(md))
cards = "".join(f"""<div class=c id="{hid}"><div class=h><label><input type=checkbox data-id="{hid}"> <b>{i}. {html.escape(th)}</b> <small>{html.escape(en)}</small></label>
<button data-i="{i-1}">คัดลอก</button></div><pre>{html.escape(p)}</pre></div>""" for i, (hid, th, en, p) in enumerate(out, 1))
page = f"""<!DOCTYPE html><html lang=th><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>พรอมต์ไอคอนสกิล</title><meta name="claude:search" content="A list of copy-ready image prompts for game skill icons, one card per hero with a copy button and a done checkbox. Each prompt asks for a 2x2 sheet of four skill icons. Works like a checklist on a phone.">
<style>body{{font-family:system-ui,sans-serif;background:#16121f;color:#eee;margin:0;padding:14px;max-width:900px;margin:auto}}h1{{font-size:20px}}
.c{{background:#241d33;border-radius:12px;padding:10px 12px;margin:10px 0}}.c.done{{opacity:.45}}.h{{display:flex;justify-content:space-between;align-items:center;gap:8px}}
button{{min-width:88px;min-height:44px;border:0;border-radius:10px;background:#ffcf5a;color:#2a1a00;font-weight:700;font-size:16px}}
pre{{white-space:pre-wrap;font-size:12px;color:#bcb4cc;margin:8px 0 0;max-height:4.5em;overflow:hidden}}small{{color:#9a90ad}}input{{transform:scale(1.4);margin-right:6px}}
#n{{color:#ffcf5a}}</style></head><body><h1>พรอมต์ไอคอนสกิล · ตัวละ 1 รูป (4 ไอคอน)</h1>
<p>กด <b>คัดลอก</b> → เจนรูป → ส่งรูปในแชท · ติ๊กช่องเมื่อเจนแล้ว (<span id=n></span>) · ซ้ายบน=ตีธรรมดา ขวาบน=สกิล ซ้ายล่าง=อัลติ ขวาล่าง=พรสวรรค์</p>
{cards}<script>const P={json.dumps([p for *_, p in out], ensure_ascii=False)};
let D={{}};try{{D=JSON.parse(localStorage.getItem('iconDone')||'{{}}')}}catch(e){{}}
const upd=()=>{{let k=0;document.querySelectorAll('input[data-id]').forEach(b=>{{b.checked=!!D[b.dataset.id];b.closest('.c').classList.toggle('done',b.checked);if(b.checked)k++;}});document.getElementById('n').textContent=k+'/'+P.length+' ตัว';}};
document.querySelectorAll('input[data-id]').forEach(b=>b.onchange=()=>{{D[b.dataset.id]=b.checked;try{{localStorage.setItem('iconDone',JSON.stringify(D))}}catch(e){{}}upd();}});
document.querySelectorAll('button[data-i]').forEach(b=>b.onclick=async()=>{{const t=P[+b.dataset.i];try{{await navigator.clipboard.writeText(t)}}catch(e){{const a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();document.execCommand('copy');a.remove();}}b.textContent='คัดลอกแล้ว ✓';setTimeout(()=>b.textContent='คัดลอก',1500);}});
upd();</script></body></html>"""
open('docs/skill_icon_prompts.html', 'w', encoding='utf-8').write(page)
print(len(out), 'heroes')
