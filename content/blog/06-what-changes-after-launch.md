---
title: What changes on a website after launch
slug: what-changes-after-launch
description: Releases, plugin updates and content edits change a live site. What to compare each month and why.
plan: watch
keyword: website change monitoring
week: 3
cta: watch
---

A site that passed every check on launch day does not stay that way. A plugin updates overnight. A colleague renames a page. A developer ships a small release that also carries a robots.txt line from a test branch. Nobody sends an email about it.

Changes made by a release, a plugin or a colleague go unseen until the numbers fall. By then the cause is weeks old.

## Compare two crawls, not one

A single audit tells you the state today. Comparing it with the previous one tells you what moved, which is a much shorter list. These changes deserve a look.

- A page changed status, broke or disappeared.
- A page that could be indexed now cannot.
- The canonical address, title, description or main heading changed.
- Rules were added to or removed from robots.txt.
- A measurement or advertising tag is gone from pages that had it.

For every item the first question is the same: was this meant? If yes, close it. If no, restore the previous value.

## Why robots.txt gets its own check

One line in that file can close the whole site to search engines, or open an area you kept out on purpose. Such changes often arrive with a release and nobody notices for weeks. When a rule appears that you do not recognise, ask who deployed it before you edit anything.

## Missing tags leave a permanent gap

If an analytics tag drops off a template, visits to those pages are not counted from that day. You cannot fill the gap afterwards, and the report shows a fall in traffic that did not happen. The sooner you see it, the smaller the hole. Write down the dates of any gap so that next year's reader of the report knows what they are looking at.

## Returning problems

Some faults come back. A fix made by hand in a generated file is overwritten by the next build. A content editor copies an old block with its broken link. Keeping the history of each finding shows you which ones returned after being fixed, so you can change the source instead of patching the output again.

## Pages that vanish

Watch for addresses that existed last month and are gone now. Bookmarks, links from other sites and search results for them end in an error. If the page was removed on purpose, redirect it to the closest replacement. If nobody meant to remove it, publish it again at the same address.

## A monthly rhythm

1. Read the changes first, before the full list.
2. Handle anything that affects indexing, forms or checkout.
3. Verify last month's fixes actually hold.
4. Then pick from the older open items.

This takes less time than a yearly clean-up, because each cause is still fresh and the person who made the change remembers it.

## How Watch does this

The [Watch plan](/watch/) crawls 500 pages a month and runs a fresh crawl every month, with what changed since last month and fix verification. It costs €19 per domain a month or €171 a year, including VAT. If you bought a [go-live check](/go-live/) first, €49 is credited on a yearly plan.

You ask your assistant "what changed since last month?" and get the pages. The underlying checks include [change monitoring](/checks/seo-change-monitoring/), [robots.txt](/checks/seo-robots-txt/) and [finding history](/checks/qa-finding-lifecycle/). Plans are compared on [pricing](/pricing/).
