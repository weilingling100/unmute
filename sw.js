// Unmute service worker: caches program files and content for offline use.
// It never touches IndexedDB, so updating the app cannot erase learning data.
const VERSION = 'unmute-v1.0.1';
const SHELL = [
  './', 'index.html', 'manifest.webmanifest', 'css/app.css',
  'js/app.js', 'js/ui.js', 'js/db.js', 'js/data.js', 'js/store.js', 'js/schema.js', 'js/audio.js', 'js/speech.js',
  'js/speak.js', 'js/content.js', 'js/backup.js', 'js/ai.js', 'js/lifecycle.js', 'js/backupcheck.js',
  'js/engines/reflex.js', 'js/engines/sss.js', 'js/engines/scene.js', 'js/engines/ear.js', 'js/engines/diary.js', 'js/engines/stuck.js',
  'content/manifest.json', 'content/reflex-core.json', 'content/intent-core.json', 'content/ear-core.json',
  'content/scene-travel-eu-demo.json', 'content/scene-love-demo.json',
  'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png',
];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
// Content: network first (new packs show up), fall back to cache. Program: cache first, refreshed in background.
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
