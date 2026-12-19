# ค้างคาว · Night Needle Bat — คิทต้นฉบับ (คัดลอกคำต่อคำ)

คัดลอกจาก prompt ที่เจ้าของส่งในแชทเอฟเฟกต์ ทุกตัวอักษร ไม่ได้แก้หรือแปล (ไฟล์แนบเดิม `249f846c-attachment.txt`)

````text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Night Needle Bat
Element: Shadow
Role: Main DPS (drains life from wounds, heals herself)
Look: chibi girl, big pink-lavender bat ears, wavy lavender bob hair, a gold bat hair clip with a purple gem and ribbons, purple eyes, a sly sweet smile, small lavender bat wings on her back, a black gothic-lolita jacket and skirt with gold trim and bat-wing hem patterns, a purple sash with a gold knot and tassels, a frilly white collar and cuffs, a purple bow, frilly socks, black Mary Jane shoes
Weapon: a giant silver sewing needle

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code
- Idle: her ears twitch, her small wings flap now and then, and she taps the needle lightly against her shoe

Scene:
- A violet "Reserve" bar on top of her HP bar (0–50%)
- Enemy side: 3 target dummies, each with an HP bar and "Wound" icons showing ripeness 1–3
- Ally side: 2 placeholder allies

[COLORS]
Lavender and black as the main colors
Gold trim
Royal purple
Pink wing membranes
Ruby-violet glowing life energy (NOT realistic blood, keep it magical and cute)

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: camera shake, hit-stop, screen flash, bloom/glow, particles, bouncing numbers (damage white, crits big and violet-gold, heals ruby-violet).
Every "drain" must:
- pull glowing ruby-violet ribbons of light from the enemy's wound icons back into the needle, then into her
- keep the wound icon in place (it only pulses, it does NOT disappear)
The mood must be elegant, gothic and mischievous.

[MOVES]
1. Basic – Needle Prick
   - She does a small hop and thrusts the needle
   - A thin silver flash
   - On impact: a small violet burst and a tiny bat silhouette that flutters away
   - A "Fang Mark" wound icon sticks on

2. Skill – Sip of Life
   - She plunges the needle deep into the target
   - Every wound icon on the target pulses
   - Ruby-violet ribbons of light flow from each wound through the needle into her
   - Damage numbers grow with each wound's ripeness
   - A heal number appears on her
   - The Fang Mark's ripeness goes up by 1 with a glow

3. Ultimate – Bat Night
   (1) Cut-in: a black-lavender stripe with bat-wing patterns and a full moon, plus a bold title
   (2) The background becomes a gothic castle under a huge full moon
   (3) She bursts into a swarm of hundreds of small lavender bats
   (4) The swarm sweeps through every enemy, pulling light ribbons from every wound
   (5) Small heal sparkles rain on the team
   (6) The swarm gathers back into her above the enemy with the most wounds
   (7) She drops down with a giant needle thrust; the screen freezes for a moment and then bursts violet

4. Talent – Full of Life
   - When a heal overflows her HP (test button): the extra flows into the violet "Reserve" bar
   - A small "ATK+X%" popup matching the bar
   - When an enemy hits her (test button):
     - the Reserve bar absorbs it first
     - it cracks and shrinks a little before her HP drops

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Camera shake
- Hit-stop duration
- Particle count
- Color pickers: lavender / gold / life energy
- Low-performance mode

Per move:
- Basic: thrust speed, bat silhouette on/off
- Skill: ribbon count, ribbon flow speed
- Ultimate: number of bats in the swarm, moon size, final thrust size, cut-in on/off
- Talent: Reserve bar crack strength

Buttons:
- Play each move
- Set each enemy's wounds
- Overheal (fill Reserve)
- Have an enemy attack her
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
````
