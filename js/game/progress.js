// Unmute 2.0 · progress derived from the append-only event log (pure, merge-safe).
// XP never depends on difficulty: Easy, Normal and Challenge earn exactly the same.

export const PHRASE_LEVELS = ['Not met yet', 'Seen', 'Understood', 'Chosen', 'Used it myself'];
const LEVEL_XP = [0, 2, 6, 12, 22];

/** phrase states: {id: {level, count, firstTs, firstWhere, lastTs}} */
export function derivePhrasebook(events) {
  const st = {};
  const bump = (id, level, e) => {
    const s = st[id] || (st[id] = { level: 0, count: 0, firstTs: e.ts, firstWhere: (e.data && e.data.where) || '', lastTs: e.ts, ctx: new Set(), eps: new Set() });
    s.level = Math.max(s.level, level);
    const d = e.data || {};
    // Echo: the situations a phrase has been met in ("textme/friend", "office/colleague"); older events only know the world
    const c = d.ctx || (d.ep ? String(d.ep).split('-')[0] : e.type === 'overheard' ? 'overheard' : '');
    if (c) s.ctx.add(c);
    if (d.ep) s.eps.add(d.ep);
    s.count++;
    s.lastTs = Math.max(s.lastTs, e.ts);
    if (e.ts < s.firstTs) { s.firstTs = e.ts; s.firstWhere = (e.data && e.data.where) || s.firstWhere; }
  };
  for (const e of events) {
    const d = e.data || {};
    if (e.type === 'expr' && Array.isArray(d.ids)) for (const id of d.ids) bump(id, Math.max(1, Math.min(4, d.level || 1)), e);
    if (e.type === 'expr' && Array.isArray(d.gl)) for (const id of d.gl) if (!(d.ids || []).includes(id)) bump(id, Math.max(1, Math.min(4, d.level || 1)), e);
    if (e.type === 'overheard' && d.solved && Array.isArray(d.x)) for (const id of d.x) bump(id, 2, e);
  }
  for (const s of Object.values(st)) {   // "textme" alone is dropped once "textme/<relation>" is known
    for (const c of [...s.ctx]) if (!c.includes('/') && [...s.ctx].some(o => o.startsWith(c + '/'))) s.ctx.delete(c);
  }
  return st;
}

/** Echo: how much a line that uses phrase `id` is worth showing now, in relation `ctx` ("world/relation").
 *  5 looked up in Chinese · 4 met, not mastered · 3 mastered but new situation · 2 new · 1 mastered here before.
 *  Already used in this run → 0; used in the episode played just before this one → capped at 0.5. */
export function echoScore(id, ctx, { states = {}, review = new Set(), usedHere = new Set(), recent = new Set() } = {}) {
  if (usedHere.has(id)) return 0;
  const s = states[id];
  let v = review.has(id) ? 5 : s && s.level >= 1 && s.level < 4 ? 4 : s && s.level >= 4 && !(s.ctx && s.ctx.has(ctx)) ? 3 : !s ? 2 : 1;
  if (recent.has(id)) v = Math.min(v, 0.5);
  return v;
}
/** Echo: choose one wording among [main, ...alts]. Alts whose phrases don't fit the speaker's registers are skipped;
 *  the authored line (index 0) wins ties, so the story never depends on Echo. */
export function pickAlt(cands, { ctx = '', regs = null, phrases = {}, ...env } = {}) {
  const idsOf = c => [...new Set([...(c.gl || []).map(g => g[1]), ...(c.x || [])])].filter(id => phrases[id]);
  let best = 0, bestScore = -1;
  cands.forEach((c, i) => {
    const ids = idsOf(c);
    if (i > 0 && regs && ids.some(id => phrases[id].reg && !regs.includes(phrases[id].reg))) return;
    const sc = ids.length ? Math.max(...ids.map(id => echoScore(id, ctx, env))) : 0;
    if (i > 0 && sc < 2) return;   // an alt must bring something worth meeting again
    if (sc > bestScore) { best = i; bestScore = sc; }
  });
  return best;
}

/** Tap to Understand state, derived from the log (merge-safe).
 *  saved: chunks saved to the Phrasebook (latest save/unsave wins).
 *  review: chunks whose Chinese you opened, until you've met them in 2 more lines on your own. */
export const REVIEW_CLEARS_AFTER = 2;
export function deriveHelp(events) {
  const saveTs = {}, saved = new Set(), zhTs = {};
  const sorted = [...events].sort((a, b) => a.ts - b.ts);
  for (const e of sorted) {
    const d = e.data || {};
    if (e.type === 'save' && e.itemId) { if (!saveTs[e.itemId] || e.ts >= saveTs[e.itemId]) { saveTs[e.itemId] = e.ts; d.on ? saved.add(e.itemId) : saved.delete(e.itemId); } }
    if (e.type === 'gloss' && e.itemId && d.zh) zhTs[e.itemId] = Math.max(zhTs[e.itemId] || 0, e.ts);
  }
  const after = {};
  for (const e of sorted) {
    if (e.type !== 'expr' || !e.data) continue;
    for (const id of new Set([...(e.data.gl || []), ...(e.data.ids || [])])) if (zhTs[id] && e.ts > zhTs[id]) after[id] = (after[id] || 0) + 1;
  }
  const review = new Set(Object.keys(zhTs).filter(id => (after[id] || 0) < REVIEW_CLEARS_AFTER));
  return { saved, review, zhTs, after };
}

export function deriveXP(events, phraseStates = derivePhrasebook(events), isCore = () => true) {
  let xp = 0;
  const endings = new Set(), reads = new Set(), heard = new Set();
  for (const e of events) {
    const d = e.data || {};
    if (e.type === 'ending') { const k = e.itemId + '|' + d.ending; if (!endings.has(k)) { endings.add(k); xp += 50 + (d.hidden ? 30 : 0); } }
    if (e.type === 'read') { const k = e.itemId + '|' + d.node; if (!reads.has(k)) { reads.add(k); xp += 3; } }
    if (e.type === 'overheard' && d.solved && !heard.has(e.itemId)) { heard.add(e.itemId); xp += 10; }
  }
  for (const [id, s] of Object.entries(phraseStates)) if (isCore(id)) xp += LEVEL_XP[s.level] || 0;
  return xp;
}

const TITLES = ['New in town', 'Getting the hang of it', 'Reads the room', 'Group-chat regular', 'Smooth talker', 'Subtext detective', 'Basically a local', 'Main character'];
export function levelFor(xp) {
  const level = Math.floor(Math.sqrt(xp / 40)) + 1;
  const cur = 40 * (level - 1) ** 2, nxt = 40 * level ** 2;
  return { level, title: TITLES[Math.min(level - 1, TITLES.length - 1)], into: xp - cur, span: nxt - cur };
}

/** Endings found per episode: {epId: Set(endingIds)} */
export function endingsFound(events) {
  const out = {};
  for (const e of events) if (e.type === 'ending') (out[e.itemId] || (out[e.itemId] = new Set())).add(e.data.ending);
  return out;
}

export function achievements(events, phraseStates, epEndingCounts = {}, isCore = () => true) {
  const ends = events.filter(e => e.type === 'ending');
  const found = endingsFound(events);
  const levels = Object.entries(phraseStates).filter(([id]) => isCore(id)).map(([, s]) => s);
  const ownReplies = events.filter(e => e.type === 'choice' && e.data && e.data.own).length;
  const heard = new Set(events.filter(e => e.type === 'overheard' && e.data && e.data.solved).map(e => e.itemId)).size;
  const fullEp = Object.entries(epEndingCounts).some(([ep, n]) => n > 0 && found[ep] && found[ep].size >= n);
  const passportCrew = ends.some(e => e.itemId === 'passport-run1' && e.data.hidden);
  const list = [
    { id: 'first-ending', name: 'To be continued', desc: 'Finish your first episode.', got: ends.length > 0 },
    { id: 'hidden', name: 'Off the beaten path', desc: 'Find a hidden ending.', got: ends.some(e => e.data && e.data.hidden) },
    { id: 'completionist', name: 'Every version of me', desc: 'Find every ending of one episode.', got: fullEp },
    { id: 'own-words', name: 'In my own words', desc: 'Send a reply you wrote yourself.', got: ownReplies > 0 },
    { id: 'own-10', name: 'Fluent thumbs', desc: 'Send 10 replies you wrote yourself.', got: ownReplies >= 10 },
    { id: 'collector', name: 'Phrase collector', desc: 'Meet 25 expressions.', got: levels.filter(s => s.level >= 1).length >= 25 },
    { id: 'chosen', name: 'Reads the room', desc: 'Choose 10 different expressions in conversation.', got: levels.filter(s => s.level >= 3).length >= 10 },
    { id: 'overheard-7', name: 'Professional eavesdropper', desc: 'Solve 7 Overheard puzzles.', got: heard >= 7 },
    { id: 'crew', name: 'Standing-room crew', desc: 'Make friends on the road in Passport.', got: passportCrew },
  ];
  return list;
}

/** Pick a phrase for an expression slot: prefer ones you've met but not mastered, least recently seen first. */
export function pickSlotPhrase(slot, phraseStates, phrases, review = new Set()) {
  const pool = (slot.any && slot.any.length ? slot.any : Object.values(phrases).filter(p => p.fn === slot.fn).map(p => p.id))
    .filter(id => phrases[id]);
  if (!pool.length) return slot.def;
  const scored = pool.map(id => {
    const s = phraseStates[id];
    const lvl = s ? s.level : 0;
    // met but not mastered → best (0); unseen → next (1); mastered → last (2)
    // looked up in Chinese recently → first (-1); met but not mastered → 0; unseen → 1; mastered → 2
    const band = review.has(id) ? -1 : s && lvl >= 1 && lvl < 4 ? 0 : !s ? 1 : 2;
    return { id, band, lvl, last: s ? s.lastTs : 0 };
  }).sort((a, b) => a.band - b.band || a.lvl - b.lvl || a.last - b.last);
  return scored[0].id;
}
