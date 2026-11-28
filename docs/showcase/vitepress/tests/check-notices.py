"""Comprueba los avisos públicos contra el informe Vite y la instalación bloqueada."""

import argparse
import hashlib
import json
import re
import unittest
from collections import defaultdict
from pathlib import Path

SITE = Path(__file__).resolve().parents[4] / "site"
COMPONENT = re.compile(r"^## (\S+) - ([\w.-]+)(?: \((.*)\))?$", re.MULTILINE)
SUPPLEMENTS = "\n## Avisos complementarios\n"
MACHINE_PATH = re.compile(r"file://|/(?:Users|home|tmp|private/tmp|var/folders)/|[A-Za-z]:\\")
INTER_OFL_SHA256 = "262481e844521b326f5ecd053e59b98c8b2da78c8ee1bdbb6e8174305e54935a"


def sections(text):
    headings = list(COMPONENT.finditer(text))
    return {
        (heading[1], heading[2]): (
            heading[3],
            text[heading.end():headings[i + 1].start() if i + 1 < len(headings) else len(text)].strip(),
        )
        for i, heading in enumerate(headings)
    }


class Notices(unittest.TestCase):
    report: Path
    installation: Path
    site: Path

    def notice(self, name):
        path = self.site / "licenses" / name
        self.assertTrue(path.is_file(), f"Falta el aviso público: {name}")
        self.assertIsNone(MACHINE_PATH.search(path.read_text(encoding="utf-8")), name)
        return path

    def test_third_party_licenses(self):
        text = self.notice("vitepress-third-party.txt").read_text(encoding="utf-8")
        self.assertIn("/mailord-demo/licenses/inter-ofl.txt", text)
        inventory, supplements = text.split(SUPPLEMENTS, 1)
        raw = sections(self.report.read_text(encoding="utf-8"))
        self.assertEqual(len(raw), 12)
        self.assertFalse({name for name, _ in raw} & {"mermaid", "elkjs", "cytoscape"})
        self.assertEqual(len(list(COMPONENT.finditer(inventory))), len(raw))
        # Verifica los textos contra los archivos originales, no solo sus identificadores SPDX.
        packages = defaultdict(list)
        lock = json.loads((self.installation / "package-lock.json").read_text(encoding="utf-8"))
        for path, item in lock["packages"].items():
            if path:
                packages[(path.rsplit("node_modules/", 1)[-1], item["version"])].append(
                    self.installation / path
                )
        for component, (_, body) in raw.items():
            with self.subTest(component=component):
                self.assertTrue(packages[component], "El componente no está en el lockfile")
                for package in packages[component]:
                    documents = [
                        path for path in package.iterdir()
                        if path.is_file() and re.fullmatch(
                            r"(?:licen[sc]e|notice|copying|copyright)(?:-[a-z]+)?(?:\.(?:md|txt))?",
                            path.name, re.IGNORECASE,
                        )
                    ]
                    originals = [path.read_text(encoding="utf-8").strip() for path in documents]
                    self.assertIn(body, originals)
                    for original in originals:
                        if original != body:
                            self.assertIn(original, supplements)
        self.assertEqual(sections(inventory), raw)

    def test_inter_ofl(self):
        notice = self.notice("inter-ofl.txt")
        self.assertEqual(hashlib.sha256(notice.read_bytes()).hexdigest(), INTER_OFL_SHA256)
        summary = self.notice("vitepress-third-party.txt").read_text(encoding="utf-8")
        self.assertIn("Inter 4.1", summary)
        self.assertIn("https://github.com/rsms/inter/releases/tag/v4.1", summary)

    def test_unused_elkjs_notice_is_not_published(self):
        self.assertFalse((self.site / "licenses/vitepress-source-availability.txt").exists())
        text = self.notice("vitepress-third-party.txt").read_text(encoding="utf-8")
        self.assertNotIn("vitepress-source-availability.txt", text)

    def test_original_inter_assets(self):
        fonts = self.installation / "node_modules/vitepress/dist/client/theme-default/fonts"
        expected = {path.name: path.read_bytes() for path in fonts.glob("*.woff2")}
        public_fonts = list((self.site / "docs/assets").glob("*.woff2"))
        self.assertEqual((len(expected), len(public_fonts)), (16, 16))
        actual = {f"{path.name.split('.', 1)[0]}.woff2": path.read_bytes() for path in public_fonts}
        self.assertEqual(actual.keys(), expected.keys())
        for name in actual:
            with self.subTest(font=name):
                self.assertTrue(actual[name] == expected[name], "El WOFF2 no coincide byte a byte")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="Informe generado en .vite/license.md")
    parser.add_argument("installation", type=Path, help="Raíz pública con package-lock.json y node_modules")
    parser.add_argument("--site", type=Path, default=SITE, help="raíz pública que contiene docs y licenses")
    args = parser.parse_args()
    Notices.report, Notices.installation, Notices.site = args.report, args.installation, args.site
    unittest.main(argv=[__file__])
