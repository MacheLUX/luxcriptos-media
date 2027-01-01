# Reel con música a partir de reels/ID.json: {"id","musica":3,"tapa":segundo de la tapa,"escenas":[{"s":3, …ver escenas.html}]}
#   python3 docentes/estudio/oscuro/reel.py ID [hoja]   → docentes/video/ID.mp4  (hoja: sólo un cuadro por escena, para revisar)
import json,sys,os,subprocess as sp,shutil
A=os.path.dirname(os.path.abspath(__file__));E=os.path.dirname(A);D=os.path.dirname(E);i=sys.argv[1];hoja=len(sys.argv)>2;C=json.load(open(f'{A}/reels/{i}.json'))
T=f'{E}/tmp/{i}';shutil.rmtree(T,ignore_errors=True);os.makedirs(T+'/c')
for k in range(3):   # a veces Chrome se cierra solo: se reintenta
    if sp.run(['node',A+'/cuadros.mjs',f'{A}/reels/{i}.json',T+'/c']+(['hoja'] if hoja else [])).returncode==0:break
else:sys.exit('No se pudieron sacar los cuadros')
if hoja:sys.exit(sp.run(f"montage {T}/c/*.jpg -tile {len(C['escenas'])}x1 -geometry 430x+4+0 {T}/hoja.jpg",shell=True).returncode)
t,a=[],0
for e in C['escenas']:b=a+e.get('s',3);t.append({'a':a,'b':b});a=b
json.dump(t,open(T+'/t.json','w'));json.dump({'id':i,'musica':C.get('musica',3)},open(T+'/m.json','w'));sp.run(['python3',E+'/musica.py',T+'/m.json'],check=True)
open(T+'/l.txt','w').write(''.join(f"file '{T}/c/{f}'\n" for f in sorted(os.listdir(T+'/c'))))
sp.run(['ffmpeg','-v','error','-y','-r','30','-f','concat','-safe','0','-i',T+'/l.txt','-i',T+'/a.wav','-vf','format=yuv420p','-af','loudnorm=I=-15:TP=-1.5','-c:v','libx264','-preset','veryfast','-crf','20','-r','30','-c:a','aac','-b:a','160k','-ar','44100','-shortest','-movflags','+faststart',f'{D}/video/{i}.mp4'],check=True)
print('✓',i,a,'s',os.path.getsize(f'{D}/video/{i}.mp4')//1024,'KB');shutil.rmtree(T)
