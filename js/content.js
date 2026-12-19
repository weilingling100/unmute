// Unmute · content loading. Content lives in /content/*.json and in user-imported packs;
// the program never hard-codes learning material.
import { db } from './db.js';
import { validatePack, resolvePacks } from './schema.js';

let packs = null;

async function loadBuiltIn() {
  const res = await fetch('content/manifest.json', { cache: 'no-cache' }).catch(() => null);
  if (!res || !res.ok) return [];
  const manifest = await res.json();
  const out = [];
  for (const file of manifest.packs || []) {
    try {
      const r = await fetch('content/' + file);
      const p = await r.json();
      const errs = validatePack(p);
      if (errs.length) console.warn('内容包校验失败', file, errs);
      else out.push(p);
    } catch (e) { console.warn('内容包加载失败', file, e); }
  }
  return out;
}

export async function loadPacks(force = false) {
  if (packs && !force) return packs;
  const [builtIn, user] = await Promise.all([loadBuiltIn(), db.all('packs')]);
  packs = resolvePacks(builtIn, user);
  return packs;
}

export function byType(type) { return (packs || []).filter(p => p.type === type); }
export function itemsOf(type) {
  return byType(type).flatMap(p => (p.items || []).map(it => ({ ...it, _pack: p.id, _packTitle: p.title })));
}
// ---- Unmute 2.0 game content ----
export function episodes(world) {
  return byType('episode').filter(p => !world || p.world === world).sort((a, b) => (a.season || 1) - (b.season || 1) || (a.order || 0) - (b.order || 0));
}
export function episode(id) { return byType('episode').find(p => p.id === id) || null; }
export function decks() { return byType('deck'); }
let phraseMap = null, phraseSrc = null;
export function phrases() {
  if (phraseSrc !== packs) { phraseSrc = packs; phraseMap = Object.fromEntries(itemsOf('phrases').map(p => [p.id, p])); }
  return phraseMap;
}
export function overheardItems() { return itemsOf('overheard'); }

/** Parse a pasted / uploaded pack (single pack or array). Nothing is saved yet. */
export function parsePacks(text) {
  let obj;
  try { obj = JSON.parse(text); } catch (e) { return { ok: false, errors: ['不是有效的 JSON：' + e.message] }; }
  const list = Array.isArray(obj) ? obj : [obj];
  const results = list.map(p => ({ pack: p, errors: validatePack(p) }));
  const errors = results.flatMap((r, i) => r.errors.map(e => (list.length > 1 ? `第 ${i + 1} 个包 · ` : '') + e));
  return { ok: errors.length === 0, errors, packs: results.map(r => r.pack) };
}

export function describePack(p) {
  const n = p.nodes ? Object.keys(p.nodes).length + ' 个节点' : p.cards ? p.cards.length + ' 张卡' : (p.items || []).length + ' 条';
  const existing = (packs || []).find(x => x.id === p.id);
  return { id: p.id, title: p.title, type: p.type, version: p.version, size: n, replaces: existing ? `替换已有版本 v${existing.version}` : '新增' };
}

export async function saveUserPacks(list) {
  await db.putMany('packs', list);
  await loadPacks(true);
}
export async function removeUserPack(id) {
  await db.del('packs', id);
  await loadPacks(true);
}
