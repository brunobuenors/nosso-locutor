# uso: python cena.py W H SPP cena:seg,..|quadros saida
import bpy,math,json,os,sys,time,random
from mathutils import Vector
W,H,SPP=map(int,sys.argv[1:4]);ARG=sys.argv[4];OUT=os.path.abspath(sys.argv[5]);A=os.path.dirname(os.path.abspath(__file__));T=json.load(open(A+'/tempos.json'));os.makedirs(OUT,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.cycles;COL=S.collection;GR={};G='ext';random.seed(4)
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a))));lp=lambda a,b,q:a+(b-a)*q
def add(o):COL.objects.link(o);GR.setdefault(G,[]).append(o);return o
# ------------------------------------------------ materiais
MT={}
def mat(n,c,r=.6,var=.35,esc=3.,bump=0.,met=0,coat=0,sub=0,st=None,poca=False):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;N=t.nodes.new;L=t.links.new;b=t.nodes['Principled BSDF'];b.inputs['Metallic'].default_value=met;b.inputs['Coat Weight'].default_value=coat;b.inputs['Subsurface Weight'].default_value=sub;b.inputs['Subsurface Radius'].default_value=(.03,.02,.01)
    tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=st or (1,1,1);L(tc.outputs['Object'],mp.inputs[0]);x=N('ShaderNodeTexNoise');x.inputs['Scale'].default_value=esc;x.inputs['Detail'].default_value=9;x.inputs['Roughness'].default_value=.62;L(mp.outputs[0],x.inputs['Vector'])
    k=N('ShaderNodeMapRange');k.inputs[1].default_value=.32;k.inputs[2].default_value=.68;L(x.outputs[0],k.inputs[0]);q=N('ShaderNodeMix');q.data_type='RGBA';L(k.outputs[0],q.inputs[0]);q.inputs[6].default_value=(*[v*(1-var) for v in c],1);q.inputs[7].default_value=(*[min(1,v*(1+var*.5)) for v in c],1);L(q.outputs[2],b.inputs['Base Color'])
    if poca:
        y=N('ShaderNodeTexNoise');y.inputs['Scale'].default_value=.35;y.inputs['Detail'].default_value=5;L(tc.outputs['Object'],y.inputs['Vector']);z=N('ShaderNodeMapRange');z.inputs[1].default_value=.46;z.inputs[2].default_value=.56;z.inputs[3].default_value=.62;z.inputs[4].default_value=.06;L(y.outputs[0],z.inputs[0]);L(z.outputs[0],b.inputs['Roughness'])
    else:
        z=N('ShaderNodeMapRange');z.inputs[3].default_value=max(.02,r-.12);z.inputs[4].default_value=min(1,r+.12);L(x.outputs[0],z.inputs[0]);L(z.outputs[0],b.inputs['Roughness'])
    if bump:
        y=N('ShaderNodeTexNoise');y.inputs['Scale'].default_value=esc*9;y.inputs['Detail'].default_value=6;L(mp.outputs[0],y.inputs['Vector']);u=N('ShaderNodeBump');u.inputs['Distance'].default_value=bump;L(y.outputs[0],u.inputs['Height']);L(u.outputs[0],b.inputs['Normal'])
    MT[n]=m;return m
def emi(n,c,e,img=None):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');q=t.nodes.new('ShaderNodeEmission');q.inputs[0].default_value=(*c,1);q.inputs[1].default_value=e;t.links.new(q.outputs[0],o.inputs[0])
    if img:i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(A+'/'+img);t.links.new(i.outputs[0],q.inputs[0])
    MT[n]=m;return m
def E(n,v,c=None):
    q=next(x for x in MT[n].node_tree.nodes if x.type=='EMISSION');q.inputs[1].default_value=v
    if c:q.inputs[0].default_value=(*c,1)
mat('reboco',(.46,.41,.34),.85,.45,.9,.01,st=(1,1,.35));mat('reboco2',(.30,.33,.36),.85,.4,.9,.01,st=(1,1,.35));mat('concreto',(.25,.25,.25),.8,.4,2,.01);mat('asfalto',(.045,.046,.05),.6,.4,1.5,.006,poca=True);mat('grama',(.03,.07,.02),.9,.6,6,.04)
mat('vidro',(.012,.016,.022),.07,.2);mat('caixilho',(.50,.50,.48),.45,.2,met=.6);mat('ferro',(.05,.05,.055),.4,.3,met=.7);mat('preto',(.012,.012,.014),.38,.2);mat('borracha',(.015,.015,.016),.8,.2);mat('carro',(.55,.56,.58),.22,.08,coat=1);mat('carro2',(.05,.055,.065),.2,.1,coat=1);mat('lata',(.5,.5,.5),.25,.2,met=1)
mat('parede',(.58,.50,.39),.8,.16,1.2,.003);mat('piso',(.24,.16,.10),.35,.35,1.2,.002,st=(1,6,1));mat('mesa',(.30,.15,.065),.32,.45,2.2,.0015,coat=.3,st=(.6,7,7));mat('porta',(.20,.10,.05),.45,.4,1.6,.002,st=(5,5,.4));mat('papel',(.80,.78,.72),.85,.05,4);mat('capa',(.05,.16,.38),.45,.1);mat('tinta',(.03,.06,.22),.6,0);mat('margem',(.65,.10,.10),.7,0);mat('pauta',(.30,.42,.60),.8,0)
mat('m1',(.42,.05,.07),.75,.25,8,.002);mat('m2',(.05,.13,.30),.75,.25,8,.002);mat('m3',(.06,.20,.10),.75,.25,8,.002);mat('m4',(.30,.12,.32),.75,.25,8,.002);mat('amarelo',(.75,.42,.03),.4,.1,coat=.4);mat('rosa',(.75,.25,.32),.5,.1);mat('cortina',(.60,.50,.36),.95,.12,3);mat('cera',(.85,.80,.70),.45,.05,sub=.8);mat('petala',(.85,.84,.80),.55,.05,sub=.4);mat('folha',(.04,.12,.03),.5,.4);mat('madeira',(.20,.075,.030),.25,.45,2.5,.001,coat=.7,st=(6,6,.7));mat('corr',(.30,.34,.33),.7,.25,1.2,.003);mat('corr2',(.10,.16,.17),.55,.25,1.2);mat('vermelho',(.60,.02,.02),.6,0);mat('teclas',(.35,.37,.40),.4,0)
emi('jan',(1,.62,.26),9);emi('jan2',(1,.72,.42),1.1);emi('azulada',(.35,.55,1),1.2);emi('painel',(.9,.95,1),0);emi('led',(1,.02,.01),30);emi('gv',(1,.02,.02),0);emi('ga',(.05,.15,1),0);emi('poste',(1,.55,.20),30);emi('tubo',(.75,1,.92),7);emi('fresta',(1,.66,.32),8);emi('visor',(.45,.75,1),3);emi('fogo1',(1,.50,.14),30);emi('fogo2',(1,.50,.14),30);emi('farolc',(1,.9,.75),12);emi('ceuj',(1,.80,.55),4)
for i in range(4):emi('tv%d'%i,(1,1,1),1.6,f'telas/tv{i}.png')
def malha(n,v,f,m,liso=False):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);o=add(bpy.data.objects.new(n,me));me.materials.append(MT[m])
    if liso:
        for q in me.polygons:q.use_smooth=True
    return o
def cx(s,p,m,b=0,rot=(0,0,0),pai=None,seg=3):
    x,y,z=(q/2 for q in s);o=malha('cx',[(i*x,j*y,k*z) for k in(-1,1) for j in(-1,1) for i in(-1,1)],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m,b>0);o.location=p;o.rotation_euler=rot;o.parent=pai
    if b:q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=seg;q.limit_method='NONE';o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def rev(perf,p,m,rot=(0,0,0),pai=None,n=40):
    v=[];f=[]
    for r,z in perf:
        for j in range(n):a=j*math.tau/n;v.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(len(perf)-1):
        for j in range(n):f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    f.append(tuple(range(n))[::-1]);f.append(tuple(range((len(perf)-1)*n,len(perf)*n)));o=malha('rev',v,f,m,True);o.location=p;o.rotation_euler=rot;o.parent=pai;q=o.modifiers.new('e','EDGE_SPLIT');q.split_angle=.7;return o
cil=lambda r,h,p,m,rot=(0,0,0),pai=None,n=24:rev([(r,-h/2),(r,h/2)],p,m,rot,pai,n)
def barra(a,b,r,m,pai=None):a=Vector(a);b=Vector(b);d=b-a;return cil(r,d.length,(a+b)/2,m,d.to_track_quat('Z','Y').to_euler(),pai,12)
def no(p=(0,0,0),rot=(0,0,0),pai=None,n='no'):o=add(bpy.data.objects.new(n,None));o.location=p;o.rotation_euler=rot;o.parent=pai;return o
def txt(t,p,tam,m,rot=(0,0,0),pai=None,al='CENTER'):
    c=bpy.data.curves.new('t','FONT');c.body=t;c.size=tam;c.align_x=al;c.font=FT;c.extrude=.0002;o=add(bpy.data.objects.new('t',c));c.materials.append(MT[m]);o.location=p;o.rotation_euler=rot;o.parent=pai;return o
FT=bpy.data.fonts.load(A+'/fonte.ttf')
def luz(n,tipo,e,c,p,al=None,**k):
    d=bpy.data.lights.new(n,tipo);d.energy=e;d.color=c;o=add(bpy.data.objects.new(n,d));o.location=p;o['e']=e
    for a,b in k.items():setattr(d,a,b)
    if al is not None:o.rotation_euler=(Vector(p)-Vector(al)).to_track_quat('Z','Y').to_euler()
    if tipo=='AREA':o.visible_camera=False
    return o
# ------------------------------------------------ conjunto habitacional
AP=(1.5,-.1,8.45)  # janela do apartamento
def predio(x0,y0,larg,and_,mr,esp=False,sem=1):
    g=random.Random(sem);h=and_*2.9+.8;cx((larg,9,h),(x0,y0+4.5,h/2),mr)
    nb=int(larg/3);ox=x0-nb*1.5+1.5
    for a in range(and_+1):cx((larg+.1,.10,.14),(x0,y0-.03,a*2.9+.35),'concreto')
    for i in range(nb+1):cx((.14,.08,h),(x0-nb*1.5+i*3,y0-.02,h/2),'concreto')
    for a in range(and_):
        for i in range(nb):
            x=ox+i*3;z=a*2.9+1.85+.9*0+.0;z=a*2.9+1.95
            if (i%4)==3:
                for r in range(6):
                    for c in range(4):cx((.30,.10,.05),(x-.6+c*.4,y0-.06,z-.75+r*.30),'concreto');cx((.05,.10,.30),(x-.8+c*.4,y0-.06,z-.6+r*.30),'concreto')
                cx((1.6,.03,1.9),(x,y0-.01,z),'vidro');continue
            eh=esp and a==2 and i==nb//2
            w=1.5;q=1.25;r=g.random();m='jan' if eh else 'jan2' if r<.10 else 'azulada' if r<.15 else 'vidro'
            cx((w,.02,q),(x,y0-.012,z),m)
            for s in(-1,1):cx((.07,.16,q+.14),(x+s*(w/2+.03),y0-.07,z),'caixilho');cx((w+.14,.16,.07),(x,y0-.07,z+s*(q/2+.03)),'caixilho')
            cx((.05,.09,q),(x,y0-.05,z),'caixilho');cx((w+.35,.26,.07),(x,y0-.12,z-q/2-.10),'concreto')
            if eh:
                for c in range(9):cx((.05+.03*(c%3),.012,q),(x-.70+c*.045*(1 if c<5 else 1)+(0 if c<5 else .97),y0-.03,z),'cortina')
            elif g.random()<.3 and m=='vidro':cx((w*g.choice((.35,.5)),.01,q),(x+g.choice((-.35,.35)),y0-.026,z),'cortina')
            if g.random()<.22:cx((.7,.34,.45),(x+.3,y0-.2,z-1.05),'caixilho',.02)
            if g.random()<.3 and a>0 and not eh:
                barra((x-.7,y0-.5,z-.75),(x+.7,y0-.5,z-.75),.012,'ferro')
                for c in range(3):cx((.32,.015,.5+.2*g.random()),(x-.45+c*.45,y0-.5,z-1.05),g.choice(('m1','m2','papel','m4','rosa')),0)
    cx((3,3,1.6),(x0+larg*.2,y0+4,h+.8),'concreto');barra((x0-larg*.3,y0+2,h),(x0-larg*.3,y0+2,h+2.6),.03,'ferro')
def exterior():
    predio(0,0,24,5,'reboco',True,3);predio(-27,3,24,5,'reboco2',sem=8);predio(27,2,24,5,'reboco2',sem=5)
    cx((120,80,.1),(0,-30,-.05),'asfalto');cx((90,3.0,.16),(0,-1.5,.08),'concreto',.02);cx((90,1.6,.20),(0,-2.9,.06),'grama');cx((90,.25,.24),(0,-3.8,.10),'concreto',.03)
    for x in(-15,13.5):
        cil(.09,8.4,(x,-5,4.2),'ferro');barra((x,-5,8.3),(x+1.5,-5.4,8.6),.05,'ferro');cx((.7,.26,.10),(x+1.7,-5.45,8.58),'ferro',.03);cx((.5,.2,.03),(x+1.7,-5.45,8.52),'poste');luz('poste','SPOT',2600,(1,.60,.28),(x+1.7,-5.45,8.45),(x+1.7,-5.5,0),spot_size=2.2,spot_blend=.8,shadow_soft_size=.15)
    for x in(-9,8.5):
        cil(.13,3.2,(x,-2.9,1.6),'madeira')
        for i in range(60):a=random.random()*6.28;r=1.3*random.random()**.5;z=3.1+1.5*random.random();o=cx((.55,.5,.4),(x+r*math.cos(a),-2.9+r*math.sin(a),z),'folha',0,(a,r,z))
    for i,(a,b) in enumerate(((-15,13.5),)):
        for z in(7.4,7.7):barra((a-30,-5,z),(a,-5,z),.012,'preto');barra((a,-5,z),(b,-5,z-.1),.012,'preto');barra((b,-5,z),(b+30,-5,z),.012,'preto')
def carro(p,rz,m,pol=True):
    R=no(p,(0,0,rz));pf=[(-2.15,.35),(-2.2,.75),(-2.05,.95),(-1.45,1.0),(-.85,1.46),(.55,1.48),(1.25,1.0),(2.0,.90),(2.2,.68),(2.18,.35)];v=[];f=[]
    for s in(-1,1):
        for x,z in pf:v.append((x,s*(.86 if z<1.02 else .70),z))
    n=len(pf);f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)];f=[q[::-1] for q in f];o=malha('car',v,f,m,True);o.parent=R;q=o.modifiers.new('b','BEVEL');q.width=.06;q.segments=3;q.angle_limit=.3
    for s in(-1,1):
        cx((.85,.02,.34),(-.35,s*.80,1.20),'vidro',0,(s*-.34,0,0),R);cx((.70,.02,.32),(.48,s*.80,1.19),'vidro',0,(s*-.34,0,0),R)
        for x in(-1.35,1.35):cil(.33,.22,(x,s*.80,.33),'borracha',(1.5708,0,0),R);cil(.19,.235,(x,s*.80,.33),'lata',(1.5708,0,0),R)
        cx((.04,.34,.14),(2.19,s*.60,.70),'farolc',.01,pai=R);cx((.04,.30,.12),(-2.20,s*.62,.80),'gv',.01,pai=R)
    cx((.02,1.25,.50),(.95,0,1.23),'vidro',0,(0,-.96,0),R);cx((.02,1.25,.45),(-1.18,0,1.24),'vidro',0,(0,.92,0),R)
    if pol:cx((.28,1.10,.05),(-.15,0,1.52),'preto',.01,pai=R);cx((.24,.48,.11),(-.15,-.28,1.59),'gv',.03,pai=R);cx((.24,.48,.11),(-.15,.28,1.59),'ga',.03,pai=R)
    return R
def filmadora(p,al,h=1.55,led=True):
    d=Vector(al)-Vector(p);rz=math.atan2(d.y,d.x);R=no((p[0],p[1],0),(0,0,rz))
    for i in range(3):a=i*2.094+.5;barra((0,0,h-.15),(.48*math.cos(a),.48*math.sin(a),.02),.018,'ferro',R);barra((.24*math.cos(a),.24*math.sin(a),h*.47),(0,0,h*.42),.010,'ferro',R)
    cil(.05,.16,(0,0,h-.10),'preto',pai=R);K=no((0,0,h+.14),(0,-math.atan2(al[2]-h,math.hypot(d.x,d.y)),0),R);cx((.46,.15,.20),(-.05,0,0),'preto',.02,pai=K);cil(.060,.20,(.27,0,.01),'preto',(0,1.5708,0),K);cil(.082,.10,(.40,0,.01),'preto',(0,1.5708,0),K);cil(.066,.01,(.452,0,.01),'vidro',(0,1.5708,0),K);cx((.24,.03,.03),(-.02,0,.17),'preto',.01,pai=K);cx((.03,.03,.07),(.08,0,.13),'preto',pai=K);cx((.03,.03,.07),(-.12,0,.13),'preto',pai=K);cx((.16,.07,.07),(.05,.12,.06),'preto',.01,pai=K);barra((-.1,-.05,-.12),(-.55,-.10,-.30),.011,'preto',K)
    cx((.05,.17,.11),(.10,0,.24),'preto',.008,pai=K);cx((.008,.15,.09),(.128,0,.24),'painel',pai=K)
    if led:cx((.02,.03,.02),(-.285,.03,.06),'led',pai=K);cx((.012,.10,.075),(-.285,-.02,-.01),'visor',pai=K)
    return K
def cerco():
    carro((-4.6,-8.3,0),.35,'carro');carro((5.0,-7.6,0),2.75,'carro');carro((-10.5,-10.5,0),.9,'carro2');carro((12,-12.5,0),2.2,'carro')
    for x,y,h in((-1.9,-15.2,1.5),(.25,-16.1,1.62),(1.9,-15.0,1.45),(3.5,-16.0,1.6),(-3.6,-16.3,1.6),(5.2,-14.9,1.5),(-5.4,-14.6,1.5)):filmadora((x,y,0),AP,h)
    for i in range(-6,7):cil(.02,1.0,(i*1.5,-12.4,.5),'ferro');cil(.12,.03,(i*1.5,-12.4,.02),'ferro')
    for i in range(-6,6):cx((1.5,.006,.075),(i*1.5+.75,-12.4,.93),'amarelo')
    for i,(x,y,c,nm) in enumerate(((-4.7,-8.3,(1,.03,.02),'gv1'),(-4.5,-8.2,(.06,.16,1),'ga1'),(5.1,-7.6,(1,.03,.02),'gv2'),(4.9,-7.5,(.06,.16,1),'ga2'))):luz(nm,'POINT',210,c,(x,y,2.1),shadow_soft_size=.10)
    [luz('chao%d'%i,'AREA',0,(.92,.95,1),(x,-16.9,3.6),(x*.6,-10,0),size=.5) for i,x in enumerate((-4.2,.3,4.6))];luz('holo','SPOT',5200,(.80,.90,1),(-7.5,-13.0,2.2),AP,spot_size=.13,spot_blend=.5,shadow_soft_size=.10);luz('holo','SPOT',4200,(.80,.90,1),(8.8,-12.2,2.2),(AP[0],0,AP[2]-1.2),spot_size=.15,spot_blend=.5,shadow_soft_size=.10)
exterior();G='cerco';cerco();G='nevoa'
m=bpy.data.materials.new('nev');m.use_nodes=True;t=m.node_tree;t.nodes.clear();o_=t.nodes.new('ShaderNodeOutputMaterial');vs=t.nodes.new('ShaderNodeVolumeScatter');vs.inputs['Density'].default_value=.011;vs.inputs['Anisotropy'].default_value=.35;t.links.new(vs.outputs[0],o_.inputs['Volume']);MT['nev']=m;cx((70,42,26),(0,-18,12.9),'nev')
G='poste';
# ------------------------------------------------ sala do apartamento
G='sala'
cx((7,7,.1),(0,0,-.05),'piso');cx((7,.12,2.8),(-1.35-.9,2.0,1.4),'parede');cx((2.3,.12,2.8),(3.25,2.0,1.4),'parede');cx((.85,.118,.7),(1.675,2.0,2.45),'parede');cx((.12,7,2.8),(-3.4,0,1.4),'parede');cx((.12,7,2.8),(3.4,0,1.4),'parede');cx((7,7,.1),(0,0,2.85),'parede');cx((7,.03,.10),(-2.25,1.93,.05),'papel');cx((1.3,.03,.10),(2.75,1.93,.05),'papel')
for s in(-1,1):cx((.08,.2,2.14),(1.65+s*.47,2.0,1.06),'porta',.01)
cx((1.02,.2,.08),(1.65,2.0,2.12),'porta',.01);DP=no((1.21,2.0,0),n='DP');cx((.86,.045,2.06),(.44,0,1.04),'porta',.005,pai=DP)
for z in(.55,1.5):cx((.60,.055,.70),(.44,0,z),'porta',.02,pai=DP)
cil(.025,.10,(.80,-.06,1.02),'lata',(1.5708,0,0),DP);cil(.035,.02,(.80,-.10,1.02),'lata',(1.5708,0,0),DP)
ME=(0,-.1);cx((1.7,.95,.045),(0,-.1,.755),'mesa',.012)
for i in(-1,1):
    for j in(-1,1):cx((.06,.06,.74),(i*.77,-.1+j*.40,.37),'mesa',.006)
def cadeira(x,y,r):
    R=no((x,y,0),(0,0,r))
    for i in(-1,1):cx((.035,.035,.45),(i*.18,-.18,.22),'mesa',pai=R);cx((.035,.035,.92),(i*.18,.18,.46),'mesa',pai=R)
    cx((.42,.42,.035),(0,0,.46),'mesa',.01,pai=R)
    for z in(.62,.76,.88):cx((.36,.02,.07),(0,.18,z),'mesa',.006,pai=R)
G='cadeiras';cadeira(-.45,.62,.05);cadeira(.42,.66,-.12);cadeira(-1.15,-.1,1.6);cadeira(1.15,-.05,-1.5);G='sala'
CD_=no((.0,-.20,.780),(0,0,.10),n='CAD')
cx((.215,.285,.006),(-.109,0,.003),'papel',0,(0,-.02,0),CD_);cx((.215,.285,.006),(.109,0,.003),'papel',0,(0,.02,0),CD_);cx((.45,.295,.003),(0,0,-.001),'capa',.001,pai=CD_)
for s in(-1,1):
    for i in range(15):cx((.198,.0007,.0003),(s*.109,.100-i*.0155,.0076),'pauta',0,(0,s*.02,0),CD_)
    cx((.0008,.27,.0003),(s*.109-.083,0,.0076+(.0017 if s<0 else -.0017)),'margem',pai=CD_)
txt('Trabalho de escola',(-.100,.110,.0085),.0155,'tinta',pai=CD_)
rg=random.Random(2)
for s,l0 in((-1,0),(1,0)):
    for i in range(l0,11 if s<0 else 6):
        x=s*.109-.074;lim=s*.109+(.09 if i%4!=3 else .01)
        while x<lim-.01:
            l=rg.uniform(.008,.022)
            pts=[(x+l*q/8,.1035-i*.0155+.0018*math.sin(q*2.4+i+x*90),.0085) for q in range(9)]
            for a,b in zip(pts,pts[1:]):barra(a,b,.0005,'tinta',CD_)
            x+=l+.0055
def lapis(x,y,r,m):R=no((x,y,.784),(0,0,r));cil(.0038,.15,(0,0,0),m,(0,1.5708,0),R,6);rev([(.0038,0),(.0009,.018)],(.075,0,0),'papel',(0,1.5708,0),R,6);cil(.004,.014,(-.082,0,0),'rosa',(0,1.5708,0),R,8);return R
LA=[lapis(.13,-.33,.5,'amarelo'),lapis(-.30,-.25,-.9,'m1'),lapis(.33,-.05,1.9,'m2'),lapis(-.25,.12,.3,'m3')]
for x,y,m in((.46,.18,'m1'),(-.52,.10,'capa')):
    cil(.040,.002,(x,y,.780),'papel');rev([(.036,0),(.040,.01),(.040,.09),(.036,.09),(.036,.015)],(x,y,.778),m);[barra((x+.04+.022*math.sin(a),y,.823-.025*math.cos(a)),(x+.04+.022*math.sin(a+.4),y,.823-.025*math.cos(a+.4)),.005,m) for a in(0,.4,.8,1.2,1.6,2.0,2.4,2.8)]
for i in range(3):cx((.24-.02*i,.17,.028),(.58,-.28,.792+.029*i),('m3','m4','capa')[i],.003,(0,0,.3+.15*i));cx((.232-.02*i,.166,.022),(.583,-.283,.792+.029*i),'papel',0,(0,0,.3+.15*i))
G='mochilas'
MC=[]
for i,(x,m) in enumerate(((-2.62,'m1'),(-2.06,'m2'),(-1.50,'m3'),(-.94,'m4'))):
    R=no((x,1.66,0),(-.16,0,(-.1,.08,-.05,.12)[i]),n='MC%d'%i);MC.append(R);cx((.36,.20,.46),(0,0,.24),m,.07,pai=R,seg=5);cx((.29,.09,.22),(0,-.13,.16),m,.035,pai=R,seg=4);cx((.25,.012,.012),(0,-.18,.245),'ferro',pai=R);cx((.34,.012,.012),(0,-.10,.41),'ferro',pai=R);cx((.08,.03,.05),(0,0,.49),'preto',.012,pai=R);cx((.018,.01,.05),(.09,-.185,.22),'lata',pai=R)
    for s in(-1,1):barra((s*.17,-.02,.38),(s*.21,-.10,.06),.012,'preto',R)
G='telefone'
TEL=no((-.08,-.28,.785),(0,0,-.30),n='TEL');cx((.048,.108,.015),(0,0,0),'preto',.006,pai=TEL);cx((.036,.040,.001),(0,.027,.0080),'visor',pai=TEL)
for i in range(4):
    for j in range(3):cx((.0105,.0065,.0016),(-.0135+j*.0135,-.010-i*.0098,.0080),'teclas',.0007,pai=TEL)
cx((.016,.006,.0016),(0,.0015,.0080),'lata',.0007,pai=TEL);txt('CHAMANDO',(0,.030,.0088),.0054,'preto',pai=TEL)
# ------------------------------------------------ corredor
G='corredor'
cx((1.7,14,.1),(0,7,-.05),'concreto');cx((1.7,14,.1),(0,7,2.65),'corr')
for s in(-1,1):
    cx((.1,14,1.5),(s*.9,7,1.85),'corr');cx((.1,14,1.1),(s*.9,7,.55),'corr2');cx((.02,14,.04),(s*.845,7,1.11),'ferro')
    for y in(2.6,6.4,10.0):cx((.05,.95,2.15),(s*.85,y,1.07),'caixilho',.01);cx((.05,.82,2.05),(s*.83,y,1.02),'porta',.01);cil(.022,.06,(s*.79,y+.32,1.0),'lata',(0,1.5708,0));txt(str(31+int(y)//3+(s>0)*4),(s*.80,y,1.62),.10,'lata',(1.5708,0,-s*1.5708))
cx((.42,.1,2.6),(-.67,12.5,1.3),'corr');cx((.42,.1,2.6),(.67,12.5,1.3),'corr');cx((.92,.098,.5),(0,12.5,2.38),'corr');cx((.90,.02,.02),(0,12.44,.012),'fresta');DC=no((-.44,12.46,0),n='DC');cx((.88,.05,2.10),(.44,0,1.07),'porta',.005,pai=DC);cil(.025,.08,(.80,-.05,1.02),'lata',(1.5708,0,0),DC);cx((3,.05,2.8),(0,14.5,1.4),'parede');luz('dentro','AREA',140,(1,.66,.34),(0,14.0,1.9),(0,9,.6),size=1.0)
for i,y in enumerate((1.6,5.0,8.4,11.4)):cx((.14,1.1,.06),(0,y,2.57),'caixilho');cil(.018,1.05,(0,y,2.52),'tubo',(1.5708,0,0));luz('tubo%d'%i,'AREA',17,(.78,1,.93),(0,y,2.46),(0,y,0),size=.5)
# ------------------------------------------------ parede de tvs
G='tvs'
cx((14,.1,12),(0,1.0,3),'preto');TVN=0
for r in range(-1,6):
    for c in range(-3,4):
        x=c*.78+(.10 if r%2 else -.06);z=.35+r*.62;w=.68+.05*((c*3+r)%3-1);h=w*.75;cx((w+.10,.5,h+.10),(x,.35,z),'preto',.035);o=malha('tela',[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],'tv%d'%((c*2+r*3)%4));uv=o.data.uv_layers.new();[setattr(uv.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))];o.location=(x,.085,z);cil(.010,.01,(x+w/2-.06,.095,z-h/2-.022),'led',(1.5708,0,0))
cx((14,6,.1),(0,-2,-.75),'vidro')
# ------------------------------------------------ velas
G='velas'
cx((6,4,.08),(0,0,-.04),'mesa');VL=[]
for i,(x,h) in enumerate(((-.085,.17),(.085,.145))):
    cil(.055,.008,(x,0,.004),'lata');rev([(.030,0),(.031,h-.012),(.028,h-.002),(.020,h-.007),(.004,h-.010)],(x,0,.008),'cera');[rev([(.0012,0),(.004,.012),(.0045,.030),(.002,.05+.01*j)],(x+.029*math.cos(a),.029*math.sin(a),h-.05-.02*j),'cera',n=10) for j,a in enumerate((-1.2,-2.1,-.4))];cil(.0011,.014,(x,0,h+.004),'preto');z=h+.012;o=rev([(.0004,0),(.0045,.005),(.0066,.012),(.0055,.021),(.0030,.031),(.0006,.042)],(x,0,z),'fogo%d'%(i+1),n=20);VL.append((o,luz('vela%d'%(i+1),'POINT',1.1,(1,.52,.20),(x,-.004,z+.018),shadow_soft_size=.008)))
rg=random.Random(7)
for i in range(11):
    x=rg.uniform(-.30,.30);y=rg.uniform(.10,.24);z=rg.uniform(.03,.15);R=no((x,y,z),(rg.uniform(.5,1.2),rg.uniform(-.4,.4),rg.uniform(0,6)));barra((0,0,0),(0,0,-.14),.0025,'folha',R)
    for an,(k,r,inc) in enumerate(((7,.030,1.15),(6,.022,.75),(4,.012,.35))):
        for j in range(k):
            a=j*6.283/k+an*.5;o=malha('pt',[(0,-.006,0),(0,.006,0),(.5*r,.013,.012),(.5*r,-.013,.012),(1.15*r,.011,.012),(1.15*r,-.011,.012),(1.5*r,0,.006)],[(0,3,2,1),(3,5,4,2),(5,6,4)],'petala',True);o.parent=R;q=o.modifiers.new('s','SUBSURF');q.render_levels=2;o.rotation_euler=(0,-(1.35-inc),a)
    for j in range(2):o=malha('fo',[(0,0,0),(.03,.014,.004),(.07,0,0),(.03,-.014,.004)],[(0,1,2,3)],'folha',True);o.parent=R;o.location=(0,0,-.04-.03*j);o.rotation_euler=(.2,.3,j*2.5)
luz('vf','AREA',5,(.35,.55,1),(-.9,.5,.9),(0,.1,.1),size=.6);luz('vf2','AREA',1.5,(1,.62,.34),(.25,-1.1,.5),(0,0,.1),size=.5)
# ------------------------------------------------ sentenca
G='justica'
cx((3,2,.08),(0,.2,-.04),'mesa');PA=no((-.07,.02,.002),(0,0,.12));cx((.30,.42,.004),(0,0,0),'papel',pai=PA);cx((.34,.46,.004),(.01,-.005,-.004),'capa',pai=PA);txt('SENTENÇA',(0,.155,.0026),.034,'preto',pai=PA);cx((.25,.0012,.0006),(0,.142,.0024),'preto',pai=PA)
rg=random.Random(5)
for i in range(13):
    x=-.125;lim=.125 if i%5!=4 else .02
    while x<lim-.012:l=min(rg.uniform(.012,.04),lim-x);cx((l,.0042,.0005),(x+l/2,.115-i*.0165,.0024),'preto',pai=PA);x+=l+.007
txt('CONDENADO',(0,-.165,.0026),.034,'vermelho',pai=PA)
cil(.062,.022,(.21,.10,.011),'madeira');cil(.056,.006,(.21,.10,.025),'madeira');MA=no((.44,.06,.055),n='MA');MK=no((-.22,.03,0),(0,0,0),MA);rev([(.020,-.052),(.029,-.048),(.031,-.036),(.026,-.030),(.026,.030),(.031,.036),(.029,.048),(.020,.052)],(0,0,.0),'madeira',(0,0,0),MK);[cil(.0268,.006,(0,0,z),'amarelo',pai=MK) for z in(-.024,.024)];rev([(.007,0),(.009,.05),(.0075,.12),(.011,.20),(.013,.23),(.006,.245)],(.02,0,0),'madeira',(0,1.5708,0),MK)
luz('j1','AREA',9,(1,.72,.42),(-.5,.7,.9),(0,0,0),size=.35);luz('j2','AREA',3,(.35,.55,1),(.9,-.2,.6),(.1,0,0),size=.5)
# ------------------------------------------------ moldura da janela para o POV
G='janpov'
for x in(-.78,.78):cx((.06,.07,1.5),(AP[0]+x,-1.62,AP[2]),'preto')
for z in(.66,):cx((1.7,.09,.07),(AP[0],-1.62,AP[2]+z),'preto')
for s in(-1,1):
    for i in range(7):cx((.075,.03+.02*(i%2),1.7),(AP[0]+s*(.80-.055*i*(.8 if s>0 else 1)),-1.54,AP[2]),'cortina',.012)
for s in(-1,1):cx((2,.1,5),(AP[0]+s*1.84,-1.62,AP[2]),'preto');s>0 and cx((5,.1,2),(AP[0],-1.62,AP[2]+1.70),'preto')
# luzes soltas da sala
G='luzsala';LS={n:luz(n,'AREA',1,(1,1,1),(0,0,2),(0,0,0),size=z) for n,z in(('a1',1.6),('a2',1.2),('a3',.5))};SOM=luz('som','SPOT',1,(1,.72,.42),(1.75,5.4,1.9),(1.2,0,.2),spot_size=1.0,spot_blend=.5,shadow_soft_size=.05)
G='vulto'
for s,p in(((.40,.22,.62),(0,0,1.18)),((.34,.20,.20),(0,0,.84))):cx(s,(1.68+p[0],2.95,p[2]),'preto',.08)
rev([(.02,-.13),(.08,-.09),(.095,0),(.08,.09),(.02,.13)],(1.68,2.95,1.67),'preto')
for s in(-1,1):barra((1.68+s*.10,2.95,.85),(1.68+s*.15,2.95,0),.075,'preto');barra((1.68+s*.24,2.95,1.44),(1.68+s*.30,2.95,.80),.055,'preto')
for o in GR['vulto']:o.visible_camera=False
# ------------------------------------------------ camera e ceu
CD=bpy.data.cameras.new('c');CAM=bpy.data.objects.new('c',CD);COL.objects.link(CAM);S.camera=CAM;CD.dof.use_dof=True;CD.clip_start=.01;CD.dof.aperture_blades=7
WD=bpy.data.worlds.new('w');S.world=WD;WD.use_nodes=True;wt=WD.node_tree;BG=next(q for q in wt.nodes if q.type=='BACKGROUND');SK=wt.nodes.new('ShaderNodeTexSky')
for q in('MULTIPLE_SCATTERING','NISHITA'):
    try:SK.sky_type=q;break
    except Exception:pass
SOL=bpy.data.objects.new('sol',bpy.data.lights.new('sol','SUN'));COL.objects.link(SOL);SOL.data.angle=.02
def ceu(cor=None,f=1,el=None,rot=0):
    for l in list(wt.links):
        if l.to_node==BG and l.to_socket==BG.inputs[0]:wt.links.remove(l)
    BG.inputs[1].default_value=f
    if cor:BG.inputs[0].default_value=(*cor,1)
    else:SK.sun_elevation=math.radians(el);SK.sun_rotation=math.radians(rot);SK.sun_disc=False;wt.links.new(SK.outputs[0],BG.inputs[0])
def sol(e,c=(1,1,1),de=(0,0,1)):SOL.hide_render=e<=0;SOL.data.energy=max(e,0);SOL.data.color=c;SOL.rotation_euler=Vector(de).to_track_quat('Z','Y').to_euler()
def olha(c,al,lens=30,f=2.8,foco=None,rol=0):
    c=Vector(c);al=Vector(al);e=(c-al).to_track_quat('Z','Y').to_euler();e.rotate_axis('Z',rol);CAM.location=c;CAM.rotation_euler=e;CD.lens=lens;CD.dof.aperture_fstop=f;CD.dof.focus_distance=(Vector(foco)-c).length if foco else (al-c).length
mao=lambda u,a=1:Vector((.5*math.sin(u*1.9)+.25*math.sin(u*4.3+1),.3*math.sin(u*1.5+2),.45*math.sin(u*2.9+.5)+.2*math.sin(u*5.7)))*a
def area(n,e,c,p,al):o=LS[n];o.data.energy=e;o.data.color=c;o.location=p;o.rotation_euler=(Vector(p)-Vector(al)).to_track_quat('Z','Y').to_euler()
VIS=dict(caderno=['sala','cadeiras','luzsala'],bairro=['ext'],porta=['sala','luzsala','vulto'],mochilas=['sala','luzsala','mochilas'],cerco=['ext','cerco','nevoa'],telefone=['sala','cadeiras','luzsala','telefone'],tvs=['tvs'],corredor=['corredor'],invade=['ext','cerco','nevoa'],velas=['velas'],justica=['justica'],olhares=['ext','cerco','nevoa','janpov'],apoio=['sala','cadeiras','luzsala'],fim=['ext'])
EX=lambda v:setattr(S.view_settings,'exposure',v)
def giro(u):
    k=(u*2.1)%1;a=1 if k<.5 else 0;p=.5+.5*math.cos(4*math.pi*k);v=max(.05,math.sin(math.pi*((k*2)%1))**1.5);return (v if a else .04),(.04 if a else v)
def noite(u,jan=9,nev=.011):
    ceu((.012,.022,.050),1.0);sol(.05,(.5,.65,1),(-.4,-.6,1));r,b=giro(u);E('gv',55*r);E('ga',70*b);E('jan',jan)
    for o in GR['cerco']:
        if o.type=='LIGHT':
            if o.name.startswith('gv'):o.data.energy=o['e']*r
            elif o.name.startswith('ga'):o.data.energy=o['e']*b
    for o in GR['ext']:
        if o.type=='LIGHT':o.data.energy=o['e']
    for i in range(3):bpy.data.objects['chao%d'%i].data.energy=0
    vs.inputs['Density'].default_value=nev;E('poste',30);E('jan2',.22);E('azulada',.22+.08*math.sin(u*9))
def dia(el,rot,f,es,cs,de):
    ceu(None,f,el,rot);sol(es,cs,de);E('jan',.0);E('jan2',.05);E('azulada',.05);E('poste',0)
    for o in GR['ext']:
        if o.type=='LIGHT':o.data.energy=0
def cena(n,u,d):
    k=u/d;e=ss(0,d,u)
    for g,os_ in GR.items():
        for o in os_:o.hide_render=g not in VIS[n]
    S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';EX(0);ceu((0,0,0),0);sol(0);DP.rotation_euler=(0,0,0);SOM.data.energy=0;E('fresta',8)
    for i,o in enumerate(MC):o.location.x=(-2.62,-2.06,-1.50,-.94)[i]
    for o in LA:o.hide_render=False
    if n=='caderno':
        EX(.15);area('a1',95,(1,.78,.50),(-2.9,-.6,2.0),(0,-.15,.78));area('a2',10,(.55,.72,1),(2.4,-1.8,2.0),(0,0,.8));area('a3',0,(1,1,1),(0,0,2),(0,0,0))
        olha((lp(.34,.10,e),lp(-.86,-.66,e),lp(1.28,1.20,e)),(lp(.02,-.02,e),-.17,.78),38,2.8,(-.05,-.16,.786),.10-.08*k)
    if n=='bairro':
        EX(-.35);dia(28,-60,.10,3.2,(1,.86,.66),(-.7,-.75,.62));olha((lp(-6.5,-4.2,k),lp(-25,-23.5,k),lp(1.8,2.6,k)),(.6,0,7.2),34,8,(0,0,7))
    if n=='porta':
        q=ss(3.75,4.25,u);EX(.55);DP.rotation_euler=(0,0,-1.35*q-.05*math.exp(-max(0,u-4.25)*6)*math.sin(max(0,u-4.25)*30)*(u>4.25));area('a1',60*(1-.5*q),(1,.72,.46),(-2.9,-.8,1.9),(0,0,.8));area('a2',12,(.45,.62,1),(2.6,-2.5,2.0),(0,0,.8));area('a3',0,(1,1,1),(0,0,2),(0,0,0));SOM.data.energy=1500*q
        olha(Vector((lp(.72,.95,e),lp(-2.5,-2.1,e),lp(1.28,1.22,e)))+mao(u,.012+.02*q),(lp(1.25,1.42,e),1.8,.86),26,2.8,(1.6,1.9,1))
    if n=='mochilas':
        v=ss(2.4,3.3,u);EX(.5);area('a1',lp(75,16,v),(1,.70,.42),(-2.6,-.9,2.5),(-1.8,1.6,.2));area('a2',lp(6,26,v),(.35,.52,1),(2.4,-1.5,2.2),(-1,1.5,.2));area('a3',0,(1,1,1),(0,0,2),(0,0,0))
        for i in(1,2):
            for o in [MC[i]]+list(MC[i].children_recursive):o.hide_render=u>2.15+.35*(i-1)
        olha((lp(-1.95,-1.78,e),lp(-1.35,-1.05,e),.66),(-1.78,1.66,.34),27,3.2)
    if n=='cerco':
        noite(u,3.6);E('painel',6);EX(1.0);olha(Vector((lp(-1.4,1.0,k),lp(-22.6,-21.6,k),lp(1.35,1.75,k)))+mao(u,.02),(lp(.3,1.2,k),0,lp(4.6,5.6,k)),30,2.2,(AP[0],-15.6,1.6) if u<1.2 else (AP[0],0,AP[2]))
    if n=='telefone':
        f=.75+.25*math.sin(u*13)*math.sin(u*5.1);liga=1 if u>.5 else ss(.3,.5,u);z=(math.sin(u*190)*.0012)*(1 if (u*1.0)%1.4<.9 else 0)*liga;TEL.location=(-.08+z,-.28+z*.5,.785);E('visor',1.5*liga*(.8+.2*math.sin(u*9)));EX(.55);area('a1',7*f,(.35,.55,1),(.9,.9,1.5),(0,-.2,.8));area('a2',3.0,(1,.55,.25),(-1.6,-.7,1.3),(0,-.2,.8));area('a3',.14*liga,(.45,.75,1),(-.10,-.22,.95),(-.08,-.28,.78));LS['a3'].data.size=.1
        olha((lp(.10,.02,e),lp(-.66,-.57,e),lp(1.04,.99,e)),(lp(-.05,-.07,e),-.27,.785),48,4,(-.08,-.27,.79))
    if n=='tvs':
        EX(-.1)
        for i in range(4):E('tv%d'%i,1.25+.10*math.sin(u*(7+i)+i)+.05*math.sin(u*23+i*2))
        ceu((.02,.03,.05),.3);olha((lp(.10,.45,e),lp(-1.25,-4.3,e),lp(1.62,1.45,e)),(lp(.10,.0,e),.1,lp(1.60,1.50,e)),30,2.8,rol=.02)
    if n=='corredor':
        tt=T_COR;fe=ss(tt-.55,tt-.05,u);ab=ss(2.2,3.6,u)*(1-fe);DC.rotation_euler=(0,0,1.15*ab);EX(.35);a=ss(.1,d-1.6,u)
        for i in range(4):
            v=(.25 if (math.sin(u*31+i)>.55 and math.sin(u*3.1+i*2)>.3) else 1) if i==2 else 1;GR['corredor'];bpy.data.objects['tubo%d'%i].data.energy=17*v
        bpy.data.objects['dentro'].data.energy=160*max(.12,ab);olha(Vector((.05*math.sin(u*3.2),lp(.5,8.9,a),1.55+.035*abs(math.sin(u*3.2))))+mao(u,.010),(0,12.5,1.25),26,2.8,(0,12.4,1.2),.012*math.sin(u*3.2))
    if n=='invade':
        ap=T_TIRO;v=1-ss(ap,ap+.06,u) if u<ap+9 else 0;tr=(1 if (u*3.3)%1<.5 else .5) if T_INV<u<ap else 1;noite(u,3.6*v*tr+.01,.012);ceu((.035,.050,.110),1.0);EX(.5);q=ss(0,d,u);olha(Vector((lp(-.6,1.2,q),lp(-16.5,-10.5,q),lp(1.6,2.9,q)))+mao(u,.015+.05*(T_INV<u<ap+1)),(lp(.8,1.5,q),0,lp(6.2,8.1,q)),36,2.8,AP)
        if u>ap:
            for o in GR['cerco']:
                if o.type=='LIGHT' and o.name.startswith('holo'):o.data.energy=o['e']*.35
        else:
            for o in GR['cerco']:
                if o.type=='LIGHT' and o.name.startswith('holo'):o.data.energy=o['e']
    if n=='velas':
        ap=T_VELA
        for i,(o,l) in enumerate(VL):
            f=1+.10*math.sin(u*11+i*3)+.07*math.sin(u*23+i);g=1 if i==0 else 1-ss(ap,ap+.18,u);o.scale=(max(g,.001),max(g,.001),max(.001,(1+.10*math.sin(u*8+i*2))*g));o.rotation_euler=(.06*math.sin(u*3+i),.07*math.sin(u*4.1+i*2),0);l.data.energy=1.1*f*g;E('fogo%d'%(i+1),30*f*g)
        EX(.75);olha((lp(.10,.02,e),lp(-.66,-.52,e),lp(.24,.21,e)),(0,.02,.135),44,2.8,(0,0,.17))
    if n=='justica':
        t0=T_BAT;q=ss(t0-.35,t0,u);vo=ss(t0+.1,t0+.7,u);MA.rotation_euler=(0,lp(.75,0,q)+.35*vo,0);EX(.3);olha((lp(.20,.12,e),lp(-.74,-.66,e),lp(.74,.66,e)),(.105,.00,.0),25,4,(0,-.02,0),-.04)
    if n=='olhares':
        noite(u,0,.009);E('painel',34);EX(.9)
        for i in range(3):bpy.data.objects['chao%d'%i].data.energy=120
        olha(Vector((AP[0]+lp(-.42,-.20,k),lp(-.75,-1.05,k),AP[2]+.15))+mao(u,.010),(AP[0]+lp(-2.2,-.9,k),-12.6,.9),lp(27,31,k),2.8,(AP[0],-13,1.2))
    if n=='apoio':
        EX(.25);area('a1',lp(55,95,e),(1,.72,.44),(-2.9,.3,1.5),(0,-.15,.78));area('a2',7,(.50,.68,1),(2.4,-1.8,2.0),(0,0,.8));area('a3',0,(1,1,1),(0,0,2),(0,0,0))
        for o in LA[1:]:
            for x in [o]+list(o.children):x.hide_render=True
        olha((lp(-.55,-.25,e),lp(-1.35,-1.15,e),lp(1.30,1.22,e)),(0,-.10,.80),30,2.8,(0,-.2,.78))
    if n=='fim':
        EX(-.1);dia(4,35,.30,.5,(1,.60,.38),(.5,-.8,.25));olha((lp(-.5,0,k),lp(-24,-25,k),lp(2.2,2.8,k)),(0,0,lp(7.4,8.6,k)),32,8,(0,0,7))
P=json.load(open(A+'/marcos.json'));T_COR,T_INV,T_TIRO,T_VELA,T_BAT=(P[q] for q in('cor','inv','tiro','vela','bat'))
R=S.render;S.render.engine='CYCLES';R.resolution_x=W;R.resolution_y=H;R.image_settings.file_format='PNG';R.image_settings.color_depth='16';C.samples=SPP;C.use_adaptive_sampling=True;C.adaptive_threshold=.015;C.max_bounces=6;C.volume_bounces=0;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_input_passes='RGB_ALBEDO_NORMAL';C.denoising_prefilter='ACCURATE';C.use_light_tree=True;C.sample_clamp_indirect=4;R.use_motion_blur=True;R.motion_blur_shutter=.45
def quadro(n,u,arq,f=0):
    t0=time.time();d=dict((a,c-b) for a,b,c in T)[n];S.frame_set(0)
    for o in(CAM,DP,DC,MA):o.animation_data_clear()
    for df in(-1,0,1):
        cena(n,max(0,u+df/24),d)
        for o in(CAM,DP,DC,MA):o.keyframe_insert('location',frame=2+df);o.keyframe_insert('rotation_euler',frame=2+df)
    S.frame_set(2);cena(n,u,d);C.seed=f;R.filepath=arq;bpy.ops.render.render(write_still=True);print('Q',n,round(u,2),f,round(time.time()-t0,1),flush=True)
for it in ARG.split(','):
    try:
        if ':' in it:n,u=it.split(':');quadro(n,float(u),f'{OUT}/{n}_{float(u):05.2f}.png')
        else:
            q=int(it);a=f'{OUT}/{q:04d}.png';t_=q/24
            if os.path.exists(a) and os.path.getsize(a)>0:continue
            for n,x,y in T:
                if x-1e-6<=t_<y-1e-6:quadro(n,t_-x,a,q);break
    except Exception:
        import traceback;traceback.print_exc();print('ERRO',it,flush=True)
