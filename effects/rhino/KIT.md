# แรด · Rhino Heavy Gunner — คิทต้นฉบับ (คัดลอกคำต่อคำ)

คัดลอกจาก prompt ที่เจ้าของส่งในแชทเอฟเฟกต์ ทุกตัวอักษร ไม่ได้แก้หรือแปล (ไฟล์แนบเดิม `f653ea50-attachment.txt`)

````text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Rhino Heavy Gunner
Element: Fire
Role: Sub-DPS (opens heavy Guard)
Look: chibi girl, messy silver-lavender hair, a small white rhino horn on her forehead, round gray rhino ears with pink inner, a short tufted tail, gray eyes, a serious determined frown, gunmetal and olive armored combat gear with hazard-yellow accents, armored shoulder pads, a black crop top with chest plate, leather straps and belts with shotgun shell pouches, armored gloves, heavy mechanical armored boots
Weapon: a huge drum-fed breaching cannon carried on her shoulder, with a horn-shaped muzzle brake

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code
- Idle: she shifts the heavy cannon on her shoulder; the drum magazine clicks and rotates slightly; a small wisp of smoke drifts from the muzzle

Scene:
- Enemy side: 3 target dummies with HP bars and "Guard" bars; one is a big boss dummy with a thick full Guard bar
- A "BROKEN" (staggered) icon appears when a Guard breaks
- Ally side: 2 placeholder allies; one is the Main DPS, to receive armor shards

[COLORS]
Gunmetal gray and olive drab as the main colors
Hazard yellow
Brass shell casings
Explosive orange-red fire and white-hot muzzle blast
Dust gray smoke

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: camera shake (very heavy), hit-stop (long), screen flash, bloom/glow, particles, bouncing damage numbers (crits big and orange-gold).
Every cannon shot must:
- have a huge muzzle blast with a fire ring and thick smoke
- push her back a step from the recoil
- eject a large brass shell that drops and bounces with a clank
- burst on impact into fire, shrapnel and dust
When a Guard breaks:
- the Guard bar shatters like plated metal
- glowing shards fly out

[MOVES]
1. Basic – Buckshot
   - She lowers the cannon to hip level and fires a cone of buckshot
   - Many small spark impacts on the target and a few on enemies beside it
   - The Guard bar drops a little

2. Skill – Breaching Shell
   - She braces, plants her feet, and aims carefully; a targeting reticle locks onto the target
   - She fires one massive shell with a heavy tracer
   - A huge armor-piercing explosion; the Guard bar takes a big chunk
   - If the target's Guard was full: a "x2 BREACH" popup and an even bigger blast

3. Ultimate – Rhino Charge
   (1) Cut-in: a gunmetal-and-hazard-stripe banner with a charging rhino silhouette and a bold title
   (2) The background becomes a smoky battlefield with dust clouds and distant fires
   (3) A giant spectral rhino made of orange fire charges beside her
   (4) She lowers her head and charges horn-first into the front enemies, sending them flying
   (5) She swings the cannon down and fires point-blank, and the blast engulfs every enemy
   (6) Any Guard broken by this move shatters, with a "STAGGER +1" popup

4. Talent – Rhino Horn Breaker
   - Enemies with Guard above 70% show a cracked-armor "WEAK SHELL" icon
   - When an enemy's Guard breaks from her shot (test button):
     - one extra glowing shard falls out and flies to the Main DPS
     - a "+1 SHARD" popup appears

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Camera shake
- Hit-stop duration
- Particle count
- Smoke amount
- Color pickers: gunmetal / hazard yellow / fire
- Low-performance mode

Per move:
- Basic: buckshot cone width, number of pellets
- Skill: aim time, explosion size, recoil distance
- Ultimate: rhino spirit size, charge speed, blast radius, cut-in on/off
- Talent: shard flight speed

Buttons:
- Play each move
- Set each enemy's Guard
- Set the boss Guard to full
- Trigger a Guard break
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
````
