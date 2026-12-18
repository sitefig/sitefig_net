---
title: Forms that look sent and never arrive
slug: forms-that-lose-messages
description: A broken form action or a missing field name loses enquiries silently. Launch checks for every form.
plan: golive
keyword: test website forms before launch
week: 9
cta: golive
---

The worst form fault is quiet. The visitor fills it in, presses send and believes it worked. The message, order or request never reaches you. Each one is a lost lead or customer, and you do not know it happened.

## Causes

- A field without a name attribute. The browser does not send its value.
- An action that returns an error, often because the handler did not move with the site.
- An action that still points at the staging server.
- A mailto: action, which depends on the visitor having a mail program set up.

Fix the target in the form block, plugin settings or template, then send a test submission and check that it arrives in the inbox or system where someone reads it. A success message on screen proves nothing.

## Test like a visitor

1. Submit each form with valid data.
2. Submit with a missing required field and read the error. Does it say which field and how to fix it?
3. Paste into every field. A script that blocks pasting forces people to retype addresses, long reference numbers or passwords from a password manager, and causes more typos. People with motor or memory impairments are hit hardest. Remove the listener that cancels the paste event.
4. Try it on a phone.

## The iPhone zoom

If an input, select or textarea has text smaller than 16 pixels, Safari on iPhone zooms the page when the visitor taps it, and they have to zoom out again. Set the font size to at least 16px on small screens. Check form plugin stylesheets, which often set it smaller. Do not solve it by disabling zoom in the viewport tag, because that blocks visitors who need to zoom.

## Privacy basics on the same pass

While each form is open, check that:

- it posts over HTTPS,
- a link to the privacy policy sits next to the submit button,
- marketing boxes are unticked,
- it asks only for what it needs.

## Forms that are easy to miss

The contact form gets tested. The others often do not: newsletter signup in the footer, the job application, the quote request on one landing page, the password reset, the form in a popup. Build a list from a crawl or from your CMS, and tick each one off with the date and the address where the test message arrived.

## Make it a habit

Put a test submission in your release list, and repeat it after plugin updates. A spam filter change can swallow mail even when the form itself is fine, so look in the junk folder too.

Name one person who receives the test messages, so someone notices when they stop arriving.

## What a crawl can and cannot do

sus.bot checks for [forms that lose input](/checks/qa-broken-forms/), [usability rules such as blocked pasting](/checks/qa-usability-rules/), [form privacy](/checks/privacy-forms/) and [phone layout](/checks/seo-mobile/). These checks read the markup and behaviour. Whether the mail arrives in your inbox is something only you can confirm.

The [go-live check](/go-live/) is €49 once, excluding VAT, for 500 pages checked now, with a fix list in launch order. See [pricing](/pricing/) and the [checklist](/checklist/).
