---
title: Does your cookie list match what the browser receives
slug: cookie-list-vs-cookies-set
description: Published cookie lists drift from reality. How to compare the list with a scan and fix the differences.
plan: evidence
keyword: cookie declaration scan
week: 4
cta: evidence
---

A cookie list is what you tell visitors you do. It was probably written when the consent tool was installed. Since then a marketing tool arrived, another one left, and a plugin update started setting something new. The browser now shows something else.

## Four kinds of difference

Compare the published list with what a crawl actually observes. You will find some of these.

- A cookie is set but not listed.
- A cookie is listed but never seen. It may still appear at checkout or after login, so ask before you delete the entry.
- The listed lifetime differs from the real one.
- The listed provider differs from the host that sets it.

There is a fifth, less visible: the purpose in the list contradicts what the cookie is known to do. A cookie filed under the wrong purpose is asked for under the wrong heading, or not asked for at all.

## Also compare the privacy policy

The policy names who receives visitor data. Compare those names with the hosts the browser actually contacts. A vendor the browser contacts and the policy leaves out is a gap anyone can show with a network log. A vendor named and no longer used should come out, once the team that owned it confirms. A sentence saying no third parties are involved needs rewriting if there are any.

## The articles this relates to

At the moment of collection, GDPR article 13(1)(e) asks the controller to tell people the recipients or categories of recipients of their data. Article 13(2)(a) asks for the storage period, or the criteria used to decide it. Article 5(1)(a) requires processing that is transparent to the person concerned.

Storing and reading information on a device also relates to article 5(3) of the ePrivacy Directive, which requires consent with an exception for what is strictly necessary.

## How to fix the list

1. Find what sets each unlisted cookie, using the page where it was seen.
2. Add it with purpose, provider and lifetime, or stop setting it.
3. Give it the right category in the consent tool, so its script waits for the matching consent.
4. Correct lifetimes to the observed values, or change the cookie to match the list.
5. If your consent platform generates the list, run its scan again and compare. Do not assume it found everything.

Then give the list of hosts and vendors to whoever keeps the processing register, so the register and the policy move together.

Keep the old version of the list with its date, so you can show what was published when.

## Keeping it true

A one-off clean-up lasts until the next marketing request. Repeat the comparison on a schedule, and after any change to the tag manager.

sus.bot checks [the declaration against the scan](/checks/privacy-conflict-declaration-vs-scan/), [cookies and storage](/checks/privacy-cookies/) and [the policy against the vendors contacted](/checks/privacy-conflict-policy-vs-vendors/). With the [Evidence plan](/evidence/) you get 1,000 pages a month and a dated evidence file with every crawl, for €49 per domain a month or €441 a year, including VAT. The findings are linked to the article they relate to; whether your setup meets it is a judgement for you or your adviser. See [pricing](/pricing/).
