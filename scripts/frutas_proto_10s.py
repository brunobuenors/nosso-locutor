"""Prototipo completo Frutalandia Blender 10s no Modal: 240 frames Eevee.
GPU A10G, timeout duro 1800s = teto GPU ~US$0.55.
Aprovado pelo Bruno em 2027-01-01 "assim mesmo", sem corrigir a cena.
"""
import os, time
import modal

GPU = "A10G"
PRECO_HORA = 1.10
TIMEOUT_S = 1800
FPS = 24

app = modal.App("frutalandia-proto-10s")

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
           "/root/cena_frutas.py", "-o", "/tmp/frames/f_",
           "-s", "1", "-e", "240", "-a"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    tail = (r.stdout + r.stderr)[-4000:]
    print(tail)
    if r.returncode != 0:
        raise RuntimeError(f"blender rc={r.returncode}: {tail[-1000:]}")
    frames = sorted(glob.glob("/tmp/frames/f_*.png"))
    print(f"FRAMES {len(frames)} tempo={time.time()-t0:.0f}s")
    if len(frames) != 240:
        raise RuntimeError(f"esperava 240 frames, veio {len(frames)}")
    out = "/tmp/fruta-proto-10s-silencioso.mp4"
    subprocess.run(
        ["ffmpeg", "-y", "-framerate", str(FPS), "-start_number", "1",
         "-i", "/tmp/frames/f_%04d.png",
         "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264",
         "-pix_fmt", "yuv420p", "-crf", "18", out],
        check=True, capture_output=True, text=True)
    return {"frames": len(frames), "segundos_gpu": round(time.time() - t0, 1),
            "mp4_bytes": open(out, "rb").read()}


@app.local_entrypoint()
def main():
    t0 = time.time()
    r = renderizar.remote()
    custo = (time.time() - t0) / 3600 * PRECO_HORA
    os.makedirs("video", exist_ok=True)
    caminho = "video/fruta-proto-10s-silencioso.mp4"
    open(caminho, "wb").write(r["mp4_bytes"])
    print(f"RENDER_OK frames={r['frames']} segundos_gpu={r['segundos_gpu']} "
          f"custo_est_gpu=US${custo:.2f} mp4={len(r['mp4_bytes'])} bytes")
