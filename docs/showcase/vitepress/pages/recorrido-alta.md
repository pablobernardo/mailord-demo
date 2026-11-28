# Alta en una tienda

**Objetivo:** comprobar que una suscripción de prueba queda registrada en la lista de la tienda adecuada, sin enviar correo.

## Qué observar

1. En una demo local con alta real habilitada, abre el formulario de una tienda de prueba y registra una dirección ficticia.
2. En Admin, entra con una sesión HTTPS de confianza, selecciona esa misma tienda y comprueba que la suscripción aparece en su lista de boletín.
3. Detente cuando la suscripción sea visible. No necesitas preparar una campaña ni enviar un correo. Si no la ves, comprueba primero la tienda y la lista seleccionadas.

## Qué demuestra y qué no

En una prueba aislada, **una dirección ficticia por cada una de tres tiendas** apareció en su lista correspondiente. Seis consultas cruzadas no encontraron esas suscripciones desde otra tienda y Mailpit quedó vacío.

No demuestra un envío, entrega externa ni que se haya recorrido una campaña completa en las tres tiendas. El [ensayo de Mailpit](./recorrido-campana.md) tiene evidencia separada.
