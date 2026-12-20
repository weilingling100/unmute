// Unmute 2.0 · app shell and pages
import { h, $, mount, icon, toast, modal, fmtDate } from './ui.js';
import { db, requestPersistence, storageEstimate, memoryOnly } from './db.js';
import * as data from './data.js';
import { loadPacks, episodes, episode, decks, phrases as getPhrases, overheardItems, worlds, worldInfo, parsePacks, describePack, saveUserPacks, removeUserPack } from './content.js';
import { downloadBackup, buildBackup, previewImport, applyImport, listSnapshots, restoreSnapshot } from './backup.js';
import { stopAll } from './lifecycle.js';
import { runEpisode, loadRun } from './game/runner.js';
import { derivePhrasebook, deriveXP, levelFor, endingsFound, achievements, deriveHelp } from './game/progress.js';
import * as help from './game/help.js';
import { phrasebookPage } from './game/phrasebook.js';
import { overheardState, playOverheard } from './game/overheard.js';

export const APP_VERSION = '2.5.0';
window.__unmute = { version: APP_VERSION };
const view = () => $('#view');

async function boot() {
  await loadPacks();
  requestPersistence();
  if ('serviceWorker' in navigator && location.protocol === 'https:') navigator.serviceWorker.register('sw.js').catch(() => {});
  window.addEventListener('hashchange', route);
  document.addEventListener('click', e => { const a = e.target.closest('[data-go]'); if (a) { e.preventDefault(); location.hash = a.dataset.go; } });
  route();
}

async function route() {
  stopAll('leave');
  const parts = (location.hash.replace(/^#\/?/, '') || 'home').split('/');
  const [path, arg, arg2] = parts;
  document.body.classList.toggle('in-play', path === 'play');
  window.scrollTo(0, 0);
  const tab = { home: 'home', world: 'home', textme: 'home', passport: 'home', overheard: 'home', play: 'home', phrasebook: 'phrasebook', me: 'me', settings: 'settings', data: 'settings' }[path] || 'home';
  document.querySelectorAll('.tabbar a').forEach(a => a.classList.toggle('on', a.dataset.tab === tab));
  const pages = { home, textme, passport, overheard, phrasebook, me, settings, data: dataPage, play, world: worldPage };
  try { await (pages[path] || home)(arg, arg2); }
  catch (e) { console.error(e); mount(view(), h('div', { class: 'card' }, h('h2', {}, 'Something went wrong'), h('p', { class: 'muted' }, String(e.message || e)), h('a', { class: 'btn primary', href: '#/home' }, 'Home'))); }
}

// ---------- helpers ----------
async function snapshot() {
  const evs = await data.events();
  const pstates = derivePhrasebook(evs);
  const xp = deriveXP(evs, pstates, isCore);
  return { evs, pstates, xp, lvl: levelFor(xp), found: endingsFound(evs) };
}
const isCore = id => { const p = getPhrases()[id]; return !!p && !p.lex; };
const endsOf = p => Object.entries(p.nodes).filter(([, n]) => n.t === 'end').map(([id, n]) => ({ id, ...n }));
function unlocked(ep, list, found) {
  const i = list.indexOf(ep);
  return i <= 0 || !!(found[list[i - 1].id] && found[list[i - 1].id].size);
}
async function continueTarget() {
  const kvs = await db.all('kv');
  const runs = kvs.filter(k => k.k.startsWith('run:') && k.v && !k.v.done && episode(k.k.slice(4))).sort((a, b) => b.v.updatedAt - a.v.updatedAt);
  if (!runs.length) return null;
  const r = runs[0].v, p = episode(r.ep);
  const last = [...r.log].reverse().find(e => e.text);
  const who = last && last.k === 'msg' ? ((p.cast[last.from] || {}).name || last.from) : last && last.k === 'me' ? 'You' : '';
  return { p, who, text: last ? last.text : p.tagline };
}

// ---------- home ----------
async function home() {
  const { lvl, found } = await snapshot();
  const cont = await continueTarget();
  const tm = episodes('textme');
  const nextTm = tm.find(e => !(found[e.id] && found[e.id].size) && unlocked(e, tm, found)) || tm[0];
  const ohItems = overheardItems();
  const oh = ohItems.length ? await overheardState(ohItems) : null;
  const hour = new Date().getHours();
  const hello = hour < 5 ? 'Up late' : hour < 12 ? 'Morning' : hour < 18 ? 'Afternoon' : 'Evening';
  mount(view(),
    h('header', { class: 'home-head' },
      h('div', {}, h('div', { class: 'kicker' }, 'Unmute'), h('h1', {}, `${hello}, Narak.`)),
      h('a', { class: 'lvl-badge', href: '#/me' }, h('b', {}, 'Lv ' + lvl.level), h('span', {}, lvl.title))),
    cont ? h('a', { class: 'continue', href: '#/play/' + cont.p.id },
      h('div', { class: 'cont-kicker' }, 'Continue · ' + cont.p.title),
      h('div', { class: 'cont-line' }, cont.who ? h('b', {}, cont.who + ': ') : null, cont.text),
      h('span', { class: 'cont-go' }, icon('play'))) :
      h('a', { class: 'continue', href: '#/play/' + nextTm.id },
        h('div', { class: 'cont-kicker' }, (found[nextTm.id] ? 'Replay' : 'Up next') + ' · Text Me · ' + ((nextTm.season || 1) > 1 ? 'Season ' + nextTm.season + ' · ' : '') + 'Episode ' + (nextTm.order || tm.indexOf(nextTm) + 1)),
        h('div', { class: 'cont-line' }, h('b', {}, nextTm.title + ' '), nextTm.tagline), h('span', { class: 'cont-go' }, icon('play'))),
    h('div', { class: 'worlds' },
      h('a', { class: 'world w-textme', href: '#/textme' }, art('textme'), h('div', { class: 'w-body' }, h('div', { class: 'w-name' }, 'Text Me'), h('div', { class: 'w-tag' }, 'Your phone. Their drama. Your replies.'), h('div', { class: 'w-stat' }, `${tm.filter(e => found[e.id]).length}/${tm.length} episodes`))),
      h('a', { class: 'world w-passport', href: '#/passport' }, art('passport'), h('div', { class: 'w-body' }, h('div', { class: 'w-name' }, 'Passport'), h('div', { class: 'w-tag' }, 'Three cities, one backpack, random chaos.'), h('div', { class: 'w-stat' }, (() => { const t = episodes('passport'); const n = t.reduce((a, e) => a + (found[e.id] ? found[e.id].size : 0), 0); return t.length > 1 ? `${t.length} trips · ${n} endings found` : n ? `${n} ending${n > 1 ? 's' : ''} found` : 'New trip'; })()))),
      h('a', { class: 'world w-overheard', href: '#/overheard' }, art('overheard'), h('div', { class: 'w-body' }, h('div', { class: 'w-name' }, 'Overheard'), h('div', { class: 'w-tag' }, 'One line. What\'s really going on?'), h('div', { class: 'w-stat' }, oh ? (oh.played.has(oh.today.id) ? 'Today\'s line: done' : 'Today\'s line is waiting') : ''))),
      ...worlds().filter(w => episodes(w.world).length).map(w => {
        const eps = episodes(w.world);
        return h('a', { class: 'world', href: '#/world/' + w.world, style: worldStyle(w) }, art(w.world), h('div', { class: 'w-body' }, h('div', { class: 'w-name' }, w.title), h('div', { class: 'w-tag' }, w.tagline || ''), h('div', { class: 'w-stat' }, `${eps.filter(e => found[e.id]).length}/${eps.length} episodes`)));
      }),
      ...SOON.filter(([id]) => !worldInfo(id) || !episodes(id).length)
        .map(([, n, t]) => h('div', { class: 'world w-soon' }, h('div', { class: 'w-body' }, h('div', { class: 'w-name' }, n), h('div', { class: 'w-tag' }, t), h('div', { class: 'w-stat' }, icon('lock'), ' Coming soon'))))),
    h('a', { class: 'pb-link', href: '#/phrasebook' }, h('span', { class: 'pb-ico' }, '✦'), h('div', {}, h('b', {}, 'Phrasebook'), h('span', {}, 'Everything you\'ve picked up along the way')), icon('back')),
    memoryOnly ? h('p', { class: 'note warn' }, 'Preview mode: this browser isn\'t saving progress. Install from your own address to keep your game.') : null);
}

const SOON = [['office', 'Office Hours', 'Teaching, deans and reply-all disasters.'], ['maple', 'Maple Street', 'A year in Denver: neighbors, potlucks and small talk.'], ['lines', 'Between the Lines', 'Sarcasm, jokes and what people really mean.']];
const worldStyle = w => (w.colors ? { background: `linear-gradient(135deg, ${w.colors[0]}, ${w.colors[1]})` } : {});

function art(kind) {
  const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  s.setAttribute('viewBox', '0 0 200 120'); s.setAttribute('class', 'w-art'); s.setAttribute('aria-hidden', 'true');
  s.innerHTML = {
    textme: '<rect x="18" y="22" width="96" height="30" rx="15" fill="rgba(255,255,255,.92)"/><rect x="74" y="60" width="104" height="30" rx="15" fill="rgba(255,255,255,.35)"/><circle cx="104" cy="75" r="3.5" fill="#fff"/><circle cx="118" cy="75" r="3.5" fill="#fff"/><circle cx="132" cy="75" r="3.5" fill="#fff"/><rect x="30" y="33" width="58" height="8" rx="4" fill="rgba(0,0,0,.18)"/>',
    passport: '<path d="M14 96 C 50 40, 90 100, 120 50 S 176 30, 188 22" fill="none" stroke="rgba(255,255,255,.9)" stroke-width="3" stroke-dasharray="6 7" stroke-linecap="round"/><circle cx="14" cy="96" r="7" fill="#fff"/><circle cx="120" cy="50" r="6" fill="rgba(255,255,255,.7)"/><circle cx="188" cy="22" r="8" fill="none" stroke="#fff" stroke-width="3"/>',
    office: '<rect x="20" y="30" width="92" height="62" rx="8" fill="rgba(255,255,255,.9)"/><path d="M20 38 L66 66 L112 38" fill="none" stroke="rgba(0,0,0,.18)" stroke-width="4"/><rect x="124" y="46" width="58" height="8" rx="4" fill="rgba(255,255,255,.7)"/><rect x="124" y="64" width="40" height="8" rx="4" fill="rgba(255,255,255,.45)"/>',
    maple: '<path d="M100 18 L112 46 L140 40 L122 62 L146 78 L114 80 L112 104 L100 88 L88 104 L86 80 L54 78 L78 62 L60 40 L88 46 Z" fill="rgba(255,255,255,.88)"/>',
    lines: '<rect x="18" y="34" width="120" height="10" rx="5" fill="rgba(255,255,255,.85)"/><rect x="18" y="58" width="90" height="10" rx="5" fill="rgba(255,255,255,.5)"/><circle cx="150" cy="70" r="22" fill="none" stroke="#fff" stroke-width="5"/><path d="M166 86 L186 106" stroke="#fff" stroke-width="6" stroke-linecap="round"/>',
    overheard: '<text x="16" y="88" font-family="Georgia,serif" font-size="96" fill="rgba(255,255,255,.9)">“</text><rect x="80" y="40" width="100" height="8" rx="4" fill="rgba(255,255,255,.7)"/><rect x="80" y="58" width="72" height="8" rx="4" fill="rgba(255,255,255,.45)"/><rect x="80" y="76" width="88" height="8" rx="4" fill="rgba(255,255,255,.3)"/>',
  }[kind] || '';
  return s;
}

// ---------- worlds ----------
async function textme() { return worldPage('textme'); }

const BUILTIN_WORLDS = { textme: { title: 'Text Me', blurb: 'Narak, Maya, Ethan — and one green scarf.' } };
async function worldPage(worldId) {
  const { found } = await snapshot();
  const info = worldInfo(worldId) || BUILTIN_WORLDS[worldId] || { title: worldId };
  const list = episodes(worldId);
  const row = async (ep, i) => {
    const ends = endsOf(ep), f = found[ep.id] || new Set();
    const open = unlocked(ep, list, found);
    const run = await loadRun(ep);
    const status = !open ? 'Locked' : run ? 'In progress' : f.size ? `${[...f].length}/${ends.length} endings` : 'New';
    return h(open ? 'a' : 'div', { class: 'ep-row' + (open ? '' : ' locked'), href: open ? '#/play/' + ep.id : null },
      h('div', { class: 'ep-no' }, String(ep.order || i + 1)),
      h('div', { class: 'grow' }, h('div', { class: 'ep-name' }, ep.title), h('div', { class: 'ep-tag' }, ep.tagline),
        f.size ? h('div', { class: 'ep-ends' }, ends.map(e => h('span', { class: 'end-pip' + (f.has(e.id) ? ' got' : '') + (e.hidden ? ' hid' : ''), title: f.has(e.id) ? e.title : (e.hidden ? 'Hidden ending' : '???') }))) : null),
      h('span', { class: 'ep-status' }, open ? status : h('span', {}, icon('lock'))));
  };
  const seasons = [...new Set(list.map(e => e.season || 1))];
  const blocks = [];
  for (const sn of seasons) {
    const eps = list.filter(e => (e.season || 1) === sn);
    blocks.push(h('h2', { class: 'section-title' }, `Season ${sn}` + (eps[0].seasonTitle ? ` · ${eps[0].seasonTitle}` : '')));
    blocks.push(h('div', { class: 'ep-list' }, await Promise.all(eps.map(ep => row(ep, list.indexOf(ep))))));
  }
  const cast = {};
  for (const ep of list) for (const [id, c] of Object.entries(ep.cast || {})) if (!cast[id] && unlocked(ep, list, found)) cast[id] = c;
  mount(view(),
    h('a', { class: 'back-link', href: '#/home' }, icon('back'), 'Home'),
    h('header', { class: 'world-hero' + (worldId === 'textme' ? ' w-textme' : ''), style: worldId === 'textme' ? null : worldStyle(info) }, art(worldId), h('div', { class: 'kicker light' }, 'World'), h('h1', {}, info.title), h('p', {}, info.blurb || info.tagline || '')),
    ...blocks,
    h('h2', { class: 'section-title' }, 'Cast'),
    h('div', { class: 'cast' }, Object.entries(cast).map(([id, c]) => h('div', { class: 'cast-card' }, h('span', { class: 'av big', style: { background: c.color } }, c.name[0]), h('div', {}, h('b', {}, c.name), h('p', {}, c.bio))))),
    h('p', { class: 'muted sm' }, 'Every reply is a real option — warm, blunt, funny, careful. The story remembers what you chose, not a score.'));
}

async function passport() {
  const { found } = await snapshot();
  const trips = episodes('passport');
  if (!trips.length) return mount(view(), h('p', {}, 'No Passport content found.'));
  const money = (cur, n) => { cur = cur || '€'; return cur.length > 1 ? n + ' ' + cur : cur + n; };
  const deckCards = ep => {   // how many different event cards this trip can draw
    const ids = new Set(Object.values(ep.nodes || {}).filter(n => n.t === 'event').map(n => n.deck));
    return decks().filter(d => ids.has(d.id)).reduce((n, d) => n + (d.cards || []).length, 0);
  };
  const tripCard = async ep => {
    const ends = endsOf(ep), f = found[ep.id] || new Set();
    const run = await loadRun(ep);
    return h('section', { class: 'trip' },
      h('div', { class: 'trip-card' },
        ep.special ? h('div', { class: 'trip-badge' }, ep.special) : null,
        h('div', { class: 'trip-route' }, (ep.stops || []).map(s => s.name).join('  →  ')),
        h('h2', {}, ep.title), h('p', { class: 'muted' }, ep.tagline),
        h('div', { class: 'trip-res' }, h('span', {}, 'Start with ' + money(ep.currency, ep.resources.budget)), h('span', {}, 'Energy ' + ep.resources.energy + '/5'), deckCards(ep) ? h('span', {}, deckCards(ep) + ' event cards') : null),
        h('div', { class: 'row gap wrap' },
          run ? h('a', { class: 'btn primary', href: '#/play/' + ep.id }, 'Continue trip') : null,
          h('a', { class: 'btn ' + (run ? 'ghost' : 'primary'), href: '#/play/' + ep.id + '/fresh' }, run ? 'Start a new trip' : 'Start the trip'))),
      h('h3', { class: 'section-title' }, `Endings · ${f.size}/${ends.length}`),
      h('div', { class: 'endings' }, ends.map(e => h('div', { class: 'end-item' + (f.has(e.id) ? ' got' : '') },
        h('b', {}, f.has(e.id) ? e.title : e.hidden ? 'Hidden ending' : '???'), h('span', {}, f.has(e.id) ? e.text : 'Not found yet')))));
  };
  mount(view(),
    h('a', { class: 'back-link', href: '#/home' }, icon('back'), 'Home'),
    h('header', { class: 'world-hero w-passport' }, art('passport'), h('div', { class: 'kicker light' }, 'World'), h('h1', {}, 'Passport'), h('p', {}, 'Europe on a budget, in American English. Every trip draws different events.')),
    ...(await Promise.all(trips.map(tripCard))));
}

async function overheard(arg) {
  const items = overheardItems();
  const { pstates } = await snapshot();
  const st = await overheardState(items);
  if (arg) {
    const item = items.find(i => i.id === arg);
    if (!item) { location.hash = '#/overheard'; return; }
    const stage = h('div', {});
    mount(view(), h('a', { class: 'back-link', href: '#/overheard' }, icon('back'), 'Overheard'), stage);
    const unl = items.slice(0, st.unlocked);
    const nextItem = unl.find(i => !st.played.has(i.id) && i.id !== item.id);
    playOverheard(stage, { item, phrases: getPhrases(), states: pstates, onDone: () => { location.hash = '#/overheard'; }, onNext: nextItem ? () => { location.hash = '#/overheard/' + nextItem.id; } : null });
    return;
  }
  const unl = items.slice(0, st.unlocked).reverse();
  mount(view(),
    h('a', { class: 'back-link', href: '#/home' }, icon('back'), 'Home'),
    h('header', { class: 'world-hero w-overheard' }, art('overheard'), h('div', { class: 'kicker light' }, 'World'), h('h1', {}, 'Overheard'), h('p', {}, 'A line caught out of context. Three guesses. A new one every day — no streaks, nothing expires.')),
    h('a', { class: 'today', href: '#/overheard/' + st.today.id }, h('div', { class: 'cont-kicker' }, st.played.has(st.today.id) ? 'Today · played' : 'Today'), h('div', { class: 'oh-preview' }, '“' + st.today.line + '”')),
    h('h2', { class: 'section-title' }, `Archive · ${st.solved.size} solved`),
    h('div', { class: 'oh-archive' }, unl.map(it => h('a', { class: 'oh-tile' + (st.solved.has(it.id) ? ' solved' : st.played.has(it.id) ? ' played' : ''), href: '#/overheard/' + it.id }, '“' + it.line + '”'))),
    st.unlocked < items.length ? h('p', { class: 'muted sm' }, `${items.length - st.unlocked} more lines unlock one per day.`) : null);
}

async function phrasebook() {
  const { evs, pstates } = await snapshot();
  const s = await data.getSettings();
  help.setMode(s.assist);
  const { saved, review } = deriveHelp(evs);
  await help.refresh(evs);
  const y = window.scrollY;
  phrasebookPage(view(), { phrases: getPhrases(), states: pstates, where: phraseWhere(), saved, review, onChange: async () => { await phrasebook(); window.scrollTo(0, y); } });
}
/** Where each phrase can actually be met, read from the content itself. */
function phraseWhere() {
  const out = {}, phr = getPhrases();
  const mark = (ids, w) => { for (const id of ids || []) if (!out[id]) out[id] = w; };
  const glOf = o => (o.gl || []).map(g => g[1]);
  const fromNodes = (nodes, w) => { for (const n of Object.values(nodes || {})) {
    mark(n.x, w); mark(glOf(n), w); for (const o of n.opts || []) mark(glOf(o), w); if (n.slot) mark(n.slot.any || Object.values(phr).filter(p => p.fn === n.slot.fn).map(p => p.id), w);
    for (const o of n.opts || []) { mark(o.x, w); if (o.slot) mark(o.slot.any || Object.values(phr).filter(p => p.fn === o.slot.fn).map(p => p.id), w); }
  } };
  const W = { textme: 'Text Me', passport: 'Passport' };
  for (const ep of episodes()) fromNodes(ep.nodes, W[ep.world] || ep.world);
  for (const d of decks()) for (const c of d.cards) fromNodes(c.nodes, 'Passport');
  for (const it of overheardItems()) mark(it.x, 'Overheard');
  return out;
}

async function me() {
  const { evs, pstates, xp, lvl, found } = await snapshot();
  const counts = Object.fromEntries([...episodes()].map(e => [e.id, endsOf(e).length]));
  const ach = achievements(evs, pstates, counts, isCore);
  const totalEnds = Object.values(counts).reduce((a, b) => a + b, 0);
  const foundEnds = Object.values(found).reduce((a, s) => a + s.size, 0);
  const own = evs.filter(e => e.type === 'choice' && e.data && e.data.own).length;
  mount(view(),
    h('header', { class: 'page-head' }, h('div', { class: 'kicker' }, 'Narak'), h('h1', {}, lvl.title),
      h('div', { class: 'xp' }, h('div', { class: 'xp-top' }, h('b', {}, 'Level ' + lvl.level), h('span', {}, `${xp} XP`)), h('div', { class: 'xp-bar' }, h('i', { style: { width: Math.round(100 * lvl.into / lvl.span) + '%' } }))),
      h('p', { class: 'muted sm' }, 'Easy, Normal and Challenge earn exactly the same XP. Play the way tonight feels.')),
    h('div', { class: 'stat-row' },
      h('div', {}, h('b', {}, `${foundEnds}/${totalEnds}`), h('span', {}, 'endings found')),
      h('div', {}, h('b', {}, Object.entries(pstates).filter(([id, s]) => isCore(id) && s.level >= 1).length), h('span', {}, 'phrases collected')),
      h('div', {}, h('b', {}, own), h('span', {}, 'replies in your own words'))),
    h('h2', { class: 'section-title' }, 'Achievements'),
    h('div', { class: 'ach' }, ach.map(a => h('div', { class: 'ach-item' + (a.got ? ' got' : '') }, h('span', { class: 'ach-ico' }, a.got ? '★' : '☆'), h('div', {}, h('b', {}, a.name), h('span', {}, a.desc))))));
}

async function play(id, mode) {
  const pack = episode(id);
  if (!pack) { location.hash = '#/home'; return; }
  const stage = h('div', { class: 'play-stage' });
  mount(view(), stage);
  await runEpisode(stage, { pack, fresh: mode === 'fresh', onExit: () => { location.hash = pack.world === 'passport' ? '#/passport' : pack.world === 'textme' ? '#/textme' : '#/world/' + pack.world; } });
}

// ---------- settings ----------
async function settings() {
  const s = await data.getSettings();
  const save = async patch => { await data.saveSettings(patch); toast('Saved'); };
  const seg = (key, opts) => h('div', { class: 'seg' }, opts.map(([v, l, d]) => h('label', { class: 'seg-opt' },
    h('input', { type: 'radio', name: key, value: v, checked: s[key] === v ? true : null, onchange: () => save({ [key]: v }) }),
    h('span', {}, h('b', {}, l), d ? h('small', {}, d) : null))));
  mount(view(),
    h('header', { class: 'page-head' }, h('div', { class: 'kicker' }, 'Settings'), h('h1', {}, 'How you like to play')),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, 'Difficulty'),
      seg('difficulty', [['easy', 'Easy', 'Clear options, tone labels'], ['normal', 'Normal', 'Natural options, no labels'], ['challenge', 'Challenge', 'Write your own reply first']]),
      h('p', { class: 'muted sm' }, 'All three play the full story and earn the same XP. You can also switch any time from the pill at the top of an episode.')),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, 'Language help'),
      seg('assist', Object.entries(help.ASSIST).map(([k, v]) => [k, v.label, v.desc])),
      h('p', { class: 'muted sm' }, 'All explanations and translations are built into the stories and work offline. Looking something up never costs XP.')),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, 'Story mode'),
      seg('mode', [['binge', 'Binge Mode', 'Keep reading — waits are skipped'], ['realtime', 'Real-Time Mode', 'Messages arrive on real time']])),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, 'Text speed'),
      seg('speed', [['relaxed', 'Relaxed'], ['normal', 'Normal'], ['fast', 'Fast'], ['instant', 'Instant']]),
      h('p', { class: 'muted sm' }, 'Tap the conversation to skip ahead at any time.')),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, 'Expression chips'),
      seg('chips', [['true', 'Show', 'Small ✦ chips under messages with useful expressions'], ['false', 'Hide', 'Pure story']])),
    h('a', { class: 'card link-card', href: '#/data' }, h('div', {}, h('b', {}, 'Data & content'), h('div', { class: 'muted sm' }, 'Backup, restore, content packs · 数据与内容')), icon('back')),
    h('p', { class: 'muted sm center' }, `Unmute v${APP_VERSION} · no microphone, no recordings, no paid APIs`));
  // radio values for booleans
  view().querySelectorAll('input[name=chips]').forEach(i => { i.checked = String(s.chips !== false) === i.value; i.onchange = () => save({ chips: i.value === 'true' }); });
}

// ---------- data & content ----------
async function dataPage() {
  const snaps = await listSnapshots();
  const est = await storageEstimate();
  const persisted = navigator.storage && navigator.storage.persisted ? await navigator.storage.persisted().catch(() => false) : false;
  const lastBackup = await db.getKV('lastBackup', 0);
  const legacyRec = await db.all('recordings');
  const fileIn = h('input', { type: 'file', accept: 'application/json,.json', class: 'hidden', id: 'backup-file', onchange: e => importBackupFile(e.target.files[0]) });
  const packIn = h('input', { type: 'file', accept: 'application/json,.json', multiple: true, class: 'hidden', onchange: async e => { for (const f of e.target.files) await importPackText(await f.text()); } });
  const paste = h('textarea', { class: 'input mono', rows: 4, placeholder: '粘贴内容包 JSON · paste a content pack' });
  const allPacks = await loadPacks();
  mount(view(),
    h('a', { class: 'back-link', href: '#/settings' }, icon('back'), 'Settings'),
    h('header', { class: 'page-head' }, h('h1', {}, '数据与内容'), h('p', { class: 'muted' }, '游戏进度只保存在这台设备的浏览器里。定期导出备份，换设备或更新网页都不会丢。')),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, '导出备份'),
      h('div', { class: 'row gap wrap' },
        h('button', { class: 'btn primary', onclick: async () => { try { const n = await downloadBackup({ withRecordings: true }); if (n) toast('已导出 ' + n); } catch (_) { toast('这里不能下载文件，请用“复制备份内容”'); } } }, '导出备份文件'),
        h('button', { class: 'btn ghost', onclick: async () => { try { await navigator.clipboard.writeText(JSON.stringify(await buildBackup({ withRecordings: false }))); await db.setKV('lastBackup', Date.now()); toast('已复制，可粘贴保存为 .json 文件'); } catch (_) { toast('复制失败'); } } }, '复制备份内容')),
      h('p', { class: 'muted sm' }, lastBackup ? '上次导出：' + fmtDate(lastBackup) : '还没有导出过。iPhone / iPad 上可通过分享菜单存到“文件”或 iCloud Drive。')),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, '导入备份'),
      h('p', { class: 'muted sm' }, '支持 v1 和 v2 的备份。导入前完整校验并预览；“合并”保留两边每一条记录并去重，游戏进度按更新时间取较新的；“恢复”回到备份时的状态。导入前自动快照。'),
      h('div', { class: 'row gap wrap' }, h('button', { class: 'btn ghost', onclick: () => fileIn.click() }, '选择备份文件'),
        h('button', { class: 'btn ghost', onclick: async () => { const t = h('textarea', { class: 'input mono', rows: 6, placeholder: '粘贴备份 JSON' }); if (await modal({ title: '粘贴备份内容', body: t, buttons: [{ label: '取消', value: false }, { label: '下一步', value: true, primary: true }] })) importBackupText(t.value); } }, '粘贴备份内容')), fileIn),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, '自动快照'),
      snaps.length ? h('div', { class: 'list' }, snaps.map(sn => h('div', { class: 'list-item' },
        h('div', {}, h('b', {}, fmtDate(sn.createdAt)), h('div', { class: 'muted sm' }, `${sn.label} · ${sn.events} 条记录`)),
        h('button', { class: 'btn ghost sm', onclick: async () => {
          if (await modal({ title: '恢复到这份快照？', body: '当前数据会先自动保存一份快照。', buttons: [{ label: '取消', value: false }, { label: '恢复', value: true, primary: true }] })) {
            try { await restoreSnapshot(sn.id); toast('已恢复'); } catch (e) { modal({ title: '恢复失败，数据没有改变', body: String(e.message || e) }); }
            dataPage();
          } } }, '恢复')))) : h('p', { class: 'muted' }, '每完成一集会自动保存一份快照（保留最近 7 份）。')),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, '内容包'),
      h('div', { class: 'list' }, allPacks.map(p => h('div', { class: 'list-item' },
        h('div', {}, h('b', {}, p.title), h('div', { class: 'muted sm' }, `${p.type} · v${p.version}${p.rev ? '.' + p.rev : ''} · ${p._source === 'user' ? '我导入的' : '内置'}${['reflex', 'intent', 'scene', 'ear'].includes(p.type) ? ' · v1 旧版，2.0 不使用' : ''}`)),
        p._source === 'user' ? h('button', { class: 'icon-btn', 'aria-label': '移除', onclick: async () => { await removeUserPack(p.id); toast('已移除，进度保留'); dataPage(); } }, icon('trash')) : null))),
      h('div', { class: 'row gap wrap' }, h('button', { class: 'btn ghost', onclick: () => packIn.click() }, '导入内容包文件'), packIn),
      paste, h('button', { class: 'btn ghost sm', onclick: () => importPackText(paste.value) }, '校验并导入粘贴的内容'),
      h('p', { class: 'muted sm' }, '新剧集、事件卡、表达和 Overheard 都可以用 JSON 内容包导入，不需要改代码。格式见 README。')),
    legacyRec.length ? h('section', { class: 'card' }, h('h2', { class: 'section-title' }, 'v1 旧版录音'),
      h('p', { class: 'muted sm' }, `这台设备上还保存着 ${legacyRec.length} 段 v1 的声音日记录音。2.0 不再使用录音，它们只是被原样保留。`),
      h('button', { class: 'btn danger sm', onclick: async () => {
        if (await modal({ title: `删除 ${legacyRec.length} 段旧版录音？`, body: '删除后无法恢复（除非你有包含录音的旧备份）。游戏进度不受影响。', buttons: [{ label: '取消', value: false }, { label: '删除', value: true, danger: true }] })) { await db.clear('recordings'); toast('已删除'); dataPage(); }
      } }, '删除旧版录音')) : null,
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, '存储'),
      h('p', { class: 'muted sm' }, `${persisted ? '已获得持久存储。' : '浏览器尚未授予持久存储，请定期导出备份。'}${est ? ` 已使用约 ${(est.usage / 1048576).toFixed(1)} MB。` : ''}`),
      h('button', { class: 'btn danger sm', onclick: clearAll }, '清空这台设备上的全部数据')));
}

async function importBackupFile(file) { if (file) return importBackupText(await file.text()); }
async function importBackupText(text) {
  const pv = await previewImport(text);
  if (!pv.ok) return modal({ title: '无法导入', body: h('ul', {}, pv.errors.map(e => h('li', {}, e))) });
  const s = pv.summary;
  const v = await modal({ title: '导入预览', body: h('div', { class: 'stack' },
    h('p', { class: 'muted sm' }, '文件已完整校验通过。'),
    (pv.warnings || []).map(w => h('p', { class: 'note' }, w)),
    h('ul', {}, h('li', {}, `记录 ${s.events} 条：新 ${s.newEvents} 条，重复 ${s.duplicateEvents} 条（自动去重）。这台设备现有 ${s.localEvents} 条。`),
      h('li', {}, `自定义内容包 ${s.packs} 个`))),
    buttons: [{ label: '取消', value: null }, { label: '恢复（覆盖）', value: 'replace', danger: true }, { label: '合并', value: 'merge', primary: true }] });
  if (!v) return;
  if (v === 'replace' && !(await modal({ title: '确定覆盖？', body: `这台设备上的 ${s.localEvents} 条记录和游戏进度会被替换为备份里的内容（导入前自动快照）。`, buttons: [{ label: '取消', value: false }, { label: '覆盖', value: true, danger: true }] }))) return;
  try { const r = await applyImport(pv.data, v); await loadPacks(true); toast(`完成：新增 ${r.added} 条，跳过重复 ${r.duplicates} 条`); }
  catch (e) { return modal({ title: '导入失败，数据没有改变', body: String(e.message || e) }); }
  dataPage();
}
async function importPackText(text) {
  if (!text || !text.trim()) return toast('内容为空');
  const res = parsePacks(text);
  if (!res.ok) return modal({ title: '内容包格式有误', body: h('ul', { class: 'errors' }, res.errors.slice(0, 12).map(e => h('li', {}, e))) });
  const desc = res.packs.map(describePack);
  if (!(await modal({ title: '导入内容包', body: h('ul', {}, desc.map(d => h('li', {}, `${d.title}（${d.type} · v${d.version}${d.rev ? '.' + d.rev : ''} · ${d.size}）· ${d.replaces}`))), buttons: [{ label: '取消', value: false }, { label: '导入', value: true, primary: true }] }))) return;
  await saveUserPacks(res.packs);
  toast('已导入');
  dataPage();
}
async function clearAll() {
  const v = await modal({ title: '清空全部数据？', body: '游戏进度、记录和导入的内容包都会被删除。建议先导出备份。', buttons: [{ label: '取消', value: false }, { label: '先导出备份', value: 'backup' }, { label: '清空', value: true, danger: true }] });
  if (v === 'backup') return downloadBackup({ withRecordings: true });
  if (!v) return;
  if (!(await modal({ title: '再确认一次', body: '清空后无法撤销（除非你有备份文件）。', buttons: [{ label: '取消', value: false }, { label: '确认清空', value: true, danger: true }] }))) return;
  await db.clearAll(); data.invalidate(); await loadPacks(true);
  toast('已清空'); location.hash = '#/home';
}

boot();
