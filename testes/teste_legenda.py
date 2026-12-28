"""A legenda não pode sumir quando a transcrição não ouve um trecho."""
import re, sys, unittest
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
s = (RAIZ / "estudio/voz_gemini.py").read_text(encoding="utf-8")
esp = {}; exec(s[s.index("def espalha"):s.index("def tudo(")], esp); espalha = esp["espalha"]


class Legenda(unittest.TestCase):
    def test_espremidas(self):
        l = [[0, .4, "veio"], [.4, 3, "primeiro?"], [3, 3.9, "A"], [3.9, 4, "de"]] + [[4, 4, w] for w in "Guaratinguetá, ou o susto do espelho?".split()] + [[4.2, 4.8, "Provavelmente,"]]
        self.assertEqual(espalha(l), 1); self.assertTrue(all(b - a > .05 for a, b, _ in l)); self.assertTrue(all(x[1] <= y[0] + .01 for x, y in zip(l, l[1:])))
    def test_normal_nao_mexe(self):
        l = [[0, .4, "um"], [.4, .8, "dois"], [.8, .82, "a"], [.82, 1.3, "três"]]; antes = [list(x) for x in l]; self.assertEqual(espalha(l), 0); self.assertEqual(l, antes)


if __name__ == "__main__":
    unittest.main()
