/* Oyunun büyük dosyalarını saklar: ikinci açılışta yeniden inmez. Sayfa ve kod her açılışta sunucuya sorulur, internet yoksa saklanan kullanılır. */
const DEPO = 'bakimci-1';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil((async () => { for (const a of await caches.keys()) if (a !== DEPO) await caches.delete(a); await self.clients.claim(); })()));
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url); if (r.method !== 'GET' || u.origin !== location.origin || r.headers.has('range')) return;
  if (/\/paket\/.+\.bin$/.test(u.pathname) && u.search) { e.respondWith((async () => { const d = await caches.open(DEPO), v = await d.match(r); if (v) return v; const y = await fetch(r); if (y.ok) { const kopya = y.clone(); e.waitUntil((async () => { try { for (const q of await d.keys()) if (new URL(q.url).pathname === u.pathname && q.url !== r.url) await d.delete(q); await d.put(r, kopya); } catch (x) { /* yer yok */ } })()); } return y; })()); return; }
  e.respondWith((async () => { const d = await caches.open(DEPO); try { const y = await fetch(r.mode === 'navigate' ? r : new Request(r, { cache: 'no-cache' })); if (y.ok && y.type === 'basic') { const kopya = y.clone(); e.waitUntil(d.put(u.pathname, kopya).catch(() => {})); } return y; } catch (x) { const v = await d.match(u.pathname); if (v) return v; throw x; } })());
});
