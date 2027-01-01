"""Confere a conta que separa visualização paga de visualização de graça."""
import sys, unittest
from datetime import datetime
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

    def video(self, **k):
        base = int(datetime(2027, 1, 1, 12, tzinfo=numeros.PT).timestamp() // 60)
        v = {"serie": [[base, 0], [base + 600, 100], [base + 2040, 1100]], "nasceu": base} | k
        return v
    def test_sem_anuncio_nada_muda(self):
        v = self.video(pagas=0, medidas=1100); self.assertEqual(numeros.so_de_graca(v), v["serie"])
    def test_tira_so_o_dia_do_anuncio(self):
        v = self.video(pagas=900, medidas=1000, dias_pagos={"2027-01-01": [100, 0], "2027-01-02": [1000, 900]})
        l = numeros.so_de_graca(v); self.assertEqual(round(l[1][1]), 100)  # antes do anúncio, tudo de graça
        self.assertTrue(200 <= l[-1][1] <= 300, l)  # 100 + o pedaço da noite + 10% do dia pago
    def test_dia_ainda_nao_fechado_usa_os_ultimos(self):
        v = self.video(pagas=50, medidas=100, dias_pagos={"2027-01-01": [100, 50]}); self.assertEqual(numeros.parte_paga(v, "2027-01-03"), .5)
    def test_video_anunciado_nao_engana_o_aprendizado(self):
        agora = datetime(2027, 1, 10, 12, tzinfo=numeros.SP); L = []
        for i in range(5):
            pago = i == 0; n = 5000 if pago else 400 + i * 100; nasceu = int(agora.timestamp() // 60) - 5 * 1440
            v = {"id": str(i), "ep": "", "titulo": f"V{i}", "tipo": "curto", "quando": datetime.fromtimestamp(nasceu * 60, numeros.SP).isoformat(), "nasceu": nasceu, "visualizacoes": n, "serie": [[nasceu, 0], [nasceu + 5 * 1440, n]], "pagas": 4900 if pago else 0, "medidas": n}
            v["livre"] = numeros.so_de_graca(v); v["organicas"] = round(v["livre"][-1][1]); L.append(v)
        self.assertEqual(L[0]["organicas"], 100)
        licoes, _ = numeros.aprende(L, agora); self.assertIn("o que mais rende é “V4”", licoes[0]); self.assertIn("O que menos rende é “V0”", licoes[0])


if __name__ == "__main__":
    unittest.main()
