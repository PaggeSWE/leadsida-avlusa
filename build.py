#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bygger avlusa.se till ./dist"""
import os, json, shutil, html
from content import ICONS, PESTS, PROPERTY, URGENCY, FAQ, LOCAL

SITE = "https://avlusa.se"
BRAND = "Avlusa"
CONTACT = "info@avlusa.se"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src")
e = html.escape
P = {p["slug"]: p for p in PESTS}

def ico(slug, cls="ico", label=None):
    a = f' role="img" aria-label="{e(label)}"' if label else ' aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="0 0 48 48"{a}>{ICONS[slug]}</svg>'

LOGO_LIGHT = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 2.5l11.7 6.75v13.5L16 29.5 4.3 22.75V9.25z" fill="#FBF8F2"/><path d="M10 17.5l6-5.2 6 5.2" fill="none" stroke="#123B2E" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="16" cy="21" r="1.7" fill="#B8501C"/></svg>'
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 2.5l11.7 6.75v13.5L16 29.5 4.3 22.75V9.25z" fill="#123B2E"/><path d="M10 17.5l6-5.2 6 5.2" fill="none" stroke="#FBF8F2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="16" cy="21" r="1.7" fill="#E7A56F"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9.2"/><path d="M8 12.3l2.7 2.7L16 9.6"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
INFO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M12 3l7.5 2.7v5.6c0 4.8-3.2 8.3-7.5 9.7-4.3-1.4-7.5-4.9-7.5-9.7V5.7z"/><path d="M9 12l2.2 2.2L15.5 10"/></svg>'

NAV = [("/#tjanster","Skadedjur"),("/#sa-fungerar-det","Så fungerar det"),("/kunskapsbank/","Kunskapsbank"),("/om-avlusa/","Om Avlusa")]

def head(title, desc, path, ld=None, noindex=False):
    ldj = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    rob = '<meta name="robots" content="noindex">' if noindex else ''
    return f'''<!DOCTYPE html>
<html lang="sv" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
{rob}
<meta name="theme-color" content="#123B2E">
<meta property="og:type" content="website">
<meta property="og:locale" content="sv_SE">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v=1">
{ldj}
</head>
<body>
<a class="skip" href="#main">Hoppa till innehållet</a>
<header class="site-header">
 <nav class="wrap nav" aria-label="Huvudmeny">
  <a class="brand" href="/" aria-label="{BRAND} – till startsidan">{LOGO}<span>{BRAND}</span></a>
  <ul class="nav-links" id="nav-links">{"".join(f'<li><a href="{h}"{" aria-current=page" if h==path else ""}>{t}</a></li>' for h,t in NAV)}</ul>
  <div class="nav-cta">
   <a class="btn btn-primary" href="{"#forfragan" if path=="/" else "/#forfragan"}">Skicka förfrågan</a>
   <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav-links" aria-label="Meny"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
 </nav>
</header>
<main id="main">'''

def foot(cta_href="#forfragan"):
    pests = "".join(f'<li><a href="/kunskapsbank/{p["slug"]}/">{p["name"]}</a></li>' for p in PESTS[:6])
    locs = "".join(f'<li><a href="/{l["slug"]}/">{l["h1"]}</a></li>' for l in LOCAL)
    return f'''</main>
<footer class="site-footer">
 <div class="wrap">
  <div class="f-grid">
   <div class="f-brand"><a class="brand" href="/">{LOGO_LIGHT}<span>{BRAND}</span></a><p>{BRAND} är en förmedlingstjänst som hjälper dig att komma i kontakt med saneringsföretag. Vi utför inte själva sanering eller skadedjursbekämpning.</p><p><a href="mailto:{CONTACT}">{CONTACT}</a></p></div>
   <div><h3>Skadedjur</h3><ul>{pests}<li><a href="/kunskapsbank/">Alla skadedjur</a></li></ul></div>
   <div><h3>Hjälp nära dig</h3><ul>{locs}</ul></div>
   <div><h3>Avlusa</h3><ul><li><a href="/om-avlusa/">Om tjänsten</a></li><li><a href="/om-avlusa/#for-foretag">För saneringsföretag</a></li><li><a href="/integritet/">Integritetspolicy</a></li><li><a href="/kunskapsbank/">Kunskapsbank</a></li></ul></div>
  </div>
  <div class="f-bottom"><span>© 2026 {BRAND}</span><span>Inga cookies för spårning används på den här webbplatsen.</span></div>
 </div>
</footer>
<div class="m-cta"><a class="btn btn-primary" href="{cta_href}">Skicka förfrågan {ARROW}</a></div>
<script src="/assets/site.js?v=1" defer></script>
</body>
</html>'''

def lead_form(pest=None, compact=False, heading="Beskriv ditt problem"):
    tiles = "".join(
        f'<div class="tile"><input type="radio" name="skadedjur" id="sd-{p["slug"]}" value="{p["slug"]}" data-label="{e(p["name"])}" required>'
        f'<label for="sd-{p["slug"]}">{ico(p["slug"],"")}{p["name"]}</label></div>' for p in PESTS)
    props = "".join(
        f'<div class="tile"><input type="radio" name="fastighet" id="fa-{i}" value="{e(v)}"><label for="fa-{i}"><span class="radio-dot"></span>{e(v)}</label></div>'
        for i, v in enumerate(PROPERTY))
    urg = "".join(
        f'<div class="tile"><input type="radio" name="akut" id="ak-{k}" value="{k}"><label for="ak-{k}"><span class="radio-dot"></span><span>{t}<small>{s}</small></span></label></div>'
        for k, t, s in URGENCY)
    dp = f' data-pest="{pest}"' if pest else ""
    return f'''<div class="lead-card" id="forfragan">
 <div class="lead-head"><h2>{heading}</h2><p>Kostnadsfritt och utan förpliktelser. Tar cirka två minuter.</p></div>
 <div class="progress" aria-hidden="true"><div class="progress-bar"><span></span></div><div class="progress-label">Steg 1 av 5</div></div>
 <form class="lead-form" id="lead" novalidate{dp}>
  <div class="hp" aria-hidden="true"><label for="f-web">Lämna tomt</label><input id="f-web" name="webbplats" tabindex="-1" autocomplete="off"></div>
  <fieldset class="step"><legend>Vilket skadedjur gäller det?</legend><p class="hint">Välj det som stämmer bäst. Är du osäker väljer du Övriga skadedjur.</p><div class="tiles">{tiles}</div></fieldset>
  <fieldset class="step" hidden><legend>Vilken typ av fastighet?</legend><p class="hint">Det hjälper oss att hitta företag som tar den här typen av uppdrag.</p><div class="tiles cols-1">{props}</div></fieldset>
  <fieldset class="step" hidden><legend>Hur akut är problemet?</legend><p class="hint">Välj det som stämmer bäst för dig.</p><div class="tiles cols-1">{urg}</div></fieldset>
  <fieldset class="step" hidden><legend>Var och vad?</legend><p class="hint">Beskriv vad du har sett. Bilder gör det lättare att bedöma problemet.</p>
   <div class="field"><label for="f-postnr">Postnummer</label><input id="f-postnr" name="postnummer" inputmode="numeric" autocomplete="postal-code" maxlength="6" placeholder="t.ex. 123 45" aria-describedby="f-postnr-err"><p class="field-error" id="f-postnr-err" role="alert"></p></div>
   <div class="field"><label for="f-besk">Beskrivning <span class="opt">(valfritt)</span></label><textarea id="f-besk" name="meddelande" maxlength="2000" placeholder="Var i bostaden, hur länge och vad du har sett."></textarea></div>
   <div class="field"><label class="upload" for="f-bilder"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="1.5"/><circle cx="9" cy="10.5" r="1.8"/><path d="M21 16l-5-5-8 8"/></svg><span><strong>Bifoga bilder <span class="opt">(valfritt)</span></strong><span>Upp till 3 bilder. De förminskas innan de skickas.</span></span><input type="file" id="f-bilder" accept="image/*" multiple></label><div class="thumbs"></div></div>
  </fieldset>
  <fieldset class="step" hidden><legend>Hur når företaget dig?</legend><p class="hint">Fyll i telefon, e-post eller båda.</p>
   <div class="field"><label for="f-namn">Namn</label><input id="f-namn" name="namn" autocomplete="name" aria-describedby="f-namn-err"><p class="field-error" id="f-namn-err" role="alert"></p></div>
   <div class="row2">
    <div class="field"><label for="f-tel">Telefon</label><input id="f-tel" name="telefon" type="tel" inputmode="tel" autocomplete="tel" aria-describedby="f-tel-err"><p class="field-error" id="f-tel-err" role="alert"></p></div>
    <div class="field"><label for="f-epost">E-post</label><input id="f-epost" name="epost" type="email" autocomplete="email" aria-describedby="f-epost-err"><p class="field-error" id="f-epost-err" role="alert"></p></div>
   </div>
   <label class="consent" for="f-consent"><input type="checkbox" id="f-consent" name="samtycke" value="ja"><span>Jag godkänner att Avlusa förmedlar min förfrågan och mina kontaktuppgifter till saneringsföretag som kan hjälpa mig. <a href="/integritet/" target="_blank" rel="noopener">Så hanterar vi dina uppgifter</a></span></label>
   <div class="info-box">{INFO}<span>Dina uppgifter delas bara med de saneringsföretag som matchas mot din förfrågan och används bara för att de ska kunna kontakta dig om den.</span></div>
  </fieldset>
  <div class="form-nav"><button type="button" class="btn btn-ghost back" data-back hidden>Tillbaka</button><button type="button" class="btn btn-primary" data-next><span>Fortsätt</span>{ARROW}</button></div>
  <p class="form-status" role="status" aria-live="polite"></p>
 </form>
</div>'''

def crumbs(items):
    li = "".join(f'<li><a href="{h}">{e(t)}</a></li>' if h else f'<li aria-current="page">{e(t)}</li>' for h, t in items)
    ld = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":i+1,"name":t,"item":SITE+(h or "")} for i,(h,t) in enumerate(items)]}
    return f'<nav class="crumbs" aria-label="Brödsmulor"><ol>{li}</ol></nav>', ld

def faq_html(items):
    return "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items)

def faq_ld(items):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]}

def write(path, content):
    d = os.path.join(OUT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html") if not path.endswith(".html") else os.path.join(OUT, path.strip("/")), "w") as f:
        f.write(content)

# ---------- Startsida ----------
def home():
    org = {"@context":"https://schema.org","@type":"Organization","name":BRAND,"url":SITE,"email":CONTACT,"logo":SITE+"/assets/favicon.svg",
           "description":"Förmedlingstjänst som kopplar ihop privatpersoner och företag med saneringsföretag inom skadedjursbekämpning."}
    web = {"@context":"https://schema.org","@type":"WebSite","name":BRAND,"url":SITE,"inLanguage":"sv-SE"}
    chips = "".join(f'<a class="chip" href="/kunskapsbank/{s}/">{ico(s,"")}{P[s]["name"]}</a>' for s in ["vaggloss","kackerlackor","rattor-och-moss","getingar"])
    cats = "".join(f'<a class="cat reveal" href="/kunskapsbank/{p["slug"]}/">{ico(p["slug"])}<h3>{p["name"]}</h3><p>{e(p["short"])}</p><span class="arrow">{ARROW}</span></a>' for p in PESTS)
    kb = "".join(f'<a href="/kunskapsbank/{s}/" class="reveal"><div class="kb-art">{ico(s,"")}</div><div class="kb-body"><span>{P[s]["name"]}</span><h3>{e(P[s]["title"])}</h3></div></a>' for s in ["vaggloss","rattor-och-moss","kackerlackor","husbock"])
    local = "".join(f'<a href="/{l["slug"]}/">{l["h1"]}<span>{ARROW_SMALL}</span></a>' for l in LOCAL)
    return head("Avlusa – hitta hjälp med skadedjur och sanering nära dig",
                "Skadedjur hemma? Beskriv ditt problem och få kontakt med professionella saneringsföretag nära dig. Kostnadsfritt och utan förpliktelser.",
                "/", [org, web, faq_ld(FAQ)]) + f'''
<section class="hero">
 <div class="wrap hero-grid">
  <div>
   <p class="eyebrow">Skadedjur och sanering</p>
   <h1>Skadedjur hemma? Vi hjälper dig hitta <em>rätt hjälp.</em></h1>
   <p class="lede">Beskriv ditt problem och få kontakt med professionella saneringsföretag nära dig.</p>
   <p class="assure-m">{CHECK}Kostnadsfritt och utan förpliktelser</p>
   <ul class="assure">
    <li>{CHECK}<span><strong>Kostnadsfritt</strong> att skicka en förfrågan – du bestämmer själv om du vill gå vidare.</span></li>
    <li>{CHECK}<span><strong>Ett formulär</strong> i stället för att ringa runt till flera företag.</span></li>
    <li>{CHECK}<span><strong>Dina uppgifter</strong> går bara till företag som matchas mot din förfrågan.</span></li>
   </ul>
  </div>
  {lead_form()}
 </div>
</section>

<section class="sec sec-tight" id="tjanster" aria-labelledby="h-tjanster">
 <div class="wrap">
  <div class="sec-head"><div><p class="eyebrow">Vad behöver du hjälp med?</p><h2 id="h-tjanster">Välj vad det gäller</h2></div><p>Läs om hur du känner igen skadedjuret, vad du kan göra själv och när det är dags att ta hjälp av ett saneringsföretag.</p></div>
  <div class="cats">{cats}</div>
 </div>
</section>

<section class="sec sec-sand" id="sa-fungerar-det" aria-labelledby="h-steg">
 <div class="wrap">
  <div class="sec-head"><div><p class="eyebrow">Så fungerar det</p><h2 id="h-steg">Tre steg till rätt hjälp</h2></div><p>Du beskriver problemet en gång. Vi ser till att förfrågan når företag som arbetar med just det.</p></div>
  <ol class="steps3">
   <li class="reveal"><h3>Beskriv ditt problem</h3><p>Berätta vilket skadedjur det gäller, vilken typ av bostad eller lokal och hur bråttom det är. Bifoga gärna bilder.</p></li>
   <li class="reveal"><h3>Vi matchar dig</h3><p>Utifrån skadedjur, fastighetstyp och postnummer förmedlar vi förfrågan till relevanta saneringsföretag.</p></li>
   <li class="reveal"><h3>Du blir kontaktad</h3><p>Företagen kontaktar dig direkt. Du jämför, ställer frågor och väljer själv om och vem du vill anlita.</p></li>
  </ol>
 </div>
</section>

<section class="sec sec-forest" aria-labelledby="h-trygg">
 <div class="wrap">
  <div class="sec-head"><div><p class="eyebrow">Tryggt och tydligt</p><h2 id="h-trygg">Därför finns Avlusa</h2></div><p>Den som har skadedjur hemma vill ha hjälp snabbt och vill inte behöva ringa runt. Vi gör det enklare att nå rätt företag.</p></div>
  <div class="trust">
   <div class="reveal"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12h4l2-6 4 12 2-6h4"/></svg><h3>Varför tjänsten finns</h3><p>Det kan vara svårt att veta vilket företag som hanterar vilket problem. Avlusa samlar förfrågan på ett ställe och skickar den till företag som arbetar med just ditt ärende.</p></div>
   <div class="reveal"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="7" cy="7" r="3"/><circle cx="17" cy="17" r="3"/><path d="M10 7h4a3 3 0 013 3v4M14 17h-4a3 3 0 01-3-3v-4"/></svg><h3>Så fungerar matchningen</h3><p>Vi matchar på skadedjur, typ av fastighet, hur akut det är och postnummer. Vi utför inte själva arbetet och har ingen del i avtalet mellan dig och företaget.</p></div>
   <div class="reveal">{INFO}<h3>Dina personuppgifter</h3><p>Vi använder dina uppgifter för att förmedla förfrågan, inget annat. Du kan när som helst be oss radera dem. <a href="/integritet/">Läs integritetspolicyn</a>.</p></div>
  </div>
 </div>
</section>

<section class="sec" aria-labelledby="h-kb">
 <div class="wrap">
  <div class="sec-head"><div><p class="eyebrow">Kunskapsbank</p><h2 id="h-kb">Förstå problemet innan du agerar</h2></div><p>Identifiering, förebyggande åtgärder och råd om när det är dags att anlita en fackman. <a href="/kunskapsbank/">Se hela kunskapsbanken</a></p></div>
  <div class="kb">{kb}</div>
 </div>
</section>

<section class="sec sec-tight sec-sand" aria-labelledby="h-lokal">
 <div class="wrap">
  <div class="sec-head"><div><p class="eyebrow">Hjälp nära dig</p><h2 id="h-lokal">Skadedjursbekämpning på din ort</h2></div><p>Information och förfrågan för några av Sveriges största städer. Tjänsten fungerar i hela landet.</p></div>
  <div class="local">{local}</div>
 </div>
</section>

<section class="sec" aria-labelledby="h-faq">
 <div class="wrap">
  <div class="faq-wrap"><div class="sec-head"><p class="eyebrow">Vanliga frågor</p><h2 id="h-faq">Bra att veta</h2><p>Hittar du inte svaret? Mejla <a href="mailto:{CONTACT}">{CONTACT}</a>.</p></div>
  <div class="faq">{faq_html(FAQ)}</div></div>
 </div>
</section>

<section class="sec sec-tight" aria-labelledby="h-cta">
 <div class="wrap"><div class="cta-band"><div><h2 id="h-cta">Få hjälp med ditt skadedjursproblem</h2><p>Det tar cirka två minuter att skicka en förfrågan.</p></div><div class="actions"><a class="btn btn-primary" href="#forfragan">Skicka förfrågan {ARROW}</a></div></div></div>
</section>
''' + foot()

ARROW_SMALL = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

# ---------- Kunskapsbank ----------
def kb_index():
    c, ld = crumbs([("/", "Start"), (None, "Kunskapsbank")])
    cards = "".join(f'<a href="/kunskapsbank/{p["slug"]}/" class="reveal"><div class="kb-art">{ico(p["slug"],"")}</div><div class="kb-body"><span>{p["name"]}</span><h3>{e(p["title"])}</h3></div></a>' for p in PESTS)
    return head("Kunskapsbank om skadedjur – identifiering och råd | Avlusa",
                "Lär dig känna igen vanliga skadedjur, vad du kan göra själv och när du behöver professionell hjälp.",
                "/kunskapsbank/", [ld]) + f'''
<section class="page-hero"><div class="wrap">{c}<p class="eyebrow">Kunskapsbank</p><h1>Kunskapsbank om skadedjur</h1><p class="lede">Identifiering, förebyggande åtgärder och råd om när det är dags att ta hjälp. Skrivet för att du ska kunna fatta rätt beslut.</p></div></section>
<section class="sec sec-tight"><div class="wrap"><div class="kb">{cards}</div></div></section>
''' + foot("/#forfragan")

def article(p):
    c, ld = crumbs([("/", "Start"), ("/kunskapsbank/", "Kunskapsbank"), (None, p["name"])])
    body = "".join(f'<h2>{e(h)}</h2>{t}' for h, t in p["sections"])
    art = {"@context":"https://schema.org","@type":"Article","headline":p["title"],"description":p["desc"],"inLanguage":"sv-SE",
           "author":{"@type":"Organization","name":BRAND},"publisher":{"@type":"Organization","name":BRAND},"mainEntityOfPage":f'{SITE}/kunskapsbank/{p["slug"]}/'}
    rel = "".join(f'<a href="/kunskapsbank/{q["slug"]}/">{q["name"]}</a>' for q in PESTS if q["slug"] != p["slug"])
    return head(f'{p["title"]} | Avlusa', p["desc"], f'/kunskapsbank/{p["slug"]}/', [ld, art]) + f'''
<section class="page-hero"><div class="wrap">{c}<div class="ph-grid"><div><p class="eyebrow">Kunskapsbank</p><h1>{e(p["title"])}</h1><p class="lede">{e(p["desc"])}</p></div><div class="ph-icon">{ico(p["slug"],"")}</div></div></div></section>
<div class="wrap article-grid">
 <article class="prose">{body}
  <p class="note">Texten är allmän information och ersätter inte en bedömning på plats. Är du osäker på vad du har hemma – skicka en förfrågan och bifoga gärna bilder.</p>
  <h2>Andra skadedjur</h2><div class="related">{rel}</div>
 </article>
 <aside class="aside">{lead_form(p["slug"], heading="Få hjälp med " + p["name"].lower())}</aside>
</div>
''' + foot("#forfragan")

# ---------- Lokala sidor ----------
def local(l):
    p = P[l["pest"]]
    c, ld = crumbs([("/", "Start"), (None, l["h1"])])
    body = "".join(f'<h2>{e(h)}</h2>{t}' for h, t in l["body"])
    svc = {"@context":"https://schema.org","@type":"Service","name":l["h1"],"serviceType":"Förmedling av skadedjursbekämpning och sanering",
           "areaServed":{"@type":"City","name":l["city"]},"provider":{"@type":"Organization","name":BRAND,"url":SITE}}
    others = "".join(f'<a href="/{x["slug"]}/">{x["h1"]}</a>' for x in LOCAL if x["slug"] != l["slug"])
    return head(f'{l["h1"]} – få kontakt med saneringsföretag | Avlusa', l["lead"], f'/{l["slug"]}/', [ld, svc]) + f'''
<section class="page-hero"><div class="wrap">{c}<div class="ph-grid"><div><p class="eyebrow">{e(l["city"])}</p><h1>{e(l["h1"])}</h1><p class="lede">{e(l["lead"])}</p></div><div class="ph-icon">{ico(p["slug"],"")}</div></div></div></section>
<div class="wrap article-grid">
 <article class="prose">{body}
  <h2>Läs mer</h2><p><a href="/kunskapsbank/{p["slug"]}/">{e(p["title"])}</a></p>
  <h2>Andra orter</h2><div class="related">{others}</div>
 </article>
 <aside class="aside">{lead_form(p["slug"], heading="Skicka förfrågan i " + l["city"])}</aside>
</div>
''' + foot("#forfragan")

# ---------- Om / Integritet / 404 ----------
def about():
    c, ld = crumbs([("/", "Start"), (None, "Om Avlusa")])
    return head("Om Avlusa – så fungerar förmedlingen | Avlusa",
                "Avlusa är en förmedlingstjänst som kopplar ihop dig med saneringsföretag. Så fungerar matchningen och så hanterar vi dina uppgifter.",
                "/om-avlusa/", [ld]) + f'''
<section class="page-hero"><div class="wrap">{c}<p class="eyebrow">Om tjänsten</p><h1>Länken mellan dig och saneringsföretagen</h1><p class="lede">Avlusa är inte ett saneringsföretag. Vi tar emot din förfrågan och förmedlar den till företag som arbetar med den typ av problem du beskriver.</p></div></section>
<div class="wrap article-grid"><article class="prose">
 <h2>Varför Avlusa finns</h2><p>När man upptäcker skadedjur hemma vill man ha hjälp snabbt. Samtidigt är det inte självklart vilket företag som hanterar vad, eller vilka som arbetar i ens område. Avlusa gör det möjligt att beskriva problemet en gång och bli kontaktad av företag som kan hjälpa till.</p>
 <h2>Så fungerar matchningen</h2><p>Förfrågan matchas utifrån fyra saker: vilket skadedjur det gäller, typ av fastighet, hur akut det är och postnummer. Därefter förmedlas den till ett eller flera saneringsföretag som arbetar med den typen av uppdrag i ditt område.</p><p>Avtal, pris och genomförande kommer du överens om direkt med företaget. Avlusa är inte part i det avtalet och utför inte själva arbetet.</p>
 <h2>Vad kostar det?</h2><p>Det är kostnadsfritt för dig att skicka en förfrågan. Tjänsten finansieras av de saneringsföretag som tar emot förfrågningar.</p>
 <h2>Dina personuppgifter</h2><p>Vi samlar bara in de uppgifter som behövs för att förmedla förfrågan och delar dem bara med de företag som matchas mot den. Läs mer i <a href="/integritet/">integritetspolicyn</a>.</p>
 <h2 id="for-foretag">För saneringsföretag</h2><p>Arbetar du med skadedjursbekämpning eller sanering och vill ta emot förfrågningar från kunder i ditt område? Hör av dig till <a href="mailto:{CONTACT}">{CONTACT}</a> så berättar vi hur ett samarbete kan se ut.</p>
</article><aside class="aside">{lead_form()}</aside></div>
''' + foot("#forfragan")

def privacy():
    c, ld = crumbs([("/", "Start"), (None, "Integritetspolicy")])
    return head("Integritetspolicy | Avlusa", "Så hanterar Avlusa personuppgifter när du skickar en förfrågan.", "/integritet/", [ld]) + f'''
<section class="page-hero"><div class="wrap">{c}<h1>Integritetspolicy</h1><p class="lede">Så hanterar vi dina personuppgifter när du skickar en förfrågan via Avlusa.</p></div></section>
<div class="wrap" style="padding:56px 24px 96px"><article class="prose">
 <h2>Personuppgiftsansvarig</h2><p>Personuppgiftsansvarig för Avlusa är Pascal Håkansson. Kontakt: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
 <h2>Vilka uppgifter vi samlar in</h2><p>Namn, telefonnummer och/eller e-postadress, postnummer, typ av skadedjur, typ av fastighet, hur akut ärendet är, din beskrivning och eventuella bilder du väljer att bifoga.</p>
 <h2>Varför vi behandlar uppgifterna</h2><p>För att förmedla din förfrågan till saneringsföretag som kan hjälpa dig, och för att följa upp att förfrågan har hanterats. Den rättsliga grunden är ditt samtycke, som du lämnar när du skickar formuläret.</p>
 <h2>Vem vi delar uppgifterna med</h2><p>Med de saneringsföretag som matchas mot din förfrågan, samt med tekniska leverantörer som hanterar uppgifterna för vår räkning (till exempel för e-post och lagring). Vi säljer inte dina uppgifter för annonsändamål.</p>
 <h2>Hur länge vi sparar uppgifterna</h2><p>Uppgifterna sparas i högst tolv månader och raderas därefter.</p>
 <h2>Cookies och spårning</h2><p>Webbplatsen använder inga cookies för spårning eller annonsering. Om vi mäter hur formuläret används sker det utan cookies och utan att du kan identifieras.</p>
 <h2>Dina rättigheter</h2><p>Du kan när som helst återkalla ditt samtycke och begära att få ta del av, rätta eller radera dina uppgifter genom att mejla <a href="mailto:{CONTACT}">{CONTACT}</a>. Du har också rätt att lämna klagomål till Integritetsskyddsmyndigheten (IMY).</p>
</article></div>
''' + foot("/#forfragan")

def notfound():
    return head("Sidan hittades inte | Avlusa", "Sidan finns inte.", "/404.html", noindex=True) + f'''
<section class="page-hero" style="border:0"><div class="wrap"><p class="eyebrow">404</p><h1>Sidan hittades inte</h1><p class="lede">Adressen kan vara felstavad eller så har sidan flyttats.</p><p><a class="btn btn-primary" href="/">Till startsidan {ARROW}</a></p></div></section>
''' + foot("/#forfragan")

def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree(SRC, OUT)
    write("/", home())
    write("/kunskapsbank/", kb_index())
    for p in PESTS: write(f'/kunskapsbank/{p["slug"]}/', article(p))
    for l in LOCAL: write(f'/{l["slug"]}/', local(l))
    write("/om-avlusa/", about())
    write("/integritet/", privacy())
    with open(os.path.join(OUT, "404.html"), "w") as f: f.write(notfound())
    urls = ["/", "/kunskapsbank/", "/om-avlusa/", "/integritet/"] + [f'/kunskapsbank/{p["slug"]}/' for p in PESTS] + [f'/{l["slug"]}/' for l in LOCAL]
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{u}</loc></url>" for u in urls) + "</urlset>\n")
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    with open(os.path.join(OUT, "assets", "favicon.svg"), "w") as f:
        f.write(LOGO.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"'))
    print("klart:", len(urls), "sidor")

if __name__ == "__main__":
    build()
