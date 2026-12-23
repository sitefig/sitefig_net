---
title: When AI assistants cannot read your site
slug: ai-crawlers-blocked
description: robots.txt may allow a crawler that your CDN refuses. How to check what AI crawlers actually get.
plan: watch
keyword: AI crawlers blocked
week: 9
cta: watch
---

People ask AI assistants for suppliers, products and answers. An assistant that cannot fetch or read a page cannot quote it or link to it. Whether you want that traffic is your decision. The trouble is when the site does something other than what you decided.

## Two places decide

robots.txt states your wish. The CDN or firewall enforces something, and it may not agree. Both mismatches happen:

- robots.txt allows a crawler and the edge answers 403 or a challenge. The crawler never reads the site.
- robots.txt forbids a crawler and the server serves it anyway. It may take content you meant to keep back, since robots.txt refuses nobody by itself.

Bot settings in a CDN are often switched on by default or by a colleague. Open the security settings for bots and AI crawlers and compare them with your file.

## Search crawlers and training crawlers

Some vendors run separate crawlers for search and for training. You can allow one and refuse the other. Give each its own group in robots.txt and read the vendor's documentation for what each name does. If you allow one and block the other by accident, you may lose the visibility you wanted while keeping nothing back.

## Content that needs JavaScript

A crawler may be let through and still see an empty page. If most of the text is missing from the HTML source and appears only after scripts run, a crawler that does not run them gets little. View the source, not the rendered page, and look for your main text. Server rendering or static generation fixes this.

## Other signals

Meta robots tags and X-Robots-Tag headers can name a crawler too. Remove any that are not meant. If you publish AI usage signals, make them say the same as robots.txt. A contradiction leaves a company to read either one as your wish.

## Refusing is also a choice

Blocking a crawler can be the right call, for example when you do not want your text used for training. Then do it where requests are answered, at the firewall, CDN or web server, as well as in robots.txt. Where the vendor publishes the addresses its crawler uses, compare them with your logs to tell the real crawler from an impostor using its name.

Write down why you refused or allowed each one, so the next person does not reverse it by accident.

## Keep it under watch

This is a moving target. CDN defaults change, new crawler names appear and a firewall rule added during an attack stays behind. A quarterly look is better than nothing, a monthly comparison is better.

1. Decide per crawler: allow or refuse.
2. Write that into robots.txt.
3. Make the CDN agree.
4. Check the text is in the HTML.
5. Recheck after changes at the CDN or host.

## What sus.bot checks

sus.bot tests [crawler access](/checks/ai-crawler-access/), [robots.txt against the firewall](/checks/ai-conflict-robots-vs-firewall/), [text that only exists after JavaScript](/checks/ai-conflict-source-vs-rendered/) and [usage signals](/checks/ai-usage-signals/). It reports what the server answered. It cannot promise that any assistant will cite you.

The [Watch plan](/watch/) repeats the crawl monthly for 500 pages and shows what changed, at €19 per domain a month or €171 a year, including VAT. See [pricing](/pricing/). For other silent changes, read [what changes after launch](/blog/what-changes-after-launch/).
