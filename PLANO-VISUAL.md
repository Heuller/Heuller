# Plano de auditoria e enriquecimento visual

**Heuller Richard · Proposta de trabalho · 14/12/2026**

[Portfólio em produção](https://heuller-iota.vercel.app/) · [Plano geral](ROADMAP.md) · [Direção visual](DESIGN.md) · [Auditoria anterior](AUDITORIA-R14.md) · [Versão de referência](HANDOFF.md)

**Pergunta central.** O visitante consegue reconhecer a mão de Heuller no modo como as ideias se organizam, entender uma escolha de projeto e encontrar o próximo passo?

O [plano geral](ROADMAP.md) define o que construir. Este plano acompanha a qualidade visual e a experiência de cada entrega. A primeira rodada avalia a R15 e orienta Contato, que continua sendo a próxima funcionalidade. Os experimentos abaixo são propostas para avaliação. Nenhum redesenho ou deploy foi feito nesta rodada.

## 1. O que preservar e o que investigar

**Direção.** Fazer o visitante experimentar o olhar de um bibliotecário que cria para a web. A composição deve ajudá-lo a descobrir relações entre trabalhos, perceber escolhas e decidir onde aprofundar a leitura.

| Procurar | Evitar | Pergunta de revisão |
|---|---|---|
| Curadoria intelectual | Numeração e etiquetas decorativas | O índice ajuda a encontrar algo específico? |
| Expressão gráfica autoral | Seções intercambiáveis com qualquer site de produto | Ao esconder o nome, que detalhe ainda remete a este trabalho? |
| Movimento com intenção | Efeitos simultâneos que disputam a leitura | O gesto mostra uma relação, explica uma mudança ou dá resposta ao toque? |

Preservar a flor original, o manifesto, a relação entre DM Sans, azul e papel claro, o tema escuro, as gravuras e os modos Exposição e Índice. Respeitar a proporção das imagens e a distinção entre foto, captura e ilustração. Não reabrir a identidade aprovada a cada rodada.

**Regra de edição.** Toda proposta disputa espaço com a opção de manter a R15 e com uma alternativa mais simples. Antes de acrescentar, experimentar retirar um ornamento, encurtar um trecho ou mudar a escala. Um cartão, uma linha, um degradê ou um índice só entra na crítica quando sua função ou seu efeito na experiência puder ser explicado. Aparência não comprova uso de IA.

## 2. Ponto de partida verificável

Referência de produção [226fff7](https://github.com/Heuller/Heuller/commit/226fff7be68caed1b1ad14d233ba70d3ac0226f7). Os 22 arquivos públicos conferiram com [o manifesto](RELEASE-R15.sha256). Amostra nas seis páginas em Chromium 156, 390 × 844 com toque emulado e 1366 × 840, DPR 1, tema claro e movimento reduzido. Capturas abertas para leitura e amostragem de estilos com fontes carregadas. O movimento normal, o tema escuro, as sessões com participantes e os aparelhos físicos ficam para a auditoria completa.

| Observação desta amostra | Hipótese a testar | Como decidir |
|---|---|---|
| Na capa, o manifesto ocupa três linhas em ambos os tamanhos. A gravura passa da direita para baixo da oferta no celular. | A frase pode ser mais memorável que o serviço oferecido. | Após exposição breve, perguntar o que Heuller faz e onde a pessoa começaria. Comparar a R15 com uma única mudança de ênfase na oferta. |
| Os três casos mostram “Visitar site publicado” antes da primeira explicação detalhada e repetem quatro decisões na mesma estrutura. | O atalho externo pode competir com a leitura sobre a autoria. A repetição pode facilitar a comparação ou reduzir a distinção. | Pedir duas tarefas separadas, explicar uma decisão de Heuller e visitar o trabalho publicado. Comparar orientação, retornos e clareza. |
| Em 390 px, Carlos Braghin ocupa uma linha e os outros nomes ocupam duas, com o mesmo tamanho computado de 54,6 px. | A quebra natural altera a posição da imagem. Isso só vira problema se perder contexto, cortar texto ou deslocar uma ação durante o carregamento. | Verificar larguras vizinhas, fonte lenta e texto ampliado. Manter a variação quando a leitura for boa. |
| No celular, a última ação em “Projetos sob medida” leva a projetos. A seção ganhou respiro na R15. | A futura entrada de Contato pode ficar difícil de distinguir da continuação da visita. | Comparar duas intenções, pedir uma proposta e continuar explorando. Preservar os 64 px mínimos do encerramento definidos na R15. |

## 3. Ordem de execução

Cada rodada termina com uma decisão documentada. O esforço começa pelo percurso que pode afetar uma contratação. Os testes de acessibilidade acompanham todas as etapas.

| Rodada | Trabalho e evidência | Critério para avançar |
|---|---|---|
| 01 · Ler a versão atual | Fixar versão e conteúdo. Capturar as seis páginas, temas, estados e rotas de entrada. Registrar o que funciona, barreiras e dúvidas. | Cada achado tem local, tarefa, evidência ou hipótese marcada e forma de repetir. |
| 02 · Observar as jornadas | Comparar exploração livre e busca dirigida. Observar se a pessoa distingue projeto, site externo, serviço e próximo passo. | Separar bloqueios de preferências estéticas. Ordenar por impacto e alcance. |
| 03 · Explorar direção de arte | Para uma questão por vez, reunir referências reais de acervos, publicações e portfólios. Registrar autor, endereço, data, mecanismo, limite e uso original proposto. Apresentar a R15 e até dois estudos comparáveis em celular e desktop. | Heuller escolhe manter, simplificar ou aprofundar. Uma escolha pode encerrar a investigação sem mudança. |
| 04 · Traduzir em interface | Após autorização, prototipar primeiro o trecho mais arriscado em ambiente isolado. Mapear composição, componente, estilos, semântica, estados e alternativas sem efeitos. | Código e proposta aprovada comparados nos mesmos tamanhos. Explicar desvios deliberados. |
| 05 · Testar e decidir | Repetir jornadas, capturar movimento, revisar contraste, desempenho e estabilidade. Entregar comparativos e pendências. | Sem bloqueio grave ou impedimento relevante no percurso alterado. Registrar aceite, revisão ou descarte. Publicação depende de decisão específica. |

**Quem faz o quê.** Ateliê Web organiza evidências, variantes, implementação autorizada e testes. Heuller decide direção, materiais e publicação. Para validar compreensão, propor uma rodada formativa com 3 a 5 profissionais ou responsáveis por marcas autorais, mediante consentimento. Alternar a ordem das variantes. Anotar primeira escolha, hesitações, conclusão sem ajuda e explicação com palavras próprias. Sem participantes, registrar apenas avaliação especializada. Uma amostra pequena orienta edição, sem estimar conversão.

## 4. Ensaios por página

### Capa e exposição · [Início](https://heuller-iota.vercel.app/)

- **Primeiro olhar.** Comparar a oferta atual com uma versão de maior presença tipográfica, mantendo a flor intacta. Observar a abertura antes, durante e depois da animação. O texto e “Ver projetos” devem funcionar desde o início.
- **Dois modos de visita.** Encontrar Carlos pelo Índice, abrir seu caso e voltar. Repetir pela Exposição, inverter a rolagem durante a troca e testar foco. Título, gravura, link e posição de retorno devem se referir à mesma obra.
- **Método.** Alternar as cinco perguntas em tela estreita. Verificar seleção, ordem, leitura da resposta mais longa e transição para Sobre. Evitar que a mudança de altura tire o controle debaixo do dedo.

### Estudos · Uma experiência editorial por trabalho

Manter uma navegação comum entre os projetos. Na primeira rodada, ensaiar **apenas Gabi**. Levar o aprendizado aos outros dois quando o ganho estiver claro.

| Projeto | Experimento visual | Prova de valor |
|---|---|---|
| [Um Gole de Gabi](https://heuller-iota.vercel.app/gabi.html) | Aproximar a fotografia da decisão sobre ensino. Testar uma legenda curta que explique como a imagem dá acesso ao repertório de técnicas. | A pessoa consegue explicar a passagem de vitrine para ensino e distingue a foto de uma tela do site. |
| [Carlos Braghin](https://heuller-iota.vercel.app/braghin.html) | Colocar a captura junto dos dois caminhos de entrada, por serviço e por especialidade. Experimentar a escala de um cartaz no título e uma legenda menor. | Quem organiza um evento identifica como a estrutura orienta a escolha. A captura continua legível e ampliável. |
| [Jackeline Alves](https://heuller-iota.vercel.app/jackeline.html) | Testar uma pausa entre a captura integral e o texto sobre escuta. Comparar a entrada estática com o traço dos arcos em movimento. | A pausa favorece leitura, sem atrasar o acesso à imagem ou competir com o retrato. Manter o original sem recorte ou recompressão. |

**Pergunta de controle.** Se a paleta e o nome forem ocultados, a relação entre imagem, texto e decisão ainda revela algo específico daquele projeto? Não reduzir diferenças a uma troca de cor.

### [Serviços](https://heuller-iota.vercel.app/servicos.html) e [Sobre](https://heuller-iota.vercel.app/sobre.html)

- **Serviços.** Entrar por uma área da capa, abrir outra, comparar escopo e encontrar um exemplo. Revisar a clareza do sinal de expansão, a hierarquia entre descrição e entrega e a passagem do azul para a proposta. A gravura Camadas deve apoiar a abertura e deixar a escolha acessível.
- **Sobre.** Encontrar a ligação entre Biblioteconomia, gastronomia e interfaces. Testar uma remissão curta de uma experiência ao trabalho correspondente contra a versão atual. Manter apenas vínculos comprovados. Preservar Intervalo e a leitura da trajetória sem transformá-la em grade de credenciais.

### Extensão às páginas futuras

| Quando | Hipótese de composição | Estados a desenhar e testar |
|---|---|---|
| Contato, agora no plano geral | Uma entrada direta e um roteiro opcional com aparência de correspondência editorial. O canal escolhido por Heuller deve ser fácil de localizar. | Vazio, edição, erro, texto longo, revisão, cópia, aplicativo indisponível, retorno. Distinguir mensagem preparada de mensagem entregue. |
| Atlas, com acervo real | Usar o índice da exposição para orientar a entrada. Fazer relações entre assuntos aparecerem perto das obras. | Filtros, seleção, ausência de resultados, limpar, vínculo entre entradas, retorno com contexto. |
| Laboratório, com experimento funcional | Usar Floração para mostrar como uma escolha altera uma pétala. Dar espaço à obra e aproximar o controle do efeito. | Instrução, toque, teclado, pausa, reinício, redução de movimento e alternativa estática. |

## 5. Revisão técnica da experiência

**Mapa de implementação.** Trabalhar a partir de HTML, CSS, JavaScript, SVG e Canvas existentes. Para cada mudança, comparar regra declarada, valor computado e resultado percebido. Usar [DESIGN.md](DESIGN.md) para registrar apenas padrões aprovados.

| Área | Onde conferir | Verificação |
|---|---|---|
| Tipografia, cores, largura de leitura e ritmo | [style.css](site/style.css) e [inside.css](site/inside.css) | Medir corpo, título, legenda, contorno, espaçamento e largura útil em ambos os temas. Verificar fonte carregada, substituta e mudança de linha. |
| Menu, tema e links | [ui.js](site/ui.js) e cabeçalhos das seis páginas | Conferir foco, ordem, Escape, retorno e indicação de página. A informação essencial fica disponível sem hover. |
| Flor, exposição, livro e perguntas | [flor.js](site/flor.js), [exposicao.js](site/exposicao.js) e [index.html](site/index.html) | Comparar início, meio, fim, interrupção e repetição. Verificar o modo alternativo da pilha em 900 × 540 e nas dimensões imediatamente inferiores. |
| Detalhes, gravuras e ampliação | [inside.js](site/inside.js) e páginas internas | Conferir links profundos, abrir e fechar, foco devolvido, zoom da imagem, tema e saída do diálogo. |

### Matriz mínima por alteração

- **Redistribuição.** Cobrir 320, 360, 375, 390, 412, 768, 1024, 1280 e 1440 px, mais os limites relevantes, como 760/761 px. Incluir paisagem baixa, barra de rolagem clássica e telas de diferentes densidades. Conferir largura visível e do documento, cortes, linhas órfãs e sobreposição.
- **Acessibilidade.** Mirar WCAG 2.2 AA. Contraste de texto comum de pelo menos 4,5 para 1, texto grande e elementos não textuais essenciais de 3 para 1, conforme as exceções aplicáveis. Verificar alvos de 24 × 24 px CSS ou alternativa prevista no critério, preferindo 44 px em ações frequentes. Conferir foco visível, uso sem cor, leitor de tela, texto a 200%, espaçamento ampliado e refluxo a 320 px CSS. Testar zoom real separadamente.
- **Movimento.** Registrar em vídeo normal e com redução de movimento. Procurar saltos, tremor, animação remanescente e desencontro entre texto e imagem. Testar rolagem rápida, retorno, troca de aba e preferência alterada durante o gesto. Uma captura estática não comprova fluidez.
- **Resiliência.** Testar imagens e fontes lentas, falha de SVG, JavaScript indisponível e nomes extensos em cópia local. Verificar dimensões reservadas, legibilidade e acesso aos destinos. Comparar carregamento e interação antes e depois sob condições equivalentes. Investigar regressões com o perfil do navegador.
- **Dispositivos e ferramentas.** Reaproveitar [check.py](tools/check.py), [internals.py](tools/internals.py) e [motion.py](tools/motion.py) como ponto de partida. Conferir os fluxos críticos também em Safari/iPhone e Chrome/Android físicos quando disponíveis. Separar testes automatizados, inspeção humana e medições de campo. Seguir as metas do [plano geral](ROADMAP.md).

## 6. Registro, prioridade e encerramento

**Ficha de achado para copiar**

> Identificador e prioridade · Tarefa e rota · Versão, tela, tema e estado · O que funciona · Observação reproduzível e evidência · Hipótese e consequência · Manter, simplificar ou experimentar · Critério de aceite · Responsável e dependências · Resultado, data e decisão.

**Prioridade por impacto e alcance.** P0 interrompe uma jornada ou expõe informação. P1 traz impedimento relevante, como um diálogo que exclui usuários de teclado. P2 indica atrito localizado. P3 é acabamento. Um experimento de direção de arte permanece como hipótese até existir evidência de problema. Nenhuma média estética compensa uma barreira de acesso.

**Pacote de decisão.** Entregar comparação lado a lado com o mesmo conteúdo e enquadramento, registro em vídeo quando houver movimento, lista de achados por prioridade, limitações e recomendação com custo de manutenção. Manter a R15 se a alternativa apenas aumentar a complexidade. Se aprovada, documentar a regra e testar de novo nas páginas que a compartilham.

**Cadência.** Fazer uma revisão curta em cada entrega do plano geral e uma revisão integrada antes de abrir a indexação e ao concluir Atlas e Laboratório. Reabrir uma escolha quando surgirem novas evidências ou conteúdo que desafie o padrão.

---

Método aplicado do Ateliê Web · Coordenação, Auditoria UX/UI, Direção Criativa, Sistema de Design, Engenharia de Design, Engenharia Frontend e verificação em navegador. Referências técnicas para a execução · [WCAG 2.2](https://www.w3.org/TR/WCAG22/) e [padrões de interação WAI-ARIA](https://www.w3.org/WAI/ARIA/apg/).
