# Guía de usuario

Esta guía explica cómo usar la administración de Mailord en una demo local, desde comprobar un alta en una lista hasta revisar el resultado de un envío de prueba. Las acciones se realizan en una instalación ya preparada y autorizada; este sitio del TFM es documentación estática y no abre una sesión ni envía correo.

## Elige qué quieres comprobar

| Objetivo | Cómo empezar | Dónde parar |
| --- | --- | --- |
| Entrar en la administración | Abre Admin en HTTPS, verifica tu identidad y selecciona la tienda correcta (**Store**). | Cuando la cabecera muestre la tienda esperada. Si no aparece, no continúes con otra tienda. |
| Verificar un alta desde una tienda | Usa una dirección ficticia en el formulario de newsletter de una tienda conectada a Core. Busca esa misma dirección en su lista `newsletter` en Admin. | Cuando la fila muestre `subscribed`. El aviso del formulario no basta; tampoco hace falta preparar ni enviar una campaña. |
| Revisar una campaña sin enviar | Guarda un borrador, revisa su contenido y, si está autorizado, prepara los destinatarios. | Después de comprobar los recuentos de preparación. Preparar no envía. |
| Verificar un envío local | En una instalación habilitada para Mailpit, revisa y confirma un envío de prueba con datos sintéticos. | Tras consultar el resultado y cotejarlo con el mensaje capturado en Mailpit. Si no puedes confirmar el resultado, detente sin reenviar. |

## Pasos detallados

1. [Acceso y tiendas](./acceso-y-tiendas.md): distingue los modos de acceso, verifica la sesión y elige una tienda con el permiso adecuado.
2. [Listas, remitentes y bajas](./listas-remitentes-y-bajas.md): comprueba altas, gestiona suscripciones y distingue la baja de una lista de un bloqueo para la tienda.
3. [Campañas y Mailpit](./campanas-y-mailpit.md): pasa del borrador al resultado y resuelve incidencias sin duplicar operaciones.

## Material del TFM

La [guía de evaluación](../guia-de-evaluacion.md) orienta la revisión del proyecto. Los [recorridos de alta](../recorrido-alta.md) y [de campaña](../recorrido-campana.md) separan las comprobaciones observadas; la [hoja de ruta](../hoja-de-ruta.md) distingue esas evidencias del trabajo futuro. La <a href="/mailord-demo/api/" target="_self">referencia de la API</a> es material de consulta, no el panel de administración.
