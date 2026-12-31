# Short 68: take the pink knot off Sprocket's head. Sky/field from the first second, skin edge copied from the clean columns beside it.
import sys; sys.path[:0]=['../pylib','.']
import numpy as np,cv2
from wm import rd
from bow import enc
M=rd('k68/main_locked.mp4');T=rd('k68/tail_locked.mp4'); F=np.concatenate([M,T]); nM=len(M)
def pk(q):
    f=q.astype(np.float32); b,G,r=f[...,0],f[...,1],f[...,2]; return cv2.dilate(((r-G>18)&(r>110)&(abs(b-G)<60)).astype(np.uint8),np.ones((13,13)))
P=np.median(M[0:24],0).astype(np.float32); Y0,Y1,X0,X1=780,960,380,700      # his ears are in the first second: use other moments there
st=M[list(range(0,64,3))][:,Y0:Y1,X0:X1].astype(np.float32); bad=np.stack([pk(q) for q in st.astype(np.uint8)])>0; bad|=(np.arange(len(bad))*3>=44)[:,None,None]&False
st[bad]=np.nan; import warnings; warnings.simplefilter('ignore'); pm=np.nanmedian(st,0); hole=np.isnan(pm[...,0]); pm=np.nan_to_num(pm).astype(np.uint8)
print('never clear',int(hole.sum())); pm=cv2.inpaint(pm,hole.astype(np.uint8),5,cv2.INPAINT_TELEA); P[Y0:Y1,X0:X1]=pm; cv2.imwrite('plate68.png',P[680:980,330:700].astype(np.uint8))
EX={29:(522,612,0,[(495,927),(520,923),(545,922),(570,923),(600,928),(630,937)]),30:(518,602,0,[(480,926),(500,920),(530,916),(560,917),(590,922),(620,930),(635,935)]),
31:(500,602,1,[(463,917),(480,913),(510,909),(540,907),(570,907),(600,911),(625,919)]),32:(484,578,1,[(441,911),(455,904),(475,897),(500,893),(530,891),(560,893),(590,897),(615,900),(635,908)]),
33:(462,566,1,[(425,897),(450,887),(470,881),(500,877),(540,876),(570,879),(590,880),(615,884),(640,893)])}
K={34:(436,545,[(560,865),(600,872)]),35:(431,538,[(555,860),(600,865),(620,872)]),36:(428,530,[(555,859),(600,862),(630,872)]),38:(434,541,[(560,860),(600,864),(640,878)]),40:(442,549,[(570,860),(610,864),(650,880)]),42:(446,553,[(575,845),(610,850),(650,865)]),44:(448,556,[(580,826),(615,831),(645,842)]),46:(456,557,[(580,818),(615,823),(645,835)]),48:(456,558,[(580,818),(615,823),(645,835)]),52:(459,562,[(585,817),(620,822),(650,834)]),56:(460,566,[(590,816),(625,822),(650,832)]),60:(456,563,[(585,815),(620,821),(650,835)]),62:(450,556,[(575,815),(610,820),(640,832)]),63:(447,561,[(575,817),(610,821),(635,832)]),64:(447,556,[(565,817),(600,821)]),65:(441,552,[(560,816),(590,820)]),66:(435,546,[(548,815),(560,815.5)]),67:(431,537,[]),68:(428,535,[]),69:(426,533,[]),70:(426,537,[]),71:(438,552,[]),72:(463,576,[]),73:(484,600,[]),74:(492,603,[]),75:(492,605,[]),76:(497,605,[]),77:(501,607,[]),78:(501,608,[])}
def key(t):
    if t in K: return K[t]
    a=max(k for k in K if k<t); b=min(k for k in K if k>t); w=(t-a)/(b-a); A,B=K[a],K[b]
    return (A[0]*(1-w)+B[0]*w,A[1]*(1-w)+B[1]*w,[tuple(np.array(p)*(1-w)+np.array(q)*w) for p,q in zip(A[2],B[2])])
g=lambda q:cv2.GaussianBlur(q,(0,0),1)
tm=F[84][708:775,498:606]; pos=None
def outline(q,x0,x1,ya,yb):
    f=g(q[ya:yb,x0:x1]).astype(np.float32); b,G,r=f[...,0],f[...,1],f[...,2]; m=(r>185)&(r-G>28)&(abs(b-G)<45)|((r>120)&(r-G>45)&(abs(b-G)<30))
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3))); y=np.where(m.any(0),m.argmax(0)+ya,np.nan); return y
def fix(t):
    global pos
    q=F[t].copy()
    if t<29: return q,None
    ex=None
    if t in EX: a,b,anc,ex=EX[t]
    elif t<=78: a,b,anc=key(t)
    else:
        c=pos or (498,708); s=q[max(0,c[1]-45):c[1]+112,c[0]-45:c[0]+155]; r=cv2.matchTemplate(s,tm,cv2.TM_CCOEFF_NORMED); _,v,_,l=cv2.minMaxLoc(r); pos=(c[0]-45+l[0],max(0,c[1]-45)+l[1]); a,b,anc=pos[0]+1,pos[0]+109,[]
    a,b=int(round(a)),int(round(b)); ya=690
    if t<74: ya=790
    yp=740 if t<74 else 690
    L=np.arange(a-60,a-2); yl=outline(q,L[0],L[-1]+1,ya,980); X=list(L[~np.isnan(yl)]); Y=list(yl[~np.isnan(yl)])
    # keep only the head, not the left ear: walk away from the knot while the line keeps falling smoothly
    XX,YY=[],[]
    for x,y in sorted(zip(X,Y),reverse=True):
        if YY and (abs(y-YY[-1])>4 or y<YY[-1]-1.5): break
        XX.append(x);YY.append(y)
    if ex: XX=[p[0] for p in ex]; YY=[p[1] for p in ex]
    elif anc: XX+=[p[0] for p in anc for _ in range(6)]; YY+=[p[1] for p in anc for _ in range(6)]
    else:
        Rr=np.arange(b+3,b+45); yr=outline(q,Rr[0],Rr[-1]+1,ya,980); last=None
        for x,y in zip(Rr,yr):
            if np.isnan(y) or (last is not None and (abs(y-last)>4 or y<last-1.5)): break
            XX.append(x);YY.append(y);last=y
    cf=np.polyfit(np.array(XX)-540.,YY,2 if t in(64,65,66) else 3); xs=np.arange(a-14,b+(34 if anc else 15)); cy=np.polyval(cf,xs-540.)
    D=(20 if t<31 else 36 if t<34 else 26); U=6; dep=np.arange(-U,D+1).astype(np.float32); src=q.astype(np.float32)
    def prof(cols,noskyfix=False):
        o=[]
        for x in cols:
            y=np.polyval(cf,x-540.)+dep; o.append(cv2.remap(src,np.full((len(y),1),x,np.float32),y[:,None].astype(np.float32),cv2.INTER_LINEAR)[:,0])
        return np.median(o,0)
    pl=prof(range(a-18,a-5)); pr=pl if anc else prof(range(b+6,b+18))
    H,W=q.shape[:2]; out=src.copy()
    for i,x in enumerate(xs):
        s=np.clip((x-a)/(b-a),0,1); w=np.clip(min((x-(a-14))/12,((b+14)-x)/12),0,1)
        yy=np.arange(yp,int(cy[i])+D); d=yy-cy[i]; col=src[yy,x]
        if anc: w=(np.clip((x-(a-14))/12,0,1)*np.where(d<0,np.clip((b+2-.55*np.minimum(d,0)-x)/2.5,0,1),np.clip((b+8-x)/8,0,1)))[:,None]
        elif w<=0: continue
        pf=pl*(1-s)+pr*s
        # colour of the skin follows this column's own skin deeper down
        y2=min(H-1,int(cy[i])+D); off=src[y2:y2+4,max(0,x-2):x+3].mean((0,1))-pf[-1]
        skin=np.stack([np.interp(d,dep,pf[:,c]) for c in range(3)],1)+off
        al=np.clip(d+.8,0,1)[:,None]                                 # head edge
        new=P[yy,x]*(1-al)+skin*al; keep=np.clip((d-(D-9))/9,0,1)[:,None]; new=new*(1-keep)+col*keep
        out[yy,x]=col*(1-w)+new*w
    # only above the head line where the knot reaches; soften the join down the columns
    r=out[ya:980,a-16:b+16]; bl=cv2.GaussianBlur(r,(0,0),1.0); yy=np.arange(ya,980)[:,None]; band=np.zeros(r.shape[:2],np.float32)
    band[(yy>np.polyval(cf,np.arange(a-16,b+16)-540.)+4)&(yy<np.polyval(cf,np.arange(a-16,b+16)-540.)+D)]=1; band=cv2.GaussianBlur(band,(0,0),2)[...,None]
    out[ya:980,a-16:b+16]=r*(1-band)+bl*band
    return np.clip(out+.5,0,255).astype(np.uint8),(a,b,cy)
RM=rd('c68/clip.mp4')[:nM]; RT=rd('c68/tail.mp4')[:len(T)]; RAW=np.concatenate([RM,RT])
def pig(q):
    f=g(q).astype(np.float32); b,G,r=f[...,0],f[...,1],f[...,2]; m=((r>150)&(r-G>25)&(abs(b-G)<50)&(G>62)).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5))); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9))); n,l,st,_=cv2.connectedComponentsWithStats(m); o=np.zeros_like(m)
    for i in range(1,n):
        if (l[-1]==i).any() and st[i,4]>400: o[l==i]=1
    return np.maximum.accumulate(o,0)
def sail(t):
    q=F[t]
    if t<73: return
    x0,x1,y0,y1=330,480,650,800; R=RAW[t][y0:y1,x0:x1].astype(np.float32); m=pig(RAW[t][y0:y1,x0:x1]); L=q[y0:y1,x0:x1].astype(np.float32)
    c=cv2.erode(m,np.ones((9,9)))>0; d=np.abs(L-R).max(2); c&=d<25
    if c.sum()>200: R=R+np.median((L-R)[c],0)
    a=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))).astype(np.float32),(0,0),.9)[...,None]; n=P[y0:y1,x0:x1]*(1-a)+R*a
    w=np.ones(m.shape,np.float32); k=14; ra=np.linspace(0,1,k); w[:,:k]*=ra; w[:,-k:]*=ra[::-1]; w[:k]*=ra[:,None]; w[-k:]*=ra[::-1][:,None]; w=w[...,None]
    q[y0:y1,x0:x1]=np.clip(L*(1-w)+n*w+.5,0,255).astype(np.uint8)
F.setflags(write=True); [sail(t) for t in range(len(F))]
res=[fix(t) for t in range(len(F))]
for n,A in (('main',res[:nM]),('tail',res[nM:])):
    p=enc(f'k68/{n}_use.mp4'); [p.stdin.write(q.tobytes()) for q,_ in A]; p.stdin.close(); p.wait()
def sh(ts,o):
    c=[]
    for t in ts: z=cv2.resize(res[t][0][680:940,330:700],None,fx=1.3,fy=1.3); cv2.putText(z,str(t),(4,24),0,.8,(0,0,255),2); c.append(z)
    c+=[c[0]*0]*(-len(c)%5); cv2.imwrite(o,np.vstack([np.hstack(c[i:i+5]) for i in range(0,len(c),5)]))
sh(list(range(28,48))+[50,54,58,60,62],'B1.png'); sh(list(range(63,83))+[90,96,120,150,173],'B2.png'); sh([174+i for i in range(0,75,3)],'B3.png')
np.save('k68/ab.npy',np.array([(r[1][0],r[1][1]) if r[1] else (0,0) for r in res]))
