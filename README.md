# Ai animation with GoogleFlow

ไลน์ผลิตแอนิเมชันตำนาน AI: ภาพนิ่ง Nano Banana → Google Flow (Veo 3.1 Lite) image-to-video → ซับ ป้าย และเสียงพากย์/เพลงต้นฉบับ

## ตัวอย่าง: พระนางจามเทวี v4

คลิปแนวตั้ง 2:15 ทั้ง 35 ช็อตขยับด้วย **Google Flow · Veo 3.1 Lite** (image-to-video) จากภาพ Nano Banana ชุดเดิม
ใช้เสียงพากย์ + เพลงต้นฉบับ (ElevenLabs) และซับ/ป้ายเดิมทุกจุด · ไม่เห็นหน้าพระนางจามเทวีในทุกช็อต

- สรุปงาน ค่าใช้จ่าย จุดที่แก้ และรายช็อต: [`SUMMARY.md`](SUMMARY.md)
- วิธีสร้างคลิปใน Google Flow ทีละหลายช็อต ดาวน์โหลด จับคู่ และตรวจคลิป: [`docs/FLOW_WORKFLOW.md`](docs/FLOW_WORKFLOW.md)

## ผลงาน

| ไฟล์ | รายละเอียด |
|---|---|
| `Chamadevi_v4.mp4` | 1080×1920 · 2:15 · มีซับ ป้าย ชื่อเรื่อง |
| `Chamadevi_v4_nosub.mp4` | เหมือนกันแต่ไม่มีซับ (ป้ายชื่อสถานที่และชื่อเรื่องยังอยู่) |
| `*_preview.mp4` | ตัวอย่าง 540×960 |

## ขั้นตอนโดยย่อ

1. **ภาพนิ่ง** — Nano Banana 2.1 ใน AI Studio (9:16, 2K) ตาม `film/prompts.md` + `prompts/style_system_instruction.md`
2. **คลิป** — Google Flow · Veo 3.1 Lite · image-to-video 720p 8 วิ ตาม `film/motion_prompts.json` (10 เครดิต/ช็อต)
3. **จับคู่ + ตรวจ** — `scripts/match_clips.py` แล้ว `scripts/qa_sheet.py`
4. **เรนเดอร์** — `scripts/render_video.py` ตามเวลาใน `film/shots.json` + เสียงพากย์/เพลงต้นฉบับผ่าน `scripts/finish.sh`
- ไฟล์วิดีโอ (`Chamadevi_v4.mp4` 238 MB) ไม่เก็บใน git เพราะเกินขนาดที่ GitHub รับ · เก็บไว้ในเครื่อง (Downloads)

## โครงสร้าง

| ที่ | อะไร |
|---|---|
| `film/shots.json` | เวลาเริ่มทุกช็อต ซับ ป้าย ชื่อเรื่อง + ตัวเลือกคลิป (`clip_speed`, `clip: false`, `crop_rows`) |
| `film/motion_prompts.json` | พรอมต์การเคลื่อนไหว Veo ทั้ง 35 ช็อต + ท้ายพรอมต์ + รายการช็อตที่ต้องซ่อนหน้า |
| `film/prompts.md` | พรอมต์ภาพนิ่ง Nano Banana ทั้ง 35 ช็อต |
| `prompts/style_system_instruction.md` | system instruction สไตล์กระดาษตัดแปะล้านนา |
| `scripts/render_video.py` | เรนเดอร์จากคลิป: ครอปขอบ → 1080×1920 → 30 fps → การ์ด/ซับ/ชื่อเรื่อง → dissolve |
| `scripts/match_clips.py` | เปลี่ยนชื่อคลิปจาก Flow เป็น `sNN.mp4` โดยเทียบเฟรมแรกกับภาพต้นฉบับ |
| `scripts/qa_sheet.py` | contact sheet 4 เฟรมต่อช็อต เฉพาะช่วงที่หนังใช้จริง |
| `docs/FLOW_WORKFLOW.md` | วิธีทำงานใน Flow ทีละขั้น + ข้อควรระวัง |
| `scripts/render.py` | เรนเดอร์จากภาพนิ่ง (Ken Burns) แบบ v3 |
| `scripts/make_overlays.py` | สร้าง PNG ซับ การ์ด ชื่อเรื่อง |
| `scripts/finish.sh` | รวมชิ้นที่เรนเดอร์ + ใส่เสียงต้นฉบับ |

## ใช้งาน

```bash
tools/get_fonts.sh                                   # Kanit + Sarabun
# วางภาพไว้ที่ film/images/sNN.jpg และคลิปจาก Flow ที่ film/clips/sNN.mp4
python3 scripts/make_overlays.py film/shots.json
python3 scripts/render_video.py film/shots.json 0 2042 /tmp/c1.mp4 &
python3 scripts/render_video.py film/shots.json 2042 4051 /tmp/c2.mp4 & wait
scripts/finish.sh Chamadevi_final.mp4 Chamadevi_v4.mp4 /tmp/c1.mp4 /tmp/c2.mp4
```

ไม่ใส่ซับ: `NO_SUBS=1 python3 scripts/render_video.py ...` (การ์ดและชื่อเรื่องยังอยู่)

ช็อตที่ไม่มีคลิป หรือตั้ง `"clip": false` จะใช้ภาพนิ่ง + ซูมช้าอัตโนมัติ

เครดิต: ภาพ Nano Banana 2.1 · วิดีโอ Veo 3.1 Lite · เสียง ElevenLabs · ฟอนต์ Kanit และ Sarabun โดย Cadson Demak (SIL OFL)
