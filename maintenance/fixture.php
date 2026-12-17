<?php
// Test-only mu-plugin for disposable WordPress Playground instances.
$cmr_case = isset( $_GET['cmr_case'] ) ? $_GET['cmr_case'] : '';
if ( ! in_array( $cmr_case, array( 'default', 'active', 'both', 'reverse', 'config', 'zero', 'spanish' ), true ) ) {
    return;
}
$cmr_fixture = array(
    'change-autosave-interval/change-autosave-interval.php',
    'change-wp-empty-trash-time/change-wp-empty-trash-time.php',
    'limit-revisions/limit-wordpress-revisions.php',
    'remove-web-field-from-comments-form/remove-web-field-from-comments-form.php',
    'show-user-id/show-user-id.php',
    'show-user-registration-date/show-user-registration-date.php',
    'show-user-password/show-user-password.php',
);
if ( in_array( $cmr_case, array( 'both', 'reverse', 'config' ), true ) ) {
    $cmr_fixture[] = 'disable-trash/disable-trash.php';
    $cmr_fixture[] = 'disable-wp-revisions/disable-wp-revisions.php';
}
if ( 'reverse' === $cmr_case ) {
    $cmr_fixture = array_reverse( $cmr_fixture );
}
add_filter( 'pre_option_active_plugins', function () use ( $cmr_fixture ) { return $cmr_fixture; } );
foreach ( array( 'cmr_cwasi_settings', 'cmr_cwett_settings', 'cmr_lwr_settings', 'cmr_rwffcf_settings' ) as $cmr_option ) {
    delete_option( $cmr_option );
}
if ( 'default' !== $cmr_case ) {
    update_option( 'cmr_cwasi_settings', array( 'one' => 90 ) );
    update_option( 'cmr_cwett_settings', array( 'one' => 'zero' === $cmr_case ? 0 : 7 ) );
    update_option( 'cmr_lwr_settings', array( 'one' => 3 ) );
    update_option( 'cmr_rwffcf_settings', array( 'one' => 'on' ) );
}
if ( 'config' === $cmr_case ) {
    define( 'AUTOSAVE_INTERVAL', 120 );
    define( 'EMPTY_TRASH_DAYS', 14 );
    define( 'WP_POST_REVISIONS', 4 );
}
if ( 'spanish' === $cmr_case ) {
    add_filter( 'locale', function () { return 'es_ES'; } );
    add_filter( 'determine_locale', function () { return 'es_ES'; } );
}
