# PROGRESS — Além do Clima

## Estado geral

- **Etapa atual:** 9 — Desenvolvimento incremental (I03 concluído; próximo I04)
- **Etapa 1:** aprovada e arquivada em `Alem-do-Clima-E01-v001.zip`.
- **Etapa 2:** aprovada e arquivada em `Alem-do-Clima-E02-v002.zip`.
- **Etapa 3:** direção artística geral aprovada e documentada no checkpoint `Alem-do-Clima-E03-v003.zip`.
- **Etapa 4:** arquitetura inicial aprovada; checkpoint atual `Alem-do-Clima-E04-v004.zip`.
- **Etapa 5:** concluída; checkpoint E05-v005.
- **Etapa 6:** concluída; checkpoint E06-v006.
- **Código anterior:** não existe, conforme confirmação da equipe.
- **Programação:** não iniciada.

## 1. Decisões aprovadas na Etapa 1 — Concepção

1. Problemática: dificuldade de encontrar e compreender informações confiáveis e práticas em um único percurso.
2. Público-alvo: população geral, estudantes, famílias e comunidades vulneráveis.
3. Abrangência: Brasil inteiro, com atenção especial a Santa Catarina.
4. Proposta de valor: conectar ciência, prevenção e orientação prática.
5. Experiência: duas jornadas principais, Educacional e Emergencial.
6. Diferenciais: mapa educativo, checklist preventivo, quiz e guia offline.

## 2. Decisões aprovadas na Etapa 2 — Escopo e funcionalidades

- MVP completo: jornadas, conteúdo, mapa educativo, central emergencial, checklist, quiz, FAQ, guia PDF e recursos audiovisuais. Implementação futura em incrementos.
- FAQ incluído na primeira versão.
- Atualização manual pela equipe, com fontes, datas e revisão/validade visíveis.
- Checklist sem dados persistidos ou transmitidos; respostas somente durante a sessão.
- Experiência visual obrigatória; não apresentar o conteúdo apenas como texto corrido.
- Simplificação científica obrigatória, preservando sentido e ressalvas das fontes.
- Acessibilidade como requisito e critério de aceite transversal.

## 3. Decisões aprovadas na Etapa 3 — Direção artística

- A equipe aprovou a direção geral inspirada nas duas referências visuais fornecidas.
- Conceito: natureza ilustrada, interface editorial moderna e informação visual/interativa.
- Jornada Educacional: azuis, azul-petróleo, verdes, fundos claros e ilustrações relacionadas a oceano, atmosfera, paisagens e ciência.
- Jornada Emergencial: vermelhos escuros, terracota e tons quentes equilibrados com fundos neutros; transmitir orientação sem alarmismo.
- Uma marca unificada deve conectar as duas jornadas.
- A segunda referência foi aprovada como orientação prioritária para o mapa interativo.
- O mapa deverá apresentar possíveis impactos e cuidados preventivos por região, em formato visual e conciso, com fontes e datas, alternativa em lista/botões e destaque especial para Santa Catarina.
- O mapa não será previsão local garantida nem serviço de alerta em tempo real.
- As referências são inspiração, não telas a serem copiadas literalmente.
- Logotipo final, códigos exatos de cores, tipografia, componentes e animações detalhadas serão refinados nas etapas 5 e 6.

## 4. Exclusões e limites reafirmados

- Painel administrativo definitivamente excluído.
- Sem contas, login, banco de dados de visitantes ou armazenamento/transmissão das respostas do checklist.
- Sem alertas próprios em tempo real, geolocalização, integrações automáticas de clima ou chatbot de IA no MVP.
- Mapa educativo não é previsão oficial nem mapa de perigo local.
- Checklist não produz nota de risco ou garantia de segurança.
- Central emergencial não substitui órgãos públicos e não condiciona ajuda ao preenchimento de formulário.

## 5. Decisões aprovadas na Etapa 4 — UX e arquitetura de navegação

- Estrutura geral: página inicial com apresentação, entrada para as duas jornadas e recursos em destaque.
- Menu principal fixo durante a rolagem.
- Navegação global com acesso a Aprenda, Saiba como agir e Fontes/Referências.
- Atalho emergencial acessível em todas as páginas, inclusive no celular.
- Jornada educativa organizada por temas e com acesso ao mapa interativo.
- Jornada emergencial organizada por tipos de evento e orientações antes/durante/depois.
- Checklist, quiz, FAQ, guia offline e contatos podem ser acessados diretamente; nenhum questionário condiciona o acesso à ajuda.
- Mapa regional responde a “O que pode acontecer na minha região?” e “Como posso me preparar?”, com impactos possíveis, cuidados, fontes e datas; cinco regiões, alternativa em lista e atenção especial a SC.
- Detalhamento de telas e estados fica para a Etapa 5.

## 6. Documentação e referências deste checkpoint

- `PROJECT.md` — contexto e escopo do projeto.
- `SCOPE.md` — funcionalidades e critérios de aceite.
- `CONTENT.md` — módulos e processo editorial.
- `DESIGN.md` — direção artística aprovada e requisitos visuais/acessibilidade.
- `PROGRESS.md` — histórico e estado das etapas.
- `REFERENCIA/Alem-do-Clima-Prompt-Mestre.md` — documento mestre original preservado.
- `REFERENCIA_VISUAL/` — imagens e descrição das referências aprovadas.
- `HISTORICO/` — checkpoints anteriores.

## 7. Verificações realizadas

- Aprovação da direção artística geral: registrada conforme confirmação explícita da equipe.
- Referências visuais: incluídas no pacote do projeto.
- Integridade do ZIP: verificada após criação.
- Testes de software e acessibilidade: não realizados; não há código nem protótipo implementado.

## 8. Próxima ação

Etapas 1 a 6 encerradas e documentadas. Etapa 7 aprovada. Etapa 8 aprovada. Não iniciar programação.


## Registro E05-v005 — 06/12/2026
Etapa 5 validada. Acrescentados seis mockups/pranchas e registro; E04 preservado. Nenhum teste de software. Próxima: sistema de design.


## Registro E06-v006 — 06/12/2026
Sistema visual consolidado conforme proposta e autorização de prosseguimento. Criados RECURSOS.md e seção E06 em DESIGN.md; atualizados PROJECT.md e PROGRESS.md. E05 integral gerado separadamente, histórico E01–E04 preservado. Recursos finais separados e testes pendentes. Próxima: validar arquitetura técnica. Nenhuma programação ou publicação.


## E07-v007 — 06/12/2026
Equipe aprovou HTML/CSS/JS, sem framework obrigatório, e sequência apresentada. Criado TECH.md; atualizado PROJECT, DESIGN e PROGRESS. Testes: apenas integridade documental/ZIP, não software. Etapa 8 aprovada.


## E08-v008 — 06/12/2026
Documentação viva consolidada para aprovação: README.md criado, PROJECT, DESIGN, CONTENT e PROGRESS atualizados. Histórico e referências preservados. Testes documentais: ZIP conferido; nenhum software, build, deploy ou teste de interface executado. Pendências: conteúdos e mídia final, validação do primeiro incremento. Próxima ação: após aprovação, elaborar instrução objetiva I01 para Claude.


## Aprovação final E08-v009 — 06/12/2026
Etapa 8 aprovada pela equipe. Último checkpoint de planejamento; início do I01 delegado ao Claude. Nenhum código criado ou teste de software realizado. Próxima entrega prevista: Alem-do-Clima-E09-I01-v010.zip.


## E09-I01-v010 — 06/12/2026 (implementação I01)
Criada a base estática em `public/`: home, cabeçalho fixo, menu mobile, hero ilustrado, duas jornadas, atalhos, cartão do mapa (marcado "Em desenvolvimento"), faixa de fontes, rodapé, Central Emergencial (199, 193, 192) e 8 páginas provisórias identificadas. Nada além do I01 foi implementado. Não publicado.
**Testes realizados** (Python `http.server` na pasta `public/`; Chromium headless via Playwright, ambiente de desenvolvimento do Claude, não celulares reais):
- Home carregada por HTTP em 320, 375, 768, 1024 e 1440 px: sem overflow horizontal (scrollWidth = clientWidth) e sem erros/avisos de console, requisições falhas ou respostas 4xx.
- Rastreio de links internos a partir de index.html: 10 páginas HTML alcançadas, sem 404.
- Menu mobile (375 px): abre pelo botão (aria-expanded=true) e fecha com Esc. Sem JavaScript: navegação e botão de emergência permanecem visíveis.
- Teclado: foco visível confirmado no botão de emergência após 3 Tabs (outline sólido); demais controles não percorridos um a um.
- Contraste calculado (WCAG) para pares principais: ver resultado na seção de pendências do DESIGN.md.
- Inspeção visual de capturas em 320, 375 e 1440 px; 768 e 1024 apenas sem overflow (capturas geradas, não analisadas).
**Não testado:** celulares reais, leitores de tela, Safari/Firefox, movimento reduzido (apenas regra CSS escrita), contraste do texto sobre o hero em todas as larguras, abertura dos links externos da Central Emergencial, impressão.
**Pendências:** fidelidade aos mockups sem revisão da equipe (hero, ilustrações e marca são versões simplificadas originais); fonte Inter; chevrons/submenus de Aprenda e Saiba como agir (links diretos por ora); carrossel/pontos do hero e legenda de risco do mockup mobile NÃO implementados (seriam funcionalidade/dado fictício); data de atualização exibida como "sem data" até haver conteúdo revisado; contatos além de 199/193/192 não verificados e não publicados; revisão humana dos números.
Próximo: aguardar validação da equipe antes do I02.


## Autorização de continuidade — I01-v011
A equipe autorizou o Claude a conduzir I02–I08 diretamente, sem revisão intermediária no ChatGPT. CONTINUIDADE.md e INCREMENTO-I02.md a INCREMENTO-I08.md prevalecem sobre instruções anteriores de aguardar autorização por incremento. Mantêm-se escopo, testes reais, checkpoints ZIP integrais, revisão editorial humana de orientação sensível e autorização final de publicação. Código I01 intacto. Próximo incremento I02.


## Auditoria v011
ZIP íntegro; 10 HTML, 266 href/src locais sem ausência; JS main passou node --check. Chromium indisponível, reteste visual e interativo não realizado. SVGs simplificados e fonte Inter pendentes de refinamento; Claude deve conferir. Testes anteriores relatados pelo Claude preservados. Próxima entrega I02-v012. Nenhuma publicação.


## Registro de versão — início do I02 (06/12/2026)
Base: Alem-do-Clima-E09-I01-v011.zip (CONTINUIDADE.md lido; I01 idêntico ao v010 conforme diff). Em execução: I02-v012 (Jornada Educacional).


## E09-I02-v012 — 06/12/2026 (Jornada Educacional)
**Implementado:** `pages/aprenda.html` (hero, abas El Niño/Neutralidade/La Niña com diagramas conceituais, situação atual com boletins datados e validade, linha do tempo, saúde e clima, instituições, atalho ao mapa) e `pages/fontes.html` (fontes S01–S06 com publicação, consulta, revisão, validade e estado). Dados em `data/conteudo.json` e `data/fontes.json`; o HTML é gerado a partir deles por `ferramentas/gerar-paginas.py` (diagramas: `ferramentas/gerar-diagramas.py`). Home: link "Situação atual" na faixa de fontes. I01 preservado.
**Fontes abertas por Claude em 06/12/2026:** INMET (13/11/2026, página integral), Ministério da Saúde Nota Informativa 10/2026 (integral); NOAA/CPC (12/11/2026) só por trechos de busca (a cópia aberta era a de 08/10/2026); NOAA/PMEL, Climate.gov e resumo AMS apenas por trechos de busca (estado "Fonte a reconfirmar"). Nada passou por revisão humana.
**Testes (Chromium headless/Playwright, servidor HTTP local em public/):**
- index, aprenda, fontes e contatos a 320, 375, 768, 1024 e 1440 px: sem overflow horizontal, sem erros/avisos de console e sem respostas 4xx.
- Abas: setas, Home/End e clique alteram aba e painel; foco acompanha. Sem JS: três painéis visíveis.
- Validade: com relógio simulado em 06/12/2026 os dois boletins aparecem "Dentro da validade"; em 11/12/2026 aparecem "Vencido" com aviso visível. Sem JS o selo mostra "Confira a validade" (não afirma validade).
- Rastreio de links e recursos locais a partir da home: 10 páginas, sem ausências. Links externos NÃO abertos nesta rodada.
- Movimento reduzido: preferência detectada; CSS desativa transições (sem animações novas).
- Inspeção visual das capturas a 375 e 1440 px (topo e meio da página); trechos de saúde/instituições a 375 px e todas as capturas a 768/1024 não foram analisados visualmente.
**Não testado:** leitor de tela, celular real, outros navegadores, contraste dos novos blocos (cores dos tokens, não medido), validade após 10/12 em ambiente real.
**Pendências:** reconfirmar S01 na edição de 10/12/2026 (boletins ficam "vencidos" automaticamente após essa data); confirmar S04–S06 nas fontes originais; revisão humana de saúde; calor/seca e outros riscos à saúde sem fonte oficial aberta: não publicados; papel do INPE/CPTEC marcado "a confirmar"; texto do hero/diagramas é original e simplificado (revisão artística/científica pendente); vídeos/legendas não incluídos.
Próximo: I03 (mapa).


## E09-I03-v013 — 07/12/2026 (Mapa interativo)
**Base:** E09-I02-v012 (I01/I02 preservados). Nova conta; continuidade pelo CONTINUIDADE.md.
**Implementado:** `pages/mapa.html` (gerada por `ferramentas/gerar-paginas.py` a partir de `data/regioes.json`), `js/mapa.js`, `css/mapa.css`, `assets/maps/brasil-regioes.svg` (gerado por `ferramentas/gerar-mapa.py`), novo teaser do mapa, 5 ícones no sprite. Cinco regiões + Santa Catarina como forma própria (destaque), painel com possíveis impactos, cuidados preventivos, fontes por item, links oficiais, aviso (tendência ≠ previsão; variação sazonal/local), tabela-resumo em texto, validade vinculada ao boletim INMET (vence após 10/12/2026). Seleção por clique/toque/teclado (Enter/Espaço), lista alternativa, foco e seleção sincronizados, link direto por `#regiao`. Sem cores de risco, sem geolocalização. Home e Aprenda deixam de dizer "em desenvolvimento".
**Fontes abertas em 07/12/2026:** INMET S02 (integral; trechos regionais Sul/Norte/Nordeste/Sudeste/Centro-Oeste), Defesa Civil/Governo SC S07 (integral), Ministério da Saúde S08 "Ondas de calor" (integral). S09 (MS Secas) e S10 (MS enchentes PDF) só por trechos de busca: "Fonte a reconfirmar". Nenhuma revisão humana.
**Testes (Chromium headless/Playwright, HTTP local em public/):**
- index, aprenda e mapa a 320/375/768/1024/1440: sem overflow, sem erros/avisos de console, sem 4xx.
- Seleção das 5 regiões e de SC por clique no SVG e na lista: painel, botão, SVG e hash sincronizados; itens e fontes presentes em cada painel.
- Teclado: foco no SVG destaca o botão correspondente; Enter e Espaço selecionam; chip "Santa Catarina em detalhe" e deep link `#nordeste` funcionam.
- Validade com relógio simulado: 07/12 "Dentro da validade"; 11/12 "Vencido" com aviso. Sem JS: seis painéis visíveis. Preferência de movimento reduzido detectada (sem animações novas).
- Rastreio de links locais: 10 páginas, sem ausências. Links externos NÃO abertos.
- Inspeção visual: mapa a 1280 px e painel a 375 px; SC a 1280 e 768/1024 não analisados visualmente.
**Não testado:** leitor de tela, celular real, Safari/Firefox, contraste dos novos blocos (tokens, não medido), foco em ordem real de Tab nas 11 paradas.
**Pendências / limites:** (1) GEOMETRIA: não foi possível baixar a malha oficial do IBGE (sem rede no ambiente; API e repositórios bloqueados). O SVG usa contornos APROXIMADOS feitos à mão por coordenadas (esquemáticos, divisas internas imprecisas) e está legendado assim; substituir pela malha IBGE (CC BY 4.0) com `python3 ferramentas/gerar-mapa.py --geojson uf.geojson` (URL no cabeçalho do script). Critério "geograficamente correto e licenciado" só se cumpre após essa troca. (2) Queimadas e calor como impacto do El Niño por região não publicados (sem fonte oficial aberta); calor aparece só como cuidado geral (S08). (3) Reconfirmar S01/S02 após a edição de 10/12/2026. (4) Confirmar S09/S10 nas páginas completas; confirmar com a Defesa Civil de SC o canal SMS 40199 e página oficial (site defesacivil.sc.gov.br não pôde ser aberto). (5) Revisão humana de saúde e orientações. (6) Hero do mapa sem ilustração de paisagem do mockup.
Próximo: I04 (Jornada Emergencial: eventos, antes/durante/depois, canais oficiais).


## E09-I03-v014 — 07/12/2026 (pesquisa regional aprofundada; CONTENT.md)
**Base:** E09-I03-v013 (código e documentos preservados). **Versão extra** conforme CONTINUIDADE.md ("incrementar monotonicamente e registrar"): o código do I03 não mudou; **I04 passa a ser v015** e os demais incrementos avançam um número.
**Realizado:** tarefa exclusivamente de pesquisa, revisão editorial e documentação. `CONTENT.md` recebeu, ao final, a seção "I03 — Aprofundamento regional (E04)": cuidados científicos; revisão da afirmação sobre dengue no Sudeste; cinco regiões nos 9 itens pedidos; subseção própria de Santa Catarina por áreas; fontes novas S11–S22 (S01–S10 intactas, sem renumerar); tabela de correções; pendências; proposta de encaixe nos cartões. O conteúdo anterior do `CONTENT.md` está byte a byte preservado (conferido por comparação).
**Fontes abertas em 07/12/2026:** Ministério da Saúde, Nota Informativa 10/2026 (S03, íntegra); INMET (S02, S16, S17); Painel El Niño boletins nº 4 e nº 6 (S11, S12; INMET/INPE/ANA/CEMADEN/SGB/SEDEC/CENSIPAM); CEMADEN, Nota Técnica 427/2026 (S13); SDC/SC e Epagri/Ciram, notas de 28/10 e 26/11 (S14, S15); plano do Ministério da Saúde para o El Niño (S18, cópia hospedada na Fiocruz/IFF). Só por trecho de busca: S19 (SMS 40199), S20–S22 (imprensa que reproduz balanços da Defesa Civil de SC), S09 e S10 (já pendentes).
**Informações corrigidas (registradas, não aplicadas ao código):** dengue no Sudeste mantida, mas "até o dobro" → "pode chegar ao dobro" em estimativa de modelo (S03 item 4.3; o "40%" de imprensa não consta na fonte); data de S03 (documento 05/07; portal 21/07, confirmar); 40199 é canal nacional. **Removido:** nada.
**Não alterado:** HTML, CSS, JS, `data/*.json`, mapa, protótipos, identidade visual. Conferido por hash SHA-256 de todos os demais arquivos (ver verificação na entrega). Nenhum teste de software foi executado (não aplicável).
**Pendências:** revisão humana de saúde e orientações; abrir S09/S10 e fontes listadas como "não abertas" em CONTENT.md; localizar S18 no gov.br; páginas oficiais da Defesa Civil de SC/RS/PR; orientação oficial sobre fumaça e armazenamento de água; abastecimento e infraestrutura em SC; climatologia geral; S01/S02 vencem em 10/12/2026; aplicar em `regioes.json`/`fontes.json` as correções e o conteúdo novo (depende de autorização, pois altera o conteúdo exibido no mapa); malha IBGE do mapa (pendência do v013).
Próximo: aguardar autorização para propagar o conteúdo ao mapa; depois I04 (v015).
