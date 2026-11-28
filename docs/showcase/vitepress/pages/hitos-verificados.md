# Hitos verificados

Las pruebas locales de Mailord verificaron cuatro resultados acotados: aislamiento entre tiendas, confirmación y captura en Mailpit, efectos del seguimiento y de la baja, y exclusión tras un rebote sintético. No fueron una validación de entrega externa ni un piloto de producción.

## Hitos observados

| Prueba | Qué se observó | Qué queda fuera |
| --- | --- | --- |
| [Alta aislada en tres tiendas](./recorrido-alta.md) | Se observó una suscripción ficticia por tienda. Las consultas de una tienda no devolvieron altas de las otras. | No hubo envío de correo en esta prueba. |
| [Alta y captura local en RetroByte](./recorrido-campana.md) | Una suscripción ficticia apareció en Admin. Mailpit no capturó el mensaje durante la preparación y capturó uno tras la confirmación. Una baja excluyó la dirección al preparar otra campaña. | No demuestra entrega a un buzón externo. |
| [Seguimiento y baja en una campaña local](./recorrido-campana.md) | En un ensayo distinto se observaron efectos de una apertura, un clic y una baja. | Las señales de apertura y clic no demuestran que una persona haya leído el mensaje ni interactuado con él. |
| [Exclusión tras un rebote sintético](./arquitectura.md#evidencia-local-de-alcance-limitado) | Un aviso de destinatario no válido en GreenMail provocó la exclusión de la dirección al preparar una campaña posterior. | No valida el sondeo automático, el acuse en un buzón real ni la gestión de rebotes en producción. |

Consulta los [requisitos pendientes del piloto](./hoja-de-ruta.md#que-falta-para-el-piloto). Los resultados de ensayos distintos no equivalen a un único recorrido de principio a fin.
