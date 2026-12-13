"""Validate internal links and asset URLs in generated HTML and RSS."""

from html.parser import HTMLParser
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree


class PageLinks(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.urls = []
        self.anchors = set()
        self.feed(html)

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        for key in ("href", "src", "poster"):
            if attrs.get(key):
                self.urls.append(attrs[key])
        srcset = attrs.get("srcset", "")
        if srcset and not srcset.lstrip().startswith("data:"):
            self.urls.extend(candidate.split()[0] for candidate in srcset.split(",") if candidate.strip())
        if attrs.get("id"):
            self.anchors.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.anchors.add(attrs["name"])


def validate_links(roots, *, clean_urls=False, retired_hosts=()):
    """Map site hostnames to build directories and report unresolved references."""
    pages = {}
    checks = []
    errors = set()
    for host, root in roots.items():
        for path in root.rglob("*.html"):
            if not path.is_file():
                continue
            page = PageLinks(path.read_text())
            pages[path] = page
            address = f"https://{host}/{path.relative_to(root).as_posix()}"
            checks.append((address, page.urls))
        for path in root.rglob("rss.xml"):
            address = f"https://{host}/{path.relative_to(root).as_posix()}"
            checks.append((address, [link.text for link in ElementTree.parse(path).iter("link") if link.text]))

    for address, urls in checks:
        for url in urls:
            target = urlsplit(urljoin(address, url))
            if target.scheme not in {"http", "https"}:
                continue
            host = target.hostname
            if any(host and (host == retired or host.endswith("." + retired)) for retired in retired_hosts):
                errors.add(f"{address}: retired domain in {url}")
                continue
            if host not in roots:
                continue
            root = roots[host]
            path = (root / unquote(target.path).lstrip("/")).resolve()
            if not path.is_relative_to(root):
                errors.add(f"{address}: URL escapes site root: {url}")
                continue
            if path.is_dir():
                path /= "index.html"
            elif clean_urls and not path.suffix and not path.is_file():
                path = path.with_suffix(".html")
            if not path.is_file():
                errors.add(f"{address}: missing {url}")
            elif target.fragment and path in pages and unquote(target.fragment) not in pages[path].anchors:
                errors.add(f"{address}: missing anchor in {url}")

    if errors:
        raise SystemExit("Broken links:\n" + "\n".join(sorted(errors)))
