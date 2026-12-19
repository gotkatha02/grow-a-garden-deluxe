# เขียว ตั๊กแตน · Green Grasshopper Kicker — คิทต้นฉบับ (คัดลอกคำต่อคำ)

คัดลอกจาก prompt ที่เจ้าของส่งในแชทเอฟเฟกต์ ทุกตัวอักษร ไม่ได้แก้หรือแปล (ไฟล์แนบเดิม `c1054ac3-attachment.txt`)

````text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Green Grasshopper Kicker
Element: Wind
Role: Support (turn accelerator), green member of a five-color insect hero squad
Look: chibi armored insect hero, full grasshopper helmet with no face visible, leaf-green and gold helmet with layered leaf-blade plates and two long swept-back antennae, a dark visor with two teardrop eyes glowing bright lime-yellow, black bodysuit with leaf-green and gold armor plates, translucent pale-green leaf wings on the back, a squad hero belt with a gold buckle and a glowing green core
Weapon: spring-loaded grasshopper leg armor with green coil springs and glowing lime pistons at the knees, gold-green armored boots

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code (be careful: the character has lots of green, so key only the pure #00FF00 background, preserve darker and yellower greens)
- Idle: he bounces lightly on his springs like a boxer; the antennae sway; the knee pistons glow with each bounce

Scene:
- A "Squad Gauge" at the top with 5 colored lamps: red, blue, yellow, green, pink
- A 3-segment "Spring" counter beside him
- Ally side: 3 placeholder allies (red, blue and yellow silhouettes), each with a turn-order position marker
- Enemy side: 3 target dummies with HP bars
- A simple turn-order bar at the side, to show allies being pulled forward

[COLORS]
Leaf green and lime-yellow glow as the main colors
Polished gold trim
Black suit
Fresh wind white streaks
Leaves and petals as particles
Bright blue open sky for the ultimate

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: camera shake, hit-stop, screen flash, bloom/glow, particles, bouncing damage numbers (crits big and lime-gold).
Every kick must:
- show the springs compressing then releasing with a "boing" squash-and-stretch
- leave a lime speed trail with swirling leaves
- create a round wind shockwave on impact
Fast, springy, energetic mood.

[MOVES]
1. Basic – Spring Kick
   - He compresses his springs, launches in, delivers a snappy kick
   - A wind ring on impact
   - He bounces back to his spot

2. Skill – Relay Leap
   - He leaps high, comes down with a kick on the target, then springs off the enemy back toward the team
   - He tags a chosen ally (high-five flash)
   - That ally's marker on the turn-order bar zooms to the front with a lime trail and an "ACT NOW" popup
   - The green lamp lights up

3. Ultimate – Grasshopper Storm Dive
   (1) Cut-in: a green-gold stripe with leaves, springs and wind streaks, plus a bold title
   (2) He crouches; the springs compress to the max with glowing pistons and steam
   (3) He launches straight up; the camera follows him above the clouds into a bright sky
   (4) He flips and dives down feet-first, wrapped in a spiraling green wind drill
   (5) He smashes into the center of the enemies; a huge wind shockwave with flying leaves hits every enemy
   (6) Every ally's marker on the turn-order bar slides forward 30%
   (7) The green lamp lights up

4. Talent – Compressed Spring
   - Each time an ally acts because he pulled their turn: one Spring segment fills with a click
   - At 3 segments: the springs glow gold with a "FREE SKILL" popup
   - Test squad finisher opener (button): he launches the enemy upward with an uppercut kick, with a "LAUNCH" popup

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Camera shake
- Hit-stop duration
- Particle count
- Leaf amount
- Color pickers: leaf green / lime glow / gold / wind
- Low-performance mode

Per move:
- Basic: kick speed, squash-and-stretch strength
- Skill: leap height, turn-pull animation speed
- Ultimate: launch height, drill spiral size, shockwave size, sky background on/off, cut-in on/off
- Talent: spring glow strength

Buttons:
- Play each move
- Choose which ally to pull
- Set Spring segments (0–3)
- Set lit lamps (0–5)
- Trigger the squad finisher opener
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
````
