# Mantenimiento mensual

Este documento define el procedimiento. Todavía no hay una tarea programada ni un sistema de mantenimiento automático activo.

## Revisión mensual por plugin

1. Registrar fecha, versión publicada, requisitos y cambios de WordPress/PHP relevantes.
2. Revisar soporte, incidencias, reseñas y avisos de seguridad.
3. Revisar dependencias si existen y comprobar compatibilidad en el entorno de pruebas.
4. Comprobar funciones principales, activación, desactivación, actualización y desinstalación cuando el cambio lo requiera.
5. Revisar nuevas cadenas y estado de traducciones.
6. Registrar métricas con fuente y fecha: instalaciones activas como intervalo público, descargas por separado, valoraciones y soporte resuelto.
7. Preparar mejoras concretas; publicar únicamente cambios que hayan sido validados.
8. Guardar informe de cambios, pruebas, incidencias y siguiente revisión.

Los incidentes urgentes de seguridad o roturas se atienden cuando se detectan, sin esperar a la revisión mensual.

## Relanzamiento inicial

- Auditar los nueve plugins antes de decidir el orden de relanzamiento.
- Primeros candidatos por adopción: Limit Revisions y Change Empty Trash Time; contrastar utilidad y problemas actuales.
- Revisar con prioridad el diseño de Show User Password antes de promover su uso.
- Conservar versiones originales y comprobar que las actualizaciones mantienen opciones y configuración.
- Probar de forma aislada y combinada los plugins de papelera y revisiones.

## Nuevos plugins

Registrar problema real, público objetivo, alternativas existentes, alcance mínimo y coste de mantenimiento. Crear una ficha y repositorio cuando la idea tenga utilidad diferenciada. Cada plugin nuevo debe heredar el procedimiento común, sin copiar datos privados de clientes.

## Actualización del 17/12/2026

Los nueve candidatos y el resultado de 208 comprobaciones están en maintenance/RESULTADO.md. El propietario ha decidido conservar la función de hashes de Show User Password; no aplicar el rediseño propuesto sin una nueva instrucción.
