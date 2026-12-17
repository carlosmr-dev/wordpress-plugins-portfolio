# Estado de configuración — 17 diciembre 2026

## Completado

- Nueve repositorios Git locales con rama main, documentación e instrucciones compartidas para ChatGPT y Claude.
- Nueve plugins y el catálogo registrados en GitHub Desktop, conservando los repositorios anteriores de Telegram.
- Cuenta GitHub utilizada: neothegod1996.
- Catálogo público: https://github.com/neothegod1996/wordpress-plugins-portfolio
- Cuatro repositorios públicos con el código original recuperado y documentación en commits separados:
  - https://github.com/neothegod1996/change-autosave-interval
  - https://github.com/neothegod1996/change-wp-empty-trash-time
  - https://github.com/neothegod1996/disable-trash
  - https://github.com/neothegod1996/disable-wp-revisions
- Copias de ZIP originales y manifest.json con SHA-256 en la carpeta hermana originals.
- Comprobación byte a byte mediante SHA-256 entre archivos originales de cada ZIP disponible y los archivos extraídos.
- Revisión estática preliminar documentada en AUDIT.md.

## Pendiente por bloqueo de descarga

Los siguientes repositorios locales contienen solo la estructura de desarrollo; todavía no son copias instalables ni se han publicado en GitHub:

1. limit-revisions
2. remove-web-field-from-comments-form
3. show-user-id
4. show-user-password
5. show-user-registration-date

Si se descargan sus ZIP en Descargas, ejecutar import-downloads.ps1 desde este catálogo. El script valida las rutas del ZIP y evita sobrescribir código ya recuperado. Después verificar el paquete, guardar el commit de importación, actualizar las fichas y publicar desde GitHub Desktop.

## Trabajo posterior

Auditoría completa, correcciones, pruebas funcionales, traducciones adicionales, portfolio web y programación del mantenimiento mensual. Ninguna versión se ha publicado o actualizado en WordPress.org durante la configuración. No existe todavía mantenimiento automático programado.
