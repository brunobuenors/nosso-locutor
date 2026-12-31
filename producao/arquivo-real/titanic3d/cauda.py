EF=[]
def fazer(n,u,arq):
    t0=time.time();prep(n);M=cena(n,u,DUR[n]);CO.animation_data_clear();fixa(M,CO);bpy.context.view_layer.update();tmp=[q for q in(f(np.array(M.translation),M) for f in EF) if q];r.filepath=arq;bpy.ops.render.render(write_still=True);print('Q',n,round(u,2),round(time.time()-t0,1),flush=True)
    for o in tmp:me=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(me)
for it in ARG.split(','):
    try:
        if ':' in it:n,u=it.split(':');fazer(n,float(u),f'{SAIDA}/{n}_{float(u):05.2f}.png')
        else:
            q=int(it);t_=q/FPS
            if os.path.exists(f'{SAIDA}/{q:04d}.png'):continue
            for n,a,b in TEMPOS:
                if a-1e-6<=t_<b-1e-6:fazer(n,t_-a,f'{SAIDA}/{q:04d}.png');break
    except Exception as ex:import traceback;traceback.print_exc();print('ERRO',it,ex,flush=True)
