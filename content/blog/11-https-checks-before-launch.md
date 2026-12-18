---
title: HTTPS checks to run before you switch over
slug: https-checks-before-launch
description: Redirects, certificates, mixed content and HSTS. What can go wrong with HTTPS on a new site and how to check.
plan: golive
keyword: HTTPS checklist before launch
week: 6
cta: golive
---

A padlock on the home page is a weak test. A new server can have a certificate that covers www but not the bare domain, images still loaded over HTTP, or an old address that answers without redirecting.

## Redirect everything to HTTPS

Request your domain with http://, with and without www. Each should answer with a 301 to the HTTPS address. Without that, someone who types the address or follows an old link starts on an unencrypted connection, and a person on the same network can read the request and send them elsewhere.

```
curl -sI http://example.com/ | grep -iE "^(HTTP|location)"
```

Also search your content for internal links that still begin with http://.

## Check the certificate on every host

For each host name you use, look for these faults:

- the certificate is for a different name,
- an intermediate certificate is missing from the chain,
- it expires soon,
- the server accepts old TLS versions or weak ciphers.

An incomplete chain is easy to miss, because a page can look fine in your own browser. In nginx, put your certificate and the intermediates in one file, your own first, and point ssl_certificate at it. Accept TLS 1.2 and 1.3.

## Find mixed content

An HTTPS page that loads a script, stylesheet or image over HTTP sends part of itself without encryption. A form that posts to HTTP is worse, and so is a password field on an HTTP page. Change the addresses where they are written. If another server has no HTTPS, copy the file to your own site. The header Content-Security-Policy: upgrade-insecure-requests makes browsers ask for the HTTPS address of each file, which only helps when the file exists there.

## Add HSTS with care

Strict-Transport-Security tells browsers to skip HTTP next time. A common value is a max-age of one year.

Before you add includeSubDomains, list every subdomain and check that each has a valid certificate. If one does not, anyone who has visited your main site can no longer open that subdomain at all, and cannot click past the error. Include old test hosts in that list.

Do not add preload at the same time. It is a separate decision, and getting off the preload list takes months.

## Behind a CDN

If a CDN sits in front of your server, two places can set redirects and headers. Check what arrives in the browser, not what your server configuration says. A CDN setting for HSTS can add includeSubDomains without a line of it appearing in your own files. Set each rule in one place and note which one, so the next person knows where to look.

## Test after DNS has moved

Certificates are often issued after the domain points at the new server, so the first minutes matter. Run the checks again once DNS has moved, then once more when the old server is switched off.

sus.bot checks [HTTPS enforcement](/checks/security-https-enforcement/), [TLS and certificates](/checks/security-tls/), [mixed content](/checks/security-mixed-content/) and [where HSTS and reality disagree](/checks/security-conflict-hsts-vs-reality/). Each finding names the host or page and the fix.

The [go-live check](/go-live/) is €49 once, excluding VAT, for 500 pages. You can ask your assistant which hosts fail and why. See [pricing](/pricing/) and the [checklist](/checklist/).
