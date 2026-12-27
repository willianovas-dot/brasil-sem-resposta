"""Roteiro do longo: Silvio Santos na TV de madrugada. Rode: PYTHONPATH=estudio python3 episodios/silvio-madrugada-longo/escreve.py"""
import json, shutil, itertools
from pathlib import Path
from atalhos import *
F = []
def f(id, texto, tom, *planos, pausa=.3, **k): F.append(dict(id=id) | fa(texto, tom, *planos, pausa=pausa, **k))
G = lambda y=1.25, **k: cam("geral", y, **k)
W = lambda d=5, y=1.3, x=0, **k: dict(plano="geral", livre=True, mira=[x, y, 0], dist=d, **k)
def parte(id, n, texto, rot, lugar, c, gente=(), objs=(), **k):
    f(id, texto, "animado", pl(lugar, c, gente, objs, [dict(tipo="numero", texto=str(n), em=0), et(rot, em=.3, tam=104)], entra="cortina", **k), pausa=.45)
A = lambda x=0, faz="acena", cara="feliz", z=0, **k: ge("e_animador", x, faz, cara, z, **k)
H = lambda x=0, faz="acena", cara="feliz", z=0, **k: ge("e_holo", x, faz, cara, z, **k)
N = lambda x=0, faz="fala", cara="feliz", z=0, **k: ge("narrador", x, faz, cara, z, **k)
TV = lambda x=0, y=0, z=0, **k: ob("e_tv_chiado", x, y, z, **k)
NT = lambda x=0, d="19/12/2025", **k: ob("e_noticia", x, .08, 0, datas=[d], **k)
PJ = lambda x=0: ob("e_projetor", x, 0, 0)
P, S = "e_palco", dict(musica="suspense")

# gancho
f("g01", "O Silvio Santos apareceu ao vivo na televisão, de madrugada. Mais de dois anos depois de morrer.", ["surpresa", "suspense"],
  pl("sala_noite", W(4.4, 1.25, treme=.35), [ge("aluno", -1.3, "susto", "grito", .3, vira=.7)], [TV(.45, .1, -.5, vulto=1)], [et("ELE VOLTOU?!", 0, "vermelho", 120)], sons=[so(0, "disco"), so(.05, "batida")]),
  pl("c_quarto_noite", G(1.35), [ge("moca2", -.5, "susto", "assustado"), ge("aluna", .5, "telefone", "assustado")], [ob("celular", com="aluna", esc=.4)], [et("COMO ASSIM?", "depois", "amarelo", 100)], em="Mais"), **S)
f("g02", "Pelo menos, é o que jura um vídeo que tomou conta da internet neste fim de 2026.", "ironico",
  pl("rua_noite", G(1.3), [ge("moca1", -.9, "telefone", "assustado"), ge("moca3", 0, "telefone", "assustado", -.2), ge("aluno2", .9, "telefone", "grito")], (), [et("VIRALIZOU", "vídeo", "amarelo", 110)], sons=[so("vídeo", "toc")]))
f("g03", "Ele é falso. Só que tem um pedaço dessa história que é verdade. E é aí que fica estranho.", ["serio", "suspense", "suspense"],
  pl("liso", W(4.2, 1.0), (), [NT(0, falso=1, abre=.4)], [], fundo=CORAL, sons=[so("falso", "batida")]),
  pl("laboratorio", W(4.6, 1.3), (), [PJ(0)], [et("UM PEDAÇO É REAL", "verdade", "verde", 96)], em="Só", sons=[so("estranho", "disco")]), pausa=.45, **S)
f("a01", "Hoje a gente vai abrir esse caso inteiro. O vídeo, as pistas, o truque, e as outras vezes em que a televisão e o rádio enganaram muita gente.", ["animado", "normal"],
  pl("liso", G(1.2), [N(-.9, "aponta", para=[.6, 1.1, 0])], [TV(.75, .1, -.3, esc=.9)], [et("BORA INVESTIGAR", .2, "amarelo", 100)], fundo=VERDE),
  pl("arquivo_geral", G(1.2), [N(-.8, "binoculo", "serio")], [ob("e_radio", .8, .1, 0)], (), em="outras"))
f("a02", "No final, você me diz: foi homenagem, foi brincadeira ou passou do ponto?", "ironico",
  pl(P, G(1.35), [N(0, "ombros", "confuso")], (), [et("VOCÊ DECIDE", "diz", "amarelo", 104)]), pausa=.6)

# parte 1
parte("p1", 1, "Parte um: três da manhã.", "3 DA MANHÃ", "sala_noite", W(4.4, 1.2), (), [TV(0, .1, -.4)])
f("b01", "A história que circula é assim. É madrugada. A televisão está ligada, com aquele programa que ninguém está vendo de verdade.", ["normal", "suspense", "ironico"],
  pl("predio_noite", W(15, 3.4), (), (), [et("MADRUGADA", "madrugada", "azul", 104)]),
  pl("sala_noite", G(1.25), [ge("idoso", -.8, "sentado", "dormindo", .2)], [TV(.8, .1, -.4, esc=.85)], (), em="televisão"))
f("b02", "De repente, a imagem falha. A tela enche de chiado. E o som começa a arranhar.", "suspense",
  pl("sala_noite", W(3.6, 1.2, zoom=.2), (), [TV(0, .1, -.3)], [et("FALHA NO SINAL", "falha", "vermelho", 100)], sons=[so("falha", "disco")]),
  pl("sala_noite", G(1.25), [ge("idoso", -.8, "susto", "assustado", .2)], [TV(.8, .1, -.4, esc=.85)], (), em="som"), **S)
f("b03", "Então ele surge. O terno, o microfone no peito, a risada conhecida. Como se nada tivesse acontecido.", ["surpresa", "suspense", "ironico"],
  pl("sala_noite", W(3.8, 1.2, zoom=.16), (), [TV(0, .1, -.3, abre=.3)], (), sons=[so("ele", "batida")]),
  pl("sala_casa", G(1.3), [ge("tia", -.5, "susto", "grito"), ge("idoso", .5, "desespero", "assustado")], (), [ba("É ELE!", "tia", "risada")], em="risada"), **S)
f("b04", "E, para completar, circula junto uma página de notícia. Ela diz que o apresentador está contido, e não vai mais entrar ao vivo.", ["normal", "suspense"],
  pl("redacao", G(1.3), [ge("editor", 0, "le", "confuso")], (), [et("SAIU NO JORNAL?", "página", "amarelo", 96)]),
  pl("liso", W(4.2, 1.0), (), [NT(0)], [et("CONTIDO?!", "contido", "vermelho", 110)], em="diz", fundo=ROXO, sons=[so("contido", "batida")]))
f("b05", "Contido. Quem escreve uma coisa dessas? Parece aviso de zoológico.", ["surpresa", "normal", "ironico"],
  pl("zoologico", G(1.25), [N(-.6, "desconfia", "confuso"), ge("vigia", .6, "calma", "assustado")], (), [ba("ESTÁ CONTIDO!", "vigia", "zoológico")], sons=[so("zoológico", "boing")]), musica="nenhuma")
f("b06", "É exatamente essa palavra que dá arrepio. Porque o cérebro completa sozinho: contido onde? E contido por quê?", ["suspense", "suspense"],
  pl("c_quarto_noite", cam("rosto", 1.6), [ge("aluna", 0, "pensa", "assustado")], (), ()),
  pl("tunel", W(5, 1.3), (), [ob("lanterna", 0, .8, 0, esc=1.6)], [et("ONDE?", "onde", "vermelho", 130)], em="onde", sons=[so("onde", "porta")]), **S)
f("b07", "Segundo quem checou, a coisa começou a correr com força por volta de 18 de dezembro. No Natal, já tinha virado assunto de família.", ["normal", "ironico"],
  pl("rua", G(1.3), [ge("moca1", -.9, "corre", "assustado", vira=.6), ge("aluno", 0, "telefone", "grito"), ge("moca3", .9, "corre", "assustado", vira=-.6)], (), [et("18 DE DEZEMBRO", "18", "amarelo", 100)]),
  pl("cozinha", G(1.25), [ge("tia", -.9, "cochicha", "assustado", vira=.5), ge("idoso", 0, "ombros", "confuso", -.2), ge("moca2", .9, "telefone", "assustado")], (), [ba("VOCÊ VIU O SILVIO?", "tia", "família")], em="Natal"), pausa=.5)

# parte 2
parte("p2", 2, "Parte dois: a investigação.", "A INVESTIGAÇÃO", "arquivo_geral", G(1.25), [N(0, "binoculo", "serio")])
f("c01", "Primeiro, o óbvio. Silvio Santos morreu em 17 de agosto de 2024, em São Paulo, aos 93 anos. Então, ao vivo, não era.", ["normal", "serio", "serio"],
  pl(P, W(4.6, 1.3), (), [ob("microfone", 0, .75, 0, esc=3)], [et("1930 a 2024", "morreu", "branco", 100)]),
  pl("liso", G(1.3), [N(0, "nega", "serio")], (), [et("AO VIVO, NÃO", "vivo", "vermelho", 104)], em="Então", fundo=CINZA), musica="nenhuma")
f("c02", "Pista um: a data. A mesma página de notícia aparece com dias diferentes.", ["animado", "suspense"],
  pl("arquivo_geral", G(1.25), [N(-.8, "aponta", "serio", para=[.6, 1.2, 0])], [ob("e_noticia", .9, .08, 0, esc=.8, datas=["17/12/2024"])], [et("PISTA 1: A DATA", .1, "amarelo", 100)]),
  pl("liso", W(4.2, 1.0), (), [NT(-1.0, "17/12/2024"), ob("e_noticia", 1.0, .08, 0, datas=["19/12/2025"], id="n2")], (), em="mesma", fundo=AZUL, sons=[so("diferentes", "toc")]))
f("c03", "Uma diz dezembro de 2024. Outra, dezembro de 2025. Tem até uma de fevereiro de 2026.", "ironico",
  pl("laboratorio", W(4.0, 1.0), (), [NT(0, "17/12/2024")], [et("ESTA?", .1, "vermelho", 110)], fundo=VERDE, sons=[so(0, "toc")]),
  pl("liso", W(4.0, 1.0), (), [NT(0, "19/12/2025")], [et("OU ESTA?", 0, "vermelho", 110)], em="Outra", fundo=CORAL, sons=[so("Outra", "toc")]),
  pl("redacao", W(4.0, 1.0), (), [NT(0, "17/02/2026")], [et("ESSA TAMBÉM?!", 0, "vermelho", 110)], em="Tem", sons=[so("fevereiro", "toc")]))
f("c04", "Se foi ao vivo, foi uma noite só. Quem inventou trocou a data e esqueceu de recolher as cópias antigas.", ["normal", "ironico"],
  pl("sala_casa", G(1.3), [N(0, "ombros", "maroto")], (), [et("AÍ NÃO, NÉ?", "noite", "amarelo", 108)]),
  pl("d_estudio", G(1.25), [ge("homem_capa", 0, "espreita", "assustado")], [ob("pilha", .9, 0, 0)], [et("OPS...", "esqueceu", "vermelho", 124)], em="Quem", sons=[so("esqueceu", "boing")]))
f("c05", "Pista dois: o silêncio. Uma rede de televisão sai do ar, com um apresentador famosíssimo na tela, e nenhum jornal comenta?", ["animado", "ironico"],
  pl("redacao", G(1.3), [ge("jornalista", -.6, "ombros", "confuso"), ge("reporter", .6, "nega", "confuso")], (), [et("PISTA 2: O SILÊNCIO", .1, "amarelo", 96)]),
  pl("redacao", G(1.3), [ge("editor", 0, "sentado", "dormindo")], (), [et("ZZZ...", "nenhum", "azul", 130)], em="nenhum"))
f("c06", "Os sites que foram conferir não acharam registro da falha. E a tal frase não está nos canais oficiais da emissora.", ["normal", "serio"],
  pl("arquivo_geral", G(1.25), [ge("secretaria", -.5, "le", "serio"), ge("tecnico", .6, "nega", "serio")], (), [et("NENHUM REGISTRO", "registro", "vermelho", 100)]),
  pl("d_loja", G(1.25), [ge("reporter", 0, "ombros", "confuso")], (), [et("NADA AQUI TAMBÉM", "oficiais", "branco", 96)], em="tal"))
f("c07", "Pista três: a imagem. Um dos sites diz que são cenas antigas, com chiado e falha colocados por cima. O outro diz que pode ter inteligência artificial no meio.", ["animado", "normal", "normal"],
  pl("d_estudio", G(1.25), [ge("eletronico", -.8, "escreve", "maroto", .2, vira=.6)], [TV(.7, .1, -.3, vulto=1, esc=.9)], [et("PISTA 3: A IMAGEM", .1, "amarelo", 98)]),
  pl("laboratorio", G(1.25), [ge("cientista", -.7, "desconfia", "serio", vira=.5)], [TV(.7, .1, -.3, vulto=1, esc=.9)], [et("CHIADO DE MENTIRA", "chiado", "vermelho", 96)], em="chiado"),
  pl("laboratorio", cam("medio", 1.45), [ge("tecnico", 0, "ombros", "confuso")], (), [et("SERÁ IA?", "inteligência", "azul", 120)], em="outro"))
f("c08", "Junta tudo, e o resultado é um só: montagem.", "serio",
  pl("liso", W(4.0, 1.0), (), [NT(0, falso=1, abre="montagem")], [et("MONTAGEM!", "montagem", "vermelho", 116)], fundo=ROXO, sons=[so("montagem", "batida")]))
f("c09", "E quem fez? Procuramos, e não encontramos resposta. Ninguém assinou.", ["suspense", "normal", "suspense"],
  pl("rua_noite", G(1.3), [ge("homem_capa", 0, "espreita", "maroto")], (), [et("QUEM FOI?", "quem", "amarelo", 124)]),
  pl("arquivo_geral", G(1.25), [N(0, "ombros", "confuso")], (), [et("SEM RESPOSTA", "resposta", "vermelho", 108)], em="Procuramos"), pausa=.55, **S)

# parte 3
parte("p3", 3, "Parte três: por que justo ele?", "POR QUE ELE?", P, G(1.35), [A(0, "comemora", "festa")])
f("d01", "Para um boato pegar, ele precisa de um rosto que todo mundo conheça. E poucos brasileiros foram tão conhecidos.", ["normal", "animado"],
  pl("povo", W(5.4, 1.4), [ge("torcedor", -.9, "comemora", "festa"), ge("eleitora", .9, "comemora", "festa")], (), [et("TODO MUNDO CONHECE", "conheça", "amarelo", 92)], sons=[so("conheça", "torcida")]),
  pl(P, G(1.35), [A(0, "acena", "orgulhoso")], (), (), em="poucos"))
f("d02", "Ele nasceu no Rio de Janeiro, em 1930. O nome de verdade era Senor Abravanel.", ["normal", "ironico"],
  pl("rua_antiga", G(1.2), [ge("e_camelo", 0, "acena", "feliz")], (), [et("RIO, 1930", "1930", "amarelo", 108)]),
  pl("rua_antiga", cam("medio", 1.3), [ge("e_camelo", 0, "ombros", "orgulhoso")], (), [et("SENOR ABRAVANEL", "Senor", "branco", 96)], em="nome"))
f("d03", "Ainda adolescente, virou camelô. Vendia capinha para guardar o título de eleitor.", ["normal", "animado"],
  pl("rua_antiga", G(1.2), [ge("e_camelo", -.6, "segura", "feliz"), ge("visitante", .7, "pensa", "feliz", vira=-.5)], [ob("e_bandeja", com="e_camelo", esc=.8)], [et("OLHA A CAPINHA!", "capinha", "amarelo", 96)], sons=[so("capinha", "toc")]))
f("d04", "Depois veio o rádio. E, numa barca entre Niterói e o Rio, ele teve uma ideia: colocar música e anúncio para os passageiros.", ["normal", "animado"],
  pl("d_estudio", G(1.25), [ge("e_camelo", -.6, "entrevista", "feliz")], [ob("e_radio", .7, .1, 0)], (), sons=[so("rádio", "disco")]),
  pl("mar", W(7, 1.1), (), [ob("balsa", -1, 0, 0, mov=[mv(0, 4, "reto", x=.8)])], [et("SOM NA BARCA", "música", "amarelo", 100)], em="numa"),
  pl("conves", G(1.25), [ge("e_camelo", -.9, "fala", "festa", vira=.5), ge("convidada", .1, "danca", "festa"), ge("convidado", .95, "danca", "festa")], (), (), em="anúncio"))
f("d05", "Ou seja: o homem já tinha inventado o anúncio que ninguém consegue pular.", "ironico",
  pl("conves", G(1.25), [N(-.5, "ombros", "maroto"), ge("convidado", .6, "desespero", "bravo")], (), [et("PULAR EM: NUNCA", "pular", "vermelho", 98)], sons=[so("pular", "boing")]), musica="nenhuma")
f("d06", "Chegou à televisão no começo dos anos sessenta. E, em 1981, passou a ter a própria rede.", ["normal", "animado"],
  pl(P, G(1.35), [A(0, "fala", "festa")], [ob("camera_tv", 1.2, 0, .3)], [et("ANOS 60", "sessenta", "amarelo", 116)]),
  pl("ceu", W(7.5, 2.0), (), [ob("e_antena", 0, 0, 0)], [et("1981: A PRÓPRIA REDE", "1981", "verde", 94)], em="1981", sons=[so("1981", "torcida")]))
f("d07", "Foram décadas de domingo. Muita gente cresceu com aquela voz na sala. Era quase um parente que não ajudava a lavar a louça.", ["animado", "normal", "ironico"],
  pl("sala_casa", G(1.25), [ge("tia", -1.0, "bate_palma", "festa", .2), ge("aluno", -.2, "sentado", "feliz", .2)], [TV(1.0, .1, -.4, vulto=1, esc=.85)], [et("TODO DOMINGO", "domingo", "amarelo", 104)]),
  pl("cozinha", G(1.25), [A(-.6, "acena", "maroto"), ge("tia", .6, "desconfia", "bravo", vira=-.4)], (), [ba("E A LOUÇA?", "tia", "louça")], em="Era", sons=[so("louça", "boing")]))
f("d08", "Por isso o vídeo mexe com a gente. Não é um fantasma qualquer. É alguém que já fez parte da casa.", ["normal", "suspense", "serio"],
  pl("sala_noite", G(1.25), [ge("idoso", -.7, "parado", "triste", .2, vira=.5)], [TV(.8, .1, -.4, vulto=1, esc=.85)], ()), pausa=.55)

# parte 4
parte("p4", 4, "Parte quatro: ele já tinha feito isso.", "ELE JÁ FEZ ISSO", P, G(1.35), [A(0, "ombros", "maroto")])
f("e01", "Agora, a parte mais inacreditável. Em julho de 2003, uma repórter da revista Contigo ligou para ele nos Estados Unidos.", ["surpresa", "normal"],
  pl("redacao", G(1.3), [ge("moca3", 0, "telefone", "feliz")], (), [et("JULHO DE 2003", "2003", "amarelo", 104)], sons=[so("ligou", "toc")]))
f("e02", "Ela queria confirmar um boato de aposentadoria. E ele contou outra coisa: disse que estava doente, e que só teria mais seis anos de vida.", ["normal", "suspense"],
  pl("sala_casa", G(1.3), [A(0, "telefone", "serio")], (), (), sons=[so("outra", "disco")]),
  pl("redacao", cam("medio", 1.45), [ge("moca3", 0, "susto", "assustado")], (), [et("SEIS ANOS?!", "seis", "vermelho", 116)], em="disse", sons=[so("seis", "batida")]), **S)
f("e03", "E não parou aí. Disse que já tinha vendido a emissora, por cerca de um bilhão.", ["animado", "surpresa"],
  pl("sala_casa", G(1.3), [A(-.5, "telefone", "maroto")], [ob("dinheiro", .8, 0, 0, esc=1.1)], [et("VENDI TUDO!", "vendido", "verde", 112)], sons=[so("vendido", "torcida")]),
  pl("redacao", G(1.3), [ge("editor", -.6, "corre", "grito", vira=.7, mov=[mv(0, 2.4, "reto", x=.1)]), ge("moca3", .8, "escreve", "assustado")], (), [ba("PARA TUDO!", "editor", "bilhão")], em="bilhão"))
f("e04", "A revista publicou. A notícia correu o país. E era tudo brincadeira dele.", ["normal", "animado", "ironico"],
  pl("rua", G(1.3), [ge("moca1", -.8, "le", "assustado"), ge("nordestino", .6, "le", "assustado")], [ob("livro", com="moca1", texto="!"), ob("livro", com="nordestino", id="j2", texto="!")], (), sons=[so(0, "toc")]),
  pl(P, G(1.35), [A(0, "b_ri", "festa")], (), [et("PEGADINHA!", "brincadeira", "amarelo", 120)], em="era", sons=[so("brincadeira", "boing")]), musica="nenhuma")
f("e05", "Ele viveu mais vinte e um anos. Até o prazo da própria mentira ele estourou.", ["normal", "ironico"],
  pl(P, G(1.35), [A(0, "danca", "festa")], (), [et("+ 21 ANOS", "vinte", "verde", 124)], sons=[so("vinte", "torcida")]))
f("e06", "Teve também a vez em que ele quis ser presidente. Foi em 1989, a quinze dias da eleição.", ["animado", "normal"],
  pl("praca", G(1.3), [A(0, "comemora", "orgulhoso")], (), [et("PRESIDENTE?!", "presidente", "vermelho", 112)], sons=[so("presidente", "torcida")]),
  pl("redacao", cam("medio", 1.45), [ge("secretaria", 0, "olha_relogio", "assustado")], (), [et("1989: FALTAM 15 DIAS", "1989", "amarelo", 90)], em="Foi"))
f("e07", "As cédulas já estavam impressas. Quem quisesse votar no Silvio, tinha que marcar o nome de outro candidato, o Corrêa.", ["suspense", "ironico"],
  pl("laboratorio", G(1.2), [ge("tecnico", -.9, "desespero", "grito")], [ob("e_impressora", .7, 0, 0)], [et("JÁ IMPRIMIU!", "impressas", "vermelho", 104)]),
  pl("liso", W(4.0, 1.0), (), [ob("e_cedula89", 0, .1, 0, abre="Corrêa")], [et("É AQUI!", "Corrêa", "verde", 112)], em="Quem", fundo=AZUL, sons=[so("Corrêa", "toc")]))
f("e08", "A Justiça Eleitoral barrou a candidatura, por sete votos a zero. Durou nove dias.", ["serio", "ironico"],
  pl("d_tribunal", G(1.35), [ge("e_ministro", -.9, "nega", "serio"), ge("juiz", 0, "nega", "serio", -.2), ge("e_ministra", .9, "nega", "serio")], (), [et("7 A 0", "sete", "vermelho", 140)], sons=[so("sete", "batida")]))
f("e09", "Então, quando aparece um absurdo com o nome Silvio Santos, a gente pensa duas vezes. Vai que é ele de novo?", ["normal", "ironico"],
  pl("sala_casa", G(1.3), [ge("tia", -.5, "desconfia", "confuso"), N(.5, "pensa", "confuso")], (), [ba("VAI QUE...", "tia", "Vai")]), pausa=.55)

# parte 5
parte("p5", 5, "Parte cinco: quando a TV foi invadida de verdade.", "TV INVADIDA", "predio_noite", W(15, 3.4))
f("h01", "Um estranho pode entrar no meio da programação? Pode. Já aconteceu.", ["suspense", "surpresa", "serio"],
  pl("sala_noite", W(3.8, 1.2, zoom=.15), (), [TV(0, .1, -.3)], [et("JÁ ACONTECEU", "aconteceu", "vermelho", 108)], sons=[so("Pode", "batida")]), **S)
f("h02", "Foi em Chicago, nos Estados Unidos, na noite de 22 de novembro de 1987. Passava o jornal, na parte do esporte.", "normal",
  pl("rua_noite", G(1.3), [ge("moca3", -.6, "anda", "feliz", vira=.6), ge("ingles", .6, "anda", "feliz", vira=-.6)], (), [et("CHICAGO, 1987", "Chicago", "azul", 104)]),
  pl("redacao", G(1.3), [ge("apresentador", 0, "fala", "feliz")], [ob("bola", .9, .9, 0, esc=1.2)], [et("ESPORTE", "esporte", "verde", 112)], em="jornal"))
f("h03", "A tela apagou. E surgiu uma pessoa mascarada, balançando na frente de uma chapa de metal. Sem dizer nada que desse para entender.", ["suspense", "surpresa", "ironico"],
  pl("sala_noite", W(3.8, 1.2), (), [TV(0, .1, -.3)], (), sons=[so("apagou", "disco")]),
  pl("e_chapa", G(1.35), [ge("e_mascarado", 0, "danca", "maroto")], (), [et("QUEM É ESSE?!", "mascarada", "vermelho", 108)], em="surgiu", sons=[so("mascarada", "batida")]), **S)
f("h04", "Durou menos de meio minuto. Os técnicos trocaram a frequência e o jornal voltou. Com o apresentador mais perdido que todo mundo.", ["normal", "normal", "ironico"],
  pl("d_estudio", G(1.25), [ge("tecnico", -.6, "corre", "grito", vira=.6), ge("eletronico2", .6, "escreve", "assustado")], (), [et("RÁPIDO!", "técnicos", "vermelho", 120)], sons=[so(0, "passos")]),
  pl("redacao", G(1.3), [ge("apresentador", 0, "ombros", "confuso")], (), [ba("O QUE FOI ISSO?", "apresentador", "perdido")], em="apresentador", sons=[so("perdido", "boing")]))
f("h05", "Umas duas horas depois, aconteceu de novo, em outro canal. Dessa vez, foi um minuto e meio, e não havia técnico no transmissor para cortar.", ["suspense", "normal"],
  pl("ceu_noite", W(7.5, 2.0), (), [ob("e_antena", 0, 0, 0, cor="#ef5a4b")], [et("DE NOVO!", "novo", "vermelho", 120)], sons=[so("novo", "disco")]),
  pl("e_chapa", G(1.35), [ge("e_mascarado", 0, "comemora", "festa")], (), [et("1 MINUTO E MEIO", "minuto", "amarelo", 100)], em="minuto"), **S)
f("h06", "Como fizeram? Mandaram um sinal mais forte que o da própria emissora. A torre obedeceu a quem gritou mais alto.", ["suspense", "normal", "ironico"],
  pl("ceu_noite", W(8, 2.0), (), [ob("e_antena", -1.5, 0, 0, esc=.75), ob("e_antena", 1.4, 0, 0, esc=1.1, cor="#ef5a4b", id="a2")], [et("SINAL MAIS FORTE", "forte", "vermelho", 100)]))
f("h07", "As autoridades investigaram. E, até hoje, ninguém sabe quem era. Esse mistério é de verdade.", ["normal", "suspense", "suspense"],
  pl("arquivo_geral", G(1.25), [ge("delegado", -.6, "le", "serio"), ge("policial", .6, "ombros", "confuso")], (), ()),
  pl("e_chapa", cam("rosto", 1.6), [ge("e_mascarado", 0, "parado", "maroto")], (), [et("NUNCA ACHARAM", "ninguém", "vermelho", 100)], em="ninguém"), **S)
f("h08", "Repare na diferença. Lá, teve gravação, testemunha, investigação e jornal falando no dia seguinte. No caso do Silvio, nada disso.", ["normal", "normal", "serio"],
  pl("liso", G(1.25), [N(-.9, "aponta", "serio", para=[.7, 1.2, 0])], [ob("pilha", .8, 0, 0, esc=1.2)], [et("LÁ: TEM PROVA", "gravação", "verde", 104)], fundo=VERDE),
  pl("liso", G(1.25), [N(0, "nega", "serio")], (), [et("AQUI: NADA", "nada", "vermelho", 116)], em="caso", fundo=CINZA), pausa=.55)

# parte 6
parte("p6", 6, "Parte seis: os marcianos do Maranhão.", "MARCIANOS NO MARANHÃO", "vila_noite", G(1.3), [ge("et", 0, "acena", "maroto")], [ob("nave", 1.6, 1.9, -2, esc=.38)])
f("j01", "E o Brasil já caiu numa dessas, com muito menos tecnologia. São Luís, 30 de outubro de 1971. Um sábado.", ["ironico", "normal", "normal"],
  pl("sala_casa", G(1.2), [ge("nordestino", -.8, "pensa", "feliz", vira=.5)], [ob("e_radio", .7, .1, 0)], [et("SÃO LUÍS, 1971", "Luís", "amarelo", 104)]))
f("j00", "A ideia veio de longe. Em 1938, nos Estados Unidos, uma rádio já tinha feito uma peça com essa mesma história, como se fosse jornal.", ["normal", "suspense"],
  pl("d_estudio", G(1.3), [ge("ingles", 0, "entrevista", "serio")], [ob("microfone", com="ingles")], [et("EUA, 1938", "1938", "azul", 108)]),
  pl("noite_campo", G(1.3), [ge("ingles", -.6, "aponta_cima", "assustado"), ge("dama", .6, "susto", "assustado")], [ob("nave", 1.9, 1.9, -2, esc=.38)], (), em="história"), **S)
f("j02", "A Rádio Difusora tocava música. Aí, entrou a notícia urgente: marcianos estavam atacando a Terra. E já vinham chegando ao Maranhão.", ["normal", "surpresa", "surpresa"],
  pl("d_estudio", G(1.3), [ge("e_radialista", 0, "entrevista", "assustado")], [ob("microfone", com="e_radialista")], [et("URGENTE!", "urgente", "vermelho", 120)], sons=[so("urgente", "batida")]),
  pl("praia", G(1.35), [ge("et", 0, "corre", "festa")], [ob("nave", 1.5, 1.7, -1.5, esc=.38)], [et("CHEGAMOS!", "chegando", "verde", 112)], em="chegando", sons=[so("chegando", "disco")]))
f("j03", "Tinha professor explicando. Tinha repórter na rua, que morria no meio da transmissão. Era tudo ator, numa versão da história A Guerra dos Mundos.", ["normal", "suspense", "ironico"],
  pl("d_estudio", G(1.3), [ge("cientista", 0, "fala", "serio")], (), [ba("SÃO DE MARTE!", "cientista", "explicando")]),
  pl("rua_antiga", G(1.25), [ge("e_reporter70", 0, "entrevista", "grito", mov=[mv(0, 2.4, "reto", x=-.5)])], [ob("microfone", com="e_reporter70")], (), em="repórter", sons=[so("morria", "disco")]),
  pl(P, G(1.35), [ge("e_reporter70", -.6, "acena", "festa"), ge("cientista", .6, "acena", "festa")], (), [et("ERA TEATRO", "ator", "amarelo", 110)], em="tudo"))
f("j04", "Só que o povo não sabia. O comércio do centro fechou as portas. Teve choro, teve desmaio, e teve gente correndo para ficar com a família.", ["suspense", "normal", "serio"],
  pl("rua_antiga", G(1.25), [ge("moradora", -.9, "corre", "grito", vira=1.0, mov=[mv(0, 3, "reto", x=-.1)]), ge("pescador", .9, "corre", "grito", vira=-1.0, mov=[mv(0, 3, "reto", x=.2)])], (), [et("FECHA TUDO!", "fechou", "vermelho", 108)], sons=[so("fechou", "porta"), so(0, "passos")]),
  pl("sala_casa", G(1.25), [ge("moradora", -.6, "abraca", "assustado"), ge("aluno", 0, "abraca", "assustado", .1), ge("pescador", .6, "abraca", "assustado")], (), (), em="choro"), **S)
f("j05", "Até um grupo de aviões da Força Aérea mudou de rota quando captou a notícia.", "surpresa",
  pl("ceu", W(7.5, 1.4), (), [ob("caca", -1.6, .6, 0, mov=[mv(0, 1.8, "reto", x=.4), mv(1.8, 2, "suave", x=2.2, y=2.4)])], [et("MUDA A ROTA!", "rota", "amarelo", 104)], sons=[so("rota", "disco")]))
f("j06", "No mesmo dia, o Exército fechou a rádio. O programa tinha sido feito para comemorar o aniversário dela. Foi uma festa difícil de esquecer.", ["serio", "normal", "ironico"],
  pl("d_estudio", G(1.3), [ge("militar2", -.6, "nega", "bravo"), ge("e_radialista", .6, "calma", "assustado")], (), [et("FECHADA!", "fechou", "vermelho", 116)], sons=[so("fechou", "porta")]),
  pl("d_estudio", G(1.3), [ge("e_radialista", 0, "ombros", "assustado")], (), [ba("PARABÉNS PRA GENTE...", "e_radialista", "festa")], em="festa", sons=[so("esquecer", "boing")]))
f("j07", "E tem um truque no final. Depois da confusão, colocaram na gravação um aviso de que era tudo ficção. Para parecer que ele tinha ido ao ar.", ["suspense", "normal", "ironico"],
  pl("d_estudio", G(1.3), [ge("eletronico", -.7, "escreve", "maroto", vira=.6)], [ob("gravador", .7, .6, 0, esc=1.6)], [et("AVISO ATRASADO", "aviso", "amarelo", 104)], sons=[so("aviso", "toc")]),
  pl("arquivo_geral", G(1.25), [ge("militar2", -.5, "desconfia", "confuso"), ge("e_radialista", .6, "ombros", "maroto")], (), [ba("ESTAVA AÍ, UÉ!", "e_radialista", "ar")], em="Para"), pausa=.55)

# parte 7
parte("p7", 7, "Parte sete: a perna e o boneco.", "A PERNA E O BONECO", "e_gabinete" if 0 else "c_quarto_noite", W(4.2, 1.0), (), [ob("e_boneco", .8, .2, 0, esc=1.1), ob("e_perna", -.8, .1, 0, esc=.85)])
f("q01", "Nem precisava de televisão. No Recife, em 1975, um jornal contou que uma perna fantasma tinha aparecido numa casa. Só a perna. Sem o resto.", ["normal", "suspense", "surpresa", "ironico"],
  pl("redacao", G(1.3), [ge("editor", -.4, "escreve", "maroto")], (), [et("RECIFE, 1975", "1975", "amarelo", 108)]),
  pl("c_quarto_noite", W(4.4, 1.2), [ge("aluno", -1.2, "susto", "grito", vira=.6)], [ob("e_perna", .8, .1, 0)], [et("CADÊ O RESTO?!", "resto", "vermelho", 104)], em="perna", sons=[so("perna", "batida")]))
f("q02", "Era a Perna Cabeluda. Nas histórias, ela pulava, atacava as pessoas, e ainda fugia da polícia.", ["animado", "ironico"],
  pl("rua_noite", W(5.2, 1.3), [ge("policial", -1.6, "corre", "bravo", vira=1.2, mov=[mv(0, 5, "reto", x=.1)])], [ob("e_perna", .1, 0, .1, mov=[mv(0, 5, "reto", x=1.7)])], [et("PEGA A PERNA!", "polícia", "vermelho", 108)], sons=[so("pulava", "boing"), so("polícia", "passos")]), musica="nenhuma")
f("q03", "Jornal, rádio e conversa de calçada foram aumentando o caso. Até hoje, mais de uma pessoa diz que foi quem inventou.", ["normal", "ironico"],
  pl("rua", G(1.3), [ge("moradora", -.9, "cochicha", "assustado", vira=.5), ge("nordestino", 0, "susto", "assustado", -.1), ge("tia", .9, "cochicha", "assustado", vira=-.5)], (), [et("DIZ QUE É VERDADE!", "calçada", "amarelo", 96)]),
  pl("redacao", G(1.3), [ge("editor", -.6, "aponta", "orgulhoso", para=[0, 1.4, 1]), ge("e_radialista", .6, "aponta", "orgulhoso", para=[0, 1.4, 1])], (), [ba("FUI EU!", "editor", "pessoa"), ba("NÃO, FUI EU!", "e_radialista", "inventou")], em="hoje"))
f("q04", "Tem até uma versão em que o Exército captura a perna. Repara: lá atrás, alguém já tinha inventado o está contido.", ["surpresa", "ironico"],
  pl("quartel", W(4.8, 1.3), [ge("militar2", -1.0, "calma", "bravo", vira=.5)], [ob("e_perna", .8, 0, 0), ob("grade", .8, 0, .5)], [et("PERNA CONTIDA", "captura", "vermelho", 104)], sons=[so("captura", "porta")]))
f("k01", "Nos anos oitenta, a mentira corria na boca das crianças. Diziam que o boneco do Fofão, um personagem da TV, vinha com uma faca escondida.", ["normal", "suspense"],
  pl("escola", G(1.15), [ge("aluna", -.6, "cochicha", "assustado", vira=.6), ge("aluno2", .5, "susto", "assustado")], (), [ba("TEM UMA FACA!", "aluna", "Diziam")]),
  pl("c_quarto_noite", W(3.8, 1.0, zoom=.15), (), [ob("e_boneco", 0, .2, 0, esc=1.2)], [et("SERÁ?", "faca", "vermelho", 130)], em="boneco", sons=[so("faca", "batida")]), **S)
f("k02", "Muita gente abriu o brinquedo para conferir. E tinha mesmo uma coisa pontuda lá dentro!", ["normal", "surpresa"],
  pl("sala_casa", G(1.25), [ge("tia", -.8, "a_revira", "bravo", vira=.5), ge("aluna", .9, "desespero", "grito")], [ob("e_boneco", .05, .1, .2, esc=.9)], ()),
  pl("liso", W(4.0, 1.1), (), [ob("e_boneco", 0, .1, 0, esc=1.2, abre="tinha")], [et("ACHEI!", "pontuda", "vermelho", 124)], em="tinha", fundo=CORAL, sons=[so("tinha", "boing")]))
f("k03", "Só que era o pino que segurava a cabeça. O maior vilão dos anos oitenta era uma peça de montagem.", ["normal", "ironico"],
  pl("liso", W(4.0, 1.1), (), [ob("e_boneco", -.7, .1, 0, esc=1.2, abre=0)], [et("É SÓ O PINO", "pino", "verde", 108)], fundo=VERDE, sons=[so("pino", "toc")]),
  pl("sala_casa", G(1.25), [N(0, "ombros", "maroto")], (), (), em="vilão"), musica="nenhuma")
f("k04", "Hoje, esse tipo de história tem nome: creepypasta. Vem de duas palavras em inglês. Uma quer dizer assustador. A outra vem de copiar e colar.", ["animado", "normal", "normal", "normal"],
  pl("c_quarto_noite", G(1.3), [ge("aluna", 0, "telefone", "assustado")], [ob("celular", com="aluna", esc=.4)], [et("CREEPYPASTA", "creepypasta", "amarelo", 112)]),
  pl("cozinha", G(1.2), [N(-.7, "aponta", "confuso", para=[.6, 1, 0])], [ob("a_macarrao", .7, .75, 0, esc=.95)], [et("NÃO É MACARRÃO", "assustador", "vermelho", 100)], em="palavras", sons=[so("assustador", "boing")]))
f("k05", "É a velha história de terror em volta da fogueira. Só que a fogueira agora cabe no bolso, e chega a milhões de pessoas numa noite.", ["normal", "suspense"],
  pl("noite_campo", G(1.2), [ge("campista", -.9, "cochicha", "assustado", vira=.5), ge("aluno", .9, "susto", "assustado", vira=-.4)], [ob("fogueira", 0, 0, 0)], ()),
  pl("rua_noite", G(1.3), [ge("moca1", -.9, "telefone", "assustado"), ge("moca2", 0, "telefone", "grito", -.2), ge("aluno2", .9, "telefone", "assustado")], (), [et("COMPARTILHA!", "milhões", "vermelho", 108)], em="agora"), pausa=.55, **S)

# parte 8
parte("p8", 8, "Parte oito: o pedaço que é real.", "O PEDAÇO REAL", "laboratorio", G(1.35), [H(0, "parado", "feliz")], [PJ(0)])
f("m01", "Lembra que eu falei que uma parte era verdade? Volta um ano. Dia 12 de dezembro de 2025.", ["suspense", "normal", "normal"],
  pl("liso", G(1.3), [N(0, "aponta_cima", "festa")], (), [et("ESSA PARTE EXISTE", "verdade", "verde", 98)], fundo=AZUL),
  pl(P, G(1.35), [ge("convidada", -.6, "anda", "feliz", vira=.4), ge("convidado", .6, "acena", "feliz")], (), [et("12/12/2025", "12", "amarelo", 116)], em="Volta"))
f("m02", "O SBT fez uma festa para lançar um canal de notícias. A data não foi à toa: era o aniversário do Silvio.", ["animado", "normal"],
  pl(P, G(1.35), [ge("reporter", -.8, "bate_palma", "festa"), ge("apresentador", 0, "comemora", "festa", -.2), ge("moca3", .8, "bate_palma", "festa")], (), [et("FESTA!", "festa", "amarelo", 124)], sons=[so("festa", "torcida")]))
f("m03", "No fim da cerimônia, ele apareceu. Em forma de holograma, criado com inteligência artificial. Com a voz, o jeito, e até a risada.", ["suspense", "surpresa", "animado"],
  pl(P, G(1.4), [H(0, "acena", "festa")], [PJ(0)], [et("HOLOGRAMA", "holograma", "azul", 116)], sons=[so("apareceu", "disco"), so("holograma", "torcida")]),
  pl(P, G(1.35), [H(.6, "b_ri", "festa"), ge("convidada", -.8, "susto", "feliz", vira=.4)], [PJ(.6)], [et("ATÉ A RISADA!", "risada", "verde", 104)], em="voz"))
f("m04", "E esse holograma leu trechos de uma carta que ele escreveu de verdade, em 1988, sobre como fazer jornalismo. Só que também falou palavras novas, que ele nunca disse em vida.", ["normal", "suspense"],
  pl(P, G(1.35), [H(0, "le", "serio")], [PJ(0)], [et("CARTA DE 1988", "carta", "branco", 104)]),
  pl("laboratorio", G(1.3), [ge("tecnico", -.9, "escreve", "serio", vira=.6), H(.6, "fala", "feliz")], [PJ(.6)], [et("PALAVRAS NOVAS", "novas", "vermelho", 104)], em="novas", sons=[so("nunca", "disco")]))
f("m05", "Teve quem se emocionou. Teve quem achou esquisito. Uma tecnologia que muita gente usa para enganar, numa festa de um canal de notícias.", ["normal", "normal", "ironico"],
  pl("sala_casa", G(1.3), [ge("idoso", -.6, "bate_palma", "feliz"), ge("moca2", .6, "desconfia", "confuso")], (), [et("LINDO? ESTRANHO?", "esquisito", "amarelo", 100)]),
  pl("redacao", G(1.3), [ge("editor", -.5, "pensa", "confuso"), ge("jornalista", .6, "ombros", "confuso")], (), (), em="tecnologia"))
f("m06", "Percebe o nó? Se o Silvio de verdade voltou numa tela, feito por computador, o Silvio da madrugada parece bem mais possível.", ["suspense", "suspense"],
  pl(P, G(1.35), [H(-.9, "acena", "feliz")], [PJ(-.9), TV(1.0, .1, -.2, vulto=1, esc=.9)], [et("QUAL É O REAL?", "nó", "vermelho", 108)]), **S)
f("m07", "Um foi feito pela própria emissora, com data, lugar e testemunha. O outro não tem dono. É essa a diferença.", ["normal", "serio", "serio"],
  pl(P, G(1.35), [H(0, "acena", "feliz")], [PJ(0)], [et("COM DONO", "emissora", "verde", 112)]),
  pl("sala_noite", W(3.9, 1.2), (), [TV(0, .1, -.3, vulto=1)], [et("SEM DONO", "outro", "vermelho", 116)], em="outro", sons=[so("outro", "batida")]), pausa=.6)

# fim
f("z00", "Vamos juntar tudo. Uma rádio parou uma cidade. Uma perna fugiu da polícia. Um boneco foi condenado sem provas. E um mascarado invadiu a televisão, e nunca foi achado. Perto disso, um vídeo com chiado nem parece tão absurdo.", ["animado", "normal", "ironico", "ironico", "suspense", "ironico"],
  pl("rua_antiga", G(1.2), [ge("moradora", -.7, "corre", "grito", vira=.8), ge("pescador", .7, "corre", "grito", vira=.8)], (), [et("O RESUMO", .1, "amarelo", 112)], entra="cortina"),
  pl("rua_noite", W(4.6, 1.2), (), [ob("e_perna", 0, 0, 0)], (), em="perna", sons=[so("perna", "boing")]),
  pl("d_tribunal", W(4.4, 1.2), [ge("juiz", -1.1, "aponta", "serio", para=[.6, 1.2, .2])], [ob("e_boneco", .7, .2, .2, esc=1.1)], [et("CULPADO?!", "condenado", "vermelho", 112)], em="boneco", sons=[so("condenado", "batida")]),
  pl("e_chapa", G(1.35), [ge("e_mascarado", 0, "danca", "maroto")], (), (), em="mascarado"),
  pl("sala_noite", W(3.9, 1.2), (), [TV(0, .1, -.3, vulto=1)], (), em="Perto", sons=[so("chiado", "disco")]), pausa=.5)
f("z01", "Então, guarda este teste. Apareceu um vídeo de arrepiar? Faz quatro perguntas, antes de mandar para o grupo da família.", ["animado", "suspense", "normal"],
  pl("sala_casa", G(1.3), [N(-.5, "fala"), ge("tia", .6, "telefone", "assustado")], [ob("celular", com="tia", esc=.4)], [et("O TESTE", "teste", "amarelo", 120)]), pausa=.4)
f("z02", "Quem publicou primeiro? Qual é a data? Algum jornal noticiou? E a fonte oficial falou alguma coisa?", "normal",
  pl("liso", G(1.3), [N(0, "pensa", "serio")], (), [et("1. QUEM PUBLICOU?", .1, "amarelo", 100)], fundo=ROXO, sons=[so(0, "toc")]),
  pl("arquivo_geral", G(1.25), [N(0, "olha_relogio", "serio")], (), [et("2. QUAL A DATA?", 0, "branco", 104)], em="Qual", sons=[so("Qual", "toc")]),
  pl("redacao", G(1.3), [ge("jornalista", 0, "le", "serio")], (), [et("3. SAIU NO JORNAL?", 0, "azul", 100)], em="Algum", sons=[so("Algum", "toc")]),
  pl("d_loja", G(1.3), [ge("secretaria", 0, "fala", "serio")], (), [et("4. E A FONTE OFICIAL?", 0, "verde", 96)], em="fonte", sons=[so("fonte", "toc")]))
f("z03", "Se ninguém responde, o fantasma é só pixel.", "ironico",
  pl("sala_noite", G(1.25), [N(-.8, "aponta", "maroto", para=[.6, 1.2, 0])], [TV(.8, .1, -.4, esc=.9)], [et("SÓ PIXEL", "pixel", "amarelo", 120)], sons=[so("pixel", "boing")]), musica="nenhuma", pausa=.5)
f("z04", "Fica uma dúvida que nenhum site responde. Trazer de volta, com computador, alguém que já se foi: isso é homenagem, é brincadeira, ou passou do ponto?", ["suspense", "serio"],
  pl(P, G(1.4), [H(0, "acena", "feliz")], [PJ(0)], ()),
  pl(P, W(7, 1.95), [N(-1.0, "pensa", "serio", vira=.4), H(.9, "acena", "feliz")], [PJ(.9)], [et("1. HOMENAGEM", "homenagem", "verde", 92), et("2. BRINCADEIRA", "brincadeira", "amarelo", 92), et("3. PASSOU DO PONTO", "passou", "vermelho", 92)], em="isso"))
f("z05", "Escreve um, dois ou três aqui nos comentários. E, se você gosta de história real que deixa pergunta no ar, se inscreve. Aqui é o Brasil sem resposta.", ["animado", "normal", "animado"],
  pl("praca", G(1.3), [N(0, "fala", "feliz")], (), [et("1, 2 OU 3?", "um", "amarelo", 116)]),
  pl("praca", G(1.3), [N(0, "danca", "festa")], (), [et("INSCREVA-SE!", "inscreve", "vermelho", 112)], em="gosta", sons=[so("inscreve", "torcida")]), pausa=.8)
F.append(dict(id="tela-final", texto="", silencio=12.0, planos=[pl("praca", dict(plano="geral", livre=True, fixo=True, mira=[0, 1.75, 0], dist=7.2, giro=0, zoom=.03), [ge("narrador", -2.6, "danca", "festa", 1.0, vira=.35), ge("e_camelo", 2.6, "danca", "festa", 1.0, vira=-.35)], (), [et("VEJA O PRÓXIMO CASO", .4, "amarelo", 96)], entra="cortina")]))

d = Path("episodios/silvio-madrugada-longo")
V = json.loads(Path("episodios/vinheta/roteiro.json").read_text(encoding="utf-8"))["falas"][0]
F.insert(next(i for i, x in enumerate(F) if x["id"] == "g03") + 1, V)
PR = {"1938": "mil novecentos e trinta e oito", "1975": "mil novecentos e setenta e cinco", "2003": "dois mil e três", "1930": "mil novecentos e trinta", "1971": "mil novecentos e setenta e um", "1981": "mil novecentos e oitenta e um", "1987": "mil novecentos e oitenta e sete", "1988": "mil novecentos e oitenta e oito", "1989": "mil novecentos e oitenta e nove", "2024": "dois mil e vinte e quatro", "2025": "dois mil e vinte e cinco", "2026": "dois mil e vinte e seis", "12": "doze", "17": "dezessete", "18": "dezoito", "22": "vinte e dois", "30": "trinta", "93": "noventa e três", "TV": "tevê", "SBT": "esse bê tê", "creepypasta": "cripipásta", "Senor": "Senôr", "Abravanel": "Abravanél", "Chicago": "Xicago"}
(d / "roteiro.json").write_text(json.dumps(dict(titulo="Silvio Santos na TV de madrugada", estilo=2, voz="faber", velocidade=.84, pronuncia=PR, falas=F), ensure_ascii=False, indent=1), encoding="utf-8")
shutil.copy("episodios/roubo-da-taca/index.html", d / "index.html")
ps = [p for x in F for p in x["planos"]]
print(len(" ".join(x["texto"] for x in F).split()), "palavras", len(ps), "planos; lisos seguidos:", max(sum(1 for _ in g) for k, g in itertools.groupby(p["lugar"] == "liso" for p in ps) if k))
CAP = [("g01", "Ele voltou, ao vivo?"), ("p1", "Três da manhã"), ("p2", "A notícia que tem três datas"), ("p3", "Por que justo ele?"), ("p4", "O dia em que ele mesmo inventou tudo"), ("p5", "A TV que foi invadida de verdade"), ("p6", "Os marcianos do Maranhão"), ("p7", "A perna do Recife e a faca no boneco"), ("p8", "O pedaço que é real"), ("z01", "O teste das quatro perguntas")]
arq = next((d / n for n in ("tempos-aprovados.json", "tempos.json") if (d / n).exists()), None)
ini = {x["id"]: int(x["ini"]) for x in json.loads(arq.read_text(encoding="utf-8"))} if arq else {}
caps = "\n".join(f"{ini.get(i, 0) // 60}:{ini.get(i, 0) % 60:02} {n}" for i, n in CAP)
FONTES = [("Cumbica e Região", "https://cumbicaeregiao.com.br/silvio-santos-ao-vivo-no-sbt-de-madrugada-historia-que-viralizou-nas-redes-e-montagem/"), ("Enm Agora", "https://enmagora.com.br/silvio-santos-apareceu-sbt-madrugada-video-fake/"),
  ("Estado de Minas, o holograma", "https://www.em.com.br/cultura/2025/12/7313275-silvio-santos-discursa-no-lancamento-do-sbt-news-com-ajuda-da-ia.html"), ("Pipoca Moderna, o holograma", "https://pipocamoderna.com.br/2025/12/sbt-news-lancamento-deepfake-silvio-santos-holograma-ia-polemica/"),
  ("Terra, a brincadeira de 2003", "https://www.terra.com.br/diversao/gente/o-dia-em-que-silvio-santos-trolou-uma-jornalista-e-anunciou-falsa-doenca-terminal-voce-nao-sabe-o-que-e-esperar-a-morte,bdf8104504400b566fb4920dd1c2f92237jqwzdc.html"), ("IstoÉ", "https://istoe.com.br/fa-de-pegadinhas-silvio-santos-criava-fake-news-sobre-si-mesmo-relembre-episodios"),
  ("Correio Braziliense, a carreira", "https://www.correiobraziliense.com.br/diversao-e-arte/2024/08/6922339-relembre-o-inicio-da-carreira-de-silvio-santos-de-camelo-a-dono-do-sbt.html"), ("O Sul, a candidatura de 1989", "https://www.osul.com.br/silvio-santos-tentou-concorrer-a-presidencia-da-republica-em-1989/"),
  ("WTTW, a invasão de sinal (inglês)", "https://news.wttw.com/2017/11/21/30-years-later-notorious-max-headroom-incident-remains-mystery"), ("Terra, os marcianos de 1971", "https://www.terra.com.br/diversao/ate-a-fab-se-alarmou-com-marcianos-no-brasil-em-1971,b3f57d90ccb6c6e23e64145b090a6b8fz3wx4old.html"),
  ("Exame, a Perna Cabeluda", "https://exame.com/pop/o-que-e-a-perna-cabeluda-do-agente-secreto-fomos-atras-do-que-aconteceu/"), ("Folha de Pernambuco, a Perna Cabeluda", "https://www.folhape.com.br/cultura/geraldo-freire-jota-ferreira-perna-cabeluda/473706/"),
  ("Gazeta do Povo, o boneco", "https://www.gazetadopovo.com.br/caderno-g/tv/brinquedo-com-punhal-protesto-anti-dilma-e-outras-curiosidades-sobre-fofao-1sqzv16fw88vlj0vo2jnd4qb8/"), ("Fast Company Brasil, creepypastas", "https://fastcompanybrasil.com/tech/creepypastas-como-historias-assustadoras-viraram-lendas-urbanas-internet/")]
desc = f"""Silvio Santos apareceu ao vivo na TV, de madrugada? O vídeo que assustou a internet é montagem. Só que tem um pedaço dessa história que é verdade.

Neste vídeo a gente segue as pistas e lembra de outras vezes em que a TV e o rádio enganaram muita gente: a invasão de sinal que ninguém resolveu, os marcianos do Maranhão, a Perna Cabeluda e a brincadeira que o próprio Silvio fez em 2003.

E o holograma: 1. homenagem, 2. brincadeira ou 3. passou do ponto? Comenta aqui!

Inscreva-se no Brasil sem resposta para ver mais histórias reais que ninguém conseguiu explicar.

Capítulos:
{caps}

Fontes:
""" + "\n".join(f"{a}: {b}" for a, b in FONTES) + """

Animação com personagens inventados. Narração feita com voz de computador.

#silviosantos #creepypasta #misterio #televisao #verdadeoumentira"""
tags = ["silvio santos", "silvio santos madrugada", "silvio santos ao vivo", "silvio santos apareceu", "creepypasta", "vídeo viral", "holograma", "inteligência artificial", "invasão de sinal", "guerra dos mundos maranhão", "boneco do fofão", "perna cabeluda", "mistério", "história do brasil", "brasil sem resposta"]
(d / "publicar.json").write_text(json.dumps(dict(tipo="longo", titulo="Silvio Santos na TV de madrugada: ele voltou MESMO?", chave="Silvio Santos", descricao=desc, tags=tags), ensure_ascii=False, indent=1), encoding="utf-8")
print(len(desc.encode()), "bytes"); print(caps)
