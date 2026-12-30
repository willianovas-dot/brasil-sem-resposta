"""O crítico: dá nota ao vídeo pronto e diz o que melhorar. Roda na nuvem depois de cada gravação e guarda em docs/qualidade.json.
Olha a capa, o título e o começo (estudio/embalagem.py), o som (começo, meio e fim), picos, tela parada, tela preta e a nota do desenho. Uso: python3 estudio/critica.py episodios/NOME video.mp4"""
import json, re, subprocess, sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import cenas, embalagem

LISTA = Path("docs/qualidade.json")


def ff(*a): return subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *a, "-f", "null", "-"], capture_output=True, text=True).stderr


def som(video, ini=None, dur=None):
    t = ff(*(["-ss", str(ini), "-t", str(dur)] if dur else []), "-i", video, "-vn", "-af", "ebur128=peak=true"); r = t[t.rfind("Summary"):]
    pega = lambda k: float(re.search(k + r":\s+(-?[\d.]+|-inf)", r)[1].replace("-inf", "-99")); return pega("I"), pega("Peak")


def critica(ep, video):
    R = json.loads((ep / "roteiro.json").read_text(encoding="utf-8")); desenho, frase = cenas.qualidade(R); dicas = []
    d = [float(x) for x in re.search(r"Duration: (\d+):(\d+):([\d.]+)", ff("-t", "0.1", "-i", video)).groups()]; D = d[0] * 3600 + d[1] * 60 + d[2]
    geral, pico = som(video); partes = [round(som(video, D * q, min(15, D * .2))[0], 1) for q in (0, .45, .82)]; nota = 10.0
    if not -17.5 <= geral <= -13: nota -= 2; dicas.append(f"Volume geral em {geral:.0f}; o certo é perto de -15.")
    if pico > -.5: nota -= 2; dicas.append("O som está estourando.")
    if max(partes) - min(partes) > 3.5: nota -= 2; dicas.append(f"O volume muda do começo para o fim: {partes}.")
    par = [float(x) for x in re.findall(r"freeze_duration: ([\d.]+)", ff("-i", video, "-an", "-vf", "scale=320:-2,freezedetect=n=0.0008:d=2.5"))]; preto = re.findall(r"black_duration:([\d.]+)", ff("-i", video, "-an", "-vf", "scale=320:-2,blackdetect=d=0.4:pix_th=0.05"))
    if par: nota -= min(2, len(par) * .5); dicas.append(f"{len(par)} trechos com a tela parada (o maior tem {max(par):.0f} s).")
    if preto: nota -= 2; dicas.append(f"{len(preto)} trechos de tela preta.")
    if desenho < 8: dicas.append(frase)
    clique, P = embalagem.confere(ep, "longo" if any(f["id"] == "vinheta" for f in R["falas"]) else "curto"); dicas += [m for g, m in P if g]
    nota = max(0, nota); final = round(nota * .25 + desenho * .35 + clique * .4, 1)  # clique e começo pesam mais: é onde o canal perde gente
    return {"ep": ep.name, "dia": str(date.today()), "nota": final, "clique_e_comeco": clique, "desenho": desenho, "som": round(max(0, nota), 1), "volume": round(geral, 1), "comeco_meio_fim": partes, "segundos": round(D), "melhorar": dicas}


if __name__ == "__main__":
    q = critica(Path(sys.argv[1]), sys.argv[2]); L = json.loads(LISTA.read_text(encoding="utf-8")) if LISTA.exists() else []
    velho = next((x for x in L if x["ep"] == q["ep"]), None)
    if velho: q["nota_anterior"] = velho["nota"]
    LISTA.write_text(json.dumps([x for x in L if x["ep"] != q["ep"]] + [q], ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(q, ensure_ascii=False, indent=1))
