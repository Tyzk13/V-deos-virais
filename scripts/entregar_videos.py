#!/usr/bin/env python3
"""Entrega os vídeos do dia no branch `entregas` (só os últimos 7 dias, sem histórico).

Os .mp4 não entram no branch de trabalho: são grandes demais. O `entregas` é refeito a cada entrega com um commit
único (força o push), então o repositório não cresce com vídeos antigos.

Uso:
  python3 -I scripts/entregar_videos.py 2026-11-30 bilhao_na_conta invisivel_um_dia

Para cada vídeo vão <arquivo>.mp4, <arquivo>_capa.jpg e <arquivo>_legenda_post.txt em <dia>/.
Imprime o link de download de cada .mp4.
"""
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import date, timedelta

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIDEOS = os.path.join(RAIZ, "videos")
BRANCH = "entregas"
DIAS = 7


def git(*args, env=None, entrada=None):
    return subprocess.run(["git", "-C", RAIZ, *args], check=True, capture_output=True, text=True,
                          env=env, input=entrada).stdout.strip()


def main():
    dia, nomes = sys.argv[1], sys.argv[2:]
    rp = git("remote", "get-url", "origin").rstrip("/").removesuffix(".git").split("github.com/")[-1]
    tmp = tempfile.mkdtemp(prefix="entregas-")
    arvore = os.path.join(tmp, "arvore")
    os.makedirs(arvore)
    try:
        git("fetch", "-q", "origin", BRANCH)
        tar = subprocess.run(["git", "-C", RAIZ, "archive", "FETCH_HEAD"], check=True, capture_output=True).stdout
        subprocess.run(["tar", "-x", "-C", arvore], input=tar, check=True)
    except subprocess.CalledProcessError:
        pass  # primeiro uso: o branch ainda não existe
    limite = (date.fromisoformat(dia) - timedelta(days=DIAS)).isoformat()
    for d in os.listdir(arvore):
        if os.path.isdir(os.path.join(arvore, d)) and d < limite:
            shutil.rmtree(os.path.join(arvore, d))
    destino = os.path.join(arvore, dia)
    os.makedirs(destino, exist_ok=True)
    for nome in nomes:
        for suf in (".mp4", "_capa.jpg", "_legenda_post.txt"):
            src = os.path.join(VIDEOS, nome + suf)
            if os.path.exists(src):
                shutil.copy2(src, destino)
            else:
                print("faltando:", nome + suf)
    linhas = ["# Vídeos para postar", "", f"Últimos {DIAS} dias. Toque no link para baixar o vídeo e poste com o texto da legenda.", ""]
    for d in sorted((x for x in os.listdir(arvore) if os.path.isdir(os.path.join(arvore, x))), reverse=True):
        linhas.append(f"## {d}")
        for f in sorted(os.listdir(os.path.join(arvore, d))):
            if f.endswith(".mp4"):
                base = f[:-4]
                leg = os.path.join(arvore, d, base + "_legenda_post.txt")
                texto = open(leg, encoding="utf-8").read().strip() if os.path.exists(leg) else ""
                linhas += [f"- [{base}.mp4](https://github.com/{rp}/raw/{BRANCH}/{d}/{f})", f"  - Legenda: {texto}"]
        linhas.append("")
    with open(os.path.join(arvore, "README.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(linhas))
    env = dict(os.environ, GIT_INDEX_FILE=os.path.join(tmp, "index"), GIT_WORK_TREE=arvore)
    git("--work-tree", arvore, "add", "-A", ".", env=env)
    tree = git("write-tree", env=env)
    commit = git("commit-tree", tree, "-m", f"Vídeos até {dia}")
    for tentativa in range(4):
        try:
            git("push", "-f", "origin", f"{commit}:refs/heads/{BRANCH}")
            break
        except subprocess.CalledProcessError as e:
            if tentativa == 3:
                raise RuntimeError(e.stderr)
    shutil.rmtree(tmp, ignore_errors=True)
    for nome in nomes:
        print(f"https://github.com/{rp}/raw/{BRANCH}/{dia}/{nome}.mp4")


if __name__ == "__main__":
    main()
