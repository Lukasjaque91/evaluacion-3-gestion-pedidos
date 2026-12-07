# Pendientes para cerrar la Evaluación 3

La carpeta local incluye el código, el informe DOCX/PDF, el rediseño editable de Figma, capturas de la aplicación en escritorio y móvil y el registro de revisión por teclado. El prototipo está publicado desde la rama `main` en [GitHub Pages](https://lukasjaque91.github.io/evaluacion-3-gestion-pedidos/); el README y el pie de página enlazan a la aplicación y al repositorio.

Antes de considerarla una entrega definitiva, el equipo debe completar estos puntos:

Los aportes informados y reflejados en el informe son: Lukas Jaque realizó el prototipo y gestionó GitHub; Jose Orellana y Matias Caceres elaboraron los informes; Fernando Fuentes no participó en el desarrollo del proyecto.

1. Comunicar al docente la URL https://github.com/Lukasjaque91/evaluacion-3-gestion-pedidos. El repositorio público ya contiene y muestra el código, README, pruebas e informes. La evaluación pedía enviarla durante la semana del 16 al 20 de noviembre; ese plazo ya pasó, así que consulten cómo regularizarlo. No se generó historial semanal retroactivo.
2. Hacer una prueba con una persona representativa si lo solicita la pauta. El recorrido automatizado y los escenarios sintéticos no equivalen a participantes reales.
3. Revisar informe, URL y código final con el grupo y cargar la entrega en Educandus.

Diseño Figma: https://www.figma.com/design/GqXmLBvqp3ZEUQUMYCgF2c

La conexión Supabase está preparada en `supabase/`, pero todavía no está activa: falta crear el proyecto, ejecutar `schema.sql`, completar `js/db-config.js` con la URL y la clave publicable, crear las cuentas y promover la cuenta administradora. Hasta entonces, GitHub Pages continúa usando el modo local de demostración y los datos no se comparten. Consulta `supabase/CONFIGURAR.md`. La revisión por teclado y los recorridos funcionales automatizados están registrados en `test-results/revision-movil-teclado.md`; las 50 pruebas son escenarios sintéticos y no corresponden a participantes reales.
