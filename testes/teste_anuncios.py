"""Confere a conta que separa visualização paga de visualização de graça."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "estudio"))
import numeros


class Anuncios(unittest.TestCase):
    def test_separa_o_que_foi_pago(self):
        r = numeros.separa([["SHORTS", 50, 10], ["ADVERTISING", 120, 61.4], ["YT_SEARCH", 30, 20]])
        self.assertEqual((r["pagas"], r["pagas_min"], r["medidas"]), (120, 61, 200)); self.assertEqual(r["origens"][0], ["Anúncios pagos", 120])
    def test_conta_mesmo_fora_das_6_maiores(self):
        r = numeros.separa([[f"X{i}", 100 - i, 1] for i in range(8)] + [["ADVERTISING", 2, 1]])
        self.assertEqual(r["pagas"], 2); self.assertEqual(len(r["origens"]), 6)
    def test_sem_anuncio(self):
        self.assertEqual(numeros.separa([])["pagas"], 0)


if __name__ == "__main__":
    unittest.main()
