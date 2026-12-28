"""Aprovação lacrada: nenhum vídeo vai ao YouTube sem o "sim" do dono, dado no app e registrado aqui.
Cada aprovação guarda um lacre feito do título, da descrição, das tags, do tipo e da capa, mais o número da gravação e a impressão digital do vídeo.
Mudou qualquer uma dessas coisas, o lacre não bate e o vídeo precisa de aprovação nova. O registro fica em docs/aprovacoes.json e nunca é apagado."""
import hashlib, json, os, re, subprocess
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ARQ, FUSO = Path("docs/aprovacoes.json"), ZoneInfo("America/Sao_Paulo")
NAO = "Sem aprovação válida"
agora = lambda: datetime.now(FUSO).isoformat(timespec="seconds")
digital = lambda arq: hashlib.sha256(Path(arq).read_bytes()).hexdigest()


def lista():
    return json.loads(ARQ.read_text(encoding="utf-8")) if ARQ.exists() else []


def grava(x):
    ARQ.write_text(json.dumps(x, ensure_ascii=False, indent=1), encoding="utf-8")


def lacre(ep):
    d, capa = json.loads(Path(f"episodios/{ep}/publicar.json").read_text(encoding="utf-8")), Path(f"episodios/{ep}/capa.jpg")
    partes = [d["titulo"], d["descricao"], d["tags"], d.get("tipo", "curto"), digital(capa) if capa.exists() else ""]
    return hashlib.sha256(json.dumps(partes, ensure_ascii=False).encode()).hexdigest()[:32]


def dono_pediu(numero, comeco):
    """Confere no GitHub se o pedido existe, foi aberto pelo próprio dono (não por um robô ou aplicativo) e diz o que deveria dizer."""
    R, DONO = os.environ.get("GITHUB_REPOSITORY", ""), os.environ.get("DONO", "")
    if not (R and DONO and re.fullmatch(r"\d+", str(numero))):
        return False
    r = subprocess.run(["gh", "api", f"repos/{R}/issues/{numero}"], capture_output=True, text=True)
    try:
        i = json.loads(r.stdout) if not r.returncode else {}
    except ValueError:
        i = {}
    return str(i.get("user", {}).get("id")) == DONO and not i.get("performed_via_github_app") and " ".join(i.get("title", "").split()).startswith(comeco)


def registra(ep, run, quando, pedido, video=""):
    """Só chame ao atender o pedido "aprovar" do dono."""
    x = [a | {"estado": "trocada", "fim": agora()} if a["ep"] == ep and a["estado"] == "valida" else a for a in lista()]
    d = json.loads(Path(f"episodios/{ep}/publicar.json").read_text(encoding="utf-8"))
    x.append({"ep": ep, "gravacao": int(run), "lacre": lacre(ep), "video": video, "titulo": d["titulo"], "horario": quando, "pedido": int(pedido), "aprovado": agora(), "estado": "valida"})
    grava(x)


def anula(ep, motivo):
    x, n = lista(), 0
    for a in x:
        if a["ep"] == ep and a["estado"] == "valida":
            a.update(estado="anulada", motivo=motivo, fim=agora()); n += 1
    if n:
        grava(x)
    return n


def confere(ep, run, video=None):
    """Barra o envio se não houver aprovação válida para exatamente este vídeo."""
    a = next((a for a in reversed(lista()) if a["ep"] == ep and a["estado"] == "valida"), None)
    if not a:
        raise SystemExit(f"{NAO}: o dono ainda não aprovou este vídeo no app. Nada foi enviado.")
    if str(a["gravacao"]) != str(run):
        raise SystemExit(f"{NAO}: a gravação mudou depois da aprovação. Nada foi enviado.")
    if a["lacre"] != lacre(ep):
        raise SystemExit(f"{NAO}: o título, a descrição, as tags ou a capa mudaram depois da aprovação. Nada foi enviado.")
    if video and a.get("video") and a["video"] != digital(video):
        raise SystemExit(f"{NAO}: o arquivo do vídeo não é o mesmo que foi aprovado. Nada foi enviado.")
    if not dono_pediu(a["pedido"], f"aprovar {ep} {run} "):
        raise SystemExit(f"{NAO}: não consegui confirmar no GitHub que o pedido foi feito pelo dono. Nada foi enviado.")
    return a


def usada(ep, run, link):
    x = lista()
    for a in x:
        if a["ep"] == ep and a["estado"] == "valida" and str(a["gravacao"]) == str(run):
            a.update(estado="enviada", link=link, fim=agora())
    grava(x)
