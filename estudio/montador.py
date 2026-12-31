"""O sistema monta as cenas sozinho: lê a narração, escolhe lugar, gente, objeto e texto, confere, conserta e tira fotos.
Aprende de dois lugares: as cenas dos vídeos já feitos (exemplos) e as regras que o Claude escreve quando corrige (estudio/regras-cenas.json, por estudio/ensina.py).
Uso: python3 estudio/montador.py NOME [curto|longo]   (roda na nuvem: montar.yml; usa a cota grátis do Gemini)
Entra: episodios/NOME/roteiro.json só com as falas (id, texto, tom, pausa). Sai: o mesmo arquivo com as cenas, cenas-do-sistema.json e a pasta fotos-cenas/."""
import base64, collections, copy, difflib, json, math, os, re, shutil, subprocess, sys, time, urllib.error, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import cenas
from cenas import norma

MODELOS = ["gemini-3.8-flash", "gemini-3.6-flash", "gemini-3.5-flash-lite"]  # todos na cota grátis; nunca ativar faturamento
MAXIMO = int(os.environ.get("MAXIMO_PEDIDOS", "24"))  # pedidos ao Google por vídeo
VAZIAS = set("a o as os e de do da dos das em no na nos nas um uma que se por para com mas foi era ele ela eles elas ao aos isso esse essa mais nao so ja sem como quem ate the seu sua".split())
pedidos = 0


def pergunta(partes, sistema, calor=.7):
    """Pede uma resposta em JSON. Troca de modelo se um estiver ocupado ou sem cota."""
    global pedidos
    chave = os.environ.get("GEMINI_API_KEY", "").strip()
    if not chave: raise SystemExit("Falta o segredo GEMINI_API_KEY.")
    corpo = json.dumps({"systemInstruction": {"parts": [{"text": sistema}]}, "contents": [{"role": "user", "parts": partes}],
                        "generationConfig": {"responseMimeType": "application/json", "temperature": calor, "maxOutputTokens": 60000}}).encode()
    for volta in range(3):
        for m in list(MODELOS):
            if pedidos >= MAXIMO: raise SystemExit(f"Parei no limite de {MAXIMO} pedidos ao Google por vídeo.")
            pedidos += 1
            try:
                r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", corpo, {"x-goog-api-key": chave, "Content-Type": "application/json"})
                with urllib.request.urlopen(r, timeout=200) as x: d = json.load(x)
                t = "".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"] if not p.get("thought"))
                MODELOS.remove(m); MODELOS.insert(0, m)  # quem respondeu vai na frente nos próximos pedidos
                print(f"  {m}: {d.get('usageMetadata', {}).get('totalTokenCount')} tokens", flush=True)
                return json.loads(re.sub(r"^```(json)?|```$", "", t.strip()))
            except urllib.error.HTTPError as e:
                msg = e.read().decode("utf-8", "replace"); print(f"  {m}: erro {e.code}: {msg[:200]!r}", flush=True)
                if e.code in (401, 403): raise SystemExit("O Google recusou a chave.")
                if e.code == 404 or (e.code == 429 and re.search("per ?day", msg, re.I)): MODELOS.remove(m)
            except (OSError, ValueError, KeyError, IndexError) as e:
                print(f"  {m}: resposta ruim ({type(e).__name__})", flush=True)
        if not MODELOS: break
        time.sleep(30 * (volta + 1))
    raise SystemExit("O Google não respondeu: cota grátis de hoje acabou ou serviço ocupado. Tente mais tarde.")


palavras = lambda t: {w for w in norma(t).split() if len(w) > 2 and w not in VAZIAS}


def acervo(texto, teste=False):
    """Todas as falas já desenhadas. O Short do mesmo assunto ajuda muito: já tem os personagens certos."""
    meu, saida = palavras(texto), []
    for a in sorted(Path("episodios").glob("*/roteiro.json")):
        if a.parent.name.startswith(("capa-", "teste")) or a.parent.name in ("vinheta", "taca-etapa-3"): continue
        F = [f for f in json.loads(a.read_text(encoding="utf-8"))["falas"] if f.get("planos") and f.get("texto")]
        dele = palavras(" ".join(f["texto"] for f in F))
        if teste and len(meu & dele) > .55 * min(len(meu), len(dele) or 1): continue  # em teste, não pode copiar o próprio vídeo
        saida += [(palavras(f["texto"]), f, a.parent.name) for f in F]
    return saida


def exemplos(fala, A, peso, n=2):
    p = palavras(fala["texto"]); nota = lambda q: sum(peso[w] for w in p & q[0]) / (3 + len(q[0])) ** .5
    return sorted(A, key=nota, reverse=True)[:n]


def catalogo(N, A):
    """Nome de cada peça e em que assunto ela já foi usada: é assim que o sistema sabe o que cada uma é."""
    uso = {k: collections.defaultdict(collections.Counter) for k in ("lugar", "gente", "objeto")}; geral = collections.Counter()
    for p, f, _ in A:
        geral.update(p)
        for c in f["planos"]:
            uso["lugar"][cenas.base(c["lugar"])].update(p)
            for g in c.get("gente", []): uso["gente"][g["quem"]].update(p)
            for o in c.get("objetos", []): uso["objeto"][o["tipo"]].update(p)
    linha = lambda k, n: n + (f" ({' '.join(w for w, _ in sorted(uso[k][n].items(), key=lambda x: -x[1] ** 1.5 / geral[x[0]])[:4])})" if uso[k][n] else "")
    # peça nunca usada nos exemplos fica com o nome puro
    return "\n".join(f"{t}: " + ", ".join(linha(k, n) for n in N[k] if n not in ("vinheta",)) for t, k in (("LUGARES", "lugar"), ("PERSONAGENS", "gente"), ("OBJETOS", "objeto"))) + f"\nAÇÕES (faz): {', '.join(N['faz'])}\nCARAS (cara): {', '.join(N['cara'])}\nSONS: {', '.join(sorted(cenas.SONS - {'jingle'}))}"


def limpo(p):  # exemplo mais curto
    return {k: v for k, v in p.items() if v not in ([], None)}


def regras():
    return "\n".join(f"- ERRADO: {r['errado']} CERTO: {r['certo']}" + (f" (já errou {r['vezes']} vezes: preste atenção)" if r["vezes"] > 1 else "") + (f"\n  antes: {json.dumps(r['antes'], ensure_ascii=False)[:500]}\n  depois: {json.dumps(r['depois'], ensure_ascii=False)[:500]}" if r.get("depois") else "")
                     for r in json.loads(Path("estudio/regras-cenas.json").read_text(encoding="utf-8")))


def manual(N, A, formato, pecas=None):
    return f"""Você é o diretor de animação do canal "Brasil sem resposta": histórias reais do Brasil em desenho animado, com humor nas situações e respeito às vítimas.
Você recebe a narração, fala por fala, e devolve as cenas que o programa vai desenhar. O vídeo é {'deitado (16:9), longo' if formato == 'longo' else 'em pé (9:16), curto'}.

COMO É UMA CENA (JSON)
{{"em": "palavra", "lugar": "...", "camera": {{"plano": "geral", "mira": [0, 1.2, 0]}}, "gente": [{{"quem": "...", "x": -0.5, "z": 0, "faz": "...", "cara": "...", "vira": 0.4, "muda": [{{"em": "palavra", "faz": "...", "cara": "..."}}], "mov": [{{"em": 0, "dur": 1.5, "x": 0.4, "jeito": "suave"}}]}}], "objetos": [{{"tipo": "...", "x": 0.6, "y": 0, "z": -0.3, "esc": 1}}], "textos": [{{"tipo": "etiqueta", "texto": "1962", "cor": "amarelo", "em": 0.1, "tam": 96}}, {{"tipo": "balao", "texto": "CADÊ?", "de": "quem", "em": "palavra"}}, {{"tipo": "estouro", "texto": "SUMIU!", "em": "palavra", "y": 0.13, "cor": "vermelho"}}], "sons": [{{"em": "palavra", "som": "batida"}}]}}
- "em" da cena: a palavra da fala em que ela começa. A primeira cena da fala não tem "em". Dentro da cena, "em" é uma palavra dita DURANTE a cena ou os segundos desde o começo dela. Escreva a palavra igual à da fala, sem pontuação; "ilha#2" é a segunda vez que ela aparece.
- x: esquerda negativo, direita positivo; {'cabe de -1.6 a 1.6' if formato == 'longo' else 'cabe de -0.7 a 0.7, com até 3 pessoas'}. z: positivo vem para a frente, negativo vai para o fundo. y: altura (0 é o chão; mesa e pedestal ficam em 0, coisa voando em 1.5 a 2.2).
- câmera: "geral" (corpo inteiro) ou "medio" (cintura para cima, mira y 1.45) se ajustam sozinhas para caber todo mundo. Só objeto na cena: use "mira": [0, 1, 0] e "dist" de 3 a 6.
- Qualquer lugar ao ar livre pode mudar de clima: escreva o nome com @tarde, @noite, @chuva ou @neblina ("vila@chuva"). Para lembrança do passado, @antigo. Use quando a história pedir e para não repetir o mesmo lugar igual.
- "vira": 0.5 olha para a direita, -0.5 para a esquerda. Quem conversa fica virado um para o outro.
- cores de texto: amarelo, branco, vermelho, azul, verde. Texto na tela em MAIÚSCULAS e curto. Em "liso", ponha "fundo": {{"cor": "#4fb3a5", "cor2": "#6cc7b8"}}.
- Use só nomes que estão nas listas. Os nomes entre parênteses dizem em que assunto a peça já apareceu.

COMO ESCOLHER
- Desenhe o que a frase conta, não uma pessoa falando. O espectador tem que entender a história com o som desligado.
- Uma cena nova a cada 2 ou 3 segundos (umas 5 a 8 palavras). Varie lugar, plano e quem aparece.
- Combine a peça com a época e o lugar da história. Na dúvida, prefira a peça mais simples.
- Dê um personagem fixo para cada pessoa da história.
- O carimbo (VERDADE, LENDA, SEM RESPOSTA) e o título do capítulo entram sozinhos: não use k_selo nem escreva essas palavras em etiqueta ou estouro. Na hora do carimbo, mostre a coisa que está sendo julgada.

REGRAS APRENDIDAS COM OS ERROS (obrigatórias)
{regras()}

{"PEÇAS DESENHADAS PARA ESTA HISTÓRIA (use primeiro, cada uma pelo menos uma vez; só depois procure nas outras)" + chr(10) + chr(10).join(f"- {k}: {v}" for k, v in pecas.items()) + chr(10) + chr(10) if pecas else ""}PEÇAS QUE EXISTEM
{catalogo(N, A)}"""


def arruma(falas, novas, N=None, formato="curto"):
    """Encaixa as cenas que vieram na resposta e tira o que o programa sabe consertar sem perguntar."""
    por = {n.get("id"): n.get("planos") for n in novas if isinstance(n, dict)}
    for f in falas:
        if not por.get(f["id"]): continue
        f["planos"] = [p for p in por[f["id"]] if isinstance(p, dict) and p.get("lugar")]
        for j, p in enumerate(f["planos"]):
            if not j: p.pop("em", None)
            for k in ("gente", "objetos", "textos", "sons"): p[k] = [o for o in p.get(k) or [] if isinstance(o, dict)]
            p["camera"] = p.get("camera") if isinstance(p.get("camera"), dict) else {"plano": "geral", "mira": [0, 1.2, 0]}
            for o in p["gente"] + p["objetos"]:
                for e in ("x", "y", "z"):
                    if o.get(e) is not None and not isinstance(o[e], (int, float)): o[e] = 0
    if N: encaixa(falas, N, formato)
    enfeita(falas)


TROCA = {"pensa": "confuso", "surpreso": "assustado", "surpresa": "assustado", "esperanca": "feliz", "desespero": "grito", "raiva": "bravo", "chocado": "assustado", "neutro": "normal", "ironico": "maroto", "medo": "assustado", "negacao": "nega", "conta": "escreve", "senta": "sentado", "chora": "desespero", "ri": "b_ri", "olha": "parado"}
VOZES = lambda w: re.sub(r"[^\wÀ-ÿ-]", "", w)


def encaixa(falas, N, formato="curto"):
    """Conserta sem perguntar o que é só nome ou tempo: cara e ação que não existem, cena fora de ordem, curta ou longa demais, efeito fora da cena."""
    for f, t in zip(falas, cenas.ensaio(falas)):
        pl = f.get("planos")
        if not pl or not t["pal"]: continue
        for p in pl:
            for g in p.get("gente", []):
                for q in [g, *g.get("muda", [])]:
                    for k, padrao in (("faz", "parado"), ("cara", "normal")):
                        v = q.get(k)
                        if v and v not in N[k]:
                            c = TROCA.get(norma(v), ""); q[k] = c if c in N[k] else (difflib.get_close_matches(str(v), N[k], 1, .75) or [padrao])[0]
            for k, tipo in (("gente", "quem"), ("objetos", "tipo")):
                nomes = N["gente" if k == "gente" else "objeto"]; bons = []
                for o in p.get(k, []):
                    if o.get(tipo) not in nomes: o[tipo] = (difflib.get_close_matches(str(o.get(tipo)), nomes, 1, .8) or [None])[0]
                    if o[tipo]: bons.append(o)
                p[k] = bons
            if not cenas.existe(p.get("lugar"), N): p["lugar"] = (difflib.get_close_matches(str(p.get("lugar")), N["lugar"], 1, .7) or ["liso"])[0]
            ids = {g.get("id", g["quem"]) for g in p["gente"]}
            if str(p["lugar"]).startswith("banheiro"): p["objetos"] = [o for o in p["objetos"] if o["tipo"] != "espelho"]  # esse lugar já tem espelho
            p["textos"] = [x for x in p.get("textos", []) if x.get("tipo") != "balao" or x.get("de") in ids]; p["sons"] = [s for s in p.get("sons", []) if s.get("som") in cenas.SONS]
            for o in p["objetos"]:
                if o.get("com") and o["com"] not in ids: o.pop("com")
        # cenas em ordem, nenhuma com menos de 1 segundo
        ini = [(t["ini"], pl[0])] + sorted(((q, p) for p in pl[1:] if (q := cenas.quando(p.get("em"), t, t["ini"])) is not None and q > t["ini"] + .9), key=lambda x: x[0])
        bons = []
        for q, p in ini:
            if bons and q - bons[-1][0] < 1 or t["fim"] - q < 1 and bons: continue
            bons.append((q, p))
        # cena longa demais: corta para outro enquadramento da mesma coisa, no começo de uma frase ou palavra
        teto = 6 if formato == "longo" else 4.5; k = 0
        while k < len(bons):
            a, p = bons[k]; b = bons[k + 1][0] if k + 1 < len(bons) else t["fim"]
            if b - a > teto and p.get("lugar") != "vinheta":
                pal = [(x, w, i) for i, (x, _, w) in enumerate(t["pal"]) if a + 1.8 < x < b - 1.5 and VOZES(w)]
                frase = [q for q in pal if t["pal"][q[2] - 1][2][-1] in ".!?:,"] or pal
                if frase:
                    x, w, i = min(frase, key=lambda q: abs(q[0] - (a + b) / 2)); vez = sum(norma(v[2]) == norma(w) for v in t["pal"][:i + 1])
                    n = copy.deepcopy(p); n["em"] = VOZES(w) + (f"#{vez}" if vez > 1 else ""); n["textos"] = []; n["sons"] = []; n.pop("entra", None)
                    for o in n["gente"] + n["objetos"]:
                        fim = o.pop("mov", None) or []; [o.update({e: v for e, v in m.items() if e in ("x", "y", "z", "vira")}) for m in fim]
                        for m in o.pop("muda", None) or []: o.update({e: v for e, v in m.items() if e in ("faz", "cara")})
                    alvo = next((g for g in n["gente"] if not g.get("fora")), None); c = p.get("camera") or {}
                    if alvo and c.get("plano") != "perto": n["camera"] = {"plano": "perto", "mira": [alvo.get("x", 0), 1.6 + alvo.get("y", 0), alvo.get("z", 0)], "dist": 2.5, "giro": .25 if k % 2 else -.25}; n["objetos"] = [o for o in n["objetos"] if o.get("com") == alvo.get("id", alvo["quem"]) or o.get("z", 0) < alvo.get("z", 0)]; n["gente"] = [g for g in n["gente"] if g is alvo or g.get("z", 0) <= alvo.get("z", 0)]
                    else: n["camera"] = c | {"dist": round((c.get("dist") or 4.6) * (.72 if k % 2 else 1.25), 1), "giro": .3}
                    # texto e som que já eram da segunda metade vão junto
                    for tipo in ("textos", "sons"):
                        for o in list(p.get(tipo, [])):
                            q = cenas.quando(o.get("em"), t, a)
                            if q is not None and q >= x and isinstance(o.get("em"), str) and (o.get("de") is None or o["de"] in {g.get("id", g["quem"]) for g in n["gente"]}): p[tipo].remove(o); n[tipo].append(o)
                    bons.insert(k + 1, (x, n)); continue
            k += 1
        f["planos"] = [p for _, p in bons]
        for k, (a, p) in enumerate(bons):
            b = bons[k + 1][0] if k + 1 < len(bons) else t["fim"]
            for o in [*p["textos"], *p["sons"], *[m for q in [*p["gente"], *p["objetos"]] for m in [*q.get("mov", []), *q.get("muda", [])]]]:
                q = cenas.quando(o.get("em"), t, a)
                if q is None or not a - .1 <= q <= b - .35: o["em"] = round(min(.4, (b - a) * .3), 2)

    ant = False  # etiqueta em toda cena vira poluição: em cenas seguidas, só fica a segunda se tiver número
    for f in falas:
        for j, p in enumerate(f.get("planos") or []):
            if j == 0 and f.get("capitulo"): ant = True; continue
            tem = [x for x in p.get("textos", []) if x.get("tipo") == "etiqueta"]
            if ant and tem and not any(re.search(r"\d", str(x.get("texto"))) for x in tem): p["textos"] = [x for x in p["textos"] if x not in tem]; tem = []
            ant = bool(tem)


SELOS = {"VERDADE": ("VERDADE", "#2f8a4e"), "LENDA": ("LENDA", "#d0453a"), "RESPOSTA": ("SEM RESPOSTA", "#5a4a9a")}


def enfeita(falas):
    """Abertura de capítulo e carimbos: sempre iguais, então o programa põe sozinho. No roteiro: "capitulo": [1, "A CIDADE"] e "selos": [["LENDA", "Lenda"]]."""
    for f, t in zip(falas, cenas.ensaio(falas)):
        pl = f.get("planos")
        if not pl: continue
        if f.get("capitulo"):
            n, rotulo = f["capitulo"]; pl[0]["entra"] = "cortina"
            pl[0]["textos"] = [{"tipo": "numero", "texto": str(n), "em": 0}, {"tipo": "etiqueta", "texto": rotulo, "em": .3, "cor": "amarelo", "tam": 100}]
        if not f.get("selos"): continue
        for p in pl: p["objetos"] = [o for o in p.get("objetos", []) if not str(o.get("tipo", "")).endswith("_selo")]
        ini = [t["ini"]] + [cenas.quando(p.get("em"), t, t["ini"]) or t["fim"] for p in pl[1:]]
        for nome, palavra in f["selos"]:
            q = cenas.quando(palavra, t, 0)
            if q is None: continue
            j = max(i for i, a in enumerate(ini) if a <= q + .05); p = pl[j]
            if any(str(o.get("tipo")) == "k_selo" for o in p["objetos"]):  # dois carimbos na mesma cena: o segundo ganha uma cena só dele
                ant = [w for a, _, w in t["pal"] if a < q][-1]; vez = sum(norma(w) == norma(ant) for a, _, w in t["pal"] if a < q)
                p = copy.deepcopy(p); p["em"] = re.sub(r"[^\wÀ-ÿ]", "", ant) + (f"#{vez}" if vez > 1 else ""); p["objetos"] = [o for o in p["objetos"] if o.get("tipo") != "k_selo"]; p["textos"] = []; p["sons"] = []; p.pop("entra", None)
                for o in p["gente"] + p["objetos"]: o.pop("mov", None); o.pop("muda", None)
                pl.insert(j + 1, p); ini.insert(j + 1, cenas.quando(p["em"], t, t["ini"]))
            c = p["camera"]; m = c.get("mira") or [0, 1.2, 0]; texto, cor = SELOS[nome]; c["fixo"] = True
            if c.get("plano") in ("perto", "medio", "rosto") or (c.get("dist") or 4.6) < 3.6: c.update(plano="geral", dist=4.6, livre=True, giro=0); m = c["mira"] = [m[0], 1.2, 0]
            p["textos"] = [x for x in p["textos"] if x.get("tipo") != "estouro"]
            p["objetos"].append({"tipo": "k_selo", "x": m[0], "y": round(m[1] - .55, 2), "z": .9, "texto": texto, "abre": palavra, "cor": cor, "fora": True, "esc": .85})
            p["sons"] = [s for s in p.get("sons", []) if s.get("em") != palavra] + [{"em": palavra, "som": "batida"}]


def conserta(R, P):
    """Consertos de posição: contas simples, sem gastar pedido."""
    F, n = {f["id"]: f for f in R["falas"]}, 0
    for g, fid, j, m in P:
        if j >= len(F[fid].get("planos") or []): continue
        p = F[fid]["planos"][j]; ache = lambda q: next((o for o in p["gente"] if o.get("id", o.get("quem")) == q), None)
        if a := re.match(r'"(.+?)" está cortado', m):
            if o := ache(a[1]):
                o["x"] = round(o.get("x", 0) * .6, 2); n += 1
                if p["camera"].get("plano") not in ("geral", "medio"): p["camera"] = {"plano": "geral", "mira": [0, 1.2, 0]}
        elif a := re.match(r'o rosto de "(.+?)" está coberto por (gente|objeto):([^;]+);', m):
            o = ache(a[1]); q = ache(a[3]) if a[2] == "gente" else next((c for c in p["objetos"] if (c.get("id") or c.get("tipo")) == a[3]), None)
            if o and q:
                lado = 1 if q.get("x", 0) >= o.get("x", 0) else -1; q["x"] = round(q.get("x", 0) + .3 * lado, 2); o["x"] = round(o.get("x", 0) - .15 * lado, 2)
                q["z"] = round(min(q.get("z", 0), o.get("z", 0)) - .35, 2); n += 1
        elif re.match(r'o objeto "(.+?)" quase', m):
            if not p["camera"].get("fixo"): p["camera"]["fixo"] = True; n += 1
        elif re.match(r'o objeto "(.+?)" ficou embaixo', m):
            c = p["camera"]; y = (c.get("mira") or [0, 1.2, 0])[1]
            if y > .3: p["camera"] = {"plano": "geral", "livre": True, "fixo": True, "mira": [0, round(y - .45, 2), 0], "dist": round(min(c.get("dist") or 4.2, 4.2), 1)}; n += 1
        elif a := re.match(r'a etiqueta "(.+?)" (?:só repete|é demais)', m):
            p["textos"] = [t for t in p["textos"] if t.get("texto") != a[1]]; n += 1
        elif re.match(r'o texto "(.+?)" cobre o objeto', m):
            c = p["camera"]; y = (c.get("mira") or [0, 1, 0])[1]; c["mira"] = [0, round(y + .25, 2), 0]; c["dist"] = round((c.get("dist") or 4.6) + .5, 1); n += 1
        elif a := re.match(r'o texto "(.+?)" cobre', m):
            for t in p["textos"]:
                if t.get("texto", "").replace("|", " ") == a[1].replace("|", " "):
                    if t["tipo"] == "estouro": t["y"] = .13; n += 1
                    elif t["tipo"] == "etiqueta": t["tam"] = round(t.get("tam", 84) * .8); p["camera"]["mira"] = [0, round((p["camera"].get("mira") or [0, 1.2, 0])[1] + .15, 2), 0]; n += 1
                    else: p["textos"].remove(t); n += 1; break
    return n


def fotos(tela, ep, formato, lado):
    """Uma foto por cena, no momento em que tudo já entrou."""
    return [base64.b64decode(tela.pag.evaluate("t => pega(t, .75)", a + (b - a) * .8)) for a, b, _ in tela.abre(ep, formato)]


def olha(R, fs):
    """O sistema olha as fotos e diz quais cenas não contam o que a frase diz."""
    on = [(f, j) for f in R["falas"] for j in range(len(f["planos"]))]; ruins = []
    for n in range(0, len(on), 40):
        partes = [{"text": "Cada foto é uma cena. Antes dela vem o número e a frase narrada. Seja exigente."}]
        for i, (f, j) in enumerate(on[n:n + 40], n):
            pega = subprocess.run(["convert", "-", "-resize", "420x420", "-quality", "70", "jpg:-"], input=fs[i], capture_output=True).stdout
            ini = f["planos"][j].get("em")
            partes += [{"text": f'CENA {i}. Frase inteira: "{f["texto"]}"' + (f' Esta cena entra na palavra "{ini}".' if ini else " Esta é a primeira cena da frase.")}, {"inlineData": {"mimeType": "image/jpeg", "data": base64.b64encode(pega).decode()}}]
        r = pergunta(partes, """Você confere um desenho animado. Para cada cena, dê "nota" de 0 a 10 para: quem vê a foto entende o trecho da frase? Desconte se o lugar, a época, a roupa ou o objeto não combinam com a história, se falta a coisa principal da frase, se algo está torto, cortado ou no lugar errado, ou se um texto cobre um rosto. Ignore a legenda embaixo.
Responda JSON: [{"cena": 0, "nota": 8, "problema": "curto, diga o que está errado e o que deveria aparecer"}]. Uma linha por cena.""", .2)
        ruins += [(on[int(q["cena"])], q) for q in r if isinstance(q, dict) and str(q.get("cena", "")).isdigit() and int(q["cena"]) < len(on)]
    return ruins


def tenta_olhar(R, fs):
    try: return olha(R, fs)
    except SystemExit as e: print("  sem cota para olhar as fotos:", e, flush=True); return []


def principal(nome, formato):
    ep = Path("episodios") / nome; R = json.loads((ep / "roteiro.json").read_text(encoding="utf-8")); falas = R["falas"]
    alvo = [f for f in falas if f.get("texto") and not f.get("planos")]  # fala que já tem cena (vinheta, tela final) fica como está
    if not alvo: raise SystemExit("Todas as falas já têm cena. Apague as cenas que quer refazer.")
    if not (ep / "index.html").exists(): shutil.copy("episodios/roubo-da-taca/index.html", ep / "index.html")
    R.setdefault("estilo", 2); A = acervo(" ".join(f.get("texto", "") for f in falas), nome.startswith("teste")); T = cenas.ensaio(falas)
    c = collections.Counter(w for p, *_ in A for w in p); peso = collections.defaultdict(lambda: 0, {w: math.log(len(A) / n) for w, n in c.items()})
    guarda = lambda: (ep / "roteiro.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
    with cenas.Tela() as tela:
        N = tela.nomes(); M = manual(N, A, formato, R.get("pecas")); elenco = {}
        historia = "HISTÓRIA INTEIRA\n" + "\n".join(f'{f["id"]}: {f.get("texto", "")}' for f in falas)

        def pede(lote, extra=""):
            ex = {id(q[1]): q for f in lote for q in exemplos(f, A, peso)}
            t = historia + "\n\nEXEMPLOS DE CENAS BOAS DE OUTROS VÍDEOS (imite o jeito, não copie o assunto)\n" + "\n".join(f'fala: "{q[1]["texto"]}"\nplanos: {json.dumps([limpo(p) for p in q[1]["planos"]], ensure_ascii=False)}' for q in ex.values())
            if elenco: t += "\n\nPERSONAGENS JÁ USADOS NESTE VÍDEO (mantenha): " + ", ".join(f"{k} em {v}" for k, v in elenco.items())
            t += f'\n\n{extra}\nMonte as cenas SÓ destas falas:\n' + "\n".join(f'{f["id"]} ({T[falas.index(f)]["fim"] - T[falas.index(f)]["ini"]:.0f} s, tom {f.get("tom", "normal")}): {f["texto"]}' for f in lote) + '\n\nResponda JSON: [{"id": "...", "planos": [cenas]}]'
            try: r = pergunta([{"text": t}], M)
            except SystemExit as e:
                if not extra: raise
                print("  sem cota para refazer:", e, flush=True); return
            arruma(lote, r.get("falas", []) if isinstance(r, dict) else r, N, formato)
            for f in lote:
                for p in f.get("planos", []):
                    for g in p["gente"]: elenco.setdefault(str(g.get("quem")), f["id"])

        for n in range(0, len(alvo), 14):
            print(f"Montando falas {n + 1} a {min(n + 14, len(alvo))} de {len(alvo)}", flush=True); pede(alvo[n:n + 14]); guarda()

        def acerta(voltas=3):
            """Confere, conserta sozinho o que é posição e devolve ao Gemini o resto."""
            for v in range(voltas):
                guarda(); P = cenas.confere(tela, ep, formato)
                for _ in range(3):
                    if not conserta(R, P): break
                    guarda(); P = cenas.confere(tela, ep, formato)
                pior = [q for q in P if q[0] or "divida" in q[3] or "quase não" in q[3] or "nada anda" in q[3] or "atrás da legenda" in q[3] or "igual" in q[3] or "terceira" in q[3]]
                print(f"  conferência {v + 1}: {sum(q[0] for q in P)} graves, {sum(not q[0] for q in P)} avisos", flush=True)
                if not pior or v == voltas - 1: return P
                lote = [f for f in alvo if any(q[1] == f["id"] for q in pior)]
                if not lote: return P
                pede(lote[:20], "Estas falas foram feitas, mas a conferência achou problemas. Refaça as cenas delas corrigindo:\n" + "\n".join(f"- {q[1]}, cena {q[2] + 1}: {q[3]}" for q in pior) + "\nCOMO ESTAVAM:\n" + "\n".join(json.dumps({"id": f["id"], "planos": [limpo(p) for p in f.get("planos", [])]}, ensure_ascii=False) for f in lote[:20]) + "\n")

        P = acerta(); notas = []
        if not any(g for g, *_ in P):
            print("Olhando as fotos", flush=True); notas = tenta_olhar(R, fotos(tela, ep, formato, 420)); ruins = [(f, j, q) for (f, j), q in notas if float(q.get("nota") or 0) < 6 and f in alvo]
            print(f"  {len(ruins)} cenas não contam a frase", flush=True)
            if ruins:
                antes = copy.deepcopy(falas); lote = [f for f in alvo if any(f is x for x, *_ in ruins)]
                pede(lote[:20], "Olhei as fotos destas falas e estas cenas não contam bem a história. Refaça as cenas ruins e mantenha as boas:\n" + "\n".join(f'- {f["id"]}, cena {j + 1}: {q.get("problema")}' for f, j, q in ruins) + "\nCOMO ESTAVAM:\n" + "\n".join(json.dumps({"id": f["id"], "planos": [limpo(p) for p in f["planos"]]}, ensure_ascii=False) for f in lote[:20]) + "\n")
                P = acerta()
                if any(g for g, *_ in P):  # a correção piorou: fica a versão anterior nas falas com defeito
                    for f, a in zip(falas, antes):
                        if any(g and q == f["id"] for g, q, *_ in P): f["planos"] = a["planos"]
                    guarda(); P = cenas.confere(tela, ep, formato)
        guarda(); shutil.copy(ep / "roteiro.json", ep / "cenas-do-sistema.json")
        pasta = ep / "fotos-cenas"; shutil.rmtree(pasta, ignore_errors=True); pasta.mkdir()
        try:
            on = [f'{f["id"]}-{j + 1}' for f in falas for j in range(len(f.get("planos", [])))]
            for o, b in zip(on, fotos(tela, ep, formato, 0)): (pasta / f"{o}.jpg").write_bytes(b)
            a = [x for o in on for x in ("-label", o, str(pasta / f"{o}.jpg"))]
            subprocess.run(["montage", *a, "-tile", "4x4" if formato == "longo" else "8x3", "-geometry", "380x+4+4" if formato == "longo" else "230x+4+4", str(ep / "folha-cenas-%d.jpg")], check=True)
        except (ValueError, subprocess.CalledProcessError) as e: print("sem fotos:", e)
        shutil.rmtree(pasta, ignore_errors=True)
    rel = {"cenas": len(on), "graves": [q[1:] for q in P if q[0]], "avisos": [q[1:] for q in P if not q[0]], "notas": [[f["id"], j + 1, q.get("nota"), q.get("problema")] for (f, j), q in notas], "pedidos": pedidos}
    (ep / "relatorio-cenas.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Pronto: {len(on)} cenas, {len(rel['graves'])} graves, {len(rel['avisos'])} avisos, {pedidos} pedidos ao Google")


if __name__ == "__main__":
    principal(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "curto")
