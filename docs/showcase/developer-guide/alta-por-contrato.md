# Alta por contrato

Este ejemplo describe una interacción HTTP ficticia para revisar el contrato, no un programa ni una llamada a un servicio. Se basa en la <a href="/mailord-demo/api/" target="_self">referencia OpenAPI en Swagger</a>. No requiere un host ni una credencial de muestra y no genera correo.

## Datos de partida

Supón que `GET /api/v1/store` devuelve la `key` esperada `libreria-ejemplo` y que `GET /api/v1/lists` devuelve la lista `boletin` con `id` `42` para esa misma Store. La lista `84` pertenece a una segunda tienda ficticia. El contacto `lectora@example.test` usa un dominio reservado para pruebas. Para obtener el resultado inicial, no debe existir aún una suscripción para ese contacto en la lista `42`.

## Petición ilustrativa

El backend ha recogido una solicitud explícita de alta y ha comprobado la [identidad y el ámbito de tienda](identidad-y-ambito.md). Usa la operación `subscribeContactToList`, con `StoreBearerAuth` de `libreria-ejemplo` y `Content-Type: application/json`. El ID pertenece a la ruta; el cuerpo solo lleva el correo. La cabecera de autorización se omite deliberadamente en la ilustración.

```text
POST /api/v1/lists/42/subscriptions
Content-Type: application/json

{"email":"lectora@example.test"}
```

Core valida el correo y aplica el ámbito de Store. En el escenario inicial, la respuesta esperada es `201` con `email: lectora@example.test` y `status: subscribed`. Si el contacto ya está suscrito en esa lista, la misma operación devuelve `200` con el estado de suscripción, sin crear otra. En PHP, `subscribeToList` distingue ambos éxitos con `created` (`true` para `201`; `false` para `200`): ese campo pertenece al resultado del conector, no al JSON de Core.

## Resultados que conviene contrastar

Cada variante de rechazo cambia una sola condición respecto a una petición válida. Usa el contrato HTTP para interpretar el resultado; no basta con un mensaje positivo en el formulario.

| Caso | Resultado esperado en Core | Qué verificar antes de darlo por bueno |
| --- | --- | --- |
| Primer alta válida en la lista `42` | `201`, `status: subscribed` | La suscripción aparece en esa lista; el alta no prepara ni envía correo. |
| Segunda solicitud con el contacto ya suscrito | `200`, `status: subscribed` | Sigue habiendo una sola suscripción en esa lista. No es una reactivación. |
| Sin credencial de Store válida, incluido un JWT humano en su lugar | `401` | No se crea una suscripción. |
| Lista `84` con una credencial válida de `libreria-ejemplo` | `404`, como para una lista inexistente | No se revela que la lista pertenezca a otra Store ni se modifica la otra tienda. |
| Lista propia y correo inválido, por ejemplo `no-es-correo` | `422` | Se rechaza la entrada sin crear una suscripción. |

Comprueba la persistencia desde el ámbito autorizado: `POST /api/v1/lists/42/subscriptions/status` consulta el estado con el mismo correo en JSON y la misma credencial. Para el control de aislamiento, compara el estado de partida y el final de la lista ajena con la credencial independiente de su propia tienda, nunca con la de `libreria-ejemplo`. Si el entorno permite consultar la lista de suscripciones con un operador autorizado, contrasta también que no haya duplicados.

No deduzcas de `status: subscribed` que se pueda enviar. `POST /api/v1/lists/42/can-send` acepta el mismo correo y devuelve `can_send`; una decisión negativa puede indicar `not_subscribed` o `suppressed`. Para el caso con una suscripción activa y una supresión aplicable, espera `can_send: false` y `reason: suppressed`. Es una consulta de elegibilidad, no un ensayo de entrega.

El escaparate de demostración puede aceptar el formulario con un adaptador simulado sin guardar nada. Solo el modo conectado y la comprobación posterior en Core aportan evidencia de persistencia. Consulta el [recorrido de alta del TFM](../recorrido-alta.md) para ver el caso demostrado y sigue con [consentimiento, seguimiento y verificación](consentimiento-y-verificacion.md) antes de interpretar el resultado como apto para una campaña.
