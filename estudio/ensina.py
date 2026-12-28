"""O Claude ensina o sistema. Cada correção vira uma regra que o montador lê antes de montar o próximo vídeo.
1. Corrija as cenas em episodios/NOME/roteiro.json (o original do sistema fica em cenas-do-sistema.json).
2. Para cada erro:  python3 estudio/ensina.py regra NOME FALA CENA "o que estava errado" "como é o certo e por quê"
   Se a regra já existe e ele errou de novo:  python3 estudio/ensina.py denovo NUMERO [NOME]
3. No fim:  python3 estudio/ensina.py fecha NOME     (anota quantas cenas precisaram de correção: é o placar do aprendizado)"""
import json, sys
from datetime import date
from pathlib import Path

REG, PLACAR = Path("estudio/regras-cenas.json"), Path("docs/aprendizado-cenas.json")
le = lambda a: json.loads(Path(a).read_text(encoding="utf-8")) if Path(a).exists() else []
grava = lambda a, d: Path(a).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
curto = lambda p: {k: v for k, v in p.items() if v not in ([], None) and k != "sons"}


def cena(arq, fala, j):
    pl = next((f.get("planos", []) for f in le(arq)["falas"] if f["id"] == fala), [])
    return curto(pl[j]) if j < len(pl) else None


def main(a):
    R = le(REG)
    if a[0] == "regra":
        _, ep, fala, j, errado, certo = a; j = int(j) - 1; b = Path("episodios") / ep
        antes, depois = cena(b / "cenas-do-sistema.json", fala, j), cena(b / "roteiro.json", fala, j)
        novo = {"id": max((r["id"] for r in R), default=0) + 1, "errado": errado, "certo": certo, "vezes": 1, "de": f"{ep} {fala}-{j + 1}", "dia": str(date.today())}
        if antes != depois and depois: novo |= {"antes": antes, "depois": depois}
        grava(REG, R + [novo]); print("regra", novo["id"], "guardada", "com exemplo" if "depois" in novo else "sem exemplo")
    elif a[0] == "denovo":
        r = next(r for r in R if r["id"] == int(a[1])); r["vezes"] += 1; grava(REG, R); print("regra", a[1], "errada", r["vezes"], "vezes")
    elif a[0] == "fecha":
        b = Path("episodios") / a[1]; A, B = ({f["id"]: f.get("planos", []) for f in le(b / n)["falas"]} for n in ("cenas-do-sistema.json", "roteiro.json"))
        total = sum(map(len, A.values())); mudou = sum(1 for f in A for j, p in enumerate(A[f]) if j >= len(B.get(f, [])) or B[f][j] != p) + sum(max(0, len(B[f]) - len(A.get(f, []))) for f in B)
        P = [x for x in le(PLACAR) if x["ep"] != a[1]] + [{"ep": a[1], "dia": str(date.today()), "cenas": total, "corrigidas": mudou, "certas": round(100 * (1 - min(mudou, total) / total)), "regras": len(R)}]
        grava(PLACAR, P); print(P[-1])


if __name__ == "__main__":
    main(sys.argv[1:]) if len(sys.argv) > 2 else print(__doc__)
