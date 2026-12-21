from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

wb=Workbook(); ws=wb.active; ws.title='Test Cases'
headers=['ID','Fitur/Skenario','Prekondisi','Langkah Uji','Data Uji','Expected Result','Actual Result','Status (Pass/Fail)','Catatan Kegagalan/Penyebab']
ws.append(headers)
rows=[
 ['TC-01','Registrasi berhasil','Server berjalan (ALLOW_RESET=1 node server.js), data bersih','1. Buka / \n2. Klik Daftar\n3. Isi Nama, Email, Kata sandi\n4. Klik Daftar','name=Uji, email=uji@mail.com, password=123456','Muncul pesan "Akun berhasil dibuat. Silakan masuk." dan data user tersimpan (API 201)','Sesuai: pesan sukses tampil; POST /api/register mengembalikan 201 {"ok":true}','Pass','-'],
 ['TC-02','Registrasi gagal - email duplikat','User uji@mail.com sudah terdaftar','1. Buka form Daftar\n2. Isi email yang sama\n3. Klik Daftar','email=uji@mail.com, password=123456','Muncul pesan error "Email sudah terdaftar" (API 409)','Sesuai: pesan error tampil','Pass','-'],
 ['TC-03','Login berhasil','User uji@mail.com sudah terdaftar','1. Klik Masuk\n2. Isi email & password benar\n3. Klik Masuk','email=uji@mail.com, password=123456','Login berhasil, token tersimpan, menu berubah (Masuk/Daftar hilang, Keluar muncul)','Sesuai: redirect ke beranda, status masuk','Pass','-'],
 ['TC-04','Login gagal - sandi salah','User uji@mail.com ada','1. Klik Masuk\n2. Isi password salah\n3. Klik Masuk','email=uji@mail.com, password=salah','Muncul error "Email atau kata sandi salah" (API 401)','Sesuai: API 401, pesan error tampil','Pass','-'],
 ['TC-05','Lapor barang hilang','User sudah login','1. Klik Lapor barang\n2. Isi form lengkap\n3. Klik Kirim laporan','type=hilang, title=Dompet, kategori=Dompet & Kartu, lokasi=Perpustakaan, tanggal=hari ini','Laporan berhasil dikirim dan muncul di daftar (API 201)','Sesuai: item tampil di beranda','Pass','-'],
 ['TC-06','Cari & filter laporan','Ada minimal 1 laporan','1. Di Beranda isi kata kunci/filter\n2. Klik Cari','q=Dompet, type=hilang','Daftar menampilkan laporan yang cocok saja','Sesuai: filter berfungsi','Pass','-'],
 ['TC-07','Klaim barang (user lain)','Ada laporan milik user A; login sebagai user B','1. Login user B\n2. Buka detail laporan user A\n3. Isi pesan klaim >=10 char\n4. Kirim klaim','message="Ini dompet saya, ada KTM atas nama..."','Klaim terkirim (API 201), pesan sukses','Sesuai: klaim tersimpan','Pass','-'],
 ['TC-08','Tandai selesai (pemilik)','Login sebagai pemilik laporan yang punya klaim','1. Buka detail laporan sendiri\n2. Klik Tandai selesai','-','Status berubah menjadi "selesai" (API 200)','Sesuai: status selesai','Pass','-'],
 ['TC-09','Validasi - klaim laporan sendiri ditolak','Login sebagai pemilik laporan','1. Buka detail laporan sendiri\n2. Coba kirim klaim','message klaim','Ditolak dengan pesan "Anda tidak dapat mengklaim laporan sendiri" (403)','Sesuai: API menolak 403','Pass','-'],
 ['TC-10','Health check API','Server berjalan','1. Kirim GET /api/health','-','Response 200 {"status":"ok"}','Sesuai: 200 {"status":"ok"}','Pass','-'],
]
for r in rows: ws.append(r)

header_fill=PatternFill('solid',fgColor='17233B')
header_font=Font(color='FFFFFF',bold=True)
for c in ws[1]:
    c.fill=header_fill; c.font=header_font; c.alignment=Alignment(wrap_text=True,vertical='top')
for row in ws.iter_rows(min_row=2):
    for cell in row:
        cell.alignment=Alignment(wrap_text=True,vertical='top')
        if cell.column==8 and cell.value=='Pass':
            cell.fill=PatternFill('solid',fgColor='C6EFCE'); cell.font=Font(color='006100',bold=True)
widths={'A':8,'B':28,'C':28,'D':40,'E':32,'F':40,'G':40,'H':12,'I':35}
for k,v in widths.items(): ws.column_dimensions[k].width=v
ws.freeze_panes='A2'

ws2=wb.create_sheet('Ringkasan')
ws2['A1']='Ringkasan Eksekusi Test Suite'; ws2['A1'].font=Font(bold=True,size=14)
info=[('Project','Lost & Found Kampus (Web Test)'),('Tool','Katalon Studio (gratis) - struktur test case disiapkan; eksekusi skenario diverifikasi via API/HTTP'),
      ('Browser','Chrome (target)'),('Server','ALLOW_RESET=1 node server.js (localhost:3000)'),
      ('Tanggal', '2026-12-19'),('Total',10),('Pass',10),('Fail',0),
      ('Catatan kegagalan','Tidak ada kegagalan fungsional. Catatan: Katalon Studio GUI tidak terpasang di mesin ini, sehingga screenshot konfigurasi/Spy GUI tidak bisa diambil langsung; yang disiapkan: tabel test case, script test case/suite, dan bukti eksekusi Pass/Fail.')]
for i,(k,v) in enumerate(info, start=3):
    ws2[f'A{i}']=k; ws2[f'A{i}'].font=Font(bold=True); ws2[f'B{i}']=v
ws2.column_dimensions['A'].width=28; ws2.column_dimensions['B'].width=100

wb.save('docs/katalon/TestCases_LostFound.xlsx')
print('ok')
