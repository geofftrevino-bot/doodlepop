# match the outro's colours to the main clip: fit on the shared cut frame, keep the stilled windmill as it is
import sys,os,subprocess; sys.path[:0]=[os.path.abspath('../pylib'),'.']
import numpy as np,cv2,shutil
from wm import rd
from bow import enc
from wz import G
n=int(sys.argv[1]); src=f'c{n}/tail_rt.mp4'; dst=f'c{n}/tail_cm.mp4'
T=rd(src); M=rd(f'c{n}/main.mp4')[-1]; h,w=1920,1080
D=np.zeros((h,w),np.float32); pl=None
if n in G:
    b,(hx,hy),R,_,ex=G[n]; yy,xx=np.mgrid[:h,:w]; D=np.clip((R+9-np.hypot(xx-hx,yy-hy))/6,0,1).astype(np.float32)
    for x0,y0,x1,y1 in ex: D[y0:y1,x0:x1]=1
    P=np.load(f'c{n}/P.npy').astype(np.float32); pl=np.zeros((h,w,3),np.float32)-999; pl[b[1]:b[3],b[0]:b[2]]=P
def feat(q):
    q=q/255.; r,g,b=q[...,0],q[...,1],q[...,2]; return np.stack([np.ones_like(r),r,g,b,r*r,g*g,b*b,r*g,r*b,g*b,r**3,g**3,b**3],-1)
bl=lambda q:cv2.resize(cv2.GaussianBlur(q.astype(np.float32),(0,0),5),(270,480),interpolation=cv2.INTER_AREA)
A,B=bl(T[0]),bl(M); ok=(cv2.resize(cv2.dilate((D>0).astype(np.uint8),np.ones((25,25))),(270,480))==0)&(np.abs(A-B).max(2)<45)
gm=cv2.magnitude(cv2.Sobel(A.mean(2),cv2.CV_32F,1,0),cv2.Sobel(A.mean(2),cv2.CV_32F,0,1)); ok&=gm<np.percentile(gm,75)
x=feat(A[ok]); y=(B-A)[ok]/255.; wt=np.ones(len(x)); lam=1e-3*len(x)*np.eye(13); lam[0,0]=0
for _ in range(6):
    X=x*wt[:,None]; K=np.linalg.solve(X.T@x+lam,X.T@y); e=np.abs(x@K-y).max(1)*255; wt=1/(1+(e/4)**2)
g=np.linspace(0,255,33,dtype=np.float32)
Rr,Gg,Bb=np.meshgrid(g,g,g,indexing='ij')   # r fastest in .cube
grid=np.stack([Bb,Gg,Rr],-1); L=np.clip(grid/255.+np.clip(feat(grid)@K,-.09,.09),0,1)
def app(q):   # trilinear lookup, on a half-size delta (smooth) then added at full size
    s=q.astype(np.float32)/255*32; i=np.minimum(s.astype(np.int32),31); f=s-i; d=np.zeros_like(s); LD=(L-grid/255.).astype(np.float32)*255
    for a in(0,1):
        for bb in(0,1):
            for c in(0,1):
                ww=(f[...,2] if a else 1-f[...,2])*(f[...,1] if bb else 1-f[...,1])*(f[...,0] if c else 1-f[...,0]); d+=ww[...,None]*LD[i[...,2]+a,i[...,1]+bb,i[...,0]+c]
    return d
BW=None
if n==48:   # the rainbow passes behind the windmill in the outro too
    BW=pl.copy(); BW[b[1]:b[3],b[0]:b[2]]=np.median(rd('c48/main.mp4',b)[78:106],0)
p=enc(dst); o0=None
for t,q in enumerate(T):
    hq=cv2.resize(cv2.GaussianBlur(q,(3,3),0),(540,960),interpolation=cv2.INTER_AREA); d=cv2.resize(app(hq),(w,h),interpolation=cv2.INTER_LINEAR)
    if pl is not None:
        st=(cv2.blur(np.abs(q-pl).max(2),(7,7))<7).astype(np.float32); st=cv2.GaussianBlur(cv2.morphologyEx(st,cv2.MORPH_CLOSE,np.ones((15,15))),(7,7),0)*D; d*=(1-st)[...,None]
        if BW is not None: d+=(BW-q)*st[...,None]
    o=np.clip(q+d+.5,0,255).astype(np.uint8); p.stdin.write(o.tobytes())
    if t in(0,30): (globals().__setitem__('o0' if t==0 else 'o30',o))
p.stdin.close(); p.wait()
z=lambda q:bl(q)[ok]; print(n,'gap before',np.abs(z(T[0])-z(M)).mean().round(2),(z(T[0])-z(M)).mean(0).round(1),'after',np.abs(z(o0)-z(M)).mean().round(2),(z(o0)-z(M)).mean(0).round(1),flush=True)
r=lambda q:cv2.resize(q,(270,480),interpolation=cv2.INTER_AREA); cv2.imwrite(f'CM{n}.png',np.hstack([r(M),r(T[0]),r(o0),r(o30)]))
