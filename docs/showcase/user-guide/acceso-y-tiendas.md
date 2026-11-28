# Acceso y tiendas

## Elige el modo de acceso

| Modo | Qué puedes comprobar | Condición para continuar |
| --- | --- | --- |
| **Admin local con sesión real** | Identidad, tiendas autorizadas y operaciones sobre sus datos. | Usa la dirección de Admin que te indique quien preparó la instalación. El navegador debe confiar en el certificado y Admin y Core deben compartir el mismo origen HTTPS. Si hay una advertencia de certificado, detente. |
| **Vista estática por HTTP** | Navegación y aspecto del panel. Verás **Static preview only** o la opción **Preview application**; no hay autenticación. | No introduzcas credenciales. No sirve para comprobar datos de una tienda. |
| **Interfaz de desarrollo por HTTP** | Aspecto de la aplicación; pueden aparecer controles de sesión aunque no haya autenticación operativa. | No introduzcas credenciales ni interpretes esos controles como señal de que puedes iniciar sesión. |

La demo manual básica no inicia Admin por defecto. Una instalación ficticia nueva creada con **Create demo** incluye Admin por HTTPS, datos sintéticos y Mailpit local. **Start / resume** conserva el modo y los datos de la instalación original: no añade cuentas ni habilita funciones que no tuviera. En una demo manual, el alta de la newsletter puede ser simulada y un visor Mailpit visible no significa que Admin pueda enviar. Si desconoces el modo, consúltalo antes de escribir datos o confirmar un envío.

## Verifica la sesión y selecciona la tienda

1. Desde la portada local, abre **Sign in**. Si entras por **App** o **Open app** y el panel te pide iniciar sesión, sigue **Sign in** desde allí. Espera a que termine cualquier comprobación de sesión pendiente.
2. En Admin por HTTPS, usa la cuenta autorizada para esa instalación. La prueba visible de acceso es llegar al panel con tu identidad verificada en **Account**, no haber enviado el formulario. Si el navegador requiere inicio manual tras una recarga o caducidad, vuelve a **Sign in**.
3. Abre **Choose Store** en la cabecera (también puedes hacerlo desde **Stores**). Selecciona la tienda y espera a que aparezca su nombre o clave en la cabecera. Aunque solo haya una opción, debes seleccionarla.
4. Comprueba el nombre o la clave antes de actuar. Si la tienda falta, revisa la identidad en **Account** y usa **Reload Stores**. Una lista vacía no equivale a un fallo de inicio de sesión. Si sigue sin aparecer, detente y pide que se compruebe tu acceso.

## Qué permite cada rol

- **Operador sin asignaciones:** puede verificar su identidad y sesión, pero no operar sobre tiendas.
- **Operador activo asignado:** puede trabajar con listas, suscripciones, remitentes y borradores de las tiendas asignadas, según la autorización de cada operación.
- **Administrador activo de la tienda:** puede confirmar un envío acotado a Mailpit para esa tienda, si la instalación y la campaña cumplen las condiciones del envío.
- **Superadministrador global activo:** puede realizar las operaciones admitidas sin asignación a una tienda concreta, incluida la configuración de su dominio remitente. Para actuar en una tienda sigue siendo necesario seleccionarla.

Elegir una tienda no concede permisos. Core comprueba por separado el acceso a los recursos, la preparación de destinatarios y la confirmación del envío. Si cambias de identidad, usa **Account** → **Sign out** y comprueba el estado remoto antes de continuar: que la identidad desaparezca de la cabecera solo confirma la salida local. Al recuperar la sesión, vuelve a verificar la tienda antes de actuar; el inicio de sesión no repite acciones pendientes.

**Siguiente paso:** [Listas, remitentes y bajas](./listas-remitentes-y-bajas.md).
