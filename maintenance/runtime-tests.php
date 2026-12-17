<?php
// Runs against real WordPress APIs inside a disposable Playground only.
$warnings = array();
set_error_handler( function ( $severity, $message, $file, $line ) use ( &$warnings ) {
    if ( false !== strpos( $file, '/wp-content/plugins/' ) && false === strpos( $file, 'sqlite' ) ) {
        $warnings[] = $message . ' at ' . basename( $file ) . ':' . $line;
    }
    return false;
} );
require_once '/wordpress/wp-load.php';
require_once ABSPATH . 'wp-admin/includes/template.php';
wp_set_current_user( 1 );
$case = isset( $_GET['cmr_case'] ) ? $_GET['cmr_case'] : 'default';
$checks = array();
function cmr_check( $label, $success ) {
    global $checks;
    $checks[] = array( 'test' => $label, 'pass' => (bool) $success );
}
foreach ( array( 'cmr_cwasi', 'cmr_cwett', 'cmr_lwr', 'cmr_rwffcf' ) as $prefix ) {
    call_user_func( $prefix . '_init' );
}
if ( 'default' === $case ) {
    cmr_check( 'fresh autosave default', 60 === cmr_cwasi_get_settings()['one'] );
    cmr_check( 'fresh trash default', 30 === cmr_cwett_get_settings()['one'] );
    cmr_check( 'fresh revisions default', '' === cmr_lwr_get_settings()['one'] );
    cmr_check( 'fresh comments default', '' === cmr_rwffcf_get_settings()['one'] );
    foreach ( array( 'cmr_cwasi', 'cmr_cwett', 'cmr_lwr' ) as $prefix ) {
        $option = $prefix . '_settings';
        update_option( $option, array( 'one' => 7 ) );
        foreach ( array( 'abc', '-2', '1.5', array( 'bad' ), null, true, str_repeat( '9', 40 ) ) as $bad ) {
            $result = call_user_func( $prefix . '_sanitize_validate_settings', array( 'one' => $bad ) );
            cmr_check( $prefix . ' rejects ' . gettype( $bad ) . ':' . json_encode( $bad ), 7 === $result['one'] );
        }
        cmr_check( $prefix . ' rejects missing key', 7 === call_user_func( $prefix . '_sanitize_validate_settings', array() )['one'] );
        cmr_check( $prefix . ' rejects malformed root', 7 === call_user_func( $prefix . '_sanitize_validate_settings', 'invalid' )['one'] );
        cmr_check( $prefix . ' accepts positive integer', 12 === call_user_func( $prefix . '_sanitize_validate_settings', array( 'one' => '12' ) )['one'] );
    }
    cmr_check( 'autosave rejects zero', 7 === cmr_cwasi_sanitize_validate_settings( array( 'one' => '0' ) )['one'] );
    cmr_check( 'autosave rejects blank', 7 === cmr_cwasi_sanitize_validate_settings( array( 'one' => '' ) )['one'] );
    cmr_check( 'trash rejects blank', 7 === cmr_cwett_sanitize_validate_settings( array( 'one' => '' ) )['one'] );
    cmr_check( 'trash zero needs consent', 7 === cmr_cwett_sanitize_validate_settings( array( 'one' => '0' ) )['one'] );
    cmr_check( 'trash malformed consent rejected', 7 === cmr_cwett_sanitize_validate_settings( array( 'one' => '0', 'confirm_zero' => array( 'bad' ) ) )['one'] );
    cmr_check( 'trash explicit zero accepted', 0 === cmr_cwett_sanitize_validate_settings( array( 'one' => '0', 'confirm_zero' => '1' ) )['one'] );
    delete_option( 'cmr_cwett_settings' );
    update_option( 'cmr_cwett_settings', array( 'one' => '0', 'confirm_zero' => '1' ) );
    cmr_check( 'first save double sanitization retains consent', 0 === get_option( 'cmr_cwett_settings' )['one'] );
    cmr_check( 'revision blank restores default', '' === cmr_lwr_sanitize_validate_settings( array( 'one' => '' ) )['one'] );
    cmr_check( 'revision explicit zero accepted', 0 === cmr_lwr_sanitize_validate_settings( array( 'one' => '0' ) )['one'] );
    update_option( 'cmr_rwffcf_settings', array( 'one' => 'on' ) );
    cmr_check( 'checkbox checked', 'on' === cmr_rwffcf_sanitize_validate_settings( array( 'one' => 'on' ) )['one'] );
    cmr_check( 'checkbox unchecked null', '' === cmr_rwffcf_sanitize_validate_settings( null )['one'] );
    cmr_check( 'checkbox unchecked empty array', '' === cmr_rwffcf_sanitize_validate_settings( array() )['one'] );
    cmr_check( 'checkbox rejects array value', 'on' === cmr_rwffcf_sanitize_validate_settings( array( 'one' => array( 'bad' ) ) )['one'] );
    cmr_check( 'checkbox removal preserves other fields', array( 'author' => 'name' ) === cmr_rwffcf_remove_url_comment_form( array( 'author' => 'name', 'url' => 'website' ) ) );
    foreach ( array( 'cmr_cwasi', 'cmr_cwett', 'cmr_lwr', 'cmr_rwffcf' ) as $prefix ) {
        ob_start();
        call_user_func( $prefix . '_fields_callback', array() );
        $html = ob_get_clean();
        cmr_check( $prefix . ' field has accessible id', false !== strpos( $html, 'id="' . $prefix . '_one"' ) );
    }
    cmr_check( 'ID column preserves unrelated output', 'untouched' === cmr_suid_column( 'untouched', 'another', 1 ) );
    cmr_check( 'ID column renders integer', '1' === cmr_suid_column( '', 'user_id', 1 ) );
    cmr_check( 'date column handles missing user', '' === cmr_suregd_column( '', 'user_registered', 99999999 ) );
    cmr_check( 'date column renders existing user', '' !== cmr_suregd_column( '', 'user_registered', 1 ) );
    cmr_check( 'hash display feature preserved for disposable account', esc_html( get_userdata( 1 )->user_pass ) === cmr_supwd_show_upwd_col_data( '', 'user_pass', 1 ) );
    cmr_check( 'hash column handles missing user', '' === cmr_supwd_show_upwd_col_data( '', 'user_pass', 99999999 ) );
    $translations = array(
        'change-autosave-interval' => array( 'Autosave interval (in seconds)', 'Intervalo de autoguardado (en segundos)' ),
        'change-wp-empty-trash-time' => array( 'Time to empty trash (in days)', 'Plazo de vaciado de la papelera (en días)' ),
        'limit-revisions' => array( 'Limit of revisions', 'Límite de revisiones' ),
        'remove-web-field-from-comments-form' => array( 'Remove website field from the comment form', 'Eliminar el campo web del formulario de comentarios' ),
        'show-user-registration-date' => array( 'Registration date', 'Fecha de registro' ),
    );
    foreach ( $translations as $slug => $pair ) {
        unload_textdomain( $slug );
        load_textdomain( $slug, WP_PLUGIN_DIR . '/' . $slug . '/languages/' . $slug . '-es_ES.mo' );
        cmr_check( $slug . ' Spanish catalog translates', $pair[1] === __( $pair[0], $slug ) );
    }
} elseif ( in_array( $case, array( 'both', 'reverse' ), true ) ) {
    cmr_check( 'disable trash wins independently of load order', 0 === EMPTY_TRASH_DAYS );
    cmr_check( 'disable revisions wins independently of load order', 0 === WP_POST_REVISIONS );
    cmr_check( 'trash setting locked', ! empty( $GLOBALS['cmr_cwett_locked'] ) );
    cmr_check( 'revision setting locked', ! empty( $GLOBALS['cmr_lwr_locked'] ) );
    cmr_check( 'locked trash preserves saved value', 7 === cmr_cwett_sanitize_validate_settings( null )['one'] );
    cmr_check( 'locked revisions preserve saved value', 3 === cmr_lwr_sanitize_validate_settings( null )['one'] );
} elseif ( 'config' === $case ) {
    cmr_check( 'explicit autosave respected', 120 === AUTOSAVE_INTERVAL );
    cmr_check( 'explicit trash respected', 14 === EMPTY_TRASH_DAYS );
    cmr_check( 'explicit revisions respected', 4 === WP_POST_REVISIONS );
    foreach ( array( 'cmr_cwasi', 'cmr_cwett', 'cmr_lwr' ) as $prefix ) {
        ob_start(); call_user_func( $prefix . '_fields_callback', array() ); $html = ob_get_clean();
        cmr_check( $prefix . ' locked control and explanation', false !== strpos( $html, 'disabled=' ) && false !== strpos( $html, 'wp-config.php' ) );
    }
    $pagenow = 'plugins.php';
    ob_start(); cmr_dtrash_notice(); cmr_drev_notice(); $notices = ob_get_clean();
    cmr_check( 'overridden disable plugins explain conflict', 2 === substr_count( $notices, 'notice-warning' ) );
} elseif ( 'spanish' === $case ) {
    cmr_check( 'Spanish locale selected', 'es_ES' === get_locale() );
    foreach ( array( 'change-autosave-interval' => array( 'Autosave interval (in seconds)', 'Intervalo de autoguardado (en segundos)' ), 'change-wp-empty-trash-time' => array( 'Time to empty trash (in days)', 'Plazo de vaciado de la papelera (en días)' ), 'limit-revisions' => array( 'Limit of revisions', 'Límite de revisiones' ), 'remove-web-field-from-comments-form' => array( 'Remove website field from the comment form', 'Eliminar el campo web del formulario de comentarios' ), 'show-user-registration-date' => array( 'Registration date', 'Fecha de registro' ), 'show-user-password' => array( 'Password hash', 'Hash de contraseña' ) ) as $slug => $pair ) {
        cmr_check( $slug . ' automatic Spanish translation', $pair[1] === __( $pair[0], $slug ) );
    }
} elseif ( 'active' === $case ) {
    cmr_check( 'saved autosave applied', 90 === AUTOSAVE_INTERVAL );
    cmr_check( 'saved trash period applied', 7 === EMPTY_TRASH_DAYS );
    cmr_check( 'saved revision limit applied', 3 === WP_POST_REVISIONS );
    cmr_check( 'enabled comment filter removes URL', ! isset( apply_filters( 'comment_form_default_fields', array( 'url' => 'website' ) )['url'] ) );
    $post = wp_insert_post( array( 'post_title' => 'Disposable maintenance test', 'post_status' => 'publish', 'post_content' => 'Version 0' ) );
    for ( $i = 1; $i <= 6; $i++ ) { wp_update_post( array( 'ID' => $post, 'post_content' => 'Version ' . $i ) ); }
    cmr_check( 'revision retention applied by WordPress', 3 === count( wp_get_post_revisions( $post ) ) );
    wp_trash_post( $post );
    cmr_check( 'positive period retains trash', 'trash' === get_post_status( $post ) );
} elseif ( 'zero' === $case ) {
    cmr_check( 'legacy explicit zero preserved', 0 === EMPTY_TRASH_DAYS );
    $post = wp_insert_post( array( 'post_title' => 'Disposable zero-period test', 'post_status' => 'draft' ) );
    wp_trash_post( $post );
    cmr_check( 'explicit zero performs permanent deletion on disposable post', null === get_post( $post ) );
}
restore_error_handler();
cmr_check( 'no plugin PHP warnings', 0 === count( $warnings ) );
$failed = array_filter( $checks, function ( $row ) { return ! $row['pass']; } );
$report = array( 'case' => $case, 'php' => PHP_VERSION, 'wordpress' => $wp_version, 'passed' => count( $checks ) - count( $failed ), 'failed' => count( $failed ), 'warnings' => $warnings, 'checks' => $checks );
file_put_contents( '/wordpress/cmr-results.json', json_encode( $report, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE ) );
header( 'Content-Type: text/html; charset=utf-8' );
echo '<!doctype html><meta charset="utf-8"><title>CMR maintenance tests</title><h1>' . ( count( $failed ) ? 'FAIL' : 'PASS' ) . ' — ' . esc_html( $case ) . '</h1><pre>' . esc_html( json_encode( $report, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE ) ) . '</pre>';
