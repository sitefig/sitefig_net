---
title: Redirects to get right during a relaunch
slug: redirects-during-relaunch
description: New addresses need one-step redirects from the old ones. How to map them, avoid chains and keep links working.
plan: golive
keyword: redirects after website relaunch
week: 2
cta: golive
---

A relaunch often changes addresses. The new CMS builds URLs its own way, sections are renamed, old campaign pages are dropped. Everyone who saved an old link, and every site that points to you, still uses the old address.

Without a redirect they reach an error, and the page loses its place in search.

## Start from a list of what exists now

Before the new site goes live, collect every address the old one has. Use your sitemap, your CMS export, your analytics pages report and, if you have it, the list of pages that get clicks from search. Keep the file. After launch the old site is gone and you cannot rebuild the list from memory.

For each address decide one of three things.

- It moves. Note the new address.
- It merges into another page. Note that page.
- It is removed on purpose with no replacement. Answer with status 410.

## One step, status 301

Redirect each old address straight to its final destination with a 301 from the server. Every extra redirect adds a round trip before the page loads, and crawlers follow only a limited number of them.

Chains appear when this year's rules are stacked on top of the rules from the last redesign. Open the old rules, and rewrite any target that now redirects again. Avoid redirects done with a meta refresh or JavaScript.

A basic rule in nginx looks like this:

```
location = /old-path {
    return 301 https://www.example.com/new-path;
}
```

## Do not send everything to the home page

A catch-all that sends every unknown address to the home page looks tidy and helps nobody. The visitor does not find what the link promised, and search engines treat a redirect to an unrelated page as a missing page. Send people to the page that answers the same need, or say the page is gone.

## Fix your own links

Redirects are for outside visitors. Your menu, footer and body text should point at the final addresses. When many pages link to an old URL, it usually sits in a template, so one change fixes them all. Pick one form for the final slash and use it everywhere.

## The four versions of your domain

Test http and https, with and without www. All of them should lead to your one chosen address in a single 301, keeping the path. If both a CDN and your server redirect, set the rule in one place only, because two places cause chains.

## After launch

Request every address on your old list and record the final status. Then look at the sites that link to you: a popular page with inbound links and no redirect is the one to fix first.

sus.bot reports [status codes and redirects](/checks/seo-status-and-redirects/), including chains, loops and internal links that still hit a redirect, and checks [which host variant wins](/checks/seo-host-canonicalisation/). The finding names the address, what it answered and where the chain ends.

The [go-live check](/go-live/) is €49 once, including VAT, for 500 pages checked now. Ask your assistant which internal links go through a redirect, and work from the answer. To follow what changes in the weeks after, look at [Watch](/watch/). The [checklist](/checklist/) has the rest of release day.
