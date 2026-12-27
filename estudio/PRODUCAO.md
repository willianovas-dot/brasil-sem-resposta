# Linha de produção de Shorts

Leia antes: `APRENDIZADO.md` (manda em tudo) e, como modelo de escrita, `episodios/fordlandia/escreve.py` (leve) e `episodios/cesio-137/escreve.py` (sério). Os atalhos estão em `estudio/atalhos.py`.

## Um Short, do começo ao fim
1. **Pesquise.** Cada fato em pelo menos 2 fontes que você abriu de verdade (WebSearch e WebFetch). Fato que só tem 1 fonte sai do roteiro ou entra como fala de alguém ("um pesquisador diz"). Fontes que não batem: conte a dúvida.
2. **Escreva** `episodios/PASTA/escreve.py`. 185 a 205 palavras, o que dá 66 a 80 segundos. Uns 13 blocos `fa(...)`, 24 a 30 planos, um corte a cada 2 ou 3 segundos.
3. **Prove:** `bash estudio/prova.sh PASTA` e abra `/tmp/prova/PASTA.jpg` com Read. Conserte tudo que estiver feio e prove de novo.
4. **Envie:** `bash estudio/envia.sh "Nome do tema" PASTA`. A nuvem grava voz e desenho em uns 6 minutos e o vídeo aparece no app.
5. **Confira** quando a gravação terminar: `git pull --rebase; python3 estudio/confere.py PASTA 2>/dev/null` (só palavras trocadas de leve são normais).

**Nunca** rode `publicar.yml`, nem mexa em agenda, vídeos já publicados ou outros workflows.

## Regras do texto
- Primeira frase: até 8 palavras, com o absurdo da história. Tom `surpresa`. Etiqueta grande em `em=0` e alguém em ação no primeiro quadro. Som em 0.
- História inteira: quem, onde, quando, o que houve, como acabou. Quem nunca ouviu falar tem que entender.
- Frase curta, palavra do dia a dia, uma ideia por frase. Uma comparação engraçada. Uma virada. Última fala é pergunta para comentar.
- Nada de travessão no texto. Números difíceis por extenso. Anos e nomes estrangeiros entram em `pronuncia` (ex.: `{"1930": "mil novecentos e trinta"}`).
- Morte real: tom sério e respeitoso, sem piada com vítima, sem mostrar corpo, sem detalhe. Suicídio: não entra. Lenda: dizer que é lenda. Não acusar pessoa viva. Nada de política atual, crime recente ou criança como vítima.
- Não copie frases das fontes, letras de música nem falas de filme.

## Regras do desenho
- Tudo desenho próprio, pessoa inventada: nada de rosto parecido com o real, marca, logotipo, bandeira de time ou personagem conhecido (nem versões famosas de folclore da TV: crie a sua).
- `python3 estudio/nomes.py` lista tudo que já existe. Falta algo importante para a história? Crie no arquivo da sua equipe (`motor/leva-?.js`), no jeito de `motor/extra3.js`, com nome novo e começando pela letra da equipe (`a_`, `b_`, `c_`): nome repetido entre arquivos troca o desenho dos outros vídeos. Um ou dois desenhos próprios por episódio deixam cada vídeo único. Varie lugares e gente: não repita sempre os mesmos.
- Tela em pé: com `dist` 5 cabe só de -0,8 a 0,8 em `x`. A pessoa tem 1,75 de altura. Textos ocupam o topo, a legenda fica na altura do joelho. Rosto não pode ficar atrás de texto nem cortado.
- `cam("geral", y)` e `med()` se ajustam sozinhas às pessoas; `fora=True` tira alguém da conta; `livre=True` desliga o ajuste.
- `em` usa a **primeira** vez que a palavra aparece na fala. Planos em ordem. No máximo 2 fundos `liso` seguidos. Plano com mais de 4,3 segundos ganha close automático nas pessoas.
- Sons: porta, toc, boing, passos, torcida, batida, chuva, disco. `musica`: suspense, nenhuma ou nada.

## O que olhar nas fotos
Rosto coberto, gente ou objeto cortado, texto em cima de texto, cena que não combina com a fala, plano vazio, plano curto demais (menos de 0,8 s), duração fora de 65 a 90 segundos, nota de SEO menor que 85, linha com ERRO.

## Lições da leva 1
- Modelos novos que ficaram ótimos: `episodios/chupacabra/escreve.py` e `episodios/jogo-do-bicho/escreve.py` (cenário próprio, bicho com personalidade, piada que nasce da história).
- Só envie quando o desenho estiver final: regravar gasta máquina.
- Fato com uma fonte só: corte, ou ponha na boca de alguém. Não deixe para o relatório.
- Siglas soam mal na voz: escreva o nome por extenso ou use `pronuncia`.
- Sons que viram palavrão na voz faber: "cor-de-rosa", "Boston", "Curuçá", "Oswaldo Cruz", "Portinari", "portão". Troque a palavra na fala e deixe o nome escrito na tela.
- Conflito em `docs/temas.json` ao enviar: `git checkout --ours docs/temas.json` no rebase, depois `python3 estudio/tema.py` de novo.

## Título com 3 opções e nota de potencial (27/12/2026)
- Em todo vídeo novo, ponha em `salva(...)` o campo `titulos=[opção 2, opção 3]`. O app mostra as três e o William escolhe ao aprovar. Regras: a palavra-chave no começo, até 62 letras, verdade contada no vídeo, no máximo uma palavra em maiúscula, e nenhuma em caso com mortes. Longo: escreva direto em `docs/titulos.json`.
- `estudio/potencial.py` dá a nota que ordena a tela Aprovar (4 vezes por dia, com o Radar, e logo depois de gravar). Se a palavra-chave leva ao assunto errado na Wikipédia, acrescente o artigo certo em `estudio/artigos.json`. História com dia marcado: `estudio/datas.json` (mês-dia).
