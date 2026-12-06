# Revisión móvil y navegación por teclado

Fecha: 6 de diciembre de 2026  
Entorno: Chrome, aplicación local, contexto de navegador aislado.

## Adaptación a móvil

Se recorrieron el ingreso de pedido, el listado de pedidos, la lista de procesamiento y la pantalla de Visto Bueno en anchos de 320, 360, 375, 390, 414, 430, 768, 1024 y 1366 px. Ninguna de esas vistas produjo desplazamiento horizontal. Se guardaron capturas reales de la aplicación en escritorio y móvil en `test-results/`.

## Flujo funcional

Se inició sesión como usuario, se ingresó un pedido de 2 unidades de Tallarines 400 g y se comprobó el total de $2.580. Como administrador se aprobó el pedido para Producción y se verificó que el stock bajara de 150 a 148. El contexto de prueba se descartó al terminar, por lo que los datos de prueba no quedaron guardados en el navegador de trabajo.

## Teclado

- Tab recorrió el enlace para saltar al contenido, el inicio de sesión y los controles visibles; el foco fue visible.
- Enter permitió iniciar sesión, abrir el menú móvil, entrar al formulario y agregar o retirar una fila.
- Escape cerró el diálogo de borrado.
- Los controles visibles del formulario tenían una etiqueta accesible.
- No se detectaron errores de JavaScript en el recorrido.

## Alcance

La revisión por teclado y el recorrido funcional fueron ejecutados en navegador con automatización. No equivalen a una prueba con una persona representativa ni a una validación en un teléfono físico o con lector de pantalla. Esa prueba con participante sigue pendiente.
