"""Fila de envio: vídeos que o William já aprovou e o YouTube ainda não aceitou (limite de envios do dia).
Ficam em docs/espera.json, com o título e o horário escolhidos. O sistema tenta de novo de hora em hora e envia sozinho."""
import json, re
from datetime import datetime, timedelta
import aprovacao
from app import FUSO, atualiza, base, grava, le, situacao

ARQ, PAUSA = "docs/espera.json", timedelta(minutes=60)
CHEIO = "limite de envios por dia"
agora = lambda: datetime.now(FUSO)
hora = lambda t: datetime.fromisoformat(t).replace(tzinfo=FUSO)
dia = lambda t: f"{hora(t):%d/%m às %H:%M}"


def lista():
    return le(ARQ) or []


def fechado():
    """O YouTube recusou há menos de uma hora: não adianta tentar agora."""
    return any(x.get("tentou") and agora() - datetime.fromisoformat(x["tentou"]) < PAUSA for x in lista() if not x.get("problema"))


def poe(ep, run, quando):
    """Tira da lista de aprovar e guarda na fila de envio."""
    v = next(x for x in le("docs/prontos.json") if x["ep"] == ep and str(x["gravacao"]) == str(run))
    velho = [x.get("tentou") for x in lista() if x.get("tentou")]
    grava(ARQ, [x for x in lista() if x["ep"] != ep] + [v | {"para": quando, "aprovado": agora().isoformat(timespec="seconds"), "tentou": max(velho) if velho else agora().isoformat(timespec="seconds")}])
    grava("docs/prontos.json", [x for x in le("docs/prontos.json") if x["ep"] != ep])
    situacao(ep, "aprovado, esperando o YouTube")
    q = f" para {dia(quando)}" if quando != "livre" else ""
    return f"Guardado na fila de envio{q}. O YouTube chegou ao limite de hoje, e eu envio sozinho quando ele liberar. Não precisa aprovar de novo."


def tira(ep, volta=True):
    v = next((x for x in lista() if x["ep"] == ep), None)
    if not v:
        raise SystemExit("Esse vídeo não está na fila de envio. Atualize o app.")
    grava(ARQ, [x for x in lista() if x["ep"] != ep])
    if volta:
        aprovacao.anula(ep, "saiu da fila de envio")
        grava("docs/prontos.json", [x for x in le("docs/prontos.json") if x["ep"] != ep] + [{k: w for k, w in v.items() if k not in ("para", "aprovado", "tentou", "problema")}])
        atualiza(ep)
        situacao(ep, "esperando aprovação")


def muda(ep, **k):
    grava(ARQ, [x | k if x["ep"] == ep else x for x in lista()])


def tenta(envia, guarda):
    """envia(ep, run, quando) devolve (deu_certo, mensagem). Para no primeiro limite. Quem vai ao ar antes sai antes."""
    if fechado():
        return
    for x in sorted((x for x in lista() if not x.get("problema")), key=lambda x: "9" if x["para"] == "livre" else x["para"]):
        ep, q = x["ep"], x["para"]
        if q != "livre" and hora(q) < agora() + timedelta(minutes=10):
            q = "livre"  # o horário passou enquanto esperava: usa a próxima vaga da agenda
        ok, msg = envia(ep, str(x["gravacao"]), q)
        if not ok and q != "livre" and msg.startswith("Esse horário"):
            ok, msg = envia(ep, str(x["gravacao"]), "livre")
        print("fila:", ep, "->", msg)
        if ok:
            tira(ep, volta=False)
            situacao(ep, "agendado")
            guarda(f"Fila de envio: {ep} enviado")
            continue
        if CHEIO in msg:
            t = agora().isoformat(timespec="seconds")
            grava(ARQ, [y | {"tentou": t} for y in lista()])
            guarda("Fila de envio: o YouTube ainda não liberou")
            return
        if msg.startswith(aprovacao.NAO) and "confirmar no GitHub" not in msg:  # mudou depois do "sim": volta para o dono aprovar de novo
            tira(ep)
            guarda(f"Fila de envio: {ep} precisa de aprovação nova")
            continue
        muda(ep, problema=re.sub(r"\s+", " ", msg)[:200])  # não insiste: pode ter entrado pela metade
        guarda(f"Fila de envio: {ep} com problema")
