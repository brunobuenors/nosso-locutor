import bpy, math, random, os
from mathutils import Vector
random.seed(7)
FPS=24
# segment starts (s): computed from piper durations +0.35 gap
SEG=[0,3.59,7.86,12.93,16.76,20.50,24.99,29.77]
END=32.2
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.frame_start=1; sc.frame_end=int(END*FPS)
sc.render.fps=FPS
RES=int(os.environ.get('RES_Y','1280'))
sc.render.resolution_x=int(RES*9/16); sc.render.resolution_y=RES; sc.render.resolution_percentage=100
sc.render.engine='CYCLES'
sc.cycles.samples=int(os.environ.get('SAMPLES','64'))
sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'
sc.cycles.adaptive_threshold=0.02; sc.cycles.use_adaptive_sampling=True
sc.cycles.device='GPU'; sc.cycles.max_bounces=6; sc.cycles.transparent_max_bounces=4
sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False
sc.render.use_motion_blur=False
try:
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
except Exception:
    sc.view_settings.view_transform='Filmic'; sc.view_settings.look='Medium High Contrast'
# GPU prefs
try:
    prefs=bpy.context.preferences.addons['cycles'].preferences
    for backend in ('OPTIX','CUDA'):
        try:
            prefs.compute_device_type=backend; prefs.get_devices()
            for d in prefs.devices: d.use=(d.type!='CPU')
            print('CYCLES_BACKEND',backend,[d.name for d in prefs.devices if d.use]); break
        except Exception as e: print('backend fail',backend,e)
except Exception as e: print('gpu prefs fail',e)
# world sky
w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True
bg=w.node_tree.nodes['Background']; bg.inputs[1].default_value=0.85
sky=w.node_tree.nodes.new('ShaderNodeTexSky'); sky.sky_type='NISHITA'
sky.sun_elevation=math.radians(38); sky.sun_rotation=math.radians(125); sky.altitude=300
w.node_tree.links.new(sky.outputs['Color'],bg.inputs[0])

def mat(name,color,rough=0.9,noise_scale=6,bump=0.25,emit=None,emit_str=0):
    m=bpy.data.materials.new(name); m.use_nodes=True
    nt=m.node_tree; bs=nt.nodes['Principled BSDF']
    bs.inputs['Roughness'].default_value=rough
    tex=nt.nodes.new('ShaderNodeTexNoise'); tex.inputs['Scale'].default_value=noise_scale
    tex.inputs['Detail'].default_value=4; tex.inputs['Roughness'].default_value=0.8
    ramp=nt.nodes.new('ShaderNodeValToRGB')
    c=Vector(color)
    ramp.color_ramp.elements[0].color=(*(c*0.62),1)
    ramp.color_ramp.elements[1].color=(*(Vector([min(1,x*1.25) for x in color])),1)
    nt.links.new(tex.outputs['Fac'],ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'],bs.inputs['Base Color'])
    vor=nt.nodes.new('ShaderNodeTexVoronoi'); vor.inputs['Scale'].default_value=noise_scale*2.2
    mix=nt.nodes.new('ShaderNodeMixRGB'); mix.blend_type='MULTIPLY'; mix.inputs['Fac'].default_value=0.35
    nt.links.new(ramp.outputs['Color'],mix.inputs[1]); nt.links.new(vor.outputs['Color'],mix.inputs[2])
    nt.links.new(mix.outputs['Color'],bs.inputs['Base Color'])
    rr=nt.nodes.new('ShaderNodeMapRange'); rr.inputs['From Min'].default_value=0; rr.inputs['From Max'].default_value=1
    rr.inputs['To Min'].default_value=max(0.05,rough-0.25); rr.inputs['To Max'].default_value=min(1,rough+0.1)
    nt.links.new(tex.outputs['Fac'],rr.inputs['Value']); nt.links.new(rr.outputs['Result'],bs.inputs['Roughness'])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=0.04
    nt.links.new(tex.outputs['Fac'],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],bs.inputs['Normal'])
    if emit:
        for _n in ('Emission Color','Emission'):
            if _n in bs.inputs: bs.inputs[_n].default_value=(*emit,1); break
        bs.inputs['Emission Strength'].default_value=emit_str
    return m

M_GRASS=mat('grass',(0.025,0.11,0.018),1,9,0.35)
M_DIRT=mat('dirt',(0.11,0.06,0.025),1,7,0.4)
M_SAND=mat('sand',(0.34,0.23,0.11),1,14,0.2)
M_BRICK=[mat(f'brick{i}',c,0.92,8,0.3) for i,c in enumerate([(0.28,0.055,0.022),(0.36,0.085,0.032),(0.22,0.042,0.018),(0.40,0.13,0.05)])]
M_WOOD=mat('wood',(0.13,0.06,0.02),0.95,5,0.35)
M_LEAF=mat('leaf',(0.015,0.085,0.014),1,6,0.3)
M_TRUNK=mat('trunk',(0.07,0.035,0.015),1,5,0.4)
M_FIRE=mat('fire',(1,0.35,0.02),0.6,3,0,emit=(1,0.30,0.01),emit_str=3)
M_FIRE2=mat('fire2',(1,0.65,0.08),0.6,3,0,emit=(1,0.55,0.05),emit_str=4.5)
M_COAL=mat('coal',(0.08,0.05,0.04),0.9,8,0.3,emit=(1,0.2,0),emit_str=0.7)
M_PIZZA=mat('pizza',(0.85,0.55,0.20),0.8,10,0.15)
M_CHEESE=mat('cheese',(0.95,0.72,0.25),0.65,12,0.1)
M_METAL=mat('metal',(0.45,0.47,0.50),0.45,6,0.1)

def add(mesh_type,loc,scale,material,rot=(0,0,0),name='obj'):
    if mesh_type=='cube': bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot)
    elif mesh_type=='cyl': bpy.ops.mesh.primitive_cylinder_add(location=loc,rotation=rot,vertices=28)
    elif mesh_type=='sphere': bpy.ops.mesh.primitive_uv_sphere_add(location=loc,rotation=rot,segments=24,ring_count=16)
    elif mesh_type=='cone': bpy.ops.mesh.primitive_cone_add(location=loc,rotation=rot,vertices=24)
    elif mesh_type=='plane': bpy.ops.mesh.primitive_plane_add(location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; o.dimensions=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if material: o.data.materials.append(material)
    if mesh_type in ('sphere','cyl','cone'):
        for p in o.data.polygons: p.use_smooth=True
    return o

def key(o,frame,loc=None,scale=None,rot=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=frame)
    if scale is not None: o.scale=scale; o.keyframe_insert('scale',frame=frame)
    if rot is not None: o.rotation_euler=rot; o.keyframe_insert('rotation_euler',frame=frame)

# ground + dirt + sand base
add('plane',(0,0,0),(40,40,0),M_GRASS,name='chao')
add('cyl',(0,0,0.03),(4.6,4.6,0.06),M_DIRT,name='terra')
base=add('cyl',(0,0,0.14),(3.1,3.1,0.22),M_SAND,name='base_areia')
f1=int(SEG[1]*FPS); f2=int(SEG[2]*FPS)
key(base,1,scale=(0.01,0.01,0.01)); key(base,f1,scale=(0.01,0.01,0.01)); key(base,f1+28,scale=(1,1,1))

# brick dome rings; mouth toward -Y (camera side)
bricks=[]
rings=[(1.28,0.38,20),(1.28,0.66,20),(1.22,0.94,19),(1.10,1.20,17),(0.93,1.44,15),(0.72,1.65,12),(0.47,1.82,9),(0.22,1.95,6)]
for ri,(radius,z,count) in enumerate(rings):
    for i in range(count):
        ang=(i/count)*math.tau + (ri%2)*(math.pi/count)
        x,y=math.cos(ang)*radius, math.sin(ang)*radius
        # mouth gap: front (-Y), lower 4 rings
        if ri<4 and y<-radius*0.72 and abs(x)<0.52:
            continue
        b=add('cube',(x,y,z),(0.42,0.24,0.26),random.choice(M_BRICK),rot=(0,0,ang+math.pi/2),name=f'tijolo_{ri}_{i}')
        bev=b.modifiers.new('bev','BEVEL'); bev.width=0.018; bev.segments=2
        bricks.append((b,ri,i))
# arch over mouth
for i,ang in enumerate([math.radians(a) for a in (205,232,270,308,335)]):
    x,y=math.cos(ang)*0.62,-1.18
    z=0.95+math.sin(ang+math.pi/2)*0.0+ (0.42 if i==2 else 0.30 if i in(1,3) else 0.10)
    b=add('cube',(x,y,z),(0.40,0.26,0.26),random.choice(M_BRICK),rot=(0,0,ang),name=f'arco_{i}')
    bev=b.modifiers.new('bev','BEVEL'); bev.width=0.018; bev.segments=2
    bricks.append((b,4,i))
# cap stone
cap=add('cyl',(0,0,2.08),(0.55,0.55,0.14),M_BRICK[1],name='tampa'); bricks.append((cap,8,0))
# animate bricks dropping in ring by ring during seg2
start=f2; span=int((SEG[3]-SEG[2]-0.3)*FPS)
for idx,(b,ri,i) in enumerate(bricks):
    t=start+int((ri/8.0)*span*0.75)+ (i%7)*2
    final=b.location.copy(); final_rot=tuple(b.rotation_euler)
    key(b,1,loc=(final.x,final.y,final.z+4.5),rot=(0.4,0.2,final_rot[2]+0.6))
    key(b,max(2,t-14),loc=(final.x,final.y,final.z+4.5),rot=(0.4,0.2,final_rot[2]+0.6))
    key(b,t,loc=tuple(final),rot=final_rot)
    # gentle lift at seg6 (desmontar hint) only top rings
    if ri>=6:
        f6=int(SEG[6]*FPS)
        key(b,f6+30,loc=tuple(final))
        key(b,f6+75,loc=tuple(final))

# logs + coals + fire inside
fire_objs=[]
for i in range(5):
    ang=i*1.25
    log=add('cyl',(math.cos(ang)*0.18,math.sin(ang)*0.18-0.15,0.34),(0.13,0.13,0.85),M_WOOD,rot=(math.pi/2.3,0,ang),name=f'lenha{i}')
    fire_objs.append(log)
for i in range(9):
    c=add('sphere',(random.uniform(-.35,.35),random.uniform(-.5,.1),0.30),(0.16,0.14,0.10),M_COAL,name=f'brasa{i}')
    fire_objs.append(c)
flames=[]
for i in range(7):
    fl=add('cone',(random.uniform(-.28,.28),random.uniform(-.45,0),0.72),(0.34,0.34,0.95),M_FIRE if i%2 else M_FIRE2,name=f'chama{i}')
    flames.append(fl); fire_objs.append(fl)
f4=int(SEG[4]*FPS)
for o in fire_objs:
    s=tuple(o.scale)
    key(o,1,scale=(0.01,0.01,0.01)); key(o,f4,scale=(0.01,0.01,0.01)); key(o,f4+22,scale=s)
for j,fl in enumerate(flames):
    for fr in range(f4+22,int(END*FPS),12):
        k=1+0.22*math.sin(fr*0.55+j*1.7)
        key(fl,fr,scale=(k,k,1+0.30*math.sin(fr*0.7+j)))
# smoke spheres rising from mouth top
M_SMOKE=mat('smoke',(0.25,0.25,0.27),1,4,0)
M_SMOKE.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=0.12
M_SMOKE.blend_method='BLEND'
for i in range(8):
    sm=add('sphere',(0.1,-0.9,2.1),(0.4,0.4,0.4),M_SMOKE,name=f'fumaca{i}')
    off=i*16
    for cyc in range(3):
        a=f4+20+off+cyc*130
        if a>int(END*FPS): break
        key(sm,a,loc=(0.1,-0.9,2.05),scale=(0.25,0.25,0.25))
        key(sm,min(int(END*FPS),a+120),loc=(0.75,-1.25,3.6),scale=(0.75,0.75,0.75))
    key(sm,1,scale=(0.01,0.01,0.01))

# pizza on peel entering at seg5
peel=add('cube',(0,-2.6,0.42),(0.75,0.85,0.05),M_WOOD,name='pa')
handle=add('cyl',(0,-3.55,0.42),(0.07,0.07,1.15),M_WOOD,rot=(math.pi/2,0,0),name='cabo')
pizza=add('cyl',(0,-2.6,0.50),(0.68,0.68,0.07),M_PIZZA,name='pizza')
cheese=add('cyl',(0,-2.6,0.545),(0.58,0.58,0.03),M_CHEESE,name='queijo')
f5=int(SEG[5]*FPS)
for o,dy in [(peel,0),(handle,-0.95)]:
    z=o.location.z
    key(o,1,loc=(0,-4.6+dy,z)); key(o,f5+8,loc=(0,-4.6+dy,z))
    key(o,f5+52,loc=(0,-1.55+dy,z)); key(o,f5+78,loc=(0,-2.75+dy,z))
    key(o,int(END*FPS),loc=(0,-2.75+dy,z))
# pizza stays inside after peel leaves: separate move
key(pizza,1,loc=(0,-4.6,0.50)); key(pizza,f5+8,loc=(0,-4.6,0.50)); key(pizza,f5+52,loc=(0,-1.12,0.50)); key(pizza,int(END*FPS),loc=(0,-1.12,0.50))
key(cheese,1,loc=(0,-4.6,0.545)); key(cheese,f5+8,loc=(0,-4.6,0.545)); key(cheese,f5+52,loc=(0,-1.12,0.545)); key(cheese,int(END*FPS),loc=(0,-1.12,0.545))

# background: trees, fence, wood pile, sacks of bricks
for i,(x,y,s) in enumerate([(-4.5,3.5,1.2),(4.8,3.0,1.4),(-6,0.5,1.0),(6.2,-0.5,1.1),(2.5,5.5,1.3),(-2.8,5.8,1.15)]):
    add('cyl',(x,y,0.8*s),(0.28*s,0.28*s,1.6*s),M_TRUNK,name=f'tronco{i}')
    add('sphere',(x,y,2.1*s),(2.0*s,2.0*s,1.7*s),M_LEAF,name=f'copa{i}')
    add('sphere',(x+0.55*s,y+0.2,1.7*s),(1.3*s,1.3*s,1.1*s),M_LEAF,name=f'copa{i}b')
for i in range(7):
    add('cube',(-4.2+i*1.4,4.4,0.55),(0.14,0.14,1.1),M_WOOD,name=f'cerca{i}')
add('cube',(0,4.4,0.82),(8.6,0.08,0.14),M_WOOD,name='cerca_h1')
add('cube',(0,4.4,0.42),(8.6,0.08,0.14),M_WOOD,name='cerca_h2')
for i in range(6):
    add('cyl',(2.45+(i%3)*0.22,-1.7+(i//3)*0.24,0.18+(i//3)*0.05),(0.17,0.17,0.95),M_WOOD,rot=(math.pi/2,0,0.15),name=f'pilha{i}')
for i in range(8):
    add('cube',(-2.5+(i%4)*0.46,-1.8+(i//4)*0.30,0.16+(i//4)*0.28),(0.42,0.24,0.26),random.choice(M_BRICK),rot=(0,0,0.1*i),name=f'reserva{i}')

# grass tufts (instanced cones) + stones
tuft=add('cone',(0,0,-5),(0.16,0.16,0.34),M_LEAF,name='tufo_base')
for i in range(900):
    a=random.uniform(0,math.tau); r=2.6+random.random()**0.6*7.5
    x,y=math.cos(a)*r,math.sin(a)*r
    if y>3.9 and abs(x)<4.6: continue
    o=tuft.copy(); sc.collection.objects.link(o)
    o.location=(x,y,0.13); o.scale=(random.uniform(.7,1.5),random.uniform(.7,1.5),random.uniform(.7,1.6))
    o.rotation_euler=(random.uniform(-.18,.18),random.uniform(-.18,.18),random.uniform(0,3))
for i in range(60):
    a=random.uniform(0,math.tau); r=2.4+random.random()*6
    st=add('sphere',(math.cos(a)*r,math.sin(a)*r,0.03),(random.uniform(.08,.3),random.uniform(.08,.24),random.uniform(.05,.14)),M_DIRT,name=f'pedra{i}')
    tex=bpy.data.textures.new(f'disp{i}','CLOUDS'); tex.noise_scale=0.25
    dm=st.modifiers.new('disp','DISPLACE'); dm.texture=tex; dm.strength=0.05
# foliage displacement on tree crowns
for o in list(bpy.data.objects):
    if o.name.startswith('copa'):
        tex=bpy.data.textures.new('folha_'+o.name,'CLOUDS'); tex.noise_scale=0.35
        dm=o.modifiers.new('disp','DISPLACE'); dm.texture=tex; dm.strength=0.34
        sub=o.modifiers.new('sub','SUBSURF'); sub.levels=2; sub.render_levels=2
# lights: warm sun + fire point
bpy.ops.object.light_add(type='SUN',location=(6,-4,9))
sun=bpy.context.object; sun.data.energy=5.0; sun.data.color=(1,0.78,0.55); sun.rotation_euler=(math.radians(52),0,math.radians(38))
bpy.ops.object.light_add(type='POINT',location=(0,-0.5,0.9))
fp=bpy.context.object; fp.data.energy=0; fp.data.color=(1,0.45,0.12)
fp.data.keyframe_insert('energy',frame=1); fp.data.keyframe_insert('energy',frame=f4)
for fr in range(f4,int(END*FPS),10):
    fp.data.energy=55+22*math.sin(fr*0.6); fp.data.keyframe_insert('energy',frame=fr)

# camera orbit/zoom per segment
bpy.ops.object.camera_add()
cam=bpy.context.object; sc.camera=cam; cam.data.lens=42; cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=5.6
target=bpy.data.objects.new('alvo',None); sc.collection.objects.link(target); target.location=(0,0,1.0)
cam.data.dof.focus_object=target
con=cam.constraints.new('TRACK_TO'); con.target=target; con.track_axis='TRACK_NEGATIVE_Z'; con.up_axis='UP_Y'
# (time, angle_deg from -Y, radius, height, target_z)
shots=[(0,-28,7.6,3.2,1.0),(SEG[1],18,6.4,2.6,0.7),(SEG[2],-32,6.8,3.0,1.1),(SEG[3],0,5.2,1.9,0.95),
       (SEG[4],-14,4.9,1.8,0.9),(SEG[5],10,5.6,2.2,0.95),(SEG[6],30,7.4,3.4,1.1),(END,36,8.2,3.8,1.1)]
for t,ang,r,h,tz in shots:
    a=math.radians(ang)
    key(cam,max(1,int(t*FPS)),loc=(math.sin(a)*r,-math.cos(a)*r,h))
    key(target,max(1,int(t*FPS)),loc=(0,0,tz))
# smooth interpolation default bezier fine
print('objects',len(bpy.data.objects),'bricks',len(bricks))
