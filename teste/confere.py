import json, sys, os
sys.path.insert(0, "estudio"); import voz_gemini as g
guarda = {}; o = g.alinha
def esp(fr, som, ou):
    r = o(fr, som, ou); guarda["r"] = r; return r
g.alinha = esp
for ep in sys.argv[1:]:
    f = json.load(open(f"episodios/{ep}/roteiro.json"))["falas"]; s = g.tudo(f, "algenib"); v = json.load(open("/tmp/verdade.json")); lim = guarda["r"][2]
    er = [max(0, a[0] - v[i + 1][0], v[i][1] - a[1]) for i, a in enumerate(lim)]
    print(f"TESTE {ep}: {len(v)} frases, {len(lim)} cortes, pior erro {max(er):.2f} s, {sum(e > .1 for e in er)} fora; falas {len(s)}/{len(f)}; textos ok {all(' '.join(p[2] for p in s[x['id']][1]) == ' '.join(x['texto'].split()) for x in f)}; tempos ok {all(p[0] <= p[1] for x in f for p in s[x['id']][1])}", flush=True)
