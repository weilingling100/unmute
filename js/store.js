// Unmute · pure learning-record logic (no browser APIs, testable in Node)
// Every practice is an append-only event: {id, deviceId, ts, type, itemId, data}
// Review state is always recomputed from ALL events, so merging two devices
// never loses practice done on either one.

export const SCHEMA_VERSION = 2; // 2 = Unmute 2.0 (adds gameState); v1 backups still import

export const RATINGS = {
  easy:  { label: '脱口而出', hint: '1 秒内自然说出' },
  good:  { label: '想了一下', hint: '说出来了，但需要想' },
  off:   { label: '不太对味', hint: '说出来了，但不自然或不得体' },
  stuck: { label: '说不出来', hint: '卡住了' },
};

const MIN = 60 * 1000, DAY = 24 * 60 * MIN;

export function uid(prefix = '') {
  const r = (globalThis.crypto && crypto.randomUUID) ? crypto.randomUUID()
    : 'x' + Math.random().toString(36).slice(2) + Date.now().toString(36);
  return prefix + r;
}

// --- review scheduling ---
// NOTE: this is a SIMPLIFIED interval-repetition rule, not the full FSRS algorithm.
// It is deterministic from the event log, so it can be swapped for FSRS later
// by replacing nextInterval/deriveItemStates without changing stored data.
export const SCHEDULER_NAME = '简化间隔复习（尚未实现完整 FSRS）';
export function nextInterval(prevDays, rating) {
  switch (rating) {
    case 'easy':  return prevDays <= 0 ? 3 : Math.min(180, prevDays * 2.5);
    case 'good':  return prevDays <= 0 ? 1 : Math.min(120, prevDays * 1.8);
    case 'off':   return 1;
    case 'stuck': return 0;          // due again in 10 minutes
    default:      return prevDays;
  }
}

/** Replay attempt events into per-item review state. */
export function deriveItemStates(events) {
  const attempts = events.filter(e => e.type === 'attempt' && e.itemId && e.data && e.data.rating)
    .sort((a, b) => a.ts - b.ts || (a.id < b.id ? -1 : 1));
  const states = {};
  for (const e of attempts) {
    const s = states[e.itemId] || (states[e.itemId] = { itemId: e.itemId, reps: 0, interval: 0, due: 0, last: 0, streak: 0, history: [] });
    const r = e.data.rating;
    s.interval = nextInterval(s.interval, r);
    s.reps += 1;
    s.last = e.ts;
    s.due = r === 'stuck' ? e.ts + 10 * MIN : e.ts + s.interval * DAY;
    s.streak = (r === 'easy' || r === 'good') ? s.streak + 1 : 0;
    s.history.push(r);
  }
  return states;
}

/** Order candidate item ids: overdue first (most overdue first), then new, then not-yet-due. */
export function pickItems(ids, states, n, now = Date.now()) {
  const due = [], fresh = [], later = [];
  for (const id of ids) {
    const s = states[id];
    if (!s) fresh.push(id);
    else if (s.due <= now) due.push(id);
    else later.push(id);
  }
  due.sort((a, b) => states[a].due - states[b].due);
  later.sort((a, b) => states[a].due - states[b].due);
  return [...due, ...fresh, ...later].slice(0, n);
}

/** Merge two event lists: union, dedupe by id. Never drops a record. */
export function mergeEvents(local, incoming) {
  const map = new Map();
  for (const e of local) map.set(e.id, e);
  let added = 0, dup = 0;
  for (const e of incoming) {
    if (!e || !e.id) continue;
    if (map.has(e.id)) dup++; else { map.set(e.id, e); added++; }
  }
  return { events: [...map.values()].sort((a, b) => a.ts - b.ts), added, duplicates: dup };
}

/** Entities (stuck-log entries, saved versions) are small editable records; keep the later edit, never lose one. */
export function mergeEntities(local, incoming) {
  const map = new Map();
  for (const e of local) map.set(e.id, e);
  let added = 0, updated = 0;
  for (const e of incoming) {
    if (!e || !e.id) continue;
    const cur = map.get(e.id);
    if (!cur) { map.set(e.id, e); added++; }
    else if ((e.updatedAt || 0) > (cur.updatedAt || 0)) { map.set(e.id, e); updated++; }
  }
  return { entities: [...map.values()], added, updated };
}

// --- statistics (cumulative only: no streaks) ---
export function stats(events, now = Date.now()) {
  const monthStart = new Date(now); monthStart.setDate(1); monthStart.setHours(0, 0, 0, 0);
  let speakSec = 0, monthSec = 0, estSec = 0, attempts = 0, scenes = 0, diaries = 0;
  const days = new Set();
  for (const e of events) {
    const s = (e.data && Number(e.data.speakSec)) || 0;      // measured by the onset detector only
    estSec += (e.data && Number(e.data.estSec)) || 0;        // unmeasured elapsed time, shown separately
    speakSec += s;
    if (e.ts >= monthStart.getTime()) monthSec += s;
    if (e.type === 'attempt') attempts++;
    if (e.type === 'scene-complete') scenes++;
    if (e.type === 'diary') diaries++;
    days.add(new Date(e.ts).toDateString());
  }
  return { speakMin: Math.round(speakSec / 60), monthMin: Math.round(monthSec / 60), estMin: Math.round(estSec / 60), attempts, scenes, diaries, activeDays: days.size };
}

export function stuckStatus(entry, states) {
  if (entry.graduated) return 'graduated';
  const s = states['stuck:' + entry.id];
  if (s && s.streak >= 3) return 'graduated';
  return 'active';
}

// --- scene branching: KEYWORD-ASSISTED detection only ---
// This is not a semantic judgement. It looks for keywords in the recognised text and
// pre-ticks boxes for the learner to confirm. A keyword preceded by a negation
// ("I don't have a reservation") is NOT ticked and is flagged as uncertain.
const NEGATIONS = new Set(['not', "don't", "didn't", "doesn't", "can't", 'cannot', "won't", "isn't", "wasn't", "aren't", "haven't", "hasn't", 'no', 'never', "wouldn't", "couldn't", "shouldn't", 'without']);
const norm = t => (t || '').toLowerCase().replace(/[’‘]/g, "'").replace(/[^a-z0-9' ]+/g, ' ').replace(/\s+/g, ' ').trim();

export function detectKeys(transcript, must) {
  const words = norm(transcript).split(' ').filter(Boolean);
  const hits = {}, uncertain = {};
  for (const m of must || []) {
    let found = false, negated = false;
    for (const k of m.any || []) {
      const kw = norm(k).split(' ').filter(Boolean);
      if (!kw.length) continue;
      for (let i = 0; i + kw.length <= words.length; i++) {
        if (kw.every((w, j) => words[i + j] === w)) {
          const before = words.slice(Math.max(0, i - 3), i);
          if (before.some(w => NEGATIONS.has(w))) negated = true; else found = true;
        }
      }
    }
    hits[m.key] = found;
    uncertain[m.key] = !found && negated;
  }
  return { hits, uncertain };
}
export function matchKeys(transcript, must) { return detectKeys(transcript, must).hits; }

export function chooseBranch(node, hits) {
  for (const b of node.branches || []) {
    if ((b.when || []).every(k => hits[k])) return b.goto;
  }
  return node.else || null;
}

// --- backup validation ---
export function validateBackup(obj) {
  const errs = [];
  if (!obj || typeof obj !== 'object') return ['不是有效的 JSON 对象'];
  if (obj.app !== 'unmute') errs.push('不是 Unmute 备份文件（缺少 app: "unmute"）');
  if (typeof obj.schemaVersion !== 'number') errs.push('缺少 schemaVersion');
  else if (obj.schemaVersion > SCHEMA_VERSION) errs.push('备份来自更新版本的 Unmute，请先更新应用');
  if (!Array.isArray(obj.events)) errs.push('缺少 events 列表');
  return errs;
}

/** Upgrade older backup formats in place. */
export function migrateBackup(obj) {
  if (!obj.entities) obj.entities = { stuck: [], saved: [] };
  if (!obj.entities.stuck) obj.entities.stuck = [];
  if (!obj.entities.saved) obj.entities.saved = [];
  if (!obj.recordings) obj.recordings = [];
  if (!obj.userPacks) obj.userPacks = [];
  if (!obj.gameState) obj.gameState = {};
  obj.schemaVersion = SCHEMA_VERSION;
  return obj;
}
