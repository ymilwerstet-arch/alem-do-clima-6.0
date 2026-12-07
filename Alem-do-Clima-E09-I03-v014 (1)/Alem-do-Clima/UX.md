# UX — Arquitetura de navegação do Além do Clima

**Etapa:** 4 — UX e arquitetura de navegação  
**Estado:** arquitetura inicial aprovada pela equipe em 06/12/2026.  
**Programação:** não iniciada.

## 1. Princípio central

A pessoa deve encontrar o conteúdo sem precisar conhecer previamente a organização do site. As duas jornadas são claras e conectadas; orientações emergenciais e contatos oficiais não podem depender de questionários.

## 2. Navegação global aprovada

- Cabeçalho/menu principal fixo durante a rolagem.
- Acesso às jornadas **Aprenda** (Educacional) e **Saiba como agir** (Emergencial).
- Atalho emergencial destacado e acessível em todas as páginas.
- Navegação adaptada a telas pequenas, com acesso emergencial fácil de localizar.
- Área de fontes e referências acessível pela navegação.

## 3. Arquitetura de informação aprovada

### Página inicial
1. Cabeçalho: marca, navegação e acesso emergencial.
2. Apresentação principal: nome Além do Clima, propósito em linguagem breve e elemento visual de destaque.
3. Entrada para a jornada Educacional.
4. Entrada para a jornada Emergencial.
5. Área para explorar recursos: mapa, checklist, quiz e conteúdos em destaque.

### Jornada Educacional — Aprenda
- Entenda o ENOS e o El Niño.
- El Niño, La Niña e neutralidade.
- História e curiosidades.
- Impactos no Brasil.
- Mapa interativo regional.
- Situação atual e previsões oficiais datadas.
- Eventos extremos, saúde e instituições de monitoramento.

### Jornada Emergencial — Saiba como agir
- Central de orientações.
- Conteúdos organizados por tipo de evento.
- Recomendações antes, durante e depois, conforme orientação oficial aplicável.
- Checklist preventivo, acessível diretamente e sem persistência de respostas.
- Quiz educativo.
- Perguntas frequentes.
- Guia para download e consulta offline.
- Contatos e canais oficiais.

### Recursos transversais
- Fontes e referências.
- Guia offline.
- FAQ.
- Acesso emergencial persistente.

## 4. Fluxos principais aprovados

### Fluxo educativo
Página inicial → Aprenda → escolha de tema (fenômeno, história, impactos etc.) → mapa interativo ou conteúdo regional → seleção de região → impactos possíveis, cuidados preventivos, fontes e datas.

### Fluxo emergencial
Qualquer página → atalho emergencial ou página inicial → Saiba como agir → tipo de evento → orientações aplicáveis (antes/durante/depois) e canais oficiais.

### Fluxos complementares
O visitante pode abrir checklist, quiz, FAQ, guia offline ou contatos diretamente, sem precisar completar outro recurso. O checklist não é pré-requisito para ajuda.

## 5. Mapa regional — requisito de UX

O mapa deve responder visualmente a: **“O que pode acontecer na minha região?”** e **“Como posso me preparar?”**. A seleção de uma das cinco regiões apresenta, de forma concisa:
1. Possíveis impactos/situações que merecem atenção.
2. Cuidados preventivos relacionados.
3. Fontes oficiais e datas.

A interface deve oferecer alternativa em lista/botões, funcionar por teclado e toque e dar atenção especial a Santa Catarina. O mapa é educativo: não é previsão local garantida, mapa de perigo individual nem serviço de alerta em tempo real. O conteúdo regional será validado editorialmente antes da publicação.

## 6. Regras de interação e acessibilidade

- Menu fixo no topo durante a rolagem; no celular, adaptar a apresentação sem ocultar o acesso emergencial.
- Não depender exclusivamente de hover, cor, animação ou mapa gráfico.
- Todos os destinos e controles devem ter rótulos claros, foco visível e operação por teclado quando aplicável.
- Garantir alternativa textual/listada para o mapa.
- Evitar exigir questionários para chegar a orientações urgentes.
- Manter textos concisos e escaneáveis, com hierarquia e recursos visuais coerentes.
- Não usar animação como único meio de transmitir informação.

## 7. Decisões ainda não tomadas

Esta arquitetura não define ainda o desenho final de cada tela, microcopy, estados de erro/vazio/carregamento, comportamento detalhado de todos os componentes nem protótipos de alta fidelidade. Esses pontos serão trabalhados na Etapa 5. A arquitetura poderá ser refinada com protótipos, sem contrariar as decisões aprovadas.
