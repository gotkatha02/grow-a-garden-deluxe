# แมงมุม · Wolf Spider Sniper — คิทต้นฉบับ (คัดลอกคำต่อคำ)

คัดลอกจาก prompt ที่เจ้าของส่งในแชทเอฟเฟกต์ ทุกตัวอักษร ไม่ได้แก้หรือแปล (ไฟล์แนบเดิม `1d4b4cf0-attachment.txt`)

````text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Wolf Spider Sniper
Element: Poison
Role: Sub-DPS (sniping with web traps)
Look: chibi boy, messy dark-brown hair, six small glowing amber eyes on his forehead above two main amber eyes, a cool serious stare, a dark brown hooded cloak with tan trim and web-pattern lining, a spider brooch with an amber gem, a black face mask, a black tactical outfit with leather straps, pouches and metal knee guards, four mechanical spider legs extending from his back
Weapon: a long black sniper rifle with tan accents and an eight-lens amber scope; thin silk threads trail from the barrel

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code
- Idle: the mechanical spider legs flex and tap slowly; the eight scope lenses blink in sequence; a thin silk thread sways from the barrel

Scene:
- Enemy side: 3 target dummies, each with:
  - an HP bar
  - "Wound" icons showing ripeness 1–3
  - a web icon when trapped
- Ally side: 2 placeholder allies

[COLORS]
Dark brown and black as the main colors
Tan trim
Glowing amber for the eyes and scope
Silky white web threads
Toxic violet-green for the venom

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: camera shake, hit-stop, screen flash, bloom/glow, particles, bouncing damage numbers (crits big and amber-gold).
Every sniper shot must:
- show the amber scope glint first
- fire a thin, very fast tracer line
- give a sharp muzzle flash with a small smoke puff
- burst into violet venom splash on impact
Webs must:
- be thin glowing silk lines that stretch and stick
- have tiny dewdrop sparkles along them

[MOVES]
1. Basic – Venom Round
   - He shoulders the rifle; a quick scope glint
   - One fast shot
   - A violet venom splash on impact
   - A spider-venom wound icon sticks on

2. Skill – Web Trap
   - He fires a special web round that bursts mid-air into a spreading silk net
   - The net wraps the target and the enemies beside it
   - A web icon appears on each
   - Test (trapped enemy takes its turn, button):
     - the web tightens and glows
     - an automatic snipe shot comes in from off-screen
     - every wound icon on that enemy pulses and ripens +1

3. Ultimate – Eight-Eye Lock-On
   (1) Cut-in: a dark brown-amber stripe with web patterns and eight glowing eyes, plus a bold title
   (2) The background becomes a dark forest at night with a huge glowing spiderweb stretching across the whole screen
   (3) His mechanical legs plant into the ground as a tripod
   (4) Eight amber reticles appear and lock onto enemies one by one, each with a click
   (5) Eight rapid shots fire along the web lines; each hit bursts with venom
   (6) The giant web collapses onto every enemy, trapping them all

4. Talent – Still Ambush
   - If he was not hit since his last turn:
     - a "STILL" icon glows over him
     - his next shot shows a long scope glint, then a huge crit with "+40%" and a brief freeze-frame
   - If he gets hit (test button): the "STILL" icon breaks

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Camera shake
- Hit-stop duration
- Particle count
- Web thread thickness
- Color pickers: brown / amber / web white / venom
- Low-performance mode

Per move:
- Basic: tracer speed, venom splash size
- Skill: net spread size, tighten speed
- Ultimate: giant web size, lock-on speed, number of shots, forest background on/off, cut-in on/off
- Talent: scope glint duration, freeze-frame duration

Buttons:
- Play each move
- Have a trapped enemy take its turn
- Set each enemy's wounds
- Toggle Still Ambush
- Hit him (break Still)
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
````
