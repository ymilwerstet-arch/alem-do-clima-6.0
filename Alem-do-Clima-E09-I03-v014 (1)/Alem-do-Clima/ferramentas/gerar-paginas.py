#!/usr/bin/env python3
"""Gera public/index.html e as páginas provisórias de public/pages/ com cabeçalho/rodapé idênticos.
Uso (na raiz do projeto): python3 ferramentas/gerar-paginas.py
Ferramenta opcional: o site publicado é só HTML/CSS/JS estático em public/."""
import pathlib, json, html
from datetime import date
P = pathlib.Path(__file__).resolve().parent.parent / "public"
NAV = [("index","Início","i-home"),("aprenda","Aprenda","i-book"),("agir","Saiba como agir","i-shield"),("mapa","Mapa","i-pin"),("fontes","Fontes","i-doc")]
def ic(r,i,c="icon"): return f'<svg class="{c}" aria-hidden="true" focusable="false"><use href="{r}assets/icons/sprite.svg#{i}"/></svg>'
def url(r,s): return f"{r}index.html" if s=="index" else (f"{r}pages/{s}.html" if r=="" else f"{s}.html")
def shell(slug,title,desc,body,root,css="",js=""):
    nav="".join(f'<a href="{url(root,s)}"{" aria-current=\"page\"" if s==slug else ""}>{ic(root,i)}{t}</a>' for s,t,i in NAV)
    emerg=f'<a class="btn btn--emerg" href="{url(root,"contatos")}"{" aria-current=\"page\"" if slug=="contatos" else ""}>{ic(root,"i-alert")}Central Emergencial</a>'
    return f'''<!DOCTYPE html>
<html lang="pt-BR" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#073B4C">
<link rel="icon" href="{root}assets/icons/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}css/tokens.css">
<link rel="stylesheet" href="{root}css/base.css">
<link rel="stylesheet" href="{root}css/components.css">{css and f'<link rel="stylesheet" href="{root}css/{css}.css">'}
<script src="{root}js/main.js" defer></script>{"".join(f'<script src="{root}js/{j}.js" defer></script>' for j in js.split(",") if j)}
</head>
<body>
<a class="skip" href="#conteudo">Ir para o conteúdo</a>
<header class="header"><div class="wrap header__in">
<a class="brand" href="{url(root,"index")}" aria-label="Além do Clima — página inicial"><img src="{root}assets/icons/logo.svg" alt="" width="56" height="56"><span>Além do <b>Clima</b></span></a>
<nav class="nav" id="nav" aria-label="Principal">{nav}</nav>
<div class="header__act">{emerg}<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="Abrir menu"><svg class="icon i-open" aria-hidden="true" focusable="false"><use href="{root}assets/icons/sprite.svg#i-menu"/></svg><svg class="icon i-close" aria-hidden="true" focusable="false"><use href="{root}assets/icons/sprite.svg#i-close"/></svg></button></div>
</div></header>
<main id="conteudo" tabindex="-1">
{body}
</main>
<footer class="footer"><div class="wrap">
<p><strong>Além do Clima</strong> — projeto estudantil do Instituto Elements (Yasmin, Jullian e Yago). Não é serviço oficial nem substitui Defesa Civil, Corpo de Bombeiros, SAMU, INPE, INMET ou Cemaden.</p>
<p>Em emergência, ligue 199 (Defesa Civil), 193 (Bombeiros) ou 192 (SAMU). <a href="{url(root,"contatos")}">Central Emergencial</a></p>
<p>Versão de desenvolvimento (I03): conteúdo ainda não revisado editorialmente.</p>
</div></footer>
</body>
</html>
'''
def link(root,s,label,cls): return f'<a class="btn {cls}" href="{url(root,s)}">{label}{ic(root,"i-arrow")}</a>'
def home():
    r=""
    tools=[("mapa","Mapa Interativo","i-pin"),("checklist","Checklist Preventivo","i-clip"),("quiz","Quiz de Prevenção","i-game"),("guia","Guia Offline","i-doc"),("faq","Perguntas Frequentes","i-chat")]
    tl="".join(f'<li><a href="{url(r,s)}">{ic(r,i)}<span>{t}</span></a></li>' for s,t,i in tools)
    return f'''<div class="hero"><img class="hero__bg" src="assets/images/hero.svg" alt="" width="1600" height="700"><div class="hero__veil"></div>
<div class="hero__txt"><h1>Além do Clima</h1><p class="hero__sub">Entenda o clima. Prepare-se para os impactos.</p>
<p class="hero__lead"><strong>Informação</strong> confiável e orientações práticas para você e sua comunidade.</p>
{link(r,"aprenda","Conheça o El Niño","btn--prim")}</div></div>
<div class="wrap">
<section class="journeys" aria-label="Jornadas">
<article class="card card--edu"><div><h2>Jornada Educacional</h2><p>Conheça o El Niño e seus impactos.</p>{link(r,"aprenda","Explorar conteúdos","btn--out")}</div><img class="card__img" src="assets/images/jornada-educacional.svg" alt="Globo terrestre sobre uma pilha de livros" width="220" height="200"></article>
<article class="card card--emerg"><div><h2>Jornada Emergencial</h2><p>Saiba como agir em situações de risco.</p>{link(r,"agir","Acessar orientações","btn--out-r")}</div><img class="card__img" src="assets/images/jornada-emergencial.svg" alt="Escudo com sinal de confirmação, maleta de primeiros socorros e lanterna" width="220" height="200"></article>
</section>
<section class="tools" aria-labelledby="t-explore"><div class="tools__intro">{ic(r,"i-compass")}<div><h2 id="t-explore">Explore e descubra</h2><p>Ferramentas e recursos para se preparar melhor.</p></div></div><ul>{tl}</ul></section>
<section class="mapcard" aria-labelledby="t-mapa"><div><h2 id="t-mapa">Mapa Interativo do Brasil</h2><p>Escolha uma região e veja impactos possíveis e cuidados preventivos, com fontes e datas. É um mapa educativo, não uma previsão ou alerta.</p>{link(r,"mapa","Acessar o mapa","btn--white")}</div><img src="assets/images/mapa-teaser.svg" alt="" width="240" height="250"></section>
<div class="src"><a href="{url(r,"fontes")}">{ic(r,"i-book")}Fontes e Referências</a><span>Instituições oficiais e materiais consultados</span><span class="note">{ic(r,"i-cal")}<a href="{url(r,"aprenda")}#situacao">Situação atual: boletim NOAA/CPC de 12/11/2026</a></span></div>
</div>
<div class="wave" aria-hidden="true"><svg viewBox="0 0 1440 56" preserveAspectRatio="none"><path d="M0 28c160-34 320-34 480 0s320 34 480 0 320-34 480 0v28H0z" fill="#007C83"/><path d="M0 40c200-26 400-26 600 0s440 26 840-6v22H0z" fill="#073B4C"/></svg></div>'''
PROV={"agir":("Saiba como agir","Jornada Emergencial: orientações por tipo de evento, antes, durante e depois.","I04"),
"checklist":("Checklist preventivo","Recomendações orientativas sem nota de risco e sem armazenar respostas.","I05"),
"quiz":("Quiz de prevenção","Situações ilustrativas com feedback educativo.","I06"),
"faq":("Perguntas frequentes","Respostas curtas em linguagem simples.","I06"),
"guia":("Guia offline (PDF)","Guia datado e versionado para download e consulta offline.","I07"),
}
def prov(slug):
    t,d,inc=PROV[slug]
    b=f'''<div class="wrap page"><h1>{t}</h1><div class="prov" role="note"><p><strong>Página provisória.</strong> Este destino será implementado no incremento {inc}. Ainda não há conteúdo final, dados ou funcionalidade aqui.</p></div><p>{d}</p>
<p style="margin-top:24px">Se precisa de ajuda agora, use a <a href="contatos.html">Central Emergencial</a>. <a href="../index.html">Voltar ao início</a></p></div>'''
    return shell(slug,f"{t} (provisória) — Além do Clima",d,b,"../")
def contatos():
    c=[("199","Defesa Civil"),("193","Corpo de Bombeiros"),("192","SAMU")]
    li="".join(f'<li><a class="big" href="tel:{n}" aria-label="Ligar para {o}, {n}">{ic("../","i-phone")}<span><b>{n}</b><br>{o}</span></a></li>' for n,o in c)
    b=f'''<div class="wrap page"><h1>Central Emergencial</h1>
<p>Em situação de perigo, ligue agora. As chamadas para estes números são feitas pelo seu telefone; este site não faz ligações nem atende emergências.</p>
<ul class="contacts">{li}</ul>
<div class="prov" role="note"><p><strong>Versão inicial (I01).</strong> Apenas os três números abaixo foram confirmados em publicações oficiais do governo federal. O diretório completo (outros canais, contatos estaduais e municipais) será feito no I07 e só com contatos verificados. Não há outros canais publicados aqui por não terem sido verificados.</p></div>
<h2 style="font-size:1.3rem;margin:24px 0 8px">Fontes e verificação</h2>
<ul><li>Ministério da Saúde (gov.br): <a href="https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/e/enchentes/publicacoes/orientacoes-a-populacao-em-situacao-de-enchentes.pdf" rel="noopener">Orientações à população em situação de enchentes</a> — 192 SAMU, 193 Bombeiros, 199 Defesa Civil.</li>
<li>Ministério das Cidades (gov.br): <a href="https://www.gov.br/cidades/pt-br/assuntos/publicacoes/arquivos/arquivos/CARTILHAPREVENCAORISCOSMCID.pdf" rel="noopener">Cartilha de prevenção de riscos</a> — 199 Defesa Civil, 193 Bombeiros.</li></ul>
<p>Consulta realizada em 06/12/2026. Os links externos não foram abertos por este projeto em teste de navegador; a revisão final de contatos é pendência da equipe.</p>
<p style="margin-top:24px"><a href="../index.html">Voltar ao início</a></p></div>'''
    return shell("contatos","Central Emergencial — Além do Clima","Números de emergência verificados: Defesa Civil 199, Bombeiros 193 e SAMU 192.",b,"../")
E_=html.escape
D=json.loads((P/"data/conteudo.json").read_text(encoding="utf-8"))
FT={f["id"]:f for f in json.loads((P/"data/fontes.json").read_text(encoding="utf-8"))["fontes"]}
def br(d): a,m,dd=d.split("-"); return f"{dd}/{m}/{a}"
EST={"revisado":("badge--rev","Fonte aberta e conferida"),"verificar":("badge--ver","Fonte a reconfirmar")}
def est(e): c,t=EST[e]; return f'<span class="badge {c}">{t}</span>'
def fl(ids,r="../"): return ", ".join(f'<a href="{r}pages/fontes.html#{i}" rel="noopener">{i}</a>'.replace(f'{r}pages/','') for i in ids)
def aprenda():
    r="../"; A=D
    tabs="".join(f'<button class="tab" role="tab" id="tab-{f["id"]}" aria-controls="p-{f["id"]}" aria-selected="{"true" if i==0 else "false"}" type="button">{f["titulo"]}</button>' for i,f in enumerate(A["fases"]))
    pans="".join(f'''<div class="panel" role="tabpanel" id="p-{f["id"]}" aria-labelledby="tab-{f["id"]}"{"" if i==0 else " hidden"}><figure><img src="{r}{f["imagem"]}" alt="{E_(f["alt"])}" width="640" height="320" loading="lazy"><span class="chip">Ilustração conceitual</span></figure><div><h3>{f["titulo"]}</h3><p>{E_(f["resumo"])}</p><p>{E_(f["criterio"])}</p><p class="alerta"><strong>Ressalva:</strong> {E_(f["ressalva"])}</p><p class="fonte" style="font-size:.85rem;margin-top:12px">Fontes: {fl(f["fontes"])}</p></div></div>''' for i,f in enumerate(A["fases"]))
    bol="".join(f'''<article class="boletim" data-valido-ate="{b["validoAte"]}"><div class="meta"><strong>{b["orgao"]}</strong><span>Publicado em {br(b["data"])}</span><span class="badge badge--ver estado-validade">Confira a validade</span></div><h3>{b["titulo"]}</h3><p><strong>Status:</strong> {E_(b["status"])}</p><ul>{"".join(f"<li>{E_(p)}</li>" for p in b["pontos"])}</ul><p class="vencido-aviso" hidden role="status">Este boletim passou da validade (próxima edição prevista para {br(b["validoAte"])}). Não o use como situação atual: consulte a fonte oficial.</p><p style="font-size:.9rem">Válido até a próxima edição, prevista para {br(b["validoAte"])}. Fonte: {fl([b["fonte"]])}. Probabilidades de modelo, não certezas nem previsão para um local.</p></article>''' for b in A["boletins"])
    tl="".join(f'<li><span class="ano">{t["ano"]}</span><h3>{E_(t["titulo"])}</h3><p>{E_(t["texto"])}</p><p class="fonte">Fonte: {fl([t["fonte"]])} {est(t["estado"])}</p></li>' for t in A["timeline"])
    S=A["saude"]
    bars="".join(f'<li><b>{b["regiao"]}</b><div class="trk"><div class="fill" style="width:{max(b["valor"],0)}%"></div><span class="val{" out" if b["valor"]==0 else ""}">{b["rotulo"]}</span></div></li>' for b in S["barras"])
    cui="".join(f'<li>{ic(r,"i-shield")}<span>{E_(c)}</span></li>' for c in S["cuidados"])
    ins="".join(f'<article><h3>{i["nome"]}</h3><p>{E_(i["papel"])}</p><a href="{i["url"]}" rel="noopener">Abrir fonte oficial <span class="sr-only">de {i["nome"]} (site externo)</span></a></article>' for i in A["instituicoes"])
    b=f'''<div class="edu">
<div class="edu-hero"><img src="{r}assets/images/aprenda-hero.svg" alt="" width="1400" height="520"><div class="edu-hero__t"><h1>O clima está conectado</h1><p>Entenda o El Niño e descubra como o oceano influencia o clima.</p></div></div>
<div class="wrap"><ul class="toc" aria-label="Nesta página"><li><a href="#fenomeno">Entenda o fenômeno</a></li><li><a href="#situacao">Situação atual</a></li><li><a href="#historia">História</a></li><li><a href="#saude">Saúde e clima</a></li><li><a href="#ciencia">Ciência e instituições</a></li><li><a href="#impactos">Impactos no Brasil</a></li></ul></div>
<section class="sec" id="fenomeno" aria-labelledby="h-fen"><div class="wrap"><h2 id="h-fen">Entenda o fenômeno</h2><p class="lead">El Niño, neutralidade e La Niña são fases naturais do ENOS (El Niño–Oscilação Sul): mudam a temperatura das águas do Pacífico equatorial e a circulação da atmosfera, e podem influenciar o clima em várias regiões, inclusive no Brasil.</p>
<div data-tabs><div class="tabs" role="tablist" aria-label="Fases do ENOS">{tabs}</div>{pans}</div>
<ul class="legend" aria-label="Legenda dos diagramas"><li><span style="background:#ff7a2e"></span>Água quente</li><li><span style="background:#7fd0e8"></span>Água fria subindo</li><li><span style="background:#fff;border:1px solid #073B4C"></span>Linha tracejada: limite entre água quente e fria (termoclina)</li><li>Seta: vento para oeste</li></ul>
<p style="font-size:.9rem;margin-top:12px">Os diagramas são esquemas simplificados e não representam dados reais nem medidas.</p></div></section>
<section class="sec sec--alt" id="situacao" aria-labelledby="h-sit"><div class="wrap"><h2 id="h-sit">Situação atual e previsões oficiais</h2><p class="lead">Os boletins abaixo têm data e validade. Eles mostram probabilidades de modelos e podem mudar a cada atualização; não são previsão para sua cidade nem um alerta de evento extremo.</p><div class="grid2">{bol}</div><p style="margin-top:16px;font-size:.9rem">Em caso de aviso, alerta ou emergência no seu local, siga a Defesa Civil e os órgãos oficiais: <a href="contatos.html">Central Emergencial</a>.</p></div></section>
<section class="sec" id="historia" aria-labelledby="h-his"><div class="wrap"><h2 id="h-his">História do fenômeno</h2><p class="lead">Do nome dado por pescadores ao monitoramento por satélites. Itens marcados como “Fonte a reconfirmar” ainda aguardam checagem na fonte original.</p><ol class="tl">{tl}</ol></div></section>
<section class="sec sec--azul" id="saude" aria-labelledby="h-sau"><div class="wrap"><h2 id="h-sau">Saúde e clima</h2><p class="lead">{E_(S["aviso"])}</p><div class="grid2"><div><h3 style="font-size:1.3rem">Dengue no Brasil em 2026/2027: o que o modelo estima</h3><ul class="bars" aria-label="Estimativa de aumento de casos de dengue por região">{bars}</ul><p style="font-size:.9rem">{E_(S["barrasLegenda"])} Fonte: {fl([S["fonte"]])}.</p></div><div><h3 style="font-size:1.3rem;margin-bottom:12px">Cuidados gerais</h3><ul class="cuidados">{cui}</ul><p style="font-size:.9rem;margin-top:12px">Calor extremo, seca e outros riscos à saúde serão detalhados quando houver fontes oficiais verificadas. Não use esta página para decidir tratamento: procure um serviço de saúde.</p></div></div></div></section>
<section class="sec" id="ciencia" aria-labelledby="h-cie"><div class="wrap"><h2 id="h-cie">Ciência, monitoramento e instituições</h2><p class="lead">O ENOS é acompanhado por satélites, boias, estações e modelos. Estas instituições publicam informações oficiais.</p><div class="inst">{ins}</div></div></section>
<section class="sec sec--alt" id="impactos" aria-labelledby="h-imp"><div class="wrap"><div class="cta-mapa"><h2 id="h-imp" style="margin:0">Impactos no Brasil</h2><p>No mapa educativo, escolha uma das cinco regiões (ou Santa Catarina em destaque) e veja impactos possíveis e cuidados, com fontes. Os efeitos do El Niño variam por região, estação e intensidade.</p><a class="btn btn--white" style="justify-self:start" href="mapa.html">Abrir o mapa{ic(r,"i-arrow")}</a></div>
<p style="margin-top:24px"><a class="btn btn--out" href="fontes.html">Fontes e referências{ic(r,"i-arrow")}</a></p></div></section></div>'''
    return shell("aprenda","Aprenda — O clima está conectado | Além do Clima","Entenda El Niño, neutralidade e La Niña, a situação atual com fonte e data, a história e a relação com a saúde.",b,r,"educacao","educacao")
def mapa():
    r="../"; M=json.loads((P/"data/regioes.json").read_text(encoding="utf-8")); regs=M["regioes"]
    svg=(P/"assets/maps/brasil-regioes.svg").read_text(encoding="utf-8")
    NOMES={x["id"]:x["nome"] for x in regs}
    # SVG: regiões e SC focáveis; rótulos de texto ficam fora da árvore de acessibilidade
    for x in regs:
        sid="svg-sc" if x["id"]=="sc" else f"svg-{x['id']}"
        nome="Santa Catarina, no Sul" if x["id"]=="sc" else f"Região {x['nome']}"
        svg=svg.replace(f'id="{sid}"',f'id="{sid}" tabindex="0" role="button" aria-pressed="false" aria-label="{nome}" data-regiao="{x["id"]}"',1)
    botoes="".join(f'<li><a class="rbtn{" rbtn--sc" if x["id"]=="sc" else ""}" href="#{x["id"]}" data-regiao="{x["id"]}">{E_(x["nome"])}{" (detalhe)" if x["id"]=="sc" else ""}</a></li>' for x in regs)
    def ilist(items):
        return "".join(f'<li>{ic(r,i["icone"])}<div><strong>{E_(i["titulo"])}</strong><span>{E_(i["texto"])}</span><small>Fonte: {fl(i["fontes"])}</small></div></li>' for i in items)
    def pior(ids): return "verificar" if any(FT[i]["estado"]=="verificar" for i in ids) else "revisado"
    paineis=""
    for x in regs:
        ids=sorted({f for k in ("impactos","cuidados") for it in x[k] for f in it["fontes"]})
        lk="".join(f'<li><a href="{l["url"]}" rel="noopener">{E_(l["rotulo"])} <span class="sr-only">(site externo)</span></a></li>' for l in x["links"])
        sc=f'<a class="chip-sc" href="#sc" data-regiao="sc">Ver Santa Catarina em detalhe{ic(r,"i-arrow")}</a>' if x["id"]=="sul" else ""
        sul='<p class="sub">Santa Catarina faz parte da Região Sul.</p>' if x["id"]=="sc" else ""
        paineis+=f'''<section class="rpainel{" rpainel--sc" if x["id"]=="sc" else ""}" id="{x["id"]}" aria-labelledby="h-{x["id"]}" tabindex="-1" data-regiao="{x["id"]}"><header><h2 id="h-{x["id"]}">{"Santa Catarina" if x["id"]=="sc" else "Região "+E_(x["nome"])}</h2>{sul}<p>{E_(x["resumo"])}</p>{sc}</header>
<div class="rcard rcard--imp"><h3>{ic(r,"i-compass")}Possíveis impactos</h3><ul class="ritens">{ilist(x["impactos"])}</ul></div>
<div class="rcard rcard--cui"><h3>{ic(r,"i-shield")}Cuidados preventivos</h3><ul class="ritens">{ilist(x["cuidados"])}</ul></div>
<p class="rnota">Isto é tendência e orientação geral, não previsão para o seu local. Para o tempo dos próximos dias e meses, use as fontes oficiais abaixo.</p>
<ul class="rlinks">{lk}</ul>
<p class="rmeta">Fontes: {fl(ids)} · Revisão: {br(M["revisao"])} · {est(pior(ids))} <span class="badge badge--ver estado-validade">Confira a validade</span></p></section>'''
    tab="".join(f'<tr><th scope="row">{E_(x["nome"])}</th><td>{E_(x["tendencia"])}</td><td>{fl(sorted({f for it in x["impactos"] for f in it["fontes"]}))}</td></tr>' for x in regs)
    avisos="".join(f"<li>{E_(a)}</li>" for a in M["aviso"])
    po="".join(f'<li><a href="{l["url"]}" rel="noopener">{E_(l["rotulo"])} <span class="sr-only">(site externo)</span></a></li>' for l in M["previsaoOficial"])
    b=f'''<div class="mapa-pg" data-valido-ate="{M["validoAte"]}">
<div class="mapa-hero"><div class="wrap"><h1>Mapa Interativo do Brasil</h1><p>Escolha uma região e veja o que pode acontecer e como se preparar.</p></div></div>
<div class="wrap">
<div class="mapa-aviso" role="note"><h2>Antes de usar</h2><ul>{avisos}</ul><p>Previsão oficial: <span class="sep"></span></p><ul class="rlinks rlinks--inl">{po}</ul></div>
<p class="vencido-aviso" hidden role="status">O boletim INMET usado como base (13/11/2026) deve ter sido substituído: confira as fontes oficiais antes de usar as tendências desta página.</p>
<div class="mapa-grid">
<div class="mapa-col">
<figure class="mapa-fig" aria-label="Mapa esquemático do Brasil. Use a lista de regiões abaixo ou os botões no mapa."><div class="mapa-svg">{svg}</div><figcaption>Mapa esquemático das cinco regiões. Contornos aproximados, só para escolher a região; não servem para medir áreas ou localizar divisas.</figcaption></figure>
<nav aria-label="Regiões do Brasil"><h2 class="rlist-t">Escolha pela lista</h2><ul class="rlist">{botoes}</ul></nav>
</div>
<div class="mapa-painel" id="painel" aria-live="polite">
<div class="rvazio" id="rvazio"><h2>Escolha uma região</h2><p>Toque no mapa ou em um botão da lista para ver os possíveis impactos e os cuidados preventivos daquela região.</p></div>
{paineis}
</div></div>
<p id="mapa-status" class="sr-only" role="status"></p>
<details class="mapa-tab"><summary>Ver o resumo das regiões em tabela</summary><div class="tab-scroll"><table><caption>Tendências do El Niño por região (resumo em texto)</caption><thead><tr><th scope="col">Região</th><th scope="col">Tendência</th><th scope="col">Fontes</th></tr></thead><tbody>{tab}</tbody></table></div></details>
<p class="mapa-fim">Em caso de risco agora, use a <a href="contatos.html">Central Emergencial</a>. Fontes completas: <a href="fontes.html">Fontes e referências</a> · <a href="aprenda.html">Voltar para Aprenda</a></p>
</div></div>'''
    b=b.replace('Previsão oficial: <span class="sep"></span>','Para a previsão oficial, consulte:')
    return shell("mapa","Mapa interativo — Além do Clima","Mapa educativo das cinco regiões do Brasil, com impactos possíveis, cuidados preventivos, fontes e destaque para Santa Catarina.",b,r,"mapa","educacao,mapa")

def fontes():
    r="../"; F=json.loads((P/"data/fontes.json").read_text(encoding="utf-8"))
    li="".join(f'''<li class="fonte-card" id="{f["id"]}"><strong>{f["id"]}</strong> {est(f["estado"])}<h2>{E_(f["titulo"])}</h2><p>{E_(f["instituicao"])}</p><dl><dt>Publicação</dt><dd>{br(f["publicacao"]) if f["publicacao"] else "não informada"}</dd><dt>Consulta</dt><dd>{br(f["consulta"])}</dd><dt>Revisão</dt><dd>{br(f["revisao"])}</dd><dt>Validade</dt><dd>{br(f["validade"]) if f["validade"] else "sem prazo definido"}</dd></dl><p style="margin-top:8px;font-size:.92rem">{E_(f["nota"])}</p><p style="margin-top:8px"><a href="{f["url"]}" rel="noopener">Abrir fonte (site externo)</a></p></li>''' for f in F["fontes"])
    b=f'''<div class="wrap page"><h1>Fontes e referências</h1><p>Todo conteúdo do site cita as fontes abaixo, com datas de publicação, consulta e revisão. O texto do site é reescrito em linguagem simples; ele não substitui a fonte original.</p>
<div class="prov" role="note"><p><strong>Estados editoriais:</strong> “Fonte aberta e conferida” indica que o documento foi lido; “Fonte a reconfirmar” indica verificação parcial. Nenhum conteúdo passou por revisão humana da equipe. Sem prazo de validade definido não significa permanentemente atual.</p></div>
<ul class="fontes-lista">{li}</ul><p><a href="aprenda.html">Voltar para Aprenda</a> · <a href="../index.html">Início</a></p></div>'''
    return shell("fontes","Fontes e referências — Além do Clima","Fontes consultadas, datas e estado de revisão.",b,r,"educacao")

(P/"index.html").write_text(shell("index","Além do Clima — Entenda o clima. Prepare-se para os impactos.","Informação confiável e orientações práticas sobre El Niño para você e sua comunidade.",home(),""),encoding="utf-8")
for s in PROV: (P/"pages"/f"{s}.html").write_text(prov(s),encoding="utf-8")
(P/"pages"/"contatos.html").write_text(contatos(),encoding="utf-8")
(P/"pages"/"aprenda.html").write_text(aprenda(),encoding="utf-8")
(P/"pages"/"fontes.html").write_text(fontes(),encoding="utf-8")
(P/"pages"/"mapa.html").write_text(mapa(),encoding="utf-8")
print("ok")
