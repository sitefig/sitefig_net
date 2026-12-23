---
title: Cookie lifetimes that run longer than you say
slug: cookie-lifetimes-vs-stated-retention
description: Renewing expiry dates and endless local storage can outlast your stated period. How to measure and fix it.
plan: evidence
keyword: cookie retention period check
week: 12
cta: evidence
---

Your cookie list says six months. The browser says two years. Or the list says six months and the expiry date moves forward on every visit, so a regular visitor is recognised for as long as they keep coming back.

A cookie or stored identifier that outlives the published period keeps recognising people after you said you would stop.

## Where the difference comes from

- A vendor script sets its own lifetime and the list was copied from an old vendor page.
- A cookie is rewritten on each page load, which resets its expiry.
- A value in local storage has no expiry at all, because local storage does not expire on its own.
- A cookie described as a session cookie has a date and survives closing the browser.
- The stored consent choice is kept longer than the banner or policy says.

## The articles this relates to

GDPR article 5(1)(e) limits how long personal data are kept in a form that identifies people, to no longer than needed for the purpose. Article 13(2)(a) asks the controller to tell people the storage period, or the criteria used to set it. A published period is a statement people can check.

## Measure it

1. Clear the browser and load your site with consent accepted.
2. Read the expiry of each cookie in the storage panel and subtract today's date.
3. Note local storage and IndexedDB identifiers.
4. Come back a few days later and read the expiry again. A later date means it renews.
5. Compare with the published list.

Measure in more than one browser and record which you used.

Write down the date, browser and pages for each measurement, so you can repeat it the same way.

## Fix it

For cookies your own code sets, set the expiry to the stated period and write the cookie only when it does not exist yet. For local storage, store a date with the value and delete both when the period is over.

For vendor cookies, look for a lifetime setting in the tool. If there is none, say the real period in the list, including that it restarts on each visit. For the consent choice, set the tool's storage time to the stated period so visitors are asked again when you said they would be.

The honest fix is one of two: shorten the lifetime, or state the real one.

## Keep the list and the code together

The period in the list drifts when a developer changes an expiry and nobody tells the author of the text. Note next to each entry who sets the cookie and where. When a release touches that code, the list is part of the change.

## With a dated record

sus.bot compares [observed retention with what the site states](/checks/privacy-conflict-retention/) and lists [cookies and storage](/checks/privacy-cookies/). Findings show the stated and observed values side by side so you can verify them yourself.

The [Evidence plan](/evidence/) costs €49 per domain a month or €441 a year, including VAT, for 1,000 pages a month, with a dated evidence file in every crawl. It relates findings to articles and does not decide legal questions. See [pricing](/pricing/) and [your cookie list against reality](/blog/cookie-list-vs-cookies-set/).
