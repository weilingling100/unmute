import fs from 'fs';
import * as S from '../js/store.js';
import { validatePack, resolvePacks } from '../js/schema.js';
const ROOT = new URL('../', import.meta.url).pathname;
const assert = (c, m) => { if (!c) { console.error('FAIL', m); process.exitCode = 1; } else console.log('ok  ', m); };

// content packs validate
const man = JSON.parse(fs.readFileSync(ROOT + 'content/manifest.json'));
for (const f of man.packs) {
  const p = JSON.parse(fs.readFileSync(ROOT + 'content/' + f));
  const e = validatePack(p);
  assert(e.length === 0, `pack ${f} valid ${e.join('; ')}`);
  if (p.type === 'scene') {
    // every node reachable, every ending reachable
    const seen = new Set([p.start]); const q = [p.start];
    while (q.length) { const n = p.nodes[q.shift()]; if (n.end) continue; for (const t of [...(n.branches||[]).map(b=>b.goto), n.else]) if (t && !seen.has(t)) { seen.add(t); q.push(t); } }
    assert(seen.size === Object.keys(p.nodes).length, `scene ${p.id} all nodes reachable (${seen.size}/${Object.keys(p.nodes).length})`);
    for (const n of Object.values(p.nodes)) for (const v of n.versions || []) {
      if (n.end) continue;
      // reference answers should satisfy at least one key of their own node
      const hits = S.matchKeys(v.text, n.must);
      assert(Object.values(hits).some(Boolean), `scene ${p.id} version hits keys: "${v.text.slice(0,40)}" ${JSON.stringify(hits)}`);
    }
  }
}
// bad pack rejected
assert(validatePack({ id: 'x', type: 'scene', version: 1, title: 't', start: 'a', nodes: { a: { line: 'hi', task_zh: 't', must: [{ key: 'k', label_zh: 'l', any: ['x'] }], choices: ['A','B'], else: 'zz' } } }).length >= 2, 'invalid scene rejected (choices + bad target)');
assert(validatePack({ id: 'e', type: 'ear', version: 1, title: 't', items: [{ id: 'a', text: 'x', source: 'natural', readings: [{}] }] }).some(e => e.includes('audio')), 'natural audio requires file');
assert(resolvePacks([{ id: 'a', version: 1, type: 'reflex' }], [{ id: 'a', version: 2, type: 'reflex' }])[0]._source === 'user', 'user pack overrides with higher version');

// branching
const travel = JSON.parse(fs.readFileSync(ROOT + 'content/scene-travel-eu-demo.json'));
const n2 = travel.nodes.n2;
assert(S.chooseBranch(n2, S.matchKeys("I have the confirmation email. Is there any way you could help?", n2.must)) === 'n3a', 'strong answer → n3a');
assert(S.chooseBranch(n2, S.matchKeys("oh okay", n2.must)) === 'n3b', 'weak answer → pushback n3b');
const love = JSON.parse(fs.readFileSync(ROOT + 'content/scene-love-demo.json'));
const n4 = love.nodes.n4;
assert(S.chooseBranch(n4, S.matchKeys("I'd love that. How about Saturday?", n4.must)) === 'end1', 'clear yes + time → end1');
assert(S.chooseBranch(n4, S.matchKeys("Let me check my schedule and text you", n4.must)) === 'end3', 'soft → end3');
assert(S.chooseBranch(n4, S.matchKeys("cool", n4.must)) === 'end2', 'vague → end2');

// merge keeps every independent record from two devices, dedupes
const t = 1_700_000_000_000;
const A = [{ id: 'a1', deviceId: 'A', ts: t, type: 'attempt', itemId: 'x', data: { rating: 'good', speakSec: 4 } },
           { id: 'a2', deviceId: 'A', ts: t + 86400000 * 2, type: 'attempt', itemId: 'x', data: { rating: 'easy', speakSec: 3 } }];
const B = [{ id: 'b1', deviceId: 'B', ts: t + 86400000, type: 'attempt', itemId: 'x', data: { rating: 'stuck', speakSec: 2 } }, A[0]];
const m = S.mergeEvents(A, B);
assert(m.events.length === 3 && m.added === 1 && m.duplicates === 1, 'merge: union of 3 records, 1 dup skipped');
const m2 = S.mergeEvents(m.events, B);
assert(m2.events.length === 3 && m2.added === 0, 'merge is idempotent');
const st = S.deriveItemStates(m.events).x;
assert(st.reps === 3 && st.history.join() === 'good,stuck,easy', 'review state replays all devices in time order');
const stA = S.deriveItemStates(A).x;
assert(stA.history.join() === 'good,easy', 'device-only state differs (proves merge matters)');
// entities: later edit wins, nothing lost; tombstones kept
const en = S.mergeEntities([{ id: 's1', text: 'a', updatedAt: 1 }, { id: 's2', text: 'b', updatedAt: 5 }], [{ id: 's1', text: 'a2', updatedAt: 3 }, { id: 's2', deleted: true, updatedAt: 2 }, { id: 's3', text: 'c', updatedAt: 1 }]);
assert(en.entities.length === 3 && en.entities.find(e => e.id === 's1').text === 'a2' && !en.entities.find(e => e.id === 's2').deleted, 'entity merge: newer edit wins, none lost');

// scheduling
const states = { old: { due: t - 1000 }, later: { due: t + 1e9 } };
assert(S.pickItems(['later', 'new', 'old'], states, 3, t).join() === 'old,new,later', 'pick: overdue, new, then not-yet-due');
assert(S.nextInterval(0, 'easy') === 3 && S.nextInterval(3, 'stuck') === 0, 'intervals');
// stats cumulative
const s = S.stats(m.events, t + 86400000 * 3);
assert(s.attempts === 3 && s.activeDays === 3, 'stats count');
// backup validation
assert(S.validateBackup({ app: 'unmute', schemaVersion: 1, events: [] }).length === 0, 'valid backup');
assert(S.validateBackup({ foo: 1 }).length > 0, 'invalid backup rejected');
assert(S.validateBackup({ app: 'unmute', schemaVersion: 99, events: [] }).length > 0, 'future schema rejected');

// ---------- v1.0.1 regression ----------
import { checkBackup, isValidBase64 } from '../js/backupcheck.js';
// keyword assist: negation is not counted and is flagged uncertain
const must = [{ key: 'booking', label_zh: 'x', any: ['reservation', 'booked'] }];
let d = S.detectKeys("I don't have a reservation", must);
assert(d.hits.booking === false && d.uncertain.booking === true, 'negated keyword not ticked, flagged uncertain');
d = S.detectKeys("I have a reservation", must);
assert(d.hits.booking === true && d.uncertain.booking === false, 'plain keyword ticked');
d = S.detectKeys("I never booked anything but I do have a reservation", must);
assert(d.hits.booking === true, 'one positive mention still counts');
assert(S.detectKeys("they're unbooked", must).hits.booking === false, 'whole-word matching (no substring hits)');
assert(S.detectKeys("I didn’t get a confirmation", [{ key: 'f', label_zh: 'x', any: ['confirmation'] }]).uncertain.f === true, 'curly apostrophe negation handled');
// measured vs estimated time
const ev2 = [
  { id: 'm1', ts: t, type: 'attempt', itemId: 'a', data: { rating: 'good', speakSec: 120 } },
  { id: 'm2', ts: t, type: 'attempt', itemId: 'a', data: { rating: 'good', speakSec: 0, estSec: 300 } },
];
const s2 = S.stats(ev2, t);
assert(s2.speakMin === 2 && s2.estMin === 5, 'estimated time kept apart from measured speaking time');
assert(typeof S.SCHEDULER_NAME === 'string' && S.SCHEDULER_NAME.includes('FSRS'), 'scheduler labelled as not full FSRS');
// deep backup validation
const okB = { app: 'unmute', schemaVersion: 1, events: [{ id: 'e1', ts: t, type: 'attempt', itemId: 'x', data: { rating: 'good', speakSec: 3 } }],
  entities: { stuck: [{ id: 's1', kind: 'stuck', text: 'hi', updatedAt: t }], saved: [] }, userPacks: [],
  recordings: [{ id: 'r1', mime: 'audio/mp4', createdAt: t, data: Buffer.from('abc').toString('base64') }] };
const dec = b64 => Buffer.from(b64, 'base64').length;
assert(checkBackup(okB, { decode: dec }).errors.length === 0, 'valid full backup passes');
const bad = structuredClone(okB); bad.recordings[0].data = 'not base64!!';
assert(checkBackup(bad, { decode: dec }).errors.some(e => e.includes('Base64')), 'corrupt Base64 recording rejected');
const bad2 = structuredClone(okB); bad2.events[0].ts = 'yesterday';
assert(checkBackup(bad2).errors.some(e => e.includes('ts')), 'wrong field type rejected');
const bad3 = structuredClone(okB); bad3.events.push({ ...bad3.events[0] });
assert(checkBackup(bad3).errors.some(e => e.includes('重复')), 'duplicate ids inside one file rejected');
const bad4 = structuredClone(okB); bad4.userPacks = [{ id: 'p', type: 'scene', version: 1, title: 't', start: 'a', nodes: {} }];
assert(checkBackup(bad4).errors.some(e => e.includes('userPacks')), 'invalid content pack inside backup rejected');
const bad5 = structuredClone(okB); bad5.events[0].data.rating = 'great';
assert(checkBackup(bad5).errors.some(e => e.includes('rating')), 'invalid rating rejected');
const bad6 = structuredClone(okB); bad6.recordings[0].mime = 'text/html';
assert(checkBackup(bad6).errors.some(e => e.includes('mime')), 'non-audio recording rejected');
const noRec = structuredClone(okB); noRec.recordings = [];
assert(checkBackup(noRec).warnings.some(w => w.includes('不会删除')), 'backup without recordings warns that local recordings are kept');
assert(!isValidBase64('abc') && isValidBase64('YWJj'), 'base64 shape check');
