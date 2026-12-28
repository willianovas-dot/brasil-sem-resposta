"""Monta o roteiro do vídeo longo da Ilha das Cobras (texto aprovado pelo William em 28/12/2026). Rode: PYTHONPATH=estudio python3 episodios/ilha-das-cobras-longo/escreve.py"""
import itertools, json, shutil
from pathlib import Path
from atalhos import *
F = []
def f(id, texto, tom, *planos, pausa=.34, **k): F.append(dict(id=id) | fa(texto, tom, *planos, pausa=pausa, **k))
G = lambda y=1.2, **k: cam("geral", y, **k)
W = lambda d=5.4, y=1.3, x=0, **k: dict(plano="geral", livre=True, mira=[x, y, 0], dist=d, **k)
S = dict(musica="suspense"); N = dict(musica="nenhuma")
co = lambda x=0, y=0, z=0, **k: ob("cobra", x, y, z, **k)
MARROM = dict(cor="#7a5a3c", cor2="#4f3826")
def selo(t, abre, x=0, y=.9, z=.9, cor="#2f8a4e", **k): return ob("k_selo", x, y, z, texto=t, abre=abre, cor=cor, fora=True, **k)
VD, LD, SR = "#2f8a4e", "#d0453a", "#5a4a9a"
def cap(n, rot, p):
    """Abre um capítulo: número no canto, etiqueta e cortina."""
    p["textos"] = [dict(tipo="numero", texto=str(n), em=0), et(rot, em=.3, tam=100)]; p["entra"] = "cortina"; return p
cob3 = lambda z=.2, **k: [co(-1.3, 0, z, esc=.95, id="c1", **k), co(1.2, 0, z - .5, esc=1, vira=3.1, id="c2", **k), co(-.1, 0, z - 1.1, esc=.85, id="c3", **k)]

# ---------------- gancho ----------------
f("g01", "Contam que, numa noite, as cobras entraram pela janela de um farol. Lá dentro moravam o faroleiro, a mulher e os filhos. Ninguém saiu vivo.", ["suspense", "suspense", "serio"],
  pl("k_quarto", W(3.6, 1.7, .55, giro=.22, zoom=.16), (), [ob("k_vultos", .75, 1.75, -1.5, lento=1.4)], sons=[so(0, "batida"), so("janela", "porta")]),
  pl("k_topo_noite", W(6.4, 1.6), (), [co(-.9, 0, .2, esc=.9, id="a"), co(.9, 0, .0, esc=.9, vira=3.1, id="b"), co(.1, 0, -.9, esc=.8, id="c")], em="farol"),
  pl("k_quarto", W(4.8, 1.25), [ge("k_antonio", -.75, "susto", "grito", .2, vira=.3), ge("k_mulher", -1.55, "susto", "grito", 0, vira=.3), ge("aluno", -.1, "susto", "assustado", .3, esc=.68), ge("aluna", .45, "susto", "assustado", .2, esc=.62)], [ob("k_vultos", .75, 1.75, -1.5, lento=.3, fora=True)], em="dentro", sons=[so("filhos", "batida")]),
  pl("k_topo_noite", W(8.5, 2.2, zoom=.2), em="Ninguém", txt=[et("NINGUÉM SAIU VIVO?", "vivo", "vermelho", 100)]), **S)
f("g02", "O lugar é este: a Ilha das Cobras, no litoral de São Paulo. Turista é proibido de pisar. E lá vive uma cobra que não existe em nenhum outro ponto do planeta.", ["suspense", "serio", "surpresa"],
  pl("ilha", W(9.5, 2.3), (), (), [et("ILHA DAS COBRAS", "Cobras", tam=110)], sons=[so(0, "batida")]),
  pl("k_costao", W(5.2, 1.3), [ge("turista", -1.25, "susto", "assustado", .5, vira=.5)], [ob("k_placa", .6, 0, .3)], em="Turista", sons=[so("proibido", "toc")]),
  pl("mata", W(3.0, .75), (), [co(-.1, 0, .2, esc=1.35)], [et("SÓ EXISTE AQUI", "existe", tam=96)], em="cobra"), **S)
f("g03", "Só que a gente foi atrás dessa família. E encontrou outra coisa. O faroleiro existiu. Tem nome e sobrenome. E foi ele que revelou o segredo da ilha para o mundo.", ["serio", "suspense", "surpresa", "normal", "suspense"],
  pl("k_mesa", G(1.35), [ge("narrador", -.95, "le", "serio", -.7, vira=.3)], [ob("k_retrato", .8, .62, -.4, duvida=1)]),
  pl("k_mesa", W(3.0, 1.45, .2), (), [ob("k_retrato", .2, .62, 0)], em="outra", sons=[so("coisa", "toc")]),
  pl("k_topo", G(1.3), [ge("k_antonio", 0, "acena", "feliz", .5)], (), [et("ELE EXISTIU!", "existiu", "verde", 120)], em="faroleiro", sons=[so("existiu", "batida")]),
  pl("k_topo", W(3.4, 1.35), [ge("k_antonio", -.35, "cochicha", "maroto", .5, vira=.3)], [ob("k_caixa", .85, 0, .3)], em="segredo"), pausa=.5, **S)

# ---------------- promessa ----------------
f("a01", "Hoje a gente vai investigar esse caso. São quatro perguntas. Quantas cobras tem ali de verdade? Como elas foram parar no meio do mar? O veneno é tudo isso que falam? E o que aconteceu com o faroleiro?", ["animado", "normal", "suspense", "suspense", "suspense", "suspense"],
  pl("k_mesa", W(5.2, 1.35), [ge("narrador", 0, "aponta", "maroto", -.8, para=[.8, 1.0, .5])], (), [et("O CASO", 0, tam=110)]),
  pl("k_mesa", W(4.7, 1.2), (), [ob("k_pastas", 0, .62, 0)], em="quatro", sons=[so("quatro", "toc")]),
  pl("mata", W(4.6, .8), (), cob3(), [et("QUANTAS?", "Quantas", tam=110)], em="Quantas"),
  pl("mar", W(4.6, .9), (), [ob("barco", 0, 0, .1), co(0, .42, .2, esc=.9)], [et("COMO?", "Como", "azul", 110)], em="Como"),
  pl("laboratorio", med(1.5), [ge("cientista", 0, "nega", "assustado")], [co(1.15, .45, -.3, vira=3.1, esc=.8, fora=True)], [et("O VENENO", "veneno", "vermelho", 110)], em="veneno"),
  pl("k_topo_noite", W(6.0, 1.9, 1.0, zoom=.2), (), (), [et("E O FAROLEIRO?", "faroleiro", "branco", 100)], em="aconteceu"))
f("a02", "Cada resposta vai ganhar um carimbo: verdade, lenda ou sem resposta. A do faroleiro fica para o final. Tente adivinhar o carimbo dela antes de mim.", ["normal", "ironico", "animado"],
  pl("k_mesa", W(4.9, 1.35), (), [selo("VERDADE", "verdade", -1.45, .75, .2, VD, esc=.8, id="s1"), selo("LENDA", "lenda", 1.4, .75, .3, LD, esc=.8, id="s2"), selo("SEM RESPOSTA", "sem", 0, 1.45, .4, SR, esc=.9, id="s3")], sons=[so("verdade", "batida"), so("lenda", "batida"), so("sem", "batida")]),
  pl("k_mesa", W(3.0, 1.15, 1.35), (), [ob("k_pastas", 0, .62, 0)], em="faroleiro", sons=[so("final", "porta")]),
  pl("k_mesa", W(3.6, 1.6), [ge("narrador", 0, "desconfia", "maroto", -.6)], (), [ba("DUVIDO!", "narrador", .7)], em="Tente"), pausa=.6)

# ---------------- parte 1 ----------------
f("p1", "Vamos chegar lá de barco. São uns trinta e cinco quilômetros de mar, cerca de duas horas de viagem. Você já está enjoado e ainda nem viu a cobra.", ["animado", "normal", "ironico"],
  cap(1, "A ILHA QUE NINGUÉM VISITA", pl("mar", W(5.0, 1.1), [ge("turista", -.35, "acena", "festa", 0, y=.3, fora=True), ge("marinheiro", .55, "parado", "serio", 0, y=.3, fora=True)], [ob("barco", 0, 0, .35)])),
  pl("mar", W(8.0, 1.8), (), [ob("barco", -2.4, 0, -1, esc=.9, mov=[mv(0, 4, "reto", x=1.6)])], [et("35 KM", "trinta", "branco", 130), et("2 HORAS", "duas", "azul", 110)], em="uns"),
  pl("mar", W(3.6, 1.25, treme=.5), [ge("turista", 0, "espreita", "triste", 0, y=.3, fora=True)], [ob("barco", 0, 0, .35)], [ba("UUURGH...", "turista", .2)], em="Você", sons=[so("enjoado", "boing")]))
f("b01", "Aí a ilha aparece. E cadê a praia? Não tem. É só pedra. Pedra molhada, escorregadia, com onda batendo. Para desembarcar, você precisa escolher a hora certa e pular.", ["suspense", "ironico", "normal", "normal", "serio", "animado"],
  pl("ilha", W(9.0, 2.2, zoom=.2), (), (), sons=[so(0, "batida")]),
  pl("k_costao", W(5.4, 1.2), (), (), [et("CADÊ A PRAIA?", "cadê", tam=110)], em="cadê"),
  pl("k_costao", W(3.4, .8), (), (), [et("SÓ PEDRA", "pedra", "branco", 120)], em="só"),
  pl("k_costao", W(5.0, 1.3), [ge("turista", -1.7, "b_pula", "grito", .6, vira=1, fora=True, mov=[mv("pular", .7, "reto", x=.7, arco=.9)])], [ob("barco", -2.0, -.35, .9, esc=.8, fora=True)], [ba("AGORA?", "turista", .3)], em="desembarcar", sons=[so("pular", "boing")]))
f("b02", "O nome oficial é Ilha da Queimada Grande. E esse “queimada” não é enfeite. Durante muito tempo, quem chegava ali botava fogo no mato para espantar as cobras. Dava para ver o fogo lá do continente.", ["normal", "ironico", "serio", "surpresa"],
  pl("ilha", W(8.2, 2.3), (), (), [et("QUEIMADA GRANDE", "Queimada", tam=100)]),
  pl("b_queimada", W(4.6, 1.2), [ge("marinheiro", -.6, "aponta", "bravo", .4, para=[1, .6, -1])], [ob("fogueira", .8, 0, 0)], em="Durante", sons=[so("fogo", "batida")]),
  pl("k_fogo", W(9.0, 2.4), (), (), [et("VISTO DO CONTINENTE", "continente", "vermelho", 84)], em="Dava"), **S)
f("b03", "O primeiro registro é de mil quinhentos e trinta e dois, na expedição de Martim Afonso de Sousa. Contam que os homens caçaram umas aves, tocaram fogo na ilha e foram embora. Que visita educada.", ["normal", "normal", "ironico"],
  pl("mar", W(6.0, 1.7), (), [ob("c_caravela", 0, 0, -.6)], [et("1532", "mil", tam=130)]),
  pl("k_costao", G(1.2), [ge("capitao_mor", -.6, "aponta", "orgulhoso", .3, para=[1, 1.8, -.5]), ge("p_capitao", .5, "corre", "festa", .3, vira=.6)], [ob("passaro", 1.2, 2.0, 0, fora=True, mov=[mv(0, 2.2, "reto", x=2.4, y=2.9)])], em="homens"),
  pl("k_fogo", W(8.4, 2.2), (), [ob("c_caravela", 1.6, 0, .2, esc=.7, mov=[mv(0, 3.5, "reto", x=3.4)], fora=True)], [et("TCHAU!", "embora", "branco", 110)], em="tocaram"),
  pl("liso", med(1.45), [ge("narrador", 0, "bate_palma", "serio")], em="visita", fundo=CORAL))
f("b04", "E sabe quem não ligou para o fogo? Elas. Séculos de incêndio, e as cobras continuam lá. Mas quantas são?", ["suspense", "ironico", "ironico", "suspense"],
  pl("b_queimada", W(4.6, 1.0), (), [co(0, 0, .3, esc=1.1)], sons=[so("fogo", "batida")]),
  pl("b_queimada", W(2.6, .72, .25, zoom=.14), (), [ob("k_oculos", -.1, 0, .4, esc=1.25)], [et("NEM LIGOU", "Elas", "azul", 110)], em="Elas", sons=[so("Elas", "boing")]),
  pl("mata", W(5.0, 1.0), (), cob3(), [et("QUANTAS SÃO?", "quantas", tam=120)], em="Mas"), pausa=.5)

# ---------------- parte 2 ----------------
f("p2", "Na internet, você acha de tudo. Tem quem fale em cinco cobras por metro quadrado. Vamos fazer essa conta?", ["ironico", "surpresa", "animado"],
  cap(2, "QUANTAS COBRAS?", pl("sala_casa", G(1.2), [ge("campista", -.6, "susto", "assustado", .1)], [ob("celular", .75, .2, .2, esc=1)])),
  pl("liso", W(4.2, 1.0), (), [ob("k_conta", 0, 0, -.6, texto="1 METRO|QUADRADO", fundo="#f3e6cc", cor="#17120f")] + [co(-1.4 + i * .7, 0, .45 + (i % 2) * .25, esc=.55, id=f"m{i}") for i in range(5)], [et("5 COBRAS?!", "cinco", "vermelho", 110)], em="Tem", fundo=VERDE),
  pl("escola", med(1.45), [ge("narrador", 0, "escreve", "maroto")], em="Vamos"))
f("c01", "A ilha tem quatrocentos e trinta mil metros quadrados. Cinco cobras em cada um dariam mais de dois milhões de cobras. Você não pisaria no chão. Você pisaria em cobra, em cima de cobra.", ["normal", "surpresa", "ironico", "ironico"],
  pl("liso", W(4.3, 1.2), (), [ob("k_conta", 0, .1, 0, texto="430.000 m²|x 5")], fundo=AZUL),
  pl("liso", W(4.3, 1.2, treme=.6), (), [ob("k_conta", 0, .1, 0, texto="2.150.000|COBRAS!", fundo="#7a1f24", cor="#ffd23d")], em="dois", sons=[so("milhões", "batida")], fundo=CORAL),
  pl("mata", W(5.0, 1.15), [ge("turista", 0, "a_equilibra", "grito", -.2, y=.18)], [ob("k_tapete", 0, 0, 0, fora=True)], em="Você"),
  pl("mata", W(3.4, .5), (), [ob("k_tapete", 0, 0, .4)], em="cima", sons=[so("cima", "boing")]))
f("c02", "Outros textos falam em quinze mil. Só que aí os cientistas foram lá contar. E como é que se conta cobra? Eles marcam pedaços de mata, procuram em cada um e calculam o resto.", ["normal", "animado", "ironico", "normal"],
  pl("redacao", G(1.2), [ge("reporter", 0, "fala", "festa")], (), [ba("15 MIL!", "reporter", "quinze")]),
  pl("mata", G(1.2), [ge("k_bio", -.6, "anda", "feliz", .2, vira=.6), ge("k_bio2", .5, "anda", "serio", 0, vira=.6)], em="cientistas"),
  pl("mata", G(1.0), [ge("k_bio2", -.55, "agachado", "confuso", .2, vira=.5)], [co(.7, 0, .1, vira=3.1, esc=.9)], [ba("UMA...", "k_bio2", .2)], em="conta"),
  pl("mata", G(1.2), [ge("k_bio", 0, "escreve", "serio", .2)], [ob("k_conta", 1.9, 0, -1.6, texto="ÁREA 1", esc=.55, fora=True), ob("k_conta", -1.9, 0, -1.6, texto="ÁREA 2", esc=.55, fora=True, id="a2")], em="marcam"))
f("c03", "Um estudo chegou perto de duas mil e cem. Outro, mais novo, publicado em 2021, calculou umas duas mil e novecentas.", ["normal", "normal"],
  pl("liso", W(4.4, 1.2), (), [ob("k_conta", 0, .1, 0, texto="1º ESTUDO|2.100", fundo="#fffaf0", cor="#17120f"), co(1.7, 0, .7, esc=.6, vira=3.1, fora=True)], fundo=VERDE, sons=[so("cem", "toc")]),
  pl("liso", W(4.4, 1.2), (), [ob("k_conta", 0, .1, 0, texto="2021|2.900", fundo="#fffaf0", cor="#d0453a"), co(-1.7, 0, .7, esc=.7, fora=True)], em="Outro", fundo=AMARELO, sons=[so("novecentas", "toc")]))
f("c04", "Parece pouco? Então imagine um apartamento bem grande, de cento e cinquenta metros. Agora imagine uma jararaca morando nele. Na ilha, a média é mais ou menos essa. E ninguém avisa em qual cômodo ela está.", ["ironico", "normal", "suspense", "normal", "ironico"],
  pl("sala_casa", med(1.45), [ge("campista", 0, "ombros", "feliz")], (), [ba("SÓ ISSO?", "campista", .1)]),
  pl("liso", W(4.4, 1.25), (), [ob("k_apto", 0, 0, 0, cobra=False)], [et("150 m²", "cento", "branco", 100)], em="imagine", fundo=AZUL),
  pl("liso", W(3.0, .95, -.75, zoom=.14), (), [ob("k_apto", 0, 0, 0)], em="jararaca", fundo=AZUL, sons=[so("jararaca", "batida")]),
  pl("sala_casa", G(1.1), [ge("campista", -.6, "desconfia", "assustado", 0, vira=.3)], [ob("e_tv_chiado", 1.1, 0, -.9, esc=.7, fora=True), co(-1.9, 0, -.9, esc=.8, fora=True)], [ba("OI?", "campista", "cômodo")], em="ninguém"))
f("c05", "Numa expedição de dois dias e meio, uma equipe encontrou trinta e quatro. É cobra o bastante para olhar três vezes antes de sentar.", ["normal", "ironico"],
  pl("mata", G(1.2), [ge("k_bio2", -.7, "aponta", "assustado", .2, para=[.8, .5, 0]), ge("k_bio", -1.5, "escreve", "serio", 0)], [co(.8, 0, .1, vira=3.1), co(1.7, 0, -.8, esc=.8, id="z", fora=True)], [et("34 COBRAS", "trinta", tam=110)]),
  pl("mata", G(1.0), [ge("k_bio2", 0, "sentado", "feliz", 0, y=-.1, muda=[dict(em="três", faz="susto", cara="grito")])], [ob("b_caixote", 0, 0, -.25, esc=.6, fora=True), co(.75, 0, .1, vira=3.1, esc=.85)], em="olhar", sons=[so("sentar", "boing")]))
f("c06", "Então, o carimbo. Uma ilha cheia de cobras? Verdade. Cinco por metro quadrado? Lenda.", ["suspense", "normal", "serio", "ironico", "serio"],
  pl("mata", W(4.6, 1.0), (), cob3() + [selo("VERDADE", "Verdade", 0, .75, 1.0, VD)], sons=[so("Verdade", "batida")]),
  pl("mata", W(4.6, .9), (), [ob("k_tapete", 0, 0, -.2), selo("LENDA", "Lenda", 0, .7, 1.2, LD, esc=.9)], em="Cinco", sons=[so("Lenda", "batida")]), pausa=.55)
f("c07", "Só que isso cria um problema. Cobra não tem barco. Como milhares de jararacas foram parar no meio do mar?", ["suspense", "ironico", "suspense"],
  pl("liso", med(1.45), [ge("narrador", 0, "pensa", "confuso")], fundo=ROXO),
  pl("mar", W(4.0, .9), (), [ob("barco", 0, 0, .1), co(-.1, .42, .2, esc=.95)], [et("NÃO TEM BARCO", "barco", "vermelho", 96)], em="Cobra", sons=[so("barco", "boing")]),
  pl("ilha", W(9.5, 2.4, zoom=.18), (), (), [et("COMO?", "parar", tam=140)], em="milhares"), pausa=.55, **S)

# ---------------- parte 3 ----------------
f("p3", "Existe uma versão maravilhosa. Piratas esconderam um tesouro na ilha e soltaram as cobras para tomar conta. É um ótimo alarme. O problema é na hora de voltar para buscar o ouro.", ["animado", "suspense", "ironico", "ironico"],
  cap(3, "QUEM PÔS AS COBRAS LÁ?", pl("c_quarto_mapas", med(1.45), [ge("narrador", 0, "le", "maroto")])),
  pl("mata", G(1.1), [ge("pirata", -.95, "comemora", "festa", .1), ge("pirata2", 1.0, "ergue", "maroto", .1)], [ob("bau", 0, 0, 0, aberto=1)], [et("O TESOURO", "tesouro", tam=100)], em="Piratas"),
  pl("mata", G(1.0), (), [ob("bau", 0, 0, -.1), co(-1.2, 0, .3), co(1.2, 0, .3, vira=3.1, id="b")], [et("ALARME", "alarme", "verde", 110)], em="soltaram", sons=[so("alarme", "toc")]),
  pl("mata", W(5.2, 1.2), [ge("pirata", -.2, "corre", "grito", .4, vira=1.2, fora=True, mov=[mv(0, 2.6, "reto", x=2.6)])], [ob("bau", -1.6, 0, -.7), co(-1.0, 0, .3, mov=[mv(0, 2.8, "reto", x=1.0)])], [ba("SOCORRO!", "pirata", .2)], em="problema", sons=[so("voltar", "passos")]))
f("d01", "A história de verdade é mais estranha. As cobras não foram até a ilha. A ilha é que foi embora com elas dentro.", ["suspense", "normal", "surpresa"],
  pl("k_mesa", cam("medio", 1.55, dist=2.6), [ge("narrador", 0, "cochicha", "serio", -.6)]),
  pl("mata", W(3.4, .8), (), [co(0, 0, .2, esc=1.2)], em="cobras"),
  pl("ilha", W(7.5, 2.0, giro=.4), (), (), [et("A ILHA FOI EMBORA!", "embora", "azul", 100)], em="que", sons=[so("embora", "batida")]), **S)
f("d02", "Há milhares de anos, o nível do mar era mais baixo. Aquele morro fazia parte do continente. Dava para ir andando. Aí o clima esquentou, o gelo derreteu e o mar subiu.", ["normal", "normal", "animado", "suspense"],
  pl("liso", W(4.9, 1.3), (), [ob("k_corte", 0, 0, 0, abre=99)], [et("MAR BAIXO", "baixo", "branco", 90)], fundo=AMARELO),
  pl("morro", W(5.4, 1.3), (), [co(-1.4, 0, .3, mov=[mv(0, 3, "reto", x=1.2)])], [et("DAVA PARA IR ANDANDO", "andando", "verde", 84)], em="Dava", sons=[so("andando", "passos")]),
  pl("b_monte_neve", W(6.0, 1.7), (), (), em="clima"),
  pl("liso", W(4.9, 1.3), (), [ob("k_corte", 0, 0, 0, abre=.1, dur=2.2)], em="gelo", fundo=AZUL, sons=[so("subiu", "chuva")]))
f("d03", "A água cercou o morro. E quem estava lá em cima ficou.", ["suspense", "serio"],
  pl("liso", W(3.4, 1.55, .95), (), [ob("k_corte", 0, 0, 0, abre=-5)], fundo=AZUL),
  pl("mar", W(3.8, .7), (), [ob("ilhota", 0, -.2, -1.6, esc=1.0), co(0, .05, .1, esc=1.1)], [et("PRESAS", "ficou", "vermelho", 120)], em="quem", sons=[so("ficou", "batida")]), **S)
f("d04", "Quando foi isso? Um estudo genético fala em duas separações: uma há cerca de cem mil anos, e outra há onze mil. Os próprios cientistas avisam que não dá para ter certeza de cada passo.", ["suspense", "normal", "serio"],
  pl("laboratorio", med(1.5), [ge("k_bio", 0, "le", "serio")], [ob("c_dna", 1.0, .3, -.8, fora=True)]),
  pl("liso", W(4.4, 1.2), (), [ob("k_conta", 0, .1, 0, texto="100 MIL ANOS|e 11 MIL ANOS", fundo="#2a3a6a", cor="#ffd23d")], em="duas", fundo=ROXO, sons=[so("mil", "toc")]),
  pl("laboratorio", G(1.2), [ge("k_bio", -.5, "ombros", "confuso"), ge("k_bio2", .5, "nega", "serio")], (), [et("SEM CERTEZA TOTAL", "certeza", "branco", 90)], em="próprios"))
f("d05", "O tesouro dos piratas? Lenda. A ilha que se soltou? Verdade.", ["ironico", "serio", "suspense", "serio"],
  pl("mata", G(1.0), [ge("pirata", -1.15, "ombros", "triste", 0)], [ob("bau", .2, 0, 0, aberto=1, vazio=1), selo("LENDA", "Lenda", .1, .8, 1.0, LD)], sons=[so("Lenda", "batida")]),
  pl("ilha", W(8.4, 2.3), (), [selo("VERDADE", "Verdade", 0, 1.6, 1.0, VD, esc=1.5)], em="soltou", sons=[so("Verdade", "batida")]), pausa=.5)
f("d06", "Agora pense na situação delas. Uma jararaca comum come rato. E naquela ilha não tem rato. O mar fechou a porta, e a geladeira estava vazia.", ["normal", "normal", "surpresa", "ironico"],
  pl("mata", W(4.4, .9), (), cob3()),
  pl("mata", W(3.4, .8), (), [co(0, 0, .2, esc=1.2, **MARROM)], [et("COME RATO", "rato", "branco", 100)], em="jararaca"),
  pl("mata", W(3.4, .8), (), [co(0, 0, .2, esc=1.2)], [et("CADÊ O RATO?", "tem", "vermelho", 100)], em="naquela", sons=[so("tem", "boing")]),
  pl("cozinha", G(1.1), (), [ob("geladeira", .9, 0, -.5), co(-.7, 0, .2, esc=1.1)], [et("VAZIA!", "vazia", "vermelho", 120)], em="porta", sons=[so("porta", "porta")]))
f("d07", "Era para todas terem morrido. O que elas fizeram?", ["serio", "suspense"],
  pl("mata_noite", W(4.6, .9), (), cob3()),
  pl("mata", W(2.7, .75, .3, zoom=.16), (), [co(0, 0, .3, esc=1.4)], [et("E AGORA?", "fizeram", tam=120)], em="elas", sons=[so("fizeram", "batida")]), pausa=.55, **S)

# ---------------- parte 4 ----------------
f("p4", "A resposta chegou da ilha dentro de uma carga nada elegante. Cocô de cobra.", ["suspense", "ironico"],
  cap(4, "A COBRA QUE OLHOU PARA CIMA", pl("b_porto_antigo", G(1.1), [ge("k_antonio", -1.0, "aponta", "maroto", .2, para=[.4, .7, .3])], [ob("k_caixa", .5, 0, .1)])),
  pl("laboratorio", med(1.5), [ge("k_amaral", 0, "susto", "assustado")], (), [et("COCÔ!", "Cocô", "vermelho", 140)], em="Cocô", sons=[so("Cocô", "boing")]))
f("e01", "Em São Paulo, um cientista chamado Afrânio do Amaral, do Instituto Butantan, recebeu um lote daquelas cobras. Foi examinar, e achou penas no meio da sujeira.", ["normal", "suspense"],
  pl("laboratorio", G(1.2), [ge("k_amaral", 0, "acena", "orgulhoso")], (), [et("AFRÂNIO DO AMARAL", "Afrânio", tam=90)]),
  pl("laboratorio", G(1.1), [ge("k_amaral", -.8, "ergue", "feliz", 0, muda=[dict(em="lote", faz="susto", cara="assustado")])], [ob("k_caixa", .6, 0, .1)], em="recebeu"),
  pl("laboratorio", W(2.9, 1.5), [ge("k_amaral", -.45, "espreita", "confuso", 0, vira=.4)], [ob("k_pena", .55, 1.05, .3, esc=1.1)], em="achou", sons=[so("penas", "toc")]), **S)
f("e02", "Penas. Numa cobra. Ele ficou tão intrigado que, em abril de 1920, foi até a ilha ver de perto.", ["surpresa", "ironico", "animado"],
  pl("liso", W(2.8, .9), (), [ob("k_pena", 0, .25, 0, esc=1.7)], [et("PENAS?", "Penas", tam=130)], fundo=AZUL, sons=[so(0, "batida")]),
  pl("liso", W(3.0, .75), (), [co(0, 0, 0, esc=1.25), ob("k_pena", .85, .85, .1, esc=.6, vira=.4)], em="cobra", fundo=VERDE),
  pl("mar", W(4.8, 1.1), [ge("k_amaral", 0, "binoculo", "serio", 0, y=.3, fora=True)], [ob("barco", 0, 0, .35), ob("binoculo", 0, .64, -.02, com="k_amaral")], [et("ABRIL DE 1920", "abril", "branco", 96)], em="intrigado"))
f("e03", "E o que tinha acontecido? Sem rato no chão, a cobra olhou para cima. Aprendeu a subir em árvore e a esperar passarinho.", ["suspense", "suspense", "animado"],
  pl("mata", G(1.2), [ge("k_amaral", 0, "aponta_cima", "assustado", .2)]),
  pl("mata", W(3.6, .95, sobe=.18), (), [co(0, 0, .2, esc=1.2)], em="rato"),
  pl("mata", W(4.4, 1.35), (), [ob("k_galho", 0, 0, 0), co(-.5, .2, .15, esc=1.05, mov=[mv(0, 1.6, y=1.05)])], [et("SUBIU NA ÁRVORE", "árvore", "verde", 96)], em="Aprendeu"),
  pl("mata", W(3.4, 1.55), (), [ob("k_galho", 0, 0, 0), co(-.7, 1.05, .15), ob("passaro", 1.9, 2.4, .1, mov=[mv(0, 1.4, x=.9, y=1.5)])], em="esperar", sons=[so("passarinho", "toc")]), **S)
f("e04", "São aves que viajam e param na ilha para descansar. Imagine: você voa horas, encontra um galho no meio do oceano, respira aliviado. E o galho pisca.", ["normal", "animado", "surpresa"],
  pl("ceu", W(5.0, 1.4), (), [ob("passaro", -1.6 + i * .8, 1.1 + (i % 2) * .5, -i * .3, id=f"v{i}", mov=[mv(0, 4, "reto", x=-.2 + i * .8)]) for i in range(4)], [et("AVES QUE VIAJAM", "viajam", "azul", 90)]),
  pl("mar", W(4.2, 1.5), (), [ob("passaro", 0, 1.4, 0, esc=1.4)], [et("CANSADO...", "horas", "branco", 100)], em="você"),
  pl("mata", W(3.6, 1.35), (), [ob("k_galho", 0, 0, 0), ob("passaro", -1.6, 2.4, .2, esc=1.2, mov=[mv(0, 1.2, x=-.2, y=1.28)])], [et("UFA!", "aliviado", "verde", 120)], em="galho"),
  pl("mata", W(2.1, 1.2, .3), (), [ob("k_galho", 0, 0, 0), ob("passaro", -.35, 1.28, .2, esc=1.2), ob("k_olho", .5, 1.0, .2, abre="pisca", esc=1.1)], em="pisca", sons=[so("pisca", "batida")]))
f("e05", "Com o tempo, ela mudou até de cor. A jararaca do continente é escura. A da ilha é amarelada. Virou outra espécie, com nome próprio: jararaca-ilhoa. Ela só existe ali. No mundo inteiro, só ali.", ["normal", "normal", "normal", "surpresa", "serio", "serio"],
  pl("liso", W(4.4, .9), (), [co(-1.15, 0, 0, **MARROM), co(1.15, 0, 0, vira=3.1, id="b")], fundo=ROXO),
  pl("liso", W(3.0, .8), (), [co(0, 0, 0, esc=1.25, **MARROM)], [et("CONTINENTE", "continente", "branco", 96)], em="jararaca", fundo=CINZA),
  pl("mata", W(3.0, .8), (), [co(0, 0, .2, esc=1.25)], [et("A DA ILHA", .05, tam=96)], em="amarelada"),
  pl("mata", W(2.5, .85, .25, zoom=.12), (), [co(-.1, 0, .3, esc=1.35)], [et("JARARACA-ILHOA", "próprio", tam=100)], em="espécie", sons=[so("próprio", "batida")]),
  pl("ilha", W(10, 2.6, zoom=-.15), (), (), [et("SÓ AQUI", "mundo", "branco", 120)], em="existe"))
f("e06", "Guarde essa informação. Porque ela vira a história de cabeça para baixo daqui a pouco. Mas antes, a pergunta que todo mundo faz. Se ela picar alguém, já era?", ["serio", "suspense", "normal", "suspense"],
  pl("k_mesa", cam("medio", 1.55, dist=2.6), [ge("narrador", 0, "aponta", "serio", -.6, para=[0, 1.4, 2])], (), [et("GUARDE ISSO", "Guarde", tam=110)]),
  pl("praca", G(1.2), [ge("moradora", -.7, "fala", "assustado"), ge("idoso", .1, "desespero", "assustado"), ge("torcedor", .9, "fala", "grito")], em="antes"),
  pl("mata", W(2.3, .75, .35, zoom=.2), (), [co(0, 0, .4, esc=1.45)], [et("JÁ ERA?", "era", "vermelho", 130)], em="Se", sons=[so("era", "batida")]), pausa=.55, **S)

# ---------------- parte 5 ----------------
f("p5", "No começo, o próprio Afrânio do Amaral se assustou. Nas contas dele, o veneno seria cinquenta vezes mais forte que o da jararaca comum. Imagine esse número correndo o Brasil.", ["normal", "surpresa", "ironico"],
  cap(5, "O VENENO", pl("laboratorio", med(1.5), [ge("k_amaral", 0, "desespero", "assustado")])),
  pl("liso", W(4.4, 1.2, treme=.4), (), [ob("k_conta", 0, .1, 0, texto="50 VEZES|MAIS FORTE?!", fundo="#7a1f24", cor="#ffd23d")], em="cinquenta", fundo=CORAL, sons=[so("cinquenta", "batida")]),
  pl("redacao", G(1.2), [ge("e_reporter70", -.6, "corre", "grito", .1, vira=.8), ge("editor", .7, "comemora", "festa")], (), [ba("EXTRA!", "e_reporter70", .2)], em="Imagine", sons=[so("correndo", "passos")]))
f("h01", "Só que a ciência confere a própria lição de casa. Décadas depois, outros pesquisadores refizeram os testes. E o veneno não era mais forte. Ele funciona muito bem contra aves. E a jararaca do continente também tem essa característica.", ["ironico", "normal", "surpresa", "normal", "normal"],
  pl("escola", med(1.45), [ge("professora", 0, "nega", "serio")], (), [ba("REFAÇA!", "professora", "lição")]),
  pl("laboratorio", G(1.2), [ge("k_bio", -.55, "escreve", "serio"), ge("k_bio2", .55, "espreita", "confuso")], [ob("a_micro", 1.6, .5, -.9, esc=.7, fora=True)], em="outros"),
  pl("liso", W(4.4, 1.2), (), [ob("k_conta", 0, .1, 0, texto="50 VEZES", fundo="#7a1f24", cor="#ffd23d", mov=[mv("forte", .5, "reto", y=-3, tomba=1)]), selo("ERRADO", "não", 0, .7, .8, LD, esc=.8)], em="veneno", fundo=CINZA, sons=[so("não", "batida")]),
  pl("mata", W(3.8, 1.35), (), [ob("k_galho", 0, 0, 0), co(-.7, 1.05, .15), ob("passaro", .9, 1.28, .1, mov=[mv("aves", .8, "reto", x=2.6, y=2.8)])], em="funciona"),
  pl("liso", W(4.4, .9), (), [co(-1.15, 0, 0, **MARROM), co(1.15, 0, 0, vira=3.1, id="b")], [et("AS DUAS", "também", "branco", 100)], em="jararaca", fundo=VERDE))
f("h02", "E quantas pessoas ela já matou? Aqui vem a parte que quase ninguém conta. Num levantamento de cem anos de história, o pessoal do Butantan não encontrou nenhum acidente bem documentado com gente.", ["suspense", "suspense", "surpresa"],
  pl("k_topo_noite", W(5.6, 1.1), (), [co(0, 0, .5, esc=1.3)], [et("QUANTAS PESSOAS?", 0, "vermelho", 100)], sons=[so(0, "batida")]),
  pl("k_mesa", cam("medio", 1.55, dist=2.6), [ge("narrador", 0, "cochicha", "maroto", -.6)], em="Aqui"),
  pl("arquivo_geral", G(1.2), [ge("k_bio", -.7, "le", "confuso", .3)], [ob("c_papelada", .7, 0, .2)], [et("100 ANOS", "cem", "branco", 100)], em="levantamento"),
  pl("liso", W(4.4, 1.2), (), [ob("k_conta", 0, .1, 0, texto="PESSOAS:|NENHUM REGISTRO", fundo="#24493c")], em="nenhum", fundo=AZUL, sons=[so("nenhum", "batida")]), **S)
f("h03", "Calma. Isso não quer dizer que ela é boazinha. É uma jararaca. O veneno é perigoso, e o socorro fica a duas horas de barco. Quase não tem acidente porque quase não tem gente.", ["serio", "ironico", "serio", "serio", "ironico"],
  pl("mata", G(1.0), [ge("turista", -.7, "agachado", "feliz", .2, vira=.5, muda=[dict(em="boazinha", faz="susto", cara="grito")])], [co(.7, 0, .1, vira=3.1)], [ba("AI, QUE FOFA!", "turista", .5)], sons=[so("jararaca", "batida")]),
  pl("laboratorio", med(1.5), [ge("k_bio2", 0, "nega", "serio")], (), [et("PERIGOSO!", "perigoso", "vermelho", 110)], em="veneno"),
  pl("mar", W(8.0, 1.8), (), [ob("barco", 1.6, 0, -.8, esc=.9, vira=3.14, mov=[mv(0, 4, "reto", x=-1.2)])], [et("2 HORAS ATÉ O SOCORRO", "duas", "branco", 84)], em="socorro"),
  pl("k_topo", W(7.0, 1.6), (), (), [et("NINGUÉM EM CASA", "gente", tam=96)], em="Quase"))
f("h04", "Então o carimbo é duplo. Perigosa? Verdade. O veneno cinquenta vezes mais forte? Lenda.", ["animado", "suspense", "serio", "ironico", "serio"],
  pl("mata", W(3.8, .9), (), [co(0, 0, 0, esc=1.35), selo("VERDADE", "Verdade", 0, .5, 1.0, VD, esc=.85)], sons=[so("Verdade", "batida")]),
  pl("liso", W(4.4, 1.2), (), [ob("k_conta", 0, .1, 0, texto="50 VEZES|MAIS FORTE", fundo="#7a1f24", cor="#ffd23d"), selo("LENDA", "Lenda", 0, .6, .8, LD)], em="cinquenta", fundo=ROXO, sons=[so("Lenda", "batida")]), pausa=.5)
f("h05", "Mas espere. Se não existe registro de ninguém morto, o que aconteceu com a família do farol?", ["suspense", "suspense"],
  pl("k_mesa", cam("medio", 1.55, dist=2.6), [ge("narrador", 0, "pensa", "confuso", -.6)]),
  pl("k_mesa", W(3.0, 1.45), (), [ob("k_retrato", 0, .62, 0, duvida=1)], em="ninguém", sons=[so("aconteceu", "batida")]),
  pl("k_topo_noite", W(6.4, 2.0, .9, zoom=.22), em="família"), pausa=.6, **S)

# ---------------- parte 6 ----------------
f("p6", "A última pasta. Vamos abrir.", ["suspense", "suspense"],
  cap(6, "O FAROLEIRO", pl("k_mesa", W(3.0, 1.15, 1.35), (), [ob("k_pastas", 0, .62, 0)])),
  pl("k_mesa", W(3.4, 1.35), (), [ob("k_abre", .3, .62, 0)], em="Vamos", sons=[so("abrir", "porta")]), pausa=.5, **S)
f("i01", "O farol existe mesmo. A Marinha construiu, e alguém precisava cuidar da luz. Então, sim: já morou gente na ilha das cobras. Com cachorro, com gato e com galinha.", ["normal", "normal", "surpresa", "animado"],
  pl("k_topo", W(6.0, 1.9, .9), (), (), [et("O FAROL É REAL", "existe", "verde", 100)]),
  pl("k_topo_noite", G(1.3), [ge("k_antonio", 0, "ergue", "serio", .4)], [ob("b_lamparina", com="k_antonio")], em="cuidar"),
  pl("k_topo", G(1.2), [ge("k_antonio", -.5, "acena", "feliz", .4), ge("k_mulher", .5, "acena", "feliz", .3)], (), [et("MORAVA GENTE", "morou", tam=100)], em="sim"),
  pl("k_topo", G(.9), (), [ob("cachorro", -1.3, 0, .4, esc=1.2), ob("a_gato", 0, 0, .4, esc=1), ob("galinha", 1.2, 0, .4, esc=1.2)], em="cachorro", sons=[so("galinha", "boing")]))
f("i02", "Agora imagine essa rotina. Acordar, olhar embaixo da cama. Calçar a bota, mas primeiro virar a bota. Ir até o galinheiro com muito respeito.", ["animado", "ironico", "ironico", "ironico"],
  pl("c_quarto_noite", G(1.0), [ge("k_antonio", -1.45, "agachado", "assustado", .5, vira=1.0)], [ob("cama", .5, 0, -.3), co(.5, -.02, .35, esc=.55, fora=True)], [ba("BOM DIA?", "k_antonio", "embaixo")], sons=[so("cama", "toc")]),
  pl("k_topo", G(1.2), [ge("k_antonio", -.3, "desconfia", "assustado", .4)], [ob("k_bota", .6, .2, .5, vira2=1, esc=1.2), co(.75, 0, .5, esc=.45)], [et("VIRA A BOTA", "virar", "branco", 100)], em="Calçar", sons=[so("virar", "boing")]),
  pl("k_topo", G(1.1), [ge("k_antonio", -.9, "espreita", "assustado", .3, vira=.8)], [ob("galinha", .6, 0, .4, esc=1.3), ob("galinha", 1.3, 0, 0, esc=1.1, id="g2"), co(2.1, 0, -.5, vira=3.1, esc=.7, fora=True)], [ba("COM LICENÇA...", "k_antonio", .2)], em="galinheiro", sons=[so("galinheiro", "passos")]))
f("i03", "Um desses moradores se chamava Antônio Esperidião da Silva. E, em vez de fugir, ele teve uma ideia que ninguém esperava.", ["normal", "suspense"],
  pl("k_topo", G(1.25), [ge("k_antonio", 0, "acena", "feliz", .5)], (), [et("ANTÔNIO ESPERIDIÃO DA SILVA", "Antônio", tam=84)], sons=[so("Antônio", "batida")]),
  pl("k_topo", G(1.2), [ge("k_antonio", -.6, "pensa", "maroto", .4, vira=.4)], [co(.8, 0, .3, vira=3.1)], [et("UMA IDEIA...", "ideia", "branco", 100)], em="fugir"), pausa=.45)
f("i04", "Em 1911, ele mandou para o Instituto Butantan o primeiro lote daquelas cobras. Depois vieram outros. A ciência ainda não conhecia aquele bicho. Lembra das penas, do cientista que foi até a ilha? Tudo começou com um faroleiro.", ["surpresa", "normal", "surpresa", "suspense", "animado"],
  pl("k_costao", G(1.1), [ge("k_antonio", -.9, "aponta", "orgulhoso", .4, para=[.6, .6, .3])], [ob("k_caixa", .5, 0, .2)], [et("1911", .1, tam=140)]),
  pl("mar", W(5.6, 1.2), [ge("marinheiro", -1.1, "desespero", "grito", 0, y=.3, fora=True)], [ob("barco", 0, 0, .35, esc=1.1), ob("k_caixa", .1, .42, .1, esc=.7, id="k1", fora=True), ob("k_caixa", .85, .42, -.1, esc=.6, id="k2", fora=True)], em="Depois"),
  pl("laboratorio", G(1.2), [ge("k_amaral", -.6, "susto", "festa")], [co(.7, .0, .1, vira=3.1)], [et("BICHO NOVO!", "bicho", "verde", 110)], em="ciência", sons=[so("bicho", "torcida")]),
  pl("liso", W(3.0, .9), (), [ob("k_pena", 0, .25, 0, esc=1.6)], em="penas", fundo=AZUL),
  pl("k_topo", W(4.6, 1.5, .6), [ge("k_antonio", 0, "ombros", "orgulhoso", .5)], (), [et("FOI ELE!", "faroleiro", tam=130)], em="Tudo", sons=[so("faroleiro", "batida")]))
f("i05", "E quando Afrânio do Amaral desembarcou, nove anos depois, quem estava lá para acompanhar? O seu Antônio. Vivo.", ["suspense", "surpresa", "serio"],
  pl("k_costao", G(1.2), [ge("k_amaral", 0, "espreita", "confuso", .4)], (), [et("9 ANOS DEPOIS", "nove", "branco", 96)]),
  pl("k_topo", G(1.2), [ge("k_antonio", -.55, "aponta", "feliz", .4, vira=.3, para=[2, 1.2, 0]), ge("k_amaral", .55, "acena", "festa", .4, vira=-.3)], em="seu"),
  pl("k_topo", W(2.6, 1.55), [ge("k_antonio", 0, "ombros", "maroto", .4)], (), [et("VIVO!", "Vivo", "verde", 160)], em="Vivo", sons=[so("Vivo", "batida")]), pausa=.6)
f("i06", "E a família morta de madrugada? Os pesquisadores não acharam registro disso. O que existe são relatos de ataques aos bichos: cachorros, gatos e galinhas dos faroleiros. Pode ser que a história tenha crescido a partir daí, de boca em boca.", ["suspense", "serio", "serio", "normal"],
  pl("k_quarto", W(4.0, 1.6, .3, zoom=.16), (), [ob("k_vultos", .75, 1.75, -1.5, lento=1.2)]),
  pl("arquivo_geral", G(1.2), [ge("k_bio2", 0, "ombros", "confuso", .3)], [ob("c_papelada", 1.0, 0, .1)], [et("SEM REGISTRO", "registro", "branco", 110)], em="pesquisadores", sons=[so("registro", "toc")]),
  pl("k_topo_noite", G(.9), (), [ob("galinha", -1.1, 0, .4, esc=1.2), ob("cachorro", 0, 0, .3, esc=1.2), ob("a_gato", 1.1, 0, .4)], [et("SÓ OS BICHOS", "bichos", tam=96)], em="relatos"),
  pl("praca", G(1.2), [ge("idoso", -1.1, "cochicha", "serio", 0, vira=.4), ge("moradora", 0, "susto", "assustado", 0), ge("torcedor", 1.1, "fala", "grito", 0, vira=-.3)], (), [ba("ERAM MIL COBRAS!", "torcedor", "boca")], em="história"), **S)
f("i07", "Em 1925, o farol passou a funcionar sozinho. Os faroleiros foram embora, e nunca mais morou ninguém.", ["normal", "serio"],
  pl("k_topo_noite", W(5.6, 2.1, 1.0), (), (), [et("1925", .1, tam=140)]),
  pl("k_topo", W(6.2, 1.4), [ge("k_antonio", -.2, "anda", "triste", .5, vira=1.2, mov=[mv(0, 3.4, "reto", x=2.2)])], [ob("galinha", -1.1, 0, .5, esc=1.1, mov=[mv(0, 3.4, "reto", x=1.4)])], em="faroleiros", sons=[so("embora", "passos")]),
  pl("k_topo_noite", W(7.5, 1.6, zoom=-.12), (), [co(-1.0, 0, .4), co(1.0, 0, .2, vira=3.1, id="b")], em="nunca"), pausa=.5, **N)
f("i08", "A noite das cobras na janela? Lenda. Só que faltava descobrir quem inventou, e quando. Isso, até hoje, está sem resposta.", ["suspense", "serio", "suspense", "suspense"],
  pl("k_quarto", W(4.4, 1.6, .5), (), [ob("k_vultos", .75, 1.75, -1.5, lento=.2), selo("LENDA", "Lenda", .5, 1.0, .5, LD, esc=.9)], sons=[so("Lenda", "batida")]),
  pl("k_mesa", cam("medio", 1.55, dist=2.6), [ge("narrador", 0, "ombros", "confuso", -.6)], (), [et("QUEM INVENTOU?", "inventou", tam=110)], em="faltava"),
  pl("k_mesa", W(3.6, 1.4), (), [ob("k_retrato", 0, .62, -.2, duvida=1), selo("SEM RESPOSTA", "sem", 0, .85, .6, SR, esc=.9)], em="hoje", sons=[so("sem", "batida")]), pausa=.7, **S)

# ---------------- parte 7 ----------------
f("p7", "E agora a virada que eu prometi. A gente passou o vídeo inteiro com medo da cobra. Mas quem deveria ter medo é ela.", ["animado", "normal", "surpresa"],
  cap(7, "QUEM CORRE PERIGO?", pl("k_mesa", cam("medio", 1.55, dist=2.6), [ge("narrador", 0, "calma", "maroto", -.6)])),
  pl("mata", G(1.0), [ge("turista", -.8, "b_treme", "assustado", .2)], [co(.8, 0, .1, vira=3.1)], em="medo"),
  pl("mata", W(2.6, .75, .3, zoom=.16), (), [co(0, 0, .3, esc=1.35, treme=.6)], [et("ELA!", "ela", "vermelho", 150)], em="quem", sons=[so("ela", "batida")]))
f("j01", "Lembra que essa espécie só existe ali? Então basta um desastre, uma doença, um incêndio. Acabou a ilha, acabou a cobra. No mundo inteiro.", ["suspense", "serio", "serio", "serio"],
  pl("ilha", W(9.0, 2.3), (), (), [et("SÓ EXISTE ALI", "existe", "branco", 110)]),
  pl("b_queimada", W(4.4, .9), (), [co(0, 0, .3, esc=1.15, treme=.5)], em="desastre", sons=[so("incêndio", "batida")]),
  pl("mata", W(4.4, .9, zoom=-.08), (), (), [et("ACABOU", .05, "vermelho", 150)], em="acabou"), **S)
f("j02", "E tem gente ajudando a acabar. Uma pesquisadora foi procurada por um homem com uma proposta: cinquenta mil reais por cobra. Era só trazer escondido e dividir o lucro.", ["serio", "suspense", "ironico"],
  pl("rua_noite", G(1.2), [ge("k_traficante", 0, "desconfia", "maroto")]),
  pl("rua_noite", G(1.2), [ge("k_traficante", -.7, "cochicha", "maroto", 0, vira=.4), ge("k_bio", .7, "susto", "assustado", 0, vira=-.3)], em="procurada"),
  pl("rua_noite", G(1.0), [ge("k_traficante", -1.05, "aponta", "festa", 0, vira=.4, para=[.3, .5, .3])], [ob("k_mala", .5, 0, .2, esc=1.2)], [et("R$ 50 MIL POR COBRA", "cinquenta", tam=96)], em="proposta", sons=[so("cinquenta", "batida")]),
  pl("rua_noite", med(1.45), [ge("k_bio", 0, "nega", "bravo")], (), [ba("DE JEITO NENHUM!", "k_bio", .2)], em="dividir"), **S)
f("j03", "Outro pesquisador achou a jararaca-ilhoa anunciada num mercado em Amsterdã, na Holanda. Do outro lado do oceano.", ["surpresa", "serio"],
  pl("b_mercado", G(1.2), [ge("k_bio2", 0, "susto", "assustado")], [ob("k_placa", 1.5, 0, -.5, frente="VENDE-SE|COBRA", esc=.8)], sons=[so("anunciada", "batida")]),
  pl("liso", W(4.5, 1.15), (), [ob("k_globo", 0, .05, 0)], em="Amsterdã", fundo=VERDE))
f("j04", "Os cientistas calculam que a população pode ter caído pela metade em cerca de dez anos. Hoje, a espécie está criticamente ameaçada. É o último degrau antes de sumir da natureza.", ["serio", "serio", "serio"],
  pl("mata", W(5.0, 1.0), (), [co(-1.5 + i * 1.0, 0, .2 - (i % 2) * .7, id=f"q{i}", esc=.9, mov=[mv("metade", .6, "suave", esc=.01)] if i % 2 else []) for i in range(4)], [et("METADE", "metade", "vermelho", 130)], sons=[so("metade", "batida")]),
  pl("laboratorio", med(1.5), [ge("k_bio", 0, "le", "triste")], (), [et("CRITICAMENTE AMEAÇADA", "criticamente", "vermelho", 84)], em="espécie"),
  pl("mata_noite", W(3.4, .7), (), [co(0, 0, .2, esc=1.1)], em="último"), **N)
f("j05", "Por isso o Butantan cria algumas em São Paulo, como uma cópia de segurança. E por isso você não pode desembarcar. A placa de proibido não protege só você da cobra. Ela protege a cobra de você.", ["normal", "normal", "serio", "suspense"],
  pl("laboratorio", G(1.2), [ge("k_bio", -1.75, "acena", "feliz", .1, vira=.3)], [ob("k_viveiro", .3, 0, 0)], [et("CÓPIA DE SEGURANÇA", "cópia", "verde", 84)]),
  pl("k_costao", W(5.0, 1.3), [ge("turista", -1.3, "ombros", "triste", .5, vira=.4)], [ob("k_placa", .6, 0, .3)], em="desembarcar"),
  pl("k_costao", W(3.8, 1.3), (), [ob("k_placa", 0, 0, .3, abre="Ela"), co(1.3, -.05, .5, vira=3.1, esc=.7, fora=True)], em="proibido", sons=[so("Ela", "porta")]), pausa=.7)

# ---------------- final ----------------
f("z01", "Vamos fechar a pasta. A ilha cheia de cobras: verdade. As cinco por metro quadrado: lenda. O tesouro dos piratas: lenda. O veneno cinquenta vezes mais forte: lenda. A família do faroleiro: lenda, com um autor que ninguém descobriu.", ["serio", "normal", "normal", "normal", "normal", "suspense"],
  pl("k_mesa", W(3.4, 1.35), (), [ob("k_abre", .3, .62, 0)], sons=[so("fechar", "porta")], entra="cortina"),
  pl("mata", W(4.4, .9), (), cob3() + [selo("VERDADE", "verdade", 0, .7, 1.0, VD)], em="ilha", sons=[so("verdade", "batida")]),
  pl("mata", W(4.4, .8), (), [ob("k_tapete", 0, 0, -.2), selo("LENDA", "lenda", 0, .6, 1.2, LD, esc=.9)], em="cinco", sons=[so("lenda", "batida")]),
  pl("mata", G(1.0), [ge("pirata", -1.15, "ombros", "triste")], [ob("bau", .2, 0, 0, aberto=1, vazio=1), selo("LENDA", "lenda#2", .1, .8, 1.0, LD)], em="tesouro", sons=[so("lenda#2", "batida")]),
  pl("liso", W(4.4, 1.2), (), [ob("k_conta", 0, .1, 0, texto="50 VEZES|MAIS FORTE", fundo="#7a1f24", cor="#ffd23d"), selo("LENDA", "lenda#3", 0, .6, .8, LD)], em="veneno", fundo=ROXO, sons=[so("lenda#3", "batida")]),
  pl("k_mesa", W(3.6, 1.4), (), [ob("k_retrato", 0, .62, -.2, duvida=1), selo("LENDA", "lenda#4", 0, .85, .6, LD, esc=.9)], em="família", sons=[so("lenda#4", "batida")]))
f("z02", "E o seu Antônio, que devia ser a vítima dessa história, foi quem apresentou a cobra da ilha para o mundo.", ["animado"],
  pl("k_topo", G(1.2), [ge("k_antonio", -.6, "acena", "feliz", .4)], [co(.8, 0, .3, vira=3.1)], [et("SEU ANTÔNIO", "Antônio", tam=100)]),
  pl("k_topo", G(1.2), [ge("k_antonio", 0, "comemora", "festa", .4), ge("k_amaral", 1.0, "bate_palma", "feliz", .2), ge("k_bio", -1.0, "bate_palma", "feliz", .2)], em="apresentou", sons=[so("apresentou", "torcida")]), pausa=.5)
f("z03", "Agora é com você. Quantos carimbos acertou? E me conta: por quanto dinheiro você passaria uma noite naquele farol? Escreve o valor nos comentários. Quero ver quem cobra menos.", ["animado", "animado", "suspense", "animado", "ironico"],
  pl("k_mesa", cam("medio", 1.55, dist=2.6), [ge("narrador", 0, "aponta", "feliz", -.6, para=[0, 1.4, 2])]),
  pl("k_topo_noite", G(1.3), [ge("narrador", 0, "b_treme", "assustado", .4)], [co(1.0, 0, .3, vira=3.1), co(-1.2, 0, 0, id="b")], [et("QUANTO VOCÊ COBRA?", "quanto", tam=100)], em="quanto", sons=[so("noite", "batida")]),
  pl("k_topo_noite", G(1.2), [ge("turista", -.7, "aponta", "maroto", .4, vira=.3, para=[.6, 1.2, .3])], [ob("k_conta", .75, .35, .2, texto="R$ 20", esc=.5, fundo="#fffaf0", cor="#17120f", fora=True)], [et("COMENTA O VALOR!", "valor", "verde", 90)], em="Escreve"))
f("z04", "Este foi o primeiro caso da série Lugares Proibidos do Brasil. No próximo, uma cidade onde o prefeito tentou proibir as pessoas de morrer. É sério. Se inscreve para não perder. Este é o Brasil Sem Resposta.", ["normal", "suspense", "ironico", "animado", "normal"],
  pl("ilha", W(9.0, 2.3), (), (), [et("LUGARES PROIBIDOS DO BRASIL", "Lugares", tam=84)]),
  pl("b_gabinete", G(1.2), [ge("b_prefeito", 0, "nega", "bravo")], (), [et("PROIBIDO MORRER?!", "proibir", "vermelho", 100)], em="cidade", sons=[so("morrer", "batida")]),
  pl("k_mesa", cam("medio", 1.55, dist=2.6), [ge("narrador", 0, "acena", "feliz", -.6)], em="inscreve"), pausa=.8)
F.append(dict(id="tela-final", texto="", silencio=12.0, planos=[dict(lugar="k_topo", entra="cortina", camera=dict(plano="geral", livre=True, fixo=True, mira=[0, 1.75, 0], dist=7.2, giro=0, zoom=.03),
  gente=[ge("narrador", -2.6, "acena", "feliz", 1.0, vira=.35), ge("k_antonio", 2.6, "acena", "feliz", 1.0, vira=-.35)], objetos=[], textos=[et("VEJA O PRÓXIMO CASO", .4, tam=96)])]))

# ---------------- grava ----------------
pron = {"1911": "mil novecentos e onze", "1920": "mil novecentos e vinte", "1925": "mil novecentos e vinte e cinco", "2021": "dois mil e vinte e um"}
d = Path("episodios/ilha-das-cobras-longo")
V = json.loads(Path("episodios/vinheta/roteiro.json").read_text(encoding="utf-8"))["falas"][0]
F.insert(next(i for i, x in enumerate(F) if x["id"] == "g03") + 1, V)
(d / "roteiro.json").write_text(json.dumps(dict(titulo="Ilha das Cobras, a história do faroleiro", estilo=2, voz="gemini-gacrux", velocidade=1.0, pronuncia=pron, falas=F), ensure_ascii=False, indent=1), encoding="utf-8")
shutil.copy("episodios/et-de-varginha-longo/index.html", d / "index.html")
ps = [p for x in F for p in x["planos"]]
liso = max(sum(1 for _ in g) for k, g in itertools.groupby(p["lugar"] == "liso" for p in ps) if k)
print(len(" ".join(x["texto"] for x in F).split()), "palavras", len(ps), "planos", "lisos seguidos:", liso, "liso:", sum(p["lugar"] == "liso" for p in ps))

# ---------------- título, descrição e capítulos (o tempo vem da voz aprovada, quando ela existe) ----------------
CAP = [("g01", "A lenda do faroleiro"), ("a01", "As quatro perguntas"), ("p1", "A ilha que ninguém visita"), ("p2", "Quantas cobras tem na ilha?"), ("p3", "Quem pôs as cobras lá?"), ("p4", "A cobra que olhou para cima"), ("p5", "O veneno é tudo isso?"), ("p6", "O que aconteceu com o faroleiro"), ("p7", "Quem corre perigo de verdade"), ("z01", "Verdade, lenda ou sem resposta")]
arq = next(d / n for n in ("tempos-aprovados.json", "tempos.json") if (d / n).exists())
ini = {x["id"]: int(x["ini"]) for x in json.loads(arq.read_text(encoding="utf-8"))}
caps = "\n".join(f"{ini[i] // 60}:{ini[i] % 60:02} {n}" for i, n in CAP)
FONTES = [("Instituto Butantan, cem anos de história da jararaca-ilhoa", "https://bibliotecadigital.butantan.gov.br/arquivos/35/PDF/v08n02a04.pdf"),
  ("Agência FAPESP, Sumiço de jararacas", "https://agencia.fapesp.br/sumico-de-jararacas/9642"),
  ("Agência FAPESP, o livro dos cem anos", "https://agencia.fapesp.br/37723"),
  ("Agência FAPESP, o genoma", "https://agencia.fapesp.br/57364"),
  ("Estudo da população, 2021 (inglês)", "https://doi.org/10.2994/SAJH-D-17-00104.1"),
  ("O Eco", "https://www.oeco.org.br/wp-content/uploads/wp-post-to-pdf-enhanced-cache/1/25487-queimada-grande-a-ilha-das-loiras-misteriosas.pdf"),
  ("NSC Total", "https://www.nsctotal.com.br/?p=6977287"),
  ("National Geographic Brasil", "https://www.nationalgeographicbrasil.com/animais/2023/03/ilha-das-cobras-o-que-voce-nao-sabia-sobre-a-ilha-tomada-por-serpentes-no-litoral-brasileiro"),
  ("Estado de Minas", "https://www.em.com.br/emfoco/?p=254730"),
  ("Mais Peruíbe", "https://www.maisperuibe.com.br/2018/10/null-22/")]
desc = f"""Ilha das Cobras: contam que o faroleiro e a família morreram numa noite, quando as cobras entraram pela janela. Mas o faroleiro existiu, tinha nome e sobrenome, e a história de verdade é outra.

Neste vídeo a gente investiga a Ilha da Queimada Grande, no litoral de São Paulo: quantas cobras vivem lá, como elas foram parar no meio do mar, se o veneno é tudo isso que falam e o que aconteceu com o faroleiro. Cada resposta ganha um carimbo: verdade, lenda ou sem resposta.

Por quanto dinheiro você passaria uma noite naquele farol? Escreve o valor nos comentários!

Inscreva-se no Brasil sem resposta para ver mais histórias reais que ninguém conseguiu explicar. Este é o primeiro caso da série Lugares Proibidos do Brasil.

Capítulos:
{caps}

Fontes:
""" + "\n".join(f"{a}: {b}" for a, b in FONTES) + """

O desembarque na ilha é proibido para turistas. Animação com personagens inventados. Narração feita com voz de computador.

#ilhadascobras #queimadagrande #cobra #lugaresproibidos #saopaulo"""
tags = ["ilha das cobras", "ilha da queimada grande", "jararaca ilhoa", "faroleiro", "farol", "ilha proibida", "lugares proibidos", "cobra venenosa", "instituto butantan", "itanhaém", "litoral de são paulo", "lenda", "mistério", "história do brasil", "documentário animado", "brasil sem resposta"]
(d / "publicar.json").write_text(json.dumps(dict(tipo="longo", titulo="Ilha das Cobras: o que aconteceu com o faroleiro?", chave="Ilha das Cobras", descricao=desc, tags=tags), ensure_ascii=False, indent=1), encoding="utf-8")
a = Path("docs/titulos.json"); t = json.loads(a.read_text(encoding="utf-8"))
a.write_text(json.dumps(t | {"ilha-das-cobras-longo": ["Ilha das Cobras: a lenda que quase todo mundo conta errado", "Ilha das Cobras: ele morou lá e VIVEU"]}, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(desc), "letras na descrição"); print(caps)
