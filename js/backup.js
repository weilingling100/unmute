// Unmute · export / import / snapshots
import { db } from './db.js';
import { SCHEMA_VERSION, mergeEvents, mergeEntities, migrateBackup } from './store.js';
import { checkBackup } from './backupcheck.js';
import { deviceId, invalidate } from './data.js';

const blobToB64 = blob => new Promise((res, rej) => {
  const r = new FileReader();
  r.onload = () => res(String(r.result).split(',')[1] || '');
  r.onerror = () => rej(r.error);
  r.readAsDataURL(blob);
});
const GAME_KEY = /^(run|final|oh|game):/;
const b64ToBlob = (b64, mime) => {
  const bin = atob(b64); const arr = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i);
  return new Blob([arr], { type: mime || 'audio/mp4' });
};

export async function buildBackup({ withRecordings = true } = {}) {
  const [events, entities, packs, kvs] = await Promise.all([db.all('events'), db.all('entities'), db.all('packs'), db.all('kv')]);
  const out = {
    app: 'unmute', schemaVersion: SCHEMA_VERSION, exportedAt: new Date().toISOString(),
    deviceId: await deviceId(),
    settings: (kvs.find(k => k.k === 'settings') || {}).v || {},
    sceneProgress: Object.fromEntries(kvs.filter(k => k.k.startsWith('scene:')).map(k => [k.k, k.v])),
    gameState: Object.fromEntries(kvs.filter(k => GAME_KEY.test(k.k)).map(k => [k.k, k.v])),
    events,
    entities: { stuck: entities.filter(e => e.kind === 'stuck'), saved: entities.filter(e => e.kind === 'saved') },
    userPacks: packs,
    recordings: [],
  };
  if (withRecordings) {
    for (const r of await db.all('recordings')) {
      if (!r.blob || !r.blob.size) continue; // never export an empty recording
      out.recordings.push({ id: r.id, kind: r.kind, mime: r.mime, createdAt: r.createdAt, seconds: r.seconds || 0, topic: r.topic || '', refId: r.refId || null, data: await blobToB64(r.blob) });
    }
  }
  return out;
}

export function backupFileName() {
  const d = new Date();
  const p = n => String(n).padStart(2, '0');
  return `unmute-backup-${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}-${p(d.getHours())}${p(d.getMinutes())}.json`;
}

export async function downloadBackup(opts) {
  const data = await buildBackup(opts);
  const blob = new Blob([JSON.stringify(data)], { type: 'application/json' });
  const name = backupFileName();
  const file = new File([blob], name, { type: 'application/json' });
  // iPhone / iPad: share sheet lets you save to Files / iCloud Drive
  if (navigator.canShare && navigator.canShare({ files: [file] }) && /iPhone|iPad|iPod/.test(navigator.userAgent)) {
    try { await navigator.share({ files: [file], title: 'Unmute 备份' }); await db.setKV('lastBackup', Date.now()); return name; }
    catch (e) { if (e.name === 'AbortError') return null; }
  }
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob); a.download = name;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  await db.setKV('lastBackup', Date.now());
  return name;
}

/** Parse + fully validate a backup and preview what a merge would change. Nothing is written. */
export async function previewImport(text) {
  let obj;
  try { obj = JSON.parse(text); } catch (e) { return { ok: false, errors: ['文件不是有效的 JSON：' + e.message] }; }
  const { errors, warnings } = checkBackup(obj, { decode: b64 => atob(b64).length });
  if (errors.length) return { ok: false, errors };
  obj = migrateBackup(obj);
  const localEvents = await db.all('events');
  const localEnt = await db.all('entities');
  const localRec = new Set((await db.all('recordings')).map(r => r.id));
  const ev = mergeEvents(localEvents, obj.events);
  const en = mergeEntities(localEnt, [...obj.entities.stuck, ...obj.entities.saved]);
  const lastTs = obj.events.length ? Math.max(...obj.events.map(e => e.ts)) : null;
  return {
    ok: true, data: obj, warnings,
    summary: {
      exportedAt: obj.exportedAt, fromDevice: obj.deviceId, lastPractice: lastTs,
      events: obj.events.length, newEvents: ev.added, duplicateEvents: ev.duplicates,
      localEvents: localEvents.length,
      stuck: obj.entities.stuck.filter(e => !e.deleted).length, newEntities: en.added, updatedEntities: en.updated,
      recordings: obj.recordings.length, newRecordings: obj.recordings.filter(r => !localRec.has(r.id)).length,
      localRecordings: localRec.size, packs: obj.userPacks.length,
    },
  };
}

/**
 * mode 'merge': keeps every record from both sides (deduped by id).
 * mode 'replace': events, stuck log, saved phrases, imported packs and scene progress become exactly the backup's.
 * Both modes: recordings are only ever ADDED, never deleted, and everything is written in ONE transaction —
 * if anything fails, nothing changes.
 */
export async function applyImport(obj, mode = 'merge', { snapshot = true } = {}) {
  // 1. re-validate (also covers snapshots and callers that skipped preview)
  const { errors } = checkBackup(obj, { decode: b64 => atob(b64).length });
  if (errors.length) throw new Error('备份无效：' + errors[0]);
  obj = migrateBackup(obj);
  // 2. decode every recording BEFORE touching the database
  const have = new Set((await db.all('recordings')).map(r => r.id));
  const recs = obj.recordings.filter(r => !have.has(r.id))
    .map(r => ({ id: r.id, kind: r.kind || 'diary', mime: r.mime, createdAt: r.createdAt, seconds: r.seconds || 0, topic: r.topic || '', refId: r.refId || null, blob: b64ToBlob(r.data, r.mime) }));
  // 3. compute the final state in memory
  if (snapshot) await saveSnapshot('导入前自动快照');
  const replace = mode === 'replace';
  const ev = mergeEvents(replace ? [] : await db.all('events'), obj.events);
  const en = mergeEntities(replace ? [] : await db.all('entities'), [...obj.entities.stuck, ...obj.entities.saved]);
  const localPacks = replace ? [] : await db.all('packs');
  const packMap = new Map(localPacks.map(p => [p.id, p]));
  for (const p of obj.userPacks) { const c = packMap.get(p.id); if (!c || p.version > c.version) packMap.set(p.id, p); }
  const kvs = await db.all('kv');
  const sceneKeys = kvs.filter(k => k.k.startsWith('scene:'));
  const kvWrites = [];
  for (const [k, v] of Object.entries(obj.sceneProgress || {})) {
    const cur = sceneKeys.find(x => x.k === k);
    if (replace || !cur || (v && v.updatedAt > ((cur.v && cur.v.updatedAt) || 0))) kvWrites.push({ k, v });
  }
  // game state (story runs, episode results, Overheard): keep the more recently updated version of each key
  const gameKeys = kvs.filter(k => GAME_KEY.test(k.k));
  for (const [k, v] of Object.entries(obj.gameState || {})) {
    const cur = gameKeys.find(x => x.k === k);
    if (replace || !cur || ((v && v.updatedAt) || 0) > ((cur.v && cur.v.updatedAt) || 0)) kvWrites.push({ k, v });
  }
  if (replace && obj.settings && Object.keys(obj.settings).length) kvWrites.push({ k: 'settings', v: obj.settings });
  // 4. one atomic write
  await db.atomic(['events', 'entities', 'packs', 'kv', 'recordings'], st => {
    if (replace) {
      st.events.clear(); st.entities.clear(); st.packs.clear();
      for (const k of sceneKeys) st.kv.delete(k.k);
      for (const k of gameKeys) st.kv.delete(k.k);
    }
    for (const e of ev.events) st.events.put(e);
    for (const e of en.entities) st.entities.put(e);
    for (const p of packMap.values()) st.packs.put(p);
    for (const kv of kvWrites) st.kv.put(kv);
    for (const r of recs) st.recordings.put(r);
  });
  invalidate();
  return { added: ev.added, duplicates: ev.duplicates, entities: en.added + en.updated, recordings: recs.length };
}

// --- automatic local snapshots (without recordings), keep the latest 7 ---
export async function saveSnapshot(label = '自动快照') {
  const data = await buildBackup({ withRecordings: false });
  const snap = { id: 'snap-' + Date.now(), createdAt: Date.now(), label, events: data.events.length, data };
  await db.put('snapshots', snap);
  const all = (await db.all('snapshots')).sort((a, b) => b.createdAt - a.createdAt);
  for (const s of all.slice(7)) await db.del('snapshots', s.id);
  return snap;
}
export async function listSnapshots() {
  return (await db.all('snapshots')).sort((a, b) => b.createdAt - a.createdAt);
}
export async function restoreSnapshot(id) {
  const s = await db.get('snapshots', id);
  if (!s) throw new Error('快照不存在');
  // snapshots carry no audio; recordings are never deleted by a restore
  return applyImport(structuredClone(s.data), 'replace');
}
