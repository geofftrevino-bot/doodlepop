# Short 48: rainbow stays behind the stilled windmill in the outro, and its foot fades out instead of ending in a flat edge
import sys; sys.path[:0]=['../pylib','.']
import cv2,numpy as np
from wm import rd,write
from wz import G
b,(hx,hy),Rr,_,ex=G[48]; P=np.load('c48/P.npy').astype(np.float32); h,w=P.shape[:2]
yy,xx=np.mgrid[:h,:w].astype(np.float32); D=np.clip((Rr+9-np.hypot(xx+b[0]-hx,yy+b[1]-hy))/6,0,1)
fd=np.clip((yy-195)/70,0,1)*np.clip((302-yy)/10,0,1)*np.clip((122-xx)/10,0,1); fd=(fd*fd*(3-2*fd))[...,None]
M=rd('c48/main_rb.mp4',b); B=np.median(M[78:106],0).astype(np.float32); B+=(P-B)*fd
write('c48/main_rb.mp4','c48/main.mp4',b,[np.clip(f+(P-f)*fd+.5,0,255).astype(np.uint8) for f in M])
C=rd('c48/tail_cm0.mp4',b).astype(np.float32)
D=np.clip((Rr+20-np.hypot(xx+b[0]-hx,yy+b[1]-hy))/9,0,1)
m=(np.abs(cv2.GaussianBlur(B-P,(0,0),2)).max(2)>5).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15))); m[300:]=0; m[105:,300:]=0; m[:30,:275]=0
m=cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))).astype(np.float32),(9,9),0)*D; m*=np.clip((112-yy)/8,0,1)*(xx>296)+(xx<=296); m=m[...,None]
for y in range(28):   # behind the cloud: carry the bands up along their slope
    d=int(round((28-y)*1.15)); B[y,d:]=B[28,:w-d]; B[y,:d]=B[28,0]
top=np.clip((44-yy)/4,0,1)*np.clip((xx-100)/12,0,1)*D; o=[]
for c in C:
    sat=cv2.cvtColor(c.astype(np.uint8),cv2.COLOR_BGR2HSV)[...,1]; cl=((sat<120)&(c[...,0]>165)).astype(np.uint8); cl[40:]=0; cl=cv2.morphologyEx(cl,cv2.MORPH_OPEN,np.ones((5,5))); cl=np.maximum.accumulate(cl[::-1],0)[::-1]
    k=cv2.GaussianBlur(cv2.dilate(cl,np.ones((5,5))).astype(np.float32),(3,3),0); mm=np.maximum(m[...,0],top)*(1-k); o.append(np.clip(c+(B-c)*mm[...,None]+.5,0,255).astype(np.uint8))
write('c48/tail_cm0.mp4','c48/tail_cm.mp4',b,o)
up=lambda q:cv2.resize(q[:310],None,fx=1.6,fy=1.6); cv2.imwrite('D48.png',np.vstack([np.hstack([up(o[t]) for t in(0,20,45)]),np.hstack([up(o[70]),up(np.clip(M[-1]+(P-M[-1])*fd+.5,0,255).astype(np.uint8)),up(o[-1])])]))
