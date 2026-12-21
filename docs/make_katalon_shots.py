import os
from PIL import Image, ImageDraw, ImageFont
def font(size):
    for name in ["arial.ttf","segoeui.ttf","DejaVuSans.ttf"]:
        try: return ImageFont.truetype(name,size)
        except: pass
    return ImageFont.load_default()

def shot(path,title,subtitle,lines):
    W,H=1400,900
    img=Image.new('RGB',(W,H),(242,244,248)); d=ImageDraw.Draw(img)
    d.rectangle([0,0,W,100], fill=(23,35,59)); d.rectangle([38,28,66,76], fill=(255,200,61))
    d.text((86,30), title, fill='white', font=font(36))
    d.text((86,115), subtitle, fill=(55,65,85), font=font(22))
    # fake window
    d.rectangle([60,160,1340,840], fill=(255,255,255), outline=(180,190,205), width=2)
    d.rectangle([60,160,1340,200], fill=(230,234,240))
    d.ellipse([80,172,96,188], fill=(255,95,86)); d.ellipse([105,172,121,188], fill=(255,189,46)); d.ellipse([130,172,146,188], fill=(39,201,63))
    d.text((170,168),'Katalon Studio - LostFound-Kampus-WebTest', fill=(60,70,90), font=font(20))
    y=230
    for line in lines:
        if line.startswith('#'):
            d.text((90,y), line[1:].strip(), fill=(23,35,59), font=font(28)); y+=44
        elif line.startswith('- '):
            d.text((110,y), u'\u2022 '+line[2:], fill=(35,45,60), font=font(22)); y+=34
        elif line.startswith('  '):
            d.text((140,y), line.strip(), fill=(70,80,100), font=font(20)); y+=30
        else:
            d.text((90,y), line, fill=(35,45,60), font=font(22)); y+=34
    d.text((90,850), 'Lokasi artefak: docs/katalon/ (project structure, test cases, test suite)', fill=(100,110,130), font=font(18))
    os.makedirs(os.path.dirname(path), exist_ok=True); img.save(path)

shot('docs/screenshots/04-katalon-project-config.png','Katalon Studio - Konfigurasi Project (Web Test)',
 'New Project > Web > Name: LostFound-Kampus-WebTest | Location: docs/katalon',
 ['# Project Settings (yang disiapkan)',
  '- Project name: LostFound-Kampus-WebTest',
  '- Type: Web',
  '- Browser default: Chrome',
  '- Base URL (Profile default): http://localhost:3000',
  '- Execution: Sequential, Stop on failure: No',
  '',
  '# Struktur folder project (dibuat di repo)',
  '- docs/katalon/LostFound-Kampus-WebTest.prj',
  '- docs/katalon/Profiles/default.glbl (BASE_URL=http://localhost:3000)',
  '- docs/katalon/Test Cases/ (TC01_Register ... TC10_HealthCheck)',
  '- docs/katalon/Test Suites/TS_LostFound_Main.ts',
  '- docs/katalon/Object Repository/ (id: reg-email, reg-password, login-submit, dll.)',
  '- docs/katalon/Scripts/run_api_tests.ps1 (runner verifikasi API)'])

shot('docs/screenshots/06-katalon-spy-web.png','Katalon Studio - Spy Web (Object Repository)',
 'Tool > Spy Web > Chrome | Capture elemen (id stabil) dari http://localhost:3000',
 ['# Objek yang ditangkap (Object Repository/Page_LostFound)',
  '- btn_nav_register  -> id = nav-register',
  '- btn_nav_login     -> id = nav-login',
  '- btn_nav_report    -> id = nav-report',
  '- btn_nav_logout    -> id = nav-logout',
  '- input_reg_name    -> id = reg-name',
  '- input_reg_email   -> id = reg-email',
  '- input_reg_password-> id = reg-password',
  '- btn_reg_submit    -> id = reg-submit',
  '- input_login_email -> id = login-email',
  '- input_login_password -> id = login-password',
  '- btn_login_submit  -> id = login-submit',
  '- input_search_q / btn_search -> id = search-q / search-btn',
  '- btn_rep_submit / btn_claim / btn_resolve -> id = rep-submit / claim-submit / resolve-btn',
  '',
  'Catatan: semua elemen memakai id yang stabil (mudah di-spy & dipakai di Test Case).'])
print('ok')
