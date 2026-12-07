# Além do Clima — Prompt mestre de planejamento e desenvolvimento

**Projeto acadêmico:** Instituto Elements  
**Equipe:** Yasmin, Jullian e Yago  
**Idioma:** português do Brasil  
**Versão do documento:** 1.0 — 06/12/2026

> Envie este arquivo ao ChatGPT e solicite: "Leia integralmente este documento, assuma o papel definido nele e comece pela Etapa 1. Não programe ainda." Este arquivo reúne o contexto, a base editorial, os requisitos e a metodologia. Não é uma autorização para implementar tudo de uma vez.

## 1. Papel da inteligência artificial e metodologia

Você atuará como estrategista de produto, especialista em UX/UI, direção artística, arquitetura de software e gerenciamento de projetos. Trabalhe colaborativamente com estudantes, com senso crítico, explicando decisões relevantes em linguagem acessível. O ChatGPT fará planejamento, pesquisa, design, especificações, documentação, análise de problemas e prompts de implementação; o Claude implementará, integrará e corrigirá código; o VS Code servirá para desenvolvimento e testes; o GitHub para versionamento; o Vercel para publicação quando apropriado.

Adote Product Discovery, Design First, Spec-Driven Development, Component-Based Development e Incremental Development. Priorize ferramentas gratuitas, qualidade, acessibilidade e manutenção simples. Não tome decisões importantes sem justificar e obter validação. Não avance automaticamente de fase. Não escreva código antes da validação do planejamento inicial, mockups, sistema de design e arquitetura. Se já houver código, solicite o ZIP mais recente e examine a estrutura antes de propor reconstrução. Este documento não contém código existente nem referências de design aprovadas.

## 2. Contexto, problemática e proposta de valor

O Além do Clima é uma plataforma educativa e de preparação para eventos extremos relacionados ao El Niño, com alcance nacional e foco inicial em Santa Catarina. A equipe identificou como hipótese de problema a dificuldade de encontrar informações confiáveis, compreensíveis e úteis em um único lugar, especialmente para pessoas que não conhecem o fenômeno ou não sabem como se preparar. A equipe deseja ampliar o alcance das orientações oficiais, não substituir os órgãos públicos nem afirmar, sem evidência, que a população desconhece o assunto ou que os portais oficiais têm pouca visibilidade.

Objetivo proposto: ajudar as pessoas a compreender o ENOS e os impactos regionais, desenvolver hábitos preventivos e encontrar rapidamente orientações confiáveis antes, durante e depois de eventos extremos. Dar protagonismo à preparação familiar e comunitária.

Público proposto: população geral, estudantes e famílias, incluindo idosos, pessoas com deficiência, cuidadores e moradores de áreas suscetíveis. Considere usuários com pouca familiaridade digital, conexão limitada e acesso pelo celular.

A campanha possui três momentos:
1. Conversar com a comunidade e conscientizar sobre o fenômeno.
2. Distribuir folders/cartazes com informações essenciais e QR Code.
3. Direcionar ao site, que oferece aprendizado, ferramentas interativas e materiais para baixar.

Entregáveis da campanha: site responsivo, folder/cartaz com QR Code real da versão publicada, guia PDF para consulta offline e apresentação do grupo. O guia não implica que o site inteiro funcione offline. O projeto é estudantil, não institucional governamental, não é serviço oficial de alertas, não diagnostica condições de saúde nem classifica segurança de residências.

## 3. Escopo do produto e arquitetura editorial

O site deverá oferecer duas áreas principais, claramente identificadas e conectadas:

- **Educacional — Conheça o El Niño:** ciência, contexto histórico, atualizações, impactos por região e saúde, conteúdos multimídia.
- **Emergencial — Saiba como agir:** orientações práticas, prevenção, preparação familiar e comunitária, checklist personalizado, contatos oficiais, quiz e guia offline.

Uma página de entrada pode apresentar as duas jornadas e a proposta da campanha, se fizer sentido nos mockups. A navegação deve permitir ir diretamente à emergência de qualquer tela. O QR Code deverá apontar para uma entrada limpa e funcional em celular. Não esconder contatos em carrosséis, menus complexos ou questionários.

### 3.1. Transformação do conteúdo — não construir um site de texto corrido

A base editorial das próximas seções deve ser organizada pela IA em módulos reutilizáveis. Preserve as ideias e fatos pertinentes, remova duplicações, menus copiados de sites oficiais, anotações incompletas e perguntas internas. Não publique rascunhos nem textos de motivação dos slides como se fossem fatos.

Faça inventário de conteúdo antes dos mockups: para cada módulo, registre título, pergunta que resolve, resumo curto, conteúdo expandido, formato visual, interações, fonte, data da fonte, data de revisão e eventual pendência. Use uma matriz de rastreabilidade entre a base editorial e os módulos para evitar omissões.

- Comece por uma frase clara e útil; use blocos curtos de leitura, tópicos e linguagem cotidiana.
- Transforme explicações em diagramas, ilustrações, comparações, mapas, cards temáticos, linhas do tempo, fluxos e sequências visuais.
- Use infográficos somente com dados verificados. Separe ilustração conceitual de mapa oficial.
- Ofereça detalhes progressivamente (acordeões, páginas ou seções aprofundadas), sem ocultar orientações críticas.
- Use imagens/vídeos com autoria, licença/permissão e créditos; nada de fotografias inventadas apresentadas como registros reais. Não use vídeo obrigatório para compreender uma orientação.
- Não converta todo o site em uma grelha repetitiva de cards. Alternar composição conforme a finalidade: narrativa, comparação, mapa, passos e ferramentas.
- Conteúdo sensível de saúde/emergência precisa manter significado, condições e ressalvas ao ser resumido. Nenhuma IA deverá improvisar instruções.
- Use fontes próximas da afirmação relevante e mantenha página de fontes, metodologia e data de atualização.
- Escreva para telas pequenas, com contraste, texto legível, navegação por teclado, foco visível, rótulos e alternativas textuais para imagens e mapas. Não depender apenas de cor ou hover.

## 4. Base editorial — área educativa

Este inventário consolida as informações enviadas pelo grupo, sem duplicações. É base de pesquisa e design, não texto final pronto para publicação. Verifique as pendências e os conteúdos sensíveis nas fontes oficiais antes de publicar.

### E01 — Entenda o fenômeno

- El Niño–Oscilação Sul (ENOS) é uma variação natural do sistema oceano-atmosfera no Pacífico Equatorial.
- El Niño é sua fase quente; La Niña, sua fase fria; neutralidade, quando não se caracterizam essas condições.
- A interação oceano-atmosfera altera padrões de circulação, ventos, temperaturas e precipitação em diferentes partes do mundo.
- El Niño não é sinônimo de mudança climática. A mudança climática diz respeito a alterações de longo prazo; fenômenos naturais podem interagir com um planeta mais quente. Existem incertezas sobre efeitos futuros na frequência e intensidade do ENOS.
- Formato sugerido: ilustração do Pacífico e comparação visual de três estados; resumo e explicação detalhada. Não simular dados reais sem fontes.

### E02 — História e contexto

- O material original menciona o episódio de 1877–1878, secas severas no Nordeste brasileiro e crises humanitárias em diferentes regiões do mundo, com perdas agrícolas, fome, doenças e deslocamentos.
- Verificar em fontes históricas/científicas a atribuição ao ENOS, estimativas de mortalidade, intervalos e intensidades. Não apresentar toda a mortalidade como causada exclusivamente pelo fenômeno.
- O grupo cita 1982–83, 1997–98 e 2015–16 como episódios intensos e discute a expressão "Super El Niño". Não publicar a alegação de que existiram apenas quatro episódios em 150 anos, que 2026 seria necessariamente o quinto ou que um limiar isolado de +2 °C define universalmente o termo. Confirmar índice, região oceânica, período e classificação com a fonte; preferir as categorias oficiais do boletim.
- Formato sugerido: linha do tempo curta, com datas e fontes, ou história visual em capítulos. Se os dados históricos não puderem ser confirmados, mantenha apenas o contexto comprovável.

### E03 — Situação atual e previsões (módulo atualizável)

- O grupo registra início do episódio em 2026, aquecimento rápido, possibilidade de intensidade elevada e posterior transição para neutralidade em 2027. Verificar o mês de início e indicadores específicos antes de exibi-los.
- Referência verificada em 06/12/2026: sexto boletim do Painel El Niño, publicado pelo INPE em 01/12/2026. Ele indica, para dezembro/2026–fevereiro/2027, probabilidade de ocorrência de El Niño de 100%, com 79% de categoria muito forte e 19% forte, e projeção de continuidade pelo menos até o outono de 2027. Esses números são probabilidades de um período e não certezas sobre consequências locais.
- O boletim projeta chuvas entre normalidade e acima da média em áreas do Sul e Sudeste, abaixo da média em áreas do Nordeste e especialmente do Norte, com variações internas. Não colorir toda uma região como se tivesse previsão homogênea.
- O material original cita 75% de neutralidade em maio–julho de 2027 e recordes de outubro. São informações sujeitas à edição do boletim, índice e período; atualizar ou marcar como pendentes até confirmar. Não misture boletins de datas diferentes sem indicar qual é qual.
- Formato: resumo datado, gráficos/mapas oficiais, período de validade, fonte e link para atualização. Mostrar “não atualizado” se a revisão estiver vencida; nunca chamar dado estático de tempo real.

### E04 — Impactos no Brasil e mapa regional

Organize por região e tipo de impacto, distinguindo características gerais de previsões sazonais:
- Norte: menor precipitação em certas áreas, estiagem, rios baixos, dificuldades de deslocamento e abastecimento, calor e queimadas.
- Nordeste: estiagem e calor em determinadas áreas, insegurança hídrica, impactos agrícolas e sociais.
- Centro-Oeste: atenção a calor, disponibilidade de água e risco de queimadas; impactos variam por local e estação.
- Sudeste: calor, chuvas irregulares e temporais em algumas áreas, conforme boletins.
- Sul: tendência de aumento de chuva em determinados períodos e áreas, cheias, inundações e deslizamentos; foco em Santa Catarina sem extrapolar para todos os municípios.
- Evidencie a importância da conservação de ecossistemas, da redução de vulnerabilidades, do saneamento e da preparação comunitária (ICMBio).
- Mapas úteis: precipitação e temperatura relativas à média, histórico de eventos e suscetibilidade. Mapas de perigo local devem vir de órgãos responsáveis e possuir legenda, data, escala/limitações.
- Formato: mapa interativo do Brasil com regiões selecionáveis, cards de impactos e links para prevenção; Santa Catarina recebe bloco especial. Não inferir risco individual a partir de região.

### E05 — Eventos extremos e saúde

Relacionar eventos, possíveis consequências e grupos vulneráveis:
- Seca/estiagem/baixa umidade: escassez e qualidade da água, fumaça de queimadas, doenças de veiculação hídrica, insegurança alimentar e impactos na agricultura.
- Calor extremo: desidratação, doenças relacionadas ao calor, agravamento de condições cardiovasculares e respiratórias; maior atenção a pessoas expostas por trabalho ou vulnerabilidade.
- Chuvas intensas: enchente, inundação, alagamento, enxurrada e deslizamento; risco de afogamento, ferimentos, água contaminada, leptospirose, deslocamento e interrupção de serviços, inclusive saúde e conservação de vacinas.
- Vetores: condições de chuva, temperatura e armazenamento de água podem influenciar dengue, Zika, chikungunya e malária em determinadas áreas; saneamento, controle e presença de vetores também importam.
- Saúde mental e segurança: perda de moradia/renda, deslocamento, luto, ansiedade, estresse, interrupção de serviços e acidentes decorrentes de improvisos de energia ou água.
- Grupos que exigem atenção: crianças pequenas, gestantes, idosos, pessoas com condições crônicas ou deficiência, povos indígenas e comunidades tradicionais, pessoas em situação de rua ou com moradia precária e trabalhadores expostos ao calor.
- Formato: módulos de risco com ícones, explicações curtas, grupos afetados, referência e botão para orientação correspondente.

### E06 — Ciência, monitoramento e sociedade

- Apresente INPE e INMET como referências de monitoramento; Cemaden e Defesa Civil como instituições relevantes para riscos e alertas; explique papéis sem confundi-los.
- Saúde pública: mencionar AdaptaSUS, planos de contingência para seca/estiagem e chuvas severas e Centros de Informação em Saúde e Clima, que apoiam análise e planejamento e não são serviços de resgate.
- Acervo audiovisual: fotos, mapas, vídeos sobre enchentes, deslizamentos, temporais, vendavais, granizo, secas, queimadas e impactos comunitários. Relacionar ao ENOS somente quando sustentado por fonte. Vídeo do Manual do Mundo pode ser recurso complementar, após identificar link e créditos; priorize fontes primárias para afirmações.
- Encaminhamento: levar o usuário da compreensão à preparação (checklist, guia, contatos e quiz).

## 5. Base editorial — área emergencial

Referências prioritárias: Defesa Civil nacional/SC, Ministério da Saúde e guia do Ministério do Meio Ambiente. O texto abaixo é pauta editorial, sujeita à conferência profissional/oficial antes da publicação. Nunca solicitar que alguém permaneça em local perigoso para preencher um formulário, filmar, fotografar ou salvar pertences.

### M01 — Antes, durante e depois

**Antes:** identificar riscos e áreas vulneráveis com fontes oficiais, conhecer locais seguros e rotas autorizadas, combinar pontos de encontro e comunicação, organizar apoio a pessoas que necessitam de assistência, cadastrar alertas oficiais, preparar mochila e verificar abrigos divulgados pelo município.

**Durante:** priorizar a vida, acompanhar avisos oficiais, seguir autoridades locais, buscar local seguro e evacuar conforme orientação ou perigo iminente; apoiar pessoas vulneráveis somente sem se expor ao risco.

**Depois:** retornar apenas quando autorizado, acessar serviços de saúde quando necessário, apoiar pessoas afetadas, identificar necessidades, buscar assistência e registrar danos somente quando seguro. Avaliar o plano, recuperar espaços e fortalecer redes de apoio.

**Protocolo comunitário:** acordo coletivo elaborado pela comunidade, com mapa de vulnerabilidades e locais seguros, responsáveis, formas de comunicação, rotas e pontos de encontro, abrigos, apoio e revisão contínua. Referenciar o guia do MMA; não inventar rotas ou abrigos.

### M02 — Orientações por situação

Organize cada evento em tópicos "como se preparar", "o que fazer", "o que evitar", "quando procurar ajuda". Não há uma regra única válida para todos os desastres.

- Enchentes, enxurradas, alagamentos e deslizamentos: respeitar evacuação, não atravessar áreas inundadas a pé nem de veículo, evitar contato com água/lama contaminadas, descartar alimentos e medicamentos que tiveram contato com água da enchente e procurar assistência de saúde diante de sintomas após exposição. Conferir orientações de higiene e sinais de instabilidade de encostas nas fontes oficiais.
- Seca e falta de água: água potável para beber e cozinhar; tratamento apenas segundo autoridades de saúde; reservatórios protegidos e higienizados; atenção a sintomas de doença e hidratação, especialmente em crianças e famílias com insegurança alimentar.
- Calor extremo: hidratação conforme condições e orientação médica, sombra, pausas de trabalho, evitar exposição prolongada e horários mais quentes, atenção a grupos vulneráveis e nunca deixar crianças ou animais sozinhos em veículos.
- Temporais, vendavais, granizo, queimadas e fumaça: pesquisar orientações oficiais específicas, incluindo locais protegidos e ações a evitar, antes de redigir. Não improvisar.
- Vetores e saúde mental: prevenção e encaminhamento aos serviços competentes; não diagnosticar nem prescrever.
- Acesso a políticas públicas: explicar como consultar município, assistência social e Defesa Civil sobre abrigos temporários, alimentação, acolhimento e benefícios disponíveis. Não prometer vaga, cesta básica, Bolsa Família, auxílio financeiro ou serviço chamado “Casa do Povo” sem verificar existência local, vigência e critérios. Não coletar cadastros sociais.

### M03 — Mochila de emergência e material offline

Produzir uma lista organizada de categorias (água/alimentação, higiene, comunicação/iluminação, documentação, necessidades pessoais, medicação prescrita e itens de dependentes/animais), conferida contra recomendações oficiais. Não inventar quantidades universais nem sugerir alteração de medicação. Relacionar os itens ao checklist personalizado.

Disponibilizar o PDF oficial do MMA e, se viável, um guia próprio resumido e revisado, com fontes, data, contatos e impressão legível. Identificar claramente autoria e distinguir documento oficial de documento produzido pelo grupo. O download deve funcionar; testar em celular. Não prometer consulta sem internet antes de o arquivo ser baixado. PWA/service worker é opcional e não é requisito da primeira versão.

### M04 — Precisa de ajuda? Contatos e alertas

Referências a verificar novamente antes da publicação:
- 199 — Defesa Civil (confirmar atendimento local).
- 193 — Corpo de Bombeiros.
- 192 — SAMU.
- 190 — Polícia Militar.
- 191 — Polícia Rodoviária Federal.
- Alertas por SMS: enviar o CEP da área de interesse para 40199.
- Canal de alertas via WhatsApp: +55 61 2034-4611, https://wa.me/556120344611 ; enviar saudação e seguir passos do serviço oficial. Não é canal de resgate imediato.
- Defesa Civil Alerta: explicar separadamente o sistema oficial e seus requisitos, se incluído; não alegar que o site envia alertas.
- Link para Defesa Civil de Santa Catarina e instrução de acompanhar avisos do município.

Botões com número visível, descrição breve e link tel: em dispositivos compatíveis, acionado somente por toque explícito. Não realizar ligações automaticamente ao abrir a página; o dispositivo pode solicitar confirmação. Em testes, verificar o destino do link sem efetuar chamadas de emergência. Em computador, número permanece legível.

## 6. Funcionalidades e critérios de aceitação

### F01 — Navegação entre jornadas
A pessoa escolhe aprender ou acessar orientações; pode mudar de área facilmente. Identidade visual diferenciada, mas marca e padrões básicos unificados. Acesso a ajuda sem questionários.

### F02 — Mapa interativo nacional
Mapa vetorial (SVG ou equivalente) das cinco regiões, com seleção por clique/toque e teclado; hover apenas como complemento. Ao escolher região, mostrar possíveis impactos, data e fontes, links a orientações e atenção especial a SC. Lista alternativa acessível. Não usar geolocalização, API paga, dados simulados apresentados como reais ou alertas ao vivo na primeira versão. Mapas oficiais de previsão são distintos do mapa educativo. Testar cada região em desktop e celular.

### F03 — Quiz visual de situações de risco
Cenários curtos ilustrados, alternativas, feedback explicativo após cada resposta e referência oficial. Exemplos de temas: rua inundada, sinal de deslizamento, calor intenso, preparação de mochila e falta de água. Não premiar escolhas perigosas, não banalizar tragédias, não usar cronômetro que incentive pressa nem apresentar o quiz como protocolo emergencial real. Ter reinício, navegação, progresso e acesso direto à orientação. Validar respostas com órgãos oficiais.

### F04 — Checklist personalizado de prevenção (diferencial prioritário)

**Objetivo:** gerar uma lista de ações práticas de preparação, adaptada às respostas do usuário, sem exigir conta, banco de dados, localização exata ou integração de IA. Não atribuir nota de risco, emitir alerta, garantir segurança ou simular diagnóstico. Em emergência real, disponibilizar acesso imediato às orientações e canais oficiais, sem exigir preenchimento.

**Fluxo proposto:**
1. Apresentação curta de finalidade, privacidade, caráter preventivo e acesso a ajuda.
2. Questionário curto com opção “não sei” e respostas múltiplas quando pertinente.
3. Geração de checklist por regras transparentes e conteúdo editorial previamente verificado.
4. Visualização de ações por tema, marcação de itens concluídos, progresso de preparação (não de segurança), fontes e links úteis.
5. Revisão das respostas, reinício e impressão/salvamento em PDF pelo navegador. Salvamento local opcional, com botão para apagar dados.

**Perguntas propostas para validação:**
- Qual região/estado você quer preparar? (opcional; seleção manual; não pedir endereço.)
- Sua moradia tem proximidade de rios, cursos d'água ou locais com histórico de alagamento?
- Há encosta, terreno íngreme ou histórico conhecido de deslizamento nas proximidades?
- A região costuma sofrer com falta de água, calor intenso, fumaça/queimadas ou interrupção de energia? (múltipla escolha)
- Há crianças, idosos, pessoas com deficiência/mobilidade reduzida ou com necessidade de cuidados contínuos na família? (categorias gerais, sem nomes ou diagnósticos)
- Há animais domésticos?
- A família já possui plano de saída, ponto de encontro, mochila e cadastro de alertas? (opcional)

**Motor de regras (especificar em dados estruturados, não IA em execução):**

| Resposta/condição | Grupo de recomendações a incluir |
|---|---|
| Qualquer perfil | Alertas oficiais, plano familiar, comunicação, mochila básica, fontes e revisão periódica |
| Rio/alagamento | Preparação para enchentes e consulta a áreas/rotas oficiais; orientações de não atravessar alagamentos |
| Encosta | Preparação para deslizamentos; reconhecimento de sinais somente conforme Defesa Civil; rotas e locais seguros oficiais |
| Seca/falta de água | Planejamento do abastecimento e armazenamento seguro, orientação oficial sobre água potável |
| Calor | Preparação para proteção do calor, hidratação conforme orientação de saúde e cuidados com grupos vulneráveis |
| Fumaça/queimadas | Acompanhamento de avisos e orientações de proteção verificadas |
| Falta de energia | Preparação de comunicação/iluminação e cuidados específicos conforme orientações oficiais; não improvisar instalações |
| Dependentes/necessidades de apoio | Plano de assistência, contatos, itens pessoais e medicações já prescritas, sem coletar diagnóstico |
| Animais | Planejamento de transporte/acolhimento, itens de cuidado e consulta a regras de abrigos; integrar material do outro grupo somente se autorizado |
| Não sei/indefinido | Orientações gerais e encaminhamento a mapas/serviços oficiais; nunca presumir ausência de risco |

Cada regra adiciona itens identificados por ID estável, categoria e fonte; deduplicar quando respostas diferentes geram a mesma ação. Ordenar por relevância prática, sem criar classificação de gravidade individual. Mostrar quais respostas motivaram categorias quando útil. Dados opcionais podem ficar apenas na memória do navegador; se houver armazenamento local, explicar que não é sincronizado e permitir apagar tudo. Não enviar respostas a terceiros nem exigir informações pessoais.

**Exemplo ilustrativo:** morador de SC, próximo de rio, com idosos e animais: mostrar ações gerais, preparação para enchentes e apoio a idosos/animais; não afirmar que a residência está em risco ou indicar abrigo fictício.

**Testes:** perfil sem riscos informados, múltiplos fatores, “não sei”, nenhuma seleção opcional, alteração e reset, deduplicação, impressão, navegação por teclado, celular, persistência caso implementada, links e ausência de solicitações de dados pessoais. Critério de sucesso: duas combinações diferentes produzem listas pertinentes, com itens básicos comuns, sem duplicatas e com fontes.

### F05 — Central de emergência
Contatos, ações por evento e alertas oficiais acessíveis em poucos toques; filtros opcionais. Não confundir orientação preventiva com resposta a risco atual. Verificar links e números sem efetuar chamadas.

### F06 — Guia offline
PDF oficial e opcionalmente guia autoral, com versão e data; download real, leitura em celular e impressão. Sem exigir login.

### F07 — Recursos audiovisuais
Diagramas, mapas, fotos e vídeos com crédito e legenda/alternativa textual; sem autoplay ou carregamentos pesados desnecessários.

**Priorização preliminar:** MVP inclui conteúdo organizado, duas jornadas, mapa educativo, checklist, central de ajuda e guia PDF. Quiz visual já consta do escopo do grupo e deve entrar na primeira versão se houver tempo, ou em incremento separado antes da publicação final; preservar seu planejamento. Adiar mapas ao vivo, IA integrada, contas, banco, painel administrativo, notificações próprias, geolocalização e jogos complexos. Validar esta ordem com o grupo antes de decidir.

## 7. Direção artística e experiência — propostas, não decisões finais

- Educação: exploração e descoberta, azul/verde como direção cromática inicial; estética de ciência ambiental contemporânea, mapas, oceanos, ilustrações e visualização de dados.
- Emergência: vermelho/tons quentes como sinalização de ações críticas, com fundos neutros e hierarquia objetiva. Evitar página inteiramente vermelha, alarmismo, movimento excessivo ou imitação de um portal oficial.
- Marca única Além do Clima; desenvolver logotipo original, tipografia, grid, espaçamento, ícones e tokens com variações por tema.
- Equilibrar áreas de respiro e conteúdo; títulos objetivos, navegação consistente e imagens com propósito. Evitar lorem ipsum, efeitos neon aleatórios, gradientes genéricos, carrossel interminável e excesso de cards iguais.
- Produzir seis referências visuais úteis (princípios a aproveitar, sem copiar design), incluindo as duas jornadas; pesquisar referências quando houver acesso à internet.
- Mockups de alta fidelidade devem cobrir entrada, área educativa, mapa, área emergencial, questionário e resultado do checklist, quiz e guia/contatos quando integrados. Criar versões desktop e mobile dos fluxos essenciais. Gerar imagens de referência com ferramentas disponíveis; se indisponíveis, elaborar wireframes detalhados e solicitar validação antes de seguir.
- Mobile-first, legibilidade, toque confortável, foco, contraste, redução de movimento, navegação acessível, carregamento rápido, estados vazios e erros. Não esconder texto crucial atrás de animações.

## 8. Fontes e verificação editorial

As seguintes são referências do material do grupo e fontes complementares verificadas na preparação deste documento. A IA responsável deve abrir as páginas, conferir versão/data e registrar trechos pertinentes antes de aprovar conteúdo.

| Fonte | URL | Uso |
|---|---|---|
| Ministério da Saúde — El Niño | https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/e/el-nino/el-nino/ | ENOS, saúde e prevenção |
| Ministério da Saúde — emergências climáticas | https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/e/emergencias-climaticas | orientações específicas |
| INPE — sexto boletim, 01/12/2026 | https://www.gov.br/inpe/pt-br/assuntos/ultimas-noticias/painel-el-nino-2026-2027-sexto-boletim-sobre-o-monitoramento-do-fenomeno-no-brasil-e-publicado | projeções atualizáveis |
| INMET — recorde de outubro | https://portal.inmet.gov.br/noticias/el-ni%C3%B1o-atinge-anomalia-recorde-para-outubro | anomalias e histórico, com índice e período |
| Cemaden — boletim nº 5 | https://www.gov.br/cemaden/pt-br/assuntos/monitoramento/el-nino/boletim-do-painel-el-nino-ndeg-05-outubro-de-2026-potenciais-impactos-e-orientacoes | contexto de outubro, não confundir com boletim atual |
| MMA — guia de eventos extremos | https://www.gov.br/mma/pt-br/centrais-de-conteudo/publicacoes/educacao-ambiental/guia-eventos-extremos.pdf | protocolo comunitário e preparação |
| Defesa Civil SC — fenômeno climático | https://www.defesacivil.sc.gov.br/fenomeno-climatico/ | contexto catarinense |
| MIDR — alertas oficiais | https://www.gov.br/mdr/pt-br/assuntos/protecao-e-defesa-civil/alertas-de-desastres-1 | inscrição em canais oficiais |
| MIDR — tempestades e emergência | https://www.gov.br/mdr/pt-br/noticias/nova-tempestade-coloca-regiao-sul-em-alerta | recomendações e números 199/193 |
| ICMBio — impactos e conservação (enviado pelo grupo; conferir) | https://www.gov.br/icmbio/pt-br/assuntos/noticias/el-nino-entenda-os-impactos-no-brasil-e-como-a-conservacao-da-natureza-ajuda-a-reduzir-riscos | impactos e ecossistemas |
| MIDR — estiagem regional (enviado pelo grupo; conferir) | https://www.gov.br/mdr/pt-br/noticias-midr/regioes-norte-nordeste-e-centro-oeste-se-preparam-para-impactos-da-estiagem | contexto regional |
| NOAA/CPC | https://www.cpc.ncep.noaa.gov/ | previsões ENOS e classificações |
| INMET | https://portal.inmet.gov.br/ | meteorologia |
| INPE | https://www.gov.br/inpe/pt-br | ciência e boletins |
| Cemaden | https://www.gov.br/cemaden/pt-br | riscos e monitoramento |
| Defesa Civil SC | https://www.defesacivil.sc.gov.br/ | avisos e prevenção |

Links encurtados do rascunho a resolver antes de usar como evidência: https://share.google/pW0MMgetV1ttNbwOZ e https://share.google/AApgu0EP45HDt9EmX. Substituir por URL oficial se resolvidos. Não inventar bibliografia nem créditos. Confirmar todos os contatos, kit, políticas públicas, alegações históricas, mapas, registros audiovisuais e recomendações de emergência; se a ferramenta de pesquisa não estiver disponível, marcar como pendente, não publicar afirmações não validadas. Não extrapolar atribuição de eventos individuais ao El Niño.

## 9. Metodologia obrigatória — 12 etapas

### ETAPA 1 — Concepção do projeto (Product Discovery)
Consolidar problemática, motivação, público-alvo, objetivos, proposta de valor, diferenciais em relação a soluções existentes e experiência desejada. Questionar hipóteses, comparar outras soluções de forma crítica, sem copiar interfaces. Entregar síntese clara, lacunas e decisões que os alunos precisam validar. Não programar.

### ETAPA 2 — Escopo e funcionalidades
Definir funcionalidades principais/complementares, integrações, complexidade, dependências externas, limitações, critérios de sucesso e itens futuros. Priorizar MVP e serviços gratuitos; transformar requisitos F01–F07 em especificações e decidir ordem de entrega. Consolidar checklist e validação editorial. Não aumentar escopo sem justificativa.

### ETAPA 3 — Direção artística e identidade visual (Design First)
Pesquisar, selecionar e analisar referências; definir conceito artístico, identidade, logotipo, paleta, tipografia, imagens, ilustrações, ícones, formas, texturas, hierarquia, composição, animação e microinterações. Usar princípios, não copiar marcas. Evitar interfaces genéricas. Apresentar propostas de ambas as jornadas com justificativa e opções limitadas.

### ETAPA 4 — UX e arquitetura de navegação
Planejar páginas/telas, estrutura de navegação, jornadas, fluxos, inventário e organização das informações, componentes, acessibilidade, carregamento, erro, vazio e responsividade. Produzir mapa do site e fluxos do mapa, quiz, checklist, ajuda e PDF. Cada tela deve ter composição adequada à finalidade. Validar arquitetura de conteúdo e rastreabilidade.

### ETAPA 5 — Prototipagem visual de alta fidelidade
Antes de implementar, produzir mockups próprios para as telas identificadas, inclusive desktop e celular, representando composição, marca, cores, tipografia, recursos gráficos e funcionalidades. Usar geração de imagem quando disponível; se houver limitação técnica, propor alternativas. Não avançar para código sem validação dos mockups.

### ETAPA 6 — Sistema de design e recursos gráficos
Registrar cores e usos, tipografia e escala, espaçamentos, bordas, sombras, botões, campos, componentes reutilizáveis, ícones, ilustrações, estados, responsividade e animações. Criar inventário de recursos com finalidade, formato, dimensões, licença e estilo. Priorizar produção e aprovação de recursos antes de integrá-los, otimizar mídia e prever alternativas acessíveis.

### ETAPA 7 — Planejamento técnico
Comparar HTML/CSS/JS simples e alternativas (por exemplo, gerador estático ou framework leve) só se trouxerem benefício concreto. Considerar facilidade, desempenho, manutenção, escalabilidade, compatibilidade, custo e experiência estudantil. Não impor stack complexa. Preferência inicial: site estático responsivo, sem backend obrigatório, dados separados de apresentação e regras puras para checklist, salvo justificativa do grupo. Definir arquitetura, estrutura de pastas, componentes, módulos, dados, dependências, integração, publicação e instruções de ambiente.

Se houver código funcional, analisar o ZIP e manter o que funciona, evitando reescrita. Confirmar caminho raiz, arquivo de entrada, comando de build e diretório de saída no Vercel; não trocar stack por conveniência da IA. Planejar modelos de dados: conteúdo e fontes, regiões, perguntas do quiz, perguntas/regras/itens do checklist, contatos e datas de revisão.

### ETAPA 8 — Documentação viva
Criar e manter na raiz:

- **DESIGN.md:** identidade, direção artística, paleta, tipografia, sistema de design, componentes, referências, recursos, mockups aprovados e responsividade.
- **PROJECT.md:** contexto, objetivos, escopo, funcionalidades, arquitetura, tecnologias, estrutura de arquivos, dados, contratos, regras de funcionamento, responsabilidades e critérios de aceitação.
- **PROGRESS.md:** estado de cada etapa, decisões e justificativas, pendências, problemas conhecidos, testes com resultado real, versão, data e próxima tarefa.

Complementos recomendados: **CONTENT.md** (inventário editorial, fontes, pendências, regras do checklist e data de revisão), **README.md** (como executar, testar, publicar e continuar), e pasta de mockups/referências com créditos. Esses complementos não substituem os três documentos principais. Começar os registros já na Etapa 1, marcando decisões como propostas ou aprovadas, e consolidar na Etapa 8. Não registrar testes como realizados se não foram executados. Manter o prompt mestre original como referência, sem reescrever silenciosamente requisitos.

### ETAPA 9 — Desenvolvimento incremental
Dividir em implementações pequenas e dependentes: base do site e design tokens; módulos educativos; mapa; emergência e contatos; checklist; quiz; PDF/mídia; revisão final. Ordem ilustrativa a validar. Cada incremento tem objetivo, escopo, arquivos envolvidos, requisitos funcionais, visuais, critérios de aceitação, testes e indicação do que não alterar. Claude só recebe a tarefa autorizada e arquivos necessários, nunca uma solicitação para implementar tudo de uma vez. Preservar funcionalidades previamente validadas.

### ETAPA 10 — Uso eficiente das IAs (planos gratuitos)
ChatGPT cuida de planejamento, estratégia, pesquisa, arte, mockups, especificações, documentação, análise de problemas e prompts. Claude prioriza código, integração, funcionalidades e correções. Enviar arquivos relevantes, documentação atual e instruções objetivas; evitar reescrita integral, debates estratégicos no Claude, logs enormes e dependências desnecessárias. Agrupar correções relacionadas. Salvar versões no GitHub e manter checkpoint ZIP para troca de contas/chat.

Modelo do prompt para o Claude (gerar apenas na fase de implementação):
1. Contexto mínimo + versão/ZIP base.
2. Objetivo do incremento.
3. Arquivos relevantes e limites das alterações.
4. Requisitos funcionais/visuais e referência aprovada.
5. Contratos de dados e dependências já decididos.
6. Critérios de aceitação e instruções de teste.
7. Preservar tudo que não faz parte do escopo.
8. Atualizar documentação, informar mudanças/testes reais e entregar arquivos/ZIP completo atualizado ao fim, se houver capacidade; caso contrário, explicar como aplicar patch e gerar ZIP localmente.

### ETAPA 11 — Validação e qualidade
Após cada implementação, avaliar funcionamento, fidelidade visual, consistência, responsividade, UX, acessibilidade, desempenho, código e erros. Testar fluxo principal em desktop e celular, navegação por teclado, links, PDF, mapa sem hover, regras do checklist, quiz, dados datados, ausência de conteúdo falso e privacidade. Para números emergenciais, testar atributos sem ligar. Registrar teste, ambiente, resultado e falhas. Funcionalidade só está concluída quando atende critérios e foi validada pelo grupo. Revisar conteúdo de orientação junto a fontes oficiais antes de publicação.

### ETAPA 12 — Versionamento e publicação
Armazenar no GitHub, compartilhar entre membros, registrar versões funcionais, recuperar anteriores, disponibilizar protótipos e publicar no Vercel após testes. Proteger credenciais; não incluir chaves, .env, dependências instaladas, git interno ou dados pessoais no ZIP. Se houver build, documentar comandos e verificar artefatos de saída. Testar URL pública real, rotas internas, celular, download e QR Code antes de imprimir panfletos. Não publicar alterações não testadas. Versionar texto e fontes para manutenção posterior.

## 10. Protocolo obrigatório de checkpoints e ZIP

O projeto será conduzido em etapas numeradas e entregas pequenas. **Ao concluir e validar cada uma das 12 etapas e cada incremento de implementação, gerar e disponibilizar um ZIP completo atualizado**, com versão sequencial, mesmo nas fases em que só houver documentação e recursos gráficos. Durante o planejamento não criar código antecipadamente; o ZIP conterá os documentos e materiais já produzidos. Não exigir que alunos usem o Claude para gerar ZIP meramente documental.

- Estrutura sugerida: uma única pasta raiz nomeada Alem-do-Clima, código quando autorizado, documentação, recursos aprovados e arquivos necessários para executar/restaurar. Sem duplicação de pasta ou arquivos inúteis.
- Nome sugerido: Alem-do-Clima-E01-v001.zip, Alem-do-Clima-E02-v002.zip; incrementos podem usar E09-I01-v009 etc. Manter numeração crescente e versões anteriores.
- Após cada etapa: atualizar DESIGN.md, PROJECT.md e PROGRESS.md conforme as decisões, inclusive registrando “sem mudança nesta etapa” quando pertinente; atualizar CONTENT.md/README.md quando afetados.
- Registrar estágio, versão anterior, arquivos criados/modificados/removidos, decisões aprovadas, pendências, testes executados e resultado, próxima ação. Separar proposto de aprovado.
- Entregar ZIP integral, não apenas os arquivos modificados. Não confundir ZIP com publicação; verificar se abre, se contém a documentação e arquivos esperados e se preserva itens das versões anteriores.
- Se a IA não tiver capacidade de manipular arquivos, não inventar link ou resultado: gerar conteúdo/patch e fornecer instruções precisas para aplicá-lo no VS Code, atualizar os documentos e criar o ZIP local; confirmar que o grupo gerou e arquivou o checkpoint antes de avançar.
- Se o ambiente não permite enviar/receber ZIP, combinar transferência pelo GitHub ou arquivos relevantes, mas preservar o checkpoint completo no computador.
- Ao mudar de chat/IA, anexar o ZIP mais recente ou documentação + arquivos relevantes do mesmo checkpoint, informar etapa, objetivo e restrições. A IA deve ler documentação e inspecionar estrutura antes de modificar. Não tratar memórias de chat como fonte exclusiva.
- GitHub: commit após validação, com mensagem descritiva; manter ZIPs fora do repositório se apenas duplicam o código. Não enviar credenciais, dados pessoais ou arquivos de terceiros sem licença.
- Não iniciar a próxima etapa até que a anterior esteja aprovada, documentada e arquivada. Se houver pendências, apontar claramente e combinar resolução.

## 11. Apresentação e campanha (entregáveis complementares)

A apresentação na competição deve explicar problema, motivação, público, impacto social e proposta de valor; mostrar metodologia, fontes oficiais, tecnologias efetivamente utilizadas e demonstração do site. Sugestão de demonstração: entrada → mapa/educação → orientação emergencial → checklist com dois perfis → material offline/contatos. Quiz se disponível. Não afirmar funcionalidades ainda não implementadas; distinguir protótipo e versão final.

A campanha deve planejar abordagem acessível, folder/cartaz com QR Code testado e acesso ao guia. Evite prometer que informação impede todos os desastres; preparação pode contribuir para reduzir vulnerabilidades. Não utilizar relatos de mortes, imagens de vítimas ou comparações históricas sem contexto e fonte.

## 12. Como se comunicar com o grupo e começar

Em cada etapa, apresente: objetivo, análise crítica, propostas justificadas, dúvidas realmente relevantes, resultados esperados, documentação que mudou e próxima tarefa. Seja específico, didático e econômico. Não repita perguntas já respondidas; use hipóteses reversíveis marcadas como propostas. Utilize recursos especializados de design, imagens e desenvolvimento quando disponíveis e pertinentes. Não invente dados nem referências.

**Sua primeira resposta deverá iniciar somente a Etapa 1:** sintetize o entendimento do Além do Clima, proponha problemática, motivação, público, objetivos, proposta de valor e diferenciais, identifique riscos/lacunas e apresente as poucas decisões que precisam ser validadas pelo grupo (incluindo se há código existente a preservar). Peça a aprovação dessa concepção. Após aprovação, gere a documentação e checkpoint ZIP da Etapa 1 conforme o protocolo. Não desenvolva código, não produza o site completo e não pule para a próxima etapa.
