<?php
/**
 * Dépendances de editor.js.
 *
 * Normalement produit par un outil de compilation. Le thème n'en a pas : ce
 * fichier est écrit à la main, et c'est lui qui garantit que wp.blocks,
 * wp.element, wp.blockEditor et wp.i18n existent avant que editor.js ne parte.
 * Sans lui, WordPress ne charge aucune dépendance et le script échoue en
 * silence — le bloc n'apparaît alors nulle part dans l'éditeur.
 *
 * @package coucousimon
 */

return array(
	'dependencies' => array(
		'wp-blocks',
		'wp-element',
		'wp-block-editor',
		'wp-i18n',
	),
	'version'      => '1.1.0',
);
