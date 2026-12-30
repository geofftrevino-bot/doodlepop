import sys,os; sys.path[:0]=[os.path.abspath('../pylib'),'.']
import numpy as np,cv2,subprocess
from wm import rd
def enc(dst): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',dst],stdin=subprocess.PIPE)
CX,CY,RO,W=590,860,735,150; T0,T1=42,72
h=560; yy,xx=np.mgrid[:h,:1080].astype(np.float32); r=np.hypot(xx-CX,yy-CY); u=(RO-r)/W
cols=np.array([[60,60,255],[40,150,255],[60,235,255],[90,215,90],[255,170,60],[235,90,150]],np.float32)
k=np.clip(u*6-.5,0,5); i=np.floor(k).astype(int); f=k-i; f=np.clip((f-.25)/.5,0,1)[...,None]; col=cols[i]*(1-f)+cols[np.minimum(i+1,5)]*f
band=np.clip(u*W/10,0,1)*np.clip((1-u)*W/10,0,1); ang=np.arctan2(CY-yy,xx-CX)  # 0 right .. pi left
def sky(f):
    p=f[:h]; hs=cv2.cvtColor(p,cv2.COLOR_BGR2HSV); H,S=hs[...,0].astype(np.float32),hs[...,1].astype(np.float32)
    m=np.clip((S-135)/60,0,1)*((H>102)&(H<119)); hard=(m>.5).astype(np.uint8)
    ns=1-hard; ns[:,:]=cv2.morphologyEx(ns,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); q=ns[270:560,:385]; ns2=ns.copy(); ns2[270:560,:385]=cv2.morphologyEx(cv2.copyMakeBorder(q,40,40,40,40,cv2.BORDER_REPLICATE),cv2.MORPH_CLOSE,np.ones((23,23),np.uint8))[40:-40,40:-40]
    # closing only where the windmill is
    keep=np.zeros_like(ns); cv2.circle(keep,(160,498),212,1,-1); ns=np.where(keep>0,ns2,ns); nl,lab,st,_=cv2.connectedComponentsWithStats(1-ns.astype(np.uint8)); big=np.isin(lab,[j for j in range(1,nl) if st[j,4]>3000])
    return cv2.GaussianBlur(big.astype(np.float32),(3,3),0)*np.clip(m*1.0,0,1)
def paint(f,p,glow=0):
    a0=.05; lead=a0+p*(np.pi-a0+.2); s=np.clip((lead-ang)/.16,0,1)*band*(.72+.1*glow); a=(s*sky(f))[...,None]; o=f.copy(); g=f[:h].astype(np.float32); o[:h]=np.clip(g*(1-a)+col*a+.5,0,255).astype(np.uint8); return o
if __name__=='__main__':
    src,dst,mode=sys.argv[1:4]; F=rd(src); p=enc(dst); o=[]
    for t,f in enumerate(F):
        if mode=='tail': q=1
        else: x=np.clip((t-T0)/(T1-T0),0,1); q=x*x*(3-2*x)
        g=np.exp(-((t-T1)/9)**2) if mode!='tail' else 0
        z=paint(f,q,g) if q>0 else f; p.stdin.write(z.tobytes())
        if t in(46,52,56,60,64,70,76,84,100,120,150,177): o.append(cv2.resize(z[:1000],(360,333)))
    p.stdin.close();p.wait(); cv2.imwrite('bow.png',np.vstack([np.hstack(o[i:i+4]) for i in range(0,len(o)//4*4,4)]))
