# Estado de los diez borradores

Código y paquetes creados. Inglés y español incluidos. Verificaciones locales de estructura, dominios, catálogos y empaquetado ejecutadas por el generador.

Prueba real ejecutada en WordPress Playground: WordPress 7.2, PHP 8.4.28, SQLite/WASM. Los diez plugins activos a la vez. Resultado final: 62 comprobaciones de administración y 19 de la parte pública; 81 superadas, cero fallos y cero avisos PHP de los plugins. El arranque correcto confirma que los doce archivos PHP de distribución se pueden cargar en ese intérprete; no se ha ejecutado un comando php -l independiente.

Casos cubiertos: columnas en entradas, páginas y tipo personalizado jerárquico; permisos; salida escapada; editor inexistente; metadatos de tamaño ausentes o inválidos; ajustes registrados con Settings API; enteros inválidos y límites; dimensiones de imágenes por cabecera real en uploads y sideloads; opciones sin seleccionar; administrador protegido; URLs propias y externas; enlaces explícitos en comentarios; URLs almacenadas intactas; cinco catálogos españoles cargados en ejecución y cadenas traducidas; ningún recurso público propio registrado.

Las pruebas son reproducibles con tests/blueprint.json y tests/runtime.php. El escenario instala exactamente los bytes PHP/MO incluidos en plugins/. Se corrigió la preparación de la prueba para cargar WP_Screen, vaciar el caché de traducciones y aislar home_url del reescrito de URLs de Playground. No se cambió la lógica de los plugins a consecuencia de esos ajustes del entorno.

Pendientes antes de publicación: Plugin Check, revisión visual completa, instalación/actualización/desinstalación mediante la interfaz, validación de bloques de comentarios en distintos temas, MySQL/MariaDB, multisitio y versiones anteriores de WordPress/PHP. No se declara Tested up to en los readme todavía. Requisitos iniciales: WordPress 6.0 y PHP 7.4; no equivalen a afirmar que se haya ejecutado toda esa matriz.

Los plugins de columnas no registran sus hooks de tabla en peticiones públicas. Los otros actúan en los filtros concretos de comentarios, pingbacks, subida o barra. Ninguno incluye CSS/JS, consultas SQL propias, tareas cron ni peticiones HTTP. Pueden usar las consultas normales de las APIs de WordPress dentro del administrador; no se promete coste cero.

Los dos plugins con ajustes guardan opciones por sitio. Su desinstalador elimina la opción del sitio actual; queda pendiente definir y validar una limpieza de toda la red multisitio.

## Ubicación

Destino solicitado: C:\Users\Carlosmr\Documents\Proyectos IA\Plugins WordPress Nuevos. Este chat recibió acceso denegado en dos intentos; no se ha escrito allí ni se han modificado permisos. Los archivos están preparados en la carpeta Plugins-WordPress-Nuevos del espacio de trabajo actual y se pueden mover juntos al destino solicitado.

Los diez plugins son borradores locales, no publicados ni enviados a revisión. Su autor es Carlos Martínez Romero; URL de autor y plugin: https://carlosmr.com; licencia GPLv2 o posterior. Los slugs aún son provisionales.

## Repositorios GitHub

Los diez plugins están publicados en repositorios independientes de neothegod1996 y registrados en GitHub Desktop. Se han verificado las diez ramas main remotas frente a sus commits locales; no hay cambios locales pendientes. Ver github-publication.json. WordPress.org sigue pendiente.

Al preparar Git solo se normalizaron espacios en blanco y finales de archivo de algunas plantillas; no hubo cambios de comportamiento respecto a las 81 comprobaciones registradas. El escenario reproducible se actualizó con esos mismos bytes.
