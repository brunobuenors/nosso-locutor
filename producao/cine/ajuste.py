import math
from mathutils import Vector
O=bpy.data.objects
ar=[o for o in O if o.type=='LIGHT' and o.data.type=='AREA' and not o.name.startswith('rim')];ar[0].data.energy=5200;ar[1].data.energy=0
for o in O:
    if o.type=='LIGHT' and o.data.type=='SPOT':o.data.energy=150000 if o.name.startswith('farol') else 26000
    if o.type=='LIGHT' and o.name.startswith('cabl'):o.data.energy=700
for nm,pz,e,cor in(('rim1',(-3.5,-3.5,3.2),330,(.45,.80,1)),('rim2',(-4.2,1.5,-.6),140,(.70,.88,1)),('rim3',(3.2,-4.,1.5),190,(.30,.65,1))):
    if nm in O:continue
    d_=bpy.data.lights.new(nm,'AREA');d_.color=cor;d_.energy=e;d_.size=1.6;ob=O.new(nm,d_);S.collection.objects.link(ob);ob['rim']=1;ob.location=pz;ob.rotation_euler=(Vector(pz)).to_track_quat('Z','Y').to_euler()
t=bpy.data.materials['agua'].node_tree
for q in t.nodes:
    if q.type=='VOLUME_SCATTER':q.inputs['Density'].default_value=.0095
    if q.type=='VOLUME_ABSORPTION':q.inputs['Density'].default_value=.011
S.view_settings.exposure=1.25
bpy.data.materials['lodo'].node_tree
U=next(o for o in O if o.type=='EMPTY' and o.animation_data and any(c.name.startswith('farol') for c in o.children));CC=S.camera;CD=CC.data;NF=192
lp=lambda a,b,k:a+(b-a)*k
def pose(f):
    u=min(1,max(0,f/(NF-1)));k=u*u*(3-2*u)*.6+u*.4;tt=f/24
    c=Vector((lp(-17.5,-13.5,k)+.05*math.sin(tt*.9),lp(163,158.5,k),lp(.2,1.9,k)+.04*math.sin(tt*1.2)));al=Vector((lp(-1.5,-2.2,k),lp(137,134,k),lp(11.6,10.4,k)))
    p=Vector((lp(.8,-4.6,k),lp(152,146.0,k),lp(22.5,13.4,k)+.10*math.sin(tt*1.1)));U.location=p;d=Vector((1.2,131,lp(7,8.5,k)))-p
    U.rotation_euler=(lp(-.16,-.06,k)+.015*math.sin(tt*1.3),lp(.09,-.02,k),math.atan2(-d.x,d.y)+lp(.25,.0,k))
    CC.location=c;e=(c-al).to_track_quat('Z','Y').to_euler();e.rotate_axis('Z',.018*math.sin(tt*.6));CC.rotation_euler=e;CD.dof.focus_distance=(p-c).length
for o in O:
    if o.name.startswith('rim'):o.parent=U
for o in(U,CC):o.animation_data_clear()
CD.animation_data_clear()
for f in range(-2,NF+2):
    pose(f)
    for o in(U,CC):o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
    CD.dof.keyframe_insert('focus_distance',frame=f)
CD.lens=22.5;CD.dof.aperture_fstop=.7
