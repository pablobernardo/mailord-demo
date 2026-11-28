import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

SCRIPT = Path(__file__).with_name('generate.py')
MAC_KDENLIVE = Path('/Applications/kdenlive.app/Contents/MacOS/kdenlive')


def png(path, rgb):
    def chunk(kind, data):
        content = kind + data
        return struct.pack('>I', len(data)) + content + struct.pack('>I', zlib.crc32(content))

    width, height = 160, 90
    pixels = (b'\0' + bytes(rgb) * width) * height
    header = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    path.write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', header)
                     + chunk(b'IDAT', zlib.compress(pixels)) + chunk(b'IEND', b''))


class GenerateVideoTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.images = self.root / 'exportación'
        self.images.mkdir()
        self.out = self.root / 'salida'
        self.metadata = self.root / 'metadatos.json'
        self.metadata.write_text(json.dumps({
            'titulo': 'Presentación de prueba',
            'descripcion': 'Resumen de prueba.',
            'diapositivas': ['Inicio', 'Arquitectura', 'Cierre'],
        }), encoding='utf8')
        # Write out of order and mix padded and unpadded Slidev names.
        for name, rgb in [('03.png', (0, 0, 255)), ('1.png', (255, 0, 0)), ('02.png', (0, 255, 0))]:
            png(self.images / name, rgb)

    def run_generator(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), '--imagenes', str(self.images),
                               '--metadatos', str(self.metadata), '--salida', str(self.out),
                               *args], capture_output=True, text=True, timeout=110)

    def test_project_video_and_chapters_use_the_same_slide_order_and_duration(self):
        kdenlive = os.environ.get('TEST_KDENLIVE') or shutil.which('kdenlive')
        if not kdenlive and MAC_KDENLIVE.is_file():
            kdenlive = str(MAC_KDENLIVE)
        self.assertTrue(kdenlive, 'Set TEST_KDENLIVE to run the native render test')
        result = self.run_generator('--kdenlive', kdenlive,
                                    '--url-pdf', 'https://example.com/presentacion.pdf',
                                    '--url-screencast', 'https://youtu.be/demo')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, '')
        self.assertEqual(result.stdout, f'3 diapositivas · 30 s · 1920×1080 a 30 fps · {self.out}\n')
        self.assertEqual((self.out / 'titulo-youtube.txt').read_text(), 'Presentación de prueba\n')
        self.assertEqual((self.out / 'descripcion-youtube.txt').read_text(),
                         'Resumen de prueba.\n\n'
                         'Demo en vídeo: https://youtu.be/demo\n'
                         'Diapositivas en PDF: https://example.com/presentacion.pdf\n\n'
                         'Capítulos\n00:00 Inicio\n00:10 Arquitectura\n00:20 Cierre\n')
        project = (self.out / 'presentacion.kdenlive').read_text()
        playlist = project.split('<playlist id="video1">', 1)[1].split('</playlist>', 1)[0]
        self.assertEqual(re.findall(r'<entry producer="([^"]+)" in="(\d+)" out="(\d+)"', playlist),
                         [(f'slide{i}', '0', '299') for i in range(1, 4)])
        media = re.findall(r'<property name="resource">(media/[^<]+)</property>', project)
        self.assertEqual(media, [f'media/{i:02}.png' for i in range(1, 4)])
        self.assertTrue(all((self.out / path).is_file() for path in media))
        video = self.out / 'presentacion.mp4'
        info = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams',
                                                    '-show_format', '-of', 'json', str(video)]))
        stream, = info['streams']
        self.assertEqual((stream['codec_type'], stream['codec_name'], stream['width'], stream['height'],
                          stream['avg_frame_rate'], stream['nb_frames'], float(info['format']['duration'])),
                         ('video', 'h264', 1920, 1080, '30/1', '900', 30.0))
        frames = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(video), '-vf',
            "select='eq(mod(n,300),0)+eq(mod(n,300),299)',crop=2:2", '-fps_mode', 'passthrough',
            '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
        self.assertEqual(len(frames), 6 * 2 * 2 * 3)
        for i, channel in enumerate((0, 0, 1, 1, 2, 2)):
            pixel = frames[i*12:i*12+3]
            self.assertGreater(pixel[channel], 220)
            self.assertTrue(all(value < 30 for c, value in enumerate(pixel) if c != channel))

    def test_rejects_chapters_below_youtube_minimum_without_creating_output(self):
        result = self.run_generator('--segundos', '9')
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, '')
        self.assertTrue(result.stderr.endswith('generate.py: error: --segundos debe estar entre 10 y 500\n'))
        self.assertFalse(self.out.exists())

    def test_rejects_an_export_when_image_numbers_do_not_match_titles(self):
        (self.images / '02.png').rename(self.images / '05.png')
        result = self.run_generator()
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, '')
        self.assertTrue(result.stderr.endswith('generate.py: error: se esperaban PNG consecutivos del 1 al 3 en --imagenes\n'))
        self.assertFalse(self.out.exists())


if __name__ == '__main__':
    unittest.main()
