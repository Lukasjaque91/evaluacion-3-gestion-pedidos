# Sistema de gestión de pedidos

Aplicación web estática para gestionar productos y pedidos de una cadena de supermercados. Las fuentes están separadas en HTML, CSS y JavaScript; también se puede generar una página HTML autocontenida.

Rediseño editable en Figma: [Sistema de Gestión de Pedidos](https://www.figma.com/design/GqXmLBvqp3ZEUQUMYCgF2c). Incluye componentes compartidos, tokens y siete pantallas de escritorio más una vista móvil.

Prototipo publicado desde este repositorio: [Abrir Gestión de Pedidos](https://lukasjaque91.github.io/evaluacion-3-gestion-pedidos/). GitHub Pages despliega automáticamente los cambios de la rama `main`.

## Cómo abrir

- Abre `index.html` para usar el proyecto con sus archivos fuente.
- Abre `dist/sistema-pedidos.html` para usar la versión autocontenida. Si no existe, créala con `node build.cjs` (requiere Node.js; no instala paquetes externos).

## Accesos de demostración

| Perfil | Usuario | Contraseña |
| --- | --- | --- |
| Administrador | `admin` | `Admin123` |
| Usuario de local | `user` | `User123` |

## Recorrido

1. Entra como administrador. El catálogo inicial incluye 15 productos. Crea, edita y elimina productos que no estén usados por pedidos. La cantidad debe ser un entero no negativo; cero deja el producto deshabilitado. El valor debe ser entero y no negativo.
2. Cierra sesión y entra como usuario. Crea pedidos con datos de prueba y productos habilitados, consulta el listado y modifica o elimina pedidos todavía no procesados.
3. Vuelve como administrador y procesa pedidos: revisa el visto bueno y el destino. Comprueba que el stock se descuenta al aprobar y que el rechazo no lo modifica.
4. Prueba la búsqueda, el modo de alto contraste/oscuro y la navegación móvil.

## Verificaciones disponibles

Los casos automatizados se ejecutan directamente con Node.js: `node tests/acceptance.test.cjs`, `node tests/features.test.cjs`, `node tests/professional.test.cjs` y `node tests/simulated-locals.test.cjs`. Comprueban reglas, validación de datos, cálculos, propiedad de pedidos, stock, exportaciones y recorridos sintéticos. `node --check` puede aplicarse a los archivos JavaScript de `js/` para revisar su sintaxis. Los resultados sintéticos no representan participantes humanos ni pruebas visuales reales. El registro de resultados está en `test-results/`.

## Arquitectura y alcance

- `index.html`: estructura y puntos de montaje de las vistas.
- `css/`: estilos base, rediseño visual y ajustes móviles.
- `js/core.js`: reglas y operaciones de datos; `app*.js` y `professional.js` conectan las pantallas con esas reglas.
- `build.cjs`: combina HTML, estilos y scripts en `dist/sistema-pedidos.html`.

Los datos viven en el almacenamiento local del navegador. La autenticación y los permisos son una demostración de interfaz; al no existir un servidor, no constituyen control de seguridad de producción ni comparten datos entre computadores. Usa datos ficticios.

## Estado de la entrega

Esta carpeta contiene la implementación de la Evaluación 3 derivada del prototipo de la Evaluación 2. El informe DOCX/PDF está en `01 Informe/`; los resultados de revisión están en `test-results/`. Las imágenes Figma son diseños editables; las capturas `captura-app-pedido-*-vista.png` sí muestran la aplicación en ejecución. Repositorio público: https://github.com/Lukasjaque91/evaluacion-3-gestion-pedidos. Aportes informados: Lukas Jaque realizó el prototipo y gestionó GitHub; Jose Orellana y Matias Caceres elaboraron los informes; Fernando Fuentes no participó en el desarrollo del proyecto. La adaptación móvil y la revisión por teclado están registradas; aún falta una prueba con una persona representativa. El plazo del 16 al 20 de noviembre para comunicar la URL ya pasó; consulten al docente cómo regularizarlo.
