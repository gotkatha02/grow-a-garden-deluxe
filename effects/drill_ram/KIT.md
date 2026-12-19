# แกะสว่าน · Ram Drill Miner — คิทต้นฉบับ (คัดลอกคำต่อคำ)

คัดลอกจาก prompt ที่เจ้าของส่งในแชทเอฟเฟกต์ ทุกตัวอักษร ไม่ได้แก้หรือแปล (ไฟล์แนบเดิม `243b4688-attachment.txt`)

````text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Ram Drill Miner
Element: Earth
Role: Main DPS (drills through Guard)
Look: chibi girl, huge fluffy white wool-like hair in a high ponytail, curled tan ram horns, floppy sheep ears, tan skin, amber eyes, a confident smile, an orange work jumpsuit with pockets and reflective stripes, rolled sleeves, a black belt, brown lace-up work boots
Weapon: a large handheld drill with a yellow motor housing and a long spiral steel bit

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code
- Idle: she rests the drill and revs it now and then; the bit spins briefly with small sparks; her wool hair bounces

Scene:
- A "Heat" gauge beside her with 8 segments that glow from yellow to orange to white-hot
- Enemy side: 3 target dummies standing in a row, each with an HP bar and a "Guard" bar
- Ally side: 2 placeholder allies

[COLORS]
Safety orange and fluffy white as the main colors
Steel silver for the bit
Industrial yellow
Earth brown rocks
Molten orange-white sparks for heat

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: camera shake (rapid vibration while drilling), hit-stop, screen flash, bloom/glow, particles, bouncing damage numbers (many small rapid numbers, crits big and orange-gold).
Every drilling attack must:
- spin the bit with a motion blur
- throw a continuous stream of sparks and rock chips
- leave a glowing spiral hole mark on the enemy
As Heat rises:
- the drill bit glows hotter, from steel to orange to white-hot
- the sparks get bigger

[MOVES]
1. Basic – Light Drill
   - She thrusts the drill; 3 quick spinning hits with small spark bursts
   - The Guard bar drops in small steps

2. Skill – Deep Drill
   - She braces and drills continuously into the target for 6 hits, with a growing spark fountain
   - Heat +2
   - If the Guard breaks partway (test button):
     - the Guard shatters
     - she pushes straight through, and the remaining hits continue into the next enemy behind it with a "PIERCE" popup

3. Ultimate – Burrow Through
   (1) Cut-in: an orange-and-hazard-stripe banner with a spinning drill and a bold title
   (2) The screen switches to an underground cross-section view: dirt layers, rocks and buried crystals
   (3) She dives into the ground and tunnels along under the enemies, leaving a glowing tunnel
   (4) She erupts upward under each enemy in turn; each eruption bursts with rock, dust and sparks
   (5) Final eruption: the biggest blast, with a huge rock pillar
   (6) A "+10% per Heat" popup appears

4. Talent – Red-Hot Drill
   - When she receives an armor shard (test button): the shard flies into the drill and melts into it; one Heat segment lights up
   - At 8 Heat (Overheat):
     - the drill turns white-hot, with steam and heat shimmer around her
     - an "OVERHEAT" banner appears
     - test Overheat skill: the drill goes straight through the Guard bar with no resistance, a huge white-hot spiral, then the Heat gauge cools down to 0

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Camera shake
- Hit-stop duration
- Particle count
- Spark amount
- Color pickers: orange / steel / heat glow
- Low-performance mode

Per move:
- Basic: spin speed, number of hits
- Skill: number of hits, spark fountain size
- Ultimate: tunnel speed, eruption size, underground layer detail, cut-in on/off
- Talent: Overheat glow strength, cooldown speed

Buttons:
- Play each move
- Set each enemy's Guard
- Trigger a Guard break mid-drill
- Add a shard
- Set Heat (0–8)
- Trigger Overheat
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
````
