"""Frames-guia Frutalandia Blender no Modal: so 3 frames (36, 108, 200).
Eevee GPU A10G, timeout duro 900s = teto GPU ~US$0.28.
Aprovado pelo Bruno em 2027-01-01 (prototipo 10s, frames antes do render completo).
"""
import os, time
import modal

GPU = "A10G"
PRECO_HORA = 1.10
TIMEOUT_S = 900
FRAMES = [36, 108, 200]

app = modal.App("frutalandia-proto-frames")

imagem = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install("wget", "xz-utils", "ffmpeg", "libgl1", "libegl1", "libxkbcommon0",
                 "libsm6", "libxi6", "libxrender1", "libxfixes3")
    .run_commands(
        "cd /opt && wget -q https://download.blender.org/release/Blender4.2/blender-4.2.3-linux-x64.tar.xz "
        "&& tar -xf blender-4.2.3-linux-x64.tar.xz && mv blender-4.2.3-linux-x64 blender "
        "&& rm blender-4.2.3-linux-x64.tar.xz && /opt/blender/blender --version | head -1"
    )
    .add_local_file(os.path.join(os.path.dirname(__file__), "cena_frutas.py"),
                    "/root/cena_frutas.py")
)


@app.function(image=imagem, gpu=GPU, timeout=TIMEOUT_S, cpu=4, memory=16384)
def renderizar():
    import glob, subprocess
    t0 = time.time()
    os.makedirs("/tmp/frames", exist_ok=True)
    cmd = ["/opt/blender/blender", "-b", "-noaudio", "--python",
           "/root/cena_frutas.py", "-o", "/tmp/frames/f_"]
    for f in FRAMES:
        cmd += ["-f", str(f)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    tail = (r.stdout + r.stderr)[-4000:]
    print(tail)
    if r.returncode != 0:
        raise RuntimeError(f"blender rc={r.returncode}: {tail[-1000:]}")
    arquivos = sorted(glob.glob("/tmp/frames/f_*.png"))
    print(f"FRAMES_GERADOS {arquivos} tempo={time.time()-t0:.0f}s")
    if len(arquivos) != len(FRAMES):
        raise RuntimeError(f"esperava {len(FRAMES)} frames, veio {arquivos}")
    return {"segundos_gpu": round(time.time() - t0, 1),
            "pngs": [open(a, "rb").read() for a in arquivos]}


@app.local_entrypoint()
def main():
    t0 = time.time()
    r = renderizar.remote()
    custo = (time.time() - t0) / 3600 * PRECO_HORA
    os.makedirs("video", exist_ok=True)
    for i, png in enumerate(r["pngs"], 1):
        caminho = f"video/fruta-proto-frame{i}.png"
        open(caminho, "wb").write(png)
        print("SALVO", caminho, len(png), "bytes")
    print(f"FRAMES_OK segundos_gpu={r['segundos_gpu']} custo_est_gpu=US${custo:.2f}")
