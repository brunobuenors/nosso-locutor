from extra import *
mat('lataria',(.62,.63,.62),.30,.10,1.2,coat=.6);mat('faixa',(.03,.11,.30),.30,.1,coat=.6);mat('asf',(.055,.056,.060),.62,.4,1.5,.006,poca=True);mat('calcada',(.24,.23,.215),.85,.35,2,.008);mat('banco',(.05,.10,.20),.5,.2);mat('pisob',(.07,.07,.075),.6,.3);mat('inox',(.60,.60,.60),.20,.1,met=1);mat('petv',(.34,.008,.018),.5,.25,14,sub=.15);mat('papelb',(.66,.60,.50),.8,.1);emi('batom',(.80,.012,.05),1.3);mat('paredes',(.30,.27,.22),.9,.15,1.2,.002);mat('sofa',(.09,.075,.065),.95,.3,9,.004);mat('pedra',(.40,.38,.34),.88,.4,1.0,.008);mat('mont',(.030,.055,.030),.95,.6,.12,1.0);mat('tapete',(.16,.05,.04),.98,.3,20,.003)
g_=bpy.data.materials.new('vj');g_.use_nodes=True;b_=g_.node_tree.nodes['Principled BSDF'];b_.inputs['Transmission Weight'].default_value=1;b_.inputs['Roughness'].default_value=.03;b_.inputs['Base Color'].default_value=(.55,.62,.62,1);b_.inputs['IOR'].default_value=1.03;MT['vj']=g_
emi('lumb',(1,.90,.70),3);emi('dest',(1,.55,.08),0);emi('farb',(1,.92,.78),8);emi('freio',(1,.03,.02),4);emi('tela',(1,1,1),1.1,'telas/tv.png');emi('chama',(1,.50,.14),14);emi('postl',(1,.62,.28),30)
# ------------------------------------------------ onibus (frente para +x, porta do lado -y)
def onibus(p,rz=0):
    R=no(p,(0,0,rz),n='BUS');L=5.5;W=1.25
    for s in(-1,1):
        if s>0:cx((11,.05,1.05),(0,s*W,.92),'lataria',pai=R);cx((11,.055,.24),(0,s*W,1.16),'faixa',pai=R)
        else:
            cx((8.85,.05,1.05),(-1.075,s*W,.92),'lataria',pai=R);cx((8.85,.055,.24),(-1.075,s*W,1.16),'faixa',pai=R);cx((.95,.05,1.05),(5.02,s*W,.92),'lataria',pai=R);cx((.95,.055,.24),(5.02,s*W,1.16),'faixa',pai=R)
        cx((11,.05,.55),(0,s*W,2.72),'lataria',.01,pai=R)
        for i in range(9):
            x=-5.45+i*1.26
            if s<0 and 3.35<x<4.5:continue
            cx((.09,.06,1.05),(x,s*W,1.95),'preto',pai=R)
        for i in range(8):
            x=-4.82+i*1.26
            if s<0 and x>3.3 and x<4.6:continue
            cx((1.17,.012,1.0),(x,s*W,1.95),'vj',pai=R);cx((1.17,.03,.03),(x,s*W,2.14),'preto',pai=R)
    cx((11,2.5,.06),(0,0,3.0),'lataria',.02,pai=R);cx((11,2.45,.06),(0,0,.66),'pisob',pai=R);cx((11,2.42,.03),(0,0,2.93),'papelb',pai=R)
    cx((.06,2.5,1.05),(-L,0,.92),'lataria',pai=R);cx((.06,2.5,.60),(-L,0,2.70),'lataria',pai=R);cx((.012,2.3,1.0),(-L,0,1.92),'vj',pai=R)
    cx((.08,2.5,.95),(L,0,.87),'lataria',.03,pai=R);cx((.085,2.5,.20),(L,0,1.18),'faixa',.02,pai=R);cx((.10,2.5,.50),(L,0,2.78),'preto',.03,pai=R);o=cx((.012,2.36,1.22),(L+.01,0,1.96),'vj',pai=R);[cx((.06,.07,1.25),(L,s*1.21,1.95),'preto',pai=R) for s in(-1,1)]
    txt('174  CENTRAL',(L+.055,-.0,2.69),.24,'dest',(1.5708,0,1.5708),R);cx((.16,2.5,.28),(L+.03,0,.44),'preto',.03,pai=R)
    for s in(-1,1):
        cil(.12,.05,(L+.045,s*.90,.80),'farb',(0,1.5708,0),R);cx((.05,.14,.26),(-L-.03,s*1.08,.95),'freio',.01,pai=R)
        for x in(-3.2,3.0) if s>0 else(-3.2,2.55):cil(.50,.30,(x,s*1.10,.50),'borracha',(1.5708,0,0),R,40);cil(.27,.32,(x,s*1.10,.50),'lata',(1.5708,0,0),R);cx((1.25,.07,.10),(x,s*1.25,1.05),'preto',.03,pai=R)
    # porta dianteira de duas folhas
    D=[]
    for i,(x,s) in enumerate(((3.37,1),(4.54,-1))):
        o=no((x,-W,.45),pai=R,n='PT%d'%i);D.append(o);cx((.57,.035,2.10),(s*.285,0,1.05),'preto',pai=o);cx((.44,.045,1.75),(s*.285,0,1.10),'vj',pai=o)
    cx((1.15,.5,.05),(3.95,-1.0,.42),'inox',pai=R)
    for i in range(7):
        x=-4.7+i*1.0
        for y in(-.95,-.52,.52,.95):cx((.42,.40,.08),(x,y,1.10),'banco',.03,pai=R);cx((.07,.40,.62),(x-.20,y,1.42),'banco',.03,(0,-.12,0),R);barra((x-.22,y-.15,1.72),(x-.22,y+.15,1.72),.012,'inox',R);barra((x,y,.68),(x,y,1.08),.02,'inox',R)
        if i%2:barra((x-.22,-.33,1.1),(x-.22,-.33,2.9),.016,'inox',R);barra((x-.22,.33,1.1),(x-.22,.33,2.9),.016,'inox',R)
    for y in(-.33,.33):barra((-5,y,2.62),(3.6,y,2.62),.016,'inox',R)
    for x in(-3.6,-1,1.6,4.2):cx((.9,.14,.03),(x,0,2.90),'lumb',pai=R);o=luz('bl%d'%int(x*10),'AREA',0,(1,.88,.68),(x,0,2.85),(x,0,0),size=.6);o.parent=R
    R2=no((4.55,.62,0),pai=R);cx((.45,.45,.1),(0,0,1.15),'banco',.03,pai=R2);cx((.08,.45,.7),(-.22,0,1.5),'banco',.03,pai=R2);rev([(.20,-.01),(.215,0),(.20,.01),(.19,0)],(.52,0,1.45),'preto',(0,-.6,0),R2,30);cx((.35,2.3,.35),(5.2,0,1.25),'preto',.04,pai=R)
    return R,D
G[0]='bus';BUS,PT=onibus((0,0,0))
G[0]='rua';cx((140,11,.1),(0,0,-.05),'asf')
for s in(-1,1):cx((140,4.2,.18),(0,s*7.6,.06),'calcada');cx((140,.16,.20),(0,s*5.5,.07),'concreto',.02)
cx((140,40,.1),(0,-29.6,.05),'calcada');cx((140,60,.1),(0,42,.0),'terra');[cx((2.4,.11,.006),(i*5,3.2,.002),'papel') for i in range(-12,13)]
cx((140,.35,3.0),(0,9.9,1.5),'muro');g=random.Random(5)
for i in range(15):arvore(-38+i*5.6,8.2+.5*(i%2),1.75+.2*(i%3),80+i,1900)
for i in range(6):arvore(-30+i*13,12.5,2.5,120+i,2200)
for x in(-16,2,20):barra((x,6.3,0),(x,6.3,7.2),.07,'ferro');barra((x,6.3,7.1),(x,4.9,7.5),.045,'ferro');cx((.22,.6,.10),(x,4.75,7.5),'postl',.02);luz('pos%d'%x,'SPOT',0,(1,.62,.30),(x,4.7,7.4),(x,3.5,0),spot_size=2.1,spot_blend=.8,shadow_soft_size=.12)
predio(-20,22,24,6,'reboco2',sem=4);predio(8,24,24,7,'reboco',sem=9);predio(36,22,24,6,'reboco2',sem=2)
G[0]='oposto'
for i in range(7):arvore(-26+i*8,-9.5,1.9,150+i,1500)
G[0]='cerco';V1=carro((8.9,-2.4,0),2.5,'carro');V2=carro((-8.6,-3.3,0),.5,'carro');V3=carro((-4.2,-6.5,0),.1,'carro2')
for x,y,h in((-3.4,-9.6,1.5),(-1.2,-10.3,1.62),(1.3,-9.7,1.5),(3.4,-10.4,1.6)):filmadora((x,y,0),(2.5,0,1.8),h)
for i in range(-7,8):cil(.02,1.0,(i*1.5,-8.2,.5),'ferro');cil(.12,.03,(i*1.5,-8.2,.02),'ferro')
for i in range(-7,7):cx((1.5,.006,.075),(i*1.5+.75,-8.2,.93),'amarelo')
for i,(x,y,c,nm) in enumerate(((8.8,-2.3,(1,.03,.02),'gv1'),(9.0,-2.5,(.06,.16,1),'ga1'),(-8.7,-3.2,(1,.03,.02),'gv2'),(-8.5,-3.4,(.06,.16,1),'ga2'))):luz(nm,'POINT',0,c,(x,y,2.1),shadow_soft_size=.1)
luz('ref1','SPOT',0,(.85,.93,1),(-5,-10.5,3.2),(1,-1,1.6),spot_size=.7,spot_blend=.5,shadow_soft_size=.1);luz('ref2','SPOT',0,(.85,.93,1),(8,-10.5,3.2),(3.5,-1,1.5),spot_size=.6,spot_blend=.5,shadow_soft_size=.1)
G[0]='nev';NV=nevoeiro((70,26,14),(0,-2,6.9),.008)
# ------------------------------------------------ rosas
def rosa(R,p,rot,sem,ab=1):
    g=random.Random(sem);k=no(p,rot,pai=R);barra((0,0,0),(0,0,-.34),.0032,'folha',k)
    for an,(n,r,inc) in enumerate(((5,.030,1.05),(5,.026,.72),(4,.021,.45),(3,.014,.20))):
        for j in range(n):
            a=j*6.283/n+an*.7;v=[];f=[]
            for q in range(5):
                for w in range(5):t=q/4;y=(w/4-.5)*1.5;rr=r*(.25+.75*t**.7)*(.75+.35*ab);z=r*1.35*t;v.append((rr*math.cos(y)*(.55+inc*.45*t),rr*math.sin(y),z*(1.12-inc*.28)-.004*abs(w-2)*t))
            for q in range(4):
                for w in range(4):m=q*5+w;f.append((m,m+1,m+6,m+5))
            o=malha('pet',v,f,'petv',True);o.parent=k;o.rotation_euler=(0,0,a)
    for j in range(2):o=malha('fo',[(0,0,0),(.03,.016,.006),(.075,0,0),(.03,-.016,.006)],[(0,1,2,3)],'folha',True);o.parent=k;o.location=(0,0,-.09-.07*j);o.rotation_euler=(.3,-.5,j*2.6+g.random())
    return k
def buque(p,rot):
    R=no(p,rot,n='BQ');g=random.Random(3)
    for i in range(9):a=i*2.4;r=.030*math.sqrt(i+.4);rosa(R,(r*math.cos(a),r*math.sin(a),.30-.012*i*.5),(r*3.2*math.sin(a)*-1,r*3.2*math.cos(a),a),i)
    v=[];f=[];n=26
    for i in range(6):
        for j in range(n):a=j*math.tau/n;t=i/5;r=.018+.105*t+.010*math.sin(a*5+i)*t;v.append((r*math.cos(a),r*math.sin(a),-.06+.34*t+.03*math.sin(a*3)*t))
    for i in range(5):
        for j in range(n-3):f.append((i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j))
    o=malha('emb',v,f,'papelb',True);o.parent=R;cil(.024,.022,(0,0,-.03),'petv',pai=R);return R
G[0]='ponto';cx((1.9,.42,.06),(-7.2,-5.95,.62),'mesa',.015);[cx((.07,.36,.50),(-7.2+s*.75,-5.95,.35),'ferro',pai=None) for s in(-1,1)];BQ1=buque((-7.35,-5.92,.735),(1.36,0,1.15))
G[0]='chaorosa';BQ2=buque((2.0,-3.2,.09),(1.42,0,.7));g=random.Random(7);PE=[]
for i in range(34):a=g.uniform(0,6.28);r=.18+.75*g.random()**.8;v=[(.022*math.cos(q*.785)*(1.2 if q%4==0 else 1),.018*math.sin(q*.785),.006*math.cos(q*1.57)) for q in range(8)];o=malha('pt',v,[tuple(range(8))],'petv',True);o.location=(2.25+r*math.cos(a),-3.0+r*math.sin(a),.006);o.rotation_euler=(g.uniform(-.3,.3),g.uniform(-.3,.3),a*3)
# ------------------------------------------------ vultos so em sombra
G[0]='vultos'
for i,(x,y,h) in enumerate(((3.80,-1.62,1.66),(4.02,-1.30,1.78))):
    s=h/1.68;P=lambda a,b,c:(x+a*s,y+b*s,c*s+.05);o=corpo([(P(0,0,1.0),P(0,0,1.38),.145*s,.165*s),(P(0,0,1.45),P(0,0,1.60),.05*s,.10*s),(P(-.08,0,.95),P(-.09,0,.05),.085*s,.05*s),(P(.08,0,.95),P(.09,0,.05),.085*s,.05*s),(P(-.19,0,1.36),P(-.26,-.05,.85),.05*s,.035*s),(P(.19,0,1.36),P(.10,-.24,1.20),.05*s,.035*s)],'preto',.02,2);o.visible_camera=False
luz('port','SPOT',0,(1,.80,.55),(4.0,.9,2.55),(3.9,-3.4,0),spot_size=1.15,spot_blend=.4,shadow_soft_size=.04)
# ------------------------------------------------ sala com tv
G[0]='sala';cx((8,8,.1),(0,0,-.05),'mesa');cx((8,.1,5),(0,2.0,2.5),'paredes');cx((3.2,2.2,.02),(0,-.4,.01),'tapete');cx((1.5,.55,.55),(0,1.45,.28),'mesa',.015);cx((.92,.62,.76),(0,1.48,.95),'preto',.05);o=folha(.76,.57,(0,1.155,.97),'tela',(1.5708,0,0));[barra((0,1.6,1.33),(s*.35,1.7,1.95),.004,'lata') for s in(-1,1)];cx((1.9,.85,.42),(0,-1.55,.25),'sofa',.07);cx((1.9,.25,.55),(0,-1.98,.62),'sofa',.08);[cx((.22,.9,.62),(s*1.02,-1.55,.34),'sofa',.07) for s in(-1,1)];cil(.04,.10,(-.45,.55,.47),'papel');cx((.95,.55,.05),(0,.52,.40),'mesa',.01);[cx((.05,.05,.38),(i*.42,.52+j*.22,.2),'mesa') for i in(-1,1) for j in(-1,1)];luz('tvl','AREA',0,(.55,.70,1),(0,1.0,.97),(0,-2,.6),size=.6);cx((.5,.03,.36),(1.35,1.94,1.75),'papelb',.01);folha(.42,.28,(1.35,1.92,1.75),'paredes',(1.5708,0,0))
# ------------------------------------------------ batom no vidro
G[0]='batom'
def risca(pts,m='batom',r=.0145):
    for a,b in zip(pts,pts[1:]):barra(a,b,r,m)
LET={'À':[[(0,0),(.35,1),(.7,0)],[(.15,.38),(.55,.38)],[(.15,1.35),(.38,1.15)]],'S':[[(.6,.88),(.35,1),(.08,.82),(.18,.56),(.5,.46),(.62,.2),(.35,0),(.02,.12)]],'6':[[(.55,.95),(.22,.72),(.06,.35),(.2,.02),(.5,.05),(.58,.32),(.35,.5),(.1,.38)]],'D':[[(.05,0),(.05,1),(.4,.9),(.6,.5),(.4,.08),(.05,0)]],'A':[[(0,0),(.35,1),(.7,0)],[(.15,.38),(.55,.38)]],'T':[[(0,1),(.7,.98)],[(.35,1),(.33,0)]],'R':[[(.05,0),(.05,1),(.45,.9),(.5,.62),(.08,.5),(.6,0)]],'E':[[(.55,1),(.05,1),(.05,0),(.58,.02)],[(.05,.52),(.45,.52)]]}
g=random.Random(2)
def escreve(t,x,z,h):
    for c in t:
        if c!=' ':
            for tr in LET[c]:risca([(5.53,(x+p*h*.85)+g.uniform(-.004,.004),z+q*h+g.uniform(-.006,.006)) for p,q in tr])
        x+=h*(.80 if c!=' ' else .5)
escreve('ÀS 6',-.36,1.72,.21);escreve('DA TARDE',-.74,1.44,.20);luz('face','AREA',0,(1,.86,.70),(5.35,-.95,1.55),(4.85,-.2,2.2),size=.5)
# ------------------------------------------------ igreja com 8 velas
G[0]='igreja';cx((60,40,.1),(0,-8,-.05),'calcada');cx((12,8,13),(0,8,6.5),'pedra');[cx((15-.8*i,1.0,.18),(0,3.2-1.0+i*.4,.09+i*.18),'pedra',.01) for i in range(5)]
for s in(-1,1):cx((3.6,3.6,17),(s*6.2,6.2,8.5),'pedra');cx((4.0,4.0,.4),(s*6.2,6.2,17),'pedra');rev([(1.8,0),(1.7,1.2),(1.1,2.3),(.3,2.9),(.05,3.8)],(s*6.2,6.2,17.2),'pedra',n=28);cx((1.1,.1,2.6),(s*6.2,4.38,13),'preto');cx((1.1,.1,2.2),(s*6.2,4.38,7.5),'preto')
for x in(-3.4,0,3.4):cx((1.9 if x==0 else 1.4,.2,4.2 if x==0 else 3.3),(x,3.98,2.9 if x==0 else 2.45),'mesa',.02);cil(.32,7.5,(x-1.45,3.7,4.6),'pedra');cil(.32,7.5,(x+1.45,3.7,4.6),'pedra')
cx((11,.9,.7),(0,3.7,8.6),'pedra',.03);o=malha('fr',[(-5.6,3.3,9),(5.6,3.3,9),(0,3.3,11.8),(-5.6,4.2,9),(5.6,4.2,9),(0,4.2,11.8)],[(0,1,2),(0,2,5,3),(1,4,5,2)],'pedra');VC=[]
for i in range(8):
    x=(i-3.5)*.36;h=(.13,.10,.15,.11,.14,.09,.12,.10)[i];cil(.026,h,(x,1.35+.05*math.sin(i*2),h/2),'cera');o=rev([(.0006,0),(.006,.008),(.0085,.018),(.006,.032),(.0006,.048)],(x,1.35+.05*math.sin(i*2),h+.004),'chama',n=12);VC.append((o,luz('vc%d'%i,'POINT',1.5,(1,.50,.18),(x,1.33+.05*math.sin(i*2),h+.05),shadow_soft_size=.02)))
# ------------------------------------------------ papel da absolvicao
G[0]='mesa';cx((5,4,.1),(0,0,-.05),'mesa');SE=no((0,0,.003),(0,0,.07));cx((.30,.42,.003),(0,0,0),'papel',pai=SE);txt('TRIBUNAL DO JÚRI',(0,.155,.0018),.0215,'tinta',pai=SE);txt('2002',(0,.125,.0018),.016,'tinta',pai=SE);cx((.25,.001,.0004),(0,.115,.0018),'tinta',pai=SE);linhas(SE,.25,.18,.0018,12,random.Random(5));CRB=no((0,-.145,0),(0,0,.14),n='CRB');txt('ABSOLVIDOS',(0,-.013,.0052),.034,'vermelho',pai=CRB);[cx((.262,.0022,.0004),(0,y,.0052),'vermelho',pai=CRB) for y in(-.027,.027)];[cx((.0022,.054,.0004),(x,0,.0052),'vermelho',pai=CRB) for x in(-.131,.131)];CAB=no((0,-.145,.2),(0,0,.14),n='CAB');cx((.28,.07,.03),(0,0,.018),'tronco',.006,pai=CAB);rev([(.022,.03),(.016,.05),(.014,.09),(.024,.12),(.020,.145),(.004,.155)],(0,0,0),'tronco',pai=CAB)
# ------------------------------------------------ relogio
G[0]='relogio';cx((6,.1,6),(0,.10,0),'paredes');rev([(.02,0),(.40,0),(.43,.02),(.44,.05),(.42,.06),(.395,.05),(.392,.012),(.02,.010)],(0,.04,0),'preto',(1.5708,0,0),n=72);cil(.392,.006,(0,.030,0),'papel',(1.5708,0,0),n=72)
for i in range(60):a=i*math.tau/60;l=.045 if i%5==0 else .018;cx((.011 if i%5==0 else .004,.003,l),(.365*math.sin(a),.0255,.365*math.cos(a)),'tinta',0,(0,a,0))
for h in range(1,13):a=h*math.tau/12;txt(str(h),(.295*math.sin(a),.0250,.295*math.cos(a)-.021),.060,'tinta',(1.5708,0,0))
PH=no((0,.016,0),n='PH');cx((.020,.005,.23),(0,0,.095),'tinta',.002,pai=PH);PM=no((0,.010,0),n='PM');cx((.013,.005,.35),(0,0,.145),'tinta',.002,pai=PM);PS=no((0,.005,0),n='PS');cx((.005,.004,.40),(0,0,.14),'vermelho',pai=PS);cil(.016,.02,(0,.004,0),'vermelho',(1.5708,0,0))
G[0]='luzmesa'
for n in('m1','m2'):luz(n,'AREA',0,(1,1,1),(0,0,1),(0,0,0),size=.3)
o=luz('abaj','SPOT',0,(1,.72,.42),(-.4,.5,1.2),(0,0,0),spot_size=1.15,spot_blend=.8,shadow_soft_size=.05);o.visible_glossy=False
# ------------------------------------------------ GENTE
from gente import *
PX={}
def g_(grupo,nome,p,rz=0,ps='pe',pai=None,k=None,**aj):
    G[0]=grupo;a=traz(nome,add,p,rz);a['ps']=ps
    if pai:a.parent=pai
    pose(a,dict(POSES[ps],**aj));PX[k or '%s_%s_%d'%(grupo,nome,len(PX))]=a;return a
PI=math.pi;SB=.33
# passageiros (viagem normal) e refens (medo): sentados olhando para +x
for i,(nm,bx,y,ps) in enumerate((('ela2',2,-.95,'senta'),('ele1',1,.52,'senta'),('ela4',4,-.52,'senta'),('ele5',3,.95,'senta'),('ela5',5,.52,'senta'),('ele3',5,-.95,'senta'),('ela3',6,.95,'senta'),('ele2',6,-.52,'senta'))):g_('viagem',nm,(-4.7+bx+.02,y,SB-(.04 if nm[:3]=='ele' else 0)),PI/2,ps,BUS,head=(4,0,(-1)**i*14))
g_('viagem','ele4',(4.52,.62,SB+.02),PI/2,'senta',BUS,upperarm01=(-48,26,6),cot=34)
for i,(nm,bx,y,ps) in enumerate((('ela2',6,-.52,'medo'),('ela3',6,.52,'abraco'),('ele3',5,-.95,'medo'),('ela4',5,.52,'medo'),('ele5',4,-.52,'abraco'),('ela5',3,.52,'medo'),('ele1',3,-.95,'medo'),('ela6',2,.95,'abraco'),('ele2',1,-.52,'medo'))):g_('refens',nm,(-4.7+bx+.02,y,SB-(.04 if nm[:3]=='ele' else 0)),PI/2,ps,BUS)
# a refem que escreve no vidro, e um vulto atras (sem rosto)
REF=g_('escrita','ela2',(4.80,-.02,.69),PI/2,'escreve',BUS,k='ref');VUL=g_('escrita','ele7',(2.9,.15,.66),-PI/2,'pe',BUS,k='vul')
# cerco: policiais, cinegrafistas, curiosos
for nm,x,y,rz,ps in(('pm1',7.6,-3.9,PI*.86,'maos_tras'),('pm2',10.1,-3.6,PI*.80,'conversa'),('op1',-7.2,-4.6,-PI*.80,'maos_tras'),('pm1',-3.1,-5.4,PI*1.02,'conversa'),('pm2',-5.9,-7.6,-PI*.9,'pe'),('op1',5.4,-5.6,PI*.93,'pe')):g_('policia',nm,(x,y,0),rz,ps)
for nm,x,y,rz,ps in(('ele3',-3.55,-10.15,PI*1.0,'camera'),('ele4',1.15,-10.25,PI*.96,'camera'),('ela4',-2.15,-10.0,PI*.93,'conversa'),('ele6',2.35,-9.9,PI*1.05,'conversa')):g_('imprensa',nm,(x,y,.0),rz,ps)
for i,(nm,x,y,ps) in enumerate((('ela6',-3.4,-12.1,'maoboca'),('ele1',-1.35,-12.4,'pe'),('ela3',-.55,-11.9,'maoboca'),('ele5',.75,-12.3,'maos_tras'),('ela5',2.0,-11.7,'chora'),('ele2',3.1,-12.2,'pe'),('men1',-2.5,-11.6,'pe'),('ela1',4.3,-11.8,'maoboca'))):g_('povo',nm,(x,y,.14),PI+(.25-.09*i),ps)
# a descida: ela na frente, um vulto atras. contra a luz, sem rosto
GEI=g_('descida','ela1',(3.95,-1.95,0),.0,'pe',k='gei',upperarm01=(-20,22,14),cot=74,head=(10,0,0),spine03=(5,0,0));HOM=g_('descida','ele7',(4.06,-1.50,.20),.0,'pe',k='hom',**{'upperarm01.L':(-26,30,12),'cot.L':52,'mao.L':.6})
for nm,x,y,rz,ps in(('pm1',1.0,-5.1,PI*.82,'mira'),):pass
for nm,x,y,rz,ps in(('pm1',3.2,-.9-1.2,PI*.9,'chora'),('op1',4.6,-2.5,-PI*.6,'pe')):g_('depois',nm,(x,y,0),rz,ps)
for nm,x,y,rz,ps in(('pm1',7.75,-3.45,PI*.72,'pe'),('pm2',9.9,-3.55,-PI*.75,'maos_tras'),('op1',7.2,-1.3,PI*.3,'pe')):g_('guarda',nm,(x,y,0),rz,ps)
# casal no ponto, familia na sala, menino na igreja, homenagem
g_('casal','ele2',(-7.55,-5.98,-.27),PI,'senta',head=(4,0,-22));g_('casal','ela1',(-6.98,-5.98,-.23),PI,'senta',head=(6,0,26),spine03=(4,-5,0))
g_('familia','ele5',(-.46,-1.45,-.38),PI,'senta',head=(2,0,-6));g_('familia','ela6',(.50,-1.45,-.33),PI,'maoboca',upperleg01=(-84,0,3),lowerleg01=(84,0,0));g_('familia','men1',(-.05,-.62,-.62),PI,'senta',upperleg01=(-95,10,10),lowerleg01=(100,0,0))
g_('menino','men1',(.0,.42,0),PI,'pe',head=(-7,0,0))
for nm,x,y,rz,ps in(('ela6',6.9,-3.4,PI*1.12,'chora'),('ele5',7.5,-3.15,PI*1.16,'pe'),('ela5',5.5,-3.9,PI*1.02,'maoboca'),('ele1',8.5,-2.7,PI*1.3,'maos_tras')):g_('adeus',nm,(x,y,0),rz,ps)
for gr in('viagem','refens','policia','imprensa','povo','depois','guarda','adeus'):
    for o in GR[gr]:
        for m in list(o.modifiers):
            if m.type in('SUBSURF','SOLIDIFY'):o.modifiers.remove(m)
G[0]='adeus';BQ3=buque((6.3,-2.0,.09),(1.42,0,.9));BQ4=buque((7.0,-1.9,.09),(1.42,0,2.2))
aplica()
Q=json.load(open(A+'/marcos.json'));BL=[o for o in bpy.data.objects if o.type=='LIGHT' and o.name.startswith('bl')];POS=[o for o in bpy.data.objects if o.type=='LIGHT' and o.name.startswith('pos')]
def bus_luz(v):
    E('lumb',3*v)
    for o in BL:o.data.energy=26*v
def rua(no_,u=0,giro_=True):
    """no_: 0 dia, 1 noite"""
    if no_<1:ceu(None,.10*(1-no_)+.012,lp(26,1.0,no_),-60);sol(3.0*(1-no_)**1.5,(1,lp(.86,.50,no_),lp(.68,.28,no_)),(-.55,-.75,lp(.75,.12,no_)))
    else:ceu((.010,.018,.042),1);sol(.05,(.5,.65,1),(-.4,-.6,1))
    E('postl',30*ss(.55,.8,no_));[setattr(o.data,'energy',950*ss(.55,.8,no_)) for o in POS];bus_luz(.35+.65*no_);E('dest',lp(3,7,no_));E('jan2',.8*no_);E('azulada',.8*no_)
    r,b=giro(u) if giro_ else (0,0);E('gv',50*r);E('ga',60*b)
    for o in GR['cerco']:
        if o.type=='LIGHT':
            if o.name[:2]=='gv':o.data.energy=(60+330*no_)*r
            if o.name[:2]=='ga':o.data.energy=(60+330*no_)*b
    L_('ref1',5200*ss(.5,.9,no_));L_('ref2',4200*ss(.5,.9,no_))
def portas(v):PT[0].rotation_euler=(0,0,-1.45*v);PT[1].rotation_euler=(0,0,1.45*v)
def relo(h):PH.rotation_euler=(0,h*math.tau/12,0);PM.rotation_euler=(0,(h%1)*math.tau,0)
def cena(n,u,d):
    k=u/d;e=ss(0,d,u);visivel(VIS[n]);padrao(0);sol(0);zera(('face','abaj','m1','m2','tvl','port','ref1','ref2'));BUS.location=(0,0,0);portas(0);NV.inputs['Density'].default_value=0
    if n=='tv':
        ceu((.02,.03,.05),1);S.view_settings.exposure=1.5;f=.85+.15*math.sin(u*11)*math.sin(u*4.3);E('tela',.62*(.96+.04*f));L_('tvl',75*f).visible_glossy=False;olha((lp(.30,.02,e),lp(-4.0,-2.75,e),lp(1.50,1.32,e)),(0,1.1,lp(.80,.90,e)),33,2.8,(0,1.1,.95))
    if n=='namorados':
        rua(0,0,False);S.view_settings.exposure=-.05;BUS.location=(lp(-19,3.5,k),1.2,0);olha((lp(-6.6,-6.95,e),lp(-9.3,-8.75,e),lp(1.35,1.28,e)),(-7.27,-5.9,lp(1.0,1.02,e)),36,2.8,(-7.3,-6.0,.9))
    if n=='parada':
        rua(.12,0,False);S.view_settings.exposure=.05;x=lp(-13,0,1-(1-min(1,u/(d*.62)))**2.4);BUS.location=(x,0,0);olha(Vector((lp(10.2,8.2,k),lp(-6.2,-5.4,k),lp(1.1,1.5,k)))+mao(u,.02),(lp(1.5,3.0,k),0,lp(1.9,1.75,k)),27,4,(x+5,0,1.6))
    if n=='cerco':
        rua(.30,u);S.view_settings.exposure=.25;olha(Vector((lp(-4.2,-.6,k),lp(-14.6,-13.4,k),lp(1.3,1.7,k)))+mao(u,.025),(lp(.3,1.6,k),0,lp(2.2,2.0,k)),27,2.8,(0,-10.2,1.6) if u<1.2 else (2,-1,1.7))
    if n=='batom':
        rua(.42,u);S.view_settings.exposure=.35;pose(REF,dict(POSES['escreve'],**{'upperarm01.R':(-88+5*math.sin(u*2.6),14+7*math.sin(u*1.9),6),'head':(-2+3*math.sin(u*.9),0,-4+5*math.sin(u*.6))}));bus_luz(.30);L_('face',75).visible_glossy=False;VUL.location.y=.42+.1*math.sin(u*.7);olha(Vector((lp(8.3,7.25,e),lp(-.55,-.10,e),lp(1.72,1.84,e)))+mao(u,.006),(5.4,0,lp(1.90,1.95,e)),27,2.8,(5.49,0,1.9))
    if n=='anoitece':
        v=lp(.35,1.0,ss(0,d*.85,u));rua(min(v,1),u*1.0);S.view_settings.exposure=lp(.3,.95,k);NV.inputs['Density'].default_value=.008*k;olha((lp(1.5,-1.5,k),lp(-17.5,-16.2,k),lp(3.6,4.4,k)),(1.0,0,lp(2.6,3.0,k)),27,4,(1,0,2))
    if n=='desce':
        rua(1,u);S.view_settings.exposure=.9;NV.inputs['Density'].default_value=.012;L_('ref1',1500);L_('ref2',0);q=ss(.15,.9,u);portas(q);L_('port',3800*q);m_=ss(.9,d-.6,u);GEI.location=(3.95-.25*m_,-1.55-.75*m_,.20*(1-ss(.9,1.8,u)));HOM.location=(4.02-.22*m_,-1.16-.78*m_,.30*(1-ss(1.6,2.6,u)));olha(Vector((lp(2.3,3.0,e),lp(-7.4,-6.3,e),lp(1.05,1.25,e)))+mao(u,.02),(3.7,-1.4,lp(1.05,1.15,e)),31,2.8,(3.9,-1.8,1.0))
    if n=='rosas':
        rua(1,u);S.view_settings.exposure=.85;L_('ref1',900);L_('ref2',1200);portas(1);L_('port',900);NV.inputs['Density'].default_value=.008;olha((lp(1.35,1.75,e),lp(-4.55,-4.15,e),lp(.30,.52,e)),(2.25,-2.9,lp(.10,.04,e)),38,2.4,(2.05,-3.2,.1),lp(.05,-.02,e))
    if n=='viatura':
        rua(1,u);S.view_settings.exposure=1.25;L_('ref1',700);L_('ref2',900);NV.inputs['Density'].default_value=.006;[setattr(o.data,'energy',o.data.energy*.22) for o in GR['cerco'] if o.type=='LIGHT' and o.name[:2] in('gv','ga')];E('gv',14*giro(u)[0]);E('ga',16*giro(u)[1]);olha(Vector((lp(4.4,6.2,e),lp(-7.4,-5.9,e),lp(1.55,1.40,e)))+mao(u,.012),(8.9,-2.5,lp(.95,1.0,e)),36,2.4,(8.5,-3.2,1.1))
    if n=='igreja':
        ceu((.012,.020,.046),1);sol(.75,(.5,.65,1),(-.5,-.7,.8));S.view_settings.exposure=1.0
        for i,(o,l) in enumerate(VC):f=1+.14*math.sin(u*9+i*2)+.08*math.sin(u*21+i);l.data.energy=1.9*f;o.scale=(1,1,f);o.rotation_euler=(.07*math.sin(u*3+i),.09*math.sin(u*4+i*2),0)
        olha((lp(.55,0,e),lp(-.7,-2.6,e),lp(.34,.85,e)),(0,lp(1.6,4,e),lp(.25,2.5,e)),lp(34,28,e),2.8,(0,.9,.5))
    if n=='juri':
        t0=Q['bate'];ceu((.015,.02,.03),1);S.view_settings.exposure=.25;L_('abaj',24,None,(-.5,.5,1.0),(0,0,0));L_('m2',1.3,(.42,.60,1),(.8,-.5,.6),(0,0,0));z=lp(.34,.004,ss(t0-.28,t0,u)) if u<t0+.12 else lp(.004,.5,ss(t0+.12,t0+.7,u));CAB.location=(.35*ss(t0+.2,t0+.8,u),-.145,z);CRB.scale=(1,)*3 if u>=t0 else (.0001,)*3;olha((lp(.14,.02,e),lp(-.60,-.46,e),lp(.64,.58,e)),(0,lp(.02,-.02,e),0),36,4,(0,-.08,0),lp(.06,-.03,e))
    if n=='relogio':
        ceu((.02,.026,.04),1);S.view_settings.exposure=.2;q=ss(Q['volta'],d-.25,u);relo(lp(18.83,14.33,q));PS.rotation_euler=(0,(math.floor(u)*math.tau/60 if u<Q['volta'] else -(u-Q['volta'])*9),0);L_('abaj',60,None,(-1.2,-1.5,1.3),(0,0,0));L_('m2',9,(.42,.60,1),(1.5,-1.0,-.3),(0,0,0));olha((lp(.45,.0,e),lp(-1.75,-1.15,e),lp(-.10,.0,e)),(0,0,0),33,4,(0,.02,0),lp(.06,0,e))
    if n=='corredor':
        rua(1,u);S.view_settings.exposure=.75;olha(Vector((lp(3.4,-1.6,k),.06*math.sin(u*3),1.95+.02*abs(math.sin(u*3.4))))+mao(u,.012),(-5.4,0,1.55),22,2.8,(lp(.5,-4.5,k),0,1.5),.01*math.sin(u*3.4))
    if n=='fim':
        rua(.72,0,False);S.view_settings.exposure=.95;bus_luz(.5);olha((lp(10.5,12.0,k),lp(-4.6,-5.0,k),lp(1.5,1.9,k)),(1.5,0,lp(1.9,2.2,k)),29,4,(5,-1,1.6))
VIS=dict(tv=['sala','familia'],namorados=['rua','bus','ponto','casal','viagem'],parada=['rua','bus','oposto','viagem'],cerco=['rua','bus','cerco','policia','imprensa','povo','refens'],batom=['rua','bus','cerco','batom','escrita'],anoitece=['rua','bus','cerco','nev','policia','imprensa','povo','refens'],desce=['rua','bus','cerco','vultos','nev','descida'],rosas=['rua','bus','cerco','chaorosa','nev','depois'],viatura=['rua','bus','cerco','nev','guarda'],igreja=['igreja','menino'],juri=['mesa','luzmesa'],relogio=['relogio','luzmesa'],corredor=['rua','bus','cerco','refens'],fim=['rua','bus','adeus'])
MOV=[GEI,HOM,VUL,BUS,CAB,CRB,PH,PM,PS]+PT
roda(cena,MOV)
