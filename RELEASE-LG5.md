# LG5 · Publicação do portfólio · 20/12/2026

[Produção](https://heuller.vercel.app/) · [Prévia validada](https://heuller-c68s8h8fs-heullers-projects.vercel.app/) · [Manifesto SHA-256](RELEASE-LG5.sha256)

## O que foi entregue

- A revisão das páginas, da trajetória e dos serviços, os vínculos entre os nove projetos e os ajustes do tema noturno.
- As oito direções de movimento desenvolvidas a partir da análise do Atlas Literário e a reprodução automática das nove capas. A Floração dispensa o sol e responde ao arrasto, à velocidade e à direção do gesto.
- Cristal B no menu, no seletor Exposição / Índice, na lupa das 16 gravuras, no controle de tema e na barra de ampliação de Um Gole de Gabi, Carlos Braghin e Jackeline Alves. A barra fica acima do registro para preservar a imagem inteira.
- Os textos e os canais de contato da versão aprovada foram preservados. A opção de indexação continua desativada em todas as páginas.

## Verificações

| Etapa | Resultado |
| --- | --- |
| [LG4 no Chrome](https://github.com/Heuller/Heuller/actions/runs/50709103368) | 80 medições, 42 interações e 12 varreduras axe sem falhas detectadas |
| [LG5 no Chrome](https://github.com/Heuller/Heuller/actions/runs/50709431456) | 448 medições, 110 fluxos, 34 varreduras axe sem falhas detectadas. Inclui texto a 200%, dia, noite, movimento reduzido, nove capas e oito estudos com JavaScript desativado |
| [Navegação, imagens e Floração](https://github.com/Heuller/Heuller/actions/runs/50709501824) | 340 ocorrências de links internos, navegação móvel nas 16 páginas e gestos com inércia sem erros |
| [LG4 no WebKit](https://github.com/Heuller/Heuller/actions/runs/50709636988) | 34 medições, 18 interações e 12 varreduras axe sem falhas detectadas em 320, 390 e 1366 px. O primeiro ambiente não suportava a instalação e a execução foi repetida no Ubuntu 24.04 |
| [Conferência pública](https://github.com/Heuller/Heuller/actions/runs/50709920203) | 80 de 80 respostas idênticas à montagem validada por SHA-256, mais a raiz idêntica ao início. Tema, menu, índice, três ampliações, lupa, Serviços e presença dos links de contato conferidos. As rotas av12.html e lg1.html retornaram 404 |

Na amostra de carregamento local em 390 px, não houve deslocamento de layout observado nas 16 páginas. O primeiro conteúdo apareceu entre 104 e 468 ms. O maior intervalo de tarefa longa foi de 70 ms. Medidas de laboratório em servidor local, sem inferência de desempenho em rede móvel. Toque emulado e WebKit em Linux. Sem validação em aparelhos físicos, Safari nativo ou leitores de tela. Nenhuma mensagem de contato enviada.

## Montagem e recuperação

- Código da prévia em `release/lg4-lg5` no commit `f369c059d82fba010271f801b1562d577eba03b1`. A fonte consolidada `8e7bab867076f1a81bbd7e276c7573f74835aea0` coincide com os 77 arquivos de origem utilizados. As rotinas temporárias de teste e os protótipos ficaram fora desta entrega.
- Usar a lista de caminhos do manifesto. Para reproduzir o pacote, obter da implantação autorizada os três registros WebP e os canais de contato. Em contato.html, inserir o trecho de canais no marcador reservado. Nos arquivos gabi.html, braghin.html e jackeline.html, retirar apenas a abertura e o fechamento do template de registro, mantendo seu conteúdo. Conferir o conjunto antes da implantação. O repositório mantém os modelos sem esses dados. Evitar a exportação direta da pasta site, que também contém estudos antigos.
- Prévia `dpl_BGaeZ8cegm9bUX2uzsHnyG2M3LKG`. Produção `dpl_EH5gZ7F9HVmZNCjEnWAm4Y1hwFBo` em estado READY, criada com os mesmos 80 identificadores de conteúdo. O domínio heuller.vercel.app foi verificado depois da troca. O vínculo de publicação automática do Git continua desativado.
- Para reverter, restaurar a implantação anterior `dpl_A76CSUJe1LRxp36R6dsMa8sze8Dx` em heuller e verificar o domínio, a navegação, os contatos e as instruções de indexação.
