---
title: Check for a leftover noindex before you launch
slug: noindex-left-on-after-launch
description: One setting from the test site can keep a new website out of search. Where noindex hides and how to check for it.
plan: golive
keyword: noindex after launch
week: 1
cta: golive
---

A test site should stay out of search results, so someone switches indexing off. Then the site goes live and the switch stays where it was. The pages load, the forms work, nobody notices, and search engines do exactly what the site asked them to do.

The cost is plain: the whole site stays out of search results, or drops out of them over the next weeks.

## Three places the instruction can live

A noindex on nearly every page usually comes from one source. Look in these places.

- A setting in the CMS or site builder. WordPress has one that discourages search engines from indexing the site. It is often ticked during the build and never cleared.
- The server or CDN configuration, which can add an X-Robots-Tag header to every response. You will not see it in the page source.
- A page template that prints a robots meta tag with the value noindex in the head.

Checking only the page source misses the header. Check both.

## How to check one page by hand

1. Open the page, view the source and search for name="robots".
2. Ask for the headers and look for x-robots-tag:

```
curl -sI https://www.example.com/ | grep -i x-robots-tag
```

3. Repeat for a product page, an article and a page in each language. Templates differ, and a home page that looks right says little about the rest.

If you find it, remove it where it is set. Editing single pages does not help when a template or a server rule adds the tag back. If some paths should stay out of search, such as internal search results, limit the rule to those paths.

## The robots.txt trap

A second file causes related trouble. robots.txt tells crawlers which addresses they may fetch. A test site often carries Disallow: /, and that line can travel to production with the deploy.

There is also a combination that surprises people. If robots.txt blocks a page that carries noindex, a crawler cannot fetch the page and so never reads the noindex. The page can stay in search results, shown without a description, for as long as other pages link to it. To get such a page removed, allow crawling first, wait until it has dropped out, and only then block it again if you still want to.

Also look at what the rules block besides pages. If a Disallow line covers the folder with your stylesheets or scripts, crawlers cannot fetch files the page needs in order to render. Narrow the rule, or add an Allow line with a longer path under the same User-agent line. The longer rule wins.

## Make it part of the release

Put the check in your launch list, after the final deploy and not before it. A staging setting can arrive with the release itself, so a check done on the staging copy proves nothing about production.

Run it again a week later. Plugins, hosting panels and CDN rules change without a code change.

## What sus.bot reports

sus.bot checks [indexability](/checks/seo-indexability/) across the pages it crawls and reads [robots.txt](/checks/seo-robots-txt/). It reports when almost every page asks not to be indexed, how many of those carry the instruction in the header, and which robots.txt line blocks a page or a file. You connect the crawl to your AI assistant, so you can ask "which pages are set to noindex, and where does it come from?" and get the addresses.

The [go-live check](/go-live/) covers 500 pages for €49, excluding VAT, and the results stay in your account. To try it first, see [pricing](/pricing/). The [launch checklist](/checklist/) lists the other things to verify on release day.
