# Provas de cor · Direção de arte transversal

Etapa 1 de 5 · 15/12/2026 · [Plano visual](PLANO-VISUAL.md) · [Prévia e histórico](CONTEXT.md)

Na R25, três projetos com materiais tão diferentes quanto a confeitaria, o esporte e a escuta começavam sobre o mesmo azul. As gravuras apareciam nas páginas, mas era preciso chegar ao rodapé para descobrir o álbum. A ideia desta rodada é que as tintas de cada gravura acompanhem o visitante de uma página à outra.

## Um detalhe que se repete

Ao lado do nome de cada uma das dez gravuras há quatro amostras de tinta. As pequenas diferenças nas bordas lembram a passagem de uma espátula. A legenda leva à obra no álbum, onde o leitor reencontra as mesmas cores. O nome e o número da figura permitem reconhecer a obra independentemente da cor. As duas versões usam a mesma paleta em `site/tintas.css`.

## O que muda a cada página

- **Início** — Um sol de traços finos ocupa de dia o ponto da órbita onde a mariposa pousa à noite. A flor conserva o movimento aprovado.
- **Meu trabalho** — A trama de pontos e as marcas de registro de Camadas sugerem a sobreposição das folhas.
- **Sobre** — Papel creme e um círculo de hachuras douradas retomam a pausa do café em Intervalo.
- **Contato** — O carimbo de Correio aparece inteiro na página e na gravura avulsa.
- **Estudos** — O rosa de Gomo abre Gabi, o verde de Grão abre Carlos e a terracota de Eco abre Jackeline. No tema escuro, as três aberturas conservam uma fração dessas tintas.
- **Álbum** — As dez amostras permitem conferir a família de cores de cada gravura, inclusive Corte, Visita e Maracujá.

Preservamos a legibilidade deixando as tramas junto às figuras e o texto sobre áreas tranquilas. Tipografia e tempos das animações seguem nas etapas seguintes.

## Como avaliar

Na prévia protegida, abrir `caderno.html`. Comparar as aberturas da R25 e desta rodada. Alternar Dia e Noite, Computador e Celular. No celular, usar Antes e Agora. Começar pelos três estudos em sequência. A cor antecipa o universo de cada projeto? Depois, abrir uma página e seguir a legenda até o álbum. O parentesco entre as duas imagens é imediato?

O caderno reúne 64 capturas com movimento reduzido. O link “Abrir a página” leva ao site interativo com a preferência de tema do navegador. Caderno e capturas ficam fora da exportação do portfólio e do Git.

## Verificação e referências

- Exportação completa com 47 arquivos. O teste `python tools/proofs.py URL --webkit` percorre as dez legendas por toque e teclado, compara as amostras e confere a volta nos dois motores.
- Verificação de oito páginas e 53 destinos. Com texto a 200% em 320 px, a legenda de Maracujá escapava da margem. Ajustamos a largura e a quebra da legenda e repetimos o teste.
- Chromium e WebKit em ambiente de teste. A revisão em aparelho físico e com leitor de tela continua pendente.
- Referências de processo consultadas em 15/12/2026 — [Lithograph, The Met](https://www.metmuseum.org/perspectives/materials-and-techniques-printmaking-lithograph) sobre o registro das cores e [Japanese woodblock prints, V&A](https://www.vam.ac.uk/articles/japanese-woodblock-prints-ukiyo-e) sobre o papel expressivo da paleta. As gravuras do portfólio são digitais.
