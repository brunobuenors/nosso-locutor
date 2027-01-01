"""Teste pequeno Blender Cycles GPU no Modal - forno de tijolos.

24 frames (1s a 24fps, frames 400-423 da cena), 720x1280, 32 samples.
GPU A10G ~US$1.10/h, timeout duro 900s = teto GPU ~US$0.28.
Autorizado pelo Bruno em 2026-12-31 como teste pequeno.
"""
import os, time
import modal

GPU = "A10G"
PRECO_HORA = 1.10
TIMEOUT_S = 900
FPS = 24
FRAME_INI, FRAME_FIM = 400, 423

app = modal.App("blender-forno-teste")

imagem = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install("wget", "xz-utils", "ffmpeg", "libgl1", "libegl1", "libxkbcommon0",
                 "libsm6", "libxi6", "libxrender1", "libxfixes3")
    .run_commands(
        "cd /opt && wget -q https://download.blender.org/release/Blender4.2/blender-4.2.3-linux-x64.tar.xz "
        "&& tar -xf blender-4.2.3-linux-x64.tar.xz && mv blender-4.2.3-linux-x64 blender "
        "&& rm blender-4.2.3-linux-x64.tar.xz && /opt/blender/blender --version | head -1"
    )
    .add_local_file(os.path.join(os.path.dirname(__file__), "cena_forno_cycles.py"),
                    "/root/cena_forno_cycles.py")
)


@app.function(image=imagem, gpu=GPU, timeout=TIMEOUT_S, cpu=4, memory=16384)
def renderizar():
    import glob, subprocess
    t0 = time.time()
    os.makedirs("/tmp/frames", exist_ok=True)
    env = dict(os.environ, RES_Y="1280", SAMPLES="32")
    cmd = ["/opt/blender/blender", "-b", "-noaudio", "--python",
           "/root/cena_forno_cycles.py", "-o", "/tmp/frames/f_",
           "-s", str(FRAME_INI), "-e", str(FRAME_FIM), "-a"]
    r = subprocess.run(cmd, env=env, capture_output=True, text=True)
    tail = (r.stdout + r.stderr)[-3000:]
    print(tail)
    if r.returncode != 0:
        raise RuntimeError(f"blender rc={r.returncode}: {tail[-800:]}")
    frames = sorted(glob.glob("/tmp/frames/f_*.png"))
    print(f"FRAMES {len(frames)} tempo={time.time()-t0:.0f}s")
    out = "/tmp/forno-teste-1s.mp4"
    subprocess.run(
        ["ffmpeg", "-y", "-framerate", str(FPS), "-start_number", str(FRAME_INI),
         "-i", "/tmp/frames/f_%04d.png",
         "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264",
         "-pix_fmt", "yuv420p", "-crf", "18", out],
        check=True, capture_output=True, text=True)
    return {"frames": len(frames), "segundos_gpu": round(time.time() - t0, 1),
            "mp4_bytes": open(out, "rb").read(),
            "frame_meio": open(frames[len(frames) // 2], "rb").read()}


@app.local_entrypoint()
def main():
    t0 = time.time()
    r = renderizar.remote()
    custo = (time.time() - t0) / 3600 * PRECO_HORA
    os.makedirs("video", exist_ok=True)
    open("video/forno-teste-1s.mp4", "wb").write(r["mp4_bytes"])
    open("video/forno-teste-frame.png", "wb").write(r["frame_meio"])
    print(f"TESTE_OK frames={r['frames']} segundos_gpu={r['segundos_gpu']} "
          f"custo_est_gpu=US${custo:.2f} mp4={len(r['mp4_bytes'])} bytes")
