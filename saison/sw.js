/* Hors ligne : l'application et ses données restent sur le téléphone ; les tuiles de carte déjà vues aussi. */
const VERSION = 'saison-v1-70a0e749';
const COQUILLE = ['./', 'index.html', 'donnees.js', 'manifest.webmanifest', 'icone-180.png', 'icone-192.png', 'icone-512.png',
  'https://unpkg.com/maplibre-gl@4.7.1/dist/maplibre-gl.js', 'https://unpkg.com/maplibre-gl@4.7.1/dist/maplibre-gl.css'];
const TUILES = 'saison-tuiles';
const MAX_TUILES = 1500;

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(COQUILLE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n !== VERSION && n !== TUILES).map(n => caches.delete(n))))
    .then(() => self.clients.claim()));
});
async function rogner() {
  const c = await caches.open(TUILES); const k = await c.keys();
  for (let i = 0; i < k.length - MAX_TUILES; i++) await c.delete(k[i]);
}
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET') return;
  // Programme et page : réseau d'abord (mises à jour), cache si pas de réseau
  if (u.origin === location.origin) {
    e.respondWith(fetch(e.request).then(r => { const cp = r.clone(); caches.open(VERSION).then(c => c.put(e.request, cp)); return r; })
      .catch(() => caches.match(e.request, { ignoreSearch: true }).then(r => r || caches.match('index.html'))));
    return;
  }
  // Tuiles de carte et bibliothèques : cache d'abord
  if (/arcgisonline|elevation-tiles|openfreemap|unpkg/.test(u.host + u.pathname)) {
    e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(res => {
      if (res.ok) { const cp = res.clone(); caches.open(/unpkg/.test(u.host) ? VERSION : TUILES).then(c => c.put(e.request, cp)).then(rogner); }
      return res;
    })));
  }
});
