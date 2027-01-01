import bpy,sys,os,time
B,W,H,SPP,FR,OUT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),[int(x) for x in sys.argv[5].split(',')],sys.argv[6]
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(B));S=bpy.context.scene;S.render.resolution_x=W;S.render.resolution_y=H;S.cycles.samples=SPP;OUT=os.path.abspath(OUT)
if os.path.exists('ajuste.py'):exec(open('ajuste.py').read())
for f in FR:
    a=f'{OUT}/{f:04d}.png'
    if len(sys.argv)<8 and os.path.exists(a) and os.path.getsize(a)>0:continue
    t0=time.time();S.cycles.seed=f;S.frame_set(f);S.render.filepath=a;bpy.ops.render.render(write_still=True);print('Q',f,round(time.time()-t0,1),flush=True)
