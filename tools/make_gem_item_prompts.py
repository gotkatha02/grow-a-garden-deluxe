"""Gem and unique-item icon prompts. Owner 2026-12-20 00:23: "ขอพรอมต์ทำรูปเจมหน่อย ไอเทมด้วย".
Seven 3x3 sheets: 5 for the 45 skill gems, 2 for the 18 unique items. The owner generates them, Claude cuts every sheet into
nine icons (assets/icons/gems/NN.webp, assets/icons/items/NN.webp, NN = order in data/build_th.json) and adds the frames.
Gem look follows the game's own gem drawing (js/home.js gemIcon): the cut shows the kind (reshape = hexagon, condition =
diamond, add = round), the colour shows the combo line. Writes prompts/gem_item_icons.md and docs/gem_item_prompts.html.
Run from the repo: python3 tools/make_gem_item_prompts.py"""
import html
import json

D = json.load(open('data/build_th.json', encoding='utf-8'))
GEMS = {g['name']: g for g in D['gems']}
ITEMS = {u['name']: u for u in D['uniques']}
GIDX = {g['name']: i + 1 for i, g in enumerate(D['gems'])}
IIDX = {u['name']: i + 1 for i, u in enumerate(D['uniques'])}

COL = {'ทั่วไป': 'pearl silver-lavender', 'แผล': 'violet purple', 'ส่งไม้': 'sky blue', 'ทุบเกราะ': 'ember orange-red',
       'มงกุฎ': 'royal gold', 'รับแทน': 'warm sandstone brown', 'ขบวนการ': 'rainbow of red, blue, yellow, green and pink'}
CUT = {'reshape': 'hexagon-cut', 'cond': 'diamond-cut', 'add': 'round cabochon'}
KIND_TH = {'reshape': 'หกเหลี่ยม = เปลี่ยนรูปท่า', 'cond': 'ข้าวหลามตัด = มีเงื่อนไข', 'add': 'กลม = เพิ่มผล'}
SYM = {
    'แตกกระจาย': 'the jewel bursting into many small shards flying outward in all directions',
    'รวมจุด': 'several light beams converging into one tiny brilliant point',
    'แผ่ทั่ว': 'soft rings of light rippling outward like a wave',
    'หัวขบวน': 'a small pennant flag leading a short row of dots',
    'ตั้งหลัก': 'a shield planted firmly in the ground with a coiled spring under it',
    'ตัดท่า': 'a sword blade slicing a glowing magic circle in half',
    'แบ่งกำลัง': 'the jewel cleanly split into two halves with a gap of light between them',
    'ธาตุแปร': 'four tiny element orbs (a flame, a water drop, a leaf, a lightning bolt) circling the core',
    'ฮีลปลุกพลัง': 'a green healing leaf with a small yellow lightning spark',
    'ช่วยชีวิต': 'a cracked heart being stitched together by a glowing plus sign',
    'โล่แข็ง': 'a thick crystal shield with a tiny padlock',
    'ประหยัดแรง': 'a small energy droplet resting on a light feather',
    'ทุ่มสุดตัว': 'a clenched fist bursting with a big starburst',
    'คืนแต้ม': 'a circular arrow carrying a small golden orb back',
    'เปิดทาง': 'a small gate swinging open with an arrow of light passing through',
    'ทำให้ชา': 'a crackling yellow zigzag spark coiling around a tiny claw',
    'ฝังแผล': 'a purple thorn piercing in and leaving a glowing wound mark',
    'เก็บเกี่ยว': 'a small curved sickle reaping glowing purple droplets',
    'แผลลาม': 'a wound mark leaping to a second wound mark along a dotted arc',
    'เร่งสุก': 'a glowing purple berry ripening beside a tiny hourglass',
    'แผลเรื้อรัง': 'a wound mark wrapped in thorny vines that hold it open',
    'ดูดแผล': 'purple droplets flowing into a small heart',
    'จุดพลุ': 'a signal flare shooting upward and bursting into sparkles',
    'ตามน้ำ': 'a flowing wave with a small arrow riding on it',
    'ปิดเกม': 'a rising staircase of small hit sparks ending in one big starburst',
    'รับไม้': 'an open hand catching a relay baton',
    'ตีรัว': 'two quick parallel slash marks',
    'หัวทุบ': 'a heavy hammer head cracking a metal armour plate',
    'ขว้างเศษ': 'sharp armour shards flying forward like darts',
    'หลอมเศษ': 'armour shards melting together into a glowing shield',
    'ทุบซ้ำ': 'a cracked armour plate struck again, with impact rings',
    'แตกลาม': 'a crack spreading from one armour plate across to the next',
    'ล่อเป้า': 'a shield with a bright bullseye target painted on it',
    'หนามย้อน': 'a shield covered in thorns bouncing a strike back',
    'ส่งต่อแค้น': 'a burning red ember of rage passed from one hand to another',
    'แค้นฝังใจ': 'a red glowing ember of rage locked inside a cracked stone heart',
    'แบกรับ': 'one big shield sheltering three small hearts',
    'ถวายพลัง': 'two hands raising a glowing energy orb up to a small crown',
    'อัญเชิญ': 'a small crown with a new jewel appearing above it and an upward arrow',
    'ราชโองการ': 'a royal scroll with a crown seal and two small jewels',
    'ราชองครักษ์': 'a tall shield standing guard in front of a small crown',
    'ไฟลุก': 'one small lamp lighting up with a bright flame',
    'ไฟต่อไฟ': 'a flame jumping from one lit lamp to the next lamp',
    'แสงรวมใจ': 'three lit lamps joining their light into one beam',
    'ไฟสำรอง': 'a fifth spare lamp lighting up with a tiny plus sign',
}
ITEM = {  # English name, the object, glow colour
    'เขาราชันย์ร้าว': ('Cracked King Horn', 'a cracked golden rhinoceros-beetle horn with a small crown jewel set in its base', 'royal gold'),
    'แผลไม่ปิด': ('Unclosing Wound', 'a thorny purple talisman holding a glowing wound-shaped crystal', 'violet purple'),
    'กลองสัญญาณ': ('Signal Drum', 'a small seed-pod war drum with two drumsticks and a fluttering signal ribbon', 'sky blue'),
    'ผ้าพันแค้น': ('Grudge Wrap', 'a rolled fighting bandage stained with glowing ember-red marks', 'warm sandstone brown'),
    'ตะเกียงขาด': ('Broken Lantern', 'a cracked lantern with three small flames still burning in red, blue and yellow', 'rainbow of red, blue, yellow, green and pink'),
    'นาฬิกาเดินกลับ': ('Backward Clock', 'a brass pocket watch with its hands turning backward and a curled arrow', 'pearl silver-lavender'),
    'ตราล่อเป้า': ('Lure Badge', 'a round metal badge with a bright bullseye emblem', 'warm sandstone brown'),
    'ถุงแต้มรั่ว': ('Leaky Point Pouch', 'a small cloth pouch with a torn seam leaking golden orbs', 'pearl silver-lavender'),
    'ค้อนไม่ให้ฟื้น': ('Unmending Hammer', 'a heavy cracked stone hammer bound with a chain', 'ember orange-red'),
    'เงาตามติด': ('Clinging Shadow', 'a dark shadow cloak with two glowing eyes and a small twin dagger', 'sky blue'),
    'มงกุฎหนัก': ('Heavy Crown', 'a big heavy golden crown studded with many small jewels', 'royal gold'),
    'ถังพลังงาน': ('Energy Tank', 'a glass flask tank brimming with swirling blue energy', 'pearl silver-lavender'),
    'ระฆังเตือนภัย': ('Alarm Bell', 'a brass bell ringing with alert sound waves', 'pearl silver-lavender'),
    'ตะขอเกี่ยวแผล': ('Wound Hook', 'a curved iron hook dripping glowing purple drops', 'violet purple'),
    'ไม้ผลัดทอง': ('Golden Baton', 'a shining golden relay baton with a speed ribbon', 'sky blue'),
    'ป้อมตั้งรับ': ('Bulwark Fort', 'a tiny stone watchtower fort with a shield on its gate', 'warm sandstone brown'),
    'หน้ากากนักล่า': ("Hunter's Mask", 'a fierce predator half-mask with a glowing crosshair in one eye', 'ember orange-red'),
    'ถ้วยน้ำค้าง': ('Dew Cup', 'a leaf cup holding glowing dew drops inside a soft bubble shield', 'pearl silver-lavender'),
}
GEM_SHEETS = [
    ('เจม 1 · สายทั่วไป', ['แตกกระจาย', 'รวมจุด', 'แผ่ทั่ว', 'หัวขบวน', 'ตั้งหลัก', 'ตัดท่า', 'แบ่งกำลัง', 'ธาตุแปร', 'ฮีลปลุกพลัง']),
    ('เจม 2 · สายแผล + ทั่วไป', ['ฝังแผล', 'เก็บเกี่ยว', 'แผลลาม', 'เร่งสุก', 'แผลเรื้อรัง', 'ดูดแผล', 'ช่วยชีวิต', 'โล่แข็ง', 'ประหยัดแรง']),
    ('เจม 3 · สายส่งไม้ + มงกุฎ', ['จุดพลุ', 'ตามน้ำ', 'ปิดเกม', 'รับไม้', 'ตีรัว', 'ถวายพลัง', 'อัญเชิญ', 'ราชโองการ', 'ราชองครักษ์']),
    ('เจม 4 · สายทุบเกราะ + ขบวนการ', ['หัวทุบ', 'ขว้างเศษ', 'หลอมเศษ', 'ทุบซ้ำ', 'แตกลาม', 'ไฟลุก', 'ไฟต่อไฟ', 'แสงรวมใจ', 'ไฟสำรอง']),
    ('เจม 5 · สายรับแทน + ทั่วไป', ['ล่อเป้า', 'หนามย้อน', 'ส่งต่อแค้น', 'แค้นฝังใจ', 'แบกรับ', 'ทุ่มสุดตัว', 'คืนแต้ม', 'เปิดทาง', 'ทำให้ชา']),
]
ITEM_SHEETS = [('ไอเทม 1', [u['name'] for u in D['uniques'][:9]]), ('ไอเทม 2', [u['name'] for u in D['uniques'][9:18]])]
POS = ['top-left', 'top-middle', 'top-right', 'middle-left', 'centre', 'middle-right', 'bottom-left', 'bottom-middle', 'bottom-right']
HEAD = ('Square image 1:1, 1024x1024, a 3x3 grid of nine separate square game icons for a mobile turn-based gacha game, divided by '
        'straight thin pure black gutters, each icon filling its cell edge to edge, no text, no letters, no numbers, no frames or borders. ')
STYLE = ('Style: clean 2D chibi game icon art like modern anime gacha game item icons, thin dark outline, flat cel shading with crisp '
         'highlight facets, matte colours, readable at small size, all nine icons the same size, same lighting from the top left. ')

# every gem and item exactly once, and the descriptions cover them all
assert sorted(n for _, s in GEM_SHEETS for n in s) == sorted(GEMS), 'gem sheets must hold all 45 gems once'
assert sorted(n for _, s in ITEM_SHEETS for n in s) == sorted(ITEMS), 'item sheets must hold all 18 items once'
assert set(SYM) == set(GEMS) and set(ITEM) == set(ITEMS)

out = []  # (title, kind, [names], prompt)
for title, names in GEM_SHEETS:
    cells = '; '.join(f"{i + 1} {POS[i]}: {COL[GEMS[n]['line']]} {CUT[GEMS[n]['kind']]} gem, symbol: {SYM[n]}" for i, n in enumerate(names))
    p = (HEAD + 'Each icon shows ONE magic skill gem: a polished faceted jewel in the centre, about two thirds of the cell, with one bold '
         'glowing white-gold symbol engraved inside the jewel, on a soft radial glow background in the jewel colour. The cut of each jewel '
         'is part of the design and must match the list: hexagon-cut, diamond-cut or round cabochon. ' + STYLE +
         f'Cells in reading order, left to right, top to bottom: {cells}. Keep every symbol clearly different from the others.')
    out.append((title, 'gem', names, p))
for title, names in ITEM_SHEETS:
    cells = '; '.join(f"{i + 1} {POS[i]}: {ITEM[n][0]}, {ITEM[n][1]}, {ITEM[n][2]} glow" for i, n in enumerate(names))
    p = (HEAD + 'Each icon shows ONE unique magic item from a fantasy insect forest world: a single object in the centre, about seventy '
         'percent of the cell, slightly turned three-quarter view, on a soft radial glow background in the listed colour. Objects look '
         'hand-made from natural things like beetle horn, seed pods, leaves, brass and stone. ' + STYLE +
         f'Cells in reading order, left to right, top to bottom: {cells}. No characters, no hands holding the items.')
    out.append((title, 'item', names, p))

md = ['# พรอมต์รูปเจมและไอเทมยูนีค (2026-12-20)', '',
      'เจ้าของขอ 2026-12-20 00:23: "ขอพรอมต์ทำรูปเจมหน่อย ไอเทมด้วย" · รูปละ 9 ไอคอน (ตาราง 3×3) · เจม 45 = 5 รูป · ไอเทม 18 = 2 รูป',
      'เจม: ทรงบอกชนิด (หกเหลี่ยม = เปลี่ยนรูปท่า · ข้าวหลามตัด = มีเงื่อนไข · กลม = เพิ่มผล) สีบอกสาย (เหมือนเจมที่วาดในเกมตอนนี้)',
      'เจนแล้วส่งรูปในแชท · Claude ตัดเป็น assets/icons/gems/NN.webp และ assets/icons/items/NN.webp (NN = ลำดับใน data/build_th.json) แล้วใส่กรอบตามสาย',
      'หน้ากดคัดลอก docs/gem_item_prompts.html · สร้างด้วย tools/make_gem_item_prompts.py', '']
for i, (title, kind, names, p) in enumerate(out, 1):
    idx = IIDX if kind == 'item' else GIDX
    md += [f'## {i}. {title}', 'ช่อง (ซ้ายไปขวา บนลงล่าง): ' + ' · '.join(f'{k + 1} {n} (#{idx[n]:02d})' for k, n in enumerate(names)), '```', p, '```', '']
open('prompts/gem_item_icons.md', 'w', encoding='utf-8').write('\n'.join(md))

def grid(kind, names):
    def cell(n):
        if kind == 'gem':
            g = GEMS[n]
            return f'<td><b>{html.escape(n)}</b><small>สาย{html.escape(g["line"])} · {KIND_TH[g["kind"]].split(" = ")[0]}</small></td>'
        return f'<td><b>{html.escape(n)}</b><small>{html.escape(ITEM[n][0])}</small></td>'
    return '<table>' + ''.join('<tr>' + ''.join(cell(n) for n in names[r * 3:r * 3 + 3]) + '</tr>' for r in range(3)) + '</table>'

cards = ''.join(f"""<div class=c id="s{i}"><div class=h><label><input type=checkbox data-id="s{i}"> <b>{i}. {html.escape(t)}</b></label>
<button data-i="{i - 1}">คัดลอก</button></div>{grid(k, n)}<pre>{html.escape(p)}</pre></div>""" for i, (t, k, n, p) in enumerate(out, 1))
page = f"""<!DOCTYPE html><html lang=th><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>พรอมต์รูปเจมและไอเทม</title><meta name="claude:search" content="Copy-ready image prompts for the game's 45 skill gems and 18 unique items: seven 3x3 icon sheets, each card with a copy button, a done checkbox and a small table naming the nine icons. Works like a checklist on a phone.">
<style>body{{font-family:system-ui,sans-serif;background:#16121f;color:#eee;margin:0;padding:14px;max-width:900px;margin:auto}}h1{{font-size:20px}}
.c{{background:#241d33;border-radius:12px;padding:10px 12px;margin:10px 0}}.c.done{{opacity:.45}}.h{{display:flex;justify-content:space-between;align-items:center;gap:8px}}
button{{min-width:88px;min-height:44px;border:0;border-radius:10px;background:#ffcf5a;color:#2a1a00;font-weight:700;font-size:16px}}
table{{width:100%;border-collapse:separate;border-spacing:4px;margin-top:8px;table-layout:fixed}}td{{background:#1a1426;border-radius:8px;padding:6px;font-size:13px;vertical-align:top;line-height:1.3}}
td b{{display:block;font-weight:600}}td small{{color:#9a90ad;font-size:11px}}
pre{{white-space:pre-wrap;font-size:12px;color:#bcb4cc;margin:8px 0 0;max-height:4.5em;overflow:hidden}}input{{transform:scale(1.4);margin-right:6px}}#n{{color:#ffcf5a}}</style></head><body>
<h1>พรอมต์รูปเจมและไอเทม · รูปละ 9 ไอคอน</h1>
<p>กด <b>คัดลอก</b> → เจนรูป → ส่งรูปในแชท · ติ๊กช่องเมื่อเจนแล้ว (<span id=n></span>) · ตารางบอกว่าช่องไหนเป็นอะไร (ซ้ายไปขวา บนลงล่าง)</p>
<p>เจม: ทรงบอกชนิด (หกเหลี่ยม เปลี่ยนรูปท่า · ข้าวหลามตัด มีเงื่อนไข · กลม เพิ่มผล) · สีบอกสาย</p>
{cards}<script>const P={json.dumps([p for *_, p in out], ensure_ascii=False)};
let D={{}};try{{D=JSON.parse(localStorage.getItem('gemIconDone')||'{{}}')}}catch(e){{}}
const upd=()=>{{let k=0;document.querySelectorAll('input[data-id]').forEach(b=>{{b.checked=!!D[b.dataset.id];b.closest('.c').classList.toggle('done',b.checked);if(b.checked)k++;}});document.getElementById('n').textContent=k+'/'+P.length+' รูป';}};
document.querySelectorAll('input[data-id]').forEach(b=>b.onchange=()=>{{D[b.dataset.id]=b.checked;try{{localStorage.setItem('gemIconDone',JSON.stringify(D))}}catch(e){{}}upd();}});
document.querySelectorAll('button[data-i]').forEach(b=>b.onclick=async()=>{{const t=P[+b.dataset.i];try{{await navigator.clipboard.writeText(t)}}catch(e){{const a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();document.execCommand('copy');a.remove();}}b.textContent='คัดลอกแล้ว ✓';setTimeout(()=>b.textContent='คัดลอก',1500);}});
upd();</script></body></html>"""
open('docs/gem_item_prompts.html', 'w', encoding='utf-8').write(page)
print(len(out), 'sheets:', sum(len(n) for _, k, n, _ in out if k == 'gem'), 'gems,', sum(len(n) for _, k, n, _ in out if k == 'item'), 'items')
