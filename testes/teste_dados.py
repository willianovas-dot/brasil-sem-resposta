"""Confere os dados do canal e se cada episódio está inteiro, sem gravar nada."""
import json, sys, unittest
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
le = lambda a: json.loads((RAIZ / a).read_text(encoding="utf-8"))


class Dados(unittest.TestCase):
    def test_todo_json_abre(self):
        for a in [*RAIZ.glob("docs/*.json"), *RAIZ.glob("episodios/*/*.json"), RAIZ / "agenda.json"]:
            with self.subTest(a.name): json.loads(a.read_text(encoding="utf-8"))
    def test_um_video_num_lugar_so(self):
        l = [x["ep"] for a in ("prontos", "espera", "rejeitados") for x in le(f"docs/{a}.json")]
        self.assertEqual(sorted(l), sorted(set(l)))
    def test_publicar_dentro_das_regras(self):
        for a in RAIZ.glob("episodios/*/publicar.json"):
            with self.subTest(a.parent.name):
                d = json.loads(a.read_text(encoding="utf-8")); self.assertLessEqual(len(d["titulo"]), 100); self.assertLessEqual(len(d["descricao"].encode()), 5000)
    def test_queda_so_quando_pedida(self):
        self.assertIn("format('m{0}', inputs.derruba) == format('m{0}', matrix.parte)", (RAIZ / ".github/workflows/gravar.yml").read_text(encoding="utf-8"))
    def test_fila_tem_aprovacao(self):
        ok = {(a["ep"], a["gravacao"]) for a in le("docs/aprovacoes.json") if a["estado"] == "valida"}
        for x in le("docs/espera.json"): self.assertIn((x["ep"], x["gravacao"]), ok)


if __name__ == "__main__":
    unittest.main()
