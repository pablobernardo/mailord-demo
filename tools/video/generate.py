#!/usr/bin/env python3
"""Build a Kdenlive presentation video from an approved Slidev PNG export."""

import argparse
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from urllib.parse import urlsplit
from uuid import uuid4
from xml.etree import ElementTree as ET

WIDTH, HEIGHT, FPS = 1920, 1080, 30
MIN_SECONDS, MAX_SECONDS = 10, 500
MAC_KDENLIVE = Path('/Applications/kdenlive.app/Contents/MacOS/kdenlive')


def read_metadata(path):
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as error:
        raise ValueError(f'no se pudieron leer los metadatos: {error}') from error
    if not isinstance(data, dict):
        raise ValueError('--metadatos debe contener un objeto JSON')
    title, description, titles = (data.get(key) for key in ('titulo', 'descripcion', 'diapositivas'))
    if not isinstance(title, str) or not one_line(title) or not isinstance(description, str) or not description.strip():
        raise ValueError('--metadatos necesita un titulo en una línea y una descripcion')
    if not isinstance(titles, list) or len(titles) < 3 or not all(one_line(item) for item in titles):
        raise ValueError('--metadatos necesita al menos tres títulos de diapositivas, uno por línea')
    return title.strip(), description.strip(), [item.strip() for item in titles]


def one_line(value):
    return isinstance(value, str) and bool(value.strip()) and len(value.splitlines()) == 1 and value == value.rstrip('\n\r')


def slide_images(directory, count):
    if not directory.is_dir():
        raise ValueError('--imagenes debe ser una carpeta de exportación de Slidev')
    names = []
    for path in directory.glob('*.png'):
        match = re.fullmatch(r'[0-9]+\.png', path.name)
        if not match or not path.is_file():
            raise ValueError(f'PNG no numerado o no válido: {path.name}; exporta sin pasos de clic')
        try:
            number = int(path.stem)
        except ValueError as error:
            raise ValueError(f'número de diapositiva no válido: {path.name}') from error
        names.append((number, path))
    names.sort(key=lambda item: item[0])
    if [number for number, _ in names] != list(range(1, count + 1)):
        raise ValueError(f'se esperaban PNG consecutivos del 1 al {count} en --imagenes')
    return [path.resolve() for _, path in names]


def checked_url(value):
    parsed = urlsplit(value)
    if (any(char.isspace() or ord(char) < 32 for char in value)
            or parsed.scheme not in ('http', 'https') or not parsed.hostname
            or parsed.username is not None or parsed.password is not None):
        raise argparse.ArgumentTypeError('usa una URL HTTP(S) sin espacios ni credenciales')
    return value


def timestamp(seconds):
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    tail = f'{minutes:02}:{seconds:02}'
    return f'{hours:02}:{tail}' if hours else tail


def write_youtube(output, title, description, titles, seconds, demo, pdf):
    chapters = [f'{timestamp(index * seconds)} {name}' for index, name in enumerate(titles)]
    links = [f'Demo en vídeo: {demo or "[ENLACE AL SCREENCAST DE YOUTUBE]"}',
             f'Diapositivas en PDF: {pdf or "[ENLACE AL PDF]"}']
    (output / 'titulo-youtube.txt').write_text(title + '\n', encoding='utf-8')
    (output / 'descripcion-youtube.txt').write_text(
        '\n'.join((description, '', *links, '', 'Capítulos', *chapters, '')), encoding='utf-8')


def properties(element, values):
    for name, value in values.items():
        ET.SubElement(element, 'property', {'name': name}).text = str(value)
    return element


def attributes(values):
    return {key.removesuffix('_'): str(value) for key, value in values.items()}


def node(parent, tag, identity, values=None, **attrs):
    return properties(ET.SubElement(parent, tag, {'id': identity, **attributes(attrs)}), values or {})


def track(parent, producer, **attrs):
    return ET.SubElement(parent, 'track', {'producer': producer, **attributes(attrs)})


def entry(parent, producer, end):
    return ET.SubElement(parent, 'entry', {'producer': producer, 'in': '0', 'out': str(end)})


def write_project(path, slides, titles, title, seconds):
    slide_frames = seconds * FPS
    length = len(slides) * slide_frames
    end = length - 1  # MLT frame ranges are inclusive.
    sequence_id = '{' + str(uuid4()) + '}'
    xml = ET.Element('mlt', {'LC_NUMERIC': 'C', 'producer': 'main_bin', 'version': '7.23.0', 'root': ''})
    ET.SubElement(xml, 'profile', attributes({'description': 'HD 1080p 30 fps', 'width': WIDTH, 'height': HEIGHT,
        'progressive': 1, 'sample_aspect_num': 1, 'sample_aspect_den': 1, 'display_aspect_num': 16,
        'display_aspect_den': 9, 'frame_rate_num': FPS, 'frame_rate_den': 1, 'colorspace': 709}))
    node(xml, 'producer', 'black_track', {'length': 2147483647, 'eof': 'continue', 'resource': 'black',
        'aspect_ratio': 1, 'mlt_service': 'color', 'kdenlive:playlistid': 'black_track',
        'mlt_image_format': 'rgba', 'set.test_audio': 0}, in_=0, out=end)
    media_ids = []
    for index, (slide, slide_title) in enumerate(zip(slides, titles, strict=True), start=1):
        media_id = f'slide{index}'
        media_ids.append(media_id)
        node(xml, 'producer', media_id, {'resource': slide.relative_to(path.parent).as_posix(),
            'mlt_service': 'qimage', 'length': MAX_SECONDS * FPS, 'eof': 'pause',
            'kdenlive:duration': slide_frames, 'kdenlive:producer_type': 5, 'kdenlive:clip_type': 2,
            'kdenlive:id': index + 3, 'kdenlive:clipname': slide_title, 'kdenlive:folderid': -1,
            'set.test_audio': 1, 'meta.media.width': WIDTH, 'meta.media.height': HEIGHT}, in_=0, out=slide_frames - 1)
    track_state = {'kdenlive:trackheight': 72, 'kdenlive:timeline_active': 1, 'kdenlive:collapsed': 0}
    audio = {'kdenlive:audio_track': 1}
    node(xml, 'playlist', 'audio1', audio)
    node(xml, 'playlist', 'audio2', audio)
    narration = node(xml, 'tractor', 'locucion', {**track_state, **audio, 'kdenlive:track_name': 'Locución'}, in_=0)
    track(narration, 'audio1', hide='video')
    track(narration, 'audio2', hide='video')
    video = node(xml, 'playlist', 'video1')
    for media_id in media_ids:
        entry(video, media_id, slide_frames - 1)
    node(xml, 'playlist', 'video2')
    pictures = node(xml, 'tractor', 'diapositivas', {**track_state, 'kdenlive:track_name': 'Diapositivas'}, in_=0, out=end)
    track(pictures, 'video1', hide='audio')
    track(pictures, 'video2', hide='audio')
    sequence = node(xml, 'tractor', sequence_id, {'kdenlive:uuid': sequence_id, 'kdenlive:clipname': title,
        'kdenlive:duration': length, 'kdenlive:maxduration': length, 'kdenlive:producer_type': 17,
        'kdenlive:id': 3, 'kdenlive:clip_type': 0, 'kdenlive:folderid': -1, 'kdenlive:markers': '[]',
        'kdenlive:monitorPosition': 0, **{f'kdenlive:sequenceproperties.{key}': value for key, value in {
            'hasAudio': 1, 'hasVideo': 1, 'activeTrack': 1, 'tracksCount': 2, 'tracks': 2,
            'documentuuid': sequence_id, 'audioTarget': 0, 'videoTarget': 1, 'verticalzoom': 1,
            'zonein': 0, 'zoneout': length, 'zoom': 6, 'groups': '[]', 'position': 0, 'scrollPos': 0,
            'disablepreview': 0}.items()}}, in_=0, out=end)
    track(sequence, 'black_track')
    track(sequence, 'locucion')
    track(sequence, 'diapositivas')
    node(sequence, 'transition', 'audio_mix', {'a_track': 0, 'b_track': 1, 'mlt_service': 'mix',
        'kdenlive_id': 'mix', 'internal_added': 237, 'always_active': 1, 'accepts_blanks': 1, 'sum': 1})
    node(sequence, 'transition', 'video_comp', {'a_track': 0, 'b_track': 2, 'mlt_service': 'qtblend',
        'internal_added': 237, 'always_active': 1, 'compositing': 0, 'distort': 0, 'rotate_center': 0})
    bin_playlist = node(xml, 'playlist', 'main_bin', {'kdenlive:sequenceFolder': -1,
        'xml_retain': 1, 'kdenlive:binZoom': 4, **{f'kdenlive:docproperties.{key}': value for key, value in {
            'version': '1.1', 'profile': 'atsc_1080p_30', 'kdenliveversion': '26.08.3',
            'enableproxy': 0, 'enableTimelineZone': 0, 'documentid': time.time_ns() // 1000000,
            'uuid': sequence_id, 'opensequences': sequence_id, 'activetimeline': sequence_id,
            'compositing': 1, 'audioChannels': 2}.items()}})
    for media_id in media_ids:
        entry(bin_playlist, media_id, slide_frames - 1)
    entry(bin_playlist, sequence_id, 0)
    wrapper = node(xml, 'tractor', 'project', {'kdenlive:projectTractor': 1}, in_=0, out=end)
    track(wrapper, sequence_id, in_=0, out=end)
    ET.indent(xml, space='  ')
    ET.ElementTree(xml).write(path, encoding='utf-8', xml_declaration=True)


def run(command, label, env=None):
    result = subprocess.run(command, env=env, capture_output=True, text=True, errors='replace', check=False)
    if result.returncode:
        details = '\n'.join((result.stdout + '\n' + result.stderr).strip().splitlines()[-12:])
        raise RuntimeError(f'{label} (código {result.returncode})\n{details}')


def prepare_media(images, directory, ffmpeg):
    directory.mkdir()
    media = []
    filters = (f'scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=decrease,'
               f'pad={WIDTH}:{HEIGHT}:(ow-iw)/2:(oh-ih)/2,setsar=1')
    for number, source in enumerate(images, start=1):
        target = directory / f'{number:02}.png'
        run([ffmpeg, '-nostdin', '-v', 'error', '-i', str(source), '-vf', filters,
             '-frames:v', '1', '-update', '1', str(target)], f'FFmpeg no pudo preparar {source.name}')
        media.append(target)
    return media


def render(project, video, kdenlive, ffmpeg):
    with tempfile.TemporaryDirectory(prefix='mailord-kdenlive-') as temp:
        root = Path(temp)
        env = dict(os.environ, QT_QPA_PLATFORM='offscreen')
        for setting in ('CONFIG', 'CACHE', 'DATA'):
            path = root / setting.lower()
            path.mkdir()
            env[f'XDG_{setting}_HOME'] = str(path)
        raw = root / 'render.mp4'
        run([kdenlive, '--no-welcome', '--config', str(root / 'kdenlive.rc'),
             '--render', str(project), str(raw)], 'Kdenlive no pudo renderizar el proyecto', env)
        run([ffmpeg, '-nostdin', '-v', 'error', '-i', str(raw), '-map', '0:v:0', '-c', 'copy',
             '-movflags', '+faststart', str(video)], 'FFmpeg no pudo preparar el MP4')


def main():
    parser = argparse.ArgumentParser(description='Genera un proyecto Kdenlive, MP4 y textos de YouTube desde PNG de Slidev.')
    parser.add_argument('--imagenes', required=True, type=Path, help='carpeta con los PNG numerados de Slidev, sin pasos de clic')
    parser.add_argument('--metadatos', required=True, type=Path, help='JSON con titulo, descripcion y diapositivas')
    parser.add_argument('--salida', required=True, type=Path, help='carpeta nueva fuera del repositorio, con su carpeta padre existente')
    parser.add_argument('--segundos', type=int, default=MIN_SECONDS, help='segundos por capítulo (10–500; por defecto 10)')
    parser.add_argument('--url-screencast', type=checked_url, help='enlace al vídeo separado de la demo')
    parser.add_argument('--url-pdf', type=checked_url, help='enlace al PDF público')
    parser.add_argument('--kdenlive', help='ruta al binario Kdenlive si no está en PATH ni en /Applications')
    args = parser.parse_args()
    if not MIN_SECONDS <= args.segundos <= MAX_SECONDS:
        parser.error(f'--segundos debe estar entre {MIN_SECONDS} y {MAX_SECONDS}')
    try:
        title, description, titles = read_metadata(args.metadatos)
        images = slide_images(args.imagenes, len(titles))
        output = args.salida.resolve()
        repo = Path(__file__).resolve().parents[2]
        if output == repo or repo in output.parents:
            parser.error('--salida debe estar fuera del repositorio')
        if output.exists() or not output.parent.is_dir():
            parser.error('--salida debe ser una carpeta nueva con su carpeta padre existente')
    except (OSError, ValueError) as error:
        parser.error(str(error))
    kdenlive = shutil.which(args.kdenlive or 'kdenlive')
    if not kdenlive and not args.kdenlive:
        kdenlive = shutil.which(str(MAC_KDENLIVE))
    ffmpeg = shutil.which('ffmpeg')
    if not kdenlive or not ffmpeg:
        parser.error('se necesitan Kdenlive con --render y FFmpeg; revisa PATH o indica --kdenlive')

    try:
        output.mkdir()
        slides = prepare_media(images, output / 'media', ffmpeg)
        project = output / 'presentacion.kdenlive'
        write_project(project, slides, titles, title, args.segundos)
        write_youtube(output, title, description, titles, args.segundos, args.url_screencast, args.url_pdf)
        render(project, output / 'presentacion.mp4', kdenlive, ffmpeg)
    except (OSError, RuntimeError) as error:
        parser.exit(1, f'{parser.prog}: {error}\n')
    print(f'{len(slides)} diapositivas · {len(slides) * args.segundos} s · {WIDTH}×{HEIGHT} a {FPS} fps · {args.salida}')


if __name__ == '__main__':
    main()
