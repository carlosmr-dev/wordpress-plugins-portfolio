# Revisión completa del código publicado

Carlos Martínez Romero · 17 diciembre 2026

## Resultado y alcance

Los nueve plugins son pequeños y recuperables. Ocho permiten plantear una actualización conservadora. **Show User Password requiere una decisión de diseño antes del relanzamiento**, porque expone hashes de contraseñas en el navegador.

Revisados todos los archivos PHP, los nueve readme.txt y los catálogos: **52 archivos originales, 13 PHP / 412 líneas, 34 archivos de texto UTF-8 válidos y ocho MO**. Los ocho MO se pueden leer y coinciden con sus PO. No hay nombres de funciones duplicados entre plugins.

La revisión es **estática**, contrastada con documentación y código oficial de WordPress. No se han ejecutado PHP, Plugin Check, PHPCS ni un WordPress con base de datos. No hay PHP disponible en las rutas habituales y falló la descarga de una distribución portátil oficial. La consulta remota de etiquetas SVN tampoco estuvo disponible. No se certifica compatibilidad ni se afirma que las actualizaciones actuales estén rotas.

El [script de inventario](../../scripts/audit_inventory.py) reproduce integridad, metadatos y lectura gettext. [inventory.json](inventory.json) conserva sus resultados. No ejecuta PHP ni es un escáner de vulnerabilidades.

## Hallazgos por prioridad

P1: resolver antes de relanzar; P2: primera actualización; P3: robustez, mantenimiento o documentación.

### A01 · P1 · Exposición de hashes en Show User Password

[show-user-password.php:23](https://github.com/neothegod1996/show-user-password/blob/main/show-user-password.php#L23) devuelve directamente `$user->user_pass` a una columna de usuarios, sin autorización adicional específica. No son contraseñas en claro ni una ruta anónima: la exposición se produce dentro del acceso a la tabla de usuarios. Aun así, envía al navegador información que facilita ataques fuera de línea y no es necesaria para administrar usuarios.

«MD5 Password» también es una denominación incorrecta: desde WordPress 6.8 el valor predeterminado es bcrypt, y pueden coexistir hashes anteriores. No se usaron usuarios ni hashes reales en esta revisión.

**Acción:** conservar el histórico y rediseñar para mostrar únicamente el tipo de hash o un indicador de migración, con permisos explícitos, sin enviar el hash completo ni parcial al HTML. Ocultar una columna mediante CSS no resuelve la exposición.

### A02 · P1 · Un valor inválido puede desactivar la papelera

[change-wp-empty-trash-time.php:32](https://github.com/neothegod1996/change-wp-empty-trash-time/blob/main/change-wp-empty-trash-time.php#L32) aplica `absint()` sin validar contenido y después define `EMPTY_TRASH_DAYS`. Vacío o texto no numérico puede convertirse en cero. En WordPress, cero desactiva la papelera y el siguiente borrado puede ser permanente. Es una deducción del código y del núcleo consultado, pendiente de reproducir en un sitio aislado; el ajuste es administrativo.

**Acción:** cero solo como elección explícita y explicada; rechazar vacío, texto, arrays y valores fuera de rango conservando el ajuste anterior. Mostrar errores de validación.

### A03 · P2 · Opciones inexistentes y entradas incompletas

Los cuatro plugins con ajustes leen `$settings['one']` sin normalizar el resultado de `get_option()`. Afecta a [Autosave:25](https://github.com/neothegod1996/change-autosave-interval/blob/main/change-autosave-interval.php#L25), [Empty Trash:25](https://github.com/neothegod1996/change-wp-empty-trash-time/blob/main/change-wp-empty-trash-time.php#L25), [Limit Revisions:25](https://github.com/neothegod1996/limit-revisions/blob/main/limit-wordpress-revisions.php#L25) y [Remove Web Field:55](https://github.com/neothegod1996/remove-web-field-from-comments-form/blob/main/remove-web-field-from-comments-form.php#L55).

En una instalación limpia, la opción puede no existir. El plugin de comentarios hace esa lectura durante `plugins_loaded`, también en peticiones públicas. Los saneadores leen `$input['one']` sin comprobarlo; una casilla desmarcada normalmente no envía ese campo. Pueden aparecer avisos de clave/tipo y conversiones implícitas que hay que corregir. No se clasifica como fallo fatal universal.

**Acción:** defaults explícitos, comprobación de tipo array y claves, y tratamiento de casilla desmarcada sin avisos.

### A04 · P2 · Conversión numérica en lugar de validación

Autosave y Limit Revisions comparten el uso de `absint()`: negativos pasan a positivos, decimales se truncan y texto puede acabar en cero. Cero desactiva revisiones ordinarias. En autosave no se atribuye una frecuencia concreta de peticiones sin probar los editores.

**Acción:** distinguir cero válido de error, comprobar sintaxis y límites, conservar el valor previo ante errores. Elegir y validar un mínimo razonable de autosave. Los campos HTML no sustituyen la validación del servidor.

### A05 · P2 · Internacionalización incorrecta en tres plugins

| Plugin | Evidencia |
| --- | --- |
| Autosave | Cabecera `change-autosave-interval`, pero carga y utiliza `change-wordpress-autosave-interval`. Archivos con nombre antiguo; etiqueta Autosave interval sin dominio ni entrada en PO/MO. |
| Empty Trash | Dominio cargado `change-wp-empty-trash-time`, pero PO/MO llamados `change-wordpress-empty-trash-time-*`. Los MO incluidos no tienen el nombre esperado por esa carga. Un paquete externo correcto podría suplirlos. |
| Limit Revisions | Cabecera `limit-revisions`, carga/textos `limit-wordpress-revisions`. Archivos antiguos y etiqueta Limit of revisions sin dominio ni entrada en PO/MO. |

Remove Web Field tiene nombres coherentes y sus dos textos de interfaz están en los catálogos. Registration Date tiene una etiqueta fija sin internacionalizar; la etiqueta fija de Password además necesita rediseño. No se exige traducir la abreviatura ID.

**Acción:** dominio igual al slug, renombrar/regenerar catálogos y extraer todas las cadenas antes de añadir idiomas. Los MO no están corruptos: fallan identificación y cobertura. Revisar también nombres de proyecto antiguos y entidades HTML en traducciones.

### A06 · P2 · Conflictos silenciosos entre plugins

Change Empty Trash Time / Disable Trash comparten `EMPTY_TRASH_DAYS`; Limit Revisions / Disable WP Revisions comparten `WP_POST_REVISIONS`. Se ejecutan con la prioridad predeterminada: gana quien defina primero la constante y el otro queda sin efecto, sin aviso. Una constante predefinida en wp-config.php también prevalece.

**Acción:** indicar el valor efectivo y los conflictos; deshabilitar ajustes ineficaces o definir una política clara. Para revisiones puede valorarse `wp_revisions_to_keep` sin ignorar otras configuraciones.

`plugins_loaded` no llega tarde por sí mismo: en el núcleo consultado se ejecuta antes de `wp_functionality_constants()`. No debe trasladarse toda la ejecución a `init` sin comprobar consecuencias.

### A07 · P2 · Preparación de publicación incoherente

Los nueve readme.txt declaran `Stable tag: 4.3`, mientras PHP declara 1.0.x. Falta comprobar las etiquetas SVN existentes antes de modificarlo. **No se ha demostrado una rotura actual de actualizaciones**. La próxima release deberá coordinar cabecera, changelog, stable tag y etiqueta SVN.

El directorio normaliza `Tested up to` por rama: 6.1.1 en el paquete y 6.1.17 en la web no implican por sí solos un fallo. La antigüedad de las pruebas sí requiere validar las versiones objetivo.

Remove Web Field tiene nueve tags, Password seis y Registration Date ocho; la guía del directorio limita a cinco. Normalizar `GPL+2` de la cabecera con la denominación GPLv2 o posterior del readme; no se ha identificado una incompatibilidad de licencia con terceros.

### A08 · P2 · Accesibilidad de los cuatro ajustes

Los controles no tienen `id` ni `label_for` en `add_settings_field()`. El texto de la fila no queda asociado explícitamente al input. Los números se muestran como texto sin información de rango.

**Acción:** etiqueta asociada, ayuda accesible y errores claros; `type=number`, `min` y `step` cuando corresponda, además de validación del servidor.

### A09 · P3 · Escape y robustez de callbacks

Los cuatro textos de ayuda traducibles se imprimen con `__()` sin escape contextual; usar `esc_html__()` si no necesitan marcado. Los valores/nombres de inputs sí usan `esc_attr()`. No se ha demostrado una XSS desde un formulario público: es una mejora de defensa.

Las tres columnas llaman a `get_userdata()` antes de comprobar si les corresponde la columna; ID ni utiliza el resultado. Password y Registration Date no contemplan que devuelva `false`. Registration Date devuelve fecha cruda sin formato localizado ni escape explícito. No se presupone que eso permita XSS con datos normales de fecha.

Las funciones anidadas acaban siendo globales y no son reentrantes; simplificar declaraciones. No se ha observado una segunda invocación en el ciclo normal. Añadir guardas ABSPATH a archivos principales; su ausencia no demuestra por sí sola revelación de fuente o ejecución remota.

### A10 · P3 · Documentación inexacta

- Autosave tiene una descripción corta sobre vaciar la papelera y ruta manual `change-autosave-time`, distinta del slug real.
- Disable WP Revisions afirma en la descripción corta que elimina contenido permanentemente. Debe explicar revisiones ordinarias, autosaves y datos existentes con precisión.
- Limit Revisions no debe prometer una limpieza instantánea de todas las entradas históricas: el núcleo aplica retención al guardar de nuevo.
- Remove Web Field quita `url` del formulario estándar. No limpia URLs ya guardadas, no añade validación del envío de author_url ni garantiza bloquear formularios externos o spam. La frase sobre una constante predefinida no corresponde a su código.
- Mejorar captions de capturas, erratas, changelogs vacíos y explicaciones del borrado y de conflictos.

### A11 · P3 · Ciclo de vida y empaquetado

Los cuatro uninstall.php verifican `WP_UNINSTALL_PLUGIN` y borran su opción mediante la API. Es correcto para un sitio. No recorren una red: si se ofrece multisitio, definir y probar esa limpieza. Los otros cinco no crean opciones propias.

`.distignore` no excluye archivos por sí mismo de un ZIP manual o una copia a SVN. El empaquetado debe filtrar instrucciones de agentes y desarrollo y comprobar su contenido. No se encontraron dependencias Composer/NPM, scripts externos, consultas SQL propias ni rutas AJAX/REST personalizadas en el original inspeccionado.

## Precisiones para evitar falsos positivos

1. Los ajustes utilizan la Settings API en General; no hay handler propio que justifique marcar automáticamente falta de nonce/capacidad como vulnerabilidad. Se probará el flujo real de options.php y roles.
2. `add_action()` delega en `add_filter()`: usarlo para columnas es confuso, no evidencia de que no funcionen.
3. Se confirmó el orden correcto de carga de constantes. El problema es la convivencia y la información al usuario.
4. No se encontró evidencia de malware, robo anónimo de contraseñas o SQL injection en el código inspeccionado. No equivale a certificar ausencia de todo defecto.
5. Los originales permanecen idénticos a los ZIP; esta revisión no cambia implementaciones ni publica versiones en WordPress.org.

## Orden propuesto de corrección

| Orden | Plugin | Primera intervención |
| --- | --- | --- |
| 1 | Show User Password | Decidir utilidad segura sin hashes; mantener histórico. |
| 2 | Change Empty Trash Time | Evitar cero accidental; defaults, validación, MO y conflictos. |
| 3 | Limit Revisions | Validación, defaults, dominio, catálogos y convivencia. |
| 4 | Change Autosave Interval | Defaults, límites, traducciones y ambos editores. |
| 5 | Remove Web Field | Instalación limpia, casilla desmarcada, accesibilidad y alcance real. |
| 6 | Show User Registration Date | Callback, fecha, escape y etiqueta traducible. |
| 7 | Show User ID | Simplificar callback y comprobar tabla de usuarios. |
| 8 | Disable WP Revisions | Conflictos, descripción, metadatos y autosave. |
| 9 | Disable Trash | Conflictos y pruebas de borrado con datos desechables. |

## Pruebas pendientes antes de una release

| Caso | Resultado requerido |
| --- | --- |
| Instalación limpia | Abrir General y página pública sin opciones: sin avisos de clave o tipo. |
| Guardado numérico | Entero, vacío, texto, negativo, decimal, array, clave ausente y exceso: conservar valor anterior ante error. |
| Papelera | Retención positiva y cero explícito en contenido desechable; nunca borrado permanente por entrada inválida. |
| Casilla de comentarios | Marcar/desmarcar/guardar sin avisos y restaurar el campo al desmarcar. |
| Convivencia | Parejas de plugins y constantes de wp-config.php: interfaz coherente con valor efectivo. |
| Revisiones | Máximo, autosaves y momento de limpieza; repetir con ambos plugins. |
| Autosave | Verificar frecuencia real en editores clásico y de bloques. |
| Usuarios | ID inexistente, otras columnas, roles y fechas; rediseño de Password sin hashes en HTML. |
| Idiomas | es_ES/en_US con y sin paquetes externos; etiquetas, ayudas y metadatos. |
| Ciclo de vida | Actualizar preservando opciones; desactivar, desinstalar y multisitio si se soporta. |
| Publicación | PHP lint, Plugin Check, estándares WordPress, matriz de versiones, ZIP limpio y etiquetas SVN. |

## Referencias oficiales consultadas

- [Arranque wp-settings.php](https://github.com/WordPress/WordPress/blob/master/wp-settings.php) y [constantes funcionales](https://developer.wordpress.org/reference/functions/wp_functionality_constants/).
- [absint](https://developer.wordpress.org/reference/functions/absint/), [wp_trash_post](https://developer.wordpress.org/reference/functions/wp_trash_post/) y [wp_scheduled_delete](https://developer.wordpress.org/reference/functions/wp_scheduled_delete/).
- [Hash de contraseñas](https://developer.wordpress.org/reference/functions/wp_hash_password/).
- [Internacionalización](https://developer.wordpress.org/plugins/internationalization/how-to-internationalize-your-plugin/) y [readme y stable tag](https://developer.wordpress.org/plugins/wordpress-org/how-your-readme-txt-works/).
- [Revisiones](https://wordpress.org/documentation/article/revisions/) y [wp_revisions_to_keep](https://developer.wordpress.org/reference/functions/wp_revisions_to_keep/).
- [add_action](https://developer.wordpress.org/reference/functions/add_action/), [register_setting](https://developer.wordpress.org/reference/functions/register_setting/) y [columnas de usuarios](https://developer.wordpress.org/reference/hooks/manage_users_custom_column/).
- [get_userdata](https://developer.wordpress.org/reference/functions/get_userdata/) y [campos del formulario](https://developer.wordpress.org/reference/hooks/comment_form_default_fields/).
