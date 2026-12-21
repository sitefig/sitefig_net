---
title: Page titles and descriptions before a site goes live
slug: titles-and-descriptions-before-launch
description: Templates often print the same title on every page. What to check in titles, descriptions and share previews.
plan: golive
keyword: check title tags before launch
week: 5
cta: golive
---

The title is the headline of your search result and the label of the browser tab. A new site often ships with titles built by a template that nobody looked at with real content in it: the same text on hundreds of pages, or only the site name.

## Titles

Look for four faults.

- Missing, empty or doubled. A theme that prints its own title element next to the one from the CMS gives two. In WordPress, declare title-tag support and remove any title element or wp_title() call from header.php, keeping wp_head() in the head.
- Too short, or only a URL or site name.
- Too wide, so the end is cut off in results. Width is what matters, so a title with many wide letters is cut sooner than its character count suggests.
- Shared between pages. Search engines cannot tell those pages apart and may show only one.

Build the title from the page's own name first, then the section, then the site name. For paginated lists add the page number. Because one template usually causes a whole group of duplicates, fix the template and the group disappears.

## Meta descriptions

The description is the text under your title in search results. Without one you do not choose what searchers read before they click. Write one or two sentences that say what the visitor gets on this page.

Check for two description tags too. View the source, search for name="description" and note what surrounds each tag. A comment or neighbouring tag often names the plugin or theme that printed it. Switch one source off and keep the one filled from the page's own field. Do not fill every page from a site-wide default.

## Share previews

When someone pastes your link into a chat app or social network, the preview is built from Open Graph tags. Print og:title, og:type, og:image and og:url in the head, plus a twitter:card tag. Use an absolute address for the image, and fill og:url from the same value as the canonical tag. A common mistake is a fixed og:url pointing at the home page, so every shared article previews as the home page.

## Order of work

1. Fix templates that produce duplicates.
2. Write titles by hand for your most visited and most valuable pages.
3. Add descriptions to those same pages.
4. Test one link in a chat app.

Leave the long tail for after launch. A sensible template covers it well enough to start.

## Languages

On a multilingual site, check titles and descriptions per language. A template often translates the body and leaves the head in the default language, so visitors see an English result for a Dutch page.

## Find them all at once

sus.bot reports [titles](/checks/seo-title/), [meta descriptions](/checks/seo-meta-description/) and [share and structured data tags](/checks/seo-structured-data/) across the crawled pages, grouped so that you can see which template is behind a fault. Ask your assistant to list duplicate titles by template and you have your work list. It can also draft replacements from the page text, which you should read before publishing.

The [go-live check](/go-live/) covers 500 pages for €49, including VAT, with a fix list in launch order. There is a free 10-page option on [pricing](/pricing/) and a [checklist](/checklist/) for release day.
