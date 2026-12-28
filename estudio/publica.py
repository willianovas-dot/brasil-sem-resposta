"""Envia um vídeo pronto ao YouTube. A chave vem do segredo YT_TOKEN e nunca é mostrada.
Uso: python estudio/publica.py episodios/NOME video.mp4 public|unlisted|private|agendado|teste   (RUN = número da gravação aprovada)
Todo envio, até o privado, exige aprovação registrada (estudio/aprovacao.py).
agendado: entra na próxima vaga livre de agenda.json e o próprio YouTube publica na hora.
teste: só mostra a vaga, sem enviar."""
import json, os, random, sys, time, unicodedata
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from pathlib import Path
from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload
sys.path.insert(0, str(Path(__file__).parent))
import aprovacao

CANAL = "brasil sem resposta"
ep, video, visivel = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
d = json.loads((ep / "publicar.json").read_text(encoding="utf-8"))
if len(d["titulo"]) > 100 or len(d["descricao"].encode()) > 5000 or any(c in d["titulo"] + d["descricao"] for c in "<>"):
    raise SystemExit("Título ou descrição fora das regras do YouTube.")
if visivel != "teste":  # regra que ninguém contorna: sem o "sim" do dono para exatamente este vídeo, nada sai daqui
    aprovacao.confere(ep.name, os.environ.get("RUN", ""), video)
try:
    info = json.loads(os.environ.get("YT_TOKEN", ""))
except ValueError:
    raise SystemExit("O segredo YT_TOKEN está vazio ou foi colado pela metade.")
if not isinstance(info, dict) or not {"client_id", "client_secret", "refresh_token"} <= info.keys():
    qual = "client_secret" if isinstance(info, dict) and {"installed", "web"} & info.keys() else "canal.json" if isinstance(info, dict) and "nome" in info else "outro arquivo"
    raise SystemExit(f"O segredo YT_TOKEN tem o conteúdo errado ({qual}). Precisa ser o do token.json.")
cred = Credentials.from_authorized_user_info(info)
try:
    cred.refresh(Request())
except RefreshError:
    raise SystemExit("O acesso ao YouTube venceu. Rode conectar_youtube.bat e troque o segredo YT_TOKEN.")
yt = build("youtube", "v3", credentials=cred, cache_discovery=False)
canal = yt.channels().list(part="snippet,contentDetails", mine=True).execute()["items"][0]
nome = canal["snippet"]["title"]
norma = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalnum() or c == " ").strip()
if norma(nome) != CANAL:
    raise SystemExit(f"Canal errado: {nome}. Nada foi enviado.")
try:
    enviados = yt.playlistItems().list(part="snippet", playlistId=canal["contentDetails"]["relatedPlaylists"]["uploads"], maxResults=50).execute()["items"]
except HttpError as e:
    if e.resp.status != 404:  # 404: canal ainda sem vídeos
        raise
    enviados = []
if visivel != "teste" and any(v["snippet"]["title"] == d["titulo"] for v in enviados):
    raise SystemExit("Já existe um vídeo com esse título no canal. Nada foi enviado.")


def proxima_vaga(agenda, tipo, ocupadas, agora):
    """Primeiro horário da agenda com 5 minutos de folga e sem outro vídeo marcado."""
    fuso = ZoneInfo(agenda["fuso"])
    dias = agenda.get("dias_" + tipo, range(7))  # 0 = segunda, 6 = domingo
    for n in range(120):
        dia = agora.astimezone(fuso).date() + timedelta(days=n)
        if dia.weekday() not in dias:
            continue
        for hora in sorted(agenda[tipo]):
            v = datetime.fromisoformat(f"{dia}T{hora}:00").replace(tzinfo=fuso)
            if v >= agora + timedelta(minutes=5) and v not in ocupadas:
                return v
    raise SystemExit("Não achei vaga na agenda.")


quando = None
if visivel in ("agendado", "teste"):
    ids = [v["snippet"]["resourceId"]["videoId"] for v in enviados]
    marcados = yt.videos().list(part="status", id=",".join(ids)).execute()["items"] if ids else []
    ocupadas = {datetime.fromisoformat(v["status"]["publishAt"].replace("Z", "+00:00")) for v in marcados if v["status"].get("publishAt")}
    agenda = json.loads(Path("agenda.json").read_text(encoding="utf-8"))
    escolhido = os.environ.get("QUANDO", "").strip()
    if escolhido and escolhido != "livre":
        quando = datetime.fromisoformat(escolhido).replace(tzinfo=ZoneInfo(agenda["fuso"]))
        if quando < datetime.now(ZoneInfo("UTC")) + timedelta(minutes=5) or quando in ocupadas:
            raise SystemExit("Esse horário já passou ou já tem outro vídeo. Nada foi enviado. Escolha outro no app.")
    else:
        fila = Path("docs/espera.json")  # horários prometidos a outros vídeos que esperam o YouTube
        ocupadas |= {datetime.fromisoformat(x["para"]).replace(tzinfo=ZoneInfo(agenda["fuso"])) for x in (json.loads(fila.read_text(encoding="utf-8")) if fila.exists() else []) if x["para"] != "livre" and x["ep"] != ep.name}
        quando = proxima_vaga(agenda, d.get("tipo", "curto"), ocupadas, datetime.now(ZoneInfo("UTC")))
    print(f"Vaga: {quando:%d/%m/%Y às %H:%M} (já marcados: {len(ocupadas)})")
    if visivel == "teste":
        raise SystemExit(0)
corpo = {"snippet": {"title": d["titulo"], "description": d["descricao"], "tags": d["tags"], "categoryId": "27", "defaultLanguage": "pt-BR", "defaultAudioLanguage": "pt-BR"},
         "status": {"privacyStatus": visivel, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False}}
if quando:
    corpo["status"] |= {"privacyStatus": "private", "publishAt": quando.isoformat()}
pedido = yt.videos().insert(part="snippet,status", body=corpo, media_body=MediaFileUpload(video, mimetype="video/mp4", chunksize=8 << 20, resumable=True))
r, falhas = None, 0
while r is None:
    try:
        _, r = pedido.next_chunk()
    except (HttpError, OSError) as e:
        if isinstance(e, HttpError) and e.resp.status < 500:
            if "exceeded the number of videos" in str(e):
                raise SystemExit("O YouTube recusou por hoje: o canal chegou ao limite de envios por dia. O vídeo continua no app. Aprove de novo daqui a 24 horas.")
            raise SystemExit(f"O YouTube recusou o envio: {e.reason}")
        falhas += 1
        if falhas > 6:
            raise SystemExit("A conexão caiu. Veja no YouTube Studio se o vídeo entrou antes de tentar de novo.")
        time.sleep(2 ** falhas + random.random())
aprovacao.usada(ep.name, os.environ["RUN"], f"https://youtu.be/{r['id']}")
capa = ep / "capa.jpg"
if capa.exists():
    try:
        yt.thumbnails().set(videoId=r["id"], media_body=MediaFileUpload(str(capa), mimetype="image/jpeg")).execute()
        print("Capa colocada")
    except HttpError as e:
        print(f"O vídeo entrou, mas a capa não ({e.reason}). Confirme o telefone em youtube.com/verify.")
print(f"Enviado para {nome} ({f'vai ao ar em {quando:%d/%m às %H:%M}' if quando else r['status']['privacyStatus']}): https://youtu.be/{r['id']}")
if visivel in ("agendado", "public"):
    arq = Path("docs/videos.json")
    lista = json.loads(arq.read_text(encoding="utf-8"))
    lista.append({"titulo": d["titulo"].replace(" #shorts", ""), "tipo": d.get("tipo", "curto"), "quando": (quando or datetime.now(ZoneInfo("America/Sao_Paulo"))).isoformat(timespec="seconds"), "link": f"https://youtu.be/{r['id']}", "ep": ep.name})
    arq.write_text(json.dumps(lista, ensure_ascii=False, indent=1), encoding="utf-8")
