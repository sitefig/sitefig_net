---
title: Broken links and the 404 page at launch
slug: broken-links-and-404-page
description: Find dead links, empty hrefs and a 404 page that answers 200 before your visitors do.
plan: golive
keyword: broken link check before launch
week: 7
cta: free
---

A new site is full of links that were typed by hand or copied from the old one. Some point at pages that were renamed during the build. Some still point at localhost. A visitor who follows one reaches an error and has to search again, or leaves.

## Kinds of broken link

- The target returns 404 or 410.
- The host cannot be found, times out or has a certificate error.
- The page loads but the anchor after # does not exist. Give the section that id, or remove the fragment.
- The address is empty or malformed, or points to a local machine or a file path. A local address also shows outsiders a name from your internal network.
- A typo, such as a missing letter in a path. These are the cheapest to fix.

A link to unsubscribe, cancel or delete an account deserves its own look. If it is broken, the person cannot do what you promised.

## Confirm before you delete

Automated checkers can be refused by bot protection. Before removing an external link, open it yourself, ideally on another network. If it loads for you and fails only for the checker, leave it.

## Where to fix

If many pages share one broken link, it is in a template, menu or footer. Change it there once. Editing pages one by one wastes an afternoon and misses some.

## The 404 page

Ask your site for an address that cannot exist:

```
curl -s -o /dev/null -w "%{http_code}\n" https://www.example.com/no-such-page-xyz
```

The answer should be 404. If it is 200, search engines are told the page exists. This often happens with single page applications and with catch-all rules that send unknown addresses to the home page. Remove the catch-all and make the handler send status 404.

Then look at the page itself. It should use your own design and offer a way on: the menu, a search field or links to the main sections. The stock error page of a framework or web server leaves the visitor with nowhere to go.

## Links inside documents

PDF and Office files carry their own links, and they are easy to forget because nobody edits them after publishing. A price list that points to last year's order form sends people to an error just as a page would. Open the source file, fix the link, export again and replace the file at the same address, so existing links to the document keep working.

## Before and after DNS

Check links on staging, then again on the live domain. Absolute links that pointed at the staging host pass the first test and fail the second.

Note which links you chose to leave, so the next person does not chase them again.

## A crawl that lists them

sus.bot follows internal links and reports [broken links](/checks/qa-broken-links/) with the page and link text, and tests [what unknown addresses answer](/checks/qa-error-pages/). Targets on other sites get a validity check.

The free plan covers all modules and starts when you press Crawl now. For a whole launch, the [go-live check](/go-live/) covers 500 pages at once for €49, including VAT. See [pricing](/pricing/) and the [checklist](/checklist/). If old addresses are moving, pair this with [redirects during a relaunch](/blog/redirects-during-relaunch/).
