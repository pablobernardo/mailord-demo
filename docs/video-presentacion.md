# Generar el vídeo de la presentación

El generador usa **una imagen por diapositiva exportada de Slidev**, no el PDF.
Trabaja con una copia revisada del deck fuera del escaparate. No copies aquí
sus fuentes privadas, notas o recursos no aprobados. El generador solo lee
los PNG y los metadatos que le indiques. No instala dependencias ni publica.

## 1. Exporta y revisa las diapositivas

Desde el directorio de la copia revisada, usa el Slidev de esa copia con
`playwright-chromium` instalado y un Chromium compatible. Conserva la variable
`TRABAJO` para la segunda orden.

```sh
TRABAJO=$(mktemp -d "${TMPDIR:-/tmp}/mailord-video.XXXXXX")
./node_modules/.bin/slidev export slides.md --format png --with-clicks false \
  --scale 2 --output "$TRABAJO/diapositivas"
```

Comprueba las imágenes antes de generar el vídeo. La carpeta debe contener
solo PNG de diapositivas consecutivos (`1.png`, `2.png`… también admite ceros
iniciales). No se aceptan nombres que representen pasos de clic como `02-1.png`.

## 2. Prepara los metadatos y genera el montaje

Define `FICHA` con la ruta absoluta a un archivo JSON UTF-8 fuera del
repositorio, con un título por imagen en el mismo orden:

```json
{
  "titulo": "Mailord — Presentación del TFM",
  "descripcion": "Presentación del diseño y del laboratorio local de Mailord.",
  "diapositivas": ["Introducción", "Arquitectura", "Conclusiones"]
}
```

Desde la raíz de `mailord-demo`, con Python 3.10+, FFmpeg y Kdenlive con el
comando `--render` (verificado en macOS con Kdenlive 26.08.3):

```sh
python3 tools/video/generate.py \
  --imagenes "$TRABAJO/diapositivas" \
  --metadatos "$FICHA" \
  --salida "$TRABAJO/montaje"
```

La salida debe ser una carpeta nueva fuera del repositorio. El generador
produce `presentacion.mp4` (1920 × 1080 a 30 fps, sin audio),
`presentacion.kdenlive`, `media/`, `titulo-youtube.txt` y
`descripcion-youtube.txt`. Conserva `media/` junto al proyecto de Kdenlive:
contiene los clips de imagen, cada uno editable de forma independiente, y el
proyecto tiene una pista vacía para locución. Si las imágenes no son 16:9,
se ajustan sin deformarlas y se rellenan los bordes en negro.

El vídeo y los capítulos comparten un intervalo de **10 segundos** por defecto.
Puedes aumentarlo con `--segundos`. Se exigen tres diapositivas como mínimo y
las marcas empiezan en `00:00`, según los [requisitos de capítulos de YouTube][yt].
Si ajustas el montaje a mano en Kdenlive, vuelve a revisar las marcas antes de
publicar. Pasa `--url-screencast` y `--url-pdf` cuando tengas los enlaces
reales; si los omites, la descripción deja marcadores para rellenarlos.

Para verificar el generador con tres diapositivas ficticias y un render nativo
se necesita también `ffprobe`:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools/video -v
```

[yt]: https://support.google.com/youtube/answer/9884579?hl=es
