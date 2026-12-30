"""Dá vida às cenas paradas: quem está parado entra andando, olha para o lado ou dá um pulinho na palavra forte; objeto sozinho surge crescendo.
Não mexe em cena que já tem "mov", em fala séria, ou com "calmo": true no roteiro (caso com morte), não usa pulinho, e nunca deixa um personagem encostar no outro.
Uso: python3 estudio/anima.py episodios/NOME [curto|longo]    (pode rodar de novo: só mexe no que ainda está parado)"""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import cenas

FIXOS = {"sentado", "agachado", "engatinha", "sentado_cinema", "c_debrucos", "a_senta_chao", "a_cavalga", "b_treme", "escava", "b_cava", "anda", "corre", "marcha", "a_dirige", "a_puxa", "b_rende"}  # presos ao lugar, ou já andam


def anima(falas, T, formato, calmo=False):
    lado, conta, antes, n, ultima = 1, 0, None, 0, -9; longe = 1.9 if formato == "longo" else .95
    for f, t in zip(falas, T):
        pl = f.get("planos") or []
        if not f.get("texto") or not t["pal"]: antes = None; continue
        serio = calmo or set(f["tom"] if isinstance(f.get("tom"), list) else [f.get("tom")]) <= {"serio"}
        ini = [t["ini"]] + [cenas.quando(p.get("em"), t, t["ini"]) or t["fim"] for p in pl[1:]] + [t["fim"]]
        for j, p in enumerate(pl):
            G, O = p.get("gente") or [], p.get("objetos") or []; dur = ini[j + 1] - ini[j]
            chave = (p["lugar"], frozenset(g["quem"] for g in G)); mesma = chave == antes; antes = chave
            if dur < 1.5 or any(o.get("mov") for o in G + O): continue
            conta += 1; novo = copy.deepcopy(p); c = p.get("camera") or {}
            if G:
                livres = [g for g in novo["gente"] if g.get("faz") not in FIXOS and not g.get("fora") and not g.get("y") and not g.get("muda")]
                if not livres or p["lugar"] == "k_mesa" and len(G) == 1 and conta % 2: continue
                g = livres[-1] if len(livres) > 1 else livres[0]; x, v = g.get("x", 0), g.get("vira", 0) or 0
                fala_logo = any(isinstance(o.get("em"), (int, float)) and o["em"] < .75 for o in p.get("textos", []) if o.get("tipo") == "balao")
                entra = not mesma and c.get("plano") not in ("perto", "rosto") and dur > 2.1 and not fala_logo and p["lugar"] != "k_mesa" and conta - ultima > 2  # entrar andando sempre igual cansa: no máximo uma a cada três
                if entra:
                    L = (1 if x > .15 else -1 if x < -.15 else lado); lado = -lado
                    for q in novo["gente"]:  # vem do lado em que não há ninguém no caminho
                        if q is not g and abs(q.get("z", 0) - g.get("z", 0)) < .8 and (q.get("x", 0) - x) * L > 0: L = -L; break
                    if any(q is not g and abs(q.get("z", 0) - g.get("z", 0)) < .8 and (q.get("x", 0) - x) * L > 0 for q in novo["gente"]) or any((o.get("x", 0) - x) * L > 0 and abs(o.get("z", 0) - g.get("z", 0)) < .6 and not o.get("com") for o in O): entra = False
                if entra:
                    ultima = conta; t1 = .75 if formato == "longo" else .6
                    g["muda"] = [{"em": t1, "faz": g.get("faz", "parado"), "cara": g.get("cara", "normal")}]
                    g |= {"faz": "anda", "ritmo": 1.4, "x": round(x + L * longe * .75, 2), "vira": -1.2 * L, "mov": [{"em": 0, "dur": t1, "jeito": "reto", "x": x}, {"em": t1, "dur": .22, "vira": v}]}
                elif g.get("cara") in ("festa", "grito", "assustado", "feliz", "maroto") and not serio:
                    g["mov"] = [{"em": round(min(.45, dur * .25), 2), "dur": .34, "y": 0, "arco": .16}] + ([{"em": round(dur * .62, 2), "dur": .34, "y": 0, "arco": .12}] if g.get("cara") in ("festa", "grito") and dur > 2.4 else [])
                elif c.get("plano") not in ("perto", "rosto"):
                    g["mov"] = [{"em": round(dur * .22, 2), "dur": .45, "vira": round(v + (.38 if conta % 2 else -.38), 2)}, {"em": round(dur * .66, 2), "dur": .45, "vira": v}]
                else: continue
            elif len(O) == 1 and not str(O[0]["tipo"]).endswith("_selo") and not O[0].get("com"):
                o = novo["objetos"][0]; e = o.get("esc", 1); o |= {"esc": round(e * .5, 2), "mov": [{"em": .02, "dur": .4, "jeito": "pula", "esc": e}]}
            else: continue
            if cenas.batidas(novo, t, ini[j], ini[j + 1]): continue
            pl[j] = novo; n += 1
    return n


if __name__ == "__main__":
    ep = Path(sys.argv[1]); fm = sys.argv[2] if len(sys.argv) > 2 else "curto"; a = ep / "roteiro.json"; R = json.loads(a.read_text(encoding="utf-8")); ap = ep / "tempos-aprovados.json"
    T = json.loads(ap.read_text(encoding="utf-8")) if ap.exists() else cenas.ensaio(R["falas"]); print("cenas que ganharam movimento:", anima(R["falas"], T, fm, R.get("calmo")))
    a.write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8"); print(cenas.qualidade(R)[1])
