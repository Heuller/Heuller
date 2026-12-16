# CONTEXT — heuller. / memória operacional viva

**RE4.2 · três composições Prisma, prévia e QA pendentes** — Branch preview/re42-prisma · P4.2 preservada como baseline experimental · produção Prisma P6.1 preservada. Ver RE1-CONTRATO-EDITORIAL.md e RE1-DIAGNOSTICO-PILOTO.md.

## 1. Como retomar e manter esta memória

Este é o ponto de entrada para Ateliê Web, Codex e outros agentes. A referência estável é a branch `context` deste repositório, caminho `CONTEXT.md`; o mesmo arquivo acompanha a branch de trabalho atual. Leia-o ANTES de propor ou implementar alterações. Confira o head real, a prévia vigente, `DESIGN.md`, `DECISIONS.md`, `ROADMAP.md`, `CONTENT.md`, `SITE.md` e `HANDOFF.md` na branch de trabalho, e o código pertinente. O contexto orienta; não substitui verificação do código/deploy ou instruções mais recentes do proprietário.

A cada rodada relevante (briefing, avaliação, decisão, correção, implementação, auditoria, entrega, bloqueio ou mudança de plano), atualizar o resumo de estado e acrescentar uma entrada cronológica, inclusive quando não houver mudança no site. Registrar o que foi pedido, aceito, rejeitado e ainda não decidido; mudanças reais e arquivos; branch, commit de implementação quando houver, URL e ID de prévia; evidências, testes realmente executados e limitações; próxima ação autorizada e perguntas em aberto. Preservar histórico; corrigir informação anterior com nota de supersessão, não apagar. Commitar a atualização na branch ativa e manter a branch `context` alinhada ao mesmo arquivo (fast-forward seguro quando possível; se históricos divergem, atualizar só o documento na branch de memória com controle de versão, sem force push nem alteração de produção). Antes de responder, reler a versão gravada. Se o conector impedir gravação, declarar o bloqueio e fornecer delta recuperável, nunca fingir que registrou.

**Colaboração:** Heuller autoriza e incentiva perguntas de alinhamento sempre que houver dúvidas relevantes, não só ao iniciar projeto. No máximo cinco perguntas independentes por resposta/rodada; não há mínimo. Recuperar respostas já dadas, evitar repetição e perguntar preferências ou dados que mudem identidade, conteúdo, escopo comercial, autorização de ativos, UX e aceite. Executar autonomamente mudanças reversíveis já autorizadas. Não interpretar silêncio como aprovação. Registrar respostas e decisões na próxima atualização. Não publicar, mesclar main ou remover proteção sem autorização explícita. Ateliê Web 1.6.3 contém a regra das cinco perguntas e o protocolo de CONTEXT em cada entrega, confirmados por leitura da release gravada.

**Privacidade:** repositório público. Este arquivo guarda memória profissional e técnica, não conversas integrais, dados pessoais privados, credenciais, preços de negociação, conteúdo clínico ou materiais de clientes sem autorização. Imagens e fontes do pacote continuam fora do GitHub público; autorizações de reutilização ainda pendentes. Nunca guardar tokens de acesso ou URLs assinadas. Links de previews protegidas são para revisão; noindex não equivale a proteção.

## 2. Objetivo e posicionamento

Criar uma plataforma pessoal autoral que impressione, prove competência e gere contratação por profissionais, especialistas e marcas autorais (prioridade), com expansão para organizações. Não uma agência genérica, currículo escolar ilustrado ou portfólio de programador convencional. Princípio aprovado: “Meu site não deve parecer o site de um profissional que utiliza inteligência artificial. Deve parecer o site de um diretor criativo que sabe utilizá-la como instrumento.”

Ciência da Informação/Biblioteconomia é o fundamento intelectual; direção criativa é a expressão; tecnologia é o instrumento. Profissional da informação graduado pela UFG, atuação profissional desde 2019, gastronomia em curso; “especialista em mídias” é posicionamento profissional, não titulação acadêmica. Confirmar datas e credenciais detalhadas na R12. Competências principais: sites e experiências digitais, direção criativa/identidade digital. Complementares: arquitetura da informação, sistemas editoriais/programação recorrente, produção visual/audiovisual e IA aplicada sob escopo. Pesquisa/escrita atravessam as áreas; gastronomia computacional é especialização futura, não serviço consolidado. Orçamentos personalizados; sem preço público nem garantias de resultados. O projeto imobiliário mostrou potencial de sistemas editoriais, frequência de publicação, materiais comerciais e produção audiovisual, mas permanece estudo conceitual, sem cliente/campanha imobiliária comprovada.

### Calibração do briefing original
Personalidade: intelectual contemporâneo 30%, experimentador digital 25%, arquiteto da informação 20%, criador inquieto 15%, estrategista criativo 10%. Voz editorial intelectual 30%, autoral/literária 25%, profissional/assertiva 20%, experimental/provocativa 20%, filosófica/conceitual 5%. São intenções orientativas, não medidas. Ousadia original 85/100; exploração posterior elevou a intenção para cerca de 90, sem sacrificar clareza. Exposição pessoal seletiva, mais conceitual do que centrada em retratos. Não fabricar retratos. Minicurrículo aprovado: “Bibliotecário e profissional da informação, graduado pela UFG, com atuação como especialista em mídias, comunicação digital, produção editorial e soluções criativas aplicadas à presença online de profissionais e marcas.”
Apresentação profissional em dois níveis: síntese na home e qualificações/trajetória na página Sobre, sem currículo PDF anexado (decisão R12.2). TCC de 2018 somente como contexto acadêmico, não estudo de caso separado. Canais previstos: e-mail, WhatsApp, Instagram, GitHub e briefing opcional para preparar mensagem editável, sem envio automático; confirmar dados antes de divulgar.

## 3. Identidade aprovada e invariantes

- Marca **heuller.** minúscula com ponto final azul; manifesto “O conhecimento como matéria-prima.”; oferta da abertura “Sites, direção criativa e sistemas editoriais.”
- Direção **C1 Floração, R06**, escolhida depois dos experimentos Codex; visual e cores da R07 aprovados. Informação como matéria viva: organização, relações, transformação e crescimento. Não repetir flores por decoração. Preservar a identidade ao construir cada peça como parte do todo.
- Paleta: amarelo #FFC400 (superfície da abertura), verde #164E38 (estrutura/texto), azul #1D39AE (ponto, foco, contraste), vermelhão #F34921, laranja #FF7514 (expressão), nervuras #761C06. Superfícies claras em áreas de leitura são possíveis; usar cor por função. Paletas anteriores eram exploração, não padrão vigente.
- Fontes locais: Space Grotesk (marca), Bricolage Grotesque (manifesto/títulos, peso 640, wdth 94 na abertura), Manrope (corpo e navegação). Preservar arquivos e licença OFL. Não substituir por Arial como decisão de design.
- Flor: 34 pétalas, passo angular 2,4 rad (~137,51°), seis pares de nervuras (13 linhas incluindo central), abertura 3200 ms, DPR máximo 2, Canvas com SVG estático de contingência, gesto/toque e teclado, movimento reduzido, pausa fora da tela. Fórmula artística original congelada; estudar laboratório original em vez de inventar nova.
- Mobile primeiro; hierarquia editorial, assimetria controlada, variação de ritmo, recortes relacionados à gramática visual, registro autêntico de projetos. Movimento expressivo com motivo e alternativa acessível. Nada de bege generalizado, clichê editorial com serifa ornamental, neon/gradientes sem propósito, cartões repetidos com ícones genéricos, 3D gratuito, slogans vazios, simulações de telas ou captura de versão desatualizada.
- Qualidade desejada: impacto, inteligência, competência; alto grau de ousadia sem perda de legibilidade. O site deve demonstrar as próprias competências vendidas. Aprovado não significa imutável em face de problema de acesso/segurança; correção deve ser justificada e revisada.

## 4. Arquitetura e conteúdo

Home curada: manifesto, trabalhos selecionados, colaboração/serviços, método, laboratório (futuro), sobre, contato (futuro). Páginas internas com profundidade: projetos/estudos de caso; serviços e método; Sobre e qualificações em dois níveis, sem PDF; Atlas; laboratório; contato. Mostrar o suficiente na home para entender oferta, ver provas e iniciar contratação; acervo detalhado nas páginas próprias. Não anunciar link para página inexistente.

Trabalhos:
- Um Gole de Gabi — https://umgoledegabi.vercel.app/ — repositório Heuller/Bakery. Pop Editorial, comunicação/educação gastronômica, serviços, repertório técnico navegável. Foto de torta + trecho real da abertura “Pão e doce que a sua equipe sabe fazer.” é composição editorial, NÃO screenshot. Captura autêntica pendente.
- Carlos Braghin — https://carlosbraghin.vercel.app/ — Heuller/braghin. Domínio anterior braghin.vercel.app redireciona; confirmar novamente quando necessário. Comunicação B2B especializada em café, cerveja, cachaça e harmonização, credenciais e audiovisual. Captura real desktop R09, preservada.
- Jackeline Alves — https://jackelinepsi.vercel.app/ — Heuller/jackeline-psicologa. Direção de arte editorial, fotografia, narrativa, psicologia e psicanálise. Captura R09 não correspondia ao estado atual segundo o proprietário; R10 mobile também rejeitada pela qualidade. **R10.1 usa a imagem desktop fornecida pelo próprio Heuller, 1427×723, 61088 bytes, sem recorte/recompressão, nas duas páginas; manter até nova decisão.** Não atribuir SHA de deployment à captura fornecida sem verificação.
- Proposta imobiliária: estudo conceitual (revista comercial, programação semanal, kits de imóveis, produção e programação de Instagram/Facebook, ambientação virtual com transparência). Não alegar contratação/resultado.
- Atlas futuro: Ateliê Web, Atlas Literário, Oficina do Paladar Brasileiro, Formação do Paladar Brasileiro, El Guapo, Floração e demais trabalhos com status real. Metadados, taxonomias, filtros e relações, não simples galeria.
- Laboratório futuro: flor original já implementada; tipografia cinética, cartografias, escultura digital, ensaios audiovisuais e gastronomia computacional são ideias pendentes de implementação/prova.

## 5. Estado técnico

Produção R23 em main, com implantação direta e manifesto RELEASE-R23.sha256. As autorizações de 14/12 e 15/12 cobrem respectivamente a R15 e a R23. Novas publicações e a liberação dos buscadores dependem de decisão de Heuller. Preservar a proteção das prévias e dos endereços individuais. Ver HANDOFF.md.

### Referência histórica da R12.2, substituída pela entrega R15

Repositório oficial: https://github.com/Heuller/Heuller — público; `main` reservada, não mesclar. Projeto Vercel: heullers-projects/heuller; projeto `prj_gg0WHezdRAyPgZA9HBWXemzwEu4r`. SSO para todas as implantações, noindex. Deploys diretos protegidos em staging, sem promoção; integração GitHub existe, mas os arquivos binários não estão disponíveis na branch pública e o deploy direto não é build automático do GitHub. Não alterar proteção, domínio ou indexação.

Branch de trabalho: `preview/r12-sobre`. Commit de implementação R12.2: `b0660a072e6d1af1b6c2c76d810e04ca6b7fca12`. Confirmar head atual a cada retomada. Prévia R12.2: https://heuller-bn24o75jd-heullers-projects.vercel.app/ — deployment `dpl_91BJ2Nw8JU9ed8rj6PcfZGh2UagK`, staging READY/HTTP 200. Serviços: /servicos.html; casos: /gabi.html, /braghin.html, /jackeline.html; perfil: /sobre.html e #qualificacoes. Home: #projetos, #obra0–2, #servicos, #metodo, #sobre. Currículo PDF ausente do novo deploy (404 verificado); versões históricas protegidas preservadas.

Código estático em site/: index.html, style.css, flor.js, case.css, services.css, about.css, três páginas de casos, servicos.html, sobre.html. A fonte e o manifesto do PDF são históricos, retirados da árvore ativa na R12.2. Exportador tools/portable.py; ASSETS.sha256 e CAPTURES.json documentam integridade. Pacote original C1 contém laboratório, fontes, fotos, histórico bundle; handoff R07 contém HTML portátil. Não inventar ativos ausentes; recuperar originais autorizados. Histórico Codex R05/R06 e R07 local não foi importado como ancestralidade Git; consolidação R08 é descendente da R04. Não alegar falso merge. README antigo conserva título R10 e delta R11; ler junto aos docs.

## 6. Histórico cronológico consolidado

A cronologia inicial é reconstrução das decisões registradas na conversa e no material de handoff, não reprodução de logs ausentes. Estados de QA referem-se à revisão específica.

| Marco | Trabalho e decisão | Evidência / status |
|---|---|---|
| Início, R01–R02 | Briefing de marca pessoal + portfólio comercial; identidade intelectual contemporânea, experimentação, arquitetura da informação e criação. Exploração Matéria Viva + Atlas, escultura, cartografia, filtros, responsividade. Marca heuller. apreciada. | Protótipo R02 recuperado localmente; não inventar hashes nem URLs inexistentes. |
| Interlúdio comercial | Revista de serviços para corretora, revisão de preços e frequência, kits para imóvel vazio/mobiliado e conteúdo editorial, produção versus programação Instagram/Facebook; revista V5 e minicurrículo escolhido. Aprendizado: oferta em sistemas de comunicação, não posts isolados. | Projeto conceitual; não confundir com cliente concluído. Preços particulares não publicados aqui. |
| R03 | Expandiu estudos de caso, serviços, Atlas, laboratório e briefing local. Repositório oficial escolhido pelo usuário após confirmação de que “euler” era Heuller/Heuller. Vercel vinculado; primeira implantação classificada produção automaticamente, protegida e substituída por staging de revisão. | preview/r03; a6f67d3; https://heuller-ggzlyosgt-heullers-projects.vercel.app/. Visual rejeitado; não reutilizar direção. |
| R04 | Três alternativas: Modernismo elétrico, Vermelho editorial, Modernismo tropical; rejeição de fundo bege e de composições simplificadas/Arial, listas e geometria literal. Paletas 01/04/06 selecionadas para exploração, mas execução rejeitada. Releitura Ateliê Web: evitar vícios tanto tecnológicos quanto editoriais. | preview/r04-conceitos; 060a7c6; https://heuller-g9c5i7cts-heullers-projects.vercel.app/ (a/b/c). HTTP não equivalia a inspeção visual; prints do usuário evidenciaram baixa fidelidade. |
| R05 | Handoff mestre para Codex, seis direções de alta fidelidade, mobile primeiro, três capturas negativas, autonomia criativa com invariantes e QA. | Histórico remoto inicial incompleto; não atribuir aprovação a hipóteses. |
| R06 | Codex produziu a alternativa C1 Floração; usuário escolheu. Pacote com 00-LEIA-ME.md, 00-PROMPT-PARA-O-CHAT.md, laboratório interativo e bundle. | SHA original ab17a28e0e3d7475ddde4baf1a1fd5f0936dbc63 no bundle local. |
| R07 | Preservada identidade e fórmula, contingência SVG até primeiro quadro, refinamento responsivo, teclado e início da apresentação editorial de Gabi; perfil breve. Laboratório original testado. Comparação R06 original versus extraída pixel a pixel em cinco larguras; Chromium isolado. | Commit local 02bb0c3f77538ba1a45e0f5de01457a34f08be46; https://heuller-4kogzki48-heullers-projects.vercel.app/; direção e cores aprovadas pelo proprietário. QA de deployment integral não concluído. |
| Plano diretor | Definidas R08–R17, evolução por peças coerentes, checkpoint Vercel, evidências, identidade congelada. | ROADMAP.md. |
| R08 | Fundação: índice nativo details/summary, Escape, retorno de foco, navegação hierárquica, transição “Direção criativa em prática”, reflow extremo; documentação e consolidação textual Git. | preview/r08-fundacao; 6a2dfbd; https://heuller-azbpwrndv-heullers-projects.vercel.app/. Hero preservado em 320/390, fonte 200% e menu testados nessas larguras. Matriz final desktop/tablet pendente. Usuário autorizou R09. |
| R09 | Trabalhos selecionados; foto + trecho Gabi, duas capturas reais Jackeline/Braghin, composição própria, textos fundamentados nos READMEs. URL do Braghin corrigida. | preview/r09-trabalhos; 2b3bfa3; https://heuller-5ngtdz4ev-heullers-projects.vercel.app/. HTTP e integridade verificados; QA integral pendente. Usuário autorizou R10 com correção do print Jackeline. |
| R10 | Estudos individuais, contexto/desafio/decisões/percurso/entrega, navegação entre casos, CSS compartilhado, captura Jackeline mobile. Ateliê Web 1.6.2: dúvidas relevantes e até cinco perguntas por rodada. | preview/r10-estudos; 294a49b; https://heuller-iw2o1couz-heullers-projects.vercel.app/. HTTP e hashes verificados, QA visual integral pendente. Captura mobile rejeitada pelo usuário. |
| R10.1 | Substituição localizada da captura Jackeline pela desktop fornecida pelo usuário, nas duas apresentações; proporção original; Gabi, Braghin, flor e demais partes preservadas. | e913b6e; https://heuller-cj7rleuyo-heullers-projects.vercel.app/. HTTP 200, arquivo 61088 bytes. Usuário aceitou manter por enquanto e autorizou R11. |
| R11 | Home ganha seção “O que podemos criar juntos”, duas frentes principais e quatro complementares; método “Da informação à experiência”, cinco etapas: investigar, organizar, criar, construir, verificar e entregar. Página própria de serviços e links do índice; sem cartões genéricos. Preços e contratação direta para etapa própria. | preview/r11-servicos; 33356a8; https://heuller-l5kzbl88x-heullers-projects.vercel.app/. Casos e manifesto preservados por comparação de código; novos componentes testados em Chromium 320/390/768/1440 e texto raiz 200%. Teste home local baseado na R08 para componentes, não R11 inteira; inspeção integral hospedada pendente. Proprietário vai avaliar, não aceitou ainda. |
| R11 — memória operacional | Antes de comentar a prévia, proprietário solicita arquivo de contexto desde o início e atualização rodada a rodada, mais reforço de consultas de alinhamento no plugin. | Esta entrega documental. Nenhuma alteração visual, de produção ou antecipação R12. |

## 7. Próximas etapas e gates

- R11: recolher avaliação, registrar cada comentário e corrigir somente o necessário. Não declarar aprovação sem resposta.
- R12: narrativa de trajetória e qualificações em dois níveis no site, sem PDF; verificar datas, credenciais, materiais e autorização de publicação. Evitar parecer currículo escolar ou lista dispersa. R13: contato/briefing opcional e percurso comercial; confirmar canais e tratamento de dados. R14: Atlas com metadados/filtros; R15: laboratório com experiências reais; R16: orquestração visual/editorial/temporal; R17: auditoria de UX/UI, acessibilidade, desempenho, responsividade, SEO, segurança, lançamento autorizado. Núcleo comercial R13 pode ser publicável somente com gate específico e aprovação.
- Pendências acumuladas: direitos de reutilização pública dos ativos; captura autêntica de Gabi; vídeos de portfólio ainda não produzidos; auditoria integral da R11 hospedada e regressões desktop/tablet, teclado, toque, fallback, movimento reduzido, reflow, leitores de tela/axe e desempenho de rede; canais comerciais e currículo a verificar. Não afirmar conformidade WCAG, conversão ou resultado de clientes.
- Por entrega: baseline e diff, revisão de composição mobile/desktop, testes reais e evidências quando disponíveis, proteção preservada, deploy candidato, documentação, contexto atualizado e aceite humano. Respeitar decisões recentes e apontar qualquer hipótese ou limitação.

## 8. Registro incremental — formato

Acrescentar uma entrada por rodada relevante, sem apagar a cronologia acima.

### AAAA-MM-DD — Rxx(.y) — título
- Pedido e contexto:
- Decisões / feedback (aprovado, rejeitado, pendente):
- Mudanças efetuadas / arquivos:
- Branch / commit / preview / deployment:
- Evidências verificadas e limitações:
- Próxima ação autorizada / perguntas:
- Estado da entrega:

### 2026-12-14 — R11 — criação do contexto vivo
- Pedido: consolidar tudo desde o início; atualizar a cada entrega/rodada e instruir Ateliê Web a consultar e manter memória; reforçar perguntas de alinhamento (máximo cinco).
- Estado: R11 entregue em prévia protegida; proprietário vai conferir. Não alterar interface, não iniciar R12, não publicar.
- Mudanças desta rodada: CONTEXT.md criado na branch R11, referência estável context criada no commit f1bada8bb91d81ea85ae8197367090e599f3a082, protocolo incorporado ao Ateliê Web 1.6.3 (release splugrel_6b1ff6cc323c8191997789855e3b78b8). Leitura posterior do plugin confirmou os dois manifests 1.6.3 e regras de contexto e alinhamento. Sem testar uma nova sessão independente do plugin; comportamento futuro depende de acesso ao GitHub e execução das instruções.
- Base documental: decisões da conversa, README, DESIGN, SITE, ROADMAP, CONTENT, DECISIONS e HANDOFF da R11. R01/R02 e handoff inicial reconstruídos com limites explicitados. Próximo: aguardar avaliação R11 e registrar o retorno.

### 2026-12-14 — R12 — sobre e currículo
- Pedido: proprietário autorizou prosseguir para R12; manter R11 e identidade Floração, sem inferir homologação integral.
- Mudanças: perfil da home ampliado (minicurrículo aprovado preservado), sobre.html com narrativa, experiência, formação e cursos; currículo formal PDF de uma página e fonte de impressão; links e estilos locais. Contatos reservados à R13.
- Fonte: currículo HTML fornecido anteriormente, atualizado em maio de 2026; dados transcritos e adaptados ao posicionamento aprovado, sem reabrir temas pessoais. Período UFG 2015–2018 conforme documento, confirmar data de conclusão/colação; não afirmar conclusão de Avaliação Sensorial de Bebidas, então em andamento. Período INSS omitido até confirmar. Vínculos e formação em curso sujeitos à revisão do proprietário. Não atribuir título acadêmico inexistente. Textos autobiográficos são propostas editoriais.
- Decisões do implementador: currículo formal de uma página, sem telefone/e-mail; sem novo retrato, sem bibliotecas na experiência web. PDF protegido, fonte textual reproduzível no GitHub. Previews e auditoria a registrar após implantação.

### 2026-12-14 — R12 — implantação e consulta de alinhamento
- Pedido: disponibilizar a prévia R12 no Vercel; proprietário perguntou se há questões de alinhamento.
- Entrega: https://heuller-63tmirepa-heullers-projects.vercel.app/; dpl_ENQk6q5LGtjQ5PfbVKP89AFzUJms, staging READY. Código da home anterior ao perfil e JS idênticos à R11; CSS anterior mantido; páginas antigas reutilizadas literalmente do deploy R11. SSO ativo para todos os deploys, noindex. Nenhuma promoção de produção.
- Verificação: home 200, FNV-1a 4187550b/460124 bytes; sobre.html 200, 9a85b297/6679; about.css 200, 8117ec00/241932; currículo PDF 200, 197876 bytes, tipo application/pdf. Serviços e três casos 200. Auditoria visual integral hospedada e QA final após ajustes permanecem pendentes; não confundir HTTP com homologação.
- Perguntas de alinhamento a apresentar (até cinco): (1) prioridade identitária entre direção criativa e profissional da informação; (2) peso da gastronomia na biografia e no currículo; (3) inclusão de retrato real na página Sobre versus composição exclusivamente tipográfica; (4) confirmação do período UFG 2015–2018 e conclusão/colação em 2018 ou 2019; (5) confirmar se Gastronomia continua em curso e se Avaliação Sensorial de Bebidas foi concluída. Não inferir respostas. Manter contatos para R13. Aguardar avaliação e autorização antes de próxima etapa.

### 2026-12-14 — R12.1 — alinhamento editorial
- Pedido e decisões: posicionamento principal “profissional da informação especializado em comunicação e criação digital”; gastronomia como território de pesquisa e repertório criativo, currículo específico para vagas gastronômicas pode ser elaborado futuramente. UFG 2015–2018; não exibir ano da colação. Gastronomia desde 2025, em curso, sem nome da instituição no site ou currículo. Avaliação Sensorial de Bebidas do Senac concluída, sem inventar data. Retrato real autorizado em princípio; proprietário enviará fotos posteriormente, sem fabricar retrato nem inserir placeholder. 
- Intervenção: revisão textual localizada de site/index.html, site/sobre.html, site/curriculo-print.html e PDF, DOCUMENTS.json atualizado. Identidade, CSS, flor e demais páginas preservados. PDF regenerado com fontes originais, 1 página A4, texto extraído e render inspecionado; nenhuma inclusão de contato direto. 
- Pendência: avaliação da R12.1 e retrato real; R13 só após autorização. Não repetir perguntas respondidas. Implantação a confirmar nesta rodada.

### 2026-12-14 — R12.1 — verificação e entrega
- Prévia protegida: https://heuller-b92llp377-heullers-projects.vercel.app/; deployment dpl_67R5heNS4HAEmNzXXPs5nNzDdJxU; READY/staging. Home e Sobre HTTP 200, posicionamento atualizado e instituição de Gastronomia omitida; Sobre confirma período UFG e curso sensorial concluído. PDF 200, application/pdf, 194582 bytes; SHA256 em DOCUMENTS.json. Serviços e três estudos de caso HTTP 200. CSS e páginas anteriores reutilizados sem mudanças; alteração da home restrita a título e perfil.
- Currículo renderizado em Chromium local, 3 fontes carregadas, A4 de uma página, texto extraído e imagem inspecionada. Auditoria visual integral da prévia hospedada ainda pendente. Nenhuma promoção, contato direto ou alteração de proteção. Todas as cinco perguntas anteriores respondidas; não há dúvida impeditiva para esta revisão. Retrato futuro, R13 após autorização.

### 2026-12-14 — R12.1 — revisão da estratégia de apresentação profissional
- Feedback do proprietário: não deseja currículo profissional anexado em PDF no portfólio. Prefere seção Sobre com principais qualificações na própria interface, podendo haver página interna de aprofundamento. Esta decisão supersede a camada de PDF público prevista no briefing inicial/R12; não confundir com proibição de currículo privado para candidaturas.
- Direção recomendada: dois níveis de leitura (síntese na home e página Sobre aprofundada), com identidade profissional, formação UFG 2015–2018, experiência, competências, qualificações selecionadas e cursos complementares. Gastronomia permanece território de pesquisa; retrato real futuro. Organizar credenciais por pertinência, sem transformar Sobre em lista burocrática. Relacionar competências a projetos e serviços reais.
- Próxima intervenção proposta R12.2: retirar links, chamadas e PDF do novo deployment, atualizar exportador/manifests e documentação de arquitetura para não depender do arquivo; preservar histórico anterior protegido e demais seções. Não reintroduzir currículo anexado sem decisão expressa. Nesta rodada apenas alinhamento e registro documental: R12.1 no Vercel permanece inalterada, revisão de interface ainda não executada. R13 não autorizada.

### 2026-12-14 — R12.2 — apresentação profissional integrada
- Proprietário autorizou implementar a retirada do currículo PDF. Dois níveis: síntese na home e aprofundamento em Sobre. Home: chamada única para trajetória e qualificações; UFG 2015–2018 e experiência desde 2019. Sobre: navegação para qualificações, vínculos com serviços e projetos reais, UFG antes da Gastronomia, cursos e trajetória preservados; encerramento com acesso a trabalhos e serviços. Sem retrato provisório.
- Arquivos: site/index.html, site/sobre.html, site/about.css, tools/portable.py e documentos de continuidade. DOCUMENTS.json e fonte de impressão removidos da árvore ativa; PDF permanece apenas em histórico anterior protegido, não no novo deploy. Exportador não depende de PDF e rejeita saída que ainda o contenha. Sem alteração à flor, projetos, serviços, método, contatos ou produção. Validação estática de âncoras e ausência de chamadas PDF; QA visual e deploy a registrar.

### 2026-12-14 — R12.2 — verificação e entrega
- Prévia: https://heuller-bn24o75jd-heullers-projects.vercel.app/; dpl_91BJ2Nw8JU9ed8rj6PcfZGh2UagK; staging READY. Home, Sobre, serviços, três casos e about.css HTTP 200. Ausência de links PDF e presença das qualificações verificadas no HTML hospedado. /curriculo-heuller.pdf retorna 404. Novo deploy não contém PDF. CSS anterior preservado, acréscimo restrito à página Sobre; home anterior à seção de perfil idêntica. Validação estática de âncoras; inspeção visual responsiva em navegador e auditoria integral hospedada pendentes. Sem mudança de produção, proteção ou clientes. Não há pergunta impeditiva nesta revisão; aguardar avaliação e autorização R13.

## 2026-12-14 · Redesenho da experiência — R13

- Pedido de continuidade com ampla liberdade de direção visual, preservando o conceito e a animação da flor. A R13 desta branch corresponde ao redesenho. O escopo futuro do Atlas e os canais comerciais seguem pendentes.
- Base R12.2 `f6d557d3e139caabb9a4b6f6bf3657ec74b819a9`. Implementação `83b65c90cb0f11125ad88e836b4d1d9cda743b6a` em `preview/r13-floracao`. Alterações em site/, tools/, README e DESIGN. Páginas estáticas, tipografia DM Sans livre com licença própria, paleta clara e escura, menu responsivo, grade/lista, método expansível, flor original e comando de repetição.
- Acesso local à R12.2 sem o pacote privado. A URL protegida pediu autenticação. Capas vetoriais autorais substituem provisoriamente os espaços de mídia. Nenhuma nova captura atribuída a clientes. Manter os registros históricos dos originais, especialmente Jackeline. Sem retrato inventado ou divulgação de contato ainda não confirmado.
- QA local Chromium. Seis páginas em 11 larguras de 320 a 1920 px, 29 destinos internos, tema, teclado, menu, grade e lista, método, movimento reduzido, desenho e repetição em Canvas e SVG sem JS. Axe-core 4.10.3 nos recortes de 390 e 1280 px não detectou violações nas regras selecionadas. Inspeção visual por amostragem e navegação móvel emulada. Sem homologação em aparelho físico ou auditoria completa de acessibilidade.
- Entrega local em HTML de demonstração e ZIP estático. Nenhum novo deployment na Vercel. A integração automática permanece desligada. Próximas decisões do proprietário incluem avaliar a direção, indicar o canal profissional autorizado e disponibilizar os originais para eventual reintegração privada. Não publicar em produção.

## 2026-12-14 · Prévia Vercel R13

- Heuller solicitou a implantação de prévia. Pacote de 17 arquivos extraído com tools/portable.py da branch preview/r13-floracao em 48e7dc151d5c0b8cb897d23fa4eadabd72f837f7. Código inalterado.
- Projeto heullers-projects/heuller, ambiente preview, READY, dpl_5XYoRu4jB4KDEbZztmsFL3iLs9YN, https://heuller-hjj42f901-heullers-projects.vercel.app/. Esta é a prévia vigente.
- Testes locais do pacote com tools/check.py e axe-core, seis páginas e 29 destinos internos sem erros. Verificação autenticada dos 17 arquivos hospedados com HTTP 200 e SHA-256 conforme a origem após descontar o script de prévia injetado pela Vercel no HTML. Acesso anônimo redirecionado. Credencial de automação criada automaticamente pelo CLI para a verificação revogada e ausência confirmada. SSO em todas as implantações e produção conferidos, sem alteração.
- Próximo passo é a avaliação da R13 por Heuller. Sem promoção para produção ou alteração de domínio.

## 2026-12-14 · R14 Exposição

- Heuller gostou da direção da R13 e pediu uma auditoria das convenções visuais de SaaS, mais personalidade e movimento, sobretudo nos projetos. Sem aceite da R14 ou autorização de produção.
- Base 1af085eca519eddb2323e0e3da464b8c036bc4c9. Implementação b85ba8ca4958e16c9629eca793534a0da986fd9b na branch preview/r14-exposicao. Alterações em site/, tools/, README, DESIGN e AUDITORIA-R14.md. Mantidos desenho, cores e animação de Floração. Exposição com três gravuras em movimento, índice, livro em Serviços, perguntas no Método e revisão editorial nas seis páginas. A associação entre Canvas e serviço de IA foi retirada.
- Prévia Vercel READY, https://heuller-rf43ob90d-heullers-projects.vercel.app/, dpl_39zi6xTpgLUeV2J1ZDzBqG16vy1s. Metadados e SHA-256 dos 18 arquivos relidos pela API conferem com o pacote. Acesso anônimo redirecionado, SSO preservado e produção inalterada. Sem teste visual dentro da sessão autenticada da Vercel.
- Chromium local, 6 páginas, 11 larguras, 29 destinos internos, axe-core nas regras selecionadas, interação, teclado, movimento reduzido e controles temporais em 1366 e 390 px. Gravação local do percurso desktop. Ver relatório para limites. Próximo passo é ouvir a avaliação de Heuller, confirmar o canal profissional e a disponibilidade de imagens autorizadas. A R13 continua acessível para comparação.

## 2026-12-14 · R15 Páginas internas

- Heuller avaliou a R14 positivamente e pediu a mesma dedicação nas outras páginas. As duas capturas de Serviços no celular mostravam leitura longa, repetição e o fechamento sem respiro. A avaliação da R15 está pendente.
- Base 3ee7494c2bab86c820daf9130aa2fce66cf84c85. Implementação 04903ab2a18ebee10ac3867f1b1440a5010773ea na branch preview/r15-internas. Serviços ganhou Camadas, índice expansível por área, método ilustrado e espaçamento da proposta. Sobre ganhou Intervalo, prática, linha do tempo e formação complementar expansível. Os estudos de Gabi, Carlos e Jackeline têm narrativa revista, paletas, desenhos animados, percurso de leitura e acesso ao projeto seguinte. Mudaram os cinco HTML internos, inside.css, inside.js, tools/portable.py, tools/internals.py, DESIGN.md e README.md. Capa, flor e arquivos compartilhados da R14 intactos.
- Recuperados três arquivos da prévia protegida R12.2 pelo projeto do proprietário, conferidos com ASSETS.sha256 e CAPTURES.json. A foto da torta e as capturas de Carlos e Jackeline foram incluídas sem recorte nem recompressão na exportação protegida, com ampliação. As capturas são de arquivo. O GitHub e a exportação padrão de 19 arquivos continuam sem essas mídias. Não há autorização para publicação pública delas.
- Vercel READY em https://heuller-hk2x7t8qy-heullers-projects.vercel.app/ · dpl_BzvvfRdt6DB8AFhwaXJZENCS3NsR. Confronto via API dos 22 arquivos com SHA-256 igual ao pacote de prévia local. Os cinco HTML internos e os três registros devolveram 302 no acesso anônimo. SSO em todas as implantações e produção dpl_8wgQ6TeK5X4UM17u7wWqdiBfpWzN preservados.
- Verificação local em Chromium nas duas exportações com tools/check.py e tools/internals.py. Seis páginas, 11 larguras de 320 a 1920 px, 29 destinos internos, regras selecionadas do axe-core, interação em 390 e 1280 px, tema escuro, links profundos, detalhes, repetição e movimento reduzido, ampliação e Escape no pacote com registros, navegação sem JS amostrada em 320 px. Corrigido o contraste dos números de Gabi. tools/motion.py na versão protegida em 390 e 1366 px. Conferência visual por capturas locais, sem teste em aparelho físico ou visita autenticada à prévia pelo navegador.
- Próximo passo é ouvir a avaliação das cinco internas, em especial a leitura de Serviços no celular. Seguem em aberto os canais profissionais e as permissões de uso público de materiais. Sem promoção para produção ou alteração da main.

## 2026-12-14 · R15 aprovada, merge e publicação

- Heuller aprovou a R15, solicitou merge, publicação e recuperação ou desenvolvimento do plano restante. Confirmou autorização para exibir no site a foto da torta e as capturas de Carlos e Jackeline. Pediu para esperar Contato e manter noindex. Os arquivos de mídia não foram enviados ao repositório.
- Merge direto na main, 226fff7be68caed1b1ad14d233ba70d3ac0226f7, base 1e0c3c52274199ba7855faa588a0137781049450 e candidata preview/r15-internas 9dd2444827fb5c145bf2eb8803e3f12d2531f1d1. Mesma árvore do candidato. Registro das verificações em HANDOFF.md e das somas em RELEASE-R15.sha256.
- Produção READY em https://heuller-iota.vercel.app/ · dpl_B8X7Na9P8Kj3eTZsdYEyp1BHvxR9. Os 22 arquivos são idênticos aos da prévia dpl_BzvvfRdt6DB8AFhwaXJZENCS3NsR. Verificação pela API e por SHA-256 via HTTPS, HTTP 200 na raiz e nos 22 arquivos. Autenticação da Vercel alterada de todas as implantações para prod_deployment_urls_and_all_previews somente após confirmar a produção. Prévia e endereços individuais atual e anterior retornaram 302 sem login. Sem mudança de DNS ou liberação da indexação.
- Chromium local, 11 larguras, seis páginas, 29 destinos, regras selecionadas de axe-core, testes das duas exportações. Verificação no domínio público a 390 e 1366 px nas seis páginas em movimento reduzido. Sem aparelho físico, leitor de tela ou dados de campo.
- ROADMAP.md preserva o plano diretor e separa dois marcos. Primeiro, completar o percurso comercial com Contato e revisar a descoberta. Depois, Atlas, Laboratório e revisão integrada. Atualizados README, HANDOFF, CONTENT, DECISIONS, CAPTURES e descrições de ajuda das ferramentas. A nova exportação confere com o manifesto publicado.
- Próxima decisão de Heuller é o canal principal e o dado profissional autorizado para Contato. Sem autorização para envio de mensagens, remoção de noindex, alteração de domínio ou nova publicação. Não presumir que os números das etapas históricas coincidem com os das revisões visuais.

## 2026-12-14 · Plano de auditoria e enriquecimento visual

- Heuller concordou com o plano geral e pediu um plano dedicado à qualidade visual, de acordo com Ateliê Web, engenharia de design e frontend, UX e UI. O aceite do plano geral não constitui aprovação das novas hipóteses visuais.
- Plano em PLANO-VISUAL.md, referenciado por ROADMAP.md e README.md, commit de documentação 02d9d2fbb2630314c705e8778ccf5c44f02cfda7 em main. Resumo ilustrado em PDF entregue na conversa, fora do repositório. Referência R15 em produção, commit 226fff7 e implantação dpl_B8X7Na9P8Kj3eTZsdYEyp1BHvxR9. Nenhuma edição do site, prévia nova ou alteração de proteção e indexação.
- Origem pública validada por SHA-256 dos 22 arquivos e raiz. Capturas nas seis páginas em Chromium 156, 390 × 844 com toque emulado e 1366 × 840, DPR 1, tema claro, movimento reduzido. Amostra visual e estilos computados para planejar a auditoria. Sem novos ensaios de movimento normal, aparelhos físicos, leitores de tela ou sessões com participantes nesta rodada.
- Proposta para a primeira rodada de auditoria é observar a jornada da capa aos estudos e serviços, incluindo a hipótese de aproximar a foto da torta da explicação pedagógica no caso de Gabi. Manter a R15 como opção. Validar antes de estender a outros trabalhos. Contato continua sendo a próxima entrega do plano geral e depende do canal escolhido por Heuller. Nenhum redesenho ou publicação adicional autorizado nesta rodada.

## 2026-12-15 · Estudo de movimento de Floração

- Heuller solicitou incluir o refinamento da arte da flor no plano visual, com exploração de animação e modelagem. A orientação histórica de preservar a fórmula continua valendo na R15 publicada. O pedido abre a exploração independente de alternativas. O usuário pediu a retomada após interrupção. Os arquivos foram recuperados e conferidos.
- PLANO-VISUAL.md atualizado em main, commit 6bd0831cbe9438ebd79a07a42b3092beffa6f0c6. Nenhuma mudança em site/, nos serviços de hospedagem ou na indexação. Referência em produção 226fff7, sem novo deploy. O estudo Desdobramento conserva 34 pétalas, 13 nervuras, passo 2,4 rad e duração 3,2 s. Aplica projeção ortográfica em Canvas 2D, dobra progressiva a partir da base, torção, defasagem e sombreamento.
- Materiais da conversa fora do GitHub público, Floracao-Estudo.html com fonte local e comparador sincronizado, Floracao-Desdobramento.mp4 em 1080 × 1080 a 30 fps com 123 quadros e Heuller-Plano-Visual-Floracao.pdf com 8 páginas. Comparador testado isoladamente em Chromium, larguras 320, 390, 768 e 1366 px, controle de tempo, pausa e término, teclado, tema escuro e mudança para movimento reduzido. Vídeo decodificado integralmente e páginas do PDF inspecionadas.
- Pendente avaliar com Heuller a abertura e o estado final. A amostra combina geometria, cor e tempo. Isolar as variáveis antes de eventual teste na composição da capa. A integração, os gestos da capa, a versão de contingência e o desempenho em aparelhos físicos continuam por validar. Sem autorização de substituição ou publicação.

## 2026-12-15 · R16 Desdobramento integrado à capa

- Heuller gostou do estudo e autorizou aplicar a nova flor. Implementação 501fb3370b688f1ece54700cc0d0e9f891bfe317 sobre afe71e9ecbdc99daf3a0c21470d351c452c65a7e em preview/r16-floracao. A solicitação foi interpretada como integração à capa. A confirmação de merge e publicação no domínio foi solicitada separadamente conforme README.
- Entre os 22 arquivos da versão completa, apenas site/flor.js e site/flor.svg mudaram. Mesma geometria do estudo, abertura de 3,2 s em camadas, gesto horizontal, toque, Enter, espaço, repetição, pausa fora da tela, repouso e preferência por movimento reduzido. O SVG de contingência é gerado pelo mesmo modelo. Acrescentados tools/flower-svg.mjs e tools/flower.py, atualizados tools/portable.py, README, DESIGN e PLANO-VISUAL.
- Prévia Vercel READY, https://heuller-jabwja87a-heullers-projects.vercel.app/ · dpl_HrtcCrzP2QrFPQgcy4qZubnXa1SJ. Os 22 arquivos conferem por SHA-256 via API. Acesso anônimo redirecionado com 302, sem inspeção autenticada pelo navegador. Produção R15 confirmada em dpl_B8X7Na9P8Kj3eTZsdYEyp1BHvxR9. Sem edição de domínio, acesso ou indexação.
- Em Chromium local, comparação direta com Floracao-Estudo.html em posição neutra a 0, 320, 1000, 1800, 2300, 2930 e 3200 ms. Desenhos idênticos nos 14 comparativos em 390 e 1366 px. Quadro final efetivo também conferido. Capturas com temas claro e escuro e sem JavaScript. Testes de pausa, retorno, gestos, redução de movimento, alternativa sem Canvas, seis páginas, 11 larguras, 29 destinos internos, axe-core nas regras selecionadas, controles temporais e interações internas. Vídeo local com tempo controlado da capa em 390 × 844 emulado, DPR 2, entregue na conversa. Desempenho em aparelhos físicos não medido.
- Próxima decisão é a publicação da R16. Contato permanece a próxima funcionalidade do plano geral.

## 2026-12-15 · R17 Contato e início do marco 1

- Heuller elogiou a capa com a nova flor e pediu a revisão da atualização do Ateliê Web antes de retomar o plano. Consultado o Ateliê Web 1.7.0 e aplicado o guia R08 para repetição e recuperação de tarefas, comparação de ícones e escolha de técnica de movimento. Ver AUDITORIA-R17.md e DESIGN.md na branch de trabalho.
- Heuller indicou WhatsApp e Instagram para exibição no site. WhatsApp primeiro pela ordem informada, Instagram alternativo. Os valores entram por configuração JSON externa em tools/portable.py com --contact. Não versionar o arquivo nem o HTML com os canais preenchidos. Usar também --private-media com os três originais autorizados. Ver README da R17.
- Implementação 53b97ee998fa3cd7dadc0115a6aa79e655951180 em preview/r17-contato, sobre 62b4b47634032db15d61658a4db2dcfd9f543f1d. Criados Contato, a gravura de selo animado e o roteiro local. Adicionados acesso pelo menu e chamada nas seis páginas, além do encaminhamento por área nos seis serviços. Flor da R16 preservada. Atualizados testes, exportação e planos.
- Prévia Vercel READY em https://heuller-p9gub5szv-heullers-projects.vercel.app/contato.html · dpl_DHnKRq2qZB2kSaDo4vNniDCKyyLz. Os 25 arquivos conferem por SHA-256 via API. Resposta anônima 302. Sem inspeção autenticada no navegador. Produção R15 confirmada em dpl_B8X7Na9P8Kj3eTZsdYEyp1BHvxR9. Sem mudança de acesso, domínio ou indexação.
- Chromium local, sete páginas, 11 larguras, 32 destinos internos e regras selecionadas do axe-core. Testados os estudos, páginas internas, flor e Contato. Em 390 e 1280 px, roteiro, revisão, troca de área, recuperação de texto, vazio, mensagem longa, cópia negada e permitida em simulação, destinos sem JavaScript e redução de movimento. Capturas da página em celular emulado e computador entregues fora do repositório.
- O teste interceptou a abertura do WhatsApp. Nenhum envio realizado nem recebimento confirmado. Próximos passos incluem abrir os canais em aparelhos reais, confirmar o recebimento de uma mensagem com autorização, revisar credenciais e escopo e concluir a auditoria do marco 1. Aguardar aceite de Heuller para merge e produção. A liberação dos buscadores é uma decisão separada.

## 2026-12-15 · R18 · Início da auditoria visual

- Heuller autorizou avançar automaticamente de uma rodada à próxima, com prévia ao fim de cada uma e manutenção contínua desta memória. Aplicar PLANO-VISUAL.md na ordem. Variantes ficam em avaliação até a revisão de Heuller. Sem autorização de publicação, indexação, mensagens de teste ou pesquisa com terceiros.
- Base 8060dc1f39e99e34237030b610f8c8a3b6c5d558. A exportação completa confere com os arquivos da R17 já verificados na Vercel. Incluímos a sétima página, Contato. A primeira comparação editorial será em Gabi. A próxima ação é documentar a leitura da versão atual.

## 2026-12-15 · R18 · 01 · Primeira leitura

- 08cff074934de184b6bc51900368aefa8dfd68b1 · dpl_6KyeQuavCXPefjTJpsbaF7ws2VDC · https://heuller-haeo8xxkn-heullers-projects.vercel.app/caderno.html · READY. Os 54 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Fixada R17 completa. AUDITORIA-R18.md reúne a medição dos títulos e da oferta. Caderno interativo com 28 capturas das sete páginas em dois temas e tamanhos. Fluxo e animação ainda precisam de ensaios separados.
- Próxima etapa autorizada, testar retorno pela Exposição e pelo Índice, foco, método, leitura de Gabi e passagem para Serviços e Contato.

## 2026-12-15 · R18 · 02 · Jornadas

- d23bfa0f936331312b70ada6e832fcacb5ed00dd · dpl_G5RR1fqJTEo9gT3whiina7kFSUSW · https://heuller-h7fr52i75-heullers-projects.vercel.app/caderno.html · READY. Os 30 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Evidências e rotas em AUDITORIA-R18.md. Voltar de Carlos pelo Índice reabriu a Exposição com Gabi em 390 e 1366 px. O rodapé também voltou ao início da coleção. Método estável, foco devolvido ao fechar fotografia, assunto recebido em Contato.
- Próxima ação, comparar alternativas de direção para Gabi e oferta da capa. Corrigir o retorno na integração. As decisões visuais são provisórias.

## 2026-12-15 · R18 · 03 · Direção de arte

- 49b78f388d8d0a1d914407124ed3c7b25221dd6e · dpl_8KhumWvSgEBFwLCukAhB8jE4pHQH · https://heuller-q8gyht14x-heullers-projects.vercel.app/caderno.html · READY. Os 39 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Comparador de Gabi com a R15, opção A de legenda e opção B com foto junto à pergunta, cerejas originais e acesso à decisão de galeria. Estudo separado de ênfase na oferta da R17. Fontes, limites e critérios no relatório. Sem alteração do site de produção ou dos originais.
- Próxima ação, integrar provisoriamente B em Gabi, revisar o fluxo de teclado e corrigir a volta aos projetos. Sem extrapolar o experimento aos outros dois casos nem presumir preferência de Heuller.

## 2026-12-15 · R18 · 04 · Interface candidata

- d209a8e9a4bdad4d3b31d06b94a96443cc3218f1 · dpl_Ei7baMv4QqPnRoQsoTekyMfhUY6K · https://heuller-7kzyzz3w7-heullers-projects.vercel.app/caderno.html · READY. Os 30 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Mudanças em site/gabi.html e inside.css, navegação em exposicao.js, inside.js e rodapés, vínculo em Sobre e peso da oferta em style.css. tools/visual.py verificou retorno com foco por navegador e rodapé, diálogo, aba seguinte, sete páginas em 13 larguras e limiares da pilha. Foto, gravuras dos outros casos e flor preservadas.
- Próxima ação, resolver transbordamento na capa com espaçamento ampliado, repetir auditoria de regressão, medir em laboratório e gravar os dois modos de movimento.

## 2026-12-15 · R18 · 05 · Revisão visual completa

- 11517b2d0596e3f38b2d82e02c7a86def18aa7c8 · dpl_5ReViuBz4XPn2BCq3NRmNtK6uCgh · https://heuller-nx4jjvkr0-heullers-projects.vercel.app/caderno.html · READY. Os 35 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Cinco rodadas de PLANO-VISUAL.md executadas em prévias, sem merge, publicação, alteração de noindex ou envio. O caderno da etapa 05 abre as comparações e dois vídeos. A raiz da mesma prévia mostra a candidata. Os 25 arquivos do portfólio foram separados dos materiais de revisão. AUDITORIA-R18.md, README e PLANO-VISUAL atualizados. O contexto estável acompanha a branch de trabalho.
- Correções em site/index.html e style.css para texto ampliado, menu e rolagem com teclado. tools/visual.py verificou modo, foco, volta e refluxo. Sete páginas, 13 larguras, 37 destinos, dois temas, regras selecionadas do axe-core, ensaios sem JavaScript, sem fonte e sem SVG, diálogo e teclado. Houve cancelamentos intermitentes de transição em navegação automatizada rápida. A verificação final de percursos completos passou. Medianas de LCP inicial na candidata em laboratório local de 596, 532 e 536 ms para capa, Gabi e Contato. Sem estimativas de campo.
- Próximo passo, revisão de Heuller da oferta da capa, do estudo B em Gabi e da volta pelo Índice. Não houve aceite da proposta nem ensaio com participantes. Manter Carlos e Jackeline como referência até decidir sobre Gabi. Continuam pendentes testes físicos, leitor de tela, zoom real, confirmação de contato autorizada e decisões separadas para produção e indexação.

## 2026-12-15 · R19 · Retomada dos estudos

- Heuller gostou da R18 e pediu a continuidade dos refinamentos visuais. Manter o estudo B de Gabi como referência e seguir PLANO-VISUAL.md em cinco etapas com prévias protegidas. Avaliar Carlos e Jackeline individualmente. Sem pedido de merge, publicação ou mudança de indexação.
- Base 3b025475f5aa85e29fdf552f43c8abe970a8de3d. Os 25 arquivos da exportação local conferem com a candidata R18. Próxima ação, registrar a leitura das duas páginas em ambos os temas.

## 2026-12-15 · R19 · 01 · Leitura das duas páginas

- b2894c9a87ead6d461c18dde4e2f80c92c517394 · dpl_JCZcwGG6MAGVbiqiPPYvbLrdhL9Q · https://heuller-17mulgac5-heullers-projects.vercel.app/caderno.html · READY. Os 34 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Os dois estudos repetem o mesmo esqueleto na R18. Aberturas medidas em 390 × 844 e 1366 × 840, dois temas, movimento reduzido. O caderno permite alternar telas e temas.
- A seguir, revisar a passagem da capa à autoria, a abertura dos registros e a volta ao teclado.

## 2026-12-15 · R19 · 02 · Autoria e ampliação

- d4c3644c0c53f6810f0adb2701c4a363c1abcdf7 · dpl_574Df4EoCTp2SQ5CaMYKMMJ8T6vS · https://heuller-r7ld39e09-heullers-projects.vercel.app/caderno.html · READY. Os 34 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- A única ação na abertura levava aos sites dos clientes. Diálogos e recuperação de foco aprovados nos testes locais. Manter a ampliação original e implementar entrada explícita para a leitura.
- A seguir, comparar a referência com um cartaz de duas entradas e uma composição com pausa gráfica entre retrato e texto.

## 2026-12-15 · R19 · 03 · Cartaz e pausa

- 30955c69179559f21b68c65c347be41bc0e431fb · dpl_35rPs54ZkMWHeN3pVPLtbXm8aUn3 · https://heuller-ku4j7jjls-heullers-projects.vercel.app/caderno.html · READY. Os 52 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Comparador R18 e R19 em 390 e 1366 px e dois temas. Cartaz de Carlos com Anton e três bebidas, seleção de exemplos de serviço ou bebida. Jackeline com Instrument Serif e captura integral maior, seguida de arcos. Os estudos isolados ainda não são decisões aprovadas.
- A seguir, integrar os estudos na candidata e validar dimensões, teclado, ampliação e movimento.

## 2026-12-15 · R19 · 04 · Integração dos estudos

- cc084e2ef5d970a058324ad8a00bd394f9cf4a8e · dpl_DKGcQJyptNqnQXCrYQS3Tia4qqyp · https://heuller-nv3j2m7xl-heullers-projects.vercel.app/caderno.html · READY. Os 36 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Integrados site/braghin.html, jackeline.html, estudos.css, tipografia local licenciada e animações em inside.js. tools/portable.py exporta 31 arquivos completos. tools/studies.py passou nos dois tamanhos, com e sem JavaScript e sem fontes no segundo cenário. Comparação de telas em 320, 390, 761 e 1366 px.
- Próxima ação, reduzir a repetição de arcos em Jackeline, conferir o conjunto e registrar os movimentos e a avaliação de laboratório.

## 2026-12-15 · R19 · 05 · Revisão integrada

- e60a7885dcd1a2b4f833c52608fc5b97d98dacda · dpl_8wRvz9LmVGE4tgkAQ5k2jv3d5yDK · https://heuller-bj5uedia6-heullers-projects.vercel.app/caderno.html · READY. Os 38 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Ramo e nervuras em Jackeline, escolha de Carlos estável em 13 larguras. Caderno com quatro capturas e dois vídeos. Os 31 arquivos da exportação completa foram comparados à candidata. Registro técnico em AUDITORIA-R19.md.
- Na simulação local, LCP mediano passou de 700 para 856 ms em Carlos e de 640 para 696 ms em Jackeline. Transição cancelada intermitentemente na automação rápida de Contato. Teste de links separado da troca de movimento. Sem envio real. Falta avaliação em aparelhos físicos e leitores de tela.
- Próximo passo de direção, revisar os dois estudos em conjunto com Gabi. Sem merge, alteração da produção ou liberação da indexação nesta rodada.

## 2026-12-15 · R20 · 01 · Sobre e a pesquisa

- 49fb3ad06b161948c8f0223226ccde40ebe295bf · dpl_H1gBiSZYKZcSLfLJfX1qvd7mSoC2 · https://heuller-b68p43ofd-heullers-projects.vercel.app/sobre.html#pratica · READY. Os 32 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Base c26f02f da R19. Sobre recebeu uma gravura de laranja e um ensaio com ligação direta à fotografia de Gabi em #pratica. O segundo vínculo chega a #tecnica. Mantidos Intervalo e a trajetória.
- Verificações em Chromium, 12 larguras, axe em dois temas, movimento e teclado. A seguir, Serviços e Contato.

## 2026-12-15 · R20 · 02 · Serviços e entregas

- e0d5863773aee440b6d44771efc45f4fe7f6b897 · dpl_D19rfm4G4jsFPgoSxxJhUpXwFcvf · https://heuller-m5pe0364e-heullers-projects.vercel.app/servicos.html#principais · READY. Os 33 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Serviços tem seis novas gravuras, amostras visíveis e movimento controlado pela abertura das áreas. Os testes de links internos, seis destinos, temas, teclado e modo sem script passaram em Chromium.
- Conferir a densidade das áreas no celular. Segue Contato, preservando os canais externos ao Git e o preparo local da mensagem.

## 2026-12-15 · R20 · 03 · Correspondência

- a4537c272f5bc749adaa8b40eb86634afa57c2dc · dpl_3MtXL54jQ5QTGW315Te3YvVG9JxY · https://heuller-fxt2qceb3-heullers-projects.vercel.app/contato.html · READY. Os 33 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- WhatsApp em destaque. Roteiro como correspondência, com movimento do envelope ao revisar e voltar. Mantidos selo e canais externos ao repositório. Testes de Contato e do novo percurso passaram sem envio.
- A seguir, caderno com comparações e vídeos. Um cancelamento de transição do Chromium reapareceu em tools/visual.py na navegação da exposição. Repetir a verificação.

## 2026-12-15 · R20 · 04 · Da pesquisa à conversa

- 5191bc80d26d5c2a28771afedf5078124a7bec13 · dpl_FaovVAS1VDH5GyHqjqwNL2ywzzpp · https://heuller-kzbs5jxys-heullers-projects.vercel.app/caderno.html · READY. Os 48 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Caderno interativo, 12 capturas e 2 vídeos. O portfólio isolado tem 33 arquivos, idênticos à etapa 03. A versão simples tem 30. A R19 permanece como referência e nenhuma página de produção foi modificada.
- Checagem local das sete páginas, 41 destinos, teclado, toque emulado, dois temas, zoom de texto e movimento reduzido. O teste de navegação passou ao aguardar pagereveal e o fim da transição. Em cliques automatizados rápidos houve cancelamento intermitente no Chromium. Conferir em aparelho físico e com leitor de tela. Sem envio real.
- Próxima decisão de Heuller, revisar o conjunto, especialmente a extensão das áreas de Serviços no celular. Aguardar nova autorização para merge, produção ou mudança de indexação.

## 2026-12-15 · R21 · 01 · Índice em miniatura

- 7d7df0db6d4d577e1c15bb42b273de383b2e98fd · dpl_Gy8y3QbWSyPzJXzygEJmFRYfGdj8 · https://heuller-59zk3v0zr-heullers-projects.vercel.app/index.html · READY. Os 33 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- R20 aprovada, base 2f8c528. Três novos gestos no menu das sete páginas, miniaturas ilustradas no celular, traço ao focar e deslocamento do ponto entre documentos no computador.
- Inspeção de capturas, Escape e transição. Seguem a nova gravura na capa, a reunião das ilustrações e a revisão integrada.

## 2026-12-15 · R21 · 02 · Visita do beija-flor

- 82679b60b0e67ac7cadd7951af5e8cba2d51fc8c · dpl_41THyBEjkk5ejqfo5TZEFeqD3qBb · https://heuller-famk98lrk-heullers-projects.vercel.app/index.html#sobre · READY. Os 34 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Gravura original Visita em index.html#sobre, com modo diurno e noturno local, repetição e movimento reduzido. Flor da abertura preservada. Inspeção em 390 e 1366 px.
- Próxima entrega, álbum das gravuras com acesso a partir das sete páginas.

## 2026-12-15 · R21 · 03 · Álbum de gravuras

- da4c747563b49794d733ad4dd63f9af3f977b335 · dpl_D5M2QXmPWXEDgPcYvNtZCuDfnFtS · https://heuller-csg5r6r54-heullers-projects.vercel.app/gravuras.html#visita · READY. Os 41 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Álbum com nove pranchas. Entradas pelos sete rodapés, fundo em papel claro ou noturno, navegação por teclado, toque e miniaturas. A versão sem JavaScript apresenta a sequência inteira. tools/prints.py regenera as quatro cópias de SVG.
- Passaram tools/album.py e tools/check.py, 51 destinos. Segue revisão de transições, movimento e regressões nas oito páginas.

## 2026-12-15 · R21 · 04 · Revisão artística integrada

- 9534d7d97b2b8c83590c8e3e4f899fd023f4801c · dpl_35QKznD58hTkv7vRw1FZ3Cv9Hb32 · https://heuller-ajtriey9s-heullers-projects.vercel.app/caderno.html · READY. Os 44 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Quarta etapa, traços de encerramento nos três estudos e edição impressa do álbum. Caderno com dois vídeos. Exportação completa de 41 arquivos. Os outros três são materiais da avaliação. Referência anterior em preview/r20-internas.
- O alinhamento das capas agora respeita movimento reduzido mesmo ao rolar imediatamente. Dez repetições locais com a pilha desfeita. Oito páginas, 51 destinos e nove pranchas A4. A abertura das transições é declarada no início dos documentos. Detalhes e limites em AUDITORIA-R21.md.
- Para retomar, conferir o conjunto com Heuller e validar em aparelho físico e leitor de tela. Sem alteração na produção R15, sem merge nem liberação de indexação. Não houve envio real.

## 2026-12-15 · R22 · 01 · Voo e chegada

- 348ec440eee48d3bf0a8fcae119447bca2565653 · dpl_4HEVr1HfmjNx3bccS3EqJVsoTyGj · https://heuller-kseqboshi-heullers-projects.vercel.app/index.html#convite · READY. Os 42 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- O avião segue a própria curva. Toque no desenho ou no título para partir mesmo durante o voo. A chegada espera o selo entrar na tela em Contato. Conferidos toque, teclado, retorno, repetição e redução de movimento.
- Próximo passo em Sobre, Serviços e nos estudos. Preservar a composição estática e as escolhas de leitura.

## 2026-12-15 · R22 · 02 · Intervalo e Camadas

- 031158e254361d356338ab947eba18501331cd84 · dpl_C1WnvLx2qV2Gm7zeZizQssufAoZp · https://heuller-1y9xjk5th-heullers-projects.vercel.app/sobre.html · READY. Os 42 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Sobre tem ondas no café e sete fios de vapor. Em Serviços a roseta abre no plano da chapa. As miniaturas em leque e as entradas dos estudos respondem à rolagem. Conferidos os desenhos em 390 e 1366 px e os percursos internos com axe e sem JavaScript.
- Próximo passo de integração, gravação dos dois percursos e revisão do conjunto.

## 2026-12-15 · R22 · 03 · Correio aéreo integrado

- 5f6af35287df5cf745881867aee8741560a97e0f · dpl_9imvJa1zkoXLwYf5gqKJkAHHDWKt · https://heuller-d6hq2jg5n-heullers-projects.vercel.app/caderno.html · READY. Os 47 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Caderno de avaliação com voo no celular e gravuras no computador. Abrir index.html#convite, tocar no avião e acompanhar a chegada em contato.html. Também conferir sobre.html, servicos.html e a passagem entre estudos. O caderno, dois vídeos e dois cartazes ficam apenas na prévia protegida.
- Oito páginas, 51 destinos, axe, texto ampliado, álbum, modos de exposição, toque, teclado e leitura sem movimento conferidos em Chromium. Pendem revisão de Heuller, aparelho físico, Safari e leitor de tela. Sem merge, produção R15 e noindex preservados.

## 2026-12-15 · R23 · 01 · Cinco perguntas, uma planta

- 096ae296b9f0a0bd96f4ecc4c5752d95f547479b · dpl_2uUyGAumeR4wNy5d1qvz9qmeG9qB · https://heuller-fzzga20wa-heullers-projects.vercel.app/index.html#metodo · READY. Os 43 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Heuller gostou do Correio aéreo e pediu continuidade da revisão artística. R23 parte de 350e13e. No método da capa, as cinco perguntas conduzem da semente ao maracujá aberto. Toque na estampa ou escolha as etapas. A flor de abertura e o avião foram preservados.
- Gravuras e altura verificadas a 390 e 1366 px. Próxima etapa no álbum, com uma nova prancha e ampliação dos detalhes.

## 2026-12-15 · R23 · 02 · Olhar de perto

- f5cdd3fbdfd6acd310431329c698ba1a5de54987 · dpl_HbPPRUtb91FzVyd5Wd4LKk3LAVDX · https://heuller-8mcsisepb-heullers-projects.vercel.app/gravuras.html#maracuja · READY. Os 43 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Maracujá entrou no álbum como prancha 10. A lupa de 2,6 vezes percorre as dez gravuras por toque, ponteiro e teclado. Verificados retorno, tema, troca de prancha, controles nos links diretos e impressão A4.
- Próxima etapa de revisão integrada, com atenção à chegada pelo Índice. Gravar o método e a lupa para o caderno de avaliação.

## 2026-12-15 · R23 · 03 · Maracujá e a lupa

- 19df9dd1b5c2613de7d5cb165f70a9a5047c94a1 · dpl_F2SCYCBBgGZybL2YzQXsgZTF32p1 · https://heuller-4ivoa3cdf-heullers-projects.vercel.app/caderno.html · READY. Os 48 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Caderno com vídeos de Meu método em 390 × 844 e da lupa em 1280 × 850. Abrir index.html#metodo e gravuras.html#maracuja. As dez páginas do álbum foram conferidas no PDF A4. A chegada direta por âncora agora é imediata. Corrigida a medição da volta do avião em tools/flight.py sem alterar o voo.
- Oito páginas, 53 destinos, axe, texto a 200%, ida e volta na exposição, álbum, voo, movimento reduzido e leitura sem scripts conferidos. Ver AUDITORIA-R23.md. Próxima validação com Heuller e em aparelhos físicos, Safari e leitor de tela. Sem merge ou publicação. R15 e noindex mantidos.

## 2026-12-15 · R23 aprovada, merge e publicação

- Heuller aprovou o conjunto até Maracujá e solicitou merge, push e publicação antes de prosseguir. Merge 5ff2ae933da73b6336da7f2c7e8ab94ce4b5a75c em main, pais afe71e9 e 7e7321f. GitHub confirmado. Implantação dpl_834cbMKBwSt9w6GArdknctJHepe3 em https://heuller-iota.vercel.app/ com estado READY.
- Os 43 arquivos públicos correspondem à parte do site da prévia aprovada e ao manifesto RELEASE-R23.sha256, conferidos por HTTPS. Caderno e vídeos apenas na prévia. Noindex mantido nas oito páginas. Chromium em 390 e 1366 px confirmou as páginas públicas, os links de contato, a lupa, o método e o convite. Sem envio de mensagens.
- Próxima retomada em main, a partir da R23. Ver ROADMAP.md e HANDOFF.md para validação em aparelhos físicos, Safari, leitor de tela e canais de contato. Aguardar decisão específica para indexação ou nova publicação.

## 2026-12-15 · R24 · 01 · Visita noturna

- b11f4077adfd73086bc54c11bc7d96c41bb1a273 · dpl_J6vjRrbuDG51brkqXeUVqy6pMBYw · https://heuller-6d6ogzyvt-heullers-projects.vercel.app/index.html?luz=noite · READY. Os 45 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Mariposa inédita na órbita da flor no tema escuro. Toque para abrir a gravura, fechar as asas e seguir para o beija-flor. Atalho de avaliação por aba. Teste tools/night.py em 320, 390 e 1366 px com axe.
- Próxima etapa na passagem da exposição para cada estudo e no regresso à mesma obra.

## 2026-12-15 · R24 · 02 · Folhas soltas

- b79182579a37ad74f835dd8d1c1d53492c5f1481 · dpl_CSxk7RyaW11oQuB9xzBDhBPdTVfg · https://heuller-5s7gjvqjv-heullers-projects.vercel.app/index.html#projetos · READY. Os 45 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Uma capa por travessia e três vinhetas desenhadas para os estudos. Corrigidas a sobreposição no meio da troca e a captura tardia da folha no retorno. Doze percursos conferidos, além de tools/visual.py em 390 e 1366 px.
- Próxima etapa na revisão integrada, gravações e caderno reservado à prévia.

## 2026-12-15 · R24 · 03 · Noturno

- 64ddf311b5770d65151876ac7dcb49351bbde6c1 · dpl_4eKrEJA3WwdvA4Ji768UKx4oTwCH · https://heuller-io6e7r0le-heullers-projects.vercel.app/caderno.html · READY. Os 50 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Caderno Noturno com dois filmes, gravura em 390 × 844 e estudos em 1280 × 850. Atalhos index.html?luz=noite e index.html#projetos. O caderno e os filmes ficam fora da exportação do site.
- Ajustado título com texto a 200%. Dez conjuntos de testes locais passaram. Próxima revisão com Heuller, aparelhos físicos, Safari e leitor de tela. R23 em produção e noindex mantido. Sem merge ou publicação da R24.

## 2026-12-15 · R24 · 03 · Noturno e conferência da produção

- A Vercel já aponta heuller.vercel.app para a R23, implantação dpl_834cbMKBwSt9w6GArdknctJHepe3. Conferidos a raiz e os 43 arquivos por HTTPS e SHA-256 com RELEASE-R23.sha256. O endereço antigo heuller-iota.vercel.app devolve 404. Atualizei os links da documentação na branch de prévia. Nenhuma alteração de domínio, DNS ou produção. A R24 segue em avaliação.

## 2026-12-15 · R24 · 04 · Voo da mariposa

- 7dc66d6a773bdfba47649c2bd30b600f6cfe4ce6 · dpl_2ySsumDK6Q9zfg9aajAF47sTYjtz · https://heuller-qxgn4icu5-heullers-projects.vercel.app/index.html?luz=noite · READY. Os 50 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- A mariposa voava de costas. O corpo agora acompanha a curva com a cabeça à frente até o pouso. tools/night.py mede a direção da gravura durante o voo em 320, 390 e 1366 px. Caderno da mesma prévia com o vídeo atualizado.
- Usar a etapa 04 para a revisão. As anteriores registram o movimento antigo. Produção em https://heuller.vercel.app/ preservada na R23, sem alteração de domínio ou indexação.

## 2026-12-15 · R25 · 01 · Do estudo à conversa

- d2dd1a500807075de72b978e7bc925614ca8b391 · dpl_AcHHmiWRDMoyNGuLGvMwYGz2LK8m · https://heuller-54sawr5g2-heullers-projects.vercel.app/gabi.html#convite · READY. Os 46 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção no Chromium local.
- Heuller aprovou o voo corrigido da R24. A R25 parte de 136edda. Gabi, Carlos e Jackeline ganharam perguntas, envelopes com as capas e atalhos para Sites, Arquitetura e Direção criativa. Conferir também braghin.html#convite e jackeline.html#convite.
- Corrigidos o foco na chegada à área e a volta pelo rodapé de Contato. Chromium e WebKit em 390, 768 e 1366 px, 18 combinações. Sem envio de mensagens. A revisar em aparelhos físicos, Safari e leitor de tela. Produção R23 preservada em https://heuller.vercel.app/ com noindex.

## 2026-12-15 · Refinamento visual · 01/05 · Provas de cor

- 51cca569bbe434830df026b36bf26fabc826bdee · dpl_3Wnb2RHoZNRWXVLfw9MX9dHWERu3 · https://heuller-c5ppxevzd-heullers-projects.vercel.app/caderno.html · READY. Os 112 arquivos conferem por SHA-256 via API. Resposta anônima 302. Inspeção local no Chromium e no WebKit.
- Oito páginas, dez legendas ligadas ao álbum e quatro tintas por obra. Caderno exclusivo da prévia com antes e depois, dia e noite, celular e computador. Testes de destino, paleta e retorno no Chromium e WebKit. Ver ARTE-01.md.
- Esperar revisão de Heuller antes de iniciar 02/05 Tipografia editorial. Depois vêm coreografia das animações, personalidade e originalidade e acabamento responsivo. Manter noindex e produção R23.


## 2026-12-15 · Prisma · P0 · Fundação

- Heuller solicitou expandir o portfólio com estudos personalizados e aprovou começar pela infraestrutura P0. Prisma é projeto autoral experimental de recomendação cromática e apoio à decisão; a gravura Espectro e as interações seguem em proposta, não implementadas nesta etapa.
- Branch preview/prisma-p0, base 13416abb (Provas de cor, ainda em avaliação). Preservar produção R23, noindex e proteção. Generalização da pilha, registro de movimentos por obra, transições e exportação. Ver PRISMA-P0.md. Nenhum novo caso ou mídia privada incluído. Testes e prévia a registrar após verificação efetiva; próxima etapa P1 somente após aceite.

- Implementação e correção: e5258ef4a1cf34d070d4aee77f7ef2b337b8b4f1. Prévia dpl_HmtsrDFzn7FeWNtyLengXCqypKmp, READY, target null, sem aliases; 47 arquivos, 42 UIDs iguais à prévia Provas de cor, cinco alterados (index.html, exposicao.js, style.css, gravuras.css, gravuras.js), nenhum ausente. Caderno excluído intencionalmente. Proteção SSO do projeto cobre todas as prévias. Main permanece 5a2270277bfee3552bcddb7f4e3c104d6649ec99. Não houve promoção nem publicação.
- CI [49652282410](https://github.com/Heuller/Heuller/actions/runs/49652282410): etapa de sintaxe, catálogo, exportação e cinco projetos temporários concluída com sucesso; dependências de navegador instaladas; regressão em navegador ainda em execução na última consulta. Não alegar equivalência visual definitiva sem resultado. A prévia completa reaproveita mídias e canais autorizados; a CI testa exportação simples sem mídias privadas. P1 após avaliação e aceite; a frente de arte transversal continua sem homologação da etapa 01/05.


## 2026-12-15 · Prisma · P1 · Direção de arte

- Heuller autorizou avançar à P1. Três alternativas de Espectro: A Limiar (óptica escultórica), B Inventário (atlas geométrico) e C Vizinhança (campo perceptual). SVGs 800 × 600, caderno com comparação contra matrizes originais, seleção na composição da abertura e tema. Nenhuma escolha definitiva ou animação P2 implementada.
- Commit f2404247d706c0016a814e343f673d68e4fb1c8a, branch preview/prisma-p1. Implantação protegida dpl_8VoxGEiLyA3Vqc3arCCk7fCPaF4Y READY, target null e sem aliases. Inventário confirmou 53 arquivos: os 47 da P0 com UIDs idênticos e seis novos restritos à pasta prisma-p1. Sem alterações na home, estudos, produção ou dados privados. Caderno não integra o exportador normal. P0 regressão visual ainda em execução na última consulta; P1 não implica sua homologação. Próximo: escolher alternativa, refinar gravura e validar P0/P1 antes da P2.


## 2026-12-15 · Prisma · P1.1 · Retificação visual

- Heuller gostou de A e B, mas pediu maior proximidade com a referência visual: fundo verde, círculo cromático segmentado, núcleo de prisma, rotulação, amostras e cartaz. Autorizou produzir as duas versões para escolher. Opção 1 — Disco de decomposição (híbrido A+B, 48 lâminas, abertura emoldurada); opção 2 — Atlas operacional (36 segmentos, quatro grupos de amostras, abertura cartaz). Nenhuma matriz definitiva escolhida.
- Commit 1c0e7181110d80ea84e757e49498e4c8094323e0; implantação dpl_CH86G71cTVbkg4oV7kGj2PXkvYiX READY, target null, sem aliases. Inventário 58 arquivos, todos os 53 da prévia P1 preservados por UID; cinco novos em prisma-p11. Sem mudança da home, dos estudos ou da produção. Caderno isolado, não integra o exportador normal. P1 original CI 49653262374 concluída com sucesso. P0 regressão visual ainda em execução na última consulta; P1.1 adiciona auditoria própria. P2 após escolha e validações. Claridade nos rótulos evita confusão com luminância física; amostras ilustrativas, não calibradas.


## 2026-12-15 · Prisma · P2 · Engenharia do movimento

- Heuller aprovou expressamente a opção 1 da P1.1 (Disco de decomposição) e autorizou P2. Matriz Espectro site/prisma.svg preservada byte a byte (blob 87049507ab8b29d5c0a9f868cdee6ab949c613fc); entrada como quarta obra na exposição, abertura provisória data-publishable=false, botão de replay. WAAPI: feixe, raios, expansão radial individual das 48 lâminas e sombras, classificação, repouso em 2980 ms. Sem rotação global, dependência nova ou simulação física. P3 editorial, P4 e P5 ainda pendentes.
- Commit de código 7ae968857509b292e6df948db9c47fc2fb3ad263, branch preview/prisma-p2. Vercel dpl_BvX4cpLBNrHWYnxxZoDEJ2NJSo2W READY, target null, sem aliases, 63 arquivos, 55 da P1.1 preservados por UID, 3 alterados e 5 novos; nenhuma ausência. A matriz publicada na prévia tem o mesmo UID da candidata aprovada. Sem produção ou mudança de proteção. P1.1 CI 49654783108 sucesso. P0 CI 49652282410 cancelada na regressão visual, não homologada. P2 CI [49656564118](https://github.com/Heuller/Heuller/actions/runs/49656564118) in_progress/pendente na última consulta; validação visual e temporal não presumida. Próxima ação: avaliação P2, leitura de QA e correções se necessárias antes da P3.


## 2026-12-15 · Prisma · P2.1 · Giroscópio

- Heuller gostou da P2 radial e solicitou uma segunda forma de movimento mais giratória, com sensação de interface holográfica de Homem de Ferro. Criada alternativa Giroscópio, volta externa com sombra solidária, contra-rotação interna, calibração dos índices, núcleo fixo e registro das amostras. Duração máxima 3149 ms, WAAPI, sem loop ou dependências. A P2 radial permanece acessível na mesma página por segundo botão, na home via ?movimento=radial e na prévia anterior. A nova prévia inicia a exposição com Giroscópio; decisão definitiva pendente.
- Commit eb8a037211547c10da20934d6b220f1202f3489b. Vercel dpl_8n6jycSsyJzdD9CAkeG33QbPeJXw READY, target null, sem aliases, 63 arquivos, 58 preservados por UID, cinco alterados (exposicao.js, prisma-motion.js, prisma-scene.js, prisma.css, prisma.html). Matriz SVG exatamente igual, produção intacta. P2 CI 49656564118 falhou em comparação de pixels após emular redução de movimento; não atribuir causa sem investigação. P2.1 CI [49657132431](https://github.com/Heuller/Heuller/actions/runs/49657132431) in_progress/pendente na última consulta; testa ambos os movimentos, estilos computados e DOM em repouso e cancelamento, quadros temporais e fallback sem JS. Não presumir homologação visual. Próxima ação: Heuller escolher movimento, verificar QA, corrigir pendências antes de P3.


## 2026-12-15 · Prisma · P3 · Identidade editorial

- Heuller aprovou Giroscópio P2.1 e autorizou avançar. CI P2.1 49657132431 concluída com sucesso, incluindo dois movimentos, cancelamento, estilos computados e fallback; a comparação anterior de pixels P2 falhou e a regressão geral P0 foi cancelada, não presumir resolução. P3: Atlas Operacional, abertura em papel mineral, assinatura óptica, oito capítulos editoriais, lâminas ilustrativas, estampa sintética, diagrama metodológico e referências. Mantém matriz Espectro e código da coreografia aprovados; replay único Giroscópio, comparação anterior permanece na P2.1. Nenhum dado pessoal divulgado. Conteúdo baseado nas habilidades Prisma atlas-cromatico, analise-de-estampas e laboratorio-cromatico; direção criativa e engenharia-frontend do Ateliê Web retornaram erro de leitura.
- Commit c8a153735af1500985fcb5882f1df7f4e5aab22b. Vercel dpl_DBZ1WSzQX7EsXJksEEJ8HAYrXZXy READY, target null, sem aliases, 63 arquivos, 60 preservados por UID, três alterados (prisma.html, prisma.css, prisma-scene.js). Matriz e prisma-motion.js com UIDs idênticos. CI [49657807085](https://github.com/Heuller/Heuller/actions/runs/49657807085) in_progress/pendente na última consulta; não presumir inspeção visual. P4 laboratórios interativos, P5 álbum/serviços/envelope e P6 homologação/publicação pendentes. Página marcada data-publishable=false, produção intocada. Próximo: avaliação editorial e QA antes da P4.


## 2026-12-15 · Prisma · P3.1 · Prancha botânica

- Heuller aprovou a identidade editorial P3 e pediu polimento da ilustração da camisa estampada com movimento. Refinada FIG. 03: camisa vetorial botânica detalhada, trama, costuras, botões, gola, sombreamento; chamadas numeradas, legenda acessível para base, motivos, acentos e campo próximo ao rosto. Varredura ilustrativa, chamadas progressivas, repouso em 2410 ms, entrada em visão uma vez, replay, cancelamento e movimento reduzido. Sem medição, dados privados, alteração do Giroscópio ou início da P4. Referência metodológica: skill Prisma análise de estampas. Skill Ateliê Web engenharia-criativa retornou erro.
- Commit 86938edbc6344af03bb1f1041b6259e4e70aa4b9; Vercel dpl_8HpruyXDuNreuj5sirMRaWME4NhQ READY, target null, sem aliases, 63 arquivos, 60 preservados por UID, três alterados (prisma.html, prisma.css, prisma-scene.js). CI [49658830722](https://github.com/Heuller/Heuller/actions/runs/49658830722) in_progress/pendente. CI P3 49657807085 in_progress/pendente na consulta; P0 regressão geral pendente. Próximo: avaliação da prancha, QA e P4 após autorização. Produção intocada.


## 2026-12-15 · Prisma · P3.2 · Conhecimento aplicado

- Heuller aprovou a P3.1 e pediu explicitar a contribuição de sua formação na criação do sistema para além de engenharia de prompts, em linguagem compreensível a clientes. Inserida seção 06 / Conhecimento aplicado, entre arquitetura e decisões, com analogia biblioteca/atlas, exemplo de uma pergunta isolada versus método estruturado, três competências (classificar, definir critérios, preservar conhecimento) e aplicações comerciais possíveis. Redação em primeira pessoa para revisão do autor, sem atribuir resultados não comprovados. Link para trajetória. Renumeração das seções posteriores. Padrão para futuros estudos: explicitar contribuição autoral, exemplo concreto, benefício traduzido para o cliente e limites; não apenas lista de ferramentas ou jargão.
- Commit ff9366c60c53d09c72ec7a90685e805d3182ee25, branch preview/prisma-p32; Vercel dpl_13VdD2Te3ppMcqC5vD5pcq2BjhQa READY, target null, 63 arquivos, 61 preservados por UID, dois alterados (prisma.html, prisma.css). Camisa, movimento Giroscópio, matriz, home, demais páginas e produção intactos. CI P3.1 49658830722 sucesso. CI P3.2 49659426346 in_progress/pendente na consulta. Skill Ateliê Web manutencao-editorial/coordenacao retornou erro, conteúdo ancorado em sobre.html, servicos.html e metodologia Prisma. Próximo: aprovação P3.2, QA, P4; P0 regressão geral pendente.


## 2026-12-15 · Prisma · P4 · Laboratório interativo

- Heuller aprovou provisoriamente P3.2 e autorizou P4. Três instrumentos didáticos incorporados aos capítulos 02–04, mantendo conteúdo, gravuras, animações e seção autoral. Laboratório OKLCH com três atributos, dois entornos idênticos em cor central, três pares de fundos, conversão sRGB por redução de croma simplificada, HEX e reset. Atlas sintético de 24 registros D01–D24, seis famílias, busca por nome/ID/HEX e filtros combináveis. Comparador de três estampas sintéticas e três intenções, nove regras qualitativas com razões e encaminhamento. Sem IA em execução, sem dados privados, rede, persistência, percentuais de harmonia ou medições. Fontes: habilidades Prisma laboratório, atlas e análise de estampas; CSS Color 4 do W3C. Ateliê Web coordenacao/engenharia-criativa retornaram erro de leitura.
- Commit 2f49b84ff96c011c96c12205618ebbdc36b3acd3. Vercel dpl_5RH8g1PRgZWsBWAAUqoUrFvvqZ8L READY, target null, sem aliases, 64 arquivos, 60 preservados por UID, três alterados (index.html somente metadado de exportação, prisma.html, prisma.css), um novo (prisma-lab.js). CI P4 [49660572058](https://github.com/Heuller/Heuller/actions/runs/49660572058) completed/success; P3.2 49659426346 in_progress/pendente; P3 49657807085 cancelada; P3.1 e P2.1 aprovadas. P0 regressão geral pendente. P5 álbum/serviços/navegação e P6 homologação/publicação ainda não iniciadas. Próxima ação: avaliação P4 e QA, corrigir regressões antes de avançar. Produção intacta.


## 2026-12-15 · Prisma · P5 · Integração transversal

- Heuller aprovou P4 e autorizou P5. Espectro incluído como prancha 11, tintas, legenda curatorial, miniatura, links bidirecionais, lupa e impressão; ciclo Gabi → Carlos → Jackeline → Prisma → Gabi. Convite comercial do Prisma com envelope, links a arquitetura e IA aplicada, roteiro de contato pré-selecionado em arquitetura. Serviços e Sobre remetem ao estudo. Preservação de matriz, movimentos, experimentos e conteúdo anterior; somente links, integração e nova seção de convite. Mantido data-publishable=false até P6, noindex e proteção. Nenhuma mensagem enviada. Skills Ateliê Web coordenação, engenharia frontend e manutenção editorial retornaram erro de leitura; alterações ancoradas nas convenções do código existente.
- Commit e6794fc9835341b81d95e17a620ab7dd7b532399. Vercel dpl_Gj4jrmTW4SJXpvXzambBRmJzZUaG READY, target null, sem aliases, 64 arquivos, 57 preservados por UID, sete alterados (gravuras.css/html, jackeline.html, prisma.html, servicos.html, sobre.html, tintas.css). Exportação autorizada anterior de Jackeline verificada por SHA-1 antes da troca de links; template de registro expandido preservando captura. CI P5 [49661201424](https://github.com/Heuller/Heuller/actions/runs/49661201424) completed/success; P3.2 49659426346 in_progress/pendente; P4, P3.1 e P2.1 aprovadas; P0 regressão geral pendente, P3 cancelada. Próxima ação: avaliação P5 e homologação geral P6, corrigir regressões, comparar pacote integral, revisar acessibilidade e performance, separar autorização Prisma da frente de refinamento visual anterior, publicar somente após aceite expresso. Produção intacta.


## 2026-12-15 · Prisma · P6 · Candidata à homologação

- Heuller aprovou P5 e autorizou P6. Sem merge ou publicação. Corrigidos replay fora da área visível, acessibilidade da gravura, preferência de movimento alterada durante fetch, legibilidade de etiquetas e fallback cromático (#53A367), referência CIE e alcance do estudo de Perrett/Sprengelmeyer. Giroscópio único na exposição; código radial preservado, cadernos excluídos do deploy candidato. Desenhos e movimentos aprovados preservados. P0, P3 e P3.2 antigos cancelados; hipótese técnica de espera por decode() de imagens lazy fora da área visível, testes corrigidos para eager com limite de tempo só em QA.
- Commit de código 2c448fbf22a5a4aebe42a46914aafee587c075f4; QA 8990d676c64b799a3a572fde992663f4d45277f6, sem mudança dos arquivos do site. Vercel dpl_AbDX8evbYhiYZAGJfdmukiM2moPQ READY, target null, 53 arquivos (49 idênticos a P5, quatro alterados e onze cadernos removidos); manifesto RELEASE-PRISMA-CANDIDATE.json. Verificação estática independente por leitura do HTML: 9 páginas noindex/nofollow, 143 vínculos internos distintos, nenhum destino ausente nem ID duplicado. Três imagens autorizadas iguais a R23 por UID; pacote R23 43 arquivos, 26 iguais, 17 alterados e dez adicionados. Contato real reaproveitado por UID da P5. P4/P5 CI anteriores sucesso. Nova CI [49662326075](https://github.com/Heuller/Heuller/actions/runs/49662326075): final in_progress/pendente; journeys (prisma_p5) in_progress/pendente; journeys (prisma_p4) in_progress/pendente; journeys (prisma_p31) in_progress/pendente; journeys (prisma_p32) in_progress/pendente; journeys (prisma_p0_browser) in_progress/pendente. CI anterior 49662082805: final in_progress/pendente; journeys (prisma_p4) in_progress/pendente; journeys (prisma_p31) completed/success; journeys (prisma_p5) completed/success; journeys (prisma_p32) in_progress/pendente; journeys (prisma_p0_browser) completed/failure. Não presumir resultados de axe, desempenho ou equivalência de pixels sem logs. QA usa exportação sem ativos privados; sem validação em dispositivo real nem envio de contato. Ateliê Web coordenação/engenharia/publicação retornaram erro, skill Vercel consultada.
- ATENÇÃO: candidata herda R24 noturno, R25 percursos e ARTE-01 tintas; nenhuma autorização de publicação dessas frentes inferida. Antes da promoção, revisar resultados e corrigir falhas; obter aceite expresso do conjunto completo ou preparar variante isolada em R23. Main 5a2270277bfee3552bcddb7f4e3c104d6649ec99 e produção dpl_834cbMKBwSt9w6GArdknctJHepe3 preservados. Manter proteção e noindex. Próximo: concluir QA e obter autorização.


## 2026-12-15 · Prisma · P6.1 · Correções após auditoria

- QA 49662326075 concluiu P3.2/P3.1/P4/P5 sucesso. Exportação simples de nove páginas, 108 combinações de largura/tema, sem falhas funcionais registradas na passagem, evidências em [artefato](https://github.com/Heuller/Heuller/actions/runs/49662326075/artifacts/16936929418) (audit.json e capturas reais, examinadas). Axe reportou duas ocorrências da mesma regra de contraste na seção Sobre (1,55:1, tema escuro com composição diurna). Repouso pixel a pixel do Giroscópio falhou. P0 fixture de seis obras falhou por ausência da seta no cartão sintético; fixture corrigido. QA 49662611090: todos os cinco jobs de percurso aprovados, inclusive P0 (oito comparações de Gabi/Carlos e seis cartões), geral falhou. Não confundir com regressão integral da versão real com ativos privados.
- P6.1 commit 8883ae4d9ba978671bd19d713d033983765d0375: tokens locais --muted na seção Sobre, limpeza explícita dos efeitos WAAPI do Giroscópio após término, sem alteração da matriz, duração ou quadro intencional. Teste de pixel RGB em documento independente, espera de quadros e fontes, evidências antes/depois/diferenças, estilos computados; axe passou a bloquear falhas. Vercel dpl_DwRZQkhhJwsYRV6DsLftpSwsgEU7 READY, target null, 53 arquivos, 50 iguais a P6, três alterados (style.css, exposicao.js, prisma-scene.js). Matriz, demais ativos, contato e imagens preservados. [CI 49662980631](https://github.com/Heuller/Heuller/actions/runs/49662980631): journeys (prisma_p32) in_progress/pendente; journeys (prisma_p4) completed/success; journeys (prisma_p5) in_progress/pendente; journeys (prisma_p31) completed/success; journeys (prisma_p0_browser) in_progress/pendente; final in_progress/pendente. A versão anterior mediu scripts Prisma 7687 bytes gzip, sem dependências runtime; não afirmar CWV de campo. Próximo: confirmar auditoria final e corrigir qualquer falha antes de autorização de produção; explicitar R24/R25/ARTE-01 herdadas. Manter noindex e proteção. Nenhum envio de contato.


## 2026-12-15 · P6.1 · Parecer final de auditoria

CI 49662980631 concluída: cinco jobs de percurso aprovados (P0, P3.1, P3.2, P4, P5). Geral falhou exclusivamente na exigência de identidade exata de pixels do Giroscópio. Axe: zero violações detectadas; 108 combinações de tela/tema e demais verificações funcionais sem falhas registradas. Artefato 16936233633 baixado e comparado diretamente em RGB: 171/480000 pixels distintos no término (0,035625%), erro máximo por canal 7/255, MAE 0,000213194/255; cancelamento 28/480000 (0,005833%), máximo 1/255, MAE 0,000020139/255. Mapa de diferenças localizado em traços finos periféricos e marcas de registro, compatível com antialiasing/rasterização; causa específica não comprovada. A captura não evidencia mudança perceptível da composição. O critério exato continua falhando, sem alterar o teste nem alegar CI verde. Parecer: não há bloqueio visual/funcional material observado; aceitar exceção de identidade de pixels mediante decisão explícita de Heuller, sem novo ciclo de ajustes visuais. Candidata P6.1 READY, produção/main intactos; publicação requer aprovação do conjunto herdado R24/R25/ARTE-01, manter noindex e proteção. Não certifica WCAG nem performance em campo. Scripts exclusivos 7705 bytes gzip.

## 2026-12-15 · Prisma · P6.1 · Publicação em produção

- Heuller autorizou expressamente a publicação após o parecer técnico favorável com ressalva de rasterização (171/480000 pixels no término e 28/480000 no cancelamento; nenhuma alteração visual material observada). Autorização abrange a candidata integral, incluindo R24/R25/ARTE-01 herdadas, mantendo noindex/nofollow e configurações de proteção. Auditoria original não alterada: cinco jobs aprovados, geral falhou somente na comparação exata de pixels; zero violações axe detectadas. Nenhuma certificação WCAG ou garantia de performance real.
- Candidata dpl_DwRZQkhhJwsYRV6DsLftpSwsgEU7, código 8883ae4d9ba978671bd19d713d033983765d0375, documentação final cda17c17f888fa7f1496c250412c5f00f623f70e. Manifesto conferido antes da publicação: 53 arquivos, todos idênticos. Promoção direta de preview rejeitada pelo Vercel (422, exige target production); nova implantação criada a partir do ID aprovado, sem alteração de conteúdo. Produção dpl_71czBZtZnC1QLb3kQNrMKUQWedid READY, target production, aliases heuller.vercel.app e heuller-heullers-projects.vercel.app. Consulta por domínio principal confirma o novo ID. Inventário pós-publicação: 53/53 arquivos idênticos à candidata por caminho/UID, nenhum ausente. Marcador HTML data-publishable=false permanece como resíduo inerte da candidata para preservar o pacote byte a byte; status de release atualizado no manifesto. Sem alteração da política de indexação, canais de contato, ativos privados ou configuração de proteção. Reversão: implantação R23 dpl_834cbMKBwSt9w6GArdknctJHepe3, main anterior 5a2270277bfee3552bcddb7f4e3c104d6649ec99. Produção estática publicada; nenhum envio real pelo formulário e nenhuma inspeção em dispositivo físico nesta rodada. Próxima frente: retomar o portfólio a partir deste estado, com autorização própria para novas mudanças ou indexação.


## 2026-12-15 · FPB · P0 — Cartografia viva

- Heuller pediu aplicar o protocolo Prisma ao projeto Formação do Paladar Brasileiro e destacou o mapa do Brasil formado pelos gráficos. Autorizou começar P0. Referências diretas: duas imagens fornecidas (capa conceitual verde/amarela, descrição de pesquisa interdisciplinar). Conceito Cartografia viva; gravura de trabalho Trama; 05 na exposição, 12 no álbum; seis lentes não georreferenciadas. A tese visual, títulos, paleta e nomes são propostas, não aprovação implícita. Leitura do método de pesquisa do autor informa rastreabilidade, crítica de fontes e limites sem divulgar conteúdo privado. P1 propõe três matrizes; P2 malha → facetas → silhueta; P3 narrativa e autoria, P4 experiências didáticas, P5 integração, P6 QA/publicação. Ver FPB-P0.md. Sem alteração de arquivos do site, preview ou produção; base Prisma P6.1 main 36061046e1578f8bee2c1683d21b52b2ee4bec66, dpl_71czBZtZnC1QLb3kQNrMKUQWedid READY. Habilidades Ateliê Web e Oficina retornaram erro de leitura; documentos metodológicos e código consultados diretamente. Próxima ação: aceite P0 e início de P1. Não copiar manuscrito ou acervo privado, não alterar indexação.


## FPB · P1 — Três matrizes

- Heuller aprovou avançar da P0 e pediu pelo menos três opções a cada rodada de escolha. Diretriz recorrente: oferecer três alternativas realmente distintas nas decisões artísticas, de movimento, composição e conceito; não transformar correções técnicas objetivas em alternativas artificiais. P1: A Trama (malha facetada), B Camadas de arquivo (lâminas), C Circulação (linhas entrelaçadas), três SVG originais editáveis 800×600, contorno Natural Earth 1:110m, geometria editorial não cartométrica e sem dados históricos. Caderno compara as três gravuras, coleção real e abertura, dois temas. P2 deverá propor ao menos três coreografias da matriz escolhida. Sem manuscrito privado ou alteração de produção.
- Implementação fd61400329b12c09ba00259957a395a28ceeed4c; Vercel dpl_2nn7q8SM9LQYtFr2Ey8ipqv8CZGo READY, target null, sem aliases, [caderno](https://heuller-fvgr7kciy-heullers-projects.vercel.app/fpb-p1/index.html). 59 arquivos: 53 de produção idênticos por UID, seis novos isolados. [CI 49696918535](https://github.com/Heuller/Heuller/actions/runs/49696918535) in_progress/pendente. Skills Ateliê Web direção criativa/engenharia criativa retornaram erro; Vercel consultado, P0 e referência do autor preservadas. Aguardando escolha.

## FPB · P2 — Três coreografias sobre Trama

- Heuller escolheu A — Trama na P1 e autorizou P2. CI P1 49696918535 sucesso confirmado. Matriz SVG aprovada preservada byte a byte (blob 5f02cddabb57e6d7fa5ec33f10681ae8539bae51). Caderno P2 oferece A Conexão (pontos, desenho de arestas, preenchimento da malha), B Encaixe (fragmentos reais recortados, deslocamento/rotação individual, encaixe), C Cartografia viva (contorno, três bandas de revelação alternada e chamadas). Mesma matriz e paleta, duração de referência 3150 ms, WAAPI nativa. SVG temporário com IDs isolados; ao encerrar/cancelar, remove-se overlay e retorna-se ao img original. Replay em escala integral e individual, comparação simultânea em desktop, movimento reduzido, cancelamento ao sair/ocultar. Sem alegações geográficas ou quantitativas. Decisão de escopo: protótipo isolado, sem inserir ainda o FPB na home ou criar estudo provisório; transição entre páginas após escolha. 
- Commit 28584e2879a97a24ace345f21c2dd24546c36033; Vercel dpl_9Uczj5FCLvUL8wx3UqoRZEfgtTZb READY, target null, sem aliases, 65 arquivos (59 P1 idênticos, seis novos, matriz UID igual à opção A). [Caderno](https://heuller-n41hquoox-heullers-projects.vercel.app/fpb-p2/index.html). CI [49698026010](https://github.com/Heuller/Heuller/actions/runs/49698026010) in_progress/pendente na consulta; não presumir resultados. Skills Ateliê direção/engenharia criativa retornaram erro, Vercel consultado, matriz e P0/P1 relidos. Próximo: escolha de coreografia, verificação QA e integração da animação escolhida/P3. Produção intocada.

## FPB · P2.1 — Segunda rodada de movimento

- Heuller pediu Refinar após P2, sem indicar alteração de matriz. Implementadas três alternativas inéditas: D Costura (arestas reais transformadas em fios, planos dourados emergem), E Dobradura (faixas contíguas com compressão, cisalhamento e sombra em desdobramento alternado), F Constelação (campo de pontos e arestas converge à rede, facetas crescem). Aproximadamente 3,4 s, mesma matriz canônica byte a byte, sem rota histórica, dependência ou alteração da home. Cadernos P1/P2 preservados. Replay individual/simultâneo, redução de movimento e fallback. CI P2 anterior 49698026010 falhou na igualdade exata de captura a 850 px/Conexão/tema claro; não presumir causa. P2.1 QA fixa posicionamento antes/depois, testa estados e quadros intermediários e registra contagem de pixels, mantendo igualdade exata como exigência separada. 
- Commit 84c91f0210d33a2a058f2024f2725700c299275a; Vercel dpl_HGB4rMnxatdar2ARTHFgwAMAVSye READY, target null, sem aliases, 71 arquivos (65 anteriores idênticos, seis novos, matriz UID igual à P1). [Caderno](https://heuller-p5wtzg9um-heullers-projects.vercel.app/fpb-p21/index.html). [CI 49698669411](https://github.com/Heuller/Heuller/actions/runs/49698669411) in_progress/pendente. Habilidade de engenharia criativa Ateliê retornou erro; Vercel consultado, código anterior relido. Próximo: escolha de movimento e validação antes de P3. Produção dpl_71czBZtZnC1QLb3kQNrMKUQWedid intocada.

## FPB · P2.2 — Novas matrizes autorais

- Heuller preferiu F Constelação, mas não ficou plenamente satisfeito com a arte Trama; solicitou três novas artes com animações próprias, liberdade criativa a partir do projeto e sem dependência da referência original. Não houve homologação final da matriz ou coreografia. P2.1 CI 49698669411 completed/success. Consultados diretamente Caderno de Método e Mapa Editorial do FPB, preservando trabalho, relações de poder, lacunas e distinção entre evidência e interpretação; nenhum excerto privado transferido. P2.2 G Sedimento: cinco estratos orgânicos carvão/terra/âmbar, raízes e assentamento em sequência; H Vestígio: vasilha imaginária azul petróleo/terracota, dezoito fragmentos que se recompõem sem apagar juntas; I Partilha: mesa vinho/cobre, pratos e distribuição simbólica desigual. Sem mapa obrigatório, sem pretensão de documento, artefato ou estatística. 3 SVG 800×600, movimentos WAAPI independentes, imagem original restaurada, caderno com comparação das obras, coleção e abertura. Paletas, nomes, metáforas propostas pelo assistente, escolha pendente. 
- Commit 0b5e796f8db3e91ac62cbd41cbeb9bcd21eaf615; Vercel dpl_C6MVZC4kPuXpr881HrZXFic3eape READY, target null, sem aliases, 79 arquivos (71 anteriores por UID e oito novos). [Caderno](https://heuller-gz8b41oz4-heullers-projects.vercel.app/fpb-p22/index.html). [CI 49699416976](https://github.com/Heuller/Heuller/actions/runs/49699416976) in_progress/pendente. Habilidades Ateliê direção/engenharia criativa retornaram erro, Vercel consultado. P1/P2/P2.1 preservadas para eventual retorno, P3 não iniciada. Produção dpl_71czBZtZnC1QLb3kQNrMKUQWedid confirmada intacta. Próxima ação: avaliação das novas matrizes e movimentos, QA, aceite explícito de obra e coreografia.

## FPB · P2.3 — Partilha brasileira

- Heuller preferiu I Partilha e pediu mais elementos do Brasil, preservando sua essência. Três refinamentos: J Mesa brasileira (arroz, feijão, farofa, folhas e laranja, paleta vinho/cobre original), K Brasil servido (contorno do Brasil constituído de alimentos no prato maior, derivado da matriz Natural Earth da P1; sem fronteiras históricas, dados ou distribuição medida), L Chão e mesa (mandioca, milho, feijão, folhas, café, padrão têxtil geométrico-vegetal autoral e paleta verde terroso/cobre). Não afirmar que os ingredientes representam todas as cozinhas do Brasil nem atribuir padrão a povo específico. Preservadas assimetria e metáfora de acesso, movimento de concentração com intervalo normalizado por número de glifos. Três SVG editáveis e caderno com seleção, reprodução, comparação, coleção e abertura. Partilha original e todas alternativas anteriores mantidas. P2.2 CI 49699416976 completed/success. 
- Commit 1ee012c2c79d14e02eb8d3d8480f89009f0bcd94; Vercel dpl_6otcZCHepxo8uNz8otSo5NYDVS9t READY, target null, sem aliases, 87 arquivos (79 anteriores idênticos por UID, oito novos). [Caderno](https://heuller-jv0w12vit-heullers-projects.vercel.app/fpb-p23/index.html). [CI 49700130250](https://github.com/Heuller/Heuller/actions/runs/49700130250) in_progress/pendente. Habilidade direção criativa Ateliê retornou erro, Vercel consultado. Produção dpl_71czBZtZnC1QLb3kQNrMKUQWedid intacta. Próximo: escolher/refinar Partilha brasileira, validar auditoria antes de P3.

## 2026-12-16 · FPB · P3 — Página editorial

- Heuller aprovou J Mesa brasileira e autorizou P3. CI P2.3 49700130250 concluída com sucesso. Matriz b45ff8ca29f21d3efb63186b02910d7d3eaae3b2 copiada byte a byte; coreografia share extraída sem mudança, player com overlay temporário e restauração da imagem original. Home prévia registra quinto estudo obra4, movimento partilha, transição fpb e exportação; exposição e índice preservados. Página fpb.html com três aberturas reais: A Ensaio (padrão provisório), B Prancha, C Livro; controles de escolha e URL abertura. Oito capítulos: pergunta, relações, disciplinas, método, autoria, livro, rigor e síntese. Paleta vinho/cobre/papel, diagramas autorais, visualização do livro não definitiva. Método, mapa editorial e revisão FPB relidos diretamente; sem transferir conteúdo privado nem atribuir dados. Texto autoral, metáfora e composições em avaliação, não homologados. Álbum, serviços e fechamento do ciclo ficam para P5. Skills Ateliê coordenação/direção/engenharia frontend/browser-remoto e Vercel acessíveis e consultadas nesta rodada.
- Código 7025c850301d891895e4b0d8567bf68682b51a83, Vercel dpl_GouhZuo1t9fT1LL1NGJ7nSVP5cQ4 READY, target null, sem aliases, [prévia](https://heuller-n81mh56d1-heullers-projects.vercel.app/fpb.html). 93 arquivos (85 da P2.3 idênticos, index/exposicao modificados, seis novos), matriz UID idêntica à J; [CI 49754778830](https://github.com/Heuller/Heuller/actions/runs/49754778830) completed/success. Teste cobre catálogo/export, 24 combinações, replay, reduzido, índice e sem JS; capturas deverão ser inspecionadas após CI. Sem afirmar homologação visual ou regressão geral. Produção dpl_71czBZtZnC1QLb3kQNrMKUQWedid confirmada intacta. Próxima ação: escolha de abertura e revisão da página, P3.1 acabamento de ilustrações e P3.2 contribuição profissional.

## FPB · P3.1 — Prancha e ilustrações de método

- Heuller escolheu B Prancha na P3. Fixada abertura B inclusive sem JS e retirados seletores da abertura. Como continuidade, P3.1 limitada ao capítulo 04: A Mesa de leitura (documentos esquemáticos, lente, interpretação), B Trama de evidências (fontes, cotejo, registro e hipótese), C O que fica em aberto (camadas e lacuna). Três SVG inline originais 960×540 com animação por grupos e desenho de linhas, controles de prova e replay, redução de movimento e fallback. A padrão provisório; aprovação pendente. Sem documentos reais ou divulgação de manuscrito. Texto anterior, home, obra Mesa brasileira e coreografia preservados. Consultadas skills Ateliê coordenação, direção, frontend, browser remoto e Vercel; protocolo de revisão FPB relido. P3 CI 49754778830 success.
- Commit fdc1d1051daef770bb137babbe810ba0a46332e3; Vercel dpl_EdcbGocqpVB9hvudZ7u8Qrq9PJTu READY, target null, sem aliases, 93 arquivos (90 idênticos por UID, apenas fpb.html/css/scene.js alterados). [Prévia](https://heuller-hr52f8t80-heullers-projects.vercel.app/fpb.html), [CI 49765079139](https://github.com/Heuller/Heuller/actions/runs/49765079139) in_progress/pendente. Capturas não inspecionadas nesta rodada; não equivale à homologação estética. Produção dpl_71czBZtZnC1QLb3kQNrMKUQWedid confirmada intacta. Próximo: seleção da ilustração, P3.2 autoria.

## FPB · P3.2 — Autoria e valor profissional

- Heuller escolheu C O que fica em aberto. P3.1 CI 49765079139 concluída com sucesso. C consolidada no HTML inclusive sem JS, removidas alternativas A/B e seletor do método; SVG e coreografia preservados. P3.2 desenvolvida em continuidade com três narrativas: A Ofício (pesquisa, arquitetura, escrita), B Rastreabilidade (origem, vínculo, revisão), C Repertório (biblioteca, cozinha, página). A padrão provisório, seleção via URL ou controle. Texto em primeira pessoa proposto, não homologado; aplicações potenciais explicitamente distintas de contratos/resultados; IA apoio e responsabilidade autoral. Protocolo de revisão, caderno de método, Sobre e Serviços consultados; sem copiar manuscrito ou dados internos. Abertura B, matriz J, demais capítulos, home, álbum e serviços preservados. Skills coordenação, direção criativa, manutenção editorial e Vercel lidas.
- Commit 683b999e10c18f3b657c8767e67188003054f0e9; Vercel dpl_7pmL6jsbKh9CBE2n7JjdRwckmrhs READY, target null, sem aliases, 93 arquivos (90 anteriores idênticos por UID); [prévia](https://heuller-84asdabub-heullers-projects.vercel.app/fpb.html). CI [49765882787](https://github.com/Heuller/Heuller/actions/runs/49765882787) in_progress/pendente; não afirmar inspeção visual de capturas. Produção dpl_71czBZtZnC1QLb3kQNrMKUQWedid intacta. Próximo: seleção narrativa e P4 instrumentos interativos.

## FPB · P4 — Instrumentos da investigação

- Heuller escolheu A Ofício na P3.2. CI P3.2 49765882787 completed/success. Consolidado texto A integral, sem seletor ou outras opções. P4 iniciada conforme P0: três instrumentos complementares, não alternativas de escolha. Lentes (cap. 02): seis conceitos selecionáveis, perguntas, tipos de fonte e vínculos conceituais. Crítica documental (cap. 04): quatro tipos, situações didáticas, limites, próxima investigação e exemplo de redação. Arquivo de temas (cap. 06): 12 fichas didáticas, busca normalizada, filtros de lente e fonte, contagem, vazio, reset, details e link para crítica documental. Protocolo revisão e mapa editorial FPB consultados; sem corpus, dados privados, datas fictícias, documentos simulados, inferência automatizada ou coleta. Fallback estático, sem API/dependências. Abertura B, matriz J, figura C e respectivas coreografias preservadas. Home alterada apenas no registro do ativo fpb-lab.js. Skills Ateliê coordenação, frontend, manutenção editorial e Vercel lidas. 
- Commit c7b49d5eeb76ce840bd67db1cb2a719ad1fbf8e5; Vercel dpl_CYydhvdpwgM5CKCF61JnV2zJF93H READY, target null, sem aliases, 94 arquivos (89 anteriores idênticos por UID, quatro modificados, um novo). [Prévia](https://heuller-6b7dz0sgr-heullers-projects.vercel.app/fpb.html). CI [49766856971](https://github.com/Heuller/Heuller/actions/runs/49766856971) in_progress/pendente. Capturas não inspecionadas nesta rodada. Produção dpl_71czBZtZnC1QLb3kQNrMKUQWedid confirmada intacta. Próximo: aceite dos instrumentos e P5 integração, álbum, ciclo, serviços, Sobre e contato.

## FPB · P4.1 — Caderno de investigação / acabamento

- Heuller rejeitou aparência crua/amadora da P4 e enviou dois prints mobile (botões, tipografia, hierarquia); ideias mantidas. P4 CI 49766856971 failure: ação dentro da ficha T02 não visível após clique de summary; causa não demonstrada. P4.1 redesenha três instrumentos: roseta gravada e símbolos originais, ações textuais de relação, quatro seletores ilustrados de fonte (sem select/reset redundante), faixa de situação, passos editoriais, índice de fichas com disclosure nativo de linha inteira, filtros e foco restaurado. Reset fecha fichas e filtro fecha ocultas. Paleta local papel/tinta/vinho/cobre e noite, Instrument/DM, microtransições e redução. Dados didáticos, oito capítulos, matriz J, Prancha, figura C, autoria A, demais páginas e produção preservados. Skills Ateliê coordenação, direção, auditoria, design engineering, frontend, browser remoto e Vercel consultadas. DESIGN.md e FPB-P41.md registram direção proposta. 
- Commit d5442ee39975ac6e73347cd2ec11e0cc98d3be17, Vercel dpl_58ohPHsomRTCz6EUvR1Vkpjv1bW7 READY, target null, sem aliases, 94 arquivos (91 idênticos por UID, apenas fpb.html/css/lab.js modificados). [Prévia](https://heuller-bvo110d7l-heullers-projects.vercel.app/fpb.html). CI [49768419542](https://github.com/Heuller/Heuller/actions/runs/49768419542) completed/success; ainda sem inspeção visual das capturas. Produção dpl_71czBZtZnC1QLb3kQNrMKUQWedid intacta. Próximo: avaliar P4.1 visual no mobile e desktop, checar CI e corrigir eventuais achados; só então P5.

## FPB · P4.2 — Correção óptica e densidade móvel

- Quatro novos prints de Heuller: numerais 01–03 quebrados, rótulo do miolo da roseta encostando na borda, disponibilidade cruzando círculo, ficha aberta longa. P4.1 CI 49768419542 success, mas não detectava esses problemas. P4.2: numerais indivisíveis e coluna dimensionada; roseta com miolo em duas linhas; figuras de quatro perguntas e quatro disciplinas com zonas de texto próprias (sem hierarquia concêntrica enganosa); metadados do fichário agrupados e nota repetida removida, aviso didático global preservado. Capitalização dos exemplos, densidade móvel ajustada. Figura C inspecionada no código e não alterada, matriz J, Prancha, autoria A, interações e demais páginas preservadas. Critério novo: geometria real dos numerais e caixas de texto SVG, seis larguras, dois temas, DPR2 em 360/390, captura das fichas abertas e dos diagramas. Não confundir teste automático com inspeção visual. 
- Commit 5f9db1d6a73a263d1a100aaa6f073223c8cc81a6, Vercel dpl_EH9m395SJf9FJdDc8gZvSmxmRK8b READY, target null, sem aliases, 94 arquivos (92 anteriores idênticos por UID; fpb.html/css alterados). [Prévia](https://heuller-l0sb9roww-heullers-projects.vercel.app/fpb.html). CI [49769302033](https://github.com/Heuller/Heuller/actions/runs/49769302033) in_progress/pendente. Capturas ainda não inspecionadas. Produção dpl_71czBZtZnC1QLb3kQNrMKUQWedid intacta. P5 bloqueada até aceite visual.

## FPB / RE1 · Reorientação editorial transversal

- Heuller identificou que o problema principal é conceitual: estudos devem apresentar projeto, construção, competências e contribuição sob a perspectiva do recrutador/contratante/cliente, não ensinar integralmente o assunto. Aprovou a proposta RE1–RE6 e autorizou começar. P4.2 CI 49769302033 completed/success, porém sem aceite visual/editorial; suspensas P5/P6 do FPB até reorientação. RE1 leu cinco casos, home, Sobre, Serviços e Contato, documentação vigente; diagnóstico estático (contagem aproximada incluindo estados ocultos: Gabi 308, Carlos 334, Jackeline 282, Prisma 1673, FPB 2102). Três primeiros mais próximos do estudo profissional, Prisma/FPB com desvio didático. Contrato seis funções, três níveis de leitura, matriz ação/evidência/competência/utilidade, critérios de compreensão, proteção e QA. Plano FPB piloto, três composições propostas, laboratório complementar opcional, conservar gravura J/Prancha/figura C/essência Ofício, versões anteriores. Não alterar site nesta etapa, não alegar avaliação de leitores. Skills coordenação, direção e manutenção editorial consultadas. [Contrato](RE1-CONTRATO-EDITORIAL.md), [diagnóstico](RE1-DIAGNOSTICO-PILOTO.md). Branch preview/re1-editorial, base 48f04c95d57cb64470eda0abd9c694338495a993. Produção dpl_71czBZtZnC1QLb3kQNrMKUQWedid e prévia P4.2 dpl_EH9m395SJf9FJdDc8gZvSmxmRK8b READY confirmadas; sem novo deploy. Próximo: RE2, três composições reais do FPB em prévia protegida, avaliação antes de RE3.

## 2026-12-16 · RE2 — Piloto FPB

- Heuller autorizou iniciar R2 (RE2 no roteiro). Recuperados contexto, contrato e diagnóstico RE1, base e2a5495026b107e36984bf53a18649d494b2a0dc. Implementadas três composições estáticas e laboratório separado, mantendo arte e método aprovados e redação condensada em avaliação. Home apenas registro dos ativos. A padrão provisória. QA remoto configurado, sem afirmar execução ou inspeção. Produção não alterada. Ver RE2-FPB.md. Próximo: prévia protegida, CI e escolha A/B/C antes de RE3.

- Implementação [8fc157b6529fafadf606d10fe6f2de44e064f44e](https://github.com/Heuller/Heuller/commit/8fc157b6529fafadf606d10fe6f2de44e064f44e); Vercel dpl_ApFkpEE9G6vW812D3L3UMc8EYFnL READY, target null e sem aliases. [Prévia A](https://heuller-mnr6ht9ra-heullers-projects.vercel.app/fpb.html), [B](https://heuller-mnr6ht9ra-heullers-projects.vercel.app/fpb-dossie.html), [C](https://heuller-mnr6ht9ra-heullers-projects.vercel.app/fpb-ensaio.html), [laboratório](https://heuller-mnr6ht9ra-heullers-projects.vercel.app/fpb-laboratorio.html). 98 arquivos: 0 idênticos por UID, 0 modificados, 98 novos, 94 removidos. CI [49779262769](https://github.com/Heuller/Heuller/actions/runs/49779262769) in_progress na consulta. Estado do host não comprova renderização ou proteção HTTP verificada nesta rodada. Produção dpl_71czBZtZnC1QLb3kQNrMKUQWedid READY com aliases originais confirmados. Sem inspeção de capturas; escolha pendente. Próximo: verificar o CI do commit de implementação, revisar capturas e corrigir achados; RE3 após escolha.

- **Supersessão do deploy RE2:** a primeira implantação dpl_ApFkpEE9G6vW812D3L3UMc8EYFnL apresentou prefixo src/src na inspeção de arquivos, embora READY; não utilizar seus links nem o delta anterior. Corrigida a raiz do pacote, sem mudança do código: dpl_AuD3GD1P51SqkRGhWcN4LRHJ5niN READY, target null, sem aliases. [A](https://heuller-dufohwx1i-heullers-projects.vercel.app/fpb.html), [B](https://heuller-dufohwx1i-heullers-projects.vercel.app/fpb-dossie.html), [C](https://heuller-dufohwx1i-heullers-projects.vercel.app/fpb-ensaio.html), [laboratório](https://heuller-dufohwx1i-heullers-projects.vercel.app/fpb-laboratorio.html). Comparação de 98 arquivos contra P4.2: 92 idênticos por UID, 2 modificados (fpb.html/index.html), 4 novos, zero removidos. CI 49779262769 ainda in_progress; capturas e acesso HTTP não inspecionados. Produção intacta. Esta é a prévia candidata válida para avaliação.


## RE2.1 — alternativas mobile-first

Heuller relatou não perceber diferença entre as três propostas no celular; nenhuma escolhida. Causa identificada no CSS: breakpoint 760 unificava as colunas e títulos; A/C tinham abertura idêntica. RE2.1: A composição de revista com título serifado monumental, texto de abertura e prancha; B ficha/dossiê de autoria, tipografia sem serifa, papel e tabela de competências, autoria antes do desafio; C abertura vinho de exposição, gravura antecipada e evidência de método como primeira seção. Mesmo núcleo factual, gravura, coreografia, figura C, laboratório, links; nenhum novo ativo ou publicação. Teste RE2 49779262769 falhou após matriz visual por seletor ambíguo de trabalho (botão e duas fichas); seletor corrigido e captura de primeira dobra, verificação de ordem de seção adicionadas. Não equivalem a avaliação visual. RE3 segue bloqueado até escolha.

- RE2.1 código bcdb6f2c65e3549702d0935c995e4dca50e6cf44, Vercel dpl_75fsXvUsfKt5sV27s9rnsYUE6SYa READY, target null, sem aliases. [A](https://heuller-lysyac69i-heullers-projects.vercel.app/fpb.html), [B](https://heuller-lysyac69i-heullers-projects.vercel.app/fpb-dossie.html), [C](https://heuller-lysyac69i-heullers-projects.vercel.app/fpb-ensaio.html). 98 arquivos, 94 idênticos à RE2 por UID, 4 modificados (três páginas e CSS), zero novos/removidos. Produção dpl_71czBZtZnC1QLb3kQNrMKUQWedid READY com aliases preservados. CI [49781019603](https://github.com/Heuller/Heuller/actions/runs/49781019603) in_progress. Sem inspeção visual/HTTP desta rodada; escolha continua pendente.


## RE3 — Consolidação da C (início)

Heuller informou que gostou bastante da alternativa C da RE2.1; interpretada como escolha da direção visual para consolidar em prévia, não como aceite integral do conteúdo ou autorização de publicação. CI RE2.1 49781019603 completed/success; artefato 16989647118 listado, ainda não inspecionado. A composição C passa a ser fpb.html; retirado apenas o seletor provisório e ajustados numerais 01 evidência, 02 desafio, 03 construção, 04 autoria, 05 desdobramentos. Exportação deixa de incluir B/C alternativas, preservadas no Git e na prévia RE2.1; laboratório permanece. Sem mudança de arte, texto essencial, coreografias, CSS, home (exceto registro técnico) ou produção. Nova branch preview/re3-fpb, base 735f9dddb00cb6de288764659a532955ff2625c6. Validação RE3 em curso; compreensão por leitores externos, capturas e aceite final pendentes. RE4 não iniciado.

- RE3 início: commit d236fa67d95334d3b3952f97621d881cd132a50f, Vercel dpl_5LnujhxAcoVQA9GPjCL8EqcrhrzF READY, target null, sem aliases. [FPB C consolidada](https://heuller-d376bo3va-heullers-projects.vercel.app/fpb.html). 96 arquivos, 94 idênticos por UID, 2 modificados (fpb.html e registro de index.html), 2 alternativas excluídas exclusivamente do pacote candidato, histórico preservado. CI [49782015771](https://github.com/Heuller/Heuller/actions/runs/49782015771) in_progress. Produção dpl_71czBZtZnC1QLb3kQNrMKUQWedid READY com aliases preservados. Não verificados HTTP e capturas; próximo checkpoint verificar CI e leitura profissional, antes de RE4.


## RE3.1 — Regressão de contraste da abertura

Heuller enviou captura mobile da C consolidada: fundo claro e texto creme quase ilegível. Causa demonstrada na cascata: tintas.css aplica pseudo-elemento ::before com papel e sombra a body[data-proof] main > section:first-child. Retirada do seletor de comparação na RE3 tornou a abertura primeira filha e ativou a camada que cobre sua cor vinho. RE3 CI 49782015771 completed/success, mas não verificava pintura nem contraste. Correção restrita à abertura C canônica em fpb-re2.css: suprimir pseudo-elemento compartilhado, manter fundo vinho próprio, cabeçalho e outros estudos inalterados. Acrescentado teste com CSS computado, contraste >= 4,5:1 de textos da abertura, amostragem de pixels renderizados (Pillow), seis larguras, temas e sem JS. Não alterar arte, redação, movimento ou produção. QA e prévia pendentes.

- RE3.1 código 356cca2ca48d00d549481ca6433ba2c3cd15fa63, Vercel dpl_H6QSuGfX8XsNh3PTaKqDvrjW9NJ6 READY, target null, sem aliases. [Prévia corrigida](https://heuller-3u6woafd2-heullers-projects.vercel.app/fpb.html). Dos 96 arquivos do pacote, 95 idênticos por UID, apenas fpb-re2.css modificado, zero removidos. CI [49782420398](https://github.com/Heuller/Heuller/actions/runs/49782420398) in_progress. Produção dpl_71czBZtZnC1QLb3kQNrMKUQWedid READY com aliases originais. Correção implementada, ainda sem inspeção de captura ou verificação HTTP direta; não declarar regressão resolvida visualmente antes do teste e avaliação. RE4 suspensa até validar contraste.


## 2026-12-16 · RE4.1 — Prisma

# RE4.1 — Prisma: estudo profissional
16/12/2026. Base 77a6d5a67b5c32e8c3f0f4b9bde80c305974e638. Heuller autorizou continuar com atenção às regressões. RE3.1: CI 49782420398 falhou na asserção RGB apesar do valor computado registrado corresponder; não atribuir causa sem prova. CI posterior 49800350646, SHA base, completed/success, log confirma matriz e pixels; artefato 16999103285 baixado e capturas 390 px claro/escuro inspecionadas, vinho e texto legível. Aprovação para seguir não autoriza publicação. RE4.1 é proposta editorial com identidade original preservada, não redesign. Abertura original, Espectro/Giroscópio, prancha botânica e varredura, Inventário e números da base documentada 1.2 preservados. Prosa condensada, papel profissional explícito, demonstrações e referências em prisma-laboratorio.html, links para âncoras antigas, estado experimental e limites explícitos. Não introduzir dado pessoal, diagnóstico, validação, métrica de resultado ou novos serviços. O laboratório mantém os três demonstradores originais. FPB intocado. Gabi/Carlos/Jackeline aguardam avaliação crítica na RE4.2. Testes de cor pintada, contraste, links, navegação, laboratório e regressão FPB configurados; execução pendente.

- RE4.1 commit c861878a96e6d2de35fafbab6dbca7fd479f70e7; Vercel dpl_6y1DNXJrYmbcuSPfD42dTwa5yBP2 READY, target null, sem aliases. [Prisma](https://heuller-38uoqfjpp-heullers-projects.vercel.app/prisma.html), [laboratório](https://heuller-38uoqfjpp-heullers-projects.vercel.app/prisma-laboratorio.html), [FPB](https://heuller-38uoqfjpp-heullers-projects.vercel.app/fpb.html). 97 arquivos, 93 idênticos por UID à RE3.1, 3 modificados (prisma.html, prisma.css, index.html exclusivamente registro), 1 novo laboratório, zero removidos. Produção dpl_71czBZtZnC1QLb3kQNrMKUQWedid READY e aliases originais. CI [49874922325](https://github.com/Heuller/Heuller/actions/runs/49874922325) in_progress; não afirmar aprovação de contraste, visual ou HTTP da nova revisão antes das evidências. Próxima ação: checar CI e inspecionar capturas da RE4.1; avaliação de Heuller antes de RE4.2.


## RE4.1 — Retorno sobre coerência e movimento

Heuller questionou a diferença de critérios entre Prisma e FPB e relatou possível ausência da animação da camisa. Comparação exata entre base 77a6d5a67b5c32e8c3f0f4b9bde80c305974e638 e candidato c861878a96e6d2de35fafbab6dbca7fd479f70e7: prisma-scene.js idêntico por SHA e elemento figure.prisma-specimen integralmente idêntico; varredura, chamadas, botão e coreografia não foram removidos. Não demonstra reprodução real no aparelho. RE4.1 seguiu o contrato editorial RE1 mas não explorou composições como RE2; decisão de intervenção conservadora não submetida previamente, não homologada. CI 49874922325 completed/failure no último assert imediato de visibilidade de Espectro após alteração de prefers-reduced-motion, após os demais checks anteriores; falha não prova ausência da varredura. Teste revisado para aguardar estado real e cancelamento, acrescentados cenários automáticos/replay da camisa em duas rotas, três larguras, redução de movimento e capturas temporais. Sem alterações no site ou deploy. Aguardar resultado desta nova evidência antes de declarar funcionamento; suspender RE4.2 e propor exploração visual do Prisma com o rigor do FPB, preservando ativos e movimentos.


## RE4.2 — Três composições do Prisma

Heuller autorizou refinar com os critérios do FPB. RE4.1 CI 49875622449 completed/success, artefato 17036217517 baixado; primeira dobra 390 claro e camisa em estado inicial automático inspecionados. Teste anterior verificou reprodução automática, repetição e cancelamento em 360/390/1366 nas duas rotas, sem afirmar fluidez em aparelho físico. Baseline mostra abertura convencional com gravura após muito texto. Nova branch preview/re42-prisma, base 31a83e165f77406ca08cbbd66c6af2d3498b2ee3. A Atlas editorial: papel mineral, título serifado e inventário como primeira evidência. B Estúdio de análise: verde profundo, abertura de exposição, camisa animada como primeira evidência, desenho e botão mantidos. C Arquivo cromático: papel creme, identificação técnica, números 164/12 já documentados, autoria e competências primeiro. As três preservam fatos, papéis, rotas, figura Espectro e figura da camisa integralmente, JS de movimento e laboratório; não impõem a composição do FPB. Cores de abertura locais, proteção explícita contra pseudo-elemento compartilhado. Sem produção. A provisória na rota principal; escolha e inspeção do candidato pendentes. CI verifica matriz, cores computadas e pixels, âncoras, ordem das seções, ambas animações (varredura em todas alternativas e laboratório), regressão FPB. Não alegar aprovação antes de execução. B recomendada por vincular evidência em movimento à narrativa; nenhuma escolhida.
