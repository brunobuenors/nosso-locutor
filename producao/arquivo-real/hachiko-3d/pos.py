# acabamento: ceu pintado por clima, nevoa leve no fundo, contorno fino, brilho nas luzes, nitidez
import numpy as np,cv2,math
hx=lambda c:np.array(c,'f4');G=lambda x,s:cv2.GaussianBlur(x,(0,0),s)
r=np.random.default_rng(11);_T=[np.pad(r.random((256,256)).astype('f4'),8,mode='wrap') for _ in range(7)];_T=[G(t,1.0)[8:-8,8:-8] for t in _T];_T=[(t-t.mean())/t.std() for t in _T]
def fbm(u,v,oc=7):
    s=0
    for k in range(oc):s=s+cv2.remap(_T[k],((u*2**k)%256).astype('f4'),((v*2**k)%256).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)/1.75**k
    return s
# topo, horizonte, faixa do sol, sombra nuvem (topo,base), luz nuvem (topo,base), cobertura, nevoa, brilho
P=dict(inverno=((.115,.135,.315),(.42,.27,.44),(1,.60,.36),(.17,.15,.33),(.40,.22,.36),(.62,.38,.50),(1.08,.62,.36),.16,(.62,.42,.46),.8),
manha=((.17,.42,.80),(.55,.74,.93),(.96,.90,.82),(.60,.66,.82),(.74,.76,.86),(1.0,.97,.95),(1.04,.96,.88),.05,(.80,.84,.90),.45),
verao=((.07,.33,.80),(.36,.66,.95),(.80,.92,1.0),(.58,.70,.88),(.72,.82,.94),(1.05,1.04,1.02),(1.05,1.03,1.0),.02,(.70,.84,.95),.35),
dourado=((.26,.30,.55),(.85,.56,.46),(1.05,.78,.42),(.45,.33,.48),(.70,.42,.42),(1.0,.68,.52),(1.1,.80,.50),.10,(1.0,.72,.48),.7),
outono=((.34,.36,.50),(.86,.64,.46),(1.02,.76,.46),(.46,.38,.46),(.66,.46,.42),(.96,.72,.56),(1.05,.80,.56),.14,(.90,.66,.46),.6),
noite=((.020,.035,.105),(.07,.10,.22),(.12,.15,.28),(.035,.05,.12),(.08,.10,.20),(.11,.14,.27),(.16,.18,.31),.10,(.10,.14,.26),.9),
cidade=((.020,.022,.065),(.16,.09,.20),(.26,.14,.24),(.05,.045,.10),(.16,.09,.17),(.12,.09,.19),(.30,.17,.26),.12,(.20,.13,.24),1.0),
sala=((.1,.1,.1),)*7+(.0,(.2,.2,.2),.6))
def mistura(a,b,k):return tuple((np.array(x)*(1-k)+np.array(y)*k) if not np.isscalar(x) else x*(1-k)+y*k for x,y in zip(a,b))
def acaba(fb,fa,out,c,n,u,k01,f,CAM,CD,ink=.7):
    I=lambda p:cv2.imread(p,-1)[...,2::-1].astype('f4')/65535
    b=I(fb);a=I(fa);H,W=b.shape[:2];e=W/1080;z=a[...,1]*60;nr=a[...,0];o=a[...,2];ce=(z>59.5)
    if c=='dia3':q=(k01*k01*(3-2*k01))*3;p=mistura(P['noite'],P['manha'],.5-.5*math.cos(q*math.tau));c='manha'
    else:p=P[c]
    top,hor,fx,s0,s1,l0,l1,cob,nev,br=p
    d=CAM.rotation_euler.to_matrix()@__import__('mathutils').Vector((0,0,-1));inc=math.asin(max(-1,min(1,d.z)));foc=CD.lens/36*H if H>W else CD.lens/36*W
    yy,xx=np.mgrid[0:H,0:W].astype('f4');x=(xx-W/2)/H;y=yy/H;hz=.5+math.tan(inc)*foc/H
    ms=G(ce.astype('f4'),.5)[...,None]
    if ce.any():
        az=math.atan2(-d.x,d.y);q=1/np.clip(hz+.10-y,.05,9);uu=x*q*7*(.545/max(hz,.3))+40+az*9+u*(.05 if n!='relogio' else 1.6);v=q*9+20;wx=fbm(uu*.5+7,v*.5+3,4)*.9;den=lambda du,dv:np.clip((fbm(uu+wx+du,v+wx*.5+dv)*.42+cob)*1.1,0,1.4);D=den(0,0);Lz=np.clip((D-den(.10,.75))*1.15+.34,0,1)[...,None]
        t=np.clip(y/max(hz,.05),0,1)[...,None];sk=hx(top)*(1-t)+hx(hor)*t;kk=np.clip((t-.45)/.55,0,1)**1.5;sk=sk*(1-kk)+hx(fx)*kk
        if c in('inverno','dourado','outono'):sk=sk+np.exp(-(((x+math.tan(az)*-.0)/.24)**2+((y-hz)/.16)**2))[...,None]*hx((.28,.20,.06))
        nu=(hx(s0)*(1-t)+hx(s1)*t)*(1-Lz)+(hx(l0)*(1-t)+hx(l1)*t)*Lz;al=np.clip(D*1.25,0,.94)[...,None];sk=sk*(1-al)+nu*al
        if c=='noite':g=np.random.default_rng(5);st=np.zeros((H,W),'f4');nn=420;st[(g.random(nn)*H*hz).astype(int)%H,(g.random(nn)*W).astype(int)]=g.random(nn);sk=sk+(G(st,.8*e)*6*(1-al[...,0]))[...,None]*hx((.8,.9,1))
        sk=sk*.9+G(sk.astype('f4'),5*e)*.10
        if c in('inverno','noite'):fl=np.clip((b.max(2)-.60)/.25,0,1)[...,None];sk=sk*(1-fl)+hx((.95,.93,.98) if c=='inverno' else (.62,.68,.82))*fl
        elif n in('juntos','perto','trem','fim','outono','estatua'):   # petalas/folhas por cima do ceu: cor propria
            dv=np.abs(b-np.median(b[ce],0)).max(1 if b.ndim<3 else 2);fl=np.clip((dv-.10)/.10,0,1)[...,None];sk=sk*(1-fl)+b*fl
        b=b*(1-ms)+sk*ms
    fo=((1-np.exp(-np.clip(z-16,0,40)/(85 if c not in('manha','verao') else 130)))[...,None]*(1-ms)) if c!='sala' else 0
    b=b*(1-fo)+hx(nev)*fo;S=lambda m,i,j:cv2.Sobel(m,cv2.CV_32F,i,j,ksize=3);lg=np.log(z+(1 if c!='sala' else .15))
    lz=np.hypot(S(lg,1,0),S(lg,0,1));ln=np.hypot(S(nr,1,0),S(nr,0,1));L=np.clip((lz-.09)/.22,0,1)+np.clip((ln-.45)/.7,0,1)*.75
    fx_=o[int(H*.90):int(H*.99),int(W*.05):int(W*.95)];vals,ct=np.unique(np.round(fx_,3),return_counts=True);ch=vals[ct.argmax()];L[np.abs(o-ch)<.003]*=.05
    L=np.clip(L,0,1).astype('f4');L=L/(1+5*np.clip(G(L,9*e)-.22,0,1))
    L=np.clip(G(np.clip(L,0,1).astype('f4'),.45*max(.7,e)),0,1)*np.exp(-np.clip(z-8,0,60)/22)*ink;b=b*(1-L[...,None]*.92)+hx((.05,.03,.06))*L[...,None]*.92
    if c=='cidade':   # fundo da cidade fora de foco
        b=np.clip(b,0,1).astype('f4');lb=b**2.2;w0=np.clip((z-7.5)/6,0,1);far=np.zeros_like(lb);wt=np.zeros((H,W,1),'f4')
        kr=max(3,int(15*e))|1;ker=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(kr,kr)).astype('f4');ker/=ker.sum();mk=w0[...,None];num=cv2.filter2D(lb*(mk+.001),-1,ker);den_=cv2.filter2D((mk+.001)[...,0],-1,ker)[...,None];b=(lb*(1-mk)+num/den_*mk)**(1/2.2)
    b=np.clip(b,0,1);lin=b**2.2;m=np.clip((lin.max(2)-.62)/.38,0,1)[...,None]*lin*(1-ms);bl=G(m,6*e)*.30+G(m,24*e)*.28+G(m,80*e)*.30;b=(1-(1-lin)*(1-np.clip(bl*br,0,1)))**(1/2.2)
    Y=(b@hx((.2126,.7152,.0722)))[...,None];b=Y+(b-Y)*1.08;b=b+(1-Y)**3*hx((-.012,-.004,.018))+Y**1.5*hx((.020,.006,-.020));b=np.clip(b,0,1);b=b+.22*(b*b*(3-2*b)-b);b=b+.75*(b-G(b.astype('f4'),1.1*e))+.16*(b-G(b.astype('f4'),14*e))
    vg=1-.30*np.clip((np.hypot(x/.5625*.9,(y-.5))-.34)/.45,0,1)[...,None]**1.6;cv2.imwrite(out,(np.clip(b*vg,0,1)*255+np.random.default_rng(f).random((H,W,1))).clip(0,255).astype('u1')[...,::-1])
