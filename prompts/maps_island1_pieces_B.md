# ฉากแบบเจนแยกชิ้น มุมกล้อง B (2026-12-19)

เจ้าของถาม 2026-12-19: ขอเจนฉากแยกเป็นชิ้นๆ แล้วให้ Claude ประกอบเอง (แทนการตัดจากภาพเดียว)
ทุกชิ้นใช้แสงเดียวกัน (แดดเย็นส่องจากด้านหลังกลางฉาก ขอบที่หันเข้ากลางมีแสงขอบ) และกล้องต่ำระดับสายตาแมลงเหมือนกัน
ได้รูปแล้วส่งในแชทเกม Claude ตัดพื้นหลัง ปรับสี/ขนาดให้เข้ากัน แล้ววางที่ assets/maps/<map>/<ชิ้น>.webp
ชิ้นสีเขียวเยอะใช้พื้นชมพูม่วง #FF00FF ชิ้นอื่นใช้พื้นเขียว #00FF00

ตัวอย่างแรก: 1-2 ลานป่า

| ชิ้น | ไฟล์ | ขยับยังไง |
|---|---|---|
| ฉากหลัง + พื้น (ภาพเต็ม) | back | นิ่ง ลำแสง ละอองลอย (โค้ด) |
| ต้นไม้ยักษ์ฝั่งซ้าย (ป่าปกติ) | side_l | โยกลม ใบเฟิร์นแกว่ง |
| ต้นไม้ยักษ์ฝั่งขวา (ราม่วงเริ่มลาม) | side_r | โยกลม ราเรืองแสงกะพริบ |
| เถาห้อยมีหยดน้ำ | hang | แกว่งจากจุดแขวน |
| ใบหญ้าหน้าสุดมุมล่าง | front | ไหวเร็ว วางทับตัวละคร ฝั่งขวาใช้ภาพกลับด้าน |

## 1. back · ฉากหลังและพื้น (ภาพเต็ม ไม่ต้องตัด)
```
Wide 16:9 game battle background, 1920x1080, no characters, no text, no UI. Painterly anime gacha game stage art that looks like a soft 3D render (gentle global illumination, matte colours, medium detail), seen from a very LOW camera at the eye level of a tiny insect standing on a forest floor. Show only the FAR part of the scene and the ground: in the center distance a tunnel of giant blurred tree trunks leading into soft golden light, warm late-afternoon sun shining from behind the center, light shafts and floating pollen, a faint violet haze only on the right side of the distance. Horizon line at about 62% from the top. The ground is a shallow flat band in the bottom 35%: soft mossy dirt with a few small round pebbles, completely open and empty, no plants or objects on it. Keep both left and right edges simple and soft (far blurred trunks only), because big scenery pieces will be placed over them later.
```

## 2. side_l · ต้นไม้ยักษ์ฝั่งซ้าย ป่าปกติ (พื้นชมพูม่วง)
```
Game background prop, tall portrait image 1:2 (900x1800), no characters, no text. Painterly anime gacha game stage art that looks like a soft 3D render (gentle global illumination, matte colours, medium detail), seen from a very LOW camera at the eye level of a tiny insect. One huge ancient tree trunk filling the full height, with thick roots spreading at its foot, giant mushrooms and big fern fronds at the base, and one large fern leaf arching from the top toward the right as if hanging over a stage. Healthy forest greens and warm browns. Warm late-afternoon sunlight from behind and to the right, bright rim light on the right-facing edges. The roots end flat at the bottom edge of the image. Isolated on a solid flat pure magenta background #FF00FF, no shadow on the background, no ground, clean edges.
```

## 3. side_r · ต้นไม้ยักษ์ฝั่งขวา ราม่วงเริ่มลาม (พื้นเขียว)
```
Game background prop, tall portrait image 1:2 (900x1800), no characters, no text. Painterly anime gacha game stage art that looks like a soft 3D render (gentle global illumination, matte colours, medium detail), seen from a very LOW camera at the eye level of a tiny insect. One huge ancient tree trunk filling the full height, with thick roots spreading at its foot, giant mushrooms and big fern fronds at the base, and one large leaf arching from the top toward the left as if hanging over a stage. A faint glowing purple mold is just beginning to creep over the roots and mushrooms, small violet glowing spots and thin threads, the rest still forest green and brown. Warm late-afternoon sunlight from behind and to the left, bright rim light on the left-facing edges. The roots end flat at the bottom edge of the image. Isolated on a solid flat pure green background #00FF00, no shadow on the background, no ground, clean edges.
```

## 4. hang · เถาห้อย (พื้นชมพูม่วง)
```
Game background prop, tall narrow image 1:4 (400x1600), no characters, no text. Painterly anime gacha game stage art that looks like a soft 3D render (gentle global illumination, matte colours, medium detail). One thin green forest vine hanging straight down from the top edge, with a few small leaves and one big shining dew drop at the bottom end, lit by warm late-afternoon sunlight from behind. Isolated on a solid flat pure magenta background #FF00FF, no shadow, clean edges.
```

## 5. front · ใบหญ้าหน้าสุด มุมซ้ายล่าง (พื้นชมพูม่วง)
```
Game foreground layer, 4:3 image (1600x1200), no characters, no text. Painterly anime gacha game stage art that looks like a soft 3D render, very close to a LOW insect-eye camera. A small cluster of tall grass blades and two clover leaves growing from the bottom-left corner and leaning toward the center, slightly out of focus because they are very close to the camera, warm back light glowing through the blades. Everything grows from the bottom edge, the upper right of the image is empty. Isolated on a solid flat pure magenta background #FF00FF, no shadow, clean edges.
```
