# ฉลาม · Sawtooth Shark Raider — คิทต้นฉบับ (คัดลอกคำต่อคำ)

คัดลอกจาก prompt ที่เจ้าของส่งในแชทเอฟเฟกต์ ทุกตัวอักษร ไม่ได้แก้หรือแปล (ไฟล์แนบเดิม `61236f89-attachment.txt`)

````text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Sawtooth Shark Raider
Element: Water
Role: Main DPS (hybrid: Wounds + follow-ups)
Look: chibi boy, spiky navy-blue hair with white streaks, pointed ears, fierce blue eyes, a wide grin with sharp shark teeth, red gill-mark scars on his neck, a shark-tooth necklace, a shark dorsal fin on his back and a big shark tail, an open sleeveless navy vest with a torn white-and-navy cape with ocean-wave patterns, bandaged forearms and fists, a belt with anchor buckles and chains, a blue sash, baggy black pants with great-wave patterns, buckled sandals
Weapon: a massive dark greatsword with a row of shark teeth along its spine, a wrapped hilt with an anchor charm and blue ribbon, carried on his shoulder

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code
- Idle: he grins and rolls his shoulder under the greatsword; his tail sways like swimming; small water droplets drip off the blade

Scene:
- Enemy side: 3 target dummies with HP bars and "Wound" icons showing ripeness 1–3
- Ally side: 2 placeholder allies who can attack (to trigger follow-ups)
- A "FRENZY" bite counter beside him (0–6)

[COLORS]
Deep navy and white as the main colors
Bright ocean blue
Bronze anchors and chains
Sea foam white
Crimson red only for the "scent" trails, kept stylized, not gory

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: camera shake (heavy), hit-stop, screen flash, bloom/glow, particles, bouncing damage numbers (crits big and blue-white).
Every sword strike must:
- have a heavy jagged slash with sawtooth-shaped edges
- splash seawater and foam
- throw spark chips from the teeth
Shark dashes must:
- look like a shark cutting through water: a fin-shaped wake trail and spray

[MOVES]
1. Basic – Saw Slash
   - He swings the greatsword off his shoulder in a heavy jagged arc
   - Water splash and foam on impact
   - A "Sawtooth" wound icon sticks on

2. Skill – Rip and Tear
   - He plants his feet and drags the sawtooth blade across the target for 3 grinding hits
   - Continuous sparks and spray
   - A wound icon stacks on each hit
   - If the target is below 50% HP: a red "+30%" popup and bigger hits

3. Ultimate – Shark Frenzy
   (1) Cut-in: a navy-white stripe with great-wave patterns and shark teeth, plus a bold title
   (2) The background becomes a deep dark ocean with a swirling whirlpool and shark silhouettes circling
   (3) He spins the greatsword overhead and slams a huge horizontal wave-slash across every enemy
   (4) His eyes glow; a navy shark-shaped aura surrounds him, with a "FRENZY" banner
   (5) Test frenzy (ally attacks a wounded enemy, button):
       - he dashes with a fin-wake trail
       - he chomps the enemy with a shark-jaw shaped slash
       - "FOLLOW-UP" popup; the bite counter goes up
       - each bite's damage number grows

4. Talent – Scent of Blood
   - When a wound reaches full ripeness (test button):
     - a thin red scent trail floats from the enemy to him
     - he sniffs and grins
     - he instantly dashes in with a fin-wake and slashes
     - "FOLLOW-UP" popup

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Camera shake
- Hit-stop duration
- Particle count
- Water/foam amount
- Color pickers: navy / ocean blue / bronze / scent red
- Low-performance mode

Per move:
- Basic: slash arc size, splash size
- Skill: number of hits, spark amount
- Ultimate: whirlpool size, number of shark silhouettes, wave-slash width, cut-in on/off
- Talent/Frenzy: dash speed, fin-wake length

Buttons:
- Play each move
- Have an ally attack a wounded enemy (test frenzy)
- Ripen a wound to full (test scent)
- Set each enemy's wounds and HP
- Set bite counter
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
````
