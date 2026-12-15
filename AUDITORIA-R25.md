# R25 · Do estudo à conversa

Heuller aprovou a direção do voo da mariposa na etapa 04 da R24. Esta revisão parte de 136edda, com os 45 arquivos do site iguais aos daquela prévia. O recorte é a jornada de quem acaba de ler um estudo e quer entender o serviço ou falar sobre um projeto.

## Achados e mudanças

| Prioridade | Evidência observada | Risco na tarefa | Mudança e verificação |
| --- | --- | --- | --- |
| P1 · Navegação | Nos três estudos em 390 e 1366 px, o mesmo link abria o topo de Serviços com as seis áreas fechadas. | A pessoa precisa reconstruir a relação entre o exemplo e o serviço. | Cada estudo aponta para a área que já o apresenta como referência. A chegada abre uma área e mostra o respectivo título. |
| P1 · Teclado | No WebKit, ao abrir Sites pelo link, Tab chegou a saltar para Direção criativa. A localização da âncora podia retirar o foco do resumo no primeiro quadro. | O exemplo e a conversa saem da sequência esperada. | Depois da chegada à âncora, focar o resumo se o foco ainda estiver no corpo da página. Verificar resumo, exemplo e contato em sequência. |
| P2 · Retorno | O link do rodapé de Contato voltava ao topo de Serviços mesmo quando a origem era conhecida. | Ao conferir uma entrega, o visitante tem de encontrar a área outra vez. | Voltar ao serviço de origem pelo nome. O acesso direto a Contato continua livre de escolha prévia. |
| P2 · Linguagem visual | O encerramento repetia dois links genéricos separados por toda a largura do monitor. | Pouca relação com o conteúdo acabado de ler. | Agrupar as escolhas sob uma pergunta específica de cada estudo. A gravura sai do envelope, que também é um atalho para Contato. Sem movimento, a ilustração já está aberta. |

## Como conferir

- Em `gabi.html#convite`, seguir para criação de sites. Em `braghin.html#convite`, abrir arquitetura da informação. Em `jackeline.html#convite`, abrir direção criativa.
- Seguir para Contato a partir da área aberta, conferir o assunto do roteiro e voltar pelo rodapé. Os canais diretos permanecem acessíveis. Sem JavaScript, a área pode ser expandida manualmente e os canais funcionam sem o roteiro.
- O botão de conversa e o envelope levam a Contato sem escolher assunto em nome do visitante. A capa do estudo já existia no site. O envelope é um SVG original e a flor do lacre retoma a capa do portfólio.

## Evidências locais

- Em Chromium e WebKit 26.5 para Linux, tools/paths.py passou pelos três estudos em 390, 768 e 1366 px. Foram 18 combinações de estudo, largura e motor. Inclui tema escuro, toque emulado, teclado, retorno e movimento reduzido. Executar com a URL da exportação completa local e acrescentar --webkit para o segundo motor.
- Conferi a imagem clicável no tema escuro em 320, 390 e 1366 px nos dois motores. Uma sobreposição do alvo de toque e um conflito com o estilo do formulário apareceram durante a revisão e foram corrigidos. Testei ainda a navegação sem scripts em 390 px.
- A suíte geral conferiu oito páginas em onze larguras, 53 destinos internos e axe em 390 e 1280 px. O ensaio de Contato interceptou a abertura do WhatsApp. Nenhuma mensagem foi enviada. Não houve mudança de indexação, canais ou publicação.
- Uma amostra por rota e versão em Chromium local, 390 px, cache desativado, latência de 150 ms e 1,6 Mb/s de download. A medição de maior pintura de conteúdo (LCP) foi de 788 para 832 ms em Gabi, de 768 para 784 ms em Serviços e de 740 para 712 ms em Contato. A soma dos deslocamentos sem interação foi 0,0021 na nova página de Gabi e zero nos demais carregamentos. A amostra não mede desempenho de campo ou diferenças estatisticamente significativas.

Ficam pendentes a leitura por pessoas em aparelhos físicos, Safari, leitor de tela e confirmação dos canais de contato. A compreensão das perguntas e a descoberta espontânea do envelope dependem de observação com leitores. A produção permanece na R23.
