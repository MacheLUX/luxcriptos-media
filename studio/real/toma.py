import cv2,numpy as np,sys,subprocess
from ai_edge_litert.interpreter import Interpreter
import glob
M=[f for f in glob.glob('/tmp/r/f/s/**/selfie_segmentation.tflite',recursive=True)][0]
it=Interpreter(M,num_threads=2);it.allocate_tensors();I=it.get_input_details()[0];O=it.get_output_details()[0]
# nombre,clip,inicio,frames,(y0,alto),desenfoque
T=[('s1','7578616',1.2,108,(60,1920)),('s2','7578620',17.5,84,(80,1920)),('s3','7578620',23.9,84,(850,900)),('s4','7578620',4.6,212,(850,900)),('s5','7578620',21.2,112,(850,900)),('s6','7578616',17.0,10,(60,1920)),('s5f','7578620',21.0,215,(80,1920))]
g=np.random.default_rng(1)
lut=np.arange(256)/255.;c=lut**1.06;c=c+.10*(c-.5)*(1-np.abs(2*c-1));LB=np.uint8(np.clip(c*1.06+.012,0,1)*255);LG=np.uint8(np.clip(c*1.0,0,1)*255);LR=np.uint8(np.clip(c*.985,0,1)*255);LU=np.dstack([LB,LG,LR]).reshape(1,256,3)
for n,cl,t0,N,(y0,h) in T:
    if len(sys.argv)>1 and n not in sys.argv[1:]:continue
    v=cv2.VideoCapture(f'/tmp/r/{cl}.mp4');v.set(cv2.CAP_PROP_POS_FRAMES,int(t0*25))
    P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x{h} -r 30 -i - -c:v libx264 -preset veryfast -crf 12 /tmp/r/{n}.mp4'.split(),stdin=subprocess.PIPE);pm=None
    yy,xx=np.mgrid[0:h,0:1080];vig=np.uint8(255*np.clip(1.02-.42*(((xx-540)/760)**2*.6+((yy-h*.52)/(h*.72))**2*.6),.3,1));vig=cv2.merge([vig]*3)
    for k in range(N):
        ok,f=v.read()
        if not ok:break
        s=cv2.resize(f,(256,256),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)/255
        it.set_tensor(I['index'],s[None]);it.invoke();m=it.get_tensor(O['index'])[0,...,0]
        pm=m if pm is None else .65*m+.35*pm
        # refinado con la propia imagen para que el borde siga pelo y hombros
        gr=cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(540,1024),interpolation=cv2.INTER_AREA).astype(np.float32)/255;q=cv2.resize(pm,(540,1024))
        r=(17,17);mi=cv2.blur(gr,r);mp=cv2.blur(q,r);a=(cv2.blur(gr*q,r)-mi*mp)/(cv2.blur(gr*gr,r)-mi*mi+1e-3);b=mp-a*mi;q=np.clip(cv2.blur(a,r)*gr+cv2.blur(b,r),0,1);q=np.clip((q-.25)/.5,0,1)
        al=np.uint8(255*cv2.resize(q,(f.shape[1],f.shape[0])))
        # la mesa y la laptop también quedan nítidas: solo se desenfoca la pantalla de atrás
        lim=1660 if cl=='7578616' else 1310;al[lim:]=255;ramp=np.linspace(0,255,60).astype(np.uint8)[:,None];al[lim-60:lim]=np.maximum(al[lim-60:lim],ramp)
        sm=cv2.resize(f,(270,512),interpolation=cv2.INTER_AREA).astype(np.float32);w=1-cv2.dilate(cv2.resize(q,(270,512)),np.ones((5,5)));w=np.clip(w,0,1)[...,None]+1e-3
        bg=cv2.GaussianBlur(sm*w,(0,0),6)/np.maximum(cv2.GaussianBlur(w[...,0],(0,0),6)[...,None],1e-4);bg=cv2.resize(np.uint8(np.clip(bg,0,255)),(f.shape[1],f.shape[0]));A=cv2.merge([al]*3)
        o=cv2.add(cv2.multiply(f,A,scale=1/255.),cv2.multiply(cv2.convertScaleAbs(bg,alpha=.92),255-A,scale=1/255.))[y0:y0+h]
        o=cv2.multiply(cv2.LUT(o,LU),vig,scale=1/255.);P.stdin.write(o.tobytes())
    P.stdin.close();P.wait();print(n,k+1)
