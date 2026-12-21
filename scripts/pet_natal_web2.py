"""
Foto Pet Natal - endpoint web no Modal.
Fluxo: POST /pedido (foto privada no Dict do Modal, nunca repo publico)
  -> Pix Mercado Pago R$ 4,99 (se MP_ACCESS_TOKEN existir) ou manual/WhatsApp
  -> geracao SO depois de pagamento confirmado:
     webhook MP (consulta a API do MP, nao confia no corpo) OU
     POST /confirmar-manual com codigo do dono (PET_ADMIN_CODE)
  -> GET /pedido/{id} devolve status e, pronto, as fotos.
Teto total de teste US$ 5 no Dict pet-natal-gastos (compartilhado).
PET_MODO_TESTE=1 libera 1 confirmacao de teste (uma unica vez) p/ E2E.
"""
import base64
import io
import os
import time
import uuid

import modal

MODELO = "black-forest-labs/FLUX.2-klein-4B"
PRECO_BRL = 4.99
LIMITE_USD = float(os.environ.get("PET_LIMITE_USD", "5"))
PRECO_HORA = 0.90
TIMEOUT_GPU_S = 15 * 60
WHATSAPP = "5551998400796"

BASE = (
    "Transform this exact pet into a warm vintage-style Christmas portrait: "
    "keep the same pet, same face, same fur color and markings and body "
    "proportions, but change the pose and camera angle as described. "
    "Only one pet alone in the scene, no extra animals, no people. "
    "The Santa hat sits naturally on top of the head BETWEEN and BEHIND the "
    "ears: both ears stay fully visible outside the hat, in front of the "
    "hat brim, never poking or piercing through the hat fabric; floppy ears "
    "hang down outside the hat. Photorealistic, sharp focus on the pet's "
    "face, no text, no watermark. "
)
# 4 fotos = 4 poses/angulos bem diferentes, mesmo pet e mesmo cenario
VARIACOES = [
    "Pose 1: close-up portrait, pet lying down with chin resting on its front "
    "paws, looking straight into the camera, face filling most of the frame.",
    "Pose 2: full-body shot from a slight distance, pet sitting upright and "
    "alert facing the camera, whole body and costume visible, more of the "
    "Christmas background in frame.",
    "Pose 3: three-quarter side view, pet in profile looking toward the "
    "Christmas lights and gifts beside it, head turned away from the camera.",
    "Pose 4: playful candid moment, pet with head tilted curiously and one "
    "front paw raised, looking up at falling snow or twinkling lights above, "
    "low camera angle looking slightly up at the pet.",
]
CENARIOS = {
    "classico": BASE + (
        "Dress the pet in a red Santa hat with white fur trim and a red Santa "
        "cape with white fur trim tied with a small bow. The pet lies on a soft "
        "fluffy cream-white blanket, cozy living room, blurred Christmas tree "
        "with warm golden lights and wrapped gifts in the background, soft warm "
        "cinematic light."),
    "neve": BASE + (
        "Dress the pet in a red Santa hat with white fur trim and a cozy red "
        "knitted scarf. The pet sits in soft fresh snow outdoors at dusk, gentle "
        "snowfall, snow-covered pine trees with warm golden Christmas lights and "
        "a wooden cabin with glowing windows in the blurred background, soft "
        "blue-and-gold cinematic light."),
    "lareira": BASE + (
        "Dress the pet in a red Santa hat with white fur trim and a red Santa "
        "cape with white fur trim. The pet lies on a fluffy cream rug in front "
        "of a lit stone fireplace with hanging Christmas stockings, garland with "
        "warm lights and wrapped gifts beside it, cozy cabin interior, soft warm "
        "firelight."),
}
PROMPT = CENARIOS["classico"]

app = modal.App("pet-natal-web")
modelos = modal.Volume.from_name("pet-natal-modelos", create_if_missing=True)
gastos = modal.Dict.from_name("pet-natal-gastos", create_if_missing=True)
pedidos = modal.Dict.from_name("pet-natal-pedidos", create_if_missing=True)
CACHE = "/modelos"

segredos = [modal.Secret.from_dict({
    "HF_TOKEN": os.environ.get("HF_TOKEN", ""),
    "MP_ACCESS_TOKEN": os.environ.get("MP_ACCESS_TOKEN", ""),
    "PET_ADMIN_CODE": os.environ.get("PET_ADMIN_CODE", ""),
    "PET_MODO_TESTE": os.environ.get("PET_MODO_TESTE", "0"),
    "PET_LIMITE_USD": os.environ.get("PET_LIMITE_USD", "5"),
})]

imagem_gpu = (
    modal.Image.debian_slim(python_version="3.12")
    .uv_pip_install("torch==2.7.0", "diffusers>=0.36", "transformers>=4.52",
                    "accelerate", "sentencepiece", "protobuf", "pillow",
                    "huggingface-hub[hf_xet]")
    .env({"HF_HOME": CACHE, "HF_XET_HIGH_PERFORMANCE": "1"})
)
imagem_web = modal.Image.debian_slim(python_version="3.12").uv_pip_install(
    "fastapi", "httpx", "pillow")


@app.cls(image=imagem_gpu, gpu="L4", volumes={CACHE: modelos},
         secrets=segredos, memory=32768, timeout=TIMEOUT_GPU_S,
         scaledown_window=30, max_containers=1)
class PetNatal:
    @modal.enter()
    def carregar(self):
        self.inicio = time.time()
        import torch
        from diffusers import Flux2KleinPipeline
        self.pipe = Flux2KleinPipeline.from_pretrained(
            MODELO, torch_dtype=torch.bfloat16).to("cuda")

    @modal.method()
    def gerar(self, foto_b64: str, quantidade: int, cenario: str = "classico") -> dict:
        import torch
        from PIL import Image
        ref = Image.open(io.BytesIO(base64.b64decode(foto_b64))).convert("RGB")
        ref = ref.resize((768, 1024))
        saidas = []
        for i in range(quantidade):
            prompt = CENARIOS.get(cenario, PROMPT) + " " + VARIACOES[i % len(VARIACOES)]
            img = self.pipe(prompt=prompt, image=ref, width=768, height=1024,
                            guidance_scale=1.0, num_inference_steps=4,
                            generator=torch.Generator(device="cuda").manual_seed(2000 + i * 137)).images[0]
            buf = io.BytesIO()
            img.save(buf, "JPEG", quality=92)
            saidas.append(base64.b64encode(buf.getvalue()).decode())
        return {"fotos_b64": saidas, "container_s": time.time() - self.inicio}


@app.function(image=imagem_web, secrets=segredos, timeout=20 * 60)
def gerar_pedido(pedido_id: str):
    """So roda com status=pago. Apaga a foto de entrada ao terminar."""
    p = pedidos.get(pedido_id)
    if not p or p["status"] != "pago":
        return
    estimativa = TIMEOUT_GPU_S / 3600 * PRECO_HORA
    if float(gastos.get("total_usd", 0.0)) + estimativa > LIMITE_USD:
        p["status"] = "erro_teto"
        pedidos[pedido_id] = p
        return
    p["status"] = "gerando"
    pedidos[pedido_id] = p
    try:
        r = PetNatal().gerar.remote(p["foto_b64"], p["quantidade"], p.get("cenario", "classico"))
        cobrados = min(r["container_s"] + 30, TIMEOUT_GPU_S)
        usd = cobrados / 3600 * PRECO_HORA
        gastos["total_usd"] = float(gastos.get("total_usd", 0.0)) + usd
        p["fotos_b64"] = r["fotos_b64"]
        p["usd_estimado"] = round(usd, 4)
        p["status"] = "pronto"
    except Exception as e:  # noqa: BLE001
        p["status"] = "erro"
        p["erro"] = str(e)[:200]
    p.pop("foto_b64", None)  # foto do cliente nao fica guardada
    pedidos[pedido_id] = p


def confirmar_pagamento(pedido_id: str, via: str) -> bool:
    p = pedidos.get(pedido_id)
    if not p or p["status"] != "aguardando_pagamento":
        return False
    p["status"] = "pago"
    p["pago_via"] = via
    pedidos[pedido_id] = p
    gerar_pedido.spawn(pedido_id)
    return True


@app.function(image=imagem_web, secrets=segredos, timeout=120)
@modal.asgi_app()
def web():
    import httpx
    from fastapi import FastAPI, Header, Request
    from fastapi.middleware.cors import CORSMiddleware
    from fastapi.responses import JSONResponse

    api = FastAPI()
    api.add_middleware(CORSMiddleware, allow_origins=["*"],
                       allow_methods=["*"], allow_headers=["*"])

    @api.get("/")
    def saude():
        return {"ok": True, "servico": "foto-pet-natal",
                "preco_brl": PRECO_BRL,
                "pix_automatico": bool(os.environ.get("MP_ACCESS_TOKEN")), "cenarios": list(CENARIOS),
                "gasto_usd": round(float(gastos.get("total_usd", 0.0)), 4),
                "teto_usd": LIMITE_USD}

    @api.post("/pedido")
    def criar_pedido(corpo: dict, req: Request):
        foto = corpo.get("foto_b64", "")
        if not foto or len(foto) > 4_500_000:
            return JSONResponse({"erro": "foto invalida ou grande demais"}, 400)
        try:
            from PIL import Image
            Image.open(io.BytesIO(base64.b64decode(foto))).verify()
        except Exception:
            return JSONResponse({"erro": "arquivo nao e imagem"}, 400)
        pid = uuid.uuid4().hex
        p = {"id": pid, "nome": str(corpo.get("nome", "pet"))[:40],
             "quantidade": max(1, min(int(corpo.get("quantidade", 4)), 4)),
             "cenario": corpo.get("cenario") if corpo.get("cenario") in CENARIOS else "classico",
             "foto_b64": foto, "status": "aguardando_pagamento",
             "criado_em": int(time.time())}
        pedidos[pid] = p
        resp = {"pedido": pid, "status": p["status"], "preco_brl": PRECO_BRL, "cenario": p["cenario"]}
        token = os.environ.get("MP_ACCESS_TOKEN", "")
        email = str(corpo.get("email", "")).strip()
        if "@" not in email:
            # MP exige payer.email; e-mail do cliente e opcional na pagina,
            # entao usa o do dono so pra gerar o QR (quem paga e o cliente).
            email = os.environ.get("MP_PAYER_FALLBACK_EMAIL", "brunobuenors@gmail.com")
        if token:
            try:
                r = httpx.post(
                    "https://api.mercadopago.com/v1/payments",
                    headers={"Authorization": f"Bearer {token}",
                             "X-Idempotency-Key": pid},
                    json={"transaction_amount": PRECO_BRL,
                          "payment_method_id": "pix",
                          "description": "Foto Pet Natal - ate 4 fotos",
                          "external_reference": pid,
                          "notification_url": str(req.base_url) + "webhook/mercadopago",
                          "payer": {"email": email}}, timeout=30)
                dados = r.json()
                td = (dados.get("point_of_interaction") or {}).get("transaction_data") or {}
                if r.status_code in (200, 201) and td.get("qr_code"):
                    resp["pix_copia_cola"] = td["qr_code"]
                    resp["pix_qr_base64"] = td.get("qr_code_base64", "")
                    resp["pagamento_id"] = dados.get("id")
                    p["pagamento_id"] = dados.get("id")
                    pedidos[pid] = p
                else:
                    resp["pix_erro"] = "mercado_pago_recusou"
                    resp["pix_erro_codigo"] = r.status_code
            except Exception:
                resp["pix_erro"] = "mercado_pago_indisponivel"
        if "pix_copia_cola" not in resp:
            resp["manual_whatsapp"] = (
                f"https://wa.me/{WHATSAPP}?text="
                f"Pedido%20Foto%20Pet%20Natal%20{pid}%20-%20quero%20pagar%20o%20Pix%20de%20R%24%204%2C99")
        return resp

    @api.get("/pedido/{pid}")
    def ver_pedido(pid: str):
        p = pedidos.get(pid)
        if not p:
            return JSONResponse({"erro": "pedido nao encontrado"}, 404)
        # Confirmacao ativa: nao espera so o webhook do MP (pode atrasar
        # minutos). No polling da pagina, consulta o MP no maximo a cada 4s.
        token = os.environ.get("MP_ACCESS_TOKEN", "")
        if (p["status"] == "aguardando_pagamento" and token
                and time.time() - float(p.get("ultima_checagem_mp", 0)) >= 4):
            p["ultima_checagem_mp"] = time.time()
            pedidos[pid] = p
            try:
                hdr = {"Authorization": f"Bearer {token}"}
                if p.get("pagamento_id"):
                    r = httpx.get(
                        f"https://api.mercadopago.com/v1/payments/{p['pagamento_id']}",
                        headers=hdr, timeout=10)
                    candidatos = [r.json()] if r.status_code == 200 else []
                else:  # pedido antigo sem pagamento_id salvo
                    r = httpx.get(
                        "https://api.mercadopago.com/v1/payments/search",
                        params={"external_reference": pid},
                        headers=hdr, timeout=10)
                    candidatos = (r.json().get("results") or []) if r.status_code == 200 else []
                for d in candidatos:
                    if (d.get("status") == "approved"
                            and abs(float(d.get("transaction_amount", 0)) - PRECO_BRL) < 0.01
                            and d.get("external_reference") == pid):
                        confirmar_pagamento(pid, "mercadopago_polling")
                        p = pedidos.get(pid) or p
                        break
            except Exception:
                pass  # webhook continua como caminho principal
        resp = {"pedido": pid, "status": p["status"], "nome": p["nome"]}
        if p["status"] == "pronto":
            resp["fotos_b64"] = p["fotos_b64"]
        return resp

    @api.post("/webhook/mercadopago")
    def webhook_mp(corpo: dict):
        pag_id = str((corpo.get("data") or {}).get("id", ""))
        token = os.environ.get("MP_ACCESS_TOKEN", "")
        if not pag_id or not token:
            return {"ok": False}
        r = httpx.get(f"https://api.mercadopago.com/v1/payments/{pag_id}",
                      headers={"Authorization": f"Bearer {token}"}, timeout=30)
        if r.status_code != 200:
            return {"ok": False}
        d = r.json()
        if (d.get("status") == "approved"
                and abs(float(d.get("transaction_amount", 0)) - PRECO_BRL) < 0.01
                and d.get("external_reference")):
            confirmar_pagamento(d["external_reference"], "mercadopago")
        return {"ok": True}

    @api.post("/confirmar-manual")
    def confirmar_manual(corpo: dict, x_codigo: str = Header(default="")):
        codigo = os.environ.get("PET_ADMIN_CODE", "")
        if not codigo or x_codigo != codigo:
            return JSONResponse({"erro": "codigo invalido"}, 403)
        ok = confirmar_pagamento(str(corpo.get("pedido", "")), "manual_dono")
        return {"ok": ok}

    @api.post("/confirmar-teste")
    def confirmar_teste(corpo: dict):
        if os.environ.get("PET_MODO_TESTE") != "1" or gastos.get("teste_usado"):
            return JSONResponse({"erro": "teste desligado ou ja usado"}, 403)
        gastos["teste_usado"] = True
        ok = confirmar_pagamento(str(corpo.get("pedido", "")), "teste_e2e")
        return {"ok": ok}

    return api
