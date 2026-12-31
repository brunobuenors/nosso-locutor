# Arquivo Real - Andes: cenas que faltam. uso: cena2.py W H SPP frames(,) saida   (frame global a 24 fps)
import sys,os
_src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cena.py'),encoding='utf8').read()
_src=_src[:_src.index('for q in QS:')].replace('TI,TF=-5.,16.','TI,TF=-14.,16.')
exec(_src)
from mathutils import Quaternion
r.use_motion_blur=False;c=S.cycles;c.max_bounces=5
# ---------- tempos (s) no video
CEN=[('abre',0,6.5),('voo2',11.6,16.75),('noite',33.7,37.0),('comida',37.0,41.35),('buscas',41.35,45.0),('radio',45.0,49.6),('grupo',49.6,55.2),('grupo2',55.2,60.8),('aval',60.8,67.3),('partida',67.3,72.0),('montanha',72.0,77.4),('rio',77.4,83.9),('galope',83.9,88.0),('heli',88.0,93.75),('volta',93.75,98.1),('fim',98.1,101.5)]
def qual(f):
    t=f/FPS
    for n,a,b in CEN:
        if a-1e-6<=t<b-1e-6:return n,t-a,b-a
    return None,0,0
# ---------- ambiente
HZ=[]
for m_ in bpy.data.materials:
    if not m_.use_nodes or 'Principled BSDF' not in m_.node_tree.nodes:continue
    nd=m_.node_tree.nodes;em=[x for x in nd if x.type=='EMISSION'];mr=[x for x in nd if x.type=='MAP_RANGE' and x.inputs[0].is_linked and x.inputs[0].links[0].from_node.type=='CAMERA']
    if em and mr:HZ.append((em[0],mr[0]))
def amb(sun,srot,scol,wst,haze,hst,cols,expo,ini=55,fim=430,mx=.90,ang=.035,nuv=.86,po=.92):
    sol.data.energy=sun;sol.rotation_euler=[math.radians(a) for a in srot];sol.data.color=scol;sol.data.angle=ang;bg.inputs[1].default_value=wst
    for e_,cc in zip(R.elements,cols):e_.color=(*cc,1)
    for e_,m_ in HZ:e_.inputs[0].default_value=(*haze,1);e_.inputs[1].default_value=hst;m_.inputs[1].default_value=ini;m_.inputs[2].default_value=fim;m_.inputs[4].default_value=mx
    for mt,v in((NU,nuv),(PO,po)):[n for n in mt.node_tree.nodes if n.type=='EMISSION'][0].inputs[1].default_value=v
    S.view_settings.exposure=expo
DIA=dict(sun=4.0,srot=(58,0,62),scol=(1,.90,.78),wst=.80,haze=(.52,.585,.68),hst=.80,cols=[(.56,.60,.67),(.40,.46,.55),(.22,.28,.38),(.10,.15,.24)],expo=.12)
OURO=dict(sun=4.6,srot=(77,0,118),scol=(1,.62,.34),wst=.62,haze=(.62,.50,.46),hst=.62,cols=[(.86,.55,.36),(.60,.46,.45),(.27,.29,.40),(.08,.11,.21)],expo=.18)
LUA=dict(sun=.62,srot=(52,0,-48),scol=(.60,.74,1),wst=.13,haze=(.10,.15,.25),hst=.17,cols=[(.16,.22,.34),(.10,.14,.24),(.05,.08,.15),(.02,.03,.07)],expo=1.15,nuv=.10,po=.24)
VALE=dict(sun=3.6,srot=(50,0,-60),scol=(1,.92,.80),wst=.85,haze=(.58,.66,.76),hst=.80,cols=[(.68,.74,.82),(.46,.58,.74),(.25,.38,.60),(.12,.21,.42)],expo=.05,ini=60,fim=620,mx=.80)
# ---------- estado final do aviao
F0=Vector(lin(P,TF-.05));MF=mfus(TF-.05);YW=float(E_[-5][2])
def fixa(M,o):o.location=M.to_translation();o.rotation_quaternion=M.to_quaternion()
def aviao_parado():
    s=TF-.05
    for o,M in((FUS,mfus(s)),(CAU,mpeca('C',s,CC)),(ASD,mpeca('D',s,CD)),(ASE,mpeca('E',s,CE))):o.animation_data_clear();fixa(M,o)
def chaoz(x,y):return Vector((x,y,T1(x,y)))
def rel(x,y,dz=0):v=chaoz(F0.x+x,F0.y+y);v.z+=dz;return v
SUL_=sulco(TF-.05)
EXT=[o for o in S.collection.objects if o in FORA or (o.parent in(ASD,ASE)) or (o.parent and o.parent.name.startswith('h'))]
GR_={}  # grupos de objetos por cena
def grupo(n):
    def dec(fn):
        def go():
            if n not in GR_:
                a=set(S.collection.objects);fn();GR_[n]=[o for o in S.collection.objects if o not in a]
            return GR_[n]
        FAZ[n]=go;return go
    return dec
FAZ={};D={}
def liso(o):bpy.ops.object.shade_smooth() if o==bpy.context.object else None
def elip(c,t,mat,pai=None,rot=(0,0,0),sg=(24,14)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=sg[0],ring_count=sg[1],radius=1,location=c,rotation=rot);o=bpy.context.object;o.scale=t;o.data.materials.append(mat);bpy.ops.object.shade_smooth();o.parent=pai;return o
def tubo(a,b,ra,rb,mat,pai=None,n=16):
    """capsula de a ate b"""
    a=Vector(a);b=Vector(b);d=b-a;L_=d.length;q=d.to_track_quat('Z','Y');v=[];f=[];an=[]
    for k in range(5):th=math.pi/2*(1-k/4);an.append((-math.sin(th)*ra,math.cos(th)*ra))
    for k in range(5):th=math.pi/2*k/4;an.append((L_+math.sin(th)*rb,math.cos(th)*rb))
    for z,rr in an:
        for j in range(n):v.append(a+q@Vector((max(rr,1e-4)*math.cos(2*math.pi*j/n),max(rr,1e-4)*math.sin(2*math.pi*j/n),z)))
    for i in range(len(an)-1):
        for j in range(n):f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    o=obj('tubo',np.array(v),f,mat);o.parent=pai;return o
def no(pai,loc=(0,0,0)):o=bpy.data.objects.new('no',None);S.collection.objects.link(o);o.parent=pai;o.location=loc;return o
def fios(m,esc=26,dist=.02,mist=.35):pelo(m,esc,dist,(1,1,1))
LAS=[simples('la%d'%k,cc,.95,0,.35) for k,cc in enumerate([(.028,.045,.10),(.16,.035,.03),(.06,.075,.05),(.20,.15,.09),(.03,.03,.035),(.30,.27,.22),(.07,.10,.16)])];CAL=[simples('cal%d'%k,cc,.95,0,.3) for k,cc in enumerate([(.03,.035,.055),(.07,.055,.04),(.045,.045,.05)])];BOT=simples('bota',(.018,.014,.012),.6);CIN=simples('gorro',(.10,.02,.02),.95)
for m_ in LAS+CAL:fios(m_,9,.05)
HZ+=[([x for x in m_.node_tree.nodes if x.type=='EMISSION'][0],[x for x in m_.node_tree.nodes if x.type=='MAP_RANGE'][0]) for m_ in LAS+CAL+[BOT,CIN]]
def humano(k=0,mochila=False,sentado=False,g_=None):
    """altura ~1.75, olhando para +Y; devolve dict de juntas"""
    g_=np.random.default_rng(100+k);R0=no(None);J={'raiz':R0};jq=LAS[k%7];cl=CAL[k%3];cb=CAB[k%3]
    q=J['quadril']=no(R0,(0,0,.93));t=J['tronco']=no(q,(0,0,.04))
    elip((0,-.01,.02),(.165,.125,.14),cl,q);elip((0,-.005,.17),(.185,.135,.24),jq,t);elip((0,-.01,.37),(.205,.135,.17),jq,t);elip((0,-.015,.47),(.15,.10,.08),jq,t);tubo((0,-.01,.02),(0,-.01,.05),.182,.182,jq,t)
    h=J['cabeca']=no(t,(0,.0,.55));tubo((0,0,-.04),(0,.01,.06),.055,.052,PEL,h);elip((0,.02,.15),(.078,.097,.118),PEL,h)
    if k%2:elip((0,.004,.185),(.094,.110,.098),CIN if k%4==1 else LAS[(k+3)%7],h);tubo((-.0,.0,.135),(.0,.0,.137),.094,.094,CIN if k%4==1 else LAS[(k+3)%7],h)
    else:elip((0,-.012,.175),(.092,.105,.112),cb,h);elip((0,-.05,.10),(.078,.066,.09),cb,h)
    tubo((0,-.0,-.015),(0,-.0,.03),.088,.075,LAS[(k+2)%7],h) # cachecol
    for l,n in((-1,'E'),(1,'D')):
        a=J['ombro'+n]=no(t,(l*.205,0,.42));tubo((0,0,0),(l*.02,0,-.27),.072,.058,jq,a);b=J['cot'+n]=no(a,(l*.02,0,-.28));tubo((0,0,0),(0,.01,-.24),.058,.046,jq,b);elip((0,.012,-.30),(.040,.045,.062),LAS[4],b)
        a=J['coxa'+n]=no(q,(l*.092,0,-.02));tubo((0,0,0),(0,.0,-.41),.095,.068,cl,a);b=J['joe'+n]=no(a,(0,0,-.42));tubo((0,0,0),(0,-.01,-.38),.068,.054,cl,b);elip((0,.055,-.45),(.052,.135,.055),BOT,b);tubo((0,-.005,-.30),(0,0,-.43),.062,.058,BOT,b)
    if mochila:elip((0,-.21,.27),(.16,.11,.23),LAS[(k+4)%7],t);tubo((-.20,-.22,.52),(.20,-.22,.52),.07,.07,LAS[5],t)
    for n in 'ED':J['ombro'+n].rotation_euler=(.10,(.10 if n=='D' else -.10)*-1,0);J['cot'+n].rotation_euler=(.25,0,0)
    if sentado:
        q.location.z=.17
        for n in 'ED':J['coxa'+n].rotation_euler=(1.95+g_.uniform(-.1,.1),0,0);J['joe'+n].rotation_euler=(-2.05,0,0);J['ombro'+n].rotation_euler=(1.05,0,(-.45 if n=='E' else .45));J['cot'+n].rotation_euler=(1.15,0,(-.5 if n=='E' else .5))
        t.rotation_euler=(-.42,0,0);h.rotation_euler=(-.25+g_.uniform(-.15,.1),0,g_.uniform(-.2,.2))
    return J
def anda(J,f,am=.42,neve=0):
    s=math.sin(f);J['coxaD'].rotation_euler=(am*s,0,0);J['coxaE'].rotation_euler=(-am*s,0,0);J['joeD'].rotation_euler=(-.12-.75*am*1.6*max(0,math.cos(f)),0,0);J['joeE'].rotation_euler=(-.12-.75*am*1.6*max(0,-math.cos(f)),0,0)
    J['ombroD'].rotation_euler=(-am*.8*s+.05,-.10,0);J['ombroE'].rotation_euler=(am*.8*s+.05,.10,0);J['tronco'].rotation_euler=(-.14,.03*s,0);J['quadril'].location.z=.90+.025*abs(math.cos(f))-neve
def poe_h(J,p,yaw,esc=1):J['raiz'].location=p;J['raiz'].rotation_euler=(0,0,yaw);J['raiz'].scale=(esc,)*3
def yaw_para(p,a):d=Vector(a)-Vector(p);return math.atan2(-d.x,d.y)
def flocos(ca,t,n=700,vento=(2.2,.6),cai=1.1,tam=.012,box=(9,16)):
    g_=np.random.default_rng(8);b=g_.uniform(0,1,(n,3));z=1.0+b[:,2]*box[1];u=((b[:,0]+(vento[0]*t)/box[0])%1-.5)*box[0]*(z/7+.4);h=((b[:,1]-(cai*t)/box[0])%1-.5)*box[0]*(z/5+.6);Rm=np.array(ca.to_3x3());p=np.stack([u,h,-z],1)@Rm.T+np.array(ca.translation);sz=tam*g_.uniform(.5,1.3,n)*(z/7+.35);return obj('floco',(p[:,None]+OCT[None]*sz[:,None,None]).reshape(-1,3),(OF[None]+np.arange(n)[:,None,None]*6).reshape(-1,3),GR,False)
def po_em(p,tam,al,sem,ca):al=al*ss(.6,4,np.linalg.norm(p-np.array(ca.translation),axis=1));k=al>.01;return nuvem_malha('po',PO,p[k],tam[k],np.stack([sem[k],al[k],al[k]*0,al[k]*0+1],1),None,ca) if k.any() else None
# ---------- vale do rio (longe, x0=3000)
VX=3000.
def rioy(x):return 6*np.sin(x/38)+3*np.sin(x/17+1)
def TV(x,y):
    x=np.asarray(x,float);y=np.asarray(y,float);d=np.abs(y-rioy(x));h=ss(5.2,9.5,d)*1.5-1.0+.22*fbm(x/9,y/9,140,4)*ss(5,9,d)+.05*fbm(x/1.3,y/1.3,150,3);h=h+ss(34,170,y)*(cri(x/80+3,y/80,151)*30+20)+ss(-30,-130,y)*(cri(x/80+8,y/80,153)*26+14)+ss(170,420,y)*(cri(x/120+5,y/120,157)*62+44);return h
TV1=lambda x,y:float(TV(np.array([x]),np.array([y]))[0])
def terra_vale():
    m,t,b=novo('vale');N=t.nodes.new;L=t.links.new;g=N('ShaderNodeNewGeometry');sp=N('ShaderNodeSeparateXYZ');L(g.outputs['Position'],sp.inputs[0]);n1=N('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=.35;n1.inputs['Detail'].default_value=11;L(g.outputs['Position'],n1.inputs['Vector']);n2=N('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=7;n2.inputs['Detail'].default_value=8;L(g.outputs['Position'],n2.inputs['Vector'])
    ca_=N('ShaderNodeValToRGB');e=ca_.color_ramp;e.elements[0].position=.32;e.elements[0].color=(.055,.075,.022,1);e.elements[1].position=.66;e.elements[1].color=(.20,.155,.075,1);L(n1.outputs[0],ca_.inputs[0]);pe=N('ShaderNodeValToRGB');e=pe.color_ramp;e.elements[0].position=.35;e.elements[0].color=(.09,.085,.08,1);e.elements[1].position=.65;e.elements[1].color=(.34,.32,.29,1);L(n2.outputs[0],pe.inputs[0])
    mr=N('ShaderNodeMapRange');mr.inputs[1].default_value=-.15;mr.inputs[2].default_value=.55;L(sp.outputs[2],mr.inputs[0]);mx=N('ShaderNodeMix');mx.data_type='RGBA';L(mr.outputs[0],mx.inputs[0]);L(pe.outputs[0],mx.inputs[6]);L(ca_.outputs[0],mx.inputs[7])
    ad=N('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=60;L(n1.outputs[0],ad.inputs[0]);L(sp.outputs[2],ad.inputs[2]);nv=N('ShaderNodeMapRange');nv.inputs[1].default_value=82;nv.inputs[2].default_value=98;L(ad.outputs[0],nv.inputs[0]);m2=N('ShaderNodeMix');m2.data_type='RGBA';m2.inputs[7].default_value=(.86,.89,.94,1);L(nv.outputs[0],m2.inputs[0]);L(mx.outputs[2],m2.inputs[6]);L(m2.outputs[2],b.inputs['Base Color'])
    bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.7;bp.inputs['Distance'].default_value=.12;L(n2.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=.9;nevoa(t);return m
@grupo('vale')
def _():
    mt=terra_vale();xc=np.concatenate([np.linspace(-420,-60,160)[:-1],np.linspace(-60,60,420),np.linspace(60,420,160)[1:]]);yc=np.concatenate([np.linspace(-220,-30,110)[:-1],np.linspace(-30,34,300)[:-1],np.linspace(34,520,260)]);X,Y=np.meshgrid(xc,yc);Z=TV(X,Y);n,m=len(xc),len(yc);i=(np.arange(m-1)[:,None]*n+np.arange(n-1)[None]).ravel();obj('vale',np.stack([X+VX,Y,Z],-1),np.stack([i,i+1,i+n+1,i+n],-1),mt)
    ag,t,b=novo('agua');b.inputs['Base Color'].default_value=(.055,.13,.14,1);b.inputs['Roughness'].default_value=.10;ns=t.nodes.new('ShaderNodeTexNoise');ns.noise_dimensions='4D';ns.inputs['Scale'].default_value=1.7;ns.inputs['Detail'].default_value=6;ge=t.nodes.new('ShaderNodeNewGeometry');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.45,1.4,1);bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.8;bp.inputs['Distance'].default_value=.12;L=t.links.new;L(ge.outputs['Position'],mp.inputs[0]);L(mp.outputs[0],ns.inputs['Vector']);L(ns.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.60;cr.color_ramp.elements[0].color=(.05,.12,.13,1);cr.color_ramp.elements[1].position=.72;cr.color_ramp.elements[1].color=(.75,.80,.82,1);L(ns.outputs[0],cr.inputs[0]);L(cr.outputs[0],b.inputs['Base Color']);D['agua']=(mp,ns);nevoa(t)
    obj('agua',[(VX-420,-30,-.42),(VX+420,-30,-.42),(VX+420,30,-.42),(VX-420,30,-.42)],[(0,1,2,3)],ag)
    g_=np.random.default_rng(5);v=[];f=[]
    pd=simples('seixo',(.17,.16,.15),.8,0,.4);x=g_.uniform(-45,45,520);y=rioy(x)+g_.choice([-1,1],520)*g_.uniform(4.6,8.5,520);sz=np.exp(g_.normal(-1.9,.6,520));z=TV(x,y);ic=bpy.data.meshes.new('i');bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1);io=bpy.context.object;V=np.array([q.co for q in io.data.vertices]);Fq=np.array([q.vertices[:] for q in io.data.polygons]);bpy.data.objects.remove(io)
    al=[];fl=[]
    for k in range(520):al.append(V*(1+.18*g_.normal(size=(len(V),1)))*sz[k]*np.array([1.2,1,.65])+[x[k]+VX,y[k],z[k]]);fl.append(Fq+k*len(V))
    obj('seixos',np.concatenate(al),np.concatenate(fl),pd)
    ar=simples('arb',(.035,.060,.018),.95,0,.5);al=[];fl=[];k=0
    for _ in range(170):
        cx=g_.uniform(-130,130);cy=g_.choice([-1,1])*g_.uniform(17,70)
        if cy<0 and abs(cx)<26:continue
        cz=TV1(cx,cy);hh=g_.uniform(.7,2.6)
        for _ in range(9):al.append(V*(1+.22*g_.normal(size=(len(V),1)))*hh*g_.uniform(.28,.5)+[cx+VX+g_.normal()*hh*.32,cy+g_.normal()*hh*.32,cz+hh*g_.uniform(.15,.85)]);fl.append(Fq+k*len(V));k+=1
    obj('arbustos',np.concatenate(al),np.concatenate(fl),ar)
    for m_ in(mt,ag,pd,ar):
        nd=m_.node_tree.nodes;HZ.append(([q for q in nd if q.type=='EMISSION'][0],[q for q in nd if q.type=='MAP_RANGE' and q.inputs[0].is_linked and q.inputs[0].links[0].from_node.type=='CAMERA'][0]))
# ---------- cavalo com cavaleiro (olhando +Y)
def cavalo():
    pl=simples('pelo',(.10,.045,.020),.7,0,.35);cr=simples('crina',(.012,.009,.008),.9);co=simples('couro',(.05,.025,.012),.6);R0=no(None);J={'raiz':R0};b=J['corpo']=no(R0,(0,0,1.22))
    sec=[(-.86,.06,.08,.06),(-.78,.20,.25,.03),(-.55,.285,.32,.0),(-.2,.285,.33,-.05),(.2,.27,.34,-.05),(.5,.25,.34,.0),(.70,.17,.26,.06),(.80,.06,.10,.08)];o=loft(sec,pl,28);o.parent=b
    p=J['pesc']=no(b,(0,.60,.12));o=tubo((0,0,0),(0,.50,.56),.20,.115,pl,p);o.scale=(.72,1,1)
    h=J['cab']=no(p,(0,.52,.60));o=tubo((0,-.02,.02),(0,.44,-.26),.125,.068,pl,h);o.scale=(.78,1,1)
    for l in(-1,1):tubo((l*.055,-.03,.10),(l*.07,-.02,.22),.028,.008,pl,h,8)
    for k in range(9):u=k/8;tubo((0,-.10+.50*u,.13+.56*u),(.02,-.20+.50*u,.03+.52*u),.045,.02,cr,p,8)
    r_=J['rabo']=no(b,(0,-.84,.10));tubo((0,0,0),(0,-.22,-.22),.05,.085,cr,r_);tubo((0,-.22,-.22),(0,-.32,-.72),.085,.03,cr,r_)
    for n,(x,y) in{'FD':(.15,.52),'FE':(-.15,.52),'TD':(.16,-.56),'TE':(-.16,-.56)}.items():
        f_=n[0]=='F';a=J['a'+n]=no(b,(x,y,-.10));tubo((0,0,0),(0,0,-.50),.13 if f_ else .17,.062,pl,a);q=J['b'+n]=no(a,(0,0,-.52));tubo((0,0,0),(0,0,-.34),.055,.040,pl,q);w_=J['c'+n]=no(q,(0,0,-.35));tubo((0,0,0),(0,.04,-.16),.040,.045,pl,w_);tubo((0,.05,-.19),(0,.06,-.23),.058,.066,cr,w_)
    o=elip((0,.02,.31),(.27,.36,.07),co,b);elip((0,.02,.27),(.31,.42,.09),LAS[1],b)
    g=humano(3);J['g']=g;g['raiz'].parent=b;g['raiz'].location=(0,-.02,-.50)
    for l,n in((1,'D'),(-1,'E')):g['coxa'+n].rotation_euler=(1.05,-l*.62,0);g['joe'+n].rotation_euler=(-1.25,0,0);g['ombro'+n].rotation_euler=(.75,0,-l*.1);g['cot'+n].rotation_euler=(.75,0,0)
    ch=no(g['cabeca'],(0,.01,.235));o=elip((0,0,0),(.24,.25,.018),co,ch);tubo((0,0,0),(0,0,.07),.105,.09,co,ch)
    o=loft([(-.36,.36,.03,0),(-.05,.27,.30,-.02),(.22,.16,.17,-.02)],LAS[3],24);o.rotation_euler=(-math.pi/2,0,0);o.parent=g['tronco'];o.location=(0,0,.20);o.rotation_euler=(math.pi/2,0,0);o.scale=(.95,1,.72) # poncho
    return J
def galopa(J,f,am=1.):
    J['corpo'].location.z=1.22+.07*am*math.sin(f+.6);J['corpo'].rotation_euler=(.07*am*math.sin(f),0,0);J['pesc'].rotation_euler=(-.10*am*math.sin(f+.4)-.10*am,0,0);J['rabo'].rotation_euler=(-.6*am-.15*math.sin(f),0,.1*math.sin(f*.5))
    for n,d in(('TE',0),('TD',.55),('FE',2.5),('FD',3.1)):
        s=math.sin(f+d);k=max(0,math.cos(f+d));fr=n[0]=='F';J['a'+n].rotation_euler=(am*(.62*s+(.05 if fr else -.05)),0,0);J['b'+n].rotation_euler=((-1.25 if fr else .9)*am*k*(1 if fr else .5)-(0 if fr else .1),0,0);J['c'+n].rotation_euler=(-.5*am*k,0,0)
    J['g']['tronco'].rotation_euler=(-.22*am+.05*math.sin(f),0,0)
# ---------- helicoptero (tipo UH-1), nariz +Y
def heli():
    v_=simples('verde',(.045,.065,.035),.45,0,.25);R0=no(None);J={'raiz':R0}
    o=loft([(-2.3,.35,.42,.42),(-1.9,.85,.85,.22),(-1,1.12,1.02,.12),(.8,1.15,1.05,.1),(1.8,1.05,.95,.02),(2.6,.78,.68,-.14),(3.1,.38,.36,-.28),(3.25,.06,.06,-.32)],v_,32);o.parent=R0
    o=loft([(-8.2,.13,.18,.92),(-5,.24,.30,.66),(-2,.45,.50,.42)],v_,20);o.parent=R0;o=loft([(-2.3,.25,.22,1.18),(-.9,.52,.46,1.22),(.6,.42,.30,1.18),(.95,.1,.1,1.1)],v_,20);o.parent=R0
    o=placa([(0,-7.6,.8),(0,-8.7,2.5),(0,-9.1,2.5),(0,-8.5,.8)],.12,v_,'x');o.parent=R0
    for l in(-1,1):
        o=placa([(0,-5.9,.62),(l*1.3,-6.0,.62),(l*1.3,-6.5,.62),(0,-6.6,.62)][::l],.07,v_);o.parent=R0
        tubo((l*1.15,-1.7,-1.42),(l*1.15,2.1,-1.42),.045,.045,CZ,R0);tubo((l*1.15,2.1,-1.42),(l*1.15,2.4,-1.25),.045,.04,CZ,R0)
        for y in(-.9,1.0):tubo((l*.6,y,-.8),(l*1.15,y,-1.42),.04,.04,CZ,R0)
        o=placa([(0,-1.15,-.42),(0,.55,-.42),(0,.55,.62),(0,-1.15,.62)],.06,ES,'x');o.parent=R0;o.location=(l*1.13,0,.1)
        o=placa([(0,.80,-.15),(0,1.55,-.15),(0,1.45,.55),(0,.80,.60)],.06,ES,'x');o.parent=R0;o.location=(l*1.08,0,.08)
    ve=[];fa=[]
    for u in range(13):
        for k in range(5):y=1.75+1.15*k/4;a=math.radians(18+144*u/12);rx=np.interp(y,[1.8,2.6,3.1],[1.05,.78,.38]);rz=np.interp(y,[1.8,2.6,3.1],[.95,.68,.36]);cz=np.interp(y,[1.8,2.6,3.1],[.02,-.14,-.28]);ve.append((rx*1.03*math.cos(a),y,cz+rz*1.03*math.sin(a)))
    for u in range(12):
        for k in range(4):a=u*5+k;fa.append((a,a+1,a+6,a+5))
    o=obj('parabrisa',ve,fa,ES);o.parent=R0
    tubo((0,-.1,1.5),(0,-.1,2.15),.09,.07,CZ,R0);h=J['rot']=no(R0,(0,-.1,2.15))
    for l in(-1,1):o=placa([(0,-.24,0),(l*7.2,-.24,.05),(l*7.2,.24,.05),(0,.24,0)][::l],.05,ES);o.parent=h
    h2=J['rot2']=no(R0,(.22,-8.8,2.3))
    for a in(0,1):o=placa([(0,-.09,-1.25),(0,.09,-1.25),(0,.09,1.25),(0,-.09,1.25)],.03,ES,'x');o.parent=h2
    # disco borrado
    m,t,b=novo('disco');b.inputs['Base Color'].default_value=(.03,.03,.035,1);b.inputs['Alpha'].default_value=.16;bpy.ops.mesh.primitive_circle_add(vertices=64,radius=7.2,fill_type='NGON',location=(0,-.1,2.18));o=bpy.context.object;o.data.materials.append(m);o.parent=R0;o.visible_shadow=False
    return J
# ---------- grupos de cena
@grupo('turma')
def _():
    D['turma']=[];g_=np.random.default_rng(21)
    for k in range(11):
        J=humano(k,sentado=k%3!=0);a=-1.05+2.1*k/10+g_.normal()*.03;rr=4.6+g_.uniform(-.7,.9);J['p']=(rr*math.sin(a)+g_.normal()*.15,rr*math.cos(a)*.62);D['turma'].append(J)
@grupo('dupla')
def _():D['dupla']=[humano(1,True),humano(4,True)]
@grupo('cavalo')
def _():D['cav']=cavalo()
@grupo('helis')
def _():D['heli']=[heli(),heli()]
@grupo('acenos')
def _():D['acenos']=[humano(k+2) for k in range(8)]
@grupo('mesa')  # dentro da fuselagem, coordenadas locais do FUS
def _():
    ml=simples('mala',(.16,.075,.030),.55,0,.4);D['mesa']=no(FUS,(0,1.25,-.16));b=D['mesa']
    def cx(c_,t_,m_,p_,rot=(0,0,0),bv=.012):o=caixa(c_,t_,m_,p_,rot,bv);DENTRO.remove(o);return o
    cx((0,0,-.10),(.62,.42,.20),ml,b);[cx((l*.2,0,-.10),(.035,.43,.207),simples('cinta%d'%l,(.03,.015,.01),.6),b,bv=.004) for l in(-1,1)]
    D['it_comida']=[];a0=set(S.collection.objects)
    vd,t,v1=novo('garrafa');v1.inputs['Base Color'].default_value=(.02,.055,.02,1);v1.inputs['Roughness'].default_value=.08;v1.inputs['Transmission Weight'].default_value=.55
    pf=[(0,.036),(.004,.038),(.185,.038),(.215,.030),(.235,.0145),(.30,.0135),(.302,.016),(.315,.016)];V_=[];F_=[]
    for z,rr in pf:
        for j in range(28):V_.append((rr*math.cos(j*math.tau/28),rr*math.sin(j*math.tau/28),z))
    for i_ in range(len(pf)-1):
        for j in range(28):F_.append((i_*28+j,i_*28+(j+1)%28,(i_+1)*28+(j+1)%28,(i_+1)*28+j))
    o=obj('garr',V_,F_,vd);o.parent=b;o.location=(.15,.09,.0);ro=simples('rotulo',(.55,.48,.34),.8,0,.25)
    tubo((.15,.09,.095),(.15,.09,.115),.0386,.0386,ro,b,28);tubo((.15,.09,.315),(.15,.09,.32),.012,.012,simples('rolha',(.30,.18,.09),.9),b)
    gl=simples('geleia',(.22,.012,.010),.12);tp=simples('tampa',(.55,.50,.42),.35,.6)
    for z0,z1,rr,mt_ in((0,.082,.040,gl),(.082,.090,.036,gl),(.088,.108,.041,tp)):
        bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=rr,depth=z1-z0,location=(-.13,.05,(z0+z1)/2));o=bpy.context.object;o.data.materials.append(mt_);o.parent=b;bv_=o.modifiers.new('b','BEVEL');bv_.width=.005;bv_.segments=3;bpy.ops.object.shade_smooth_by_angle()
    tubo((-.13,.05,.045),(-.13,.05,.047),.0001,.0001,ro,b);bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=.0406,depth=.036,location=(-.13,.05,.040));o=bpy.context.object;o.data.materials.append(ro);o.parent=b;bpy.ops.object.shade_smooth_by_angle()
    ch=simples('choco',(.055,.022,.010),.45);pa=simples('prata',(.62,.60,.58),.28,.9)
    for k,(x,y,rz) in enumerate([(-.02,-.07,.3),(.085,-.09,-.35)]):
        p_=no(b,(x,y,.004));p_.rotation_euler=(0,0,rz);cx((0,-.012,.001),(.105,.075,.003),pa,p_,(0,0,.1),.001)
        for i_ in range(4 if k==0 else 2):
            for j in range(2):cx((-.032+.021*i_,-.012+.021*j-.008,.009),(.0195,.0195,.011),ch,p_,bv=.003)
    D['it_comida']=[o for o in S.collection.objects if o not in a0]
    a0=set(S.collection.objects);cp=simples('radio',(.045,.040,.036),.4,0,.2);al=simples('radm',(.55,.54,.50),.3,.85);dl=simples('dial',(.62,.52,.32),.5)
    q=no(b,(0,-.02,.0));q.rotation_euler=(-.20,0,.22);D['radio']=q;cx((0,0,.070),(.21,.055,.13),cp,q,bv=.012);cx((-.045,-.0285,.066),(.098,.004,.098),al,q,bv=.004)
    for i_ in range(9):
        for j in range(9):
            if (i_-4)**2+(j-4)**2<20:tubo((-.045+(i_-4)*.0098,-.0306,.066+(j-4)*.0098),(-.045+(i_-4)*.0098,-.0312,.066+(j-4)*.0098),.0032,.0032,ES,q,8)
    cx((.056,-.0285,.098),(.072,.004,.030),dl,q,bv=.002);cx((.050,-.0312,.098),(.0018,.003,.026),simples('agulha',(.5,.02,.01),.5),q,bv=0)
    for k in range(9):cx((.026+k*.0075,-.0310,.106),(.0009,.002,.007 if k%2 else .011),ES,q,bv=0)
    D['botao']=no(q,(.056,-.034,.050));tubo((0,.004,0),(0,-.008,0),.017,.015,al,D['botao'],24);tubo((.085,.0,.134),(.085,.002,.15),.005,.005,al,q);tubo((.085,.002,.145),(.20,.02,.42),.0032,.0018,al,q,10);tubo((.20,.02,.42),(.2015,.0202,.4235),.0035,.0035,al,q,10)
    D['it_radio']=[o for o in S.collection.objects if o not in a0]
    d=bpy.data.lights.new('ch','POINT');d.color=(1,.62,.30);d.energy=.8;d.shadow_soft_size=.03;o=bpy.data.objects.new('ch',d);S.collection.objects.link(o);o.parent=b;o.location=(-.30,-.42,.40);D['chama']=d
    d=bpy.data.lights.new('az','AREA');d.color=(.42,.62,1);d.energy=5;d.size=1.2;o=bpy.data.objects.new('az',d);S.collection.objects.link(o);o.parent=FUS;o.location=(0,-2.4,.3);o.rotation_euler=(-math.pi/2,0,math.pi);o.rotation_euler=(math.pi/2,0,0);D['luaint']=d
@grupo('janelas')
def _():
    d=bpy.data.lights.new('j','POINT');d.color=(1,.62,.30);d.energy=30;d.shadow_soft_size=.3;o=bpy.data.objects.new('j',d);S.collection.objects.link(o);o.parent=FUS;o.location=(0,-2.9,.1);D['jan']=d
@grupo('rastro')
def _():
    al=[];fl=[]
    for k in range(230):pass
    D['rastro']=None
def trilha(pts,larg=.20,alt=.03,passo=.62):
    """pegadas"""
    V=[];F_=[];d=0;k=0;pts=np.array(pts);seg_=np.diff(pts,axis=0);Ls=np.hypot(seg_[:,0],seg_[:,1]);cs=np.concatenate([[0],np.cumsum(Ls)])
    for s_ in np.arange(0,cs[-1],passo):
        x=np.interp(s_,cs,pts[:,0]);y=np.interp(s_,cs,pts[:,1]);x2=np.interp(s_+.1,cs,pts[:,0]);y2=np.interp(s_+.1,cs,pts[:,1]);dd=np.array([x2-x,y2-y]);dd/=np.linalg.norm(dd)+1e-6;la=np.array([dd[1],-dd[0]])*(larg if k%2 else -larg);k+=1;b=len(V)
        for a in range(10):an=a*math.tau/10;px=x+la[0]+dd[0]*.19*math.cos(an)+dd[1]*.095*math.sin(an);py=y+la[1]+dd[1]*.19*math.cos(an)-dd[0]*.095*math.sin(an);V.append((px,py,T1(px,py)+alt))
        F_.append(tuple(range(b,b+10)))
    return V,F_
PEG=simples('pegada',(.33,.41,.55),.9);HZ.append(([x for x in PEG.node_tree.nodes if x.type=='EMISSION'][0],[x for x in PEG.node_tree.nodes if x.type=='MAP_RANGE'][0]))
def poe_trilha(n,pts,**k):
    if n in GR_:return
    v,f=trilha(pts,**k);GR_[n]=[obj('peg',v,f,PEG,False)]
def tapa(ca):return Vector(ca.translation)
def sob(c,h):c=Vector(c);c.z=max(c.z,T1(c.x,c.y)+h);return c
FRENTE=Vector((math.sin(-YW),math.cos(-YW),0))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'planos2.py'),encoding='utf8').read())
