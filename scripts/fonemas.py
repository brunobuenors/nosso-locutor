"""Escuta por fonemas (som por som) e compara com o som correto em português do Brasil."""
import json, re, subprocess, unicodedata
import numpy as np
_M = None
def _modelo():
    global _M
    if _M is None:
        import torch
        from huggingface_hub import hf_hub_download
        from transformers import Wav2Vec2ForCTC, Wav2Vec2FeatureExtractor
        n = "facebook/wav2vec2-lv-60-espeak-cv-ft"
        v = json.load(open(hf_hub_download(n, "vocab.json"), encoding="utf-8"))
        _M = (torch, Wav2Vec2FeatureExtractor.from_pretrained(n), Wav2Vec2ForCTC.from_pretrained(n).eval(), {i: s for s, i in v.items()})
    return _M
def audio(arq):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(arq), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, "f4")
def ouvir(arq):
    torch, fe, m, vi = _modelo(); x = audio(arq)
    with torch.no_grad(): lg = m(fe(x, sampling_rate=16000, return_tensors="pt").input_values).logits[0]
    o = []; ant = None
    for i in lg.argmax(-1).tolist():
        if i != ant and not vi[i].startswith("<") and vi[i] != "|": o.append(vi[i])
        ant = i
    return o
EQ = {"ʊ": "u", "ɪ": "i", "ɨ": "i", "ɐ": "a", "ə": "a", "ʌ": "a", "ɑ": "a", "æ": "a", "ᵻ": "i", "w": "u", "j": "i", "y": "u", "ɹ": "r", "ɾ": "r", "x": "h", "ʁ": "h", "χ": "h", "ɣ": "h", "ʀ": "h", "ɡ": "g", "ç": "h", "ʎ": "l", "ɲ": "n", "ŋ": "n", "ɫ": "l", "β": "b", "ð": "d", "θ": "s", "ɕ": "ʃ", "ʂ": "ʃ", "ʑ": "ʒ", "ʐ": "ʒ", "ɔ": "ɔ", "ɛ": "ɛ"}
def norma(s):
    s = s.replace("dʒ", "d").replace("tʃ", "t").replace("ʤ", "d").replace("ʧ", "t"); o = []
    for c in unicodedata.normalize("NFD", s):
        if unicodedata.category(c) in ("Mn", "Lm", "Sk") or c in "ˈˌː.|- _\n‍": continue
        c = EQ.get(c, c)
        if o and o[-1] == c: continue
        o.append(c)
    return o
def ipa(t): return subprocess.run(["espeak-ng", "-v", "pt-br", "--ipa", "-q", t], capture_output=True, text=True).stdout.strip()
def alinhar(ref, hip):
    """melhor trecho de hip para ref (bordas livres em hip) -> (custo, ini, fim)"""
    n, m = len(ref), len(hip); D = np.zeros((n + 1, m + 1)); D[:, 0] = np.arange(n + 1); I = np.zeros((n + 1, m + 1), int); I[0] = np.arange(m + 1)
    VO = set("aeiouɛɔ"); pares = ({"e", "ɛ"}, {"o", "ɔ"}, {"e", "i"}, {"o", "u"}, {"r", "h"})
    def c(a, b): return 0 if a == b else .3 if {a, b} in pares else .7 if a in VO and b in VO else 1
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            q = [(D[i-1, j-1] + c(ref[i-1], hip[j-1]), I[i-1, j-1]), (D[i-1, j] + 1, I[i-1, j]), (D[i, j-1] + .8, I[i, j-1])]; D[i, j], I[i, j] = min(q)
    j = int(D[n].argmin()); return float(D[n, j]), int(I[n, j]), j
