#!/usr/bin/env python3
"""Gera as páginas do site The Green a partir de um layout único."""
import json, os
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, 'public')
SITE = 'https://thegreen-gastrobar.vercel.app'
IG = 'https://www.instagram.com/thegreen.gastrobar/'
DM = 'https://ig.me/m/thegreen.gastrobar'
MAPS = 'https://share.google/ulyd1hV6B5wcWeV0e'
ADDR = 'Av. Vale do Pimenta, 3 – Olho D’Água, São Luís – MA'

LEAF = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2"><path d="M12 21c0-6 0-9 0-13"/><path d="M12 13c-4 0-7-3-7-8 4 0 7 3 7 8z"/><path d="M12 11c3.5 0 6-2.6 6-7-3.5 0-6 2.6-6 7z"/></svg>'
ORN = f'<div class="orn">{LEAF}</div>'
IG_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'
PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.6"/></svg>'
CAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="5" width="18" height="16" rx="4"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>'
MIC = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v4M8 22h8"/></svg>'
TV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><rect x="2" y="5" width="20" height="13" rx="3"/><path d="M8 22h8M12 18v4"/></svg>'
GLASS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M7 3h10l-1 7a4 4 0 0 1-8 0L7 3zM12 14v7M8 21h8"/></svg>'
QR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="3" y="3" width="7" height="7" rx="2"/><rect x="14" y="3" width="7" height="7" rx="2"/><rect x="3" y="14" width="7" height="7" rx="2"/><path d="M14 14h3v3M21 14v7h-4M14 18v3"/></svg>'
MENU_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'

SCHEMA = {
  "@context": "https://schema.org", "@type": "Restaurant", "name": "The Green Gastrobar",
  "description": "Gastrobar em São Luís com gastronomia autoral, drinks especiais, almoço executivo e happy hour.",
  "servesCuisine": ["Gastronomia autoral", "Petiscos", "Drinks"],
  "address": {"@type": "PostalAddress", "streetAddress": "Av. Vale do Pimenta, 3", "addressLocality": "São Luís",
              "addressRegion": "MA", "addressCountry": "BR", "description": "Olho D’Água, ao lado do Viciu"},
  "image": SITE + "/img/bar.jpg", "url": SITE, "sameAs": [IG], "menu": SITE + "/cardapio", "acceptsReservations": True,
  "openingHoursSpecification": [
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Wednesday","Thursday","Friday","Saturday","Sunday"], "opens": "11:00", "closes": "15:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Wednesday","Thursday"], "opens": "17:00", "closes": "23:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Friday","Saturday"], "opens": "17:00", "closes": "23:59"}]
}

def layout(path, title, desc, body, active='', inner=False, img='/img/bar.jpg'):
    nav = [('/', 'Início', 'inicio'), ('/cardapio', 'Cardápio', 'cardapio'), ('/#happy-hour', 'Happy Hour', 'hh'),
           ('/blog', 'Blog', 'blog'), ('/#visite', 'Visite', 'visite')]
    links = ''.join(f'<a href="{h}"{" class=on" if k==active else ""}>{t}</a>' for h, t, k in nav)
    dlinks = ''.join(f'<a href="{h}"{" class=on" if k==active else ""}><i>0{n}</i>{t}</a>' for n, (h, t, k) in enumerate(nav, 1))
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="format-detection" content="telephone=no">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta name="theme-color" content="#0B1611">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}{img}"><meta property="og:url" content="{SITE}{path}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">{json.dumps(SCHEMA, ensure_ascii=False)}</script>
</head>
<body{' class="inner"' if inner else ''}>
<div class="grain"></div>
<header class="hdr"><div class="wrap">
<a class="brand" href="/" aria-label="The Green — início"><small>THE</small><b>GREEN</b></a>
<nav class="nav">{links}<a class="btn btn-ouro" href="{DM}" target="_blank" rel="noopener">Reservar</a></nav>
<button class="burger" aria-label="Abrir menu" aria-expanded="false">{MENU_SVG}</button>
</div></header>
<div class="drawer" role="dialog" aria-modal="true" aria-label="Menu">
<div class="drawer-top"><a class="brand" href="/"><small>THE</small><b>GREEN</b></a><button class="close" aria-label="Fechar menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>
<nav class="dnav">{dlinks}</nav>
<a class="btn btn-ouro dcta" href="{DM}" target="_blank" rel="noopener">Reservar mesa</a>
<div class="dinfo"><p><span>Almoço</span>Qua a dom · 11h às 15h</p><p><span>Noite</span>Qua a dom · a partir das 17h</p><p><span>Endereço</span>Av. Vale do Pimenta, 3 · Olho D’Água</p></div>
<div class="soc"><a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{IG_SVG}</a><a href="{MAPS}" target="_blank" rel="noopener" aria-label="Como chegar">{PIN}</a></div>
</div>
<main>
{body}
</main>
<footer><div class="wrap">
<div class="ft">
<div><a class="brand" href="/" style="align-items:flex-start"><small style="margin-left:0">THE</small><b style="margin-left:0">GREEN</b></a>
<p style="margin-top:18px;max-width:34ch">Gastrobar em São Luís. Gastronomia autoral, drinks especiais e um jardim para viver o fim de tarde.</p>
<div class="soc"><a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{IG_SVG}</a><a href="{MAPS}" target="_blank" rel="noopener" aria-label="Como chegar">{PIN}</a></div></div>
<div><h5>Navegue</h5><ul><li><a href="/">Início</a></li><li><a href="/cardapio">Cardápio</a></li><li><a href="/#happy-hour">Happy hour</a></li><li><a href="/blog">Blog</a></li></ul></div>
<div><h5>Horários</h5><ul><li><p>Almoço · qua a dom · 11h–15h</p></li><li><p>Qua e qui · a partir das 17h</p></li><li><p>Sex e sáb · até 00h</p></li><li><p>Domingo · a partir das 17h</p></li></ul></div>
<div><h5>Endereço</h5><p>Av. Vale do Pimenta, 3<br>Olho D’Água · ao lado do Viciu<br>São Luís – MA</p><p style="margin-top:12px"><a href="{MAPS}" target="_blank" rel="noopener">Como chegar →</a></p></div>
</div>
<div class="legal"><span>© <span id="ano">2026</span> The Green Gastrobar · Beba com moderação. Venda de bebidas alcoólicas proibida para menores de 18 anos.</span>
<span>Desenvolvido por <a href="https://nexusup.company" target="_blank" rel="noopener">NexusUp Company</a> · NexusUp.company</span></div>
</div></footer>
<a class="float" href="{DM}" target="_blank" rel="noopener" aria-label="Fale com a gente no Instagram">{IG_SVG}</a>
<script src="/assets/main.js" defer></script>
</body></html>'''

# ---------------- INÍCIO ----------------
AGENDA = [
  ('Quarta-feira', 'Noite do Vinho', '17h às 21h', 'Vinho tinto ou branco à vontade', 'R$ 67,90', 'por pessoa', 'hh-vinho.jpg'),
  ('Quinta-feira', 'Chopp em Dobro', '17h às 20h', '2 chopps pelo preço de 1', 'R$ 15 · R$ 18', '350 ml · 500 ml', 'hh-chopp.jpg'),
  ('Sexta-feira', 'Caipirinha Dobrada', '17h às 20h', '2 caipirinhas pelo preço de uma', 'R$ 22,00', 'o par', 'hh-caipirinha.jpg'),
  ('Sábado', 'Festival do Clericot', '17h às 21h', 'Clericot à vontade', 'R$ 79,90', 'por pessoa', 'hh-clericot.jpg'),
  ('Domingo', 'Chopp em Dobro', '17h às 20h', '2 chopps pelo preço de 1', 'R$ 15 · R$ 18', '350 ml · 500 ml', 'hh-chopp2.jpg'),
]
def agenda_html():
    out = []
    for i, (d, n, h, s, p, ps, im) in enumerate(AGENDA):
        out.append(f'<article class="dia rv d{i%4}"><div class="im"><img src="/img/{im}" alt="{n} no The Green" loading="lazy"></div>'
                   f'<div class="tx"><span class="d">{d}</span><h4>{n}</h4><span class="h">{h} · {s}</span>'
                   f'<span class="p">{p} <small>{ps}</small></span></div></article>')
    return ''.join(out)

POSTS = [
  ('happy-hour-em-sao-luis', 'Happy hour em São Luís: a semana inteira no The Green',
   'Vinho à vontade na quarta, chopp em dobro, caipirinha dobrada e o festival do clericot. O roteiro de cada fim de tarde.',
   'hh-caipirinha.jpg', 'Happy hour'),
  ('clericot-o-ritual-de-sabado', 'Clericot: por que ele virou o ritual de sábado',
   'Vinho, frutas frescas e gelo. A história do drink que pede mesa cheia e conversa sem pressa.',
   'hh-clericot.jpg', 'Drinks'),
  ('almoco-executivo-no-olho-dagua', 'Almoço executivo no Olho D’Água, de quarta a domingo',
   'Pratos autorais servidos das 11h às 15h para quem quer comer bem sem perder o ritmo do dia.',
   'almoco.jpg', 'Gastronomia'),
]
def posts_html(n=3):
    return ''.join(f'<a class="post rv d{i}" href="/blog/{s}"><div class="im"><img src="/img/{im}" alt="{t}" loading="lazy"></div>'
                   f'<div class="tx"><span class="lbl">{c}</span><h3>{t}</h3><p>{e}</p><span class="more">Ler artigo →</span></div></a>'
                   for i, (s, t, e, im, c) in enumerate(POSTS[:n]))

HOME = f'''
<section class="hero" style="padding:0">
<div class="hero-bg" role="img" aria-label="Bar do The Green entre árvores e jardim vertical"></div>
<div class="hero-in wrap">
<p class="eyebrow rv">Gastrobar · São Luís</p>
<div style="margin-top:26px" class="rv d1"><div class="the">THE</div><h1>GREEN</h1></div>
{ORN}
<p class="tag rv d2">Seu happy hour merece o melhor lugar.</p>
<p class="sub rv d3">Gastronomia autoral · Drinks especiais · Almoço executivo</p>
<div class="hero-ctas rv d4"><a class="btn btn-ouro" href="{DM}" target="_blank" rel="noopener">Reservar mesa</a><a class="btn btn-line" href="/cardapio">Ver cardápio</a></div>
</div>
</section>

<div class="strip"><div class="wrap">
<div><b>Quarta a domingo</b><span>Abertos</span></div>
<div><b>11h às 15h</b><span>Almoço executivo</span></div>
<div><b>A partir das 17h</b><span>Happy hour</span></div>
<div><b>Olho D’Água</b><span>Ao lado do Viciu</span></div>
</div></div>

<section id="sobre"><div class="wrap split">
<div class="stack rv"><div class="frame"><div class="photo photo-tall"><img src="/img/bar.jpg" alt="Balcão do The Green iluminado sob as árvores" loading="lazy"></div></div>
<div class="photo mini"><img src="/img/drink.jpg" alt="Drink sendo servido no balcão" loading="lazy"></div></div>
<div class="sobre rv d1">
<p class="eyebrow">A casa</p>
<h2 style="margin-top:16px">Um jardim no meio da cidade, <em>feito para desacelerar.</em></h2>
<div class="orn left">{LEAF}</div>
<p class="lead">O The Green nasceu para ser o novo endereço do fim de tarde em São Luís. Teto de vidro, árvores que atravessam o salão e um bar de madeira iluminado que acende a noite.</p>
<p class="lead">Na cozinha, gastronomia autoral. No balcão, drinks especiais e uma carta pensada para brindar. Do almoço executivo ao último chopp, cada detalhe foi desenhado para você ficar.</p>
<div class="sig"><div><b>Autoral</b><span>Cozinha da casa</span></div><div><b>Especiais</b><span>Drinks e vinhos</span></div><div><b>Ao vivo</b><span>Música e telão</span></div></div>
</div>
</div></section>

<section class="bg-2"><div class="wrap">
<div class="sec-head center rv"><p class="eyebrow">Experiências</p><h2 style="margin-top:14px">Um lugar para <em>cada momento</em></h2>{ORN}</div>
<div class="exps">
<article class="exp rv"><img src="/img/almoco.jpg" alt="Prato do almoço executivo" loading="lazy"><div class="exp-in"><span class="lbl">Qua a dom · 11h–15h</span><h3>Almoço executivo</h3><p>Menu executivo exclusivo para o seu almoço, com pratos da casa.</p></div></article>
<article class="exp rv d1"><img src="/img/hh-caipirinha.jpg" alt="Caipirinhas do happy hour" loading="lazy"><div class="exp-in"><span class="lbl">Qua a dom · a partir das 17h</span><h3>Happy hour</h3><p>Uma promoção para cada dia: vinho, chopp, caipirinha e clericot.</p></div></article>
<article class="exp txt rv d2"><div class="exp-in"><div class="ico">{MIC}</div><span class="lbl">Couvert artístico</span><h3>Música ao vivo</h3><p>Noites com som ao vivo para acompanhar o jantar e os drinks.</p></div></article>
<article class="exp rv d3"><img src="/img/salao-telao-h.jpg" alt="Salão do The Green cheio em dia de jogo no telão" loading="lazy"><div class="exp-in"><span class="lbl">Eventos</span><h3>Jogos no telão</h3><p>Os grandes jogos transmitidos no telão, com promoção de drinks.</p></div></article>
</div></div></section>

<section id="happy-hour"><div class="wrap">
<div class="sec-head center rv"><p class="eyebrow">Agenda da semana</p><h2 style="margin-top:14px">Happy <em>hour</em></h2>{ORN}<p class="lead">Cada dia tem o seu motivo para brindar. Chegue a partir das 17h.</p></div>
<div class="agenda">{agenda_html()}</div>
</div></section>

<section class="quote"><div class="wrap rv">
<p class="eyebrow">The Green</p>
<blockquote style="margin-top:22px">“Esperando por você para viver uma experiência única.”</blockquote>
{ORN}
</div></section>

<section><div class="wrap">
<div class="sec-head split rv" style="align-items:end"><div><p class="eyebrow">Da cozinha</p><h2 style="margin-top:14px">Sabores <em>autorais</em></h2></div>
<p class="lead">Pratos preparados na casa, para dividir na mesa ou fazer do almoço um momento à parte.</p></div>
<div class="dest">
<article class="card rv"><div class="im"><img src="/img/salada-vivaldi.jpg" alt="Salada Vivaldi" loading="lazy"></div><div class="tx"><span class="lbl">Pratos principais</span><h3>Salada Vivaldi</h3><p>Tiras de filé mignon grelhado, rúcula, alface roxa, tomate-cereja e lascas de parmesão, finalizada com redução de balsâmico.</p></div></article>
<article class="card rv d1"><div class="im"><img src="/img/ceviche-h.jpg" alt="Ceviche servido com torradas" loading="lazy"></div><div class="tx"><span class="lbl">Para começar</span><h3>Ceviche</h3><p>Peixe marinado no limão com cebola roxa, pimentões e coentro, servido com torradas.</p></div></article>
<article class="card rv d2"><div class="im"><img src="/img/camarao-pesto-h.jpg" alt="Espaguete ao pesto com camarões" loading="lazy"></div><div class="tx"><span class="lbl">Pratos principais</span><h3>Camarões ao pesto</h3><p>Espaguete envolvido em pesto de manjericão, finalizado com camarões grelhados.</p></div></article>
<article class="card rv d3"><div class="im"><img src="/img/drink-hortela-h.jpg" alt="Drink da casa com hortelã" loading="lazy"></div><div class="tx"><span class="lbl">Bar</span><h3>Drinks especiais</h3><p>Clássicos bem feitos e criações da casa, preparados no balcão sob as árvores.</p></div></article>
</div>
<div class="center rv" style="margin-top:50px"><a class="btn btn-line" href="/cardapio">Cardápio completo</a></div>
</div></section>

<section class="bg-2"><div class="wrap">
<div class="sec-head center rv"><p class="eyebrow">Galeria</p><h2 style="margin-top:14px">Viva o <em>The Green</em></h2>{ORN}</div>
<div class="gal">
<figure class="g1 rv"><img src="/img/salao-telao.jpg" alt="Salão cheio sob as árvores em dia de jogo" loading="lazy"></figure>
<figure class="rv d1"><img src="/img/ceviche-h.jpg" alt="Ceviche com torradas" loading="lazy"></figure>
<figure class="g2 rv d2"><img src="/img/drink-hortela.jpg" alt="Drink com hortelã no balcão" loading="lazy"></figure>
<figure class="rv d1"><img src="/img/camarao-pesto-h.jpg" alt="Camarões ao pesto" loading="lazy"></figure>
<figure class="g3 rv d2"><img src="/img/bar-wide.jpg" alt="Bar do The Green entre árvores" loading="lazy"></figure>
<figure class="rv d1"><img src="/img/almoco.jpg" alt="Prato do almoço executivo" loading="lazy"></figure>
<figure class="rv d2"><img src="/img/drink.jpg" alt="Drink sendo servido no balcão" loading="lazy"></figure>
</div></div></section>

<section><div class="wrap split rv">
<div class="frame"><div class="photo photo-tall"><img src="/img/ambiente.jpg" alt="Cliente no balcão do The Green com drink" loading="lazy"></div></div>
<div><p class="eyebrow">Reservas e eventos</p><h2 style="margin-top:14px">Aniversários, encontros e <em>noites para lembrar</em></h2>
<div class="orn left">{LEAF}</div>
<p class="lead">Reserve sua mesa ou converse com a nossa equipe para celebrar com a gente. O atendimento é feito pelo Instagram.</p>
<div class="hero-ctas" style="justify-content:flex-start"><a class="btn btn-ouro" href="{DM}" target="_blank" rel="noopener">Falar com o The Green</a></div></div>
</div></section>

<section id="visite"><div class="wrap">
<div class="sec-head center rv"><p class="eyebrow">Visite</p><h2 style="margin-top:14px">Horários e <em>localização</em></h2>{ORN}</div>
<div class="info-grid">
<div class="box rv"><h3 style="margin-bottom:12px">Horário de funcionamento</h3>
<div class="hr"><span>Almoço · qua a dom</span><b>11h às 15h</b></div>
<div class="hr"><span>Quarta e quinta</span><b>17h às 23h</b></div>
<div class="hr"><span>Sexta e sábado</span><b>17h às 00h</b></div>
<div class="hr"><span>Domingo</span><b>a partir das 17h</b></div>
<div class="hr"><span>Segunda e terça</span><b>Fechado</b></div></div>
<div class="box rv d1"><h3>Onde estamos</h3>
<div class="addr">{PIN}<p class="lead" style="font-size:1.05rem">Av. Vale do Pimenta, 3 – Olho D’Água<br>Ao lado do Viciu · São Luís – MA</p></div>
<div class="map"><iframe title="Mapa do The Green" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Av.+Vale+do+Pimenta,+3,+Olho+d%27%C3%81gua,+S%C3%A3o+Lu%C3%ADs+-+MA&output=embed"></iframe></div>
<div style="margin-top:22px"><a class="btn btn-line" href="{MAPS}" target="_blank" rel="noopener">Como chegar</a></div></div>
</div></div></section>

<section class="bg-2"><div class="wrap">
<div class="sec-head split rv" style="align-items:end"><div><p class="eyebrow">Blog</p><h2 style="margin-top:14px">Histórias do <em>The Green</em></h2></div>
<p class="lead">Drinks, gastronomia e o melhor de São Luís para aproveitar o fim de tarde.</p></div>
<div class="posts">{posts_html()}</div>
</div></section>

<section class="cta"><div class="wrap rv">
<p class="eyebrow">Sua mesa está esperando</p><h2 style="margin-top:14px">Hoje é dia de <em>The Green</em></h2>{ORN}
<div class="btns"><a class="btn btn-ouro" href="{DM}" target="_blank" rel="noopener">Reservar mesa</a><a class="btn btn-line" href="{IG}" target="_blank" rel="noopener">@thegreen.gastrobar</a></div>
</div></section>
'''

# ---------------- CARDÁPIO ----------------
def item(n, d, p='', tag=''):
    pr = f'<span class="dots"></span><span class="pr">{p}</span>' if p else ''
    tg = f'<span class="tag">{tag}</span>' if tag else ''
    return f'<div class="it"><div class="row"><h4>{n}</h4>{pr}</div><p>{d}</p>{tg}</div>'

MENU_SECS = [
  ('almoco', 'Almoço executivo', 'Quarta a domingo · 11h às 15h', 'almoco.jpg',
   'Uma nova experiência chega ao The Green: menu executivo exclusivo para o seu almoço, com pratos da casa preparados na hora.',
   [item('Peixe grelhado com risoto', 'Filé de peixe dourado na chapa, risoto cremoso com raspas de limão e brócolis.', '', 'Menu executivo'),
    item('Salada Vivaldi', 'Tiras de filé mignon grelhado, rúcula, alface roxa, tomate-cereja e lascas de parmesão. Finalizada com redução de balsâmico.', '', 'Também no jantar')]),
  ('pratos', 'Pratos principais', 'Gastronomia autoral', 'camarao-pesto-h.jpg',
   'Receitas autorais para jantar com calma, dividir na mesa e acompanhar a carta de vinhos e drinks.',
   [item('Ceviche', 'Peixe marinado no limão com cebola roxa, pimentões e coentro, servido com torradas.', '', 'Para começar'),
    item('Camarões ao pesto', 'Espaguete envolvido em pesto de manjericão, finalizado com camarões grelhados.'),
    item('Salada Vivaldi', 'Tiras de filé mignon grelhado, rúcula, alface roxa, tomate-cereja e lascas de parmesão. Finalizada com redução de balsâmico.', '', 'Assinatura da casa')]),
  ('happy', 'Happy hour', 'Quarta a domingo · a partir das 17h', 'hh-caipirinha.jpg',
   'Uma promoção para cada dia da semana. Valores válidos nos horários indicados.',
   [item('Noite do Vinho', 'Quarta-feira, das 17h às 21h. Vinho tinto ou branco à vontade, por pessoa.', 'R$ 67,90'),
    item('Chopp em Dobro · 350 ml', 'Quinta e domingo, das 17h às 20h. Dois chopps pelo preço de um.', 'R$ 15,00'),
    item('Chopp em Dobro · 500 ml', 'Quinta e domingo, das 17h às 20h. Dois chopps pelo preço de um.', 'R$ 18,00'),
    item('Caipirinha Dobrada', 'Sexta-feira, das 17h às 20h. Duas caipirinhas pelo preço de uma.', 'R$ 22,00'),
    item('Festival do Clericot', 'Sábado, das 17h às 21h. Clericot à vontade, por pessoa.', 'R$ 79,90')]),
  ('bar', 'Bar e drinks', 'Drinks especiais', 'drink-hortela-h.jpg',
   'Clássicos bem executados e criações da casa, servidos no balcão sob as árvores.',
   [item('Caipirinha', 'Limão fresco, açúcar e gelo, batida na hora.', '', 'Clássico'),
    item('Clericot', 'Vinho com frutas frescas picadas e muito gelo. Para dividir.', '', 'Para a mesa'),
    item('Chopp', 'Gelado na medida, em 350 ml ou 500 ml.', ''),
    item('Vinhos', 'Tintos e brancos em taça ou garrafa. Pergunte pela carta da casa.', ''),
    item('Drinks autorais', 'Criações do nosso bar. Peça ao bartender a sugestão da noite.', '', 'Da casa'),
    item('Couvert artístico', 'Cobrado nas noites com música ao vivo.', '')]),
]
SHORT = {'almoco':'Almoço','pratos':'Pratos','happy':'Happy hour','bar':'Drinks'}
TABS = ''.join(f'<button class="tab{" on" if i==0 else ""}" data-go="{s}">{SHORT[s]}</button>' for i, (s, t, *_ ) in enumerate(MENU_SECS))
MENU_BODY = ''.join(f'''<div class="menu-sec" id="{s}">
<div class="menu-head rv"><div><p class="lbl">{sub}</p><h2 style="margin-top:12px">{t}</h2><div class="orn left">{LEAF}</div><p class="lead">{intro}</p></div>
<div class="photo"><img src="/img/{im}" alt="{t} no The Green" loading="lazy"></div></div>
<div class="items rv">{''.join(items)}</div></div>''' for s, t, sub, im, intro, items in MENU_SECS)

CARDAPIO = f'''
<section class="page-hero" style="--img:url(/img/hh-clericot.jpg)"><div class="wrap">
<p class="eyebrow rv">The Green Gastrobar</p><h1 class="rv d1" style="margin-top:16px">Cardápio</h1>{ORN}
<p class="lead rv d2" style="margin:0 auto">Gastronomia autoral, almoço executivo, happy hour e drinks especiais.</p>
</div></section>
<section style="padding-top:20px"><div class="wrap">
<div class="tabs">{TABS}</div>
{MENU_BODY}
<div class="note rv">{QR}<span>Os valores e itens podem variar conforme a estação. Na casa, o cardápio completo e atualizado fica no QR Code da sua mesa. Dúvidas ou restrições alimentares? Fale com a nossa equipe.</span></div>
</div></section>
<section class="cta"><div class="wrap rv"><p class="eyebrow">Reservas</p><h2 style="margin-top:14px">Garanta a sua <em>mesa</em></h2>{ORN}
<div class="btns"><a class="btn btn-ouro" href="{DM}" target="_blank" rel="noopener">Reservar pelo Instagram</a></div></div></section>
'''

# ---------------- BLOG ----------------
BLOG = f'''
<section class="page-hero" style="--img:url(/img/bar-wide.jpg)"><div class="wrap">
<p class="eyebrow rv">Blog</p><h1 class="rv d1" style="margin-top:16px">Histórias do <em>The Green</em></h1>{ORN}
<p class="lead rv d2" style="margin:0 auto">Drinks, gastronomia e roteiros para aproveitar São Luís no fim de tarde.</p>
</div></section>
<section style="padding-top:30px"><div class="wrap"><div class="posts">{posts_html()}</div></div></section>
'''

ARTICLES = {
'happy-hour-em-sao-luis': '''
<p>O fim de tarde em São Luís tem um jeito próprio: o calor dá uma trégua, o céu muda de cor e a vontade de encontrar os amigos aparece. Foi pensando nesse momento que o The Green montou uma agenda de happy hour com um motivo diferente para cada dia da semana.</p>
<h2>Quarta: Noite do Vinho</h2>
<p>Das 17h às 21h, vinho tinto ou branco à vontade por R$ 67,90 por pessoa. É a noite certa para quem quer começar a semana devagar, com conversa longa e taça sempre cheia.</p>
<h2>Quinta e domingo: Chopp em Dobro</h2>
<p>Das 17h às 20h, dois chopps pelo preço de um: R$ 15 no de 350 ml e R$ 18 no de 500 ml. A quinta já tem cara de sexta, e o domingo fecha o fim de semana em boa companhia.</p>
<h2>Sexta: Caipirinha Dobrada</h2>
<p>Das 17h às 20h, duas caipirinhas por R$ 22. O clássico brasileiro, feito com limão fresco, para abrir o fim de semana do jeito certo.</p>
<h2>Sábado: Festival do Clericot</h2>
<p>Das 17h às 21h, clericot à vontade por R$ 79,90 por pessoa. Frutas, vinho e gelo em uma jarra que pede mesa cheia.</p>
<h2>Dicas para aproveitar</h2>
<ul><li><strong>Chegue cedo:</strong> as promoções valem nos horários indicados.</li><li><strong>Reserve em grupo:</strong> para aniversários e encontros, fale com a equipe pelo Instagram.</li><li><strong>Fique para o jantar:</strong> a cozinha autoral acompanha bem a noite.</li></ul>
''',
'clericot-o-ritual-de-sabado': '''
<p>Pouca coisa combina tanto com uma mesa de amigos quanto uma jarra de clericot. Leve, gelado e colorido, ele é daqueles drinks que se servem devagar e rendem boas horas de conversa.</p>
<h2>De onde vem o clericot</h2>
<p>O clericot é um primo próximo da sangria espanhola e muito popular na Argentina e no Uruguai. A ideia é simples: vinho, frutas frescas picadas, um toque doce e bastante gelo. Enquanto a jarra descansa na mesa, as frutas liberam aroma e o vinho ganha frescor.</p>
<h2>Por que ele funciona no calor de São Luís</h2>
<p>Por ser servido bem gelado e com frutas, o clericot é refrescante sem ser pesado. É uma ótima porta de entrada para quem ainda está descobrindo o vinho e uma pausa leve para quem já é da casa.</p>
<h2>O Festival do Clericot</h2>
<p>Todo sábado, das 17h às 21h, o The Green serve clericot à vontade por R$ 79,90 por pessoa. Basta reunir a turma, escolher uma mesa sob as árvores e deixar a jarra circular.</p>
<ul><li><strong>Combine com:</strong> petiscos e pratos leves da cozinha.</li><li><strong>Melhor horário:</strong> o pôr do sol, quando o jardim acende.</li></ul>
''',
'almoco-executivo-no-olho-dagua': '''
<p>Almoçar bem no meio da semana não precisa ser complicado. Desde que abriu as portas para o almoço, o The Green passou a servir um menu executivo exclusivo de quarta a domingo, das 11h às 15h, no Olho D’Água.</p>
<h2>O que esperar</h2>
<p>Pratos da cozinha autoral da casa, montados com cuidado e servidos no mesmo ambiente verde que faz o sucesso das noites: teto de vidro, árvores e luz natural. Um dos destaques é o peixe dourado na chapa com risoto cremoso e brócolis.</p>
<h2>Para quem é</h2>
<ul><li><strong>Almoços de trabalho:</strong> ambiente tranquilo para conversar e fechar negócios.</li><li><strong>Pausa da semana:</strong> um respiro no meio do dia, perto de casa ou do escritório.</li><li><strong>Fim de semana:</strong> almoço com a família no sábado e no domingo.</li></ul>
<h2>Como chegar</h2>
<p>O The Green fica na Av. Vale do Pimenta, 3, no Olho D’Água, ao lado do Viciu. Para reservas e grupos, fale com a equipe pelo Instagram @thegreen.gastrobar.</p>
''',
}

def article_page(slug, title, exc, img, cat):
    body = f'''<section class="page-hero" style="--img:url(/img/{img});padding-bottom:30px"><div class="wrap">
<a class="back" href="/blog">← Voltar ao blog</a><p class="eyebrow">{cat}</p><h1 style="margin-top:16px;font-size:clamp(2.6rem,6vw,4.6rem);max-width:18ch;margin-inline:auto">{title}</h1>{ORN}
<p class="meta">The Green Gastrobar · São Luís</p></div></section>
<section style="padding-top:10px"><div class="wrap"><article class="article">
<div class="cover"><img src="/img/{img}" alt="{title}"></div>
<p class="lead" style="font-size:1.25rem;font-family:var(--serif);font-style:italic;color:var(--ouro2)">{exc}</p>
{ARTICLES[slug]}
<div class="hero-ctas" style="justify-content:flex-start;margin-top:40px"><a class="btn btn-ouro" href="{DM}" target="_blank" rel="noopener">Reservar mesa</a><a class="btn btn-line" href="/cardapio">Ver cardápio</a></div>
</article></div></section>
<section class="bg-2"><div class="wrap"><div class="sec-head center"><p class="eyebrow">Continue lendo</p><h2 style="margin-top:14px">Mais do <em>blog</em></h2></div>
<div class="posts">{posts_html()}</div></div></section>'''
    return layout(f'/blog/{slug}', f'{title} · The Green Gastrobar', exc, body, 'blog', True, f'/img/{img}')

def write(rel, html):
    p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(html)

write('index.html', layout('/', 'The Green Gastrobar · Gastronomia autoral e drinks em São Luís',
      'Gastrobar no Olho D’Água, São Luís. Gastronomia autoral, drinks especiais, almoço executivo de quarta a domingo e happy hour todos os dias a partir das 17h.', HOME, 'inicio'))
write('cardapio.html', layout('/cardapio', 'Cardápio · The Green Gastrobar', 'Cardápio do The Green: almoço executivo, pratos autorais, happy hour e drinks especiais em São Luís.', CARDAPIO, 'cardapio', True, '/img/salada-vivaldi.jpg'))
write('blog.html', layout('/blog', 'Blog · The Green Gastrobar', 'Histórias, drinks e gastronomia do The Green Gastrobar em São Luís.', BLOG, 'blog', True, '/img/bar-wide.jpg'))
for s, t, e, im, c in POSTS:
    write(f'blog/{s}.html', article_page(s, t, e, im, c))
write('404.html', layout('/404', 'Página não encontrada · The Green', 'Página não encontrada.', f'<section class="page-hero" style="--img:url(/img/bar-wide.jpg);min-height:80vh"><div class="wrap"><p class="eyebrow">Erro 404</p><h1 style="margin-top:16px">Página não <em>encontrada</em></h1>{ORN}<a class="btn btn-ouro" href="/">Voltar ao início</a></div></section>', '', True))
urls = ['/', '/cardapio', '/blog'] + [f'/blog/{s}' for s, *_ in POSTS]
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{SITE}{u}</loc></url>' for u in urls) + '</urlset>')
write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
write('vercel.json', json.dumps({"cleanUrls": True, "trailingSlash": False,
      "headers": [{"source": "/img/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]}]}))
print('ok', urls)
