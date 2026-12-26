"""Grava a narração de um episódio e calcula o tempo de cada palavra.
Uso: python estudio/voz.py episodios/NOME   (cria voz.wav e tempos.json)
Vozes: faber, cadu, jeff (Piper, treinadas com brasileiros, dados CC0) ou pm_alex (Kokoro)."""
import json
import re
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

ep = Path(sys.argv[1])
arq = ep / "roteiro.json"
dados = json.loads((arq if arq.exists() else ep / "falas.json").read_text(encoding="utf-8"))
pronuncia, voz, vel = dados.get("pronuncia", {}), dados["voz"], dados.get("velocidade", 1)
if voz.startswith("pm_"):
    from kokoro_onnx import Kokoro
    SR, motor = 24000, Kokoro("modelos/kokoro-v1.0.onnx", "modelos/voices-v1.0.bin")
    diz = lambda s: motor.create(s, voice=voz, speed=vel, lang="pt-br")[0]
else:
    from piper_tts import PiperVoice, SynthesisConfig
    motor = PiperVoice.load(f"modelos/vits-piper-pt_BR-{voz}-medium/pt_BR-{voz}-medium.onnx")
    SR, cfg = motor.config.sample_rate, SynthesisConfig(length_scale=1 / vel)
    diz = lambda s: np.concatenate([c.audio_float_array for c in motor.synthesize(s, cfg)])


def grava(frase):
    for nome, som in pronuncia.items():
        frase = re.sub(rf"\b{re.escape(nome)}\b", lambda _: som, frase)
    som = diz(frase)
    cheio = np.where(np.abs(som) > 0.012)[0]
    return som[max(0, cheio[0] - SR // 50):cheio[-1] + SR // 20]


partes, tempos, t = [], [], 0.0
for f in dados["falas"]:
    ini, lista = t, []
    frases = re.split(r"(?<=[.!?])\s+", f["texto"])  # frase por frase: a legenda não se perde da voz
    for i, frase in enumerate(frases):
        som = grava(frase)
        pausa = np.zeros(int((0.28 if i < len(frases) - 1 else f.get("pausa", 0.25)) * SR), "float32")
        palavras = frase.split()
        pesos = [len(re.sub(r"\W", "", p)) * (2.2 if p[0].isdigit() else 1) + 1.6 + (1.8 if p[-1] in ":,.!?" else 0) for p in palavras]
        a, dur = t, len(som) / SR
        for p, w in zip(palavras, pesos):
            b = a + dur * w / sum(pesos)
            lista.append([round(a, 3), round(b, 3), p])
            a = b
        partes += [som, pausa]
        t += dur + len(pausa) / SR
    tempos.append({"id": f["id"], "ini": round(ini, 3), "fim": round(t, 3), "pal": lista})
sf.write(ep / "voz.wav", np.concatenate(partes), SR)
(ep / "tempos.json").write_text(json.dumps(tempos, ensure_ascii=False), encoding="utf-8")
print(f"Narração ({voz}): {t:.1f} s")
