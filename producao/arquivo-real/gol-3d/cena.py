from extra import *
mat('painel',(.055,.058,.062),.55,.25,6,.001);mat('tecla',(.11,.112,.118),.45,.1);mat('poltr',(.06,.085,.14),.85,.25,9,.003);mat('plast',(.60,.60,.58),.45,.08);mat('carpete',(.05,.055,.07),.98,.3,30,.003);mat('pista',(.075,.075,.078),.75,.35,1.2,.006);mat('domi',(.03,.03,.033),.18,.1,coat=.8)
emi('ambar',(1,.50,.06),3);emi('verdel',(.12,1,.30),3);emi('apag',(.05,.05,.05),.0);emi('radar',(.10,.95,.35),1.6);emi('radarf',(.05,.40,.16),.5);emi('radarv',(1,.12,.06),0);emi('janl',(1,.72,.45),4);emi('vaga',(1,.80,.40),0);emi('pistal',(1,.86,.60),14)
G[0]='amz';chao_aereo('mata');rio([(9000,-900),(5600,300),(3600,-250),(2200,620),(1100,260),(300,640),(-500,520),(-1300,1300),(-2600,900),(-4200,2300),(-7000,2000)],190);rio([(1100,260),(900,1300),(1500,2200),(1000,3600),(2200,6000)],95,z=-799.5,sem=4);rio([(-500,520),(-900,-400),(-400,-1300),(-1300,-3000)],80,z=-799.5,sem=7)
cumulos(230,11000,-430,135,3,evita=lambda x,y:abs(x)<420 and abs(y)<420)
G[0]='boe';BO=boeing();G[0]='jat';JT=jato();G[0]='rast';RS=[]
for i in range(4):o=rev([(.05,0),(.5,40),(1.3,220),(2.2,600)],(0,0,0),'rastro',n=12);RS.append(o)
# ------------------------------------------------ cabine de passageiros vazia
G[0]='cab';cx((30,3.5,.05),(0,0,-.02),'carpete');FI=[]
for i in range(-9,10):
    x=i*.80
    for s in(-1,1):
        for j in range(3):
            y=s*(.52+j*.46);R=no((x,y,0));cx((.42,.43,.14),(0,0,.42),'poltr',.05,pai=R);cx((.13,.43,.70),(-.26,0,.80),'poltr',.06,(0,-.16,0),R);cx((.09,.30,.20),(-.33,0,1.20),'plast',.04,(0,-.16,0),R);cx((.38,.045,.05),(-.02,s*.225,.62),'plast',.015,pai=R)
    for s in(-1,1):cx((.25,.05,.36),(x+.1,s*1.80,1.08),'janl',.08,pai=None);cx((.36,.03,.47),(x+.1,s*1.775,1.08),'plast',.11);cx((.25,.04,.36),(x+.1,s*1.765,1.08),'janl',.08)
for s in(-1,1):
    v=[];f=[];P=[(1.72,0),(1.84,.55),(1.86,1.0),(1.78,1.45),(1.60,1.70)]
    for x in(-15,15):v+=[(x,s*a,b) for a,b in P]
    malha('par',v,[(i,i+1,i+6,i+5) for i in range(4)],'plast',True);cx((30,.62,.42),(0,s*1.28,1.86),'plast',.14);cx((30,.06,.02),(0,s*.95,1.66),'janl')
cx((30,1.5,.03),(0,0,2.18),'plast');cx((.06,3.6,2.3),(8.6,0,1.1),'plast');cx((.05,.80,1.95),(8.56,0,.98),'cinzaa',.02)
luz('cs1','SPOT',0,(1,.74,.46),(2,-8,3.6),(1,0,.7),spot_size=1.2,spot_blend=.4,shadow_soft_size=.1);luz('ca','AREA',0,(1,.82,.62),(0,0,2.1),(0,0,0),size=3)
# ------------------------------------------------ painel do transponder (y- para a camera)
G[0]='pain';cx((1.6,.05,1.3),(0,.03,0),'painel',.01);cx((.62,.03,.26),(0,0,.02),'tecla',.01);cx((.30,.012,.085),(-.10,-.018,.068),'preto',.004);TXA=txt('FL 370',(-.10,-.026,.046),.050,'verdel',(1.5708,0,0));TXB=txt('STANDBY',(-.10,-.026,.049),.042,'ambar',(1.5708,0,0));txt('TRANSPONDER',(0,-.0165,.155),.020,'plast',(1.5708,0,0))
KN=no((.19,-.018,.04),n='KN');cil(.036,.030,(0,-.012,0),'preto',(1.5708,0,0),KN,40);cx((.008,.012,.050),(0,-.030,.010),'plast',.002,pai=KN);[txt(t,(.19+.062*math.sin(a),-.0165,.035+.060*math.cos(a)),.012,'plast',(1.5708,0,0)) for t,a in(('ON',.0),('ALT',.95),('STBY',-.95))]
LD=cil(.008,.01,(.19,-.018,.118),'verdel',(1.5708,0,0));[cx((.040,.014,.026),(-.225+i*.052,-.018,-.055),'plast',.005) for i in range(6)];[txt(str(i),(-.225+i*.052,-.0265,-.061),.016,'tinta',(1.5708,0,0)) for i in range(6)]
for s,zz in((-1,.42),(1,.42),(-1,-.38),(1,-.38)):
    for k_ in range(3):
        x=s*(.18+k_*.21);cil(.082,.02,(x,-.002,zz),'preto',(1.5708,0,0),None,40);rev([(.080,0),(.090,.006),(.084,.014)],(x,.0,zz),'cinzaa',(1.5708,0,0),n=40);[cx((.003,.003,.012),(x+.068*math.sin(a),-.0135,zz+.068*math.cos(a)),'plast',0,(0,a,0)) for a in[q*.5236 for q in range(12)]];cx((.006,.003,.066),(x+.02,-.0145,zz+.018),'plast',0,(0,.9+k_*.8+s,0))
g=random.Random(4);[cx((.030,.012,.016),(x,-.002,z),g.choice(('ambar','verdel','tecla','tecla','tecla')),.003) for x in[-.7+i*.07 for i in range(21)] for z in(.24,-.20)]
G[0]='painluz';luz('pa1','AREA',0,(1,.70,.42),(-.9,-1.0,.9),(0,0,0),size=.3);luz('pa2','AREA',0,(.45,.62,1),(1.0,-.9,.3),(0,0,0),size=.5)
# ------------------------------------------------ radar
G[0]='rad';cx((5,.1,4),(0,.10,0),'preto')
def anel(r,m,e=.004):
    v=[];n=96
    for q in(r-e,r+e):v+=[(q*math.sin(j*math.tau/n),0,q*math.cos(j*math.tau/n)) for j in range(n)]
    return malha('an',v,[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)],m)
for r in(.25,.5,.75,1.0):anel(r,'radarf',.0025)
for a in range(0,360,30):t=math.radians(a);cx((.003,.002,.94),(.5*math.sin(t),.002,.5*math.cos(t)),'radarf',0,(0,t,0))
VR=no((0,-.002,0),n='VR')
for i in range(26):
    m='vr%d'%i;emi(m,(.10,.95,.35),1.5*(1-i/26)**2.2);a=-i*.024;b=a-.024;malha('fat',[(0,0,0),(math.sin(a),0,math.cos(a)),(math.sin(b),0,math.cos(b))],[(0,1,2)],m).parent=VR
P1=no((0,-.006,0),n='P1');cx((.030,.004,.030),(0,0,0),'radar',.006,pai=P1);txt('GOL1907\nFL370',(.035,0,.035),.040,'radar',(1.5708,0,0),P1,'LEFT');P2=no((0,-.006,0),n='P2');cx((.030,.004,.030),(0,0,0),'ambar',.006,pai=P2);T2A=txt('LEGACY\nFL370',(.035,0,.035),.040,'radar',(1.5708,0,0),P2,'LEFT');T2B=txt('LEGACY\n???',(.035,0,.035),.040,'ambar',(1.5708,0,0),P2,'LEFT')
# ------------------------------------------------ floresta
G[0]='mata';mata(300,420,5200,3.6,0,2,60);G[0]='vaga';g=random.Random(5);VG=[]
for i in range(154):o=cx((.34,.34,.34),(g.uniform(-34,34),g.uniform(-14,92),7+g.uniform(0,5)),'vaga',.16);VG.append((o,g.uniform(0,6),o.location.copy()))
G[0]='ponta';PW=no((0,0,0),n='PW');asa(PW,(0,0,0),(-.4,1.1,.05),1.5,1.25,.11,'cinzaa',1.35)
# ------------------------------------------------ pista
G[0]='pista';cx((420,46,.1),(0,0,-.05),'pista');cx((700,500,.1),(0,120,-.12),'terra');[cx((7,.7,.01),(-150+i*15,0,.006),'papel') for i in range(24)];[cx((420,.45,.01),(0,s*21,.006),'papel') for s in(-1,1)];[cx((.35,.35,.35),(-160+i*14,s*23.5,.2),'pistal',.1) for i in range(26) for s in(-1,1)]
for i in range(40):arvore(-120+i*6.4,62+(i%4)*5,3.0+.4*(i%3),30+i,420)
# ------------------------------------------------ papeis
G[0]='mesa';cx((5,4,.1),(0,0,-.05),'mesa');G[0]='rel';SE=no((0,0,.003),(0,0,.06));cx((.30,.42,.003),(0,0,0),'papel',pai=SE);txt('RELATÓRIO DA CPI',(0,.160,.0018),.0215,'tinta',pai=SE);txt('SENADO FEDERAL  2007',(0,.136,.0018),.0115,'tinta',pai=SE);cx((.25,.001,.0004),(0,.126,.0018),'tinta',pai=SE);g=random.Random(7);FX=[]
for i in range(7):
    y=.098-i*.036;txt('%dª FALHA'%(i+1),(-.125,y-.005,.0018),.0145,'tinta',pai=SE,al='LEFT');x=-.030
    while x<.12:l=min(g.uniform(.008,.024),.122-x);cx((l,.0028,.0003),(x+l/2,y,.0018),'tinta',pai=SE);x+=l+.005
    o=cx((.262,.0026,.0005),(0,y-.0125,.0022),'vermelho',pai=SE);FX.append(o)
G[0]='pena';SP=no((0,0,.003),(0,0,.07));cx((.30,.42,.003),(0,0,0),'papel',pai=SP);txt('CONDENAÇÃO',(0,.160,.0018),.0235,'tinta',pai=SP);txt('3 ANOS, REGIME ABERTO',(0,.132,.0018),.0145,'tinta',pai=SP);cx((.25,.001,.0004),(0,.120,.0018),'tinta',pai=SP);linhas(SP,.25,.18,.0018,12,random.Random(5));CRB=no((0,-.145,0),(0,0,.14),n='CRB');txt('PRESCRITA',(0,.008,.0052),.0275,'vermelho',pai=CRB);txt('2024',(0,-.024,.0052),.0275,'vermelho',pai=CRB);[cx((.22,.0022,.0004),(0,y,.0052),'vermelho',pai=CRB) for y in(-.037,.039)];[cx((.0022,.076,.0004),(x,.001,.0052),'vermelho',pai=CRB) for x in(-.11,.11)];CAB=no((0,-.145,.2),(0,0,.14),n='CAB');cx((.24,.09,.03),(0,0,.018),'tronco',.006,pai=CAB);rev([(.022,.03),(.016,.05),(.014,.09),(.024,.12),(.020,.145),(.004,.155)],(0,0,0),'tronco',pai=CAB)
G[0]='dom';DM=[]
for i in range(17):
    y=-.50+i*.070;x=.10*math.sin(i*.42);R=no((x,y,0),(0,0,-.10*math.cos(i*.42)*.42*6*.1),n='DM%d'%i);cx((.072,.014,.145),(0,0,.0725),'domi',.004,pai=R);cx((.056,.0150,.0016),(0,0,.0725),'plast',pai=R);g=random.Random(i);[cil(.0062,.0152,(px,0,pz),'plast',(1.5708,0,0),R,14) for pz0 in(.036,.109) for px,pz in[(a*.019,pz0+b*.019) for a,b in g.sample([(-1,-1),(1,1),(-1,1),(1,-1),(0,0),(-1,0),(1,0)],g.randint(1,6))]];DM.append(R)
G[0]='luzmesa'
for n in('m1','m2'):luz(n,'AREA',0,(1,1,1),(0,0,1),(0,0,0),size=.3)
o=luz('abaj','SPOT',0,(1,.72,.42),(-.4,.5,1.2),(0,0,0),spot_size=1.15,spot_blend=.8,shadow_soft_size=.05);o.visible_glossy=False
# ------------------------------------------------ GENTE
from gente import *
PI=math.pi;g=random.Random(23)
def g_(grupo,nome,p,rz=0,ps='pe',**aj):
    G[0]=grupo;a=traz(nome,add,p,rz);pose(a,dict(POSES[ps],**aj));return a
def leve(*gs):
    for gr in gs:
        for o in GR[gr]:
            for m in list(o.modifiers):
                if m.type in('SUBSURF','SOLIDIFY'):o.modifiers.remove(m)
# passageiros olhando para a frente do aviao (+x): a camera ve as costas e perfis
TD=['ela2','ele5','ela4','ele1','ela6','ele3','ela1','ele6','ela3','ele2','ela5','ele4'];k=0;PXA=[]
for i in range(-6,7):
    for s in(-1,1):
        for j in range(3):
            if g.random()<.30:continue
            nm=TD[k%12];k+=1;y=s*(.52+j*.46);PXA.append(g_('pax',nm,(i*.80+.04,y,-.42-(.04 if nm[:3]=='ele' else 0)),PI/2,'senta',head=(g.uniform(-2,16),0,g.choice((0,0,34*s*(1 if j==2 else -.6),12))),upperarm01=(-5,36,-34),cot=52))
leve('pax')
# controlador de voo diante do radar
g_('ctrl','ele4',(.20,-.92,-1.66),PI,'senta',upperarm01=(-34,34,20),cot=66,head=(-4,0,0));g_('ctrl','ele5',(-.34,-.88,-1.98),PI,'pe',head=(6,0,-16))
# familias no alto do morro, olhando as luzes
G[0]='morro';cx((60,9,6),(0,-43.5,17.0),'terra')
for nm,x,y,rz,ps in(('ela6',-1.15,-45.4,PI-.1,'chora'),('ele5',-.62,-45.5,PI+.12,'pe'),('men1',.05,-45.1,PI,'pe'),('ela1',.62,-45.3,PI-.05,'maoboca'),('ele1',1.20,-45.5,PI+.1,'pe'),('ela3',2.1,-44.6,PI,'pe'),('ele2',-2.1,-44.5,PI,'maos_tras')):g_('morro',nm,(x,y,20),rz,ps)
leve('ctrl')
# ---- mascaras de oxigenio caidas
G[0]='masc';mat('masca',(.78,.52,.05),.35,.1);mat('cordao',(.70,.72,.72),.5,.05);MSC=[]
for i in range(-6,9):
    for s in(-1,1):
        for j in range(3):
            y=s*(.60+j*.36);N0=no((i*.80+.30,y,1.70),n='MS');L0=g.uniform(.24,.36);cil(.0035,L0,(0,0,-L0/2),'cordao',pai=N0,n=6);rev([(.014,.030),(.030,.022),(.036,0),(.034,-.018),(.026,-.030)],(0,0,-L0),'masca',pai=N0,n=14);MSC.append((N0,g.uniform(0,6),g.uniform(.8,1.3)))
# ---- saguao de embarque: o estudante olha o aviao pelo vidro
G[0]='emb';mat('piso',(.34,.34,.33),.12,.12,1.2,.0006,coat=.4);mat('vigas',(.10,.11,.12),.4,.1);mat('mala1',(.10,.16,.30),.5,.15);mat('mala2',(.38,.06,.05),.45,.15);mat('moch',(.06,.07,.08),.8,.2,20,.001)
cx((40,16,.1),(0,-7,-.05),'piso');cx((40,.3,.35),(0,.10,.17),'vigas');cx((40,.3,.5),(0,.10,4.4),'vigas');cx((40,14,.1),(0,-7,4.7),'plast');[cx((.10,.22,4.4),(-16+i*2.0,.10,2.2),'vigas',.01) for i in range(17)];cx((40,.10,.07),(0,.10,1.05),'vigas')
def mala(x,y,m,rz=0,e=1):
    R=no((x,y,0),(0,0,rz));cx((.42*e,.26*e,.62*e),(0,0,.40*e),m,.05,pai=R);[cx((.43*e,.006,.58*e),(0,q*.07*e,.40*e),m,.003,pai=R) for q in(-1,0,1)];[cil(.030*e,.03*e,(a*.16*e,b*.10*e,.03*e),'preto',(0,1.5708,0),R,12) for a in(-1,1) for b in(-1,1)];[cx((.014,.014,.42*e),(a*.11*e,.11*e,.90*e),'cinzaa',pai=R) for a in(-1,1)];cx((.24*e,.03,.03),(0,.11*e,1.12*e),'preto',.01,pai=R)
mala(.52,-1.05,'mala1',.2);mala(-2.05,-1.1,'mala2',-.3,.9);mala(2.55,-1.5,'mala2',.4,.8)
def mochila(P,x,y,z,rz=0):
    R=no((x,y,z),(0,0,rz));cx((.31,.17,.44),(0,0,0),'moch',.07,pai=R);cx((.24,.07,.22),(0,-.10,-.08),'moch',.03,pai=R);cx((.02,.01,.18),(0,-.137,-.08),'cinzaa',pai=R)
EST=g_('embg','ele2',(.0,-1.0,0),PI,'pe',**{'upperarm01.R':(-8,26,0),'head':(-2,0,6)});G[0]='embg';mochila(None,0,-1.22,1.26)
for nm,x,y,rz,ps in(('ela6',-1.35,-.75,PI-.15,'pe'),('ele5',-1.85,-.80,PI+.2,'pe'),('ela1',2.05,-.9,PI+.3,'conversa'),('men1',1.60,-.75,PI-.1,'pe'),('ele1',5.2,-2.0,PI/2,'anda'),('ela4',-5.0,-2.4,-PI/2,'anda')):g_('embg',nm,(x,y,0),rz,ps)
G[0]='trem'
for x,y in((14.4,0),(-.6,2.9),(-.6,-2.9)):cil(.09,2.2,(x,y,-2.5),'cinzaa');[cil(.55 if x<5 else .40,.35,(x,y+q*.28,-3.45 if x<5 else -3.6),'borracha',(1.5708,0,0)) for q in(-1,1)]
TREM=no((0,0,0),n='TREM')
for o in GR['trem'][:-1]:
    if o.parent is None:o.parent=TREM
# ---- busca: chao da floresta, luz em feixes, militares descendo de corda
G[0]='bus';mat('tronca',(.085,.060,.040),.9,.5,2.5,.02,st=(1,1,.25));mat('samb',(.030,.085,.016),.6,.5,6);g=random.Random(31);cx((70,70,.1),(0,18,-.05),'lama')
for i in range(70):
    x=g.uniform(-22,22);y=g.uniform(4,48)
    if abs(x-.3)<2.6 and y<26:continue
    q=g.uniform(.18,.62);rev([(q*1.9,-.1),(q*1.25,.5),(q,1.6),(q*.85,12),(q*.7,24)],(x,y,0),'tronca',(g.uniform(-.04,.04),g.uniform(-.04,.04),0),n=18)
def samambaia(x,y,e,sd):
    w=random.Random(sd);v=[];f=[]
    for a_ in range(9):
        a=a_*.70+w.random()*.5;l=e*w.uniform(.7,1.2)
        for q in range(12):
            t=q/12;cx_=math.cos(a)*l*t;cy_=math.sin(a)*l*t;cz=e*(1.25*t-1.15*t*t)+.05;wd=.16*e*(1-t)**.7
            for s_ in(-1,1):b=len(v);nx,ny=-math.sin(a)*s_,math.cos(a)*s_;v+=[(cx_,cy_,cz),(cx_+nx*wd+math.cos(a)*.03*e,cy_+ny*wd+math.sin(a)*.03*e,cz-.04*e),(cx_+math.cos(a)*.07*e,cy_+math.sin(a)*.07*e,cz+.01*e)];f.append((b,b+1,b+2))
    o=malha('samb',v,f,'samb');o.location=(x,y,0)
for i in range(190):
    x=g.uniform(-13,13);y=g.uniform(-3.5,30)
    if abs(x)<1.5 and y<16:continue
    samambaia(x,y,g.uniform(.5,1.5),i)
for i in range(16):arvore(g.uniform(-15,15),g.uniform(8,40),g.uniform(1.4,2.6),200+i,1500)
luz('sf1','SPOT',0,(1,.93,.78),(-9,26,24),(1,9,0),spot_size=.34,spot_blend=.6,shadow_soft_size=.25);luz('sf2','SPOT',0,(1,.93,.78),(6,30,25),(-3,13,0),spot_size=.26,spot_blend=.6,shadow_soft_size=.25);luz('lan1','SPOT',0,(.85,.93,1),(0,0,1),(0,1,1),spot_size=.45,spot_blend=.5,shadow_soft_size=.03);luz('lan2','SPOT',0,(.85,.93,1),(0,0,1),(0,1,1),spot_size=.45,spot_blend=.5,shadow_soft_size=.03)
nevoeiro((44,46,20),(0,19,9.6),.020,.45)
G[0]='busm';mata(70,60,330,3.6,15,8,22,lambda x,y:abs(x)<9 and 2<y<34);GR['busm'][0].location=(0,-900,0)
G[0]='busg';DES=[]
AND=[(g_('busg','ele7',(-.55,3.2,0),PI,'pe'),-.55,3.2,0),(g_('busg','ele1',(.35,2.4,0),PI,'pe'),.35,2.4,.37),(g_('busg','pm1',(.95,4.4,0),PI,'pe'),.95,4.4,.7),(g_('busg','pm2',(-.25,6.4,0),PI,'pe'),-.25,6.4,.2),(g_('busg','pm1',(-1.3,8.2,0),PI,'pe'),-1.3,8.2,.55)]
# ---- espera: familias diante do painel de chegadas
G[0]='esp';emi('pnl',(1,.70,.22),2.2);emi('pnv',(1,.22,.10),2.6);cx((16,20,.1),(0,-6,-.05),'piso');cx((16,.2,5),(0,2.2,2.5),'painel');cx((3.3,.12,1.55),(0,2.03,2.55),'preto',.03);txt('CHEGADAS',(-1.45,1.96,3.02),.20,'plast',(1.5708,0,0),None,'LEFT')
for i,(a_,b_,c_,m_) in enumerate((('1842','RECIFE','PREVISTO','pnl'),('1907','MANAUS','AGUARDE','pnv'),('1755','BELÉM','PREVISTO','pnl'))):z=2.66-i*.27;[txt(t,(x,1.96,z),.155,m_,(1.5708,0,0),None,'LEFT') for t,x in((a_,-1.45),(b_,-.72),(c_,.42))]
def cadeiras(y,n,x0):
    for i in range(n):
        x=x0+i*.62;cx((.54,.48,.06),(x,y,.43),'poltr',.03);cx((.54,.06,.46),(x,y-.25,.72),'poltr',.03,(.12,0,0))
    cx((n*.62,.06,.06),(x0+(n-1)*.31,y,.34),'cinzaa');[cx((.06,.40,.34),(x0+q*(n-1)*.62,y,.17),'cinzaa') for q in(0,1)]
cadeiras(-1.0,8,-2.2);cadeiras(-2.6,8,-2.2);luz('esl','AREA',0,(.80,.90,1),(0,-1.2,4.3),(0,-1.2,0),size=3);luz('esp2','AREA',0,(1,.66,.30),(0,1.7,2.5),(0,-2,.8),size=1.6)
for nm,x,y,rz,ps in(('ela6',-1.58,-1.02,PI,'chora'),('ele5',-.96,-1.02,PI-.25,'senta'),('ela3',.90,-1.02,PI+.1,'senta'),('ele2',1.52,-1.02,PI,'medo')):
    sen=ps in('chora','medo');g_('espg',nm,(x,y,-.42-(.04 if nm[:3]=='ele' else 0)),rz,ps,**({'upperleg01':(-84,0,3),'lowerleg01':(80,0,0)} if ps=='chora' else {}))
for nm,x,y,rz,ps in(('ela1',-.15,.35,PI,'maoboca'),('ele1',.42,.45,PI-.1,'maos_tras'),('men1',-.62,.30,PI,'pe')):g_('espg',nm,(x,y,0),rz,ps)
leve('embg','busg','espg')
aplica();C.transparent_max_bounces=12
Q=json.load(open(A+'/marcos.json'))
def tarde(f=.10,es=4,el=16,rot=-70,ex=0,nb=(1.0,.93,.84)):ceu(None,f,el,rot);sol(es,(1,.80,.58),(-.85,.25,.42));neblina(nb,.92);S.view_settings.exposure=ex
def mostra(o,v):
    for x in [o]+list(o.children_recursive):x.hide_render=not v
def cena(n,u,d):
    k=u/d;e=ss(0,d,u);visivel(VIS[n]);padrao(0);sol(0);zera(('abaj','m1','m2','cs1','ca','pa1','pa2','sf1','sf2','lan1','lan2','esl','esp2'));BO.rotation_euler=(.012*math.sin(u*.9),0,0);BO.location=(0,0,0);JT.rotation_euler=(.015*math.sin(u*1.1),0,0);JT.location=(0,0,0);E('vaga',0);E('janl',4)
    for o in RS:o.scale=(.0001,)*3
    if n=='rota':
        tarde(ex=-.25);BO.location=(lp(-6,0,k),0,0);x=lp(520,150,k);JT.location=(x,2.5,1.2);JT.rotation_euler=(0,0,math.pi);RS[1].location=(x+14,2.5,1.2);RS[1].rotation_euler=(0,1.5708,0);RS[1].scale=(.8,.8,1);olha(Vector((lp(-62,-50,k),lp(-13,-7,k),lp(25,18,k)))+mao(u,.12),(60,lp(3,2,k),lp(-9,-6,k)),lp(30,34,k),11,(0,0,0))
    if n=='gol':
        tarde(ex=-.2);olha(Vector((lp(46,37,k),lp(-33,-38,k),lp(13,19,k)))+mao(u,.12),(lp(3,1,k),0,-.6),28,8,(6,-4,0))
    if n=='assentos':
        ceu((0,0,0),0);E('janl',5.5);L_('cs1',5200);L_('ca',34);S.view_settings.exposure=.1;olha((lp(-5.2,-3.2,k),lp(.05,-.05,k),lp(1.42,1.34,k)),(4,0,lp(1.0,1.02,k)),24,2.8,(lp(-3,-.5,k),.4,1))
    if n=='jato':
        tarde(ex=-.2);JT.rotation_euler=(.03*math.sin(u),0,math.pi);olha(Vector((lp(-31,-24,k),lp(-25,-30,k),lp(13,9,k)))+mao(u,.10),(lp(-2,0,k),0,-.4),28,8,(-5,-2,0))
    if n=='painel':
        t0=Q['desliga'];on=u<t0 or t0+.18<u<t0+.30;ceu((.01,.012,.016),1);S.view_settings.exposure=.25;L_('pa1',9);L_('pa2',4);TXA.hide_render=not on;TXB.hide_render=on or int(u*1.6)%2==0 and u>t0+1.2;LD.hide_render=not on;KN.rotation_euler=(0,lp(.95,-.95,ss(t0-.25,t0,u)),0);olha(Vector((lp(.38,.04,e),lp(-1.15,-.66,e),lp(.22,.05,e)))+mao(u,.0012),(lp(.02,-.01,e),0,lp(.05,.045,e)),36,2.8,(-.02,-.02,.05),lp(.06,0,e))
    if n=='embarque':
        ceu(None,.11,26,-150);sol(3.2,(1,.88,.70),(.55,.45,.45));S.view_settings.exposure=.15;BO.location=(7,34,4.05);BO.rotation_euler=(0,0,math.pi);TREM.location=BO.location;TREM.rotation_euler=BO.rotation_euler
        pose(EST,dict(POSES['pe'],head=(lp(6,-4,ss(.4,2,u)),0,lp(-4,6,e)),**{'upperarm01.R':(-8,26,0)}));olha(Vector((lp(1.15,.55,e),lp(-5.2,-3.7,e),lp(1.50,1.58,e)))+mao(u,.006),(lp(.4,.25,e),6,lp(1.75,1.9,e)),30,3.2,(0,-1,1.5))
    if n=='mascaras':
        ceu((.34,.46,.66),.9);E('janl',1.6,(.52,.70,1));f_=.35+.65*(math.sin(u*23)*math.sin(u*7.1)>-.2) if u<1.5 else .0;L_('cs1',5200*(.6+.4*ss(0,1,u)),(.66,.80,1));L_('ca',46*f_+16,(.72,.84,1));S.view_settings.exposure=.60
        for a,f,am in MSC:q=ss(0,.35,u-.15-.05*(a.location.x+5));am=am*(.22+.35*math.exp(-u*.6));a.scale=(1,1,max(q,.001));a.rotation_euler=(am*math.sin(u*2.6+f),am*math.cos(u*2.1+f*1.3)*.8-.12,0)
        q=ss(.8,2.6,u)
        for i,a in enumerate(PXA):w_=random.Random(i);pose(a,dict(POSES['senta'],upperarm01=(-5,36,-34),cot=52,head=(lp(4,30+10*w_.random(),q),lp(0,w_.uniform(-14,14),q),0),neck01=(lp(0,14,q),0,0)))
        tr=.035*math.exp(-u*.9);olha(Vector((lp(-3.9,-2.9,k),lp(.06,-.04,k),lp(1.50,1.42,k)))+mao(u*4,tr),(4,0,lp(1.16,1.12,k)),24,2.8,(lp(-1.6,0,k),.4,1),.05*math.sin(u*1.3))
    if n=='gira':
        tarde(ex=-.1,el=10,nb=(.95,.80,.62));y=560;z=lp(80,-190,k**1.15);BO.location=(lp(-26,22,k),y,z);BO.rotation_euler=(0,1.05+.10*math.sin(u),u*1.75);ca=ss(.50*d,d,u);RS[3].location=(BO.location.x,y+4,z+14);RS[3].rotation_euler=(0,0,0);RS[3].scale=(.0001,)*3
        olha(Vector((0,0,lp(30,10,k)))+mao(u,.15),(lp(-10,lp(20,-150,ca),k),y,lp(50,lp(-120,20,ca),k)),lp(62,46,ca),8,(0,y,0),.02*math.sin(u*.7))
    if n=='busca':
        ceu((.20,.30,.25),1.1);S.view_settings.exposure=.9;L_('sf1',52000);L_('sf2',40000)
        for i,(a,x,y,f) in enumerate(AND):yy=y+u*.55;a.location=(x+.05*math.sin(u),yy,0);anda(a,f+u*.62,.62);i<2 and L_('lan%d'%(i+1),260,None,(x+.30*(1 if i else -1),yy+.35,1.15),(x+2.2*math.sin(u*.9+i*2),yy+6,.5+.6*math.sin(u*.7)))
        olha(Vector((lp(.55,.15,k),lp(-2.9,-1.6,k),lp(1.35,1.75,k)))+mao(u,.02),(lp(.15,.35,k),12,lp(2.3,2.1,k)),27,2.8,(0,7,2))
    if n=='espera':
        ceu((.01,.014,.022),1);S.view_settings.exposure=.2;L_('esl',120);L_('esp2',22);E('pnv',2.6 if int(u*1.5)%2==0 else .9);olha(Vector((lp(-.55,.15,e),lp(-5.4,-4.3,e),lp(1.50,1.45,e)))+mao(u,.005),(0,1,lp(1.55,1.75,e)),29,2.8,(0,-.6,1.2))
    if n=='radar':
        ceu((0,0,0),0);S.view_settings.exposure=.35;L_('pa1',13,(.35,1,.55),(0,-.15,.2),(0,-1,-.5));L_('pa2',9,(.45,.62,1),(1.3,-1.9,.7),(0,-.9,-.5));VR.rotation_euler=(0,u*1.9,0);q=.5*lp(1,.16,k);P1.location=(-q*.75,-.006,q*.95);P2.location=(q*.62,-.006,-q*.95);T2A.hide_render=True;T2B.hide_render=int(u*2.2)%2==1;olha((lp(.45,.08,e),lp(-2.7,-2.1,e),lp(.15,.02,e)),(0,0,0),33,3.2,rol=lp(.07,0,e))
    if n=='toque':
        t0=Q['toque'];tarde(ex=-.15);v=24;dt=u-t0
        BO.location=(v*.55*dt-2,0,0);JT.location=(-v*.55*dt+2,13.5,1.1);JT.rotation_euler=(0,0,math.pi);tr=.5*math.exp(-abs(dt)*3)
        olha(Vector((lp(-6,6,k),lp(-64,-56,k),lp(22,26,k)))+mao(u*3,tr),(0,6,-2),lp(30,34,k),8,(0,6,0),.02*math.sin(u*9)*tr)
    if n=='cai':
        ceu(None,.085,12,-60);sol(3.2,(1,.76,.50),(-.6,.3,.40));S.view_settings.exposure=.15;PW.location=(lp(-1.6,1.8,k),lp(0,7,k),lp(74,48,k));PW.rotation_euler=(u*3.1,u*2.2,u*1.3);olha((0,lp(-7,-4,k),lp(79,58,k)),(lp(-.6,1.0,k),lp(3,10,k),lp(70,40,k)),30,4,tuple(PW.location))
    if n=='pouso':
        ceu(None,.07,4,60);sol(1.8,(1,.58,.34),(.7,.55,.14));S.view_settings.exposure=.5;x=lp(-70,8,1-(1-k)**1.8);JT.location=(x,0,2.25);olha(Vector((lp(34,30,k),lp(-25,-21,k),lp(3.0,2.4,k)))+mao(u,.04),(x*.55+4,0,2.9),32,5,(x,0,2))
    if n=='clareira':
        ceu((.045,.060,.085),.7);sol(1.2,(.75,.82,1),(-.6,.3,.5));S.view_settings.exposure=1.7;olha((lp(-4,4,k),lp(-70,-50,k),lp(46,36,k)),(0,lp(4,30,k),0),27,8,(0,20,8))
    if n=='falhas':
        ceu((.015,.02,.03),1);S.view_settings.exposure=.25;L_('abaj',24,None,(-.5,.5,1.0),(0,0,0));L_('m2',1.3,(.42,.60,1),(.8,-.5,.6),(0,0,0));t0=Q['falhas']
        for i,o in enumerate(FX):q=ss(0,.22,u-t0-i*.30);o.scale=(max(q,.0001),1 if q>0 else .0001,1);o.location.x=-.131*(1-q)
        olha((lp(.14,.0,e),lp(-.56,-.38,e),lp(.60,.55,e)),(0,lp(.04,.0,e),0),36,4,(0,0,0),lp(.07,-.02,e))
    if n=='pena':
        t0=Q['bate'];ceu((.015,.02,.03),1);S.view_settings.exposure=.25;L_('abaj',24,None,(-.5,.5,1.0),(0,0,0));L_('m2',1.3,(.42,.60,1),(.8,-.5,.6),(0,0,0));z=lp(.34,.004,ss(t0-.28,t0,u)) if u<t0+.12 else lp(.004,.5,ss(t0+.12,t0+.7,u));CAB.location=(.35*ss(t0+.2,t0+.8,u),-.145,z);CRB.scale=(1,)*3 if u>=t0 else (.0001,)*3;olha((lp(.16,.02,e),lp(-.62,-.46,e),lp(.66,.58,e)),(0,lp(.02,-.02,e),0),36,4,(0,-.08,0),lp(.06,-.03,e))
    if n=='luzes':
        noite_(1,(.012,.022,.050),.55);S.view_settings.exposure=1.1;E('vaga',9)
        for o,f,p0 in VG:o.location=(p0.x+.8*math.sin(u*.5+f),p0.y,p0.z+1.0*u*.6+.5*math.sin(u*.8+f));s=.8+.3*math.sin(u*2+f);o.scale=(s,s,s)
        olha((lp(-.5,.4,k),lp(-51.5,-50.3,k),lp(21.5,21.9,k)),(0,lp(0,4,k),lp(14.5,15.5,k)),27,4,(0,-44,21))
    if n=='domino':
        ceu((.012,.016,.025),1);S.view_settings.exposure=.3;L_('abaj',46,None,(-.9,.1,1.0),(0,0,0));L_('m2',5,(.42,.60,1),(.9,.5,.6),(0,0,0))
        for i,R in enumerate(DM):t=u-.35-i*.15;q=min(1,max(0,t/.34))**2;lim=1.10 if i<16 else 1.5708;R.rotation_euler=(-lim*q,0,R.rotation_euler[2])
        olha((lp(.42,.30,e),lp(-.88,-.50,e),lp(.30,.36,e)),(lp(-.02,.04,e),lp(-.32,.25,e),.05),32,3.2,(.02,lp(-.4,.2,e),.07))
    if n=='fim':
        ceu(None,.085,4,-70);sol(2.6,(1,.60,.36),(-.9,.25,.14));neblina((.86,.60,.44),.56);S.view_settings.exposure=.1;BO.location=(lp(-40,130,k),170,24);BO.rotation_euler=(0,0,.25);RS[0].location=(BO.location.x-18,BO.location.y-5,24);RS[0].rotation_euler=(0,-1.5708,.25);RS[0].scale=(1,1,1);olha((0,-30,lp(44,40,k)),(lp(-14,30,k),170,lp(18,22,k)),29,8,(0,170,20))
VIS=dict(embarque=['emb','embg','boe','trem','pista'],mascaras=['cab','pax','masc'],gira=['amz','boe','rast'],busca=['bus','busm','busg'],espera=['esp','espg'],rota=['amz','boe','jat','rast'],gol=['amz','boe'],assentos=['cab','pax'],jato=['amz','jat'],painel=['pain','painluz'],radar=['rad','ctrl','painluz'],toque=['amz','boe','jat'],cai=['mata','ponta'],pouso=['pista','jat'],clareira=['mata'],falhas=['mesa','rel','luzmesa'],pena=['mesa','pena','luzmesa'],luzes=['mata','vaga','morro'],domino=['mesa','dom','luzmesa'],fim=['amz','boe','rast'])
MOV=[BO,JT,PW,CAB,CRB,KN,VR]+DM+RS[:2]+RS[3:4]+[a for a,_,_ in MSC]+[TREM]
roda(cena,MOV)
