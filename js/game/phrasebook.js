// Phrasebook: a collection, not a homework list. Unmet phrases are silhouettes that hint where to find them.
import { h, mount, modal } from '../ui.js';
import { PHRASE_LEVELS } from './progress.js';


export function levelDots(level) {
  return h('span', { class: 'lv', title: PHRASE_LEVELS[level] }, [1, 2, 3, 4].map(i => h('i', { class: i <= level ? 'on' : '' })));
}

export function phraseSheet(p, s) {
  if (!p) return;
  const level = s ? s.level : 0;
  return modal({
    title: p.text,
    body: h('div', { class: 'sheet' },
      h('p', { class: 'p-en' }, p.en),
      p.ex ? h('p', { class: 'p-ex' }, '“' + p.ex + '”') : null,
      h('div', { class: 'p-meta' }, levelDots(level), h('span', {}, PHRASE_LEVELS[level]), p.reg ? h('span', { class: 'tagline' }, p.reg) : null),
      s && s.firstWhere ? h('p', { class: 'muted sm' }, 'First met in: ' + s.firstWhere) : null,
      p.zh ? h('details', { class: 'zh' }, h('summary', {}, '中文提示'), h('p', {}, p.zh)) : null),
    buttons: [{ label: 'Got it', value: true, primary: true }],
  });
}

export function phrasebookPage(el, { phrases, states, where = {} }) {
  const list = Object.values(phrases);
  const met = list.filter(p => states[p.id] && states[p.id].level >= 1);
  const groups = {};
  for (const p of list) (groups[p.world] || (groups[p.world] = [])).push(p);
  let filter = 'all';
  const grid = h('div', { class: 'pb-grid' });
  const paint = () => {
    const items = list.filter(p => filter === 'all' || (filter === 'met' ? states[p.id] : (where[p.id] || '') === filter))
      .sort((a, b) => ((states[b.id] || {}).level || 0) - ((states[a.id] || {}).level || 0));
    grid.replaceChildren(...items.map(p => {
      const s = states[p.id];
      if (!s) return h('div', { class: 'pb-card locked' }, h('div', { class: 'pb-text' }, '? ? ?'), h('div', { class: 'pb-hint' }, where[p.id] ? 'Find it in ' + where[p.id] : 'Coming in a future episode'));
      return h('button', { class: 'pb-card', onclick: () => phraseSheet(p, s) },
        h('div', { class: 'pb-text' }, p.text), h('div', { class: 'pb-en' }, p.en), levelDots(s.level));
    }));
  };
  const chip = (k, label) => h('button', { class: 'fchip' + (filter === k ? ' on' : ''), onclick: e => { filter = k; e.currentTarget.parentElement.querySelectorAll('.fchip').forEach(c => c.classList.remove('on')); e.currentTarget.classList.add('on'); paint(); } }, label);
  mount(el,
    h('header', { class: 'page-head' }, h('div', { class: 'kicker' }, 'Phrasebook'), h('h1', {}, `${met.length} of ${list.length} collected`),
      h('p', { class: 'muted' }, 'Expressions you meet in the stories land here. The ones you haven\'t mastered will quietly show up again in future scenes.')),
    h('div', { class: 'legend' }, [1, 2, 3, 4].map(l => h('span', {}, levelDots(l), PHRASE_LEVELS[l]))),
    h('div', { class: 'fchips' }, chip('all', 'All'), chip('met', 'Collected'), chip('Text Me', 'Text Me'), chip('Passport', 'Passport'), chip('Overheard', 'Overheard')),
    grid);
  paint();
}
