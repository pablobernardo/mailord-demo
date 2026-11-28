<script setup>
import source from '../diagrams/arquitectura.mmd?raw'
import diagram from '../diagrams/arquitectura.svg?url&no-inline'
</script>

# Arquitectura

Mail Core concentra las reglas de suscripción, campañas y mensajes; los conectores adaptan cada tienda; el servidor SMTP transporta el correo. Cambiar el transporte no debería cambiar las reglas del Core. Postfix es la referencia de transporte y Mailpit se utiliza como receptor en pruebas locales.

## Evidencia local de alcance limitado

| Área | Qué se demostró | Qué no demuestra |
| --- | --- | --- |
| SMTP local | El comando acotado de Core produjo dos capturas sintéticas en Mailpit y se verificaron la correspondencia del mensaje, la persistencia y el aislamiento entre tiendas. | Entrega final al destinatario ni SMTP de producción. |
| Seguimiento | Preparación optativa del mensaje para aperturas y clics, con pruebas HTTP acotadas del conector de referencia y Core. | Actividad humana ni despliegue en producción. |
| Rebotes por IMAP | Experimento aislado: se recuperó el mensaje original y se observó el comportamiento de marcado y reprocesamiento con datos sintéticos. | Ingesta de rebotes en Core ni una política de producción. |
| Supresión tras un rebote sintético | Con un mensaje identificado en GreenMail, se observó la supresión y la exclusión del destinatario en una preparación posterior. | Sondeo automático, tratamiento de buzones reales, acuse ni un flujo productivo de rebotes. |
| Correlación | Core consulta mensajes persistidos dentro de una tienda de confianza, sin cambiar registros ni contadores. | Autenticación del origen ni autorización para actuar sobre el mensaje. |

## Flujo previsto

El diagrama muestra la arquitectura objetivo, no un mapa de funcionalidades ya entregadas. La ingesta, clasificación y aplicación de acciones **en producción**, la entrega externa y la validación integral con una tienda piloto quedan pendientes. Las pruebas sintéticas anteriores no cubren esas condiciones.

<Diagram :src="diagram" :source="source" alt="Arquitectura prevista: de la tienda al destinatario por Mail Core y SMTP; los rebotes se ingieren por IMAP y pueden dar lugar a supresiones." />

[Ver el modelo de dominio](./modelo-de-dominio.md)
