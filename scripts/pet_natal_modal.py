"""
Foto Pet Natal - harness de teste no Modal (mesmo pipeline do endpoint).
Uso (GitHub Actions faz sozinho ao mudar producao/pet-natal/teste.json):
  modal run scripts/pet_natal_modal.py::baixar
  modal run scripts/pet_natal_modal.py::gerar --lote producao/pet-natal/teste.json
Lote: {"nome": "...", "quantidade": 2, "cenario": "classico",
       "especie": "cachorro", "foto_b64": "<jpeg base64>"}
Pipeline v4 pet travado: recorte original + fundo gerado + gorro inpaint.
Teto total US$ 5 no Dict pet-natal-gastos (compartilhado com o endpoint).
"""
import base64
import json
import time
from pathlib import Path

import modal

from pet_natal_web2 import LIMITE_USD, PRECO_HORA, TIMEOUT_GPU_S, PetNatal, app, gastos


def gasto_total() -> float:
    return float(gastos.get("total_usd", 0.0))


@app.local_entrypoint()
def baixar():
    print("Modelo FLUX ja esta no Volume pet-natal-modelos; "
          "rembg baixa na 1a geracao e fica no Volume.")


@app.local_entrypoint()
def gasto():
    print(f"Gasto acumulado pet-natal: US$ {gasto_total():.4f} "
          f"de US$ {LIMITE_USD:.2f}")


@app.local_entrypoint()
def gerar(lote: str):
    pedido = json.loads(Path(lote).read_text(encoding="utf-8"))
    quantidade = max(1, min(int(pedido.get("quantidade", 4)), 4))
    estimativa = TIMEOUT_GPU_S / 3600 * PRECO_HORA
    ja = gasto_total()
    print(f"Gasto acumulado: US$ {ja:.4f} | pior caso: US$ {estimativa:.2f} "
          f"| teto: US$ {LIMITE_USD:.2f}")
    if ja + estimativa > LIMITE_USD:
        raise SystemExit("Parado: passaria do teto do teste.")

    t = time.time()
    r = PetNatal().gerar.remote(
        pedido["foto_b64"], quantidade,
        pedido.get("cenario", "classico"), pedido.get("especie", "outro"), "")
    parede = time.time() - t
    cobrados = min(r["container_s"] + 30, TIMEOUT_GPU_S)
    usd = cobrados / 3600 * PRECO_HORA
    total = ja + usd
    gastos["total_usd"] = total

    pasta = Path(lote).parent / "saida"
    pasta.mkdir(parents=True, exist_ok=True)
    arquivos = []
    for i, b64 in enumerate(r["fotos_b64"], 1):
        nome = f"{pedido.get('nome', 'pet')}-{i}.jpg"
        (pasta / nome).write_bytes(base64.b64decode(b64))
        arquivos.append(nome)
    relatorio = {
        "pipeline": "v4-pet-travado",
        "fotos": arquivos,
        "qa": r.get("qa", {}),
        "container_s": round(r["container_s"], 1),
        "parede_s": round(parede, 1),
        "usd_estimado_execucao": round(usd, 4),
        "gasto_acumulado_usd": round(total, 4),
        "teto_usd": LIMITE_USD,
    }
    (pasta / "relatorio.json").write_text(
        json.dumps(relatorio, indent=2, ensure_ascii=False))
    print(json.dumps(relatorio, indent=2, ensure_ascii=False))
