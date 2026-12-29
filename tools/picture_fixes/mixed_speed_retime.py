# Short 51 main: whole source frames wherever he moves fast; in-betweens only while the wings are nearly still
import sys; sys.path[:0]=['../pylib','.']
import cv2,numpy as np
from wm import rd
from bow import enc
cv2.setNumThreads(4); F=rd('c51/clip3.mp4').copy(); T=rd('c51/tail_rt.mp4')[0]; h,w=F[0].shape[:2]; yy,xx=np.mgrid[:h,:w].astype(np.float32)
F[:,:,:7]=F[:,:,7:14][:,:,::-1]; F[:,:,-7:]=F[:,:,-14:-7][:,:,::-1]      # Veo left dark lines on both side edges
D=cv2.DISOpticalFlow_create(2); g=lambda q:cv2.cvtColor(cv2.resize(q,(w//2,h//2),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY); fl=lambda a,b:cv2.resize(D.calc(g(a),g(b),None),(w,h))*2
wp=lambda q,f,a:cv2.remap(q,xx-a*f[...,0],yy-a*f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def at(v):
    i=int(v); a=float(v-i)
    if a<.05: return F[i]
    if a>.95: return F[i+1]
    A,B=F[i],F[i+1]; x,y=wp(A,fl(A,B),a).astype(np.float32),wp(B,fl(B,A),1-a).astype(np.float32); t=np.clip((cv2.blur(np.abs(x-y).max(2),(9,9))-14)/12,0,1)[...,None]
    return np.clip((x*(1-a)+y*a)*(1-t)+(x if a<.5 else y)*t+.5,0,255).astype(np.uint8)
slow=list(np.linspace(44,56,19)[:-1]); M=list(range(44))+slow+list(range(56,86))+[87]+list(range(89,108,2))+list(range(108,161))
O=[at(v) for v in M]; A=F[160]; f=fl(A,T); s=np.hypot(f[...,0],f[...,1]); m=np.zeros((h,w),np.float32); m[420:1130,240:860]=1; f*=cv2.GaussianBlur(m,(0,0),25)[...,None]; print('head shift px',np.percentile(s[500:1100,300:800],[50,95]).round(1))
O+=[wp(A,f,a) for a in (.1,.35,.65,.9,1.)]
p=enc('c51/main.mp4'); [p.stdin.write(q.tobytes()) for q in O]; p.stdin.close(); p.wait(); k=lambda v:min(range(len(M)),key=lambda i:abs(M[i]-v))/24
print('frames',len(O),{v:round(k(v),2) for v in (36,52,58,70,74,84,94,102,114,119,124,155,158)})
