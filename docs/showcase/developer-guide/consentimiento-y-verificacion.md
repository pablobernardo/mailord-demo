# Consentimiento, seguimiento y verificación

Un alta, una decisión de envío y una observación de seguimiento responden a preguntas distintas. Conserva esa separación en la interfaz de la tienda y al redactar las conclusiones de una prueba.

## Del alta a la elegibilidad

- **Alta en una lista.** Registra que el contacto está suscrito a esa lista. El formulario debe recoger una acción explícita; un clic de seguimiento o una carga de imagen no constituyen una solicitud de alta.
- **Baja y supresión.** Una baja de tienda impide el envío al contacto en esa Store, no solo en la lista del mensaje. No afecta a otra Store. Una nueva solicitud de alta por el conector no levanta la supresión ni equivale a una reautorización; esta es una acción distinta de Core que requiere permisos y confirmación explícita.
- **Elegibilidad.** Core combina el estado de suscripción y las supresiones aplicables al decidir si se puede enviar. Una respuesta positiva a esa consulta no confirma una campaña, no pone un mensaje en cola y no acredita ninguna entrega.

El adaptador público de baja de PHP presenta una confirmación: `GET` muestra el formulario y `HEAD` no devuelve cuerpo; ninguno cambia el estado ni llama a Core. Solo un `POST` confirmado remite el token del cuerpo a Core. Así, una vista previa que se limita a abrir el enlace no ejecuta la baja. El token acredita la acción sobre el contacto y la Store asociados; los parámetros de consulta, `Host` y las cookies de la visita no amplían ese ámbito.

## Qué significa cada señal de seguimiento

| Señal | Qué registra | Qué no permite concluir |
| --- | --- | --- |
| **Apertura estimada** | La carga del píxel puede registrar la primera observación para el mensaje. `HEAD` no registra y las repeticiones no cambian la primera marca temporal. | Que una persona haya leído el correo. Un proxy puede cargar la imagen o bloquearla. |
| **Clic** | El adaptador registra la observación a través de Core antes de devolver el `302` hacia el destino HTTPS almacenado. No toma el destino de la consulta ni lo visita por su cuenta. | Que una persona haya hecho clic o llegado al destino. Un escáner puede seguir el enlace y las repeticiones pueden aumentar el total. |
| **Aceptación SMTP** | El servidor SMTP de la prueba aceptó el mensaje; en el recorrido local se puede observar en Mailpit. | Que un proveedor externo lo haya entregado a un buzón real, que haya llegado a la bandeja de entrada o que alguien lo haya leído. |

La preparación de enlaces y píxeles en Core y el montaje de adaptadores públicos de PHP son decisiones separadas. El montaje no acredita conectividad ni activa por sí solo el seguimiento, el alta persistente o la baja. Si el alojamiento habilita una ruta pública, ha de preservar sus cabeceras de privacidad, impedir el caché de las respuestas, aplicar límites de entrada y usar HTTPS. No reenvíes credenciales o cookies de visita a Core, no registres tokens de acción ni direcciones de destinatarios y no acumules IP o agentes de usuario sin necesidad. Una respuesta perdida puede ocultar un registro ya persistido: no añadas reintentos automáticos a estas acciones.

## Cómo verificar la integración sin confundir niveles de prueba

| Nivel | Qué observar | Límite de la evidencia |
| --- | --- | --- |
| **Conector con un doble HTTP** | Método, ruta, cuerpo y autenticación correctos; rechazo de respuestas inválidas; errores sin datos sensibles y ausencia de reintentos automáticos. En las acciones públicas, comprueba la ausencia de credenciales. | Comprueba cómo se comporta el cliente ante las respuestas simuladas, no qué persiste Core. |
| **Core aislado con dos tiendas ficticias** | Contrasta el [alta por contrato](alta-por-contrato.md) con una lectura posterior; incluye una lista ajena y comprueba que queda intacta. Tras una baja confirmada, consulta la elegibilidad del contacto en su Store y comprueba que la otra Store no cambia. | Comprueba persistencia, consentimiento y aislamiento en el entorno ensayado. No presupone que un escaparate desplegado use ese Core ni que se haya enviado correo. |
| **Ruta pública y Core real en un ensayo aislado** | Con contenido sintético preparado sin enviar correo, compara las observaciones antes y después de la petición. Para aperturas, comprueba que `HEAD` no registra y que la primera marca se conserva; para clics, inspecciona el `302` sin seguirlo y contrasta el recuento en Core. | Las pruebas aisladas documentadas para apertura y clic observaron el paso por PHP y la lectura en Core. No contactaron SMTP ni comprobaron producción o lectura humana. |
| **Aceptación de un mensaje de prueba** | En otro recorrido, observa la confirmación de la campaña y su mensaje en el receptor SMTP local, sin usar destinatarios reales. | Acredita aceptación local en la prueba; no equivale a entrega final ni cubre por sí sola las rutas públicas o un piloto completo. |

Al documentar cada prueba, indica el entorno, si usaste un doble o Core real y qué cambió o permaneció intacto. El [recorrido de campaña en Mailpit](../recorrido-campana.md) recoge la evidencia de envío local del TFM; la [hoja de ruta](../hoja-de-ruta.md) distingue lo demostrado de lo pendiente para un piloto. Vuelve a la [guía de desarrollo](index.md) para elegir conector o revisar los límites de cada modo de integración.
