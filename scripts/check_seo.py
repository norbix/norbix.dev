"""Check a fresh, minified Hugo production build. Python 3.10+, no packages."""
import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ORIGIN = "https://norbix.dev"
HOME = ORIGIN + "/"
errors = []
external = set()


def check(ok, page, problem):
    if not ok:
        errors.append(f"{page}: {problem}")


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.fields = defaultdict(list)
        self.refs = []
        self.ids = set()
        self.blocks = []
        self.capture = None
        self.footer = False
        self.social = []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "footer":
            self.footer = True
        if tag == "a" and self.footer:
            self.social.append(a.get("href"))
        if tag == "title" and not self.fields["body"]:
            self.capture = "title"
            self.fields["title"].append("")
        if tag in ("body", "main", "h1"):
            self.fields[tag].append(tag)
        if tag == "script" and a.get("type") == "application/ld+json":
            self.capture = "json"
            self.blocks.append("")
        if tag == "meta":
            key = (a.get("property") or a.get("name") or a.get("http-equiv", "")).lower()
            self.fields[key].append(a.get("content", ""))
            if key in ("og:image", "twitter:image", "og:image:secure_url"):
                self.refs.append(a.get("content", ""))
        if tag == "link":
            for rel in a.get("rel", "").split():
                self.fields[rel.lower()].append(a.get("href", ""))
        for attr in ("href", "src", "poster", "action"):
            if attr in a:
                self.refs.append(a[attr])
        if "srcset" in a and "data:" not in a["srcset"]:
            self.refs.extend(x.strip().split()[0] for x in a["srcset"].split(",") if x.strip())
        if tag == "img" and "alt" not in a:
            self.fields["missing-alt"].append(a.get("src"))

    def handle_data(self, data):
        if self.capture == "title":
            self.fields["title"][-1] += data
        elif self.capture == "json":
            self.blocks[-1] += data

    def handle_endtag(self, tag):
        if tag in ("script", "title"):
            self.capture = None
        if tag == "footer":
            self.footer = False


def schema(url, page):
    entities = {}
    for raw in page.blocks:
        try:
            obj = json.loads(raw)
        except ValueError as exc:
            errors.append(f"{url}: invalid JSON-LD: {exc}")
            continue
        check(isinstance(obj, dict) and obj.get("@type"), url, "missing schema type")
        if isinstance(obj, dict):
            entities[obj.get("@type")] = obj
            for key in ("logo", "image", "thumbnailUrl"):
                if isinstance(obj.get(key), str):
                    page.refs.append(obj[key])
    validate_identity(url, page, entities)


def validate_identity(url, page, entities):
    person = HOME + "#person"
    if url == HOME:
        owner = entities.get("Person", {})
        check(owner.get("@id") == person and owner.get("name") == "Norbert Jakubczak"
              and owner.get("worksFor", {}).get("@id") == "https://shn.norbix.dev/#organization",
              url, "Person identity")
        for kind in ("WebSite", "Blog"):
            obj = entities.get(kind, {})
            check(obj.get("@id") == HOME + "#" + kind.lower()
                  and obj.get("publisher", {}).get("@id") == person, url, kind + " identity")
    if page.fields["og:type"] == ["article"] or re.fullmatch(r"/posts/[^/]+/", urlsplit(url).path):
        post = entities.get("BlogPosting", {})
        check(post.get("author", {}).get("@id") == person and
              post.get("isPartOf", {}).get("@id") == HOME + "#blog", url, "BlogPosting identity")
        check("BreadcrumbList" in entities, url, "missing breadcrumbs")


def validate_page(url, page):
    fields = page.fields
    for key in ("title", "description", "canonical", "og:title", "og:description",
                "og:type", "og:url", "twitter:card", "twitter:title", "twitter:description",
                "viewport", "main", "h1"):
        values = fields[key]
        check(len(values) == 1 and values[0].strip(), url, f"missing/empty/duplicate {key}")
    for key in ("icon", "og:image", "twitter:image"):
        check(fields[key] and all(fields[key]), url, f"missing {key}")
    for key in ("canonical", "og:url"):
        check(fields[key] == [url], url, f"{key} must point to self: {fields[key]}")
    for key in ("og:description", "twitter:description"):
        check(fields[key] == fields["description"], url, f"inconsistent {key}")
    check(fields["og:title"] == fields["twitter:title"], url, "social titles differ")
    check(not fields["missing-alt"], url, "image lacks alt attribute")
    schema(url, page)


def reference(url, ref, files, pages, redirects):
    if ref.startswith(("data:", "mailto:", "tel:", "javascript:")):
        return
    target = urlsplit(urljoin(url, ref))
    check(target.hostname not in ("localhost", "127.0.0.1", "::1"), url, f"local example linked: {ref}")
    if target.hostname != urlsplit(HOME).hostname:
        if target.scheme in ("http", "https"):
            external.add(target._replace(fragment="").geturl())
        return
    route = ORIGIN + unquote(target.path or "/")
    check(bool(ref) and target.scheme == "https" and target.netloc == urlsplit(HOME).netloc,
          url, f"invalid local URL {ref}")
    check(route in files and route not in redirects and (route != HOME + "404.html" or ref.startswith("#")),
          url, f"missing or redirected target {ref}")
    if target.fragment and route in pages:
        check(unquote(target.fragment) in pages[route].ids, url, f"missing fragment {ref}")


def audit(root):
    files = {}
    for path in root.rglob("*"):
        if path.is_file():
            name = path.relative_to(root).as_posix()
            if path.name == "index.html":
                name = name.removesuffix("index.html")
            files[HOME + name] = path
    pages = {url: Page(path.read_text("utf8")) for url, path in files.items()
             if path.suffix == ".html"}
    redirects = {url for url, p in pages.items() if p.fields["refresh"]}
    public = set(pages) - redirects - {HOME + "404.html"}
    check(HOME in public, HOME, "missing homepage")
    for url, page in pages.items():
        fields = page.fields
        blocked = re.search(r"\b(noindex|none)\b", " ".join(
            fields["robots"] + fields["googlebot"]), re.I)
        check(bool(blocked) == (url not in public), url, "unexpected robots policy")
        if url in redirects:
            dest = fields["refresh"][0].partition("=")[2].strip()
            check(dest in public and fields["canonical"] == [dest], url,
                  f"invalid redirect, chain or loop to {dest}")
        elif url in public:
            validate_page(url, page)
        for ref in page.refs:
            reference(url, ref, files, pages, redirects)
    for key in ("canonical", "title", "description"):
        counts = Counter(v for u in public for v in pages[u].fields[key])
        for value, n in counts.items():
            check(n == 1, key, f"duplicate across {n} pages: {value[:100]}")
    for url, path in files.items():
        if path.suffix == ".css":
            css = path.read_text("utf8")
            for ref in re.findall(r"""url\(\s*['"]?([^'")\s]+)""", css):
                if not ref.startswith("#"):
                    reference(url, ref, files, pages, redirects)

    tree = ET.parse(root / "sitemap.xml")
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    check(tree.getroot().tag == ns + "urlset", HOME, "invalid sitemap root")
    locations = []
    for entry in tree.findall(ns + "url"):
        locs = entry.findall(ns + "loc")
        check(len(locs) == 1, HOME, "expected one sitemap loc")
        locations.extend(loc.text for loc in locs)
    check(len(set(locations)) == len(locations), HOME, "duplicate sitemap entry")
    for loc in set(locations) - public:
        errors.append(f"non-public sitemap URL: {loc}")
    for url in public - set(locations):
        if not re.search(r"/page/(?:[2-9]|[1-9]\d+)/$", url):
            errors.append(f"missing sitemap URL: {url}")

    rules = [line.split("#")[0].strip() for line in (root / "robots.txt").read_text("utf8").splitlines()]
    check("User-agent: *" in rules and "Allow: /" in rules
          and [r for r in rules if r.lower().startswith("sitemap:")] == ["Sitemap: " + HOME + "sitemap.xml"]
          and not any(re.match(r"disallow:\s*\S", r, re.I) for r in rules), HOME, "robots.txt")
    print(f"{len(public)} public pages, {len(redirects)} aliases, {len(locations)} sitemap URLs, "
          f"{sum(len(p.blocks) for p in pages.values())} JSON-LD blocks")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path("public"))
    parser.add_argument("--external", type=Path, help="write external URLs for separate review")
    args = parser.parse_args()
    audit(args.root)
    if args.external:
        args.external.write_text("\n".join(sorted(external)) + "\n", encoding="utf8")
    for error in errors[:40]:
        print(error, file=sys.stderr)
    sys.exit(bool(errors))
