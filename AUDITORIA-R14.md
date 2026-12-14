# Auditoria de direção criativa e experiência · R13 → R14

14 de dezembro de 2026 · Portfólio de Heuller Richard

**Conclusão.** A abertura da R13 já tem um gesto próprio. A perda de identidade acontece na rolagem, quando a obra generativa dá lugar a três cartões com a mesma interação, seguidos de três seções com a mesma hierarquia. A R14 leva a ideia de um acervo vivo até as páginas de cada trabalho.

A avaliação parte da [R13](https://heuller-hjj42f901-heullers-projects.vercel.app/), árvore do site em `1af085e`, idêntica à implantação de `48e7dc1`. Comparei capturas locais em Chromium com e sem movimento. Os padrões abaixo aparecem em muitos sites de produto. A semelhança visual não permite determinar a autoria de um site ou medir o efeito sobre contratações.

## O que mudou

| Impacto | Evidência na R13 e risco para a leitura | Decisão na R14 | Como conferir |
|---|---|---|---|
| Alto · Projetos | Três cartões com cantos arredondados, área de atuação e a mesma ampliação ao passar o mouse. A contribuição profissional só aparecia depois do clique. | Cada obra ganhou escala, texto sobre uma decisão de criação e uma ilustração que se move de modo próprio. | Percorra os trabalhos e abra os casos. A capa deve acompanhar o título também na volta. |
| Alto · Conteúdo | Os três casos abriam o desenvolvimento com “O problema de comunicação”. A frase cabia em qualquer cliente. | A entrada parte da confeitaria, da contratação de um palestrante ou do primeiro contato com uma psicóloga. | Leia os três títulos de contexto sem o nome dos clientes. Identifique o projeto pelo assunto. |
| Alto · Evidência | O link de IA aplicada apontava para Floração. Uma animação programada em Canvas não comprova um serviço de IA. | Removi a associação e preservei o serviço como possibilidade sujeita a avaliação. | Em Serviços, verificar escopo e condições. A flor permanece acessível na abertura. |
| Médio · Navegação | Os ícones grade/lista não explicavam a diferença. O zoom dependia do mouse. | Exposição e Índice têm nomes visíveis. A exibição acompanha a rolagem nativa. No celular, cada imagem fica junto da legenda. | Trocar de modo, abrir um caso por teclado, navegar por toque e retornar. |
| Médio · Ritmo | Serviços, Método e Sobre repetiam asterisco, etiqueta monoespaçada, título com ponto colorido e composição em metades. | Livro interativo em Serviços, cinco perguntas em fundo ultramarino no Método e uma passagem em primeira pessoa no perfil. A marca e a flor continuam ancorando a página. | Em Serviços, alterne o foco. No Método, use as setas e as teclas Home e End. |
| Médio · Voz | “Criação com intenção” e as descrições sucessivas iniciadas por “Para…” ofereciam pouco contexto para escolher um serviço. | Textos sobre decisões concretas, como atualizar filtros de um acervo ou definir o que varia de uma edição para outra. | Compare arquitetura da informação e sistemas editoriais. |
| Baixo · Acabamento | Botões em cápsula e setas repetidas competiam com a tipografia. | Links de leitura sublinhados e traços desenhados aproximam a abertura e as perguntas. | Verificar foco, contraste e identificação das ações nos dois temas. |

## Limites e pendências

- **Contato profissional** é a principal lacuna para contratação. Sem um destino comercial autorizado, o rodapé segue com o GitHub. Nenhum endereço pessoal foi inferido.
- **Prova dos trabalhos.** As capas são ilustrações criadas para esta exposição. Não representam as telas dos clientes. Os estudos apontam para os sites publicados. A inclusão dos materiais originais continua sujeita à disponibilidade e aos direitos de uso.
- **Qualidade.** O trabalho usa HTML estático, fonte local, CSS e JavaScript nativo. A animação da flor e o SVG de contingência são os mesmos da R13. Sem rolagem capturada ou temporizador para avançar a exposição. As transições entre documentos dependem do navegador.
- **Proteção.** A prévia mantém noindex e autenticação da Vercel. Nenhum rastreador ou mecanismo de coleta foi adicionado. A revisão de conteúdo não equivale a auditoria de segurança ou de SEO de produção.

## Evidência e reprodução

Na raiz do repositório, use `python -m http.server 8070 --directory site` e execute os comandos abaixo com Playwright para Python e Chromium disponíveis.

- `python tools/check.py` verifica seis páginas em 11 larguras de 320 a 1920 px, destinos internos, menu, índice, temas, método, flor e contingência sem JavaScript. Defina AXE_JS com o caminho de axe.min.js para verificar as regras WCAG selecionadas em 390 e 1280 px.
- `python tools/motion.py` acompanha a progressão das animações em 1366 × 840 e 390 × 840, a interrupção ao sair, a rolagem inversa no desktop, o livro, o teclado e a troca em execução para movimento reduzido.
- Exposição e Índice também foram verificados em Chromium com axe-core 4.10.3 nas larguras 320, 390, 768, 900 e 1440 px. Não foram detectadas violações nas regras aplicadas. Houve revisão visual de quadros em movimento e em repouso. Não houve teste de conversão, validação com leitores de tela, aparelho físico, Safari ou Firefox.
