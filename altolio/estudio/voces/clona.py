# Graba un episodio con las voces diseñadas: python3 clona.py L02 [tomas]   (corre desde altolio/estudio)
import sys,os,json,time,torch,numpy as np,soundfile as sf,librosa,difflib
V=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,V);E=os.path.abspath(sys.argv[1]);os.chdir(E);sys.path.insert(0,E);sel=sys.argv[2:]
import guion;from gui import lim
from disena import P
from qwen_tts import Qwen3TTSModel
from faster_whisper import WhisperModel
torch.set_num_threads(2)
CFG=json.load(open(V+'/elegidas.json'))
m=Qwen3TTSModel.from_pretrained(os.environ.get('QWEN','Qwen/Qwen3-TTS-12Hz-0.6B-Base'),device_map='cpu',dtype=torch.bfloat16)
W=WhisperModel('small',device='cpu',compute_type='int8')
FAC={'joel':1.07,'mia':1.16,'uma':1.2,'alicia':.96,'mache':.9,'belen':.96,'brisa':.87,'pifi':.86,'abiel':1.14,'ale':.93,'rocio':.98,'theo':1.03}  # tamaño de voz: cambia tono y timbre juntos, sin vocoder
AL={'pepe':'loro','lulu':'loro','morita':'loro'};PR={}
def prompt(q):
    k=AL.get(q,q)
    if k not in PR:PR[k]=m.create_voice_clone_prompt(ref_audio=f'{V}/ref/{k}_{CFG.get(k,0)}.wav',ref_text=P[k][1])
    return PR[k]
def recorta(x,r):
    a=np.abs(x);e=np.convolve(a,np.ones(int(.02*r))/int(.02*r),'same');k=np.where(e>.025*e.max())[0];x=x[max(0,k[0]-int(.03*r)):k[-1]+int(.09*r)];n=int(.012*r);x[:n]*=np.linspace(0,1,n);x[-n*3:]*=np.linspace(1,0,n*3);return x/np.sqrt(np.mean(x[np.abs(x)>.02*np.abs(x).max()]**2))*.14
os.makedirs('voz',exist_ok=True);J=json.load(open('v2.json')) if os.path.exists('v2.json') else {}
for x in guion.T:
    if len(x)==2 or (sel and x[0] not in sel):continue
    for n,p in enumerate(x[1]):
        f=f'{x[0]}_{n}'
        if f in J and not sel:continue
        best=None;esp=.5+len(p[1])*.075
        for k in range(4):
            torch.manual_seed(100+k*13+n);t=time.time()
            w,r=m.generate_voice_clone(text=p[1],language='Spanish',voice_clone_prompt=prompt(p[0]),max_new_tokens=int(12.5*(esp*2+2.5)),temperature=.85+.05*k);y=recorta(librosa.resample(w[0].astype(float),orig_sr=int(r*FAC.get(p[0],1)),target_sr=r) if p[0] in FAC else w[0].astype(float),r)
            tx=' '.join(s.text for s in W.transcribe(librosa.resample(y,orig_sr=r,target_sr=16000).astype('float32'),language='es')[0]);q=difflib.SequenceMatcher(None,lim(tx).split() and lim(tx),lim(p[1])).ratio()-max(0,len(y)/r-esp*1.7)*.15
            if best is None or q>best[0]+.01:best=(q,y,r,tx)
            if q>.93:break
        q,y,r,tx=best;v=p[3]
        if p[0]=='lulu':y=librosa.effects.pitch_shift(y,sr=r,n_steps=2.5)
        if v<.72:y=librosa.effects.time_stretch(y,rate=max(.6,v))
        sf.write(f'voz/{f}.wav',y,r);J[f]=len(y)/r;json.dump(J,open('v2.json','w'));print(f,p[0],round(len(y)/r,2),round(q,2),tx,'|',k+1,round(time.time()-t),'s',flush=True)
json.dump({**json.load(open('v.json')),**J},open('v.json','w'));print('dura',round(guion.tiempos(T=guion.T)[0][-1],1))
