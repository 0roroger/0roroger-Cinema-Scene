# 0roroger | Cinema Scene

ฉากพื้นหลังโรงหนังสำหรับ OBS (Browser Source 1920 x 1080)

- **ลิงก์:** `https://cinema-scene.0roroger-namecheck.workers.dev/`
- **ช่องจอหนัง (x 70–970, y 196–756) โปร่งใส:** วาง Source อื่น เช่น Chatbox หรือ Window Capture ไว้ **ใต้** ฉากนี้ แล้วจะโผล่ในจอเอง
  (อยากได้จอเขียวแทน: `screen: "green"` ใน config.js แล้วใส่ Chroma Key ที่ Source ฉากนี้)
- **ป้ายข่าวสาร / Donate:** ใช้ตำแหน่งเดิม (y 26–158)
- **พื้นที่ Avatar:** ฝั่งขวาของเวที (x 1390–1880)

## แก้อะไรได้
`public/config.js` — โปสเตอร์ Now Showing (`posters`, อัปโหลดรูป 2:3 ไว้ใน `public/posters/`), เวลาสลับ, โหมดจอ

## แก้ตัวฉาก (สำหรับคนแก้โค้ด)
ตำแหน่งทั้งหมดอยู่ใน `LAYOUT` ใน `tools/build.py` → รัน `python3 tools/build.py` เพื่อสร้าง `public/back.png` และ `public/index.html` ใหม่
