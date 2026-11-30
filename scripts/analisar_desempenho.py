#!/usr/bin/env python3
"""Lê as métricas dos vídeos postados, descobre o que está dando certo e escolhe as próximas ideias.

Entradas:
  desempenho/metricas.csv  -> números de cada vídeo (você preenche depois de postar)
  pauta/ideias.csv         -> banco de ideias (tema, gancho, status)
  roteiros/*.py            -> TEMA e GANCHO de cada roteiro (vídeos novos entram sozinhos no metricas.csv)

Saída:
  desempenho/RELATORIO.md  -> ranking dos vídeos, dos temas e dos ganchos + as próximas ideias recomendadas

Uso:
  python3 -I scripts/analisar_desempenho.py            # atualiza o relatório
  python3 -I scripts/analisar_desempenho.py --proximas 2   # também imprime as 2 próximas ideias (id;titulo;tema;gancho)
"""
import ast
import csv
import os
import random
import statistics
import sys
from collections import defaultdict
from datetime import date

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
METRICAS = os.path.join(RAIZ, "desempenho", "metricas.csv")
RELATORIO = os.path.join(RAIZ, "desempenho", "RELATORIO.md")
IDEIAS = os.path.join(RAIZ, "pauta", "ideias.csv")
ROTEIROS = os.path.join(RAIZ, "roteiros")

COLUNAS = ["arquivo", "titulo", "tema", "gancho", "data_postagem", "plataforma", "views", "curtidas",
           "comentarios", "compartilhamentos", "salvamentos", "retencao_pct", "seguidores_ganhos", "obs"]
EXPLORAR = 0.3  # fração das escolhas que testa temas novos/pouco testados


def _num(v):
    """Aceita 1234, 1.234, 1,2k, 12k, 1,5 mil, 2M, 45,5 e 45.5."""
    s = str(v or "").strip().lower().replace("%", "").replace(" ", "")
    if not s:
        return None
    mult = 1
    for suf, m in (("mil", 1e3), ("k", 1e3), ("mi", 1e6), ("m", 1e6)):
        if s.endswith(suf):
            s, mult = s[:-len(suf)], m
            break
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif s.count(".") == 1 and len(s.split(".")[1]) == 3 and mult == 1:
        s = s.replace(".", "")  # 1.234 = mil duzentos e trinta e quatro
    elif s.count(".") > 1:
        s = s.replace(".", "")
    try:
        return float(s) * mult
    except ValueError:
        return None


def ler_csv(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def escrever_csv(path, linhas, colunas):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=colunas, extrasaction="ignore")
        w.writeheader()
        w.writerows(linhas)


def meta_roteiros():
    """Lê TITULO/ARQUIVO/TEMA/GANCHO dos roteiros sem importar (não precisa das dependências de render)."""
    metas = []
    for nome in sorted(os.listdir(ROTEIROS)):
        if not nome.endswith(".py") or nome.startswith("_"):
            continue
        m = {}
        with open(os.path.join(ROTEIROS, nome), encoding="utf-8") as f:
            arvore = ast.parse(f.read())
        for no in arvore.body:
            if isinstance(no, ast.Assign) and len(no.targets) == 1 and isinstance(no.targets[0], ast.Name):
                alvo = no.targets[0].id
                if alvo in ("TITULO", "ARQUIVO", "TEMA", "GANCHO") and isinstance(no.value, ast.Constant):
                    m[alvo] = no.value.value
        if "ARQUIVO" in m:
            metas.append(m)
    return metas


def sincronizar_metricas():
    linhas = ler_csv(METRICAS)
    existentes = {l["arquivo"] for l in linhas}
    for m in meta_roteiros():
        if m["ARQUIVO"] not in existentes:
            linhas.append({"arquivo": m["ARQUIVO"], "titulo": m.get("TITULO", ""), "tema": m.get("TEMA", ""),
                           "gancho": m.get("GANCHO", "")})
    escrever_csv(METRICAS, linhas, COLUNAS)
    return linhas


def pontuar(linhas):
    """Nota 0–100 por vídeo: alcance (views vs. mediana) + engajamento + retenção."""
    com_views = [l for l in linhas if (_num(l.get("views")) or 0) > 0]
    if not com_views:
        return []
    mediana = statistics.median(_num(l["views"]) for l in com_views) or 1
    out = []
    for l in com_views:
        v = _num(l["views"])
        eng = ((_num(l.get("curtidas")) or 0) + 3 * (_num(l.get("comentarios")) or 0)
               + 4 * (_num(l.get("compartilhamentos")) or 0) + 3 * (_num(l.get("salvamentos")) or 0)) / v
        ret = _num(l.get("retencao_pct"))
        alcance = min(v / mediana, 4) / 4          # 0..1 (4x a mediana = teto)
        engaj = min(eng / 0.25, 1)                  # 25% de engajamento ponderado = teto
        reten = min((ret or 35) / 70, 1)            # sem dado: assume 35%
        nota = 100 * (0.5 * alcance + 0.3 * engaj + 0.2 * reten)
        out.append(dict(l, nota=round(nota, 1), engajamento=round(100 * eng, 1)))
    return sorted(out, key=lambda x: -x["nota"])


def agrupar(pontuados, campo):
    g = defaultdict(list)
    for p in pontuados:
        g[p.get(campo) or "?"].append(p["nota"])
    return sorted(((k, statistics.mean(v), len(v)) for k, v in g.items()), key=lambda x: -x[1])


def escolher_ideias(n, pontuados, seed=None):
    ideias = [i for i in ler_csv(IDEIAS) if i.get("status", "livre") == "livre"]
    if not ideias:
        return []
    rnd = random.Random(seed if seed is not None else date.today().toordinal())
    notas_tema = {k: m for k, m, _ in agrupar(pontuados, "tema")}
    notas_gancho = {k: m for k, m, _ in agrupar(pontuados, "gancho")}
    base = statistics.mean(notas_tema.values()) if notas_tema else 50

    def peso(i):
        t = notas_tema.get(i["tema"], base)
        g = notas_gancho.get(i["gancho"], base)
        return 0.7 * t + 0.3 * g + rnd.random() * 5

    escolhidas, temas_usados = [], set()
    ordenadas = sorted(ideias, key=peso, reverse=True)
    for k in range(n):
        explorar = notas_tema and rnd.random() < EXPLORAR
        pool = [i for i in ordenadas if i not in escolhidas]
        if explorar:
            novos = [i for i in pool if i["tema"] not in notas_tema]
            pool = novos or pool
            rnd.shuffle(pool)
        # evita dois vídeos do mesmo tema no mesmo dia
        pool = [i for i in pool if i["tema"] not in temas_usados] or pool
        if pool:
            escolhidas.append(pool[0])
            temas_usados.add(pool[0]["tema"])
    return escolhidas


def relatorio(pontuados, total, proximas):
    L = [f"# Relatório de desempenho ({date.today().isoformat()})", "",
         f"Vídeos com métricas: {len(pontuados)} de {total}.", ""]
    if not pontuados:
        L += ["Ainda não há números. Preencha `desempenho/metricas.csv` (views, curtidas, comentários, "
              "compartilhamentos, salvamentos, retenção %) uns 2–3 dias depois de cada postagem.", ""]
    else:
        L += ["## Ranking dos vídeos", "", "| # | Vídeo | Tema | Gancho | Views | Engaj. % | Retenção % | Nota |",
              "|---|---|---|---|---|---|---|---|"]
        for i, p in enumerate(pontuados, 1):
            L.append(f"| {i} | {p['titulo'] or p['arquivo']} | {p['tema']} | {p['gancho']} | {p['views']} | "
                     f"{p['engajamento']} | {p.get('retencao_pct') or '-'} | {p['nota']} |")
        for campo, nome in (("tema", "Temas"), ("gancho", "Ganchos")):
            L += ["", f"## {nome}", "", "| Nome | Nota média | Vídeos |", "|---|---|---|"]
            L += [f"| {k} | {m:.1f} | {n} |" for k, m, n in agrupar(pontuados, campo)]
        top = pontuados[0]
        L += ["", "## O que copiar do melhor vídeo", "",
              f"**{top['titulo'] or top['arquivo']}** (nota {top['nota']}). Roteiro: `roteiros/{top['arquivo']}.py`.",
              "Antes de escrever o próximo roteiro, releia esse: copie o tipo de gancho da 1ª cena, o ritmo "
              "(duração das cenas), o tipo de reviravolta no final e a pergunta para comentar."]
    L += ["", "## Próximas ideias recomendadas", ""]
    L += [f"- `{i['id']}` {i['titulo']} (tema: {i['tema']}, gancho: {i['gancho']})" for i in proximas] or ["- (banco de ideias vazio)"]
    L += ["", f"Regra: ~{int(100 * (1 - EXPLORAR))}% das escolhas seguem os temas e ganchos com nota mais alta e "
          f"~{int(100 * EXPLORAR)}% testam temas novos, para descobrir o próximo sucesso.", ""]
    with open(RELATORIO, "w", encoding="utf-8") as f:
        f.write("\n".join(L))


def main():
    args = sys.argv[1:]
    n = int(args[args.index("--proximas") + 1]) if "--proximas" in args else 0
    linhas = sincronizar_metricas()
    pontuados = pontuar(linhas)
    proximas = escolher_ideias(max(n, 4), pontuados)
    relatorio(pontuados, len(linhas), proximas)
    print("Relatório:", os.path.relpath(RELATORIO, RAIZ))
    for i in proximas[:n]:
        print(f"{i['id']};{i['titulo']};{i['tema']};{i['gancho']}")


if __name__ == "__main__":
    main()
