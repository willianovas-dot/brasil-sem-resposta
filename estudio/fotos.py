"""Folha de fotos: 2 quadros de cada plano, para conferir antes de gravar. Uso: python estudio/fotos.py episodios/NOME SAIDA.jpg"""
import base64, functools, http.server, subprocess, sys, tempfile, threading
from pathlib import Path
from playwright.sync_api import sync_playwright


class Mudo(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


ep, saida = Path(sys.argv[1]).as_posix(), sys.argv[2]
sv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Mudo, directory="."))
threading.Thread(target=sv.serve_forever, daemon=True).start()
with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
    nav = p.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    pag = nav.new_page(); erros = []
    pag.on("pageerror", lambda e: erros.append(str(e)))
    pag.goto(f"http://127.0.0.1:{sv.server_port}/{ep}/index.html")
    try: pag.wait_for_function("window.pronto", timeout=40000)
    except Exception: raise SystemExit(f"ERRO {ep}: {erros}")
    planos = pag.evaluate("planos"); fs = []
    print(ep, "planos longos:", [(i, round(b - a, 1)) for i, (a, b, _) in enumerate(planos) if b - a > 3.6], "curtos:", [(i, round(b - a, 1)) for i, (a, b, _) in enumerate(planos) if b - a < .8], "fim", round(planos[-1][1], 1))
    for i, (a, b, _) in enumerate(planos):
        for k, f in enumerate((.1 if i == 0 else .35, .88)):
            n = f"{tmp}/{i:02}{k}.jpg"; Path(n).write_bytes(base64.b64decode(pag.evaluate("t => pega(t, .85)", a + (b - a) * f))); fs.append(n)
    if erros: print("ERRO", erros)
    subprocess.run(["montage", *fs, "-tile", "12x", "-geometry", "165x293+2+2", saida], check=True)
