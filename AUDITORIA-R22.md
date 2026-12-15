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

## 03 · Revisão integrada

O caderno de avaliação tem atalho para a capa em #convite, uma cópia interativa do avião e dois vídeos sem áudio. Gravações do navegador local em 390 × 844 e 1280 × 850. A exportação completa foi comparada com uma segunda geração limpa. Os cinco arquivos adicionais são exclusivos do caderno protegido, sem mudanças nos 42 arquivos do site.

- tools/check.py conferiu as oito páginas em onze larguras de 320 a 1920 px e conferiu 51 destinos de links internos. Sem violações detectadas pelo recorte do axe em 390 e 1280. O caderno passou pelo mesmo recorte em 320, 390, 768 e 1280 px.
- tools/visual.py passou com texto a 200%, espaçamentos ampliados, limites da pilha e navegação entre Índice, Exposição e o estudo de Carlos. Na primeira execução houve um tempo de espera excedido para abrir o estudo. Repetição integral aprovada com os mesmos limites de tempo, por toque e teclado.
- tools/internals.py passou após mover a verificação do leque para a primeira entrada, antes de rolar pelos itens com movimento reduzido. tools/flight.py, tools/motion.py, tools/practice.py e tools/album.py também passaram. A verificação dos canais de contato foi feita na etapa 01, sem qualquer envio.
- Limites da revisão incluem emulação no Chromium e inspeção de quadros locais. Falta observar em aparelho físico, em Safari e com leitor de tela. A validação dos arquivos na Vercel usa hashes e verificação de proteção. Produção R15 preservada. Manter noindex até nova decisão de Heuller.
