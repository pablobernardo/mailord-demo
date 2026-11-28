# Listas, remitentes y bajas

Antes de consultar o modificar datos, comprueba la tienda activa en la cabecera. **Lists / contacts** reúne las pestañas **Lists & subscriptions** y **Senders**. Que una tabla no tenga filas y que no se haya podido consultar son resultados distintos.

## Comprueba un alta desde una tienda

1. En una demo autorizada y con el alta conectada a Core, abre la tienda desde **Explore stores** y utiliza una dirección ficticia sin alta previa, por ejemplo `lectora@example.test`. Envía el formulario de newsletter una sola vez. El aviso de éxito no prueba por sí solo que el alta se haya guardado.
2. En Admin, selecciona esa misma tienda y abre **Lists / contacts** → **Lists & subscriptions**. Junto a `newsletter`, elige **View subscriptions** y busca la fila. Para buscar por dirección exacta, selecciona la lista en **Add or check a subscription** y usa **Check status**.
3. **Detente cuando veas la dirección con estado `subscribed`.** Si no aparece, comprueba la tienda, la lista y que el alta no sea simulada. No utilices **Add subscription** para dar por válido el recorrido: crearía un alta desde Admin, no desde la tienda.

El [recorrido de alta](../recorrido-alta.md) describe la evidencia de persistencia. Ni el formulario ni esta comprobación envían correo.

## Crea una lista o gestiona una suscripción

- **Crear una lista:** en **Create a list**, rellena **List key** y **List name**, por ejemplo `boletin-prueba` y «Boletín de prueba». La clave debe ser única en la tienda. Tras **Create list**, comprueba que Admin muestre la lista guardada y la seleccione en el formulario de suscripciones.
- **Añadir o consultar:** selecciona **Mailing list**, introduce **Subscriber email** y usa **Add subscription** solo si quieres dar de alta esa dirección. Revisa la dirección normalizada y el estado devuelto. Si ya existía, la operación no cambia su estado. Para solo leer, usa **Check status**.
- **Quitar o reincorporar:** abre **View subscriptions** y usa **Remove from this list** en una fila `subscribed` o **Add back to this list** en una fila `unsubscribed`. Comprueba el estado confirmado en esa misma fila. Quitar de la lista no borra el contacto ni su historial; reincorporarlo no modifica los destinatarios ya preparados para una campaña.

Si el resultado de una escritura es desconocido, consulta primero el estado guardado con **Reload resources**, **Check status** o **Reload subscriptions**, según dónde estés. La solicitud anterior podría haber surtido efecto: no la repitas a ciegas.

## Elige o crea una identidad remitente

En **Senders**, comprueba **Sending domain** y las identidades de la tienda. Si tu demo ya ofrece un remitente sintético, úsalo en el selector **Sender** del borrador. Si necesitas otro y tienes permiso, rellena **Sender email** y, opcionalmente, **Display name**, y pulsa **Create sender** una vez. La dirección debe coincidir exactamente con el dominio configurado: no se admiten subdominios por el mero hecho de pertenecer a ese dominio. La señal de éxito es **Sender created.** y la identidad visible en la lista.

Si falta el dominio, debe configurarlo un superadministrador global. Configurarlo no verifica su titularidad, no configura DNS ni SMTP y no autoriza un envío. La interfaz no permite editar ni eliminar remitentes. Si la creación o el guardado del dominio da un resultado desconocido, usa **Refresh senders and domain**; no repitas la escritura si la consulta aún no confirma el estado.

## Distingue una baja de un bloqueo de envío

| Qué ves | Qué significa |
| --- | --- |
| `unsubscribed` en una fila de lista | La dirección está dada de baja de esa lista. Cambiar esa fila no elimina otros bloqueos. |
| Baja confirmada de correo de la tienda | Se registra un bloqueo de envío para esa tienda, no solo un cambio de pertenencia a una lista. **Add back to this list** no lo anula. |
| Regla de supresión por dirección o dominio | Es un bloqueo independiente. Puede coincidir con el valor exacto (`exact`); para un dominio, `including_subdomains` incluye también sus subdominios. |

En **Suppressions** → **Store rules**, consulta **Value**, **Type** y **Scope**. La tabla no muestra las reglas globales ni certifica que una dirección pueda recibir correo. Las reglas manuales, de dominio o históricas no se pueden modificar aquí.

Usa **Reauthorize sending** solo si la fila ofrece esa acción, verificaste la tienda y la dirección, y el destinatario pidió volver a recibir correo. Marca la declaración de la pantalla y selecciona **Confirm reauthorization**. **Unsubscribe reversed** confirma que se retiró esa baja, sin cambiar suscripciones ni otros bloqueos ni enviar correo. Si el resultado no es claro, detente y consulta **Reload suppressions** antes de decidir cualquier otra acción.

**Siguiente paso:** [Campañas y Mailpit](./campanas-y-mailpit.md).
