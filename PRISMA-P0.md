# Prisma P0 — Fundação extensível

Base: preview/arte-transversal, 13416abb929bfec40fa4fa0f0f98a61fbbd34dd6. Produção R23 intacta; a base inclui revisões ainda em avaliação, não implica aceite. Nenhum estudo Prisma, gravura ou dado pessoal incluído nesta rodada.

- A home é a fonte da ordem e das rotas. Em cada .project, a .cover declara data-motion, data-transition (único), data-tilt opcional, data-record="true" apenas para registro privado autorizado, data-assets com nomes de ativos adicionais separados por espaço. O img fornece a matriz SVG. Preservar id e links únicos.
- Para uma nova obra, adicionar a coreografia pelo identificador em projectMotions. Sem registro, a imagem permanece estática. Os valores e quadros de Gomo, Grão e Eco são os anteriores. O tamanho da pilha vem do número de obras; a navegação continua baseada no DOM e histórico.
- A página individual mantém view-transition-name igual ao data-transition da capa. O CSS usa view-transition-class para nomes novos em navegadores compatíveis, preservando seletores e inclinação antigos. Sem suporte, a navegação continua nativa; os estudos anteriores conservam as regras originais.
- O exportador obtém páginas e ativos pelo catálogo HTML; mantém lista explícita dos demais recursos e só ativa templates privados marcados. Não copiar diretórios inteiros, dados privados ou cadernos de avaliação.
- Álbum: quantidade de colunas desktop acompanha o número de pranchas em JS. A ordem, textos numerados, amostras e miniaturas ainda precisam ser editados junto da nova obra; a impressão e lupa já usam as pranchas do DOM.

Testes novos: python tools/prisma_p0.py (catálogo de três obras, simulação isolada com cinco, exportação e ativo ausente). Testes anteriores continuam válidos. Homologação de navegador e de deployment deve ser registrada separadamente, sem alegar execução antes do resultado.
