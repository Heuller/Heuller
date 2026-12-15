# R20 · Prática, serviços e correspondência

Candidata em revisão. Base R19 c26f02f5da16ede0bddb3911ef63502435e1bf24, 31 arquivos idênticos aos do portfólio da quinta prévia, conferidos localmente. [Endereços por etapa](CONTEXT.md) e [plano visual](PLANO-VISUAL.md). Produção R15 preservada.

**Direção.** Mostrar como Heuller organiza uma pesquisa, uma entrega e uma conversa. Três qualidades desejadas são precisão, calor e ritmo. Evitar a grade de credenciais, a animação decorativa contínua e a repetição de uma mesma composição. Manter as gravuras de abertura, os atalhos, as informações profissionais, a flor e os estudos. Intervir nos pontos em que o visitante precisa entender ou escolher algo.

## 01 · Sobre

Capturas da R19 em 390 × 844 e 1366 × 850. Depois de Intervalo, o texto sobre como organizar uma receita ficava no segundo parágrafo de “Do acervo à interface”. A relação com Gabi só aparecia na seção seguinte. A versão anterior é mais curta. A proposta dá espaço à pergunta sobre a receita e à relação com o trabalho que a exemplifica.

Em sobre.html, a abertura de #pratica usa a estrutura de um ensaio ilustrado. Uma laranja em corte, desenhada em SVG, mostra um mesmo fruto por fora e por dentro. O verde profundo, o creme e o laranja se limitam a esse trecho. O título combina DM Sans e a itálica local de Instrument Serif. Em inside.js, o corte gira por 1,25 s e a flor se abre por 1,75 s uma vez, no campo de leitura. A imagem já está completa com movimento reduzido e sem JS. O primeiro link chega à fotografia de Gabi, o de Criação digital leva à decisão sobre a técnica.

O trecho aumentou a página em 428 px no celular. Em troca, a pessoa pode seguir para o exemplo antes de ler a trajetória. Checagem local em 12 larguras entre 320 e 1440 px, observação da animação, link por teclado e regras selecionadas do axe-core em dois temas a 390 e 1366 px. Na primeira captura, a seta tipográfica não tinha glifo. A versão enviada usa o traço vetorial da navegação.

## 02 · Serviços

Na R19, as seis áreas fechadas mostravam número e nome. Para distinguir uma entrega de outra era necessário abrir cada linha. Na candidata, seis gravuras retomam o azul e o vermelho de Camadas. O cursor se aproxima da tela e a estrela gira quando os detalhes se abrem. A linha de exemplo permanece visível e os controles nativos permitem manter várias áreas abertas. O método e a proposta conservam o espaçamento aprovado.

A consulta ao [GOV.UK Design System, Accordion](https://design-system.service.gov.uk/components/accordion/) em 15/12/2026 orientou a escolha de quais informações deixar visíveis. Mantivemos details e summary sem persistir escolhas. Os exemplos ocupam mais espaço. Em 390 px, com todas as áreas fechadas, a abertura do método passou de 1501 para 1990 px a partir do topo. O atalho Método continua na abertura. Verificar em uso se a comparação ganha clareza suficiente para justificar esse espaço.

Corrigida a quebra no meio de “complementares” observada em 1366 px. Testamos o primeiro grupo aberto, temas, dimensões e regras do axe-core, os seis atalhos da capa, teclado, múltiplas áreas e navegação sem JavaScript. Os arquivos específicos são servicos.html e oficina.css.

## 03 · Contato

A primeira ação da R19 usava o mesmo peso do Instagram e o roteiro terminava em um formulário branco. Agora o canal principal tem uma faixa de cor própria. O início do link permaneceu a 374 px do topo em 390 px e a 575 px em 1366 px. A gravura Correio foi preservada. As listras da folha retomam o correio aéreo e o papel aparece mais alto no envelope quando a pessoa revisa o texto. A animação reversível de 750 ms reage à mudança de estado, sem indicar envio. Em movimento reduzido, a mudança é imediata. A versão escura preserva o contraste entre a folha e a mesa.

Mantidos os dois canais sem script, a seleção por área e os avisos junto aos campos, com base nas orientações de [notificações de formulário da WAI](https://www.w3.org/WAI/tutorials/forms/notifications/) consultadas em 15/12/2026. O roteiro permanece opcional, inteiramente local até a ação da pessoa. Contato não grava o texto no histórico de navegação. O arquivo de configuração dos canais permanece fora do Git.

tools/contact.py passou em 390 e 1280 px, com simulações de cópia, falha de cópia, restauração e abertura do aplicativo interceptada. tools/practice.py percorreu as três páginas em 390 e 1366 px e verificou a interrupção das animações. Capturas da revisão em 320, 390 e 1366 px, nos dois temas. Sem mensagem real.

## 04 · Revisão integrada

O caderno da quarta prévia compara três trechos em 390 e 1366 px, antes e depois. As doze capturas e os dois vídeos ficam fora da exportação padrão. Os arquivos de vídeo foram decodificados com FFmpeg, reproduzidos em Chromium e conferidos por amostragem. As gravações usam o mesmo roteiro e uma mensagem fictícia. O comparador foi exercitado nas doze combinações em janelas de 320 e 1366 px.

O pacote completo do portfólio passou de 658.870 para 675.936 bytes sem compressão, com duas folhas de estilo novas. Sobre reutiliza uma fonte já distribuída com a R19 e pode solicitá-la na primeira visita. O tamanho do pacote não mede a velocidade de carregamento. A capa, os três estudos, a flor, os canais e os originais estão preservados. A exportação simples, sem os registros nem os canais, contém 30 arquivos.

A verificação local passou pelas sete páginas, 41 destinos, menus, retornos, temas, suporte sem JS, controle de movimento, roteiro de contato, estudos e flor com alternativa sem Canvas. Regras automatizadas de acessibilidade não cobrem toda a experiência. Faltam uso em telefone físico, leitor de tela e avaliação com visitantes. O envio real não foi testado.

Em navegação rápida automatizada pela exposição, o Chromium voltou a emitir “ViewTransition opt-in disabled” em parte das execuções. A instrumentação mostrou que pagereveal às vezes ocorre depois de pageshow. O teste agora aguarda o evento de exibição e o fim da transição, quando disponíveis, antes da próxima ação. Não mudamos as transições do site nem filtramos erros do navegador. Verificar a navegação rápida em aparelho físico.

Para retomar, consultar a última entrada da [memória](CONTEXT.md) e os testes do [README](README.md). A referência anterior continua na branch preview/r19-estudos. Esta rodada não altera a produção e pode ser descartada sem reversão no domínio público.
