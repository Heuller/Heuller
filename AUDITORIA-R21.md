# R21 · Entrelinhas

Revisão artística transversal em prévias protegidas, sobre a R20 aprovada por Heuller em 15/12/2026. Base 2f8c528b8c70fe77c778f053feff0567751c78cc. Os 33 arquivos da exportação original conferem com a R20. [Prévias e histórico](CONTEXT.md).

**Direção.** Fazer um detalhe visto de passagem ganhar sentido quando reaparece. Usar a observação, a cor brasileira e a precisão do desenho. Evitar o acúmulo de emblemas, os ciclos intermináveis e a obrigação de esperar uma animação para ler. A referência literária orienta o cuidado com a composição. O material visual e os textos de acompanhamento são próprios. A leitura profissional, a flor, os registros dos estudos e os contatos são invariantes.

## 01 · Índice em miniatura

Aberturas conferidas em Chromium local em 390 e 1366 px. O menu estreito da R20 apresentava os cinco títulos centralizados. Agora os títulos formam uma coluna junto à margem do texto e cada verbete antecipa uma gravura. As pequenas figuras aparecem em sequência, com intervalo de 45 ms. O menu continua rolável em telas baixas. No computador, um traço de caneta acompanha o foco e o ponteiro. O ponto da página atual pode viajar entre os itens nas transições nativas entre documentos.

Em site/ui.js e site/style.css, a sinalização é decorativa. Sem JavaScript, continuam disponíveis os links normais. Sem suporte a View Transitions, a navegação é direta. Sem movimento, os desenhos continuam visíveis e os traços respondem imediatamente. A captura de movimento no Chromium confirmou o grupo do marcador na passagem de Contato a Sobre. Escape fecha o índice e devolve o foco. Preservada a ligação entre capas e estudos.

## 02 · Visita

Na R20, entre as perguntas do método e o avião de papel, a biografia era apenas tipográfica. A nova gravura é um intervalo nesse caminho. As penas repetem as nervuras da flor de abertura. Um beija-flor de cauda bifurcada se aproxima de uma corola e toca com o bico a extremidade do desenho. O sol traz a cor da fruta. À noite, aparecem uma lua e pontos de luz.

voo.svg é uma ilustração vetorial original. A troca local de iluminação acompanha inicialmente o tema do site e não grava preferências. Asa próxima, asa distante, corpo, cauda e ramo têm movimentos separados por 2,58 s, uma vez ao entrar em cena. Repetição por botão, interrupção ao sair do campo de leitura ou reduzir movimento. Sem script ou falha de carregamento da versão interativa, vê-se a gravura diurna estática. O arquivo é solicitado perto da seção. Nenhum quadro da flor original foi alterado.

Na primeira prova, a asa distante passava do limite superior. Aumentamos o campo do desenho e verificamos os dois temas em 390 e 1366 px, a troca local, o reinício e a interrupção. A nova cena aumenta o percurso no celular. A chamada para Contato continua no menu principal.

## 03 · Álbum de gravuras

Cada uma das sete páginas ganhou no rodapé um livro aberto. Ele leva à prancha correspondente, com um título, uma breve observação sobre a imagem e um link de retorno ao trabalho. Os quatro primeiros títulos retomam as legendas das aberturas. Gomo, Grão e Eco nomeiam as três capas. Corte e Visita aproximam a laranja, o beija-flor e a flor da primeira página. A ordem é uma proposta editorial.

A página gravuras.html tem endereços individuais e navegação por setas, miniaturas, teclado e gesto horizontal na imagem. A URL muda sem encher o histórico a cada troca. O álbum sem JavaScript dispõe as nove peças em sequência. O texto não aguarda a animação. Em movimento reduzido, a troca é imediata. As gravuras de Camadas, Intervalo, Correio e Corte são reproduções locais de SVGs existentes, extraídas com tools/prints.py. O gerador lê os HTMLs de origem do repositório, sem dados de contato. As demais usam os arquivos originais.

As capturas das nove pranchas foram inspecionadas no conjunto. tools/album.py verificou as sete entradas, o gesto emulado em 390 px, teclado, troca de luz, duas preferências de movimento e leitura sem JavaScript. tools/check.py passou nas oito páginas, 51 destinos, sem erros. Um aviso intermitente de transição na exposição da capa reapareceu no teste separado de retorno. Inspecionar na revisão final.

## 04 · Entrelinhas

Nos percursos de leitura, uma linha sai do título e conduz a três pequenos finais. Em Gabi, a linha vira o ramo das cerejas. Em Carlos, leva aos grãos de café. Em Jackeline, encontra os arcos que já apareceram abaixo do retrato. O gesto acontece uma vez por abertura e o desenho existe inteiro sem JavaScript. Conferimos as três cenas em 390 e 1366 px e interrompemos o movimento durante o traço.

**Impressão.** O álbum também tem uma edição em papel. O botão no rodapé e o comando de impressão do navegador usam a mesma composição. Mesmo ao imprimir a partir de uma prancha intermediária, saem as nove em sequência, uma por página. Conferimos a paginação e a leitura no PDF A4 do Chromium. Outras impressoras e suas margens físicas ainda precisam ser verificadas.

**Transições.** Na R20 e na R21, o Chromium às vezes cancelava a transição entre a capa e o estudo durante testes de navegação rápida. A declaração de participação na transição passou para o início dos oito HTMLs, sob a preferência de movimento normal. Duas rodadas de teste com essa alteração isolada e a revisão integrada passaram. O efeito é progressivo. O visitante mantém links comuns em navegadores sem suporte.

**Movimento reduzido.** Em uma troca de preferência seguida de rolagem imediata, a pilha de capas pôde permanecer conectada. A rotina de alinhamento agora também confere a preferência antes de mover as capas. Se o visitante ativou movimento reduzido, ela devolve cada obra ao seu lugar. O teste em tools/motion.py verifica o estado final das três obras e o retorno ao modo animado. O ensaio de dez trocas seguidas de rolagem em 1366 px mostrou a pilha desmontada nas dez verificações. A arte da flor continua intacta.

**Escopo das verificações.** O conjunto local cobriu oito páginas, 51 destinos internos, dois temas, teclado, toque emulado, zoom de texto, modo sem JavaScript, regras selecionadas do axe-core, o roteiro de contato com envio interceptado e a alternativa da flor sem Canvas. As duas gravações são demonstrações do percurso, com movimento normal em 1280 × 850 e reduzido em 390 × 844, feitas antes do ajuste de impressão e do reforço na troca de preferência. A exportação completa passou de 675.936 para 755.780 bytes sem compressão. A contagem inclui os arquivos do álbum, acessados quando se abre a página. Os vídeos e o caderno de revisão ficam fora da exportação.

**A conferir.** Uso em aparelhos físicos, leitura por tecnologia assistiva, impressão em papel e avaliação do percurso por visitantes. Nenhum envio real pelo WhatsApp. A produção permanece na R15 com noindex. A referência anterior está na branch preview/r20-internas.
