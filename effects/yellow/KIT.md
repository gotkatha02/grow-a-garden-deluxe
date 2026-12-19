# เหลือง หิ่งห้อย · Yellow Firefly Guide — คิทต้นฉบับ (คัดลอกคำต่อคำ)

คัดลอกจาก prompt ที่เจ้าของส่งในแชทเอฟเฟกต์ ทุกตัวอักษร ไม่ได้แก้หรือแปล (ไฟล์แนบเดิม `4c9c38b9-attachment.txt`)

````text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Yellow Firefly Guide
Element: Light
Role: Support (shields and energy), yellow member of a five-color insect hero squad
Look: chibi armored insect heroine, full rounded firefly helmet with no face visible, yellow-gold and dark-brown striped helmet with two feathery antennae, a dark visor with two large round eyes glowing warm yellow, black bodysuit with golden armor plates and small flower ornaments, a layered petal-like armored skirt, a glowing lantern-shaped plate at the waist, translucent pale-green wings, a squad hero belt with a gold buckle and a glowing yellow core
Weapon: a gold staff topped with a glowing firefly lantern that projects a hexagonal light shield; small floating light orbs around her

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code (key only the pure #00FF00 background; keep her pale-green wings)
- Idle: the lantern glows and dims slowly like breathing; small firefly orbs drift up and around her; the antennae sway

Scene:
- A "Squad Gauge" at the top with 5 colored lamps: red, blue, yellow, green, pink
- Ally side: 3 placeholder allies (red, blue and green silhouettes) with HP bars, shield bars and energy bars
- Enemy side: 3 target dummies with HP bars
- Night-time ambient lighting option to make the glow pop

[COLORS]
Warm golden yellow light as the main color
Dark brown stripes
Polished gold trim
Soft lime-yellow firefly glow
Translucent hexagonal light shields
Deep blue night sky for the ultimate

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: camera shake (light), hit-stop, screen flash (soft), bloom/glow (strong), particles, bouncing numbers (damage white, shields gold, energy cyan).
Signature effect:
- small glowing firefly orbs that blink on and off as they drift
- clean translucent hexagon shields
Warm, gentle and reassuring mood, but still flashy.

[MOVES]
1. Basic – Firefly Orb
   - She raises the lantern; one glowing orb floats out in a gentle curve to the target
   - It pops with a soft golden burst and a few fireflies scatter

2. Skill – Guiding Light
   - She swings the lantern toward the chosen ally; a stream of fireflies flows to them
   - A golden hexagon shield forms around the ally
   - A small floating lantern icon ("GUIDING LIGHT") hovers over the ally
   - "+10 ENERGY" popup
   - The yellow lamp lights up
   - Test (guided ally does a basic attack, button): that ally's lamp on the Squad Gauge lights up, with a "LAMP ON" sparkle

3. Ultimate – Firefly Field at Night
   (1) Cut-in: a gold-brown stripe with lanterns and fireflies, plus a bold title
   (2) The background fades to a calm night meadow with tall grass under a starry sky
   (3) She lifts the lantern high; thousands of fireflies rise from the grass and the lantern
   (4) They swirl into a golden river that flows over the whole team
   (5) Each ally gets a hexagon shield, "+15 ENERGY", and a guiding-light lantern icon
   (6) The yellow lamp lights up

4. Talent – Undying Lantern
   - Test shield break (button):
     - the hexagon shield cracks and shatters
     - it becomes 3 small firefly orbs that zip at the enemies and pop
   - When all lamps on the Squad Gauge are lit:
     - her lantern blazes at full brightness
     - a "+20% SQUAD FINISHER" aura

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Camera shake
- Hit-stop duration
- Particle count
- Firefly count
- Night ambient on/off
- Color pickers: gold light / stripe brown / shield / firefly glow
- Low-performance mode

Per move:
- Basic: orb speed, burst size
- Skill: firefly stream density, shield size
- Ultimate: firefly count, river width, meadow background on/off, cut-in on/off
- Talent: number of shard orbs

Buttons:
- Play each move
- Choose the target ally
- Have the guided ally do a basic attack (test lamp)
- Break a shield
- Set lit lamps (0–5)
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
````
