# นกยูง · Peacock Gunslinger — คิทต้นฉบับ (คัดลอกคำต่อคำ)

คัดลอกจาก prompt ที่เจ้าของส่งในแชทเอฟเฟกต์ ทุกตัวอักษร ไม่ได้แก้หรือแปล (ไฟล์แนบเดิม `73ea3b07-attachment.txt`)

````text
Build an HSR-style (Honkai: Star Rail) VFX showcase page for a turn-based game.
- One HTML file only (PixiJS or Canvas/WebGL)
- Must open directly in a browser
- Must run smoothly on mobile at 60fps

[CHARACTER]
Name: Peacock Gunslinger
Element: Light
Role: Main DPS (follow-up burst)
Look: chibi girl, long wavy teal-blue hair fading to green, peacock feather crest with eye-spot feathers behind her head, a long peacock-tail cape covered in eye-spot feathers, golden eyes, a confident smirk, a teal cowboy hat with gold trim and a feather brooch with a blue gem, teal-gold fringed vest, white knotted top, denim shorts, a leather gun belt with ornate holsters, fingerless gloves, tall brown cowboy boots with gold patterns
Weapon: twin ornate gold revolvers with engraved feather patterns

Sprite:
- Use the attached image as the sprite
- Remove the green background with chroma key in code
- Idle: she spins one revolver on her finger with a glowing gold ring trail; the tail-cape feathers sway; the eye-spots shimmer now and then

Scene:
- A 6-chamber revolver cylinder icon beside her showing remaining bullets (filled chambers glow gold)
- Enemy side: 3 target dummies with HP bars; an enemy with a "Feather Eye" mark shows a glowing peacock eye-spot icon over it
- Ally side: 2 placeholder allies who can attack (to trigger follow-ups)

[COLORS]
Peacock teal and blue-green as the main colors
Polished gold for guns and trim
Deep sapphire for the eye-spots
Warm leather brown
Golden-orange sunset light for the ultimate

[EFFECT RULES — apply to every move]
Every move must have all 5 phases: wind-up → cast → travel → impact → smoke fade.
Must include all of these: camera shake, hit-stop, screen flash, bloom/glow, particles, bouncing damage numbers (crits big and gold-teal).
Every gunshot must:
- have a bright gold muzzle flash shaped like a small feather burst
- leave a thin gold-teal tracer line
- pop a small eye-spot shaped spark on impact
- eject spent brass casings that fall with a twinkle
The mood must be stylish, flashy and confident, like a western showdown.

[MOVES]
1. Basic – Twin Shot
   - She draws both revolvers and fires once each in quick succession
   - Two tracers and two impact sparks

2. Skill – Spin the Cylinder
   - She flips both guns into a fast spin with glowing gold rings
   - Six glowing bullets fly into the cylinder one by one; the cylinder icon fills to 6/6
   - She fires one marking shot that stamps a glowing peacock "Feather Eye" on the target
   - Test follow-up (ally attacks the marked target, button):
     - she snaps a quick shot from the hip
     - "FOLLOW-UP" popup
     - one chamber empties

3. Ultimate – Peacock Display
   (1) Cut-in: a teal-gold stripe with peacock feathers and a silhouette of her tipping her hat, plus a bold title
   (2) The background becomes a golden sunset over a western desert town street
   (3) She turns her back to the camera; her tail-cape fans out into a huge glowing peacock display that fills the screen
   (4) Every eye-spot on the tail lights up and fires a gold-teal bullet beam at the enemies — 12 shots in a dazzling cascade
   (5) She spins around, twirls both guns, and the cylinder refills to 6/6
   (6) Every enemy gets a Feather Eye mark

4. Talent – Fan the Hammer
   - When she receives a "Signal" (test button):
     - a lightning-note icon flies to her
     - she holds one revolver steady and fans the hammer with her other hand
     - she empties every remaining bullet into one target in a rapid burst
     - each shot's damage number grows larger
     - the 6th shot is a huge crit with a giant feather-eye explosion and a brief freeze-frame
     - the cylinder icon empties

[TUNING PANEL]
Must be collapsible and easy to use on mobile.

General:
- Time speed (0.25x–2x)
- Overall intensity
- Bloom
- Camera shake
- Hit-stop duration
- Particle count
- Color pickers: teal / gold / eye-spot / sunset
- Low-performance mode

Per move:
- Basic: muzzle flash size, tracer length
- Skill: gun spin speed, bullet load speed
- Ultimate: tail display size, number of shots, sunset background on/off, cut-in on/off
- Talent: fan-the-hammer speed, damage-number growth, final-shot freeze duration

Buttons:
- Play each move
- Have an ally attack the marked target (test follow-up)
- Send a Signal (test fan the hammer)
- Set bullets (0–6)
- Loop playback
- Reset values
- Export/import settings as a JSON preset

[REQUIREMENTS]
- All effects procedural, in code. No external files except the character image
- Split the code into one function per move, using the same structure as the other characters' VFX files, so it can be reused
````
