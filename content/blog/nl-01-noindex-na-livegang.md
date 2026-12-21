---
title: Controleer noindex voordat je site live gaat
slug: noindex-na-livegang
description: Eén instelling van de testsite kan je nieuwe website uit Google houden. Zo controleer je dat voor de livegang.
plan: golive
keyword: noindex na livegang
week: 1
cta: golive
lang: nl
---

Een testsite hoort niet in de zoekresultaten, dus zet iemand indexeren uit. Daarna gaat de site live en blijft die instelling staan. Alles werkt, niemand merkt iets, en zoekmachines doen precies wat de site vraagt: de pagina's niet opnemen.

## Waar de instelling zit

- In het CMS of de sitebuilder. WordPress heeft een vinkje dat zoekmachines vraagt de site niet te indexeren.
- In de configuratie van server of CDN, die een X-Robots-Tag-header toevoegt. Die zie je niet in de broncode.
- In een sjabloon dat een robots-metatag met de waarde noindex in de head zet.

## Zo controleer je het

1. Bekijk de broncode van een pagina en zoek op name="robots".
2. Vraag de headers op:

```
curl -sI https://www.voorbeeld.be/ | grep -i x-robots-tag
```

3. Doe dit voor elk type pagina en elke taal. De homepage zegt weinig over de rest.

Vind je een noindex, haal die dan weg op de plek waar hij wordt ingesteld. Een losse pagina aanpassen helpt niet als een sjabloon of serverregel hem terugzet.

## Kijk ook naar robots.txt

Op testsites staat vaak Disallow: /. Die regel kan meegaan naar productie. Let ook op deze combinatie: blokkeert robots.txt een pagina met noindex, dan kan een crawler de noindex niet lezen. De pagina kan dan toch in de resultaten blijven staan, zonder beschrijving.

Controleer na de laatste deploy, niet alleen op de testomgeving. Kijk een week later nog eens.

## Hulp nodig

sus.bot controleert [indexeerbaarheid](/checks/seo-indexability/) en [robots.txt](/checks/seo-robots-txt/) op de gecrawlde pagina's. Je koppelt de resultaten aan je AI-assistent en kunt vragen welke pagina's op noindex staan.

De [livegangcontrole](/go-live/) kost €49 incl. btw voor 500 pagina's. Zie ook de [checklist](/checklist/) en de [prijzen](/pricing/).
