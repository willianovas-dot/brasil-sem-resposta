# Como escrever um episódio

Cada episódio é uma pasta em `episodios/` com `index.html` (copie o de `taca-etapa-3`) e `roteiro.json`.

- `falas`: cada fala tem `id`, `texto`, `pausa` e uma lista de `planos` (cortes). O 1º plano começa com a fala; os outros precisam de `em`.
- `em` / `ate`: segundos desde o início do plano, ou uma palavra da fala (vale a primeira vez que ela aparece).
- Plano: `lugar`, `camera` (`plano`: amplo, geral, medio, perto, rosto; `mira`, `dist`, `zoom`, `giro`, `sobe`, `treme`), `gente`, `objetos`, `textos`, `sons`, `foco`. Em `geral` e `medio` a câmera se afasta sozinha até caber todo mundo; `fora: true` tira alguém dessa conta.
- `gente`: `quem`, `x`, `z`, `vira`, `faz`, `cara`, `muda` (troca ação ou cara) e `mov` (anda até outro ponto).
- `objetos`: `tipo`, `x`, `y`, `z`, `esc`, `vira`, `com` (na mão de alguém) e `mov`.
- `textos`: `etiqueta`, `balao` (`de` = quem fala), `estouro`, `numero`. Use `|` para quebrar linha.
- Sons: porta, toc, boing, passos, torcida, batida, chuva, disco.

Nomes disponíveis: lugares e objetos em `motor/cenario.js`; personagens, ações e caras em `motor/elenco.js`. Nome errado para a gravação com aviso.

Regras: personagens inventados, sem rosto de pessoa real; taça com desenho próprio; nenhuma marca, logotipo, música ou imagem de terceiros; fatos com fonte.

- Clima: qualquer lugar aceita `@tarde`, `@noite`, `@chuva`, `@neblina` e `@antigo` (lembrança do passado). Ex.: `"lugar": "vila@chuva"`.
- Cenários gerais novos: `motor/cenarios-n.js` (nomes com `n_`: feira, padaria, boteco, delegacia, estação, aeroporto, cachoeira, mangue, caatinga, teatro, metrô...).

## Voz e música
- `tom` na fala: um nome, ou uma lista com um tom por frase: normal, animado, ironico, suspense, serio, surpresa.
- `respira`: pausa entre as frases da fala. `pausa`: silêncio no fim da fala.
- `musica` na fala: normal, suspense ou nenhuma.
- Cada frase é gravada até 8 vezes e fica a mais clara. As 5 piores notas aparecem no fim da gravação.

## Estilo 2 (usar em todo vídeo novo)
- Ponha `"estilo": 2` no começo do roteiro: cortes extras em plano longo, fundos lisos variados e câmera viva. `camera.fixo: true` desliga o corte extra naquele plano.
- `"entra": "cortina"` no plano: transição para abrir um capítulo.
- Lugares novos (`motor/extra.js`): rua, rua_noite, praca, noite_campo, redacao, quartel, laboratorio, hospital. Objetos: disco, microfone, camera_tv, livro, pilha, anta, cartaz, carimbo.
- Movimentos novos: danca, susto, le, telefone, binoculo, aponta_cima, desconfia, marcha, continencia, escreve, entrevista, cochicha.
- Do Pará (`motor/cenario.js`): lugares vila, vila_noite, rio_noite, ceu_noite. Objetos: luz (`raio`, `cor`), objeto_rio, fogueira, fogos, camera_foto, prato, pernilongo, barco, satelite, meteoro, mural_fotos, arquivo, plinto. Gente: militar, militar2, comandante_velho, pescador, moradora.
