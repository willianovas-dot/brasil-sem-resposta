"""Marca o Short de um tema como em produção em docs/temas.json. Uso: python estudio/tema.py "Nome do tema=pasta" ..."""
import json, sys
p = "docs/temas.json"; t = json.load(open(p, encoding="utf-8")); banco = json.load(open("estudio/banco-de-temas.json", encoding="utf-8"))
for a in sys.argv[1:]:
    nome, pasta = a.split("=")
    x = next((x for x in t if x["nome"] == nome), None)
    if x is None:
        b = next((b for b in banco if b["nome"] == nome), {"nome": nome})
        x = {k: b[k] for k in ("nome", "resumo", "cuidado") if k in b} | {"curto": "na fila", "longo": "na fila"}; t.append(x)
    x["pasta"] = ", ".join(dict.fromkeys(filter(None, x.get("pasta", "").split(", ") + [pasta])))
    if x["curto"] == "na fila": x["curto"] = "em produção"
json.dump(t, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
