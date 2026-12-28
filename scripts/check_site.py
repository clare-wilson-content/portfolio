"""Check the static portfolio without installing dependencies."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys

ROOT = Path(__file__).resolve().parents[1]
PAGES = sorted(path.name for path in ROOT.glob("*.html"))

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.refs = []
        self.images = []
        self.h1s = 0
        self.has_main = False
        self.lang = None
        self.viewport = False
        self.description = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                raise ValueError("Duplicate id: " + a["id"])
            self.ids.add(a["id"])
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "main":
            self.has_main = True
        if tag == "h1":
            self.h1s += 1
        if tag in ("a", "link") and a.get("href"):
            self.refs.append(a["href"])
        if tag in ("script", "img") and a.get("src"):
            self.refs.append(a["src"])
        if tag == "img":
            self.images.append(a)
        if tag == "meta":
            self.viewport |= a.get("name") == "viewport"
            self.description |= a.get("name") == "description" and bool(a.get("content"))

def check():
    parsed = {}
    for name in PAGES:
        page = Page()
        page.feed((ROOT / name).read_text(encoding="utf-8"))
        parsed[name] = page
    errors = []
    for name, page in parsed.items():
        for condition, message in [
            (page.h1s == 1, "expected one main heading"),
            (page.has_main, "main landmark missing"),
            (page.lang == "en-GB", "British English language declaration missing"),
            (page.viewport, "viewport metadata missing"),
            (page.description, "description metadata missing"),
            ("main" in page.ids, "skip-link destination missing"),
        ]:
            if not condition:
                errors.append(name + ": " + message)
        for image in page.images:
            if not image.get("alt", "").strip():
                errors.append(name + ": descriptive image alt text missing")
            if not image.get("width") or not image.get("height"):
                errors.append(name + ": image dimensions missing")
        for ref in page.refs:
            url = urlsplit(ref)
            if url.scheme or url.netloc:
                continue
            target_name = unquote(url.path) or name
            target = ROOT / target_name
            if not target.is_file():
                errors.append(name + ": missing local target " + ref)
            elif url.fragment and target_name in parsed and url.fragment not in parsed[target_name].ids:
                errors.append(name + ": missing section " + ref)
    if errors:
        print("\n".join(errors))
        return 1
    print(f"PASS: {len(PAGES)} pages, local links, section targets, images and core page structure.")
    return 0

if __name__ == "__main__":
    sys.exit(check())

