# O que já aprendemos

Leia antes de escrever qualquer roteiro. Cada opinião do dono do canal e cada número do YouTube vira uma regra aqui.

## História
- O Short conta a história inteira: quem, quando, onde, o que houve e como acabou. Nunca é um pedaço do vídeo longo. (26/12/2026: "já começou na etapa 3 nem explicou direito nada")
- A primeira frase já diz o caso e traz uma surpresa. Quem nunca ouviu falar do assunto tem que entender.
- Frases curtas, palavras do dia a dia. Uma ideia por frase.
- A comparação engraçada explica o erro (porta de banco na barraca de camping).
- Terminar com uma pergunta para os comentários.

## Voz
- Voz oficial desde 27/12/2026: gemini-gacrux (Google, cota grátis, segredo GEMINI_API_KEY). O William escolheu ouvindo. Recusou por serem robóticas ou com sotaque: faber, pm_alex, pm_santa e as vozes criadas com Qwen.
- Cada gravação faz 1 pedido ao Google (longo: vários). Se a cota do dia acabar, a gravação para com aviso: grave de novo no dia seguinte. Nunca ativar faturamento.
- Ela lê o roteiro inteiro de uma vez, uns 8% mais devagar que a faber: Short com até umas 215 palavras. O rascunho (prova.sh) usa a faber só para conferir desenho.
- Coerência: "ele/ela" só depois de dizer o nome na mesma cena; "naquele ano" só se o último ano citado (também na tela) for aquele.
- Marcar o tom de cada frase: suspense, surpresa, irônico, sério, animado. Pausa antes da virada.
- Sigla ET: em `pronuncia` use "etê". Com "ê tê" a voz lê "esse circunflexo tê" (aconteceu nos vídeos de Varginha). Letra solta com acento nunca vai em `pronuncia`. Confira ouvindo.
- "funk" em `pronuncia` vira "fanque"; sem isso a voz diz "fã". "GTA" vira "gê tê á".
- Música baixa. Suspense no momento do crime. Silêncio antes da piada principal.

## Imagem
- Desenho animado, nunca fotos.
- Mão que acena fica aberta e para cima, na direção do braço. Olhe a mão de perto nas fotos. (26/12/2026: "a mão está torta")
- Corte a cada 2 ou 3 segundos. Balões curtos. Legenda em blocos de 3 ou 4 palavras.

## Vinheta e capa
- Todo vídeo longo tem a vinheta do canal, até 18 segundos depois do começo, logo após o gancho (`estudio/poe_vinheta.py`). Short nunca tem vinheta. O sistema recusa a gravação se essa regra não for seguida.
- Todo vídeo longo tem `capa.jpg` (1280x720): um personagem grande, a cena do absurdo e no máximo 4 palavras.

## Duração
- Short: mais de 1 minuto. Longo: pelo menos 10 minutos.

## Direitos autorais e cuidado
- Só personagens, objetos, músicas e efeitos criados aqui. Nenhum rosto real, marca ou logotipo.
- Fato com fonte. O que não é certo aparece como dúvida ("a polícia disse que").

## Retenção (pedido do William, 27/12/2026)
- Gente ficando quer dizer que a história e o desenho agradaram. Gente saindo quer dizer que algo está errado: ache a fala e a cena onde saíram (tela Números do app) e não repita no próximo.
- Só julgue com 100 visualizações ou mais. A curva mostra onde a pessoa saiu; o motivo é uma pista, confirme em mais de um vídeo.

## Números do YouTube
- 26/12/2026, Short da taça, 3h40 no ar: 730 visualizações, 40,8% continuaram e 59,2% passaram para o próximo. 94,8% vieram do feed dos Shorts e só 1,5% da pesquisa. Ficou parado 1 hora e só depois começou a subir.
- Conclusão (um vídeo só, confirmar com os próximos): quem fica assiste bastante; a perda está nos 2 primeiros segundos.

## Os 2 primeiros segundos do Short
- O primeiro quadro já tem ação: alguém correndo, gritando, caindo ou fugindo. Nunca um objeto parado.
- A primeira frase tem até 8 palavras e traz o absurdo ("Roubaram a taça da Copa do Mundo!"). A data vem depois.
- Etiqueta grande com o absurdo desde o quadro zero, sem esperar a voz.
- Voz da primeira frase em tom de surpresa ou animado, não em suspense lento. Som forte logo no início.
- Meta: passar de 40,8% para mais de 55% que continuam assistindo.

## Abertura e título (pedido do William, 27/12/2026)
- A segunda frase não pode entregar a resposta ("é lenda", "não o fantasma"): ela aumenta a curiosidade. O aviso de que é lenda vem logo depois, até a terceira fala.
- Título com curiosidade e sem mentira, com no máximo uma palavra em maiúscula. Caso com mortes: sem maiúscula e com respeito.
- Teste em andamento: cacareco, saci, chupacabra, bateau-mouche e boi-voador. Comparar quantos ficam com os Shorts antigos.

## O que os vídeos grandes do assunto ensinam (28/12/2026)
- Tema pesa mais que tamanho do canal: um canal de 25 mil inscritos fez 3,2 milhões com o padre do balão, publicado no aniversário do voo.
- No canal, lenda e lugar proibido seguraram mais gente (Loira 58,6%, Ilha das Cobras 55,9%). Média dos Shorts: 50,4%.
- Longos: o problema é clique (1,8% e 0,7%) e tempo assistido (1:42 e 2:17). Meta: 4% de cliques e 3 minutos.
- Capa: uma coisa enorme, fundo simples de cor forte, até 3 palavras com um fato, seta ou círculo. Faça com `estudio/faz_capa.py`.
- Copie a técnica, nunca a imagem nem o texto dos outros.

## Modelo de vídeo longo aprovado pelo William (28/12/2026): `episodios/ilha-das-cobras-longo`
- (Mudou em 30/12/2026: a abertura de 30 segundos e a promessa em perguntas saíram. Agora a história começa até 0:22.)
- 7 partes curtas; quase todas terminam puxando a próxima. A pergunta mais forte fica para o fim.
- Cada pergunta ganha um carimbo (`k_selo`): VERDADE, LENDA ou SEM RESPOSTA. É a marca da série.
- Fala como amigo: pergunta, resposta curta, piada na situação. Final com pergunta fácil de comentar e a chamada do próximo caso.
- Palavra repetida na mesma fala: `"lenda#2"` é a segunda vez que ela aparece.

## Personagem não atravessa personagem (pedido do William, 29/12/2026)
- No longo do Silvio, dois personagens correram um para o outro e um entrou no corpo do outro. Isso nunca mais pode sair.
- O desenho (`motor/diretor.js`) agora para quem anda antes de encostar, e quem chegou para de mexer as pernas. O conferidor (`estudio/cenas.py`) marca GRAVE.
- Ao montar: no fim do `mov`, deixe 0.8 ou mais entre as pessoas. Se correm juntas, vão para o mesmo lado. Olhe sempre o começo, o meio e o fim de toda cena com movimento, não só uma foto.

## Som, movimento e cenário (29/12/2026)
- Todo vídeo sai em -15 de volume, igual no começo, no meio e no fim. A música e os efeitos abaixam quando tem voz, e o barulho de troca de cena é bem leve.
- Meta do desenho: movimento em 45% das cenas ou mais, no máximo 15% com alguém sozinho e parado, nenhum lugar em mais de 16% das cenas.
- Entrada andando no máximo uma a cada três cenas: repetir cansa.
- O clima `@tarde` deixa roupa branca com cor de pele: não use com quem veste branco (o cientista, por exemplo).
- Depois que a voz real chega, rode de novo `estudio/cenas.py`: com o tempo verdadeiro, uma cena pode ficar curta demais (Mapinguari, 0,6 s). Regravar com a voz aprovada na pasta não gasta cota.

## Capa e começo: onde o canal perde gente (plano do William, 30/12/2026)
- Longos: 12,9 mil vezes que a capa apareceu e só 1,4% de cliques. Quem abre fica 1:57, e a história só começava perto de 1:00.
- Capa entendida em 1 segundo por quem não conhece o caso. "MANDARAM PARAR!", "ELE MOROU LÁ!", "ELE FOI ATRÁS" e "O SINAL NÃO VEIO?" são exemplos ruins: dependem de saber a história.
- Sempre 3 capas e 3 títulos. A história começa até 0:22. Conferência: `estudio/embalagem.py`.
- Uma pergunta só por vídeo, fácil e pessoal ("Como era o ritual na sua escola?").

## Césio 137, o longo (30/12/2026)
- A voz pulou uma frase inteira ("O segundo fez a mesma coisa") e a legenda passou correndo. A nota automática deu 10 mesmo assim. O conferidor agora avisa quando uma frase passa rápido demais: ouça esse trecho.
- Se a imagem já conta a frase que faltou, tire a frase do texto e mostre a cena. Não gasta cota.
- O sistema quase não usou os cenários novos da história e repetiu hospital, rua e muro. Crie os cenários antes de montar e confira se foram usados.
- Caso com morte: velas, luzes e flores no lugar de corpo ou de rosto. Criança que morreu nunca é desenhada.
- Coisa pequena no chão some atrás da legenda: abaixe a mira da câmera uns 0.25.

## Bateau Mouche, o longo (31/12/2026)
- A lista `"pecas"` no roteiro funcionou: o sistema passou a usar todos os cenários da história. Faça sempre.
- O erro novo foi pôr o barco em cima do convés e gente em pé na água. Explique em `"pecas"` onde cada coisa pode ficar.
- Data de aniversário: comece o vídeo pelo menos um dia antes.
- O longo saiu com 10:09: escreva 1.600 palavras ou mais. Se faltar pouco, abra pausas na voz aprovada em vez de gastar cota.

## Ratanabá, o longo (31/12/2026)
- O boato é o gancho, e a história verdadeira é o prêmio: conte as provas falsas primeiro e a descoberta real depois.
- Nunca use personagem indígena para mostrar "homem antigo" ou parente distante do ser humano. Mostre osso, fóssil ou cientista.
- Com `"pecas"` e as regras novas, o sistema acertou 53% das cenas (era 1% no Césio).

## Edifício Joelma, o longo (31/12/2026)
- Confira a lenda antes de repetir: as treze almas no elevador e a casa do crime no mesmo terreno aparecem em muitos sites, mas quem pesquisou diz que não foi assim. O engano virou o gancho.
- Objeto pronto pode ter outra coisa dentro (o cofre tem a taça da Copa). Olhe a foto antes de usar.
- Cenas seguidas do mesmo prédio cansam: mude a distância, o andar marcado ou mostre o corte por dentro.

## Anúncio não ensina (1/1/2027, pedido do William)
- Visualização paga não mostra se o público gostou. As lições, os pesos dos temas, a comparação entre vídeos e a retenção usam só quem chegou de graça (`so_de_graca` em `estudio/numeros.py`).
- O YouTube fecha os anúncios com 1 ou 2 dias de atraso. Até lá o sistema estima pela média dos 2 últimos dias: não tire conclusão forte de um vídeo anunciado ontem.
