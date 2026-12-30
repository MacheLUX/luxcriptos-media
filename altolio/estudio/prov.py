# voces provisorias (tonos) para probar tomas antes de grabar: python3 ../prov.py
import json,sys,os,numpy as np,soundfile as sf
sys.path.insert(0,os.getcwd());import guion
J={f'{x[0]}_{k}':.35+len(p[1])*.062/p[3] for x in guion.T if len(x)>2 for k,p in enumerate(x[1])}
json.dump(J,open('v.json','w'));os.makedirs('voz',exist_ok=True)
for k,d in J.items():a=np.arange(int(d*24000));sf.write(f'voz/{k}.wav',.12*np.sin(a*.05)*(np.sin(a/2500)>0),24000)
