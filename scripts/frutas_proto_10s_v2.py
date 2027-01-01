"""Prototipo Frutalandia Blender 10s no Modal, v2 paralelo.
A v1 estourou o timeout de 1800s renderizando 240 frames em serie
(run 53098598810, 30m36s). Mesma cena aprovada, sem correcao visual:
8 trechos de 30 frames em paralelo, cada um vira segmento MP4 e o
entrypoint concatena. GPU A10G, timeout por trecho 1200s.
"""
import os, time
import modal

GPU = "A10G"
PRECO_HORA = 1.10
TIMEOUT_S = 1200
FPS = 24
TRECHOS = [(i * 30 + 1, i * 30 + 30) for i in range(8)]

app = modal.App("frutalandia-proto-10s-v2")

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
def render_trecho(inicio, fim):
    import glob, subprocess
    t0 = time.time()
    os.makedirs("/tmp/frames", exist_ok=True)
    cmd = ["/opt/blender/blender", "-b", "-noaudio", "--python",
           "/root/cena_frutas.py", "-o", "/tmp/frames/f_",
           "-s", str(inicio), "-e", str(fim), "-a"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    tail = (r.stdout + r.stderr)[-3000:]
    print(f"TRECHO {inicio}-{fim}\n{tail}")
    if r.returncode != 0:
        raise RuntimeError(f"blender rc={r.returncode}: {tail[-1000:]}")
    frames = sorted(glob.glob("/tmp/frames/f_*.png"))
    if len(frames) != fim - inicio + 1:
        raise RuntimeError(f"trecho {inicio}-{fim}: {len(frames)} frames")
    out = f"/tmp/trecho-{inicio:04d}.mp4"
    subprocess.run(
        ["ffmpeg", "-y", "-framerate", str(FPS), "-start_number", str(inicio),
         "-i", "/tmp/frames/f_%04d.png",
         "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264",
         "-pix_fmt", "yuv420p", "-crf", "18", out],
        check=True, capture_output=True, text=True)
    return {"inicio": inicio, "frames": len(frames),
            "segundos_gpu": round(time.time() - t0, 1),
            "mp4_bytes": open(out, "rb").read()}


@app.local_entrypoint()
def main():
    import subprocess
    t0 = time.time()
    resultados = list(render_trecho.starmap(TRECHOS))
    resultados.sort(key=lambda r: r["inicio"])
    total_frames = sum(r["frames"] for r in resultados)
    gpu_s = sum(r["segundos_gpu"] for r in resultados)
    os.makedirs("video/trechos", exist_ok=True)
    lista = []
    for r in resultados:
        caminho = f"video/trechos/trecho-{r['inicio']:04d}.mp4"
        open(caminho, "wb").write(r["mp4_bytes"])
        lista.append(f"file '{os.path.abspath(caminho)}'")
    open("video/trechos/lista.txt", "w").write("\n".join(lista))
    saida = "video/fruta-proto-10s-silencioso.mp4"
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0",
         "-i", "video/trechos/lista.txt",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
         "-r", str(FPS), saida],
        check=True, capture_output=True, text=True)
    custo = gpu_s / 3600 * PRECO_HORA
    print(f"RENDER_OK frames={total_frames} gpu_s_soma={gpu_s} "
          f"parede={time.time()-t0:.0f}s custo_est_gpu=US${custo:.2f} "
          f"mp4={os.path.getsize(saida)} bytes")
