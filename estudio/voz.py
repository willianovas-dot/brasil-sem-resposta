"""Grava a narração de um episódio e calcula o tempo de cada palavra.
Uso: python estudio/voz.py episodios/NOME   (cria voz.wav e tempos.json)"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

SR = 24000
ep = Path(sys.argv[1])
arq = ep / "roteiro.json"
dados = json.loads((arq if arq.exists() else ep / "falas.json").read_text(encoding="utf-8"))
pronuncia = dados.get("pronuncia", {})
motor = Kokoro("modelos/kokoro-v1.0.onnx", "modelos/voices-v1.0.bin")
partes, tempos, t = [], [], 0.0
for f in dados["falas"]:
    fala = f["texto"]
    for nome, som in pronuncia.items():
        fala = re.sub(rf"\b{re.escape(nome)}\b", lambda _: som, fala)
    som, _ = motor.create(fala, voice=dados["voz"], speed=dados["velocidade"], lang="pt-br")
    cheio = np.where(np.abs(som) > 0.012)[0]
    som = som[max(0, cheio[0] - 500):cheio[-1] + 1200]
    pausa = np.zeros(int(f.get("pausa", 0.2) * SR), "float32")
    palavras = f["texto"].split()
    pesos = [len(re.sub(r"\W", "", p)) + 1.6 + (1.8 if p[-1] in ":,.!?" else 0) for p in palavras]
    dur, inicio, lista = len(som) / SR, t, []
    for p, w in zip(palavras, pesos):
        fim = inicio + dur * w / sum(pesos)
        lista.append([round(inicio, 3), round(fim, 3), p])
        inicio = fim
    fim = t + dur + len(pausa) / SR
    tempos.append({"id": f["id"], "ini": round(t, 3), "fim": round(fim, 3), "pal": lista})
    partes += [som, pausa]
    t = fim
sf.write(ep / "voz.wav", np.concatenate(partes), SR)
(ep / "tempos.json").write_text(json.dumps(tempos, ensure_ascii=False), encoding="utf-8")
print(f"Narração: {t:.1f} s")
