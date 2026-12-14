"""
MiniMax H3 (pesos abertos, audio+video nativos) numa GPU do Modal, via Diffusers modular.
Uso (o GitHub Actions faz isso sozinho):
  modal run scripts/minimax_modal.py::baixar   # 1a vez: guarda o modelo no Volume (~135 GB)
  modal run scripts/minimax_modal.py::gerar --lote producao/minimax/teste/cenas.json
Formato do lote igual ao do LTX: {"saida": "video/minimax/teste", "cenas": [{"nome","prompt","segundos","seed"}]}
Saida 9:16 768x1344 (768p), 24 fps, 5-15s por cena, com som. Sem negative_prompt (guidance destilada).
Licenca: MiniMax H3 Community License (uso comercial no Brasil; exibir "MiniMax H3" se virar produto).
"""
import json, os, time
from datetime import datetime, timezone
from pathlib import Path
import modal

MODELO = "MiniMaxAI/MiniMax-H3"
GPU = "H200"                    # 141 GB
PRECO_GPU_HORA = 4.54
LIMITE_MES_USD = float(os.environ.get("MINIMAX_LIMITE_USD", "25"))
LARGURA, ALTURA, FPS = 576, 1024, 24
PASSOS = 25

app = modal.App("minimax-estudio")
modelos = modal.Volume.from_name("minimax-modelos", create_if_missing=True)
gastos = modal.Dict.from_name("ltx-gastos", create_if_missing=True)  # mesmo cofre do LTX
CACHE = "/modelos"

imagem = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install("ffmpeg")
    .uv_pip_install("torch==2.7.0", "torchvision==0.22.0", "diffusers==0.43.0", "transformers>=4.52",
                    "accelerate", "sentencepiece", "av", "pillow", "huggingface-hub[hf_xet]")
    .env({"HF_HOME": CACHE, "HF_XET_HIGH_PERFORMANCE": "1",
          "PYTORCH_CUDA_ALLOC_CONF": "expandable_segments:True"})
)
segredos = [modal.Secret.from_dict({"HF_TOKEN": os.environ.get("HF_TOKEN", "")})]

def mes_atual(): return datetime.now(timezone.utc).strftime("%Y-%m")
def gasto_do_mes(): return float(gastos.get(mes_atual(), 0.0))
def somar_gasto(usd): gastos[mes_atual()] = gasto_do_mes() + usd

@app.function(image=imagem, volumes={CACHE: modelos}, secrets=segredos,
              cpu=4, memory=16384, timeout=3 * 60 * 60)
def baixar_modelo():
    from huggingface_hub import snapshot_download
    marca = Path(CACHE) / "pronto.txt"
    if marca.exists():
        print("Modelo ja esta no Volume."); return
    # so o layout Diffusers da raiz (t2va/fl2va); fora FL2VA/, Ref2VA/, transformer_ref/, assets/
    snapshot_download(MODELO, token=os.environ.get("HF_TOKEN") or None,
                      ignore_patterns=["FL2VA/*", "Ref2VA/*", "transformer_ref/*", "assets/*"])
    marca.write_text(MODELO); modelos.commit()
    print("Modelo baixado e guardado no Volume.")

@app.cls(image=imagem, gpu=GPU, volumes={CACHE: modelos}, secrets=segredos,
         memory=131072, timeout=60 * 60, scaledown_window=60)
class MiniMax:
    @modal.enter()
    def carregar(self):
        self.inicio = time.time()
        import torch
        from diffusers import ComponentsManager, ModularPipeline
        t = time.time()
        manager = ComponentsManager()
        self.pipe = ModularPipeline.from_pretrained(MODELO, workflow="t2va",
                                                    components_manager=manager)
        self.pipe.load_components(dtype=torch.bfloat16)
        if getattr(self.pipe, "processor", None) is None:
            from transformers import AutoProcessor
            self.pipe.update_components(processor=AutoProcessor.from_pretrained(MODELO, subfolder="processor"))
            print("Processor carregado manualmente.")
        try:
            self.pipe.to("cuda")  # H200 141GB: tudo residente, sem offload
            print("Tudo na GPU, sem offload.")
        except Exception as e:
            print(f"Sem offload falhou ({e}); ligando offload.")
            manager.enable_auto_cpu_offload(device="cuda", memory_reserve_margin="12GB")
        print(f"Modelo carregado em {time.time() - t:.0f}s")

    @modal.method()
    def gerar(self, cena: dict) -> dict:
        import torch
        from diffusers.utils.export_utils import encode_video
        segundos = max(5.0, min(float(cena.get("segundos", 10)), 15.0))
        num_frames = int(round((segundos * FPS - 5) / 17)) * 17 + 5   # 17n+5
        t = time.time()
        r = self.pipe(prompt=cena["prompt"], height=ALTURA, width=LARGURA,
                      num_frames=num_frames, num_inference_steps=PASSOS,
                      generator=torch.Generator(device="cpu").manual_seed(int(cena.get("seed", 42))),
                      output=["videos", "audio", "sampling_rate"])
        gpu_s = time.time() - t
        saida = "/tmp/cena.mp4"
        encode_video(r["videos"][0], fps=FPS, output_path=saida,
                     audio=r["audio"][0], audio_sample_rate=r["sampling_rate"])
        print(f"{cena['nome']}: {num_frames} quadros em {gpu_s:.0f}s")
        return {"mp4": Path(saida).read_bytes(), "segundos_gpu": gpu_s,
                "container_s": time.time() - self.inicio}

@app.local_entrypoint()
def baixar(): baixar_modelo.remote()

@app.local_entrypoint()
def gasto(): print(f"Gasto estimado em {mes_atual()}: US$ {gasto_do_mes():.2f} de US$ {LIMITE_MES_USD:.2f}")

@app.local_entrypoint()
def gerar(lote: str):
    pedido = json.loads(Path(lote).read_text(encoding="utf-8"))
    cenas = pedido["cenas"]
    pasta = Path(pedido.get("saida", Path(lote).parent / "video"))
    pasta.mkdir(parents=True, exist_ok=True)
    ja = gasto_do_mes()
    estimativa = (10 + 6.0 * len(cenas)) * 60 / 3600 * PRECO_GPU_HORA
    print(f"Gasto no mes: US$ {ja:.2f} | estimativa: US$ {estimativa:.2f} | limite: US$ {LIMITE_MES_USD:.2f}")
    if ja + estimativa > LIMITE_MES_USD:
        raise SystemExit("Parado: este lote passaria do limite do mes.")
    mm = MiniMax(); relatorio, ultimo = [], 0.0
    for cena in cenas:
        if (pasta / f"{cena['nome']}.mp4").exists():
            print(f"{cena['nome']}: ja existe, pulando"); continue
        r = mm.gerar.remote(cena)
        (pasta / f"{cena['nome']}.mp4").write_bytes(r["mp4"])
        novo = max(r["container_s"] - ultimo, r["segundos_gpu"]); ultimo = r["container_s"]
        usd = novo / 3600 * PRECO_GPU_HORA; somar_gasto(usd)
        relatorio.append({"nome": cena["nome"], "segundos_gpu": round(r["segundos_gpu"], 1),
                          "segundos_cobrados": round(novo, 1), "usd": round(usd, 4)})
        print(f"{cena['nome']}: pronta (US$ {usd:.3f})")
    if relatorio: somar_gasto(60 / 3600 * PRECO_GPU_HORA)
    (pasta / "relatorio.json").write_text(json.dumps(
        {"motor": "MiniMax H3", "cenas": relatorio, "gasto_mes_usd": round(gasto_do_mes(), 2)},
        indent=2, ensure_ascii=False))
    print(f"Total do mes: US$ {gasto_do_mes():.2f}")
