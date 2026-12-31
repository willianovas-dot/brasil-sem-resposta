# Rotina do vídeo longo (para o Claude que roda na tarefa agendada)

Meta: 1 vídeo longo novo por dia na tela Início do app, esperando o William aprovar. **Nunca publicar nem agendar. Só ele aprova, pelo app.**

Valem todas as regras de `ROTINA-DIARIA.md`, `APRENDIZADO.md`, `LICOES.md` e `GUIA-DO-ROTEIRO.md`. Leia os quatro. Modelo aprovado: `episodios/ilha-das-cobras-longo` (estrutura, ritmo, carimbos e capa).

## Antes de começar
- Escreva as respostas sugeridas dos comentários novos, como explica "Respostas de comentários" em `ROTINA-DIARIA.md`, e envie logo ao repositório. Faça isso mesmo que a reserva de longos esteja cheia.
- Se já houver 3 vídeos longos em `docs/prontos.json`, pare: a reserva está cheia. Diga isso em uma frase.
- Conte também os temas com `longo` "pronto para gravar" em `docs/temas.json`. Se eles somados aos de `docs/prontos.json` derem 3 ou mais, a reserva está cheia: só grave os que estão prontos, sem escrever vídeo novo.
- **Cota grátis da voz: 10 pedidos por dia** (volta por volta das 5h da manhã, horário de Brasília). Um longo usa 4, então cabem 2 longos por dia. Se a gravação parar com "Acabou o limite grátis", não insista: deixe `longo` como "pronto para gravar" e grave no dia seguinte.
- Veja os pedidos abertos `mudar NOME-longo` do autor `willianovas-dot` (só dele). Se houver, atenda esse pedido no lugar de um vídeo novo.
- **Se houver tema com `longo` "roteiro pronto", ele vem antes de todos** (semana de 28/12/2026: Loira do Banheiro, Máscaras de Chumbo, avião da Varig, nesta ordem). O texto já está em `episodios/NOME-longo/roteiro.json`: não reescreva. Vá direto para a seção "Cenas".
- Se não houver, escolha o tema em `docs/temas.json`: o primeiro com `longo` "na fila" cujo Short já foi feito (publicado, agendado ou esperando aprovação), porque a pesquisa já existe. Se não houver, pegue o primeiro da fila. Respeite `cuidado`.
- Mude `longo` para "em produção", ponha a pasta `NOME-longo` em `pasta` (sem tirar a do Short) e envie ao repositório antes de seguir, para duas rotinas não fazerem o mesmo.

## Roteiro
- Pasta `episodios/NOME-longo`, `"estilo": 2`, voz `gemini-gacrux`, `velocidade` 1.0 (a que o William escolheu; a faber foi recusada por soar robótica).
- **Mínimo 10 minutos e 15 segundos de vídeo pronto.** São uns 1.500 a 1.650 palavras. Não estique: se faltar história, traga contexto, personagens e versões com fonte. Se ainda assim não der, escolha outro tema.
- A história começa do zero, em 5 a 7 partes com cartela de abertura (`"entra": "cortina"`). **De 0 a 5 s, a cena mais forte. De 5 a 15 s, a pergunta que só este vídeo responde. Vinheta até 18 s, e a parte 1 começa até 22 s**, sem explicar o que o vídeo vai mostrar (nada de "hoje a gente vai ver quatro perguntas"). A primeira frase nunca é data nem introdução. A cada 60 s, uma pergunta nova ou uma virada. A vinheta entra assim: `python estudio/poe_vinheta.py episodios/NOME-longo ID_DA_FALA`.
- Humor nas situações e nos erros, nunca nas vítimas. Morte real: tom sério.
- Cada fato em pelo menos 2 fontes. O que não é certo entra como dúvida. Não reaproveite frases das fontes.
- Pelo menos 130 planos variados, no máximo 2 seguidos em fundo `liso`. Falta desenho? Crie em `motor/`, sem rosto real nem marca.
- Peça o gostei uma vez, em uma frase curta, logo depois da primeira resposta forte (entre 25% e 40% do vídeo) e ligada ao que acabou de ser contado. Nunca na abertura, nem junto de morte ou de família. No fim, quase ninguém mais está assistindo.
- Feche com uma pergunta para os comentários e a tela final de 12 segundos, igual à fala `tela-final` do ET longo.

## Cenas: o sistema monta, você confere e ensina (decisão do William, 28/12/2026)
1. Escreva o `roteiro.json` só com as falas (`id`, `texto`, `tom`, `pausa`, `musica`), sem `planos`. Desenhe antes os cenários e personagens da história e explique cada um em `"pecas": {"nome": "lugar, objeto ou pessoa: o que é e quando usar"}`: sem isso o sistema quase não usa os desenhos novos. Vinheta e tela final já vão com as cenas prontas. Envie para a `main`.
2. Rode "Montar cenas" (`montar.yml`, formato `longo` ou `curto`) e espere. O resultado fica no ramo `cenas-NOME`: `roteiro.json` com as cenas, `folha-cenas-*.jpg` com uma foto de cada cena e `relatorio-cenas.json`.
3. Olhe todas as folhas. Corrija no `roteiro.json` só o que estiver errado, e desenhe em `motor/` o que não existe. Não refaça o que está bom.
4. Para cada tipo de erro, ensine: `python3 estudio/ensina.py regra NOME FALA CENA "errado" "certo e por quê"`. Se a regra já existe, use `denovo NUMERO`. Escreva a regra para servir em qualquer história, não só nesta. Se o erro dá para medir, faça também uma conferência em `estudio/cenas.py`.
5. `python3 estudio/ensina.py fecha NOME` anota o placar em `docs/aprendizado-cenas.json`. Conte ao William quantas cenas o sistema acertou.
6. Confira de novo: `python3 estudio/cenas.py episodios/NOME longo`. Nenhum "GRAVE" pode sobrar. Traga para a `main` o `roteiro.json` e o `cenas-do-sistema.json`, sem as folhas.
7. Se a cota grátis do Gemini acabar no meio, as falas já montadas ficam salvas no ramo. Monte à mão só as que faltarem e avise.

## Qualidade (obrigatório, pedido do William em 29/12/2026: "não quero um vídeo bom, quero perfeito")
1. `python3 estudio/anima.py episodios/NOME longo` dá vida às cenas paradas. Caso com morte: ponha `"calmo": true` no roteiro antes.
2. `python3 estudio/cenas.py episodios/NOME longo` mostra a NOTA DO DESENHO. Só grave com 8 ou mais e nenhum GRAVE.
3. `python3 estudio/tiras.py episodios/NOME PASTA longo` mostra cada cena com movimento em 4 momentos. Olhe todas as folhas: ninguém atravessa ninguém, ninguém desliza parado, nada some.
4. **Crie pelo menos 2 cenários novos por vídeo** em `motor/cenarios-n.js`, próprios da história. Varie os que já existem com clima: `vila@noite`, `praca@chuva`, `mata@neblina`, `rua@tarde`, `escola@antigo`.
5. Depois de gravar, leia a crítica do vídeo em `docs/qualidade.json`. Nota abaixo de 8,5: conserte o que está em `melhorar` e grave de novo (com `voz-aprovada.flac` na pasta não gasta cota). No máximo 3 voltas.
6. Escreva no `APRENDIZADO.md` uma lição por vídeo: o que mais tirou nota e como evitar. Se dá para medir, vire conferência em `estudio/cenas.py`.

## Conferir, gravar e entregar
1. Ensaio: grave a voz com `RAPIDO=1` só para medir o tempo e olhar os planos. Olhe fotos de todos os planos e conserte texto em cima de rosto, gente cortada e cena que não combina com a fala. Não envie a voz do ensaio ao repositório.
2. Capa: faça **3 opções**, com ideias diferentes, em `episodios/capa-NOME`, `capa-NOME-2` e `capa-NOME-3` (cada uma com `index.html`, `roteiro.json` com a cena e `textos.json`), e **3 títulos** (um em `publicar.json`, dois em `docs/titulos.json`). Rode `python3 estudio/embalagem.py episodios/NOME-longo opcoes` e olhe `opcoes.jpg`, que mostra as capas do tamanho do celular.
   - Quem nunca ouviu falar do caso tem que entender em 1 segundo. Um personagem ou objeto grande, emoção clara, até 4 palavras. Nada de "ele" ou "isso" sem dizer quem.
   - O título completa a capa, sem repetir. Evite a fórmula "Tema: pergunta".
   - Escreva `exame.json` na pasta `capa-NOME` (o formato está no começo de `estudio/embalagem.py`). Seja duro: se a frase só faz sentido para quem já viu o vídeo, troque.
   - Gere a escolhida: `python3 estudio/faz_capa.py PASTA NOME-longo`. Depois `python3 estudio/embalagem.py episodios/NOME-longo longo`: nenhum GRAVE. A nuvem recusa a gravação se sobrar algum.
3. `publicar.json`: `"tipo": "longo"`, `"chave"`, título com a chave no começo, descrição com fontes e hashtags, tags. `python estudio/seo.py episodios/NOME-longo` precisa dar 85 ou mais.
4. Envie tudo ao repositório e rode "Gravar vídeo" (`gravar.yml`, 18 máquinas, formato `longo`). Espere terminar.
5. Leia no registro da gravação as linhas "ouvi:" e confira se a voz não repetiu nem inventou frase. A nuvem guarda a voz no ramo `voz-NOME-longo`. Traga `voz-aprovada.flac` e `tempos-aprovados.json` desse ramo para a `main`. Com os tempos de verdade, escreva os capítulos na descrição (o primeiro é `0:00`) e atualize também a `descricao` em `docs/prontos.json`.
6. Baixe a prévia (o link está em `docs/prontos.json`), confira a duração e olhe pelo menos 12 fotos espalhadas pelo vídeo. Se algo estiver errado, conserte e grave de novo.
7. Mude `longo` para "esperando aprovação", se ainda não mudou, e avise o William em poucas linhas simples: título, duração, próximos horários livres dos longos, e que é só aprovar no app.
