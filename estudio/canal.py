"""Mexe no canal só quando o dono pede pelo app. A chave precisa da permissão youtube.force-ssl.
titulo EP          troca o título (o novo vem em TEXTO) e não muda mais nada no vídeo
responder ID       responde um comentário (a resposta vem em TEXTO)
playlists          cria as playlists por assunto e põe nelas os vídeos já publicados
comentarios        só lê os comentários sem resposta e guarda, sem nome de ninguém, em docs/comentarios.json"""
import json, os, re, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

SP, ARQ = ZoneInfo("America/Sao_Paulo"), Path("docs/comentarios.json")
le = lambda a, v=None: json.loads(Path(a).read_text(encoding="utf-8")) if Path(a).exists() else v
grava = lambda a, x: Path(a).write_text(json.dumps(x, ensure_ascii=False, indent=1), encoding="utf-8")
PLAYLISTS = {"ovni": ("OVNIs do Brasil: casos reais", "Discos voadores, luzes no céu e as investigações de verdade, em desenho animado."),
             "lenda": ("Lendas do Brasil", "As histórias que assustaram o país, e de onde elas vieram."),
             "tragédia": ("Tragédias que marcaram o Brasil", "O que aconteceu, contado com respeito e com fontes."),
             "crime": ("Crimes sem resposta", "Roubos e golpes reais que ninguém explicou até o fim."),
             "lugar misterioso": ("Lugares misteriosos do Brasil", "Ilhas, cidades e pedras que guardam histórias.")}
idv = lambda v: v["link"].split("?")[0].rstrip("/").split("/")[-1]


def categorias():
    cat, r = {b["nome"]: b["categoria"] for b in le("estudio/banco-de-temas.json", [])}, {}
    for t in le("docs/temas.json", []):
        for p in re.split(r",\s*", t.get("pasta", "")):
            if p:
                r[p] = cat.get(t["nome"], "lugar misterioso")
    return r


def titulo(yt, ep, novo):
    novo = novo.strip().split("\n")[0].strip()
    if not 10 <= len(novo) <= 100 or re.search(r"[<>]", novo):
        raise SystemExit("O título precisa ter de 10 a 100 letras, sem < nem >.")
    lista = le("docs/videos.json", [])
    v = next((v for v in lista if v.get("ep") == ep), None)
    if not v:
        raise SystemExit("Esse vídeo ainda não está no canal.")
    if v["tipo"] == "curto" and "#shorts" not in novo and len(novo) <= 92:
        novo += " #shorts"
    itens = yt.videos().list(part="snippet", id=idv(v)).execute()["items"]
    if not itens:
        raise SystemExit("Não achei esse vídeo no canal.")
    s = {k: x for k, x in itens[0]["snippet"].items() if k in ("title", "description", "tags", "categoryId", "defaultLanguage", "defaultAudioLanguage")} | {"title": novo}
    yt.videos().update(part="snippet", body={"id": idv(v), "snippet": s}).execute()
    v["titulo"] = novo.replace(" #shorts", "")
    grava("docs/videos.json", lista)
    p = f"episodios/{ep}/publicar.json"
    if d := le(p):
        grava(p, d | {"titulo": novo})
    return f"Título trocado: {novo}"


def responder(yt, cid, texto):
    texto = texto.strip()
    if not 1 <= len(texto) <= 1000:
        raise SystemExit("Escreva uma resposta de até 1000 letras.")
    d = le(ARQ, {"itens": []})
    if not any(c["id"] == cid for c in d["itens"]):
        raise SystemExit("Esse comentário já foi respondido ou saiu da lista.")
    yt.comments().insert(part="snippet", body={"snippet": {"parentId": cid, "textOriginal": texto}}).execute()
    d["itens"] = [c for c in d["itens"] if c["id"] != cid]
    grava(ARQ, d)
    return "Resposta enviada no YouTube."


def playlists(yt):
    from googleapiclient.errors import HttpError
    cats, agora, novos, criadas = categorias(), datetime.now(SP), 0, 0
    minhas = {i["snippet"]["title"]: i["id"] for i in yt.playlists().list(part="snippet", mine=True, maxResults=50).execute()["items"]}
    for c, (nome, desc) in PLAYLISTS.items():
        vs = [idv(v) for v in le("docs/videos.json", []) if cats.get(v.get("ep")) == c and datetime.fromisoformat(v["quando"]) <= agora]
        if not vs:
            continue
        if nome not in minhas:
            minhas[nome] = yt.playlists().insert(part="snippet,status", body={"snippet": {"title": nome, "description": desc, "defaultLanguage": "pt-BR"}, "status": {"privacyStatus": "public"}}).execute()["id"]
            criadas += 1
            tem = set()
        else:
            tem, pag = set(), None
            while True:
                r = yt.playlistItems().list(part="contentDetails", playlistId=minhas[nome], maxResults=50, pageToken=pag).execute()
                tem |= {i["contentDetails"]["videoId"] for i in r["items"]}
                if not (pag := r.get("nextPageToken")):
                    break
        for i in vs:
            if i not in tem:
                try:
                    yt.playlistItems().insert(part="snippet", body={"snippet": {"playlistId": minhas[nome], "resourceId": {"kind": "youtube#video", "videoId": i}}}).execute()
                    novos += 1
                except HttpError as e:
                    print("não entrou:", i, e.reason)
    return f"Playlists arrumadas: {criadas} criadas e {novos} vídeos colocados."


def comentarios(yt):
    canal = yt.channels().list(part="id", mine=True).execute()["items"][0]["id"]
    antes = {c["id"]: c.get("resposta") for c in le(ARQ, {}).get("itens", [])}
    nomes, itens = {idv(v): v["titulo"] for v in le("docs/videos.json", [])}, []
    r = yt.commentThreads().list(part="snippet,replies", allThreadsRelatedToChannelId=canal, order="time", maxResults=100, textFormat="plainText").execute()
    meu = lambda c: c["snippet"].get("authorChannelId", {}).get("value") == canal
    for t in r["items"]:
        c = t["snippet"]["topLevelComment"]
        if meu(c) or any(meu(x) for x in t.get("replies", {}).get("comments", [])):
            continue
        itens.append({"id": c["id"], "video": nomes.get(t["snippet"].get("videoId"), ""), "texto": c["snippet"]["textOriginal" if "textOriginal" in c["snippet"] else "textDisplay"][:500], "quando": c["snippet"]["publishedAt"]} | ({"resposta": antes[c["id"]]} if antes.get(c["id"]) else {}))
    if le(ARQ, {}).get("itens") != itens[:30] or not le(ARQ, {}).get("pode"):  # só grava quando muda, para não encher o projeto
        grava(ARQ, {"quando": datetime.now(SP).isoformat(timespec="minutes"), "pode": True, "itens": itens[:30]})
    return f"{len(itens)} comentários esperando resposta."


def main():
    modo, alvo, texto = sys.argv[1], (sys.argv[2:] + [""])[0], os.environ.get("TEXTO", "").replace("\r", "")
    info = json.loads(os.environ["YT_TOKEN"])
    if not any(s.endswith("/youtube.force-ssl") for s in info.get("scopes") or []):
        if modo == "comentarios":
            grava(ARQ, le(ARQ, {"itens": []}) | {"pode": False})
        return "Falta a permissão nova na chave do YouTube. Rode o conectar_youtube.bat e troque o YT_TOKEN."
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
    cred = Credentials.from_authorized_user_info(info)
    cred.refresh(Request())
    yt = build("youtube", "v3", credentials=cred, cache_discovery=False)
    try:
        return {"titulo": lambda: titulo(yt, alvo, texto), "responder": lambda: responder(yt, alvo, texto), "playlists": lambda: playlists(yt), "comentarios": lambda: comentarios(yt)}[modo]()
    except HttpError as e:
        raise SystemExit(f"O YouTube recusou: {e.reason}")


if __name__ == "__main__":
    try:
        msg, ruim = main(), 0
    except SystemExit as e:
        msg, ruim = str(e), 1
    print(msg)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
            f.write("resposta=" + " ".join(msg.split()) + "\n")
    sys.exit(ruim)
