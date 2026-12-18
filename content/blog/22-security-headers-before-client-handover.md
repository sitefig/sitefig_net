---
title: Security basics to check before you hand over a client site
slug: security-headers-before-client-handover
description: Headers, session cookies and version banners. A handover check agencies can run the same way every time.
plan: portfolio
keyword: security check before website handover
week: 11
cta: portfolio
---

The day you hand a site to a client is the day they assume it is safe to run. A short, repeatable security check before that day can avoid an awkward call later.

This is a basic hygiene check of what the site shows to a visitor. It is not a penetration test, and you should say so.

## Response headers

Look at what HTML pages send, including error pages and login pages. A header present on the home page and missing on checkout is a common gap.

- Content-Security-Policy, with default-src, object-src and base-uri set.
- X-Content-Type-Options: nosniff.
- A frame protection rule.
- Referrer-Policy and Permissions-Policy.
- Strict-Transport-Security on HTTPS responses.

## Session cookies

A session cookie holds the login. Set it with Secure, HttpOnly and SameSite=Lax, without a Domain attribute unless several subdomains share one login, and with the shortest lifetime the site can live with. Change these where the cookie is created, which is usually in the application or framework settings.

## Cross-origin access

Look at responses that carry an Access-Control-Allow-Origin header. A response that lets any website read it is fine for a public font, and not fine for anything that depends on who is logged in. Limit it to the origins that need it. Also check that a page which sets a cookie cannot be stored in a shared cache, where one visitor's response could be served to another.

## Version banners

Headers such as Server or X-Powered-By can name the exact version you run, and a stranger can look up published flaws for it. Removing the number fixes none of those flaws. It only stops advertising them. Update the software as well.

## Scripts from other hosts

For a script that should never change, add an integrity hash so the browser refuses a modified file. For vendor scripts that update in place this does not work, so decide whether the vendor is needed at all.

## The rest of the handover

1. No development build or debug output in production.
2. No backup files or .env in the web root.
3. No keys in page source.
4. Third-party scripts listed, each with someone who knows why it is there.
5. Certificate renewal automated and tested.
6. Domain registrar access in the client's name.

Write the result down with the date and give it to the client. It shows what was true at handover, which helps both sides when something changes later.

Test as a logged-out visitor and again as a logged-in one, because the headers and cookies can differ between the two.

## Make it standard

Put these settings in your starter project and server template, so a new site passes before anyone checks. Then the handover run only finds what is specific to this client.

## Across the portfolio

sus.bot checks [headers](/checks/security-headers/), [cookie flags](/checks/security-cookie-flags/), [exposure](/checks/security-exposure/) and [headers that differ across the site](/checks/security-conflict-headers-across-site/).

[Portfolio](/portfolio/) covers 5,000 pages a month with all client sites side by side and everything in the Evidence plan, for €199 a month or €1,990 a year, excluding VAT. Ask your assistant which clients lack a given header and fix the shared cause once. See [pricing](/pricing/) and [exposed files and keys](/blog/exposed-files-and-keys/).
