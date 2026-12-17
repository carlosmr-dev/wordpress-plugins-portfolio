# Auditoría de código — 17 diciembre 2026

**Actualización:** correcciones preparadas y 208 comprobaciones funcionales superadas en dos entornos. Consultar [resultado de mantenimiento](maintenance/RESULTADO.md). El contenido siguiente describe la auditoría histórica de las versiones originales.

Revisión estática completa del código original de los nueve plugins: **13 archivos PHP, 412 líneas**, nueve readme.txt y todos los catálogos incluidos. Se han verificado **52 archivos originales** y la correspondencia de los **ocho MO con sus PO**.

El [informe completo](audits/2026-12-17/REVISION_COMPLETA.md) contiene evidencias, prioridades, diagnóstico por plugin y casos de prueba pendientes. El [inventario verificable](audits/2026-12-17/inventory.json) se genera mediante [audit_inventory.py](scripts/audit_inventory.py).

## Prioridades

1. Show User Password devuelve hashes a la tabla de usuarios: rediseñar antes de promoverlo.
2. Empty Trash puede convertir una entrada vacía/no numérica en cero y desactivar la papelera.
3. Cuatro plugins necesitan defaults y tratamiento de entradas incompletas.
4. Tres plugins tienen dominios o nombres de archivos de traducción incorrectos.
5. Resolver conflictos de constantes, accesibilidad y metadatos de publicación.

## Límites

No se han ejecutado PHP, WordPress, Plugin Check ni pruebas funcionales. No se ha confirmado la estructura remota de etiquetas SVN. No se certifica compatibilidad ni se afirma que las actualizaciones actuales fallen. La implementación publicada permanece intacta.

## Precisiones respecto a la revisión preliminar

- plugins_loaded precede a los valores predeterminados funcionales: no es un error de orden por sí solo.
- add_action usa internamente add_filter: las columnas no se consideran rotas por esa elección.
- La normalización de Tested up to puede explicar 6.1.1 frente a 6.1.17; no es un fallo independiente.
- Los MO son válidos: fallan dominios, nombres o cobertura de cadenas.
