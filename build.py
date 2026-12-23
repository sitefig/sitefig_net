"""Builds sitefig.net into docs/ (GitHub Pages). Run: python3 -I build.py

Sources: offers.json, content/landing.json, content/blog/*.md, content/checklist.json and
the audits, rules and verified legal entries of peerreview (PEERREVIEW_DIR, default ../peerreview).
Copied on 2026-12-18 from sitefig-commercial/launch/site/build.py and changed to describe the
product as it runs today: a hosted connector at app.sitefig.net/mcp, not a local package.
Optional CONTACT_EMAIL puts a mail address on /contact/.
The build fails on a second h1, a skipped heading level, a duplicate id or an em dash.
"""
import csv
import hashlib
import html
import json
import re
import shutil
import sys
from pathlib import Path

import yaml

import os

HERE = Path(__file__).resolve().parent
PEER = Path(os.environ.get("PEERREVIEW_DIR", HERE.parent / "peerreview"))
DIST = HERE / "docs"
APP = "https://app.sitefig.net"
CONTACT = os.environ.get("CONTACT_EMAIL", "")
OFFERS = json.loads((HERE / "offers.json").read_text())
BASE = "https://www.sitefig.net"
BY = {o["id"]: o for o in OFFERS["offers"]}
WEEK = int(sys.argv[sys.argv.index("--week") + 1]) if "--week" in sys.argv else 99
e = lambda s: html.escape(str(s), quote=True)
ASSETS = HERE / "assets"



def icon(name):
    svg = (ASSETS / "icons" / f"{name}.svg").read_text()
    inner = re.search(r">\s*(<(?:path|circle|rect|line|polyline|polygon|ellipse).*)</svg>", svg, re.S)[1]
    return f'<svg class="icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{inner.strip()}</svg>'


WORDS = {
    "en": {"skip": "Skip to main content", "main": "Main", "footer": "Footer", "vat": "Prices include VAT."},
    "nl": {"skip": "Ga naar de inhoud", "main": "Hoofdmenu", "footer": "Voettekst", "vat": "Prijzen zijn inclusief btw."},
    "fr": {"skip": "Aller au contenu", "main": "Menu principal", "footer": "Pied de page", "vat": "Les prix incluent la TVA."},
}
NAV = [("/pricing/", "Pricing"), ("/checks/", "Checks"), ("/blog/", "Blog"), ("/connect/", "Connect"), ("https://docs.sitefig.net/", "Docs"), (f"{APP}/login/", "Log in")]
MODULE_LINKS = [("/seo/", "SEO"), ("/content/", "Content quality"), ("/qa/", "Quality assurance"), ("/accessibility/", "Accessibility"),
                ("/privacy-audit/", "Privacy audit"), ("/security/", "Security"), ("/ai-readiness/", "AI readiness")]
FOOT = MODULE_LINKS + [("/go-live/", "Go-live check"), ("/watch/", "Watch"), ("/evidence/", "Evidence"), ("/portfolio/", "Enterprise"),
        ("/checklist/", "Checklist"), ("/your-data/", "What we keep"), (f"{APP}/privacy/", "Privacy"), (f"{APP}/terms/", "Terms"), ("/contact/", "Contact")]
# Google Tag Manager, as the owner supplied it (2026-12-18).
GTM = """<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-TBBNJP25"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
</script>"""
MENU_JS = """<script>
(function(){var b=document.querySelector('.menu-btn'),p=document.getElementById('site-menu'),h=document.querySelector('header.top');if(!b||!p)return;
var x=p.querySelector('.menu-close'),shell=p.parentNode;
b.hidden=false;h.classList.add('menu-on');
function set(o){p.hidden=!o;b.setAttribute('aria-expanded',String(o));
[].forEach.call(shell.children,function(n){if(n!==p){if(o)n.setAttribute('inert','');else n.removeAttribute('inert')}});
document.documentElement.style.overflow=o?'hidden':'';
if(o){p.scrollTop=0;x.focus()}}
function shut(){set(false);b.focus()}
b.addEventListener('click',function(){set(true)});
x.addEventListener('click',shut);
p.addEventListener('click',function(e){if(e.target.closest('a'))set(false)});
document.addEventListener('keydown',function(e){if(p.hidden)return;
if(e.key==='Escape'){shut();return}
if(e.key==='Tab'){var f=p.querySelectorAll('a[href],button'),a=f[0],z=f[f.length-1];
if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}});
matchMedia('(min-width:48rem)').addEventListener('change',function(m){if(m.matches)set(false)});
})();
</script>"""
SITEMAP = []
LIVE_CHECKS = []
CSS_NAME = "site.css"
SQ = '<span aria-hidden="true"><i class="sq"></i><i class="sq"></i></span>'


def start_form(kind):
    """Domain box: in the header bar on desktop, in its own box under the header on phones (never inside the hamburger). Works without JavaScript (plain GET to the app); START_JS checks the address first. The app reads ?site= (app/src/shared/prepare.ts) and keeps www. as part of the name."""
    i = f"domain-{kind}"
    return (f'<form class="start start--{kind}" action="{APP}/signup/" method="get" novalidate>'
            f'<label class="sr-only" for="{i}">Your website address</label>'
            f'<input id="{i}" class="field start-input" name="site" type="text" inputmode="url" autocapitalize="none" autocomplete="off" spellcheck="false" placeholder="Enter yourdomain.com here" aria-describedby="{i}-msg">'
            f'<button class="btn" data-size="sm" type="submit">Start free</button>'
            f'<p id="{i}-msg" class="start-msg" role="status" hidden></p></form>')


START_JS = r"""<script>
(function(){
var FIX={con:'com',cmo:'com',ocm:'com',comm:'com',vom:'com',ney:'net',ner:'net',ogr:'org',orgg:'org'};
function check(raw){
 var s=raw.trim().toLowerCase(),note='';
 if(!s)return{err:'Enter your website address, for example yourdomain.com.'};
 if(s.indexOf('@')>-1)return{err:'That looks like an email address. Enter the site address, for example yourdomain.com.'};
 if(/\s/.test(s))return{err:'Remove the spaces. Enter one address, for example yourdomain.com.'};
 s=s.replace(/^[a-z][a-z0-9+.-]*:\/+/,'');
 s=s.split(/[\/?#]/)[0];
 if(/:\d+$/.test(s)){s=s.replace(/:\d+$/,'');note='We left out the port number. '}
 if(s.indexOf(':')>-1)return{err:'That address has a stray colon. Enter it like yourdomain.com.'};
 if(s.indexOf(',')>-1)return{err:'Use a dot, not a comma, between the parts of the address.'};
 s=s.replace(/\.+$/,'');
 if(!s)return{err:'Enter your website address, for example yourdomain.com.'};
 if(/^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$/.test(s))return{err:'Enter a domain name such as yourdomain.com, not an IP address.'};
 if(s==='localhost'||/\.(local|internal|test|invalid|localhost)$/.test(s))return{err:'That address is not on the public internet. Enter a public domain.'};
 var h;try{h=new URL('http://'+s).hostname}catch(e){return{err:'That is not a valid address. Use letters, digits, hyphens and dots, for example yourdomain.com.'}}
 if(h.length>253)return{err:'That address is too long.'};
 var parts=h.split('.');
 if(parts.length<2)return{err:'Add the ending of the address, for example .com or .be.'};
 for(var i=0;i<parts.length;i++){var p=parts[i];
  if(!p)return{err:'There are two dots in a row. Check the address.'};
  if(p.length>63)return{err:'One part of the address is too long.'};
  if(!/^[a-z0-9-]+$/.test(p))return{err:'Use letters, digits and hyphens only. No underscores or symbols.'};
  if(p.charAt(0)==='-'||p.charAt(p.length-1)==='-')return{err:'A part of the address cannot start or end with a hyphen.'}}
 var tld=parts[parts.length-1];
 if(FIX[tld]){parts[parts.length-1]=FIX[tld];return{fix:parts.join('.'),note:'We changed .'+tld+' to .'+FIX[tld]+'. Check it, then press Start free again.'}}
 if(!/^([a-z]{2,}|xn--[a-z0-9-]+)$/.test(tld))return{err:'The ending of the address should be letters, for example .com or .be.'};
 return{ok:h,note:note};
}
[].forEach.call(document.querySelectorAll('form.start'),function(f){
 var inp=f.querySelector('input'),msg=f.querySelector('.start-msg');
 function show(t,bad){msg.hidden=!t;msg.textContent=t?(bad?'Check the address: ':'')+t:'';msg.classList.toggle('is-bad',!!bad);if(bad){inp.setAttribute('aria-invalid','true')}else{inp.removeAttribute('aria-invalid')}}
 inp.addEventListener('input',function(){show('',false)});
 f.addEventListener('submit',function(e){
  var r=check(inp.value);
  if(r.err){e.preventDefault();show(r.err,true);inp.focus();return}
  if(r.fix){e.preventDefault();inp.value=r.fix;show(r.note,false);inp.focus();return}
  show(r.note||'',false);inp.value=r.ok;
 });
});
})();
</script>"""


def links(items, path):
    cur = lambda href: ' aria-current="page"' if href == path else ""
    return "".join(f'<li><a href="{h}"{cur(h)}>{e(t)}</a></li>' for h, t in items)


def win(label, inner, cls=""):
    return f'<section class="bev {cls}"><div class="tb"><span>{e(label)}</span>{SQ}</div>{inner}</section>'


def doc(label, inner):
    return win(label, f'<div class="doc">{inner}</div>')


def page(path, title, desc, body, lang="en", index=True):
    w = WORDS[lang]
    # Relative asset links work from a folder on disk and from any path; the 404 page is served at any depth, so it keeps the root.
    rel = "/" if path.endswith(".html") else "../" * len([x for x in path.split("/") if x])
    nav_lang = "" if lang == "en" else ' lang="en"'
    menu = links(NAV, path).replace("<a ", "<a" + nav_lang + " ")
    foot = links(FOOT, path).replace("<a ", "<a" + nav_lang + " ")
    menu_site = links(NAV, path).replace("<a ", "<a" + nav_lang + " ")
    menu_mods = links(MODULE_LINKS, path).replace("<a ", "<a" + nav_lang + " ")
    html_doc = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} - sus.bot</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}{path if not path.endswith('.html') else '/'}">
{GTM}
<link rel="icon" href="{rel}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{rel}{CSS_NAME}">
<link rel="preload" href="{rel}fonts/space-grotesk-600-latin.woff2" as="font" type="font/woff2" crossorigin>
{'' if index else '<meta name="robots" content="noindex">'}
</head>
<body>
<a class="skip" href="#main">{w['skip']}</a>
<div class="shell">
<header class="bev top"><a class="brand" href="/"><i aria-hidden="true"></i>sitefig</a>
<button type="button" class="menu-btn" aria-expanded="false" aria-controls="site-menu" hidden><span class="bars" aria-hidden="true"></span><span class="menu-label">Menu</span></button>
<nav aria-label="{w['main']}"><ul class="nav">{menu}<li class="nav-start">{start_form("head")}</li></ul></nav></header>
<div class="bev start-box">{start_form("box")}</div>
<div id="site-menu" class="bev menu-panel" role="dialog" aria-modal="true" aria-label="Menu" hidden><div class="tb"><span>Menu</span><button type="button" class="menu-close">Close</button></div><div class="pad">
<nav aria-label="Site"><ul class="menu-list">{menu_site}</ul></nav>
<p class="menu-group">Modules</p>
<nav aria-label="Modules"><ul class="menu-list">{menu_mods}</ul></nav></div></div>
<main id="main" tabindex="-1">
{body}
</main>
<footer class="foot"><span>Sitefig SARL-S · 38, rue des Eglantiers, L-8227 Mamer, Luxembourg · © 2026 · {w['vat']}</span><nav aria-label="{w['footer']}"><ul class="nav">{foot}</ul></nav></footer>
</div>
{MENU_JS}
{START_JS}
</body>
</html>
"""
    html_doc = "".join(part if part.startswith("<pre") else PLACEHOLDER.sub("the affected item", part)
                       for part in re.split(r"(<pre.*?</pre>)", html_doc, flags=re.S))
    levels = [int(x) for x in re.findall(r"<h([1-6])[ >]", html_doc)]
    ids = re.findall(r' id="([^"]+)"', html_doc)
    problems = []
    if levels.count(1) != 1:
        problems.append("needs exactly one h1")
    if any(b - a > 1 for a, b in zip(levels, levels[1:])):
        problems.append("skips a heading level")
    if len(ids) != len(set(ids)):
        problems.append("has a duplicate id")
    if "—" in html_doc:
        problems.append("has an em dash")
    if problems:
        sys.exit(f"{path}: {', '.join(problems)}")
    out = DIST / path.lstrip("/") if path.endswith(".html") else DIST / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html_doc)
    if index:
        SITEMAP.append(path)


def start(plan):
    return f"{APP}/signup/"


def price_text(o):
    if o["id"] == "free":
        return "0 EUR"
    if "once" in o and o["once"]:
        return f"{o['once']} EUR once"
    if "month" not in o:
        return "Ask sales"
    return f"{o['month']:,} EUR per domain a month, or {o['year']:,} EUR per domain a year"


CTA = {"en": ("Check your site free", "Choose {}", "See all prices"),
       "nl": ("Controleer je site gratis", "Kies {}", "Bekijk alle prijzen (Engels)"),
       "fr": ("Vérifier votre site gratuitement", "Choisir {}", "Voir tous les prix (en anglais)")}


def cta(plan, lang="en"):
    # Billing for the paid offers is not switched on: say so, and offer the free account that exists.
    soon = ""
    return f'<span class="actions">{soon}<a class="btn" href="{start(plan)}">{e(CTA[lang][0])}</a></span>'




RELEASED = set()


def inline(text):
    parts = re.split(r"(`[^`]+`|\[[^\]]+\]\([^)\s]+\)|\*\*[^*]+\*\*)", text)
    out = ""
    for p in parts:
        link = re.fullmatch(r"\[([^\]]+)\]\(([^)\s]+)\)", p)
        if p.startswith("`") and p.endswith("`") and len(p) > 1:
            out += f"<code>{e(p[1:-1])}</code>"
        elif link:
            href = link[2] if link[2].startswith(("/", "https://")) else "#"
            later = re.fullmatch(r"/blog/([a-z0-9-]+)/", href)
            out += e(link[1]) if later and later[1] not in RELEASED else f'<a href="{e(href)}">{e(link[1])}</a>'
        elif p.startswith("**") and p.endswith("**"):
            out += f"<strong>{e(p[2:-2])}</strong>"
        else:
            out += e(p)
    return out


def code(text, label):
    return f'<pre class="ins" tabindex="0" role="region" aria-label="{e(label)}"><code>{e(text.rstrip())}</code></pre>'


def markdown(md):
    out, lst, para, fence, n = [], None, [], None, 0

    def flush():
        nonlocal lst, para
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
        if lst:
            out.append(f"<{lst[0]}>" + "".join(f"<li>{inline(i)}</li>" for i in lst[1]) + f"</{lst[0]}>")
        lst, para = None, []

    for line in md.splitlines():
        if fence is not None:
            if line.startswith("```"):
                n += 1
                out.append(code("\n".join(fence), f"Code example {n}"))
                fence = None
            else:
                fence.append(line)
            continue
        item = re.match(r"\s*(-|\d+\.)\s+(.*)", line)
        head = re.match(r"(#{2,3}) (.*)", line)
        if line.startswith("```"):
            flush()
            fence = []
        elif head:
            flush()
            out.append(f"<h{len(head[1])}>{inline(head[2])}</h{len(head[1])}>")
        elif item:
            kind = "ul" if item[1] == "-" else "ol"
            if para or (lst and lst[0] != kind):
                flush()
            lst = lst or (kind, [])
            lst[1].append(item[2])
        elif not line.strip():
            flush()
        else:
            if lst:
                lst[1][-1] += " " + line.strip()
            else:
                para.append(line.strip())
    flush()
    return "\n".join(out)


def front(path):
    m = re.match(r"---\n(.*?)\n---\n(.*)", path.read_text(), re.S)
    meta = dict(line.split(":", 1) for line in m[1].splitlines() if ":" in line)
    return {k.strip(): v.strip().strip('"') for k, v in meta.items()}, m[2]


# ------------------------------------------------------------------ data from peerreview
def load():
    audits = yaml.safe_load((PEER / "audits.yaml").read_text())["audits"]
    rules = {}
    for f in (PEER / "rules").glob("*/*.yaml"):
        d = yaml.safe_load(f.read_text())
        if isinstance(d, dict) and d.get("audit"):
            rules.setdefault(d["audit"], []).append(d)
    legal = {}
    for f in (PEER / "standards" / "frameworks").glob("*.yaml"):
        for x in yaml.safe_load(f.read_text()) or []:
            if x.get("verification", {}).get("status") == "verified" and x.get("enabled", True):
                legal[x["id"]] = x
    mapping = {}
    for f in (PEER / "standards" / "mapping").glob("*.yaml"):
        d = yaml.safe_load(f.read_text())
        for m in d if isinstance(d, list) else []:
            mapping[m["audit"]] = [legal[r["id"]] for r in m.get("frameworks", []) if r["id"] in legal]
    return audits, rules, mapping


# order in which check pages are released: go-live blockers, then compliance, then the rest
FIRST = ["seo.title", "seo.status_and_redirects", "seo.indexability", "qa.broken_links", "seo.canonical", "seo.robots_txt",
         "seo.sitemap", "security.tls", "security.https_enforcement", "security.mixed_content", "privacy.consent_banner",
         "privacy.cookies", "privacy.trackers", "accessibility.contrast", "accessibility.automated", "security.headers"]
MODULES = {"seo": "Search", "qa": "Quality", "security": "Security", "accessibility": "Accessibility",
           "privacy": "Woman in a patterned blouse at a school office desk, chin resting on her hand, looking at a laptop, a bulletin board with children's drawings behind her.", "ai": "AI readiness"}


def release_week(audits):
    order = [a for a in audits if a["id"] in FIRST]
    order.sort(key=lambda a: FIRST.index(a["id"]))
    rank = {"qa": 0, "privacy": 1, "accessibility": 2, "security": 3, "seo": 4, "ai": 5}
    order += sorted((a for a in audits if a["id"] not in FIRST), key=lambda a: (".conflict." in a["id"], rank[a["module"]]))
    weeks = {a["id"]: 1 + i // 12 for i, a in enumerate(order)}
    # a page must be live by the first week a post or blog links to it
    slugs = {a["id"].replace(".", "-").replace("_", "-"): a["id"] for a in audits}
    refs = [(int(front(f)[0].get("week", 1)), f.read_text()) for f in (HERE / "content" / "blog").glob("*.md")]
    for week, text in refs:
        for slug in re.findall(r"/checks/([a-z0-9-]+)/", text):
            if slug in slugs:
                weeks[slugs[slug]] = min(weeks[slugs[slug]], week)
    return weeks


PLACEHOLDER = re.compile(r"\{[a-z_0-9.]+\}")


def clean(text):
    """Rule texts carry {placeholders} for a real page. Public pages drop those sentences."""
    return " ".join(s for s in re.split(r"(?<=[.!?])\s+", str(text or "").strip()) if not PLACEHOLDER.search(s))


KEYS = {}
FINDER = ('<div id="finder" hidden>' + win("Find a check", '<div class="pad"><label for="q" class="lbl">Find a check</label>'
          '<div class="actions"><input id="q" class="field" type="search" autocomplete="off" spellcheck="false" aria-describedby="q-hint q-status" placeholder="cookie, title, broken, contrast">'
          '<button type="button" id="q-clear" class="btn" data-variant="secondary" hidden>Clear</button></div>'
          '<p id="q-hint" class="mono muted">Type a few letters. Typos are fine.</p><p id="q-status" class="mono" role="status"></p>'
          '<ul id="q-results" class="cells" style="margin:0" hidden></ul></div>') + "</div>")
FINDER_JS = r"""<script>
(function(){
var box=document.getElementById('finder');if(!box)return;box.hidden=false;
var q=document.getElementById('q'),clear=document.getElementById('q-clear'),out=document.getElementById('q-results'),st=document.getElementById('q-status'),all=document.getElementById('by-module');
var norm=function(x){return x.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase()};
var items=[].map.call(all.querySelectorAll('li[data-s]'),function(li){var t=norm(li.getAttribute('data-s'));return{li:li,text:t,words:t.split(/[^a-z0-9]+/).filter(Boolean),name:norm(li.textContent),nameWords:norm(li.textContent).split(/[^a-z0-9]+/).filter(Boolean),mod:li.getAttribute('data-m')}});
function lev(a,b){var m=a.length,n=b.length,d=[],i,j;for(i=0;i<=m;i++)d[i]=[i];for(j=0;j<=n;j++)d[0][j]=j;for(i=1;i<=m;i++)for(j=1;j<=n;j++)d[i][j]=Math.min(d[i-1][j]+1,d[i][j-1]+1,d[i-1][j-1]+(a[i-1]===b[j-1]?0:1));return d[m][n]}
function seq(t,x){var i=0;for(var k=0;k<x.length&&i<t.length;k++)if(x[k]===t[i])i++;return i===t.length}
function near(t,w){var tol=t.length>=9?2:t.length>=4?1:0;return Math.abs(w.length-t.length)<=tol&&lev(t,w)<=tol||t.length>=5&&lev(t,w.slice(0,t.length))<=1}
function score(it,toks){var total=0;for(var i=0;i<toks.length;i++){var t=toks[i],s=0,w;
if(it.text.indexOf(t)>-1){s=3;for(w=0;w<it.words.length;w++)if(it.words[w].indexOf(t)===0){s=4;break}if(it.name.indexOf(t)>-1)s+=3}
else if(t.length>=4){for(w=0;w<it.nameWords.length;w++)if(near(t,it.nameWords[w])){s=4;break}
if(!s)for(w=0;w<it.words.length;w++)if(near(t,it.words[w])){s=2;break}
if(!s&&seq(t,it.name))s=1}
if(!s)return 0;total+=s}return total}
function run(){var v=norm(q.value).trim(),toks=v.split(/\s+/).filter(Boolean);clear.hidden=!v;
if(!toks.length){out.hidden=true;out.textContent='';all.hidden=false;st.textContent='';return}
var hits=[];items.forEach(function(it){var s=score(it,toks);if(s)hits.push([s,it])});
hits.sort(function(a,b){return b[0]-a[0]||(a[1].name<b[1].name?-1:1)});
out.textContent='';hits.slice(0,40).forEach(function(h){var li=document.createElement('li'),a=h[1].li.querySelector('a').cloneNode(true),sm=document.createElement('small');sm.textContent=h[1].mod;li.appendChild(a);li.appendChild(sm);out.appendChild(li)});
out.hidden=!hits.length;all.hidden=true;
st.textContent=hits.length?hits.length+(hits.length===1?' check found':' checks found')+(hits.length>40?', showing the best 40':''):'No check matches "'+q.value.trim()+'". Try fewer or shorter words.'}
q.addEventListener('input',run);
q.addEventListener('keydown',function(e){if(e.key==='Escape'){q.value='';run()}});
clear.addEventListener('click',function(){q.value='';run();q.focus()});
var m=/[?&]q=([^&]*)/.exec(location.search);if(m){q.value=decodeURIComponent(m[1].replace(/\+/g,' '));run()}
})();
</script>"""


def check_pages(audits, rules, mapping):
    weeks = release_week(audits)
    live = []
    for a in audits:
        found = rules.get(a["id"], [])
        if weeks[a["id"]] > WEEK or not found:
            continue
        slug = a["id"].replace(".", "-").replace("_", "-")
        labels = list((a.get("check_labels") or {}).values())
        body = f'<p class="crumb"><a href="/checks/">All checks</a> / {e(MODULES[a["module"]])}</p><h1>{e(a["name"])}: what we check and how to fix it</h1>'
        body += "<h2>What is checked</h2><ul>" + "".join(f"<li>{e(x)}</li>" for x in labels) + "</ul>"
        body += "<h2>Why it matters and what to do</h2>"
        n, seen = 0, set()
        for r in found:
            rep = r.get("report", {})
            cost, todo = clean(rep.get("what_it_costs_you")), clean(rep.get("what_to_do"))
            body += f"<h3>{e(clean(r['title']) or a['name'])}</h3>"
            body += "".join(f"<p>{e(t)}</p>" for t in (cost, todo) if t)
            for s in r.get("solutions") or []:
                key = (s.get("title"), s.get("snippet"))
                if key in seen or PLACEHOLDER.search(str(s.get("title"))):
                    continue
                seen.add(key)
                where = clean(s.get("where"))
                body += f"<p><strong>{e(s.get('title', ''))}</strong>" + (f" in {e(where)}" if where else "") + "</p>"
                if s.get("steps"):
                    body += "<ol>" + "".join(f"<li>{e(clean(x))}</li>" for x in s["steps"] if clean(x)) + "</ol>"
                if s.get("snippet"):
                    n += 1
                    body += code(s["snippet"], f"Code: {s.get('title', 'fix')}, example {n}")
        if mapping.get(a["id"]):
            body += "<h2>Standards and law this relates to</h2><ul>" + "".join(
                f'<li><a href="{e(x["url"])}">{e(x["citation"])}</a>: {e(x["name"])}</li>' for x in mapping[a["id"]][:8]) + "</ul>"
            body += "<p>An automated check cannot show that a site complies. It shows what to look at.</p>"
        first = next((clean(r.get("report", {}).get("what_it_costs_you")) for r in found if clean(r.get("report", {}).get("what_it_costs_you"))), "")
        tail = band("Check your own site.", "free")
        page(f"/checks/{slug}/", f"{a['name']}: check and fix", (first or f"How to check and fix {a['name'].lower()}.")[:150],
             doc("Check", body) + tail)
        live.append((a["module"], a["name"], f"/checks/{slug}/"))
        LIVE_CHECKS.append((a["module"], a["name"], f"/checks/{slug}/"))
        KEYS[f"/checks/{slug}/"] = " ".join([a["name"], MODULES[a["module"]], a["id"].replace(".", " ").replace("_", " "), *labels])
    body = ('<section class="hero stack"><h1>What sus.bot checks</h1>'
            '<p class="lead">Each page explains one check, what a failure costs and how to fix it.</p></section>')
    body += FINDER
    body += '<div id="by-module" class="col" style="gap:var(--space-8)">'
    for key, label in MODULES.items():
        items = [(h, t) for m, t, h in live if m == key]
        if items:
            body += win(f"{label} · {len(items)}", '<ul class="cells">' + "".join(
                f'<li data-s="{e(KEYS[h])}" data-m="{e(label)}"><a href="{h}">{e(t)}</a></li>' for h, t in items) + "</ul>")
    body += "</div>" + FINDER_JS
    page("/checks/", "All checks", "Every check sus.bot runs, with fix steps.", body)
    return len(live), {h for _, _, h in live}


def band(title, plan, lang="en"):
    return (f'<section class="bev band"><div><h2>{e(title)}</h2></div>'
            f'<a class="btn" data-size="lg" href="{start(plan)}">{e(CTA[lang][0])}</a></section>')


def blog():
    posts = []
    for f in sorted((HERE / "content" / "blog").glob("*.md")):
        meta, md = front(f)
        if int(meta.get("week", 1)) <= WEEK:
            posts.append((meta, md))
    RELEASED.update(meta["slug"] for meta, _ in posts)
    for meta, md in posts:
        lang = meta.get("lang", "en")
        body = (f'<p class="crumb"><a href="/blog/"{"" if lang == "en" else " hreflang=" + chr(34) + lang + chr(34)}>Blog</a></p>'
                f"<article><h1>{e(meta['title'])}</h1>{markdown(md)}</article>"
                f"<p class=\"actions\">{cta(meta.get('cta', 'free'), lang)} <a href=\"/pricing/\">{CTA[lang][2]}</a></p>")
        page(f"/blog/{meta['slug']}/", meta["title"], meta["description"], doc("Blog", body), lang)
    body = '<section class="hero stack"><h1>How to launch, watch and document a website.</h1></section><ul class="list">'
    for meta, _ in sorted(posts, key=lambda p: -int(p[0].get("week", 1))):
        lang = f' lang="{meta["lang"]}"' if meta.get("lang", "en") != "en" else ""
        body += (f'<li><article{lang} class="bev"><div class="tb"><span>Blog</span>{SQ}</div><div class="pad"><h2><a href="/blog/{e(meta["slug"])}/">{e(meta["title"])}</a></h2>'
                 f'<p>{e(meta["description"])}</p></div></article></li>')
    page("/blog/", "Blog", "How to launch, watch and document a website.", body + "</ul>")
    return len(posts)


MODS = [("search", "Search", "Titles, canonical tags, redirects, indexability, sitemaps", "/seo/"),
        ("file-text", "Content", "Quality checks on what you publish", "/content/"),
        ("unlink", "Quality", "Broken links, 404 pages, prices that disagree", "/qa/"),
        ("accessibility", "Accessibility", "WCAG checks, page by page", "/accessibility/"),
        ("shield-check", "Privacy", "Consent, cookies and trackers", "/privacy-audit/"),
        ("lock-keyhole", "Security", "TLS, HTTPS, headers, exposed files", "/security/"),
        ("sparkles", "AI readiness", "AI crawlers in robots.txt, llms.txt", "/ai-readiness/")]
MODDATA = json.loads((HERE / "content" / "modules.json").read_text())
ALT = {
    "seo": "Man in a knit sweater and glasses standing at a desk, a large monitor in front of him showing site structure diagrams, colleagues working behind him.",
    "content": "Two colleagues in a bright office look at a laptop together and talk, with a whiteboard, plants and a window behind them.",
    "qa": "Man in a dark hooded top holding a coffee mug and typing on a laptop, a monitor beside him and shelves of shipping boxes behind him.",
    "accessibility": "Woman in an olive shirt typing on a laptop at a wooden desk, a monitor with a chat window next to her, plants and a coffee mug on the desk.",
    "privacy": "Woman at a laptop in a school office, resting her chin on her hand, a bulletin board with notices behind her.",
    "security": "Man in a grey shirt at a desk with two monitors and a keyboard, chin resting on his hand, a server rack in the corner behind him.",
    "ai-readiness": "Man in a dark suit working on a laptop at a desk in a high-rise office, tall windows with a city view behind him.",
}
CAPTION = "Illustration made with AI. The person shown is not a customer."


def modules_grid():
    return '<ul class="cells">' + "".join(
        f'<li><span class="hd">{icon(i)}<b><a href="{h}">{e(n)}</a></b></span><small>{e(w)}</small></li>' for i, n, w, h in MODS) + "</ul>"


def figure(key):
    return (f'<figure class="photo hero-media"><img src="/img/{key}.jpg" alt="{e(ALT[key])}" title="{e(CAPTION)}" width="720" height="960" fetchpriority="high">'
            f'<figcaption>{e(CAPTION)}</figcaption></figure>')


def story_blocks(steps):
    return "".join(f"<h3>{e(k)}</h3><p>{e(v)}</p>" for k, v in steps)


def connect_story():
    c = MODDATA["connect"]
    return (f"<h2>{e(c['story_title'])}</h2><p class=\"muted\">This person is invented to show a typical case. It is not a customer.</p>"
            + story_blocks([(h, v) for h, (_, v) in zip(["The situation", "The daily problem", "Connecting sus.bot", "Asking what to fix first", "The result"], c["story"])])
            + f"<p><strong>{e(c['short'])}</strong></p>")


def module_pages():
    assert len(set(ALT.values())) == len(ALT) and all(40 <= len(v) <= 170 for v in ALT.values()), "alt text: unique, 40 to 170 characters"
    s = APP + "/signup/"
    for m in MODDATA["modules"]:
        path = "/privacy-audit/" if m["slug"] == "privacy" else f"/{m['slug']}/"
        key = m["slug"]
        if m["key"] == "content":
            mine = [x for x in LIVE_CHECKS if re.search(r"title|description|duplicate|thin|stale|content|broken-links|heading", x[2])]
        else:
            mine = [x for x in LIVE_CHECKS if x[0] == m["key"]]
        hero = (f'<section class="row hero"><div class="col" style="justify-content:center;gap:var(--space-6)">'
                f'<h1>{e(m["h1"])}</h1><p class="lead">{e(m["intro"])}</p><p class="muted">For {e(m["for"])}.</p>'
                f'<div class="actions"><a class="btn" data-size="lg" href="{s}">Check your site free</a><a href="/connect/">How it connects</a></div></div>'
                f'{figure(key)}</section>')
        problem = win("Problem", f'<div class="pad-lg col"><h2>The problem.</h2><p>{e(m["problem"])}</p></div>')
        check = win("Checks", '<div class="pad-lg col"><h2>What we check.</h2><ul>' + "".join(f"<li>{e(p)}</li>" for p in m["points"]) + "</ul>"
                    + (f'<p class="muted">{e(m["note"])}</p>' if m.get("note") else "") + "</div>")
        steps = win("Steps", '<div class="pad-lg col"><h2>Three steps.</h2><ol><li>Connect sus.bot to your AI assistant.</li>'
                    f'<li>Ask what is wrong. For example: {e(m["ask"])}</li><li>Fix what matters first, then ask for a re-crawl to confirm.</li></ol></div>')
        success = win("Outcome", f'<div class="pad-lg col"><h2>What success looks like.</h2><p>{e(m["success"])}</p></div>')
        extra = ""
        if m.get("extra"):
            extra = win("Use cases", f'<div class="pad-lg col"><h2>{e(m["extra_title"])}.</h2><ul>' + "".join(f"<li>{e(x)}</li>" for x in m["extra"]) + "</ul></div>")
        persona = win("Example", f'<div class="pad-lg col"><h2>Example: {e(m["story_title"])}.</h2><p>{e(m["story"])}</p><p class="muted">This person is invented to show a typical case. It is not a customer.</p></div>')
        listing = ""
        if mine:
            listing = win(f"checks · {len(mine)}", '<ul class="cells">' + "".join(f'<li><a href="{h}">{e(t)}</a></li>' for _, t, h in mine) + "</ul>")
        body = (hero + f'<section class="grid">{problem}{check}</section><section class="grid">{steps}{success}</section>'
                + (f"<section>{extra}</section>" if extra else "") + f"<section>{persona}</section>" + (f'<section><h2>Checks in this module</h2>{listing}</section>' if listing else "")
                + band("Check your site free.", "free"))
        page(path, m["title"], m["description"], body)


STORIES = [
    ("go-live", "golive", "Can you launch?", "Check up to 500 pages before the site goes live."),
    ("watch", "watch", "What changed since last month?", "A fresh crawl every month, with what is new, fixed and back."),
    ("evidence", "evidence", "Can you show what you checked, and when?", "A dated evidence file with every crawl."),
    ("portfolio", "portfolio", "Do you look after many sites?", "All client sites side by side in one view."),
]


# Set True to show the past users strip again. While False the strip and the logo files are left out of docs/.
SHOW_PAST_USERS = False
PAST_USERS = ('<section class="stack strip"><h2>Past users of Sitefig</h2><ul class="logos">'
              '<li><img src="/img/logos/productarchitects.png" alt="Product Architects" width="88" height="100" loading="lazy"></li>'
              '<li><img src="/img/logos/centrumvooravondonderwijs.png" alt="Centrum voor Avondonderwijs" width="210" height="40" loading="lazy"></li></ul></section>')


def home():
    s = APP + "/signup/"
    chat = ('<figure class="chat" aria-label="Example conversation with an AI assistant"><div class="chat-top"><span>Your AI assistant</span></div><div class="chat-body">'
            '<p class="msg me"><span class="who">You</span>What should I fix first?</p>'
            '<p class="tool"><span aria-hidden="true">&#9656;</span> Read from sus.bot: incidents of your latest crawl</p>'
            '<div class="msg bot"><span class="who">Assistant</span><p>Start with what keeps pages out of search:</p>'
            '<ol><li>Pages set to noindex by their template</li><li>A sitemap that lists URLs returning 404</li><li>Analytics that load before the visitor chooses</li></ol>'
            '<p>I can write the ticket for the first one.</p></div></div>'
            '<figcaption>Example conversation, not real data.</figcaption></figure>')
    hero = (f'<section class="row hero"><div class="col" style="justify-content:center;gap:var(--space-6)">'
            '<h1>Your site, sorted.</h1>'
            '<p class="lead">Your AI assistant is good at planning and writing, but it cannot see your website. sus.bot crawls your site and checks it on 156 points. '
            'Connect the results to Claude or another MCP app, then ask what is wrong, what to fix first and whether the fix worked.</p>'
            f'<div class="actions"><a class="btn" data-size="lg" href="{s}">Check your site free</a></div></div>'
            f'<div class="col" style="flex:1 1 400px;align-self:center">{chat}</div></section>')
    steps = ["Create a free account and add your domain.", "Press Crawl now. We crawl the public pages and run the checks.",
             f"Add the connector {APP}/mcp to Claude or another MCP app and sign in.", "Ask what to fix first."]
    how = win("How it works", '<div class="row pad-lg" style="align-items:center"><div class="col"><h2>From crawl to fix list in four steps.</h2>'
              '<p>Every finding comes with the pages it affects, why it matters and fix steps. You get the business wording and the IT wording of each finding.</p></div>'
              '<ol class="ins col" style="flex:2 1 460px;margin:0;padding:var(--space-6) var(--space-6) var(--space-6) 2.6rem;gap:var(--space-3);font-family:var(--font-mono);font-size:var(--text-sm)">'
              + "".join(f"<li>{e(t)}</li>" for t in steps) + "</ol></div>")
    cards = ('<section class="grid">'
             + win("Free", '<div class="pad"><h3>All seven areas, free.</h3><p>The free plan covers search, content, quality, accessibility, privacy, security and AI readiness. It starts when you press Crawl now.</p></div>')
             + win("Ask", '<div class="pad"><h3>Ask in plain language.</h3><ul class="plain" style="margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:var(--space-2);font-family:var(--font-mono);font-size:var(--text-sm)">'
                   "<li>■ What should I fix first, and why?</li><li>■ Did today's release break anything?</li><li>■ Which trackers load before consent?</li><li>■ Can AI crawlers read this site?</li></ul></div>")
             + win("Your data", '<div class="pad"><h3>Your data stays yours.</h3><p>Results stay in your account until you delete the project or the account. Keys, connections, DNS records, team members, billing and deletions are handled in the app only.</p>'
                   '<p><a href="/your-data/">What we keep</a></p></div>')
             + "</section>")
    checks = win("What gets checked", modules_grid())
    nxt = "".join(
        f'<li class="bev plan"><div class="tb"><span>Plan</span>{SQ}</div><div class="pad"><h3>{e(q)}</h3><p>{e(t)}</p>'
        f'<p class="mono muted">{e(price_text(BY[plan]))}</p><div class="go"><a class="btn" data-variant="secondary" data-full href="/{slug}/">See {e(BY[plan]["name"])}</a></div></div></li>'
        for slug, plan, q, t in STORIES)
    ladder = (f'<section class="col"><h2>Four more questions, four more plans.</h2>'
              f'<p class="muted mono">Prices include VAT.</p><ul class="grid grid4" style="align-items:stretch">{nxt}</ul></section>')
    return hero + (PAST_USERS if SHOW_PAST_USERS else "") + how + cards + checks + ladder + band("Check your site free.", "free")


FAQ = [("What do I need?", "An account on app.sitefig.net and an AI app that supports remote MCP connectors, such as Claude. A paid assistant plan is recommended for large sites."),
       ("What does per domain mean?", "Each domain you add is one subscription. A plan covers the pages of that domain up to the limit shown on the plan."),
       ("What happens after the 7 days?", "To get more data, connect Google Analytics and Search Console. Or choose a paid plan for a monthly crawl and more pages."),
       ("Can I cancel?", "Yes, in one click. You decide each month or each year whether to stay."),
       ("Monthly or yearly?", "Yearly gives you 12 months for the price of 9. Watch is 171 EUR instead of 228, Evidence 441 EUR instead of 588, per domain."),
       ("Is the go-live check credited?", "Yes. The 49 EUR counts in full toward a yearly plan, so you never pay twice."),
       ("Do you keep my data?", "We keep your results in your account until you delete the project or the account. See what we keep."),
       ("What does an evidence file prove?", "It is a dated record of what was checked and found. It does not certify compliance.")]


FAQ_JS = r"""<script>
(function(){
var box=document.getElementById('faq-filter');if(!box)return;box.hidden=false;
var q=document.getElementById('faq-q'),clear=document.getElementById('faq-clear'),st=document.getElementById('faq-status'),items=[].slice.call(document.querySelectorAll('#faq-list details'));
var norm=function(x){return x.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase()};
var texts=items.map(function(d){return norm(d.textContent)});
function run(){var toks=norm(q.value).split(/\s+/).filter(Boolean),n=0;clear.hidden=!toks.length;
items.forEach(function(d,i){var ok=toks.every(function(t){return texts[i].indexOf(t)>-1});d.hidden=!ok;if(ok)n++});
st.textContent=!toks.length?'':n?n+(n===1?' question':' questions')+' shown of '+items.length:'No question matches "'+q.value.trim()+'". Try fewer or shorter words.'}
q.addEventListener('input',run);
q.addEventListener('keydown',function(e){if(e.key==='Escape'){q.value='';run()}});
clear.addEventListener('click',function(){q.value='';run();q.focus()});
})();
</script>"""


def faq_section(faq):
    """Questions as native disclosures (the app's .disclosure pattern). The filter box appears only when JavaScript runs."""
    items = "".join(f'<details class="disclosure"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)
    flt = ('<div id="faq-filter" hidden><label for="faq-q" class="lbl">Filter the questions</label>'
           '<div class="actions"><input id="faq-q" class="field" type="search" autocomplete="off" spellcheck="false" aria-describedby="faq-status" placeholder="price, cancel, data">'
           '<button type="button" id="faq-clear" class="btn" data-variant="secondary" hidden>Clear</button></div>'
           '<p id="faq-status" class="mono" role="status"></p></div>')
    return win("FAQ", f'<div class="pad-lg stack"><h2>Questions</h2>{flt}<div id="faq-list" class="faq-list">{items}</div></div>') + FAQ_JS


FEATURES = {
    "free": ["All seven audit areas", "10 pages per domain", "7 days to try it", "A connector for your AI assistant", "Fix steps for every finding",
             "After 7 days, connect Google Analytics and Search Console to get more data"],
    "watch": ["All seven audit areas", "Up to 500 pages per domain", "A fresh crawl every month", "What changed since the last crawl", "Fix verification",
              "Google Analytics and Search Console data"],
    "evidence": ["Everything in Watch", "Up to 1,000 pages per domain", "A dated evidence file with every crawl",
                 "Findings linked to the standard or law article they relate to"],
}


def money(v):
    return f"€{v:,.2f}".replace(".00", "")


def pricing():
    cards = ""
    for pid in ("free", "watch", "evidence"):
        o = BY[pid]
        pref = pid == "watch"
        badge = '<span class="badge" data-tone="accent" data-dot>Our pick</span>' if pref else ""
        if pid == "free":
            price = (f'<p class="price">€0 <small>for 7 days</small></p>'
                     f'<p class="price-sub">Then connect Google Analytics and Search Console to get more data.</p>')
            go = f'<a class="btn" data-full href="{APP}/signup/">Start free</a>'
        else:
            m, y = o["month"], o["year"]
            price = (f'<p class="price">{money(y / 12)} <small>per domain, per month</small></p>'
                     f'<p class="price-sub"><strong>Billed yearly: {money(y)}.</strong> 3 months free, you save {money(m * 12 - y)}.</p>'
                     f'<p class="muted">Or pay monthly: {money(m)} per domain.</p>')
            go = (f'<a class="btn" data-full{"" if pref else " data-variant=\"secondary\""} href="{APP}/signup/">Choose {e(o["name"])}</a>'
                  f'<a class="mono" href="/{pid}/">See what is included</a>')
        feats = "".join(f"<li>{e(f)}</li>" for f in FEATURES[pid])
        cards += (f'<li class="bev plan{" pref" if pref else ""}"><div class="tb"><span>Plan</span>{SQ}</div><div class="pad">'
                  f'<div class="actions" style="justify-content:space-between;min-height:24px"><h2>{e(o["name"])}</h2>{badge}</div>'
                  f'<p class="mono muted" style="margin:0">For {e(o["for"])}</p>{price}'
                  f'<ul class="features">{feats}</ul><div class="go">{go}</div></div></li>')
    head = ('<section class="row hero" style="align-items:flex-end;justify-content:space-between"><div class="col" style="gap:var(--space-4)">'
            '<h1>Find problems before your visitors do.</h1><p class="lead">Every plan checks all seven areas, and you pay per domain. Start free for 7 days. '
            'Pay yearly and get 3 months free.</p><p class="muted">All prices include VAT.</p></div>'
            '<div class="ins actions" style="padding:var(--space-3) var(--space-4)"><span class="mono">Pay for 9 months. Use 12.</span></div></section>')
    faq = faq_section(FAQ)
    ent = (f'<section class="bev band"><div><h2>Do you look after many domains?</h2><p>Enterprise: a bigger crawl budget, all client sites side by side and evidence per client.</p></div>'
           f'<div class="band-cta"><a class="btn" data-size="lg" href="mailto:support@sitefig.eu?subject=Enterprise%20plan">Ask sales</a>'
           f'<a class="mono" href="/portfolio/">About Enterprise</a></div></section>')
    addon = win("Add-on", f'<div class="pad"><h2>Go-live check</h2><p>One crawl of up to 500 pages before a launch, {price_text(BY["golive"])}. '
                f'It counts toward a yearly plan, so you never pay twice.</p><p><a href="/go-live/">See the Go-live check</a></p></div>')
    return head + f'<ul class="grid" style="align-items:stretch">{cards}</ul>' + ent + addon + win("Included in every plan", modules_grid()) + faq



STORY_PAGES = {
    "go-live": dict(plan="golive", label="Go-live check · before you launch", h1="Can you launch?",
        lead="Check up to 500 pages before the site goes live. Your assistant lists what blocks the launch, then what can wait.",
        who="You are about to launch or relaunch a site and want to know what is still wrong. You might be a developer, a freelancer or a marketer.",
        gets=["Up to 500 pages checked at once", "A fix list in launch order: blockers first", "Fix steps for every finding", "Results kept in your account"],
        steps=["Add the domain and press Crawl now.", "Connect your assistant.", "Ask: what blocks the launch?", "Fix, then run it again to verify."],
        leftovers=["A noindex left on from the test site", "Broken links and a 404 page that answers 200", "A sitemap and robots.txt that contradict each other", "Trackers that load before the visitor has chosen", "Redirects missing after a relaunch"],
        question="Do you plan to keep watching after launch?", nxt=("watch", "Watch: what changed since last month?"),
        note=""),
    "watch": dict(plan="watch", label="Watch · after you launch", h1="What changed since last month?",
        lead="A fresh crawl every month for 500 pages. Your assistant tells you what is new, what is fixed and what came back.",
        who="Your site is live and you do not want to find out from a customer that something broke. You own the site or look after its content.",
        gets=["500 pages crawled every month", "New, fixed and returned findings", "Fix verification: ask your assistant to check a fix", "Everything in the go-live check"],
        steps=["Choose how often the site is crawled.", "Ask what changed since the last crawl.", "Fix what is new.", "Ask your assistant to verify the fix."],
        leftovers=["A page set to noindex by a plugin update", "A new broken link from an edited menu", "A tracker added by a tag change", "A certificate close to expiry"],
        question="Does a legal finding appear, or does someone ask what you checked?", nxt=("evidence", "Evidence: can you show what you checked, and when?"),
        note=""),
    "evidence": dict(plan="evidence", label="Evidence · for privacy and compliance owners", h1="Can you show what you checked, and when?",
        lead="Every crawl comes with a dated evidence file. Findings link to the standard or law article they relate to.",
        who="You are a data protection officer or a compliance lead at an EU company and need a record, not a promise.",
        gets=["1,000 pages crawled every month", "A dated evidence file with every crawl", "Findings linked to the standard or article they relate to", "Everything in Watch"],
        steps=["Crawl the site every month.", "Keep each dated file.", "Ask your assistant which findings relate to a given article.", "Show the file when someone asks."],
        leftovers=["Trackers and cookies before consent", "Cookie lifetimes longer than the stated retention", "Accessibility findings per criterion", "Security headers and exposed files"],
        question="Do you run more than one client site?", nxt=("portfolio", "Portfolio: many sites in one view"),
        note="An evidence file is a dated record of what was checked and found. It does not certify compliance. The European Accessibility Act applies to listed consumer services after 28 June 2025; microenterprises that provide services are exempt from its service requirements."),
    "portfolio": dict(plan="portfolio", label="Portfolio · for agencies", h1="Do you look after many sites?",
        lead="Read all your client sites together: 5,000 pages a month, side by side, with dated evidence per client.",
        who="You are a web or marketing agency and want one view of every client site instead of one report each.",
        gets=["5,000 pages crawled every month", "All client sites side by side", "Compare clients and months", "Dated evidence per client", "Everything in Evidence"],
        steps=["Add each client site.", "Crawl them on a schedule.", "Ask which client has the most blockers.", "Send each client its own fix list and evidence."],
        leftovers=["The same template fault on many client sites", "A change that broke several sites at once", "A client site that slipped since last month"],
        question="Need more sites or a bigger crawl budget?", nxt=("pricing", "Tell us what you run"),
        note=""),
}


def story_page(slug):
    d = STORY_PAGES[slug]
    o = BY[d["plan"]]
    s = APP + "/signup/"
    nxt_slug, nxt_text = d["nxt"]
    if o["id"] == "portfolio":
        cta_html = '<a class="btn" data-size="lg" href="mailto:support@sitefig.eu?subject=Enterprise%20plan">Ask sales</a>'
        hint, price, sub = "Prices include VAT.", '<p class="price">Ask sales</p>', "Priced on request."
    elif o["id"] == "golive":
        cta_html = f'<a class="btn" data-size="lg" href="{s}">Choose {e(o["name"])}</a>'
        hint, price, sub = "Prices include VAT. One payment, no subscription.", f'<p class="price">{money(o["once"])} <small>once</small></p>', "Counts toward a yearly plan, so you never pay twice."
    else:
        cta_html = f'<a class="btn" data-size="lg" href="{s}">Choose {e(o["name"])}</a>'
        hint = "Prices include VAT. Cancel in one click."
        price = f'<p class="price">{money(o["year"] / 12)} <small>per domain, per month</small></p>'
        sub = f'Billed yearly: {money(o["year"])}. 3 months free. Or {money(o["month"])} a month.'
    hero = (f'<section class="row hero"><div class="col" style="justify-content:center;gap:var(--space-6)"><h1>{e(d["h1"])}</h1>'
            f'<p class="lead">{e(d["lead"])}</p><div class="actions">{cta_html}<span class="mono muted">{e(hint)}</span></div></div>'
            f'<div class="bev plan" style="flex:1 1 340px;align-self:center"><div class="tb"><span>Plan</span>{SQ}</div><div class="pad">'
            f'<h2>{e(o["name"])}</h2><p class="mono muted" style="margin:0">For {e(o["for"])}</p>{price}'
            f'<p class="mono muted" style="margin:0">{e(sub)}</p></div></div></section>')
    who = win("Audience", f'<div class="pad-lg col"><h2>Who it is for.</h2><p>{e(d["who"])}</p></div>')
    gets = win("Included", '<div class="pad-lg col"><h2>What you get.</h2><ul class="plain" style="margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:var(--space-2);font-family:var(--font-mono);font-size:var(--text-sm)">'
               + "".join(f"<li>■ {e(g)}</li>" for g in d["gets"]) + "</ul></div>")
    steps = win("Steps", '<div class="pad-lg col"><h2>How it works.</h2><ol style="margin:0;padding-left:1.4rem;display:flex;flex-direction:column;gap:var(--space-2)">'
                + "".join(f"<li>{e(t)}</li>" for t in d["steps"]) + "</ol></div>")
    finds = win("Findings", '<div class="pad-lg col"><h2>What it tends to find.</h2><ul style="margin:0;padding-left:1.4rem;display:flex;flex-direction:column;gap:var(--space-2)">'
                + "".join(f"<li>{e(t)}</li>" for t in d["leftovers"]) + "</ul></div>")
    href = "/pricing/" if nxt_slug == "pricing" else f"/{nxt_slug}/"
    after = (f'<section class="bev band"><div><h2>{e(d["question"])}</h2>{f'<p class="mono">{e(d["note"])}</p>' if d["note"] else ""}</div>'
             f'<a class="btn" data-variant="secondary" data-size="lg" href="{href}">{e(nxt_text)}</a></section>')
    body = hero + f'<section class="grid">{who}{gets}</section><section class="grid">{steps}{finds}</section>' + after + band("Start with a free check.", "free")
    page(f"/{slug}/", o["name"], f"{d['h1']} {d['lead']}"[:155], body)


def fixed_pages(live):
    page("/", "Website audits your AI assistant can read", "SEO, quality, accessibility, privacy and security checks, connected to the AI assistant you already use.", home())
    module_pages()
    page("/pricing/", "Pricing", "Priced per domain. Free for 7 days, then 19 or 49 EUR a month, with 3 months free when you pay yearly. Enterprise on request. Prices include VAT.", pricing())
    for slug in STORY_PAGES:
        story_page(slug)
    for x in json.loads((HERE / "content" / "landing.json").read_text()):
        buy = start(x["cta_plan"])
        body = (f"<h1>{e(x['h1'])}</h1><p class=\"lead\">{e(x['intro'])}</p><ul>" + "".join(f"<li>{e(p)}</li>" for p in x["points"]) + "</ul>"
                f'<p class="actions"><a class="btn" data-size="lg" href="{buy}">{e(x["cta"])}</a><a href="{e(x["second_href"])}">{e(x["second"])}</a></p>')
        page(f"/lp/{x['slug']}/", x["title"], x["description"], doc("Plan", body), x["lang"], index=False)
    items = json.loads((HERE / "content" / "checklist.json").read_text())
    body = "<h1>Website launch checklist</h1><p>Read it freely. Each line links to how to check and fix it.</p>"
    for group, rows in items.items():
        body += f"<h2>{e(group)}</h2><ul>"
        for text, audit in rows:
            href = f"/checks/{audit.replace('.', '-').replace('_', '-')}/"
            body += f'<li><a href="{href}">{e(text)}</a></li>' if href in live else f"<li>{e(text)}</li>"
        body += "</ul>"
    page("/checklist/", "Website launch checklist", "A go-live checklist for websites, with how to check and fix every line.",
         doc("Checklist", body) + band("Run the list against your site.", "free"))
    mcp = f"{APP}/mcp"
    body = ("<h1>Connect your assistant</h1><p>The connector lets an AI app read your audit results and, if you allow it, change settings in your account. You sign in with the account that owns your projects.</p>"
            "<h2>Claude</h2><ol><li>Open Customize, then Connectors, then Add custom connector.</li>"
            f"<li>Name it sus.bot and paste this address: <code>{mcp}</code></li>"
            "<li>Choose Connect, sign in to sus.bot and allow access.</li><li>In a chat, turn the connector on and ask: what should I fix first?</li></ol>"
            "<h2>Other apps</h2><p>Any app that supports remote MCP connectors takes the same address. If it cannot sign in with a browser, make an access token in your account settings and put it in the app's settings, never in a chat.</p>"
            "<h2>What it can do</h2><p>Read your projects, incidents and audits. With your permission, ask for a crawl, record decisions and change a site's settings. Keys, connections, DNS records, team members, billing and deletions stay in the app.</p>"
            f'<p><a class="btn" href="{APP}/signup/">Create a free account</a></p>')
    page("/connect/", "Connect your assistant", "Connect Claude or another MCP app to your sus.bot results.", doc("Connect", body + connect_story()))
    page("/install/", "Connect your assistant", "Connect Claude or another MCP app to your sus.bot results.",
         doc("Connect", '<h1>Connect your assistant</h1><p>This page moved to <a href="/connect/">Connect your assistant</a>.</p>'), index=False)
    body = ("<h1>What we keep</h1><p>sus.bot crawls the public pages of the sites you add and keeps the results in your account. The full text is in the <a href=\"" + APP + "/privacy/\">privacy policy</a>.</p>"
            "<h2>What we keep</h2><ul><li>Your email address, your plan and your sign-in records.</li><li>The audit results of your projects, until you delete the project or the account.</li></ul>"
            "<h2>What your assistant sends</h2><p>Your assistant sends what it reads to its own model provider, under that provider's terms. Text from audited sites reaches it too, so allow changes only when you trust the assistant to ask first.</p>")
    page("/your-data/", "What we keep", "What sus.bot keeps and what your AI assistant receives.", doc("Your data", body))
    mail = CONTACT or "support@sitefig.eu"
    body = ("<h1>Contact</h1><p>sus.bot is a product of Sitefig SARL-S, 38, rue des Eglantiers, L-8227 Mamer, Luxembourg.</p>"
            f'<p>Write to <a href="mailto:{e(mail)}">{e(mail)}</a>.</p>'
            f'<p>Customers can sign in at <a href="{APP}/login/">app.sitefig.net</a>. How the service works is in the <a href="https://docs.sitefig.net/">documentation</a>.</p>')
    page("/contact/", "Contact", "Contact Sitefig, the maker of sus.bot.", doc("Contact", body))
    page("/404.html", "Page not found", "This page does not exist.",
         doc("Not found", '<h1>Page not found</h1><p>Try the <a href="/">home page</a>, the <a href="/checks/">list of checks</a> or the <a href="/blog/">blog</a>.</p>'), index=False)


def main():
    shutil.rmtree(DIST, ignore_errors=True)
    DIST.mkdir(parents=True)
    shutil.copytree(ASSETS / "fonts", DIST / "fonts")
    shutil.copytree(ASSETS / "img", DIST / "img", ignore=None if SHOW_PAST_USERS else shutil.ignore_patterns("logos"))
    css = (ASSETS / "fonts.css").read_text().replace("url(/fonts/", "url(fonts/") + (ASSETS / "site.css").read_text()
    # The name carries a hash of the content, so a page never pairs with an older stylesheet from a cache (GitHub Pages caches for hours).
    global CSS_NAME
    CSS_NAME = f"site.{hashlib.sha256(css.encode()).hexdigest()[:8]}.css"
    (DIST / CSS_NAME).write_text(css)
    (DIST / "site.css").write_text(css)   # for pages cached before the hashed name
    (DIST / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#222222"/><rect x="8" y="8" width="16" height="16" fill="#D55E00"/></svg>')
    (DIST / ".nojekyll").write_text("")
    (DIST / "CNAME").write_text("www.sitefig.net\n")
    audits, rules, mapping = load()
    checks, live = check_pages(audits, rules, mapping)
    posts = blog()
    fixed_pages(live)
    urls = "".join(f"<url><loc>{BASE}{p}</loc></url>" for p in sorted(SITEMAP))
    (DIST / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    (DIST / "llms.txt").write_text("# sus.bot\n\n> Website audits that your AI assistant can read, through an MCP connector.\n\n"
                                   + "".join(f"- {BASE}{p}\n" for p in ["/pricing/", "/checks/", "/checklist/", "/connect/", "/your-data/"]))
    print(f"{len(SITEMAP)} indexed pages: {checks} checks, {posts} blog posts")


if __name__ == "__main__":
    main()
