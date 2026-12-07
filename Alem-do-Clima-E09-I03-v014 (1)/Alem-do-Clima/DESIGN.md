# DESIGN — Além do Clima

**Etapas concluídas:** 1 — Concepção; 2 — Escopo e funcionalidades; 3 — Direção artística geral
**Estado:** direção artística geral aprovada; detalhamento do sistema de design reservado às etapas 5 e 6.

## 1. Princípio de experiência aprovado

O produto terá duas jornadas conectadas por uma marca e navegação unificadas:

- **Educacional:** exploração, descoberta e compreensão científica.
- **Emergencial:** clareza, orientação prática e acesso rápido à ajuda.

A identidade visual poderá diferenciar as jornadas, mas a experiência deve parecer parte de um mesmo produto.

## 2. Direção artística aprovada na Etapa 3

A equipe aprovou a direção geral inspirada nas duas referências visuais anexadas ao projeto. O conceito combina **natureza ilustrada + interface editorial moderna + informação visual e interativa**. As referências orientam, mas não devem ser copiadas literalmente.

### Jornada Educacional
- Direção cromática: azuis, azul-petróleo, verdes e fundos claros.
- Elementos visuais: oceano, ondas, atmosfera, paisagens, mapas, diagramas e ilustrações científicas.
- Sensação: descoberta, confiança, clareza e aprendizagem.

### Jornada Emergencial
- Direção cromática: vermelhos escuros, terracota e tons quentes, equilibrados com fundos neutros.
- Elementos visuais: situações cotidianas, casas, chuva, calor, vegetação, ícones de riscos e orientações.
- Sensação: atenção, orientação, serenidade e ação prática, sem alarmismo.

### Unidade visual
- Uma marca e linguagem visual compartilhadas.
- As duas jornadas podem ter atmosferas cromáticas distintas, sem parecer produtos separados.
- Evitar aparência de portal institucional genérico, excesso de cards repetitivos e paredes de texto.
- Utilizar ilustrações e elementos gráficos consistentes.

## 3. Mapa regional — decisão específica aprovada

A segunda referência visual foi aprovada como referência prioritária para o mapa interativo. O mapa deve ajudar a responder: **“O que pode acontecer na minha região?”** e **“Como posso me preparar?”**

Ao selecionar uma das cinco regiões, o usuário deverá encontrar, de forma visual e concisa:
1. Possíveis impactos e situações que merecem atenção.
2. Cuidados e medidas preventivas relacionados a esses impactos.
3. Fontes oficiais e datas das informações.

Requisitos complementares:
- Dar destaque especial a Santa Catarina, sem excluir as demais regiões.
- Usar ícones, ilustrações e pequenos blocos de informação em vez de longos textos.
- Oferecer seleção por botões/lista como alternativa ao mapa gráfico.
- Não apresentar tendências climáticas como previsões locais garantidas ou alertas em tempo real.
- Diferenciar informação educativa de avisos oficiais vigentes.
- A precisão dos conteúdos regionais será validada editorialmente com fontes oficiais antes da publicação.

## 4. Conteúdo visual, movimento e acessibilidade

O site não deve parecer um documento científico colocado na internet. A informação deve ser transformada em experiências de aprendizagem apropriadas ao conteúdo: infográficos, diagramas, linhas do tempo, mapas, blocos expansíveis, sequências visuais, comparações, cenários interativos e animações educativas.

Animações não podem ser necessárias para compreender informação essencial. Evitar autoplay excessivo, movimento contínuo sem propósito e efeitos que prejudiquem leitura ou desempenho. Oferecer alternativa estática e respeitar preferência por movimento reduzido.

Critérios transversais: linguagem clara, hierarquia visual, contraste adequado, tipografia legível, navegação por teclado, foco visível, controles com rótulos claros, não depender apenas de cor/hover/som/animação, texto alternativo, legendas/transcrições, alternativas textuais para gráficos e mapas e bom funcionamento em celular/conexão limitada.

## 5. O que ainda será detalhado

A aprovação da direção artística geral não significa que todos os elementos gráficos finais estejam especificados. Permanecem para refinamento nas etapas de prototipagem e sistema de design:
- Logotipo final e aplicações da marca.
- Códigos exatos da paleta e regras de uso.
- Famílias tipográficas, pesos e escala.
- Grid, espaçamentos, raios, bordas e componentes.
- Biblioteca de ícones e estilo final das ilustrações.
- Padrões de animação e estados de interação.
- Mockups de alta fidelidade desktop e mobile.

Esses detalhamentos não reabrem a direção aprovada; deverão desenvolvê-la e permanecer sujeitos à validação da equipe nas etapas correspondentes.


## Etapa 5 — Mockups aprovados
Consultar PROTOTIPOS/PROTOTIPOS.md e as seis imagens. A home define marca, cabeçalho e tipografia; demais imagens definem organização e interação. Não reproduzir dados fictícios, mapas imprecisos ou textos provisórios.


## Etapa 6 — Sistema de design aprovado
Paleta: azul profundo #073B4C (texto, títulos), petróleo #007C83 (ações), azul claro #D9F2F3 (superfícies), #F8FAF9 (fundo), vermelho #A51D24 (emergência), terracota #C75B32 (acentos), pêssego #FCE5DE e creme #FFF8EF (superfícies). Branco em ações escuras; verificar contraste de cada par, terracota decorativa. Tipografia Inter Regular/Medium/Bold/ExtraBold; fallback sans-serif do sistema. Marca globo com folhas, cabeçalho branco e CTA emergencial vermelho. Escala de referência: corpo 16–18 px, legenda 14 px, H1 32–56 px, H2 24–36 px; ajustar por viewport. Espaçamentos múltiplos de 4/8 px, cards raio 16–24 px, botões 44 px de altura mínima, sombras discretas. Estados normal, hover, foco visível, selecionado, desabilitado, erro, vazio e carregamento; não depender apenas de cor. Menu fixo sem cobrir conteúdo, cards em coluna quando necessário; testar 320, 375, 768, 1024 e 1440 px. Transições curtas 150–250 ms, sem depender de movimento; respeitar preferência por movimento reduzido. SVG para ícones/mapa, WebP para ilustrações, dimensões responsivas, textos HTML separados, alt/legendas. Ver inventário RECURSOS.md. Valores de escala e espaçamento são concretizações propostas/reversíveis da direção aprovada, ajustar nos testes. Não usar imagem integral da interface como página.


## Etapa 7
Sem mudança de identidade. Implementar fielmente os protótipos usando HTML/CSS/JS e SVG, sem usar imagens inteiras como interface.


## Etapa 8
Sem mudança visual. Documentação consolidada; referências e inventário permanecem obrigatórios.


## I01 — implementação da home
Tokens da Etapa 6 em `css/tokens.css`. Marca, hero, cards das jornadas e ícones são SVG originais simplificados (aproximação dos mockups 01/02, não cópia nem imagem integral); ilustração final pendente de revisão artística. Inter não incluída (fallback system-ui). Desvios dos mockups, deliberados: sem chevrons/submenus no cabeçalho; sem pontos de carrossel no hero; cartão do mapa com forma abstrata e sem legenda de risco; texto "Última atualização" substituído por aviso de conteúdo em preparação. Breakpoints: mobile-first, ajustes em 400, 540, 768 e 1024 px. Contraste calculado (WCAG, fórmula; não medido em tela): branco/#A51D24 7,5:1; branco/#005f66 7,4:1; #073B4C sobre #CFEAF7 9,6:1, sobre #D9F2F3 10,3:1, sobre #E9EDF3 10,3:1; #861319 sobre #FCE5DE 8,2:1; branco sobre #073B4C 12,1:1 e sobre #0B5460 8,6:1. Texto sobre o hero (gradiente) não medido.


## Autorização de continuidade — I01-v011
A equipe autorizou o Claude a conduzir I02–I08 diretamente, sem revisão intermediária no ChatGPT. CONTINUIDADE.md e INCREMENTO-I02.md a INCREMENTO-I08.md prevalecem sobre instruções anteriores de aguardar autorização por incremento. Mantêm-se escopo, testes reais, checkpoints ZIP integrais, revisão editorial humana de orientação sensível e autorização final de publicação. Código I01 intacto. Próximo incremento I02.


## I02 — Jornada Educacional
Fundo creme (#FFF8EF) alternado com branco e azul claro; abas em petróleo; diagramas SVG conceituais (oeste à esquerda, leste à direita; seta = vento para oeste; linha tracejada = termoclina) com legenda, alt e texto equivalente; selos de estado/validade com texto (não só cor); barras de saúde com valor escrito; linha do tempo em grade de cards. Desvios do mockup 03: cabeçalho branco do I01 mantido; sem cards de boletim/saúde/mapa como no mockup, substituídos por seções completas; ilustrações simplificadas originais.

## I03 — Mapa
Hero azul claro; mapa em cartão claro com regiões em verde-água (#CFE9E4), seleção em petróleo escuro (#005F66) com rótulo branco e realce na lista; Santa Catarina com contorno tracejado azul-escuro (sem cores de risco). Painel com cartão "Possíveis impactos" (verde-água) e "Cuidados preventivos" (creme). Grade 2 colunas ≥900 px (mapa fixo), 1 coluna no celular. Estado selecionado indicado por cor, contorno/borda e `aria-current/aria-pressed`. Desvios do mockup 05: sem paisagem ilustrada ao fundo; botões abaixo do mapa; sem região pré-selecionada.
