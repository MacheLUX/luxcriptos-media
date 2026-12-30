# motor de voces y tiempos de los capítulos largos
import json,sys,re,unicodedata,difflib,os
def tiempos(orden=None,T=None,J=None):   # VO: inicio, fin, subtítulos, quién, toma, archivo
    J=J or json.load(open('v.json'));S=[0];VO=[]
    for i,x in enumerate(T):
        if len(x)==2:S.append(S[-1]+x[1]);continue
        a=S[-1]+x[2]
        for k,p in enumerate(x[1]):
            f=f'{x[0]}_{k}';d=J[f];VO.append([a,a+d+.04,p[2],p[0],i,f]);a+=d+(x[4] if k<len(x[1])-1 else 0)
        S.append(a+x[3])
    return S,VO
def lim(s):return re.sub('[^a-z ]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
def graba(T):
    sys.path.insert(0,'..');import elenco;globals().update({k:v for k,v in vars(elenco).items() if k[:2]!='__'});import soundfile as sf
    from faster_whisper import WhisperModel
    W=WhisperModel('small',device='cpu',compute_type='int8');J=json.load(open('v.json')) if os.path.exists('v.json') and len(sys.argv)>1 else {}
    for x in T:
        if len(x)==2 or (len(sys.argv)>1 and x[0] not in sys.argv[1:]):continue
        for n,p in enumerate(x[1]):
            best=None
            if p[0]=='coro':
                ys=[voz(q,p[1],p[3],p[4]) for q in('oscar','alicia','joel','mia')];r=48000;ys=[librosa.resample(y,orig_sr=q,target_sr=r) for y,q in ys];m=max(map(len,ys));y=sum(np.pad(y,(0,m-len(y))) for y in ys)/2;best=(1,y,r,'coro')
            else:
                for k in range(4):   # varias tomas: queda la que mejor se entiende
                    y,r=voz(p[0],p[1],p[3]*(1+.03*(k%3-1)),p[4]*(1+.02*(k%2)));tx=' '.join(s.text for s in W.transcribe(librosa.resample(y,orig_sr=r,target_sr=16000).astype('float32'),language='es')[0]);q=difflib.SequenceMatcher(None,lim(tx),lim(p[1])).ratio()
                    if best is None or q>best[0]+.01:best=(q,y,r,tx)
                    if q>.99:break
            q,y,r,tx=best;sf.write(f'voz/{x[0]}_{n}.wav',y,r);J[f'{x[0]}_{n}']=len(y)/r;json.dump(J,open('v.json','w'));print(x[0],p[0],round(len(y)/r,2),round(q,2),tx,flush=True)
    json.dump(J,open('v.json','w'));print('dura',round(tiempos(T=T)[0][-1],1))
