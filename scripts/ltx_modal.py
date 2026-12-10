"""
LTX-2.3 (versão rápida/destilada, 8 passos) rodando numa GPU do Modal.

Uso (o GitHub Actions faz isso sozinho):
  modal run scripts/ltx_modal.py::baixar                 # 1ª vez: guarda o modelo no Volume
  modal run scripts/ltx_modal.py::gerar --lote producao/ltx/teste/cenas.json
  modal run scripts/ltx_modal.py::gasto                  # quanto já foi gasto no mês

Formato do lote (cenas.json):
{
  "cenas": [
    {"nome": "cena01", "prompt": "...", "imagem": "producao/.../ref.png", "segundos": 5, "seed": 42}
  ],
  "saida": "video/ltx/teste"
}
"imagem" e "seed" são opcionais. O vídeo sai em 9:16 (576x1024), 24 fps, com som; "formato": "16:9" sai deitado (1024x576).
"fala" (opcional): texto em português que a pessoa diz olhando para a câmera, com a boca sincronizada.
"voz" (opcional, só com "fala"): nome de uma voz de vozes/ (ex.: "alicia"); depois do LTX, o
GitHub troca a voz gerada por essa, mantendo o ritmo (a boca continua batendo). Veja trocar_voz.py.
"""

import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

import modal

# ---------------------------------------------------------------- configuração
MODELO = "diffusers/LTX-2.3-Distilled-Diffusers"
GPU = "H200"                   # 141 GB: o modelo inteiro cabe sem offload (mais rápido)
PRECO_GPU_HORA = 4.54          # US$/h da H200 no Modal (conferir no painel de uso)
LIMITE_MES_USD = float(os.environ.get("LTX_LIMITE_USD", "25"))  # margem abaixo dos US$ 30 grátis
LARGURA, ALTURA, FPS = 576, 1024, 24
MAX_SEGUNDOS = 10
VOLUME_PADRAO = 0.45   # ~7 dB mais baixo que o som original do LTX; "volume" na cena muda (0 = mudo)

app = modal.App("ltx-estudio")
modelos = modal.Volume.from_name("ltx-modelos", create_if_missing=True)
gastos = modal.Dict.from_name("ltx-gastos", create_if_missing=True)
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
        "av",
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


# ---------------------------------------------------------------- download (sem GPU)
@app.function(image=imagem, volumes={CACHE: modelos}, secrets=segredos,
              cpu=4, memory=8192, timeout=2 * 60 * 60)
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


# ---------------------------------------------------------------- geração (GPU)
@app.cls(image=imagem, gpu=GPU, volumes={CACHE: modelos}, secrets=segredos,
         memory=32768, timeout=40 * 60, scaledown_window=60)
class LTX:
    @modal.enter()
    def carregar(self):
        self.inicio = time.time()
        import torch
        from diffusers import LTX2ConditionPipeline
        t = time.time()
        self.pipe = LTX2ConditionPipeline.from_pretrained(MODELO, torch_dtype=torch.bfloat16).to("cuda")
        print(f"Modelo carregado em {time.time() - t:.0f}s")

    @modal.method()
    def gerar(self, cena: dict, imagem_bytes: bytes | None) -> dict:
        import io

        import torch
        from diffusers.pipelines.ltx2.pipeline_ltx2_condition import LTX2VideoCondition
        from diffusers.pipelines.ltx2.utils import DEFAULT_NEGATIVE_PROMPT, DISTILLED_SIGMA_VALUES
        from diffusers.utils.export_utils import encode_video
        from PIL import Image, ImageOps

        segundos = min(float(cena.get("segundos", 5)), MAX_SEGUNDOS)
        num_frames = int(round(segundos * FPS / 8)) * 8 + 1   # precisa ser 8k + 1
        # "formato": "16:9" -> vídeo deitado (1024x576); padrão 9:16 (576x1024)
        larg, alt = (1024, 576) if cena.get("formato") == "16:9" else (LARGURA, ALTURA)
        condicoes = None
        if imagem_bytes:
            ref = Image.open(io.BytesIO(imagem_bytes)).convert("RGB")
            ref = ImageOps.fit(ref, (larg, alt), Image.LANCZOS)  # recorta para o formato
            condicoes = [LTX2VideoCondition(frames=ref, index=0, strength=1.0)]

        prompt = cena["prompt"]
        if cena.get("fala"):
            prompt += (" She looks into the camera and speaks clearly in Brazilian Portuguese, "
                       f"natural lip movement, warm friendly tone, saying: \"{cena['fala']}\" "
                       "No background music.")
        t = time.time()
        video, audio = self.pipe(
            conditions=condicoes,
            prompt=prompt,
            negative_prompt=cena.get("negativo", DEFAULT_NEGATIVE_PROMPT),
            width=larg, height=alt,
            num_frames=num_frames, frame_rate=float(FPS),
            num_inference_steps=8, sigmas=DISTILLED_SIGMA_VALUES, guidance_scale=1.0,
            generator=torch.Generator("cuda").manual_seed(int(cena.get("seed", 42))),
            output_type="np", return_dict=False,
        )
        gpu_s = time.time() - t
        frames = torch.from_numpy((video[0] * 255).round().astype("uint8"))
        saida = "/tmp/cena.mp4"
        encode_video(frames, fps=FPS, output_path=saida,
                     audio=audio[0].float().cpu(),
                     audio_sample_rate=self.pipe.vocoder.config.output_sampling_rate)
        # som do LTX mais baixo e sem agudos (mar/água não pode incomodar no ouvido)
        import subprocess
        # com fala: volume cheio e sem cortar agudos (a voz precisa ficar nítida)
        vol = float(cena.get("volume", 1.0 if cena.get("fala") else VOLUME_PADRAO))
        filtro = f"volume={vol}" if cena.get("fala") else f"volume={vol},lowpass=f=7000"
        final = "/tmp/cena_final.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", saida, "-c:v", "copy",
                        "-af", filtro, "-c:a", "aac", "-b:a", "160k", final],
                       check=True)
        saida = final
        print(f"{cena['nome']}: {num_frames} quadros em {gpu_s:.0f}s (volume {vol})")
        return {"mp4": Path(saida).read_bytes(), "segundos_gpu": gpu_s,
                "container_s": time.time() - self.inicio}


# ---------------------------------------------------------------- comandos
@app.local_entrypoint()
def baixar():
    baixar_modelo.remote()


@app.local_entrypoint()
def gasto():
    g = gasto_do_mes()
    print(f"Gasto estimado em {mes_atual()}: US$ {g:.2f} de US$ {LIMITE_MES_USD:.2f}")


@app.local_entrypoint()
def gerar(lote: str):
    pedido = json.loads(Path(lote).read_text(encoding="utf-8"))
    cenas = pedido["cenas"]
    pasta = Path(pedido.get("saida", Path(lote).parent / "video"))
    pasta.mkdir(parents=True, exist_ok=True)

    ja_gasto = gasto_do_mes()
    estimativa = (3 + 1.0 * len(cenas)) * 60 / 3600 * PRECO_GPU_HORA  # ~3 min de carga + ~1 min/cena
    print(f"Gasto no mês: US$ {ja_gasto:.2f} | estimativa deste lote: US$ {estimativa:.2f} | limite: US$ {LIMITE_MES_USD:.2f}")
    if ja_gasto + estimativa > LIMITE_MES_USD:
        raise SystemExit("Parado: este lote passaria do limite do mês.")

    ltx = LTX()
    relatorio, ultimo_container = [], 0.0
    for cena in cenas:
        if (pasta / f"{cena['nome']}.mp4").exists():
            print(f"{cena['nome']}: já existe, pulando")
            continue
        img = Path(cena["imagem"]).read_bytes() if cena.get("imagem") else None
        r = ltx.gerar.remote(cena, img)
        (pasta / f"{cena['nome']}.mp4").write_bytes(r["mp4"])
        # cobra só o tempo novo de container desde a última cena (inclui a carga na 1ª)
        novo = max(r["container_s"] - ultimo_container, r["segundos_gpu"])
        ultimo_container = r["container_s"]
        usd = novo / 3600 * PRECO_GPU_HORA
        somar_gasto(usd)
        relatorio.append({"nome": cena["nome"], "segundos_gpu": round(r["segundos_gpu"], 1),
                          "segundos_cobrados": round(novo, 1), "usd": round(usd, 4)})
        print(f"{cena['nome']}: pronta (US$ {usd:.3f})")
    if relatorio:
        somar_gasto(60 / 3600 * PRECO_GPU_HORA)  # o minuto em que a GPU fica ligada antes de desligar

    (pasta / "relatorio.json").write_text(json.dumps(
        {"cenas": relatorio, "gasto_mes_usd": round(gasto_do_mes(), 2)}, indent=2, ensure_ascii=False))
    print(f"Total do mês: US$ {gasto_do_mes():.2f}")
