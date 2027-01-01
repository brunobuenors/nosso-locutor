from extra import *
mat('pisoc',(.020,.019,.022),.22,.35,1.1,.002,coat=.5);mat('paredec',(.045,.038,.050),.75,.3,1.3,.004);mat('espuma',(.060,.058,.062),.98,.35,16,.02);mat('palcom',(.060,.040,.028),.5,.4,2,.002,st=(1,7,1));mat('tecido',(.10,.010,.016),.95,.3,9,.004);mat('bumbo',(.45,.02,.03),.18,.15,coat=.8);mat('pele_',(.72,.70,.66),.6,.1);mat('cromo',(.70,.70,.72),.10,.08,met=1);mat('facha',(.16,.155,.17),.8,.4,1.0,.006);mat('calc',(.23,.22,.205),.85,.35,2,.008);mat('extint',(.50,.015,.012),.25,.1,coat=.7);mat('clara',(.55,.54,.50),.7,.15,1.2,.002);mat('pisocl',(.30,.28,.25),.3,.2,1.2,.001,coat=.3);mat('lanter',(.85,.62,.36),.8,.1,sub=.5);mat('petw',(.84,.82,.78),.55,.05,sub=.4)
g_=bpy.data.materials.new('saidam');g_.use_nodes=True;MT['saidab']=g_
emi('verde',(.06,1,.32),6);emi('verdeb',(.85,1,.90),7);emi('faisca',(1,.72,.32),60);emi('chama',(1,.50,.14),14);emi('cor1',(1,.08,.45),8);emi('cor2',(.12,.30,1),8);emi('cor3',(1,.50,.08),8);emi('brasa',(1,.30,.04),0);emi('lant',(1,.52,.18),7);emi('jn',(1,.66,.34),3);emi('postl',(1,.62,.28),30);emi('tcel',(.80,.90,1),0);emi('tverde',(.10,.85,.35),0);emi('tverm',(.95,.10,.10),0);emi('ttxt',(.02,.02,.03),0)
ESC=dict((n,MT[n]) for n in MT)
def placa(p,rz=0,esc=1,pai=None):
    """placa de saida: caixa verde com texto e seta"""
    R=no(p,(0,0,rz),pai=pai);R.scale=(esc,)*3;cx((.62,.05,.25),(0,0,0),'preto',.01,pai=R);cx((.59,.01,.22),(0,-.026,0),'verde',pai=R);txt('SAÍDA',(-.06,-.033,-.050),.145,'verdeb',(1.5708,0,0),R)
    o=malha('seta',[(.19,-.033,-.022),(.235,-.033,-.022),(.235,-.033,-.055),(.285,-.033,0),(.235,-.033,.055),(.235,-.033,.022),(.19,-.033,.022)],[(0,1,2,3,4,5,6)],'verdeb');o.parent=R;return R
def fum(p,s,d,esc=.5,cor=(.5,.5,.5),an=.3):
    m=bpy.data.materials.new('fum');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;o=N('ShaderNodeOutputMaterial');v=N('ShaderNodeVolumeScatter');v.inputs['Color'].default_value=(*cor,1);v.inputs['Anisotropy'].default_value=an;L(v.outputs[0],o.inputs['Volume']);tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');L(tc.outputs['Object'],mp.inputs[0]);n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=esc;n.inputs['Detail'].default_value=5;n.inputs['Distortion'].default_value=.6;L(mp.outputs[0],n.inputs['Vector']);r=N('ShaderNodeMapRange');r.inputs[1].default_value=.38;r.inputs[2].default_value=.70;r.inputs[3].default_value=d*.25;r.inputs[4].default_value=d;L(n.outputs[0],r.inputs[0])
    sx=N('ShaderNodeSeparateXYZ');L(tc.outputs['Object'],sx.inputs[0]);h=N('ShaderNodeMapRange');h.inputs[1].default_value=-s[2]/2;h.inputs[2].default_value=s[2]/2;h.inputs[3].default_value=1;h.inputs[4].default_value=1;L(sx.outputs[2],h.inputs[0]);x=N('ShaderNodeMath');x.operation='MULTIPLY';L(r.outputs[0],x.inputs[0]);L(h.outputs[0],x.inputs[1]);L(x.outputs[0],v.inputs['Density']);k='fum%d'%len(MT);MT[k]=m;cx(s,p,k);return dict(mov=mp.inputs['Location'],lo=r.inputs[3],hi=r.inputs[4],z0=h.inputs[1],z1=h.inputs[2],a=h.inputs[3],b=h.inputs[4])
def fset(F,d,mov=(0,0,0),baixo=1):F['lo'].default_value=d*.25;F['hi'].default_value=d;F['mov'].default_value=mov;F['a'].default_value=baixo;F['b'].default_value=1
# ------------------------------------------------ salao (palco em y=9, saida em y=-7)
G[0]='salao';cx((12,18,.1),(0,1,-.05),'pisoc')
for s in(-1,1):cx((.2,18,3.4),(s*6,1,1.7),'paredec')
cx((12,.2,3.4),(0,10,1.7),'paredec');cx((4.9,.2,3.4),(-3.55,-8,1.7),'paredec');cx((4.9,.2,3.4),(3.55,-8,1.7),'paredec');cx((2.2,.2,1.1),(0,-8,2.85),'paredec');cx((12,18,.1),(0,1,3.45),'paredec')
v=[];f=[];g=random.Random(3);nx,ny=96,72   # espuma acustica em ondas no teto do palco
for i in range(nx+1):
    for j in range(ny+1):x=-5.9+11.8*i/nx;y=4.2+5.7*j/ny;v.append((x,y,3.38-.055*(.5+.5*math.sin(x*16))*(.5+.5*math.sin(y*16))))
for i in range(nx):
    for j in range(ny):a=i*(ny+1)+j;f.append((a,a+1,a+ny+2,a+ny+1))
malha('esp',v,f,'espuma',True);cx((9,3.6,.65),(0,8.1,.32),'palcom',.02);[cx((2.2,.08,3),(s*4.6,9.7,1.9),'tecido') for s in(-1,1)]
for s in(-1,1):
    for z in(1.2,2.1):cx((.85,.7,.85),(s*5.2,6.0,z-.55),'preto',.02);cil(.30,.02,(s*5.2,5.64,z-.55),'ferro',(1.5708,0,0));cil(.10,.03,(s*5.2,5.63,z-.55),'preto',(1.5708,0,0))
B=no((0,8.9,.65));cil(.30,.42,(0,0,.32),'bumbo',(1.5708,0,0),B,40);cil(.285,.425,(0,0,.32),'pele_',(1.5708,0,0),B,40)
for x,y,z,r,h in((-.28,-.02,.78,.15,.20),(.28,-.02,.78,.16,.22),(.62,.10,.55,.20,.34),(-.60,.12,.62,.17,.15)):cil(r,h,(x,y,z),'bumbo',(.25,0,0),B,32);cil(r*.96,h+.008,(x,y,z),'pele_',(.25,0,0),B,32)
for x,y,z in((-.75,.05,1.15),(.78,.05,1.20),(-.95,.2,.92)):rev([(.005,.02),(.10,.012),(.21,0),(.205,-.002),(.01,.012)],(x,y,z),'cromo',(.25,0,0),B,36);barra((x,y+.02,z),(x,y+.10,0),.010,'cromo',B)
def mic(x,y,z=.65):R=no((x,y,z));cil(.13,.02,(0,0,.01),'preto',pai=R);barra((0,0,0),(0,0,1.42),.010,'cromo',R);barra((0,0,1.42),(0,-.14,1.52),.010,'cromo',R);barra((0,-.10,1.49),(0,-.24,1.56),.014,'preto',R);rev([(.004,-.03),(.024,-.018),(.029,0),(.024,.018),(.004,.03)],(0,-.26,1.57),'ferro',(1.2,0,0),R,20)
mic(0,7.0);mic(-2.1,7.3);mic(2.1,7.3)
for s in(-1,1):   # violao e guitarra nos suportes
    R=no((s*1.55,8.5,.70),(-.20,0,s*.1));v=[];n=28
    for z in(0,.07):
        for i in range(n):a=i*math.tau/n;r=.17+.035*math.cos(2*a)+.02*math.sin(a);v.append((r*math.cos(a)*1.0,z,.24+r*1.25*math.sin(a)))
    o=malha('corpo_',v,[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],'madeira_' if 'madeira_' in MT else 'mesa');o.parent=R;cx((.05,.03,.72),(0,-.005,.78),'tronco',.006,pai=R);cx((.075,.03,.15),(0,-.005,1.20),'preto',.01,pai=R);cil(.045,.01,(0,-.008,.30),'preto',(1.5708,0,0),R)
for x in(-3.3,-1.1,1.1,3.3):cil(.10,.24,(x,5.2,3.12),'preto',(.6,0,0));cil(.088,.01,(x,5.27,3.02),('cor1','cor2','cor3','cor1')[int((x+3.3)/2.2)],(.6,0,0))
cil(2,.02,(0,0,0),'pisoc') if False else None
GL=no((0,0,2.75),n='GL');g=random.Random(2)
for i in range(11):
    t=math.pi*(i+.5)/11;m_=max(5,int(26*math.sin(t)))
    for j in range(m_):a=j*math.tau/m_;d=Vector((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)));cx((.062,.062,.006),tuple(d*.27),'cromo',0,d.to_track_quat('Z','Y').to_euler(),GL)
barra((0,0,2.9),(0,0,3.4),.006,'cromo')
cx((2.6,.06,.05),(-1.9,-4.6,1.05),'cromo');cx((2.6,.06,.05),(1.9,-5.9,1.05),'cromo');[cil(.02,1.05,(x,y,.52),'cromo') for x,y in((-3.2,-4.6),(-1.9,-4.6),(-.6,-4.6),(.6,-5.9),(1.9,-5.9),(3.2,-5.9))]
G[0]='placas';placa((0,-7.84,2.62),math.pi,1.25);luz('lsaida','AREA',0,(.10,1,.38),(0,-7.6,2.55),(0,-4,.8),size=.5)
G[0]='portaf';DP=no((-1.05,-7.95,0),n='DP');DP2=no((1.05,-7.95,0),n='DP2');cx((1.02,.06,2.22),(.52,0,1.11),'ferro',.01,pai=DP);cx((1.02,.06,2.22),(-.52,0,1.11),'ferro',.01,pai=DP2);[cx((.8,.05,.05),(s*.52,.06,1.05),'cromo',.01,pai=q) for s,q in((1,DP),(-1,DP2))];luz('rua_','AREA',0,(1,.72,.45),(0,-10,2.2),(0,-4,.8),size=2)
G[0]='luzshow'
for i,(x,c) in enumerate(((-3.3,(1,.06,.40)),(-1.1,(.10,.26,1)),(1.1,(1,.45,.06)),(3.3,(1,.06,.40)))):luz('sp%d'%i,'SPOT',0,c,(x,5.3,3.0),(x*.4,8,.9),spot_size=.55,spot_blend=.5,shadow_soft_size=.05)
luz('ff','POINT',0,(1,.62,.26),(0,7.2,2.3),shadow_soft_size=.12);luz('fogoluz','POINT',0,(1,.36,.08),(.2,7.2,3.15),shadow_soft_size=.3);luz('amb','AREA',0,(.35,.40,1),(0,-2,3.2),(0,2,0),size=4)
G[0]='fsalao';FS=fum((0,1,1.7),(11.8,17.8,3.38),.05,.35,(.62,.60,.60))
# faiscas do artefato: particulas balisticas
G[0]='faiscas';g=random.Random(4);FA=[]
for i in range(150):o=cx((.007,.007,.05),(0,0,0),'faisca');FA.append((o,g.random(),g.uniform(-.55,.55),g.uniform(-.35,.35),g.uniform(4.6,6.6),g.uniform(.35,.62)))
G[0]='brasas';g=random.Random(8);BRA=[]
for i in range(70):a=g.uniform(0,6.28);r=.9*g.random()**.6;o=cx((g.uniform(.01,.05),g.uniform(.01,.05),.008),(.2+r*math.cos(a),7.2+r*math.sin(a),3.335),'brasa',0,(0,0,a));o['r']=r;BRA.append(o)
# ------------------------------------------------ fachada na rua, a noite
G[0]='fach';cx((90,12,.1),(0,-9.5,-.05),'asfalto');cx((90,3.4,.18),(0,-1.8,.06),'calc');cx((90,.18,.20),(0,-3.55,.07),'concreto',.02);cx((15,8,5.2),(0,4,2.6),'facha');cx((15.2,.30,.35),(0,-.05,5.2),'concreto',.02);cx((2.5,.08,2.5),(0,-.02,1.25),'preto');[cx((1.16,.05,2.35),(s*.60,-.06,1.18),'ferro',.01) for s in(-1,1)];[cx((.05,.05,1.1),(s*.16,-.12,1.1),'cromo',.01) for s in(-1,1)];cx((3.4,1.3,.10),(0,-.65,2.85),'preto',.02)
for x in(-5.2,-3.1,3.1,5.2):cx((1.5,.05,.55),(x,-.01,3.5),'preto');cx((1.35,.06,.42),(x,-.02,3.5),'vidro')
for x,w,h,m in((-15,13,6.5,'reboco'),(14.5,12,4.6,'cas3'),(-29,13,5,'cas1'),(28,13,7,'reboco2')):cx((w,8,h),(x,4,h/2),m);[(cx((1.2,.06,1.3),(x+q,-.02,2.0),'caixilho'),cx((1.05,.07,1.15),(x+q,-.03,2.0),'vidro' if (q+x)%3>1 else 'jn')) for q in(-w*.28,w*.05,w*.33)]
for x in(-9,8.5,24,-24):barra((x,-3.1,0),(x,-3.1,6.2),.07,'ferro');barra((x,-3.1,6.1),(x,-4.6,6.5),.045,'ferro');cx((.22,.55,.10),(x,-4.7,6.5),'postl',.02);luz('ps','SPOT',1300,(1,.62,.30),(x,-4.7,6.4),(x,-3.5,0),spot_size=2.1,spot_blend=.8,shadow_soft_size=.12)
luz('ent','AREA',60,(1,.76,.50),(0,-.7,2.75),(0,-1,0),size=1.2);G[0]='nevr';nevoeiro((80,24,13),(0,-6,6.4),.010)
# flores e velas na calcada
G[0]='flores';g=random.Random(6)
def flor(R,p,c,sem):
    q=random.Random(sem);k=no(p,(q.uniform(-.6,.6),q.uniform(-.6,.6),q.uniform(0,6)),pai=R);barra((0,0,0),(0,0,-.26),.003,'folha',k)
    for an,(n,r,inc) in enumerate(((7,.036,1.15),(6,.027,.75),(4,.015,.35))):
        for j in range(n):a=j*6.283/n+an*.5;o=malha('pt',[(0,-.006,0),(0,.006,0),(.5*r,.014,.012),(.5*r,-.014,.012),(1.15*r,.012,.012),(1.15*r,-.012,.012),(1.5*r,0,.006)],[(0,3,2,1),(3,5,4,2),(5,6,4)],c,True);o.parent=k;o.rotation_euler=(0,-(1.35-inc),a)
for i in range(64):flor(None,(g.uniform(-3.4,3.4),g.uniform(-1.15,-.35),.26+g.uniform(0,.16)),g.choice(('petw','petw','petw','rosa','amarelo')),i)
VF=[]
for i in range(26):
    x=-3.6+i*.288+g.uniform(-.05,.05);y=-1.45+g.uniform(-.14,.10);h=g.uniform(.06,.16);cil(.026,h,(x,y,.15+h/2),'cera',n=16);o=rev([(.0006,0),(.006,.008),(.0085,.018),(.006,.032),(.0006,.048)],(x,y,.154+h),'chama',n=10);VF.append(o)
    if i%3==1:luz('vf%d'%i,'POINT',3.2,(1,.50,.18),(x,y-.02,.24+h),shadow_soft_size=.03)
# ------------------------------------------------ 242 lanternas no ceu
G[0]='lanternas';g=random.Random(21);LN=[]
for i in range(242):
    R=no((g.uniform(-13,13),g.uniform(-3,34),g.uniform(3.0,19)),(g.uniform(-.1,.1),g.uniform(-.1,.1),g.uniform(0,6)));LN.append((R,g.uniform(.25,.55),g.uniform(0,6),R.location.copy()));rev([(.16,0),(.20,.14),(.235,.34),(.22,.47),(.13,.56),(.02,.59)],(0,0,0),'lant',pai=R,n=12)
G[0]='ceul'
for i in range(160):a=g.uniform(-1.3,1.3);e=g.uniform(.05,1.4);r=300;k=g.uniform(.10,.3);cx((k,k,k),(r*math.sin(a)*math.cos(e),r*math.cos(a)*math.cos(e),r*math.sin(e)),'petw')
# ------------------------------------------------ celulares no chao
G[0]='chaocel';cx((8,8,.1),(0,0,-.05),'pisoc');CEL=[];g=random.Random(13)
for i,(x,y) in enumerate(((0,0),(-.17,.20),(.19,.17),(-.22,-.15),(.16,-.20),(.02,.38),(-.36,.05),(.37,.02),(-.16,.56),(.24,.47),(-.05,-.36),(.42,-.28),(-.42,.38),(.48,.33),(-.02,.78),(.33,.76),(-.38,.76))):
    R=no((x+g.uniform(-.03,.03),y+g.uniform(-.03,.03),.006),(0,0,g.uniform(-.7,.7)),n='CEL%d'%i);cx((.064,.130,.010),(0,0,0),'preto',.006,pai=R)
    ms=[]
    for q in('tcel','tverde','tverm','ttxt'):
        m=MT[q].copy();m.name=q+str(i);MT[q+str(i)]=m;ms.append(q+str(i))
    cx((.056,.098,.0006),(0,0,.0052),ms[0],pai=R);txt(('MÃE','PAI','MÃE','CASA','MÃE','IRMÃO','PAI','MÃE','VÓ','PAI','MÃE','CASA','MÃE','PAI','MÃE','IRMÃ','MÃE')[i],(0,.016,.0058),.0205,ms[3],pai=R);txt('chamando...',(0,.003,.0058),.0078,ms[3],pai=R)
    for s,c in((-1,2),(1,1)):cil(.0078,.0006,(s*.014,-.030,.0058),ms[c],pai=R,n=20)
    l=luz('lc%d'%i,'POINT',0,(.62,.78,1),(R.location.x,R.location.y,.07),shadow_soft_size=.03);CEL.append((R,ms,l,R.location.copy(),g.uniform(0,1)))
# ------------------------------------------------ papel
G[0]='mesa';cx((5,4,.1),(0,0,-.05),'mesa');SE=no((0,0,.003),(0,0,.07));cx((.30,.42,.003),(0,0,0),'papel',pai=SE);txt('SUPREMO TRIBUNAL FEDERAL',(0,.160,.0018),.0160,'tinta',pai=SE);txt('2025',(0,.130,.0018),.016,'tinta',pai=SE);cx((.25,.001,.0004),(0,.120,.0018),'tinta',pai=SE);linhas(SE,.25,.18,.0018,12,random.Random(5));CRB=no((0,-.145,0),(0,0,.14),n='CRB');txt('CONDENAÇÕES',(0,.006,.0052),.0265,'vermelho',pai=CRB);txt('MANTIDAS',(0,-.024,.0052),.0265,'vermelho',pai=CRB);[cx((.25,.0022,.0004),(0,y,.0052),'vermelho',pai=CRB) for y in(-.036,.036)];[cx((.0022,.072,.0004),(x,0,.0052),'vermelho',pai=CRB) for x in(-.125,.125)];CAB=no((0,-.145,.2),(0,0,.14),n='CAB');cx((.27,.09,.03),(0,0,.018),'tronco',.006,pai=CAB);rev([(.022,.03),(.016,.05),(.014,.09),(.024,.12),(.020,.145),(.004,.155)],(0,0,0),'tronco',pai=CAB)
G[0]='luzmesa'
for n in('m1','m2'):luz(n,'AREA',0,(1,1,1),(0,0,1),(0,0,0),size=.3)
o=luz('abaj','SPOT',0,(1,.72,.42),(-.4,.5,1.2),(0,0,0),spot_size=1.15,spot_blend=.8,shadow_soft_size=.05);o.visible_glossy=False
# ------------------------------------------------ corredor seguro
G[0]='seguro';cx((3,22,.1),(0,8,-.05),'pisocl');cx((3,22,.1),(0,8,2.95),'clara');[cx((.15,22,3),(s*1.55,8,1.5),'clara') for s in(-1,1)];[cx((.02,22,.12),(s*1.465,8,.07),'paredec') for s in(-1,1)];cx((.45,.15,3),(-1.28,16,1.5),'clara');cx((.45,.15,3),(1.28,16,1.5),'clara');cx((2.2,.15,.7),(0,16,2.6),'clara');placa((0,15.86,2.48),0,1.3);placa((-1.40,7.5,2.30),1.5708,.9);placa((1.40,4.5,2.30),-1.5708,.9)
for y in(2.6,10):
    R=no((1.44,y,.55));rev([(.07,0),(.078,.03),(.078,.46),(.055,.55),(.025,.58),(.025,.63)],(-.09,0,0),'extint',pai=R,n=28);cx((.03,.14,.05),(-.09,0,.66),'preto',.01,pai=R);barra((-.09,-.05,.64),(-.10,-.11,.20),.009,'preto',R);cx((.01,.22,.22),(.0,0,1.15),'extint',pai=R);cx((.012,.12,.10),(-.003,0,1.15),'petw',pai=R)
for y in range(-1,16,2):cx((.05,.30,.004),(-.9,y,.004),'verde');cx((.05,.30,.004),(.9,y,.004),'verde')
for y in(1,5,9,13):cx((1.2,.18,.04),(0,y,2.89),'verdeb');luz('sg','AREA',30,(1,.95,.86),(0,y,2.84),(0,y,0),size=.9)
SP1=no((-1.05,16,0),n='SP1');SP2=no((1.05,16,0),n='SP2');[cx((1.03,.05,2.24),(s*.52,0,1.12),'cromo' if False else 'ferro',.01,pai=q) for s,q in((1,SP1),(-1,SP2))];[cx((.8,.05,.05),(s*.52,-.07,1.05),'cromo',.01,pai=q) for s,q in((1,SP1),(-1,SP2))];luz('fora','AREA',0,(1,.90,.72),(0,19,2.0),(0,10,.8),size=2.4);cx((9,.05,7),(0,21,2.5),'jn')
# ------------------------------------------------ GENTE
from gente import *
PI=math.pi;g=random.Random(17)
def g_(grupo,nome,p,rz=0,ps='pe',**aj):
    G[0]=grupo;a=traz(nome,add,p,rz);pose(a,dict(POSES[ps],**aj));return a
JV=['ela1','ele1','ela2','ele2','ela3','ele3','ela5','ele4','ela4','ele7'];DAN=[];k=0
def danca(a,u,f,tipo):
    b=math.sin(u*7.2+f);h=abs(math.sin(u*3.6+f*.5));br={0:dict(upperarm01=(-150+12*b,10,0),cot=22+14*h),1:{'upperarm01.R':(-146+14*b,10,0),'cot.R':25,'upperarm01.L':(-20,27,8),'cot.L':80},2:dict(upperarm01=(-34+10*b,26,10),cot=92+12*b),3:dict(upperarm01=(-12,27,0),cot=40+8*b)}[tipo]
    pose(a,dict(dict(BR,mao=.3,upperleg01=(-9*h,5,0),lowerleg01=(16*h,0,0),foot=(-7*h,0,0),spine03=(3*b,0,6*b),head=(-8+4*b,0,8*math.sin(u*1.3+f))),**br))
# publico dancando (vira para o palco, +y). corredor livre para a camera
for i in range(24):
    col=(-3.9,-3.05,-2.25,-1.45,1.65,2.4,3.2,4.0)[i%8];lin=(-4.6,-2.5,-.4)[i//8];x=col+g.uniform(-.2,.2);y=lin+g.uniform(-.4,.4)
    if -5.0<y<-4.2 and -3.3<x<-.5:y=-3.7
    DAN.append((g_('pista',JV[k%10],(x,y,0),PI+g.uniform(-.5,.5)),g.uniform(0,6),(0,2,1,3)[(i*7)%4]));k+=1
for i,(x,y) in enumerate(((-2.5,4.9),(-1.65,5.35),(-.95,4.75),(1.25,5.2),(1.95,4.7),(2.8,5.25),(.95,5.75),(-.55,5.8),(-3.3,5.5),(3.5,4.8))):DAN.append((g_('frente',JV[(i*3)%10],(x,y,0),PI+g.uniform(-.25,.25)),g.uniform(0,6),(1,0,2,0,1)[i%5]))
for i,(x,y) in enumerate(((1.35,-3.1),(-.75,-4.0),(1.0,-4.6),(2.3,-3.4),(-1.9,-5.3),(-1.3,-2.2),(1.75,-1.9))):DAN.append((g_('pista',JV[(i*3+1)%10],(x,y,0),PI+g.uniform(-.6,.6)),g.uniform(0,6),(1,2,0,2,0,3,0)[i]))
for i,(x,y) in enumerate(((-1.2,4.55),(1.6,5.6),(.75,4.95),(-2.05,5.75))):DAN.append((g_('frente',JV[(i*7+2)%10],(x,y,0),PI+g.uniform(-.25,.25)),g.uniform(0,6),(0,0,1,0)[i]))
# banda
VOZ=g_('banda','ele4',(-.78,7.75,.65),.15,'pe',**{'upperarm01.R':(-100,18,0),'cot.R':60,'mao.R':.8,'upperarm01.L':(-30,24,10),'cot.L':85,'head':(-4,0,0)});BAT=g_('banda','ele3',(0,9.52,.47),0,'senta',upperarm01=(-38,26,4),cot=70,mao=.8)
for nm,x in(('ele1',-2.3),('ele7',2.3)):
    a=g_('banda',nm,(x,7.85,.65),-.12*x/2.3,'pe',**{'upperarm01.R':(-16,30,26),'cot.R':82,'mao.R':.6,'upperarm01.L':(-30,10,-16),'cot.L':66,'mao.L':.6,'head':(10,0,10)});R=no((x+.02,7.63,1.66),(0,-1.18,0));cx((.34,.06,.46),(0,0,-.10),'madeira_' if 'madeira_' in MT else 'mesa',.05,pai=R);cx((.05,.03,.72),(0,-.01,.48),'tronco',.006,pai=R);cx((.07,.03,.14),(0,-.01,.90),'preto',.01,pai=R)
# correndo para a saida, na fumaca: de costas, so vultos
COR=[];
for i,(nm,x,y,ps) in enumerate((('ele2',-.55,-3.9,'anda'),('ela1',.45,-4.4,'anda'),('ela2',-1.35,-2.6,'maoboca'),('ele1',1.25,-3.0,'anda'),('ela5',-.25,-5.7,'anda'),('ele3',.65,-5.9,'anda'),('ela3',1.9,-1.9,'maoboca'),('ele7',-2.1,-4.6,'anda'))):COR.append((g_('fuga',nm,(x,y,0),0,ps),x,y,i*.23))
# porta da festa: fila e conversa
for nm,x,y,rz,ps in(('ela1',-1.75,-1.55,.9,'conversa'),('ele1',-1.05,-1.75,-.9,'pe'),('ela4',1.5,-1.35,PI*.9,'pe'),('ele3',2.15,-1.7,-1.3,'conversa'),('ela3',2.6,-1.15,-.6,'pe'),('ele2',-3.0,-1.2,.7,'pe'),('ela5',-2.55,-1.75,PI*.8,'conversa'),('op1',.95,-.55,.1,'maos_tras')):g_('fila',nm,(x,y,.15),rz,ps)
# familias
for nm,x,y,rz,ps in(('ela6',-.95,-8.2,PI-.12,'pe'),('ele5',-.45,-8.3,PI+.12,'pe'),('ela1',.55,-8.0,PI,'chora'),('ele1',1.05,-8.2,PI+.2,'pe'),('men1',.08,-7.9,PI,'pe'),('ela3',-1.75,-7.6,PI,'pe'),('ele2',1.85,-7.5,PI,'pe')):g_('ceugente',nm,(x,y,-.35),rz,ps,head=((24 if ps=='chora' else -16),0,0))
for nm,x,y,rz,ps in(('ela6',-.35,-2.55,PI-.1,'chora'),('ele5',.18,-2.6,PI+.18,'pe'),('ela2',1.55,-2.5,PI,'maoboca'),('ele1',2.05,-2.7,PI+.3,'maos_tras'),('ela5',-1.9,-2.7,PI-.2,'chora'),('ele4',-2.5,-2.6,PI-.3,'pe')):g_('luto',nm,(x,y,.15),rz,ps,**({'head':(16,0,0)} if ps in('pe','maos_tras') else {}))
G[0]='ceugente';cx((120,40,.1),(0,-14,-.40),'asfalto')
# corredor seguro: brigadista e pessoas saindo com calma
g_('brig','op1',(.55,5.1,0),.25,'conversa');SAI=[(g_('saindo',nm,(x,y,0),PI),y,f) for nm,x,y,f in(('ela1',-.45,7.6,0),('ele1',.35,8.6,.4),('ela3',-.1,10.4,.7))]
for gr in('pista','frente','banda','fuga','fila','ceugente','brig','saindo','luto'):
    for o in GR[gr]:
        for m in list(o.modifiers):
            if m.type in('SUBSURF','SOLIDIFY') and not(gr in('luto','ceugente','saindo') and m.type=='SUBSURF' and '_corpo' in o.name):o.modifiers.remove(m)
def todos(u,q=1):
    for a,f,t in DAN:
        if not a.hide_render:danca(a,u*q,f,t)
aplica()
Q=json.load(open(A+'/marcos.json'));LZ=('abaj','m1','m2','ff','fogoluz','amb','lsaida','rua_','fora')+tuple('sp%d'%i for i in range(4))
def show(u,v=1):
    for i in range(4):
        L_('sp%d'%i,1500*v*(.55+.45*math.sin(u*3.1+i*1.6)),None,None,(1.6*math.sin(u*1.3+i*1.7),8-3.5*(.5+.5*math.sin(u*.9+i)),.9))
    for i in(1,2,3):E('cor%d'%i,8*v)
    GL.rotation_euler=(0,0,u*.9)
def faisca(u,v=1,x0=0,y0=7.15,z0=.85):
    for o,f,dx,dy,vz,vida in FA:
        t=((u/vida)+f)%1*vida;z=z0+vz*t-4.9*t*t;topo=z>3.30;o.location=(x0+dx*t*(1.9 if topo else 1)+.02*math.sin(f*50),y0+dy*t*(1.9 if topo else 1),min(z,3.30));vv=Vector((dx,dy,vz-9.8*t));o.rotation_euler=vv.to_track_quat('Z','Y').to_euler();s=v*(1-.75*t/vida);o.scale=(s,s,s) if u>0 and v>0 else (.0001,)*3
def cena(n,u,d):
    E('jn',1.2)
    k=u/d;e=ss(0,d,u);visivel(VIS[n]);padrao(0);sol(0);zera(LZ);E('brasa',0);DP.rotation_euler=(0,0,0);DP2.rotation_euler=(0,0,0);fset(FS,.0);ceu((0,0,0),0);E('verde',1.1);E('verdeb',3.2)
    if n=='festa':
        todos(u);q=ss(d*.42,d*.95,u);show(u,1-.75*q);S.view_settings.exposure=1.05;L_('lsaida',26);L_('amb',150*(1-q));E('verde',1.4);[L_('sp%d'%i,2600*(1-.8*q)*(.55+.45*math.sin(u*3.1+i*1.6)),None,None,(2.6*math.sin(u*1.3+i*1.7),-4.5+1.8*math.sin(u*.9+i),0)) for i in range(4)];fset(FS,lp(.05,1.25,q*q),(.1*u,.25*u,-.1*u),lp(.5,1,q));olha(Vector((lp(1.6,.5,e),lp(3.4,-1.0,e),lp(1.5,1.7,e)))+mao(u,.02),(0,-7.8,lp(1.9,2.45,e)),30,2.8,(0,-7.8,2.4))
    if n=='fachada':
        noite_(1,(.010,.018,.042),.06);S.view_settings.exposure=1.3;olha((lp(-4.2,-2.0,k),lp(-12.5,-10.6,k),lp(1.5,1.9,k)),(lp(.2,0,k),0,lp(2.9,2.6,k)),27,4,(0,0,2))
    if n=='palco':
        t0=Q['acende'];todos(u);v=ss(t0,t0+.25,u);show(u,lp(1,.35,v));S.view_settings.exposure=.6;L_('amb',lp(95,30,v));faisca(max(0,u-t0),v);L_('ff',190*v*(.8+.2*math.sin(u*37)));fset(FS,.07+.10*v,(.1*u,.2*u,0),.6);q=ss(t0+.2,d,u);olha(Vector((lp(-1.5,.5,e),lp(1.6,3.3,e),lp(1.35,1.1,e)))+mao(u,.018),(0,7.8,lp(1.45,2.35,q)),27,2.8,(0,7.1,1.8))
    if n=='teto':
        faisca(u+2,1);S.view_settings.exposure=.45;q=ss(.4,d*.9,u);L_('ff',9*(.8+.2*math.sin(u*37)));L_('fogoluz',lp(0,26,q)*(.8+.2*math.sin(u*13)*math.sin(u*7.7)));E('brasa',16*q*(.8+.2*math.sin(u*11)))
        for o in BRA:o.scale=(1,)*3 if o['r']<1.0*q else (.0001,)*3
        fset(FS,lp(.10,1.0,q),(.25*u,-.5*u,0),lp(.3,.15,q));show(u,.12);olha(Vector((lp(-.9,-.3,e),lp(4.9,5.3,e),lp(1.9,1.75,e)))+mao(u,.012),(.2,7.2,lp(2.95,3.25,e)),28,2.8,(.2,7.0,3.2))
    if n=='fumaca':
        for a,x,y,f in COR:
            w=u*.62;a.location=(x+.05*math.sin(u*2+f*9),y-w*(1 if y>-5 else .6),0);b=u*1.25+f;anda(a,b,1);pose(a,{'upperarm01.R':(-40,26,18),'cot.R':128,'mao.R':.3,'head':(16,0,0),'spine03':(10,0,0)})
        S.view_settings.exposure=1.0;L_('lsaida',45);L_('rua_',90);L_('fogoluz',90*(.8+.2*math.sin(u*9)));DP.rotation_euler=(0,0,-.35);DP2.rotation_euler=(0,0,.15);E('verde',2.2*(.75+.25*(math.sin(u*23)>-.6)));fset(FS,.85,(.12*u,.3*u,-.15*u),.45);olha(Vector((.35*math.sin(u*.9),lp(2.6,.2,k),lp(1.15,.85,k)))+mao(u,.035),(.1,-7.8,lp(1.5,1.6,k)),25,2.8,(0,-6,1.8),.03*math.sin(u*1.3))
    if n=='lanternas':
        noite_(1,(.010,.020,.050),.12);S.view_settings.exposure=.45;E('lant',1.5)
        for R,v,f,p0 in LN:R.location=(p0.x+.3*math.sin(u*.5+f),p0.y,p0.z+v*u-1.2);R.rotation_euler=(.08*math.sin(u+f),.08*math.cos(u*.8+f),f+u*.1)
        olha((0,lp(-12,-13,k),lp(1.4,1.8,k)),(0,10,lp(4.5,10.5,e)),25,5,(0,6,7))
    if n=='celulares':
        S.view_settings.exposure=.55;L_('m2',.9,(.35,.45,.9),(.9,.6,.9),(0,0,0))
        for i,(R,ms,l,p0,f) in enumerate(CEL):
            on=ss(.15+i*.22,.3+i*.22,u);b=on*(.72+.28*(1 if ((u*1.1+f)%1)<.62 else 0));E(ms[0],.42*b);E(ms[1],.8*b);E(ms[2],.8*b);l.data.energy=.55*b;z=.0011*math.sin(u*190+i)*(1 if ((u*1.1+f)%1)<.62 else 0)*on;R.location=(p0.x+z,p0.y+z*.5,p0.z)
        olha((lp(.03,.0,e),lp(-.33,-.62,e),lp(.34,.98,e)),(0,lp(.0,.16,e),0),34,3.2,(0,lp(0,.1,e),0),lp(.08,-.03,e))
    if n=='stf':
        t0=Q['bate'];ceu((.015,.02,.03),1);S.view_settings.exposure=.25;L_('abaj',24,None,(-.5,.5,1.0),(0,0,0));L_('m2',1.3,(.42,.60,1),(.8,-.5,.6),(0,0,0));z=lp(.34,.004,ss(t0-.28,t0,u)) if u<t0+.12 else lp(.004,.5,ss(t0+.12,t0+.7,u));CAB.location=(.35*ss(t0+.2,t0+.8,u),-.145,z);CRB.scale=(1,)*3 if u>=t0 else (.0001,)*3;olha((lp(.16,.02,e),lp(-.62,-.46,e),lp(.66,.58,e)),(0,lp(.02,-.02,e),0),36,4,(0,-.08,0),lp(.06,-.03,e))
    if n=='lei':
        S.view_settings.exposure=-.1;olha(Vector((lp(-.55,-.25,e),lp(-.3,1.3,e),lp(1.35,1.45,e))),(lp(1.1,.55,e),lp(4.5,8,e),lp(1.3,1.5,e)),26,3.2,(1.2,2.8,1.1) if u<d*.45 else (0,8,1.6))
    if n=='olhe':
        for a,y,f in SAI:a.location.y=y+u*.95;anda(a,u*.85+f,.8)
        q=ss(d*.28,d*.55,u);ab=ss(d*.5,d*.85,u);SP1.rotation_euler=(0,0,1.25*ab);SP2.rotation_euler=(0,0,-1.25*ab);L_('fora',260*ab);S.view_settings.exposure=-.1;E('verde',1.8);c=Vector((.05*math.sin(u*2.4),lp(2.5,9.2,k),1.60+.022*abs(math.sin(u*3.4))))+mao(u,.012);olha(c,(lp(-1.5,0,q),c.y+lp(3.2,7,q),lp(1.3,2.0,q)),27,2.8,(0,15.8,2.3) if q>.5 else None,.008*math.sin(u*3.4))
    if n=='flores':
        noite_(1,(.010,.018,.042),.08);S.view_settings.exposure=1.35
        for i,o in enumerate(VF):o.scale=(1,1,1+.18*math.sin(u*9+i*1.7));o.rotation_euler=(.10*math.sin(u*3+i),.10*math.sin(u*4.1+i*2),0)
        olha((lp(-2.3,-.6,e),lp(-3.5,-4.6,e),lp(.50,1.0,e)),(lp(-1.0,0,e),-.6,lp(.45,1.1,e)),32,2.8,(lp(-1.2,0,e),-1.3,.3))
    if n=='placa':
        S.view_settings.exposure=.0;E('verde',lp(.3,1.5,ss(.2,.8,u)));E('verdeb',lp(.5,3.4,ss(.2,.8,u)));SP1.rotation_euler=(0,0,1.25);SP2.rotation_euler=(0,0,-1.25);L_('fora',70);E('jn',.5);olha((lp(-.6,0,e),lp(12.4,13.5,e),lp(1.5,1.75,e)),(0,15.9,lp(2.3,2.2,e)),33,2.8,(0,15.8,2.45))
    if n=='fim':
        ceu(None,.055,1.5,35);sol(.5,(1,.62,.42),(.5,-.8,.15));S.view_settings.exposure=.75
        for i,o in enumerate(VF):o.scale=(1,1,1+.18*math.sin(u*9+i*1.7))
        olha((lp(-.3,.3,k),lp(-8.4,-9.4,k),lp(1.3,1.7,k)),(0,0,lp(2.1,2.5,k)),29,4,(0,-1,1))
VIS=dict(festa=['salao','placas','portaf','luzshow','fsalao','pista'],fachada=['fach','nevr','fila'],palco=['salao','placas','portaf','luzshow','fsalao','faiscas','frente','banda'],teto=['salao','luzshow','fsalao','faiscas','brasas','frente'],fumaca=['salao','placas','portaf','luzshow','fsalao','fuga'],lanternas=['lanternas','ceul','ceugente'],celulares=['chaocel','luzmesa'],stf=['mesa','luzmesa'],lei=['seguro','brig'],olhe=['seguro','saindo'],flores=['fach','flores','nevr','luto'],placa=['seguro'],fim=['fach','flores','luto'])
MOV=[CAB,CRB,GL,DP,DP2,SP1,SP2]+[o[0] for o in FA]+[o[0] for o in LN]
roda(cena,MOV)
