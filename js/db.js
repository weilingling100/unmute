// Unmute · IndexedDB storage. Learning data never lives in program files,
// so updating the app (sw.js / js / css) never touches it.
const DB_NAME = 'unmute';
const DB_VERSION = 1;
const STORES = {
  kv: { keyPath: 'k' },
  events: { keyPath: 'id' },
  entities: { keyPath: 'id' },     // {id, kind:'stuck'|'saved', updatedAt, ...}
  recordings: { keyPath: 'id' },   // {id, kind:'diary', blob, mime, createdAt, refId}
  packs: { keyPath: 'id' },        // user-imported content packs
  snapshots: { keyPath: 'id' },    // {id, createdAt, data}
};

let dbp = null;
export let memoryOnly = false;
// Fallback when IndexedDB is unavailable (some embedded previews): data lives only until the page closes.
function memoryDB() {
  memoryOnly = true;
  const stores = Object.fromEntries(Object.entries(STORES).map(([n, o]) => [n, { key: o.keyPath, map: new Map() }]));
  const req = v => { const r = { result: v }; queueMicrotask(() => r.onsuccess && r.onsuccess()); return r; };
  return {
    transaction(names) {
      const t = {};
      t.objectStore = name => { const st = stores[name]; return {
        get: k => req(st.map.get(k)), getAll: () => req([...st.map.values()]),
        put: v => { st.map.set(v[st.key], v); return req(undefined); },
        delete: k => { st.map.delete(k); return req(undefined); }, clear: () => { st.map.clear(); return req(undefined); },
      }; };
      setTimeout(() => t.oncomplete && t.oncomplete(), 0);
      return t;
    },
  };
}
function open() {
  if (dbp) return dbp;
  dbp = new Promise((resolve, reject) => {
    let req;
    try { req = indexedDB.open(DB_NAME, DB_VERSION); } catch (e) { return resolve(memoryDB()); }
    const timer = setTimeout(() => resolve(memoryDB()), 3000);
    req.onupgradeneeded = () => {
      const db = req.result;
      for (const [name, opts] of Object.entries(STORES)) {
        if (!db.objectStoreNames.contains(name)) db.createObjectStore(name, opts);
      }
    };
    req.onsuccess = () => { clearTimeout(timer); resolve(req.result); };
    req.onerror = () => { clearTimeout(timer); resolve(memoryDB()); };
  });
  return dbp;
}

function tx(store, mode, fn) {
  return open().then(db => new Promise((resolve, reject) => {
    const t = db.transaction(store, mode);
    const s = t.objectStore(store);
    let out;
    Promise.resolve(fn(s)).then(v => { out = v; });
    t.oncomplete = () => resolve(out);
    t.onerror = () => reject(t.error);
    t.onabort = () => reject(t.error);
  }));
}
const wrap = req => new Promise((res, rej) => { req.onsuccess = () => res(req.result); req.onerror = () => rej(req.error); });

export const db = {
  /**
   * All-or-nothing write across several stores in ONE IndexedDB transaction.
   * fn(stores) must only queue synchronous put/delete/clear calls. If anything fails,
   * the browser rolls back every change in the transaction.
   */
  async atomic(storeNames, fn) {
    const d = await open();
    return new Promise((resolve, reject) => {
      const t = d.transaction(storeNames, 'readwrite');
      const stores = Object.fromEntries(storeNames.map(n => [n, t.objectStore(n)]));
      try { fn(stores); } catch (e) { try { t.abort(); } catch (_) {} return reject(e); }
      t.oncomplete = () => resolve(true);
      t.onerror = () => reject(t.error || new Error('写入失败'));
      t.onabort = () => reject(t.error || new Error('写入已取消，数据保持不变'));
    });
  },
  async get(store, key) { return tx(store, 'readonly', s => wrap(s.get(key))); },
  async all(store) { return tx(store, 'readonly', s => wrap(s.getAll())); },
  async put(store, value) { return tx(store, 'readwrite', s => { s.put(value); }); },
  async putMany(store, values) { return tx(store, 'readwrite', s => { for (const v of values) s.put(v); }); },
  async del(store, key) { return tx(store, 'readwrite', s => { s.delete(key); }); },
  async clear(store) { return tx(store, 'readwrite', s => { s.clear(); }); },
  async getKV(k, fallback = null) { const r = await this.get('kv', k); return r ? r.v : fallback; },
  async setKV(k, v) { return this.put('kv', { k, v }); },
  async clearAll() { for (const name of Object.keys(STORES)) await this.clear(name); },
};

export async function requestPersistence() {
  try {
    if (navigator.storage && navigator.storage.persist) {
      const already = await navigator.storage.persisted();
      return already || await navigator.storage.persist();
    }
  } catch (_) { /* not supported */ }
  return false;
}

export async function storageEstimate() {
  try { if (navigator.storage && navigator.storage.estimate) return await navigator.storage.estimate(); } catch (_) {}
  return null;
}
