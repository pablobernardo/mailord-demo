"""Apply the shared Mailord shell to the home and API pages of a built preview."""
import argparse
import html
import json
import re
from pathlib import Path

SOURCE = Path(__file__).resolve().parent
BASE = "/mailord-demo/"
BEGIN = "<!-- showcase-shell:start -->"
END = "<!-- showcase-shell:end -->"
FOOTER_BEGIN = "<!-- showcase-footer:start -->"
FOOTER_END = "<!-- showcase-footer:end -->"


def load_items():
    try:
        return json.loads((SOURCE / "navigation.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"Unable to read the showcase navigation: {error}") from error


def nav(items, active):
    rows = []
    for item in items:
        current = ' aria-current="page"' if item["id"] == active else ""
        rows.append(
            f'        <li><a href="{BASE}{html.escape(item["path"])}"'
            f'{current}>{html.escape(item["label"])}</a></li>'
        )
    return (
        '    <nav aria-label="Navegación del escaparate">\n'
        '      <ul class="showcase-nav-list">\n' + "\n".join(rows)
        + "\n      </ul>\n    </nav>"
    )


def frame(items, active):
    return (
        f'{BEGIN}\n'
        '  <a class="showcase-skip" href="#contenido">Saltar al contenido</a>\n'
        '  <header class="showcase-header">\n'
        '    <div class="showcase-header-inner">\n'
        f'      <a class="showcase-brand" href="{BASE}">'
        f'<img src="{BASE}slides/mailord-logo-white.svg" alt="Mailord · Inicio"></a>\n'
        + nav(items, active) + '\n    </div>\n  </header>\n  ' + END
    )


def inject(source, anchor, replacement):
    if source.count(anchor) != 1:
        raise ValueError(f"Expected exactly one shell anchor: {anchor}")
    return source.replace(anchor, replacement)


def strip_frame(source, begin=BEGIN, end=END):
    pattern = r"(?m)^ *" + re.escape(begin) + r"[\s\S]*?" + re.escape(end) + r"\n"
    return re.sub(pattern, "", source)


def compose(root):
    items = load_items()
    footer_content = (SOURCE / "footer.html").read_text(encoding="utf-8").strip()
    footer = (
        f'{FOOTER_BEGIN}\n  <footer class="showcase-footer showcase-container" aria-label="Pie del escaparate">\n'
        f'{footer_content}\n  </footer>\n  {FOOTER_END}'
    )
    api = root / "api/index.html"
    api_text = strip_frame(api.read_text(encoding="utf-8"))
    api_text = strip_frame(api_text, FOOTER_BEGIN, FOOTER_END)
    style = f'<link rel="stylesheet" href="{BASE}assets/showcase.css">'
    api_text = api_text.replace(f"  {style}\n", "")
    api_text = api_text.replace('class="showcase-screen showcase-api"', "").replace("<body >", "<body>")
    api_text = api_text.replace('<main id="contenido" class="showcase-container" tabindex="-1">', "<main>")
    api_text = api_text.replace('class="showcase-reference"', 'class="reference"')
    api_text = inject(api_text, "</head>", f"  {style}\n</head>")
    api_text = inject(api_text, "<body>", '<body class="showcase-screen showcase-api">\n  ' + frame(items, "api"))
    api_text = inject(api_text, "<main>", '<main id="contenido" class="showcase-container" tabindex="-1">')
    api_text = inject(api_text, 'class="reference"', 'class="showcase-reference"')
    api_text = api_text.replace('      <p><a href="../">Volver a la portada</a></p>\n', "", 1)
    api_text = inject(api_text, "</body>", f"  {footer}\n</body>")
    home_text = inject((SOURCE / "home.html").read_text(encoding="utf-8"), "<!-- SHOWCASE_HEADER -->", frame(items, "home"))
    home_text = inject(home_text, "<!-- SHOWCASE_FOOTER -->", footer)
    (root / "assets").mkdir(exist_ok=True)
    (root / "assets/showcase.css").write_bytes((SOURCE / "shell.css").read_bytes())
    for path, text in [(root / "index.html", home_text), (api, api_text)]:
        path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("preview_root", type=Path, help="Built site root to update in place")
    try:
        compose(parser.parse_args().preview_root)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
