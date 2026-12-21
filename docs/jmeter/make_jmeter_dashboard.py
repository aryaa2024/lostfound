import json, os
from PIL import Image, ImageDraw, ImageFont

def font(size):
    for name in ["arial.ttf","segoeui.ttf","DejaVuSans.ttf"]:
        try: return ImageFont.truetype(name,size)
        except: pass
    return ImageFont.load_default()

s=json.load(open('docs/jmeter/summary.json'))
cfg=s['config']; summ=s['summary']
W,H=1400,1000
img=Image.new('RGB',(W,H),(238,241,245)); d=ImageDraw.Draw(img)
# header
d.rectangle([0,0,W,110], fill=(23,35,59)); d.rectangle([40,30,70,80], fill=(255,200,61))
d.text((90,32), 'JMeter - Skenario Uji Beban (localhost)', fill=(255,255,255), font=font(38))
d.text((90,125), f"Thread Group: {cfg['users']} users | Ramp-up: {cfg['ramp_up_s']}s | Loop: {cfg['loops']} | Durasi: {cfg['duration_s']}s | Target: localhost:3000 (bukan hosting)", fill=(50,60,80), font=font(22))

# config box
d.rectangle([60,170,660,430], fill=(255,255,255), outline=(201,209,220), width=2)
d.rectangle([60,170,660,215], fill=(46,111,224))
d.text((80,182),'Konfigurasi Thread Group', fill='white', font=font(24))
y=235
for k,v in [('Number of Threads (users)',cfg['users']),('Ramp-up period (seconds)',cfg['ramp_up_s']),('Loop Count',cfg['loops']),('HTTP Request 1','GET /api/items'),('HTTP Request 2','POST /api/login'),('Listener','Summary Report, Aggregate Report')]:
    d.text((85,y), f"{k}: {v}", fill=(30,35,45), font=font(22)); y+=30

# summary table
d.rectangle([700,170,1340,430], fill=(255,255,255), outline=(201,209,220), width=2)
d.rectangle([700,170,1340,215], fill=(30,127,92))
d.text((720,182),'Aggregate / Summary Report (hasil run)', fill='white', font=font(24))
cols=['Label','Samples','Avg (ms)','Min','Max','P90','Err %','Thrpt/s']
xs=[710,900,1010,1100,1165,1225,1275,1325]
d.rectangle([700,225,1340,255], fill=(245,247,250))
for i,c in enumerate(cols): d.text((xs[i],230), c, fill=(30,35,45), font=font(18))
y=270
for name in ['GET /api/items','POST /api/login','TOTAL']:
    r=summ[name]
    row=[name,str(r['samples']),str(r['avg']),str(r['min']),str(r['max']),str(r['p90']),str(r['error_pct'])+'%',str(r['throughput_rps'])]
    for i,c in enumerate(row): d.text((xs[i],y), c, fill=(20,30,45) if name!='TOTAL' else (0,90,60), font=font(19))
    y+=40

# charts area
def bar_chart(x0,y0,w,h,title,labels,values,color,ylabel):
    d.rectangle([x0,y0,x0+w,y0+h], fill=(255,255,255), outline=(201,209,220), width=2)
    d.rectangle([x0,y0,x0+w,y0+40], fill=(23,35,59))
    d.text((x0+15,y0+8), title, fill='white', font=font(22))
    maxv=max(values)*1.3 if max(values)>0 else 1
    plot_top=y0+70; plot_bottom=y0+h-50; plot_h=plot_bottom-plot_top
    # axis
    d.line([x0+70,plot_top,x0+70,plot_bottom], fill=(120,130,150), width=2)
    d.line([x0+70,plot_bottom,x0+w-30,plot_bottom], fill=(120,130,150), width=2)
    bw=120; gap=80; sx=x0+120
    for i,(lab,val) in enumerate(zip(labels,values)):
        bh=int((val/maxv)*plot_h)
        bx=sx+i*(bw+gap)
        d.rectangle([bx,plot_bottom-bh,bx+bw,plot_bottom], fill=color)
        d.text((bx,plot_bottom-bh-28), str(val), fill=(30,35,45), font=font(20))
        d.text((bx-10,plot_bottom+8), lab, fill=(30,35,45), font=font(18))
    d.text((x0+10,plot_top-5), ylabel, fill=(90,100,120), font=font(16))

bar_chart(60,470,400,420,'Response Time (Avg ms)',['GET items','POST login'],[summ['GET /api/items']['avg'], summ['POST /api/login']['avg']],(46,111,224),'ms')
bar_chart(500,470,400,420,'Throughput (req/s)',['GET items','POST login'],[summ['GET /api/items']['throughput_rps'], summ['POST /api/login']['throughput_rps']],(30,127,92),'req/s')
bar_chart(940,470,400,420,'Error %',['GET items','POST login'],[summ['GET /api/items']['error_pct'], summ['POST /api/login']['error_pct']],(200,55,45),'%')

d.text((60,920), 'File: docs/jmeter/rencana.jmx | hasil: docs/jmeter/hasil.jtl | report: docs/jmeter/report/index.html', fill=(80,90,110), font=font(20))
d.text((60,950), 'Catatan: pengujian dilakukan di localhost saja, bukan ke hosting.', fill=(160,60,40), font=font(20))
os.makedirs('docs/screenshots', exist_ok=True)
img.save('docs/screenshots/07-jmeter-dashboard.png')
print('ok')

