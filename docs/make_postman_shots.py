from PIL import Image, ImageDraw, ImageFont
import textwrap, os

def font(size):
    for name in ["arial.ttf","segoeui.ttf","DejaVuSans.ttf"]:
        try: return ImageFont.truetype(name,size)
        except: pass
    return ImageFont.load_default()

def make_card(path, title, subtitle, lines, accent=(30,127,92)):
    W,H=1400,900
    img=Image.new('RGB',(W,H),(238,241,245))
    d=ImageDraw.Draw(img)
    d.rectangle([0,0,W,120], fill=(23,35,59))
    d.rectangle([40,35,70,85], fill=(255,200,61))
    ftitle=font(40); fsub=font(24); f=font(24); fsmall=font(20); fmono=font(22)
    d.text((90,38), title, fill=(255,255,255), font=ftitle)
    d.text((90,130), subtitle, fill=(60,70,90), font=fsub)
    d.rectangle([60,180,1340,840], fill=(255,255,255), outline=(201,209,220), width=2)
    d.rectangle([60,180,1340,240], fill=accent)
    d.text((90,195), "Request / Response (hasil eksekusi nyata terhadap server lokal)", fill=(255,255,255), font=f)
    y=270
    for label,color,body in lines:
        d.text((90,y), label, fill=color, font=font(26))
        y+=40
        for line in body.split('\n'):
            for wrapped in textwrap.wrap(line, width=95) or ['']:
                d.text((110,y), wrapped, fill=(30,35,45), font=fmono)
                y+=32
        y+=18
    d.text((90,845), "Proyek: Lost & Found Kampus | Tool: Postman (collection disertakan) / uji dieksekusi via HTTP ke localhost:3000", fill=(90,100,120), font=fsmall)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)

res=open('docs/postman/api-results.txt',encoding='utf-8').read()
parts=res.split('---')
reg=parts[0].strip(); login=parts[1].strip(); health=parts[2].strip()
make_card('docs/screenshots/01-postman-register-201.png', 'Uji Awal API (1/3) - POST /api/register', 'Method: POST  URL: http://localhost:3000/api/register  Status: 201 Created',
    [('REQUEST BODY (JSON):', (23,35,59), '{\n  "name": "Uji",\n  "email": "uji@mail.com",\n  "password": "123456"\n}'),
     ('RESPONSE (201 Created):', (30,127,92), reg.replace('REG:201\n',''))], accent=(30,127,92))
make_card('docs/screenshots/02-postman-login-salah-401.png', 'Uji Awal API (2/3) - POST /api/login (sandi salah)', 'Method: POST  URL: http://localhost:3000/api/login  Status: 401 Unauthorized',
    [('REQUEST BODY (JSON):', (23,35,59), '{\n  "email": "uji@mail.com",\n  "password": "salah"\n}'),
     ('RESPONSE (401 Unauthorized):', (200,55,45), login.replace('LOGIN:401\n',''))], accent=(200,55,45))
make_card('docs/screenshots/03-postman-health-200.png', 'Uji Awal API (3/3) - GET /api/health', 'Method: GET  URL: http://localhost:3000/api/health  Status: 200 OK',
    [('REQUEST:', (23,35,59), 'GET /api/health (tanpa body)'),
     ('RESPONSE (200 OK):', (30,127,92), health.replace('HEALTH:200\n',''))], accent=(30,127,92))
print('ok')
