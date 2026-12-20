// Unmute 2.1 · Tap to Understand.
// Underlined chunks open a small card; tapping a line shows its Chinese. Everything comes from the content packs (offline).
// Modes: 'english' (no help shown), 'tap' (default: quiet underlines, help on tap), 'full' (Chinese shown right away).
import { h } from '../ui.js';
import * as data from '../data.js';
import { phrases as getPhrases, episodes, decks, worldInfo } from '../content.js';
import { deriveHelp } from './progress.js';
import { segments } from './engine.js';
import { levelDots } from './phrasebook.js';
import { PHRASE_LEVELS } from './progress.js';

export const ASSIST = {
  english: { label: 'English Only', desc: 'No underlines, no Chinese. Pure story.' },
  tap: { label: 'Tap for Help', desc: 'Quiet underlines. Tap a phrase or a message when you need it.' },
  full: { label: 'Full Support', desc: 'Chinese under every line and inside every phrase card.' },
};
const REG = {
  casual: '朋友之间的日常口语；正式场合（如工作邮件）慎用。',
  neutral: '中性表达，大多数场合都合适。',
  playful: '开玩笑、调侃的语气，适合熟人之间。',
  polite: '客气礼貌，适合对陌生人、服务人员。',
  intimate: '亲密、带感情的表达，适合恋人或很亲近的人。',
  work: '职场用语；用在朋友之间会显得务实或有点好笑。',
  slang: '年轻人的流行说法，很随意；正式场合不要用。',
};

let mode = 'tap';
let state = { saved: new Set(), review: new Set() };
let openCount = 0;
let idleWaiters = [];
let index = null, indexSrc = null;

export const getMode = () => mode;
export function setMode(m) { mode = ASSIST[m] ? m : 'tap'; }

/** Re-read saved / needs-practice state from the event log. */
export async function refresh(events) {
  state = deriveHelp(events || await data.events());
  return state;
}
export const isSaved = id => state.saved.has(id);
export const inReview = id => state.review.has(id);
export const reviewSet = () => state.review;

/** Resolves when no help card is open (story pacing waits for this). */
export function idle() { return openCount ? new Promise(r => idleWaiters.push(r)) : Promise.resolve(); }

/** Fallback lookup for lines saved before 2.1 (their log entries carry no tr/gl). */
function lineIndex() {
  const eps = episodes();
  if (index && indexSrc === eps) return index;
  index = new Map(); indexSrc = eps;
  const add = o => { if (o && o.text && (o.tr || o.gl) && !index.has(o.text)) index.set(o.text, { tr: o.tr, gl: o.gl }); };
  const walk = nodes => { for (const n of Object.values(nodes || {})) { add(n); for (const o of n.opts || []) add(o); } };
  for (const ep of eps) walk(ep.nodes);
  for (const d of decks()) for (const c of d.cards || []) walk(c.nodes);
  return index;
}
export function helpFor(entry) {
  if (!entry || entry.own) return { tr: null, gl: [] };
  if (entry.tr || entry.gl) return { tr: entry.tr || null, gl: entry.gl || [] };
  const f = lineIndex().get(entry.text);
  return f ? { tr: f.tr || null, gl: f.gl || [] } : { tr: null, gl: [] };
}

/** Nodes for a line of story text. */
export function lineNodes(text, gl, { where = '' } = {}) {
  if (mode === 'english' || !gl || !gl.length) return [text];
  const phr = getPhrases();
  return segments(text, gl).map(seg => {
    if (!seg.id || !phr[seg.id]) return seg.text;
    const el = h('span', { class: 'gl' + (inReview(seg.id) ? ' again' : '') + (mode === 'full' ? ' strong' : ''), role: 'button', tabindex: '0', 'data-gl': seg.id },
      seg.text);
    const open = e => { e.stopPropagation(); e.preventDefault(); openCard(seg.id, { ctx: seg.ctx, surface: seg.text, where }); };
    el.addEventListener('click', open);
    el.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') open(e); });
    return el;
  });
}

/** Expression chips are redundant when the same phrase is already underlined in the line. */
export function chipIds(x, gl) {
  if (mode === 'english' || !gl || !gl.length) return x || [];
  const under = new Set(gl.map(g => g[1]));
  return (x || []).filter(id => !under.has(id));
}

/** A folded "查看中文" control under a line, with the translation right below it.
 *  Tap and Full modes both show the control; Full starts unfolded. English Only shows nothing. */
export function trLine(tr) {
  if (mode === 'english' || !tr) return null;
  let open = mode === 'full';
  const text = h('div', { class: 'tr', lang: 'zh', hidden: open ? null : true }, tr);
  const btn = h('span', { class: 'tr-btn', role: 'button', tabindex: '0', lang: 'zh' });
  const paint = () => { btn.textContent = open ? '⌃ 收起中文' : '⌄ 查看中文'; btn.setAttribute('aria-expanded', String(open)); text.hidden = !open; };
  const toggle = e => {
    e.stopPropagation(); e.preventDefault();
    open = !open; paint();
    if (open) requestAnimationFrame(() => text.scrollIntoView({ block: 'nearest', behavior: 'smooth' }));
  };
  btn.addEventListener('click', toggle);
  btn.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') toggle(e); });
  paint();
  return h('div', { class: 'tr-wrap' }, btn, text);
}
/** Kept for compatibility: translation now has its own button, so tapping the bubble does nothing extra. */
export function tapToTranslate() {}

const WORLD_NAMES = { textme: 'Text Me', passport: 'Passport', overheard: 'Overheard' };
/** Echo: where you've met this phrase — "Seen in 3 situations: Text Me · friend, Office Hours · colleague". */
export function situations(pstate) {
  const ctx = pstate && pstate.ctx ? [...pstate.ctx] : [];
  if (!ctx.length) return null;
  const label = c => { const [w, r] = c.split('/'); const name = WORLD_NAMES[w] || (worldInfo(w) || {}).title || w; return r && r !== 'other' ? `${name} · ${r}` : name; };
  return h('p', { class: 'gl-ctx' }, h('span', { class: 'k' }, ctx.length === 1 ? 'Seen in 1 situation' : `Seen in ${ctx.length} situations`), ctx.map(label).join(' · '));
}

/** The phrase card. ctx = what it means in this line (optional). */
export function openCard(id, { ctx = '', surface = '', where = '', state: pstate = null, closeLabel = 'Back to the story' } = {}) {
  const p = getPhrases()[id];
  if (!p) return Promise.resolve();
  openCount++;
  return new Promise(resolve => {
    const tone = p.tone || REG[p.reg] || '';
    const zhBox = h('div', { class: 'gl-zh', lang: 'zh', hidden: mode === 'full' ? null : true },
      p.zh ? h('div', {}, h('span', { class: 'k' }, '中文'), h('p', {}, p.zh)) : null,
      ctx ? h('div', {}, h('span', { class: 'k' }, '这里'), h('p', {}, ctx)) : null,
      tone ? h('div', {}, h('span', { class: 'k' }, '语气'), h('p', {}, tone)) : null);
    let zhSeen = mode === 'full';
    const reviewNote = h('p', { class: 'gl-review', hidden: true }, 'Marked to practice — it will come back in later scenes.');
    const showZh = () => {
      zhBox.hidden = false; zhBtn.hidden = true; zhSeen = true;
      reviewNote.hidden = false;
    };
    const zhBtn = h('button', { class: 'gl-zh-btn', hidden: mode !== 'tap' ? true : null, onclick: showZh }, '中文解释');
    const saveBtn = h('button', { class: 'btn ghost sm gl-save', onclick: async () => {
      const on = !state.saved.has(id);
      on ? state.saved.add(id) : state.saved.delete(id);
      paintSave();
      await data.log('save', id, { on });
    } });
    const paintSave = () => { saveBtn.textContent = state.saved.has(id) ? '★ Saved to Phrasebook' : '☆ Save to Phrasebook'; saveBtn.classList.toggle('on', state.saved.has(id)); };
    paintSave();
    if (zhSeen) reviewNote.hidden = false;

    const close = async () => {
      wrap.classList.remove('show');
      setTimeout(() => wrap.remove(), 180);
      document.removeEventListener('keydown', onKey);
      await data.log('gloss', id, { zh: !!zhSeen, where }).catch(() => {});
      if (zhSeen) state.review.add(id);
      document.querySelectorAll(`.gl[data-gl="${CSS.escape(id)}"]`).forEach(el => el.classList.toggle('again', state.review.has(id)));
      openCount = Math.max(0, openCount - 1);
      if (!openCount) { const w = idleWaiters; idleWaiters = []; w.forEach(f => f()); }
      resolve(zhSeen);
    };
    const onKey = e => { if (e.key === 'Escape') close(); };
    document.addEventListener('keydown', onKey);
    const level = pstate ? pstate.level : 0;
    const card = h('div', { class: 'gl-card', role: 'dialog', 'aria-modal': 'true', 'aria-label': p.text },
      h('div', { class: 'gl-top' },
        h('div', { class: 'grow' }, h('div', { class: 'gl-expr' }, p.text), p.reg ? h('span', { class: 'gl-reg' }, p.reg) : null),
        h('button', { class: 'icon-btn ghost gl-x', 'aria-label': 'Close', onclick: close }, '×')),
      h('p', { class: 'gl-en' }, p.en),
      p.ex ? h('p', { class: 'gl-ex' }, h('span', { class: 'k' }, 'Another way to use it'), '“' + p.ex + '”') : null,
      pstate ? h('div', { class: 'p-meta' }, levelDots(level), h('span', {}, PHRASE_LEVELS[level])) : null,
      pstate && pstate.firstWhere ? h('p', { class: 'muted sm' }, 'First met in: ' + pstate.firstWhere) : null,
      situations(pstate),
      mode === 'english' ? null : zhBtn,
      mode === 'english' ? null : zhBox,
      reviewNote,
      h('div', { class: 'gl-actions' }, saveBtn, h('button', { class: 'btn primary sm', onclick: close }, closeLabel)));
    const wrap = h('div', { class: 'gl-wrap', onclick: e => { if (e.target === wrap) close(); } }, card);
    document.body.appendChild(wrap);
    requestAnimationFrame(() => wrap.classList.add('show'));
  });
}
