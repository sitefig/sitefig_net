"""Builds sitefig.net into docs/ (GitHub Pages). Run: python3 -I build.py

Sources: offers.json, content/landing.json, content/blog/*.md, content/checklist.json and
the audits, rules and verified legal entries of peerreview (PEERREVIEW_DIR, default ../peerreview).
Copied on 2026-12-18 from sitefig-commercial/launch/site/build.py and changed to describe the
product as it runs today: a hosted connector at app.sitefig.net/mcp, not a local package.
Optional CONTACT_EMAIL puts a mail address on /contact/.
The build fails on a second h1, a skipped heading level, a duplicate id or an em dash.
"""
import csv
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

CSS = """:root{color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:#121316;color:#bcc1c9;font:1rem/1.6 'Space Grotesk',system-ui,Arial,sans-serif}
.wrap{max-width:68rem;margin:0 auto;padding:0 1.25rem}
h1,h2,h3{color:#f2f3f5;line-height:1.2}
h1{font-size:2.25rem}h2{font-size:1.5rem;margin-top:2.5rem}h3{font-size:1.15rem}
a{color:#ffd60a;text-decoration:underline;overflow-wrap:anywhere}
.skip{position:absolute;left:-999rem}.skip:focus{left:1rem;top:1rem;background:#1b1c20;padding:.75rem}
:focus-visible{outline:3px solid #ffd60a;outline-offset:3px}
nav ul,.plain{list-style:none;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:1rem}
nav a{display:inline-block;min-height:44px;padding:.6rem .25rem}
header,footer{border-bottom:1px solid #383b42;padding:.5rem 0}footer{border:0;border-top:1px solid #383b42;margin-top:4rem;padding:1.5rem 0;color:#8f959f}
.brand{font-weight:700;color:#f2f3f5}
.cards{display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,17rem),1fr));list-style:none;padding:0}
.card{background:#1b1c20;border:1px solid #383b42;border-radius:8px;padding:1.25rem;min-width:0}
.card h2,.card h3{margin-top:0}
.price{color:#f2f3f5;font-size:1.5rem}
.btn{display:inline-block;background:#ffd60a;color:#121316;border:2px solid transparent;border-radius:6px;padding:.7rem 1.1rem;min-height:44px;font-weight:700;text-decoration:none;margin:.25rem .5rem .25rem 0}
.btn:hover{background:#ffe04d}
pre{background:#0e0f11;border:1px solid #383b42;border-radius:6px;padding:1rem;overflow-x:auto;max-width:100%}
code{font-family:'JetBrains Mono',ui-monospace,monospace;font-size:.9rem;overflow-wrap:anywhere}
.muted{color:#8f959f}
"""

WORDS = {
    "en": {"skip": "Skip to main content", "main": "Main", "footer": "Footer", "vat": "Prices exclude VAT."},
    "nl": {"skip": "Ga naar de inhoud", "main": "Hoofdmenu", "footer": "Voettekst", "vat": "Prijzen zijn exclusief btw."},
    "fr": {"skip": "Aller au contenu", "main": "Menu principal", "footer": "Pied de page", "vat": "Les prix sont hors TVA."},
}
NAV = [("/pricing/", "Pricing"), ("/checks/", "Checks"), ("/checklist/", "Launch checklist"), ("/blog/", "Blog"), ("/connect/", "Connect your assistant"), ("https://docs.sitefig.net/", "Docs"), (f"{APP}/login/", "Log in")]
FOOT = [("/go-live/", "Go-live check"), ("/watch/", "Watch"), ("/evidence/", "Evidence"), ("/portfolio/", "Portfolio"),
        ("/your-data/", "What we keep"), (f"{APP}/privacy/", "Privacy"), (f"{APP}/terms/", "Terms"), ("/contact/", "Contact")]
SITEMAP = []


def links(items, path):
    cur = lambda href: ' aria-current="page"' if href == path else ""
    return "".join(f'<li><a href="{h}"{cur(h)}>{e(t)}</a></li>' for h, t in items)


def page(path, title, desc, body, lang="en", index=True):
    w = WORDS[lang]
    menu = links(NAV, path)
    nav_lang = "" if lang == "en" else ' lang="en"'
    doc = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} - sus.bot</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}{path}">
<link rel="stylesheet" href="/site.css">
{'' if index else '<meta name="robots" content="noindex">'}
</head>
<body>
<a class="skip" href="#main">{w['skip']}</a>
<header><div class="wrap"><nav aria-label="{w['main']}"><ul><li><a class="brand" href="/">sus.bot</a></li>{menu.replace('<a ', '<a' + nav_lang + ' ')}</ul></nav></div></header>
<main id="main" tabindex="-1" class="wrap">
{body}
</main>
<footer><div class="wrap"><p>{w['vat']} sus.bot is a product of Sitefig SARL-S, Luxembourg.</p><nav aria-label="{w['footer']}"><ul>{links(FOOT, path).replace('<a ', '<a' + nav_lang + ' ')}</ul></nav></div></footer>
</body>
</html>
"""
    doc = "".join(part if part.startswith("<pre") else PLACEHOLDER.sub("the affected item", part)
                  for part in re.split(r"(<pre.*?</pre>)", doc, flags=re.S))
    levels = [int(x) for x in re.findall(r"<h([1-6])[ >]", doc)]
    ids = re.findall(r' id="([^"]+)"', doc)
    problems = []
    if levels.count(1) != 1:
        problems.append("needs exactly one h1")
    if any(b - a > 1 for a, b in zip(levels, levels[1:])):
        problems.append("skips a heading level")
    if len(ids) != len(set(ids)):
        problems.append("has a duplicate id")
    if "—" in doc:
        problems.append("has an em dash")
    if problems:
        sys.exit(f"{path}: {', '.join(problems)}")
    out = DIST / path.lstrip("/") if path.endswith(".html") else DIST / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc)
    if index:
        SITEMAP.append(path)


def start(plan):
    return f"{APP}/signup/"


def price_text(o):
    if o["id"] == "free":
        return "0 EUR"
    if "once" in o and o["once"]:
        return f"{o['once']} EUR once"
    return f"{o['month']:,} EUR per month, or {o['year']:,} EUR per year"


CTA = {"en": ("Check your site free", "Choose {}", "See all prices"),
       "nl": ("Controleer je site gratis", "Kies {}", "Bekijk alle prijzen (Engels)"),
       "fr": ("Vérifier votre site gratuitement", "Choisir {}", "Voir tous les prix (en anglais)")}
SOON = {"en": "Paid plans open soon.", "nl": "Betaalde plannen openen binnenkort.", "fr": "Les offres payantes ouvrent bientôt."}


def cta(plan, lang="en"):
    # Billing for the paid offers is not switched on: say so, and offer the free account that exists.
    if plan != "free":
        return f'<span class="muted">{e(SOON[lang])}</span> <a class="btn" href="{start(plan)}">{e(CTA[lang][0])}</a>'
    return f'<a class="btn" href="{start(plan)}">{e(CTA[lang][0])}</a>'


def offer_cards(level=2):
    out = '<ul class="cards">'
    for o in OFFERS["offers"]:
        out += (f'<li class="card"><h{level}>{e(o["name"])}</h{level}><p class="muted">For {e(o["for"])}</p>'
                f'<p class="price">{e(price_text(o))}</p><ul>' + "".join(f"<li>{e(i)}</li>" for i in o["includes"])
                + f"</ul><p>{cta(o['id'])}</p></li>")
    return out + "</ul>"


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
    return f'<pre tabindex="0" role="region" aria-label="{e(label)}"><code>{e(text.rstrip())}</code></pre>'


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
           "privacy": "Privacy", "ai": "AI readiness"}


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


def check_pages(audits, rules, mapping):
    weeks = release_week(audits)
    live = []
    for a in audits:
        found = rules.get(a["id"], [])
        if weeks[a["id"]] > WEEK or not found:
            continue
        slug = a["id"].replace(".", "-").replace("_", "-")
        labels = list((a.get("check_labels") or {}).values())
        body = f'<p class="muted"><a href="/checks/">All checks</a>, {e(MODULES[a["module"]])}</p><h1>{e(a["name"])}: what we check and how to fix it</h1>'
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
        body += f"<h2>Check your own site</h2><p>Create a free account and run this check on your own site.</p><p>{cta('free')}{cta('golive')}</p>"
        first = next((clean(r.get("report", {}).get("what_it_costs_you")) for r in found if clean(r.get("report", {}).get("what_it_costs_you"))), "")
        page(f"/checks/{slug}/", f"{a['name']}: check and fix", (first or f"How to check and fix {a['name'].lower()}.")[:150], body)
        live.append((a["module"], a["name"], f"/checks/{slug}/"))
    body = "<h1>What sus.bot checks</h1><p>Each page explains one check, what a failure costs and how to fix it.</p>"
    for key, label in MODULES.items():
        items = [(h, t) for m, t, h in live if m == key]
        if items:
            body += f"<h2>{label}</h2><ul>" + "".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in items) + "</ul>"
    page("/checks/", "All checks", "Every check sus.bot runs, with fix steps.", body)
    return len(live), {h for _, _, h in live}


def blog():
    posts = []
    for f in sorted((HERE / "content" / "blog").glob("*.md")):
        meta, md = front(f)
        if int(meta.get("week", 1)) <= WEEK:
            posts.append((meta, md))
    RELEASED.update(meta["slug"] for meta, _ in posts)
    for meta, md in posts:
        lang = meta.get("lang", "en")
        body = (f"<article><h1>{e(meta['title'])}</h1>{markdown(md)}</article>"
                f"<p>{cta(meta.get('cta', 'free'), lang)}<a href=\"/pricing/\">{CTA[lang][2]}</a></p>")
        page(f"/blog/{meta['slug']}/", meta["title"], meta["description"], body, lang)
    body = "<h1>Blog</h1>"
    for meta, _ in sorted(posts, key=lambda p: -int(p[0].get("week", 1))):
        lang = f' lang="{meta["lang"]}"' if meta.get("lang", "en") != "en" else ""
        body += f'<article{lang}><h2><a href="/blog/{e(meta["slug"])}/">{e(meta["title"])}</a></h2><p>{e(meta["description"])}</p></article>'
    page("/blog/", "Blog", "How to launch, watch and document a website.", body)
    return len(posts)


def fixed_pages(live):
    body = ("<h1>Audit your website with the AI assistant you already use</h1>"
            "<p>We crawl your site and check it. You connect the results to Claude, ChatGPT or another app that supports MCP. Ask it what to fix first.</p>"
            f"<p>{cta('free')}<a href=\"/pricing/\">See all prices</a></p><h2>Plans</h2>" + offer_cards(3))
    page("/", "Website audits your AI assistant can read", "SEO, quality, accessibility, privacy and security checks, connected to the AI assistant you already use.", body)
    body = ("<h1>Pricing</h1><p>Start free. Pay once before a launch, or monthly to keep watch. Billing for the paid plans is not open yet, so the prices below are the planned ones.</p>" + offer_cards()
            + f"<p>The {BY['golive']['once']} EUR of a go-live check is credited on a yearly plan.</p>"
            "<h2>Questions</h2><h3>What do I need?</h3><p>An account on app.sitefig.net and an AI app that supports remote MCP connectors, such as Claude. A paid assistant plan is recommended for large sites.</p>"
            "<h3>Can I cancel?</h3><p>Yes, in one click, once billing is open.</p>"
            "<h3>Do you keep my data?</h3><p>We keep your results in your account until you delete the project or the account. See <a href=\"/your-data/\">what we keep</a>.</p>")
    page("/pricing/", "Pricing", "Free to start. Planned prices: go-live check 49 EUR once, Watch 19, Evidence 79, Portfolio 199 EUR per month.", body)
    detail = {
        "go-live": ("golive", "Check everything before you launch", ["We crawl up to 500 pages at once.", "Your assistant lists what blocks the launch, then what can wait.", "Fix, then run it again to verify."]),
        "watch": ("watch", "Know what changed since last month", ["A fresh crawl every month.", "New, fixed and returned findings.", "Ask your assistant to verify a fix."]),
        "evidence": ("evidence", "Keep a dated record of your checks", ["1,000 pages a month.", "A dated file with every crawl.", "Findings linked to the standard or article they relate to. Not a certificate."]),
        "portfolio": ("portfolio", "Read all your client sites together", ["5,000 pages a month across many sites.", "Compare clients and months.", "Dated evidence per client."]),
    }
    for slug, (plan, h1, steps) in detail.items():
        o = BY[plan]
        body = (f"<h1>{e(h1)}</h1><p class=\"price\">{e(price_text(o))}</p><p>For {e(o['for'])}.</p><h2>How it works</h2><ol>"
                + "".join(f"<li>{e(s)}</li>" for s in steps) + "</ol><h2>Included</h2><ul>"
                + "".join(f"<li>{e(i)}</li>" for i in o["includes"]) + f"</ul><p>{cta(plan)}<a href=\"/pricing/\">Compare all plans</a></p>")
        page(f"/{slug}/", o["name"], f"{h1}. {price_text(o)}, excluding VAT.", body)
    for x in json.loads((HERE / "content" / "landing.json").read_text()):
        buy = start(x["cta_plan"])
        body = (f"<h1>{e(x['h1'])}</h1><p>{e(x['intro'])}</p><ul>" + "".join(f"<li>{e(p)}</li>" for p in x["points"]) + "</ul>"
                f'<p><a class="btn" href="{buy}">{e(x["cta"])}</a><a href="{e(x["second_href"])}">{e(x["second"])}</a></p>')
        page(f"/lp/{x['slug']}/", x["title"], x["description"], body, x["lang"], index=False)
    items = json.loads((HERE / "content" / "checklist.json").read_text())
    body = "<h1>Website launch checklist</h1><p>Read it freely. Each line links to how to check and fix it.</p>"
    for group, rows in items.items():
        body += f"<h2>{e(group)}</h2><ul>"
        for text, audit in rows:
            href = f"/checks/{audit.replace('.', '-').replace('_', '-')}/"
            body += f'<li><a href="{href}">{e(text)}</a></li>' if href in live else f"<li>{e(text)}</li>"
        body += "</ul>"
    body += f"<h2>Run the list against your site</h2><p>{cta('free')}{cta('golive')}</p>"
    page("/checklist/", "Website launch checklist", "A go-live checklist for websites, with how to check and fix every line.", body)
    mcp = f"{APP}/mcp"
    body = ("<h1>Connect your assistant</h1><p>The connector lets an AI app read your audit results and, if you allow it, change settings in your account. You sign in with the account that owns your projects.</p>"
            "<h2>Claude</h2><ol><li>Open Customize, then Connectors, then Add custom connector.</li>"
            f"<li>Name it sus.bot and paste this address: <code>{mcp}</code></li>"
            "<li>Choose Connect, sign in to sus.bot and allow access.</li><li>In a chat, turn the connector on and ask: what should I fix first?</li></ol>"
            "<h2>Other apps</h2><p>Any app that supports remote MCP connectors takes the same address. If it cannot sign in with a browser, make an access token in your account settings and put it in the app's settings, never in a chat.</p>"
            "<h2>What it can do</h2><p>Read your projects, incidents and audits. With your permission, ask for a crawl, record decisions and change a site's settings. Keys, connections, DNS records, team members, billing and deletions stay in the app.</p>"
            f'<p><a class="btn" href="{APP}/signup/">Create a free account</a></p>')
    page("/connect/", "Connect your assistant", "Connect Claude or another MCP app to your sus.bot results.", body)
    page("/install/", "Connect your assistant", "Connect Claude or another MCP app to your sus.bot results.",
         '<h1>Connect your assistant</h1><p>This page moved to <a href="/connect/">Connect your assistant</a>.</p>', index=False)
    body = ("<h1>What we keep</h1><p>sus.bot crawls the public pages of the sites you add and keeps the results in your account. The full text is in the <a href=\"" + APP + "/privacy/\">privacy policy</a>.</p>"
            "<h2>What we keep</h2><ul><li>Your email address, your plan and your sign-in records.</li><li>The audit results of your projects, until you delete the project or the account.</li></ul>"
            "<h2>What your assistant sends</h2><p>Your assistant sends what it reads to its own model provider, under that provider's terms. Text from audited sites reaches it too, so allow changes only when you trust the assistant to ask first.</p>")
    page("/your-data/", "What we keep", "What sus.bot keeps and what your AI assistant receives.", body)
    who = "<p>sus.bot is a product of Sitefig SARL-S, Luxembourg.</p>"
    mail = f'<p>Write to <a href="mailto:{e(CONTACT)}">{e(CONTACT)}</a>.</p>' if CONTACT else ""
    page("/contact/", "Contact", "Contact Sitefig, the maker of sus.bot.", "<h1>Contact</h1>" + who + mail
         + f'<p>Customers can sign in at <a href="{APP}/login/">app.sitefig.net</a>. How the service works is in the <a href="https://docs.sitefig.net/">documentation</a>.</p>')
    page("/404.html", "Page not found", "This page does not exist.", '<h1>Page not found</h1><p>Try the <a href="/">home page</a>, the <a href="/checks/">list of checks</a> or the <a href="/blog/">blog</a>.</p>', index=False)


def main():
    shutil.rmtree(DIST, ignore_errors=True)
    DIST.mkdir(parents=True)
    (DIST / "site.css").write_text(CSS)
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
