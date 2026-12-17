"""Prepare independently distributable maintenance candidates (not WP.org releases)."""
from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
CONFIG = [
    dict(slug="change-autosave-interval", file="change-autosave-interval.php", prefix="cmr_cwasi", name="Change Autosave Interval", version="1.0.2", option="cmr_cwasi_settings", constant="AUTOSAVE_INTERVAL", default="60", minimum=1, label="Autosave interval (in seconds)", help="Choose a positive whole number of seconds. Invalid values do not change the previous setting.", kind="number"),
    dict(slug="change-wp-empty-trash-time", file="change-wp-empty-trash-time.php", prefix="cmr_cwett", name="Change Empty Trash Time", version="1.0.5", option="cmr_cwett_settings", constant="EMPTY_TRASH_DAYS", default="30", minimum=0, label="Time to empty trash (in days)", help="Choose a whole number of days. Zero disables the trash and makes subsequent deletions permanent.", kind="trash"),
    dict(slug="limit-revisions", file="limit-wordpress-revisions.php", prefix="cmr_lwr", name="Limit Revisions", version="1.0.1", option="cmr_lwr_settings", constant="WP_POST_REVISIONS", default="''", minimum=0, label="Limit of revisions", help="Leave empty to use the WordPress default. Zero disables ordinary revisions; autosaves are managed separately.", kind="limit"),
    dict(slug="remove-web-field-from-comments-form", file="remove-web-field-from-comments-form.php", prefix="cmr_rwffcf", name="Remove Web Field From Comments Form", version="1.0.2", option="cmr_rwffcf_settings", label="Remove website field from the comment form", help="Remove the website input from the standard comment form. Existing comment links and custom forms are not changed.", kind="checkbox"),
]


def header(name, slug, version, description):
    original_file = 'limit-wordpress-revisions.php' if slug == 'limit-revisions' else slug+'.php'
    original = subprocess.check_output(['git', '-C', str(ROOT/'repos'/slug), 'show', 'main:'+original_file]).decode('utf-8-sig')
    plugin_uri = re.search(r'^\*\s*Plugin URI:\s*(.*)$', original, re.M).group(1).strip()
    return f"""<?php
/**
 * Plugin Name: {name}
 * Plugin URI: {plugin_uri}
 * Description: {description}
 * Version: {version}
 * Author: Carlos Martínez Romero
 * Author URI: https://carlosmr.com
 * License: GPLv2 or later
 * License URI: https://www.gnu.org/licenses/gpl-2.0.html
 * Text Domain: {slug}
 * Domain Path: /languages
 */

if ( ! defined( 'ABSPATH' ) ) {{
    exit;
}}

"""


NUMBER = """function @P@_parse_integer( $value ) {
    if ( ! is_int( $value ) && ! is_string( $value ) ) {
        return false;
    }
    $digits = trim( (string) $value );
    if ( ! preg_match( '/^[0-9]+$/D', $digits ) ) {
        return false;
    }
    $digits = ltrim( $digits, '0' );
    $digits = '' === $digits ? '0' : $digits;
    $maximum = (string) PHP_INT_MAX;
    if ( strlen( $digits ) > strlen( $maximum ) || ( strlen( $digits ) === strlen( $maximum ) && strcmp( $digits, $maximum ) > 0 ) ) {
        return false;
    }
    $number = (int) $digits;
    return $number < @MIN@ ? false : $number;
}

function @P@_get_settings() {
    $settings = get_option( '@OPTION@', array() );
    $settings = is_array( $settings ) ? $settings : array();
    $value = isset( $settings['one'] ) ? @P@_parse_integer( $settings['one'] ) : false;
    $settings['one'] = false === $value ? @DEFAULT@ : $value;
    return $settings;
}

function @P@_sanitize_validate_settings( $input ) {
    $settings = @P@_get_settings();
    if ( ! empty( $GLOBALS['@P@_locked'] ) ) {
        return $settings;
    }
@EMPTY@
    $value = is_array( $input ) && isset( $input['one'] ) ? @P@_parse_integer( $input['one'] ) : false;
    if ( false === $value ) {
        add_settings_error( '@OPTION@', '@P@_invalid', __( 'Enter a valid whole number. The previous setting has been kept.', '@SLUG@' ) );
        return $settings;
    }
@ZERO@
    $settings['one'] = $value;
    return $settings;
}

function @P@_execute() {
    $GLOBALS['@P@_locked'] = defined( '@CONSTANT@' );
    if ( $GLOBALS['@P@_locked'] ) {
        return;
    }
    $stored = get_option( '@OPTION@', array() );
    if ( ! is_array( $stored ) || ! isset( $stored['one'] ) ) {
        return;
    }
    $value = @P@_parse_integer( $stored['one'] );
    if ( false !== $value ) {
        define( '@CONSTANT@', $value );
    }
}

function @P@_fields_callback( $args ) {
    $settings = @P@_get_settings();
    $locked = ! empty( $GLOBALS['@P@_locked'] );
    echo '<input id="@P@_one" type="number" step="1" min="@MIN@" name="@OPTION@[one]" value="' . esc_attr( $settings['one'] ) . '" aria-describedby="@P@_help"' . disabled( $locked, true, false ) . ' />';
    echo '<p id="@P@_help" class="description">' . esc_html__( '@HELP@', '@SLUG@' ) . '</p>';
    if ( $locked ) {
        echo '<p class="description">' . esc_html( sprintf( __( 'This setting is controlled by wp-config.php or another plugin. Effective value: %s.', '@SLUG@' ), (string) constant( '@CONSTANT@' ) ) ) . '</p>';
    }
@CONFIRM@
}
"""

CHECKBOX = """function @P@_get_settings() {
    $settings = get_option( '@OPTION@', array() );
    $settings = is_array( $settings ) ? $settings : array();
    $settings['one'] = isset( $settings['one'] ) && 'on' === $settings['one'] ? 'on' : '';
    return $settings;
}

function @P@_sanitize_validate_settings( $input ) {
    $settings = @P@_get_settings();
    if ( null === $input || ( is_array( $input ) && ! isset( $input['one'] ) ) ) {
        $settings['one'] = '';
    } elseif ( is_array( $input ) && is_string( $input['one'] ) && in_array( $input['one'], array( 'on', '' ), true ) ) {
        $settings['one'] = $input['one'];
    } else {
        add_settings_error( '@OPTION@', '@P@_invalid', __( 'Invalid checkbox value. The previous setting has been kept.', '@SLUG@' ) );
    }
    return $settings;
}

function @P@_execute() {
    $settings = @P@_get_settings();
    if ( 'on' === $settings['one'] ) {
        add_filter( 'comment_form_default_fields', '@P@_remove_url_comment_form' );
    }
}

function @P@_remove_url_comment_form( $fields ) {
    if ( is_array( $fields ) ) {
        unset( $fields['url'] );
    }
    return $fields;
}

function @P@_fields_callback( $args ) {
    $settings = @P@_get_settings();
    echo '<input type="hidden" name="@OPTION@[one]" value="" />';
    echo '<input id="@P@_one" type="checkbox" name="@OPTION@[one]" value="on" aria-describedby="@P@_help"' . checked( $settings['one'], 'on', false ) . ' />';
    echo '<p id="@P@_help" class="description">' . esc_html__( '@HELP@', '@SLUG@' ) . '</p>';
}
"""


def settings_plugin(c):
    slug, p = c['slug'], c['prefix']
    text = header(c['name'], slug, c['version'], c['help'])
    text += """add_action( 'init', '@P@_load_textdomain', 0 );
add_action( 'admin_init', '@P@_init' );
add_action( 'plugins_loaded', '@P@_execute', 10 );

function @P@_load_textdomain() {
    load_plugin_textdomain( '@SLUG@', false, dirname( plugin_basename( __FILE__ ) ) . '/languages' );
}

function @P@_init() {
    register_setting( 'general', '@OPTION@', '@P@_sanitize_validate_settings' );
    add_settings_field( '@P@_field_one', esc_html__( '@LABEL@', '@SLUG@' ), '@P@_fields_callback', 'general', 'default', array( 'label_for' => '@P@_one' ) );
}

"""
    text += CHECKBOX if c['kind'] == 'checkbox' else NUMBER
    empty, zero, confirm = '', '', ''
    if c['kind'] == 'limit':
        empty = """    if ( is_array( $input ) && isset( $input['one'] ) && is_string( $input['one'] ) && '' === trim( $input['one'] ) ) {
        $settings['one'] = '';
        return $settings;
    }"""
    if c['kind'] == 'trash':
        zero = """    if ( 0 === $value && 0 !== $settings['one'] && ( ! isset( $input['confirm_zero'] ) || '1' !== $input['confirm_zero'] ) ) {
        add_settings_error( '@OPTION@', '@P@_confirm', __( 'Confirm permanent deletion before setting the trash period to zero. The previous setting has been kept.', '@SLUG@' ) );
        return $settings;
    }
    // Keep consent through the Settings API first-save double sanitization.
    if ( 0 === $value ) {
        $settings['confirm_zero'] = '1';
    } else {
        unset( $settings['confirm_zero'] );
    }"""
        confirm = """    if ( ! $locked ) {
        echo '<p><label for="@P@_confirm"><input id="@P@_confirm" type="checkbox" name="@OPTION@[confirm_zero]" value="1"' . checked( 0 === $settings['one'], true, false ) . ' /> ' . esc_html__( 'I understand that zero disables the trash and makes subsequent deletions permanent.', '@SLUG@' ) . '</label></p>';
    }"""
    values = {'EMPTY': empty, 'ZERO': zero, 'CONFIRM': confirm, 'P': p, 'SLUG': slug, 'OPTION': c['option'], 'LABEL': c['label'], 'HELP': c['help'], 'MIN': str(c.get('minimum', 0)), 'DEFAULT': c.get('default', "''"), 'CONSTANT': c.get('constant', '')}
    for key in ('EMPTY', 'ZERO', 'CONFIRM', 'P', 'SLUG', 'OPTION', 'LABEL', 'HELP', 'MIN', 'DEFAULT', 'CONSTANT'):
        text = text.replace('@' + key + '@', values[key])
    return text


def disabling(slug, name, p, constant, version):
    text = header(name, slug, version, 'Disable the WordPress trash.' if constant == 'EMPTY_TRASH_DAYS' else 'Disable ordinary post revisions while preserving WordPress autosaves.')
    text += f"""add_action( 'init', '{p}_load_textdomain', 0 );
add_action( 'plugins_loaded', '{p}_execute', 1 );
add_action( 'admin_notices', '{p}_notice' );

function {p}_load_textdomain() {{
    load_plugin_textdomain( '{slug}', false, dirname( plugin_basename( __FILE__ ) ) . '/languages' );
}}

function {p}_execute() {{
    if ( ! defined( '{constant}' ) ) {{
        define( '{constant}', 0 );
    }}
}}

function {p}_notice() {{
    global $pagenow;
    if ( ! current_user_can( 'manage_options' ) || ! in_array( $pagenow, array( 'plugins.php', 'options-general.php' ), true ) ) {{
        return;
    }}
    if ( defined( '{constant}' ) && 0 !== (int) constant( '{constant}' ) ) {{
        echo '<div class="notice notice-warning"><p>' . esc_html__( '{name} is overridden by an existing WordPress configuration. Review wp-config.php or the plugin defining this setting.', '{slug}' ) . '</p></div>';
    }}
}}
"""
    return text


def column(slug, name, p, key, label, version):
    text = header(name, slug, version, 'Display the user ID in the Users table.' if key == 'user_id' else 'Display a localized user registration date in the Users table.')
    text += f"""add_action( 'init', '{p}_load_textdomain', 0 );
add_filter( 'manage_users_columns', '{p}_add_column' );
add_filter( 'manage_users_custom_column', '{p}_column', 10, 3 );

function {p}_load_textdomain() {{
    load_plugin_textdomain( '{slug}', false, dirname( plugin_basename( __FILE__ ) ) . '/languages' );
}}

function {p}_add_column( $columns ) {{
    $columns['{key}'] = esc_html__( '{label}', '{slug}' );
    return $columns;
}}

function {p}_column( $value, $column_name, $user_id ) {{
    if ( '{key}' !== $column_name ) {{
        return $value;
    }}
"""
    if key == 'user_id':
        text += "    return esc_html( (string) absint( $user_id ) );\n}\n"
    else:
        text += """    $user = get_userdata( $user_id );
    if ( ! $user || empty( $user->user_registered ) || '0000-00-00 00:00:00' === $user->user_registered ) {
        return '';
    }
    $format = get_option( 'date_format', 'Y-m-d' ) . ' ' . get_option( 'time_format', 'H:i' );
    return esc_html( mysql2date( $format, get_date_from_gmt( $user->user_registered ) ) );
}
"""
    return text


def main():
    candidates = []
    for c in CONFIG:
        (ROOT / 'repos' / c['slug'] / c['file']).write_text(settings_plugin(c), encoding='utf-8')
        candidates.append(c)
    for slug, name, p, const, version in [('disable-trash', 'Disable Trash', 'cmr_dtrash', 'EMPTY_TRASH_DAYS', '1.0.5'), ('disable-wp-revisions', 'Disable WP Revisions', 'cmr_drev', 'WP_POST_REVISIONS', '1.0.1')]:
        c = dict(slug=slug, name=name, file=slug+'.php', version=version)
        (ROOT / 'repos' / slug / c['file']).write_text(disabling(slug, name, p, const, version), encoding='utf-8')
        candidates.append(c)
    for slug, name, p, key, label in [('show-user-id', 'Show User ID', 'cmr_suid', 'user_id', 'ID'), ('show-user-registration-date', 'Show User Registration Date', 'cmr_suregd', 'user_registered', 'Registration date')]:
        c = dict(slug=slug, name=name, file=slug+'.php', version='1.0.1')
        (ROOT / 'repos' / slug / c['file']).write_text(column(slug, name, p, key, label, c['version']), encoding='utf-8')
        candidates.append(c)
    c = dict(slug='show-user-password', name='Show User Password', file='show-user-password.php', version='1.0.1')
    password = header(c['name'], c['slug'], c['version'], 'Display stored password hashes in the Users table.')
    password += """// The owner explicitly chose to retain the historical hash-display feature.
add_action( 'init', 'cmr_supwd_load_textdomain', 0 );
add_filter( 'manage_users_columns', 'cmr_supwd_add_upwd_col' );
add_filter( 'manage_users_custom_column', 'cmr_supwd_show_upwd_col_data', 10, 3 );

function cmr_supwd_load_textdomain() {
    load_plugin_textdomain( 'show-user-password', false, dirname( plugin_basename( __FILE__ ) ) . '/languages' );
}

function cmr_supwd_add_upwd_col( $columns ) {
    $columns['user_pass'] = esc_html__( 'Password hash', 'show-user-password' );
    return $columns;
}

function cmr_supwd_show_upwd_col_data( $value, $column_name, $user_id ) {
    if ( 'user_pass' !== $column_name ) {
        return $value;
    }
    $user = get_userdata( $user_id );
    return $user ? esc_html( $user->user_pass ) : '';
}
"""
    (ROOT / 'repos' / c['slug'] / c['file']).write_text(password, encoding='utf-8')
    candidates.append(c)
    for c in candidates:
        repo = ROOT / 'repos' / c['slug']
        readme = subprocess.check_output(['git', '-C', str(repo), 'show', 'main:readme.txt']).decode('utf-8-sig')
        readme = re.sub(r'^Stable tag:.*$', 'Stable tag: '+c['version'], readme, flags=re.M)
        readme = re.sub(r'^Tested up to:.*$', 'Tested up to: 7.2', readme, flags=re.M)
        tags = re.search(r'^Tags: (.*)$', readme, re.M)
        if tags:
            readme = readme.replace(tags.group(0), 'Tags: '+', '.join(tags.group(1).split(', ')[:5]))
        readme = readme.replace('This plugin removes the revision functionality from WordPress so that any content is deleted permanently.', 'Disable ordinary post revisions. WordPress autosaves are managed separately.')
        if c['slug'] == 'change-autosave-interval':
            readme = readme.replace('select the days that WordPress take to empty trash.', 'select a positive autosave interval in seconds.').replace('/plugins/change-autosave-time ', '/plugins/change-autosave-interval ')
        if c['slug'] == 'remove-web-field-from-comments-form':
            readme = readme.replace('so you will never have to deal again with unwanted website links.', 'in the standard WordPress comment form. Existing links and custom forms are not changed.').replace(' This plugin wont work if the value is already defined elsewhere to avoid errors.', '')
        if c['slug'] == 'show-user-password':
            readme = readme.replace('password field (with MD5 Encryption)', 'stored password hash').replace('passwords (MD5)', 'stored password hashes').replace('Displays the user password at Users table', 'Displays the stored password hash in the Users table')
            readme = readme.replace(', md5', '')
        change = '\n= '+c['version']+' =\n* Maintenance candidate: validation, compatibility handling, accessibility, translations and release metadata.\n'
        readme = readme.replace('== Changelog ==', '== Changelog ==\n'+change)
        readme += '\n== Maintenance notes ==\n\nThis version is a maintenance candidate pending validation before publication.\n'
        if c['slug'] in ('change-wp-empty-trash-time', 'limit-revisions'):
            readme += 'The matching Disable plugin takes precedence. An explicit wp-config.php constant always takes precedence. Locked controls explain the effective value.\n'
        if c['slug'] == 'change-wp-empty-trash-time':
            readme += 'Changing a positive trash period to zero requires explicit confirmation. Empty or invalid input preserves the previous period.\n'
        if c['slug'] == 'limit-revisions':
            readme += 'An empty value restores the WordPress default. Zero disables ordinary revisions. Old revisions are pruned on subsequent post saves, not by a bulk cleanup.\n'
        (repo / 'readme.txt').write_text(readme.rstrip()+'\n', encoding='utf-8')
        dev_readme = subprocess.check_output(['git', '-C', str(repo), 'show', 'main:README.md']).decode('utf-8-sig')
        dev_readme = dev_readme.replace('Original published source recovered. Functional, security and compatibility audit pending.', 'Original source preserved on main. Maintenance candidate on fix/maintenance-2026-12; see the collection validation report.')
        dev_readme = dev_readme.replace('The existing published PHP and readme.txt have not been modified during repository setup. Compatibility has not yet been retested.', 'Maintenance changes are prepared separately from the original import. WordPress.org publication remains pending validation.')
        dev_readme = dev_readme.replace('WordPress.org publication remains pending validation.', 'WordPress.org publication remains pending release checks. Functional regressions passed on WordPress 6.8.13/PHP 8.3.37 and WordPress 7.2/PHP 8.4.28.')
        if c['slug'] == 'show-user-password':
            dev_readme = dev_readme.replace('The preserved implementation displays stored password hashes in the Users table. Its design requires security review before reuse or promotion. This recovery does not endorse that behavior.', 'The owner explicitly chose to retain the stored-hash display feature on 2026-12-17. This candidate keeps that behavior and corrects the label, translations, missing-user handling and metadata. No real account hashes are included in test reports.')
        (repo / 'README.md').write_text(dev_readme.rstrip()+'\n', encoding='utf-8')
    target = ROOT / 'portfolio' / 'maintenance'
    target.mkdir(exist_ok=True)
    (target / 'candidates.json').write_text(json.dumps(candidates, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print('Prepared '+str(len(candidates))+' candidates. Password hash display retained by owner decision.')


if __name__ == '__main__':
    main()
