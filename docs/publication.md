# Preparar una versión pública del TFM

El repositorio público recibe **solo artefactos aprobados**. No incorpora el
árbol del repositorio privado ni obtiene acceso a él mediante credenciales.
Repetir la exportación prepara un candidato local; no lo publica.

Para producir un vídeo sin publicar el deck web, usa la receta de
[vídeo de la presentación](video-presentacion.md).

## 1. Fija la versión y prepara las salidas

Desde una copia de trabajo del repositorio privado, registra localmente la
referencia exacta de la entrega con `git rev-parse HEAD`. Si necesitas ajustes
de publicación, hazlos en una copia o worktree temporal de esa revisión;
no en la rama de trabajo. Registra también esos ajustes y las versiones de
las herramientas para poder repetir la exportación.

| Salida | Fuente y preparación | Destino en el candidato |
| --- | --- | --- |
| Documentación | Adapta solo las fuentes públicas y reconstruye con Node 24 y el lockfile del escaparate. Usa la receta de abajo para mantener el buscador local. | `docs/`, desde el `dist/` temporal de VitePress |
| Referencia API | Desde `docs/api/openapi.yaml`, prepara una copia pública con rutas, esquemas y requisitos de autenticación intactos, textos abreviados y sin ejemplos de origen. Valida el contrato localmente. Configura Swagger UI con versión fijada, `./openapi.yaml`, `supportedSubmitMethods: []`, sin validador remoto ni opciones por URL. El navegador solo debe solicitar el archivo local mediante GET y sin credenciales. | `api/`, con su propio `index.html` y `openapi.yaml` |
| Presentación en PDF | Desde una copia temporal del deck fijado, retira las notas y las referencias privadas. Exporta con Slidev y recursos locales; revisa páginas, diagramas, tipografías y vínculos. No copies el runtime, el modo presentador ni el build de Slidev. | `slides/presentacion.pdf` |

El candidato de `site/` distribuye VitePress 2.0.0-alpha.20 y Swagger UI
5.18.2. El PDF de 13 diapositivas se exportó con Slidev 53.0.0 desde el corte
revisado de Mailord. Slidev se usó como herramienta,
no como runtime del sitio. Conserva el registro detallado de exportación
fuera del árbol público.
Las fuentes del escaparate viven en `docs/showcase/`: `user-guide/`,
`developer-guide/` y `vitepress/pages/`. Las dos guías se adaptaron del
corte revisado de Mailord. Las ocho
páginas generales y sus dos diagramas se recuperaron de la exportación
pública revisada, no del árbol privado. Al sincronizar otro corte, adapta
solo el contenido aprobado y conserva sus rutas y anclas públicas.
Los [hitos verificados](showcase/vitepress/pages/hitos-verificados.md) se
adaptaron en el último corte documental, sin incorporar
las estimaciones históricas ni las notas de grabación de origen.

La configuración pública de VitePress está en
[`docs/showcase/vitepress/.vitepress/config.ts`](showcase/vitepress/.vitepress/config.ts).
Fija la base `/mailord-demo/docs/`, el tema oscuro y el buscador local en
español. El índice se genera durante el build a partir de esas páginas; no
incluye Swagger, Slidev ni la portada. No requiere Algolia ni un servicio
de búsqueda. El tema reutiliza `Layout.vue` y `navigation.json` de
`docs/showcase/`. Mantén `target="_self"` al enlazar desde VitePress a otra
sección para que cargue el documento real, no solo cambie la URL.

Al actualizar la guía de evaluación, registra por separado lo observado en el
alta, el ensayo local y el piloto de producción. En el roadmap distingue las
propuestas de los requisitos acordados; no publiques estimaciones como fechas.

## 2. Reconstruye la documentación y su índice local

Desde la raíz del escaparate, con Node 24, npm, Python 3 y rsync. No se
necesita acceso al repositorio privado para reconstruir el corte actual.

```sh
set -eu
test "$(node -p 'process.versions.node.split(".")[0]')" = 24
work=$(mktemp -d)
build="$work/showcase/vitepress"
preview="$work/preview/mailord-demo"
mkdir -p "$build" "$preview/docs" "$work/npm-home" "$work/npm-cache"
touch "$work/npm-user-config" "$work/npm-global-config"

rsync -a --exclude='node_modules/' --exclude='.vitepress/cache/' \
  --exclude='.vitepress/dist/' docs/showcase/vitepress/ "$build/"
cp docs/showcase/Layout.vue docs/showcase/navigation.json docs/showcase/footer.html "$work/showcase/"
cp -R docs/showcase/user-guide docs/showcase/developer-guide "$build/pages/"

(
  cd "$build"
  npm_clean() {
    env -i PATH="$PATH" HOME="$work/npm-home" npm \
      --userconfig="$work/npm-user-config" --globalconfig="$work/npm-global-config" \
      --cache="$work/npm-cache" --registry=https://registry.npmjs.org/ "$@"
  }
  npm_clean ci --ignore-scripts --no-audit --no-fund
  npm_clean run build
)

rsync -a --exclude='.DS_Store' --exclude='/docs/' site/ "$preview/"
rsync -a "$build/.vitepress/dist/" "$preview/docs/"
python3 docs/showcase/vitepress/tests/preview.py "$preview"
node "$build/tests/search-index.mjs" "$preview/docs"
python3 docs/showcase/vitepress/tests/check-static-diagrams.py "$preview"
python3 -m http.server 8080 --bind 127.0.0.1 --directory "$work/preview"
```

Abre [la documentación](http://127.0.0.1:8080/mailord-demo/docs/), pulsa
**Buscar** y prueba `evidencia local de alcance limitado` y
`verifica la sesión y selecciona la tienda`. Comprueba que los resultados
abren sus apartados exactos, que el diálogo se puede usar con teclado y en
móvil, y que no hay peticiones externas. Para comparar una reconstrucción sin
cambios de contenido con la versión anterior, añade `--original site` a
`preview.py`. Para verificar únicamente la migración del renderizador
Mermaid a SVG frente al candidato anterior, usa `--original site
--static-diagrams` antes de sustituirlo.

Los dos diagramas de VitePress se sirven como SVG locales con texto
alternativo; sus definiciones `.mmd` se conservan en
[`diagrams/`](showcase/vitepress/diagrams/) y en un desplegable de cada página.
Para regenerarlos, renderiza esas definiciones fuera del repositorio con
Mermaid 12.2.0, modo clásico, `htmlLabels: false`, Arial e IDs deterministas.
Exporta solo formas, texto SVG y marcadores locales, sin scripts, HTML
embebido ni referencias externas. En el modelo de dominio, desplaza la
etiqueta «tiene» 24 unidades hacia arriba para separarla de «recibe».
Comprueba todas las etiquetas, el contraste y el desplazamiento en móvil.
No vuelvas a instalar Mermaid en el proyecto de VitePress para este paso.

Incorpora solo el `docs/` revisado del candidato, sustituyendo la salida
anterior para evitar que queden paquetes con nombres antiguos. Versiona
`site/` (incluidos el índice de búsqueda y sus paquetes generados) y las
fuentes con sus lockfiles. No versiones dependencias instaladas, cachés,
salidas intermedias ni copias de previsualización. Los nombres hash de
algunos paquetes pueden cambiar entre compilaciones aun con las mismas
fuentes. Sustituye `docs/` completo y valida las rutas, el contenido y el
índice, en vez de mezclar archivos de dos builds.

## 3. Previsualiza el candidato fuera del repositorio

Desde la raíz de `mailord-demo`, con Python 3:

```sh
preview="$(mktemp -d)"
mkdir "$preview/mailord-demo"
rsync -a --exclude='.DS_Store' site/ "$preview/mailord-demo/"
python3 -m http.server 8080 --bind 127.0.0.1 --directory "$preview"
```

Abre [http://127.0.0.1:8080/mailord-demo/](http://127.0.0.1:8080/mailord-demo/).
Para probar una actualización, sustituye las salidas seleccionadas **solo en
esa copia temporal**. Después de reunir las tres salidas estáticas, aplica la
portada, la cabecera y el pie común a Inicio y API, sin tocar los bundles ni sus
contratos. VitePress incorpora la misma navegación y el mismo pie durante su build.

```sh
python3 docs/showcase/compose.py "$preview/mailord-demo"
python3 docs/showcase/vitepress/tests/check-pdf-first.py "$preview/mailord-demo"
```

Incorpora después únicamente los archivos que hayan pasado estas comprobaciones:

- Abre la portada, las secciones, páginas interiores y recursos estáticos
  bajo `/mailord-demo/`. Comprueba enlaces directos en las dos guías y la
  presentación. Verifica que el menú móvil se abre con Intro y se cierra con
  Escape, y que el logo carga la portada real, no solo cambia la URL.
- Revisa el candidato servido, incluidos ejemplos, los archivos OpenAPI,
  mapas de código fuente y recursos no enlazados. No incluyas credenciales,
  datos reales, URLs internas, notas del ponente ni archivos inesperados.
- Abre una operación GET y una POST en Swagger: no debe haber controles para
  ejecutarlas ni para introducir credenciales. Comprueba que el único acceso
  al esquema es local. Abre `slides/` y verifica que redirige al PDF y que sus
  diagramas de las páginas 6 y 9 se mantienen. No se debe servir el runtime
  antiguo ni ningún recurso de `slides/assets/`.
- Comprueba que `video/` abre el vídeo de YouTube y que la portada no conecta
  con YouTube hasta pulsar «Reproducir». Para sustituir el vídeo, cambia el
  destino de la redirección y del enlace de respaldo en `site/video/index.html`
  a la misma URL corta de YouTube (`https://youtu.be/…`). El reproductor de la
  portada obtiene el identificador de ese enlace. Revisa el vídeo antes de
  compartirlo: un vídeo oculto en YouTube no es privado.
- Describe el alcance de las pruebas con precisión. Una evidencia aislada no
  prueba el recorrido completo de extremo a extremo.

## 4. Separa la publicación del acceso privado

Solo cuando se autorice publicar:

1. Verifica que el candidato revisado está en `main` de `mailord-demo`. En
   **Settings → Pages**, la fuente de publicación debe ser **GitHub Actions**.
2. En **Actions → Desplegar escaparate en GitHub Pages**, pulsa **Run workflow**
   y elige `main`. El [workflow](../.github/workflows/pages.yml) empaqueta solo
   `site/`, sin Jekyll, sin reconstruir los artefactos y sin acceder al
   repositorio privado. Un push por sí solo no lanza el despliegue.
3. Confirma que el despliegue finaliza y verifica la portada, las guías, la
   referencia OpenAPI y el PDF bajo
   [la URL pública](https://pablobernardo.github.io/mailord-demo/) en una
   ventana sin sesión. Repite las comprobaciones de recursos de la sección
   anterior.

No uses para la primera publicación un historial que incluya el bundle web
anterior de Slidev. Borrarlo del árbol final no lo elimina de los commits
anteriores. Inspecciona el historial exacto que se subiría y prepara un
historial público limpio solo con autorización separada.

El botón de la portada puede mostrar la dirección del repositorio original;
no concede acceso. Invita al profesor con permiso de lectura y envíale la
revisión exacta (SHA o etiqueta) por un canal privado. No publiques invitaciones,
credenciales ni material privado. Si se automatiza la exportación, el build que
lea material privado debe ejecutarse fuera de este repositorio y su salida
debe revisarse antes de incorporarla.

El icono de GitHub de la portada procede de [Bootstrap Icons 1.13.1](https://github.com/twbs/icons/blob/v1.13.1/icons/github.svg).
Su [aviso MIT](../site/licenses/bootstrap-icons-mit.txt) se distribuye en `site/licenses/`.

### Verifica los avisos de redistribución

Comprueba los avisos contra los **archivos distribuidos**, no solo contra
los paquetes de primer nivel. Conserva los textos originales y registra
la versión o revisión que identifica cada paquete.

| Salida | Qué revisar antes de publicar |
| --- | --- |
| VitePress | [Inventario de terceros](../site/licenses/vitepress-third-party.txt) y [OFL de Inter 4.1](../site/licenses/inter-ofl.txt). El inventario recoge los 12 pares de paquete y versión detectados por Vite. Los SVG sustituyen a Mermaid, elkjs y Cytoscape en la documentación; esta comprobación no se aplica a Slidev. |
| Swagger UI | El [aviso exacto del bundle](../site/api/swagger-ui-bundle.js.LICENSE.txt) se coloca junto al JavaScript, además de los textos Apache y NOTICE del proyecto. El tarball npm 5.18.2 omite el aviso contiguo; se recuperó con una compilación que produjo el mismo JavaScript byte a byte. No se utilizó el mapa de fuentes como inventario ni se publicó. |
| PDF y marca | El PDF usa solo familias con OFL: Plus Jakarta Sans, JetBrains Mono, Noto Sans Symbols, Noto Sans Symbols 2, Noto Sans Math y Noto Emoji. Conserva los avisos [Plus Jakarta Sans OFL](../site/licenses/plus-jakarta-sans-ofl.txt) y [JetBrains Mono OFL](../site/licenses/jetbrains-mono-ofl.txt) para los dos WOFF2 que el sitio distribuye por separado. Slidev y Mermaid no forman parte del candidato estático. |

Para repetir el inventario de VitePress, utiliza la instalación pública
bloqueada del paso 2. En una **copia temporal separada**, activa
`vite.build.license: true` en `.vitepress/config.ts` y ejecuta `npm run build`
con la misma instalación y configuración aislada. Usa `.vitepress/dist/.vite/license.md`
como evidencia: contrasta sus entradas y avisos complementarios con los
textos de los paquetes instalados. No copies esta compilación de auditoría a
`site/docs/`. Desde la raíz del repositorio, valida los avisos ya incorporados:

```sh
python3 docs/showcase/vitepress/tests/check-notices.py \
  "$audit_build/.vitepress/dist/.vite/license.md" "$audit_build"
```

Aquí `audit_build` es la raíz pública temporal que contiene el lockfile y
`node_modules`. Para probar una copia temporal antes de incorporarla,
añade `--site "$preview"`. Si cambias el lockfile o las fuentes, regenera el inventario,
revisa las nuevas obligaciones y actualiza las comprobaciones. En la vista
bajo `/mailord-demo/`, confirma que cada aviso publicado abre y que las
salidas siguen funcionando.

Si actualizas Swagger UI, conserva el `*.LICENSE.txt` que acompañe al
bundle exacto. Si el paquete lo omite, no copies un aviso genérico con ese
nombre. Reconstruye en temporal desde la versión fijada y acepta el aviso
solo después de comparar el JavaScript reconstruido con el distribuido.

El aviso actual procede de `swagger-api/swagger-ui` en la revisión
`3c7e281d97fd3e70b25f7ff4a001eabd56e375d7` (`v5.18.2`), con su
`package-lock.json`, Node 20.3.0, npm 9.6.7 y `npm ci --ignore-scripts`.
Se usó `webpack/bundle` en producción y los metadatos incluidos en el
bundle oficial: `GIT_COMMIT=g1dd1f7cc`, `GIT_DIRTY=true` y
`BUILD_TIME=Thu, 07 Nov 2024 14:01:17 GMT`. La comprobación de los dos
archivos disponibles para esta entrega es:

```sh
shasum -a 256 -c <<'CHECKSUMS'
c50b94bbc4f02394326fb7aed1f4fb693b3677f4b3d3344e0d6131808cbf281f  site/api/swagger-ui-bundle.js
435a28fe998b16bee418da42395154da888c10eb5a1b564d0c3492d7e2f2030e  site/api/swagger-ui-bundle.js.LICENSE.txt
CHECKSUMS
```

## Vídeo de presentación

El vídeo se puede abrir desde `video/` o reproducir en la portada; el PDF se
mantiene independiente en `slides/`. Antes de sustituir el vídeo, verifica que
pueda abrirse sin iniciar sesión y revisa la grabación y sus capítulos para
excluir notas del ponente y material privado.
