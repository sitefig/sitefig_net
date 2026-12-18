# sitefig_net

Source and built output of the marketing site for sus.bot, served by GitHub Pages from `docs/` on `main` at https://www.sitefig.net.

## Build

```sh
PEERREVIEW_DIR=../peerreview python3 -I build.py
```

Needs Python with `pyyaml`. The build reads `offers.json`, `content/` and the audits, rules and verified legal entries in `peerreview`, then rewrites `docs/` (206 pages: 156 checks, 38 blog posts in English, Dutch and French, the offer pages, landing pages, checklist, connect, contact). It fails on a second `h1`, a skipped heading level, a duplicate id or an em dash. Set `CONTACT_EMAIL` to show a mail address on `/contact/`.

## Where it comes from

Copied on 2026-12-18 from `sitefig-commercial/launch/site/` (generator, content) and `launch/offers.json`. The commercial project describes a local package. This site describes what runs today: an account at app.sitefig.net and an MCP connector at `https://app.sitefig.net/mcp`. Paid plans are shown with their planned prices and "open soon": billing for Watch, Evidence and Portfolio is not in the app yet. Change copy here, not in `docs/`.

## Publish

Push to `main`. `docs/CNAME` names `www.sitefig.net`; the DNS record for `www` must be a CNAME to `sitefig.github.io`.
