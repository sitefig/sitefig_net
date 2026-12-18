---
title: Accessibility checks across client sites
slug: accessibility-checks-across-client-sites
description: How an agency can test many sites the same way, fix shared causes first and report honestly to clients.
plan: portfolio
keyword: accessibility audit for agencies
week: 7
cta: portfolio
---

The European Accessibility Act applies to listed consumer services after 28 June 2025, so a client may well ask whether their site is all right. An honest answer needs the same method on every site and a clear line between what a tool tested and what a person did not yet check.

## Agree on the method

Decide once, for all clients:

- which level you test against, normally WCAG level A and AA,
- which page types are in the sample: home, list, detail, form, checkout, account, documents,
- how you record manual decisions,
- what you say about untested criteria.

A criterion without findings is not the same as a criterion that passed. Write that in every report, so nobody reads silence as approval.

## Weigh agreement between scanners

Different engines report different things. A failure that two or more scanners agree on is a good place to start, because it is less likely to be a false alarm. Items one engine cannot decide go on a review list for a person.

## Fix in the shared layer

Agencies reuse components. A form field without a label, a focus outline removed in the base stylesheet, a carousel without a pause button: these travel from project to project. Fix them in your starter or component library, then update the client sites that use it. One decision per template is usually enough for review questions too.

## Do not forget documents

Menus, price lists and annual reports are often PDF files. An untagged or scanned PDF cannot be read properly by a screen reader. Export again from the source file with real headings, table header rows, alternative texts, a title and a language. Where you can, publish the content as a web page.

## Check what only appears after a click

A scan of the loaded page misses the menu, the dialog, the accordion and the error messages of a form. Some failures only show once these are used. Include them in the method, and test at phone width as well as on a desktop, because the two layouts often use different components.

## Overlays

Some clients already run an accessibility overlay widget. Test with and without it. The widget changes what scanners see, and the widget itself can have failures. Report both results and let the client decide with facts in hand.

## Report to the client

Keep the report short: what fails, on which templates, what you will change, and what still needs a person. Never write that the site is approved or meets the law. You can say which findings relate to which success criterion.

Keep the earlier reports. They show what was tested before and what changed since.

## Tooling

sus.bot checks [automated failures](/checks/accessibility-automated/), [PDF files](/checks/accessibility-pdf/), [Office files](/checks/accessibility-office-documents/) and [overlays against the source](/checks/accessibility-conflict-overlay-vs-source/).

With [Portfolio](/portfolio/) you get 5,000 pages a month across your sites, all client sites side by side, and everything in the Evidence plan, for €199 a month or €1,990 a year, excluding VAT. Ask your assistant which failure affects the most client sites and start there. Details are on [pricing](/pricing/), and [the Act itself is explained here](/blog/european-accessibility-act-websites/).
