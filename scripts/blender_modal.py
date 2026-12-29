"""Blender Cycles GPU no Modal - forno de tijolos. Teto rigido US$2.

GPU A10G ~US$1.10/h. Timeout duro da funcao 4800s = max ~US$1.47 de GPU.
Probe: renderiza 3 frames, projeta custo; se passar de US$1.55, reduz
resolucao/samples automaticamente. Frames em Volume (checkpoint/resume).
"""
import os, time
import modal

GPU = "A10G"
PRECO_HORA = 1.10
TETO_USD = 2.0
TIMEOUT_S = 4800  # 80min -> teto GPU ~US$1.47
FPS = 24
TOTAL_FRAMES = int(32.2 * FPS)  # 772

app = modal.App("blender-forno")
vol = modal.Volume.from_name("blender-forno-frames", create_if_missing=True)
VOL = "/frames"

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


def _render(env_extra, start, end, outdir):
    import subprocess
    env = dict(os.environ, **env_extra)
    cmd = ["/opt/blender/blender", "-b", "-noaudio", "--python",
           "/root/cena_forno_cycles.py", "-o", os.path.join(outdir, "f_"),
           "-s", str(start), "-e", str(end), "-a"]
    r = subprocess.run(cmd, env=env, capture_output=True, text=True)
    tail = (r.stdout + r.stderr)[-3000:]
    print(tail)
    if r.returncode != 0:
        raise RuntimeError(f"blender rc={r.returncode}: {tail[-800:]}")


@app.function(image=imagem, gpu=GPU, volumes={VOL: vol}, timeout=TIMEOUT_S,
              cpu=4, memory=16384)
def renderizar():
    import glob, json, subprocess
    t0 = time.time()
    os.makedirs(f"{VOL}/frames", exist_ok=True)

    def feitos():
        return sorted(glob.glob(f"{VOL}/frames/f_*.png"))

    # limpa frames de config anterior se marcador nao bate
    marker = f"{VOL}/config.json"
    cfg = None
    if os.path.exists(marker):
        cfg = json.load(open(marker))

    if cfg is None:
        # PROBE: 3 frames representativos em 720x1280, 64 samples
        os.makedirs(f"{VOL}/probe", exist_ok=True)
        tp = time.time()
        _render({"RES_Y": "1280", "SAMPLES": "64"}, 400, 402, f"{VOL}/probe")
        dt = time.time() - tp
        # desconta ~25s de build da cena
        por_frame = max(0.5, (dt - 25) / 3)
        proj = por_frame * TOTAL_FRAMES / 3600 * PRECO_HORA
        print(f"PROBE dt={dt:.0f}s por_frame={por_frame:.1f}s projecao=US${proj:.2f}")
        if proj <= 1.35:
            cfg = {"res": 1280, "samples": 64}
        elif proj <= 2.2:
            cfg = {"res": 960, "samples": 48}   # upscale p/ 720x1280 depois
        else:
            cfg = {"res": 960, "samples": 32}
        cfg["probe_por_frame_s"] = round(por_frame, 2)
        cfg["projecao_usd_720p"] = round(proj, 2)
        json.dump(cfg, open(marker, "w"))
        vol.commit()
    print("CONFIG", cfg)

    env = {"RES_Y": str(cfg["res"]), "SAMPLES": str(cfg["samples"])}
    # renderiza em blocos de 48 frames, checkpoint a cada bloco
    while len(feitos()) < TOTAL_FRAMES:
        if time.time() - t0 > TIMEOUT_S - 600:
            print("DEADLINE interno: parando p/ resume")
            break
        have = {int(os.path.basename(f)[2:6]) for f in feitos()}
        start = next(i for i in range(1, TOTAL_FRAMES + 1) if i not in have)
        end = min(TOTAL_FRAMES, start + 47)
        # nao pular frames ja feitos dentro do bloco: blender sobrescreve igual
        _render(env, start, end, f"{VOL}/frames")
        vol.commit()
        print(f"CHECKPOINT {len(feitos())}/{TOTAL_FRAMES} "
              f"elapsed={time.time()-t0:.0f}s custo_est=US${(time.time()-t0)/3600*PRECO_HORA:.2f}")

    n = len(feitos())
    resultado = {"frames": n, "total": TOTAL_FRAMES, "config": cfg,
                 "segundos_gpu": round(time.time() - t0, 1)}
    if n >= TOTAL_FRAMES:
        out = f"{VOL}/forno-cycles-silencioso.mp4"
        subprocess.run(
            ["ffmpeg", "-y", "-framerate", str(FPS), "-i", f"{VOL}/frames/f_%04d.png",
             "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264",
             "-pix_fmt", "yuv420p", "-crf", "18", out],
            check=True, capture_output=True, text=True)
        vol.commit()
        resultado["mp4_bytes"] = open(out, "rb").read()
    return resultado


@app.local_entrypoint()
def main():
    t0 = time.time()
    for tentativa in range(1, 4):
        r = renderizar.remote()
        custo = (time.time() - t0) / 3600 * PRECO_HORA
        print(f"TENTATIVA {tentativa}: frames {r['frames']}/{r['total']} "
              f"config={r['config']} custo_acum_est=US${custo:.2f}")
        if r["frames"] >= r["total"]:
            os.makedirs("video", exist_ok=True)
            open("video/forno-cycles-silencioso.mp4", "wb").write(r["mp4_bytes"])
            print("MP4_SALVO video/forno-cycles-silencioso.mp4",
                  len(r["mp4_bytes"]), "bytes")
            print(f"CUSTO_ESTIMADO_TOTAL US${custo:.2f} (teto {TETO_USD})")
            return
        if custo > 1.55:
            print("PARANDO: custo acumulado perto do teto, frames no Volume p/ resume")
            return
    print("PARANDO: 3 tentativas, frames parciais no Volume")
