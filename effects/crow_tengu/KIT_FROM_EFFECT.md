# เทนงุอีกา · Crow Tengu Samurai — ชุดท่าจากโค้ดเอฟเฟกต์ (ไม่ใช่ต้นฉบับ)

> ⚠️ **ไฟล์นี้ไม่ใช่ prompt ต้นฉบับของเจ้าของ** ต้นฉบับของฮีโร่ตัวนี้พิมพ์ไว้ในแชทเอฟเฟกต์ และไม่ได้ถูกเก็บเป็นไฟล์ในแชทนั้น จึงคัดลอกคำต่อคำไม่ได้ ข้อมูลข้างล่างอ่านจากโค้ดของหน้าเอฟเฟกต์ที่เจ้าของรับไปแล้ว: ชื่อท่าตรงตามที่ใช้ในหน้าเอฟเฟกต์ ส่วนคำอธิบายแต่ละจังหวะเป็นคำของแชทเอฟเฟกต์ (สรุปจากต้นฉบับตอนสร้าง) ใช้อ้างอิงได้ แต่ห้ามถือว่าเป็นคิทต้นฉบับ

- id: `crow_tengu`
- ธาตุ (จากโค้ด): ลม
- สาย (เดาจากกลไกในโค้ด): สายทุบเกราะ

## หัวไฟล์โค้ด

```text
CROW TENGU SAMURAI · Wind · Tank — Guard-breaking counters, black feathers, wind streaks; Guard shards become blue shield light
   moves: skillBasic / skillSkill / skillUlt / skillGuardian (talent)
```

## Basic — Feather Slash

- ป้ายในหน้า: BASIC ATK · Feather Slash
- ยาว 1.97 วินาที · จังหวะโดน 1 ครั้ง
- จังหวะในโค้ด:
  - ① wind-up: a low stance; wind gathers around the blade
  - ② cast: he kicks off in a gust
  - ③ travel: the dash
  - ④ impact: dark crescent, wind streak, feathers; Guard drops
  - ⑤ fade: back to the line; feathers drift down

## Skill — Crow Wing Guard

- ป้ายในหน้า: SKILL · Crow Wing Guard
- ยาว 3.77 วินาที · จังหวะโดน 0 ครั้ง
- จังหวะในโค้ด:
  - ① wind-up: the camera closes in; night presses down; black feathers spiral into him
  - ② cast: the giant wings BURST open — a storm of feathers, a gale ring, and a war cry that draws every enemy
  - ③ travel: blue feather-lights stream from the wings to every ally; the camera follows them
  - ④ impact: domes of blue light slam down over the allies
  - ⑤ fade: the wings fold; taunt stays
- ข้อความเด้งในท่า: TAUNT

## Ultimate — Tengu Storm

- ป้ายในหน้า: ULTIMATE · Tengu Storm
- ยาว 9.4 วินาที · จังหวะโดน 21 ครั้ง
- จังหวะในโค้ด:
  - ① wind-up: cut-in
  - ② cast: night falls on the peak — a close-up under the moon as the giant fan gathers out of feathers
  - ③ travel: the swing — an impact frame, then a towering tornado of black feathers rips into the enemy line
  - ④ impact: the storm grinds them in the air; guards crack; then it slams them down and every Guard shatters
  - ⑤ fade: the fan dissolves into feathers; the night lifts

## Talent — Mountain Guardian

- ป้ายในหน้า: TALENT · Mountain Guardian
- ยาว 6.8 วินาที · จังหวะโดน 1 ครั้ง
- จังหวะในโค้ด:
  - ① wind-up: a cracked Guard is about to give
  - ② cast: a counter-cut breaks it → the talent sends a feather to the lowest-HP ally (shield refresh) and the shards turn into shield light
  - ③/④ HP drops below 30% under a heavy blow → the wings wrap him in a cocoon that nullifies the next hit
  - ⑤ fade
- ข้อความเด้งในท่า: 0
