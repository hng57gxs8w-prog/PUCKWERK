#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Erzeugt puckwerk-werkbank.html. Liest Schriften und Logo direkt aus dem
# Theme, damit der Entwurf ohne externe Zwischendateien reproduzierbar ist.
import re, base64, os, json

HERE = os.path.dirname(os.path.abspath(__file__))
THEME = os.path.join(HERE, "..", "theme")

with open(os.path.join(THEME, "assets", "space-grotesk-latin.woff2"), "rb") as f:
    SG = base64.b64encode(f.read()).decode()
with open(os.path.join(THEME, "assets", "inter-latin.woff2"), "rb") as f:
    INTER = base64.b64encode(f.read()).decode()

_logo = open(os.path.join(THEME, "snippets", "logo.liquid"), encoding="utf-8").read()
_m = re.search(r"\{%-\s*if\s*variant\s*==\s*'wordmark'\s*-%\}\s*(<svg.*?</svg>)\s*\{%-\s*elsif", _logo, re.S)
WORDMARK = _m.group(1).replace("{{ class }}", "").replace('class="logo-svg "', 'class="logo-svg"')

# ---------------------------------------------------------------- CSS ----
CSS = """
@font-face{font-family:'Space Grotesk';font-weight:300 700;font-display:swap;src:url(data:font/woff2;base64,%(sg)s) format('woff2')}
@font-face{font-family:'Inter';font-weight:400 700;font-display:swap;src:url(data:font/woff2;base64,%(inter)s) format('woff2')}

:root{
  --cream:#F4EFE7; --paper:#FFFFFF; --graphite:#202322; --blue:#2447D5; --blue-dark:#17309e;
  --muted:rgba(32,35,34,.62); --line:rgba(32,35,34,.15); --line-strong:rgba(32,35,34,.32);
  --ok:#2E7D4F; --warn:#B4531F;
  --fh:'Space Grotesk',system-ui,sans-serif; --fb:'Inter',system-ui,-apple-system,sans-serif;
  --radius:3px; --container:1280px; --ease:cubic-bezier(.2,.7,.2,1);
}
*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--cream);color:var(--graphite);font:400 16px/1.55 var(--fb);-webkit-font-smoothing:antialiased}
img,svg{display:block;max-width:100%%}
a{color:inherit;text-decoration:none}
button{font:inherit;color:inherit;cursor:pointer;background:none;border:0}
ul{margin:0;padding:0;list-style:none}
input,textarea,select{font:inherit;color:inherit}
:focus-visible{outline:2.5px solid var(--blue);outline-offset:2px}
.container{width:100%%;max-width:var(--container);margin:0 auto;padding:0 clamp(1.1rem,3vw,2.25rem)}
[hidden]{display:none !important}
.visually-hidden{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;margin:-1px}

h1,h2,h3,h4{font-family:var(--fh);font-weight:700;letter-spacing:-.01em;margin:0 0 .4em}
p{margin:0 0 1em}
.eyebrow{display:block;font:600 .75rem/1 var(--fh);letter-spacing:.12em;text-transform:uppercase;color:var(--blue);margin:0 0 10px}
.lead{color:var(--muted);max-width:52ch}
.muted{color:var(--muted)}
.small{font-size:.875rem}

/* ---- Prototyp-Banner ---- */
.proto-bar{background:var(--graphite);color:var(--cream);font:600 .75rem/1.5 var(--fb);letter-spacing:.01em;text-align:center;padding:9px 16px}
.proto-bar b{color:#9FB4FF}

/* ---- Buttons ---- */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:9px;min-height:50px;padding:0 24px;border-radius:var(--radius);border:1.5px solid transparent;font:700 .9375rem/1 var(--fh);letter-spacing:.01em;transition:background .15s var(--ease),border-color .15s var(--ease),color .15s var(--ease)}
.btn--primary{background:var(--blue);color:#fff}
.btn--primary:hover{background:var(--blue-dark)}
.btn--primary:disabled{opacity:.5;cursor:not-allowed}
.btn--outline{background:transparent;border-color:var(--graphite);color:var(--graphite)}
.btn--outline:hover{background:var(--graphite);color:var(--cream)}
.btn--ghost{background:transparent;color:var(--graphite);border-color:var(--line-strong)}
.btn--ghost:hover{border-color:var(--graphite)}
.btn--block{width:100%%}
.btn--sm{min-height:40px;padding:0 16px;font-size:.8125rem}
.link{font:600 .9375rem var(--fh);display:inline-flex;align-items:center;gap:7px}
.link .ic{width:15px;height:15px}
.link:hover{color:var(--blue)}

/* ---- Kopfzeile ---- */
.site-header{position:sticky;top:0;z-index:80;background:var(--paper);border-bottom:1px solid var(--line)}
.site-header__row{display:flex;align-items:center;gap:28px;min-height:72px}
.logo{display:flex;align-items:center;gap:0;flex-shrink:0}
.logo svg{width:132px;color:var(--graphite)}
.main-nav{display:flex;gap:4px;flex:1;min-width:0}
.main-nav a{padding:10px 14px;border-radius:var(--radius);font:600 .9375rem var(--fb);color:var(--graphite)}
.main-nav a:hover{background:var(--cream)}
.main-nav a[aria-current="page"]{color:var(--blue)}
.header-actions{display:flex;align-items:center;gap:2px;margin-left:auto}
.icon-btn{position:relative;display:grid;place-items:center;width:44px;height:44px;border-radius:var(--radius)}
.icon-btn:hover{background:var(--cream)}
.icon-btn svg{width:21px;height:21px}
.icon-btn__count{position:absolute;top:5px;right:5px;min-width:16px;height:16px;padding:0 3px;display:grid;place-items:center;border-radius:50%%;background:var(--blue);color:#fff;font:700 .625rem/1 var(--fh)}
.icon-btn__count.is-empty{display:none}
.burger{display:none}
@media (max-width:920px){
  .main-nav{display:none}
  .burger{display:grid;place-items:center;width:44px;height:44px;border-radius:var(--radius)}
  .burger svg{width:22px;height:22px}
  .logo svg{width:116px}
}

/* ---- Suche/Warenkorb Overlay ---- */
.panel-backdrop{position:fixed;inset:0;z-index:95;background:rgba(32,35,34,.42);opacity:0;pointer-events:none;transition:opacity .2s var(--ease)}
.panel-backdrop.is-open{opacity:1;pointer-events:auto}
.search-panel{position:fixed;top:0;left:0;right:0;z-index:96;background:var(--paper);border-bottom:1px solid var(--line);transform:translateY(-100%%);transition:transform .22s var(--ease)}
.search-panel.is-open{transform:none}
.search-panel__row{display:flex;align-items:center;gap:14px;padding:18px clamp(1.1rem,3vw,2.25rem)}
.search-panel input{flex:1;min-width:0;border:0;background:none;font:600 1.375rem var(--fh);color:var(--graphite)}
.search-panel input::placeholder{color:var(--muted);font-weight:600}
.search-note{margin:0 clamp(1.1rem,3vw,2.25rem) 16px;font-size:.8125rem;color:var(--muted);display:none}
.search-note.is-shown{display:block}
.cart-panel{position:fixed;top:0;right:0;bottom:0;z-index:96;width:min(92vw,400px);background:var(--paper);display:flex;flex-direction:column;transform:translateX(100%%);transition:transform .22s var(--ease)}
.cart-panel.is-open{transform:none}
.cart-panel__head{display:flex;align-items:center;justify-content:space-between;padding:18px 22px;border-bottom:1px solid var(--line)}
.cart-panel__head h3{margin:0;font-size:1.0625rem}
.cart-panel__body{flex:1;overflow-y:auto;padding:16px 22px}
.cart-row{display:flex;gap:12px;padding:14px 0;border-bottom:1px solid var(--line)}
.cart-row__img{width:64px;height:64px;background:var(--cream);border-radius:var(--radius);flex-shrink:0;display:grid;place-items:center}
.cart-row__img svg{width:26px;height:26px;color:var(--muted)}
.cart-row b{display:block;font-size:.9375rem}
.cart-row span{color:var(--muted);font-size:.8125rem}
.cart-panel__foot{padding:18px 22px;border-top:1px solid var(--line)}
.cart-panel__total{display:flex;justify-content:space-between;font:700 1.0625rem var(--fh);margin-bottom:14px}

/* ---- Handy-Menü ---- */
.mobile-nav{position:fixed;top:0;right:0;bottom:0;z-index:96;width:min(88vw,360px);background:var(--paper);transform:translateX(100%%);transition:transform .22s var(--ease);display:flex;flex-direction:column}
.mobile-nav.is-open{transform:none}
.mobile-nav__head{display:flex;justify-content:space-between;align-items:center;padding:18px 22px;border-bottom:1px solid var(--line)}
.mobile-nav ul{padding:10px 22px;flex:1}
.mobile-nav a{display:block;padding:14px 0;font:700 1.125rem var(--fh);border-bottom:1px solid var(--line)}

/* ---- Fußzeile ---- */
.site-footer{background:var(--graphite);color:var(--cream);margin-top:clamp(3rem,7vw,5rem)}
.footer-grid{display:grid;gap:32px;grid-template-columns:1.3fr repeat(3,1fr);padding:clamp(2.5rem,6vw,3.5rem) 0 2rem}
.footer-grid h4{font:600 .75rem var(--fh);letter-spacing:.1em;text-transform:uppercase;color:rgba(244,239,231,.6);margin-bottom:14px}
.footer-grid a{display:block;padding:5px 0;color:var(--cream);opacity:.88}
.footer-grid a:hover{opacity:1;color:#9FB4FF}
.footer-brand svg{width:130px;color:var(--cream);margin-bottom:14px}
.footer-brand p{color:rgba(244,239,231,.72);max-width:32ch;font-size:.9375rem}
.footer-bottom{border-top:1px solid rgba(244,239,231,.18);padding:16px 0;display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between;font-size:.8125rem;color:rgba(244,239,231,.65)}
@media (max-width:820px){.footer-grid{grid-template-columns:1fr 1fr}}

/* ---- Hero (Startseite) ---- */
.hero{padding:clamp(2rem,5vw,3.5rem) 0 clamp(2.5rem,6vw,4rem);border-bottom:1px solid var(--line)}
.hero__grid{display:grid;gap:clamp(1.75rem,4vw,3rem);align-items:center}
.hero__eyebrow{margin-bottom:14px}
.hero h1{font-size:clamp(2rem,1.3rem+3.2vw,3.25rem);line-height:1.04}
.hero__text{color:var(--muted);max-width:48ch;margin-bottom:26px}
.hero__actions{display:flex;flex-wrap:wrap;gap:12px}
.photo{background:var(--cream);border:1px solid var(--line);border-radius:var(--radius);display:grid;place-items:center;text-align:center;position:relative;overflow:hidden;background-image:repeating-linear-gradient(135deg,rgba(32,35,34,.045) 0 2px,transparent 2px 9px)}
.photo__label{padding:14px 18px;font:600 .75rem/1.45 var(--fb);color:var(--muted);max-width:30ch}
.photo__label b{display:block;font:700 .6875rem var(--fh);letter-spacing:.08em;text-transform:uppercase;color:var(--graphite);margin-bottom:4px}
.hero__media .photo{aspect-ratio:4/3.1}
@media (min-width:860px){
  .hero__grid{grid-template-columns:1fr 1fr}
  .hero__media{order:2}
}
@media (max-width:859px){
  .hero__media{order:-1;margin-bottom:22px}
  .hero__media .photo{aspect-ratio:16/11}
  .hero__actions .btn{flex:1 1 auto}
}

/* ---- Abschnitte allgemein ---- */
.section{padding:clamp(2.5rem,6vw,4rem) 0}
.section--line{border-bottom:1px solid var(--line)}
.section--dark{background:var(--graphite);color:var(--cream)}
.section--dark .eyebrow{color:#9FB4FF}
.section-head{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;margin-bottom:28px;flex-wrap:wrap}
.section-head h2{margin:0;font-size:clamp(1.5rem,1.2rem+1.2vw,2.0625rem)}

/* ---- Kategorie-Kacheln ---- */
.cat-grid{display:grid;gap:14px;grid-template-columns:repeat(5,1fr)}
.cat{border:1px solid var(--line);border-radius:var(--radius);background:var(--paper);padding:18px;display:flex;flex-direction:column;gap:30px;transition:border-color .15s var(--ease)}
.cat:hover{border-color:var(--blue)}
.cat__ico{width:30px;height:30px;color:var(--blue)}
.cat b{font:700 1rem var(--fh)}
.cat span{display:block;color:var(--muted);font-size:.8125rem;margin-top:2px}
@media (max-width:980px){.cat-grid{grid-template-columns:repeat(3,1fr)}}
@media (max-width:620px){.cat-grid{grid-template-columns:repeat(2,1fr)}.cat{gap:18px}}

/* ---- B2B-Teaser (Startseite) ---- */
.b2b-teaser{display:grid;gap:28px;align-items:center;background:var(--paper);border:1px solid var(--line);border-radius:var(--radius);padding:clamp(1.75rem,4vw,3rem)}
.b2b-teaser h2{font-size:clamp(1.5rem,1.1rem+1.6vw,2.25rem);max-width:20ch}
@media (min-width:860px){.b2b-teaser{grid-template-columns:1.3fr auto;text-align:left}}
@media (max-width:859px){.b2b-teaser{text-align:left}.b2b-teaser .btn{width:100%%}}

/* ---- Werkbank-Story ---- */
.story{display:grid;gap:28px}
@media (min-width:860px){.story{grid-template-columns:.9fr 1.1fr}}
.story blockquote{margin:0;font:700 clamp(1.25rem,1rem+1vw,1.625rem)/1.3 var(--fh);border-left:3px solid var(--blue);padding-left:20px}

/* ---- Produktraster/Karten ---- */
.grid{display:grid;gap:20px 16px;grid-template-columns:repeat(4,1fr)}
@media (max-width:980px){.grid{grid-template-columns:repeat(3,1fr)}}
@media (max-width:680px){.grid{grid-template-columns:repeat(2,1fr);gap:14px 10px}}
.card{display:block;border:1px solid var(--line);border-radius:var(--radius);background:var(--paper);overflow:hidden;transition:border-color .15s var(--ease)}
.card:hover{border-color:var(--blue)}
.card .photo{aspect-ratio:1;border:0;border-bottom:1px solid var(--line);border-radius:0}
.card__body{padding:13px 14px 16px}
.card__cat{display:block;font:600 .6875rem var(--fh);letter-spacing:.07em;text-transform:uppercase;color:var(--muted);margin-bottom:4px}
.card__name{font:700 .9375rem/1.3 var(--fh);margin:0 0 4px}
.card__spec{color:var(--muted);font-size:.8125rem;margin:0 0 8px}
.card__price{font:700 1rem var(--fh)}
.card__price span{font-weight:400;color:var(--muted);font-size:.8125rem}
.empty-state{padding:60px 20px;text-align:center;color:var(--muted);border:1px dashed var(--line-strong);border-radius:var(--radius)}

/* ---- Shop-Layout (Filter) ---- */
.shop-layout{display:grid;gap:36px}
@media (min-width:900px){.shop-layout{grid-template-columns:240px 1fr}}
.filters{display:flex;flex-direction:column;gap:26px}
.filter-group b{display:block;font:700 .8125rem var(--fh);margin-bottom:10px}
.filter-opt{display:flex;align-items:center;gap:10px;padding:6px 0;font-size:.9375rem;cursor:pointer}
.filter-opt input{width:18px;height:18px;accent-color:var(--blue)}
.filter-opt span{flex:1}
.filter-opt em{font-style:normal;color:var(--muted);font-size:.8125rem}
.filter-reset{align-self:flex-start}
.filter-apply{display:none}
.filter-toggle{display:none}
.shop-toolbar{display:flex;justify-content:space-between;align-items:center;gap:14px;margin-bottom:18px}
.shop-count{color:var(--muted);font-size:.9375rem}
.sort select{border:1px solid var(--line-strong);border-radius:var(--radius);background:var(--paper);min-height:40px;padding:0 10px;font-size:.875rem}
@media (max-width:899px){
  .filters{position:fixed;left:0;right:0;bottom:0;z-index:97;background:var(--paper);border-top:1px solid var(--line);border-radius:14px 14px 0 0;padding:20px 22px calc(20px + env(safe-area-inset-bottom));max-height:80vh;overflow-y:auto;transform:translateY(100%%);transition:transform .25s var(--ease);box-shadow:0 -10px 30px rgba(0,0,0,.12)}
  .filters.is-open{transform:none}
  .filter-toggle{display:inline-flex}
  .filter-apply{display:block;margin-top:6px}
}

/* ---- Produktseite ---- */
.breadcrumbs{display:flex;flex-wrap:wrap;gap:6px;font-size:.8125rem;color:var(--muted);margin-bottom:22px}
.breadcrumbs a:hover{color:var(--blue)}
.breadcrumbs span[aria-current]{color:var(--graphite);font-weight:600}
.pdp-grid{display:grid;gap:clamp(1.75rem,4vw,3.5rem)}
.pdp-grid > *{min-width:0}
@media (min-width:900px){.pdp-grid{grid-template-columns:1.05fr 1fr}}
.gallery__main{position:relative;aspect-ratio:1;margin-bottom:10px}
.gallery__main .photo{position:absolute;inset:0;opacity:0;transition:opacity .35s var(--ease)}
.gallery__main .photo.is-active{opacity:1;position:relative}
.gallery__thumbs{display:flex;gap:8px}
.gallery__thumbs button{width:72px;height:72px;border:1.5px solid var(--line);border-radius:var(--radius);background:var(--cream);padding:0;overflow:hidden}
.gallery__thumbs button.is-active{border-color:var(--blue)}
.gallery__thumbs .photo{width:100%%;height:100%%;border:0;border-radius:0;font-size:0}
.gallery__thumbs .photo__label{padding:4px;font-size:.5625rem;line-height:1.2}
.gallery__thumbs .photo__label b{display:none}
@media (max-width:899px){
  .gallery__main{scroll-snap-type:x mandatory;display:flex;overflow-x:auto;aspect-ratio:auto;gap:10px;margin:0 calc(-1 * clamp(1.1rem,3vw,2.25rem)) 10px;padding:0 clamp(1.1rem,3vw,2.25rem)}
  .gallery__main .photo{position:static;opacity:1 !important;flex:0 0 86%%;aspect-ratio:1;scroll-snap-align:start}
  .gallery__thumbs{display:none}
}
.pdp-head{margin-bottom:6px}
.pdp-price-row{display:flex;align-items:baseline;gap:10px;margin:10px 0 6px}
.pdp-price{font:700 1.75rem var(--fh)}
.pdp-price small{font:400 .8125rem var(--fb);color:var(--muted)}
.avail{display:flex;align-items:center;gap:7px;font:600 .8125rem var(--fb);margin:0 0 18px}
.avail__dot{display:inline-block;flex-shrink:0;width:8px;height:8px;border-radius:50%%;background:var(--ok)}
.avail.is-out .avail__dot{background:var(--warn)}
.option-group{margin-bottom:18px}
.option-group b{display:block;font:600 .8125rem var(--fb);margin-bottom:9px}
.option-group b em{font-style:normal;color:var(--muted);font-weight:400}
.swatches{display:flex;flex-wrap:wrap;gap:8px}
.swatch{min-height:44px;padding:0 16px;border:1.5px solid var(--line-strong);border-radius:var(--radius);font:600 .875rem var(--fb);background:var(--paper)}
.swatch[aria-pressed="true"]{border-color:var(--blue);background:var(--blue);color:#fff}
.swatch:disabled{opacity:.4;text-decoration:line-through;cursor:not-allowed}
.pdp-buy{display:flex;gap:10px;margin:22px 0}
.specs{border-top:1px solid var(--line);margin-top:28px;padding-top:4px}
.specs tr{border-bottom:1px solid var(--line)}
.specs td{padding:12px 0;font-size:.9375rem;vertical-align:top}
.specs td:first-child{color:var(--muted);width:40%%;padding-right:14px}
.specs{width:100%%;border-collapse:collapse}
.example-note{display:flex;gap:8px;align-items:flex-start;margin-top:14px;padding:11px 13px;background:var(--cream);border-radius:var(--radius);font-size:.8125rem;color:var(--muted)}
.accordion{border-top:1px solid var(--line)}
.accordion:last-child{border-bottom:1px solid var(--line)}
.accordion summary{list-style:none;display:flex;justify-content:space-between;cursor:pointer;padding:15px 0;font:600 .9375rem var(--fb)}
.accordion summary::-webkit-details-marker{display:none}
.accordion summary::after{content:"+";color:var(--muted);font-size:1.1rem}
.accordion[open] summary::after{content:"–"}
.accordion .acc-body{padding:0 0 16px;color:var(--muted);font-size:.9375rem}
.pdp-sticky{position:sticky;top:90px}
.mobile-buybar{display:none}
@media (max-width:899px){
  .mobile-buybar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:70;background:var(--paper);border-top:1px solid var(--line);padding:12px clamp(1.1rem,3vw,2.25rem) calc(12px + env(safe-area-inset-bottom));align-items:center;gap:14px;box-shadow:0 -8px 20px rgba(0,0,0,.06)}
  .mobile-buybar .pdp-price{font-size:1.25rem}
  .mobile-buybar .btn{flex:1}
  main[data-route="produkt"]{padding-bottom:84px}
}

/* ---- Für Cafés ---- */
.cafe-hero{background:var(--graphite);color:var(--cream);padding:clamp(2.5rem,6vw,4rem) 0}
.cafe-hero h1{font-size:clamp(2rem,1.3rem+3vw,3rem);max-width:17ch}
.cafe-hero .lead{color:rgba(244,239,231,.78);max-width:56ch}
.topic-grid{display:grid;gap:16px;grid-template-columns:repeat(3,1fr);margin-top:28px}
.topic{background:rgba(244,239,231,.07);border:1px solid rgba(244,239,231,.2);border-radius:var(--radius);padding:20px}
.topic b{display:block;font:700 1rem var(--fh);margin-bottom:6px}
.topic p{color:rgba(244,239,231,.75);font-size:.875rem;margin:0}
@media (max-width:820px){.topic-grid{grid-template-columns:1fr}}

.steps{display:grid;gap:18px;grid-template-columns:repeat(3,1fr);counter-reset:step}
.step{border:1px solid var(--line);border-radius:var(--radius);background:var(--paper);padding:22px}
.step__num{font:700 1rem var(--fh);color:var(--blue);display:block;margin-bottom:10px}
.step b{display:block;font-size:1.0625rem;margin-bottom:6px}
.step p{color:var(--muted);font-size:.9375rem;margin:0}
@media (max-width:820px){.steps{grid-template-columns:1fr}}

.cafe-form{max-width:640px;background:var(--paper);border:1px solid var(--line);border-radius:var(--radius);padding:clamp(1.5rem,4vw,2.5rem)}
.field{display:grid;gap:7px;margin-bottom:18px}
.field label{font:600 .875rem var(--fb)}
.field input,.field textarea{border:1.5px solid var(--line-strong);border-radius:var(--radius);padding:12px 14px;background:var(--paper);font-size:.9375rem;width:100%%}
.field input:focus,.field textarea:focus{outline:none;border-color:var(--blue);box-shadow:0 0 0 3px rgba(36,71,213,.15)}
.field-row{display:grid;gap:18px}
@media (min-width:560px){.field-row{grid-template-columns:1fr 1fr}}
.form-note{font-size:.8125rem;color:var(--muted);margin-top:4px}
.form-success{display:flex;gap:10px;background:#EAF3EE;border:1px solid #BFE0CC;color:#1F5C38;border-radius:var(--radius);padding:16px}
.form-success svg{width:20px;height:20px;flex-shrink:0;margin-top:1px}
.ic-sm{width:16px;height:16px;flex-shrink:0;color:var(--blue);margin-top:1px}

@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{transition-duration:.001ms !important;animation-duration:.001ms !important;scroll-behavior:auto !important}
}
""" % {"sg": SG, "inter": INTER}

# ----------------------------------------------------------- ICONS ----
ICONS = {
"search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/></svg>',
"cart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 4h2l2.4 12.4a2 2 0 0 0 2 1.6h8a2 2 0 0 0 2-1.6L21 8H6"/><circle cx="10" cy="21" r="1.4" fill="currentColor"/><circle cx="18" cy="21" r="1.4" fill="currentColor"/></svg>',
"menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
"close": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M5 5l14 14M19 5L5 19"/></svg>',
"arrow": '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
"check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 7L9 18l-5-5"/></svg>',
"tamper": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="16" cy="12" r="9"/><rect x="13" y="21" width="6" height="8" rx="1.5"/></svg>',
"verteiler": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="16" cy="18" r="9"/><path d="M16 9v4M11 11l2 3M21 11l-2 3"/></svg>',
"siebe": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="16" cy="16" r="10"/><path d="M8 16h16M16 8v16M10.3 10.3l11.4 11.4M21.7 10.3L10.3 21.7"/></svg>',
"kaffee": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M7 13h15v7a6 6 0 0 1-6 6h-3a6 6 0 0 1-6-6v-7Z"/><path d="M22 15h2.5a3 3 0 0 1 0 6H22"/><path d="M11 7c0 1.5 2 1.5 2 3M16 7c0 1.5 2 1.5 2 3"/></svg>',
"tassen": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M8 12h12v8a6 6 0 0 1-6 6 6 6 0 0 1-6-6v-8Z"/><path d="M20 14h2.5a2.5 2.5 0 0 1 0 5H20"/></svg>',
"truck": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 7h11v9H3zM14 11h4l3 3v2h-7z"/><circle cx="7" cy="18" r="1.6"/><circle cx="17.5" cy="18" r="1.6"/></svg>',
}

def ic(name, cls=""):
    svg = ICONS[name]
    if cls:
        svg = svg.replace('viewBox', 'class="%s" viewBox' % cls, 1)
    return svg

def photo_html(label, extra_class=""):
    cls = "photo" + ((" " + extra_class) if extra_class else "")
    return '<div class="%s"><span class="photo__label"><b>Foto-Platzhalter</b>%s</span></div>' % (cls, label)

# ------------------------------------------------------------- JS -----
JS = r"""
(function(){
'use strict';

var PRODUCTS = {
  zubehoer: [
    { id:'tamper', cat:'tamper', catLabel:'Tamper', name:'Tamper', basePrice:69,
      variants:[
        {label:'53 mm', diameter:'53', price:69},
        {label:'54 mm', diameter:'54', price:75},
        {label:'58 mm', diameter:'58', price:79},
        {label:'58,5 mm', diameter:'585', price:89}
      ],
      spec:'Edelstahl, Griff Nussbaum',
      desc:'Plan geschliffener Boden für gleichmäßigen Anpressdruck. Der Klassiker an jeder Werkbank – in vier gängigen Siebträger-Größen.',
      specs:[['Material','Edelstahl, Griff Nussbaum geölt'],['Gewicht','ca. 480 g'],['Durchmesser','53 / 54 / 58 / 58,5 mm – je nach Auswahl'],['Kompatibilität','Passt in gängige Siebträger der gewählten Größe']],
      gallery:['Tamper von oben, Boden im Fokus','Griff und Nussbaum-Maserung, Nahaufnahme','In der Hand über dem Siebträger'] },
    { id:'wdt-verteiler', cat:'verteiler', catLabel:'Verteiler', name:'WDT-Verteiler', basePrice:34,
      variants:[{label:'Standard', diameter:'', price:34}],
      spec:'Edelstahl, 0,3 mm Nadeln',
      desc:'Lockert verklumptes Kaffeemehl vor dem Tampen auf – für einen gleichmäßigeren Durchlauf ohne Kanalbildung.',
      specs:[['Material','Edelstahl, 0,3 mm Nadeln'],['Griff','Nussbaum'],['Kompatibilität','Universell, unabhängig vom Siebträger-Durchmesser']],
      gallery:['Verteiler-Nadeln von oben','In Benutzung über dem Sieb','Griff und Gesamtlänge'] },
    { id:'dosierring', cat:'verteiler', catLabel:'Verteiler', name:'Dosierring', basePrice:27,
      variants:[{label:'54 mm', diameter:'54', price:27},{label:'58 mm', diameter:'58', price:29}],
      spec:'Edelstahl',
      desc:'Setzt randvoll auf den Siebträger und verhindert, dass beim Verteilen Kaffeemehl daneben geht.',
      specs:[['Material','Edelstahl, gebürstet'],['Durchmesser','54 oder 58 mm – je nach Auswahl'],['Kompatibilität','Passend zum jeweiligen Siebträger-Durchmesser']],
      gallery:['Dosierring aufgesetzt auf Siebträger','Material-Nahaufnahme','Im Vergleich zweier Größen'] },
    { id:'puck-screen', cat:'siebe', catLabel:'Siebe', name:'Puck Screen', basePrice:17,
      variants:[{label:'54 mm', diameter:'54', price:17},{label:'58 mm', diameter:'58', price:19}],
      spec:'Edelstahl, 1,7 mm',
      desc:'Verteilt das Wasser gleichmäßiger über den Puck und hält den Siebträger sauberer.',
      specs:[['Material','Edelstahl, 1,7 mm stark'],['Durchmesser','54 oder 58 mm – je nach Auswahl'],['Pflege','Spülmaschinenfest']],
      gallery:['Puck Screen auf dem Kaffeemehl','Material und Lochung, Nahaufnahme','Nach der Extraktion'] },
    { id:'mahlgrad-loeffel', cat:'zubehoer-klein', catLabel:'Zubehör', name:'Mahlgrad-Löffel', basePrice:14,
      variants:[{label:'Standard', diameter:'', price:14}],
      spec:'Edelstahl',
      desc:'Zum Dosieren und für die ersten Testversuche beim Einstellen eines neuen Mahlgrads.',
      specs:[['Material','Edelstahl, poliert'],['Fassungsvermögen','ca. 10 g'],['Spülmaschinenfest','Ja']],
      gallery:['Löffel mit Kaffeemehl','Größenvergleich in der Hand','Detail Gravur'] },
    { id:'tamping-station', cat:'stationen', catLabel:'Stationen', name:'Tamping-Station Nussbaum', basePrice:69,
      variants:[{label:'Standard', diameter:'', price:69}],
      spec:'Nussbaum / Edelstahl',
      desc:'Fester Stand für Tamper und Verteiler direkt neben der Siebträgermaschine – die eigentliche Werkbank im Kleinen.',
      specs:[['Material','Nussbaum geölt, Edelstahl-Einsatz'],['Maße','ca. 14 × 10 × 8 cm'],['Eignet sich für','Tamper und WDT-Verteiler aus dem Sortiment']],
      gallery:['Station mit abgelegtem Tamper','Holzmaserung, Nahaufnahme','Auf der Arbeitsfläche neben der Maschine'] },
    { id:'espressotasse', cat:'tassen', catLabel:'Tassen', name:'Espressotasse', basePrice:24,
      variants:[{label:'Einzeln', diameter:'', price:24},{label:'2er-Set', diameter:'', price:44}],
      spec:'Steinzeug, 80 ml',
      desc:'Dickwandiges Steinzeug hält die Temperatur – für den Shot direkt nach dem Bezug.',
      specs:[['Material','Steinzeug'],['Füllmenge','80 ml'],['Spülmaschinenfest','Ja']],
      gallery:['Tasse mit frischem Espresso','Wandstärke im Anschnitt','Im Set zu zweit'] }
  ],
  kaffee: [
    { id:'hausmischung-espresso', cat:'espresso', catLabel:'Espresso', name:'Hausmischung Espresso', basePrice:12.5, prep:'espresso', roast:'mittel',
      variants:[{label:'250 g', diameter:'', price:12.5},{label:'1 kg', diameter:'', price:42}],
      spec:'Mittelamerika / Brasilien (Blend)',
      desc:'Unsere Haus-Röstung für den Siebträger: ausgewogen, schokoladig, verzeiht auch einen nicht ganz perfekten Mahlgrad.',
      specs:[['Röstgrad','Mittel'],['Zubereitung','Espresso, auch für Siebträger-Einsteiger geeignet'],['Herkunft','Mittelamerika / Brasilien, Blend'],['Röstdatum','Beispielangabe – jede Charge frisch geröstet']],
      gallery:['Packung stehend auf der Werkbank','Bohnen, Nahaufnahme','Espresso-Bezug mit Crema'] },
    { id:'filter-aethiopien', cat:'filter', catLabel:'Filter', name:'Filterröstung Äthiopien', basePrice:14.5, prep:'filter', roast:'hell',
      variants:[{label:'250 g', diameter:'', price:14.5}],
      spec:'Äthiopien',
      desc:'Helle Röstung mit floralen, fruchtigen Noten – für Handfilter und Pour-over gedacht.',
      specs:[['Röstgrad','Hell'],['Zubereitung','Filter / Pour-over'],['Herkunft','Äthiopien'],['Röstdatum','Beispielangabe – jede Charge frisch geröstet']],
      gallery:['Packung stehend','Bohnen, helle Röstung im Detail','Aufguss per Hand'] },
    { id:'allrounder-2', cat:'allrounder', catLabel:'Allrounder', name:'Allrounder No. 2', basePrice:13, prep:'allrounder', roast:'mittel-dunkel',
      variants:[{label:'250 g', diameter:'', price:13},{label:'1 kg', diameter:'', price:44}],
      spec:'Blend',
      desc:'Funktioniert im Siebträger genauso wie im Handfilter – praktisch, wenn im Haushalt beides genutzt wird.',
      specs:[['Röstgrad','Mittel-Dunkel'],['Zubereitung','Espresso und Filter'],['Herkunft','Blend aus mehreren Ursprungsländern'],['Röstdatum','Beispielangabe – jede Charge frisch geröstet']],
      gallery:['Packung stehend','Bohnen, Nahaufnahme','Zubereitung im Siebträger und im Filter'] },
    { id:'french-press', cat:'frenchpress', catLabel:'French Press', name:'French-Press-Röstung', basePrice:13.5, prep:'frenchpress', roast:'dunkel',
      variants:[{label:'250 g', diameter:'', price:13.5}],
      spec:'Sumatra',
      desc:'Kräftige, dunkle Röstung, für French Press mit grobem Mahlgrad gedacht – voller Körper.',
      specs:[['Röstgrad','Dunkel'],['Zubereitung','French Press'],['Herkunft','Sumatra'],['Röstdatum','Beispielangabe – jede Charge frisch geröstet']],
      gallery:['Packung stehend','Grob gemahlener Kaffee','French Press beim Aufguss'] }
  ]
};

var META = {
  home: { title:'PUCKWERK – Kaffee & Zubehör für Zuhause und Cafés', desc:'Sorgfältig ausgewähltes Siebträger-Zubehör und Kaffee für Zuhause – und zuverlässiger Nachschub für Cafés in Regensburg und Umgebung.' },
  zubehoer: { title:'Zubehör – PUCKWERK', desc:'Tamper, Verteiler, Siebe und Stationen für den Siebträger. Nach Durchmesser und Kategorie filterbar.' },
  kaffee: { title:'Kaffee – PUCKWERK', desc:'Espresso-, Filter- und Allrounder-Röstungen. Nach Zubereitungsart und Röstgrad filterbar.' },
  'fuer-cafes': { title:'Für Cafés in Regensburg – PUCKWERK', desc:'Zubehör, Kaffee und Nachschub bei Engpässen – PUCKWERK unterstützt Cafés in Regensburg und Umgebung. Bedarf unverbindlich anfragen.' }
};

function money(n){ return n.toFixed(2).replace('.', ',') + ' €'; }
function qs(sel, ctx){ return (ctx||document).querySelector(sel); }
function qsa(sel, ctx){ return Array.prototype.slice.call((ctx||document).querySelectorAll(sel)); }
function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

function photoHTML(label, extraClass){
  return '<div class="photo' + (extraClass?(' '+extraClass):'') + '"><span class="photo__label"><b>Foto-Platzhalter</b>' + esc(label) + '</span></div>';
}

/* ---------- Panels: Suche, Warenkorb, Handy-Menü, Filter-Drawer ---------- */
function setupPanel(toggleSel, panelSel, backdropSel, closeSel){
  var toggles = qsa(toggleSel), panel = qs(panelSel), backdrop = qs(backdropSel);
  if (!panel) return { close: function(){} };
  function open(){
    panel.classList.add('is-open');
    if (backdrop) backdrop.classList.add('is-open');
    toggles.forEach(function(t){ t.setAttribute('aria-expanded', 'true'); });
    var f = panel.querySelector('input,button,a');
    if (f) setTimeout(function(){ f.focus(); }, 50);
  }
  function close(){
    panel.classList.remove('is-open');
    if (backdrop) backdrop.classList.remove('is-open');
    toggles.forEach(function(t){ t.setAttribute('aria-expanded', 'false'); });
  }
  toggles.forEach(function(t){ t.addEventListener('click', function(){ panel.classList.contains('is-open') ? close() : open(); }); });
  qsa(closeSel, panel).forEach(function(b){ b.addEventListener('click', close); });
  if (backdrop) backdrop.addEventListener('click', close);
  document.addEventListener('keydown', function(e){ if (e.key === 'Escape') close(); });
  return { open: open, close: close };
}

function initChrome(){
  var search = setupPanel('[data-search-toggle]', '#searchPanel', '#searchBackdrop', '[data-close]');
  var cart = setupPanel('[data-cart-toggle]', '#cartPanel', '#cartBackdrop', '[data-close]');
  var mobileNav = setupPanel('[data-menu-toggle]', '#mobileNav', '#menuBackdrop', '[data-close]');
  var searchForm = qs('#searchForm');
  if (searchForm) searchForm.addEventListener('submit', function(e){
    e.preventDefault();
    qs('#searchNote').classList.add('is-shown');
  });
}

/* ---------- Router ---------- */
function parseHash(){
  var h = location.hash.replace(/^#\/?/, '');
  var qIndex = h.indexOf('?');
  var path = qIndex === -1 ? h : h.slice(0, qIndex);
  var query = {};
  if (qIndex !== -1) {
    h.slice(qIndex + 1).split('&').forEach(function(pair){
      if (!pair) return;
      var kv = pair.split('=');
      query[decodeURIComponent(kv[0])] = decodeURIComponent(kv[1] || '');
    });
  }
  var segs = path.split('/').filter(Boolean);
  return { segs: segs, query: query };
}

function setMeta(key){
  var m = META[key] || META.home;
  document.title = m.title;
  var metaEl = qs('meta[name="description"]');
  if (metaEl) metaEl.setAttribute('content', m.desc);
}

function route(){
  var parsed = parseHash();
  var segs = parsed.segs, query = parsed.query;
  var top = segs[0] || 'home';
  var sections = qsa('main > [data-route]');
  var activeKey = 'home';

  if (top === 'zubehoer' || top === 'kaffee') {
    activeKey = top;
    renderShop(top, query);
  } else if (top === 'produkt') {
    activeKey = 'produkt';
    renderPDP(segs[1], segs[2], query);
  } else if (top === 'fuer-cafes') {
    activeKey = 'fuer-cafes';
  } else {
    activeKey = 'home';
  }

  sections.forEach(function(s){ s.hidden = s.getAttribute('data-route') !== activeKey; });
  qsa('.main-nav a, .mobile-nav a').forEach(function(a){
    var r = a.getAttribute('data-nav');
    if (r && r === activeKey) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
  });
  setMeta(activeKey === 'produkt' ? 'home' : activeKey);
  window.scrollTo(0, 0);
  qsa('.search-panel, .cart-panel, .mobile-nav, .filters, .panel-backdrop').forEach(function(p){ p.classList.remove('is-open'); });
}

/* ---------- Shop / Filter ---------- */
function cardHTML(p, catSlug){
  var priceLabel = p.variants.length > 1 ? '<span>ab </span>' + money(Math.min.apply(null, p.variants.map(function(v){return v.price;}))) : money(p.variants[0].price);
  return '<a class="card" href="#/produkt/' + catSlug + '/' + p.id + '">' +
    photoHTML(p.gallery[0]) +
    '<div class="card__body"><span class="card__cat">' + esc(p.catLabel) + '</span>' +
    '<p class="card__name">' + esc(p.name) + '</p>' +
    '<p class="card__spec">' + esc(p.spec) + '</p>' +
    '<p class="card__price">' + priceLabel + '</p></div></a>';
}

function readFilters(root){
  var groups = {};
  qsa('[data-filter-group]', root).forEach(function(g){
    var key = g.getAttribute('data-filter-group');
    groups[key] = qsa('input:checked', g).map(function(i){ return i.value; });
  });
  return groups;
}

function productPasses(p, groups){
  if (groups.kategorie && groups.kategorie.length && groups.kategorie.indexOf(p.cat) === -1) return false;
  if (groups.durchmesser && groups.durchmesser.length) {
    var hasDiam = p.variants.some(function(v){ return v.diameter; });
    if (hasDiam && !p.variants.some(function(v){ return groups.durchmesser.indexOf(v.diameter) !== -1; })) return false;
  }
  if (groups.zubereitung && groups.zubereitung.length && groups.zubereitung.indexOf(p.prep) === -1) return false;
  if (groups.roestgrad && groups.roestgrad.length && groups.roestgrad.indexOf(p.roast) === -1) return false;
  return true;
}

function applyShopQuery(section, query){
  if (!query.kategorie) return;
  var wanted = query.kategorie.split(',');
  qsa('[data-filter-group="kategorie"] input', section).forEach(function(i){
    i.checked = wanted.indexOf(i.value) !== -1;
  });
}

function renderShop(catKey, query){
  var section = qs('[data-route="' + catKey + '"]');
  if (!section || section.dataset.wired !== 'yes') { /* first time: will be wired below */ }
  var list = PRODUCTS[catKey];
  function update(){
    var groups = readFilters(section);
    var filtered = list.filter(function(p){ return productPasses(p, groups); });
    qs('.grid', section).innerHTML = filtered.length
      ? filtered.map(function(p){ return cardHTML(p, catKey); }).join('')
      : '';
    var empty = qs('.empty-state', section);
    empty.hidden = filtered.length > 0;
    qs('.shop-count', section).textContent = filtered.length + (filtered.length === 1 ? ' Produkt' : ' Produkte');
  }
  if (section.dataset.wired !== 'yes') {
    section.dataset.wired = 'yes';
    qsa('input[type="checkbox"]', section).forEach(function(i){ i.addEventListener('change', update); });
    var reset = qs('.filter-reset', section);
    if (reset) reset.addEventListener('click', function(){ qsa('input[type="checkbox"]', section).forEach(function(i){ i.checked = false; }); update(); });
    var sortSel = qs('.sort select', section);
    if (sortSel) sortSel.addEventListener('change', function(){
      if (sortSel.value === 'preis-auf') list.sort(function(a,b){ return a.basePrice - b.basePrice; });
      else if (sortSel.value === 'preis-ab') list.sort(function(a,b){ return b.basePrice - a.basePrice; });
      else list.sort(function(a,b){ return a.id.localeCompare(b.id); });
      update();
    });
    setupPanel('[data-filter-toggle="' + catKey + '"]', '#filters-' + catKey, '#filterBackdrop-' + catKey, '[data-close]');
  }
  applyShopQuery(section, query);
  update();
}

/* ---------- Produktseite ---------- */
function findProduct(catKey, id){
  var list = PRODUCTS[catKey];
  if (!list) return null;
  var p = null;
  for (var i=0;i<list.length;i++) if (list[i].id === id) p = list[i];
  return p;
}

function renderPDP(catKey, id, query){
  var section = qs('[data-route="produkt"]');
  var p = findProduct(catKey, id) || (PRODUCTS[catKey] || PRODUCTS.zubehoer)[0];
  var realCat = PRODUCTS[catKey] ? catKey : 'zubehoer';
  var activeVariantIndex = 0;

  qs('.breadcrumbs', section).innerHTML =
    '<a href="#/">Start</a><span>/</span><a href="#/' + realCat + '">' + (realCat === 'kaffee' ? 'Kaffee' : 'Zubehör') + '</a><span>/</span><span aria-current="page">' + esc(p.name) + '</span>';

  qs('.gallery__main', section).innerHTML = p.gallery.map(function(g,i){ return photoHTML(g, i===0?'is-active':''); }).join('');
  qs('.gallery__thumbs', section).innerHTML = p.gallery.map(function(g,i){
    return '<button type="button" data-thumb="' + i + '" aria-label="Bild ' + (i+1) + ' von ' + p.gallery.length + '" class="' + (i===0?'is-active':'') + '">' + photoHTML(g) + '</button>';
  }).join('');
  qsa('[data-thumb]', section).forEach(function(btn){
    btn.addEventListener('click', function(){
      qsa('.gallery__thumbs button', section).forEach(function(b){ b.classList.remove('is-active'); });
      btn.classList.add('is-active');
      qsa('.gallery__main .photo', section).forEach(function(ph, i){ ph.classList.toggle('is-active', i === Number(btn.getAttribute('data-thumb'))); });
    });
  });

  qs('.pdp-head .eyebrow', section).textContent = p.catLabel;
  qs('.pdp-head h1', section).textContent = p.name;
  qs('.pdp-desc', section).textContent = p.desc;

  var specsBody = qs('.specs tbody', section);
  specsBody.innerHTML = p.specs.map(function(row){ return '<tr><td>' + esc(row[0]) + '</td><td>' + row[1] + '</td></tr>'; }).join('');

  var optionWrap = qs('.option-group', section);
  var priceEl = qsa('.pdp-price', section), availEls = qsa('.avail', section), buyBtns = qsa('[data-buy]', section);

  function renderVariant(i){
    activeVariantIndex = i;
    var v = p.variants[i];
    priceEl.forEach(function(el){ el.innerHTML = money(v.price) + (v.label !== 'Standard' ? ' <small>/ ' + esc(v.label) + '</small>' : ''); });
    availEls.forEach(function(el){ el.classList.remove('is-out'); el.querySelector('span:last-child').textContent = 'Auf Lager, versandfertig in 1–2 Werktagen'; });
    buyBtns.forEach(function(b){ b.disabled = false; b.textContent = 'In den Warenkorb'; });
  }

  if (p.variants.length > 1 && p.variants[0].label !== 'Standard') {
    var label = (p.variants[0].diameter) ? 'Siebträger-Durchmesser' : (realCat === 'kaffee' ? 'Menge' : 'Variante');
    optionWrap.hidden = false;
    optionWrap.querySelector('b').innerHTML = label + ' <em>– bitte wählen</em>';
    optionWrap.querySelector('.swatches').innerHTML = p.variants.map(function(v,i){
      return '<button type="button" class="swatch" data-variant="' + i + '" aria-pressed="' + (i===0?'true':'false') + '">' + esc(v.label) + '</button>';
    }).join('');
    qsa('.swatch', optionWrap).forEach(function(btn){
      btn.addEventListener('click', function(){
        qsa('.swatch', optionWrap).forEach(function(b){ b.setAttribute('aria-pressed','false'); });
        btn.setAttribute('aria-pressed','true');
        renderVariant(Number(btn.getAttribute('data-variant')));
      });
    });
  } else {
    optionWrap.hidden = true;
  }
  renderVariant(0);

  buyBtns.forEach(function(b){
    b.onclick = function(){
      addToCart(p.name + (p.variants[activeVariantIndex].label !== 'Standard' ? ' · ' + p.variants[activeVariantIndex].label : ''), p.variants[activeVariantIndex].price);
    };
  });
}

/* ---------- Warenkorb (simuliert) ---------- */
var CART = [
  { name: 'Tamper · 58,5 mm', price: 89 },
  { name: 'WDT-Verteiler', price: 34 }
];
function renderCart(){
  var body = qs('#cartBody');
  if (!CART.length) {
    body.innerHTML = '<p class="muted small">Noch keine Produkte im Warenkorb.</p>';
  } else {
    body.innerHTML = CART.map(function(item){
      return '<div class="cart-row"><div class="cart-row__img">' + ICONS.kaffee_placeholder + '</div><div><b>' + esc(item.name) + '</b><span>' + money(item.price) + '</span></div></div>';
    }).join('');
  }
  var total = CART.reduce(function(s,i){ return s + i.price; }, 0);
  qs('#cartTotal').textContent = money(total);
  qs('#cartCount').textContent = String(CART.length);
  qs('#cartCount').classList.toggle('is-empty', CART.length === 0);
}
function addToCart(name, price){
  CART.push({ name: name, price: price });
  renderCart();
  var toggle = qs('[data-cart-toggle]');
  qs('#cartPanel').classList.add('is-open');
  qs('#cartBackdrop').classList.add('is-open');
}

/* ---------- Café-Formular (simuliert) ---------- */
function initCafeForm(){
  var form = qs('#cafeForm');
  if (!form) return;
  form.addEventListener('submit', function(e){
    e.preventDefault();
    var name = qs('#cafeName').value.trim() || 'euer Café';
    qs('#cafeSuccessName').textContent = name;
    form.hidden = true;
    qs('#cafeSuccess').hidden = false;
    qs('#cafeSuccess').focus();
  });
}

document.addEventListener('DOMContentLoaded', function(){
  initChrome();
  initCafeForm();
  renderCart();
  qsa('[data-cat-link]').forEach(function(el){ /* links already point to hashes, nothing to wire */ });
  window.addEventListener('hashchange', route);
  route();
});
})();
"""
JS = JS.replace("ICONS.kaffee_placeholder", json.dumps(ICONS["kaffee"]))
print(len(JS), "JS chars")

# ------------------------------------------------------------ HTML ----
HEADER = """
<div class="proto-bar">Klick-Prototyp mit <b>Beispieldaten</b> &middot; kein Live-Shop &middot; simulierte Funktionen sind im Text gekennzeichnet</div>
<header class="site-header">
  <div class="container site-header__row">
    <button class="burger" data-menu-toggle aria-expanded="false" aria-label="Menü öffnen">__IC_MENU__</button>
    <a class="logo" href="#/" aria-label="PUCKWERK Startseite">__WORDMARK__</a>
    <nav class="main-nav" aria-label="Hauptnavigation">
      <a href="#/kaffee" data-nav="kaffee">Kaffee</a>
      <a href="#/zubehoer" data-nav="zubehoer">Zubehör</a>
      <a href="#/fuer-cafes" data-nav="fuer-cafes">Für Cafés</a>
    </nav>
    <div class="header-actions">
      <button class="icon-btn" data-search-toggle aria-expanded="false" aria-label="Suche öffnen">__IC_SEARCH__</button>
      <button class="icon-btn" data-cart-toggle aria-expanded="false" aria-label="Warenkorb öffnen">__IC_CART__<span class="icon-btn__count" id="cartCount">0</span></button>
    </div>
  </div>
</header>

<div class="panel-backdrop" id="searchBackdrop"></div>
<div class="search-panel" id="searchPanel" role="dialog" aria-label="Suche">
  <form class="container search-panel__row" id="searchForm">
    <span>__IC_SEARCH__</span>
    <input type="search" placeholder="Nach Tamper, Kaffee, Durchmesser suchen …" aria-label="Suchbegriff">
    <button type="button" class="icon-btn" data-close aria-label="Suche schließen">__IC_CLOSE__</button>
  </form>
  <p class="search-note" id="searchNote">Die Suche ist in diesem Prototyp simuliert und liefert keine echten Ergebnisse.</p>
</div>

<div class="panel-backdrop" id="cartBackdrop"></div>
<aside class="cart-panel" id="cartPanel" role="dialog" aria-label="Warenkorb">
  <div class="cart-panel__head"><h3>Warenkorb</h3><button class="icon-btn" data-close aria-label="Warenkorb schließen">__IC_CLOSE__</button></div>
  <div class="cart-panel__body" id="cartBody"></div>
  <div class="cart-panel__foot">
    <p class="small muted" style="margin:0 0 12px">Beispielinhalt – der Warenkorb ist in diesem Prototyp simuliert.</p>
    <div class="cart-panel__total"><span>Zwischensumme</span><span id="cartTotal">0,00 €</span></div>
    <button class="btn btn--primary btn--block" disabled>Zur Kasse (simuliert)</button>
  </div>
</aside>

<div class="panel-backdrop" id="menuBackdrop"></div>
<nav class="mobile-nav" id="mobileNav" aria-label="Mobile Navigation">
  <div class="mobile-nav__head"><span class="eyebrow" style="margin:0">Menü</span><button class="icon-btn" data-close aria-label="Menü schließen">__IC_CLOSE__</button></div>
  <ul>
    <li><a href="#/kaffee" data-nav="kaffee" data-close>Kaffee</a></li>
    <li><a href="#/zubehoer" data-nav="zubehoer" data-close>Zubehör</a></li>
    <li><a href="#/fuer-cafes" data-nav="fuer-cafes" data-close>Für Cafés</a></li>
  </ul>
</nav>
"""

FOOTER = """
<footer class="site-footer">
  <div class="container footer-grid">
    <div class="footer-brand">
      __WORDMARK_LIGHT__
      <p>Kaffee und Siebträger-Zubehör für Zuhause – und zuverlässiger Nachschub für Cafés in Regensburg und Umgebung.</p>
    </div>
    <div><h4>Sortiment</h4>
      <a href="#/kaffee">Kaffee</a><a href="#/zubehoer">Zubehör</a><a href="#/fuer-cafes">Für Cafés</a>
    </div>
    <div><h4>Service</h4>
      <a href="#/fuer-cafes">Bedarf anfragen</a><a href="#/">Versand &amp; Rückgabe*</a><a href="#/">Kontakt*</a>
    </div>
    <div><h4>Rechtliches</h4>
      <a href="#/">Impressum*</a><a href="#/">Datenschutz*</a><a href="#/">AGB*</a>
    </div>
  </div>
  <div class="container footer-bottom">
    <span>&copy; 2026 PUCKWERK &middot; Regensburg</span>
    <span>* Platzhalter-Link im Prototyp</span>
  </div>
</footer>
"""
HOME = """
<section data-route="home">
  <div class="hero">
    <div class="container hero__grid">
      <div class="hero__content">
        <p class="eyebrow">Kaffee &amp; Zubehör aus Regensburg</p>
        <h1>Guter Espresso beginnt an der Werkbank.</h1>
        <p class="hero__text">Sorgfältig ausgewähltes Siebträger-Zubehör und Kaffee für zu Hause. Für Cafés in Regensburg und Umgebung sorgen wir zusätzlich dafür, dass am Tresen nie der Nachschub ausgeht.</p>
        <div class="hero__actions">
          <a class="btn btn--primary" href="#/zubehoer">Kaffee &amp; Zubehör entdecken</a>
          <a class="btn btn--outline" href="#/fuer-cafes">Für Cafés in Regensburg</a>
        </div>
      </div>
      <div class="hero__media">__PHOTO_HERO__</div>
    </div>
  </div>

  <div class="section section--line">
    <div class="container">
      <div class="section-head"><h2>Das Sortiment</h2><a class="link" href="#/zubehoer">Alles ansehen __IC_ARROW__</a></div>
      <div class="cat-grid">
        <a class="cat" href="#/zubehoer?kategorie=tamper">__IC_TAMPER_CAT__<div><b>Tamper</b><span>4 Größen, 53–58,5 mm</span></div></a>
        <a class="cat" href="#/zubehoer?kategorie=verteiler">__IC_VERTEILER_CAT__<div><b>Verteiler &amp; Dosierung</b><span>WDT-Verteiler, Dosierringe</span></div></a>
        <a class="cat" href="#/zubehoer?kategorie=siebe">__IC_SIEBE_CAT__<div><b>Siebe</b><span>Puck Screens, 54/58 mm</span></div></a>
        <a class="cat" href="#/kaffee">__IC_KAFFEE_CAT__<div><b>Kaffee</b><span>Espresso, Filter, Allrounder</span></div></a>
        <a class="cat" href="#/zubehoer?kategorie=tassen,stationen">__IC_TASSEN_CAT__<div><b>Tassen &amp; Stationen</b><span>Für den Tresen und die Werkbank</span></div></a>
      </div>
    </div>
  </div>

  <div class="section section--line">
    <div class="container">
      <div class="b2b-teaser">
        <div>
          <p class="eyebrow">Für Cafés</p>
          <h2>Wenn am Tresen der Nachschub knapp wird</h2>
          <p class="lead" style="margin-bottom:0">Ein kurzes Gespräch reicht: Schildert uns euren Bedarf an Kaffee oder Zubehör, wir stimmen verfügbare Produkte und Konditionen ab. PUCKWERK unterstützt aktuell Cafés in Regensburg und Umgebung beim laufenden Nachschub.</p>
        </div>
        <a class="btn btn--primary" href="#/fuer-cafes">Für Cafés in Regensburg __IC_ARROW__</a>
      </div>
    </div>
  </div>

  <div class="section">
    <div class="container story">
      <div>
        <p class="eyebrow">Werkbank-Prinzip</p>
        <h2>Entstanden aus einer einfachen Beobachtung</h2>
        <p class="lead">Die beste Siebträgermaschine bringt wenig, wenn Zubehör und Kaffee nicht zusammenpassen. Seit 2019 wählen wir deshalb nur aus, was sich in der täglichen Arbeit an der Werkbank bewährt – und helfen seit Kurzem auch Cafés in Regensburg dabei, zuverlässig nachzubestellen.</p>
        <p class="small muted">Platzhalter-Text zur Gründungsgeschichte – bitte vor Veröffentlichung mit den echten Angaben abgleichen.</p>
      </div>
      <blockquote>&bdquo;Ein gleichmäßiger Puck ist die halbe Miete. Der Rest ist das richtige Werkzeug zur richtigen Zeit.&ldquo;</blockquote>
    </div>
  </div>
</section>
"""
print("home ok")

def filter_group_html(key, label, options):
    opts = "".join(
        '<label class="filter-opt"><input type="checkbox" value="%s" name="%s"><span>%s</span></label>' % (val, key, lab)
        for val, lab in options
    )
    return '<div class="filter-group" data-filter-group="%s"><b>%s</b>%s</div>' % (key, label, opts)

def shop_section(route_key, title, intro, filter_groups, sort_options):
    filters_html = "".join(filter_group_html(k, l, o) for (k, l, o) in filter_groups)
    sort_html = "".join('<option value="%s">%s</option>' % (v, l) for v, l in sort_options)
    return """
<section data-route="%(route)s">
  <div class="section">
    <div class="container">
      <p class="eyebrow">Shop</p>
      <h1 style="margin-bottom:10px">%(title)s</h1>
      <p class="lead" style="margin-bottom:30px">%(intro)s</p>
      <div class="shop-layout">
        <div class="panel-backdrop" id="filterBackdrop-%(route)s"></div>
        <aside class="filters" id="filters-%(route)s" aria-label="Filter">
          <div style="display:flex;justify-content:space-between;align-items:center">
            <b class="eyebrow" style="margin:0">Filtern</b>
            <button class="icon-btn" data-close aria-label="Filter schließen" style="display:none">__IC_CLOSE__</button>
          </div>
          %(filters)s
          <button type="button" class="link filter-reset">Filter zurücksetzen</button>
          <button type="button" class="btn btn--primary filter-apply" data-close>Ergebnisse anzeigen</button>
        </aside>
        <div>
          <div class="shop-toolbar">
            <button type="button" class="btn btn--ghost btn--sm filter-toggle" data-filter-toggle="%(route)s">Filtern __IC_ARROW__</button>
            <span class="shop-count">0 Produkte</span>
            <div class="sort"><label class="visually-hidden" for="sort-%(route)s">Sortieren</label>
              <select id="sort-%(route)s">%(sort)s</select>
            </div>
          </div>
          <div class="grid"></div>
          <p class="empty-state" hidden>Keine Produkte zu dieser Filterkombination. Filter zurücksetzen, um das ganze Sortiment zu sehen.</p>
        </div>
      </div>
    </div>
  </div>
</section>
""" % {"route": route_key, "title": title, "intro": intro, "filters": filters_html, "sort": sort_html}

ZUBEHOER = shop_section(
    "zubehoer", "Zubehör",
    "Werkzeug für den Siebträger – nach Kategorie oder Durchmesser filterbar, damit es wirklich auf eure Maschine passt.",
    [
        ("kategorie", "Kategorie", [("tamper","Tamper"),("verteiler","Verteiler &amp; Dosierung"),("siebe","Siebe"),("stationen","Stationen"),("tassen","Tassen"),("zubehoer-klein","Kleinteile")]),
        ("durchmesser", "Siebträger-Durchmesser", [("53","53 mm"),("54","54 mm"),("58","58 mm"),("585","58,5 mm")]),
    ],
    [("name","Empfehlung"),("preis-auf","Preis aufsteigend"),("preis-ab","Preis absteigend")]
)

KAFFEE = shop_section(
    "kaffee", "Kaffee",
    "Eigene Röstungen für Espresso, Filter und French Press – nach Zubereitungsart oder Röstgrad filterbar.",
    [
        ("zubereitung", "Zubereitungsart", [("espresso","Espresso"),("filter","Filter / Pour-over"),("frenchpress","French Press"),("allrounder","Allrounder")]),
        ("roestgrad", "Röstgrad", [("hell","Hell"),("mittel","Mittel"),("mittel-dunkel","Mittel-Dunkel"),("dunkel","Dunkel")]),
    ],
    [("name","Empfehlung"),("preis-auf","Preis aufsteigend"),("preis-ab","Preis absteigend")]
)
print("shop sections ok")

PDP = """
<section data-route="produkt">
  <div class="section">
    <div class="container">
      <nav class="breadcrumbs" aria-label="Brotkrümelnavigation"></nav>
      <div class="pdp-grid">
        <div class="gallery">
          <div class="gallery__main"></div>
          <div class="gallery__thumbs"></div>
        </div>
        <div class="pdp-sticky">
          <div class="pdp-head">
            <p class="eyebrow"></p>
            <h1></h1>
          </div>
          <div class="pdp-price-row"><span class="pdp-price"></span></div>
          <p class="avail"><span class="avail__dot"></span><span></span></p>
          <div class="option-group" hidden><b></b><div class="swatches"></div></div>
          <div class="pdp-buy">
            <button type="button" class="btn btn--primary btn--block" data-buy>In den Warenkorb</button>
          </div>
          <p class="pdp-desc lead"></p>
          <table class="specs"><tbody></tbody></table>
          <p class="example-note">__IC_CHECK_SM__ Die Angaben oben sind Beispieldaten für den Prototyp – bitte vor Veröffentlichung mit den echten Produktdaten abgleichen.</p>

          <details class="accordion" open>
            <summary>Versand &amp; Lieferzeit</summary>
            <div class="acc-body">Versandangaben folgen, sobald Logistik und Lager final abgestimmt sind. Im Prototyp nicht hinterlegt.</div>
          </details>
          <details class="accordion">
            <summary>Pflege &amp; Lagerung</summary>
            <div class="acc-body">Allgemeiner Platzhaltertext – produktspezifische Pflegehinweise ergänzen wir mit den echten Produktdaten.</div>
          </details>
        </div>
      </div>
    </div>
  </div>
  <div class="mobile-buybar">
    <span class="pdp-price"></span>
    <button type="button" class="btn btn--primary" data-buy>In den Warenkorb</button>
  </div>
</section>
"""
print("pdp ok")

CAFES = """
<section data-route="fuer-cafes">
  <div class="cafe-hero">
    <div class="container">
      <p class="eyebrow">Für Cafés &middot; Pilot Regensburg</p>
      <h1>Nachschub, der ankommt, bevor er fehlt.</h1>
      <p class="lead">PUCKWERK beliefert aktuell Cafés in Regensburg und Umgebung mit Zubehör und Kaffee. Worüber ihr mit uns sprechen könnt:</p>
      <div class="topic-grid">
        <div class="topic"><b>Zubehör für den laufenden Betrieb</b><p>Tamper, Siebe, Verteiler und Ersatzteile – abgestimmt auf eure Maschinen.</p></div>
        <div class="topic"><b>Kaffee</b><p>Röstungen für Espresso und Filter, auch probeweise in kleineren Mengen.</p></div>
        <div class="topic"><b>Kurzfristige Engpässe</b><p>Wenn am Tresen unerwartet etwas ausgeht, sprecht uns direkt an.</p></div>
      </div>
    </div>
  </div>

  <div class="section section--line">
    <div class="container">
      <p class="eyebrow">Ablauf</p>
      <h2 style="margin-bottom:24px">In drei Schritten zum Nachschub</h2>
      <div class="steps">
        <div class="step"><span class="step__num">1</span><b>Bedarf schildern</b><p>Kurz beschreiben, was gebraucht wird – über das Formular, keine Vorlaufzeit nötig.</p></div>
        <div class="step"><span class="step__num">2</span><b>Produkte &amp; Konditionen abstimmen</b><p>Wir melden uns und sprechen gemeinsam durch, was verfügbar ist und zu welchen Konditionen.</p></div>
        <div class="step"><span class="step__num">3</span><b>Nachschub planen</b><p>Danach legen wir fest, wie und wie oft der nächste Nachschub laufen soll.</p></div>
      </div>
    </div>
  </div>

  <div class="section">
    <div class="container">
      <div class="section-head"><div><p class="eyebrow">Jetzt anfragen</p><h2 style="margin:0">Bedarf anfragen</h2></div></div>
      <form class="cafe-form" id="cafeForm">
        <div class="field-row">
          <div class="field"><label for="cafeName">Café</label><input id="cafeName" type="text" required autocomplete="organization"></div>
          <div class="field"><label for="cafeOrt">Ort</label><input id="cafeOrt" type="text" required placeholder="z. B. Regensburg" autocomplete="address-level2"></div>
        </div>
        <div class="field"><label for="cafeMail">E-Mail</label><input id="cafeMail" type="email" required autocomplete="email"></div>
        <div class="field"><label for="cafeBedarf">Aktueller Bedarf</label><textarea id="cafeBedarf" rows="4" required placeholder="z. B. 2 Tamper 58 mm, Kaffee für ca. 2 Wochen …"></textarea></div>
        <button class="btn btn--primary btn--block" type="submit">Bedarf anfragen</button>
        <p class="form-note">Simuliert: In der echten Website würde diese Anfrage per E-Mail oder CRM-Eintrag bei PUCKWERK ankommen. Keine Daten werden hier wirklich gesendet.</p>
      </form>
      <div class="cafe-form form-success" id="cafeSuccess" hidden tabindex="-1">
        __IC_CHECK__
        <div><b>Danke, <span id="cafeSuccessName"></span>!</b><p style="margin:6px 0 0">Das war's – diese Bestätigung ist im Prototyp simuliert. In echt meldet sich PUCKWERK zeitnah zurück, um Produkte und Konditionen zu besprechen.</p></div>
      </div>
    </div>
  </div>
</section>
"""
print("cafes ok")

# --------------------------------------------------------- ASSEMBLY ----
DOC = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PUCKWERK &ndash; Kaffee &amp; Zubehör</title>
<meta name="description" content="PUCKWERK: Kaffee und Siebträger-Zubehör für Zuhause und Cafés.">
<style>""" + CSS + """</style>
</head>
<body>
""" + HEADER + """
<main>
""" + HOME + ZUBEHOER + KAFFEE + PDP + CAFES + """
</main>
""" + FOOTER + """
<script>""" + JS + """</script>
</body>
</html>
"""

REPL = {
    "__WORDMARK__": WORDMARK,
    "__WORDMARK_LIGHT__": WORDMARK,
    "__PHOTO_HERO__": photo_html("Siebträger-Station am Tresen, Hände bei der Zubereitung, warmes Arbeitslicht"),
    "__IC_MENU__": ic("menu"),
    "__IC_SEARCH__": ic("search"),
    "__IC_CART__": ic("cart"),
    "__IC_CLOSE__": ic("close"),
    "__IC_ARROW__": ic("arrow", "ic"),
    "__IC_CHECK__": ic("check"),
    "__IC_CHECK_SM__": ic("check", "ic-sm"),
    "__IC_TAMPER_CAT__": ic("tamper", "cat__ico"),
    "__IC_VERTEILER_CAT__": ic("verteiler", "cat__ico"),
    "__IC_SIEBE_CAT__": ic("siebe", "cat__ico"),
    "__IC_KAFFEE_CAT__": ic("kaffee", "cat__ico"),
    "__IC_TASSEN_CAT__": ic("tassen", "cat__ico"),
}
for k, v in REPL.items():
    DOC = DOC.replace(k, v)

remaining = [k for k in REPL if k in DOC]
assert not remaining, "unresolved markers: %s" % remaining

OUT = os.path.join(HERE, "puckwerk-werkbank.html")
open(OUT, "w", encoding="utf-8").write(DOC)
print("WROTE", OUT, len(DOC), "bytes")






