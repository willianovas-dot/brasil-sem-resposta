"""Nota de potencial (0 a 100) de cada vídeo que espera aprovação. O app usa para pôr os mais fortes no alto.
É uma estimativa com regras simples e à vista: procura pelo assunto (até 60), momento (até 25), começo do vídeo (até 5) e o que já rendeu no canal (até 10).
Uso: python estudio/potencial.py        (todos)
     python estudio/potencial.py NOME   (só um, logo depois de gravar)"""
import json, math, sys, time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from radar import em_alta, faltam, leituras, sugestoes

le = lambda a, v: json.loads(Path(a).read_text(encoding="utf-8")) if Path(a).exists() else v
ARQ = Path("docs/potencial.json")
ACAO = {"corre", "susto", "desespero", "comemora", "uiva", "danca", "b_gira", "b_treme", "b_rende", "b_pula", "a_forca", "a_puxa", "a_tropeca", "ergue", "arranca", "aponta_cima", "engatinha"}


def procura(artigo, chave, banco):
    """(pontos, motivos, leu?). Leituras na Wikipédia, sugestões do YouTube e procura no Google Trends."""
    try:
        l = leituras(artigo, chave) if artigo else None
    except Exception as e:
        print("leitura falhou:", chave, e)
        l = None
    s, n, m = sugestoes(chave), 0, []
    if l:
        n += min(36, 14 * math.log10(max(l[0], 100) / 100))
        m.append(f"{l[0]:,} leituras na Wikipédia no mês".replace(",", "."))
        if l[1] >= 20:
            n += min(6, l[1] / 20)
            m.append(f"procura subiu {l[1]}% na semana")
    n += min(8, .8 * len(s))
    if (y := banco.get("youtube", 0)) >= 20:
        n += min(10, 4 * math.log10(y))
        if y >= 40:
            m.append("muito buscado no YouTube")
    return min(60, n), m, bool(l or s)


def momento(ep, chave, banco, alta):
    dias = faltam(le("estudio/datas.json", {}).get(ep) or banco.get("data"))
    if any(chave.lower() in (a or "").lower() for a in alta):
        return 25, ["em alta no Brasil hoje"]
    if dias is None or dias > 30:
        return 0, []
    quando = "a data da história é hoje" if dias == 0 else "a data da história é amanhã" if dias == 1 else f"a data da história é daqui a {dias} dias"
    return (25 if dias <= 7 else 18 if dias <= 14 else 10), [quando]


def comeco(ep):
    """O começo prende? Frase curta, gente em ação e etiqueta na tela já no primeiro quadro."""
    f = le(f"episodios/{ep}/roteiro.json", {"falas": [{"texto": "", "planos": [{}]}]})["falas"][0]
    p = f["planos"][0]
    curta = len(f["texto"].replace("!", ".").replace("?", ".").split(".")[0].split()) <= 9
    acao = any(g.get("faz") in ACAO or g.get("mov") for g in p.get("gente", [])) or any(o.get("mov") for o in p.get("objetos", []))
    logo = any(t.get("em", .08) in (0, .05, .1, .08) for t in p.get("textos", []))
    n = curta + acao + logo
    return [0, 1, 3, 5][n], ["começo fraco, vale refazer"] if n < 2 else []


def main():
    fila, antes = le("docs/prontos.json", []), le(ARQ, {}).get("videos", {})
    so = sys.argv[1] if len(sys.argv) > 1 else None
    banco, pesos = {b["nome"]: b for b in le("estudio/banco-de-temas.json", [])}, le("docs/pesos.json", {})
    dono = {p.strip(): t["nome"] for t in le("docs/temas.json", []) for p in t.get("pasta", "").split(",")}
    artigos = le("estudio/artigos.json", {})
    alta, novo, leu = em_alta(), {}, 0
    alvo = [x for x in fila if not so or x["ep"] == so]
    for x in alvo:
        ep = x["ep"]
        d, b = le(f"episodios/{ep}/publicar.json", {}), banco.get(dono.get(ep), {})
        chave = d.get("chave") or (d.get("tags") or [x["titulo"]])[0]
        artigo, busca = artigos.get(ep) or [b.get("artigo", chave), b.get("busca", chave)]  # quando a palavra do título leva ao assunto errado
        pr, m1, ok = procura(artigo, busca, b)
        leu += ok
        mo, m2 = momento(ep, busca, b, alta)
        co, m3 = comeco(ep)
        ca = pesos.get(b.get("categoria"), 0)
        m4 = ["assunto que já rende no canal"] if ca >= 3 else ["assunto que rende pouco no canal"] if ca <= -3 else []
        novo[ep] = {"nota": max(0, min(100, round(pr + mo + co + ca))), "partes": [round(pr), mo, co, ca], "motivos": m2 + m1 + m4 + m3}
        time.sleep(.2)
    if not so and leu < len(alvo) / 3:
        raise SystemExit("Poucos dados hoje. As notas ficaram como estavam.")
    ficam = {x["ep"] for x in fila}
    tudo = {k: v for k, v in (antes | novo).items() if k in ficam}
    ARQ.write_text(json.dumps({"quando": datetime.now(ZoneInfo("America/Sao_Paulo")).isoformat(timespec="minutes"), "videos": dict(sorted(tudo.items(), key=lambda i: -i[1]["nota"]))}, ensure_ascii=False, indent=1), encoding="utf-8")
    for k, v in list(sorted(novo.items(), key=lambda i: -i[1]["nota"]))[:100]:
        print(v["nota"], v["partes"], k, "|", "; ".join(v["motivos"]))


if __name__ == "__main__":
    main()
