"""Mostra cada cena com movimento em 4 momentos, lado a lado. Uma foto só não mostra erro que acontece no meio do caminho.
Uso: python3 estudio/tiras.py episodios/NOME PASTA_DE_SAIDA [curto|longo] [so-movimento|todas]"""
import base64, io, json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
import cenas

if __name__ == "__main__":
    ep, sai = Path(sys.argv[1]), Path(sys.argv[2]); fm = sys.argv[3] if len(sys.argv) > 3 else "curto"; todas = len(sys.argv) > 4 and sys.argv[4] == "todas"; sai.mkdir(parents=True, exist_ok=True)
    R = json.loads((ep / "roteiro.json").read_text(encoding="utf-8")); ap = ep / "tempos-aprovados.json"; T = json.loads(ap.read_text(encoding="utf-8")) if ap.exists() else cenas.ensaio(R["falas"])
    (ep / "tempos.json").write_text(json.dumps(T, ensure_ascii=False), encoding="utf-8"); L, A = (232, 131) if fm == "longo" else (118, 210); col = 2 if fm == "longo" else 4; lin = 12 if fm == "longo" else 7; fim = []
    with cenas.Tela() as t:
        on = [(f["id"], j, p) for f in R["falas"] for j, p in enumerate(f.get("planos") or [])]
        for (i, j, p), (a, b, _) in zip(on, t.abre(ep, fm)):
            if not todas and not any(o.get("mov") for o in p.get("gente", []) + p.get("objetos", [])): continue
            im = Image.new("RGB", (4 * L + 8, A + 18), "white"); ImageDraw.Draw(im).text((3, A + 1), f"{i} cena {j + 1}", fill="black", font=ImageFont.truetype("motor/Poppins-Bold.ttf", 12))
            for k, q in enumerate((.04, .22, .5, .93)): im.paste(Image.open(io.BytesIO(base64.b64decode(t.pag.evaluate("t => pega(t, .7)", a + (b - a) * q)))).convert("RGB").resize((L, A)), (k * L, 0))
            fim.append(im)
        if t.erros: print("ERRO", t.erros[:3])
    for v in sai.glob(f"{ep.name}-tiras-*.jpg"): v.unlink()
    for n in range(0, len(fim), col * lin):
        folha = Image.new("RGB", (col * (4 * L + 8), lin * (A + 18)), "white"); [folha.paste(m, (k % col * (4 * L + 8), k // col * (A + 18))) for k, m in enumerate(fim[n:n + col * lin])]; folha.save(sai / f"{ep.name}-tiras-{n // (col * lin)}.jpg", quality=86)
    print(len(fim), "cenas em", -(-len(fim) // (col * lin)), "folhas")
