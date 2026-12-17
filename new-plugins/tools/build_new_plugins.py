"""Build Carlos's ten independent, small WordPress plugin drafts."""
import base64
import gettext
import hashlib
import json
from pathlib import Path
import re
import struct
import sys
import zipfile

ROOT = Path(sys.argv[1]).resolve()
VERSION = '0.1.0'
PLUGINS = [
    ('show-post-id', 'Show Post ID', 'cmr_spid', 'Display content IDs in the dashboard list tables.', 'admin', 'ID'),
    ('show-page-template', 'Show Page Template', 'cmr_spt', 'Display the assigned template in the Pages list table.', 'admin', 'Page template'),
    ('show-last-editor', 'Show Last Editor', 'cmr_sle', 'Display the last editor recorded by WordPress in content list tables.', 'admin', 'Last editor'),
    ('show-last-modified-date', 'Show Last Modified Date', 'cmr_slmd', 'Display localized modification dates in content list tables.', 'admin', 'Last modified'),
    ('show-media-file-size', 'Show Media File Size', 'cmr_smfs', 'Display stored file sizes in the Media Library list view.', 'admin', 'File size'),
    ('disable-self-pingbacks', 'Disable Self Pingbacks', 'cmr_dsp', 'Prevent pingbacks to URLs belonging to this WordPress site.', 'pingbacks', ''),
    ('disable-comment-autolinks', 'Disable Comment Autolinks', 'cmr_dca', 'Stop automatic plain-text URL linking in standard comment output.', 'comments', ''),
    ('remove-comment-author-links', 'Remove Comment Author Links', 'cmr_rcal', 'Display comment author names without their website links.', 'comments', ''),
    ('limit-image-upload-dimensions', 'Limit Image Upload Dimensions', 'cmr_liud', 'Reject new raster image uploads exceeding configurable pixel dimensions.', 'uploads', ''),
    ('hide-admin-bar-by-role', 'Hide Admin Bar by Role', 'cmr_habbr', 'Hide the public toolbar for selected roles while keeping administrator access.', 'toolbar', ''),
]
ES = {
    'ID':'ID', 'Page template':'Plantilla de página', 'Default template':'Plantilla predeterminada',
    'Last editor':'Último editor', 'Unknown user':'Usuario desconocido', 'Last modified':'Última modificación',
    'File size':'Tamaño del archivo', 'Limit Image Upload Dimensions':'Limitar las dimensiones de imágenes',
    'Maximum width (pixels)':'Anchura máxima (píxeles)', 'Maximum height (pixels)':'Altura máxima (píxeles)',
    'Zero means unlimited. Existing files are not changed.':'El cero significa sin límite. No se modifican los archivos existentes.',
    'Enter a whole number between 0 and 100000. The previous setting has been kept.':'Introduce un entero entre 0 y 100000. Se ha conservado el ajuste anterior.',
    'The image exceeds the maximum width of %d pixels.':'La imagen supera la anchura máxima de %d píxeles.',
    'The image exceeds the maximum height of %d pixels.':'La imagen supera la altura máxima de %d píxeles.',
    'Hide Admin Bar by Role':'Ocultar la barra de administración por rol',
    'Hide the public toolbar for these roles':'Ocultar la barra pública para estos roles',
    'Administrators keep the toolbar. No role is selected by default.':'Los administradores conservan la barra. Ningún rol está seleccionado de forma predeterminada.',
    'Invalid role selection. The previous setting has been kept.':'La selección de roles no es válida. Se ha conservado el ajuste anterior.',
}
HEADER = '''<?php
/**
 * Plugin Name: NAME
 * Plugin URI: https://carlosmr.com
 * Description: DESCRIPTION
 * Version: 0.1.0
 * Requires at least: 6.0
 * Requires PHP: 7.4
 * Author: Carlos Martínez Romero
 * Author URI: https://carlosmr.com
 * License: GPLv2 or later
 * License URI: https://www.gnu.org/licenses/gpl-2.0.html
 * Text Domain: DOMAIN
 * Domain Path: /languages
 */

if ( ! defined( 'ABSPATH' ) ) {
    exit;
}
'''
I18N = '''
add_action( 'init', 'PFX_load_textdomain', 0 );

function PFX_load_textdomain() {
    load_plugin_textdomain( 'DOMAIN', false, dirname( plugin_basename( __FILE__ ) ) . '/languages' );
}
'''
COLUMN = '''
if ( is_admin() ) {
    add_action( 'current_screen', 'PFX_screen' );
}

function PFX_screen( $screen ) {
    if ( 'edit' !== $screen->base || empty( $screen->post_type ) || 'attachment' === $screen->post_type ) {
        return;
    }
    PAGE_GUARD
    add_filter( 'manage_' . $screen->post_type . '_posts_columns', 'PFX_columns' );
    add_action( 'manage_' . $screen->post_type . '_posts_custom_column', 'PFX_column', 10, 2 );
}

function PFX_columns( $columns ) {
    $columns['PFX_value'] = esc_html__( 'LABEL', 'DOMAIN' );
    return $columns;
}

function PFX_column( $column_name, $post_id ) {
    if ( 'PFX_value' !== $column_name ) {
        return;
    }
    if ( ! current_user_can( 'edit_post', $post_id ) ) {
        echo '&mdash;';
        return;
    }
    VALUE
}
'''
COLUMN_VALUES = {
    'show-post-id': "echo esc_html( (string) absint( $post_id ) );",
    'show-page-template': """$template = get_page_template_slug( $post_id );
    if ( false === $template ) {
        echo '&mdash;';
        return;
    }
    echo '' === $template ? esc_html__( 'Default template', 'DOMAIN' ) : esc_html( $template );""",
    'show-last-editor': """$editor_id = absint( get_post_meta( $post_id, '_edit_last', true ) );
    if ( ! $editor_id ) {
        echo '&mdash;';
        return;
    }
    $editor = get_userdata( $editor_id );
    echo $editor ? esc_html( $editor->display_name ) : esc_html__( 'Unknown user', 'DOMAIN' );""",
    'show-last-modified-date': """$format = get_option( 'date_format' ) . ' ' . get_option( 'time_format' );
    $date = get_post_modified_time( $format, false, $post_id, true );
    echo false === $date ? '&mdash;' : esc_html( $date );""",
}
MEDIA = '''
if ( is_admin() ) {
    add_filter( 'manage_media_columns', 'PFX_columns' );
    add_action( 'manage_media_custom_column', 'PFX_column', 10, 2 );
}

function PFX_columns( $columns ) {
    $columns['PFX_value'] = esc_html__( 'File size', 'DOMAIN' );
    return $columns;
}

function PFX_column( $column_name, $attachment_id ) {
    if ( 'PFX_value' !== $column_name ) {
        return;
    }
    if ( ! current_user_can( 'edit_post', $attachment_id ) ) {
        echo '&mdash;';
        return;
    }
    $metadata = wp_get_attachment_metadata( $attachment_id );
    if ( ! is_array( $metadata ) || ! isset( $metadata['filesize'] ) || ! is_numeric( $metadata['filesize'] ) || $metadata['filesize'] < 0 ) {
        echo '&mdash;';
        return;
    }
    echo esc_html( size_format( (float) $metadata['filesize'] ) );
}
'''
PING = '''
add_action( 'pre_ping', 'PFX_filter_links', 10, 1 );

function PFX_filter_links( &$links ) {
    if ( ! is_array( $links ) ) {
        return;
    }
    $home = wp_parse_url( home_url( '/' ) );
    if ( ! is_array( $home ) || empty( $home['host'] ) ) {
        return;
    }
    $home_path = isset( $home['path'] ) ? trailingslashit( $home['path'] ) : '/';
    foreach ( $links as $key => $link ) {
        $parts = is_string( $link ) ? wp_parse_url( $link ) : false;
        if ( ! is_array( $parts ) || empty( $parts['host'] ) || empty( $parts['scheme'] ) || ! in_array( strtolower( $parts['scheme'] ), array( 'http', 'https' ), true ) ) {
            continue;
        }
        if ( strtolower( $parts['host'] ) !== strtolower( $home['host'] ) ) {
            continue;
        }
        $port = isset( $parts['port'] ) ? (int) $parts['port'] : ( 'https' === strtolower( $parts['scheme'] ) ? 443 : 80 );
        $home_port = isset( $home['port'] ) ? (int) $home['port'] : ( 'https' === strtolower( $home['scheme'] ) ? 443 : 80 );
        if ( $port !== $home_port ) {
            continue;
        }
        $path = isset( $parts['path'] ) ? $parts['path'] : '/';
        if ( '/' === $home_path || untrailingslashit( $home_path ) === $path || 0 === strpos( $path, $home_path ) ) {
            unset( $links[ $key ] );
        }
    }
}
'''
AUTOLINKS = '''
add_action( 'init', 'PFX_remove_autolinks', 20 );

function PFX_remove_autolinks() {
    remove_filter( 'comment_text', 'make_clickable', 9 );
}
'''
AUTHOR_LINKS = '''
add_filter( 'get_comment_author_url', 'PFX_author_url', 20 );
add_filter( 'get_comment_author_link', 'PFX_author_link', 20, 2 );

function PFX_author_url( $url ) {
    return is_admin() ? $url : '';
}

function PFX_author_link( $link, $author ) {
    return is_admin() ? $link : esc_html( $author );
}
'''
UPLOAD = '''
add_action( 'admin_init', 'PFX_settings' );
add_filter( 'wp_handle_upload_prefilter', 'PFX_check_upload' );
add_filter( 'wp_handle_sideload_prefilter', 'PFX_check_upload' );

function PFX_values() {
    $saved = get_option( 'PFX_settings', array() );
    $values = array( 'width' => 4096, 'height' => 4096 );
    foreach ( $values as $key => $default ) {
        if ( is_array( $saved ) && isset( $saved[ $key ] ) && PFX_valid_number( $saved[ $key ] ) ) {
            $values[ $key ] = (int) $saved[ $key ];
        }
    }
    return $values;
}

function PFX_valid_number( $value ) {
    return ( is_int( $value ) || is_string( $value ) ) && preg_match( '/^(0|[1-9][0-9]{0,5})$/D', (string) $value ) && (int) $value <= 100000;
}

function PFX_sanitize( $input ) {
    $values = PFX_values();
    foreach ( $values as $key => $previous ) {
        if ( ! is_array( $input ) || ! isset( $input[ $key ] ) || ! PFX_valid_number( $input[ $key ] ) ) {
            add_settings_error( 'PFX_settings', 'PFX_invalid_' . $key, __( 'Enter a whole number between 0 and 100000. The previous setting has been kept.', 'DOMAIN' ) );
            continue;
        }
        $values[ $key ] = (int) $input[ $key ];
    }
    return $values;
}

function PFX_settings() {
    register_setting( 'general', 'PFX_settings', array( 'type' => 'array', 'sanitize_callback' => 'PFX_sanitize' ) );
    add_settings_section( 'PFX_section', __( 'Limit Image Upload Dimensions', 'DOMAIN' ), '__return_false', 'general' );
    add_settings_field( 'PFX_width', __( 'Maximum width (pixels)', 'DOMAIN' ), 'PFX_field', 'general', 'PFX_section', array( 'label_for' => 'PFX_width', 'key' => 'width' ) );
    add_settings_field( 'PFX_height', __( 'Maximum height (pixels)', 'DOMAIN' ), 'PFX_field', 'general', 'PFX_section', array( 'label_for' => 'PFX_height', 'key' => 'height' ) );
}

function PFX_field( $args ) {
    $key = $args['key'];
    $values = PFX_values();
    echo '<input id="PFX_' . esc_attr( $key ) . '" type="number" min="0" max="100000" step="1" name="PFX_settings[' . esc_attr( $key ) . ']" value="' . esc_attr( $values[ $key ] ) . '" aria-describedby="PFX_' . esc_attr( $key ) . '_help" />';
    echo '<p class="description" id="PFX_' . esc_attr( $key ) . '_help">' . esc_html__( 'Zero means unlimited. Existing files are not changed.', 'DOMAIN' ) . '</p>';
}

function PFX_check_upload( $file ) {
    if ( ! empty( $file['error'] ) || empty( $file['tmp_name'] ) || ! is_string( $file['tmp_name'] ) ) {
        return $file;
    }
    $limits = PFX_values();
    if ( ! $limits['width'] && ! $limits['height'] ) {
        return $file;
    }
    $size = wp_getimagesize( $file['tmp_name'] );
    if ( false === $size ) {
        return $file;
    }
    if ( $limits['width'] && $size[0] > $limits['width'] ) {
        /* translators: %d: Maximum permitted image width in pixels. */
        $file['error'] = sprintf( __( 'The image exceeds the maximum width of %d pixels.', 'DOMAIN' ), $limits['width'] );
    } elseif ( $limits['height'] && $size[1] > $limits['height'] ) {
        /* translators: %d: Maximum permitted image height in pixels. */
        $file['error'] = sprintf( __( 'The image exceeds the maximum height of %d pixels.', 'DOMAIN' ), $limits['height'] );
    }
    return $file;
}
'''
TOOLBAR = '''
add_action( 'admin_init', 'PFX_settings' );
add_filter( 'show_admin_bar', 'PFX_show_toolbar', 20 );

function PFX_roles() {
    $roles = get_option( 'PFX_roles', array() );
    return is_array( $roles ) ? array_values( array_intersect( array_keys( wp_roles()->roles ), array_filter( $roles, 'is_string' ) ) ) : array();
}

function PFX_sanitize( $input ) {
    if ( ! is_array( $input ) || array_filter( $input, 'is_string' ) !== $input ) {
        add_settings_error( 'PFX_roles', 'PFX_invalid', __( 'Invalid role selection. The previous setting has been kept.', 'DOMAIN' ) );
        return PFX_roles();
    }
    return array_values( array_intersect( array_keys( wp_roles()->roles ), $input ) );
}

function PFX_settings() {
    register_setting( 'general', 'PFX_roles', array( 'type' => 'array', 'sanitize_callback' => 'PFX_sanitize' ) );
    add_settings_section( 'PFX_section', __( 'Hide Admin Bar by Role', 'DOMAIN' ), '__return_false', 'general' );
    add_settings_field( 'PFX_roles', __( 'Hide the public toolbar for these roles', 'DOMAIN' ), 'PFX_field', 'general', 'PFX_section' );
}

function PFX_field() {
    $selected = PFX_roles();
    echo '<fieldset aria-describedby="PFX_help"><legend class="screen-reader-text">' . esc_html__( 'Hide the public toolbar for these roles', 'DOMAIN' ) . '</legend>';
    echo '<input type="hidden" name="PFX_roles[]" value="" />';
    foreach ( wp_roles()->roles as $slug => $role ) {
        if ( ! empty( $role['capabilities']['manage_options'] ) ) {
            continue;
        }
        echo '<p><label for="PFX_' . esc_attr( $slug ) . '"><input id="PFX_' . esc_attr( $slug ) . '" type="checkbox" name="PFX_roles[]" value="' . esc_attr( $slug ) . '"' . checked( in_array( $slug, $selected, true ), true, false ) . ' /> ' . esc_html( translate_user_role( $role['name'] ) ) . '</label></p>';
    }
    echo '</fieldset><p class="description" id="PFX_help">' . esc_html__( 'Administrators keep the toolbar. No role is selected by default.', 'DOMAIN' ) . '</p>';
}

function PFX_show_toolbar( $show ) {
    if ( ! $show || is_admin() || ! is_user_logged_in() || current_user_can( 'manage_options' ) ) {
        return $show;
    }
    return array_intersect( wp_get_current_user()->roles, PFX_roles() ) ? false : $show;
}
'''
NOTES = {
    'show-post-id':'Works with posts, pages and custom post types using the standard content list table. Does not add an attachment or user column. No sorting or bulk operations.',
    'show-page-template':'Shows the assigned template slug or filename, or Default template. This is not a full resolution of the theme template hierarchy. Works in the Pages list.',
    'show-last-editor':'Reads the _edit_last metadata recorded by WordPress. A dash means no editor was recorded; Unknown user means the recorded account no longer exists. This is not an audit log and programmatic updates may not record an editor.',
    'show-last-modified-date':'Uses the site date/time format and timezone. Works in standard post, page and custom post type lists. Does not add sorting.',
    'show-media-file-size':'Uses only the stored filesize attachment metadata. Missing data shows a dash. Does not scan disks, contact remote storage, regenerate metadata or add a grid-view overlay.',
    'disable-self-pingbacks':'Matches the home URL host, effective port and directory boundary. External hosts, sibling directories in subdirectory installs and different ports are preserved. Does not remove existing pingbacks or disable external pingbacks.',
    'disable-comment-autolinks':'Removes only the core make_clickable callback from comment_text. Explicit HTML links remain. Custom comment systems that bypass this filter are not affected. Stored comments are unchanged.',
    'remove-comment-author-links':'Filters the standard comment author URL and author-link output on the public site, including block output that uses the core author URL function. Dashboard output and stored URLs are preserved. Custom hardcoded links are not rewritten.',
    'limit-image-upload-dimensions':'Settings > General. Defaults to 4096 x 4096 pixels; zero makes that axis unlimited. Checks raster dimensions during standard uploads and sideloads. Does not resize images, limit file bytes, inspect SVG dimensions or change existing files. Unreadable non-images pass through for WordPress to validate normally.',
    'hide-admin-bar-by-role':'Settings > General. Select roles to hide the toolbar on the public site. No roles are selected by default. A match with any selected role hides it; accounts with manage_options keep it. This changes presentation only, not dashboard access or capabilities.',
}


def write(path, text):
    # Preserve the manually maintained validation record on subsequent builds.
    if path.name == 'ESTADO.md' and path.exists():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8', newline='\n')


def mo_bytes(messages):
    keys = sorted(messages)
    payload = b''
    originals, translations = [], []
    offset = 28 + 16 * len(keys)
    for key in keys:
        data = key.encode('utf-8')
        originals.append((len(data), offset + len(payload)))
        payload += data + b'\0'
    for key in keys:
        data = messages[key].encode('utf-8')
        translations.append((len(data), offset + len(payload)))
        payload += data + b'\0'
    return struct.pack('<7I', 0x950412de, 0, len(keys), 28, 28+8*len(keys), 0, 0) + b''.join(struct.pack('<2I', *entry) for entry in originals+translations) + payload


def main():
    ROOT.mkdir(parents=True, exist_ok=True)
    if any((ROOT/'plugins'/entry[0]/'.git').exists() for entry in PLUGINS):
        raise SystemExit('Existing Git repositories found. Build in a fresh directory, then review changes before copying them into a repository.')
    inventory = []
    for slug, name, prefix, description, scope, label in PLUGINS:
        folder = ROOT/'plugins'/slug
        if slug in COLUMN_VALUES:
            body = COLUMN.replace('LABEL', label).replace('VALUE', COLUMN_VALUES[slug])
            guard = "if ( 'page' !== $screen->post_type ) {\n        return;\n    }" if slug == 'show-page-template' else ''
            body = body.replace('PAGE_GUARD', guard)
        else:
            body = {'admin':MEDIA, 'pingbacks':PING, 'comments':AUTOLINKS if slug == 'disable-comment-autolinks' else AUTHOR_LINKS, 'uploads':UPLOAD, 'toolbar':TOOLBAR}[scope]
        code = HEADER.replace('NAME', name).replace('DESCRIPTION', description) + I18N + body
        code = code.replace('DOMAIN', slug).replace('PFX', prefix)
        write(folder/(slug+'.php'), code)
        if scope in ('uploads', 'toolbar'):
            option = prefix + ('_settings' if scope == 'uploads' else '_roles')
            uninstall = "<?php\nif ( ! defined( 'WP_UNINSTALL_PLUGIN' ) ) {\n    exit;\n}\ndelete_option( '"+option+"' );\n"
            write(folder/'uninstall.php', uninstall)
        strings = set(re.findall(r"\b(?:esc_html__|esc_attr__|__)\(\s*'([^']*)'", code))
        assert strings <= ES.keys(), strings - ES.keys()
        for locale in ('en_US', 'es_ES'):
            meta = 'Project-Id-Version: '+name+' '+VERSION+'\nLanguage: '+locale+'\nContent-Type: text/plain; charset=UTF-8\nContent-Transfer-Encoding: 8bit\nPlural-Forms: nplurals=2; plural=(n != 1);\n'
            messages = {'':meta, **{s:ES[s] if locale == 'es_ES' else s for s in strings}}
            po = '\n\n'.join('msgid '+json.dumps(k, ensure_ascii=False)+'\nmsgstr '+json.dumps(messages[k], ensure_ascii=False) for k in sorted(messages))+'\n'
            write(folder/'languages'/(slug+'-'+locale+'.po'), po)
            (folder/'languages'/(slug+'-'+locale+'.mo')).write_bytes(mo_bytes(messages))
            with (folder/'languages'/(slug+'-'+locale+'.mo')).open('rb') as stream:
                assert gettext.GNUTranslations(stream)._catalog == messages
        write(folder/'languages'/(slug+'.pot'), 'msgid ""\nmsgstr "Content-Type: text/plain; charset=UTF-8\\n"\n\n'+'\n\n'.join('msgid '+json.dumps(s,ensure_ascii=False)+'\nmsgstr ""' for s in sorted(strings))+'\n')
        readme = '=== '+name+' ===\nContributors: carlosmr96\nDonate link: https://www.paypal.me/carlosmr96/5\nTags: administration, utility\nRequires at least: 6.0\nStable tag: '+VERSION+'\nRequires PHP: 7.4\nLicense: GPLv2 or later\nLicense URI: https://www.gnu.org/licenses/gpl-2.0.html\n\n'+description+'\n\n== Description ==\n\n'+NOTES[slug]+'\n\nNo external services, tracking, front-end CSS or JavaScript. Independent plugin; no shared runtime is required. English and Spanish interface catalogs are included.\n\n== Installation ==\n\n1. Upload this plugin directory to wp-content/plugins, or install its ZIP from Plugins > Add New > Upload Plugin.\n2. Activate it.\n3. '+('Configure it under Settings > General.' if scope in ('uploads','toolbar') else 'No settings are required.')+'\n\n== Frequently Asked Questions ==\n\n= Is this a published release? =\n\nNo. This is a local development draft. The directory slug and availability have not been approved by WordPress.org.\n\n= Does it support every theme and plugin? =\n\nIt uses standard WordPress APIs. Custom output and upload pipelines can bypass those APIs. Test on a staging site first. Multisite network activation and network-wide uninstall are not yet validated.\n\n== Changelog ==\n\n= 0.1.0 =\n* Initial local development version.\n'
        assert len(description) <= 150
        write(folder/'readme.txt', readme)
        write(folder/'README.md', '# '+name+'\n\nAutor: Carlos Martínez Romero · https://carlosmr.com\n\nEstado: borrador local 0.1.0, no publicado. Ver ../../ESTADO.md para pruebas y límites.\n\n'+NOTES[slug]+'\n')
        write(folder/'.distignore', '.git\n.github\nREADME.md\nAGENTS.md\nCLAUDE.md\ntests\n')
        inventory.append({'slug':slug,'name':name,'prefix':prefix,'version':VERSION,'scope':scope,'files':{p.relative_to(folder).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(folder.rglob('*')) if p.is_file()}})
    write(ROOT/'inventory.json', json.dumps(inventory, ensure_ascii=False, indent=2)+'\n')
    (ROOT/'packages').mkdir(exist_ok=True)
    for item in inventory:
        folder = ROOT/'plugins'/item['slug']
        with zipfile.ZipFile(ROOT/'packages'/(item['slug']+'-'+VERSION+'.zip'),'w',zipfile.ZIP_DEFLATED) as archive:
            for path in sorted(folder.rglob('*')):
                if path.is_file() and (path.suffix in ('.php','.po','.mo','.pot') or path.name == 'readme.txt'):
                    archive.write(path,item['slug']+'/'+path.relative_to(folder).as_posix())
    write(ROOT/'AGENTS.md', '# Desarrollo compartido\n\nDiez plugins independientes de Carlos Martínez Romero. Leer README.md, ESTADO.md y readme.txt antes de editar. Mantener prefijos cmr_, dominios iguales al slug, escape y Settings API. No añadir recursos públicos, conexiones externas, telemetría o frameworks sin una necesidad explícita. No publicar ni declarar pruebas que no se hayan ejecutado. Los slugs son provisionales. Conservar código y paquetes separados.\n')
    write(ROOT/'CLAUDE.md', 'Leer AGENTS.md en esta carpeta. Es la referencia compartida.\n')
    write(ROOT/'README.md', '# Nuevos plugins WordPress · Carlos Martínez Romero\n\nDiez borradores independientes, versión 0.1.0. Autoría y licencia coherentes con los plugins anteriores.\n\n- plugins/: código fuente y traducciones por plugin.\n- packages/: diez ZIP instalables para pruebas, sin archivos de desarrollo.\n- tests/: pruebas y escenario de WordPress Playground.\n- inventory.json: versiones y hashes.\n- ESTADO.md: validaciones reales y tareas pendientes.\n\nNingún plugin se ha enviado a WordPress.org. Los nombres y slugs necesitan comprobar disponibilidad y revisión antes de solicitar el alta. No instalar directamente en webs de clientes.\n\n'+ '\n'.join('- '+item['name']+' — '+item['slug'] for item in inventory)+'\n')
    write(ROOT/'ESTADO.md', '# Estado de los diez borradores\n\nCódigo y paquetes creados. Inglés y español incluidos. Verificaciones locales de estructura, dominios, catálogos y empaquetado ejecutadas por el generador.\n\nPendientes: sintaxis PHP en un intérprete, pruebas funcionales reales, Plugin Check, revisión visual, revisión de nombres/slugs y posterior envío al directorio. No se declara Tested up to todavía. Requisitos iniciales: WordPress 6.0 y PHP 7.4; no equivalen a afirmar que se haya ejecutado toda la matriz de versiones.\n\nLos plugins de columnas no registran sus hooks de tabla en peticiones públicas. Los otros actúan en los filtros concretos de comentarios, pingbacks, subida o barra. Ninguno incluye CSS/JS, consultas SQL propias, tareas cron ni peticiones HTTP. Pueden usar las consultas normales de las APIs de WordPress dentro del administrador; no se promete coste cero.\n\nLos dos plugins con ajustes guardan opciones por sitio. Su desinstalador elimina la opción del sitio actual; queda pendiente definir y validar una limpieza de toda la red multisitio.\n')
    print('Created 10 independent plugin drafts, 10 ZIPs, 20 catalogs and inventory at', ROOT)


if __name__ == '__main__':
    main()
