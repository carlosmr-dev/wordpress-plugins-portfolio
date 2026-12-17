<?php
// Disposable WordPress test site only. This file is never packaged as a plugin.
$admin_scope = ! isset( $_GET['scope'] ) || 'front' !== $_GET['scope'];
define( 'WP_ADMIN', $admin_scope );
require __DIR__ . '/wp-load.php';
require_once ABSPATH . 'wp-admin/includes/plugin.php';
require_once ABSPATH . 'wp-admin/includes/class-wp-screen.php';
require_once ABSPATH . 'wp-admin/includes/screen.php';
require_once ABSPATH . 'wp-admin/includes/template.php';
header( 'Content-Type: application/json; charset=utf-8' );
$checks = array();
$warnings = array();
set_error_handler( function ( $number, $message, $file, $line ) use ( &$warnings ) {
    if ( false !== strpos( $file, '/wp-content/plugins/' ) ) {
        $warnings[] = basename( $file ) . ':' . $line . ' ' . $message;
    }
    return false;
} );
function cmr_check( $label, $success ) {
    global $checks;
    $checks[] = array( 'test' => $label, 'pass' => (bool) $success );
}
function cmr_output( $callback, $column, $id ) {
    ob_start();
    call_user_func( $callback, $column, $id );
    return ob_get_clean();
}
$admin = get_user_by( 'login', 'admin' );
wp_set_current_user( $admin->ID );
$post_id = wp_insert_post( array( 'post_title' => 'CMR disposable test', 'post_status' => 'draft', 'post_type' => 'post' ) );
$page_id = wp_insert_post( array( 'post_title' => 'CMR disposable page', 'post_status' => 'draft', 'post_type' => 'page' ) );
cmr_check( 'ten plugins active', 10 === count( get_option( 'active_plugins' ) ) );
foreach ( array( 'cmr_spid', 'cmr_spt', 'cmr_sle', 'cmr_slmd' ) as $prefix ) {
    cmr_check( $prefix . ' admin hooks scoped', $admin_scope === ( false !== has_action( 'current_screen', $prefix . '_screen' ) ) );
}
cmr_check( 'media hooks scoped', $admin_scope === ( false !== has_filter( 'manage_media_columns', 'cmr_smfs_columns' ) ) );
if ( $admin_scope ) {
    set_current_screen( 'edit-post' );
    $columns = apply_filters( 'manage_post_posts_columns', array( 'title' => 'Title' ) );
    foreach ( array( 'cmr_spid', 'cmr_sle', 'cmr_slmd' ) as $prefix ) {
        cmr_check( $prefix . ' post column registered', isset( $columns[ $prefix . '_value' ] ) );
    }
    cmr_check( 'template limited to pages', ! isset( $columns['cmr_spt_value'] ) );
    cmr_check( 'ID actual output', (string) $post_id === cmr_output( 'cmr_spid_column', 'cmr_spid_value', $post_id ) );
    set_current_screen( 'edit-page' );
    $columns = apply_filters( 'manage_page_posts_columns', array() );
    cmr_check( 'all four page columns coexist', 4 === count( array_intersect( array( 'cmr_spid_value', 'cmr_spt_value', 'cmr_sle_value', 'cmr_slmd_value' ), array_keys( $columns ) ) ) );
    cmr_check( 'default template', false !== strpos( cmr_output( 'cmr_spt_column', 'cmr_spt_value', $page_id ), 'Default template' ) );
    update_post_meta( $page_id, '_wp_page_template', 'templates/<script>alert(1)</script>.php' );
    cmr_check( 'template escaped', false === strpos( cmr_output( 'cmr_spt_column', 'cmr_spt_value', $page_id ), '<script>' ) );
    cmr_check( 'editor missing metadata', '&mdash;' === cmr_output( 'cmr_sle_column', 'cmr_sle_value', $post_id ) );
    update_post_meta( $post_id, '_edit_last', $admin->ID );
    cmr_check( 'editor actual account', esc_html( $admin->display_name ) === cmr_output( 'cmr_sle_column', 'cmr_sle_value', $post_id ) );
    update_post_meta( $post_id, '_edit_last', 2147483647 );
    cmr_check( 'deleted editor account', 'Unknown user' === cmr_output( 'cmr_sle_column', 'cmr_sle_value', $post_id ) );
    update_option( 'date_format', 'Y-m-d' );
    update_option( 'time_format', 'H:i' );
    cmr_check( 'modified date format', (bool) preg_match( '/^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$/', cmr_output( 'cmr_slmd_column', 'cmr_slmd_value', $post_id ) ) );
    foreach ( array( 'cmr_spid', 'cmr_spt', 'cmr_sle', 'cmr_slmd', 'cmr_smfs' ) as $prefix ) {
        cmr_check( $prefix . ' ignores other columns', '' === cmr_output( $prefix . '_column', 'other_column', $post_id ) );
    }
    $attachment = wp_insert_attachment( array( 'post_title' => 'CMR fixture', 'post_mime_type' => 'image/png', 'post_status' => 'inherit' ), false, $post_id );
    cmr_check( 'unknown media size does not read disk', '&mdash;' === cmr_output( 'cmr_smfs_column', 'cmr_smfs_value', $attachment ) );
    wp_update_attachment_metadata( $attachment, array( 'filesize' => 2048 ) );
    cmr_check( 'stored media size', size_format( 2048 ) === cmr_output( 'cmr_smfs_column', 'cmr_smfs_value', $attachment ) );
    wp_update_attachment_metadata( $attachment, array( 'filesize' => -2 ) );
    cmr_check( 'negative media size', '&mdash;' === cmr_output( 'cmr_smfs_column', 'cmr_smfs_value', $attachment ) );
    register_post_type( 'cmr_fixture', array( 'public' => false, 'show_ui' => true, 'hierarchical' => true ) );
    set_current_screen( 'edit-cmr_fixture' );
    $columns = apply_filters( 'manage_cmr_fixture_posts_columns', array() );
    cmr_check( 'hierarchical custom post type', isset( $columns['cmr_spid_value'], $columns['cmr_sle_value'], $columns['cmr_slmd_value'] ) );
    wp_set_current_user( 0 );
    cmr_check( 'column permissions', '&mdash;' === cmr_output( 'cmr_sle_column', 'cmr_sle_value', $post_id ) );
    wp_set_current_user( $admin->ID );
    do_action( 'admin_init' );
    $registered = get_registered_settings();
    cmr_check( 'settings API upload registered', isset( $registered['cmr_liud_settings']['sanitize_callback'] ) );
    cmr_check( 'settings API toolbar registered', isset( $registered['cmr_habbr_roles']['sanitize_callback'] ) );
    cmr_check( 'default upload values', array( 'width' => 4096, 'height' => 4096 ) === cmr_liud_values() );
    update_option( 'cmr_liud_settings', array( 'width' => 100, 'height' => 200 ) );
    foreach ( array( '', '-1', '1.2', 'abc', array( 2 ), 100001, true, null, '0002', '99999999999999999' ) as $index => $invalid ) {
        cmr_check( 'reject invalid dimensions ' . $index, array( 'width' => 100, 'height' => 200 ) === cmr_liud_sanitize( array( 'width' => $invalid, 'height' => $invalid ) ) );
    }
    cmr_check( 'missing dimension keys', array( 'width' => 100, 'height' => 200 ) === cmr_liud_sanitize( array() ) );
    cmr_check( 'valid limits and zero', array( 'width' => 0, 'height' => 100000 ) === cmr_liud_sanitize( array( 'width' => '0', 'height' => '100000' ) ) );
    cmr_check( 'existing upload failure preserved', array( 'error' => 'existing' ) === cmr_liud_check_upload( array( 'error' => 'existing' ) ) );
    $image = tempnam( get_temp_dir(), 'cmr' );
    $png = base64_decode( 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAusB9Wl6JVkAAAAASUVORK5CYII=' );
    $png = substr_replace( $png, pack( 'NN', 2, 3 ), 16, 8 );
    $png = substr_replace( $png, pack( 'N', crc32( substr( $png, 12, 17 ) ) ), 29, 4 );
    file_put_contents( $image, $png );
    $file = array( 'name' => 'fixture.png', 'tmp_name' => $image, 'error' => 0 );
    update_option( 'cmr_liud_settings', array( 'width' => 1, 'height' => 0 ) );
    cmr_check( 'width enforced on real image header', is_string( apply_filters( 'wp_handle_upload_prefilter', $file )['error'] ) );
    update_option( 'cmr_liud_settings', array( 'width' => 0, 'height' => 2 ) );
    cmr_check( 'height enforced for sideloads', is_string( apply_filters( 'wp_handle_sideload_prefilter', $file )['error'] ) );
    update_option( 'cmr_liud_settings', array( 'width' => 2, 'height' => 3 ) );
    cmr_check( 'exact dimensions accepted', $file === cmr_liud_check_upload( $file ) );
    update_option( 'cmr_liud_settings', array( 'width' => 0, 'height' => 0 ) );
    cmr_check( 'unlimited accepted', $file === cmr_liud_check_upload( $file ) );
    unlink( $image );
    delete_option( 'cmr_habbr_roles' );
    cmr_check( 'toolbar defaults unchanged', array() === cmr_habbr_roles() );
    cmr_check( 'unknown roles removed', array( 'subscriber' ) === cmr_habbr_sanitize( array( '', 'subscriber', 'invented-role' ) ) );
    update_option( 'cmr_habbr_roles', array( 'subscriber' ) );
    cmr_check( 'invalid roles preserve previous', array( 'subscriber' ) === cmr_habbr_sanitize( array( array( 'subscriber' ) ) ) );
    cmr_check( 'unselect all roles', array() === cmr_habbr_sanitize( array( '' ) ) );
    cmr_check( 'dashboard toolbar unchanged', true === cmr_habbr_show_toolbar( true ) );
    cmr_check( 'administrator cannot lose toolbar', true === cmr_habbr_show_toolbar( true ) );
    ob_start();
    cmr_habbr_field();
    $html = ob_get_clean();
    cmr_check( 'administrator role not offered', false === strpos( $html, 'value="administrator"' ) );
    cmr_check( 'checkbox input sentinel', false !== strpos( $html, 'type="hidden"' ) );
    switch_to_locale( 'es_ES' );
    foreach ( array( 'cmr_spid' => 'show-post-id', 'cmr_spt' => 'show-page-template', 'cmr_sle' => 'show-last-editor', 'cmr_slmd' => 'show-last-modified-date', 'cmr_smfs' => 'show-media-file-size' ) as $prefix => $domain ) {
        unload_textdomain( $domain );
        cmr_check( $prefix . ' Spanish catalog', load_textdomain( $domain, WP_PLUGIN_DIR . '/' . $domain . '/languages/' . $domain . '-es_ES.mo' ) );
    }
    cmr_check( 'Spanish column translated', 'Último editor' === cmr_sle_columns( array() )['cmr_sle_value'] );
    restore_previous_locale();
} else {
    $comment = wp_insert_comment( array( 'comment_post_ID' => $post_id, 'comment_author' => 'Name <img src=x>', 'comment_author_url' => 'https://example.net/', 'comment_content' => 'https://example.net/plain', 'comment_approved' => 1 ) );
    cmr_check( 'automatic comment links disabled', false === strpos( apply_filters( 'comment_text', 'https://example.net/plain' ), '<a ' ) );
    cmr_check( 'explicit comment links retained', false !== strpos( apply_filters( 'comment_text', '<a href="https://example.net/">Explicit</a>' ), '<a ' ) );
    cmr_check( 'author URL removed in standard accessor', '' === get_comment_author_url( $comment ) );
    cmr_check( 'author name escaped', false === strpos( get_comment_author_link( $comment ), '<img' ) );
    cmr_check( 'stored author URL preserved', 'https://example.net/' === get_comment( $comment )->comment_author_url );
    add_filter( 'home_url', function () { return 'https://example.test/blog/'; } );
    $links = array( 'https://example.test/blog/post/', 'https://example.test/blog', 'https://example.test/blogger/', 'https://external.test/blog/', 'https://example.test:8443/blog/', 'https://sub.example.test/blog/', 'invalid' );
    $pung = array();
    do_action_ref_array( 'pre_ping', array( &$links, &$pung, $post_id ) );
    cmr_check( 'own URLs removed', ! in_array( 'https://example.test/blog/post/', $links, true ) && ! in_array( 'https://example.test/blog', $links, true ) );
    cmr_check( 'external and sibling paths preserved', 5 === count( $links ) );
    delete_option( 'cmr_habbr_roles' );
    $subscriber = wp_insert_user( array( 'user_login' => 'cmr_test_subscriber', 'user_pass' => wp_generate_password(), 'role' => 'subscriber' ) );
    if ( is_wp_error( $subscriber ) ) {
        $subscriber = get_user_by( 'login', 'cmr_test_subscriber' )->ID;
    }
    wp_set_current_user( $subscriber );
    cmr_check( 'default subscriber toolbar preserved', true === cmr_habbr_show_toolbar( true ) );
    update_option( 'cmr_habbr_roles', array( 'subscriber' ) );
    cmr_check( 'selected subscriber toolbar hidden', false === apply_filters( 'show_admin_bar', true ) );
    cmr_check( 'false toolbar not re-enabled', false === cmr_habbr_show_toolbar( false ) );
    wp_set_current_user( $admin->ID );
    update_option( 'cmr_habbr_roles', array( 'administrator' ) );
    cmr_check( 'front administrator protected', true === cmr_habbr_show_toolbar( true ) );
    wp_set_current_user( 0 );
    cmr_check( 'logged-out toolbar state preserved', false === cmr_habbr_show_toolbar( false ) );
    $enqueued_before = array( wp_scripts()->queue, wp_styles()->queue );
    do_action( 'wp_enqueue_scripts' );
    $handles = array_merge( array_diff( wp_scripts()->queue, $enqueued_before[0] ), array_diff( wp_styles()->queue, $enqueued_before[1] ) );
    cmr_check( 'no plugin public assets', ! preg_grep( '/cmr|show-post-id|hide-admin-bar-by-role|limit-image-upload/', $handles ) );
}
$failed = array_values( array_filter( $checks, function ( $check ) { return ! $check['pass']; } ) );
echo wp_json_encode( array( 'scope' => $admin_scope ? 'admin' : 'front', 'wordpress' => get_bloginfo( 'version' ), 'php' => PHP_VERSION, 'passed' => count( $checks ) - count( $failed ), 'failed' => $failed, 'plugin_warnings' => $warnings, 'checks' => $checks ), JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE );
