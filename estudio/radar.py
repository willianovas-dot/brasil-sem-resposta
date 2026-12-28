"""Radar de temas: mede quanto cada história está sendo procurada e arruma a fila sozinho. Só fontes abertas, sem chave.
Leituras diárias na Wikipédia + sugestões de busca do YouTube + assuntos em alta no Brasil + aniversário da história."""
import json, math, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

UA = {"User-Agent": "BrasilSemResposta/1.0 (https://willianovas-dot.github.io/brasil-sem-resposta/; afiliadoalfa7@gmail.com)"}
hoje = datetime.now(ZoneInfo("America/Sao_Paulo")).date()


def baixa(url):
    for n in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
                return r.read()
        except Exception as e:
            erro = e
            if getattr(e, "code", 0) == 404:
                break
            time.sleep(2 + 3 * n)
    print("sem resposta:", url.split("?")[0][:90], erro)


def leituras(artigo, busca):
    """(leituras em 30 dias, alta em % da última semana) ou None."""
    q = baixa("https://pt.wikipedia.org/w/api.php?action=query&redirects=1&format=json&titles=" + urllib.parse.quote(artigo))
    pag = next(iter(json.loads(q)["query"]["pages"].values())) if q else {"missing": ""}
    if "missing" in pag:  # artigo com outro nome: procura, e só aceita se tiver todas as palavras
        q = baixa("https://pt.wikipedia.org/w/api.php?action=query&list=search&srlimit=5&format=json&srsearch=" + urllib.parse.quote(busca))
        achados = [i["title"] for i in json.loads(q)["query"]["search"]] if q else []
        pag = next(({"title": a} for a in achados if all(p in a.lower() for p in busca.lower().split() if len(p) > 3)), None)
        print("artigo de", busca, "->", pag, achados)
        if not pag:
            return None
    t = urllib.parse.quote(pag["title"].replace(" ", "_"), safe="")
    d = baixa(f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/pt.wikipedia/all-access/user/{t}/daily/{hoje - timedelta(31):%Y%m%d}/{hoje - timedelta(1):%Y%m%d}")
    v = [i["views"] for i in json.loads(d)["items"]] if d else []
    if len(v) < 14:
        return None
    antes = sum(v[:-7]) / len(v[:-7])
    return sum(v), round(100 * (sum(v[-7:]) / 7 / max(antes, 1) - 1))


def sugestoes(busca):
    d = baixa("https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=pt-BR&gl=br&oe=utf-8&q=" + urllib.parse.quote(busca))
    try:
        return json.loads(d.decode("utf-8", "replace"))[1][:10] if d else []
    except ValueError:
        return []


def em_alta():
    d = baixa("https://trends.google.com/trending/rss?geo=BR")
    try:
        return [i.findtext("title") for i in ET.fromstring(d).iter("item")][:20] if d else []
    except ET.ParseError:
        return []


def faltam(mmdd):
    if not mmdd:
        return None
    m, d = map(int, mmdd.split("-"))
    p = date(hoje.year, m, d)
    return ((p if p >= hoje else date(hoje.year + 1, m, d)) - hoje).days


if __name__ == "__main__":
    fila = json.loads(Path("docs/temas.json").read_text(encoding="utf-8"))
    banco = json.loads(Path("estudio/banco-de-temas.json").read_text(encoding="utf-8"))
    alta = em_alta()
    pesos = json.loads(Path("docs/pesos.json").read_text(encoding="utf-8")) if Path("docs/pesos.json").exists() else {}
    radar = []
    for t in banco:
        l, s = leituras(t["artigo"], t["busca"]), sugestoes(t["busca"])
        dias = faltam(t.get("data"))
        nota = (min(40, 20 * math.log10(max(l[0], 100) / 100)) + max(-5, min(15, l[1] / 5))) if l else 5
        # "youtube": procura no YouTube lida no Google Trends (ET de Varginha = 100). Sem leitura, valor neutro.
        nota += min(10, len(s)) + min(35, 14 * math.log10(max(t.get("youtube", 5), 1)))
        motivos = [f"{l[0]:,} leituras no mês".replace(",", ".")] if l else []
        p = pesos.get(t["categoria"], 0)  # o que o canal aprendeu com os próprios números
        nota += p
        if p >= 3:
            motivos.append("assunto que rende no canal")
        if t.get("youtube", 0) >= 40:
            motivos.append("muito buscado no YouTube")
        if l and l[1] >= 20:
            motivos.append(f"subiu {l[1]}% nesta semana")
        if dias is not None and dias <= 30:
            nota += 15
            motivos.append(f"aniversário em {dias} dias" if dias > 1 else "aniversário agora")
        if any(t["busca"].lower() in a.lower() for a in alta):
            nota += 20
            motivos.append("em alta no Brasil hoje")
        radar.append({"nome": t["nome"], "nota": max(0, min(100, round(nota))), "motivos": motivos, "buscas": s[:6], "resumo": t["resumo"], "categoria": t["categoria"]} | ({"cuidado": t["cuidado"]} if "cuidado" in t else {}))
        time.sleep(.3)
    medidos = sum(bool(r["motivos"]) for r in radar)
    print(f"{len(radar)} temas, {medidos} com leitura, {sum(bool(r['buscas']) for r in radar)} com sugestão de busca, {len(alta)} assuntos em alta")
    if medidos < len(radar) / 3:
        raise SystemExit("Poucos dados hoje. A fila ficou como estava.")
    radar.sort(key=lambda r: -r["nota"])
    notas = {r["nome"]: r for r in radar}
    livre = lambda t: t["curto"] == t["longo"] == "na fila"
    fixos, soltos, nomes = [t for t in fila if not livre(t)], [t for t in fila if livre(t)], {t["nome"] for t in fila}
    for r in radar:  # mantém sempre 10 temas esperando
        if len(soltos) >= 10:
            break
        if r["nome"] not in nomes:
            soltos.append({"nome": r["nome"], "resumo": r["resumo"], "curto": "na fila", "longo": "na fila"} | ({"cuidado": r["cuidado"]} if "cuidado" in r else {}))
    for t in fixos + soltos:
        if t["nome"] in notas:
            t["nota"] = notas[t["nome"]]["nota"]
    soltos.sort(key=lambda t: (-t.get("escolhido", 0), -t.get("nota", 0)))
    Path("docs/temas.json").write_text(json.dumps(fixos + soltos, ensure_ascii=False, indent=1), encoding="utf-8")
    Path("docs/radar.json").write_text(json.dumps({"quando": datetime.now(ZoneInfo("America/Sao_Paulo")).isoformat(timespec="minutes"), "temas": radar, "alta": alta[:10]}, ensure_ascii=False, indent=1), encoding="utf-8")
    for r in radar:
        print(r["nota"], r["nome"], "|", "; ".join(r["motivos"]) or "SEM ARTIGO")
