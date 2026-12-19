// Phrasebook: a collection, not a homework list. Unmet phrases are silhouettes that hint where to find them.
import { h, mount, modal } from '../ui.js';
import { PHRASE_LEVELS } from './progress.js';
import { openCard } from './help.js';


export function levelDots(level) {
  return h('span', { class: 'lv', title: PHRASE_LEVELS[level] }, [1, 2, 3, 4].map(i => h('i', { class: i <= level ? 'on' : '' })));
}

export function phraseSheet(p, s) {
  if (!p) return;
  return openCard(p.id, { state: s, closeLabel: 'Done' });
}

/** Core phrases are always listed (silhouettes until met). Story chunks appear once you save them. */
export function phrasebookPage(el, { phrases, states, where = {}, saved = new Set(), review = new Set(), onChange }) {
  const all = Object.values(phrases);
  const core = all.filter(p => !p.lex);
  const list = all.filter(p => !p.lex || saved.has(p.id));
  const met = core.filter(p => states[p.id] && states[p.id].level >= 1);
  let filter = 'all';
  const grid = h('div', { class: 'pb-grid' });
  const W = id => where[id] || (states[id] && states[id].firstWhere ? '' : '');
  const paint = () => {
    const items = list.filter(p => filter === 'all' ? true
      : filter === 'met' ? states[p.id]
      : filter === 'saved' ? saved.has(p.id)
      : filter === 'practice' ? review.has(p.id)
      : (W(p.id) === filter))
      .sort((a, b) => (saved.has(b.id) - saved.has(a.id)) || (((states[b.id] || {}).level || 0) - ((states[a.id] || {}).level || 0)));
    if (!items.length) {
      grid.replaceChildren(h('p', { class: 'muted' }, filter === 'saved' ? 'Nothing saved yet. Tap an underlined phrase in a story, then ☆ Save to Phrasebook.'
        : filter === 'practice' ? 'Nothing to practice. Phrases whose Chinese you open land here until you meet them again in the story.' : 'Nothing here yet.'));
      return;
    }
    grid.replaceChildren(...items.map(p => {
      const s = states[p.id];
      if (!s && !saved.has(p.id)) return h('div', { class: 'pb-card locked' }, h('div', { class: 'pb-text' }, '? ? ?'), h('div', { class: 'pb-hint' }, where[p.id] ? 'Find it in ' + where[p.id] : 'Coming in a future episode'));
      return h('button', { class: 'pb-card', style: { position: 'relative' }, onclick: async () => { await phraseSheet(p, s); onChange && onChange(); } },
        saved.has(p.id) ? h('span', { class: 'pb-saved', 'aria-label': 'saved' }, '★') : null,
        h('div', { class: 'pb-text' }, p.text), h('div', { class: 'pb-en' }, p.en),
        h('div', { class: 'row gap' }, levelDots(s ? s.level : 0), review.has(p.id) ? h('span', { class: 'pb-again' }, 'practicing') : null));
    }));
  };
  const chip = (k, label) => h('button', { class: 'fchip' + (filter === k ? ' on' : ''), onclick: e => { filter = k; e.currentTarget.parentElement.querySelectorAll('.fchip').forEach(c => c.classList.remove('on')); e.currentTarget.classList.add('on'); paint(); } }, label);
  mount(el,
    h('header', { class: 'page-head' }, h('div', { class: 'kicker' }, 'Phrasebook'), h('h1', {}, `${met.length} of ${core.length} collected`),
      h('p', { class: 'muted' }, 'Expressions you meet in the stories land here, plus anything you save with ☆. The ones you look up or haven\'t mastered will quietly show up again in future scenes.')),
    h('div', { class: 'legend' }, [1, 2, 3, 4].map(l => h('span', {}, levelDots(l), PHRASE_LEVELS[l]))),
    h('div', { class: 'fchips' }, chip('all', 'All'), chip('met', 'Collected'), chip('saved', `Saved${saved.size ? ' · ' + saved.size : ''}`), chip('practice', `Practicing${review.size ? ' · ' + review.size : ''}`),
      chip('Text Me', 'Text Me'), chip('Passport', 'Passport'), chip('Overheard', 'Overheard')),
    grid);
  paint();
}
