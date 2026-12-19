# ซามูไรวัว · Chained Ox Samurai — คิทต้นฉบับ (คัดลอกคำต่อคำ)

คัดลอกจาก prompt ที่เจ้าของส่งในแชทเอฟเฟกต์ ทุกตัวอักษร ไม่ได้แก้หรือแปล (ไฟล์แนบเดิม `fabf9420-attachment.txt`)

````text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Chained Ox Samurai
Element: Earth
Role: Main DPS (grows stronger the more he endures)
Look: chibi boy, cream horns with gold swirl patterns, floppy ox ears, messy dark-brown hair, blue eyes, a stern frown, a gold ox-head hair ornament with a knot and tassels, a crimson kimono with gold sakura and wave patterns, a crimson hakama with gold hoof-print motifs, a gold rope sash, white tabi and sandals
Weapon: a big straight blade with a black-gold wave-patterned scabbard, bound by 5 gold chains

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code
- Idle: he grips the chained sword firmly; the chains rattle and glint now and then; dust shifts slightly at his feet

Scene:
- A "Chain" counter beside him with 5 chain-link icons; broken links are cracked and dim
- A red "Grudge" gauge
- Ally side: 2 placeholder allies; one is the Tank
- Enemy side: 3 target dummies with HP bars

[COLORS]
Crimson red and black as the main colors
Polished gold for the chains and trim
Cream for the horns
Earthy amber light
Molten gold-red light when the blade is released

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: camera shake (heavy), hit-stop (long), screen flash, bloom/glow, particles, bouncing damage numbers (crits big and red-gold), enemies recoil when hit.
Every sword strike must feel extremely heavy:
- the floor cracks in lines
- rock chunks fly up
- gold sparks burst off the chains
As more chains break:
- his aura gets stronger and redder
- the attack effects get bigger

[MOVES]
1. Basic – Chained Strike
   - He swings the still-chained sword; the chains rattle with the motion
   - On impact: a thud, a dust ring, gold sparks

2. Skill – Chain Lash
   - He brings the sword down hard on the target, with shockwaves reaching the enemies beside it
   - A red flash on himself shows the HP loss, with an HP number
   - A red streak flows into the Grudge gauge
   - If the gauge passes a 20-point step:
     - one chain on the sword strains, then SNAPS with a burst of gold links
     - the counter cracks one icon

3. Ultimate – Unchained
   (1) Cut-in: a crimson-gold stripe with snapping chains and a bold title
   (2) The background goes dark; a giant golden ox spirit stamps the ground behind him and cracks the floor
   (3) The remaining chains on the sword glow and snap one by one
   (4) He swings the sword in a huge arc across the whole field; the slash line burns red-gold
   (5) If all 5 chains are broken:
       - the move becomes a single straight cut on one target
       - the screen freezes, cracks like glass, then shatters
       - an extra-large damage number
   (6) After the move, 2 chains snake back and wrap around the sword with a clink

4. Talent – Five Chains
   - When the Tank sends Grudge to him (test button):
     - a glowing red football or energy orb flies to him
     - for each 20 points, a chain snaps with a gold burst
   - Each broken chain makes his red aura grow larger
   - A small "ATK↑ DEF↓" popup appears

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Camera shake
- Hit-stop duration
- Particle count
- Color pickers: crimson / gold / aura
- Low-performance mode

Per move:
- Basic: swing speed, crack length
- Skill: shockwave size, chain snap strength
- Ultimate: ox spirit size, arc width, glass-shatter strength, cut-in on/off
- Talent: aura size per chain

Buttons:
- Play each move
- Send Grudge from the Tank
- Set broken chain count (0–5)
- Set the Grudge gauge
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
````
