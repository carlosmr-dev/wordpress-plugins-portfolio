# WordPress Plugins — Carlos Martínez Romero

Catálogo de recuperación y mantenimiento de los plugins de [carlosmr96](https://profiles.wordpress.org/carlosmr96/).

Código: un repositorio independiente por plugin. Este repositorio contiene el inventario, las métricas y el procedimiento común. Las carpetas hermanas de plugins no se incluyen en este repositorio.

## Plugins gratuitos · 23 de diciembre de 2026

La colección reúne 32 plugins en repositorios públicos independientes. Los nueve con ficha en WordPress.org se registran en [plugins.json](plugins.json), los diez borradores anteriores en [new-plugins](new-plugins/README.md) y las trece candidatas 1.0.0 en este apartado.

| Plugin | Función | Código revisado |
| --- | --- | --- |
| [Simple Course Catalog](https://github.com/carlosmr-dev/simple-course-catalog) | Catálogo de cursos con temario e inscripción | [24ce1125](https://github.com/carlosmr-dev/simple-course-catalog/commit/24ce11259a5486628e86a023f1f590bc68209446) |
| [Frontend & Backend CSS](https://github.com/carlosmr-dev/frontend-backend-css) | CSS independiente para web y administración | [f4c28e8b](https://github.com/carlosmr-dev/frontend-backend-css/commit/f4c28e8b5b058a0a58aaa71d4952fcf01ccbd8f3) |
| [Simple Podcast Importer](https://github.com/carlosmr-dev/simple-podcast-importer) | Importación de episodios RSS y reproductor | [eb889df3](https://github.com/carlosmr-dev/simple-podcast-importer/commit/eb889df362deb3d03bf883af017fcd1e75761f27) |
| [Basic Event Calendar](https://github.com/carlosmr-dev/basic-event-calendar) | Agenda y calendario mensual de eventos | [c04a3b18](https://github.com/carlosmr-dev/basic-event-calendar/commit/c04a3b18be27c8481fd7426cc2ad542cce2c363d) |
| [Simple FAQ Accordion](https://github.com/carlosmr-dev/simple-faq-accordion) | Preguntas frecuentes agrupadas | [87c4e47e](https://github.com/carlosmr-dev/simple-faq-accordion/commit/87c4e47e2f04e5dc7bf94598a710698b2c25b82e) |
| [Legal Text Fields](https://github.com/carlosmr-dev/legal-text-fields) | Datos del titular reutilizables con shortcodes | [6c4310c3](https://github.com/carlosmr-dev/legal-text-fields/commit/6c4310c3a90a2a7ccbe9421e3ab482437153ad4e) |
| [Lesson Progress Tracker](https://github.com/carlosmr-dev/lesson-progress-tracker) | Lecciones con seguimiento del progreso | [e227ffcf](https://github.com/carlosmr-dev/lesson-progress-tracker/commit/e227ffcfaffef6707b8fe062cff6ef79a1a08447) |
| [Simple Local Directory](https://github.com/carlosmr-dev/simple-local-directory) | Directorio filtrable por categoría y localidad | [89d85b05](https://github.com/carlosmr-dev/simple-local-directory/commit/89d85b0589bfb727423266e0df47af0204ff3dd8) |
| [Members Only Shortcodes](https://github.com/carlosmr-dev/members-only-shortcodes) | Contenido para miembros por rol | [c3e5eb89](https://github.com/carlosmr-dev/members-only-shortcodes/commit/c3e5eb89f80c6f0792b1624fc75016e26a985b9f) |
| [Simple Login Modal](https://github.com/carlosmr-dev/simple-login-modal) | Acceso en ventana modal | [69ad288a](https://github.com/carlosmr-dev/simple-login-modal/commit/69ad288a03b8fcfd4ce778b23b596d932f3a901c) |
| [Page Script Inserter](https://github.com/carlosmr-dev/page-script-inserter) | Fragmentos en cabecera y pie por página | [53bf2cc5](https://github.com/carlosmr-dev/page-script-inserter/commit/53bf2cc5fc7cf2bc89249f376ef29932a7449982) |
| [Simple Project Portfolio](https://github.com/carlosmr-dev/simple-project-portfolio) | Portfolio de proyectos y resultados | [91dccd55](https://github.com/carlosmr-dev/simple-project-portfolio/commit/91dccd55d072e2f17ba90d5ae176a4e4e15dfca0) |
| [Font & Icon Loader](https://github.com/carlosmr-dev/font-icon-loader) | Tipografías e iconos con versión seleccionable | [60d68523](https://github.com/carlosmr-dev/font-icon-loader/commit/60d6852320563ac06bf91af69b9ef612e1af9c6f) |

[Inventario de plugins gratuitos y huellas SHA-256 de los ZIP de entrega](cmr-free/inventory.json). Los enlaces apuntan a GitHub. La publicación en WordPress.org requiere una revisión independiente para cada plugin.

### Validación de plugins gratuitos

Con los nombres definitivos se probó cada ZIP por separado y se repitieron las 46 comprobaciones conjuntas en WordPress 7.2 con PHP 7.4 y 8.2. Se conservan los shortcodes y los datos de las versiones anteriores. Plugin Check 2.2.0 registró cero errores y 54 avisos entre los trece paquetes. Los avisos se refieren a filtros de lectura, carga de traducciones locales, consultas y una constante de caché.

Antes del cambio de nombres, en Chrome se probó la interfaz a 375 y 1440 píxeles. En el recorrido con doble factor se completó el acceso y se observó una excepción de transición en la pantalla de inicio de sesión que también se reprodujo sin estos plugins. No se declara compatibilidad completa con multisitio.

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
