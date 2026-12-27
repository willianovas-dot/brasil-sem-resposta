"""Monta o roteiro do vídeo longo da Operação Prato. Rode: PYTHONPATH=estudio python3 episodios/operacao-prato-longo/escreve.py"""
import json, shutil
from pathlib import Path
from atalhos import *
NOITE = ("#2f3f78", "#3a4c8c")
F = []
def f(id, texto, tom, *planos, pausa=.3, **k): F.append(dict(id=id) | fa(texto, tom, *planos, pausa=pausa, **k))
def parte(id, n, texto, rot, lugar, c, gente=(), objs=(), **k):
    p = pl(lugar, c, gente, objs, [dict(tipo="numero", texto=str(n), em=0), et(rot, em=.3, tam=104)], entra="cortina", **k)
    f(id, texto, "animado", p, pausa=.45)
G = lambda y=1.2, **k: cam("geral", y, **k)
W = lambda d=5.4, y=1.3, x=0, **k: dict(plano="geral", livre=True, mira=[x, y, 0], dist=d, **k)
bino = lambda q: ob("binoculo", 0, .64, -.02, com=q)
lz = lambda x=0, y=2.6, z=-1, **k: ob("luz", x, y, z, fora=True, **k)
S = dict(musica="suspense")

# ---------------- gancho ----------------
f("g01", "Em 1977, a Força Aérea Brasileira montou uma missão secreta para caçar luzes no céu da Amazônia.", "suspense",
  pl("praia_noite", W(5.6, 1.5), [ge("militar", -.9, "corre", "grito", .3, vira=1.2, mov=[mv(0, 2.6, "reto", x=.9)]), ge("militar2", -2.0, "corre", "assustado", -.1, vira=1.2, mov=[mv(0, 2.6, "reto", x=-.2)])], [lz(1.7, 2.6, -1.2, raio=2.3, mov=[mv(0, 2.6, "reto", x=2.6)])], [et("1977", 0, tam=130)], sons=[so(0, "passos"), so(.2, "disco")]),
  pl("vila_noite", G(1.4), [ge("militar", -.6, "binoculo", "serio"), ge("militar2", .6, "aponta", "assustado", -.1, para=[1.2, 3, 0])], [bino("militar"), lz(1.4, 2.75, -2, mov=[mv(0, 3, x=-.6)])], [et("CAÇA ÀS LUZES", "caçar", "vermelho")], em="caçar"), **S)
f("g02", "Mandou binóculo, câmera e um capitão que não acreditava em nada daquilo.", "ironico",
  pl("praia_noite", G(1.2), [ge("p_capitao", -.45, "desconfia", "bravo")], [ob("camera_foto", .55)], [ba("DUVIDO!", "p_capitao", "acreditava")]))
f("g03", "Quatro meses depois, veio a ordem de parar tudo. E o capitão já não era mais o mesmo.", ["serio", "suspense"],
  pl("quartel", G(1.2), [ge("brigadeiro", 0, "nega", "serio")], (), [es("PAREM!", "ordem")], sons=[so("ordem", "batida")]),
  pl("rio_noite", cam("rosto", 1.62), [ge("p_capitao", 0, "parado", "assustado")], [lz(-.9, 2.0, -2)], em="E"), pausa=.45, **S)
f("a01", "O nome é Operação Prato. Hoje você vai ouvir a história inteira, do primeiro susto até um documento que saiu agora, em novembro de 2026.", ["animado", "normal"],
  pl("liso", G(1.1), [ge("narrador", -.75, "aponta", "feliz", para=[.7, 1.2, .2])], [ob("prato", .75, .75, 0, esc=.95)], [et("OPERAÇÃO PRATO", "Operação", tam=100)], fundo=VERDE),
  pl("arquivo_geral", G(1.2), [ge("narrador", -.55, "segura", "festa")], [ob("pasta", 0, -.25, .02, com="narrador", esc=.42)], [et("NOVIDADE DE 2026", "documento", "vermelho")], em="documento"))
f("a02", "Eu vou separar o que está no papel do que é só palavra de alguém. No final, você decide o que era aquela luz.", ["normal", "suspense"],
  pl("liso", G(1.2), [ge("narrador", 0, "ombros", "confuso")], [ob("pilha", -1.3, 0, -.2), ob("microfone", 1.25, .9, 0, esc=2.6)], [et("PAPEL", .5, "branco", 70, no="pilha"), et("PALAVRA", "palavra", "azul", 70, no="microfone")], fundo=AZUL),
  pl("ceu_noite", W(5.2, 1.3), (), [lz(0, 1.3, 0, esc=1.4)], [et("O QUE ERA?", "decide", tam=100)], em="No", sons=[so("aquela", "disco")]), pausa=.6)

# ---------------- parte 1 ----------------
parte("p1", 1, "Parte um: a ilha que não dormia.", "A ILHA SEM SONO", "vila_noite", G(1.2), [ge("moradora", -.6, "susto", "assustado"), ge("pescador", .6, "desespero", "assustado")])
f("b01", "Colares fica no nordeste do Pará, na baía do Marajó, a uns cem quilômetros de Belém. É lugar de pescador, de praia de água doce e de travessia de balsa.", "normal",
  pl("liso", W(4.9, 1.2), (), [ob("p_mapa", 0, .12, 0, ver=["COLARES", "BELÉM"])], fundo=AZUL),
  pl("p_praia", G(1.2), [ge("pescador", -.5, "acena", "feliz"), ge("moradora", .5, "acena", "feliz")], (), [et("COLARES", "pescador", tam=100)], em="É"),
  pl("mar", W(7.2, 1.0), (), [ob("balsa", -1.2, 0, 0, fora=True, mov=[mv(0, 2.6, "reto", x=.6)])], em="travessia"))
f("b02", "Em 1977, a pergunta de toda noite por lá não era o que tinha para o jantar. Era: será que ela vem hoje?", ["normal", "suspense"],
  pl("sala_casa", G(1.2), [ge("moradora", -.5, "pensa", "confuso", vira=.3), ge("pescador", .5, "ombros", "confuso", vira=-.3)], (), [ba("E A JANTA?", "pescador", "jantar")]),
  pl("vila_noite", G(1.35), [ge("moradora", -.45, "espreita", "assustado"), ge("pescador", .45, "aponta_cima", "assustado")], [lz(1.6, 2.7, -3, esc=.7)], em="será"), **S)
f("b03", "Ela era uma luz.", "suspense", pl("vila_noite", W(5.6, 1.7), (), [lz(0, 4.2, -.5, raio=2.6, mov=[mv(.1, 1, y=2.8)])], sons=[so(.1, "disco")]), pausa=.6, **S)
f("b04", "A conversa vinha de longe. Em abril daquele ano, já se falava em luzes estranhas no Maranhão. Depois, em Viseu, bem na divisa.", ["normal", "suspense", "normal"],
  pl("redacao", G(1.2), [ge("reporter", -.6, "le", "confuso")], [ob("jornal", .75, .2, 0)], [et("ABRIL DE 1977", "abril")]),
  pl("liso", W(4.9, 1.2), (), [ob("p_mapa", 0, .12, 0, rota=["MARANHÃO", "VISEU"], ver=["MARANHÃO", "VISEU", "COLARES"])], em="Maranhão", fundo=ROXO))
f("b05", "Mês a mês, o assunto foi andando pelo litoral, de vila em vila, até desembarcar na ilha. Fofoca não precisa de balsa.", ["normal", "ironico"],
  pl("liso", W(4.9, 1.2), (), [ob("p_mapa", 0, .12, 0, rota=["VISEU", "VIGIA", "COLARES"])], fundo=ROXO),
  pl("vila", G(1.2), [ge("senhora", -.75, "cochicha", "maroto", vira=.7), ge("idoso", 0, "cochicha", "assustado", vira=.7), ge("pescador", .75, "susto", "grito")], (), [ba("JÁ SOUBE?", "senhora", .1)], em="Fofoca"), pausa=.5)
f("b06", "Os moradores contavam quase a mesma coisa. A luz descia em silêncio. Vinha um raio, a pessoa sentia calor, e o corpo parava de obedecer.", ["normal", "suspense", "suspense"],
  pl("vila", G(1.2), [ge("moradora", -.55, "fala", "assustado", vira=.4), ge("militar", .55, "escreve", "serio", vira=-.4)]),
  pl("vila_noite", W(5.6, 1.7), [ge("pescador", 0, "parado", "confuso", .1)], [lz(0, 4.6, -.4, raio=2.7, mov=[mv(0, 1.3, y=2.95)])], em="descia", sons=[so(.1, "disco")]),
  pl("vila_noite", G(1.35, treme=1), [ge("pescador", 0, "susto", "grito", .1)], [lz(0, 2.95, -.4, raio=2.8, cor="#ff9a8a")], [et("NÃO CONSIGO ANDAR", "corpo", "branco", 74)], em="Vinha"), **S)
f("b07", "De manhã, apareciam as marcas. Manchas parecidas com queimadura e, segundo os relatos, dois furinhos, um do lado do outro.", ["serio", "serio"],
  pl("posto", G(1.2), [ge("moradora", -.5, "abraca", "triste", vira=.3), ge("medica", .5, "pensa", "serio", vira=-.3)], (), [et("AS MARCAS", "marcas", "branco")]),
  pl("liso", G(1.2), [ge("pescador", 0, "aponta", "assustado", para=[.2, 1.45, .4])], (), [et("DOIS FURINHOS", "furinhos", tam=100)], em="Manchas", fundo=CINZA), musica="nenhuma")
f("b08", "Pronto. Correu a fama de que a luz chupava sangue. E o povo batizou a bicha de chupa-chupa. Nome de pirulito, fama de vampiro.", ["ironico", "suspense", "animado", "ironico"],
  pl("vila_noite", G(1.35), [ge("senhora", -.4, "desespero", "grito")], [lz(.9, 2.4, -.4, cor="#ff8a7a", mov=[mv(0, 2, x=.1, y=2.75)])], [et("LUZ VAMPIRA", "sangue", "vermelho", 100)]),
  pl("praia_noite", G(1.2), [ge("pescador", -.5, "aponta_cima", "bravo"), ge("moradora", .5, "nega", "assustado")], (), [es("CHUPA-CHUPA!", "chupa-chupa", .15)], em="batizou", sons=[so("chupa-chupa", "boing")]),
  pl("liso", G(1.2), [ge("narrador", 0, "ombros", "maroto")], (), [et("NOME: PIRULITO", "pirulito", "verde"), et("FAMA: VAMPIRO", "vampiro", "vermelho")], em="Nome", fundo=CORAL), pausa=.6)
f("b09", "Agora tente dormir com isso. Teve família se juntando numa casa só. Teve gente virando a madrugada em volta da fogueira.", ["ironico", "normal", "normal"],
  pl("sala_noite", G(1.1), [ge("idoso", 0, "desespero", "assustado", .55)], [ob("cama", 0, 0, -.3)], [et("SONO: ZERO", "dormir", "azul")]),
  pl("sala_casa", G(1.2), [ge("senhora", -1.2, "espreita", "assustado"), ge("moradora", -.6, "abraca", "assustado", .2), ge("pescador", 0, "desespero", "assustado"), ge("idoso", .6, "abraca", "assustado", .2), ge("aluno", 1.15, "susto", "assustado")], (), [et("CABE MAIS UM?", "casa")], em="família"),
  pl("vila_noite", G(1.1), [ge("pescador", -.9, "calma", "serio", -.2, vira=.4), ge("moradora", .9, "calma", "serio", -.2, vira=-.4)], [ob("fogueira", 0, 0, .3)], em="gente"))
f("b10", "E tinha o kit de defesa: fogos de artifício, lata para bater, terço para rezar e, por garantia, espingarda.", "animado",
  pl("vila_noite", G(1.1), (), [ob("rojao", -1.7, .15, .2, esc=1.25), ob("panela", -.35, .5, .2, esc=1.5), ob("terco", .95, .35, .2, esc=1.5)], [et("KIT ANTI-LUZ", 0, tam=100), et("FOGOS", "fogos", "branco", 70, no="rojao")]),
  pl("vila_noite", G(1.5), [ge("pescador", -.5, "comemora", "bravo"), ge("idoso", .5, "comemora", "bravo", fase=1)], [ob("fogos", 0, 3.0, -1.4, fora=True)], [ba("XÔ!", "pescador", .2)], em="rezar", sons=[so("rezar", "batida"), so("espingarda", "batida")]))
f("b11", "O plano cobria tudo. Se fosse coisa do outro mundo, levava rojão. Se fosse assombração, levava reza. E, se fosse só o vizinho voltando da pesca, coitado do vizinho.", ["ironico", "animado", "animado", "ironico"],
  pl("noite_campo", G(1.2), [ge("carteiro_et", 0, "susto", "grito")], [ob("fogos", .9, 2.4, -1, fora=True, esc=.7)], [et("LEVA ROJÃO", "rojão")], sons=[so("rojão", "batida")]),
  pl("capela_noite", G(1.2), [ge("loira", 0, "desespero", "assustado")], [ob("terco", 1.0, 1.1, .2, esc=1.2)], [et("LEVA REZA", "reza", "branco")], em="assombração"),
  pl("praia_noite", G(1.3), [ge("pescador", 0, "comemora", "grito")], [ob("fogos", -1, 2.4, -.8, fora=True, esc=.8), ob("fogos", 1, 2.1, -.8, fora=True, esc=.8)], [ba("SOU EU, GENTE!", "pescador", "coitado")], em="vizinho", sons=[so("coitado", "batida"), so("pesca", "batida")]), pausa=.6)
f("b12", "Só que a graça acaba rápido. Muita gente parou de sair para pescar, e ali a pesca é o sustento. O medo tirava o sono, e depois tirava a comida.", ["serio", "serio", "serio"],
  pl("p_praia", G(1.0), [ge("pescador", -1.0, "parado", "triste", .4)], [ob("barco", .7, 0, -.2)], [et("BARCO PARADO", "parou", "branco")]),
  pl("sala_casa", G(1.2), [ge("moradora", -.45, "parado", "triste"), ge("aluna", .3, "parado", "triste", .15)], em="medo"), musica="nenhuma")
f("b13", "Alguns juntaram a família e foram embora da ilha.", "serio",
  pl("mar", W(6.6, 1.1), [ge("pescador", -1.0, "parado", "triste", 0, y=.42, fora=True, mov=[mv(0, 3, "reto", x=-.1)]), ge("moradora", -.35, "acena", "triste", 0, y=.42, fora=True, mov=[mv(0, 3, "reto", x=.55)])], [ob("barco", -.7, 0, .35, fora=True, mov=[mv(0, 3, "reto", x=.2)])]), pausa=.8, musica="nenhuma")

# ---------------- parte 2 ----------------
parte("p2", 2, "Parte dois: a médica e as marcas.", "AS MARCAS", "posto", G(1.2), [ge("medica", 0, "escreve", "serio")])
f("c01", "O posto de saúde de Colares tinha uma médica. E foi na mesa dela que o susto virou ficha.", ["normal", "suspense"],
  pl("posto", G(1.2), [ge("medica", -.8, "acena", "feliz")], (), ()),
  pl("posto", G(1.2), [ge("medica", -.9, "escreve", "serio", vira=.4), ge("senhora", 0, "fala", "assustado", vira=-.3), ge("idoso", .7, "abraca", "triste"), ge("pescador", 1.35, "ombros", "assustado")], (), [et("PRÓXIMO!", "ficha")], em="E"), **S)
f("c02", "O relatório da Aeronáutica diz que ela atendeu quatro pessoas. Uma mulher e três homens. Eles tinham queimadura leve, furinhos na pele e fraqueza.", ["normal", "normal", "serio"],
  pl("arquivo_geral", G(1.2), [ge("narrador", -.6, "le", "serio")], [ob("pasta", .6, .55, 0, texto="RELATÓRIO", esc=.75)], [et("4 PACIENTES", "quatro", tam=110)]),
  pl("posto", G(1.2), [ge("moradora", -1.05, "abraca", "triste"), ge("pescador", -.35, "pensa", "triste"), ge("idoso", .35, "abraca", "triste"), ge("caminhoneiro", 1.05, "ombros", "triste")], em="mulher"), **S)
f("c03", "Ela chegou a escrever um documento para a Secretaria de Saúde. E não mandou. O motivo está lá, no relatório: medo de virar piada.", ["normal", "surpresa", "ironico"],
  pl("posto", G(1.2), [ge("medica", 0, "escreve", "serio")]),
  pl("sala_cofre", G(1.2), [ge("medica", -.7, "nega", "triste")], [ob("arquivo", .6)], [et("NÃO MANDOU", "não", "vermelho")], em="não", sons=[so("não", "porta")]),
  pl("liso", G(1.2), [ge("chefe", -.6, "comemora", "festa"), ge("empresario", .6, "comemora", "festa", fase=1)], (), [et("MEDO DE VIRAR PIADA", "piada")], em="medo", fundo=ROXO))
f("c04", "Anos depois, em entrevista, ela falou em cerca de quarenta casos, e até em mortes. Só que um estudo de universidade não achou nenhuma morte registrada em Colares.", ["serio", "serio"],
  pl("redacao", G(1.2), [ge("medica", .45, "fala", "serio", vira=-.4), ge("editor", -.45, "entrevista", "serio", vira=.4)], [ob("microfone", com="editor")], [et("40 CASOS?", "quarenta", "branco", 100)]),
  pl("arquivo_geral", G(1.2), [ge("professora", 0, "le", "serio")], (), [et("NENHUM REGISTRO", "nenhuma", "azul")], em="estudo"), musica="nenhuma")
f("c05", "Quatro ou quarenta? Essa conta nunca fechou.", ["suspense", "ironico"],
  pl("escola", G(1.2), [ge("professora", -.6, "ombros", "confuso")], (), [et("4 OU 40?", 0, tam=120)]), pausa=.6)
f("c06", "Outro médico olhou para a mesma história e viu outra coisa. Um psiquiatra da própria Aeronáutica ouviu moradores de uma vila vizinha, e escreveu duas palavras: histeria coletiva.", ["normal", "serio"],
  pl("vila", G(1.2), [ge("psiquiatra", -.6, "desconfia", "serio", vira=.4), ge("senhora", .3, "fala", "assustado", vira=-.4), ge("pescador", 1.0, "aponta_cima", "assustado")]),
  pl("quartel", G(1.2), [ge("psiquiatra", 0, "escreve", "serio")], (), [et("HISTERIA COLETIVA", "histeria", "vermelho", 100)], em="escreveu", sons=[so("histeria", "batida")]))
f("c07", "Traduzindo: o medo é tão forte que passa de um para o outro, como bocejo, e o corpo responde de verdade. A pessoa não está mentindo. Ela sente mesmo.", ["animado", "serio", "serio"],
  pl("refeitorio", G(1.2), [ge("moradora", -1.1, "susto", "assustado"), ge("idoso", -.35, "parado", "normal", muda=[dict(em="passa", faz="susto", cara="assustado")]), ge("aluno", .35, "parado", "normal", muda=[dict(em="um", faz="susto", cara="assustado")]), ge("pescador", 1.05, "parado", "normal", muda=[dict(em="bocejo", faz="susto", cara="grito")])], (), [et("O MEDO PEGA", "bocejo")]),
  pl("posto", cam("perto", 1.6), [ge("moradora", 0, "abraca", "triste")], em="pessoa"))
f("c08", "E quem duvida lembra outro detalhe. O povo passava a noite soltando fogos, do lado de uma fogueira. Queimadura, ali, não precisava vir do céu.", ["normal", "normal", "ironico"],
  pl("vila_noite", G(1.2), [ge("pescador", -.7, "comemora", "bravo", -.1), ge("idoso", .7, "comemora", "bravo", -.1, fase=1)], [ob("fogueira", 0, 0, .3), ob("fogos", .8, 2.8, -1.4, fora=True)], sons=[so("fogos", "batida")]),
  pl("vila_noite", G(1.2), [ge("idoso", -.1, "desespero", "grito", mov=[mv(0, .5, "pula", x=-.4)])], [ob("rojao", .55, .4, .1, tomba=.5)], [ba("MEU DEDO!", "idoso", .1)], em="Queimadura", sons=[so("ali", "boing")]))
f("c09", "Mas isso também não resolve tudo. Por que tanta gente, em vilas diferentes, contava a mesma história? Guarde essa pergunta.", ["normal", "suspense", "suspense"],
  pl("liso", W(4.9, 1.2), (), [ob("p_mapa", 0, .12, 0)], [], fundo=NOITE),
  pl("ceu_noite", G(1.2), [ge("narrador", 0, "pensa", "confuso")], (), [et("POR QUÊ?", "Guarde", tam=110)], em="Guarde"), pausa=.8, **S)

# ---------------- parte 3 ----------------
parte("p3", 3, "Parte três: uma operação com nome de louça.", "NOME DE LOUÇA", "quartel", G(1.2), [ge("p_capitao", -.6, "continencia", "serio")], [ob("prato", .65, .85, 0, esc=.8)])
f("d01", "Um prefeito da região pediu socorro. Uns textos dizem que foi o de Colares. Outros, o de Vigia, a cidade ao lado. Medo não respeita divisa.", ["animado", "normal", "normal", "ironico"],
  pl("sala_trofeus", G(1.2), [ge("chefe", 0, "telefone", "grito")], [ob("fone", com="chefe")], [ba("SOCORRO!", "chefe", "socorro")]),
  pl("liso", G(1.2), [ge("chefe", -.7, "aponta", "bravo", vira=.3, para=[.7, 1.4, .3]), ge("ministro", .7, "aponta", "bravo", vira=-.3, para=[-.7, 1.4, .3])], (), [et("FOI ELE!", "Vigia", tam=100)], em="Uns", fundo=VERDE))
f("d02", "O pedido foi parar no comando da Aeronáutica, em Belém. E o escolhido para chefiar a missão foi o capitão Hollanda.", ["normal", "suspense"],
  pl("quartel", G(1.2), [ge("brigadeiro", 0, "le", "serio")], (), [et("BELÉM", "Belém", "branco")]),
  pl("quartel", G(1.2, sobe=.2), [ge("p_capitao", 0, "continencia", "serio")], (), [et("CAPITÃO HOLLANDA", "capitão", tam=100)], em="E", sons=[so("capitão", "batida")]))
f("d03", "Ele comandava o Para-Sar, a tropa de elite que faz busca e salvamento. Gente que pula de avião para resgatar os outros no meio da selva.", ["normal", "surpresa"],
  pl("ceu", W(6.4, 1.5, fixo=True), [ge("militar", 1.3, "sentado", "grito", -.6, fora=True, y=1.3, mov=[mv(0, 4.5, "reto", y=-.7)]), ge("p_capitao", -1.1, "sentado", "orgulhoso", 0, fora=True, y=.9, mov=[mv(0, 4.5, "reto", y=-.9)])], [ob("paraquedas", 1.3, 1.3, -.6, fora=True, mov=[mv(0, 4.5, "reto", y=-.7)]), ob("paraquedas", -1.1, .9, 0, fora=True, cor="#ffd23d", mov=[mv(0, 4.5, "reto", y=-.9)])], [et("TROPA DE ELITE", "elite")]),
  pl("mata", G(1.2), [ge("p_capitao", -.5, "anda", "serio", vira=.5), ge("cientista", .4, "ombros", "assustado")], em="meio"))
f("d04", "E qual era o plano dele? Provar que aquilo não era nada. Ele mesmo contou que, no começo, desconfiava até de coruja.", ["normal", "ironico", "ironico"],
  pl("quartel", G(1.2), [ge("p_capitao", 0, "desconfia", "bravo")], (), [et("NÃO É NADA", "nada", "vermelho")]),
  pl("mata_noite", G(1.2), [ge("p_capitao", -.65, "desconfia", "bravo", vira=.5)], [ob("coruja", .75, .75, 0, esc=1.25)], [et("SUSPEITA Nº 1", "coruja")], em="desconfiava", sons=[so("coruja", "boing")]))
f("d05", "Isso mesmo. Coruja. A pena dela refletindo a luz da lua. A coruja, até onde se sabe, tinha álibi.", ["ironico", "ironico", "normal", "ironico"],
  pl("noite_campo", W(4.6, 1.1), (), [ob("coruja", 0, .15, 0, esc=2.2)], [et("EU?!", "Coruja", tam=120)]),
  pl("sala_cofre", G(1.1), [ge("policial", -.7, "escreve", "serio", vira=.3)], [ob("mesa", .65), ob("coruja", .65, .8, 0, esc=.95)], [ba("ONDE A SENHORA|ESTAVA?", "policial", "sabe")], em="até"), pausa=.6)
f("d06", "Faltava batizar a missão. Disco voador era óbvio demais para um segredo. Então ele pensou num parente do disco, e ficou prato. Operação Prato.", ["normal", "ironico", "animado", "animado"],
  pl("quartel", G(1.2), [ge("p_capitao", -.5, "pensa", "confuso")], [ob("disco", .85, 1.9, -.3, esc=.7)], [et("ÓBVIO DEMAIS", "óbvio", "vermelho")]),
  pl("refeitorio", W(4.8, 1.5, fixo=True), [ge("p_capitao", 0, "ergue", "orgulhoso")], [ob("prato", 0, -.02, .1, com="p_capitao", esc=.6)], [et("OPERAÇÃO PRATO", "Operação", tam=100)], em="Então", sons=[so("prato", "toc"), so("Operação", "batida")]))
f("d07", "É o disfarce perfeito. Se alguém achasse o papel, ia pensar que era a compra de louça do refeitório.", "ironico",
  pl("refeitorio", G(1.2), [ge("secretaria", -.55, "le", "confuso", vira=.3), ge("militar2", .55, "calma", "maroto", vira=-.3)], (), [ba("SÃO QUANTOS|PRATOS?", "secretaria", "compra")]), pausa=.6)
f("d08", "Sobre o tamanho da equipe, uns falam em meia dúzia de militares, outros em vinte. Levaram máquina fotográfica, filmadora, gravador e teodolito.", "normal",
  pl("p_praia", G(1.2), [ge("militar2", -1.1, "marcha", "serio"), ge("p_capitao", -.35, "marcha", "serio", .2), ge("militar", .4, "marcha", "serio"), ge("piloto", 1.1, "marcha", "serio")], (), [et("A EQUIPE", "equipe")], sons=[so(.2, "passos")]),
  pl("p_praia", G(1.0), (), [ob("camera_foto", -1.4), ob("camera_tv", -.55), ob("gravador", .3, 0, .2), ob("teodolito", 1.2)], [et("TEODOLITO", "teodolito", "verde", 74, no="teodolito")], em="Levaram"))
f("d09", "Teodolito é aquele aparelho de topógrafo, de medir ângulo em terreno. Com ele, a equipe media o caminho das luzes. Agora, radar, que é bom, não tinha.", ["normal", "normal", "ironico"],
  pl("vila_noite", G(1.2), [ge("militar", -.65, "aponta", "serio", para=[.6, 1.5, .3])], [ob("teodolito", .35)], [et("MEDE ÂNGULO", "ângulo", "verde")]),
  pl("liso", G(1.1), [ge("p_capitao", -.9, "ombros", "triste")], [ob("radar", .8, .2, 0, esc=.95)], [es("NÃO TEM", "radar", .3)], em="Agora", fundo=CINZA, sons=[so("tinha", "boing")]))
f("d10", "De dia, eles conversavam com os moradores e anotavam nome, lugar e hora. De noite, faziam turno, olhando para cima.", "normal",
  pl("vila", G(1.2), [ge("militar", -.55, "escreve", "serio", vira=.4), ge("senhora", .45, "aponta_cima", "assustado", vira=-.3)], (), [et("DE DIA: CONVERSA", 0, "branco")]),
  pl("praia_noite", G(1.35), [ge("militar", -.8, "binoculo", "serio"), ge("militar2", 0, "pensa", "dormindo", .1), ge("p_capitao", .8, "binoculo", "serio")], [bino("militar"), bino("p_capitao")], [et("DE NOITE: PESCOÇO DURO", "noite", tam=80)], em="noite"))
f("d11", "E era tudo sigiloso. O país vivia uma ditadura militar, e o assunto não podia vazar. Só que era um monte de militar com tripé, numa ilha de pescador. Imagina se alguém ia reparar.", ["suspense", "serio", "ironico", "ironico"],
  pl("sala_cofre", G(1.2), [ge("brigadeiro", 0, "calma", "serio")], [ob("pasta", .9, .6, 0, esc=.75)], [et("SIGILO", "sigiloso", "vermelho", 110)]),
  pl("vila", G(1.2), [ge("p_capitao", .1, "espreita", "maroto", .3)], [ob("arbusto", -.9, 0, .1), ob("camera_foto", .95, 0, .2)], em="monte"),
  pl("vila", G(1.2), [ge("pescador", -1.0, "desconfia", "confuso", vira=.4), ge("moradora", -.4, "desconfia", "confuso", vira=.4), ge("p_capitao", .8, "acena", "feliz", vira=-.3)], (), [ba("BOM DIA, MOÇO|DO SEGREDO", "pescador", "alguém")], em="Imagina"), pausa=.8)

# ---------------- parte 4 ----------------
parte("p4", 4, "Parte quatro: o diário das luzes.", "O DIÁRIO", "arquivo_geral", G(1.2), [ge("narrador", -.6, "le", "festa")], [ob("pasta", .6, .55, 0, esc=.75)])
f("e01", "Boa parte das anotações dessa equipe existe até hoje. E a leitura é curiosa. Tem dia, hora, direção e, do lado, a explicação mais sem graça do mundo.", ["normal", "animado", "ironico"],
  pl("arquivo_geral", G(1.2), [ge("cientista", 0, "le", "assustado")], (), [et("EXISTE ATÉ HOJE", "existe")]),
  pl("vila_noite", G(1.2), [ge("militar", -.5, "escreve", "serio"), ge("militar2", .5, "aponta_cima", "serio")], [lz(1.7, 2.6, -3, esc=.5)], em="Tem"))
f("e02", "Satélite. Satélite. Mais um satélite. E, numa linha, satélite com ponto de interrogação. Nem o satélite tinha certeza.", ["normal", "normal", "ironico", "ironico", "ironico"],
  pl("liso", W(4.4, .98), (), [ob("diario", 0, .05, 0, linhas=["SATÉLITE", "SATÉLITE", "SATÉLITE", "SATÉLITE (?)"], passo=1.25)], fundo=AZUL, sons=[so(.2, "toc"), so(1.45, "toc"), so(2.7, "toc")]),
  pl("ceu_noite", W(4.8, 1.3), (), [ob("satelite", -1.7, 1.2, 0, fora=True, mov=[mv(0, 1.4, x=0)])], [et("SERÁ QUE SOU EU?", "certeza")], em="Nem", sons=[so("certeza", "boing")]))
f("e03", "Mas, no meio disso, aparecem as linhas estranhas, sem explicação do lado. Só a palavra luz.", ["normal", "suspense"],
  pl("liso", W(4.4, .98), (), [ob("diario", 0, .05, 0, linhas=["SATÉLITE", "LUZ", "SATÉLITE", "LUZ", "LUZ"], passo=.8)], fundo=ROXO),
  pl("praia_noite", W(5.4, 1.6), (), [lz(.4, 2.2, -2, mov=[mv(0, 2, x=1.2)])], em="palavra", sons=[so("palavra", "disco")]), **S)
f("e04", "Madrugada de vinte e seis de outubro, três e vinte e cinco. O padre da ilha acorda com os cachorros latindo e vai olhar.", ["suspense", "suspense"],
  pl("liso", W(4.8, 1.0), (), [ob("relogio", 0, .1, 0, hora=[3, 25], esc=1.15)], [], fundo=NOITE, sons=[so(.3, "toc"), so(1.3, "toc"), so(2.3, "toc")]),
  pl("capela_noite", G(1.2), [ge("padre", .55, "espreita", "assustado")], [ob("cachorro", -.55, 0, .3, vira=3.14, esc=1.1)], [et("AU! AU! AU!", "cachorros", "branco")], em="O"), **S)
f("e05", "O relatório conta o que ele disse ter visto: um objeto baixo, sem barulho nenhum, com luz vermelha em cima e uma luz forte embaixo.", "suspense",
  pl("capela_noite", W(5.8, 1.7, fixo=True, zoom=.16), [ge("padre", -1.0, "aponta_cima", "assustado", .3)], [ob("disco", .9, 2.75, -.4, esc=1.0, feixe=1), ob("luz", .9, 3.25, -.5, esc=.35, cor="#ff5a4a", fora=True)], sons=[so("objeto", "disco")]), **S)
f("e06", "Repare no nível da testemunha. Não foi o primo do cunhado de alguém. Era o padre.", ["animado", "ironico", "ironico"],
  pl("liso", G(1.2), [ge("torcedor", 0, "fala", "maroto")], (), [et("PRIMO DO CUNHADO", "primo", "branco")], fundo=CORAL),
  pl("capela_noite", G(1.2, sobe=.2), [ge("padre", 0, "acena", "orgulhoso")], (), [et("O PADRE", "padre", tam=120)], em="Era", sons=[so("padre", "batida")]), pausa=.6)
f("e07", "Primeiro de novembro, sete da noite. Outra luz sobre Colares. Dessa vez, quem viu foram os próprios militares.", ["normal", "suspense", "suspense"],
  pl("vila_noite", W(5.8, 1.7), [ge("militar", -.6, "aponta_cima", "assustado", .2), ge("militar2", .4, "susto", "assustado", .1)], [lz(-1.8, 2.75, -1.6, mov=[mv("Outra", 3, x=1.8)])], [et("1º DE NOVEMBRO, 19h", 0, "branco", 74)], sons=[so("Outra", "disco")]), **S)
f("e08", "Pouco depois, um helicóptero decola. E um morador jura que a luz foi atrás dele. O cara veio investigar a luz, e a luz foi investigar o cara.", ["normal", "suspense", "ironico"],
  pl("noite_campo", W(7.4, 2.0), (), [ob("helicoptero", -1.2, .3, 0, fora=True, mov=[mv(.3, 4, "suave", x=1.2, y=1.9)]), lz(-4.2, 2.6, -.6, esc=.9, mov=[mv("luz", 2, "suave", x=-1.8)])]),
  pl("ceu_noite", W(6.8, 1.2), (), [ob("helicoptero", .9, .3, 0, fora=True, treme=.5), lz(-2.6, 1.4, 0, mov=[mv(0, 1.6, x=-1.8)])], [et("QUEM INVESTIGA QUEM?", "cara", tam=80)], em="O"), pausa=.5)
f("e09", "E a sorte de fotógrafo? Oito de novembro, cinco e vinte e um da manhã. Câmera pronta. A luz aparece. O militar levanta a câmera. E a luz some.", ["ironico", "normal", "normal", "surpresa", "suspense", "ironico"],
  pl("praia_noite", G(1.2), [ge("militar2", -.4, "parado", "orgulhoso")], [ob("camera_foto", .45, 0, .1)], [et("5h21 DA MANHÃ", "cinco", "branco")]),
  pl("praia_noite", W(5.4, 1.5), [ge("militar2", -.5, "susto", "festa", muda=[dict(em="levanta", faz="binoculo", cara="serio"), dict(em="some", faz="ombros", cara="triste")])], [ob("camera_foto", .35, 0, .1), lz(1.5, 2.3, -.8, mov=[mv("some", .15, esc=.001)])], [et("CADÊ?", "some", "vermelho", 110)], em="aparece", sons=[so("aparece", "disco"), so("some", "boing")]))
f("e10", "Quem já tentou filmar gato fazendo gracinha conhece essa dor.", "ironico",
  pl("sala_casa", G(1.1), [ge("narrador", -.5, "desespero", "bravo")], [ob("camera_tv", .6)], [et("GRAVOU? NÃO.", "dor", "vermelho")]), pausa=.6)
f("e11", "E aí vem a melhor página de todas. Uma das fotos mais fortes da missão mostrava um belo clarão no céu. O chefe da equipe comparou com outra foto dele, e levou um susto.", ["animado", "normal", "suspense"],
  pl("arquivo_geral", G(1.2), [ge("narrador", -.7, "aponta", "festa", para=[.7, 1.2, .2])], [ob("foto_luz", .75, .35, 0, texto="OVNI?")]),
  pl("sala_cofre", G(1.2), [ge("militar", 0, "pensa", "confuso", -.3, muda=[dict(em="susto", faz="susto", cara="assustado")])], [ob("foto_luz", -1.25, .5, 0, texto="FOTO 1"), ob("foto_luz", 1.25, .5, 0, texto="FOTO 2")], [et("IGUALZINHAS!", "susto", tam=100)], em="comparou", sons=[so("susto", "batida")]))
f("e12", "Era igualzinha à foto que ele tinha tirado da estrela d’alva. Que nem estrela é. É o planeta Vênus.", ["surpresa", "ironico", "ironico"],
  pl("ceu_noite", W(5, 1.3), (), [lz(0, 1.3, 0, esc=1.1)], [et("ESTRELA D’ALVA", "estrela", "branco")]),
  pl("ceu_noite", W(4.8, 1.3), (), [ob("venus", 0, 1.15, 0, esc=.3, mov=[mv(0, .5, "pula", esc=1.15)])], [et("OI, SOU VÊNUS", "Vênus", tam=100)], em="É", sons=[so("Vênus", "boing")]), pausa=.5, musica="nenhuma")
f("e13", "O próprio relatório diz que, depois disso, ele passou a duvidar das fotos. Ou seja: foram caçar uma nave, e podem ter fotografado um planeta. Tecnicamente, é do espaço.", ["serio", "ironico", "ironico"],
  pl("quartel", G(1.2), [ge("militar", 0, "desespero", "triste")], [ob("mural_fotos", 1.5, 0, -1.0, fora=True)], [et("E AGORA?", "duvidar")]),
  pl("liso", G(1.2), [ge("militar", -.7, "ombros", "maroto")], [ob("venus", .75, 1.1, 0, esc=.8)], [et("É DO ESPAÇO, UÉ", "Tecnicamente", "verde")], em="planeta", fundo=NOITE), pausa=.6)
f("e14", "Quem também corria atrás da luz era a imprensa. Um repórter de Belém ouviu umas oitenta pessoas. E, ele mesmo, nunca viu nada. Conta que a luz não aparecia onde ele estava.", ["normal", "normal", "ironico", "ironico"],
  pl("vila", G(1.2), [ge("reporter", -.6, "entrevista", "serio", vira=.4), ge("moradora", .3, "fala", "assustado", vira=-.4), ge("idoso", .95, "aponta_cima", "assustado")], [ob("microfone", com="reporter")], [et("80 ENTREVISTAS", "oitenta")]),
  pl("praia_noite", W(5.6, 1.5), [ge("reporter", -.3, "binoculo", "serio", muda=[dict(em="onde", faz="ombros", cara="triste")])], [bino("reporter") | dict(mov=[mv("onde", .05, esc=.001)]), lz(2.0, 2.4, -1.5, esc=.7, mov=[mv("onde", .2, esc=.001)])], em="nunca", sons=[so("onde", "boing")]), pausa=.5)
f("e15", "Ele conta também que era seguido, e que militares pressionavam para o jornal falar menos. Naquela época, isso não era brincadeira.", ["serio", "serio"],
  pl("rua_noite", G(1.2), [ge("reporter", -.3, "anda", "assustado", .4, vira=1.0), ge("italiano", -1.5, "espreita", "serio", -.5, vira=.9)]),
  pl("redacao", G(1.2), [ge("reporter", -.55, "parado", "serio", vira=.3), ge("brigadeiro", .55, "nega", "bravo", vira=-.3)], (), [et("MENOS BARULHO", "menos", "vermelho")], em="militares"), pausa=.8, **S)

# ---------------- parte 5 ----------------
parte("p5", 5, "Parte cinco: a noite do rio.", "A NOITE DO RIO", "rio_noite", W(6.4, 1.2), [ge("p_capitao", 0, "binoculo", "serio", 0, y=.42)], [ob("barco", 0, 0, .35), bino("p_capitao")])
f("h01", "A equipe já tinha visto luz para todo lado. E o capitão, nada de se convencer. Os colegas até provocavam: e agora, capitão, ainda não acredita?", ["normal", "ironico", "animado"],
  pl("praia_noite", G(1.35), [ge("militar", -.9, "aponta", "festa", vira=.3, para=[-.2, 3, 0]), ge("militar2", .9, "aponta_cima", "festa"), ge("p_capitao", 0, "desconfia", "bravo", .2)], [lz(-1.9, 2.7, -2.5, esc=.6), lz(1.6, 2.9, -2.5, esc=.5)]),
  pl("praia_noite", G(1.2), [ge("militar2", -.6, "cochicha", "maroto", vira=.6), ge("p_capitao", .5, "nega", "bravo")], (), [ba("E AGORA?", "militar2", "agora")], em="provocavam"))
f("h02", "Um deles brincava que o chefe só ia acreditar quando a coisa parasse em cima da cabeça dele.", "ironico",
  pl("noite_campo", W(5.4, 1.6, fixo=True, zoom=.14), [ge("p_capitao", 0, "desconfia", "bravo", muda=[dict(em="cabeça", cara="confuso")])], [ob("disco", 2.6, 2.75, 0, fora=True, mov=[mv("coisa", 1.0, x=0)])], [ba("CADÊ? NÃO VI", "p_capitao", "cima")], sons=[so("coisa", "disco")]), pausa=.6)
f("h03", "Daqui para a frente, preste atenção. O que vem agora é a palavra do capitão, contada vinte anos depois.", ["serio", "suspense"],
  pl("liso", G(1.2), [ge("narrador", 0, "calma", "serio")], (), [et("PALAVRA DELE", "palavra", "azul", 100)], fundo=NOITE), musica="nenhuma")
f("h04", "Ele disse que estava com um sargento no rio Guajará-Mirim, perto de Belém. E que, de repente, apareceu uma coisa enorme.", ["normal", "suspense"],
  pl("rio_noite", W(6.4, 1.1), [ge("p_capitao", -.55, "parado", "serio", 0, y=.42), ge("militar2", .45, "binoculo", "serio", 0, y=.42)], [ob("barco", 0, 0, .35), ] , [et("RIO GUAJARÁ-MIRIM", "rio", "branco", 74)]),
  pl("rio_noite", W(8.6, 2.0), [ge("p_capitao", -1.9, "susto", "assustado", 1.4, y=.42, vira=.8), ge("militar2", -1.0, "susto", "assustado", 1.4, y=.42, vira=.8)], [ob("barco", -1.45, 0, 1.75), ob("objeto_rio", 7, 3.0, -3, fora=True, mov=[mv(0, 1.8, x=1.6)])], em="apareceu", sons=[so("apareceu", "disco"), so("enorme", "batida")]), **S)
f("h05", "Uns cem metros de comprimento. Pontuda dos dois lados, como uma bola de futebol americano. E parada a setenta metros do barco.", ["suspense", "suspense", "suspense"],
  pl("rio_noite", W(8.0, 2.0), (), [ob("objeto_rio", 0, 2.1, -1, esc=1.05)], [et("100 METROS", "cem", "vermelho", 110)]),
  pl("rio_noite", W(8.6, 1.9, x=-.2), [ge("p_capitao", -2.3, "aponta", "assustado", 1.4, y=.42, vira=.8, para=[1, 3, -1]), ge("militar2", -1.3, "desespero", "assustado", 1.4, y=.42, vira=.8)], [ob("barco", -1.8, 0, 1.75), ob("objeto_rio", 1.7, 2.9, -2)], [et("70 METROS DE DISTÂNCIA", "setenta", "branco", 74)], em="parada"), **S)
f("h06", "Pense num quarteirão flutuando. Agora pense em você, numa canoa, embaixo dele.", ["suspense", "ironico"],
  pl("rio_noite", W(8.2, 2.2), [ge("narrador", 0, "ombros", "assustado", 1.0, y=.42)], [ob("barco", 0, 0, 1.35), ob("objeto_rio", 0, 3.6, -1.5, esc=1.2)], [ba("BOA NOITE...", "narrador", "canoa")]), pausa=.5, **S)
f("h07", "Segundo ele, a equipe fotografou e filmou tudo. Finalmente, a câmera funcionou.", ["normal", "ironico"],
  pl("rio_noite", W(6.2, 1.4), [ge("militar2", -.75, "segura", "assustado", 0, y=.42, vira=.4), ge("p_capitao", .75, "aponta_cima", "assustado", 0, y=.42)], [ob("barco", 0, 0, .35), ob("camera_foto", -.1, .5, .05, esc=.9)], [et("CLIQUE!", "fotografou", tam=110)], sons=[so("fotografou", "toc"), so("filmou", "toc")]), pausa=.5)
f("h08", "Em cinco de dezembro, o capitão foi contar a novidade ao brigadeiro que comandava a região. Era o maior relato da missão inteira. E sabe o que ele ouviu?", ["normal", "suspense", "suspense"],
  pl("quartel", G(1.2), [ge("p_capitao", -.6, "fala", "assustado", vira=.5), ge("brigadeiro", .6, "desconfia", "serio", vira=-.3)], (), [et("5 DE DEZEMBRO", "cinco", "branco")]),
  pl("quartel", cam("rosto", 1.62), [ge("brigadeiro", 0, "parado", "serio")], em="ouviu"), **S)
f("h09", "Uma ordem: parar tudo. Fim da operação.", ["serio", "serio"],
  pl("quartel", G(1.2), [ge("brigadeiro", 0, "nega", "serio")], [ob("carimbo", 1.1, 1.0, .1, esc=1.3)], [es("FIM", "Fim", .13)], sons=[so("Fim", "porta")]), pausa=.7, musica="nenhuma")
f("h10", "É como ligar para o chefe e gritar: achei o tesouro! E ele responder: ótimo, então volta, que o almoço é meio-dia.", ["animado", "ironico"],
  pl("mata", G(1.2), [ge("explorador_jovem", -.5, "telefone", "festa")], [ob("fone", com="explorador_jovem"), ob("cofre", .9, 0, -.2, aberto=1, esc=.7)], [ba("ACHEI!", "explorador_jovem", "achei")]),
  pl("refeitorio", G(1.2), [ge("chefe", 0, "telefone", "serio")], [ob("fone", com="chefe"), ob("prato", 1.2, .9, 0, esc=.6)], [ba("TRAZ O PÃO", "chefe", "almoço")], em="ele"), pausa=.6)
f("h11", "Por que parar justo ali? Quem acredita vê segredo. Quem duvida vê um chefe cansado de pagar gente para olhar satélite. O motivo nunca ficou claro.", ["suspense", "suspense", "ironico", "serio"],
  pl("arquivo_geral", G(1.2), [ge("italiano", -.55, "cochicha", "serio", vira=.4), ge("editor", .45, "susto", "assustado")], [], [et("SEGREDO!", "segredo", "vermelho")]),
  pl("quartel", G(1.2), [ge("brigadeiro", -.5, "desespero", "bravo")], [ob("pilha", .7)], [et("QUANTA CONTA!", "pagar", "verde")], em="duvida"),
  pl("ceu_noite", G(1.2), [ge("narrador", 0, "ombros", "confuso")], em="motivo"))
f("h12", "Para o público, a explicação saiu no jornal: ilusão de ótica, satélite, meteoro e medo. E nenhum sinal de extraterrestre.", ["normal", "serio"],
  pl("redacao", G(1.2), [ge("reporter", -.65, "le", "confuso")], [ob("jornal", .7, .2, 0, texto="FOI SÓ|SATÉLITE")], [et("VERSÃO OFICIAL", "explicação", "branco")]),
  pl("ceu_noite", W(5.2, 1.3), (), [ob("satelite", -2.8, 1.9, 0, esc=.8, fora=True, mov=[mv(0, .7, x=-1.1)]), ob("meteoro", 3.6, 2.4, 0, esc=.9, fora=True, mov=[mv("meteoro", .7, x=.8, y=1.0)])], em="satélite"),
  pl("quartel", G(1.2), [ge("militar2", -.4, "nega", "serio"), ge("carteiro_et", .7, "acena", "maroto", -.6)], (), [et("NADA DE ET", "nenhum", "vermelho", 100)], em="nenhum", sons=[so("nenhum", "batida")]), pausa=.8)

# ---------------- parte 6 ----------------
parte("p6", 6, "Parte seis: vinte anos de gaveta.", "A GAVETA", "sala_cofre", G(1.2), [ge("militar2", -.7, "tranca", "serio")], [ob("arquivo", .6)])
f("i01", "O relatório foi guardado com carimbo de confidencial. E o capitão ficou calado por vinte anos.", ["serio", "suspense"],
  pl("sala_cofre", G(1.0), (), [ob("pasta", 0, .15, 0, esc=1.35), ob("carimbo", 1.3, .9, .2, esc=1.1, mov=[mv("carimbo", .25, x=.45, y=.95)])], sons=[so("confidencial", "batida")]),
  pl("casarao_noite", G(1.2), [ge("p_capitao", -.5, "parado", "serio"), ge("capitao_velho", .5, "parado", "serio")], (), [et("1977", 0, "branco", 66), et("1997", "vinte", "amarelo", 66)], em="capitão"), **S)
f("i02", "Até que, em agosto de 1997, já aposentado, ele pegou o telefone e ligou para uma revista de discos voadores. Queria falar.", ["normal", "suspense"],
  pl("sala_casa", G(1.2), [ge("capitao_velho", 0, "telefone", "serio")], [ob("fone", com="capitao_velho")], [et("AGOSTO DE 1997", "agosto", "branco")]),
  pl("redacao", G(1.2), [ge("editor", 0, "telefone", "assustado", muda=[dict(em="Queria", cara="grito")])], [ob("fone", com="editor")], [ba("QUEM?!", "editor", "Queria")], em="revista"))
f("i03", "Falou de mais de quinhentas fotos, de dezesseis horas de filme e de umas duas mil páginas. E contou que tinha entrado para desmentir, e saído acreditando.", ["surpresa", "suspense"],
  pl("sala_casa", G(1.5, fixo=True, zoom=.05), [ge("capitao_velho", -.65, "fala", "serio", vira=.3), ge("editor", .65, "escreve", "assustado", vira=-.3)], [ob("gravador", 0, 0, .7, fora=True)], [et("500 FOTOS", "quinhentas", tam=62), et("16 HORAS DE FILME", "dezesseis", "branco", 62), et("2 MIL PÁGINAS", "duas", "azul", 62)]),
  pl("rio_noite", W(5.8, 1.5), [ge("p_capitao", 0, "parado", "assustado", 0, y=.42, muda=[dict(em="acreditando", faz="aponta_cima")])], [ob("barco", 0, 0, .35), lz(1.2, 2.7, -1.5)], em="contou"), **S)
f("i04", "Cerca de dois meses depois dessa entrevista, ele morreu. Muita gente quis encaixar isso na história das luzes.", ["serio", "serio"],
  pl("praia_noite", W(5.4, 1.5), (), [], []),
  pl("redacao", G(1.2), [ge("editor", 0, "parado", "triste")], em="Muita"), musica="nenhuma")
f("i05", "O próprio editor que o entrevistou disse que não acreditava em conspiração nenhuma. Então, aqui, a gente respeita a família, e segue.", ["serio", "serio"],
  pl("sala_casa", G(1.2), [ge("editor", 0, "nega", "triste")]),
  pl("p_praia", G(1.2), [ge("narrador", 0, "parado", "serio")], em="aqui"), pausa=.9, musica="nenhuma")
f("i06", "A partir de 2008, os papéis começaram a chegar ao Arquivo Nacional, para qualquer pessoa ler. São cerca de trezentas páginas e cento e cinquenta fotos.", ["animado", "normal"],
  pl("arquivo_geral", G(1.2), [ge("secretaria", -.9, "segura", "feliz", vira=.3), ge("cientista", .5, "comemora", "festa")], [ob("pilha", 0, .1, .02, com="secretaria", esc=.35)], [et("ARQUIVO NACIONAL", "Arquivo")]),
  pl("arquivo_geral", G(1.2), [ge("cientista", -.9, "le", "serio")], [ob("mural_fotos", .7, .1, -.4)], [et("300 PÁGINAS", "trezentas", "branco", 80), et("150 FOTOS", "cinquenta", "azul", 80)], em="São"))
f("i07", "Faça a conta. Ele falou em duas mil páginas. Em quinhentas fotos. E em horas de filme. Cadê o resto?", ["ironico", "normal", "normal", "normal", "surpresa"],
  pl("escola", G(1.2), [ge("professora", -.7, "fala", "confuso")], (), [et("2.000 VIROU 300", "páginas", "branco", 62), et("500 VIROU 150", "fotos", "azul", 62)]),
  pl("arquivo_geral", G(1.2), [ge("cientista", -.7, "desespero", "grito")], [ob("arquivo", .7, vazio=True)], [es("CADÊ?", "Cadê", .2)], em="Cadê", sons=[so("Cadê", "batida")]))
f("i08", "A Aeronáutica respondeu que tudo o que existia já foi entregue. Os pesquisadores do caso dizem que aquilo é só a ponta do iceberg.", ["serio", "suspense"],
  pl("quartel", G(1.2), [ge("militar", 0, "ombros", "serio")], (), [et("É SÓ ISSO", "entregue", "branco")]),
  pl("redacao", G(1.2), [ge("editor", -.5, "aponta_cima", "bravo"), ge("italiano", .5, "desconfia", "serio")], (), [et("TEM MAIS!", "ponta")], em="pesquisadores"))
f("i09", "Ou o capitão aumentou, ou alguém perdeu, ou alguém guardou. As três opções são bem brasileiras.", ["suspense", "ironico"],
  pl("liso", G(1.2), [ge("capitao_velho", -1.2, "calma", "maroto"), ge("secretaria", 0, "desespero", "assustado"), ge("militar2", 1.2, "abraca", "maroto")], [ob("pasta", 0, .15, .02, com="militar2", esc=.35)], [et("AUMENTOU? PERDEU? GUARDOU?", "aumentou", tam=74)], fundo=VERDE), pausa=.6)
f("i10", "E aqui entra a novidade. Em novembro de 2026, o governo dos Estados Unidos publicou um relatório de quinhentas e trinta e oito páginas, escrito lá em 2009.", ["animado", "surpresa"],
  pl("redacao", G(1.2), [ge("reporter", 0, "entrevista", "grito")], [ob("microfone", com="reporter")], [et("NOVEMBRO DE 2026", "novembro", "vermelho", 100)], sons=[so("novidade", "batida")]),
  pl("arquivo_geral", G(1.2), [ge("ingles", -.6, "aponta", "serio", para=[.6, 1.2, .2])], [ob("pilha", .7, 0, 0, esc=1.25)], [et("538 PÁGINAS", "quinhentas", tam=100)], em="relatório"))
f("i11", "Uma empresa contratada pela inteligência militar americana tinha mandado gente ao Brasil, para estudar o caso. O banco de dados deles tinha cento e setenta e nove registros.", ["suspense", "normal"],
  pl("p_praia", G(1.2), [ge("ingles", -.9, "binoculo", "serio"), ge("turista", 0, "le", "serio"), ge("pescador", 1.0, "desconfia", "confuso", vira=-.4)], [bino("ingles")], [ba("LÁ VEM OUTRO", "pescador", "estudar")]),
  pl("torre", G(1.2), [ge("controlador", -.8, "escreve", "serio")], [ob("radar", .7, .3, 0, esc=.9)], [et("179 REGISTROS", "setenta", "azul", 100)], em="banco"), **S)
f("i12", "E o resultado de tudo isso? Muita cópia de documento antigo. E nenhum pedaço de nave.", ["suspense", "ironico", "ironico"],
  pl("arquivo_geral", G(1.2), [ge("ingles", -.75, "ombros", "triste")], [ob("pilha", .3), ob("pilha", 1.1, 0, -.2)], [et("CÓPIA DA CÓPIA", "cópia", "branco")]),
  pl("laboratorio", G(1.2), [ge("cientista", -.4, "ombros", "triste")], [ob("prato", .75, .85, 0, esc=.7)], [et("NAVE: ZERO", "nenhum", "vermelho", 100)], em="nenhum", sons=[so("nave", "boing")]))
f("i13", "Dois governos olharam para aquela luz. E ela continua sem nome, sem endereço e sem documento.", ["serio", "ironico"],
  pl("ceu_noite", W(5.2, 1.3), (), [lz(0, 1.4, 0, esc=1.2)], [et("NOME: ?", "nome", "branco", 80), et("CPF: ?", "documento", "azul", 80)]), pausa=.8)

# ---------------- parte 7 ----------------
parte("p7", 7, "Parte sete: a ilha fez as pazes.", "A ILHA DO ET", "p_praia", G(1.2), [ge("turista", -.8, "comemora", "festa")], [ob("estatua_et", .7)])
f("j01", "E Colares? A ilha que tinha pavor da luz descobriu uma coisa: turista adora um mistério.", ["animado", "ironico"],
  pl("vila", G(1.2), [ge("moradora", -.5, "acena", "feliz"), ge("pescador", .5, "acena", "feliz")]),
  pl("p_praia", G(1.2), [ge("turista", -.9, "acena", "festa"), ge("moca1", -.1, "comemora", "festa")], [ob("camera_foto", .8, 0, .2)], [et("TURISTA À VISTA", "turista")], em="turista"))
f("j02", "Hoje tem estátua de ET espalhada pela cidade. E, no Carnaval, sai até o Bloco do ET, com o povo fantasiado de verde.", ["animado", "animado"],
  pl("praca", G(1.2), [ge("turista", -.9, "aponta", "festa", para=[.5, 1.4, .2])], [ob("estatua_et", .5), ob("estatua_et", 1.9, 0, -1.2, fora=True, esc=.8)]),
  pl("rua", G(1.2), [ge("carteiro_et", -1.2, "danca", "festa"), ge("et", -.4, "danca", "festa", .2, fase=1), ge("carteiro_et", .4, "danca", "festa", 0, id="et3", fase=2), ge("moradora", 1.2, "danca", "festa", .1, fase=3)], (), [et("BLOCO DO ET", "Bloco", "verde", 110)], em="Carnaval", sons=[so("Bloco", "torcida")]))
f("j03", "Só que, em 2018, veio a reviravolta. A prefeitura contou que vândalos quebraram três das quatro estátuas.", ["suspense", "surpresa"],
  pl("praca", G(1.2), [ge("chefe", -.8, "desespero", "grito")], [ob("estatua_et", .6, quebrada=True)], [es("QUEBRARAM!", "quebraram", .16)], sons=[so("quebraram", "batida")]))
f("j04", "Olha a volta que o mundo deu. Em 1977, o povo tinha medo do ET. Quarenta anos depois, quem precisava de vigia era o ET.", ["ironico", "normal", "ironico"],
  pl("vila_noite", G(1.35), [ge("pescador", 0, "corre", "grito", vira=-.8), ], [lz(1.4, 2.6, -.8)], [et("1977", "1977", "branco", 100)], sons=[so("medo", "passos")]),
  pl("noite_campo", G(1.2), [ge("carteiro_et", -.5, "desespero", "assustado")], [ob("fogueira", .5, 0, .2)], [ba("SERÁ QUE ELES|VÊM HOJE?", "carteiro_et", "precisava")], em="Quarenta"), pausa=.9)

# ---------------- final ----------------
f("k01", "Então, o que era a luz de Colares? Sobram três respostas.", ["suspense", "normal"],
  pl("liso", G(1.2), [ge("narrador", 0, "pensa", "serio")], (), [et("3 RESPOSTAS", "três", tam=110)], entra="cortina", fundo=ROXO), **S)
f("k02", "A primeira: satélite, meteoro, planeta Vênus e muito medo. É a versão oficial, e combina com boa parte do diário.", ["serio", "normal"],
  pl("ceu_noite", W(5.4, 1.3), (), [ob("venus", 1.2, 1.2, -.3, esc=.75), ob("satelite", -1.2, 1.3, 0, esc=.8)], [dict(tipo="numero", texto="1", em=0), et("ENGANO E MEDO", "medo", "branco")]))
f("k03", "A segunda: tinha uma coisa real ali, mas daqui mesmo. Um fenômeno da natureza que ninguém entendeu, ou um teste secreto de algum país.", ["serio", "suspense"],
  pl("noite_campo", W(5.6, 1.7, fixo=True, zoom=.16), [ge("cientista", -.9, "pensa", "confuso", .2)], [ob("aviaozinho", -2.6, 2.4, -1.5, fora=True, esc=.8, mov=[mv("teste", 2, x=1.4)]), lz(.8, 2.0, -2)], [dict(tipo="numero", texto="2", em=0), et("COISA DAQUI", "daqui", "verde")]), **S)
f("k04", "A terceira: o capitão estava certo, e aquela visita não era da vizinhança.", "suspense",
  pl("rio_noite", W(7.6, 1.9), [ge("p_capitao", -1.5, "aponta", "serio", 1.2, para=[1, 3, 0])], [ob("objeto_rio", 1.0, 2.7, -1.5)], [dict(tipo="numero", texto="3", em=0), et("VISITA DE FORA", "visita", "vermelho")], sons=[so("visita", "disco")]), **S)
f("k05", "Cada uma tem um buraco. Se era só satélite, de onde vieram as marcas? Se era teste secreto, de quem? E, se era nave, cadê o filme?", ["normal", "suspense", "suspense", "ironico"],
  pl("posto", G(1.2), [ge("medica", 0, "ombros", "confuso")], (), [et("E AS MARCAS?", "marcas")]),
  pl("quartel", G(1.2), [ge("brigadeiro", 0, "nega", "serio")], (), [ba("MEU NÃO É", "brigadeiro", "quem")], em="teste"),
  pl("arquivo_geral", G(1.2), [ge("editor", -.7, "desespero", "grito")], [ob("arquivo", .7, vazio=True)], [et("CADÊ O FILME?", "filme", "vermelho")], em="nave"))
f("k06", "O que dá para afirmar é isto. O medo foi real. As noites sem dormir foram reais. E uma equipe da Força Aérea passou semanas olhando para o céu da Amazônia, e voltou sem concordar sobre o que viu.", ["serio", "serio", "serio", "suspense"],
  pl("vila_noite", G(1.1), [ge("moradora", -.9, "abraca", "assustado", -.1), ge("pescador", .9, "parado", "serio", -.1)], [ob("fogueira", 0, 0, .3)]),
  pl("praia_noite", W(5.8, 1.6), [ge("militar", -1.1, "binoculo", "serio"), ge("p_capitao", 0, "parado", "serio", .1), ge("militar2", 1.1, "aponta_cima", "confuso")], [bino("militar"), lz(1.9, 2.6, -3, esc=.6)], em="equipe"), pausa=.8, musica="nenhuma")
f("k07", "E você, fica com qual? Escreve um, dois ou três nos comentários. E, se a sua família é do Pará, conta o que os mais velhos falavam dessa luz.", ["animado", "animado", "animado"],
  pl("liso", G(1.2), [ge("narrador", 0, "aponta", "feliz", para=[0, 1.4, 1.5])], (), [et("1, 2 OU 3?", "Escreve", tam=120)], fundo=AMARELO),
  pl("vila", G(1.2), [ge("idoso", -.5, "fala", "feliz", vira=.3), ge("aluna", .4, "bate_palma", "festa", vira=-.3)], (), [et("CONTA PRA GENTE", "conta")], em="família"))
f("k08", "Este é o Brasil Sem Resposta. Se aparecer uma luz na sua janela, confere primeiro se não é Vênus. Até o próximo mistério.", ["animado", "ironico", "animado"],
  pl("liso", G(1.15), [ge("narrador", -.7, "danca", "festa")], [ob("venus", .75, 1.05, 0, esc=.8)], [et("BRASIL SEM RESPOSTA", 0, tam=96), et("INSCREVA-SE", "Até", "vermelho")], fundo=VERDE), pausa=2.5)
F.append(dict(id="tela-final", texto="", silencio=12.0, planos=[dict(lugar="p_praia", entra="cortina", camera=dict(plano="geral", livre=True, fixo=True, mira=[0, 1.75, 0], dist=7.2, giro=0, zoom=.03),
  gente=[ge("narrador", -2.6, "danca", "festa", 1.0, vira=.35), ge("carteiro_et", 2.6, "danca", "festa", 1.0, vira=-.35)], objetos=[], textos=[et("VEJA O PRÓXIMO CASO", .4, tam=96)])]))

V = json.loads(Path("episodios/vinheta/roteiro.json").read_text(encoding="utf-8"))["falas"][0]
F.insert(next(i for i, x in enumerate(F) if x["id"] == "g03") + 1, V)
pron = {"1977": "mil novecentos e setenta e sete", "1997": "mil novecentos e noventa e sete", "2008": "dois mil e oito", "2009": "dois mil e nove", "2018": "dois mil e dezoito", "2026": "dois mil e vinte e seis", "ET": "etê", "d’alva": "dalva", "Para-Sar": "parassár", "Hollanda": "Holanda"}
d = Path("episodios/operacao-prato-longo")
(d / "roteiro.json").write_text(json.dumps(dict(titulo="Operação Prato, a história completa", estilo=2, voz="faber", velocidade=.87, pronuncia=pron, falas=F), ensure_ascii=False, indent=1), encoding="utf-8")
shutil.copy("episodios/et-de-varginha-longo/index.html", d / "index.html")
ps = [p for x in F for p in x["planos"]]
liso = max((sum(1 for _ in g) for k, g in __import__("itertools").groupby(p["lugar"] == "liso" for p in ps) if k), default=0)
print(len(" ".join(x["texto"] for x in F).split()), "palavras", len(ps), "planos", "lisos seguidos:", liso, "liso:", sum(p["lugar"] == "liso" for p in ps))

# ---------------- título, descrição e capítulos (o tempo vem da voz aprovada, quando ela existe) ----------------
CAP = [("g01", "Abertura"), ("p1", "Parte 1: a ilha que não dormia"), ("p2", "Parte 2: a médica e as marcas"), ("p3", "Parte 3: uma operação com nome de louça"), ("p4", "Parte 4: o diário das luzes"), ("p5", "Parte 5: a noite do rio"), ("p6", "Parte 6: vinte anos de gaveta"), ("p7", "Parte 7: a ilha fez as pazes"), ("k01", "As três respostas")]
arq = next(d / n for n in ("tempos-aprovados.json", "tempos.json") if (d / n).exists())
ini = {x["id"]: int(x["ini"]) for x in json.loads(arq.read_text(encoding="utf-8"))}
caps = "\n".join(f"{ini[i] // 60}:{ini[i] % 60:02} {n}" for i, n in CAP)
FONTES = [("BBC Brasil, no Terra", "https://www.terra.com.br/noticias/brasil/raios-luminosos-e-moradores-apavorados-a-maior-operacao-militar-brasileira-para-investigar-discos-voadores,2ac87ced65da9a659bf64e9084bc2a83ft5t6b8e.html"),
  ("Documento do Arquivo Nacional (ACE 3370/83), transcrito", "https://uapdisclosurefiles.com/files/ace-3370-83/"),
  ("Diário do Pará, 49 anos depois", "https://diariodopara.com.br/cotidiano/ovnis-luzes-vampiras-e-morte-de-coronel-o-misterio-que-marcou-o-para-ha-50-anos/"),
  ("Diário do Pará, o relatório dos Estados Unidos", "https://diariodopara.com.br/cotidiano/americanos-vieram-ao-para-investigar-ovnis-em-2009-documentos-secretos-revelam-missao/"),
  ("Portal Vigília, o relatório dos Estados Unidos", "https://vigilia.com.br/brasil-e-operacao-prato-se-destacam-no-oitavo-lote-de-arquivos-de-ovnis-da-pursue/"),
  ("O Liberal", "https://www.oliberal.com/liberalamazon/ufos-in-the-amazon-45-years-of-an-unsolved-mystery-1.456645"),
  ("UFPA, trabalho sobre o caso", "https://bdm.ufpa.br/bitstreams/614d3bff-c470-4e02-818c-e33fec242eac/download"),
  ("Bob Pratt, entrevistas (inglês)", "https://documents.theblackvault.com/documents/MUFON/Pratt/prato.pdf"),
  ("DOL, documentos no Arquivo Nacional", "https://dol.com.br/noticias/para/noticia-288018-documentos-ja-foram-revelados-diz-aeronautica.html"),
  ("O Liberal, Bloco do ET", "https://www.oliberal.com/para/colares-veja-como-ir-quanto-custa-onde-ficar-e-o-que-fazer-1.559180"),
  ("DOL, estátuas quebradas", "https://dol.com.br/noticias/para/noticia-522445-alienigenas-sao-alvo-de-vandalismo-em-colares.html")]
desc = f"""Operação Prato: em 1977, a Força Aérea Brasileira foi até a ilha de Colares, no Pará, investigar luzes que assustavam os moradores. Teve foto, filme, relatório confidencial e uma ordem para parar tudo.

Neste vídeo você vê a história inteira, do medo do chupa-chupa até o relatório publicado nos Estados Unidos em novembro de 2026. O que está no papel e o que é só palavra de alguém, separado.

Foi engano e medo, foi coisa daqui ou foi visita de fora? Escreve 1, 2 ou 3 nos comentários!

Inscreva-se no Brasil sem resposta para ver mais histórias reais que ninguém conseguiu explicar.

Capítulos:
{caps}

Fontes:
""" + "\n".join(f"{a}: {b}" for a, b in FONTES) + """

Animação com personagens inventados. Narração feita com voz de computador.

#operacaoprato #colares #para #ovni #misterio"""
tags = ["operação prato", "colares", "chupa-chupa", "colares pará", "ovni", "disco voador", "ufologia", "força aérea brasileira", "1977", "amazônia", "arquivo nacional", "casos sem solução", "mistério", "história do brasil", "documentário animado", "brasil sem resposta"]
(d / "publicar.json").write_text(json.dumps(dict(tipo="longo", titulo="Operação Prato: a FAB caçou luzes e mandou parar tudo", chave="operação prato", descricao=desc, tags=tags), ensure_ascii=False, indent=1), encoding="utf-8")
print(len(desc), "letras na descrição"); print(caps)
