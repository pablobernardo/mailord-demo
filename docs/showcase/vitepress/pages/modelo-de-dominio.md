<script setup>
import source from '../diagrams/modelo-de-dominio.mmd?raw'
import diagram from '../diagrams/modelo-de-dominio.svg?url&no-inline'
</script>

# Modelo de dominio

El modelo es un punto de partida, no un esquema de persistencia definitivo. La **tienda** delimita el contexto de dominios, identidades de envío, listas y campañas. La **suscripción** relaciona un contacto con una lista. Una **campaña** genera mensajes individuales; cada mensaje puede registrar eventos y enlaces de seguimiento y se puede correlacionar con un rebote.

<Diagram :src="diagram" :source="source" alt="Modelo de dominio: la tienda agrupa dominios, identidades, listas y campañas; las suscripciones vinculan contactos con listas y las campañas generan mensajes." />

Los nombres técnicos del diagrama corresponden a los conceptos del proyecto. Las relaciones se deben confirmar conforme evolucione la implementación.

[Volver a la arquitectura](./arquitectura.md)
