---
title: Are your analytics tags still on every page
slug: analytics-tags-after-relaunch
description: A relaunch can drop, double or misfire a tracking tag. How to check coverage before reports mislead you.
plan: golive
keyword: check analytics tag coverage
week: 10
cta: golive
---

New templates, a new tag manager container, a new consent tool: a relaunch touches everything that loads your measurement tags. When one template loses the tag, nothing on screen changes. The reports simply describe a smaller site.

Visits to those pages are not counted, conversions on them are not passed to the advertising tool, and the gap cannot be filled in later.

## Three faults

- Missing. Some pages load no tag. Pages of one template usually miss it together.
- Doubled. The template loads it and the tag manager loads it again, so numbers inflate.
- Too early. The tag fires before the visitor has consented.

Each has its own fix. Add the snippet to the template in the same way the others load it. Keep one of the two copies. Make the tag wait for the consent signal from your consent tool.

## Note the list before you launch

Write down every measurement and advertising tag on the current site, and on which page types each runs. Include conversion tags on thank-you pages, which are easy to lose because hardly anyone visits them during testing.

## Check after launch

1. Open one page of each template with the network tab open.
2. Accept consent.
3. Count requests for each tool. One is right, two is a double.
4. Do the same before accepting. There should be none for tools that need consent.
5. Submit a test form and check the conversion.

Also compare what your analytics reports as visited with what the site has. A page with visits that now returns an error points at a missing redirect. Sections reporting to a different account than the rest point at an old snippet.

## When a tag disappears later

If a tag was on a page last time and is gone now, find what differs between a page that lost it and one that has it: the template, the tag manager trigger, the consent setting. If someone removed the tool on purpose, check that its replacement runs on every page the old one covered.

Note the dates of any gap in your analytics tool.

## Keep a record of the setup

Keep one short table outside the analytics tool: each tag, the account it reports to, the template or container that loads it, and the consent category it waits for. When a number looks wrong three months later, this tells you where to look first. Update it in the same change that adds or removes a tag.

Give one person the job of running this check after each release that touches templates, the tag manager or the consent tool.

## Let the crawl count

sus.bot reports [tag coverage](/checks/qa-analytics-coverage/) per page: missing, doubled and firing before consent. Ask your assistant which templates lack the tag and you get the list. With [Watch](/watch/), later months show tags that disappeared since the previous crawl.

The [go-live check](/go-live/) is €49, excluding VAT, for 500 pages, and €49 is credited on a yearly plan if you move on to monitoring. See [pricing](/pricing/), the [checklist](/checklist/) and [trackers before consent](/blog/trackers-before-consent/) for the legal side of the early firing case.
