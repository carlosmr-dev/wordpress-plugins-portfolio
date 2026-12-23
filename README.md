# WordPress Plugins — Carlos Martínez Romero

Catálogo de recuperación y mantenimiento de los plugins de [carlosmr96](https://profiles.wordpress.org/carlosmr96/).

Código: un repositorio independiente por plugin. Este repositorio contiene el inventario, las métricas y el procedimiento común. Las carpetas hermanas de plugins no se incluyen en este repositorio.

## CMR Free · 23 de diciembre de 2026

La colección reúne 32 plugins en repositorios públicos independientes. Los nueve con ficha en WordPress.org se registran en [plugins.json](plugins.json), los diez borradores anteriores en [new-plugins](new-plugins/README.md) y las trece candidatas 1.0.0 en este apartado.

| Plugin | Función | Código revisado |
| --- | --- | --- |
| [CMR Course Catalog](https://github.com/carlosmr-dev/cmr-course) | Catálogo de cursos con temario e inscripción | [8f696444](https://github.com/carlosmr-dev/cmr-course/commit/8f696444b1274770ad9a47dbc4e5a21af3745b50) |
| [CMR Dual CSS](https://github.com/carlosmr-dev/cmr-dual-css) | CSS independiente para web y administración | [a57cd82d](https://github.com/carlosmr-dev/cmr-dual-css/commit/a57cd82d09ef849c1286e2bff6b3924780189944) |
| [CMR Podcast](https://github.com/carlosmr-dev/cmr-episode) | Importación de episodios RSS y reproductor | [3017ea8f](https://github.com/carlosmr-dev/cmr-episode/commit/3017ea8fbc66f34eeeb8ca6931fe2ee32d4732d3) |
| [CMR Events Calendar](https://github.com/carlosmr-dev/cmr-event) | Agenda y calendario mensual de eventos | [738968a4](https://github.com/carlosmr-dev/cmr-event/commit/738968a424a2dbc4982288b09fb1646e49fe9837) |
| [CMR FAQ](https://github.com/carlosmr-dev/cmr-faq) | Preguntas frecuentes agrupadas | [52e680b4](https://github.com/carlosmr-dev/cmr-faq/commit/52e680b4a24e99441a05d3b2a1ab2fe4b83f7296) |
| [CMR Legal Fields](https://github.com/carlosmr-dev/cmr-legal-fields) | Datos del titular reutilizables con shortcodes | [70bcb3dc](https://github.com/carlosmr-dev/cmr-legal-fields/commit/70bcb3dc9edcab68eb783f3829648cbedcc16175) |
| [CMR Academy](https://github.com/carlosmr-dev/cmr-lesson) | Lecciones con seguimiento del progreso | [77fc6a7b](https://github.com/carlosmr-dev/cmr-lesson/commit/77fc6a7b8352e2211e7181e15c9c18656d337012) |
| [CMR Directory](https://github.com/carlosmr-dev/cmr-listing) | Directorio filtrable por categoría y localidad | [bdeff7f4](https://github.com/carlosmr-dev/cmr-listing/commit/bdeff7f41e519f74b25e76e180e562b86e00125a) |
| [CMR Members Content](https://github.com/carlosmr-dev/cmr-members) | Contenido para miembros por rol | [d6f5c962](https://github.com/carlosmr-dev/cmr-members/commit/d6f5c962797a3265f2052561bb1911466c1a3113) |
| [CMR Modal Login](https://github.com/carlosmr-dev/cmr-modal-login) | Acceso en ventana modal | [aa400368](https://github.com/carlosmr-dev/cmr-modal-login/commit/aa4003685de4e085a7a52d4b1ad0aba4db8eba19) |
| [CMR Page Snippets](https://github.com/carlosmr-dev/cmr-page-snippets) | Fragmentos en cabecera y pie por página | [fe00079e](https://github.com/carlosmr-dev/cmr-page-snippets/commit/fe00079e25fbcf5e1219fb278819a56251b95aaa) |
| [CMR Portfolio](https://github.com/carlosmr-dev/cmr-project) | Portfolio de proyectos y resultados | [ed476803](https://github.com/carlosmr-dev/cmr-project/commit/ed4768035c7c7b2b97c49874f049dbf6dbeed5ee) |
| [CMR Type & Icons](https://github.com/carlosmr-dev/cmr-type-icons) | Tipografías e iconos con versión seleccionable | [959d1676](https://github.com/carlosmr-dev/cmr-type-icons/commit/959d1676491ba53a3b887a84f1484d6b6b255f16) |

[Inventario CMR Free y huellas SHA-256 de los ZIP de entrega](cmr-free/inventory.json). Los enlaces apuntan a GitHub. La publicación en WordPress.org requiere una revisión independiente para cada plugin.

### Validación de CMR Free

Se probaron los ZIP individuales y la activación conjunta. Las 46 comprobaciones funcionales pasaron en cinco entornos con WordPress 6.0, 6.9.4 y 7.2 y PHP 7.4 o 8.2. Plugin Check 2.2.0 registró cero errores y 54 avisos entre los trece paquetes. Los avisos se refieren a filtros de lectura, carga de traducciones locales, consultas y una constante de caché.

En Chrome se probó la interfaz a 375 y 1440 píxeles. En el recorrido con doble factor se completó el acceso y se observó una excepción de transición en la pantalla de inicio de sesión que también se reprodujo sin CMR. No se declara compatibilidad completa con multisitio.

## Mantenimiento

Los nueve plugins publicados integran en `main` el mantenimiento de [las versiones estables](maintenance/release-manifest.json). El manifiesto conserva los commits originales de entrega. Los diez borradores de la primera ampliación siguen en desarrollo.

## Estado inicial · 17 diciembre 2026

| Plugin | Versión publicada | Instalaciones activas (mínimo mostrado) | Código original | Repositorio |
| --- | --- | ---: | --- | --- |
| [Change Autosave Time](https://wordpress.org/plugins/change-autosave-interval/) | 1.0.1 | 100+ | Recuperado | [GitHub](https://github.com/carlosmr-dev/change-autosave-interval) |
| [Change Empty Trash Time](https://wordpress.org/plugins/change-wp-empty-trash-time/) | 1.0.4 | 1.000+ | Recuperado | [GitHub](https://github.com/carlosmr-dev/change-wp-empty-trash-time) |
| [Disable Trash](https://wordpress.org/plugins/disable-trash/) | 1.0.4 | 60+ | Recuperado | [GitHub](https://github.com/carlosmr-dev/disable-trash) |
| [Disable WP Revisions](https://wordpress.org/plugins/disable-wp-revisions/) | 1.0.0 | 300+ | Recuperado | [GitHub](https://github.com/carlosmr-dev/disable-wp-revisions) |
| [Limit Revisions](https://wordpress.org/plugins/limit-revisions/) | 1.0.0 | 1.000+ | Recuperado | [GitHub](https://github.com/carlosmr-dev/limit-revisions) |
| [Remove Web Field From Comments Form](https://wordpress.org/plugins/remove-web-field-from-comments-form/) | 1.0.1 | 200+ | Recuperado | [GitHub](https://github.com/carlosmr-dev/remove-web-field-from-comments-form) |
| [Show User ID](https://wordpress.org/plugins/show-user-id/) | 1.0.0 | 700+ | Recuperado | [GitHub](https://github.com/carlosmr-dev/show-user-id) |
| [Show User Password](https://wordpress.org/plugins/show-user-password/) | 1.0.0 | 100+ | Recuperado | [GitHub](https://github.com/carlosmr-dev/show-user-password) |
| [Show User Registration Date](https://wordpress.org/plugins/show-user-registration-date/) | 1.0.0 | 800+ | Recuperado | [GitHub](https://github.com/carlosmr-dev/show-user-registration-date) |

Fuente: fichas públicas consultadas en Chrome el 17/12/2026. Suma de mínimos publicados: **4.260**, no usuarios únicos ni cifra exacta de sitios. Las cifras del perfil estaban desactualizadas frente a las fichas individuales; se han utilizado estas últimas. Descargas y sitios activos son métricas diferentes. No se han recuperado todavía las descargas acumuladas.

Todos muestran el aviso de falta de pruebas con las tres últimas versiones principales. Las fichas consultadas muestran `Tested up to: 6.1.17`; los nueve readme.txt originales declaran `6.1.1`. No interpretar ese campo como una prueba realizada ahora.

## Estructura local

- `C:\workspace\wordpress-plugins\repos\<slug>`: repositorio de trabajo de cada plugin.
- `C:\workspace\wordpress-plugins\portfolio`: este catálogo y documentación común.
- `C:\workspace\wordpress-plugins\originals`: ZIP originales y sus hashes, fuera de los repositorios.

No mover estas carpetas mientras GitHub Desktop las tenga registradas. Si se cambia de ubicación, actualizar su ruta en Desktop.

## Próximos pasos

1. Recuperación completada: nueve ZIP originales y archivos extraídos verificados mediante SHA-256.
2. Vinculación completada: nueve repositorios públicos bajo `carlosmr-dev` y todas las carpetas registradas en GitHub Desktop.
3. Auditoría y correcciones preparadas en nueve ramas de mantenimiento: consultar maintenance/RESULTADO.md.
4. Superadas 208 comprobaciones funcionales en WordPress Playground; completar los controles de publicación pendientes.
5. Priorizar un primer relanzamiento según utilidad, incidencias y adopción.
6. Completar inglés y español; priorizar otros idiomas según audiencia y revisión lingüística.
7. Preparar portfolio web y revisión mensual cuando esté terminada la recuperación.

## Reglas del proyecto

Ver [AGENTS.md](AGENTS.md), [MAINTENANCE.md](MAINTENANCE.md) y [AUDIT.md](AUDIT.md). El catálogo es ampliable: cada nuevo plugin tendrá ficha, repositorio, pruebas, documentación y responsable de mantenimiento.

GitHub se utilizará para desarrollo. Las versiones de WordPress.org se publicarán mediante SVN después de validar el paquete. El workflow manual de publicación está configurado con una credencial SVN guardada como secreto en GitHub. No hay publicación programada.

## Correcciones preparadas

[Resultado, pruebas y enlaces de comparación](maintenance/RESULTADO.md). Nueve versiones candidatas con inglés y español. Las nueve actualizaciones ya están publicadas en WordPress.org. La tabla inicial es histórica; las versiones actuales están en plugins.json y maintenance/publication-result.json. WordPress.org anuncia unas seis horas de espera para distribuirlas como actualizaciones automáticas.

## Publicación completada

17/12/2026: nueve Plugin Check sin errores y nueve versiones nuevas verificadas en sus fichas de WordPress.org. [Ejecución correcta](https://github.com/carlosmr-dev/wordpress-plugins-portfolio/actions/runs/50087743851). Detalles en [PUBLICACION.md](maintenance/PUBLICACION.md).

## Nuevos plugins en desarrollo

[Diez borradores independientes con código, traducciones y pruebas](new-plugins/README.md). Todavía no se han enviado a WordPress.org.
