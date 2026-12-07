# Além do Clima — pacote de planejamento
Instituto Elements | equipe Yasmin, Jullian e Yago.
## Comece por aqui
1. PROJECT.md (escopo e decisões), DESIGN.md (identidade), UX.md (fluxos), SCOPE.md (aceite), TECH.md (arquitetura), CONTENT.md (processo editorial), RECURSOS.md (inventário), PROGRESS.md (histórico).
2. Leia REFERENCIA/Alem-do-Clima-Prompt-Mestre.md integralmente. Decisões aprovadas posteriores prevalecem sobre propostas iniciais (FAQ incluída, checklist sem persistência, sem código anterior e sem painel).
3. Abra PROTOTIPOS: 01/02 referência prioritária de marca, 03/04 educação, 05 mapa/emergência, 06 ferramentas. Imagens não são dados nem assets de produção. REFERENCIA_VISUAL preserva inspirações originais.
4. Etapas 1–8 aprovadas; I01 autorizado. Sem código, portanto nenhum comando de execução aplicável agora. Implementar somente I01 conforme instrução; não avançar sem validação.
## Fluxo de trabalho
ChatGPT planeja, orienta arte, pesquisa e valida; Claude implementa apenas incremento autorizado e entrega ZIP integral; VS Code roda e testa; GitHub registra versões validadas; Vercel publica após aceitação. Ver TECH.md para ambiente e sequência.
Para troca de conta/chat, anexar último ZIP e instrução específica, evitar reenviar logs gigantes ou solicitar todo site de uma vez. Preservar funcionalidades. Registrar alterações, testes reais e pendências. Se Claude não puder gerar arquivo, fornecer alteração e instrução para ZIP local; não declarar entrega inexistente.
## Pendências de publicação
Conteúdo final e fontes devem ser verificados, especialmente situação atual, mapa regional, saúde, orientações e contatos. Produzir imagens/diagramas separados (não capturas do mockup), validar licenças e geometria, completar PDF real. Não usar datas, rótulos de risco, números ou texto fictício dos mockups. Não publicar até testes com celular, teclado, links, PDF, privacidade e aprovação. Histórico E01–E04 dentro deste pacote; E05, E06, E07 e E08 são arquivos de checkpoint separados para evitar duplicação de imagens.


## Aprovação final E08-v009 — 06/12/2026
Etapa 8 aprovada pela equipe. Último checkpoint de planejamento; início do I01 delegado ao Claude. Nenhum código criado ou teste de software realizado. Próxima entrega prevista: Alem-do-Clima-E09-I01-v010.zip.


## E09-I01-v010
I01 (base e home) implementado em `public/`. Execução: `cd public && python3 -m http.server 8000`, abrir http://localhost:8000/ (não usar file://). Veja PROGRESS.md (testes e pendências) e PROJECT.md (arquivos). Aguardando validação antes do I02. Não publicado.


## Autorização de continuidade — I01-v011
A equipe autorizou o Claude a conduzir I02–I08 diretamente, sem revisão intermediária no ChatGPT. CONTINUIDADE.md e INCREMENTO-I02.md a INCREMENTO-I08.md prevalecem sobre instruções anteriores de aguardar autorização por incremento. Mantêm-se escopo, testes reais, checkpoints ZIP integrais, revisão editorial humana de orientação sensível e autorização final de publicação. Código I01 intacto. Próximo incremento I02.


## E09-I02-v012
I02 (Jornada Educacional) entregue; execução: `cd public && python3 -m http.server 8000`. Para regenerar HTML após editar JSON: `python3 ferramentas/gerar-paginas.py`. Próximo incremento: I03 (mapa). Detalhes em PROGRESS.md.

## Estado I03-v013
Mapa interativo disponível em `public/pages/mapa.html`. Regenerar páginas: `python3 ferramentas/gerar-paginas.py`; regenerar mapa: `python3 ferramentas/gerar-mapa.py`. Servir: `python3 -m http.server 8000` dentro de `public/`.
