"""Faz a capa pronta (desenho + texto + seta) numa chamada só. Uso: python3 estudio/faz_capa.py capa-NOME NOME-DO-EPISODIO [arquivo de saída, padrão capa.jpg]
Em episodios/capa-NOME ficam o roteiro.json (uma cena sem texto) e o textos.json:
{"linhas": [["ELE MOROU", 34, 0, 130, "#ffffff"], ...], "setas": [[[x, y], [curva x, y], [ponta x, y]], ...], "circulos": [[x0, y0, x1, y1]]}  medidas em 1280x720
Regras que funcionam: uma coisa enorme na tela, fundo simples de cor forte, até 3 palavras com um fato, seta ou círculo mostrando onde olhar."""
import base64, functools, http.server, json, math, sys, threading
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

cena, ep = Path("episodios") / sys.argv[1], Path("episodios") / sys.argv[2]
T = json.loads((cena / "textos.json").read_text(encoding="utf-8"))
(cena / "tempos.json").write_text('[{"id": "capa", "ini": 0, "fim": 1.0, "pal": []}]')


class Mudo(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


sv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Mudo, directory="."))
threading.Thread(target=sv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    nav = p.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    pag = nav.new_page(); erros = []; pag.on("pageerror", lambda e: erros.append(str(e)))
    pag.goto(f"http://127.0.0.1:{sv.server_port}/{cena.as_posix()}/index.html?formato=longo")
    try: pag.wait_for_function("window.pronto", timeout=40000)
    except Exception: raise SystemExit(f"ERRO: {erros}")
    im = Image.open(BytesIO(base64.b64decode(pag.evaluate("t => pega(t, .95)", .4)))).convert("RGB").resize((1280, 720), Image.LANCZOS)


def seta(a, c, b, cor="#ff2d20", S=3):
    L = Image.new("RGBA", (1280 * S, 720 * S)); d = ImageDraw.Draw(L)
    P = [tuple((1 - t) ** 2 * a[k] + 2 * t * (1 - t) * c[k] + t * t * b[k] for k in (0, 1)) for t in (i / 60 for i in range(61))]
    g = math.atan2(b[1] - c[1], b[0] - c[0]); h = [(b[0] + 38 * math.cos(g), b[1] + 38 * math.sin(g))] + [(b[0] + 44 * math.cos(g + k), b[1] + 44 * math.sin(g + k)) for k in (2, -2)]
    m = [sum(q[k] for q in h) / 3 for k in (0, 1)]
    for w, k, e in ((40, "#ffffff", 1.35), (24, cor, 1)):
        for x, y in P: d.ellipse([(x - w / 2) * S, (y - w / 2) * S, (x + w / 2) * S, (y + w / 2) * S], fill=k)
        d.polygon([((m[0] + (x - m[0]) * e) * S, (m[1] + (y - m[1]) * e) * S) for x, y in h], fill=k)
    L = L.resize((1280, 720), Image.LANCZOS); im.paste(L, (0, 0), L)


d = ImageDraw.Draw(im)
for c in T.get("circulos", []): d.ellipse(c, outline="#ffffff", width=22); d.ellipse([c[0] + 5, c[1] + 5, c[2] - 5, c[3] - 5], outline="#ffd23d", width=13)
for s, x, y, tam, cor in T["linhas"]: d.text((x, y), s, font=ImageFont.truetype("motor/Anton-Regular.ttf", tam), fill=cor, stroke_width=round(tam * .1), stroke_fill="#17120f")
for a, c, b in T.get("setas", []): seta(a, c, b)
saida = ep / (sys.argv[3] if len(sys.argv) > 3 else "capa.jpg"); im.save(saida, quality=93); print("Capa pronta:", saida)
