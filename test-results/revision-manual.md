# Registro de revisión manual en navegador

Fecha de la sesión adicional: 04-12-2026. Entorno: Chrome integrado, aplicación local servida desde localhost. Todo dato ingresado fue ficticio y el pedido temporal se eliminó al finalizar.

| Caso | Resultado | Observación |
| --- | --- | --- |
| Acceso como administrador y consulta del catálogo | Correcto | La interfaz muestra 15 productos. |
| Acceso como usuario y apertura de Pedidos | Correcto | El selector aparece cargado de inmediato con 15 productos habilitados. |
| Uso en pantalla móvil de 390 px | Correcto | El encabezado muestra el menú compacto; al activarlo aparecen las tres rutas del perfil. El formulario se adapta a una columna. |
| Acceso directo a `#products` sin sesión y luego con perfil usuario | Correcto | Sin sesión aparece el login; al entrar como usuario se mantiene su panel y no se muestra el catálogo administrativo, aunque la URL inicial solicite `#products`. |
| Búsqueda con dos letras | Correcto | No entrega coincidencias y solicita escribir al menos 3 letras. |
| Búsqueda con tres letras, “tal” | Correcto | Presenta 4 resultados coincidentes. |
| Selección y cálculo | Correcto | 2 × Tallarines 400 g × $1.290 = $2.580 CLP. |
| Guardado y consulta de pedido ficticio | Correcto | Se creó el pedido temporal 1001, se confirmó total y estado Ingresado. |
| Limpieza de datos de prueba | Correcto | Se eliminó el pedido temporal y el listado quedó vacío. |
| Intento de ingresar cantidad -1 y valor -1000 | Rechazado manualmente | Los controles no aceptan esos valores y Guardar muestra el mensaje de validación; el producto de prueba no se guardó. |
| Tema oscuro | Correcto tras ajuste de contraste | En panel administrador se verificaron cifras legibles y texto de la acción principal con contraste. |
| Procesamiento con V.B. y destino dependientes | Correcto, revisión previa 27-11-2026 | Paso 2 bloquea Aceptar hasta seleccionar ambas opciones; aprobaciones y rechazo actualizan estado/stock según reglas. |

## Pruebas automatizadas verificadas el 04-12-2026

- `tests/acceptance.test.cjs`: 15 casos de reglas aprobados.
- `tests/features.test.cjs`: búsqueda sin acentos, exportación CSV segura y comprobante aprobados.
- `tests/professional.test.cjs`: datos de demostración y reversión ante fallos aprobados.
- `tests/simulated-locals.test.cjs`: 50 de 50 escenarios sintéticos aprobados. Son escenarios generados por código, no participantes humanos.
- `node --check` para los seis scripts JavaScript y reconstrucción del HTML autocontenido correctos.

La revisión manual usó una sola sesión, datos ficticios y almacenamiento local. No representa una prueba con locales reales ni una auditoría de seguridad de servidor. Las imágenes de Figma son diseños, no capturas de la aplicación en ejecución.
