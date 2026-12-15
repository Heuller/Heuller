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

## 05 · Revisão integrada

### Resultado por prioridade

| Prioridade | Verificação | Resultado e recomendação |
| --- | --- | --- |
| P1 | Abrir Carlos em cada modo e voltar | Corrigido. O link recupera o foco, o modo permanece e a obra está na tela. A volta pelo rodapé também passou. Manter a correção independentemente do estudo de arte. |
| P1 | Navegação rápida com teclado em Gabi | A rolagem suave chegou a parar com o título de destino fora da tela mesmo com a URL correta. Agora, com foco de teclado visível, a navegação usa a rolagem imediata do navegador. Oito repetições de leitura, Tab, abertura, Escape, Tab e Enter chegaram ao título a 152 px do topo em 1366 × 844. |
| P2 | Ler a capa com espaçamento ampliado | Corrigido. Permitimos a quebra de linha no título, inclusive uma separação opcional em “conhecimento”. A coluna móvel pode encolher e a largura do menu respeita a barra de rolagem. |
| P2 | Passar da formação ao trabalho | Em Sobre, “Criação digital” aponta para a organização do acervo de Gabriela. O índice geral segue disponível no encerramento. Avaliar se o exemplo direto ajuda o leitor. |
| Direção | Identificar uma escolha de Heuller | Recomendo testar B com leitores. O vínculo entre foto e decisão editorial é específico desta obra. O custo é uma gravura em SVG e regras locais de composição, sem nova dependência. A alternativa A tem manutenção menor. Não estender o desenho aos outros estudos antes da revisão. |

### Ensaios e limites

- Chromium 156 em Linux. Sete páginas em 13 larguras de 320 a 1440 px, inclusive 760/761. Pilha em 899 × 540, 900 × 539, 900 × 540, 901 × 541 e 844 × 390. Com barra de rolagem clássica, repetimos em cinco larguras com fonte raiz a 200% e, separadamente, espaçamento de letras 0,12 em, palavras 0,16 em, linha 1,5 e margem de parágrafo 2 em. Sem transbordamento horizontal do documento no ensaio final.
- Na capa, contrastes calculados em sRGB sobre o papel. Texto principal 16,16 para 1 no claro e 16,32 no escuro. Azul 5,30 e 8,21. Secundário 7,25 e 10,47. Conferência com axe-core nas regras selecionadas das páginas e estados, 37 destinos internos, alternância de tema, menu, diálogo e roteiro. Envio externo interceptado.
- Falha simultânea da fonte, SVGs e JavaScript em 320, 390, 768 e 1366 px. O percurso pelo teclado manteve os links dos projetos, a fotografia, a decisão de galeria e os dois canais. A gravura depende da disponibilidade do arquivo. Testamos ainda um título longo fictício em cópia local.
- Os dois vídeos do caderno registram o mesmo percurso em Chromium a 1120 × 720, incluindo a inversão da rolagem. Sem áudio. Captura via CDP com tempos do navegador, saída MP4 a 30 quadros por segundo. O teste de movimento também verifica o repouso da pilha, troca da preferência em execução, toque e teclado na flor e contingência sem Canvas. As gravações foram feitas antes do último ajuste exclusivo da rolagem com foco de teclado.
- Durante repetições automatizadas muito rápidas, Chromium comunicou cancelamentos intermitentes de transições entre documentos. Nas visitas completas com espera pela transição, o teste final passou. Cancelamento por navegação concorrente continua como ponto de observação. Uma confirmação visual em navegador autenticado da Vercel está pendente. A comparação das prévias remotas é feita pelos arquivos via API.

### Desempenho em laboratório

Três carregamentos frios por página e versão, alternando R17 e R18. Servidor HTTP local, Chromium emulado a 390 × 844, DPR 2, latência de 100 ms, 200 kB/s de download e 90 kB/s de upload, sem limitação de CPU. Observação da carga inicial até 720 ms após fontes prontas. Medianas arredondadas. A medição precedeu o ajuste exclusivo de teclado.

| Página | LCP R17 | LCP R18 | CLS inicial nas duas |
| --- | ---: | ---: | ---: |
| Capa | 596 ms | 596 ms | 0,005 |
| Gabi | 532 ms | 532 ms | 0 |
| Contato | 560 ms | 536 ms | 0 |

A variação é pequena para atribuir ganho à mudança. Não há estimativa de INP ou percentil de campo. Testes físicos em iPhone/Safari, Android/Chrome, leitor de tela, zoom real e sessões com participantes continuam em aberto. Também falta a confirmação de recebimento de uma mensagem autorizada. O aceite visual, a publicação e a indexação são decisões distintas de Heuller.
