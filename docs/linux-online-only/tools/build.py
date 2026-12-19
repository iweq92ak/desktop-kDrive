"""Build the proposal as one offline HTML file from trusted Markdown and SVG."""
from base64 import b64encode
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree
import argparse
import re
import sys

try:
    import markdown
except ImportError:
    raise SystemExit("Python-Markdown is required. See README.md for supported versions.")

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
# The manifest is also the navigation order. Keep explicit entries for review.
PAGES = [
    ("Overview", "README", "Proposal"),
    ("Overview", "REQUIREMENTS", "Requirements"),
    ("Overview", "DESKTOP", "Nemo and desktop"),
    ("Design", "ARCHITECTURE", "Architecture"),
    ("Design", "DATA_MODEL", "Data and recovery"),
    ("Design", "INTERFACES", "Interfaces"),
    ("Design", "SECURITY", "Safety and privacy"),
    ("Design", "COMPATIBILITY", "Compatibility"),
    ("Evidence", "PERFORMANCE", "Measurement plan"),
    ("Evidence", "TESTING", "Acceptance tests"),
    ("Evidence", "RESULTS", "Evidence template"),
    ("Decisions", "decisions/ADR-001", "01  Client integration"),
    ("Decisions", "decisions/ADR-002", "02  Filesystem"),
    ("Decisions", "decisions/ADR-003", "03  Nemo adapter"),
    ("Decisions", "decisions/ADR-004", "04  Metadata"),
    ("Decisions", "decisions/ADR-005", "05  Safe release"),
    ("Delivery", "ROADMAP", "Roadmap"),
    ("Delivery", "STATUS", "Status"),
    ("Delivery", "CONTRIBUTING", "Git and review"),
    ("Delivery", "UPSTREAM", "Issue draft"),
    ("Delivery", "CHANGELOG", "Change history"),
    ("Delivery", "REFERENCES", "References"),
]
ID_PATTERN = re.compile(r"\b(?:[FQT]\d{2}|E\d|ADR-\d{3})\b")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    require(path.is_file() and not path.is_symlink(), f"Missing or linked source: {path.name}")
    return path.read_text(encoding="utf-8")


def rows(path, pattern):
    table = {}
    for line in read(path).splitlines():
        if line.startswith("|"):
            cells = [s.strip() for s in line.strip("|").split("|")]
            if re.fullmatch(pattern, cells[0]):
                key = cells[0]
                require(key not in table, f"Duplicate {key} in {path.name}")
                table[key] = cells
    return table


def coverage():
    req = rows(ROOT / "REQUIREMENTS.md", r"[FQ]\d\d")
    tests = rows(ROOT / "TESTING.md", r"T\d\d")
    stages = rows(ROOT / "ROADMAP.md", r"E\d")
    for prefix, start, end, table in [("F", 1, 11, req), ("Q", 1, 8, req),
                                       ("T", 1, 24, tests), ("E", 0, 8, stages)]:
        for i in range(start, end + 1):
            code = f"E{i}" if prefix == "E" else f"{prefix}{i:02}"
            require(code in table, f"Missing {code}")
    require(set(stages) == set(rows(ROOT / "STATUS.md", r"E\d")), "Stage lists disagree")
    forward, reverse = set(), set()
    for key, row in req.items():
        require(len(row) == (5 if key.startswith("Q") else 4), f"Invalid row {key}")
        refs = set(re.findall(r"\bT\d\d\b", row[-1]))
        require(refs or (row[1] == "Deferred" and row[-1] == "E8"), f"Missing check for {key}")
        forward.update((key, t) for t in refs)
    for key, row in tests.items():
        require(len(row) == 4 and row[1] in stages, f"Invalid stage or cells for {key}")
        refs = set(re.findall(r"\b[FQ]\d\d\b", row[2]))
        require(refs, f"Missing requirement for {key}")
        reverse.update((r, key) for r in refs)
    require(forward == reverse, f"Inconsistent requirement links: {sorted(forward ^ reverse)}")
    return req, tests, stages


class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links = set(), set()

    def handle_starttag(self, tag, attrs):
        at = dict(attrs)
        if "id" in at:
            require(at["id"] not in self.ids, f"Duplicate HTML id: {at['id']}")
            self.ids.add(at["id"])
        if tag == "a":
            href = at.get("href", "")
            require(href.startswith(("#", "https://")), f"Invalid link: {href}")
            if href.startswith("#"):
                self.links.add(href[1:])
        if tag == "img" and at.get("id") != "zoom-preview":
            require(at.get("src", "").startswith("data:image/svg+xml;base64,"), "Non-embedded image")
            require(at.get("alt", "").strip(), "Image without description")


def embed(match, source, svgs):
    img = match[0]
    resource = unquote(unescape(re.search(r'src="([^"]+)"', img)[1]))
    path = (source.parent / resource).resolve()
    require(path in svgs and path.is_relative_to(ROOT), f"Unlisted image: {resource}")
    data = read(path).encode("utf-8")
    svg = ElementTree.fromstring(data)
    for node in svg.iter():
        require(node.tag.rsplit("}", 1)[-1] in {
            "svg", "defs", "marker", "path", "text", "title", "desc", "rect", "g",
            "circle", "line", "polygon", "polyline", "ellipse", "tspan"
        }, f"Unexpected SVG content: {resource}")
        require(not any(a.lower().startswith("on") or a.endswith("href") for a in node.attrib),
                f"Unexpected SVG attribute: {resource}")
    encoded = b64encode(data).decode("ascii")
    return re.sub(r'src="[^"]+"', f'src="data:image/svg+xml;base64,{encoded}"', img)


def annotate(body, targets):
    # Insert cross-references in prose and tables only. Preserve literal code and links.
    parts = re.split(r"(<(?:pre|a|code|h1|h2|h3)\b[^>]*>.*?</(?:pre|a|code|h1|h2|h3)>|<[^>]*>)", body, flags=re.S)
    def link(m):
        key = m[0]
        require(key in targets, f"Unknown reference {key}")
        return f'<a class="ref" href="#{key}">{key}</a>'
    for i in range(0, len(parts), 2):
        parts[i] = ID_PATTERN.sub(link, parts[i])
    return "".join(parts)


def render(extra=(), labels=None):
    req, tests, stages = coverage()
    pages = [(group, ROOT / (filename + ".md"), label, "en") for group, filename, label in PAGES]
    public = {path for _, path, _, _ in pages}
    found = {f for f in ROOT.rglob("*.md") if "build" not in f.relative_to(ROOT).parts}
    require(public == found, f"Review Markdown manifest: {public ^ found}")
    pages = list(extra) + pages
    lookup = {p.resolve(): p.stem for _, p, _, _ in pages}
    require(len(set(lookup.values())) == len(pages), "Duplicate page name")
    targets = set(req) | set(tests) | set(stages) | {k for k in lookup.values() if k.startswith("ADR-")}
    svgs = {p for p in (ROOT / "figures").glob("*.svg") if not p.is_symlink()}
    labels = labels or {}

    def lang(en):
        return escape(labels.get(en, en))

    body, menu = [], []
    previous = None
    homes = {"REQUIREMENTS": set(req), "TESTING": set(tests), "ROADMAP": set(stages)}
    for number, (group, path, label, language) in enumerate(pages, 1):
        key = path.stem
        require(not path.is_symlink(), "Refusing a linked document")
        if language == "en":
            require(path.resolve().is_relative_to(ROOT), "Source outside the public directory")
        md = read(path)
        require(md.startswith("# ") and md.count("\n# ") == 0, f"Expected one title in {key}")
        title, _, rest = md.partition("\n")
        page = markdown.markdown(rest, extensions=["tables", "sane_lists", "fenced_code"])

        def href(m):
            name = unescape(m[1])
            if name.startswith("https://"):
                return m[0]
            target = (path.parent / unquote(name)).resolve()
            require(target in lookup, f"Broken local link in {key}: {name}")
            return f'href="#{lookup[target]}"'

        page = re.sub(r'href="([^"]+)"', href, page)
        page = re.sub(r"<img\b[^>]+>", lambda m: embed(m, path, svgs), page)
        page = re.sub(r"<p>(<img [^>]+>)</p>", r'<figure>\1</figure>', page)
        page = page.replace("<table>", '<div class="table" tabindex="0"><table>').replace("</table>", "</table></div>")
        for code in sorted(homes.get(key, set())):
            pattern = f"<tr>\n<td>{code}</td>"
            require(pattern in page, f"Missing anchor {code}")
            page = page.replace(pattern, f'<tr id="{code}">\n<td><code>{code}</code></td>', 1)
        page = re.sub(r'<!-- steps -->\s*<div class="table"', '<div data-steps="true" class="table"', page)
        page = annotate(page, targets)
        if group != previous:
            menu.append(f'<div class="group">{escape(group)}</div>')
            previous = group
        menu.append(f'<a href="#{key}" data-page="{key}" lang="{language}"><i>{number:02}</i>{escape(label)}</a>')
        heading = "h1" if number == 1 else "h2"
        if number > 1:
            page = page.replace("<h3>", "<h4>").replace("</h3>", "</h4>")
            page = page.replace("<h2>", "<h3>").replace("</h2>", "</h3>")
        kicker = f'{number:02} &nbsp; / &nbsp; {escape(group)}'
        if number == 1:
            kicker = lang("Design proposal · before E0")
        title_tag = f'<{heading}>{escape(title[2:].strip())}</{heading}>'
        if number == 1:
            cards = []
            for code, en in [("Q01", "525 items · p95"),
                                 ("Q02", "Extra idle memory"),
                                 ("Q03", "CPU · one core")]:
                target = req[code][2].replace(" of one core", "").replace("1%", "1 %")
                cards.append(f'<a href="#{code}"><span>{lang(en)}</span><b>{escape(target)}</b><small>{code} ↗</small></a>')
            page = page.replace("</p>", '</p><div class="budget-title">' +
                lang("Proposed targets · no measurements yet") +
                '</div><div class="metrics">' + "".join(cards) + "</div>", 1)
        body.append(f'<article id="{key}" lang="{language}"><div class="kicker">{kicker}</div>{title_tag}\n{page}</article>')

    values = {
        "LANG": lang("en"), "TITLE": lang("kDrive · Linux design proposal"),
        "SEARCH": lang("Search chapters"), "PRINT": lang("Print"),
        "EDITION": lang("Engineering · EN"), "INDEX": lang("Chapters"),
        "NOTFOUND": lang("No matches"), "CLOSE": lang("Close"),
        "TOP": lang("Back to top"), "STYLE": read(HERE / "style.css"),
        "SCRIPT": read(HERE / "navigation.js"), "MENU": "\n".join(menu), "CONTENT": "\n".join(body)
    }
    template = read(HERE / "layout.html")
    document = re.sub(r"@@([A-Z]+)@@", lambda m: values[m[1]], template)
    audit = Audit()
    audit.feed(document)
    audit.close()
    missing = (audit.links | targets | set(lookup.values())) - audit.ids
    require(not missing, f"Unresolved anchors: {missing}")
    return document.encode("utf-8")


def output(path, data, check):
    require(not path.is_symlink(), f"Linked output refused: {path.name}")
    if check:
        require(path.is_file() and path.read_bytes() == data, f"Missing or stale output: {path.name}")
        print(f"OK: {path.name} ({len(data)} bytes)")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    from tempfile import NamedTemporaryFile
    with NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(data)
    Path(tmp.name).replace(path)
    print(f"Built: {path.name} ({len(data)} bytes)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify without changing generated files")
    args = parser.parse_args()
    require(not (ROOT / "build").is_symlink(), "Linked build directory refused")
    output(ROOT / "build" / "kDrive-Linux.html", render(), args.check)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, ElementTree.ParseError) as err:
        sys.exit(f"Documentation error: {err}")
