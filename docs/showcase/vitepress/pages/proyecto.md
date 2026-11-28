# Problema y propuesta

Varias tiendas necesitan enviar correo con su propia identidad y trazabilidad, sin duplicar reglas de negocio en cada integración. Mailord explora una plataforma multitienda centrada en una API: la tienda define la presentación y la experiencia; Mail Core aplica las reglas comunes, por ejemplo, si un destinatario puede recibir un mensaje.

La idea es conservar el control sobre los datos y las reglas de correo sin acoplar el negocio a un proveedor de transporte concreto. A cambio, el equipo debe operar la infraestructura SMTP que elija y mantener la funcionalidad propia. Es una decisión ajustada al proyecto, no una afirmación de que otras plataformas carezcan de esas capacidades.

El primer conector de tienda previsto es PHP. Debe ser delgado: adapta rutas, configuración y presentación, sin duplicar las decisiones sobre suscripciones o supresiones. La secuencia completa desde la tienda hasta las estadísticas es un objetivo, no el resultado de una prueba integral.

[Ver la arquitectura](./arquitectura.md)
