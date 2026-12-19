# ซามูไรนกกระเรียน · Crane Samurai — คิทต้นฉบับ (คัดลอกคำต่อคำ)

คัดลอกจาก prompt ที่เจ้าของส่งในแชทเอฟเฟกต์ ทุกตัวอักษร ไม่ได้แก้หรือแปล (ไฟล์แนบเดิม `c8bc6e8f-attachment.txt`)

````text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Crane Samurai
Element: Light
Role: Healer
Look: chibi girl, long silver hair in a high ponytail, a gold fan-shaped hair ornament with a sakura flower, gold tassels and blue ribbons, a red-crowned crane hairpin, small pink wing ornaments by her ears, blue eyes, a serious calm face, a pale pink kimono with a sakura pattern, blue wave-pattern (seigaiha) sleeves and hakama, a gold knot sash with tassels, white tabi socks and sandals
Weapon: a katana with a gold guard and blue tassels

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code
- Idle: she stands quietly with the katana lowered; tassels and ribbons sway gently; a few sakura petals drift past

Scene:
- Ally side: 3 allies (glowing silhouettes) with HP bars
- Up to 8 origami crane icons circle slowly above the team as a "Paper Crane" counter
- Enemy side: 3 target dummies

[COLORS]
Sakura pink and slate blue as the main colors
White paper
Gold trim
Pale dawn gold light for the ultimate

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: camera shake, hit-stop, screen flash, bloom/glow, particles, bouncing numbers (damage white, heals soft pink-gold).
Every sword strike must be iaido-style:
- she draws and sheathes in a flash
- the slash line appears on the enemy a moment AFTER the sword is back in its sheath
- then the cut opens with a burst of petals
Paper cranes must fold themselves from flat paper in a quick animation.
The mood must be calm, precise and beautiful.

[MOVES]
1. Basic – Quick Draw
   - She crouches slightly, then flashes forward and back
   - A soft "click" of the sheath (a visual flash)
   - A delayed slash line appears on the target
   - The cut bursts with sakura petals and light

2. Skill – Fold the Cranes
   - A sheet of paper floats up in front of her and folds itself into a crane
   - The crane glides to the target ally and bursts into a warm healing light
   - Then 3 more cranes fold in quick succession and join the circle above the team
   - The counter goes up by 3
   - Test follow-up (button):
     - one crane leaves the circle and glides to the lowest-HP ally
     - it heals with a soft burst of paper confetti

3. Ultimate – Thousand Cranes
   (1) Cut-in: a sakura-pink and slate-blue stripe with a wave pattern and a bold title
   (2) The background becomes a dawn sky over misty mountains, with sakura petals blowing across
   (3) She holds the katana up; a thousand paper cranes fold out of the air and stream over the whole team in a long winding river
   (4) Big heal numbers pop up on every ally; small debuffs are washed away
   (5) The cranes fill the circle up to 8
   (6) An "ENERGY+ on heal" aura glows for the duration

4. Talent – Thousand-Year Blade
   - Each time a crane is used, a small notch lights up (4 notches)
   - When 4 notches are lit:
     - she vanishes and reappears behind the lowest-HP enemy
     - one big iaido slash with a delayed cut line
     - petals and a light burst
     - a "FOLLOW-UP" popup
     - the notches reset

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Camera shake
- Hit-stop duration
- Particle count
- Petal amount
- Color pickers: sakura / slate blue / gold
- Low-performance mode

Per move:
- Basic: dash speed, slash delay, slash line length
- Skill: folding speed, crane glide speed
- Ultimate: number of cranes in the river, river width, dawn brightness, cut-in on/off
- Talent: teleport speed, slash size

Buttons:
- Play each move
- Trigger a follow-up (use one crane)
- Set crane count (0–8)
- Fill the notches (test the talent)
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
````
