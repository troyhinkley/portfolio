"""Validate the public export under its real URL prefix, without network access."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
from xml.etree import ElementTree

root = Path("site").resolve()
base = "https://troyhinkley.com/"
pages = {}
errors = []

class Page(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.ids, self.links, self.canonical = set(), [], None
        self.feed(file.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "img" and "alt" not in a:
            errors.append(f"Missing alt text on {a.get('src')}")
        if a.get("rel") == "canonical":
            self.canonical = a.get("href")
        for key in ("href", "src", "data"):
            if a.get(key):
                self.links.append(a[key])

for file in root.rglob("*.html"):
    url = base + file.relative_to(root).as_posix().removesuffix("index.html")
    pages[url] = Page(file)
    if file.name == "index.html" and pages[url].canonical != url:
        errors.append(f"Wrong canonical URL on {url}: got {pages[url].canonical}")

for url, page in pages.items():
    for link in page.links:
        if link.startswith(("mailto:", "tel:", "javascript:", "data:")):
            continue
        target = urlsplit(urljoin(url, link))
        if target.netloc != "troyhinkley.com":
            continue
        path = unquote(target.path)
        if path == "/publications" or path.startswith("/publications/"):
            pub_file = root.parent.parent / path.lstrip("/")
            if pub_file.is_dir():
                pub_file /= "index.html"
            if not pub_file.is_file():
                errors.append(f"Missing publications target on {url}: {link}")
            continue
        file = root / path.lstrip("/")
        if file.is_dir():
            file /= "index.html"
        if not file.is_file():
            errors.append(f"Missing on {url}: {link}")
        dest = base + path.lstrip("/").removesuffix("index.html")
        if target.fragment and dest in pages and unquote(target.fragment) not in pages[dest].ids:
            errors.append(f"Missing fragment on {url}: {link}")

locations = {e.text for e in ElementTree.parse(root/"sitemap.xml").findall(".//{*}loc")}
expected_locs = (set(pages) - {base+"404.html"}) | {base+"publications/"}
if locations != expected_locs:
    errors.append(f"Sitemap mismatch: {locations ^ expected_locs}")
expected_pdfs = {"CDC-Flu-SC2-QRG-v5.pdf", "editorial-brief.pdf", "troy-hinkley-resume.pdf"}
actual_pdfs = {p.name for p in root.rglob("*.pdf")}
if actual_pdfs != expected_pdfs:
    errors.append(f"Unexpected public PDF inventory: {actual_pdfs} (expected {expected_pdfs})")
if errors:
    raise SystemExit("\n".join(errors))
print(f"Checked {len(pages)} HTML files, internal links, PDF inventory ({len(actual_pdfs)} PDFs) and sitemap.")
