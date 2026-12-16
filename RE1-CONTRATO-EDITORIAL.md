# RE1 — Contrato editorial dos estudos de caso
Data: 16/12/2026. Aprovada por Heuller a reorientação estratégica e autorização para começar RE1. Este contrato consolida o princípio de apresentação profissional; parâmetros, redação e composições são propostas reversíveis para homologação. Base: preview/fpb-p42, 48f04c95d57cb64470eda0abd9c694338495a993; produção Prisma P6.1 permanece intocada. P4.2 CI 49769302033 completed/success, mas o proprietário relata problemas persistentes e identifica o excesso de complexidade conceitual. O sucesso do CI não é aceite visual nem editorial. P5/P6 do FPB suspensas em favor da frente RE.

## Tese
A pessoa é protagonista; o projeto é evidência de competência. O portfólio deve tornar compreensível a capacidade de investigar, organizar, criar e executar, não exigir que o visitante aprenda o assunto ou utilize todo o sistema demonstrado. Sofisticação de direção artística e clareza de uso coexistem. Atributos: autoral, inteligível, verificável. Antiatatributos: didatismo compulsório, currículo genérico, espetáculo sem função. Não apagar singularidade dos casos, nem impor um template visual idêntico.

## Público e percurso
Prioridade compartilhada: recrutador (adequação, competências, contribuição), contratante/gestor (problema, responsabilidade, processo, confiabilidade), potencial cliente (aplicabilidade, qualidade, entrega, próximo passo). Não pressupor familiaridade com Biblioteconomia, história alimentar, colorimetria ou programação. Não diluir a especialidade: explicar o termo pelo problema que resolve, aprofundar sob demanda.
1. Reconhecimento: meta 10–15 segundos, nome + definição concreta + papel de Heuller + natureza/estado; informação antes ou junto à gravura em mobile, sem esperar animação.
2. Leitura executiva: meta 1–2 minutos, desafio, decisões, evidência, competências e relevância. Não cronometrado; referência editorial, não estatística de comportamento. Orçamento inicial de 350–650 palavras de prosa no fluxo principal (flexível, não critério de qualidade isolado). Cortar repetição, não precisão.
3. Aprofundamento: documentação, experimentos, referências e detalhes técnicos opcionais. Pode ser página de laboratório separada, detalhe nativo ou link real. Nenhuma informação indispensável à contratação depende de abrir um laboratório, executar JavaScript ou interagir com um gráfico.

## Contrato de conteúdo: seis funções, não seis caixas
| Função | Conteúdo necessário | Evidência/limite |
|---|---|---|
| Identificação | Nome, o que é, para quem/propósito, contribuição, situação | Site publicado, projeto autoral experimental ou livro em desenvolvimento são naturezas diferentes |
| Desafio | Necessidade real e restrições relevantes | Não inventar briefing de cliente, metas, problema ou audiência comprovada |
| Construção | 3–5 decisões concretas, por quê, como, papel do autor | Atribuir colaboração, ferramentas, IA e responsabilidade com exatidão; sem lista de tecnologia desconectada do resultado |
| Evidência | 1–3 provas selecionadas, com legenda, origem, estado e função | Captura autêntica autorizada, entrega verificável, arte original identificada, esquema demonstrativo rotulado; distinguir prova de trabalho e ilustração de método |
| Competências | 3–5 competências conectadas a ações e artefatos | Ação → evidência → competência → utilidade; evitar adjetivo vazio, títulos/credenciais não comprovados |
| Desdobramentos | Resultado ou estágio real; relevância transferível; ação principal e próxima leitura | Não atribuir conversão, ganhos, clientes, validação, publicação ou conclusão não demonstrados; aplicações possíveis não são resultados já obtidos |

## Invariantes e decisões de design
- Preservar marca heuller., gramática editorial e gravuras aprovadas Gomo, Grão, Eco, Espectro, Mesa brasileira/Partilha; respeitar seus movimentos aprovados. Não reduzir a experiência a cartões uniformes, chips de habilidades ou uma lista de tecnologias.
- Cada caso terá uma assinatura visual própria, compatível com sua matéria, sem concorrer com a mensagem inicial. A arte pode emocionar e marcar identidade, mas não pode atrasar compreensão.
- Conservar aprovação da abertura Prancha, figura O que fica em aberto e texto Ofício como ativos/núcleos de sentido. Qualquer condensação do texto autoral será apresentada para revisão. Preservar versões anteriores; não considerar laboratório dispensável como arquivo a deletar.
- Mobile primeiro; legibilidade, contraste, geometria e foco; prosa essencial estática; animações breves opcionais, sem scroll hijacking, sem exigir espera. Testar zoom, 320/360/390/430/768/1366, temas, redução, no JS, teclado, navegação/retorno, links/âncoras, foco, rótulos sem colisão. Capturas reais e inspeção humana/visual são um gate distinto de CI. Não alegar validação visual com testes de largura.
- Conteúdo privado permanece privado. Capturas autorizadas existentes devem ser preservadas por UID/expansão verificada ao alterar HTML dos casos; não inserir templates não expandidos nem imagens simuladas como prova. Não publicar corpus FPB, plugin, dados pessoais ou manuscrito sem autorização. Se não houver prova pública apropriada, usar diagrama rotulado ou descrever atividade sem simular documento. Sem novo rastreamento ou dados de contato.
- Ações proporcionais: site real quando existe, Sobre/serviço diretamente relacionado e contato claro, sem promessas de resultados ou CTA que sugira livro já publicado. Manter noindex, preview protegida, main e produção até aceite explícito.

## Critérios de aceite editorial (RE3 e RE6)
Teste de compreensão com a página inicial e a leitura executiva, sem laboratório: leitor deve conseguir dizer em palavras próprias (1) o que é, (2) por que existe, (3) o que Heuller fez, (4) como decidiu/construiu, (5) duas competências com evidência, (6) o próximo passo relevante. Registrar respostas, dificuldade, termos confusos e caminho percorrido. Propor revisão com leitores externos quando disponíveis; auditoria do próprio agente não equivale a pesquisa com recrutadores. Nenhuma métrica de compreensão será inventada. Avaliar três trajetórias (recrutador, gestor, cliente), comparar antes/depois em mobile e desktop com mesmas condições. Critério de rejeição: primeira leitura depende de aula, ferramenta, interpretação de diagrama ou navegação desnecessária; alegação sem lastro; arte obscurece mensagem; CTA sem destino; erro visual em estado real.

## Roteiro
RE1 contrato + diagnóstico e piloto planejado (este commit, sem site/deploy). RE2 FPB piloto: três composições reais, mesmo conteúdo essencial, laboratório isolado e sem entrada obrigatória; preview protegida. RE3 validar clareza/arte/funcionalidade com proprietário, corrigir antes de avançar. RE4 aplicar criticamente aos quatro estudos anteriores, sem redesign indiscriminado; Prisma prioridade de simplificação, manter demais se já cumprem contrato. RE5 costura home, álbum, ciclo, serviços, Sobre, contato, exportação, âncoras e compatibilidade de links; não adicionar link inexistente. RE6 regressão e QA final, aprovação explícita antes de publicar/indexar. Cada mudança relevante em prévia, três opções quando há decisão criativa real, no máximo cinco perguntas se necessário, atualizar CONTEXT e verificar evidência.


## Refinamento aprovado em RE4.4
Gabriela, Carlos e Jackeline são referência de extensão, completude e equilíbrio editorial segundo Heuller. Priorizar essa densidade e evitar seções redundantes nos demais estudos, sem sacrificar evidências, limites, identidade ou movimentos aprovados. Alturas e palavras servem como diagnóstico, não quota rígida.
