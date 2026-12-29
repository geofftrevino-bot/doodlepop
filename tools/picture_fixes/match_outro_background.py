# second colour pass: correct each still background area (straw, hay, grass) to the main clip's last frame
import sys,os,shutil; sys.path[:0]=['../pylib','.']
import cv2,numpy as np
from wm import rd
from bow import enc
cv2.setNumThreads(4); n=int(sys.argv[1]); a,b=f'c{n}/tail_cm1.mp4',f'c{n}/tail_cm.mp4'
if not os.path.exists(a) or '--fresh' in sys.argv: shutil.copy(b,a)
T=rd(a); M=rd(f'c{n}/main.mp4')[-1]; W,H=360,640
sm=lambda q:cv2.resize(q,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32); bl=lambda q,s:cv2.GaussianBlur(q,(0,0),s)
S=np.stack([bl(sm(q),1.5) for q in T]); P=np.median(S[::3],0)
if n==47: P[300:410,0:75]=S[0][300:410,0:75]
near=np.abs(S-P).max(3)<12; fr=near.mean(0)
if n==47: fr[300:410,0:75]=1 
#     # P: the outro's own background
m,t0=bl(sm(M),1.5),S[0]; d=bl(sm(M),4)-bl(sm(T[0]),4); e=np.abs(d).max(2)
ok=((e<32)&(np.abs(t0-P).max(2)<12)&(fr>.5)).astype(np.float32); ok=cv2.erode(ok,np.ones((3,3)))
# areas of like colour share a correction, so a tree never tints the sky beside it
num=np.zeros_like(d); den=np.zeros((H,W),np.float32); hsv=cv2.cvtColor(np.clip(P,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); cls=(hsv[...,0]//12)*(hsv[...,1]>60)+(hsv[...,1]<=60)*20
cls=cv2.medianBlur(cls.astype(np.uint8),5); D=np.zeros_like(d); wt=np.zeros((H,W),np.float32)
for c in np.unique(cls):
    k=((cls==c)*ok).astype(np.float32); g=bl(k,7); v=bl(d*k[...,None],7)/np.maximum(g,1e-3)[...,None]; s=bl((cls==c).astype(np.float32),1.2); r=np.clip(g/.08,0,1); D+=v*(s*r)[...,None]; wt+=s
D/=np.maximum(wt,1e-3)[...,None]; D=np.clip(D,-28,28); keep=np.clip((fr-.3)/.2,0,1)
p=enc(b); Z=[]
for i,q in enumerate(T):
    w=np.clip((20-np.abs(S[i]-P).max(2))/10,0,1); w=bl(cv2.erode(w,np.ones((3,3))),1)*keep
    o=np.clip(q+cv2.resize(D*w[...,None],(1080,1920),interpolation=cv2.INTER_LINEAR)+.5,0,255).astype(np.uint8); p.stdin.write(o.tobytes())
    if i in(0,30): Z.append(o)
p.stdin.close(); p.wait(); r=lambda q:cv2.resize(q,(324,576),interpolation=cv2.INTER_AREA); cv2.imwrite(f'BG{n}.png',np.hstack([r(M),r(T[0]),r(Z[0]),r(Z[1])])); print(n,'max shift',np.abs(D).max().round(1),flush=True)
