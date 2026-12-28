"""Liga o app do celular ao estúdio.
pronto EP GRAVACAO TIPO SEGUNDOS LINK   vídeo gravado, esperando aprovação
enviado EP                              vídeo aprovado e enviado
comando                                 lê o pedido em TITULO e TEXTO e escreve o que fazer em GITHUB_OUTPUT"""
import json, os, re, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
sys.path.insert(0, str(Path(__file__).parent))
import aprovacao

FUSO = ZoneInfo("America/Sao_Paulo")
le = lambda a: json.loads(Path(a).read_text(encoding="utf-8")) if Path(a).exists() else []
grava = lambda a, x: Path(a).write_text(json.dumps(x, ensure_ascii=False, indent=1), encoding="utf-8")
base = lambda ep: re.sub(r"-longo$", "", ep)


def voz(ep):
    a = Path(f"episodios/{ep}/roteiro.json")
    return json.loads(a.read_text(encoding="utf-8")).get("voz", "") if a.exists() else ""


def atualiza(ep):
    """Põe na lista de aprovar o título, a descrição e o lacre que valem agora."""
    d = json.loads(Path(f"episodios/{ep}/publicar.json").read_text(encoding="utf-8"))
    grava("docs/prontos.json", [x | {"titulo": d["titulo"].replace(" #shorts", ""), "descricao": d["descricao"], "lacre": aprovacao.lacre(ep)} if x["ep"] == ep else x for x in le("docs/prontos.json")])


def situacao(ep, texto):
    d = json.loads(Path(f"episodios/{ep}/publicar.json").read_text(encoding="utf-8"))
    fila = le("docs/temas.json")
    for t in fila:
        if {ep, base(ep)} & set(re.split(r",\s*", t.get("pasta", ""))):
            t[d.get("tipo", "curto")] = texto
    grava("docs/temas.json", fila)


def escolhe(ep, texto):
    """Título escolhido na hora de aprovar. Só vale um dos que o app mostrou. Devolve o título trocado ou None."""
    m = re.search(r"^Título: (.+)$", texto.replace("\r", ""), re.M)
    arq = Path(f"episodios/{ep}/publicar.json")
    if not m or not arq.exists():
        return None
    novo, d = m.group(1).strip(), json.loads(arq.read_text(encoding="utf-8"))
    velho = d["titulo"].replace(" #shorts", "")
    opcoes = json.loads(Path("docs/titulos.json").read_text(encoding="utf-8")).get(ep, []) if Path("docs/titulos.json").exists() else []
    if novo == velho:
        return None
    if novo not in opcoes:
        raise SystemExit("Esse título não está entre as opções do app. Nada foi enviado.")
    grava(arq, d | {"titulo": novo + (" #shorts" if "#shorts" in d["titulo"] else "")})
    grava("docs/titulos.json", le("docs/titulos.json") | {ep: [velho if t == novo else t for t in opcoes]})
    grava("docs/prontos.json", [x | {"titulo": novo} if x["ep"] == ep else x for x in le("docs/prontos.json")])
    return novo


def comando(titulo, texto):
    p = titulo.strip().split()
    acao = p[0].lower() if p else ""
    if acao == "aprovar" and len(p) == 4:
        _, ep, run, quando = p
        if not re.fullmatch(r"[a-z0-9-]+", ep) or not re.fullmatch(r"\d+", run):
            raise SystemExit("Pedido escrito errado.")
        v = next((x for x in le("docs/prontos.json") if x["ep"] == ep and str(x["gravacao"]) == run), None)
        if not v:
            raise SystemExit("Esse vídeo não está na lista de aprovação. Atualize o app.")
        if v.get("correcao"):
            raise SystemExit("Esse vídeo está em correção. Espere a versão nova para aprovar.")
        visto = re.search(r"^Lacre: ([0-9a-f]{32})$", texto, re.M)
        if aprovacao.lacre(ep) != v.get("lacre") or (visto and visto.group(1) != v["lacre"]):
            atualiza(ep)
            raise SystemExit("O título, a descrição ou a capa mudaram desde que você viu. Atualize o app, confira e aprove de novo.")
        if any(x.get("ep") == ep for x in le("docs/videos.json")):
            raise SystemExit("Esse vídeo já foi enviado ao YouTube. Não enviei de novo.")
        if quando != "livre":
            if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d", quando) or datetime.fromisoformat(quando).replace(tzinfo=FUSO) <= datetime.now(FUSO):
                raise SystemExit("Esse horário já passou ou está escrito errado.")
        return {"acao": "aprovar", "ep": ep, "gravacao": run, "quando": quando}
    if acao == "rejeitar" and len(p) == 3 and re.fullmatch(r"[a-z0-9-]+", p[1]):
        if not any(x["ep"] == p[1] and str(x["gravacao"]) == p[2] for x in le("docs/prontos.json")):
            raise SystemExit("Esse vídeo não está na lista de aprovação. Atualize o app.")
        motivo = re.sub(r"\s+", " ", texto).strip()[:300]
        if len(motivo) < 3:
            raise SystemExit("Escreva o motivo da rejeição.")
        return {"acao": "rejeitar", "ep": p[1], "motivo": motivo}
    if acao == "voltar" and len(p) == 2 and re.fullmatch(r"[a-z0-9-]+", p[1]):
        return {"acao": "voltar", "ep": p[1]}
    if acao == "capa" and len(p) == 2 and re.fullmatch(r"[a-z0-9-]+", p[1]):
        return {"acao": "capa", "ep": p[1]}
    if acao == "tirar" and len(p) == 2 and re.fullmatch(r"[a-z0-9-]+", p[1]):
        return {"acao": "tirar", "ep": p[1]}
    if acao == "tema":
        nome = " ".join(p[1:])[:60]
        if not re.fullmatch(r"[\w .,:'()-]{3,60}", nome):
            raise SystemExit("Escreva só o nome do tema.")
        fila = le("docs/temas.json")
        t = next((t for t in fila if t["nome"].lower() == nome.lower()), None)
        if t is None:
            b = next((b for b in le("estudio/banco-de-temas.json") if b["nome"].lower() == nome.lower()), {"nome": nome})
            t = {k: b[k] for k in ("nome", "resumo", "cuidado") if k in b} | {"curto": "na fila", "longo": "na fila"}
            fila.append(t)
        t["escolhido"] = max([x.get("escolhido", 0) for x in fila]) + 1
        solto = lambda x: x["curto"] == x["longo"] == "na fila"
        grava("docs/temas.json", [x for x in fila if not solto(x)] + sorted((x for x in fila if solto(x)), key=lambda x: (-x.get("escolhido", 0), -x.get("nota", 0))))
        return {"acao": "salvar", "resposta": f"{t['nome']} foi para a frente da fila."}
    if acao == "horarios":
        a = le("agenda.json")
        for tipo in ("curto", "longo"):
            m = re.search(rf"^{tipo}:(.*)$", texto, re.M)
            h = sorted(set(m.group(1).split())) if m else []
            if not 1 <= len(h) <= 6 or not all(re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", x) for x in h):
                raise SystemExit("Horário escrito errado. Use, por exemplo, 07:00.")
            a[tipo] = h
        grava("agenda.json", a)
        return {"acao": "salvar", "resposta": f"Horários novos. Shorts: {', '.join(a['curto'])}. Longos: {', '.join(a['longo'])}. Vale para os próximos agendamentos."}
    if acao == "titulo" and len(p) == 2 and re.fullmatch(r"[a-z0-9-]+", p[1]):
        return {"acao": "canal", "modo": "titulo", "alvo": p[1]}
    if acao == "responder" and len(p) == 2 and re.fullmatch(r"[\w.-]{10,90}", p[1]):
        return {"acao": "canal", "modo": "responder", "alvo": p[1]}
    if acao in ("playlists", "comentarios") and len(p) == 1:
        return {"acao": "canal", "modo": acao, "alvo": ""}
    if acao == "atualizar" and len(p) == 1:
        return {"acao": "ler", "resposta": "Lendo o YouTube agora. Os números novos chegam em 1 minuto."}
    if acao == "radar" and len(p) == 1:
        return {"acao": "medir", "resposta": "Medindo os temas agora. A lista nova chega em uns 5 minutos."}
    if acao == "mudar":
        return {"acao": "guardar", "ep": p[1] if len(p) == 2 and re.fullmatch(r"[a-z0-9-]+", p[1]) else "", "resposta": "Pedido guardado. O Claude lê na próxima rotina e refaz o vídeo."}
    raise SystemExit("Não entendi esse pedido.")


if __name__ == "__main__":
    modo = sys.argv[1]
    if modo == "pronto":
        ep, run, tipo, seg, link = sys.argv[2:7]
        video = sys.argv[7] if len(sys.argv) > 7 else ""  # impressão digital do vídeo gravado
        espera = le("docs/espera.json")
        if any(x["ep"] == ep and str(x["gravacao"]) != run for x in espera):  # regravado depois do "sim": precisa de aprovação nova
            grava("docs/espera.json", [x for x in espera if x["ep"] != ep])
            aprovacao.anula(ep, "o vídeo foi gravado de novo depois da aprovação")
        pub = Path(f"episodios/{ep}/publicar.json")
        if pub.exists():
            d = json.loads(pub.read_text(encoding="utf-8"))
            titulo = d["titulo"].replace(" #shorts", "")
            grava("docs/rejeitados.json", [x for x in le("docs/rejeitados.json") if x["ep"] != ep])  # versão nova de um rejeitado: volta a ser julgada
            if not any(v["titulo"] == titulo or v.get("ep") == ep for v in [*le("docs/videos.json"), *le("docs/espera.json")]):  # já postado ou já aprovado não volta para a lista
                grava("docs/prontos.json", [x for x in le("docs/prontos.json") if x["ep"] != ep] + [{"ep": ep, "gravacao": int(run), "titulo": titulo, "descricao": d["descricao"], "tipo": tipo, "voz": voz(ep), "segundos": round(float(seg)), "previa": link, "lacre": aprovacao.lacre(ep), "video": video, "quando": datetime.now(FUSO).isoformat(timespec="seconds")}])
                situacao(ep, "esperando aprovação")
    elif modo == "enviado":
        grava("docs/prontos.json", [x for x in le("docs/prontos.json") if x["ep"] != sys.argv[2]])
        situacao(sys.argv[2], "agendado")
    else:
        try:
            r = comando(os.environ["TITULO"], os.environ.get("TEXTO", "").replace("\r", ""))
        except SystemExit as e:
            r = {"acao": "erro", "resposta": str(e)}
        with open(os.environ.get("GITHUB_OUTPUT", "/dev/stdout"), "a") as f:
            f.writelines(f"{k}={v}\n" for k, v in r.items())
