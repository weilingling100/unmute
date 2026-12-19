// Unmute · data access layer on top of IndexedDB + pure store logic
import { db } from './db.js';
import { uid, deriveItemStates } from './store.js';

export const DEFAULT_SETTINGS = {
  difficulty: 'normal',     // easy | normal | challenge — all three play the full story and earn the same XP
  mode: 'binge',            // binge (skip waits) | realtime (messages arrive on real time)
  speed: 'normal',          // relaxed | normal | fast | instant
  chips: true,              // show expression chips under messages
  assist: 'tap',            // english | tap | full — Tap to Understand language help
};

let cache = { events: null, states: null, settings: null, deviceId: null };

export async function deviceId() {
  if (cache.deviceId) return cache.deviceId;
  let id = await db.getKV('deviceId');
  if (!id) { id = uid('dev-'); await db.setKV('deviceId', id); }
  return (cache.deviceId = id);
}

export async function getSettings() {
  if (!cache.settings) cache.settings = { ...DEFAULT_SETTINGS, ...(await db.getKV('settings', {})) };
  return cache.settings;
}
export async function saveSettings(patch) {
  const s = { ...(await getSettings()), ...patch };
  cache.settings = s;
  await db.setKV('settings', s);
  return s;
}

export async function events() {
  if (!cache.events) cache.events = (await db.all('events')).sort((a, b) => a.ts - b.ts);
  return cache.events;
}
export async function itemStates() {
  if (!cache.states) cache.states = deriveItemStates(await events());
  return cache.states;
}
export function invalidate() { cache.events = null; cache.states = null; cache.settings = null; }

/** Append one independent learning record. */
export async function log(type, itemId, data = {}) {
  const e = { id: uid('ev-'), deviceId: await deviceId(), ts: Date.now(), type, itemId: itemId || null, data };
  await db.put('events', e);
  if (cache.events) cache.events.push(e);
  cache.states = null;
  return e;
}

// --- entities: stuck log, saved versions ---
export async function entities(kind) {
  return (await db.all('entities')).filter(e => e.kind === kind && !e.deleted);
}
export async function saveEntity(kind, obj) {
  const now = Date.now();
  const e = { createdAt: now, ...obj, id: obj.id || uid(kind + '-'), kind, updatedAt: now };
  await db.put('entities', e);
  return e;
}
export async function deleteEntity(id) {
  const e = await db.get('entities', id);
  if (e) await db.put('entities', { ...e, deleted: true, updatedAt: Date.now() }); // tombstone so merges keep the deletion
}

/** Add to stuck log; one entry per source item. */
export async function addStuck({ text, answer = '', note = '', sourceItemId = null, domain = '' }) {
  if (sourceItemId) {
    const existing = (await entities('stuck')).find(e => e.sourceItemId === sourceItemId);
    if (existing) return saveEntity('stuck', { ...existing, answer: existing.answer || answer, reopened: Date.now(), graduated: false });
  }
  return saveEntity('stuck', { text, answer, note, sourceItemId, domain, graduated: false });
}

// --- scene progress (resume point) ---
export async function sceneProgress(id) { return db.getKV('scene:' + id, null); }
export async function setSceneProgress(id, v) { return db.setKV('scene:' + id, v); }

// --- recordings ---
export async function saveRecording(kind, blob, extra = {}) {
  const r = { id: uid('rec-'), kind, blob, mime: blob.type, createdAt: Date.now(), ...extra };
  await db.put('recordings', r);
  return r;
}
export async function recordings(kind) {
  return (await db.all('recordings')).filter(r => !kind || r.kind === kind).sort((a, b) => b.createdAt - a.createdAt);
}
