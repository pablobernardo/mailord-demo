# Límites y evolución

Este roadmap describe el camino hacia un primer piloto de producción con una tienda. Separa lo observado de los requisitos pendientes y de las propuestas; no fija fechas ni autoriza un despliegue.

## Evidencia observada

Los [hitos verificados](./hitos-verificados.md) reúnen el aislamiento de las altas, la captura en Mailpit, los efectos del seguimiento y de la baja, y la exclusión tras un rebote sintético. Son comprobaciones de alcance local, no el resultado de un piloto.

## Qué falta para el piloto

1. Observar la entrega en buzones controlados y comprobar el seguimiento y la baja en el dominio público de la tienda. Registrar la aceptación SMTP por separado.
2. Validar la ingesta, clasificación, efectos y acuse de rebotes en condiciones reales. Comprobar la exclusión resultante y conciliar las estadísticas con los eventos observados.
3. Verificar el flujo en una misma instalación piloto y acordar con el operador sus límites, monitorización, recuperación y reversión.

## Propuestas, no compromisos

Las audiencias con varias listas y un panel de consulta de rebotes son propuestas para una primera versión de producción, no requisitos del MVP acordado. La programación de campañas, el progreso en directo y las estadísticas avanzadas son posibles extensiones posteriores.
