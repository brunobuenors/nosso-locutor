#!/usr/bin/env python3
"""Ouve cada fala gerada (faster-whisper) e compara com o texto.
Gera <saida>/conferencia.json e grava em ruins.txt os ids que precisam ser refeitos."""
import json, re, sys, unicodedata, difflib, os
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from util import ROOT, git_salvar, log
from faster_whisper import WhisperModel
try:  # escuta som por som: pega erro que a transcrição "corrige" sozinha (ex.: comissão -> "comissêi")
    import fonemas; fonemas.ipa("teste")
except Exception:
    fonemas = None

def finais_ruins(texto, wav):
    """palavras terminadas em ão/ões em que o som final saiu trocado"""
    if fonemas is None:
        return []
    try:
        h = fonemas.norma("".join(fonemas.ouvir(wav))); o = []; pos = 0
        for p in re.findall(r"[\wÀ-ÿ-]+", texto):
            r = fonemas.norma(fonemas.ipa(p))
            if len(r) < 4: continue
            i0 = max(0, pos - 6); jan = h[i0:pos + len(r) + 26]; k, i, j = fonemas.alinhar(r, jan)
            if k / len(r) < .5: pos = i0 + j
            if p.lower().endswith("ão") and len(p) > 4 and k / len(r) < .5 and not set("".join(jan[max(i, j - 3):j + 1])) & set("aoɔ"): o.append(p)
        return o
    except Exception as e:
        log(f"aviso: checagem de som falhou ({e})"); return []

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
    som = finais_ruins(fala["texto"], wav)
    minimo = 0.72 if re.search(r"\d", ouvido) else 0.85  # número que a transcrição escreve em algarismo não é erro
    ok = nota >= minimo and fim_ok and not som
    rel[fid] = {"nota": round(nota, 2), "fim_ok": fim_ok, "ok": ok, "som_errado": som, "ouvido": ouvido}
    log(f"{fid}: nota {nota:.2f} fim {'ok' if fim_ok else 'CORTADO'} | {ouvido}")
    if not ok:
        ruins.append(fid)
rel_path.write_text(json.dumps(rel, ensure_ascii=False, indent=2), encoding="utf-8")
git_salvar([rel_path], f"conferência: {cfg['saida']}")
Path(ROOT / "ruins.txt").write_text(",".join(ruins))
log("Refazer: " + (",".join(ruins) or "nenhuma"))
