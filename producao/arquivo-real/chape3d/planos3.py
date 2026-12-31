VIS={'abre':['av'],'raiox':['rx'],'alerta':['painel'],'cidade':['av','cidade'],'espera':['av','av2','cidade'],'motores':['av'],'cabine':['cabine'],'plana':['av','serra'],'zero':['painel'],'resgate':['serra','resg'],'aurora':['serra'],'velas':['campo','velas'],'relatorio':['mesa3'],'taca':['taca'],'estadio':['campo','velas']}
BREU=dict(sun=0,srot=(40,0,0),scol=(1,1,1),wst=.02,haze=(0,0,0),hst=0,cols=[(.02,.025,.035)]*4,expo=.6,ini=900,fim=2000,mx=0)
def nuv(L_,cp,ca,al0=1,perto=(14,40)):
    p,tm,al,se=L_;dc=np.linalg.norm(p-cp,axis=1);al=al*ss(*perto,dc)*al0;k=al>.01;p,tm,al,se,dc=p[k],tm[k],al[k],se[k],dc[k]
    if not len(p):return None
    o=np.argsort(-dc);return nuvem_malha('nu',NU,p[o],tm[o],np.stack([se[o],al[o],al[o]*0,al[o]*0+1],1),None,ca)
def aviao(J,p,rot,u,giro=1,nav=True,jan=1):
    J['raiz'].location=p;J['raiz'].rotation_euler=rot
    for i,h in enumerate(J['fan']):h.rotation_euler=(0,u*23*giro+i,0) if not isinstance(giro,(list,tuple)) else (0,giro[i],0)
    if 'nav' in J:
        for i,(o,m_) in enumerate(J['nav']):o.hide_render=not nav or (i==3 and (u*1.1)%1>.18)
        forca(JAN_,2.4*jan)
        for o in J['jan']:o.data.materials[0]=JAN_ if jan>.02 else ESJ
def prep(n):
    for g in VIS[n]:FAZ[g]()
    for k,os_ in GR_.items():
        for o in os_:o.hide_render=k not in VIS[n]
def cena(n,u,d):
    k=u/d;cam.dof.use_dof=False;cam.clip_start=.1;cam.clip_end=20000;global EF;EF=[]
    if n=='abre':
        amb(**CREP);aviao(D['av'],(0,0,300),(.02,.03*math.sin(u*.7),0),u);cam.lens=30;c_=Vector((31-5*k,37-13*k,308-2*k))
        g_=np.random.default_rng(2);N_=420;p=np.stack([g_.uniform(-420,140,N_),(g_.uniform(-500,300,N_)-u*26),g_.uniform(255,280,N_)],1);EF.append(lambda cp,ca:nuv((p,g_.uniform(22,52,N_),g_.uniform(.5,.95,N_),g_.random(N_)),cp,ca,1,(30,70)));return olhar(c_+tremor(u,.02),(0,0,299.2),0)
    if n=='raiox':
        amb(**BREU);J=D['rx'];J['raiz'].location=(0,0,0);J['raiz'].rotation_euler=(0,0,0);cam.lens=30;a=1.05-.75*k;c_=Vector((44*math.sin(a),44*math.cos(a)*.9,27-5*k));forca(COMB,.62+.16*math.sin(u*2.4));return olhar(c_,(0,-.8,-1.5),0)
    if n in('alerta','zero'):
        amb(**{**BREU,'expo':.75 if n=='alerta' else .6});b=D['pn'].location;liga=(u*1.6)%1<.58 or n=='zero';forca(D['al'],1.0 if liga else .03);D['pa'].energy=1.5 if liga else .03;q=0.0
        g_=np.random.default_rng(4)
        for i,h in enumerate(D['ag']):
            co=i%4;li=i//4   # criacao: coluna i, linha j
        for i in range(4):
            for j in range(3):
                h=D['ag'][i*3+j];alvo_=(206+3*math.sin(i*2) if n=='alerta' else 220.) if j==1 else ((110+6*math.sin(i)+1.2*math.sin(u*5+i)) if n=='alerta' else 220.) if j==0 else (40+10*i+1.0*math.sin(u*3+i) if n=='alerta' else 218.)
                if n=='zero':alvo_=alvo_-(120*(1-float(ss(.1,1.5,u-.12*i))) if j!=1 else 14*(1-float(ss(0,.8,u))))
                h.rotation_euler=(0,-math.radians(alvo_),0)
        cam.dof.use_dof=True;cam.dof.aperture_fstop=2.8;cam.clip_start=.02
        if n=='alerta':c_=Vector((-.16+.12*k,-1.15+.22*k,.40));al=Vector((0,.03,.235))
        else:c_=Vector((.13-.12*k,-.86+.12*k,.09));al=Vector((0,.03,.10))
        cam.lens=38;cam.dof.focus_distance=(al-c_).length;return olhar(b+c_+tremor(u,.003,.4),b+al,0)
    if n=='cidade':
        amb(**{**NOITE,'expo':.9});aviao(D['av'],(0,40*u,0),(.0,.02,0),u);cam.lens=30;c_=Vector((-29+4*k,40*u-29+5*k,20-1*k));g_=np.random.default_rng(6);N_=26;p=np.stack([g_.uniform(-300,300,N_),g_.uniform(100,900,N_),g_.uniform(-240,-110,N_)],1);EF.append(lambda cp,ca:nuv((p,g_.uniform(50,110,N_),g_.uniform(.25,.5,N_),g_.random(N_)),cp,ca,1,(80,160)));return olhar(c_+tremor(u,.012),(2,40*u+10,-3.5),.03)
    if n=='espera':
        amb(**{**NOITE,'expo':.95});a=.5+u*.17;p=Vector((120*math.cos(a)-105,120*math.sin(a)-60,0));aviao(D['av'],p,(0,-.38,a),u);aviao(D['av2'],(40-14*u,330-30*u,-46-2*u),(-.05,0,2.7),u);cam.lens=30;c_=p+Vector((25-3*k,-33,15));return olhar(c_+tremor(u,.012),p+Vector((-2.0,6,-1.6)),-.05)
    if n=='motores':
        amb(**{**NOITE,'expo':1.15,'srot':(50,0,150)});J=D['av'];fan=[]
        # ordem de criacao dos fans: esq interno, esq externo, dir interno, dir externo
        for i in range(4):
            t0=(.35,.75,2.6,3.0)[[2,3,0,1][i]]*d/6.5;w0=21.;w=u if u<t0 else t0+(1-math.exp(-(u-t0)*1.15))/1.15;fan.append(w0*w+i)
        aviao(J,(0,0,0),(.02+.03*k,.04*math.sin(u*1.3),0),u,fan);cam.lens=34;c_=Vector((10.6-1.3*k,11.8-1.4*k,.9+.5*k));g_=np.random.default_rng(9);N_=60;p=np.stack([g_.uniform(-160,60,N_),g_.uniform(-260,30,N_)-u*30,g_.uniform(-46,-8,N_)],1);EF.append(lambda cp,ca:nuv((p,g_.uniform(16,34,N_),g_.uniform(.3,.7,N_),g_.random(N_)),cp,ca,1,(24,60)));return olhar(c_+tremor(u,.012),(4.6,2.6,.55),.02)
    if n=='cabine':
        t0=d*.38;pi_=1 if u<t0 else (1 if (u-t0)<.55 and int((u-t0)*17)%3==1 else 0);amb(**{**BREU,'expo':.55+1.0*float(ss(t0,t0+.8,u))});forca(D['lf'],4.5*pi_);forca(D['le'],7)
        for l_ in D['li']:l_.energy=15*pi_+.05
        D['az'].energy=0 if pi_ else 70
        b=D['cb'].location;cam.lens=22;return olhar(b+Vector((0,-9.4+.7*k,.50))+tremor(u,.012,.5),b+Vector((0,4,-.10)),.015*math.sin(u*2))
    if n=='plana':
        amb(**{**NOITE,'expo':1.25,'mx':.93,'fim':620,'srot':(56,0,-120)});p=Vector((SX+30-6*k,-250+34*u,112-6.2*u));aviao(D['av'],p,(-.09,.10*math.sin(u*.8+.4),.02),u,.12,False,0);cam.lens=32;c_=p+Vector((30-4*k,-44+8*k,13));g_=np.random.default_rng(14);N_=170;q=np.stack([SX+g_.uniform(-260,260,N_),g_.uniform(-150,190,N_),g_.uniform(-8,46,N_)],1);EF.append(lambda cp,ca:nuv((q,g_.uniform(26,58,N_),g_.uniform(.35,.8,N_),g_.random(N_)),cp,ca,.75+.25*k,(34,80)));return olhar(c_+tremor(u,.03,.4),p+Vector((-1,18,-6)),.02)
    if n in('resgate','aurora'):
        if n=='resgate':
            amb(**{**NOITE,'expo':1.55,'sun':2.4,'srot':(38,0,-70),'wst':.30,'ini':6,'fim':80,'mx':.94,'haze':(.10,.14,.21),'hst':.34})
            for i,(J,h,o,l_) in enumerate(D['rs']):
                x=(-4.4,-1.5,1.9,4.9,-3.0,3.6)[i]+.15*math.sin(u+i);y=(1.5,5.5,2.8,7.0,10.5,12.0)[i]+.55*u*(1 if i%2 else .7);p=Vector((SX+x,y,TS1(x,y)-.05));J['raiz'].location=p;J['raiz'].rotation_euler=(0,0,(.18,-.1,.1,-.2,.05,.12)[i]);anda(J,u*3.6+i*1.7,.26);J['ombroD'].rotation_euler=(1.05,0,0);J['cotD'].rotation_euler=(.35,0,0)
                a=.35*math.sin(u*.9+i*2.1)+(-.5,.45,-.35,.6,.3,-.6)[i];dr=Vector((math.sin(a),math.cos(a),-.05+.08*math.sin(u*.7+i)));h.location=p+Vector((.22,.55,1.38));h.rotation_quaternion=(-dr).to_track_quat('Z','Y')
            cam.lens=28;c_=Vector((SX+.4-.5*k,-7.2+.9*k,0));c_.z=TS1(c_.x-SX,c_.y)+2.6;D['fil'].location=(SX-9,-9,TS1(-9,-9)+13);D['fil'].rotation_euler=(Vector((-9,-9,13))-Vector((0,7,1))).to_track_quat('Z','Y').to_euler();g_=np.random.default_rng(16);N_=60;q=np.stack([SX+g_.uniform(-22,22,N_)+u*.5,g_.uniform(3,46,N_),np.zeros(N_)],1);q[:,2]=TS(q[:,0]-SX,q[:,1])+g_.uniform(.5,7,N_);EF.append(lambda cp,ca:nuv((q,g_.uniform(4,9,N_),g_.uniform(.20,.5,N_),g_.random(N_)),cp,ca,1,(5,13)));return olhar(c_+tremor(u,.02,.3),(SX,9,TS1(0,9)+1.9),0)
        amb(**{**AURO,'ini':60,'fim':520});cam.lens=28;c_=Vector((SX+70-16*k,-190+14*k,58+8*k));g_=np.random.default_rng(18);N_=230;q=np.stack([SX+g_.uniform(-330,330,N_)+u*1.5,g_.uniform(-130,240,N_),np.zeros(N_)],1);q[:,2]=TS(q[:,0]-SX,q[:,1])*.72+g_.uniform(-6,12,N_);EF.append(lambda cp,ca:nuv((q,g_.uniform(20,46,N_),g_.uniform(.3,.75,N_),g_.random(N_)),cp,ca,1,(40,90)));return olhar(c_,(SX,10,16),0)
    if n in('velas','estadio'):
        Z0=-3000;amb(**{**NOITE,'expo':1.05,'sun':5.5,'srot':(35,0,30),'wst':.22,'mx':0});forca(D['ch'],24+3*math.sin(u*9))
        for i,o in enumerate(D['velas']):o.scale=(.028*(1+.12*math.sin(u*13+i*2)),.028,.062*(1+.16*math.sin(u*11+i*1.3)));o.hide_render=False
        forca(D['vl'],16 if n=='estadio' else 8)
        if n=='velas':cam.lens=30;c_=Vector((2.2-1.6*k,-8.4-1.0*k,Z0+1.5+3.6*k));return olhar(c_,(0,.6,Z0+.1),0)
        cam.lens=24;return olhar(Vector((0,-20-26*k,Z0+8+30*k)),(0,16,Z0+6+3*k),0)
    if n=='relatorio':
        amb(**{**BREU,'wst':.12,'expo':.35});b=D['ms'].location;cam.clip_start=.02;cam.lens=42;c_=Vector((.10-.10*k,-.60+.16*k,.60-.05*k));cam.dof.use_dof=True;cam.dof.aperture_fstop=5;al=Vector((.005,.045-.055*k,0));cam.dof.focus_distance=(al-c_).length;return olhar(b+c_,b+al,0)
    if n=='taca':
        amb(**{**BREU,'expo':.25});b=D['tc'].location;a=-.55+.8*k;cam.lens=46;c_=Vector((2.35*math.sin(a),-2.35*math.cos(a),.80));EF.append(lambda cp,ca:confete(u,b));return olhar(b+c_,b+Vector((0,0,.40)),0)
def confete(u,b):
    g_=np.random.default_rng(3);n=260;p=np.stack([g_.uniform(-1.6,1.6,n)+.06*np.sin(u*2+np.arange(n)),g_.uniform(-1.2,1.6,n),2.4-(g_.uniform(0,3.6,n)+u*.42)%3.6],1)+np.array(b);v=[];ro=u*3+g_.uniform(0,6,n);r2=u*2.1+g_.uniform(0,6,n);s=.016
    e1=np.stack([np.cos(ro),np.sin(ro),0*ro],1)*s;e2=np.stack([-np.sin(ro)*np.cos(r2),np.cos(ro)*np.cos(r2),np.sin(r2)],1)*s;v=np.stack([p-e1-e2,p+e1-e2,p+e1+e2,p-e1+e2],1).reshape(-1,3)
    if 'cf' not in D:D['cf']=mat('conf',(.85,.88,.85),.6)
    return obj('cf',v,np.arange(4*n).reshape(-1,4),D['cf'],False)
EF=[]
def fazer(n,u,arq):
    t0=time.time();prep(n);M=cena(n,u,DUR[n]);CO.animation_data_clear();fixa(M,CO);bpy.context.view_layer.update();tmp=[q for q in(f(np.array(M.translation),M) for f in EF) if q];r.filepath=arq;bpy.ops.render.render(write_still=True);print('Q',n,round(u,2),round(time.time()-t0,1),flush=True)
    for o in tmp:me=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(me)
for it in ARG.split(','):
    try:
        if ':' in it:n,u=it.split(':');fazer(n,float(u),f'{SAIDA}/{n}_{float(u):05.2f}.png')
        else:
            q=int(it);t_=q/FPS
            if os.path.exists(f'{SAIDA}/{q:04d}.png'):continue
            for n,a,b in TEMPOS:
                if a-1e-6<=t_<b-1e-6:fazer(n,t_-a,f'{SAIDA}/{q:04d}.png');break
    except Exception as ex:import traceback;traceback.print_exc();print('ERRO',it,ex,flush=True)
