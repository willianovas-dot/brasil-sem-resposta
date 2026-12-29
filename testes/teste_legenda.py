"""A legenda não pode sumir quando a transcrição não ouve um trecho."""
import difflib, re, sys, unittest
import numpy as np
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
s = (RAIZ / "estudio/voz_gemini.py").read_text(encoding="utf-8")
esp = {}; exec(s[s.index("def espalha"):s.index("def tudo(")], esp); espalha = esp["espalha"]

SR = 24000
pod = {"np": np, "SR": SR, "difflib": difflib, "limpa": lambda p: re.sub(r"\W", "", p.lower())}
exec(s[s.index("def pausas_de("):s.index("def alinha(")] + s[s.index("def poda("):s.index("def espalha(")], pod); poda = pod["poda"]


class Legenda(unittest.TestCase):
    def test_espremidas(self):
        l = [[0, .4, "veio"], [.4, 3, "primeiro?"], [3, 3.9, "A"], [3.9, 4, "de"]] + [[4, 4, w] for w in "Guaratinguetá, ou o susto do espelho?".split()] + [[4.2, 4.8, "Provavelmente,"]]
        self.assertEqual(espalha(l), 1); self.assertTrue(all(b - a > .05 for a, b, _ in l)); self.assertTrue(all(x[1] <= y[0] + .01 for x, y in zip(l, l[1:])))
    def test_normal_nao_mexe(self):
        l = [[0, .4, "um"], [.4, .8, "dois"], [.8, .82, "a"], [.82, 1.3, "três"]]; antes = [list(x) for x in l]; self.assertEqual(espalha(l), 0); self.assertEqual(l, antes)


class FraseInventada(unittest.TestCase):
    def ouve(self, frases):  # cada palavra dura 0,3 s de som, com 0,4 s de silêncio entre as frases
        som, o, t = [], [], 0.0
        for f in frases:
            for w in f.split():
                som.append(np.full(int(.3 * SR), .2, "float32")); o.append((w, t, t + .3)); t += .3
            som.append(np.zeros(int(.4 * SR), "float32")); t += .4
        return np.concatenate(som), o
    A, B, X = "Eram anos de trabalho.", "Algumas páginas falam outra coisa.", "Foram duzentos e tantos anos assim."
    def test_corta_so_a_inventada(self):
        som, o = self.ouve([self.A, self.X, self.B]); s2, o2 = poda([self.A, self.B], som, o)
        self.assertEqual([w[0] for w in o2], (self.A + " " + self.B).split()); self.assertAlmostEqual((len(som) - len(s2)) / SR, 2.2, delta=.05)
    def test_leitura_certa_fica_igual(self):
        som, o = self.ouve([self.A, self.B]); s2, o2 = poda([self.A, self.B], som, o); self.assertEqual((len(s2), o2), (len(som), o))


if __name__ == "__main__":
    unittest.main()
