# Mailord · Escaparate del TFM

Este repositorio prepara el sitio público de presentación de Mailord. El código
y la evidencia técnica privada permanecen en el repositorio de origen.

La URL prevista, cuando se active GitHub Pages, es
[https://pablobernardo.github.io/mailord-demo/](https://pablobernardo.github.io/mailord-demo/).
El candidato local de `site/` reúne la documentación del TFM, una referencia
OpenAPI de solo lectura y la presentación de la defensa en PDF. No está desplegado y
no ejecuta el sistema Mailord.

## Revisar el candidato

Desde la raíz del repositorio, con Python 3 y rsync:

```sh
preview="$(mktemp -d)"
mkdir "$preview/mailord-demo"
rsync -a --exclude='.DS_Store' site/ "$preview/mailord-demo/"
python3 -m http.server 8080 --bind 127.0.0.1 --directory "$preview"
```

Abre [la portada local](http://127.0.0.1:8080/mailord-demo/) y empieza por la
[guía de evaluación](http://127.0.0.1:8080/mailord-demo/docs/guia-de-evaluacion.html).
Desde allí puedes consultar los recorridos de alta y campaña local y el roadmap.
La [guía de usuario](http://127.0.0.1:8080/mailord-demo/docs/user-guide/) cubre
Admin, suscripciones, bajas y campañas. La [guía de desarrollo](http://127.0.0.1:8080/mailord-demo/docs/developer-guide/)
explica cómo integrar una tienda y comprobar el contrato. El menú permite
volver a Inicio o pasar a otra sección desde un enlace directo. Dentro de
Documentación, **Buscar** encuentra texto en las guías y recorridos sin enviar
consultas fuera del navegador.
Prueba también el [acceso directo a la arquitectura](http://127.0.0.1:8080/mailord-demo/docs/arquitectura.html)
y a la [presentación en PDF](http://127.0.0.1:8080/mailord-demo/slides/presentacion.pdf).

Si ya tenías una previsualización en marcha, sigue sirviendo su propia
instantánea. Detén ese servidor antes de repetir los comandos, o usa otro
puerto libre y cámbialo también en la URL.

El [procedimiento de preparación y revisión](docs/publication.md) explica
cómo actualizar los artefactos y qué revisar antes de publicar.

El profesor recibe por un canal privado la invitación al repositorio original,
su enlace directo y la revisión exacta que debe evaluar.
