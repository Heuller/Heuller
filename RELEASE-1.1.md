# Release 1.1 — Continuidade espacial

17/12/2026. Heuller autorizou expressamente a publicação após EX5. Mantidos noindex,nofollow, domínio, proteção das prévias, canais e três registros autorizados. Produto B consolidado EX4, seis projetos, 13 páginas; Fio descartado. QA EX5 integral e focal success (50113532909 e 50113561948); 182 cenários, 30 percursos/verificações, 26 sem JS, zero falhas/violações axe. Resultado laboratorial, não certifica WCAG.

## Delta final

Branch release/1.1-ex5, produto 45e997419787c084df87ff573840daa7a4b96f8e. Apenas site/oficina.html e site/oficina-paladar.svg alterados em relação ao candidato: escurecimento da faixa 02/FONTE de #c06645 para #a35034, contraste nominal com #fff1d5 de 3,595 para 5,006:1; marcador data-publishable=false retirado da Oficina mediante autorização. Sem mudanças de geometria, movimento ou links. Reutilização dos testes prévios e verificação estática focal/HTTP, sem nova auditoria integral/browser após delta. Registros de contraste inconclusivos remanescentes não equivalem a violações comprovadas; revisão manual integral, dispositivos físicos e recebimento de contato pendentes. LCP mobile histórico home ~3,23 s (Lighthouse 92); sem novo desempenho medido na produção.

## Publicação e verificação

Preview final dpl_CVZHiVSWA2c28iLPLqGQ2FxSCfs3 READY; 67 arquivos, 65 idênticos ao candidato anterior, dois deltas esperados. HTTP autenticado de home, Oficina, SVG e contato, todos 200; seis projetos, cor e ausência do marcador, contato sem fixture. Main avançado sem force (36061046e1578f8bee2c1683d21b52b2ee4bec66 → 45e997419787c084df87ff573840daa7a4b96f8e), com SHA esperado e ancestralidade confirmada. Promoção direta da prévia recusada pela API (422: target precisa ser production); redeploy do mesmo ID com target production executado com sucesso. Produção dpl_2ooR1An5iYf5LQY1VAbzNwDwSsA2 READY, aliases heuller.vercel.app e heuller-heullers-projects.vercel.app. Manifesto 67/67 paths/UID idênticos à prévia final. Domínio oficial confirmado no deployment novo. HTTP 200 nas 13 páginas, todas noindex,nofollow, nenhum marcador data-publishable=false, nenhum fixture de contato. Home seis projetos; Oficina nova cor; links WhatsApp/Instagram presentes, bytes de contato e três WebP idênticos aos da produção 1.0. Nenhuma mensagem enviada. HTTP verificado pelo conector autorizado; não foi feita comparação SHA-256 de todas as respostas HTTP nem teste de browser físico pós-release. Manifesto abaixo contém UIDs de fonte do provedor, não SHA-256 de respostas HTTP.

## Restauração

Produção anterior dpl_D5aBfN4ZGjcNZYgm7SygBLp7RxAd. Restaurar somente se autorizado; manter política de indexação e proteção das prévias. Não alterar DNS ou reescrever histórico Git.

## Manifesto (UID Vercel por caminho)

```
7e3a7feba617c41a87ff8bc99b2366111d87e8a4  braghin-interface.webp
35b4825a7de44dc7af1c643cc14d7e058830543c  braghin.html
c3b447eee93fd9696318186a860e8c8884068394  braghin.svg
22d8e4e10c69e05feade141a03b9763edc8507a6  camadas.svg
89c3006613bd890605edea52123491f7c93f31bd  contato.css
17df4825247c65acb647e0b19aa93c85f4d7c196  contato.html
eec97f85d0b42f546d74d84ac5c243cc15a25132  contato.js
542db40c368b01f20b7b55bc6ae50a3957bd4b87  correio.js
878a4d679bb402028dd4d40a62ea01de21f3fac5  correio.svg
1d2715087f18fa8515c87572a8a20cab173b9af4  corte.svg
196848b436c77d2d0dcbf747076cfc676d755859  envelope.svg
b4210ecbdf56cfdd6518f4ef2fd5ca13556b499b  estudos.css
e3d8979013d88dab0fd2b50e62a4a28bd2b0d51a  exposicao.js
26e6f0da2c0f14043bcfc201c95ed985cf37f10d  flor.js
37a1ee728758faad6379d3e321353fd7b6022c00  flor.svg
74a6033fd182ed48ea6214d198d78a1031ef7166  fonts/OFL
1dc43590a4940e2df9f51280324048c4780648e4  fonts/anton/OFL
b9beea08045a9cbadc819734ff402abe8c081bfb  fonts/anton/anton.woff2
c57593e0adc4cf99dd9e67cb782242220a061a9d  fonts/dm-sans.woff2
da916812f71161b08a751133c74ac356a374585b  fonts/instrument/OFL
37ddf465bbcc252776a37dcf28179a3ca590363b  fonts/instrument/instrument.woff2
24e6c99ca08b1e5acc92cf106c586f491ed15151  fonts/instrument/italic.woff2
6516600d50ee976df48e01f7cd4ad780e2b17b8a  fpb-lab.js
6c5a88f8c41b5dd6a887842f7fdeb899d9dd6f82  fpb-laboratorio.html
0c5555a6c6f0e3fe5eb8268d72105f8657819ff4  fpb-motion.js
5937eb7ffdc5b303e801be05fd8a1a2e0c10db8c  fpb-player.js
f73bdf95cd4da47f84403768805f1e0c429f4ea6  fpb-re2.css
2b8e14f2b0ef012a96b6bc352f2b3194206d1219  fpb-scene.js
27a6bfede5e22b46db95f5ed2f5fe119ab9ece52  fpb.css
0801bb51c06834c0985fc1ec8ab2b64072016c53  fpb.html
fd8247a7c3dd048015db887f2aedf70ad9001d12  fpb.svg
0e6bcf218ea9851cf0f41c659b466f4990195b4f  gabi.html
48d1357f15be36740378a502a92c11e457431e1c  gabi.svg
e01fb83c60f6327db9991d9afa4290e16524a067  gravuras.css
404321c757ba0ee89037b37cb3660f3549f58129  gravuras.html
1c1a96b87d2c67164f608140aa299c11b37f31ea  gravuras.js
0a1960c34760cc9930d51a710bd18d4f997c2d4e  index.html
b729bec60f9f36c1f5e3ad0c1129c38f53d5e4c7  inside.css
deb3957dd7e2b16288d797d1f0137e597db01f07  inside.js
c54bb95846efa42848ba2ea70bb330a44c2ad0b6  intervalo.svg
76efa04ad093389b492c9a2bf38de5ba3bde6468  jackeline-desktop.webp
52a61396d06a852e6ce117af91cb3526135294b1  jackeline.html
f8d3713ff5186f24dcd3427ca98c50b986cdbdf8  jackeline.svg
f61507ff25b7d46ba5851c6e78e51f730c10fe41  maracuja.svg
f3f36e2cf4e28f320dd14ee12997bef895c074e4  marca.svg
1652a43598eb29938597cc98693d909e946fbe47  noite.css
044c09e96cf5f8e00aeb43db80dd19d3bfbf8997  noite.js
1ed7cc5b96485d394c616d0235b3cd86ad74175b  oficina-mesa.css
1a6add2a31365226451ea41c33e32480c2a88379  oficina-movimento.js
ad6bef80a943267b8b6279fcb76574d4d219f040  oficina-paladar.svg
ed6fa9da77b7458eabd934ef7f60ccc0da065091  oficina.css
156ac0508efe2685c2b45b85dfab55d3ba038016  oficina.html
c5cf35774dbc9814c7018094c22c117153654651  pratica.css
a60923e6639d8138191d48f1a19743a732bf7bd2  prisma-lab.js
c27fea871a5bb4e97dab549d03c8bc34e781e83f  prisma-laboratorio.html
10783210578bade1bb294923256cda87d3f5b767  prisma-motion.js
d52779a604f6ee3234f5ff3fd2bf8b3eb7791c18  prisma-scene.js
7efdbc3f41ad5add3d3af634867d622e2679f0e1  prisma.css
84b08233d0be793dc7add6d92ab2ece6a0075493  prisma.html
987dcda7eb2db8f261c0a1506d8df6a8b413a5d1  prisma.svg
220b2a33552e04580002c4c91da883bbdc45d576  servicos.html
8c7b5760973b632cdbecf904765884d5941d50b7  sobre.html
be59f1c951ae7e22462f522785c8fdef0a5383f8  style.css
b999083e2d9a3dc64efdd2e0ca01e8bde2207b31  tintas.css
dd16ef8a451b1a4d2476bbb2046e4b9bb7b30da4  torta-frutas.webp
db38e371a61bbd00e419df5776732264a6fa92b9  ui.js
aac11743f901781aba60f9cb5b0b7281b856682a  voo.svg
```
