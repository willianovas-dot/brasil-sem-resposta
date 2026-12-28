import json, sys, os, numpy as np, soundfile as sf
sys.path.insert(0, "estudio"); import voz_gemini as g
os.makedirs("amostras", exist_ok=True); f = json.load(open("episodios/bateau-mouche/roteiro.json"))["falas"]
for v in sys.argv[1:]:
    try:
        s = g.tudo(f, v); x = np.concatenate([s[k["id"]][0] for k in f]); sf.write(f"amostras/{v}.flac", x, g.SR); print("REAL", v, "ok", round(len(x) / g.SR, 1), flush=True)
    except SystemExit as e: print("REAL", v, "falhou:", e, flush=True)
