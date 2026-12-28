"""A regra que não pode falhar: nada vai ao YouTube sem o "sim" do dono para exatamente aquele vídeo.
Roda numa cópia do projeto, com GitHub e YouTube trocados por imitações. Nada sai para o canal."""
import json, os, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "estudio"))
os.environ.update(GITHUB_REPOSITORY="x/y", DONO="77")
import aprovacao, app, espera, pedidos
EP, RUN, HORA = "teste-lacre", "123", "2099-01-02T12:00"


class Lacre(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); os.chdir(self.t.name)
        os.symlink(RAIZ / "estudio", "estudio"); Path(f"episodios/{EP}").mkdir(parents=True); Path("docs").mkdir()
        self.pub({"titulo": "Um título", "descricao": "Uma descrição", "tags": ["a"], "tipo": "curto"})
        Path(f"episodios/{EP}/capa.jpg").write_bytes(b"capa"); Path("v.mp4").write_bytes(b"video")
        self.issue = {"user": {"id": 77}, "title": f"aprovar {EP} {RUN} {HORA}"}
        self.real = aprovacao.subprocess.run
        aprovacao.subprocess = type("S", (), {"run": staticmethod(lambda *a, **k: subprocess.CompletedProcess(a, 0, json.dumps(self.issue), ""))})
        for a in ("temas", "videos", "espera", "rejeitados", "titulos"):
            Path(f"docs/{a}.json").write_text("{}" if a == "titulos" else "[]")
        self.pronto(); pedidos.guarda = lambda m: None
        self.enviados = []; pedidos.envia = self.envia; self.resposta = None

    def tearDown(self):
        aprovacao.subprocess = subprocess; os.chdir(RAIZ); self.t.cleanup()

    def pub(self, d): Path(f"episodios/{EP}/publicar.json").write_text(json.dumps(d))
    def muda(self, **k): self.pub(json.loads(Path(f"episodios/{EP}/publicar.json").read_text()) | k)
    def pronto(self, run=RUN, video="v.mp4"):
        sys.argv = ["app.py", "pronto", EP, run, "curto", "60", "https://x/v.mp4", aprovacao.digital(video)]
        exec(compile((RAIZ / "estudio/app.py").read_text().replace("Path(__file__).parent", "'.'"), "app.py", "exec"), {"__name__": "__main__"})
    def envia(self, ep, run, q):
        if self.resposta: return False, self.resposta
        try: aprovacao.confere(ep, run, "v.mp4")
        except SystemExit as e: return False, str(e)
        self.enviados.append(ep); return True, "Enviado para teste"
    def pede(self, titulo, corpo="x"): return pedidos.atende({"title": titulo, "body": corpo, "number": 9})[0]
    def aprova(self, corpo="Aprovo"): return self.pede(f"aprovar {EP} {RUN} {HORA}", corpo)
    def barra(self, trecho, run=RUN):
        with self.assertRaises(SystemExit) as e: aprovacao.confere(EP, run, "v.mp4")
        self.assertIn(trecho, str(e.exception))
    def na_fila(self):
        self.resposta = f"O YouTube chegou ao {espera.CHEIO}"; self.assertIn("Guardado", self.aprova()); self.resposta = None
        espera.fechado = lambda: False

    def test_sem_aprovacao(self): self.barra("ainda não aprovou")
    def test_aprovado_passa(self): self.aprova(); self.assertEqual(self.enviados, [EP])
    def test_titulo(self): self.aprova(); self.muda(titulo="Outro"); self.barra("mudaram depois")
    def test_descricao(self): self.aprova(); self.muda(descricao="Outra"); self.barra("mudaram depois")
    def test_tags(self): self.aprova(); self.muda(tags=["b"]); self.barra("mudaram depois")
    def test_capa(self): self.aprova(); Path(f"episodios/{EP}/capa.jpg").write_bytes(b"outra"); self.barra("mudaram depois")
    def test_video(self): self.aprova(); Path("v.mp4").write_bytes(b"outro"); self.barra("não é o mesmo")
    def test_gravacao(self): self.aprova(); self.barra("gravação mudou", "124")
    def test_pedido_de_outra_pessoa(self): self.aprova(); self.issue["user"]["id"] = 5; self.barra("feito pelo dono")
    def test_pedido_de_robo(self): self.aprova(); self.issue["performed_via_github_app"] = {"slug": "robo"}; self.barra("feito pelo dono")
    def test_pedido_de_outro_video(self): self.aprova(); self.issue["title"] = f"aprovar outro {RUN} {HORA}"; self.barra("feito pelo dono")
    def test_so_vale_uma_vez(self): self.aprova(); aprovacao.usada(EP, RUN, "x"); self.barra("ainda não aprovou")
    def test_mudou_antes_do_sim(self): self.muda(titulo="Outro"); self.assertIn("mudaram desde", self.aprova()); self.assertEqual(self.enviados, [])
    def test_tela_velha(self): self.assertIn("mudaram desde", self.aprova("Aprovo\nLacre: " + "0" * 32))
    def test_correcao(self):
        self.assertIn("Pedido guardado", self.pede(f"mudar {EP}", "troque a voz")); self.assertIn("em correção", self.aprova()); self.assertEqual(self.enviados, [])
    def test_correcao_e_versao_nova(self):
        self.pede(f"mudar {EP}", "troque"); self.pronto(); self.aprova(); self.assertEqual(self.enviados, [EP])
    def test_rejeitar_e_voltar(self):
        self.assertIn("motivo", self.pede(f"rejeitar {EP} {RUN}", "")); self.assertIn("rejeitado", self.pede(f"rejeitar {EP} {RUN}", "ficou ruim"))
        self.assertEqual(app.le("docs/rejeitados.json")[0]["motivo"], "ficou ruim"); self.assertIn("não está na lista", self.aprova())
        self.assertIn("Pronto", self.pede(f"voltar {EP}")); self.barra("ainda não aprovou"); self.aprova(); self.assertEqual(self.enviados, [EP])
    def test_fila_envia_sozinha_o_aprovado(self): self.na_fila(); espera.tenta(self.envia, lambda m: None); self.assertEqual(self.enviados, [EP])
    def test_fila_devolve_se_mudou(self):
        self.na_fila(); self.muda(titulo="Outro"); espera.tenta(self.envia, lambda m: None)
        self.assertEqual((self.enviados, espera.lista()), ([], [])); self.assertEqual(app.le("docs/prontos.json")[0]["titulo"], "Outro"); self.barra("ainda não aprovou")
    def test_fila_regravada(self): self.na_fila(); self.pronto("124"); self.assertEqual(espera.lista(), []); self.barra("ainda não aprovou", "124")
    def test_tirar_da_fila(self): self.na_fila(); self.pede(f"tirar {EP}"); self.barra("ainda não aprovou")


class Envio(unittest.TestCase):
    """O programa de envio de verdade, sem chave do YouTube: a trava tem de agir antes de tudo."""
    def roda(self, ep, modo):
        return subprocess.run([sys.executable, "estudio/publica.py", f"episodios/{ep}", "nada.mp4", modo], cwd=RAIZ, capture_output=True, text=True, env=os.environ | {"RUN": "1", "YT_TOKEN": ""})
    def test_todo_modo_barra(self):
        ep = next(x["ep"] for x in json.loads((RAIZ / "docs/prontos.json").read_text()))
        for modo in ("agendado", "public", "unlisted", "private"):
            r = self.roda(ep, modo); self.assertTrue(r.returncode); self.assertIn("Sem aprovação válida", r.stderr)
    def test_capa_sem_pedido(self):
        r = subprocess.run([sys.executable, "estudio/capa.py", "ilha-das-cobras"], cwd=RAIZ, capture_output=True, text=True, env=os.environ | {"PEDIDO": "", "YT_TOKEN": ""})
        self.assertTrue(r.returncode); self.assertIn("Sem o pedido do dono", r.stderr)


if __name__ == "__main__":
    unittest.main()
