# 63 outro: remove the yellow screwdriver Veo added behind the belt; scenery from the main clip with his arm up
import sys; sys.path[:0]=['../pylib','.']
import numpy as np,cv2
from wm import rd
from bow import enc
M=rd('k63/main_locked.mp4'); T=rd('k63/tail_fix.mp4'); P=np.median(np.stack([M[i] for i in range(24,61,3)]),0).astype(np.float32); p=enc('k63/tail_tool.mp4'); S=[]; x0,x1,y0,y1=85,185,1120,1300
for t,f in enumerate(T):
    c=f[y0:y1,x0:x1]; h=cv2.cvtColor(cv2.GaussianBlur(c,(3,3),0),cv2.COLOR_BGR2HSV); y=((h[...,0]>=15)&(h[...,0]<=32)&(h[...,1]>130)&(h[...,2]>110)).astype(np.uint8)
    if 5<=t<=21:
        e=((h[...,0]>=9)&(h[...,0]<=32)&(h[...,1]>120)&(h[...,2]>85)); e[98:]=0; e[:,72:]=0; e[70:,60:]=0; y|=e.astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(y); k=np.zeros_like(y); 
    for i in range(1,n):
        if st[i,4]>(25 if t<22 else 60) and t>3: k[l==i]=1
    if k.any():
        ys,xs=np.where(k); b=ys.max(); cx=int(np.median(xs[ys>b-12])); cv2.line(k,(cx,b),(cx+5,min(b+45,y1-y0-1)),1,9)       # the shank below the handle
        k=cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
        arm=((h[...,0]<12)|(h[...,0]>165))&(h[...,2]<120)&(h[...,1]<150)
        w=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.5)[...,None]; f=f.copy(); f[y0:y1,x0:x1]=np.clip(c*(1-w)+P[y0:y1,x0:x1]*w+.5,0,255).astype(np.uint8)
    p.stdin.write(f.tobytes())
    if t in (6,8,11,12,13,14,15,16,17,18,19,20): S.append(f[1090:1340,40:340])
p.stdin.close(); p.wait(); cv2.imwrite('y63.png',np.vstack([np.hstack(S[:6]),np.hstack(S[6:])]))
