"""
Wan 2.2 (imagem -> vídeo, 14B) rodando numa GPU do Modal.
Bom para movimento de pessoas (cabelo, mãos, corpo), sem fala. Vídeo mudo: o som entra na edição.

Uso (o GitHub Actions faz isso sozinho):
  modal run scripts/wan_modal.py::baixar                 # 1ª vez: guarda o modelo no Volume
  modal run scripts/wan_modal.py::gerar --lote producao/wan/alicia/cenas.json

Formato do lote (o mesmo do LTX; aqui "imagem" é obrigatória):
{
  "cenas": [
    {"nome": "cena01", "prompt": "...", "imagem": "producao/.../ref.jpg",
     "segundos": 5, "seed": 42, "passos": 30, "qualidade": "480p"}
  ],
  "saida": "video/wan/alicia"
}
"qualidade": "480p" (padrão, 480x832, mais barato) ou "720p" (720x1280, ~2,5x mais caro).
O gasto é somado ao do LTX: os dois motores respeitam o mesmo limite do mês.
"""

import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

import modal

MODELO = "Wan-AI/Wan2.2-I2V-A14B-Diffusers"
GPU = "H200"
PRECO_GPU_HORA = 4.54
LIMITE_MES_USD = float(os.environ.get("LTX_LIMITE_USD", "25"))  # mesmo limite do LTX
FPS = 16                     # Wan 2.2 14B trabalha a 16 fps
MAX_SEGUNDOS = 5             # 81 quadros: o tamanho em que o modelo foi treinado
TAMANHOS = {"480p": (480, 832), "720p": (720, 1280)}
NEGATIVO = ("blurry, low quality, distorted face, deformed hands, extra fingers, extra limbs, "
            "body parts passing through objects, hair passing through body, flickering, watermark, text, "
            "static image, jpeg artifacts")

app = modal.App("wan-estudio")
modelos = modal.Volume.from_name("wan-modelos", create_if_missing=True)
gastos = modal.Dict.from_name("ltx-gastos", create_if_missing=True)  # compartilhado com o LTX
CACHE = "/modelos"

imagem = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install("ffmpeg")
    .uv_pip_install(
        "torch==2.7.0",
        "diffusers==0.43.0",
        "transformers>=4.52",
        "accelerate",
        "sentencepiece",
        "ftfy",
        "imageio[ffmpeg]",
        "pillow",
        "huggingface-hub[hf_xet]",
    )
    .env({"HF_HOME": CACHE, "HF_XET_HIGH_PERFORMANCE": "1",
          "PYTORCH_CUDA_ALLOC_CONF": "expandable_segments:True"})
)
segredos = [modal.Secret.from_dict({"HF_TOKEN": os.environ.get("HF_TOKEN", "")})]


def mes_atual():
    return datetime.now(timezone.utc).strftime("%Y-%m")


def gasto_do_mes():
    return float(gastos.get(mes_atual(), 0.0))


def somar_gasto(usd):
    chave = mes_atual()
    gastos[chave] = float(gastos.get(chave, 0.0)) + usd


@app.function(image=imagem, volumes={CACHE: modelos}, secrets=segredos,
              cpu=4, memory=8192, timeout=3 * 60 * 60)
def baixar_modelo():
    from huggingface_hub import snapshot_download
    marca = Path(CACHE) / "pronto.txt"
    if marca.exists():
        print("Modelo já está no Volume.")
        return
    snapshot_download(MODELO, token=os.environ.get("HF_TOKEN") or None)
    marca.write_text(MODELO)
    modelos.commit()
    print("Modelo baixado e guardado no Volume.")


@app.cls(image=imagem, gpu=GPU, volumes={CACHE: modelos}, secrets=segredos,
         memory=65536, timeout=60 * 60, scaledown_window=60)
class Wan:
    @modal.enter()
    def carregar(self):
        self.inicio = time.time()
        import torch
        from diffusers import WanImageToVideoPipeline
        t = time.time()
        self.pipe = WanImageToVideoPipeline.from_pretrained(MODELO, torch_dtype=torch.bfloat16).to("cuda")
        print(f"Modelo carregado em {time.time() - t:.0f}s")

    @modal.method()
    def gerar(self, cena: dict, imagem_bytes: bytes) -> dict:
        import io

        import torch
        from diffusers.utils import export_to_video
        from PIL import Image, ImageOps

        largura, altura = TAMANHOS.get(cena.get("qualidade", "480p"), TAMANHOS["480p"])
        segundos = min(float(cena.get("segundos", 5)), MAX_SEGUNDOS)
        num_frames = int(round(segundos * FPS / 4)) * 4 + 1   # precisa ser 4k + 1
        ref = Image.open(io.BytesIO(imagem_bytes)).convert("RGB")
        ref = ImageOps.fit(ref, (largura, altura), Image.LANCZOS)  # recorta para 9:16

        t = time.time()
        frames = self.pipe(
            image=ref,
            prompt=cena["prompt"],
            negative_prompt=cena.get("negativo", NEGATIVO),
            width=largura, height=altura,
            num_frames=num_frames,
            num_inference_steps=int(cena.get("passos", 30)),
            guidance_scale=3.5, guidance_scale_2=3.5,
            generator=torch.Generator("cuda").manual_seed(int(cena.get("seed", 42))),
        ).frames[0]
        gpu_s = time.time() - t
        saida = "/tmp/cena.mp4"
        export_to_video(frames, saida, fps=FPS)
        # 16 fps -> 24 fps com interpolação suave, para combinar com o resto do vídeo
        import subprocess
        final = "/tmp/cena_24.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", saida,
                        "-vf", "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1",
                        "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", final], check=True)
        print(f"{cena['nome']}: {num_frames} quadros {largura}x{altura} em {gpu_s:.0f}s")
        return {"mp4": Path(final).read_bytes(), "segundos_gpu": gpu_s,
                "container_s": time.time() - self.inicio}


@app.local_entrypoint()
def baixar():
    baixar_modelo.remote()


@app.local_entrypoint()
def gerar(lote: str):
    pedido = json.loads(Path(lote).read_text(encoding="utf-8"))
    cenas = pedido["cenas"]
    pasta = Path(pedido.get("saida", Path(lote).parent / "video"))
    pasta.mkdir(parents=True, exist_ok=True)
    for cena in cenas:
        if not cena.get("imagem"):
            raise SystemExit(f"{cena['nome']}: o Wan precisa de uma imagem inicial.")

    def minutos(c):
        return 2.5 if c.get("qualidade", "480p") == "480p" else 6.5
    ja_gasto = gasto_do_mes()
    estimativa = (4 + sum(minutos(c) for c in cenas)) * 60 / 3600 * PRECO_GPU_HORA
    print(f"Gasto no mês: US$ {ja_gasto:.2f} | estimativa deste lote: US$ {estimativa:.2f} | limite: US$ {LIMITE_MES_USD:.2f}")
    if ja_gasto + estimativa > LIMITE_MES_USD:
        raise SystemExit("Parado: este lote passaria do limite do mês.")

    wan = Wan()
    relatorio, ultimo_container = [], 0.0
    for cena in cenas:
        if (pasta / f"{cena['nome']}.mp4").exists():
            print(f"{cena['nome']}: já existe, pulando")
            continue
        r = wan.gerar.remote(cena, Path(cena["imagem"]).read_bytes())
        (pasta / f"{cena['nome']}.mp4").write_bytes(r["mp4"])
        novo = max(r["container_s"] - ultimo_container, r["segundos_gpu"])
        ultimo_container = r["container_s"]
        usd = novo / 3600 * PRECO_GPU_HORA
        somar_gasto(usd)
        relatorio.append({"nome": cena["nome"], "segundos_gpu": round(r["segundos_gpu"], 1),
                          "segundos_cobrados": round(novo, 1), "usd": round(usd, 4)})
        print(f"{cena['nome']}: pronta (US$ {usd:.3f})")
    if relatorio:
        somar_gasto(60 / 3600 * PRECO_GPU_HORA)
    (pasta / "relatorio.json").write_text(json.dumps(
        {"motor": "wan2.2", "cenas": relatorio, "gasto_mes_usd": round(gasto_do_mes(), 2)},
        indent=2, ensure_ascii=False))
    print(f"Total do mês: US$ {gasto_do_mes():.2f}")
