"""Voz do Gemini (Google), pela chave grátis do segredo GEMINI_API_KEY.
Manda o roteiro inteiro num pedido só: a entonação fica natural e o limite grátis do dia rende mais.
Depois um programa que transcreve (faster-whisper) acha a hora de cada palavra, para a legenda e os desenhos."""
import base64
import difflib
import io
import json
import os
import re
import shutil
import subprocess
import time
import unicodedata
import urllib.error
import urllib.request

import numpy as np
import soundfile as sf

SR = 24000
URL = os.environ.get("GEMINI_URL", "https://generativelanguage.googleapis.com/v1beta/interactions")
MODELO = "gemini-3.8-flash-tts"
JEITO = ("Narrador brasileiro, português do Brasil, sotaque neutro de São Paulo. Voz grave, natural e misteriosa, "
         "como quem conta um segredo a um amigo. Mantém a voz grave e baixa do começo ao fim, mesmo nas frases com exclamação. Ritmo fluido, com pausas curtas de suspense e leve ironia nas brincadeiras.")
limpa = lambda s: re.sub(r"[^a-z0-9]", "", "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c)))
frases_de = lambda t: re.split(r"(?<=[.!?])\s+", t)


def pede(texto, voz):
    chave = os.environ.get("GEMINI_API_KEY", "").strip()
    if not chave:
        raise SystemExit("Falta o segredo GEMINI_API_KEY no GitHub para usar a voz do Gemini.")
    corpo = json.dumps({"model": MODELO, "input": [{"type": "user_input", "content": [{"type": "text", "text": texto, "annotations": [{"type": "speech_metadata", "style": JEITO}]}]}],
                        "response_format": {"type": "audio"}, "generation_config": {"speech_config": [{"voice": voz.capitalize()}]}}).encode()
    for n in range(4):
        try:
            r = urllib.request.Request(URL, corpo, {"x-goog-api-key": chave, "Content-Type": "application/json"})
            with urllib.request.urlopen(r, timeout=420) as x:
                d = json.load(x)
            sons = [c["data"] for s in d.get("steps", []) if s.get("type") == "model_output" for c in s.get("content", []) if c.get("type") == "audio"]
            if not sons:
                raise SystemExit("O Gemini respondeu sem áudio.")
            som, sr = sf.read(io.BytesIO(base64.b64decode(sons[-1])), dtype="float32")
            som = som if som.ndim == 1 else som[:, 0]
            if sr != SR:
                from scipy.signal import resample_poly
                som = resample_poly(som, SR, sr).astype("float32")
            return som
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "replace")
            print(f"Gemini: erro {e.code}: {msg[:300]}")
            if e.code in (400, 401, 403, 404):
                raise SystemExit("O Gemini recusou o pedido. Confira a chave GEMINI_API_KEY.")
            if e.code == 429 and ("PerDay" in msg or "per day" in msg):
                raise SystemExit("Acabou o limite grátis de hoje do Gemini. Grave de novo amanhã.")
        except (OSError, ValueError) as e:
            print("Gemini:", type(e).__name__)
        if n < 3:
            time.sleep(35 * (n + 1))
    raise SystemExit("O Gemini não gravou agora: limite grátis ou serviço ocupado. Tente mais tarde.")


def escuta(som):
    from faster_whisper import WhisperModel
    from scipy.signal import resample_poly
    m = WhisperModel("small", device="cpu", compute_type="int8")
    seg, _ = m.transcribe(resample_poly(som, 2, 3).astype("float32"), language="pt", word_timestamps=True, condition_on_previous_text=False)
    return [(w.word.strip(), w.start, w.end) for s in seg for w in s.words]


def pausas_de(som, passo=SR // 100):
    e = np.array([np.sqrt(np.mean(som[i:i + passo] ** 2)) for i in range(0, len(som) - passo, passo)])
    quieto, saida, k = e < max(.004, .05 * np.percentile(e, 95)), [], 0
    while k < len(quieto):
        f = k
        while f < len(quieto) and quieto[f]:
            f += 1
        if f - k >= 6:
            saida.append((k / 100, f / 100))
        k = max(f, k + 1)
    return saida


def alinha(frases, som, ouvidas):
    """Hora de começo e fim de cada palavra do roteiro. Devolve também a nota da transcrição."""
    pal = [(i, p) for i, f in enumerate(frases) for p in f.split()]
    a, b = [limpa(p) for _, p in pal], [limpa(w[0]) for w in ouvidas]
    # posição em letras -> hora, ancorada nas palavras iguais
    pos, letras = [], 0
    for p in a:
        pos.append((letras, letras + max(1, len(p)))); letras += max(1, len(p)) + 1
    xs, ys, certas = [0], [ouvidas[0][1]], 0
    for g in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(g.size):
            ini, fim = ouvidas[g.b + k][1:]
            if a[g.a + k] and ini >= ys[-1] - .02:
                xs += [pos[g.a + k][0] + .01, pos[g.a + k][1]]; ys += [max(ini, ys[-1]), max(fim, ini, ys[-1])]; certas += 1
    xs.append(letras); ys.append(max(ouvidas[-1][2], ys[-1]))
    hora = lambda x: float(np.interp(x, xs, ys))
    t = [[hora(i + .01), hora(f)] for i, f in pos]
    # o fim de cada frase vai para a pausa mais próxima
    pausas, limites, ult = pausas_de(som), [], 0.0
    for n in range(len(pal) - 1):
        if pal[n][0] == pal[n + 1][0]:
            continue
        meio = (t[n][1] + t[n + 1][0]) / 2
        perto = [p for p in pausas if p[0] > ult + .05 and p[0] - .55 <= meio <= p[1] + .55]
        if perto:
            p = min(perto, key=lambda p: max(0, p[0] - meio, meio - p[1]) - .25 * min(.6, p[1] - p[0]))
        else:
            p = (max(meio, ult + .06),) * 2
            print("sem pausa clara depois de:", frases[pal[n][0]][-50:])
        limites.append(p); ult = p[1]
    return pal, t, limites, certas / max(1, sum(map(bool, a)))


def poda(textos, som, ouvidas):
    """A voz às vezes inventa ou repete uma frase. Se ela disse 5 palavras seguidas ou mais que não estão no roteiro, com pausa antes e depois, corta só esse pedaço.
    Não gasta outro pedido. Sem pausa clara dos dois lados, não corta: só avisa."""
    a, b = [limpa(p) for t in textos for p in t.split()], [limpa(w[0]) for w in ouvidas]
    pausas = pausas_de(som)
    for g, _, _, k, l in reversed(difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()):
        if g != "insert" or l - k < 5 or k == 0:
            continue
        frase = " ".join(w[0] for w in ouvidas[k:l])
        antes = [p for p in pausas if abs((p[0] + p[1]) / 2 - (ouvidas[k - 1][2] + ouvidas[k][1]) / 2) < .7]
        fim = ouvidas[l][1] if l < len(ouvidas) else ouvidas[l - 1][2]
        depois = [p for p in pausas if abs((p[0] + p[1]) / 2 - (ouvidas[l - 1][2] + fim) / 2) < .7]
        if not antes or not depois:
            print("ATENÇÃO: a voz disse uma frase que não está no roteiro, confira:", frase); continue
        c, d = (sum(max(x, key=lambda p: p[1] - p[0])) / 2 for x in (antes, depois))
        if d - c < 1:
            continue
        print(f"cortei uma frase que a voz inventou ({d - c:.1f} s):", frase)
        som = np.concatenate([som[:int(c * SR)], som[int(d * SR):]])
        ouvidas = ouvidas[:k] + [(w, x - (d - c), y - (d - c)) for w, x, y in ouvidas[l:]]
        pausas = pausas_de(som)
    return som, ouvidas


def espalha(lista):
    """A transcrição às vezes não ouve um trecho: as palavras dele ficam espremidas num instante, a legenda some e uma palavra vizinha fica "comprida".
    Divide o tempo desse trecho entre as palavras, pelo tamanho delas. A voz não muda."""
    n, i, feitos = len(lista), 0, 0
    while i < n:
        j = i
        while j < n and lista[j][1] - lista[j][0] < .05: j += 1
        if j - i < 3:
            i = max(j, i + 1); continue
        normal = lambda k: .2 + .06 * len(lista[k][2])
        a = min([k for k in range(max(0, i - 5), i) if lista[k][1] - lista[k][0] > 2.5 * normal(k)] or [max(0, i - 1)])
        b = max([k for k in range(j, min(n, j + 3)) if lista[k][1] - lista[k][0] > 2.5 * normal(k)] or [j - 1])
        t0, t1 = lista[a][0], max(lista[b][1], lista[min(b + 1, n - 1)][0])
        peso = [len(lista[k][2]) + 2 + (6 if lista[k][2][-1] in ".!?" else 0) for k in range(a, b + 1)]; t = t0
        for k, q in zip(range(a, b + 1), peso):
            d = (t1 - t0) * q / sum(peso); fala = d * (len(lista[k][2]) + 2) / q
            lista[k][0], lista[k][1] = round(t, 3), round(t + fala, 3); t += d
        feitos += 1; i = b + 1
    return feitos


def tudo(falas, voz):
    """Grava as falas (até 2.600 letras por pedido) e devolve {id: (som, palavras)}."""
    lotes, saida = [[]], {}
    for f in falas:
        if lotes[-1] and sum(len(x["texto"]) for x in lotes[-1]) + len(f["texto"]) > 2600:
            lotes.append([])
        lotes[-1].append(f)
    for lote in lotes:
        som = pede("\n\n".join(f["texto"] for f in lote), voz)
        if len(lotes) == 1 and 88 < len(som) / SR < 125 and shutil.which("ffmpeg"):  # Short: até uns 88 segundos, sem mudar o tom
            v = min(1.12, len(som) / SR / 88)
            r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={v:.3f}", "-f", "f32le", "-"], input=som.tobytes(), capture_output=True, check=True)
            som = np.frombuffer(r.stdout, "float32").copy()
            print(f"acelerei {v:.2f}x para caber no Short")
        som, ouvidas = poda([f["texto"] for f in lote], som, escuta(som))
        dono = [(f["id"], s) for f in lote for s in frases_de(f["texto"])]
        pal, t, limites, nota = alinha([s for _, s in dono], som, ouvidas)
        for vez in range(2):  # às vezes a voz repete ou inventa uma frase: aí uma palavra fica "comprida" demais. Pede a leitura de novo.
            ruim = [(pal[k][1], round(q - p, 1)) for k, (p, q) in enumerate(t) if q - p > 2.6]
            if not ruim or len(lotes) == 1:
                break
            print("frase a mais perto de:", ruim, "- gravando este trecho de novo")
            som = pede("\n\n".join(f["texto"] for f in lote), voz); som, ouvidas = poda([f["texto"] for f in lote], som, escuta(som))
            pal, t, limites, nota = alinha([s for _, s in dono], som, ouvidas)
        else:
            print("ATENÇÃO: confira o áudio, pode ter frase repetida.")
        print(f"voz {voz}: {len(som) / SR:.1f} s, {nota:.0%} das palavras reconhecidas")
        print("ouvi:", " ".join(w[0] for w in ouvidas))
        if nota < .7:
            raise SystemExit("A leitura saiu diferente do texto. Grave de novo.")
        cheio = np.where(np.abs(som) > .006)[0]
        ini = [cheio[0] / SR] + [p[1] for p in limites]
        fim = [p[0] for p in limites] + [cheio[-1] / SR]
        vaos = [i - f for i, f in zip(ini[1:], fim)]
        antes = [min(.16, ini[0])] + [min(.16, v / 2) for v in vaos]  # folga dentro da própria pausa: nunca corta o começo nem o fim da palavra
        depois = [min(.3, v / 2) for v in vaos] + [min(.35, len(som) / SR - fim[-1])]
        ganho = min(.09 / np.sqrt(np.mean(som[np.abs(som) > .01] ** 2)), .95 / np.abs(som).max())
        for f in lote:
            meus = [i for i, d in enumerate(dono) if d[0] == f["id"]]
            partes, lista, c = [], [], 0.0
            if f is falas[0]:  # um respiro antes da primeira palavra: o celular costuma comer o comecinho do som
                partes.append(np.zeros(int(.25 * SR), "float32")); c = len(partes[0]) / SR
            for i in meus:
                a, b = max(0, ini[i] - antes[i]), fim[i] + depois[i]
                x = som[int(a * SR):int(b * SR)] * ganho
                n = min(len(x) // 2, SR // 200)
                x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
                dur, ps = len(x) / SR, [k for k, (q, _) in enumerate(pal) if q == i]
                voz_ini, voz_fim = ini[i] - a, max(ini[i] - a + .1, dur - depois[i])
                ant = voz_ini
                for j, k in enumerate(ps):
                    p0 = voz_ini if j == 0 else ant
                    p1 = voz_fim if j == len(ps) - 1 else min(voz_fim, max(p0 + .02, t[k + 1][0] - a))
                    lista.append([c + p0, c + p1, pal[k][1]]); ant = p1
                vao = vaos[i] if i < len(vaos) else .3
                usado = depois[i] + (antes[i + 1] if i < len(vaos) else 0)
                quer = max(f.get("pausa", .25) if i == meus[-1] else .12, min(.6, vao))
                pausa = np.zeros(int(max(0, quer - usado) * SR), "float32")
                partes += [x, pausa]
                c += dur + len(pausa) / SR
            if espalha(lista): print("legenda refeita em um trecho que a transcrição não ouviu:", f["id"])
            saida[f["id"]] = (np.concatenate(partes), lista)
    return saida
