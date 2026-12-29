import sys; sys.path[:0]=['../pylib','.']
import cv2,numpy as np
from wm import rd,write
def sh(o,L,s,w):
    c=[cv2.resize(q,None,fx=s,fy=s,interpolation=cv2.INTER_AREA) for q in L]; c+=[c[0]*0]*(-len(c)%w); cv2.imwrite(o,np.vstack([np.hstack(c[i:i+w]) for i in range(0,len(c),w)]))
def p55(src,lo):
    b=(260,860,520,1020); F=rd(f'c55/{src}_b4.mp4',b); ref=np.median(F[lo:],0).astype(np.float32); h,w=ref.shape[:2]
    x0,x1,y0,y1=325-b[0],395-b[0],902-b[1],988-b[1]; S=60
    M=np.zeros((h,w),np.float32); M[y0:y1,x0:x1]=1; M=cv2.GaussianBlur(M,(9,9),0)[...,None]
    r2=ref.copy(); m1=np.zeros((h,w),np.float32); m1[:,105:137]=1; m1=cv2.GaussianBlur(m1,(7,7),0)[...,None]; r2=r2*(1-m1)+np.roll(ref,-42,1)*m1; m2=np.zeros((h,w),np.float32); m2[:,:107]=1; m2=cv2.GaussianBlur(m2,(7,7),0)[...,None]; sh_=r2*(1-m2)+np.roll(r2,-S,1)*m2; out=[]
    for f in F:
        d=np.abs(cv2.GaussianBlur(f.astype(np.float32),(3,3),0)-cv2.GaussianBlur(ref,(3,3),0)).max(2); H=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); red=((H[...,0]<5)|(H[...,0]>174))&(H[...,1]>170)&(H[...,2]>110); red=cv2.morphologyEx(cv2.copyMakeBorder(red.astype(np.uint8),60,60,60,60,cv2.BORDER_REPLICATE),cv2.MORPH_OPEN,np.ones((51,51)))[60:-60,60:-60]>0; a=((d>40)|red).astype(np.uint8)
        a=cv2.morphologyEx(cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5))),cv2.MORPH_CLOSE,np.ones((9,9))); a=cv2.GaussianBlur(cv2.dilate(a,np.ones((5,5))).astype(np.float32),(5,5),0)[...,None]
        al=M*(1-a); out.append(np.clip(f*(1-al)+sh_*al+.5,0,255).astype(np.uint8))
    write(f'c55/{src}_b4.mp4',f'c55/{src}.mp4',b,out); return out
W=sys.argv[1]
if W=='55':
  A=p55('main',100); B=p55('tail_rt',20)
  sh('H55b.png',[A[i] for i in list(range(4,12))+list(range(24,34,2))+list(range(44,74,2))+[90,130,166]]+[B[i] for i in range(0,len(B),10)],1.3,8); sys.exit()
b=(640,300,1080,760); F=rd('c54/main_b4.mp4',b).copy(); Q=np.median(F[52:60],0).astype(np.float32); Q2=np.median(F[100:],0).astype(np.float32); h,w=Q.shape[:2]; yy,xx=np.mgrid[:h,:w]
mn=lambda q:q.min(2).astype(np.float32)
f=F[76].astype(np.float32); a=np.clip((mn(f)-mn(Q2)-14)/(235-mn(Q2)).clip(60),0,1)
g=a.copy(); g[230:]=0; g[:78]=0; a[:, :70]=0; nl,lb,st,_=cv2.connectedComponentsWithStats((g>.08).astype(np.uint8)); g[np.isin(lb,[i for i in range(nl) if st[i,4]<250])]=0; g[:, :100]=0; d=np.clip((mn(f)-mn(Q)-14)/(235-mn(Q)).clip(60),0,1); d[:200]=0; d[430:]=0; d[:,190:]=0; d[:,:20]=0
cv2.imwrite('spr.png',np.hstack([g*255,d*255]))
fade=np.clip((452-yy)/40,0,1).astype(np.float32); left=np.clip((yy-105)/20,0,1).astype(np.float32)
vy=[14,20,26,31,35,38,40,42,43,44,45,46,46,46,46,46]
o=[]
for t in range(61,76):
    k=76-t; dy=sum(vy[:k]); al=(fade*left)[...,None]; base=F[t]*(1-al)+Q*al
    m=lambda s,x,y,bl:cv2.blur(cv2.warpAffine(s,np.float32([[1,0,x],[0,1,y]]),(w,h)),(1,bl))
    s=np.maximum(m(g,11*k,dy,1+2*min(4,k//2)),m(d,16*k,14*k+k*k*.7,1+2*min(3,k//3)))*fade
    s=s[...,None]; F[t]=np.clip(base*(1-s)+np.float32([255,250,248])*s,0,255).astype(np.uint8)
write('c54/main_b4.mp4','c54/main.mp4',b,list(F)); sh('H54b.png',list(F[64:80]),1.1,6)
