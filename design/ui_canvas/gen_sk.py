#!/usr/bin/env python3
"""Seven Knights-style battle boards for the UI design canvas (draft, waiting for the owner's OK).
Owner 2026-12-19 22:34: "อยากได้คล้ายๆ seven knight". Layout ideas only (bottom row of round portraits with
their move icons, turn list on the left, wave track on top, toggles on the right, tags over every head, big
damage numbers); all art is ours. Writes SK_Battle_Plan, SK_Battle_Action and SK_Guide .dc.html next to this file.
Pictures are canvas uploads: blobs.json maps /_blob/<id> to a name (h_<hero>, e_<enemy>, bg_garden, shot_now).
Run: python3 design/ui_canvas/gen_sk.py   then add the boards to the canvas artifact with publish_files."""
import json
import os

OUT = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(OUT, 'blobs.json'), encoding='utf-8'))
N = {}
for k, v in B.items():  # accept both directions: {"/_blob/id": "name"} or {"name": "/_blob/id"}
    if k.startswith('/_blob/'):
        N[v] = k
    else:
        N[k] = v
bl = lambda name: N[name]
INK, GOLD = '#2b160e', '#ffd27a'
FONT = "Mitr, 'Noto Sans Thai', sans-serif"

# hero picture: (width, height, face x, face y, head span) as fractions of the picture
FACE = {'lion': (336, 420, .52, .25, .31), 'white_tiger': (338, 420, .55, .27, .30),
        'owl_witch': (303, 311, .58, .44, .30), 'scorpion': (321, 420, .57, .29, .30),
        'bat': (195, 420, .55, .25, .26), 'dragonfly_fairy': (381, 420, .58, .17, .24), 'hyena': (357, 420, .52, .27, .32),
        'red': (292, 420, .50, .32, .30), 'spider': (351, 420, .55, .32, .25), 'wolf': (304, 420, .60, .27, .27)}


def face(hid, W, H=None, k=1.05):
    H = H or W
    w, h, fx, fy, hs = FACE[hid]
    Hr = k * min(W, H) / hs
    Wr = Hr * w / h
    return (f"background:#2b1f3c url({bl('h_' + hid)}) no-repeat;background-size:{Wr:.1f}px {Hr:.1f}px;"
            f"background-position:{W / 2 - fx * Wr:.1f}px {H / 2 - fy * Hr:.1f}px")


GL = {
    'sword': '<path d="M20.6 3.4 19.7 8.1 10.6 17.2 6.8 13.4 15.9 4.3z" fill="{c}"/><path d="M5 11.7l7.3 7.3" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/><path d="M7.7 16.3 3.6 20.4" stroke="{c}" stroke-width="3" stroke-linecap="round"/>',
    'snow': '<path d="M12 2.5v19M3.8 7.2l16.4 9.6M3.8 16.8l16.4-9.6M9.3 3.9 12 6.4l2.7-2.5M9.3 20.1 12 17.6l2.7 2.5" stroke="{c}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    'blizzard': '<path d="M20.5 9A8.6 8.6 0 1 0 12 20.6a5.6 5.6 0 1 0-5.3-7.3 2.9 2.9 0 1 0 5.4 2" stroke="{c}" stroke-width="2.4" fill="none" stroke-linecap="round"/><circle cx="19.5" cy="17.5" r="1.6" fill="{c}"/><circle cx="4.5" cy="5" r="1.3" fill="{c}"/>',
    'stance': '<path d="M5 19.5 17 7.5" stroke="{c}" stroke-width="3.2" stroke-linecap="round"/><path d="M15.5 4.5l4 4" stroke="{c}" stroke-width="2.4" stroke-linecap="round"/><path d="M3.5 12.5a8.5 8.5 0 0 1 8-8.5M20.5 11.5a8.5 8.5 0 0 1-8 8.5" stroke="{c}" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-dasharray="2.4 2.6"/>',
    'claw': '<path d="M6.5 3.5c3.2 4.6 3.2 11.8 0 17M12 2.5c3.2 5 3.2 14 0 19M17.5 3.5c3.2 4.6 3.2 11.8 0 17" stroke="{c}" stroke-width="2.5" fill="none" stroke-linecap="round"/>',
    'crown': '<path d="M2.5 19.5 4.4 6.2l5.7 5.7L12 3l1.9 8.9 5.7-5.7 1.9 13.3z" fill="{c}"/>',
    'roar': '<circle cx="12" cy="12" r="4.4" fill="{c}"/><path d="M12 1.8v3.4M12 18.8v3.4M1.8 12h3.4M18.8 12h3.4M4.8 4.8l2.4 2.4M16.8 16.8l2.4 2.4M4.8 19.2l2.4-2.4M16.8 7.2l2.4-2.4" stroke="{c}" stroke-width="2.2" stroke-linecap="round"/>',
    'sting': '<path d="M5.2 20.5C3.6 14.4 6 8.2 11.9 6.6c3.1-.8 5.3.2 6.6 2.2L21 6.2l-.6 5.7-4.9-1.8 2-1.4c-1-1.2-2.5-1.7-4.4-1.2C9.3 8.6 7.6 13.5 8.8 20z" fill="{c}"/><path d="M19.6 14.2c1 1.4 1.5 2.4 1.5 3.2a1.5 1.5 0 0 1-3 0c0-.8.5-1.8 1.5-3.2z" fill="{c}"/>',
    'king': '<path d="M4 9.5 5.3 3.5l3.2 3.2L12 2l3.5 4.7 3.2-3.2L20 9.5z" fill="{c}"/><path d="M7 22c-1.2-4.6.6-9.2 5-10.4 2.3-.6 4 .2 5 1.6l1.9-1.9-.5 4.3-3.7-1.4 1.5-1c-.8-.9-1.9-1.3-3.3-.9-3.1.9-4.4 4.6-3.5 9.6z" fill="{c}"/>',
    'shield': '<path d="M12 2.5 20 5.8v5.3c0 4.8-3.4 8.3-8 10.2-4.6-1.9-8-5.4-8-10.2V5.8z" stroke="{c}" stroke-width="2.4" fill="none" stroke-linejoin="round"/>',
    'home': '<path d="M3.5 11.5 12 4.2l8.5 7.3M6 9.6V20h4.6v-5.6h2.8V20H18V9.6" stroke="{c}" stroke-width="2.3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    'gear': '<circle cx="12" cy="12" r="7.2" stroke="{c}" stroke-width="3.6" fill="none" stroke-dasharray="2.9 2.75"/><circle cx="12" cy="12" r="5.2" stroke="{c}" stroke-width="2.2" fill="none"/><circle cx="12" cy="12" r="1.8" fill="{c}"/>',
    'auto': '<path d="M19.6 9A8.2 8.2 0 0 0 4.6 8.2M4.4 15a8.2 8.2 0 0 0 15 .8" stroke="{c}" stroke-width="2.3" fill="none" stroke-linecap="round"/><path d="M19.8 3.8V9h-5.2M4.2 20.2V15h5.2" stroke="{c}" stroke-width="2.3" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M9.2 14.6 12 8.4l2.8 6.2M10.2 12.6h3.6" stroke="{c}" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    'fast': '<path d="M2.5 5.5v13l8.5-6.5zM12 5.5v13l8.5-6.5z" fill="{c}"/>',
    'chest': '<path d="M3.5 10.2h17v9.3h-17zM3.5 10.2C3.5 6.6 6.4 4.5 12 4.5s8.5 2.1 8.5 5.7" stroke="{c}" stroke-width="2.1" fill="none" stroke-linejoin="round"/><path d="M10.4 11.6h3.2v3.6h-3.2z" fill="{c}"/>',
    'check': '<path d="M5 12.5l4.5 4.5L19 7" stroke="{c}" stroke-width="3.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    'turn': '<path d="M19.5 12a7.5 7.5 0 1 1-2.2-5.3" stroke="{c}" stroke-width="2.4" fill="none" stroke-linecap="round"/><path d="M19.6 3.6v4.6H15" stroke="{c}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    'leaf': '<path d="M5 19.5C5 11 10 5 20 4c-.8 10-7 15.5-15 15.5zM5 19.5l8.5-8.5" stroke="{c}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    'slash3': '<path d="M5.5 18.5 12 5.5M10 20l6.5-13M14.5 20.5l4.5-9" stroke="{c}" stroke-width="2.6" fill="none" stroke-linecap="round"/>',
    'drop': '<path d="M12 2.9c4.8 6.2 7.2 9.8 7.2 12.7a7.2 7.2 0 0 1-14.4 0c0-2.9 2.4-6.5 7.2-12.7z" fill="{c}"/>',
    'stripes': '<path d="M5 6h14M3.5 12h17M5 18h14" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/>',
    'clock': '<circle cx="12" cy="12" r="8.5" stroke="{c}" stroke-width="2.2" fill="none"/><path d="M12 7.2V12l3.4 2.2" stroke="{c}" stroke-width="2.2" fill="none" stroke-linecap="round"/>',
}
EL = {
    'ไฟ': '#ff6a4d', 'ลม': '#6fe0c8', 'พิษ': '#b98aff', 'ดิน': '#d9a66b', 'สายฟ้า': '#ffe066',
    'น้ำแข็ง': '#9fdcff', 'น้ำ': '#4da6ff', 'แสง': '#fff0a8', 'มืด': '#9a7cff'}
ELG = {  # same shapes as TAGG in index.html (14 box)
    'ไฟ': '<path d="M7 1.5c2.6 2.6 3.8 4.8 3.8 6.7a3.8 3.8 0 0 1-7.6 0c0-1.3.6-2.5 1.6-3.4.2 1.2.8 1.9 1.4 2.1C5.8 5.3 6.2 3.4 7 1.5z" fill="{c}"/>',
    'ลม': '<path d="M1.7 5.3h7a2.1 2.1 0 1 0-2.1-2.1M1.7 9h9.2a2.1 2.1 0 1 1-2.1 2.1" stroke="{c}" stroke-width="1.7" fill="none" stroke-linecap="round"/>',
    'พิษ': '<path d="M2 8.5a3 3 0 1 0 6 0a3 3 0 1 0-6 0M7.3 5a2.2 2.2 0 1 0 4.4 0a2.2 2.2 0 1 0-4.4 0" fill="{c}"/>',
    'ดิน': '<path d="M1.4 12 5.5 4.2l2.7 4.3 1.7-2.4L12.6 12z" fill="{c}"/>',
    'น้ำแข็ง': '<path d="M7 1.5v11M2.2 4.2l9.6 5.6M2.2 9.8l9.6-5.6" stroke="{c}" stroke-width="1.5" fill="none" stroke-linecap="round"/>',
    'น้ำ': '<path d="M7 1.7c2.8 3.6 4.2 5.7 4.2 7.4a4.2 4.2 0 0 1-8.4 0c0-1.7 1.4-3.8 4.2-7.4z" fill="{c}"/>',
    'แสง': '<path d="M4.4 7a2.6 2.6 0 1 0 5.2 0a2.6 2.6 0 1 0-5.2 0M7 1v2M7 11v2M1 7h2M11 7h2M2.8 2.8l1.4 1.4M9.8 9.8l1.4 1.4M2.8 11.2l1.4-1.4M9.8 4.2l1.4-1.4" stroke="{c}" stroke-width="1.3" fill="none" stroke-linecap="round"/>',
    'สายฟ้า': '<path d="M8 1 3 8h3.5L5.5 13 11 5.5H7.5z" fill="{c}"/>',
    'มืด': '<path d="M9.5 1.8a5.2 5.2 0 1 0 2.7 8.9A4.4 4.4 0 0 1 9.5 1.8z" fill="{c}"/>'}


def ic(name, size, c='#fff', style=''):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true" style="display:block;{style}">'
            + GL[name].format(c=c) + '</svg>')


def eldot(el, size=16):
    return (f'<span style="width:{size}px;height:{size}px;border-radius:50%;background:{EL[el]};display:flex;'
            f'align-items:center;justify-content:center;flex:none"><svg width="{round(size * .72)}" height="{round(size * .72)}" '
            f'viewBox="0 0 14 14" aria-hidden="true">{ELG[el].format(c="#1b1226")}</svg></span>')


# ---------------- the scene ----------------
HEROES = [
    dict(id='lion', n='สิงโต', el='แสง', img=(74, 138, 120), hp=.92, en=15, sc=30, uc=3,
         sg='crown', ug='roar', c1='#ff8a66', c2='#b3262c'),
    dict(id='white_tiger', n='เสือขาว', el='ลม', img=(140, 168, 112), hp=.64, sh=.18, gr=.4, st=4, en=60, sc=30,
         uc=4, sg='stance', ug='claw', c1='#62d9c2', c2='#157a69'),
    dict(id='owl_witch', n='แม่มดนกฮูก', el='น้ำแข็ง', img=(206, 134, 116), hp=1, en=40, sc=20, uc=3,
         sg='snow', ug='blizzard', c1='#8fd0ff', c2='#2a5fc0'),
    dict(id='scorpion', n='แมงป่อง', el='พิษ', img=(272, 160, 116), hp=.86, en=45, sc=30, uc=3,
         sg='sting', ug='king', c1='#c79cff', c2='#5a2bb0', main=True),
]
HID = {h['id']: h for h in HEROES}
for h in HEROES:
    w, hh = FACE[h['id']][:2]
    x, y, H = h['img']
    W = H * w / hh
    h['cx'], h['top'], h['bot'] = x + W / 2, y, y + H

FOES = [  # picture, name, box (left, top, width), element, hp, armor, target hero, chips
    dict(img='e_cabbage_slug', n='ทากหมวกกะหล่ำ', box=(396, 222, 104), ty=176, el='น้ำ', hp=.7, ar=1, tgt='owl_witch',
         chips=[('clock', '#2e5fa8', '')]),
    dict(img='e_fruit_ant', n='มดขนผลไม้', box=(508, 134, 92), ty=78, el='ดิน', hp=.55, ar=.4, tgt='lion',
         chips=[('drop', '#9fdcff', '1'), ('drop', '#b98aff', '1')]),
    dict(img='e_scout_ant', n='มดสอดแนมแว่นดำ', box=(582, 198, 86), ty=146, el='ลม', hp=.9, ar=1, tgt='scorpion',
         chips=[]),
    dict(img='e_big_ant', n='บิ๊กแอนท์', box=(650, 128, 140), ty=66, el='ดิน', hp=.82, ar=.75, tgt='white_tiger',
         chips=[('drop', '#b98aff', '3!')], lead=True),
]
TARGET = 1  # the fruit ant has the gold arrow


def chip(g, col, txt, glow=False):
    ring = ';box-shadow:0 0 0 1.5px #ffcc4f,0 0 9px #b98aff' if glow else ''
    inner = ic(g, 11, col)
    t = f'<b style="font-weight:500">{txt}</b>' if txt else ''
    return (f'<span style="display:flex;align-items:center;gap:2px;height:20px;padding:0 5px;border-radius:7px;'
            f'background:rgba(18,10,28,.88);color:#f3eefc;font-size:12px;line-height:1{ring}">{inner}{t}</span>')


def foe_tag(f, hp=None, chips=None, pops=''):
    hp = f['hp'] if hp is None else hp
    chips = f['chips'] if chips is None else chips
    x, y, w = f['box']
    cx = x + w / 2
    lead = f.get('lead')
    bw = 64 if lead else 56
    cs = ''.join(chip(g, c, t.rstrip('!'), t.endswith('!')) for g, c, t in chips)
    bubble = (f'<span style="display:flex;align-items:center;gap:3px;height:24px;padding:0 3px 0 6px;border-radius:14px;'
              f'background:rgba(70,10,24,.9);border:1px solid #ff8f8f">{ic("sword", 12, "#ffc2c2")}'
              f'<span style="width:20px;height:20px;border-radius:50%;{face(f["tgt"], 20)}"></span></span>')
    crown = ('<svg width="14" height="12" viewBox="0 0 14 12" aria-hidden="true"><path d="M1 10 2 3l3 3 2-5 2 5 3-3 1 7z" '
             'fill="#ffcc4f" stroke="#2b160e" stroke-width=".8"/></svg>') if lead else ''
    plate = (f'<div style="display:flex;align-items:center;gap:4px;padding:3px 5px;border-radius:8px;background:rgba(18,10,28,.84)'
             f'{";border:1px solid #ffcc4f" if lead else ""}">{crown}{eldot(f["el"], 14)}'
             f'<div style="display:flex;flex-direction:column;gap:2px">'
             f'<div style="width:{bw}px;height:5px;border-radius:3px;background:#3a1a22"><div style="width:{hp * 100:.0f}%;height:100%;border-radius:3px;background:#ff5f6d"></div></div>'
             f'<div style="width:{bw}px;height:3px;border-radius:2px;background:#2a2f3a"><div style="width:{f["ar"] * 100:.0f}%;height:100%;border-radius:2px;background:#c9d3e0"></div></div>'
             f'</div></div>')
    return (f'<div style="position:absolute;left:{cx:.0f}px;top:{f["ty"]}px;transform:translateX(-50%);display:flex;'
            f'flex-direction:column;align-items:center;gap:3px">{pops}<div style="display:flex;gap:3px;align-items:center">'
            f'{bubble}{cs}</div>{plate}</div>')


def foe_img(f, extra=''):
    x, y, w = f['box']
    return f'<img src="{bl(f["img"])}" alt="{f["n"]}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px{extra}">'


def hero_tag(h):
    cx, top = h['cx'], h['top']
    hp, sh = h['hp'], h.get('sh', 0)
    shd = (f'<div style="position:absolute;left:{min(hp, 1 - sh) * 100:.0f}%;top:0;width:{sh * 100:.0f}%;height:100%;'
           f'background:#f4f4ff"></div>') if sh else ''
    gr = (f'<div style="width:52px;height:3px;border-radius:2px;background:#3a2c18"><div style="width:{h["gr"] * 100:.0f}%;'
          f'height:100%;border-radius:2px;background:#e0a84a"></div></div>') if h.get('gr') is not None else ''
    st = chip('stripes', '#cfe2ff', str(h['st'])) if h.get('st') else ''
    return (f'<div style="position:absolute;left:{cx:.0f}px;top:{top - 22:.0f}px;transform:translateX(-50%);display:flex;'
            f'align-items:center;gap:3px"><div style="display:flex;align-items:center;gap:4px;padding:3px 5px;border-radius:8px;'
            f'background:rgba(18,10,28,.84)">{eldot(h["el"], 14)}<div style="display:flex;flex-direction:column;gap:2px">'
            f'<div style="position:relative;width:52px;height:5px;border-radius:3px;background:#1f3a24;overflow:hidden">'
            f'<div style="width:{hp * 100:.0f}%;height:100%;background:#6be07a"></div>{shd}</div>{gr}</div></div>{st}</div>')


def hero_img(h, glow=''):
    x, y, H = h['img']
    ring_w = 70
    ring = (f'<div style="position:absolute;left:{h["cx"] - ring_w / 2:.0f}px;top:{h["bot"] - 10:.0f}px;width:{ring_w}px;'
            f'height:16px;border-radius:50%;border:2px solid rgba(255,255,255,.4){glow and ";border-color:#bfe6ff;box-shadow:0 0 14px #7fc8ff"}"></div>')
    return ring + (f'<img src="{bl("h_" + h["id"])}" alt="{h["n"]}" style="position:absolute;left:{x}px;top:{y}px;height:{H}px'
                   f'{";filter:drop-shadow(0 0 10px #8fd6ff)" if glow else ""}">')


def move_chip(h, k, size=22):
    if k == 'b':
        bg, g, c = '#5d6b85', 'sword', '#fff'
    elif k == 's':
        bg, g, c = f'linear-gradient(150deg,{h["c1"]},{h["c2"]})', h['sg'], '#fff'
    elif k == 'u':
        bg, g, c = 'linear-gradient(150deg,#ffe9a8,#c98a12)', h['ug'], '#3b1f00'
    else:
        bg, g, c = '#5d5870', 'shield', '#fff'
    return (f'<span style="position:absolute;right:-7px;bottom:-7px;width:{size}px;height:{size}px;border-radius:7px;'
            f'background:{bg};border:2px solid {INK};display:flex;align-items:center;justify-content:center">{ic(g, size - 8, c)}</span>')


def queue(order, active=None, done=()):
    """order: list of (hero id, move) — commanded first, then the defenders; active = index acting now."""
    items = []
    for i, (hid, k) in enumerate(order):
        h = HID[hid]
        cmd = k != 'd'
        on = i == active
        st = [f'position:relative;width:46px;height:46px;border-radius:11px;border:2px solid {GOLD if on else INK};'
              f'box-sizing:border-box;{face(hid, 42)}']
        if not cmd:
            st.append(';filter:grayscale(.75) brightness(.95)')
        if on:
            st.append(';box-shadow:0 0 0 2px #2b160e,0 0 14px 3px rgba(255,210,122,.85);transform:scale(1.1)')
        if i in done:
            st.append(';opacity:.5')
        num = (f'<span style="position:absolute;left:-7px;top:-7px;width:19px;height:19px;border-radius:50%;background:#ffcc4f;'
               f'color:#2b1a00;font-size:12px;font-weight:600;display:flex;align-items:center;justify-content:center;'
               f'border:2px solid {INK};line-height:1">{i + 1}</span>') if cmd else ''
        mark = (f'<span style="position:absolute;right:-27px;top:11px;width:0;height:0;border-top:10px solid transparent;'
                f'border-bottom:10px solid transparent;border-left:14px solid {GOLD};filter:drop-shadow(0 0 1.5px {INK}) '
                f'drop-shadow(0 0 1.5px {INK})"></span>') if on else ''
        ok = (f'<span style="position:absolute;left:12px;top:12px">{ic("check", 18, "#fff")}</span>') if i in done else ''
        items.append(f'<div style="{"".join(st)}">{num}{move_chip(h, k)}{mark}{ok}</div>')
    foe = (f'<div style="position:relative;width:46px;height:46px;border-radius:11px;border:2px solid {INK};box-sizing:border-box;'
           f'background:linear-gradient(#b51c33,#5a0a18);display:flex;align-items:center;justify-content:center">{ic("slash3", 26, "#ffd6dc")}'
           f'<span style="position:absolute;right:-7px;bottom:-7px;min-width:20px;height:20px;padding:0 4px;box-sizing:border-box;border-radius:10px;'
           f'background:#2b0a12;border:2px solid {INK};color:#ffb3be;font-size:12px;font-weight:600;display:flex;align-items:center;'
           f'justify-content:center;line-height:1">4</span></div>')
    return (f'<div style="position:absolute;left:6px;top:54px;padding:9px 8px 10px;display:flex;flex-direction:column;gap:9px;'
            f'border-radius:14px;background:rgba(18,10,28,.55);border:1px solid rgba(232,194,122,.3)">{"".join(items)}'
            f'<div style="height:2px;margin:-2px 2px;border-radius:1px;background:rgba(255,143,143,.6)"></div>{foe}</div>')


def medal(h, x, cmd=None, order=None, free=3, acting=False, dim=False, y=292):
    """round portrait + skill (top) and ult (bottom) icons, like the hero row in Seven Knights."""
    out = []
    lift = 'transform:translateY(-8px);' if acting else ''
    out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:118px;height:96px;{lift}">')
    pr = [f'position:absolute;left:0;top:14px;width:68px;height:68px;border-radius:50%;box-sizing:border-box;{face(h["id"], 62)}'
          f';background-origin:border-box;border:3px solid {"#fff" if cmd == "b" else GOLD};box-shadow:0 0 0 3px {INK},0 4px 0 3px {INK}']
    if cmd == 'b':
        pr.append(',0 0 16px 5px rgba(255,210,122,.8)')
    if acting:
        pr.append(',0 0 18px 6px rgba(143,214,255,.9)')
    out.append(f'<div style="{"".join(pr)}"></div>')
    # tap the face = basic attack: a little sword on the portrait shows it
    out.append(f'<span style="position:absolute;left:-5px;top:62px;width:24px;height:24px;border-radius:50%;'
               f'background:{"#ffcc4f" if cmd == "b" else "rgba(30,22,44,.95)"};border:2px solid {INK};display:flex;'
               f'align-items:center;justify-content:center">{ic("sword", 14, "#2b1a00" if cmd == "b" else "#e9dcc0")}</span>')
    if order:
        out.append(f'<span style="position:absolute;left:-6px;top:6px;width:24px;height:24px;border-radius:50%;background:#ffcc4f;'
                   f'color:#2b1a00;font-size:14px;font-weight:600;display:flex;align-items:center;justify-content:center;'
                   f'border:2px solid {INK};line-height:1">{order}</span>')
    if h.get('main'):
        out.append(f'<span style="position:absolute;left:50px;top:6px;width:22px;height:22px;border-radius:50%;background:#ffcc4f;'
                   f'color:#2b1a00;font-size:13px;display:flex;align-items:center;justify-content:center;border:2px solid {INK};'
                   f'line-height:1">★</span>')
    # skill icon: lit when the energy is there; dark part = energy still missing
    en, sc = h['en'], h['sc']
    miss = max(0, 1 - en / sc)
    sk_on = cmd == 's'
    sk = [f'<div style="position:absolute;left:72px;top:0;width:46px;height:46px;border-radius:10px;box-sizing:border-box;overflow:hidden;'
          f'border:2px solid {GOLD if sk_on else INK};background:linear-gradient(150deg,{h["c1"]},{h["c2"]});display:flex;'
          f'align-items:center;justify-content:center;{"box-shadow:0 0 0 2px #2b160e,0 0 14px 4px rgba(255,210,122,.85);" if sk_on else ""}'
          f'{"opacity:.5;" if dim and not sk_on else ""}">{ic(h["sg"], 28, "#fff")}']
    if miss:
        sk.append(f'<div style="position:absolute;left:0;right:0;top:0;height:{miss * 100:.0f}%;background:rgba(12,8,20,.74)"></div>'
                  f'<span style="position:absolute;left:0;right:0;bottom:2px;text-align:center;font-size:11px;font-weight:500;'
                  f'color:#fff;text-shadow:0 1px 2px #000;line-height:1">{en}/{sc}</span>')
    sk.append('</div>')
    out.append(''.join(sk))
    # ult icon: gold; diamonds = team points free now, number = points it needs
    uc = h['uc']
    u_ok = free >= uc
    u_on = cmd == 'u'
    pips = ''.join(f'<i style="width:5px;height:5px;transform:rotate(45deg);background:{"#fff6d6" if i < free else "transparent"};'
                   f'border:1px solid #fff6d6;box-sizing:border-box"></i>' for i in range(5))
    out.append(f'<div style="position:absolute;left:72px;top:50px;width:46px;height:46px;border-radius:10px;box-sizing:border-box;'
               f'overflow:hidden;border:2px solid {GOLD if u_on else INK};background:linear-gradient(150deg,#ffe9a8,#c98a12);'
               f'{"opacity:.5;" if dim and not u_on else ""}">'
               f'<span style="position:absolute;left:9px;top:4px">{ic(h["ug"], 24, "#3b1f00")}</span>'
               f'<span style="position:absolute;left:0;right:0;bottom:4px;display:flex;justify-content:center;gap:2px">{pips}</span>'
               + ('' if u_ok else '<div style="position:absolute;inset:0;background:rgba(12,8,20,.62)"></div>')
               + f'<span style="position:absolute;right:2px;top:2px;width:15px;height:15px;border-radius:50%;background:{INK};'
               f'color:{GOLD};font-size:10px;font-weight:600;display:flex;align-items:center;justify-content:center;line-height:1">{uc}</span>'
               '</div>')
    out.append('</div>')
    return ''.join(out)


def top_bar(spd='x1', auto=False):
    badge = (f'<div style="position:absolute;left:8px;top:8px;height:38px;padding:0 12px 0 9px;display:flex;align-items:center;gap:7px;'
             f'border-radius:12px;background:rgba(18,10,28,.86);border:1px solid rgba(232,194,122,.4)">{ic("leaf", 18, GOLD)}'
             f'<b style="font-size:16px;font-weight:600;color:#fff">1-1</b><span style="width:1px;height:18px;background:rgba(255,255,255,.25)"></span>'
             f'{ic("turn", 17, "#ddd3ea")}<b style="font-size:16px;font-weight:600;color:{GOLD}">2</b></div>')
    # wave track: wave 1 done, wave 2 now, wave 3, then the reward chest (a boss face on boss stages)
    track = (f'<div style="position:absolute;left:316px;top:8px;width:212px;height:38px;border-radius:19px;background:rgba(18,10,28,.62);'
             f'border:1px solid rgba(232,194,122,.3)">'
             f'<div style="position:absolute;left:24px;right:30px;top:17px;height:4px;border-radius:2px;background:rgba(0,0,0,.55)"></div>'
             f'<div style="position:absolute;left:24px;width:58px;top:17px;height:4px;border-radius:2px;background:{GOLD}"></div>'
             f'<span style="position:absolute;left:12px;top:8px;width:22px;height:22px;border-radius:50%;background:{GOLD};border:2px solid {INK};'
             f'box-sizing:border-box;display:flex;align-items:center;justify-content:center">{ic("check", 13, INK)}</span>'
             f'<span style="position:absolute;left:66px;top:3px;width:32px;height:32px;border-radius:50%;background:{INK};border:3px solid {GOLD};'
             f'box-sizing:border-box;color:{GOLD};font-size:15px;font-weight:600;display:flex;align-items:center;justify-content:center;'
             f'box-shadow:0 0 12px rgba(255,210,122,.8);line-height:1">2</span>'
             f'<span style="position:absolute;left:120px;top:8px;width:22px;height:22px;border-radius:50%;background:#2a2036;border:2px solid #7d6f92;'
             f'box-sizing:border-box;color:#cfc4df;font-size:12px;font-weight:500;display:flex;align-items:center;justify-content:center;line-height:1">3</span>'
             f'<span style="position:absolute;left:170px;top:3px;width:32px;height:32px;border-radius:50%;background:#3a2654;border:2px solid {GOLD};'
             f'box-sizing:border-box;display:flex;align-items:center;justify-content:center">{ic("chest", 18, GOLD)}</span></div>')
    btn = lambda x, y, inner, on=False: (
        f'<div style="position:absolute;left:{x}px;top:{y}px;width:44px;height:44px;border-radius:12px;box-sizing:border-box;'
        f'border:2px solid {INK};background:{"linear-gradient(#ffcf5a,#e59a1c)" if on else "linear-gradient(#5b3f7a,#3a2654)"};'
        f'display:flex;align-items:center;justify-content:center;box-shadow:0 3px 0 {INK}">{inner}</div>')
    right = (btn(744, 8, ic('home', 22)) + btn(794, 8, ic('gear', 22))
             + btn(794, 64, ic('auto', 26, INK if auto else '#fff'), auto)
             + btn(794, 114, f'<b style="font-size:15px;font-weight:600;color:{INK if spd == "x2" else "#fff"}">{spd}</b>', spd == 'x2')
             + btn(794, 164, ic('fast', 20)))
    return badge + track + right


def action_btn(disabled=False):
    f = 'filter:grayscale(.85) brightness(.6);' if disabled else ''
    return (f'<div style="position:absolute;left:750px;top:298px;width:84px;height:84px;border-radius:50%;box-sizing:border-box;'
            f'border:3px solid {INK};background:radial-gradient(circle at 35% 30%,#ff8a5c,#d1291f);color:#fff;display:flex;'
            f'align-items:center;justify-content:center;box-shadow:0 4px 0 {INK};{f}"><b style="font-size:16px;font-weight:600;'
            f'letter-spacing:.5px;text-shadow:0 2px 0 rgba(0,0,0,.45)">ACTION</b></div>')


def arrow(f):
    x, y, w = f['box']
    return (f'<div style="position:absolute;left:{x + w / 2 - 9:.0f}px;top:{f["ty"] - 22}px;width:0;height:0;border-left:9px solid transparent;'
            f'border-right:9px solid transparent;border-top:13px solid {GOLD};filter:drop-shadow(0 2px 0 {INK})"></div>')


def scene(mode='plan'):
    act = mode == 'action'
    s = [f'<img src="{bl("bg_garden")}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">']
    for h in HEROES:
        s.append(hero_img(h, glow=act and h['id'] == 'owl_witch'))
    hp_now = {0: .6, 1: .32, 2: .8} if act else {}
    for i, f in enumerate(FOES):
        s.append(foe_img(f))
    if act:  # snow streak from the owl witch to the target, burst and flakes
        s.append('<svg width="844" height="390" viewBox="0 0 844 390" style="position:absolute;left:0;top:0" aria-hidden="true">'
                 '<defs><linearGradient id="sn" x1="0" x2="1"><stop offset="0" stop-color="#bfe8ff" stop-opacity="0"/>'
                 '<stop offset=".5" stop-color="#e8f7ff"/><stop offset="1" stop-color="#ffffff"/></linearGradient>'
                 '<radialGradient id="bu"><stop offset="0" stop-color="#ffffff" stop-opacity=".95"/><stop offset=".45" stop-color="#a8dcff" stop-opacity=".6"/>'
                 '<stop offset="1" stop-color="#7fc8ff" stop-opacity="0"/></radialGradient></defs>'
                 '<path d="M300 196 Q430 112 548 176" stroke="url(#sn)" stroke-width="7" fill="none" stroke-linecap="round"/>'
                 '<path d="M300 196 Q430 112 548 176" stroke="#ffffff" stroke-width="2" fill="none" stroke-linecap="round" opacity=".9"/>'
                 '<circle cx="554" cy="178" r="74" fill="url(#bu)"/><circle cx="448" cy="252" r="38" fill="url(#bu)" opacity=".8"/>'
                 '<circle cx="625" cy="236" r="38" fill="url(#bu)" opacity=".8"/></svg>')
        for x, y, sz, r in [(520, 150, 22, 10), (590, 196, 18, -20), (536, 214, 14, 30), (602, 140, 15, 0), (470, 236, 12, 15),
                            (650, 222, 12, -10), (500, 190, 10, 40)]:
            s.append(f'<span style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg)">{ic("snow", sz, "#ffffff")}</span>')
    for i, f in enumerate(FOES):
        chips = None
        pops = ''
        if act and i == 1:
            chips = [('drop', '#9fdcff', '3!'), ('drop', '#b98aff', '1')]
            pops = (f'<span style="font-size:15px;font-weight:600;color:#bfe8ff;-webkit-text-stroke:3px #10223a;paint-order:stroke fill;'
                    f'line-height:1;margin-left:28px">+2</span>')
        s.append(foe_tag(f, hp=hp_now.get(i), chips=chips, pops=pops))
    s.append(f'<span style="position:absolute;left:{FOES[3]["box"][0] + 70}px;top:{FOES[3]["box"][1] + 100}px;transform:translateX(-50%);'
             f'font-size:13px;font-weight:600;color:{GOLD};-webkit-text-stroke:3px {INK};paint-order:stroke fill">บิ๊กแอนท์</span>')
    s.append(arrow(FOES[TARGET]))
    for h in HEROES:
        s.append(hero_tag(h))
    if act:  # big slanted damage numbers like Seven Knights
        num = lambda x, y, t, size, col: (
            f'<span style="position:absolute;left:{x}px;top:{y}px;transform:translateX(-50%) skewX(-10deg);font-size:{size}px;font-weight:600;'
            f'font-style:italic;color:{col};-webkit-text-stroke:{max(4, size // 9)}px #1d0f2e;paint-order:stroke fill;'
            f'text-shadow:0 4px 0 #1d0f2e;line-height:1;letter-spacing:-1px">{t}</span>')
        s.append(num(536, 148, '1,986', 48, '#ffffff'))
        s.append(num(446, 214, '772', 28, '#d4eeff'))
        s.append(num(628, 196, '772', 28, '#d4eeff'))
        # move name banner (who is acting + the move)
        s.append(f'<div style="position:absolute;left:330px;top:54px;height:36px;width:184px;transform:skewX(-12deg);border-radius:8px;'
                 f'background:linear-gradient(90deg,rgba(42,95,192,.96),rgba(18,10,28,.92));border:1px solid #9fdcff;'
                 f'box-shadow:0 0 14px rgba(127,200,255,.6)"></div>'
                 f'<span style="position:absolute;left:316px;top:50px;width:44px;height:44px;border-radius:50%;box-sizing:border-box;'
                 f'border:3px solid #9fdcff;{face("owl_witch", 38)}"></span>'
                 f'<span style="position:absolute;left:368px;top:58px;font-size:17px;font-weight:500;color:#fff;line-height:28px;'
                 f'text-shadow:0 2px 0 rgba(0,0,0,.5)">หิมะกัดลึก</span>')
    # left: the round's order — commanded heroes in tap order, then the ones that will defend, then the enemy turn
    order = [('owl_witch', 's'), ('scorpion', 'b'), ('lion', 'd'), ('white_tiger', 'd')]
    s.append(queue(order, active=0 if act else None))
    s.append(top_bar('x2' if act else 'x1'))
    cmds = {'owl_witch': ('s', 1), 'scorpion': ('b', 2)}
    for i, h in enumerate(HEROES):
        c, o = cmds.get(h['id'], (None, None))
        s.append(medal(h, 236 + i * 128, cmd=c, order=o, free=3, acting=act and h['id'] == 'owl_witch', dim=act))
    s.append(action_btn(disabled=act))
    return ''.join(s)


def board(name, title, w, h, inner, bg='#22301a'):
    html = f'''<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Mitr:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#120c1a}}
</style>
</helmet>
<div style="position: relative; width: {w}px; height: {h}px; overflow: hidden; background: {bg}; color: #f3eefc; font-family: {FONT}">
{inner}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{
    return {{}};
  }}
}}
</script>
</body>
</html>
'''
    open(f'{OUT}/{name}.dc.html', 'w', encoding='utf-8').write(html)
    print('wrote', name, len(html))


# ---------------- guide board: now vs Seven Knights-style, with numbered pins ----------------
LEGEND = [
    ('ลำดับรอบนี้ (ซ้าย)', 'หน้าฮีโร่เรียงตามที่สั่ง + ไอคอนท่า · ตัวที่ไม่สั่งเป็นโล่เทา (ตั้งรับ) · ท้ายแถวคือตาศัตรู'),
    ('แถบคลื่น (บน)', 'คลื่น 1 → 2 → 3 → หีบรางวัล · ด่านบอสจบที่หน้าบอส · มุมซ้ายบนบอกด่านกับรอบ'),
    ('ป้ายบนหัวฮีโร่', 'ธาตุ + เลือด (โล่ ความแค้น ลายเสือ) แบบเดียวกับป้ายศัตรู'),
    ('แตะศัตรู = เลือกเป้า', 'ลูกศรทองบอกเป้า · ท่าที่สั่งหลังจากนั้นไปที่ตัวนี้'),
    ('แถวฮีโร่ (ล่าง)', 'ทุกตัวโชว์ท่าพร้อมกัน ไม่ต้องเลือกตัวก่อน · แตะหน้า = ตีธรรมดา · แตะไอคอน = สกิล/อัลติ · แตะซ้ำ = ยกเลิก · กดค้าง = ดูข้อมูล'),
    ('ไอคอนบอกว่าใช้ได้ไหม', 'สกิลมืด = พลังงานไม่พอ (เลข 15/30) · อัลติมีเม็ดแต้มทีมกับเลขที่ต้องใช้'),
    ('ปุ่มด้านขวา', 'ออโต้ · x2 (มีในเกมแล้ว) · FAST ย่อเอฟเฟกต์ (ใหม่)'),
    ('ACTION', 'มุมขวาล่างเหมือนเดิม'),
    ('ช่วงลงมือ (ภาพที่ 2)', 'ตัวที่กำลังเล่นสว่างในแถบซ้าย · ชื่อท่าขึ้นบน · เลขดาเมจใหญ่ เอียง ขอบหนา'),
]
PINS = [(34, 46), (422, 4), (122, 96), (548, 40), (300, 300), (356, 286), (816, 220), (792, 296)]


def guide():
    sc = 600 / 844
    pin = lambda n, x, y: (f'<span style="position:absolute;left:{24 + x * sc - 13:.0f}px;top:{446 + y * sc - 13:.0f}px;width:26px;height:26px;'
                           f'border-radius:50%;background:#ff4d6d;border:2px solid #fff;color:#fff;font-size:14px;font-weight:600;'
                           f'display:flex;align-items:center;justify-content:center;box-shadow:0 2px 6px rgba(0,0,0,.6);line-height:1">{n}</span>')
    lab = lambda x, y, t, c: (f'<span style="position:absolute;left:{x}px;top:{y}px;height:28px;padding:0 12px;border-radius:14px;'
                              f'background:{c};color:#1b1226;font-size:15px;font-weight:600;display:flex;align-items:center">{t}</span>')
    s = [f'<div style="position:absolute;left:24px;top:16px;font-size:27px;font-weight:600;color:{GOLD}">Seven Knights → ฉากต่อสู้ของเรา</div>',
         '<div style="position:absolute;left:24px;top:58px;font-size:15px;color:#c9bfd8">ยืมการจัดหน้าจอมาใช้ ภาพเป็นของเราเอง · '
         'กติกาเดิมทั้งหมด: วางแผน → ACTION · ตัวที่ไม่สั่ง = ตั้งรับ</div>',
         lab(24, 92, 'ตอนนี้', '#c9bfd8'),
         f'<img src="{bl("shot_now")}" alt="ฉากต่อสู้ตอนนี้" style="position:absolute;left:24px;top:126px;width:600px;height:277px;'
         f'border-radius:12px;object-fit:cover">',
         lab(24, 412, 'แบบใหม่ คล้าย Seven Knights', GOLD),
         f'<div style="position:absolute;left:24px;top:446px;width:600px;height:277px;border-radius:12px;overflow:hidden">'
         f'<div style="position:absolute;left:0;top:0;width:844px;height:390px;transform:scale({sc:.4f});transform-origin:0 0;'
         f'background:#22301a">{scene("plan")}</div></div>']
    for i, (x, y) in enumerate(PINS):
        s.append(pin(i + 1, x, y))
    items = []
    for i, (t, d) in enumerate(LEGEND):
        d = d.replace('FAST', '<span style="display:inline-flex;vertical-align:-3px;padding:2px 3px;border-radius:5px;background:#3a2654">'
                      + ic('fast', 13) + '</span>')
        items.append(f'<div style="display:flex;gap:12px">'
                     f'<span style="flex:none;width:30px;height:30px;border-radius:50%;background:#ff4d6d;border:2px solid #fff;'
                     f'box-sizing:border-box;color:#fff;font-size:15px;font-weight:600;display:flex;align-items:center;justify-content:center;'
                     f'line-height:1">{i + 1}</span><div><div style="font-size:18px;font-weight:500;color:#fff;line-height:1.3">{t}</div>'
                     f'<div style="font-size:15px;color:#c9bfd8;line-height:1.45;margin-top:2px">{d}</div></div></div>')
    s.append(f'<div style="position:absolute;left:660px;top:96px;width:596px;display:flex;flex-direction:column;gap:15px">{"".join(items)}</div>')
    return ''.join(s)


if __name__ == '__main__':
    board('SK_Battle_Plan', 'แบบ 7K หน้าวางแผน', 844, 390, scene('plan'))
    board('SK_Battle_Action', 'แบบ 7K ช่วงลงมือ', 844, 390, scene('action'))
    board('SK_Guide', 'แบบ 7K เทียบของเดิม', 1280, 748, guide(), bg='#120c1a')
