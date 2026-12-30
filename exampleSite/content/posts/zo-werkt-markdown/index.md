---
title: Zo werkt Markdown
description: De basis van Markdown, met bij elk onderdeel wat je typt en wat de lezer krijgt.
date: 2026-12-30T10:00:00+01:00
toc: true
tags:
  - markdown
  - schrijven
---

Markdown is platte tekst met een paar leestekens die de structuur aangeven. Je schrijft in een gewoon tekstbestand met de extensie `.md`, en Hugo maakt er HTML van. Dit bericht volgt de onderwerpen van [Markdown basics op markdown.org](https://markdown.org/basics/). Bij de meeste onderdelen zie je eerst wat je typt en daarna het resultaat.

<!--more-->

## Blokken en tekst

Een Markdown-bestand bestaat uit blokken, zoals alinea's, koppen en lijsten. Tussen twee blokken staat een lege regel. Binnen een blok kun je delen van de tekst markeren, bijvoorbeeld als link of als code.

## Koppen

Begin een regel met een of meer hekjes en een spatie. Het aantal hekjes bepaalt het niveau, van 1 tot en met 6.

```markdown
## Hoofdstuk
### Paragraaf
#### Onderdeel
```

De titel van een bericht is in dit theme al de kop van niveau 1. Begin in je tekst daarom met twee hekjes en sla geen niveau over. Wie een schermlezer gebruikt, kan dan van kop naar kop door het bericht.

## Alinea's en regeleinden

Een lege regel begint een nieuwe alinea. Een enkele nieuwe regel telt als een spatie.

```markdown
Deze twee regels
vormen één alinea.

Dit is een nieuwe alinea.
```

Het resultaat:

Deze twee regels
vormen één alinea.

Dit is een nieuwe alinea.

Wil je binnen een alinea toch op een nieuwe regel verder, eindig de regel dan met een backslash of met twee spaties. Dat past bij een adres of een gedicht.

```markdown
Dorpsstraat 1\
1234 AB Voorbeeldstad
```

Het resultaat:

Dorpsstraat 1\
1234 AB Voorbeeldstad

## Nadruk

Zet sterretjes direct om de woorden heen. Onderstrepingstekens werken ook.

```markdown
Dit is *nadruk*.
Dit is **belangrijk**.
Dit is ***allebei***.
Dit is ~~vervallen~~.
```

Het resultaat:

- Dit is *nadruk*.
- Dit is **belangrijk**.
- Dit is ***allebei***.
- Dit is ~~vervallen~~.

Doorhalen hoort niet bij de oorspronkelijke Markdown, maar Hugo ondersteunt het wel. Voor onderstrepen en kleur heeft Markdown geen eigen notatie.

## Lijsten

Gebruik een streepje voor een lijst zonder volgorde. Een sterretje of plusteken mag ook.

```markdown
- Appels
- Peren
  - Conference
  - Doyenné
- Pruimen
```

Het resultaat:

- Appels
- Peren
  - Conference
  - Doyenné
- Pruimen

Telt de volgorde, gebruik dan cijfers met een punt.

```markdown
1. Kook het water.
2. Zet de thee.
3. Wacht drie minuten.
```

Het resultaat:

1. Kook het water.
2. Zet de thee.
3. Wacht drie minuten.

Spring een onderliggende lijst in tot onder de tekst van het punt erboven. Bij een streepje zijn dat twee spaties, bij `1.` drie.

## Links

Zet de linktekst tussen vierkante haken en het adres tussen ronde haken.

```markdown
Lees de [documentatie][hugo].
Ga naar [Lijsten](#lijsten).

[hugo]: https://gohugo.io/
```

Het resultaat:

Lees de [documentatie][hugo].
Ga naar [Lijsten](#lijsten).

[hugo]: https://gohugo.io/

De eerste link gebruikt een label. Het adres staat dan apart, zodat je het vaker kunt gebruiken. De tweede link springt naar een kop op dezelfde pagina. Hugo maakt dat adres van de tekst van de kop, in kleine letters en met streepjes in plaats van spaties.

Een kaal adres tussen punthaken, zoals `<https://gohugo.io/>`, wordt ook een link. Een beschrijvende linktekst is meestal beter, want die vertelt de lezer waar de link naartoe gaat.

## Afbeeldingen

Een afbeelding lijkt op een link met een uitroepteken ervoor. Tussen de vierkante haken staat de alternatieve tekst.

```markdown
![Zon en heuvels](zon.png)
```

Zet je er een titel achter, dan maakt dit theme daar een bijschrift van.

```markdown
![Zon en heuvels](zon.png "Ochtend")
```

Het resultaat:

![Een gele zon boven twee groene heuvels, onder een lichtblauwe lucht](zon.png "Een ochtend in de heuvels")

De alternatieve tekst vervangt de afbeelding voor wie haar niet ziet. Beschrijf dus wat de lezer moet weten. Is een afbeelding alleen versiering, laat de haken dan leeg: `![](lijn.png)`.

## Code

Zet code in een zin tussen backticks, zoals `hugo server`. Voor een blok gebruik je drie backticks op een eigen regel, eventueel met de naam van de taal erachter.

````markdown
```html
<p>Hallo</p>
```
````

Het resultaat:

```html
<p>Hallo</p>
```

Staan er in de code zelf backticks, gebruik er dan eromheen één meer. Houd regels in een codeblok kort, want zonder styling breekt de browser ze niet af.

## Citaten

Begin elke regel van een citaat met een punthaak. Binnen een citaat werkt de rest van Markdown ook.

```markdown
> Schrijf voor de lezer.
>
> - Kort
> - Duidelijk
```

Het resultaat:

> Schrijf voor de lezer.
>
> - Kort
> - Duidelijk

## Scheidingslijnen

Drie streepjes op een eigen regel geven een scheidingslijn. Laat er een lege regel boven, want anders wordt de tekst erboven een kop.

```markdown
Eerste onderwerp.

---

Tweede onderwerp.
```

Het resultaat:

Eerste onderwerp.

---

Tweede onderwerp.

## Leestekens letterlijk tonen

Zet een backslash voor een teken dat anders opmaak zou worden.

```markdown
\*Geen nadruk\*
\# Geen kop
```

Het resultaat:

\*Geen nadruk\*
\# Geen kop

## HTML in Markdown

Markdown laat ook HTML in de tekst toe, maar Hugo laat die standaard weg. Dit theme houdt die instelling aan. Zo blijft de structuur van elke pagina voorspelbaar.
