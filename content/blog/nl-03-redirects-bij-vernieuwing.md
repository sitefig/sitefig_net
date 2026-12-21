---
title: Redirects regelen bij een vernieuwde website
slug: redirects-bij-vernieuwing
description: Nieuwe adressen vragen om doorverwijzingen vanaf de oude. Zo voorkom je fouten en lange ketens na de livegang.
plan: golive
keyword: redirects nieuwe website
week: 3
cta: golive
lang: nl
---

Bij een vernieuwing veranderen vaak de adressen. Bladwijzers, links van andere sites en zoekresultaten wijzen nog naar de oude. Zonder doorverwijzing eindigt de bezoeker op een foutpagina en verliest de pagina zijn plek in de zoekresultaten.

## Maak eerst een lijst

Verzamel alle huidige adressen uit je sitemap, CMS-export en statistieken voordat de nieuwe site live gaat. Daarna is de oude site weg. Kies per adres:

- verhuisd: noteer het nieuwe adres;
- samengevoegd: noteer de pagina waarin het is opgegaan;
- bewust verwijderd zonder vervanger: antwoord met status 410.

## Eén stap met status 301

Verwijs elk oud adres rechtstreeks door naar de eindbestemming. Elke extra stap kost tijd, en crawlers volgen er maar een beperkt aantal. Kijk ook naar de regels van een vorige vernieuwing, want daar ontstaan ketens.

```
location = /oud-pad {
    return 301 https://www.voorbeeld.nl/nieuw-pad;
}
```

Stuur niet alles naar de homepage. De bezoeker vindt daar niet wat de link beloofde, en zoekmachines behandelen zo'n verwijzing als een ontbrekende pagina.

## Eigen links en domeinvarianten

Pas menu, footer en teksten aan zodat ze direct naar het nieuwe adres wijzen. Test ook http en https, met en zonder www. Alle vier horen in één stap op hetzelfde adres uit te komen.

## Na de livegang

Vraag elk oud adres op en noteer het resultaat. sus.bot meldt [statuscodes en redirects](/checks/seo-status-and-redirects/), waaronder ketens, lussen en interne links die nog omleiden.

De [livegangcontrole](/go-live/) kost €49 incl. btw voor 500 pagina's en de resultaten blijven in je account. Zie de [checklist](/checklist/), de [prijzen](/pricing/) en [noindex na de livegang](/blog/noindex-na-livegang/).
