# Publicación preparada — 17 diciembre 2026

Publicación completada por SVN el 17/12/2026. Los nueve paquetes pasaron Plugin Check sin errores. Las nueve fichas de WordPress.org muestran las versiones nuevas y sus enlaces ZIP correspondientes. El directorio avisa de una espera aproximada de seis horas antes de distribuir estas versiones como actualizaciones automáticas.

Ejecución correcta: https://github.com/neothegod1996/wordpress-plugins-portfolio/actions/runs/50087743851

El registro estructurado de las versiones y enlaces comprobados está en `publication-result.json`. La comprobación final verificó las versiones y enlaces de las fichas; no volvió a descargar los ZIP del directorio para comparar sus bytes.

El workflow manual `.github/workflows/wordpress-release.yml` construye paquetes desde los nueve commits exactos de `release-manifest.json`, comprueba sintaxis PHP y ejecuta Plugin Check oficial para cada plugin. Solo después de que pasen todos prepara SVN. Sin marcar `publish`, realiza una simulación sin commit. Con `publish`, requiere el secreto de repositorio `WPORG_SVN_PASSWORD` para el usuario `carlosmr96`.

La construcción conserva los bytes de PHP y catálogos revisados. En los readme sustituye «Maintenance candidate» por «Maintenance update» y elimina la nota de candidato pendiente. `release-files.json`, incluido en el artefacto de cada ejecución, registra los hashes efectivos del paquete publicado. Los paquetes solo contienen PHP, readme y traducciones.

La subida se prepara para los nueve plugins antes de enviar un único commit SVN. No sobrescribe etiquetas existentes; conserva las carpetas `assets` y el historial de versiones. No se debe relanzar una publicación que haya confirmado el commit sin comprobar antes su resultado. Si WordPress.org exige confirmación de versiones por correo, el commit aceptado no basta para considerar publicada la actualización: también debe confirmarse y comprobarse la descarga pública.

## Credencial configurada

El propietario introdujo la contraseña SVN directamente en GitHub como secreto `WPORG_SVN_PASSWORD`. La autenticación se utilizó correctamente en la ejecución indicada. No se guarda ninguna credencial en Git y SVN usa `--no-auth-cache` y contraseña por stdin.

## Estado de comprobaciones

- 208 comprobaciones funcionales previas: superadas; ver RESULTADO.md.
- Construcción local de los nueve paquetes finales: superada.
- Primera ejecución GitHub #1: construcción y PHP lint superados. Plugin Check detectó tres errores de comentarios de traductores en Autosave, Empty Trash y Limit Revisions; corregidos sin cambios de lógica.
- Los avisos de nombres y slugs históricos con «WP», descripciones, finales de línea y acciones Node no se han clasificado como fallos funcionales. Los slugs existentes se conservan para mantener las actualizaciones.
- Segunda ejecución GitHub #2: construcción y PHP lint superados; nueve Plugin Check sin errores; preparación y commit SVN correctos. Duración total: 4 min 38 s.
- Verificadas las nueve versiones nuevas y sus enlaces de descarga en las fichas de WordPress.org. Distribución automática pendiente de la espera de seis horas del directorio.
