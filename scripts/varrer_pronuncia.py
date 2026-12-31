"""Varre as narrações já gravadas e lista as palavras cujo som saiu diferente do esperado."""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R / "scripts")); import fonemas as F
o = []
for f in sorted((R / "producao").glob("**/falas.json")):
    c = json.loads(f.read_text(encoding="utf-8")); sd = R / c.get("saida", "x")
    if "arquivo-real" not in str(sd) or "teste" in str(sd): continue
    for x in c["falas"]:
        w = sd / f"{x['id']}.wav"
        if not w.exists(): continue
        h = F.ouvir(w); hn = F.norma("".join(h)); pos = 0; ps = re.findall(r"[\wÀ-ÿ-]+", x["texto"]); fr = F.norma(F.ipa(x["texto"]).replace("\n", " "))
        for p in ps:
            ref = F.norma(F.ipa(p))
            if len(ref) < 4: continue
            jan = hn[max(0, pos-6):pos+len(ref)+26]; k, i, j = F.alinhar(ref, jan); e = k / len(ref)
            if e < .5: pos = max(0, pos-6) + j
            o.append(dict(fala=f"{sd.name}/{x['id']}", palavra=p, erro=round(e, 2), certo="".join(ref), saiu="".join(jan[i:j])))
        print(x["id"], "".join(hn), flush=True)
S = R / "saida"; S.mkdir(exist_ok=True); json.dump(o, open(S / "varredura.json", "w"), ensure_ascii=False)
