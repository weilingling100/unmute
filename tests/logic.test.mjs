// Unmute 2.2 logic tests: node tests/logic.test.mjs
import fs from 'fs';
import * as S from '../js/store.js';
import { validatePack, resolvePacks, newerPack } from '../js/schema.js';
import { checkBackup } from '../js/backupcheck.js';
import * as E from '../js/game/engine.js';
import * as P from '../js/game/progress.js';
const ROOT = new URL('../', import.meta.url).pathname;
let pass = 0, fail = 0;
const assert = (c, m) => { if (c) { pass++; } else { fail++; console.error('FAIL', m); } };

// ---------- content ----------
const man = JSON.parse(fs.readFileSync(ROOT + 'content/manifest.json'));
const packs = man.packs.map(f => JSON.parse(fs.readFileSync(ROOT + 'content/' + f)));
for (const p of packs) { const e = validatePack(p); assert(e.length === 0, `pack ${p.id} valid: ${e.join('; ')}`); }
const phrases = Object.fromEntries(packs.filter(p => p.type === 'phrases').flatMap(p => p.items).map(i => [i.id, i]));
const decks = packs.filter(p => p.type === 'deck');
const eps = packs.filter(p => p.type === 'episode');
assert(eps.filter(e => e.world === 'textme' && (e.season || 1) === 1).length === 5, 'Text Me Season 1 has 5 episodes');
assert(eps.filter(e => e.world === 'textme' && e.season === 2).length === 3, 'Text Me Season 2 has episodes 1–3');
assert(eps.filter(e => e.world === 'office').length === 2 && packs.some(p => p.type === 'world' && p.world === 'office'), 'Office Hours: world pack + 2 episodes');
const overheard = packs.find(p => p.type === 'overheard');
assert(overheard.items.length >= 30, '30+ Overheard lines');
assert(Object.keys(phrases).length >= 50, '50+ phrases');

// every referenced expression exists
const refs = [];
const collect = (nodes, where) => { for (const [id, n] of Object.entries(nodes)) {
  for (const x of n.x || []) refs.push([x, where + '.' + id]);
  if (n.slot) for (const x of [n.slot.def, ...(n.slot.any || [])]) refs.push([x, where + '.' + id + '.slot']);
  for (const o of n.opts || []) { for (const x of o.x || []) refs.push([x, where + '.' + id]); if (o.slot) for (const x of [o.slot.def, ...(o.slot.any || [])]) refs.push([x, where + '.' + id + '.slot']); }
} };
for (const ep of eps) collect(ep.nodes, ep.id);
for (const d of decks) for (const c of d.cards) collect(c.nodes, c.id);
for (const it of overheard.items) for (const x of it.x || []) refs.push([x, it.id]);
const missing = refs.filter(([x]) => !phrases[x]);
assert(missing.length === 0, 'all expression ids exist: ' + JSON.stringify(missing.slice(0, 5)));
for (const ep of eps) for (const n of Object.values(ep.nodes)) for (const o of n.opts || []) if (o.slot) assert(phrases[o.slot.def].fn === o.slot.fn || (o.slot.any || []).includes(o.slot.def), `slot default fits its function (${ep.id})`);

// ---------- exhaustive play: every choice path ends, every ending is reachable ----------
const PRESETS = [{}, { ethan_vibe: 'reserved', coffee: 'later' }, { coffee: 'yes', told_maya: 'all', maya_close: true, promise_visit: true, promised_call: true }, { coffee: 'handoff', told_maya: 'none' },
  // Season 2 starts from each Season 1 ending
  { rel: 'yes', promise_visit: true, maya_denver: 'out' }, { rel: 'slow', maya_denver: 'plan' }, { rel: 'friends', maya_denver: 'in' }, { rel: 'friends', 'end_textme-s1-e5': 'end_space' },
  // Passport specials remember earlier trips
  { priya: 'friend', jake: 'friend', opera: true }];
let resBad = 0, loops = 0;
const rand = E.rng(42);
function explore(ep) {
  const reached = new Set(); let paths = 0, maxLen = 0;
  for (const preset of PRESETS) {
    for (let seed = 1; seed <= (ep.world === 'passport' ? 3000 : 1); seed++) {
      const stack = [E.newRun(ep, { worldFlags: preset, seed })];
      while (stack.length) {
        const st = stack.pop();
        let guard = 0;
        while (guard++ < 500) {
          const n = E.settle(ep, decks, st);
          if (!n) throw new Error('dead end in ' + ep.id + ' at ' + st.node);
          if (n.t === 'end') { reached.add(st.node); paths++; maxLen = Math.max(maxLen, st.log.length);
            if (!(st.res.budget === undefined || st.res.budget >= 0)) resBad++;
            if (!(st.res.energy === undefined || (st.res.energy >= 0 && st.res.energy <= 5))) resBad++;
            break; }
          if (n.t === 'choice') {
            if (ep.world === 'passport') { E.choose(ep, decks, st, Math.floor(rand() * n.opts.length)); continue; } // too many paths: random walks
            for (let i = 1; i < n.opts.length; i++) { const c = structuredClone(st); E.choose(ep, decks, c, i); stack.push(c); }
            E.choose(ep, decks, st, 0); continue;
          }
          E.advance(ep, decks, st, n.t === 'read' ? { pick: 0 } : {});
        }
        if (guard >= 500) loops++;
      }
    }
  }
  return { reached, paths, maxLen };
}
for (const ep of eps) {
  const ends = Object.entries(ep.nodes).filter(([, n]) => n.t === 'end').map(([id]) => id);
  const { reached, paths, maxLen } = explore(ep);
  const unreached = ends.filter(e => !reached.has(e));
  console.log(`  ${ep.id}: ${paths} complete paths explored, ${reached.size}/${ends.length} endings reached`);
  assert(unreached.length === 0, `${ep.id}: every ending reachable (${paths} paths, longest ${maxLen} lines) — missing ${unreached}`);
}

assert(resBad === 0, 'budget never negative, energy stays 0–5 on every path');
assert(loops === 0, 'every run terminates');

// ---------- engine ----------
assert(E.condTrue(['a', '!b', 'c=x', 'budget<40', 'energy>=1'], { a: true, c: 'x' }, { budget: 10, energy: 1 }), 'conditions');
assert(!E.condTrue(['budget<40'], {}, { budget: 40 }), 'strict less-than');
assert(E.condTrue(['coffee=yes'], { coffee: 'yes' }) && !E.condTrue(['coffee=yes'], { coffee: 'later' }), 'flag equality');
const st0 = E.newRun({ id: 't', version: 1, start: 'a', nodes: {} });
const filled = E.fillText(st0, 'k', { text: '{slot} — I want to wander.', slot: { fn: 'decline_soft', def: 'p.rain-check' } }, { phrases });
assert(filled.text.startsWith('Can I take a rain check?') && filled.x.includes('p.rain-check'), 'slot fill + capitalised at sentence start');
const again = E.fillText(st0, 'k', { text: '{slot} — I want to wander.', slot: { fn: 'decline_soft', def: 'p.ill-pass' } }, { phrases, pick: () => 'p.ill-pass' });
assert(again.text === filled.text, 'slot choice is cached for resume');
const opts = [{ text: 'fine. I\'ll negotiate. Thursday after 5?' }, { text: 'this week\'s crazy — can I just grab it Friday? quick handoff' }, { text: 'I\'m swamped this week, honestly' }];
assert(E.rankOptions('could I just pick up the scarf friday', opts)[0].idx === 1, 'keyword assist ranks closest option first');
assert(E.phrasesUsed('Sorry, can I take a rain check? I\'m swamped', Object.values(phrases)).includes('p.swamped'), 'detects phrases the player wrote');

// ---------- progress ----------
const T = 1_800_000_000_000;
const mk = (diff, id) => [
  { id: id + '1', ts: T, type: 'choice', itemId: 'ep', data: { node: 'c1', opt: 0, diff } },
  { id: id + '2', ts: T + 1, type: 'expr', itemId: null, data: { ids: ['p.spill'], level: 3 } },
  { id: id + '3', ts: T + 2, type: 'ending', itemId: 'ep', data: { ending: 'end_a', diff } },
  { id: id + '4', ts: T + 3, type: 'read', itemId: 'ep', data: { node: 'r1', pick: 0 } },
];
assert(P.deriveXP(mk('easy', 'a')) === P.deriveXP(mk('challenge', 'b')) && P.deriveXP(mk('easy', 'a')) > 0, 'XP is identical across difficulties');
const pb = P.derivePhrasebook([
  { id: 'x1', ts: T, type: 'expr', data: { ids: ['p.spill'], level: 1, where: 'Ep1' } },
  { id: 'x2', ts: T + 5, type: 'expr', data: { ids: ['p.spill'], level: 3 } },
  { id: 'x3', ts: T + 9, type: 'expr', data: { ids: ['p.spill'], level: 2 } },
]);
assert(pb['p.spill'].level === 3 && pb['p.spill'].firstWhere === 'Ep1', 'phrase level is the highest reached; first place remembered');
const slotPick = P.pickSlotPhrase({ fn: 'decline_soft', def: 'p.rain-check' }, { 'p.rain-check': { level: 4, lastTs: 1 }, 'p.cant-make-it': { level: 1, lastTs: 2 } }, phrases);
assert(slotPick === 'p.cant-make-it', 'slots prefer phrases met but not yet mastered');
assert(P.pickSlotPhrase({ fn: 'decline_soft', def: 'p.rain-check' }, {}, phrases) !== undefined, 'slot works with no history');
assert(P.levelFor(0).level === 1 && P.levelFor(160).level === 3, 'levels');

// ---------- data compatibility ----------
const v1 = { app: 'unmute', schemaVersion: 1, events: [{ id: 'e1', ts: T, type: 'attempt', itemId: 'r.work.01', data: { rating: 'good', speakSec: 2 } }],
  entities: { stuck: [{ id: 's1', kind: 'stuck', text: 'hi', updatedAt: T }], saved: [] }, userPacks: [{ id: 'old', type: 'reflex', version: 1, title: 'old', items: [{ id: 'q', kind: 'express', intent_zh: 'x', answers: [{ tone: 't', text: 'y' }] }] }],
  recordings: [{ id: 'r1', mime: 'audio/mp4', createdAt: T, data: Buffer.from('abc').toString('base64') }] };
assert(checkBackup(v1, { decode: b => Buffer.from(b, 'base64').length }).errors.length === 0, 'v1 backup (legacy events, packs, recordings) still imports');
const v2 = { app: 'unmute', schemaVersion: 2, events: [{ id: 'c1', ts: T, type: 'choice', itemId: 'ep', data: { node: 'c1', opt: 0 } }],
  gameState: { 'run:textme-s1-e1': { node: 'c2', updatedAt: T }, 'game:overheard': { start: 1, updatedAt: T } } };
assert(checkBackup(v2).errors.length === 0, 'v2 backup with game state valid');
assert(checkBackup({ ...v2, gameState: { 'evil:key': {} } }).errors.length > 0, 'unknown game-state key rejected');
assert(checkBackup({ ...v2, schemaVersion: 3 }).errors.length > 0, 'future schema rejected');
const m = S.mergeEvents(v1.events, v2.events.concat(v1.events));
assert(m.events.length === 2 && m.duplicates === 1, 'merge keeps v1 and v2 records, dedupes');
assert(S.migrateBackup(structuredClone(v1)).gameState && S.SCHEMA_VERSION === 2, 'v1 → v2 migration adds gameState');

// ---------- Tap to Understand (2.1) ----------
{
  const lines = [], glIds = new Set();
  const walk = (nodes, where) => { for (const [id, n] of Object.entries(nodes)) {
    if (['msg', 'say', 'scene'].includes(n.t)) lines.push([n, where + '.' + id]);
    if (n.t === 'choice') n.opts.forEach((o, i) => lines.push([o, where + '.' + id + '#' + i]));
  } };
  for (const ep of eps) walk(ep.nodes, ep.id);
  for (const d of decks) for (const c of d.cards) walk(c.nodes, c.id);
  const noTr = lines.filter(([o]) => !o.tr);
  assert(noTr.length === 0, 'every story line and reply has a whole-line Chinese translation: ' + noTr.slice(0, 3).map(l => l[1]).join(', '));
  let badSurface = 0, badId = 0, noCtx = 0;
  for (const [o] of lines) for (const [surface, id, ctx] of o.gl || []) {
    glIds.add(id);
    if (!o.text.includes(surface)) badSurface++;
    if (!phrases[id]) badId++;
    if (!ctx && !(o.slot && id === o.slot.def)) noCtx++;
  }
  assert(badSurface === 0 && badId === 0, `every chunk is in its line and in a phrase pack (${badSurface} surface, ${badId} id problems)`);
  assert(noCtx === 0, 'every underlined chunk has a note for this context');
  assert(glIds.size >= 250, `250+ distinct chunks underlined across the stories (${glIds.size})`);
  const lex = Object.values(phrases).filter(p => p.lex);
  assert(lex.length >= 200 && lex.every(p => p.zh && p.en && p.ex), `${lex.length} story chunks each have English meaning, Chinese meaning and another example`);
  // segments never overlap and rebuild the exact line
  let segBad = 0;
  for (const [o] of lines) { const sg = E.segments(o.text, o.gl); if (sg.map(x => x.text).join('') !== o.text) segBad++; }
  assert(segBad === 0, 'underlining never changes or loses text');
  const sg = E.segments('so I get to hear the rest of it', [['get to', 'a', ''], ['the rest of', 'b', ''], ['get', 'c', '']]);
  assert(sg.filter(x => x.id).map(x => x.id).join() === 'a,b', 'overlapping chunks: first one wins');
  // slot lines: translation filled, filled phrase underlined
  const e2 = eps.find(e => e.id === 'textme-s1-e2');
  const slotNode = Object.values(e2.nodes).find(n => n.t === 'choice' && n.opts.some(o => o.slot));
  const so = slotNode.opts.find(o => o.slot);
  const run = E.newRun(e2, {});
  const f = E.fillText(run, 'k', so, { pick: () => 'p.cant-make-it', phrases });
  assert(!f.tr.includes('{slot}') && f.tr.includes('我去不了') && f.gl.some(g => g[1] === 'p.cant-make-it' && f.text.includes(g[0])), 'slot lines: Chinese filled in and the slotted phrase is tappable');
  // advance/choose keep tr + gl in the log (resumed runs keep their help)
  const e1 = eps.find(e => e.id === 'textme-s1-e1');
  const r1 = E.newRun(e1, {});
  E.settle(e1, decks, r1); E.advance(e1, decks, r1, E.fillText(r1, r1.node, e1.nodes[r1.node], { phrases }));
  assert(r1.log[0].tr, 'log entries carry the line translation');
  while (E.settle(e1, decks, r1).t !== 'choice') E.advance(e1, decks, r1, E.fillText(r1, r1.node, E.settle(e1, decks, r1), { phrases }));
  E.choose(e1, decks, r1, 0, {});
  assert(r1.log.at(-1).gl && r1.log.at(-1).tr, 'chosen reply keeps its chunks');
  E.settle(e1, decks, r1);
  const r1b = structuredClone(r1);
  while (E.settle(e1, decks, r1b).t !== 'choice') E.advance(e1, decks, r1b, {});
  E.choose(e1, decks, r1b, 0, { own: 'my own words here' });
  assert(!r1b.log.at(-1).gl && !r1b.log.at(-1).tr, 'your own words get no underlines or translation');
  // looked-up chunks: marked for practice, cleared after meeting them twice more; save/unsave
  const H = [
    { id: 'g1', ts: T, type: 'gloss', itemId: 'g.get-to', data: { zh: true } },
    { id: 'g2', ts: T + 1, type: 'gloss', itemId: 'g.take-on', data: { zh: false } },
    { id: 's1', ts: T + 2, type: 'save', itemId: 'g.take-on', data: { on: true } },
    { id: 's2', ts: T + 3, type: 'save', itemId: 'g.get-to', data: { on: true } },
    { id: 's3', ts: T + 4, type: 'save', itemId: 'g.get-to', data: { on: false } },
  ];
  let hs = P.deriveHelp(H);
  assert(hs.review.has('g.get-to') && !hs.review.has('g.take-on'), 'opening the Chinese marks a chunk for practice; English-only look-ups do not');
  assert(hs.saved.has('g.take-on') && !hs.saved.has('g.get-to'), 'save / unsave: latest wins');
  const seen = k => ({ id: 'x' + k, ts: T + 10 + k, type: 'expr', data: { ids: [], gl: ['g.get-to'], level: 1 } });
  assert(P.deriveHelp([...H, seen(1)]).review.has('g.get-to'), 'still practicing after one later sighting');
  assert(!P.deriveHelp([...H, seen(1), seen(2)]).review.has('g.get-to'), 'practice clears after meeting it twice more in the story');
  assert(P.deriveHelp([...H].reverse()).saved.has('g.take-on') && !P.deriveHelp([...H].reverse()).saved.has('g.get-to'), 'help state does not depend on event order (merge-safe)');
  // looked-up core phrases come back first in expression slots
  const pickR = P.pickSlotPhrase({ fn: 'decline_soft', def: 'p.rain-check' }, { 'p.cant-make-it': { level: 1, lastTs: 2 } }, phrases, new Set(['p.ill-pass']));
  assert(pickR === 'p.ill-pass', 'a phrase you looked up returns first in later scenes');
  // story chunks do not change XP or achievements; levels still tracked
  const isCore = id => phrases[id] && !phrases[id].lex;
  const chunkEvs = [{ id: 'c1', ts: T, type: 'expr', data: { ids: [], gl: ['g.get-to', 'g.take-on'], level: 1 } }];
  assert(P.deriveXP(chunkEvs, P.derivePhrasebook(chunkEvs), isCore) === 0 && P.derivePhrasebook(chunkEvs)['g.get-to'].level === 1, 'chunks are tracked but never inflate XP');
  assert(P.deriveXP(H, undefined, isCore) === 0, 'looking things up never costs or earns XP');
  // backups carry the new events
  const v21 = { app: 'unmute', schemaVersion: 2, events: H, gameState: {} };
  assert(checkBackup(v21).errors.length === 0, 'backups with look-ups and saved phrases validate');
  // schema rejects broken annotations in imported packs
  const broken = structuredClone(e1); broken.id = 'x'; broken.nodes.start.gl = [['not in line', 'p.spill', '']];
  assert(validatePack(broken).length > 0, 'a pack whose underlined chunk is not in the line is rejected');
}

// ---------- 2.2: Echo, revisions, worlds ----------
{
  // conditions: dashed keys (end_<episode id>) and either-or values
  assert(E.condTrue(['end_textme-s1-e5=end_space'], { 'end_textme-s1-e5': 'end_space' }) && E.condTrue(['rel=yes|slow'], { rel: 'slow' }) && !E.condTrue(['rel=yes|slow'], { rel: 'friends' }), 'gates read earlier endings and either-or values');
  // alts: Echo picks the wording whose phrase needs to come back; cached for resume
  const node = { t: 'msg', from: 'x', text: 'okay, see you then', tr: '好的', alts: [{ text: 'no worries, see you then', tr: '没关系', gl: [['no worries', 'p.no-worries', '']] }, { text: 'lowkey see you then', tr: '回头见', gl: [['lowkey', 'p.lowkey', '']] }] };
  const st = E.newRun({ id: 't', version: 1, start: 'a', nodes: {} });
  const env = { ctx: 'office/boss', phrases, states: { 'p.no-worries': { level: 2, ctx: new Set(['textme/friend']) } }, review: new Set(), usedHere: new Set(), recent: new Set() };
  const f1 = E.fillText(st, 'n1', node, { phrases, pickAlt: c => P.pickAlt(c, env) });
  assert(f1.a === 1 && f1.text.startsWith('no worries') && f1.tr === '没关系', 'Echo picks the wording with a met-but-not-mastered phrase, with its own Chinese');
  const f1b = E.fillText(st, 'n1', node, { phrases, pickAlt: () => 2 });
  assert(f1b.a === 1, 'the chosen wording is cached for resume');
  const envReview = { ...env, review: new Set(['p.lowkey']) };
  assert(P.pickAlt([node, ...node.alts], envReview) === 2, 'a phrase looked up in Chinese comes back first');
  assert(P.pickAlt([node, ...node.alts], { ...envReview, regs: ['neutral', 'work', 'polite'] }) === 0 || phrases['p.lowkey'].reg === 'work', 'a wording outside the speaker\'s registers is never used');
  assert(P.pickAlt([node, ...node.alts], { ...env, usedHere: new Set(['p.no-worries']), states: {} }) === 2, 'a phrase already used in this episode is not echoed again; a new one is preferred');
  assert(P.pickAlt([node, ...node.alts], { ...env, states: { 'p.no-worries': { level: 4, ctx: new Set(['office/boss']) }, 'p.lowkey': { level: 4, ctx: new Set(['office/boss']) } } }) === 0, 'nothing to practise → the authored line stays');
  assert(P.echoScore('a', 'office/boss', { states: { a: { level: 4, ctx: new Set(['textme/friend']) } } }) > P.echoScore('a', 'office/boss', { states: { a: { level: 4, ctx: new Set(['office/boss']) } } }), 'a mastered phrase still returns in a situation it has not been seen in');
  assert(P.echoScore('a', 'x', { states: { a: { level: 2 } }, recent: new Set(['a']) }) < 1, 'spacing: phrases from the episode just played wait');
  // situations
  const ctxEvs = [{ id: 'o1', ts: 1, type: 'expr', data: { ids: ['p.fair'], level: 1, ep: 'textme-s1-e4' } }, { id: 'o2', ts: 2, type: 'expr', data: { ids: ['p.fair'], level: 1, ep: 'office-s1-e1', ctx: 'office/student' } }, { id: 'o3', ts: 3, type: 'expr', data: { ids: ['p.fair'], level: 1, ep: 'textme-s2-e3', ctx: 'textme/acquaintance' } }];
  const ps = P.derivePhrasebook(ctxEvs);
  assert(ps['p.fair'].ctx.size === 2 && ps['p.fair'].ctx.has('office/student') && ps['p.fair'].ctx.has('textme/acquaintance'), 'situations per phrase; older events without a relation fold into the newer ones');
  // revisions: same structure, fixed text reaches a saved run
  const ep = structuredClone(eps.find(e => e.id === 'textme-s2-e1'));
  const run = E.newRun(ep, { worldFlags: { rel: 'yes' } });
  for (let i = 0; i < 6; i++) { const n = E.settle(ep, decks, run); if (n.t === 'choice') { E.choose(ep, decks, run, 0); continue; } if (n.t === 'read') { E.advance(ep, decks, run, { pick: 0 }); continue; } E.advance(ep, decks, run, E.fillText(run, run.node, n, { phrases })); }
  const fixed = structuredClone(ep); fixed.rev = 1;
  fixed.nodes.start.text = 'happy new year from DENVER!! 🏔️'; fixed.nodes.start.tr = '来自丹佛的新年快乐！！🏔️';
  const saved = structuredClone(run);
  E.relog(fixed, decks, saved, { phrases });
  assert(saved.log[0].text === 'happy new year from DENVER!! 🏔️' && saved.log[0].tr === '来自丹佛的新年快乐！！🏔️' && saved.rev === 1 && saved.node === run.node, 'a content revision updates the text of a saved run without moving it');
  const ownRun = structuredClone(run); const meIdx = ownRun.log.findIndex(e => e.k === 'me'); ownRun.log[meIdx].own = true; ownRun.log[meIdx].text = 'my own words';
  E.relog(fixed, decks, ownRun, { phrases });
  assert(ownRun.log[meIdx].text === 'my own words', 'your own words are never rewritten');
  const a = { id: 'x', version: 1, rev: 2 }, b = { id: 'x', version: 1, rev: 1 }, c = { id: 'x', version: 2, rev: 0 };
  assert(newerPack(a, b) && !newerPack(b, a) && newerPack(c, a) && newerPack({ ...b }, b), 'pack order: structure version first, then content revision; an equal import wins');
  const res = resolvePacks([{ ...a, title: 'built-in' }], [{ ...b, title: 'old import' }]);
  assert(res[0].title === 'built-in', 'an older imported revision does not hide a newer built-in one');
  // schema
  assert(validatePack({ id: 'world-x', type: 'world', version: 1, title: 'X', world: 'x', ui: 'story', colors: ['#000', '#fff'] }).length === 0, 'world packs validate');
  assert(validatePack({ id: 'world-x', type: 'world', version: 1, title: 'X', world: 'X!' }).length > 0, 'bad world id rejected');
  const badAlt = structuredClone(eps.find(e => e.id === 'office-s1-e1')); badAlt.nodes.start.alts = [{ text: 'hello', gl: [['missing', 'p.fair', '']] }];
  assert(validatePack(badAlt).length > 0, 'an Echo wording whose chunk is not in the line is rejected');
  // content: every alt has Chinese; Echo reaches across worlds
  let altsNoTr = 0, altCount = 0;
  for (const e of eps) for (const n of Object.values(e.nodes)) for (const o of [n, ...(n.opts || [])]) for (const al of o.alts || []) { altCount++; if (!al.tr) altsNoTr++; }
  assert(altCount >= 12 && altsNoTr === 0, `${altCount} Echo wordings, each with its own Chinese`);
  const worldsOf = {};
  for (const e of eps) for (const n of Object.values(e.nodes)) for (const o of [n, ...(n.opts || []), ...(n.alts || []), ...(n.opts || []).flatMap(x => x.alts || [])]) for (const g of o.gl || []) (worldsOf[g[1]] = worldsOf[g[1]] || new Set()).add(e.world);
  const cross = Object.entries(worldsOf).filter(([, w]) => w.has('office') && w.has('textme')).map(([id]) => id);
  assert(cross.length >= 15, `${cross.length} phrases appear in both Text Me and Office Hours`);
  // office episodes use story mode, Text Me Season 2 reads Season 1
  assert(eps.filter(e => e.world === 'office').every(e => e.ui === 'story' && Object.values(e.cast).every(c => c.rel && Array.isArray(c.reg))), 'Office Hours: story mode, every character has a relation and registers');
  assert(Object.values(eps.find(e => e.id === 'textme-s2-e1').nodes).some(n => n.t === 'gate' && n.if.some(c => c.startsWith('end_textme-s1-e5'))), 'Season 2 reads how Season 1 ended');
}

// ---------- Passport special: Sicily in Winter ----------
{
  const sic = eps.find(e => e.id === 'passport-sicily');
  assert(sic && sic.world === 'passport' && sic.stops.length === 3 && sic.resources.budget > 0, 'Sicily in Winter: a Passport trip with three stops and resources');
  const evDecks = new Set(Object.values(sic.nodes).filter(n => n.t === 'event').map(n => n.deck));
  assert([...evDecks].every(id => decks.some(d => d.id === id)) && evDecks.size === 3, 'each region draws from its own event deck');
  const bundle = JSON.parse(fs.readFileSync(ROOT + 'dist/unmute-passport-sicily-in-winter.json'));
  assert(Array.isArray(bundle) && bundle.length === 5 && bundle.every(p => validatePack(p).length === 0), 'the standalone bundle is 5 valid packs (trip, 3 decks, phrases)');
  const bundlePhrases = Object.fromEntries(packs.filter(p => p.type === 'phrases' && p.id !== 'phrases-sicily').flatMap(p => p.items).map(i => [i.id, i]));
  for (const it of bundle.find(p => p.id === 'phrases-sicily').items) bundlePhrases[it.id] = it;
  let miss = 0; const walkB = o => { for (const g of o.gl || []) if (!bundlePhrases[g[1]]) miss++; for (const a of o.alts || []) walkB(a); };
  for (const p of bundle) for (const n of Object.values(p.nodes || {}).concat((p.cards || []).flatMap(c => Object.values(c.nodes)))) { walkB(n); for (const o of n.opts || []) walkB(o); }
  assert(miss === 0, 'every chunk in the bundle resolves with the phrase packs already in v2.2 + its own');
  // Echo into Sicily from the other worlds
  const sicIds = new Set(); for (const n of Object.values(sic.nodes)) for (const o of [n, ...(n.opts || []), ...(n.alts || []), ...(n.opts || []).flatMap(x => x.alts || [])]) for (const g of o.gl || []) sicIds.add(g[1]);
  const fromOthers = [...sicIds].filter(id => eps.some(e => e.id !== 'passport-sicily' && e.world !== 'passport' && Object.values(e.nodes).some(n => [n, ...(n.opts || [])].some(o => (o.gl || []).some(g => g[1] === id)))));
  assert(fromOthers.length >= 25, `${fromOthers.length} phrases from Text Me / Office Hours come back in Sicily`);
  // same seed → same trip; different seeds → different event cards
  const draw = seed => { const st = E.newRun(sic, { seed }); const titles = []; for (let i = 0; i < 400; i++) { const n = E.settle(sic, decks, st); if (!n || n.t === 'end') break; if (n.t === 'choice') { E.choose(sic, decks, st, 0); continue; } E.advance(sic, decks, st, n.t === 'read' ? { pick: 0 } : {}); } return st.log.filter(e => e.k === 'event').map(e => e.title).join('|'); };
  assert(draw(7) === draw(7), 'a saved trip replays the same events');
  assert(new Set([1, 2, 3, 4, 5, 6, 7, 8].map(draw)).size >= 4, 'different trips draw different events');
}

console.log(`${pass} passed, ${fail} failed`);
if (fail) process.exitCode = 1;
