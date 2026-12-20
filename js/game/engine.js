// Unmute 2.0 · story engine (pure: no DOM, testable in Node)
// A run walks an episode's node graph. Visual nodes (msg, say, scene, choice, read, wait, end)
// stop the walk; logic nodes (gate, event, ret) are resolved automatically.

export const VISUAL = new Set(['msg', 'say', 'scene', 'choice', 'read', 'wait', 'end']);

// ---------- deterministic randomness (resume-safe) ----------
export function rng(seed) {
  let a = seed >>> 0;
  return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
}
export function hashStr(s) { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }

// ---------- conditions ----------
// cond: array of strings, all must hold: "flag", "!flag", "flag=value", "budget<40", "energy<=1", ">", ">="
export function condTrue(cond, flags = {}, res = {}) {
  return (cond || []).every(c => {
    let m;
    if ((m = c.match(/^(\w+)\s*(<=|>=|<|>)\s*(-?\d+)$/))) {
      const v = Number(m[1] in res ? res[m[1]] : flags[m[1]] || 0), n = Number(m[3]);
      return m[2] === '<' ? v < n : m[2] === '<=' ? v <= n : m[2] === '>' ? v > n : v >= n;
    }
    if ((m = c.match(/^!([\w.-]+)$/))) return !flags[m[1]];
    if ((m = c.match(/^([\w.-]+)=(.+)$/))) return m[2].split('|').includes(String(flags[m[1]]));
    return !!flags[c];
  });
}

// ---------- runs ----------
export function newRun(pack, { worldFlags = {}, seed = Date.now() } = {}) {
  return {
    ep: pack.id, v: pack.version, rev: pack.rev || 0, node: pack.start, flags: {}, world: { ...worldFlags },
    res: { ...(pack.resources || {}) }, log: [], stack: [], used: [], slots: {}, alts: {},
    seed: seed >>> 0, stop: null, ending: null, startedAt: Date.now(), updatedAt: Date.now(), waitUntil: null,
  };
}

const allFlags = st => ({ ...st.world, ...st.flags });

export function nodeById(pack, decks, id) {
  if (id && id.startsWith('card:')) {
    const [, cardId, ...rest] = id.split(':');
    const card = findCard(decks, cardId);
    return card ? card.nodes[rest.join(':')] : null;
  }
  return pack.nodes[id] || null;
}
function findCard(decks, cardId) {
  for (const d of decks || []) for (const c of d.cards || []) if (c.id === cardId) return c;
  return null;
}
function qualify(st, next) {
  // inside an event card, plain ids refer to the card's own nodes
  if (!next) return next;
  if (st.node && st.node.startsWith('card:') && !next.startsWith('card:')) {
    const cardId = st.node.split(':')[1];
    return `card:${cardId}:${next}`;
  }
  return next;
}

/** Resolve logic nodes until a visual node is reached. Returns the current visual node (or null). */
export function settle(pack, decks, st, maxHops = 200) {
  for (let hop = 0; hop < maxHops; hop++) {
    const n = nodeById(pack, decks, st.node);
    if (!n) return null;
    if (n.t === 'gate') { st.node = qualify(st, condTrue(n.if, allFlags(st), st.res) ? n.then : n.else); continue; }
    if (n.t === 'event') {
      const deck = (decks || []).find(d => d.id === n.deck);
      const pool = deck ? deck.cards.filter(c => !st.used.includes(c.id)) : [];
      if (!pool.length) { st.node = qualify(st, n.next); continue; }
      const r = rng(st.seed + st.used.length * 7919)();
      const card = pool[Math.floor(r * pool.length)];
      st.used.push(card.id);
      st.stack.push(qualify(st, n.next));
      st.log.push({ k: 'event', title: card.title });
      st.node = `card:${card.id}:${card.start}`;
      continue;
    }
    if (n.t === 'ret') { st.node = st.stack.pop() || null; continue; }
    return n;
  }
  throw new Error('story loop: too many logic hops at ' + st.node);
}

function applyEffects(st, src) {
  if (!src) return;
  if (src.set) Object.assign(st.flags, src.set);
  if (src.fx) {
    for (const [k, v] of Object.entries(src.fx)) {
      st.res[k] = (st.res[k] || 0) + v;
      if (k === 'energy') st.res[k] = Math.max(0, Math.min(5, st.res[k]));
      if (k === 'budget') st.res[k] = Math.max(0, st.res[k]);
    }
  }
  if (src.stop) st.stop = src.stop;
}

/** Text for a node or option.
 *  Echo: a line may carry `alts` (other wordings with the same meaning); pickAlt chooses one and the
 *  choice is cached in st.alts so a resumed run reads the same. Then any {slot} is filled (cached in st.slots). */
export function fillText(st, key, obj, { pick, phrases = {}, pickAlt } = {}) {
  let a = 0;
  if (Array.isArray(obj.alts) && obj.alts.length) {
    st.alts = st.alts || {};
    a = st.alts[key];
    if (!(Number.isInteger(a) && a >= 0 && a <= obj.alts.length)) {
      a = pickAlt ? pickAlt([obj, ...obj.alts], obj) : 0;
      if (!(Number.isInteger(a) && a >= 0 && a <= obj.alts.length)) a = 0;
      st.alts[key] = a;
    }
  }
  const src = a ? { ...obj, text: obj.alts[a - 1].text, tr: obj.alts[a - 1].tr || null, gl: obj.alts[a - 1].gl || [], x: obj.alts[a - 1].x || [], slot: null } : obj;
  const base = { text: src.text, x: src.x || [], tr: src.tr || null, gl: src.gl || [], a };
  if (!src.slot || !src.text.includes('{slot}')) return base;
  let pid = st.slots[key];
  if (!pid || !phrases[pid]) { pid = (pick && pick(src.slot)) || src.slot.def; st.slots[key] = pid; }
  const ph = phrases[pid];
  let fill = ph ? ph.text : '';
  const at = src.text.indexOf('{slot}');
  if (at === 0 || /[.!?—]\s*$/.test(src.text.slice(0, at))) fill = fill.charAt(0).toUpperCase() + fill.slice(1);
  const zh = ph && ph.zh ? ph.zh.replace(/（.*?）|\(.*?\)/g, '').trim() : '';
  return {
    text: src.text.replace('{slot}', fill).replace(/\s+([,.!?])/g, '$1'),
    x: [...(src.x || []), pid],
    tr: base.tr ? base.tr.replace('{slot}', zh) : null,
    gl: ph ? [[fill, pid, ''], ...base.gl] : base.gl,
    a,
  };
}

/** Content revisions: re-read every logged line from the current pack (same structure version),
 *  so fixed typos, translations and notes reach runs that were saved before the fix. */
export function relog(pack, decks, st, { phrases = {} } = {}) {
  for (const e of st.log || []) {
    if (!e.n || e.own) continue;
    const n = nodeById(pack, decks, e.n);
    if (!n) continue;
    let f = null;
    if (e.k === 'me' && Number.isInteger(e.picked) && n.opts && n.opts[e.picked]) f = fillText(st, e.n + '#' + e.picked, n.opts[e.picked], { phrases });
    else if (n.text && (n.t === 'msg' || n.t === 'say' || n.t === 'scene')) f = fillText(st, e.n, n, { phrases });
    if (!f) continue;
    e.text = f.text; e.x = f.x;
    if (f.tr) e.tr = f.tr; else delete e.tr;
    if (f.gl && f.gl.length) e.gl = f.gl; else delete e.gl;
  }
  st.rev = pack.rev || 0;
  return st;
}

/** Tap to Understand: Split a line into plain text and tappable chunks. Chunks never overlap; first match wins. */
export function segments(text, gl) {
  const spans = [];
  for (const g of gl || []) {
    const [surface, id, ctx] = g;
    if (!surface) continue;
    let from = 0, at = -1;
    while ((at = text.indexOf(surface, from)) !== -1) {
      const end = at + surface.length;
      if (!spans.some(s => at < s.end && end > s.start)) { spans.push({ start: at, end, id, ctx }); break; }
      from = at + 1;
    }
  }
  spans.sort((a, b) => a.start - b.start);
  const out = [];
  let pos = 0;
  for (const s of spans) {
    if (s.start > pos) out.push({ text: text.slice(pos, s.start) });
    out.push({ text: text.slice(s.start, s.end), id: s.id, ctx: s.ctx });
    pos = s.end;
  }
  if (pos < text.length) out.push({ text: text.slice(pos) });
  return out;
}

/** Advance past a display node (msg, say, scene, wait, read). */
export function advance(pack, decks, st, extra = {}) {
  const n = nodeById(pack, decks, st.node);
  if (!n) return;
  const entry = { k: n.t, th: n.th || null, n: st.node };
  const line = { text: extra.text || n.text, x: extra.x || n.x || [] };
  if (extra.a) entry.a = extra.a;
  const help = { tr: extra.tr !== undefined ? extra.tr : (n.tr || null), gl: extra.gl || n.gl || [] };
  if (help.tr) line.tr = help.tr;
  if (help.gl.length) line.gl = help.gl;
  if (n.t === 'msg') Object.assign(entry, { from: n.from }, line);
  if (n.t === 'say') Object.assign(entry, { k: 'me' }, line);
  if (n.t === 'scene') Object.assign(entry, line);
  if (n.t === 'wait') Object.assign(entry, { label: n.label });
  if (n.t === 'read') Object.assign(entry, { q: n.q, pick: extra.pick, opts: n.opts });
  st.log.push(entry);
  applyEffects(st, n);
  st.waitUntil = null;
  st.node = qualify(st, n.next);
  st.updatedAt = Date.now();
}

/** Choose an option (index). own = the player's own typed text, if any. */
export function choose(pack, decks, st, idx, { own = null, text = null, x = null, tr, gl } = {}) {
  const n = nodeById(pack, decks, st.node);
  const o = n.opts[idx];
  const entry = { k: 'me', th: n.th || null, n: st.node, text: own || text || o.text, own: !!own, picked: idx, x: x || o.x || [] };
  if (!own) { const t = tr !== undefined ? tr : o.tr; const g = gl || o.gl; if (t) entry.tr = t; if (g && g.length) entry.gl = g; }
  st.log.push(entry);
  applyEffects(st, o);
  st.node = qualify(st, o.next);
  st.updatedAt = Date.now();
  return o;
}

export function finish(st, n) {
  st.ending = { id: st.node, title: n.title, hidden: !!n.hidden };
  st.done = true;
  st.updatedAt = Date.now();
}

// ---------- free text: keyword ASSIST only (never a semantic grade) ----------
const STOP = new Set('a an the to of in on at for and or but so is are was were be been am i you he she it we they me my your our their this that there here do does did have has had can could would will just um uh oh ok okay im its it\'s i\'m you\'re lol haha really very'.split(' '));
const words = t => (t || '').toLowerCase().replace(/[’‘]/g, "'").replace(/[^a-z0-9' ]+/g, ' ').split(/\s+/).filter(w => w && !STOP.has(w));

/** Rank options by word overlap with what the player typed. Returns [{idx, score}] best first. */
export function rankOptions(typed, opts) {
  const tw = new Set(words(typed));
  return opts.map((o, idx) => {
    const ow = [...new Set([...words(o.text), ...((o.k || []).map(s => s.toLowerCase()))])];
    const hit = ow.filter(w => tw.has(w)).length;
    return { idx, score: ow.length ? hit / Math.sqrt(ow.length) : 0 };
  }).sort((a, b) => b.score - a.score);
}

/** Phrases the player actually wrote themselves (for the "used it" level). */
export function phrasesUsed(typed, phrases) {
  const t = ' ' + (typed || '').toLowerCase().replace(/[’‘]/g, "'").replace(/[^a-z0-9' ]+/g, ' ').replace(/\s+/g, ' ') + ' ';
  return phrases.filter(p => {
    const core = p.text.toLowerCase().replace(/\(.*?\)/g, ' ').replace(/[^a-z0-9' ]+/g, ' ').replace(/\s+/g, ' ').trim();
    return core.length >= 3 && t.includes(' ' + core + ' ');
  }).map(p => p.id);
}

// ---------- graph checks (used by tests and pack validation) ----------
export function successors(n) {
  if (!n) return [];
  if (n.t === 'choice') return n.opts.map(o => o.next);
  if (n.t === 'gate') return [n.then, n.else];
  if (n.t === 'end' || n.t === 'ret') return [];
  return [n.next];
}
export function reachable(nodes, start) {
  const seen = new Set([start]), q = [start];
  while (q.length) { for (const s of successors(nodes[q.shift()])) if (s && nodes[s] && !seen.has(s)) { seen.add(s); q.push(s); } }
  return seen;
}
