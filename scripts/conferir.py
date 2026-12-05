#!/usr/bin/env python3
"""Ouve cada fala gerada (faster-whisper) e compara com o texto.
Gera <saida>/conferencia.json e grava em ruins.txt os ids que precisam ser refeitos."""
import json, re, sys, unicodedata, difflib, os
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from util import ROOT, git_salvar, log
from faster_whisper import WhisperModel

cfg = json.loads((ROOT / sys.argv[1]).read_text(encoding="utf-8"))
saida = ROOT / cfg["saida"]
so = set(filter(None, (os.environ.get("SOMENTE") or "").replace(" ", "").split(",")))

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.replace("dna", "de ene a").replace("gps", "ge pe esse")
    return re.sub(r"[^a-z0-9 ]", " ", s).split()

model = WhisperModel("small", device="cpu", compute_type="int8")
rel_path = saida / "conferencia.json"
rel = json.loads(rel_path.read_text(encoding="utf-8")) if rel_path.exists() else {}
ruins = []
for fala in cfg["falas"]:
    fid = fala["id"]; wav = saida / f"{fid}.wav"
    if not wav.exists() or (so and fid not in so):
        continue
    segs, _ = model.transcribe(str(wav), language="pt", beam_size=5)
    ouvido = " ".join(s.text.strip() for s in segs)
    a, b = norm(fala["texto"]), norm(ouvido)
    nota = difflib.SequenceMatcher(None, a, b).ratio()
    fim_ok = not a or any(w in b[-4:] for w in a[-2:])
    ok = nota >= 0.85 and fim_ok
    rel[fid] = {"nota": round(nota, 2), "fim_ok": fim_ok, "ok": ok, "ouvido": ouvido}
    log(f"{fid}: nota {nota:.2f} fim {'ok' if fim_ok else 'CORTADO'} | {ouvido}")
    if not ok:
        ruins.append(fid)
rel_path.write_text(json.dumps(rel, ensure_ascii=False, indent=2), encoding="utf-8")
git_salvar([rel_path], f"conferência: {cfg['saida']}")
Path(ROOT / "ruins.txt").write_text(",".join(ruins))
log("Refazer: " + (",".join(ruins) or "nenhuma"))
