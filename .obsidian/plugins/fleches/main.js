'use strict';

const obsidian = require('obsidian');
const { EditorView, keymap } = require('@codemirror/view');
const { StateEffect, StateField, Prec } = require('@codemirror/state');
const { syntaxTree } = require('@codemirror/language');

// Du plus long au plus court : le premier qui correspond gagne.
const REGLES = [
	{ avant: '<=', fleche: '⇔' },
	{ avant: '<-', fleche: '↔' },
	{ avant: '=', fleche: '⇒' },
	{ avant: '-', fleche: '→' },
];

const IGNORER = /code|math|frontmatter|templater|comment/;

function zoneIgnoree(state, pos) {
	if (pos <= 0) return false;
	let noeud = syntaxTree(state).resolveInner(pos, -1);
	for (; noeud; noeud = noeud.parent) {
		if (IGNORER.test(noeud.type.name)) return true;
	}
	return false;
}

// Mémorise la dernière conversion pour pouvoir l'annuler avec Retour arrière.
const poserAnnulation = StateEffect.define();
const champAnnulation = StateField.define({
	create: () => null,
	update(valeur, tr) {
		for (const e of tr.effects) if (e.is(poserAnnulation)) return e.value;
		if (tr.docChanged || tr.selection) return null;
		return valeur;
	},
});

const conversion = EditorView.inputHandler.of((view, from, to, texte) => {
	if (texte !== '>' || from !== to) return false;
	const state = view.state;
	const debutLigne = state.doc.lineAt(from).from;
	const avant = state.sliceDoc(Math.max(debutLigne, from - 3), from);

	for (const { avant: motif, fleche } of REGLES) {
		if (!avant.endsWith(motif)) continue;
		const debut = from - motif.length;
		// Ne pas casser « --> » (fin de commentaire HTML) ni « ==> ».
		const precedent = state.sliceDoc(Math.max(debutLigne, debut - 1), debut);
		if (motif.length === 1 && precedent === motif) return false;
		if (zoneIgnoree(state, from)) return false;
		view.dispatch({
			changes: { from: debut, to, insert: fleche },
			selection: { anchor: debut + fleche.length },
			effects: poserAnnulation.of({ from: debut, to: debut + fleche.length, texte: motif + '>' }),
			userEvent: 'input.type',
		});
		return true;
	}
	return false;
});

const retourArriere = Prec.highest(keymap.of([{
	key: 'Backspace',
	run(view) {
		const annul = view.state.field(champAnnulation, false);
		const sel = view.state.selection.main;
		if (!annul || !sel.empty || sel.head !== annul.to) return false;
		view.dispatch({
			changes: { from: annul.from, to: annul.to, insert: annul.texte },
			selection: { anchor: annul.from + annul.texte.length },
			effects: poserAnnulation.of(null),
			userEvent: 'delete.backward',
		});
		return true;
	},
}]));

class Fleches extends obsidian.Plugin {
	onload() {
		this.registerEditorExtension([champAnnulation, conversion, retourArriere]);
	}
}

module.exports = Fleches;
