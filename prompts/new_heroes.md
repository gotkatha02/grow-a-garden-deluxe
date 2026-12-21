# พรอมต์ฮีโร่ใหม่ (ทำโดย tools/make_new_hero_prompts.py)

ขั้นที่ 1: ก๊อปพรอมต์รูปตัวละครไปเจนรูป แนบแค่รูปเด็กแมงป่องเป็นแบบลายเส้น (ไม่ต้องแนบรูปตัวละครอื่น) แล้วส่งรูปมา · ขั้นที่ 2 (หลังได้รูปที่ชอบ): ก๊อปพรอมต์เอฟเฟกต์ไปให้แชทเอฟเฟกต์ แนบรูปตัวละครไปด้วย · ติ๊กช่องเมื่อทำแล้ว (จำไว้ในเครื่องนี้)

## โอโบโระ เสือดำเงา (Oboro, the Shadow Panther)

### 1. รูปตัวละคร

```text
Character design sheet picture, ONE character, full body, for a 2D turn-based mobile game.
Style: chibi, about 2.5 heads tall, thin clean outline, flat cel shading, matte colours, medium detail — same style, proportions and detail level as the attached scorpion boy reference (use the reference ONLY for style, not for the character's design).
Character: an original chibi ninja boy with black-panther traits: round black panther ears (a small notch in the left ear) and a long black panther tail with a curled tip. Hair: SHORT, messy black hair swept up and back, one ember-orange streak at the front, the whole face visible (no hair over the eyes). Face: cool, calm and a little dangerous — both eyes visible, sharp golden-amber eyes with vertical slit pupils and a faint ember glow, a thin vertical scar across the right eyebrow, a small confident smirk; a dark-indigo cloth mask pulled down around his neck. Outfit: a fitted sleeveless dark-indigo ninja vest with a hood resting on his shoulders, black long sleeves under it, ONE small black shoulder guard on the left shoulder with a pale-gold crescent emblem, charcoal forearm and shin wraps, slim black pants, black split-toe tabi boots, a wide charcoal sash with a kunai pouch, and a long dark-indigo scarf whose frayed ends fade into ember orange and drift behind him. Silhouette: light, slim and agile, like a shadow — no long hair, no red armour, no armour plates on the chest or skirt, no long coat.
Weapon: a straight-bladed ninjato held in a reverse grip, its edge glowing faint ember orange, a plain black sheath across his back, and three small black kunai tucked in the sash.
Colours: black and dark indigo as the main colours, charcoal grey, ember orange only on the blade edge, eyes, hair streak and scarf ends, one small pale-gold accent (the crescent emblem). No red anywhere.
Pose: standing ready, body turned three-quarters to face RIGHT, weight on the back foot, blade arm low behind him, free hand forming a ninja hand sign at chest height, scarf drifting back.
Background: solid pure green #00FF00, flat, no gradient, no floor shadow, no glow or smoke around the body, nothing else in the picture.
No text, no logo, no watermark, no frame.
```

### 2. เอฟเฟกต์สกิล (แชทเอฟเฟกต์)

```text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Oboro, the Shadow Panther
Element: Dark
Role: Main DPS (Crown carry)
Look: an original chibi ninja boy with black-panther traits: round black panther ears (a small notch in the left ear) and a long black panther tail with a curled tip. Hair: SHORT, messy black hair swept up and back, one ember-orange streak at the front, the whole face visible (no hair over the eyes). Face: cool, calm and a little dangerous — both eyes visible, sharp golden-amber eyes with vertical slit pupils and a faint ember glow, a thin vertical scar across the right eyebrow, a small confident smirk; a dark-indigo cloth mask pulled down around his neck. Outfit: a fitted sleeveless dark-indigo ninja vest with a hood resting on his shoulders, black long sleeves under it, ONE small black shoulder guard on the left shoulder with a pale-gold crescent emblem, charcoal forearm and shin wraps, slim black pants, black split-toe tabi boots, a wide charcoal sash with a kunai pouch, and a long dark-indigo scarf whose frayed ends fade into ember orange and drift behind him. Silhouette: light, slim and agile, like a shadow — no long hair, no red armour, no armour plates on the chest or skirt, no long coat
Weapon: a straight-bladed ninjato held in a reverse grip, its edge glowing faint ember orange, a plain black sheath across his back, and three small black kunai tucked in the sash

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
- Follow effects/HANDOFF_TH.md in the game repo (keep the dummies on their own spot: use e.y0, never a fixed ground line; never set the hero's size to a fixed value)
```
