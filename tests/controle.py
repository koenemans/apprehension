"""Controleert de gebouwde HTML op regels van het theme die een HTML-validator niet kent."""
import sys
from html.parser import HTMLParser
from pathlib import Path


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.errors, self.ids, self.refs, self.levels, self.navs = [], [], [], [], []
        self.count = {"main": 0, "h1": 0, "title": 0}
        self.first_link = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        line = self.getpos()[0]
        if tag in ("style", "script") or "style" in attrs:
            self.errors.append(f"regel {line}: styling of script in <{tag}>")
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
        if tag == "img" and "alt" not in attrs:
            self.errors.append(f"regel {line}: afbeelding zonder alt")
        if tag == "html" and not attrs.get("lang"):
            self.errors.append("html zonder lang")
        if len(tag) == 2 and tag[0] == "h" and tag[1].isdigit():
            level = int(tag[1])
            if level > (self.levels[-1] if self.levels else 0) + 1:
                self.errors.append(f"regel {line}: overgeslagen kopniveau bij {tag}")
            self.levels.append(level)


failed, titles, pages = False, {}, 0
for root in map(Path, sys.argv[1:]):
    for path in sorted(root.rglob("*.html")):
        text = path.read_text(encoding="utf-8")
        if 'http-equiv="refresh"' in text:  # doorverwijzing van Hugo
            continue
        pages += 1
        page = Page()
        page.feed(text)
        errors = page.errors
        errors += [f"{n} keer <{tag}>" for tag, n in page.count.items() if n != 1]
        errors += [f"dubbele id: {i}" for i in set(page.ids) if page.ids.count(i) > 1]
        errors += [f"verwijzing naar onbekende id: {r}" for r in page.refs if r not in page.ids]
        if None in page.navs or len(set(page.navs)) != len(page.navs):
            errors.append(f"nav zonder eigen naam: {page.navs}")
        if page.first_link != "#site-main":
            errors.append("de eerste link is niet de skiplink")
        title = text.split("<title>")[1].split("</title>")[0]
        if (root, title) in titles:
            errors.append(f"zelfde title als {titles[root, title]}: {title}")
        titles[root, title] = path
        for error in errors:
            failed = True
            print(f"{path}: {error}")
print(f"{pages} pagina's gecontroleerd")
sys.exit(failed or not pages)
