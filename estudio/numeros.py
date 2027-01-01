"""Lê os números do canal a cada 15 minutos e tira lições e decisões. Só leitura: não muda nada no YouTube.
Sempre: visualizações, curtidas e comentários. Com a permissão yt-analytics na chave: de onde o público vem, o que pesquisou, quanto assistiu e onde saiu.
Os detalhes do YouTube Analytics (origem, retenção) são lidos a cada 3 horas, porque o próprio YouTube demora 1 ou 2 dias para fechar esses dados.
A pasta de saída vem de DADOS (no GitHub, o ramo "dados", que não mexe no projeto). Com o segredo SENHA_DO_APP, o arquivo que o app lê sai trancado (AES-GCM) e só abre com o login."""
import base64, json, math, os, re, statistics, urllib.request
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

PASTA = Path(os.environ.get("DADOS", "docs"))
ABERTO, COFRE, VELHO = PASTA / "numeros.json", PASTA / "cofre.json", Path("docs/cofre.json")
USUARIO, VOLTAS, SP = "william", 600_000, ZoneInfo("America/Sao_Paulo")
PT = ZoneInfo("America/Los_Angeles")
b64, de64 = lambda b: base64.b64encode(b).decode(), base64.b64decode
FONTES = {"SHORTS": "Feed dos Shorts", "YT_SEARCH": "Pesquisa do YouTube", "SUBSCRIBER": "Página inicial e inscrições", "RELATED_VIDEO": "Vídeos sugeridos", "YT_CHANNEL": "Página do canal", "EXT_URL": "Sites e aplicativos de fora", "NO_LINK_OTHER": "Direto ou desconhecido", "YT_OTHER_PAGE": "Outras páginas do YouTube", "PLAYLIST": "Playlists", "NOTIFICATION": "Notificações", "END_SCREEN": "Tela final", "HASHTAGS": "Hashtags", "ADVERTISING": "Anúncios pagos", "PROMOTED": "Divulgação do YouTube"}


def chave(senha, sal):
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return PBKDF2HMAC(hashes.SHA256(), 32, sal + USUARIO.encode(), VOLTAS).derive(senha.encode())


def abre(senha):
    from cryptography.exceptions import InvalidTag
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    if senha and (COFRE.exists() or VELHO.exists()):
        c = json.loads((COFRE if COFRE.exists() else VELHO).read_text())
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


def separa(linhas):
    """Divide as visualizações pela origem e conta as que vieram de anúncio pago. linhas = [[origem, visualizações, minutos]]."""
    linhas = sorted(linhas, key=lambda r: -r[1])
    pago = [r for r in linhas if r[0] == "ADVERTISING"]
    return {"origens": [[FONTES.get(r[0], r[0].replace("_", " ").capitalize()), r[1]] for r in linhas][:6],
            "pagas": sum(r[1] for r in pago), "pagas_min": round(sum(r[2] for r in pago)), "medidas": sum(r[1] for r in linhas)}


def por_dia(linhas):
    """{dia: [visualizações, quantas foram de anúncio]}. linhas = [[dia, origem, visualizações]]."""
    d = {}
    for dia, origem, n in linhas:
        x = d.setdefault(dia, [0, 0])
        x[0] += n
        x[1] += n if origem == "ADVERTISING" else 0
    return d


def parte_paga(v, dia):
    """Quanto daquele dia foi anúncio, de 0 a 1. Dia que o YouTube ainda não fechou usa a média dos 2 últimos dias lidos; sem leitura por dia, usa a média do vídeo."""
    d = v.get("dias_pagos") or {}
    if not d:
        return v.get("pagas", 0) / max(1, v.get("medidas", 0))
    if dia > max(d):
        u = [d[k] for k in sorted(d)[-2:]]
        return sum(x[1] for x in u) / max(1, sum(x[0] for x in u))
    return d[dia][1] / max(1, d[dia][0]) if dia in d else 0


def so_de_graca(v):
    """A série de visualizações sem as de anúncio. É ela que ensina o sistema: o que foi pago não mostra se o público gostou."""
    if not v.get("pagas"):
        return v["serie"]
    dia = lambda m: datetime.fromtimestamp(m * 60, PT)  # o dia do YouTube Analytics vira no horário da Califórnia
    fora, soma = [list(v["serie"][0])], v["serie"][0][1]
    for (a, x), (b, y) in zip(v["serie"], v["serie"][1:]):
        t = a
        while t < b:
            vira = int((dia(t).replace(hour=0, minute=0, second=0) + timedelta(days=1)).timestamp() // 60)
            z = min(b, max(vira, t + 1))
            soma += (y - x) * (z - t) / (b - a) * (1 - parte_paga(v, f"{dia(t):%Y-%m-%d}"))
            t = z
        fora.append([b, soma])
    return fora


def anuncios_do_canal(yt2, agora):
    """Até que dia o YouTube já fechou os números, e quanto veio de anúncio no canal todo (pega também vídeo que não passou pelo app)."""
    r = yt2.reports().query(ids="channel==MINE", startDate=f"{agora - timedelta(days=28):%Y-%m-%d}", endDate=f"{agora:%Y-%m-%d}", metrics="views", dimensions="day,insightTrafficSourceType").execute()
    d = {k: x for k, x in por_dia(r.get("rows") or []).items() if x[0]}
    return {"ate": max(d, default=None), "pagas": sum(x[1] for x in d.values())}


def analytics(yt2, vid, inicio, fim):
    def q(m, d=None, **k):
        r = yt2.reports().query(ids="channel==MINE", startDate=inicio, endDate=fim, metrics=m, filters=";".join([f"video=={vid}"] + k.pop("f", [])), **({"dimensions": d} if d else {}), **k).execute()
        return r.get("rows") or []
    x = {}
    if r := q("averageViewDuration,averageViewPercentage,shares,subscribersGained"):
        x |= dict(zip(("segundos", "porcento", "compartilhou", "inscritos"), r[0]))
    try:  # quem parou para assistir, em vez de passar para o próximo
        if (r := q("views,engagedViews")) and r[0][0]:
            x["ficaram"] = round(100 * r[0][1] / r[0][0])
    except Exception as e:
        print("engagedViews:", type(e).__name__)
    fontes = q("views,estimatedMinutesWatched", "insightTrafficSourceType", sort="-views")
    x |= separa(fontes) | {"dias_pagos": {}}
    publico = []
    if x["pagas"]:  # quem viu por anúncio sai mais cedo: a retenção e a média usam só quem chegou de graça
        publico = ["audienceType==ORGANIC"]
        try:
            x["dias_pagos"] = por_dia(q("views", "day,insightTrafficSourceType"))
        except Exception as e:
            print("anúncios por dia:", type(e).__name__)
        livres = x["medidas"] - x["pagas"]
        if livres > 0 and x.get("segundos"):
            s = 60 * sum(f[2] for f in fontes if f[0] != "ADVERTISING") / livres
            x["porcento"], x["segundos"] = x["porcento"] * s / x["segundos"], s
    x["pesquisas"] = [a for a, _ in q("views", "insightTrafficSourceDetail", sort="-views", maxResults=10, f=["insightTrafficSourceType==YT_SEARCH"])]
    curva = [[float(a), float(b)] for a, b in q("audienceWatchRatio", "elapsedVideoTimeRatio", f=publico)]
    if len(curva) > 20:
        x["curva"] = [round(b, 3) for _, b in curva]  # 100 pontos, um para cada 1% do vídeo
        passos = [(curva[i][1] - curva[i + 5][1], curva[i][0]) for i in range(len(curva) - 5)]
        x["maior_queda"] = round(max(passos)[1], 2)
    elif publico:
        x |= {"curva": [], "maior_queda": 1}  # poucos de graça: melhor sem curva do que com a curva misturada de antes
    return x


DETALHES = ("segundos", "porcento", "compartilhou", "inscritos", "origens", "pagas", "pagas_min", "medidas", "dias_pagos", "pesquisas", "curva", "maior_queda", "ficaram")
NOMES = {"curto": "Shorts", "longo": "vídeos longos"}
milhar = lambda n: f"{round(n):,}".replace(",", ".")


def enxuga(serie, agora):
    """Guarda tudo das últimas 48 horas, uma leitura por hora nas primeiras 48 horas de vida e até 8 dias, e uma por dia no resto."""
    fora, vistos = [], set()
    for x in serie:
        idade = agora - x[0]
        k = x[0] if idade <= 2880 else ("h", x[0] // 60) if idade <= 11520 or x[0] - serie[0][0] <= 2940 else ("d", x[0] // 1440)
        if k not in vistos:
            vistos.add(k)
            fora.append(x)
    return fora


def valor(serie, minuto):
    """Visualizações naquele minuto, por linha reta entre as leituras. None quando não dá para saber (mais de 3 horas sem ler)."""
    if not serie or minuto < serie[0][0] or minuto > serie[-1][0]:
        return None
    for a, b in zip(serie, serie[1:]):
        if a[0] <= minuto <= b[0]:
            if minuto in (a[0], b[0]):
                return a[1] if minuto == a[0] else b[1]
            return None if b[0] - a[0] > 180 else a[1] + (b[1] - a[1]) * (minuto - a[0]) / (b[0] - a[0])
    return serie[-1][1]


def mede(videos, agora):
    """Velocidade de cada vídeo e comparação com os outros do mesmo tipo na mesma idade."""
    for v in videos:
        s, t = v["serie"], agora
        v["no_ar"] = max(0, t - v["nasceu"])
        for nome, atras in (("hora", 60), ("hora_antes", 120), ("dia", 1440)):
            x = valor(s, t - atras)
            v[nome] = None if x is None else round(v["visualizacoes"] - x)
        if v["hora"] is not None and v["hora_antes"] is not None:
            v["hora_antes"] -= v["hora"]
        h, a = valor(v["livre"], t - 60), valor(v["livre"], t - 120)
        v["hora_livre"] = None if h is None or a is None else [round(v["livre"][-1][1] - h), round(h - a)]
    for v in videos:
        ate = min(v["no_ar"], 2880)
        outros = [x for o in videos if o is not v and o["tipo"] == v["tipo"] and o["no_ar"] >= ate and (x := valor(o["livre"], o["nasceu"] + ate)) is not None]
        eu = valor(v["livre"], v["nasceu"] + ate)
        v["mesma_idade"] = [ate, round(eu), round(statistics.median(outros)), len(outros)] if ate >= 60 and outros and eu is not None else None


def por_hora(videos, agora):
    """Visualizações ganhas pelo canal em cada hora, da mais antiga para a de agora. None = sem leitura."""
    fim = agora // 60 * 60
    saida = []
    for h in range(47, -1, -1):
        a, b = fim - h * 60, min(fim - h * 60 + 60, agora)
        g, leu = 0, False
        for v in videos:
            x, y = valor(v["serie"], max(a, v["serie"][0][0])), valor(v["serie"], b)
            if x is not None and y is not None and b > v["serie"][0][0]:
                leu, g = True, g + y - x
        saida.append([a, round(g) if leu else None])
    return saida


def falas(ep):
    """Texto, cena e segundos de cada fala do vídeo que foi ao ar."""
    d = Path("episodios") / ep
    try:
        t = d / "tempos-aprovados.json"
        if t.exists():
            tempos = json.loads(t.read_text(encoding="utf-8"))
        else:  # voz gravada na nuvem: fica no ramo do vídeo
            with urllib.request.urlopen(f"https://raw.githubusercontent.com/{os.environ.get('GITHUB_REPOSITORY', 'willianovas-dot/brasil-sem-resposta')}/voz-{ep}/episodios/{ep}/tempos-aprovados.json", timeout=20) as r:
                tempos = json.load(r)
        cenas = {f["id"]: f["planos"][0]["lugar"] for f in json.loads((d / "roteiro.json").read_text(encoding="utf-8"))["falas"]}
    except (OSError, ValueError, KeyError):
        return []
    return [(x["ini"], x["fim"], " ".join(p[2] for p in x["pal"]) or ("Vinheta" if x["id"] == "vinheta" else "Tela final"), cenas.get(x["id"], "")) for x in tempos]


def retencao(v):
    """Diz quanta gente fica e em qual fala as pessoas saem ou voltam. A curva mostra onde; o porquê é uma pista, não uma prova."""
    c = v.get("curva") or []
    fs = falas(v.get("ep", "")) if len(c) >= 90 else []
    if not fs:
        return None
    total = fs[-1][1]
    em = lambda seg: (lambda p: c[int(p)] + (c[min(int(p) + 1, len(c) - 1)] - c[int(p)]) * (p % 1))(max(0, min(len(c) - 1, seg / total * len(c) - .5)))
    base = max(em(0), .01)
    comeco = 3 if v["tipo"] == "curto" else 30
    passo, piso = [], em(0)
    for a, b, t, l in fs:
        if b - a > .8 and t != "Tela final":  # perda conta só abaixo do menor ponto até ali: a volta de um pico não é gente saindo
            sobe = em(b) - em(a)
            passo.append((100 * (piso - em(b) if em(b) < piso else -max(0, sobe)) / base, a, t, l))
        piso = min(piso, em(b))
    meio = [x for x in passo if x[1] >= comeco]
    trecho = lambda x: {"pontos": round(abs(x[0])), "seg": round(x[1]), "fala": x[2][:140], "cena": x[3].replace("_", " ")}
    perde, ganha = max(meio, default=None), min(meio, default=None)
    normal = statistics.median(x[0] for x in meio) if meio else 0
    r = {"comeco_seg": comeco, "comeco": round(100 * em(comeco) / base), "metade": round(100 * em(total / 2) / base), "fim": round(100 * em(total * .93) / base), "certeza": v["organicas"] >= 100}
    if perde and perde[0] >= 4 and perde[0] >= 2 * max(normal, 1):
        r["saiu"] = trecho(perde)
    if ganha and ganha[0] <= -2:
        r["voltou"] = trecho(ganha)
    alvo = 70 if v["tipo"] == "curto" else 60
    if not r["certeza"]:
        r["leitura"] = ["espera", "Ainda é pouca gente para julgar. A partir de 100 visualizações eu digo se está bom."]
    elif r["comeco"] < alvo:
        r["leitura"] = ["comeco", f"O começo não segurou: só {r['comeco']}% passaram dos {comeco} segundos. Quase sempre é a primeira cena ou a primeira frase, não a história."]
    elif "saiu" in r:
        r["leitura"] = ["trecho", "O começo segurou, mas um trecho fez muita gente sair de uma vez. Veja a fala e a cena logo abaixo."]
    elif (v.get("porcento") or 100 * sum(c) / len(c)) < (70 if v["tipo"] == "curto" else 35):
        r["leitura"] = ["ritmo", "A saída é aos poucos, sem um ponto ruim. Costuma ser ritmo: frases a mais, ou cena que demora para mudar."]
    else:
        r["leitura"] = ["bom", "As pessoas estão ficando. É sinal de que a história e o desenho agradaram. Vale repetir este jeito."]
    return r


def decide(videos, agora, sem_video):
    """O que fazer agora, sempre com o número que levou à sugestão. Cada item: [urgência, título, motivo, tela do app]."""
    d = []
    for v in videos:
        t, n = f"“{v['titulo']}”", v["organicas"]  # anúncio não entra nas decisões
        if (h := v["hora_livre"]) and h[0] >= 20 and h[0] >= 1.5 * max(h[1], 1):
            d.append([3, f"{t} está acelerando", f"Ganhou {milhar(h[0])} visualizações na última hora, contra {milhar(h[1])} na hora anterior. Boa hora para responder comentários e compartilhar o link.", "inicio"])
        if (m := v["mesma_idade"]) and m[3] >= 3:  # com menos de 3 para comparar, seria chute
            ate, eu, meio, q = m
            idade = f"{ate // 60} horas" if ate >= 120 else "1 hora"
            pe = f" Comparei com {q} vídeos na mesma idade."
            if eu >= 1.5 * max(meio, 10):
                d.append([2, f"{t} está acima do normal", f"Com {idade} no ar tem {milhar(eu)} visualizações. O normal do canal é {milhar(meio)}.{pe} Vale fazer mais um tema parecido.", "temas"])
            elif meio >= 20 and eu <= .5 * meio and ate >= 180:
                d.append([2, f"{t} está abaixo do normal", f"Com {idade} no ar tem {milhar(eu)} visualizações. O normal do canal é {milhar(meio)}.{pe} Teste um título novo.", "seo"])
        if n >= 100 and v["no_ar"] >= 180 and v["curtidas"] / n < .015:
            d.append([1, f"Pouca curtida em {t}", f"{100 * v['curtidas'] / n:.1f}% de quem viu curtiu. Peça a curtida no texto do próximo e veja se o final entrega o que o título promete.".replace(".", ",", 1), "numeros"])
        if (z := v.get("retencao")) and z["certeza"] and z["leitura"][0] != "bom":
            x = z.get("saiu") if z["leitura"][0] == "trecho" else None
            d.append([2, {"comeco": f"O começo de {t} não segura", "trecho": f"Um trecho de {t} espanta gente", "ritmo": f"{t} perde gente aos poucos"}[z["leitura"][0]], z["leitura"][1] if not x else f"{x['pontos']} de cada 100 pessoas saíram na fala “{x['fala']}”, aos {x['seg'] // 60}:{x['seg'] % 60:02}.", "numeros"])
        elif v.get("porcento") and n >= 100 and not v.get("retencao"):
            alvo = 70 if v["tipo"] == "curto" else 35
            if v["porcento"] < alvo:
                d.append([1, f"Muita gente sai antes do fim em {t}", f"Cada pessoa assiste em média {round(v['porcento'])}% do vídeo. A meta para {NOMES[v['tipo']]} é {alvo}%." + (" A maior perda é logo no começo." if v.get("maior_queda", 1) < .1 else ""), "numeros"])
    if sem_video:
        d.append([3, "O canal vai ficar sem vídeo novo", sem_video, "inicio"])
    return sorted(d, key=lambda x: -x[0])[:6]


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
                pasta[p] = cat.get(t["nome"])
    maduros = [v for v in videos if agora - datetime.fromisoformat(v["quando"]) >= timedelta(days=2)]
    por_cat = {}
    for tipo, nome in (("curto", "Shorts"), ("longo", "vídeos longos")):
        g = [v for v in maduros if v["tipo"] == tipo]
        if len(g) < 4:
            licoes.append(f"{nome[0].upper() + nome[1:]}: ainda é cedo para concluir. Preciso de 4 vídeos com 2 dias no ar e tenho {len(g)}.")
            continue
        dias = lambda v: min(14, max(2, (agora - datetime.fromisoformat(v["quando"])).days))
        ritmo = {v["id"]: v["organicas"] / dias(v) for v in g}
        meio = max(statistics.median(ritmo.values()), 1)
        g.sort(key=lambda v: -ritmo[v["id"]])
        licoes.append(f"{nome[0].upper() + nome[1:]}: o que mais rende é “{g[0]['titulo']}”. O que menos rende é “{g[-1]['titulo']}”.")
        for v in g:
            if c := pasta.get(v.get("ep")):
                por_cat.setdefault(c, []).append(math.log2(max(ritmo[v["id"]], .5) / meio))
        com = [v for v in g if v.get("porcento")]
        if len(com) >= 4:
            m = max(com, key=lambda v: v["porcento"])
            licoes.append(f"{nome[0].upper() + nome[1:]}: quem mais segura o público é “{m['titulo']}”. Repetir o jeito de começar e o ritmo dele.")
            cedo = [v for v in com if v.get("maior_queda", 1) < .1]
            if len(cedo) * 2 > len(com):
                licoes.append(f"{nome[0].upper() + nome[1:]}: na maioria, a maior perda de gente é logo no começo. Começar mais rápido.")
        lidos = [v["retencao"] for v in g if v.get("retencao") and v["retencao"]["certeza"]]
        if len(lidos) >= 3:
            q = {k: sum(z["leitura"][0] == k for z in lidos) for k in ("comeco", "trecho", "ritmo", "bom")}
            pior = max(q, key=q.get)
            licoes.append(f"{nome[0].upper() + nome[1:]}, retenção: " + {"comeco": "o ponto fraco é o começo. A primeira cena precisa de mais ação.", "trecho": "o começo segura, mas um trecho no meio espanta. Cortar falas parecidas com as que derrubaram: ", "ritmo": "a perda é aos poucos. Encurtar falas e trocar de cena mais rápido.", "bom": "a maioria segura bem. Manter o jeito atual de desenhar e contar."}[pior] + ("; ".join(f"“{z['saiu']['fala'][:70]}”" for z in lidos if "saiu" in z)[:260] + "." if pior == "trecho" else "") + f" ({q[pior]} de {len(lidos)} vídeos)")
        busca = [v["titulo"] for v in g if (o := [x for x in v.get("origens") or [] if x[0] != FONTES["ADVERTISING"]]) and o[0][0] == "Pesquisa do YouTube"]
        if busca:
            licoes.append(f"Achado principalmente pela pesquisa: “{busca[0]}”. Vale fazer mais temas parecidos.")
    for c, x in por_cat.items():
        if len(x) >= 2:
            pesos[c] = round(max(-10, min(10, 6 * sum(x) / len(x) * len(x) / (len(x) + 2))))
    bons = [c for c, p in pesos.items() if p >= 3]
    if bons:
        licoes.append("Assuntos que estão rendendo mais e sobem na fila: " + ", ".join(bons) + ".")
    return licoes, pesos


def semana(videos, hist, inscritos, agora):
    """Resumo dos últimos 7 dias, refeito a cada leitura: ganho, melhor, pior e o que repetir. Só compara com vídeos da mesma idade."""
    ini = (agora - timedelta(days=7)).strftime("%Y-%m-%d")
    velhos = [h for h in hist if h["dia"] <= ini]
    base = velhos[-1] if velhos else None
    ganho = lambda v: v["visualizacoes"] - (base["videos"].get(v["id"], [0])[0] if base else 0)
    por_dia = len({h["dia"] for h in hist if h["dia"] > ini})
    novos = [v for v in videos if v["quando"][:10] > ini]
    r = {"de": f"{agora - timedelta(days=6):%d/%m}", "ate": f"{agora:%d/%m}", "dias": min(7, por_dia), "visualizacoes": sum(map(ganho, videos)), "publicados": len(novos),
         "inscritos": inscritos - base["inscritos"] if base and "inscritos" in base else None, "total": inscritos, "vale": bool(base) or por_dia >= 7, "linhas": []}
    prontos = []
    for v in novos:
        m = v.get("mesma_idade")
        if m and m[0] >= 1440 and m[3] >= 3:  # 1 dia no ar e 3 vídeos do mesmo tipo para comparar
            prontos.append((m[1] / max(m[2], 1), v))
    prontos.sort(key=lambda x: -x[0])
    if len(prontos) < 3:
        lider = max(videos, key=ganho, default=None)
        if lider:
            r["linhas"].append(["Mais visto", f"“{lider['titulo']}” ganhou {milhar(ganho(lider))} visualizações."])
        r["linhas"].append(["Melhor e pior", f"Ainda é cedo para dizer. Preciso de 3 vídeos da semana com 1 dia no ar e outros 3 do mesmo tipo para comparar. Tenho {len(prontos)}."])
        return r
    (a, bom), (z, ruim) = prontos[0], prontos[-1]
    conta = lambda x: f"{x:.1f}".replace(".", ",") + " vezes o normal do canal, na mesma idade"
    r["linhas"] += [["Melhor", f"“{bom['titulo']}”: {conta(a)}."], ["Mais fraco", f"“{ruim['titulo']}”: {conta(z)}."]]
    lb, lr = bom.get("retencao"), ruim.get("retencao")
    r["linhas"].append(["O que repetir", f"Fazer mais um tema parecido com “{bom['titulo']}”" + (f". {lb['comeco']}% passaram do começo: use a mesma abertura." if lb and lb["certeza"] else ".")])
    if lr and lr["certeza"] and lr["leitura"][0] != "bom":
        r["linhas"].append(["O que mudar", lr["leitura"][1]])
    return r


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
    minuto = int(agora.timestamp() // 60)
    antes = {v["id"]: v for v in antigo.get("videos", [])}
    ids, stats = list(lista), {}
    for n in range(0, len(ids), 50):
        stats |= {i["id"]: i["statistics"] for i in yt.videos().list(part="statistics", id=",".join(ids[n:n + 50])).execute()["items"]}
    canal = yt.channels().list(part="statistics", mine=True).execute()["items"][0]["statistics"]
    pode = any("yt-analytics" in s for s in info.get("scopes") or [])
    lido = antigo.get("detalhes")
    hora_de_ler = pode and (not lido or agora - datetime.fromisoformat(lido) >= timedelta(minutes=175) or "anuncios" not in antigo)  # a última parte lê logo na primeira vez que existem anúncios
    yt2, hoje, videos = build("youtubeAnalytics", "v2", credentials=cred, cache_discovery=False) if hora_de_ler else None, f"{agora:%Y-%m-%d}", []
    hist = [h for h in antigo.get("historico", []) if h["dia"] != hoje][-89:]
    aviso = antigo.get("aviso", "") if pode and not hora_de_ler else "" if pode else "Falta a permissão nova na chave do YouTube."
    if curta:
        print("A SENHA_DO_APP precisa ter 12 letras ou mais. O login ainda não foi ligado.")
    for i, s in stats.items():
        v = lista[i] | {"id": i, "visualizacoes": int(s.get("viewCount", 0)), "curtidas": int(s.get("likeCount", 0)), "comentarios": int(s.get("commentCount", 0))}
        velho = antes.get(i, {})
        v["nasceu"] = int(datetime.fromisoformat(v["quando"]).timestamp() // 60)
        serie = velho.get("serie") or [[v["nasceu"], 0]] + ([[int(datetime.fromisoformat(antigo["quando"]).timestamp() // 60), velho["visualizacoes"]]] if velho else [])
        v["serie"] = enxuga([x for x in serie if x[0] < minuto] + [[minuto, v["visualizacoes"]]], minuto)
        v |= {k: velho[k] for k in DETALHES if k in velho}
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
    for v in videos:
        v["livre"] = so_de_graca(v)
        v["organicas"] = round(v["livre"][-1][1])
        if z := retencao(v):
            v["retencao"] = z
    fecho = antigo.get("anuncios") or {}
    if yt2:
        try:
            fecho = anuncios_do_canal(yt2, agora)
            print(f"O YouTube liberou os dados até {fecho['ate']}. Tem anúncio nesses dados: {'sim' if fecho['pagas'] else 'não'}. Ligado a vídeo do app: {'sim' if any(v.get('pagas') for v in videos) else 'não'}.")
        except Exception as e:
            print("anúncios do canal:", type(e).__name__, str(e)[:200])
        lido = agora.isoformat(timespec="minutes")
    hist.append({"dia": hoje, "inscritos": int(canal.get("subscriberCount", 0)), "videos": {v["id"]: [v["visualizacoes"], v["curtidas"], v["comentarios"]] for v in videos}})
    mede(videos, minuto)
    licoes, pesos = aprende(videos, agora)
    futuros = sorted(datetime.fromisoformat(v["quando"]) for v in json.loads(Path("docs/videos.json").read_text(encoding="utf-8")) if datetime.fromisoformat(v["quando"]) > agora)
    sem_video = "" if futuros and futuros[0] - agora <= timedelta(hours=24) else "Não há nada marcado para as próximas 24 horas. Aprove um vídeo na tela Início."
    decisoes = decide(videos, minuto, sem_video)
    for v in videos:
        v.pop("livre")  # dá para refazer a cada leitura; não precisa ir para o app
    guarda({"quando": agora.isoformat(timespec="minutes"), "detalhes": lido, "anuncios": fecho, "completo": bool(lido), "aviso": aviso, "canal": {"inscritos": int(canal.get("subscriberCount", 0)), "visualizacoes": int(canal.get("viewCount", 0))},
            "horas": por_hora(videos, minuto), "decisoes": decisoes, "videos": sorted(videos, key=lambda v: -v["visualizacoes"]), "historico": hist, "licoes": licoes, "semana": semana(videos, hist, int(canal.get("subscriberCount", 0)), agora)}, senha, sal)
    Path("docs/pesos.json").write_text(json.dumps(pesos, ensure_ascii=False), encoding="utf-8")
    Path("LICOES.md").write_text("# Lições tiradas dos números\n\nEscrito sozinho por `estudio/numeros.py`. Leia antes de escrever um roteiro novo.\n\n" + "".join(f"- {l}\n" for l in licoes), encoding="utf-8")
    print(f"{len(videos)} vídeos lidos. Detalhes lidos agora: {'sim' if yt2 else 'não'}. Trancado com senha: {'sim' if senha else 'não'}. {aviso}")


if __name__ == "__main__":
    main()
