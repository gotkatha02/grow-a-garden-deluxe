# กัปตันปลาหมึก · Octopus Anchor Captain — ชุดท่าจากโค้ดเอฟเฟกต์ (ไม่ใช่ต้นฉบับ)

> ⚠️ **ไฟล์นี้ไม่ใช่ prompt ต้นฉบับของเจ้าของ** ต้นฉบับของฮีโร่ตัวนี้พิมพ์ไว้ในแชทเอฟเฟกต์ และไม่ได้ถูกเก็บเป็นไฟล์ในแชทนั้น จึงคัดลอกคำต่อคำไม่ได้ ข้อมูลข้างล่างอ่านจากโค้ดของหน้าเอฟเฟกต์ที่เจ้าของรับไปแล้ว: ชื่อท่าตรงตามที่ใช้ในหน้าเอฟเฟกต์ ส่วนคำอธิบายแต่ละจังหวะเป็นคำของแชทเอฟเฟกต์ (สรุปจากต้นฉบับตอนสร้าง) ใช้อ้างอิงได้ แต่ห้ามถือว่าเป็นคิทต้นฉบับ

- id: `octopus_captain`
- ธาตุ (จากโค้ด): น้ำ
- สาย (เดาจากกลไกในโค้ด): สายส่งไม้

## หัวไฟล์โค้ด

```text
OCTOPUS ANCHOR CAPTAIN · Water · Main DPS (follow-up receiver) — heavy anchor + springy tentacles
   moves: skillBasic / skillSkill / skillUlt / skillSignal (talent)
```

## Basic — Anchor Swing

- ป้ายในหน้า: BASIC ATK · Anchor Swing
- ยาว 2.67 วินาที · จังหวะโดน 1 ครั้ง
- จังหวะในโค้ด:
  - ① wind-up: grab the chain
  - ② cast: one loop of the chain (motion blur)
  - ③ travel: slam in an arc onto the target
  - ④ impact: HEAVY — long hit-stop, hard shake, water + foam + iron sparks
  - ⑤ fade: the anchor swings back to rest

## Skill — Drop Anchor

- ป้ายในหน้า: SKILL · Drop Anchor
- ยาว 3.35 วินาที · จังหวะโดน 3 ครั้ง
- จังหวะในโค้ด:
  - ① wind-up: storm clouds roll in; the camera moves in as sea water swirls around the anchor
  - ② cast: hurl it high — the camera tilts up after it
  - ③ travel: it falls like a meteor — speed lines close in on the target
  - ④ impact: an impact frame — a heavy thud, a geyser of sea water, ripple + vortex: Anchored
  - ⑤ fade: the anchor reels back
- ข้อความเด้งในท่า: ANCHORED

## Ultimate — Kraken Awakens

- ป้ายในหน้า: ULTIMATE · Kraken Awakens
- ยาว 8.9 วินาที · จังหวะโดน 11 ครั้ง
- จังหวะในโค้ด:
  - ① wind-up: (1) navy stripe with waves and chains
  - ② cast: (2) stormy sea, lightning
  - ③ travel: (3) eight giant tentacles burst out of the sea and lash, 8 hits
  - ④ impact: (4) a giant anchor falls on the Anchored target → freeze, (5) huge water explosion
  - ⑤ fade: (6) the counter refills, (7) FREE FOLLOW-UP x2 TURNS aura
- ข้อความเด้งในท่า: FREE FOLLOW-UP

## Talent — Eight Tentacles + Signal

- ป้ายในหน้า: TALENT · Eight Tentacles + Signal
- ยาว 2.98 วินาที · จังหวะโดน 1 ครั้ง
- จังหวะในโค้ด:
  - ① wind-up: a lightning-note Signal flies in
  - ② cast: grab the full anchor instead of a tentacle
  - ③ travel: full, heavier swing
  - ④ impact: bigger + heavier; two tentacle icons come back
  - ⑤ fade
- ข้อความเด้งในท่า: SIGNAL FOLLOW-UP
