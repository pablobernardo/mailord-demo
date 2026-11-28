"""Comprueba una vista previa pública, sin abrir un navegador."""
import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

BASE = "/mailord-demo/"
DOCS = f"{BASE}docs/"
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
DOC_ATTRIBUTES = {"alt", "aria-label", "class", "href", "id", "open", "rel", "role", "src", "tabindex", "target"}
DIAGRAM_ROUTES = {"arquitectura.html", "modelo-de-dominio.html"}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.stack = []
        self.doc_depth = None
        self.nav_depth = None
        self.navigations = []
        self.doc = []
        self.ids = set()
        self.resources = []
        self.search = []
        self.lang = None
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        classes = (attributes.get("class") or "").split()
        if tag == "html":
            self.lang = attributes.get("lang")
        if identifier := attributes.get("id"):
            self.ids.add(identifier)
        if tag == "button" and "VPNavBarSearchButton" in classes:
            self.search.append(attributes.get("aria-label"))
        if tag == "script" and (source := attributes.get("src")):
            self.resources.append(source)
        if tag == "link" and (href := attributes.get("href")) and (
            {"preload", "modulepreload", "stylesheet"} & set((attributes.get("rel") or "").split())
        ):
            self.resources.append(href)
        if tag not in VOID:
            self.stack.append(tag)
        if tag == "nav" and any(c in classes for c in ("doc-showcase-nav", "doc-showcase-mobile")):
            self.nav_depth = len(self.stack)
            self.navigations.append([])
        if tag == "a" and self.nav_depth is not None:
            self.navigations[-1].append(tuple(attributes.get(k) for k in ("href", "target", "aria-current")))
        if tag == "div" and self.doc_depth is None and "main" in self.stack and "vp-doc" in classes:
            self.doc_depth = len(self.stack)
        elif self.doc_depth is not None:
            self.doc.append(("start", tag, tuple(sorted(
                (key, value) for key, value in attrs if key in DOC_ATTRIBUTES
            ))))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        assert self.stack[-1] == tag, (tag, self.stack)
        if self.nav_depth == len(self.stack):
            self.nav_depth = None
        if self.doc_depth == len(self.stack):
            self.doc_depth = None
        elif self.doc_depth is not None:
            self.doc.append(("end", tag))
        self.stack.pop()

    def handle_data(self, data):
        if self.doc_depth is not None:
            # El fallback Mermaid, incluida su sangría, debe coincidir literalmente.
            text = data if "pre" in self.stack else " ".join(data.split())
            if text:
                self.doc.append(("text", text))


def pages(root):
    return {p.relative_to(root / "docs").as_posix(): Page(p) for p in (root / "docs").rglob("*.html")}


def verify_search(root):
    built = pages(root)
    doc_routes = {route: page for route, page in built.items() if page.doc}
    missing = [route for route, page in doc_routes.items() if page.search != ["Buscar en la documentación"]]
    files = list((root / "docs/assets/chunks").glob("metadata.*.js"))
    assert len(files) == 1, files
    metadata = re.search(
        r'window\.__VP_SITE_DATA__=JSON\.parse\(("(?:[^"\\]|\\.)*")\)',
        files[0].read_text(encoding="utf-8"),
    )
    assert metadata, files[0]
    data = json.loads(json.loads(metadata[1]))
    search = data["themeConfig"].get("search", {})
    print(f"Botón nativo en español: {len(doc_routes) - len(missing)}/{len(doc_routes)}; "
          f"proveedor: {search.get('provider', 'ninguno')}", flush=True)
    assert doc_routes and not missing and search.get("provider") == "local", missing
    assert data["lang"] == "es" and data["base"] == DOCS
    translations = search["options"]["translations"]
    assert translations["button"]["buttonText"] == "Buscar"
    modal = translations["modal"]
    assert modal["noResultsText"] == "No hay resultados para"
    assert modal["resetButtonTitle"] == "Borrar la búsqueda"
    assert modal["backButtonTitle"] == "Cerrar la búsqueda"
    assert modal["footer"]["navigateText"] == "para navegar"


def split_diagram(doc, css_class):
    starts = [i for i, event in enumerate(doc) if event == ("start", "figure", (("class", css_class),))]
    assert len(starts) == 1, (css_class, starts)
    start = starts[0]
    end = doc.index(("end", "figure"), start) + 1
    return doc[:start], doc[start:end], doc[end:]


def diagram_definition(figure):
    # Solo el estado inicial (abierto/cerrado) puede cambiar.
    index, = [i for i, event in enumerate(figure) if event[:2] == ("start", "details")]
    assert figure[index][2] in ((), (("open", None),), (("open", ""),)), figure[index]
    assert figure[index + 1:index + 6] == [
        ("start", "summary", ()), ("text", "Definición del diagrama"), ("end", "summary"),
        ("start", "pre", ()), ("start", "code", ()),
    ], figure[index:]
    assert figure[index + 7:] == [("end", "code"), ("end", "pre"), ("end", "details"), ("end", "figure")]
    kind, source = figure[index + 6]
    assert kind == "text" and source
    return source


def verify_document(route, original, candidate, allow_static_diagram):
    if allow_static_diagram:
        pre, old_figure, post = split_diagram(original, "mermaid-diagram")
        prefix, figure, suffix = split_diagram(candidate, "static-diagram")
        assert prefix == pre and suffix == post, route
        assert diagram_definition(figure) == diagram_definition(old_figure), route
        # No se autoriza añadir, quitar ni mover enlaces entre el cuerpo y la figura.
        assert not any(e[:2] == ("start", "a") for e in old_figure + figure), route
        return 1

    assert len(original) == len(candidate), (route, len(original), len(candidate))
    for i, (expected, actual) in enumerate(zip(original, candidate, strict=True)):
        assert expected == actual, (route, i, expected, actual)
    return sum(event[:2] == ("start", "figure") and
               dict(event[2]).get("class") in {"mermaid-diagram", "static-diagram"}
               for event in candidate)


def verify_preservation(old, preview, static_diagrams=False):
    before, after = pages(old), pages(preview)
    assert before.keys() == after.keys(), before.keys() ^ after.keys()
    if static_diagrams:
        assert before.keys() >= DIAGRAM_ROUTES, DIAGRAM_ROUTES - before.keys()
    links, resources, diagrams = 0, 0, 0
    for route, previous in sorted(before.items()):
        page = after[route]
        assert previous.lang == page.lang == "es", route
        assert previous.navigations == page.navigations, route
        diagrams += verify_document(route, previous.doc, page.doc, static_diagrams and route in DIAGRAM_ROUTES)
        for actual in page.doc:
            if actual[:2] != ("start", "a"):
                continue
            href = dict(actual[2]).get("href")
            if href is None:
                continue
            base = f"{DOCS}{route.removesuffix('index.html')}" if route.endswith("index.html") else f"{DOCS}{route}"
            url = urlsplit(urljoin(base, href))
            if url.netloc or url.scheme:
                continue
            assert url.path.startswith(BASE), (route, href)
            path = url.path[len(BASE):]
            target = preview / unquote(path)
            if target.is_dir():
                target /= "index.html"
            assert target.is_file(), (route, href, target)
            if path.startswith("docs/") and url.fragment:
                dest_route = target.relative_to(preview / "docs").as_posix()
                assert unquote(url.fragment) in after[dest_route].ids, (route, href)
            links += 1
        for resource in page.resources:
            assert resource.startswith(DOCS) or resource == f"{BASE}assets/showcase.css", (route, resource)
            assert (preview / resource[len(BASE):]).is_file(), (route, resource)
            resources += 1
    assert diagrams == 2, diagrams

    def other_files(root):
        return {
            p.relative_to(root) for p in root.rglob("*")
            if p.is_file() and p.relative_to(root).parts[0] != "docs" and p.name != ".DS_Store"
        }

    preserved = other_files(old)
    assert preserved == other_files(preview)
    assert all((old / p).read_bytes() == (preview / p).read_bytes() for p in preserved)
    assert not list(preview.rglob(".DS_Store"))
    for path in (preview / "docs").rglob("*"):
        assert path.suffix.lower() not in {".md", ".mmd", ".vue", ".ts", ".map", ".py"}, path
        if path.suffix in {".js", ".css"}:
            assert not re.search(rb"(?:\/\/[#@]|\/\*[#@])\s*sourceMappingURL=", path.read_bytes()), path
    print(f"{len(after)} rutas, {links} enlaces de contenido internos, {resources} referencias de recursos, "
          f"{diagrams} diagramas con fallback y {len(preserved)} archivos externos a docs/ conservados.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("preview", type=Path)
    parser.add_argument("--original", type=Path, help="compara el contenido con la vista previa original")
    parser.add_argument("--static-diagrams", action="store_true",
                        help="con --original, permite solo el cambio de las dos figuras a SVG con la misma definición")
    args = parser.parse_args()
    if args.static_diagrams and not args.original:
        parser.error("--static-diagrams requiere --original")
    verify_search(args.preview)
    if args.original:
        verify_preservation(args.original, args.preview, static_diagrams=args.static_diagrams)
