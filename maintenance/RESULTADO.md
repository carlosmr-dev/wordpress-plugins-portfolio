# Correcciones de mantenimiento — 17 diciembre 2026

**Actualización:** las nueve versiones se han publicado el 17/12/2026. Plugin Check superado sin errores en los nueve paquetes y versiones verificadas en las fichas del directorio. Ver [registro de publicación](PUBLICACION.md).

Preparadas originalmente **nueve versiones candidatas** en la rama `fix/maintenance-2026-12` de cada repositorio. Los originales y sus ZIP se conservan. Los paquetes limpios están en `maintenance/packages` de la carpeta local del catálogo y sus hashes en [candidate-validation.json](candidate-validation.json).

## Cambios realizados

- Entradas numéricas estrictas: se rechazan texto, negativos, decimales, arrays, claves ausentes y desbordamientos, conservando el ajuste anterior. Autosave requiere un entero positivo.
- Papelera: pasar de un plazo positivo a cero requiere una confirmación explícita. El consentimiento sobrevive al doble saneado que puede realizar WordPress en el primer guardado. Un cero ya guardado se conserva.
- Valores por defecto y normalización de opciones; casilla desmarcada manejada sin avisos. Dejar vacío el límite de revisiones restaura el valor predeterminado de WordPress.
- Precedencia independiente del orden de carga: Disable Trash y Disable WP Revisions se aplican antes que sus plugins configurables. Una constante preexistente de configuración prevalece. Los ajustes bloqueados explican el valor efectivo y los plugins de desactivación avisan si una configuración los anula.
- Dominios coherentes con cada slug, catálogos regenerados y cobertura de todas las cadenas de interfaz en inglés y español: **18 MO**, con sus PO y POT.
- Etiquetas asociadas a inputs, ayuda accesible, escape contextual y callbacks de columnas robustos. Fecha de registro con formato local y caso de usuario inexistente contemplado.
- Versiones candidatas y stable tag coinciden; tags limitados a cinco, licencia normalizada, descripciones corregidas y changelogs añadidos. Tested up to actualizado a 7.2 tras las pruebas indicadas abajo.

## Decisión sobre Show User Password

El propietario ha indicado expresamente que desea conservar la función que muestra el hash almacenado. Se mantiene esa función y el ámbito de acceso de la tabla de usuarios. Se corrige el rótulo a «Password hash» / «Hash de contraseña», sin afirmar que todo hash sea MD5, y se añaden traducciones, escape y manejo de usuario inexistente. No se ha implementado el rediseño propuesto en la auditoría. Los informes de pruebas no contienen hashes de cuentas reales.

## Versiones y revisión de cambios

| Plugin | Versión candidata | Cambios |
| --- | --- | --- |
| Change Autosave Interval | 1.0.2 | [Comparar](https://github.com/neothegod1996/change-autosave-interval/compare/main...fix/maintenance-2026-12) |
| Change Empty Trash Time | 1.0.5 | [Comparar](https://github.com/neothegod1996/change-wp-empty-trash-time/compare/main...fix/maintenance-2026-12) |
| Disable Trash | 1.0.5 | [Comparar](https://github.com/neothegod1996/disable-trash/compare/main...fix/maintenance-2026-12) |
| Disable WP Revisions | 1.0.1 | [Comparar](https://github.com/neothegod1996/disable-wp-revisions/compare/main...fix/maintenance-2026-12) |
| Limit Revisions | 1.0.1 | [Comparar](https://github.com/neothegod1996/limit-revisions/compare/main...fix/maintenance-2026-12) |
| Remove Web Field From Comments Form | 1.0.2 | [Comparar](https://github.com/neothegod1996/remove-web-field-from-comments-form/compare/main...fix/maintenance-2026-12) |
| Show User ID | 1.0.1 | [Comparar](https://github.com/neothegod1996/show-user-id/compare/main...fix/maintenance-2026-12) |
| Show User Registration Date | 1.0.1 | [Comparar](https://github.com/neothegod1996/show-user-registration-date/compare/main...fix/maintenance-2026-12) |
| Show User Password | 1.0.1 | [Comparar](https://github.com/neothegod1996/show-user-password/compare/main...fix/maintenance-2026-12) |

## Validación ejecutada

Pruebas con APIs reales de WordPress en instancias desechables de WordPress Playground, usando SQLite y PHP WebAssembly. Se cargaron los mismos archivos PHP/MO preparados en los repositorios. El código de prueba está en [runtime-tests.php](runtime-tests.php), la configuración de casos en [fixture.php](fixture.php) y el escenario reproducible en [blueprint.json](blueprint.json).

| WordPress | PHP | Comprobaciones superadas | Fallos | Avisos PHP de los plugins |
| --- | --- | ---: | ---: | ---: |
| 6.8.13 | 8.3.37 | 104 | 0 | 0 |
| 7.2 | 8.4.28 | 104 | 0 | 0 |

Casos de cada matriz: instalación sin opciones (64 comprobaciones), opciones activas y retención real de tres revisiones (7), pareja de plugins con orden normal (7), orden inverso (7), constantes predefinidas (8), cero explícito con contenido desechable (3) y carga automática del idioma español (8). Total: **208 comprobaciones**. La prueba de hashes compara el resultado con una cuenta del entorno desechable y solo guarda el booleano del resultado.

La primera ejecución de ocho candidatos, anterior a incluir Password y reforzar la prueba de retención, superó 101 comprobaciones. Se sustituyó por las dos matrices finales de nueve candidatos indicadas arriba. Las primeras pruebas manuales de MO se ajustaron para descargar el dominio inglés antes de cargar español; la matriz final incluye además una petición nueva con locale es_ES para verificar la carga automática.

Comprobaciones locales adicionales: hashes de los nueve ZIP originales intactos; PHP version/stable tag coherentes; dominio igual al slug; etiquetas dentro del límite; 18 MO legibles y coincidentes con sus PO; cobertura de cadenas; funciones globales sin colisiones; ZIP sin instrucciones de agentes, Git, pruebas ni scripts de desarrollo.

## Límites y publicación

Los cambios se han publicado en WordPress.org. Plugin Check, incluido su análisis PHPCS, se ha ejecutado en los nueve paquetes sin errores. Se corrigieron los tres comentarios de traductores detectados en el primer intento, sin cambiar la lógica. Quedan una ejecución independiente de todos los estándares PHPCS, revisión visual completa de ajustes y medición de autosave en ambos editores. No se ha probado MySQL/MariaDB, multisitio, PHP anterior a 8.3 ni todas las combinaciones con plugins ajenos. El soporte declarado heredado no equivale a afirmar que se haya ejecutado toda esa matriz.

No se han añadido idiomas nuevos más allá de inglés y español en esta intervención. La auditoría original sigue disponible como registro histórico; este documento describe qué se ha corregido y qué decisión ha tomado el propietario.
