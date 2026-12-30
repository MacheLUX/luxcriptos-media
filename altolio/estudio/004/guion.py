# La reposera · (toma, quién, texto, subtítulo, antes, después, vel, tono) ; sin voz: (toma, None, segundos)
T=[('clac','oscar','¡Soltame! ¡Soltame, te digo!',['¡SOLTAME!','¡SOLTAME, TE DIGO!'],.55,.3,1.05,1.1),
('gana','oscar','Es una reposera. La abro en dos segundos.',['ES UNA REPOSERA.','LA ABRO EN DOS SEGUNDOS'],.55,.35,1,1),
('manual','oscar','Paso uno: abrir. Paso dos: ¡listo!',['PASO UNO: ABRIR.','PASO DOS: ¡LISTO!'],1.35,.45,.95,1),
('jirafa','joel','¡Una jirafa!',['¡UNA JIRAFA!'],.6,.35,1,1),
('caballo','joel','¡Un caballo!',['¡UN CABALLO!'],.5,.45,1,1.03),
('gol','joel','¡Gol! ¡Golazo!',['¡GOL!','¡GOLAZO!'],.75,.4,1,1.05),
('lena','oscar','Abrite... ¡o te hago leña!',['ABRITE…','¡O TE HAGO LEÑA!'],.3,.55,.95,1),
('mache','mache','Tranquilo, Oscar. Esto es pura maña.',['TRANQUILO, OSCAR.','ESTO ES PURA MAÑA'],.35,.3,1,1),
('pelea',None,2.5),
('sang','mache','Creo que ahora la reposera soy yo.',['CREO QUE AHORA','LA REPOSERA SOY YO'],1.15,.6,.92,.95),
('idea','joel','¿Y si le piden por favor?',['¿Y SI LE PIDEN','POR FAVOR?'],.3,.35,.95,1),
('miran','oscar','¿Por favor? ¿A una reposera?',['¿POR FAVOR?','¿A UNA REPOSERA?'],.65,1.15,1,1.05),
('favor','joel','Señora reposera... ¿te abrís, por favor?',['SEÑORA REPOSERA…','¿TE ABRÍS,','POR FAVOR?'],.35,.3,.9,1),
('abre',None,2.9),
('gracias','joel','¡Gracias!',['¡GRACIAS!'],.6,.75,.9,1.05),
('traga','oscar','Por... por favor.',['POR…','POR FAVOR'],.9,.4,.85,.92),
('sienta','oscar','¡Ja! ¡Le gané!',['¡JA!','¡LE GANÉ!'],.95,.25,1,1.08),
('ultimo','joel','Faltó decir gracias.',['FALTÓ DECIR','GRACIAS'],2.0,1.0,.92,1)]
import json,sys,re,unicodedata,difflib
def tiempos():
    J=json.load(open('v.json'));S=[0];VO=[]
    for i,x in enumerate(T):
        if x[1] is None:S.append(S[-1]+x[2]);continue
        a=S[-1]+x[4];VO.append([a,a+J[i]+.04,x[3],x[1],i]);S.append(a+J[i]+x[5])
    return S,VO
def lim(s):return re.sub('[^a-z ]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
if __name__=='__main__':
    sys.path.insert(0,'..');from elenco import *;import soundfile as sf
    from faster_whisper import WhisperModel
    W=WhisperModel('small',device='cpu',compute_type='int8');J={}
    for i,x in enumerate(T):
        if not x[1]:continue
        best=None
        for k in range(5):   # varias tomas: queda la que mejor se entiende
            y,r=voz(x[1],x[2],x[6]*(1+.03*(k%3-1)),x[7]*(1+.02*(k%2)));tx=' '.join(s.text for s in W.transcribe(librosa.resample(y,orig_sr=r,target_sr=16000).astype('float32'),language='es')[0]);p=difflib.SequenceMatcher(None,lim(tx),lim(x[2])).ratio()
            if best is None or p>best[0]+.01:best=(p,y,r,tx)
        p,y,r,tx=best;sf.write(f'voz/{i}.wav',y,r);J[i]=len(y)/r;print(i,x[1],round(J[i],2),round(p,2),tx)
    json.dump([J.get(i,0) for i in range(len(T))],open('v.json','w'));print('dura',round(tiempos()[0][-1],1))
