"""Monta o roteiro do vídeo longo do padre dos balões. Rode: PYTHONPATH=estudio python3 episodios/padre-dos-baloes-longo/escreve.py"""
import itertools, json, shutil
from pathlib import Path
from atalhos import *
NOITE = ("#2f3f78", "#3a4c8c")
F = []
def f(id, texto, tom, *planos, pausa=.3, **k): F.append(dict(id=id) | fa(texto, tom, *planos, pausa=pausa, **k))
def parte(id, n, texto, rot, lugar, c, gente=(), objs=(), tom="normal", **k):
    p = pl(lugar, c, gente, objs, [dict(tipo="numero", texto=str(n), em=0), et(rot, em=.3, tam=104)], entra="cortina", **k)
    f(id, texto, tom, p, pausa=.45)
G = lambda y=1.2, **k: cam("geral", y, **k)
W = lambda d=5.4, y=1.3, x=0, **k: dict(plano="geral", livre=True, mira=[x, y, 0], dist=d, **k)
S = dict(musica="suspense"); N = dict(musica="nenhuma")
mapa = lambda ver, rotas=(), **k: [ob("q_mapa", 0, .12, 0, ver=ver, rotas=[dict(p=p, cor=c) for p, c in rotas], **k)]
VERM, AZ = "#d0453a", "#3f6fd0"
def voo(x=0, Y=0, k=1, cara="feliz", quem="q_padre", acena=False, z=0, mov=(), baloes="baloes", faz="sentado", muda=None):
    """O padre na cadeira, com o cacho de balões. mov: (em, duração, jeito, dict com x e y novos)."""
    mp = [mv(e, d, j, **{a: (b - .2 * k if a == "y" else b) for a, b in q.items()}) for e, d, j, q in mov]
    mo = [mv(e, d, j, **q) for e, d, j, q in mov]
    p = ge(quem, x, faz, cara, z + .02, y=Y - .2 * k, esc=.8 * k, acena=acena, fora=True, mov=mp)
    if muda: p["muda"] = muda
    return [p], [ob(baloes, x, Y, z, esc=.78 * k, fora=True, mov=mo)]
def pv(lugar, c, v, txt=(), em=None, g=(), o=(), **k): return pl(lugar, c, list(v[0]) + list(g), list(v[1]) + list(o), txt, em=em, **k)

# ---------------- gancho ----------------
f("g01", "Um padre subiu ao céu preso a mil balões de festa!", "surpresa",
  pv("q_ceu_tarde", W(7.5, 1.5), voo(-.6, -.2, 1, "festa", acena=True, mov=[(0, 3.2, "reto", dict(x=.5, y=.15))]), [et("MIL BALÕES", 0, "vermelho", 130)], sons=[so(0, "batida"), so(.2, "torcida")]),
  pv("ceu", W(3.2, 1.15), voo(0, 0, 1, "festa"), em="mil"))
f("g02", "Lá de cima, no meio das nuvens, ele ligou para pedir uma ajuda: alguém que ensinasse a usar o GPS.", ["suspense"],
  pl("ceu_chuva", G(1.3), [ge("q_padre", 0, "telefone", "assustado")], [ob("fone", com="q_padre")], [ba("ALÔ?", "q_padre", "ligou")]),
  pl("ceu_chuva", W(4.0, 1.1, treme=.5), (), [ob("q_gps", 0, .1, 0)], em="alguém", sons=[so("GPS", "toc")]), **S)
f("g03", "Naquela noite, o telefone ficou mudo. E o Brasil inteiro passou a olhar para o mar.", ["serio", "serio"],
  pl("q_ceu_noite", W(5.4, 1.4), (), [ob("q_cacho", 1.6, 1.2, -2, esc=.6, fora=True, mov=[mv(0, 3, "reto", x=2.6, y=2.0)])], [et("SILÊNCIO", "mudo", "branco", 110)]),
  pl("mar", W(5.8, 1.3), [ge("bombeiro", -.6, "binoculo", "serio", y=.42, fora=True), ge("marinheiro", .5, "binoculo", "serio", y=.42, fora=True)], [ob("barco", 0, 0, .35, fora=True), ob("binoculo", 0, .64, -.02, com="bombeiro"), ob("binoculo", 0, .64, -.02, com="marinheiro", id="b2")], em="E"), pausa=.5, **S)

# ---------------- abertura ----------------
f("a01", "Essa história virou piada, virou música e virou lenda. Só que quase ninguém conhece ela inteira.", ["ironico", "serio"],
  pl("redacao", G(1.2), [ge("editor", -.6, "comemora", "festa", vira=.3), ge("chefe", .6, "bate_palma", "festa", vira=-.3)], (), [et("VIROU PIADA", 0, tam=100)]),
  pl("c_arquivao", G(1.2), [ge("narrador", 0, "le", "serio")], (), [et("E A HISTÓRIA INTEIRA?", .2, "branco")], em="Só"))
f("a02", "Quem era esse padre? Por que ele fez isso? E por que, até hoje, os jornais não combinam sobre partes importantes do voo?", ["suspense", "suspense", "suspense"],
  pl("q_igreja", G(1.2), [ge("padre", 0, "parado", "feliz")], (), [et("QUEM ERA ELE?", 0)]),
  pl("q_igreja", W(7.6, 1.9), (), [ob("baloes", .9, 0, 0, esc=.75, fora=True)], [et("POR QUÊ?", .1)], em="Por"),
  pl("liso", G(1.2), [ge("narrador", 0, "ombros", "confuso")], [ob("q_jornal", -1.35, .2, -.1, texto="FOI|ASSIM!"), ob("q_jornal", 1.35, .2, -.1, texto="FOI|ASSADO!", id="j2")], em="jornais", fundo=ROXO), **S)
f("a03", "Vamos com calma, e com respeito. Uma pessoa de verdade morreu. E um aviso logo de saída: ninguém deve tentar repetir isso.", ["normal", "serio", "serio"],
  pl("q_mar_tarde", W(5.6, 1.3), (), [ob("vela_flor", 0, .02, .8, esc=1.3)]),
  pl("liso", G(1.2), [ge("narrador", 0, "nega", "serio")], (), [et("NÃO TENTE ISSO", "aviso", "vermelho", 110)], em="aviso", fundo=CINZA), pausa=.7, **N)

# ---------------- parte 1 ----------------
parte("p1", 1, "Parte um: o padre dos caminhoneiros.", "O PADRE", "q_porto", G(1.2), [ge("padre", -.9, "acena", "feliz", .5)], [ob("q_carreta", 1.0, 0, -.9)], tom="animado")
f("b01", "Adelir Antônio de Carli nasceu em fevereiro de 1967. Onde? Aí já começa a confusão. Quase todo jornal diz Ampére, no interior do Paraná. Mas tem texto que diz Pelotas, no Rio Grande do Sul.", ["normal", "ironico", "ironico", "normal", "normal"],
  pl("vila", G(1.2), [ge("padre", 0, "acena", "feliz")], (), [et("ADELIR DE CARLI", 0, tam=100)]),
  pl("liso", W(4.2, 1.15), (), mapa(["AMPÉRE"]), em="Quase", fundo=AZUL),
  pl("redacao", G(1.2), [ge("reporter", -.6, "aponta", "bravo", vira=.3, para=[.6, 1.4, .3]), ge("editor", .6, "aponta", "bravo", vira=-.3, para=[-.6, 1.4, .3])], (), [ba("AMPÉRE!", "reporter", .1), ba("PELOTAS!", "editor", .8)], em="Mas"))
f("b02", "Antes da batina, ele foi borracheiro e trabalhou em posto de gasolina. Ou seja: conhecia caminhão por baixo.", ["normal", "ironico"],
  pl("a_oficina", G(1.0), [ge("caminhoneiro", .9, "ombros", "feliz", vira=-.3), ge("padre", -.7, "agachado", "feliz", vira=.4)], [ob("pneu", -.05, 0, .35, esc=1.2)], [et("BORRACHEIRO", "borracheiro")]),
  pl("estrada", W(5.0, 1.1), [ge("padre", -.9, "aponta", "maroto", 1.0, para=[.4, .7, .4])], [ob("q_carreta", .7, 0, -.4)], em="Ou", sons=[so("baixo", "toc")]))
f("b03", "Em 2003, virou padre. No ano seguinte, assumiu uma paróquia em Paranaguá, no litoral do Paraná.", ["normal", "normal"],
  pl("q_igreja", G(1.2), [ge("padre", -.45, "acena", "orgulhoso"), ge("senhora", .45, "bate_palma", "feliz")], (), [et("PADRE EM 2003", "padre")]),
  pl("liso", W(4.2, 1.15), (), mapa(["AMPÉRE", "PARANAGUÁ"], [(["AMPÉRE", "PARANAGUÁ"], VERM)]), em="No", fundo=VERDE))
f("b04", "O nome da igreja parece combinado: São Cristóvão. Para os católicos, ele é o protetor dos motoristas.", ["normal", "animado"],
  pl("q_igreja", W(6.4, 1.8), [ge("padre", .9, "aponta", "feliz", .6, para=[-1, 2.4, -1])], (), [et("SÃO CRISTÓVÃO", "São", tam=100)]),
  pl("c_boleia", G(1.2), [ge("caminhoneiro", 0, "acena", "feliz")], (), [et("PROTETOR DOS MOTORISTAS", "protetor", "verde", 80)], em="Para"))
f("b05", "E motorista era o que não faltava. A cidade tem um dos maiores portos de grãos do país. Na época da safra, a fila de caminhões passava de quilômetros.", ["animado", "normal", "surpresa"],
  pl("q_porto", W(6.6, 1.9), (), [ob("q_carreta", -1.8, 0, .2, cor="#4fb3a5", anda=1, fora=True, mov=[mv(0, 4, "reto", x=1.2)])], [et("O PORTO", .2)]),
  pl("estrada", W(7.6, 1.6, giro=.5), (), [ob("q_carreta", -3.6 + i * 3.7, 0, -.1, cor=c, id=f"c{i}", fora=True) for i, c in enumerate(["#ef7a5b", "#5b9bd5", "#ffc93a"])] + [ob("q_carreta", -2 + i * 3.7, 0, -2.3, cor=c, id=f"d{i}", fora=True) for i, c in enumerate(["#8a78c9", "#4fb3a5", "#d9604c"])], [et("FILA DE QUILÔMETROS", "fila", "vermelho")], em="Na", sons=[so("fila", "porta")]))
f("b06", "Em janeiro de 2004, um jornal contou trinta quilômetros de caminhão parado. Tinha gente esperando dias para descarregar. Dormindo na cabine, longe da família, sem lugar para tomar um banho.", ["surpresa", "normal", "serio"],
  pl("liso", W(4.3, 1.15), (), [ob("q_jornal", 0, .15, 0, foto="fila", texto="FILA DE|30 KM", esc=1.25)], fundo=CORAL),
  pl("estrada", G(1.2), [ge("caminhoneiro", -.55, "olha_relogio", "bravo", .7), ge("c_caminhoneira", .55, "ombros", "triste", .7)], [ob("q_carreta", .2, 0, -1.2, fora=True)], [et("ESPERANDO HÁ DIAS", "esperando", "branco")], em="Tinha"),
  pl("c_boleia", G(1.2), [ge("caminhoneiro", 0, "pensa", "dormindo")], em="Dormindo", ))
f("b07", "Foi para essa gente que o padre criou, em 2004, a Pastoral Rodoviária. E foi por ela que ele sonhou alto. No começo, só no papel.", ["normal", "animado", "ironico"],
  pl("q_porto", G(1.2), [ge("padre", -.5, "fala", "feliz", .5, vira=.4), ge("caminhoneiro", .5, "acena", "feliz", .5, vira=-.3)], [ob("q_carreta", .4, 0, -1.3, fora=True)], [et("PASTORAL RODOVIÁRIA", "Pastoral", tam=80)]),
  pl("liso", W(4.9, 1.1), [ge("padre", -2.0, "aponta", "festa", .4, vira=.4, para=[0, 1.3, .2])], [ob("q_abrigo", .5, .1, 0, planta=1)], em="sonhou", fundo=AMARELO))
f("b08", "O plano era um abrigo com mais de cem quartos, do lado do pátio dos caminhões. O terreno tinha sessenta e dois mil metros quadrados. Dá uns oito campos de futebol.", ["animado", "normal", "surpresa"],
  pl("q_porto", W(5.2, 1.25), (), [ob("q_abrigo", 0, 0, -.6)], [et("+ DE 100 QUARTOS", "cem", "verde", 100)]),
  pl("estadio", G(1.2), [ge("padre", -.5, "comemora", "festa"), ge("jogador", .5, "ombros", "confuso")], [ob("bola", 0, 0, .5)], [ba("OITO?!", "jogador", "oito")], em="Dá"))
f("b09", "A paróquia já tinha colocado uns oitocentos mil reais na obra. E faltava muito.", ["normal", "serio"],
  pl("terreno", G(1.2), [ge("pedreiro", -.7, "martela", "serio"), ge("padre", .5, "le", "serio")], (), [et("R$ 800 MIL", "oitocentos", tam=110)]),
  pl("terreno", G(1.2), [ge("padre", 0, "pensa", "triste")], (), [et("FALTAVA MUITO", "faltava", "branco")], em="E"))
f("b10", "Quem conviveu com ele descreve um homem que comprava briga pelos outros. Em 2006, denunciou violência contra moradores de rua. No mesmo ano, defendeu os donos das cantinas do porto, que iam ser retirados.", ["normal", "serio", "normal"],
  pl("rua", G(1.2), [ge("padre", 0, "fala", "bravo")], (), [et("COMPRAVA BRIGA", "comprava")]),
  pl("rua_noite", G(1.2), [ge("padre", -.45, "abraca", "serio", vira=.3), ge("catador", .45, "parado", "triste", vira=-.2)], em="denunciou"),
  pl("q_porto", G(1.2), [ge("senhora", -1.1, "comemora", "bravo", .4), ge("padre", 0, "desespero", "bravo", .5), ge("idoso", 1.1, "comemora", "bravo", .4, fase=1)], (), [ba("DAQUI NINGUÉM SAI!", "padre", "defendeu")], em="No"))
f("b11", "Mas briga boa não paga cimento. Ele precisava que o país olhasse para lá. E teve uma ideia que fez o país olhar para cima.", ["ironico", "normal", "suspense"],
  pl("terreno", G(1.2), [ge("padre", -.5, "ombros", "triste"), ge("pedreiro", .5, "nega", "triste")]),
  pl("q_igreja", G(1.35), [ge("padre", 0, "aponta_cima", "festa")], [ob("q_cacho", 1.2, 1.6, -1.6, n=7, raio=.4, esc=.8, fora=True, mov=[mv("ideia", 3, "reto", y=3.2)])], em="E", sons=[so("cima", "boing")]), pausa=.7)

# ---------------- parte 2 ----------------
parte("p2", 2, "Parte dois: a cadeira voadora.", "A CADEIRA VOADORA", "q_quintal", W(6.8, 1.9), [ge("q_americano", 1.6, "ombros", "maroto", .4)], [ob("q_cadeira82", -.6, 0, 0, esc=.82, fora=True)], tom="animado")
f("c01", "A ideia não nasceu no Paraná. Ela veio de um quintal da Califórnia, em julho de 1982.", ["normal", "normal"],
  pl("liso", G(1.1), [ge("narrador", -.9, "aponta", "feliz", para=[.7, 1.2, .3])], [ob("d_globo", .8, .9, 0, esc=.8)], fundo=AZUL),
  pl("q_quintal", G(1.2), [ge("q_americano", 0, "acena", "maroto")], (), [et("CALIFÓRNIA, 1982", .3)], em="Ela"))
f("c02", "Um homem chamado Larry Walters amarrou quarenta e dois balões de meteorologia numa cadeira de praia. Levou sanduíche, bebida e uma espingardinha de pressão, para estourar os balões na hora de descer.", ["surpresa", "ironico"],
  pl("q_quintal", W(6.6, 1.95), [ge("q_americano", -1.5, "aponta", "orgulhoso", .5, para=[.3, 2.4, 0])], [ob("q_cadeira82", .5, 0, 0, esc=.82, fora=True)], [et("42 BALÕES", "quarenta", tam=110)]),
  pl("q_quintal", W(5.0, 1.15, fixo=True), [ge("q_americano", -1.6, "calma", "orgulhoso")], [ob("caixa_sapato", 1.5, 0, 0, esc=1.5)], [et("SANDUÍCHE: OK", .1, "verde"), et("BEBIDA: OK", "bebida", "verde"), et("JUÍZO: ?", "estourar", "vermelho")], em="Levou"))
f("c03", "E sabe qual era o trabalho dele? Motorista de caminhão.", ["suspense", "surpresa"],
  pl("q_quintal", G(1.2), [ge("q_americano", 0, "ombros", "maroto")]),
  pl("estrada", G(1.2), [ge("q_americano", -.6, "acena", "festa", .7)], [ob("q_carreta", .4, 0, -1.1, cor="#5b9bd5", fora=True)], [et("CAMINHONEIRO!", 0, tam=120)], em="Motorista", sons=[so("Motorista", "batida")]), pausa=.5)
f("c04", "O plano era subir só um pouquinho. A corda que segurava a cadeira arrebentou. E ele foi parar a quase cinco mil metros de altura.", ["ironico", "surpresa", "surpresa"],
  pl("q_quintal", W(6.6, 1.95), [ge("q_americano", 0, "sentado", "feliz", .02, y=-.18, esc=.82, fora=True)], [ob("q_cadeira82", 0, 0, 0, esc=.82, fora=True)]),
  pl("q_quintal", W(6.6, 2.1, treme=.4), [ge("q_americano", 0, "sentado", "grito", .02, y=-.18, esc=.82, fora=True, mov=[mv(.1, 3.4, "suave", y=4.6)])], [ob("q_cadeira82", 0, 0, 0, esc=.82, fora=True, mov=[mv(.1, 3.4, "suave", y=4.78)])], em="corda", sons=[so("arrebentou", "boing")]),
  pl("ceu", W(7.0, 1.4), [ge("q_americano", 0, "sentado", "assustado", .02, y=-.38, esc=.82, fora=True)], [ob("q_cadeira82", 0, -.2, 0, esc=.82, fora=True)], [et("QUASE 5 MIL METROS", "cinco", "azul")], em="E"))
f("c05", "Dois aviões de passageiros avistaram a cena. Imagine explicar isso para a torre: tem um moço ali fora, numa cadeira.", ["normal", "ironico"],
  pl("ceu", W(6.6, 1.7), [ge("q_americano", 1.5, "sentado", "assustado", -.6, y=.2, esc=.5, acena=True, fora=True)], [ob("q_cadeira82", 1.5, .3, -.62, esc=.5, fora=True), ob("aviaozinho", -3.4, 1.5, -.5, esc=1.3, fora=True, mov=[mv(0, 4, "reto", x=-.6)])]),
  pl("b_cabine", G(1.2), [ge("a_piloto", -.45, "telefone", "assustado"), ge("a_piloto2", .45, "aponta", "confuso", para=[1.2, 1.7, .6])], (), [ba("NUMA CADEIRA, SIM", "a_piloto", "explicar")], em="Imagine"))
f("c06", "Ele estourou alguns balões, deixou a arma cair, enroscou num fio de luz e apagou o bairro por vinte minutos. Saiu inteiro. E com uma multa de mil e quinhentos dólares.", ["animado", "normal", "ironico"],
  pl("ceu", W(7.0, 1.4), [ge("q_americano", 0, "sentado", "grito", .02, y=-.38, esc=.82, fora=True)], [ob("q_cadeira82", 0, -.2, 0, esc=.82, n=14, fora=True)], [es("POC!", "estourou", .2)], sons=[so("estourou", "batida"), so("alguns", "batida")]),
  pl("rua_noite", W(6.0, 1.9), [ge("q_americano", 0, "sentado", "confuso", .3, y=.2, esc=.7, fora=True)], [ob("q_poste", 0, 0, 0, fora=True), ob("q_cadeira82", 0, .4, .28, esc=.6, n=9, fora=True)], [et("CADÊ A LUZ?", "apagou", "vermelho")], em="enroscou", sons=[so("apagou", "porta")]),
  pl("q_quintal", G(1.2), [ge("policial", -.55, "escreve", "serio", vira=.3), ge("q_americano", .55, "ombros", "maroto", vira=-.2)], (), [et("MULTA!", "multa", "vermelho", 110)], em="Saiu"), pausa=.5)
f("c07", "E ele nem foi o primeiro. Em 1937, um cinegrafista se amarrou a uns trinta balões, nos Estados Unidos, para filmar do alto. A corda arrebentou. Pois é, a corda sempre arrebenta.", ["animado", "normal", "surpresa", "ironico"],
  pl("fazenda", W(6.4, 1.9), [ge("q_cinegrafista", 0, "sentado", "feliz", .02, y=-.18, esc=.8, fora=True)], [ob("q_cadeira82", 0, 0, 0, esc=.8, n=16, fora=True)], [et("1937", .3, "branco", 130)]),
  pl("fazenda", W(6.4, 2.1), [ge("q_cinegrafista", 0, "sentado", "grito", .02, y=-.18, esc=.8, fora=True, mov=[mv(.1, 3.8, "suave", y=4.4)]), ge("fazendeiro", -1.6, "desespero", "assustado", .5)], [ob("q_cadeira82", 0, 0, 0, esc=.8, n=16, fora=True, mov=[mv(.1, 3.8, "suave", y=4.58)])], [et("DE NOVO?!", "sempre", "vermelho")], em="corda", sons=[so("arrebentou", "boing")]))
f("c08", "Quem salvou o homem foi alguém que correu atrás dele de carro, com um rifle, e furou os balões um a um, até ele descer. Sabe quem era o atirador? Um padre.", ["normal", "suspense", "surpresa"],
  pl("estrada", W(5.6, 1.3), [ge("q_padre37", -1.4, "corre", "serio", .9, vira=1.2, mov=[mv(0, 3.5, "reto", x=1.0)])], [ob("carro_antigo", .9, 0, -.8, fora=True)], sons=[so(.2, "passos")]),
  pl("ceu", W(7.0, 1.4), [ge("q_cinegrafista", 0, "sentado", "assustado", .02, y=-.38, esc=.8, fora=True)], [ob("q_cadeira82", 0, -.2, 0, esc=.8, n=10, fora=True)], [es("POC!", "balões", .2)], em="furou", sons=[so("furou", "batida"), so("descer", "batida")]),
  pl("fazenda", G(1.2), [ge("q_padre37", 0, "acena", "maroto")], (), [et("UM PADRE", 0, tam=130)], em="padre", sons=[so(.1, "torcida")]), pausa=.7)
f("c09", "Só que nem toda história dessas termina rindo. Em 1992, um japonês afinador de pianos decolou rumo aos Estados Unidos. Um avião de busca ainda viu a gôndola, a oitocentos quilômetros da costa. Depois, nunca mais.", ["serio", "normal", "serio", "serio"],
  pl("liso", G(1.2), [ge("narrador", 0, "parado", "serio")], fundo=CINZA),
  pl("mar", W(6.6, 1.9), [ge("q_japones", 0, "acena", "feliz", -.1, y=.1, esc=.85, fora=True)], [ob("a_cesta", 0, .1, -.3, fora=True), ob("q_cacho", 0, 2.4, -.4, n=16, raio=.7, fora=True)], [et("JAPÃO, 1992", .2, "branco")], em="Em"),
  pl("mar_calmo_noite", W(6.2, 1.5), (), [ob("q_cacho", 0, 1.7, -4, n=12, raio=.6, esc=.6, fora=True, mov=[mv(0, 5, "reto", x=2.6, y=2.6, esc=.2)])], [et("NUNCA MAIS", "nunca", "branco")], em="avião"), **N)
f("c10", "Guarde o motivo, porque ele explica tudo o que vem depois. Balão não tem volante. Dá para subir, soltando peso. Dá para descer, perdendo balão. Mas quem escolhe o lado é o vento.", ["suspense", "surpresa", "normal", "normal", "serio"],
  pl("liso", G(1.2), [ge("narrador", -.7, "nega", "serio")], [ob("c_volante", .8, 1.0, 0, esc=2.2)], [et("NÃO TEM VOLANTE", "volante", "vermelho", 100)], fundo=ROXO),
  pl("ceu", W(6.8, 1.9), (), [ob("baloes", -1.2, -.5, 0, esc=.7, fora=True, mov=[mv("subir", 1.6, y=.5), mv("descer", 1.6, y=-.6)])], [et("SOBE", "subir", "verde"), et("DESCE", "descer", "azul")], em="Dá"),
  pl("ceu", W(6.8, 1.7), (), [ob("baloes", -2.6, -.2, 0, esc=.7, fora=True, mov=[mv(0, 3, "reto", x=2.4)]), ob("b_vento", -.8, 1.4, .8, esc=2.2, fora=True)], [et("QUEM MANDA É O VENTO", "vento", tam=96)], em="Mas", sons=[so("vento", "disco")]), pausa=.8, **S)

# ---------------- parte 3 ----------------
parte("p3", 3, "Parte três: o voo que deu certo.", "DEU CERTO", "praca", W(6.8, 1.9), [ge("campista", -1.7, "bate_palma", "festa", .5), ge("moradora", 1.7, "acena", "feliz", .5)] + voo(0, 0, .95, "festa", acena=True)[0], voo(0, 0, .95)[1], tom="animado")
f("d01", "Treze de janeiro de 2008. O padre decola de Ampére, a terra dele, com cerca de seiscentos balões. Passa dos cinco mil metros de altura.", ["normal", "animado", "surpresa"],
  pl("liso", W(4.0, 1.0), (), [ob("b_folhinha", 0, .1, 0, mes="JANEIRO", dia="13", esc=1.3)], fundo=CORAL),
  pv("praca", W(7.0, 2.0), voo(0, 0, .95, "festa", acena=True, mov=[("decola", 3.4, "suave", dict(y=1.6))]), [et("600 BALÕES", "seiscentos", tam=110)], em="padre", g=[ge("campista", -1.8, "bate_palma", "festa", .6), ge("senhora", 1.8, "acena", "feliz", .6)], sons=[so("decola", "torcida")]),
  pv("ceu", W(7.5, 1.35), voo(0, -.4, 1, "orgulhoso"), [et("5.300 METROS", "cinco", "azul", 110)], em="Passa"))
f("d02", "Umas quatro horas depois, pousa inteiro, em San Antonio. Que fica na Argentina. Foi de cadeira para outro país.", ["normal", "surpresa", "ironico"],
  pv("fazenda", W(6.8, 1.9), voo(0, 1.4, .95, "feliz", mov=[(0, 2.2, "suave", dict(y=0))]), sons=[so("inteiro", "toc")]),
  pl("fazenda", G(1.2), [ge("q_padre", -.6, "comemora", "festa"), ge("b_gaucho", .6, "susto", "confuso")], (), [ba("¿DE DÓNDE SALIÓ?", "b_gaucho", "Argentina")], em="Que", sons=[so("Argentina", "torcida")]))
f("d03", "E qual foi a distância? Tem jornal que escreve vinte e cinco quilômetros. Tem jornal que escreve cento e dez. No mapa, em linha reta, dá uns trinta.", ["suspense", "normal", "ironico", "normal"],
  pl("liso", G(1.2), [ge("reporter", -.75, "le", "serio", vira=.2), ge("editor", .75, "le", "bravo", vira=-.2)], (), [ba("25 KM", "reporter", "vinte"), ba("110 KM", "editor", "cento")], fundo=VERDE),
  pl("liso", W(4.2, 1.15), (), mapa(["AMPÉRE", "ARGENTINA"], [(["AMPÉRE", "ARGENTINA"], VERM)], perto=["AMPÉRE", 9], nomes={"ARGENTINA": "SAN ANTONIO (ARG.)"}), [et("EM LINHA RETA: UNS 30 KM", "reta", tam=80)], em="No", fundo=VERDE), pausa=.5)
f("d04", "Guarde essa também: nem no voo que deu certo os números combinam.", "ironico",
  pl("c_arquivao", G(1.2), [ge("narrador", 0, "desconfia", "confuso")], (), [et("HMMM...", .4)]))
f("d05", "Sobre o preparo dele, também existem duas versões. O padre contava que tinha muita experiência com paraquedas, montanha e mergulho.", ["normal", "normal"],
  pl("redacao", G(1.2), [ge("reporter", -.5, "entrevista", "serio", vira=.4), ge("padre", .5, "fala", "orgulhoso", vira=-.3)], [ob("microfone", com="reporter", esc=1.4)], [et("VERSÃO 1", "duas", "verde")]),
  pl("ceu", W(6.0, 1.5), [ge("q_padre", 0, "sentado", "orgulhoso", 0, y=.3, fora=True, mov=[mv(0, 4, "reto", y=-.5)])], [ob("paraquedas", 0, .3, 0, fora=True, mov=[mv(0, 4, "reto", y=-.5)])], em="experiência"))
f("d06", "Já um instrutor de parapente, de Curitiba, disse aos jornais que ele era indisciplinado e que deixou o curso quase no começo, sem fazer as aulas de teoria.", "serio",
  pl("morro", G(1.2), [ge("q_instrutor", 0, "nega", "serio")], (), [et("VERSÃO 2", 0, "vermelho")]),
  pl("escola", G(1.2), [ge("q_instrutor", -.7, "aponta", "bravo", vira=.3, para=[1.0, 1.5, .2])], [ob("mesa", .8, 0, 0)], [et("CADEIRA VAZIA", .2, "branco")], em="deixou"))
f("d07", "E o que se aprende na teoria? Ler o tempo. Ler o vento. Saber a hora de não subir.", ["suspense", "serio", "serio", "serio"],
  pl("escola", G(1.2), [ge("q_instrutor", 0, "fala", "serio")], (), [et("LER O TEMPO", "tempo", "azul"), et("LER O VENTO", "vento", "azul")]),
  pl("q_igreja", W(5.6, 1.7), (), [ob("b_vento", 0, 1.6, 0, esc=2.6, fora=True)], [et("SABER NÃO SUBIR", "não", "vermelho", 100)], em="Saber"), pausa=.6, **S)
f("d08", "O voo da Argentina chamou atenção. Mas, segundo o jornal O Povo, não deu dinheiro suficiente. E o padre decidiu fazer um voo maior. Muito maior.", ["animado", "serio", "normal", "suspense"],
  pl("liso", W(4.3, 1.15), (), [ob("q_jornal", 0, .15, 0, texto="PADRE|VOADOR", esc=1.25)], fundo=AMARELO),
  pl("q_igreja", G(1.2), [ge("padre", -.4, "pensa", "triste")], [ob("moedas", .6, 0, .2)], [et("NÃO DEU", "não", "branco")], em="Mas"),
  pl("q_igreja", G(1.3), [ge("padre", 0, "aponta_cima", "serio")], [ob("q_cacho", 0, 2.2, -2.5, n=34, raio=1.6, fora=True)], [et("MUITO MAIOR", "Muito", tam=110)], em="fazer", sons=[so("Muito", "batida")]), pausa=.7)

# ---------------- parte 4 ----------------
parte("p4", 4, "Parte quatro: mil balões e um céu fechado.", "CÉU FECHADO", "q_igreja", W(6.8, 1.9), (), [ob("baloes", .6, 0, 0, esc=.8, fora=True), ob("q_cilindro", 2.1, 0, .3), ob("q_cilindro", 2.6, 0, .1, id="h2", cor="#6fa8c4")])
f("e01", "O plano era ficar vinte horas no ar. Uma a mais do que o recorde, que seria de dezenove horas e de dois americanos. Isso é o que a equipe dele dizia.", ["animado", "normal", "suspense"],
  pl("liso", W(4.6, 1.0), (), [ob("relogio", 0, .1, 0, hora=[8, 0], esc=1.15)], [et("20 HORAS NO AR", "vinte", tam=100)], fundo=AZUL),
  pl("q_igreja", G(1.2), [ge("padre", -.5, "fala", "orgulhoso", vira=.2), ge("secretaria", .5, "escreve", "serio", vira=-.3)], (), [et("RECORDE: 19 HORAS?", .1)], em="recorde"))
f("e02", "E aqui tem uma coisa estranha. Dois anos depois, em 2010, o Guinness registrou como o mais longo voo desse tipo um de treze horas e trinta e seis minutos.", ["suspense", "normal"],
  pl("c_arquivao", G(1.2), [ge("narrador", 0, "desconfia", "confuso")]),
  pl("liso", W(4.4, 1.1), (), [ob("papel", 0, .3, 0, texto="13h36", w=2.6, h=1.5)], [et("RECORDE DE 2010", .1)], em="registrou", fundo=ROXO, sons=[so("treze", "toc")]), **S)
f("e03", "Ué. E as dezenove horas? Um jornal lembrou que esse tipo de voo nem era reconhecido pelas entidades de balonismo. Nós procuramos o tal recorde, e não achamos.", ["surpresa", "suspense", "normal", "ironico"],
  pl("liso", G(1.2), [ge("narrador", 0, "ombros", "confuso")], (), [et("19 É MAIS QUE 13!", "dezenove", "vermelho")], fundo=ROXO),
  pl("redacao", G(1.2), [ge("editor", 0, "le", "serio")], em="jornal"),
  pl("arquivo_geral", G(1.2), [ge("narrador", -.6, "agachado", "confuso")], [ob("pilha", .6), ob("pilha", 1.3, 0, -.3, id="p2")], [et("NÃO ACHAMOS", "achamos", "branco")], em="Nós"), pausa=.6)
f("e04", "O destino também tem duas versões. Quase todos os textos falam em Dourados, no Mato Grosso do Sul, onde morava um irmão dele. Isso dá mais de setecentos quilômetros.", ["suspense", "normal", "surpresa"],
  pl("liso", G(1.2), [ge("padre", 0, "ombros", "maroto")], (), [et("PARA ONDE?", .2)], fundo=VERDE),
  pl("liso", W(4.2, 1.15), (), mapa(["PARANAGUÁ", "DOURADOS"], [(["PARANAGUÁ", "DOURADOS"], VERM)]), em="Quase", fundo=VERDE))
f("e05", "Mas uma reportagem daquela mesma semana dizia Ponta Grossa, no próprio Paraná. Bem mais perto. Até isso ficou no ar.", ["normal", "normal", "ironico"],
  pl("redacao", G(1.2), [ge("reporter", 0, "telefone", "serio")], [ob("fone", com="reporter")]),
  pl("liso", W(4.2, 1.15), (), mapa(["PARANAGUÁ", "DOURADOS", "PONTA GROSSA"], [(["PARANAGUÁ", "PONTA GROSSA"], AZ)]), em="Ponta", fundo=CORAL), pausa=.5)
f("e06", "Vinte de abril de 2008, um domingo. O céu de Paranaguá amanheceu cinza, com pancadas de chuva.", ["serio", "serio"],
  pl("liso", W(4.0, 1.0), (), [ob("b_folhinha", 0, .1, 0, mes="ABRIL", dia="20", esc=1.3)], fundo=CINZA),
  pl("terreno_chuva", G(1.35), [ge("padre", 0, "aponta_cima", "serio")], (), [et("CHUVA", "chuva", "azul", 110)], em="céu", sons=[so("chuva", "chuva")]), **S)
f("e07", "Um empresário da equipe de apoio contou depois que o padre foi aconselhado a adiar. Ele preferiu manter o voo.", ["serio", "serio"],
  pl("q_igreja", G(1.2), [ge("empresario", -.5, "calma", "serio", vira=.4), ge("padre", .5, "nega", "serio", vira=-.3)], (), [ba("VAMOS ADIAR?", "empresario", "aconselhado")]),
  pl("q_igreja", G(1.4), [ge("padre", 0, "aponta_cima", "feliz")], em="Ele"), pausa=.6, **S)
f("e08", "Primeiro, ele rezou uma missa, com fiéis, curiosos e imprensa. Depois, vestiu a roupa térmica e conferiu a bagagem.", ["normal", "normal"],
  pl("q_igreja", G(1.2), [ge("senhora", -1.3, "b_reza", "serio", .2, vira=.6), ge("padre", 0, "fala", "feliz"), ge("caminhoneiro", 1.3, "b_reza", "serio", .2, vira=-.6)], (), [et("A MISSA", "missa", "branco")]),
  pl("q_igreja", G(1.2), [ge("q_padre", 0, "acena", "orgulhoso")], (), [et("ROUPA TÉRMICA", "roupa")], em="Depois"))
f("e09", "Paraquedas, colete salva-vidas, água, comida, celular, telefone por satélite e um aparelho de GPS. No papel, estava tudo ali.", ["normal", "suspense"],
  pl("q_igreja", G(1.0), (), [ob("colete", -1.5, .1, .2, esc=1.3), ob("garrafa_agua", -.65, .1, .2, esc=1.5), ob("celular", .3, .1, .2, esc=.8, msgs="ALÔ?|SATÉLITE"), ob("gps", 1.35, .1, .2, esc=1.9)], [et("A BAGAGEM", 0)]),
  pl("q_igreja", G(1.2), [ge("q_padre", -.6, "le", "confuso")], [ob("gps", .55, .7, .2, esc=2)], em="papel"), pausa=.5)
f("e10", "Uma hora da tarde. A multidão aplaude. E mil balões coloridos puxam a cadeira para dentro das nuvens.", ["normal", "animado", "suspense"],
  pl("liso", W(4.6, 1.0), (), [ob("relogio", 0, .1, 0, hora=[13, 0], esc=1.15)], fundo=AMARELO, sons=[so(.2, "toc")]),
  pl("q_igreja", G(1.2), [ge("senhora", -1.4, "bate_palma", "feliz"), ge("caminhoneiro", -.5, "acena", "festa"), ge("c_caminhoneira", .5, "comemora", "festa"), ge("aluno", 1.35, "acena", "feliz")], (), em="multidão", sons=[so("aplaude", "torcida")]),
  pv("q_igreja", W(7.4, 2.1), voo(.4, 0, 1, "festa", acena=True, mov=[(0, 4.5, "suave", dict(y=2.3))]), [et("SUBIU", "puxam", tam=130)], em="E"), pausa=.8)

# ---------------- parte 5 ----------------
parte("p5", 5, "Parte cinco: oito horas no ar.", "OITO HORAS NO AR", "ceu_chuva", W(7.5, 1.35), *voo(0, -.4, 1, "serio"), tom="serio")
f("h01", "Vinte minutos depois da decolagem, ele já estava a cinco mil e oitocentos metros. Quase o dobro do que tinha planejado.", ["surpresa", "suspense"],
  pl("liso", W(4.2, 1.15), (), [ob("q_altura", 0, .12, 0)], fundo=AZUL),
  pv("c_nuvens", W(7.5, 1.4), voo(0, -.3, 1, "assustado"), [et("O DOBRO DO PLANO", "dobro", "vermelho")], em="Quase"), **S)
f("h02", "Para comparar: é quase duas vezes o Pico da Neblina, a montanha mais alta do Brasil. Lá em cima, o ar é pouco, e o frio é de congelar.", ["normal", "serio"],
  pl("liso", W(3.9, 1.15, giro=-.35), (), [ob("q_altura", 0, .12, 0)], fundo=CORAL),
  pl("ceu", G(1.2), [ge("q_padre", -.6, "b_treme", "assustado")], [ob("b_termometro_frio", .75, .1, 0)], em="Lá"), **S)
f("h03", "Pelo rádio, ele mandou notícia. Disse que estava bem de saúde e de consciência tranquila. E que fazia muito frio.", ["normal", "normal", "serio"],
  pv("ceu", W(3.3, 1.2), voo(0, 0, 1, "feliz")),
  pl("q_igreja", G(1.2), [ge("secretaria", -.6, "telefone", "feliz"), ge("caminhoneiro", .5, "bate_palma", "feliz")], [ob("fone", com="secretaria")], [et("“ESTOU BEM”", "bem", "verde")], em="Disse"),
  pv("c_nuvens", W(3.3, 1.2), voo(0, 0, 1, "serio"), em="fazia"))
f("h04", "Só que os balões não iam para o interior. O tempo ruim empurrava a cadeira para o outro lado. E, do outro lado de Paranaguá, só tem o oceano.", ["suspense", "serio", "suspense"],
  pl("liso", W(4.2, 1.15), (), mapa(["PARANAGUÁ"], [(["PARANAGUÁ", "MAR1"], VERM)]), [et("LADO ERRADO", "interior", "vermelho")], fundo=CINZA),
  pv("ceu_chuva", W(7.0, 1.7, treme=.6), voo(-1.2, -.3, 1, "assustado", mov=[(0, 4, "reto", dict(x=1.4))]), em="tempo", sons=[so("empurrava", "disco")]),
  pv("mar", W(7.4, 1.8), voo(-1.6, .6, .55, "assustado", z=-1, mov=[(0, 4, "reto", dict(x=1.6, y=1.0))]), [et("O OCEANO", "oceano", "azul", 110)], em="E"), **S)
f("h05", "A tarde foi embora. E é aqui que entra a ligação mais angustiante dessa história.", ["serio", "suspense"],
  pv("q_mar_tarde", W(7.4, 1.8), voo(-.8, .8, .5, "serio", z=-1.5, mov=[(0, 4, "reto", dict(x=.8))])),
  pv("q_ceu_noite", W(7.5, 1.35), voo(0, -.4, 1, "assustado"), em="E"), **S)
f("h06", "Pelo telefone por satélite, ele pediu ajuda para mexer no GPS. Sem as coordenadas, latitude e longitude, ninguém em terra saberia onde procurar.", ["serio", "serio"],
  pl("q_ceu_noite", G(1.35), [ge("q_padre", 0, "telefone", "assustado")], [ob("fone", com="q_padre")], [ba("COMO MEXE NISSO?", "q_padre", "ajuda")]),
  pl("q_ceu_noite", W(4.0, 1.1), (), [ob("q_gps", 0, .1, 0)], em="Sem", sons=[so("latitude", "toc"), so("longitude", "toc")]),
  pl("torre", G(1.2), [ge("controlador", -.5, "telefone", "assustado"), ge("policial", .6, "escreve", "serio")], [ob("fone", com="controlador")], [et("ONDE ELE ESTÁ?", .1, "branco")], em="ninguém"), **S)
f("h07", "É como ligar para o socorro, no escuro, e não conseguir ler a placa da rua. E a bateria do telefone estava acabando.", ["normal", "suspense"],
  pl("rua_noite", G(1.2), [ge("narrador", -.5, "telefone", "assustado")], [ob("fone", com="narrador"), ob("placa_madeira", .8, 0, 0, texto="RUA ???")]),
  pl("q_ceu_noite", W(3.6, 1.0), (), [ob("celular", 0, .1, 0, msgs="BATERIA|FRACA...", esc=1.05)], [et("ACABANDO", "acabando", "vermelho", 100)], em="bateria", sons=[so("bateria", "toc"), so("acabando", "toc")]), pausa=.6, **S)
f("h08", "Entre oito e quarenta e cinco e nove da noite, veio o último contato. Ele avisou que estava perdendo altura e que ia pousar no mar.", ["serio", "serio"],
  pl("liso", W(4.6, 1.0), (), [ob("relogio", 0, .1, 0, hora=[20, 45], esc=1.15)], fundo=NOITE, sons=[so(.4, "toc"), so(1.4, "toc"), so(2.4, "toc")]),
  pv("mar_calmo_noite", W(7.6, 1.9), voo(.4, 1.6, .55, "assustado", z=-1.5, mov=[(0, 6, "suave", dict(y=.7, x=.9))]), em="Ele"), pausa=.7, **S)
f("h09", "A que distância da praia? Um texto diz cinco quilômetros. Outro, vinte e cinco. Outro, mais de cinquenta. Com uma diferença dessas, imagine procurar alguém na água, à noite.", ["suspense", "normal", "normal", "serio", "serio"],
  pl("liso", W(4.2, 1.15), (), mapa(["S. FRANCISCO DO SUL"], [], duvida="MAR2"), [et("5 KM? 25? 50?", "cinco", tam=100)], fundo=NOITE),
  pl("mar_calmo_noite", W(6.2, 1.3), (), [ob("traineira", -.8, 0, .2, fora=True, mov=[mv(0, 5, "reto", x=.8)])], em="diferença"), **S)
f("h10", "Depois disso, silêncio.", "serio",
  pl("mar_calmo_noite", W(6.4, 1.6, sobe=.4), (), ()), pausa=1.3, **N)

# ---------------- parte 6 ----------------
parte("p6", 6, "Parte seis: a busca.", "A BUSCA", "mar", W(6.2, 1.4), (), [ob("b_navio_busca", -.6, 0, 0, fora=True), ob("b_helicoptero", 1.9, 2.0, -.8, fora=True)], tom="serio")
f("i01", "Na segunda-feira, começou uma operação enorme no litoral de Santa Catarina. Navio da Marinha, avião da Força Aérea, bombeiros, lanchas e barcos de pesca.", ["serio", "normal"],
  pl("liso", W(4.2, 1.15), (), mapa(["PARANAGUÁ", "S. FRANCISCO DO SUL", "FLORIANÓPOLIS"]), fundo=AZUL),
  pl("mar", W(6.4, 1.4), (), [ob("b_navio_busca", -1.6, 0, -.6, fora=True, mov=[mv(0, 4, "reto", x=-.4)]), ob("aviaozinho", 2.8, 2.5, -1, fora=True, mov=[mv(0, 4, "reto", x=.6)])], [et("MARINHA E FORÇA AÉREA", "Marinha", tam=80)], em="Navio"),
  pl("mar", W(5.8, 1.3), [ge("bombeiro", -1.3, "binoculo", "serio", y=.42, fora=True), ge("pescador", -.5, "aponta", "serio", y=.42, fora=True, para=[1.6, 1.4, 0])], [ob("barco", -.9, 0, .35, fora=True), ob("binoculo", 0, .64, -.02, com="bombeiro"), ob("traineira", 1.8, 0, -1.4, fora=True)], em="bombeiros"))
f("i02", "No segundo dia, veio um sinal. Um cacho de balões coloridos, boiando no mar, ainda cheios. O padre não estava com eles.", ["suspense", "surpresa", "serio"],
  pl("mar", G(1.2), [ge("marinheiro", 0, "aponta", "assustado", y=.42, para=[1.4, 1.2, .6])], [ob("barco", 0, 0, .35, fora=True)]),
  pl("mar", W(5.0, .7), (), [ob("q_cacho", 0, .02, 0, agua=1, raio=1.4)], [et("SÓ OS BALÕES", "boiando", "branco", 100)], em="cacho"),
  pl("mar", W(6.4, 1.2), (), [ob("q_cacho", 0, .02, -1, agua=1, raio=1.0)], em="padre"), **S)
f("i03", "Mesmo assim, havia esperança. Um comandante dos bombeiros falou em oitenta por cento de chance de vida. O padre tinha colete, cadeira que boiava e comida para uns cinco dias.", ["normal", "animado", "normal"],
  pl("praia", G(1.2), [ge("bombeiro", 0, "fala", "serio")], (), [et("80% DE CHANCE", "oitenta", "verde", 110)]),
  pl("mar", W(4.2, .7), (), [ob("colete", -1.1, .05, 0, esc=1.4), ob("boia", 0, .0, .1, esc=1.4), ob("garrafa_agua", 1.1, .05, 0, esc=1.4)], [et("COMIDA PARA 5 DIAS", "comida")], em="colete"))
f("i04", "Na paróquia, os fiéis faziam vigília. Todo dia, a mesma pergunta. Todo dia, a mesma resposta.", ["serio", "serio", "serio"],
  pl("capela_noite", G(1.2), [ge("senhora", -1.0, "b_reza", "triste"), ge("caminhoneiro", 0, "b_reza", "triste"), ge("moradora", 1.0, "b_reza", "triste")], [ob("vela_flor", -.5, 0, .5), ob("vela_flor", .5, 0, .5, id="v2")], [et("A VIGÍLIA", "vigília", "branco")]),
  pl("capela_noite", W(4.6, 1.0), (), [ob("vela_flor", 0, .1, 1.0, esc=1.6)], em="Todo"), **N)
f("i05", "Quatro dias depois do voo, a Força Aérea parou. No fim de abril, a Marinha também. As chances, àquela altura, eram muito pequenas.", ["serio", "serio", "serio"],
  pl("quartel", G(1.2), [ge("piloto", -.5, "parado", "triste"), ge("militar", .5, "parado", "triste")], (), [et("FIM DAS BUSCAS", "parou", "branco")]),
  pl("q_mar_tarde", W(6.4, 1.4), (), [ob("b_navio_busca", -.4, 0, 0, fora=True, mov=[mv(0, 4, "reto", x=1.6)])], em="Marinha"), pausa=.7, **N)
f("i06", "Passou maio. Passou junho. No começo de julho, um rebocador que trabalhava para a Petrobras encontrou o padre, sem vida, no mar do Rio de Janeiro, a uns cem quilômetros da costa.", ["serio", "serio", "serio"],
  pl("liso", W(4.0, 1.0), (), [ob("b_folhinha", 0, .1, 0, mes="MAIO", dia="2008", esc=1.3)], fundo=CINZA),
  pl("liso", W(4.0, 1.0), (), [ob("b_folhinha", 0, .1, 0, mes="JUNHO", dia="2008", esc=1.3)], em="junho", fundo=CINZA),
  pl("q_mar_tarde", W(6.8, 1.5), (), [ob("b_navio_busca", 0, 0, -1, fora=True)], [et("JULHO DE 2008", .2, "branco")], em="No"), pausa=.8, respira=.6, **N)
f("i07", "É perto de mil quilômetros longe de onde ele decolou. O exame de DNA, com a ajuda de um irmão, confirmou no fim do mês.", ["serio", "serio"],
  pl("liso", W(4.2, 1.15), (), mapa(["PARANAGUÁ", "RIO DE JANEIRO", "ACHADO"], [(["PARANAGUÁ", "MAR1", "MAR2", "MAR3", "ACHADO"], VERM)]), fundo=NOITE),
  pl("laboratorio", G(1.2), [ge("cientista", 0, "le", "serio")], (), [et("CONFIRMADO", "confirmou", "branco")], em="exame"), **N)
f("i08", "O dia? Três ou quatro de julho, depende do jornal. O lugar? Uns escrevem Macaé, outros, Maricá. Nem na despedida os papéis se acertaram.", ["normal", "normal", "normal", "normal", "serio"],
  pl("c_arquivao", G(1.2), [ge("narrador", -.7, "le", "serio")], [ob("q_jornal", .8, .2, 0, texto="DIA 3?|DIA 4?")]),
  pl("redacao", G(1.2), [ge("reporter", -.6, "ombros", "triste"), ge("editor", .6, "ombros", "triste")], (), [et("MACAÉ OU MARICÁ?", "Macaé", "branco")], em="lugar"), pausa=.6, **N)
f("i09", "Em agosto, ele voltou para Paranaguá. Motociclistas escoltaram a chegada. Teve buzinaço. Teve palma. A igreja lotou.", ["serio", "serio", "normal", "normal", "serio"],
  pl("estrada", W(7.0, 1.5, giro=.3), (), [ob("q_moto", -2.4 + i * 1.8, 0, .7 - (i % 2) * .5, cor=c, id=f"m{i}", fora=True, mov=[mv(0, 6, "reto", x=-1.2 + i * 1.8)]) for i, c in enumerate(["#d0453a", "#4fb3a5", "#ffc93a"])] + [ob("q_carreta", -1.6, 0, -1.9, anda=1, cor="#5b9bd5", fora=True, mov=[mv(0, 6, "reto", x=.4)])], [et("O ÚLTIMO CAMINHO", "chegada", "branco")]),
  pl("q_igreja", G(1.2), [ge("caminhoneiro", -1.3, "bate_palma", "triste"), ge("senhora", -.45, "bate_palma", "triste"), ge("c_caminhoneira", .45, "bate_palma", "triste"), ge("idoso", 1.3, "bate_palma", "triste")], em="palma"), **N)
f("i10", "No dia seguinte, cerca de quinhentas pessoas se despediram dele em Ampére.", "serio",
  pl("q_igreja", W(5.4, 1.4), [ge("moradora", -.9, "b_reza", "triste", .3), ge("campista", .9, "parado", "triste", .3)], [ob("b_flores", -.25, 0, .4, esc=1.3), ob("vela_flor", .3, 0, .4, esc=1.2)]), pausa=1.0, **N)

# ---------------- parte 7 ----------------
parte("p7", 7, "Parte sete: o que ficou.", "O QUE FICOU", "q_porto", G(1.2), [ge("caminhoneiro", -.9, "pensa", "serio", .5)], [ob("q_carreta", 1.0, 0, -.9)])
f("j01", "O abrigo dos cem quartos não ficou pronto. Um ano depois, a sede da pastoral estava sem luz e sem telefone. Em 2023, os jornais diziam que ela estava fechada.", ["serio", "serio", "serio"],
  pl("terreno", W(5.2, 1.2), (), [ob("q_abrigo", 0, .1, 0, planta=1)], [et("NÃO FICOU PRONTO", "pronto", "branco")]),
  pl("sala_noite", G(1.2), [ge("secretaria", -.4, "ombros", "triste")], [ob("b_lamparina", .5, 0, .2)], [et("SEM LUZ, SEM TELEFONE", "luz", "branco", 80)], em="ano"),
  pl("terreno", G(1.2), [ge("caminhoneiro", -.7, "parado", "triste")], [ob("placa_madeira", .6, 0, 0, texto="FECHADO")], em="Em"), **N)
f("j02", "Mas uma parte dele ficou no endereço. A rua da igreja, em Paranaguá, hoje se chama Padre Adelir de Carli.", ["normal", "animado"],
  pl("q_igreja", W(6.2, 1.7), [ge("senhora", .9, "acena", "feliz", .6)], ()),
  pl("q_igreja", G(1.2), [ge("caminhoneiro", -1.5, "acena", "feliz", .2)], [ob("q_rua", .4, 0, 0)], em="rua"), pausa=.6)
f("j03", "E o voo de cadeira? Dá para fazer sem tragédia? Em 2010, outro americano atravessou o mar entre a Inglaterra e a França com cinquenta e quatro balões. Pousou bem.", ["suspense", "suspense", "animado", "normal"],
  pl("liso", G(1.2), [ge("narrador", 0, "pensa", "confuso")], fundo=ROXO),
  pl("mar", W(7.0, 1.9), [ge("q_piloto10", -1, "sentado", "feliz", -.38, y=.12, esc=.72, acena=True, fora=True, mov=[mv(0, 5, "reto", x=1.0)])], [ob("q_cadeira82", -1, .3, -.4, esc=.72, fora=True, mov=[mv(0, 5, "reto", x=1.0)])], [et("INGLATERRA → FRANÇA", "Inglaterra", tam=84)], em="Em"),
  pl("fazenda", G(1.2), [ge("q_piloto10", 0, "comemora", "festa")], em="Pousou", sons=[so("bem", "torcida")]))
f("j04", "Qual era a diferença? Não era coragem, nem o número de balões. Ele tinha licença de piloto, autorização, rádio de avião e um localizador. E, para descer, cortava os balões aos poucos, com uma tesoura.", ["suspense", "serio", "normal", "serio"],
  pl("liso", G(1.2), [ge("q_padre", -.7, "parado", "serio"), ge("q_piloto10", .7, "parado", "serio")], (), [et("QUAL A DIFERENÇA?", 0)], fundo=AZUL),
  pl("b_hangar", W(5.0, 1.2, fixo=True), [ge("q_piloto10", -1.6, "le", "serio")], (), [et("LICENÇA", "licença", "verde"), et("RÁDIO", "rádio", "verde"), et("LOCALIZADOR", "localizador", "verde")], em="Ele"),
  pl("ceu", W(4.6, 1.3), (), [ob("b_tesoura", -1.0, .5, .2, esc=1.7, fora=True), ob("q_cacho", .9, .5, 0, n=9, raio=.5, fora=True)], [et("UM BALÃO POR VEZ", "cortava", tam=100)], em="para"), pausa=.7)

# ---------------- fechamento ----------------
f("k01", "Então, o que ainda está sem resposta?", "suspense",
  pl("c_arquivao", G(1.2), [ge("narrador", 0, "pensa", "confuso")], (), [et("SEM RESPOSTA", "sem", tam=110)], entra="cortina"), **S)
f("k02", "Primeira pergunta: para onde ele ia de verdade? Segunda: que recorde de dezenove horas era aquele? Terceira: em que ponto do mar ele caiu?", ["suspense", "suspense", "suspense"],
  pl("liso", W(4.2, 1.15), (), mapa(["PARANAGUÁ", "DOURADOS", "PONTA GROSSA"], [(["PARANAGUÁ", "PONTA GROSSA"], AZ), (["PARANAGUÁ", "DOURADOS"], VERM)]), [et("1. PARA ONDE?", .1)], fundo=VERDE),
  pl("sala_trofeus", G(1.2), [ge("narrador", -.7, "ombros", "confuso")], [ob("relogio", .8, .3, 0, hora=[7, 0])], [et("2. QUE RECORDE?", .1)], em="Segunda"),
  pl("mar_calmo_noite", W(6.4, 1.5), (), [ob("q_cacho", .4, .02, -1, agua=1, raio=.8, n=14, fora=True)], [et("3. ONDE CAIU?", .1)], em="Terceira"), **S)
f("k03", "O que dá para afirmar é simples. Existia um homem que se importava com quem dorme na estrada. O sonho dele era bom. O céu daquele domingo, não.", ["normal", "serio", "normal", "serio"],
  pl("q_porto", G(1.2), [ge("padre", -.45, "abraca", "feliz", .5, vira=.3), ge("caminhoneiro", .45, "abraca", "feliz", .5, vira=-.3)], [ob("q_carreta", .3, 0, -1.3, fora=True)]),
  pl("terreno", W(5.2, 1.25), (), [ob("q_abrigo", 0, 0, -.4)], [et("O SONHO", .1, "verde", 100)], em="sonho"),
  pv("ceu_chuva", W(8.6, 1.9), voo(.6, .5, .55, "serio", z=-1), em="céu"), pausa=.8, **N)
f("k04", "E você, o que acha? Foi coragem, foi imprudência ou foram as duas coisas? Escreve um, dois ou três nos comentários.", ["animado", "suspense", "animado"],
  pl("liso", G(1.2), [ge("narrador", 0, "aponta", "feliz", para=[0, 1.5, 2])], fundo=AMARELO),
  pl("liso", W(5.0, 1.2, fixo=True), [ge("narrador", -1.7, "calma", "serio")], (), [et("1. CORAGEM", "coragem", "verde", 96), et("2. IMPRUDÊNCIA", "imprudência", "vermelho", 96), et("3. AS DUAS COISAS", "duas", "amarelo", 96)], em="Foi", fundo=AZUL))
f("k05", "E, se você tem um caminhoneiro na família, manda este vídeo para ele. Este é o Brasil Sem Resposta. Até o próximo caso.", ["animado", "animado", "animado"],
  pl("estrada", G(1.2), [ge("caminhoneiro", -.6, "acena", "feliz", .7), ge("c_caminhoneira", .3, "acena", "feliz", .7)], [ob("q_carreta", .3, 0, -1.1, cor="#4fb3a5", fora=True)]),
  pl("q_ceu_tarde", G(1.2), [ge("narrador", 0, "acena", "feliz")], em="Brasil"), pausa=.8)
F.append(dict(id="tela-final", texto="", silencio=12.0, planos=[dict(lugar="praca", entra="cortina", camera=dict(plano="geral", livre=True, fixo=True, mira=[0, 1.75, 0], dist=7.2, giro=0, zoom=.03),
  gente=[ge("narrador", -2.6, "acena", "feliz", 1.0, vira=.35), ge("caminhoneiro", 2.6, "acena", "feliz", 1.0, vira=-.35)], objetos=[], textos=[et("VEJA O PRÓXIMO CASO", .4, tam=96)])]))

# ---------------- grava ----------------
V = json.loads(Path("episodios/vinheta/roteiro.json").read_text(encoding="utf-8"))["falas"][0]
F.insert(next(i for i, x in enumerate(F) if x["id"] == "g03") + 1, V)
pron = {"1937": "mil novecentos e trinta e sete", "1967": "mil novecentos e sessenta e sete", "1982": "mil novecentos e oitenta e dois", "1992": "mil novecentos e noventa e dois", "2003": "dois mil e três", "2004": "dois mil e quatro", "2006": "dois mil e seis", "2008": "dois mil e oito", "2010": "dois mil e dez", "2023": "dois mil e vinte e três",
  "GPS": "gê pê ésse", "DNA": "dê ene á", "Guinness": "Guínes", "Larry Walters": "Lérri Uólters", "San Antonio": "San Antônio"}
d = Path("episodios/padre-dos-baloes-longo")
(d / "roteiro.json").write_text(json.dumps(dict(titulo="O padre dos balões, a história completa", estilo=2, voz="faber", velocidade=.88, pronuncia=pron, falas=F), ensure_ascii=False, indent=1), encoding="utf-8")
shutil.copy("episodios/et-de-varginha-longo/index.html", d / "index.html")
ps = [p for x in F for p in x["planos"]]
liso = max(sum(1 for _ in g) for k, g in itertools.groupby(p["lugar"] == "liso" for p in ps) if k)
print(len(" ".join(x["texto"] for x in F).split()), "palavras", len(ps), "planos", "lisos seguidos:", liso, "liso:", sum(p["lugar"] == "liso" for p in ps))

# ---------------- título, descrição e capítulos (o tempo vem da voz aprovada, quando ela existe) ----------------
CAP = [("g01", "Abertura"), ("p1", "Parte 1: o padre dos caminhoneiros"), ("p2", "Parte 2: a cadeira voadora"), ("p3", "Parte 3: o voo que deu certo"), ("p4", "Parte 4: mil balões e um céu fechado"), ("p5", "Parte 5: oito horas no ar"), ("p6", "Parte 6: a busca"), ("p7", "Parte 7: o que ficou"), ("k01", "As três perguntas sem resposta")]
arq = next(d / n for n in ("tempos-aprovados.json", "tempos.json") if (d / n).exists())
ini = {x["id"]: int(x["ini"]) for x in json.loads(arq.read_text(encoding="utf-8"))}
caps = "\n".join(f"{ini[i] // 60}:{ini[i] % 60:02} {n}" for i, n in CAP)
FONTES = [("Gazeta do Povo, um ano depois", "https://www.gazetadopovo.com.br/vida-e-cidadania/morte-de-padre-em-voo-de-baloes-completa-um-ano-bjdbweysknwrolvn3k5b7zdqm/"),
  ("Gazeta do Povo, a despedida", "https://www.gazetadopovo.com.br/vida-e-cidadania/paranagua-se-despede-do-padre-adelir-de-carli-b3sxas2lrczyyxxqwjgd3e0y6/"),
  ("Gazeta do Povo, dez anos depois", "https://www.gazetadopovo.com.br/curitiba/padre-que-morreu-em-voo-com-baloes-e-homenageado-em-paranagua-4xedvpgbvw8nd3qlljnuxl94p/"),
  ("Folhapress, abril de 2008", "https://sampi.net.br/bauru/noticias/2508390/nacional/2008/04/equipes-localizam-baloes-usados-por-padre-proximos-a-florianopolis"),
  ("CNN Brasil", "https://www.cnnbrasil.com.br/nacional/padre-do-balao-caso-completa-15-anos-nesta-quinta-20-relembre/"),
  ("NSC Total", "https://www.nsctotal.com.br/cotidiano/morte-do-padre-do-balao-completa-15-anos-relembre-como-sc-foi-destaque-no-caso"),
  ("Tribuna do Interior", "https://www.tribunadointerior.com.br/campo-mourao/ha-15-anos-o-padre-voador-se-jogou-a-propria-sorte/"),
  ("O Povo", "https://www.opovo.com.br/noticias/brasil/2023/04/20/acidente-com-padre-dos-baloes-completa-15-anos-relembre-o-caso.html"),
  ("Guia Medianeira", "https://www.guiamedianeira.com.br/noticia/36140"),
  ("NBC News, abril de 2008 (inglês)", "https://www.nbcnews.com/id/wbna24259555"),
  ("CBS News, abril de 2008 (inglês)", "https://www.cbsnews.com/news/priest-on-party-balloon-flight-missing/"),
  ("Guinness, Larry Walters (inglês)", "https://guinnessworldrecords.com/news/2025/5/lawnchair-larry-the-man-who-ascended-16000-ft-in-a-chair-tied-to-helium-balloons"),
  ("Guinness, o recorde de 2010 (inglês)", "https://www.guinnessworldrecords.com/world-records/longest-duration-flight-by-helium-balloons"),
  ("Smithsonian, história dos voos (inglês)", "https://www.smithsonianmag.com/air-space-magazine/the-drifters-1671911/"),
  ("Bangor Daily News, o caso de 1937 (inglês)", "https://www.bangordailynews.com/2021/09/03/portland/a-maine-priest-once-shot-a-news-photographer-out-of-the-sky-with-a-rifle"),
  ("Christian Science Monitor, a travessia de 2010 (inglês)", "https://csmonitor.com/World/Europe/2010/0528/American-crosses-English-Channel-in-chair-tied-to-helium-balloons"),
  ("Agrolink, a fila de 30 km", "https://www.agrolink.com.br/noticias/fila-no-porto-de-paranagua-ja-atingia-ontem-30-km_15000.html")]
desc = f"""Padre do balão: em abril de 2008, Adelir de Carli subiu de Paranaguá, no Paraná, numa cadeira presa a mil balões de festa. Ele queria ajudar os caminhoneiros. Horas depois, ligou lá de cima pedindo ajuda para usar o GPS.

Neste vídeo você vê a história inteira, com respeito: quem ele era, de onde veio a ideia, o voo que deu certo, a busca no mar e as três perguntas que até hoje não têm resposta. Não tente repetir nada disso.

Foi coragem, foi imprudência ou foram as duas coisas? Escreve 1, 2 ou 3 nos comentários!

Inscreva-se no Brasil sem resposta para ver mais histórias reais que ninguém conseguiu explicar.

Capítulos:
{caps}

Fontes:
""" + "\n".join(f"{a}: {b}" for a, b in FONTES) + """

Animação com personagens inventados. Narração feita com voz de computador.

#padredobalao #paranagua #parana #caminhoneiros #historiareal"""
tags = ["padre do balão", "padre dos balões", "adelir de carli", "paranaguá", "ampére", "2008", "voo com balões", "caminhoneiros", "larry walters", "pastoral rodoviária", "história real", "casos sem solução", "mistério", "história do brasil", "documentário animado", "brasil sem resposta"]
(d / "publicar.json").write_text(json.dumps(dict(tipo="longo", titulo="Padre do balão: a ligação que ele fez lá de cima", chave="padre do balão", descricao=desc, tags=tags), ensure_ascii=False, indent=1), encoding="utf-8")
a = Path("docs/titulos.json"); t = json.loads(a.read_text(encoding="utf-8"))
a.write_text(json.dumps(t | {"padre-dos-baloes-longo": ["Padre do balão: 3 perguntas ainda sem resposta", "Padre do balão: a história inteira, do sonho ao mar"]}, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(desc), "letras na descrição"); print(caps)
