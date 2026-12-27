"""Folha de fotos: 2 quadros de cada plano, para conferir antes de gravar. Uso: python estudio/fotos.py episodios/NOME SAIDA.jpg
Com FORMATO=longo o vídeo sai deitado, em várias folhas: SAIDA-0.jpg, SAIDA-1.jpg..."""
import base64, functools, http.server, os, subprocess, sys, tempfile, threading
from pathlib import Path
from playwright.sync_api import sync_playwright


class Mudo(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


ep, saida, longo = Path(sys.argv[1]).as_posix(), sys.argv[2], os.environ.get("FORMATO") == "longo"
sv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Mudo, directory="."))
threading.Thread(target=sv.serve_forever, daemon=True).start()
with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
    nav = p.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    pag = nav.new_page(); erros = []
    pag.on("pageerror", lambda e: erros.append(str(e)))
    pag.goto(f"http://127.0.0.1:{sv.server_port}/{ep}/index.html?formato={'longo' if longo else 'curto'}")
    try: pag.wait_for_function("window.pronto", timeout=40000)
    except Exception: raise SystemExit(f"ERRO {ep}: {erros}")
    planos = pag.evaluate("planos"); fs = []
    print(ep, "planos longos:", [(i, round(b - a, 1)) for i, (a, b, _) in enumerate(planos) if b - a > 3.6], "curtos:", [(i, round(b - a, 1)) for i, (a, b, _) in enumerate(planos) if b - a < .8], "fim", round(planos[-1][1], 1))
    for i, (a, b, _) in enumerate(planos):
        for k, f in enumerate((.1 if i == 0 else .35, .88)):
            n = f"{tmp}/{i:03}{k}.jpg"; Path(n).write_bytes(base64.b64decode(pag.evaluate("t => pega(t, .85)", a + (b - a) * f))); fs.append(n)
    if erros: print("ERRO", erros)
    if longo:
        for n in range(0, len(fs), 60):
            rot = [y for q, x in enumerate(fs[n:n + 60]) for y in ("-label", str((n + q) // 2), x)]
            subprocess.run(["montage", *rot, "-tile", "6x", "-geometry", "316x178+2+2", saida.replace(".jpg", f"-{n // 60}.jpg")], check=True)
        raise SystemExit
    subprocess.run(["montage", *fs, "-tile", "12x", "-geometry", "165x293+2+2", saida], check=True)
