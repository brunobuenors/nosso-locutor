import os, subprocess, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

def log(msg):
    print(time.strftime("%H:%M:%S"), msg, flush=True)

def git_salvar(paths, msg):
    """Salva os arquivos no main na hora (vários lotes podem rodar juntos)."""
    conteudos = {Path(p): Path(p).read_bytes() for p in paths}
    for tentativa in range(8):
        subprocess.run(["git", "fetch", "-q", "origin", "main"], cwd=ROOT)
        subprocess.run(["git", "reset", "-q", "--hard", "origin/main"], cwd=ROOT)
        for p, b in conteudos.items():
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b)
        subprocess.run(["git", "add", *map(str, conteudos)], cwd=ROOT, check=True)
        if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT).returncode == 0:
            return
        subprocess.run(["git", "commit", "-q", "-m", msg], cwd=ROOT, check=True)
        if subprocess.run(["git", "push", "-q", "origin", "HEAD:main"], cwd=ROOT).returncode == 0:
            return
        time.sleep(5 + tentativa * 5)
    ramo = f"saidas-{os.environ.get('GITHUB_RUN_ID', int(time.time()))}"
    subprocess.run(["git", "push", "-q", "origin", f"HEAD:refs/heads/{ramo}"], cwd=ROOT)
    log(f"AVISO: main ocupado; arquivos salvos no ramo {ramo}.")
