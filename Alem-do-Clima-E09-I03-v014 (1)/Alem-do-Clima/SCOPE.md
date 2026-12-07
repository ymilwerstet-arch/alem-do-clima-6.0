# SCOPE — Escopo e funcionalidades

**Etapa:** 2 — Escopo e funcionalidades  
**Estado:** aprovado pela equipe em 06/12/2026  

## 1. Escopo da primeira versão (MVP)

O MVP foi aprovado como **escopo completo**: as funcionalidades abaixo fazem parte da primeira versão planejada. Isso não significa que devam ser desenvolvidas simultaneamente; a construção futura será incremental, com entregas verificáveis.

| ID | Funcionalidade | Prioridade | Complexidade estimada | Dependências/observações |
|---|---|---|---|---|
| F01 | Duas jornadas e navegação unificada | Essencial | Baixa | Acesso emergencial persistente e direto |
| F02 | Mapa educativo nacional | Essencial | Média | Cinco regiões, SC em destaque editorial, alternativa em lista; sem API paga ou geolocalização |
| F03 | Quiz educativo | Incluída no MVP | Baixa a média | Cenários, feedback, referências; não é protocolo de emergência |
| F04 | Checklist preventivo | Essencial | Média/alta | Regras transparentes, sem classificação de risco, sem persistência/transmissão de respostas |
| F05 | Central emergencial | Essencial | Média | Conteúdo oficial revisado, contatos e acesso sem questionário |
| F06 | Guia PDF offline | Essencial | Baixa | Download sem login, versão/data/fontes; offline após download |
| F07 | Recursos audiovisuais/visuais | Incluída no MVP | Média | Créditos, direitos de uso, alternativas acessíveis e desempenho |
| F08 | FAQ | Incluída no MVP | Baixa | Perguntas em linguagem simples, respostas revisadas e navegação clara |

## 2. Ordem sugerida para implementação futura

A ordem é uma proposta de planejamento técnico, não autorização para começar a programar: 

1. Estrutura base, navegação e acesso às duas jornadas.
2. Conteúdo educacional e componentes de apresentação acessível.
3. Mapa educativo e alternativa em lista.
4. Central emergencial, contatos e orientações.
5. Checklist preventivo sem armazenamento de respostas.
6. Quiz e FAQ.
7. Guia PDF, recursos audiovisuais e revisão transversal.

A sequência poderá ser refinada na etapa de arquitetura, mantendo todas as funcionalidades aprovadas no escopo.

## 3. Requisitos funcionais e critérios de aceite

### F01 — Jornadas
- Apresentar claramente as áreas Educacional e Emergencial.
- Permitir alternar entre elas sem perder orientação.
- Manter acesso à ajuda emergencial sem exigir quiz ou checklist.

### F02 — Mapa educativo
- Representar as cinco regiões brasileiras.
- Permitir seleção por mouse, toque e teclado.
- Exibir conteúdo regional com fonte e data quando houver afirmações atualizáveis.
- Oferecer alternativa em lista textual.
- Diferenciar conteúdo educativo de previsão oficial e alerta local.
- Dar atenção especial a Santa Catarina sem sugerir precisão de risco individual.

### F03 — Quiz
- Usar cenários curtos e ilustrativos.
- Apresentar resposta e explicação educativa, com fonte quando pertinente.
- Ser utilizável por teclado e toque.
- Não usar competição, recompensa perigosa, cronômetro de pressão ou tratar situações reais como brincadeira.

### F04 — Checklist
- Usar perguntas simples, opcionais e com possibilidade de “não sei” quando apropriado.
- Aplicar regras claras e recomendações preventivas, sem pontuação ou classificação de risco.
- Não prometer segurança nem substituir avaliação de autoridades.
- Manter respostas somente na sessão; não salvar, criar perfil, enviar ou compartilhar respostas.
- Permitir revisar e alterar respostas e reiniciar o checklist.
- Não bloquear orientações emergenciais para quem não preencher.

### F05 — Central emergencial
- Organizar orientações por tipo de evento e por momento (antes, durante e depois), conforme fontes oficiais.
- Destacar contatos e canais oficiais verificados antes da publicação.
- Diferenciar preparação preventiva de resposta a uma emergência em andamento.
- Não emitir alertas próprios nem simular autoridade pública.

### F06 — Guia PDF
- Disponibilizar download sem login.
- Informar versão, data, autoria e fontes.
- Garantir leitura em celular e impressão.
- Testar o arquivo e seus links antes da publicação.
- Explicar que o acesso offline depende do download prévio.

### F07 — Recursos visuais e audiovisuais
- Selecionar mídia que realmente ajude a compreensão.
- Registrar créditos e permissões/licenças.
- Fornecer texto alternativo, legendas ou transcrições conforme o tipo de mídia.
- Evitar reprodução automática e arquivos excessivamente pesados.

### F08 — FAQ
- Reunir dúvidas reais e relevantes sobre ENOS, impactos, prevenção e uso do site.
- Respostas concisas, em linguagem simples, com fontes para temas técnicos ou sensíveis.
- Não duplicar grandes blocos de conteúdo; encaminhar para módulos completos.

## 4. Requisitos não funcionais

- Responsividade, prioridade para celular e bom desempenho em conexão limitada.
- Acessibilidade de navegação, conteúdo, mapas, gráficos, animações e controles.
- Linguagem simples sem perda de precisão científica.
- Conteúdo modular e passível de atualização manual.
- Fonte, data de publicação/consulta e revisão para informações atualizáveis.
- Proteção de privacidade por minimização: sem coleta ou persistência de respostas do checklist.
- Separação clara entre conteúdo educativo e orientação oficial de emergência.

## 5. Integrações e estratégia de atualização

- Mapa construído com recursos próprios ou vetoriais, sem dependência de API paga.
- Boletins e previsões resumidos manualmente a partir de fontes oficiais, com data e link de origem.
- Contatos e serviços apresentados como links/telefones explícitos após conferência oficial; não realizar chamadas automaticamente.
- Quiz, FAQ e conteúdos organizados em arquivos do projeto, sem backend obrigatório.
- PDF mantido como arquivo versionado e baixável.
- Atualização manual pela equipe; não há painel administrativo.

## 6. Fora do escopo do MVP

- Painel administrativo (exclusão definitiva).
- Cadastro, login, perfis e banco de dados de visitantes.
- Persistência ou transmissão das respostas do checklist.
- Alertas próprios, notificações push ou monitoramento em tempo real.
- Geolocalização e avaliação de risco individual/local.
- Integração automática com APIs meteorológicas.
- Chatbot de IA e jogos complexos.

## 7. Critérios de qualidade editorial e visual

Todo conteúdo deve ser interpretado e parafraseado a partir da fonte, com linguagem cotidiana, explicação de termos técnicos e conferência de fidelidade. O formato visual deve ser escolhido conforme o assunto (infográfico, diagrama, mapa, linha do tempo, sequência, bloco interativo, cenário etc.). Acessibilidade é critério de aceite, incluindo alternativa estática para animações e alternativa textual para visualizações.

## 8. Indicadores de sucesso da primeira versão

- Pessoas conseguem identificar as duas jornadas e encontrar ajuda rapidamente.
- Os módulos educacionais apresentam explicações acessíveis e fiéis às fontes.
- O mapa é compreensível e utilizável sem depender exclusivamente de interação visual.
- Checklist, quiz e FAQ funcionam conforme seus limites documentados.
- Contatos e links oficiais estão corretos e revisados.
- PDF é baixável, legível e atualizado.
- A experiência é utilizável em celular, teclado e tecnologias assistivas compatíveis.
