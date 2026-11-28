"""Verify the PDF-only presentation links in a built Mailord site."""

import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

BASE = '/mailord-demo/'
PDF = BASE + 'slides/presentacion.pdf'


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            href = dict(attrs).get('href')
            if href is not None:
                self.hrefs.append(href)


def check(root):
    slides = root / 'slides'
    legacy = [p for p in slides.rglob('*') if p.suffix in {'.html', '.js'}]
    assert not legacy, 'La presentación no debe incluir el runtime anterior de Slidev'
    assert (root / 'slides/presentacion.pdf').read_bytes().startswith(b'%PDF-'), PDF
    for obsolete in ('slidev-mit.txt', 'slidev-theme-default-mit.txt', 'mermaid-mit.txt'):
        assert not (root / 'licenses' / obsolete).exists(), obsolete

    for file, route in (('index.html', ''), ('api/index.html', 'api/'),
                        ('docs/index.html', 'docs/'),
                        ('docs/guia-de-evaluacion.html', 'docs/guia-de-evaluacion.html')):
        parser = Links()
        parser.feed((root / file).read_text(encoding='utf-8'))
        targets = [urljoin(BASE + route, href) for href in parser.hrefs]
        assert PDF in targets, file
        assert not any(target == BASE + 'slides/' or target.startswith(BASE + 'slides/#')
                       for target in targets), file
    print('Presentación PDF enlazada desde Inicio, API, documentación y guía de evaluación; sin Slidev web.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('site', type=Path, help='Built preview root containing docs/, api/ and slides/')
    check(parser.parse_args().site)
