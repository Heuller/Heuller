# CONTEXT — heuller. / memória operacional viva

**Atualização:** 2026-12-14 | **Checkpoint:** R11 entregue para avaliação; proprietário ainda vai conferir. **Próximo:** acolher feedback R11, corrigir se necessário; R12 só após autorização. Este arquivo não é uma autorização de produção.

## 1. Como retomar e manter esta memória

Este é o ponto de entrada para Ateliê Web, Codex e outros agentes. A referência estável é a branch `context` deste repositório, caminho `CONTEXT.md`; o mesmo arquivo acompanha a branch de trabalho atual. Leia-o ANTES de propor ou implementar alterações. Confira o head real, a prévia vigente, `DESIGN.md`, `DECISIONS.md`, `ROADMAP.md`, `CONTENT.md`, `SITE.md` e `HANDOFF.md` na branch de trabalho, e o código pertinente. O contexto orienta; não substitui verificação do código/deploy ou instruções mais recentes do proprietário.

A cada rodada relevante (briefing, avaliação, decisão, correção, implementação, auditoria, entrega, bloqueio ou mudança de plano), atualizar o resumo de estado e acrescentar uma entrada cronológica, inclusive quando não houver mudança no site. Registrar o que foi pedido, aceito, rejeitado e ainda não decidido; mudanças reais e arquivos; branch, commit de implementação quando houver, URL e ID de prévia; evidências, testes realmente executados e limitações; próxima ação autorizada e perguntas em aberto. Preservar histórico; corrigir informação anterior com nota de supersessão, não apagar. Commitar a atualização na branch ativa e manter a branch `context` alinhada ao mesmo arquivo (fast-forward seguro quando possível; se históricos divergem, atualizar só o documento na branch de memória com controle de versão, sem force push nem alteração de produção). Antes de responder, reler a versão gravada. Se o conector impedir gravação, declarar o bloqueio e fornecer delta recuperável, nunca fingir que registrou.

**Colaboração:** Heuller autoriza e incentiva perguntas de alinhamento sempre que houver dúvidas relevantes, não só ao iniciar projeto. No máximo cinco perguntas independentes por resposta/rodada; não há mínimo. Recuperar respostas já dadas, evitar repetição e perguntar preferências ou dados que mudem identidade, conteúdo, escopo comercial, autorização de ativos, UX e aceite. Executar autonomamente mudanças reversíveis já autorizadas. Não interpretar silêncio como aprovação. Registrar respostas e decisões na próxima atualização. Não publicar, mesclar main ou remover proteção sem autorização explícita. Ateliê Web 1.6.2 já contém a regra das cinco perguntas; esta rodada solicita também o protocolo de CONTEXT em cada entrega.

**Privacidade:** repositório público. Este arquivo guarda memória profissional e técnica, não conversas integrais, dados pessoais privados, credenciais, preços de negociação, conteúdo clínico ou materiais de clientes sem autorização. Imagens e fontes do pacote continuam fora do GitHub público; autorizações de reutilização ainda pendentes. Nunca guardar tokens de acesso ou URLs assinadas. Links de previews protegidas são para revisão; noindex não equivale a proteção.

## 2. Objetivo e posicionamento

Criar uma plataforma pessoal autoral que impressione, prove competência e gere contratação por profissionais, especialistas e marcas autorais (prioridade), com expansão para organizações. Não uma agência genérica, currículo escolar ilustrado ou portfólio de programador convencional. Princípio aprovado: “Meu site não deve parecer o site de um profissional que utiliza inteligência artificial. Deve parecer o site de um diretor criativo que sabe utilizá-la como instrumento.”

Ciência da Informação/Biblioteconomia é o fundamento intelectual; direção criativa é a expressão; tecnologia é o instrumento. Profissional da informação graduado pela UFG, atuação profissional desde 2019, gastronomia em curso; “especialista em mídias” é posicionamento profissional, não titulação acadêmica. Confirmar datas e credenciais detalhadas na R12. Competências principais: sites e experiências digitais, direção criativa/identidade digital. Complementares: arquitetura da informação, sistemas editoriais/programação recorrente, produção visual/audiovisual e IA aplicada sob escopo. Pesquisa/escrita atravessam as áreas; gastronomia computacional é especialização futura, não serviço consolidado. Orçamentos personalizados; sem preço público nem garantias de resultados. O projeto imobiliário mostrou potencial de sistemas editoriais, frequência de publicação, materiais comerciais e produção audiovisual, mas permanece estudo conceitual, sem cliente/campanha imobiliária comprovada.

## 3. Identidade aprovada e invariantes

- Marca **heuller.** minúscula com ponto final azul; manifesto “O conhecimento como matéria-prima.”; oferta da abertura “Sites, direção criativa e sistemas editoriais.”
- Direção **C1 Floração, R06**, escolhida depois dos experimentos Codex; visual e cores da R07 aprovados. Informação como matéria viva: organização, relações, transformação e crescimento. Não repetir flores por decoração. Preservar a identidade ao construir cada peça como parte do todo.
- Paleta: amarelo #FFC400 (superfície da abertura), verde #164E38 (estrutura/texto), azul #1D39AE (ponto, foco, contraste), vermelhão #F34921, laranja #FF7514 (expressão), nervuras #761C06. Superfícies claras em áreas de leitura são possíveis; usar cor por função. Paletas anteriores eram exploração, não padrão vigente.
- Fontes locais: Space Grotesk (marca), Bricolage Grotesque (manifesto/títulos, peso 640, wdth 94 na abertura), Manrope (corpo e navegação). Preservar arquivos e licença OFL. Não substituir por Arial como decisão de design.
- Flor: 34 pétalas, passo angular 2,4 rad (~137,51°), seis pares de nervuras (13 linhas incluindo central), abertura 3200 ms, DPR máximo 2, Canvas com SVG estático de contingência, gesto/toque e teclado, movimento reduzido, pausa fora da tela. Fórmula artística original congelada; estudar laboratório original em vez de inventar nova.
- Mobile primeiro; hierarquia editorial, assimetria controlada, variação de ritmo, recortes relacionados à gramática visual, registro autêntico de projetos. Movimento expressivo com motivo e alternativa acessível. Nada de bege generalizado, clichê editorial com serifa ornamental, neon/gradientes sem propósito, cartões repetidos com ícones genéricos, 3D gratuito, slogans vazios, simulações de telas ou captura de versão desatualizada.
- Qualidade desejada: impacto, inteligência, competência; alto grau de ousadia sem perda de legibilidade. O site deve demonstrar as próprias competências vendidas. Aprovado não significa imutável em face de problema de acesso/segurança; correção deve ser justificada e revisada.

## 4. Arquitetura e conteúdo

Home curada: manifesto, trabalhos selecionados, colaboração/serviços, método, laboratório (futuro), sobre, contato (futuro). Páginas internas com profundidade: projetos/estudos de caso; serviços e método; sobre e currículo em três níveis; Atlas; laboratório; contato. Mostrar o suficiente na home para entender oferta, ver provas e iniciar contratação; acervo detalhado nas páginas próprias. Não anunciar link para página inexistente.

Trabalhos:
- Um Gole de Gabi — https://umgoledegabi.vercel.app/ — repositório Heuller/Bakery. Pop Editorial, comunicação/educação gastronômica, serviços, repertório técnico navegável. Foto de torta + trecho real da abertura “Pão e doce que a sua equipe sabe fazer.” é composição editorial, NÃO screenshot. Captura autêntica pendente.
- Carlos Braghin — https://carlosbraghin.vercel.app/ — Heuller/braghin. Domínio anterior braghin.vercel.app redireciona; confirmar novamente quando necessário. Comunicação B2B especializada em café, cerveja, cachaça e harmonização, credenciais e audiovisual. Captura real desktop R09, preservada.
- Jackeline Alves — https://jackelinepsi.vercel.app/ — Heuller/jackeline-psicologa. Direção de arte editorial, fotografia, narrativa, psicologia e psicanálise. Captura R09 não correspondia ao estado atual segundo o proprietário; R10 mobile também rejeitada pela qualidade. **R10.1 usa a imagem desktop fornecida pelo próprio Heuller, 1427×723, 61088 bytes, sem recorte/recompressão, nas duas páginas; manter até nova decisão.** Não atribuir SHA de deployment à captura fornecida sem verificação.
- Proposta imobiliária: estudo conceitual (revista comercial, programação semanal, kits de imóveis, produção e programação de Instagram/Facebook, ambientação virtual com transparência). Não alegar contratação/resultado.
- Atlas futuro: Ateliê Web, Atlas Literário, Oficina do Paladar Brasileiro, Formação do Paladar Brasileiro, El Guapo, Floração e demais trabalhos com status real. Metadados, taxonomias, filtros e relações, não simples galeria.
- Laboratório futuro: flor original já implementada; tipografia cinética, cartografias, escultura digital, ensaios audiovisuais e gastronomia computacional são ideias pendentes de implementação/prova.

## 5. Estado técnico atual (não confundir com release)

Repositório oficial: https://github.com/Heuller/Heuller — público; `main` reservada, não mesclar. Projeto Vercel: heullers-projects/heuller; projeto `prj_gg0WHezdRAyPgZA9HBWXemzwEu4r`. SSO para todas as implantações, noindex. Deploys diretos protegidos em staging, sem promoção; integração GitHub existe, mas os arquivos binários não estão disponíveis na branch pública e o deploy direto não é build automático do GitHub. Não alterar proteção, domínio ou indexação.

Branch de trabalho: `preview/r11-servicos`. Commit de implementação: `33356a8b4a56d29264da0311fae0c5392b350901`; commit documental anterior a este CONTEXT: `fef587ae9ae08b75f9282d12f0a6bf4414cfefb6`. Confirmar head atual a cada retomada. Prévia R11: https://heuller-l5kzbl88x-heullers-projects.vercel.app/ — deployment `dpl_D2yLtMygPPoyN3ZpLk6LebfDiZDG`, READY/HTTP 200 na entrega. Serviços: /servicos.html; casos: /gabi.html, /braghin.html, /jackeline.html. Home: #projetos, #obra0–2, #servicos, #metodo, #sobre.

Código estático em site/: index.html, style.css, flor.js, case.css, services.css, três páginas de casos e servicos.html. Exportador tools/portable.py; ASSETS.sha256 e CAPTURES.json documentam integridade. Pacote original C1 contém laboratório, fontes, fotos, histórico bundle; handoff R07 contém HTML portátil. Não inventar ativos ausentes; recuperar originais autorizados. Histórico Codex R05/R06 e R07 local não foi importado como ancestralidade Git; consolidação R08 é descendente da R04. Não alegar falso merge. README antigo conserva título R10 e delta R11; ler junto aos docs.

## 6. Histórico cronológico consolidado

A cronologia inicial é reconstrução das decisões registradas na conversa e no material de handoff, não reprodução de logs ausentes. Estados de QA referem-se à revisão específica.

| Marco | Trabalho e decisão | Evidência / status |
|---|---|---|
| Início, R01–R02 | Briefing de marca pessoal + portfólio comercial; identidade intelectual contemporânea, experimentação, arquitetura da informação e criação. Exploração Matéria Viva + Atlas, escultura, cartografia, filtros, responsividade. Marca heuller. apreciada. | Protótipo R02 recuperado localmente; não inventar hashes nem URLs inexistentes. |
| R03 | Expandiu estudos de caso, serviços, Atlas, laboratório e briefing local. Repositório oficial escolhido pelo usuário após confirmação de que “euler” era Heuller/Heuller. Vercel vinculado; primeira implantação classificada produção automaticamente, protegida e substituída por staging de revisão. | preview/r03; a6f67d3; https://heuller-ggzlyosgt-heullers-projects.vercel.app/. Visual rejeitado; não reutilizar direção. |
| Interlúdio comercial | Revista de serviços para corretora, revisão de preços e frequência, kits para imóvel vazio/mobiliado e conteúdo editorial, produção versus programação Instagram/Facebook; revista V5 e minicurrículo escolhido. Aprendizado: oferta em sistemas de comunicação, não posts isolados. | Projeto conceitual; não confundir com cliente concluído. Preços particulares não publicados aqui. |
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
- R12: narrativa de trajetória e currículo em três níveis; verificar datas, credenciais, materiais e autorização de publicação. Evitar parecer currículo escolar ou lista dispersa. R13: contato/briefing opcional e percurso comercial; confirmar canais e tratamento de dados. R14: Atlas com metadados/filtros; R15: laboratório com experiências reais; R16: orquestração visual/editorial/temporal; R17: auditoria de UX/UI, acessibilidade, desempenho, responsividade, SEO, segurança, lançamento autorizado. Núcleo comercial R13 pode ser publicável somente com gate específico e aprovação.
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
- Mudanças desta rodada: documento CONTEXT.md, referência estável de memória e protocolo de manutenção do plugin. Verificar a release efetivamente gravada antes de afirmar versão.
- Base documental: decisões da conversa, README, DESIGN, SITE, ROADMAP, CONTENT, DECISIONS e HANDOFF da R11. R01/R02 e handoff inicial reconstruídos com limites explicitados. Próximo: aguardar avaliação R11 e registrar o retorno.
