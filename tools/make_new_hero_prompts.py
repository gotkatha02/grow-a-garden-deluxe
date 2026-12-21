#!/usr/bin/env python3
"""New hero designs waiting for the owner's pictures: one character-picture prompt and one VFX prompt per hero,
each ONE copy box. Writes prompts/new_heroes.md and docs/new_hero_prompts.html (copy page for the phone).
Add a hero to HEROES and rerun. The kit itself is recorded in DESIGN_TH.md (moves to KITS_TH.md once the owner approves)."""
import html, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LOOK = ("an original chibi ninja boy with black-panther traits: round black panther ears (a small notch in the left ear) and a long "
        "black panther tail with a curled tip. Hair: SHORT, messy black hair swept up and back, one ember-orange streak at the front, "
        "the whole face visible (no hair over the eyes). Face: cool, calm and a little dangerous — both eyes visible, sharp golden-amber "
        "eyes with vertical slit pupils and a faint ember glow, a thin vertical scar across the right eyebrow, a small confident smirk; "
        "a dark-indigo cloth mask pulled down around his neck. Outfit: a fitted sleeveless dark-indigo ninja vest with a hood resting "
        "on his shoulders, black long sleeves under it, ONE small black shoulder guard on the left shoulder with a pale-gold crescent "
        "emblem, charcoal forearm and shin wraps, slim black pants, black split-toe tabi boots, a wide charcoal sash with a kunai "
        "pouch, and a long dark-indigo scarf whose frayed ends fade into ember orange and drift behind him. Silhouette: light, slim "
        "and agile, like a shadow — no long hair, no red armour, no armour plates on the chest or skirt, no long coat")
WEAPON = ("a straight-bladed ninjato held in a reverse grip, its edge glowing faint ember orange, a plain black sheath across his "
          "back, and three small black kunai tucked in the sash")

MLOOK = ("an original chibi ninja boy with chameleon traits: a small jade-scaled crest on top of his head, faint jade scales on his "
         "cheeks and the backs of his hands, and a long jade-and-grey chameleon tail curled at the end. Hair: short, spiky slate-grey "
         "hair peeking out around the mask. Face: hidden behind a smooth bone-white full-face mask shaped like a stylised chameleon "
         "head, with ONE thin horizontal eye slit glowing pale teal and three thin jade ink stripes on the left cheek of the mask (no "
         "spiral, no single round eye hole). Outfit: a short layered slate-grey hooded mantle (hood down, ends at the waist) with a "
         "jade-green inner lining and small leaf-shaped tassels, a fitted charcoal ninja suit, jade forearm wraps, a grey sash tied "
         "at the side, slim pants with charcoal shin wraps, and grey split-toe tabi boots. Mysterious, quiet and playful-eerie — "
         "no long cloak, no cloud patterns, no black-and-red colours")
MWEAPON = ("a short staff of dark wood with a jade ring at the top that hums with wind, and a few folded paper talismans (blank, no "
           "writing) tucked in the sash")

HEROES = [{
    'id': 'shadow_panther',
    'name': 'โอโบโระ เสือดำเงา (Oboro, the Shadow Panther)',
    'picture': f"""Character design sheet picture, ONE character, full body, for a 2D turn-based mobile game.
Style: chibi, about 2.5 heads tall, thin clean outline, flat cel shading, matte colours, medium detail — same style, proportions and detail level as the attached scorpion boy reference (use the reference ONLY for style, not for the character's design).
Character: {LOOK}.
Weapon: {WEAPON}.
Colours: black and dark indigo as the main colours, charcoal grey, ember orange only on the blade edge, eyes, hair streak and scarf ends, one small pale-gold accent (the crescent emblem). No red anywhere.
Pose: standing ready, body turned three-quarters to face RIGHT, weight on the back foot, blade arm low behind him, free hand forming a ninja hand sign at chest height, scarf drifting back.
Background: solid pure green #00FF00, flat, no gradient, no floor shadow, no glow or smoke around the body, nothing else in the picture.
No text, no logo, no watermark, no frame.""",
    'vfx': f"""Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Oboro, the Shadow Panther
Element: Dark
Role: Main DPS (Crown carry)
Look: {LOOK}
Weapon: {WEAPON}

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code
- Idle: his tail sways slowly; the scarf ends drift and shed tiny embers; a thin dark-smoke wisp rises from the blade edge

Scene:
- A "Crown" hovers above his head with 5 gem slots
- Enemy side: 3 target dummies with HP bars
- Ally side: 2 placeholder allies

[COLORS]
Deep black and dark indigo as the main colors
Ember orange for slashes, kunai trails and impacts
Violet-black for shadow smoke
A touch of pale gold for the moon and the crown

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: hit-stop, screen flash, bloom/glow, particles, bouncing damage numbers (crits big and orange-gold).
NO camera shake and no screen shake at all (the game does not use it).
Shadow movement must read clearly: he melts into a flat shadow on the ground, the shadow slides, and he rises out of it — never a plain teleport fade.
Slashes must be thin, very fast crescent arcs with an ember-orange edge and a violet-black smoke trail; impacts scatter embers and ash flakes.
Hand signs: before each jutsu he flashes 2–3 quick hand seals with a small glowing seal circle at his hands (original symbols, no text).

[MOVES]
1. Basic – Shadow Kunai
   - He flicks three black kunai in a fan; each leaves an ember streak and hits the target in quick succession (3 hits)

2. Skill – Shadow Step
   - Hand seals, he sinks into his shadow; the shadow races along the ground to the target
   - He bursts up BEHIND the target and cuts an X-shaped cross slash (4 hits), then slides back into his shadow and reappears at his own spot
   - If he wears the Crown: one Crown gem lights up with a small gold spark

3. Ultimate – Dark Eclipse
   (1) Cut-in: a black-and-indigo stripe with drifting embers, his amber eyes glowing in close-up, plus a bold title
   (2) The background darkens; a pale-gold full moon rises and is eaten by a black disc until only a thin burning ring remains (an eclipse)
   (3) Every lit Crown gem flies into his blade one by one; the blade edge grows brighter per gem
   (4) He vanishes; a single giant ember-edged crescent slash splits the target from top to bottom, then a beat of silence (hit-stop)
   (5) The target bursts in embers and ash; a "+40% per gem" damage popup appears
   (6) If the target dies: 2 Crown gems relight with a gold spark
   (7) The eclipse fades back to normal light

4. Talent – Shadow Lord · Clone Dance
   - When he gets an extra action from the Crown (test button):
     - three shadow clones (violet-black silhouettes with ember eyes) rise from his shadow
     - each dashes through a random enemy with a crescent slash (3 hits total), then dissolves into ash
     - an energy bar beside him fills by +30 with an indigo glow
     - his eyes flash ember orange

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Hit-stop duration
- Particle count
- Color pickers: indigo / ember / shadow smoke / moon gold
- Low-performance mode

Per move:
- Basic: kunai speed, ember streak length
- Skill: shadow slide speed, cross-slash size
- Ultimate: eclipse size, crescent slash width, gem fly speed, cut-in on/off
- Talent: clone count (1–5), clone dash speed

Buttons:
- Play each move
- Trigger the extra action (clone dance)
- Set Crown gems (0–5)
- Toggle "target dies" for the ultimate
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
- Follow effects/HANDOFF_TH.md in the game repo (keep the dummies on their own spot: use e.y0, never a fixed ground line; never set the hero's size to a fixed value)""",
}, {
    'id': 'masked_chameleon',
    'name': 'มุเมย์ กิ้งก่าไร้นาม (Mumei, the Nameless Chameleon)',
    'picture': f"""Character design sheet picture, ONE character, full body, for a 2D turn-based mobile game.
Style: chibi, about 2.5 heads tall, thin clean outline, flat cel shading, matte colours, medium detail — same style, proportions and detail level as the attached scorpion boy reference (use the reference ONLY for style, not for the character's design).
Character: {MLOOK}.
Weapon: {MWEAPON}.
Colours: slate grey and soft charcoal as the main colours, bone white for the mask, jade green accents (scales, stripes, staff ring), a little pale teal for the wind glow. No red, no orange, no black-and-red cloak.
Pose: standing relaxed but eerie, body turned three-quarters to face RIGHT, head tilted slightly, one hand raised beside the mask with two fingers up, the staff held loosely behind him, tail curled behind.
Background: solid pure magenta #FF00FF, flat, no gradient, no floor shadow, no glow or smoke around the body, nothing else in the picture.
No text, no logo, no watermark, no frame.""",
    'vfx': f"""Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Mumei, the Nameless Chameleon
Element: Wind
Role: Support (Signal sender for follow-up attacks)
Look: {MLOOK}
Weapon: {MWEAPON}

Sprite:
- Use the attached image as the sprite
- Remove the magenta background with chroma key in code
- Idle: his tail curls and uncurls slowly; his body edges shimmer faintly as if half-invisible; a tiny breeze lifts the mantle

Scene:
- A "Signal" icon (a small lightning-note badge) can appear over allies who get a signal
- Enemy side: 3 target dummies with HP bars
- Ally side: 2 placeholder allies that do a quick follow-up slash when they get a signal

[COLORS]
Slate grey and bone white as the main colors
Jade green for scales, stripes and portal rims
Pale teal for wind
A touch of violet in the portal centre

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: hit-stop, screen flash, bloom/glow, particles, bouncing damage numbers (crits big and orange-gold).
NO camera shake and no screen shake at all (the game does not use it).
Portals are flat oval rifts with a jade rim and a soft violet-teal inside, edged by thin wind streaks — they bend the picture behind them slightly. No spirals.
His vanishing must look like a chameleon fading into the air (body becomes see-through with a ripple), never a smoke puff.
Each signal: a jade wind ribbon flies from him to an ally and a lightning-note badge pops over that ally, then the ally does its follow-up.

[MOVES]
1. Basic – Void Palm
   - He turns invisible, reappears in front of the target and pushes a palm; a burst of wind and jade sparks hits the target (2 hits), then he fades back to his spot

2. Skill – Swallowing Rift
   - He raises the staff; a portal opens under the target and pulls it in with a wind vortex (target 3 hits), the rift edge clips the enemies beside it (1 hit each)
   - Two jade wind ribbons fly to 2 allies: they get a Signal and follow up at once

3. Ultimate – Mirror Realm
   (1) Cut-in: a slate-and-jade stripe, the mask in close-up with its eye slit glowing, plus a bold title
   (2) The background folds like paper into a pale mirror world with floating square fragments
   (3) All enemies are pulled into floating fragments and hit by crossing wind blades (every enemy, 4 hits)
   (4) Ribbons fly to EVERY ally: each gets a Signal and follows up one by one
   (5) The mirror world shatters into jade shards and the normal scene returns

4. Talent – No One's Mask
   - Test button "enemy hits him": the first hit each round passes through him — his body ripples see-through, a "PHASE" text pops, no damage number
   - Then a wind ribbon flies to the main hero (marked with a star) and gives a Signal

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Hit-stop duration
- Particle count
- Color pickers: slate / jade / wind teal / portal violet
- Low-performance mode

Per move:
- Basic: invisible fade time, palm burst size
- Skill: portal size, vortex pull strength
- Ultimate: fragment count, mirror world brightness, cut-in on/off
- Talent: ripple strength, ribbon speed

Buttons:
- Play each move
- Trigger "enemy hits him" (talent)
- Toggle the second phase-out in the same round (shows a normal hit)
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
- Follow effects/HANDOFF_TH.md in the game repo (keep the dummies on their own spot: use e.y0, never a fixed ground line; never set the hero's size to a fixed value)""",
}]

HOW = ("ขั้นที่ 1: ก๊อปพรอมต์รูปตัวละครไปเจนรูป แนบแค่รูปเด็กแมงป่องเป็นแบบลายเส้น (ไม่ต้องแนบรูปตัวละครอื่น) แล้วส่งรูปมา · ขั้นที่ 2 (หลังได้รูปที่ชอบ): ก๊อปพรอมต์เอฟเฟกต์ไปให้แชทเอฟเฟกต์ "
       "แนบรูปตัวละครไปด้วย · ติ๊กช่องเมื่อทำแล้ว (จำไว้ในเครื่องนี้)")


def main():
    md = ['# พรอมต์ฮีโร่ใหม่ (ทำโดย tools/make_new_hero_prompts.py)', '', HOW, '']
    cards = []
    for h in HEROES:
        md += [f"## {h['name']}", '', '### 1. รูปตัวละคร', '', '```text', h['picture'], '```', '', '### 2. เอฟเฟกต์สกิล (แชทเอฟเฟกต์)', '', '```text', h['vfx'], '```', '']
        for k, t in (('picture', '1. รูปตัวละคร'), ('vfx', '2. เอฟเฟกต์สกิล')):
            cards.append((f"{h['id']}_{k}", f"{h['name']} · {t}", h[k]))
    open(os.path.join(ROOT, 'prompts/new_heroes.md'), 'w', encoding='utf-8').write('\n'.join(md))
    body = ''.join(
        f'<div class=c><div class=h><label><input type=checkbox data-id="{i}"> <b>{html.escape(t)}</b></label>'
        f'<button data-n="{n}">คัดลอก</button></div><pre id="p{n}">{html.escape(p)}</pre></div>' for n, (i, t, p) in enumerate(cards))
    page = f"""<!DOCTYPE html><html lang=th><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>พรอมต์ฮีโร่ใหม่</title>
<style>body{{font-family:system-ui,sans-serif;background:#16121f;color:#eee;margin:0 auto;padding:14px;max-width:900px}}h1{{font-size:20px}}.how{{opacity:.8;font-size:14px;line-height:1.6}}
.c{{background:#241d33;border:1px solid #3a3150;border-radius:12px;margin:12px 0;padding:10px}}.h{{display:flex;align-items:center;justify-content:space-between;gap:8px}}
button{{min-height:44px;min-width:88px;border:0;border-radius:10px;background:#e8b84a;color:#241d33;font-weight:700;font-size:15px}}button.ok{{background:#7ad07a}}
pre{{white-space:pre-wrap;font-size:12.5px;line-height:1.5;background:#100c18;padding:10px;border-radius:8px;max-height:260px;overflow:auto}}input{{width:20px;height:20px}}</style></head><body>
<h1>พรอมต์ฮีโร่ใหม่</h1><p class=how>{html.escape(HOW)}</p>{body}
<script>const K='new_hero_prompts_done';let D={{}};try{{D=JSON.parse(localStorage.getItem(K)||'{{}}')}}catch(e){{}}
document.querySelectorAll('input[data-id]').forEach(c=>{{c.checked=!!D[c.dataset.id];c.onchange=()=>{{D[c.dataset.id]=c.checked;try{{localStorage.setItem(K,JSON.stringify(D))}}catch(e){{}}}}}});
document.querySelectorAll('button[data-n]').forEach(b=>b.onclick=async()=>{{const t=document.getElementById('p'+b.dataset.n).textContent;
try{{await navigator.clipboard.writeText(t)}}catch(e){{const a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();document.execCommand('copy');a.remove()}}
b.textContent='คัดลอกแล้ว';b.classList.add('ok');setTimeout(()=>{{b.textContent='คัดลอก';b.classList.remove('ok')}},1500)}});</script></body></html>"""
    open(os.path.join(ROOT, 'docs/new_hero_prompts.html'), 'w', encoding='utf-8').write(page)
    print(len(cards), 'cards')


if __name__ == '__main__':
    main()
