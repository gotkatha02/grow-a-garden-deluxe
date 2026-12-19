# พรอมต์ฉากแบบเลเยอร์ เกาะ 1 (2026-12-19)

เจ้าของสั่ง: ไม่เอาฉากเป็นภาพแบนภาพเดียว ให้แยกเป็นเลเยอร์แล้วขยับได้
เกมประกอบเลเยอร์เองใน index.html (STAGES) · ฉากสมมาตร: ชิ้นด้านข้างกับชิ้นหน้าสุดเจนแค่ฝั่งซ้าย เกมกลับด้านไปวางฝั่งขวาเอง
ทุกชิ้นใช้มุมกล้องเดียวกัน: มองตรงเข้ากลาง จุดลับตาอยู่กลางภาพ เส้นขอบฟ้าราว 40% จากบน
ได้รูปแล้วส่งในแชทเกม แชทเกมจะตัดพื้นแล้ววางที่ assets/maps/garden/<ชื่อ>.webp · ยังไม่มีรูป เกมใช้ลานป่าเดิมไปก่อน

| ชิ้น | ไฟล์ | ขยับยังไง | ความลึก |
|---|---|---|---|
| ท้องฟ้าและสวนไกล | back | นิ่ง แสงลำแสงขยับ (โค้ด) | ไกลสุด ขยับน้อยสุดตอนกล้องเคลื่อน |
| เมฆ | clouds | ลอยเลื่อนช้าๆ วนไม่จบ | ไกล |
| พื้นลาน | floor | นิ่ง | กลาง |
| ชิ้นข้าง (แปลงผัก รั้ว กะหล่ำยักษ์) | side | ลมพัดปลายโยก | ใกล้ ซ้าย + กลับด้านขวา |
| โคมไฟห้อย | lantern | แกว่งจากจุดแขวน | ใกล้ ซ้าย + กลับด้านขวา |
| ใบไม้หน้าสุด | front | ลมพัดโยก วางทับตัวละคร | ใกล้สุด ซ้าย + กลับด้านขวา |
| ละอองเกสร แสงลำ | (โค้ด) | ลอย กะพริบ | - |

## 1. back · ท้องฟ้าและสวนไกล (ภาพเต็ม ไม่ต้องตัดพื้น)
```
Wide 16:9 game background layer, 1920x1080, no characters, no text. Painterly anime gacha game art that looks like a soft 3D render (gentle global illumination, clean shapes, matte colours, medium detail), cozy fantasy garden seen from the size of a small insect, warm golden late-afternoon light coming from the far center. Symmetric one-point perspective, vanishing point at the exact center, horizon line at 40% from the top. Show only the FAR part of the garden: a warm sunset sky with soft clouds, a small glass greenhouse glowing warmly at the far end in the center, a wooden arch gate and one big tree behind it, distant hedges and flower bushes mirrored on the left and right. Below the horizon a plain soft-focus continuation of mossy stone ground to the bottom edge, with no objects on it. Gentle atmospheric haze in the distance.
```

## 2. clouds · เมฆ (พื้นเขียว)
```
Game background layer, wide 3:1 image (1800x600), several soft fluffy cartoon clouds in warm cream and pale peach tones lit by golden sunset light, spread evenly from left to right so the strip can repeat, painterly anime style, no sky colour behind them. Solid pure green background #00FF00, flat, no gradient, no shadow, no text.
```

## 3. floor · พื้นลาน (พื้นชมพูม่วง เพราะพื้นมีมอส)
```
Wide 16:9 game background layer, 1920x1080, no characters, no text. Painterly anime gacha game art that looks like a soft 3D render (gentle global illumination, clean shapes, matte colours, medium detail), cozy fantasy garden seen from the size of a small insect, warm golden late-afternoon light coming from the far center. Symmetric one-point perspective, vanishing point at the exact center, horizon line at 40% from the top. Show ONLY the ground of a wide open garden courtyard below the horizon: large worn round stepping stones and flat stone tiles with moss in the gaps, a faint path running straight to the center, scattered tiny petals and pebbles, soft warm light and long soft shadows, getting slightly blurred toward the horizon. The middle and lower half must stay open and flat for characters to stand on. Everything above the horizon line is solid pure magenta #FF00FF, flat, no gradient.
```

## 4. side · ชิ้นข้างซ้าย (พื้นชมพูม่วง)
```
Game background prop layer, tall portrait image 1:2 (900x1800), no characters, no text. Painterly anime gacha game art that looks like a soft 3D render (gentle global illumination, clean shapes, matte colours, medium detail), cozy fantasy garden seen from the size of a small insect, warm golden late-afternoon light coming from the far center. One big cluster of garden scenery that frames the LEFT edge of a stage, seen in one-point perspective from slightly left of center so its inner side faces right toward the center: a raised wooden vegetable bed with a giant cabbage, huge strawberry plants and a tall sunflower, a short wooden picket fence, a wooden post with a hanging hook, oversized leaves, all standing on a flat ground line at the bottom edge of the image. The cluster fills the full height. Solid pure magenta background #FF00FF, flat, no gradient, no shadow on the background, no ground beyond the base.
```

## 5. lantern · โคมไฟห้อย (พื้นเขียว)
```
Game background prop layer, tall narrow image 1:4 (400x1600), no text. Painterly anime gacha game art that looks like a soft 3D render (gentle global illumination, clean shapes, matte colours, medium detail), cozy fantasy garden seen from the size of a small insect, warm golden late-afternoon light coming from the far center. A single string of small warm paper lanterns and fairy lights hanging straight down from the top edge of the image on a thin twine, with two or three leaves wrapped around the twine, glowing warm yellow-orange, the top of the twine touches the top edge of the image. Solid pure green background #00FF00, flat, no gradient, no shadow.
```

## 6. front · ใบไม้หน้าสุดมุมซ้ายล่าง (พื้นชมพูม่วง)
```
Game foreground layer, 4:3 image (1600x1200), no characters, no text. Painterly anime gacha game art that looks like a soft 3D render (gentle global illumination, clean shapes, matte colours, medium detail), cozy fantasy garden seen from the size of a small insect, warm golden late-afternoon light coming from the far center. A close-up cluster of giant garden leaves, clover and a few soft-focus flowers growing up from the bottom-left corner, very close to the camera and slightly blurred like depth of field, darker and more saturated than the background, the cluster stays in the lower-left part of the image and leaves the upper-right part empty. Solid pure magenta background #FF00FF, flat, no gradient, no shadow.
```
