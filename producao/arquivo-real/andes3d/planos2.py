import json as _j
VIS={'abre':(1,0,[]),'voo2':(1,0,[]),'noite':(1,0,['janelas']),'comida':(0,1,['mesa']),'buscas':(1,0,[]),'radio':(0,1,['mesa']),'grupo':(1,0,['turma']),'grupo2':(1,0,['turma']),'aval':(1,0,[]),'partida':(1,0,['dupla']),'montanha':(0,0,['dupla','peg2']),'rio':(0,0,['vale','dupla','cavalo']),'galope':(0,0,['vale','cavalo']),'heli':(1,0,['helis','acenos']),'volta':(0,0,['helis']),'fim':(1,0,[])}
TM=[]
def prep(n):
    ex,inn,gs=VIS[n]
    for g_ in gs:
        if g_ in FAZ:FAZ[g_]()
    for o in FORA+[o for o in EXT if o not in FORA]:o.hide_render=not ex
    if inn:
        for o in FORA:o.hide_render=True
    for o in DENTRO:o.hide_render=not inn
    for o,*_ in SOLTO:o.hide_render=True
    SUL_.hide_render=n not in('abre','noite','buscas','grupo','grupo2') 
    for k,os_ in GR_.items():
        for o in os_:o.hide_render=k not in gs
    chao.hide_render=n in('rio','galope')
def luz_cabine(e):
    for l_ in LUZ:l_.energy=e
cam.dof.use_dof=False
CUME=(18.,338.)
def pmont(k):  # caminho na crista distante
    a=np.array([[-34,296],[-20,304],[-9,314],[2,322],[10,331],[18,342]],float);s=np.linspace(0,1,6);return np.array([np.interp(k,s,a[:,0]),np.interp(k,s,a[:,1])])
def cena(n,u,d,f):
    """devolve matriz da camera; monta tudo do quadro"""
    cam.dof.use_dof=False;cam.clip_start=.1;k=u/d
    if n=='voo2':
        amb(**{**DIA,'expo':.10});s=-4.5;MV=Matrix.Translation(Vector((0,-215+34*u,70+.5*math.sin(u*1.1))))@Euler((.02,.05*math.sin(u*.9),0),'XYZ').to_matrix().to_4x4();fixa(MV,FUS)
        for o,c_ in((CAU,CC),(ASD,CD),(ASE,CE)):fixa(MV@Matrix.Translation(c_),o)
        for h in hel:h.rotation_euler=(0,62*u,0)
        cam.lens=36;p=MV.to_translation();c_=p+Vector((19-1.6*u,17-2.2*u,7.5-.5*u));return olhar(c_+tremor(u,.012),p+Vector((-.3,-.2,-2.6)),-.03)
    aviao_parado();amb(**DIA)
    if n in('abre','fim'):
        amb(**({**OURO,'expo':.5,'wst':.85,'srot':(70,0,112)} if n=='fim' else {**DIA,'expo':.05}))
        if n=='abre':g=float(ss(-.8,d+.6,u));c_=F0+Vector((9-3*g,30-15*g,26-20.5*g));cam.lens=28;return olhar(sob(c_,1.6)+tremor(u,.006,.3),F0+Vector((0,-3+2*g,.4)),.02)
        g=k;c_=F0+Vector((-9-2*g,14+5*g,5+4*g));cam.lens=26;return olhar(sob(c_,1.5),F0+Vector((.5,-10,4.5)),0)
    if n=='noite':
        amb(**LUA);D['jan'].energy=26*(1+.12*math.sin(u*11)+.08*math.sin(u*23));c_=F0+Vector((-13.5+1.2*k,10.5-1.4*k,3.4));cam.lens=25;return olhar(sob(c_,1.4),F0+Vector((-1.5,.9,1.9)),0)
    if n in('comida','radio'):
        bpy.context.view_layer.update()
        amb(**{**LUA,'expo':1.0});luz_cabine(.35);fl=1+.10*math.sin(u*13)+.07*math.sin(u*29+1);D['chama'].energy=(3.2 if n=='comida' else 3.0)*fl;D['luaint'].energy=40;cam.clip_start=.02
        for o in D['it_comida']:o.hide_render=n!='comida'
        for o in D['it_radio']:o.hide_render=n!='radio'
        iv=FUS.matrix_world.inverted()
        for o in DENTRO:
            if o.type=='MESH' and max(o.dimensions)<.95:
                q_=iv@o.matrix_world.translation
                if abs(q_.y-1.15)<1.0 and q_.z<.56 and abs(q_.x)<.60:o.hide_render=True
        bpy.context.view_layer.update();M=D['mesa'].matrix_world.copy();cam.dof.use_dof=True;cam.dof.aperture_fstop=2.2
        if n=='comida':c_=Vector((-.10+.16*k,-.66+.05*k,.40-.04*k));al=Vector((.01,.02,.085))
        else:c_=Vector((.20-.16*k,-.62+.10*k,.26));al=Vector((.01,-.02,.135));D['botao'].rotation_euler=(0,.5*math.sin(u*1.7),0)
        cam.lens=40;cam.dof.focus_distance=(al-c_).length;return M@olhar(c_,al,0)
    if n=='buscas':
        amb(**{**DIA,'expo':.0});g=float(ss(-.3,d+.3,u));c_=F0+Vector((-16-4*g,-6-8*g,30+38*g));cam.lens=32;return olhar(c_,F0+Vector((2,5+4*g,0)),.05)
    if n in('grupo','grupo2'):
        amb(**{**OURO,'srot':(66,0,75) if n=='grupo2' else (66,0,100),'wst':1.0,'expo':.45,'haze':(.70,.58,.54),'hst':.72})
        ce=F0+Vector((1.5,9.5,0))
        for i_,J in enumerate(D['turma']):
            x,y=J['p'];p=chaoz(ce.x+x,ce.y+y+(1.2 if i_%3==0 else 0));poe_h(J,p-Vector((0,0,.06)),yaw_para(p,ce+Vector((0,1.0,0)))+.0);J['tronco'].rotation_euler.x=(-.42 if i_%3 else -.12)+.012*math.sin(u*1.5+i_);J['cabeca'].rotation_euler.x=-.38+.03*math.sin(u*.8+i_*2)
        if n=='grupo':c_=ce+Vector((-3.6+1.2*k,-4.6+.7*k,0));c_.z=T1(c_.x,c_.y)+2.0;cam.lens=27;return olhar(c_,ce+Vector((.3,3.0,1.15)),0)
        c_=ce+Vector((7.0-1.2*k,-2.2,0));c_.z=T1(c_.x,c_.y)+1.45;cam.lens=30;return olhar(c_,ce+Vector((-.6,1.7,1.15)),0)
    if n=='aval':
        amb(**{**LUA,'sun':1.0,'expo':1.05});c_=F0+Vector((-9.5,15.5,0));c_.z=T1(c_.x,c_.y)+3.0;cam.lens=25;return olhar(c_+tremor(u,.004+.05*float(ss(1.2,2.6,u)*(1-ss(3.2,5.2,u)))),F0+Vector((.5,-9,3.6)),0)
    if n=='partida':
        amb(**{**DIA,'expo':.05,'srot':(64,0,-60)});
        for i_,J in enumerate(D['dupla']):
            y=5.5+u*1.05-i_*2.0;x=3.2+.9*i_+.2*math.sin(y*.3);p=rel(x,y+3,-.10);poe_h(J,p,-.06);anda(J,u*4.6+i_*1.3,.34)
        c_=rel(1.2,.2,1.75);cam.lens=30;return olhar(c_+tremor(u,.008,.25),rel(3.6,10+u,1.25),0)
    if n=='montanha':
        amb(**{**DIA,'expo':.05,'srot':(60,0,40),'ini':50,'fim':420,'mx':.86});
        for i_,J in enumerate(D['dupla']):
            a=pmont(.52+.10*k-i_*.055);b=pmont(.54+.10*k-i_*.055);p=chaoz(*a);poe_h(J,p,yaw_para(p,chaoz(*b)),1.25);anda(J,u*4.4+i_,.36)
        g=float(ss(-.2,d+.4,u));q=chaoz(*pmont(.55));c_=q+Vector((-14-20*g,-46-62*g,10+16*g));cam.lens=34;return olhar(sob(c_,3),q+Vector((4*g,6,8+12*g)),0)
    if n in('rio','galope'):
        amb(**VALE);mp,ns=D['agua'];mp.inputs['Location'].default_value=(-(u+(6 if n=='galope' else 0))*1.9,0,0);ns.inputs['W'].default_value=u*.9;C=D['cav']
        if n=='rio':
            for i_,J in enumerate(D['dupla']):
                x=-1.75+1.15*i_;y=rioy(x)-8.3-.45*i_;poe_h(J,(VX+x,y,TV1(x,y)-.02),-.10+.05*i_)
                for q in 'ED':J['coxa'+q].rotation_euler=(.02,0,0);J['joe'+q].rotation_euler=(-.05,0,0)
                J['tronco'].rotation_euler=(-.06+.02*math.sin(u*3+i_),0,0)
            J=D['dupla'][0];a=2.55+.28*math.sin(u*6.5);J['ombroE'].rotation_euler=(.25,a,0) if u>1.0 else (.1,.1+(a-.1)*float(ss(.3,1.0,u)),0);J['cotE'].rotation_euler=(.2,0,0)
            x=9.5-1.55*min(u,4.6);y=rioy(x)+9.5;am=.36*float(1-ss(4.0,4.8,u));C['raiz'].location=(VX+x,y,TV1(x,y));C['raiz'].rotation_euler=(0,0,math.pi/2+.75*float(ss(3.9,5.0,u)));galopa(C,min(u,4.6)*6.0,am);C['g']['cabeca'].rotation_euler=(0,0,.35)
            c_=Vector((VX-.5-.3*k,rioy(0)-15.8+.8*k,0));c_.z=TV1(c_.x-VX,c_.y)+2.2;cam.lens=33;return olhar(c_,(VX-.1,8,2.5),0)
        x=-30+u*9.5;y=rioy(x)+10.5;C['raiz'].location=(VX+x,y,TV1(x,y));C['raiz'].rotation_euler=(0,0,-math.pi/2+.10);galopa(C,u*13.5,1.0);C['g']['cabeca'].rotation_euler=(.1,0,0)
        c_=Vector((VX+x+3.4-1.2*k,y-6.6,0));c_.z=TV1(c_.x-VX,max(c_.y,rioy(x)+5))+1.5;cam.lens=30;return olhar(c_+tremor(u,.02,.4),(VX+x+.5,y,1.7+TV1(x,y)),0)
    if n=='heli':
        amb(**{**DIA,'expo':.08,'srot':(56,0,-40)})
        for i_,J in enumerate(D['acenos']):
            x=-3.6+1.05*i_+.3*math.sin(i_*5);y=7.0+1.1*math.sin(i_*2.3);p=rel(x,y,-.05);poe_h(J,p,.12*math.sin(i_*3)+(.05-.02*i_));a=2.5+.35*math.sin(u*7+i_*1.7);J['ombroE'].rotation_euler=(.2,a if i_%3 else .1,0);J['ombroD'].rotation_euler=(.2,-a if i_%3!=1 else -.1,0);J['quadril'].location.z=.93+.05*abs(math.sin(u*5+i_))*(i_%2);J['tronco'].rotation_euler=(.10,0,0);J['cabeca'].rotation_euler=(.25,0,0)
        for i_,H_ in enumerate(D['heli']):
            g=float(1-(1-min(1,u/d))**1.6);p=F0+Vector((-22+16*g+i_*13,96-62*g+i_*20,26-13.5*g+i_*4.5));H_['raiz'].location=p;H_['raiz'].rotation_euler=(-.10+.14*g,.05*math.sin(u+i_),math.pi-.32+.10*i_);H_['rot'].rotation_euler=(0,0,u*31+i_);H_['rot2'].rotation_euler=(u*47,0,0)
        c_=rel(-3.4,1.0+.6*k,2.2);cam.lens=25;return olhar(c_+tremor(u,.010),rel(-1.4,24,9.0),0)
    if n=='volta':
        amb(**{**OURO,'srot':(68,0,120),'expo':.55,'haze':(.80,.58,.46),'hst':.75,'wst':.9})
        for i_,H_ in enumerate(D['heli']):
            p=Vector((-4+i_*11,120+15*u+i_*20,34+1.6*u+3*i_));H_['raiz'].location=p;H_['raiz'].rotation_euler=(-.10,.04*math.sin(u*1.3+i_),-.06);H_['rot'].rotation_euler=(0,0,u*31+i_);H_['rot2'].rotation_euler=(u*47,0,0)
        c_=Vector((5-1.0*u,96+11.5*u,37.5+1.9*u));cam.lens=30;return olhar(c_+tremor(u,.012),(0,150+14*u,33+1.2*u),.02)
def efeitos(n,u,d,ca):
    cp=np.array(ca.translation);out=[]
    if n=='partida':
        v,f=trilha([(F0.x+3.65+.2*math.sin(y*.3),F0.y+y+3) for y in np.arange(-4,5.5+u*1.05-1.8,.1)],larg=.45,passo=.40);out.append(obj('peg',v,f,PEG,False))
    if n in('noite','grupo','grupo2','aval','partida','montanha','buscas'):out.append(flocos(ca,u,{'noite':900,'aval':900,'grupo':420,'grupo2':420,'partida':300,'montanha':500,'buscas':350}[n],tam=.010 if n!='aval' else .013))
    if n=='voo2':
        p=CL[:,:3].copy();g_=np.random.default_rng(77);y0=-215+34*u;N_=60;p=np.stack([g_.uniform(-120,10,N_),g_.uniform(-330,60,N_),g_.uniform(28,58,N_)],1);dc=np.linalg.norm(p-cp,axis=1);al=g_.uniform(.35,.75,N_)*ss(18,45,dc);out.append(nuvem_malha('nu',NU,p,g_.uniform(12,28,N_),np.stack([g_.random(N_),al,al*0,al*0+1],1),None,ca))
    if n=='aval':
        # frente da avalanche desce de -y para +y
        fr=-46+24*max(0,u-.15) if u<3.4 else 32;g_=np.random.default_rng(31);N_=620;lat=g_.uniform(-34,34,N_);atr=np.abs(g_.normal(0,13,N_));nas=g_.uniform(-.2,3.0,N_);y=np.minimum(-46+24*np.maximum(0,u-.15),30+g_.uniform(-3,9,N_))-atr-2.6*np.sin(lat*.35+1)-1.3*np.sin(lat*.9);x=lat+.9*np.sin(u*2.2+atr);z=T(F0.x+x,F0.y+y);h=np.abs(g_.normal(0,1,N_))*(1.2+2.6*np.exp(-((atr-3)/7)**2))*(1+.25*u);tm=g_.uniform(1.6,4.6,N_)*(1+.10*u);al=g_.uniform(.45,.85,N_)*np.clip((u-.1)/.5,0,1)*(1-ss(3.4,6.0,u))
        p=np.stack([F0.x+x,F0.y+y,z+h*.9+tm*.25],1);q=po_em(p,tm,al,g_.random(N_),ca)
        if q:out.append(q)
        N2=7000;lat=g_.uniform(-26,26,N2);atr=g_.exponential(5,N2)-1.5;y=-46+25*max(0,u-.15)-atr-2.6*np.sin(lat*.35+1);k_=(y<26)&(y>-60);x=lat[k_];y=y[k_];z=T(F0.x+x,F0.y+y)+np.abs(g_.normal(0,.7,k_.sum()))
        sz=.022*np.exp(g_.normal(0,.55,k_.sum()))
        if u<3.6 and len(x):p=np.stack([F0.x+x,F0.y+y,z],1);out.append(obj('blocos',(p[:,None]+OCT[None]*sz[:,None,None]).reshape(-1,3),(OF[None]+np.arange(len(p))[:,None,None]*6).reshape(-1,3),GR,False))
        # manto que cobre a fuselagem
        g=float(ss(1.75,2.9,u))
        if g>0:
            xs=np.linspace(-19,19,150);ys=np.linspace(-24,17,170);X_,Y_=np.meshgrid(xs,ys);bz=T(F0.x+X_,F0.y+Y_);bd=np.clip(np.minimum((19-np.abs(X_))/8,np.minimum((Y_+24)/8,(17-Y_)/7)),0,1);bd=bd*bd*(3-2*bd);al_=(1.45+.55*ru(X_/5,Y_/6,201)+.20*ru(X_/1.3,Y_/1.6,202)+.07*ru(X_/.4,Y_/.4,203));mx_=np.exp(-((X_-.2)/2.2)**2-((Y_-0)/6.0)**2)*.75;hh=(al_+mx_)*bd*g-.12*(1-bd)-.05
            v=np.stack([F0.x+X_,F0.y+Y_,bz+hh],-1);m_,n_=X_.shape;i=(np.arange(m_-1)[:,None]*n_+np.arange(n_-1)[None]).ravel();out.append(obj('manto',v,np.stack([i,i+1,i+n_+1,i+n_],-1),TERRA))
    if n=='partida' and 'peg1' not in GR_:pass
    if n=='galope':
        g_=np.random.default_rng(4);x0=-30+u*9.5;N_=26;d_=g_.uniform(0,1.3,N_);x=x0-1.0-d_*8.5;y=rioy(x)+10.5+g_.normal(0,.35,N_);p=np.stack([VX+x,y,TV(x,y)+.25+d_*.55],1);al=.26*(1-d_/1.3);out.append(po_em(p,.35+1.0*d_,al,g_.random(N_),ca))
    if n=='heli' :
        g_=np.random.default_rng(6);N_=70;g=min(1,u/d);p0=F0+Vector((-6,34,0));a=g_.uniform(0,math.tau,N_);rr=(g_.uniform(2,11,N_)+u*3*g_.uniform(.5,1.2,N_))%14+2;x=p0.x+rr*np.cos(a);y=p0.y+rr*np.sin(a);p=np.stack([x,y,T(x,y)+.6+rr*.05],1);al=.55*float(ss(.35,.9,g))*g_.uniform(.5,1,N_);q=po_em(p,g_.uniform(1.2,3.0,N_),al,g_.random(N_),ca)
        if q:out.append(q)
    return [o for o in out if o]
for q in QS:
    t0=time.time();n,u,d=qual(q)
    if n is None or os.path.exists(f'{SAIDA}/{q:04d}.png'):continue
    if n=='montanha':poe_trilha('peg2',[tuple(pmont(k)) for k in np.linspace(0,.505,60)],larg=.28,alt=.06,passo=.8)
    prep(n);M=cena(n,u,d,q)
    if n=='partida':  # some a trilha a frente deles
        pass
    CO.animation_data_clear();fixa(M,CO);S.frame_set(q);bpy.context.view_layer.update();tmp=efeitos(n,u,d,M)
    r.filepath=f'{SAIDA}/{q:04d}.png';bpy.ops.render.render(write_still=True);print('Q',q,n,round(time.time()-t0,1),flush=True)
    for o in tmp:me=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(me)
