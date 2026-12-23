---
title: Which third parties load before your visitor has chosen
slug: trackers-before-consent
description: A cookie banner does not stop a tag by itself. How to find requests and device reads that happen before consent.
plan: evidence
keyword: trackers before consent
week: 1
cta: evidence
---

A consent banner on screen says nothing about what the browser is doing behind it. Tags added to a template, fonts from another host, an embedded video or a chat widget can all send requests before the visitor has touched a button.

The effect is direct: data leaves the browser before the visitor agreed.

## What counts as activity before consent

Cookies are the familiar part. They are not the whole of it.

- Requests to third-party hosts, including pixels and beacons.
- Values written to local storage or IndexedDB.
- Scripts that read device characteristics, such as fingerprinting calls or high-entropy client hints.
- Embedded media and fonts served by another company.

A banner that only blocks cookies does not stop the last three.

## The rules this relates to

Article 5(3) of the ePrivacy Directive says that storing information on a user's device, or reading information already stored there, is allowed only with consent after clear information. It makes an exception for what is needed to transmit a communication or is strictly necessary for a service the user asked for.

National law carries this out. In the Netherlands it is article 11.7a of the Telecommunications Act, which also has an exception for low-impact analytics. In Belgium it is article 10/2 of the Act of 30 July 2018. Where processing rests on consent, article 7 of the GDPR asks the controller to be able to demonstrate it.

Whether a particular tag falls under an exception is a legal judgement. A crawler shows you what happened. It does not decide that question for you.

## How to check by hand

1. Open a private window with the developer tools already open on the network tab.
2. Load the page and do not touch the banner.
3. Sort requests by domain and write down every host that is not yours.
4. Open the storage panel and list cookies and local storage entries.
5. Repeat on a few page types. Product pages, checkout and campaign landing pages often load tags the home page does not.

Then reject all, reload and compare. A tag that fires after rejection is a different fault from one that fires before the choice, and both need their own fix.

## How to fix it

For each host, pick one of three options: remove it, host the file yourself, or load it only after consent. Fonts can usually be served from your own domain. Videos and maps can show a placeholder and load after a click. Name the parties you keep in your privacy policy.

Waiting for consent has to be set where the tag is loaded, in the tag manager or in the template. Changing the banner text does nothing for the request.

## What the evidence file holds

sus.bot records [third parties and trackers](/checks/privacy-trackers/), [what happens against the banner's choice](/checks/privacy-conflict-banner-vs-behaviour/) and [device access](/checks/privacy-device-access/). For each host it can say when it was contacted and through which script it arrived.

The [Evidence plan](/evidence/) is €49 per domain a month or €441 a year, including VAT, for 1,000 pages a month. Every crawl comes with a dated evidence file, and findings are linked to the standard or law article they relate to. That link points you to the text to read. It is not a legal verdict, and an automated check cannot certify anything. Your audit data stays in your account until you delete the project.
