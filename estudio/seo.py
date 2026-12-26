"""Nota de SEO (0 a 100) do título, descrição e tags, antes de publicar.
Uso: python estudio/seo.py episodios/NOME   (sem nome: todos). Grava docs/seo.json, que o app mostra."""
import json, re, sys, unicodedata
from pathlib import Path

norma = lambda s: re.sub(r"[^a-z0-9 ]+", " ", "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c)))


def avalia(d):
    longo, titulo, desc, tags = d.get("tipo") == "longo", d["titulo"].replace("#shorts", "").strip(), d["descricao"], d["tags"]
    chave = d.get("chave") or tags[0]
    k, tt = norma(chave).strip(), norma(titulo)
    hashtags = re.findall(r"#\w+", desc)
    itens = [
        (20, k in tt, f"Pôr “{chave}” no título"),
        (15, k in tt[:len(k) + 14], f"“{chave}” logo no começo do título"),
        (10, 25 <= len(titulo) <= 70, "Título entre 25 e 70 letras"),
        (15, k in norma(desc[:200]), f"“{chave}” nas primeiras linhas da descrição"),
        (10, len(tags) >= 10 and len(",".join(tags)) <= 480, "Pelo menos 10 tags"),
        (10, 3 <= len(hashtags) <= 6, "De 3 a 6 hashtags"),
        (10, "?" in desc and "coment" in norma(desc), "Pergunta para a pessoa comentar"),
        (5, "Fontes:" in desc, "Fontes na descrição"),
        (5, (desc.count("\n0:00 ") == 1) if longo else "#shorts" in d["titulo"], "Capítulos na descrição" if longo else "#shorts no título"),
    ]
    return {"nota": sum(p for p, ok, _ in itens if ok), "chave": chave, "falta": [n for _, ok, n in itens if not ok]}


if __name__ == "__main__":
    arq = Path("docs/seo.json")
    tudo = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
    for p in [Path(sys.argv[1])] if len(sys.argv) > 1 else sorted(Path("episodios").iterdir()):
        if (p / "publicar.json").exists():
            d = json.loads((p / "publicar.json").read_text(encoding="utf-8"))
            tudo[p.name] = avalia(d) | {"titulo": d["titulo"], "tipo": d.get("tipo", "curto")} | ({"titulo_melhor": d["titulo_melhor"]} if "titulo_melhor" in d else {})
            print(p.name, tudo[p.name]["nota"], tudo[p.name]["falta"])
    arq.write_text(json.dumps(tudo, ensure_ascii=False, indent=1), encoding="utf-8")
