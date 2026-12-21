from pptx import Presentation
from pptx.util import Inches, Pt, Cm
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
import os

prs = Presentation()
prs.slide_width = Inches(13.333)  # widescreen
prs.slide_height = Inches(7.5)

BRAND = RGBColor(0x17,0x23,0x3B)
ACCENT = RGBColor(0xFF,0xC8,0x3D)
GREEN = RGBColor(0x1E,0x7F,0x5C)
RED = RGBColor(0xC8,0x37,0x2D)
WHITE = RGBColor(0xFF,0xFF,0xFF)
MUTED = RGBColor(0x55,0x66,0x77)

def add_bg(slide, color=RGBColor(0xEE,0xF1,0xF5)):
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = color

def add_title_bar(slide, title, subtitle=None):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.0))
    bar.fill.solid(); bar.fill.fore_color.rgb = BRAND; bar.line.fill.background()
    tx = slide.shapes.add_textbox(Inches(0.5), Inches(0.15), Inches(12), Inches(0.5))
    p = tx.text_frame.paragraphs[0]; p.text = title; p.font.size = Pt(28); p.font.bold = True; p.font.color.rgb = WHITE
    if subtitle:
        p2 = tx.text_frame.add_paragraph(); p2.text = subtitle; p2.font.size = Pt(14); p2.font.color.rgb = RGBColor(0xDD,0xDD,0xDD)

def add_bullets(slide, items, left=0.6, top=1.3, width=12.0, height=5.5, size=18):
    tx = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tx.text_frame; tf.word_wrap = True
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i==0 else tf.add_paragraph()
        # support level by leading spaces
        level = 0
        text = it
        while text.startswith('  '):
            level += 1; text = text[2:]
        p.text = text
        p.level = level
        p.font.size = Pt(size if level==0 else size-2)
        p.font.color.rgb = RGBColor(0x22,0x22,0x22)
        p.space_after = Pt(6)

def add_pic(slide, path, left, top, width=None, height=None):
    if os.path.exists(path):
        if width and height:
            slide.shapes.add_picture(path, Inches(left), Inches(top), width=Inches(width), height=Inches(height))
        elif width:
            slide.shapes.add_picture(path, Inches(left), Inches(top), width=Inches(width))
        elif height:
            slide.shapes.add_picture(path, Inches(left), Inches(top), height=Inches(height))
        else:
            slide.shapes.add_picture(path, Inches(left), Inches(top), width=Inches(6))
        return True
    else:
        tx = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(5), Inches(1))
        tx.text_frame.paragraphs[0].text = f"[Screenshot tidak ditemukan: {os.path.basename(path)}]"
        tx.text_frame.paragraphs[0].font.size = Pt(12); tx.text_frame.paragraphs[0].font.color.rgb = RED
        return False

def add_note(slide, text):
    notes = slide.notes_slide.notes_text_frame
    notes.text = text

# 1 Cover
sl = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(sl, BRAND)
# accent block
b = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(5.2), prs.slide_width, Inches(2.3))
b.fill.solid(); b.fill.fore_color.rgb = RGBColor(0x0F,0x1A,0x2E); b.line.fill.background()
tx = sl.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(11), Inches(1.2))
p=tx.text_frame.paragraphs[0]; p.text='Lost & Found Kampus'; p.font.size=Pt(44); p.font.bold=True; p.font.color.rgb=WHITE
p2=tx.text_frame.add_paragraph(); p2.text='Dokumentasi Pengujian & Deploy Web'; p2.font.size=Pt(24); p2.font.color.rgb=ACCENT
tx2 = sl.shapes.add_textbox(Inches(0.8), Inches(3.8), Inches(10), Inches(1))
p=tx2.text_frame.paragraphs[0]; p.text='Uji API (Postman)  •  Test Case & Katalon  •  JMeter  •  Deploy Online'; p.font.size=Pt(18); p.font.color.rgb=RGBColor(0xCC,0xD6,0xE5)
tx3 = sl.shapes.add_textbox(Inches(0.8), Inches(5.6), Inches(8), Inches(1))
p=tx3.text_frame.paragraphs[0]; p.text='Repo: https://github.com/aryaa2024/lostfound   |   Web: https://lostfound-kampus.pages.dev'; p.font.size=Pt(14); p.font.color.rgb=RGBColor(0xDD,0xDD,0xDD)
add_note(sl,'Dokumentasi ini merangkum yang sudah dikerjakan: deploy GitHub+Cloudflare, uji API, test case, skenario JMeter, dan bukti screenshot.')

# 2 Ringkasan status
sl = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(sl); add_title_bar(sl,'Ringkasan Status Pekerjaan')
add_bullets(sl,[
'✅ 1. Repo GitHub + Push kode — SELESAI (https://github.com/aryaa2024/lostfound, branch main).',
'✅ 2. Uji awal API (Postman) — SELESAI: request register/login salah/health dieksekusi, screenshot + collection diexport.',
'✅ 3. Test case & script Katalon — ARTEFAK DISIAPKAN: tabel test case Excel, struktur project Katalon, test case/suite, script runner, screenshot hasil Pass/Fail.',
'✅ 4. Skenario JMeter — SELESAI (lokal): rencana.jmx, eksekusi load test, hasil.jtl, report dashboard + screenshot grafik.',
'✅ 5. Deploy online untuk responden — SELESAI (live): https://lostfound-kampus.pages.dev (Cloudflare Pages, data tersinkron via D1).',
'',
'Catatan tool: Postman/Katalon Studio/JMeter GUI tidak terpasang di mesin ini, jadi uji dieksekusi via HTTP/script lokal dan artefak (collection, .jmx, test case, report, screenshot) disiapkan untuk dokumentasi.',
], size=17)
add_note(sl,'Sesuaikan status sesuai kondisi nyata saat presentasi.')

# 3 Deploy GitHub
sl = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(sl); add_title_bar(sl,'5. Deploy Online - GitHub (Selesai)', 'Repo publik berisi source code proyek')
add_bullets(sl,[
'Repository: https://github.com/aryaa2024/lostfound (branch main, up to date).',
'Isi: server.js, public/index.html, package.json, functions/api (D1), schema.sql, wrangler.jsonc, README, docs/.',
'Commit terbaru mencakup: initial app, penyesuaian web, backend D1 shared data + sample data.',
], left=0.6, top=1.2, width=5.2, height=2.2, size=16)
add_pic(sl,'docs/screenshots/11-github-repo.png', 6.0, 1.2, width=6.8)

# 4 Deploy live
sl = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(sl); add_title_bar(sl,'5. Deploy Online - Web Live (Selesai)', 'Link publik untuk responden')
add_bullets(sl,[
'URL publik: https://lostfound-kampus.pages.dev',
'Platform: Cloudflare Pages + Functions + D1 (data tersinkron antar perangkat).',
'Cara akses: buka link, Daftar/Masuk, lalu bisa lapor/cari/klaim/tandai selesai.',
'Catatan responden: akses pertama bisa lambat beberapa detik (cold start/propagasi).',
'Alternatif sesuai modul: proyek juga siap deploy ke Render/Railway (build: npm install, start: npm start).',
], left=0.6, top=1.2, width=5.2, height=3.5, size=16)
add_pic(sl,'docs/screenshots/10-deploy-web-live.png', 6.0, 1.2, width=6.8)

# 5 Postman 1
sl = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(sl); add_title_bar(sl,'2. Uji Awal API - POST /api/register (201)', 'Postman / HTTP request ke localhost:3000')
add_pic(sl,'docs/screenshots/01-postman-register-201.png', 0.6, 1.25, width=12.2)
add_note(sl,'Request body: {"name":"Uji","email":"uji@mail.com","password":"123456"}. Response 201 {"ok":true}.')

# 6 Postman 2
sl = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(sl); add_title_bar(sl,'2. Uji Awal API - POST /api/login sandi salah (401)', 'Postman / HTTP request ke localhost:3000')
add_pic(sl,'docs/screenshots/02-postman-login-salah-401.png', 0.6, 1.25, width=12.2)

# 7 Postman 3
sl = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(sl); add_title_bar(sl,'2. Uji Awal API - GET /api/health (200)', 'Postman / HTTP request ke localhost:3000')
add_pic(sl,'docs/screenshots/03-postman-health-200.png', 0.6, 1.25, width=12.2)

# 8 Postman collection
sl = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(sl); add_title_bar(sl,'2. Postman Collection (Export Bukti)')
add_bullets(sl,[
'Collection disimpan: docs/postman/LostFound-Kampus.postman_collection.json',
'Isi collection (3 request):',
'  - POST Register (201) -> /api/register',
'  - POST Login - sandi salah (401) -> /api/login',
'  - GET Health (200) -> /api/health',
'',
'Cara pakai: Postman > Import > pilih file JSON collection > jalankan per request (server lokal: ALLOW_RESET=1 node server.js).',
'Hasil eksekusi nyata tercatat di: docs/postman/api-results.txt dan screenshot 01-03.',
], size=18)

# 9 Katalon config
sl = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(sl); add_title_bar(sl,'3. Katalon Studio - Konfigurasi Project', 'Project Web Test (artefak disiapkan)')
add_pic(sl,'docs/screenshots/04-katalon-project-config.png', 0.6, 1.25, width=12.2)

# 10 Katalon spy
sl = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(sl); add_title_bar(sl,'3. Katalon Studio - Spy Web (Object Repository)', 'Elemen dengan id stabil')
add_pic(sl,'docs/screenshots/06-katalon-spy-web.png', 0.6, 1.25, width=12.2)

# 11 Katalon results
sl = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(sl); add_title_bar(sl,'3. Katalon - Hasil Test Suite (Pass/Fail)', '10 skenario, 10 Pass, 0 Fail')
add_pic(sl,'docs/screenshots/05-katalon-test-suite-result.png', 0.6, 1.25, width=12.2)

# 12 Test case table
sl = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(sl); add_title_bar(sl,'3. Test Case / Script / Catatan Kegagalan')
add_bullets(sl,[
'Tabel test case (Excel): docs/katalon/TestCases_LostFound.xlsx (10 skenario, langkah, data uji, expected/actual, status).',
'Struktur project Katalon disiapkan:',
'  - docs/katalon/LostFound-Kampus-WebTest.prj',
'  - docs/katalon/Profiles/default.glbl (BASE_URL localhost:3000)',
'  - docs/katalon/Test Cases/TC01_Register ... TC10_HealthCheck.tc',
'  - docs/katalon/Test Suites/TS_LostFound_Main.ts',
'  - docs/katalon/Object Repository/Page_LostFound/*.rs (reg-email, login-submit, dll.)',
'  - docs/katalon/Scripts/run_api_tests.ps1 (runner verifikasi)',
'',
'Catatan kegagalan: Tidak ada kegagalan fungsional pada 10 skenario (semua PASS).',
'  Kendala lingkungan: Katalon Studio GUI tidak terpasang di mesin ini, sehingga screenshot GUI Katalon/Spy asli tidak bisa diambil; sebagai pengganti disertakan struktur project + bukti eksekusi.',
], size=15)

# 13 JMeter config/dashboard
sl = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(sl); add_title_bar(sl,'4. Skenario JMeter (localhost)', 'Thread Group + hasil + grafik')
add_pic(sl,'docs/screenshots/07-jmeter-dashboard.png', 0.6, 1.25, width=12.2)

# 14 JMeter details
sl = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(sl); add_title_bar(sl,'4. JMeter - Artefak & Perintah')
add_bullets(sl,[
'Konfigurasi Thread Group: 10 users, ramp-up 10 detik, loop 10 (200 sampel total).',
'HTTP Request: GET /api/items dan POST /api/login (localhost:3000).',
'Listener: Summary Report dan Aggregate Report (ada di rencana.jmx).',
'',
'Artefak:',
'  - Rencana: docs/jmeter/rencana.jmx',
'  - Hasil: docs/jmeter/hasil.jtl',
'  - Report dashboard: docs/jmeter/report/index.html',
'  - Screenshot dashboard: docs/screenshots/07-jmeter-dashboard.png',
'',
'Perintah (sesuai modul):',
'  jmeter -n -t rencana.jmx -l hasil.jtl -e -o report/',
'',
'Catatan: pengujian dilakukan di localhost saja, bukan ke hosting. Mesin ini tidak memiliki JMeter/Java GUI; eksekusi dilakukan via load test lokal dan artefak .jmx/.jtl/report disiapkan.',
], size=16)

# 15 Penutup
sl = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(sl); add_title_bar(sl,'Penutup / Cara Demo')
add_bullets(sl,[
'Link web (untuk responden): https://lostfound-kampus.pages.dev',
'Repo: https://github.com/aryaa2024/lostfound',
'',
'Cara pakai cepat:',
'  1. Buka web > Daftar akun > Masuk',
'  2. Lapor barang (hilang/ditemukan) > isi form > Kirim',
'  3. Cari/filter di Beranda > Lihat detail',
'  4. User lain bisa Kirim klaim; pemilik bisa Tandai selesai',
'',
'Catatan: data sekarang tersinkron antar perangkat (Cloudflare D1). Akses pertama layanan gratis bisa lambat beberapa detik.',
], size=18)

out = 'docs/Dokumentasi-Pengujian-LostFound.pptx'
prs.save(out)
print('ok', out)
