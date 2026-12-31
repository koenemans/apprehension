# Apprehension

Apprehension is meant to be a base: a stable and correct starting point for making your own Hugo theme, with your own styling.

It produces nothing but semantic HTML for a personal blog. There is no CSS and no JavaScript, so until you add your own, the browser and the reader decide what the page looks like. The theme is built with WCAG 2.2 level AA as its goal.

See the [example site](https://koenemans.github.io/apprehension/).

Requires [Hugo](https://gohugo.io/installation/) 0.160 or later.

## Installation

```sh
git submodule add https://github.com/koenemans/apprehension.git themes/apprehension
```

Add this to your `hugo.toml`:

```toml
locale = 'en-US'
defaultContentLanguage = 'en'
theme = 'apprehension'

[markup.goldmark.parser]
wrapStandAloneImageWithinParagraph = false

[markup.goldmark.extensions]
taskList = false
```

Hugo does not take settings under `markup` from a theme. Without this block, images on their own get no caption and checkboxes in task lists have no name.

To view the example site, run this from the theme folder, which must be named `apprehension`:

```sh
hugo server --source exampleSite --themesDir ../..
```

## Your own styling

To add CSS, create `layouts/_partials/head-extra.html` in your site or in your own theme. The theme includes this empty file at the end of `<head>`, so you do not have to copy any of its templates. For example, with a stylesheet in `assets/css/main.css`:

```go-html-template
{{ with resources.Get "css/main.css" }}
  <link rel="stylesheet" href="{{ .RelPermalink }}">
{{ end }}
```

To make a theme of your own on top of Apprehension, put these files in `themes/mytheme` and list your theme first:

```toml
theme = ['mytheme', 'apprehension']
```

Check the result against WCAG again, because styling can affect contrast, visible focus and reflow.

## Settings

| Setting | Default | Meaning |
| --- | --- | --- |
| `params.recentPosts` | `5` | Number of posts on the home page |
| `params.toc` | `false` | Table of contents, which you can also set per post with `toc` |
| `params.description` | none | Description of the home page |
| `menus.main` | none | Menu at the top of the page |
| `menus.footer` | none | Menu at the bottom of the page |

The theme's own text is available in English and Dutch. Add a file to `i18n/` for another language. The names of the taxonomies `tags` and `categories` are translated too. For any other taxonomy, or for a name of your own, set the `title` in its `_index.md`.

To list every page of the site, create a page with `layout: sitemap-page`. Put it in a menu, so that there is more than one way to find each page.

## Accessible writing

The theme takes care of the structure, but your content also determines whether a page meets WCAG.

- Start headings in the text at level 2 and do not skip a level. Hugo warns you if you do.
- Give every image alternative text. Leave it empty if the image is only decoration.
- Use link text that says where the link goes, not a bare address.
- Mark text in another language: `{{< lang nl >}}gezelligheid{{< /lang >}}`.
- Leave the top left cell of a table empty if the first column holds row headers.
- Give every post a `description`. The list of posts shows it too.

## Limitations

Without CSS, the browser does not wrap long lines of code or long web addresses. On a narrow screen the reader has to scroll sideways, which can conflict with WCAG 1.4.10 (Reflow). So keep such lines short.

JPEG, PNG and WebP images next to the post or in `assets/` adapt to the screen. SVG and GIF images, files in `static/` and images from another site do not. Keep those narrow yourself.

## Testing

```sh
VNU_JAR=/path/to/vnu.jar tests/test.sh
```

The script builds the example site and a test site, stops at any Hugo warning and checks the HTML. It validates with the [Nu HTML Checker](https://validator.github.io/validator/). A passing test does not prove WCAG conformance. Also go through the pages with only the keyboard and with a screen reader.

GitHub Actions runs these tests on every pull request and every push to `main`. If they pass on `main`, the example site is published to GitHub Pages. For this, set the source to "GitHub Actions" under Settings > Pages in the repository.

## License

[MIT](LICENSE)
