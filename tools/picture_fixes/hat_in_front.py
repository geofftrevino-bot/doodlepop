import sys,os; sys.path[:0]=[os.path.abspath('../pylib'),'.']
import numpy as np,cv2
from wm import rd,write
b=(286,208,798,720); hx,hy,R=542-286,465-208,236
el=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))
P=np.load('c47/P.npy'); C=np.load('c47/C.npy').astype(np.float32); h,w=P.shape[:2]; yy,xx=np.mgrid[:h,:w]; r=np.hypot(xx-hx,yy-hy)
reg=np.clip((R+9-r)/6,0,1).astype(np.float32)
def mask(f):
    H=cv2.cvtColor(cv2.GaussianBlur(f,(3,3),0),cv2.COLOR_BGR2HSV).astype(int); h_,s,v=H[...,0],H[...,1],H[...,2]
    far=np.minimum(np.abs(f.astype(np.float32)-C).max(2),np.abs(f.astype(np.float32)-P).max(2))>22
    straw=(h_>=9)&(h_<=32)&(s>78)&(s<222)&far; brim=(h_>=6)&(h_<=17)&(s>150)&(v<205)&far          # sails are s>228 and bright
    a=(straw|brim).astype(np.uint8); a[:330]=0; p=40
    q=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_REPLICATE); q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,el(9)); q=cv2.morphologyEx(q,cv2.MORPH_OPEN,el(15)); q=q[p:-p,p:-p]
    j=cv2.morphologyEx(cv2.copyMakeBorder(q,60,60,0,0,cv2.BORDER_REPLICATE),cv2.MORPH_CLOSE,np.ones((61,1),np.uint8))[60:-60]
    nl,lab,st,_=cv2.connectedComponentsWithStats(j)              # keep only what reaches the bottom of the box (the hat)
    q=q&np.isin(lab,[i for i in range(1,nl) if st[i,1]+st[i,3]>=h-2 and st[i,4]>1500]).astype(np.uint8)
    top=np.where(q.any(0),q.argmax(0),h).astype(np.float32)
    g=cv2.copyMakeBorder((h-top)[None].astype(np.float32),0,0,80,80,cv2.BORDER_REPLICATE); g=cv2.morphologyEx(g,cv2.MORPH_OPEN,np.ones((1,61),np.uint8)); g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((1,35),np.uint8))[0,80:-80]; g[top>=h]=np.minimum(g[top>=h],0); top2=h-g
    t=np.pad(top2,60,mode='edge'); t=cv2.medianBlur(t[None].astype(np.float32),5)[0]; t=np.convolve(np.pad(t,3,mode='edge'),np.ones(7)/7,'valid')[60:-60]
    m=(yy>=t[None]).astype(np.uint8); m[:,top>=h]=0
    teal=((h_>83)&(h_<100)&(s>150)&(v<215)&((xx<130)|(xx>430))).astype(np.uint8)
    teal=cv2.morphologyEx(cv2.copyMakeBorder(teal,50,50,50,50,cv2.BORDER_REPLICATE),cv2.MORPH_OPEN,el(9))[50:-50,50:-50]; teal=np.maximum.accumulate(teal,0)
    return m|teal
def run(src,dst):
    F=rd(src,b); out=[];ms=[]
    for f in F:
        m=mask(f); a=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)).astype(np.float32),(3,3),0); al=(reg*(1-a))[...,None]
        out.append(np.clip(f*(1-al)+P*al+.5,0,255).astype(np.uint8)); ms.append(m)
    write(src,dst,b,out); return F,out,ms
s,d,o,step,wd=sys.argv[1:4]+[int(sys.argv[4]),9]
F,out,ms=run(s,d); c=[]
for t in range(0 if step<6 else 36,len(F),step):
    z=lambda q:cv2.resize(q[290:],(300,130)); q=F[t].copy(); cs,_=cv2.findContours(ms[t],0,2); cv2.drawContours(q,cs,-1,(255,0,255),3); q=z(q); cv2.putText(q,str(t),(3,16),0,.55,(0,0,0),2); c.append(np.vstack([q,z(out[t])]))
c+=[c[0]*0]*(-len(c)%wd); cv2.imwrite(o,np.vstack([np.hstack(c[i:i+wd]) for i in range(0,len(c),wd)]))
