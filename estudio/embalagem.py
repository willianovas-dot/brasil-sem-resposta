"""Confere o que faz a pessoa clicar e ficar: capa, título e começo do vídeo. Regras do plano do William (30/12/2026).
Uso: python3 estudio/embalagem.py episodios/NOME [curto|longo] [so-comeco]     (sai com erro se achar GRAVE)
     python3 estudio/embalagem.py episodios/NOME opcoes                         (desenha as 3 capas do tamanho do celular em opcoes.jpg)
Na capa, cada longo tem 3 opções prontas: pastas episodios/capa-NOME, capa-NOME-2 e capa-NOME-3, e um "exame.json" na primeira:
{"escolhida": 1, "quem_nao_conhece_entende": "o que essa pessoa pensa ao ver a capa por 1 segundo", "promessa_cumprida_em": "ID_DA_FALA", "short_ligado": "NOME_DO_SHORT"}
O programa mede o que dá para medir; o exame obriga a pensar no que só dá para julgar olhando."""
import json, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import cenas
from cenas import norma

HISTORIA, VINHETA, NOVIDADE = 22, 18, 65  # segundos
SOLTAS = {"ele", "ela", "eles", "elas", "isso", "isto", "esse", "essa", "este", "esta", "aquilo", "dele", "dela", "la", "ali", "aqui"}
VAZIAS = set("a o as os e de do da dos das em no na nos nas um uma que se por para com foi era nao so ja sem mais ao".split())
DATA = re.compile(r"\b(em|no ano|nos anos|janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro)\b.*(\d{4}|mil (oitocentos|novecentos)|dois mil|anos)", re.I)
le = lambda a: json.loads(Path(a).read_text(encoding="utf-8"))


def comeco(R, T, formato):
    """[(grave, texto)] sobre os primeiros segundos e o ritmo."""
    P = []; F = [(f, t) for f, t in zip(R["falas"], T)]; falas = [(f, t) for f, t in F if f.get("texto")]
    if not falas: return P
    f0, t0 = falas[0]; p0 = (f0.get("planos") or [{}])[0]; frase = re.split(r"(?<=[.!?])\s+", f0["texto"])[0]
    if DATA.search(frase) or re.match(r"(hoje|neste vídeo|olá|oi|vamos|você já ouviu)\b", frase, re.I): P.append((1, f'a primeira frase é data ou introdução: "{frase}"; comece pelo fato mais estranho'))
    if len(frase.split()) > (10 if formato == "curto" else 18): P.append((0, f"a primeira frase tem {len(frase.split())} palavras; encurte"))
    if p0 and not any(o.get("mov") or o.get("faz") in ("corre", "anda", "desespero", "b_pula", "susto", "danca") for o in (p0.get("gente") or []) + (p0.get("objetos") or [])): P.append((1, "nada se mexe na primeira cena; ponha alguém em ação desde o primeiro quadro"))
    if formato != "longo": return P
    v = next((t["ini"] for f, t in F if f["id"] == "vinheta"), None)
    if v is not None and v > VINHETA: P.append((1, f"a vinheta só entra em {v:.0f} s; o máximo é {VINHETA} s"))
    ab = lambda f: f.get("capitulo") or any(x.get("tipo") == "numero" for p in (f.get("planos") or [])[:1] for x in p.get("textos") or [])
    h = next((t["ini"] for f, t in F if ab(f)), None)
    if h is None: P.append((0, "não achei a parte 1 (cartela com número)"))
    elif h > HISTORIA: P.append((1, f"a história só começa em {int(h) // 60}:{int(h) % 60:02d}; o máximo é 0:{HISTORIA}. Corte a explicação do que o vídeo vai mostrar"))
    # a cada minuto precisa de pergunta, carimbo ou parte nova
    ult = 0
    for f, t in falas:
        if "?" in f["texto"] or f.get("selos") or ab(f) or re.search(r"\b(só que|mas |de repente|e aí)", f["texto"], re.I):
            if t["ini"] - ult > NOVIDADE: P.append((0, f"de {ult:.0f} s a {t['ini']:.0f} s não há pergunta nem virada; ponha uma"))
            ult = t["fim"]
    return P


def pastas(ep):
    n = ep.name; base = n.removesuffix("-longo"); cand = [f"capa-{n}", f"capa-{base}", *sorted(p.name for p in ep.parent.glob(f"capa-{base.split('-')[0]}*") if not re.search(r"-\d$", p.name))]
    b = next((c for c in cand if (ep.parent / c / "textos.json").exists()), None)
    return [ep.parent / x for x in ([b, b + "-2", b + "-3"] if b else []) if (ep.parent / x / "textos.json").exists()]


def capa(ep):
    P = []; d = le(ep / "publicar.json"); titulo = d["titulo"].replace("#shorts", "").strip(); L = pastas(ep); alt = le("docs/titulos.json").get(ep.name, []) if Path("docs/titulos.json").exists() else []
    if len(L) < 3: P.append((1, f"só há {len(L)} opção de capa; faça 3 e escolha a mais forte"))
    if len(alt) < 2: P.append((1, "faltam as 3 opções de título (docs/titulos.json)"))
    ex = le(L[0] / "exame.json") if L and (L[0] / "exame.json").exists() else {}
    if not (ex.get("quem_nao_conhece_entende") and ex.get("promessa_cumprida_em")): P.append((1, "falta o exame da capa (exame.json): quem nunca ouviu falar do caso entende em 1 segundo? o vídeo entrega a promessa?"))
    elif ep.joinpath("roteiro.json").exists() and ex["promessa_cumprida_em"] not in {f["id"] for f in le(ep / "roteiro.json")["falas"]}: P.append((1, "a fala que cumpre a promessa da capa não existe no roteiro"))
    if L:
        i = min(len(L), int(ex.get("escolhida", 1))) - 1; ls = le(L[i] / "textos.json")["linhas"]; frase = " ".join(str(l[0]) for l in ls); w = norma(frase).split(); t = set(norma(titulo).split()) - VAZIAS
        if len(w) > 4: P.append((1, f'a capa tem {len(w)} palavras ("{frase}"); o máximo é 4'))
        if ls and min(l[3] for l in ls) < 120: P.append((1, "letra da capa pequena para celular; use 120 ou mais"))
        if set(w) & SOLTAS: P.append((1, f'a capa "{frase}" fala de alguém sem dizer quem ("{sorted(set(w) & SOLTAS)[0]}"); quem não conhece o caso não entende'))
        rep = [x for x in w if x in t and x not in VAZIAS]
        if rep and len(rep) >= len(set(w) - VAZIAS): P.append((1, f'a capa "{frase}" só repete o título'))
    if re.match(r"^[^:]{3,30}: .*\?$", titulo): P.append((0, 'título na fórmula "Tema: pergunta"; prefira um fato que dê curiosidade'))
    if len(titulo) > 62: P.append((0, f"título com {len(titulo)} letras; no celular corta depois de 62"))
    return P


def confere(ep, formato, T=None, so_comeco=False):
    R = le(ep / "roteiro.json"); ap = ep / "tempos-aprovados.json"; T = T or (le(ap) if ap.exists() else cenas.ensaio(R["falas"]))
    P = comeco(R, T, formato) + (capa(ep) if formato == "longo" and not so_comeco and (ep / "publicar.json").exists() else [])
    return round(max(0, 10 - sum(2.5 if g else .5 for g, _ in P)), 1), P


def folha(ep):
    """As opções de capa do tamanho em que aparecem no celular, em cima do fundo escuro do YouTube, com o título embaixo."""
    from PIL import Image, ImageDraw, ImageFont
    d = le(ep / "publicar.json"); alt = [d["titulo"], *le("docs/titulos.json").get(ep.name, [])]; L = pastas(ep); im = Image.new("RGB", (max(1, len(L)) * 340 + 20, 270), "#0f0f0f"); q = ImageDraw.Draw(im); ft = ImageFont.truetype("motor/Poppins-Bold.ttf", 14)
    for i, p in enumerate(L):
        subprocess.run([sys.executable, "estudio/faz_capa.py", p.name, ep.name, f"opcao-{i + 1}.jpg"], check=True); x = 20 + i * 340; im.paste(Image.open(ep / f"opcao-{i + 1}.jpg").resize((320, 180)), (x, 15)); t = alt[i % len(alt)]; k = t.rfind(" ", 0, 38) if len(t) > 38 else len(t)
        q.text((x, 203), f"{i + 1}. {t[:k]}", font=ft, fill="#fff"); q.text((x, 224), t[k:].strip(), font=ft, fill="#fff")
    im.save(ep / "opcoes.jpg", quality=90); print("Olhe:", ep / "opcoes.jpg")


if __name__ == "__main__":
    ep = Path(sys.argv[1])
    if "opcoes" in sys.argv: folha(ep); raise SystemExit
    fm = sys.argv[2] if len(sys.argv) > 2 else "curto"; nota, P = confere(ep, fm, so_comeco="so-comeco" in sys.argv)
    for g, m in P: print("GRAVE" if g else "aviso", m)
    print(f"NOTA DE CLIQUE E COMEÇO: {nota} de 10"); raise SystemExit(1 if any(g for g, _ in P) else 0)
