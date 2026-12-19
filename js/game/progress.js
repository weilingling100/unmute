// Unmute 2.0 · progress derived from the append-only event log (pure, merge-safe).
// XP never depends on difficulty: Easy, Normal and Challenge earn exactly the same.

export const PHRASE_LEVELS = ['Not met yet', 'Seen', 'Understood', 'Chosen', 'Used it myself'];
const LEVEL_XP = [0, 2, 6, 12, 22];

/** phrase states: {id: {level, count, firstTs, firstWhere, lastTs}} */
export function derivePhrasebook(events) {
  const st = {};
  const bump = (id, level, e) => {
    const s = st[id] || (st[id] = { level: 0, count: 0, firstTs: e.ts, firstWhere: (e.data && e.data.where) || '', lastTs: e.ts });
    s.level = Math.max(s.level, level);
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
  return st;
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
