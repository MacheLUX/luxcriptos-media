import urllib.request,json,datetime as D
def kl(a,b,iv='1m'):
    o=[];
    while a<b:
        k=json.load(urllib.request.urlopen(f'https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval={iv}&limit=1000&startTime={a}&endTime={b-1}',timeout=30))
        if not k:break
        o+=[[q[0]]+[float(x) for x in q[1:6]] for q in k];a=k[-1][0]+60000
    return o
ms=lambda *a:int(D.datetime(*a,tzinfo=D.UTC).timestamp()*1000)
json.dump(kl(ms(2026,11,3,9),ms(2026,11,4,6)),open('nov3_1m.json','w'))
K=json.load(open('../btc15.json'));v=[q[5] for q in K[6913-46:6913]];print('vol ruptura',K[6913][5],'media previa',sum(v)/len(v))
R=[]
for i in range(0,len(K)-4):
    if (K[i][0]//900000)%4:continue
    c=K[i:i+4];o,h,l,z=c[0][1],max(q[2] for q in c),min(q[3] for q in c),c[-1][4];r=h-l
    if z>o and r/o>.012:
        b=(z-o)/r;u=(h-z)/r;d=(o-l)/r;R.append((abs(b-.42)+abs(u-.33)+abs(d-.25),c[0][0],D.datetime.fromtimestamp(c[0][0]/1000,D.UTC).isoformat(),o,h,l,z))
R.sort();print(R[:4]);t=R[0][1];json.dump(kl(t,t+3600000),open('hora_1m.json','w'))
