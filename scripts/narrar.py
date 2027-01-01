#!/usr/bin/env python3
"""Gera falas com o locutor próprio (Chatterbox multilíngue, voz clonada do arquivo de referência).
Uso: python scripts/narrar.py producao/<pasta>/falas.json
Cada fala pode ter "voz": "narrador" | "juca" | "cida" (padrão: narrador)."""
import json, os, re, sys, time
from pathlib import Path
import torch, torchaudio

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from util import git_salvar, log  # noqa: E402

cfg = json.loads((ROOT / sys.argv[1]).read_text(encoding="utf-8"))
saida = ROOT / cfg["saida"]; saida.mkdir(parents=True, exist_ok=True)
VOZES = {n: f"vozes/{n}.wav" for n in ("narrador", "juca", "cida", "juca-antiga", "alicia")}  # descriptografadas na hora pelo workflow
ref = str(ROOT / cfg.get("referencia", VOZES["narrador"]))
PRONUNCIA = json.loads((ROOT / "producao" / "pronuncia.json").read_text(encoding="utf-8")) if (ROOT / "producao" / "pronuncia.json").exists() else {}
so = set(filter(None, (os.environ.get("SOMENTE") or "").replace(" ", "").split(",")))

from chatterbox.mtl_tts import ChatterboxMultilingualTTS  # noqa: E402
_load = torch.load
torch.load = lambda *a, **k: _load(*a, **{**k, "map_location": torch.device("cpu")})
log("Carregando o locutor...")
model = ChatterboxMultilingualTTS.from_pretrained(device="cpu")

for fala in cfg["falas"]:
    fid = fala["id"]
    if so and fid not in so:
        continue
    destino = saida / f"{fid}.wav"
    if destino.exists() and not so and not fala.get("refazer"):
        log(f"{fid}: já existe, pulando."); continue
    texto = re.sub(r"\[[^\]]*\]", " ", fala["texto"])  # remove marcações tipo [pausa]
    texto = re.sub(r"\s+", " ", texto).strip()
    for palavra, som in {**PRONUNCIA, **cfg.get("pronuncia", {})}.items():
        texto = re.sub(rf"\b{palavra}\b", lambda m: som[:1].upper() + som[1:] if m.group(0)[:1].isupper() else som, texto, flags=re.I)
    t0 = time.time()
    wav = model.generate(texto, language_id=cfg.get("idioma", "pt"), audio_prompt_path=str(ROOT / VOZES[fala["voz"]]) if fala.get("voz") else ref,
                         exaggeration=fala.get("exaggeration", cfg.get("exaggeration", 0.5)),
                         cfg_weight=fala.get("cfg", cfg.get("cfg", 0.5)),
                         temperature=fala.get("temperature", cfg.get("temperature", 0.6)))
    # corta o ruído do fim: acha o último trecho com voz e faz um fade curto
    a = wav[0]; env = a.abs().unfold(0, 480, 240).mean(1)
    voz = (env > env.max() * 0.03).nonzero()  # limiar baixo: não come o fim das palavras
    if len(voz):
        fim = min(a.shape[0], int(voz[-1]) * 240 + 480 + int(0.35 * model.sr))
        a = a[:fim].clone(); n = min(int(0.20 * model.sr), a.shape[0])
        a[-n:] *= torch.linspace(1, 0, n)
        wav = a.unsqueeze(0)
    torchaudio.save(str(destino), wav, model.sr)
    git_salvar([destino], f"narração: {cfg['saida']}/{fid}")
    log(f"{fid}: PRONTO em {time.time()-t0:.0f}s")
log("Concluído.")
