/* Hors ligne : l'application, ses données et la carte de l'île restent sur le téléphone ;
   les blocs satellite et les tuiles IGN déjà vus aussi. Changer VERSION à chaque mise à jour. */
const VERSION = 'kiosques-v1-fe28787f';
const COQUILLE = ['./', 'index.html', 'sites.json', 'communes.json', 'sat.jpg', 'ombre.png', 'dem.png',
  'manifest.webmanifest', 'icone-180.png', 'icone-192.png', 'icone-512.png'];
const LIBS = ['https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js'];
const TUILES = 'kiosques-tuiles';
const MAX_TUILES = 4000;

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(COQUILLE).then(() => Promise.all(LIBS.map(l => c.add(l).catch(() => {})))))
    .then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n !== VERSION && n !== TUILES).map(n => caches.delete(n))))
    .then(() => self.clients.claim()));
});
async function rogner() {
  const c = await caches.open(TUILES); const k = await c.keys();
  for (let i = 0; i < k.length - MAX_TUILES; i++) await c.delete(k[i]);
}
const cacheDabord = (req, nom) => caches.match(req).then(r => r || fetch(req).then(res => {
  if (res.ok || res.type === 'opaque') { const cp = res.clone(); caches.open(nom).then(c => c.put(req, cp)).then(() => nom === TUILES && rogner()); }
  return res;
}));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const u = new URL(e.request.url);
  if (u.origin === location.origin) {
    // Blocs satellite embarqués : cache d'abord, ils ne changent pas
    if (/\/t1[56]\/|sat2k\.jpg$/.test(u.pathname)) { e.respondWith(cacheDabord(e.request, TUILES)); return; }
    // Page et données : réseau d'abord (mises à jour), cache sans réseau
    e.respondWith(fetch(e.request).then(r => { const cp = r.clone(); caches.open(VERSION).then(c => c.put(e.request, cp)); return r; })
      .catch(() => caches.match(e.request, { ignoreSearch: true }).then(r => r || caches.match('index.html'))));
    return;
  }
  if (/geopf\.fr/.test(u.host)) { e.respondWith(cacheDabord(e.request, TUILES)); return; }
  if (/cdnjs|jsdelivr/.test(u.host)) { e.respondWith(cacheDabord(e.request, VERSION)); }
});
