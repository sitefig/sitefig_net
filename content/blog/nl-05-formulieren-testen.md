---
title: Formulieren die verzonden lijken maar nooit aankomen
slug: formulieren-testen
description: Een fout in een formulier kost je aanvragen zonder dat je het merkt. Deze controles doe je voor de livegang.
plan: golive
keyword: formulier testen website
week: 5
cta: golive
lang: nl
---

De bezoeker vult het formulier in, drukt op verzenden en denkt dat het gelukt is. De aanvraag komt nooit aan en jij weet van niets. Dat is een gemiste klant.

## Oorzaken

- Een veld zonder name-attribuut. De browser verstuurt de waarde dan niet.
- Een action die een fout geeft, omdat de verwerking niet mee is verhuisd.
- Een action die nog naar de testserver wijst.
- Een mailto:-actie, die alleen werkt als de bezoeker een mailprogramma heeft ingesteld.

## Testen als een bezoeker

1. Verstuur elk formulier met geldige gegevens en kijk of het aankomt waar iemand het leest. Controleer ook de map ongewenste mail.
2. Laat een verplicht veld leeg en lees de foutmelding. Zegt ze welk veld en hoe je het oplost?
3. Plak tekst in elk veld. Wie plakken blokkeert, maakt het lastig voor mensen met een wachtwoordmanager of motorische beperking.
4. Test op een telefoon.

Safari op iPhone zoomt in bij velden met tekst kleiner dan 16 pixels. Zet de lettergrootte van invoervelden daarom op minstens 16px. Zet zoomen niet uit, want sommige bezoekers hebben het nodig.

## Privacy in dezelfde ronde

Kijk of het formulier via HTTPS verzendt, of er een link naar de privacyverklaring bij de knop staat, of het vinkje voor marketing leeg staat en of je alleen vraagt wat nodig is.

## Controle op de hele site

sus.bot controleert [formulieren die invoer verliezen](/checks/qa-broken-forms/), [geblokkeerd plakken](/checks/qa-usability-rules/) en [privacy bij formulieren](/checks/privacy-forms/). Of de mail in je postvak aankomt, kun je alleen zelf nagaan.

De [livegangcontrole](/go-live/) kost €49 excl. btw voor 500 pagina's. Zie de [checklist](/checklist/) en de [prijzen](/pricing/).
