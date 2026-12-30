# L01 · Se perdió el control remoto. (toma, segundos)  o  (toma, [(quién, texto, subtítulos, vel, tono)], antes, después, pausa)
import json,sys,re,unicodedata,difflib,os
T=[('noche',4.2),('mano',4.6),
('nopuede',[('oscar','No... No puede ser.',['NO… NO PUEDE SER'],.85,.95)],.5,.5,0),
('grito',[('oscar','¿Dónde está el control remoto?',['¿DÓNDE ESTÁ','EL CONTROL REMOTO?'],.95,1.3)],.15,.6,0),
('vuelan',1.9),
('tv1',[('rosaura','¡Mi huevito! ¡Me robaron a mi huevito!',['¡MI HUEVITO!','¡ME ROBARON A MI HUEVITO!'],.9,1.1)],.6,.6,0),
('titulo',4.2),
('nadie',[('abiel','Que nadie... salga de esta casa.',['QUE NADIE…','SALGA DE ESTA CASA'],.9,.92)],1.5,.5,0),
('llueve',[('joel','¿Por qué? ¿Llueve?',['¿POR QUÉ? ¿LLUEVE?'],1,1)],.35,.7,0),
('culpable',[('abiel','Porque uno de ellos... es el culpable.',['PORQUE UNO DE ELLOS…','ES EL CULPABLE'],.92,.95)],.4,1.5,0),
('anota',[('mia','Yo anoto todo.',['YO ANOTO TODO'],1,1),('joel','¿Qué anotaste?',['¿QUÉ ANOTASTE?'],1,1),('mia','Un gatito.',['UN GATITO'],.9,1)],.3,.9,.45),
('i_oscar',[('oscar','Yo estaba despierto, mirando el noticiero.',['YO ESTABA DESPIERTO,','MIRANDO EL NOTICIERO'],1,1)],.9,.35,0),
('v_oscar',3.6),
('i_oscar2',[('joel','¿Y por qué tenías los ojos cerrados?',['¿Y POR QUÉ TENÍAS','LOS OJOS CERRADOS?'],1,1),('oscar','Para escuchar mejor.',['PARA ESCUCHAR MEJOR'],.9,1)],.25,.7,.5),
('i_alicia',[('alicia','Yo solamente ordené un poquito.',['YO SOLAMENTE','ORDENÉ UN POQUITO'],1,1)],.4,.35,0),
('v_alicia',3.4),
('heladera',[('mia','¿Lo guardaste en la heladera?',['¿LO GUARDASTE','EN LA HELADERA?'],1,1),('alicia','¡Ay! ¡Los anteojos de Oscar! Los busca hace un año.',['¡AY!','¡LOS ANTEOJOS DE OSCAR!','LOS BUSCA HACE UN AÑO'],1,1)],.7,.6,.4),
('i_mache',[('mache','Lo usé un segundo. Para algo importante.',['LO USÉ UN SEGUNDO','PARA ALGO IMPORTANTE'],1,1)],.4,.35,0),
('v_mache',[('mache','¡Muchas gracias, Argentina!',['¡MUCHAS GRACIAS, ARGENTINA!'],.95,1.15)],2.2,1.1,0),
('i_brisa',[('brisa','A mí no me metan.',['A MÍ NO ME METAN'],1,1)],.35,.3,0),
('v_brisa',3.0),
('i_pifi',[('pifi','Yo lo dejé divino.',['YO LO DEJÉ DIVINO'],1,1)],.35,.3,0),
('v_pifi',2.6),
('pizarra',[('abiel','Está claro. Todo está conectado.',['ESTÁ CLARO','TODO ESTÁ CONECTADO'],.95,.95)],1.7,.4,0),
('hilo',[('joel','Abiel... yo también.',['ABIEL…','YO TAMBIÉN'],.9,1)],.4,.8,0),
('camilo',[('camilo','¡Miren lo que hago!',['¡MIREN LO QUE HAGO!'],1.1,1)],.15,1.0,0),
('planta',[('oscar','¿Viste qué golazo?',['¿VISTE QUÉ GOLAZO?'],1,1),('oscar','Qué callada que estás hoy.',['QUÉ CALLADA QUE ESTÁS HOY'],.9,1)],.7,.6,1.4),
('pepe',[('pepe','¡Yo lo vi! ¡Yo lo vi!',['¡YO LO VI! ¡YO LO VI!'],1,1),('lulu','¡Yo también lo vi!',['¡YO TAMBIÉN LO VI!'],1,1)],.35,.35,.2),
('morita',[('morita','Atrás... del sillón.',['ATRÁS…','DEL SILLÓN'],.85,.95)],.9,.6,0),
('miran',2.6),
('valiente',[('mia','Andá vos, que sos el valiente.',['ANDÁ VOS,','QUE SOS EL VALIENTE'],1,1),('joel','Eso dijiste la otra vez.',['ESO DIJISTE LA OTRA VEZ'],.92,.95)],.4,.7,.5),
('cueva',[('abiel','Pelusas de cinco metros.',['PELUSAS DE CINCO METROS'],.85,.92),('joel','Y una galletita... fósil.',['Y UNA GALLETITA…','FÓSIL'],.85,.92)],1.3,.8,.9),
('sombra',[('joel','A... a... Abiel...',['A… A… ABIEL…'],.75,1.05)],1.6,.9,0),
('espero',[('claudio','Los estaba esperando.',['LOS ESTABA ESPERANDO'],.82,.88)],1.0,.8,0),
('fui',[('claudio','Sí... ¡Fui yo!',['SÍ…','¡FUI YO!'],.85,1)],.4,2.4,0),
('donde',[('joel','¿Y dónde está el control?',['¿Y DÓNDE ESTÁ','EL CONTROL?'],1,1)],.3,.35,0),
('nose',[('claudio','No sé.',['NO SÉ'],.75,1.1)],1.5,1.3,0),
('plan',[('claudio','Vine a robarlo. Era el plan perfecto.',['VINE A ROBARLO','ERA EL PLAN PERFECTO'],.95,1),('claudio','Pero ella... se acostó encima.',['PERO ELLA…','SE ACOSTÓ ENCIMA'],.9,1)],.4,.9,.35),
('correla',[('mia','¿Y por qué no la corriste?',['¿Y POR QUÉ NO LA CORRISTE?'],1,1)],.25,.3,0),
('respeto',[('claudio','No le tengo miedo. Le tengo... respeto.',['NO LE TENGO MIEDO','LE TENGO… RESPETO'],.92,1),('laisa','¿Mimo?',['¿MIMO?'],.9,1)],.4,1.7,.7),
('dosdias',[('claudio','Dos días atrapado. Mirando... la novela.',['DOS DÍAS ATRAPADO','MIRANDO… LA NOVELA'],.88,1)],.4,.5,0),
('tv2',[('rosaura','¡Huevito! ¿Dónde estás, hijo mío?',['¡HUEVITO!','¿DÓNDE ESTÁS, HIJO MÍO?'],.88,1.1)],.5,.5,0),
('grita_tv',[('claudio','¡Atrás tuyo! ¡Date vuelta, Rosaura!',['¡ATRÁS TUYO!','¡DATE VUELTA, ROSAURA!'],1,1.2)],.25,.6,0),
('frio',[('joel','¿Y el huevito... tiene frío?',['¿Y EL HUEVITO…','TIENE FRÍO?'],.9,.95),('claudio','Muchísimo.',['MUCHÍSIMO'],.75,1.15)],.6,1.0,.6),
('llegan',[('oscar','Yo no estoy llorando. Me entró una empanada en el ojo.',['YO NO ESTOY LLORANDO','ME ENTRÓ UNA EMPANADA','EN EL OJO'],.95,1)],3.0,.6,0),
('tv3',[('huevito','¿Mamá?',['¿MAMÁ?'],.9,1)],1.6,.9,0),
('abrazo',4.6),
('vuelta',[('laisa','¡Mimo, mimo, mimo!',['¡MIMO, MIMO, MIMO!'],1,1)],.4,1.9,0),
('coro',[('coro','¡Laisa!',['¡LAISAAA!'],.8,1.1)],.3,.6,0),
('duda',5.0),
('esconde',[('oscar','Acá no hay ningún control.',['ACÁ NO HAY NINGÚN CONTROL'],.9,1)],1.2,1.3,0),
('bateria',[('abiel','No... No puede ser.',['NO… NO PUEDE SER'],.85,.95)],1.6,.4,0),
('grito2',[('abiel','¿Dónde está el cargador?',['¿DÓNDE ESTÁ','EL CARGADOR?'],.92,1.15)],.15,.8,0),
('vuelan2',1.7),
('fin',[('claudio','¿Qué cargador?',['¿QUÉ CARGADOR?'],.85,.95)],1.2,2.4,0)]
def tiempos(orden=None,T=T,J=None):   # VO: inicio, fin, subtítulos, quién, toma, archivo
    J=J or json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'v.json')));S=[0];VO=[]
    for i,x in enumerate(T):
        if len(x)==2:S.append(S[-1]+x[1]);continue
        a=S[-1]+x[2]
        for k,p in enumerate(x[1]):
            f=f'{x[0]}_{k}';d=J[f];VO.append([a,a+d+.04,p[2],p[0],i,f]);a+=d+(x[4] if k<len(x[1])-1 else 0)
        S.append(a+x[3])
    return S,VO
def lim(s):return re.sub('[^a-z ]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
if __name__=='__main__':
    sys.path.insert(0,'..');from elenco import *;import soundfile as sf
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
    json.dump(J,open('v.json','w'));print('dura',round(tiempos()[0][-1],1))
