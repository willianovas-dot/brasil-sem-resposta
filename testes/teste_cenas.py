"""O conferidor de cenas tem de achar os defeitos colocados de propósito e deixar passar uma cena boa."""
import copy, json, sys, unittest
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "estudio"))
import cenas, embalagem, montador
N = {"lugar": ["praca", "liso"], "objeto": ["livro"], "gente": ["narrador", "chefe"], "faz": ["fala"], "cara": ["feliz"]}
BOA = {"falas": [{"id": "f1", "texto": "O chefe chegou cedo na praça. Depois ele abriu o livro velho.", "planos": [
    {"lugar": "praca", "camera": {"plano": "geral"}, "gente": [{"quem": "chefe", "x": 0, "faz": "fala", "cara": "feliz"}], "objetos": [], "textos": [{"tipo": "balao", "de": "chefe", "texto": "OI", "em": "cedo"}]},
    {"em": "Depois", "lugar": "praca", "camera": {"plano": "geral"}, "gente": [], "objetos": [{"tipo": "livro"}], "textos": []}]}]}


class Cenas(unittest.TestCase):
    def ve(self, muda=lambda p: None):
        R = copy.deepcopy(BOA); muda(R["falas"][0]["planos"]); return " ".join(m for *_, m in cenas.papel(R, cenas.ensaio(R["falas"]), N))
    def test_frase_pulada(self):
        t = lambda d: [{"id": "f", "pal": [[i * d, (i + 1) * d, w] for i, w in enumerate("O segundo fez a mesma coisa.".split())]}]
        self.assertTrue(cenas.engolidas(t(.12))); self.assertEqual(cenas.engolidas(t(.3)), [])
    def test_boa(self): self.assertEqual(self.ve(), "")
    def test_nome_errado(self): self.assertIn("objeto que não existe", self.ve(lambda p: p[1]["objetos"][0].update(tipo="xis")))
    def test_palavra_errada(self): self.assertIn("não está na fala", self.ve(lambda p: p[1].update(em="banana")))
    def test_texto_fora_da_cena(self): self.assertIn("fora desta cena", self.ve(lambda p: p[0]["textos"][0].update(em="livro")))
    def test_balao_sem_dono(self): self.assertIn("balão de quem não está", self.ve(lambda p: p[0]["textos"][0].update(de="narrador")))
    def test_vazia(self): self.assertIn("cena vazia", self.ve(lambda p: p[1].update(lugar="liso", objetos=[])))
    def test_um_entra_no_outro(self):
        dois = lambda fim: (lambda p: p[0].update(textos=[], gente=[{"quem": "chefe", "x": -1, "faz": "fala", "cara": "feliz", "mov": [{"em": 0, "dur": 1, "x": fim}]}, {"quem": "narrador", "x": .6, "faz": "fala", "cara": "feliz"}]))
        self.assertIn("entrar no corpo", self.ve(dois(.4))); self.assertNotIn("entrar no corpo", self.ve(dois(-.4)))
    def test_comeco(self):
        def ve(texto, ini, fm="longo"):
            anda = {"lugar": "praca", "gente": [{"quem": "chefe", "faz": "corre"}]}; F = [{"id": "g", "texto": texto, "planos": [anda]}, {"id": "p1", "texto": "Era uma vez?", "capitulo": [1, "A"], "planos": [anda]}]
            return " ".join(m for g, m in embalagem.comeco({"falas": F}, [{"id": "g", "ini": 0, "fim": ini, "pal": []}, {"id": "p1", "ini": ini, "fim": ini + 5, "pal": []}], fm) if g)
        self.assertEqual(ve("Um boi voou no Recife!", 20), ""); self.assertIn("só começa em 1:07", ve("Um boi voou no Recife!", 67)); self.assertIn("data ou introdução", ve("Em 1644, um boi voou.", 20)); self.assertIn("data ou introdução", ve("Hoje a gente vai ver um caso.", 20, "curto"))
    def test_segunda_vez(self): self.assertIsNone(cenas.quando("chefe#2", cenas.ensaio(BOA["falas"])[0], 0))
    def test_conserta_posicao(self):
        R = copy.deepcopy(BOA); g = R["falas"][0]["planos"][0]["gente"][0]; g["x"] = 2
        self.assertEqual(montador.conserta(R, [(1, "f1", 0, '"chefe" está cortado na borda da tela; x')]), 1); self.assertLess(g["x"], 2)
    def test_carimbo_e_capitulo(self):
        F = copy.deepcopy(BOA["falas"]); F[0] |= {"capitulo": [1, "A PRAÇA"], "selos": [["LENDA", "velho"], ["VERDADE", "livro"]]}
        montador.enfeita(F); montador.enfeita(F); pl = F[0]["planos"]
        self.assertEqual(sum(o["tipo"] == "k_selo" for p in pl for o in p["objetos"]), 2); self.assertEqual(pl[0]["textos"][1]["texto"], "A PRAÇA")
    def test_regras_inteiras(self):
        for r in json.loads((RAIZ / "estudio/regras-cenas.json").read_text(encoding="utf-8")): self.assertTrue(r["id"] and r["errado"] and r["certo"])


if __name__ == "__main__":
    unittest.main()
