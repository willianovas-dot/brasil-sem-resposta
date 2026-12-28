"""Atalhos para escrever roteiros curtos. Um arquivo por episódio, em episodios/NOME/escreve.py:
from atalhos import *; ...; salva("nome", titulo, falas, publicar)
Rode: PYTHONPATH=estudio python episodios/NOME/escreve.py"""
import json, re, shutil
from pathlib import Path

AMARELO, VERDE, CORAL, AZUL, ROXO = ("#ffc93a", "#ffdb70"), ("#4fb3a5", "#6cc7b8"), ("#ef7a5b", "#f58e70"), ("#5b9bd5", "#76afe0"), ("#8a78c9", "#9c8bd6")
CINZA = ("#5d6b7d", "#6c7b8e")
et = lambda t, em=.08, cor="amarelo", tam=88, **k: dict(tipo="etiqueta", texto=t, em=em, cor=cor, tam=tam, **k)
ba = lambda t, de, em=.1, **k: dict(tipo="balao", texto=t, de=de, em=em, **k)
es = lambda t, em, y=.13, cor="vermelho", **k: dict(tipo="estouro", texto=t, em=em, y=y, cor=cor, **k)
ge = lambda q, x, faz, cara, z=0, **k: dict(quem=q, x=x, z=z, faz=faz, cara=cara, **k)
ob = lambda t, x=0, y=0, z=0, **k: dict(tipo=t, x=x, y=y, z=z, **k)
mv = lambda em, dur, jeito="suave", **k: dict(em=em, dur=dur, jeito=jeito, **k)
so = lambda em, s: dict(em=em, som=s)
cam = lambda pl="geral", y=1.2, **k: dict(plano=pl, mira=[0, y, 0], **k)
med = lambda y=1.45, **k: cam("medio", y, **k)


def pl(lugar, c, gente=(), objs=(), txt=(), em=None, sons=(), fundo=None, **k):
    p = dict(lugar=lugar, camera=c, gente=list(gente), objetos=list(objs), textos=list(txt))
    if em is not None: p["em"] = em
    if sons: p["sons"] = list(sons)
    if fundo: p["fundo"] = dict(cor=fundo[0], cor2=fundo[1])
    return p | k


def fa(texto, tom, *planos, pausa=.32, **k):
    n = len(re.split(r"(?<=[.!?])\s+", texto))
    if not isinstance(tom, str): tom = (list(tom) + [tom[-1]] * n)[:n]
    return dict(texto=texto, tom=tom, pausa=pausa, planos=list(planos), **k)


def salva(nome, titulo, falas, pub, pronuncia=None):
    d = Path("episodios") / nome; d.mkdir(exist_ok=True)
    for i, f in enumerate(falas): f["id"] = f"f{i + 1:02}"
    falas[-1]["pausa"] = 1.0
    (d / "roteiro.json").write_text(json.dumps(dict(titulo=titulo, estilo=2, voz="gemini-gacrux", velocidade=1.0, pronuncia=pronuncia or {}, falas=falas), ensure_ascii=False, indent=1), encoding="utf-8")
    shutil.copy("episodios/roubo-da-taca/index.html", d / "index.html")
    fontes = "\n".join(f"{a}: {b}" for a, b in pub["fontes"])
    desc = f"{pub['resumo']}\n\n{pub['pergunta']} Comenta aqui!\n\nInscreva-se no Brasil sem resposta para ver mais histórias reais que ninguém conseguiu explicar.\n\nFontes:\n{fontes}\n\nAnimação com personagens inventados. Narração feita com voz de computador.\n\n{pub['hashtags']}"
    tags = pub["tags"] + ["mistério", "história do brasil", "curiosidades", "animação", "brasil sem resposta"]
    (d / "publicar.json").write_text(json.dumps(dict(tipo="curto", titulo=pub["titulo"] + " #shorts", chave=pub["chave"], descricao=desc, tags=tags), ensure_ascii=False, indent=1), encoding="utf-8")
    if pub.get("titulos"):  # mais 2 opções, para o William escolher no app
        a = Path("docs/titulos.json"); t = json.loads(a.read_text(encoding="utf-8")) if a.exists() else {}
        a.write_text(json.dumps(t | {nome: pub["titulos"][:2]}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(nome, len(" ".join(f["texto"] for f in falas).split()), "palavras")
