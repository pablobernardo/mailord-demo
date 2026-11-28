"""Comprueba los diagramas y la ausencia de motores de grafos en la documentación pública."""
import argparse
import json
import re
import sys
import unittest
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree

sys.dont_write_bytecode = True
from preview import DOCS, Page, diagram_definition, split_diagram  # noqa: E402

SOURCE = Path(__file__).resolve().parents[1]
DIAGRAMS = {
    "arquitectura": (
        "298cd9b0e88e05691634f43877e769131f65a42ece5583fe24c3b82fdb57b1aa",
        "Arquitectura prevista: de la tienda al destinatario por Mail Core y SMTP; "
        "los rebotes se ingieren por IMAP y pueden dar lugar a supresiones.",
    ),
    "modelo-de-dominio": (
        "38f2ee35a02b7118ef712969502741def50996a61053ddf607d0502ea6369132",
        "Modelo de dominio: la tienda agrupa dominios, identidades, listas y campañas; "
        "las suscripciones vinculan contactos con listas y las campañas generan mensajes.",
    ),
}
GRAPH_MODULE = re.compile(
    rb"mermaid(?:\.core|API|-parser|-js)|UnknownDiagramError|elkjs|org\.eclipse\.elk|flowchart-elk|"
    rb"(?:^|[/.-])elk[-.]|cytoscape|cose-bilkent|dagre|graphlib",
    re.I,
)
SVG_NS = "{http://www.w3.org/2000/svg}"
SVG_ELEMENTS = {SVG_NS + name for name in ("svg", "g", "defs", "marker", "path", "rect", "circle", "polygon", "text", "tspan")}
SVG_ATTRIBUTES = {
    "id", "x", "y", "dx", "dy", "cx", "cy", "r", "rx", "ry", "width", "height", "d", "points", "transform", "viewBox",
    "markerUnits", "markerWidth", "markerHeight", "marker-start", "marker-end", "orient", "refX", "refY",
    "fill", "fill-opacity", "stroke", "stroke-opacity", "stroke-width", "stroke-dasharray", "stroke-linecap",
    "stroke-linejoin", "opacity", "text-anchor", "font-family", "font-size", "font-style", "font-weight",
}


class StaticDiagrams(unittest.TestCase):
    preview: Path

    def test_lock_has_no_graph_runtime(self):
        lock = (SOURCE / "package-lock.json").read_bytes()
        self.assertIn("node_modules/vitepress", json.loads(lock)["packages"])
        manifest = (SOURCE / "package.json").read_bytes()
        for path, data in (("package.json", manifest), ("package-lock.json", lock)):
            self.assertIsNone(re.search(rb'\bmermaid\b', data, re.I), path)
            self.assertIsNone(GRAPH_MODULE.search(data), path)

    def test_dist_has_no_graph_runtime(self):
        docs = self.preview / "docs"
        scripts = sorted(p for p in docs.rglob("*") if p.suffix in {".js", ".mjs", ".css"})
        self.assertTrue(scripts, docs)
        hits = [p.relative_to(docs).as_posix() for p in scripts
                if GRAPH_MODULE.search(p.name.encode()) or GRAPH_MODULE.search(p.read_bytes())]
        self.assertEqual(hits, [], "Chunks con código del motor de grafos")

    def test_public_figures_and_definition(self):
        asset_dir = self.preview / "docs/assets"
        self.assertEqual(len(list(asset_dir.glob("*.svg"))), len(DIAGRAMS))
        for name, (digest, alt) in DIAGRAMS.items():
            with self.subTest(page=name):
                source = (SOURCE / f"diagrams/{name}.mmd").read_bytes()
                self.assertEqual(sha256(source).hexdigest(), digest)
                page = Page(self.preview / f"docs/{name}.html")
                _, figure, _ = split_diagram(page.doc, "static-diagram")
                self.assertEqual(diagram_definition(figure), source.decode())
                image = dict(figure[5][2])
                url = image.get("src", "")
                self.assertRegex(url, rf"^{DOCS}assets/{name}\.[\w-]+\.svg$")
                self.assertEqual(figure[1:8], [
                    ("start", "figcaption", ()),
                    ("text", "Desplaza horizontalmente para ver el diagrama completo."),
                    ("end", "figcaption"),
                    ("start", "div", (("aria-label", "Diagrama con desplazamiento horizontal"),
                                      ("class", "diagram-scroll"), ("role", "region"), ("tabindex", "0"))),
                    ("start", "img", (("alt", alt), ("src", url))),
                    ("end", "div"),
                    ("start", "details", ()),
                ])
                svg = (SOURCE / f"diagrams/{name}.svg").read_bytes()
                self.assertEqual((asset_dir / Path(url).name).read_bytes(), svg)
                self.check_svg(svg, source.decode())

    def check_svg(self, svg, source):
        self.assertNotRegex(svg, rb"<\?|<!DOCTYPE|<!ENTITY|@import|data:|file:|/node_modules/|/tmp/")
        # Archivo local versionado, sin declaraciones ni entidades XML.
        root = ElementTree.fromstring(svg)  # noqa: S314
        self.assertEqual(root.tag, SVG_NS + "svg")
        for attr in ("width", "height", "viewBox"):
            self.assertTrue(root.get(attr), attr)
        ids = [node.attrib["id"] for node in root.iter() if "id" in node.attrib]
        self.assertEqual(len(ids), len(set(ids)))
        for node in root.iter():
            self.assertIn(node.tag, SVG_ELEMENTS)
            for attr, value in node.attrib.items():
                self.assertIn(attr, SVG_ATTRIBUTES)
                self.assertNotRegex(value, r"(?i)https?:|javascript:")
                if "url(" in value:
                    self.assertRegex(value, r"^url\(#[a-zA-Z][\w-]*\)$")
                    self.assertIn(value[5:-1], ids)
        labels = [" ".join("".join(row.itertext()).strip() for row in text) if len(text) else text.text
                  for text in root.iter(SVG_NS + "text")]
        edges = sum("marker-end" in path.attrib for path in root.iter(SVG_NS + "path"))
        relations = source.splitlines()[1:]
        if source.startswith("flowchart "):
            expected = re.findall(r"\[([^\]]+)\]", source)
        else:
            parsed = [line.split() for line in relations]
            expected = sorted({entity for a, _, b, _, _ in parsed for entity in (a, b)})
            expected += [label for _, _, _, _, label in parsed]
        self.assertCountEqual(labels, expected)
        self.assertEqual(edges, len(relations))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("preview", type=Path, help="raíz de la vista previa bajo /mailord-demo/")
    StaticDiagrams.preview = parser.parse_args().preview
    unittest.main(argv=[sys.argv[0]])
