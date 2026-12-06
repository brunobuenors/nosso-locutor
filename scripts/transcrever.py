#!/usr/bin/env python3
"""Transcreve um áudio com o tempo de cada palavra (faster-whisper) e salva <arquivo>.palavras.json."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from util import ROOT, git_salvar, log
from faster_whisper import WhisperModel
src = ROOT / sys.argv[1]
model = WhisperModel("small", device="cpu", compute_type="int8")
segs, _ = model.transcribe(str(src), language="pt", beam_size=5, word_timestamps=True)
pal = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for s in segs for w in s.words]
out = src.with_suffix(".palavras.json")
out.write_text(json.dumps(pal, ensure_ascii=False, indent=0), encoding="utf-8")
log(f"{len(pal)} palavras")
git_salvar([out], f"transcrição: {sys.argv[1]}")
