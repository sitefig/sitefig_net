---
title: Test leftovers that reach the live site
slug: leftovers-before-launch
description: Placeholder text, undefined values, staging links and default icons. What to search for before a site goes live.
plan: golive
keyword: pre-launch website QA
week: 3
cta: free
---

Most launch embarrassments are small. A paragraph of filler on a service page. A price that reads NaN. A link to the staging server in the footer. Each one tells a visitor the site was not finished, and each is cheap to fix while you still remember where it came from.

## Filler and notes

Search the rendered text, not just the CMS, for filler from the theme or a demo import. Filler looks unfinished, and a page of it has nothing a search engine can match to a question.

Look for notes meant for the team too: "TODO", "check with client", "test entry". Such a note can reveal names, test data or plans that were not meant to be public. If it came from a test entry, delete the entry. If your team keeps notes in content fields, move them to a field that is never shown.

Replace filler with real text, or unpublish the page until the text exists.

## Values that did not fill in

A button labelled undefined or a total that shows NaN usually means data did not load or a field was renamed. Visitors read it as a broken page and stop before buying or sending the form.

Find which template field or API response fills the element. Fix the data, and make the template show a fallback or hide the element when the value is empty.

## Characters that came through wrong

Watch for visible asterisks and square brackets from Markdown that was never rendered, for HTML codes such as the one for an ampersand shown as text, and for garbled accented letters after an import. Escaped HTML in visible text normally means the text was escaped twice.

## Links to staging

Search for your staging and preview hostnames in links, image sources, scripts and stylesheets. Visitors who follow them land on an unfinished site, and files loaded from there stop working when that server is switched off. A staging host can also hold features or data that are not public yet, and search engines find it through these links. Point everything at the live site and put staging behind a password.

## Framework defaults

Two things often survive: the stock favicon and the stock 404 page of the framework. Replace the icon file and declare it in the head of every page. Give the 404 page your own layout. In a Vite project the default icon is public/vite.svg with its link in index.html, and Next.js app projects use app/favicon.ico.

## A short routine

1. Search for filler words and team notes.
2. Search for undefined, NaN and empty prices on templates that show numbers.
3. Search the source for staging hostnames.
4. Open a page that does not exist.
5. Look at the browser tab.

Do it on one page of each template, then on the whole site.

## Let a crawl do the reading

sus.bot checks for [leftovers that were shipped](/checks/qa-shipped-leftovers/): filler, unfilled template values, notes, staging hosts and framework defaults, with the page and the place on the page for each.

You can start with the free plan: all modules, a connector to your results, and fix steps for every finding. For a launch with more pages, the [go-live check](/go-live/) covers 500 for €49, excluding VAT. See [pricing](/pricing/) and the [checklist](/checklist/).
