---
title: Sitemap and robots.txt checks for launch day
slug: sitemap-and-robots-txt-before-launch
description: What a launch sitemap should list, what robots.txt should say, and how the two can contradict each other.
plan: golive
keyword: sitemap and robots.txt check
week: 4
cta: golive
---

Two small files tell crawlers how to read your site. The sitemap says which pages exist and when they changed. robots.txt says what may be fetched. Both are usually generated, which is why nobody opens them.

## What belongs in the sitemap

List every indexable, canonical page that answers 200, exactly once, and nothing else. That rules out:

- addresses that redirect or return an error,
- pages with noindex,
- pages whose canonical points somewhere else,
- addresses blocked in robots.txt,
- files that are not pages, and addresses on another domain.

An entry that cannot be indexed wastes a crawl and makes the rest of the list less believable. If a whole page type is missing, such as a new content type or a new language, the generator is leaving it out. Add it in the generator's settings. Do not edit the XML by hand, because the next build will overwrite your edit.

For lastmod, use the date the content last changed. A build time gives every page the same date and tells crawlers nothing. If you do not store a real date, leave the field out.

## Make sure it can be read

Open the sitemap address in a browser. It should answer 200 and be valid XML; an unescaped ampersand in an address is a common error and has to be written as its XML escape code. A sitemap that grows past the size limits needs to be split, with an index file that names the parts.

## What robots.txt should do

It has to answer, be readable and name the sitemap with a full address:

```
User-agent: *
Disallow:

Sitemap: https://www.example.com/sitemap.xml
```

Crawlers follow the file as they read it, not as you meant it. A misspelled directive or a rule outside a User-agent group may be ignored. If the address returns a server error, fix that first. If you want no rules at all, publish an allow-everything file or let the address answer 404.

Check that the Disallow line from the test site is gone.

## Where the two disagree

The sitemap asks for a page to be indexed. A noindex tag, a canonical to another URL or a robots rule on the same page says the opposite. For each case, decide whether the page should be found. If yes, remove the block. If no, remove the entry. Do it in the generator so the decision sticks.

## The canonical tag

While you are there, look at the head of a few pages. There should be exactly one canonical tag with the full https:// address of the page. Two tags usually means a theme and a plugin each print one. A missing tag lets search engines choose, and tracking parameters can end up in results.

Read both files again after the final deploy, on the public domain.

## Check it on the live site

sus.bot reads [the sitemap](/checks/seo-sitemap/), [robots.txt](/checks/seo-robots-txt/) and [canonical tags](/checks/seo-canonical/), and compares each sitemap entry with what [the page itself says](/checks/seo-conflict-sitemap-vs-page/). The results name the entries that break, so you can ask your assistant which page type causes most of them.

The [go-live check](/go-live/) is €49, including VAT, for 500 pages checked now. The [checklist](/checklist/) puts these files in launch order.
