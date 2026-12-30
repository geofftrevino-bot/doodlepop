import sys; sys.path[:0]=['../pylib','.']
import cv2,numpy as np,shutil,os
from wm import rd,write
b=(140,800,360,900); c=[]
for s,lo in(('main',100),('tail_rt',0)):
    src=f'c55/{s}_sh.mp4'
    if not os.path.exists(src): shutil.copy(f'c55/{s}.mp4',src)
    F=rd(src,b); Q=np.percentile(F[lo:],65,axis=0).astype(np.uint8); h,w=Q.shape[:2]                 # lit wall, no shadow
    m=np.zeros((h,w),np.uint8); m[50:63,120:168]=1; dk=(cv2.cvtColor(Q,cv2.COLOR_BGR2GRAY)<cv2.blur(cv2.cvtColor(Q,cv2.COLOR_BGR2GRAY),(1,15))-6).astype(np.uint8); Q=cv2.inpaint(Q,cv2.dilate(m*dk,np.ones((5,5),np.uint8)),4,cv2.INPAINT_TELEA)
    M=np.zeros((h,w),np.float32); M[22:61,20:190]=1; M[22:78,20:113]=1; M=cv2.GaussianBlur(M,(5,5),0); o=[]
    H0=cv2.cvtColor(Q,cv2.COLOR_BGR2HSV).astype(int)
    for f in F:
        H=cv2.cvtColor(f,cv2.COLOR_BGR2HSV).astype(int); red=((H[...,0]<5)|(H[...,0]>168))&(H[...,1]>75)&(H[...,2]>105); red=cv2.morphologyEx(cv2.copyMakeBorder(red.astype(np.uint8),40,40,40,40,cv2.BORDER_REPLICATE),cv2.MORPH_OPEN,np.ones((21,21)))[40:-40,40:-40]
        red=cv2.morphologyEx(red,cv2.MORPH_CLOSE,np.ones((11,11))); a=cv2.GaussianBlur(cv2.dilate(red,np.ones((7,7))).astype(np.float32),(5,5),0); al=(M*(1-a))[...,None]; o.append(np.clip(f*(1-al)+Q*al+.5,0,255).astype(np.uint8))
    write(src,f'c55/{s}.mp4',b,o); T=range(0,len(F),5) if s=='main' else range(0,len(F),9)
    c+=[cv2.putText(np.vstack([F[t],o[t]]),str(t),(3,16),0,.55,(0,0,0),2) for t in T]
c+=[c[0]*0]*(-len(c)%11); cv2.imwrite('S55c.png',np.vstack([np.hstack(c[i:i+11]) for i in range(0,len(c),11)]))
