# Identidad y ámbito de tienda

Elige la identidad según quién realiza la operación, no según la pantalla desde la que se inicia. Core distingue una integración de tienda, una persona operadora y una visita que presenta un token de acción. Ninguna de estas identidades puede sustituir a las otras.

## Qué autoriza cada modalidad

| Quién llama | Qué presenta | Qué puede demostrar |
| --- | --- | --- |
| Backend de una tienda | Credencial `StoreBearerAuth` en `Authorization: Bearer`, custodiada en el servidor. | `GET /api/v1/store` devuelve la `key` y el `name` de la tienda que Core asocia a esa credencial. La credencial solo autoriza operaciones de integración en esa tienda. |
| Cliente humano de confianza | JWT de acceso `HumanBearerAuth`, obtenido con el flujo JSON de autenticación humana. | `GET /api/v1/auth/me` identifica a la persona. `GET /api/v1/human/stores` enumera las tiendas autorizadas para ella; las acciones tienen permisos propios. |
| Navegador de administración | Sesión HTTPS del mismo origen con protección CSRF para el flujo de navegador; la renovación usa una cookie `HttpOnly`. | Es otro modo de iniciar y renovar una sesión humana. La cookie por sí sola no autoriza las operaciones de Store ni sustituye al JWT de acceso del operador. |
| Visita desde un mensaje | Token de capacidad para esa acción, sin credencial Store ni JWT humano. | Core resuelve el alcance del token. La visita no obtiene acceso a listas, mensajes ni otras operaciones de tienda. |

La identidad humana no concede por sí sola acceso a una Store. Ver una tienda en el selector o en la consulta de tiendas acredita el contexto de consulta, no el permiso para ejecutar otra acción, como confirmar un envío. A la inversa, la credencial de Store no habilita rutas de operador, aunque también viaje como Bearer.

El modo humano de TypeScript usa el flujo JSON, no la cookie del navegador. La renovación es explícita: si su resultado es incierto, el cliente no debe repetirla automáticamente porque Core puede haber consumido el token antes de que se perdiera la respuesta. Cerrar la sesión de renovación no invalida de inmediato un JWT de acceso ya emitido; este puede seguir vigente hasta que expire.

## Cómo establecer el ámbito en el backend

1. **Parte de una asociación controlada por la aplicación.** El backend conoce la Store esperada y la `key` de la lista de boletín. El destino de Core y la credencial se suministran por un canal de confianza. No aceptes estos valores del formulario, la consulta ni de `Host`.
2. **Comprueba la identidad efectiva.** Contrasta la `key` devuelta por `GET /api/v1/store` con la esperada. El `name` es informativo. Si la credencial no es válida o la tienda no coincide, no intentes el alta: no cambies de tienda ni caigas silenciosamente en un modo simulado.
3. **Resuelve la lista dentro de esa Store.** Consulta `GET /api/v1/lists` con la misma credencial y exige una coincidencia exacta e inequívoca por `key`. Usa el `id` numérico de la lista que devuelve Core. Una lista ausente o ambigua detiene el flujo; no aceptes un ID alternativo del navegador. Core comprueba la pertenencia otra vez al recibir la escritura.

Mantén la credencial de tienda fuera del navegador, del código público, de las URL y de los registros. Usa HTTPS y registra categorías de fallo y estados HTTP, no credenciales, direcciones de destinatarios ni cuerpos completos. Un fallo de transporte no demuestra que Core no haya procesado una escritura: ante un resultado incierto, comprueba el estado antes de plantear un nuevo intento.

Continúa con el [ejemplo de alta por contrato](alta-por-contrato.md) o consulta la [arquitectura del TFM](../arquitectura.md) para situar la frontera entre tienda y Core.
