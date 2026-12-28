"""Mostra os nomes prontos para usar no roteiro. Uso: python estudio/nomes.py"""
import functools, http.server, threading
from playwright.sync_api import sync_playwright


class Mudo(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


sv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Mudo, directory="."))
threading.Thread(target=sv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    pag = p.chromium.launch().new_page(); pag.goto(f"http://127.0.0.1:{sv.server_port}/README.md")
    r = pag.evaluate("""async () => { const c = await import('/motor/cenario.js'), e = await import('/motor/elenco.js'); for (const f of ['extra', 'extra2', 'extra3', 'leva-a', 'leva-b', 'leva-c', 'longo-prato', 'leva-d', 'leva-e', 'longo-baloes', 'longo-cobras', 'longo-semana']) await import(`/motor/${f}.js`);
      return { LUGARES: Object.keys(c.lugares), OBJETOS: Object.keys(c.objetos), GENTE: Object.keys(e.FIG), FAZ: Object.keys(e.acoes), CARA: Object.keys(e.caras), ENFEITES: Object.keys(e.extras) }; }""")
    for k, v in r.items(): print(f"{k}: {', '.join(v)}\n")
