# Smooth re-timing: true in-between frames (optical flow) instead of repeating or skipping whole frames.
# smooth.py SRC DST OUT_FRAMES "out:src,out:src,..." (seconds)
import sys; sys.path[:0]=['../pylib','.']
import numpy as np,cv2
from wm import rd
from bow import enc
cv2.setNumThreads(4)
src,dst,N,pts=sys.argv[1],sys.argv[2],int(sys.argv[3]),[tuple(map(float,p.split(':'))) for p in sys.argv[4].split(',')]
F=rd(src); m=np.interp(np.arange(N)/24,*zip(*pts)); m0=m[0]; m=np.pad(m,12,'reflect',reflect_type='odd')
k=np.exp(-.5*(np.arange(-6,7)/1.6)**2); k/=k.sum(); s=np.convolve(m,k,'same')[12:N+12]*24; s[0]=m0*24; s=np.clip(s,0,len(F)-1)
D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); h,w=F[0].shape[:2]; yy,xx=np.mgrid[:h,:w].astype(np.float32)
g=lambda q:cv2.cvtColor(cv2.resize(q,(w//2,h//2),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
def mid(i,a):
    A,B=F[i],F[i+1]; ga,gb=g(A),g(B); f=cv2.resize(D.calc(ga,gb,None),(w,h))*2; b=cv2.resize(D.calc(gb,ga,None),(w,h))*2
    wa=cv2.remap(A,xx-a*f[...,0],yy-a*f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); wb=cv2.remap(B,xx-(1-a)*b[...,0],yy-(1-a)*b[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    df=np.abs(wa-wb).max(2); t=np.clip((cv2.blur(df,(9,9))-14)/12,0,1)[...,None]; near=wa if a<.5 else wb     # where the two disagree, trust the nearer frame
    o=(wa*(1-a)+wb*a)*(1-t)+near*t; still=(cv2.blur(np.abs(A.astype(np.float32)-B).max(2),(9,9))<3)[...,None]; return np.clip(np.where(still,A if a<.5 else B,o)+.5,0,255).astype(np.uint8)
p=enc(dst); n=0
for v in s:
    i=int(v); a=float(v-i)
    if a<.06: o=F[i]
    elif a>.94: o=F[i+1]
    else: o=mid(i,a); n+=1
    p.stdin.write(o.tobytes())
p.stdin.close(); p.wait(); print(dst,len(s),'in-between',n,'min step',np.diff(s).min().round(2),'max',np.diff(s).max().round(2),flush=True)
