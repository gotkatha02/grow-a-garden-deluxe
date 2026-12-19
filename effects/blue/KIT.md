# น้ำเงิน ด้วงคีม · Blue Stag Beetle Rival — คิทต้นฉบับ (คัดลอกคำต่อคำ)

คัดลอกจาก prompt ที่เจ้าของส่งในแชทเอฟเฟกต์ ทุกตัวอักษร ไม่ได้แก้หรือแปล (ไฟล์แนบเดิม `ee4c2a9a-attachment.txt`)

````text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Blue Stag Beetle Rival
Element: Lightning
Role: Sub-DPS (target lock), blue member of a five-color insect hero squad
Look: chibi armored insect hero, full stag-beetle helmet with no face visible, glossy cobalt-blue helmet with two big jagged mandible horns curving up like a crown, a dark visor with a single V-shaped glowing cyan eye band, black bodysuit with glossy cobalt-blue shell armor and gold trim, blue elytra plates on the back with translucent blue wings, a squad hero belt with a gold buckle and a glowing blue core, clawed armored boots
Weapon: a short jagged mandible-shaped blade with crackling cyan lightning along its edge

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code
- Idle: he stands coolly with the blade lowered; small cyan sparks crackle along the blade and between the mandible horns; the V visor pulses

Scene:
- A "Squad Gauge" at the top with 5 colored lamps: red, blue, yellow, green, pink
- Enemy side: 3 target dummies with HP bars
- Ally side: a red silhouette (the leader) and 2 other placeholder allies

[COLORS]
Cobalt blue and black as the main colors
Polished gold trim
Electric cyan-white lightning
Deep navy storm sky for the ultimate

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: camera shake, hit-stop (sharp), screen flash, bloom/glow, particles, bouncing damage numbers (crits big and cyan-white).
Every strike must:
- leave a jagged cyan lightning slash trail
- crackle with branching sparks on impact
The "LOCK" mark is the signature: a glowing cyan crosshair made of two mandible shapes closing together, which stays on the enemy.
Cool, precise, calm mood.

[MOVES]
1. Basic – Pincer Slash
   - A quick reverse-grip slash with a jagged lightning trail
   - A branching spark burst on impact

2. Skill – Lightning Pincer Lock
   - He points the blade forward; the mandible tip charges with cyan lightning
   - He fires a lightning bolt that zigzags to the target
   - Two glowing mandible shapes snap shut around the enemy and form the "LOCKED" crosshair, which stays on it
   - A "+20% TEAM DMG" popup
   - The blue lamp lights up

3. Ultimate – Thunder Pincer
   (1) Cut-in: a cobalt-black stripe with mandible silhouettes and lightning, plus a bold title
   (2) The background becomes a dark stormy sky with thunder clouds
   (3) Lightning rises from his helmet horns and blade and forms a giant glowing pair of stag-beetle mandibles in the air
   (4) The giant mandibles clamp the LOCKED target; the screen freezes for a moment
   (5) A massive lightning burst explodes outward, with chain bolts jumping to every enemy
   (6) A "SPEED -30%" popup on the locked target
   (7) The blue lamp lights up

4. Talent – Rival
   - Test (red leader attacks the locked target, button):
     - he instantly dashes with a cyan afterimage and slashes the same target
     - a "RIVAL FOLLOW-UP" popup
   - Test (locked target dies to his hit, button):
     - the crosshair jumps in a zigzag lightning arc to the enemy with the lowest HP

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Camera shake
- Hit-stop duration
- Particle count
- Lightning branching amount
- Color pickers: cobalt / cyan lightning / gold
- Low-performance mode

Per move:
- Basic: slash speed, spark amount
- Skill: bolt zigzag amount, lock mark size
- Ultimate: giant mandible size, freeze duration, chain bolt count, storm background on/off, cut-in on/off
- Talent: dash speed, afterimage count

Buttons:
- Play each move
- Have the red leader attack the locked target
- Kill the locked target (test the lock jump)
- Set lit lamps (0–5)
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
````
