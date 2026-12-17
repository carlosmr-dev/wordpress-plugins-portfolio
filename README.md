# WordPress Plugins — Carlos Martínez Romero

Catálogo de recuperación y mantenimiento de los plugins de [carlosmr96](https://profiles.wordpress.org/carlosmr96/).

Código: un repositorio independiente por plugin. Este repositorio contiene el inventario, las métricas y el procedimiento común. Las carpetas hermanas de plugins no se incluyen en este repositorio.

## Estado inicial · 17 diciembre 2026

| Plugin | Versión publicada | Instalaciones activas (mínimo mostrado) | Código original |
| --- | --- | ---: | --- |
| [Change Autosave Time](https://wordpress.org/plugins/change-autosave-interval/) | 1.0.1 | 100+ | Recuperado |
| [Change Empty Trash Time](https://wordpress.org/plugins/change-wp-empty-trash-time/) | 1.0.4 | 1.000+ | Recuperado |
| [Disable Trash](https://wordpress.org/plugins/disable-trash/) | 1.0.4 | 60+ | Recuperado |
| [Disable WP Revisions](https://wordpress.org/plugins/disable-wp-revisions/) | 1.0.0 | 300+ | Recuperado |
| [Limit Revisions](https://wordpress.org/plugins/limit-revisions/) | 1.0.0 | 1.000+ | Descarga pendiente |
| [Remove Web Field From Comments Form](https://wordpress.org/plugins/remove-web-field-from-comments-form/) | 1.0.1 | 200+ | Descarga pendiente |
| [Show User ID](https://wordpress.org/plugins/show-user-id/) | 1.0.0 | 700+ | Descarga pendiente |
| [Show User Password](https://wordpress.org/plugins/show-user-password/) | 1.0.0 | 100+ | Descarga pendiente |
| [Show User Registration Date](https://wordpress.org/plugins/show-user-registration-date/) | 1.0.0 | 800+ | Descarga pendiente |

Fuente: fichas públicas consultadas en Chrome el 17/12/2026. Suma de mínimos publicados: **4.260**, no usuarios únicos ni cifra exacta de sitios. Las cifras del perfil estaban desactualizadas frente a las fichas individuales; se han utilizado estas últimas. Descargas y sitios activos son métricas diferentes. No se han recuperado todavía las descargas acumuladas.

Todos muestran el aviso de falta de pruebas con las tres últimas versiones principales. La ficha muestra `Tested up to: 6.1.17`; comprobar también el readme original. No interpretar ese campo como una prueba realizada ahora.

## Estructura local

- `C:\workspace\wordpress-plugins\repos\<slug>`: repositorio de trabajo de cada plugin.
- `C:\workspace\wordpress-plugins\portfolio`: este catálogo y documentación común.
- `C:\workspace\wordpress-plugins\originals`: ZIP originales y sus hashes, fuera de los repositorios.

No mover estas carpetas mientras GitHub Desktop las tenga registradas. Si se cambia de ubicación, actualizar su ruta en Desktop.

## Próximos pasos

1. Completar la recuperación y verificar cada ZIP y su inventario SHA-256.
2. Vincular todos los repositorios con `neothegod1996` en GitHub y registrarlos en GitHub Desktop.
3. Auditar permisos, validación, escape, compatibilidad, traducciones y comportamiento de cada plugin.
4. Preparar un entorno aislado con WordPress y PHP para pruebas funcionales y de actualización.
5. Priorizar un primer relanzamiento según utilidad, incidencias y adopción.
6. Completar inglés y español; priorizar otros idiomas según audiencia y revisión lingüística.
7. Preparar portfolio web y revisión mensual cuando esté terminada la recuperación.

## Reglas del proyecto

Ver [AGENTS.md](AGENTS.md), [MAINTENANCE.md](MAINTENANCE.md) y [AUDIT.md](AUDIT.md). El catálogo es ampliable: cada nuevo plugin tendrá ficha, repositorio, pruebas, documentación y responsable de mantenimiento.

GitHub se utilizará para desarrollo. Las versiones de WordPress.org se publicarán mediante SVN después de validar el paquete. No se han configurado credenciales SVN ni publicación automática.
