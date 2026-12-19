# ตัวนิ่ม · Armadillo Riot Guard — คิทต้นฉบับ (คัดลอกคำต่อคำ)

คัดลอกจาก prompt ที่เจ้าของส่งในแชทเอฟเฟกต์ ทุกตัวอักษร ไม่ได้แก้หรือแปล (ไฟล์แนบเดิม `64c879ad-attachment.txt`)

````text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Armadillo Riot Guard
Element: Earth
Role: Tank (bodyguard)
Look: chibi boy, messy brown hair, an armadillo shell hood made of tan segmented plates, pointed armadillo ears, amber-brown eyes, a calm serious face, a tan and brown tactical riot outfit with a plate carrier vest full of pouches, black undersuit, knee pads, heavy laced combat boots, armadillo-shell plates on his shoulders and back
Weapons: a large segmented armadillo-shell riot shield with a metal frame on one arm, a short double-barrel pump shotgun in the other hand

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code
- Idle: he holds the shield up in a steady guard stance and scans left and right; the shell plates on his back shift slightly as he breathes

Scene:
- A row of 6 small shell-plate icons beside him as a "Scale Armor" counter
- Under his HP bar: a red "Grudge" gauge
- Ally side: 2 allies (glowing silhouettes); one is the Main DPS
- Enemy side: 3 target dummies

[COLORS]
Sandy tan and earthy brown as the main colors
Dark gunmetal for the frame and shotgun
Leather brown
Dust and canyon orange
Orange-gold muzzle flash
Pale blue-white for damage reduction

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: camera shake (heavy), hit-stop, screen flash, bloom/glow, particles, bouncing numbers (damage white, crits big and orange-gold, blocked damage gray).
Shield blocks must:
- show a hex-pattern energy flash across the shield
- throw sparks and dust
- push him back a step
Shotgun blasts must have a wide spark cone and smoke.
The mood must be sturdy, reliable and tough.

[MOVES]
1. Basic – Point-Blank Buckshot
   - He steps in behind his shield, pokes the shotgun around the side and fires
   - A spark cone and smoke puff
   - The shell ejects with a pump-action clack

2. Skill – Bodyguard
   - He points at the chosen ally; a glowing tan-gold tether links them, and a shield icon appears over that ally
   - Test (enemy attacks the guarded ally, button):
     - he dashes and slides in front of the ally with the shield
     - a big block flash with "-40%"
     - one shell-plate icon pops off and clatters away
     - a red streak flows into the Grudge gauge
     - he fires a shotgun counter at the attacker

3. Ultimate – Curl and Roll
   (1) Cut-in: a tan-brown stripe with a hex shell pattern and a bold title
   (2) The background becomes a dusty desert canyon
   (3) He curls into a perfect armored ball; a pale blue-white hex dome spreads over the whole team with a "DMG -50%" popup
   (4) Test incoming hits (button): the hits splash off the dome, and a "STORED" counter rises on the ball
   (5) Release (button):
       - the ball spins up and rolls through every enemy with dust trails and impact rings
       - a huge final bounce slam
       - he uncurls
       - the red Grudge orb flies to the Main DPS

4. Talent – Scale Armor
   - Each block knocks off one plate icon
   - At the start of his turn, one plate regrows with a click
   - When all 6 plates are gone (test button): he auto-curls into the ball with an "AUTO-CURL" banner

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Camera shake
- Hit-stop duration
- Particle count
- Dust amount
- Color pickers: tan / gunmetal / dome blue / muzzle flash
- Low-performance mode

Per move:
- Basic: spark cone width, smoke amount
- Skill: dash speed, block flash size
- Ultimate: dome size, roll speed, number of bounces, canyon background on/off, cut-in on/off
- Talent: plate pop strength

Buttons:
- Play each move
- Have an enemy attack the guarded ally
- Send hits into the dome
- Release the roll
- Set plates (0–6)
- Set the Grudge gauge
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
````
