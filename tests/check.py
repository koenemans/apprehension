"""Checks the built HTML for theme rules that an HTML validator does not know."""
import sys
from html.parser import HTMLParser
from pathlib import Path


MAX_CODE_LINE = 38  # characters that fit on a screen 320 pixels wide
EXPECTED = {
    "site/posts/index.html": ["with a note and a comma"],
    "site/nl/categories/index.html": ["<h1>Categorieën</h1>"],
    "site/nl/categories/algemeen/index.html": ["<h1>Categorie: Algemeen</h1>"],
    "site/nl/posts/long-title/index.html": ["<p>Categorieën:</p>", ">Terug naar noot 1 in de tekst</a>"],
}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.errors, self.ids, self.refs, self.levels, self.navs = [], [], [], [], []
        self.count = {"main": 0, "h1": 0, "title": 0}
        self.first_link = None
        self.color_scheme = None
        self.in_pre = False
        self.code = ""
        self.backlink = None
        self.backlinks = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        line = self.getpos()[0]
        if tag in ("style", "script") or "style" in attrs:
            self.errors.append(f"line {line}: styling or script in <{tag}>")
        if tag in self.count:
            self.count[tag] += 1
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and self.first_link is None:
            self.first_link = attrs.get("href")
        if tag == "a" and attrs.get("href", "").startswith("#"):
            self.refs.append(attrs["href"][1:])
        self.refs += attrs.get("aria-labelledby", "").split()
        if tag == "nav":
            self.navs.append(attrs.get("aria-label") or attrs.get("aria-labelledby"))
        if tag == "meta" and attrs.get("name") == "color-scheme":
            self.color_scheme = attrs.get("content")
        if tag == "pre":
            self.in_pre, self.code = True, ""
        if tag == "a" and attrs.get("role") == "doc-backlink":
            self.backlink = ""
        if tag == "img" and "alt" not in attrs:
            self.errors.append(f"line {line}: image without alt")
        if tag == "html" and not attrs.get("lang"):
            self.errors.append("html without lang")
        if len(tag) == 2 and tag[0] == "h" and tag[1].isdigit():
            level = int(tag[1])
            if level > (self.levels[-1] if self.levels else 0) + 1:
                self.errors.append(f"line {line}: skipped heading level at {tag}")
            self.levels.append(level)

    def handle_data(self, data):
        if self.in_pre:
            self.code += data
        if self.backlink is not None:
            self.backlink += data

    def handle_endtag(self, tag):
        if tag == "pre":
            self.in_pre = False
            self.errors += [f"code line too long: {l}" for l in self.code.splitlines() if len(l) > MAX_CODE_LINE]
        if tag == "a" and self.backlink is not None:
            self.backlinks.append(self.backlink)
            self.backlink = None


failed, titles, pages, seen = False, {}, 0, set()
for root in map(Path, sys.argv[1:]):
    for path in sorted(root.rglob("*.html")):
        text = path.read_text(encoding="utf-8")
        if 'http-equiv="refresh"' in text:  # Hugo redirect
            continue
        pages += 1
        page = Page()
        page.feed(text)
        errors = page.errors
        errors += [f"<{tag}> occurs {n} times" for tag, n in page.count.items() if n != 1]
        errors += [f"duplicate id: {i}" for i in set(page.ids) if page.ids.count(i) > 1]
        errors += [f"reference to unknown id: {r}" for r in page.refs if r not in page.ids]
        if None in page.navs or len(set(page.navs)) != len(page.navs):
            errors.append(f"nav without a unique name: {page.navs}")
        if page.first_link != "#siteMain":
            errors.append("the first link is not the skip link")
        if page.color_scheme != "light dark":
            errors.append("no color-scheme")
        if len(set(page.backlinks)) != len(page.backlinks):
            errors.append(f"footnote links with the same text: {page.backlinks}")
        for end, parts in EXPECTED.items():
            if path.as_posix().endswith(end):
                seen.add(end)
                errors += [f"missing: {part}" for part in parts if part not in text]
        title = text.split("<title>")[1].split("</title>")[0]
        if (root, title) in titles:
            errors.append(f"same title as {titles[root, title]}: {title}")
        titles[root, title] = path
        for error in errors:
            failed = True
            print(f"{path}: {error}")
for end in EXPECTED.keys() - seen:
    failed = True
    print(f"{end}: page not found")
print(f"{pages} pages checked")
sys.exit(failed or not pages)
