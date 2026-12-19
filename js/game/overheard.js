// Overheard: one line, caught out of context. Three guesses; every miss reveals a clue.
// A new line unlocks each day, but nothing expires and nothing is "due".
import { h, mount, icon } from '../ui.js';
import { db } from '../db.js';
import * as data from '../data.js';
import { rng, hashStr } from './engine.js';
import { phraseSheet } from './phrasebook.js';

const DAY = 86400000;
const dayNo = (t = Date.now()) => Math.floor((t - new Date(t).getTimezoneOffset() * 60000) / DAY);

export async function overheardState(items) {
  let g = await db.getKV('game:overheard');
  if (!g) { g = { start: dayNo(), updatedAt: Date.now() }; await db.setKV('game:overheard', g); }
  const unlocked = Math.min(items.length, 3 + Math.max(0, dayNo() - g.start));
  const evs = (await data.events()).filter(e => e.type === 'overheard');
  const solved = new Set(evs.filter(e => e.data && e.data.solved).map(e => e.itemId));
  const played = new Set(evs.map(e => e.itemId));
  return { unlocked, solved, played, today: items[unlocked - 1] };
}

function shuffled(item) {
  const r = rng(hashStr(item.id));
  const idx = item.opts.map((_, i) => i);
  for (let i = idx.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; }
  return idx;
}

export function playOverheard(el, { item, phrases, states, onDone, onNext }) {
  let tries = 0, over = false;
  const order = shuffled(item);
  const clues = h('div', { class: 'clues' });
  const result = h('div', {});
  const optBox = h('div', { class: 'opts' }, order.map(i => h('button', { class: 'opt', 'data-i': i, onclick: e => guess(i, e.currentTarget) }, h('span', { class: 'opt-text' }, item.opts[i]))));
  mount(el, h('div', { class: 'oh' },
    h('div', { class: 'oh-kicker' }, 'Overheard'),
    h('blockquote', { class: 'oh-line' }, '“' + item.line + '”'),
    h('p', { class: 'oh-ctx' }, item.ctx),
    h('div', { class: 'prompt' }, item.q),
    optBox, clues, result));

  async function guess(i, btn) {
    if (over) return;
    tries++;
    if (i === item.answer) return end(true, btn);
    btn.classList.add('miss'); btn.disabled = true;
    if (tries < 3 && item.clues[tries - 1]) clues.append(h('div', { class: 'clue' }, h('span', {}, 'Clue ' + tries), item.clues[tries - 1]));
    if (tries >= 3) end(false);
  }
  async function end(solved, btn) {
    over = true;
    optBox.querySelectorAll('button').forEach(b => { b.disabled = true; if (Number(b.dataset.i) === item.answer) b.classList.add('hit'); });
    await data.log('overheard', item.id, { solved, tries, x: item.x || [] });
    mount(result, h('div', { class: 'oh-result' },
      h('div', { class: 'end-kicker' }, solved ? (tries === 1 ? 'First try!' : `Got it in ${tries}`) : 'Tricky one'),
      h('p', {}, item.explain),
      h('div', { class: 'chips' }, (item.x || []).map(id => phrases[id] ? h('button', { class: 'chip', onclick: () => phraseSheet(phrases[id], states[id]) }, h('span', {}, '✦'), phrases[id].text) : null)),
      item.zh ? h('details', { class: 'zh' }, h('summary', {}, '中文提示'), h('p', {}, item.zh)) : null,
      h('div', { class: 'end-actions' },
        onNext ? h('button', { class: 'btn primary', onclick: onNext }, 'Another one') : null,
        h('button', { class: 'btn ghost', onclick: onDone }, 'Done'))));
  }
}
