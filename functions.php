<?php
/**
 * Coucou Simon — amorçage du thème.
 *
 * Un thème bloc n'a presque pas besoin de PHP : tout le style vient de
 * theme.json. Ce fichier ne sert qu'à charger style.css, que WordPress
 * ne joint pas automatiquement à la page.
 *
 * @package coucousimon
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

require_once get_theme_file_path( 'inc/devis.php' );

/**
 * Charge la feuille de style du thème côté site public.
 */
function coucousimon_enqueue_styles() {
	wp_enqueue_style(
		'coucousimon-style',
		get_stylesheet_uri(),
		array(),
		wp_get_theme()->get( 'Version' )
	);
}
add_action( 'wp_enqueue_scripts', 'coucousimon_enqueue_styles' );

/**
 * Même feuille de style dans l'éditeur de blocs.
 */
function coucousimon_editor_styles() {
	add_editor_style( 'style.css' );
}
add_action( 'after_setup_theme', 'coucousimon_editor_styles' );

/**
 * Catégorie de patterns propre au thème.
 */
function coucousimon_pattern_category() {
	register_block_pattern_category(
		'coucousimon',
		array( 'label' => __( 'Coucou Simon', 'coucousimon' ) )
	);
}
add_action( 'init', 'coucousimon_pattern_category' );

/**
 * Déclare le bloc « Espace devis ».
 *
 * Le devis était posé dans le gabarit de page. Il devient un bloc, que Simon
 * pose lui-même dans le contenu : il peut ainsi mettre des vidéos et du texte
 * au-dessus, et tout reste modifiable depuis l'éditeur de page habituel.
 */
function coucousimon_register_blocks() {
	register_block_type( get_theme_file_path( 'blocks/devis' ) );
}
add_action( 'init', 'coucousimon_register_blocks' );

/**
 * Charge ce dont le devis a besoin.
 *
 * Appelée depuis blocks/devis/render.php, donc au moment précis où le bloc
 * s'affiche : une page sans devis ne charge rien de tout ceci.
 */
function coucousimon_devis_assets() {
	static $fait = false;

	if ( $fait ) {
		return;
	}

	$fait   = true;
	$version = wp_get_theme()->get( 'Version' );

	/*
	 * Le motif animé du fond : le maillage, puis le composant qui l'anime.
	 * Copiés du design system. Le motif fixe reste posé en fond derrière, si
	 * bien qu'il n'y a jamais de vide, même si ces deux fichiers échouent.
	 * Le composant se fige de lui-même quand le visiteur a demandé à son
	 * système de réduire les animations.
	 */
	wp_enqueue_script(
		'coucousimon-triangles-mesh',
		get_theme_file_uri( 'assets/motifs/triangles-mesh.js' ),
		array(),
		$version,
		array( 'in_footer' => true )
	);

	wp_enqueue_script(
		'coucousimon-triangles-live',
		get_theme_file_uri( 'assets/motifs/triangles-live.js' ),
		array( 'coucousimon-triangles-mesh' ),
		$version,
		array( 'in_footer' => true )
	);

	wp_enqueue_script(
		'coucousimon-devis',
		get_theme_file_uri( 'assets/js/devis.js' ),
		array(),
		$version,
		array(
			'in_footer' => true,
			'strategy'  => 'defer',
		)
	);

	/*
	 * Ce que le script a besoin de savoir. Leaflet n'est pas chargé ici : le
	 * script ira le chercher lui-même, et seulement si le visiteur demande à
	 * voir la carte. Inutile d'imposer 160 Ko à qui ne la regardera pas.
	 */
	wp_add_inline_script(
		'coucousimon-devis',
		'window.coucousimonDevis = ' . wp_json_encode(
			array(
				'racine'     => esc_url_raw( rest_url( 'coucousimon/v1/' ) ),
				'leafletJs'  => esc_url_raw( get_theme_file_uri( 'assets/vendor/leaflet/leaflet.js' ) ),
				'leafletCss' => esc_url_raw( get_theme_file_uri( 'assets/vendor/leaflet/leaflet.css' ) ),
				'origine'    => COUCOUSIMON_ORIGINE,
				'origineNom' => __( 'La Ciotat', 'coucousimon' ),
				'tarifKm'    => COUCOUSIMON_TARIF_KM,
			)
		) . ';',
		'before'
	);
}
