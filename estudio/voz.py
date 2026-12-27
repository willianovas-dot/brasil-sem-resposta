"""Grava a narração de um episódio e calcula o tempo de cada palavra.
Uso: python estudio/voz.py episodios/NOME   (cria voz.wav e tempos.json)
Vozes: faber, cadu, jeff (Piper, treinadas com brasileiros, dados CC0), pm_alex (Kokoro) ou orion (voz oficial do Grok, paga por letra; precisa do segredo XAI_API_KEY).
misterio: voz grave e gratuita, criada por descrição com o Qwen3-TTS (Apache 2.0); o jeito dela está em estudio/voz-misterio.flac. Não é a voz de ninguém.
No ensaio (RAPIDO=1) a orion e a misterio são trocadas pela faber."""
import difflib
import io
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import lfilter, resample_poly

ep = Path(sys.argv[1])
arq = ep / "roteiro.json"
dados = json.loads((arq if arq.exists() else ep / "falas.json").read_text(encoding="utf-8"))
tem = any(f["id"] == "vinheta" for f in dados["falas"])
if ep.name != "vinheta" and not ep.name.startswith("capa-") and tem != (os.environ.get("FORMATO", "longo" if tem else "curto") == "longo"):
    raise SystemExit("Vídeo longo precisa da vinheta (estudio/poe_vinheta.py) e Short não pode ter.")
GROK, letras = ("orion",), 0
certa, marca = ep / "voz-aprovada.flac", ep / "tempos-aprovados.json"
if certa.exists() and marca.exists():  # voz que o dono do canal já ouviu e aprovou: não grava outra
    t = json.loads(marca.read_text(encoding="utf-8"))
    if [" ".join(p[2] for p in x["pal"]) for x in t] != [" ".join(f["texto"].split()) for f in dados["falas"]]:
        raise SystemExit("O texto mudou depois da aprovação da voz. Apague voz-aprovada.flac e tempos-aprovados.json.")
    som, sr = sf.read(certa)
    sf.write(ep / "voz.wav", som, sr)
    (ep / "tempos.json").write_text(json.dumps(t, ensure_ascii=False), encoding="utf-8")
    print("Usando a voz aprovada")
    raise SystemExit(0)
pronuncia, voz, vel = dados.get("pronuncia", {}), dados["voz"], dados.get("velocidade", 1)
if voz in (*GROK, "misterio") and os.environ.get("RAPIDO"):
    voz = "faber"
if voz in GROK:
    chave_grok, SR = os.environ.get("XAI_API_KEY", "").strip(), 24000
    if not chave_grok:
        raise SystemExit("Falta o segredo XAI_API_KEY no GitHub para usar a voz " + voz + ".")
elif voz == "misterio":
    SR, motor = 24000, None  # só carrega se precisar gravar: juntar as partes não usa o modelo
elif voz.startswith("pm_"):
    from kokoro_onnx import Kokoro
    SR, motor = 24000, Kokoro("modelos/kokoro-v1.0.onnx", "modelos/voices-v1.0.bin")
    diz = lambda s: motor.create(s, voice=voz, speed=vel, lang="pt-br")[0]
else:
    from piper_tts import PiperVoice, SynthesisConfig
    motor = PiperVoice.load(f"modelos/vits-piper-pt_BR-{voz}-medium/pt_BR-{voz}-medium.onnx")
    SR = motor.config.sample_rate

# tom: (duração, variação da voz, variação do ritmo, altura em %)
TONS = {"normal": (1.04, .75, .85, 0), "animado": (.98, .9, .95, 4), "ironico": (1.1, .85, .95, 1), "suspense": (1.18, .6, .8, -4), "serio": (1.12, .6, .8, -2), "surpresa": (1.02, .95, .95, 5)}
OUVIDO = Path("modelos/sherpa-onnx-whisper-small")
ouvinte = None
if voz not in GROK and not voz.startswith("pm_") and OUVIDO.exists() and not os.environ.get("RAPIDO"):  # um programa que transcreve escolhe a gravação mais clara
    import sherpa_onnx as so
    ouvinte = so.OfflineRecognizer.from_whisper(encoder=f"{OUVIDO}/small-encoder.int8.onnx", decoder=f"{OUVIDO}/small-decoder.int8.onnx", tokens=f"{OUVIDO}/small-tokens.txt", language="pt", num_threads=2)
notas, ouvido = [], [""]


def clareza(som, frase):
    limpa = lambda s: re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFD", s.lower()))
    st = ouvinte.create_stream()
    st.accept_waveform(SR, np.concatenate([np.zeros(SR // 4, "float32"), som, np.zeros(SR // 2, "float32")]))
    ouvinte.decode_stream(st)
    ouvido[0] = st.result.text.strip()
    return difflib.SequenceMatcher(None, limpa(frase), limpa(st.result.text), autojunk=False).ratio()


def grok(fala, tom):
    """Pede uma frase à voz do Grok e devolve o som. Cada letra custa, então só repete se o serviço falhar."""
    global letras
    ritmo = {"suspense": .94, "serio": .96, "animado": 1.06, "surpresa": 1.04}.get(tom, 1) * vel
    corpo = json.dumps({"text": fala, "voice_id": voz, "language": "pt-BR", "speed": round(min(1.5, max(.7, ritmo)), 2), "output_format": {"codec": "wav", "sample_rate": SR}}).encode()
    for n in range(5):
        try:
            r = urllib.request.Request(os.environ.get("XAI_URL", "https://api.grok.com/v1/tts"), corpo, {"Authorization": "Bearer " + chave_grok, "Content-Type": "application/json", "User-Agent": "BrasilSemResposta/1.0"})
            with urllib.request.urlopen(r, timeout=90) as x:
                som, sr = sf.read(io.BytesIO(x.read()), dtype="float32")
            letras += len(fala)
            som = som if som.ndim == 1 else som[:, 0]
            return som if sr == SR else resample_poly(som, SR, sr).astype("float32")
        except urllib.error.HTTPError as e:
            if e.code in (401, 402, 403):
                raise SystemExit("O Grok recusou a chave ou acabou o crédito. Confira no console do Grok.")
            if e.code not in (429, 500, 502, 503) or n == 4:
                raise SystemExit(f"O Grok deu erro {e.code} na voz.")
        except (OSError, RuntimeError):
            if n == 4:
                raise SystemExit("O serviço de voz do Grok não respondeu.")
        time.sleep(2 ** n)


REF = "Em mil novecentos e oitenta e três, a taça da Copa do Mundo sumiu, no Rio de Janeiro. O vidro era à prova de balas... mas ninguém precisou quebrar o vidro. E a cópia? Estava bem guardada. Dentro do cofre. Até hoje, ninguém sabe onde a taça foi parar."


def misterio(fala, frase, tom, vezes=4):
    """Lê o trecho inteiro de uma vez, para a entonação ficar natural. Grava mais de uma vez e fica com a leitura mais fiel, contando as perguntas."""
    global motor
    import subprocess, zlib, torch
    if motor is None:
        from qwen_tts import Qwen3TTSModel
        m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.float32)
        motor = (m, m.create_voice_clone_prompt(ref_audio="estudio/voz-misterio.flac", ref_text=REF))
    melhor, teto = None, 3 + len(fala) * .13  # mais comprido que isso é porque travou
    for n in range(vezes):
        torch.manual_seed(zlib.crc32(frase.encode()) % 99991 + n)
        w, sr = motor[0].generate_voice_clone(text=fala, language="Portuguese", voice_clone_prompt=motor[1], max_new_tokens=int(teto * 12.5) + 12)
        som = np.asarray(w[0], "float32").squeeze()
        nota = 1
        if ouvinte:
            nota = clareza(som, frase) - .04 * abs(frase.count("?") - ouvido[0].count("?"))  # a pergunta tem que soar como pergunta
        nota -= .3 if len(som) / sr > teto else 0
        if melhor is None or nota > melhor[0]:
            melhor = (nota, som, ouvido[0])
        if nota > .96:
            break
    notas.append((round(melhor[0], 2), f"{frase[:70]} -> {melhor[2][:90]}"))
    ritmo = 1.1 * vel * {"suspense": .96, "serio": .97, "animado": 1.05, "surpresa": 1.04}.get(tom, 1)
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", f"atempo={ritmo:.3f}", "-f", "f32le", "-ar", str(SR), "-"], input=melhor[1].tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, "float32").copy()


def corta(som, frases):
    """Acha, no som do parágrafo, onde acaba cada frase: escolhe as pausas mais perto do lugar esperado. None se não der para confiar."""
    n, passo = len(frases) - 1, SR // 100
    e = np.array([np.sqrt(np.mean(som[i:i + passo] ** 2)) for i in range(0, len(som) - passo, passo)])
    quieto, pausas, k = e < max(.012, .06 * np.percentile(e, 95)), [], 0
    while k < len(quieto):
        f = k
        while f < len(quieto) and quieto[f]:
            f += 1
        if f - k >= 12 and k > 10 and f < len(quieto) - 10:  # 0,12 s ou mais
            pausas.append((k, f))
        k = max(f, k + 1)
    peso = np.cumsum([len(re.sub(r"\W", "", x)) + 6 for x in frases])
    alvos, cortes = [peso[i] / peso[-1] * len(e) for i in range(n)], []
    if len(pausas) < n:
        return None
    # programação dinâmica: pausa longa e perto do alvo custa menos
    custo = lambda i, p: abs((p[0] + p[1]) / 2 - alvos[i]) / len(e) - .12 * min(1, (p[1] - p[0]) / 60)
    T = [[(custo(0, p), None) for p in pausas]]
    for i in range(1, n):
        T.append([min(((T[-1][a][0] + custo(i, p), a) for a in range(b)), default=(9, None)) for b, p in enumerate(pausas)])
    b = min(range(len(pausas)), key=lambda q: T[-1][q][0])
    for i in range(n - 1, -1, -1):
        if b is None or abs((pausas[b][0] + pausas[b][1]) / 2 - alvos[i]) > .16 * len(e):
            return None
        cortes.append(pausas[b])
        b = T[i][b][1]
    return [(a * passo, z * passo) for a, z in cortes[::-1]]


def brilho(x, f=3000, ganho=4.5, q=.9):  # realça as consoantes
    A, w = 10 ** (ganho / 40), 2 * np.pi * f / SR
    al = np.sin(w) / (2 * q)
    b, a = np.array([1 + al * A, -2 * np.cos(w), 1 - al * A]), np.array([1 + al / A, -2 * np.cos(w), 1 - al / A])
    return lfilter(b / a[0], a / a[0], x).astype("float32")


def fonetica(frase):
    for nome, som in pronuncia.items():
        frase = re.sub(rf"\b{re.escape(nome)}\b", lambda _: som, frase)
    return frase


def grava(frase, tom):
    fala = fonetica(frase)
    if voz in GROK or voz == "misterio":
        som = grok(fala, tom) if voz in GROK else misterio(fala, frase, tom)
        som = som * min(.09 / np.sqrt(np.mean(som[np.abs(som) > .01] ** 2)), .95 / np.abs(som).max())
    elif voz.startswith("pm_"):
        som = diz(fala)
    else:
        dur, ns, nw, alt = TONS[tom]
        k, melhor = 1 + alt / 100, None
        for _ in range(8 if ouvinte else 1):
            som = np.concatenate([c.audio_float_array for c in motor.synthesize(fala, SynthesisConfig(length_scale=dur * k / vel, noise_scale=ns, noise_w_scale=nw))])
            som = resample_poly(som, 100, 100 + alt).astype("float32") if alt else som
            n = clareza(som, frase) if ouvinte else 1
            if melhor is None or n > melhor[0]:
                melhor = (n, som)
            if n > .985:
                break
        notas.append((round(melhor[0], 2), frase))
        som = brilho(melhor[1])
        som = som * min(.09 / np.sqrt(np.mean(som[np.abs(som) > .01] ** 2)), .95 / np.abs(som).max())
    cheio = np.where(np.abs(som) > 0.012)[0]
    return som[max(0, cheio[0] - SR // 50):cheio[-1] + SR // 20]


def grava_fala(f):
    """Devolve o som da fala e o tempo de cada palavra, contado do começo da fala."""
    partes, lista, t = [], [], 0.0
    frases = re.split(r"(?<=[.!?])\s+", f["texto"])  # frase por frase: a legenda não se perde da voz
    tons = f.get("tom", "normal")
    tons = [tons] * len(frases) if isinstance(tons, str) else tons
    if len(tons) != len(frases):
        raise SystemExit(f"fala {f['id']}: {len(frases)} frases e {len(tons)} tons")
    inteiros = []
    if voz == "misterio" and 1 < len(frases) <= 6:
        todo = grava(f["texto"], tons[0])
        if c := corta(todo, frases):
            ini = [0] + [z for _, z in c]
            fim = [a for a, _ in c] + [len(todo)]
            inteiros = [(todo[a:b], min((z - b) / SR, .6)) for a, b, z in zip(ini, fim, fim[:0] + [z for _, z in c] + [len(todo)])]
        else:
            print(f"{f['id']}: não achei as pausas, gravei frase por frase")
    for i, frase in enumerate(frases):
        som = inteiros[i][0] if inteiros else grava(frase, tons[i])
        pausa = np.zeros(int(((max(.18, inteiros[i][1]) if inteiros else f.get("respira", 0.28)) if i < len(frases) - 1 else f.get("pausa", 0.25)) * SR), "float32")
        palavras = frase.split()
        pesos = [len(re.sub(r"\W", "", p)) * (2.2 if p[0].isdigit() else 1) + 1.6 + (1.8 if p[-1] in ":,.!?" else 0) for p in palavras]
        a, dur = t, len(som) / SR
        for p, w in zip(palavras, pesos):
            b = a + dur * w / sum(pesos)
            lista.append([a, b, p])
            a = b
        partes += [som, pausa]
        t += dur + len(pausa) / SR
    return np.concatenate(partes), lista


falas, pasta = dados["falas"], Path("voz-partes")
if len(sys.argv) > 3:  # python estudio/voz.py EP PARTE TOTAL: grava só uma parte das falas
    pasta.mkdir(exist_ok=True)
    for f in [f for f in falas if "silencio" not in f][int(sys.argv[2])::int(sys.argv[3])]:
        som, lista = grava_fala(f)
        if letras:
            print(f"{f['id']}: {letras} letras pagas até aqui")
        np.savez(pasta / f"{f['id']}.npz", som=som, lista=json.dumps(lista), texto=f["texto"])
    for n, frase in sorted(notas)[:5]:
        print(f"  clareza {n:.2f}  {frase}")
    raise SystemExit(0)
partes, tempos, t = [], [], 0.0
for f in falas:
    guardada = pasta / f"{f['id']}.npz"
    if "silencio" in f:  # vinheta: só música
        som, lista = np.zeros(int(f["silencio"] * SR), "float32"), []
    elif guardada.exists() and str((g := np.load(guardada))["texto"]) == f["texto"]:
        som, lista = g["som"], json.loads(str(g["lista"]))
    else:
        som, lista = grava_fala(f)
    dur = len(som) / SR
    tempos.append({"id": f["id"], "ini": round(t, 3), "fim": round(t + dur, 3), "pal": [[round(t + a, 3), round(t + b, 3), p] for a, b, p in lista]})
    partes.append(som)
    t += dur
sf.write(ep / "voz.wav", np.concatenate(partes), SR)
(ep / "tempos.json").write_text(json.dumps(tempos, ensure_ascii=False), encoding="utf-8")
print(f"Narração ({voz}): {t:.1f} s")
for n, frase in sorted(notas)[:5]:
    print(f"  clareza {n:.2f}  {frase}")
