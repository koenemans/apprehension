# Apprehension

Een Hugo-theme voor een persoonlijke blog dat alleen semantische HTML levert. Er is geen CSS en geen JavaScript: de browser en de lezer bepalen hoe de pagina eruitziet. Het theme is gebouwd met WCAG 2.2 niveau AA als doel.

Bekijk de [voorbeeldsite](https://koenemans.github.io/apprehension/).

Nodig: [Hugo](https://gohugo.io/installation/) 0.160 of nieuwer.

## Installeren

```sh
git submodule add https://github.com/koenemans/apprehension.git themes/apprehension
```

Zet dit in je `hugo.toml`:

```toml
locale = 'nl-NL'
defaultContentLanguage = 'nl'
theme = 'apprehension'

[markup.goldmark.parser]
wrapStandAloneImageWithinParagraph = false

[markup.goldmark.extensions]
taskList = false

[markup.goldmark.extensions.footnote]
backlinkHTML = 'Terug naar de tekst'
```

Hugo neemt instellingen onder `markup` niet over uit een theme. Zonder dit blok krijgen losse afbeeldingen geen bijschrift, hebben selectievakjes in takenlijsten geen naam en is de teruglink bij een voetnoot alleen een pijltje.

De voorbeeldsite bekijk je vanuit de map van het theme, die `apprehension` moet heten:

```sh
hugo server --source exampleSite --themesDir ../..
```

## Instellingen

| Instelling | Standaard | Betekenis |
| --- | --- | --- |
| `params.recentPosts` | `5` | Aantal berichten op de homepage |
| `params.toc` | `false` | Inhoudsopgave, ook per bericht in te stellen met `toc` |
| `params.description` | geen | Beschrijving van de homepage |
| `menus.main` | geen | Menu boven aan de pagina |
| `menus.footer` | geen | Menu onder aan de pagina |

De teksten van het theme zijn er in het Nederlands en Engels. Een andere taal voeg je toe met een bestand in `i18n/`.

Een leesbaar overzicht van alle pagina's maak je met een pagina met `layout: sitemap-page`. Zet die in een menu, zodat elke pagina op meer dan één manier te vinden is.

## Toegankelijk schrijven

Het theme regelt de structuur, maar de inhoud bepaalt mede of een pagina aan WCAG voldoet.

- Begin koppen in de tekst op niveau 2 en sla geen niveau over. Hugo geeft anders een waarschuwing.
- Geef elke afbeelding een alternatieve tekst. Laat die leeg als de afbeelding alleen versiering is.
- Gebruik linktekst die zegt waar de link naartoe gaat, geen kaal adres.
- Markeer tekst in een andere taal: `{{< lang en >}}progressive enhancement{{< /lang >}}`.
- Laat de cel linksboven in een tabel leeg als de eerste kolom rijkoppen bevat.
- Geef elk bericht een `description`. Die staat ook in de berichtenlijst.

## Beperkingen

Zonder CSS breekt de browser lange regels code en lange webadressen niet af. Op een smal scherm moet de lezer dan opzij schuiven, wat kan botsen met WCAG 1.4.10 (Reflow). Houd zulke regels daarom kort.

JPEG-, PNG- en WebP-afbeeldingen naast het bericht of in `assets/` passen zich aan het scherm aan. Dat geldt niet voor SVG, GIF, bestanden in `static/` en afbeeldingen van een andere site. Houd die zelf smal.

## Testen

```sh
VNU_JAR=/pad/naar/vnu.jar tests/test.sh
```

Het script bouwt de voorbeeldsite en een testsite, stopt bij elke waarschuwing van Hugo en controleert de HTML. Voor de validatie gebruikt het de [Nu HTML Checker](https://validator.github.io/validator/). Een geslaagde test bewijst geen WCAG-conformiteit. Loop de pagina's ook na met alleen het toetsenbord en met een schermlezer.

GitHub Actions draait deze tests bij elke pull request en elke push naar `main`. Slagen ze op `main`, dan komt de voorbeeldsite op GitHub Pages. Zet daarvoor in de repository onder Settings > Pages de bron op "GitHub Actions".

## Licentie

[MIT](LICENSE)
