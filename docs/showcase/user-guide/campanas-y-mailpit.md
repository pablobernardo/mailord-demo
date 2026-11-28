# Campañas y Mailpit

Este recorrido separa cinco acciones: guardar el borrador, preparar destinatarios, revisar el envío, confirmarlo y consultar el resultado. **Solo la confirmación explícita solicita el envío.** Iniciar la demo, suscribirse y preparar destinatarios no envía correo.

## Antes de empezar

Selecciona la tienda en [Admin con sesión HTTPS](./acceso-y-tiendas.md) y comprueba que tiene una [lista y un remitente](./listas-remitentes-y-bajas.md). Para llegar a la confirmación, necesitas autorización de envío en esa tienda, una instalación local habilitada para el envío a Mailpit, un remitente sintético y **de uno a cinco destinatarios elegibles y ficticios**, con direcciones que terminen en `.test` o `.invalid`.

Una demo ficticia nueva creada con **Create demo** incluye esa configuración. Una instalación conservada mantiene su modo original, y una prueba manual o aislada requiere una configuración de Mailpit autorizada por separado. **El visor Mailpit abierto no demuestra que Admin pueda enviarle mensajes.** Si solo tienes autorización para revisar o preparar, no pases a la confirmación.

## 1. Guarda y verifica el borrador

Desde **Campaigns** → **New campaign**, elige **Mailing list** y **Sender**, escribe el **Subject** y añade **HTML content**, **Text content** o ambos. Debe haber contenido en al menos uno de los campos. El asunto admite hasta 255 caracteres; cada campo de contenido, hasta 100.000.

Pulsa **Save draft** una vez y verifica los datos guardados. En **Email preview**, revisa el formato básico; la vista no ejecuta scripts, no carga recursos externos ni abre enlaces. Comprueba **Plain text** si has añadido texto y **View HTML source** si necesitas cotejar el HTML. En un borrador solo de texto no se muestran la vista ni el código HTML. Si algo no cuadra, usa **Edit draft**, guarda el mismo borrador y revísalo de nuevo antes de preparar.

Para volver a una campaña, búscala en **Saved campaigns** y pulsa **Open**. Abrir el registro no lo modifica. Si el resultado del guardado fue desconocido, busca el borrador por este camino; no crees otro para sustituirlo sin verificar qué quedó guardado.

## 2. Prepara y verifica los recuentos

En el borrador revisado, pulsa **Prepare recipients**. Comprueba los recuentos de destinatarios considerados, elegibles y excluidos. Una suscripción activa no basta para determinar la elegibilidad: puede haber bajas o reglas de supresión. **Reload preparation** relee el resultado guardado; no calcula una preparación nueva.

**Detente aquí** si solo se autorizó la preparación, si los recuentos no coinciden con lo esperado o si no puedes verificar que la lista se limita a las direcciones ficticias previstas. La preparación no envía y añadir después una suscripción no cambia los destinatarios ya preparados.

## 3. Revisa el destino y decide si confirmar

En **Bounded Mailpit send**, abre **Review Mailpit send** y comprueba la clave de la tienda, el identificador de la campaña, el asunto, el remitente, el total preparado y que el destino sea **Mailpit local**. Esta revisión no muestra el cuerpo ni las direcciones de cada destinatario: compruébalos antes, en el borrador y la lista.

Si algo no coincide, usa **Cancel send confirmation**. Si todo coincide y tienes autorización, pulsa **Confirm Mailpit send** una única vez. Si ya hay una ejecución registrada, no se ofrece otra confirmación.

## 4. Consulta el resultado y detente

En **Campaign results**, comprueba el estado de ejecución y el bloque **Send**: preparados, aceptados por SMTP y fallos registrados. **Execution details** distingue exclusiones, resultados inciertos y mensajes aún pendientes o en curso. En el visor Mailpit de esa misma instalación, coteja el asunto y el destinatario con la prueba que acabas de confirmar. **Detente cuando hayas comprobado el resultado y la captura coincidente.**

Un mensaje capturado demuestra recepción por Mailpit en esa instalación. Ni la aceptación SMTP ni la captura prueban entrega a un buzón externo. Las métricas de **Engagement** se refieren a los mensajes de esa ejecución aceptados por SMTP: una apertura estimada no demuestra lectura, y varios clics en un mensaje no cuentan como varios mensajes con clic. **Refresh send results** actualiza la consulta sin enviar.

El [recorrido de campaña](../recorrido-campana.md) recoge la evidencia del envío local. En una prueba acotada de instalación nueva se vio un alta en Admin, ningún mensaje tras preparar y una captura coincidente después de confirmar. Eso no demuestra el recorrido completo para todas las tiendas ni para cualquier instalación.

## Si algo no sale como esperabas

| Señal | Primera comprobación segura |
| --- | --- |
| El borrador no aparece, o ha cambiado | Comprueba la tienda y usa **Reload campaigns** en la lista o **Reload draft** en el borrador. Si tienes cambios sin guardar en el borrador, cópialos antes de recargar: se descartan. |
| La preparación excluye más direcciones de las esperadas | Consulta la lista y las supresiones de la tienda. No levantes bloqueos para conseguir que la prueba pase. |
| No se ofrece la confirmación | Comprueba si la campaña está preparada, si hay una ejecución registrada y si tu rol y la instalación permiten el envío local. No cambies de interfaz para eludir la restricción. |
| Aparece **Send outcome unknown**, la ejecución queda interrumpida o no hay captura | Usa **Refresh send results** o reabre la misma campaña. Consulta **Execution details** y el visor Mailpit. Si sigue sin aclararse, detente y pide ayuda a la persona responsable de la instalación. |

Un resultado ausente, denegado o incierto no prueba que no se haya enviado nada. Consultar los resultados o volver a iniciar sesión no repite la solicitud. **No reenvíes para intentar resolver la incertidumbre.**
