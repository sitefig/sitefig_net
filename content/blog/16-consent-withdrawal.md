---
title: Test what happens when a visitor withdraws consent
slug: consent-withdrawal
description: Cookies and tags often survive after consent is taken back. A test you can run and what to change.
plan: evidence
keyword: withdraw cookie consent test
week: 8
cta: evidence
---

Teams test the accept button. Some test reject. Few test the third path: a visitor accepts, browses, changes their mind and withdraws.

A frequent result is that the banner closes and nothing else happens. The visitor took the consent back and the identifier set with it is still in the browser.

## The rule it relates to

Article 7(3) of the GDPR gives the right to withdraw consent at any time. People must be told so before they consent, and withdrawing must be as easy as giving consent. So two questions matter: can the visitor find the way back, and does the site act on it?

## A test in eight steps

1. Open a private window with developer tools open.
2. Accept all categories.
3. Visit two or three pages.
4. Note cookies, local storage entries and third-party hosts.
5. Find the control to change your choice. Count the clicks.
6. Withdraw everything.
7. Reload and visit more pages.
8. Compare with step 4.

Look for cookies that should have been removed and requests to vendors that should have stopped.

## Why tags keep firing

A tag that was allowed on the first page may read the consent state only once. It has to check on every page load. In a tag manager, look at the trigger: a rule that fires on "consent given" has no matching rule to hold the tag back after the choice changes.

## Why cookies stay

Some consent tools can delete the cookies of a category when its consent is withdrawn. Others only block future scripts. Where your tool cannot delete an item, such as a value in local storage, delete it in your own code on the withdrawal event. A cookie set for another domain cannot be removed by your code, so stopping the requests to that vendor is what you can do.

## While you test

Check the related faults. Does the choice survive a move to a subdomain, or is it asked again? Does a banner that says no cookies are used match reality? Do trackers fire after a reject?

## Give the way back a visible place

Put a link to the choice settings where people look for it, such as the footer of every page. A control that only appears in the first banner, and disappears once dismissed, leaves the visitor with nothing to use except clearing the browser. Count the steps to accept and the steps to withdraw, and compare the two numbers.

## Record the result

Write down the date, the pages tested, what remained and what was changed. If someone asks later, a dated record shows what you checked at that time. Repeat after any change to the consent tool or the tag manager.

## Automated testing

sus.bot [exercises the banner](/checks/privacy-consent-banner/) and compares [the offered choice with what the site does](/checks/privacy-conflict-banner-vs-behaviour/), including cookies that stay after withdrawal.

The [Evidence plan](/evidence/) costs €49 per domain a month or €441 a year, including VAT, and covers 1,000 pages a month, with a dated evidence file in every crawl. It shows behaviour observed by the crawl; it does not decide whether your consent meets the law. See [pricing](/pricing/) and [trackers that load before any choice](/blog/trackers-before-consent/).
