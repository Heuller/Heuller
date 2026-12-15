# R19 · Duas formas de contar um projeto

Rodada de 15/12/2026 sobre a [R18](AUDITORIA-R18.md), em prévias protegidas. Os cadernos e as imagens ficam fora da exportação pública. Ver [memória e endereços de avaliação](CONTEXT.md).

## 01 · Leitura inicial

Os 25 arquivos da exportação coincidem com a candidata anterior. Chromium 156 em 390 × 844 com toque emulado e 1366 × 840, temas claro e escuro e movimento reduzido. O caderno inclui as oito capturas do trecho editorial com o topo alinhado.

Em 1366 px, as duas páginas usam títulos de duas linhas e reservam 608 px de largura para cada imagem. No celular, a captura de Carlos começa 431 px depois do início do trecho. A de Jackeline começa 458 px depois. A distinção entre os dois projetos depende muito das imagens. Hipótese de edição, dar à escolha de percursos de Carlos e à pausa na leitura de Jackeline uma forma própria.

## 02 · Percurso

Nos dois estudos o primeiro link do conteúdo é externo. Em 390 px, ele surge a 320 px do topo em Carlos e 402 px em Jackeline. No computador, a 611 px nos dois. Isso pode tirar o visitante da página antes de ele conhecer a autoria de Heuller. Experimentar uma ação local explícita. Não há dados de abandono nem testes com participantes.

Abrimos os registros por teclado em cada tela. Em 390 px, ambos aparecem inteiros no diálogo e oferecem tamanho original. Em 1366 px, Carlos já está em escala natural de 720 px e o controle de zoom fica oculto. Jackeline permite alternar entre a escala ajustada e os 1427 px originais. Escape devolveu o foco nas quatro situações. Preservar a proporção, o arquivo, a alternativa textual e o botão Ampliar.

## 03 · Estudos de direção

O caderno põe a R18 e as propostas no mesmo enquadramento. A alternativa mais simples, manter o desenho e acrescentar apenas a entrada local de leitura, continua possível. Ela resolve o acesso ao estudo, mas deixa o exemplo de Carlos e o ritmo da leitura de Jackeline para o texto explicar sozinho.

**Cartaz.** A tipografia da própria página de Carlos orientou a escolha da Anton para o título do trecho. A gravura de três bebidas foi desenhada para esta abertura. Dois controles de seleção exclusiva alternam situações hipotéticas de contratação. A apresentação abre em 390 px com a captura a 176 px do começo do trecho. A largura em 1366 px passou de 608 para 627 px.

**Pausa.** A Instrument Serif aparece em duas vozes, romana e itálica. A imagem de Jackeline passou de 608 para 1065 px no computador e subiu para 180 px do início do trecho no celular. O desenho de arcos marca a passagem para a leitura. Não cobre a imagem, que permanece inteira e sem recompressão.

**Repertório consultado em 15/12/2026.** A descrição da [identidade do Public Theater, Paula Scher e Pentagram](https://www.pentagram.com/work/the-public-theater) explica o uso do peso tipográfico como voz do cartaz. Em [Wheat Field with Cypresses, The Met](https://www.metmuseum.org/art/collection/search/436535), a identificação da obra e o comentário sobre como olhar a pintura sugeriram separar registro e leitura. Usamos os conteúdos públicos como referência, sem reproduzir peças ou inferir comportamento de visitantes. Os registros autorizados dos próprios projetos foram a principal referência de composição. Conferimos as famílias nos repositórios da [Anton](https://github.com/googlefonts/AntonFont) e da [Instrument Serif](https://github.com/Instrument/instrument-serif) e o comportamento de teclado no [WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/radio/).

## 04 · Integração na candidata

- Os dois HTMLs carregam estudos.css. O menu, o rodapé e a ampliação continuam compartilhados. As ações de abertura usam a mesma composição de Gabi. O arquivo inside.js reproduz a impressão dos copos em sequência e o traço dos arcos no primeiro encontro com a gravura. O desenho final existe sem script e a preferência por movimento reduzido interrompe as animações.
- Carlos usa duas opções nativas dentro de um grupo com pergunta. O exemplo muda na própria página sem navegação, gravação ou envio. As duas descrições ocupam o mesmo espaço de grade. A opção não selecionada fica fora da leitura. Jackeline mantém o retrato e o texto acessíveis durante todo o efeito.
- Arquivos locais do Fontsource, pacotes @fontsource/anton e @fontsource/instrument-serif, versão 5.3.1, alfabeto latino, peso 400. As licenças SIL OFL 1.1 acompanham as famílias. Carlos solicita 18.612 bytes de fonte adicional e Jackeline 43.160 bytes entre romana e itálica. Sem nova biblioteca de execução. As capturas autorizadas seguem fora do Git.
- tools/studies.py passou em 390 e 1366 px com e sem JavaScript. No segundo cenário também bloqueamos as fontes. Foram verificados os dois sentidos de escolha, os destinos, os desenhos em movimento, a mudança para movimento reduzido e o tema escuro com as regras selecionadas do axe-core. O ensaio revelou uma repetição visual de arcos entre a pausa e a seção seguinte de Jackeline. Avaliar uma gravura botânica para a segunda seção.
