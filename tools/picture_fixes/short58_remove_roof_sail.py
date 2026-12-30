# paint out the sail Veo grew on 58's barn roof: plate = main clip median; keep the ear (thick shape joined to the left edge)
import sys; sys.path[:0]=['../pylib','.']
import numpy as np,cv2
from wm import rd
from bow import enc
M=rd('k58/main_locked.mp4'); T=rd('k58/tail_locked.mp4'); x0,y0,x1,y1=700,360,1080,660
P=np.median(np.stack([M[i][y0:y1,x0:x1] for i in range(0,180,4)]),0).astype(np.float32)
p=enc('k58/tail_fix.mp4'); el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2); S=[]
for t,f in enumerate(T):
    f=f.copy(); c=f[y0:y1,x0:x1].astype(np.float32); d=(np.abs(cv2.blur(c,(3,3))-cv2.blur(P,(3,3))).max(2)>22)&(cv2.blur(c,(3,3))[...,2]>178); d=d.astype(np.uint8)
    o=cv2.morphologyEx(cv2.copyMakeBorder(d,0,0,60,0,cv2.BORDER_REPLICATE),cv2.MORPH_OPEN,el(24))[:,60:]; n,l=cv2.connectedComponents(o); ids=set(np.unique(l[:,:60]))-{0}
    k=cv2.dilate(np.isin(l,list(ids)).astype(np.uint8),el(3)).astype(np.float32); k[:,:150]=1; k=cv2.GaussianBlur(k,(0,0),1.5)[...,None]
    f[y0:y1,x0:x1]=np.clip(c*k+P*(1-k)+.5,0,255).astype(np.uint8); p.stdin.write(f.tobytes())
    if t in (28,32,40,48,52,56,60,64,68,72,76,80): S.append(f[y0:y1-60,x0:x1-60])
p.stdin.close(); p.wait(); cv2.imwrite('q58.png',cv2.resize(np.vstack([np.hstack(S[:6]),np.hstack(S[6:12])]),None,fx=1,fy=1,interpolation=cv2.INTER_AREA))
