# Publicación preparada — 17 diciembre 2026

El propietario ha autorizado publicar las nueve actualizaciones. Todavía no se ha enviado ningún commit a WordPress.org.

El workflow manual `.github/workflows/wordpress-release.yml` construye paquetes desde los nueve commits exactos de `release-manifest.json`, comprueba sintaxis PHP y ejecuta Plugin Check oficial para cada plugin. Solo después de que pasen todos prepara SVN. Sin marcar `publish`, realiza una simulación sin commit. Con `publish`, requiere el secreto de repositorio `WPORG_SVN_PASSWORD` para el usuario `carlosmr96`.

La construcción conserva los bytes de PHP y catálogos revisados. En los readme sustituye «Maintenance candidate» por «Maintenance update» y elimina la nota de candidato pendiente. `release-files.json`, incluido en el artefacto de cada ejecución, registra los hashes efectivos del paquete publicado. Los paquetes solo contienen PHP, readme y traducciones.

La subida se prepara para los nueve plugins antes de enviar un único commit SVN. No sobrescribe etiquetas existentes; conserva las carpetas `assets` y el historial de versiones. No se debe relanzar una publicación que haya confirmado el commit sin comprobar antes su resultado. Si WordPress.org exige confirmación de versiones por correo, el commit aceptado no basta para considerar publicada la actualización: también debe confirmarse y comprobarse la descarga pública.

## Credencial pendiente

La sesión web no autentica SVN. Introducir la contraseña SVN de WordPress.org directamente en la interfaz de secretos de GitHub, con el nombre `WPORG_SVN_PASSWORD`, sin enviarla por chat ni guardarla en archivos. Este secreto permitirá al workflow publicar en los plugins accesibles a la cuenta `carlosmr96`. No se guarda ninguna credencial en Git y SVN usa `--no-auth-cache` y contraseña por stdin.

## Estado de comprobaciones

- 208 comprobaciones funcionales previas: superadas; ver RESULTADO.md.
- Construcción local de los nueve paquetes finales: superada.
- Primera ejecución GitHub #1: construcción y PHP lint superados. Plugin Check detectó tres errores de comentarios de traductores en Autosave, Empty Trash y Limit Revisions; corregidos sin cambios de lógica. Pendiente comprobar la ejecución con esos tres commits actualizados.
- Los avisos de nombres y slugs históricos con «WP», descripciones, finales de línea y acciones Node no se han clasificado como fallos funcionales. Los slugs existentes se conservan para mantener las actualizaciones.
- Simulación SVN: todavía no ejecutada porque la comprobación anterior detuvo el proceso.
- Publicación y verificación de versiones públicas: pendientes.
