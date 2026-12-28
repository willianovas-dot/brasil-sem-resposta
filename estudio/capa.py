"""Coloca a capa num vídeo longo que já está no canal. Uso: python estudio/capa.py NOME-DO-EPISODIO   (PEDIDO = número do pedido "capa NOME" aberto pelo dono)"""
import json, os, sys
from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

sys.path.insert(0, str(Path(__file__).parent))
import aprovacao
if not aprovacao.dono_pediu(os.environ.get("PEDIDO", ""), f"capa {sys.argv[1]}"):
    raise SystemExit("Sem o pedido do dono no app, a capa não muda.")
ep = Path("episodios") / sys.argv[1]
titulo = json.loads((ep / "publicar.json").read_text(encoding="utf-8"))["titulo"].replace(" #shorts", "")
video = next((v for v in json.loads(Path("docs/videos.json").read_text(encoding="utf-8")) if v["titulo"] == titulo), None)
if not video:
    raise SystemExit("Esse vídeo ainda não foi enviado.")
cred = Credentials.from_authorized_user_info(json.loads(os.environ["YT_TOKEN"]))
cred.refresh(Request())
try:
    build("youtube", "v3", credentials=cred, cache_discovery=False).thumbnails().set(videoId=video["link"].rstrip("/").split("/")[-1], media_body=MediaFileUpload(str(ep / "capa.jpg"), mimetype="image/jpeg")).execute()
except HttpError as e:
    raise SystemExit(f"A capa não entrou: {e.reason}")
print("Capa colocada em:", titulo)
