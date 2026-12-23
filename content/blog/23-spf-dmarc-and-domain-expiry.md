---
title: Mail records and domain expiry to watch every month
slug: spf-dmarc-and-domain-expiry
description: A missing DMARC record or a lapsed domain hurts more than a slow page. What to check and who fixes it.
plan: watch
keyword: check SPF and DMARC records
week: 12
cta: watch
---

Website owners watch the site and forget the two things around it: the domain registration and the DNS records that say who may send mail in your name. Both sit with whoever set them up, and both fail quietly.

## Mail that pretends to be you

Without working rules, anyone can send mail that shows your domain as the sender, and the receiving server has no instruction to refuse it. Customers get invoices and password messages that look like yours.

SPF lists the systems allowed to send for your domain. Publish exactly one SPF record, list your senders and end it with -all. Two records, or too many DNS lookups, make SPF fail even for your own mail.

DMARC tells receivers what to do with mail that fails and where to send reports. Publish it, read the reports, then move the policy from none to quarantine to reject. A policy left at none only observes.

```
_dmarc.example.com.  TXT  "v=DMARC1; p=none; rua=mailto:dmarc@example.com"
```

DKIM signs each message. Send yourself a mail from every system that sends as your domain and look for a DKIM-Signature header. Where it is missing, switch on signing in that service and publish the key record it gives you.

## Before you tighten

Add every real sender first: the newsletter tool, the invoicing system, the helpdesk, the web form. Tightening a policy with one forgotten sender will send that mail to junk.

## Read the reports

A DMARC report address receives summaries of who sent mail in your name and whether it passed. Read them before each tightening step. An unknown sender is either a system you forgot or someone pretending to be you, and only the first needs adding to SPF. Send reports to a mailbox that several people can open, and agree who looks at it and how often. If nobody does, the policy will stay at none for years.

## Domain expiry

When a registration lapses, the website and all mail stop. After the grace period anyone can register the name and receive your visitors and your mail, password resets included.

- Turn on automatic renewal.
- Check the payment method has not expired.
- Send registrar reminders to a shared mailbox, not to one person.

DNSSEC protects the records themselves. Switch on signing at the DNS host first, then add the record it gives you at the registrar, in that order.

## Who does it

Web teams rarely own DNS. Pass the finding to whoever does, with the exact record to publish, and check back.

Test a domain change the same way as a release. After you move mail to a new provider or add a sending tool, send a message to an outside mailbox and read its headers to see whether SPF, DKIM and DMARC passed.

## Monthly, not once

Senders are added by departments without telling anyone, and cards expire. sus.bot checks [mail authentication](/checks/security-email-authentication/) and [domain registration](/checks/security-domain/).

The [Watch plan](/watch/) runs a fresh crawl every month for 500 pages with what changed and fix verification, at €19 per domain a month or €171 a year, including VAT. Ask your assistant "are our mail records still right, and when does the domain expire?" See [pricing](/pricing/) and [lapsed domains you still link to](/blog/lapsed-domains-you-still-link-to/).
