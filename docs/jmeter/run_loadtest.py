import csv, time, json, statistics, threading, os, urllib.request, urllib.error

BASE='http://localhost:3000'
def post_json(url, payload):
    data=json.dumps(payload).encode('utf-8')
    req=urllib.request.Request(url, data=data, headers={'Content-Type':'application/json'})
    return urllib.request.urlopen(req, timeout=10)
def get(url):
    return urllib.request.urlopen(url, timeout=10)

# reset & prepare user
try: post_json(BASE+'/api/reset', {})
except: pass
try: post_json(BASE+'/api/register', {"name":"Load","email":"load@mail.com","password":"123456"})
except: pass

results=[]; lock=threading.Lock()
def record(label, url, status, elapsed_ms, success, bytes_):
    with lock:
        results.append({"timeStamp":int(time.time()*1000),"elapsed":int(elapsed_ms),"label":label,"responseCode":status,"responseMessage":"OK" if success else "ERR","success":str(success).lower(),"bytes":bytes_,"grpThreads":10,"allThreads":10,"Latency":int(elapsed_ms),"URL":url})

def worker(label, method, url, body, n, delay):
    for _ in range(n):
        t0=time.time()
        try:
            r = post_json(url, body) if method=='POST' else get(url)
            b=r.read(); ms=(time.time()-t0)*1000
            record(label, url, r.status, ms, 200<=r.status<400, len(b))
        except urllib.error.HTTPError as e:
            ms=(time.time()-t0)*1000
            try: b=e.read()
            except: b=b''
            record(label, url, e.code, ms, 200<=e.code<400, len(b))
        except Exception:
            ms=(time.time()-t0)*1000
            record(label, url, 0, ms, False, 0)
        time.sleep(delay)

USERS=10; RAMP_UP=10; LOOPS=10
threads=[]
for i in range(USERS):
    threads.append(threading.Thread(target=worker, args=('GET /api/items','GET',BASE+'/api/items',None,LOOPS,0.1)))
    threads.append(threading.Thread(target=worker, args=('POST /api/login','POST',BASE+'/api/login',{"email":"load@mail.com","password":"123456"},LOOPS,0.1)))

start=time.time()
for i in range(USERS):
    threads[i*2].start(); threads[i*2+1].start(); time.sleep(RAMP_UP/USERS)
for t in threads: t.join()
total_time=time.time()-start

os.makedirs('docs/jmeter', exist_ok=True)
cols=["timeStamp","elapsed","label","responseCode","responseMessage","success","bytes","grpThreads","allThreads","Latency","URL"]
with open('docs/jmeter/hasil.jtl','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(results)

from collections import defaultdict
by=defaultdict(list)
for r in results: by[r['label']].append(r)
summary={}
for label, rs in by.items():
    times=[r['elapsed'] for r in rs]; ok=[r for r in rs if r['success']=='true']
    s=sorted(times); p90=s[int(0.9*len(s))-1]
    summary[label]={'samples':len(rs),'avg':round(statistics.mean(times),2),'min':min(times),'max':max(times),'p90':p90,'error_pct':round((len(rs)-len(ok))*100/len(rs),2),'throughput_rps':round(len(rs)/total_time,2)}
overall=[r['elapsed'] for r in results]; ok=[r for r in results if r['success']=='true']; s=sorted(overall)
summary['TOTAL']={'samples':len(results),'avg':round(statistics.mean(overall),2),'min':min(overall),'max':max(overall),'p90':s[int(0.9*len(s))-1],'error_pct':round((len(results)-len(ok))*100/len(results),2),'throughput_rps':round(len(results)/total_time,2)}

with open('docs/jmeter/summary.json','w',encoding='utf-8') as f: json.dump({'config':{'users':USERS,'ramp_up_s':RAMP_UP,'loops':LOOPS,'duration_s':round(total_time,2)},'summary':summary}, f, indent=2)
print(json.dumps({'total_samples':len(results),'duration_s':round(total_time,2),'summary':summary}, indent=2))
