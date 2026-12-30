# Bocas por sonido: python3 ../largo/bocas.py   (dentro de LNN, después de grabar las voces) -> bocas.json
# Alinea cada letra con el audio (wav2vec2 en español, Apache 2.0) y guarda qué forma de boca va en cada instante.
import os,sys,json,re,unicodedata,time,numpy as np,torch,librosa,soundfile as sf
sys.path.insert(0,os.getcwd());import guion
D=os.environ.get('ALINEA','jonatasgrosman/wav2vec2-large-xlsr-53-spanish')   # carpeta o nombre en Hugging Face
from transformers import Wav2Vec2ForCTC
def letras(s):   # (letra que se busca en el audio, forma de boca)
    s=s.lower();s=''.join(c for c in unicodedata.normalize('NFC',s) if c.isalpha() or c==' ');out=[];i=0
    while i<len(s):
        c=s[i];n=s[i+1] if i+1<len(s) else '';p=unicodedata.normalize('NFD',c)[0] if c!='ñ' else 'ñ';q=unicodedata.normalize('NFD',n)[0] if n else ''
        if c==' ':out.append((' ',' '))
        elif c=='h':pass
        elif c=='c' and n=='h':out+= [('c','Y'),('h','Y')];i+=1
        elif c=='l' and n=='l':out+=[('l','Y'),('l','Y')];i+=1
        elif c=='r' and n=='r':out+=[('r','R'),('r','R')];i+=1
        elif c in 'qg' and n=='u' and i+2<len(s) and unicodedata.normalize('NFD',s[i+2])[0] in 'ei':out+=[(c,'R'),('u','R')];i+=1
        elif p in 'aeiou':out.append((c,p.upper()))
        elif c=='y':out.append((c,'I' if n in' ' else 'Y'))
        elif c in 'mbpv':out.append((c,'M'))
        elif c=='f':out.append((c,'F'))
        elif c in 'szx' or c=='c' and q in 'ei' and q:out.append((c,'S'))
        elif c in 'lndtñ':out.append((c,'L'))
        else:out.append((c,'R'))
        i+=1
    return out
def alinea(lp,ids,blank):   # Viterbi CTC: en qué cuadro suena cada letra
    T,N=len(lp),len(ids);S=2*N+1;lab=[blank if k%2==0 else ids[k//2] for k in range(S)];d=np.full((T,S),-1e9);bk=np.zeros((T,S),int);d[0,0]=lp[0,blank];d[0,1]=lp[0,lab[1]]
    for t in range(1,T):
        for k in range(S):
            c=[(d[t-1,k],k)]
            if k:c.append((d[t-1,k-1],k-1))
            if k>1 and k%2 and lab[k]!=lab[k-2]:c.append((d[t-1,k-2],k-2))
            b=max(c);d[t,k]=b[0]+lp[t,lab[k]];bk[t,k]=b[1]
    k=S-1 if d[-1,S-1]>d[-1,S-2] else S-2;path=[]
    for t in range(T-1,-1,-1):path.append(k);k=bk[t,k]
    path=path[::-1];return [(min(t for t in range(T) if path[t]==2*i+1),max(t for t in range(T) if path[t]==2*i+1)) if (2*i+1) in path else None for i in range(N)]
if __name__=='__main__':
    t0=time.time();torch.set_num_threads(2);from huggingface_hub import hf_hub_download;voc=json.load(open(D+'/vocab.json' if os.path.isdir(D) else hf_hub_download(D,'vocab.json')));m=Wav2Vec2ForCTC.from_pretrained(D).eval();print('cargar',round(time.time()-t0,1));J={};viejo=json.load(open('bocas.json')) if os.path.exists('bocas.json') else {};BL=voc.get('<pad>',0)
    for x in guion.T:
        if len(x)==2:continue
        for n,p in enumerate(x[1]):
            f=f'{x[0]}_{n}';w,r=sf.read(f'voz/{f}.wav');firma=f'{len(w)}:{p[1]}:{round(float(np.abs(w).sum()),2)}'
            if f in viejo and viejo[f]['firma']==firma:J[f]=viejo[f];continue
            a=librosa.resample(w.astype(float),orig_sr=r,target_sr=16000);a=np.pad(a,1600);a=(a-a.mean())/(a.std()+1e-7);L=letras(p[1]);U=[(c,v) for c,v in L]
            with torch.no_grad():lp=torch.log_softmax(m(torch.tensor(a,dtype=torch.float32)[None]).logits[0],-1).numpy()
            ids=[voc.get('|' if c==' ' else c,voc.get(unicodedata.normalize('NFD',c)[0],3)) for c,v in U];A=alinea(lp,ids,BL);h=len(a)/16000/len(lp);dur=len(w)/r
            c=[(.5*(z[0]+z[1])+.5)*h-.1 if z else None for z in A]
            for i in range(len(c)):
                if c[i] is None:c[i]=(c[i-1] if i else 0)+.04
            seg=[]
            for i,(z,v) in enumerate(U):
                ini=0 if i==0 else (c[i-1]+c[i])/2;fin=dur if i==len(U)-1 else (c[i]+c[i+1])/2
                if v in 'MFSLRY' and v!=' ':ini=max(ini,c[i]-.055);fin=min(fin,c[i]+.05)
                if v==' ' and fin-ini<.14:continue
                seg.append([round(max(0,ini),3),round(min(dur,fin),3),v if v!=' ' else '_'])
            for i in range(1,len(seg)):   # sin huecos: la vocal se estira hasta la consonante
                g=seg[i][0]-seg[i-1][1]
                if g>0:
                    if seg[i-1][2] in 'AEIOU':seg[i-1][1]=seg[i][0]
                    else:seg[i][0]=seg[i-1][1]
            J[f]=dict(firma=firma,seg=seg,punt=round(float(np.mean([lp[int(min(len(lp)-1,(q+.1)/h)),d] for q,d in zip(c,ids)])),2));print(f,p[1],J[f]['punt'],' '.join(f'{s[2]}{s[0]:.2f}' for s in seg),flush=True)
    json.dump(J,open('bocas.json','w'));print('bocas en',round(time.time()-t0,1),'s')
