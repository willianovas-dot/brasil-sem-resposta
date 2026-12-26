"""Coloca a vinheta do canal num vídeo longo, logo depois do gancho. Se a voz já foi aprovada, só abre espaço nela.
Uso: python estudio/poe_vinheta.py episodios/NOME ID_DA_FALA   (entra depois dessa fala)"""
import json, sys
from pathlib import Path
import numpy as np, soundfile as sf
ep, depois = Path(sys.argv[1]), sys.argv[2]
arq = ep / "roteiro.json"; R = json.loads(arq.read_text(encoding="utf-8"))
if any(f["id"] == "vinheta" for f in R["falas"]):
    raise SystemExit("Este vídeo já tem a vinheta.")
V = json.loads(Path("episodios/vinheta/roteiro.json").read_text(encoding="utf-8"))["falas"][0]
i = next(n for n, f in enumerate(R["falas"]) if f["id"] == depois) + 1
flac, marca = ep / "voz-aprovada.flac", ep / "tempos-aprovados.json"
if flac.exists():
    T = json.loads(marca.read_text(encoding="utf-8")); a, sr = sf.read(flac); d = V["silencio"]; t = T[i - 1]["fim"]; n = round(t * sr)
    sf.write(flac, np.concatenate([a[:n], np.zeros(round(d * sr)), a[n:]]), sr)
    for x in T[i:]:
        x["ini"], x["fim"] = round(x["ini"] + d, 3), round(x["fim"] + d, 3); x["pal"] = [[round(p + d, 3), round(q + d, 3), w] for p, q, w in x["pal"]]
    T.insert(i, {"id": "vinheta", "ini": t, "fim": round(t + d, 3), "pal": []}); marca.write_text(json.dumps(T, ensure_ascii=False), encoding="utf-8")
R["falas"].insert(i, V); arq.write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8"); print("Vinheta colocada depois da fala", depois)
