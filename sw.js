/* fuelhaulers.live app helper.
   Always loads the newest page from the internet. If the phone has no signal,
   it shows the last copy it saved so the app, HOS Recap, and the study guide still open. */
const CACHE = 'fhl-v10';
const PAGES = ['/', '/recap', '/study'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => Promise.all(PAGES.map(p => c.add(p).catch(() => {})))));
  self.skipWaiting();
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))));
  self.clients.claim();
});
function pageKey(url) {
  const p = new URL(url).pathname.replace(/\.html$/, '');
  return p.startsWith('/recap') ? '/recap' : p.startsWith('/study') ? '/study' : '/';
}
self.addEventListener('fetch', e => {
  if (e.request.mode !== 'navigate') return; /* only pages; data always comes live */
  if (new URL(e.request.url).pathname.startsWith('/ads/')) return; /* never save ad frames as app pages */
  const key = pageKey(e.request.url);
  e.respondWith(
    fetch(e.request).then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(key, copy)); }
      return res;
    }).catch(() => caches.match(key).then(r => r || caches.match('/')))
  );
});
