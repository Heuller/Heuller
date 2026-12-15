# R24 · O prazer de descobrir

Base de comparação em main, 5a22702. A R23 segue em produção com noindex. Os endereços das prévias e os identificadores dos envios ficam em CONTEXT.md.

## 01 · Visita noturna

Na abertura da R23 a troca de tema mudava o papel, mas a cena permanecia igual. A gravura nova ocupa a margem da órbita. A flor mantém o tamanho, as 34 pétalas e o próprio controle. O pouso só começa com a cena em vista e cessa em pouco mais de dois segundos. A lua crescente se torna cheia na gravura ampliada. O último link conduz à ave que já habitava a seção Sobre.

Desenhei uma mariposa imaginária, com nervuras que retomam as da flor. As duas escalas partilham a mesma matriz SVG. A [exposição de borboletas do Florida Museum](https://www.floridamuseum.ufl.edu/exhibits/butterfly-rainforest/) serviu como referência de observação. A imagem é original e não identifica uma espécie.

Para revisar, alternar o tema no início, tocar na mariposa e experimentar as asas. O atalho index.html?luz=noite abre a cena nessa aba, preservando a preferência gravada. A escolha explícita no cabeçalho volta a valer em todas as páginas. O tema é lido antes da primeira pintura.

Em Chromium local, tools/night.py verificou 320, 390 e 1366 px, toque emulado, teclado, foco de retorno, Escape, fundo, link para Sobre, persistência e mudança de preferência de movimento. Com AXE_JS, axe não apontou violações com a gravura aberta. Impressões visuais conferidas em 390 e 1366 px, com asas abertas e recolhidas.

## 02 · Folhas soltas

A ilustração escolhida orienta o percurso. Na Exposição e no Índice, a capa se levanta, cruza a página e pousa no estudo. Na volta, faz o caminho inverso. A inclinação de Carlos acompanha o sentido do grão de café. Uma linha se desenha ao lado do número de cada trabalho e faz surgir um gomo, um grão ou um arco com a esfera. O título da exposição ganhou quebras equilibradas. Ao focar o link, o filete do número se alonga.

Comparei a leitura estática, a passagem simultânea das capas e a viagem de uma única folha. O quadro aos 350 ms revelou uma sobreposição das gravuras de fundo na segunda opção. A versão escolhida só destaca a folha ligada ao destino. A interpolação entre documentos leva 790 ms e usa [View Transitions](https://developer.chrome.com/docs/web-platform/view-transitions/cross-document). O navegador conduz a navegação. Sem suporte, os links continuam diretos. Com movimento reduzido, a vinheta já aparece completa.

Na volta, a primeira pintura às vezes antecedia a preparação da exposição. Os scripts das quatro páginas envolvidas agora registram os eventos antes dessa pintura em navegadores compatíveis. Em Chromium, conferi os dois lados da transição e a ausência de capas alheias em 12 percursos, três estudos em 390 e 1280 px, ida e volta. tools/visual.py confere ainda Índice, Exposição, foco, histórico e rodapé em 390 e 1366 px.

## 03 · Noturno

A terceira prévia contém o caderno e dois filmes sem áudio gravados no Chromium local. O primeiro, 390 × 844, percorre o anoitecer, o detalhe das asas e a chegada ao beija-flor. O segundo, 1280 × 850, abre os três estudos e volta dos dois primeiros. Conferi reprodução, enquadramento e ligações do caderno. Os vídeos, os dois cartazes e o HTML do caderno ficam fora da exportação normal. O conjunto completo do site passou de 790.437 a 810.603 bytes antes da compressão. Essa medida não representa o tráfego de uma visita.

Com o texto a 200%, o título da gravura ultrapassava a área de leitura em 320, 390 e 768 px. Ajustei o limite tipográfico à largura do bloco. A gravura ampliada agora preserva o título até em 320 px e permite rolagem vertical. Conferi também 1024 e 1366 px, interrupção durante o pouso e mudança de preferência em tempo real.

Passaram os testes locais de noite, exposição, páginas, álbum, método, serviços, internas, avião, flor e contato. Foram oito páginas, onze larguras entre 320 e 1920 px e 53 destinos internos. Houve inspeção automatizada com axe em 390 e 1280 px e testes específicos sem scripts e sem Canvas. A abertura de WhatsApp foi interceptada localmente. Não houve envio de mensagem.

Faltam observação em aparelhos físicos, Safari e leitura com tecnologia assistiva. A descoberta espontânea da mariposa precisa ser observada com pessoas. A R23 permanece em produção e o noindex continua ativo.

## 04 · Voo da mariposa

Heuller percebeu que a mariposa subia de costas. A inclinação fixa da gravura se somava à rotação do botão e deixava a cabeça voltada para trás em 43 dos 56 trechos medidos em 390 px. O teste anterior só verificava o batimento das asas.

Na correção, a mariposa sobe, contorna a flor e aponta as antenas para o miolo ao pousar. Uma curva contínua determina a posição e a direção do corpo em cada trecho. A pose de repouso e os 2,28 segundos de voo foram mantidos.

Em tools/night.py, a orientação do SVG na tela é comparada ao deslocamento em 60 intervalos, descartando movimentos menores que 0,2 px. Nenhum trecho de costas em 320, 390 e 1366 px. Conferi também 12 quadros da aproximação, a abertura por toque e teclado e o modo com movimento reduzido. O vídeo da visita no caderno foi regravado.
