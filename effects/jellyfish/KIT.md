# แมงกะพรุน · Jellyfish Talisman Priestess — คิทต้นฉบับ (คัดลอกคำต่อคำ)

คัดลอกจาก prompt ที่เจ้าของส่งในแชทเอฟเฟกต์ ทุกตัวอักษร ไม่ได้แก้หรือแปล (ไฟล์แนบเดิม `3273d160-attachment.txt`)

````text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Jellyfish Talisman Priestess
Element: Lightning
Role: Support (counter-sting tentacles)
Look: chibi girl, soft pink wavy hair, a translucent iridescent jellyfish bell worn as a hat with gold trim and a flower pattern, flowing translucent tentacles hanging from the hat with pearl drops, a gold jellyfish hair ornament, blue eyes, a gentle sleepy smile, a white-lavender robe with purple panels, wave patterns, gold trim, a gold knot sash with tassels, white socks and purple shoes
Weapon: a gold-framed paper talisman card with an abstract glowing glyph

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code
- Idle: she floats and bobs slowly like a jellyfish; the tentacles drift and sway as if underwater; the bell pulses with a soft glow

Scene:
- Ally side: 3 allies (glowing silhouettes) with HP bars; one is the Tank with a red "Grudge" gauge
- An ally with a "Tentacle Talisman" shows glowing translucent tentacles floating around them
- Enemy side: 3 target dummies with HP bars and a "Numb" icon (stacks up to 3)

[COLORS]
Pastel pink and translucent iridescent lavender as the main colors
Gold trim
Pearl white
Soft electric cyan-pink for the stings
Deep-ocean navy with bioluminescent glow for the ultimate

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: camera shake (light), hit-stop, screen flash, bloom/glow, particles, bouncing numbers (damage white, crits big and pink-gold).
Every sting must:
- be a fast springy tentacle lash
- end in a small electric zap with tiny lightning sparks and floating bubbles
Everything must feel floaty, soft and translucent, like it's underwater.
Talisman glyphs must be abstract magical symbols (not real writing).

[MOVES]
1. Basic – Floating Talisman
   - She flicks the talisman card; it glides in a gentle curve to the target and sticks on
   - It flashes its glyph and pops with a small electric zap and bubbles

2. Skill – Talisman Tentacles
   - She raises the card; it splits into glowing paper strips that fly to the target ally
   - The strips unfold into translucent tentacles that circle the ally
   - A "Tentacle Talisman" icon appears
   - Test counter (enemy attacks that ally, button):
     - a tentacle lashes back at the attacker with an electric zap
     - a "FOLLOW-UP" popup
     - a "Numb" icon stacks on the attacker
     - "+5 Grudge" flows to the Tank's gauge

3. Ultimate – Jellyfish Sea
   (1) Cut-in: a pastel pink-lavender stripe with translucent jellyfish and talisman glyphs, plus a bold title
   (2) The background becomes a deep night ocean with drifting particles
   (3) Dozens of glowing jellyfish rise slowly from below, pulsing in different colors
   (4) Every ally gets a ring of tentacles
   (5) The jellyfish drift through the enemies; their tentacles sting each enemy with a chain of zaps
   (6) Every enemy gets 2 Numb stacks

4. Talent – Immortal
   - When she would be defeated (test button):
     - she shrinks into a tiny glowing polyp
     - the screen slows down
     - she swirls and grows back into her full form in a soft bloom of light
     - a "REJUVENATE" popup

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Camera shake
- Hit-stop duration
- Particle count
- Translucency
- Color pickers: pink / lavender / sting / ocean glow
- Low-performance mode

Per move:
- Basic: glide speed, zap size
- Skill: tentacle count, lash speed
- Ultimate: number of jellyfish, rise speed, glow pulse rate, cut-in on/off
- Talent: polyp shrink speed, regrow bloom size

Buttons:
- Play each move
- Have an enemy attack the talisman ally (test counter)
- Set Numb stacks
- Trigger rejuvenation
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
````
