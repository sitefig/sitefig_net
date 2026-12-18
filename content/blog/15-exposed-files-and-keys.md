---
title: Files and keys that should not be public on launch day
slug: exposed-files-and-keys
description: Backups, .env files, source maps, API keys and debug output. What to remove before a site goes live.
plan: golive
keyword: exposed files website security check
week: 8
cta: golive
---

Deploys copy folders. A folder can hold a database dump made last week, a .git directory, an .env file or a zip of the old site. If the web server serves it, anyone who guesses the name can download it.

## Open files and listings

Check for configuration files, backups, source maps you did not mean to publish, and directory listings. Remove them from the web root, or move them outside it. A server rule that refuses addresses containing /.git or /.env helps, but it does not cover backups and dumps. Those have to be deleted.

If a file that was public held a password or a key, change it. Deleting the file does not undo a download.

Only test sites you own or are asked to test. sus.bot runs its exposed-file check on verified domains only, and requests a short published list of paths.

## Keys in the page source

View the source and the scripts your site sends. A secret key in either is readable by everyone, who can then use the service in your name and at your cost.

1. Revoke the key at the provider first.
2. Create a new one and keep it on the server, in an environment variable or a secrets store.
3. If the browser has to call the service, route the call through your server, or use a key the provider lets you restrict to your domain.
4. Check the provider's usage log.

Removing the key from the page without revoking it is not enough, because copies of the page exist. Look in data that the framework hands to the browser for hydration too, since server values can slip in there.

## Development mode left on

A development build is larger and slower and carries internals meant for developers. A development server on the live site may serve your source code. If the site is started with vite, next dev or webpack serve, replace it with the production build and a production server. Check that no development file is loaded from a CDN.

## Error output

A stack trace on a page names file paths, database tables, library versions and sometimes a query with its values. Show visitors a plain error page, write the details to a log, and then fix the error. Turn off debug mode in the application settings.

Check the old hosts too, since a forgotten copy of the site can hold the same files.

## When to check

Run these after the production deploy, on the live host. The test environment is allowed to be noisy, production is not. Then run them again after the next release, since the deploy script is what put the file there.

sus.bot reports [exposed files, secrets, debug output and development builds](/checks/security-exposure/), with the address and the fix. Secret values belong in your vault, so read the finding, then rotate.

The [go-live check](/go-live/) covers 500 pages for €49, excluding VAT, and the results stay in your account. It runs in your AI assistant, which sends what it reads to its own model provider, so keep that in mind for security findings. Your audit data stays in your account until you delete the project. See [pricing](/pricing/) and the [checklist](/checklist/).
