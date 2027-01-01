# usa elenco.blend nas cenas: P=traz('ela1') ; pose(P,{...}) graus em eixos do corpo (x=esq da pessoa, -y=frente, z=cima)
import bpy,math,os
from mathutils import Matrix,Euler,Vector
_A=os.path.dirname(os.path.abspath(__file__));_C={}
def traz(nome,col,p=(0,0,0),rz=0,arq=None):
    """rz=0 olha para -y"""
    if nome not in _C:
        with bpy.data.libraries.load(arq or _A+'/elenco.blend') as(de,pa):pa.objects=[o for o in de.objects if o==nome or o.startswith(nome+'_')]
        _C[nome]=[o for o in pa.objects if o];novo=_C[nome]
    else:
        ob=_C[nome];mp={o:o.copy() for o in ob};novo=list(mp.values())
        for o in novo:
            if o.parent in mp:o.parent=mp[o.parent]
            for m in o.modifiers:
                if m.type=='ARMATURE':m.object=mp[m.object]
    a=next(o for o in novo if o.type=='ARMATURE')
    for o in novo:col(o)
    a.parent=None;a.matrix_parent_inverse=Matrix();a.location=p;a.rotation_euler=(0,0,rz)
    for b in a.pose.bones:b.rotation_mode='QUATERNION';b.rotation_quaternion=(1,0,0,0)
    return a
def _q(a,n,e):b=a.pose.bones[n];m=b.bone.matrix_local.to_3x3();b.rotation_quaternion=(m.inverted()@e@m).to_quaternion()
def _par(a,n):return [(n+'.L',1),(n+'.R',-1)] if n+'.L' in a.pose.bones else [(n,1)]
def _dir(a,n):b=a.pose.bones[n].bone;return (b.tail_local-b.head_local).normalized()
def pose(a,d,w=1.):
    """osso ou osso.L/.R -> (rx,ry,rz) graus. -x = membro para a frente; tronco/cabeca +x = curva para a frente; y no braco = baixa o braco; z = gira para dentro/fora.
    especiais: cot(.L/.R) graus de cotovelo; mao(.L/.R) 0-1 fecha os dedos"""
    for n,r in d.items():
        base=n[:-2] if n[-2:] in('.L','.R') else n;so=n[-2:] if base!=n else None
        if base=='cot':
            for s in('.L','.R'):
                if so and s!=so:continue
                q=_dir(a,'lowerarm01'+s);_q(a,'lowerarm01'+s,Matrix.Rotation(math.radians(r*w),3,q.cross(Vector((0,-1,0)))))
        elif base=='mao':
            for s in('.L','.R'):
                if so and s!=so:continue
                ar=_dir(a,'lowerarm01'+s);k=1 if s=='.L' else -1;nn=ar.cross(Vector((0,k,0)))
                for f in range(2,6):
                    for j in range(1,4):
                        b='finger%d-%d%s'%(f,j,s);q=_dir(a,b);_q(a,b,Matrix.Rotation(math.radians((62 if j>1 else 48)*r*w),3,q.cross(nn).normalized()))
        else:
            for m,s in _par(a,base):
                if so and not m.endswith(so):continue
                if base=='upperarm01' and r[0]<-15 and r[2]>0:r=(r[0],r[1],-r[2]-8)  # DENTRO: fecha o braco para a frente do corpo
                _q(a,m,Euler((math.radians(r[0]*w),math.radians(r[1]*w*s),math.radians(r[2]*w*s)),'YXZ').to_matrix())
def limpa(a):
    for b in a.pose.bones:b.rotation_quaternion=(1,0,0,0);b.location=(0,0,0)
BR=dict(clavicle=(0,6,0),shoulder01=(0,8,0),upperarm01=(0,27,0),cot=14,mao=.28)
POSES=dict(
 pe=dict(BR,upperleg01=(0,5,0)),
 conversa=dict(BR,**{'cot.L':70,'upperarm01.L':(-15,26,0),'head':(4,0,8)},upperleg01=(0,5,0)),
 senta=dict(BR,upperleg01=(-84,0,3),lowerleg01=(80,0,0),upperarm01=(-5,36,-34),cot=52,spine04=(6,0,0)),
 medo=dict(BR,upperleg01=(-84,0,5),lowerleg01=(84,0,0),spine05=(8,0,0),spine03=(16,0,0),spine01=(14,0,0),neck01=(12,0,0),head=(16,0,0),clavicle=(0,-4,0),upperarm01=(-68,14,0),cot=125,mao=.45),
 abraco=dict(BR,upperleg01=(-84,0,3),lowerleg01=(84,0,0),spine03=(10,0,0),head=(14,0,6),**{'upperarm01.L':(-26,30,22),'cot.L':92,'upperarm01.R':(-20,28,10),'cot.R':58},mao=.4),
 mira=dict(BR,upperleg01=(0,-3,0),clavicle=(-6,0,0),upperarm01=(-82,22,20),cot=8,mao=.85,head=(3,0,0),spine03=(6,0,0)),
 camera=dict(BR,**{'upperarm01.R':(-62,20,0),'cot.R':112,'upperarm01.L':(-50,24,8),'cot.L':88},mao=.5,upperleg01=(0,3,0),head=(0,0,-6)),
 escreve=dict(BR,**{'upperarm01.R':(-88,14,6),'cot.R':38,'mao.R':.7,'head':(-4,0,-6),'spine03':(5,0,0)}),
 chora=dict(BR,upperarm01=(-46,26,16),cot=128,mao=.25,head=(22,0,0),neck01=(12,0,0),spine01=(10,0,0),upperleg01=(0,5,0)),
 maoboca=dict(BR,**{'upperarm01.R':(-38,26,20),'cot.R':132,'mao.R':.2,'head':(6,0,4)},upperleg01=(0,5,0)),
 braco_alto=dict(BR,upperarm01=(-150,10,0),cot=22,mao=.15,head=(-14,0,0),upperleg01=(0,5,0)),
 anda=dict(BR,**{'upperleg01.L':(-24,4,0),'lowerleg01.L':(8,0,0),'upperleg01.R':(18,4,0),'lowerleg01.R':(26,0,0),'upperarm01.L':(18,27,0),'upperarm01.R':(-20,27,0)}),
 maos_tras=dict(BR,upperarm01=(24,30,-18),cot=50,mao=.5,upperleg01=(0,5,0)))
def anda(a,f,w=1.):
    """f = fase em voltas"""
    s=math.sin(f*math.tau);c=math.cos(f*math.tau);pose(a,dict(BR,**{'upperleg01.L':(-26*s*w,4,0),'upperleg01.R':(26*s*w,4,0),'lowerleg01.L':(w*(10+38*max(0,c)),0,0),'lowerleg01.R':(w*(10+38*max(0,-c)),0,0),'upperarm01.L':(20*s*w,27,0),'upperarm01.R':(-20*s*w,27,0),'spine03':(4*w,0,3*s*w)}))
