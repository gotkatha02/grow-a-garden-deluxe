# ฟีนิกซ์ · Phoenix Astronomer — ชุดท่าจากโค้ดเอฟเฟกต์ (ไม่ใช่ต้นฉบับ)

> ⚠️ **ไฟล์นี้ไม่ใช่ prompt ต้นฉบับของเจ้าของ** ต้นฉบับของฮีโร่ตัวนี้พิมพ์ไว้ในแชทเอฟเฟกต์ และไม่ได้ถูกเก็บเป็นไฟล์ในแชทนั้น จึงคัดลอกคำต่อคำไม่ได้ ข้อมูลข้างล่างอ่านจากโค้ดของหน้าเอฟเฟกต์ที่เจ้าของรับไปแล้ว: ชื่อท่าตรงตามที่ใช้ในหน้าเอฟเฟกต์ ส่วนคำอธิบายแต่ละจังหวะเป็นคำของแชทเอฟเฟกต์ (สรุปจากต้นฉบับตอนสร้าง) ใช้อ้างอิงได้ แต่ห้ามถือว่าเป็นคิทต้นฉบับ

- id: `phoenix`
- ธาตุ (จากโค้ด): ไฟ
- สาย (เดาจากกลไกในโค้ด): สายมงกุฎ

## หัวไฟล์โค้ด

```text
PHOENIX ASTRONOMER · Fire · Healer
   moves: skillBasic / skillSkill / skillUlt / skillRevive (talent)
```

## Basic — Falling Star

- ป้ายในหน้า: BASIC ATK · Falling Star
- ยาว 2.12 วินาที · จังหวะโดน 1 ครั้ง
- จังหวะในโค้ด:
  - ① wind-up: rings spin fast
  - ② cast: star forms in the sphere
  - ③ travel
  - ④ impact
  - ⑤ fade

## Skill — Star Path

- ป้ายในหน้า: SKILL · Star Path
- ยาว 3.38 วินาที · จังหวะโดน 0 ครั้ง
- จังหวะในโค้ด:
  - ① wind-up: dusk falls over the observatory; the camera moves in as starlight gathers on the staff
  - ② cast: she sketches a constellation in the air — every star flares as the line reaches it; the camera follows the line
  - ③ travel: a pillar of starlight falls on the target; feathers drift down inside it
  - ④ impact: a soft impact frame; the big heal, and smaller heals for the others
  - ⑤ fade

## Ultimate — Phoenix Dawn

- ป้ายในหน้า: ULTIMATE · Phoenix Dawn
- ยาว 9.85 วินาที · จังหวะโดน 0 ครั้ง
- จังหวะในโค้ด:
  - ① wind-up: (1) gold-feather cut-in
  - ② cast: (2) deep night — a close-up on her; the armillary expands to surround the field as the camera pulls back
  - (3) the phoenix constellation is drawn star by star — every few stars flare
  - ③ travel: (4) the constellation ignites — a giant fire phoenix bursts out and sweeps across the team
  - ④ impact: (5) the dawn breaks — a sunrise flare, light pillars and big heals
  - (6) two crown gems in sequence, (7) EXTRA TURN at 5
  - ⑤ fade
- ข้อความเด้งในท่า: EXTRA TURN

## Talent — Phoenix Constellation

- ป้ายในหน้า: TALENT · Phoenix Constellation
- ยาว 5.02 วินาที · จังหวะโดน 0 ครั้ง
- จังหวะในโค้ด:
  - ① wind-up: the Crown wearer collapses, the world slows
  - ② cast: the 5 stars light up as a phoenix constellation
  - ③ travel: fire pillar rises from the floor
  - ④ impact: ash turns into feathers, the ally rises
  - ⑤ fade
- ข้อความเด้งในท่า: REVIVE
