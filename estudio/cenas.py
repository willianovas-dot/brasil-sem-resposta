"""Confere as cenas de um roteiro sem ninguém olhar: nome errado, palavra que não existe, cena curta demais, cena repetida ou vazia, rosto coberto, gente cortada.
Uso: python3 estudio/cenas.py episodios/NOME [curto|longo]      (sai com erro se achar problema grave)
Quem monta as cenas é o estudio/montador.py. As regras aprendidas ficam em estudio/regras-cenas.json."""
import functools, http.server, json, re, sys, threading, unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
norma = lambda s: re.sub(r"[^a-z0-9 ]", "", "".join(c for c in unicodedata.normalize("NFD", str(s).lower()) if not unicodedata.combining(c))).strip()
CLIMAS = {"tarde", "noite", "chuva", "neblina", "antigo"}  # "lugar@clima"
base = lambda l: str(l or "").split("@")[0]
existe = lambda l, N: base(l) in N["lugar"] and ("@" not in str(l) or str(l).split("@")[1] in CLIMAS)
SONS = {"porta", "toc", "boing", "passos", "torcida", "batida", "chuva", "disco", "jingle"}
CARIMBO = {"k_selo", "b_selo", "c_selo", "carimbo"}  # feitos para cobrir a cara; em outro objeto, ponha "cobre": true
MODULOS = re.findall(r"import '/motor/([\w-]+)\.js'", (RAIZ / "motor/diretor.js").read_text(encoding="utf-8"))


def ensaio(falas):
    """Tempos de mentira, pelo tamanho das palavras: servem para conferir antes de gastar a voz."""
    t, saida = 0.0, []
    for f in falas:
        a, pal = t, []
        for w in f.get("texto", "").split():
            d = .2 + .034 * len(w); pal.append([round(t, 3), round(t + d, 3), w]); t += d
            if w[-1] in ".!?:": t += .28
        t += f["silencio"] if "silencio" in f else f.get("pausa", .3) * .6
        saida.append({"id": f["id"], "ini": round(a, 3), "fim": round(t, 3), "pal": pal})
    return saida


class Tela:
    """O navegador que desenha as cenas. Use com "with"."""
    def __enter__(self):
        from playwright.sync_api import sync_playwright
        class Mudo(http.server.SimpleHTTPRequestHandler):
            def log_message(self, *a): pass
        self.sv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Mudo, directory=str(RAIZ)))
        threading.Thread(target=self.sv.serve_forever, daemon=True).start()
        self.pw = sync_playwright().start()
        self.nav = self.pw.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        self.pag = self.nav.new_page(); self.url = f"http://127.0.0.1:{self.sv.server_port}"; self.erros = []
        self.pag.on("pageerror", lambda e: self.erros.append(str(e)))
        return self

    def __exit__(self, *a):
        self.nav.close(); self.pw.stop(); self.sv.shutdown()

    def nomes(self):
        self.pag.goto(self.url + "/README.md")
        return self.pag.evaluate("""async m => { const c = await import('/motor/cenario.js'), e = await import('/motor/elenco.js'); for (const f of m) await import(`/motor/${f}.js`);
          return { lugar: Object.keys(c.lugares), objeto: Object.keys(c.objetos), gente: Object.keys(e.FIG), faz: Object.keys(e.acoes), cara: Object.keys(e.caras) }; }""", MODULOS)

    def abre(self, ep, formato):
        self.erros.clear(); self.pag.goto(f"{self.url}/{Path(ep).resolve().relative_to(RAIZ).as_posix()}/index.html?formato={formato}")
        try:
            self.pag.wait_for_function("window.pronto", timeout=60000)
        except Exception:
            raise ValueError(self.erros[0] if self.erros else "a cena não abriu")
        return self.pag.evaluate("planos")


def quando(em, fala, base):
    if not isinstance(em, str): return base + (em or 0)
    pal, _, vez = em.partition("#")
    l = [a for a, _, w in fala["pal"] if norma(w) == norma(pal)]
    return l[int(vez or 1) - 1] if len(l) >= int(vez or 1) else None


def lugar_em(o, t, fala, base):
    """Onde a pessoa está no instante t, seguindo os "mov"."""
    v = {k: o.get(k) or 0 for k in "xyz"}
    for m in o.get("mov") or []:
        q0 = quando(m.get("em"), fala, base)
        if q0 is None or t <= q0: continue
        q = min(1, (t - q0) / (m.get("dur") or .4))
        for k in v:
            if k in m: v[k] += (m[k] - v[k]) * q
    return v


def batidas(p, fala, a, b, perto=.6):
    """Pares de pessoas em que uma anda até entrar no corpo da outra."""
    g, P = p.get("gente") or [], []
    for i in range(len(g)):
        for j in range(i + 1, len(g)):
            if not (g[i].get("mov") or g[j].get("mov")): continue
            d = []
            for k in range(41):
                u, w = (lugar_em(o, a + (b - a) * k / 40, fala, a) for o in (g[i], g[j]))
                d.append(9 if abs(u["y"] - w["y"]) > 1 else ((u["x"] - w["x"]) ** 2 + (u["z"] - w["z"]) ** 2) ** .5)
            if min(d) < perto and min(d) < d[0] - .05: P.append((g[i].get("id", g[i].get("quem")), g[j].get("id", g[j].get("quem"))))
    return P


def qualidade(R):
    """Nota de 0 a 10 do desenho: movimento, gente sozinha e parada, lugar repetido. Abaixo de 8 o vídeo ainda não está bom para gravar."""
    P = [p for f in R["falas"] if f.get("texto") for p in f.get("planos") or []]; n = len(P) or 1
    mov = sum(any(o.get("mov") for o in (p.get("gente") or []) + (p.get("objetos") or [])) for p in P) / n
    so = sum(len(p.get("gente") or []) == 1 and not p.get("objetos") and not p["gente"][0].get("mov") and not p["gente"][0].get("muda") for p in P) / n
    L = {}
    for p in P: L[p["lugar"]] = L.get(p["lugar"], 0) + 1
    mais = max(L, key=L.get) if L else ""; rep = L.get(mais, 0) / n; teto = .16 if n > 60 else .3
    nota = round(max(0, 10 - max(0, .45 - mov) * 12 - max(0, so - .15) * 12 - max(0, rep - teto) * 25), 1)
    return nota, f"NOTA DO DESENHO: {nota} de 10 | com movimento {mov:.0%} (meta 45%) | sozinho e parado {so:.0%} (máximo 15%) | lugar mais usado: {mais} {rep:.0%} (máximo {teto:.0%})"


def papel(R, T, N, formato="curto"):
    """O que dá para conferir só lendo. Devolve [(grave, fala, cena, texto)]."""
    P = []; diz = lambda g, f, j, m: P.append((g, f["id"], j, m)); lisos = 0; antes = None; rep = []
    for f, t in zip(R["falas"], T):
        pl = f.get("planos") or []
        if not pl:
            diz(1, f, 0, "a fala não tem cena"); continue
        ini = [t["ini"]]
        for j, p in enumerate(pl[1:], 1):
            q = quando(p.get("em"), t, t["ini"]) if p.get("em") is not None else None
            if q is None: diz(1, f, j, f'a cena começa na palavra "{p.get("em")}", que não está na fala'); q = ini[-1]
            ini.append(q)
        for j, p in enumerate(pl):
            a, b = ini[j], ini[j + 1] if j + 1 < len(ini) else t["fim"]
            if b - a < .7: diz(1, f, j, f"dura só {b - a:.1f} s ou está fora de ordem; junte com a cena vizinha ou mude a palavra de entrada")
            if b - a > (7 if formato == "longo" else 6) and "silencio" not in f: diz(0, f, j, f"dura {b - a:.1f} s; divida em duas cenas")
            if not existe(p.get("lugar"), N): diz(1, f, j, f'lugar que não existe: "{p.get("lugar")}"')
            ids = {g.get("id", g.get("quem")) for g in p.get("gente", [])}
            if len(ids) < len(p.get("gente", [])): diz(1, f, j, "duas pessoas com o mesmo nome na cena; dê um id diferente para cada")
            for g in p.get("gente", []):
                if g.get("quem") not in N["gente"]: diz(1, f, j, f'personagem que não existe: "{g.get("quem")}"')
                for q in [g, *g.get("muda", [])]:
                    if q.get("faz") and q["faz"] not in N["faz"]: diz(1, f, j, f'ação que não existe: "{q["faz"]}"')
                    if q.get("cara") and q["cara"] not in N["cara"]: diz(1, f, j, f'cara que não existe: "{q["cara"]}"')
            for u, w in batidas(p, t, a, b): diz(1, f, j, f'"{u}" anda até entrar no corpo de "{w}"; deixe pelo menos 0.8 entre os dois no fim do "mov", ou faça os dois irem para o mesmo lado')
            for o in p.get("objetos", []):
                if o.get("tipo") not in N["objeto"]: diz(1, f, j, f'objeto que não existe: "{o.get("tipo")}"')
                if o.get("com") and o["com"] not in ids: diz(1, f, j, f'objeto na mão de quem não está na cena: "{o["com"]}"')
            for x in p.get("textos", []):
                if x.get("tipo") == "balao" and x.get("de") not in ids: diz(1, f, j, f'balão de quem não está na cena: "{x.get("de")}"')
                if len(str(x.get("texto", "")).replace("|", " ")) > 34: diz(0, f, j, f'texto comprido na tela: "{x["texto"]}"')
            for s in p.get("sons", []):
                if s.get("som") not in SONS: diz(1, f, j, f'som que não existe: "{s.get("som")}"')
            for o in [*p.get("textos", []), *p.get("sons", []), *[m for q in [*p.get("gente", []), *p.get("objetos", [])] for m in [*q.get("mov", []), *q.get("muda", [])]]]:
                e = o.get("em")
                if isinstance(e, str):
                    q = quando(e, t, a)
                    if q is None: diz(1, f, j, f'usa a palavra "{e}", que não está na fala')
                    elif not a - .15 <= q <= b - .2: diz(1, f, j, f'"{o.get("texto") or o.get("som") or e}" entra na palavra "{e}", que é dita fora desta cena')
            if not p.get("gente") and not p.get("objetos") and not p.get("textos") and p.get("lugar") == "liso": diz(1, f, j, "cena vazia: só o fundo liso")
            for x in p.get("textos", []):
                w = norma(str(x.get("texto", "")).replace("|", " ")).split(); dito = norma(f["texto"]).split(); proprios = {norma(q) for q in re.findall(r"(?<![.!?] )(?<!^)\b[A-ZÀ-Ý][\wÀ-ÿ]+", f["texto"])}
                if x.get("tipo") == "etiqueta" and w and not re.search(r"\d", x["texto"]) and all(q in dito for q in w) and not all(len(q) < 4 or q in proprios for q in w): rep.append((f, j, x["texto"], str(x["texto"])))
            lisos = lisos + 1 if p.get("lugar") == "liso" else 0
            if lisos == 3: diz(0, f, j, "terceira cena seguida em fundo liso; use um lugar de verdade")
            cara = json.dumps([p.get("lugar"), sorted(str(g.get("quem")) + str(g.get("faz")) for g in p.get("gente", [])), sorted(str(o.get("tipo")) for o in p.get("objetos", []))])
            if cara == antes and (p.get("gente") or p.get("objetos")): diz(0, f, j, "igual à cena anterior; mude o lugar, a ação ou o objeto")
            antes = cara
    total = sum(len(f.get("planos") or []) for f in R["falas"])
    com = [(f, j, x["texto"]) for f in R["falas"] for j, p in enumerate(f.get("planos") or []) for x in p.get("textos", []) if x.get("tipo") == "etiqueta" and not re.search(r"\d", str(x.get("texto")))]
    if total > 8 and len(com) > .4 * total:
        for f, j, tx in com[int(.4 * total):]: diz(0, f, j, f'a etiqueta "{tx}" é demais: já há etiqueta em muitas cenas; deixe o desenho contar')
    if total > 8 and not any(o.get("mov") for f in R["falas"] for p in f.get("planos") or [] for o in [*p.get("gente", []), *p.get("objetos", [])]): diz(0, R["falas"][0], 0, 'nada anda no vídeo inteiro; use "mov" em pelo menos uma cena a cada quatro')
    if len(rep) > max(3, .3 * total):  # legenda já mostra a fala: etiqueta igual em toda cena vira poluição
        for f, j, tx, _ in rep[3:]: diz(0, f, j, f'a etiqueta "{tx}" só repete a narração; tire, ou troque por um dado novo ou uma reação')
    return P


def olho(tela, ep, R, formato="curto", so=None):
    """O que só dá para medir desenhando: usa a geometria da cena, não palpite."""
    planos = tela.abre(ep, formato); P = []
    onde = [(f["id"], j) for f in R["falas"] for j in range(len(f.get("planos", [])))]
    for (fid, j), (a, b, _) in zip(onde, planos):
        if so is not None and (fid, j) not in so: continue
        cena = next(f for f in R["falas"] if f["id"] == fid)["planos"][j]
        livre = {"objeto:" + str(o.get("id") or o["tipo"]) for o in cena.get("objetos", []) if o.get("cobre") or o["tipo"] in CARIMBO}
        anda = any(o.get("mov") for o in cena.get("gente", []) + cena.get("objetos", [])); visto = {}; fotos = [.25, .4, .55, .7, .85, .95] if anda else [.3, .6, .92]  # cena com movimento: olha mais momentos
        for k in fotos:
            e = tela.pag.evaluate("t => examina(t)", a + (b - a) * k); W, H = e["W"], e["H"]
            for g in e["gente"]:
                dentro = 0 < g["x"] < W and 0 < g["y"] < H and not g["atras"]
                if g["fora"] and not dentro: continue
                if g["r"] < H * .008: continue
                if not dentro or g["x"] - g["r"] * .5 < 0 or g["x"] + g["r"] * .5 > W or g["y"] - g["r"] * .6 < 0:
                    if not g["fora"]: visto.setdefault(("corte", g["id"], ""), []).append(k)
                    continue
                if g["olha"] > .25 and g["tapa"] >= 2 and max(g["quem"], key=g["quem"].get) not in livre:
                    visto.setdefault(("tapa", g["id"], max(g["quem"], key=g["quem"].get)), []).append(k)
                for tp, tx, x0, y0, x1, y1 in e["textos"]:
                    r = g["r"] * .7; ax, ay = max(0, min(x1, g["x"] + r) - max(x0, g["x"] - r)), max(0, min(y1, g["y"] + r) - max(y0, g["y"] - r))
                    if g["olha"] > .25 and ax * ay > (2 * r) ** 2 * .15: visto.setdefault(("texto", g["id"], tx), []).extend([k] * (2 if ax * ay > (2 * r) ** 2 * .25 else 1))  # texto fica parado: uma vez já é defeito
            for o in e["coisas"]:
                if o["fora"] or o["com"] or o["some"]: continue
                a0, b0, a1, b1 = o["caixa"]
                if not e["gente"]:
                    for tp, tx, x0, y0, x1, y1 in e["textos"]:
                        if max(0, min(x1, a1) - max(x0, a0)) * max(0, min(y1, b1) - max(y0, b0)) > .07 * max(1, (a1 - a0) * (b1 - b0)): visto.setdefault(("tampa", o["id"], tx), []).extend([k, k])
                if not e["gente"] and len(e["coisas"]) == 1 and b0 > H * .57: visto.setdefault(("baixo", o["id"], ""), []).append(k)
                if o["visto"] < .35: visto.setdefault(("sumiu", o["id"], ""), []).append(k)
        for (tipo, quem, por), ks in visto.items():
            if len(ks) < (3 if anda else 2): continue  # passou na frente por um instante: normal
            P.append((int(tipo not in ("sumiu", "tampa", "baixo")), fid, j, {"baixo": f'o objeto "{quem}" ficou embaixo, atrás da legenda; levante o objeto (y maior) ou desça a mira da câmera',
                                  "tampa": f'o texto "{por}" cobre o objeto "{quem}"; suba a mira da câmera ou afaste a câmera',
                                  "sumiu": f'o objeto "{quem}" quase não aparece na tela; ponha "fixo": true na câmera e o objeto mais perto do centro',
                                  "corte": f'"{quem}" está cortado na borda da tela; chegue mais perto do centro (x menor) ou afaste a câmera',
                                  "tapa": f'o rosto de "{quem}" está coberto por {por}; separe os dois no x ou ponha {por} mais atrás (z menor)',
                                  "texto": f'o texto "{por}" cobre o rosto de "{quem}"; suba ou encurte o texto, ou desça a mira da câmera'}[tipo]))
    return P


def engolidas(T):
    """Frase que a voz pulou: a legenda passa depressa demais, porque o áudio dela não existe. Aconteceu no Césio (30/12/2026)."""
    P = []
    for t in T:
        s = []
        for p in t["pal"]:
            s.append(p)
            if p[2][-1] in ".!?":
                if len(s) > 3 and (s[-1][1] - s[0][0]) / sum(len(q[2]) for q in s) < .034: P.append((0, t["id"], 0, f'a voz pode ter pulado a frase "{" ".join(q[2] for q in s)}"; ouça esse trecho antes de aprovar'))
                s = []
    return P


def confere(tela, ep, formato="curto", tempos=None):
    ep = Path(ep); R = json.loads((ep / "roteiro.json").read_text(encoding="utf-8"))
    T = tempos or ensaio(R["falas"]); P = papel(R, T, tela.nomes(), formato) + (engolidas(T) if tempos else [])
    if any(g for g, *_ in P): return P  # nome ou palavra errada: nem adianta desenhar
    (ep / "tempos.json").write_text(json.dumps(T, ensure_ascii=False), encoding="utf-8")
    try:
        return P + olho(tela, ep, R, formato)
    except ValueError as e:
        return P + [(1, R["falas"][0]["id"], 0, f"o desenho não abriu: {e}")]


if __name__ == "__main__":
    ep = Path(sys.argv[1]); formato = sys.argv[2] if len(sys.argv) > 2 else "curto"
    ap = ep / "tempos-aprovados.json"; R = json.loads((ep / "roteiro.json").read_text(encoding="utf-8")); T = json.loads(ap.read_text(encoding="utf-8")) if ap.exists() else ensaio(R["falas"])
    if "so-batidas" in sys.argv:  # rápido, sem navegador: a nuvem roda antes de gastar voz e máquina
        ruim = [(f["id"], j + 1, u, w) for f, t in zip(R["falas"], T) if f.get("planos") for i in [[t["ini"]] + [quando(p.get("em"), t, t["ini"]) or t["fim"] for p in f["planos"][1:]] + [t["fim"]]] for j, p in enumerate(f["planos"]) for u, w in batidas(p, t, i[j], i[j + 1])]
        for q in ruim: print("GRAVE: na fala %s, cena %s, %s entra no corpo de %s" % q)
        print(qualidade(R)[1]); raise SystemExit(1 if ruim else 0)
    with Tela() as t:
        P = confere(t, ep, formato, json.loads(ap.read_text(encoding="utf-8")) if ap.exists() else None)
    for g, f, j, m in P: print("GRAVE" if g else "aviso", f, f"cena {j + 1}:", m)
    print(f"{ep.name}: {sum(g for g, *_ in P)} graves, {sum(not g for g, *_ in P)} avisos")
    print(qualidade(R)[1])
    raise SystemExit(1 if any(g for g, *_ in P) else 0)
