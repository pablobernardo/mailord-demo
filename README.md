# Mailord · Escaparate del TFM

El escaparate reúne la documentación del TFM, la referencia OpenAPI de solo
lectura y la presentación de la defensa en PDF. No ejecuta Mailord ni requiere
acceso a su repositorio privado.

## Revisar en GitHub Pages

Con Pages desplegado, abre el [escaparate público](https://pablobernardo.github.io/mailord-demo/).
No necesitas instalar nada ni iniciar sesión. Si la URL aún devuelve 404,
puedes seguir los pasos de revisión local.

| Para revisar | Abre |
| --- | --- |
| Por dónde empezar y qué flujos están verificados | [Guía de evaluación](https://pablobernardo.github.io/mailord-demo/docs/guia-de-evaluacion.html) |
| Arquitectura y guías de usuario y desarrollo | [Documentación](https://pablobernardo.github.io/mailord-demo/docs/) |
| Contrato HTTP, sin ejecutar operaciones | [Referencia OpenAPI](https://pablobernardo.github.io/mailord-demo/api/) |
| Diapositivas de la defensa | [Presentación en PDF](https://pablobernardo.github.io/mailord-demo/slides/) |
| Vídeo introductorio al TFM | [Vídeo en YouTube](https://pablobernardo.github.io/mailord-demo/video/) |

## Revisar en local

Necesitas Git, Python 3 y `rsync`. Si aún no tienes una copia del historial
público, clónalo en una carpeta nueva:

```sh
git clone https://github.com/pablobernardo/mailord-demo.git mailord-demo-public
cd mailord-demo-public
```

Desde la raíz de esa copia, ejecuta:

```sh
preview="$(mktemp -d)"
mkdir "$preview/mailord-demo"
rsync -a --exclude='.DS_Store' site/ "$preview/mailord-demo/"
python3 -m http.server 8080 --bind 127.0.0.1 --directory "$preview"
```

Abre [http://127.0.0.1:8080/mailord-demo/](http://127.0.0.1:8080/mailord-demo/).
El prefijo `/mailord-demo/` reproduce la ruta de Pages. No abras `index.html`
como archivo: el buscador y Swagger cargan recursos por HTTP. Si cambias
`site/`, detén el servidor con Ctrl+C y repite el bloque para servir la nueva
copia. Si el puerto 8080 está ocupado, cambia el puerto en el comando y en la URL.

## Publicación y acceso al código

GitHub Pages sirve solo `site/`. Quien mantenga el escaparate puede seguir el
[procedimiento de publicación](docs/publication.md) para revisar los cambios y
lanzar el despliegue manual desde `main`.

La portada incluye un acceso al repositorio original. Para abrirlo se necesita
una cuenta de GitHub con permiso. La invitación y la revisión exacta que debe
evaluar el profesor se comparten por separado.
