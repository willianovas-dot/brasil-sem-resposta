"""Grava uma parte do desenho. Várias máquinas podem gravar partes diferentes ao mesmo tempo.
Uso: python estudio/filma.py episodios/NOME PARTE TOTAL   (cria partes/PARTE.mp4)"""
import base64
import functools
import http.server
import json
import os
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from playwright.sync_api import sync_playwright

FPS, SAIDA, JANELAS = 15, 30, 2
ep, parte, total = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
tempos = json.loads((ep / "tempos.json").read_text(encoding="utf-8"))
quadros = round(tempos[-1]["fim"] * FPS)
de, ate = quadros * parte // total, quadros * (parte + 1) // total


class Mudo(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Mudo, directory="."))
threading.Thread(target=servidor.serve_forever, daemon=True).start()
Path("partes").mkdir(exist_ok=True)


def grava(j):
    a, z = de + (ate - de) * j // JANELAS, de + (ate - de) * (j + 1) // JANELAS
    nome = f"partes/{parte:02}-{j}.mp4"
    with sync_playwright() as p:
        nav = p.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pag = nav.new_page()
        pag.on("pageerror", lambda e: print("ERRO", e, flush=True))
        pag.goto(f"http://127.0.0.1:{servidor.server_port}/{ep.as_posix()}/index.html?formato={os.environ.get('FORMATO', 'curto')}")
        pag.wait_for_function("window.pronto", timeout=120000)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg",
                               "-i", "-", "-r", str(SAIDA), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", nome],
                              stdin=subprocess.PIPE)
        for n in range(a, z):
            ff.stdin.write(base64.b64decode(pag.evaluate("t => pega(t)", n / FPS)))
        ff.stdin.close()
        nav.close()
        if ff.wait():
            raise SystemExit("o ffmpeg falhou")
    return nome


t0 = time.time()
with ThreadPoolExecutor(JANELAS) as ex:
    print(list(ex.map(grava, range(JANELAS))), f"{ate - de} quadros em {time.time() - t0:.0f} s")
