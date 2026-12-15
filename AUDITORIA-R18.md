# Caderno visual · 15/12/2026

Revisão especializada em cinco rodadas sobre a R17 (8060dc1), com a R15 como referência histórica. A [memória](CONTEXT.md) reúne os endereços protegidos de cada etapa. Cada prévia é independente. Em cada uma, a rota /caderno.html reúne as evidências de revisão e a raiz abre o site correspondente. O material de revisão fica fora do pacote público.

## 01 · Primeira leitura

Comparamos os 25 arquivos exportados com o pacote da R17 já verificado na Vercel. Chromium 156, 390 × 844 com toque emulado e 1366 × 840, DPR 1, tema claro e escuro, movimento reduzido, fontes prontas. As 28 vistas integrais do caderno aguardam a decodificação das imagens, inclusive as que normalmente entram sob demanda. Separadamente, abrimos menus, índice, detalhes de serviços e formação, três diálogos e o erro de objetivo vazio.

- **Capa, hipótese.** Em 390 px, o manifesto ocupa três linhas a 44,7 px e a oferta uma a 16,6 px. Em 1366 px, 87,2 e 22,9 px. Testar peso e contraste da oferta mantendo a composição e a flor.
- **Estudos, hipótese.** O primeiro atalho em todos é externo. Em Gabi, ele surge a 375 px do topo no celular e 577 px no computador. A relação entre a foto e o ensino vem depois da ficha. Testar uma entrada para o raciocínio do projeto e aproximar a legenda da decisão. Manter as outras obras como controle.
- **Ritmo, manter.** Em 390 px, os três títulos têm 54,6 px. Carlos ocupa uma linha e os demais duas. A diferença acompanha o conteúdo, sem corte. Em 1366 px os três ocupam duas.
- **Acesso, manter.** Serviços já oferece proposta e retorno ao acervo. Em Contato os canais precedem o selo no celular. O atalho para o rascunho permite pular a gravura.

Não houve sessão com participantes. Os efeitos em compreensão e conversão permanecem hipóteses.

## 02 · Jornadas

**P1 · Perda do modo no retorno.** Abrir /index.html#projetos, escolher Índice, centralizar Carlos, abrir o estudo e voltar pelo navegador no Chromium local. Em 390 × 844, a posição vertical do link mudou de 399 para 1423 px. Em 1366 × 844, de 410 para 1248 px. A Exposição substituiu o Índice e Gabi ficou em destaque. A abertura pela Exposição manteve a posição nas duas telas. Aceite para a correção na etapa 04, preservar modo e obra, inclusive pelo teclado.

**P2 · Rodapé sem referência à obra.** O link Projetos no estudo de Carlos leva sempre ao início da coleção. Testar uma volta específica a Carlos com o modo de origem. O menu geral continua oferecendo acesso ao início da coleção.

**Preservar.** A primeira aba do método permaneceu na coordenada vertical 400 no celular e 385 no computador ao selecionar as cinco em sequência. Escape na foto devolveu foco a Ampliar. Gabi → Serviços → Sites → Contato selecionou Sites nas duas larguras, sem envio. O que as pessoas entendem do trabalho de autoria continua como pergunta de pesquisa.

## 03 · Direção de arte em avaliação

Referências consultadas em 15/12/2026. A leitura do conteúdo público sustenta a análise de estrutura e de linguagem. Não medimos fluidez ou usabilidade desses sites.

| Fonte | Recurso observado | Tradução e limite |
| --- | --- | --- |
| [The Metropolitan Museum of Art · Wheat Field with Cypresses, Vincent van Gogh](https://www.metmuseum.org/art/collection/search/436535) | Identificação da obra seguida de uma pista para ver o tratamento da pintura. | Orientar o olhar para o creme e as frutas sem imitar uma ficha de museu. |
| [Charlotte Rutledge · Classic Birthday Cake, King Arthur Baking](https://www.kingarthurbaking.com/recipes/classic-birthday-cake-recipe) | O preparo remete a uma demonstração de técnicas de montagem. | Ligar a imagem à decisão de estruturar a galeria. Evitar instruções culinárias ou atribuição de uma receita específica. |
| [Pentagram · Mastercard](https://www.pentagram.com/work/mastercard) | Uma legenda explica uma escolha sobre a cor no contexto da aplicação. | Experimentar o mínimo de texto capaz de comunicar a função da galeria. Não reutilizar identidade ou imagens. |

A referência do caso vem da R15. O estudo A muda apenas a legenda. O B começa com uma pergunta de aula, transfere a foto para perto do título no celular, desenha duas cerejas em SVG e liga o contexto à decisão correspondente. A fotografia original segue inteira. No recorte de 390 × 844, o B mostra foto completa e legenda. A solução A exige menos manutenção, mas deixa a legenda depois da primeira tela do trecho. Para a próxima prévia, testar B somente em Gabi. Verificar a ordem de foco quando foto e texto mudam de posição.

Na capa comparamos a R17 e uma oferta com peso 620 na cor do texto principal, mantendo a flor aprovada. Em ambas as comparações usamos enquadramentos de 390 × 844 e 1366 × 840 com movimento reduzido. Manter o peso em avaliação e testar 320 px. A rodada seguinte é uma candidata isolada. Heuller ainda pode manter a referência ou preferir A.

## 04 · Integração isolada

- **Gabi.** Estudo B. A pergunta, a foto e o parágrafo entram nessa ordem no HTML, para que a sequência de teclado acompanhe a leitura em tela pequena. Abertura com ação interna “Ler o estudo” e link externo secundário. Em Sobre, a ação de Criação digital leva ao exemplo do acervo de Gabriela. As outras duas páginas de projeto preservam a apresentação. Não alteramos a flor.
- **Retorno.** O modo Índice é representado na URL. A obra escolhida fica no histórico da própria entrada. Após a restauração da rolagem pelo navegador, a interface devolve foco ao link. O rodapé de cada caso aponta para sua obra e reconhece a vinda pelo Índice. A navegação principal ainda abre o conjunto. Sem script, os links mantêm destinos locais.
- **Foto.** Ao abrir pela imagem, o botão Ampliar recebe foco antes do diálogo nativo. Isso permite a devolução nativa e evita uma segunda mudança de foco caso o leitor use Tab logo após Escape.
- **Teste.** Em tools/visual.py o retorno do navegador e o do rodapé mantiveram o modo e Carlos visível e em foco nos dois tamanhos e modos. Em Gabi, a sequência Ler o estudo → Ampliar → Escape → Tab → Como organizei a galeria levou à decisão. Conferimos as sete páginas em 13 larguras e a pilha em torno de 900 × 540.
- **Para 05.** Com barra de rolagem clássica e espaçamento de leitura ampliado, a largura do documento na capa atingiu 328 px para 305 px úteis em 320, e 399 px para 375 úteis em 390. Corrigir a origem no título e repetir.
