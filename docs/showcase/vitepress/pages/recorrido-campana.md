# Campaña confirmada en Mailpit

**Objetivo:** ver la diferencia entre preparar destinatarios, confirmar un envío y observar la captura en el receptor local.

## Qué observar

1. Abre el borrador de la tienda autorizada y prepara destinatarios. Comprueba el recuento y las exclusiones. **Preparar no envía correo.**
2. Si el entorno está autorizado para el ensayo de Mailpit, revisa la tienda, el remitente y el destino. El ensayo requiere el rol autorizado, entre **1 y 5 destinatarios sintéticos preparados** y confirmación explícita. Si no aparece el control, revisa permisos y modo de instalación; no lo fuerces.
3. Confirma una vez. Consulta el resultado y comprueba si el mensaje correspondiente aparece en el Mailpit del entorno. Si el resultado es incierto, vuelve a consultar el resultado sin reenviar.

## Qué demuestra y qué no

En una ejecución local nueva de **RetroByte**, se vio el alta en Admin, Mailpit permaneció vacío durante la preparación y apareció **un mensaje coincidente** tras la confirmación. Un ensayo aislado distinto también observó procesamiento en segundo plano y métricas locales. No se deben sumar ambas pruebas como si fueran una sola ejecución.

Una captura en Mailpit **no demuestra entrega en un buzón externo**. Tampoco verifica el mismo recorrido en las otras dos tiendas, en instalaciones anteriores ni en producción. Consulta el [roadmap](./hoja-de-ruta.md) para los requisitos del piloto.
