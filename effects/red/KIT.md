# แดง ด้วงกว่าง · Red Rhino Beetle Leader — คิทต้นฉบับ (คัดลอกคำต่อคำ)

คัดลอกจาก prompt ที่เจ้าของส่งในแชทเอฟเฟกต์ ทุกตัวอักษร ไม่ได้แก้หรือแปล (ไฟล์แนบเดิม `ca6fe1fc-attachment.txt`)

````text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Red Rhino Beetle Leader
Element: Fire
Role: Main DPS, leader of a five-color insect hero squad
Look: chibi armored insect hero, full rhinoceros-beetle helmet with no face visible, glossy crimson-red helmet with sharp layered side fins and one big curved horn, a dark visor with two sharp slanted glowing gold eyes, black bodysuit with glossy crimson shell armor plates and gold trim, two red elytra shell plates on the back with amber insect wings, a squad hero belt with a gold buckle and a glowing red core, clawed armored boots
Weapon: a red-black katana with a gold crescent guard and a glowing gold-orange edge

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code
- Idle: he stands ready with the katana lowered; the visor eyes pulse; the belt core glows; the elytra shift slightly

Scene:
- A "Squad Gauge" at the top with 5 colored lamps: red, blue, yellow, green, pink
- Enemy side: 3 target dummies with HP bars; one can show a blue "LOCKED" crosshair mark
- Ally side: 3 placeholder allies (glowing silhouettes in blue, yellow and green)

[COLORS]
Crimson red and black as the main colors
Polished gold trim
Fiery gold-orange blade light
Amber wings
Tokusatsu-style bright explosion colors

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: camera shake (heavy), hit-stop, screen flash, bloom/glow, particles, bouncing damage numbers (crits big and red-gold).
Every sword strike must:
- leave a sharp gold-orange flame slash trail
- burst into sparks and embers on impact
Tokusatsu flavor:
- dramatic pose before big moves
- colorful explosion bursts behind him after finishers

[MOVES]
1. Basic – Horn Slash
   - A quick diagonal katana slash with a gold-orange flame trail
   - Embers and sparks on impact

2. Skill – Horn Uppercut
   - He crouches low, then slashes upward in a rising arc like a beetle flipping its opponent with its horn
   - The target is launched slightly with a flame pillar
   - The enemies beside it take a smaller shockwave
   - The red lamp on the Squad Gauge lights up
   - If the target has the blue LOCKED mark: a "+30%" popup and a bigger flame pillar

3. Ultimate – Crimson Wing Judgment
   (1) Cut-in: a crimson-black stripe with a beetle-horn silhouette and gold flames, plus a bold title
   (2) He spreads his elytra and amber wings and launches into the sky; the camera follows him up into a burning sunset sky
   (3) He turns and dives straight down; the katana ignites in giant gold flames
   (4) A huge diving slash sweeps across every enemy
   (5) Then a final vertical cut on the main target
   (6) He lands with his back turned, flicks the katana, and multi-colored tokusatsu explosions burst behind him
   (7) The red lamp lights up, and one unlit lamp lights up with a "RALLY" popup

4. Talent – Squad Leader
   - Each lit lamp on the Squad Gauge adds a glowing ring around him with "ATK +8% per lamp"
   - Test squad finisher (button, all lamps lit):
     - the lamps fly into his katana one by one in their colors
     - the blade glows rainbow
     - he delivers one huge finishing slash with a giant damage number

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Camera shake
- Hit-stop duration
- Particle count
- Color pickers: crimson / gold flame / wing amber
- Low-performance mode

Per move:
- Basic: slash arc size, ember amount
- Skill: uppercut height, flame pillar size
- Ultimate: flight height, dive speed, flame blade size, explosion colors and count, cut-in on/off
- Talent: lamp flight speed, rainbow blade intensity

Buttons:
- Play each move
- Toggle the LOCKED mark on the target
- Set lit lamps on the Squad Gauge (0–5)
- Trigger the squad finisher
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
````
