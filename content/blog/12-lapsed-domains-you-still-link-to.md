---
title: Links to domains that lapsed or changed hands
slug: lapsed-domains-you-still-link-to
description: An old partner link or script can point at a domain someone else now owns. How to find and remove them.
plan: watch
keyword: check outbound links
week: 6
cta: watch
---

Your older pages link to suppliers, partners, event sites and tools. Some of those companies have closed or renamed. Their domains expire, and someone else can register them.

Whoever registers a lapsed domain decides what your link shows. For a script it is worse: the new owner's code runs on your pages, with access to everything a visitor types there.

## Three levels of trouble

- A dead link. The domain no longer exists, or its certificate is one browsers refuse. Visitors reach an error or a warning page from your site.
- A link that now redirects to a different domain. It may be a normal rebrand, or it may not.
- A script, stylesheet or frame loaded from a domain that lapsed or changed owner. Treat this as urgent.

Looking only at status codes finds the first. It can miss the other two, because the new owner's server may answer with status 200.

## What to do

For a script from a lapsed domain, delete the tag that loads it now. If it repeats on every page it sits in a template or the tag manager. If the site still needs the library, download a known good copy and serve it yourself.

For a link, point it at the new home of the content or an archived copy, or remove the sentence around it. A link that repeats on every page sits in a template, so one change is enough.

For a redirect to another domain, open it and read what you land on. A company that merged is fine. A casino page is not.

## Protect the scripts you keep

For a script from another host that should never change, add an integrity hash so the browser refuses a file that differs:

```
<script src="https://cdn.example.org/lib-1.2.3.js"
        integrity="sha384-..." crossorigin="anonymous"></script>
```

Put the real hash of the file in place of the dots. A hash suits versioned files. It will break a script its vendor updates in place, so for those the question is whether you need the vendor at all.

## Old links deserve a second look

A link broken for one day is often a passing fault. A link broken for weeks tells visitors and search engines that nobody looks after the page. Keeping the date a link first failed separates the two, so you work on the ones that will not fix themselves.

## Keep a list of what you load

Write down every external script, stylesheet, font and frame on the site, with the reason it is there and who asked for it. When a domain turns up in a finding, the list answers in a minute whether anyone still needs it. Items nobody can explain are candidates for removal, which also means fewer parties that receive your visitors' requests.

## Check monthly

Domains expire on their own schedule, not yours, so a yearly review leaves a long window. sus.bot checks [outbound links](/checks/security-outbound-links/), [script libraries](/checks/security-javascript-libraries/) and [broken links](/checks/qa-broken-links/). External links get a light check for validity and legitimacy. They are not audited.

The [Watch plan](/watch/) runs a fresh crawl every month for 500 pages, with what changed and fix verification: €19 per domain a month or €171 a year, including VAT. Ask your assistant which external domains are new, dead or redirecting. See [pricing](/pricing/).
