/**
 * Le bloc « Espace devis », vu depuis l'éditeur.
 *
 * L'éditeur n'affiche pas le simulateur réel : il occupe la largeur entière,
 * pose un fond fixe et attend des scripts qui ne tournent pas ici. Il
 * recouvrirait la zone d'édition. On montre donc un encart qui dit ce qui
 * sera là, et le vrai rendu se fait côté site par blocks/devis/render.php.
 *
 * Écrit en JavaScript simple, sans étape de compilation : le thème se déploie
 * par un « git pull », sans outillage sur le serveur.
 */
( function ( blocks, element, blockEditor, i18n ) {
	'use strict';

	var el = element.createElement;
	var __ = i18n.__;

	blocks.registerBlockType( 'coucousimon/devis', {
		edit: function () {
			var props = blockEditor.useBlockProps( { className: 'devis-editeur' } );

			return el(
				'div',
				props,
				el( 'span', { className: 'devis-editeur__titre' }, __( 'Espace devis', 'coucousimon' ) ),
				el(
					'p',
					{ className: 'devis-editeur__texte' },
					__( 'Le simulateur s’affiche ici sur le site : choix de la formule, lieu, carte du trajet, estimation et coordonnées. Rien à régler depuis l’éditeur.', 'coucousimon' )
				),
				el(
					'p',
					{ className: 'devis-editeur__texte' },
					__( 'Pour y renvoyer depuis un lien ou un bouton, utilisez l’ancre #devis.', 'coucousimon' )
				),
				el(
					'p',
					{ className: 'devis-editeur__texte' },
					__( 'Pour changer un tarif ou un texte de formule, il faut passer par le code du thème.', 'coucousimon' )
				)
			);
		},

		// Bloc rendu par le serveur : rien n'est enregistré dans la page.
		save: function () {
			return null;
		}
	} );
}( window.wp.blocks, window.wp.element, window.wp.blockEditor, window.wp.i18n ) );
