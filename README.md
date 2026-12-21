# WordPress Plugins — Carlos Martínez Romero

Catálogo de recuperación y mantenimiento de los plugins de [carlosmr96](https://profiles.wordpress.org/carlosmr96/).

Código: un repositorio independiente por plugin. Este repositorio contiene el inventario, las métricas y el procedimiento común. Las carpetas hermanas de plugins no se incluyen en este repositorio.

## Mantenimiento

Los nueve plugins publicados integran en `main` el mantenimiento de [las versiones estables](maintenance/release-manifest.json). El manifiesto conserva los commits originales de entrega. Los otros diez plugins siguen en desarrollo.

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
