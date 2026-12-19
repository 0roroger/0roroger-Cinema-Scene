#!/usr/bin/env python3
"""0roroger | Cinema Scene — วาดฉากโรงหนัง แล้วอบเป็น public/back.png + เขียน public/index.html
รัน: python3 tools/build.py   (ต้องมี playwright + chrome)
ตำแหน่งทุกอย่างอยู่ใน LAYOUT ด้านล่าง (พิกัดบนฉาก 1920x1080)"""
import asyncio, pathlib, random
ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / 'public'
W, H = 1920, 1080
LAYOUT = {
    # ช่องที่ Widget เดิมวางทับ (ไม่วาดอะไรสำคัญตรงนี้)
    'news':   (30, 26, 626, 158),      # ป้ายข่าวสาร
    'donate': (646, 26, 1276, 158),    # ป้าย Donate
    # จอหนัง = พื้นที่วางกล่องแชท
    'screen': (70, 196, 970, 756),
    # ตู้ Now Showing (โปสเตอร์ 2:3 อยู่ข้างใน)
    'poster': (1022, 192, 1352, 756),
    # พื้นที่ Avatar นั่ง (ไม่มีของวางตรงนี้ มีแค่วงแสงบนเวที)
    'avatar': (1390, 330, 1880, 900),
    # เวที
    'stageTop': 800, 'stageFace': 872,
    # เบาะคนดูแถวหน้า (ลดความเด่น)
    'seats': 968,
    # ชายม่านขวา
    'curtain': (1786, 1920),
}
random.seed(11)

def svg():
    L = LAYOUT
    sx1, sy1, sx2, sy2 = L['screen']; px1, py1, px2, py2 = L['poster']
    st, sf = L['stageTop'], L['stageFace']
    o = []
    o.append('''<defs>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22121A"/><stop offset=".75" stop-color="#170C11"/><stop offset="1" stop-color="#0E070A"/></linearGradient>
<linearGradient id="panel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A1620"/><stop offset="1" stop-color="#1C0F15"/></linearGradient>
<linearGradient id="curt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1C0306"/><stop offset=".5" stop-color="#36070C"/><stop offset="1" stop-color="#1C0306"/></linearGradient>
<linearGradient id="plank" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A2E1C"/><stop offset="1" stop-color="#2E1B10"/></linearGradient>
<linearGradient id="face" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140B0C"/><stop offset="1" stop-color="#060304"/></linearGradient>
<linearGradient id="screenS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B2733"/><stop offset="1" stop-color="#1E1B25"/></linearGradient>
<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#E9E2FF" stop-opacity=".16"/><stop offset="1" stop-color="#E9E2FF" stop-opacity="0"/></radialGradient>
<radialGradient id="pool" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE3A8" stop-opacity=".30"/><stop offset="1" stop-color="#FFE3A8" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".45" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E8C46A"/><stop offset="1" stop-color="#9C7224"/></linearGradient>
<filter id="blur40" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>
<filter id="ds" x="-10%" y="-10%" width="130%" height="140%"><feDropShadow dx="6" dy="10" stdDeviation="0" flood-color="#000" flood-opacity=".55"/></filter>
</defs>''')
    # wall + acoustic panels (2 rows)
    o.append(f'<rect width="{W}" height="{H}" fill="url(#wall)"/>')
    o.append(f'<rect x="0" y="168" width="{W}" height="6" fill="url(#gold)" opacity=".55"/><rect x="0" y="786" width="{W}" height="6" fill="url(#gold)" opacity=".45"/>')
    for x in range(0, W, 160):
        for (y, h) in ((182, 290), (484, 292)):
            o.append(f'<rect x="{x+8}" y="{y}" width="144" height="{h}" rx="14" fill="url(#panel)" stroke="#0A0507" stroke-width="4"/>')
            o.append(f'<rect x="{x+20}" y="{y+12}" width="120" height="{h-24}" rx="9" fill="none" stroke="#000" stroke-opacity=".28" stroke-width="3"/>')
    # top beam strip (behind the widgets)
    o.append(f'<rect x="0" y="0" width="{W}" height="18" fill="#0B0607"/>')
    # right curtain sliver
    cx1, cx2 = L['curtain']; cw = cx2 - cx1
    for i in range(4):
        o.append(f'<rect x="{cx1+i*cw/4:.0f}" y="0" width="{cw/4+1:.0f}" height="{st+4}" fill="url(#curt)"/>')
    o.append(f'<line x1="{cx1}" y1="0" x2="{cx1}" y2="{st}" stroke="#0A0A0A" stroke-width="5"/>')
    o.append(f'<path d="M{cx1-6} 430 q 40 26 140 6" fill="none" stroke="url(#gold)" stroke-width="10" stroke-linecap="round"/><circle cx="{cx1+6}" cy="436" r="11" fill="url(#gold)" stroke="#0A0A0A" stroke-width="3"/>')
    # screen glow + masking frame + surface
    o.append(f'<rect x="{sx1-80}" y="{sy1-60}" width="{sx2-sx1+160}" height="{sy2-sy1+120}" fill="url(#glow)" filter="url(#blur40)"/>')
    o.append(f'<rect x="{sx1-20}" y="{sy1-20}" width="{sx2-sx1+40}" height="{sy2-sy1+40}" rx="8" fill="#050304" stroke="#0A0A0A" stroke-width="6" filter="url(#ds)"/>')
    # Now Showing light box (poster image + bulbs are live, in index.html)
    o.append(f'<rect x="{px1-50}" y="{py1-40}" width="{px2-px1+100}" height="{py2-py1+80}" fill="url(#pool)" filter="url(#blur40)" opacity=".5"/>')
    o.append(f'<rect x="{px1}" y="{py1}" width="{px2-px1}" height="{py2-py1}" rx="16" fill="#1B1616" stroke="#0A0A0A" stroke-width="6" filter="url(#ds)"/>')
    o.append(f'<rect x="{px1+18}" y="{py1+36}" width="{px2-px1-36}" height="58" rx="9" fill="#D10000" stroke="#0A0A0A" stroke-width="4"/>')
    o.append(f'<text x="{(px1+px2)/2}" y="{py1+80}" text-anchor="middle" font-family="Bebas Neue" font-size="50" letter-spacing="5" fill="#FFFFFF">NOW SHOWING</text>')
    o.append(f'<rect x="{px1+16}" y="{py1+106}" width="{px2-px1-32}" height="{py2-py1-124}" rx="8" fill="#000" stroke="#0A0A0A" stroke-width="4"/>')
    # stage
    o.append(f'<rect x="0" y="{st}" width="{W}" height="{sf-st}" fill="url(#plank)"/>')
    for j in range(1, 5):
        y = st + j * (sf - st) / 5
        o.append(f'<line x1="0" y1="{y:.0f}" x2="{W}" y2="{y:.0f}" stroke="#1E1009" stroke-width="2.5"/>')
    for x in range(0, W, 150):
        o.append(f'<line x1="{x + random.randint(0,60)}" y1="{st}" x2="{x + random.randint(0,60)}" y2="{sf}" stroke="#1E1009" stroke-width="2" opacity=".6"/>')
    o.append(f'<rect x="0" y="{st-3}" width="{W}" height="6" fill="#6B4528"/><line x1="0" y1="{st-6}" x2="{W}" y2="{st-6}" stroke="#0A0A0A" stroke-width="5"/>')
    ax1, ay1, ax2, ay2 = L['avatar']
    o.append(f'<ellipse cx="{(ax1+ax2)/2}" cy="{st+34}" rx="{(ax2-ax1)/2}" ry="44" fill="url(#pool)"/>')
    o.append(f'<ellipse cx="{(px1+px2)/2}" cy="{st+30}" rx="190" ry="34" fill="url(#pool)" opacity=".6"/>')
    o.append(f'<rect x="0" y="{sf}" width="{W}" height="{H-sf}" fill="url(#face)"/><line x1="0" y1="{sf}" x2="{W}" y2="{sf}" stroke="#0A0A0A" stroke-width="6"/>')
    o.append(f'<rect x="0" y="{sf+3}" width="{W}" height="4" fill="#3A2416"/>')
    # front-row seats: dark silhouettes, faint red rim
    y = L['seats']
    for i in range(-1, 14):
        x = i * 150 + 20
        o.append(f'<rect x="{x}" y="{y}" width="132" height="210" rx="28" fill="#17080B" stroke="#0A0A0A" stroke-width="4"/>')
        o.append(f'<path d="M{x+14} {y+16} q 52 -12 104 0" fill="none" stroke="#7A1620" stroke-opacity=".55" stroke-width="5" stroke-linecap="round"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">' + ''.join(o) + '</svg>'

def index_html():
    L = LAYOUT
    px1, py1, px2, py2 = L['poster']; st, sf = L['stageTop'], L['stageFace']
    ax1, ay1, ax2, ay2 = L['avatar']
    bulbs_top = ''.join(f'<i style="left:{px1+22+k*(px2-px1-44)/10:.0f}px;top:{py1+14}px;animation-delay:{k*0.12:.2f}s"></i>' for k in range(11))
    leds = ''.join(f'<i style="left:{14+k*40}px;top:{sf+20}px;animation-delay:{(k%8)*0.15:.2f}s"></i>' for k in range(48))
    motes = ''.join(f'<b style="left:{random.randint(ax1+60,ax2-60)}px;top:{random.randint(120,760)}px;animation-delay:-{random.uniform(0,14):.1f}s;animation-duration:{random.uniform(10,18):.1f}s"></b>' for _ in range(16))
    motes += ''.join(f'<b style="left:{random.randint(px1+20,px2-20)}px;top:{random.randint(120,760)}px;animation-delay:-{random.uniform(0,14):.1f}s;animation-duration:{random.uniform(10,18):.1f}s"></b>' for _ in range(8))
    return f'''<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<title>0roroger | Cinema Scene</title>
<!-- OBS Browser Source 1920 x 1080 · ไฟล์นี้สร้างจาก tools/build.py (แก้โปสเตอร์ที่ config.js) -->
<style>
html,body{{margin:0;padding:0;background:transparent;overflow:hidden}}
.stage{{position:relative;width:1920px;height:1080px;overflow:hidden}}
.back{{position:absolute;inset:0;display:block}}
/* โปสเตอร์ */
.poster{{position:absolute;left:{px1+20}px;top:{py1+110}px;width:{px2-px1-40}px;height:{py2-py1-132}px;border-radius:5px;overflow:hidden;background:#000}}
.poster img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity 1.2s ease}}
.poster img.on{{opacity:1}}
.poster::after{{content:"";position:absolute;inset:0;background:linear-gradient(160deg,rgba(255,255,255,.10),rgba(255,255,255,0) 40%)}}
/* หลอดไฟวิ่ง */
.bulbs i,.leds i{{position:absolute;width:12px;height:12px;margin:-6px 0 0 -6px;border-radius:50%;background:#5A4416;border:2px solid #0A0A0A;animation:chase 1.2s infinite steps(1)}}
.leds i{{width:9px;height:9px;margin:-4px 0 0 -4px;border-width:2px;animation-duration:1.2s}}
@keyframes chase{{0%{{background:#FFD34D;box-shadow:0 0 10px 3px rgba(255,183,0,.65)}}50%{{background:#5A4416;box-shadow:none}}}}
/* ไฟส่อง */
.beam{{position:absolute;top:-20px;transform-origin:50% 0;background:linear-gradient(rgba(255,233,176,.20),rgba(255,233,176,0));clip-path:polygon(44% 0,56% 0,100% 100%,0 100%);animation:sway 9s ease-in-out infinite alternate}}
.beam.a{{left:{(ax1+ax2)/2-230}px;width:460px;height:{st+40}px}}
.beam.p{{left:{(px1+px2)/2-150}px;width:300px;height:{st+20}px;opacity:.55;animation-duration:11s;animation-direction:alternate-reverse}}
@keyframes sway{{from{{transform:rotate(-1.6deg)}}to{{transform:rotate(1.6deg)}}}}
/* ฝุ่นในลำแสง */
.motes b{{position:absolute;width:4px;height:4px;border-radius:50%;background:#FFE9B0;opacity:0;animation:float linear infinite}}
@keyframes float{{0%{{opacity:0;transform:translate(0,0)}}15%{{opacity:.55}}85%{{opacity:.4}}100%{{opacity:0;transform:translate(30px,-120px)}}}}
/* ช่องจอ: โปร่งใส (ค่าเริ่มต้น) หรือเขียว (screen: "green" ใน config.js) */
.screen{{position:absolute;left:{L['screen'][0]}px;top:{L['screen'][1]}px;width:{L['screen'][2]-L['screen'][0]}px;height:{L['screen'][3]-L['screen'][1]}px;background:transparent}}
.screen.green{{background:#00FF00}}
</style>
</head>
<body>
<div class="stage">
  <div class="screen" id="screen"></div>
  <img class="back" src="back.png" alt="">
  <div class="poster" id="poster"></div>
  <div class="bulbs">{bulbs_top}</div>
  <div class="beam p"></div><div class="beam a"></div>
  <div class="motes">{motes}</div>
  <div class="leds">{leds}</div>
</div>
<script src="config.js"></script>
<script>
(function(){{
  var box=document.getElementById('poster'), cur=null, i=-1, cfg=null;
  function norm(c){{c=c||{{}};return{{seconds:+c.posterSeconds>0?+c.posterSeconds:60,list:(c.posters||[]).filter(function(p){{return p&&p.image&&p.enabled!==false;}})}};}}
  function show(){{
    if(!cfg.list.length) return setTimeout(tick,15000);
    i=(i+1)%cfg.list.length; var p=cfg.list[i];
    if(cur&&cfg.list.length===1&&cur.getAttribute('src')===p.image) return setTimeout(tick,(+p.seconds||cfg.seconds)*1000);
    var im=new Image(); im.alt='';
    im.onload=function(){{ if(p.focus) im.style.objectPosition=p.focus; box.appendChild(im); void im.offsetWidth; im.className='on';
      var old=cur; cur=im; if(old){{old.className='';setTimeout(function(){{old.remove();}},1300);}}
      setTimeout(tick,(+p.seconds||cfg.seconds)*1000); }};
    im.onerror=function(){{console.warn('[cinema] โหลดโปสเตอร์ไม่ได้:',p.image); setTimeout(tick,3000);}};
    im.src=p.image;
  }}
  function tick(){{
    if(i===cfg.list.length-1||!cfg.list.length){{
      fetch('config.js?t='+Date.now(),{{cache:'no-store'}}).then(function(r){{return r.ok?r.text():null;}}).then(function(t){{
        if(t){{var w={{}};try{{new Function('window',t)(w);if(w.CINEMA_CONFIG){{screenMode(w.CINEMA_CONFIG);var n=norm(w.CINEMA_CONFIG);if(JSON.stringify(n)!==JSON.stringify(cfg)){{cfg=n;i=-1;}}}}}}catch(e){{console.warn('[cinema] config.js ผิด ใช้ค่าเดิม',e.message);}}}}
      }}).catch(function(){{}}).then(show);
    }} else show();
  }}
  function screenMode(c){{document.getElementById('screen').classList.toggle('green',String((c||{{}}).screen).toLowerCase()==='green');}}
  screenMode(window.CINEMA_CONFIG);
  cfg=norm(window.CINEMA_CONFIG); show();
}})();
</script>
</body>
</html>'''

async def bake():
    from playwright.async_api import async_playwright
    import os
    fonts = ROOT / 'tools' / 'fonts'
    css = f"@font-face{{font-family:'Bebas Neue';src:url({(fonts/'BebasNeue.woff2').as_uri()})}}"
    tmp = ROOT / 'tools' / '_scene.html'
    tmp.write_text(f'<!doctype html><meta charset=utf-8><style>{css} body{{margin:0}}</style>{svg()}', encoding='utf-8')
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe, args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': W, 'height': H})
        await pg.goto(tmp.as_uri()); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        await pg.screenshot(path=str(PUB / 'back.png'))
        await b.close()
    tmp.unlink()
    punch_screen()

def punch_screen():
    """เจาะช่องจอให้โปร่งใส (alpha 0) + เงาขอบด้านในบางๆ ให้ดูมีความลึก"""
    from PIL import Image
    x1, y1, x2, y2 = LAYOUT['screen']; w, h = x2 - x1, y2 - y1
    im = Image.open(PUB / 'back.png').convert('RGBA')
    im.paste((0, 0, 0, 0), (x1, y1, x2, y2))
    edge = Image.new('RGBA', (w, h), (0, 0, 0, 0)); px = edge.load(); D = 26
    for yy in range(h):
        for xx in range(w):
            d = min(xx, yy, w - 1 - xx, h - 1 - yy)
            if d < D: px[xx, yy] = (0, 0, 0, int(150 * (1 - d / D) ** 2))
    im.alpha_composite(edge, (x1, y1))
    im.save(PUB / 'back.png')

if __name__ == '__main__':
    asyncio.run(bake())
    (PUB / 'index.html').write_text(index_html(), encoding='utf-8')
    print('built public/back.png + public/index.html')
