"""Verify the PDF-only presentation, video redirect and common footer in a built site."""

import argparse
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

BASE = '/mailord-demo/'
PDF = BASE + 'slides/presentacion.pdf'


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.hrefs = []
        self.video_destinations = []
        self.icons = []
        self.footer_links = []
        self.refresh = []
        self.has_player = False
        self.in_footer = False
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'footer' and attrs.get('aria-label') == 'Pie del escaparate':
            self.in_footer = True
        if tag == 'a' and attrs.get('href'):
            self.hrefs.append(attrs['href'])
            if attrs.get('id') == 'video-destino':
                self.video_destinations.append(attrs['href'])
            if self.in_footer:
                self.footer_links.append(attrs['href'])
        if tag == 'link' and attrs.get('rel') == 'icon':
            self.icons.append(attrs.get('href', ''))
        if tag == 'meta' and attrs.get('http-equiv') == 'refresh':
            self.refresh.append(attrs.get('content', ''))
        if tag in {'script', 'iframe', 'video'}:
            self.has_player = True

    def handle_endtag(self, tag):
        if tag == 'footer':
            self.in_footer = False


def check(root):
    slides = root / 'slides'
    web_files = [p.relative_to(slides).as_posix() for p in slides.rglob('*')
                 if p.is_file() and p.suffix in {'.html', '.js'}]
    assert web_files == ['index.html'], 'Solo se admite la redirección al PDF, no el runtime de Slidev'
    assert not (slides / 'assets').exists(), 'No se admiten assets de Slidev'
    assert (slides / 'presentacion.pdf').read_bytes().startswith(b'%PDF-'), PDF
    pdf_redirect = Page(slides / 'index.html')
    assert not pdf_redirect.has_player and len(pdf_redirect.refresh) == 1
    assert pdf_redirect.refresh == ['0; url=./presentacion.pdf']
    assert './presentacion.pdf' in pdf_redirect.hrefs
    video_redirect = Page(root / 'video/index.html')
    assert not video_redirect.has_player and len(video_redirect.refresh) == 1
    target = re.fullmatch(r'0; url=(https://youtu\.be/[A-Za-z0-9_-]{11})', video_redirect.refresh[0])
    assert target and video_redirect.video_destinations == [target[1]], (
        'La redirección de YouTube debe coincidir con el enlace #video-destino'
    )
    video_url = BASE + 'video/'
    assert [urljoin(video_url, href) for href in video_redirect.hrefs] == [target[1], BASE], (
        'La ruta de vídeo debe enlazar en orden a YouTube y a la portada'
    )
    icon = 'slides/mailord-symbol-white.svg'
    assert [urljoin(video_url, href) for href in video_redirect.icons] == [BASE + icon], (
        'La ruta de vídeo debe reutilizar el icono de la presentación'
    )
    assert (root / icon).is_file(), f'Falta el icono compartido: {icon}'

    for obsolete in ('slidev-mit.txt', 'slidev-theme-default-mit.txt', 'mermaid-mit.txt'):
        assert not (root / 'licenses' / obsolete).exists(), obsolete

    for file, route in (('index.html', ''), ('api/index.html', 'api/'),
                        ('docs/index.html', 'docs/'),
                        ('docs/guia-de-evaluacion.html', 'docs/guia-de-evaluacion.html'),
                        ('docs/user-guide/index.html', 'docs/user-guide/'),
                        ('docs/developer-guide/index.html', 'docs/developer-guide/')):
        page = Page(root / file)
        assert [urljoin(BASE + route, href) for href in page.footer_links] == [
            BASE + 'slides/', BASE + 'video/',
        ], file
    print('Rutas de PDF y vídeo comprobadas y enlazadas desde el pie común; sin Slidev web.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('site', type=Path, help='Built preview root containing docs/, api/, slides/ and video/')
    check(parser.parse_args().site)
