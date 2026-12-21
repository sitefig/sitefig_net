# sus.bot: website audits your AI assistant can read

sus.bot crawls your website and checks it on 156 points across search, content, quality, accessibility, privacy, security and AI readiness. You connect the results to Claude, or another app that supports MCP, and ask in plain language: *what should I fix first?*

Every finding comes with the pages it affects, why it matters, and fix steps for the person who has to do the work. You get the business wording and the IT wording of each finding.

**Start free: [app.sitefig.net/signup](https://app.sitefig.net/signup/)** · [Pricing](https://www.sitefig.net/pricing/) · [Connect your assistant](https://www.sitefig.net/connect/) · [All checks](https://www.sitefig.net/checks/)

## What you can ask

- Which pages are set to `noindex`, and where does it come from?
- What blocks our launch, and what can wait?
- Which trackers load before the visitor has chosen?
- What changed since the last crawl?
- Write the ticket for the developer and send it to our tracker.

Your assistant reads the audit through a connector. If you allow it, it can also ask for a new crawl, record a decision on an incident, and change the settings of a site. Keys, connections, DNS records, team members, billing and deletions stay in the app.

## What it checks

| Area | Examples |
| --- | --- |
| Search | titles, canonical tags, redirects, indexability, robots.txt, sitemaps |
| Quality | broken links, 404 pages, price and content that disagree between pages |
| Accessibility | contrast, alternative text, automated WCAG checks, review questions for a person |
| Privacy | consent banner, cookies and trackers before consent, cookie lifetimes |
| Security | TLS, HTTPS enforcement, mixed content, security headers, exposed files |
| AI readiness | AI crawlers in robots.txt, llms.txt |

Findings that relate to a law or standard link to the article. An automated check cannot show that a site complies. It shows what to look at.

## Plans

| Plan | For | Price, including VAT |
| --- | --- | --- |
| Free | anyone | 0 |
| Go-live check | someone about to launch | 49 once, up to 500 pages |
| Watch | site owners after launch | 19 a month or 190 a year, 500 pages |
| Evidence | privacy and compliance owners | 79 a month or 790 a year, 1,000 pages, dated evidence file |
| Portfolio | agencies | 199 a month or 1,990 a year, 5,000 pages, all client sites side by side |

Free works today. Billing for the paid plans is not open yet, and these are the planned prices. The 49 EUR of a go-live check counts toward a yearly plan, so you never pay twice.

## How it works

1. Create a free account and add your domain.
2. Press Crawl now. We crawl the public pages and run the checks.
3. Add the connector `https://app.sitefig.net/mcp` to Claude or another MCP app and sign in.
4. Ask what to fix first.

Your results stay in your account until you delete the project or the account. Your assistant sends what it reads to its own model provider, under that provider's terms.

## Who it is for

- Developers and freelancers who launch or relaunch a site and want one list in launch order.
- Marketers and site owners who want to know what changed since last month.
- Privacy and compliance owners who need a dated record of what was checked.
- Agencies that look after many client sites.

## Links

- App: [app.sitefig.net](https://app.sitefig.net)
- Documentation: [docs.sitefig.net](https://docs.sitefig.net)
- Launch checklist: [sitefig.net/checklist](https://www.sitefig.net/checklist/)
- sus.bot is a product of Sitefig SARL-S, Luxembourg.

## About this repository

This repository is the source and built output of [www.sitefig.net](https://www.sitefig.net), served by GitHub Pages from `docs/` on `main`. Change the copy in `content/` and `offers.json`, never in `docs/`.

```sh
PEERREVIEW_DIR=../peerreview python3 -I build.py   # needs pyyaml; set CONTACT_EMAIL for /contact/
```

The build reads the audits, rules and verified legal entries of `peerreview` and rewrites `docs/`. It fails on a second `h1`, a skipped heading level, a duplicate id or an em dash.
