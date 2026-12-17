# Auditoría inicial — 17 diciembre 2026

Revisión estática preliminar de los cuatro paquetes recuperados. No se ha ejecutado WordPress ni PHP. No es una certificación de seguridad o compatibilidad.

| Plugin | Hallazgo observado | Acción pendiente |
| --- | --- | --- |
| Change Autosave Interval | Cabecera `change-autosave-interval`, pero carga y utiliza `change-wordpress-autosave-interval`; una cadena no especifica dominio. | Unificar dominio y regenerar traducciones. |
| Change Autosave Interval | Acceso a `$settings['one']` sin valor por defecto en el formulario. El saneado convierte negativos mediante absint y permite cero. | Probar instalación limpia y definir límites y mensajes claros. |
| Change Empty Trash Time | Acceso a `$settings['one']` sin valor por defecto. Texto traducible impreso sin escape contextual explícito. | Probar instalación limpia y revisar escape/validación. |
| Disable Trash | Define EMPTY_TRASH_DAYS=0 cuando aún no existe. | Probar efecto con WordPress actual y coexistencia con Change Empty Trash Time. |
| Disable WP Revisions | La descripción afirma eliminación permanente del contenido, mientras el código configura WP_POST_REVISIONS=0. | Corregir explicación y verificar efecto real, sin prometer borrado de revisiones existentes. |
| Cuatro plugins recuperados | Cabecera de licencia `GPL+2` y ausencia de guarda ABSPATH en archivos principales. | Revisar cabecera de licencia y guardas según ejecución prevista. |
| Cinco plugins restantes | No se dispone aún de sus paquetes locales. | Recuperar antes de emitir conclusiones sobre el código. |

## Pendiente antes de publicar

Revisar readme y licencia, Plugin Check, compatibilidad con versiones objetivo de WordPress/PHP, pruebas funcionales, rutas de actualización y desinstalación, accesibilidad de ajustes y traducciones. No se han cambiado archivos PHP ni readme.txt publicados durante esta recuperación.
