"""
Troca a voz das cenas com "fala" pela voz escolhida (ex.: a da Alícia), sem mudar o ritmo:
a boca que o LTX animou continua batendo com a fala.

Uso (o GitHub Actions roda depois do LTX):  python scripts/trocar_voz.py producao/ltx/alicia/cenas.json
Precisa de vozes/<voz>.wav já aberto (o workflow abre os .wav.enc com o LOCUTOR_KEY).
"""
import json
import subprocess
import sys
from pathlib import Path

from util import ROOT, log


def main(lote):
    pedido = json.loads(Path(lote).read_text(encoding="utf-8"))
    pasta = ROOT / pedido.get("saida", str(Path(lote).parent / "video"))
    cenas = [c for c in pedido["cenas"] if c.get("fala") and c.get("voz")]
    if not cenas:
        log("Nenhuma cena com fala e voz: nada a trocar.")
        return

    import torchaudio as ta
    from chatterbox.vc import ChatterboxVC
    vc = ChatterboxVC.from_pretrained("cpu")

    for c in cenas:
        mp4 = pasta / f"{c['nome']}.mp4"
        feito = pasta / f"{c['nome']}.voz-{c['voz']}.ok"
        alvo = ROOT / "vozes" / f"{c['voz']}.wav"
        if not mp4.exists():
            log(f"{c['nome']}: vídeo não encontrado, pulando")
            continue
        if feito.exists():
            log(f"{c['nome']}: voz já trocada, pulando")
            continue
        if not alvo.exists():
            raise SystemExit(f"Falta a voz vozes/{c['voz']}.wav.enc")
        original = Path("/tmp") / f"{c['nome']}_orig.wav"
        nova = Path("/tmp") / f"{c['nome']}_nova.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp4), "-vn", "-ac", "1",
                        "-ar", "24000", str(original)], check=True)
        wav = vc.generate(str(original), target_voice_path=str(alvo))
        ta.save(str(nova), wav, vc.sr)
        temp = mp4.with_suffix(".tmp.mp4")
        # voz nova por cima, com limpeza leve e volume normalizado para o TikTok
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp4), "-i", str(nova),
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-af", "highpass=f=80,lowpass=f=11000,loudnorm=I=-16:TP=-1.5:LRA=11",
                        "-c:a", "aac", "-b:a", "160k", "-shortest", str(temp)], check=True)
        temp.replace(mp4)
        feito.write_text(c["voz"])
        log(f"{c['nome']}: voz trocada para {c['voz']}")


if __name__ == "__main__":
    main(sys.argv[1])
