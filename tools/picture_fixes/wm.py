import sys,os; sys.path.insert(0,os.path.abspath('../pylib'))
import numpy as np,cv2,subprocess
# hub x,y,R ; plate frame ; frames used for the sail-free plate
G={47:(542,465,240,0,range(0,32)),48:(160,498,210,0,range(48,176)),49:(646,780,95,0,range(0,68)),50:(238,692,150,0,range(0,70)),54:(972,639,172,0,range(0,190)),55:(241,610,238,0,range(0,168))}
def rd(f,b=None):
    vf=['-vf','scale=in_color_matrix=bt709:flags=bicubic+accurate_rnd+full_chroma_int'] if b is None else ['-vf',f'crop={b[2]-b[0]}:{b[3]-b[1]}:{b[0]}:{b[1]},scale=in_color_matrix=bt709:flags=bicubic+accurate_rnd+full_chroma_int']
    w,h=(1080,1920) if b is None else (b[2]-b[0],b[3]-b[1])
    d=subprocess.run(['ffmpeg','-v','error','-i',f]+vf+['-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True,check=True).stdout
    return np.frombuffer(d,np.uint8).reshape(-1,h,w,3)
def box(n):
    x,y,R,_,_=G[n]; m=R+16; e=lambda v:v&~1
    return e(max(0,x-m)),e(y-m),min(1080,e(x+m)),e(y+m)
def model(n,F,P=None):
    x,y,R,pf,cl=G[n]; b=box(n); c=(x-b[0],y-b[1]); P=F[pf] if P is None else P
    C=np.median(F[[i for i in cl if i<len(F)]],0).astype(np.uint8)
    if n==47:
        q=int(.55*len(P)); C[:q]=np.median(F[:,:q],0)
    return b,c,P,C
def run(n,f,P=None,C=None,step=1):
    x,y,R,pf,cl=G[n]; b=box(n); c=(x-b[0],y-b[1]); F=rd(f,b)[:].copy()
    if P is None: _,c,P,C=model(n,F)
    h,w=P.shape[:2]; yy,xx=np.mgrid[:h,:w]; r=np.hypot(xx-c[0],yy-c[1]); disc=(r<R+6)
    d0=cv2.GaussianBlur(np.abs(P.astype(np.int16)-C).max(2).astype(np.float32),(3,3),0); A0=((d0>26)&disc).astype(np.float32)
    A0=cv2.morphologyEx(A0,cv2.MORPH_CLOSE,np.ones((5,5)))
    s=0.5; Ps=cv2.resize(P,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); Cs=cv2.resize(C,None,fx=s,fy=s,interpolation=cv2.INTER_AREA).astype(np.float32); As=cv2.resize(A0,None,fx=s,fy=s)
    rots=[]
    for a in range(0,90,2):
        M=cv2.getRotationMatrix2D((c[0]*s,c[1]*s),-a,1); q=cv2.warpAffine(As,M,(Ps.shape[1],Ps.shape[0]))[...,None]
        rots.append(Cs*(1-q)+cv2.warpAffine(Ps,M,(Ps.shape[1],Ps.shape[0])).astype(np.float32)*q)
    F=F[::step]
    ds=cv2.resize((disc&(r>R*.35)).astype(np.uint8),(Ps.shape[1],Ps.shape[0]))>0
    out=[];ms=[];ths=[]
    for t in range(len(F)):
        fs=cv2.resize(F[t],None,fx=s,fy=s,interpolation=cv2.INTER_AREA).astype(np.float32)
        e=[np.minimum(np.abs(fs-q).max(2),60)[ds].mean() for q in rots]; k=int(np.argmin(e)); th=k*2; ths.append(th)
        best=None; 
        for a in (th-1,th,th+1):
            M=cv2.getRotationMatrix2D(c,-a,1); q=cv2.warpAffine(A0,M,(w,h))[...,None]
            m=C*(1-q)+cv2.warpAffine(P,M,(w,h),borderMode=cv2.BORDER_REPLICATE).astype(np.float32)*q
            E=np.abs(F[t]-m).max(2); v=np.minimum(E,60)[disc].mean()
            if best is None or v<best[0]: best=(v,E,m)
        E=np.minimum(best[1],np.minimum(np.abs(F[t].astype(np.float32)-P).max(2),np.abs(F[t].astype(np.float32)-C).max(2)))
        E=cv2.GaussianBlur(E.astype(np.float32),(3,3),0)
        M=cv2.getRotationMatrix2D(c,-th,1); foot=cv2.dilate(cv2.warpAffine(A0,M,(w,h)),np.ones((15,15)))>.4
        hs=cv2.cvtColor(F[t],cv2.COLOR_BGR2HSV); H,S,V=hs[...,0],hs[...,1],hs[...,2]
        if n==47: sail=((S>205)&~((H>84)&(H<101)))|((H>100)&(H<165))
        elif n==49: sail=~((H>17)&(H<34)&(V>150))
        else: sail=(S>140)|((H>100)&(H<150)&(S>60))
        fg=((E>30)&~(foot&sail)).astype(np.uint8); kk={47:25,49:27}.get(n,19); pd=40
        fgp=cv2.copyMakeBorder(fg,pd,pd,pd,pd,cv2.BORDER_REPLICATE)
        op=cv2.morphologyEx(fgp,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(kk,kk)))
        op=(cv2.dilate(op,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))&fgp)[pd:-pd,pd:-pd].copy()
        nl,lab,st,_=cv2.connectedComponentsWithStats(op); keep=np.zeros_like(op)
        big=900 if R>120 else 250
        for i in range(1,nl):
            if st[i,4]>big: keep[lab==i]=1
        if keep.any():
            keep=cv2.morphologyEx(cv2.copyMakeBorder(keep,40,40,40,40,cv2.BORDER_REPLICATE),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))[40:-40,40:-40]
            # fill holes
            inv=1-keep; nl,lab,st,_=cv2.connectedComponentsWithStats(inv.astype(np.uint8))
            for i in range(1,nl):
                if st[i,4]<4000: keep[lab==i]=1
            keep=cv2.dilate(keep,np.ones((3,3),np.uint8))
        a=cv2.GaussianBlur(keep.astype(np.float32),(5,5),0)
        if n==54:
            f=F[t].astype(np.float32); mn=f.min(2); wh=np.clip((mn-np.maximum(best[2],0).min(2)-25)/40,0,1)*np.clip((mn-120)/60,0,1); a=np.maximum(a,cv2.GaussianBlur(wh.astype(np.float32),(3,3),0))
        ed=np.clip((R+12-r)/8,0,1); al=(ed*(1-a))[...,None]
        o=F[t]*(1-al)+P*al; out.append(np.clip(o+.5,0,255).astype(np.uint8)); ms.append(a)
    return b,out,ms,ths,P,C,F
def sheet(n,name,b,out,ms,F,step=8):
    rows=[]
    for i in range(0,len(F),step):
        z=lambda q:cv2.resize(q,(170,int(170*q.shape[0]/q.shape[1])))
        rows.append(np.vstack([z(F[i]),cv2.cvtColor(z((ms[i]*255).astype(np.uint8)),cv2.COLOR_GRAY2BGR),z(out[i])]))
    rows+= [np.zeros_like(rows[0])]*(-len(rows)%12)
    cv2.imwrite(name,np.vstack([np.hstack(rows[i:i+12]) for i in range(0,len(rows),12)]))
def write(src,dst,b,out):
    F=rd(src).copy(); 
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',dst],stdin=subprocess.PIPE)
    for i,f in enumerate(F):
        if i<len(out): f[b[1]:b[3],b[0]:b[2]]=out[i]
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    n=int(sys.argv[1]); full=len(sys.argv)>2; b,out,ms,ths,P,C,F=run(n,f'c{n}/clip.mp4',step=1 if full else 8)
    np.savez(f'c{n}/plate.npz',P=P,C=C); cv2.imwrite(f'c{n}/pc.png',np.hstack([P,C])); sheet(n,f'wm{n}.png',b,out,ms,F,8 if full else 1)
    if full: write(f'c{n}/clip.mp4',f'c{n}/fixed.mp4',b,out)
