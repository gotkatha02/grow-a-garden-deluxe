# คิตสึเนะ · Fox Fire Miko — คิทต้นฉบับ (คัดลอกคำต่อคำ)

คัดลอกจาก prompt ที่เจ้าของส่งในแชทเอฟเฟกต์ ทุกตัวอักษร ไม่ได้แก้หรือแปล (ไฟล์แนบเดิม `74b980ed-attachment.txt`)

````text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Fox Fire Miko
Element: Fire
Role: Main DPS (grows stronger over time)
Look: chibi girl, fox ears, long golden-orange hair, a gold fox mask worn on the side of her head with red cords and tassels, amber eyes, a confident small smile, a white kimono top with long sleeves embroidered with flaming fox motifs, a red hakama with gold fire and fox patterns, a red-gold knot sash, white tabi and sandals, two fluffy orange-and-white fox tails
Weapon: a naginata (Japanese polearm) with a red shaft and a curved silver blade etched with flames, plus a small flame charm on a cord

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code
- Idle: her tails sway; small fox-fire wisps flicker at the blade tip

Scene:
- A "Crown" hovers above her head with 5 gem slots
- A tail counter beside her showing 2/9 (spectral tails can appear behind her as the count rises)
- Fox-fire orbs float around her (count shown)
- Enemy side: 3 target dummies with HP bars
- Ally side: 2 placeholder allies

[COLORS]
Pure white and vermilion red as the main colors
Gold trim
Orange fox fire
A touch of blue-white at the core of the fox fire
Lantern glow at night for the ultimate

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: camera shake, hit-stop, screen flash, bloom/glow, particles, bouncing damage numbers (crits big and orange-gold).
Naginata slashes must:
- be long sweeping arcs with flame trails
- scatter embers and paper-charm-like sparks on impact
Fox fire must look like soft floating wisps that bob and flicker, not ordinary fireballs.

[MOVES]
1. Basic – Naginata Slash
   - She spins the naginata once and slashes in a wide arc with a flame trail
   - The blade tip grazes the enemy beside the target with a small ember burst

2. Skill – Fox Fire
   - A strong horizontal sweep across the target and the enemies beside it; the flames curve into a fox shape
   - Then 2 fox-fire wisps pop out and join the orbs circling her
   - Test start-of-turn (button):
     - every orb flies out at enemies in a homing curve
     - small fox-shaped bursts on impact

3. Ultimate – Nine-Tail Dance
   (1) Cut-in: a white-vermilion stripe with fox-mask motifs and drifting embers, plus a bold title
   (2) The background becomes a night scene lit by floating paper lanterns, with fox-fire wisps rising into the sky
   (3) All her tails ignite; she leaps and spins
   (4) A giant flaming fox spirit with as many tails as she has (2–9) appears behind her
   (5) She sweeps the whole field with one huge flaming arc; every enemy is hit
   (6) A "+15% per tail" damage popup appears
   (7) One Crown gem lights up

4. Talent – Growing Tails
   - When she gets an extra turn (test button):
     - a new glowing tail grows out with a burst of fox fire
     - the counter goes up (for example 3/9)
     - one more orb appears
   - When she reaches 9/9:
     - the screen flashes white-gold
     - nine spectral tails fan out behind her in full
     - her outline glows orange
     - a "NINE-TAILED FORM" banner appears
     - every attack after that releases fox fire

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Camera shake
- Hit-stop duration
- Particle count
- Color pickers: white / vermilion / fox fire / fire core
- Low-performance mode

Per move:
- Basic: slash arc size, flame trail length
- Skill: orb size, homing speed
- Ultimate: fox spirit size, lantern count, arc width, cut-in on/off
- Talent: tail grow speed, transformation flash strength

Buttons:
- Play each move
- Trigger start-of-turn fox fire
- Add a tail
- Set tail count (2–9)
- Set Crown gems
- Trigger the nine-tailed form
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
````
