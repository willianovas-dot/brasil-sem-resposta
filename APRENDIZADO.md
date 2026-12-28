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
- Todo vídeo longo tem a vinheta do canal, uns 15 segundos depois do começo, logo após o gancho (`estudio/poe_vinheta.py`). Short nunca tem vinheta. O sistema recusa a gravação se essa regra não for seguida.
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
