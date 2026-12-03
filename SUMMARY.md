# พระนางจามเทวี v4 — ภาพเคลื่อนไหวทุกช็อต (Google Flow · Veo 3.1 Lite)

> "เด็กที่นกคาบไป กลับมาเป็นราชินี" · ทำหนังสั้นตำนาน AI ตอนที่ 3 · สรุปวันที่ 2 ธ.ค. 2569

## ภาพรวม

| | |
|---|---|
| ไฟล์ | `Chamadevi_v4.mp4` 1080×1920 · 30 fps · 4,051 เฟรม (2:15) · แบบไม่มีซับ `Chamadevi_v4_nosub.mp4` (3 ธ.ค.) · ตัวอย่าง `*_preview.mp4` 540×960 |
| ภาพ | 35 ช็อต: 34 ช็อตเป็นคลิป image-to-video จาก Veo 3.1 Lite, ช็อต 23 เป็นภาพนิ่ง + ซูมช้า |
| ต้นภาพ | ภาพ Nano Banana 2.1 ชุด v3 (`s01–s35.jpg`) ใช้เป็นเฟรมเริ่มของแต่ละคลิป |
| เสียง | เสียงพากย์ + เพลง + เสียงประกอบเดิมของต้นฉบับ ไม่ได้แก้ · ทิ้งเสียงที่ Veo สร้างทั้งหมด |
| ซับ/ป้าย/ชื่อเรื่อง | เหมือน v3 ทุกจุด (Kanit Medium 44 · การ์ดครีมแถบแดง · ชื่อเรื่องน้ำตาลเข้ม) · dissolve 8 เฟรมตามต้นฉบับ |
| กติกา | ไม่เห็นหน้าพระนางจามเทวีในทุกช็อต (3, 16, 17, 18, 19, 21, 24 ตรวจทีละเฟรมแล้ว) |

## ขั้นตอน

1. **ตั้งค่า Flow** (flow.google.com): โหมดวิดีโอ → เฟรม · 9:16 · Veo 3.1 Lite · x1 · 720p · 8 วิ = 10 เครดิต/คลิป
2. **อัปโหลดภาพ** ทีละ 9 ไฟล์ (ย่อเป็น 1080 กว้าง JPEG q88 ให้รวมไม่เกิน 3.8 MB ต่อครั้ง)
3. **ส่งสร้างทีละช็อต**: ช่อง "เริ่ม" → ค้นชื่อ `sNN` → เพิ่มไปยังพรอมต์ → ใส่พรอมต์การเคลื่อนไหว → ส่ง (สั่งต่อกันได้เลย Flow ทำพร้อมกันหลายคลิป เสร็จทั้งหมดใน ~10 นาที)
4. **พรอมต์การเคลื่อนไหว** เขียนให้ตรงกับประโยคพากย์ของช็อตนั้น + ท้ายพรอมต์ทุกช็อต: *Paper-collage animation, keep the illustrated style, no new objects, no text.* · ช็อตที่มีพระนางเติม: *The young woman's face is never shown; she always stays turned away from camera.*
5. **ดาวน์โหลด**: Chrome ต้องอนุญาต "ดาวน์โหลดอัตโนมัติ" ให้ flow.google.com (`chrome://settings/content/siteDetails?site=https%3A%2F%2Fflow.google.com`) แล้วรีโหลดแท็บ ไม่งั้นโหลดได้แค่ไฟล์แรก · อย่าใช้ Download All ของส่วนขยาย AUTOFLOW ที่คุณภาพ Max เพราะจะสั่งเพิ่มความละเอียดวิดีโอ
6. **จับคู่คลิปกับช็อต** อัตโนมัติด้วยการเทียบเฟรมแรกของคลิปกับภาพต้นฉบับ (ชื่อไฟล์ที่ Flow ตั้งให้ไม่มีเลขช็อต)
7. **ตรวจคลิป** ด้วย contact sheet 4 เฟรมต่อช็อต (ช่วงที่ใช้จริง) หาตัวหนังสือแปลก ควัน ขอบกรอบ และหน้าพระนาง
8. **จับคู่ + ตรวจ** ด้วย `scripts/match_clips.py` และ `scripts/qa_sheet.py` (รายละเอียดใน `docs/FLOW_WORKFLOW.md`)
9. **เรนเดอร์** `scripts/render_video.py`: ครอปขอบเรียบ (ดูจากเฟรมแรก) → cover-fit 1080×1920 → 30 fps → ใส่การ์ด ซับ ชื่อเรื่อง → dissolve · แบ่ง 2 ชิ้นเรนเดอร์พร้อมกัน (~3 นาที) แล้วรวมกับเสียงต้นฉบับ · แบบไม่มีซับใช้ `NO_SUBS=1`

## จุดที่แก้

| ช็อต | ปัญหาในคลิป | วิธีแก้ |
|---|---|---|
| 4 | ตัวอักษรลอยๆ โผล่มุมขวาบนช่วงท้าย | `clip_speed: 0.5` ใช้แค่ครึ่งแรก |
| 7 | ควันดำขึ้นมุมขวาบน | `clip_speed: 0.5` |
| 18 | ขอบคล้ายปากถ้ำขึ้นรอบภาพ | `clip_speed: 0.5` |
| 23 | ตัวหนังสือคล้ายภาษาเกาหลีที่ขอบบน | `clip: false` ใช้ภาพนิ่ง + ซูมช้า |
| 34 | กรอบสีเทาขึ้นช่วงท้าย | `clip_speed: 0.5` |
| 9, 20, 22, 27, 32 | ภาพต้นฉบับมีขอบกระดาษ | ครอปอัตโนมัติจากเฟรมแรก (22 ใช้ `crop_rows`) |

## ค่าใช้จ่าย

ไม่ได้จ่ายเงินเพิ่ม ใช้โควตาในแพ็กเกจรายเดือนทั้งหมด ตัวเลขด้านล่างคือมูลค่าเทียบ (เรต ~33 บาท/ดอลลาร์)

| รายการ | ใช้ไป | เทียบเป็นเงิน |
|---|---|---|
| ภาพ Nano Banana 2.1 (AI Studio Playground) | 38 ภาพ | ฟรีใน Playground · ราคา API ~45–85 บาท |
| คลิป Veo 3.1 Lite (Flow) | 35 คลิป × 10 = 350 เครดิต (เครดิต Flow รายวัน 50 + เครดิต AI 300) | ราคา API ~$14 ≈ 460 บาท |
| เสียงพากย์ ElevenLabs eleven_v4 (110 วิ) | 1,846 เครดิต | |
| เพลง ElevenLabs eleven_music (170 วิ) | 900 เครดิต | |
| Scribe เช็กเสียงร้องในเพลง (ไม่จำเป็น ครั้งหน้าข้าม) | 935 เครดิต | |
| รวม ElevenLabs | 3,681 เครดิต | ~$0.6–0.7 ≈ 20–25 บาท |
| **รวมทั้งเรื่อง** | | **~530–570 บาท (~4 บาท/วินาที)** |

เครดิตคงเหลือหลังจบงาน: เครดิต AI ของ Google 853 · เครดิต Flow รายวันรีเซ็ตทุกวัน

## ไฟล์

- `Chamadevi_v4.mp4`, `Chamadevi_v4_nosub.mp4` และตัวอย่าง 540p — ใน Downloads (ไม่เก็บใน git เพราะเกินขนาดที่ GitHub รับ)
- คลิปดิบจาก Flow 32 ไฟล์: `Downloads/flow_clips_raw/` · ตัวอย่าง 3 ช็อตแรก: `flow_s02/17/26.mp4`
- โปรเจกต์ Flow: https://flow.google.com/project/c8687e4d-baee-4c81-adee-76e552ef4676
- ยังค้าง: ใส่เสียงต้นฉบับคุณภาพเต็ม (AAC 192k จาก `Chamadevi_final.mp4`) แทนเสียงจาก preview (AAC 128k) เมื่อเสียบไดรฟ์ BNK 1 TB · ซับช็อต 29–30 เป็นเลขไทยแต่เสียงอ่านเป็นคำ

## รายช็อต

| # | เริ่ม | วิ | ซับ | พรอมต์การเคลื่อนไหว | หมายเหตุ |
|---|---|---|---|---|---|
| 1 | 0:00.00 | 3.10 | เด็กหญิงอายุเพียงสามเดือน... | The swaddled baby sleeps peacefully, the cloth rising softly with her breath; the mother's hand gently strokes the cloth; a single blue-and-ochre feather drifts in through the doorway and floats down. Slow push-in. |  |
| 2 | 0:03.10 | 2.64 | ถูกนกยักษ์คาบหายไปจากบ้าน | The giant cut-paper bird flaps its ochre wings slowly and rises up and away into the pale sky, the swaddled bundle swaying in its talons; clouds drift, the village below stays still. Gentle upward camera tilt. |  |
| 3 | 0:05.74 | 3.58 | สิบกว่าปีต่อมา เธอกลับมาเป็นราชินี | The white elephant walks slowly toward the city gate, the golden howdah swaying, the tiered parasol trembling; kneeling villagers lift flower offerings. The queen stays tiny and seen only from behind. Slow forward tracking. | ไม่เห็นหน้าพระนาง |
| 4 | 0:09.32 | 3.45 | ชื่อของเธอคือ พระนางจามเทวี | Candle flames flicker on the offering tray, marigold petals stir in a light breeze, warm light shimmers across the golden chedi. Slow upward tilt. | เล่นช้า ×0.5 ใช้แค่ช่วงต้นคลิป |
| 5 | 0:12.77 | 3.26 | แต่เรื่องนี้ ต้องเริ่มที่ฤๅษีสองตน | Mist drifts slowly between the layered mountains, the stream flows, a deer lowers its head to graze; the two hermits stay still in meditation, beards stirring in the breeze. Slow push-in. |  |
| 6 | 0:16.03 | 5.58 | ตำนานเล่าว่า ฤๅษีวาสุเทพกับฤๅษีสหาย | The hermit sweeps his staff along the planned line, villagers carry bricks and dig the moat, the red cords flutter. Slow sideways pan. |  |
| 7 | 0:21.61 | 3.00 | เมืองนั้นชื่อว่า หริภุญชัย | Slow aerial drift over the walled city, cloud shadows glide across the rice fields, the moat water ripples, a few birds fly across. | เล่นช้า ×0.5 ใช้แค่ช่วงต้นคลิป |
| 8 | 0:24.61 | 3.45 | เมืองสร้างเสร็จแล้ว | Banners stir slightly, a few leaves drift across the empty stone courtyard, sunlight shifts softly. Nobody appears. Slow push-in. |  |
| 9 | 0:28.06 | 2.11 | ไม่มีใครเป็นเจ้าเมือง | Dust motes float in the single shaft of light that flickers softly over the empty throne. Nobody appears. Very slow push-in. |  |
| 10 | 0:30.17 | 3.72 | ฤๅษีจึงส่งคนล่องลงใต้ ไปยังเมืองละโว้ | The oarsmen row in steady rhythm, the envoy boat glides downstream, the red pennant flutters, mist drifts over the hills. Slow tracking. |  |
| 11 | 0:33.89 | 3.06 | เพื่อขอเชื้อพระวงศ์ มาครองเมืองนี้ | The kneeling envoys bow lower and slowly raise the gold tray with the letter; the distant king stays still, the white parasol sways gently. Slow push-in. |  |
| 12 | 0:36.95 | 3.68 | แล้วเด็กหญิงที่ถูกนกคาบไป... | The dark bird silhouette circles slowly far away above the mountains while the large feather drifts down, swaying side to side; mist moves. Static camera. |  |
| 13 | 0:40.63 | 5.24 | คำบอกเล่าพื้นบ้านเล่าว่า เธอเป็นลูกสาว | The couple gently rocks their baby on the veranda, chickens peck in the yard, villagers walk past, lotus leaves sway, smoke curls from the roof. Slow push-in. |  |
| 14 | 0:45.87 | 4.16 | อายุได้เพียงสามเดือน | The giant bird swoops down toward the stilt house with powerful wing beats, loose feathers scatter, the parents reach up in alarm. Slight camera shake. |  |
| 15 | 0:50.03 | 2.33 | แล้วนำไปวางไว้กับฤๅษี | The giant bird gently lowers the swaddled baby onto the flat rock and folds its wings; the hermit reaches out with kind surprise; the stream flows. |  |
| 16 | 0:52.36 | 3.69 | ฤๅษีเลี้ยงดูเธอ และตั้งชื่อว่า "วี" | The little girl, back to camera, holds out her hand and the fawn nibbles from it; the hermit nods while teaching; butterflies flutter, the stream flows. | ไม่เห็นหน้าพระนาง |
| 17 | 0:56.05 | 4.78 | พออายุสิบสามปี | The old hermit gently pushes the bamboo raft; it glides away from the bank across the calm river, ripples spreading, lotus leaves bobbing, morning mist drifting. The girl stays seated, seen from behind. Slow push-in. | ไม่เห็นหน้าพระนาง |
| 18 | 1:00.83 | 4.05 | แพลอยอยู่หลายเดือน... | The tiny raft drifts slowly across the dark river, moonlight shimmering on the water, stars twinkling, distant city lamps flickering. The girl stays seen from behind. Slow push-in. | เล่นช้า ×0.5 ใช้แค่ช่วงต้นคลิป · ไม่เห็นหน้าพระนาง |
| 19 | 1:04.88 | 3.05 | ที่นั่น เธอได้ชื่อใหม่ว่า จามเทวี | The girl steps from the raft onto the pier, seen from behind; the noble lady raises the flower garland, townspeople bow, small boats bob on the water. | ไม่เห็นหน้าพระนาง |
| 20 | 1:07.93 | 4.17 | ยุคนี้ ลำพูนไปลพบุรี | The night tour bus drives along the highway, road markings flowing past, palms passing, stars twinkling. Camera tracks alongside the bus. |  |
| 21 | 1:12.10 | 4.76 | แต่เด็กสิบสามขวบคนนั้น | Seen from directly above, the tiny raft drifts slowly; rain streaks fall, ripples spread, leaves float and fish swim by. Very slow zoom out. | ไม่เห็นหน้าพระนาง |
| 22 | 1:16.86 | 2.82 | แต่ตำนานอีกฉบับ... เล่าไม่เหมือนกัน | The monk's hands slowly untie the red cord and fold back the cloth from the palm-leaf bundle; the candle flame flickers. Slow push-in. |  |
| 23 | 1:19.68 | 5.91 | คัมภีร์จามเทวีวงศ์บอกว่า | Candlelight shimmers on the open palm-leaf manuscript, the leaves lift slightly, the faded palace behind glows softly like a memory. Slow push-in. | ภาพนิ่ง + ซูมช้า (คลิปมีตัวหนังสือแปลก) |
| 24 | 1:25.59 | 2.79 | ไม่มีนก ไม่มีแพ ไม่มีบ้านหนองดู่ | The princess walks slowly away along the lotus-pond path, seen from behind; maids follow carrying the tiered parasol; frangipani petals fall, lotus leaves sway. | ไม่เห็นหน้าพระนาง |
| 25 | 1:28.38 | 2.94 | แต่ทั้งสองฉบับ มาบรรจบกันตรงนี้ | Both rivers flow and merge into one wide river that streams north toward the walled city; the feather drifts above the village. Slow upward tilt. |  |
| 26 | 1:31.32 | 4.14 | พระนางเสด็จขึ้นเหนือมาครองหริภุญชัย | The golden naga barge and the line of boats paddle steadily upriver, oars moving in rhythm, banners fluttering, water flowing past; the pavilion curtains stay closed. Slow pan following the procession north. |  |
| 27 | 1:35.46 | 3.87 | เจ็ดวันหลังขึ้นครองเมือง | Golden rays pulse gently from the glowing palace hall into the starry sky, candles flicker, the kneeling attendants bow joyfully beside the two cradles. Slow push-in. |  |
| 28 | 1:39.33 | 5.62 | ผู้พี่ครองหริภุญชัย ผู้น้องไปสร้างเขลางค์นคร | The tiny royal elephant procession moves along the red dotted route between the two cities, cloud shadows drift over the map landscape. Slow upward pan. |  |
| 29 | 1:44.95 | 4.74 | ตำนานบอกว่า เมืองนี้สร้างราวปี | The market bustles: people trade cloth and fruit, monks walk in a line, elephants sway at the gate, flags flutter in the golden light. |  |
| 30 | 1:49.69 | 5.43 | แต่นักวิชาการมองว่าเร็วเกินไป | The archaeologists brush and measure the old bricks, small puffs of dust rise, the map on the table flutters at the corner. |  |
| 31 | 1:55.12 | 4.02 | ทุกวันนี้ คนลำพูน ยกย่องพระนางเป็น "แม่เมือง" | Local people bow and place marigold garlands, incense smoke curls upward, candles flicker; the monument stays still and hidden behind the parasol and flowers. |  |
| 32 | 1:59.14 | 5.40 | และที่บ้านหนองดู่ ป่าซาง ยังเล่ากันว่า | The grandmother gestures as she tells the story, the children listen, one child points up as a large bird glides across the orange evening sky; lanterns glow. |  |
| 33 | 2:04.54 | 4.18 | ลูกชาวบ้านที่ถูกนกคาบไป... | On the left the giant bird flies across with the cream bundle; on the right the lotus pond ripples and the golden parasol sways; the torn-paper divide stays fixed. |  |
| 34 | 2:08.72 | 1.82 | คุณเชื่อฉบับไหน? | The single candle flame flickers, the feather's barbs stir slightly, warm shadows breathe across the manuscript. Very slow push-in. | เล่นช้า ×0.5 ใช้แค่ช่วงต้นคลิป |
| 35 | 2:10.54 | 4.50 |  | The dusk sky shifts slowly from orange to blue, the small trees along the path sway gently, a few birds fly far away; the path stays calm. Static camera. |  |
