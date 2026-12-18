#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bygger avlusa.se till ./dist"""
import os, json, shutil, html
from content import ICONS, PESTS, PROPERTY, URGENCY, FAQ, LOCAL
from seo_content import GUIDES, LOCAL_EXTRA, DATE; from nya_guider import NYA; GUIDES = GUIDES + NYA; from fordjupning import FORDJUP; from innehall2 import NYA2, FORDJUP2, LOKALT, ortlankar; GUIDES = GUIDES + NYA2; FORDJUP.update(FORDJUP2)
from urllib.parse import urlencode, quote
from growth_content import PHOTOS, photo_gallery, LOCAL_DETAIL, SPRING, SEASON_DATE, SEASON_LINK
GUIDES = GUIDES + [SPRING]
PHOTO_SLUGS = {p[1] for p in PHOTOS}
UPDATED_SLUGS = PHOTO_SLUGS | {"identifiera-skadedjur", "skadedjur-pa-varen", "loppor"}


SITE = "https://avlusa.se"
BRAND = "Avlusa"
CONTACT = "info@avlusa.se"
HERO_IMAGE = "/assets/images/inspektion-i-hemmet.webp"
MATTRESS_IMAGE = "/assets/images/madrassinspektion.webp"
PARTNER_MAIL = "mailto:" + CONTACT + "?" + urlencode({
    "subject": "Intresseanmälan – samarbete med Avlusa",
    "body": "Hej! Vi är intresserade av ett samarbete med Avlusa.\n\nFöretag: \nOrt och arbetsområde: \nTjänster: \nKontaktperson: \nTelefon/e-post: \n"
}, quote_via=quote)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src")
e = html.escape
P = {p["slug"]: p for p in PESTS}
LOCAL = list(LOCAL) + LOCAL_EXTRA
G = {g["slug"]: g for g in GUIDES}; SEO_T = {"vaggloss": "Vägglöss – bett, tecken och hur du blir av med dem | Avlusa", "rattor-och-moss": "Råttor och möss – tecken, spillning och bekämpning | Avlusa", "silverfiskar": "Silverfiskar – så blir du av med dem i badrummet | Avlusa", "palsangrar": "Pälsängrar – larver, tecken och så blir du av med dem | Avlusa", "mott-och-mal": "Mal i garderoben och mott i skafferiet – så gör du | Avlusa", "loppor": "Loppor i hemmet – loppbett, orsaker och åtgärder | Avlusa"}

def ico(slug, cls="ico", label=None):
    a = f' role="img" aria-label="{e(label)}"' if label else ' aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="0 0 48 48"{a}>{ICONS[slug]}</svg>'

LOGO_LIGHT = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 2.5l11.7 6.75v13.5L16 29.5 4.3 22.75V9.25z" fill="#F8F9F6"/><path d="M10 17.5l6-5.2 6 5.2" fill="none" stroke="#103B32" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="16" cy="21" r="1.7" fill="#C04C18"/></svg>'
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 2.5l11.7 6.75v13.5L16 29.5 4.3 22.75V9.25z" fill="#103B32"/><path d="M10 17.5l6-5.2 6 5.2" fill="none" stroke="#F8F9F6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="16" cy="21" r="1.7" fill="#E7A56F"/></svg>'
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
<meta name="theme-color" content="#103B32">
<meta property="og:type" content="website">
<meta property="og:locale" content="sv_SE">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{HERO_IMAGE}">
<meta property="og:image:alt" content="Illustration av en skadedjursinspektion i ett hem">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v=5">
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
    locs = "".join(f'<li><a href="/{l["slug"]}/">{l["h1"]}</a></li>' for l in LOCAL[:6]) + '<li><a href="/orter/">Alla orter</a></li>'
    return f'''</main>
<footer class="site-footer">
 <div class="wrap">
  <div class="f-grid">
   <div class="f-brand"><a class="brand" href="/">{LOGO_LIGHT}<span>{BRAND}</span></a><p>{BRAND} är en förmedlingstjänst för dig som söker hjälp med skadedjur och sanering. Vi utför inte själva sanering eller skadedjursbekämpning.</p><p><a href="mailto:{CONTACT}">{CONTACT}</a></p></div>
   <div><h3>Skadedjur</h3><ul>{pests}<li><a href="/kunskapsbank/">Alla skadedjur</a></li></ul></div>
   <div><h3>Hjälp nära dig</h3><ul>{locs}</ul></div>
   <div><h3>Avlusa</h3><ul><li><a href="/om-avlusa/">Om tjänsten</a></li><li><a href="/for-saneringsforetag/">För saneringsföretag</a></li><li><a href="/integritet/">Integritetspolicy</a></li><li><a href="/kunskapsbank/">Kunskapsbank</a></li></ul></div>
  </div>
  <div class="f-bottom"><span>© 2026 {BRAND}</span><span>Inga cookies för spårning används på den här webbplatsen.</span></div>
 </div>
</footer>
<div class="m-cta"><a class="btn btn-primary" href="{cta_href}">Skicka förfrågan {ARROW}</a></div>
<script src="/assets/site.js?v=5" defer></script>
</body>
</html>'''

def lead_form(pest=None, compact=False, heading="Skicka en förfrågan"):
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
 <div class="lead-head"><h2>{heading}</h2><p>Kostnadsfritt och utan förpliktelser.</p>
  <noscript><p class="launch-note">Aktivera JavaScript för att använda formuläret, eller mejla <a href="mailto:{CONTACT}">{CONTACT}</a>.</p></noscript>
 </div>
 <div class="progress" aria-hidden="true"><div class="progress-bar"><span></span></div><div class="progress-label">Steg 1 av 5</div></div>
 <form class="lead-form" id="lead" novalidate{dp}>
  <div class="hp" aria-hidden="true"><label for="f-web">Lämna tomt</label><input id="f-web" name="webbplats" tabindex="-1" autocomplete="off"></div>
  <fieldset class="step"><legend>Vilket skadedjur gäller det?</legend><p class="hint">Välj det som stämmer bäst. Är du osäker väljer du Övriga skadedjur.</p><div class="tiles">{tiles}</div></fieldset>
  <fieldset class="step" hidden><legend>Vilken typ av fastighet?</legend><p class="hint">Det hjälper oss att bedöma vilka företag som kan passa för uppdraget.</p><div class="tiles cols-1">{props}</div></fieldset>
  <fieldset class="step" hidden><legend>Hur akut är problemet?</legend><p class="hint">Välj det som stämmer bäst för dig.</p><div class="tiles cols-1">{urg}</div></fieldset>
  <fieldset class="step" hidden><legend>Var och vad?</legend><p class="hint">Beskriv vad du har sett. Bilder gör det lättare att bedöma problemet. Undvik att ta med personer, dokument och andra privata detaljer.</p>
   <div class="field"><label for="f-postnr">Postnummer</label><input id="f-postnr" name="postnummer" inputmode="numeric" autocomplete="postal-code" maxlength="6" placeholder="t.ex. 123 45" aria-describedby="f-postnr-err"><p class="field-error" id="f-postnr-err" role="alert"></p></div>
   <div class="field"><label for="f-besk">Beskrivning <span class="opt">(valfritt)</span></label><textarea id="f-besk" name="meddelande" maxlength="2000" placeholder="Var i bostaden, hur länge och vad du har sett."></textarea></div>
   <div class="field"><label class="upload" for="f-bilder"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="1.5"/><circle cx="9" cy="10.5" r="1.8"/><path d="M21 16l-5-5-8 8"/></svg><span><strong>Bifoga bilder <span class="opt">(valfritt)</span></strong><span>Upp till 3 bilder. De förminskas innan de skickas.</span></span><input type="file" id="f-bilder" accept="image/*" multiple></label><div class="thumbs"></div><p class="file-status" role="status" aria-live="polite"></p></div>
  </fieldset>
  <fieldset class="step" hidden><legend>Hur kan vi nå dig?</legend><p class="hint">Fyll i telefon, e-post eller båda.</p>
   <div class="field"><label for="f-namn">Namn</label><input id="f-namn" name="namn" autocomplete="name" aria-describedby="f-namn-err"><p class="field-error" id="f-namn-err" role="alert"></p></div>
   <div class="row2">
    <div class="field"><label for="f-tel">Telefon</label><input id="f-tel" name="telefon" type="tel" inputmode="tel" autocomplete="tel" aria-describedby="f-tel-err"><p class="field-error" id="f-tel-err" role="alert"></p></div>
    <div class="field"><label for="f-epost">E-post</label><input id="f-epost" name="epost" type="email" autocomplete="email" aria-describedby="f-epost-err"><p class="field-error" id="f-epost-err" role="alert"></p></div>
   </div>
   <label class="consent" for="f-consent"><input type="checkbox" id="f-consent" name="samtycke" value="ja"><span>Jag godkänner att Avlusa behandlar min förfrågan och mina kontaktuppgifter och, om ett lämpligt företag finns, förmedlar dem till företaget. <a href="/integritet/" target="_blank" rel="noopener">Så hanterar vi dina uppgifter</a></span></label>
   <div class="info-box">{INFO}<span>Uppgifterna används för att hantera din förfrågan. Vi delar dem bara med saneringsföretag som kan vara relevanta för ditt ärende, om sådana finns.</span></div>
  </fieldset>
  <div class="form-nav"><button type="button" class="btn btn-ghost back" data-back hidden>Tillbaka</button><button type="button" class="btn btn-primary" data-next><span>Fortsätt</span>{ARROW}</button></div>
  <p class="form-status" role="status" aria-live="polite"></p>
 </form>
</div>'''

def crumbs(items):
    li = "".join(f'<li><a href="{h}">{e(t)}</a></li>' if h else f'<li aria-current="page">{e(t)}</li>' for h, t in items)
    ld = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":i+1,"name":t,**({"item":SITE+h} if h else {})} for i,(h,t) in enumerate(items)]}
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
           "description":"Förmedlingstjänst för privatpersoner och företag som söker hjälp med skadedjursbekämpning och sanering."}
    web = {"@context":"https://schema.org","@type":"WebSite","name":BRAND,"url":SITE,"inLanguage":"sv-SE"}
    chips = "".join(f'<a class="chip" href="/kunskapsbank/{s}/">{ico(s,"")}{P[s]["name"]}</a>' for s in ["vaggloss","kackerlackor","rattor-och-moss","getingar"])
    cats = "".join(f'<a class="cat" href="/kunskapsbank/{p["slug"]}/">{ico(p["slug"])}<h3>{p["name"]}</h3><p>{e(p["short"])}</p><span class="arrow">{ARROW}</span></a>' for p in PESTS)
    kb = "".join(f'<a href="/kunskapsbank/{s}/"><div class="kb-art">{ico(s,"")}</div><div class="kb-body"><h3>{e(P[s]["title"])}</h3></div>{ARROW}</a>' for s in ["rattor-och-moss","kackerlackor","husbock"])
    kb_feature = f'<a class="kb-feature" href="/kunskapsbank/vaggloss/"><div class="kb-feature-photo"><img src="{MATTRESS_IMAGE}" alt="Illustration av en madrassinspektion" width="1440" height="960" loading="lazy" decoding="async"><span>Illustrationsbild</span></div><div class="kb-feature-body"><h3>{e(P["vaggloss"]["title"])}</h3>{ARROW}</div></a>' 
    local = "".join(f'<a href="/{l["slug"]}/">{l["h1"]}<span>{ARROW_SMALL}</span></a>' for l in LOCAL)
    return head("Avlusa – hitta hjälp med skadedjur och sanering nära dig",
                "Skadedjur hemma? Beskriv ditt problem och skicka en kostnadsfri förfrågan. Avlusa undersöker vilka saneringsföretag som kan passa för ditt ärende.",
                "/", [org, web, faq_ld(FAQ)]) + f'''
<section class="hero">
 <div class="wrap hero-grid">
  <div class="hero-copy">
   <p class="eyebrow">Skadedjursbekämpning &amp; sanering</p>
   <h1>Skadedjur hemma? <em>Hitta rätt hjälp.</em></h1>
   <p class="lede">Beskriv ditt problem så undersöker vi vilket saneringsföretag som kan hjälpa dig.</p>
   <ul class="assure">
    <li>{CHECK}<span>En kostnadsfri förfrågan</span></li>
    <li>{CHECK}<span>Du väljer själv om du går vidare</span></li>
   </ul>
  </div>
  <figure class="hero-photo">
   <img src="{HERO_IMAGE}" alt="Inspektion av golvlister med ficklampa" width="1500" height="625" decoding="async" fetchpriority="high">
   <figcaption>Illustrationsbild</figcaption>
  </figure>
  {lead_form()}
 </div>
</section>

<section class="sec sec-tight" id="tjanster" aria-labelledby="h-tjanster">
 <div class="wrap">
  <div class="sec-head"><div><h2 id="h-tjanster">Vilket skadedjur har du?</h2></div><p>Läs om hur du känner igen skadedjuret, vad du kan göra själv och när det är dags att ta hjälp av ett saneringsföretag.</p></div>
  <div class="cats">{cats}</div>
 </div>
</section>

<section class="sec sec-sand" id="sa-fungerar-det" aria-labelledby="h-steg">
 <div class="wrap">
  <div class="sec-head"><div><h2 id="h-steg">Så fungerar det</h2></div><p>Du beskriver problemet en gång. Vi undersöker om ett företag i vårt nätverk kan ta emot förfrågan.</p></div>
  <ol class="steps3">
   <li class="reveal"><h3>Beskriv ditt problem</h3><p>Berätta vilket skadedjur det gäller, vilken typ av bostad eller lokal och hur bråttom det är. Bifoga gärna bilder.</p></li>
   <li class="reveal"><h3>Vi söker en matchning</h3><p>Vi utgår från skadedjur, fastighetstyp och postnummer. Om ett lämpligt företag finns kan din förfrågan förmedlas.</p></li>
   <li class="reveal"><h3>Du väljer själv</h3><p>Om ett företag tar emot din förfrågan kan det kontakta dig. Du bestämmer själv om du vill gå vidare.</p></li>
  </ol>
 </div>
</section>

<section class="sec sec-forest" aria-labelledby="h-trygg">
 <div class="wrap">
  <div class="sec-head"><div><h2 id="h-trygg">Därför finns Avlusa</h2></div><p>Den som har skadedjur hemma vill ha hjälp snabbt och vill inte behöva ringa runt. Vi gör det enklare att nå rätt företag.</p></div>
  <div class="trust">
   <div class="reveal"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12h4l2-6 4 12 2-6h4"/></svg><h3>Varför tjänsten finns</h3><p>Det kan vara svårt att veta vilket företag som hanterar vilket problem. Avlusa samlar förfrågan på ett ställe och undersöker möjligheten att förmedla den till relevanta företag.</p></div>
   <div class="reveal"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="7" cy="7" r="3"/><circle cx="17" cy="17" r="3"/><path d="M10 7h4a3 3 0 013 3v4M14 17h-4a3 3 0 01-3-3v-4"/></svg><h3>Så fungerar matchningen</h3><p>Vi utgår från skadedjur, typ av fastighet, hur akut det är och postnummer. Vi utför inte själva arbetet och har ingen del i avtalet mellan dig och företaget.</p></div>
   <div class="reveal">{INFO}<h3>Dina personuppgifter</h3><p>Vi använder dina uppgifter för att förmedla förfrågan, inget annat. Du kan när som helst be oss radera dem. <a href="/integritet/">Läs integritetspolicyn</a>.</p></div>
  </div>
 </div>
</section>

<section class="sec" aria-labelledby="h-kb">
 <div class="wrap">
  <div class="sec-head"><div><p class="eyebrow">Kunskapsbank</p><h2 id="h-kb">Förstå problemet innan du agerar</h2></div><p>Lär dig känna igen vanliga skadedjur och se vilka åtgärder som kan hjälpa.</p></div>
  <div class="kb-home">{kb_feature}<div class="kb-list">{kb}<a class="kb-all" href="/kunskapsbank/">Alla guider i kunskapsbanken {ARROW}</a></div></div>
 </div>
</section>

<section class="sec sec-tight sec-sand" aria-labelledby="h-lokal">
 <div class="wrap">
  <div class="sec-head"><div><h2 id="h-lokal">Skadedjursbekämpning på din ort</h2></div><p>Information för några av Sveriges största städer. Vi tar emot förfrågningar från hela landet, men tillgången till företag varierar.</p></div>
  <div class="local">{local}</div>
 </div>
</section>

<section class="partner-strip" aria-labelledby="h-partners"><div class="wrap partner-strip-inner">
 <div><h2 id="h-partners">Driver du ett saneringsföretag?</h2><p>Vi söker företag som vill ta emot relevanta kundförfrågningar i sina arbetsområden.</p></div>
 <a class="btn btn-ghost" href="/for-saneringsforetag/">Samarbeta med Avlusa {ARROW}</a>
</div></section>

<section class="sec" aria-labelledby="h-faq">
 <div class="wrap">
  <div class="faq-wrap"><div class="sec-head"><h2 id="h-faq">Vanliga frågor</h2><p>Hittar du inte svaret? Mejla <a href="mailto:{CONTACT}">{CONTACT}</a>.</p></div>
  <div class="faq">{faq_html(FAQ)}</div></div>
 </div>
</section>

<section class="sec sec-tight" aria-labelledby="h-cta">
 <div class="wrap"><div class="cta-band"><div><h2 id="h-cta">Få hjälp med ditt skadedjursproblem</h2><p>Skicka in din förfrågan kostnadsfritt och utan förpliktelser.</p></div><div class="actions"><a class="btn btn-primary" href="#forfragan">Skicka förfrågan {ARROW}</a></div></div></div>
</section>
''' + foot()

ARROW_SMALL = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

# ---------- Kunskapsbank ----------
def kb_index():
    c, ld = crumbs([("/", "Start"), (None, "Kunskapsbank")])
    cards = "".join(f'<a href="/kunskapsbank/{p["slug"]}/" class="reveal"><div class="kb-art">{ico(p["slug"],"")}</div><div class="kb-body"><span>{p["name"]}</span><h3>{e(p["title"])}</h3></div></a>' for p in PESTS)
    guides = "".join(f'<a href="/kunskapsbank/{g["slug"]}/" class="reveal"><div class="kb-art">{ico(g.get("icon", g["pest"]),"")}</div><div class="kb-body"><span>Guide</span><h3>{e(g["title"])}</h3></div></a>' for g in GUIDES)
    locs = "".join(f'<a href="/{l["slug"]}/">{l["h1"]}</a>' for l in LOCAL)
    return head("Kunskapsbank om skadedjur – identifiering och råd | Avlusa",
                "Lär dig känna igen vanliga skadedjur, vem som betalar saneringen, vad försäkringen täcker och när du behöver professionell hjälp.",
                "/kunskapsbank/", [ld]) + f'''
<section class="page-hero"><div class="wrap">{c}<p class="eyebrow">Kunskapsbank</p><h1>Kunskapsbank om skadedjur</h1><p class="lede">Identifiering, förebyggande åtgärder och råd om när det är dags att ta hjälp. Skrivet för dig som bor i lägenhet, villa eller fritidshus.</p></div></section>
<section class="sec sec-tight"><div class="wrap"><h2>Skadedjur</h2><p><a href="/kunskapsbank/identifiera-skadedjur/">Osäker på vad du hittat? Jämför riktiga artfoton.</a></p><div class="kb">{cards}</div></div></section>
<section class="sec sec-tight sec-sand"><div class="wrap"><h2>Guider</h2><p>Vem ska betala, vad täcker försäkringen och hur blir du av med vanliga skadedjur? Guiderna hjälper dig att veta vad du ska göra först.</p><div class="kb">{guides}</div></div></section>
<section class="sec sec-tight"><div class="wrap"><h2>Hjälp på din ort</h2><div class="related">{locs}</div></div></section><section class="sec sec-tight sec-sand"><div class="wrap" style="max-width:680px">{lead_form(heading="Behöver du hjälp? Skicka en förfrågan")}</div></section>
''' + foot("/#forfragan")

def article(p):
    c, ld = crumbs([("/", "Start"), ("/kunskapsbank/", "Kunskapsbank"), (None, p["name"])])
    x = FORDJUP.get(p["slug"], {}); body = "".join(f'<h2>{e(h)}</h2>{t}' for h, t in p["sections"] + x.get("sections", [])) + (f'<h2>Vanliga frågor</h2><div class="faq">{faq_html(x["faq"])}</div>' if x.get("faq") else "") + (('<h2>Källor</h2><ul class="sources">' + "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener noreferrer">{e(t)}</a></li>' for t, u in x["sources"]) + '</ul>') if x.get("sources") else "")
    if p["slug"] == "vaggloss":
        body = f'<figure class="article-photo"><img src="{MATTRESS_IMAGE}" width="1440" height="960" alt="Madrassöm inspekteras med ficklampa" loading="lazy" decoding="async"><figcaption>Illustrationsbild – inspektion av en madrass, inte ett foto av vägglöss.</figcaption></figure>' + body
    body = photo_gallery(p["slug"]) + body
    if p["slug"] in ("myror", "getingar", "loppor"):
        body += SEASON_LINK
    art = {"@context":"https://schema.org","@type":"Article","headline":p["title"],"description":p["desc"],"inLanguage":"sv-SE",
           "author":{"@type":"Organization","name":BRAND},"publisher":{"@type":"Organization","name":BRAND,"logo":{"@type":"ImageObject","url":SITE+"/assets/favicon.svg"}},
           "datePublished":"2026-12-15","dateModified":SEASON_DATE if p["slug"] in UPDATED_SLUGS else DATE,"image":SITE+("/assets/images/skadedjur/"+next(x[0] for x in PHOTOS if x[1]==p["slug"])+".webp" if p["slug"] in PHOTO_SLUGS else HERO_IMAGE),"mainEntityOfPage":f'{SITE}/kunskapsbank/{p["slug"]}/'}
    rel = "".join(f'<a href="/kunskapsbank/{q["slug"]}/">{q["name"]}</a>' for q in PESTS if q["slug"] != p["slug"])
    near = [l for l in LOCAL if l["pest"] == p["slug"]] or [l for l in LOCAL if l["pest"] in ("ovriga-skadedjur", "ovrig-sanering")]
    near_html = "".join(f'<a href="/{l["slug"]}/">{l["h1"]}</a>' for l in near[:8])
    guide_html = "".join(f'<li><a href="/kunskapsbank/{g["slug"]}/">{e(g["title"])}</a></li>' for g in GUIDES if p["slug"] in g["related"] or g["slug"] in ("vem-betalar-sanering", "forsakring-skadedjur"))
    return head(SEO_T.get(p["slug"], f'{p["title"]} | Avlusa'), p["desc"], f'/kunskapsbank/{p["slug"]}/', [ld, art] + ([faq_ld(x["faq"])] if x.get("faq") else [])) + f'''
<section class="page-hero"><div class="wrap">{c}<div class="ph-grid"><div><p class="eyebrow">Kunskapsbank</p><h1>{e(p["title"])}</h1><p class="lede">{e(p["desc"])}</p></div><div class="ph-icon">{ico(p["slug"],"")}</div></div></div></section>
<div class="wrap article-grid">
 <article class="prose">{body}
  <h2>Bra att veta</h2><ul>{guide_html}</ul>
  <h2>Hjälp på din ort</h2><div class="related">{near_html}<a href="/orter/">Alla orter</a></div>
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
    body = "".join(f'<h2>{e(h)}</h2>{t}' for h, t in l["body"] + (LOCAL_DETAIL[l["slug"]] if l["slug"] in LOCAL_DETAIL else LOKALT.get(l["city"], [])))
    svc = {"@context":"https://schema.org","@type":"Service","name":l["h1"],"serviceType":"Förmedling av skadedjursbekämpning och sanering",
           "areaServed":{"@type":"City","name":l["city"]},"provider":{"@type":"Organization","name":BRAND,"url":SITE}}
    same = [x for x in LOCAL if x["slug"] != l["slug"] and x["city"] == l["city"]]
    rest = [x for x in LOCAL if x["slug"] != l["slug"] and x["city"] != l["city"]]
    others = "".join(f'<a href="/{x["slug"]}/">{x["h1"]}</a>' for x in same + rest)
    return head(f'{l["h1"]} – skicka en förfrågan | Avlusa', l["lead"], f'/{l["slug"]}/', [ld, svc]) + f'''
<section class="page-hero"><div class="wrap">{c}<div class="ph-grid"><div><p class="eyebrow">{e(l["city"])}</p><h1>{e(l["h1"])}</h1><p class="lede">{e(l["lead"])}</p></div><div class="ph-icon">{ico(p["slug"],"")}</div></div></div></section>
<div class="wrap article-grid">
 <article class="prose">{body}
  <h2>Läs mer</h2><ul><li><a href="/kunskapsbank/{p["slug"]}/">{e(p["title"])}</a></li><li><a href="/kunskapsbank/vem-betalar-sanering/">{e(G["vem-betalar-sanering"]["title"])}</a></li><li><a href="/kunskapsbank/forsakring-skadedjur/">{e(G["forsakring-skadedjur"]["title"])}</a></li><li><a href="/kunskapsbank/identifiera-skadedjur/">{e(G["identifiera-skadedjur"]["title"])}</a></li><li><a href="/kunskapsbank/skadedjur-brf-och-fastighetsagare/">{e(G["skadedjur-brf-och-fastighetsagare"]["title"])}</a></li></ul>
  <h2>Andra orter</h2><div class="related">{others}</div>
 </article>
 <aside class="aside">{lead_form(p["slug"], heading="Skicka förfrågan i " + l["city"])}</aside>
</div>
''' + foot("#forfragan")

# ---------- Guider ----------
def guide(g):
    c, ld = crumbs([("/", "Start"), ("/kunskapsbank/", "Kunskapsbank"), (None, g["name"])])
    body = "".join(f'<h2>{e(h)}</h2>{t}' for h, t in g["sections"])
    body = photo_gallery(g["slug"]) + body
    if g["slug"] == "fagelloppor":
        body += SEASON_LINK
    published = g.get("date", DATE)
    modified = SEASON_DATE if g["slug"] in UPDATED_SLUGS else published
    faq = f'<h2>Vanliga frågor</h2><div class="faq">{faq_html(g["faq"])}</div>' if g.get("faq") else ""
    src = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener noreferrer">{e(t)}</a></li>' for t, u in g.get("sources", []))
    art = {"@context":"https://schema.org","@type":"Article","headline":g["title"],"description":g["desc"],"inLanguage":"sv-SE",
           "author":{"@type":"Organization","name":BRAND,"url":SITE},"publisher":{"@type":"Organization","name":BRAND,"logo":{"@type":"ImageObject","url":SITE+"/assets/favicon.svg"}},
           "datePublished":published,"dateModified":modified,"image":SITE+("/assets/images/skadedjur/"+next(x[0] for x in PHOTOS if x[1]==g["slug"])+".webp" if g["slug"] in PHOTO_SLUGS else "/assets/images/skadedjur/vaggloss.webp" if g["slug"]=="identifiera-skadedjur" else HERO_IMAGE),"mainEntityOfPage":f'{SITE}/kunskapsbank/{g["slug"]}/'}
    pests = "".join(f'<a href="/kunskapsbank/{s}/">{P[s]["name"]}</a>' for s in g["related"])
    others = "".join(f'<li><a href="/kunskapsbank/{x["slug"]}/">{e(x["title"])}</a></li>' for x in GUIDES if x["slug"] != g["slug"])
    lds = [ld, art] + ([faq_ld(g["faq"])] if g.get("faq") else [])
    return head(g.get("seo_title", f'{g["title"]} | Avlusa'), g["desc"], f'/kunskapsbank/{g["slug"]}/', lds) + f'''
<section class="page-hero"><div class="wrap">{c}<div class="ph-grid"><div><p class="eyebrow">Guide</p><h1>{e(g["title"])}</h1><p class="lede">{e(g["desc"])}</p><p class="source-note">Uppdaterad {modified}</p></div><div class="ph-icon">{ico(g.get("icon", g["pest"]),"")}</div></div></div></section>
<div class="wrap article-grid">
 <article class="prose">{body}
  {faq}
  <h2>Källor</h2><ul class="sources">{src}</ul>
  <p class="note">Texten är allmän information och inte juridisk rådgivning. Villkor skiljer sig mellan försäkringsbolag, hyresvärdar och föreningar – kontrollera alltid vad som gäller för dig.</p>
  <h2>Fler guider</h2><ul>{others}</ul>
  <h2>Skadedjur</h2><div class="related">{pests}<a href="/kunskapsbank/">Alla skadedjur</a></div><h2>Hjälp på din ort</h2><div class="related">{ortlankar(g["related"], LOCAL)}</div>
 </article>
 <aside class="aside">{lead_form(g["pest"], heading="Skicka en förfrågan")}</aside>
</div>
''' + foot("#forfragan")

def cities():
    c, ld = crumbs([("/", "Start"), (None, "Orter")])
    by = {}
    for l in LOCAL: by.setdefault(l["city"], []).append(l)
    rows = "".join(f'<h2>{e(city)}</h2><div class="related">' + "".join(f'<a href="/{l["slug"]}/">{l["h1"]}</a>' for l in ls) + '</div>' for city, ls in by.items())
    return head("Skadedjursbekämpning och sanering per ort | Avlusa",
                "Hitta information om skadedjursbekämpning, vägglöss och råttor i din stad och skicka en kostnadsfri förfrågan.",
                "/orter/", [ld]) + f'''
<section class="page-hero"><div class="wrap">{c}<p class="eyebrow">Orter</p><h1>Skadedjursbekämpning per ort</h1><p class="lede">Vi tar emot förfrågningar från hela Sverige. Här finns information för några av de största orterna. Tillgången till företag varierar mellan områden.</p></div></section>
<div class="wrap article-grid"><article class="prose">{rows}
 <p class="note">Hittar du inte din ort? Skicka en förfrågan ändå – postnumret avgör vilka företag som kan passa.</p>
</article><aside class="aside">{lead_form()}</aside></div>
''' + foot("#forfragan")

# ---------- Om / Integritet / 404 ----------
def about():
    c, ld = crumbs([("/", "Start"), (None, "Om Avlusa")])
    return head("Om Avlusa – så fungerar förmedlingen | Avlusa",
                "Avlusa tar emot förfrågningar om skadedjur och sanering. Läs om hur vi söker en matchning och hanterar dina uppgifter.",
                "/om-avlusa/", [ld]) + f'''
<section class="page-hero"><div class="wrap">{c}<p class="eyebrow">Om tjänsten</p><h1>Länken mellan dig och saneringsföretagen</h1><p class="lede">Avlusa är inte ett saneringsföretag. Vi tar emot din förfrågan och undersöker vilka företag som kan passa för den typ av problem du beskriver.</p></div></section>
<div class="wrap article-grid"><article class="prose">
 <h2>Varför Avlusa finns</h2><p>När man upptäcker skadedjur hemma vill man ha hjälp snabbt. Samtidigt är det inte självklart vilket företag som hanterar vad, eller vilka som arbetar i ens område. Avlusa gör det möjligt att beskriva problemet en gång och, om ett lämpligt företag finns, få kontakt med det.</p>
 <h2>Så fungerar matchningen</h2><p>Förfrågan matchas utifrån fyra saker: vilket skadedjur det gäller, typ av fastighet, hur akut det är och postnummer. Om ett lämpligt saneringsföretag finns i nätverket kan förfrågan förmedlas dit.</p><p>Avtal, pris och genomförande kommer du överens om direkt med företaget. Avlusa är inte part i det avtalet och utför inte själva arbetet.</p>
 <h2>Vad kostar det?</h2><p>Det är kostnadsfritt för dig att skicka en förfrågan. Avlusas affärsmodell är att samarbeta med saneringsföretag. Du betalar inte Avlusa för att skicka en förfrågan.</p>
 <h2>Dina personuppgifter</h2><p>Vi behandlar de uppgifter som behövs för att hantera förfrågan och delar dem bara med relevanta företag om en matchning finns. Läs mer i <a href="/integritet/">integritetspolicyn</a>.</p>
 <h2 id="for-foretag">För saneringsföretag</h2><p>Arbetar du med skadedjursbekämpning eller sanering och vill ta emot förfrågningar från kunder i ditt område? Läs mer på <a href="/for-saneringsforetag/">vår sida för saneringsföretag</a> och anmäl ditt intresse.</p>
</article><aside class="aside">{lead_form()}</aside></div>
''' + foot("#forfragan")

def partners():
    c, ld = crumbs([("/", "Start"), (None, "För saneringsföretag")])
    return head("För saneringsföretag – samarbeta med Avlusa",
                "Anmäl intresse för att ta emot kundförfrågningar inom skadedjursbekämpning och sanering i ditt arbetsområde.",
                "/for-saneringsforetag/", [ld]) + f"""
<section class="partner-hero"><div class="wrap">{c}<div class="partner-hero-grid">
 <div><p class="eyebrow">För saneringsföretag</p>
  <h1>Fler relevanta <em>kundförfrågningar.</em></h1>
  <p class="lede">Avlusa är en ny förmedlingstjänst inom skadedjursbekämpning och sanering. Vi bygger vårt nätverk och söker företag som vill diskutera ett samarbete.</p>
  <a class="btn btn-primary" href="{e(PARTNER_MAIL)}">Anmäl intresse via e-post {ARROW}</a>
  <p class="partner-fine">En intresseanmälan är inte bindande.</p>
 </div>
 <div class="partner-panel"><h2>Vad en förfrågan kan innehålla</h2>
  <ul class="partner-facts">
   <li>{CHECK}<span>Skadedjur och typ av fastighet</span></li>
   <li>{CHECK}<span>Postnummer och hur akut problemet är</span></li>
   <li>{CHECK}<span>Kundens beskrivning och eventuella bilder</span></li>
   <li>{CHECK}<span>Kontaktuppgifter, när förfrågan får förmedlas</span></li>
  </ul><p>Vi vill att förfrågningarna ska passa era tjänster och geografiska arbetsområden.</p>
 </div></div>
</div></section>
<section class="sec sec-sand"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">Samarbete</p><h2>Så kommer vi igång</h2></div><p>Vi kommer överens om upplägg och villkor innan kunduppgifter förmedlas. Vi lovar inga leadvolymer.</p></div>
 <ol class="steps3"><li><h3>Berätta om ert företag</h3><p>Beskriv tjänster, geografisk täckning och vem som ska ta emot förfrågningar.</p></li><li><h3>Kom överens om upplägget</h3><p>Vi går igenom hur förfrågningar, uppföljning, eventuella kostnader och personuppgifter ska hanteras.</p></li><li><h3>Ta emot relevanta ärenden</h3><p>När samarbetet är bekräftat kan ni kontakta kunder som passar era tjänster. Ni väljer vilka uppdrag ni vill ta.</p></li></ol></div></section>
<section class="sec sec-tight"><div class="wrap"><div class="cta-band"><div><h2>Vill ni vara med från start?</h2><p>Berätta kort om ert företag och arbetsområde så diskuterar vi nästa steg. <a href="mailto:{CONTACT}">{CONTACT}</a></p></div><div class="actions"><a class="btn btn-primary" href="{e(PARTNER_MAIL)}">Anmäl intresse {ARROW}</a></div></div></div></section>
""" + foot("/#forfragan")

def privacy():
    c, ld = crumbs([("/", "Start"), (None, "Integritetspolicy")])
    return head("Integritetspolicy | Avlusa", "Så hanterar Avlusa personuppgifter när du skickar en förfrågan: vilka uppgifter vi sparar, varför, hur länge och vem vi delar dem med.", "/integritet/", [ld]) + f'''
<section class="page-hero"><div class="wrap">{c}<h1>Integritetspolicy</h1><p class="lede">Så hanterar vi dina personuppgifter när du skickar en förfrågan via Avlusa.</p></div></section>
<div class="wrap" style="padding:56px 24px 96px"><article class="prose">
 <h2>Personuppgiftsansvarig</h2><p>Personuppgiftsansvarig för Avlusa är Pascal Håkansson. Kontakt: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
 <h2>Vilka uppgifter vi samlar in</h2><p>Namn, telefonnummer och/eller e-postadress, postnummer, typ av skadedjur, typ av fastighet, hur akut ärendet är, din beskrivning och eventuella bilder du väljer att bifoga. Vi sparar också vilken sida förfrågan skickades från och vilken typ av källa besöket kom från (till exempel Google-sökning, annons eller direktbesök), så att vi kan se vilka sidor som hjälper besökare. Vi sparar inte din fullständiga webbhistorik eller IP-adress.</p>
 <h2>Varför vi behandlar uppgifterna</h2><p>För att ta emot, bedöma och följa upp din förfrågan samt, om en lämplig mottagare finns, förmedla den till ett saneringsföretag. Den rättsliga grunden är ditt samtycke, som du lämnar när du skickar formuläret.</p>
 <h2>Vem vi delar uppgifterna med</h2><p>Med relevanta saneringsföretag när en matchning finns, samt med tekniska leverantörer som hanterar uppgifterna för vår räkning (till exempel för e-post och lagring). Om vi inte hittar en matchning förmedlas inte uppgifterna till något saneringsföretag. Vi delar inte personuppgifter för riktad annonsering.</p>
 <h2>Hur länge vi sparar uppgifterna</h2><p>Uppgifterna sparas i högst tolv månader och raderas därefter.</p>
 <h2>Cookies och spårning</h2><p>Webbplatsen använder inga cookies för spårning eller annonsering. Om vi mäter hur formuläret används sker det utan cookies och utan att du kan identifieras.</p><p>Om du kommer till webbplatsen via en Google-annons skickas en anonym signal till Google Ads när du skickar en förfrågan, så att vi kan se om annonserna fungerar. Inga cookies sätts och inga uppgifter från formuläret skickas till Google.</p>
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
    for g in GUIDES: write(f'/kunskapsbank/{g["slug"]}/', guide(g))
    write("/orter/", cities())
    write("/om-avlusa/", about())
    write("/integritet/", privacy())
    write("/for-saneringsforetag/", partners())
    # Den gamla adressen finns fortfarande i tidigare länkar.
    with open(os.path.join(OUT, "integritet.html"), "w", encoding="utf-8") as f:
        f.write('<!doctype html><html lang="sv"><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=/integritet/"><link rel="canonical" href="https://avlusa.se/integritet/"><title>Integritetspolicy | Avlusa</title><p><a href="/integritet/">Till integritetspolicyn</a></p></html>')
    with open(os.path.join(OUT, "404.html"), "w") as f: f.write(notfound())
    urls = ["/", "/kunskapsbank/", "/om-avlusa/", "/integritet/", "/for-saneringsforetag/"] + [f'/kunskapsbank/{p["slug"]}/' for p in PESTS] + [f'/kunskapsbank/{g["slug"]}/' for g in GUIDES] + [f'/{l["slug"]}/' for l in LOCAL] + ["/orter/"]
    updated_urls = {f'/kunskapsbank/{slug}/' for slug in UPDATED_SLUGS} | {f'/{slug}/' for slug in LOCAL_DETAIL} | {"/kunskapsbank/"}
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{SEASON_DATE if u in updated_urls else DATE}</lastmod></url>" for u in urls) + "</urlset>\n")
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    with open(os.path.join(OUT, "assets", "favicon.svg"), "w") as f:
        f.write(LOGO.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"'))
    from epost_logga import skriv; skriv(OUT); print("klart:", len(urls), "sidor")

if __name__ == "__main__":
    build()

