# Contato · revisão da R17 em 15/12/2026

**Tarefa.** Partir de um trabalho e pedir uma proposta sobre um serviço. Quem já sabe o que precisa deve encontrar o canal sem preencher nada. Quem precisa de ajuda pode elaborar uma mensagem, ler o texto e decidir se quer compartilhá-lo. O teste local termina quando o navegador prepara o destino correto ou entrega o texto à função de cópia. Abertura do aplicativo e recebimento continuam pendentes.

## O que a atualização do Ateliê Web trouxe

Aplicamos o roteiro R08 do Ateliê Web 1.7.0. A repetição da tarefa revelou dois problemas que uma imagem da página pronta não mostrava. Ao apagar o rascunho e voltar, era necessário alterar uma resposta para gerar o texto de novo. Depois de alternar versões, o botão podia exibir a ação da rodada anterior. Corrigimos a regeneração e o rótulo. A comparação dos símbolos revelou uma seta ausente na fonte. O link do Instagram agora usa a mesma seta em SVG dos outros canais.

## Dois caminhos para conversar

| Passagem | Ações e campos redigitados | Foco, dados e confirmação | Escolha |
| --- | --- | --- | --- |
| Direto | Abrir Contato e escolher um canal. Zero campos. | Número e perfil visíveis mesmo sem JavaScript na exportação completa. Endereços comparados aos textos. | Manter os dois links no início. WhatsApp primeiro pela ordem indicada por Heuller. |
| Com roteiro | Um Gole de Gabi → Serviços → Sites → Conversar sobre este serviço → Preparar uma mensagem. Escrever o objetivo e, no teste, três detalhes opcionais. | Área já selecionada. Enter na revisão leva o foco ao título. A edição, os acentos, o sinal de mais e o & chegam ao destino interceptado. | Só o objetivo é obrigatório para compor. A pessoa pode editar antes de abrir a conversa. |
| Segunda passagem | Voltar e revisar sem alterar respostas. Depois trocar apenas a área para Sistemas editoriais e revisar outra vez. Zero campos de texto redigitados. | A primeira volta mantém a edição manual. A segunda mantém as quatro respostas e oferece recuperar a edição anterior ou usar a versão atual. | Manter uma versão anterior enquanto a página estiver aberta. Não prometer histórico após recarregar. |
| Erro de preenchimento | Tentar revisar sem objetivo ou abrir uma mensagem em branco. | O aviso identifica o campo, que recebe foco. Voltar e revisar recria o texto apagado a partir das respostas. Nenhuma abertura no erro. | Preservar as respostas durante a correção. |
| Cópia bloqueada | Bloquear gravação, copiar número ou texto. Repetir com permissão simulada. | A falha seleciona o conteúdo e orienta a cópia manual. A confirmação de cópia depende do sucesso da operação. | Texto selecionável e perfil acessível também depois da revisão. |
| Texto longo | Exceder 1.750 caracteres na representação codificada. | O aviso recomenda copiar antes de abrir. A conversa é preparada sem anexar texto, que continua disponível na página. | Limite preventivo local para o link. Mensagens nunca são truncadas. |

O portfólio usa apenas o identificador do serviço na consulta. O texto não entra na URL do portfólio, no armazenamento local ou em um formulário de servidor. Ao escolher abrir o WhatsApp com o rascunho, a pessoa compartilha o texto com o serviço externo pelo link. O Instagram recebe uma visita ao perfil. A pessoa controla a colagem e o envio.

## Referências e limites

- O [catálogo do Inspicado](https://inspicado.com/flows/copying-a-link) exibiu apenas o carregamento dos fluxos no HTML consultado. Entrada, confirmação, erro e retorno desse exemplo ficaram desconhecidos.
- As categorias de formulários do [CTA Gallery](https://cta.gallery/) e rodapés tipográficos e ilustrados do [Footer](https://footer.design/) orientaram a comparação entre o convite final e a página de redação. A capa termina com um convite único e preserva a navegação do rodapé.
- O [60fps](https://60fps.design/) listou Wabi, “Copy Prompt”, e Plasma, “Button Color Error”. Os títulos sugeriram testar cópia e erro. Os vídeos não foram avaliados. O resultado descrito acima vem dos testes locais.

## Verificação reproduzível

Com a [exportação completa](README.md), executar os testes em Chromium local. Em 390 px com toque emulado e em 1280 px, o script `tools/contact.py` intercepta a abertura da conversa, simula a área de transferência e bloqueia requisições externas. Verifica também os seis serviços, parâmetro desconhecido, retorno pelo teclado, links sem JavaScript e redução de movimento. A auditoria com axe-core cobre as regras selecionadas nas sete páginas e os estados de erro e revisão no tema escuro.

A inspeção visual incluiu o encaixe da navegação em 761 px e a revisão em fundo escuro. O aumento da fonte raiz a 200% em 390 e 1280 px não gerou rolagem horizontal no roteiro. Esse ensaio não substitui ampliação real, leitor de tela, Safari no iPhone, Chrome no Android, avaliação por visitantes ou confirmação de entrega por Heuller.
