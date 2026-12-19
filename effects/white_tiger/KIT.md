# เสือขาว · White Tiger Samurai — คิทต้นฉบับ (คัดลอกคำต่อคำ)

คัดลอกจาก prompt ที่เจ้าของส่งในแชทเอฟเฟกต์ ทุกตัวอักษร ไม่ได้แก้หรือแปล (ไฟล์แนบเดิม `a7b89d80-attachment.txt`)

````text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: White Tiger Samurai
Element: Wind
Role: Main DPS (counter-draw)
Look: chibi boy, wild white hair with black tiger stripes in a high ponytail tied with a blue cord, white tiger ears, a long striped tail, icy blue eyes, a stern cold stare, a white haori with black tiger stripes and a tiger-head emblem on the sleeve, black kimono with light samurai armor plates, a big cobalt-blue sash bow with tassels, blue knot cords, fingerless gloves, black-and-white tabi and sandals
Weapon: a very long odachi with a striped white-black scabbard and a gold guard, resting on his shoulder

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code
- Idle: he rests the odachi on his shoulder, perfectly still; only his tail and ponytail sway; a faint cold wind swirls at his feet

Scene:
- A "Tiger Stripe" counter beside him (15 thin stripe marks that light up white-blue)
- A red "Grudge" gauge
- Ally side: 2 allies (glowing silhouettes); one is the Tank
- Enemy side: 3 target dummies with HP bars

[COLORS]
Pure white and ink black as the main colors (tiger stripes)
Cobalt blue cords and accents
Polished gold guard
Cold silver-blue wind
Moonlight white for the ultimate

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: camera shake, hit-stop (very sharp), screen flash, bloom/glow, particles, bouncing damage numbers (crits big and blue-white).
Every sword strike must:
- be a sharp white-blue slash with ink-brush style edges
- carry a gust of cold wind
- make faint tiger-stripe-shaped streaks appear in the slash trail
The mood must be calm and deadly: stillness, then a flash.

[MOVES]
1. Basic – Odachi Sweep
   - He swings the long odachi off his shoulder in a wide horizontal arc
   - An ink-brush white-blue slash with wind
   - The enemy beside the target is caught by the tip

2. Skill – Hidden Blade Stance
   - He slowly sheathes the odachi and lowers into a crouched iai stance
   - Everything goes quiet: a thin blue ring of wind circles him, with a "STANCE" icon
   - Test counter (enemy attacks an ally, button):
     - he vanishes in a white flash, appears beside the attacker, and the blade is already back in its sheath
     - a split-second later, a sharp slash line opens on the attacker
     - "COUNTER" popup, and one stripe lights up
     - if Grudge is spent: a red-tinged slash with "x2"

3. Ultimate – White Tiger's Fang
   (1) Cut-in: a white-black stripe with ink-brush tiger stripes and a blue moon, plus a bold title
   (2) The background goes dark: a vast moonlit plain in silence, with drifting white petals frozen in mid-air
   (3) Every lit stripe flies off the counter and wraps around the scabbard
   (4) A giant white tiger spirit made of ink-brush strokes appears behind him, crouching
   (5) He draws once — a single blinding horizontal flash across the entire screen
   (6) He is sheathed; a moment of silence
   (7) The cut opens across every enemy at once with a huge burst of wind and ink splashes
   (8) A "+10% per stripe" popup; the counter resets

4. Talent – Tiger Stripes
   - Each counter lights a stripe with a soft chime
   - Test lethal-hit interception (button):
     - a giant red warning icon appears over the targeted ally
     - he intercepts first with a counter-draw
     - the incoming hit splits in two, with a "-50%" popup

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Camera shake
- Hit-stop duration
- Particle count
- Ink-brush strength
- Color pickers: white / ink black / cobalt / wind
- Low-performance mode

Per move:
- Basic: arc width, wind amount
- Skill: stance ring size, counter delay
- Ultimate: tiger spirit size, flash width, silence duration, petal amount, cut-in on/off
- Talent: interception warning size

Buttons:
- Play each move
- Have an enemy attack an ally (test counter)
- Trigger a lethal-hit interception
- Set stripes (0–15)
- Set the Grudge gauge
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
````
