from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
import os

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BRAND=RGBColor(0x17,0x23,0x3B); ACCENT=RGBColor(0xFF,0xC8,0x3D); WHITE=RGBColor(0xFF,0xFF,0xFF)

def bg(slide,color=RGBColor(0xEE,0xF1,0xF5)):
    f=slide.background.fill; f.solid(); f.fore_color.rgb=color

def bar(slide,title,sub=None):
    s=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,0,0,prs.slide_width,Inches(1.0))
    s.fill.solid(); s.fill.fore_color.rgb=BRAND; s.line.fill.background()
    tx=slide.shapes.add_textbox(Inches(0.5),Inches(0.15),Inches(12),Inches(0.5))
    p=tx.text_frame.paragraphs[0]; p.text=title; p.font.size=Pt(28); p.font.bold=True; p.font.color.rgb=WHITE
    if sub:
        p2=tx.text_frame.add_paragraph(); p2.text=sub; p2.font.size=Pt(14); p2.font.color.rgb=RGBColor(0xDD,0xDD,0xDD)

def bullets(slide,items,left=0.6,top=1.3,width=12.0,height=5.5,size=18):
    tx=slide.shapes.add_textbox(Inches(left),Inches(top),Inches(width),Inches(height))
    tf=tx.text_frame; tf.word_wrap=True
    for i,it in enumerate(items):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        level=0; text=it
        while text.startswith('  '): level+=1; text=text[2:]
        p.text=text; p.level=level; p.font.size=Pt(size if level==0 else size-2)
        p.font.color.rgb=RGBColor(0x22,0x22,0x22); p.space_after=Pt(6)

def pic(slide,path,left,top,width=None,height=None):
    if os.path.exists(path):
        kw={'left':Inches(left),'top':Inches(top)}
        if width: kw['width']=Inches(width)
        if height: kw['height']=Inches(height)
        if not width and not height: kw['width']=Inches(6)
        slide.shapes.add_picture(path, **kw)
    else:
        tx=slide.shapes.add_textbox(Inches(left),Inches(top),Inches(5),Inches(1))
        tx.text_frame.paragraphs[0].text='[gambar tidak ditemukan]'

# 1 cover
sl=prs.slides.add_slide(prs.slide_layouts[6]); bg(sl,BRAND)
s=sl.shapes.add_shape(MSO_SHAPE.RECTANGLE,0,Inches(5.2),prs.slide_width,Inches(2.3)); s.fill.solid(); s.fill.fore_color.rgb=RGBColor(0x0F,0x1A,0x2E); s.line.fill.background()
tx=sl.shapes.add_textbox(Inches(0.8),Inches(2.0),Inches(11),Inches(1.2))
p=tx.text_frame.paragraphs[0]; p.text='Panduan Demo Aplikasi'; p.font.size=Pt(28); p.font.color.rgb=ACCENT
p2=tx.text_frame.add_paragraph(); p2.text='Lost & Found Kampus'; p2.font.size=Pt(46); p2.font.bold=True; p2.font.color.rgb=WHITE
tx2=sl.shapes.add_textbox(Inches(0.8),Inches(3.8),Inches(10),Inches(1))
p=tx2.text_frame.paragraphs[0]; p.text='Web: https://lostfound-kampus.pages.dev   |   GitHub: https://github.com/aryaa2024/lostfound'; p.font.size=Pt(15); p.font.color.rgb=RGBColor(0xDD,0xE6,0xF2)

# 2 tujuan
sl=prs.slides.add_slide(prs.slide_layouts[6]); bg(sl); bar(sl,'1. Pembukaan (30 detik) - Apa itu aplikasi ini?')
bullets(sl,[
'Masalah: barang hilang/ditemukan di kampus sering tidak tersampaikan ke pemiliknya.',
'Solusi: aplikasi web "Lost & Found Kampus" untuk melaporkan & menemukan barang.',
'Yang bisa dilakukan:',
'  - Melapor barang hilang atau ditemukan (dengan kategori, lokasi, tanggal, deskripsi).',
'  - Mencari & memfilter laporan.',
'  - Mengirim klaim (bukti/ciri barang) ke pelapor.',
'  - Pemilik menandai laporan sebagai selesai.',
'',
'Kalimat pembuka:',
'  "Kami membuat aplikasi web Lost & Found Kampus untuk membantu mahasiswa melaporkan dan menemukan barang hilang di lingkungan kampus."'
], size=18)

# 3 persiapan
sl=prs.slides.add_slide(prs.slide_layouts[6]); bg(sl); bar(sl,'Persiapan Sebelum Demo')
bullets(sl,[
'Buka: https://lostfound-kampus.pages.dev (tekan Ctrl+F5 jika tampilan lama).',
'Siapkan 2 browser / 2 akun (untuk simulasi pelapor & pengklaim):',
'  - Akun A (pelapor): Rina | rina@mail.com | 123456',
'  - Akun B (pengklaim): Budi | budi@mail.com | 123456',
'',
'Tips demo:',
'  - Browser 1: normal (Akun A). Browser 2: incognito (Akun B).',
'  - Data contoh per kategori sudah ada supaya tampilan tidak kosong.',
'  - Kalau halaman kosong/lama, refresh sekali (Ctrl+F5).',
], size=19)

# 4 beranda
sl=prs.slides.add_slide(prs.slide_layouts[6]); bg(sl); bar(sl,'2. Tunjukkan Beranda (Cari & Filter)')
bullets(sl,[
'Tunjukkan daftar laporan (kartu: nama barang, kategori, lokasi, tanggal, status).',
'Status warna: Hilang (merah), Ditemukan (hijau), Selesai (abu-abu).',
'Demo pencarian:',
'  1. Ketik kata kunci (contoh: "dompet")',
'  2. Pilih filter Jenis / Kategori (opsional)',
'  3. Klik "Cari" -> hasil berubah',
'Klik "Lihat detail" untuk membuka detail laporan.',
'',
'Yang dijelaskan: "Pengguna bisa mencari laporan berdasarkan kata kunci, jenis, atau kategori."'
], left=0.6, top=1.2, width=5.4, height=5.5, size=16)
pic(sl,'docs/screenshots/10-deploy-web-live.png', 6.2, 1.2, width=6.6)

# 5 daftar login
sl=prs.slides.add_slide(prs.slide_layouts[6]); bg(sl); bar(sl,'3-4. Daftar & Masuk (Akun A / Pelapor)')
bullets(sl,[
'Daftar akun:',
'  1. Klik menu "Daftar"',
'  2. Isi: Nama = Rina, Email = rina@mail.com, Kata sandi = 123456',
'  3. Klik "Daftar"',
'  4. Muncul pesan: "Akun berhasil dibuat. Silakan masuk."',
'',
'Masuk:',
'  1. Klik menu "Masuk"',
'  2. Isi email & password Rina -> klik "Masuk"',
'  3. Menu berubah: tombol Keluar muncul (berarti sudah login).',
'',
'Yang dijelaskan: "Pengguna harus daftar dan masuk untuk membuat laporan."'
], size=18)

# 6 lapor
sl=prs.slides.add_slide(prs.slide_layouts[6]); bg(sl); bar(sl,'5. Buat Laporan Barang Hilang')
bullets(sl,[
'Langkah:',
'  1. Klik menu "Lapor barang"',
'  2. Isi form:',
'     - Jenis: Saya kehilangan barang',
'     - Nama barang: Dompet hitam',
'     - Kategori: Dompet & Kartu',
'     - Lokasi: Perpustakaan lantai 2',
'     - Tanggal: (hari ini)',
'     - Deskripsi: "Dompet hitam berisi KTM atas nama Rina"',
'  3. Klik "Kirim laporan" -> muncul pesan sukses',
'  4. Kembali ke Beranda -> laporan "Dompet hitam" tampil',
'',
'Yang dijelaskan: "Pelapor mengisi detail barang agar mudah ditemukan."'
], size=17)

# 7 detail + klaim
sl=prs.slides.add_slide(prs.slide_layouts[6]); bg(sl); bar(sl,'6-7. Detail & Klaim oleh Pengguna Lain (Akun B)')
bullets(sl,[
'Sebagai pemilik (Akun A): buka "Lihat detail" pada "Dompet hitam" -> tunjukkan info laporan.',
'',
'Sebagai pengguna lain (Browser 2 / incognito, Akun B):',
'  1. Buka web -> Daftar/Masuk sebagai Budi (budi@mail.com / 123456)',
'  2. Cari "Dompet hitam" -> klik "Lihat detail"',
'  3. Isi pesan klaim (min. 10 karakter), contoh:',
'     "Saya menemukan dompet hitam, ada KTM atas nama Rina. Bisa ambil di pos satpam."',
'  4. Klik "Kirim klaim" -> pesan "Klaim terkirim ke pelapor"',
'',
'Yang dijelaskan: "Pengguna lain bisa mengklaim dengan menyebutkan ciri barang sebagai bukti."'
], size=16)

# 8 selesai
sl=prs.slides.add_slide(prs.slide_layouts[6]); bg(sl); bar(sl,'8-9. Pemilik Verifikasi & Tandai Selesai + Penutup')
bullets(sl,[
'Kembali ke Akun A (Rina):',
'  1. Buka detail laporan "Dompet hitam"',
'  2. Tunjukkan klaim dari Budi muncul (bagian "Klaim masuk")',
'  3. Klik "Tandai selesai" -> status berubah menjadi SELESAI',
'',
'Penutup (yang diucapkan):',
'  "Alurnya: daftar/masuk -> lapor barang -> orang lain cari & kirim klaim -> pemilik verifikasi lalu tandai selesai. Data tersimpan di database sehingga bisa diakses dari perangkat berbeda."',
'',
'Fitur singkat: registrasi/login, lapor hilang/ditemukan, cari/filter, detail, klaim, tandai selesai, validasi form, data tersinkron (D1).'
], size=16)

# 9 Q&A
sl=prs.slides.add_slide(prs.slide_layouts[6]); bg(sl); bar(sl,'Antisipasi Pertanyaan (Q&A)')
bullets(sl,[
'"Kalau beda perangkat bisa lihat datanya?"',
'  -> Bisa. Data disimpan di database Cloudflare D1 (tersinkron antar perangkat).',
'',
'"Datanya disimpan di mana?"',
'  -> Di Cloudflare D1 lewat Pages Functions (/api). Versi Node.js asli (server.js) juga ada di repo.',
'',
'"Kenapa ada data contoh?"',
'  -> Seed contoh per kategori agar tampilan tidak kosong saat demo.',
'',
'"Kenapa akses pertama kadang lambat?"',
'  -> Bisa cold start/propagasi layanan gratis; setelah itu normal.',
'',
'"Bisa dipakai siapa saja?"',
'  -> Bisa, siapa pun bisa daftar akun lalu membuat laporan/mengirim klaim.'
], size=17)

out='docs/Panduan-Demo-LostFound.pptx'
prs.save(out)
print('ok', out)
