"""Lê os números do canal uma vez por dia e tira lições. Só leitura: não muda nada no YouTube.
Sempre: visualizações, curtidas e comentários. Com a permissão yt-analytics na chave: de onde o público vem, o que pesquisou, quanto assistiu e onde saiu.
Com o segredo SENHA_DO_APP, o arquivo que o app lê sai trancado (AES-GCM) e só abre com o login."""
import base64, json, math, os, re, statistics
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ABERTO, COFRE = Path("docs/numeros.json"), Path("docs/cofre.json")
USUARIO, VOLTAS, SP = "william", 600_000, ZoneInfo("America/Sao_Paulo")
b64, de64 = lambda b: base64.b64encode(b).decode(), base64.b64decode
FONTES = {"SHORTS": "Feed dos Shorts", "YT_SEARCH": "Pesquisa do YouTube", "SUBSCRIBER": "Página inicial e inscrições", "RELATED_VIDEO": "Vídeos sugeridos", "YT_CHANNEL": "Página do canal", "EXT_URL": "Sites e aplicativos de fora", "NO_LINK_OTHER": "Direto ou desconhecido", "YT_OTHER_PAGE": "Outras páginas do YouTube", "PLAYLIST": "Playlists", "NOTIFICATION": "Notificações", "END_SCREEN": "Tela final", "HASHTAGS": "Hashtags"}


def chave(senha, sal):
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return PBKDF2HMAC(hashes.SHA256(), 32, sal + USUARIO.encode(), VOLTAS).derive(senha.encode())


def abre(senha):
    from cryptography.exceptions import InvalidTag
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    if senha and COFRE.exists():
        c = json.loads(COFRE.read_text())
        try:
            return json.loads(AESGCM(chave(senha, de64(c["sal"]))).decrypt(de64(c["iv"]), de64(c["dados"]), None)), de64(c["sal"])
        except InvalidTag:
            print("A senha mudou. O histórico recomeça hoje.")
    return (json.loads(ABERTO.read_text(encoding="utf-8")) if ABERTO.exists() else {}), os.urandom(16)


def guarda(d, senha, sal):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    if senha:
        iv = os.urandom(12)
        COFRE.write_text(json.dumps({"sal": b64(sal), "iv": b64(iv), "voltas": VOLTAS, "dados": b64(AESGCM(chave(senha, sal)).encrypt(iv, json.dumps(d, ensure_ascii=False).encode(), None))}))
        ABERTO.unlink(missing_ok=True)
    else:  # sem senha, só o que já é público no próprio YouTube
        publico = {"quando": d["quando"], "completo": False, "videos": [{k: v[k] for k in ("id", "ep", "titulo", "tipo", "quando", "visualizacoes", "curtidas", "comentarios", "ontem") if k in v} for v in d["videos"]],
                   "historico": [{"dia": h["dia"], "videos": {i: x[:3] for i, x in h["videos"].items()}} for h in d["historico"]], "licoes": d["licoes"]}
        ABERTO.write_text(json.dumps(publico, ensure_ascii=False, indent=1), encoding="utf-8")


def analytics(yt2, vid, inicio, fim):
    def q(m, d=None, **k):
        r = yt2.reports().query(ids="channel==MINE", startDate=inicio, endDate=fim, metrics=m, filters=";".join([f"video=={vid}"] + k.pop("f", [])), **({"dimensions": d} if d else {}), **k).execute()
        return r.get("rows") or []
    x = {}
    if r := q("averageViewDuration,averageViewPercentage,shares,subscribersGained"):
        x |= dict(zip(("segundos", "porcento", "compartilhou", "inscritos"), r[0]))
    x["origens"] = [[FONTES.get(a, a.replace("_", " ").capitalize()), n] for a, n in q("views", "insightTrafficSourceType", sort="-views")][:6]
    x["pesquisas"] = [a for a, _ in q("views", "insightTrafficSourceDetail", sort="-views", maxResults=10, f=["insightTrafficSourceType==YT_SEARCH"])]
    curva = [[float(a), float(b)] for a, b in q("audienceWatchRatio", "elapsedVideoTimeRatio")]
    if len(curva) > 20:
        x["curva"] = [round(b, 2) for _, b in curva[::4]]
        passos = [(curva[i][1] - curva[i + 5][1], curva[i][0]) for i in range(len(curva) - 5)]
        x["maior_queda"] = round(max(passos)[1], 2)
    return x


def aprende(videos, agora):
    """Compara só vídeos do mesmo tipo e com 2 dias ou mais no ar. Com poucos vídeos, diz que ainda é cedo."""
    licoes, pesos = [], {}
    fila = json.loads(Path("docs/temas.json").read_text(encoding="utf-8"))
    cat = {b["nome"]: b["categoria"] for b in json.loads(Path("estudio/banco-de-temas.json").read_text(encoding="utf-8"))}
    pasta = {}
    for t in fila:
        for p in re.split(r",\s*", t.get("pasta", "")):
            f = Path(f"episodios/{p}/publicar.json")
            if p and f.exists():
                pasta[json.loads(f.read_text(encoding="utf-8"))["titulo"].replace(" #shorts", "")] = cat.get(t["nome"])
    maduros = [v for v in videos if agora - datetime.fromisoformat(v["quando"]) >= timedelta(days=2)]
    por_cat = {}
    for tipo, nome in (("curto", "Shorts"), ("longo", "vídeos longos")):
        g = [v for v in maduros if v["tipo"] == tipo]
        if len(g) < 4:
            licoes.append(f"{nome[0].upper() + nome[1:]}: ainda é cedo para concluir. Preciso de 4 vídeos com 2 dias no ar e tenho {len(g)}.")
            continue
        dias = lambda v: min(14, max(2, (agora - datetime.fromisoformat(v["quando"])).days))
        ritmo = {v["id"]: v["visualizacoes"] / dias(v) for v in g}
        meio = max(statistics.median(ritmo.values()), 1)
        g.sort(key=lambda v: -ritmo[v["id"]])
        licoes.append(f"{nome[0].upper() + nome[1:]}: o que mais rende é “{g[0]['titulo']}”. O que menos rende é “{g[-1]['titulo']}”.")
        for v in g:
            if c := pasta.get(v["titulo"]):
                por_cat.setdefault(c, []).append(math.log2(max(ritmo[v["id"]], .5) / meio))
        com = [v for v in g if v.get("porcento")]
        if len(com) >= 4:
            m = max(com, key=lambda v: v["porcento"])
            licoes.append(f"{nome[0].upper() + nome[1:]}: quem mais segura o público é “{m['titulo']}”. Repetir o jeito de começar e o ritmo dele.")
            cedo = [v for v in com if v.get("maior_queda", 1) < .1]
            if len(cedo) * 2 > len(com):
                licoes.append(f"{nome[0].upper() + nome[1:]}: na maioria, a maior perda de gente é logo no começo. Começar mais rápido.")
        busca = [v["titulo"] for v in g if (o := v.get("origens")) and o[0][0] == "Pesquisa do YouTube"]
        if busca:
            licoes.append(f"Achado principalmente pela pesquisa: “{busca[0]}”. Vale fazer mais temas parecidos.")
    for c, x in por_cat.items():
        if len(x) >= 2:
            pesos[c] = round(max(-10, min(10, 6 * sum(x) / len(x) * len(x) / (len(x) + 2))))
    bons = [c for c, p in pesos.items() if p >= 3]
    if bons:
        licoes.append("Assuntos que estão rendendo mais e sobem na fila: " + ", ".join(bons) + ".")
    return licoes, pesos


def main():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
    senha, curta = os.environ.get("SENHA_DO_APP", "").strip(), False
    if 0 < len(senha) < 12:
        if COFRE.exists():  # não abre o que já estava trancado
            raise SystemExit("A SENHA_DO_APP precisa ter 12 letras ou mais.")
        senha, curta = "", True
    info = json.loads(os.environ["YT_TOKEN"])
    cred = Credentials.from_authorized_user_info(info)
    cred.refresh(Request())
    yt, agora = build("youtube", "v3", credentials=cred, cache_discovery=False), datetime.now(SP)
    lista = {v["link"].split("?")[0].rstrip("/").split("/")[-1]: v for v in json.loads(Path("docs/videos.json").read_text(encoding="utf-8")) if datetime.fromisoformat(v["quando"]) <= agora}
    antigo, sal = abre(senha)
    ids, stats = list(lista), {}
    for n in range(0, len(ids), 50):
        stats |= {i["id"]: i["statistics"] for i in yt.videos().list(part="statistics", id=",".join(ids[n:n + 50])).execute()["items"]}
    pode = any("yt-analytics" in s for s in info.get("scopes") or [])
    yt2, hoje, videos = build("youtubeAnalytics", "v2", credentials=cred, cache_discovery=False) if pode else None, f"{agora:%Y-%m-%d}", []
    hist = [h for h in antigo.get("historico", []) if h["dia"] != hoje][-89:]
    aviso = "" if pode else "Falta a permissão nova na chave do YouTube."
    if curta:
        print("A SENHA_DO_APP precisa ter 12 letras ou mais. O login ainda não foi ligado.")
    for i, s in stats.items():
        v = lista[i] | {"id": i, "visualizacoes": int(s.get("viewCount", 0)), "curtidas": int(s.get("likeCount", 0)), "comentarios": int(s.get("commentCount", 0))}
        if hist and i in hist[-1]["videos"]:
            v["ontem"] = hist[-1]["videos"][i][0]
        if yt2:
            try:
                v |= analytics(yt2, i, v["quando"][:10], hoje)
            except HttpError as e:
                aviso = "O YouTube não deixou ler os detalhes. Confira se a YouTube Analytics API está ativada."
                print("Analytics:", e.reason)
                yt2 = None
        videos.append(v)
    hist.append({"dia": hoje, "videos": {v["id"]: [v["visualizacoes"], v["curtidas"], v["comentarios"]] for v in videos}})
    licoes, pesos = aprende(videos, agora)
    guarda({"quando": agora.isoformat(timespec="minutes"), "completo": bool(yt2), "aviso": aviso, "videos": sorted(videos, key=lambda v: -v["visualizacoes"]), "historico": hist, "licoes": licoes}, senha, sal)
    Path("docs/pesos.json").write_text(json.dumps(pesos, ensure_ascii=False), encoding="utf-8")
    Path("LICOES.md").write_text("# Lições tiradas dos números\n\nEscrito sozinho todo dia por `estudio/numeros.py`. Leia antes de escrever um roteiro novo.\n\n" + "".join(f"- {l}\n" for l in licoes), encoding="utf-8")
    print(f"{len(videos)} vídeos lidos. Detalhes: {'sim' if yt2 else 'não'}. Trancado com senha: {'sim' if senha else 'não'}. {aviso}")


if __name__ == "__main__":
    main()
