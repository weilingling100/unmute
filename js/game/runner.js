// Unmute 2.0 · episode runner: pacing, saving, choices, free text, subtext reads, waits and endings.
import { h, icon, mount, modal, toast } from '../ui.js';
import { db } from '../db.js';
import * as data from '../data.js';
import { decks as getDecks, phrases as getPhrases, episodes, worldInfo } from '../content.js';
import { settle, advance, choose, finish, newRun, fillText, rankOptions, phrasesUsed, relog } from './engine.js';
import { derivePhrasebook, pickSlotPhrase, pickAlt as pickAltFor } from './progress.js';
import { generation, isCurrent, track } from '../lifecycle.js';
import { chatRenderer } from './chat.js';
import { journeyRenderer } from './journey.js';
import { saveSnapshot } from '../backup.js';
import * as help from './help.js';

const SPEED = { relaxed: 1.4, normal: 1, fast: 0.45, instant: 0 };
let rerender = null;
const DIFFS = { easy: 'Easy', normal: 'Normal', challenge: 'Challenge' };

/** World flags = final flags of the other completed episodes in this world, in story order. */
export async function worldFlags(pack) {
  const out = {};
  for (const ep of episodes(pack.world)) {
    if (ep.id === pack.id) continue;
    const f = await db.getKV('final:' + ep.id);
    if (f && f.flags) Object.assign(out, f.flags);
    if (f && f.ending) out['end_' + ep.id] = f.ending;   // gates can read how an earlier episode ended
  }
  return out;
}

export async function loadRun(pack) {
  const saved = await db.getKV('run:' + pack.id);
  if (saved && !saved.done && saved.v === pack.version) return saved;
  return null;
}

export async function runEpisode(el, { pack, fresh = false, onExit }) {
  const gen = generation();
  const settings = await data.getSettings();
  const decks = getDecks();
  const phrases = getPhrases();
  const evs0 = await data.events();
  let pstates = derivePhrasebook(evs0);
  help.setMode(settings.assist);
  await help.refresh(evs0);
  let st = fresh ? null : await loadRun(pack);
  const resumed = !!st;
  if (st) relog(pack, decks, st, { phrases });   // content revisions reach saved runs
  if (!st) {
    st = newRun(pack, { worldFlags: await worldFlags(pack) });
    await data.log('episode-start', pack.id, { diff: settings.difficulty });
  }
  const pick = slot => pickSlotPhrase(slot, pstates, phrases, help.reviewSet());
  // Echo: which relation a line belongs to, and which wording to show
  const cast = pack.cast || {};
  const relOf = node => { const who = node.t === 'msg' ? node.from : node.th; return (cast[who] && cast[who].rel) || pack.rel || 'other'; };
  const ctxOf = node => `${pack.world}/${relOf(node)}`;
  const recentIds = (() => {   // phrases met in the episode played just before this one
    const starts = evs0.filter(e => e.type === 'episode-start' && e.itemId && e.itemId !== pack.id).sort((a, b) => b.ts - a.ts);
    const prev = starts[0] && starts[0].itemId;
    return new Set(prev ? evs0.filter(e => e.type === 'expr' && e.data && e.data.ep === prev).flatMap(e => [...(e.data.ids || []), ...(e.data.gl || [])]) : []);
  })();
  const usedHere = () => new Set(st.log.flatMap(e => [...(e.x || []), ...(e.gl || []).map(g => g[1])]));
  const pickAlt = (cands, node) => pickAltFor(cands, { ctx: ctxOf(node), regs: node.t === 'msg' && cast[node.from] ? cast[node.from].reg || null : null, phrases, states: pstates, review: help.reviewSet(), usedHere: usedHere(), recent: recentIds });
  const ui = pack.ui || (worldInfo(pack.world) || {}).ui || (pack.world === 'passport' ? 'journey' : 'chat');
  const R = ui === 'chat' ? chatRenderer(el, pack) : journeyRenderer(el, pack, { label: (worldInfo(pack.world) || {}).title || 'Passport' });
  let fast = false;

  R.onBack(() => { onExit && onExit(); });
  R.onTapAhead(() => { fast = true; });
  R.setDiff(settings.difficulty, async d => {
    settings.difficulty = d;
    if (rerender) rerender();   // the reply panel on screen switches immediately
    await data.saveSettings({ difficulty: d });
    toast(DIFFS[d] + ' — same story, same rewards');
  });
  R.onPhrase(id => help.openCard(id, { state: pstates[id], where: pack.title }));
  R.setChips(settings.chips !== false, id => (phrases[id] ? phrases[id].text : id));

  // replay the log instantly
  for (const entry of st.log) R.add(entry, { animate: false, st });
  let shown = st.log.length;
  const flush = () => { while (shown < st.log.length) R.add(st.log[shown++], { animate: true, st }); };
  R.update(st);

  const save = async () => { st.updatedAt = Date.now(); await db.setKV('run:' + pack.id, st); };
  const sleep = ms => new Promise(res => {
    if (fast || ms <= 0) return res();
    const t = setTimeout(res, ms);
    const un = track(() => { clearTimeout(t); res(); });
    setTimeout(un, ms + 5);
  }).then(() => help.idle());   // the story waits while a phrase card is open
  const where = () => `${pack.title}`;
  const glIds = gl => [...new Set((gl || []).map(g => g[1]).filter(id => phrases[id]))];
  const logExpr = async (ids, level, gl = [], node = null) => { ids = ids || []; if (ids.length || gl.length) await data.log('expr', null, { ids, gl, level, ep: pack.id, where: where(), ctx: node ? ctxOf(node) : pack.world }); };

  if (resumed && st.log.length) R.note('Picking up where you left off.');
  if (help.getMode() === 'tap' && !(await db.getKV('game:hint-tap'))) {
    R.note('Tip: tap an underlined phrase for a quick explanation, or tap a message to see it in Chinese.');
    await db.setKV('game:hint-tap', { updatedAt: Date.now() });
  }

  while (isCurrent(gen)) {
    const n = settle(pack, decks, st);
    if (!n) break;
    flush();            // event cards drawn while settling
    R.update(st);

    if (n.t === 'msg' || n.t === 'say' || n.t === 'scene') {
      const { text, x, tr, gl, a } = fillText(st, st.node, n, { pick, phrases, pickAlt });
      if (n.t === 'msg') {
        const stopTyping = R.typing(n.from, n.th);
        await sleep(Math.min(1700, 450 + text.length * 20) * SPEED[settings.speed || 'normal']);
        stopTyping();
      } else {
        await sleep((n.t === 'scene' ? 900 : 350) * SPEED[settings.speed || 'normal']);
      }
      if (!isCurrent(gen)) return;
      advance(pack, decks, st, { text, x, tr, gl, a });
      flush();
      await logExpr(x, 1, glIds(gl), n);
      await save();
      continue;
    }

    fast = false;

    if (n.t === 'choice') {
      const opts = n.opts.map((o, i) => ({ ...o, ...fillText(st, st.node + '#' + i, o, { pick, phrases, pickAlt: c => pickAlt(c, n) }) }));
      const res = await composeChoice(R, n, opts, settings, gen);
      if (!res || !isCurrent(gen)) return;
      const nodeId = st.node;
      const o = choose(pack, decks, st, res.idx, { own: res.own, text: opts[res.idx].text, x: opts[res.idx].x, tr: opts[res.idx].tr, gl: opts[res.idx].gl });
      flush();
      await data.log('choice', pack.id, { node: nodeId, opt: res.idx, own: !!res.own, diff: settings.difficulty, tone: o.tone || null });
      await logExpr(opts[res.idx].x, 3, res.own ? [] : glIds(opts[res.idx].gl), n);
      if (res.own) await logExpr(phrasesUsed(res.own, Object.values(phrases).filter(p => !p.lex)), 4, [], n);
      const evs = await data.events();
      pstates = derivePhrasebook(evs);
      await help.refresh(evs);
      await save();
      continue;
    }

    if (n.t === 'read') {
      const pickIdx = await composeRead(R, n, gen);
      if (pickIdx === null || !isCurrent(gen)) return;
      const nodeId = st.node;
      // the lines you just interpreted count as "understood"
      const recent = st.log.slice(-6).flatMap(e => e.x || []);
      const recentGl = st.log.slice(-6).flatMap(e => glIds(e.gl));
      advance(pack, decks, st, { pick: pickIdx });
      flush();
      await data.log('read', pack.id, { node: nodeId, pick: pickIdx, fit: n.opts[pickIdx].fit });
      await logExpr([...new Set(recent)], 2, [...new Set(recentGl)], n.th ? { t: 'say', th: n.th } : null);
      await save();
      continue;
    }

    if (n.t === 'wait') {
      if (settings.mode === 'realtime') {
        if (!st.waitUntil) { st.waitUntil = Date.now() + n.hours * 3600e3; await save(); }
        if (Date.now() < st.waitUntil) {
          const go = await composeWait(R, n, st, settings, gen);
          if (!go || !isCurrent(gen)) return;
        }
      } else {
        await sleep(500);
      }
      advance(pack, decks, st);
      flush();
      await save();
      continue;
    }

    if (n.t === 'end') {
      finish(st, n);
      await save();
      await db.setKV('final:' + pack.id, { flags: st.flags, ending: st.node, updatedAt: Date.now() });
      await data.log('ending', pack.id, { ending: st.node, title: n.title, hidden: !!n.hidden, diff: settings.difficulty });
      R.update(st);
      R.ending(n, endActions(pack, onExit), takesRecap(pack, st));
      saveSnapshot('一集结束后自动快照').catch(() => {});
      return;
    }
  }

  // 2.5 · Between the Lines: how you took each key line, and what was meant — shown only when the story is over
  function takesRecap(p, st) {
    return st.log.filter(e => e.k === 'me' && e.n && p.nodes[e.n] && p.nodes[e.n].take).map(e => {
      const t = p.nodes[e.n], o = t.opts[e.picked] || {};
      return { said: t.said || '', saidTr: t.saidTr || '', took: o.text || e.text, tookTr: o.tr || '', meant: t.meant || '', meantTr: t.meantZh || '', hit: !!o.hit };
    });
  }

  function endActions(p, exit) {
    const list = episodes(p.world);
    const i = list.findIndex(e => e.id === p.id);
    const nextEp = p.world !== 'passport' ? list[i + 1] : null;
    return [
      nextEp ? { label: `Next: ${nextEp.title}`, primary: true, go: '#/play/' + nextEp.id } : null,
      { label: p.world === 'passport' ? 'New trip (new events)' : 'Replay — try another path', go: '#/play/' + p.id + '/fresh', primary: !nextEp },
      { label: 'Back', go: p.world === 'passport' ? '#/passport' : p.world === 'textme' ? '#/textme' : '#/world/' + p.world },
    ].filter(Boolean);
  }
}

// ---------- composer: choices ----------
function composeChoice(R, n, opts, settings, gen) {
  return new Promise(resolve => {
    const canWrite = n.free !== false && !n.take;
    const untrack = track(() => { rerender = null; resolve(null); });
    const done = v => { rerender = null; untrack(); resolve(v); };
    let diff = settings.difficulty || 'normal';

    const zhOn = help.getMode() !== 'english';
    const optList = () => h('div', { class: 'opts' }, opts.map((o, i) => h('button', { class: 'opt', onclick: () => done({ idx: i }) },
      diff === 'easy' && o.tone ? h('span', { class: 'opt-tone' }, o.tone) : null,
      h('span', { class: 'opt-text' }, help.lineNodes(o.text, o.gl, { where: n.prompt || '' })),
      o.note ? h('span', { class: 'opt-note' }, o.note) : null,
      help.trLine(o.tr),
      zhOn && diff === 'easy' && o.zh ? h('span', { class: 'opt-zh' }, o.zh) : null)));

    const writeBox = () => {
      const ta = h('textarea', { class: 'reply-input', rows: 2, placeholder: 'Reply in your own words… (keyboard dictation works too)', autocapitalize: 'sentences', enterkeyhint: 'send' });
      const send = h('button', { class: 'send', 'aria-label': 'Send', onclick: () => submit() }, icon('send'));
      const submit = () => {
        const text = ta.value.trim();
        if (!text) return ta.focus();
        const ranked = rankOptions(text, opts);
        R.composer(h('div', { class: 'match' },
          h('div', { class: 'your-line' }, h('span', { class: 'lbl' }, 'You wrote'), h('p', {}, text)),
          h('div', { class: 'lbl' }, 'Which reply is closest to what you meant?'),
          h('div', { class: 'muted sm' }, ranked[0].score > 0 ? 'Keyword match only — it suggests, you decide. The story reacts to the one you pick.' : 'No keyword overlap found — you decide which reply fits best. The story reacts to the one you pick.'),
          h('div', { class: 'opts' }, ranked.map((r, k) => h('button', { class: 'opt' + (k === 0 && r.score > 0 ? ' suggest' : ''), onclick: () => done({ idx: r.idx, own: text }) },
            k === 0 && r.score > 0 ? h('span', { class: 'opt-tone' }, 'closest match') : null,
            h('span', { class: 'opt-text' }, opts[r.idx].text)))),
          h('button', { class: 'link', onclick: () => render(true) }, 'Edit my reply')));
      };
      ta.addEventListener('keydown', e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); submit(); } });
      setTimeout(() => ta.focus({ preventScroll: true }), 50);
      return h('div', { class: 'write' }, ta, send);
    };

    const render = (writing) => {
      if (!isCurrent(gen)) return;
      diff = settings.difficulty || 'normal';
      if (writing === undefined) writing = diff === 'challenge' && canWrite;
      R.composer(h('div', { class: 'choice' + (n.take ? ' take' : '') },
        n.take ? h('div', { class: 'take-q' }, h('span', { class: 'think' }, 'How do you take it?'), n.said ? h('p', { class: 'said' }, '“' + n.said + '”') : null) : null,
        n.take ? null : h('div', { class: 'prompt' }, h('span', {}, n.prompt || 'Your reply')),
        writing ? writeBox() : optList(),
        canWrite ? h('button', { class: 'link', onclick: () => render(!writing) }, writing ? 'Show reply options' : 'Write my own reply') : null));
    };
    rerender = () => render();
    render();
  });
}

// ---------- composer: subtext reads (several reasonable answers) ----------
function composeRead(R, n, gen) {
  return new Promise(resolve => {
    const untrack = track(() => resolve(null));
    const FIT = { likely: 'Most likely', possible: 'Possible', unlikely: 'Less likely' };
    R.composer(h('div', { class: 'read' },
      h('div', { class: 'read-q' }, h('span', { class: 'think' }, 'Read between the lines'), h('p', {}, n.q)),
      h('div', { class: 'opts' }, n.opts.map((o, i) => h('button', { class: 'opt', onclick: () => reveal(i) }, h('span', { class: 'opt-text' }, o.text))))));
    function reveal(pickIdx) {
      if (!isCurrent(gen)) return;
      R.composer(h('div', { class: 'read' },
        h('div', { class: 'read-q' }, h('span', { class: 'think' }, 'There\'s rarely just one answer'), h('p', {}, n.q)),
        h('ul', { class: 'readings' }, n.opts.map((o, i) => h('li', { class: 'fit-' + o.fit + (i === pickIdx ? ' mine' : '') },
          h('div', { class: 'reading-top' }, h('span', { class: 'fit' }, FIT[o.fit]), i === pickIdx ? h('span', { class: 'mine-tag' }, 'your read') : null),
          h('b', {}, o.text), h('span', {}, o.why)))),
        n.zh && help.getMode() !== 'english' ? h('details', { class: 'zh', open: help.getMode() === 'full' ? true : null }, h('summary', {}, '中文提示'), h('p', {}, n.zh)) : null,
        h('button', { class: 'btn primary', onclick: () => { untrack(); resolve(pickIdx); } }, 'Continue')));
    }
  });
}

// ---------- composer: real-time waits ----------
function composeWait(R, n, st, settings, gen) {
  return new Promise(resolve => {
    const untrack = track(() => resolve(false));
    const left = () => Math.max(0, st.waitUntil - Date.now());
    const fmt = ms => ms > 3600e3 ? `${Math.round(ms / 3600e3)} h` : `${Math.max(1, Math.round(ms / 60e3))} min`;
    const lbl = h('p', {}, `${n.label}. Real-Time Mode: the next message arrives in about ${fmt(left())}.`);
    const timer = setInterval(() => {
      if (!isCurrent(gen)) return clearInterval(timer);
      if (left() <= 0) { clearInterval(timer); untrack(); resolve(true); } else lbl.textContent = `${n.label}. Real-Time Mode: the next message arrives in about ${fmt(left())}.`;
    }, 15000);
    track(() => clearInterval(timer));
    R.composer(h('div', { class: 'waiting' }, lbl,
      h('div', { class: 'row gap wrap' },
        h('button', { class: 'btn primary', onclick: async () => { clearInterval(timer); await data.saveSettings({ mode: 'binge' }); settings.mode = 'binge'; untrack(); resolve(true); } }, 'Switch to Binge Mode & continue'),
        h('button', { class: 'btn ghost', 'data-go': '#/home' }, 'Come back later'))));
  });
}
