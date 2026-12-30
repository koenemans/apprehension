---
title: Het theme installeren
description: In zes stappen van een lege map naar een werkende blog met dit theme.
date: 2026-12-30T11:00:00+01:00
tags:
  - hugo
  - installatie
---

Dit bericht helpt je van een lege map naar een werkende blog. Je hebt alleen een terminal en een teksteditor nodig.

<!--more-->

## Wat je nodig hebt

- [Hugo](https://gohugo.io/installation/) versie 0.160 of nieuwer
- [Git](https://git-scm.com/)

Controleer welke versie van Hugo je hebt:

```sh
hugo version
```

Werk je op Windows, gebruik dan PowerShell of Git Bash en niet de opdrachtprompt.

## Stap 1: maak een site

```sh
hugo new project mijn-blog
cd mijn-blog
git init
```

Heb je al een site, ga dan naar de map van die site en begin bij stap 2.

## Stap 2: haal het theme op

Voeg het theme toe als submodule van Git. Zo houd je het los van je eigen bestanden en kun je het later bijwerken.

```sh
git submodule add \
  https://github.com/koenemans/apprehension.git \
  themes/apprehension
```

## Stap 3: stel de site in

Vervang de inhoud van `hugo.toml` door deze instellingen. Pas `baseURL` en `title` aan. Heb je al een site, voeg dan alleen de regels toe die ontbreken.

```toml
baseURL = 'https://example.org/'
title = 'Mijn blog'
locale = 'nl-NL'
defaultContentLanguage = 'nl'
theme = 'apprehension'
```

De waarde van `theme` is de naam van de map in `themes`. Met `locale` weet een schermlezer in welke taal de pagina is geschreven.

## Stap 4: neem de Markdown-instellingen over

Hugo neemt de instellingen onder `markup` niet vanzelf over uit een theme. Zet ze daarom onderaan je eigen `hugo.toml`.

```toml
[markup.goldmark.parser]
wrapStandAloneImageWithinParagraph = false

[markup.goldmark.extensions]
taskList = false

[markup.goldmark.extensions.footnote]
backlinkHTML = 'Terug naar de tekst'
```

Deze instellingen doen drie dingen:

- Een losse afbeelding met een titel krijgt een geldig bijschrift.
- Takenlijsten staan uit, omdat hun selectievakjes geen naam hebben voor een schermlezer.
- De teruglink bij een voetnoot krijgt een leesbare tekst in plaats van een pijltje.

## Stap 5: voeg een menu toe

```toml
[[menus.main]]
name = 'Berichten'
pageRef = '/posts'
weight = 10

[[menus.main]]
name = 'Tags'
pageRef = '/tags'
weight = 20
```

Het laagste getal bij `weight` komt eerst.

## Stap 6: schrijf en bekijk een bericht

```sh
hugo new content posts/eerste.md
hugo server -D
```

Open het adres dat in de terminal verschijnt. Met `-D` zie je ook concepten. Haal `draft = true` weg uit het bericht als het online mag. In [Zo werkt Markdown](/posts/zo-werkt-markdown/) lees je hoe je de tekst opmaakt.

Is het bericht klaar, bouw dan de site:

```sh
hugo
```

De bestanden voor je webserver staan daarna in de map `public`.

## Het theme bijwerken

```sh
git submodule update --remote \
  themes/apprehension
```

Bekijk je site daarna met `hugo server` voordat je hem online zet.
