#!/usr/bin/env python3
"""Seven Knights-style menu boards (draft, waiting for the owner's OK).
Owner 2026-12-19 22:57: "หน้าเมนูอื่นๆด้วยสิ" after the battle boards. Layout ideas taken from Seven Knights Re:BIRTH
screenshots (town-square lobby with labelled places, diamond back/home buttons, cream selected tabs, gold main button
bottom-right, hero strip along the bottom, heroes standing on glowing rings, parchment world map, summon keeper + banner,
winged victory stars). All art is ours. Writes SK_Lobby, SK_Hero, SK_Team, SK_Map, SK_Summon, SK_Result, SK_Bag .dc.html.
Run: python3 design/ui_canvas/gen_sk_menus.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_sk as G  # noqa: E402  (helpers: face, ic, eldot, chip, board, bl, GL, EL, INK, GOLD)

INK, GOLD, bl, ic, face, eldot = G.INK, G.GOLD, G.bl, G.ic, G.face, G.eldot
G.GL.update({
    'back': '<path d="M15 4.5 7.5 12l7.5 7.5" stroke="{c}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    'heroes': '<circle cx="12" cy="7.5" r="4" fill="{c}"/><path d="M4 21c0-4.6 3.6-7.6 8-7.6s8 3 8 7.6z" fill="{c}"/>',
    'team': '<circle cx="8" cy="8" r="3.2" fill="{c}"/><circle cx="16.5" cy="8" r="3.2" fill="{c}"/><path d="M1.8 20c0-4 2.8-6.4 6.2-6.4s6.2 2.4 6.2 6.4zM10.6 20c.2-3.9 2.7-6.4 5.9-6.4 3.4 0 5.7 2.4 5.7 6.4z" fill="{c}"/>',
    'bag': '<path d="M5 9h14l-1.2 11.5H6.2z" fill="{c}"/><path d="M8.5 9V7a3.5 3.5 0 0 1 7 0v2" stroke="{c}" stroke-width="2" fill="none"/>',
    'book': '<path d="M4 4.5h6.5c1 0 1.5.6 1.5 1.5v14c0-.9-.6-1.5-1.5-1.5H4zM20 4.5h-6.5c-1 0-1.5.6-1.5 1.5v14c0-.9.6-1.5 1.5-1.5H20z" fill="{c}"/>',
    'mail': '<path d="M3 6h18v12.5H3z" fill="{c}"/><path d="M3.5 6.8 12 13l8.5-6.2" stroke="#2a1b47" stroke-width="1.6" fill="none"/>',
    'gem': '<path d="M6.5 4h11L22 9.5 12 21 2 9.5z" fill="{c}"/><path d="M2.4 9.5h19.2M9 4.2 12 20.5 15 4.2M6.5 4.2 9 9.5 12 4.3 15 9.5l2.5-5.3" stroke="rgba(255,255,255,.6)" stroke-width="1" fill="none" stroke-linejoin="round"/>',
    'tree': '<circle cx="12" cy="4.6" r="2.6" fill="{c}"/><circle cx="5" cy="13" r="2.6" fill="{c}"/><circle cx="19" cy="13" r="2.6" fill="{c}"/><circle cx="12" cy="19.6" r="2.6" fill="{c}"/><path d="M12 4.6 5 13l7 6.6 7-6.6z" stroke="{c}" stroke-width="1.8" fill="none"/>',
    'play': '<path d="M7.5 4.5v15l12-7.5z" fill="{c}"/>',
    'star': '<path d="M12 2.5l2.9 6.2 6.6.8-4.9 4.6 1.3 6.6L12 17.4l-5.9 3.3 1.3-6.6L2.5 9.5l6.6-.8z" fill="{c}"/>',
    'filter': '<path d="M3.5 5h17l-6.6 8v6l-3.8 1.6V13z" fill="{c}"/>',
    'lock': '<path d="M6 10.5h12v10H6z" fill="{c}"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5" stroke="{c}" stroke-width="2.2" fill="none"/>',
    'summon': '<path d="M12 1.8l2.1 6.6 6.6 2.1-6.6 2.1-2.1 6.6-2.1-6.6-6.6-2.1 6.6-2.1z" fill="{c}"/><path d="M19 15.5l.9 2.6 2.6.9-2.6.9-.9 2.6-.9-2.6-2.6-.9 2.6-.9z" fill="{c}"/>',
    'shop': '<path d="M3 9.5 5 4h14l2 5.5c0 1.4-1.2 2.5-2.7 2.5s-2.6-1.1-2.6-2.5c0 1.4-1.2 2.5-2.7 2.5S9.3 10.9 9.3 9.5C9.3 10.9 8.2 12 6.7 12S3 10.9 3 9.5z" fill="{c}"/><path d="M5 13v7.5h14V13" stroke="{c}" stroke-width="2" fill="none"/>',
    'mission': '<path d="M5 3.5h14v17H5z" fill="{c}"/><path d="M8 8.5l1.6 1.6L12.5 7M8 14.5l1.6 1.6 2.9-3.1M14 9h2.6M14 15h2.6" stroke="#2a1b47" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    'map': '<path d="M2.5 5.5 8.5 3l7 2.5 6-2.5v15.5l-6 2.5-7-2.5-6 2.5z" fill="{c}"/><path d="M8.5 3v15.5M15.5 5.5V21" stroke="#2a1b47" stroke-width="1.4"/>',
    'swap': '<path d="M4 8h13l-3.5-3.5M20 16H7l3.5 3.5" stroke="{c}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    'calendar': '<path d="M3.5 6h17v14.5h-17z" fill="{c}"/><path d="M3.5 10.5h17" stroke="#2a1b47" stroke-width="1.6"/><path d="M8 3.5v4M16 3.5v4" stroke="{c}" stroke-width="2.2" stroke-linecap="round"/>',
    'trophy': '<path d="M7 3.5h10v6a5 5 0 0 1-10 0z" fill="{c}"/><path d="M7 5.5H3.5c0 3 1.5 5 3.8 5.3M17 5.5h3.5c0 3-1.5 5-3.8 5.3" stroke="{c}" stroke-width="1.8" fill="none"/><path d="M10.5 14h3v3.5h3.5v3h-10v-3h3.5z" fill="{c}"/>',
    'fang': '<path d="M5 3.5c0 7 2.5 12.5 7 17 4.5-4.5 7-10 7-17-2.2 1.6-4.5 2.4-7 2.4S7.2 5.1 5 3.5z" fill="{c}"/>',
    'clock2': '<circle cx="12" cy="12.5" r="8.5" stroke="{c}" stroke-width="2.2" fill="none"/><path d="M12 7.5v5l3.2 2" stroke="{c}" stroke-width="2.2" fill="none" stroke-linecap="round"/>',
    'chev2': '<path d="M5 5l7 7-7 7M12 5l7 7-7 7" stroke="{c}" stroke-width="2.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
})

PURPLE = ('radial-gradient(ellipse 75% 62% at 50% 60%, #a789df 0%, #6b4ba8 30%, #3c2867 62%, #1d1233 100%)')
NAVY = ('radial-gradient(ellipse 80% 70% at 35% 25%, #2d3366 0%, #161b38 55%, #0b0e1d 100%)')
GOLDBTN = 'linear-gradient(#fff1bd 0%, #f6cf62 46%, #dc9f33 100%)'
CREAM = 'linear-gradient(#fdf6e3, #ead6a6)'
LINE_C = {'แผล': '#b98aff', 'รับแทน': '#6fb7ff', 'มงกุฎ': '#ffcc4f', 'ขบวนการ': '#ff7a5c', 'ส่งไม้': '#6fe0c8',
          'ทุบเกราะ': '#d9a66b', 'ทั่วไป': '#a9b6c8'}
ROSTER = [  # id, name, element, line
    ('scorpion', 'แมงป่อง', 'พิษ', 'แผล'), ('owl_witch', 'แม่มดนกฮูก', 'น้ำแข็ง', 'แผล'),
    ('white_tiger', 'เสือขาว', 'ลม', 'รับแทน'), ('lion', 'สิงโต', 'แสง', 'มงกุฎ'), ('red', 'แดง', 'ไฟ', 'ขบวนการ'),
    ('spider', 'แมงมุม', 'พิษ', 'แผล'), ('wolf', 'หมาป่า', 'น้ำแข็ง', 'มงกุฎ'), ('bat', 'ค้างคาว', 'มืด', 'แผล'),
    ('hyena', 'ไฮยีน่า', 'พิษ', 'แผล'), ('dragonfly_fairy', 'นางฟ้าแมลงปอ', 'ลม', 'แผล')]
RN = {r[0]: r for r in ROSTER}
FULL = {'lion': (336, 420), 'white_tiger': (338, 420), 'owl_witch': (303, 311), 'scorpion': (321, 420), 'bat': (195, 420),
        'dragonfly_fairy': (381, 420), 'hyena': (357, 420), 'red': (292, 420), 'spider': (351, 420), 'wolf': (304, 420)}


def A(x, y, inner, extra=''):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;{extra}">{inner}</div>'


def sparkles(pts, c='#ffffff'):
    return ''.join(f'<span style="position:absolute;left:{x}px;top:{y}px;opacity:{o}">{ic("summon", s, c)}</span>'
                   for x, y, s, o in pts)


def diamond(x, y, glyph, size=44, label=None, dot=False, gold_fill=False):
    fill = 'linear-gradient(135deg,#ffe9a8,#c98a12)' if gold_fill else 'linear-gradient(135deg,#46336e,#1c1331)'
    lab = (f'<span style="position:absolute;left:50%;top:{size + 1}px;transform:translateX(-50%);font-size:12px;color:#fff;'
           f'white-space:nowrap;text-shadow:0 1px 2px #000,0 0 4px #000;line-height:1.1">{label}</span>') if label else ''
    d = (f'<span style="position:absolute;right:2px;top:2px;width:11px;height:11px;border-radius:50%;background:#ff3b52;'
         f'border:2px solid #fff"></span>') if dot else ''
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{size}px;height:{size}px">'
            f'<div style="position:absolute;inset:{size * .14:.0f}px;transform:rotate(45deg);border-radius:{size * .16:.0f}px;'
            f'background:{fill};border:2px solid {GOLD};box-shadow:0 0 0 2px {INK},0 3px 7px rgba(0,0,0,.55)"></div>'
            f'<span style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">'
            f'{ic(glyph, round(size * .44), INK if gold_fill else "#fff")}</span>{d}{lab}</div>')


def round_btn(x, y, glyph, label=None, size=44, dot=False, on=False):
    lab = (f'<span style="position:absolute;left:50%;top:{size + 1}px;transform:translateX(-50%);font-size:11px;color:#fff;'
           f'white-space:nowrap;text-shadow:0 1px 2px #000,0 0 4px #000">{label}</span>') if label else ''
    d = (f'<span style="position:absolute;right:0;top:0;width:11px;height:11px;border-radius:50%;background:#ff3b52;'
         f'border:2px solid #fff"></span>') if dot else ''
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{size}px;height:{size}px;border-radius:50%;box-sizing:border-box;'
            f'background:{"linear-gradient(#ffe9a8,#d9a032)" if on else "radial-gradient(circle at 40% 30%,#4a3a72,#1c1331)"};'
            f'border:2px solid {GOLD};box-shadow:0 0 0 2px {INK},0 3px 6px rgba(0,0,0,.5);display:flex;align-items:center;'
            f'justify-content:center">{ic(glyph, round(size * .46), INK if on else "#fff")}{d}{lab}</div>')


def header(title, help=True, sub=None):
    hp = (f'<span style="display:flex;align-items:center;gap:6px;height:32px;padding:0 13px 0 4px;border-radius:16px;'
          f'background:rgba(14,10,24,.6);border:2px solid rgba(255,240,200,.7);color:#fff;font-size:14px">'
          f'<span style="width:24px;height:24px;border-radius:50%;background:#ffd25a;color:{INK};font-weight:700;display:flex;'
          f'align-items:center;justify-content:center;line-height:1">?</span>ช่วย</span>') if help else ''
    sb = f'<span style="font-size:14px;color:#e9dcff;opacity:.9">{sub}</span>' if sub else ''
    return (diamond(6, 4, 'back', 48) +
            f'<div style="position:absolute;left:60px;top:10px;display:flex;align-items:center;gap:10px">'
            f'<b style="font-size:21px;font-weight:600;color:#fff;text-shadow:0 2px 4px rgba(0,0,0,.6);white-space:nowrap">{title}</b>'
            f'{sb}{hp}</div>')


def coin(s=20):
    return (f'<span style="width:{s}px;height:{s}px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3b0,#f2b931 60%,#b97a10);'
            f'border:1.5px solid #8a5a08;box-sizing:border-box;display:inline-block;flex:none"></span>')


def crystal(s=20):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true" style="display:block;flex:none">'
            f'<path d="M12 2 20 9 12 22 4 9z" fill="#5fb6ff"/><path d="M4 9h16M12 2v20" stroke="#d9f0ff" stroke-width="1"/></svg>')


def ticket(s=20):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true" style="display:block;flex:none">'
            f'<path d="M3 6h18v4a2 2 0 0 0 0 4v4H3v-4a2 2 0 0 0 0-4z" fill="#c79cff"/><path d="M9 7.5v9" stroke="#fff" stroke-width="1.4" stroke-dasharray="1.6 1.6"/></svg>')


def curr(items=None, home=True):
    items = items or [(coin(), '24,800'), (crystal(), '3,200')]
    pills = ''.join(
        f'<span style="display:flex;align-items:center;gap:6px;height:30px;padding:0 4px 0 6px;border-radius:15px;'
        f'background:rgba(14,10,24,.78);border:1px solid rgba(255,255,255,.16);color:#fff;font-size:14px;font-weight:500">'
        f'{i}<span style="min-width:46px;text-align:right">{v}</span><span style="width:22px;height:22px;border-radius:50%;'
        f'background:#fff;color:{INK};font-weight:700;display:flex;align-items:center;justify-content:center;font-size:16px;'
        f'line-height:1">+</span></span>' for i, v in items)
    out = f'<div style="position:absolute;right:{62 if home else 10}px;top:11px;display:flex;gap:8px">{pills}</div>'
    if home:
        out += diamond(790, 4, 'home', 48)
    return out


def gold_btn(x, y, w, h, label, sub=None, cost=None, chev=True, fs=19):
    c = (f'<span style="display:flex;align-items:center;gap:4px;height:26px;padding:0 8px;border-radius:13px;background:rgba(60,36,0,.22);'
         f'font-size:13px">{cost}</span>') if cost else ''
    s = f'<small style="display:block;font-size:11px;font-weight:500;opacity:.8;line-height:1">{sub}</small>' if sub else ''
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;border-radius:14px;'
            f'background:{GOLDBTN};border:2px solid #fff4cf;box-shadow:0 0 0 2px {INK},0 4px 0 2px {INK},0 8px 14px rgba(0,0,0,.4);'
            f'display:flex;align-items:center;justify-content:center;gap:10px;color:#3b2400;font-weight:600">{c}'
            f'<span style="font-size:{fs}px;line-height:1.15;text-align:center">{label}{s}</span>'
            f'{ic("chev2", 20, "#6b4300") if chev else ""}</div>')


def white_pill(x, y, label, glyph=None, w=None, h=44):
    g = ic(glyph, 18, '#2b2340') if glyph else ''
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;{f"width:{w}px;" if w else ""}height:{h}px;box-sizing:border-box;'
            f'padding:0 16px;border-radius:{h // 2}px;background:linear-gradient(#ffffff,#e4dff0);border:2px solid #fff;'
            f'box-shadow:0 0 0 2px {INK},0 3px 0 2px {INK};display:flex;align-items:center;justify-content:center;gap:7px;'
            f'color:#2b2340;font-size:15px;font-weight:500;white-space:nowrap">{g}{label}</div>')


def tab(label, on=False, glyph=None, w=150, h=40, lock=False):
    g = ic(glyph, 18, INK if on else '#e9e0f5') if glyph else ''
    lk = ic('lock', 14, '#bdb3cf') if lock else ''
    return (f'<div style="width:{w}px;height:{h}px;box-sizing:border-box;border-radius:11px;display:flex;align-items:center;'
            f'justify-content:center;gap:8px;font-size:15px;font-weight:{600 if on else 500};'
            f'{"background:" + CREAM + ";color:#3b2a14;border:2px solid #fffaf0;box-shadow:0 0 0 2px " + INK + ",0 0 12px rgba(255,220,150,.5)" if on else "background:rgba(22,16,38,.8);color:#e9e0f5;border:1px solid rgba(232,194,122,.38)"}">'
            f'{g}{label}{lk}</div>')


def hero_full(hid, x, y, h, extra=''):
    return f'<img src="{bl("h_" + hid)}" alt="{RN[hid][1]}" style="position:absolute;left:{x}px;top:{y}px;height:{h}px{extra}">'


def hero_w(hid, h):
    w, hh = FULL[hid]
    return h * w / hh


def ring(cx, cy, w=100, col='#7fc8ff'):
    return (f'<div style="position:absolute;left:{cx - w / 2:.0f}px;top:{cy - w * .11:.0f}px;width:{w}px;height:{w * .22:.0f}px;'
            f'border-radius:50%;border:3px solid {col};box-shadow:0 0 16px {col},inset 0 0 12px {col};'
            f'background:radial-gradient(ellipse,rgba(255,255,255,.35),rgba(255,255,255,0) 70%)"></div>')


def magic_circle(cx, cy, r, op=.28, c='#ffe8ff'):
    ticks = ''.join(f'<path d="M{cx + r * .86 * __import__("math").cos(a * 3.14159 / 18):.1f} {cy + r * .86 * __import__("math").sin(a * 3.14159 / 18):.1f} '
                    f'L{cx + r * .95 * __import__("math").cos(a * 3.14159 / 18):.1f} {cy + r * .95 * __import__("math").sin(a * 3.14159 / 18):.1f}" '
                    f'stroke="{c}" stroke-width="1.5"/>' for a in range(36))
    return (f'<svg width="844" height="390" viewBox="0 0 844 390" style="position:absolute;left:0;top:0;opacity:{op}" aria-hidden="true">'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="{c}" stroke-width="2" fill="none"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * .8:.0f}" stroke="{c}" stroke-width="1.2" fill="none" stroke-dasharray="4 6"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * .45:.0f}" stroke="{c}" stroke-width="1.5" fill="none"/>{ticks}'
            f'<path d="M{cx} {cy - r * .8:.0f}L{cx + r * .69:.0f} {cy + r * .4:.0f}L{cx - r * .69:.0f} {cy + r * .4:.0f}z'
            f'M{cx} {cy + r * .8:.0f}L{cx + r * .69:.0f} {cy - r * .4:.0f}L{cx - r * .69:.0f} {cy - r * .4:.0f}z" stroke="{c}" stroke-width="1.2" fill="none"/></svg>')


def horizon(y, op=.55):
    return (f'<div style="position:absolute;left:0;right:0;top:{y}px;height:2px;background:linear-gradient(90deg,rgba(255,220,255,0),'
            f'rgba(255,230,255,{op}),rgba(255,220,255,0))"></div>'
            f'<div style="position:absolute;left:0;right:0;top:{y}px;bottom:0;background:linear-gradient(rgba(255,255,255,.05),rgba(0,0,0,.18))"></div>')


def card(hid, w=60, h=70, sel=False, lv=True, name=True, tag=None):
    _, nm, el, ln = RN[hid]
    t = (f'<span style="position:absolute;left:0;right:0;top:22px;text-align:center;font-size:11px;color:#ffb3c0;font-weight:600;'
         f'text-shadow:0 1px 2px #000">{tag}</span>') if tag else ''
    return (f'<div style="position:relative;width:{w}px;height:{h}px;box-sizing:border-box;border-radius:8px;overflow:hidden;flex:none;'
            f'border:2px solid {GOLD if sel else "#4a3d63"};{"box-shadow:0 0 0 2px " + INK + ",0 0 12px rgba(255,210,122,.9);" if sel else ""}'
            f'background:#241a36">'
            f'<div style="position:absolute;left:0;top:0;width:{w - 4}px;height:{h - 18}px;{face(hid, w - 4, h - 18, 1.0)}"></div>'
            f'<span style="position:absolute;left:2px;top:2px">{eldot(el, 15)}</span>'
            + (f'<span style="position:absolute;right:3px;top:{h - 34}px;font-size:10px;font-weight:600;color:#fff;text-shadow:0 1px 2px #000">80</span>' if lv else '')
            + f'<div style="position:absolute;left:0;right:0;bottom:0;height:16px;background:#130d1f;border-top:2px solid {LINE_C[ln]};'
            f'font-size:10px;color:#fff;text-align:center;line-height:14px;white-space:nowrap;overflow:hidden">{nm if name else ""}</div>{t}</div>')


def strip(x, y, ids, sel=None, w=60, h=70, gap=6, tags=None):
    tags = tags or {}
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;right:0;display:flex;gap:{gap}px;overflow:hidden">'
            + ''.join(card(i, w, h, i == sel, tag=tags.get(i)) for i in ids) + '</div>')


# ------------------------------------------------------------------ 1. lobby
def lobby():
    s = [f'<img src="{bl("bg_iso_garden")}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">']
    sh = lambda cx, cy, w: (f'<div style="position:absolute;left:{cx - w / 2:.0f}px;top:{cy - 8}px;width:{w}px;height:16px;border-radius:50%;'
                            f'background:radial-gradient(ellipse,rgba(60,30,0,.42),rgba(60,30,0,0) 70%)"></div>')
    for hid, x, y, h in [('owl_witch', 214, 132, 112), ('scorpion', 352, 118, 156), ('white_tiger', 492, 142, 132)]:
        s.append(sh(x + hero_w(hid, h) / 2, y + h - 4, hero_w(hid, h) * .8))
        s.append(hero_full(hid, x, y, h))
    # places in the garden, labelled like Seven Knights' town buildings
    def place(cx, cy, label, glyph, dot=False):
        d = (f'<span style="position:absolute;right:-5px;top:-5px;width:12px;height:12px;border-radius:50%;background:#ff3b52;'
             f'border:2px solid #fff"></span>') if dot else ''
        return (f'<div style="position:absolute;left:{cx}px;top:{cy}px;transform:translateX(-50%);display:flex;flex-direction:column;'
                f'align-items:center"><span style="position:relative;display:flex;align-items:center;gap:6px;height:30px;padding:0 12px 0 6px;'
                f'border-radius:8px;background:rgba(18,12,30,.84);border:1px solid rgba(255,232,180,.55);color:#fff;font-size:15px;'
                f'font-weight:500;white-space:nowrap;box-shadow:0 2px 6px rgba(0,0,0,.45)"><span style="width:22px;height:22px;'
                f'transform:rotate(45deg);border-radius:5px;background:linear-gradient(135deg,#ffe9a8,#c98a12);display:flex;'
                f'align-items:center;justify-content:center"><span style="transform:rotate(-45deg)">{ic(glyph, 13, INK)}</span></span>'
                f'{label}{d}</span><span style="width:0;height:0;border-left:7px solid transparent;border-right:7px solid transparent;'
                f'border-top:8px solid rgba(255,232,180,.85)"></span></div>')
    s.append(place(612, 54, 'ซัมมอน', 'summon'))
    s.append(place(160, 92, 'ร้านค้า', 'shop'))
    s.append(place(344, 54, 'ภารกิจ', 'check', dot=True))
    s.append(sparkles([(586, 28, 14, .9), (650, 40, 10, .7), (600, 96, 9, .6)], '#fff6c8'))
    # player
    s.append(f'<div style="position:absolute;left:8px;top:6px;width:50px;height:50px;border-radius:50%;box-sizing:border-box;'
             f'border:3px solid {GOLD};box-shadow:0 0 0 2px {INK};{face("scorpion", 44)}"></div>'
             f'<span style="position:absolute;left:14px;top:50px;width:38px;height:17px;border-radius:9px;background:{INK};color:{GOLD};'
             f'font-size:12px;font-weight:600;text-align:center;line-height:17px;border:1px solid {GOLD}">12</span>'
             f'<span style="position:absolute;left:64px;top:17px;font-size:14px;color:#fff;font-weight:500;text-shadow:0 1px 3px #000">ผู้พิทักษ์ป่า</span>')
    s.append(curr(home=False))
    s.append(round_btn(790, 54, 'mail', 'จดหมาย', dot=True))
    s.append(round_btn(790, 120, 'gear', 'ตั้งค่า'))
    # bottom-left menu (diamonds with names)
    for i, (g, lab, dot) in enumerate([('heroes', 'ฮีโร่', False), ('team', 'จัดทีม', False), ('bag', 'กระเป๋า', True), ('book', 'คู่มือ', False)]):
        s.append(diamond(10 + i * 62, 314, g, 54, lab, dot))
    # bottom-right: today's goal + the big go button
    s.append(f'<div style="position:absolute;left:556px;top:254px;width:278px;height:30px;box-sizing:border-box;border-radius:8px;'
             f'background:rgba(18,12,30,.8);display:flex;align-items:center;gap:7px;padding:0 4px 0 9px;color:#fff;font-size:13px">'
             f'{ic("mission", 15, GOLD)}<span style="color:{GOLD}">วันนี้</span>ชนะ 3 ครั้ง<b style="margin-left:auto;font-weight:600">1/3</b>'
             f'<span style="width:24px;height:22px;border-radius:6px;background:#3a2a5a;display:flex;align-items:center;'
             f'justify-content:center">{ic("chev2", 13, "#fff")}</span></div>')
    s.append(gold_btn(556, 292, 278, 88, 'ออกรบ', sub='1-1 สวนบ้าน', fs=24))
    return ''.join(s)


# ------------------------------------------------------------------ 2. hero page
def hero_page():
    s = [f'<div style="position:absolute;inset:0;background:{PURPLE}"></div>', magic_circle(400, 196, 150, .22), horizon(258),
         sparkles([(70, 240, 12, .5), (300, 60, 10, .6), (480, 40, 14, .5), (250, 210, 9, .4), (500, 220, 10, .5)])]
    s.append(header('ฮีโร่'))
    s.append(curr())
    for i, (g, lab, on) in enumerate([('play', 'ดูท่า', False), ('star', 'ตัวหลัก', True), ('gem', 'ชุด 1/3', False)]):
        s.append(round_btn(12, 64 + i * 72, g, lab, 46, on=on))
    # name block
    s.append(f'<div style="position:absolute;left:78px;top:60px;width:222px;display:flex;flex-direction:column;align-items:center;gap:5px">'
             f'<span style="height:22px;padding:0 14px;border-radius:11px;background:linear-gradient(90deg,#c96bff,#7a3cff);color:#fff;'
             f'font-size:13px;font-weight:500;display:flex;align-items:center;gap:5px;box-shadow:0 0 10px rgba(185,138,255,.7)">'
             f'{ic("drop", 12, "#fff")}สายแผล · พิษ</span>'
             f'<div style="position:relative;width:206px;height:44px;display:flex;align-items:center;justify-content:center">'
             f'<div style="position:absolute;inset:0 14px;background:linear-gradient(#fbfcff,#c9cedc);border:2px solid #fff;border-radius:6px;'
             f'box-shadow:0 0 0 2px #6b6f86,0 4px 10px rgba(0,0,0,.4)"></div>'
             f'<span style="position:absolute;left:4px;top:13px;width:16px;height:16px;transform:rotate(45deg);background:#e8ebf4;border:2px solid #6b6f86"></span>'
             f'<span style="position:absolute;right:4px;top:13px;width:16px;height:16px;transform:rotate(45deg);background:#e8ebf4;border:2px solid #6b6f86"></span>'
             f'<b style="position:relative;font-size:23px;font-weight:600;color:#3b3550">แมงป่อง</b></div>'
             f'<span style="font-size:14px;color:#f1e9ff">ตัวหลักเก็บเกี่ยว</span>'
             f'<span style="display:flex;gap:2px">{"".join(ic("star", 17, "#ffd24a" if i < 5 else "#5a4b78") for i in range(6))}</span>'
             f'<span style="font-size:15px;color:#fff;font-weight:500">Lv. 80/80</span>'
             f'<div style="width:150px;height:12px;border-radius:6px;background:linear-gradient(90deg,#ffe48a,#f2b931);border:1px solid #fff3c4;'
             f'font-size:9px;line-height:11px;text-align:center;color:#7a4a00;font-weight:700">MAX</div></div>')
    # the hero, standing on a glowing ring
    s.append(ring(400, 282, 150, '#d9b8ff'))
    s.append(hero_full('scorpion', 330, 64, 222))
    # right: numbers that matter for this hero
    rows = [(G.eldot('พิษ', 18), 'ธาตุ', 'พิษ'), (ic('drop', 17, '#b98aff'), 'สาย', 'แผล'),
            (ic('summon', 17, '#7fc8ff'), 'สกิลใช้พลังงาน', '30'),
            (ic('star', 17, '#ffd24a'), 'อัลติใช้แต้มทีม', '3'), (ic('gem', 17, '#c79cff'), 'เจม', '4/4')]
    s.append('<div style="position:absolute;left:514px;top:58px;width:320px;display:flex;flex-direction:column;gap:3px">' + ''.join(
        f'<div style="height:22px;display:flex;align-items:center;gap:8px;padding:0 10px;border-radius:6px;background:rgba(14,10,24,.6);'
        f'color:#fff;font-size:13px">{g}<span style="color:#e2d8f3">{k}</span><b style="margin-left:auto;font-weight:500">{v}</b></div>'
        for g, k, v in rows) + '</div>')
    s.append(A(514, 192, '<div style="display:flex;gap:6px">' + tab('ท่า', True, w=104, h=38) + tab('เจม', w=104, h=38)
               + tab('ผัง', w=104, h=38) + '</div>'))
    moves = [('ตีธรรมดา', 'sword', '#5d6b85'), ('สกิล', 'sting', 'linear-gradient(150deg,#c79cff,#5a2bb0)'),
             ('อัลติ', 'king', 'linear-gradient(150deg,#ffe9a8,#c98a12)'), ('พรสวรรค์', 'fang', 'linear-gradient(150deg,#8fd6c8,#2a7a6a)')]
    s.append('<div style="position:absolute;left:514px;top:238px;display:flex;gap:8px">' + ''.join(
        f'<div style="width:74px;display:flex;flex-direction:column;align-items:center;gap:2px"><span style="font-size:11px;color:#f1e9ff">{n}</span>'
        f'<div style="width:56px;height:56px;box-sizing:border-box;border-radius:9px;background:{bg};border:2px solid {INK};'
        f'box-shadow:0 0 0 1px rgba(255,255,255,.35) inset;display:flex;align-items:center;justify-content:center">'
        f'{ic(g, 32, "#3b1f00" if n == "อัลติ" else "#fff")}</div></div>' for n, g, bg in moves) + '</div>')
    # bottom: every hero, tap to switch (like the Seven Knights hero strip)
    s.append('<div style="position:absolute;left:0;right:0;top:322px;bottom:0;background:linear-gradient(rgba(10,6,20,0),rgba(10,6,20,.55))"></div>')
    s.append(round_btn(8, 334, 'filter', None, 42))
    s.append(f'<span style="position:absolute;left:8px;top:376px;width:42px;text-align:center;font-size:10px;color:#fff">35</span>')
    s.append(strip(60, 326, [r[0] for r in ROSTER], sel='scorpion', w=60, h=60))
    return ''.join(s)


# ------------------------------------------------------------------ 3. team before the fight
def team():
    s = [f'<div style="position:absolute;inset:0;background:{PURPLE}"></div>', magic_circle(420, 210, 170, .2), horizon(236)]
    s.append(header('ทีม', help=False, sub='1-1 สวนบ้าน'))
    s.append(curr())
    # who we will fight: faces + element
    foes = [('e_fruit_ant', 'ดิน'), ('e_scout_ant', 'ลม'), ('e_cabbage_slug', 'น้ำ'), ('e_big_ant', 'ดิน')]
    s.append(f'<div style="position:absolute;left:300px;top:56px;height:40px;padding:0 10px;display:flex;align-items:center;gap:8px;'
             f'border-radius:20px;background:rgba(14,10,24,.6);color:#ffd0d6;font-size:13px">ศัตรู' + ''.join(
                 f'<span style="position:relative;width:32px;height:32px;border-radius:50%;background:#3a1a22 url({bl(e)}) center/140% no-repeat;'
                 f'border:2px solid #ff8f8f"><span style="position:absolute;right:-5px;bottom:-4px">{eldot(el, 14)}</span></span>'
                 for e, el in foes) + '</div>')
    # the four heroes on their rings, front row a little lower (same zig-zag as the battle)
    team_ = [('lion', 120, 'b'), ('white_tiger', 260, 'f'), ('owl_witch', 400, 'b'), ('scorpion', 540, 'f')]
    for hid, cx, row in team_:
        feet = 286 if row == 'f' else 262
        h = 146 if hid != 'owl_witch' else 118
        s.append(ring(cx, feet, 104, '#7fc8ff' if row == 'f' else '#ff9ad5'))
        s.append(hero_full(hid, cx - hero_w(hid, h) / 2, feet - h + 6, h))
        _, nm, el, ln = RN[hid]
        main = hid == 'scorpion'
        s.append(f'<div style="position:absolute;left:{cx}px;top:{feet + 14}px;transform:translateX(-50%);display:flex;align-items:center;'
                 f'gap:5px;height:24px;padding:0 8px;border-radius:12px;background:rgba(14,10,24,.72);color:#fff;font-size:12px;white-space:nowrap">'
                 f'{eldot(el, 15)}<span style="color:{LINE_C[ln]}">{ln}</span><b style="font-weight:500">Lv.80</b></div>')
        s.append(f'<div style="position:absolute;left:{cx + 26}px;top:{feet - h - 6}px;width:44px;height:44px;display:flex;align-items:center;'
                 f'justify-content:center"><span style="width:30px;height:30px;border-radius:50%;background:{"#ffcc4f" if main else "rgba(14,10,24,.7)"};'
                 f'border:2px solid {INK if main else GOLD};color:{INK if main else GOLD};font-size:17px;display:flex;align-items:center;'
                 f'justify-content:center;line-height:1">{"★" if main else "☆"}</span></div>')
    # right column: the lines this team uses (their gauges will show in battle), battle switches
    lines = [('drop', '#b98aff', 'แผล', 2), ('shield', '#6fb7ff', 'รับแทน', 1), ('crown', '#ffcc4f', 'มงกุฎ', 1)]
    s.append(f'<div style="position:absolute;left:676px;top:112px;width:158px;box-sizing:border-box;padding:8px 10px;border-radius:12px;'
             f'background:rgba(14,10,24,.66);border:1px solid rgba(232,194,122,.35);display:flex;flex-direction:column;gap:6px">'
             f'<span style="font-size:12px;color:{GOLD}">สายในทีม</span>' + ''.join(
                 f'<span style="display:flex;align-items:center;gap:7px;font-size:14px;color:#fff">{ic(g, 16, c)}{n}<b style="margin-left:auto;'
                 f'font-weight:600;color:{c}">{k}</b></span>' for g, c, n, k in lines) + '</div>')
    sw = lambda y, label, on: (f'<div style="position:absolute;left:676px;top:{y}px;width:158px;height:34px;box-sizing:border-box;padding:0 6px 0 12px;'
                               f'border-radius:17px;background:rgba(14,10,24,.66);display:flex;align-items:center;color:#fff;font-size:14px">{label}'
                               f'<span style="margin-left:auto;width:46px;height:24px;border-radius:12px;background:{"#ffcf5a" if on else "#4a3d63"};'
                               f'position:relative"><span style="position:absolute;top:3px;{"right" if on else "left"}:3px;width:18px;height:18px;'
                               f'border-radius:50%;background:#fff"></span></span></div>')
    s.append(sw(232, 'ออโต้', False))
    s.append(sw(272, 'x2', True))
    s.append(white_pill(10, 336, 'เปลี่ยนฮีโร่', 'swap'))
    s.append(f'<div style="position:absolute;left:390px;top:350px;width:64px;height:40px;clip-path:polygon(50% 0,100% 100%,0 100%);'
             f'background:linear-gradient(#f3e6c8,#c9a56a)"></div><span style="position:absolute;left:412px;top:370px">{ic("chev2", 18, INK, "transform:rotate(-90deg)")}</span>')
    s.append(gold_btn(588, 318, 246, 62, 'เริ่มสู้', fs=24))
    return ''.join(s)


# ------------------------------------------------------------------ 4. world map
def world_map():
    s = [f'<div style="position:absolute;inset:0;background:repeating-linear-gradient(90deg,#4a2e1a 0 46px,#55351e 46px 92px),'
         f'linear-gradient(#3a2414,#2a190d)"></div>',
         f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 45%,rgba(0,0,0,.6))"></div>']
    s.append(f'<div style="position:absolute;left:58px;top:50px;width:730px;height:330px;transform:rotate(-.8deg);border-radius:22px 30px 18px 34px;'
             f'background:radial-gradient(ellipse at 45% 40%,#f6e7bf 0%,#e6cc93 58%,#c9a463 100%);box-shadow:inset 0 0 34px rgba(110,70,20,.55),'
             f'0 8px 20px rgba(0,0,0,.6)"></div>')
    Z = [('1-1', 'สวนบ้าน', 170, 238, 'bg_garden', '9/9'), ('1-2', 'ลานป่า', 300, 132, 'bg_clearing', '4/9'),
         ('1-3', 'ทุ่งเห็ด', 432, 240, None, None), ('1-4', 'ลำธารรากไม้', 548, 128, None, None),
         ('1-5', 'ถ้ำใยมืด', 652, 240, None, None), ('1-6', 'ต้นไม้แม่', 716, 118, None, None)]
    path = ' '.join(f'{"M" if i == 0 else "L"}{x} {y}' for i, (_, _, x, y, _, _) in enumerate(Z))
    s.append(f'<svg width="844" height="390" viewBox="0 0 844 390" style="position:absolute;left:0;top:0" aria-hidden="true">'
             f'<path d="{path}" stroke="#8a5a2a" stroke-width="3" fill="none" stroke-dasharray="2 9" stroke-linecap="round"/>'
             f'<path d="M80 330 C 200 300, 260 350, 380 320 S 560 290, 640 330 S 760 350, 790 320" stroke="#6aa6c8" stroke-width="5" fill="none" opacity=".45"/>'
             f'<path d="M92 178 l14 -22 l14 22 M118 178 l12 -18 l12 18 M520 318 l14 -24 l14 24 M546 318 l10 -16 l10 16" stroke="#8a6a3a" stroke-width="2" fill="none" opacity=".6"/></svg>')
    for i, (zid, nm, x, y, img, st) in enumerate(Z):
        lock = img is None
        pic = (f'url({bl(img)}) center/cover' if img else f'url({bl("bg_clearing")}) center/cover')
        s.append(f'<div style="position:absolute;left:{x - 50}px;top:{y - 40}px;width:100px;height:72px;border-radius:50%;box-sizing:border-box;'
                 f'background:{pic};border:3px solid {"#8a7a66" if lock else "#fff3d0"};box-shadow:0 0 0 2px {INK},0 6px 10px rgba(60,30,0,.5);'
                 f'{"filter:grayscale(1) brightness(.75);" if lock else ""}"></div>')
        if lock:
            s.append(f'<div style="position:absolute;left:{x - 17}px;top:{y - 21}px;width:34px;height:34px;transform:rotate(45deg);border-radius:7px;'
                     f'background:rgba(30,26,36,.9);border:2px solid #d8d0c4"></div><span style="position:absolute;left:{x - 9}px;top:{y - 13}px">'
                     f'{ic("lock", 18, "#f1ece4")}</span>')
        s.append(f'<div style="position:absolute;left:{x}px;top:{y + 34}px;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:1px">'
                 f'<span style="height:22px;padding:0 9px;border-radius:6px;background:{"rgba(40,32,28,.75)" if lock else "rgba(26,16,10,.85)"};'
                 f'color:{"#d8cfc2" if lock else "#fff"};font-size:13px;line-height:22px;white-space:nowrap">{zid} {nm}</span>'
                 + (f'<span style="display:flex;align-items:center;gap:3px;font-size:12px;color:#5a3a10;font-weight:600">{ic("star", 13, "#e0a21a")}{st}</span>' if st else '')
                 + '</div>')
    s.append(f'<div style="position:absolute;left:146px;top:160px;width:48px;height:44px;display:flex;align-items:center;justify-content:center">'
             f'<svg width="40" height="40" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22 4 10a8 8 0 1 1 16 0z" fill="#ffcf4a" stroke="{INK}" stroke-width="1.6"/>'
             f'<circle cx="12" cy="9.5" r="3.2" fill="{INK}"/></svg></div>')
    s.append(f'<div style="position:absolute;left:0;top:58px;height:36px;padding:0 16px 0 10px;display:flex;align-items:center;gap:8px;'
             f'background:linear-gradient(90deg,#f6e3b4,#e2c48a);border-radius:0 18px 18px 0;box-shadow:0 0 0 2px {INK},0 4px 8px rgba(0,0,0,.4);'
             f'color:#3b2a14;font-size:14px;font-weight:600">{ic("chev2", 16, "#3b2a14")}<span style="padding:1px 8px;border-radius:9px;'
             f'background:#8a5a2a;color:#fff3d0;font-size:12px;font-weight:500">เนื้อเรื่อง</span>ไป 1-2</div>')
    s.append(round_btn(8, 112, 'map', 'เกาะ 1', 46, on=True))
    s.append(round_btn(8, 180, 'lock', 'เกาะ 2', 46))
    s.append(round_btn(790, 112, 'calendar', 'ประจำวัน', 46))
    s.append(round_btn(790, 180, 'trophy', 'ท้าทาย', 46))
    s.append(f'<div style="position:absolute;left:380px;top:346px;display:flex;gap:14px">'
             f'<span style="width:36px;height:36px;border-radius:50%;background:{INK};border:2px solid {GOLD};color:{GOLD};font-size:16px;'
             f'font-weight:600;display:flex;align-items:center;justify-content:center">1</span>'
             f'<span style="width:36px;height:36px;border-radius:50%;background:rgba(30,20,10,.7);color:#d8cfc2;font-size:16px;display:flex;'
             f'align-items:center;justify-content:center">2</span></div>')
    s.append(header('แผนที่'))
    s.append(curr())
    return ''.join(s)


# ------------------------------------------------------------------ 5. summon
def summon():
    s = [f'<img src="{bl("bg_clearing")}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">',
         '<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(12,6,26,.55),rgba(26,10,48,.75))"></div>',
         magic_circle(210, 330, 120, .45, '#d6b8ff')]
    s.append(hero_full('owl_witch', 150, 168, 218))
    s.append(A(10, 60, '<div style="display:flex;gap:8px">' + tab('ฮีโร่', True, 'heroes', 112, 40) + tab('เจม', False, 'gem', 100, 40, lock=True) + '</div>'))
    s.append(f'<div style="position:absolute;left:10px;top:110px;width:150px;height:46px;box-sizing:border-box;border-radius:9px;border:2px solid {GOLD};'
             f'box-shadow:0 0 0 2px {INK};background:linear-gradient(90deg,rgba(60,20,30,.9),rgba(140,40,40,.75));display:flex;align-items:center;gap:6px;'
             f'padding:0 6px;color:#fff;font-size:13px"><span style="width:34px;height:34px;border-radius:6px;{face("red", 34)}"></span>เพิ่มเรท · แดง</div>')
    s.append(f'<div style="position:absolute;left:10px;top:162px;width:150px;height:40px;box-sizing:border-box;border-radius:9px;'
             f'border:1px solid rgba(232,194,122,.38);background:rgba(22,16,38,.8);display:flex;align-items:center;justify-content:center;'
             f'color:#e9e0f5;font-size:13px">ซัมมอนปกติ</div>')
    # banner
    s.append(f'<div style="position:absolute;left:350px;top:56px;width:484px;height:214px;box-sizing:border-box;border:2px solid #e8c27a;'
             f'box-shadow:0 0 0 2px {INK},0 0 18px rgba(255,190,120,.35);overflow:hidden;background:radial-gradient(ellipse at 55% 45%,'
             f'#ff8a5c 0%,#a8324f 35%,#3a1238 72%,#1a0a24 100%)">'
             f'<img src="{bl("h_spider")}" alt="" style="position:absolute;left:12px;top:46px;height:180px;opacity:.95">'
             f'<img src="{bl("h_wolf")}" alt="" style="position:absolute;right:6px;top:40px;height:184px;opacity:.95">'
             f'<img src="{bl("h_dragonfly_fairy")}" alt="" style="position:absolute;right:120px;top:-6px;height:150px;opacity:.85">'
             f'<img src="{bl("h_red")}" alt="แดง" style="position:absolute;left:150px;top:8px;height:236px;filter:drop-shadow(0 0 14px rgba(255,140,80,.8))">'
             f'<span style="position:absolute;left:0;top:12px;height:26px;padding:0 14px 0 10px;background:linear-gradient(90deg,#ff3b52,#ff8a3d);'
             f'color:#fff;font-size:14px;font-weight:600;display:flex;align-items:center;clip-path:polygon(0 0,100% 0,92% 100%,0 100%)">เพิ่มเรท</span>'
             f'<span style="position:absolute;left:10px;bottom:10px;display:flex;align-items:center;gap:6px;height:28px;padding:0 12px 0 6px;'
             f'border-radius:14px;background:rgba(14,10,24,.8);color:#fff;font-size:15px;font-weight:500">{eldot("ไฟ", 18)}แดง ด้วงกว่าง</span></div>')
    s.append(f'<div style="position:absolute;left:356px;top:276px;font-size:12px;color:#f1e9ff;line-height:1.55">'
             f'✦ ฮีโร่ ★5 ครั้งที่ 90 ได้แน่นอน<br>✦ แดงออกบ่อยขึ้นในแบนเนอร์นี้</div>')
    s.append(white_pill(744, 278, 'อัตรา', None, h=36))
    s.append(f'<div style="position:absolute;left:10px;top:330px;width:300px;height:50px;box-sizing:border-box;padding:6px 12px;border-radius:10px;'
             f'background:rgba(14,10,24,.8);border:1px solid rgba(232,194,122,.4);color:#fff;font-size:13px">การันตี ★5 อีก <b style="color:{GOLD};'
             f'font-size:16px">72</b> ครั้ง<div style="margin-top:5px;height:7px;border-radius:4px;background:#3a2c50"><div style="width:20%;height:100%;'
             f'border-radius:4px;background:linear-gradient(90deg,#ffd24a,#ff8a3d)"></div></div></div>')
    s.append(f'<div style="position:absolute;left:470px;top:322px;width:168px;height:58px;box-sizing:border-box;border-radius:14px;'
             f'background:linear-gradient(#ffffff,#e4dff0);border:2px solid #fff;box-shadow:0 0 0 2px {INK},0 4px 0 2px {INK};display:flex;'
             f'align-items:center;justify-content:center;gap:12px;color:#2b2340"><span style="display:flex;align-items:center;gap:4px;font-size:14px">'
             f'{crystal(18)}160</span><b style="font-size:22px;font-weight:600">x1</b></div>')
    s.append(gold_btn(650, 322, 184, 58, 'x10', cost=f'{crystal(18)}1,600', chev=False, fs=24))
    s.append(header('ซัมมอน', sub='ตัวอย่าง'))
    s.append(curr([(ticket(), '5'), (crystal(), '3,200')]))
    return ''.join(s)


# ------------------------------------------------------------------ 6. victory
def result():
    s = [f'<img src="{bl("bg_garden")}" alt="" style="position:absolute;inset:-12px;width:868px;height:414px;object-fit:cover;filter:blur(6px)">',
         '<div style="position:absolute;inset:0;background:linear-gradient(rgba(255,238,205,.62),rgba(214,186,140,.7))"></div>']
    def wing(flip):
        feathers = ''.join(
            f'<g transform="rotate({a} 190 92)"><path d="M190 92 C 160 {86 - L * .08:.0f}, {190 - L * .55:.0f} {80 - L * .1:.0f}, {190 - L:.0f} 90 '
            f'C {190 - L * .55:.0f} {98 + L * .02:.0f}, 160 {100:.0f}, 190 98 z" fill="#fffaf0" stroke="#e8c27a" stroke-width="1.4"/></g>'
            for a, L in [(-30, 150), (-18, 170), (-6, 178), (6, 168), (18, 150), (30, 124)])
        return (f'<svg width="200" height="150" viewBox="0 0 200 150" style="position:absolute;left:{432 if flip else 212}px;top:-4px;'
                f'{"transform:scaleX(-1);" if flip else ""}opacity:.96" aria-hidden="true">{feathers}</svg>')
    s.append(wing(False) + wing(True))
    star = lambda cx, cy, r: (f'<svg width="{2 * r}" height="{2 * r}" viewBox="0 0 24 24" style="position:absolute;left:{cx - r}px;top:{cy - r}px;'
                              f'filter:drop-shadow(0 3px 0 #b97a10) drop-shadow(0 0 8px rgba(255,210,90,.9))" aria-hidden="true">'
                              f'<defs><linearGradient id="sg{cx}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6b8"/>'
                              f'<stop offset=".55" stop-color="#ffcf3a"/><stop offset="1" stop-color="#e59a12"/></linearGradient></defs>'
                              f'<path d="M12 1.8l3.1 6.7 7.2.9-5.3 5 1.4 7.2L12 18l-6.4 3.6 1.4-7.2-5.3-5 7.2-.9z" fill="url(#sg{cx})" stroke="#fff3c4" stroke-width=".6"/></svg>')
    s.append(star(352, 52, 30) + star(492, 52, 30) + star(422, 40, 38))
    s.append(f'<b style="position:absolute;left:0;right:0;top:78px;text-align:center;font-size:42px;font-weight:600;color:#fffaf0;'
             f'-webkit-text-stroke:6px #8a5a1a;paint-order:stroke fill;letter-spacing:1px">ชนะ!</b>')
    s.append(f'<div style="position:absolute;left:0;right:0;top:134px;text-align:center;font-size:16px;color:#5a3a10;font-weight:600">1-1 สวนบ้าน</div>'
             f'<div style="position:absolute;left:0;right:0;top:158px;display:flex;justify-content:center;gap:22px;color:#4a3010;font-size:15px">'
             f'<span style="display:flex;align-items:center;gap:5px">{ic("clock2", 18, "#4a3010")}03:12</span>'
             f'<span style="display:flex;align-items:center;gap:5px">{ic("turn", 18, "#4a3010")}7 รอบ</span></div>')
    s.append(f'<div style="position:absolute;left:0;right:0;top:178px;height:54px;background:rgba(60,40,20,.28);display:flex;justify-content:center;'
             f'align-items:center;gap:10px">' + ''.join(
                 f'<div style="width:50px;height:50px;box-sizing:border-box;border-radius:8px;background:#3a2a1a;border:2px solid #fff3d0;'
                 f'display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;color:#fff;font-size:11px">{i}{v}</div>'
                 for i, v in [(coin(24), '660'), (crystal(24), '30'), (ic('gem', 24, '#b98aff'), 'ฝังแผล')]) + '</div>')
    share = [('scorpion', .46, True), ('owl_witch', .28, False), ('white_tiger', .18, False), ('lion', .08, False)]
    s.append('<div style="position:absolute;left:0;right:0;top:238px;display:flex;justify-content:center;gap:12px">' + ''.join(
        f'<div style="position:relative;width:66px;display:flex;flex-direction:column;align-items:center;gap:4px">'
        f'<div style="width:54px;height:54px;box-sizing:border-box;border-radius:10px;border:2px solid {"#ffcf3a" if m else "#fff3d0"};'
        f'{face(h, 50)}"></div>'
        + (f'<span style="position:absolute;top:-8px;left:50%;transform:translateX(-50%);padding:0 7px;border-radius:8px;background:#ff3b52;color:#fff;'
           f'font-size:11px;font-weight:700;line-height:16px">MVP</span>' if m else '')
        + f'<div style="width:62px;height:7px;border-radius:4px;background:rgba(60,40,20,.35)"><div style="width:{p * 100 / .46:.0f}%;height:100%;'
        f'border-radius:4px;background:linear-gradient(90deg,#ffcf3a,#ff8a3d)"></div></div>'
        f'<span style="font-size:11px;color:#4a3010;font-weight:600;line-height:1">{p * 100:.0f}%</span></div>' for h, p, m in share) + '</div>')
    s.append(white_pill(10, 330, 'แผนที่', 'map'))
    s.append(white_pill(132, 330, 'ทีม', 'team'))
    s.append(gold_btn(456, 326, 182, 54, 'เล่นอีกครั้ง', chev=False, fs=19))
    s.append(gold_btn(648, 326, 186, 54, 'ด่านต่อไป', fs=21))
    s.append(diamond(790, 4, 'home', 48))
    return ''.join(s)


# ------------------------------------------------------------------ 7. bag (the frame every other menu uses)
def bag():
    import json
    here = os.path.dirname(os.path.abspath(__file__))
    gems = json.load(open(os.path.join(here, '..', '..', 'data', 'build_th.json'), encoding='utf-8'))['gems']
    order = [g for g in gems if g['line'] == 'แผล'] + [g for g in gems if g['line'] != 'แผล']
    stars = ''.join(f'<span style="position:absolute;left:{(i * 137) % 844}px;top:{(i * 71) % 390}px;width:{1 + i % 2}px;height:{1 + i % 2}px;'
                    f'border-radius:50%;background:#fff;opacity:{.25 + (i % 5) * .12:.2f}"></span>' for i in range(70))
    s = [f'<div style="position:absolute;inset:0;background:{NAVY}"></div>', stars]
    s.append(header('กระเป๋า'))
    s.append(curr())
    s.append('<div style="position:absolute;left:10px;top:64px;display:flex;flex-direction:column;gap:10px">' + tab('เจม', True, 'gem', 150, 44)
             + tab('ไอเทม', False, 'trophy', 150, 44) + tab('วัตถุดิบ', False, 'bag', 150, 44) + '</div>')
    cells = []
    for i, g in enumerate(order[:20]):
        c = LINE_C.get(g['line'], '#a9b6c8')
        sel = i == 0
        cells.append(f'<div style="position:relative;width:64px;height:64px;box-sizing:border-box;border-radius:9px;background:'
                     f'radial-gradient(circle at 50% 35%,#3a2f5c,#1a1430);border:2px solid {GOLD if sel else "#3f3560"};'
                     f'{"box-shadow:0 0 0 2px " + INK + ",0 0 14px rgba(255,210,122,.8);" if sel else ""}display:flex;flex-direction:column;'
                     f'align-items:center;justify-content:center;gap:1px">{ic("gem", 26, c)}<span style="font-size:10px;color:#e9e0f5;'
                     f'white-space:nowrap;max-width:60px;overflow:hidden">{g["name"]}</span>'
                     f'<span style="position:absolute;right:3px;top:2px;font-size:10px;color:#fff;font-weight:600">×{1 + (i * 7) % 3}</span></div>')
    s.append('<div style="position:absolute;left:174px;top:60px;width:366px;display:grid;grid-template-columns:repeat(5,64px);gap:9px">'
             + ''.join(cells) + '</div>')
    g = order[0]
    s.append(f'<div style="position:absolute;left:552px;top:60px;width:282px;height:252px;box-sizing:border-box;padding:12px;border-radius:12px;'
             f'background:rgba(240,234,250,.94);color:#2b2340">'
             f'<div style="display:flex;gap:10px;align-items:center"><div style="width:58px;height:58px;border-radius:10px;background:'
             f'radial-gradient(circle at 50% 35%,#3a2f5c,#1a1430);display:flex;align-items:center;justify-content:center;border:2px solid {GOLD}">'
             f'{ic("gem", 34, LINE_C["แผล"])}</div><div><b style="font-size:20px;font-weight:600">{g["name"]}</b><div style="display:flex;gap:5px;'
             f'margin-top:3px"><span style="padding:1px 8px;border-radius:8px;background:#b98aff;color:#fff;font-size:11px">สายแผล</span>'
             f'<span style="padding:1px 8px;border-radius:8px;background:#ddd5ec;font-size:11px">เพิ่มผล</span></div></div></div>'
             f'<div style="margin-top:10px;font-size:13px;line-height:1.5">{g["effect"]}</div>'
             f'<div style="margin-top:10px;font-size:12px;color:#6a6080">ใส่อยู่ที่</div><div style="display:flex;gap:6px;margin-top:4px">'
             f'<span style="width:34px;height:34px;border-radius:50%;border:2px solid {GOLD};{face("scorpion", 30)}"></span></div></div>')
    s.append(gold_btn(612, 322, 222, 58, 'ใส่ให้ฮีโร่', fs=20))
    return ''.join(s)


BOARDS = [('SK_Lobby', 'แบบ 7K ล็อบบี้', lobby), ('SK_Hero', 'แบบ 7K หน้าฮีโร่', hero_page), ('SK_Team', 'แบบ 7K จัดทีม', team),
          ('SK_Map', 'แบบ 7K แผนที่', world_map), ('SK_Summon', 'แบบ 7K ซัมมอน', summon), ('SK_Result', 'แบบ 7K ชนะ', result),
          ('SK_Bag', 'แบบ 7K กระเป๋า', bag)]

if __name__ == '__main__':
    for name, title, fn in BOARDS:
        G.board(name, title, 844, 390, fn(), bg='#1a1030')
