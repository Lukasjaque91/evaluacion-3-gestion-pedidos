# Registro de revisión manual en navegador

Fecha: 27-11-2026. Entorno: Chrome integrado, proyecto servido desde localhost. Datos de prueba ficticios.

| Caso | Resultado | Observación |
| --- | --- | --- |
| Acceso con perfil administrador y navegación a Productos | Correcto | Panel y menú visibles según rol. |
| Producto con cantidad -1 y precio -1000 | Rechazado | El formulario muestra un error y no guarda valores negativos. |
| Crear, editar estado y eliminar producto de prueba | Correcto | Guardado; se pudo habilitar con stock positivo; eliminación con confirmación. |
| Acceso como usuario y envío del formulario vacío | Rechazado | Se muestran los campos obligatorios y formatos esperados. |
| Búsqueda y selección de producto; cálculo de subtotal y total | Correcto | 2 × $1.290 = $2.580. |
| Ingreso de pedido y consulta del detalle | Correcto | Pedido de prueba 1001 quedó como Ingresado y el detalle muestra cliente, ítem y total. |
| Procesamiento sin V.B. ni destino | Correcto | En el pedido 1002, Enviar y Aceptar aparecen deshabilitados al abrir el Paso 2. |
| V.B. y destino dependientes | Correcto | Al seleccionar Sí, Enviar queda habilitado; al seleccionar Producción, Aceptar queda habilitado. |
| Aprobación del pedido | Correcto | Se confirmó el cambio de 1002 a “Aprobado · Producción” y el mensaje de éxito. |

Las comprobaciones manuales usan una única sesión de prueba y datos ficticios. No representan usuarios reales ni certifican la seguridad de servidor. La captura visual debe guardarse y anexarse al informe por el equipo.
