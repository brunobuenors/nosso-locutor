"""Frutalandia Blender - prototipo novelinha 10s (240 frames, 24fps, 9:16).
Moranguinha + Limao num cafe. Eevee. Roteiro:
 beat1 1-72    Moranguinha acena e fala: "Oi, Limao! Voce veio!"
 beat2 73-144  Limao vira pra ela, mao no peito: "Eu prometi, ne? Trouxe seu suco favorito."
 beat3 145-240 Moranguinha surpresa, maos nas bochechas, sorriso, coracao sobe:
               "Voce lembrou! E por isso que eu te amo."
Sem audio nesta etapa (timing de boca por beat).
"""
import bpy, math, os
from mathutils import Vector

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.frame_start, sc.frame_end, sc.render.fps = 1, 240, 24
sc.render.resolution_x, sc.render.resolution_y = 720, 1280
sc.render.resolution_percentage = 100
sc.render.engine = 'BLENDER_EEVEE_NEXT'
try:
    sc.eevee.taa_render_samples = 64
    sc.eevee.use_raytracing = True
except Exception as e:
    print('eevee opts', e)
try:
    sc.view_settings.view_transform = 'AgX'
    sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception:
    sc.view_settings.view_transform = 'Filmic'

w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes['Background']
bg.inputs[0].default_value = (1.0, 0.85, 0.70, 1)
bg.inputs[1].default_value = 0.55

# ---------- materiais ----------
def mat(name, color, rough=0.6, emit=None, emit_str=0.0, alpha=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bs = m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value = (*color, 1)
    bs.inputs['Roughness'].default_value = rough
    if emit:
        for n in ('Emission Color', 'Emission'):
            if n in bs.inputs:
                bs.inputs[n].default_value = (*emit, 1); break
        bs.inputs['Emission Strength'].default_value = emit_str
    if alpha is not None:
        bs.inputs['Alpha'].default_value = alpha
        try: m.surface_render_method = 'DITHERED'
        except Exception: pass
    return m

M = {
 'morango':  mat('morango',  (0.72, 0.045, 0.06), 0.45),
 'semente':  mat('semente',  (1.0, 0.85, 0.55), 0.6),
 'folha':    mat('folha',    (0.05, 0.42, 0.10), 0.7),
 'vestido':  mat('vestido',  (0.98, 0.35, 0.55), 0.65),
 'vestido2': mat('vestido2', (1.0, 0.62, 0.75), 0.65),
 'pele_m':   mat('pele_m',   (0.95, 0.45, 0.42), 0.6),
 'limao':    mat('limao',    (0.72, 0.80, 0.10), 0.5),
 'camisa':   mat('camisa',   (0.08, 0.45, 0.22), 0.7),
 'calca':    mat('calca',    (0.08, 0.18, 0.55), 0.7),
 'olho':     mat('olho',     (0.02, 0.02, 0.03), 0.25),
 'branco':   mat('branco',   (1, 1, 1), 0.4),
 'boca':     mat('boca',     (0.35, 0.03, 0.08), 0.5),
 'blush':    mat('blush',    (1.0, 0.45, 0.50), 0.8),
 'sapato':   mat('sapato',   (0.55, 0.05, 0.18), 0.5),
 'sapato_l': mat('sapato_l', (0.16, 0.10, 0.06), 0.6),
 'parede':   mat('parede',   (0.96, 0.87, 0.72), 0.95),
 'madeira':  mat('madeira',  (0.42, 0.24, 0.11), 0.8),
 'madeira2': mat('madeira2', (0.50, 0.30, 0.15), 0.8),
 'mesa':     mat('mesa',     (0.98, 0.94, 0.86), 0.5),
 'vidro':    mat('vidro',    (0.85, 0.95, 1.0), 0.15, alpha=0.35),
 'suco_l':   mat('suco_l',   (1.0, 0.55, 0.05), 0.35),
 'suco_m':   mat('suco_m',   (0.95, 0.15, 0.30), 0.35),
 'janela':   mat('janela',   (1.0, 0.92, 0.75), 0.9, emit=(1.0, 0.85, 0.60), emit_str=1.6),
 'lampada':  mat('lampada',  (0.10, 0.35, 0.30), 0.5),
 'bulbo':    mat('bulbo',    (1.0, 0.85, 0.55), 0.5, emit=(1.0, 0.75, 0.40), emit_str=3.0),
 'vaso':     mat('vaso',     (0.65, 0.28, 0.14), 0.8),
 'coracao':  mat('coracao',  (0.95, 0.10, 0.28), 0.4, emit=(0.9, 0.08, 0.22), emit_str=0.55),
 'quadro':   mat('quadro',   (0.55, 0.75, 0.85), 0.8),
}

# ---------- helpers ----------
def link(obj, parent=None, material=None):
    if material: obj.data.materials.append(material)
    if parent: obj.parent = parent
    return obj

def box(name, loc, scale, material, parent=None, bevel=0.03, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.active_object; o.name = name; o.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        mod = o.modifiers.new('bev', 'BEVEL'); mod.width = bevel; mod.segments = 2
    return link(o, parent, material)

def sphere(name, loc, scale, material, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc, rotation=rot, segments=32, ring_count=24)
    o = bpy.context.active_object; o.name = name; o.scale = scale
    bpy.ops.object.shade_smooth()
    return link(o, parent, material)

def cyl(name, loc, radius, depth, material, parent=None, rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_cylinder_add(location=loc, rotation=rot, radius=radius, depth=depth, vertices=32)
    o = bpy.context.active_object; o.name = name; o.scale = scale
    bpy.ops.object.shade_smooth()
    return link(o, parent, material)

def cone(name, loc, r1, r2, depth, material, parent=None, rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_cone_add(location=loc, rotation=rot, radius1=r1, radius2=r2, depth=depth, vertices=32)
    o = bpy.context.active_object; o.name = name; o.scale = scale
    bpy.ops.object.shade_smooth()
    return link(o, parent, material)

def empty(name, loc, parent=None):
    o = bpy.data.objects.new(name, None); o.empty_display_size = 0.08
    sc.collection.objects.link(o); o.location = loc
    if parent: o.parent = parent
    return o

def key(obj, frame, loc=None, rot=None, scale=None):
    if loc is not None:
        obj.location = loc; obj.keyframe_insert('location', frame=frame)
    if rot is not None:
        obj.rotation_euler = rot; obj.keyframe_insert('rotation_euler', frame=frame)
    if scale is not None:
        obj.scale = scale; obj.keyframe_insert('scale', frame=frame)

D = math.radians

# ---------- cenario cafe ----------
# piso tabuas
for i in range(9):
    box(f'tabua{i}', (-2.4 + i * 0.6, -0.4, -0.03), (0.58, 5.4, 0.06),
        M['madeira'] if i % 2 else M['madeira2'], bevel=0.005)
box('parede_fundo', (0, 1.75, 1.9), (5.6, 0.12, 3.8), M['parede'], bevel=0.01)
box('rodape', (0, 1.68, 0.10), (5.6, 0.05, 0.20), M['madeira2'], bevel=0.01)
# janela esquerda com luz
box('janela_luz', (-1.55, 1.67, 2.15), (1.15, 0.04, 1.5), M['janela'], bevel=0.01)
for dx, dz, sx, sz in [(-0.60, 0, 0.07, 1.56), (0.60, 0, 0.07, 1.56), (0, 0.78, 1.27, 0.07),
                       (0, -0.78, 1.27, 0.07), (0, 0, 0.05, 1.5), (0, 0, 1.15, 0.05)]:
    box('janela_moldura', (-1.55 + dx, 1.65, 2.15 + dz), (sx, 0.06, sz), M['madeira'], bevel=0.008)
# quadro direita
box('quadro_moldura', (1.62, 1.67, 2.25), (0.85, 0.05, 0.65), M['madeira'], bevel=0.01)
box('quadro_arte', (1.62, 1.64, 2.25), (0.72, 0.03, 0.52), M['quadro'], bevel=0.005)
sphere('quadro_sol', (1.45, 1.62, 2.38), (0.11, 0.02, 0.11), M['suco_l'])
# luminaria pendente
cyl('fio_lampada', (0, -0.35, 3.35), 0.012, 0.9, M['olho'])
cone('cupula', (0, -0.35, 2.92), 0.30, 0.07, 0.26, M['lampada'])
sphere('bulbo', (0, -0.35, 2.80), (0.07, 0.07, 0.09), M['bulbo'])
# planta canto direito
cone('vaso', (1.85, 0.85, 0.22), 0.20, 0.27, 0.44, M['vaso'])
cyl('tronco_planta', (1.85, 0.85, 0.62), 0.035, 0.5, M['madeira'])
for i, (dx, dy, dz, s) in enumerate([(0, 0, 1.15, 0.34), (-0.24, 0, 0.95, 0.26), (0.24, 0.05, 1.0, 0.27),
                                     (0, -0.15, 1.32, 0.25), (-0.12, 0.12, 1.28, 0.22)]):
    sphere(f'planta{i}', (1.85 + dx, 0.85 + dy, dz), (s, s * 0.85, s), M['folha'])
# mesa redonda + sucos
cyl('mesa_tampo', (0, -0.42, 0.78), 0.58, 0.05, M['mesa'])
cyl('mesa_pe', (0, -0.42, 0.39), 0.05, 0.76, M['madeira'])
cyl('mesa_base', (0, -0.42, 0.03), 0.30, 0.05, M['madeira'])
for nome, x, suco in [('m', -0.28, M['suco_m']), ('l', 0.28, M['suco_l'])]:
    cyl(f'copo_{nome}', (x, -0.42, 0.90), 0.075, 0.19, M['vidro'])
    cyl(f'suco_{nome}', (x, -0.42, 0.895), 0.066, 0.16, suco)
    cyl(f'canudo_{nome}', (x + 0.03, -0.42, 1.04), 0.011, 0.24, M['vestido'], rot=(0, D(18), 0))
# cadeiras atras dos personagens
for cx in (-0.85, 0.85):
    box('cadeira_assento', (cx, 0.38, 0.48), (0.52, 0.48, 0.06), M['madeira2'])
    box('cadeira_encosto', (cx, 0.60, 0.92), (0.52, 0.06, 0.85), M['madeira2'])
    for dx in (-0.22, 0.22):
        for dy in (0.18, 0.56):
            cyl('cadeira_pe', (cx + dx, dy, 0.24), 0.028, 0.48, M['madeira'])

# ---------- personagens ----------
def rosto(head_pivot, r, blush=True):
    """Olhos/boca/blush na frente (-Y) da cabeca. Retorna (olhos, boca)."""
    olhos = []
    for sx in (-1, 1):
        o = sphere('olho', (sx * r * 0.38, -r * 0.86, 0.03), (0.055, 0.035, 0.075), M['olho'], parent=head_pivot)
        sphere('brilho', (sx * r * 0.38 - 0.02, -r * 0.90, 0.075), (0.018, 0.012, 0.024), M['branco'], parent=head_pivot)
        olhos.append(o)
        if blush:
            sphere('blush', (sx * r * 0.62, -r * 0.78, -0.10), (0.075, 0.025, 0.045), M['blush'], parent=head_pivot)
    boca = sphere('boca', (0, -r * 0.92, -0.14), (0.075, 0.030, 0.028), M['boca'], parent=head_pivot)
    return olhos, boca

def braco(root, sx, mat_braco, mat_mao):
    piv = empty('ombro', (sx * 0.34, 0, 1.28), parent=root)
    box('braco', (sx * 0.05, 0, -0.24), (0.15, 0.17, 0.52), mat_braco, parent=piv, bevel=0.05)
    sphere('mao', (sx * 0.05, 0, -0.53), (0.085, 0.085, 0.09), mat_mao, parent=piv)
    return piv

# Moranguinha (esquerda)
mora = empty('Moranguinha', (-0.85, 0.05, 0))
for sx in (-1, 1):
    box('perna_m', (sx * 0.14, 0, 0.30), (0.17, 0.19, 0.60), M['pele_m'], parent=mora, bevel=0.05)
    box('sapato_m', (sx * 0.14, -0.05, 0.05), (0.19, 0.32, 0.10), M['sapato'], parent=mora, bevel=0.04)
cone('saia', (0, 0, 0.78), 0.42, 0.24, 0.46, M['vestido'], parent=mora)
box('tronco_m', (0, 0, 1.13), (0.52, 0.34, 0.42), M['vestido'], parent=mora, bevel=0.07)
box('faixa_m', (0, -0.16, 1.02), (0.54, 0.05, 0.10), M['vestido2'], parent=mora, bevel=0.02)
sphere('laco_m', (0, -0.20, 1.28), (0.09, 0.04, 0.06), M['vestido2'], parent=mora)
m_braco_e = braco(mora, -1, M['pele_m'], M['pele_m'])
m_braco_d = braco(mora, 1, M['pele_m'], M['pele_m'])
m_cabeca = empty('cabeca_m', (0, 0, 1.72), parent=mora)
sphere('cabeca_morango', (0, 0, 0.02), (0.40, 0.37, 0.44), M['morango'], parent=m_cabeca)
cone('ponta_morango', (0, 0, -0.38), 0.16, 0.02, 0.22, M['morango'], parent=m_cabeca, rot=(D(180), 0, 0))
# sementinhas (testa, laterais, queixo - fora do rosto)
import random
random.seed(11)
for i in range(42):
    th = random.uniform(-2.6, 2.6)          # ao redor, evitando centro da frente
    ph = random.uniform(-1.15, 1.25)        # altura
    x = 0.40 * math.cos(ph) * math.sin(th)
    y = -0.37 * math.cos(ph) * math.cos(th)
    z = 0.02 + 0.44 * math.sin(ph)
    if y < -0.24 and abs(x) < 0.24 and -0.25 < z < 0.22:
        continue                            # nao cobre olhos/boca
    sphere(f'semente{i}', (x * 1.01, y * 1.01, z), (0.020, 0.012, 0.030), M['semente'], parent=m_cabeca)
# folhas no topo
for i in range(6):
    a = i * math.pi / 3
    sphere(f'folha_m{i}', (0.17 * math.cos(a), 0.17 * math.sin(a), 0.44),
           (0.16, 0.07, 0.045), M['folha'], parent=m_cabeca, rot=(0, D(-28), a))
cyl('cabinho_m', (0, 0, 0.52), 0.025, 0.16, M['folha'], parent=m_cabeca, rot=(D(12), 0, 0))
m_olhos, m_boca = rosto(m_cabeca, 0.40)

# Limao (direita)
lima = empty('Limao', (0.85, 0.05, 0))
for sx in (-1, 1):
    box('perna_l', (sx * 0.15, 0, 0.32), (0.20, 0.22, 0.64), M['calca'], parent=lima, bevel=0.05)
    box('sapato_l', (sx * 0.15, -0.05, 0.05), (0.21, 0.34, 0.10), M['sapato_l'], parent=lima, bevel=0.04)
box('tronco_l', (0, 0, 1.02), (0.56, 0.36, 0.66), M['camisa'], parent=lima, bevel=0.07)
box('gola_l', (0, -0.17, 1.30), (0.30, 0.04, 0.09), M['branco'], parent=lima, bevel=0.02)
l_braco_e = braco(lima, -1, M['camisa'], M['limao'])
l_braco_d = braco(lima, 1, M['camisa'], M['limao'])
l_cabeca = empty('cabeca_l', (0, 0, 1.74), parent=lima)
sphere('cabeca_limao', (0, 0, 0.02), (0.36, 0.34, 0.46), M['limao'], parent=l_cabeca)
cone('ponta_limao_topo', (0, 0, 0.50), 0.09, 0.02, 0.14, M['limao'], parent=l_cabeca)
cone('ponta_limao_baixo', (0, 0, -0.46), 0.09, 0.02, 0.14, M['limao'], parent=l_cabeca, rot=(D(180), 0, 0))
sphere('folha_l', (0.14, 0, 0.56), (0.17, 0.06, 0.04), M['folha'], parent=l_cabeca, rot=(0, D(-24), D(-18)))
l_olhos, l_boca = rosto(l_cabeca, 0.36, blush=False)
# sobrancelhas
for sx in (-1, 1):
    box('sobrancelha_l', (sx * 0.14, -0.315, 0.17), (0.13, 0.03, 0.035), M['folha'],
        parent=l_cabeca, bevel=0.01, rot=(0, 0, sx * D(-8)))

# coracao (beat3)
coracao = empty('coracao', (-0.85, -0.35, 1.55))
sphere('coracao_e', (-0.075, 0, 0.07), (0.085, 0.05, 0.085), M['coracao'], parent=coracao)
sphere('coracao_d', (0.075, 0, 0.07), (0.085, 0.05, 0.085), M['coracao'], parent=coracao)
cone('coracao_ponta', (0, 0, -0.06), 0.115, 0.01, 0.20, M['coracao'], parent=coracao, rot=(D(180), 0, 0))
coracao.scale = (0.001, 0.001, 0.001)

# ---------- luzes ----------
def luz(name, tipo, loc, energia, cor, rot=(0, 0, 0), tamanho=1.0):
    ld = bpy.data.lights.new(name, tipo); ld.energy = energia; ld.color = cor
    if tipo == 'AREA': ld.shape = 'DISK'; ld.size = tamanho
    if tipo == 'SUN': ld.angle = D(18)
    o = bpy.data.objects.new(name, ld); sc.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    return o

luz('sol_janela', 'SUN', (-2.5, -1.0, 3.2), 2.6, (1.0, 0.82, 0.62), rot=(D(52), 0, D(-32)))
luz('luz_lampada', 'POINT', (0, -0.35, 2.72), 26, (1.0, 0.78, 0.52))
luz('preenchimento', 'AREA', (0, -4.2, 2.4), 260, (1.0, 0.90, 0.80), rot=(D(78), 0, 0), tamanho=3.0)

# ---------- camera ----------
alvo = empty('alvo_camera', (0, 0, 1.25))
cam_data = bpy.data.cameras.new('Camera'); cam_data.lens = 42
cam = bpy.data.objects.new('Camera', cam_data); sc.collection.objects.link(cam)
sc.camera = cam
con = cam.constraints.new('TRACK_TO'); con.target = alvo
con.track_axis = 'TRACK_NEGATIVE_Z'; con.up_axis = 'UP_Y'

# ---------- animacao ----------
def falar(boca, ini, fim):
    f = ini
    aberta = True
    while f <= fim:
        key(boca, f, scale=(0.075, 0.030, 0.075 if aberta else 0.026))
        aberta = not aberta; f += 4
    key(boca, fim + 2, scale=(0.085, 0.030, 0.030))  # sorriso fechado

def piscar(olhos, frames):
    for f in frames:
        for o in olhos:
            key(o, f - 2, scale=(0.055, 0.035, 0.075))
            key(o, f,     scale=(0.055, 0.035, 0.012))
            key(o, f + 2, scale=(0.055, 0.035, 0.075))

# poses base
for piv in (m_braco_e, m_braco_d, l_braco_e, l_braco_d):
    key(piv, 1, rot=(0, 0, 0))
key(m_cabeca, 1, rot=(0, 0, D(14)))
key(l_cabeca, 1, rot=(0, 0, D(-6)))
key(mora, 1, loc=(-0.85, 0.05, 0)); key(lima, 1, loc=(0.85, 0.05, 0))

# BEAT 1 (1-72): Moranguinha acena (braco esquerdo dela, tela esquerda) e fala
for f, ry, rx in [(1, 0, 0), (10, D(150), 0), (20, D(150), D(-26)), (30, D(150), D(26)),
                  (40, D(150), D(-26)), (50, D(150), D(20)), (62, D(120), 0), (72, D(30), 0)]:
    key(m_braco_e, f, rot=(rx, ry, 0))
key(m_cabeca, 18, rot=(D(4), D(10), D(16)))
key(m_cabeca, 40, rot=(D(-3), D(-8), D(12)))
key(m_cabeca, 72, rot=(0, 0, D(14)))
key(mora, 12, loc=(-0.85, 0.05, 0.05)); key(mora, 24, loc=(-0.85, 0.05, 0))
key(mora, 36, loc=(-0.85, 0.05, 0.05)); key(mora, 48, loc=(-0.85, 0.05, 0))
falar(m_boca, 8, 64)
key(l_cabeca, 30, rot=(0, 0, D(-14)))   # Limao olha pra ela
key(l_cabeca, 72, rot=(0, 0, D(-16)))

# BEAT 2 (73-144): Limao mao no peito, fala; Moranguinha escuta
key(l_braco_e, 73, rot=(0, 0, 0))
key(l_braco_e, 88, rot=(D(-72), D(-34), 0))
key(l_braco_e, 128, rot=(D(-78), D(-30), 0))
key(l_braco_e, 144, rot=(D(-40), D(-16), 0))
key(l_braco_d, 96, rot=(D(-38), D(18), 0))    # gesto aberto com a outra mao
key(l_braco_d, 120, rot=(D(-52), D(26), 0))
key(l_braco_d, 144, rot=(D(-14), D(6), 0))
key(l_cabeca, 90, rot=(D(5), D(6), D(-18)))
key(l_cabeca, 118, rot=(D(-2), D(-5), D(-15)))
key(l_cabeca, 144, rot=(0, 0, D(-14)))
falar(l_boca, 82, 140)
key(m_braco_e, 84, rot=(D(-16), D(10), 0))
key(m_braco_d, 84, rot=(D(-16), D(-10), 0))
key(m_cabeca, 100, rot=(D(3), D(9), D(15)))
key(m_cabeca, 144, rot=(0, 0, D(13)))

# BEAT 3 (145-240): surpresa maos nas bochechas -> sorriso + coracao
key(m_braco_e, 145, rot=(D(-16), D(10), 0)); key(m_braco_d, 145, rot=(D(-16), D(-10), 0))
key(m_braco_e, 160, rot=(D(-128), D(38), 0)); key(m_braco_d, 160, rot=(D(-128), D(-38), 0))
key(m_braco_e, 196, rot=(D(-122), D(34), 0)); key(m_braco_d, 196, rot=(D(-122), D(-34), 0))
key(m_braco_e, 226, rot=(D(-58), D(20), 0));  key(m_braco_d, 226, rot=(D(-58), D(-20), 0))
key(m_braco_e, 240, rot=(D(-44), D(14), 0));  key(m_braco_d, 240, rot=(D(-44), D(-14), 0))
key(m_cabeca, 158, rot=(D(-7), 0, D(6)))      # surpresa, cabeca pra tras
key(m_cabeca, 196, rot=(D(2), D(6), D(10)))
key(m_cabeca, 240, rot=(D(4), D(8), D(13)))   # carinho olhando pra ele
for o in m_olhos:                              # olhos arregalados na surpresa
    key(o, 145, scale=(0.055, 0.035, 0.075))
    key(o, 160, scale=(0.068, 0.040, 0.098))
    key(o, 200, scale=(0.058, 0.036, 0.080))
key(m_boca, 145, scale=(0.085, 0.030, 0.030))
key(m_boca, 160, scale=(0.045, 0.032, 0.085))  # "o" de surpresa
falar(m_boca, 172, 224)
key(m_boca, 232, scale=(0.105, 0.030, 0.042))  # sorrisao final
key(m_boca, 240, scale=(0.105, 0.030, 0.042))
key(mora, 152, loc=(-0.85, 0.05, 0.07)); key(mora, 166, loc=(-0.85, 0.05, 0))
key(l_cabeca, 170, rot=(D(4), D(-6), D(-17)))
key(l_cabeca, 240, rot=(D(3), 0, D(-15)))
key(l_braco_e, 180, rot=(D(-66), D(-30), 0))
key(l_braco_e, 240, rot=(D(-60), D(-26), 0))
# coracao sobe
key(coracao, 188, loc=(-0.85, -0.35, 1.55), scale=(0.001, 0.001, 0.001))
key(coracao, 204, loc=(-0.80, -0.38, 2.05), scale=(1.0, 1.0, 1.0))
key(coracao, 224, loc=(-0.72, -0.40, 2.42), scale=(1.12, 1.12, 1.12))
key(coracao, 240, loc=(-0.66, -0.40, 2.62), scale=(1.05, 1.05, 1.05))

piscar(m_olhos, [56, 132])
piscar(l_olhos, [44, 156, 214])

# camera: cortes por beat + push-in leve
key(cam, 1,   loc=(0, -5.6, 1.55)); key(alvo, 1,   loc=(0, 0, 1.22))
key(cam, 72,  loc=(0, -5.0, 1.50)); key(alvo, 72,  loc=(0, 0, 1.24))
key(cam, 73,  loc=(0.55, -4.3, 1.55)); key(alvo, 73,  loc=(0.35, 0, 1.28))
key(cam, 144, loc=(0.45, -3.9, 1.52)); key(alvo, 144, loc=(0.30, 0, 1.30))
key(cam, 145, loc=(-0.55, -4.3, 1.55)); key(alvo, 145, loc=(-0.35, 0, 1.28))
key(cam, 240, loc=(-0.30, -3.7, 1.50)); key(alvo, 240, loc=(-0.15, 0, 1.30))

sc.frame_set(36)
print('CENA_FRUTAS_OK objetos=', len(bpy.data.objects))
