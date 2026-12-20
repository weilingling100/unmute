// Unmute service worker: caches program files and content for offline play.
// It never touches IndexedDB, so updating the app cannot erase game progress.
const VERSION = 'unmute-v2.2.1';
const SHELL = [
  './', 'index.html', 'manifest.webmanifest', 'css/app.css',
  'js/app.js', 'js/ui.js', 'js/db.js', 'js/data.js', 'js/store.js', 'js/schema.js', 'js/content.js', 'js/backup.js', 'js/backupcheck.js', 'js/lifecycle.js',
  'js/game/engine.js', 'js/game/progress.js', 'js/game/runner.js', 'js/game/chat.js', 'js/game/journey.js', 'js/game/phrasebook.js', 'js/game/overheard.js', 'js/game/help.js',
  'content/manifest.json',
  'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png',
];
// Every content pack listed in content/manifest.json is cached too, so new packs need no change here.
async function cacheAll() {
  const c = await caches.open(VERSION);
  await c.addAll(SHELL);
  try {
    const m = await (await fetch('content/manifest.json', { cache: 'no-cache' })).json();
    await c.addAll((m.packs || []).map(f => 'content/' + f));
  } catch (e) { /* offline install: packs are cached on first use */ }
}
self.addEventListener('install', e => {
  e.waitUntil(cacheAll().then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
// Content: network first (new episodes show up), fall back to cache. Program: cache first, refreshed in background.
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== location.origin) return;
  if (url.pathname.includes('/content/')) {
    e.respondWith(fetch(e.request).then(r => { const copy = r.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); return r; }).catch(() => caches.match(e.request)));
    return;
  }
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(hit => {
    const net = fetch(e.request).then(r => { if (r.ok) { const copy = r.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); } return r; }).catch(() => hit);
    return hit || net;
  }));
});
