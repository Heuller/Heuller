# R23 · Maracujá

Revisão artística sobre 350e13e, a R22 recebida por Heuller em 15/12/2026. As 42 peças da exportação inicial conferem com a versão anterior. A flor da capa, o avião e os textos dos projetos permanecem. [Prévias e histórico](CONTEXT.md).

## 01 · Cinco perguntas, uma planta

Nas capturas da R22 a 390 e 1366 px, a pergunta recebia um sublinhado ao trocar de aba. O campo azul à direita do texto comportava uma segunda leitura. Considerei manter a página tipográfica e repetir os emblemas geométricos de Serviços. Escolhi desenhar uma planta que muda a cada pergunta. A forma de contar o processo aproxima o trabalho editorial da cozinha de Heuller.

Uma gravura por vez, com três qualidades da capa, a linha fina, a cor de impressão e os gestos breves. Evitar a troca automática, a repetição contínua e a disputa visual com a pergunta. Em Investigar, a raiz se estende. Em Organizar, a gavinha desenha a curva. Em Criar, a flor abre a coroa de filamentos. Em Construir, o fruto ganha peso. Em Verificar, um corte deixa as sementes à mostra.

Referência consultada em 15/12/2026, [Katherine Tyrrell, What is Botanical Art?](https://www.botanicalartandartists.com/what-is-botanical-art.html). A reunião de fases e cortes em uma prancha orientou a sequência. O desenho é uma interpretação autoral, com cores e proporções livres. A gravura em site/maracuja.svg contém a composição completa e os cinco fragmentos. Sem script, o site mostra a composição com as cinco perguntas. Sem movimento, a troca de estampa é imediata.

Conferi cada estado em Chromium com toque emulado a 390 px e teclado a 1366 px. As abas e a própria estampa permitem percorrer o método. A altura da seção permaneceu estável nas duas larguras. tools/method.py verifica também o retorno à primeira pergunta, a interrupção e a leitura sem JavaScript.

## 02 · Olhar de perto

A décima prancha aproxima a coroa violeta do maracujá e a disposição das sementes na polpa. A última página leva ao método e a próxima virada retorna à Floração. As nove pranchas anteriores conservam a ordem.

[IIIF Consortium, How It Works](https://iiif.io/get-started/how-iiif-works/), consultado em 15/12/2026, descreve como ampliar regiões e organizar a sequência de um livro. A ideia de explorar o detalhe sem perder o lugar orientou o desenho. Aqui todas as matrizes são vetoriais locais. A lupa amplia 2,6 vezes a própria gravura e mantém o restante da prancha visível. Sem serviço externo ou carregamento de versões rasterizadas.

A ampliação fica sob controle de quem lê. Com a lupa aberta, o arraste move a lente e as setas atuam na imagem em foco. Escape fecha e devolve o foco. Com a lupa fechada, voltar a deslizar troca de prancha. Ao imprimir, a lente e as instruções saem do papel. Corrigido o deslocamento dos controles para fora da tela ao abrir um endereço direto após inserir a indicação de uso.

Inspeção da lente em 320, 390 e 1366 px, inclusive sobre capa inclinada e papel escuro. Impressão local A4 conferida com dez páginas. O teste tools/album.py cobre os links dos rodapés, as dez gravuras, o toque, as setas, a troca de tema, a saída da lupa, o movimento reduzido e o álbum sem JavaScript.

## 03 · Revisão integrada

Ao abrir diretamente a exposição no celular emulado, o navegador podia continuar rolando entre a escolha do Índice e o toque no primeiro projeto. Observei uma variação de 141 px na posição do segundo link. Depois de uma falha intermitente no percurso de Carlos, limitei a rolagem suave aos links de âncora local com foco por ponteiro. A entrada direta pelo endereço fica imediata. O teste completo de ida e volta passou nos modos Índice e Exposição, em 390 e 1366 px.

A verificação do avião assumia que a posição horizontal aumentava a cada amostra. Na curva, o avião recua e sobe. Verifiquei as coordenadas em relação à gravura e alterei tools/flight.py para medir o deslocamento nos dois eixos. A ilustração e o código de voo da R22 permanecem intactos.

- Rodada final de tools/check.py, visual.py, method.py, album.py, flight.py e practice.py aprovada em Chromium local. Oito páginas em larguras de 320 a 1920 px, 53 destinos internos, texto a 200% e espaçamento ampliado. Sem violações detectadas pelo recorte automatizado do axe em 390 e 1280 px.
- Caderno exclusivo da prévia com duas gravações em 390 × 844 e 1280 × 850. Conferidos os quadros de movimento, as duas mídias e a apresentação do caderno em 320, 390, 768 e 1280 px. A exportação completa tem 43 arquivos, idênticos a uma nova geração limpa, além de cinco itens exclusivos da prévia.
- A revisão foi feita em navegador emulado. Não houve ensaio com participantes, leitor de tela, Safari ou aparelho físico. O PDF A4 foi conferido visualmente em tela. A conferência da Vercel compara os arquivos pela API e checa a proteção. R15 permanece publicada e o noindex continua ativo.
