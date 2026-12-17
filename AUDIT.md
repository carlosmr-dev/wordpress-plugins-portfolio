# Auditoría inicial — 17 diciembre 2026

Revisión estática preliminar de los nueve paquetes recuperados. No se ha ejecutado WordPress ni PHP. No es una certificación de seguridad o compatibilidad.

| Plugin | Hallazgo observado | Acción pendiente |
| --- | --- | --- |
| Change Autosave Interval | Cabecera `change-autosave-interval`, pero carga y utiliza `change-wordpress-autosave-interval`; una cadena no especifica dominio. | Unificar dominio y regenerar traducciones. |
| Change Autosave Interval | Acceso a `$settings['one']` sin valor por defecto en el formulario. El saneado convierte negativos mediante absint y permite cero. | Probar instalación limpia y definir límites y mensajes claros. |
| Change Empty Trash Time | Acceso a `$settings['one']` sin valor por defecto. Texto traducible impreso sin escape contextual explícito. | Probar instalación limpia y revisar escape/validación. |
| Disable Trash | Define EMPTY_TRASH_DAYS=0 cuando aún no existe. | Probar efecto con WordPress actual y coexistencia con Change Empty Trash Time. |
| Disable WP Revisions | La descripción afirma eliminación permanente del contenido, mientras el código configura WP_POST_REVISIONS=0. | Corregir explicación y verificar efecto real, sin prometer borrado de revisiones existentes. |
| Nueve plugins recuperados | Cabecera de licencia `GPL+2` y ausencia de guarda ABSPATH en archivos principales. | Revisar cabecera de licencia y guardas según ejecución prevista. |
| Limit Revisions | Cabecera `limit-revisions`, pero carga y utiliza `limit-wordpress-revisions`; la etiqueta del ajuste no especifica dominio. También hay acceso a una opción sin valor por defecto. | Unificar dominio, probar instalación limpia y definir límites numéricos. |
| Remove Web Field From Comments Form | Lecturas de `$settings['one']` y `$input['one']` sin comprobar existencia; texto traducible sin escape contextual explícito. | Probar instalación limpia y casilla desmarcada; revisar validación y escape. |
| Show User ID | Consulta get_userdata aunque devuelve directamente user_id; usa add_action para una interfaz de filtro. | Simplificar callback, revisar escape y registrar como filtro tras pruebas. |
| Show User Password | Devuelve el hash almacenado en user_pass para mostrarlo en la tabla de usuarios; el texto lo denomina MD5 de forma fija. | Revisar con prioridad el diseño y los permisos antes de reutilizar o promover el plugin. Conservar código histórico durante la recuperación. |
| Show User Registration Date | Etiqueta Registration date sin internacionalizar; lectura directa de una propiedad del usuario sin comprobar que get_userdata haya devuelto un usuario. | Revisar traducción, presentación de fecha y tratamiento de errores. |
| Paquetes importados | Los readme.txt declaran Stable tag 4.3 mientras las cabeceras PHP declaran 1.0.x. Tested up to del paquete debe diferenciarse de la ficha web consultada. | Revisar metadatos y estructura SVN antes de preparar una nueva release. |

## Pendiente antes de publicar

Revisar readme y licencia, Plugin Check, compatibilidad con versiones objetivo de WordPress/PHP, pruebas funcionales, rutas de actualización y desinstalación, accesibilidad de ajustes y traducciones. No se han cambiado archivos PHP ni readme.txt publicados durante esta recuperación.
