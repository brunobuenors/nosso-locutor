from base import *
mat('terra',(.115,.070,.040),.92,.5,1.6,.03);mat('lama',(.060,.040,.026),.35,.5,2.2,.02);mat('mato',(.050,.095,.022),.7,.6,5);mat('mato2',(.110,.115,.035),.75,.5,5);mat('tronco',(.085,.055,.035),.9,.4,5,.02);mat('telha',(.27,.085,.045),.85,.45,3,.02,st=(1,5,1));mat('cas1',(.62,.52,.36),.85,.3,1.2,.006);mat('cas2',(.40,.50,.54),.85,.3,1.2,.006);mat('cas3',(.58,.40,.34),.85,.3,1.2,.006);mat('cas4',(.66,.64,.60),.85,.25,1.2,.006);mat('morro',(.045,.070,.030),.95,.5,.25,.3);mat('pele',(.060,.026,.014),.26,.5,9,.006,coat=.9);mat('olhoc',(.10,.004,.003),.05,.2,coat=1);mat('camisa',(.16,.17,.18),.55,.3,14,.006);mat('calca',(.030,.038,.055),.6,.3,14,.006);mat('pelecor',(.28,.15,.09),.45,.2,8);mat('cabelo',(.010,.008,.007),.35,.3,30,.01);mat('verdem',(.050,.062,.030),.5,.35,2,.003);mat('lonam',(.060,.064,.036),.9,.4,3,.012);mat('chapa',(.55,.58,.62),.24,.12,.8,met=1);mat('cortica',(.36,.21,.10),.95,.4,20,.004);mat('tinta',(.02,.02,.022),.7,0);mat('fita',(.62,.55,.34),.6,.1);mat('plaster',(.50,.47,.41),.9,.25,1.2,.003);mat('placa',(.02,.14,.06),.4,.1);mat('branco',(.82,.82,.80),.5,.03);mat('capad',(.48,.36,.17),.8,.15,6)
emi('janq',(1,.60,.25),5);emi('led2',(.55,1,.80),9);emi('estr',(.8,.9,1),4);emi('olhob',(1,.10,.03),0);emi('postl',(1,.62,.28),40)
def img(n,arq,rough=.85):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough;i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(A+'/telas/'+arq);t.links.new(i.outputs[0],b.inputs['Base Color']);MT[n]=m
for n,a in(('desenho','desenho.png'),('f0','f0.png'),('f1','f1.png'),('f2','f2.png')):img(n,a)
def folha(w,h,p,m,rot=(0,0,0),pai=None):
    o=malha('folha',[(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[(0,1,2,3)],m);uv=o.data.uv_layers.new()
    for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=q
    o.location=p;o.rotation_euler=rot;o.parent=pai;return o
# muro: reboco com tijolo aparente onde o ruido manda
def muro_mat():
    m=mat('muro',(.42,.39,.34),.88,.5,.8,.008,st=(1,1,.5));t=m.node_tree;N=t.nodes.new;L=t.links.new;b=t.nodes['Principled BSDF'];tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(1.5708,0,0);L(tc.outputs['Object'],mp.inputs[0]);br=N('ShaderNodeTexBrick');br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=.24;br.inputs['Row Height'].default_value=.085;br.inputs['Mortar Size'].default_value=.010;br.inputs['Color1'].default_value=(.27,.085,.040,1);br.inputs['Color2'].default_value=(.19,.060,.032,1);br.inputs['Mortar'].default_value=(.22,.20,.18,1);L(mp.outputs[0],br.inputs['Vector'])
    n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.55;n.inputs['Detail'].default_value=7;n.inputs['Roughness'].default_value=.6;L(tc.outputs['Object'],n.inputs['Vector']);r=N('ShaderNodeMapRange');r.inputs[1].default_value=.57;r.inputs[2].default_value=.585;L(n.outputs[0],r.inputs[0]);x=N('ShaderNodeMix');x.data_type='RGBA';ant=b.inputs['Base Color'].links[0].from_socket;L(r.outputs[0],x.inputs[0]);L(ant,x.inputs[6]);L(br.outputs[0],x.inputs[7]);L(x.outputs[2],b.inputs['Base Color'])
    bp=N('ShaderNodeBump');bp.inputs['Distance'].default_value=.02;bp.invert=True;L(r.outputs[0],bp.inputs['Height']);L(b.inputs['Normal'].links[0].from_socket,bp.inputs['Normal']);L(bp.outputs[0],b.inputs['Normal'])
muro_mat()
def capim(n,area,m,alt=(.15,.5),evita=None,sem=1,den=None):
    g=random.Random(sem);v=[];f=[]
    for i in range(n):
        x=g.uniform(area[0],area[1]);y=g.uniform(area[2],area[3])
        if evita and evita(x,y):continue
        if den:x+=g.gauss(0,.1);y+=g.gauss(0,.1)
        h=g.uniform(*alt);a=g.uniform(0,6.28);w=g.uniform(.004,.010);c=g.uniform(.05,.5)*h;dx,dy=math.cos(a),math.sin(a);b=len(v)
        for q in range(4):
            k=q/3;ww=w*(1-k*.9);X=x+dx*c*k*k;Y=y+dy*c*k*k;Z=h*(k-.12*k*k);v+=[(X-dy*ww,Y+dx*ww,Z),(X+dy*ww,Y-dx*ww,Z)]
        f+=[(b+2*q,b+2*q+1,b+2*q+3,b+2*q+2) for q in range(3)]
    return malha('capim',v,f,m,True)
def arvore(x,y,e=1,sem=0,fo=2600):
    g=random.Random(sem);barra((x,y,0),(x+.15*e,y,2.2*e),.13*e,'tronco');v=[];f=[];C=[]
    for i in range(7):a=i*.9+g.random();r=g.uniform(.5,1.3)*e;z=g.uniform(2.2,3.9)*e;C.append((x+r*math.cos(a),y+r*math.sin(a),z,g.uniform(.6,1.0)*e));barra((x+.15*e,y,2.0*e),C[-1][:3],.045*e,'tronco')
    for i in range(fo):
        c=g.choice(C);a=g.uniform(0,6.28);b=math.asin(g.uniform(-1,1));r=c[3]*g.random()**.35;p=Vector((c[0]+r*math.cos(a)*math.cos(b),c[1]+r*math.sin(a)*math.cos(b),c[2]+r*math.sin(b)*.75));u=Vector((g.gauss(0,1),g.gauss(0,1),g.gauss(0,1))).normalized()*.10*e;w=u.cross(Vector((g.gauss(0,1),g.gauss(0,1),g.gauss(0,1)))).normalized()*.055*e;k=len(v);v+=[p-u,p+w,p+u,p-w];f.append((k,k+1,k+2,k+3))
    return malha('copa',v,f,'folha')
def corpo(caps,m,vox=.016,suave=6,pai=None):
    """une capsulas (a,b,ra,rb) numa malha organica so"""
    v=[];f=[]
    for a,b,ra,rb in caps:
        a=Vector(a);b=Vector(b);d=b-a;L_0=d.length;q=d.to_track_quat('Z','Y') if L_0>1e-5 else Vector((0,0,1)).to_track_quat('Z','Y');P=[(ra*math.sin(t),-ra*math.cos(t)) for t in[i*math.pi/16 for i in range(9)]]+[(rb*math.cos(t),L_0+rb*math.sin(t)) for t in[i*math.pi/16 for i in range(9)]];k=len(v);n=20
        for r,z in P:v+=[tuple(a+q@Vector((max(r,.0005)*math.cos(j*math.tau/n),max(r,.0005)*math.sin(j*math.tau/n),z))) for j in range(n)]
        f+=[(k+i*n+j,k+i*n+(j+1)%n,k+(i+1)*n+(j+1)%n,k+(i+1)*n+j) for i in range(len(P)-1) for j in range(n)];f+=[tuple(k+j for j in range(n))[::-1],tuple(k+(len(P)-1)*n+j for j in range(n))]
    o=malha('corpo',v,f,m,True);o.parent=pai;r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=vox;r.use_smooth_shade=True;s=o.modifiers.new('s','SMOOTH');s.factor=.6;s.iterations=suave;return o
# ------------------------------------------------ lote
ARD=lambda x:-2.2+.10*x
G[0]='lote';cx((90,70,.2),(0,18,-.1),'terra');cx((26,.20,2.3),(12.4,4.2,1.15),'muro');cx((26.1,.30,.09),(12.4,4.2,2.33),'concreto',.01);cx((1.3,40,.010),(-2.1,4,.004),'terra',0,(0,0,-.10))
cam_=lambda x,y:abs(x+2.1+.10*(y-4))<.85+.25*math.sin(y*2.1+x) or 4.08<y<4.35 and x>-.7
capim(15000,(-8,9,-5,4.1),'mato',(.06,.30),cam_,1);capim(6500,(-8,9,-4,4.1),'mato2',(.10,.48),cam_,2);capim(3600,(-3.4,9,3.2,4.08),'mato',(.25,.85),cam_,3);capim(5000,(-14,-3.2,4,16),'mato',(.15,.6),cam_,4);capim(1400,(.6,3.6,2.3,3.5),'mato2',(.35,.80),None,5)
g=random.Random(3)
for i in range(45):s=g.uniform(.02,.07);cx((s,s*1.2,s*.7),(g.uniform(-3.4,-.6),g.uniform(-5,5),s*.12),'terra',s*.3,(g.random(),g.random(),g.random()*3))
for x,y,e,s in((-7,6.5,1.5,1),(-10,1.5,1.3,2),(7.5,8,1.6,3),(1.5,8.5,1.35,4),(-4.5,13,1.7,5),(13,7,1.5,6)):arvore(x,y,e,s)
def casa(x,y,w,d,h,c,rz=0,jan='vidro'):
    R=no((x,y,0),(0,0,rz));cx((w,d,h),(0,0,h/2),c,pai=R);t=.30;o=malha('telh',[(-w/2-.25,-d/2-.3,h-.02),(w/2+.25,-d/2-.3,h-.02),(w/2+.25,d/2+.3,h-.02),(-w/2-.25,d/2+.3,h-.02),(-w/2-.25,0,h+d*t),(w/2+.25,0,h+d*t)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(0,3,2,1)],'telha');o.parent=R
    cx((.8,.05,1.95),(-w*.20,-d/2-.01,.98),'tronco',pai=R)
    for s in((w*.24,) if w<6 else(w*.12,w*.36)):cx((1.15,.06,1.0),(s,-d/2-.01,1.5),'caixilho',pai=R);cx((1.0,.07,.85),(s,-d/2-.02,1.5),jan,pai=R);cx((.04,.08,.85),(s,-d/2-.03,1.5),'caixilho',pai=R)
for x,y,c,r in((-12,24,'cas1',.2),(-4,27,'cas2',0),(5,26,'cas3',-.1),(14,27,'cas4',.1)):casa(x,y,7,6,2.9,c,r)
G[0]='sombras'
def vulto(x,y,alt=1.65,fase=0,pai=None):
    s=alt/1.68;P=lambda a,b,c:(x+a*s,y+b*s,c*s);w=.20*math.sin(fase);return corpo([(P(0,0,1.0),P(0,0,1.38),.145*s,.165*s),(P(0,0,1.45),P(0,0,1.60),.05*s,.10*s),(P(-.08,0,.95),P(-.09,w,.50),.085*s,.06*s),(P(-.09,w,.50),P(-.09,w*1.9,.05),.06*s,.045*s),(P(.08,0,.95),P(.09,-w,.50),.085*s,.06*s),(P(.09,-w,.50),P(.09,-w*1.9,.05),.06*s,.045*s),(P(-.19,0,1.36),P(-.24,-w*.8,1.05),.05*s,.04*s),(P(-.24,-w*.8,1.05),P(-.25,-w*1.6,.80),.04*s,.035*s),(P(.19,0,1.36),P(.24,w*.8,1.05),.05*s,.04*s),(P(.24,w*.8,1.05),P(.25,w*1.6,.80),.04*s,.035*s),(P(0,.10,1.55),P(0,.13,1.25),.08*s,.04*s)],'preto',.03,2,pai)
VS=[]
for i,(x,h) in enumerate(((-.62,1.60),(0,1.66),(.62,1.55))):
    R=no((0,0,0),n='VS%d'%i);VS.append(R);R['q']=0
    for f_ in range(6):o=vulto(x,0,h,f_*math.tau/6+i,R);o['fr']=f_;o.visible_camera=False;o.visible_glossy=False
# criatura original, agachada
G[0]='criatura';CR=no((2.0,3.55,0),(0,0,-.55),n='CR')
corpo([((0,.05,.30),(0,-.05,.62),.125,.115),((0,-.05,.62),(0,-.13,.80),.060,.055),((-.07,.05,.28),(-.24,-.22,.44),.070,.050),((-.24,-.22,.44),(-.17,-.06,.06),.050,.032),((-.17,-.06,.06),(-.20,-.28,.03),.032,.022),((.07,.05,.28),(.24,-.22,.44),.070,.050),((.24,-.22,.44),(.17,-.06,.06),.050,.032),((.17,-.06,.06),(.20,-.28,.03),.032,.022),((-.12,-.05,.64),(-.30,-.20,.44),.044,.030),((-.30,-.20,.44),(-.20,-.42,.16),.030,.022),((.12,-.05,.64),(.30,-.20,.44),.044,.030),((.30,-.20,.44),(.22,-.40,.14),.030,.022)]+[((s*.20,-.42,.16),(s*.20+i*.045,-.50,.02),.014,.008) for s in(-1,1) for i in(-1,0,1)],'pele',.013,5,CR)
CC=no((0,-.16,.90),pai=CR,n='CC');corpo([((0,.05,.03),(0,-.02,.06),.165,.150),((-.06,-.05,-.02),(.06,-.05,-.02),.105,.105),((0,-.08,-.09),(0,-.09,-.10),.062,.055),((-.085,.02,.16),(-.10,.07,.19),.052,.036),((0,-.01,.19),(0,.05,.225),.052,.036),((.085,.02,.16),(.10,.07,.19),.052,.036)],'pele',.011,5,CC)
for s in(-1,1):
    o=rev([(.002,-.5),(.30,-.43),(.46,-.2),(.5,0),(.46,.2),(.30,.43),(.002,.5)],(s*.078,-.128,.030),'olhoc',(.10,s*.42,s*-.35),CC,24);o.scale=(.066,.045,.105);o=rev([(.002,-.5),(.30,-.43),(.46,-.2),(.5,0),(.46,.2),(.30,.43),(.002,.5)],(s*.079,-.131,.030),'olhob',(.10,s*.42,s*-.35),CC,24);o.scale=(.060,.043,.098);o.visible_diffuse=False;o['brilho']=1
# homem agachado na chuva, de lado, cabeca baixa (sem rosto)
G[0]='homem';HM=no((2.05,3.45,0),(0,0,2.15),n='HM')
corpo([((0,.02,.26),(0,-.10,.66),.155,.175),((-.10,-.10,.72),(.10,-.10,.72),.095,.095),((-.20,-.10,.70),(-.27,-.34,.52),.062,.050),((.20,-.10,.70),(.27,-.34,.52),.062,.050)],'camisa',.014,4,HM);corpo([((-.27,-.34,.52),(-.06,-.52,.46),.043,.032),((.27,-.34,.52),(.06,-.52,.44),.043,.032),((0,-.14,.78),(0,-.24,.86),.060,.058)],'pelecor',.012,4,HM)
corpo([((-.10,.02,.24),(-.15,-.38,.52),.105,.075),((-.15,-.38,.52),(-.14,-.24,.10),.070,.050),((.10,.02,.24),(.15,-.38,.52),.105,.075),((.15,-.38,.52),(.14,-.24,.10),.070,.050)],'calca',.014,4,HM);corpo([((-.14,-.24,.05),(-.14,-.44,.04),.050,.040),((.14,-.24,.05),(.14,-.44,.04),.050,.040)],'preto',.013,3,HM);corpo([((0,-.26,.95),(0,-.31,.90),.105,.095)],'pelecor',.012,4,HM);corpo([((0,-.235,.985),(0,-.285,.975),.112,.100),((0,-.18,.93),(0,-.20,.90),.085,.07)],'cabelo',.011,3,HM)
G[0]='chuva';CH=chuva(2600,(14,14),7,.0016,.30,f=.22);G[0]='nevl';NL=nevoeiro((40,34,10),(0,2,4.95),.012)
G[0]='luzlote';luz('raio','AREA',0,(.72,.84,1),(-6,-3,8),(2,4,1),size=2);luz('poste','SPOT',0,(1,.66,.34),(-3.6,5.2,5.6),(1.6,3.2,0),spot_size=1.5,spot_blend=.7,shadow_soft_size=.10);luz('fraca','AREA',0,(.45,.62,1),(5.6,1.0,3.2),(2,3.7,.6),size=1.0);luz('contra','SPOT',0,(.55,.70,1),(3.6,3.0,2.0),(2,3.6,.8),spot_size=1.1,spot_blend=.8,shadow_soft_size=.06)
# ------------------------------------------------ cidade
G[0]='cidade';g=random.Random(12);ALT=lambda x,y:2.6*math.sin(x*.045+1)+1.9*math.sin(y*.06)+.035*max(0,y-40)*6
n_=70;v=[];f=[]
for i in range(n_+1):
    for j in range(n_+1):X=-130+260*i/n_;Y=-20+240*j/n_;v.append((X,Y,ALT(X,Y)+(max(0,Y-125)*.15*(1+.5*math.sin(X*.05+.6)+.25*math.sin(X*.13))) ))
for i in range(n_):
    for j in range(n_):a=i*(n_+1)+j;f.append((a,a+n_+1,a+n_+2,a+1))
malha('terreno',v,f,'morro',True)
for r in range(12):
    for c in range(-11,12):
        x=c*9.5+g.uniform(-1,1)+(4 if r%2 else 0);y=8+r*10
        if abs(x-6)<9 and r in(5,6):continue
        q=len(GR['cidade']);casa(x,y,g.uniform(6,8.5),g.uniform(5.5,7),g.uniform(2.8,5.6),g.choice(('cas1','cas2','cas3','cas4')),g.uniform(-.05,.05),g.choice(('vidro','janq','janq')))
        R=GR['cidade'][q];R.location.z=ALT(x,y)-.5
        if g.random()<.30:arvore(x+4.8,y+g.uniform(-2,2),1.15,c*7+r,380);[setattr(o.location,'z',o.location.z+ALT(x,y)) for o in GR['cidade'][-9:]]
z0=ALT(6,64);cx((9,16,9),(6,68,z0+4.5),'cas4');o=malha('ti',[(1,59.5,z0+9),(11,59.5,z0+9),(11,76.5,z0+9),(1,76.5,z0+9),(6,59.5,z0+12.6),(6,76.5,z0+12.6)],[(0,1,4),(1,2,5,4),(2,3,5),(3,0,4,5)],'telha')
for s in(-1,1):cx((3.1,3.1,15),(6+s*4.2,59,z0+7.5),'cas4');cx((3.5,3.5,.35),(6+s*4.2,59,z0+15),'branco');rev([(2.1,0),(.05,5.4)],(6+s*4.2,59,z0+15.2),'telha',(0,0,.785),n=4);cx((.9,.1,1.9),(6+s*4.2,57.42,z0+12.3),'vidro');luz('ig%d'%s,'AREA',420,(1,.72,.40),(6+s*4,52,z0+1),(6+s*4,59,z0+9),size=1)
for r in range(0,12,2):
    for c in range(-5,6):x=c*19+5;y=3.5+r*10;h=ALT(x,y);barra((x,y,h),(x,y,h+6),.07,'ferro');cx((.5,.22,.1),(x,y-.3,h+6),'postl');(abs(c)<3 and r<8) and luz('ps','POINT',620,(1,.60,.26),(x,y-.3,h+5.7),shadow_soft_size=.1)
G[0]='nevc';NC=nevoeiro((250,230,60),(0,95,29),.0022)
# ------------------------------------------------ mesa com papeis
G[0]='mesa';cx((7,6,.1),(0,0,-.05),'mesa');G[0]='desenho';DS=no((0,0,.004),(0,0,.10));cx((.215,.285,.002),(0,0,0),'papel',pai=DS);folha(.205,.273,(0,0,.0014),'desenho',(0,0,0),DS)
G[0]='lapis'
for p,r,m in(((.155,.03),1.9,'amarelo'),((-.165,-.06),1.2,'tinta')):R=no((p[0],p[1],.006),(0,0,r));cil(.0038,.15,(0,0,0),m,(0,1.5708,0),R,6);rev([(.0038,0),(.0007,.018)],(.075,0,0),'papel',(0,1.5708,0),R,6)
cx((.045,.020,.012),(.135,-.10,.007),'branco',.004,(0,0,.6))
G[0]='jornal';JN=[]
for i,(t1,t2,ft) in enumerate((('GAZETA DO SUL DE MINAS','ET EM VARGINHA?','f0'),('DIÁRIO DA MANHÃ','MISTÉRIO EM MINAS','f1'),('THE MORNING POST','ALIEN IN BRAZIL?','f2'),('EL NOTICIERO','¿UN ET EN BRASIL?','f0'),('NOTÍCIAS DO DIA','O MUNDO QUER SABER','f2'))):
    R=no((0,0,0));JN.append(R);cx((.33,.50,.0035),(0,0,0),'papel',pai=R);z=.0020;txt(t1,(0,.218,z),.0165,'tinta',pai=R);cx((.30,.0008,.0003),(0,.209,z),'tinta',pai=R);txt(t2,(0,.168,z),.0300 if len(t2)<16 else .0262,'tinta',pai=R);cx((.30,.0008,.0003),(0,.155,z),'tinta',pai=R);folha(.20,.148,(-.05,.072,z),ft,(0,0,0),R);gg=random.Random(i)
    def col(x,w,y0,y1):
        y=y0
        while y>y1:
            X=x
            while X<x+w-.003:l=min(gg.uniform(.004,.013),x+w-X);cx((l,.0021,.0002),(X+l/2,y,z),'tinta',pai=R);X+=l+.0022
            y-=.0054
    col(.060,.090,.142,-.235);col(-.150,.098,-.012,-.235);col(-.045,.095,-.012,-.235)
# ------------------------------------------------ caminhoes
def caminhao(p,rz):
    R=no(p,(0,0,rz));B={'R':R};b=.035
    cx((1.05,2.15,.95),(2.55,0,1.45),'verdem',b,pai=R);cx((1.15,2.15,1.0),(1.45,0,1.55),'verdem',b,pai=R);o=malha('cab',[(.90,-1.05,2.0),(2.00,-1.05,2.0),(2.00,1.05,2.0),(.90,1.05,2.0),(.95,-.98,2.75),(1.78,-.98,2.75),(1.78,.98,2.75),(.95,.98,2.75)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'verdem');o.parent=R
    cx((.02,.90,.50),(1.915,-.48,2.38),'vidro',0,(0,-.28,0),R);cx((.02,.90,.50),(1.915,.48,2.38),'vidro',0,(0,-.28,0),R);[cx((.66,.02,.45),(1.38,s*1.035,2.36),'vidro',0,(s*-.09,0,0),R) for s in(-1,1)]
    for i in range(9):cx((.03,.05,.62),(3.09,-.44+i*.11,1.45),'ferro',pai=R)
    cx((.18,2.3,.24),(3.18,0,.80),'ferro',.02,pai=R)
    for s in(-1,1):
        cil(.13,.05,(3.10,s*.80,1.45),'farolc',(0,1.5708,0),R);cil(.155,.06,(3.085,s*.80,1.45),'ferro',(0,1.5708,0),R);cx((1.25,.42,.06),(2.45,s*.98,1.12),'verdem',.02,pai=R);barra((1.9,s*1.1,2.0),(2.05,s*1.35,2.25),.012,'ferro',R);cx((.03,.18,.28),(2.05,s*1.36,2.35),'ferro',.01,pai=R)
        for x in(2.45,-1.0,-2.15):
            cil(.52,.32,(x,s*.95,.52),'borracha',(1.5708,0,0),R,40);cil(.27,.34,(x,s*.95,.52),'verdem',(1.5708,0,0),R);cil(.10,.38,(x,s*.95,.52),'ferro',(1.5708,0,0),R)
            for j in range(20):a=j*math.tau/20;cx((.09,.33,.05),(x+.52*math.cos(a),s*.95,.52+.52*math.sin(a)),'borracha',0,(0,-a+1.5708,0),R)
        cx((.05,.14,.10),(-3.02,s*.98,1.02),'gv',.01,pai=R)
    cx((4.0,2.2,.16),(-1.05,0,1.12),'ferro',pai=R);[cx((4.0,.05,.55),(-1.05,s*1.10,1.45),'verdem',pai=R) for s in(-1,1)];[cx((.07,.09,.55),(-3.0+i*.8,s*1.13,1.45),'verdem',pai=R) for s in(-1,1) for i in range(6)];cx((4.0,2.16,.03),(-1.05,0,1.21),'tronco',pai=R)
    n=14;v=[];f=[]
    for i in range(27):
        x=-3.05+i*4.0/26;on=.030*math.cos(i*math.tau/6.5)
        for j in range(n+1):
            t=j/n;a=math.pi*t;y=-1.08*math.cos(a);zz=1.70+(1.45+on)*(math.sin(a)**.42);v.append((x,y*(1+on*.4),min(zz,3.22+on) if 0<j<n else 1.62))
    for i in range(26):
        for j in range(n):a=i*(n+1)+j;f.append((a,a+1,a+n+2,a+n+1))
    o=malha('lona',v,f,'lonam',True);o.parent=R;q=o.modifiers.new('s','SOLIDIFY');q.thickness=.02;cx((.03,2.1,1.9),(.93,0,2.2),'lonam',pai=R);B['cort']=[]
    for s in(-1,1):
        o=no((-3.07,s*1.06,3.10),pai=R);B['cort'].append(o);v=[];f=[]
        for i in range(25):
            for z in range(7):v.append((.045*math.sin(i*1.25+z*.15),-s*i*1.07/24,-z*.245))
        for i in range(24):
            for z in range(6):a=i*7+z;f.append((a,a+1,a+8,a+7))
        c=malha('cort',v,f,'lonam',True);c.parent=o
    return B
G[0]='estrada';cx((160,8.5,.1),(0,0,-.05),'asfalto');cx((160,60,.1),(0,34.2,-.09),'terra');cx((160,40,.1),(0,-24.2,-.09),'terra');[cx((2.2,.12,.006),(i*5,0,.002),'branco') for i in range(-14,15)];capim(7000,(-22,18,-9.5,-4.4),'mato',(.15,.7),None,7);capim(7000,(-26,22,4.4,10),'mato2',(.2,.9),None,8)
for i in range(13):arvore(-34+i*5.3,9.5+(i%3)*1.8,1.7+.25*(i%2),20+i,1500)
G[0]='frota';CA=[caminhao((0,-1.9,0),0),caminhao((-11,-1.9,0),0),caminhao((-22,-1.9,0),0)]
for i in range(3):
    for s in(-1,1):o=luz('far%d%d'%(i,s),'SPOT',1500,(1,.88,.66),(3.25,s*.8,1.45),(16,s*1.2,.1),spot_size=.75,spot_blend=.6,shadow_soft_size=.08);o.parent=CA[i]['R']
G[0]='chuva2';CH2=chuva(3200,(22,14),7,.0018,.34,f=.25);G[0]='nev';NE=nevoeiro((70,50,13),(0,0,6.4),.012)
G[0]='luzest';luz('lu1','AREA',1500,(.35,.52,1),(-8,-15,12),(0,0,1),size=3);luz('lu2','SPOT',0,(1,.85,.6),(-12,-3.4,2.0),(-2,-1.9,2.1),spot_size=.42,spot_blend=.6,shadow_soft_size=.08);luz('lu3','POINT',0,(.5,.65,1),(0.3,-1.9,2.6),shadow_soft_size=.2);luz('lu4','SPOT',0,(.45,.60,1),(9,8,6),(0,-1.9,1.6),spot_size=.9,spot_blend=.8,shadow_soft_size=.3)
# ------------------------------------------------ inquerito
G[0]='inq';FO=[];g=random.Random(4)
for i in range(70):R=no((g.uniform(-.004,.004),g.uniform(-.004,.004),.002+i*.0030),(0,0,g.uniform(-.035,.035)));FO.append(R);cx((.21,.297,.0025),(0,0,0),'papel',pai=R)
CP=no((0,0,.3));cx((.235,.32,.004),(0,0,0),'capad',.001,pai=CP);txt('INQUÉRITO POLICIAL MILITAR',(0,.085,.0022),.0148,'tinta',pai=CP);cx((.18,.0008,.0003),(0,.074,.0022),'tinta',pai=CP);txt('600 PÁGINAS',(0,.030,.0022),.020,'vermelho',pai=CP);txt('1997',(0,-.10,.0022),.018,'tinta',pai=CP)
G[0]='luzmesa'
for n in('m1','m2','m3'):luz(n,'AREA',0,(1,1,1),(0,0,1),(0,0,0),size=.3)
luz('abaj','SPOT',0,(1,.72,.42),(0,.2,1.1),(0,0,0),spot_size=1.1,spot_blend=.7,shadow_soft_size=.05).visible_glossy=False
# ------------------------------------------------ quadro
G[0]='pesq';cx((10,.1,7),(0,1.6,2.5),'plaster');cx((3.0,.07,2.0),(0,1.52,1.95),'tronco',.01);cx((2.86,.05,1.86),(0,1.49,1.95),'cortica');P_=[];g=random.Random(8)
for i,(x,z,m,w) in enumerate(((-1.0,2.55,'f0',.42),(-.30,2.62,'f1',.46),(.55,2.50,'f2',.44),(1.05,1.95,'f1',.36),(-.95,1.75,'desenho',.34),(-.15,1.95,'f0',.50),(.45,1.50,'papel',.30),(-.50,1.30,'papel',.28),(1.0,1.32,'f0',.36))):
    R=no((x,1.455,z),(0,g.uniform(-.08,.08),0));h=w*(1.33 if m in('desenho','papel') else .76);cx((w+.03,.004,h+.03),(0,0,0),'branco',pai=R);folha(w,h,(0,-.004,0),m,(1.5708,0,0),R)
    if m=='papel':[cx((w*g.uniform(.5,.85),.001,.006),(0,-.005,h*.36-j*.032),'tinta',pai=R) for j in range(int(h*22))]
    cil(.011,.03,(0,-.016,h/2-.02),'vermelho',(1.5708,0,0),R);P_.append((x,1.436,z+h/2-.02))
for a,b in((0,1),(1,2),(2,3),(0,4),(4,5),(5,1),(5,3),(5,6),(4,7),(7,6),(6,8),(3,8)):barra(P_[a],P_[b],.0028,'vermelho')
luz('pq1','SPOT',150,(1,.74,.46),(-1.5,-1.4,3.9),(-.1,1.5,1.9),spot_size=.75,spot_blend=.8,shadow_soft_size=.10);luz('pq2','AREA',16,(.45,.62,1),(3,-1.5,2),(0,1.5,1.8),size=1)
# ------------------------------------------------ memorial
G[0]='mem';cx((140,90,.2),(0,30,-.1),'concreto');cx((11,26,.03),(0,-3,.01),'reboco');capim(9000,(-24,-6,-6,20),'mato',(.05,.16),None,9);capim(9000,(6,24,-6,20),'mato',(.05,.16),None,10)
rev([(.3,0),(5.6,.35),(8.2,1.35),(8.45,1.62),(8.2,1.85),(5.8,2.65),(3.9,3.1),(3.8,3.2)],(0,15,4.4),'chapa',n=96);rev([(3.8,0),(3.5,1.05),(2.6,1.9),(1.3,2.4),(.05,2.55)],(0,15,7.55),'vidro',n=72)
for i in range(48):a=i*math.tau/48;cx((.16,.30,.10),(8.43*math.cos(a),15+8.43*math.sin(a),6.02),'led2',0,(0,0,a))
for i in range(6):a=i*math.tau/6+.3;barra((4.6*math.cos(a),15+4.6*math.sin(a),4.9),(6.2*math.cos(a),15+6.2*math.sin(a),0),.17,'chapa')
cil(2.6,4.6,(0,15,2.3),'branco',n=64)
for i in range(9):a=-1.5708+(i-4)*.17;cx((.40,.05,2.6),(2.62*math.cos(a),15+2.62*math.sin(a),1.5),'janq',0,(0,0,a+1.5708))
cx((5.4,.35,1.0),(0,4.2,.65),'branco',.03);txt('MEMORIAL DO ET',(0,4.015,.50),.50,'placa',(1.5708,0,0))
for x,y,e,s in((-13,12,1.7,41),(14,14,1.8,42),(-17,4,1.5,43),(17,5,1.5,44),(-10,26,1.8,45),(11,28,1.9,46)):arvore(x,y,e,s,2200)
for s in(-1,1):luz('md%d'%s,'SPOT',2600,(.62,.95,.85),(s*7,5,.3),(s*3,14,6),spot_size=1.0,spot_blend=.6,shadow_soft_size=.1);luz('ml%d'%s,'AREA',22,(1,.74,.44),(s*2.2,1.6,.4),(s*1.0,4.2,.8),size=.5)
G[0]='ceuest';g=random.Random(1)
for i in range(260):a=g.uniform(-1.3,1.3);e=g.uniform(.05,1.2);r=300;k=g.uniform(.10,.34);cx((k,k,k),(r*math.sin(a)*math.cos(e),r*math.cos(a)*math.cos(e),r*math.sin(e)),'estr')
# ------------------------------------------------ atuacao
def noite_(f=1.,c=(.012,.022,.052),es=.20):ceu(c,f);sol(es,(.45,.62,1),(-.5,-.7,.9))
def raios(u,ts):return sum(math.exp(-max(0,u-t)*8)*(u>=t)*(.6+.4*math.sin(u*70)) for t in ts)
def sombra(u,y,v=6.0):
    f=int((u*v)%6)
    for R in VS:
        R.location=(-2.15-.10*(y-4),y,0)
        for o in R.children:o.hide_render=o['fr']!=f
def cria(u,ol=0,br=0):E('olhob',br);CC.rotation_euler=(.05*math.sin(u*1.3),0,ol+.03*math.sin(u*1.9));CR.scale=(1,1,1+.010*math.sin(u*2.4))
Q=json.load(open(A+'/marcos.json'))
dg=bpy.context.evaluated_depsgraph_get()
for o in list(bpy.data.objects):  # aplica a uniao das capsulas uma vez so
    if o.type=='MESH' and any(q.type=='REMESH' for q in o.modifiers):
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me
        for q in me.polygons:q.use_smooth=True
LUZES=('raio','poste','fraca','contra','lu2','lu3','lu4','m1','m2','m3','abaj')
def cena(n,u,d):
    k=u/d;e=ss(0,d,u);visivel(VIS[n]);sol(0);CD.clip_start=.5 if n in('comboio','cacamba','vazio','homem') else .01;padrao(0);E('farolc',26);E('gv',5);E('olhob',0)
    for l in LUZES:L_(l,0)
    if n=='andar':
        ceu(None,.085,9,-52);sol(3.4,(1,.66,.38),(.30,-1,.50));S.view_settings.exposure=.25;y=lp(-2.6,-.9,k);sombra(u,y);NL.inputs['Density'].default_value=.006
        olha(Vector((lp(-2.0,-2.05,k),lp(-4.6,-2.9,k),1.62))+mao(u,.022)+Vector((0,0,.03*abs(math.sin(u*6)))),(-2.25,lp(3.6,5.2,k),.55),25,4,(-2.2,2.5,.3),.015*math.sin(u*6))
    if n=='ver':
        ceu((.07,.10,.15),1.5);S.view_settings.exposure=.65;NL.inputs['Density'].default_value=.010;L_('contra',9);L_('fraca',9);cria(u,-.30*ss(.5,1.3,u),lp(0,.35,ss(.5,1.2,u)))
        olha(Vector((lp(-1.3,-.2,e),lp(-.4,.9,e),1.45))+mao(u,.035),(2.0,3.6,lp(.80,.66,e)),lp(34,52,e),2.4,(1.9,3.45,.8),.02*math.sin(u*3))
    if n=='correr':
        ceu(None,.085,9,-52);sol(2.6,(1,.66,.38),(.30,-1,.50));S.view_settings.exposure=.15;NL.inputs['Density'].default_value=.006;sombra(u,lp(1.0,9.5,k),14)
        olha(Vector((-2.05-.10*lp(-5,3.5,k),lp(-1.2,7.4,k),1.48+.10*abs(math.sin(u*10.5))))+mao(u*3.2,.075),(-2.6+.5*math.sin(u*5.2),lp(6,16,k),lp(.85,1.1,k)),21,4,(-2.4,lp(3,12,k),.5),.085*math.sin(u*10.5))
    if n=='cidade':
        ceu(None,.060,1.2,-70);sol(.25,(1,.60,.42),(-.9,.1,.12));S.view_settings.exposure=.75;E('janq',3);E('postl',8);olha((lp(-9,-4,k),lp(-26,-19,k),lp(20,23.5,k)),(lp(3,5,k),62,lp(8.5,8,k)),33,8,(6,60,10))
    if n=='relato':
        ceu((.02,.025,.035),1);S.view_settings.exposure=.25;L_('m1',2.6,(1,.74,.46),(-.55,.40,.55),(0,0,0)).data.size=.10;L_('m2',.5,(.45,.62,1),(.6,-.3,.5),(0,0,0))
        olha((lp(.10,.02,e),lp(-.31,-.25,e),lp(.46,.37,e)),(0,lp(.0,.035,e),0),43,4,(0,.02,0),lp(-.10,.06,e))
    if n=='jornal':
        ceu((.02,.025,.035),1);S.view_settings.exposure=.25;L_('m1',5.5,(1,.76,.50),(-.75,.62,.85),(0,0,0)).data.size=.16;L_('m2',1.3,(.45,.62,1),(.9,-.5,.8),(0,0,0));P0=((-.05,.07,.22),(.13,-.09,-.26),(-.14,-.12,.13),(.09,.10,-.12),(.0,-.02,.07))
        for i,R in enumerate(JN):
            t=Q['j%d'%i];q=min(1,max(0,(u-t+.34)/.34));qq=1-(1-q)**2;R.location=(P0[i][0]+.32*(1-qq),P0[i][1]-.22*(1-qq),.004+i*.0052+.55*(1-q)**1.3);R.rotation_euler=(.45*(1-q),.35*(1-q),P0[i][2]+1.1*(1-qq));R.scale=(1,)*3 if q>0 else (.001,)*3
        olha((lp(.05,-.02,k),lp(-.27,-.18,k),lp(.78,.92,k)),(0,.01,0),33,4.5,(0,0,.02),-.06+.10*k)
    if n=='comboio':
        noite_(1.,(.014,.026,.060),.3);S.view_settings.exposure=.85;NE.inputs['Density'].default_value=.013;chove(CH2,u,(0,-5));tx=lp(-9,8,k);L_('lu4',650);E('farolc',40)
        for i,B in enumerate(CA):B['R'].location=(tx-10.5*i,-1.9,.012*math.sin(u*19+i));[setattr(c,'rotation_euler',(0,0,0)) for c in B['cort']]
        olha(Vector((lp(9.5,8.4,k),-10.0,lp(1.0,1.3,k)))+mao(u,.02),(lp(-3.0,4.4,k),-1.9,1.9),28,2.8,(tx+2,-1.9,1.5))
    if n in('cacamba','vazio'):
        for B in CA[1:]:B['R'].location=(80,0,0)
        B=CA[0]
    if n=='cacamba':
        noite_(1.,(.014,.026,.060),.3);S.view_settings.exposure=1.25;NE.inputs['Density'].default_value=.007;chove(CH2,u,(-6,-3));B['R'].location=(0,-1.9,.010*math.sin(u*21));ab=.10+.04*math.sin(u*5.3)+.55*ss(1.0,1.9,u)*(1-ss(d-.7,d-.3,u));r=raios(u,(Q['r1'],Q['r1']+.25));L_('lu3',40*r);L_('lu4',500+2500*r)
        for s,c in zip((-1,1),B['cort']):c.rotation_euler=(0,.04*math.sin(u*7+s),s*ab)
        olha(Vector((lp(-11.5,-8.0,e),lp(-3.0,-2.4,e),lp(1.9,2.0,e)))+mao(u,.025),(-2.8,-1.9,2.0),36,2.8,(-3.0,-1.9,2.1))
    if n=='inquerito':
        ceu((.02,.025,.035),1);S.view_settings.exposure=.3;L_('abaj',26,None,(-.35,.38,.95),(0,0,.1));L_('m2',1.6,(.40,.58,1),(.75,-.45,.55),(0,0,.1));q=ss(.15,d*.70,u)
        for i,R in enumerate(FO):t=q*73-i;R.scale=(1,)*3 if t>0 else (.001,)*3;R.location.z=.002+i*.0030+.06*max(0,1-t/2.6)
        c=ss(d*.68,d*.82,u);CP.location=(0,0,lp(.55,.214,c*c));CP.rotation_euler=(.4*(1-c),0,.05+.6*(1-c));olha((lp(.34,.15,e),lp(-.58,-.40,e),lp(.17,.62,e)),(0,lp(0,.02,e),lp(.05,.19,e)),36,4,(0,-.08,lp(.05,.205,e)))
    if n=='homem':
        r=raios(u,(Q['raio'],Q['raio']+.22,Q['raio']+2.1));noite_(1,(.016,.026,.050),.12);S.view_settings.exposure=.30;NL.inputs['Density'].default_value=.014;L_('raio',2600*r);L_('poste',1700);L_('fraca',60);chove(CH,u,(1.5,1));HM.scale=(1,1,1+.008*math.sin(u*2.2))
        olha(Vector((lp(-1.6,-.5,e),lp(-1.0,.3,e),lp(1.5,1.25,e)))+mao(u,.012),(2.0,3.7,.72),40,2.8,(1.95,3.5,.7))
    if n=='vazio':
        noite_(1.,(.014,.026,.060),.3);S.view_settings.exposure=.9;NE.inputs['Density'].default_value=.006;chove(CH2,u,(-6,-3));B['R'].location=(0,-1.9,0);ab=ss(.1,1.0,u);L_('lu2',lp(300,2600,ab));L_('lu4',500)
        for s,c in zip((-1,1),B['cort']):c.rotation_euler=(0,.03*math.sin(u*4+s),s*(.10+1.35*ab))
        olha(Vector((lp(-9.6,-6.8,e),lp(-2.3,-1.9,e),2.1))+mao(u,.012),(-2.2,-1.9,2.1),33,3.2,(-2.6,-1.9,1.9))
    if n=='pesquisa':
        ceu((.015,.02,.03),1);S.view_settings.exposure=.3;q=ss(0,d*.55,u);w=ss(d*.5,d,u);olha(Vector((lp(lp(-.75,-.20,q),.0,w),lp(lp(.35,.10,q),-2.0,w),lp(lp(2.35,1.95,q),1.85,w)))+mao(u,.006),(lp(lp(-.85,-.15,q),.0,w),1.5,lp(lp(2.30,1.90,q),1.95,w)),33,2.8,rol=lp(.05,0,w))
    if n=='memorial':
        ceu(None,.055,2.0,40);S.view_settings.exposure=.75;E('led2',8+2*math.sin(u*3));E('janq',1.6);olha((lp(5.5,-1.5,e),lp(-10.5,-9.0,e),lp(.8,1.5,e)),(lp(.6,0,e),12,lp(4.0,4.4,e)),25,5,(0,8,2))
    if n=='escolha':
        ceu((.015,.02,.03),1);S.view_settings.exposure=.25;b=ss(Q['inq']-.35,Q['inq']+.15,u);DS.location=(-.155,0,.004)
        for i,R in enumerate(FO):R.scale=(1,)*3;R.location=(.165,0,.002+i*.0030)
        CP.location=(.165,0,.214);CP.rotation_euler=(0,0,-.06);L_('abaj',30,None,(0,.30,1.15),(lp(-.17,.18,b),0,.05));L_('m2',1.1,(.40,.58,1),(.5,-.6,.7),(0,0,0));olha((lp(-.07,.07,b),lp(-.56,-.50,k),lp(.86,.80,k)),(lp(-.05,.06,b),.0,.06),31,4.5,(lp(-.15,.16,b),0,lp(0,.2,b)))
    if n=='caminho':
        noite_(1,(.010,.020,.048),.45);S.view_settings.exposure=1.0;NL.inputs['Density'].default_value=.016;L_('poste',1100);L_('contra',3);cria(u,-.35,0)
        olha(Vector((-2.05,lp(-5.2,-2.2,k),1.60+.028*abs(math.sin(u*4.6))))+mao(u,.026),(lp(-2.3,.6,ss(d*.45,d*.9,u)),lp(4,3.8,k),lp(.9,.95,k)),26,3.2,(-.5,3.4,.8),.014*math.sin(u*4.6))
    if n=='fim':
        noite_(1,(.010,.020,.048),.28);S.view_settings.exposure=.75;NL.inputs['Density'].default_value=.008;L_('poste',900);L_('contra',4);S.view_settings.exposure=1.1;ab=ss(Q['olho'],Q['olho']+.12,u);cria(u,-.35,1.1*ab*(0 if Q['olho']+.9<u<Q['olho']+1.0 else 1))
        olha(Vector((lp(-1.2,-.7,k),lp(-2.4,-1.6,k),1.35))+mao(u,.008),(1.5,3.9,lp(1.35,1.25,k)),30,2.8,(1.9,3.4,.9))
VIS=dict(andar=['lote','sombras','luzlote','nevl'],ver=['lote','criatura','luzlote','nevl'],correr=['lote','sombras','luzlote','nevl'],cidade=['cidade','nevc'],relato=['mesa','desenho','lapis','luzmesa'],jornal=['mesa','jornal','luzmesa'],comboio=['estrada','frota','chuva2','nev','luzest'],cacamba=['estrada','frota','chuva2','nev','luzest'],inquerito=['mesa','inq','luzmesa'],homem=['lote','homem','chuva','luzlote','nevl'],vazio=['estrada','frota','chuva2','nev','luzest'],pesquisa=['pesq'],memorial=['mem'],escolha=['mesa','inq','desenho','luzmesa'],caminho=['lote','criatura','luzlote','nevl','ceuest'],fim=['lote','criatura','luzlote','nevl','ceuest'])
MOV=[B['R'] for B in CA]+[c for B in CA for c in B['cort']]+JN+FO+[CP,CH,CH2]
roda(cena,MOV)
