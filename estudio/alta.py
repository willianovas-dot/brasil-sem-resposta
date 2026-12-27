"""Assuntos em alta no Brasil, lidos junto com os números. Só leitura e só fontes oficiais.
Google Trends do Brasil a cada leitura; vídeos em alta do nosso assunto no YouTube a cada 6 horas (essa busca é cara na cota). Grava alta.json na pasta DADOS."""
import json, os, re, unicodedata
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
from radar import baixa

SP, ARQ = ZoneInfo("America/Sao_Paulo"), Path(os.environ.get("DADOS", "docs")) / "alta.json"
HT = "{https://trends.google.com/trending/rss}"
NICHO = 'mistério|ovni|extraterrestre|"lenda urbana"|"caso real"|"história do brasil"|folclore'
norma = lambda s: re.sub(r"[^a-z0-9 ]", " ", "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c)))
SINAIS = "misterio misterios misterioso misteriosa ovni ovnis ufo alienigena alienigenas extraterrestre extraterrestres lenda lendas folclore assombrado assombrada fantasma fantasmas sobrenatural desaparecido desaparecida desaparecimento sumiu tesouro naufragio arqueologia arqueologo arqueologos fossil dinossauro eclipse meteoro meteorito cometa caverna piramide mumia segredo segredos inexplicavel lobisomem chupacabra saci curupira".split()
FORA = "presidente governo ministro ministra deputado senador eleicao eleicoes partido guerra trump lula bolsonaro stf congresso prefeito governador".split()  # política atual não entra no canal
JOGO = re.compile(r"\b(x|vs|nba|nfl|futebol|placar|escalacao)\b")


def buscas(x):  # "2000+" vira 2000, "20 mil+" vira 20000
    n = re.sub(r"[^\d]", "", x or "")
    return int(n or 0) * (1000 if re.search(r"mil|k", x or "", re.I) else 1)


def trends(antes, agora, banco):
    d = baixa("https://trends.google.com/trending/rss?geo=BR")
    if not d:
        return None
    desde, saida = {i["nome"]: i["desde"] for i in antes}, []
    for i in ET.fromstring(d).iter("item"):
        nome = (i.findtext("title") or "").strip()
        n = i.find(HT + "news_item")
        noticia = (n.findtext(HT + "news_item_title") or "").strip() if n is not None else ""
        link = (n.findtext(HT + "news_item_url") or "").strip() if n is not None else ""
        tudo = f" {norma(nome + ' ' + noticia)} "
        pol = any(f" {w} " in tudo for w in FORA)
        if JOGO.search(tudo) and "gta" not in tudo:  # placar de esporte não vira história
            continue
        tema = None if pol else next((b["nome"] for b in banco if f" {norma(b['busca'])} " in tudo), None)
        sinal = None if pol else next((s for s in SINAIS if f" {s} " in tudo), None)
        saida.append({"nome": nome, "buscas": buscas(i.findtext(HT + "approx_traffic")), "noticia": noticia[:160], "link": link if link.startswith("https://") else "", "desde": desde.get(nome, agora), "combina": 2 if tema else 1 if sinal else 0} | ({"tema": tema} if tema else {}))
    return sorted(saida, key=lambda x: (-x["combina"], -x["buscas"]))[:20]


def nicho():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    cred = Credentials.from_authorized_user_info(json.loads(os.environ["YT_TOKEN"]))
    cred.refresh(Request())
    yt, agora = build("youtube", "v3", credentials=cred, cache_discovery=False), datetime.now(ZoneInfo("UTC"))
    r = yt.search().list(part="id", type="video", order="viewCount", regionCode="BR", relevanceLanguage="pt", q=NICHO, maxResults=50, publishedAfter=f"{agora - timedelta(days=3):%Y-%m-%dT%H:%M:%SZ}").execute()
    ids = [i["id"]["videoId"] for i in r["items"]]
    saida = []
    for v in yt.videos().list(part="snippet,statistics", id=",".join(ids)).execute()["items"] if ids else []:
        s = v["snippet"]
        if not set(norma(s["title"] + " " + " ".join(s.get("tags", [])[:12])).split()) & set(SINAIS):
            continue
        if not (s.get("defaultAudioLanguage") or s.get("defaultLanguage") or "pt").startswith("pt"):
            continue
        horas = max(1, (agora - datetime.fromisoformat(s["publishedAt"].replace("Z", "+00:00"))).total_seconds() / 3600)
        n = int(v["statistics"].get("viewCount", 0))
        saida.append({"titulo": s["title"], "canal": s["channelTitle"], "visualizacoes": n, "por_hora": round(n / horas), "horas": round(horas), "link": f"https://youtu.be/{v['id']}"})
    return sorted(saida, key=lambda x: -x["por_hora"])[:12]


if __name__ == "__main__":
    velho = json.loads(ARQ.read_text(encoding="utf-8")) if ARQ.exists() else {}
    agora = datetime.now(SP).isoformat(timespec="minutes")
    d = velho | {"quando": agora}
    t = trends(velho.get("alta", []), agora, json.loads(Path("estudio/banco-de-temas.json").read_text(encoding="utf-8")))
    if t is not None:
        d["alta"] = t
    else:
        d["quando"] = velho.get("quando", agora)
    if not velho.get("nicho_quando") or datetime.fromisoformat(agora) - datetime.fromisoformat(velho["nicho_quando"]) >= timedelta(hours=6) or not velho.get("nicho") or velho.get("v") != 2:
        try:
            d |= {"nicho": nicho(), "nicho_quando": agora, "v": 2}
        except Exception as e:
            print("nicho:", type(e).__name__, str(e)[:200])
    ARQ.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(d.get("alta", [])), "assuntos em alta;", len(d.get("nicho", [])), "vídeos do nosso assunto")
