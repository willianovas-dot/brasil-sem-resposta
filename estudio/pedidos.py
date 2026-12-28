"""Atende todos os pedidos abertos do app, do mais antigo para o mais novo, numa execução só.
Assim nenhum pedido se perde: se dez chegarem juntos, a última execução atende os dez. Só valem os do dono do projeto."""
import json, os, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import aprovacao, espera
from app import atualiza, comando, escolhe, grava, le, situacao

R, DONO = os.environ["GITHUB_REPOSITORY"], int(os.environ["DONO"])
BOM = re.compile(r"^(Enviado para|Sem aprovação|O vídeo entrou|Já existe|O acesso|Canal errado|Esse horário|O YouTube recusou|A conexão caiu|Não achei|Título ou)")


def gh(*a, **campos):
    x = [v for k, w in campos.items() for v in ("-f", f"{k}={w}")]
    r = subprocess.run(["gh", "api", *a, *x], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr.strip()[:300])
    return json.loads(r.stdout) if r.stdout.strip() else None


def roda(*a, **amb):
    r = subprocess.run([sys.executable, *a], capture_output=True, text=True, env=os.environ | amb)
    print(r.stdout[-1500:], r.stderr[-1500:])
    return r.returncode, (r.stdout.strip() + ("\n" + r.stderr.strip() if r.returncode else "")).split("\n")  # o motivo do erro sai em stderr


def guarda(msg):
    subprocess.run("git add docs episodios agenda.json", shell=True, check=True)
    if subprocess.run("git diff --cached --quiet", shell=True).returncode:
        subprocess.run(["git", "commit", "-qm", msg], check=True)
        for _ in range(4):
            if not subprocess.run("git pull -q --rebase origin main && git push -q origin HEAD:main", shell=True).returncode:
                return
            subprocess.run("git rebase --abort", shell=True, capture_output=True)
        raise RuntimeError("não consegui guardar")


def envia(ep, run, quando):
    """Baixa a gravação aprovada e manda ao YouTube. Devolve (deu certo, mensagem)."""
    pasta = f"/tmp/pronto-{ep}-{run}"
    if not Path(pasta, "video.mp4").exists() and subprocess.run(["gh", "run", "download", run, "-R", R, "-n", f"video-{ep}", "-D", pasta]).returncode:
        return False, "Não achei a gravação desse vídeo. Peça para gravar de novo."
    cod, linhas = roda("estudio/publica.py", f"episodios/{ep}", f"{pasta}/video.mp4", "agendado", QUANDO=quando, RUN=str(run))
    return not cod, " ".join(l for l in linhas if BOM.match(l)) or ("Enviado." if not cod else "Deu erro. Veja no YouTube Studio antes de tentar de novo.")


def atende(i):
    try:
        p = comando(i["title"], (i["body"] or "").replace("\r", ""))
    except SystemExit as e:
        return str(e), True
    texto = {"TEXTO": i["body"] or ""}
    if p["acao"] == "aprovar":
        ep, run = p["ep"], p["gravacao"]
        try:
            escolhe(ep, i["body"] or "")
        except SystemExit as e:
            return str(e), True
        atualiza(ep)
        aprovacao.registra(ep, run, p["quando"], i["number"], next((x.get("video", "") for x in le("docs/prontos.json") if x["ep"] == ep), ""))
        guarda(f"Aprovação registrada: {ep}")
        if espera.fechado():  # já sei que o limite de hoje acabou: guarda direto
            return espera.poe(ep, run, p["quando"]), True
        ok, msg = envia(ep, run, p["quando"])
        if ok:
            subprocess.run([sys.executable, "estudio/app.py", "enviado", ep], check=True)
        elif espera.CHEIO in msg:
            msg = espera.poe(ep, run, p["quando"])
        return msg, True
    if p["acao"] == "tirar":
        try:
            espera.tira(p["ep"])
        except SystemExit as e:
            return str(e), True
        return "Pronto. O vídeo saiu da fila de envio e voltou para a lista de aprovar.", True
    if p["acao"] == "rejeitar":
        v = next(x for x in le("docs/prontos.json") if x["ep"] == p["ep"])
        grava("docs/rejeitados.json", [x for x in le("docs/rejeitados.json") if x["ep"] != p["ep"]] + [v | {"motivo": p["motivo"], "rejeitado": aprovacao.agora()}])
        grava("docs/prontos.json", [x for x in le("docs/prontos.json") if x["ep"] != p["ep"]])
        aprovacao.anula(p["ep"], "rejeitado pelo dono"); situacao(p["ep"], "rejeitado")
        return "Vídeo rejeitado e guardado com o motivo. Ele não vai ao ar.", True
    if p["acao"] == "voltar":
        v = next((x for x in le("docs/rejeitados.json") if x["ep"] == p["ep"]), None) or next((x for x in le("docs/prontos.json") if x["ep"] == p["ep"] and x.get("correcao")), None)
        if not v:
            return "Esse vídeo não está rejeitado nem em correção.", True
        grava("docs/rejeitados.json", [x for x in le("docs/rejeitados.json") if x["ep"] != p["ep"]])
        grava("docs/prontos.json", [x for x in le("docs/prontos.json") if x["ep"] != p["ep"]] + [{k: w for k, w in v.items() if k not in ("motivo", "rejeitado", "correcao")}])
        atualiza(p["ep"]); situacao(p["ep"], "esperando aprovação")
        return "Pronto. O vídeo voltou para a lista de aprovar.", True
    if p["acao"] == "capa":
        cod, linhas = roda("estudio/capa.py", p["ep"], PEDIDO=str(i["number"]))
        return linhas[-1] or "Deu erro. A capa não mudou.", True
    if p["acao"] == "guardar" and p["ep"]:
        if any(x["ep"] == p["ep"] for x in espera.lista()):
            espera.tira(p["ep"])
        aprovacao.anula(p["ep"], "o dono pediu correção")
        grava("docs/prontos.json", [x | {"correcao": aprovacao.agora()} if x["ep"] == p["ep"] else x for x in le("docs/prontos.json")])
    if p["acao"] == "canal":
        _, linhas = roda("estudio/canal.py", p["modo"], p["alvo"], GITHUB_OUTPUT="", **texto)
        roda("estudio/seo.py")
        return linhas[-1] or "Deu erro. Tente de novo.", True
    if p["acao"] == "ler":
        gh("-X", "POST", f"repos/{R}/actions/workflows/numeros.yml/dispatches", ref="main")
    if p["acao"] == "medir":
        gh("-X", "POST", f"repos/{R}/actions/workflows/radar.yml/dispatches", ref="main")
    return p["resposta"], p["acao"] != "guardar"


def main():
    feitos = set()
    for _ in range(5):  # olha de novo no fim: pode ter chegado mais algum
        abertos = [i for i in gh(f"repos/{R}/issues?state=open&sort=created&direction=asc&per_page=100") if i["user"]["id"] == DONO and "pull_request" not in i and not i["comments"] and i["number"] not in feitos]
        if not abertos:
            break
        vistos = {}
        for i in abertos:
            feitos.add(i["number"])
            chave = (i["title"].strip(), (i["body"] or "").strip())
            if chave in vistos:
                msg, fecha = f"Pedido repetido. Já atendi no número {vistos[chave]}.", True
            else:
                vistos[chave] = i["number"]
                try:
                    msg, fecha = atende(i)
                    guarda(f"Pedido do app: {i['title'][:60]}")
                except Exception as e:
                    print("erro:", e)
                    msg, fecha = "Deu erro. Confira a Agenda antes de tentar de novo.", True
            print(i["number"], i["title"], "->", msg)
            gh(f"repos/{R}/issues/{i['number']}/comments", body=msg)
            if fecha:
                gh("-X", "PATCH", f"repos/{R}/issues/{i['number']}", state="closed")
    for x in le("docs/prontos.json"):  # mudou título, descrição ou capa: o app passa a mostrar o que vale agora
        if x.get("lacre") != aprovacao.lacre(x["ep"]):
            atualiza(x["ep"])
    guarda("Lista de aprovar em dia")
    espera.tenta(envia, guarda)


if __name__ == "__main__":
    main()
