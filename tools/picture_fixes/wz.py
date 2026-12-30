import sys,os; sys.path[:0]=[os.path.abspath('../pylib'),'.']
import numpy as np,cv2
from wm import rd,write
# box x0,y0,x1,y1 ; hub ; R ; plate frame ; extra still rectangles (full-frame coords)
G={47:((286,208,798,720),(542,465),236,0,[]),48:((0,272,386,724),(160,498),208,144,[]),49:((534,668,756,890),(646,780),93,0,[]),
50:((0,526,404,858),(238,692),149,0,[(0,600,150,750)]),54:((784,450,1080,826),(972,639),184,0,[]),55:((0,356,494,864),(241,610),231,0,[(0,600,90,730)])}
SEED=(40,125)
el=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))
def fgcol(n,f,x0=0,y0=0):
    hs=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); H,S,V=(hs[...,i].astype(int) for i in range(3)); h,w=H.shape; yy,xx=np.mgrid[:h,:w]
    if n==47:
        teal=(H>83)&(H<100)&(S>150)&(V<215)&((xx<130)|(xx>430)); p=50
        t=cv2.morphologyEx(cv2.copyMakeBorder(teal.astype(np.uint8),p,p,p,p,cv2.BORDER_REPLICATE),cv2.MORPH_OPEN,el(9))[p:-p,p:-p]; t=np.maximum.accumulate(t,0)
        return t|HAT.mask(f) if HAT else t
    elif n==49: a=(H>17)&(H<32)&(S>70)&(V>170); a&=(S<222)|(cv2.morphologyEx(a.astype(np.uint8),cv2.MORPH_OPEN,el(23))>0); k=25
    elif n in(48,54): a=((S<120)&(V>140)&((H<12)|(H>165)|(S<28))); a&=((xx>230)&(yy>70)) if n==48 else (xx<75); k=15
    else: a=((H<8)|(H>167))&(S>40)&(S<165)&(V>120)&((yy>150) if n==50 else (xx>395)); k=15
    a=a.astype(np.uint8); p=50; q=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_REPLICATE)
    o=cv2.morphologyEx(cv2.morphologyEx(q,cv2.MORPH_CLOSE,el(5)),cv2.MORPH_OPEN,el(k)); o=(cv2.dilate(o,el(7))&cv2.morphologyEx(q,cv2.MORPH_CLOSE,el(5)))
    o=cv2.morphologyEx(o,cv2.MORPH_CLOSE,el(7 if n==49 else 25)); o=o[p:-p,p:-p]
    if n==49:
        nl,lab=cv2.connectedComponents(o); ok=np.unique(lab[-1]); o=(np.isin(lab,ok[ok>0])).astype(np.uint8); nl,lab=cv2.connectedComponents(1-o); top=np.unique(np.r_[lab[0],lab[:40,-1]]); o=(~np.isin(lab,top)|(o>0)).astype(np.uint8)
    if n==50: o=np.maximum.accumulate(o,0)     # everything below the character's outline belongs to it
    if n in(48,54,55):
        r=np.maximum.accumulate(o,1 if n!=54 else 1) if n!=54 else np.maximum.accumulate(o[:,::-1],1)[:,::-1]; o=r
    return o
class Hat:
    def __init__(z,P,C,c,R):
        h,w=P.shape[:2]; yy,xx=np.mgrid[:h,:w]; z.d=np.hypot(xx-c[0],yy-c[1])<R+8; z.P=P.astype(np.float32); z.C=C.astype(np.float32); z.c=c
        A=((np.abs(z.P-z.C).max(2)>26)&z.d).astype(np.float32); z.A=cv2.morphologyEx(A,cv2.MORPH_CLOSE,np.ones((5,5))); z.R=[z.rot(a) for a in range(0,90,2)]
    def rot(z,a):
        h,w=z.A.shape; M=cv2.getRotationMatrix2D(z.c,-a,1); q=cv2.warpAffine(z.A,M,(w,h))[...,None]; return z.C*(1-q)+cv2.warpAffine(z.P,M,(w,h),borderMode=cv2.BORDER_REPLICATE)*q
    def mask(z,f):
        f=f.astype(np.float32); s=(slice(20,300,3),slice(None,None,3)); e=lambda r:np.minimum(np.abs(f[s]-r[s]).max(2),60).mean(); k=min(range(45),key=lambda i:e(z.R[i])); m=min([z.rot(2*k+d) for d in (-1.5,-1,-.5,0,.5,1,1.5)],key=e)
        E=np.minimum(np.minimum(np.abs(f-m).max(2),np.abs(f-z.P).max(2)),np.abs(f-z.C).max(2)); a=(cv2.GaussianBlur(E,(3,3),0)>32).astype(np.uint8); a[:300]=0; H=cv2.cvtColor(f.astype(np.uint8),cv2.COLOR_BGR2HSV); a[((H[...,0]>28)&(H[...,0]<165)&(H[...,1]>90))|((H[...,1]>232)&(H[...,2]>200))]=0
        a=cv2.copyMakeBorder(a,40,40,40,40,cv2.BORDER_REPLICATE); a=cv2.morphologyEx(cv2.morphologyEx(a,cv2.MORPH_OPEN,el(13)),cv2.MORPH_CLOSE,el(21))[40:-40,40:-40]; h,w=a.shape
        top=np.where(a.any(0),h-a.argmax(0),0).astype(np.float32)[None]
        k=np.ones((1,111),np.uint8); q=cv2.copyMakeBorder(top,0,0,120,120,cv2.BORDER_REPLICATE); q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((1,41),np.uint8)); q=cv2.morphologyEx(q,cv2.MORPH_OPEN,k); q=np.minimum(q,cv2.morphologyEx(q,cv2.MORPH_OPEN,k)); q=cv2.GaussianBlur(q,(15,1),0)[:,120:-120]
        o=(np.arange(h)[:,None]>=h-q).astype(np.uint8); o[:,q[0]<3]=0; return o
HAT=None
def plate(n,F):
    b,(hx,hy),R,pf,_=G[n]; m=np.stack([fgcol(n,f) for f in F[::4]]); A=F[::4].astype(np.float32); A[m>0]=np.nan
    import warnings; warnings.simplefilter('ignore'); C=np.nanmedian(A,0); P=F[pf].copy(); pm=cv2.dilate(fgcol(n,P),el(7))>0; ok=pm&~np.isnan(C).any(2)
    P[ok]=C[ok].astype(np.uint8); return P
def run(n,F,P,step=1):
    b,(hx,hy),R,_,ex=G[n]; h,w=P.shape[:2]; yy,xx=np.mgrid[:h,:w]; r=np.hypot(xx-hx+b[0],yy-hy+b[1]); reg=np.clip((R+9-r)/6,0,1).astype(np.float32)
    for x0,y0,x1,y1 in ex:
        q=np.zeros((h,w),np.float32); q[y0-b[1]:y1-b[1],x0-b[0]:x1-b[0]]=1; q=cv2.blur(cv2.copyMakeBorder(q,8,8,8,8,cv2.BORDER_REPLICATE),(9,9))[8:-8,8:-8]; reg=np.maximum(reg,q)
    out=[];ms=[]
    lo,hi=SEED
    for t,f in zip(range(0,len(F),step),F[::step]):
        a=cv2.GaussianBlur(cv2.dilate(fgcol(n,f),np.ones((3,3),np.uint8)).astype(np.float32),(5,5),0)
        if n==54:
            if lo<=t<=hi:
                mn=f.min(2).astype(np.float32); S=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)[...,1]; wh=np.clip((mn-np.maximum(P.min(2),50)-30)/50,0,1)*(S<125); tw=(np.abs(xx-hx+b[0])<130)&(yy-hy+b[1]>-20)&(yy-hy+b[1]<115)
                w8=(wh>.35).astype(np.uint8); hd=cv2.morphologyEx(w8,cv2.MORPH_OPEN,el(9)); hd[tw]=cv2.morphologyEx(w8,cv2.MORPH_OPEN,el(25))[tw]
                big=cv2.dilate(hd,el(13)); st=cv2.dilate(hd,el(81))*(~tw); a=np.maximum(a,cv2.GaussianBlur((wh*np.maximum(big,st)).astype(np.float32),(3,3),0))
        al=(reg*(1-a))[...,None]; out.append(np.clip(f*(1-al)+P*al+.5,0,255).astype(np.uint8)); ms.append(a)
    return out,ms
def sheet(name,F,ms,out):
    c=[]
    for f,m,o in zip(F,ms,out):
        z=lambda q:cv2.resize(q,(158,int(158*q.shape[0]/q.shape[1]))); c.append(np.vstack([z(f),cv2.cvtColor(z((m*255).astype(np.uint8)),cv2.COLOR_GRAY2BGR),z(o)]))
    c+=[np.zeros_like(c[0])]*(-len(c)%12); cv2.imwrite(name,np.vstack([np.hstack(c[i:i+12]) for i in range(0,len(c),12)]))
if __name__=='__main__':
    n=int(sys.argv[1]); src=sys.argv[2]; dst=sys.argv[3] if len(sys.argv)>3 else None; b=G[n][0]; F=rd(src,b)
    pp=f'c{n}/P.npy'
    if src.endswith('clip.mp4'): P=plate(n,F); np.save(pp,P); cv2.imwrite(f'c{n}/P.png',P)
    else: P=np.load(pp); SEED=(1,0)
    if n==47:
        if src.endswith('clip.mp4'):
            C=np.median(F[:32],0); C[:290]=np.median(F[:,:290],0); np.save('c47/C.npy',C)
        else: C=np.load('c47/C.npy')
        HAT=Hat(P,C,(542-b[0],465-b[1]),236)
    st=1 if dst else 8; out,ms=run(n,F,P,st)
    k=8 if dst else 1; sheet(f'wz{n}.png',F[::8],ms[::k],out[::k])
    if dst: write(src,dst,b,out)
