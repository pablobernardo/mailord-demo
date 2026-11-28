# Guía de desarrollo

Integra una tienda con Mailord sin trasladar al escaparate la lógica de consentimiento, los permisos ni el envío. Esta guía del TFM explica cómo elegir un conector, comprobar la identidad de una tienda y verificar un alta sin enviar correo. La documentación pública es estática: la <a href="/mailord-demo/api/" target="_self">referencia OpenAPI en Swagger</a> sirve para consultar el contrato, no para ejecutar peticiones.

## Qué responsabilidad tiene cada pieza

| Pieza | Responsabilidad | Qué no le corresponde |
| --- | --- | --- |
| **Mail Core** | Es la autoridad sobre la identidad, la pertenencia de recursos a una tienda, las suscripciones, las supresiones y la elegibilidad de envío. Expone estas operaciones por HTTP. | No deduce permisos del dominio del escaparate ni de un identificador enviado por el cliente. |
| **Store** | Es la unidad de aislamiento en Core: agrupa las listas, campañas y reglas de exclusión de una tienda. El backend de esa tienda recoge la intención de alta y llama a Core en su propio ámbito. | Una `key`, un ID de lista o una cabecera `Host` no acreditan acceso. El escaparate tampoco decide si un contacto puede recibir una campaña. |
| **Conector** | Es un cliente ligero del contrato HTTP. Envía la credencial apropiada en las operaciones protegidas, interpreta las respuestas y presenta errores sin exponer datos sensibles. Algunos conectores también ofrecen adaptadores para acciones públicas. | No lee la base de datos de Core, no sustituye su autorización y no implementa necesariamente todas las operaciones que aparecen en Swagger. |

La integración de alta sigue el recorrido **formulario → backend de la tienda → conector → API de Mail Core**. El navegador habla con el backend de la tienda. Las acciones que parten de un enlace de correo siguen otro recorrido: **visita → adaptador público de la tienda → API de Mail Core**. En este segundo recorrido la autoridad es el token de la acción, no una credencial de tienda ni una sesión de operador.

## Qué conector elegir

| Capacidad | PHP | TypeScript |
| --- | --- | --- |
| Identidad de tienda | Consulta la Store de la credencial configurada. | Consulta la Store de la credencial configurada. |
| Alta en una lista | Ofrece `subscribeToList` para un alta acotada; no es un cliente general de recursos. | No ofrece operaciones de listas ni de suscripción. |
| Sesión humana | No implementa la sesión de operador. | Ofrece inicio de sesión JSON, consulta de identidad, renovación explícita y cierre. No implementa el flujo de cookies del navegador. |
| Acciones públicas | Ofrece clientes y adaptadores para baja, apertura estimada y clic. El alojamiento y el montaje de las rutas son explícitos. | No implementa clientes de acciones públicas ni rutas para el dominio de la tienda. |

Elige PHP si el backend va a usar el alta de lista o necesita esos adaptadores. Elige TypeScript si solo necesitas identificar la Store o consumir el flujo JSON de un cliente humano de confianza. Que Core exponga una operación no significa que el paquete elegido la incluya: en el ejemplo, el descubrimiento de listas y la consulta de elegibilidad son llamadas al contrato de Core, no métodos que se atribuyan a ambos conectores.

## Ruta de lectura

1. [Identidad y ámbito de tienda](identidad-y-ambito.md): separa las credenciales y comprueba qué Store y qué lista va a usar el backend.
2. [Alta por contrato](alta-por-contrato.md): revisa una petición ficticia, sus resultados observables y los controles de aislamiento.
3. [Consentimiento, seguimiento y verificación](consentimiento-y-verificacion.md): respeta la baja y distingue lo que demuestra una prueba de lo que aún no se ha verificado.

Para ver cómo encajan estas piezas en el TFM, consulta la [arquitectura](../arquitectura.md) y el [modelo de dominio](../modelo-de-dominio.md).
