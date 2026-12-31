import json, sys, os
from pathlib import Path
import torch, torchaudio
R = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R / "scripts")); import fonemas as F
n, tot = int(sys.argv[1]), int(sys.argv[2]); P = json.load(open(R / "producao/testes/pronuncia/palavras.json", encoding="utf-8"))
_l = torch.load; torch.load = lambda *a, **k: _l(*a, **{**k, "map_location": torch.device("cpu")})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
m = ChatterboxMultilingualTTS.from_pretrained(device="cpu"); o = []; S = R / "saida"; S.mkdir(exist_ok=True)
for w, f in list(P.items())[n::tot]:
    ref = F.norma(F.ipa(w))
    for v, t in (("normal", w), ("falada", f)):
        for q in range(3):
            torch.manual_seed(100 + q); a = m.generate(f"No relatório, a palavra {t} aparece duas vezes.", language_id="pt", audio_prompt_path=str(R / "vozes/narrador.wav"), exaggeration=.3, cfg_weight=.3, temperature=.5)
            arq = S / f"{w}_{v}_{q}.wav"; torchaudio.save(str(arq), a, m.sr); h = F.ouvir(arq); hn = F.norma("".join(h)); c, i, j = F.alinhar(ref, hn)
            o.append(dict(palavra=w, escrita=t, versao=v, tomada=q, erro=round(c / len(ref), 2), certo="".join(ref), saiu="".join(hn[max(0, i-1):j+1]), bruto=" ".join(h))); print(o[-1], flush=True)
json.dump(o, open(S / f"r{n}.json", "w"), ensure_ascii=False)
