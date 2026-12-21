"""
Foto Pet Natal no Modal: FLUX.2-klein-4B (Apache 2.0, uso comercial ok),
edicao por referencia (foto do pet -> Papai Noel), GPU L4.
Uso (o GitHub Actions faz isso sozinho):
  modal run scripts/pet_natal_modal.py::baixar   # 1a vez: modelo no Volume
  modal run scripts/pet_natal_modal.py::gerar --lote producao/pet-natal/teste.json
Lote: {"nome": "...", "quantidade": 4, "foto_b64": "<jpeg base64>"}
Trava de custo: PET_LIMITE_USD (padrao 5) e o teto TOTAL deste teste,
guardado num Dict do Modal; se a estimativa passar do teto, nao roda.
Timeout duro de 15 min na GPU = pior caso ~US$ 0,22 por execucao.
"""
import base64
import io
import json
import os
import time
from pathlib import Path

import modal

MODELO = "black-forest-labs/FLUX.2-klein-4B"
GPU = "L4"
# L4 US$ 0,74/h + CPU/memoria; arredondado pra cima
PRECO_HORA = 0.90
LIMITE_USD = float(os.environ.get("PET_LIMITE_USD", "5"))
TIMEOUT_GPU_S = 15 * 60

PROMPT = (
    "Transform this exact pet into a warm vintage-style Christmas portrait: "
    "keep the same pet, same face, same fur color and markings, same pose "
    "and body proportions. Dress the pet in a red Santa hat with white fur "
    "trim and a red Santa cape with white fur trim tied with a small bow. "
    "The pet lies on a soft fluffy cream-white blanket, cozy living room, "
    "blurred Christmas tree with warm golden lights and wrapped gifts in "
    "the background, soft warm cinematic light, photorealistic, sharp focus "
    "on the pet's face, no text, no watermark, no extra animals, no people."
)

app = modal.App("pet-natal")
modelos = modal.Volume.from_name("pet-natal-modelos", create_if_missing=True)
gastos = modal.Dict.from_name("pet-natal-gastos", create_if_missing=True)
CACHE = "/modelos"

imagem = (
    modal.Image.debian_slim(python_version="3.12")
    .uv_pip_install(
        "torch==2.7.0",
        "diffusers>=0.36",
        "transformers>=4.52",
        "accelerate",
        "sentencepiece",
        "protobuf",
        "pillow",
        "huggingface-hub[hf_xet]",
    )
    .env({"HF_HOME": CACHE, "HF_XET_HIGH_PERFORMANCE": "1"})
)
segredos = [modal.Secret.from_dict({"HF_TOKEN": os.environ.get("HF_TOKEN", "")})]


def gasto_total() -> float:
    return float(gastos.get("total_usd", 0.0))


def somar_gasto(usd: float) -> float:
    novo = gasto_total() + usd
    gastos["total_usd"] = novo
    return novo


@app.function(image=imagem, volumes={CACHE: modelos}, secrets=segredos,
              cpu=2, memory=8192, timeout=30 * 60)
def baixar_modelo():
    from huggingface_hub import snapshot_download

    marca = Path(CACHE) / "pronto.txt"
    if marca.exists():
        print("Modelo ja esta no Volume.")
        return
    print("Baixando FLUX.2-klein-4B (retomavel)...", flush=True)
    snapshot_download(MODELO, token=os.environ.get("HF_TOKEN") or None)
    marca.write_text(MODELO)
    modelos.commit()
    print("Modelo baixado e guardado no Volume.")


@app.cls(image=imagem, gpu=GPU, volumes={CACHE: modelos}, secrets=segredos,
         memory=32768, timeout=TIMEOUT_GPU_S, scaledown_window=30,
         max_containers=1)
class PetNatal:
    @modal.enter()
    def carregar(self):
        self.inicio = time.time()
        import torch
        from diffusers import Flux2KleinPipeline

        t = time.time()
        self.pipe = Flux2KleinPipeline.from_pretrained(
            MODELO, torch_dtype=torch.bfloat16
        ).to("cuda")
        print(f"Modelo carregado em {time.time() - t:.0f}s")

    @modal.method()
    def gerar(self, foto_b64: str, quantidade: int) -> dict:
        import torch
        from PIL import Image

        ref = Image.open(io.BytesIO(base64.b64decode(foto_b64))).convert("RGB")
        # retrato 3:4, multiplo de 16
        largura, altura = 768, 1024
        ref = ref.resize((largura, altura))
        saidas, tempos = [], []
        for i in range(quantidade):
            t = time.time()
            img = self.pipe(
                prompt=PROMPT,
                image=ref,
                width=largura,
                height=altura,
                guidance_scale=1.0,
                num_inference_steps=4,
                generator=torch.Generator(device="cuda").manual_seed(1000 + i),
            ).images[0]
            buf = io.BytesIO()
            img.save(buf, "JPEG", quality=92)
            saidas.append(base64.b64encode(buf.getvalue()).decode())
            tempos.append(round(time.time() - t, 1))
            print(f"foto {i + 1}/{quantidade} em {tempos[-1]}s", flush=True)
        return {
            "fotos_b64": saidas,
            "tempos_s": tempos,
            "container_s": time.time() - self.inicio,
        }


@app.local_entrypoint()
def baixar():
    baixar_modelo.remote()


@app.local_entrypoint()
def gasto():
    print(f"Gasto acumulado pet-natal: US$ {gasto_total():.4f} de US$ {LIMITE_USD:.2f}")


@app.local_entrypoint()
def gerar(lote: str):
    pedido = json.loads(Path(lote).read_text(encoding="utf-8"))
    quantidade = max(1, min(int(pedido.get("quantidade", 4)), 4))
    # pior caso: container inteiro ate o timeout duro
    estimativa = TIMEOUT_GPU_S / 3600 * PRECO_HORA
    ja = gasto_total()
    print(f"Gasto acumulado: US$ {ja:.4f} | pior caso desta execucao: "
          f"US$ {estimativa:.2f} | teto: US$ {LIMITE_USD:.2f}")
    if ja + estimativa > LIMITE_USD:
        raise SystemExit("Parado: passaria do teto do teste.")

    t = time.time()
    r = PetNatal().gerar.remote(pedido["foto_b64"], quantidade)
    parede = time.time() - t
    cobrados = min(r["container_s"] + 30, TIMEOUT_GPU_S)  # + scaledown
    usd = cobrados / 3600 * PRECO_HORA
    total = somar_gasto(usd)

    pasta = Path(lote).parent / "saida"
    pasta.mkdir(parents=True, exist_ok=True)
    arquivos = []
    for i, b64 in enumerate(r["fotos_b64"], 1):
        nome = f"{pedido.get('nome', 'pet')}-{i}.jpg"
        (pasta / nome).write_bytes(base64.b64decode(b64))
        arquivos.append(nome)
    relatorio = {
        "modelo": MODELO,
        "licenca": "Apache-2.0",
        "gpu": GPU,
        "fotos": arquivos,
        "tempos_por_foto_s": r["tempos_s"],
        "container_s": round(r["container_s"], 1),
        "parede_s": round(parede, 1),
        "usd_estimado_execucao": round(usd, 4),
        "usd_por_foto": round(usd / len(arquivos), 4),
        "gasto_acumulado_usd": round(total, 4),
        "teto_usd": LIMITE_USD,
    }
    (pasta / "relatorio.json").write_text(
        json.dumps(relatorio, indent=2, ensure_ascii=False))
    print(json.dumps(relatorio, indent=2, ensure_ascii=False))
