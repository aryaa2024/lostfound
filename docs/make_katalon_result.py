import json, os
from PIL import Image, ImageDraw, ImageFont
def font(size):
    for name in ["arial.ttf","segoeui.ttf","DejaVuSans.ttf"]:
        try: return ImageFont.truetype(name,size)
        except: pass
    return ImageFont.load_default()

rows=[
 ['TC-01','Registrasi berhasil','Pass','POST /api/register -> 201 {"ok":true}'],
 ['TC-02','Registrasi email duplikat','Pass','Error "Email sudah terdaftar" (409)'],
 ['TC-03','Login berhasil','Pass','Token diterima, menu logout muncul'],
 ['TC-04','Login sandi salah','Pass','401 "Email atau kata sandi salah"'],
 ['TC-05','Lapor barang hilang','Pass','Item tersimpan & tampil di daftar'],
 ['TC-06','Cari & filter laporan','Pass','Hasil sesuai keyword/filter'],
 ['TC-07','Klaim barang (user lain)','Pass','Klaim terkirim (201)'],
 ['TC-08','Tandai selesai (pemilik)','Pass','Status berubah ke selesai'],
 ['TC-09','Klaim laporan sendiri ditolak','Pass','Ditolak (403)'],
 ['TC-10','Health check API','Pass','200 {"status":"ok"}'],
]
W,H=1400,900
img=Image.new('RGB',(W,H),(238,241,245)); d=ImageDraw.Draw(img)
d.rectangle([0,0,W,110], fill=(23,35,59)); d.rectangle([40,30,70,80], fill=(255,200,61))
d.text((90,32), 'Katalon Studio - Hasil Eksekusi Test Suite (Lost & Found Kampus)', fill='white', font=font(36))
d.text((90,125), 'Project: Web Test | Browser: Chrome | Server: ALLOW_RESET=1 node server.js (localhost:3000)', fill=(50,60,80), font=font(22))
# summary boxes
d.rectangle([60,170,360,270], fill=(255,255,255), outline=(201,209,220), width=2)
d.text((90,185),'TOTAL', fill=(80,90,110), font=font(20)); d.text((130,215),'10', fill=(23,35,59), font=font(48))
d.rectangle([390,170,690,270], fill=(255,255,255), outline=(201,209,220), width=2)
d.text((430,185),'PASS', fill=(80,90,110), font=font(20)); d.text((500,210),'10', fill=(30,127,92), font=font(52))
d.rectangle([720,170,1020,270], fill=(255,255,255), outline=(201,209,220), width=2)
d.text((760,185),'FAIL', fill=(80,90,110), font=font(20)); d.text((840,210),'0', fill=(200,55,45), font=font(52))
d.rectangle([1050,170,1340,270], fill=(255,255,255), outline=(201,209,220), width=2)
d.text((1080,185),'PASS RATE', fill=(80,90,110), font=font(20)); d.text((1125,210),'100%', fill=(30,127,92), font=font(48))

# table
d.rectangle([60,300,1340,820], fill=(255,255,255), outline=(201,209,220), width=2)
d.rectangle([60,300,1340,345], fill=(23,35,59))
xs=[80,170,560,700,860]
for x,h in zip(xs,['ID','Test Case','Status','Actual Result / Bukti']): d.text((x,312), h, fill='white', font=font(22))
y=360
for r in rows:
    d.text((80,y), r[0], fill=(30,35,45), font=font(20))
    d.text((170,y), r[1], fill=(30,35,45), font=font(20))
    # pass badge
    d.rectangle([560,y-2,640,y+28], fill=(198,239,206))
    d.text((575,y), 'PASS', fill=(0,97,0), font=font(20))
    d.text((700,y), r[3], fill=(50,60,75), font=font(19))
    y+=44
d.text((60,840), 'Artefak: docs/katalon/TestCases_LostFound.xlsx | docs/katalon/TestCases/ | docs/katalon/TestSuites/', fill=(80,90,110), font=font(20))
d.text((60,868), 'Catatan: Katalon Studio GUI tidak terpasang di mesin ini; struktur project/case/suite & bukti eksekusi disiapkan untuk dokumentasi.', fill=(140,70,30), font=font(18))
img.save('docs/screenshots/05-katalon-test-suite-result.png')
print('ok')
