# R22 · Correio aéreo

Desdobramento da revisão artística R21 a partir de 969fe8b. O pedido partiu da captura de celular em que o convite da capa mostrava um avião imóvel. A referência de composição é o desenho aprovado, inclusive ao parar de animar. [Prévias e histórico](CONTEXT.md).

## 01 · Voo e chegada

Em 390 px, a R21 deixava o movimento do convite condicionado ao ponteiro ou ao foco. O voo agora começa quando a gravura entra em vista. A trajetória vem da própria linha pontilhada. Uma máscara mostra os pontos já percorridos. O avião acompanha a tangente, inclina as asas na volta, cresce e desacelera até o encaixe original. São 2,44 s. Ao sair por inteiro da tela e voltar, a cena pode ser vista outra vez.

O texto e a ilustração compartilham o mesmo link. O toque, o clique simples ou Enter fazem o avião partir da posição atual em 280 ms. A navegação com modificadores segue a convenção do navegador. Em Contato, a segunda trajetória mede 1,68 s e termina com a batida do carimbo. A gravura tem repetição e espera que pelo menos 55% de sua área esteja à vista. O álbum guarda a estampa completa.

Chromium local, emulação de toque em 390 × 844 e teclado em 1366 × 844. Conferidos oito instantes de cada curva, partida no meio da volta, chegada, repetição, retorno e redução de movimento durante a animação. O teste de Contato passou em 390 e 1280 px, com as saídas de comunicação interceptadas. A navegação básica conserva os desenhos completos sem JavaScript. Ver tools/flight.py e tools/contact.py.

## 02 · Intervalo e Camadas

Sobre e Serviços compartilhavam um movimento vertical que começava ao carregar a página. O vapor subia em bloco. Na saída das duas páginas, a resposta das três gravuras dependia do mouse. O código comum também descartava o quarto argumento de tempo em algumas cenas dos estudos.

- Em Sobre, duas ondas atravessam o café quando a xícara chega aos livros. Sete fios de vapor sobem com 90 ms de intervalo.
- Em Serviços, 48 elipses se abrem no plano inclinado da chapa. Cada curva termina no ângulo definido na gravura original.
- As três miniaturas de projeto se abrem em leque ao entrar em vista. Nos estudos, a próxima capa se acomoda com uma inclinação breve. Folhas, copos e arcos recuperam os intervalos já previstos no código de cada estudo.

As cenas de abertura respondem à rolagem e ao controle de repetição. As entradas são finitas. A preferência de movimento reduzido interrompe também as etapas ainda em espera. Conferidos quatro instantes das duas aberturas e a entrada das miniaturas em 390 e 1366 px. A navegação interna passou em Chromium com axe em 390 e 1280 px e sem scripts em 320 px.
