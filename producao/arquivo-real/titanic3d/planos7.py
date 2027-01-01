VIS={'abre':['mar','estrelas','nav','ice'],'dia':['mar','nav'],'radio':['radio'],'veloz':['mar','estrelas','nav'],'vigia':['mar','estrelas','nav','ice'],'desvia':['mar','estrelas','nav','ice'],'raspa':['mar','estrelas','nav','ice'],'raiox':['rxn'],'botes':['mar','estrelas','nav'],'regra':['mar','nav','vap'],'desce':['mar','estrelas','nav','bote28'],'perto':['mar','estrelas','vap','nav','ices','placas'],'parte':['mar','estrelas','nav','bote28'],'frio':['mar','estrelas','placas'],'socorro':['mar','vap','bote28','botesm','ices'],'todos':['mar','nav','botesm'],'fundo':['fundo','lanterna','neve_m'],'sub':['fundo','vigiaj','lanterna','neve_m'],'fim':['mar','estrelas','ices']}
sol.hide_render=False
def neve_mar(cp,u):
    g_=np.random.default_rng(77);n=3000;p=g_.uniform(-1,1,(n,3))*[46,46,24]+[15,170,18]+np.array([.25*u,.1*u,-.22*u]);d=np.linalg.norm(p-cp,axis=1);s_=g_.uniform(.012,.035,n);k_=d>7
    return pontos(p[k_],s_[k_],NVM,'nv')
def GX():
    # encosta o gelo no casco sem atravessar: ponto mais proximo fica a 0,5 m da borda
    if 'gx' not in D:D['gx']=14.6-min(v.co.x for v in D['ice'].data.vertices if v.co.z+2>-1)
    return D['gx']
def lascas(u,y):
    g_=np.random.default_rng(8);n=420;t0=g_.uniform(.6,3.2,n);w=u-t0;k_=(w>0)&(w<2.2);p=np.stack([g_.uniform(12.5,15.5,n)-g_.uniform(.5,3.2,n)*w,g_.uniform(104,132,n)+0*w+(y*0),g_.uniform(18,27,n)-4.9*w*w],1);yy=p[:,1]+0;p[:,2]=np.maximum(p[:,2],14.35);p=p[k_]
    if len(p)<1:return None
    return pontos(p,g_.uniform(.04,.20,n)[k_],GE,'lasca')
BREU=dict(sun=0,srot=(40,0,0),scol=(1,1,1),wst=.02,haze=(0,0,0),hst=0,cols=[(.02,.025,.035)]*4,expo=.6,ini=900,fim=2000,mx=0)
NT=dict(sun=.55,srot=(62,0,140),scol=(.58,.72,1),wst=.30,haze=(.040,.066,.115),hst=.30,cols=[(.045,.075,.13),(.022,.040,.080),(.010,.020,.045),(.005,.010,.026)],expo=1.15,ini=250,fim=7000,mx=.96)
TARDE=dict(sun=3.8,srot=(70,0,112),scol=(1,.74,.48),wst=.75,haze=(.62,.54,.50),hst=.62,cols=[(.86,.62,.44),(.58,.53,.53),(.26,.36,.52),(.10,.18,.34)],expo=.12,ini=300,fim=7000,mx=.95)
MANHA=dict(sun=2.8,srot=(76,0,-118),scol=(1,.70,.52),wst=.70,haze=(.60,.52,.54),hst=.55,cols=[(.80,.56,.48),(.52,.47,.54),(.24,.32,.48),(.09,.15,.29)],expo=.25,ini=200,fim=5000,mx=.95)
CLARO=dict(sun=4.2,srot=(48,0,60),scol=(1,.94,.85),wst=.85,haze=(.58,.68,.78),hst=.75,cols=[(.68,.76,.84),(.42,.56,.74),(.22,.38,.62),(.12,.22,.44)],expo=.0,ini=300,fim=7000,mx=.95)
AGUA=dict(sun=2.2,srot=(18,0,20),scol=(.35,.75,1),wst=.30,haze=(.012,.085,.14),hst=.85,cols=[(.034,.24,.40),(.034,.24,.40),(.05,.30,.46),(.08,.40,.55)],expo=1.0,ini=8,fim=150,mx=.97)
FUNDO=dict(sun=.10,srot=(20,0,20),scol=(.4,.75,1),wst=1.,haze=(.004,.022,.036),hst=.7,cols=[(.0028,.0154,.0252)]*4,expo=1.1,ini=10,fim=130,mx=.98)
def maré(u,dist=.45,cor=(.006,.020,.034),rug=.07):
    for x,e_ in D['marW']:x.inputs['W'].default_value=u*(.10+.35*min(e_*2,1.4))
    D['marB'].inputs['Distance'].default_value=dist;D['marC'].default_value=(*cor,1)
def mao(u,a=1.):return Vector((.10*math.sin(u*2.1)+.05*math.sin(u*4.7+1),.05*math.sin(u*1.7+2),.09*math.sin(u*3.3+.5)+.04*math.sin(u*6.1)))*a
def navp(J,p,yaw=0,trim=0,rol=0,est=True):
    J['raiz'].location=p;J['raiz'].rotation_euler=(trim,rol,yaw)
    for q in('proa','popa'):J[q].location=(0,0,0);J[q].rotation_euler=(0,0,0)
    if 'est' in J:J['est'].hide_render=not est
def luzes(J,f):
    forca(JL,5.*f)
    for d in J.get('dl',[]):d.energy=900*f
def prep(n):
    for g in VIS[n]:FAZ[g]()
    if 'ice' in D:D['ice'].scale=(1,1,1)
    for k,os_ in GR_.items():
        for o in os_:o.hide_render=k not in VIS[n]
def cena(n,u,d):
    k=u/d;cam.dof.use_dof=False;cam.clip_start=.1;cam.clip_end=30000;global EF;EF=[];sm=float(ss(0,1,k));cam.shift_y=0
    if 'mar' in VIS[n]:maré(u);D['mar'].visible_shadow=True
    if n=='abre':
        amb(**NT);J=D['nav'];y=11*u;navp(J,(0,y,0));luzes(J,1);D['espM'].inputs['Location'].default_value=(0,u*5.5,0);D['ice'].location=(50,238,0);D['ice'].scale=(.75,)*3;cam.lens=25;c_=Vector((118-20*sm,y+262-34*sm,20-5*sm));return olhar(c_,(16,y+70,20),0)
    if n=='dia':
        amb(**{**TARDE,'srot':(66,0,-150)});J=D['nav'];y=11*u;navp(J,(0,y,0));luzes(J,.10);maré(u,.6,(.012,.045,.060));D['espM'].inputs['Location'].default_value=(0,u*5.5,0);cam.lens=28;c_=Vector((-150+22*k,y+190-10*k,46-6*k));return olhar(c_,(0,y+16,14),0)
    if n=='radio':
        amb(**{**BREU,'wst':.12,'expo':.45});b=D['rd'].location;cam.clip_start=.02;T0=(.45,.95,1.45,2.0,2.6,3.2);PO_=((-.17,.17,.16),(.09,.20,-.10),(-.20,-.01,-.12),(.07,.02,.09),(-.12,-.18,.10),(.10,-.15,-.13))
        for i,h in enumerate(D['pap']):
            q=float(ss(0,.42,u-T0[i]));x,y,a=PO_[i];h.location=(x+(1-q)*.25,y-(1-q)*.35,.004+.0022*i+(1-q)*.38);h.rotation_euler=((1-q)*.7,(1-q)*-.4,a+(1-q)*.8)
            for o in h.children:o.hide_render=u<T0[i]
        cod=[1,0,1,1,1,0,1,0,0,1,1,1,0,1,1,1,0,1,0,0];D['tecla'].rotation_euler=(.030*cod[int(u*11)%20],0,0);cam.lens=34;c_=Vector((.02-.02*k,-.62+.05*k,1.06-.10*k));return olhar(b+c_,b+Vector((-.02,.035,0)),0)
    if n=='veloz':
        amb(**{**NT,'expo':1.3});J=D['nav'];y=11*u;navp(J,(0,y,0));luzes(J,1);D['espM'].inputs['Location'].default_value=(0,u*5.5,0);cam.lens=26;c_=Vector((30-3*k,y+158-4*k,3.6));return olhar(c_+tremor(u,.03,.3),(3,y+104,7.5),.03)
    if n=='vigia':
        amb(**{**NT,'expo':1.7,'sun':.75,'srot':(64,0,-28)});J=D['nav'];y=11*u;navp(J,(0,y,0));luzes(J,.25);D['ice'].location=(3,y+86+330-205*k**1.5,0)
        q=float(ss(1.6,2.6,u));cam.lens=27+9*q-7*float(ss(4.2,5.1,u));c_=Vector((0,y+87.5,31.6))+mao(u,1.3);al=Vector((1.2-4*(1-q),y+200,14-3*q))+Vector((mao(u*1.3+2).x*14,0,mao(u*1.2).z*12));return olhar(c_,al,.02*math.sin(u*1.9))
    if n=='desvia':
        amb(**{**NT,'expo':1.5,'sun':.6,'srot':(52,0,150)});J=D['nav'];yw=.05+.17*sm;p=Vector((-10-4*k,-70+11*u*1.6,0));navp(J,p,yw);luzes(J,1);D['espM'].inputs['Location'].default_value=(0,u*8,0);D['ice'].location=(33,118,0);cam.lens=27;c_=Vector((105-10*k,285-12*k,96-6*k));return olhar(c_,(14,62+8*k,8),0)
    if n=='raspa':
        amb(**{**NT,'expo':1.55,'sun':.75,'srot':(60,0,-60)});J=D['nav'];y=11*u;navp(J,(0,y,0));luzes(J,.8);D['ice'].location=(GX(),118+4,2);D['espM'].inputs['Location'].default_value=(0,u*5.5,0)
        tr=float(ss(.7,1.2,u))*(1-float(ss(3.0,4.2,u)));cam.lens=24;c_=Vector((3.5,y+99,17.1))+mao(u,1.0)+tremor(u,.10*tr,.6);al=Vector((22+3*k,y+113-13*k,15.5+3*k));EF.append(lambda cp,ca:lascas(u,y));return olhar(c_,al,.03*math.sin(u*2.3)*(1+tr))
    if n=='raiox':
        amb(**{**BREU,'expo':.35});J=D['rxn'];tr=-.075*float(ss(7.2,11.3,u));J['raiz'].rotation_euler=(tr,0,0);J['raiz'].location=(0,0,0);cam.lens=30
        forca(D['rxB'],.10+.9*float(ss(1.0,1.6,u))+.5*math.exp(-((u-1.7)/.35)**2));nv=[]
        for i in range(16):
            t0=(3.15+.16*i) if i<4 else (5.35+.35*(i-4)) if i<6 else 8.6+1.1*(i-6);alvo=(-1.5 if i<4 else -2.0);q=float(ss(t0,t0+1.0,u));lv=KEEL+(alvo-KEEL)*q
            if i<6:lv+=(9.0-i*.55-alvo)*float(ss(6.4,10.6,u))*q
            else:lv=KEEL+(6-(i-6)*1.2-KEEL)*float(ss(t0,t0+2.4,u))
            if lv>KEEL+.7:o=agua_comp(i,lv);EF.append(lambda cp,ca,o=o:o)
        for i,m_ in enumerate(D['rxA']):forca(m_,.75+(1.0*(.5+.5*math.sin(u*7)) if i in(4,5) and 5.3<u<7.6 else 0))
        s2=float(ss(3.4,8.0,u));a=.46-.10*k;dst=370-140*s2;al=Vector((3*s2,8+54*s2,-6));c_=al+Vector((dst*math.sin(a),dst*math.cos(a)*.75,150-52*s2));return olhar(c_,al,0)
    if n=='botes':
        amb(**{**NT,'expo':1.0,'sun':.6,'srot':(56,0,110)});J=D['nav'];navp(J,(0,0,0),trim=-.012,est=False);luzes(J,.75);cam.lens=30;c_=Vector((25-1*k,72-46*k,26.5));return olhar(c_,(12.6,72-46*k-17,20.6),0)
    if n=='regra':
        amb(**CLARO);maré(u,.6,(.010,.045,.065));J=D['nav'];navp(J,(-46,5*u,0));luzes(J,.0);V=D['vap'];navp(V,(38,40+5*u,0));D['espM'].inputs['Location'].default_value=(0,u*2.5,0);cam.lens=30;c_=Vector((74-14*k,255+5*u,52-4*k));return olhar(c_,(-12,40+5*u,12),0)
    if n=='desce':
        amb(**{**NT,'expo':1.2,'srot':(58,0,70)});J=D['nav'];navp(J,(0,0,0),trim=-.02,est=False);luzes(J,.6);z=14.8-1.75*u-.25*max(0,math.sin(u*2.6))**6;b=D['b28'];b.location=(16.9,8,z);b.rotation_euler=(.03*math.sin(u*1.3),.05*math.sin(u*1.1+1),.012*math.sin(u*.9))
        for o in D['corda']:o.hide_render=False
        q=float(ss(2.4,4.6,u));cam.clip_start=.05;cam.lens=22;c_=Vector((16.9,8-3.42,z+1.95))+mao(u,.55);al=Vector((16.0-3.2*q,8+3.5,z+1.5+5.6*q));return olhar(c_,al,.04*math.sin(u*1.2))
    if n=='perto':
        amb(**{**NT,'expo':1.45,'sun':.6,'srot':(60,0,40)});V=D['vap'];navp(V,(0,0,0),.25,est=False);J=D['nav'];navp(J,(-700,5200,0),1.2,est=False);luzes(J,1.3);cam.lens=30;c_=Vector((70-8*k,-128+8*k,24-2*k));al=Vector((-8,40,22))
        for t0,x0 in((1.2,-600),(4.2,-640)):
            w=u-t0
            if 0<w<3:
                def fog(cp,ca,w=w,x0=x0):
                    g_=np.random.default_rng(int(x0*-1));zz=330*float(ss(0,.9,w))
                    if w<.9:p=np.array([[x0,5200,zz]]);s_=9.
                    else:e=w-.9;v=g_.normal(size=(60,3));v/=np.linalg.norm(v,axis=1)[:,None];p=np.array([x0,5200,330])+v*70*(1-math.exp(-e*2.2))*g_.uniform(.7,1,(60,1))-[0,0,16*e*e];s_=8*max(.05,1-e/2.1)
                    if 'fg' not in D:D['fg']=luzmat('fogo',(1,.97,.88),14)
                    return pontos(p,s_,D['fg'],'fg')
                EF.append(fog)
        return olhar(c_,al,0)
    if n=='parte':
        amb(**{**NT,'expo':1.5,'sun':.7,'srot':(62,0,122)});J=D['nav'];t1=3.45;q1=float(ss(t1,t1+.9,u));q2=float(ss(t1+.75,d+.5,u));ap=1 if u<t1-.15 else (1 if int(u*19)%3==0 and u<t1+.35 else 0);luzes(J,ap)
        J['raiz'].location=(0,0,0);J['raiz'].rotation_euler=(0,0,0);J['est'].hide_render=True
        def peca(n_,p,a):e=Euler((a,0,0));J[n_].rotation_euler=e;J[n_].location=Vector(p)-e.to_matrix()@Vector((0,CUT,0))
        a0=-.24-.10*float(ss(0,t1,u));z0=5+3*float(ss(0,t1,u));peca('proa',(0,CUT+3*q1,z0-22*q1-70*q2),a0-.42*q1-.2*q2);peca('popa',(0,CUT-2*q1,z0-2*q1-62*q2),a0+.24*q1-.85*q2)
        b=D['b28'];b.location=(168,88+1.0*u,-.42+.10*math.sin(u*1.2));b.rotation_euler=(.03*math.sin(u*1.1),.05*math.sin(u*.9+1),1.93)
        for o in D['corda']:o.hide_render=True
        cam.clip_start=.05;cam.lens=29;fr=Vector((-math.sin(1.93),math.cos(1.93),0));c_=b.location-fr*5.6+Vector((0,0,2.75))+mao(u,.7);return olhar(c_,(0,CUT+6,29-4*k),.03*math.sin(u*1.1))
    if n=='frio':
        amb(**{**NT,'expo':1.6,'sun':.7,'srot':(62,0,-20)});maré(u,.22);cam.lens=26;return olhar(Vector((0,-16+1.2*u,2.1)),(0,20,2.6),0)
    if n=='socorro':
        amb(**MANHA);maré(u,.35,(.010,.030,.042));V=D['vap'];navp(V,(-48,262-5.2*u,0),math.pi+.16);forca(JL,2.5);D['espM'].inputs['Location'].default_value=(0,u*2.5,0);b=D['b28'];b.location=(1.5,2+.25*u,-.42+.05*math.sin(u*1.2));b.rotation_euler=(.02*math.sin(u*1.1),.03*math.sin(u*.9+1),-.35)
        for o in D['corda']:o.hide_render=True
        for i,o in enumerate(D['bm']):o.location=(1e4,1e4,-50)
        cam.lens=30;c_=Vector((9.5-1.0*k,-17+1.2*k,6.6-.5*k));return olhar(c_,(-6,24,6.2),0)
    if n=='todos':
        amb(**CLARO);maré(u,.6,(.010,.045,.065));J=D['nav'];y=7*u;navp(J,(0,y,0));luzes(J,0)
        for i,o in enumerate(D['bm']):o.location=(13.1,y+14.05-10.45*i,20.4) if i<3 else (1e4,1e4,-50);o.rotation_euler=(0,0,0)
        cam.lens=30;c_=Vector((28-1*k,y+72-16*k,28));return olhar(c_,(12.6,y+50-16*k,20.8),0)
    if n in('fundo','sub'):
        amb(**FUNDO);lz=D['lz'];cam.lens=26;D['nvm'].hide_render=True;EF.append(lambda cp,ca:neve_mar(cp,u))
        if n=='fundo':
            c_=Vector((34-10*sm,192-22*sm,15+3*sm));al=Vector((0,108,6.5));lz.location=c_+Vector((8,2,20));lz.data.energy=520000;alv=Vector((0,112,8));D['nvm'].location=(12,150,14-.25*u)
        else:
            ap=1-float(ss(4.9,6.3,u))*(1 if u>5.9 else .75+.25*math.sin(u*31));c_=Vector((21-6*sm,214-34*sm,25-9*sm))+mao(u,.35);al=Vector((0,116,9))
            M_=olhar(c_,al,.02*math.sin(u*.8));D['pv'].matrix_world=M_;D['pvl'].energy=5*ap+.05;lz.location=c_+Vector((3,-3,3));lz.data.energy=420000*max(0,ap);alv=Vector((0,118,8));D['nvm'].location=(12,170,16+.5*u);lz.rotation_euler=(lz.location-alv).to_track_quat('Z','Y').to_euler();cam.lens=25;cam.clip_start=.03;return M_
        lz.rotation_euler=(lz.location-alv).to_track_quat('Z','Y').to_euler();return olhar(c_+tremor(u,.012,.25),al,0)
    if n=='fim':
        amb(**{**NT,'expo':1.55,'cols':[(.16,.12,.15),(.050,.060,.10),(.014,.026,.056),(.006,.012,.030)],'haze':(.13,.105,.14)});maré(u,.30);cam.lens=26;return olhar(Vector((0,2*u,7)),(0,400,38),0)
exec(open(_A+'/cauda.py',encoding='utf8').read())
